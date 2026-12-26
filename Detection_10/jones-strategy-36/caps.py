"""Look for two different rational 3-tangles with projectively equal bracket.

Start with (12)(34)(56). Each step applies one signed adjacent half twist.
Before merging *any* pair of modular states, check the actual tangle by
boundary compressions. A failed check produces candidates, not a knot claim.
"""
from itertools import permutations
import sys

def pairings():
    result = []
    for p in permutations(range(6)):
        if any(p[i] == i or p[p[i]] != i for i in range(6)):
            continue
        if not any(i < j < p[i] < p[j] for i in range(6) for j in range(6)):
            result.append(p)
    if len(result) != 5:
        raise ValueError("Unexpected dimension")
    return result

MATCH = pairings()
BASE = (1, 0, 3, 2, 5, 4)
SEED = tuple(int(p == BASE) for p in MATCH)
REVERSE = tuple(MATCH.index(tuple(5-i for i in reversed(p))) for p in MATCH)
MOVES = (1,-1,2,-2,3,-3,4,-4,5,-5)
CAPS = ('a','A','b','B','c','C')

def matrices(mod, x):
    # x=A^(-2), normalized crossing I+x^(+/-1)e_i
    y = pow(x, -1, mod)
    delta = (-x-y) % mod
    table = {}
    for g in MOVES:
        i = abs(g)-1
        scale = x if g > 0 else y
        outputs = []
        for j, p in enumerate(MATCH):
            if p[i] == i+1:
                outputs.append((j, j, scale*delta % mod))
            else:
                q = list(p)
                q[p[i]], q[p[i+1]] = p[i+1], p[i]
                q[i], q[i+1] = i+1, i
                outputs.append((j, MATCH.index(tuple(q)), scale))
        table[g] = outputs
    return table

def step(v, action, mod):
    w = list(v)
    for j, k, c in action:
        w[k] += c*v[j]
    inv = pow(next(t%mod for t in w if t%mod), -1, mod)
    return tuple(t*inv % mod for t in w)

def reduce_product(a, b):
    i = 0
    while i < min(len(a),len(b)) and a[-i-1] == b[i].swapcase():
        i += 1
    return a[:len(a)-i]+b[i:]

def artin(state, g):
    # Precompose the homomorphism encoded by state with sigma_g.
    i = abs(g)-1
    a, b = state[i:i+2]
    if g > 0:
        new = (reduce_product(reduce_product(a,b),a[::-1].swapcase()), a)
    else:
        new = (b, reduce_product(reduce_product(b[::-1].swapcase(),a),b))
    return state[:i]+new+state[i+2:]

def same_caps(projected, previous):
    # Starting tuple represents inclusion after undoing the new braid.
    # Apply the old braid to the three cap curves before this map.
    for g in reversed(previous):
        projected = artin(projected, g)
    return all(projected[i] == projected[i+1][::-1].swapcase() for i in (0,2,4))

def run(depth, mod, x):
    table = matrices(mod, x)
    for g in MOVES:
        if artin(artin(CAPS, g),-g) != CAPS:
            raise ValueError("Inverse action")
        if step(step(SEED, table[g],mod), table[-g],mod) != SEED:
            raise ValueError("Inverse bracket")
    # Tuples of letters are written in order of application, oldest first.
    reps = {SEED: ()}
    front = [(SEED, (), CAPS)]
    print(f"modulus {mod}, x {x}")
    print("depth  new  total  checked_merges  flip_fixed_new")
    print(0,1,1,0,1)
    for r in range(1,depth+1):
        following = []
        merged = fixed = 0
        for v, word, projection in front:
            for g in MOVES:
                w = step(v, table[g], mod)
                new = artin(projection, -g)
                if w in reps:
                    if not same_caps(new, reps[w]):
                        print("Unresolved collision", word+(g,), reps[w], w)
                        raise SystemExit(1)
                    merged += 1
                else:
                    reps[w] = word+(g,)
                    following.append((w, reps[w], new))
                    reflected = tuple(w[j] for j in REVERSE)
                    if w == reflected or all((a+b)%mod == 0 for a,b in zip(w,reflected)):
                        fixed += 1
        if 10*len(front) != len(following)+merged:
            raise ValueError("Incomplete frontier")
        front = following
        print(r,len(front),len(reps),merged,fixed,flush=True)

if __name__ == "__main__":
    run(*map(int,sys.argv[1:]))
