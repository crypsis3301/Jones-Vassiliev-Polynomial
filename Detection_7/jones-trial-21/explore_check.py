"""Check the two series encodings and the count of possible rational words."""
from itertools import product
from collections import Counter

def bits(w):
    a,b=0,1
    for d in w:
        if d:
            a,b=(a^b)<<1,b
        else:
            a,b=a<<1,a^b
    den=a^b
    assert den&1 and not a&1
    r=0
    for k in range(1,len(w)+1):
        if (a>>k)&1:
            a^=den<<k
            r|=1<<(k-1)
    return r

def run(x,n):
    return max(map(len,format(x % (1<<(n-1)),'0%db'%(n-1)).split('1'))) if n>1 else 0

def verify(n):
    codings=[set(),set()]
    counts=Counter()
    for w in product((0,1),repeat=n):
        f=bits(w)
        g=bits([1-j for j in w])
        codings[0].add(f)
        codings[1].add(g)
        counts[n-1-max(run(f,n),run(g,n))]+=1
    assert all(len(x)==2**n for x in codings)
    inc=[sum(counts[i] for i in range(d+1)) for d in range(n)]
    assert all(x<=min(2**n,(d+1)*2**(d+2)) for d,x in enumerate(inc))
    return inc

for n in range(1,14):
    counts=verify(n)
assert counts[:6]==[4,8,24,64,160,384]
print('Word encodings through length 13:',sum(2**n for n in range(1,14)))
print('Counts for length 13:',counts)
