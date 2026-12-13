"""Fix wave R: page checks that need the Understanding or the snapshot. Pure code, no model call.

R1 diagram edges: a Mermaid graph edge between two known things is kept only when an import, a resolved call
(exact, or inferred into the caller's own or an imported file) or an exact HTTP link backs it. R2 identifiers:
a code span that looks like a name, path, directory or route must exist in the repository (a known name, a
snapshot path, or a word of the snapshot's text). R3 meta-text: sentences where the model talks about its
task, and cut-off last lines of a section.
validate.py calls these from its clean step; each returns the cleaned text and a removal count.
"""
import functools
import posixpath
import re
from collections import Counter
from collections.abc import Callable
from contextvars import ContextVar

from api.services.wiki.understanding.extract import FACT_KINDS
from api.services.wiki.understanding.files import Snapshot, component_dir
from api.services.wiki.understanding.imports import REEXPORT, parse_imports, resolve_module
from api.services.wiki.understanding.labels import text_for_key
from api.services.wiki.understanding.textutil import ident_words
from api.services.wiki.understanding.model import Fact, Understanding
PURPOSE = "Purpose and Scope"  # same value as writer.PURPOSE (no import: writer imports this module)

DIAGRAM_REMOVED_NOTE = "Diagram removed: none of its edges is backed by an import or a call in the code."
_MERMAID = re.compile(r"```mermaid\n(.*?)\n```", re.S)
_FENCE = re.compile(r"```.*?```", re.S)
_INLINE = re.compile(r"`([^`\n]*)`")
_ARROW = re.compile(r"(-->|-\.->|==>|---|-\.-|==)")
_NODE = re.compile(r"^([A-Za-z_][\w.-]*)(.*)$")
_HTTP = re.compile(r"^(?:GET|POST|PUT|PATCH|DELETE)\s+(\S+)$")
_FILE_EXT = frozenset({"py", "ts", "tsx", "js", "jsx", "mjs", "md", "json", "yaml", "yml", "toml", "sql", "vue",
                       "css", "sh", "txt", "rst", "xml", "properties", "kt", "java", "go", "rs", "svelte"})
_META_LINE = re.compile(r"^(?:Here (?:is|are|'s)\b|I(?:'ll|'ve| will| have)\b|Sure[,!.]|Certainly[,!.]"
                        r"|Below is\b|As requested\b|As you (?:asked|requested)\b)", re.I)
_META_SENT = re.compile(
    r"\bprovided context\b|\bsupplied context\b"
    r"|\b(?:the|this) context (?:also )?(?:does|do|did|shows?|lists?|gives?|names?|provides?|describes?|includes?"
    r"|states?|says?|contains?|supplies|reports?|records?)\b"
    r"|\balready (?:on|in) this page\b|\bthis page cannot\b|\bas requested\b|\bnot in the context\b", re.I)
# Y8 escaped phrasings; a sentence that carries a code span is kept (it may state a fact)
_META_SENT2 = re.compile(
    r"(?<![\w-])provided (?:material|text|source|sources|code|contract table|information|excerpts?)\b"
    r"|\bthe text provided\b|\bthe text (?:does not|doesn't)\b|\bthis page (?:does not|doesn't|describes|covers)\b"
    r"|\bit does not (?:describe|state|list|cover)\b|\b(?:diagram|table|section|list) on this page\b"
    r"|\bnot (?:documented|repeated|reproduced) here\b|\balready on (?:this|the) page\b|\beach row (?:names|lists|shows)\b"
    r"|\bsections? of this page\b|\bcovered in (?:their|its) own sections?\b|\bno (?:key|exported) symbols\b"
    # Y10-7: the six surviving meta phrasings of the slice9 audit (about the excerpts and summaries given)
    r"|\bthe (?:summary|summaries) (?:lists?|names?|shows?|records?)\b|\bsummar(?:y|ies) available\b"
    r"|\bthe (?:file|excerpt|material|snippet)s? (?:does|do) not (?:show|state|name|list|include|describe|give|record|say)\b"
    r"|\bthe (?:material|excerpts?) (?:names?|lists?|shows?|records?|gives?)\b|\bin these references\b"
    r"|\b(?:listed|shown|given|described) in the outline\b"
    r"|\b(?:in|from) the context\b(?! of\b)"
    # Y8-7d: escaped phrasings of the same meta talk (about the material the writer was given)
    r"|\bavailable material\b|\bsources? (?:do|does) not (?:show|include|list|give|name|describe)\b"
    r"|\bsnippets? (?:do|does) not (?:show|include|list|give|name|describe)\b|\bthe provided (?:code|context|snippets?)\b"
    # Y11-5: the phrasings left after the slice10 audit (about the component text and the page)
    r"|\bdescribed in the component text\b|\bnot described further here\b",
    re.I)
# Y11-5: a clause that opens with "This section" and says what the section does (lists, groups, covers) is about the
# page, not about the code; "This section of the login flow checks ..." is not matched (no such verb)
_SECTION_OPENER = re.compile(r"^\s*This section (?:lists|groups|does not|describes|covers|only|repeats|summari[sz]es|"
                             r"gives|shows|names|records|collects|outlines|focuses|is (?:only|not|a))\b")
_LIST_ITEM = re.compile(r"^(?:[-*+]|\d+[.)])\s")
# Y2-3: the words between two functions must start with the call verb (a noun "calls" in a list does not count)
_CALL_GAP = re.compile(r"^\s*(?:(?:directly|also|then|first|later|only|always|it|and|can|may|does|do)\s+)*"
                       r"(?:calls?|uses?|invokes?|delegates?\s+to|relies\s+on|through|via)\b", re.I)
# Y3-2: clause separators; a bold lead-in label (`**Label.**`) is not a clause
_CLAUSE_SEP = re.compile(r";\s+|,\s+but\s+|,\s+so\s+|\s+but\s+", re.I)
_LABEL = re.compile(r"^\*\*[^*\n]+\*\*\s+")
_HEADING = re.compile(r"^(#{1,6})\s")
_SEP_ROW = re.compile(r"^\|?\s*:?-{3,}:?\s*(?:\|\s*:?-{3,}:?\s*)*\|?$")
_CITE_PIECES = re.compile(r"(?:\[[^\[\]\n]*\]\(\)\s*)+")


def _cite_only(text: str) -> bool:
    """A Sources line, or a line made of citation brackets only."""
    st = text.strip()
    return st.startswith("Sources:") or _CITE_PIECES.fullmatch(st) is not None


def _log(log: list | None, check: str, text: str) -> None:
    if log is not None:
        log.append({"check": check, "text": text})


def _is_meta(sent: str) -> bool:
    return bool(_META_SENT.search(sent)) or (_META_SENT2.search(sent) is not None and "`" not in sent) \
        or _SECTION_OPENER.match(sent) is not None


def _code_mask(line: str) -> list[bool]:
    """True for each offset inside an inline code span (a backtick pair on one line)."""
    mask = [False] * len(line)
    for m in _INLINE.finditer(line):
        for k in range(m.start(), m.end()):
            mask[k] = True
    return mask


def _sent_ends(line: str) -> list[int]:
    """Offsets just after each sentence end (. ! ? followed by a space or the line end). A dot inside a code
    span or after a Latin abbreviation (e.g., i.e., vs., cf.) does not end a sentence."""
    mask = _code_mask(line)
    out = []
    for m in re.finditer(r"[.!?]+(?=\s|$)", line):
        if mask[m.start()]:
            continue
        if re.search(r"(?<![\w.])(?:e\.g|i\.e|vs|cf)\.$", line[:m.end()], re.I):
            continue
        out.append(m.end())
    return out


def _split_sents(line: str) -> list[str]:
    """The sentences of one line, stripped; the cut points are those of `_sent_ends`."""
    out, start = [], 0
    for e in _sent_ends(line):
        if e < len(line):
            out.append(line[start:e].strip())
            start = e
    tail = line[start:].strip()
    if tail:
        out.append(tail)
    return out


def apply_edits(md: str, edits: list[tuple[int, int, str]]) -> str:
    """Replace each (start, end) span of `md` with its text; spans must not overlap."""
    for s, e, text in sorted(edits, key=lambda x: x[0], reverse=True):
        md = md[:s] + text + md[e:]
    return md


# ---- snapshot facts: import pairs (cached per snapshot object) ----

_IMPORTS: dict = {}


def _imports(snap: Snapshot) -> tuple[set[tuple[str, str]], dict[str, list[tuple[str, str, str | None]]]]:
    """(file -> file import pairs, file -> [(imported file, local name, original name)])."""
    if _IMPORTS.get("snap") is snap and _IMPORTS.get("n") == len(snap):
        return _IMPORTS["pairs"], _IMPORTS["names"]
    paths = set(snap)
    pairs: set[tuple[str, str]] = set()
    names: dict[str, list[tuple[str, str, str | None]]] = {}
    for p, f in snap.items():
        if f.skipped:
            continue
        for local, (spec, orig) in parse_imports(p, f.text).items():
            dst = resolve_module(spec, p, paths)
            if dst is None or dst == p:
                continue
            pairs.add((p, dst))
            if not local.startswith(REEXPORT):
                names.setdefault(p, []).append((dst, local, orig))
    _IMPORTS.update(snap=snap, n=len(snap), pairs=pairs, names=names)
    return pairs, names


def import_pairs(snap: Snapshot) -> set[tuple[str, str]]:
    """(importer, imported) snapshot file pairs, resolved by the import tables (cached per snapshot)."""
    return _imports(snap)[0]


_UNRESOLVED: dict = {}


def _unresolved_specs(snap: Snapshot) -> set[str]:
    """Y11-1b (D-41): the module names that the snapshot imports and that resolve to no indexed file. Their modules
    lie outside the indexed directories (cached per snapshot object)."""
    if _UNRESOLVED.get("snap") is snap and _UNRESOLVED.get("n") == len(snap):
        return _UNRESOLVED["specs"]
    paths = set(snap)
    specs: set[str] = set()
    for p, f in snap.items():
        if f.skipped:
            continue
        for spec, _orig in parse_imports(p, f.text).values():
            if resolve_module(spec, p, paths) is None:
                specs.add(spec)
    _UNRESOLVED.update(snap=snap, n=len(snap), specs=specs)
    return specs


def _outside_module(tok: str, snap: Snapshot) -> bool:
    """Y11-1b (D-41): `pkg.mod.sub.name` whose module path starts with a package the snapshot imports but that is not
    an indexed file (`from modules.knowledge.entities import public`): the name is defined outside the indexed
    directories, so it is unknown, not invented."""
    segs = [x for x in tok.split(".") if x]
    if len(segs) < 3:
        return False
    unresolved = _unresolved_specs(snap)
    return any(".".join(segs[:k]) in unresolved for k in range(2, len(segs)))


_INDEX: dict = {}


def _index(snap: Snapshot) -> tuple[set[str], str]:
    """Every word of the snapshot's text, and the joined text (cached per snapshot object)."""
    if _INDEX.get("snap") is snap and _INDEX.get("n") == len(snap):
        return _INDEX["words"], _INDEX["text"]
    texts = [f.text for f in snap.values() if not f.skipped]
    text = "\n".join(texts)
    words = set(re.findall(r"\w+", text))
    _INDEX.update(snap=snap, n=len(snap), words=words, text=text)
    return words, text


def resolved_calls(u: Understanding, snap: Snapshot, *, links: bool = False) -> set[tuple[str, str]]:
    """Function call pairs the code backs: every exact call, and every inferred call whose callee sits in the
    caller's own file or in a file the caller imports. An inferred call to another file that is not imported
    is a name guess and is left out. `links` adds the HTTP link edges (web client to route handler)."""
    pairs, _ = _imports(snap)
    out: set[tuple[str, str]] = set()
    for e in u.edges:
        if e.kind != "call" and not (links and e.kind == "link"):
            continue
        if e.conf == "exact":
            out.add((e.src, e.dst))
            continue
        fa, fb = u.functions.get(e.src), u.functions.get(e.dst)
        if fa is None or fb is None:
            continue
        if fb.path == fa.path or (fa.path, fb.path) in pairs:
            out.add((e.src, e.dst))
    return out


# ---- R1: diagram edges ----

def _entity(label: str, u: Understanding, snap: Snapshot, page_files: set[str]) -> tuple[str, str] | None:
    """A node label as a known thing: ("comp", key), ("file", path) or ("fn", id); None when unknown."""
    if label in u.components:
        return ("comp", label)
    for key, c in u.components.items():      # Y12-1: a component is drawn by its real directory
        if label == component_dir(c.files, key):
            return ("comp", key)
    if label in snap:
        return ("file", label)
    if label and "/" not in label:
        same = [p for p in snap if posixpath.basename(p) == label]
        if len(same) > 1:
            same = [p for p in same if p in page_files]
        if len(same) == 1:
            return ("file", same[0])
    fns = [f for f in u.functions.values()
           if f.path in page_files and label in (f.name, f.name.split(".")[-1])]
    if len(fns) == 1:
        return ("fn", fns[0].id)
    return None


def _backed(src: tuple[str, str], dst: tuple[str, str], u: Understanding, snap: Snapshot,
            index: dict[str, list[str]], calls: set[tuple[str, str]]) -> bool:
    pairs, names = _imports(snap)

    def files_of(ent):
        if ent[0] == "comp":
            return {p for p, f in snap.items() if f.component == ent[1]}
        if ent[0] == "file":
            return {ent[1]}
        return {u.functions[ent[1]].path}

    def fns_of(ent):
        if ent[0] == "fn":
            return {ent[1]}
        return {fid for p in files_of(ent) for fid in index.get(p, [])}

    sf, df = files_of(src), files_of(dst)
    sfn, dfn = fns_of(src), fns_of(dst)
    if dst[0] == "fn":
        fdef = u.functions[dst[1]]
        if any((s, dst[1]) in calls for s in sfn):
            return True
        if src[0] == "fn" and _reaches(src[1], dst[1], calls):      # a function through its own callees
            return True
        last = fdef.name.split(".")[-1]
        return any(dp == fdef.path and last in (local, orig)
                   for x in sf for dp, local, orig in names.get(x, []))
    if any((a, b) in pairs for a in sf for b in df):
        return True
    return any((s, d) in calls for s in sfn for d in dfn)


def _reaches(start: str, target: str, calls: set[tuple[str, str]], hops: int = 3) -> bool:
    frontier = {start}
    seen = {start}
    for _ in range(hops):
        frontier = {d for s, d in calls if s in frontier} - seen
        if target in frontier:
            return True
        seen |= frontier
    return False


def _node(tok: str) -> tuple[str, str | None] | None:
    m = _NODE.match(tok.strip())
    if m is None:
        return None
    ident, rest = m.group(1), m.group(2).strip()
    if len(rest) >= 2 and rest[0] + rest[-1] in ("[]", "()", "{}"):
        return ident, rest[1:-1].strip().strip('"').strip()
    return ident, None


def _contains(parent: str, child: str) -> bool:
    """Y13-1: a directory drawn to one of its own descendants is layout, not a dependency claim."""
    parent = parent.strip().rstrip("/")
    return bool(parent) and "/" in child and child.strip().startswith(parent + "/")


def check_diagrams(md: str, page_files: list[str], u: Understanding | None, snap: Snapshot,
                   log: list | None = None) -> tuple[str, int]:
    """Drop every drawn edge between two known things that no import or exact call backs. A graph block
    left with no edge is replaced by DIAGRAM_REMOVED_NOTE. Returns (text, edges removed)."""
    if u is None:
        return md, 0
    files = set(page_files)
    index: dict[str, list[str]] = {}
    for fid, f in u.functions.items():
        index.setdefault(f.path, []).append(fid)
    calls = resolved_calls(u, snap, links=True)
    removed = 0

    def block(m: re.Match) -> str:
        nonlocal removed
        lines = m.group(1).split("\n")
        if not lines or lines[0].split()[:1] not in (["graph"], ["flowchart"]):
            return m.group(0)
        declared: dict[str, str] = {}
        kept: list[str] = []
        edges = dropped = 0
        for ln in lines:
            parts = _ARROW.split(ln.strip())
            if len(parts) != 3:
                kept.append(ln)
                if parts and parts[0].strip() and not parts[0].strip().startswith(("subgraph", "end", "%%")):
                    left = _node(parts[0])
                    if left and left[1] is not None:
                        declared.setdefault(left[0], left[1])
                continue
            left = _node(parts[0])
            right = _node(re.sub(r"^\|[^|]*\|", "", parts[2].strip()))
            if left is None or right is None:
                kept.append(ln)
                continue
            edges += 1
            llabel = left[1] if left[1] is not None else declared.get(left[0], left[0])
            rlabel = right[1] if right[1] is not None else declared.get(right[0], right[0])
            if left[1] is not None:
                declared.setdefault(left[0], left[1])
            if right[1] is not None:
                declared.setdefault(right[0], right[1])
            a = _entity(llabel, u, snap, files)
            b = _entity(rlabel, u, snap, files)
            if _contains(llabel, rlabel) or a is None or b is None or a == b or _backed(a, b, u, snap, index, calls):
                kept.append(ln)
            else:
                dropped += 1
                _log(log, "diagram", ln.strip())
        removed += dropped
        if edges and dropped == edges:
            return DIAGRAM_REMOVED_NOTE
        if not dropped:
            return m.group(0)
        return "```mermaid\n" + "\n".join(kept) + "\n```"

    return _MERMAID.sub(block, md), removed


# ---- R2: identifiers in code spans ----

def _unit(md: str, pos: int) -> tuple[int, int] | None:
    """The span removed for a bad code span at `pos`: a table row, a list item, or one sentence."""
    ls = md.rfind("\n", 0, pos) + 1
    le = md.find("\n", pos)
    le = len(md) if le < 0 else le
    line = md[ls:le]
    st = line.strip()
    if not st or st.startswith(("#", "```")):
        return None
    if st.startswith("|") or _LIST_ITEM.match(st):
        return ls, min(le + 1, len(md))
    bounds = sorted(set([0] + _sent_ends(line) + [len(line)]))
    rel = pos - ls
    i = next(k for k in range(len(bounds) - 1) if bounds[k] <= rel < bounds[k + 1])
    s, e = ls + bounds[i], ls + bounds[i + 1]
    if not line[bounds[i]:bounds[i + 1]].strip():
        return None
    if line[:bounds[i]].strip() == "" and line[bounds[i + 1]:].strip() == "":
        return ls, min(le + 1, len(md))            # the whole line is this sentence
    if i == 0:                                     # first sentence: take the space after it too
        while e < le and md[e] == " ":
            e += 1
    return s, e


def _word(w: str, text: str) -> bool:
    return re.search(r"(?<!\w)" + re.escape(w) + r"(?!\w)", text) is not None


def _token(raw: str) -> str | None:
    s = raw.strip()
    m = _HTTP.match(s)
    if m:
        s = m.group(1)
    if len(s) < 3 or " " in s or not re.match(r"[A-Za-z_/]", s):
        return None
    s = re.sub(r"\(\)$", "", s)
    s = re.sub(r":\d+(?:-\d+)?$", "", s)
    return s if len(s) >= 3 else None


_DECL = re.compile(r"^[ \t]*(?:export\s+|default\s+|abstract\s+)*(?:class|interface|struct|type)\s+([A-Za-z_]\w*)",
                   re.M)
_MEMBER = re.compile(r"^[ \t]+(?:(?:public|private|protected|readonly|static|async|override)\s+)*(?:def\s+)?"
                     r"([A-Za-z_]\w*)\??\s*(?:[:=(]|$)", re.M)


def _members(u: Understanding, snap: Snapshot) -> tuple[dict[str, set[str]], dict[str, set[str]]]:
    """Owner name -> member names (a class or a module file stem owns its functions), and variable name ->
    class names, read from `name = Class(` or `name: Class` in the snapshot text."""
    mem: dict[str, set[str]] = {}
    for f in u.functions.values():
        parts = (f.qualified or f.name).split(".")
        if len(parts) >= 2:
            mem.setdefault(parts[-2], set()).add(parts[-1])
        stem = posixpath.basename(f.path).rsplit(".", 1)[0]
        mem.setdefault(stem, set()).add(f.name.split(".")[-1])
    _, text = _index(snap)
    decls = list(_DECL.finditer(text))            # fields and methods of each class, interface or type
    for k, d in enumerate(decls):
        end = decls[k + 1].start() if k + 1 < len(decls) else len(text)
        window = text[d.end():min(end, d.end() + 6000)]
        mem.setdefault(d.group(1), set()).update(m.group(1) for m in _MEMBER.finditer(window))
    var: dict[str, set[str]] = {}
    for v, cls in re.findall(r"(?<![\w.])([a-z_]\w*)\s*(?::\s*|=\s*)([A-Z]\w*)\b", text):
        var.setdefault(v, set()).add(cls)
    return mem, var


