"""Independent Jones state sum and integral H1 in the regular A5 covers."""
from collections import Counter
from itertools import permutations, product
from math import comb, prod

L = (3, 3, 2, 3, 2, -1, -1, 3, -2, -3, -3, 2, -3, -2, -1, -2, 3, 3, 2)
R = (-2, 3, 3, -2, -1, 2, -1, -3, -3, -3, 2, 1, 3)


def jones(braid):
    # Count connected components of all closed smoothings by reversible joins.
    ends = list(range(4))
    choices = []
    writhe = 0
    for k, g in enumerate(braid):
        i = abs(g)-1
        a, b = ends[i:i+2]
        c, d = 4+2*k, 5+2*k
        ends[i:i+2] = c, d
        sign = 1 if g > 0 else -1
        writhe += sign
        choices.append(((a,c,b,d,sign), (a,b,c,d,-sign)))
    parent = list(range(4+2*len(braid)))

    def join(a,b):
        while parent[a] != a:
            a = parent[a]
        while parent[b] != b:
            b = parent[b]
        parent[a] = b
        return a, int(a != b)

    initial = len(parent) - sum(join(i,x)[1] for i,x in enumerate(ends))
    totals = Counter()

    def visit(k, count, exp):
        if k == len(choices):
            totals[count-1, exp] += 1
            return
        for a,b,c,d,sign in choices[k]:
            x,i = join(a,b)
            y,j = join(c,d)
            visit(k+1, count-i-j, exp+sign)
            parent[y] = y
            parent[x] = x

    visit(0, initial, -3*writhe)
    assert sum(totals.values()) == 2**len(braid)
    answer = Counter()
    for (l,h), u in totals.items():
        for j in range(l+1):
            t, rem = divmod(-(h+2*l-4*j), 4)
            assert rem == 0
            answer[t] += (-1)**((writhe+l)%2) * u * comb(l,j)
    return {i:v for i,v in sorted(answer.items()) if v}


def inverse(w):
    return [-x for x in reversed(w)]


def reduce_word(w):
    out = []
    for x in w:
        if out and out[-1] == -x:
            out.pop()
        else:
            out.append(x)
    return out


def presentation(braid):
    # Keep track of each original strand and of overpassing labels it sees.
    source = [[], [1], [2], [3]]
    labels = source.copy()
    strands = list(range(4))
    passes = [[] for _ in range(4)]
    for g in braid:
        a, b = abs(g)-1, abs(g)
        if g < 0:
            a,b = b,a
        passes[strands[b]].append(labels[a])
        x,y = labels[a], labels[b]
        labels[a],labels[b] = reduce_word(x+inverse(y)+x),x
        strands[a],strands[b] = strands[b],strands[a]
    i, visited, longitude = 0, [], []
    while i not in visited:
        visited.append(i)
        for over in passes[i]:
            # a_j=x_j a_1, and conjugation by a_1 inverts each letter.
            longitude = reduce_word(over + [-v for v in longitude])
        i = strands.index(i)
    assert len(visited) == 4 and i == 0
    return [reduce_word(x+inverse(y)) for x,y in zip(labels,source)], longitude


G = [g for g in permutations(range(5))
     if prod(g[j]-g[i] for j in range(5) for i in range(j)) > 0]
assert len(G) == 60
mul = [[G.index(tuple(a[i] for i in b)) for b in G] for a in G]
inv = [r.index(0) for r in mul]


def evaluate(word, values):
    h = 0
    for j in word:
        h = mul[h][values[j]]
    return h


def values_for(triple):
    x,y,z = triple
    return (0,x,y,z,inv[z],inv[y],inv[x])


def count_maps(rels):
    # Test longer words only if all shorter relations hold.
    words = sorted(rels,key=len)
    return sum(all(evaluate(w,v) == 0 for w in words)
               for v in map(values_for,product(range(60),repeat=3)))


def lifted_relations(rels, v):
    # Remove a spanning tree. Edges are indexed by (generator, initial vertex).
    tree, seen, queue = set(), {0}, [0]
    for h in queue:
        for j in range(1,4):
            k = mul[h][v[j]]
            if k not in seen:
                seen.add(k)
                queue.append(k)
                tree.add((j,h))
    assert len(seen) == 60 and len(tree) == 59
    edges = sorted(set(product(range(1,4),range(60))) - tree)
    assert len(edges) == 121
    result = []
    for w in rels:
        for start in range(60):
            h = start
            row = Counter()
            for j in w:
                k = mul[h][v[j]]
                if j > 0:
                    row[j,h] += 1
                else:
                    row[-j,k] -= 1
                h = k
            assert h == start
            result.append([row[e] for e in edges])
    return result


def diagonal(rows):
    # Integer row and column operations. Divisibility ordering is unnecessary.
    values = []
    while rows and rows[0]:
        pos = min(((abs(x),i,j) for i,r in enumerate(rows)
                   for j,x in enumerate(r) if x), default=None)
        assert pos is not None, 'free summand'
        _, i, j = pos
        rows[0],rows[i] = rows[i],rows[0]
        for row in rows:
            row[0],row[j] = row[j],row[0]
        a = rows[0]
        for i,b in enumerate(rows[1:],1):
            q = b[0] // a[0]
            if q:
                rows[i] = [x-q*y for x,y in zip(b,a)]
        if any(b[0] for b in rows[1:]):
            continue
        # Only first row affected by column subtractions at this stage.
        for j in range(1,len(a)):
            a[j] %= a[0]
        if any(a[1:]):
            continue
        values.append(abs(a[0]))
        rows = [b[1:] for b in rows[1:]]
    assert len(values) == 121
    return [d for d in values if d > 1]


if __name__ == '__main__':
    for name, braid in [('L',L),('R',R)]:
        rels, longitude = presentation(braid)
        poly = jones(braid)
        assert poly == {-6:1,-5:-2,-4:2,-3:-2,-2:1,1:2,2:-2,3:2,4:-1}
        assert sum(x*(-1)**(k%2) for k,x in poly.items()) == 1
        count = count_maps(rels)
        assert count == (241 if name == 'L' else 1)
        print(name, poly, 'A5 maps', count)
        if name == 'L':
            for triple in [(0,16,5),(3,15,6)]:
                vals = values_for(triple)
                f = evaluate(longitude, vals)
                n = next(i for i in range(1,6) if evaluate([1]*i,[0,f]) == 0)
                entries = diagonal(lifted_relations(rels, vals))
                assert f == evaluate([-x for x in longitude], vals)
                if triple == (0,16,5):
                    assert n == 2 and entries == [7,21,399,399,798]
                else:
                    assert n == 1 and entries == [2]*12+[4]*5+[8]+[40]*3
                    assert prod(entries) == 2**34 * 5**3
                print(triple, 'branch order', n, 'H1 cyclic orders', entries,
                      'cardinality', prod(entries))
