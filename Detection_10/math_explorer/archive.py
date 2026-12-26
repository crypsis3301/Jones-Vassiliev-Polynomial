"""Local, rebuildable search over the Jones research notes (SQLite FTS5).

build(root, dest) atomically refreshes the archive table in the SQLite file
dest and returns counts of files, records, statements and obstructions.
search(dest, query, limit=8) returns dictionaries with relative path, 1-based
starting line, title, snippet, score (higher first), kind and proof_type.
The latter describes the source form (statement, proof, or prose). Explicit
proof blocks are indexed separately. No match assigns a proof to a statement
or establishes validity. Titles and tags are retrieval aids only.

Queries are plain text, e.g. "coding theory support bound". A small vocabulary
connects phrases from different disciplines with similar effects. Matching
the user's actual words carries more weight than matching a vocabulary tag.
"""

from bisect import bisect_right
from contextlib import closing
from pathlib import Path
import re
import sqlite3


# Related search phrases, never mathematical equivalences. Avoid isolated
# polysemous words such as "code", "order", "degree", "prime" and "support".
_CONCEPTS = {
    "coding": ("coding theory", "error correcting", "reed muller", "hamming distance",
               "hamming distances", "minimum distance", "minimum weight", "support bound",
               "support size"),
    "amplification": ("amplification", "amplify", "large orbit", "many solutions",
                      "many assignments", "many resolutions", "multiplicity bound"),
    "probability": ("probability", "probabilistic", "concentration", "small ball",
                    "anti concentration", "anticoncentration", "littlewood offord"),
    "sparsity": ("rarity", "sparsity", "rare event", "small probability",
                 "anti concentration", "anticoncentration", "decay estimate"),
    "arithmetic": ("number theory", "arithmetic", "cyclotomic", "roots of unity",
                   "root of unity", "coprime", "galois conjugates", "prime powers"),
    "topology": ("low dimensional topology", "knot theory", "topology",
                 "dehn filling", "seifert", "branched cover", "isotopy"),
    "combinatorics": ("combinatorics", "enumeration", "counting", "pigeonhole",
                      "inclusion exclusion", "packing", "double counting"),
    "fourier": ("fourier analysis", "harmonic analysis", "fourier transform",
                "character sum", "exponential sum", "phase moment"),
    "boolean": ("boolean cube", "binary cube", "hypercube", "multilinear",
                "boolean function", "binary assignments"),
    "rigidity": ("rigidity", "rigid", "uniqueness", "determines", "determination",
                 "reconstruction", "injectivity"),
    "obstruction": ("obstruction", "obstructions", "counterexample", "counterexamples",
                    "negative control", "failed route", "failure", "missing hypothesis",
                    "remaining gap", "limitation", "limitations", "barrier"),
}
_WORDS = re.compile(r"[^\W_]+")
_STOP = set("a an and are as at be by can do does for from how if in is it of on or "
            "that the this to under when which with would effect discipline".split())
_PHRASES = sorted({p for phrases in _CONCEPTS.values() for p in phrases if " " in p},
                  key=lambda p: (-len(p), p))
_QUERY_TERMS = re.compile(r"\b(?:" + "|".join(_PHRASES) + r")\b|\w+")


def _tags(text):
    words = " " + " ".join(_WORDS.findall(text.casefold())) + " "
    return [name for name, phrases in _CONCEPTS.items()
            if any(f" {phrase} " in words for phrase in phrases)]


_NAMES = {"thm": "theorem", "lem": "lemma", "prop": "proposition", "cor": "corollary"}
_STATEMENTS = {"theorem", "lemma", "proposition", "corollary", "claim"}
_TEX = re.compile(
    r"\\begin\{(?P<env>theorem|thm|lemma|lem|proposition|prop|corollary|cor|claim|"
    r"proof|obstruction|counterexample|remark|example)\*?\}(?:\s*\[(?P<name>[^\]]*)\])?"
    r"|\\end\{(?:theorem|thm|lemma|lem|proposition|prop|corollary|cor|claim|proof|"
    r"obstruction|counterexample|remark|example)\*?\}"
    r"|\\(?:sub)*section\*?\{(?P<section>(?:[^{}]|\{[^{}]*\})*)\}"
    r"|\\begin\{document\}|\\end\{document\}|\\begin\{thebibliography\}"
)
_MD = re.compile(
    r"^ {0,3}(?:#{1,6}[ \t]+(?P<section>[^\n]+)|"
    r"\*\*(?P<label>(?:theorem|lemma|proposition|corollary|claim|counterexample|"
    r"obstruction|proof|negative control|remaining gap)\b[^*\n]*)\*\*)",
    re.I | re.M,
)
_HEADING = re.compile(
    r"^(theorem|lemma|proposition|corollary|claim|proof)(?:\s+\d+(?:\.\d+)*)?"
    r"(?=$|[.:,]|\s*[(–—-]|\s+of\b)", re.I,
)
_SPACE = re.compile(r"\s*")


def _clean(text):
    return " ".join(re.sub(r"\\label\{[^{}]*\}", " ", text).split())


