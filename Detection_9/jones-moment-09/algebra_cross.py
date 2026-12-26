"""Cross-check sample Laurent products without the T-power recurrence."""
from algebra_two import data, p, plus, prod, root
from algebra_test import u, T, inv, matrix
def direct(n,j,k):
    from collections import defaultdict
    m=matrix(u+(T if n>=0 else inv(T))*abs(n)+inv(u))
    def multiply(x,y):
        z=defaultdict(int)
        for i,c in x.items():
            for l,d in y.items(): z[i+l]=(z[i+l]+c*d)%p
        return z
    def plus(x,y):
        z=defaultdict(int,x)
        for i,c in y.items(): z[i]=(z[i]+c)%p
        return z
    def mat(a,b):
        return [plus(multiply(a[2*i],b[l]),multiply(a[2*i+1],b[2+l])) for i in range(2) for l in range(2)]
    for num, which in [(3,'U'), (98*n,'L'), (j,'U'),(k,'L')]:
        r=({i:1 for i in range(num)} if num>0 else {i:-1 for i in range(num,0)})
        h=({num:1},r,{},{0:1}) if which=='U' else ({0:1},{},{i+1:-c for i,c in r.items()},{num:1})
        m=mat(m,h)
    e=3+j+k+n*(100 if j%2==0 else -44)
    return [{i-e:c for i,c in a.items()} for a in m]
def jet(q,z):
    return [[sum(c*pow(q,i,p)*i**k*(1 if k<2 else pow(2,-1,p)) for i,c in r.items())%p for r in z] for k in range(3)]
def trj(mats):
    a=[(1,0,0,1),(0,)*4,(0,)*4]
    for b in mats:
        a=[prod(a[0],b[0]),plus(prod(a[0],b[1]),prod(a[1],b[0])),plus(plus(prod(a[0],b[2]),prod(a[1],b[1])),prod(a[2],b[0]))]
    return [(v[0]+v[3])%p for v in a]
q=root
for q in [pow(root,i,p) for i in (1,3,5,7)]:
    m,jets=data(q)
    for n,j,k in [(4,-2,1),(-4,7,-9),(8,0,0),(-8,8,0),(1,-4,6),(-3,5,1)]:
        assert tuple(jet(q,direct(n,j,k))[0])==m[n%4][8*(j%8)+k%8],(n,j,k)
    for params in [[(4,-2,1),(-4,14,-7)],[(4,-15,2),(4,1,-6),(-8,9,-14)],[(4,3,1),(-4,4,2)],[(4,-1,3),(-4,0,5),(8,5,-7)]]:
        t=trj([jet(q,direct(*a)) for a in params])
        assert t[0]==1
        test=sum(n*jets[8*(j%8)+params[i-1][2]%8][0] for i,(n,j,k) in enumerate(params))%p
        assert t[1]==test,(t,test,params)
        if not t[1]:
            f,fj,fk,g2,g3=jets[8*(params[0][1]%8)+params[0][2]%8]
            val=sum(n*(2*j*fj+2*params[i-1][2]*fk+n*(g2 if len(params)==2 else g3)) for i,(n,j,k) in enumerate(params))
            assert (2*t[2]-val)%p==0,(t,val%p,params)
print("Direct Laurent powers and first/second derivatives at four eighth roots passed.")
