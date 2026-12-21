#!/usr/bin/env python3
"""Exact mod-two checks for the seven-factor homotopy paper. Python 3.10+.
Resolution helpers adapted from JVP_planar_check.py, with an independent
choice of marked subset for the filtration. No external dependencies.
Run with --full to include the 16-crossing normalized unknot.
"""
from collections import Counter
from math import comb
from itertools import product, permutations, combinations, combinations_with_replacement
from sys import argv

def indices(bits):
    while bits:
        bit = bits & -bits
        yield bit.bit_length() - 1
        bits ^= bit


def quotient(A, b):
    """H_b^* is the quotient by rows of A+diag b. Use free columns."""
    n = len(A)
    rows = [row ^ (b & (1 << i)) for i, row in enumerate(A)]
    r, pivots = 0, {}
    for i in range(n):
        p = next((j for j in range(r, n) if (rows[j] >> i) & 1), None)
        if p is None:
            continue
        rows[r], rows[p] = rows[p], rows[r]
        for j in range(n):
            if j != r and (rows[j] >> i) & 1:
                rows[j] ^= rows[r]
        pivots[i] = r
        r += 1
    free = tuple(i for i in range(n) if i not in pivots)
    images = []
    for i in range(n):
        x = (1 << i) ^ (rows[pivots[i]] if i in pivots else 0)
        images.append(sum(((x >> j) & 1) << h for h, j in enumerate(free)))
    return free, tuple(images)


def exterior_columns(source, target, edge):
    """Images of wedge monomials. A split also multiplies by [e_edge]."""
    basis, images = source[0], target[1]
    split = len(target[0]) - len(basis)
    assert split in (-1, 1)
    assert bool(images[edge]) == (split == 1)
    out = [{1 << j for j in indices(images[edge])} if split == 1 else {0}]
    for i in basis:
        new = []
        for terms in out:
            result = set()
            for z in terms:
                for j in indices(images[i] & ~z):
                    v = z | (1 << j)
                    if v in result:
                        result.remove(v)
                    else:
                        result.add(v)
            new.append(result)
        out.extend(new)
    return out



def reduce_bits(rows):
    piv = {}
    for row in rows:
        x = row
        while x:
            h = x.bit_length()-1
            if h not in piv:
                piv[h] = x
                break
            x ^= piv[h]
    return piv


def projection(V, edges):
    """Return P projecting onto cycles along cuts by eliminating a tagged basis."""
    n = len(edges)
    B = [sum(1 << j for j, e in enumerate(edges) if e.count(v) == 1) for v in range(1, V)]
    assert len(reduce_bits(B)) == V-1
    piv = {}
    for v in B:
        x, cut = v, v
        while x.bit_length() in piv:
            r, s = piv[x.bit_length()]
            x, cut = x ^ r, cut ^ s
        assert x
        piv[x.bit_length()] = (x, cut)
    base = dict(piv)
    for i in range(n):
        if i+1 in base:
            continue
        z = 1 << i
        for j, (row, _) in sorted(base.items()):
            if (z & row).bit_count() % 2:
                z ^= 1 << (j-1)
        assert all((b & z).bit_count() % 2 == 0 for b in B)
        x, cut = z, 0
        while x and x.bit_length() in piv:
            r, s = piv[x.bit_length()]
            x, cut = x ^ r, cut ^ s
        assert x, "nonzero bicycle"
        piv[x.bit_length()] = (x, cut)
    P = []
    for j in range(n):
        x, z = 1 << j, 1 << j
        while x:
            a, b = piv[x.bit_length()]
            x, z = x ^ a, z ^ b
        assert all((z & row).bit_count() % 2 == 0 for row in B)
        P.append(z)
    d = sum(p & (1 << j) for j, p in enumerate(P))
    A = [p ^ (d & 1 << j) for j, p in enumerate(P)]
    assert all(A[j] >> i & 1 for i in range(n) for j in indices(A[i]))
    return A, d

