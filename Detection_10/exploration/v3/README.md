# Exact Taylor data and the Jones detection problem

[Interpolation theorem](INTERPOLATION.md) · [Double branched covers](COVER.md) · [Four-strand theorem](FOUR.md) · [Proof planner](round-04/index.html)

## Main results

Write $s=q-1$. A jet through order $N$ is the list of integer coefficients of $1,s,\ldots,s^N$ in $V(1+s)$. The results concern all classical knots. The ordinary Jones unknot detection problem remains open here.

1. **Exact test at fixed Alexander module.** Take the Jones jet of $J$ and the integral Alexander module of $K$. For $N\ge2$ these occur together precisely when
   $$
   a_2(J)=a_2(K),\qquad \Delta_J(-1)\equiv\Delta_K(-1)\pmod{2^{N+2}}.
   $$
   Here $a_2$ is the second Conway coefficient and the Alexander value is signed. At the unknot, matches of every finite order exist in a given module exactly when $a_2=0$ and $\Delta(-1)=1$. The knot may depend on the order. The [proof](INTERPOLATION.md) also gives the first impossible order when there is one.
2. **Full and truncated polynomials can behave differently.** For any $n$, there are $n$ Alexander modules with the same Alexander polynomial whose sets of Jones jets agree at every finite order, yet whose sets of full Jones polynomials are pairwise disjoint. [The double cover argument](COVER.md) separates them by the sixth-root evaluation. The example has determinant $3^n$, so it provides no sixth-root obstruction at the unknot.
3. **Sharp realization.** From any starting knot, changing four co-oriented intervals suffices to realize every allowable finite Jones jet. Four is the least possible universal braid width. When the first changed order $d$ is at least 3, the integer step in that coefficient is six. It is twelve with the Alexander module fixed. Higher coefficients are subject to the ideal conditions of [FOUR.md](FOUR.md) and [ALEXANDER.md](ALEXANDER.md). The steps refer to the first change.

The unrestricted existence question is close to [Nikkuni's sharp pairs](https://arxiv.org/pdf/1602.02584#page=3) and [Habiro's group result](https://arxiv.org/pdf/math/0001185#page=39). The local four-strand construction, the fixed-module question and the distinction between full and truncated images are the focus of this draft. No priority claim is made.

## How the investigation changed direction

The previous search chose a braid in the Burau kernel, conjugated it and changed the closure. It produced examples that passed many tests, then failed exact Jones unity. This round replaces the finite sample by proofs about the whole proposed mechanism.

| Question | Answer and evidence |
|---|---|
| Could a different exterior make one of those insertions invisible? | [INSERTIONS.md](INSERTIONS.md) proves that powers of either braid give distinct Jones polynomials in every surrounding knot. The computation treats all 384 knot wirings among 945 pairings. |
| Can a whole group of insertions preserve a fixed Jones polynomial? | [SUBGROUP.md](SUBGROUP.md) proves that the five-dimensional Jones image of such a Burau-kernel subgroup must be abelian for a co-oriented exterior. The proof specializes a matrix algebra and uses a rational Gram form at the prime 3. |
| Can separate changes be detected in a composite word? | [LATTICE.md](LATTICE.md) supplies a sequence of insertions with distinct first orders in every knot exterior. Ordered products recover all their exponents from $V$. The proof uses an integral period-two recurrence. |
| Does imposing full equality on two different knots force their colorings to agree? | [REVERSAL.md](REVERSAL.md) gives infinitely many different common Jones polynomials for pairs with trivial Alexander module, with one versus six $A_5$ representations after a meridian is fixed. The scalar value rules out unity in this family. |

Studying the first changed order led to a search for braid operations that isolate an arbitrary Taylor coefficient. Commutators in the symmetric group algebra gave the four-strand construction. A two-loop clasper and an explicit Pauli matrix contraction gave the fixed-module correction. [SURGERY.md](SURGERY.md) includes a direct multiplicity and sign check, addressing the sign misprint in the cited argument of Conant and Teichner.

## Reproduce from the project root

Use Python 3.10 or later. The code uses the standard library. It checks the finite parts of the proofs.

~~~sh
python3 -B -m unittest discover -s tests -q
python3 -B -m math_explorer.check
python3 -B exploration/v3/check_independent.py
python3 -IB exploration/v3/reversal.py
python3 -B -m math_explorer verify exploration/v3/round-04
~~~

Try these examples.

~~~sh
python3 -B -m math_explorer jets '[1,0,0,12]'
python3 -B -m math_explorer jets '[1,0,0,1]'
python3 -B -m math_explorer interpolate 0 17 0 1 3
python3 -B -m math_explorer fixed-jets '[1,0,0,0,0]' '[1,0,0,12,30]'
python3 -B -m math_explorer insertions
~~~

The first two calls return a factored braid and an obstruction, respectively. The third asks whether the unknot can be matched through order three in a module with $a_2=0$ and signed value 17. The answer is no. The fourth checks membership relative to an actual base jet. It returns coefficients of the ideal multiplier. It does not draw the clasper surgery. The fifth checks the local obstructions.

## Review and resumption

The reviewed [four-strand](review-1.json) and [interpolation](review-2.json) submissions extend [version 2](../v2/README.md). Reviews are independent model reviews. They are neither formal proofs nor external peer review. The corrected Wirtinger transpose in the reversal proof is explicit. A standalone implementation using the full diagram basis verifies the width-four steps, a 61,107-letter braid and the two complete tables of endpoint pairings. The direct STU expansion in [theta.py](../../math_explorer/theta.py) checks the signed theta weight in degrees 3 through 9, independently of the general matrix contraction. All infinite assertions depend on the written proofs and cited inputs.

The proof planner retains six conditional plans in four classes. The new results change which tests can distinguish entire Alexander modules. They do not certify an actual nontrivial unit or settle a premise of the universal detection plan. At determinant one the sixth-root rank is zero. The next exact question is whether another evaluation can separate full Jones images **inside** the determinant-one, $a_2=0$ locus despite the identical finite jets. A useful answer needs a proven restriction for every knot in a specified module. Testing only one representative cannot supply it. A second route is to find a genuinely trace-preserving individual word in the five-dimensional representation, beyond the single-power families excluded here.
