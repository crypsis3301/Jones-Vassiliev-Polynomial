"""Check the Taylor coefficient arithmetic and numerical estimates in Trial 16."""
from math import comb
from fractions import Fraction as F

def test_cable(m, p, g, d):
    y=m*m
    c=(p**2-1)/y
    U=c*(y-1)/24
    B=p*U/(3*m)
    a2=a3=a4=0
    for i in (1,-1):
        n=m+i
        z=n*n-1
        w=p*(m-i)/2
        L=(n*n-4)/24+U*z
        H=-(n**4-16)/2880 + g*z + d*z*z
        a2 += i*n/2*(L+w**2/2)
        a3 += i*n/2*(B*z+w*L+w**3/6)
        a4 += i*n/2*(H+w*B*z+L**2/2+w**2*L/2+w**4/24)
    rhs=c*(y-1)/576*(2*(y-1)*(y+4)+c*y*(y-2)*(y+5)+24*(d/U)*y*(5*y+4)+72*(g/U)*y)
    assert a2==a3==0
    assert a4==rhs, (m,p,g,d,a4,rhs)

# Use g=N*gamma, d=N*delta, U=N*alpha. After substituting U and B,
# multiplying by m^4 clears denominators and leaves degree <= 16
# in m and <= 4 in p, affine in g and d. Check a larger grid.
for m in range(2,24):
    for p in range(2,11):
        for g,d in [(0,0),(1,0),(0,1)]:
            test_cable(F(m),F(p),F(g),F(d))
print('Taylor identities checked on 594 exact interpolation points.')
integral = sum(F((-1)**j * comb(64,j) * 2**(2*j+1), (2*j+1) * 64**j) for j in range(65))
c0 = F(274,1000)
assert integral > F(877,1000) > c0*F(22,7)
assert 4*76 / (c0*c0*(1-c0*c0/76)) < 4096
print('Interval constant checked.')
for x, unit in [(F(1000, 10101), False), (F(10, 101), True)]:
    R = x*x/(1-2*x)
    E = x*x*(1-x)/(1-x-2*x*x)
    O = R-E
    T = 2*x**3 if unit else 0
    D = 2*x+2*O
    P = F(1, 540)-D**4/4
    X = (F(1, 4)-2*x-4*R-P)/2
    W0 = X+P
    def sequence(j):
        a,b,d = W0+j*(O-T), j*E, j*T
        f = 1/(1-a)
        return f+(b+d)*f**2+2*b*d*f**3-1-a-b-d
    assert P > 0 and X > 0 and O >= T and W0+2*(O-T) < 1
    margin = X-sequence(2)-2*x/(1-x)*(W0+sequence(1))
    assert margin > F(895 if unit else 296, 10**8)
    print('Convergence margin at', x, 'is', float(margin))
