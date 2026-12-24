"""Exploratory all-pair test of the scalar disk obstruction on the D43 drawing."""
from collections import defaultdict
from itertools import combinations
from pathlib import Path
from runpy import run_path
import ast

folder=Path(__file__).resolve().parent
lib=run_path(str(folder/'control.py'))
def source():
    rows=(folder/'diagram43.txt').read_text().splitlines()
    def get(name):
        return ast.literal_eval(next(x.split('=',1)[1] for x in rows if x.startswith(name+'=')))
    return list(map(int,get('D43').split())),get('s43')

def order(v,s):
    n=len(v)
    halves=[(v.index(i),(v.index(i)-1)%n,v.index(-i),(v.index(-i)-1)%n,t) for i,t in enumerate(s,1)]
    def greedy(start):
        remain=halves.copy()
        z=remain.pop(start)
        seq=[z]
        B=set(z[:4])
        cost=0
        while remain:
            z=min(remain,key=lambda z:len(B^set(z[:4])))
            B^=set(z[:4])
            cost+=2**len(B)
            remain.remove(z)
            seq.append(z)
        return cost,seq
    return min(greedy(i) for i in range(len(s)))[1]

def all_pairs(v,s,p=1000000007,y=7):
    # Build transitions between partial smoothings. Negative labels track closed circles.
    N=len(v)
    delta=(-y-pow(y,-1,p))%p
    def step(st,z,c):
        a,b,r,d,t=z
        present=set(k for arc in st for k in arc)
        assert len({a,b,r,d})==4
        parent={x:x for x in present|set(z[:4])}
        def root(i):
            while parent[i]!=i:i=parent[i]
            return i
        for u,w in st+(((a,r),(b,d)) if c else ((a,d),(b,r))):
            parent[root(u)]=root(w)
        kept=present^set(z[:4])
        parts=defaultdict(list)
        for u in parent:
            group=parts[root(u)]
            if u in kept:group.append(u)
        nxt=tuple(sorted(tuple(sorted(a)) for a in parts.values() if a))
        weight=-pow(y,t*(1+c),p)*pow(delta,len(parts)-len(nxt),p)%p
        live={u:min(parts[root(u)],default=-1-root(u)) for u in parent}
        return nxt,weight,live
    states={():1}
    layers=[]
    for z in order(v,s):
        nxt=defaultdict(int)
        transitions={}
        for st,value in states.items():
            transitions[st]=[step(st,z,c) for c in (0,1)]
            for k,w,live in transitions[st]:nxt[k]+=w*value%p
        layers.append(transitions)
        states=nxt
    assert states[()]%p==delta
    # Once both marks are on a single path, all suffixes contribute.
    suffix={():1}
    tails=[]
    for layer in reversed(layers):
        tails.append(suffix)
        suffix={st:sum(w*suffix[k] for k,w,m in arcs)%p for st,arcs in layer.items()}
    def same(i,j):
        states={((),i,j):1}
        good=0
        for layer,tail in zip(layers,reversed(tails)):
            nxt=defaultdict(int)
            for (st,a,b),value in states.items():
                for k,w,m in layer[st]:
                    u,h=m.get(a,a),m.get(b,b)
                    if u==h:good+=value*w*tail[k]%p
                    elif min(u,h)>=0:nxt[k,u,h]+=value*w%p
            states=nxt
            if not states:break
        return good%p
    prefix=[]
    mask=0
    for x in v:
        mask^=1<<(abs(x)-1)
        prefix.append(mask)
    out=[(i,j,prefix[i]^prefix[j]) for i,j in combinations(range(N),2) if same(i,j)==delta]
    return out

if __name__=='__main__':
    v,s=source()
    pairs=all_pairs(v,s)
    print(len(pairs),pairs)
    print('rank',run_path(str(folder.parent.parent/'Detection_4/check_no_hits.py'))['binary_rank']([u for i,j,u in pairs]))

def search(v,s,it,seed,limit):
    lib2=run_path(str(folder/'control_search.py'))
    rng=lib2['Random'](seed)
    def score(v,s):
        M=list(lib['moves'](v,s))
        if len(M)>3:return len(M)*4
        return len(M)*4+len(lib2['screen'](v,s)[0])
    pool=[(score(v,s),v,s,[])]
    best=pool[0][0]
    for i in range(it):
        _,a,b,log=pool[int(len(pool)*rng.random()**2)]
        r=lib2['mutation'](a,b,rng,limit)
        if r is None:continue
        v,s,z=r
        cost=score(v,s)
        if cost<best:
            print(i,len(s),cost,len(list(lib['moves'](v,s))),lib2['screen'](v,s)[0],flush=True)
            best=cost
            if not cost:
                print(v,s,log+[z])
                return v,s,log+[z]
        pool.append((cost,v,s,log+[z]))
        pool.sort(key=lambda x:x[0]+rng.random()*4)
        if len(pool)>24:pool.pop()
