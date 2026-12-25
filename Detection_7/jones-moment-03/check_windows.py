"""Finite checks for Sections 8, 9 and 15. Formal costs only, no knot data."""
from math import isqrt
from itertools import accumulate

def check_mixed(cap):
    # Formal prices 5 and 7. A pair costs only 8. Buying (2,1) costs
    # only 7, so removing a generator can actually increase cost.
    prices = [(1,0,5), (0,1,7), (1,1,8), (2,1,7)]
    assert all(2*(a+b) <= v for a,b,v in prices)
    cost = {}
    freq = [0]*(cap+1)
    for n in range(cap//2+1):
        for x in range(n+1):
            y = n-x
            c = min((cost[x-a, y-b]+v for a,b,v in prices if x>=a and y>=b),
                    default=0)
            cost[x,y] = c
            if c<=cap:
                freq[c] += 1
    assert cost[2,1] < cost[1,1]
    count = list(accumulate(freq))
    carry = max(cost[x,y] for x in (0,1) for y in (0,1))
    runs = 0
    for n in range(1,cap+1):
        for s in range(1,n+1):
            gain = sum(p*(s//p) for p in (5,7))
            assert 152*n*(count[n]-count[n-s]) >= gain*count[n-s]
            if s>=carry:
                # sqrt(B_n) >= sqrt(B_(n-s)) + sqrt(B_(s-carry)).
                a,b = count[n-s], count[s-carry]
                diff = count[n]-a-b
                assert diff>=0 and diff*diff >= 4*a*b
            runs += 1
    print('Translation and applicable carry bounds passed for',runs,'formal windows.')

def check_jumps():
    b = 3
    starts = (64,1024,16384)
    g = [0]+[1+isqrt(k-1) for k in range(1,starts[-1]+100)]
    for a in starts:
        for j in range(isqrt(a)//(2*b)+1):
            g[a+j] = isqrt(a)-b*j
    # Min-plus closure. Each part may occur repeatedly.
    opt = [0]
    for i in range(1,len(g)):
        opt.append(min(g[j]+opt[i-j] for j in range(1,i+1)))
    for a in starts:
        assert all(b*k+opt[k] == b*a+isqrt(a)
                   for k in range(a,a+isqrt(a)//(2*b)+1))
    print('Constant-cost intervals verified for three artificial jump sizes.')

if __name__ == '__main__':
    check_mixed(320)
    check_jumps()