def _declares(body: str, name: str) -> bool:
    """Y3-5: `name` is declared or assigned in `body` (a field, an assignment, a def, a const)."""
    return re.search(r"^[ \t]*(?:(?:export|public|private|protected|static|readonly|async|def|const|let|var)\s+)*"
                     + re.escape(name) + r"\b\s*(?:[:=(]|$)", body, re.M) is not None


def _known(tok: str, names: set[str], words: set[str], text: str, paths: set[str],
           mem: dict[str, set[str]] | None = None, var: dict[str, set[str]] | None = None,
           cited: list[tuple[str, str]] = ()) -> bool:
    """`cited` holds (package name, text) of the files a row or line cites, for `package.field` names (Y3-5)."""
    if tok in names:
        return True
    if "*" in tok:                                  # Y11-1a: a glob (`_LOGIN_*`) names a set, not one identifier
        return True

    def occurs(w: str) -> bool:
        return w in names or all(part in words for part in re.findall(r"[A-Za-z0-9_]+", w)) and bool(w)

    if tok.startswith("/api/"):                     # route: every static segment is a word of the repository
        segs = [x for x in tok.split("/") if x and not x.startswith("{") and x not in ("api", "v1")]
        return all(occurs(x) or _word(x, text) for x in segs)
    if "/" in tok:                                  # path or directory: whole segments of a snapshot path, or its text
        t = tok.strip("/")                          # Y3-1: contiguous segments anywhere in the path
        return any(f"/{p}/".find(f"/{t}/") >= 0 for p in paths) or t in text
    if "." in tok and tok.rsplit(".", 1)[1] in _FILE_EXT:
        return occurs(tok) or tok in text
    segs = [x for x in tok.split(".") if x]
    if len(segs) >= 3:                              # three or more segments: as written, as adjacent pairs, or a module path
        dotted = ".".join(segs)
        pair_ok = all(_word(a + "." + b, text) or _word(a + "?." + b, text) for a, b in zip(segs, segs[1:]))
        mod_ok = any(any(p.endswith("/".join(segs[:k]) + ext) or ("/".join(segs[:k]) + "/") in p
                         for p in paths for ext in (".py", ".ts", ".tsx", ".js", ".jsx"))
                     and all(occurs(x) for x in segs[k:]) for k in range(2, len(segs) + 1))
        return _word(dotted, text) or pair_ok or mod_ok
    if len(segs) == 2:                              # Y2: as written, or the second name is a member of the first
        a, b = segs
        if _word(tok, text):
            return True
        if a[:1].isupper() and b[:1].islower():     # Y11-1a: `Component.prop` (props and handlers live in inline types)
            return True
        if any(a == pkg and _declares(body, b) for pkg, body in cited):   # Y3-5: the cited file's package
            return True
        mem, var = mem or {}, var or {}
        return b in mem.get(a, set()) or any(b in mem.get(c, set()) for c in var.get(a, set()))
    return occurs(tok)


def _follow_cites(md: str, e: int) -> list[tuple[int, int]]:
    """The Sources lines that come after a removed whole prose line ending at offset `e` (blank lines between
    are allowed): they cited that sentence and have no other prose above them, so they go with it."""
    out: list[tuple[int, int]] = []
    pos = e + 1 if e < len(md) and md[e] == "\n" else e
    while pos < len(md):
        le = md.find("\n", pos)
        le = len(md) if le < 0 else le
        st = md[pos:le].strip()
        if not st:
            pos = le + 1
            continue
        if not _cite_only(st):
            break
        out.append((pos, min(le + 1, len(md))))
        pos = le + 1
    return out


def _next_sentence(md: str, s: int, e: int) -> tuple[int, int, str] | None:
    """The sentence that follows the removed prose sentence (s, e) on the same line, as (start, end, text). None for a
    table row, list item, heading, fence, Sources line or a removal with nothing after it on its line."""
    ls = md.rfind("\n", 0, s) + 1
    le = md.find("\n", s)
    le = len(md) if le < 0 else le
    line = md[ls:le]
    st = line.strip()
    if not st or st.startswith(("#", "|", "```", "Sources:")) or _LIST_ITEM.match(st) or _cite_only(st):
        return None
    start = e - ls
    while start < len(line) and line[start] == " ":
        start += 1
    if start >= len(line):
        return None
    ends = [x for x in _sent_ends(line) if x > start]
    stop = ends[0] if ends else len(line)
    return ls + start, ls + stop, line[start:stop].strip()


def _dangling_after(md: str, s: int, e: int) -> tuple[int, int] | None:
    """Y11-3: the sentence that follows a removed prose sentence on the same line, when it opens with a pronoun or an
    opener (`It`, `Its`, `Also`, ...): its subject was the removed sentence. None for a table row, list item,
    heading, fence, Sources line or a removal with nothing after it on its line."""
    nxt = _next_sentence(md, s, e)
    if nxt is None or not _chain_led(nxt[2], md[s:e]) or _own_follow_up(nxt[2], md[s:e]):   # Z5-1: kept, judged already
        return None
    return nxt[0], nxt[1]


def _name_it(x: str, prev: str) -> str:
    """Z5-1: a kept "It also ..." whose removed antecedent opened with a code-span subject gets that subject for "It"."""
    m = re.match(r"`[^`\n]+`", prev.lstrip())
    return m.group(0) + x[2:] if m and re.match(r"It also\b", x) else x


def _remove_units(md: str, bad: list[tuple[int, int]], check: str, log: list | None) -> str:
    """Remove the units (sentences, rows, items) given as (start, end) spans of `md`; touching or overlapping
    units merge. A removed whole prose line takes the citation lines that follow it. Each unit's text goes to the
    log."""
    extra: list[tuple[int, int]] = []
    for s, e in bad:
        ls = md.rfind("\n", 0, s) + 1
        le = md.find("\n", s)
        le = len(md) if le < 0 else le
        line = md[ls:le].strip()
        if md[ls:s].strip() == "" and md[e:le].strip() == "" and line and not _HEADING.match(line)                 and not line.startswith(("|", "```")) and not _LIST_ITEM.match(line) and not _cite_only(line):
            extra.extend(_follow_cites(md, le))
    bad = [*bad, *extra]
    bad_in = list(bad)
    for s, e in bad:
        _log(log, check, md[s:e].strip())
    chain = [c for c in (_dangling_after(md, s, e) for s, e in bad) if c is not None and c not in bad]
    for s, e in chain:                             # Y11-3: the opener and pronoun rule after any removal
        _log(log, "dangling", md[s:e].strip())
    bad = sorted([*bad, *chain])
    merged: list[tuple[int, int]] = []             # adjacent units touch when a sentence takes its space
    for s, e in bad:
        if merged and (s < merged[-1][1] or (md[merged[-1][1]:s].strip() == "" and "\n" not in md[merged[-1][1]:s])):
            merged[-1] = (merged[-1][0], max(merged[-1][1], e))
        else:
            merged.append((s, e))
    edits = []
    for s, e in bad_in:                            # Z5-1: a kept "It also ..." takes the removed sentence's code subject
        nxt = _next_sentence(md, s, e)
        subject = re.match(r"`[^`\n]+`", md[s:e].lstrip())
        if (nxt and subject and _own_follow_up(nxt[2], md[s:e]) and nxt[2].startswith("It also")
                and not any(c <= nxt[0] < d for c, d in merged)):
            edits.append((nxt[0], nxt[0] + 2, subject.group(0)))
    for s, e in merged:
        ls = md.rfind("\n", 0, s) + 1
        le = md.find("\n", s)
        le = len(md) if le < 0 else le
        if e <= le and (md[ls:s].strip() == "" or (s > 0 and md[s - 1] == " " and md[e:e + 1] == " ")):
            while e < le and md[e] == " ":         # from the line start, or after a space (Z5-1): no double space
                e += 1
        edits.append((s, e, ""))
    return apply_edits(md, edits)


def _cited(md: str, pos: int, snap: Snapshot) -> list[tuple[str, str]]:
    """Y3-5: (package name, text) of each snapshot file that a code span on the same line (row) names."""
    ls = md.rfind("\n", 0, pos) + 1
    le = md.find("\n", pos)
    line = md[ls:le if le >= 0 else len(md)]
    out: list[tuple[str, str]] = []
    for m in _INLINE.finditer(line):
        t = _token(m.group(1))
        for p, f in snap.items():
            if t and not f.skipped and (p == t or p.endswith("/" + t)):
                out.append((posixpath.basename(posixpath.dirname(p)), f.text))
    return out


# Y4-2: the model's fact kinds, and their last segments (`action` of `ui.action`), as label words of a span
_KIND_WORDS = frozenset(FACT_KINDS) | {k.rsplit(".", 1)[-1] for k in FACT_KINDS if "." in k}


def _strip_kind(span: str) -> str | None:
    """`<kind>:<rest>` with a fact kind of the model (repeated while the rest starts with one): the rest, else None."""
    s, changed = span, False
    while True:
        head, sep, rest = s.partition(":")
        if not (sep and rest and head in _KIND_WORDS):
            break
        s, changed = rest, True
    return s if changed else None


def _unprefix(md: str, known_at: Callable[[str, int], bool]) -> str:
    """Y4-2: a code span `<kind>:<rest>` becomes `<rest>` when the rest is a known name (known_at(token, position)).
    Otherwise the span is left alone and the identifier check treats it as before."""
    scan = _FENCE.sub(lambda m: " " * len(m.group(0)), md)
    edits = []
    for m in _INLINE.finditer(scan):
        rest = _strip_kind(m.group(1))
        if rest is None:
            continue
        tok = _token(rest)
        if tok is not None and known_at(tok, m.start()):
            edits.append((m.start(), m.end(), f"`{rest}`"))
    return apply_edits(md, edits)


# ---- Y5-1: fact keys the model invents. The name a fact shows is one the code contains ----

_IDENT = re.compile(r"[A-Za-z_][\w.]*")
_ROW_NAME_ATTRS = ("name", "handler", "target", "field", "action")


def _occurs(name: str, text: str) -> bool:
    return re.search(r"(?<!\w)" + re.escape(name) + r"(?!\w)", text) is not None


def fn_name(f, u: Understanding) -> str | None:
    """The owning function of a fact by its qualified name (`Class.method` or `name`), None when unknown."""
    fn = u.functions.get(f.fn) if f.fn else None
    return None if fn is None else (fn.qualified or fn.name)


def real_name(f, u: Understanding, snap: Snapshot | None) -> str | None:
    """Y5-1: a name the code shows for a fact. The key counts when it occurs as written in the cited file; else
    the last segment of the key or an attribute name (`name`, `handler`, ...) when it occurs in the cited lines;
    else the owning function. None when nothing real is known (an internal key is never returned)."""
    sf = snap.get(f.path) if snap is not None else None
    if sf is not None and not sf.skipped:
        if _occurs(f.key, sf.text):
            return f.key
        cited = "\n".join(sf.lines[max(f.start, 1) - 1:f.end])
        # an attribute first (the real handler or field), then the last segment of the key (`goals.enabled`)
        for c in [*(str(f.attrs.get(k, "")) for k in _ROW_NAME_ATTRS), f.key.rsplit(".", 1)[-1]]:
            if _IDENT.fullmatch(c) and _occurs(c, cited):
                return c
    return fn_name(f, u)


def _key_facts(u: Understanding) -> dict[str, object]:
    out: dict[str, object] = {}
    for f in u.facts:
        out.setdefault(f.key, f)
    return out


_CALL_VERBS = frozenset({"runs", "calls", "invokes", "triggers", "through", "via"})
_DETERMINERS = frozenset({"the", "a", "an", "this", "that", "these", "those", "its", "their", "his", "her", "our",
                          "my", "your"})


def _segments(key: str) -> list[str]:
    return [s for s in re.split(r"[.:]", key) if s]


_STRING_LIT = re.compile(r"'[^'\n]*'|\"[^\"\n]*\"")
_LINE_COMMENT = re.compile(r"(?://|#).*")
# Y7-1: English stop words and common verbs or prepositions: not a distinctive name (`shell.sign.out` is not `out`)
_STOP_WORDS = frozenset({
    "about", "above", "after", "all", "and", "any", "are", "back", "before", "but", "can", "data", "default",
    "does", "done", "for", "from", "get", "has", "have", "here", "into", "item", "list", "main", "make", "may",
    "name", "new", "none", "not", "off", "one", "only", "onto", "our", "out", "over", "per", "put", "run", "set",
    "show", "some", "take", "that", "the", "their", "then", "this", "two", "type", "under", "until", "use", "value",
    "when", "will", "with", "without", "your", "add", "call", "load", "save", "send", "read", "write", "open",
    "close", "was", "were", "true", "false",
})
_VERBS = frozenset({
    "accept", "add", "apply", "call", "check", "checks", "create", "delete", "emit", "fetch", "filter", "get",
    "handle", "keep", "load", "lock", "map", "publish", "read", "reject", "remove", "render", "reads", "save",
    "select", "send", "set", "store", "update", "use", "uses", "validate", "validates", "write", "writes",
    "return", "returns", "consume", "persist", "stores", "updates", "deletes", "creates", "loads", "saves",
    "removes", "adds", "selects", "filters", "emits", "publishes", "persists", "locks", "rejects", "sends",
    "renders", "handles", "maps", "fetches", "keeps", "applies", "gets", "sets", "checks", "reads",
}) | _CALL_VERBS


def _distinctive(seg: str) -> bool:
    """Y7-1: a last segment that can name something: length >= 4, not a stop word or a common verb."""
    return len(seg) >= 4 and seg.lower() not in _STOP_WORDS and seg.lower() not in _VERBS


@functools.lru_cache(maxsize=256)
def _code_text(text: str) -> str:
    """The text without string literals and comments (a word there is not an identifier of the code)."""
    return _LINE_COMMENT.sub("", _STRING_LIT.sub("", text))


def _chain_in_code(key: str, text: str) -> bool:
    """Y7-2: the dotted key as a contiguous chain: `a.b.c`, or `a["b"]["c"]` (or `a['b']['c']`)."""
    segs = [x for x in key.split(".") if x]
    if len(segs) < 2:
        return False
    dotted = r"(?<!\w)" + r"\??\.".join(map(re.escape, segs)) + r"(?!\w)"
    bracket = (r"(?<!\w)" + re.escape(segs[0])
               + "".join(r"\s*\[\s*[\"']" + re.escape(x) + r"[\"']\s*\]" for x in segs[1:]) + r"(?!\w)")
    return re.search(dotted, text) is not None or re.search(bracket, text) is not None


def _key_real(f, u: Understanding, snap: Snapshot) -> bool:
    """Y7-2: a fact key is real when it occurs as written in its file (code or string literal), as a contiguous
    chain in code, or as a translation key of a catalogue (a dotted path of nested keys). Scattered words of the
    key do not count."""
    sf = snap.get(f.path)
    if sf is not None and not sf.skipped and (_occurs(f.key, sf.text) or _chain_in_code(f.key, sf.text)):
        return True
    return text_for_key(u, f.key, "en", f.path) is not None


def _last_segment_in_cited(f, snap: Snapshot) -> str | None:
    """Y6-1 rule 1 (Y7-1): the last segment of the key (split on `.` and `:`) when it is distinctive and occurs as
    an identifier in the cited lines (not in a string literal or a comment)."""
    sf = snap.get(f.path)
    segs = _segments(f.key)
    if sf is None or sf.skipped or not segs:
        return None
    cited = _code_text("\n".join(sf.lines[max(f.start, 1) - 1:f.end]))
    seg = segs[-1]
    return seg if _IDENT.fullmatch(seg) and _distinctive(seg) and _occurs(seg, cited) else None


def _label_phrase(f, u: Understanding) -> str | None:
    """Y6-1 rule 2 (Y7-3): the wording for a UI action: its label text, else the catalogue text of its label_key,
    else the humanised last segment of the label_key. The label is escaped."""
    if f.kind != "ui.action":
        return None
    label = f.attrs.get("label")
    if not isinstance(label, str) or not label.strip():
        key = str(f.attrs.get("label_key") or "")
        hit = text_for_key(u, key, "en", f.path) if key else None
        label = hit[0] if hit else " ".join(ident_words(key.rsplit(".", 1)[-1])) if key else ""
    if not label or not label.strip():
        return None
    esc = label.strip().replace("\\", "\\\\").replace('"', '\\"').replace("`", "\\`").replace("|", "\\|")
    comp = fn_name(f, u) or posixpath.basename(f.path)
    return f'the "{esc}" action in `{comp}`'


def _after_call_verb(left: str) -> bool:
    m = re.search(r"(\w+)\s*$", left)
    return m is not None and m.group(1).lower() in _CALL_VERBS


def _starts_sentence(prefix: str) -> bool:
    """True when the text before a span, in its sentence, holds no word but determiners (the span is the subject)."""
    sent = re.split(r"[.!?]\s+", prefix)[-1]
    sent = re.sub(r"^\s*(?:[-*+]|\d+[.)])\s+", "", sent)
    return all(w in _DETERMINERS for w in re.findall(r"\w+", sent.lower()))


def _drop_parenthesis(md: str, s: int, e: int, ls: int, le: int) -> tuple[int, int, str] | None:
    """Y6-1 rule 6: a parenthesis holding only the span is dropped with it, unless the span is the subject."""
    lp = md[ls:s].rstrip()
    right = md[e:le]
    if not (lp.endswith("(") and right.lstrip().startswith(")")):
        return None
    open_at = ls + len(lp) - 1
    pre = md[ls:open_at]
    if _starts_sentence(pre):
        return None
    last = re.search(r"(\w+)\s*$", pre)
    if last is not None and last.group(1).lower() in _VERBS:    # Y7-4: the span is the object of this verb
        return None
    start = open_at - (len(pre) - len(pre.rstrip(" ")))
    close = e + (len(right) - len(right.lstrip()))
    return start, close + 1, ""


def _rewrite_span(md: str, s: int, e: int, f, u: Understanding, snap: Snapshot) -> tuple[int, int, str] | None:
    """Y6-1 replacement of one code span that is a fact key the repository does not contain, first match wins:
    1 the last segment in the cited lines (a key whose every segment is in the cited file is kept: None);
    2 a UI action with a label -> the "<label>" action in `<component or file>`;
    3 a rule fact with a known function -> a check in `<fn>`;
    4 another fact with a known function -> `<fn>`, or "the handler in `<fn>`" after a call verb;
    5 a table cell that is only the span -> rules 1-2, else an em dash; a cell with other text -> rules 1-4;
    6 nothing applies -> a parenthesis holding only the span is dropped; else None: the unit is removed."""
    if _key_real(f, u, snap):
        return None
    ls = md.rfind("\n", 0, s) + 1
    le = md.find("\n", e)
    le = len(md) if le < 0 else le
    left = md[ls:s]
    seg = _last_segment_in_cited(f, snap)
    label = _label_phrase(f, u)
    if re.search(r"\|\s*$", left) and re.match(r"\s*\|", md[e:le]):      # the span is a whole table cell
        if seg:
            return s, e, f"`{seg}`"
        return s, e, label or "—"
    fn = fn_name(f, u)
    if seg:
        text = f"`{seg}`"
    elif label:
        text = label
    elif fn and f.kind.startswith("rule."):
        text = f"a check in `{fn}`"
    elif fn:
        text = f"the handler in `{fn}`" if _after_call_verb(left) else f"`{fn}`"
    else:
        return _drop_parenthesis(md, s, e, ls, le)
    prefix = re.sub(r"^\s*(?:[-*+]|\d+[.)])\s+", "", left)
    if prefix.strip() == "" or re.search(r"[.!?]\s+$", prefix):
        text = text[0].upper() + text[1:]
    return s, e, text


def _invented(span: str, repo_text: str, known_at: Callable[[str, int], bool], pos: int) -> bool:
    """A name-like span that does not occur as written in the repository. A route or path keeps the identifier
    check's own rule (its segments are words of the repository), since its literal form is not in the code."""
    if "/" in span:
        tok = _token(span)
        return tok is not None and not known_at(tok, pos)
    return not _occurs(span, repo_text)


