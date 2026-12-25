# Exact finite checks for "An arithmetic of Jones counterexamples".
# Run with python3 -IB checks.py. No data files or external packages are used.
# The first block is reproduced in full from jones-trial-21/check.py.
# Its H, R, X correspond to H_*, Q, Y in the paper.
if not __debug__:
    raise SystemExit("Assertions are required. Run python3 -IB checks.py.")

"""Exact Laurent bracket for a three-input tangle. Run with python3 -IB."""
from collections import defaultdict
from math import comb
from itertools import product

def add(*terms):
    d = defaultdict(int)
    for x in terms:
        for i,c in x.items():
            d[i] += c
    return {i:c for i,c in d.items() if c}

def shift(x,i=0,f=1):
    return {j+i:c*f for j,c in x.items()}

one = {0:1}
delta = {-2:-1,2:-1}
def times(x,y):
    return add(*(shift(x,i,c) for i,c in y.items()))

def divide(x,y):
    ans = {}
    k = max(y)
    while x:
        j = max(x)
        assert j-min(x) >= k-min(y)
        assert x[j] % y[k] == 0
        ans[j-k] = x[j]//y[k]
        x = add(x,shift(y,j-k,-ans[j-k]))
    return ans

def pair(caps):
    p = [None]*12
    for i,j in caps:
        p[i],p[j] = j,i
    assert None not in p
    return tuple(p)

top = pair([(i,i+1) for i in range(0,12,2)])
bottom = pair([(i,(i+1)%12) for i in range(1,12,2)])
def cup(p,i):
    j=i+1
    a,b = p[i],p[j]
    if a==j:
        return p,delta
    q=list(p)
    q[i],q[j],q[a],q[b]=j,i,b,a
    return tuple(q),one

def inv(w):
    return [-i for i in w[::-1]]

def cable(word):
    out=[]
    for i in word:
        j=5+2*abs(i)
        out.extend([k if i>0 else -k for k in (j,j-1,j+1,j)])
    return out

# 0-based strand positions, 1-based braid generators. Singles move left under pairs.
def setup():
    order=list(range(12))
    sh=[]
    for pos,label in enumerate([0,3,4,7,8]):
        j=order.index(label)
        while j>pos:
            sh.append(j)
            order[j-1],order[j]=order[j],order[j-1]
            j-=1
    assert order==[0,3,4,7,8,1,2,5,6,9,10,11]
    left,right=[1,1],[2,2]
    return sh+cable(left+right+inv(left)+inv(right))+inv(sh)

def move(v,i,mode):
    u={}
    for p,c in v.items():
        q,m=cup(p,abs(i)-1)
        d=times(c,m)
        if mode=='X':
            x,y=times(c,shift(delta,0,-1)),d
        else:
            s=1 if i>0 else -1
            x,y=shift(c,s),shift(d,-s)
        for a,b in ((p,x),(q,y)):
            u[a]=add(u.get(a,{}),b)
    return {p:c for p,c in u.items() if c}

def close(v):
    result={}
    for p,c in v.items():
        q=p
        for i in range(1,11,2):
            q,m=cup(q,i)
            c=times(c,m)
        assert q==bottom
        result=add(result,c)
    return result

def evaluate(w):
    v={top:one}
    for i in w:
        v=move(v,i,'braid')
    for bits in product(range(2),repeat=3):
        u=v
        for x,i in zip(bits,(1,5,9)):
            if x:
                u=move(u,i,'X')
        f=close(u)
        if bits==(0,0,0):
            assert f==one
        elif bits==(1,1,1):
            assert f
            return f
        else:
            assert not f

