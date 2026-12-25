"""Exact sanity checks. All operations are over integers or rational numbers."""
from math import comb, gcd, isqrt
from fractions import Fraction


def binom(a, k):
    y = Fraction(1)
    for i in range(k):
        y = y * (a - i)/(i + 1)
    return y


def test_zero_extrapolation():
    # Small counterexamples to constant-term testing alone:
    # a plus sign denotes an odd label and a minus sign denotes reflection.
    def coefficient(labels, exponents, d, l):
        # [k] has exponents 1-k,3-k,...,k-1. q = w^2.
        f = [(1 if k%2 else -1, b+d*e)
             for k,e in zip(labels, exponents) for b in range(1-k,k,2)]
        return sum(s*t*binom(Fraction(x-y, 2), l)
                   for s,x in f for t,y in f)

    cases = [([1],[2]),([1,2],[1,4]),([3,2],[3,-1]),([1,1,2,1],[0,0,13,8])]
    for labels, exponents in cases:
        coeffs = []
        for l in range(9):
            lhs = coefficient(labels, exponents, 0, l)
            rhs = sum((-1)**(h-1)*comb(l+1,h)*coefficient(labels,exponents,h,l)
                      for h in range(1,l+2))
            assert lhs == rhs
            coeffs.append(lhs)
        assert coeffs[0] == 1
        assert (len(labels)==1) == all(c.denominator == 1 for c in coeffs)
        print("Labels",labels,"first nonintegral Taylor term",
              next(((i,str(c)) for i,c in enumerate(coeffs) if c.denominator>1), None))


def prime(k):
    return k >= 2 and all(k % j for j in range(2,isqrt(k)+1))


def test_trace_model():
    count = 0
    for r in [5,7,11,13,17,19,23]:
        # t of order r in a finite field, in characteristic p.
        p = next(r*k+1 for k in range(1,300) if prime(r*k+1))
        t = next(k for k in range(2,p) if pow(k,r,p)==1)
        def Q(i):
            return (pow(t,i,p)+pow(t,-i,p)) % p
        a = (t**6-1)*(t**5-1)*(t-1)**2 % p
        c = [a*(Q(1)*Q(2)+Q(1)+Q(2)+2),-a*(Q(1)+Q(2)+1),a]
        def F(d,n):
            x = Q(n)
            return (1+sum(u*pow(v,d,p) for u,v in zip([1,x+1,x*x+x-1],c)))%p
        for n in range(1,r):
            assert F(1,n) == (1+a*(Q(n)-Q(1))*(Q(n)-Q(2)))%p
            if n in [1,2]:
                assert F(1,n) == 1
            if n==3 and r>5:
                assert F(1,n)!=1
            for d in range(1,7):
                # Frobenius where p=1 mod r
                assert F(d,n) == F(p*d,p*n)
                count+=1
    print("Formal transfer checks",count)


