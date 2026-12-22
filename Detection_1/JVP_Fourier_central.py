#!/usr/bin/env python3
"""Exact checks for positive state sums and central Jones detection.

Python 3.10+ and standard library, with JVP_writhe_check.py,
JVP_layer_check.py and JVP_layer_twists.py in the same directory.
"""
from itertools import product, chain
from functools import lru_cache
from math import comb
from fractions import Fraction
from random import Random
from JVP_writhe_check import (block, cycle, paired, rank_sum, bracket_states,
                              jones, face_count, times, check, jet)


def columns(B):
    return tuple(sum(a << i for i,a in enumerate(col)) for col in zip(*B))


def span(data):
    acc = {0}
    for v in data:
        if v not in acc:
            acc |= {u ^ v for u in acc}
    return frozenset(acc)


def flat_values(B, x, y):
    """Return the lowest degree and the first two Laurent coefficients."""
    b = columns(B)
    check(all(u>0 and u%2==0 for u in x))
    check(all(u and u%2==0 for u in y))
    check(len(set(b)) == len(b) and 0 not in b)
    values = {}
    for selected in product((0,1), repeat=len(b)):
        W = span(u for u,j in zip(b,selected) if j)
        if W in values:
            continue
        r = len(W).bit_length()-1
        outside = [i for i,v in enumerate(b) if v not in W]
        quot = {min(b[i] ^ w for w in W) for i in outside}
        a = sum(1 for i,weight in enumerate(x) if weight==2 and (1<<i) in W)
        values[W] = (r+sum(y[i] for i in outside), a-2*r-len(quot))
    L = min(v for v,_ in values.values())
    C0 = sum(v==L for v,_ in values.values())
    C1 = sum(c if v==L else int(v==L+1) for v,c in values.values())
    return L,C0,C1


def sufficient(B,y):
    """Low positive rank, flat, and single internal dependency tests."""
    b = columns(B)
    pos = [j for j,t in enumerate(y) if t>0]
    W = span(b[j] for j in pos)
    neg = [j for j,t in enumerate(y) if t<0 and b[j] in W]
    if len(W)<=4 or not neg:
        return True
    if len(neg)!=1:
        return False
    j = neg[0]
    c = min(sum(y[i] for i,z in zip(pos,use) if not z)
            for use in product((0,1),repeat=len(pos))
            if b[j] not in span(b[i] for i,z in zip(pos,use) if z))
    return -y[j] != c-2


def compare(B,x,y,extra=False):
    q = min(len(x),len(y))
    result = flat_values(B,x,y)
    num = rank_sum(B,x+y)
    den = {i:comb(2*q,i) for i in range(2*q+1)}
    k = min(num)
    observed = (k,num[k],num.get(k+1,0)-2*q*num[k])
    check(result==observed,"extreme terms",B,x,y,result,observed)
    if extra or sufficient(B,y):
        check(result!=(0,1,0),"sufficient condition",B,x,y,result)
    return num,den,result


# Pairs (a,b) denote a+b*sqrt(2). At q=8, z=3-2*sqrt(2).
def add(p,q):
    return p[0]+q[0], p[1]+q[1]


def mul(p,q):
    a,b = p
    c,d = q
    return a*c+2*b*d, a*d+b*c


@lru_cache(None)
def power(i):
    if not i:
        return 1,0
    t = 1 if i>0 else -1
    return mul((3,-2*t),power(i-t))


def evaluate(p):
    out = (0,0)
    for i,m in p.items():
        out = add(out,mul((m,0),power(i)))
    return out


def probability_check(B,x,y):
    """Enumerate every row assignment in F_2^3, using the actual law."""
    num,den,_ = compare(B,x,y)
    tot = (0,0)
    for U in product(range(8),repeat=len(x)):
        p = (1,0)
        for a,u in zip(x,U):
            p = mul(p,add((1,0),mul((7 if u==0 else -1,0),power(a))))
        exponent = 0
        for v,yj in zip(zip(*B),y):
            f = 0
            for bit,u in zip(v,U):
                if bit:
                    f ^= u
            if f:
                exponent += yj
        tot = add(tot,mul(p,power(exponent)))
    check(mul(tot,evaluate(den)) == mul((8**len(x),0),evaluate(num)), "q=8")


