"""Exact state sums and two vacant-site controls. Requires check_heights.py."""
v=[4,-5,-6,7,9,-1,2,6,-7,-2,-3,-4,8,-9,1,3,5,-8]
s=[-1,1,1,1,-1,-1,-1,1,-1]
a,b=(14,17),(8,13)
from collections import Counter
from math import comb
from runpy import run_path
from pathlib import Path
L=run_path(str(Path(__file__).with_name("check_heights.py")))

faces,moves=L["faces"],L["moves"]
N=len(v)
def face(f):
    return {i:1 for i,j in f if (i+1)%N==j} | {
            j:-1 for i,j in f if (j+1)%N==i}
rows=list(map(face,faces(v,s)))
assert len(rows)==11
assert rows[9][14]==-rows[9][17] and rows[7][8]==-rows[7][13]
assert all(len(f)==3 for f,_ in moves(v,s))
def states(w,t):
    V=Counter()
    R={p:Counter() for p in (a,b)}
    U=[Counter() for _ in t]
    for h in range(1<<len(t)):
        l=bytes(range(N))
        e=sum(t)
        def glue(i,j):
            nonlocal l
            l=l.replace(bytes([l[i]]),bytes([l[j]]))
        for k,r in enumerate(t):
            i,j=w.index(k+1),w.index(-k-1)
            if h>>k&1:
                glue(i,j)
                glue(i-1,j-1)
                e+=r
            else:
                glue(i-1,j)
                glue(j-1,i)
        d=len(set(l))-1
        assert (e-d)%2==0
        z={(e-d)//2+k:(-1)**(len(t)+d)*comb(d,k) for k in range(d+1)}
        V.update(z)
        for i,j in R:
            if l[i]==l[j]: R[i,j].update(z)
        for k in range(len(t)):
            i,j=w.index(k+1),w.index(-k-1)
            if l[i-1]==l[j]: U[k].update(z)
    assert V==Counter({0:1})
    return R,U
R,U=states(v,s)
assert R[a]==Counter({-4:1,-3:-1,0:-1})
assert R[b]==Counter({-2:1,-1:-1,2:-1})
assert [i+1 for i,c in enumerate(U) if c==Counter({-3:-1,-2:1,1:1})]==[5]
assert U[0]==Counter({0:1})
w,t=v.copy(),s.copy()
for i,j in [a,b]:
    w[i+1:j+1]=w[i+1:j+1][::-1]
    for c in v[i+1:j+1]: t[abs(c)-1]*=-1
R2,U2=states(w,t)
assert R2[a]==R[b] and R2[b]==R[a]
assert all(sum(z!=0 for z in c.values())==1 for c in U2)
rows=list(map(face,faces(w,t)))
assert rows[0][14]==-rows[0][17] and rows[5][8]==-rows[5][13]
assert {tuple(sorted(f)) for f,_ in moves(w,t) if len(f)==2}=={(7,9),(3,4)}
N=36
w=[-2,1,-3,-3,-2,-3,-3,-3,-2,-2,-2,3,3,2,2,1,3,-2]
v,s=L["capped_braid"](w)
for tri in [[5,6,4],[7,5,4],[5,8,4]]:
    v=next(u for f,u in moves(v,s) if f==tri)
assert all(len(f)==3 for f,_ in moves(v,s))
a,b=(6,23),(10,21)
rows=list(map(face,faces(v,s)))
assert rows[7][6]==-rows[7][23] and rows[2][10]==-rows[2][21]
W,x=L["strips"]([abs(j)-1 for j in v],s)
assert len(x)==12
g,terms=L["expansion"](W,x)
add=L["insert"]
values=[]
for m,p in enumerate(terms):
    e=sum(t for k,t in enumerate(x) if m>>k&1)
    z={}
    add(z,p,2*e,(-1)**(e%2))
    values.append(z)
for i in range(12):
    for m in range(4096):
        if m>>i&1:
            r,c=values[m-(1<<i)],values[m]
            d=r.copy()
            add(d,c,0,-1)
            add(r,c)
            values[m]=d
assert not values[0] and all(values[1:])
R,_=states(v,s)
assert R[a]==Counter({-4:1,-3:-2,-2:1,0:-1,1:1,2:-1})
assert R[b]==Counter({k+2:c for k,c in R[a].items()})
u,t=v.copy(),s.copy()
for i,j in [(23,6),(10,21)]:
    ids=[(i+k+1)%36 for k in range((j-i)%36)]
    for r,h in zip(ids,ids[::-1]):
        u[r]=v[h]
        t[abs(v[r])-1]*=-1
assert sum(s)==sum(t)
assert [17] in [f for f,_ in moves(u,t)]
states(u,t)
print("Both transfers checked. Curl at 17.")
