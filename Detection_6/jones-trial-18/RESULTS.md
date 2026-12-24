# Trial 18 — finite groups and the exact Jones identity

**Finiteness remains open.** Let $q$ count nontrivial oriented prime knots in the three-sphere with normalized ordinary Jones polynomial $V_K=1$. We obtained a restriction on the groups needed to test finiteness and two obstructions to deriving that bound from weaker conditions. Every knot in the main countertests is a certified **nonunit**. Nothing here exhibits an exception to Jones detection.

## The main obstruction holds for one fixed group

Write $c=c(K)$ for minimal crossing number, $Y_2(K)$ for the double cyclic branched cover, and
```math
                 a(K)=|\mathrm{Hom}(\pi_1Y_2(K),A_5)|.
```
The group $A_5$ consists of the 60 even permutations of five letters. Multiplicative rank means the rational dimension of the integer vectors of prime exponents in the counts. Infinite rank means that arbitrarily large finite lists of these positive integers are multiplicatively independent.

[**Main theorem and proof**](growth.md). Even among nontrivial prime knots with trivial Alexander polynomial satisfying both conditions
```math
 \begin{aligned}
  V_K(t)&\equiv 1\pmod{\,2^{\lceil c^{1/3}\log_2(c+2)/32\rceil}}
                        &&\text{coefficient by coefficient},\\
  V_K(t)-1&=O\big((t-1)^{1+\lfloor c^{1/3}/2\rfloor}\big)
                        &&\text{at }t=1,
 \end{aligned}
```
the values $a(K)$ have **infinite multiplicative rank**. One can exclude the prime divisors of 60 and any fixed finite list of additional primes from each count. In fact all the constructed knots have $V_K\ne1$.

This matters because finiteness of the prime unit set would force finite rank on exact units at this one group. The theorem tests an attempted proof by reducing *the entire polynomial* modulo powers of two. The rank bound fails even with the stated growing precision and Taylor information together. The statement allows other methods using exact equality.

