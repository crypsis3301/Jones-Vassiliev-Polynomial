# Does the Jones polynomial detect the unknot?

[Collected notes, Trials 1–10 (PDF)](jones-collected.pdf) · [Master TeX](jones-collected.tex) · [Guide by round](COLLECTION.md#guide-by-round) · [Build and run all checks](COLLECTION.md#build-and-reproduce)

For a classical knot $K$ in $S^3$, does $V_K(t)=1$ imply that $K$ is the unknot $U$? We normalize $V_U=1$ and call a knot with $V_K=1$ a **unit**. **The question remains open.**

**The key distinction is between frequency and count.** Along an exhaustion of all knot types, the fraction of units falls faster than every inverse power of the crossing budget. Yet even one nontrivial unit would force their number to grow at least linearly in the diagram genus budget.

## The exact counting criterion

Let $B(N,g)$ count distinct unoriented unit knot types, including $U$, that admit **one diagram** with at most $N$ crossings and genus at most $g$ from Seifert's algorithm. Count distinct mirrors separately. Let $q$ be the number of **oriented** nontrivial prime unit types.

Along every sequence with $g\to\infty$ and $N/g\to\infty$, the following alternatives exhaust the possibilities.

| Prime units | Number of unit types |
|---|---|
| None | $B(N,g)=1$ |
| Exactly $q$ with $0 < q < \infty$ | $B(N,g)\sim c g^q$ for a constant $c>0$ |
| Infinitely many | $B(N,g)/g^d\to\infty$ for every fixed $d\ge 0$ |

**Why connected sums decide the threshold.** If a nontrivial unit $K$ has a diagram with $a$ crossings and diagram genus $b$, the connected sum of $m$ copies has Jones polynomial $V_K^m=1$ and admits a diagram of cost $(ma,mb)$. Ordinary Seifert genus is additive and positive on $K$, so the powers are distinct. Including the unknot gives

$$
B(N,g)\ge 1+\left\lfloor\min\left(\frac{N}{a},\frac{g}{b}\right)\right\rfloor .
$$

**Detection is equivalent to $B(N,g)=o(g)$ along even one such sequence.** Even $\liminf B(N,g)/g=0$ suffices. The full classification counts mixtures of prime factors and accounts for reversal of orientation.

See [Counting knots with Jones polynomial one, Theorem 1.2 and §2](jones-unit-counts.pdf#page=2) and [the collected proof, Theorem 1.1](01-counts.tex#L27).

The same powers give a second criterion. Let $R(K)$ be the total rank of hat knot Floer homology over $\mathbb F_2$. Every nontrivial knot has $R(K)>1$, and the rank of its $m$-fold connected sum is $R(K)^m$. Thus **any uniform finite bound on $R$ over all units would prove detection**. A separate finite bound at each genus need not control the powers. See [Collected notes, §4.3, p. 19](jones-collected.pdf#page=19).

## How rare are units?

Choose uniformly among **all knot types** satisfying the same diagram bounds. For integers $g\ge 2$ and $N\ge 2^{15g}$, put $E_g=2^{(33/16)g^2+O(g\log(g+1))}$. Then

$$
\Pr(V_K=1)\le E_g N^{-2g-1},
\qquad B(N,g)\le E_g N^{4g-4}.
$$

When $g\to\infty$ and $g=o(\log N)$, every fixed knot eventually enters the population. The probability decays faster than $N^{-A}$ for every fixed $A>0$. The absolute upper bound still allows a single prime exception and all its powers. Among the units in this sample, the probability of the unknot is [exactly $1/B(N,g)$](jones-unit-counts.pdf#page=5). If any nontrivial unit exists, that conditional probability tends to zero.

* [Counting knots with Jones polynomial one, Theorem 1.1](jones-unit-counts.pdf#page=1) gives both bounds. [Jones span and polynomial frequencies across knot types, Theorem 1.1](jones-three-skill.pdf#page=1) treats arbitrary prescribed polynomials and small span.
* For a fixed knot, [Cyclotomic tests and signed Whitehead doubles, Theorem 1.1](jones-two-skill.pdf#page=2) separates $V_K=1$ from other polynomials. If $(t-1)^3$ divides $V_K-1$, either $V_K=1$ or the absolute cyclotomic norms of $V_K(\zeta_p)$ grow exponentially along primes. The remaining topological question is which knots can have $V_K=1$.

## A finite test at each diagram genus

For each fixed $g\ge 1$, the count satisfies $B(N,g)=\Theta_g(N^{d_g})$ for a computable integer $d_g\ge 0$. The algorithm either lists all unit types at this genus bound or gives a line of twist parameters producing infinitely many distinct types. The proof counts types by controlling how often different twist parameters give the same knot.

Write $B(\infty,g)=\sup_N B(N,g)$. An explicit crossing bound $W(g)$ satisfies

$$
B(\infty,g)>1\iff B(W(g),g)>1,
\qquad \log W(g)=\tfrac52 g\log g+O(g).
$$

A shorter witness can be a different knot. The bound leaves open how large the **first failing genus** could be. See [Theorem 2.3, p. 7](jones-collected.pdf#page=7), [Proposition 6.2 and Theorem 6.3, p. 28](jones-collected.pdf#page=28) and the [formula for the crossing bound](04-effective.tex#L212).

## What must a first counterexample evade?

Suppose detection fails. Take a diagram with the least crossing count $C$ over **all nontrivial units**, and let $h$ be its diagram genus. Call finiteness of $B(\infty,g)$ for every fixed $g$ **zero growth**.

* **Face and path tests.** Mark two distinct edges on the same face. Sum the normalized bracket weights of states joining the two marks on one circle. If even one such sum is a monomial, twisting produces $\Omega(N)$ distinct unit types at genus at most $h+1$. A shortest path across $r$ strands gives the same growth at genus at most $h+r+1$ if the extended test is a monomial and both cap costs are below $C$. See [Simultaneous face tests for Jones detection, Theorem 1](jones-face-tests.pdf#page=1), [Theorem 8](jones-face-tests.pdf#page=10), and [Collected notes, §10.1](jones-collected.pdf#page=51).
* **Isolation and switches.** Under zero growth one can choose a diagram attaining $C$ in which no nonzero integral direction in the antiparallel twist parameters preserves unity at every integer step. Even without zero growth, on any labelled oriented $C$-crossing shadow only an $O(C^{-1/2})$ fraction of crossing assignments can represent nontrivial units. Different assignments may give the same knot. See [Theorem 8.1, p. 43](jones-collected.pdf#page=43) and [Theorem 10.4, p. 55](jones-collected.pdf#page=55).
* **Disk rigidity.** Under zero growth, take a disk enclosing $1$ to $C-1$ crossings whose boundary meets the diagram transversely away from crossings. Its relative bracket must have at least two nonzero coefficients in the planar matching basis. With only one coefficient, the tangle would consist of a matching with local unit knots tied into its arcs. Each arc closes below the crossing minimum, so these knots are trivial. Replacing the disk by the matching would lower the crossing count. See [Theorem 11.2 and Corollary 11.3, pp. 59–60](jones-collected.pdf#page=59).

**Why the local argument stops.** For a tangle consisting of $k$ arcs with planar endpoint pairing, [Theorem 11.1, p. 58](jones-collected.pdf#page=58) supplies $\frac{1}{k+1}\binom{2k}{k}$ ordinary knot closures, each adding at most $2(k-1)$ crossings. All have Jones polynomial one exactly when the relative bracket is the matching times a signed monomial. For two arcs, two closures suffice. The original knot supplies just one value. [Section 11.4, p. 61](jones-collected.pdf#page=61) illustrates why it cannot determine the other.

**Two questions remain on this route.** Is $d_g=0$ for every $g$? If so, can a nontrivial unit still exist? The first asks for finiteness at each fixed genus. For the second, it would suffice to show that every least-crossing counterexample triggers one of the growth tests or admits a crossing reduction preserving nontriviality and unity. The sublinear counting criterion would settle both at once.

## Reproducing the face tests

The [face paper](jones-face-tests.pdf) and its [TeX source](jones-face-tests.tex) include two 71-crossing drawings of the unknot on which **every** face sum has multiple terms. On the second drawing even the first derivatives rule out a monomial on every face pair. Extending the test across a single strand exposes a monomial on each drawing. Both drawings admit a simultaneous variation of twists that preserves unity, so neither is isolated.

To rebuild the face paper, run `pdflatex -no-shell-escape -halt-on-error jones-face-tests.tex` three times. The six programs below use only the Python standard library. Run them from this directory with Python 3.10 or newer and assertions enabled. The [full reproduction guide](COLLECTION.md#build-and-reproduce) covers all 16 programs and the TeX build.

```sh
python3 -I -B check_no_hits.py
python3 -I -B check_roots.py
python3 -I -B check_no_hits_alt.py
python3 -I -B check_triangle.py
python3 -I -B check_route.py
python3 -I -B check_controls.py
```

* The [main certificate](check_no_hits.py) includes all braid and bridge moves. It uses unequal evaluations as certificates of polynomial inequality and bounded integer coefficients for the exact comparison at sites 3 and 59.
* The [matrix and root check](check_roots.py) reconstructs the four smaller controls in the paper and checks their 485 cofacial pairs.
* The [alternative certificate](check_no_hits_alt.py) uses directed face walks, rational inversion and a separate unmarked closure sum for the last pair. It imports the braid and Reidemeister routines from the main certificate. The input format of that file is part of the replay.
* The [triangle test](check_triangle.py) checks both drawings, including the 459 nonzero defects after the move.
* The [one-step route](check_route.py) verifies the exact monomial and closure costs after the two added crossings.
* The [other controls](check_controls.py) include the 34-crossing intermediate drawing and [Burton et al., Figure 9](https://arxiv.org/pdf/2104.14076#page=13).

## Proof status

These are research drafts. Independent model instances reviewed selected arguments. The programs check finite examples and intermediate calculations. The results have yet to undergo external peer review or formal verification.
