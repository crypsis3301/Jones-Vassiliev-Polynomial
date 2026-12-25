"""Replay the finite calculations of Trial 25 with the Python standard library."""
from hashlib import sha256
from math import comb, factorial
from pathlib import Path
from subprocess import run
import sys

if not __debug__:
    raise RuntimeError("Run without -O so assertions are checked")
root = Path(__file__).resolve().parent
assert sha256((root / "BASELINE.md").read_bytes()).hexdigest() == (
    "22b0e335529b8d31743c6af3d7a068b5b6a1b77237440ab1ef967ed06b408619"
)
for script in ("01/verify.py", "02/adversary.py", "03/adversary.py", "03/verify.py", "03/synthesis.py"):
    path = root / script
    print(script, flush=True)
    run([sys.executable, "-IB", path.name], cwd=path.parent, check=True)

# F1 annular diagram budget.
h = 30*100 + 30*90 + 9
r = 31*10
C = 12*h + 4 + 4*r
N = r//2 + 2
B = C + 2*(N-1)*comb(N-1, 2)*(C+1)
assert r % 4 == 2 and r+3 > 3*58 and 10**15 > B
print("F1 upper bound for the iterated cable", B)

# F2 at the five-strand block, and its later sharpening.
n, length, h = 5, 242, 2
d = 1 + comb(2*n, n)//(n+1)
q, p = comb(d, 2), 6*length
C = 6*h + q*p
base = 4*C + comb(d-1, 2)*(8*(d-1)*C + 2 + 4*q*p)
original = factorial(d-1)*base
sharper = (d-1)*(d-2)*base
assert sharper == 660966496714692 and sharper < original < 10**63
print("F2 original bound", original)
print("F2 improved bound", sharper)

# Round 3 synthesis. Check the two color rows, using the prescribed
# action on the triples. Existence of the words is a separate proof.
def propagate(colors):
    slopes = [2, 3, 2, 3, 2, 3]
    g = [4]*2 + [1]*6
    for letter in g + [2, 3]*6 + [-j for j in g[::-1]]:
        i = abs(letter)-1
        a, b = slopes[i:i+2]
        x, y = colors[i:i+2]
        if letter > 0:
            colors[i:i+2] = ((1-a)*x + a*y) % 5, x
        else:
            colors[i:i+2] = y, (y + pow(b, -1, 5)*(x-y)) % 5
        slopes[i:i+2] = b, a
    return colors

rows = [propagate([a, a, b, b, 0, 0]) for a, b in [(1, 0), (0, 1)]]
assert rows == [[1, 1, 2, 1, 4, 0], [2, 3, 0, 0, 1, 0]]
bottom = [[(x[i]-x[(i+1)%6]) % 5 for i in (1, 3, 5)] for x in rows]
assert bottom == [[4, 2, 4], [3, 4, 3]]
print("Mixed triple bottom differences", bottom)
print("All finite calculations passed.")
