#!/usr/bin/env python3
"""Zero-valuation tables for the three-post motion criterion.

Run with Python 3.10+ and SymPy. The generator matrices are those of
JVP_meridian.tex, Section 2. No numerical specializations are used.
"""
import sympy as s

t = s.Symbol("t")
X = s.Matrix([[-t,t+1,0,0], [0,1/t,0,0], [-t,t,t**2,0], [0,1,0,-t]])
Y = X.extract([0,2,1,3], [0,2,1,3])
C = s.Matrix([[t**2,1-t**2,0,1-t**2], [0,1/t,0,0],
              [0,0,t**2,1-t], [0,0,0,1/t]])
H = s.diag(1,1,1,1/t)
K = s.diag(1,1/t)
S = 1+t+1/t
lam = s.Matrix([[1, -(t+1)/S, -(t+1)/S, -(t*t+t+1+1/t)/S**2]])
lam2 = s.Matrix([[1,-(t+1)/S]])
X2 = s.Matrix([[-t,0],[-t,t**2]])


def ca(m):
    return m.applyfunc(s.cancel)


def leading(m, d):
    z = ca(t**d*m).subs(t, 0)
    assert all(a.is_finite for a in z), (d, z)
    return z


def matrices(U, letters):
    z = dict(zip(letters, U))
    z.update({k.lower(): ca(z[k].inv()) for k in letters})
    return z


B = ca(Y*C*Y.inv())
A = ca(X*B*X.inv())
M3 = matrices([ca(H*m*H.inv()) for m in (A,B,C)], 'ABC')
M2 = matrices([ca(K*m*K.inv()) for m in (
    s.Matrix([[(t**3-t**2+1)/t,(t**2-1)/t],[t*t-t,t]]),
    s.Matrix([[t**2,1-t**2],[0,1/t]]))], 'AB')
posts = matrices([ca(H*m*H.inv()) for m in (X,Y)], 'XY')
rays = dict(A=s.Matrix([1,1]), B=s.Matrix([1,0]), C=s.Matrix([0,1]))
inner = dict(A='AC', B='BA', C='CB', a='CA', b='AB', c='BC')
linked = {'CB','BA','AC','ab','bc','ca'}


def act(z, w):
    r = s.eye(next(iter(z.values())).rows)
    for a in w:
        r = ca(r*z[a])
    return r


def remove(w, letter):
    labels = sorted(set('ABC')-{letter})
    return ''.join(('AB' if a.isupper() else 'ab')[labels.index(a.upper())]
                   for a in w if a.upper() != letter)


def run(w):
    n = len(w)
    if w.isupper():
        pole = 1
        outer = None if n == 1 else (
            dict(C='C', B='A', A='B')[w[0]]+dict(B='B', A='C', C='A')[w[-1]])
    else:
        h,r = divmod(n,3)
        pole = 2*h+1+r
        outer = [dict(a='CC', b='BB', c='AA'), dict.fromkeys('abc'),
                 dict(a='AC', b='CB', c='BA')][r][w[0]]
    return pole, outer, inner[w[0]][0]+inner[w[-1]][1]


def factor(pair):
    if pair is None:
        return s.eye(2)
    x,y = map(rays.get, pair)
    return x*s.Matrix([y[1], -y[0]]).T


def check_runs():
    for a in inner:
        for b in inner:
            if a != b.swapcase():
                assert (inner[a][1] == inner[b][0]) == (a+b in linked)
    count = 0
    for cycle in ['CBA','abc']:
        for offset in range(3):
            u = (cycle*3)[offset:offset+6]
            for n in range(1,7):
                w = u[:n]
                d,o,i = run(w)
                g = act(M3, w)
                pairs = [act(M2, remove(w, a)) for a in 'ABC']
                if n == 3:
                    for m in [g]+pairs:
                        R = m if w.isupper() else m*t**2
                        I = s.eye(m.rows)
                        assert ca((R-I)*(R-t**2*I)).is_zero_matrix
                expected = s.kronecker_product(factor(o),factor(i))
                assert leading(g, d) in (expected,-expected), (w,o,i)
                for m in pairs:
                    leading(m,d)
                count += 1
    print(f"Checked {count} runs, all pair deletions and the triple recurrences.")


def check_rows():
    L = ca(lam*H.inv())
    rows = {'':(0,[1,0,0,0]),'x':(1,[0,0,-1,0]),'y':(1,[0,-1,0,0]),
            'xy':(0,[0,1,0,-1]), 'yx':(0,[0,0,1,-1]),
            'xyx':(1,[1,-1,-1,1])}
    for word,(d,row) in rows.items():
        assert leading(L*act(posts,word), d) == s.Matrix([row])
    leading(lam2*K.inv(),0)
    leading(lam2*X2.inv()*K.inv(),0)
    leading(lam2*X2.inv(),1)
    leading(X2.inv(),2)
    leading(X2,0)
    e = s.eye(4)
    assert leading(posts['X'],1) == (e[:,1]+e[:,3])*e[1,:]
    assert leading(posts['y'],2) == e[:,1]*(e[1,:]-e[0,:])
    print("Checked all six lifts, the X,y generators and two-post rows.")


def check_examples():
    for p in range(1,10):
        cases = [('A'+'CBA'*p+'b'*p+'a'*(p+1)+'c'*p,'BA','CC'),
                 ('c'*p+'b'*p+'CBA'*p+'C'+'a'*p+'c','CB','AC'),
                 ('c'*p+'A'+'CBA'*p+'b'*p+'a'*(p+1),'BB','CA')]
        for word,output,kernel in cases:
            u = []
            for a in word:
                if u and u[-1][-1]+a in linked:
                    u[-1] += a
                else:
                    u.append(a)
            assert {j.upper() for j in u if len(j)==1} == set('ABC')
            assert sum(run(v)[0] for v in u)==6*p+3
            m = s.eye(4)
            for v in u:
                _,o,i = run(v)
                m *= s.kronecker_product(factor(o),factor(i))
            expected = s.kronecker_product(*(factor(j+k) for j,k in zip(output,kernel)))
            assert m in (expected,-expected)
            assert all(word.count(j)==word.count(j.lower()) for j in 'ABC')
    print("Checked the three word constructions through p=9.")


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    check_runs()
    check_rows()
    check_examples()
