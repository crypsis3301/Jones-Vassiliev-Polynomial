import runpy
from pathlib import Path
globals().update({k:v for k,v in runpy.run_path(str(Path(__file__).resolve().parent.parent/'jones-moment-08'/'fresh.py')).items() if not k.startswith('_')})
def matrix(w=None):
    if w is None: w=B
    cols=[]
    for i in [1,2]:
        g=pair(3,i)
        v=exact({(g+(4,3),0):1},w)
        z={}
        for (s,k),c in v.items():
            t,r=join(s,0)
            if not t: continue
            out=tuple(b-2 if b>=2 else b for b in t[2:])
            if r:
                add(z,(out,k-2),-c)
                add(z,(out,k+2),-c)
            else:
                add(z,(out,k),c)
        col=[{k:c for (s,k),c in z.items() if s==pair(3,j)} for j in [1,2]]
        cols.append(col)
    return [cols[0][0],cols[1][0],cols[0][1],cols[1][1]]
from fractions import Fraction
from itertools import product
def matrix_q(q):
    q=Fraction(q)
    assert all((-k//2+h)%2==0 and k%2==0 for p,h in zip(matrix(),[0,-1,1,0]) for k in p)
    return tuple(sum(c*(-q)**((-k//2+h)//2) for k,c in p.items()) for p,h in zip(matrix(),[0,-1,1,0]))
def mat(A,B):
    a,b,c,d=A
    e,f,g,h=B
    return (a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h)
def Tq(q,k):
    return (q**k,(q**k-1)/(q-1),0,1)
def Rq(q,l):
    return (1,0,q*(1-q**(-l))/(q-1),q**(-l))
def cubes(n):
    return [(None,-n)]+[(k,k) for k in range(-n+1,n)]+[(n,None)]
def bound(q,n):
    m=matrix_q(q)
    m0=mat(m,Tq(q,3))
    m1=mat(m0,Rq(q,-98))
    def vec(extent,q):
        xy=[]
        for i,k in enumerate(extent):
            if k is None:
                xy.append((1,0) if (q>1)==(i==0) else (0,1))
            else:
                x=q**k
                xy.append((Fraction(1)/max(1,x),x/max(1,x)))
        return xy
    low=None
    for ix,jx in product(cubes(n),repeat=2):
        m=m0 if ix==(0,0) else m1
        vals=[]
        for (u,y),(v,z) in product(vec(ix,q),vec(jx,1/q)):
            g=(y,(y-u)/(q-1),0,u)
            h=(v,0,q*(v-z)/(q-1),z)
            a,b,c,d=mat(mat(m,g),h)
            vals.append(a+d)
        if min(vals)<=0<=max(vals):
            print('mixed',ix,jx)
            return False
        tmp=min(abs(z) for z in vals)
        if low is None or tmp<low: low=tmp
    return low
if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Enable assertions')
    q=Fraction(2)
    assert matrix_q(1)==(0,0,98,-293)
    print('M(1)',matrix_q(1))
    assert exact({(pair(5,4),0):1},B)=={(pair(5,4),-4):1}
    for r in (q,1/q):
        b=bound(r,4)
        assert isinstance(b,Fraction) and b>10000
        print('q',r,'lower bound',b, 'integer part',b//1)

def jet(q):
    v=[]
    for h,p0 in zip([0,-1,1,0],matrix()):
        v.append(sum(((-k//2+h)//2)*c*q**(-1)*(-q)**((-k//2+h)//2) for k,c in p0.items()))
    return tuple(v)
def msum(A,B): return tuple(a+b for a,b in zip(A,B))
def mjet(A,B): return (mat(A[0],B[0]),msum(mat(A[0],B[1]),mat(A[1],B[0])))
def mexp(A,k):
    out=((1,0,0,1),(0,0,0,0))
    for i in range(k): out=mjet(out,A)
    return out
