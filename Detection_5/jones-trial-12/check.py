"""Run the finite checks and verify both planner reports with Python 3.10+."""
import json
from pathlib import Path
import subprocess
import sys

base = Path(__file__).resolve().parent
planner = base.parent / 'planner.py'
command = [sys.executable, '-IB']
if not __debug__:
    raise RuntimeError('Enable assertions.')


def run(script, *args):
    print('Checking', script.name, flush=True)
    subprocess.run([*command, script, *args], check=True, cwd=base.parent)


run(planner, '--self-test')
for suffix, count in [('', 9), ('-checked', 6)]:
    graph = base / f'graph{suffix}.json'
    plan = base / f'plan{suffix}.json'
    output = json.loads(subprocess.check_output([*command, planner, graph]))
    assert output == json.loads(plan.read_text())
    assert output['profile']['unresolved'] == count
    print(graph.name, 'unresolved formal subsets =', count, '/ 16', flush=True)
run(base.parent / 'jones-trial-11/disk32_review.py')
for code in ['fresh_check.py', 'overlap_check.py', 'strategy_check.py', 'matching_check.py', 'middle_check.py']:
    run(base / code)
print('All finite checks passed. The general arguments are in the proofs.')