def _rewrite_keys(md: str, u: Understanding, snap: Snapshot, known_at: Callable[[str, int], bool],
                  rewrites: list, made: set[str]) -> str:
    """Y5-1: each code span equal to a fact key that is invented (_invented) is rewritten (see _rewrite_span).
    Literal occurrence, not known_at, for a dotted or underscore name: a key whose words all appear is still invented.
    The code spans a rewrite writes go to `made`: they come from the code, so the identifier check keeps them."""
    facts = _key_facts(u)
    _, repo_text = _index(snap)
    scan = _FENCE.sub(lambda m: " " * len(m.group(0)), md)
    edits = []
    for m in _INLINE.finditer(scan):
        f = facts.get(m.group(1))
        if f is None or not _invented(m.group(1), repo_text, known_at, m.start()):
            continue
        edit = _rewrite_span(md, m.start(), m.end(), f, u, snap)
        if edit is not None:
            s, e, text = edit
            edits.append((s, e, text))
            made.update(re.findall(r"`([^`]+)`", text))
            rewrites.append({"from": md[s:e].strip(), "to": text})
    return apply_edits(md, edits)


# Y12-4b: regex syntax (a backslash, an anchor, an alternation bar, a quantifier or a character class with a range)
_EXPRESSION = re.compile(r"\w\(|\.\.\.|…")        # a call with arguments or an elision (a space is already no name)
_REGEX_SPAN = re.compile(r"[\\^$|+?]|\{\d|\[[^\]]*[-\\^][^\]]*\]")


def check_identifiers(md: str, u: Understanding | None, snap: Snapshot,
                      log: list | None = None, rewrites: list | None = None, *,
                      whole_repo: bool = True) -> tuple[str, int]:
    """Remove the sentence, table row or list item of every code span that looks like an identifier, a
    path, a directory or a route and does not occur in the repository (the Understanding's names, the
    snapshot's paths, or the words of the snapshot's text). Spans in fenced code are not checked.
    Y4-2: a `<kind>:<rest>` span is first rewritten to `<rest>` when that rest is a known name.
    Y5-1: a span that is a fact key the repository does not contain is rewritten first (`_rewrite_keys`); each
    rewrite goes to `rewrites` as {from, to}."""
    if u is None:
        return md, 0
    words, text = _index(snap)
    names: set[str] = set()
    for key, c in u.components.items():
        names.update({key, key.split("/")[-1]})
        where = component_dir(c.files, key)         # Y12-1: the real directory is a known name too
        names.update({where, where.split("/")[-1]})
    for f in u.functions.values():
        last = f.name.split(".")[-1]
        names.update({f.name, f.name.split(".")[0], last, f.qualified, f.qualified.split(".")[-1]})
    for p in snap:
        base = posixpath.basename(p)
        names.update({p, base, base.rsplit(".", 1)[0]})
    paths = set(snap)
    mem, var = _members(u, snap)

    made: set[str] = set()                          # Y6: spans a rewrite wrote; they are known, not removed
    facts = _key_facts(u)

    def known_at(tok: str, pos: int) -> bool:
        if tok in made:
            return True
        if not whole_repo and _outside_module(tok, snap):   # Y11-1b (D-41): a partial run cannot see that module
            return True
        # Y6-1 rule 1 exception: a fact key whose every segment occurs in its cited file is real, so it is not removed
        f = facts.get(tok)
        if f is not None and _key_real(f, u, snap):
            return True
        cited = _cited(md, pos, snap) if tok.count(".") == 1 and "/" not in tok else ()
        return _known(tok, names, words, text, paths, mem, var, cited)

    md = _unprefix(md, known_at)
    md = _rewrite_keys(md, u, snap, known_at, rewrites if rewrites is not None else [], made)
    scan = _FENCE.sub(lambda m: " " * len(m.group(0)), md)     # same length: positions stay valid
    bad: list[tuple[int, int]] = []
    for m in _INLINE.finditer(scan):
        tok = _token(m.group(1))
        if tok is None or _EXPRESSION.search(m.group(1).strip().removesuffix("()")):   # Z4-2: an expression is not a name
            continue
        if known_at(tok, m.start()):
            continue
        assignment = re.fullmatch(r"([A-Za-z_]\w*)=([\w.-]+)", tok)
        if assignment:
            key, value = map(re.escape, assignment.groups())
            if re.search(rf"""\b{key}(?:[ \t]*:[ \t]*\w+)?[ \t]*=[ \t]*(?:(["']){value}\1|{value}(?![\w.-]))""", text):
                continue
        if _REGEX_SPAN.search(m.group(1)) and md[md.rfind("\n", 0, m.start()) + 1:].lstrip().startswith("|"):
            continue                                # Y12-4b: a regex in a table cell is a pattern, not a name
        unit = _unit(md, m.start())
        if unit is not None and unit not in bad:
            bad.append(unit)
    return _remove_units(md, bad, "identifier", log), len(bad)


# ---- Y2-3: call pairs by body text ----

def _body(u: Understanding, snap: Snapshot, fid: str) -> str | None:
    """The text of a function's lines, or None when its range is unknown (path not read, or bad lines)."""
    f = u.functions[fid]
    sf = snap.get(f.path)
    if sf is None or sf.skipped or not 1 <= f.start <= f.end <= len(sf.lines):
        return None
    return "\n".join(sf.lines[f.start - 1:f.end])


# Y7-6: `f` reads `x` through `g`: the code span before "through" or "via" is the object of the verb, not a noun
_NEAR_THROUGH = re.compile(r"`\s+(?:through|via)\s*$", re.I)
_CLAIM_BREAK = re.compile(r"[,;()]")                                  # Y11-2: a clause, list or bracket ends the subject
_ROUTE_GAP = re.compile(r"\b(?:GET|POST|PUT|PATCH|DELETE)\s+`")       # Y11-2: "(POST `/api/...`)" between two handlers
def check_call_pairs(md: str, u: Understanding | None, snap: Snapshot,
                     log: list | None = None) -> tuple[str, int]:
    """Remove a sentence that says a function `f` calls, uses or delegates to a function `g`: two known functions
    in code spans, with a call verb between them (Y7-6: or a verb that reads as a call, `reads ... through`, a word
    or two before `g`). The claim goes when g's name is not in f's body nor in the body of any function f's body
    names (two levels, by text). An unknown line range keeps the sentence."""
    if u is None:
        return md, 0
    by_name: dict[str, set[str]] = {}
    for fid, f in u.functions.items():
        sf = snap.get(f.path)
        if sf is None or sf.skipped:          # Y11-2: only a function defined in the indexed snapshot ends a claim
            continue
        for n in {f.name, f.qualified, f.name.split(".")[-1]}:
            by_name.setdefault(n, set()).add(fid)

    def resolve(span: str) -> str | None:
        ids = by_name.get(span.strip().removesuffix("()"), set())
        return next(iter(ids)) if len(ids) == 1 else None

    bad: list[tuple[int, int]] = []
    fence = False
    pos = 0
    for line in md.split("\n"):
        start, pos = pos, pos + len(line) + 1
        st = line.strip()
        if st.startswith("```"):
            fence = not fence
            continue
        if fence or not st or st.startswith(("#", "|")):
            continue
        off = len(line) - len(_LIST_ITEM.sub("", line, count=1)) if _LIST_ITEM.match(st) else 0
        body_line = line[off:]
        ends = [off] + [off + x for x in _sent_ends(body_line)] + [len(line)]     # offsets in `line`
        spans = [(m.start() + off, m.end() + off, resolve(m.group(1))) for m in _INLINE.finditer(body_line)]
        for a, b in zip(ends, ends[1:]):
            found = [(s, e, fid) for s, e, fid in spans if fid and a <= s < b]
            for (s1, e1, f_id), (s2, e2, g_id) in zip(found, found[1:]):
                gap = line[e1:s2]
                near = _INLINE.sub(" ", gap)                                     # the words between, spans dropped
                near_ok = bool(_CALL_GAP.match(gap) and len(gap) <= 60) or bool(_NEAR_THROUGH.search(gap))
                # Y8-2a: "X <verb> ... through|via|using Y": the verb is the claim, Y is its object
                # and X is the subject: a span that is itself the object of a preposition (`read ... through X`) is not
                # Y11-2: X must be the subject of the claim: no clause, list or bracket between X and the verb, and no
                # HTTP route written in the gap (a route-level description is not a function-to-function claim)
                via_ok = bool(_VIA_TAIL.search(near.strip())) and len(gap) <= 80 and _has_verb(near) \
                    and not _OBJECT_LEAD.search(line[:s1]) and not _CLAIM_BREAK.search(near)
                if f_id == g_id or not (near_ok or via_ok) or _ROUTE_GAP.search(gap):
                    continue
                if (near_ok and _calls_unbacked(u, snap, f_id, g_id)) or \
                        (via_ok and _one_hop_unbacked(u, snap, f_id, g_id)):
                    unit = _unit(md, start + s2)
                    if unit is not None and unit not in bad:
                        bad.append(unit)
    return _remove_units(md, bad, "call_pair", log), len(bad)


def _calls_unbacked(u: Understanding, snap: Snapshot, f_id: str, g_id: str) -> bool:
    """True when f's body (and the bodies of the functions it names, one more level) never names g. Any
    unknown range needed for that answer keeps the claim (False)."""
    fb, gb = _body(u, snap, f_id), _body(u, snap, g_id)
    if fb is None or gb is None:
        return False
    g_last = u.functions[g_id].name.split(".")[-1]
    if _word(g_last, fb):
        return False
    for h_id, h in u.functions.items():
        if h_id in (f_id, g_id) or not _word(h.name.split(".")[-1], fb):
            continue
        hb = _body(u, snap, h_id)
        if hb is None:
            return False
        if _word(g_last, hb):
            return False
    return True


# ---- R3: meta-text and cut lines ----

def _cut_ends(lines: list[str]) -> list[int]:
    """Index of the last non-blank line of each H2 section (and of the page), outside fences."""
    heads: list[int] = []
    fence = False
    for i, ln in enumerate(lines):
        if ln.strip().startswith("```"):
            fence = not fence
        elif not fence and ln.startswith("## "):
            heads.append(i)
    out = []
    for b in heads + [len(lines)]:                 # each section ends before the next H2 (or at the page end)
        j = b - 1
        while j >= 0 and not lines[j].strip():
            j -= 1
        if j >= 0 and not lines[j].startswith("## "):
            out.append(j)
    return out


def _cut_line(lines: list[str], j: int) -> str | None | bool:
    """Replacement for a cut section-end line: a string, None to remove the line, False to keep it.
    A table row whose pipe count differs from its header, a Sources line without its closing bracket, and
    a prose line ending in a comma or a word (no sentence end) are cut. Only the unfinished last sentence
    of a prose line goes; the line goes when no sentence is left."""
    ln = lines[j]
    st = ln.strip()
    if st.startswith("|"):
        top = j
        while top - 1 >= 0 and lines[top - 1].strip().startswith("|"):
            top -= 1
        return None if lines[top].count("|") != ln.count("|") else False
    if st.startswith("Sources:"):
        return False if st.endswith(")") else None
    if st.startswith(("#", "```", ">", "<")) or _LIST_ITEM.match(st):
        return False
    if not (st[-1] in ",(/-" or st[-1].isalnum()):
        return False                               # ends with punctuation or a closing mark: complete
    ends = _sent_ends(ln)
    return ln[:ends[-1]].rstrip() if ends and ends[-1] < len(ln) else None


def _cut_lines(md: str, log: list | None = None) -> tuple[str, int]:
    lines = md.split("\n")
    changed = 0
    for j in sorted(_cut_ends(lines), reverse=True):
        rep = _cut_line(lines, j)
        if rep is False:
            continue
        changed += 1
        if rep is None:
            _log(log, "meta", lines[j].strip())
            del lines[j]
        else:
            _log(log, "meta", lines[j][len(rep):].strip())
            lines[j] = rep
    return "\n".join(lines), changed


def _clause_pieces(body: str) -> list[tuple[str, str]]:
    """(separator before, clause) for each clause of a sentence body. A separator inside a code span or inside
    parentheses does not split."""
    mask = _code_mask(body)
    depth_at: list[int] = []
    depth = 0
    for k, ch in enumerate(body):
        if not mask[k]:
            if ch == "(":
                depth += 1
            elif ch == ")" and depth > 0:
                depth -= 1
        depth_at.append(depth)
    cuts = [m for m in _CLAUSE_SEP.finditer(body) if not mask[m.start()] and depth_at[m.start()] == 0]
    pieces: list[tuple[str, str]] = []
    sep, start = "", 0
    for m in cuts:
        pieces.append((sep, body[start:m.start()].strip()))
        sep, start = m.group(0), m.end()
    pieces.append((sep, body[start:].strip()))
    return [(s, t) for s, t in pieces if t]


def _split_sentence(sent: str) -> tuple[str, list[tuple[str, str]], str]:
    """(bold lead-in label, clauses as (separator before, text), end mark) of one sentence."""
    label_m = _LABEL.match(sent)
    label = label_m.group(0) if label_m else ""
    body = sent[len(label):]
    end_m = re.search(r"[.!?]+$", body)
    end = end_m.group(0) if end_m else ""
    body = body[:end_m.start()] if end_m else body
    return label, _clause_pieces(body), end


def _rebuild(sent: str, label: str, pieces: list[tuple[str, str]], flags: list[bool], end: str, check: str,
             log: list | None) -> str | None:
    """Keep the clauses that are not flagged. Unchanged sentence when none is flagged, None when all are (logged
    whole). Else the kept clauses: the first capitalised, adjacent kept clauses keep their separator, a gap becomes
    a full stop, the bold lead-in stays with the kept text. Each removed clause is logged under `check`."""
    if not any(flags):
        return sent
    if all(flags):
        _log(log, check, sent)
        return None
    out, prev = "", None
    for i, ((sep, t), f) in enumerate(zip(pieces, flags)):
        if f:
            _log(log, check, t + (end if i == len(pieces) - 1 else ""))
            continue
        if prev is None:
            out = t[:1].upper() + t[1:]
        elif prev == i - 1:
            out += sep + t
        else:
            out += ". " + t[:1].upper() + t[1:]
        prev = i
    return label + out + (end or ".")


def _clean_sentence(sent: str, log: list | None = None) -> str | None:
    """Y3-2: remove only the meta clauses of one sentence (see _rebuild). Returns the sentence unchanged when no
    clause is meta, None when every clause is meta."""
    label, pieces, end = _split_sentence(sent)
    flags = [_is_meta(t) for _, t in pieces]
    for i in range(1, len(pieces)):             # "X does not Y, but not Z": an elliptical "but not" after meta is meta
        if flags[i - 1] and re.match(r"(?:not|no|nor|none|any|neither)\b", pieces[i][1], re.I) \
                and pieces[i][0].lower().rstrip().endswith("but"):
            flags[i] = True
    return _rebuild(sent, label, pieces, flags, end, "meta", log)


_LIST_HEAD = re.compile(r"^\s*(?:(?:[-*+]|\d+[.)])\s+)?")


_SAME_AS_PREV = re.compile(r"\b(?:do|does|did) so\b|\bthe same\b|\blikewise\b|\bas well\b")   # X12-4


def _own_follow_up(x: str, prev: str) -> bool:
    """X12-4, Z5-1: "It also ..." after a removed sentence whose subject it names (the same pronoun, or a code span
    subject) is its own checkable claim, not a dangling one. "does so", "the same", "likewise", "as well" are not."""
    lead = re.match(r"(It|They)\b", x)
    if lead is None or _SAME_AS_PREV.search(x):
        return False
    pl = re.match(r"(It|They)\b", prev)
    # Z5-1: after a code-span subject only "It also ..." (an added claim) is its own; "It first/then ..." elaborates the removed one
    return (pl is not None and pl.group(1) == lead.group(1)) or (prev.lstrip().startswith("`") and re.match(r"(?:It|They) also\b", x) is not None)


def _map_sentences(md: str, fn: Callable[[str], str | None], log: list | None = None) -> tuple[str, int]:
    """Y8: apply fn to every sentence of every prose or list line (not headings, tables, fences, Sources lines).
    fn returns the sentence (changed or not) or None to drop it. A line with no sentence left goes. Returns
    (text, lines changed); unchanged text comes back as it was. Y10-5: a sentence that opens with a dangling
    opener (`_OPENER`) goes when the sentence before it was removed."""
    out: list[str] = []
    fence = False
    changed = 0
    for ln in md.split("\n"):
        st = ln.strip()
        if st.startswith("```"):
            fence = not fence
            out.append(ln)
            continue
        if fence or not st or st.startswith(("#", "|", "Sources:")) or _cite_only(st):
            out.append(ln)
            continue
        head = _LIST_HEAD.match(ln).group(0)
        sents = _split_sents(ln[len(head):])
        res: list[str | None] = []
        prev_gone = False
        prev_x = ""
        for x in sents:
            if prev_gone and _chain_led(x, prev_x):          # Y13-4: pronoun and opener sentences, every removal path
                # X12-4: a same-pronoun follow-up ("It also ...") that the check itself keeps is its own true statement
                if _own_follow_up(x, prev_x) and ((y := fn(x)) is None or y == x):   # a check that drops it logs it itself
                    res.append(y if y is None else _name_it(y, prev_x))
                else:
                    _log(log, "dangling", x)
                    res.append(None)
            else:
                res.append(fn(x))
            prev_gone = res[-1] is None
            prev_x = x
        if all(r == x for r, x in zip(res, sents)):
            out.append(ln)
            continue
        changed += 1
        kept = [r for r in res if r]
        if kept:
            out.append(head + " ".join(kept))
    return "\n".join(out), changed


# Y8-6d: a sentence that opens with a pronoun and a verb has its subject in the sentence before it
# Y9-7: a follow-up that depends on the sentence before it (pronoun, ordinal, Both, Each of these)
_PRONOUN_LED = re.compile(r"^(?:(?:It|This|These|They|That|Such|Their|Those)\b|The (?:first|second|third|latter|former)\b"
                          r"|Both\b|Each of these\b|(?:Within|Of|Among) (?:those|these)\b)")   # Z4-5
# Y10-5: openers that only make sense after the sentence before them; they go with that sentence
_OPENER = re.compile(r"^(?:Its|None|As an example|Also|also|Therefore|therefore|Thus|Hence|In addition|This means)\b")
# Y12-4a: an opener that names the page's own subject ("This component ...", and "Its ..." on a one-subject page) has
# no antecedent in the sentence before it, so a removal there does not take it along
_SUBJECT_OPENER = re.compile(r"^This (?:component|module|package|page|library|service|app|application|project|"
                             r"repository)\b")
ONE_SUBJECT: ContextVar[bool] = ContextVar("one_subject", default=False)   # set by validate._clean
# Y14-3: openers whose referent is a sentence or clause before them ("Their folders", "Those sections", "This section")
_REFERENT_LED = re.compile(r"^(?:Their|Those sections|This section)\b")
# Z4-5: "this <noun>" inside a sentence whose antecedent sentence was removed, when the noun was in that sentence
_THIS_NOUN = re.compile(r"\bthis\s+([a-z]{3,})\b", re.I)
_PAGE_NOUNS = frozenset({"component", "module", "package", "page", "library", "service", "app", "application", "project",
                         "repository", "section", "time", "case", "way", "run"})


def _subject_led(text: str) -> bool:
    return bool(_SUBJECT_OPENER.match(text)) or (ONE_SUBJECT.get() and re.match(r"Its\b", text) is not None)


def _this_ref(text: str, gone: str) -> bool:
    """Z4-5: `text` says "this <noun>" and the removed sentence `gone` has that noun (the antecedent)."""
    low = gone.lower()
    return any(m.group(1).lower() not in _PAGE_NOUNS and re.search(r"\b" + m.group(1).lower() + r"s?\b", low)
               for m in _THIS_NOUN.finditer(text))


def _chain_led(text: str, gone: str = "") -> bool:
    """A pronoun or opener sentence that depends on the sentence before it (Y8-6d, Y10-5, Y11-3). Z4-5: `gone` is the
    removed sentence before it; a "this <noun>" of `text` whose noun it holds depends on it too."""
    if _subject_led(text):
        return False
    return bool(_PRONOUN_LED.match(text) or _OPENER.match(text) or (gone and _this_ref(text, gone)))


def _opener_led(text: str) -> bool:
    return bool(_OPENER.match(text)) and not _subject_led(text)


