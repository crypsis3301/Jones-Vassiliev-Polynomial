"""Check the A5 tangle table, cabled braid colorings and permutation traces."""
from itertools import permutations
from collections import Counter
G=[p for p in permutations(range(5))
   if sum(a>b for i,a in enumerate(p) for b in p[i+1:])%2==0]
mul=[[G.index(tuple(a[j] for j in b)) for b in G] for a in G]
inv=[row.index(0) for row in mul]
def op(a,b):
    return mul[mul[b][inv[a]]][b]
out=Counter()
for a in range(60):
    c=op(a,0)
    d=op(0,c)
    e=op(c,a)
    for b in range(60):
        if a!=op(d,b):
            continue
        u=op(b,d)
        v=op(e,b)
        z=op(b,v)
        h=op(v,z)
        for t in range(60):
            if u==op(h,t):
                l=op(t,u)
                assert t==mul[l][z]==mul[z][l]
                out[l,z]+=1
for l in range(60):
    j=1
    w=l
    while w!=0:
        w=mul[l][w]
        j+=1
    expected=Counter({0:{1:1,2:37,3:55,5:41}[j]})
    if j==5:
        expected[inv[l]]=5
    assert Counter({z:n for (m,z),n in out.items() if m==l})==expected
print(sum(out.values()))


assert sum(out.values()) == 2760


def reverse(word):
    return [-a for a in reversed(word)]


def balanced(start, edges):
    if edges == 1:
        return [start, start]
    m = edges // 2
    a = balanced(start, m)
    b = balanced(start+m, edges-m)
    return reverse(a)+b+a+reverse(b)


def braid(d):
    u = [1] * 12
    v = balanced(2, d-2)
    c = u+v+reverse(u)+reverse(v)
    t = list(range(1,d-1))+[d-1]*3
    return (c+t)*d+reverse(t)*d


def test_braid(d):
    word = braid(d)
    assert len(word) <= 17*d**3
    X,Y = (G.index(tuple(map(int,s))) for s in ('12340','24103'))
    base = [X]*(d-1)+[Y]
    pairs = [a for h in base for a in (h,0)]
    for i in word:
        k = 2*abs(i)-1
        for j in (k,k-1,k+1,k):
            a,b = pairs[j:j+2]
            pairs[j:j+2] = (op(b,a),a) if i>0 else (b,op(a,b))
    for i,h in enumerate(base):
        h3 = mul[mul[h][h]][h]
        h4 = inv[h]
        assert pairs[2*i:2*i+2] == [h4,h3]
        a,b = h,h4
        for _ in range(2):
            a,b = op(b,a),a
        assert (a,b) == (0,h3)


def compose(a,b):
    return tuple(a[j] for j in b)


def closure_trace(p):
    unseen = set(range(len(p)))
    v = 1
    while unseen:
        i = min(unseen)
        v *= 2
        while i in unseen:
            unseen.remove(i)
            i = p[i]
    return v


def check_trace(d):
    # Expand every cross-block choice and take the cyclic trace on c.
    def letter(i):
        for a in (2*i,2*i+1):
            for b in (2*i+2,2*i+3):
                p = list(range(2*d))
                p[a],p[b] = b,a
                yield tuple(p)
    def words(i):
        if i == d-2:
            for a in letter(i):
                yield a,1
        else:
            for a in letter(i):
                for b,v in words(i+1):
                    ab,ba = compose(a,b),compose(b,a)
                    if ab != ba:
                        yield ab,v
                        yield ba,-v
    cycle = tuple(i if i%2==0 else (i+2)%(2*d) for i in range(2*d))
    trace = sum(v*closure_trace(compose(cycle,w)) for w,v in words(0))
    assert trace == 2**d*3*(-2)**(d-2)


for d in range(3,31):
    test_braid(d)
for d in range(3,9):
    check_trace(d)
print("A5 table, balanced braid d=3..30 and full commutator traces d=3..8 passed")
