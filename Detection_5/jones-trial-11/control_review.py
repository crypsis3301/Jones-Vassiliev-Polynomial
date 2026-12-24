"""Second check by checkerboard expansion and binary nullity. Reads only constants."""
import ast
from pathlib import Path
from collections import defaultdict,Counter
from itertools import combinations

if not __debug__:raise RuntimeError("Use assertions.")
source=ast.parse(Path(__file__).with_name("control.py").read_text())
V,S,B=[ast.literal_eval(a.value) for a in source.body if isinstance(a,ast.Assign)][:3]
p=998244353
y=11
D=(-y-pow(y,-1,p))%p

def faces(words,s):
    # Darts leave a signed visit, travelling forward or backward.
    rev={}
    for w in words:
        for x,z in zip(w,w[1:]+w[:1]):
            rev[x,1]=z,-1
            rev[z,-1]=x,1
    assert len(rev)==4*sum(map(len,words))//2
    rot={}
    for i in {abs(x) for x,h in rev}:
        cycle=[(i,1),(-i,s[i]),(i,-1),(-i,-s[i])]
        rot.update(zip(cycle,cycle[1:]+cycle[:1]))
    seen={}
    F=[]
    for e in rev:
        if e in seen:continue
        a=e
        f=[]
        while a not in seen:
            seen[a]=len(F)
            f.append(a)
            a=rot[rev[a]]
        assert a==e
        F.append(f)
    assert len(F)==len(rev)//4+2
    return F,rev,seen

def evaluator(words,s):
    F,rev,R=faces(words,s)
    dual=defaultdict(set)
    for e,u in rev.items():dual[R[e]].add(R[u])
    C={0:1}
    stack=[0]
    while stack:
        j=stack.pop()
        for k in dual[j]:
            if k not in C:
                C[k]=-C[j]
                stack.append(k)
            assert C[k]==-C[j]
    assert len(C)==len(F)
    black=min((1,-1),key=lambda i:list(C.values()).count(i))
    edges=defaultdict(list)
    for j,f in enumerate(F):
        if C[j]!=black:continue
        for (x,h),(_,k) in zip(f,f[1:]+f[:1]):
            i=abs(rev[x,h][0])
            edges[i].append((1 if h==k else 2,j))
    G={}
    for i,((a,j),(b,k)) in edges.items():
        assert a==b
        G[i]=(j,k,a)
    # Subgraphs of the black Tait graph. A regular neighborhood has
    # 2*components - vertices + selected_edges boundary curves.
    vertices={j for i in G for j in G[i][:2]}
    count=Counter(j for i in G for j in G[i][:2])
    active=set()
    states={():0}
    steps=[]
    while G:
        i=min(G,key=lambda i:(sum((v not in active)-(count[v]==G[i][:2].count(v))
                                    for v in set(G[i][:2])),i))
        j,k,a=G.pop(i)
        count.subtract([j,k])
        active.update([j,k])
        active={v for v in active if count[v]}
        nxt={}
        step=[]
        for state in states:
            roots={v:min(c) for c in state for v in c}
            roots.setdefault(j,j)
            roots.setdefault(k,k)
            for add in (0,1):
                if add:
                    u,w=roots[j],roots[k]
                    roots={v:u if r==w else r for v,r in roots.items()}
                bits=defaultdict(list)
                for v,r in roots.items():
                    if v in active:bits[r].append(v)
                dead=len(set(roots.values()))-len(bits)
                post=tuple(sorted(tuple(sorted(d)) for d in bits.values()))
                step.append((nxt.setdefault(post,len(nxt)),pow(D,2*dead+add,p)))
        states=nxt
        steps.append((i,a,len(states),step))
    assert states=={():0}
    initial=pow(D,-len(vertices)-1,p)
    def calc(changes):
        v=[initial]
        for i,a,n,step in steps:
            w=[0]*n
            sign=-s[i] if i in changes else s[i]
            b,c=-pow(y,a*sign,p),-pow(y,(3-a)*sign,p)
            for q,t in enumerate(v):
                r,l=step[2*q]
                m,h=step[2*q+1]
                w[r]+=t*b*l
                w[m]+=t*c*h
            v=[x%p for x in w]
        return v[0]
    return calc

def bands():
    base=dict(enumerate(S,1))
    f=evaluator([V],base)
    assert f(())==1 and all(f([i])!=1 for i in base)
    vals=Counter()
    intervals=0
    for m in range(2,26):
        for k in range(50):
            w=V[k:]+V[:k]
            A=w[:m]
            if len(set(map(abs,A)))!=m:continue
            pairs=[(i,j) for i,j in combinations(map(abs,A),2) if base[i]+base[j]==0]
            if not pairs:continue
            intervals+=1
            shift=lambda x,t:x+(t if x>0 else -t)
            row=A+[shift(x,25) for x in A[::-1]]
            s=base.copy()
            for i in map(abs,A):
                s[i+25]=-s[i]
                s[i+50]=s[i]
            for side in (1,-1):
                cap=[shift(x,50) for x in A]
                for x in w[m:]:
                    if -x in A:
                        seq=[shift(x,t) for t in (0,25,50)]
                        if side*x*s[abs(x)]<0:seq.reverse()
                        cap+=seq
                    else:cap.append(x)
                f=evaluator([row,cap],s)
                assert f(())==D
                for i,j in pairs:
                    vals[f({i+25,j+25,i+50,j+50})]+=1
    print('intervals, count, distinct, hits',intervals,sum(vals.values()),len(vals),vals[D])
    assert (intervals,sum(vals.values()),len(vals),vals[D])==(251,7538,148,0)


