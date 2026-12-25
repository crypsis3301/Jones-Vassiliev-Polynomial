"""Independent interval certificate for the all-knot bound. Standard library only."""
from fractions import Fraction as F
from itertools import combinations, product, permutations
from math import comb, isqrt
from functools import lru_cache

x = F(100, 919)
w, z, c, H, X, P = map(F, ('.28207', '.59849', '.93356', '.00073', '.001162', '.00158'))
R = x*x/(1-2*x)
E = x*x*(1-x)/(1-x-2*x*x)
O = R-E
p = 2*x+2*R+H
D, G = 2*x+2*O, 2*x+O
scale = 10**40

def tensor():
    pi = [1-p/w, p/(2*w), p/(2*w)]
    assert all(v>0 for v in pi)
    def ok(i,j,k):
        return 0 in (i,j,k) or i==j==k
    def average(test):
        return sum(pi[j]*pi[k] for j,k in product(range(3),repeat=2) if test(j,k))
    a = [average(lambda j,k:ok(i,j,k)) for i in range(3)]
    assert sum(b*t for b,t in zip(a,pi)) <= z*c**3
    assert sum(b*b*t for b,t in zip(a,pi)) <= (z*c*c)**2
    # Conjugate both symmetric matrices by the same diagonal, giving rational entries.
    A = [[pi[j]*sum(pi[k] for k in range(3) if ok(i,j,k))
          for j in range(3)] for i in range(3)]
    B = [[pi[j]*average(lambda u,v:ok(i,u,v) and ok(j,u,v))
          for j in range(3)] for i in range(3)]
    def check(M,lim):
        # Sylvester test, all leading principal minors of lim*I-M.
        for n in (1,2,3):
            det = 0
            for t in permutations(range(n)):
                term = (-1)**sum(t[i]>t[j] for i,j in combinations(range(n),2))
                for i,j in enumerate(t):
                    term *= (lim if i==j else 0)-M[i][j]
                det += term
            assert det>0
    def trace(*matrices):
        tot=0
        for path in product(range(3),repeat=len(matrices)):
            t=1
            for m,i,j in zip(matrices,path,path[1:]+path[:1]):
                t*=m[i][j]
            tot+=t
        return tot
    check(A,z*c)
    check([[-b for b in row] for row in A],z*c)
    check(B,z*z)
    assert trace(A,A,A)<(z*c)**3
    assert trace(A,A,A,A)<(z*c)**4
    assert trace(A,A,B)<z**4*c**2

def step(a,stem,L):
    if stem:
        return frozenset({0,1,2}|{d+2 for d in a if 2<=d<=L-2})
    return frozenset(d-1 for d in a if d)

def grammar(L,power):
    def arc(a):return step(a,False,L)
    def leaf(a):return step(a,True,L)
    root=frozenset({0,1})
    inputs={leaf(root)}
    while True:
        new=inputs|{arc(i) for i in inputs}|{leaf(i) for i in inputs}
        if new==inputs:break
        inputs=new
    inputs={arc(i) for i in inputs}
    # Construct positive productions only when child endpoints are reachable.
    names={None:0}
    rule=set()
    while True:
        previous=len(names)
        def child(white,i,param):
            yield leaf(i),0,0
            for j in inputs:
                for q in ([0,1] if white else [param]):
                    key=(white,arc(i),j,q)
                    if key in names:
                        yield j,names[key],q if white else 0
        for i,white,param in product(inputs,range(2),range(2)):
            for u,left,r in child(1-white,i,param):
                for v,right,s in child(1-white,u,param):
                    if white:
                        if param!=int(0 in i and 0 in u and 0 in v): continue
                        price=1 if param else 0
                    else:price=2 if (s+r+param in (1,2)) else 0
                    key=(white,i,arc(v),param)
                    name=names.setdefault(key,len(names))
                    rule.add((name,left,right,price))
        if previous==len(names):break
    # The three prices are 1,z,c times w, raised to power.
    prices=[(w*b)**power for b in (1,z,c)]
    denominator=10**(10*power)
    units=[int(a*denominator) for a in prices]
    assert all(F(b,denominator)==a for b,a in zip(units,prices))
    roots=[n for key,n in names.items() if key and key[1]==root and (key[0] or key[3]==0)]
    rules=[(out,l,r,units[t]) for out,l,r,t in rule]
    assert len(rule)==len(set((o,l,r) for o,l,r,h in rules))
    return len(names),roots,rules,denominator*scale

