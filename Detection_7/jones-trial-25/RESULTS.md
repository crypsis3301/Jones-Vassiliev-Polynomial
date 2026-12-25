# Trial 25 · What did three forward-only rounds exclude?

**Two geometric restrictions eliminate actual knots from the selected comparison class. Every even fourth-cover rank still occurs.** The [original questions](CONJECTURE.md) of Jones detection and finiteness of nontrivial prime Jones units remain open.

Let $\mathcal U$ be all oriented classical knots with $V_K(t)=1$ identically and let
$$
r(K)=\dim_{\mathbb F_5} H_1(\Sigma_4(K);\mathbb F_5).
$$
Here $\Sigma_4(K)$ is the fourfold cyclic branched cover. Write $r(C)$ for the set of values attained in a class $C$. The outcome is
$$
\mathcal U\subseteq C_2\subsetneq C_1\subsetneq C_0,
\qquad
r(C_2)=r(C_1)=r(C_0)=\{0,2,4,\ldots\}.
$$
We have no equality claim for $r(\mathcal U)$. Even one exact unit of positive rank would give unbounded rank among exact units by connected sum. Consequently, **a uniform finite rank bound on all exact units would imply rank zero**. That would still leave the possibility of a nontrivial unit of rank zero.

## What changed

Before discovery we fixed [C0](BASELINE.md) by determinant one, vanishing Conway coefficient $a_2$, equality $V_K=1$ at every tenth root of unity, and Taylor agreement at one through degree four. This is a sample of the archive. The witnesses test strictness against the specified comparison at each round. Each geometric restriction quantifies over all presentations of all knots. Neither argument guarantees a presentation with the required long repetition.

| Round | Consequence of the exact identity | Test against the comparison |
| --- | --- | --- |
| [1 · C1](01/VERDICT.md) | [F1](01/forward.md) bounds repeated companions in any annular pattern. At the stated winding and crossing bounds, above an explicit repetition threshold the two lifted companion exteriors have zero integral first homology modulo their boundary images. | An iterated cable in C0 has quotient dimension $10^{15}$ over $\mathbb F_5$ in each piece. An [older leading-coefficient test also excludes this witness](01/forward-review.md). The proof extends the scope to one large exponent for any pattern. |
| [2 · C2](02/VERDICT.md) | [F2](02/forward.md) says that replacing any sufficiently long power of a pure braid by any integer power preserves determinant one. The proof propagates the whole Jones polynomial. A sufficiently small degree bound together with determinant one also suffices. | The [five-strand block in a six-plat](02/adversary.md) at exponent $10^{63}$ passes C1. Replacement by a single copy has determinant **12,927,283,201**. |
| [3 · C2 unchanged](03/VERDICT.md) | No verified new exclusion. The [sharper braid threshold](03/threshold.md) drops the bound for that block from about $5.39\cdot10^{62}$ to $660{,}966{,}496{,}714{,}692$. | A [rank-two knot](03/adversary.md) with an 86-crossing diagram and all its positive connected powers pass both restrictions in **every diagram**, including with this sharper threshold. |

## Why the surviving knots matter

The [independent computation](03/verify.py) gives $V_L(t)-1=-120(t-1)^6+O((t-1)^7)$ for the rank-two example. Thus $V_{L^{\#a}}=V_L^a\ne1$ for every $a\ge1$. Fourth-cover ranks add under connected sum, so these knots give every positive even rank. The unknot gives zero. The [deck action and linking pairing](01/adversary.md) explain why the rank is even.

The point that needs proof here is the quantifier over **all** diagrams. The [connected-power proof](03/powers.md) rules out a violation of F1 by the bridge numbers of the prime factors. It proves F2 for any determinant-one knot with at most 1,440 distinct nonzero roots of $V_K(A^{-4})$. Raising the example's polynomial to a power changes multiplicities but leaves this count at most 192. See the [witness review](03/adversary-review.md) and the [proof review](03/powers-review.md). No primeness or crossing minimality is claimed for the example.

## Other routes tested

* In C0 **every** possible 5-primary fourth-cover group with its deck action and linking form already occurs on prime nonunits, by the [realization argument](01/adversary.md) and [review](01/adversary-review.md). This stronger realization was not established in C2.
* A [polynomial identity on all large-rank C0 knots](03/forward.md) cannot separate them from the unknot in the bounded-degree sense of the [review](03/forward-review.md).
* The [finite-precision construction](03/synthesis.md) gives rank two in C1 while matching any prescribed finite order of finite-type invariants, any finite Jones residue ring, and any finite set of exact root orders avoiding multiples of 20. The knot may depend on all those choices. The [review](03/synthesis-review.md) explains the scope. Matching a fixed finite test battery gives no single knot with the full Laurent identity.

## What to test next

Track the set of possible values of the chosen invariant alongside strict inclusion of comparison classes. For the present rank, a further geometric exclusion alone could leave every value intact. A concrete test would be to ask whether one can preserve positive rank while imposing **exact** equality at primitive twentieth roots as well as the finite-precision conditions in the third construction. Its proof breaks at that order. A failure of that construction would only diagnose the method. To count as a forward gain one would still need a global implication from the exact hypothesis and an excluded knot in C2.

## Verification and restart

The coordinator skill was run in forward-only mode for exactly three rounds. Each used fresh contexts for discovery, adversarial examples and synthesis. Separate fresh agents reviewed the arguments. These are independent model reviews and reproducible calculations, without formal proof certification. The [baseline](BASELINE.md) records the source revision. The [checkpoint](STATE.json) records the stopping point. No Jones repository or meta-theory changes were made.

Run the following in this directory with Python 3.8 or later and GNU coreutils. The [saved output](replay.txt) checks finite computations including both thresholds. The unbounded statements rely on the mathematical proofs.

~~~sh
sha256sum -c SHA256SUMS
python3 -IB replay.py
~~~
