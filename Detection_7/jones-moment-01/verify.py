"""Checks for Bounds for the Jones phase moment. Run python3 -IB verify.py."""
from fractions import Fraction as F
from itertools import combinations_with_replacement, product
from pathlib import Path
import runpy

if not __debug__:
    raise SystemExit("Please enable assertions.")
tree = runpy.run_path(str(Path(__file__).with_name("tree.py")))


def certificate(d, w, z, M, fox):
    d, w, z = map(F, (d, w, z))
    f = 2/((d-1)*w)
    h, s = 1-f, f/2
    B, C = 1-F(3, 4)*f*f, 1-f*f
    # The 2x2 symmetric block, after subtracting from z^2 I.
    a, b = z*z-h, z*z-s*(B+C)
    det = a*b-h*f*B*B
    assert 0 < f < 1 and min(a,b,det) > 0
    assert z*z > s*(B-C)
    print("Base", d, "symmetric block determinant", float(det))
    assert list(tree["template_counts"](6)) == [1, 0]
    # Verify exact gaps returned by the tree recurrence before decimal display.
    P, X, gap, unfiltered = tree['check'](d, w, z, M, details=True)
    assert X > 0 and P > 0 and gap > 0
    if fox:
        assert gap > F(1,10**6) and unfiltered < -F(245,10**7)
    else:
        assert unfiltered > F(19,10**7)


def moment_test(costs, weights, limit=28):
    # For each choice of a square-free product, accumulate its pair
    # (real, imaginary) and independently the two positive counts.
    phase = [(1,0), (0,-1), (-1,0), (0,1)]
    x = [F(0)]*(limit+1)
    y = [F(0)]*(limit+1)
    q = [F(0)]*(limit+1)
    p = [F(0)]*(limit+1)
    for bits in product((0,1), repeat=len(costs)):
        cost = sum(d*flag for d,flag in zip(costs,bits))
        wt = F(1)
        for flag, val in zip(bits,weights):
            if flag:
                wt *= val
        if cost <= limit:
            a,b = phase[sum(bits)%4]
            x[cost] += a*wt
            y[cost] += b*wt
        if 2*cost <= limit:
            q[2*cost] += wt**2
        for d,u,flag in zip(costs,weights,bits):
            if not flag and 2*cost+d <= limit:
                p[2*cost+d] += d*u*wt**2
    for seq in (x,y,q,p,q,p):
        for j in range(1,limit+1):
            seq[j] += seq[j-1]
    norm = F(0)
    for n in range(limit+1):
        norm += x[n]**2+y[n]**2
        assert q[n] == sum(x[j]*x[n-j]+y[j]*y[n-j] for j in range(n+1))
        assert p[n] == sum(j*(x[j]*y[n-j]-y[j]*x[n-j]) for j in range(n+1))
        mass = sum(u for d,u in zip(costs,weights) if d<=n)
        assert p[n] >= n*mass and q[n] >= n+1
        assert n*n*norm**2 >= n*n*q[n]**2+4*p[n]**2
        assert norm**2 >= (n+1)**2+4*mass**2


if __name__ == "__main__":
    count = 0
    for length in range(5):
        for costs in combinations_with_replacement((1,2,3,6,9),length):
            moment_test(costs,[F(1)]*length)
            moment_test(costs,[F((j*3+1)%5,4) for j in range(length)])
            count += 2
    print("Exact convolution, marked coefficient and joint inequality:", count,
          "lists with unit or rational weights, all budgets 0 to 28.")
    certificate('9.459', '.27169', '.61517', 225, False)
    certificate('9.456', '.27172', '.61494', 290, True)
    print("All checks passed.")