def filtered(A, neg, d, marked):
    """Reduce the boundary matrix in filtration order, recording pivot lengths.
    Here t=|T|, so the differential lowers t. A pivot of length k is a d_k pair.
    """
    n = len(A)
    full = (1 << n)-1
    M = marked
    assert not M & ~(neg ^ d)
    wr = n - 2*neg.bit_count()
    spaces = [quotient(A, b) for b in range(1 << n)]
    r = len(spaces[d][0])
    order = sorted(range(1 << n), key=lambda b: (((b ^ d) & M).bit_count(),
                                                  -(b ^ neg).bit_count()))
    offsets, labels = {}, []
    euler = Counter()
    for b in order:
        offsets[b] = len(labels)
        k, a = len(spaces[b][0]), (b ^ neg).bit_count()
        S = b ^ d
        t, i = (S & M).bit_count(), (S & ~M).bit_count()
        assert (3*wr-n+2*a+2*k) % 4 == 0
        for x in range(1 << k):
            j = (3*wr-n+2*a+2*k)//4-x.bit_count()
            labels.append((t, j, S & M, i, a))
            euler[j] += (-1)**((k+n) % 2)
    pivots, paired, ranks = {}, set(), Counter()
    images = []
    for b in order:
        cols = [set() for _ in range(1 << len(spaces[b][0]))]
        for e in indices(full ^ b ^ neg):
            c = b ^ (1 << e)
            for col, vals in zip(cols, exterior_columns(spaces[b], spaces[c], e)):
                col.update(offsets[c]+v for v in vals)
        for col in cols:
            u = len(images)
            t, j, T, i, a = labels[u]
            assert all(labels[v][1] == j and labels[v][4] == a+1 for v in col)
            twice = set()
            for v in col:
                twice ^= images[v]
            assert not twice
            images.append(col.copy())
            while col:
                v = max(col)
                if v in pivots:
                    col ^= pivots[v]
                else:
                    pivots[v] = col
                    assert v not in paired and u not in paired
                    paired.update((v, u))
                    k = t - labels[v][0]
                    assert k >= 0
                    if k == 0:
                        assert labels[v][2] == T
                    ranks[k, j] += 1
                    break
    H = Counter(labels[u][1] for u in range(len(labels)) if u not in paired)
    V = {j: c for j, c in sorted(euler.items()) if c}
    return V, H, ranks, len(labels), r


def graph(k, extended=0):
    """k negative edges, k+1 positives, first 'extended' negatives lengthened."""
    edges = [(0,1)]*(k+1)
    mark = aux = 0
    for i in range(k):
        mark |= 1 << len(edges)
        if i >= extended:
            edges.append((0,1))
            continue
        a,b = 2+2*i,3+2*i
        aux |= 1 << (len(edges)+1)
        edges.extend([(0,a), (a,b), (b,1), (a,1)])
    return 2+2*extended, edges, mark, aux


def example(k, extended=0):
    v,edges,mark,aux = graph(k,extended)
    A,d = projection(v,edges)
    neg = d ^ mark ^ aux
    V,H,rank_by_j,n,_ = filtered(A,neg,d,mark)
    ranks = Counter()
    for (t,j),r in rank_by_j.items():
        ranks[t] += r
    assert V == H == {0:1}
    assert n-2*ranks[0] == k+1+(3**k-1)//2
    assert {r:v for r,v in ranks.items() if r>=2} == {r:1 for r in range(2,k+1)}
    assert sorted(ranks.elements(),reverse=True)[2] == (0 if k==1 else max(1,k-2))
    print("Marked resolution cube",k,extended,len(edges),n,sorted(ranks.items()),flush=True)
    return n,ranks


def act(matrix, vec):
    dest = set()
    for j in vec:
        dest ^= matrix[j]
    return dest


def cancel(pivots, col, label):
    x, y = set(col), set(label)
    while x and max(x) in pivots:
        v, w = pivots[max(x)]
        x ^= v
        y ^= w
    return x, y


def install(pivots, col, label):
    x, y = cancel(pivots, col, label)
    if x:
        pivots[max(x)] = x, y
    else:
        return y



def wheel(k, normalize=False):
    edges = [(0,i) for i in range(1,k+1)]
    edges += [(i,i%k+1) for i in range(1,k+1)]
    M = ((1 << k)-1) << k
    if normalize:
        M ^= (1 << (2*k-1)) | (1 << (2*k))
        edges += [(k,k+1), (k+1,1), (k+1,1)]
    return k+1+normalize, edges, M