def series(L,power,N):
    size,roots,rules,divisor=grammar(L,power)
    print('reachable entries',size-1,flush=True)
    def total(row):return F(sum(row[i] for i in roots),scale)
    if power==1:
        row=[scale]+[0]*(size-1)
        for _ in range(10000):
            nxt=[0]*size
            for out,l,r,a in rules:nxt[out]+=a*row[l]*row[r]
            if all(v<=divisor*u for v,u in zip(nxt,row)):break
            row=[scale]+[(v+divisor-1)//divisor for v in nxt[1:]]
        else:raise ArithmeticError('iteration')
        upper=total(row)
        print('root bound',float(upper),flush=True)
    else: upper=None
    # Paired lower and upper integer arrays, with rounding after summing.
    lo=[[scale]+[0]*(size-1)]
    hi=[lo[0]]
    for n in range(1,N+1):
        lower=[0]*size
        higher=[0]*size
        for a,b,A,B in zip(lo,reversed(lo),hi,reversed(hi)):
            for o,l,r,t in rules:
                if A[l] and B[r]:
                    lower[o]+=t*a[l]*b[r]
                    higher[o]+=t*A[l]*B[r]
        lo.append([v//divisor for v in lower])
        hi.append([(v+divisor-1)//divisor for v in higher])
    return upper,list(map(total,lo)),list(map(total,hi))

def counts(N):
    # Coefficients from the binomial expansion of the two factors of (3).
    t=[F(1)]
    for j in range(1,N+1):t.append(t[-1]*F(4*j-10,j))
    t[0]-=1
    t[1]-=10
    t[2]+=2
    for n in range(5,N+1):
        a=sum(F((-1)**j*comb(j+2,2),16*2**j)*t[n-j] for j in range(n+1))-2*(-1)**n
        assert a>=0 and a.denominator==1
        yield n,a.numerator

def small(m):
    def loss(t):
        return 1 if t==0 else z**t*c**max(3,t*(4-t))
    @lru_cache(None)
    def bound(v):
        best=0
        for a in range(v+1):
            if 4*v-a>2*m:continue
            for j in range(m+1):
                if j>comb(a,2):continue
                crossing=3*a-2*j
                other=m-j-crossing
                if other<0 or crossing<(3 if 0<a<v else 0):continue
                best=max(best,sum(weight*loss(a-r) for r,weight in enumerate((other,crossing,j)) if weight))
        return F(best,m)
    return max((bound(v)+bound(m+2-v))/2 for v in range(4,m-1)
               if m<=3*v-6 and m<=3*(m+2-v)-6)

def polyhedra():
    # Directly enumerate the four equatorial classes at each sign.
    states=[(0,True,D-G),(0,False,w-p-D+G)]
    for sign in (1,-1):
        states.extend([(sign,True,G/2),(sign,False,(p-G)/2)])
    assert all(a>=0 for i,j,a in states)
    five=0
    for center,central in ((0,w-p),(1,p)):
        for choices in product(states,repeat=4):
            if all(b for i,b,t in choices):continue
            def allowed(i,j):
                a,b=choices[i][0],choices[j][0]
                return 0 in (center,a,b) or center==a==b
            if allowed(0,1) and allowed(2,3):
                term=central
                for i,b,t in choices:term*=t
                five+=term
    cap,lower,higher=series(6,1,75)
    _,_,square=series(4,2,42)
    tail=(cap-sum(lower[1:]))*w**3/26
    assert tail>0
    budget=five+tail
    for k,q in counts(78):
        if k<=6:
            assert q==6-k
            continue
        terms=[w**k*q,3*w**3*higher[k-3]/(k-1)]
        if k<=18:terms.append(w**k*q*small(k+1))
        if k<=45:
            sq=3*q*w**6*square[k-3]/(k-1)
            terms.append(F(1+isqrt(int(sq*scale**2)),scale))
        budget+=min(terms)
    print('five, tail, budget',*(float(a) for a in [five,tail,budget]))
    assert budget<=P

def sums():
    Y=P+X
    d=1-Y-O
    # Geometric sum and contribution from one distinguished rational child.
    assert d>0 and min(P,X-H,H,O,E)>0
    base=(Y+O)**2/d+E*(1/d**2-1)
    marked=(O+E)*(1/d**2-1)+2*O*E/d**3
    margins=[w-(2*x+4*R+2*X+P),H-2*x*(Y+base)/(1-x),X-H-base-marked]
    assert min(margins)>0
    print('slot, twist, no twist',*(float(a) for a in margins))

if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    tensor()
    sums()
    polyhedra()
