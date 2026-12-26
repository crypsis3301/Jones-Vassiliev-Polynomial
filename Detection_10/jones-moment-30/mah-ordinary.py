"""Check first increasing coefficients using ordinary parallel strands.

The gap consists of three positive first generators. No fused crossings
or Jones–Wenzl projectors are used. Encode x=1+h jets modulo h^4 by
setting h=2^80 and reducing mod 2^320. See mah-pattern.md for bounds.
"""
from itertools import combinations
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise ValueError("Enable assertions")

word = [1]*3 + run_path(str(Path(__file__).resolve().parents[1] /
                            '../Detection_9/jones-moment-08/fresh.py'))['B']
H = 1 << 80
modulus = H**4
mask = modulus-1
x = H+1

def unpack(n):
    out = []
    for _ in range(4):
        v = (n+H//2) % H - H//2
        out.append(v)
        n = (n-v)//H
    return tuple(out)

def cross(v, j, factor, stay, right):
    """Positions from input left to right are bits 0, 1, ..."""
    out = {}
    both = 3 << j
    for a, c in v.items():
        mode = (a >> j) & 3
        if mode in (0,3):
            out[a] = c
        else:
            b = a ^ both
            out[b] = (out.get(b,0)+factor*c) & mask
            if mode == right:
                value = (stay*c) & mask
                if value:
                    out[a] = (out.get(a,0)+value) & mask
    return out

def coefficient(r, shift):
    nest = []
    for a in range(1<<r):
        bits = a
        for j in range(r):
            if (a>>j) & 1 == 0:
                bits |= 1 << (2*r-1-j)
        count = a.bit_count()
        nest.append((bits,pow(-x,count,modulus),pow(-x,count-r,modulus)))
    letters = []
    for letter in word:
        s = 1 if letter>0 else -1
        base = r*(abs(letter)-1)
        for i in range(r):
            for j in range(r+i-1,i-1,-1):
                letters.append((base+j, pow(x,s,modulus),
                                1-pow(x,2*s,modulus),1 if s>0 else 2))
    total = 0
    for positions in combinations(range(3*r),r-shift):
        common = sum(1<<j for j in positions)
        v = {common | (a << (3*r)): cup for a,cup,_ in nest}
        for letter in letters:
            v = cross(v, *letter)
        total += sum(cap*v.get(a | (common << (2*r)), 0) for a,_,cap in nest)
    return unpack(((-1)**r*total) & mask)

if __name__ == '__main__':
    for r in range(1,4):
        for shift in range(r,0,-1):
            value = coefficient(r,shift)
            print(r,shift,value,flush=True)
            expected = -96*r*(r-1)*(r+4) if shift==1 else 0
            assert value == (0,0,0,expected)
