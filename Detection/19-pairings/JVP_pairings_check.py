#!/usr/bin/env python3
"""Checks for Planar cut products and the two pairing ranks.
Python 3.10+, standard library. Use --details to print capacities.
The optional --quick run skips just the binary tensor calculation.
Coordinates of linear forms use bitmasks. Monomials are sorted tuples
of variable indices. Sets store the nonzero coefficients modulo two.
"""
from collections import defaultdict, Counter
from functools import lru_cache
from itertools import combinations
from math import prod
from sys import argv

def bits(x):
    while x:
        yield (x&-x).bit_length()-1
        x&=x-1

def rank(cols):
    p={}
    for col in cols:
        col=set(col)
        while col and max(col) in p:
            col^=p[max(col)]
        if col:p[max(col)]=col
    return len(p)

def basis(size,first):
    piv={}
    def reduce(x):
        z=0
        while x and x.bit_length() in piv:
            a,b=piv[x.bit_length()]
            x^=a;z^=b
        return x,z
    for col in first+[1<<k for k in range(size)]:
        x,y=reduce(col)
        if x:piv[x.bit_length()]=x,y^(1<<len(piv))
    assert len(piv)==size
    return lambda x:reduce(x)[1]

def coordinates(n,edges,M):
    if not n:  # The non-graphic instance is given as binary columns.
        v=edges
        n=1+max(v).bit_length()
    else:v=[((1<<a)^(1<<b))>>1 for a,b in edges]
    first=[v[e] for e in bits(M)]
    r,s=n-1,len(first)
    V=basis(r,first)
    assert [V(x) for x in first]==[1<<j for j in range(s)]
    F=[V(x) for i,x in enumerate(v) if not M>>i&1]
    rows=[sum(1<<i for i,col in enumerate(F) if col>>j&1) for j in range(r)]
    W=basis(len(F),rows)
    assert [W(x) for x in rows]==[1<<j for j in range(r)]
    Z=[W(1<<i)&~((1<<r)-(1<<s)) for i in range(len(F))]
    return s,Z,F

def tensor(Z,F):
    P={((),())}
    for z,v in zip(Z,F):
        Q=set()
        for x,y in P:
            for i in bits(z):
                Q^={(tuple(sorted(x+(i,))),y)}
            for j in bits(v):
                Q^={(x,tuple(sorted(y+(j,))))}
        P=Q
    return P

@lru_cache(None)
def support(x):
    return sum(1<<e for e in set(x))

def expand(s,H,order=0):
    M=(1<<s)-1
    @lru_cache(None)
    def key(x):
        return ((1 if order==1 else -1 if order==2 else 0)*(support(x)&M).bit_count(),x)
    spaces={}

    chi=Counter()
    coords={}
    rows=defaultdict(lambda:defaultdict(set))
    for x,y in H:
        a,c=support(x)&M,support(y)&M
        if a&c:continue
        z=M^(a|c)
        u=z
        while True:
            rows[u|a][y].add(x)
            if not u:break
            u=(u-1)&z
    for T in range(1<<s):
        cols=rows[T]
        piv={}
        for y in sorted(cols):
            col=cols[y].copy()
            while col and max(col,key=key) in piv:
                col^=piv[max(col,key=key)]
            if col:piv[max(col,key=key)]=col
        spaces[T]=piv
        for a in piv:
            coords[T,a]=len(coords)

            chi[len(a)]+=(-1)**T.bit_count()
    def decompose(T,v):
        v=set(v)
        result=set()
        while v:
            h=max(v,key=key)
            result.add(coords[T,h])
            v^=spaces[T][h]
        return result
    D=[set() for _ in coords]
    gr=[set() for _ in coords]
    for (T,a),j in coords.items():
        for e in bits(T):
            restriction=decompose(T^(1<<e),{x for x in spaces[T][a] if e not in x})
            D[j].update(restriction)
            if e not in a:
                assert coords[T^(1<<e),a] in restriction
                gr[j].add(coords[T^(1<<e),a])
    key.cache_clear()
    return spaces,coords,D,gr,chi,decompose

def apply(A,x):
    u=set()
    for i in x:u^=A[i]
    return u

