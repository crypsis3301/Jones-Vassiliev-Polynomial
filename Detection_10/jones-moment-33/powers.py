"""Power and commutator certificates for W30.
Only the usual library and the sibling archived braid definitions are needed.
"""
from itertools import product
from math import lcm
from pathlib import Path
from runpy import run_path
import sys

here = Path(__file__).resolve().parent
lib = run_path(str(here/'verify.py'))
archive = Path(sys.argv[1]) if len(sys.argv)>1 else here.parents[1]
data = run_path(str(archive/'01-applications/JVP_check.py'))
W,P = data['W30'],data['P']
specs = [(2,5,1,2,1),(3,3,-1,1,-1),(5,3,1,1,1)]

def exponent(p,d):
    # A semisimple eigenvalue has degree <= 19 over F_{p^d}.
    # Unipotent Jordan blocks have size <= 19.
    a = 1
    while a<19:
        a *= p
    return a*lcm(*(p**(d*j)-1 for j in range(1,20)))

def certificate(f,n,commute=None):
    add,mul = f.add,f.mul
    g = lib['generators'](f,3)
    basis = list(product(range(3),repeat=4))
    tr = 0
    for wt in range(9):
        block = [s for s in basis if sum(s)==wt]
        m = len(block)
        assert m<=19
        ids = {s:i for i,s in enumerate(block)}
        ident = [[int(i==j) for i in range(m)] for j in range(m)]
        ops = {}
        for a in set(W+P):
            i = abs(a)-1
            local = g[1 if a>0 else -1]
            ops[a] = [[(ids[s[:i]+b+s[i+2:]],mul[c]) for b,c in local[s[i:i+2]].items()]
                      for s in block]

        def multiply(A,B):
            C = [[0]*m for _ in range(m)]
            for r,row in zip(C,A):
                for v,b in zip(row,B):
                    if v:
                        times = mul[v]
                        for j,h in enumerate(b):
                            r[j] = add[r[j]][times[h]]
            return C

        def braid(word):
            A = ident
            for a in word:
                B = [[0]*m for _ in range(m)]
                for r,row in zip(B,A):
                    for v,op in zip(row,ops[a]):
                        if v:
                            for j,times in op:
                                r[j] = add[r[j]][times[v]]
                A = B
            return A

        def power(A,k):
            B = ident
            while k:
                if k&1:
                    B = multiply(B,A)
                A = multiply(A,A)
                k >>= 1
            return B

        A,B = braid(W),braid(P)
        U = power(A,n)
        if commute:
            T = braid(commute)
            assert power(T,f.q-1)==ident
            Ui = power(braid(data['inverse'](W)),n)
            Ti = braid(data['inverse'](commute))
            assert multiply(U,Ui)==multiply(T,Ti)==ident
            U = multiply(multiply(U,T),multiply(Ui,Ti))
        C = multiply(U,B)
        for j in range(m):
            tr = add[tr][mul[C[j][j]][f.power(f.t,4-wt)]]
    dim = add[mul[f.delta][f.delta]][f.neg[1]]
    return mul[mul[tr][f.power(f.t,3)]][f.inv[dim]]

if __name__=='__main__':
    assert __debug__
    E = lcm(*(exponent(p,d) for p,d,*_ in specs))
    M = E
    for p in (2,3,5):
        while M%p==0:
            M //= p
    N = E//M
    print('N0',N,'digits of coprime part',len(str(M)),flush=True)
    assert data['strands'](W)[0]==list(range(4))
    assert sum(1 if i>0 else -1 for i in W)==0
    B = data['minus_identity'](data['burau'](W))
    assert data['content'](B)==30
    for j in range(7):
        assert not any(map(any,data['matrix_jet'](B,j)))
    assert data['jet'](data['trace_jones_diff'](W,P),7)==23040
    print('W pure, writhe 0, Burau difference content 30, jet vanishes through 6.')
    print('V(WP)-1 coefficient at (q-1)^7 is 23040.',flush=True)
    T = data['F']*2
    R = E
    for p in (2,3,5,13,31):
        while R%p==0:
            R //= p
    deep = E//R
    print('Smooth part for the commutator',deep,flush=True)
    assert deep == 678974400
    J = data['matrix_jet'](B,7)
    L = data['matrix_jet'](data['burau'](T),1)
    C = data['matrix_jet'](data['burau'](P),0)
    assert data['std'](J) == [[15360,30720,69120],[30720,-15360,-15360],[69120,-15360,0]]
    assert data['std'](L) == [[0,0,0],[0,0,2],[0,2,0]]
    # Unlike J and L the permutation fixes v with eigenvalue one.
    R = data['mul'](data['mul'](data['H'],C),data['H'])
    assert R == [[4,0,0,0],[0,0,0,4],[0,0,-4,0],[0,-4,0,0]]
    traces = []
    for _ in range(4):
        traces.append(data['trace'](data['mul'](J,C)))
        J = data['bracket'](J,L)
    assert traces==[15360,-122880,122880,-491520]
    print('Trace coefficients j=0,...,3',traces,flush=True)
    for spec,u,c in zip(specs,(31,6,70),(22,11,80)):
        f = lib['Field'](*spec)
        v = certificate(f,N)
        y = certificate(f,deep,T)
        print('field',f.q,'encoded J3 for power',v,'commutator',y,flush=True)
        assert v==u and y==c