def _adopt_cites(out: list[str], st: str) -> None:
    """Y10b-2: the citations of a Sources line whose paragraph was removed go to the paragraph before it: merged into
    that paragraph's Sources line, or attached as its Sources line. Under a heading, a table or a fence there is no
    paragraph of the same section, so they are dropped."""
    cites = _CITE_ONE.findall(_BARE_CITE.sub(r"[\1]()", st))
    p = next((k for k in range(len(out) - 1, -1, -1) if out[k].strip()), None)
    if not cites or p is None:
        return
    prev = out[p].strip()
    indent = out[p][: len(out[p]) - len(out[p].lstrip())]
    if prev.startswith("Sources:"):
        out[p] = indent + "Sources: " + ", ".join(dict.fromkeys([*_CITE_ONE.findall(prev), *cites]))
    elif not prev.startswith(("#", "|", "```", ">")):
        out.insert(p + 1, indent + "Sources: " + ", ".join(dict.fromkeys(cites)))


def strip_meta(md: str, log: list | None = None) -> tuple[str, int]:
    """Drop lines and sentences in which the model talks about its task, then cut-off section ends.
    Fenced code, headings, tables and Sources lines are not touched by the sentence rule, except (Y8-7e) a Sources
    line that directly follows a prose line removed whole goes with it. Y8-6d: a pronoun sentence right after a
    removed sentence goes too. Returns (text, lines removed or changed)."""
    out: list[str] = []
    removed = 0
    fence = False
    orphan = False     # Y8-7e: the last prose line was removed whole
    pronoun = False    # Y8-6d: the last sentence was removed
    for ln in md.split("\n"):
        st = ln.strip()
        if st.startswith("```"):
            fence = not fence
            out.append(ln)
            orphan = pronoun = False
            continue
        if fence or not st:
            out.append(ln)
            continue
        if st.startswith(("#", "|")):
            out.append(ln)
            orphan = pronoun = False
            continue
        if st.startswith("Sources:"):
            if orphan:
                removed += 1
                _log(log, "meta", st)
                _adopt_cites(out, st)
                continue
            out.append(ln)
            continue
        if _META_LINE.match(st):
            removed += 1
            _log(log, "meta", st)
            orphan = True
            pronoun = True
            continue
        cleaned: list[str | None] = []
        flag = pronoun
        partial = False
        prev = ""
        for x in _split_sents(st):
            if (flag and _chain_led(x, prev) and not (re.match(r"(?:These|They|It)\b", x) and any(c is not None for c in cleaned))) \
                    or (partial and _opener_led(x)):   # Z5-1: a kept earlier sentence carries the referent of These/They/It
                _log(log, "meta", x)
                cleaned.append(None)
                partial = False
                flag = True
                prev = x
                continue
            y = _clean_sentence(x, log)
            if y is not None and y != x and _REFERENT_LED.match(y):   # Y14-3: its referent was in the removed clause
                _log(log, "meta", y)
                y = None
            cleaned.append(y)
            prev = x
            flag = y is None
            partial = y is not None and y != x      # Y13-4: a clause went; a strict opener after it lost its subject
        sents = _split_sents(st)
        if any(y is None or y != x for x, y in zip(sents, cleaned)):
            removed += 1
            kept = [y for y in cleaned if y is not None]
            if kept:
                out.append(ln[: len(ln) - len(ln.lstrip())] + " ".join(kept))
            orphan = not kept
            pronoun = flag
            continue
        out.append(ln)
        orphan = pronoun = False
    text, cut = _cut_lines("\n".join(out), log)
    return text, removed + cut


# ---- Y7: exact duplicate sentences ----

_CITE_NORM = re.compile(r"\[[^\[\]\n]*\]\(\)")


_NEAR_DUP = 0.9   # Y9-8: Jaccard overlap of the normalised word sets at which two sentences are one
_NEAR_DUP_SPANS = 0.8   # Y10-8: at this overlap two sentences are one when they name the same code spans
_EXACT_MIN_WORDS = 5    # Y10-8: an identical sentence of this many words is a repeat (was 8)


def _same(k: tuple, toks: set[str], spans: frozenset[str]) -> bool:
    """Y9-8 / Y10-8: the kept sentence k and the new one are one sentence: Jaccard >= 0.9, or >= 0.8 with the same
    code spans."""
    j = len(k[2] & toks) / len(k[2] | toks)
    return j >= _NEAR_DUP or (j >= _NEAR_DUP_SPANS and k[3] == spans)


def _near_drops(parts: dict[int, list[str]], drop: set[tuple[int, int]],
                purpose_at: dict[int, bool]) -> set[tuple[int, int]]:
    """Y9-8: sentences (8 words or more, not already dropped) whose word sets overlap an earlier kept sentence at
    0.9 or more, or at 0.8 or more with the same code spans (Y10-8). A Purpose copy gives way to a body copy;
    otherwise the later sentence goes."""
    kept: list[tuple[tuple[int, int], bool, set[str], frozenset[str]]] = []
    out: set[tuple[int, int]] = set()
    for i in sorted(parts):
        for j, fr in enumerate(parts[i]):
            words = re.findall(r"\w+", _CITE_NORM.sub("", fr).lower())
            if (i, j) in drop or len(words) < 8:
                continue
            toks, pur = set(words), purpose_at.get(i, False)
            spans = frozenset(m.group(1) for m in _INLINE.finditer(fr))
            hit = next((k for k in kept if _same(k, toks, spans)), None)
            if hit is None:
                kept.append(((i, j), pur, toks, spans))
            elif hit[1] and not pur:
                out.add(hit[0])
                kept.remove(hit)
                kept.append(((i, j), pur, toks, spans))
            else:
                out.add((i, j))
    return out


def drop_duplicate_sentences(md: str, log: list | None = None) -> tuple[str, int]:
    """Drop an exact repeat (case, spacing and citations ignored) of a sentence of 8 words or more on one page.
    Prose lines only (not headings, tables, lists, fences, Sources lines). When one copy stands in the Purpose
    section, the Purpose copy goes; else the later copy goes. A paragraph left with only its Sources line loses
    that line too. Returns (text, sentences removed)."""
    lines: list[str | None] = md.split("\n")
    fence = False
    sec = ""
    occ: dict[str, list[tuple[int, int, bool]]] = {}
    parts: dict[int, list[str]] = {}
    purpose_at: dict[int, bool] = {}
    for i, ln in enumerate(lines):
        st = ln.strip()
        if st.startswith("```"):
            fence = not fence
            continue
        if not fence and st.startswith("## "):
            sec = st[3:].strip()
        if fence or not st or st.startswith(("#", "|", "Sources:", ">", "<")) or _LIST_ITEM.match(st):
            continue
        merged: list[str] = []
        for fr in _split_sents(st):
            if merged and not _CITE_NORM.sub("", fr).strip():     # a citation-only piece belongs to the sentence before
                merged[-1] += " " + fr
            else:
                merged.append(fr)
        parts[i] = merged
        purpose_at[i] = sec == PURPOSE
        for j, fr in enumerate(merged):
            key = " ".join(_CITE_NORM.sub("", fr).lower().split())
            if len(key.split()) >= _EXACT_MIN_WORDS:
                occ.setdefault(key, []).append((i, j, sec == PURPOSE))
    drop: set[tuple[int, int]] = set()
    for hits in occ.values():
        if len(hits) < 2:
            continue
        body = [h for h in hits if not h[2]]
        victims = [h for h in hits if h[2]] if body and len(body) < len(hits) else hits[1:]
        drop.update((i, j) for i, j, _ in victims)
    drop |= _near_drops(parts, drop, purpose_at)                  # Y9-8
    chained: set[tuple[int, int]] = set()
    for i in parts:                                                # Y10-5: an opener after a dropped sentence goes
        for j in range(len(parts[i]) - 1):
            if (i, j) in drop and _chain_led(parts[i][j + 1], parts[i][j]):
                drop.add((i, j + 1))
                chained.add((i, j + 1))
    if not drop:
        return md, 0
    for i, j in sorted(drop):
        _log(log, "dangling" if (i, j) in chained else "duplicate", parts[i][j])
    emptied: set[int] = set()
    for i in {i for i, _ in drop}:
        keep = [fr for j, fr in enumerate(parts[i]) if (i, j) not in drop]
        lead = lines[i][: len(lines[i]) - len(lines[i].lstrip())]
        lines[i] = lead + " ".join(keep) if keep else None
        if not keep:
            emptied.add(i)
    out: list[str] = []
    block: list[str | None] = []
    for ln in [*lines, ""]:
        if ln is not None and not ln.strip():
            gone = any(x is None for x in block) and all(x is None or x.strip().startswith("Sources:") for x in block)
            out.extend(x for x in ([] if gone else block) if x is not None)
            out.append(ln)
            block = []
        else:
            block.append(ln)
    out.pop()
    return "\n".join(out), len(drop)


# ---- Y2-1: tidy after removal (one run after every removing check) ----

_ITEM_START = re.compile(r"^(?:[-*+]|\d+[.)])(?:\s|$)")


def _line_kinds(lines: list[str]) -> list[str]:
    """blank, heading, table, item, cite (a Sources line or citation brackets only), prose; fence lines are
    `fence`, and a closing delimiter is `fence_end`."""
    kinds: list[str] = []
    fence = False
    for ln in lines:
        st = ln.strip()
        if st.startswith("```"):
            kinds.append("fence_end" if fence else "fence")
            fence = not fence
        elif fence:
            kinds.append("fence")
        elif not st:
            kinds.append("blank")
        elif _HEADING.match(st):
            kinds.append("heading")
        elif st.startswith("|"):
            kinds.append("table")
        elif _ITEM_START.match(st):
            kinds.append("item")
        elif _cite_only(st):
            kinds.append("cite")
        else:
            kinds.append("prose")
    return kinds


OUTLINE_EMPTY = "Not covered by the indexed sources."   # Y8b-2: the line under an H2 that removals emptied


def _section_empty(lines: list[str], kinds: list[str], i: int, lvl: int) -> bool:
    """No content between heading i and the next heading of level lvl or higher."""
    for j in range(i + 1, len(lines)):
        if kinds[j] == "heading" and len(_HEADING.match(lines[j].strip()).group(1)) <= lvl:
            return True
        if kinds[j] != "blank":
            return False
    return True


def _next_removal(lines: list[str], kinds: list[str]) -> tuple[int, int, str] | None:
    """The next thing to remove as (first line, end line exclusive, text), or None. Order: citation lines with no
    sentence above them (a group of Sources lines, blank lines allowed, belongs to the prose above it, a table,
    or a diagram; under a heading or at the page start it has no owner); list items left empty or with only a citation; table rows with an
    empty first cell or all cells empty, and a table left with no data row (with its lead-in line); headings
    whose section has no content (not H1)."""
    n = len(lines)
    for i in range(n):                                   # 1. citation lines with no prose above them
        if kinds[i] != "cite":
            continue
        k = i - 1                                        # blank lines and citation lines are one group
        while k >= 0 and kinds[k] in ("blank", "cite"):
            k -= 1
        if k < 0 or kinds[k] == "heading":               # nothing above but a heading or the page start
            return i, i + 1, lines[i].strip()
    for i in range(n):                                   # 2. list items with no text, or a citation only
        if kinds[i] == "item":
            text = re.sub(r"^(?:[-*+]|\d+[.)])\s*", "", lines[i].strip())
            if not text or _cite_only(text):
                return i, i + 1, lines[i].strip()
    i = 0
    while i < n:                                         # 3. tables
        if kinds[i] != "table":
            i += 1
            continue
        j = i
        while j < n and kinds[j] == "table":
            j += 1
        seps = [x for x in range(i, j) if _SEP_ROW.match(lines[x].strip())]
        if seps:
            data = list(range(seps[0] + 1, j))
            if not data:
                start, k = i, i - 1
                while k >= 0 and kinds[k] == "blank":
                    k -= 1
                if k >= 0 and kinds[k] == "prose" and lines[k].rstrip().endswith(":"):
                    start = k
                return start, j, "\n".join(lines[start:j]).strip()
            for x in data:
                cells = [c.strip() for c in lines[x].strip().strip("|").split("|")]
                if not cells[0] or not any(cells):
                    return x, x + 1, lines[x].strip()
        i = j
    for i in range(n):                                   # 4. H3 and below with no content before the next one
        if kinds[i] != "heading":                        # (an H1 or H2 stays; tidy_after_removal fills an empty H2)
            continue
        lvl = len(_HEADING.match(lines[i].strip()).group(1))
        if lvl <= 2:
            continue
        if _section_empty(lines, kinds, i, lvl):
            return i, i + 1, lines[i].strip()
    return None


def _h2_with_content(lines: list[str]) -> set[str]:
    """Y8b-2: the H2 headings (stripped text) that have content in their section."""
    kinds = _line_kinds(lines)
    return {lines[i].strip() for i in range(len(lines)) if kinds[i] == "heading"
            and len(_HEADING.match(lines[i].strip()).group(1)) == 2 and not _section_empty(lines, kinds, i, 2)}


def _drop_empty_h2(lines: list[str], log: list | None, kept: set[str]) -> bool:
    """Y2: an H2 empty before the cleanup (not in `kept`) goes. Returns True when one went."""
    dropped = False
    while True:
        kinds = _line_kinds(lines)
        hit = next((i for i in range(len(lines)) if kinds[i] == "heading" and lines[i].strip() not in kept
                    and len(_HEADING.match(lines[i].strip()).group(1)) == 2 and _section_empty(lines, kinds, i, 2)),
                   None)
        if hit is None:
            return dropped
        _log(log, "tidy", lines[hit].strip())
        del lines[hit]
        dropped = True


def _fill_outline(lines: list[str], kept: set[str]) -> bool:
    """Y8b-2: an H2 in `kept` that is empty now keeps its heading and gets OUTLINE_EMPTY under it."""
    kinds = _line_kinds(lines)
    hits = [i for i in range(len(lines)) if kinds[i] == "heading" and lines[i].strip() in kept
            and len(_HEADING.match(lines[i].strip()).group(1)) == 2 and _section_empty(lines, kinds, i, 2)]
    for i in reversed(hits):
        lines[i + 1:i + 1] = ["", OUTLINE_EMPTY]
    return bool(hits)


def _next_item(lines: list[str], i: int) -> bool:
    """True when the next non-blank line after i is a list item."""
    for ln in lines[i + 1:]:
        if ln.strip():
            return bool(_ITEM_START.match(ln.strip()))
    return False


def _drop_orphan_intros(lines: list[str], before: list[str], log: list | None) -> bool:
    """Y9-7: a list intro ("The steps are:") whose items the removals took goes too. An intro that had items in
    `before` (the page as it entered the cleanup) and has none now is an orphan."""
    had = {before[i].strip() for i in range(len(before)) if before[i].strip().endswith(":") and _next_item(before, i)}
    kinds = _line_kinds(lines)
    hits = [i for i in range(len(lines)) if kinds[i] == "prose" and lines[i].strip().endswith(":")
            and lines[i].strip() in had and not _next_item(lines, i)]
    for i in reversed(hits):
        _log(log, "tidy", lines[i].strip())
        del lines[i]
    return bool(hits)


def tidy_after_removal(md: str, log: list | None = None, before: str | None = None) -> str:
    """Clean what the removing checks left behind: orphan citations, empty items, empty table rows and tables,
    empty headings. Removals repeat until none is left, then runs of blank lines collapse. Each removed piece
    goes to the log under the check name `tidy`. Text with nothing to remove comes back unchanged.
    Y8b-2: an H2 with content in `before` (the page as it entered the cleanup; default md) keeps its heading and
    gets OUTLINE_EMPTY when the removals emptied it; an H2 empty in `before` goes, as before."""
    lines = md.split("\n")
    kept = _h2_with_content((before if before is not None else md).split("\n"))
    changed = _drop_empty_h2(lines, log, kept)
    while True:
        hit = _next_removal(lines, _line_kinds(lines))
        if hit is None:
            break
        s, e, text = hit
        _log(log, "tidy", text)
        del lines[s:e]
        changed = True
    changed = _fill_outline(lines, kept) or changed
    if before is not None:      # Y9-7: a list intro whose items the removals took goes too
        changed = _drop_orphan_intros(lines, before.split("\n"), log) or changed
    if not changed:
        return md
    out: list[str] = []
    fence = False
    for ln in lines:
        st = ln.strip()
        if st.startswith("```"):
            fence = not fence
        if not st and not fence and (not out or not out[-1].strip()):
            continue
        out.append(ln)
    return "\n".join(out)


# ---- Y8: claims checked against the code (raise, verb families, exclusivity, counts, triggers, lists) ----

_VIA_TAIL = re.compile(r"\b(?:through|via|using)\s*$", re.I)     # Y8-2a: the gap ends in the object's preposition
_OBJECT_LEAD = re.compile(r"\b(?:through|via|using|from|with)\s*$", re.I)   # Y8-2a: the span is an object, not a subject


def _has_verb(text: str) -> bool:
    return any(w in _VERBS for w in re.findall(r"[a-z]+", text.lower()))


def _fn_index(u: Understanding) -> dict[str, set[str]]:
    by_name: dict[str, set[str]] = {}
    for fid, f in u.functions.items():
        for n in {f.name, f.qualified, f.name.split(".")[-1]}:
            by_name.setdefault(n, set()).add(fid)
    return by_name


def _resolve(by_name: dict[str, set[str]], span: str) -> str | None:
    ids = by_name.get(span.strip().removesuffix("()"), set())
    return next(iter(ids)) if len(ids) == 1 else None


def _subject(text: str, by_name: dict[str, set[str]]) -> str | None:
    """The first code span of `text` that names one known function."""
    for m in _INLINE.finditer(text):
        fid = _resolve(by_name, m.group(1))
        if fid is not None:
            return fid
    return None


def _one_hop_unbacked(u: Understanding, snap: Snapshot, f_id: str, g_id: str) -> bool:
    """Y8-2a: no call edge from f to g and g's name is not in f's body (one hop). Unknown body keeps the claim."""
    fb = _body(u, snap, f_id)
    if fb is None:
        return False
    if any(e.src == f_id and e.dst == g_id and e.kind == "call" for e in u.edges):
        return False
    return not _word(u.functions[g_id].name.split(".")[-1], fb)


def _callee_names(u: Understanding, snap: Snapshot, fid: str) -> set[str]:
    """Names called from a function: its call edges and every `name(` in its body (one hop)."""
    names = {u.functions[e.dst].name.split(".")[-1] for e in u.edges
             if e.src == fid and e.kind == "call" and e.dst in u.functions}
    body = _body(u, snap, fid) or ""
    body = re.sub(r"(?:async\s+)?def\s+[A-Za-z_]\w*", "", body, count=1)   # Y10-1a: the own def line is not a call
    names |= set(re.findall(r"([A-Za-z_]\w*)\s*\(", body))
    return names


# Y8-1a/1b: "X raises E" needs a raise of E in X or one call hop; "X does not raise" needs no raise in X
_RAISE_VERB = re.compile(r"\b(?:raises?|throws?|fails? with|failing with)\b", re.I)
_NOT_RAISE = re.compile(r"\b(?:does not|do not|doesn't|never|must not)\s+(?:raise|throw|fail)\w*|\bnever fails?\b",
                        re.I)
_EXC = re.compile(r"\b[A-Za-z_]\w*(?:Error|Exception|Missing|Denied|Conflict|Forbidden|Failure)\b")
# Y9-2: a raise statement starts its line, or follows an except clause on the same line (a docstring that says
# "raise" does not count)
_RAISE_STMT = re.compile(r"^\s*(?:raise|throw)\b|:\s*(?:raise|throw)\b", re.M)
_VALIDATOR_DECO = re.compile(r"@\s*(?:[\w.]+\.)?(?:field_validator|model_validator|validator)\b")


def decorators_of(sf, start: int) -> list[str]:
    """Y9-4: the decorator lines of the function whose def (or first decorator) is at line `start` (1-based)."""
    if sf is None or sf.skipped or not 1 <= start <= len(sf.lines):
        return []
    lines = sf.lines
    deco = []
    k = start - 1
    while k < len(lines) and lines[k].strip().startswith("@"):      # the start line and the lines under it
        deco.append(lines[k].strip())
        k += 1
    k = start - 2
    while k >= 0 and lines[k].strip().startswith("@"):              # the decorator lines above the def
        deco.append(lines[k].strip())
        k -= 1
    return deco


def _is_validator(u: Understanding, snap: Snapshot, fid: str) -> bool:
    """Y9-2: a pydantic field or model validator raises ValueError by design."""
    f = u.functions[fid]
    return any(_VALIDATOR_DECO.match(x) for x in decorators_of(snap.get(f.path), f.start))


