"""Internal powers of the five-strand pure block, separate from disk twists."""
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise SystemExit("Run with assertions enabled")
f = run_path(str(Path(__file__).with_name("fresh.py")))
T, u, inv = f["T"], f["u"], f["inv"]
exact, add = f["exact"], f["add"]

# The five crossingless states with exactly one free end on five strands.
states = {(-1, 2, 1, 4, 3), (-1, 4, 3, 2, 1), (1, 0, -1, 4, 3),
          (1, 0, 3, 2, -1), (3, 2, 1, 0, -1)}
for s in sorted(states):
    result = {}
    # exact() omits the factor A^(8*n) of T^n.
    for n, shift, sign in [(2, 16, 1), (1, 8, -1), (1, 0, -1), (0, -8, 1)]:
        for (t, k), c in exact({(s, 0): 1}, T*n).items():
            assert t in states
            add(result, (t, k+shift), c*sign)
    assert not result
print("Five states passed: T^2-(1+A^-8)T+A^-8=0")
v = f["pair"](5, 4)
assert exact({(v, 0): 1}, f["B"]) == {(v, -4): 1}
# Thus the three-through term vanishes for every integer power.
# Writhe -4n supplies A^(12*n). Normalized eigenvalues A^12 and A^4
# both become -1 when t=A^-4=-1. The signed values at n=0,1 fix
# the full sequence. Check additional negative and positive powers.
for n in range(-3, 4):
    b = u + (T if n >= 0 else inv(T))*abs(n) + inv(u)
    assert f["writhe"](b) == -4*n
    terms = f["exact_trace"](b)
    assert all((k+20*n) % 4 == 0 for k in terms)
    value = sum((-1)**(((k+20*n)//4) % 2)*c for k, c in terms.items())
    print(n, value)
    assert value == (-1)**(n % 2)*(1-294*n)
