"""Finite combinatorial checks for power.md. Run with Python 3.10+.

For each of the vertical configurations, enumerate all near/far
relations extending only the triangle-inequality consequences in the
proof. Try both signs on every pair node and every singleton center.
Search for an opposite-sign near matching of all but one class.
All labels denote distinct nodes even if their level values coincide.
The solver used in exploratory work is unnecessary here.
"""
from itertools import combinations, product

def edge(u, v):
    return ''.join(sorted([u, v]))

def can_match(letters, near, free=True):
    if not letters:
        return True
    (u, a), *rest = letters
    if free and can_match(rest, near, False):
        return True
    return any(a != b and (u == v or edge(u,v) in near)
               and can_match(rest[:i] + rest[i+1:], near, free)
               for i, (v, b) in enumerate(rest))

def check(label, multisets, far, rules):
    nodes = 'H' + ''.join(multisets)
    edges = sorted(set(edge(i,j) for i,j in combinations(nodes,2)) - set(far))
    count = 0
    for mask in product([False,True], repeat=len(edges)):
        near = {x for x,b in zip(edges,mask) if b}
        # The isolated-level lemma requires some extra neighbor of H.
        if not any(edge('H', x) in near for x in multisets):
            continue
        if any(trigger in near and other in near for trigger,other in rules):
            continue
        for signs in product([0,1], repeat=len(multisets)):
            letters = [('H',0),('H',0),('H',1),('H',1)]
            for x,a in zip(multisets,signs):
                letters.extend([(x,a)]*multisets[x])
            count += 1
            assert not can_match(letters, near), (label, near, signs)
    print(label, count, 'cases checked')

# Four degrees. A singleton C and two same-sign pairs X,Y.
groups = dict(X=2,Y=2,C=1)
check('X-H-Y-C', groups, ['HX','HY','CH'], [])
check('C-H-X-Y', groups, ['CH','HX'], [('HY','XY'),('HY','CY')])
check('H-X-Y-C', groups, ['HX'], [(a,b) for a in ['HY','CH'] for b in ['CX','XY']])

# Three degrees, R=9. A,B,C stand for the three central indices.
groups = dict(X=2,A=1,B=1,C=1)
check('central survivor', groups, ['HX','AH','BH','BX'],
      [('CH','CX'), ('CH','BC')])
for r in (1,2):
    Hside, Xside = 'ABC'[:r], 'ABC'[r:]
    check('noncentral survivor '+str(r), groups,
          [a+'H' for a in Hside] + [a+'X' for a in Xside],
          [('HX',a+'X') for a in Hside]+[('HX',a+'H') for a in Xside]+
          [(a+'H',b+'X') for a in Xside for b in Hside])

# Three degrees, R=7. E,F are the consecutive additional indices.
check('rank seven', dict(X=2,C=1,E=1,F=1), ['HX','CH','CX'],
      [(a+'H',b+'X') for a in 'EF' for b in 'EF'])
