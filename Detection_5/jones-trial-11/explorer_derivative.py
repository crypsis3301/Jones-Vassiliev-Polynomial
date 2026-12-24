"""Test the derivative formula against the state sum, without external libraries."""
from fractions import Fraction
from itertools import combinations
from math import comb
from pathlib import Path
import runpy
core = runpy.run_path(str(Path(__file__).with_name("explorer_check.py")))
det, edges = core["det"], core["edges"]

def forest_expression(weighted_edges):
    # All six vertices, grounded at vertex 6.
    L = [[0]*6 for _ in range(6)]
    for u,v,w in weighted_edges:
        L[u-1][u-1] += w
        L[v-1][v-1] += w
        L[u-1][v-1] -= w
        L[v-1][u-1] -= w
    L = [r[:-1] for r in L[:-1]]
    tau = det(L)
    G = [[Fraction((-1)**(i+j)*det([r[:j]+r[j+1:] for r in L[:i]+L[i+1:]]),tau)
          for j in range(5)] + [0] for i in range(5)] + [[0]*6]
    two = sum(G[i][i] for i in range(5))
    tree = 0
    for a,b,w in weighted_edges:
        i,j = a-1,b-1
        two -= w*(G[i][i]*G[j][j]-G[i][j]**2)
        tree += Fraction(G[i][i]+G[j][j]-2*G[i][j],2)
    return tau, two*tau, tree

def bracket_and_subgraphs(weighted_edges):
    co = {}
    trees = two = one = 0
    for X in range(1 << len(weighted_edges)):
        parts = list(range(7))
        exp = 0
        weight = 1
        for j,(a,b,w) in enumerate(weighted_edges):
            if not X & (1 << j):
                continue
            u,v = parts[a],parts[b]
            parts = [u if t == v else t for t in parts]
            exp += 2*w
            weight *= w
        k = len(set(parts[1:]))
        m = X.bit_count()
        trees += weight * ((k,m)==(1,5))
        two += weight * ((k,m)==(2,4))
        one += weight * ((k,m)==(1,6))
        loops = 2*k-6+m-1
        for r in range(loops+1):
            power = exp+2*loops-4*r
            co[power] = co.get(power,0)+(-1)**loops*comb(loops,r)
    assert all((p-2)%4 == 0 for p,w in co.items() if w)
    # Divide out the common value A^2= i at the evaluation point only.
    values = [(p,w*(-1 if ((p-2)//4)%2 else 1)) for p,w in co.items() if w]
    deriv = Fraction(sum(p*w for p,w in values), 4*sum(w for p,w in values))
    return trees,two,one,deriv

for k in range(5):
    for S in combinations(range(4),k):
        E = [(a,b,-w if j in S else w) for j,(a,b,w) in enumerate(edges)]
        t,f,g = forest_expression(E)
        trees,two,one,deriv = bracket_and_subgraphs(E)
        assert t == trees and f == two
        assert deriv == Fraction(one-two,trees)+g, (S,deriv,g)
print("16 exact first derivatives agree. All forest and tree counts agree.")
