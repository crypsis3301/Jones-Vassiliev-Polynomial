#!/usr/bin/env python3
"""A diagram of the unknot without any cofacial monomial. Python 3, no packages.
Use python3 -I -B check_no_hits.py. Face and braid routines follow Trial 7.
The reduction of the seed and the half twists follow Trials 8 and 9.
"""
from itertools import combinations
from collections import defaultdict, Counter

if not __debug__:
    raise RuntimeError("Assertions must be enabled.")

def visits(word):
    r=len(word)//2
    positions=[[k for k,c in enumerate(word) if i==c] for i in range(r)]
    assert len(word)==2*r and r>0 and all(len(pair)==2 for pair in positions)
    return positions


def interlace(word):
    pairs=visits(word)
    return [sum(1<<j for j,(a,b) in enumerate(pairs) if (l<a<u) != (l<b<u))
            for l,u in pairs]


def binary_rank(rows):
    pivots={}
    for z in rows:
        while z:
            k=z.bit_length()
            if k not in pivots:
                pivots[k]=z
                break
            z^=pivots[k]
    return len(pivots)


def capped_braid(w):
    p=list(range(4))
    paths=[[] for k in p]
    for i,x in enumerate(w):
        a,b=abs(x)-1,abs(x)
        over=p[a if x>0 else b]
        for j in p[a:b+1]:
            paths[j].append((i+1) * (1 if j==over else -1))
        p[a],p[b]=p[b],p[a]
    # top slots 0,1,2,3 and bottom 4,5,6,7
    link=[1,0,4,5,2,3,7,6]
    v=[]
    signs=[1 if x>0 else -1 for x in w]
    t=0
    seen=set()
    while t not in seen:
        seen.add(t)
        if t<4:
            v+=paths[t]
            t=link[4+p.index(t)]
        else:
            i=p[t-4]
            for c in paths[i]:signs[abs(c)-1]*=-1
            v+=paths[i][::-1]
            t=link[i]
    assert len(seen)==4 and t==0
    return v,signs


def faces(v,s):
    N=len(v)
    todo={(i,d) for i in range(N) for d in (-1,1)}
    f=[]
    while todo:
        i,d=min(todo)
        row=[]
        while (i,d) in todo:
            todo.remove((i,d))
            j=(i+d)%N
            row.append((i,j))
            d*=-s[abs(v[j])-1]*(1 if v[j]>0 else -1)
            i=v.index(-v[j])
        f.append(row)
    assert len(f)==2+N//2
    return f

def moves(v,s):
    for row in faces(v,s):
        k=len(row)
        if k>3:continue
        labs=[abs(v[i]) for i,j in row]
        if len(set(labs))<k:continue
        if k==1:
            yield labs,[z for z in v if abs(z) not in labs]
            continue
        over=sum(v[i]>0 and v[j]>0 for i,j in row)
        under=sum(v[i]<0 and v[j]<0 for i,j in row)
        if (over,under)!=(1,1):continue
        if k==2:
            assert sum(s[i-1] for i in labs)==0
            yield labs,[z for z in v if abs(z) not in labs]
        elif len(set(i for e in row for i in e))==6:
            u=v.copy()
            for i,j in row:u[i],u[j]=v[j],v[i]
            yield labs,u


w=[-2,1,-3,-3,-2,-3,-3,-3,-2,-2,-2,3,3,2,2,1,3,-2]
seed,signs=capped_braid(w)
seed=next(u for f,u in moves(seed,signs) if f==[5,6,4])
# One all-over bridge is replaced by a simple all-over bridge with
# the same endpoints. The rotation test checks the new embedding.
i=seed.index(18)
seed=seed[i:]+seed[:i]
assert seed[:3]==[18,3,6]
j=[a for a in seed if abs(a) not in (18,3,6)]
k=j.index(-15)+1
assert j[k]==-16
seed=[6]+j[:k]+[-6]+j[k:]
signs[5]=-1
faces(seed,signs)
for labels in [[6,17,15],[4,7,5],[9,8,5],[8,10,5],[8,11,12],[11,8,13],
               [11,14],[15,16],[17,7,2],[7,17,1],[7,4],[9,17,1],[1,6,9],
               [5,12],[2,13],[10,17],[1,8],[6,9]]:
    seed=next(u for f,u in moves(seed,signs) if f==labels)
