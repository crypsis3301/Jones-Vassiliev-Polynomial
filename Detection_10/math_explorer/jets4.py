"""Construct signed four-braid words with prescribed Jones jets at q=1.

A recipe stores products of powers of left-nested commutators. Never expand
their possibly huge powers during synthesis. Jets are lists of matrix
coefficients over Z in increasing degree, starting with the constant.
"""
from collections import Counter
from functools import lru_cache
from .compatibility import inverse, comm, cycles, verify

CLOSER = (1, 2, -3)


def band(i):
    if i not in (0, 1, 2):
        raise ValueError("Expected a star index 0, 1 or 2")
    g = list(range(i+1, 1, -1))
    return g+[1, 1]+inverse(g)


def expand(indices):
    """Expand one iterated commutator, intended only for small examples."""
    word = band(indices[0])
    for i in indices[1:]:
        word = comm(word, band(i))
    return word


def perm_product(s, t):
    return tuple(s[j] for j in t)


def letter(i):
    p = list(range(4))
    p[0], p[i+1] = p[i+1], p[0]
    return tuple(p)


def leading(seq):
    terms = {letter(seq[0]): 1}
    for i in seq[1:]:
        u = letter(i)
        new = Counter()
        for s, v in terms.items():
            new[perm_product(s,u)] += v
            new[perm_product(u,s)] -= v
        terms = {s: v for s, v in new.items() if v}
    p = (1,2,3,0)
    val = sum(v*(1 << (len(cycles(perm_product(s,p)))-1)) for s, v in terms.items())
    return (-1)**len(seq) * val, terms


def path(d):
    if d < 2:
        raise ValueError("First adjustable degree is two")
    return ((0,1,2,1,0)+(2,0)*d)[:d]


def check_cycle():
    def reduced(d):
        return {k:v%4 for k,v in leading(path(d))[1].items() if v%4}
    verify(reduced(7)==reduced(9), "two-step recurrence modulo 4")
    values = [leading(path(d))[0] for d in range(2,10)]
    verify(values[0]==3 and all(v%6==0 and v%4==2 for v in values[1:]),
           "leading values")
    return values


def extended(a, b):
    if not b:
        return abs(a), 1 if a>0 else -1, 0
    g, u, v = extended(b, a%b)
    return g, v, u-(a//b)*v


def shifts(d):
    seq = path(d)
    first = leading(seq)[0]
    sequences = [(seq, first)]
    if d > 4:
        start = 3 if d%2 else 4
        alt = path(start)+(path(start)[-1],)*(d-start)
        sequences.append((alt, leading(alt)[0]))
    return sequences


def identity(n):
    return tuple(int(i==j) for i in range(n) for j in range(n))


def multiply(a, b, n):
    """Multiply two truncated polynomial matrices."""
    out = [[0]*(n*n) for _ in a]
    for r, left in enumerate(a):
        for i, x in enumerate(left):
            if not x:
                continue
            row, k = divmod(i, n)
            for s in range(len(a)-r):
                target, right = out[r+s], b[s]
                for j in range(n):
                    target[n*row+j] += x*right[n*k+j]
    return tuple(map(tuple,out))


def one(n, d):
    return (identity(n),) + ((0,)*(n*n),)*d


def power(a, z, n, order=1):
    """Binomial expansion of (1+N)^z when N starts at the stated order."""
    unit = one(n, len(a)-1)
    verify(a[:order]==unit[:order], "lower coefficients of pure power")
    b = ((0,)*(n*n),)+a[1:]
    out = list(map(list,unit))
    coef, term = 1, unit
    for i in range(1,(len(a)-1)//order+1):
        coef = coef*(z-i+1)//i
        if coef==0:
            break
        term = multiply(term,b,n)
        for r in range(i*order,len(a)):
            for j,v in enumerate(term[r]):
                out[r][j] += coef*v
    return tuple(map(tuple,out))


def action(letter_index, n, d):
    """Row differences f_i-f_{i+1}. Fold sigma_3=sigma_1 for n=2."""
    i = (abs(letter_index)-1) % n
    plus = letter_index>0
    q = [1,1]+[0]*(d-1) if plus else [(-1)**j for j in range(d+1)]
    out = list(map(list,one(n,d)))
    for r in range(d+1):
        out[r][i*n+i] = -q[r]
        if i:
            out[r][(i-1)*n+i] = q[r] if plus else int(not r)
        if i+1 < n:
            out[r][(i+1)*n+i] = int(not r) if plus else q[r]
    return tuple(map(tuple,out))


def evaluate(word, n, d):
    out = one(n,d)
    for i in word:
        out = multiply(out, action(i,n,d), n)
    return out


def jones(blocks, d):
    """Writhe one. Sum the three block traces with their quantum weights."""
    def tr(n):
        return [sum(a[::n+1]) for a in blocks[n]]
    def mul(a,b):
        return [sum(a[j]*b[i-j] for j in range(i+1)) for i in range(d+1)]
    # delta^2=q+2+q^-1
    sq = [4,0]+[(-1)**i for i in range(2,d+1)]
    high = [x-3*y+int(i==0) for i,(x,y) in enumerate(zip(mul(sq,sq),sq))]
    middle = mul([3]+sq[1:],tr(3))
    raw = [sum(z) for z in zip(high,middle,tr(2))]
    out = []
    for i,v in enumerate(raw):
        num = v+(raw[i-1]-out[i-1] if i else 0)
        verify(num%2==0, "reduced integral trace")
        out.append(num//2)
    return out


def synthesize(target):
    """Return a factored braid or the first incompatible integer digit."""
    if not isinstance(target,list) or not target or any(type(v) is not int for v in target):
        raise ValueError("Expected a nonempty array of integer Taylor coefficients")
    d = len(target)-1
    for i,v in enumerate(target[:2]):
        if v != 1-i:
            return {"status":"impossible", "degree":i, "required":1-i}
    blocks = {n:evaluate(CLOSER,n,d) for n in (2,3)}
    current = jones(blocks,d)
    recipe = []
    @lru_cache(None)
    def build(seq,n):
        if len(seq)==1:
            return evaluate(band(seq[0]),n,d)
        a = build(seq[:-1],n)
        b = build(seq[-1:],n)
        ab = multiply(a,b,n)
        c = multiply(ab,power(a,-1,n,len(seq)-1),n)
        return multiply(c,power(b,-1,n),n)
    for k in range(2,d+1):
        delta = target[k]-current[k]
        unit = 3 if k==2 else 6
        if delta % unit:
            return {"status":"impossible", "degree":k, "modulus":unit,
                    "required_residue":current[k]%unit, "given":target[k]}
        if not delta:
            continue
        options = shifts(k)
        a, b = options[0][1], options[1][1] if len(options)>1 else 0
        g, u, v = extended(a,b)
        verify(g==unit,"sharp step")
        for (seq, value), scale in zip(options,(u,v)):
            z = scale*(delta//g)
            if not z:
                continue
            recipe.append({"commutator":list(seq), "power":z, "step":value})
            for n in blocks:
                diff = power(build(seq,n),z,n,k)
                blocks[n] = multiply(blocks[n],diff,n)
        current = jones(blocks,d)
        verify(current[:k+1]==target[:k+1], "realization")
    return {"status":"realized","closer":list(CLOSER),"right_factors":recipe,
            "coefficients":current}