def bn_edge(source,target,e):
    """Work over F2[H] in linear edge coordinates. Return coefficients of 1,H."""
    free, images = source[0], target[1]
    split = len(target[0])>len(free)
    x = images[e]
    assert bool(x)==split
    terms = [{(0,1)} | {(1<<j,0) for j in indices(x)} if split else {(0,0)}]
    for k in free:
        new = []
        for col in terms:
            val=set()
            for m,h in col:
                for j in indices(images[k]):
                    y=1<<j
                    val ^= {(m|y,h+bool(m&y))}
            new.append(val)
        terms += new
    assert all(h<=1 for col in terms for m,h in col)
    parts = [[{m for m,h in col if h==a} for col in terms] for a in range(2)]
    assert parts[0]==exterior_columns(source,target,e)
    return parts


def hom_basis(diff):
    piv,span,cycles,basis = {},{ },[],[]
    for u,col in enumerate(diff):
        install(span,col,())
        z=install(piv,col,{u})
        if z:
            cycles.append(z)
    for z in cycles:
        if install(span,z,{len(basis)}) is None:
            basis.append(z)
    assert len(basis)==len(diff)-2*len(piv)
    return basis,span


def induce(diff,basis,span):
    out=[]
    for z in basis:
        rest,col=cancel(span,act(diff,z),())
        assert not rest
        out.append(col)
    return out


def grading(types,basis):
    out=[]
    for z in basis:
        tr={types[i] for i in z}
        assert len(tr)==1
        out.append(tr.pop())
    return out


