"""Review the seven-state count independently of exp11_count and analytic.

The unchanged profile and tree recursions use the Note 04 interval checker.
The extra five-slot test joins only the prescribed arcs of the slot tangles.
Run with python3 -IB jones-moment-11/cr11.py.
"""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import isqrt
from pathlib import Path
import runpy

w,z,c = map(F,('.28986','.51934','.92041'))

def template_bounds(cutoffs=(78,153)):
    # Reuse the older independent certificate with the new input parameters.
    independent = runpy.run_path(str(Path(__file__).resolve().parents[2] / "Detection_7" /
                                     'jones-moment-04' / 'count-review.py'))
    series = independent['series']
    series.__globals__.update(w=w,z=z,c=c)
    N = max(cutoffs)
    cap, lo, hi = series(6,1,N-3)
    _, _, square = series(4,2,42)
    assert 0<w<1 and 0<c<1 and 0<z<1
    result = F(0)
    by_size = {}
    scale = 10**25
    for k,q in independent['counts'](N):
        if k<7:
            assert q==6-k
            continue
        choices = [q*w**k, 3*w**3*hi[k-3]/(k-1)]
        if k<=18:
            choices.append(q*w**k*independent['small'](k+1))
        if k<=45:
            arg = 3*q*w**6*square[k-3]/(k-1)
            upper = F(1+isqrt(int(arg*scale**2)),scale)
            assert upper**2>=arg
            choices.append(upper)
        result += min(choices)
        if k in cutoffs:
            tail = 3*w**3*(cap-sum(lo[:k-2]))/k
            assert tail>0
            by_size[k] = result+tail
            print(k,'tail, size >=7', float(tail), float(by_size[k]),flush=True)
    return by_size

S = range(7)
D,W,B,U = range(4)  # opposite, white pair, black pair, unspecified

@lru_cache(None)
def legal(i,j,k):
    edge = (i,j,k)
    signs = {l%2 for l in edge if l<4}
    if len(signs)<=1:
        return True
    return (6 in edge) or (4 in edge and any(l in (2,3) for l in edge))

def slot_table(x,H):
    R = x*x/(1-2*x)
    E = x*x*(1-x)/((1-2*x)*(1+x))
    O = R-E
    singles = [x,0,0,0]
    exposed = [O/2,O/2,E,H/2]
    rest = [O, 2*(E-x*x), O-2*x**3, w-2*x-4*R-H]
    masses = [singles,singles,exposed,exposed,[0,2*x*x,0,0],[0,0,2*x**3,0],rest]
    assert min(min(row) for row in masses)>=0 and sum(map(sum,masses))==w
    return masses,E,O

def local_bounds(masses):
    # Symmetric matrices are congruent to rational kernels after removing
    # the leg square-roots. Test positive definiteness via Schur complements.
    p = [sum(row)/w for row in masses]
    assert min(p)>0
    a = [[sum(p[k] for k in S if legal(i,j,k)) for j in S] for i in S]
    g = [[sum(p[k]*p[l] for k,l in product(S,repeat=2)
              if legal(i,k,l) and legal(j,k,l)) for j in S] for i in S]
    rows = [sum(a[i][j]*p[j] for j in S) for i in S]
    for n in (1,2):
        assert sum(p[i]*rows[i]**n for i in S)<=(z*c**(4-n))**n
    for kernel,m,sign in ((a,z*c,1),(a,z*c,-1),(g,z**2,1)):
        M = [[(m/p[i] if i==j else 0)+sign*kernel[i][j] for j in S] for i in S]
        for i in S:
            assert M[i][i]>0
            for j,k in product(range(i+1,7),repeat=2):
                M[j][k] -= M[j][i]*M[i][k]/M[i][i]
    def trace(*kernels):
        total = 0
        for indices in product(S,repeat=len(kernels)):
            term = 1
            for i,j,K in zip(indices,indices[1:]+indices[:1],kernels):
                term *= p[i]*K[i][j]
            total += term
        return total
    assert trace(a,a,a)<(z*c)**3
    assert trace(a,a,a,a)<(z*c)**4
    assert trace(a,a,g)<z**4*c**2

@lru_cache(None)
def loop(pairings):
    # 0,...,3 are spokes, 4,...,7 the edges joining i to i+1 mod 4.
    # Endpoints going to the exterior, or to an unknown slot, stop the path.
    center,*ring = pairings
    joins = []
    if center!=U:
        joins = [[(0,2),(1,3)],[(0,1),(2,3)],[(1,2),(3,0)]][center].copy()
    for i,kind in enumerate(ring):
        left,right = 4+(i-1)%4,4+i
        white,black = (right,left) if i%2==0 else (left,right)
        if kind==D:
            joins.append((left,right))
        if kind in (W,B):
            joins.append((i,white if kind==W else black))
    groups = list(range(8))
    for u,v in joins:
        s,t = groups[u],groups[v]
        if s==t:
            return True
        groups = [s if h==t else h for h in groups]
    return False

def five(masses):
    # First sum the state costs for each fixed pairing of a tested pair.
    # The two pairs involve distinct edges of the tetrahedron.
    old = new = 0
    for i in S:
        pair = {}
        for u,v in product(range(4),repeat=2):
            pair[u,v] = sum(masses[j][u]*masses[k][v]
                            for j,k in product(S,repeat=2) if legal(i,j,k))
        for a,b,d,e in product(range(4),repeat=4):
            h = pair[a,b]*pair[d,e]
            if (a,b,d,e)==(D,D,D,D):
                assert all(loop((r,a,b,d,e)) for r in range(4))
                continue
            old += h*sum(masses[i])
            new += h*sum(masses[i][r] for r in range(4) if not loop((r,a,b,d,e)))
    assert 0<new<old
    return old,new

def slacks(x,H,E,O,P,T):
    Y = (w-2*x-4*(E+O)+P)/2
    X = Y-P
    r = O-T
    assert X>H>0 and 0<r<1-Y and T>=0
    h = 1/(1-Y-r)
    # Allow zero or one of each exceptional child, then subtract lengths 0,1.
    all_lengths = h+(E+T)*h**2+2*E*T*h**3
    with_mark = r*(h**2+2*(E+T)*h**3+6*E*T*h**4)+(E+T)*h**2+4*E*T*h**3
    at_least_two = all_lengths-1-Y-E-O
    marks = with_mark-E-O
    return H-2*x/(1-x)*(Y+at_least_two), X-H-at_least_two-marks

def run(d,H,poly):
    x,H = 1/F(d),F(H)
    masses,E,O = slot_table(x,H)
    local_bounds(masses)
    old,new = five(masses)
    result = []
    for variant,v in [('equator',old),('full',new)]:
        gaps = [slacks(x,H,E,O,v+poly,T) for T in (0,2*x**3)]
        print(d,float(H),variant,'five, all, unit',float(v),
              *(tuple(map(float,g)) for g in gaps),flush=True)
        result.append([min(g) for g in gaps])
    return result

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Please enable assertions')
    upper = template_bounds()
    assert upper[78] < F('.001316469')
    for d,H,i in [('9','.000775',0),('8.998','.00076',0),('8.997','.00076',1),
                  ('8.996','.000747',1)]:
        assert run(d,H,upper[78])[0][i]>0
    budget = F('.00127343')
    assert upper[153] < budget
    for d,H,variant,unit in [('8.996','.000743',0,0),('8.994','.000733',0,1),
                              ('8.995','.000737',1,0),('8.993','.000724',1,1)]:
        assert run(d,H,budget)[variant][unit]>F(3,10**6)