def bracket_checks():
    n = 0
    for m in (3,4):
        word = cycle(m)
        B = block(word,m)
        W = paired(word)
        signs = (1,-1)*m+(-1,1)*m
        check(face_count(W,signs)==4*m+2,"sphere",W)
        states = tuple(bracket_states(W))
        for y in product((2,-2),repeat=m):
            x = (2,)*m
            num,den,_ = compare(B,x,y)
            writhe = tuple(chain.from_iterable((u//2,)*2 for u in x+y))
            v = jones(states,writhe)
            check(times(den,v)==num,"bracket",m,y)
            n+=1
    print(f"{n} full bracket comparisons on 12 and 16 crossings.")


def examples():
    for x,y,low,order,a in [
            ((4,4,2,8,4),(-4,4,4,-4,2),(-5,1,-6),5,-1008),
            ((2,2,2,10),(2,4,2,-4),(0,2,-9),4,-300)]:
        m = len(x)
        B = block(cycle(m),m)
        num,den,actual = compare(B,x,y)
        check(low==actual,"examples",x,y,actual)
        check(all(jet(num,t)==jet(den,t) for t in range(order)))
        lead = Fraction(jet(num,order)-jet(den,order),sum(den.values()))
        check(lead==a,"jet",lead,a)
        print(f"{sum(x)+sum(map(abs,y))} crossings: (degree,c0,c1)={actual}, "
              f"first nonzero jet f_{order}={a}.")
    for k in range(1,31):
        check(flat_values(B,tuple(k*v for v in x),tuple(k*v for v in y))[:2]
              ==(2-2*k,2),"scaling",k)


def direct_sum():
    # Two independent triangles of columns sharing a row in their supports.
    # Supports are simple paths on a six-edge star. The two triangles
    # use edge-index sets {0,1,2} and {2,3,4}. Their spans intersect in 0.
    cols = (3,6,5,12,24,20,48)
    B = [[(c>>i)&1 for c in cols] for i in range(6)]
    check(span(cols[:2]) & span(cols[3:5]) == {0})
    n=0
    for k,l in product((2,4,6),repeat=2):
        x = (2,4,2,4,2,2)
        y = (2,4,-k,2,6,-l,-2)
        compare(B,x,y,extra=True)
        n+=1
    print(f"{n} tests of the independent subspaces criterion.")


def general():
    # Algebraic test on simple binary matrices, realizability not assumed.
    rng = Random(713657)
    n = count = 0
    for rows in range(2,6):
        for _ in range(50):
            b = rng.sample(range(1,1<<rows),rng.randint(2,min(5,(1<<rows)-1)))
            B = [[(c>>i)&1 for c in b] for i in range(rows)]
            x = tuple(rng.choice((2,2,4,6)) for _ in B)
            y = tuple(rng.choice((-4,-2,2,4,6)) for _ in b)
            compare(B,x,y)
            count += sufficient(B,y)
            n += 1
    print(f"{n} additional Laurent comparisons, {count} meeting the sufficient tests.")



def balance_tests():
    # All signings of two boxes on labelled K_{a,b} for small even a,b.
    from itertools import combinations
    count = 0
    for a,b in ((2,2),(4,2),(4,4),(6,4)):
        k = (a+b-1)//2
        for signs in product((-1,1),repeat=a+b):
            pos = [i for i in range(a) if signs[i]>0]
            neg = [i for i in range(a) if signs[i]<0]
            T = set(pos[:(len(pos)+1)//2]+neg[:a//2-len(pos)//2])
            e = tuple(v*(-1 if i in T else 1) for i,v in enumerate(signs))
            check(sum(e[:a])==0 and len(T) in {a//2,a//2+1})
            for S in combinations(range(a+b),k):
                A = [v*(-1 if i in S else 1) for i,v in enumerate(signs)]
                A1 = [v*(-1 if i in S else 1) for i,v in enumerate(e)]
                u = sum(A[i] for i in T)
                v = sum(A[a:])
                diff4 = -3*(sum(A[:a])*v-sum(A1[:a])*sum(A1[a:]))
                check(diff4==-6*u*v,"cut phase")
                count += 1
    for m in range(1,201,2):
        for p in range(m+1):
            for target in (m//2,m//2+1):
                possible = [s for s in (m//2,m//2+1)
                            if abs(p-target)<=s<=m-abs(m-p-target)
                            and (p-target-s)%2==0]
                check(len(possible)==1,"odd box count")
    print(f"{count} switched comparisons and odd box counts through length 199.")


def character_tests():
    # For each Fourier coefficient enumerate the five exact counts
    # after summing out the row variables by character orthogonality.
    num = 0
    for m,n in product((1,2),repeat=2):
        for entries in product((0,1),repeat=m*n):
            B = [list(entries[k*n:(k+1)*n]) for k in range(m)]
            if not any(entries):
                r = 0
            elif m==n==2 and B[0][0]*B[1][1]!=B[0][1]*B[1][0]:
                r = 2
            else:
                r = 1
            for t in range(1,5):
                for a in product(range(5),repeat=m):
                    vs = [v for v in product(range(5),repeat=n)
                          if all(t*sum(q*z for q,z in zip(row,v))%5==ai
                                 for ai,row in zip(a,B))]
                    check(len(vs) in {0,5**(n-r)})
                    for b in product(range(5),repeat=n):
                        freq = [0]*5
                        for v in vs:
                            freq[sum(q*z for q,z in zip(b,v))%5] += 1
                        check(len(set(freq))==1 or max(freq)==5**(n-r))
                        if not any(a+b):
                            check(freq[0]==5**(n-r))
                        num += 1
    print(f"{num} bilinear Fourier coefficients checked by exact counts.")


def two_box_layer():
    # All-positive 2l by 2l. On T consisting of l first-side
    # positions the cut phase is uv modulo five. A residue histogram
    # has h0=(1+4/5)/5, h1=...=h4=(1-1/5)/5 in the limiting law.
    target = (9,4,4,4,4)
    for l in (4,8,16,32,64,128):
        n,k = 4*l,2*l-1
        hist = [0]*5
        one = [comb(l,j) for j in range(l+1)]
        two = [comb(2*l,j) for j in range(2*l+1)]
        for a in range(l+1):
            for c in range(l+1):
                b = k-a-c
                if 0<=b<=2*l:
                    hist[(l-2*a)*(2*l-2*b)%5] += one[a]*two[b]*one[c]
        den = comb(n,k)
        check(sum(hist)==den)
        err = max(abs(Fraction(count,den)-Fraction(goal,25))
                  for count,goal in zip(hist,target))
        if l==128:
            check(err < Fraction(1,10**6),"large two-box accuracy")
        print(f"n={n}, exact two-box histogram, max deviation {float(err):.3g}.")


if __name__=="__main__":
    balance_tests()
    character_tests()
    two_box_layer()
    examples()
    direct_sum()
    general()
    for y in product((2,-2),repeat=3):
        probability_check(block(cycle(3),3),(2,4,2),y)
    print("8 exact q=8 probability identities, each using all 512 assignments.")
    bracket_checks()
