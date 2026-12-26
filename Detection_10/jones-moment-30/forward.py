"""Exact Laurent check for the isometry M in forward.md. Standard library only."""
from itertools import product
from collections import defaultdict

def add(*terms):
    out=defaultdict(int)
    for term in terms:
        for k,c in term.items():
            out[k]+=c
    return {k:c for k,c in out.items() if c}

def mul(f,g):
    out=defaultdict(int)
    for i,a in f.items():
        for j,b in g.items():
            out[i+j]+=a*b
    return {k:c for k,c in out.items() if c}

def neg(f): return {i:-a for i,a in f.items()}
def bar(f): return {-k:a for k,a in f.items()}
def deriv(f): return sum(k*a for k,a in f.items())
def t(n): return {2*n:1}
one=t(0)
zero={}
d={1:1,-1:1}
D=mul(d,d)
L=add(t(1),t(-1))
def divd(f):
    out={}
    if not f: return out
    a=f
    while a and max(a)>=min(f)+2:
        m=max(a)-1
        out[m]=a[m+1]
        a=add(a,mul(d,{m:-out[m]}))
    assert not a
    return out

def diag(*v):
    return [[a if i==j else zero for j in range(len(v))] for i,a in enumerate(v)]
def adj(M):return [[bar(a) for a in row] for row in zip(*M)]
def prod2(M,N):
    assert len(M[0])==len(N)
    return [[add(*(mul(a,b) for a,b in zip(row,col))) for col in zip(*N)] for row in M]
def prod(*mats):
    A=mats[0]
    for B in mats[1:]: A=prod2(A,B)
    return A
def plus(M,N):return [[add(a,b) for a,b in zip(row,col)] for row,col in zip(M,N)]
def minus(M):return [[neg(a) for a in row] for row in M]

# (t^3-1)/(L+1) = t(t-1)
s=add(t(2),neg(t(1)))
R=[[add(one,mul(L,s)),s],[mul(L,s),add(one,s)]]
Rinv=[[add(one,mul(L,bar(s))),bar(s)],[mul(L,bar(s)),add(one,bar(s))]]
I2=diag(one,one)
H=diag(L,one)
assert prod(R,Rinv)==I2
assert prod(adj(R),H,R)==H
G=[[D if i==j else one if (i<2)==(j<2) else d for j in range(5)] for i in range(5)]
# d times F and C, restricted to r,w1
F=[[{0:-2},neg(one)],[neg(D),zero],[d,d],[d,zero],[d,zero]]
C=[[zero,neg(one),zero,zero,zero],[zero,one,d,zero,zero]]
assert prod(C,F)==diag(D,D)
I5=diag(*[one]*5)
for n in (1,2,-1):
    B=prod(R,diag(one,t(2*n)),Rinv,diag(one,t(-98*n)))
    assert prod(adj(B),H,B)==H
    delta=prod(F,plus(B,minus(I2)),C)
    M=plus(I5,[[divd(divd(a)) for a in row] for row in delta])
    assert prod(adj(M),G,M)==G
    assert all(M[i][0]==I5[i][0] for i in range(5))
    assert all(sum(M[i][j].values())==int(i==j) for i,j in product(range(5),repeat=2))
    assert all(all(k%2==int((i<2)!=(j<2)) for k in M[i][j]) for i,j in product(range(5),repeat=2))
    assert all(prod(G,M)[0][j]==G[0][j] for j in range(5))
    assert deriv(M[0][1])==48*n
    print('n =',n,', forbidden derivative =',deriv(M[0][1]),', verified exact isometry')

# Extra cancellation for an integral six-strand Temperley-Lieb element.
def divide(f,g):
    assert g[max(g)]==1
    a=f
    out={}
    while a and max(a)-min(a)>=max(g)-min(g):
        m=max(a)-max(g)
        out[m]=a[max(a)]
        a=add(a,mul(g,{m:-out[m]}))
    assert not a
    return out

def scale(f,M):return [[mul(f,a) for a in row] for row in M]

J=diag(neg(one),one)
def conjtwist(k):
    return prod(R,diag(one,t(2*k)),Rinv)

D1=add(D,neg(one))
for n in (6,-6,12):
    B=prod(conjtwist(n),J,conjtwist(-7*n),J,diag(one,t(-84*n)))
    assert prod(adj(B),H,B)==H
    delta=prod(F,plus(B,minus(I2)),C)
    M=plus(I5,[[divide(a,D) for a in row] for row in delta])
    assert prod(adj(M),G,M)==G
    assert deriv(M[0][1])==48*n
    den=mul(mul(d,D),mul(D1,L))
    num=prod(F,plus(B,minus(I2)),diag(one,L),adj(F))
    A=[[divide(a,den) for a in row] for row in num]
    assert plus(I5,prod(A,scale(d,G)))==M
    assert plus(plus(A,adj(A)),prod(adj(A),scale(d,G),A))==[[zero]*5]*5
    assert all(not row[0] for row in prod(A,G))
    print('n =',n,', integral TL lift, derivative =',deriv(M[0][1]))
