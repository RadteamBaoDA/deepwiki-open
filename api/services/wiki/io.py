import asyncio
import json
import os
from datetime import datetime
from typing import Literal

from api.logger import get_logger
from api.schemas import (
    TaskStatus,
    ProcessedProjectEntry,
    WikiCacheData,
    WikiSection,
    WikiStructureModel,
    WikiTaskSummary,
    WikiPage,
    aload,
    asave,
)
from api.utils import deepwiki_root

logger = get_logger(__name__)

WIKI_CACHE_DIR = os.path.join(deepwiki_root(), "wikicache")
os.makedirs(WIKI_CACHE_DIR, exist_ok=True)
WIKI_PREFIX = "deepwiki_cache_"
WIKI_V2_PREFIX = "deepwiki_v2cache_"
FN_PREFIX = "fn-"
FN_ROOT = "fn-root"
CODE_ROOT = "code-wiki"


def _prefix_for(variant: str) -> str:
    if variant == "v2":
        return WIKI_V2_PREFIX
    return WIKI_PREFIX


def cache_variant(wiki_type: str | None, engine: str | None) -> str:
    """Cache variant for a request: engine v2 developer wiki, else the default (one) wiki."""
    if engine == "v2" and wiki_type != "functional":
        return "v2"
    return ""


def has_functional(cache: WikiCacheData) -> bool:
    return any(key.startswith(FN_PREFIX) for key in cache.generated_pages)


def _is_fn(item_id: str) -> bool:
    return item_id.startswith(FN_PREFIX)


def _covered_pages(structure: WikiStructureModel) -> set[str]:
    """Page ids reachable from rootSections through sections and subsections."""
    by_id = {sec.id: sec for sec in structure.sections or []}
    seen: set[str] = set()
    pages: set[str] = set()
    stack = list(structure.rootSections or [])
    while stack:
        sid = stack.pop()
        if sid in seen or sid not in by_id:
            continue
        seen.add(sid)
        pages.update(by_id[sid].pages)
        stack.extend(by_id[sid].subsections or [])
    return pages


def strip_functional(cache: WikiCacheData) -> WikiCacheData:
    """Copy of the cache without its functional part (the inverse of merge_functional)."""
    s = cache.wiki_structure
    # merge_functional adds the code-wiki section only when it must hold pages outside any section.
    merged = s.rootSections is not None and FN_ROOT in s.rootSections

    def gone(item_id: str) -> bool:
        return _is_fn(item_id) or (merged and item_id == CODE_ROOT)

    sections = None
    if s.sections is not None:
        sections = [
            sec.model_copy(
                update={
                    "subsections": None
                    if sec.subsections is None
                    else [x for x in sec.subsections if not gone(x)]
                }
            )
            for sec in s.sections
            if not gone(sec.id)
        ]
    structure = s.model_copy(
        update={
            "pages": [p for p in s.pages if not _is_fn(p.id)],
            "sections": sections,
            "rootSections": None
            if s.rootSections is None
            else [x for x in s.rootSections if not gone(x)],
        }
    )
    run_report = cache.run_report
    if isinstance(run_report, dict) and "functional" in run_report:
        run_report = {k: v for k, v in run_report.items() if k != "functional"}
    return cache.model_copy(
        update={
            "wiki_structure": structure,
            "generated_pages": {
                k: v for k, v in cache.generated_pages.items() if not _is_fn(k)
            },
            "functional_model": None,
            "run_report": run_report,
        }
    )


