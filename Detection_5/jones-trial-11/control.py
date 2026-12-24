"""Verify the 25-crossing counterexample to hit_coverage. Python 3.10+, no packages.
Run python3 -IB jones-trial-11/control.py. This requires no other files.
The braid, face and bridge routines adapt Trial 9 check_no_hits.py.
The strip parametrization follows Trial 10 check_heights.py.
"""
from collections import defaultdict,Counter
from itertools import combinations
if not __debug__:
    raise RuntimeError('Enable assertions')

VISITS = [-7, 6, -5, 20, -2, 11, 14, -1, -20, -24, -21, -3, 16, 21, -4, -9, 10, 13, 12,
 2, -11, -12, -23, -16, 3, 4, -25, 5, -6, 7, 8, -19, -18, 15, 1, -14, -15, 18,
 17, -10, 9, 22, 19, -8, -22, -17, -13, 23, 24, 25]
SIGNS = [1, 1, -1, -1, 1, 1, 1, -1, -1, -1, 1, -1, -1, 1, 1, -1, 1, 1, -1, 1, -1, -1,
 -1, -1, 1]
BRIDGES = [(6, 1, [(20, 1)]),
 (3, 1, [(23, 1), (33, -1)]),
 (16, 1, [(34, -1), (32, 1), (16, -1)]),
 (22, 1, [(30, -1)]),
 (8, 1, [(17, 1), (39, 1)]),
 (21, 1, [(9, 1), (41, 1)]),
 (23, 1, [(6, -1)]),
 (21, 1, [(42, 1)]),
 (30, 1, [(38, 1)]),
 (1, 1, [(23, 1), (13, 1), (24, -1)]),
 (31, 2, [(8, -1), (4, 1)]),
 (41, 1, [(22, -1)]),
 (38, 1, [(34, -1)]),
 (39, 1, [(4, -1)]),
 (38, 1, [(38, 1)]),
 (15, 2, [(42, 1), (2, -1)]),
 (31, 1, [(2, 1)]),
 (5, 3, [(21, 1), (9, 1), (24, -1)])]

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
    assert len(adj)==len(S)+1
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

def certify_unknot():
    v,s=capped_braid([-2,1,-3,-3,-2,-3,-3,-3,-2,-2,-2,3,3,2,2,1,3,-2])
    seed=next(u for f,u in moves(v,s) if f==[5,6,4])
    i=seed.index(18)
    assert seed[i:i+3]==[18,3,6]
    a,t,_=next(regen(seed,s,i,3,[(8,1)]))
    # Restore the retained labels. Give the new crossing label 6.
    idx=[1,2,4,5,7,8,9,10,11,12,13,14,15,16,17,6]
    a=[idx[abs(z)-1]*(1 if z>0 else -1) for z in a]
    a=a[-1:]+a[:-1]
    b=s.copy()
    for i,y in zip(idx,t):b[i-1]=y
    for labels in [[6,17,15],[4,7,5],[9,8,5],[8,10,5],[8,11,12],[11,8,13],
                   [11,14],[15,16],[17,7,2],[7,17,1],[7,4],[9,17,1],[1,6,9],
                   [5,12],[2,13],[10,17],[1,8],[6,9]]:
        a=next(u for f,u in moves(a,b) if f==labels)
    assert not a
    V,S=replay(v,s,BRIDGES)
    assert V==VISITS and S==SIGNS
    assert sorted(V)==[*range(-25,0),*range(1,26)]
    assert all(len(f)==3 for f,u in moves(V,S))
    print('Unknot verified, face counts by size',Counter(map(len,faces(V,S))))

def strips(word,signs):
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
    return v,x,leaders
def core(v,s,p=1000000007,y=7):
    W,x,I=strips([abs(z)-1 for z in v],s)
    n=len(x)
    print('r',n,'strips',I,x,flush=True)
    N=1<<n
    a=[0]*N
    d=(-y-pow(y,-1,p))%p
    D=[pow(d,i,p) for i in range(2*n+3)]
    sites=[]
    for i in range(n):
        u=W.index(i)
        v=W.index(i,u+1)
        sites.append((u,(u-1)%(2*n),v,(v-1)%(2*n),x[i]%2))
    def rec(i,b,L):
        if i==n:
            a[b]=D[len(set(L))-1+b.bit_count()]
            return
        j,k,l,m,t=sites[i]
        def merge(z,u,v):
            return z.replace(z[u:u+1],z[v:v+1])
        rec(i+1,b,merge(merge(L,j,m),k,l))
        R=merge(merge(L,j,l),k,m) if t else merge(merge(L,j,k),l,m)
        rec(i+1,b+(1<<i),R)
    rec(0,0,bytes(range(2*n)))
    for i,h in enumerate(x):
        z=pow(-y*y,h,p); m=1<<i
        for j in range(0,N,2*m):
            for k in range(j,j+m):
                u=a[k]; w=(a[k+m]-u)*z
                a[k]=(u+w)%p
                a[k+m]=(u-w)%p
    assert a[0]==D[n]
    Z=[i for i,h in enumerate(a) if h==D[n]]
    print('hits',len(Z),[[I[j]+1 for j in range(n) if i>>j&1] for i in Z[:20]])
    return Z

