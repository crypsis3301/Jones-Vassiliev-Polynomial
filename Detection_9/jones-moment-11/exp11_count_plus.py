"""Exact checks for the white double twist move. Run with python3 -IB."""
from fractions import Fraction as F
from pathlib import Path
from itertools import product
import runpy

base=runpy.run_path(str(Path(__file__).resolve().parents[2] / "Detection_7"/"jones-moment-04"/"analytic.py"))
states=range(7)
def accept(i,j,k):
    a,b,c=sorted((i,j,k))
    if c<4:return i%2==j%2==k%2
    if c==5 and b<4:return a%2==b%2
    return (a,b,c)!=(0,1,4)

def mass(pi):
    return [sum(pi[j]*pi[k] for j,k in product(states,repeat=2) if accept(i,j,k)) for i in states]

def prod(U,V):
    return [[sum(u*v for u,v in zip(row,col)) for col in zip(*V)] for row in U]

def tr(U):
    return sum(U[i][i] for i in states)

def spectral(U,r):
    # A positive vector mapping strictly below r times itself.
    vec=[1]*7
    for _ in range(50):
        img=[sum(u*v for u,v in zip(row,vec)) for row in U]
        if all(a<r*b for a,b in zip(img,vec)):return
        vec=img
    raise AssertionError('spectral bound failed')

def checks(pi,z,c):
    assert min(pi)>0 and sum(pi)==1
    mu=mass(pi)
    P=[[pi[j]*sum(pi[k] for k in states if accept(i,j,k)) for j in states] for i in states]
    G=[[pi[j]*sum(pi[k]*pi[l] for k,l in product(states,repeat=2)
                    if accept(i,k,l) and accept(j,k,l)) for j in states] for i in states]
    assert sum(pi[i]*mu[i] for i in states)<=z*c**3
    assert sum(pi[i]*mu[i]**2 for i in states)<=(z*c**2)**2
    spectral(P,z*c)
    spectral(G,z*z)
    P2=prod(P,P)
    assert tr(prod(P2,P))<=(z*c)**3
    assert tr(prod(P2,P2))<=(z*c)**4
    assert tr(prod(P2,G))<=(z*c)**2*z**2

from functools import lru_cache
@lru_cache(None)
def templates(w,z,c,L,N,K):
    sys=base["system"](L,w,z,c)
    U=base["cap"](sys)
    print('cap',float(U),flush=True)
    A=base["coefficients"](sys,N-3)
    tail=3*w**3*(U-sum(A))/N
    B=base["coefficients"](base["system"](4,w*w,z*z,c*c),K-3)
    P=tail
    for k,q in enumerate(base['baseline']['template_counts'](N),5):
        if k<=6:continue
        choices=[3*w**3*A[k-3]/(k-1),q*w**k]
        if k<=18:choices.append(q*w**k*base['small'](k+1,z,c))
        if k<=K:choices.append(base['sqrt_up'](3*q*w**6*B[k-3]/(k-1)))
        P+=min(choices)
    return P,tail

def budget(d,w,z,c,H,L=6,N=65,K=38):
    x,w,z,c,H=1/F(d),F(w),F(z),F(c),F(H)
    R=x*x/(1-2*x)
    E=x*x*(1-x)/(1-x-2*x*x)
    O=R-E
    a=(x,x,R+H/2,R+H/2,2*x*x,2*x**3)
    pi=a+(w-sum(a),)
    checks([t/w for t in pi],z,c)
    diag=(x,x,O/2,O/2,0,0,O)
    assert all(p>=q for p,q in zip(pi,diag))
    m,h=mass(pi),mass(diag)
    five=sum(pi[i]*(m[i]**2-h[i]**2) for i in states)
    print('local checks passed, P5',float(five),flush=True)
    P,tail=templates(w,z,c,L,N,K)
    P+=five
    print('tail, P',float(tail),float(P),flush=True)
    X=(w-2*x-4*R-P)/2
    Y=X+P
    ans=[]
    for T in (0,2*x**3):
        J=O-T
        assert min(J,five,P,tail,X-H)>0 and Y+J<1
        a=1/(1-Y-J)
        s=a-1-Y-J+(E+T)*(a*a-1)+2*E*T*a**3
        derivative=J*(a*a-1)+(E+T)*(a*a-1+2*J*a**3)+2*E*T*(2*a**3+3*J*a**4)
        free=2*x/(1-x)*(Y+s)
        zero=s+derivative
        print('d, unit, slacks',d,bool(T),float(H-free),float(X-H-zero),flush=True)
        ans.append(min(H-free,X-H-zero))
    return ans

if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    ans=budget('9','.28986','.51934','.92041','.000775',6,78,45)
    assert min(ans)>F(8,10**6)
    all_knots=budget('8.998','.28986','.51934','.92041','.00076',6,78,45)
    units=budget('8.997','.28986','.51934','.92041','.00076',6,78,45)
    assert min(all_knots[0],units[1])>0
