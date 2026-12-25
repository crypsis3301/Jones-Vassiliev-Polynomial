"""Exact checks for the global analytic bound. Uses only the standard library."""
from fractions import Fraction as F
from itertools import product
from math import isqrt
from pathlib import Path
from functools import lru_cache
import runpy

baseline=runpy.run_path(str(Path(__file__).resolve().parents[1]/'jones-moment-01'/'tree.py'))

def check_norms(f,z,c):
    h,s=1-f,f/2
    B,C=1-3*f*f/4,1-f*f
    def spectral(t,a,b2,d):
        assert t>=max(a,d) and (t-a)*(t-d)>=b2
    assert 0<f<1 and 0<z<1 and 0<c<1
    spectral(z*z,h,h*f*B*B,s*(B+C))
    assert s*(B-C)<=z*z
    assert 1-3*f**3/4<=z*c**3
    assert h+f*B*B<=(z*c*c)**2
    M=c*z
    t=s*(2*h+s)
    spectral(M,h,h*f,t)
    assert M>=s*s
    # P restricted to the symmetric subspace has diagonal h,t and
    # off-diagonal sqrt(q). P^2 has diagonal u,v and off-diagonal r sqrt(q).
    q=h*f
    u,v,r=h*h+q,t*t+q,h+t
    assert u*h+v*t+2*q*r+s**6 <= M**3
    assert u*u+v*v+2*q*r*r+s**8 <= M**4
    assert u*h+v*s*(B+C)+2*q*r*B+s**5*(B-C) <= M*M*z*z

def small(m,z,c):
    def prob(t):
        if not t:return F(1)
        b=max(3,3*t-t*(t-1))
        return z**t*c**b
    @lru_cache(None)
    def upper(v):
        candidates=[]
        for a in range(max(0,4*v-2*m),v+1):
            hmax=min(a*(a-1)//2,(3*a-3*(0<a<v))//2)
            for j in range(max(0,3*a-m),hmax+1):
                R=(m-3*a+j,3*a-2*j,j)
                candidates.append(sum(b*prob(a-i) for i,b in enumerate(R) if b)/m)
        return max(candidates,default=0)
    return max((upper(v)+upper(m+2-v))/2 for v in range((m+8)//3,(m+2)//2+1))

def system(L,w,z,c):
    mask=(1<<(L+1))-1
    def S(x):return (7|((x&~3)<<2))&mask
    def E(x):return x>>1
    A={7}
    while True:
        nxt=A|{S(x) for x in A}|{E(x) for x in A}
        if nxt==A:break
        A=nxt
    U=sorted({E(x) for x in A})
    n=len(U)
    def idx(q,i,j):
        return (q*n+U.index(i))*n+U.index(j)
    # q=0/1 is white unmarked/marked, q=2/3 is black with unmarked/marked parent.
    def blackchild(a,p):
        yield S(a),-1
        for b in U:yield b,idx(2+p,E(a),b)
    def whitechild(a):
        yield S(a),-1,0
        for b,q in product(U,range(2)):yield b,idx(q,E(a),b),q
    den=w.denominator*z.denominator*c.denominator
    q0=int(w*den);qz=int(w*z*den);qc=int(w*c*den)
    assert (q0,qz,qc)==(w*den,w*z*den,w*c*den)
    rules=[]
    for i,p in product(U,range(2)):
        for a,l in blackchild(i,p):
            for b,r in blackchild(a,p):
                if p==(i&a&b&1):
                    rules.append((idx(p,i,E(b)),l,r,qz if p else q0))
        for a,l,m in whitechild(i):
            for b,r,t in whitechild(a):
                rules.append((idx(2+p,i,E(b)),l,r,q0 if p==m==t else qc))
    roots=[idx(q,E(7),b) for q,b in product(range(3),U)]
    return 4*n*n,den,rules,roots

def cap(sys,scale=10**15):
    size,d,rules,roots=sys
    D=scale*d
    row=[0]*size+[scale]
    for j in range(7000):
        vals=[0]*size
        for o,l,r,h in rules:vals[o]+=h*row[l]*row[r]
        nxt=[(v+D-1)//D for v in vals]+[scale]
        if nxt==row:
            assert all(D*a>=b for a,b in zip(row,vals))
            return F(sum(row[k] for k in roots),scale)
        if max(nxt)>10*scale:break
        row=nxt
    raise ArithmeticError('No supersolution found')

def coefficients(sys,N):
    size,d,rules,roots=sys
    groups={}
    for o,l,r,h in rules:groups.setdefault((l,r),[]).append((o,h))
    rows=[[0]*size+[1]]
    A=[F(0)]
    for k in range(1,N+1):
        vals=[0]*(size+1)
        for l,r in zip(rows,reversed(rows)):
            for (i,j),targets in groups.items():
                if l[i] and r[j]:
                    y=l[i]*r[j]
                    for o,h in targets:vals[o]+=h*y
        A.append(F(sum(vals[k] for k in roots),d**k))
        rows.append(vals)
    return A

def sqrt_up(t,scale=10**18):
    return F(1+isqrt((t.numerator*scale**2)//t.denominator),scale)

def check(d,w,z,c,H,L,N,K=0):
    x,w,z,c,H=1/F(d),F(w),F(z),F(c),F(H)
    R=x*x/(1-2*x);E=x*x*(1-x)/(1-x-2*x*x);O=R-E
    D=2*x+2*O;p=2*x+2*R+H
    f=p/w
    check_norms(f,z,c)
    sys=system(L,w,z,c)
    U=cap(sys)
    print('cap, #states',float(U),sys[0],flush=True)
    A=coefficients(sys,N-3)
    assert sum(A)<=U
    tail=3*w**3*(U-sum(A))/N
    smalls=F(0)
    if K:B=coefficients(system(4,w*w,z*z,c*c),K-3)
    for k,q in enumerate(baseline['template_counts'](N),5):
        if k<7:continue
        choices=[3*w**3*A[k-3]/(k-1),q*w**k]
        if k<=18:choices.append(q*w**k*small(k+1,z,c))
        if k<=K:choices.append(sqrt_up(3*q*w**6*B[k-3]/(k-1)))
        smalls+=min(choices)
    G=2*x+O
    assert 0<G<=D<w and G<=p<w
    five=(w-p)*(w**4-D**4)+p*((w*w-3*p*p/4)**2-(D*D-3*G*G/4)**2)
    P=five+smalls+tail
    X=(w-2*x-4*R-P)/2
    Y=X+P
    T=0;J=O-T
    assert min(J,five,P,tail,X-H)>0 and Y+J<1
    a=1/(1-Y-J)
    s=a-1-Y-J+(E+T)*(a*a-1)+2*E*T*a**3
    derivative=J*(a*a-1)+(E+T)*(a*a-1+2*J*a**3)+2*E*T*(2*a**3+3*J*a**4)
    free=2*x/(1-x)*(Y+s)
    zero=s+derivative
    print('d,f,five,small,tail,P,X,H-free,X-H-zero',d,*(float(t) for t in (f,five,smalls,tail,P,X,H-free,X-H-zero)),flush=True)
    return min(H-free,X-H-zero)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    assert check('9.19','.28207','.59849','.93356','.00073',6,78,45)>F(1,10**5)
