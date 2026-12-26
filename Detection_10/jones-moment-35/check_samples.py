"""Independent checks for the trefoil, using the two-strand cabling sum.

Put u^2=q. Multiply J_n-1 by u^n-u^(-n) to avoid quantum denominators.
The sign of q is chosen so V=q^(-1)+q^(-3)-q^(-4).
No knot packages are required.
"""
from decimal import Decimal as R, getcontext
from functools import lru_cache
from math import isqrt

getcontext().prec = 60
PI = R("3.14159265358979323846264338327950288419716939937510582097494")


def numerator(n, r=3):
    """Pairs (u-exponent, coefficient) from van der Veen, Thm. 1."""
    for m in range(1-n, n, 2):
        base = r * (m*(m+1) - n*n + 1)
        yield base + 2*m + 1, 1
        yield base - 2*m - 1, -1
    yield n, -1
    yield -n, 1


@lru_cache(None)
def cyclotomic(n):
    f = [-1] + [0]*(n-1) + [1]
    for d in range(1, n):
        if n % d == 0:
            g = cyclotomic(d)
            result = [0]*(len(f)-len(g)+1)
            for k in reversed(range(len(result))):
                result[k] = f[k+len(g)-1]
                for j, coeff in enumerate(g):
                    f[k+j] -= result[k]*coeff
            assert not any(f)
            f = result
    return tuple(f)


def equal_at_order(n, N):
    assert 0 < n < N
    f = [0]*(2*N)
    for i, c in numerator(n):
        f[i % (2*N)] += c
    g = cyclotomic(2*N)
    for k in reversed(range(len(f)-len(g)+1)):
        c = f[k+len(g)-1]
        if c:
            for j, coeff in enumerate(g):
                f[k+j] -= c*coeff
    return not any(f)


@lru_cache(None)
def exponential(i, N):
    """Real and imaginary parts of exp(pi i i/N) by Taylor summation."""
    x = PI * ((i+N) % (2*N)-N) / N
    cosine, sine = R(1), x
    a, b = cosine, sine
    for k in range(2, 86, 2):
        a *= -x*x/(k*(k-1))
        b *= -x*x/(k*(k+1))
        cosine += a
        sine += b
    return cosine, sine


def estimate(N):
    n = isqrt(N)
    real, imag = R(0), R(0)
    for i, c in numerator(n):
        a, b = exponential(i, N)
        real += c*a
        imag += c*b
    den = 2*exponential(n, N)[1]
    real, imag = imag/den, -real/den
    kernel = 2*(exponential(2*n, N)[0]-exponential(2, N)[0])
    return N*real, N*N*(real+kernel), N*N*imag


def main():
    # A direct check of framing, since all dimensions on T(2,1) give one.
    for n in range(1, 101):
        coeffs = {}
        for i, c in numerator(n, r=1):
            coeffs[i] = coeffs.get(i, 0)+c
        assert not any(coeffs.values())
    print("T(2,1) normalization checked through dimension 100.")
    powers = sorted({p**r for p in range(2, 129)
                     if all(p % d for d in range(2, isqrt(p)+1))
                     for r in range(1, 8) if p**r <= 128})
    for N in powers:
        same = {n for n in range(1, N) if equal_at_order(n, N)}
        assert same == {1, N-1}, (N, same)
    print(f"Exact reduction at {len(powers)} prime powers through 128, "
          "all 1 <= n < N. Only +/-1 agree with the unknot.")
    tested = [N for N in range(4, 401) if equal_at_order(isqrt(N), N)]
    print("Exact square-root samples at orders 4..400, coincidences:", tested)
    # H_1=-q^-2, H_2(1)=1. At weight 2 subtract -C_{n,1} exactly.
    goal = ((2*PI)**2, (2*PI)**4, -2*(2*PI)**3)
    print("N       Re(N D_n)       Re(N^2(D_n+C_1))   Im(N^2(D_n+C_1))")
    for N in [101, 1009, 10007, 100003, 1000003]:
        vals = estimate(N)
        print(f"{N:7} {vals[0]:15.9f} {vals[1]:20.9f} {vals[2]:20.9f}")
    print(f"limit   {goal[0]:15.9f} {goal[1]:20.9f} {goal[2]:20.9f}")
    assert max(abs(a/b-1) for a,b in zip(vals,goal)) < R("0.005")


if __name__ == "__main__":
    main()