def walsh():
    groups=[[1,14],[2],[3,16],[4],[5,6,7],[8,19],[9,10],[11],[12],[13],[15,18],
            [17],[20],[21],[22],[23],[24],[25]]
    F,rev,R=faces([V],dict(enumerate(S,1)))
    assert min(map(len,F))==2
    bb=[]
    for f in F:
        if len(f)==2:
            assert all(x*rev[x,h][0]<0 for x,h in f)
            if f[0][1]==f[1][1]:bb.append(tuple(sorted(abs(x) for x,h in f)))
    assert sorted(bb)==sorted(pair for g in groups for pair in zip(g,g[1:]))
    x=[sum(S[j-1] for j in g) for g in groups]
    n=len(x)
    w=[i for a in V for i,g in enumerate(groups) if abs(a)==g[-1]]
    A=[]
    for i in range(n):
        z=0
        for j in w[w.index(i)+1:w.index(i,w.index(i)+1)]:z^=1<<j
        A.append(z)
    even=sum(1<<i for i,h in enumerate(x) if h%2==0)
    N=1<<n
    T=[]
    for b in range(N):
        live=(N-1)^(b&even)
        piv={}
        for i,a in enumerate(A):
            if not live>>i&1:continue
            q=(a^(b&(1<<i)))&live
            while q:
                h=q.bit_length()
                if h not in piv:
                    piv[h]=q
                    break
                q^=piv[h]
        T.append(pow(D,b.bit_count()+live.bit_count()-len(piv),p))
    for i in range(n):
        m=1<<i
        for b in range(N):
            if b&m:T[b]-=T[b-m]
    for b in range(N):
        T[b]=T[b]*pow(-y*y,sum(h for i,h in enumerate(x) if b>>i&1),p)%p
    T[0]-=pow(D,n,p)
    for i in range(n):
        m=1<<i
        for b in range(N):
            if b&m:T[b-m],T[b]=T[b-m]+T[b],T[b-m]-T[b]
    zeros=[b for b,t in enumerate(T) if t%p==0]
    print('signed totals, masks, zeros',x,N,zeros)
    assert zeros==[0]


def provenance():
    # Start directly from a signed one-component map. Confirm every sphere
    # embedding, allowing simple bridges to move by a common high/low lift.
    seed=[2,-5,-6,7,-8,-12,13,-17,18,3,-4,6,-7,8,9,-10,11,14,-15,-16,1,-2,16,
          -18,17,15,-14,-13,12,-11,10,-9,5,4,-3,-1]
    signs=dict(enumerate([1,1,1,1,1,-1,-1,-1,1,1,1,-1,-1,-1,-1,1,-1,-1],1))
    def check(w,t):
        assert sorted(w)==sorted(list(t)+[-k for k in t])
        return faces([w],t)
    def move(w,t,L):
        F,r,_=check(w,t)
        for f in F:
            if sorted(abs(a) for a,h in f)!=sorted(L):continue
            E=[(x,r[x,h][0]) for x,h in f]
            if not any(min(e)>0 for e in E) or not any(max(e)<0 for e in E):continue
            assert len({x for e in E for x in e})==2*len(L)
            if len(L)==2:
                assert sum(t[i] for i in L)==0
                return [x for x in w if abs(x) not in L],{i:z for i,z in t.items() if i not in L}
            swap={a:b for e in E for a,b in [e,e[::-1]]}
            return [swap.get(x,x) for x in w],t
        raise ValueError(L)
    w,t=move(seed,signs,[5,6,4])
    k=w.index(18)
    q=w[k:]+w[:k]
    assert q[:3]==[18,3,6]
    q=[x for x in q if abs(x) not in (18,3,6)]
    assert q[7:9]==[-15,-16]
    w=[6]+q[:8]+[-6]+q[8:]
    t={i:z for i,z in t.items() if i not in (18,3)}
    t[6]=-1
    for L in [[6,17,15],[4,7,5],[9,8,5],[8,10,5],[8,11,12],[11,8,13],
              [11,14],[15,16],[17,7,2],[7,17,1],[7,4],[9,17,1],[1,6,9],
              [5,12],[2,13],[10,17],[1,8],[6,9]]:
        w,t=move(w,t,L)
    assert not w and not t
    w,t=seed,signs
    counts=[len(t)]
    for k,m,path in B:
        u=w[k:]+w[:k]
        a=1 if u[0]>0 else -1
        assert all(a*x>0 for x in u[:m])
        ids=sorted(set(t)-set(map(abs,u[:m])))
        q=[(ids.index(abs(x))+1)*(1 if x>0 else -1) for x in u if abs(x) in ids]
        t=dict(enumerate([t[i] for i in ids],1))
        add={}
        arc=[]
        for edge,h in path:
            assert edge not in add and 0<=edge<=len(q)
            i=len(t)+1
            t[i]=-a*h
            add[edge]=[-a*i]
            arc.append(a*i)
        w=[]
        for j in range(len(q)+1):w+=add.get(j,[])+q[j:j+1]
        w+=arc
        check(w,t)
        counts.append(len(t))
    assert w==V and t==dict(enumerate(S,1))
    print("seed reduced, counts",counts)
    F,r,_=check(w,t)
    legal=[]
    for f in F:
        if len(f)==3:
            L=[abs(a) for a,h in f]
            move(w,t,L)
            legal.append(sorted(L))
    print("triangles",legal)

if __name__=="__main__":
    provenance()
    walsh()
    bands()