def arrangements(v,s):
    for i in range(len(v)):
        w=v[i:]+v[:i]
        A=[]
        for x in w[:len(s)]:
            if -x in A:break
            A.append(x)
            if len(A)>1:
                P=list(map(abs,A))
                pairs=[(i,j) for i,j in combinations(P,2) if s[i-1]!=s[j-1]]
                if pairs:yield P,w[len(A):],pairs

def parallel(P,Q,s,side):
    n=len(s)
    t={i:x for i,x in enumerate(s,1)}
    row=P+[i+n for i in reversed(P)]
    cap=[i+2*n for i in P]
    for i in P:
        t[i+n]=-t[i]
        t[i+2*n]=t[i]
    for x in Q:
        i=abs(x)
        if i in P:
            step=side*t[i]*(1 if x<0 else -1)
            cap.extend([i,i+n,i+2*n][::step])
        else:cap.append(i)
    return [row,cap],t

def layer(words,p=1000000007,y=7):
    # Assign an incoming and outgoing dart to each occurrence
    visits=defaultdict(list)
    mates=[]
    for w in words:
        start=len(mates)
        for i in w:
            a=len(mates)
            visits[i].append(a)
            mates.extend([a-1,a+2])
        mates[start]=len(mates)-1
        mates[-1]=start
    # Process crossings in a greedy order to reduce the number of open ends
    halves={i:(a,a+1,b,b+1) for i,(a,b) in visits.items()}
    edges={i:{min(k,mates[k]) for k in h} for i,h in halves.items()}
    remain=set(visits)
    boundary=set()
    order=[]
    while remain:
        i=min(remain,key=lambda i:len(boundary^edges[i]))
        boundary^=edges[i]
        order.append(i)
        remain.remove(i)
    d=(-y-pow(y,-1,p))%p
    weight={s:[(-pow(y,h*s,p))%p for h in (1,2)] for s in (-1,1)}
    states={bytes(mates):0}
    layers=[]
    for i in order:
        a,b,c,e=halves[i]
        nxt={}
        steps=[]
        for k in states:
            for z in (((a,e),(b,c)),((a,c),(b,e))):
                v=bytearray(k)
                h=1
                for u,w in z:
                    f,g=v[u],v[w]
                    if f==w:h=h*d%p
                    else:v[f],v[g]=g,f
                    v[u]=v[w]=255
                t=nxt.setdefault(bytes(v),len(nxt))
                steps.append((t,h))
        layers.append((i,len(nxt),steps))
        states=nxt
    assert len(states)==1
    def bracket(signs):
        current=[1]
        for i,m,arcs in layers:
            nxt=[0]*m
            x,y=weight[signs[i]]
            for j,u in enumerate(current):
                a,h=arcs[2*j]
                b,k=arcs[2*j+1]
                nxt[a]+=u*x*h
                nxt[b]+=u*y*k
            current=[z%p for z in nxt]
        return current[0]
    return bracket,d

def measure(v,s,verbose=False):
    n=len(s)
    t=dict(enumerate(s,1))
    f,d=layer([list(map(abs,v))])
    assert f(t)==d
    singles=[]
    for i in t:
        t[i]*=-1
        if f(t)==d:singles.append(i)
        t[i]*=-1
    if verbose:print('single hits',singles,flush=True)
    hits=[]
    tested=0

    vals=Counter()
    for num,(P,Q,pairs) in enumerate(arrangements(v,s)):
        if verbose and num%50==0:print('progress',num,tested,flush=True)
        for side in (1,-1):
            w,t=parallel(P,Q,s,side)
            f,d=layer(w)
            assert f(t)==d*d%1000000007
            for i,j in pairs:
                for k in (n+i,n+j,2*n+i,2*n+j):t[k]*=-1
                z=f(t)
                vals[z]+=1
                if z==d*d%1000000007:hits.append((P,i,j,side))
                tested+=1
                for k in (n+i,n+j,2*n+i,2*n+j):t[k]*=-1
    print('tested',tested,'residues',len(vals),'modular hits',len(hits),hits[:2])
    assert (num+1,tested,len(vals))==(251,7538,148)
    return singles,hits

if __name__=='__main__':
    certify_unknot()
    assert core(VISITS,SIGNS)==[0]
    assert measure(VISITS,SIGNS)==([],[])