def merge_functional(base: WikiCacheData | None, fn: WikiCacheData) -> WikiCacheData:
    """Add the functional wiki to the repository's wiki as one extra section tree."""
    fs = fn.wiki_structure
    fn_sections = [
        sec.model_copy(update={"id": f"{FN_PREFIX}{sec.id}"}) for sec in fs.sections or []
    ]
    fn_root = WikiSection(
        id=FN_ROOT,
        title="Functional Specification",
        pages=[],
        subsections=[f"{FN_PREFIX}{rid}" for rid in fs.rootSections or []],
    )
    if base is None:
        structure = fs.model_copy(
            update={"sections": [*fn_sections, fn_root], "rootSections": [FN_ROOT]}
        )
        return fn.model_copy(update={"wiki_structure": structure})

    b = strip_functional(base)
    bs = b.wiki_structure
    roots = list(bs.rootSections or [])
    sections = list(bs.sections or [])
    # Pages outside every section would vanish from the tree: keep them in one code-wiki section.
    covered = _covered_pages(bs)
    uncovered = [p.id for p in bs.pages if p.id not in covered]
    if uncovered:
        sections.append(WikiSection(id=CODE_ROOT, title="Code Wiki", pages=uncovered))
        roots.append(CODE_ROOT)
    structure = bs.model_copy(
        update={
            "pages": [*bs.pages, *fs.pages],
            "sections": [*sections, *fn_sections, fn_root],
            "rootSections": [*roots, FN_ROOT],
        }
    )
    return b.model_copy(
        update={
            "wiki_structure": structure,
            "generated_pages": {**b.generated_pages, **fn.generated_pages},
            "functional_model": fn.functional_model,
            "run_report": {**(base.run_report or {}), "functional": fn.run_report},
            "brief": b.brief or fn.brief,
        }
    )


def get_wiki_cache_path(
    owner: str, repo: str, repo_type: str, language: str, variant: str = ""
) -> str:
    """Generates the file path for a given wiki cache."""
    filename = f"{_prefix_for(variant)}{repo_type}_{owner}_{repo}_{language}.json"
    return os.path.join(WIKI_CACHE_DIR, filename)


def wiki_cache_exists(
    owner: str, repo: str, repo_type: str, language: str, variant: str = ""
) -> bool:
    return os.path.exists(
        get_wiki_cache_path(
            owner, repo=repo, repo_type=repo_type, language=language, variant=variant
        )
    )


async def read_wiki_cache(
    owner: str, repo: str, repo_type: str, language: str, variant: str = ""
) -> WikiCacheData | None:
    """Reads wiki cache data from the file system."""
    if not wiki_cache_exists(owner, repo, repo_type, language, variant):
        return None
    cache_path = get_wiki_cache_path(owner, repo, repo_type, language, variant)
    try:
        return await aload(WikiCacheData, cache_path, encoding="utf-8")
    except Exception:
        logger.exception("Error reading wiki cache from %s", cache_path)
        return None


async def save_wiki_cache(
    owner: str,
    repo: str,
    repo_type: str,
    language: str,
    wiki_cache: WikiCacheData,
    variant: str = "",
) -> bool:
    """Saves wiki cache data to the file system."""
    cache_path = get_wiki_cache_path(
        owner=owner,
        repo=repo,
        repo_type=repo_type,
        language=language,
        variant=variant,
    )
    logger.info(f"Attempting to save wiki cache. Path: {cache_path}")
    try:
        await asave(wiki_cache, cache_path, encoding="utf-8")
        logger.info(f"Wiki cache successfully saved to {cache_path}")
        return True
    except OSError:
        logger.exception("IOError saving wiki cache to %s", cache_path)
        return False
    except Exception:
        logger.exception("Unexpected error saving wiki cache to %s", cache_path)
        return False


async def delete_wiki_cache(
    owner: str, repo: str, repo_type: str, language: str, variant: str = ""
):
    cache_path = get_wiki_cache_path(
        owner,
        repo,
        repo_type,
        language,
        variant,
    )

    if not os.path.exists(cache_path):
        logger.warning("Wiki cache not found, cannot delete: %s", cache_path)
        return False

    os.remove(cache_path)
    logger.info("Successfully deleted wiki cache: %s", cache_path)
    return True


