"""Check the disk contraction directly in TL4 at rational samples."""
from fractions import Fraction
from sys import argv

u = Fraction(argv[1] if len(argv) > 1 else 2)
d = -u**2 - u**-2
D = d**2 - 1
Q = u**-8


def pairing(*pairs):
    return tuple(sorted(tuple(sorted(p)) for p in pairs))


def glue(top, bottom, close=False):
    blocks = [set((i,)) for i in range(8 if close else 12)]
    for edges, shift in ((top, 0), (bottom, 0 if close else 4)):
        for x, y in edges:
            a = next(b for b in blocks if x + shift in b)
            b = next(b for b in blocks if y + shift in b)
            if a != b:
                a.update(b)
                blocks.remove(b)
    exterior = [sorted(x if x < 4 else x - 4 for x in b
                       if x < 4 or x >= 8) for b in blocks]
    if close:
        return d**(len(blocks)-1)
    return pairing(*(x for x in exterior if x)), d**exterior.count([])


def product(*factors):
    ans = factors[0]
    for f in factors[1:]:
        out = {}
        for a, v in ans.items():
            for b, w in f.items():
                key, loops = glue(a, b)
                out[key] = out.get(key, 0) + v*w*loops
        ans = {key: value for key, value in out.items() if value != 0}
    return ans


def linear(*terms):
    ans = {}
    for coeff, f in terms:
        for key, v in f.items():
            ans[key] = ans.get(key, 0) + coeff*v
    return ans


def disk(f):
    # Join (1,2) above and below the box and the outermost legs vertically.
    arcs = pairing((1, 2), (5, 6), (0, 4), (3, 7))
    return sum(v*glue(k, arcs, True) for k, v in f.items())


I = {pairing(*((i, i+4) for i in range(4))): 1}
E = [{pairing((j, j+1), (j+4, j+5),
              *((i, i+4) for i in range(4) if i not in (j, j+1))): 1}
     for j in range(3)]
R = [linear((u, I), (1/u, e)) for e in E]
swap = product(R[1], R[0], R[2], R[1])
L, H = [linear((1/d, E[j])) for j in (0, 2)]
F, G = [linear((1, I), (-1, x)) for x in (L, H)]
P = product(F, G)
nested = {pairing((0, 3), (1, 2), (4, 7), (5, 6)): 1/D}
vacuum = product(P, nested, P)
# Construct f4 directly by Jones-Wenzl recurrence.
f3 = linear((1, F), (-d/D, product(F, E[1], F)))
f4 = linear((1, f3), (-D/(d**3-2*d), product(f3, E[2], f3)))
middle = linear((1, P), (-1, vacuum), (-1, f4))
for name, block, predicted in [
        ("total", I, 1), ("00", product(L, H), 1/d**2),
        ("20", product(F, H), D/d**2), ("02", product(L, G), D/d**2),
        ("22/0", vacuum, Q*D/d**2), ("22/2", middle, -(1+Q)*D/d**2),
        ("22/4", f4, 0)]:
    actual = disk(product(swap, block))
    assert actual == predicted
    print(name, actual)
