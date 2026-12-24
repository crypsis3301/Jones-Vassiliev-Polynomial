"""Replay the exact finite computations for the research record. Standard library only."""
import json
from pathlib import Path
import subprocess
import sys

D = Path(__file__).resolve().parent
P = D.parent / "planner.py"

def run(*args, capture=False):
    return subprocess.run([sys.executable, "-IB", *args], check=True, text=True,
                          cwd=D, stdout=subprocess.PIPE if capture else None).stdout

if __name__ == "__main__":
    run(P, "--self-test")
    graphs = []
    for suffix in ("", "-geometry", "-checked"):
        graph = D / f"graph{suffix}.json"
        graphs.append(json.loads(graph.read_text()))
        computed = json.loads(run(P, graph, capture=True))
        assert computed == json.loads((D / f"plan{suffix}.json").read_text())
        print(graph.name, computed["profile"]["unresolved"], "of",
              computed["profile"]["total"], "supports unresolved", flush=True)
    before, middle, after = graphs
    assert middle == dict(before, facts=before["facts"] + ["binary_disk"])
    assert after == dict(middle, rules=[r for r in middle["rules"] if "hit_coverage" not in r["if"]])
    for filename in ("check_global.py", "check_rotation.py", "explorer_check.py", "explorer_derivative.py",
                     "growth_check.py", "control.py", "control_review.py",
                     "control_disk_check.py", "disk32_review.py"):
        print("Running", filename, flush=True)
        run(D / filename)
    print("All finite checks passed. These checks do not verify the general proofs.")