def _raise_bad(clause: str, u: Understanding, snap: Snapshot, by_name: dict[str, set[str]]) -> bool:
    """Y9-2: a raise claim is bad only when the subject raises nowhere: no raise statement (an except clause
    counts) in its body or one call hop, and it is not a validator. An unknown body keeps the claim."""
    fid = _subject(clause, by_name)
    body = _body(u, snap, fid) if fid is not None else None
    if body is None:
        return False
    if _NOT_RAISE.search(clause):
        return _RAISE_STMT.search(body) is not None or _is_validator(u, snap, fid)
    m = _RAISE_VERB.search(clause)
    if not (m and _EXC.findall(clause[m.end():])):
        return False                          # no exception named: nothing to check
    if _RAISE_STMT.search(body) is not None or _is_validator(u, snap, fid):
        return False
    for e in u.edges:
        if e.src == fid and e.kind == "call" and e.dst in u.functions:
            gb = _body(u, snap, e.dst)
            if gb is None:
                return False                  # an unknown callee body keeps the claim
            if _RAISE_STMT.search(gb) is not None:
                return False
    return True


def check_raise_claims(md: str, u: Understanding | None, snap: Snapshot,
                       log: list | None = None) -> tuple[str, int]:
    """Y8-1a/1b: a clause that says a known function raises (or throws, or fails with) an exception it does not
    raise in its body or one call hop is removed; a clause that says it does not raise is removed when its body
    raises. An exception named only in an except clause does not count as raised."""
    if u is None:
        return md, 0
    by_name = _fn_index(u)

    def fix(sent: str) -> str | None:
        label, pieces, end = _split_sentence(sent)
        flags = [_raise_bad(t, u, snap, by_name) for _, t in pieces]
        return _rebuild(sent, label, pieces, flags, end, "raise", log)

    return _map_sentences(md, fix, log)


_VERB_FAMILY_RECONCILE = re.compile(r"\breconcil\w*", re.I)
# the verb as the first word after the subject (a noun "check" or a later "checks" is not the claim)
_VERB_FAMILY_VALIDATE = re.compile(r"^\s*(?:also\s+|then\s+|first\s+|each\s+|that\s+)?(?:validat\w*|checks)\b", re.I)
_FAMILY_STOP = frozenset({"that", "whether", "if", "each", "every", "all", "the", "this", "its", "their", "his", "her",
                          "any", "some", "for", "from", "with", "when", "into", "both", "and", "with"})


def _object_head(tail: str, verb_end: int) -> str | None:
    """Y8b-1: the head noun of the verb's object: the last content word before a stop word or punctuation."""
    phrase = re.split(r"\b(?:and|or|with|before|after|for|from|into|when|if|that|whether|to|in|on|of|by|as)\b|[,;:.()]",
                      tail[verb_end:], maxsplit=1)[0]
    words = [w for w in re.findall(r"[a-z]+", phrase.lower()) if w not in _FAMILY_STOP and len(w) >= 4]
    return words[-1] if words else None


# Y13-3b: an inline comparison or negation in the body that ends in a return, throw or "disabled" is a check
_INLINE_CHECK = re.compile(r"(?:>=|<=|!==?|(?<![=<>-])[<>](?![=<>])|(?<![\w!])!\w|\bnot\s+\w)")
_CHECK_EXIT = re.compile(r"\b(?:return|throw|raise|disabled)\b")
_NOT_SUBJECT_BEFORE = frozenset({"of", "with", "through", "via", "by", "for", "from", "using", "including", "and", "or"})


def _inline_check(body: str) -> bool:
    lines = body.split("\n")
    return any(_INLINE_CHECK.search(ln) and any(_CHECK_EXIT.search(x) for x in lines[i:i + 3])
               for i, ln in enumerate(lines))


def _is_subject(sent: str, m: re.Match) -> bool:
    """Y13-3a: the code span is the grammatical subject: no comma, verb or listing preposition before it."""
    before = _LABEL.sub("", _INLINE.sub(" ", sent[:m.start()]).strip())
    if re.search(r"[,;:]", before) or _has_verb(before):
        return False
    return not _NOT_SUBJECT_BEFORE & set(re.findall(r"[a-z]+", before.lower()))


# Y14-2: ", and the update path reconciles ..." starts a clause with its own subject (not the code span before it)
_OWN_CLAUSE = re.compile(r",\s+(?:and|but)\s+(?:the|a|an|this|that|its|their|it|each|every)\b", re.I)


def _family_bad_one(sent: str, spans: list, subjects: list, fid: str, u: Understanding, snap: Snapshot) -> bool:
    if _body(u, snap, fid) is None:
        return False
    tail = _INLINE.sub(" ", sent[subjects[-1].end():])      # the verb and its object; code spans are names, not verbs
    tail = _OWN_CLAUSE.split(tail, maxsplit=1)[0]           # Y14-2: a later ", and the ..." clause has its own subject
    callees = {n.lower() for n in _callee_names(u, snap, fid)}
    if not callees:                                         # no call at all: the body does the work, nothing to check
        return False
    body = (_body(u, snap, fid) or "").lower()
    # Y10-1d: a code span other than the subject that the body names (`resp.ok` in `if not resp.ok`) is the object
    # the sentence is about; the body does that check, so the claim holds
    named = {m.group(1).strip().split(".")[-1].lower() for m in spans if m not in subjects}
    if any(re.search(rf"\b{re.escape(w)}\b", body) for w in named if w):
        return False
    for pat, base in ((_VERB_FAMILY_RECONCILE, ["reconcil"]), (_VERB_FAMILY_VALIDATE, ["valid", "check"])):
        m = pat.search(tail)
        if m is None:
            continue
        if base[0] == "valid" and not named and _inline_check(body):   # Y13-3b: prose object, comparison guard
            continue
        head = _object_head(tail, m.end())                  # Y8b-1: the verb stem and the object's head noun
        stems = base + ([head[:-1] if head.endswith("s") else head] if head else [])
        # Y8b-1: bad only when no callee (one hop) and no word of the function's own body holds a stem
        if not any(st in n for n in callees for st in stems) and not any(st in body for st in stems):
            return True
    return False


def _family_bad(sent: str, u: Understanding, snap: Snapshot, by_name: dict[str, set[str]]) -> bool:
    """Y13-3a/3c: the grammatical subject, or each name of a compound subject "`X` and `Y`", is judged; the sentence
    is bad when the claim is false for one of them that the snapshot defines."""
    spans = list(_INLINE.finditer(sent))
    first = next((m for m in spans if _resolve(by_name, m.group(1))), None)
    if first is None or not _is_subject(sent, first):
        return False
    subjects = [first]
    for m in spans[spans.index(first) + 1:]:
        if _resolve(by_name, m.group(1)) and re.fullmatch(r"\s*,?\s*and\s+", sent[subjects[-1].end():m.start()]):
            subjects.append(m)
        else:
            break
    return any(_family_bad_one(sent, spans, subjects, _resolve(by_name, m.group(1)), u, snap) for m in subjects)


def check_verb_families(md: str, u: Understanding | None, snap: Snapshot,
                        log: list | None = None) -> tuple[str, int]:
    """Y8-2b: "reconciles" needs a callee named `reconcil...`; "validates" or "checks" with an object noun needs a
    callee whose name holds `valid`, `check` or the noun. The subject is a code span naming a known function (a
    sentence without one is never checked). No such callee within one hop: the sentence goes."""
    if u is None:
        return md, 0
    by_name = _fn_index(u)

    def fix(sent: str) -> str | None:
        if _family_bad(sent, u, snap, by_name):
            _log(log, "verb", sent)
            return None
        return sent

    return _map_sentences(md, fix, log)


# Y8-3: "X is the only place that reads or writes M" / "only X writes M": facts of M outside X's file
# Y9-6: "private to <module>", "only through <X>", "only via <X>" are exclusivity phrasings too
_EXCL = re.compile(r"\b(?:the only (?:place|module|file)|only|exclusively|private to|only through|only via)\b", re.I)
_OBJECT = re.compile(r"\b(?:reads?|writes?|creates?|updates?|deletes?)\b(?:\s+or\s+\w+)?\s+(?:the\s+|its\s+|a\s+)?([^.;]*)",
                     re.I)


def _snap_path(tok: str, snap: Snapshot) -> str | None:
    if "/" not in tok and "." not in tok:
        return None
    if tok in snap:
        return tok
    hits = [p for p in snap if p.endswith("/" + tok)]
    return hits[0] if len(hits) == 1 else None


def _anchor(sent: str, snap: Snapshot) -> str | None:
    """Y9-6: the file or the module directory a sentence names in a code span (a directory has files under it)."""
    for m in _INLINE.finditer(sent):
        tok = m.group(1).strip()
        p = _snap_path(tok, snap)
        if p:
            return p
        if "/" in tok and any(q.startswith(tok.rstrip("/") + "/") for q in snap):
            return tok.rstrip("/")
    return None


def _inside(path: str, anchor: str) -> bool:
    return path == anchor or path.startswith(anchor + "/")


def _exclusive_bad(sent: str, u: Understanding, snap: Snapshot) -> bool:
    if _EXCL.search(sent) is None:
        return False
    path = _anchor(sent, snap)
    obj = _OBJECT.search(sent)
    if path is None or obj is None:
        return False
    ops = {"read" if w.lower().startswith("read") else "write" for w in re.findall(r"\b(reads?|writes?|creates?|updates?|deletes?)\b", sent, re.I)}
    stems = [s.group(1).strip().lower() for s in _INLINE.finditer(obj.group(1)) if _snap_path(s.group(1).strip(), snap) is None]
    if not stems:
        words = re.findall(r"[A-Za-z]+", obj.group(1))
        if not words:
            return False
        last = words[-1].lower()
        stems = [last[:-1] if last.endswith("s") and len(last) > 3 else last]
    for f in u.facts:
        if f.kind != "data.effect":
            continue
        op = str(f.attrs.get("op", ""))
        if not ((op == "read" and "read" in ops) or (op in ("create", "update", "delete") and "write" in ops)):
            continue
        ent = str(f.attrs.get("entity", "")).lower()
        if any(s and s in ent for s in stems) and not _inside(f.path, path):
            return True
    return False


# Y10-2: an access-path claim about a module ("private to `core/auth`", "only through `core.auth`") is
# contradicted by an indexed file outside the module that imports one of its internal files. The module's
# public file (`public.py`, `__init__.py`) is the interface the claim allows.
_ACCESS_PATH = re.compile(r"\b(?:private to|only through|only via)\b", re.I)
_DOTTED = re.compile(r"[A-Za-z_]\w*(?:\.[A-Za-z_]\w*)+")


def _module_anchor(sent: str, snap: Snapshot) -> str | None:
    """The module directory a sentence names in a code span, written as a path or as a dotted module."""
    for m in _INLINE.finditer(sent):
        tok = m.group(1).strip().rstrip("/")
        cand = tok if "/" in tok else tok.replace(".", "/") if _DOTTED.fullmatch(tok) else None
        if cand and any(q.startswith(cand + "/") for q in snap):
            return cand
    return None


def _module_bad(sent: str, snap: Snapshot) -> bool:
    if _ACCESS_PATH.search(sent) is None:
        return False
    anchor = _module_anchor(sent, snap)
    if anchor is None:
        return False
    public = {anchor + "/public.py", anchor + "/__init__.py"}
    return any(_inside(dst, anchor) and not _inside(src, anchor) and dst not in public
               for src, dst in import_pairs(snap))


def check_exclusive(md: str, u: Understanding | None, snap: Snapshot, log: list | None = None) -> tuple[str, int]:
    """Y8-3: an exclusivity claim ("the only place", "only <file> reads/writes", "exclusively") about a model is
    removed when a fact of that model sits outside the named file. Y10-2: an access-path claim about a module
    (path or dotted name) is removed when an indexed file outside the module imports its internal files."""
    if u is None:
        return md, 0

    def fix(sent: str) -> str | None:
        if _exclusive_bad(sent, u, snap) or _module_bad(sent, snap):
            _log(log, "exclusive", sent)
            return None
        return sent

    return _map_sentences(md, fix, log)


# Y9-1: counts are never rewritten or removed by code (the Y8-4 count rewrite is deleted; see fix-wave-y9 item 1)


# Y8-5: "on each request" with a handler whose facts sit under a condition is not an every-request trigger
# Y9-2: "always" alone is not a request trigger ("stored deadlines always identify ..." is about the data)
_EVERY_REQUEST = re.compile(r"\b(?:on each request|on every request)\b", re.I)


def _has_condition(u: Understanding, snap: Snapshot, fid: str) -> bool:
    fn = u.functions[fid]
    return any(f.fn == fid and enclosing_condition(f, fn, snap) for f in u.facts)


# Y13-2: the sentence states its own condition, or "on each request" sits in a purpose clause
_OWN_CONDITION = re.compile(r"\b(?:only\s+(?:when|if|after|once)|if|unless)\b", re.I)
_PURPOSE_BEFORE = re.compile(r"\b(?:so that|so|in order to|to\s+[a-z]+|which\s+(?:limits|reduces|avoids|prevents|keeps|bounds))\b[^,;]*$",
                             re.I)
_DEP_FILES = frozenset({"dependencies.py", "deps.py"})


def _per_request_dependency(u: Understanding, snap: Snapshot, fid: str) -> bool:
    """Y13-2: a FastAPI dependency (`Depends(fn)` target, or a function of a `dependencies.py`) runs per request."""
    f = u.functions[fid]
    if posixpath.basename(f.path) in _DEP_FILES:
        return True
    name = f.name.split(".")[-1]
    return re.search(r"Depends\(\s*" + re.escape(name) + r"\b", _index(snap)[1]) is not None


def check_triggers(md: str, u: Understanding | None, snap: Snapshot, log: list | None = None) -> tuple[str, int]:
    if u is None:
        return md, 0
    by_name = _fn_index(u)

    def fix(sent: str) -> str | None:
        m0 = _EVERY_REQUEST.search(sent)
        if m0 and not _OWN_CONDITION.search(sent) and not _PURPOSE_BEFORE.search(sent[:m0.start()]):
            for m in _INLINE.finditer(sent):
                fid = _resolve(by_name, m.group(1))
                if fid is not None and _has_condition(u, snap, fid) and not _per_request_dependency(u, snap, fid):
                    _log(log, "trigger", sent)
                    return None
        return sent

    return _map_sentences(md, fix, log)


_EXIT = re.compile(r"(return|raise)\b(.*)$")


def _guard_exit(f: Fact, snap: Snapshot) -> tuple[str, bool] | None:
    """Y8-1c: the first return/raise inside a guard's lines: (keyword, return carries no value)."""
    sf = snap.get(f.path)
    if sf is None or sf.skipped:
        return None
    for ln in sf.lines[max(f.start, 1) - 1:f.end]:
        m = _EXIT.match(ln.strip())
        if m:
            return m.group(1), m.group(2).strip(" ;") in ("", "None")
    return None




def _raised_name(f: Fact, snap: Snapshot) -> str | None:
    """Y9-3: the exception named by the first raise inside a guard's lines."""
    sf = snap.get(f.path)
    for ln in sf.lines[max(f.start, 1) - 1:f.end]:
        m = _EXIT.match(ln.strip())
        if m:
            n = re.match(r"([A-Za-z_][\w.]*)", m.group(2).strip()) if m.group(1) == "raise" else None
            return n.group(1) if n else None
    return None


def _guard_kind(u: Understanding, snap: Snapshot, fid: str) -> tuple[str, str | None] | None:
    """Y9-3: how a function's guards exit, from the guard facts: ("bare", None) for a bare return or return None
    used as a skip, ("value", None) for a return with a value, ("raise", exception). None when there is no guard
    fact or the guards exit in different ways (the claim is kept)."""
    facts = [f for f in u.facts if f.kind == "rule.guard" and f.fn == fid]
    if not facts or any(snap.get(f.path) is None or snap[f.path].skipped for f in facts):
        return None
    kinds: set[str] = set()
    names: set[str | None] = set()
    for f in facts:
        ex = _guard_exit(f, snap)
        if ex is None:
            return None
        if ex[0] == "return":
            kinds.add("bare" if ex[1] else "value")
        else:
            kinds.add("raise")
            names.add(_raised_name(f, snap))
    if len(kinds) != 1:
        return None
    kind = kinds.pop()
    if kind != "raise":
        return kind, None
    return (kind, names.pop()) if len(names) == 1 and None not in names else None


# Y9-3: a claim that a guard returns an error (or None, or fails) is removed when its exit is a bare return;
# when its exit raises, "returns an error" is rewritten to "raises X"
# "fails closed" is not claimed: the audit reads it as a deny, not an error (get_active_account, key_flows)
_GUARD_CLAIM = re.compile(r"\b(?:returns?\s+(?:an?\s+)?error\b|returns?\s+`?None`?\b|fails?\s+with\b"
                          r"|fails?\s+(?:with\s+)?(?:an?\s+)?error\b|returns?\s+null\b)", re.I)
_RETURNS_ERROR = re.compile(r"\breturns?\s+(?:an?\s+)?error\b", re.I)


# Y11-6a: "silent" claims about a guard. They are wrong when the guarded block calls something before its return
# Y12-2b: also "does not raise an error", "simply stops", "plain return"
_SILENT_CLAIM = re.compile(
    r"\b(?:silent(?:ly)?|quiet(?:ly)?|nothing is surfaced|simply stops?|plain\s+`?return`?"
    r"|without (?:(?:throwing|showing|raising|surfacing|displaying|reporting)(?:\s+(?:or|and)\s+(?:throwing|showing|raising|reporting"
    r"|surfacing|displaying))*\s+)?(?:an? )?(?:error|exception)"
    r"|no failure signal|(?:does|do|did) not (?:raise|throw)\b|(?:does|do|did) not (?:show|surface) (?:an? )?(?:error|exception))(?!\w)",
    re.I)   # Z5-4: "reporting", "no failure signal". Z3-2: also "quietly" and "without throwing or showing an error"; "is skipped" alone is true and stays
_BLOCK_CALL = re.compile(r"(?<![\w.])(?!(?:if|elif|while|for|return|raise|await|not|and|or)\b)[A-Za-z_][\w.]*\s*\(")


_RETURNS_NONE = re.compile(r"\breturns?\s+`?None`?\b", re.I)
_ERROR_WORD = re.compile(r"\b(?:errors?|fails?|failing|exceptions?|raises?|throws?)\b", re.I)


def _none_able(sf, start: int) -> bool:
    """Y14-1: the signature that starts at line `start` annotates a return type with None or Optional."""
    head: list[str] = []
    for ln in sf.lines[max(start, 1) - 1:max(start, 1) - 1 + 8]:
        head.append(ln)
        if ln.rstrip().endswith(":"):
            break
    return re.search(r"->[^:]*\b(?:None|Optional)\b", " ".join(head)) is not None


def _none_exit(u: Understanding, snap: Snapshot, fid: str) -> bool:
    """Y14-1: `fid` is annotated to return None or Optional, and every guard of it exits with `return None` or a bare
    `return`. A "returns None" claim is then true. (Unannotated `return None` guards keep the Y9-3 removal.)"""
    facts = [f for f in u.facts if f.kind == "rule.guard" and f.fn == fid]
    fn = u.functions.get(fid)
    if not facts or fn is None:
        return False
    sig = snap.get(fn.path)
    if sig is None or sig.skipped or not _none_able(sig, fn.start):
        return False
    for f in facts:
        sf = snap.get(f.path)
        if sf is None or sf.skipped:
            return False
        m = next((x for x in (_EXIT.match(ln.strip()) for ln in sf.lines[max(f.start, 1) - 1:f.end]) if x), None)
        if m is None or m.group(1) != "return" or m.group(2).strip(" ;") not in ("", "None"):
            return False
    return True


def _stem_share(a: set[str], b: set[str]) -> bool:
    return any(x.startswith(y) or y.startswith(x) for x in a for y in b)