def pairing_rank(D,B):
    def one_side(d,b):
        piv={}
        def reduce(col):
            while col and max(col) in piv:col^=piv[max(col)]
            if col:piv[max(col)]=col
        for c in d:reduce(c.copy())
        rd=len(piv)
        p={}
        for i,y in enumerate(b):
            v=apply(d,y)
            w=y.copy()
            while v and max(v) in p:
                r,s=p[max(v)]
                v^=r;w^=s
            if v:p[max(v)]=v,w
            else:reduce(w)
        return len(piv)-rd
    def transpose(A):
        R=[set() for _ in A]
        for i,c in enumerate(A):
            for j in c:R[j].add(i)
        return R
    return one_side(D,B),one_side(transpose(D),transpose(B))

def extended(k):
    E=[(0,1)]*(k+1)
    M=0
    for i in range(k):
        M|=3<<len(E)
        a=2+2*i
        E.extend([(0,a),(a,a+1),(a+1,1),(a,1)])
    return 2+2*k,E,M

def wheel(k):
    E=[(0,i) for i in range(1,k+1)]+[(j,j%k+1) for j in range(1,k+1)]
    M=((1<<(k-1))-1)<<k|1<<(2*k)
    E.extend([(k,k+1),(k+1,1),(k+1,1)])
    return k+2,E,M

def derivative(H,Z):
    L=set()
    lam=0
    for v in Z:lam^=v
    for x,y in H:
        for i in list(x)+list(bits(lam)):
            L^={(tuple(sorted(x+(i,))),y)}
    return L

def abstract_columns():
    A=[10456,8916,9306,8533,175,7952,1295,4115,616,14626,2148,13857,2720,2575]
    d=4079
    rows=[A[i]^(1<<i)^((1<<i)&d) for i in range(14)]
    R={}
    for x in rows:
        while x and x.bit_length() in R:x ^=R[x.bit_length()]
        if x:R[x.bit_length()]=x
    assert len(R)==7
    for x in rows:
        assert vecsum(rows[j] for j in bits(x))==x
    assert all(A[i]>>j&1 for j,row in enumerate(A) for i in bits(row))
    return [sum(((x>>i)&1)<<j for j,x in enumerate(R.values())) for i in range(14)]

def barcode(L,D,B):
    # Persistence reduction of Delta+delta, ordered by decreasing j.
    order=sorted(range(len(L)), key=lambda i: (-L[i][2],-L[i][1]))
    ids={k:i for i,k in enumerate(order)}
    piv={}
    singles=set(order)
    bars=[]
    for k in order:
        x={ids[i] for i in D[k]^B[k]}
        while x:
            m=max(x)
            if m not in piv:
                piv[m]=x
                last=order[m]
                singles.remove(last);singles.remove(k)
                _,p,j=L[k]
                length=L[last][2]-j
                assert length>=0
                if length: bars.append((p,j,length))
                break
            x ^= piv[m]
    assert len(singles)==1
    z=singles.pop();assert L[z][1]==0
    return L[z][2],bars

def homdims(labels,D):
    g=defaultdict(list)
    h=Counter((p,j) for _,p,j in labels)
    for a,(_,p,j) in enumerate(labels):
        g[p,j].append(D[a])
    for (p,j),cols in g.items():
        r=rank(cols)
        h[p,j]-=r
        h[p+1,j]-=r
    assert min(h.values(),default=0)>=0
    return +h

def limits(H,total,s,j0,nm):
    # Compute the simplicial bounds by row degrees and dual column degrees.
    best=None
    for flip in (0,1):
        for k in range(3):
            S,C,D,G,chi,dec=expand(s,H,k)
            labels=[(T,len(a)+s-T.bit_count()-nm,len(a)+j0) for T,a in C]
            if flip:
                labels=[(T,total-len(a)+T.bit_count()-nm,total-len(a)+j0) for T,a in C]
                def trans(U):
                    Y=[set() for _ in U]
                    for j,col in enumerate(U):
                        for i in col:Y[i].add(j)
                    return Y
                G,D=trans(G),trans(D)
            assert not any(apply(G,v) for v in G)
            d=homdims(labels,D)
            g=homdims(labels,G)
            assert not d-g
            if best is None:
                true=d
                best=g
                size=len(C)
            else:
                assert d==true
                best=best&g
            del S,C,D,G,dec
        H={(y,x) for x,y in H}
    return size,true,best