def _extract(path):
    """Split at structural markers without executing TeX or following includes."""
    text = path.read_text(encoding="utf-8", errors="replace")
    tex = path.suffix == ".tex"
    if tex:
        text = re.sub(r"(?<!\\)%[^\n]*", "", text)
    else:
        text = re.sub(r"^ *(?:\x60{3}|~{3}).*?^ *(?:\x60{3}|~{3})[^\n]*",
                      lambda m: "\n" * m[0].count("\n"), text, flags=re.M | re.S)
    newlines = [m.start() for m in re.finditer("\n", text)]
    section = path.stem
    kind, title, start, anchor = "discussion", section, 0, 0
    if tex and r"\begin{document}" in text:
        start = anchor = text.index(r"\begin{document}")
    for marker in (list((_TEX if tex else _MD).finditer(text, start)) + [None]):
        end = marker.start() if marker else len(text)
        body = _clean(text[start:end])
        if body:
            tags = _tags(title + " " + body)
            if kind == "discussion" and "obstruction" in tags:
                kind = "obstruction"
            proof_type = "statement" if kind in _STATEMENTS else (
                "proof" if kind == "proof" else "prose")
            line = 1 + bisect_right(newlines, anchor - 1)
            yield line, kind, proof_type, title, body, " ".join(tags)
        if not marker or marker[0] in (r"\end{document}", r"\begin{thebibliography}"):
            break
        start, anchor = marker.end(), marker.start()
        kind, title = "discussion", section
        if marker["section"]:
            section = title = _clean(marker["section"])
            label = _HEADING.match(title) if not tex else None
            if label and not title.lower().startswith("proof of concept"):
                kind = label[1].lower()
        elif tex and marker["env"]:
            kind = _NAMES.get(marker["env"], marker["env"])
            title = kind.title() + " — " + (_clean(marker["name"] or "") or section)
        elif not tex:
            label = marker["label"].strip(".: ")
            match = _HEADING.match(label)
            if match:
                kind = match[1].lower()
            title = label + " — " + section
        else:
            anchor = _SPACE.match(text, start).end()
        if kind == "counterexample":
            kind = "obstruction"


def _sources(root):
    for folder in sorted(root.iterdir()):
        if not (folder.name.startswith("jones-") or folder.name == "prime-jones-distribution"):
            continue
        if folder.is_dir() and not folder.is_symlink():
            for path in sorted(folder.rglob("*")):
                if path.suffix in {".md", ".tex"} and not path.is_symlink() and path.is_file():
                    yield path


def build(root: Path, dest: Path) -> dict:
    """Replace the searchable records in one transaction, leaving other tables alone."""
    stats = dict(files=0, records=0, statements=0, obstructions=0)
    dest.parent.mkdir(parents=True, exist_ok=True)
    with closing(sqlite3.connect(dest)) as db, db:
        db.execute("BEGIN IMMEDIATE")
        db.execute("""CREATE VIRTUAL TABLE IF NOT EXISTS jones_archive USING fts5(
            path UNINDEXED, line UNINDEXED, kind UNINDEXED, proof_type UNINDEXED,
            title, body, tags, tokenize='porter unicode61')""")
        db.execute("DELETE FROM jones_archive")
        for source in _sources(root):
            stats["files"] += 1
            path = source.relative_to(root).as_posix()
            for line, kind, form, title, body, tags in _extract(source):
                db.execute("INSERT INTO jones_archive VALUES (?,?,?,?,?,?,?)",
                           (path, line, kind, form, title, body, tags))
                stats["records"] += 1
                stats["statements"] += form == "statement"
                stats["obstructions"] += kind == "obstruction"
    return stats


def search(dest: Path, query: str, limit: int = 8) -> list[dict]:
    """Rank literal words, adjacent phrases and related topics, hiding duplicate text."""
    if limit <= 0:
        return []
    normalized = " ".join(_WORDS.findall(query.casefold()))
    # Keep terms of art intact. Porter stems "coding" to "code", for instance.
    words = [w for w in _QUERY_TERMS.findall(normalized) if w not in _STOP][:32]
    # FTS sees only quoted word tokens and terms from the vocabulary above.
    terms = [f'{a} {b}' for a, b in zip(words, words[1:])] + words
    clauses = [f'{{title body}} : "{t}"' for t in dict.fromkeys(terms)]
    clauses += [f'tags : "{tag}"' for tag in _tags(query)]
    if not clauses:
        return []
    if not dest.is_file():
        raise FileNotFoundError(dest)
    sql = """
        SELECT path, line, kind, proof_type, title, body,
               snippet(jones_archive, 5, '', '', ' … ', 44) AS snippet,
               -bm25(jones_archive,0,0,0,0,3,1,0.2) *
               CASE WHEN proof_type='statement' THEN 1.65
                    WHEN kind='obstruction' THEN 1.15 ELSE 1 END AS score
        FROM jones_archive WHERE jones_archive MATCH ?
        ORDER BY score DESC, path, line"""
    seen, hits = set(), []
    with closing(sqlite3.connect(dest.resolve().as_uri() + "?mode=ro", uri=True)) as db:
        db.row_factory = sqlite3.Row
        for row in db.execute(sql, (" OR ".join(clauses),)):
            hit = dict(row)
            body = hit.pop("body")
            if body in seen:
                continue
            seen.add(body)
            hits.append(hit)
            if len(hits) == limit:
                break
    return hits
