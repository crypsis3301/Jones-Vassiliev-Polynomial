"""Reproducible retrieval, proof-plan comparisons and assignments for fresh agents."""
from hashlib import sha256
from pathlib import Path
import json
import re

from . import archive
from .engine import analyze, compile_library, closure, require


def fingerprint(data):
    return sha256(json.dumps(data, sort_keys=True, ensure_ascii=False).encode()).hexdigest()


def routes(lib, report):
    """Compare open inputs without using the goal itself as a translation."""
    edges = compile_library(lib)
    edges = {k: v for k, v in edges.items() if v.info["id"] not in report["without"]}
    goal = report["goal"]
    edges = {k: v for k, v in edges.items() if v.head != goal or v.obligation}
    classes, results = {}, []
    for plan in report["claims"][goal]["plans"]:
        if plan["conflicts"]:
            continue
        # Interderive sets of ground atoms only. Do not collapse conditional
        # rules with facts. Include their identities in the class key.
        tags = plan["missing"]
        rules = tuple(k for k in tags if edges[k].premises)
        heads = [edges[k].head for k in tags if not edges[k].premises]
        key = rules, frozenset(closure(edges, heads))
        group = classes.setdefault(key, len(classes) + 1)
        results.append({"plan": tags, "class": group,
                        "reverse": bool(tags) and set(tags) == set(plan["implied_by_goal"]),
                        "single_equivalent": len(tags) == 1 and tags == plan["implied_by_goal"]})
    return results


def change(lib, report, omitted):
    altered = analyze(lib, without=[*report["without"], *omitted])
    before = set(report["established"])
    after = set(altered["established"])
    def possible(r):
        return {tuple(p["missing"]) for p in r["claims"][r["goal"]]["plans"] if not p["conflicts"]}
    return {"remove": list(omitted), "state": altered["state"], "lost": sorted(before - after),
            "routes_removed": sorted(possible(report) - possible(altered)),
            "routes_exposed": sorted(possible(altered) - possible(report))}


