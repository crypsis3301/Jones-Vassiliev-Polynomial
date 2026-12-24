"""Exact arithmetic and small finite checks for the Trial 17 arguments."""
from fractions import Fraction as F
from functools import lru_cache
from collections import Counter
from math import comb, lcm, gcd
from itertools import product


def catalan(m):
    return comb(2*m, m) // (m+1)


def check_count():
    # Compute Q in two independent ways, as in genus.md and genus-review.md.
    n = 100
    v = [1]
    d = [0, 2, 2] + [6*catalan(m)//(m+2) for m in range(1, n)]
    for i in range(1, n):
        v.append(-sum(d[j]*v[i-j] for j in range(1, i+1)))
    q = [2*(-1)**(k-1)-v[k-1] for k in range(5, n+1)]
    assert q[:8] == [1, 0, 4, 6, 24, 66, 214, 676]
    r = F(1)
    a = {-3: 0, -2: 0, -1: 0}
    for i in range(n+1):
        a[i] = (r+{0:-1,1:-10,2:2}.get(i,0)
                -24*a[i-1]-12*a[i-2]-2*a[i-3])/16
        r *= F(4*i-6, i+1)
        if i >= 5:
            assert a[i]-2*(-1)**i == q[i-5] >= 0
    w,z,b,c = map(F, ("0.257","0.805","0.72","0.21"))
    H = 1+w*(1+b+c)
    U = 1+w*(1+b+c)**2
    assert b-w*H*(U-(1-z)*w*(1+b)) > F(".00060")
    assert c-w*(U*(U-H)-(1-z)*H*w*(1+b)*b) > F(".00182")
    head = sum(count*w**k for k, count in enumerate(q, 5))
    rem = U-1+b+c-2*sum(catalan(k)*w**k*z**(k-1) for k in range(1,n-2))
    L = head+3*w**3*rem/n
    assert L > head and L < F("0.002939303")
    for base,u in [(F("9.95"),1),(F("9.90"),F(3,4)),
                   (F("9.85"),F(1,2)),(F("9.80"),F(1,4))]:
        x = 1/base
        assert z*z >= 1-6*(x/w)**3
        R = x**2/(1-2*x)
        O = 2*x*R/(1+x)
        E = R-O
        D = 2*x+2*O-2*x**3*(1-u*u)
        J = 4*x**3*(1-u)+2*x**3*(1-u*u)
        P = L-D**4*w
        X = (w-2*x-4*R+J-P)/2
        Y = X+P
        assert min(X,P) > 0 and Y+2*O < 1 and D < w
        def sequences(j):
            A, t = Y+j*O, j*E
            return 1/(1-A)+t/(1-A)**2-1-A-t
        gap = X-sequences(2)-2*x/(1-x)*(Y+sequences(1))
        assert gap > F(".00011")
        print(f"base {float(base):.2f}   u {float(u):.2f}   slack {float(gap):.10f}")


@lru_cache(None)
def trees(n):
    if not n:
        return (None,)
    return tuple((l, r) for j in range(n)
                 for l in trees(j) for r in trees(n-1-j))


def test_tree(tree):
    # Paths in the tree label vertices uniquely, including equal subtrees.
    walk = [('S', '')]
    marks = set()
    def eligible(t):
        return not t or not t[1] or not t[1][1]
    def traverse(t, parent):
        left, right = t
        if right and (not left or not left[1]) and all(map(eligible, right)):
            marks.add(parent+"1")
        for direction, child in enumerate(t):
            if child is None:
                walk.append(('S', parent))
            else:
                name = parent+str(direction)
                walk.append(('E', name))
                traverse(child, name)
                walk.append(('E', parent))
    traverse(tree, "")
    while True:
        symbols = ''.join(x for x, _ in walk)
        i = (symbols+symbols[:3]).find("SEEE")
        if i == -1:
            break
        walk = walk[i:] + walk[:i]
        assert walk[3][1] not in marks
        walk = walk[3:]
    return [sum(len(name)%2 == color for name in marks) for color in (0,1)]


def check_trees():
    total = 0
    for n in range(1, 11):
        assert len(trees(n)) == catalan(n)
        hist = Counter(k for tree in trees(n) for k in test_tree(tree))
        total += len(trees(n))
    assert total == 23713
    assert tuple(hist[i] for i in range(6)) == (2885,12058,13259,4866,519,5)
    print("ordered trees checked", total)


def check_examples():
    # Realization examples in explore.md, not examples of Jones units.
    prod = 1
    for i in range(8):
        k = prod
        assert k%3 == 1
        value = 1+9*k
        assert gcd(prod, value) == 1
        prod *= value
    for k in range(1, 201):
        M = lcm(*range(1,k+1))
        L = lcm(*range(1,2*k+1))
        assert (M*comb(2*k,k))%L == 0
    # The determinant argument with later groups contributing earlier rows.
    def det(m):
        if not m:
            return 1
        return sum((-1)**i * u * det([r[:i]+r[i+1:] for r in m[1:]])
                   for i,u in enumerate(m[0]))
    for size in range(1, 7):
        def row(j, k):
            if k < j:
                return [0]*size
            if k == j:
                return [(j == i)+2 for i in range(size)]
            return [(j+2*k+i*i)%7 for i in range(size)]
        mixed = 0
        for masks in product((0,1), repeat=size):
            matrix = [[sum(masks[k]*row(j,k)[i] for k in range(size))
                       for i in range(size)] for j in range(size)]
            mixed += (-1)**(size-sum(masks))*det(matrix)
        assert mixed == det([row(j,j) for j in range(size)]) == 1+2*size
    print("coprime examples, least common multiples and determinant checks passed")


if __name__ == "__main__":
    check_count()
    check_trees()
    check_examples()