assert not seed

# Conjugate the reflected middle subword by the half twist on all four strands.
for a,b,h,j in [(9,15,231213,-123121),(8,13,-123212,231213),
                (13,28,312312,-213213)]:
    def half(h):
        p=list(range(4))
        z=list(map(int,str(abs(h))))
        for i in z:p[i-1],p[i]=p[i],p[i-1]
        assert len(z)==6 and p==[3,2,1,0]
        return [i if h>0 else -i for i in z]
    assert h*j<0
    u=w[:a]+half(h)+[(4-abs(i))*(1 if i>0 else -1) for i in w[a:b]]+half(j)+w[b:]
    w=[]
    for i in u:
        if w and w[-1]==-i:w.pop()
        else:w.append(i)
def shrink(v,s):
    while True:
        m=next(((f,u) for f,u in moves(v,s) if len(f)==2),None)
        if not m:return v,s
        f,u=m
        J=sorted(set(map(abs,u)))
        v=[(J.index(abs(i))+1)*(1 if i>0 else -1) for i in u]
        s=[s[i-1] for i in J]
v,s=shrink(*capped_braid(w))
for h in [[7,8,9],[36,34,35],[5,6,4],[3,33,1]]:
    v=next(u for f,u in moves(v,s) if f==h)
    v,s=shrink(v,s)


assert len(s)==34
def regen(v,s,i,m,p):
    u=v[i:]+v[:i]
    a=1 if u[0]>0 else -1
    assert 0<=i<len(v) and 0<m<len(v) and all(a*z>0 for z in u[:m])
    den=set(map(abs,u[:m]))
    ix=[z for z in range(1,len(s)+1) if z not in den]
    j=[(1 if x>0 else -1)*(ix.index(abs(x))+1) for x in u if abs(x) not in den]
    S=[s[x-1] for x in ix]
    n=len(j)
    mate={z:i for i,z in enumerate(j,1)}
    faces={};adj=defaultdict(list)
    for edge in range(n+1):
        for d in (1,-1):
            if (edge,d) in faces:continue
            f=(edge,d)
            e=edge
            while (e,d) not in faces:
                faces[e,d]=f
                adj[f].append((e,d))
                i=e+(d>0)
                if i in (0,n+1):
                    d=-d
                    continue
                z=j[i-1]
                d*=-S[abs(z)-1]*(1 if z>0 else -1)
                e=mate[-z]-(d<0)
    src=faces[n,1];dst=faces[0,1]
    visited={src}
    f=src
    for e,d in p:
        assert (e,d) in adj[f]
        f=faces[e,-d]
        assert f not in visited
        visited.add(f)
    assert f==dst
    for seq in (p,):
        bridge=[a*(len(S)+k+1) for k in range(len(seq))]
        new=j[:]
        for e,x in sorted(zip([e for e,d in seq],bridge),reverse=True):new.insert(e,-x)
        ns=S+[-d*a for e,d in seq]
        mov=list(moves(new+bridge,ns))
        if not any(len(f)<3 for f,_ in mov):yield new+bridge,ns,seq
def replay(v,s,seq):
    for i,m,p in seq:
        v,s=next((u,S) for u,S,path in regen(v,s,i,m,p) if path==p)
    return v,s
v,s=replay(v,s,[(51, 1, [(33, 1),
    (59, 1),
    (16, -1),
    (37, -1),
    (51, -1),
    (14, 1)]),
    (17, 1, [(19, -1),
    (48, -1),
    (54, 1),
    (36, -1),
    (16, 1),
    (35, 1),
    (46, 1)]),
    (4, 1, [(1, 1),
    (39, 1),
    (26, 1),
    (84, -1),
    (37, -1),
    (85, 1)]),
    (95, 5, [(40, 1),
    (27, 1),
    (45, -1),
    (84, -1),
    (46, 1),
    (38, -1),
    (86, 1)]),
    (94, 1, [(74, -1),
    (89, 1),
    (21, 1),
    (76, 1),
    (78, -1),
    (17, -1),
    (81, 1)])])
