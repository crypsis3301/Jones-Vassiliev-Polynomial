"""Exact checks for the writhe-five argument in Philip Rideout, Note 0009.
Independent implementation using only Z[q]/(1+q+q^2+q^3+q^4).
No polynomial knot tables or CAS are needed. Run with Python >= 3.9.
"""
from math import comb

class R(tuple):
    def __new__(cls, terms):
        if isinstance(terms,int):
            terms = [terms]
        a = [0]*5
        for i,n in enumerate(terms):
            a[i%5] += n
        return tuple.__new__(cls, (v-a[4] for v in a[:4]))
    def __add__(x,y):
        return R(a+b for a,b in zip(x,R(y)))
    __radd__ = __add__
    def __neg__(x):
        return R(-v for v in x)
    def __sub__(x,y):
        return x+(-y)
    def __rsub__(x,y):
        return -x+y
    def __mul__(x,y):
        a = [0]*7
        for i,u in enumerate(x):
            for j,v in enumerate(R(y)):
                a[i+j] += u*v
        return R(a)
    __rmul__ = __mul__
    def __pow__(x,k):
        assert k>=0
        return one if k==0 else x*(x**(k-1))
    def gal(x,k):
        return sum(v*q**((j*k)%5) for j,v in enumerate(x))
    def bar(x):
        return x.gal(4)
    def tau(x):
        return x.gal(2)
    def norm(x):
        z = x*x.bar()
        t = z*z.tau()
        assert t==R(t[0])
        return t[0]
    def low(x,k):
        # q=1-rho, 5 is a unit times rho^4. Valid for k<=4.
        assert 0<k<=4
        return tuple(sum((-1)**i*comb(j,i)*v for j,v in enumerate(x))%5
                     for i in range(k))
    def real(x):
        assert x==x.bar()
        # s=q+q^(-1)=-1-q^2-q^3
        a,b=x[0]-x[2],-x[2]
        assert x==a+b*s
        return a,b
    def sign(x):
        a,b = x.real()
        c = 2*a-b  # 2*x = c + b sqrt(5)
        if c*b<0:
            return (1 if c>0 else -1)*(1 if c*c>5*b*b else -1)
        return (c+b>0)-(c+b<0)

zero,one,q=R(0),R(1),R([0,1])
s=q+q**4
phi=1+s
rho=1-q
g=1-s
assert g*(2+s)==one and s**2==1-s
assert (rho*rho.bar()-1).sign()==1 and (rho*rho.bar()-2).sign()==-1
assert (rho*rho.bar()-2).tau().sign()==1

def mat(n,entry):
    return [[R(entry(i,j)) for j in range(n)] for i in range(n)]
def prod(x,y):
    return mat(len(x),lambda i,j: sum(x[i][k]*y[k][j] for k in range(len(x))))
def star(x):
    return mat(len(x),lambda i,j:x[j][i].bar())
def trace(x):
    return sum(x[i][i] for i in range(len(x)))

for n in (2,3):
    S=mat(n,lambda i,j:{0:rho,1:q,-1:-one}.get(i-j,0))
    gens=[]
    for k in range(n):
        a=mat(n,lambda i,j:int(i==j)-(S[i][j] if i==k else 0))
        assert prod(star(a),prod(S,a))==S
        gens.append(a)
    if n==2:
        U,L=[mat(2,lambda i,j:q**2*a[i][j]) for a in gens]
        C=prod(U,L)
        assert prod(C,prod(C,C))==mat(2,lambda i,j:-int(i==j))
        assert trace(U)==-phi and trace(prod(U,U))==s
        assert prod(prod(U,U),prod(U,prod(U,U)))==mat(2,lambda i,j:int(i==j))

print("All generator forms and folded identities checked.")
survivors=[]
for b in [zero,one,-one,2*one,-2*one,s,-s,phi,-phi]:
    a=(2*s+q**3-q**2-b)*(2+s)
    assert g*a+b-2*s==q**3-q**2
    aa=a*a.bar()
    disc=aa**2-4*(a**3+a.bar()**3)+18*aa-27
    print("b =",b.real(),"tau(D) =",disc.tau().real(),"sign",disc.tau().sign())
    if disc.tau().sign()>0:
        continue
    survivors.append(b)
    if b==-2*one:
        assert disc.low(3)==(0,0,3)
    elif b==s:
        assert (a.bar()-a).low(2)==(0,3)
        assert all(n*u*u%5!=1 for n in (-2,2) for u in range(5))
    else:
        assert b in (-one,phi)
        z=q if b==-one else -one
        assert z**3-a*z**2+a.bar()*z-1==zero
        h=3*z**2-2*a*z+a.bar()
        assert (aa-9).sign()>0
        if b==-one:
            assert h==-4-4*q+q**3 and h.norm()==121
        else:
            assert h==-1-2*q-2*q**2 and h.norm()==5 and h.low(2)==(0,1)
        print("  root",tuple(z),"derivative norm",h.norm(),"trace norm squared",aa.real())
        for c in range(1,5):
            for n in (1,-1):
                m=2*c*c if b==-one else -c*c*pow(2*n,-1,5)
                assert m*m%5==4
assert set(survivors)=={-one,-2*one,s,phi}
print("Local residues, eigenvalues and norm tests checked for all four survivors.")
