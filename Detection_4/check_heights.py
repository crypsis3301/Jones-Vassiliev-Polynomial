"""Exact control for the height test. Reuses the local routines of Trials 7-9.
Run python3 -I -B check_heights.py. No external dependencies.
"""
from collections import defaultdict
from fractions import Fraction
from itertools import product
from math import comb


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


def rational_rank(rows):
    pivots={}
    for row in rows:
        v=list(map(Fraction,row))
        for j in sorted(pivots):
            if v[j]:
                v=[x-v[j]*y for x,y in zip(v,pivots[j])]
        if any(v):
            j=next(i for i,x in enumerate(v) if x)
            pivots[j]=[x/v[j] for x in v]
    return len(pivots)


def loops_by_arcs(word,totals,through):
    # Label each arc by the visit it leaves. Trace endpoint pairings directly.
    n=len(word)
    parent=list(range(n))
    def root(i):
        while parent[i]!=i:
            i=parent[i]
        return i
    def join(i,j):
        parent[root(i)]=root(j)
    for k,(a,b) in enumerate(visits(word)):
        p,q=(a-1)%n,(b-1)%n
        if not (through>>k)&1:  # oriented smoothing
            join(p,b)
            join(q,a)
        elif totals[k]%2:       # orientation-inconsistent transition
            join(p,q)
            join(a,b)
        else:                   # follow the traversal
            join(p,a)
            join(q,b)
    return len({root(i) for i in range(n)})


def loops_by_rank(A,totals,through):
    # Traldi's extended Cohn-Lempel equality, Theorem 4, arXiv:0903.4405.
    odd=sum((x%2)<<i for i,x in enumerate(totals))
    keep=(1<<len(A))-1-(through & ~odd)
    rows=[(a & keep) ^ (through & odd & (1<<i))
          for i,a in enumerate(A) if keep>>i & 1]
    return 1+len(rows)-binary_rank(rows)


def delta_power(n):
    assert n>=0
    return {2*j-n:(-1)**n*comb(n,j) for j in range(n+1)}


def insert(dest,poly,shift=0,factor=1):
    for exponent,value in poly.items():
        k=exponent+shift
        dest[k]=dest.get(k,0)+value*factor
        if not dest[k]:
            del dest[k]


def expansion(word,totals):
    # Output is delta^(2g) (V-1) split by slope, before evaluating the totals.
    A=interlace(word)
    r=len(A)
    assert r==len(totals)
    twice_g=binary_rank(A)
    assert twice_g%2==0
    coeff=[]
    for S in range(1<<r):
        loops=loops_by_arcs(word,totals,S)
        assert loops==loops_by_rank(A,totals,S)
        coeff.append(delta_power(loops-1+S.bit_count()+twice_g-r))
    # Subset Moebius transform expands the unused factors 1-(-t)^x_i.
    for i in range(r):
        for S in range(1<<r):
            if S>>i & 1:
                insert(coeff[S],coeff[S^(1<<i)],factor=-1)
    insert(coeff[0],delta_power(twice_g),factor=-1)
    return twice_g//2, coeff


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

def strips(word,signs):
    # Detect runs by consecutive visits in reverse order.
    p={i:i for i in word}
    arcs=set(zip(word,word[1:]+word[:1]))
    for i,j in arcs:
        if (j,i) in arcs and p[i]!=p[j]:
            assert signs[i]==signs[j]
            a,b=sorted((p[i],p[j]))
            p={k:(a if y==b else y) for k,y in p.items()}
    leaders=sorted(set(p.values()))
    v=[leaders.index(i) for i in word if p[i]==i]
    x=[sum(signs[j] for j in p if p[j]==i) for i in leaders]
    return v,x


def membership(v,example):
    W,x=strips([abs(i)-1 for i in v],s)
    assert len(x)==12
    g,terms=expansion(W,x)
    values=[]
    for b,q in enumerate(terms):
        n=sum(t for i,t in enumerate(x) if b>>i&1)
        f={}
        insert(f,q,2*n,(-1)**(n%2))
        values.append(f)
    for i in range(12):
        m=1<<i
        for b in range(len(values)):
            if b&m:
                h,k=values[b-m],values[b]
                l=h.copy()
                insert(l,k,0,-1)
                insert(h,k)
                values[b]=l
    assert not values[0] and all(values[1<<i] for i in range(12))
    if example==0:
        assert all(values[1:])
