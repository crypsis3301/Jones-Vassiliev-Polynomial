from itertools import product,combinations_with_replacement
def add(*terms):
    out={}
    for term in terms:
        for k,c in term.items():
            out[k]=out.get(k,0)+c
    return {k:c for k,c in out.items() if c}
def neg(f):return {k:-a for k,a in f.items()}
def mul(f,g):
    out={}
    for i,a in f.items():
        for j,b in g.items():
            k=i+j
            out[k]=out.get(k,0)+a*b
    return {k:c for k,c in out.items() if c}
def bar(f):return {-k:a for k,a in f.items()}
def norm(f):return mul(f,bar(f))
def cyclo(f):
    if not f or abs(f[max(f)])!=1: return 0
    k0=min(f)
    h={k-k0:c*f[max(f)] for k,c in f.items()}
    u={0:1}
    for n in range(1,200):
        u={k+2:a for k,a in u.items()}
        k=max(h)
        if k in u: u=add(u,mul({0:-u[k]},h))
        if u=={0:1}:return n
    return 0
d={1:1,-1:1}
a={0:1}
Z=[dict(zip(ii,aa)) for n in range(3) for ii in __import__('itertools').combinations((-5,-3,-1,1,3,5),n) for aa in product((1,-1),repeat=n)]
Z.sort(key=lambda f:sum(abs(k) for k in f))
for z in combinations_with_replacement(Z,3):
    r=add(d,*z)
    if 2*sum(r.values())+1==0:continue
    h=neg(mul(d,r))
    Q=add(norm(add(h,neg(a))),neg(a),*(norm(f) for f in z),neg(norm(r)))
    if not Q or sum(Q.values())>60:continue
    m=cyclo(Q)
    if m:print(m,z,h,Q);break
else:print('no candidate')
