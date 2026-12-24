"""Finite checks for the binary switch lemma and counts in model monoids."""
from itertools import product
from random import Random

def rank(rows):
    pivots = {}
    for x in rows:
        while x:
            a = x.bit_length()
            if a not in pivots:
                pivots[a] = x
                break
            x ^= pivots[a]
    return len(pivots)

def principal(rows, s):
    return int(rank([r & s for j,r in enumerate(rows) if s >> j & 1]) == s.bit_count())

def check_cross(r, A):
    C = [x >> r for x in A[:r]]
    assert rank(C) == r
    indices = sorted(range(1<<r), key=int.bit_count)
    D = [sum(principal(A, s | t << r) << z for z,t in enumerate(indices)) for s in indices]
    for k in range(r+1):
        n = sum(x.bit_count()<=k for x in indices)
        assert rank([r & ((1<<n)-1) for r in D[:n]]) == n

def matrices():
    rng = Random(7711)
    total = 0
    for r in range(1,7):
        for trial in range(50):
            while True:
                A = [0]*(2*r)
                for i in range(2*r):
                    for j in range(i):
                        if rng.randrange(2):
                            A[i] |= 1<<j
                            A[j] |= 1<<i
                if rank([x>>r for x in A[:r]]) == r:
                    break
            check_cross(r,A)
            total += 1
    print("All truncated residual ranks passed on",total,"seeded binary examples through cross rank 6.")

def sums():
    # Synthetic models only. Pairs of primes can reverse together.
    cases = 0
    for q in range(1,5):
        reverse = lambda x: x[::-1]
        for n in range(1,7):
            words = [v for v in product(range(n+1),repeat=q) if sum(v)<=n]
            A = {max(v,reverse(v)) for v in words}
            B = {tuple(a+b for a,b in zip(v,w)) for v in A for w in A}
            assert all(v>=reverse(v) for v in B)
            d = rank([sum((x%2)<<i for i,x in enumerate(v)) for v in A])
            assert len(B)>=(d+1)*len(A)-d*(d+1)//2
            assert len(B)>=2*len(A)-1
            cases+=1
    print("Reversal and sumset checks passed in",cases,"synthetic counting models.")

if __name__ == "__main__":
    matrices()
    sums()
