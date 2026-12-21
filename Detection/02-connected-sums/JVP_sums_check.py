#!/usr/bin/env python3
"""Exact checks for Connected sums and finite-order Jones detection.

Run python3 JVP_sums_check.py with Python 3.10+ and SymPy. All coefficients
are rational. The checks of the infinite families use symbolic parameters.
"""
from math import comb, factorial as fact
import sympy as s

h, t, x, y, k, X, Y = s.symbols('h t x y k X Y')
N = 8


def log_jet(f):
    """From ordinary coefficients of F(h), compute those of log F(h)."""
    assert f[0] == 1
    L = [s.S.Zero]
    for j in range(1, len(f)):
        L.append(s.factor(f[j] - sum(i*L[i]*f[j-i] for i in range(1, j))/j))
    return L


def exp_series(a):
    return sum(h**j * a**j / s.factorial(j) for j in range(N+1))


def product(*args):
    value = s.S.One
    for item in args:
        p = s.Poly(value * item, h)
        value = sum(c*h**j for (j,), c in p.terms() if j <= N)
    return value


def torus():
    # Divide the torus numerator by 1-exp(2h) after cancelling h.
    # The omitted monomial affects the logarithm only in degree 1.
    f = [s.S.One]
    for j in range(1, N+1):
        num = ((x+1)**(j+1)+(y+1)**(j+1)-(x+y)**(j+1))/fact(j+1)
        f.append(s.expand((num-sum(f[i]*2**(j+1-i)/fact(j+1-i)
                                   for i in range(j)))/2))
    L = log_jet(f)
    L[1] += (x-1)*(y-1)/2
    L[1] = s.expand(L[1])
    assert L[1] == 0
    for j, scale in [(2,8), (4,192), (8,1935360)]:
        p = s.Poly(s.cancel(-scale*L[j]/((x*x-1)*(y*y-1))), x, y)
        assert all(a % 2 == b % 2 == 0 for (a,b), c in p.terms())
        shifted = s.Poly(sum(c*(X+4)**(a//2)*(Y+4)**(b//2)
                             for (a,b),c in p.terms()), X, Y)
        assert all(c > 0 for c in shifted.coeffs()) and shifted.eval({X:0,Y:0}) > 0
        if j == 8:
            grid = [[shifted.coeff_monomial(X**i*Y**j) for j in range(4)]
                    for i in range(4)]
            assert grid == [[1413669,1277225,382685,38001],
                            [1277225,1144213,339857,33453],
                            [382685,339857,100065,9765],
                            [38001,33453,9765,945]]
    return L


def weaving():
    # Parameter k congruent to 1 modulo 3, including negative values.
    delta = (s.acos((1-2*s.cosh(h))/2)-2*s.pi/3).series(h, 0, N+1).removeO()
    V = exp_series(1)+exp_series(-1)-sum(
        (-1)**(j//2)*(s.sqrt(3) if j%2 else 1)*k**j*product(*([delta]*j))/fact(j)
        for j in range(5))
    L = log_jet([s.expand(V).coeff(h,j) for j in range(N+1)])
    Q = 2800*k**3-29120*k**2+49252*k+145785
    assert s.expand(60480*detector(L) - (k-1)*Q) == 0
    assert Q.subs(k,4) == 56073
    for p in (Q.subs(k,k+7), -Q.subs(k,-k-2)):
        assert all(c>0 for c in s.Poly(p,k).all_coeffs())
    return L


def four_block():
    q = exp_series(1)+2+exp_series(-1)
    rho = (1/(2+2*s.cosh(h))).series(h,0,N+1).removeO()
    sites = [-exp_series(1+4*k),-exp_series(1-4*k),exp_series(-2*k),exp_series(2*k)]
    a,b = -exp_series(1+2*k),-exp_series(1-2*k)
    tr = a+b+product(rho,a-1,b-1)-product(rho,1-rho,*(p-1 for p in sites))
    V = product(exp_series(1),q-2+tr)
    L = log_jet([s.expand(V).coeff(h,i) for i in range(N+1)])
    assert L[2] == L[3] == 0 and L[4] == 12*k**4
    assert s.expand(60*detector(L)-k**4*(3456*k**4-2200*k**2-965)) == 0
    return L


def detector(L):
    return -3*L[2]-L[4]-L[8]


def evaluate(L, kw):
    return [s.expand(x.subs(kw)) for x in L]


def from_laurent(V):
    expanded = s.expand(s.cancel(V))
    f = [s.S.Zero for _ in range(N+1)]
    for mon in s.Add.make_args(expanded):
        a, j = mon.as_coeff_exponent(t)
        assert a.is_Integer and j.is_Integer
        for i in range(N+1):
            f[i] += a*j**i / fact(i)
    return log_jet(f)


def direct_burau(letters):
    A = s.Matrix([[-t,1],[0,1]])
    B = s.Matrix([[1,0],[t,-t]])
    M = s.eye(2)
    for i, e in enumerate(letters):
        M = (M*(A if i%2 == 0 else B)**e).applyfunc(s.expand)
    return from_laurent(t**(sum(letters)//2)*(t+1/t+s.trace(M)))


def cable_identity():
    # Formal verification before substituting actual colored Jones polynomials.
    A, U, V = s.symbols('A U V')
    B = A-1
    assert s.expand(A*U**2-B*V**2-(A*U-B*V)**2+A*B*(U-V)**2) == 0
    for m in range(2,10):
        qdim = lambda n: (t**n-t**(-n))/(t-t**(-1))
        a,b = t**(m-1)*qdim(m+1)/qdim(2), t**(m+1)*qdim(m-1)/qdim(2)
        assert s.cancel(a-b) == 1
    # Basis n^(2i)-1 of even polynomials vanishing at 1. Verify injectivity
    # of the difference map evaluated on several sets of positive windings.
    for d in range(1,11):
        for start,step in [(2,1),(2,2),(5,3)]:
            M = s.Matrix([[(m+1)**(2*i)-(m-1)**(2*i) for i in range(1,d+1)]
                          for m in range(start,start+d*step,step)])
            assert M.det() != 0


def main():
    if not __debug__:
        raise SystemExit('Please run with assertions enabled.')
    T, F, W = torus(), weaving(), four_block()
    print('Symbolic positivity checks passed for all three families.')
    for n in range(1,13):
        if n%3:
            assert direct_burau([1,-1]*n) == evaluate(F,{k:n if n%3==1 else -n})
    for i in range(-4,5):
        assert direct_burau([1+4*i,1-4*i,-2*i,2*i]) == evaluate(W,{k:i})
    print('Direct Laurent Burau products agree with the symbolic logarithms.')
    rows = [evaluate(W,{k:1}),evaluate(F,{k:10}),evaluate(F,{k:-11}),evaluate(T,{x:2,y:5})]
    weights = [88,8,9,4]
    paired = [sum(w*L[j]*(1+(-1)**j) for L,w in zip(rows,weights)) for j in range(9)]
    print('Rows of L2, 12 L4, 40 L6:',[[L[2],12*L[4],40*L[6]] for L in rows])
    assert all(paired[i] == 0 for i in range(8)) and paired[8] < 0
    print('Number of summands:', 2*sum(weights))
    print('First surviving ordinary JVP coefficient u8:',paired[8])
    # Check the probability of |signed exponent|=1.
    for l in range(1,100):
        n = 2*l+1
        assert sum(comb(n,j) for j in range(n+1) if abs(2*j-n)==1) == 2*comb(n,l)
    cable_identity()
    print('Torus probabilities, cable identity and interpolation checks passed.')


if __name__ == '__main__':
    main()