def solve(rows,col):
    # Solve a full rank linear system with right hand side col.
    piv={}
    for i,x in enumerate(rows):
        t=1<<i
        while x and x.bit_length() in piv:
            y,z=piv[x.bit_length()]
            x^=y;t^=z
        assert x
        piv[x.bit_length()]=x,t
    y=0
    while col:
        a,b=piv[col.bit_length()]
        col^=a;y^=b
    return y

def vecsum(seq):
    r=0
    for v in seq:r^=v
    return r

def grades(V,M):
    r=max(V).bit_length()
    n=len(V)
    gram=[vecsum(x for x in V if x>>i&1) for i in range(r)]
    a=solve(gram,vecsum(V))
    d=sum(1<<i for i,v in enumerate(V) if (a&v).bit_count()%2==0)
    assert not vecsum(V[i] for i in bits(d))
    nm=(d^M).bit_count()
    j4=3*(n-2*nm)-n+2*M.bit_count()-2*r
    assert j4%4==0
    return nm,j4//4,j4//4+(d&~M).bit_count()

def bar_bounds(L,W):
    # Ignoring the incidence boundary, combine the two flag bounds.
    q=sum(min(a,W[p+1,j+1]) for (p,j),a in L.items())
    t=sum(min(a,W[p,j]) for (p,j),a in L.items())
    return q,t

def packing(L,W,c,s,V,t0):
    """Finite optimization of endpoint and step capacities with signed Euler data."""
    arcs=[]
    for p,i in sorted(L):
        for v in range(i+1,i+s+2):
            if not W[p+1,v]:
                break
            if L[p+1,v]:
                arcs.append((p,i,v))
    best=-1
    def search(k,n):
        nonlocal best
        if k==len(arcs):
            if not any(residual.values()):
                best=max(best,n)
            return
        p,i,j=arcs[k]
        cells=[(p+1,t) for t in range(i+1,j+1)]
        limit=min(l[p,i],l[p+1,j],*(w[x] for x in cells))
        sign=(-1)**(p%2)
        for k0 in range(limit+1):
            residual[i]-=k0*sign
            residual[j]+=k0*sign
            l[p,i]-=k0
            l[p+1,j]-=k0
            for x in cells:w[x]-=k0
            search(k+1,n+k0)
            for x in cells:w[x]+=k0
            l[p,i]+=k0
            l[p+1,j]+=k0
            residual[i]+=k0*sign
            residual[j]-=k0*sign
    for p,f in L:
        if p or not -t0<=f-c<=s-t0:continue
        l,w,residual=L.copy(),W.copy(),V.copy()
        l[0,f]-=1
        residual[f]-=1
        for j in range(min(f,c)+1,max(f,c)+1):
            w[int(f<c),j]-=1
        if not any(t<0 for t in w.values()):search(0,0)
    return best



def affine_counts(V,M,s,C,B):
    """At every contracted minor compare the affine cut count with H_delta."""
    r=max(V).bit_length()
    cells=Counter((t,len(x)) for t,x in C)
    cols=defaultdict(list)
    for (t,x),k in C.items():
        cols[t,len(x)].append(B[k])
    for (t,i),ls in cols.items():
        d=rank(ls)
        cells[t,i]-=d
        cells[t,i+1]-=d
    pos=[v for j,v in enumerate(V) if not (M>>j)&1]
    neg=[V[i] for i in bits(M)]
    expect=Counter()
    for T in range(1<<s):
        span={0}
        for k in bits(T):span|={x^neg[k] for x in span}
        for a in range(1<<r):
            if any((a&neg[j]).bit_count()%2 for j in bits(T)):continue
            subset=[v for v in pos if not (a&v).bit_count()%2]
            if vecsum(subset) in span:expect[T,len(subset)]+=1
    assert cells==expect

