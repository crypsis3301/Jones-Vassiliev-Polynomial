"""Exact checks for the polynomial elimination in algebra-review.md."""


def pair_identity(x, y):
    s, p, delta = x + y, x*y, x - y
    c, d = x*(x-1), y*(y-1)
    u, v = 3-4*y, 3-4*x
    h, j = 3*s-y*delta, 3*s+x*delta
    den = 3*(x-1)*(y-1)*delta
    num = c*u*h-d*v*j
    a, b = 2*(y-1)*num-h*den, 2*(x-1)*num-j*den
    result = (x-1)*(y-1)*(4*p-s)*(v*a-u*b)-delta*(d*v*b+c*u*a)
    expected = 2*delta**2*p*(x-1)*(y-1)*(48*p**2-110*p*s+43*s**2+18*p-21*s)
    assert result == expected


if __name__ == '__main__':
    # Both polynomials have total degree at most 11. A 13 by 13 grid
    # suffices by interpolation in one variable at a time.
    for x in range(-6, 7):
        for y in range(-6, 7):
            pair_identity(x, y)
    print('Exact elimination identity verified on the full interpolation grid.')
