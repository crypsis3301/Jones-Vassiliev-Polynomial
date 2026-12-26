"""Compare the TeX table and multiplier with the planar trace. Standard library only."""
import ast
import math
import re
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise SystemExit("Enable assertions.")

root = Path(__file__).resolve().parent
tex = (root / "third-color.tex").read_text()
calculation = run_path(str(root / "ladder-review.py"))
assert calculation["writhe"]() == -3 and calculation["single"](3) == {}
f = calculation["single"](1)
assert all(i % 2 == 0 for i in f)
W = {i // 2 - 5: -a for i, a in f.items()}
assert (min(W), max(W)) == (-19, 18)
table = tex.split(r"\begin{center}\small\ttfamily", 1)[1].split(r"\end{center}", 1)[0]
assert [int(v) for v in re.findall(r"-?\d+", table)] == [W.get(i, 0) for i in range(-19, 19)]
assert sum(W.values()) == 1 and sum(i*a for i, a in W.items()) == 0
d0, d1, d2 = [sum((-a if i % 2 else a)*i**j for i, a in W.items()) for j in range(3)]
assert (d0, d1, d2) == (1, 134112, 1085664)
CW = d1*d1 - d0*d2
assert CW == 17984942880
for j in range(9, 9 + 288, 12):
    d = (j - 3) // 2
    assert d*CW % 288 == 0 and 24*j*(3*j+1) % 288 == 0
for letter in ("X", "Y"):
    line = tex.split(letter + "&=", 1)[1].split(")", 1)[0] + ")"
    assert list(ast.literal_eval(line)) == calculation[letter.lower()]
print("Braid inputs, W, moments and curvature divisibilities verified.")

# Repeat the planar trace with one extra Taylor coefficient. Only the
# arithmetic changes. In particular the stripped factor has value one.
def add(p, q):
    return tuple(a + b for a, b in zip(p, q))

def power(p, e, sign=1):
    c = [1]
    for j in range(1, 5):
        c.append(c[-1]*(e-j+1)//j)
    return tuple(sign * sum(p[i-j]*c[j] for j in range(i+1)) for i in range(5))

planar = calculation["planar"]
planar.__globals__.update(zero=(0,)*5, unit=(1, 0, 0, 0, 0), add=add, power=power)
for m in range(1, 4):
    for s in range(3*m, m, -2):
        coeff = planar(m, s)
        expected = -96*m*(m-1)*(m+4) if s == m+2 else 0
        assert coeff[:4] == (0, 0, 0, expected)
        if (m, s) == (2, 6):
            assert coeff[4] == 7168
        print("m, s, stripped coefficients", m, s, coeff)

for m in range(301):
    assert -1152*math.comb(m, 2) - 576*math.comb(m, 3) == -96*m*(m-1)*(m+4)
print("Cumulant formula cross-check for m = 0,...,300 passed.")