def _raising_helper(u: Understanding, snap: Snapshot, fid: str, clause: str, by_name: dict[str, set[str]]) -> bool:
    """Z4-4: `fid` calls a helper that raises (a `raise` in its body) and whose name starts with a verb that shares a stem
    with the condition clause ("cannot be locked" / `_lock_owner`). Its guard then can not be the only way out of that case."""
    own = _words4(u.functions[fid].qualified or u.functions[fid].name)    # the function's own words say nothing
    cw = {w for w in _words4(clause) if not _stem_share({w}, own)}
    for n in _callee_names(u, snap, fid):
        lead = re.sub(r"([a-z])([A-Z])", r"\1 \2", n).replace("_", " ").split()[:1]     # `_lock_owner` -> "lock": the verb
        if not lead or len(lead[0]) < 4 or not _stem_share({lead[0].lower()}, cw):
            continue
        cid = _resolve(by_name, n)
        body = _body(u, snap, cid) if cid and cid != fid else None
        if body and _RAISE_STMT.search(body):
            return True
    return False


def _guard_claim_bad(text: str, none_exit: bool, silent: bool) -> bool:
    """Y14-1: one clause that claims about a guard's exit. "returns None" is not wrong when the exit returns None."""
    if none_exit and _RETURNS_NONE.search(text) and not _ERROR_WORD.search(text):
        return False
    return bool(_GUARD_CLAIM.search(text)) or (silent and bool(_SILENT_CLAIM.search(text)))


def _guard_block_calls(u: Understanding, snap: Snapshot, fid: str) -> bool:
    """Y11-6a: a guard of `fid` whose block makes a call before its return (`setReloadError(true);` then `return;`)."""
    for f in u.facts:
        if f.kind != "rule.guard" or f.fn != fid:
            continue
        sf = snap.get(f.path)
        if sf is None or sf.skipped:
            continue
        for ln in sf.lines[f.start:f.end]:
            st = ln.strip()
            if _EXIT.match(st):
                break
            if _BLOCK_CALL.search(st):
                return True
    return False


def _para_guards(md: str, u: Understanding, by_name: dict[str, set[str]]) -> dict[str, set[str]]:
    """Y11-6a: for each sentence of a prose paragraph that names guard functions in code spans, those functions. A
    sentence such as "This guard returns without an error" names none itself; its paragraph does."""
    guard_fns = {f.fn for f in u.facts if f.kind == "rule.guard" and f.fn}
    out: dict[str, set[str]] = {}
    block: list[str] = []

    def flush() -> None:
        fids = {fid for ln in block for m in _INLINE.finditer(ln) for fid in [_resolve(by_name, m.group(1))]
                if fid in guard_fns}
        if fids:
            for ln in block:
                for x in _split_sents(_LIST_HEAD.sub("", ln, count=1)):
                    out[x] = fids
        block.clear()

    fence = False
    for ln in md.split("\n"):
        st = ln.strip()
        if st.startswith("```"):
            fence = not fence
            flush()
        elif fence or not st or st.startswith(("#", "|", "Sources:")) or _cite_only(st):
            flush()
        else:
            block.append(ln)
    flush()
    return out


_GENERIC_WORDS = frozenset({"guard", "guards", "action", "actions", "check", "checks", "exit", "exits", "with", "that",
                            "when", "this", "none", "error", "errors", "does", "quietly", "silently", "return",
                            "returns", "stops", "raise", "throwing", "showing", "without", "their", "there", "these"})


def _words4(text: str) -> set[str]:
    spaced = re.sub(r"([a-z])([A-Z])", r"\1 \2", text).replace("_", " ").replace(".", " ").lower()
    return {w for w in re.findall(r"[a-z]{4,}", spaced)} - _GENERIC_WORDS


def _named_guards(sent: str, u: Understanding, by_name: dict[str, set[str]], md: str) -> set[str]:
    """Z3-2: a silent claim that names no function ("The reload guards exit quietly"): the guard functions the page
    names in code spans whose name shares a word with the sentence. Empty when the sentence has no such word."""
    if _SILENT_CLAIM.search(sent) is None:
        return set()
    words = _words4(sent)
    guard_fns = {f.fn for f in u.facts if f.kind == "rule.guard" and f.fn}
    named = {fid for m in _INLINE.finditer(md) for fid in [_resolve(by_name, m.group(1))] if fid in guard_fns}
    return {fid for fid in named if _words4(u.functions[fid].qualified or u.functions[fid].name) & words}


def check_guard_exits(md: str, u: Understanding | None, snap: Snapshot, log: list | None = None,
                      rewrites: list | None = None) -> tuple[str, int]:
    if u is None:
        return md, 0
    by_name = _fn_index(u)
    para = _para_guards(md, u, by_name)

    def silent_only(sent: str) -> str | None:
        """Y11-6a: a sentence with no function of its own: its paragraph's guards decide, and only for a silent claim
        whose every guard is a bare return after a call."""
        fids = para.get(sent.strip()) or _named_guards(sent, u, by_name, md)
        if not fids:
            return sent
        for fid in fids:
            kind = _guard_kind(u, snap, fid)
            if kind is None or kind[0] != "bare" or not _guard_block_calls(u, snap, fid):
                return sent
        label, pieces, end = _split_sentence(sent)
        return _rebuild(sent, label, pieces, [bool(_SILENT_CLAIM.search(t)) for _, t in pieces], end, "guard", log)

    def none_claim(sent: str) -> str | None:
        """Z4-4: "It returns None ... when the owner cannot be locked": the paragraph's guarded function calls a helper
        that raises and is named like the condition (`_lock_owner`), so a `return None` exit does not cover it."""
        fids = para.get(sent.strip())
        if not fids or not _RETURNS_NONE.search(sent):
            return sent
        label, pieces, end = _split_sentence(sent)
        flags = [bool(_RETURNS_NONE.search(t)) and any(_raising_helper(u, snap, f, t, by_name) for f in fids) for _, t in pieces]
        return _rebuild(sent, label, pieces, flags, end, "guard", log)

    def fix(sent: str) -> str | None:
        fid = _subject(sent, by_name)
        if fid is None:
            out = none_claim(sent)
            return silent_only(sent) if out == sent else out
        kind = _guard_kind(u, snap, fid)
        if kind is None:
            return sent
        if kind[0] == "bare":
            label, pieces, end = _split_sentence(sent)
            silent = _guard_block_calls(u, snap, fid)
            none_exit = _none_exit(u, snap, fid)
            flags = [_guard_claim_bad(t, none_exit and not _raising_helper(u, snap, fid, t, by_name), silent)
                     for _, t in pieces]
            return _rebuild(sent, label, pieces, flags, end, "guard", log)
        if kind[0] == "raise" and _RETURNS_ERROR.search(sent):
            new = _RETURNS_ERROR.sub(lambda m: f"raises `{kind[1]}`", sent)
            if rewrites is not None:
                rewrites.append({"from": sent.strip(), "to": new.strip()})
            return new
        return sent

    return _map_sentences(md, fix, log)


# Y9-5: "X is used by Y", "X is the facade for Y", "Y calls/uses X": both names are known functions, and the claim
# stays only when Y's file imports X's file, or Y's body names X, or a function Y calls names X (one hop)
_USED_BY_GAP = re.compile(r"\b(?:is|are)\s+(?:used|called|invoked)\s+by\b", re.I)
_FACADE_GAP = re.compile(r"\bis\s+the\s+(?:facade|entry point|wrapper)\s+(?:for|to)\b", re.I)
_CALLS_GAP = re.compile(r"\b(?:calls|uses|invokes)\b", re.I)


def _caller_pair(text: str, by_name: dict[str, set[str]]) -> tuple[str, str] | None:
    """(user, used) function ids of the first two known code spans of `text` when a relation word sits between them."""
    spans = [(m.start(), m.end(), _resolve(by_name, m.group(1))) for m in _INLINE.finditer(text)]
    if spans and len(by_name.get(_INLINE.search(text).group(1).strip().removesuffix("()"), ())) > 1:
        return None          # Z4-1: the first span names a function defined more than once: unresolved means keep (D-41)
    known = [(s, e, fid) for s, e, fid in spans if fid]
    if len(known) < 2:
        return None
    (s1, e1, a), (s2, _, b) = known[0], known[1]
    if a == b or any(s1 < s < s2 for s, _, _ in spans):
        return None
    gap = text[e1:s2]
    if len(gap) > 60:
        return None
    if _USED_BY_GAP.search(gap):
        return b, a
    if _FACADE_GAP.search(gap) or _CALLS_GAP.search(gap):
        return a, b
    return None


def _attributed(u: Understanding, snap: Snapshot, user: str, used: str) -> bool:
    """Y9-5: the user's file imports the used function's file, or the user's body names it, or a function the user
    calls names it (one hop). Any unknown body keeps the claim."""
    uf, df = u.functions[user].path, u.functions[used].path
    if uf != df and (uf, df) in import_pairs(snap):
        return True
    ub = _body(u, snap, user)
    if ub is None:
        return True
    name = u.functions[used].name.split(".")[-1]
    if _word(name, ub):
        return True
    for e in u.edges:
        if e.src == user and e.kind == "call" and e.dst in u.functions:
            hb = _body(u, snap, e.dst)
            if hb is None or _word(name, hb):
                return True
    return False


def check_caller_claims(md: str, u: Understanding | None, snap: Snapshot,
                        log: list | None = None) -> tuple[str, int]:
    if u is None:
        return md, 0
    by_name = _fn_index(u)

    def fix(sent: str) -> str | None:
        label, pieces, end = _split_sentence(sent)
        flags = []
        for _, t in pieces:
            pair = _caller_pair(t, by_name)
            flags.append(pair is not None and not _attributed(u, snap, *pair))
        return _rebuild(sent, label, pieces, flags, end, "caller", log)

    return _map_sentences(md, fix, log)


# Y8-6a: a sentence that lists code spans and cites one file keeps only the listed names found in that file
def _list_fix(sent: str, snap: Snapshot, log: list | None) -> str | None:
    spans = list(_INLINE.finditer(sent))
    paths = [p for m in spans for p in [_snap_path(m.group(1).strip(), snap)] if p]
    items = [m for m in spans if _snap_path(m.group(1).strip(), snap) is None and _IDENT.fullmatch(m.group(1).strip())]
    if len(paths) != 1 or len(items) < 2:
        return sent
    seps = [sent[a.end():b.start()] for a, b in zip(items, items[1:])]
    if not all(re.fullmatch(r"\s*,?\s*(?:(?:and|or)\s+)?", s) for s in seps):
        return sent                                   # not a plain list: left as it is
    text = snap[paths[0]].text
    keep = [m for m in items if _occurs(m.group(1).strip(), text)]
    if len(keep) == len(items):
        return sent
    for m in items:
        if m not in keep:
            _log(log, "listed", m.group(0))
    if not keep:
        return None
    joined = keep[0].group(0)
    for m in keep[1:]:
        joined += (seps[-1] if seps else ", ") + m.group(0)
    return sent[:items[0].start()] + joined + sent[items[-1].end():]


def check_listed_symbols(md: str, u: Understanding | None, snap: Snapshot, log: list | None = None) -> tuple[str, int]:
    return _map_sentences(md, lambda s: _list_fix(s, snap, log), log)


# Y8-6b: a class or function with no caller (tests and its own definition aside) is not a used path
_PATH_CLAIM = re.compile(r"\b(?:reads?|writes?)\b[^.]*(?<![-\w])path\b|(?<![-\w])path\b[^.]*\b(?:reads?|writes?)\b"
                         r"|\bperforms\b[^.]*\b(?:reads?|writes?)\b|\ball\b[^.]*\b(?:reads?|writes?)\b", re.I)
_REFS: dict = {}


def _word_index(snap: Snapshot) -> dict[str, tuple[Counter, Counter, bool]]:
    """path -> (word counts, definition-name counts, is test); cached per snapshot object."""
    if _REFS.get("snap") is snap and _REFS.get("n") == len(snap):
        return _REFS["idx"]
    idx = {}
    for p, f in snap.items():
        if f.skipped:
            continue
        idx[p] = (Counter(re.findall(r"\w+", f.text)),
                  Counter(re.findall(r"^\s*(?:async\s+)?(?:def|class)\s+(\w+)", f.text, re.M)), f.is_test)
    _REFS.update(snap=snap, n=len(snap), idx=idx)
    return idx


def referencing_files(name: str, snap: Snapshot) -> set[str]:
    """Files that use the word `name` outside its own definition lines (calls, values, registrations, imports)."""
    return {p for p, (ids, defs, _) in _word_index(snap).items() if ids.get(name, 0) - defs.get(name, 0) > 0}


def _external_use(u: Understanding, snap: Snapshot, fids: set[str], name: str) -> bool:
    """Y10-1a: a non-test line that uses `name` outside the symbol's own methods and its own def or class line."""
    spans: dict[str, list[tuple[int, int]]] = {}
    for fid in fids:
        f = u.functions[fid]
        spans.setdefault(f.path, []).append((f.start, f.end))
    decl = re.compile(rf"^\s*(?:async\s+)?(?:def|class)\s+{re.escape(name)}\b")
    use = re.compile(rf"\b{re.escape(name)}\b")
    for p in referencing_files(name, snap):
        if snap[p].is_test or snap[p].skipped:
            continue
        own = spans.get(p, [])
        for i, line in enumerate(snap[p].lines, 1):
            if any(a <= i <= b for a, b in own) or decl.match(line):
                continue
            if use.search(line):
                return True
    return False


def has_callers(u: Understanding, snap: Snapshot, fids: set[str], name: str) -> bool:
    """A non-test caller of one of `fids` (call edge), or a non-test use of `name` as a value outside its own
    definition. Y10-1a: a call whose caller has the same bare name (`super().__init__` resolved by name to the
    class's own `__init__`) is not a caller, and neither are the symbol's own methods and def line."""
    for e in u.edges:
        if e.kind == "call" and e.dst in fids and e.src not in fids:
            if e.src in u.functions and u.functions[e.src].name.split(".")[-1] == u.functions[e.dst].name.split(".")[-1]:
                continue
            path = u.functions[e.src].path if e.src in u.functions else e.src.split("::")[0]
            if path in snap and not snap[path].is_test:
                return True
    return _external_use(u, snap, fids, name)


def _group(u: Understanding, span: str) -> set[str]:
    return {fid for fid, f in u.functions.items()
            if (f.qualified or f.name) == span or (f.qualified or f.name).startswith(span + ".")}


def _defined_in_snap(name: str, snap: Snapshot) -> bool:
    return any(defs.get(name, 0) for _, defs, _ in _word_index(snap).values())


def check_unused_paths(md: str, u: Understanding | None, snap: Snapshot, log: list | None = None,
                       *, whole_repo: bool = True) -> tuple[str, int]:
    """Y10b-1: only on a whole-repository run; a partial run may not index the caller (D-41)."""
    if u is None or not whole_repo:
        return md, 0

    def fix(sent: str) -> str | None:
        if _PATH_CLAIM.search(sent):
            for m in _INLINE.finditer(sent):
                span = m.group(1).strip()
                fids = _group(u, span)
                name = span.split(".")[-1]
                # a class defined in the snapshot counts even when its methods were not extracted as functions
                if (fids or _defined_in_snap(name, snap)) and not has_callers(u, snap, fids, name):
                    _log(log, "unused", sent)
                    return None
        return sent

    return _map_sentences(md, fix, log)


# Y10-1b: a sentence that names X as the way something is done ("through/via/using X", "uses X", "handled by X",
# "X handles ...") is removed when X has no call site outside its own definition (has_callers).
_WAY_BEFORE = re.compile(r"\b(?:through|via|using|uses?|handled by|done by|performed by)\s+"
                         r"(?:(?:the|its|a|an|this|that)\s+)?$", re.I)
_WAY_AFTER = re.compile(r"^\s+(?:handles?|performs?)\b", re.I)
_NOT_ENTRY = re.compile(r"@\s*(?:staticmethod|classmethod|property|\w+\.setter|\w+\.getter)")


def _decorated(u: Understanding, snap: Snapshot, fid: str) -> bool:
    """A route, tool or registry decorator: the framework reaches the function, no code names it."""
    f = u.functions[fid]
    return any(not _NOT_ENTRY.match(d) for d in decorators_of(snap.get(f.path), f.start))


def _way_bad(sent: str, u: Understanding, snap: Snapshot) -> bool:
    for m in _INLINE.finditer(sent):
        tok = m.group(1).strip().removesuffix("()")
        if not re.fullmatch(r"[A-Za-z_][\w.]*", tok):
            continue
        before = _WAY_BEFORE.search(sent[:m.start()]) is not None
        after = _WAY_AFTER.match(sent[m.end():]) is not None
        if not (before or after):
            continue
        fids = _group(u, tok)
        name = tok.split(".")[-1]
        if not fids and not _defined_in_snap(name, snap):
            continue
        if any(_decorated(u, snap, fid) for fid in fids):
            continue                    # Y10-1e: a route or tool handler is reached by the framework, not by code
        if not has_callers(u, snap, fids, name):
            return True
    return False


def check_way_claims(md: str, u: Understanding | None, snap: Snapshot, log: list | None = None,
                     *, whole_repo: bool = True) -> tuple[str, int]:
    """Y10-1b: see _WAY_BEFORE. The named symbol is a known function or class; no call site and no use outside its
    own definition (has_callers) makes the claim false. A decorated handler (route, tool) is reached by its framework,
    so it is never a zero-caller way; an undecorated function with no caller is. Y10b-1: whole-repository runs only."""
    if u is None or not whole_repo:
        return md, 0

    def fix(sent: str) -> str | None:
        if _way_bad(sent, u, snap):
            _log(log, "way", sent)
            return None
        return sent

    return _map_sentences(md, fix, log)


# Y10-3: endpoint counts on a component page. Drop only: a stated number below the count of distinct client
# request URLs in the component's own non-test files goes with its sentence; a number at or above it stays.
_CLIENT_CALL = re.compile(r"(?<![\w.])(?:apiRequest|apiRequestRaw|fetch)\s*(?:<[^>\n]*>)?\(\s*(['\"`])([^'\"`\n]*)\1")
_NUM_WORDS = ("one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "eleven", "twelve",
              "thirteen", "fourteen", "fifteen", "sixteen", "seventeen", "eighteen", "nineteen", "twenty")
_ENDPOINT_CLAIM = re.compile(r"\b(\d+|" + "|".join(_NUM_WORDS) + r")\s+(?:[\w/-]+\s+){0,3}?(?:endpoints?|API calls?)\b",
                             re.I)


def _num(tok: str) -> int | None:
    if tok.isdigit():
        return int(tok)
    low = tok.lower()
    return _NUM_WORDS.index(low) + 1 if low in _NUM_WORDS else None


def _component_urls(u: Understanding, snap: Snapshot, scope: str) -> set[str]:
    urls: set[str] = set()
    for p, meta in u.files.items():
        if meta.component != scope or meta.is_test or p not in snap or snap[p].skipped:
            continue
        urls.update(m.group(2) for m in _CLIENT_CALL.finditer(snap[p].text))
    return urls


def check_endpoint_counts(md: str, page, u: Understanding | None, snap: Snapshot,
                          log: list | None = None) -> tuple[str, int]:
    """Y10-3: a sentence on a component page that states fewer endpoints (or API calls) than the component's files
    request (distinct URLs of apiRequest, apiRequestRaw and fetch) is removed. Only component pages (one scope key)."""
    scope = getattr(page, "scope", None)
    if u is None or getattr(page, "doc_type", None) != "component" or not scope or "," in scope:
        return md, 0
    count = len(_component_urls(u, snap, scope))
    if not count:
        return md, 0

    def fix(sent: str) -> str | None:
        for m in _ENDPOINT_CLAIM.finditer(sent):
            num = _num(m.group(1))
            if num is not None and num < count:
                _log(log, "count", sent)
                return None
        return sent

    return _map_sentences(md, fix, log)


# Y10-4: "not stored" / "computed on the fly" about a field whose model has a column of that name (or a column whose
# name ends in it, e.g. `manual_progress` for progress). The subject must name the model (Goal progress -> Goal).
_NOT_STORED = re.compile(r"\b(?:not (?:stored|persisted)|computed on the fly|derived,? not stored|"
                         r"computed (?:at read time|on read)|"
                         # Y11-6b: "derived / computed ..., not entered / not set (by hand)": no stored input
                         r"(?:derived|computed|calculated)\b[^.;]{0,60}?,?\s+not (?:entered|set|typed|keyed)\b|"
                         # Y12-2a: "calculated ... rather than / instead of (being) entered / set / stored"
                         r"(?:derived|computed|calculated)\b[^.;]{0,60}?\s+(?:rather than|instead of)\s+"
                         r"(?:being\s+)?(?:entered|set|typed|keyed|stored|persisted)\b)", re.I)
_CLAIM_VERB = re.compile(r"\b(?:is|are|was|were|be)\b", re.I)