def val(words, signs):
    end=0; rows=defaultdict(list)
    for w in words:
        for j,x in enumerate(w,end): rows[x].extend((j,j-1 if j>end else end+len(w)-1))
        end+=len(w)
    n=len(signs)
    assert end==2*n
    edges=list(rows); B=set(); D={():1}
    y=2**(2*n+6)
    while edges:
        x=min(edges,key=lambda x:len(B^set(rows[x])))
        edges.remove(x)
        a,b,c,d=rows[x]; t=signs[x]; W=defaultdict(int)
        B.symmetric_difference_update(rows[x])
        for u,p in D.items():
            for m,z in enumerate([((a,d),(b,c)),((a,c),(b,d))]):
                r={i:i for g in u+z for i in g}
                def root(i):
                    while i!=r[i]:i=r[i]
                    return i
                for i,j in u+z:r[root(i)]=root(j)
                G=defaultdict(list)
                for i in r:
                    G[root(i)]
                    if i in B:G[root(i)].append(i)
                v=tuple(sorted(tuple(sorted(f)) for f in G.values() if f))
                k=len(G)-len(v)
                W[v]-=p*y**(4+t*(1+m)-k)*(-y*y-1)**k
        D=W
    return D[()],y
def check(P,Q,s,side):
    n=len(s)
    A=[abs(x) for x in P]
    S=[abs(x) for x in P if abs(x) in side]
    T=[i+n for i in A][::-1]
    R=[i+2*n for i in A]
    t={i+1:j for i,j in enumerate(s)}
    for i in A:
        t[i+n]=t[i] if i in S else -t[i]
        t[i+n+n]=-t[i+n]
    for x in Q:
        i=abs(x)
        if i in A:
            R.extend([i,i+n,i+n+n][::(-s[i-1] if x>0 else s[i-1])])
        else:R.append(i)
    v,y=val([A+T,R],t)
    ell=sum(t[i] for i in S)
    f=v*y**(2+max(-4*ell,0))-y**(4*len(t))*(y**(2+max(-4*ell,0))+(1+y**2+y**4)*y**max(4*ell,0))
    return f==0,ell

v,s=capped_braid([-2,1,-3,-3,-2,-3,-3,-3,-2,-2,-2,3,3,2,2,1,3,-2])
membership(v,0)
j=v.index(-1)
u=v[j:]+v[:j]
assert u[:7]==[-1,2,-5,-6,7,-8,-12]
assert v[j-1]==-3
N=len(v)
adj=[{i if (k-i)%N==1 else k for i,k in row} for row in faces(v,s)]
def incident(x):
    return {i for i,F in enumerate(adj) if v.index(x) in F}
a,b=incident(-3),incident(-12)
assert not a & b
assert all(not (adj[i]&adj[j]) for i in a for j in b)
assert incident(2)&a and incident(11)&b and incident(2)&incident(11)
results=[]
for S in [set(),{1},{12},{1,12}]:
    hit,ell=check(u[:7],u[7:],s,S)
    signs={i:(-a if i in S else a) for i,a in enumerate(s,1)}
    z,y=val([list(map(abs,v))],signs)
    z,rem=divmod(-z*y,1+y*y)
    assert rem==0
    value=0
    for k in range(160):
        c=z%y
        if c>y//2: c-=y
        z=(z-c)//y
        assert not (k%2 and c)
        value+=c*(-1)**(k//2)
    assert not z
    results.append((hit,ell,value))
assert results==[(True,0,1),(False,1,-11),(False,-1,9),(True,0,1)]
assert results[1][-1]*results[2][-1]-1 == 4*s[0]*s[11]*25
w=[-x if abs(x) in (1,12) else x for x in v]
bigons=[f for f,t in moves(w,list(signs.values())) if len(f)==2]
assert {1,12}<=set(sum(bigons,[]))
print("Isolated, distance 2, route length 7",results,bigons)