def flypes(v):
    out=[]
    n=len(v)
    for i in range(1,n//2+1):
        for a in (-1,1):
            for b in (-1,1):
                x,y=v.index(i),v.index(-i)
                A,B=0,0
                for j in range(1,n):
                    q=(x+j*a)%n
                    if q==y:break
                    A|=1<<q
                    B^=1<<(abs(v[q])-1)
                    C=B
                    for k in range(1,n):
                        p=(y+k*b)%n
                        if p==x or A>>p&1:break
                        C^=1<<(abs(v[p])-1)
                        if C==0 and 2<j+k<n-4:out.append((i,a,b,j,k))
    return out

def flype_info(v):
    n=len(v)
    prefix=[]
    M=0
    for w in v:
        M^=1<<abs(w)
        prefix.append(M)
    if len(set(prefix))<n:return None
    lookup={a:i for i,a in enumerate(prefix)}
    out=[]
    for i in range(1,n//2+1):
        x,y=v.index(i),v.index(-i)
        key=prefix[x]^prefix[y]
        # Forward from the first & second occurrence: each can use only the arc up to the other.
        for a,b in ((1,1),(1,-1),(-1,1),(-1,-1)):
            X=x-(a<0)
            Y=y-(b<0)
            delta=prefix[X]^prefix[Y]
            lx=((y-x)*a)%n-1
            ly=((x-y)*b)%n-1
            for j in range(1,min(lx,n//2-2)+1):
                z=lookup.get(prefix[(X+a*j)%n]^delta)
                if z is None:continue
                k=((z-Y)*b)%n
                if not 0<k<=ly or j+k<4 or j+k>n//2-1:continue
                if a!=b and j+k>lx:continue
                if j==k and all(v[(x+a*h)%n]==-v[(y+b*h)%n] and v[(x+a*h)%n]*(-1)**h>0 for h in range(1,j+1)):continue
                out.append((i,a,b,j,k))
    return out

def second(v,s,it,seed,limit):
    lib2=run_path(str(folder/'control_search.py'))
    rng=lib2['Random'](seed)
    def score(v,s):
        f=flype_info(v)
        if f is None:return 100
        M=list(lib['moves'](v,s))
        return len(M)*2+len(f)
    pool=[(score(v,s),v,s,[])]
    best=pool[0][0]
    for i in range(it):
        _,a,b,log=pool[int(len(pool)*rng.random()**2)]
        r=lib2['mutation'](a,b,rng,limit)
        if r is None:continue
        v,s,z=r
        cost=score(v,s)
        if cost<=2:cost+=len(lib2['screen'](v,s)[0])
        if cost<best:
            print(i,len(s),cost,len(list(lib['moves'](v,s))),lib2['screen'](v,s)[0],flush=True)
            best=cost
            if not cost:
                return v,s,log+[z]
        pool.append((cost,v,s,log+[z]))
        pool.sort(key=lambda x:x[0]+rng.random()*3)
        if len(pool)>24:pool.pop()

def full_flypes(v):
    assert flype_info(v) is not None
    n=len(v)
    out=[]
    for i,a,b,j,k in flypes(v):
        x,y=v.index(i),v.index(-i)
        def pure(a,b,j):
            return all(v[(x+a*h)%n]==-v[(y+b*h)%n] and v[(x+a*h)%n]*(-1)**h>0 for h in range(1,j+1))
        if j==k and pure(a,b,j):continue
        if a==b and pure(-a,-b,(n-2-j-k)//2):continue
        out.append((i,a,b,j,k))
    return out

def successors(v,s):
    for i,a,b,j,k in full_flypes(v):
        n=len(v)
        T={(v.index(i)+a*h)%n for h in range(1,j+1)}|{(v.index(-i)+b*h)%n for h in range(1,k+1)}
        for sign in (-1,1):
            u=[]
            d=sign*i
            for h,x in enumerate(v):
                if abs(x)==i:continue
                u.append(-x if h in T else x)
                if abs(v[(h+1)%n])!=i and (h in T)!=((h+1)%n in T):
                    u.append(d)
                    d=-d
            assert len(v)==len(u)
            try:lib['faces'](u,s)
            except AssertionError:continue
            yield u
def orbit(v,s,limit=500):
    todo=[v];seen=set()
    while todo:
        v=todo.pop()
        if tuple(v) in seen:continue
        if len(seen)>limit:return 'huge'
        seen.add(tuple(v))
        M=list(lib['moves'](v,s))
        if M:return ('blocked',len(seen),[f for f,u in M])
        todo.extend(successors(v,s))
    return len(seen)