def _seg_match(column: str, cand: str) -> bool:
    """`cand` (snake_case) is a run of whole segments of `column`: progress matches manual_progress."""
    segs, want = column.lower().split("_"), cand.lower().split("_")
    return any(segs[k:k + len(want)] == want for k in range(len(segs) - len(want) + 1))


def _stored_bad(sent: str, u: Understanding) -> bool:
    m = _NOT_STORED.search(sent)
    if m is None:
        return False
    head = sent[:m.start()]
    verb = _CLAIM_VERB.search(head)
    words = [w.lower() for w in re.findall(r"[A-Za-z]+", head[:verb.start()] if verb else head)]
    if not words:
        return False
    cands = {words[-1]} | ({words[-2] + "_" + words[-1]} if len(words) >= 2 else set())
    for ent in (f for f in u.facts if f.kind == "data.entity"):
        snake = re.sub(r"(?<!^)(?=[A-Z])", "_", ent.key).lower()
        if ent.key.lower() not in words and snake not in words:
            continue
        cols = [str(x.get("name", "")) for x in ent.attrs.get("fields", []) if isinstance(x, dict)]
        cols += [f.key.split(".")[-1] for f in u.facts if f.kind == "data.column"
                 and str(f.attrs.get("table", "")).lower() in {ent.key.lower(), snake, snake + "s", ent.key.lower() + "s"}]
        if any(_seg_match(c, cand) for c in cols for cand in cands if c):
            return True
    return False


def check_stored_claims(md: str, u: Understanding | None, log: list | None = None) -> tuple[str, int]:
    """Y10-4: a sentence that says a field is not stored (or computed on the fly) is removed when the model of the
    entity it names has a column with that name."""
    if u is None:
        return md, 0

    def fix(sent: str) -> str | None:
        if _stored_bad(sent, u):
            _log(log, "stored", sent)
            return None
        return sent

    return _map_sentences(md, fix, log)


# Z5-5: "the row is removed/deleted" for a function that only sets a deleted_at column and never calls a delete
_ROW_GONE = re.compile(r"\b(?:row|record|entry)s?\s+(?:is|are|gets?|has been|have been)\s+(?:then\s+|finally\s+)?"
                       r"(?:removed|deleted|erased)\b|\b(?:removes?|deletes?|erases?)\s+the\s+(?:\w+\s+)?(?:row|record)\b", re.I)
_SOFT_SET = re.compile(r"\b\w*deleted(?:_at|_on)?\w*\s*=(?!=)|\bdeleted_at\b", re.I)
_HARD_CALL = re.compile(r"(?<![\w])delete\s*\(|\.delete\b|\bDELETE\s+FROM\b|\bdelete_from\b", re.I)
_SOFT_WORD = re.compile(r"\bsoft|tombstone|deleted_at|marks?\b[^.]*\bdeleted\b", re.I)


def _soft_only(u: Understanding, snap: Snapshot, fids: set[str]) -> bool:
    """Some definition of the name sets a deleted-style column and no definition calls a delete (a body that cannot be
    read keeps the claim)."""
    bodies = [_body(u, snap, f) for f in fids]
    if not bodies or any(b is None for b in bodies):
        return False
    bodies = ["\n".join(x for x in b.split("\n") if not x.lstrip().startswith(("@", "#"))) for b in bodies]   # `@router.delete(...)`
    return any(_SOFT_SET.search(b) for b in bodies) and not any(_HARD_CALL.search(b) for b in bodies)


def check_soft_delete(md: str, u: Understanding | None, snap: Snapshot, log: list | None = None) -> tuple[str, int]:
    """Z5-5: a clause saying a row "is removed/deleted" in a sentence whose first code span names a function that only
    sets `deleted_at` (a soft delete) goes. Sentences that say soft, a real delete call and unknown names stay."""
    if u is None:
        return md, 0
    by_name = _fn_index(u)

    def fix(sent: str) -> str | None:
        if not _ROW_GONE.search(sent) or _SOFT_WORD.search(sent):
            return sent
        m = _INLINE.search(sent)
        fids = by_name.get(m.group(1).strip().removesuffix("()")) if m else None
        if not fids or not _soft_only(u, snap, fids):
            return sent
        label, pieces, end = _split_sentence(sent)
        return _rebuild(sent, label, pieces, [bool(_ROW_GONE.search(t)) for _, t in pieces], end, "soft_delete", log)

    return _map_sentences(md, fix, log)


# Z5-3: "each feature has a web UI module ... and a backend module", true only when every web module folder has a
# backend module folder of the same name and the other way round (read from the snapshot's paths)
_EACH_PAIR = re.compile(r"\b(?:each|every)\s+(?:feature|module|domain)\s+(?:has|have|consists of|pairs)\b"
                        r"[^.;]*?\b(?:web|front-?end|UI)\b[^.;]*?\b(?:back-?end|server)\b[^.;]*", re.I)
_PAIR_SCOPED = re.compile(r"\b(?:in (?:this|the) (?:view|run|context|snapshot|scope)|in view|indexed)\b", re.I)
_PAIR_LEAD_END = re.compile(r"\b(?:in which|where|that|as|with|by|so|and|of|the)$", re.I)


def _module_sides(snap: Snapshot) -> tuple[set[str], set[str]]:
    web: set[str] = set()
    back: set[str] = set()
    for p in snap:
        parts = p.split("/")
        for i, seg in enumerate(parts[:-2]):
            if seg == "modules":
                (web if parts[0] == "apps" else back).add(parts[i + 1])
                break
    return web, back


def check_generalisations(md: str, snap: Snapshot, log: list | None = None) -> tuple[str, int]:
    """Z5-3: a sentence that says each feature has a web module and a backend module goes (the claim part only when
    a real lead-in stays) when the snapshot has a web module with no backend module or the reverse."""
    web, back = _module_sides(snap)
    if not web or not back or web == back:
        return md, 0

    def fix(sent: str) -> str | None:
        m = _EACH_PAIR.search(sent)
        if m is None or _PAIR_SCOPED.search(sent):
            return sent
        lead = sent[:m.start()].rstrip().rstrip(":,;").rstrip()
        _log(log, "generalisation", sent.strip())
        if len(lead.split()) < 4 or _PAIR_LEAD_END.search(lead):
            return None
        return lead + "."

    return _map_sentences(md, fix, log)


# ---- Y8-7: presentation of Sources lines, internal labels, meta phrases ----

_CITE_ONE = re.compile(r"\[[^\[\]\n]*\]\(\)")
_CITE_RANGE = re.compile(r"\[([^\[\]\n]+?):(\d+)(?:-(\d+))?\]\(\)")
_BARE_CITE = re.compile(r"\[([^\[\]\n]+?:\d+(?:-\d+)?)\](?!\()")


_CITE_ITEM = re.compile(r"^\s*[-*+]\s+(\[[^\[\]\n]+\]\([^()\n]*\))\s*$")   # Y12-5: `- [path:a-b]()`
_RAW_LABEL = re.compile(r"\[[CE]\d{1,2}\](?:\(\))?")       # Y11-4c: a context label of the brief, never a file


def strip_raw_labels(md: str, log: list | None = None) -> tuple[str, int]:
    """Y11-4b/4c/4d: a raw context label (`[C1]`, `[E5]`, with or without `()`) is deleted from prose and from Sources
    lines; it is never replaced by a name. A Sources line left with no citation goes (4b), and so does a line left
    with nothing. A label inside a code span is text and stays. Returns (text, lines changed)."""
    out: list[str] = []
    fence = False
    changed = 0
    lines = md.split("\n")
    skip = 0
    for k, ln in enumerate(lines):
        if skip:
            skip -= 1
            continue
        st = ln.strip()
        if st.startswith("```"):
            fence = not fence
            out.append(ln)
            continue
        if fence:
            out.append(ln)
            continue
        if st == "Sources:":
            items = []                                                # Y12-5: list items of citations under it
            for nxt in lines[k + 1:]:
                m = _CITE_ITEM.match(nxt)
                if m is None:
                    break
                items.append(m.group(1))
            if items:                                                 # become the Sources line
                skip = len(items)
                changed += 1
                out.append(ln[: len(ln) - len(ln.lstrip())] + "Sources: " + ", ".join(items))
                continue
            changed += 1                                              # 4b: an empty label goes
            _log(log, "sources", st)
            continue
        mask = _code_mask(ln)
        edits = []
        for m in _RAW_LABEL.finditer(ln):
            if mask[m.start()]:
                continue
            s = m.start()
            while s > 0 and ln[s - 1] == " ":
                s -= 1
            edits.append((s, m.end(), m.group(0)))
        if not edits:
            out.append(ln)
            continue
        changed += 1
        _log(log, "label", " ".join(t for _, _, t in edits))
        body = apply_edits(ln, [(s, e, "") for s, e, _ in edits]).strip()
        # Inline raw labels can leave a bare Sources: suffix. Keep the preceding prose.
        body = re.sub(r"(?<=[.!?])\s+Sources:\s*[,;]*$", "", body)
        if body == "" or body == "Sources:" or re.fullmatch(r"(?:[-*+]|\d+[.)])", body):
            continue
        out.append(ln[: len(ln) - len(ln.lstrip())] + body)
    return "\n".join(out), changed


_SELF_LINK = re.compile(r"\[([^\[\]\n]+)\]\(([^()\n]+)\)")


def _own_link(snap: Snapshot | None, text: str, target: str) -> bool:
    """Y12-5: `[path:a-b](path:a-b)`: the link target repeats the text and the path is a file of the snapshot."""
    if snap is None or target not in (text, re.sub(r":\d+(?:-\d+)?$", "", text)):
        return False
    return re.sub(r":\d+(?:-\d+)?$", "", text) in snap


def strip_sources_prose(md: str, log: list | None = None, snap: Snapshot | None = None) -> tuple[str, int]:
    """Y8-7a: a Sources line holds only citations: prose in it goes; a line with no citation left goes.
    Y11-4a: a line of citations without the label, with at least one whole-file citation, gets the label.
    Y12-5: `[path](path)` of a snapshot file is a citation in the generator's form (`[path]()`)."""
    out: list[str] = []
    changed = 0
    for ln in md.split("\n"):
        st = ln.strip()
        if not st.startswith("Sources:"):
            if _CITE_PIECES.fullmatch(st) and re.search(r"\[[^\[\]:\n]*\]\(\)", st):
                out.append(ln[: len(ln) - len(ln.lstrip())] + "Sources: " + st)
                continue
            out.append(ln)
            continue
        # A pure list of snapshot ranges is evidence, never manufacture links from prose.
        tokens = st.removeprefix("Sources:").strip().split()
        if snap and tokens and all(
            re.fullmatch(r"[^:\s\[\]]+:\d+(?:-\d+)?", t) and t.rsplit(":", 1)[0] in snap
            for t in tokens
        ):
            st = "Sources: " + ", ".join(f"[{t}]()" for t in tokens)
            changed += 1
        st = _SELF_LINK.sub(lambda m: f"[{m.group(1)}]()" if _own_link(snap, m.group(1), m.group(2)) else m.group(0), st)
        st = _BARE_CITE.sub(r"[\1]()", st)   # a `[path:a-b]` without `()` is a citation, not prose
        cites = _CITE_ONE.findall(st)
        rest = _CITE_ONE.sub("", st[len("Sources:"):]).strip(" ,;")
        if not rest:
            out.append(ln[: len(ln) - len(ln.lstrip())] + st)   # Y10-6a: the bare cites are linked too
            continue
        changed += 1
        _log(log, "sources", rest)
        if not cites:
            continue
        seps = [m for m in re.finditer(r"\[[^\[\]\n]*\]\(\)", st)]
        joined = cites[0]
        for k in range(1, len(cites)):
            between = st[seps[k - 1].end():seps[k].start()]
            joined += (between if re.fullmatch(r"[\s,;]*(?:and\s+)?", between) else ", ") + cites[k]
        out.append(ln[: len(ln) - len(ln.lstrip())] + "Sources: " + joined)
    return "\n".join(out), changed


def merge_sources(md: str, log: list | None = None) -> tuple[str, int]:
    """Y10-6b/6c: a Sources line directly after another Sources line (blank lines between are allowed) becomes one
    line: the first line keeps its place and holds the unique citations of both, in order. Returns (text, merges)."""
    out: list[str] = []
    last: int | None = None      # index in `out` of the last Sources line with nothing but blank lines after it
    fence = False
    merged = 0
    for ln in md.split("\n"):
        st = ln.strip()
        if st.startswith("```"):
            fence = not fence
        if not fence and st.startswith("Sources:") and _cite_only(st):
            if last is not None and all(not x.strip() for x in out[last + 1:]):
                cites = _CITE_ONE.findall(_BARE_CITE.sub(r"[\1]()", st))
                prev = _CITE_ONE.findall(out[last])
                uniq = list(dict.fromkeys(prev + cites))
                out[last] = out[last][: len(out[last]) - len(out[last].lstrip())] + "Sources: " + ", ".join(uniq)
                del out[last + 1:]
                merged += 1
                _log(log, "sources-merge", st)
                continue
            out.append(ln)
            last = len(out) - 1
            continue
        out.append(ln)
        if st:
            last = None
    return "\n".join(out), merged


def _cited_names(text: str, u: Understanding) -> set[str]:
    names: set[str] = set()
    for m in _CITE_RANGE.finditer(text):
        path, a = m.group(1), int(m.group(2))
        b = int(m.group(3) or a)
        for f in u.functions.values():
            if f.path == path and f.start <= b and a <= f.end:
                names.add(f.name.split(".")[-1])
    return names


def _blocks(md: str) -> list[tuple[str, str | None]]:
    """(kind, text) per blank-line block: B barrier (heading, table, fence), L a Sources-only line, P prose, blank."""
    raw: list[list[str] | None] = []
    cur: list[str] = []
    fence = False
    for ln in md.split("\n"):
        st = ln.strip()
        if st.startswith("```"):
            fence = not fence
        if not st and not fence:
            if cur:
                raw.append(cur)
                cur = []
            raw.append(None)
            continue
        cur.append(ln)
    if cur:
        raw.append(cur)
    out: list[tuple[str, str | None]] = []
    for b in raw:
        if b is None:
            out.append(("blank", None))
        elif any(x.strip().startswith(("```", "#", "|")) for x in b):
            out.append(("B", "\n".join(b)))
        elif len(b) == 1 and b[0].strip().startswith("Sources:"):
            out.append(("L", b[0].strip()))
        else:
            out.append(("P", "\n".join(b)))
    return out


def _realign_run(run: list[tuple[str, str]], u: Understanding, after_table: bool = False) -> tuple[list[str], int]:
    """Y8-7a: each Sources line goes to the prose paragraph whose words name the functions it cites (the paragraph
    above it keeps it unless that one names none of them and another paragraph of the run names some)."""
    prose = [k for k, (kind, _) in enumerate(run) if kind == "P"]
    owner: dict[int, int | None] = {}
    prev: int | None = None
    natural: dict[int, int | None] = {}
    for k, (kind, text) in enumerate(run):
        if kind == "P":
            prev = k
            continue
        natural[k] = prev
        if prev is None and after_table:          # Y14-4: a line that opens below a table stays where it is
            owner[k] = None
            continue
        names = _cited_names(text, u)
        best, best_score = prev, 0
        for p in prose:
            if prev is not None and p < prev:     # Y12-3: a line never moves up into an earlier paragraph
                continue
            score = len(names & set(re.findall(r"\w+", run[p][1])))
            if score > best_score or (score == best_score and score > 0 and p == prev):
                best, best_score = p, score
        prev_score = len(names & set(re.findall(r"\w+", run[prev][1]))) if prev is not None else 0
        owner[k] = best if best_score > prev_score else prev
    # Z5-6: no undo of a move into a paragraph that keeps a line of its own (Y14-4 undid every shift of a run once the
    # last line had no better paragraph, the overview/architecture case); a line moves only with evidence for its
    # target (best_score > prev_score), so two lines under one paragraph both cite it and merge_sources joins them
    placed: dict[int, list[str]] = {}
    lead: list[str] = []
    for k, (kind, text) in enumerate(run):
        if kind == "L":
            o = owner[k]
            (lead if o is None else placed.setdefault(o, [])).append(text)
    out = list(lead)
    for k, (kind, text) in enumerate(run):
        if kind == "P":
            out.append(text)
            out.extend(placed.get(k, []))
    moved = sum(1 for k in owner if owner[k] != natural[k])
    return out, moved


def realign_sources(md: str, u: Understanding | None) -> tuple[str, int]:
    """Y8-7a: Sources lines attach to the paragraph whose claims they cite (see _realign_run). Blocks that are not
    prose (headings, tables, fences) are barriers. Unchanged text comes back as it was."""
    if u is None:
        return md, 0
    blocks = _blocks(md)
    out: list[str] = []
    moved_total = 0
    i = 0
    after_table = False
    while i < len(blocks):
        if blocks[i][0] == "B":
            out.append(blocks[i][1] or "")
            after_table = any(x.strip().startswith("|") for x in (blocks[i][1] or "").split("\n"))
            i += 1
            continue
        j = i
        while j < len(blocks) and blocks[j][0] != "B":
            j += 1
        run = [(k, t) for k, t in blocks[i:j] if k != "blank" and t is not None]
        pieces, moved = _realign_run(run, u, after_table)
        after_table = False
        moved_total += moved
        out.extend(pieces)
        i = j
    if not moved_total:
        return md, 0
    return "\n\n".join(out) + ("\n" if md.endswith("\n") else ""), moved_total


# Y8-7b/7c: a `table:`, `fact:` or `context:` token never reaches the page; a citation to `context:` (no context
# file) is dropped with its line when nothing else is left
_CITE_LABEL = re.compile(r"\[(?:context|fact|table):[^\[\]\n]*\]\(\)\s*")
_TOKEN_LABEL = re.compile(r"(?:\s+(?:in|from|see|at|under|per))?\s*`?(?:table|fact|context):[\w\-]+(?:[.:][\w\-]+)*`?",
                          re.I)


_DANGLING_END = re.compile(r"\b(?:is|are|was|were|in|at|from|see|under|per|of|the|to|and|or)\.?$", re.I)


def _label_sentence(sent: str, log: list | None) -> str | None:
    """Y8-7b: a sentence with a `table:`/`fact:`/`context:` token loses the token; a sentence the token leaves
    dangling ("... is in table:x." -> "... is.") goes whole."""
    if not _TOKEN_LABEL.search(sent) and not _CITE_LABEL.search(sent):
        return sent
    token = (_TOKEN_LABEL.search(sent) or _CITE_LABEL.search(sent)).group(0).strip()
    new = re.sub(r"\s+([.,;:])", r"\1", re.sub(r"\s*\(\s*\)", "", _TOKEN_LABEL.sub("", _CITE_LABEL.sub("", sent)))).strip()   # Z5-2
    if new.strip(" .") == "" or _DANGLING_END.search(new.rstrip(".")):
        _log(log, "label", sent.strip())
        return None
    _log(log, "label", token)
    return new


_PATH_CITE = re.compile(r"[^\s\[\]:]*[./][^\s\[\]:]*(?::\d+(?:-\d+)?)?")


def _anchor_cites(ln: str) -> list[str]:
    """Y13-5: the `[Heading]()` cites of a Sources line whose text is not a file path (a section anchor)."""
    return [m.group(0) for m in _CITE_ONE.finditer(ln) if not _PATH_CITE.fullmatch(m.group(0)[1:-3])]


# Z4-7: the writer shows a fact without a real name as an em dash; the model spells it out in a table cell
_NOT_NAMED = re.compile(r"not named in (?:the )?source\.?", re.I)


def _dash_cells(md: str) -> tuple[str, int]:
    """Z4-7: a table cell that holds only "Not named in source" becomes an em dash."""
    out: list[str] = []
    fence = False
    n = 0
    for ln in md.split("\n"):
        if ln.strip().startswith("```"):
            fence = not fence
        if not fence and ln.lstrip().startswith("|"):
            cells = ln.split("|")
            for k, c in enumerate(cells):
                if _NOT_NAMED.fullmatch(c.strip()):
                    cells[k] = c.replace(c.strip(), "—")
                    n += 1
            ln = "|".join(cells)
        out.append(ln)
    return "\n".join(out), n


