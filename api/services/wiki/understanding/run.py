"""Task runner for the understanding engines. Mirrors generate_repo_wiki (tasks.py) for requests with
engine "v2" or wiki_type "functional". No RAG index is built on this path.
"""
import asyncio
from dataclasses import replace

from api.logger import get_logger
from api.repository import Repo
from api.schemas.repo import RepoInfo, TaskStatus
from api.schemas.wiki import WikiCacheData
from api.services.wiki import read_wiki_cache, save_wiki_cache
from api.services.wiki.io import cache_variant, merge_functional
from api.services.wiki.content import RepoUrlContext
from api.services.wiki.structure import detect_default_branch
from api.services.wiki.understanding.engine_functional import generate_functional
from api.services.wiki.understanding.engine_v2 import generate_v2
from api.services.wiki.understanding.llm import LLM, GeneratorLLM, Run, Settings

logger = get_logger(__name__)


async def run_understanding_task(task, *, llm: LLM | None = None, settings: Settings | None = None) -> None:
    r = task.request
    try:
        repo = Repo(r.repo_url, r.type, access_token=r.token)
        if not repo.is_local and not repo.downloaded:
            await asyncio.to_thread(repo.download)
        task.default_branch = await asyncio.to_thread(detect_default_branch, repo.save_path)

        task.status = TaskStatus.UNDERSTANDING
        base = settings or Settings.from_env()
        run = Run.create(llm or GeneratorLLM(r.provider, r.model), replace(base, language=r.language))
        url_ctx = RepoUrlContext(type=r.type, repo_url=r.repo_url, default_branch=task.default_branch)

        def on_stage(stage: str, structure) -> None:
            if stage == "determining_structure":
                task.status = TaskStatus.DETERMINING_STRUCTURE
            else:
                task.wiki_structure = structure
                task.status = TaskStatus.GENERATING

        def on_page(_key: str) -> None:
            task.pages_done += 1

        filters = dict(excluded_dirs=r.excluded_dirs, excluded_files=r.excluded_files,
                       included_dirs=r.included_dirs, included_files=r.included_files)
        functional = r.wiki_type == "functional"
        if functional:
            logger.info("Functional engine for %s", task.repo_key)
            res = await generate_functional(
                run, repo.save_path, depth=r.depth, repo_name=r.repo, url_ctx=url_ctx, filters=filters,
                on_page=on_page, on_stage=on_stage,
            )
        else:
            logger.info("Understanding engine v2 for %s", task.repo_key)
            res = await generate_v2(
                run, repo.save_path, depth=r.depth, repo_name=r.repo, url_ctx=url_ctx, filters=filters,
                on_page=on_page, on_stage=on_stage,
            )
        brief = res.understanding.brief
        cache = WikiCacheData(
            wiki_structure=res.structure,
            generated_pages=res.pages,
            repo=RepoInfo(owner=r.owner, repo=r.repo, type=r.type, token=None, repoUrl=r.repo_url),
            provider=r.provider,
            model=r.model,
            engine="functional" if functional else "v2",
            wiki_type=r.wiki_type or r.depth,
            brief=brief.model_dump() if brief else None,
            functional_model=res.functional_model if functional else None,
            run_report=res.report,
        )
        if functional:
            # One wiki: the functional sections are added to the repository's default cache.
            existing = await read_wiki_cache(r.owner, r.repo, r.type, r.language)
            cache = merge_functional(existing, cache)
        await save_wiki_cache(
            owner=r.owner,
            repo=r.repo,
            repo_type=r.type,
            language=r.language,
            variant=cache_variant(r.wiki_type, r.engine),
            wiki_cache=cache,
        )
        task.status = TaskStatus.COMPLETED
        logger.info("Understanding task completed for %s", task.repo_key)
    except Exception as e:
        task.status = TaskStatus.FAILED
        task.error = str(e)
        logger.exception("Understanding task failed for %s", task.repo_key)
