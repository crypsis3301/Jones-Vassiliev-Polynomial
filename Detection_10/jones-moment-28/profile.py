"""Crossing profiles, using Note 26's exact open bracket computation."""
from ast import literal_eval
from collections import Counter
from itertools import zip_longest
from math import gcd
from pathlib import Path
from runpy import run_path
import sys

here = Path(__file__).resolve().parent
prev = here.parent / '../Detection_9/jones-moment-26'
lib = run_path(str(prev / 'census.py'))
cut, closure = lib['cut'], lib['closure']


def sorted_distance(a, b):
    """Minimum L1 cost of matching coefficient lists, ignoring degrees, with zero padding."""
    x = sorted([0]*len(b) + list(a.values()))
    y = sorted([0]*len(a) + [-n for n in b.values()])
    return sum(abs(i-j) for i,j in zip(x,y))


def unsigned_distance(a,b):
    x = sorted(map(abs,a.values()), reverse=True)
    y = sorted(map(abs,b.values()), reverse=True)
    return sum(abs(i-j) for i,j in zip_longest(x,y,fillvalue=0))


def measures(a,b):
    m = abs(sum(map(abs,a.values())) - sum(map(abs,b.values())))
    u = unsigned_distance(a,b)
    d = sorted_distance(a,b)
    assert m%2 == u%2 == d%2 == 1 and m <= u <= d
    return m,u,d


def obstruction(a,b):
    s = sum(a.values()) + sum(b.values())
    q = sum(i*i for i in a.values()) - sum(i*i for i in b.values())
    r = sum(i**3 for i in a.values()) + sum(i**3 for i in b.values())
    n = 4*s*r - 3*q*q - 1
    assert abs(s) == 1 and n%24 == 0
    return n//24


def dt():
    for line in (prev/'census.tsv').read_text().splitlines():
        index,code,mask,text = line.split()
        pd = lib['pd_from_dt'](code,int(mask))
        yield code,pd,text


def knotinfo(path):
    for line in Path(path).read_text().splitlines():
        curvature,data = line.split(' ',1)
        index,name,pd = literal_eval(data)
        shift = min(map(min,pd))
        pd = [tuple(i-shift for i in row) for row in pd]
        lib['cc']['check_pd'](pd)
        assert closure(cut(pd,0)).curvature() == int(curvature) != 0
        yield name,pd,None


def main(source,full):
    misses = [[],[],[]]
    counts = Counter()
    hist = Counter()
    divisors = Counter()
    sum_signs = Counter()
    has_negative = 0
    total = hits = 0
    for name,pd,text in source:
        counts[len(pd)] += 1
        high = (1,1,1)
        ds = []
        reference = None
        if full:
            ref = lib['read_jones'](text)
        for i in range(len(pd)):
            pair = cut(pd,i)
            scores = measures(*pair)
            d = obstruction(*pair)
            ds.append(d)
            total += 1
            hits += int(d != 0)
            assert scores[-1] > 1 or not d
            high = tuple(map(max,high,scores))
            v = closure(pair)
            assert v.norm0() == 1
            assert scores[-1] <= sum(map(abs,v.values()))
            if reference is None:
                reference = v.reduced()
            assert v.reduced() == reference
            if full:
                assert v.curvature() == 0 and v.reduced() in (ref,ref[::-1])
            hist.update({j: int(s>1) for j,s in enumerate(scores)})
        g = gcd(*ds)
        divisors[g] += 1
        sum_signs[(sum(ds)>0)-(sum(ds)<0)] += 1
        has_negative += int(min(ds)<0)
        if sum(ds)>=0:
            print('nonnegative sum',name,sum(ds),ds)
        if g != 1:
            print('exception',name,g,ds)
        if full:
            print(name, *high,'gcd',g,'D',*ds)
        for j,s in enumerate(high):
            if s == 1:
                misses[j].append(name)
    print('diagrams',dict(counts))
    print('hits',dict(hist),'out of',total)
    print('nonzero D',hits,'out of',total,'gcds',dict(divisors))
    print('signs of sums',dict(sum_signs),'negative somewhere',has_negative)
    for kind,items in zip(('mass','unsigned','signed'),misses):
        print(kind,'all cuts miss',len(items),items[:30])


if __name__ == '__main__':
    assert __debug__
    if len(sys.argv)>1:
        main(knotinfo(sys.argv[1]),False)
    else:
        main(dt(),True)
