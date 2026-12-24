"""Finite arithmetic from the Trial 19 notes and independent checks.

This is a standalone copy of the calculations with output tests made explicit.
Use python3 -IB jones-trial-19/check.py without optimization.
"""
from collections import Counter
from fractions import Fraction
from itertools import permutations
from math import gcd

def transfer():
    # Powering in all three closing braids, and centralizer orbits.
    S = list(permutations(range(5)))
    G = [g for g in S if sum(a>b for i,a in enumerate(g) for b in g[i+1:]) % 2 == 0]
    e = G[0]
    def mul(a,b): return tuple(a[j] for j in b)
    def conj(a,b): return mul(mul(a,b), tuple(a.index(j) for j in range(5)))
    def power(a,n):
        x=e
        for _ in range(n): x=mul(x,a)
        return x
    order={g:next(n for n in (1,2,3,5) if power(g,n)==e) for g in G}
    assert Counter(order.values())=={1:1,2:15,3:20,5:24}
    for p in (2,3,5):
        layer={a for a in G if order[a]==p}
        assert {power(a,30//p) for a in layer}==layer
        assert {power(a,30//p) for a in G if a not in layer}=={e}
        l=next(iter(layer))
        assert {conj(a,l) for a in S}==layer
        group={a for a in G if mul(a,l)==mul(l,a)}
        assert len(group)==(4 if p==2 else p)
        if p==2:
            u,v=group-{e,l}
            assert mul(u,v)==l and {conj(a,u) for a in S if conj(a,l)==l}=={u,v}
        for h in ([2,4] if p==2 else [p]):
            c=Fraction(len(layer),h)
            for lead in [c,c+1]+([Fraction(3,4),Fraction(3,4)+c] if p==2 else []):
                assert lead.denominator%p==0
    print('A5 closing maps, centralizers and leading coefficients passed.')

def example_counts():
    v=[1,0,0,0,0]
    def step(v): return [26*x+5*(v[i-1]+v[(i+1)%5]) for i,x in enumerate(v)]
    a=[]
    for n in range(1,31):
        v=step(step(v))
        a.append(1+24*v[2])
        assert a[-1] % 120 == 1
    assert a[0]==601 and gcd(479,521)==1
    print('First four exact counts in the convex obstruction', a[:4])


def polynomial():
    from itertools import permutations
    from collections import Counter
    G=[p for p in permutations(range(5)) if sum(a>b for i,a in enumerate(p) for b in p[i+1:])%2==0]
    mul=[[G.index(tuple(a[j] for j in b)) for b in G] for a in G]
    def power(x,n):
     y=0
     for _ in range(n): y=mul[y][x]
     return y
    t=set()
    for x in range(60):
     d=next(i for i in range(1,6) if power(x,i)==0)
     sol=[y for y in range(60) if mul[mul[x][y]][x]==mul[mul[y][x]][y]]
     assert all(power(mul[x][y],3)==0 for y in sol if y!=x)
     t.add((d,len(sol)))
    assert t == {(3,7),(1,1),(2,5),(5,6)}
    coefficients = []
    shifts = []
    orders = []
    M=[(1,0,3,2,5,4),(1,0,5,4,3,2),(3,2,1,0,5,4),(5,2,1,4,3,0),(5,4,3,2,1,0)]
    def plus(*terms):
     z=Counter()
     for d,m,r in terms:
        for a,v in d.items():z[a+r]+=v*m
     return {a:v for a,v in z.items() if v}
    def delta(p):return plus((p,-1,1),(p,-1,-1))
    def E(X,i):
     Y=[{} for _ in X]
     for p,v in zip(M,X):
        q=list(p)
        if p[i]==i+1:v=delta(v)
        else:q[p[i]]=p[i+1];q[p[i+1]]=p[i];q[i]=i+1;q[i+1]=i
        j=M.index(tuple(q))
        Y[j]=plus((Y[j],1,0),(v,1,0))
     return Y
    def braid(X,W):
     for a in W:
        X=[plus((p,1,0),(q,1,1 if a>0 else -1)) for p,q in zip(X,E(X,abs(a)-1))]
     return X
    for w,k in [([2,5,-1,-4,-1,-3,-3,2],3),([-2,-2,3,-4,3,2,2],1)]:
     X=braid([{0:1},{},{},{},{}],w)
     X=[plus((delta(delta(p)),1,0),(delta(q),-1,0)) for p,q in zip(X,E(X,k-1))]
     p,q,r,s,v=braid(X,[-a for a in w[::-1]])
     ans=plus((p,1,0),(delta(q),1,0),(delta(r),1,0),(delta(delta(s)),1,0),(delta(v),1,0))
     coefficients.append(ans)
    inv=[row.index(0) for row in mul]
    def cross(x,y):return mul[mul[x][inv[y]]][x]
    def go(v,w):
     v=list(v)
     for a in w:
        i=abs(a)-1;x,y=v[i:i+2]
        v[i:i+2]=[cross(x,y),x] if a>0 else [y,cross(y,x)]
     return v
    for w,k in [([2,5,-1,-4,-1,-3,-3,2],3),([-2,-2,3,-4,3,2,2],1)]:
     H=Counter()
     for x in range(60):
        for y in range(60):
            v=go([0,0,x,x,y,y],w)
            h=mul[v[k-1]][inv[v[k]]]
            if not h or power(h,5):continue
            for u in range(5):
                t=v[:]
                t[k-1:k+1]=[mul[power(h,u)][v[i]] for i in (k-1,k)]
                a,b,c,d,e,f=go(t,[-a for a in w[::-1]])
                if a==f and b==c and d==e:H[u]+=1
     shifts.append(H)

    for w,k in [([2,5,-1,-4,-1,-3,-3,2],3),([-2,-2,3,-4,3,2,2],1)]:
     o=list(range(6))
     for x in w:i=abs(x)-1;o[i],o[i+1]=o[i+1],o[i]
     orders.append(o)


    assert orders == [[0,1,2,5,3,4],[0,1,4,3,2,5]]
    assert shifts == [{3:24}, {2:24}]
    u, v = coefficients
    r = {-k:j for k,j in u.items()}
    s = {-k:j for k,j in v.items()}
    assert not plus((u,1,0),(r,1,0),(v,1,0),(s,1,0))
    assert [[entry.get(e,0) for entry in (u,r,v)] for e in (14,-14,12)] == [[1,0,-1],[0,1,0],[-1,-1,2]]
    print('Four full Laurent polynomials, independent columns, endpoints, and shift counts passed.')


def tensor():
    from fractions import Fraction as F
    from itertools import product
    from collections import defaultdict
    words=[([2,5,-1,-4,-1,-3,-3,2],3),([-2,-2,3,-4,3,2,2],1)]
    I=[(0,1),(2,3),(4,5)]
    J=[(0,5),(1,2),(3,4)]
    def flip(W,s):return [s*a for a in W]
    def act(v,i):
     out=defaultdict(F)
     a=abs(i)-1
     for b,n in v.items():
        x,y=b[a:a+2]
        if x==y:out[b]+=n
        else:
            out[b[:a]+(y,x)+b[a+2:]]+=n*u**(1 if i>0 else -1)
            if (i>0 and x==1) or (i<0 and x==0):
               out[b]+=n*(1-u**(2 if i>0 else -2))
     return out
    def braid(v,W):
     for i in W:v=act(v,i)
     return v
    def cup(M):
     out={}
     for bits in product((0,1),repeat=len(M)):
        b=[0]*(2*len(M))
        for (i,j),z in zip(M,bits):b[i],b[j]=z,1-z
        out[tuple(b)]=(-u)**sum(bits)
     return out
    def cap(M,v):return sum(x*v.get(b,0) for b,x in cup(M).items())*(-1/u)**len(M)
    def project(v,i):
     # delta^2 times (1-E/delta)
     w=act(v,i)
     return {b:(d*d+d/u)*v.get(b,0)-d/u*w.get(b,0) for b in set(v)|set(w)}
    def coeff(W,i):
     return cap(J,braid(project(braid(cup(I),W),i),flip(W[::-1],-1)))/d
    for r in range(1,46):
     u=F(r);d=-u-1/u
     assert cap(J,cup(I))==d
     vals=[coeff(flip(W,s),k) for W,k in words for s in (1,-1)]
     assert not sum(vals)
     assert vals[0]+vals[1]==4+sum(a*(u**(2*i)+u**(-2*i)) for i,a in enumerate([-4,2,0,-2,3,-2,1],1))
     if r==2:
        assert all(vals)
    print("All 45 inputs verified")


def double():
    from itertools import permutations,product
    from collections import Counter
    G=[p for p in permutations(range(5)) if sum(x>y for i,x in enumerate(p) for y in p[i+1:])%2==0]
    def prod(a,b):return tuple(a[x] for x in b)
    m=[[G.index(prod(a,b)) for b in G] for a in G]
    inv=[l.index(0) for l in m]
    def power(x,k):
     a=0
     for _ in range(k):a=m[x][a]
     return a
    def order(x):return next(d for d in (1,2,3,5) if power(x,d)==0)
    R=[[m[m[x][inv[y]]][x] for y in range(60)] for x in range(60)]
    def braid(v,w):
     v=list(v)
     for i in w:
        a=abs(i)-1
        x,y=v[a:a+2]
        if i>0:v[a],v[a+1]=R[x][y],x
        else:v[a],v[a+1]=y,R[y][x]
     return v
    def change(w,s):return [s*i for i in w]
    for s in (1,-1):
     W=change([2,1,3,2]*3+[-1]*6,s)
     table={}
     for h in range(60):
        d=order(h)
        outputs=Counter()
        for a,b in product(range(60),repeat=2):
            x,y,c,e=braid([h,0,a,b],W)
            if (a,b)==(c,e):
                assert m[x][inv[y]]==h
                j=next(t for t in range(d) if power(h,t)==y)
                outputs[j]+=1
        assert table.setdefault(d,outputs)==outputs
     assert table == {1:{0:1},2:{0:25},3:{0:49},5:{0:1,(4*s)%5:10,(3*s)%5:25}}
     for W,k in (([2,5,-1,-4,-1,-3,-3,2],2),([-2,-2,3,-4,3,2,2],0)):
        W=change(W,s)
        match=Counter()
        for a,b in product(range(60),repeat=2):
            v=braid([0,0,a,a,b,b],W)
            h=m[v[k]][inv[v[k+1]]]
            d=order(h)
            for i in range(d):
                t=v[:]
                for j in (k,k+1):t[j]=m[power(h,i)][t[j]]
                x,y,z,r,l,f=braid(t,change(W[::-1],-1))
                if x==f and y==z and r==l:match[d,i]+=1
        assert match == {(5,((3 if k==2 else 2)*s)%5):24,(1,0):1}

    print('Direct doubled trefoil enumeration and both signs of both exterior tests passed.')


def torus():
    from collections import Counter
    from math import gcd
    plus={3:[13,17,25,41,43],5:[33],7:[11,25,33],9:[13],11:[19,23]}
    minus={3:[19,23,31,67],5:[7,27],7:[13,17,31],9:[23],11:[15],15:[17]}
    def check(rows):
        P=Counter()
        counts=[]
        for p,Q in rows.items():
            for q in Q:
                assert gcd(p,q)==1 and p*q%2
                e=(p-1)*(q-1)//2
                for i,c in [(0,1),(p+1,-1),(q+1,-1),(p+q,1)]:
                    P[e+i]+=c
                if (p%3==q%5==0 or p%5==q%3==0):counts.append((p,q))
        return {k:v for k,v in P.items() if v}, counts
    A,X=check(plus)
    B,Y=check(minus)
    assert A==B
    assert X==[(3,25),(5,33)] and Y==[(5,27)]
    print('Torus-knot relation and difference of counts 120 passed.')



def invertibility():
    from itertools import permutations
    from collections import Counter
    G = [p for p in permutations(range(5))
         if sum(a>b for i,a in enumerate(p) for b in p[i+1:])%2==0]
    def fixed(p): return sum(i==j for i,j in enumerate(p))
    C = [p for p in G if fixed(p)==0]
    Z = Counter(tuple(x[j] for j in y) for x in C for y in C)
    assert Counter((fixed(p),Z[p]) for p in G)=={
        (5,24):1, (1,8):15, (2,12):20, (0,8):24}
    print("invertibility passed.")


def torus_probe():
    from itertools import permutations, product
    G = [p for p in permutations(range(5))
         if sum(a>b for i,a in enumerate(p) for b in p[i+1:])%2==0]
    m = [[G.index(tuple(a[j] for j in b)) for b in G] for a in G]
    inv = [row.index(0) for row in m]
    R = [[m[m[x][inv[y]]][x] for y in range(60)] for x in range(60)]
    def order(h):
        x = 0
        for i in range(1,6):
            x = m[x][h]
            if x==0: return i
    for h in range(60):
        count = 0
        for a,b in product(range(60),repeat=2):
            v = [h,0,a,b]
            for i in [2,1,3,2]*15+[-1]*30:
                j = abs(i)-1
                x,y = v[j],v[j+1]
                v[j:j+2] = [R[x][y],x] if i>0 else [y,R[y][x]]
            if v[2:]==[a,b]:
                assert v[:2]==[h,0]
                count += 1
        assert count=={1:1,2:169,3:169,5:121}[order(h)]
    print("torus_probe passed.")

if __name__=="__main__":
    if not __debug__: raise RuntimeError("Please enable assertions.")
    transfer()
    example_counts()
    polynomial()
    tensor()
    double()
    torus()
    invertibility()
    torus_probe()
