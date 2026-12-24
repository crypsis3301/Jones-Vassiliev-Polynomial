"""Verify a 32-crossing unknot with no I, II or III move and no proper scalar disk.
The local files control.py, control_disk.py and control_candidate32.txt are required.
"""
from pathlib import Path
from runpy import run_path
from ast import literal_eval
if not __debug__:
    raise RuntimeError("Enable assertions")
folder=Path(__file__).resolve().parent
disk=run_path(str(folder/'control_disk.py'))
lib=disk['lib']
lib['certify_unknot']()
v,s=lib['VISITS'],lib['SIGNS']
target,signs,log=literal_eval((folder/'control_candidate32.txt').read_text())
for step in log:
    if isinstance(step,list):
        assert len(step)==3
        v=next(u for f,u in lib['moves'](v,s) if f==step)
    else:
        v,s=lib['replay'](v,s,[step])
assert (v,s)==(target,signs)
assert len(s)==32 and not list(lib['moves'](v,s))
pairs=disk['all_pairs'](v,s)
assert pairs==[(31,55,1676206324)]
print("No I, II or III move. One survivor in",len(v)*(len(v)-1)//2,"edge pairs",pairs)
