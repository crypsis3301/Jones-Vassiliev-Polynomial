"""Run with python3 -B jones-moment-09/algebra_three.py, assertions enabled."""
from algebra_test import first_checks, check_cable
from algebra_two import data, jet_checks, p, prod, root


def unit(m):
    return (m[0]+m[3]) % p == 1


def degrees(a, h):
    # At q=root and q=root^3. For the third factor, use cyclic trace to put
    # a maximal power residue first, retaining both orders of the other two.
    for n, u in enumerate(a):
        for i, x in enumerate(u):
            assert (unit(x) and unit(h[n][i])) == (n == 0)
            for m, v in enumerate(a[:n+1]):
                for j, y in enumerate(v):
                    z = prod(x, y)
                    z1 = prod(h[n][i], h[m][j])
                    assert (unit(z) and unit(z1)) == (n == 0)
                    if n == 0:
                        # All P_k have the same image and satisfy P_k P_l=P_l.
                        assert z == y and z1 == h[m][j]
                        continue
                    b, c, d, e = z
                    for l, w in enumerate(a[:n+1]):
                        for k, (r, s, t, f) in enumerate(w):
                            if (b*r+c*t+d*s+e*f) % p == 1:
                                assert not unit(prod(z1, h[l][k]))
    print("Degree-zero conditions passed for lengths 1, 2, 3. Only all residues n=0 mod 4 survive.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    first_checks()
    check_cable()
    fields, jets = zip(*(data(pow(root, i, p)) for i in (1, 3, 5, 7)))
    degrees(fields[0], fields[1])
    jet_checks(jets)