def determinant_checks():
    # Signed coefficients in weights 0 and 1 of the example.
    V=abstract_columns()
    out=Counter()
    for S in combinations(range(14),7):
        if rank([set(bits(V[i])) for i in S])==7:
            mask=sum(1<<j for j in S)
            out[mask&3]+=(-1)**((3410&mask&~3).bit_count())
    assert [out[i] for i in range(4)]==[1,0,-6,8]
    assert out[1]*out[2]-out[0]*out[3]==-8
    # Fano and dual Fano Rayleigh differences at signed odd weights.
    for dual,w,expected in [(False,[-1,3,3,3,3],-288),(True,[-3,1,1,1,1],-32)]:
        co=[0]*4
        for a,b,c in combinations(range(1,8),3):
            if a^b^c==0:continue
            S={a,b,c}
            if dual:S=set(range(1,8))-S
            co[(1 in S)+2*(2 in S)]+=prod(w[e-3] for e in S if e>2)
        assert co[1]*co[2]-co[0]*co[3]==expected
    print("Signed determinant checks passed.")


def example(label,n,E,M,expect):
    s,Z,F=coordinates(n,E,M)
    V=[((1<<a)^(1<<b))>>1 for a,b in E] if n else E
    nm,j0,c=grades(V,M)
    m=len(F)
    H=tensor(Z,F)
    J=derivative(H,Z)
    assert J=={(y,x) for x,y in derivative({(v,u) for u,v in H},F)}
    assert not derivative(J,Z)
    S,C,D,G,chi,dec=expand(s,H)
    L=[(T,len(a)+s-T.bit_count()-nm,len(a)+j0) for T,a in C]
    B=[set() for _ in C]
    zsum=vecsum(Z)
    for (T,a),j in C.items():
        col=set()
        for x in S[T][a]:
            for k in list(x)+list(bits(zsum&~(((1<<s)-1)^T))):
                col^={tuple(sorted(x+(k,)))}
        B[j]=dec(T,col)
    assert not any(apply(D,x) for x in D)
    assert not any(apply(B,x) for x in B)
    assert all(apply(B,x)==apply(D,y) for x,y in zip(D,B))
    affine_counts(V,M,s,C,B)
    pq=pairing_rank(D,B)
    h=len(C)-2*rank(D)
    f,bars=barcode(L,D,B)
    assert h==1+2*len(bars)
    assert pq==(len(bars)+(f>c),len(bars)+(f<c))
    assert (len(C),h,pq)==expect
    polynomial=Counter()
    for _,p,j in L:polynomial[j]+=(-1)**(p%2)
    unit=polynomial==Counter({0:1})
    assert unit==("wheel" not in label)
    if label=='binary':
        assert (f,c,j0,nm,s)==(0,2,-4,7,6)
        assert all(a==1 for p,i,a in bars)
        degrees=homdims(L,D)
        assert [sum(v for (_,j),v in degrees.items() if j==j0+i)
                for i in range(9)]==[0,2,2,2,5,2,2,2,0]
        assert rank(B)==692
        assert sorted((p,i) for p,i,a in bars)==[(-3,-3),(-2,-3),(-1,-1),(0,-1),
                                                   (0,0),(1,0),(2,2),(3,2)]
    lc,l,lp=limits(H,m,s,j0,nm)
    wc,w,wp=limits(J,m+1,s,j0,nm)
    assert lc==len(C) and wc==rank(B)
    assert sum(w.values())==wc-2*rank([apply(D,x) for x in B])
    des=Counter()
    for p,i,a in bars:
        assert 1<=a<=s+1
        for j in range(i+1,i+a+1):des[p+1,j]+=1
    for j in range(min(f,c)+1,max(f,c)+1):des[int(f<c),j]+=1
    assert des==w
    if label=='binary':assert sum(w.values())==10
    Cw=Counter({c:1})
    for (p,j),a in w.items():
        Cw[j]+=(-1)**(p%2)*a
        Cw[j-1]-=(-1)**(p%2)*a
    assert Cw==polynomial
    q,t=bar_bounds(lp,wp)
    score=packing(lp,wp,c,s,polynomial,c-j0+s-nm)
    assert len(bars)<=score<=min(q,t)
    table={'triangle-A':(1,1,0),'triangle-B':(1,1,0),'unknot1':(1,0,0),
           'unknot2':(3,2,1),'wheel4':(7,3,3),'wheel5':(9,6,4),'binary':(38,16,12)}
    assert (sum(lp.values()),sum(wp.values()),score)==table[label]
    print("Maximum admissible bars",score)
    assert q>=pq[1] and t>=pq[0]
    print(label,'dim L,h,dim I,w,P,Q,c,f',lc,h,wc,sum(w.values()),*pq,c,f,
          'L and I bounds',sum(lp.values()),sum(wp.values()),'P,Q bounds',t,q,
          'bars',bars,flush=True)
    if '--details' in argv:
        print('capacities',sorted(lp.items()),sorted(wp.items()))

