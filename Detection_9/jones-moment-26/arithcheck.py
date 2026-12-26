"""Checks for arith.md, using only Python and the Note 17 bracket code."""
from pathlib import Path
from runpy import run_path
from itertools import product

cut = run_path(str(Path(__file__).with_name("check_cuts.py")))
cc = cut["cc"]
Poly, ONE, D = (cc[key] for key in ("Poly", "ONE", "D"))
NEG, T = Poly({0:-1}), Poly({2:1})
S = D*D
V = ONE+NEG*S


def at(f, x, p):
    assert all(j%2 == 0 for j in f)
    return sum(a*pow(x, j//2, p) for j,a in f.items()) % p


def separation():
    u = cc["stack"](cc["rational"](3,1), cc["rational"](4,1))
    assert cut["abs_resultant"](*map(cut["coefficients"], u)) == 1
    a,b = u
    c = b*Poly({-1:1})
    A, B = T*c+NEG*(ONE+T)*a, a+NEG*(ONE+T)*c
    delta = A*a.star()+B*c.star()
    h = cc["glue"](u, tuple(q.star() for q in u))
    assert delta == Poly({1:1})*h
    f = Poly({12:1,10:-1,4:-1,2:1,0:-1})
    assert ONE+NEG*D*h == V*f*f.star()
    # Exhaust all monic binary divisors of degree <=3 with nonzero constant.
    f2 = sum(1<<(j//2) for j in f)
    for d in range(1,4):
        for i in range(1<<(d-1)):
            g = (1<<d) | (2*i+1)
            r = f2
            while r.bit_length()>d:
                r ^= g << (r.bit_length()-d-1)
            assert r
    p, x = 89, 71
    vals = [at(q,x,p) for q in (delta,A,B,a.star(),c.star(),f,f.star())]
    assert vals == [0,57,43,35,84,6,29]
    assert [pow(j,44,p) for j in (-1,x,35*pow(43,-1,p),*vals[-2:])] == [1,1,1,88,88]
    print("R(3,1)R(4,1), resultant magnitude 1, mod 89 at 71", vals)


def row(word, t, sel=None, p=101):
    """The ordinary gluing row or the determinant row at crossing sel."""
    h = pow(t,-1,p)
    a, c, div = 1, 0, 1
    for i,step in enumerate(word, 1):
        t0 = t if step == "U" else h
        weight = 1
        if i == sel:
            weight = -t0
            div = (1+t0+t0*t0)%p
        if step == "U":
            c = (c+weight*(a-(1+t)*c))%p
        else:
            a = (a+weight*(c-(1+h)*a))%p
    return tuple(value*pow(div,-1,p)%p for value in
                 (t*c-(1+t)*a, a-(1+t)*c))


def det(matrix,p):
    if not matrix:
        return 1
    return sum((-1)**j*z*det([r[:j]+r[j+1:] for r in matrix[1:]],p)
               for j,z in enumerate(matrix[0])) % p


def patches():
    p,t = 101,2
    h = pow(t,-1,p)
    v = (-1-t-h)%p
    word = "ULUL"
    def center(i,x):
        m,n = row(word,x)
        u,w = row(word,x,i)
        return u*pow(n*u-m*w,-1,p)%p
    centers = [[center(i,t),center(i,h),1] for i in (1,3,4)]
    print(word, centers, "det",det(centers,p))
    assert det(centers,p)==34
    word = "ULULU"
    def tensor(i):
        return [a*b%p for a,b in product(row(word,t,i),row(word,h,i))]
    m = tensor(None)
    matrix = [[(a-v*b)%p for a,b in zip(m,tensor(i))] for i in (1,3,4,5)]
    print(word,matrix,"det",det(matrix,p))
    assert det(matrix,p)==35 and m==[59,43,7,77]
    s = (1-v)%p
    weights = (1,73,56,99)
    solution = (1,98,52,49)
    assert all(sum(a*b for a,b in zip(weights,col))%p == s*r%p
               for col,r in zip(zip(*matrix),m))
    assert all(sum(a*b for a,b in zip(solution,r))%p==s for r in matrix)
    assert (solution[0]*solution[3]-solution[1]*solution[2])%p==3
    print("Unit relation coefficients", weights, "equal-value determinant", 3)
    # Independently check all rows on the tensor of the two basis fillings
    # using ordinary tangle operations and reflected doubling.
    for i in (1,3,4,5):
        exts = []
        for e,g in ((1,0),(0,1)):
            w = (Poly({1:1}) if e else cc["ZERO"], ONE if g else cc["ZERO"])
            for l in reversed(word[i:]):
                w = cc["twist"](w,1) if l=="U" else cc["shear"](w,1)
            u = cc["I"]
            for l in word[:i-1]:
                u = cc["twist"](u,1) if l=="U" else cc["shear"](u,1)
            if word[i-1]=="L":
                w,u = w[::-1],u[::-1]
            exts.append(cc["stack"](u,w))
        vals = [at(D*cc["glue"](a,tuple(q.star() for q in b)),t,p)
                for a,b in product(exts,exts)]
        assert vals == [(a-v*b)%p for a,b in zip(m,tensor(i))]
    print("Direct agreement of all 16 reflected pairings")


if __name__=="__main__":
    assert __debug__
    separation()
    patches()
