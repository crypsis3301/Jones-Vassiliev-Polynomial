"""Run the Trial 14 finite checks with standard-library Python 3.10+."""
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
for name in ['general','three','strip','models','rho','powers','bridge']:
    code=here/(name+'_check.py')
    print('Running',code.name,flush=True)
    subprocess.run([*command,code],cwd=here,check=True)
print('All Trial 14 finite checks passed.')