async def list_wiki_cache() -> list[WikiTaskSummary]:
    if not os.path.exists(WIKI_CACHE_DIR):
        logger.info(
            f"Cache directory {WIKI_CACHE_DIR} not found. Returning empty list."
        )
        return []

    logger.info(f"Scanning for project cache files in: {WIKI_CACHE_DIR}")
    entries = []
    for filename in await asyncio.to_thread(os.listdir, WIKI_CACHE_DIR):
        if not (filename.startswith(WIKI_PREFIX) and filename.endswith(".json")):
            continue
        file_path = os.path.join(WIKI_CACHE_DIR, filename)
        try:
            stats = await asyncio.to_thread(os.stat, file_path)
            repo_type, owner, *repo, language = (
                os.path.splitext(filename)[0].removeprefix(WIKI_PREFIX).split("_")
            )
            entries.append(
                WikiTaskSummary(
                    id=filename,
                    owner=owner,
                    repo="_".join(repo),
                    repo_type=repo_type,
                    language=language,
                    submitted_at=int(stats.st_mtime * 1000),
                    status=TaskStatus.COMPLETED,
                )
            )
        except Exception:
            logger.exception("Error processing file %s", file_path, exc_info=True)

    logger.info("Found %d processed project entries.", len(entries))
    return entries


async def list_processed_projects() -> list[ProcessedProjectEntry]:
    project_entries: list[ProcessedProjectEntry] = [
        ProcessedProjectEntry(
            id=wiki.id,
            owner=wiki.owner,
            repo=wiki.repo,
            name=wiki.name,
            repo_type=wiki.repo_type,
            submittedAt=wiki.submitted_at,
            language=wiki.language,
        )
        for wiki in await list_wiki_cache()
    ]

    project_entries.sort(key=lambda p: p.submittedAt, reverse=True)
    return project_entries


def _generate_json_export(
    repo_url: str, pages: list[WikiPage], timestamp: datetime
) -> str:
    """
    Generate JSON export of wiki pages.

    Args:
        repo_url: The repository URL
        pages: List of wiki pages

    Returns:
        JSON content as string
    """
    # Create a dictionary with metadata and pages
    export_data = {
        "metadata": {
            "repository": repo_url,
            "generated_at": timestamp.isoformat(),
            "page_count": len(pages),
        },
        "pages": [page.model_dump() for page in pages],
    }

    # Convert to JSON string with pretty formatting
    return json.dumps(export_data, indent=2)


def _generate_markdown_export(
    repo_url: str, pages: list[WikiPage], timestamp: datetime
) -> str:
    """
    Generate Markdown export of wiki pages.

    Args:
        repo_url: The repository URL
        pages: List of wiki pages

    Returns:
        Markdown content as string
    """
    # Start with metadata
    markdown = f"# Wiki Documentation for {repo_url}\n\n"
    markdown += f"Generated on: {timestamp.strftime('%Y-%m-%d %H:%M:%S')}\n\n"

    # Add table of contents
    markdown += "## Table of Contents\n\n"
    for page in pages:
        markdown += f"- [{page.title}](#{page.id})\n"
    markdown += "\n"

    # Add each page
    for page in pages:
        markdown += f"<a id='{page.id}'></a>\n\n"
        markdown += f"## {page.title}\n\n"

        # Add related pages
        if page.relatedPages and len(page.relatedPages) > 0:
            markdown += "### Related Pages\n\n"
            related_titles = []
            for related_id in page.relatedPages:
                # Find the title of the related page
                related_page = next((p for p in pages if p.id == related_id), None)
                if related_page:
                    related_titles.append(f"[{related_page.title}](#{related_id})")

            if related_titles:
                markdown += "Related topics: " + ", ".join(related_titles) + "\n\n"

        # Add page content
        markdown += f"{page.content}\n\n"
        markdown += "---\n\n"

    return markdown


def export_wiki(
    repo_url: str,
    pages: list[WikiPage],
    format: Literal["json", "markdown"],
    timestamp: datetime | None = None,
) -> str:
    dt = timestamp or datetime.now()
    if format == "json":
        return _generate_json_export(repo_url, pages, timestamp=dt)
    elif format == "markdown":
        return _generate_markdown_export(repo_url, pages, timestamp=dt)
    else:
        raise NotImplementedError(
            f"Exporting wiki to format {format} is not supported. Must be one of 'markdown' or 'json'.",
        )
