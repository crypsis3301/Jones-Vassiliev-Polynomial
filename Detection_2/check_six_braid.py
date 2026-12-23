"""Six-strand endpoint checks. Require SymPy. Run without -O."""
from itertools import product
from sympy import eye, zeros, Matrix
from fractions import Fraction
from math import lcm

def orbit(start,step):
    out={start:()}
    queue=[start]
    for a in queue:
        for i in range(4):
            b=step(a,i)
            if b not in out:
                out[b]=(i,)+out[a]
                queue.append(b)
    return out
def action(i,a):
    b=list(a)
    b[i]=(b[i]+(b[i-1] if i else 0)-(b[i+1] if i<3 else 0))%3
    return tuple(b)
def step(a,i):
    m,k=a
    return tuple(action(i,v) for v in m),(k+1)%3
zero=tuple(tuple(int(i==j) for j in range(4)) for i in range(4))
group=orbit((zero,0),step)
assert len(group)==155520
# The radical mod 3 is e1+e3+e5. Conjugate the first transvection to the fifth.
word=orbit(zero[0],lambda a,i:action(i,a))[(1,0,1,0)]
print('Conjugator',tuple(i+1 for i in word))

# TL standard modules. -1 denotes a through strand. Matrix arithmetic over Z[zeta].
def states(n,r):
    out=[]
    for steps in product([1,-1],repeat=n):
        if sum(steps)!=r: continue
        stack=[]
        p=[-1]*n
        for j,s in enumerate(steps):
            if s==1: stack.append(j)
            elif stack:
                k=stack.pop()
                p[k]=j
                p[j]=k
            else: break
        else: out.append(tuple(p))
    return out

def generator(L,i):
    n=len(L)
    a,b=eye(n),zeros(n)
    for j,p in enumerate(L):
        k,l=p[i:i+2]
        if k==i+1:
            a[j,j]=0
            b[j,j]=-1
        elif k>=0 or l>=0:
            q=list(p)
            q[i],q[i+1]=i+1,i
            if k>=0: q[k]=l
            if l>=0: q[l]=k
            h=L.index(tuple(q))
            c=lambda p:sum(t for t,v in enumerate(p) if v>t)%2
            assert c(p)!=c(q)
            (a,b)[c(p)][h,j]=1
    return (a,b)
def mul(a,b):
    x,y=a
    u,v=b
    return x*u-y*v,x*v+y*(u+v)
def eq(a):
    return tuple(tuple(v) for v in a)
def cube(a):
    return mul(mul(a,a),a)
def z(a):
    x,y=a
    return -y,x+y
def proj(a):
    return min(eq(a),eq(z(z(a))),eq(z(z(z(z(a))))))
def check(r):
    L=states(6,r)
    n=len(L)
    I=(eye(n),zeros(n))
    gens=[generator(L,i) for i in range(5)]
    for i,g in enumerate(gens):
        assert cube(g)==I
        for j,h in enumerate(gens[:i]):
            if i-j==1: assert mul(mul(g,h),g)==mul(mul(h,g),h)
            else: assert mul(g,h)==mul(h,g)
    def val(w):
        a=I
        for j in w: a=mul(a,gens[j])
        return a
    p=val((0,1,2,3)*5)
    lift=val(word+(0,)+tuple(i for i in reversed(word) for _ in range(2)))
    d=mul(gens[4],mul(lift,lift))
    if r==0:
        assert d==I and p==z(z(I))
        return
    assert proj(mul(p,p))==proj(I)
    # Trace b for the example. Inverse cubes act trivially here.
    b=mul(p,val((0,1,2,3,4)*6))
    assert tuple(M.trace() for M in b)==(1,0)
    U={proj(d):d}
    queue=[d]
    for a in queue:
        for g in gens[:4]:
            b=mul(g,mul(a,mul(g,g)))
            if proj(b) not in U:
                U[proj(b)]=b
                queue.append(b)
    assert len(queue)==80
    print('Translation orbit',len(queue))
    for a in queue:
        assert proj(mul(p,mul(a,mul(p,a))))==proj(I)
        assert proj(mul(d,a))==proj(mul(a,d))