def test_residue_channels():
    # Direct cyclic multiplication giving the inverse relation of spectrum.md (3).
    # Delta(z)=1+a*(z+1/z-2) covers the trefoil and the figure-eight.
    tests = 0
    for r in [5,7,11,13,17,19,23,29,31]:
        def mult(x,y):
            out = [0]*r
            for i,u in enumerate(x):
                for j,v in enumerate(y):
                    out[(i+j)%r] += u*v
            return [v%r for v in out]
        one = [1]+[0]*(r-1)
        zm = [-1,1]+[0]*(r-2)
        u = [-2,1]+[0]*(r-3)+[1]
        for a in [-2,-1,0,1,2]:
            delta = [(b+a*c)%r for b,c in zip(one,u)]
            inv = one[:]
            for i in range((r-3)//2):
                inv = [(b-a*c)%r for b,c in zip(one,mult(inv,u))]
            h = mult(inv,zm)
            assert mult(delta,h) == [v%r for v in zm]
            for j in range(1,r,2):
                assert (h[(j+1)//2]+h[-((j-1)//2)])%r == 0
            tests+=1
    print("Cyclic inverse checks",tests)


def test_gcd_matrix():
    ns = [3,7,9,11,13,21,27,49,63,77,81,147,189]
    def phi(d):
        return sum(gcd(k,d)==1 for k in range(1,d+1))
    for x in ns:
        for y in ns:
            assert gcd(x,y)-1 == sum(phi(d) for d in range(2,min(x,y)+1)
                                     if x%d==0 and y%d==0)
    print("GCD matrix entries checked", len(ns)**2)


def test_full_frobenius():
    """Group ring F_p[t]/(t^r−1), including nontrivial action on t."""
    count = 0
    for r in [5,7,9,11,13,17,19,23,25,27,29,31]:
        for p in [2,3,5,7,11,13]:
            if r%p == 0:
                continue

            def mon(k):
                return [int(i == k%r) for i in range(r)]

            def minus(x):
                return [(-u)%p for u in x]

            def add(*xs):
                return [sum(a)%p for a in zip(*xs)]

            def mul(*xs):
                prod = mon(0)
                for arr in xs:
                    c = [0]*r
                    for i, u in enumerate(arr):
                        if u:
                            for j,v in enumerate(prod):
                                c[(i+j)%r] += u*v
                    prod = [x%p for x in c]
                return prod

            def Q(n):
                return add(mon(n),mon(-n))

            one = mon(0)
            a = mul(*(add(mon(k),minus(one)) for k in (6,5,1,1)))
            c5 = a
            c3 = minus(mul(a,add(Q(1),Q(2),one)))
            c1 = mul(a,add(mul(Q(1),Q(2)),Q(1),Q(2),one,one))

            def F(d,n):
                x = Q(n)
                cs = c1,c3,c5
                ps = one,add(x,one),add(mul(x,x),x,minus(one))
                return add(one,*(mul(y,*([c]*d)) for y,c in zip(ps,cs)))

            assert F(1,1) == F(1,2) == one
            for n in [1,2,3]:
                for d in [1,2]:
                    f = F(d,n)
                    rhs = F(d*p,p*n)
                    assert mul(*([f]*p)) == rhs
                    count += 1
            if (2*p)%r in (1,r-1):
                assert F(p,1) == one
    print("Full group ring Frobenius checks",count)


def test_higher_congruences():
    # The three coefficient powers are the only terms requiring lifting.
    def plus(a,b):
        p = a.copy()
        for k,x in b.items():
            p[k] = p.get(k,0)+x
        return {k:x for k,x in p.items() if x}

    def times(a,b):
        p = {}
        for i,x in a.items():
            for j,y in b.items():
                p[i+j] = p.get(i+j,0)+x*y
        return {k:x for k,x in p.items() if x}

    def power(a,n):
        q = {0:1}
        while n:
            if n%2:
                q = times(q,a)
            n //= 2
            if n:
                a = times(a,a)
        return q

    a = {0:1}
    for m in (6,5,1,1):
        a = times(a,{m:1,0:-1})
    q, u = {-1:1,1:1}, {-2:1,2:1}
    c1 = times(a,plus(plus(q,u),plus({0:2},times(q,u))))
    c3 = times(a, times({0:-1},plus(plus(q,u),{0:1})))
    # At degree 4 the characteristic-two congruence need not give mod four.
    p3 = plus(q,{0:1})
    p5 = plus(p3,u)
    delta = plus(plus(power(c1,4), times(p3,power(c3,4))),times(p5,power(a,4)))
    rem = [0]*7
    for exponent,coefficient in delta.items():
        rem[exponent%7] += coefficient
    reduced = [(v-rem[-1])%4 for v in rem[:-1]]
    assert reduced == [2,0,0,2,0,0]
    print("Formal B4 minus 1 modulo 4 and Phi7",reduced)
    ntests = 0
    for l,depth in [(2,5),(3,3),(5,2),(7,2)]:
        for f in [a,c1,c3]:
            prev = f
            for e in range(1,depth+1):
                now = power(prev,l)
                diff = plus(now,{k*l:-val for k,val in prev.items()})
                assert all(x%(l**e)==0 for x in diff.values())
                prev = now
                ntests += 1
    print("Higher prime power polynomial congruences",ntests)


if __name__ == "__main__":
    test_zero_extrapolation()
    test_trace_model()
    test_residue_channels()
    test_gcd_matrix()
    test_full_frobenius()
    test_higher_congruences()
