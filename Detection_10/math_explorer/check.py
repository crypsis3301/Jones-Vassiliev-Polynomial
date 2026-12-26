"""One-command replay of the local Jones project from its unreviewed inputs."""
import json
from pathlib import Path

from .engine import analyze, load, require
from .workflow import fingerprint, integrate, verify_run
from . import joneslab, rencheck, wiring, sweep
from . import compatibility, bridges, alternating
from . import insertions, theta, jets4, lattice

PROJECT = Path(__file__).resolve().parents[1] / "exploration" / "jones"


def check(folder=PROJECT):
    def same(name, actual):
        require(fingerprint(load(folder / name)) == fingerprint(actual), f"Mismatch in {name}")
    initial = load(folder / "library.json")
    sub = load(folder / "transfer.json")
    review = load(folder / "review.json")
    pending = integrate(initial, sub)
    approved = integrate(initial, sub, review)
    same("pending.json", pending)
    same("library-next.json", approved)
    require("twists" not in analyze(pending)["established"], "Unreviewed theorem leaked")
    require("twists" in analyze(approved)["established"], "Reviewed statement missing")
    summary = {}
    for label, library in (("round-01", initial), ("round-02", approved)):
        same(label + "/library.json", library)
        summary[label] = verify_run(folder / label)["state"]
    shadow = {}
    for h in [4, 5]:
        rec = joneslab.run(h)
        same(f"braid{h}.json", rec)
        shadow[h] = {key: rec[key] for key in ("assignments", "unit_count", "descending_count")}
    same("ren.json", rencheck.run())
    discovered = sweep.discover()
    same("law.json", discovered)
    identity = (4, 5, 6, 7, 0, 1, 2, 3)
    top = [rencheck._expand(rencheck._block(identity, sweep.instantiate(sweep.DEFAULT, k))).get(identity, {})
           for k in (-1, 0, 3)]
    require(top == [{}, {6: -1, -6: -1}, {}], "Through-coefficient interpolation failed")
    connections = wiring.run()
    same("wiring.json", connections)
    require(all(h["physical"] == h["diagram"] and h["power"] == 0 and h["circles"] == 0
                for h in connections["hits"]), "Two-cap geometric check is inapplicable")
    v2 = folder.parent / "v2"
    proposal = load(v2 / "submission.json")
    third = integrate(approved, proposal, load(v2 / "review.json"))
    same("../v2/pending.json", integrate(approved, proposal))
    same("../v2/library.json", third)
    same("../v2/round-03/library.json", third)
    summary["round-03"] = verify_run(v2 / "round-03")["state"]
    require("separation" in analyze(third)["established"], "Missing separation theorem")
    # Replay the short proof witness and a distinct, independently found one.
    cert = compatibility.run()
    same("../v2/certificate.json", cert)
    found = alternating.discover()
    same("../v2/alternating.json", found)
    search = bridges.explore()
    same("../v2/search.json", search)
    v3 = folder.parent / "v3"
    fourth = third
    for i, destination in ((1, "library-1.json"), (2, "library.json")):
        sub = load(v3 / f"submission-{i}.json")
        same(f"../v3/pending-{i}.json", integrate(fourth,sub))
        fourth = integrate(fourth, sub, load(v3 / f"review-{i}.json"))
        same("../v3/"+destination, fourth)
    same("../v3/round-04/library.json", fourth)
    summary["round-04"] = verify_run(v3 / "round-04")["state"]
    require({"jets","interpolation"} <= set(analyze(fourth)["established"]),
            "Missing jet results")
    same("../v3/insertions.json", insertions.run())
    same("../v3/lattice.json", lattice.run())
    same("../v3/jet9.json", jets4.synthesize([1]+[0]*8+[6]))
    return {"replays": summary, "lab": shadow, "laws": discovered["laws"],
            "four_strand_steps": jets4.check_cycle(),
            "theta_STU": theta.run(),
            "hurwitz_labels": cert["labels"], "dimension": found["matrix_bound"],
            "separated_from_unity": sum(r.get("test") == "V differs" for r in search["cases"]),
            "wirings": sum(r["cases"] for r in connections["by_length"]),
            "hits": len(connections["hits"]),
            "scope": "Checked plan logic and finite algebra. Mathematical inputs and the geometric conclusion require their separate proofs."}


if __name__ == "__main__":
    print(json.dumps(check(), ensure_ascii=False, indent=2))
