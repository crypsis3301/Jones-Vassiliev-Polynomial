"""Run with python3 -m math_explorer from the prototype root."""
from pathlib import Path
import argparse
import json
import sqlite3
from .engine import Invalid, load, require
from .workflow import crawl, evaluate, fingerprint, integrate, verify_run, write_run

ROOT = Path(__file__).resolve().parents[1]
INDEX = ROOT / "exploration" / "cache" / "archive.sqlite"
DEFAULT = ROOT / "exploration" / "jones" / "library.json"


def emit(obj, path=None):
    data = json.dumps(obj, ensure_ascii=False, indent=2) + "\n"
    if path:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(data, encoding="utf8")
    else:
        print(data, end="")


def main():
    p = argparse.ArgumentParser(description="Explore a finite proof library and test Jones hypotheses.")
    sub = p.add_subparsers(dest="action", required=True)
    for name in ("index", "crawl", "run"):
        q = sub.add_parser(name)
        q.add_argument("--index", type=Path, default=INDEX)
        if name == "index":
            q.add_argument("--root", type=Path, default=ROOT)
        elif name == "crawl":
            q.add_argument("query")
            q.add_argument("--hops", type=int, default=2)
            q.add_argument("--limit", type=int, default=6)
        else:
            q.add_argument("library", type=Path, nargs="?", default=DEFAULT)
            q.add_argument("--out", type=Path, required=True)
            q.add_argument("--offline", action="store_true", help="Skip even local text retrieval.")
            q.add_argument("--without", nargs="+", default=[])
    q = sub.add_parser("verify")
    q.add_argument("folder", type=Path)
    q = sub.add_parser("lab")
    q.add_argument("--h", type=int, default=4)
    q.add_argument("--out", type=Path)
    q = sub.add_parser("ren")
    q.add_argument("--out", type=Path)
    q = sub.add_parser("wiring")
    q.add_argument("--out", type=Path)
    q = sub.add_parser("compatibility", help="Replay the five-strand algebra and orbit certificate")
    q.add_argument("--out", type=Path)
    q = sub.add_parser("insertions", help="Check every endpoint pairing for the exact local obstructions")
    q.add_argument("--out", type=Path)
    q = sub.add_parser("jets", help="Decide and construct integral Taylor prefixes of the Jones polynomial")
    q.add_argument("coefficients", type=json.loads, help="Coefficients in ascending powers of q-1")
    q.add_argument("--out", type=Path)
    q = sub.add_parser("fixed-jets", help="Test Taylor prefixes with a fixed integral Alexander module")
    q.add_argument("reference", type=json.loads, help="An actual base knot's coefficients")
    q.add_argument("target", type=json.loads, help="Requested prefix through the same degree")
    q.add_argument("--out", type=Path)
    q = sub.add_parser("interpolate", help="Match one knot's Jones jet in a second Alexander module")
    for name in ("base_a2", "base_delta_minus_one", "target_a2", "target_delta_minus_one", "order"):
        q.add_argument(name, type=int)
    q.add_argument("--out", type=Path)
    q = sub.add_parser("alternating", help="Find an independent alternating-group certificate")
    q.add_argument("--out", type=Path)
    q = sub.add_parser("explore", help="Search braids for nonabelian colorings and test Jones unity")
    q.add_argument("--depth", type=int, default=7)
    q.add_argument("--cases", type=int, default=10)
    q.add_argument("--out", type=Path)
    q = sub.add_parser("discover")
    q.add_argument("--template", type=json.loads)
    q.add_argument("--out", type=Path)
    q = sub.add_parser("submit")
    q.add_argument("library", type=Path)
    q.add_argument("candidate", type=Path)
    q.add_argument("--review", type=Path)
    q.add_argument("--out", type=Path, required=True)
    a = p.parse_args()
    try:
        if a.action == "index":
            from .archive import build
            require(a.root.is_dir(), "Missing archive root")
            emit(build(a.root, a.index))
        elif a.action == "crawl":
            emit(crawl(a.index, a.query, a.limit, a.hops))
        elif a.action == "run":
            from .view import render
            lib = load(a.library)
            require(not a.out.exists() or (a.out.is_dir() and not any(a.out.iterdir())),
                    "Choose an empty output folder to keep past rounds intact")
            result = evaluate(lib, None if a.offline else a.index, a.without)
            write_run(a.out, lib, result)
            (a.out / "index.html").write_text(render(result), encoding="utf8")
            emit({"state": result["state"], "goal": result["goal"], "groups": result["groups"],
                  "tasks": len(result["tasks"]), "output": str(a.out)})
        elif a.action == "verify":
            emit(verify_run(a.folder))
        elif a.action == "lab":
            from .joneslab import run
            emit(run(a.h), a.out)
        elif a.action == "ren":
            from .rencheck import run
            emit(run(), a.out)
        elif a.action == "wiring":
            from .wiring import run
            emit(run(), a.out)
        elif a.action == "compatibility":
            from .compatibility import run
            emit(run(), a.out)
        elif a.action == "insertions":
            from .insertions import run
            emit(run(), a.out)
        elif a.action == "jets":
            from .jets4 import check_cycle, synthesize
            check_cycle()
            emit(synthesize(a.coefficients), a.out)
        elif a.action == "fixed-jets":
            from .theta import compare
            emit(compare(a.reference, a.target), a.out)
        elif a.action == "interpolate":
            from .theta import interpolate
            emit(interpolate(a.base_a2, a.base_delta_minus_one,
                             a.target_a2, a.target_delta_minus_one, a.order), a.out)
        elif a.action == "alternating":
            from .alternating import discover
            emit(discover(), a.out)
        elif a.action == "explore":
            from .bridges import explore
            emit(explore(a.depth, a.cases), a.out)
        elif a.action == "discover":
            from .sweep import discover
            emit(discover(a.template), a.out)
        elif a.action == "submit":
            lib, item = load(a.library), load(a.candidate)
            require(not a.out.exists(), "Use a new library path")
            pkg = integrate(lib, item, load(a.review) if a.review else None)
            emit(pkg, a.out)
            emit({"library_id": fingerprint(lib), "submission_id": fingerprint(item),
                  "status": pkg["items"][-1]["status"]})
    except (OSError, Invalid, KeyError, TypeError, ValueError, sqlite3.Error) as e:
        p.error(str(e))


if __name__ == "__main__":
    main()
