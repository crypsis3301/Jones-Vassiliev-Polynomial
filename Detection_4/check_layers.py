"""Route counts and exact switch layers. Requires check_heights.py."""
from runpy import run_path
from pathlib import Path
L=run_path(str(Path(__file__).with_name("check_heights.py")))

v,s=L['v'],L['s']
assert [i for i,t in enumerate(s,1) if t<0]==[6,7,8,12,13,14,15,17,18]
check=L['check']
F=[{i if (i+1)%36==j else j for i,j in f} for f in L['faces'](v,s)]
assert [sorted(F[i]) for i in [13,2,1,11,5,14]] == [
    [7,18,22,24],[0,14,16,18,21,25,29,31],[0,9,20,32,34],
    [6,17,24,26],[2,4,6,8,10,12,23,27,33],[8,19,22,34]]
sites=[([13,2,1],[7,18,0,9]),([11,5,14],[17,6,8,19])]
assert set(sites[0][0]).isdisjoint(sites[1][0])
for fs,es in sites:
    assert all({a,b}<=F[f] for f,a,b in zip(fs,es,es[1:]))
assert v[8:10]==[18,3] and v[18:20]==[-15,-16]
barriers=[set(es[1:-1]) for fs,es in sites]
assert [len(barriers[i]&{18,8}) for i in range(2)]==[1,1]
assert len(s)-4+sum(len(e-{18,8}) for e in barriers)==16
print("Simultaneous face routes. Individual costs 18, combined 16.")
from itertools import combinations
P=[1,2,4,5,7,8]
Q=[-2,3,-5,6,-8,-1,-3,-4,-6,-7]
s=[1,1,-1,-1,-1,1,1,1]
counts=[sum(check(P,Q,s,S)[0] for S in combinations(P,k)) for k in range(7)]
assert counts==[1,4,6,5,5,4,1]
print(counts)