check(0)
check(2)
def bur(i):
    a=eye(4)
    b=zeros(4)
    a[i,i]=0
    b[i,i]=-1
    if i: a[i,i-1]=1
    if i<3: b[i,i+1]=1
    return a,b
def qall():
    from sympy import symbols, Poly, cyclotomic_poly
    x,t=symbols('x t')
    gens=[bur(i) for i in range(4)]
    L=states(6,0)
    cg=[generator(L,i) for i in range(4)]
    def val(w,M=gens):
        n=M[0][0].rows
        a=(eye(n),zeros(n))
        for j in w: a=mul(a,M[j])
        return a
    # primitive radical with last coordinate 1
    v=[(0,0),(0,1)]
    for i in range(4):
        a,b=v[-1]
        c,d=v[-2]
        v.append((2*a+b-c-d,b-a+c))

    # normalized to v_5 = 1
    a,b=v[5]
    assert a*a+b*b+a*b==1
    v=[((a+b)*x+b*y,a*y-b*x) for x,y in v]
    print('radical normalized',v)
    Q=val(word+(0,)+tuple(i for i in reversed(word) for _ in range(2)))
    D=Q[0]-eye(4),Q[1]

    assert D[0][:,3]==-Matrix([a for a,b in v[1:5]]) and D[1][:,3]==-Matrix([b for a,b in v[1:5]])
    assert D[0][:,:3]==D[1][:,:3]==zeros(4,3)
    centre=val((0,1,2,3)*5)
    assert centre==(eye(4),-eye(4))
    def conjugate(m,i):
        g=list(m)
        if i:g[i-1]=tuple((a-b)%3 for a,b in zip(g[i-1],m[i]))
        if i<3:g[i+1]=tuple((a+b)%3 for a,b in zip(g[i+1],m[i]))
        return tuple(action(i,v) for v in g)
    seen=set()
    hits=[]
    count=0
    for (m,k),w in group.items():
        if (m,k) in seen:continue
        seen.update((a,k) for a in orbit(m,conjugate))
        A=val(w)
        count+=1
        v=(eye(4),zeros(4))
        traces=[]
        while True:
            traces.append([m.trace() for m in v])
            v=mul(v,A)
            if v==(eye(4),zeros(4)): break
            assert len(traces)<155520
        n=len(traces)
        L=lcm(n,6)
        cyc=Poly(cyclotomic_poly(L,x),x)
        angles=[]
        for j in range(n):
            expr=sum(a*x**((-i*j*L//n)%L)+b*x**((L//6-i*j*L//n)%L)
                     for i,(a,b) in enumerate(traces))
            rem=Poly(expr,x).rem(cyc)
            assert rem.degree()<=0 and rem.nth(0)%n==0
            m=int(rem.nth(0)//n)
            assert m>=0
            angles.extend([Fraction(j,n)]*m)
        assert len(angles)==4
        if 0 in angles: continue
        h=6*sum(angles)-9
        if h>=9:
            hits.append((h,tuple(angles)))
            if h==11:
                C=val(w,cg)
                assert A==centre and C==(-eye(5),eye(5))
                # Confirm equality in the cubic group with the five-strand full twist.
                g=(zero,0)
                for j in reversed((0,1,2,3)*5): g=step(g,j)
                assert group[g]==w
    assert len(seen)==155520 and count==102
    u=Fraction(5,6)
    assert sorted(hits)==[(9,(Fraction(1,2),u,u,u)),(11,(u,u,u,u))]
    print('Boundary cases',hits)
qall()
def extreme(w):
    states={tuple(range(6)):1}
    for i in w:
        j=abs(i)-1
        out={}
        for p,c in states.items():
            q=p[:j]+(p[j+1],p[j])+p[j+2:]
            out[q]=out.get(q,0)+c
            if (p[j]>p[j+1])==(i>0):
                out[p]=out.get(p,0)+(c if i>0 else -c)
        states=out
    return states.get(tuple(range(6)),0)

word=[1,2,3,4]*5+[1,2,3,4,5]*6+sum(([-i]*3 for i in [1,2,3,4,5]+[1]*8),[])
assert extreme(word)==-412144 and extreme([-i for i in word])==-173873208
print('Hecke extremes verified')
