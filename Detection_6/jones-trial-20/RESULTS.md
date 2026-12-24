# Trial 20 — the full Jones polynomial and icosahedral representations

**Finite prime support remains open.** For a classical knot $K$ let $V_K$ be the ordinary normalized Jones polynomial, $Y_2(K)$ the double branched cover, and
```math
          a(K)=|\mathrm{Hom}(\pi_1Y_2(K),A_5)|.
```
Does a finite set contain all rational prime divisors of the counts on **prime knots with $V_K=1$ identically**? This is necessary for finiteness of prime Jones units. We worked from [ab17fb76](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/tree/ab17fb76c90e6d98f90120aca6980a79e43abd7a) and [Trial 19](../jones-trial-19/RESULTS.md). No theorem here infers another successful closure from a local twist.

The determinant of a unit is one. Its cover group is perfect and any nontrivial map to $A_5$ is surjective. Thus $a(K)=1+120r$, where $r$ counts the kernels of surjections. The question is what the **entire** identity adds to this arithmetic restriction.

## 1. A discrepancy that would force exact prime units

Compare the full generic Temperley–Lieb bracket of a braid with its action on tuples of $A_5$ colors. The color generator replaces two adjacent entries by
```math
                  (x,y)\longmapsto(xy^{-1}x,x).
```

**Theorem.** If in any degree two braids have equal generic brackets up to a scalar but different color actions, then for **every** $j\ge0$ there exist infinitely many hyperbolic prime knots $K$ of unbounded genus with
```math
                         V_K=1,\qquad a(K)=1+240j .
```
For each fixed $j$ the bridge number can stay bounded. Every rational prime above five would divide some such count. A discrepancy on the two smaller involution actions of [the proof](rigidity.md) permits the full list $1+120j$.

Consequently **omitting even a single prime above five** from the support on exact prime units forces the entire finite color action in every degree to factor through the full projective generic bracket braid image. There is also a stronger necessary condition on the smaller representation on planar pairings. In every sufficiently large even degree its projective matrix must determine all three finite permutations used to count representations. No finite collection of reductions of that matrix to finite rings determines even one of those permutations.

