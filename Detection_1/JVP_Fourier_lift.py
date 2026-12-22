#!/usr/bin/env python3
"""Exact checks for the near-half correlation lift and the rank-four example.

Python 3.10+, standard library, run beside JVP_layer_check.py.
Integers in Q(zeta_5) are represented modulo 1+x+x^2+x^3+x^4.
The costs and final numerical correlations alone use floating-point output.
"""
from collections import Counter
from itertools import combinations, product
from math import comb, cos, pi, sqrt
from cmath import exp
from JVP_layer_check import check, edges, rank_mod5, signed_edges


ZERO = (0, 0, 0, 0)
OMEGA = tuple(tuple(int(i == j) for i in range(4)) for j in range(4)) + (
    (-1, -1, -1, -1),)
ONE = OMEGA[0]


def w(j):
    return OMEGA[j % 5]


def add(*terms):
    z = [0]*4
    for term in terms:
        for i, a in enumerate(term):
            z[i] += a
    return tuple(z)


def scale(a, z):
    return tuple(a*b for b in z)


def mul(z1, z2):
    h = [0]*5
    for j, a in enumerate(z1):
        for k, b in enumerate(z2):
            h[(j+k) % 5] += a*b
    return tuple(v-h[4] for v in h[:4])


def absvalue(z):
    return abs(sum(t*exp(2j*pi*j/5) for j,t in enumerate(z)))


def inverse_scaled(a, b):
    """5/(w(a)-w(b)), an algebraic integer."""
    check((a-b) % 5 != 0)
    poly = add(*(scale(4-i, w((b-a)*i-a)) for i in range(4)))
    check(mul(poly, add(w(a),scale(-1,w(b))))==scale(5,ONE))
    return poly


# Each tuple (j,p) uses 1+2j crossings in an odd box plus 2p curls.
# Entries are the coefficients of B^j Z^(2p) for each kernel.
K0 = {(0,0):1}
K1 = {(2,0):1, (1,1):-2, (1,0):4, (0,2):1, (0,1):-4, (0,0):2}
K2 = {(1,0):1, (0,1):-1, (0,0):2}


def choices(c,d):
    """Return 25 times each synthesis coefficient indexed by (j,p,T)."""
    ans = {}
    for kernel, squares in ((K0,(1,)),(K1,(0,4)),(K2,(1,4))):
        a = squares[0]
        ga = w(c*d*a)
        ra = c*(a-1)
        if len(squares)==1:
            beta = ZERO
        else:
            b = squares[1]
            beta = mul(add(ga,scale(-1,w(c*d*b))),inverse_scaled(ra,c*(b-1)))
        alpha = add(scale(5,ga),scale(-1,mul(beta,w(ra))))
        for (j,p),coeff in kernel.items():
            for T,v in enumerate((alpha,beta)):
                key = j,p,T
                ans[key] = add(ans.get(key,ZERO),scale(coeff,v))
    check(sum(map(absvalue,ans.values()))<25*18)
    return {key:v for key,v in ans.items() if v!=ZERO}


def local():
    # Each physical term includes the true within-box correction u^2-1.
    for c,d in product(range(1,5),range(5)):
        law = {}
        for (j,p,T),coeff in choices(c,d).items():
            for spins in product((-1,1),repeat=1+2*j+2*p):
                u = sum((-1)**i*spins[i] for i in range(1+2*j)) % 5
                key = sum(spins),u
                t = mul(coeff,w(c*T*(u*u-1)))
                law[key] = add(law.get(key,ZERO),t)
        expected = {(h,u): scale(5,w(c*d*u*u)) for h in (-1,1) for u in range(5)}
        check({k:v for k,v in law.items() if v!=ZERO}==expected,c,d)
    print("All 20 local interpolations verified exactly in Z[zeta_5].")


def expand(s, two_boxes, diagram):
    # Start with (0,1,2)^2 plus two curls. In a box the second occurrence
    # runs forward for parallel travel and backward for antiparallel.
    signs = []
    letters = []
    parallel = []
    curls = 2
    for i,sign in enumerate(s):
        j,p,T = two_boxes[i] if i<2 else (0,0,0)
        letters.append(tuple(range(len(signs),len(signs)+1+2*j)))
        signs.extend(sign*(-1)**a for a in range(1+2*j))
        parallel.append(diagram=="D" and T)
        curls += 2*p
    word = tuple(x for block in letters for x in block)
    word += tuple(x for par,block in zip(parallel,letters,strict=True)
                  for x in (block if par else block[::-1]))
    for _ in range(curls):
        word += (len(signs),)*2
        signs.append(1)
    return word,signs


