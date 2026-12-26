"""Check open crossing obstructions on the 5-, 6- and 30-trivial four-braid examples."""
from math import gcd
from pathlib import Path
from runpy import run_path
import sys

here = Path(__file__).resolve().parent
lib = run_path(str(here/'profile.py'))
archive = (Path(sys.argv[1]) if len(sys.argv)>1 else here.parents[1])
jvp = run_path(str(archive/'01-applications'/'JVP_check.py'))
add,delta = jvp['add'],jvp['times_delta']
start = (4,5,6,7,0,1,2,3)


def act(terms,word):
    # Like the applications check. Strip the A factor from each braid crossing.
    for letter in word:
        i = 3+abs(letter)
        j = i+1
        sign = 1 if letter>0 else -1
        nxt = {}
        for p,c in terms.items():
            add(nxt.setdefault(p,{}),c)
            if p[i] == j:
                delta(nxt[p],c,sign)
            else:
                h = list(p)
                h[p[i]],h[p[j]],h[i],h[j] = p[j],p[i],j,i
                add(nxt.setdefault(tuple(h),{}),c,sign)
        terms = {p:c for p,c in nxt.items() if c}
    return terms


def exterior(terms, index):
    # Close the two unused strands, leaving the other four endpoints open.
    a,b = {},{}
    for p,c in terms.items():
        h = list(p)
        for i in range(4):
            if i in (index,index+1):
                continue
            j = 4+i
            if h[i]==j:
                d = {}
                delta(d,c,0)
                c = d
            else:
                h[h[i]],h[h[j]]=h[j],h[i]
        assert h[index] in (index+1,4+index)
        add(a if h[index]==index+4 else b,c)
    return a,b


def transpose(terms):
    # A half turn exchanging the two horizontal edges acts by the
    # anti-involution fixing every Temperley--Lieb generator.
    return {tuple(p[i^4]^4 for i in range(8)):c for p,c in terms.items()}


def check(m,closing):
    w = jvp['W'+str(m)]
    diff = jvp['trace_jones_diff'](w,closing)
    assert gcd(*diff.values()) == m
    # Save selected prefix states. Close the suffix cyclically to the prefix.
    word = w+closing
    indices = [len(word)-j for j in range(1, min(13,len(word)+1))]
    pre = {start:{0:1}}
    scores = []
    for j,l in enumerate(word):
        if j in indices:
            # The exterior is suffix * prefix. Prepend the suffix by
            # transposing, appending the reversed word and transposing back.
            t = transpose(act(transpose(pre),word[:j:-1]))
            a,b = exterior(t,abs(l)-1)
            sign = 1 if l>0 else -1
            v = {}
            # d+z^sign = -z^(-sign), 1+d z^sign = -z^(2 sign).
            # Writhe 3, so multiply by -z^3.
            add(v,a,3-sign)
            add(v,b,3+2*sign)
            add(v,{0:-1})
            assert v == {2*k:n for k,n in diff.items()}
            D = lib['obstruction'](a,b)
            assert D%m==0
            scores.append(D)
        pre = act(pre,[l])
    assert any(scores)
    print('modulus',m,'length',len(word),'gcd of D for final 12 crossings',gcd(*scores),
          'nonzero',sum(d!=0 for d in scores),'out of',len(scores),flush=True)


if __name__=='__main__':
    assert __debug__
    for modulus,ending in ((6,'Q'),(5,'P'),(30,'P')):
        check(modulus,jvp[ending])