def crawl(index, query, limit=6, hops=2):
    """Explore one seed and titles of its hits. Score each local query independently.

    Use round-robin over titles and diversify by document. Never follow guessed
    mathematical dependencies. A parent here records a retrieval path only.
    """
    require(1 <= limit <= 60 and 1 <= hops <= 3, "Expected limit 1..60 and hops 1..3")
    queue, seen, hits = [(query, None)], set(), []
    for depth in range(hops):
        if not queue:
            break
        queue = list(dict.fromkeys(queue))[:4]
        pools = [(q, parent, archive.search(index, q, limit * 2)) for q, parent in queue]
        queue = []
        quota = limit if depth == hops - 1 else len(hits) + max(1, (limit - len(hits)) // (hops - depth))
        for i in range(2 * limit):
            for q, parent, rows in pools:
                if len(hits) >= quota:
                    break
                if i >= len(rows):
                    continue
                row = rows[i]
                if row["path"] in seen:
                    continue
                seen.add(row["path"])
                rec = dict(row, query=q, parent=parent, depth=depth + 1)
                hits.append(rec)
                heading = re.sub(r"(?i)\b(theorem|corollary|lemma|proof|section|proposition)\b", " ", row["title"])
                words = re.findall(r"[^\W\d_]{4,}", heading)
                if len(words) >= 2:
                    queue.append((" ".join(words[:7]), len(hits)))
    return hits


def propose(lib, report, index=None):
    """Generate a neutral task and isolated review instructions for each live premise."""
    candidates = {}
    for group in routes(lib, report):
        for tag in group["plan"]:
            entry = candidates.setdefault(tag, {"classes": set(), "equivalent": False})
            entry["classes"].add(group["class"])
            entry["equivalent"] |= group["single_equivalent"]
    tasks = []
    for tag, meta in candidates.items():
        edge = report["edges"][tag]
        atom = edge["then"]
        meaning = lib["predicates"][atom.split()[0]]["meaning"]
        question = (" AND ".join(edge["if"]) + " implies " if edge["if"] else "") + atom
        task = dict(id=tag, statement=question, meaning=meaning, issue=edge["reason"],
                    query=edge["query"], test=edge["test"], single_equivalent=meta["equivalent"],
                    classes=sorted(meta["classes"]))
        task["retrieved"] = crawl(index, task["query"], 4) if index else []
        tasks.append(task)
    return sorted(tasks, key=lambda t: (t["single_equivalent"], -len(t["classes"]), t["id"]))


def packet(lib, task):
    rows = [f"# Assignment {task['id']}", "", lib.get("scope", ""), "",
            "## Exploration", "", task["statement"], "", task["meaning"], "",
            "First write the strongest independent consequence you can prove. Then identify a theorem in another field that supplies the missing operation. Give the translation both ways, all hypotheses, and a precise stopping point.", "",
            "## Adversarial test", "", task["test"], "",
            "## Review", "", "Reconstruct each implication. Check the ambient class, quantifiers, exceptional cases, and whether the goal would already be needed as a premise. Include any counterexample and its exact scope.", "",
            "## Retrieval leads", "", "Use these only after the independent attempt. None is a verified implication.", ""]
    for hit in task["retrieved"]:
        rows += [f"- {hit['path']}#L{hit['line']} ({hit['kind']}, hop {hit['depth']})",
                 "  " + " ".join(hit["snippet"].split())]
    return "\n".join(rows) + "\n"


def evaluate(lib, index=None, without=()):
    result = analyze(lib, without=without)
    result.update(title=lib.get("title", lib["goal"]), scope=lib.get("scope", ""),
                  library_id=fingerprint(lib), groups=routes(lib, result))
    result["tasks"] = propose(lib, result, index)
    result["ablation"] = [change(lib, result, [k]) for k in lib.get("audit", []) if k not in without]
    return result


def write_run(folder, lib, report):
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    for label, data in (("library", lib), ("report", report)):
        (folder / (label + ".json")).write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf8")
    for task in report["tasks"]:
        (folder / (task["id"] + ".md")).write_text(packet(lib, task), encoding="utf8")


def verify_run(folder):
    from .engine import load
    lib = load(Path(folder) / "library.json")
    r = load(Path(folder) / "report.json")
    require(r["library_id"] == fingerprint(lib), "Library snapshot changed")
    actual = evaluate(lib, without=r["without"])
    for key in actual:
        if key == "tasks":
            # Retrieval depends on the local snapshot. Only check task logic.
            expected = [dict(task, retrieved=[]) for task in r["tasks"]]
        else:
            expected = r[key]
        require(fingerprint(actual[key]) == fingerprint(expected), f"Replay mismatch in {key}")
    return {"state": actual["state"], "library_id": r["library_id"], "replayed": list(actual["claims"])}


def integrate(lib, submission, review=None):
    """Append a candidate, optionally admitting a separate exact-text review.

    This is a workflow check. It authenticates neither people nor mathematics.
    """
    from copy import deepcopy
    require(isinstance(submission, dict) and submission.get("status") == "candidate",
            "A submission must start as a candidate")
    require(isinstance(submission.get("author"), str) and submission["author"].strip(), "Missing author")
    package = deepcopy(lib)
    row = deepcopy(submission)
    # A submission may introduce vocabulary but never change an old definition.
    extension = row.pop("introduce", {})
    require(isinstance(extension, dict) and set(extension) <= {"sorts", "predicates", "questions"},
            "Only fresh vocabulary and diagnostic questions can be introduced")
    for key in ("sorts", "predicates"):
        additions = extension.get(key, {})
        require(isinstance(additions, dict) and not additions.keys() & package[key].keys(),
                "A term already has a meaning in the base library")
        package[key].update(additions)
    questions = extension.get("questions", [])
    require(isinstance(questions, list), "Questions must be an array")
    package.setdefault("questions", []).extend(questions)
    package["items"].append(row)
    compile_library(package)
    if review is not None:
        require(review.get("submission_id") == fingerprint(submission), "Review is for a different submission")
        require(review.get("library_id") == fingerprint(lib), "Stale review against a different library")
        require(review.get("verdict") == "accept" and review.get("evidence"), "No affirmative review evidence")
        package["items"][-1].update(status="checked", reviewer=review.get("reviewer"),
                                    review_evidence=review["evidence"],
                                    submission_id=review["submission_id"], base_id=review["library_id"])
        analyze(package)
    return package
