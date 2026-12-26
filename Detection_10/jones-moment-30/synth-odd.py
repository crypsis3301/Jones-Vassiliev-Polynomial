"""Exact bounds in the violation of Note 15, with no numerical logarithms."""
from math import isqrt

if not __debug__:
    raise SystemExit("Use assertions")

L=131072
B=1<<144
# powers of exp(pi*i/L), to better than 2^-80 by the error proof.
c=0
for _ in range(16):
    c=isqrt((B*(B+c))//2)
s=isqrt(B*B-c*c)
a,b=B,0
roots=[]
for _ in range(2*L):
    roots.append((a,b))
    a,b=(a*c-b*s)//B,(b*c+a*s)//B
assert B-(1<<64)<a<B+(1<<64) and abs(b)<1<<64

H={(3,j):n for j,n in {5:13,11:1,19:2,29:1,41:3,17:3,23:4,37:1,31:3,13:3,35:1,25:1}.items()}
def lower(p,q):
    E=[(-q*k*(p*k+1)+p*k,-q*k*(p*k+1)-p*k-1) for k in range(-9,10)]
    d=max(max(e) for e in E)-min(min(e) for e in E)
    total=0
    for i in range(1,L,2):
        x=y=0
        for a,b in E:
            u,v=roots[i*a%(2*L)]
            w,z=roots[i*b%(2*L)]
            x+=u-w
            y+=v-z
        # absolute error < 38*2^-80
        b=isqrt(x*x+y*y)-(1<<71)
        assert b>0
        total+=(b**32).bit_length()-1-144*32
    # lower bound for 32*L*log_2 M(J19)
    print((p,q),d,total)
    return 2*total-32*d

low=sum(n*lower(p,q) for (p,q),n in H.items())
print("lower log2 M numerator, denominator",low,32*L)
f=[1]
for r in range(1,9):
    for (p,q),n in H.items():
        j=q+1 if p==3 else 3
        for _ in range(n):
            g=[0]*(len(f)+j)
            for i,a in enumerate(f):
                g[i]+=a
                g[i+2]+=a
                g[i+j]-=a
            f=g
    mass=sum(map(abs,f))
    upper=(mass**2).bit_length()
    print(r,"mass",mass,"upper log2 sup squared numerator, denominator",upper,r)
    if r*low>upper*32*L:
        break
assert r*low>upper*32*L
