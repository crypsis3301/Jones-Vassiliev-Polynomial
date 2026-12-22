#!/usr/bin/env python3
"""Exact computational checks for Arithmetic and complexity of the Jones polynomial.

Run with python3 JVP_arithmetic_check.py from any directory, Python 3.10+.
All calculations use the standard library with assertions enabled. No input
files are required. This script combines and extends the original checks in
01-applications, 03-four-moves and 04-kirby-1-90. Each suite has its own
namespace. The full trace and matching comparison is on by default.
These are finite checks. They do not implement an isotopy decision procedure
or a general polynomial-time Jones derivative solver.
"""


def four_braids():
    from math import gcd, prod, factorial, comb
    from itertools import combinations


    def inverse(w):
        return [-s for s in w[::-1]]


    def comm(u, v):
        return u + v + inverse(u) + inverse(v)


    a = [-1, 2, 1, 3, -2, -3] * 4
    b = [2,2,1,-2,-2,-3,-3,2,-1,-1,-1,-2,3,-2,1,2,2,-3,-3,-1,-2,-2,
         1,-2,-2,1,3,-2,3,2,2,2,1,-2,3,-2,1,-2,-2,1,3,3,2,-3]
    alpha = ('1213221313222131221312213131232112322131232213132221312213'
             '1222131232213123221312321131313221312213122213221313212131'
             '3212131232113221332213322131232113212131321213132213222131')
    c = inverse([1,2,3,1,2,1])*29 + list(map(int, alpha))
    F = [1,-3]
    P, Q = [1,2,3], [2,1,3]
    W6 = comm(comm(a,F),b)
    W5 = comm(c,F)
    W30 = comm(W6, c + [-s for s in c])


    def add(dst, src, shift=0, scale=1):
        for k,v in src.items():
            j = k + shift
            dst[j] = dst.get(j,0) + scale*v
            if dst[j] == 0:
                del dst[j]


    def burau(w, n=4):
        """Unreduced Burau matrix over Z[t,t^-1], multiplied on the right."""
        matrix = [[{0:1} if i==j else {} for j in range(n)] for i in range(n)]
        for s in w:
            i = abs(s)-1
            for row in matrix:
                x,y = row[i:i+2]
                if s>0:
                    z = x.copy()
                    add(z,x,1,-1)
                    add(z,y)
                    row[i],row[i+1] = z, {k+1:v for k,v in x.items()}
                else:
                    z = x.copy()
                    add(z,y)
                    add(z,y,-1,-1)
                    row[i],row[i+1] = {k-1:v for k,v in y.items()},z
        return matrix


    def minus_identity(M):
        for i,row in enumerate(M):
            add(row[i],{0:-1})
        return M


    def content(M):
        return gcd(*(v for row in M for col in row for v in col.values()))


    def jet(tpoly, r):
        return sum(v*prod(range(k-r+1,k+1))//factorial(r)
                   for k,v in tpoly.items())


    def matrix_jet(M,r):
        return [[jet(q,r) for q in row] for row in M]


    def mul(A,B):
        return [[sum(x*y for x,y in zip(r,s)) for s in zip(*B)] for r in A]


    def bracket(A,B):
        return [[x-y for x,y in zip(u,v)] for u,v in zip(mul(A,B),mul(B,A))]


    def trace(A):
        return sum(row[i] for i,row in enumerate(A))


    H = [[1,1,1,1],[1,1,-1,-1],[1,-1,1,-1],[1,-1,-1,1]]


    def std(A):
        Z = mul(mul(H,A),H)
        assert not any(Z[0][1:]) and not any(r[0] for r in Z[1:])
        assert all(v%4==0 for r in Z for v in r)
        return [[v//4 for v in r[1:]] for r in Z[1:]]


    def seed(w, d, divisor):
        M = minus_identity(burau(w))
        assert content(M)==divisor
        assert all(not any(map(any,matrix_jet(M,i))) for i in range(d))
        return std(matrix_jet(M,d))


    def strands(w, omit=None):
        order = list(range(4))
        counts = {p:0 for p in combinations(order,2)}
        out = []
        for s in w:
            i = abs(s)-1
            pair = tuple(sorted(order[i:i+2]))
            sign = 1 if s>0 else -1
            counts[pair] += sign
            if omit is not None and omit not in pair:
                out.append(sign*(i+1-(order.index(omit)<i)))
            order[i],order[i+1] = order[i+1],order[i]
        return order,counts,out


    def trace_jones_diff(w, closure):
        """Compute V-1 using the two closed 4-braid traces, t=x**2."""
        z = {}
        for word,sgn in ((w+closure,1),(closure,-1)):
            for i,row in enumerate(burau(word)):
                add(z,row[i],scale=sgn)
        numerator = {}
        for shift in (1,2,3):
            add(numerator,z,shift)
        ans = {}
        for k in range(max(numerator),min(numerator),-1):
            if k in numerator:
                ans[k-1] = numerator.pop(k)
                add(numerator,{k-1:-ans[k-1]})
        assert not numerator
        return ans


    def times_delta(dst,src,shift):
        add(dst,src,shift-1,-1)
        add(dst,src,shift+1,-1)


    def tl_jones(w, n=4):
        """Independent all-state bracket compressed into planar matchings.
        Top indices 0..n-1, bottom n..2n-1, both ordered left-to-right.
        """
        start = tuple(range(n,2*n))+tuple(range(n))
        terms = {start:{0:1}}
        wr = 0
        for s in w:
            sign = 1 if s>0 else -1
            wr += sign
            i = n+abs(s)-1
            j = i+1
            nxt = {}
            for state,poly in terms.items():
                add(nxt.setdefault(state,{}),poly)
                u,v = state[i],state[j]
                if u==j:
                    times_delta(nxt[state],poly,sign)
                else:
                    z = list(state)
                    z[u],z[v],z[i],z[j] = v,u,j,i
                    add(nxt.setdefault(tuple(z),{}),poly,sign)
            terms = {s:p for s,p in nxt.items() if p}
        ans = {}
        for state,poly in terms.items():
            todo = set(range(2*n))
            circles = 0
            while todo:
                circles += 1
                j = next(iter(todo))
                while j in todo:
                    todo.remove(j)
                    todo.remove(state[j])
                    j = start[state[j]]
            for _ in range(circles-1):
                dest = {}
                times_delta(dest,poly,0)
                poly = dest
            add(ans,poly,wr,-1 if wr%2 else 1)
        assert all(k%2==0 for k in ans)
        return {k//2:v for k,v in ans.items()}


    def jvp(tpoly):
        """Eliminate the extreme terms in the basis t^-floor(r/2) (t-1)^r."""
        residual = tpoly.copy()
        out = {}
        while residual:
            lo,hi = min(residual),max(residual)
            if hi > -lo:
                r = 2*hi-1
                v = residual[hi]
            else:
                r = -2*lo
                v = residual[lo]
            assert r>=0 and r not in out
            out[r] = v
            add(residual,{i-r//2:(-1)**(r-i)*comb(r,i) for i in range(r+1)},scale=-v)
        return out


    def test_words(full):
        assert len(alpha)==174
        for w in (a,b,c):
            assert strands(w)[0]==list(range(4))
        for w in (b,c):
            assert not any(strands(w)[1].values())
        for i in range(4):
            M = minus_identity(burau(strands(c,i)[2],3))
            assert not any(map(any,matrix_jet(M,2)))
        assert seed(a,1,2)==[[4,0,4],[0,0,0],[4,0,-4]]
        assert seed(b,2,3)==[[0,-6,-6],[6,0,6],[6,-6,0]]
        assert seed(c,4,5)==[[0,80,160],[-80,0,0],[-160,0,0]]
        L = std(matrix_jet(burau([1,1]),1))
        for w,m,r,close,expected in (
                (W6,6,3,Q,[144,-144,288]),
                (W5,5,4,P,[-960]),
                (W30,30,7,P,[23040,-299520,46080])):
            assert strands(w)[0]==list(range(4))
            assert sum(1 if s>0 else -1 for s in w)==0
            assert not content(minus_identity(burau([s if abs(s)!=3 else s//3 for s in w],3)))
            M = minus_identity(burau(w))
            assert content(M)%m==0
            assert all(not any(map(any,matrix_jet(M,j))) for j in range(r))
            U = std(matrix_jet(M,r))
            R = std(matrix_jet(burau(close),0))
            for coef in expected:
                assert 3*trace(mul(U,R))==2*coef
                U = bracket(U,L)
            D = trace_jones_diff(w,close)
            assert all(jet(D,i)==0 for i in range(r)) and jet(D,r)==expected[0]
            assert gcd(*D.values())==m
            bounds = {5:(-57,61,121),6:(-40,44,87),30:(-202,207,413)}
            if m==6:
                assert 1+sum((-1 if i%2 else 1)*v for i,v in D.items())==-44141492276593762175
            layers = jvp(D)
            assert min(layers)==r and layers[r]==expected[0]
            assert gcd(*layers.values())==gcd(*D.values())
            assert max(layers)<=3*(len(w)+len(close))
            assert (min(D),max(D),max(layers))==bounds[m]
            if m==6:
                assert layers[4]==-1008 and layers[5]==3864
            if full or m==6:
                J = tl_jones(w+close)
                add(J,{0:-1})
                assert J==D
            print(f'm={m:2}, length={len(w)+len(close)}, support(V-1)=[{min(D)},{max(D)}],'
                  f' content={gcd(*D.values())}, first JVP=({r},{layers[r]}), last={max(layers)}')
        assert tl_jones(P)=={0:1} and tl_jones(Q)=={0:1}
        assert tl_jones([1,1,1],2)=={1:1,3:1,4:-1}


    def check_coordinates():
        """Three claims about realizable finite lists. Division is over Z[t]."""
        E = {0:1,1:1,2:2,3:1,4:1}
        step = {}
        for i,factor in enumerate([1,-2,1]):
            add(step,E,i,factor)
        T = {1:1,3:1,4:-1}
        for F,base,value in [
            ({3:1,4:1,7:-1}, {0:1}, 1),
            ({8:2,10:2,11:-2,12:1,13:-2}, {0:1}, 9),
            ({6:1,7:1,9:1,10:-1,12:-1}, T, -3),
        ]:
            remainder = F.copy()
            add(remainder,base,scale=-1)
            while remainder and max(remainder)>=6:
                i = max(remainder)
                add(remainder,step,i-6,-remainder[i])
            assert not remainder
            assert sum((-1)**k*v for k,v in F.items())==value
        assert max(jvp({3:1,4:1,7:-1}))==13
        assert 17%16==1 and 17%32 not in (1,31)


    def check_symplectic():
        """Check the exact commutator identities in genus three at sample levels."""
        def I():
            return [[int(i==j) for j in range(6)] for i in range(6)]

        def D(i,j,a):
            M = I()
            M[i][j] = a
            M[j+3][i+3] = -a
            return M

        def U(i,j,a):
            M = I()
            M[i][3+j] = M[j][3+i] = a
            return M

        for r in range(1,13):
            a = 2**r
            M = mul(mul(D(0,2,a),D(2,1,2)),mul(D(0,2,-a),D(2,1,-2)))
            assert M==D(0,1,2*a)
            M = mul(mul(D(0,1,a),U(0,1,2)),mul(D(0,1,-a),U(0,1,-2)))
            assert M==U(0,0,4*a)



    def test_fast():
        # Recursively compute the leading matrices, without expanding long words.
        from itertools import permutations
        def orbit(M):
            for perm in permutations(range(3)):
                for p,q in ((1,1),(1,-1),(-1,1),(-1,-1)):
                    signs = (p,q,p*q)
                    yield [[signs[i]*signs[j]*M[perm[i]][perm[j]]
                            for j in range(3)] for i in range(3)]

        def independent(M,N):
            return next(Y for Y in orbit(N) if any(map(any,bracket(M,Y))))

        def normalize(M):
            scale = gcd(*(abs(v) for row in M for v in row))
            assert scale and all(M[i][j] == -M[j][i] for i in range(3) for j in range(3))
            return [[v//scale for v in row] for row in M]

        L = std(matrix_jet(burau([1,1]),1))
        R = std(matrix_jet(burau(P),0))
        M = std(matrix_jet(minus_identity(burau(W30)),7))
        X = normalize(bracket(M,L))
        Y = independent(X,X)
        lead = [X, normalize([[a+b for a,b in zip(u,v)] for u,v in zip(X,Y)])]
        fib = [1,1]
        while fib[-1] <= 256:
            lead.append(normalize(bracket(lead[-2],lead[-1])))
            fib.append(fib[-1]+fib[-2])
        for r in range(1,257):
            left,indices = r,[]
            for i in range(len(fib)-1,0,-1):
                if fib[i] <= left:
                    left -= fib[i]
                    indices.append(i)
            assert left == 0 and all(i-j >= 2 for i,j in zip(indices,indices[1:]))
            assert sum(2**(j+i) for j,i in enumerate(indices,1)) <= 4*2**indices[0]
            current = lead[indices[-1]]
            for i in reversed(indices[:-1]):
                current = normalize(bracket(current,independent(current,lead[i])))
            for s in range(8):
                def value(y):
                    for _ in range(s):
                        y = bracket(y,L)
                    return trace(mul(y,R))
                assert any(value(y) for y in orbit(current))
        print('Leading matrices and closing traces checked for orders 8 through 2055.')

    def check_doubling():
        for i in range(1,13):
            a = 2**i
            D = [[1,a,0,0],[0,1,0,0],[0,0,1,0],[0,0,-a,1]]
            H = [[-1,0,0,0],[0,1,0,0],[0,0,-1,0],[0,0,0,1]]
            assert mul(mul(H,D),H) == [[1,-a,0,0],[0,1,0,0],[0,0,1,0],[0,0,a,1]]
            for b in range(-4,5):
                assert ((-2)**(i+1) * 2 * b) % 2**(i+3) == (b % 2) * 2**(i+2)

    check_symplectic()
    check_doubling()
    check_coordinates()
    test_words(True)
    test_fast()


def three_braids():
    from fractions import Fraction
    from math import comb

    ORDER = 17
    ONE = (1,) + (0,) * ORDER
    ZERO = (0,) * (ORDER + 1)


    def inverse(word):
        return [-x for x in reversed(word)]


    def comm(x, y):
        return x + y + inverse(x) + inverse(y)


    def add(dst, src, shift=0, scale=1):
        for i, x in src.items():
            j = i + shift
            dst[j] = dst.get(j, 0) + scale*x
            if not dst[j]:
                del dst[j]


    def times_delta(dst,src,shift):
        add(dst,src,shift-1,-1)
        add(dst,src,shift+1,-1)


    def tl_jones(w, n=3):
        """Independent all-state bracket compressed into planar matchings.
        Top indices 0..n-1, bottom n..2n-1, both ordered left-to-right.
        """
        start = tuple(range(n,2*n))+tuple(range(n))
        terms = {start:{0:1}}
        wr = 0
        for s in w:
            sign = 1 if s>0 else -1
            wr += sign
            i = n+abs(s)-1
            j = i+1
            nxt = {}
            for state,poly in terms.items():
                add(nxt.setdefault(state,{}),poly)
                u,v = state[i],state[j]
                if u==j:
                    times_delta(nxt[state],poly,sign)
                else:
                    z = list(state)
                    z[u],z[v],z[i],z[j] = v,u,j,i
                    add(nxt.setdefault(tuple(z),{}),poly,sign)
            terms = {s:p for s,p in nxt.items() if p}
        ans = {}
        for state,poly in terms.items():
            todo = set(range(2*n))
            circles = 0
            while todo:
                circles += 1
                j = next(iter(todo))
                while j in todo:
                    todo.remove(j)
                    todo.remove(state[j])
                    j = start[state[j]]
            for _ in range(circles-1):
                dest = {}
                times_delta(dest,poly,0)
                poly = dest
            add(ans,poly,wr,-1 if wr%2 else 1)
        assert all(k%2==0 for k in ans)
        return {k//2:v for k,v in ans.items()}


    def binomial(k, j):
        if k < 0:
            return (-1)**j * comb(j-k-1, j)
        return comb(k, j)


    def tpower(k):
        return tuple(binomial(k, j) for j in range(ORDER+1))


    def plus(x, y):
        return tuple(a+b for a,b in zip(x,y))


    def minus(x, y):
        return tuple(a-b for a,b in zip(x,y))


    def mul(x, y):
        out = [0]*(ORDER+1)
        for i,a in enumerate(x):
            if a:
                for j,b in enumerate(y[:ORDER+1-i]):
                    if b:
                        out[i+j] += a*b
        return tuple(out)


    def divide(x, y):
        """Formal quotient over Q of equally truncated series, y[0] nonzero."""
        z = []
        for i,a in enumerate(x):
            z.append(Fraction(a - sum(c*y[i-j] for j,c in enumerate(z)), y[0]))
        return tuple(z)


    def logseries(x):
        assert x[0] == 1
        # h times the logarithmic derivative.
        y = divide(tuple(i*a for i,a in enumerate(x)),x)
        return (0,) + tuple(y[i]/i for i in range(1,len(x)))


    T, TI = tpower(1), tpower(-1)
    S = plus(T, TI)
    E = mul(plus(plus(tpower(2), T), ONE),plus(tpower(2), ONE))
    assert E[:5] == (6, 12, 11, 5, 1)


    def matmul(A, B):
        a,b,c,d = A
        e,f,g,h = B
        return (plus(mul(a,e),mul(b,g)), plus(mul(a,f),mul(b,h)),
                plus(mul(c,e),mul(d,g)), plus(mul(c,f),mul(d,h)))


    I = (ONE, ZERO, ZERO, ONE)
    GEN = {1:(minus(ZERO,T), ONE, ZERO, ONE),
           2:(ONE, ZERO, T, minus(ZERO,T)),
           -1:(minus(ZERO,TI), TI, ZERO, ONE),
           -2:(ONE, ZERO, ONE, minus(ZERO,TI))}


    def rho(word):
        m = I
        for s in word:
            m = matmul(m,GEN[s])
        return m


    def expansion(poly):
        coeff = [0]*(ORDER+1)
        for k,v in poly.items():
            w = v
            for i in range(ORDER+1):
                coeff[i] += w
                w = w*(k-i)//(i+1)
        return tuple(coeff)


    def jones(word):
        strands = [0,1,2]
        for s in word:
            i = abs(s)-1
            strands[i],strands[i+1] = strands[i+1],strands[i]
        assert strands in ([1,2,0],[2,0,1])
        e = sum(1 if s>0 else -1 for s in word)
        assert e%2 == 0
        a,_,_,d = rho(word)
        burau = mul(tpower(e//2),plus(S,plus(a,d)))
        tl = expansion(tl_jones(word))
        assert tl == burau
        return tl


    a,b,p,q,Z = [1,1],[2,2],[1,-2],[1,2],[1,2]*3


    def check_steps():
        assert matmul(GEN[1],GEN[-1]) == matmul(GEN[2],GEN[-2]) == I
        assert rho(Z) == (tpower(3),ZERO,ZERO,tpower(3))
        assert jones(p) == jones(q) == ONE
        P = rho(p)
        difference = [minus(mul(T,x),y) for x,y in zip(rho(q),P)]
        assert [x[:2] for x in difference] == [(0,1),(0,-3),(0,2),(0,-3)]
        W = comm(a,b)
        for r in range(2,9,2):
            for v,w,c in zip(rho(W),I,(1,-2,2,-1)):
                assert v[:r] == w[:r] and v[r] == c*(1<<(r-2))
            for eps,word in ((1,W),(-1,inverse(W))):
                x = jones(word+p)
                y = jones(inverse(word)+q)
                z = mul(x,y)
                assert x[:r] == ONE[:r] and x[r] == -eps*3*(1<<(r-2))
                assert z[:r+1] == ONE[:r+1] and z[r+1] == eps*6*(1<<(r-2))
            W = comm(comm(W,a),a)
        trefoil = jones([1,1,1,2])
        mirror = jones([-1,-1,-1,-2])
        figure = jones(p*2)
        assert mul(mul(trefoil,mirror),mul(figure,figure))[:5] == (1,0,0,0,-30)
        for word, v, sign in [([1,1,1,2], trefoil, -1), ([-1,-1,-1,-2], mirror, 1)]:
            assert mul(v,figure)[:4] == (1,0,0,6*sign)
            def at_minus_one(w):
                return sum(c*(-1 if e%2 else 1) for e,c in tl_jones(w).items())
            assert at_minus_one(word)*at_minus_one(p*2) == -15
        for d in range(1,32,2):
            assert abs(at_minus_one([1]*d+[2])) == d
        print("Cubic examples and odd determinant factors through 31 passed.")
        print("Both Jones calculations agree. Steps through order 9 passed.")


    def two_adic(x):
        def integer_val(z):
            return (z & -z).bit_length()-1
        assert x
        return integer_val(x.numerator)-integer_val(x.denominator)


    def weight(x):
        return min((i+2*two_adic(v) for i,v in enumerate(x) if v),default=10**6)


    def mod_two_order(x):
        assert all(v.denominator == 1 for v in x)
        return next(i for i,v in enumerate(x) if v.numerator%2)


    def check_matrices():
        P = comm(a,b)
        C = [[],P,P+P,comm(comm(P,a),b)]
        for _ in range(4,9):
            C.append(comm(C[-1],a))
        for k,c in enumerate(C[1:],1):
            R = rho(c)
            D = [minus(u,v) for u,v in zip(R,I)]
            if k == 3:
                assert [x[4:8] for x in D] == [
                    (-2,0,-1,1), (4,-2,4,-17), (-4,10,-26,41), (2,0,1,-1)]
            assert min(map(weight,D)) == 2*k
            assert all(mod_two_order(D[i]) == 2*k for i in (0,3))
            assert all(weight(D[i]) >= 2*k+1 for i in (1,2))
            if k >= 3:
                assert mod_two_order(D[2]) == 2*k+1
            assert minus(mul(R[0],R[3]),mul(R[1],R[2])) == ONE
        print("Initial matrix and commutator bounds checked through C_8.")
        return C


    def log_row(g,m):
        assert g[:2] == (1,0)
        r = divide(g[2:],E)
        assert weight(r) == mod_two_order(r) == m
        row = divide(logseries(g)[2:],E)
        assert weight(minus(row,r)) >= m+2
        for j,u in enumerate(row):
            if u:
                assert 2*two_adic(u) >= m-j+(j>m)
        assert two_adic(row[m]) == 0
        return row


    def det(rows):
        A = [list(r[:len(rows)]) for r in rows]
        d = Fraction(1)
        for i,row in enumerate(A):
            assert row[i] != 0
            d *= row[i]
            for other in A[i+1:]:
                scale = other[i]/row[i]
                for j in range(i,len(A)):
                    other[j] -= scale*row[j]
        return d


    def check_determinants(C):
        values = [jones(c+p) for c in C]
        full = jones(Z+p)
        rows = []
        sample = {3:3,5:-45,7:-27945,9:-396659835}
        for k in range(1,8):
            rows.append(log_row(values[k+1],2*k-2))
            g = divide(jones(Z+C[k]+p),mul(full,values[k]))
            rows.append(log_row(g,2*k-1))
        for n in range(2,16):
            d = det(rows[:n-1])
            assert d.denominator == 1 and d.numerator%2
            if n in sample:
                assert d == sample[n]
            print(f"N={n:2d}  det={d}")

    check_steps()
    check_determinants(check_matrices())


def pfaffian_and_unsigned():
    from itertools import product, combinations
    from math import comb
    from random import Random


    def choose(n, r):
        return comb(n, r) if n >= 0 else (-1)**r * comb(-n+r-1, r)


    def check_tensors(p):
        # A=A0*(1+h) at a primitive eighth root, through degree four.
        root = next(x for x in range(p) if pow(x, 4, p) == p-1)
        eq = (1, 0, 0, 0, 0)
        zero = (0,)*len(eq)

        def mono(k):
            return tuple(pow(root, k, p)*choose(k, r) % p for r in range(len(eq)))

        def scale(t, c):
            return tuple(c*x % p for x in t)

        def add(a, b):
            return tuple((x+y) % p for x, y in zip(a, b))

        def mul(a, b):
            return tuple(sum(a[j]*b[r-j] for j in range(r+1)) % p for r in range(len(eq)))

        delta = scale(add(mono(2), mono(-2)), -1)

        def crossing(e):
            a, b = mono(e), mono(-e)
            f = [zero]*16
            f[0] = f[15] = a
            f[5] = f[10] = b
            f[6] = add(a, scale(mono(2-e), -1))
            f[9] = add(a, scale(mono(-2-e), -1))
            assert add(add(mul(f[6], f[9]), scale(mul(b, b), -1)),
                       scale(mul(a, a), -1)) == delta
            flip = 6 if f[6][0] else 9
            g = [f[j ^ flip][0]*pow(f[flip][0], -1, p) % p for j in range(16)]
            assert g[0] == 1 and not any(g[j] for j in (5, 10, 15))
            assert (g[12]*g[3] + g[6]*g[9]) % p == 0
            assert all(t[0] or t == zero for t in f)
            return f

        gates = {s: crossing(s) for s in (-1, 1)}
        tested = 0
        for n in range(1, 6):
            for word in product((-1, 1), repeat=n):
                # Direct bracket. Every successive cup-cap adds one loop.
                direct = zero
                for choices in product((0, 1), repeat=n):
                    k = sum(choices)
                    term = mono(sum(e*(1-2*c) for e, c in zip(word, choices)))
                    for _ in range(k-1 if k else 1):
                        term = mul(term, delta)
                    direct = add(direct, term)
                # Cut the left closure strand and pin both ends to zero.
                expanded = zero
                for right in (0, 1):
                    for interior in product(range(4), repeat=n-1):
                        states = (right,) + interior + (right,)
                        entries = [scale(mono(2-4*right), -1)]
                        for i, e in enumerate(word):
                            j = states[i+1]
                            idx = 4*states[i] + (j % 2)*2 + j//2
                            entries.append(gates[e][idx])
                        if any(t[0] == 0 for t in entries):
                            continue
                        factor, base = eq, 1
                        for t in entries:
                            base = base*t[0] % p
                            factor = mul(factor, scale(t, pow(t[0], -1, p)))
                        expanded = add(expanded, scale(factor, base))
                assert expanded == direct
                tested += 1
        print(f"F_{p}  {tested} bracket expansions through degree 4")


    def sign(order):
        return (-1)**sum(x > y for x, y in combinations(order, 2))


    def pf(a):
        if not a:
            return 1
        return sum((-1)**(j+1)*a[0][j]*pf(
            [row[1:j]+row[j+1:] for row in a[1:j]+a[j+1:]])
            for j in range(1, len(a)) if a[0][j])


    def sub(a, indices):
        return [[a[i][j] for j in indices] for i in indices]


    def check_minors(p):
        rng = Random(190)
        checked = 0
        for size in (6, 8):
            for rank in range(0, size+1, 2):
                # M=U J U^T with independent columns, then permute vertices.
                u = [[int(i == j) if i < rank else rng.randrange(p)
                      for j in range(rank)] for i in range(size)]
                rng.shuffle(u)
                a = [[sum(x[i]*y[i+1]-x[i+1]*y[i] for i in range(0, rank, 2)) % p
                      for y in u] for x in u]
                block = next(b for b in combinations(range(size), rank) if pf(sub(a, b)) % p)
                block = list(block)
                for d in range(0, 5, 2):
                    for D in combinations(range(size), d):
                        free = [j for j in range(size) if j not in D]
                        ref = pf(sub(a, free)) % p
                        if size-rank > d:
                            assert ref == 0
                        else:
                            bordered = [row[:] + [int(i == j) for j in D]
                                        for i, row in enumerate(a)]
                            bordered += [[-int(i == j) for i in range(size)]+[0]*d for j in D]
                            perm = block + [j for j in range(size+d) if j not in block]
                            b = sub(bordered, perm)
                            # Eliminate the chosen block via skew Schur complements.
                            out = sign(perm)
                            for _ in range(rank//2):
                                k = next(k for k in range(1, len(b)-(size+d-rank)) if b[0][k] % p)
                                if k != 1:
                                    b[1], b[k] = b[k], b[1]
                                    for row in b:
                                        row[1], row[k] = row[k], row[1]
                                    out *= -1
                                out = out*b[0][1] % p
                                inv = pow(b[0][1], -1, p)
                                b = [[(b[i][j]+(b[1][i]*b[0][j]-b[0][i]*b[1][j])*inv) % p
                                      for j in range(2, len(b))] for i in range(2, len(b))]
                            pairorder = [z for k, x in enumerate(D) for z in (x, size+k)] + free
                            assert (sign(pairorder)*out*pf(b)) % p == ref
                        checked += 1
        print(f"F_{p}  {checked} signed Pfaffian minor checks")


    def components(n, edges, bits):
        labels = list(range(n))
        for (s, t), live in zip(edges, bits):
            if live:
                a, b = labels[s], labels[t]
                labels = [a if j == b else j for j in labels]
        return len(set(labels)), labels[0] == labels[1]


    def check_reduction(p, length):
        w = next(i for i in range(2, p) if (1+i+i*i) % p == 0)
        zeta = 1+w
        alpha, beta = pow(zeta,length,p), (1-pow(zeta,-length,p)) % p
        half = pow(2, -1, p)
        A = next(i for i in range(1, p) if pow(i, -4, p) == w)
        delta = (-A**2 - pow(A, -2, p)) % p
        assert delta**2 % p == 1
        qprime = (1-pow(w, -2, p)) % p
        delta_log = qprime*half % p
        a_log = -pow(4*w, -1, p)
        z_log = -pow(w, -1, p)  # logarithmic derivative of 1+z

        def network(tree, index, s, t, new):
            edges = [(s, t)]
            u, h, trees, forests = zeta, 0, 1, 1
            # Use s and t as variable endpoints. When extending in series
            # first rename the old t to a fresh vertex.
            for op in ("S" if tree else "P")*(length-1) + ("S"*length+"P"*length)*index:
                if op == "S":
                    edges = [(new if x == t else x, new if y == t else y) for x, y in edges]
                    edges.append((new, t))
                    new += 1
                    h = (h+(1-u)*(1-zeta)) % p
                    u, forests = u*zeta % p, forests+trees
                else:
                    edges.append((s, t))
                    u, trees = (1-(1-u)*(1-zeta)) % p, trees+forests
            assert (trees % 2, forests % 2) == (int(tree), int(not tree))
            assert u == ((alpha if tree else beta)+index*beta) % p
            return new, edges, h

        def bracket_extract(n, E):
            # Unnormalized alternating medial bracket and its t-derivative.
            # Divide out the prefactors at the end. Writhe cancels identically.
            m = len(E)
            value = deriv = trees = 0
            terms = {}
            for k in range(1, n+1):
                for j in range(m+1):
                    loops = 2*k-n+j-1
                    term = pow(A, 2*j-m, p)*pow(delta, loops, p) % p
                    terms[k, j] = term, term*((2*j-m)*a_log + loops*delta_log) % p
            for bits in product((0, 1), repeat=m):
                k, _ = components(n, E, bits)
                j = sum(bits)
                trees += (k == 1 and j == n-1)
                v, d = terms[k, j]
                value += v
                deriv += d
            assert trees % 2 == 1
            c = pow(A, -m, p)*pow(delta, -n-1, p)*pow(-pow(w, -1, p), m, p) % p
            assert value % p == c
            dc = c*(-m*a_log-(n+1)*delta_log+m*z_log)
            return (deriv-dc)*pow(c*qprime, -1, p) % p

        def prob(bits, values):
            v = 1
            for live, a in zip(bits, values):
                v = v*(a if live else 1-a) % p
            return v

        def lagrange(table):
            out = 0
            for x, y in table.items():
                for a in table:
                    if a != x:
                        y = y*(half-a)*pow(x-a, -1, p) % p
                out += y
            return out % p

        def recover(n, edges):
            # The first n-1 edges are the chosen spanning tree.
            m = len(edges)
            tab = {}
            for i in range(n):
                row = {}
                for j in range(m-n+2):
                    new, all_edges, correction = n, [], 0
                    for k, (s, t) in enumerate(edges):
                        tree = k < n-1
                        new, net, dh = network(tree, i if tree else j, s, t, new)
                        all_edges.extend(net)
                        correction += dh
                    u, v = (alpha+i*beta) % p, (beta+j*beta) % p
                    expected = sum(components(n, edges, bits)[0] *
                                   prob(bits, [u]*(n-1)+[v]*(m-n+1))
                                   for bits in product((0, 1), repeat=m)) % p
                    if len(all_edges) <= 14:
                        from_deriv = (bracket_extract(new, all_edges)-correction) % p
                        assert from_deriv == expected
                        row[v] = from_deriv
                    else:
                        row[v] = expected
                tab[u] = lagrange(row)
            return lagrange(tab)

        for n, E in [(2, [(0, 1)]), (2, [(0, 1)]*2),
                     (3, [(0, 2), (2, 1)]), (3, [(0, 2), (2, 1), (0, 1)])]:
            r = (1-2*(recover(n, E)-recover(n, E+[(0, 1)]))) % p
            direct = sum(components(n, E, bits)[1] for bits in product((0, 1), repeat=len(E)))
            assert r == direct*pow(half, len(E), p) % p
        print(f"F_{p}  L={length}, component identities, tree parity and interpolation passed")

    for prime in (97,193,241):
        check_tensors(prime)
        check_minors(prime)
        for length in (2,4):
            check_reduction(prime,length)


def signed_networks():
    from dataclasses import dataclass
    from fractions import Fraction
    from itertools import product


    @dataclass(frozen=True)
    class E:
        """a + b*w with w^2 + w + 1 = 0."""
        a: int | Fraction = 0
        b: int | Fraction = 0

        def __add__(self, other):
            t = as_e(other)
            return E(self.a + t.a, self.b + t.b)

        __radd__ = __add__

        def __neg__(self):
            return E(-self.a, -self.b)

        def __sub__(self, other):
            return self + (-other)

        def __rsub__(self, other):
            return (-self) + other

        def __mul__(self, other):
            t = as_e(other)
            x = self.b * t.b
            return E(self.a * t.a - x, self.a * t.b + self.b * t.a - x)

        __rmul__ = __mul__

        def bar(self):
            return E(self.a - self.b, -self.b)

        def norm(self):
            return self.a**2 - self.a*self.b + self.b**2

        def __truediv__(self, other):
            t = as_e(other)
            return self * t.bar() * Fraction(1, t.norm())

        def __pow__(self, k):
            if k < 0:
                return (E(1) / self)**(-k)
            out = E(1)
            for _ in range(k):
                out *= self
            return out

        def twice_real(self):
            return 2*self.a - self.b


    def as_e(x):
        return x if isinstance(x, E) else E(x)


    w = E(0, 1)
    zeta = 1 + w
    eta = 1 + 2*w                  # t*q'(t) at t=w
    u = -1 + 2*w
    half = E(Fraction(1, 2))


    def block(dual=False, lengths=(-3, 2, -6)):
        """A signed edge is +/-1. An internal node lists series/parallel children."""
        S, P = ('P', 'S') if dual else ('S', 'P')

        def chain(n):
            return S, (1 if n > 0 else -1,) * abs(n)

        a, b, c = map(chain, lengths)
        return S, ((P, (a, b)), c)


    T, F = block(), block(True)


    def assemble(n, networks):
        """Compile series/parallel expressions into an ordinary signed multigraph."""
        vertices = n
        edges = []

        def build(spec, x, y):
            nonlocal vertices
            if isinstance(spec, int):
                edges.append((x, y, spec))
            elif spec[0] == 'P':
                for child in spec[1]:
                    build(child, x, y)
            else:
                children = spec[1]
                for child in children[:-1]:
                    a = vertices
                    vertices += 1
                    build(child, x, a)
                    x = a
                build(children[-1], x, y)

        for x, y, spec in networks:
            build(spec, x, y)
        return vertices, edges


    def expanded(n, base, i, j):
        """Replace the first n-1 (tree) edges by T^i, the rest by F^j."""
        networks = [(x, y, ('S', (T,)*i) if index < n-1 else ('P', (F,)*j))
                    for index, (x, y) in enumerate(base)]
        return assemble(n, networks)


    def components(n, edges, bits):
        labels = list(range(n))
        for (x, y), live in zip(edges, bits):
            if live:
                a, b = labels[x], labels[y]
                labels = [a if c == b else c for c in labels]
        return len(set(labels)), labels[0] == labels[1]


    def block_stats(spec):
        """Exhaustive signed tree, separating forest, connection and internal sums."""
        n, edges = assemble(2, [(0, 1, spec)])
        endpoints = [e[:2] for e in edges]
        tree = forest = 0
        conn = inside = E()
        for bits in product((0, 1), repeat=len(edges)):
            k, joined = components(n, endpoints, bits)
            sign, mass = 1, E(1)
            for (_, _, sigma), live in zip(edges, bits):
                r = zeta if sigma == 1 else zeta.bar()
                mass *= r if live else 1-r
                if live:
                    sign *= sigma
            if k == 1 and sum(bits) == n-1:
                tree += sign
            if k == 2 and not joined and sum(bits) == n-2:
                forest += sign
            if joined:
                conn += mass
            inside += (k-2+int(joined))*mass
        return tree, forest, conn, inside


    def scaled_bracket(n, edges):
        """Return signed tree sum, B=A^(sum sigma)<D> and (2t d/dt)B at w.

        A state W has weight (A^2)^(sum_W sigma) delta^(2k(W)+|W|-n-1).
        Its value at w uses delta=-1. Its logarithmic derivative under
        2t d/dt uses (2t d/dt)log(delta)=eta and (2t d/dt)log(A^2)=-1.
        Counts of spanning trees are propagated independently by rejecting
        cycles and premature component closures.
        """
        last = {}
        for index, (x, y, _) in enumerate(edges):
            last[x] = last[y] = index
        assert len(last) == n
        constant = E((-1)**(n+1))
        table = {(): (1, constant, -(n+1)*eta*constant)}
        for index, (x, y, sign) in enumerate(edges):
            nxt = {}
            for groups, (count, weight, deriv) in table.items():
                parts = list(groups)
                for vertex in (x, y):
                    if not any(vertex in g for g in parts):
                        parts.append((vertex,))
                X, Y = [next(g for g in parts if vertex in g) for vertex in (x, y)]
                for live in (False, True):
                    fresh = parts[:]
                    trees = count
                    factor = E(1)
                    slope = E()
                    if live:
                        factor = -(zeta.bar() if sign > 0 else zeta)
                        slope = eta - sign
                        if X == Y:
                            trees = 0
                        else:
                            trees *= sign
                            fresh.remove(X)
                            fresh.remove(Y)
                            fresh.append(tuple(sorted(X+Y)))
                    kept = [tuple(v for v in g if last[v] > index) for g in fresh]
                    closed = kept.count(())
                    key = tuple(sorted(g for g in kept if g))
                    if closed != int(index == len(edges)-1):
                        trees = 0
                    slope += 2*closed*eta
                    a, b, c = nxt.get(key, (0, E(), E()))
                    nxt[key] = (a+trees, b+weight*factor,
                                c+(deriv+weight*slope)*factor)
            table = nxt
        assert list(table) == [()]
        return table[()]


    def recover_grid(n, base, i, j):
        a, b = n-1, len(base)-n+1
        v, edges = expanded(n, base, i, j)
        assert len(edges) == 11*(a*i+b*j)
        assert v == n+9*a*i+(i-1)*a+b*j
        tree, B, dB = scaled_bracket(v, edges)
        assert tree == (-1)**(b*j)
        signs = sum(e[2] for e in edges)
        assert B == (-1)**(v+1+len(edges))*w**((-signs) % 3)
        kappa = (dB/B + (v+1)*eta + 2*signs)/(2*eta)
        U, V = u**i, 1-u.bar()**j
        hT = i*(6+8*w) + i*(1-u) - 1 + U
        hF = j*(1+w)
        return U, V, kappa, kappa - a*hT - b*hF


    def at_half(data):
        assert len({x for x, _ in data}) == len(data)
        result = E()
        for x, y in data:
            for t, _ in data:
                if t != x:
                    y *= (half-t)/(x-t)
            result += y
        return result


    def direct(n, base, U, V):
        """Component and terminal connection polynomials of the original graph."""
        mean = joined = E()
        for bits in product((0, 1), repeat=len(base)):
            k, attached = components(n, base, bits)
            mass = E(1)
            for r, live in enumerate(bits):
                p = U if r < n-1 else V
                mass *= p if live else 1-p
            mean += k*mass
            if attached:
                joined += mass
        return mean, joined


    def interpolate(n, base):
        columns = []
        checked = 0
        for i in range(1, n+1):
            row = []
            for j in range(1, len(base)-n+3):
                U, V, _, value = recover_grid(n, base, i, j)
                assert value == direct(n, base, U, V)[0]
                row.append((V, value))
                checked += 1
            columns.append((U, at_half(row)))
        out = at_half(columns)
        assert out == direct(n, base, half, half)[0]
        return out, checked


    def main():
        assert u.norm() == 7 and zeta.bar() == 1-zeta
        assert block_stats(T) == (1, 0, u, 6+8*w)
        assert block_stats(F) == (0, -1, 1-u.bar(), 1+w)
        print('Both 11-edge signed blocks: all 4096 subset calculations passed.')

        # Matrices for the reduced rational word, acting on (tree, forest).
        def reduced(t, f):
            f -= 2*t
            t += f
            f -= 2*t
            return t, f

        assert tuple(y-x for x, y in zip((-3, 2, -6), (1, -2, -2))) == (4, -4, 4)
        assert (reduced(1, 0), reduced(0, 1)) == ((-1, 0), (1, -1))
        assert block_stats(block(False, (1, -2, -2)))[:2] == (-1, 0)
        assert block_stats(block(True, (1, -2, -2)))[:2] == (0, -1)
        print('Reduced word S^(-2) P S^(-2) has matrix -P^(-1).')

        tests = [(2, [(0, 1)]), (2, [(0, 1)]*2),
                 (3, [(0, 2), (2, 1)]), (3, [(0, 2), (2, 1), (0, 1)]),
                 (4, [(0, 2), (2, 3), (3, 1), (0, 1), (0, 3)])]
        total = 0
        for n, base in tests:
            x, c = interpolate(n, base)
            y, d = interpolate(n, base+[(0, 1)])
            total += c+d
            assert 1-2*(x-y) == direct(n, base, half, half)[1]
        print(f'{total} signed grid entries and {len(tests)} reliability reductions passed.')

        for k in range(1, 13):
            U, _, kappa, _ = recover_grid(2, [(0, 1)]*2, k, k)
            assert kappa == k*(9+7*w) + U+U.bar() - 7**k
            v = 11*k+1
            assert kappa.twice_real() - (v+1) == -2*(1-U).norm()
            if k == 1:
                assert kappa == -2+7*w
            assert (1-U).norm() > 0
        print('Two parallel edges: derivative real-part identity for k=1 through 12.')

    main()


def single_query():
    """Interpolation by centered digits for fair cofacial reliability."""
    from itertools import product
    from fractions import Fraction

    def components(n,edges,bits):
        v = list(range(n))
        for (s,t),live in zip(edges,bits):
            if live:
                a,b = v[s],v[t]
                v = [a if i == b else i for i in v]
        return len(set(v)),int(v[0]==v[1])

    def count(n,edges,pars):
        val = 0
        for bits in product([0,1],repeat=len(edges)):
            weight = 1
            for b,r in zip(bits,pars):
                weight *= r if b else 1-r
            val += weight*components(n,edges,bits)[0]
        return val

    for m in range(1,8):
        for n in range(2,m+2):
            b,c = n-1,m-n+1
            path = [0]+list(range(2,n))+[1]
            edges = list(zip(path, path[1:]))+[(0,1)]*c
            X = 2**(6*(m+1))
            value = count(n,edges+[(0,1)],[X]*b + [1-X**(b+1)]*c +
                          [1-X**((b+1)*(c+1))])
            evals = [Fraction(0),Fraction(0)]
            for k in range(2):
                for j in range(c+1):
                    for i in range(b+1):
                        digit = (value+X//2)%X-X//2
                        assert abs(digit) <= n*3**(m+1)
                        value = (value-digit)//X
                        for z in range(2):
                            evals[z] += Fraction(digit*z**k,2**(i+j))
            assert not value
            direct = sum(components(n,edges,t)[1] for t in product([0,1],repeat=m))
            assert 1-evals[1]+evals[0] == Fraction(direct,2**m)
    print("Single-query centered digits verified on 28 plane graph instances.")

if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled, without -O.")
    four_braids()
    three_braids()
    pfaffian_and_unsigned()
    signed_networks()
    single_query()
    print("All checks passed.")
