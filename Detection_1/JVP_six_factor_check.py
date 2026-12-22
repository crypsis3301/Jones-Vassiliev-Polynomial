#!/usr/bin/env python3
"""Exact finite-field certificate for the six-factor proposition in JVP_residual.tex.

Requires SymPy and NumPy. Entries of all products are reduced before a further
multiplication. All dot products are nonnegative and bounded by 4*(p-1)**2.
"""
import numpy as np
import sympy as sp
from JVP_conductor12_check import X, Y, B, t

R = (B*Y**2).applyfunc(sp.cancel)
GENERATORS = [m.applyfunc(sp.cancel) for m in
              (B, R.inv(), R.inv()*X.inv()**2, R)]


def verify(p, r, root):
    assert sp.isprime(p) and pow(root, r, p) == 1
    assert all(pow(root, a, p) != 1 for a in range(1, r))
    assert 4*(p-1)**2 < 2**63
    identity = np.eye(4, dtype=np.int64)

    def specialize(entry):
        a, b = entry.as_numer_denom()
        return int(a.subs(t, root)) * pow(int(b.subs(t, root)), -1, p) % p

    def powers(matrix):
        m = np.array(matrix.applyfunc(specialize)).astype(np.int64)
        table = [identity]
        for _ in range(r):
            table.append((table[-1] @ m) % p)
        assert np.array_equal(table.pop(), identity)
        return table

    def commutators(d, e):
        # Class 0 encodes any occurrence of a zero power in the commutator.
        matrices = [identity]
        for i in range(1, r):
            for j in range(1, r):
                m = (d[i] @ e[j]) % p
                m = (m @ d[-i]) % p
                matrices.append((m @ e[-j]) % p)
        return np.stack(matrices)

    du, tu, dv, tv = map(powers, GENERATORS)
    H, V = commutators(du, tu), commutators(dv, tv)
    n = 1+(r-1)**2
    assert len(H) == len(V) == n
    # Axes of each batch are h2,v2. First column means action on u.
    i, j = np.ogrid[:n, :n]
    count = hits = 0
    for a, h1 in enumerate(H):
        hu = (H @ h1[:, 0]) % p
        for b, v1 in enumerate(V):
            # h2 v2 h1 v1 u  versus  v2 v1 h2 h1 u
            hv = (h1 @ v1[:, 0]) % p
            left = (H[:, None, :, :] @ ((V @ hv) % p)[:, :, None]) % p
            vh = (v1 @ hu[:, :, None]) % p
            right = (V @ vh[:, None, :, :]) % p
            equal = (left == right).all(axis=(2, 3))
            automatic = ~(((i != 0) & (j != 0)) | ((i != 0) & (b != 0)) |
                          ((a != 0) & (b != 0)))
            assert np.array_equal(equal, automatic), (p, r, a, b)
            count += equal.size
            hits += int(np.count_nonzero(equal))
    assert count == n**4
    assert hits == n**2+2*n*(n-1)
    print(f"order {r}, field {p}: {count:,} checked, {hits:,} automatic, "
          f"{count-hits:,} excluded")
    return count, hits


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    totals = [verify(*data) for data in [(1009, 7, 105), (1009, 8, 192), (331, 11, 74)]]
    print("Total checked and automatic:", tuple(map(sum, zip(*totals))))