**How the construction works.** The starting tangle comes from [Eliahou and Fromentin](https://arxiv.org/pdf/1610.05560#page=3). A reflected pair cancels its Alexander coloring effect. An explicit calculation in $A_5$ gives a different effect on the double cover. We arrange $d$ sites so that straightening any one of them erases the intervening braid. The Jones differences at all the sites then multiply. A braid on doubled strands preserves the necessary nonconstant colorings. Taking one variable site leaves just six possible exponential bases in the count, independent of $d$. The uniform [finite-rank equation theorem of Evertse, Schlickewei and Schmidt](https://arxiv.org/pdf/math/0409604#page=2) turns this into unbounded rank.

The distinction from actual units can be checked precisely. At each $d\ge3$ the proof gives $d$ distinct prime knots with at most $128d^3$ crossings. Their first nonzero Taylor term in $V_K-1$ occurs at **exactly order $5d-1$**. The [leading coefficient proof](symbol.md) uses the trace of an iterated commutator of permutations. It is essential to this last claim.

## Which groups suffice on the exact fiber?

For each covering degree $\ell=2,3$ the following criterion holds separately. Write $A_{\ell,G}(K)=|\mathrm{Hom}(\pi_1Y_\ell(K),G)|$. Fix any nonabelian finite simple group $S$ in advance, including $A_5$. Let $G$ range only over finite perfect, centerless groups with one maximal proper normal subgroup and quotient $S$. Then
```math
 q<\infty
 \quad\Longleftrightarrow\quad
 \sup_G\mathrm{rank}\langle A_{\ell,G}(P):
        P\text{ a nontrivial prime Jones unit}\rangle<\infty.
```
One can replace rank by the number of distinct values, or strip prime powers as above. The group is allowed to change while the prescribed simple quotient stays fixed. A bound for $A_5$ itself would be only a necessary test. The kernel in these extensions may carry arbitrary finite-group information.

[The target-group proof](perfect.md) recovers general finite-group tests from perfect groups, then uses finite modules to preserve the independent valuations while forcing the quotient. [The review](perfect-review.md) gives the stronger version with regular wreath products. [The double-cover argument](double.md) and [its review](double-review.md) explain why double covers suffice, even though distinct knots may share a cover. They use finiteness of the knot types per fixed homology-sphere cover, [Flapan's finiteness theorem](https://doi.org/10.1016/0166-8641(86)90053-2) and [Xu's profinite results](https://arxiv.org/pdf/2410.16002).

For exact units the double cover is an integral homology sphere. Every homomorphism to a finite solvable group is trivial. Each map lifts uniquely through a central extension. Those restrictions use only the determinant, which the high-precision examples already match.

## A different failure on an entire nonconstant fiber

[Simultaneous examples](simultaneous.md). Prescribe finitely many roots of unity with arbitrary multiplicities, finitely many evaluations in finite rings and any finite list of target groups. There is a **single** nonconstant polynomial $P$ agreeing with one on those evaluations and through those root multiplicities. Infinitely many prime ribbon knots with $\Delta=1$ and bridge number at most five have $V_K=P$. In every cyclic branched degree their groups have only trivial maps to all the prescribed targets. Nevertheless the ranks on that one fiber are unbounded as the target varies. The polynomial may depend on the tests.

This differs from the first result. For this constructed five-bridge family each fixed target in each fixed degree has bounded counts. In the high-precision construction the group and degree are fixed and the Jones polynomials vary. Neither construction has the constant polynomial one.

## Where to continue

The group-theoretic reduction preserves the difficulty carried by the kernels. The topological and algebraic constructions show how independent counts survive increasingly strong approximations to one. They rule out an inference from the stated precision alone.

The next useful test is to examine whether the valuation support of $a(K)$ on exact units is finite, using a property of the integral identity that fails on the constructed examples. The first concrete case is to find a constraint on nontrivial $A_5$ representations that uses **all** cancellations, including the term at $5d-1$ in the constructed examples. Finite prime support for one group would still leave the required uniform rank bound across groups. A precision above $2c+1$ bits merely restates equality by the elementary bracket coefficient bound $\|V_K\|_1\le 4^c$.

## Evidence and reproduction

The input was [ab17fb76](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/tree/ab17fb76c90e6d98f90120aca6980a79e43abd7a) and [Trial 17](../jones-trial-17/RESULTS.md). Independent model reviews checked the arguments relative to the cited inputs. No formal verification or external peer review is claimed.

| Proof or calculation | Independent model review |
|---|---|
| [Restricted finite targets](perfect.md) | [Wreath products and rank](perfect-review.md) |
| [Double cover](double.md) | [Cover fibers and central extensions](double-review.md) |
| [Four-strand tests](fresh.md) | [Leading term and primality](fresh-review.md) |
| [Explicit band construction](adverse.md) | [Band cuts and parallel computations](adverse-review.md) |
| [Simultaneous tests in a common fiber](simultaneous.md) | [Compact group and quantitative checks](simultaneous-review.md) |
| [Full coefficient congruences](skein.md) | [Alexander, primeness and bracket checks](skein-review.md) |
| [Fixed target](strategy.md) and [subsequence proof](precision.md) | [Enumeration and rank](strategy-review.md) |
| [Two-site calculation and verification](pair-review.md) | [General site geometry](higher-review.md) |
| [Arbitrary site geometry](higher.md) | [Gluing and interpolation](higher-review.md) |
| [Braid colors](high-color.md) | [Shift and unequal-site rank checks](high-color-review.md) |
| [First nonzero term](symbol.md) | [Trace and sign conventions](symbol-review.md) |
| [Combined theorem](growth.md) | [Final integration](growth-review.md) |

Run `python3 -IB jones-trial-18/check.py` from the `Detection_6` directory. It includes [the plat computation](check_plat.py) and [the group and braid checks](check_high.py). The finite computations test the displayed formulas. The proofs of unbounded rank and the topological steps are in the notes.
