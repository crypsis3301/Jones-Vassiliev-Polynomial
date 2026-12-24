"""Adversarial search on actual unknot diagrams, run with Python 3.10+."""
from pathlib import Path
import runpy
from itertools import combinations
from collections import defaultdict,Counter
from random import Random
base=Path(__file__).resolve().parent.parent
c9=runpy.run_path(str(base.parent/'Detection_4/check_no_hits.py'))
globals().update({k:c9[k] for k in ('moves','faces','interlace','capped_braid','regen','shrink')})
def examples():
    yield capped_braid([-2,1,-3,-3,-2,-3,-3,-3,-2,-2,-2,3,3,2,2,1,3,-2])
    yield capped_braid([2,3,-1,2,-3,1,1,2,2,3,3,-1,2,1,-2,-2,-2])
    yield ([2,-6,-5,8,7,-10,11,-12,-14,-16,17,19,20,-22,23,26,27,28,
           -32,34,3,-33,6,-4,9,-7,10,-13,16,-17,21,24,-25,-27,-29,
           1,33,-2,13,14,15,-18,-19,-21,-28,-30,31,32,-34,-31,30,29,
           -26,25,-24,-23,22,-20,18,-15,12,-11,-8,-9,4,5,-1,-3],
          [1,1,1,1,1,-1,-1,1,1,-1,-1,-1,1,1,-1,1,1,-1,1,-1,1,-1,
           -1,-1,-1,1,-1,-1,1,1,1,-1,-1,-1])
    yield c9['v'],c9['s']
    yield next(u for f,u in moves(c9['v'],c9['s']) if f==[54,26,25]),c9['s']

def forms(v,s):
    # Faces grouped by direction times parity of edge index
    N=len(v)
    edge=[[] for _ in s]
    n=0
    for row in faces(v,s):
        i,j=row[0]
        if ((j-i)%N==1 and i%2 or (j-i)%N!=1 and not j%2):continue
        for (i,j),(a,b) in zip(row,row[1:]+row[:1]):
            o=((j-i)%N==1)==((b-a)%N==1)
            k=abs(v[j])-1
            edge[k].append((n,s[k] if o else -s[k]))
        n+=1
    lap=[[0]*n for _ in range(n)]
    for (a,t),(b,tt) in edge:
        assert t==tt
        lap[a][a]+=t; lap[b][b]+=t; lap[a][b]-=t; lap[b][a]-=t
    p=1000003
    A=[r[:-1]+[int(i==j) for j in range(n-1)] for i,r in enumerate(lap[:-1])]
    for i in range(n-1):
        k=next(j for j in range(i,n-1) if A[j][i])
        A[k],A[i]=A[i],A[k]
        x=pow(A[i][i],-1,p)
        A[i]=[x*y%p for y in A[i]]
        for j,r in enumerate(A):
            if j!=i and r[i]:
                A[j]=[(x-r[i]*y)%p for x,y in zip(r,A[i])]
    G=[r[n-1:]+[0] for r in A]+[[0]*n]
    z=[(a,b,t) for (a,t),(b,_) in edge]
    def val(i,j):
        a,b,t=z[i]; c,d,_=z[j]
        return (G[a][c]-G[b][c]-G[a][d]+G[b][d])*t
    diag=[1-2*val(i,i) for i in range(len(s))]
    def unit(i,j=None):
        d=diag[i] if j is None else diag[i]*diag[j]-4*val(i,j)*val(j,i)
        return d%p in (1,p-1)
    return unit

def screen(v,s,verbose=False):
    n=len(s)
    A=interlace([abs(x)-1 for x in v])
    cut=[x*sum(y for j,y in enumerate(s) if a>>j&1) for x,a in zip(s,A)]
    unit=forms(v,s)
    singles=[i for i in range(n) if not cut[i] and unit(i)]
    pairs={}
    for h in range(2*n):
        L=set()
        for k,x in enumerate((v+v)[h:h+n]):
            i=abs(x)-1
            if i in L:break
            L.add(i)
            j=abs(v[h])-1
            if s[i]*s[j]<0:
                pairs.setdefault(tuple(sorted((j,i))),[]).append((h,k+1))
    zero=[(i,j) for i,j in pairs if not cut[i]+cut[j]+2*(A[i]>>j&1)]
    cp={(i,j):pairs[i,j] for i,j in zero if unit(i,j)}
    if verbose: print('n,r',n,n-sum(1 for i,j in zip(v,v[1:]+v[:1]) if abs(i)<abs(j) and (abs(j),abs(i)) in set(zip(map(abs,v),map(abs,v[1:]+v[:1])))),len(singles), len(pairs),len(zero),len(cp),'singles',singles,'pairs',cp,flush=True)
    return singles,cp

