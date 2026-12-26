"""All conjugate powers and all braid returns, by first derivatives."""
import runpy
from pathlib import Path

refs = runpy.run_path(str(Path(__file__).resolve().parent/'explore.py'))
u, T, inv, B = (refs[k] for k in ('u','T','inv','B'))
exact, pair, matrix = (refs[k] for k in ('exact','pair','matrix'))

def jet(pol,q):
    values, derivatives = [], []
    for h,entry in zip([0,-1,1,0],pol):
        x=y=0
        for k,c in entry.items():
            assert k%2==0 and (-k//2+h)%2==0
            m=(-k//2+h)//2
            v=c*(-1 if q==1 and m%2 else 1)
            x+=v
            y+=m*v*q
        values.append(x)
        derivatives.append(y)
    return tuple(values),tuple(derivatives)

def expected_M(n,q):
    if q==1:
        return ((0,0,98*n,1-294*n),
                (117600*n,-329280*n,294*n*n+80689*n+1,-882*n*n-225847*n))
    return ((0,0,-2,1),(0,0,7*n+1,-5*n))

def expected_N(n,q):
    if q==1:
        return ((0,0,0,1),
                (117600*n-2304960*n*n,23520*n,1+80640*n-1622880*n*n,3+16612*n))
    return ((0,0,2,-1),(0,0,-7-56*n,3+100*n))

def check_first_terms():
    assert exact({(pair(5,4),0):1},B)=={(pair(5,4),-4):1}
    print('high generator eigenvalue A^(-4)')
    for n in list(range(13))+[-1,-2]:
        w=u+(T if n>=0 else inv(T))*abs(n)+inv(u)
        p=matrix(w)
        for q in (1,-1):
            J=jet(p,q)
            assert J==expected_M(n,q),(n,q,J)
            t=((q,1,0,1),(1,0,0,0))
            r=((1,0,1,q),(0,0,0,-1))
            s=((1,0,-q,q),(0,0,-1,1))
            mul,powj=refs['mjet'],refs['mexp']
            N=mul(mul(J,powj(t,3)),powj(s if n>=0 else r,98*abs(n)))
            assert N==expected_N(n,q),(n,q,N)
            for i in (0,1):
                for j in (0,1):
                    f,g=mul(mul(N,powj(t,i)),powj(r,j))
                    if q==-1:
                        assert -(g[0]+g[3])==(f[0]+f[3])*(i-j+3+(100 if not i else -44)*n)
    print('M, N and signs at q=1,-1 checked for n=0,...,12 and n=-1,-2')

def check_congruences():
    assert all(x%3360==0 for x in (117600,2304960,23520,80640,1622880))
    assert [(16612-c)%3360 for c in (100,-44)]==[3072,3216]
    print('uniform congruences verified')

if __name__=='__main__':
    if not __debug__: raise SystemExit('Enable assertions')
    check_first_terms()
    check_congruences()
