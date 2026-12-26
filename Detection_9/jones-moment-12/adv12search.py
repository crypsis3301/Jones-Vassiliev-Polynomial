"""Optional discovery script. The proof needs only adv12check.py.
Run with python3 -B adv12search.py to allow importing its sibling.
The quick braid coloring calculation is used for search only.
"""
import random
from adv12check import inc, inv, windows, inverse, W, certificate


def reduce(word):
    """Cancel inverse neighbors after commuting disjoint generators cyclically."""
    word = word[:]
    while word:
        for k,x in enumerate(word):
            j = (k+1)%len(word)
            while abs(abs(word[j])-abs(x))>1:
                j = (j+1)%len(word)
            if word[j] == -x:
                word = [y for i,y in enumerate(word) if i not in (k,j)]
                break
        else:
            break
    return word


def first(k):
    word = []
    for i,j,m in [(-3,-2,0),(4,3,2),(-1,-2,3),(2,3,0)]:
        q = [m]*3 if m else []
        word += q+[-j,i,j,i,-j]*k+inv(q)
    return reduce(word + [1,2,3,4])


def braidentry(r,w):
    assert r%2 == 1
    I = [[int(j==i) for j in range(r)] for i in range(r)]
    M = [row[:] for row in I]
    for g in w:
        k=abs(g)-1
        d = [x-y for x,y in zip(M[k],M[k+1])] if g>0 else [y-x for x,y in zip(M[k],M[k+1])]
        for j in (k,k+1):
            M[j]=[x+y for x,y in zip(M[j],d)]
    # Regularized matrix I-M+ones*alt
    v = [(-1)**j for j in range(r)]
    m = [[x-y+z for x,y,z in zip(row,b,v)] +row for row,b in zip(I,M)]
    # fraction-free Gauss
    last=1
    for i in range(r):
        k=next(j for j in range(i,r) if m[j][i])
        m[i],m[k]=m[k],m[i]
        a=m[i][i]
        for j in range(r):
            if i!=j:
                b=m[j][i]
                m[j]=[(a*x-b*y)//last for x,y in zip(m[j],m[i])]
        last=a
    assert abs(last)==1
    R = [[x*last for x in row[r:]] for row in m]
    inp=[]
    outp=[]
    F=[row[:] for row in I]
    for g in w:
        k=abs(g)-1
        s=1 if g>0 else -1
        l=-s if k%2==0 else 1
        u=[x-y for x,y in zip(F[k],F[k+1])]
        inp.append([l*z for z in u])
        for j in (k,k+1):
            F[j]=[x+s*y for x,y in zip(F[j],u)]
        d=[row[k]+row[k+1] for row in R]
        outp.append([l*z for z in d])
        for row,z in zip(R,d):
            row[k]-=s*z
            row[k+1]+=s*z
    def entry(i,j):
        if i>j:
            i,j=j,i
        t = sum(x*y for x,y in zip(inp[j],outp[i]))
        if i==j and w[i]%2:
            t+=1 if w[i]>0 else -1
        return t
    return entry


def test(r,w):
    edges,pairs=inc(r,w)
    e=braidentry(r,w)
    f=inverse(edges)
    for i in range(len(w)):
        for j in range(i,len(w)):
            assert (e(i,j)-f(i,j))%1000000007 == 0,(i,j,w[i],w[j],e(i,j),f(i,j))

def defects(r,w):
    out = []
    for idx,vals in windows(r,w,entry=braidentry(r,w)):
        if any(x in (-1,1) for x in vals):
            out.append(idx)
    return out


def gyrate(w,r,k):
    g=w[k]
    i=abs(g)
    j=random.choice([x for x in (i-1,i+1) if 1<=x<r])
    if random.random()<.35:
        # conjugate by a commuting generator
        xs = [x for x in range(1,r) if abs(x-i)>1]
        if not xs: return w
        z=random.choice(xs)*random.choice((-1,1))
        return w[:k]+[z]+[g]+[-z]+w[k+1:]
    s=random.choice((-1,1))
    a=[s*j,s*i]
    return w[:k]+a+[j*(1 if g>0 else -1)]+inv(a)+w[k+1:]

def improve(r,w,tries,temp=.25,costlen=.045):
    acts = defects(r,w)
    for gen in range(tries):
        if not acts: break
        v=w[:]
        cuts = random.choice(acts)
        i=random.choice(cuts)
        if random.random()<.3:
            i=(i+random.randint(-5,5))%len(w)
        for _ in range(random.randint(1,7)):
            v=gyrate(v,r,i)
            i=min(max(0,i+random.randint(-1,5)),len(v)-1)
        v=reduce(v)
        if v==w: continue
        choices=defects(r,v)
        delta =len(choices)-len(acts) + costlen*(len(v)-len(w))
        if delta < 0 or random.random()<temp**delta:
            w,acts = v,choices
    return w


if __name__ == '__main__':
    random.seed(77155)
    result = improve(5,first(4),1800,.085,.074)
    assert result == W
    test(5,result)
    certificate()