if __name__=='__main__':
    for v,s in examples():
        screen(v,s,True)

def alter(v,s,i,m,rng,max_delta):
    u=v[i:]+v[:i]
    a=1 if u[0]>0 else -1
    den=set(map(abs,u[:m]))
    ix=[0]+[z for z in range(1,len(s)+1) if z not in den]
    ren={z:j for j,z in enumerate(ix)}
    j=[(1 if x>0 else -1)*ren[abs(x)] for x in u if abs(x) not in den]
    S=[s[x-1] for x in ix[1:]]
    n=len(j)
    mate={z:i for i,z in enumerate(j,1)}
    F={};adj=defaultdict(list)
    for edge in range(n+1):
        for d in (1,-1):
            if (edge,d) in F:continue
            f=len(adj)
            e=edge
            while (e,d) not in F:
                F[e,d]=f
                adj[f].append((e,d))
                i=e+(d>0)
                if i in (0,n+1):
                    d=-d
                    continue
                z=j[i-1]
                d*=-S[abs(z)-1]*(1 if z>0 else -1)
                e=mate[-z]-(d<0)
    src=F[n,1];dst=F[0,1]
    path=[]
    def walk(f,used):
        if f==dst:
            if not path:return
            bridge=[a*(len(S)+k+1) for k in range(len(path))]
            new=j[:]
            for e,x in sorted(zip([e for e,d in path],bridge),reverse=True):new.insert(e,-x)
            ns=S+[-d*a for e,d in path]
            if not any(len(f)<3 for f,r in moves(new+bridge,ns)):yield new+bridge,ns,path[:]
            return
        if len(path)>=max_delta+m:return
        rng.shuffle(adj[f])
        for e,d in adj[f]:
            g=F[e,-d]
            if g not in used:
                path.append((e,d))
                yield from walk(g,used|{g})
                path.pop()
    yield from walk(src,{src})

def mutation(v,s,rng,limit):
    if rng.random()<.18:
        tri=[(f,u) for f,u in moves(v,s) if len(f)==3]
        if tri:
            f,u=rng.choice(tri)
            if not any(len(f)<3 for f,z in moves(u,s)):
                return u,s,f
    for _ in range(15):
        i=rng.randrange(len(v))
        j=1
        while v[i]*v[(i+j)%len(v)]>0:j+=1
        m=rng.randint(1,j)
        d=min(rng.randint(1,5),limit-len(s))
        for w,t,p in alter(v,s,i,m,rng,d):
            if len(t)==len(s) and [abs(x) for x in w[-m:]]==[abs(x) for x in (v+v)[i:i+m]]: continue
            return w,t,(i,m,p)

def choose(v,s,verbose=False):
    singles,cp=screen(v,s,verbose)
    n=len(s)
    A=interlace([abs(x)-1 for x in v])
    C=len({(min(A[i],A[j]),max(A[i],A[j])) for i,j in cp})
    return (len(singles)*4+len(cp)+2*C,n)

def search(idx,number,seed,limit):
    rng=Random(seed)
    v,s=list(examples())[idx]
    pool=[(choose(v,s),v,s,[])]
    best=pool[0][0]
    for _ in range(number):
        old,a,b,log=pool[int(len(pool)*rng.random()**1.6)]
        r=mutation(a,b,rng,limit)
        if r is None:continue
        v,s,z=r
        score=choose(v,s)
        rec=(score,v,s,log+[z])
        if score<best or score[0]==0:
            best=min(score,best)
            print(_,rec,flush=True)
            if not score[0]:break
        key=(score,tuple(sorted(sorted(map(abs,f)) for f,u in moves(v,s))))
        if any(u==v for _,u,ss,lg in pool):continue
        pool.append(rec)
        pool.sort(key=lambda x:x[0][0]+x[0][1]*.06+rng.random()*1.6)
        if len(pool)>30:pool.pop()
