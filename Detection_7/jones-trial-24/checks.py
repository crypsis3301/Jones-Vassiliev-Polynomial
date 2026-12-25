"""Finite arithmetic checks for Trial 24. Python standard library only."""
from itertools import product
from math import factorial, lcm, prod
from collections import defaultdict

def binomial(a, k):
    return prod(range(a-k+1,a+1))//factorial(k)

def jet_product(a,b,r):
    return [sum(a[j]*b[k-j] for j in range(k+1)) % r for k in range(len(a))]

def jet_inverse(a,r):
    b = [pow(a[0],-1,r)]
    for k in range(1,len(a)):
        b.append(-b[0]*sum(a[j]*b[k-j] for j in range(1,k+1)) % r)
    return b

def jet_difference(a,b):
    return [x-y for x,y in zip(a,b)]

def interpolation():
    tests = 0
    for r in (5,7,11,13,17,19,23,29,31,37,41,43):
        m = (r-1)//2
        j = list(range(3,r,2))
        Y = [[(binomial(i,k)+binomial(-i,k))%r for k in range(2,m+1)] for i in j]
        inverses = {(i,k):jet_inverse(jet_difference(Y[k],Y[i]),r)
                    for i in range(m-1) for k in range(i+1,m-1)}
        for n in range(r):
            row = [[binomial(n*((i*i-1)//2),a)%r for a in range(m-1)] for i in j]
            for k in range(m-1):
                assert row[0][:k] == [0]*k
                assert row[0][k] == pow(n,k,r)*pow(2**k*factorial(k),-1,r)%r
                tests += 1
                row = [jet_product(jet_difference(row[i+1],row[i]),
                                   inverses[i,i+k+1],r) for i in range(len(row)-1)]
    print("Surgery divided differences checked", tests)
    assert tests==3708

def cube_rank():
    tests=0
    for b in range(1,4):
        Q = (2,3,5)[:b]
        def monomial(v):
            return prod(q**i for q,i in zip(Q,v))
        for s in range(1,4):
            diffs = [abs(monomial(max(0,i) for i in v)-monomial(max(0,-i) for i in v))
                     for v in product(range(1-s,s),repeat=b) if any(v)]
            assert all(diffs)
            for A,B,M in product((1,2,5,6,9),(1,2,5,6),range(1,7)):
                vals = [A+B*monomial(v) for v in product(range(M,M+s),repeat=b)]
                assert prod(A*d for d in diffs) % (prod(vals)//lcm(*vals)) == 0
                tests+=1
    print("Cube divisibility tests", tests)

def times(a,b):
    r = defaultdict(int)
    for j,x in a.items():
        for k,y in b.items():
            r[j+k]+=x*y
    return {j:x for j,x in r.items() if x}

def norm(a):
    return sum(x*x for x in a.values())

def formal():
    f={0:1}
    for factor in ({i:1,0:-1} for i in (6,5,1,1)):
        f=times(f,factor)
    for i in (1,2):
        f=times(f,{3:1,-3:1,i:-1,-i:-1})
    f[0]=f.get(0,0)+1
    g=times(f,{-j:x for j,x in f.items()})
    assert sum(g.values())==1 and sum(j*x for j,x in g.items())==0
    assert g=={-j:x for j,x in g.items()}
    print("Formal symmetric third color squared coefficient norm",norm(g))
    p={0:1}
    for m in range(1,21):
        p=times(p,g)
        assert norm(p)>=norm(g)**m
    print("Formal powers through 20 verified")
    print("Squared norm of the twentieth power",norm(p))

if __name__=='__main__':
    interpolation()
    cube_rank()
    formal()
