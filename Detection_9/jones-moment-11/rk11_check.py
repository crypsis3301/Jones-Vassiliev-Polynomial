"""Check the positive-word factorization and determinant estimate in rank-review.md.
Run python3 -IB jones-moment-11/rk11_check.py from the workspace root.
"""
from itertools import product
from pathlib import Path
from runpy import run_path


def check():
    word = run_path(str(Path(__file__).with_name("dep11_check.py")))
    R, L = word["R"], word["L"]
    fixed = (L, R, R, R)
    count = 0
    for k, n, max_m in [(2, 2, 16), (4, 4, 14), (8, 6, 11), (16, 7, 9)]:
        v_list = word["candidates"](word["elkasapy"](n))
        for v in v_list:
            w = word["comm"](word["node"](1, k), v)
            mid = None
            for m in range(8, max_m + 1):
                distinct = set()
                for u in product((R, L), repeat=m-8):
                    g = [(z, 1) for z in fixed + u + (L,)*4]
                    (_, x, _, y), _, _ = word["invariant"](g + w + word["inv"](g))
                    positive = tuple(z for z, a in word["subtract"](x, y) for _ in range(a))
                    suffix = tuple(3-z for z in reversed(u)) + (L, L, R)
                    if mid is None:
                        mid = positive[len(fixed):-len(suffix)]
                    assert positive == fixed + u + mid + suffix
                    a, b, c, d = 1, 0, 0, 1
                    for z in u:
                        if z == L:
                            a, c = a+b, c+d
                        else:
                            b, d = a+b, c+d
                    assert (a+b, c+d) not in distinct
                    distinct.add((a+b, c+d))
                    assert y >= (a+c)**2 + (b+d)**2
                    assert 2*y >= (a+b+c+d)**2
                    count += 1
    print("Verified", count, "conjugates")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    check()