def block_test():
    """Local pivot data that propagate under connected sums."""
    s,Z,F=coordinates(*extended(2))
    assert Z==[32,64,101,2,3,8,12] and F==[16,16,16,19,17,28,20]
    H=tensor(Z,F)
    J=derivative(H,Z)
    improved=[]
    for i in range(8):
        part={(x,y) for x,y in H if len(x)==i}
        if i==5:
            def swap(x):return tuple(sorted(1-k if k<2 else k for k in x))
            # Permute BOTH paired axes. This only changes the order after reindexing.
            part={(swap(x),swap(y)) for x,y in part}
        _,C,_,g,_,_=expand(s,part)
        improved.append(len(C)-2*rank(g))
    assert improved==[0,0,0,0,1,0,0,0]
    for side in (0,1):
        for k in range(3):
            S,C,_,G,_,_=expand(s,H,k)
            _,B,_,GB,_,_=expand(s,J,k)
            def labels(T,x,vertical):
                if side:
                    i=7+int(vertical)-len(x)
                    return T,i-6+T.bit_count(),i-4
                return T,len(x)-2-T.bit_count(),len(x)-4
            def oriented(Y):
                if not side:return Y
                out=[set() for _ in Y]
                for a,col in enumerate(Y):
                    for q in col:out[q].add(a)
                return out
            def dims(A,Y,vertical=False):
                return homdims([labels(t,x,vertical) for t,x in A],oriented(Y))
            expect=Counter({(0,0):1,(0,1):1,(1,1):1})
            assert not expect-dims(C,G)
            if not side:
                a=(0,2,5,6,6)
                assert {t for t,x in C if x==a}=={5}=={t for t,x in B if x==a}
                assert labels(5,a,True)[1:]==(1,1)
            elif k==1:
                a=(1,3,4)
                assert {t for t,x in C if x==a}=={10}=={t for t,x in B if x==a}
                assert labels(10,a,True)[1:]==(1,1)
            else:
                a=(0,0,4)
                assert {t for t,x in B if x==a}=={1}
                assert labels(1,a,True)[1:]==(0,1)
                b=(4,4)
                where=[t for t,x in C if x==b]
                w={t:j for j,t in enumerate(where)}
                assert homdims([labels(t,b,False) for t in where],
                    oriented([{w[t^(1<<e)] for e in bits(t)} for t in where]))==Counter({(1,1):1})
                # This row is never a pivot of the vertical kernel.
                for t in where:
                    piv={}
                    def key(x):
                        return (-(support(x)&15).bit_count() if k==2 else 0,x)
                    for x in sorted(S[t],key=key):
                        v=set()
                        for e in S[t][x]:
                            for i in list(e)+list(bits(vecsum(F)&~(15^t))):
                                v^={tuple(sorted(e+(i,)))}
                        while v and max(v) in piv:v^=piv[max(v)]
                        if x==b:assert v
                        if v:piv[max(v)]=v
        H={(y,x) for x,y in H}
        J={(y,x) for x,y in J}
    print("Block tests passed. Modified leading counts:",improved)


if __name__=='__main__':
    if not __debug__:raise SystemExit('Enable assertions')
    block_test()
    determinant_checks()
    tri=[(0,1),(0,1),(0,2),(1,2)]
    example('triangle-A',3,tri,1,(5,1,(0,1)))
    example('triangle-B',3,tri,4,(5,1,(1,0)))
    for k,dim in [(1,13),(2,105)]:
        example('unknot'+str(k),*extended(k),(dim,1,(0,0)))
    for k,dim in [(4,183),(5,495)]:
        example('wheel'+str(k),*wheel(k),(dim,2*k-3,(k-2,k-2)))
    if '--quick' not in argv:example('binary',0,abstract_columns(),3410,(1477,17,(8,9)))
    print('All checks passed.')