def collapse_blank_runs(md: str) -> str:
    """Z4-6: 3 or more blank lines in a row become one blank line, outside code fences."""
    out: list[str] = []
    blanks: list[str] = []
    fence = False
    for ln in md.split("\n"):
        if not fence and not ln.strip():
            blanks.append(ln)
            continue
        out.extend(blanks[:1] if len(blanks) >= 3 else blanks)
        blanks = []
        if ln.strip().startswith("```"):
            fence = not fence
        out.append(ln)
    out.extend(blanks[:1] if len(blanks) >= 3 else blanks)
    return "\n".join(out)


def strip_internal_labels(md: str, log: list | None = None) -> tuple[str, int]:
    out: list[str] = []
    fence = False
    changed = 0
    for ln in md.split("\n"):
        st = ln.strip()
        if st.startswith("```"):
            fence = not fence
        elif not fence and st.startswith("Sources:") and (_CITE_LABEL.search(ln) or _anchor_cites(ln)):
            # [context:none]() and the like: the cite goes; a Sources line left without a cite goes too.
            # Y13-5: so does a section-anchor cite `[Components]()`; the section then has no citation and is repaired
            new = _CITE_LABEL.sub("", ln)
            for c in _anchor_cites(new):
                new = new.replace(c, "", 1)
            new = re.sub(r"(?<=[:,])\s*,", "", re.sub(r"\s{2,}", " ", new)).rstrip().rstrip(",").rstrip()
            changed += 1
            _log(log, "label", "context cite in a Sources line")
            if new.strip() in ("", "Sources:"):
                continue
            ln = new
        out.append(ln)
    text, n = _map_sentences("\n".join(out), lambda sent: _label_sentence(sent, log))
    text, k = _dash_cells(text)                                            # Z4-7
    if k:
        _log(log, "label", "Not named in source")
    return text, changed + n + k


# Y8-5 (moved from context.py, where writer hints use it): the test of the nearest `if` above a fact's line
_IF_LINE = re.compile(r"^(?:if|elif)\b")


def _indent(line: str) -> int:
    return len(line) - len(line.lstrip())


def _condition(if_line: str) -> str:
    """The test of an `if`/`elif` line, its keyword, brackets and block colon removed; cut at 80 characters."""
    cond = re.sub(r"^(?:if|elif)\s*", "", if_line.strip())
    cond = re.sub(r"\s*(?::|\{)\s*$", "", cond).strip()
    if cond.startswith("(") and cond.endswith(")"):
        cond = cond[1:-1].strip()
    cond = " ".join(cond.split())
    return cond if len(cond) <= 80 else cond[:79] + "…"


def enclosing_condition(f, fn, snap: Snapshot) -> str | None:
    """The test of the nearest `if` that encloses the fact's line (the first shallower line above it must be an
    `if`); None when the line is in no `if` of its function."""
    sf = snap.get(f.path)
    if sf is None or sf.skipped or not 1 <= f.start <= len(sf.lines):
        return None
    lines = sf.lines
    here = _indent(lines[f.start - 1])
    low = max((fn.start if fn is not None else 1) - 1, 0)
    for k in range(f.start - 2, low - 1, -1):
        if not lines[k].strip() or _indent(lines[k]) >= here:
            continue
        return _condition(lines[k]) if _IF_LINE.match(lines[k].strip()) else None
    return None


# Z3-1 (audit slice13, component--core-auth): a cite whose file neither defines nor mentions the function the sentence
# names is moved to the one snapshot file that defines it
_CITE_LINK = re.compile(r"\[([^\[\]\n]+?):(\d+)(?:-(\d+))?\]\(\)")


def _definers(tok: str, u: Understanding, snap: Snapshot, by_name: dict[str, set[str]]) -> dict[str, list[tuple[int, int]]]:
    """path -> ranges of the functions or classes named `tok` (def/class lines of a file count with no range)."""
    out: dict[str, list[tuple[int, int]]] = {}
    for fid in by_name.get(tok, ()):
        f = u.functions[fid]
        out.setdefault(f.path, []).append((f.start, f.end))
    if "." not in tok:
        for p, (_, defs, _) in _word_index(snap).items():
            if defs.get(tok):
                out.setdefault(p, [])
    return out


def _mentions(path: str, tok: str, snap: Snapshot) -> bool:
    idx = _word_index(snap).get(path)
    return idx is not None and idx[0].get(tok.split(".")[-1], 0) > 0


def _cite_context(lines: list[str], i: int) -> str:
    """The prose a citation on line i belongs to: its own line before `Sources:`, or the paragraph above a Sources line."""
    ln = lines[i]
    k = ln.find("Sources:")
    if k > 0:
        return ln[:k]
    if k < 0:
        return ln
    j = i - 1
    while j >= 0 and not lines[j].strip():
        j -= 1
    block: list[str] = []
    while j >= 0 and lines[j].strip() and not lines[j].lstrip().startswith(("#", "|", "```", "Sources:")):
        block.append(lines[j])
        j -= 1
    return " ".join(reversed(block))


def repoint_citations(md: str, u: Understanding | None, snap: Snapshot, log: list | None = None,
                      rewrites: list | None = None, allowed: set[str] | None = None) -> tuple[str, int]:
    """Z3-1: a citation `[path:a-b]()` whose sentence (one sentence) names in code spans exactly one function or class defined in
    the snapshot, where the cited file neither mentions it nor is named in the sentence, and exactly one function range
    in exactly one file defines it, is replaced by that file and range. A range already covered by another cite of the same line makes the
    wrong cite go instead. A name defined in two files, or not in the snapshot, does not fire."""
    if u is None:
        return md, 0
    by_name = _fn_index(u)
    lines = md.split("\n")
    fence = False
    changed = 0
    for i, ln in enumerate(lines):
        st = ln.strip()
        if st.startswith("```"):
            fence = not fence
            continue
        if fence or not st or st.startswith(("#", "|")):
            continue
        cites = list(_CITE_LINK.finditer(ln))
        if not cites:
            continue
        ctx = _CITE_LINK.sub("", _cite_context(lines, i))
        toks = list(dict.fromkeys(m.group(1).strip().removesuffix("()") for m in _INLINE.finditer(ctx)))
        defined = {t: _definers(t, u, snap, by_name) for t in toks if re.fullmatch(r"[A-Za-z_][\w.]*", t)}
        idents = list(defined)
        defined = {t: d for t, d in defined.items() if d}
        if len(defined) != 1 or len([x for x in _split_sents(ctx.strip()) if x.strip()]) != 1:
            continue    # one sentence, one defined name: a Sources line below a longer paragraph cites all of it
        cur = [[m.group(1), int(m.group(2)), int(m.group(3) or m.group(2)), m.span(), False] for m in cites]
        for c in cur:
            if c[0] not in snap or any(_mentions(c[0], t, snap) for t in idents) or posixpath.basename(c[0]) in ctx:
                continue
            targets = {(next(iter(d)), d[next(iter(d))][0]) for d in defined.values()
                       if len(d) == 1 and len(d[next(iter(d))]) == 1}
            if len(targets) != 1:
                continue
            (path, (a, b)), = ((p, r) for p, r in targets)
            c[4] = (path, a, b)
        edits: list[tuple[int, int, str]] = []
        for k, c in enumerate(cur):
            if not c[4]:
                continue
            path, a, b = c[4]
            covered = any(o is not c and (o[4][0] if o[4] else o[0]) == path
                          and (o[4][1] if o[4] else o[1]) <= a and b <= (o[4][2] if o[4] else o[2])
                          and not (o[4] and k > cur.index(o)) for o in cur)
            old = ln[c[3][0]:c[3][1]]
            edits.append((c[3][0], c[3][1], "" if covered else f"[{path}:{a}-{b}]()"))
            if rewrites is not None:
                rewrites.append({"from": old, "to": "" if covered else f"[{path}:{a}-{b}]()"})
            if allowed is not None and not covered:
                allowed.add(f"{path}:{a}-{b}")
        if not edits:
            continue
        new = ln
        for s0, e0, rep in sorted(edits, reverse=True):
            new = new[:s0] + rep + new[e0:]
        new = re.sub(r",\s*,", ",", new)
        new = re.sub(r"(Sources:)\s*,\s*", r"\1 ", new)
        new = re.sub(r",\s*$", "", new)
        new = re.sub(r"(?<=\S)[ \t]{2,}(?=\S)", " ", new)
        lines[i] = new
        changed += len(edits)
    return ("\n".join(lines), changed) if changed else (md, 0)


# Z3-3 (audit slice13, architecture :198): "X is read in N places" where N is the row count of a table on the page
# and the facts of X across the snapshot give another number
_COUNT_CLAIM = re.compile(r"^(?P<subj>[^.]*?)\s+(?:is|are)\s+(?P<verb>read|written|accessed)\s+in\s+(?P<n>\w+)\s+"
                          r"(?:places|ways|spots|locations)\b", re.I)
_VERB_OPS = {"read": {"read"}, "written": {"create", "update", "delete"},
             "accessed": {"read", "create", "update", "delete"}}
_SUBJ_TAIL = re.compile(r"\s+(?:data|records?|rows?|entity|entities|table)$", re.I)


def _table_rows(md: str) -> list[tuple[int, int, str]]:
    """(first line, data-row count, text) of every pipe table of the page."""
    out: list[tuple[int, int, str]] = []
    lines = md.split("\n")
    i = 0
    while i < len(lines):
        if lines[i].lstrip().startswith("|"):
            j = i
            while j < len(lines) and lines[j].lstrip().startswith("|"):
                j += 1
            rows = [ln for ln in lines[i:j] if not _SEP_ROW.match(ln.strip())]
            out.append((i, max(len(rows) - 1, 0), "\n".join(lines[i:j]).lower()))
            i = j
        else:
            i += 1
    return out


_GENERATED_COUNT = re.compile(
    r"^(?:(?:this|the) (?:section|table|component|module|page) "
    r"(?:has|lists|shows|contains|defines|exposes|provides) |there (?:is|are) )?"
    r"(?:exactly |all )?(zero|\d+|" + "|".join(_NUM_WORDS) + r") (functions?|endpoints?|guards?|rows?)\b", re.I)


def _generated_counts(md: str, tables: dict[str, str], log: list | None) -> tuple[str, int]:
    """Compare a direct total only with the same section's intact, code-generated table."""
    nouns = {"function_table": "function", "endpoint_table": "endpoint",
             "guard_table": "guard", "table:http_endpoints": "endpoint"}
    lines = md.split("\n")
    starts = [0] + [i for i, kind in enumerate(_line_kinds(lines))
                    if i and kind == "heading" and lines[i].startswith("## ")] + [len(lines)]
    out = []
    changed = 0
    for start, end in zip(starts, starts[1:]):
        section = "\n".join(lines[start:end])
        counts = {}
        for pid, text in tables.items():
            noun = nouns.get(pid, nouns.get(pid.split(":")[0]))
            if noun and text and text in section:
                counts[noun] = len(text.splitlines()) - 2
        if len(counts) == 1:
            counts["row"] = next(iter(counts.values()))

        def fix(sent: str) -> str | None:
            m = _GENERATED_COUNT.match(sent.strip())
            if m and not re.match(r"\s+(?:of|from|in|out of|among|per)\b", sent.strip()[m.end():], re.I):
                expected = counts.get(m[2].lower().rstrip("s"))
                if expected is not None and (_num(m[1]) or 0) != expected:
                    _log(log, "table_count", sent)
                    return None
            return sent

        if counts:
            section, n = _map_sentences(section, fix, log)
            changed += n
        out.append(section)
    return "\n".join(out), changed


def check_table_counts(md: str, u: Understanding | None, log: list | None = None, *,
                       tables: dict[str, str] | None = None) -> tuple[str, int]:
    """Z3-3: a sentence "<Entity> is read/written in N places" whose N equals the data-row count of a table of the page
    that mentions the entity is a claim about the code taken from the table. It is removed unless the data.effect
    facts of that entity (distinct file and line) give exactly N. An entity with no effect fact is not judged."""
    md, removed = _generated_counts(md, tables, log) if tables else (md, 0)
    if u is None:
        return md, removed
    effects = [f for f in u.facts if f.kind == "data.effect" and f.attrs.get("entity")]
    entities = {str(f.attrs["entity"]).lower(): str(f.attrs["entity"]) for f in effects}
    rows_on_page = _table_rows(md)
    if not entities or not rows_on_page:
        return md, removed

    def fix(sent: str) -> str | None:
        m = _COUNT_CLAIM.match(sent.strip())
        n = _num(m.group("n")) if m else None
        if n is None:
            return sent
        subj = _SUBJ_TAIL.sub("", m.group("subj").strip().strip("`")).strip()
        ent = entities.get(subj.lower())
        if ent is None:
            return sent
        if not any(rows == n and ent.lower() in text for _, rows, text in rows_on_page):
            return sent
        ops = _VERB_OPS[m.group("verb").lower()]
        if len({(f.path, f.start) for f in effects if f.attrs["entity"] == ent and f.attrs.get("op") in ops}) == n:
            return sent
        _log(log, "table_count", sent)
        return None

    md, n = _map_sentences(md, fix, log)
    return md, removed + n


# Z4-3 (audit slice17, core-auth :69): "<file> defines/contains/declares/provides X, Y ..." against where X, Y are defined
_ATTRIB = re.compile(r"^(?:[^`,]{0,40},\s+)?(?:(?P<file>`[^`\n]+`)|it)\s+(?:also\s+)?(?:defines|contains|declares|provides)\b"
                     r"(?P<rest>.*)$", re.I | re.S)


def check_file_attribution(md: str, u: Understanding | None, snap: Snapshot, log: list | None = None) -> tuple[str, int]:
    """Z4-3: a sentence that says a file defines, contains, declares or provides named functions or classes is removed
    when one of them is defined in another snapshot file and not in that file. The file is the one named in the
    sentence, or ("It also contains ...") the last one named earlier in its paragraph. A name defined nowhere in the
    snapshot stays (D-41); so does a sentence with other verbs (uses, calls, imports)."""
    if u is None or not re.search(r"\b(?:defines|contains|declares|provides)\b", md):
        return md, 0
    before = _paragraph_paths(md, snap)
    by_name = _fn_index(u)

    def fix(sent: str) -> str | None:
        m = _ATTRIB.match(sent.strip())
        if m is None:
            return sent
        path = _snap_path(m.group("file").strip("`").strip(), snap) if m.group("file") else before.get(sent.strip())
        if path is None:
            return sent
        rest = re.split(r",?\s+(?:which|that|where|whose|when|while|because|so|set by|used by|called by)\b", m.group("rest"))[0]
        # Re-exports may be defined in another module. Only test the definition clause.
        rest = re.split(r",?\s+(?:and\s+)?(?:it\s+)?(?:lazily\s+)?re-exports?\b", rest, flags=re.I)[0]
        for t in (x.group(1).strip().removesuffix("()") for x in _INLINE.finditer(rest)):
            if not re.fullmatch(r"[A-Za-z_]\w*", t):
                continue
            where = _definers(t, u, snap, by_name)
            if where and path not in where:
                _log(log, "file_attribution", sent)
                return None
        return sent

    return _map_sentences(md, fix, log)


# Z3-4 (audit slice13, web tasks :92): "through the functions that <entry file> exposes" against the file's exports
_EXPORT_CLAIM = re.compile(
    r"\bfunctions?\s+(?:that|which)\s+(?P<who>this\s+(?:entry\s+point|entry\s+file|entry|file|module|barrel|"
    r"public\s+(?:API|surface))|`[^`\n]+`|the\s+(?:entry\s+point|entry\s+file|barrel))\s+"
    r"(?:exposes?|exports?|re-?exports?|provides?)\b"
    r"|\bfunctions?\s+(?:exposed|exported|re-?exported)\s+(?:by|from|through)\s+"
    r"(?P<who2>this\s+(?:entry\s+point|entry\s+file|entry|file|module|barrel)|`[^`\n]+`|the\s+(?:entry\s+point|barrel))",
    re.I)
_WRITE_WORD = re.compile(r"\b(?:changes?|writes?|written|writing|mutat\w+|creat\w+|updat\w+|delet\w+|sav\w+|persist\w*)\b",
                         re.I)
_WRITE_NAME = re.compile(r"^(?:create|update|delete|remove|save|post|put|patch|add|set|submit|mutate|write|upload|insert|"
                         r"move|rename|archive|restore|complete|toggle)", re.I)


def _export_names(sf) -> set[str] | None:
    """The names a TS/JS or Python entry file exposes (re-exports included); None when they cannot be listed."""
    if sf is None or sf.skipped:
        return None
    text = sf.text
    names: set[str] = set()
    if sf.path.endswith((".py", ".pyi")):
        if re.search(r"^\s*from\s+\S+\s+import\s+\*", text, re.M):
            return None
        allm = re.search(r"^__all__\s*=\s*[\[(]([^\])]*)[\])]", text, re.M | re.S)
        if allm:
            return set(re.findall(r"['\"](\w+)['\"]", allm.group(1)))
        names.update(re.findall(r"^(?:async\s+)?(?:def|class)\s+(\w+)", text, re.M))
        names.update(re.findall(r"^(\w+)\s*[:=]", text, re.M))
        for m in re.finditer(r"^from\s+\S+\s+import\s+\(?([^)\n]*(?:\n[^)\n]*)*?)\)?\s*$", text, re.M):
            for part in re.split(r"[,\s]+", m.group(1).replace("(", " ")):
                if part and part != "as" and re.fullmatch(r"\w+", part):
                    names.add(part)
        return names
    if re.search(r"\bexport\s+\*\s+from\b|module\.exports", text):
        return None
    for m in re.finditer(r"\bexport\s+(?:type\s+)?\{([^}]*)\}", text):
        for item in m.group(1).split(","):
            item = re.sub(r"^\s*type\s+", "", item.strip())
            if item:
                names.add(item.split(" as ")[-1].strip())
    for m in re.finditer(r"\bexport\s+\*\s+as\s+(\w+)", text):
        names.add(m.group(1))
    names.update(re.findall(r"\bexport\s+(?:default\s+)?(?:declare\s+)?(?:abstract\s+)?(?:async\s+)?"
                            r"(?:function\*?|class|const|let|var|interface|type|enum)\s+(\w+)", text))
    return names


def _declared(name: str, snap: Snapshot) -> bool:
    """`name` is declared as a function, class, constant or method somewhere in the snapshot."""
    pat = re.compile(rf"\b(?:function\*?|class|const|let|var|def|interface|type|enum)\s+{re.escape(name)}\b")
    return any(pat.search(f.text) for f in snap.values() if not f.skipped)


def _paragraph_paths(md: str, snap: Snapshot) -> dict[str, str]:
    """sentence -> the last snapshot file named in a code span of an earlier sentence of the same paragraph."""
    out: dict[str, str] = {}
    last: str | None = None
    for ln in md.split("\n"):
        st = ln.strip()
        if not st or st.startswith(("#", "|", "```", "Sources:")):
            last = None
            continue
        for x in _split_sents(_LIST_HEAD.sub("", ln, count=1)):
            if last:
                out[x.strip()] = last
            for m in _INLINE.finditer(x):
                p = _snap_path(m.group(1).strip(), snap)
                if p:
                    last = p
    return out


def check_export_claims(md: str, u: Understanding | None, snap: Snapshot, log: list | None = None) -> tuple[str, int]:
    """Z3-4: a sentence that says calls or writes go through the functions an entry file exposes is removed when the
    functions it names in code spans are not in that file's export list, or when it speaks of writes and no exported
    name is a write function. The file is the one named in the sentence, or the last one named earlier in its
    paragraph ("this entry point"); with no file, no export list (`export *`), or nothing to judge, it stays."""
    if u is None or not _EXPORT_CLAIM.search(md):
        return md, 0
    before = _paragraph_paths(md, snap)
    by_name = _fn_index(u)

    def fix(sent: str) -> str | None:
        m = _EXPORT_CLAIM.search(sent)
        if m is None:
            return sent
        who = (m.group("who") or m.group("who2") or "").strip()
        path = _snap_path(who.strip("`").strip(), snap) if who.startswith("`") else before.get(sent.strip())
        names = _export_names(snap.get(path)) if path else None
        if names is None:
            return sent
        spans = [t for t in (x.group(1).strip().removesuffix("()") for x in _INLINE.finditer(sent))
                 if re.fullmatch(r"[A-Za-z_]\w*", t) and (t in by_name or _declared(t, snap))]
        if spans:
            bad = any(t not in names for t in spans)
        else:
            bad = bool(_WRITE_WORD.search(sent[:m.start()])) and not any(_WRITE_NAME.match(n) for n in names)
        if bad:
            _log(log, "export_claim", sent)
            return None
        return sent

    return _map_sentences(md, fix, log)