def bicomplex(v,edges,M):
    n=len(edges)
    assert len(reduce_bits([((1<<a)^(1<<b))>>1 for k,(a,b) in enumerate(edges)
                             if M>>k&1]))==M.bit_count()
    assert len(reduce_bits([((1<<a)^(1<<b))>>1 for k,(a,b) in enumerate(edges)
                             if not M>>k&1]))==v-1
    A,d=projection(v,edges)
    neg=d^M
    w=n-2*neg.bit_count()
    spaces=[quotient(A,b) for b in range(1<<n)]
    info,offset=[],[]
    for b,(free,_) in enumerate(spaces):
        offset.append(len(info))
        a=(b^neg).bit_count()
        shift=3*w-n+2*a+2*len(free)
        assert shift%4==0
        info.extend(((b^d)&M,a-neg.bit_count(),shift//4-j.bit_count())
                    for j in range(1<<len(free)))
    P,B,N,U=([set() for _ in info] for i in range(4))
    for b in range(1<<n):
        for e in indices((1<<n)-1^neg^b):
            c=b^(1<<e)
            for D,cols in zip((N,U) if M>>e&1 else (P,B), bn_edge(spaces[b],spaces[c],e)):
                for i,col in enumerate(cols):
                    D[offset[b]+i].update(offset[c]+m for m in col)
    full=[P[i]|N[i] for i in range(len(P))]
    deform=[B[i]|U[i] for i in range(len(P))]
    for i in range(len(full)):
        assert not act(full,full[i]) and not act(deform,deform[i])
        assert act(full,deform[i])==act(deform,full[i])
    true_rank=len(hom_basis(full)[0])
    basis,span=hom_basis(P)
    L=grading(info,basis)
    D=induce(N,basis,span)
    b=induce(B,basis,span)
    assert all(not act(D,col) for col in D)
    assert all(not act(b,col) for col in b)
    assert all(act(D,b[j])==act(b,D[j]) for j in range(len(D)))
    assert len(hom_basis(D)[0])==true_rank
    for u,(T,p,j) in enumerate(L):
        for z in b[u]:
            assert L[z]==(T,p+1,j+1)
        for z in D[u]:
            S,q,k=L[z]
            assert S<T and (T^S).bit_count()==1 and (q,k)==(p+1,j)
    A=induce(D,*hom_basis(b))
    assert len(hom_basis(A)[0])==1
    return L,D,b


def commutators(L,D,b):
    """Dimension of H_d(im b) on End(L), from ranks of b and d b separately."""
    n=len(L)
    def transpose(mat):
        T=[set() for _ in mat]
        for i,col in enumerate(mat):
            for r in col:
                T[r].add(i)
        return T
    bt,dt=transpose(b),transpose(D)
    def ad(g,y,yt):
        a,c=divmod(g,n)
        return {n*r+c for r in y[a]} ^ {n*a+r for r in yt[c]}
    def add(piv,col):
        while col:
            h=max(col)
            if h not in piv:
                piv[h]=col
                return 1
            col ^= piv[h]
        return 0
    stats=Counter()
    groups={}
    for a,(_,p,j) in enumerate(L):
        for c,(_,q,k) in enumerate(L):
            groups.setdefault((p-q+1,j-k+1),[]).append(a*n+c)
    for (p,j),src in groups.items():
        B,DB={},{}
        for u in src:
            col=ad(u,b,bt)
            dd=set()
            for t in col:
                dd ^= ad(t,D,dt)
            add(B,col)
            add(DB,dd)
        stats[p,j]+=len(B)-len(DB)
        stats[p+1,j]-=len(DB)
    assert min(stats.values())>=0
    euler=Counter()
    V=Counter()
    for (p,j),v in stats.items():
        euler[j]+=(-1)**(p%2)*v
        euler[j-1]-=(-1)**(p%2)*v
    for _,p,j in L:
        V[j]+=(-1)**(p%2)
    ref=Counter({0:-1})
    for j,v in V.items():
        for k,w in V.items():
            ref[j-k]+=v*w
    assert euler==ref
    return +stats


def filtered_minor(L,D,m):
    """Persistence pairing on the actual alternating-minor complex."""
    order=sorted(range(len(L)),key=lambda i:((L[i][0]&m).bit_count(),-L[i][1]))
    ids={v:i for i,v in enumerate(order)}
    levels=[(L[i][0]&m).bit_count() for i in order]
    counts=Counter()
    piv={}
    for i,u in enumerate(order):
        x={ids[v] for v in D[u]}
        while x:
            j=max(x)
            if j not in piv:
                piv[j]=x
                counts[levels[i]-levels[j]]+=1
                break
            x ^= piv[j]
    return counts


def pairing_ranks(D,B):
    """The rank of delta(ker(Delta delta)) modulo im Delta, and its dual."""
    n=len(D)
    def one_side(d,b):
        pairs,piv={},{}
        for col in d:
            install(piv,col,())
        r=len(piv)
        for i,col in enumerate(b):
            v=install(pairs,act(d,col),{i})
            if v is not None:
                install(piv,act(b,v),())
        return len(piv)-r
    def transpose(d):
        t=[set() for _ in range(n)]
        for i,col in enumerate(d):
            for j in col:
                t[j].add(i)
        return t
    p,q=one_side(D,B),one_side(transpose(D),transpose(B))
    assert abs(p-q)<=1 and 2*min(p,q)+1==len(hom_basis(D)[0])
    return p,q



def check_models(large):
    for k in (1,2):
        v,E,m,x=graph(k,k)
        L,D,b=bicomplex(v,E,m^x)
        print('Unknot pairing ranks',k,pairing_ranks(D,b))
        assert not commutators(L,D,b)
        assert all(r<=1 for r in filtered_minor(L,D,m^x))
        bars=filtered_minor(L,D,m)
        print('Extended unknot',k,'dim L',len(L),'marked ranks',dict(bars))
        assert max(bars)==k
    for k in (4,5) if large else (4,):
        L,D,b=bicomplex(*wheel(k,True))
        print('Wheel pairing ranks',k,pairing_ranks(D,b))
        M=commutators(L,D,b)
        print('Wheel',k,'dim L',len(L),'h',len(hom_basis(D)[0]),
              'dim M',sum(M.values()),'central dim',M[0,0],flush=True)
        assert len(hom_basis(D)[0])==2*k-3
        assert (sum(M.values()),M[0,0]) == ((16,2) if k==4 else (28,3))



def bits(x):
    while x:
        v=x & -x
        x ^= v
        yield v.bit_length()-1

def apply(cols,x):
    z=0
    for i in bits(x):
        z ^= cols[i]
    return z

def bitrank(cols):
    piv={}
    for x in cols:
        while x:
            k=x.bit_length()
            if k in piv: x ^= piv[k]
            else:
                piv[k]=x
                break
    return len(piv)

def mul(x,e):
    return tuple(sorted((*x,e)))

def fan(s,L):
    assert s>=2 and L>=4 and L%2==0
    spokes=[0]+[a*L+1 for a in range(1,s+1)]
    assert min(spokes[j]-spokes[j-1]+(1 if j==1 else 2)
               for j in range(1,s+1)) == L+2
    edges=[(x,x+1) for x in range(spokes[-1])]+[(0,v) for v in spokes[1:]]
    cycles=[sum(1<<a for a,k in enumerate(spokes[1:]) if u<k)
            for u in range(spokes[-1])]+[1<<a for a in range(s)]
    assert all((v-u)%2 for u,v in edges)
    total=0
    for x in cycles: total ^= x
    assert not total
    # Low range of the actual graph. Cap the last raising map.
    labels=[]
    for i in range(L+1):
        for t in range(min(i,s)+1):
            for T in combinations(range(s),t):
                for m in combinations_with_replacement(range(s),i-t):
                    labels.append((i,T,m))
    index={x:i for i,x in enumerate(labels)}
    def term(i,T,m): return 1<<index[i,T,m]
    delta=[];true=[];fake=[]
    for i,T,m in labels:
        d=x=0
        for a in T:
            x ^= term(i,tuple(b for b in T if a!=b),mul(m,a))
        if i<L:
            for a in (*T,*m):
                d ^= term(i+1,T,mul(m,a))
        delta.append(d)
        true.append(x)
        if i<=L-2 and T==(s-1,) and m==(s-1,)*(i-1):
            x=sum(term(i,(),(a,)*i) for a in range(s-1))
        fake.append(x)
    assert not any(apply(delta,x) for x in delta)
    for D in (true,fake):
        assert not any(apply(D,x) for x in D)
        assert all(apply(delta,x)==apply(D,y) for x,y in zip(D,delta))
    # Every changed arrow becomes homotopic to the original over the
    # delta complexes. Explicit homotopy using the contraction on pure powers.
    S=[]
    for i,T,m in labels:
        y=0
        if i<=L-2 and i%2==0 and T==(s-1,) and m==(s-1,)*(i-1):
            y=sum(term(i-1,(),(a,)*(i-1)) for a in range(s))
        S.append(y)
    assert all(x^y==apply(delta,h)^apply(S,z)
               for x,y,h,z in zip(true,fake,S,delta))
    for k in range(s):
        # Facet where k is absent. A change on pure powers at the sink
        # sends z_k^i to the sum of all other powers and z_s^i to z_k^i.
        C=[]
        for i,T,m in labels:
            x=term(i,T,m)
            if k!=s-1 and 1<=i<=L-2 and T==() and m==(k,)*i:
                x=sum(term(i,(),(a,)*i) for a in range(s) if a!=k)
            if k!=s-1 and 1<=i<=L-2 and T==() and m==(s-1,)*i:
                x=term(i,(),(k,)*i)
            C.append(x)
        assert bitrank(C)==len(C)
        assert all(apply(delta,x)==apply(C,y) for x,y in zip(C,delta))
        for j,(i,T,m) in enumerate(labels):
            if k not in T:
                assert apply(C,fake[j])==apply(true,C[j])
            if k in T:
                assert all(k not in labels[x][1] for x in bits(fake[j]^true[j]))
    def dims(D): return len(D)-2*bitrank(D)
    assert dims(true)==1
    assert dims(fake)==2*L-3
    assert dims([a^b for a,b in zip(fake,delta)])==1
    assert dims([a^b for a,b in zip(true,delta)])==1
    print('s,L',s,L,'low generators',len(labels),'actual/formal h',dims(true),dims(fake))


def symmetry(n=3, d=7):
    """Apply the actual d! norm terms, projecting onto fixed words.
    A basis word in (V tensor V)^d is fixed precisely when its second
    tuple is the reverse of the first tuple. A fixed orbit survives the
    quotient by the image of 1+g, all size-two orbits disappear.
    """
    assert d%2==1
    W = list(product(range(n),repeat=d))
    idx = {x:i for i,x in enumerate(W)}
    def cols():
        for x in W:
            pairs = tuple(zip(x,x[::-1]))
            if len(set(pairs))<d:
                yield 0  # Every contribution repeated an even number of times.
                continue
            v=0
            for w in permutations(pairs):
                if all(w[i][0]==w[d-1-i][1] for i in range(d)):
                    v ^= 1 << idx[tuple(a for a,b in w)]
            yield v
    counts=list(cols())
    r=bitrank(counts)
    assert r==n*comb(comb(n,2),d//2)
    print('N, d, quotient dim, nonzero columns, rank:',n,d,len(W),sum(v!=0 for v in counts),r)


def symmetric_test(shapes):
    """Solve d b U = norm on Sym^7 -> Gamma^7 directly.
    The test blocks have seven labels, so just the multiplicity of each
    summand equal to its dimension can give a nonzero norm. A positive
    integer denotes a vertical-first zigzag, -4 denotes a square.
    """
    assert sum(map(abs,shapes))==7
    arrows=[[],[]]
    coords=[]
    words=[()]
    for n in shapes:
        first=len(coords)
        words=[w+m for w in words
               for m in combinations_with_replacement(range(first,first+abs(n)),abs(n))]
        if n==-4:
            coords += [(0,0),(1,0),(0,1),(1,1)]
            for i in (0,1):
                arrows[i].extend([(first,first+1+i),(first+2-i,first+3)])
        else:
            coords.append((0,0))
            for a in range(n-1):
                x,y=coords[-1]
                if a%2==0:
                    coords.append((x,y+1))
                    arrows[1].append((first+a,first+a+1))
                else:
                    coords.append((x-1,y))
                    arrows[0].append((first+a+1,first+a))
    lookup={w:i for i,w in enumerate(words)}
    norm_index=lookup[tuple(range(7))]
    target={(norm_index,norm_index)}
    levels={}
    for i,w in enumerate(words):
        xy=tuple(map(sum,zip(*(coords[a] for a in w))))
        levels.setdefault(xy,[]).append(i)
    def induced(edges):
        # Incoming arrows in the symmetric power and outgoing in
        # the divided power. Multiplicities generally differ.
        incoming=[set() for w in words]
        outgoing=[set() for w in words]
        for i,w in enumerate(words):
            for a,b in edges:
                if a in w:
                    v=list(w)
                    v.remove(a)
                    v.append(b)
                    j=lookup[tuple(sorted(v))]
                    if w.count(a)%2:
                        incoming[j].add(i)
                    if v.count(b)%2:
                        outgoing[i].add(j)
        return incoming,outgoing
    D,B=map(induced,arrows)
    def comm(op,units):
        pre,post=op
        col=set()
        for u,v in units:
            col ^= {(w,v) for w in pre[u]}
            col ^= {(u,w) for w in post[v]}
        return col
    assert not comm(D,target) and not comm(B,target)
    pivots={}
    def reduce_column(x):
        while x and max(x) in pivots:
            x ^= pivots[max(x)]
        return x
    for (x,y),src in levels.items():
        for u in src:
            for v in levels.get((x-1,y-1),()):
                col=reduce_column(comm(D,comm(B,{(u,v)})))
                if col:
                    pivots[max(col)]=col
    solved=not reduce_column(target)
    h=sum(0 if a<0 else (1 if a%2 else 2) for a in shapes)
    assert solved==(h<7)
    print('Symmetric norm',shapes,'h',h,'rank db',len(pivots),'solved',solved)



def local_homotopy():
    # For a single elementary pair u=0 -> v=1 the twofold
    # contraction maps both uv and vu to uu and everything else to 0.
    def diff(x):
        return {x|m for m in (1,2) if not x&m}
    def H(x):
        return {0} if x in (1,2) else set()
    for x in range(4):
        v=set()
        for y in H(x):
            v ^= diff(y)
        for y in diff(x):
            v ^= H(y)
        assert v==({1,2} if x in (1,2) else set())




def test_threshold():
    # Direct optimization over the occupation numbers in a free summand
    # and 1--5 bars, including length-zero contractible pairs.
    checks=0
    for r in range(1,6):
        for seq in product(range(4),repeat=r):
            if sorted(seq,reverse=True)!=list(seq):
                continue
            labels=[None]+[z for z in seq for _ in (0,1)]
            for d in range(2,9):
                p=max((min(x for x in word if x is not None)
                       for word in combinations(labels,d)),default=0)
                assert p==(seq[d//2-1] if d//2<=r else 0)
                checks+=1
    print(checks,'occupation checks')




if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions')
    full = '--full' in argv
    test_threshold()
    for shapes in [(7,), (1,6), (3,-4), (3,2,2), (1,2,2,2)]:
        symmetric_test(shapes)
    local_homotopy()
    for n,d in [(2,3),(3,3),(3,5),(3,7)]:
        symmetry(n,d)
    for s,L in [(2,4),(2,6),(3,6),(4,8),(5,8)]:
        fan(s,L)
    check_models(True)
    for k in range(1,6):
        example(k)
    for k in range(1,4 if full else 3):
        example(k,k)
    print('All checks passed.')
