# Which compositions of knots survive a change of cut?

[Research draft](composition.pdf) · [TeX](composition.tex) · [Checks](verification.txt) · [Research record](STATE.json)

We cut each knot into a fixed number of arcs with marked ends and retain the caps that close the arcs back to that knot. A fixed system of arcs outside disjoint balls reconnects a list of these cuts into a single knot. Copies of the same cut, including mirrors, change together. The endpoint pairings stay fixed. No assumption on the knot type is needed.

## Two classification theorems

**Knot types.** If the output takes only finitely many knot types as we change all the cuts of even one fixed tuple of knots, the reconnection splits geometrically. For every choice of inputs it gives the connected sum of the indicated capped knots and fixed extra knots, allowing the prescribed reflections and traversal orientations. Otherwise the outputs contain exponentially many distinct prime factors through crossing number $N$ at bounded bridge number. See [Theorem 1](composition.pdf#page=2) and [Proposition 7](composition.pdf#page=16).

**Jones polynomials.** Even a bound on the output Jones span for the cuts of one tuple forces the following identity on every tuple with those pairings, by [Theorem 4](composition.pdf#page=4). Write $a_i,b_i$ for ordinary and reflected multiplicities and $R_U$ for the output on any tuple of unknot cuts.

$$
V_R(t)= V_{R_U}(t)\prod_i V_{K_i}(t)^{a_i}V_{K_i}(t^{-1})^{b_i}.
$$

Failure gives output span greater than $n$ on diagrams of $O(n)$ crossings for each fixed input tuple. The proof combines unitary density of cap-preserving braids with a [five-crossing insertion](composition.pdf#page=36) changing the length of the bracket vector. The same proof gives an exact criterion on the exterior tensor after symmetrizing copies of a given input and handedness.

## The consequence for Jones units

Call a knot a unit when $V=1$. Consider an exterior that preserves unity over all marked cuts of a single tuple of units. The formula then holds with fixed factor one. In particular the rule works on cuts of unknots alone.

* If the exterior splits, every additional fixed factor is a unit. Repeating and reflecting a single input cannot improve its ratio of Seifert genus to bridge number minus one.
* If it does not split, even cuts of unknots give nontrivial units. For some fixed bridge bound $B$, let $p_B(N)$ count nontrivial prime units with bridge number at most $B$ and crossing number at most $N$. The lower limit of $\log p_B(N)/N$ is at least $(-\log r)/m$, with $m$ the **largest** number of occurrences of one input and $r=0.6679607\ldots$ from [Section 11](composition.pdf#page=12). For two occurrences this is greater than $0.20176$.
* For fixed markings, copy list and a crossing budget, [Corollary 13](composition.pdf#page=43) prescribes one tuple of unknot cuts testing the entire unity law. The output of any nonsplitting exterior on that test is nontrivial. [Theorem 11](composition.pdf#page=39) gives the powers explicitly. They can be very large.
* Using the additional tangle theorem from [Note 07](../../Detection_8/jones-moment-07/detours.tex), [Sections 40–41](composition.pdf#page=41) give infinitely many prime units sharing reduced Khovanov homology within each family. One may prescribe a finite list of geometric pieces from the construction in the branched double covers. Repeated copies can still be changed together.
* With a weaker premise, [Theorem 3](composition.pdf#page=3) requires success only on simultaneous cap-preserving braid moves of one cut of a unit, with at least three arcs. A nonsplitting exterior then forces growth faster than every polynomial at a fixed bridge bound. [Corollary 10](composition.pdf#page=34) tests that orbit with one prepared cut and a size bound.

**The outstanding step.** No nonsplitting rule passing the test has been found. The existence of one arbitrary nontrivial unit does not presently supply that rule. The two classifications concern fixed reconnections tested across representatives. A procedure using a property of a specially chosen representative needs its own argument that every putative counterexample admits such a representative. Detection and finiteness of the prime exceptions remain open.

## How to verify the files

Run in this directory with Python 3 and a TeX installation containing the imported packages.

```sh
python3 -IB ex10_inversion.py
python3 -IB ex10_bracket.py
pdflatex -halt-on-error -interaction=nonstopmode composition.tex
pdflatex -halt-on-error -interaction=nonstopmode composition.tex
```

The first script checks all 19,942 signed words through weight 30, including slope decoding, multiplicity and the generating function. The second enumerates the 32 bracket states in each hand of the five-crossing insertion and checks the degree encoding for small multiplicities. These calculations check finite parts of the arguments. The proofs and external inputs are in the draft.

[STATE.json](STATE.json) links the mathematical reviews. The supporting Markdown files record intermediate arguments and possible extensions. Section numbers in older reviews can predate insertion of Section 3. The integrated draft governs the final claims. This is local research at the Jones–Vassiliev baseline `9886e08` and has not undergone external peer review.
