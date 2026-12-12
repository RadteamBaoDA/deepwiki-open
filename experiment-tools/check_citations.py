"""Check every source citation of a saved wiki against the repository checkout.

Usage: check_citations.py <wiki.json> <repo dir> [<out.json>]
A citation is a Markdown link to <repo>/blob/<branch>/<path>[#La-Lb].
Checks: (1) the file exists, (2) the line range is inside the file,
(3) identifier support: when the text line that carries the citation names code in backticks,
at least one of those names appears in the cited lines (+-5 lines).
"""
import json
import re
import sys
from collections import Counter
from pathlib import Path
from urllib.parse import unquote

LINK = re.compile(r"\[([^\[\]\n]*)\]\((https://github\.com/[^/\s]+/[^/\s]+/blob/[^/\s)]+/([^)#\s]+))(?:#L(\d+)(?:-L(\d+))?)?\)")
TICK = re.compile(r"`([^`\n]{2,80})`")
FENCE = re.compile(r"```.*?```", re.S)
WORD = re.compile(r"[A-Za-z_][A-Za-z0-9_]{2,}")


def names(text: str) -> set[str]:
    out: set[str] = set()
    for t in TICK.findall(text):
        for w in WORD.findall(t):
            out.add(w)
    return out


def main() -> int:
    wiki = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    repo = Path(sys.argv[2])
    files: dict[str, list[str] | None] = {}

    def lines_of(path: str):
        if path not in files:
            p = repo / path
            files[path] = p.read_text(encoding="utf-8", errors="replace").splitlines() if p.is_file() else None
        return files[path]

    tot = Counter()
    bad: list[dict] = []
    per_page: dict[str, dict] = {}
    cited_files: set[str] = set()
    for pid, page in (wiki.get("generated_pages") or {}).items():
        content = page.get("content") or ""
        body = FENCE.sub("", content)
        c = Counter()
        for line in body.splitlines():
            for m in LINK.finditer(line):
                path = unquote(m.group(3))
                a = int(m.group(4)) if m.group(4) else None
                b = int(m.group(5)) if m.group(5) else a
                c["citations"] += 1
                src = lines_of(path)
                if src is None:
                    c["missing_file"] += 1
                    bad.append({"page": pid, "cite": m.group(1), "why": "file not in repo"})
                    continue
                cited_files.add(path)
                if a is None:
                    c["no_range"] += 1
                    continue
                if not (1 <= a <= b <= len(src)):
                    c["bad_range"] += 1
                    bad.append({"page": pid, "cite": m.group(1), "why": f"range outside file ({len(src)} lines)"})
                    continue
                c["range_ok"] += 1
                idents = names(LINK.sub("", line))
                if idents:
                    c["with_names"] += 1
                    window = "\n".join(src[max(0, a - 6): b + 5])
                    if any(re.search(r"\b" + re.escape(n) + r"\b", window) for n in idents):
                        c["names_supported"] += 1
                    else:
                        bad.append({"page": pid, "cite": m.group(1), "why": "no named identifier in cited lines",
                                    "names": sorted(idents)[:8]})
        c["chars"] = len(content)
        per_page[pid] = dict(c)
        tot.update(c)
        tot["pages"] += 1
        if not c["citations"]:
            tot["pages_without_citation"] += 1

    res = {
        "wiki": Path(sys.argv[1]).name,
        "engine": wiki.get("engine") or "v1",
        "wiki_type": wiki.get("wiki_type"),
        "model": wiki.get("model"),
        "totals": dict(tot),
        "distinct_cited_files": len(cited_files),
        "rates": {
            "file_exists": round(1 - tot["missing_file"] / tot["citations"], 4) if tot["citations"] else None,
            "range_valid": round(tot["range_ok"] / max(1, tot["range_ok"] + tot["bad_range"]), 4),
            "with_line_range": round((tot["range_ok"] + tot["bad_range"]) / tot["citations"], 4) if tot["citations"] else None,
            "names_supported": round(tot["names_supported"] / tot["with_names"], 4) if tot["with_names"] else None,
        },
        "problems": bad,
        "per_page": per_page,
    }
    if len(sys.argv) > 3:
        Path(sys.argv[3]).write_text(json.dumps(res, indent=2, ensure_ascii=False), encoding="utf-8")
    print(json.dumps({k: res[k] for k in ("wiki", "engine", "wiki_type", "model", "totals", "distinct_cited_files", "rates")}, indent=2))
    print("problems:", len(bad))
    return 0


if __name__ == "__main__":
    sys.exit(main())
