"""Elementary arithmetic sanity checks for geometry.md, Python 3.8+."""
from itertools import product

def compose(a,b):
    return tuple(a[i] for i in b)

identity = tuple(range(5))
def power(a,n):
    z=identity
    for _ in range(n):
        z=compose(z,a)
    return z

X=(1,2,0,3,4)
Z=(3,4,2,0,1)
Y=compose(power(X,2),Z)
assert Y!=identity and power(Y,5)==identity
assert compose(X,Y)==Z and power(Z,2)==identity
group={identity}
while True:
    nextgroup=group|{compose(a,b) for a in group for b in (X,Y)}
    if group==nextgroup:
        break
    group=nextgroup
assert len(group)==60

for r in range(41):
    for d in range(-r,r+1,2):
        for j in range(r%2,r+1,2):
            assert (3*d*d-j*(j+2))%4==0

tested=0
for N in (4,6,8):
    for y in product(range(-2,3), repeat=N):
        if N*sum(x*x for x in y)-sum(y)**2==N-1:
            counts=sorted(y.count(a) for a in set(y))
            assert counts==[1,N-1] and max(y)-min(y)==1
            tested+=1

for l in range(100):
    N=30*l+6
    q=N-1
    u=2
    v=(1-q*u)//3
    assert q*u+3*v==1
    a=power(X,2)
    b=power(Y,pow(v,-1,5))
    assert power(a,3)==power(b,q)==identity
    assert compose(power(a,u),power(b,v%5))==Z
    terms={N-2:1,N:1,2*N-2:-1}
    residues=[0]*N
    for k,c in terms.items():
        residues[k%N]+=c
    assert residues==[1]+[0]*(N-1)
    assert max(terms)-min(terms)==N
    assert sum(c*k*k for k,c in terms.items())==-2*N*(N-2)

# For T(2,N-1) the formula is t^m(1+t^2-t^3+...-t^(N-1)), m=N/2-1.
# At the roots except -1 the claimed difference has alternating residue sums.
for N in range(4,204,2):
    m=N//2-1
    residues=[0]*N
    residues[m]=1
    for k in range(2,N):
        residues[(m+k)%N]+=(-1)**k
    residues[N//2]-=1
    assert all(r==residues[0]*(-1)**j for j,r in enumerate(residues))
print("OK. equality vectors",tested,"permutation group",len(group),"torus families 100 + 100")