The proof uses [Roberts–Venkatesh full monodromy](https://msp.org/ant/2015/9-3/ant-v9-n3-p01-s.pdf#page=15) on generating tuples. One moved tuple can be extended to a moved orbit by appending fixed generators. Normality and simplicity then allow prescribed intersections between the top and bottom pairing conditions. Commutators in the kernel close with exactly the unknot bracket and zero writhe. The [distance argument](prime.md) gives primeness and unbounded genus while keeping those arithmetic data.

**We have no example of the discrepancy.** Equality of one knot polynomial supplies only a normalized matrix coefficient. It does not give equality of the entire braid matrix. Conversely, factorization alone would not prove finite support.

## 2. Exact signed identities at every prescribed count

The [integral theorem for prime knots](prime-span.md) gives a limitation on all polynomial **equalities** in the Jones coefficients, including nonlinear ones. Fix any nonnegative integer $r$ and any degree $d\ge1$. Then there are finitely many hyperbolic prime knots $K$ and integers $b_K$ with
```math
 \det K=1,\qquad a(K)=1+120r,\qquad V_K\ne1,\qquad
             \sum_K b_K\prod_{i=1}^d V_K(t_i)=1 .
```
The $t_i$ are independent variables. Each summand uses **the same individual knot in all $d$ factors**. We may prescribe arbitrarily large lower bounds on the genus and the Jones span of every knot. We may also require $V_K\equiv1$ in any chosen finite quotient of $\mathbb Z[t^{\pm1}]$. More generally the reference can be the polynomial of any determinant-one knot.

The coefficients $b_K$ sum to one and can have both signs. **This is an exact integer identity among polynomials.** It does not realize one as the Jones polynomial of any of the knots.

In particular pick $p>5$ and fix $r$ with $p\mid1+120r$. A polynomial equality of any fixed finite degree in all Jones coefficients that is valid for every determinant-one hyperbolic prime knot with this count must also hold at the constant polynomial one. One can even choose the equality by a finite Jones residue test. The proof takes the same linear combination of the equalities. Lower degrees are recovered by setting some variables to one.

An individual-knot consequence is stronger than an assertion about a linear span alone. Any finite list of integer polynomial statistics of the coefficient array can **simultaneously** take the unknot values modulo any chosen power of a single prime on an actual hyperbolic prime knot with the prescribed count and arbitrarily large Jones span. The [last section](prime-span.md#matching-finite-tests-on-one-individual-prime-knot) proves this with a polynomial indicator. Taking $Q(V)=\sum_i([t^i](V-1))^2$ illustrates the distinction. Its congruence can be satisfied at every prescribed finite precision. Its exact vanishing as a nonnegative integer is equivalent to unity.

### Proof structure

1. The [finite permutation construction](quantum.md) prescribes the count while preserving arbitrary finite Laurent residues. For the unknot reference, one can additionally match arbitrary exact Taylor orders at both signs, at fixed bridge bound depending only on $r$. The [geometric argument](prime.md) also works here. These finite-stage examples may change with precision.
2. [An integral module argument](integral.md) uses auxiliary knots of count one. Multiplying by their Jones polynomials preserves the prescribed count under connected sum. A resultant calculation gives a finite module, and [Krull intersection](https://stacks.math.columbia.edu/tag/00IP) turns the finite tests into an exact integer linear combination. This passage is justified for the additive span.
3. [An alternating matrix identity](prime-span.md) replaces each summand by an integer combination of hyperbolic prime knots. Fixed separating letters in the matrix identity ensure that every term other than the selected one has large bridge distance. The group actions retain the count and extra finite tests retain positive span. The [distance comparison](https://arxiv.org/pdf/2105.00631#page=4) and [Bachman–Schleimer bounds](https://arxiv.org/pdf/math/0308297#page=13) give the genus and hyperbolicity claims.

## 3. Two complementary checks

The [common-shadow construction](color.md) keeps the complete multiset of colorings on $90n$ marked crossings while changing at most 54 exterior crossings. Four prime Alexander-trivial examples have count $1+600\cdot121^n$ and their exterior bracket functionals average exactly to that of the unknot resolution. This rules out certain linear inequalities even with the colors in that large region specified. Exterior colors on boundary assignments the marked region cannot realize remain available to other arguments.

An [independent algebraic construction](explore.md) keeps the Alexander polynomial one in a rational signed tensor identity for infinitely many primes dividing the counts. This version allows connected sums and requires divisibility rather than one prescribed count.

## Where the argument stops

The results distinguish equality of a single matrix coefficient, equality of matrices, and membership in a signed span. The large permutation actions give arithmetic control in the latter two settings. The open issue is the first. Even agreement in every separately specified finite quotient can be achieved without a common classical representative. Compactness produces a profinite braid, which does not solve the classical problem.

The remaining direct question can be asked on any one bridge presentation. With the three actions $H=G,S,W$, let $e_H$ count matching intersections on the generating orbits as in [rigidity.md](rigidity.md). For a braid closing to an exact unit,
```math
                 a(K)=1+120(e_G+e_S+2e_W).
```
One must control these actual nonnegative intersection numbers on the set where the single normalized bracket coefficient equals one. Showing that all three vanish would prove $a(K)=1$. Uniform finite support would suffice for the current target. Polynomial equalities forced by the count alone are ruled out in the sense of Section 2. The opposite implication, from one exact identity to a restriction on intersections, remains open.

## Record and review

| Argument | Independent model review |
|---|---|
| [Simultaneous finite tests](quantum.md) | [Group actions and monodromy](quantum-review.md) |
| [Exact braid alternative](rigidity.md) | [Three targets and stabilization](rigidity-review.md) |
| [Hyperbolic prime realization](prime.md) | [Dynamics and distance conventions](prime-review.md) |
| [Integral coefficient span](integral.md) | [Module proof and residue refinement](integral-review.md) |
| [Prime-only integral theorem](prime-span.md) | [Alternation and individual tests](prime-span-review.md) |
| [Common marked shadow](color.md) | [Exact bracket and counts](color-review.md) |
| [Alexander-trivial tensor obstruction](explore.md) | [Direct four-strand calculation](explore-review.md) |

Run `python3 -IB jones-trial-20/check.py` from the `Detection_6` directory. It also calls the relevant checks in Trial 19. It tests the finite actions, separation of letters on small permutations, arithmetic identities, coefficient calculations and explicit color enumerations. The infinite existence arguments use the proofs and cited theorems. The reviews are independent model reviews, without formal verification or external peer review.