def vanishes(x,sign):
    # order at A^4=sign for a Laurent polynomial supported in one mod-4 class
    start=min(x)
    assert all((k-start)%4==0 for k in x)
    return next(h for h in range(len(x)+1) if sum(c*sign**((k-start)//4)*comb((k-start)//4,h) for k,c in x.items()))

def base():
    # Horizontal, vertical coordinates before rotation.
    def h(p,q):
        f,g=p
        r,s=q
        return times(f,r),add(times(f,s),times(g,r),times(delta,times(g,s)))
    def v(p,q):
        return h(p[::-1],q[::-1])[::-1]
    def reflect(p):
        return tuple({-i:c for i,c in x.items()} for x in p)
    crossing=({1:1},{-1:1})
    two=h(crossing,crossing)
    part=h(v(crossing,crossing),crossing)
    part=h(v(part,two),reflect(h(two,crossing)))
    t=v(part,two)
    assert add(t[0],times(delta,t[1]))=={-6:1}
    f,g=h(t,reflect(t))
    assert add(f,times(delta,g))==one
    return g

def vector(p):
    return [p.get(k,0) for k in range(min(p),max(p)+1,4)]

if __name__=='__main__':
    w=setup()
    assert len(w)==56
    h=evaluate(w)
    r=divide(h,add(one,shift(times(delta,delta),0,-1)))
    g=base()
    assert min(r)==-38 and vector(r)==[1,-4,5,-1,-7,13,-10,0,10,-12,6,1,-4,3,-1]
    assert min(g)==-26 and vector(g)==[2,-8,18,-30,36,-30,12,12,-30,36,-30,18,-8,2]
    print('crossings',len(w))
    for a,x,orders in [('H',h,(2,2)),('R',r,(2,2)),('g',g,(4,1))]:
        assert (vanishes(x,1),vanishes(x,-1))==orders
        print(a,'min',min(x),'max',max(x),'at +1,-1',orders)
        print(vector(x))
    from math import gcd
    k=g
    for l in range(1,21):
        assert gcd(*k.values())==2**l
        assert (vanishes(k,1),vanishes(k,-1))==(6*l-2,3*l-2)
        assert max(k)-min(k)==108*l-56
        k=times(r,times(k,g))
    print('Tangle recursions checked through 20 leaves.')

# End of the original verifier. Additional checks follow.
from itertools import accumulate, combinations, combinations_with_replacement
from math import gcd, isqrt


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def mobius_table(limit):
    """Use sum_{d|n} mu(d) = [n=1]."""
    mu = [0, 1]
    for n in range(2, limit + 1):
        mu.append(-sum(mu[d] for d in divisors(n) if d < n))
    return mu


def invert(b):
    """Recover prime multiplicities from an exact-cost table b."""
    assert b[0] == 1
    mu = mobius_table(len(b) - 1)
    psi, a = [0], [0]
    for n in range(1, len(b)):
        psi.append(n * b[n] - sum(psi[k] * b[n-k] for k in range(1, n)))
        ds = divisors(n)
        count, remainder = divmod(sum(mu[k] * psi[n//k] for k in ds), n)
        assert remainder == 0 and count >= 0
        a.append(count)
        assert psi[n] == sum(d * a[d] for d in ds)
    return a, psi


def euler_product(a, reciprocal=False):
    """Multiply the binomial expansions through degree len(a)-1."""
    limit = len(a) - 1
    b = [1] + [0] * limit
    for d, count in enumerate(a):
        if count == 0:
            continue
        # The jth term selects j factors of cost d, allowing repetition
        # only in F. Read from b and accumulate into a fresh list.
        out = b.copy()
        for j in range(1, limit // d + 1):
            coefficient = ((-1)**j * comb(count, j) if reciprocal
                           else comb(count + j - 1, j))
            for n in range(j * d, limit + 1):
                out[n] += coefficient * b[n - j * d]
        b = out
    return b


def primitive_balanced_words(n):
    # Of all rotations of a word, keep the strict minimum. A shorter
    # period gives a tie and eliminates every rotation.
    total = 0
    for ones in combinations(range(2 * n), n):
        word = tuple(k in ones for k in range(2 * n))
        total += all(word < word[k:] + word[:k] for k in range(1, 2 * n))
    return total


def check_arithmetic():
    for step in (1, 2, 7):
        a = [0] * (3 * step + 1)
        a[step], a[2 * step] = 2, 1
        b = euler_product(a)
        recovered, psi = invert(b)
        assert recovered == a
        assert b[::step] == [1, 2, 4, 6]
        assert psi[::step] == [0, 2 * step, 4 * step, 2 * step]

    catalan = [comb(2*n, n) // (n+1) for n in range(41)]
    direct = [0] + [primitive_balanced_words(n) for n in range(1, 8)]
    for step in (1, 3):
        b = [0] * (40 * step + 1)
        b[::step] = catalan
        a, psi = invert(b)
        assert a[:8 * step:step] == direct
        assert all(a[n] == 0 for n in range(len(b)) if n % step)
        for n in range(1, 41):
            assert 2 * psi[step * n] == step * comb(2*n, n)
        assert euler_product(a) == b
        signed = euler_product(a, reciprocal=True)
        for N, (H, M) in enumerate(zip(accumulate(b), accumulate(signed))):
            ell = N // step
            assert H == sum(catalan[:ell+1])
            assert M == 1 - sum(catalan[:ell])
    print("Euler inversion and the three-generator example passed.")
    print("Catalan coefficients and signed totals through index 40 passed.")
    print("Primitive balanced word counts for n = 1,...,7:", direct[1:])


def check_phase(costs, limit=40):
    """Enumerate square-free products by prime index, even at equal costs."""
    phases = ((1, 0), (0, -1), (-1, 0), (0, 1))
    real = [0] * (limit + 1)
    imag = [0] * (limit + 1)
    weights = []
    # Multiplicities >= 2 have weight zero. The empty choice contributes 1.
    for bits in product((0, 1), repeat=len(costs)):
        weight = sum(d * bit for d, bit in zip(costs, bits))
        if weight <= limit:
            weights.append(weight)
            x, y = phases[sum(bits) % 4]
            real[weight] += x
            imag[weight] += y
    totals = list(zip(accumulate(real), accumulate(imag)))
    energy = 0
    for N, (x, y) in enumerate(totals):
        norm = x*x + y*y
        energy += norm
        if N >= sum(costs):
            assert norm == 2**len(costs)
        diagonal = sum(max(N + 1 - 2*w, 0) for w in weights)
        differences = 0
        for j in range(N + 1):
            a, b = totals[j]
            c, d = totals[N-j]
            differences += (a-c)**2 + (b-d)**2
        assert 2 * energy == 2 * diagonal + differences, (costs, N)


def check_spectra():
    spectra = [costs for q in range(5)
               for costs in combinations_with_replacement(range(1, 6), q)]
    spectra.extend([(3, 3, 5, 6, 9, 9, 10, 11), (1, 2, 20, 20, 40, 41)])
    for costs in spectra:
        check_phase(costs)
        a = [costs.count(n) for n in range(41)]
        assert invert(euler_product(a))[0] == a
    print("Phase identity and inversion for", len(spectra), "spectra, N = 0,...,40.")


def span(poly):
    return max(poly) - min(poly)


def twist_leaf(j):
    """Stack 2j braid crossings in the (I,E) basis, with E^2 = delta E."""
    f, g = one, {}
    for _ in range(2 * j):
        cap = add(f, times(delta, g))
        f, g = shift(f, 1), add(shift(g, 1), shift(cap, -1))
    # Opposite orientations give writhe -2j, hence a factor A^(6j).
    f, g = shift(f, 6*j), shift(g, 6*j)
    assert f == {8*j: 1} and add(f, times(delta, g)) == one
    assert g == {8*j - 2 - 4*k: (-1)**k for k in range(2*j)}
    assert gcd(*g.values()) == 1 and span(g) == 8*j - 4
    assert (vanishes(g, 1), vanishes(g, -1)) == (1, 0)
    return g


def twists(h):
    return [v // gcd(v, 2) for v in range(h // 2 + 1, h + 1)]


def check_orders(limit=256):
    mu = mobius_table(limit)
    roots = 0
    for h in range(1, limit + 1):
        roots += sum(gcd(k, h) == 1 for k in range(1, h + 1))
        assert 2 * roots == 1 + sum(mu[k] * (h//k)**2 for k in range(1, h+1))
        js = twists(h)
        assert len(js) == (h + 1) // 2
        for d in range(1, h + 1):
            v = (h // d) * d
            assert 2*v > h and (2 * js[v - h//2 - 1]) % d == 0
        # Sum v plus a second copy of each odd v in the interval.
        def prefix(n):
            return n * (n + 1) // 2 + ((n + 1) // 2)**2
        assert 2 * sum(js) == prefix(h) - prefix(h // 2)
    print("Root counts, coverage and twist costs through h =", limit)


def check_tangles(Q, pair_leaf):
    assert span(Q) == 56 and gcd(*Q.values()) == 1
    assert span(pair_leaf) == 52
    leaves = {j: twist_leaf(j) for j in range(1, 21)}
    for h in range(1, 13):
        js = twists(h)
        s, S = len(js), 2 * sum(js)
        for p in (1, 2, 3):
            # Start with one pair leaf and join each further leaf in turn.
            G, cost = pair_leaf, 20
            more = [(pair_leaf, 20)] * (p-1) + [(leaves[j], 2*j) for j in js]
            for leaf, crossings in more:
                G = times(times(G, Q), leaf)
                cost += 56 + crossings
            assert cost == 76*p + 56*s + S - 56
            assert span(G) == 108*p + 52*s + 4*S - 56
            assert gcd(*G.values()) == 2**p
            assert vanishes(G, 1) == 6*p + 3*s - 2
            assert vanishes(G, -1) == 3*p + 2*s - 2
            for d in range(1, h + 1):
                # Reduction modulo A^(4d)-1 works also for negative exponents.
                remainder = [0] * (4*d)
                for exponent, coeff in G.items():
                    remainder[exponent % (4*d)] += coeff
                assert not any(remainder)
    print("Twist leaves for j = 1,...,20 and mixed trees for h <= 12, p = 1,2,3 passed.")


def check_budgets():
    # Test the two arithmetic bounds assuming the parallel's extreme
    # exponents as in the paper. These checks make no topological inference.
    for X in (10**6, 10**6 + 137, 10**7, 10**8 + 1):
        h, p = isqrt(X), X // 304
        js = twists(h)
        s, S = len(js), 2 * sum(js)
        m = (X - 76*p - 56*s - S) // 8
        assert m > 0
        u = 2*m
        joins = p + s - 1
        diagram = 20*p + S + 56*joins + 4*u
        span_G = 52*p + sum(8*j - 4 for j in js) + 56*joins
        span_W = 8*u + 4*(u + 2) - 4  # s_A + s_B = u + 2
        lower = 27*p + 13*s + S + 6*m - 13
        assert 4*lower == span_G + span_W
        assert diagram == 76*p + 56*s + S - 56 + 8*m
        assert 4*lower >= 3*X - 120*p - 116*s + S - 76 > 2*X
        assert lower <= diagram <= X
        print("X =", X, "h =", h, "p =", p, "m =", m, "bounds =", (lower, diagram))


if __name__ == '__main__':
    check_arithmetic()
    check_spectra()
    check_orders()
    check_tangles(r, g)  # Polynomials computed by the original block above.
    check_budgets()


def check_parity_example(limit=60):
    """Check both abstract models with identical leading pole coefficient."""
    odd = [0] + [(2 << n)//n if n % 2 else 0 for n in range(1, limit+1)]
    necklaces = invert([2**j for j in range(limit+1)])[0]
    quaternary = invert([4**j for j in range(limit//2+1)])[0]
    balanced = odd.copy()
    for n in range(1, limit+1):
        balanced[n] += (n == 1) - necklaces[n]
        if n % 2 == 0:
            assert quaternary[n//2] >= 2*necklaces[n]
            balanced[n] += quaternary[n//2]
        assert balanced[n] >= 0
    b, o = euler_product(balanced), euler_product(odd)
    # F_o = (1+2z)(1-z) F_b
    for n in range(1, limit+1):
        assert o[n] == b[n] + b[n-1] - (2*b[n-2] if n >= 2 else 0)
    print("Both parity models agree with the rational factor through degree", limit)


if __name__ == '__main__':
    check_parity_example()
