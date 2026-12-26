"""Exact bracket checks on four ribbons by cap matchings, Python 3."""
from fractions import Fraction
from collections import defaultdict

def pairing(*pairs):
    p=[None]*(2*len(pairs))
    for i,j in pairs:
        p[i], p[j] = j,i
    return tuple(p)

disk = pairing((0,7),(1,2),(3,4),(5,6))
caps = pairing((0,3),(1,2),(4,7),(5,6))

def crossing(m, i, a, delta):
    i -= 1
    j = i+1
    acc = defaultdict(int)
    for p,coeff in m.items():
        acc[p] += coeff*a
        if p[i] == j:
            acc[p] += coeff*delta/a
        else:
            p2=list(p)
            p2[p[i]], p2[p[j]] = p[j],p[i]
            p2[i],p2[j] = j,i
            acc[tuple(p2)] += coeff/a
    return acc

def loops(p,q):
    # Count connected components of the union of two matchings.
    unseen=set(range(len(p)))
    n=0
    while unseen:
        i = next(iter(unseen))
        n += 1
        while i in unseen:
            unseen.remove(i)
            unseen.remove(p[i])
            i = q[p[i]]
    return n

def value(word, a):
    if isinstance(a,int): a=Fraction(a)
    delta=-(a**2+a**(-2))
    m = {disk:1}
    for s in word:
        i = abs(s)*2
        for k in [i,i-1,i+1,i]:
            m=crossing(m,k,a if s>0 else 1/a,delta)
    return sum(coeff*delta**(loops(p,caps)-1) for p,coeff in m.items())

if __name__ == '__main__':
    for w in [[2],[1,1,2,2,-1,-1,-2,-2,2],[1,1,2,2,-1,-1,-2,-2,-2]]:
        print(w, value(w,2))

class Jet:
    N = 5
    def __init__(self,x):
        if isinstance(x,Jet): self.c=x.c
        elif isinstance(x,tuple): self.c=x
        else: self.c=(x,)+(0,)*(self.N-1)
    def __neg__(self):
        return Jet(tuple(-x for x in self.c))
    def __add__(self,other):
        return Jet(tuple(x+y for x,y in zip(self.c, Jet(other).c)))
    __radd__=__add__
    def __mul__(self,other):
        c=Jet(other).c
        return Jet(tuple(sum(self.c[i]*c[j-i] for i in range(j+1)) for j in range(self.N)))
    __rmul__=__mul__
    def __truediv__(self,other):
        c=Jet(other).c
        assert c[0]==1
        r=[]
        for j in range(self.N):
            r.append(self.c[j]-sum(c[j-i]*r[i] for i in range(j)))
        return Jet(tuple(r))
    def __rtruediv__(self,other):
        return Jet(other)/self
    def __pow__(self,n):
        if n<0:
            return (1/self)**(-n)
        r=Jet(1)
        for i in range(n):
            r *= self
        return r

def family(n,m):
    def pw(s,i): return [s if i>=0 else -s]*(2*abs(i))
    return pw(1,n)+pw(2,m)+pw(1,-n)+pw(2,-m)+[2]

if __name__ == '__main__':
    for n,m in [(1,1),(1,-1),(-1,1),(-1,-1),(2,1),(1,2),(2,3)]:
        print(n,m,value(family(n,m),Jet((1,1,0,0,0))).c)

def adjoint(word,a):
    a=Fraction(a)
    d=a**4+1+a**(-4)
    f=d*d-d-1
    B=d*(d-1)
    F=((1/d,1,f/d),(1/d,1-1/(d-1),-f/B),(1/d,-1/(d-1),1/B))
    lam=(a**(-8),-a**(-4),a**4)
    def rotate(v): return tuple(sum(x*y for x,y in zip(row,v)) for row in F)
    def cross(v,sign): return tuple(x*y**sign for x,y in zip(v,lam))
    e=(1,0,0)
    assert rotate(cross(rotate(e),1))==cross(rotate(e),-1)
    for s in reversed(word):
        if abs(s)==2: e=rotate(e)
        e=cross(e,1 if s>0 else -1)
        if abs(s)==2: e=rotate(e)
    return 1+d/(d+1)*(1+d*(e[0]+(d-1)*e[1]))

if __name__=='__main__':
    for w in ([2],family(1,1),family(-1,1),family(2,-1),family(1,1)[:-1]+family(-1,-1)):
        for a in (2,3,Fraction(1,2)):
            assert adjoint(w,a)==value(w,a), (w,a,adjoint(w,a),value(w,a))
    print('All adjoint comparisons passed.')
