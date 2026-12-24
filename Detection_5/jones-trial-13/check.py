"""Run all Trial 13 finite checks, using standard-library Python 3.10+."""
import json
from pathlib import Path
import subprocess
import sys

if not __debug__:
    raise RuntimeError("Enable assertions.")
here=Path(__file__).resolve().parent
planner=here.parent/'planner.py'
command=[sys.executable,'-IB']
subprocess.run([*command,planner,'--self-test'],check=True)
plan=json.loads(subprocess.check_output([*command,planner,here/'graph.json']))
assert plan==json.loads((here/'plan.json').read_text())
print('Planner replay passed.',flush=True)
for code in ['powers_check.py','flow_check.py','levels_check.py','explore_check.py','double_check.py','extreme_check.py']:
    print('Running',code,flush=True)
    subprocess.run([*command,here/code],cwd=here,check=True)
print('All Trial 13 finite checks passed.')