def actual_hist(boxpair):
    D = expand((1,-1,1),boxpair,"D")
    E = expand((-1,-1,1),boxpair,"E")
    # Both starting two-braids have exponent sum +/-1. The odd boxes
    # cancel back to the single crossings. Thus both centers have f=0.
    M = [a-b for a,b in zip(signed_edges(*D),signed_edges(*E),strict=True)]
    n = len(D[1])
    pairs = [(i,j,d) for (i,j),d in zip(edges(n),M,strict=True) if d]
    hist = [0]*5
    for mask in combinations(range(n),(n-1)//2):
        S = set(mask)
        cut = sum(d for i,j,d in pairs if (i in S)!=(j in S))
        check(cut % 2==0)
        hist[(3*cut//2)%5] += 1
    return hist


def global_check():
    # M_01=-2, M_02=2, all other upper triangle entries zero.
    # Q has d_0=3 and all other diagonal entries zero, so
    # u^T Q u = 3u_0^2 -4u_0(u_1-u_2). The complete sum over u_0,u_1
    # at fixed u_2 is 5. The constant 1^T M 1 vanishes.
    check(rank_mod5([[3,-2,2],[-2,0,0],[2,0,0]])==2)
    hist = {}
    for t in range(1,5):
        c = (-3*t*pow(8,-1,5))%5
        total = ZERO
        for a,wa in choices(c,3).items():
            for b,wb in choices(c,0).items():
                if (a,b) not in hist:
                    hist[a,b] = actual_hist((a,b))
                part = add(*(scale(f,w(t*j)) for j,f in enumerate(hist[a,b])))
                total = add(total,mul(mul(wa,wb),part))
        check(total==scale(comb(5,2)*25**2//5,ONE),t,total)
    print(f"All four global identities, {len(hist)} physical diagram pairs "
          f"and {sum(map(sum,hist.values()))} masks verified.")


def rank_four_hist(m):
    # The two products ab and de of signed spin sums have identical
    # bivariate distributions by weight and residue.
    pair = Counter()
    for i,j in product(range(m+1),repeat=2):
        pair[i+j,(m-2*i)*(m-2*j)%5] += comb(m,i)*comb(m,j)
    hist = [0]*5
    k = 2*m-1
    c = -3*pow(8,-1,5)
    for (i,j),cnt in tuple(pair.items()):
        for z in range(5):
            hist[(4*c*(j-z))%5] += cnt*pair[k-i,z]
    check(sum(hist)==comb(4*m,k))
    if m<=4:
        # A word for K_{2m,2m} with positions in X+, Y-, X-, Y+.
        X = tuple(range(m))+tuple(range(2*m,3*m))
        Y = tuple(range(m,2*m))+tuple(range(3*m,4*m))
        word = X+Y+X[::-1]+Y[::-1]
        signs = lambda a,b,c,d: [x for x in (a,b,c,d) for _ in range(m)]
        D = signs(1,1,-1,1)
        E = signs(1,-1,1,1)
        M = [[0]*(4*m) for _ in range(4*m)]
        for (i,j),a,b in zip(edges(4*m),signed_edges(word,D),
                             signed_edges(word,E),strict=True):
            M[i][j] = M[j][i] = a-b
        check(rank_mod5(M)==rank_mod5([[M[i*m][j*m+1]
                                        for j in range(4)] for i in range(4)])==4)
        brute = [0]*5
        for mask in combinations(range(4*m),k):
            S = set(mask)
            cut = sum(M[i][j] for i in S for j in range(4*m) if j not in S)
            brute[(3*cut//2)%5] += 1
        check(hist==brute)
    return hist


def rank_four():
    # Directly verify the affine translation giving complete cancellation.
    for a,b,d in product(range(5),repeat=3):
        e = (2-a-b-d)%5
        check((4*((a+1)*(b+1)-(d-1)*(e-1)-(a*b-d*e))-8)%5==0)
    print("Rank-four fixed pair: exact residue counts with rounded correlations.")
    for m in (2,3,4,8,12,16,32,62,128):
        hist = rank_four_hist(m)
        N = sum(hist)
        if m in (2,12,62):
            check(N%5==1 and len(set(hist))>1)
        bound = (620/25)*(2**(4*m)/N)*cos(pi/10)**(2*m)
        # Cyclotomic cancellations are performed on integers before rounding.
        values = [absvalue(add(*(scale(q,w(t*j)) for j,q in enumerate(hist))))/N
                  for t in (1,2)]
        check(max(values)<=bound*(1+1e-10))
        print(f"m={m:3d}, |gamma_1|={values[0]:.6g}, |gamma_2|={values[1]:.6g}")


def spread():
    # A closed two-braid of exponent 1 against curls. Completing the
    # signed clique diagonal gives a single linear form with m+1 positive
    # and m negative coefficients. Its affine span is F_5 and g=m.
    print("Original pair: rank one and nondegenerate projected law.")
    for m in (4,16,128,512):
        n = 2*m+1
        k = m
        N = comb(n,k)
        hist = [0]*5
        for i in range(m+1):
            u = 1-2*(i-(k-i))
            hist[u*u%5] += comb(m+1,i)*comb(m,k-i)
        check(sum(hist)==N)
        bound = 4*(2**n/N)*cos(pi/10)**m
        for c in range(1,5):
            exact = add(*(scale(q,w(c*r)) for r,q in enumerate(hist)))
            gau = add(*(w(c*a*a) for a in range(5)))
            check(abs(absvalue(gau)-sqrt(5))<1e-12)
            delta = add(scale(5,exact),scale(-N,gau))
            # Divide before converting large cyclotomic integers to floats.
            error = absvalue(tuple(y/(5*N) for y in delta))
            check(error <= bound*(1+1e-10))
        print(f"m={m}: unprojected vs projected error {error:.5g}, bound {bound:.5g}")



if __name__ == "__main__":
    local()
    global_check()
    rank_four()
    spread()
