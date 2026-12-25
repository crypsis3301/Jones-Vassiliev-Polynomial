"""Rational checks for growth.md, Python 3.10+, no dependencies."""
from fractions import Fraction as F
from math import comb

edges = [(0,1),(1,2),(2,3),(3,0),(0,4),(1,4),(2,4),(2,5),(3,5),(3,6),(0,6),(1,3)]
L = [[0]*7 for _ in range(7)]
for i,j in edges + [(4,5),(5,6),(6,4)]:
    a = -1 if (i,j)==(1,4) else 1
    L[i][i]+=a
    L[j][j]+=a
    L[i][j]-=a
    L[j][i]-=a
v = [1,-1,1,-1,0,0,0]
Lv = [sum(i*j for i,j in zip(row,v)) for row in L]
assert all(t%3==0 for t in Lv)

def det(A):
    if not A:
        return 1
    return sum((-1)**j*v*det([r[:j]+r[j+1:] for r in A[1:]])
               for j,v in enumerate(A[0]) if v)

delta=det([r[:-1] for r in L[:-1]])
assert delta==399
print('Lv',Lv,'cofactor',delta)

def budget(x):
    R=x*x/(1-2*x)
    E=x*x*(1-x)/(1-x-2*x*x)
    return R,E,R-E

def slack(x,X,P,fox):
    R,E,O=budget(x)
    Y=X+P
    T=2*x**3 if fox else 0
    assert 0<=T<=O and Y+2*(O-T)<1 and min(X,P)>0
    def S(j):
        a,t,h=Y+j*(O-T),j*E,j*T
        return a*a/(1-a)+(t+h)*((1-a)**-2-1)+2*t*h/(1-a)**3
    return X-S(2)-2*x/(1-x)*(Y+S(1))

x=F(200,1971)
w,z,b,c=map(F,('0.2611','0.7175','0.7224','0.2031'))
assert z*z>=1-F(3,4)*(2*x/((1-x)*w))**3
H=1+w*(1+b+c)
U=1+w*(1+b+c)**2
v1=b-w*H*(U-(1-z)*w*(1+b))
v2=c-w*(U*(U-H)-(1-z)*H*w*(1+b)*b)
M=72
q={-3:0,-2:0,-1:0}
r=F(1)
poly=0
for i in range(M+1):
    q[i]=(r+{0:-1,1:-10,2:2}.get(i,0)-24*q[i-1]-12*q[i-2]-2*q[i-3])/16
    r*=F(4*i-6,i+1)
    if i>=5:
        poly+=(q[i]-2*(-1)**i)*w**i
tail=U-1+b+c-2*sum(F(comb(2*i,i),i+1)*w**i*z**(i-1) for i in range(1,M-2))
R,E,O=budget(x)
P=poly+3*w**3*tail/M-(2*x+2*O)**4*w
X=(w-2*x-4*R-P)/2
g=slack(x,X,P,True)
assert min(v1,v2,g)>F(14,10**6)
assert slack(x,X,P,False)<0
print('tree and sum slacks',*(float(t) for t in (v1,v2,g)))
print('same budgets without Fox filter',float(slack(x,X,P,False)))

x=F(3,20)
X,P=F(1,100),F(1,1000)
R,E,O=budget(x)
assert x+4*R-x*x/(1-x)>F(1,4)
assert (2*x+4*R+2*X+P)/10<F(1,8)
def Q(t):
    assert 1-4*t==0
    return (2*t*t-10*t-1)/(2*(t+2)**3)-2/(1+t)-t+2
# Coefficientwise Q(1/8) <= Q(1/4)/32, first power 5.
assert Q(F(1,4))==F(1,540) and F(1,540*32)<P
assert slack(x,X,P,False)>F(1,500)
print('penalized sum slack',float(slack(x,X,P,False)))