assert len(s)==58

for fl in [[26, 37, 38], [34, 30, 35], [3, 30, 1], [10, 12, 13], [12, 10, 16], [34, 5, 52], [3, 5, 53], [3, 34, 36], [52, 36, 53]]:
    v=next(r for f,r in moves(v,s) if f==fl)


v,s=replay(v,s,[(25, 1, [(74, 1),
    (43, -1),
    (3, 1),
    (42, 1),
    (71, -1),
    (37, -1)]),
    (8, 1, [(60, -1),
    (95, 1),
    (3, 1),
    (76, -1),
    (93, -1),
    (77, 1)]),
    (75, 2, [(17, 1),
    (85, 1)]),
    (76, 2, [(10, -1),
    (56, 1),
    (7, 1),
    (73, 1)]),
    (36, 1, [(1, -1),
    (55, 1)]),
    (10, 2, [(15, -1),
    (69, -1)]),
    (110, 1, [(90, 1)]),
    (45, 1, [(18, -1)]),
    (80, 1, [(39, -1),
    (139, 1)]),
    (5, 1, [(52, -1)]),
    (69, 2, [(71, -1),
    (123, -1)]),
    (106, 1, [(102, 1)]),
    (14, 1, [(40, 1)]),
    (114, 1, [(84, -1)]),
    (24, 1, [(52, -1)]),
    (127, 2, [(54, -1)])])
assert len(s)==71 and len(v)==142

def evaluate(v,s):
    N=len(v); n=len(s)
    F=faces(v,s)
    pairs={p for f in F for p in combinations(sorted({i if (j-i)%N==1 else j for i,j in f}),2)}
    A=interlace([abs(i)-1 for i in v])
    assert binary_rank(A)==48
    assert not any(len(f)<3 for f,_ in moves(v,s))
    print('n,genus,immediate moves',n,binary_rank(A)//2,Counter(len(f) for f,u in moves(v,s)))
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
    assert width<=13
    mod=65537
    y=7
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
            for u,w,m in edges[st]:nxt[u]+=w*f%mod
        layers.append(edges)
        states=nxt
    assert (states[()]-unit)%mod==0
    def compute(i,j):
        states={((),i,j):1}
        for E in layers:
            nxt=defaultdict(int)
            for (st,a,b),val in states.items():
                for u,w,m in E[st]:
                    c=m.get(a,a);d=m.get(b,b)
                    if c==d:c=d=-1
                    elif min(c,d)<0:continue
                    nxt[u,c,d]+=w*val%mod
            states=nxt
        return states.get(((),-1,-1),0)
    good=[]
    for i,j in sorted(pairs):
        seg=set(v[i+1:j+1])
        M=sum(s[abs(z)-1] for z in seg if -z not in seg)
        if (compute(i,j)*(-y*y)**max(0,-M)-unit*(-y*y)**max(0,M))%mod==0:
            print('mod hit',i,j,M)
            same=bool({abs(v[i]),abs(v[(i+1)%N])}&{abs(v[j]),abs(v[(j+1)%N])})
            good.append((same,M))
    print(len(pairs),len(good),sum(b for b,m in good),Counter(m for b,m in good))

    assert len(pairs)==463 and not good

    # Exact equalities for one pair of different occupied strips. Recompute
    # the transitions with enough base digits for coefficientwise comparison.
    assert A[2] != A[58]
    y=1 << (2*n+10)
    def restricted(ids):
        states={():1}
        for z,layer in zip(Q,layers):
            j=events.index(z)+1
            nxt=defaultdict(int)
            for st,h in states.items():
                for choice in range(1 if j in ids else 2):
                    new,w,_=step(st,z,choice)
                    nxt[new]+=h*w
            states=nxt
        return states[()]
    u=-restricted({3})*y**(1-s[2])
    v2=-restricted({59})*y**(1-s[58])
    w=restricted({3,59})*y**(2-s[2]-s[58])
    assert u==v2 and w==(-y*y-1)*u
    print("Transfer across different strips confirmed at 3 and 59.")

if __name__=="__main__":
    print("visits:",v)
    print("signs:",s)
    evaluate(v,s)
