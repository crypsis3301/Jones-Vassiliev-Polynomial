"""Check a single crossing of the route on each of the 71-crossing controls.
Integer arithmetic throughout. A coefficient norm bound of 2**(2*n+1)
for a scaled bracket plus two for the candidate certifies equality.
"""
from pathlib import Path
if not __debug__:
    raise RuntimeError("Enable assertions")
from runpy import run_path
D=run_path(str(Path(__file__).resolve().parent / "check_no_hits.py"))
v,s=D["v"],D["s"]
L=D
from itertools import combinations
from collections import Counter,defaultdict
def evaluate(v,s):
    N=len(v); n=len(s)
    F=L["faces"](v,s)
    pairs={p for f in F for p in combinations(sorted({i if (j-i)%N==1 else j for i,j in f}),2)}
    A=L['interlace']([abs(i)-1 for i in v])
    print('n,genus,immediate moves',n,L['binary_rank'](A)//2,Counter(len(f) for f,u in L["moves"](v,s)))
    events=[]
    for i,t in enumerate(s,1):
        a,b=v.index(i),v.index(-i)
        events.append((a,(a-1)%N,b,(b-1)%N,t))
        assert len(set(events[-1][:4]))==4
    def order(start):
        E=events.copy(); Q=[]; B=set(); width=0
        z=E.pop(start); Q.append(z); B.update(z[:4])
        while E:
            z=min(E,key=lambda z:len(B^set(z[:4])))
            Q.append(z); E.remove(z); B^=set(z[:4]); width=max(width,len(B))
        return width,Q
    width,Q=min(order(i) for i in range(n))
    print('width',width,flush=True)
    assert width<=16
    y=1<<(2*n+8)
    unit=-(y*y+1)*y**(4*n-1)
    def step(st,z,choice):
        a,b,c,d,t=z
        B={x for k in st for x in k}
        p={k:k for k in B|set(z[:4])}
        def r(i):
            while p[i]!=i:i=p[i]
            return i
        for i,j in st+(((a,c),(b,d)) if choice else ((a,d),(b,c))):
            p[r(i)]=r(j)
        C=defaultdict(list)
        B^=set(z[:4])
        for u in p:
            C[r(u)]
            if u in B:C[r(u)].append(u)
        new=tuple(sorted(tuple(sorted(c)) for c in C.values() if c))
        loops=len(C)-len(new)
        weight=-y**(4+t*(1+choice)-loops)*(-y*y-1)**loops
        mov={u:min(C[r(u)],default=-1-r(u)) for u in p}
        return new,weight,mov
    states={():1}
    layers=[]
    for z in Q:
        nxt=defaultdict(int); edges={}
        for st,f in states.items():
            edges[st]=[step(st,z,c) for c in (0,1)]
            for u,w,m in edges[st]:nxt[u]+=w*f
        layers.append(edges)
        states=nxt
    assert (states[()]-unit)==0
    def compute(i,j):
        states={((),i,j):1}
        for E in layers:
            nxt=defaultdict(int)
            for (st,a,b),val in states.items():
                for u,w,m in E[st]:
                    c=m.get(a,a);d=m.get(b,b)
                    if c==d:c=d=-1
                    elif min(c,d)<0:continue
                    nxt[u,c,d]+=w*val
            states=nxt
        return states.get(((),-1,-1),0)
    i,j=v.index(-72),v.index(53)
    assert (i,j) in pairs
    seg=set(v[i+1:j+1])
    M=sum(s[abs(z)-1] for z in seg if -z not in seg)
    assert M==-1 and compute(i,j)*(-y*y)==unit
    print('Exact monomial at',i,j,'with M =',M)

for u in [v,next(w for f,w in D["moves"](v,s) if f==[54,26,25])]:
    w=[]
    for x in u:
        w.append(x)
        if x==60:w.extend([-72,-73])
        if x==-53:w.extend([72,73])
    t=s+[1,-1]
    assert any(len(f)==2 and r==u for f,r in D["moves"](w,t))
    assert all(not ({u.index(60),u.index(53)} <= {i if (j-i)%142==1 else j for i,j in f}) for f in L['faces'](u,s))
    evaluate(w,t)
    costs=[]
    i,j=w.index(-72),w.index(53)
    for a in [w[i+1:j+1],w[j+1:]+w[:i+1]]:
        b=[x for x in a if -x in a]
        costs.append((len(b)//2,D['binary_rank'](D['interlace']([sorted(set(map(abs,b))).index(abs(x)) for x in b]))//2)) 
    assert costs == [(16,5),(14,2 if u==v else 3)]
    print("Costs of the individual closures",costs)
