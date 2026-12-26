# Lifting to color three and detecting with the full sequence

[Writhe-five proof audit](four.md) · [Exact script](check_five.py) · [Output](check_five.txt) · [Conditional surgery criterion](core.md) · [Checkpoint](STATE.json)

**One proposed first test has a positive resolution.** A primitive tenth root rules out the exceptional writhe-five polynomial on four strands. This is an application of [Philip Rideout's Note 0009, Theorem 3](https://github.com/prideout/math/blob/870ce4601ab85e9f308978d862ab9123301d1ae9/notes/0009/four-braid-reduction.md#a-primitive-tenth-root) to the [existing writhe bound](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/blob/86ed3865ded031693776f7a9decb3c9e98f73b95/Detection_1/JVP_four_braid.tex#L56). The general lift and detection by all colors remain open in this review.

## Logical dependencies

Throughout, $J_j$ denotes the reduced zero-framed color of dimension $j$, with $J_2=V$. All statements quantify over classical knots.

* **Lift.** The target is $V_K=1\Rightarrow J_3(K)=1$. In the [Habiro expansion](../jones-moment-31/two-bands.tex#L468) this says $H_1=0\Rightarrow H_2=0$. On braid index at most four the writhe-five exclusion now gives $\Delta_K=1$, hence $H_2(1)=0$. This controls the first possible term.
* **Climb.** [Note 15B, Theorem 5](../../Detection_9/jones-moment-15/satellite15.tex#L486) applies a universal lift repeatedly to cables. Starting from $J_3(K)=1$, the two cables with winding $p$ even and meridional coefficients $\pm1$ have $V=1$ whenever $J_{p-1}(K)=J_{p+1}(K)=1$. Lifting both solves for $J_{2p-1}$ and $J_{2p+1}$. Induction recovers the odd colors. For fixed $m$, divisibility of $1-J_m$ by $q^n+q^{-n}-q^m-q^{-m}$ for all sufficiently large odd $n$ forces $J_m=1$ by span. Thus under the universal lift, ordinary detection, third-color detection and detection by the full sequence are equivalent.
* **Detect.** The remaining claim is that $J_j(K)=1$ for every $j$ implies $K=U$. It is necessary for ordinary detection. Together with the universal lift it suffices. This route requires no separate argument on Whitehead doubles. The latter remain an equivalent test of third-color detection by [Paper XII](../jones-moment-31/two-bands.tex#L440).

## What the size bound means

On the full class of units, even the following pointwise condition suffices. For each $t$ in a dense subset of the unit circle, there is a finite $C_t$ such that $|J_3(K;t)|\le C_t$ for every ordinary unit $K$. Indeed, apply the bound to all connected powers of the **same** knot. Taking roots gives $|J_3(K;t)|\le1$ on that set, hence on the circle by continuity. Parseval gives a sum of squared integer coefficients at most one. Value one and zero first derivative at one force the constant one. The converse is immediate. The [ribbon paper](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/blob/86ed3865ded031693776f7a9decb3c9e98f73b95/Detection_1/JVP_ribbon.tex#L248) proves the stronger single-knot gap $\max_{|t|=1}|J_3(K;t)|>3$ on a failed lift. The connected-power argument uses unrestricted braid index.

[Round 33](../jones-moment-33/obstruction.md) prevents replacing exact unity by any fixed power of 30 and a fixed finite-type cutoff in its three modular conclusions. [Paper XI](../jones-moment-30/third-color.tex#L66) excludes fixed power bounds of its specified kind over all knots. Neither prohibits an estimate restricted to exact units. Faithfulness of a representation does not identify a closed knot from one trace. The [Bharathram–Birman–Brendle preprint, v2](https://arxiv.org/abs/2607.05283) claims faithfulness for four strands. No argument here depends on that claim, and this review does not certify its proof.

## Two proposed sources for the final step

[Dunfield and Garoufalidis, Corollary 1.4](https://arxiv.org/pdf/math/0405353#page=3) prove the implication from AJ to full-sequence detection. The AJ hypothesis deserves caution. [Li, Li and Sun](https://arxiv.org/abs/2611.24826) report counterexamples with an extra factor in the recurrence specialization for marked Whitehead doubles. The paper is a preprint. Its extra-factor phenomenon alone does not refute the weaker sufficient condition that for each nontrivial knot some classical factor of positive longitude degree other than $L-1$ survive in the specialized recurrence, after passing to the meridian function field. Indeed the unknot sequence has only $L-1$ there.

[Grigsby and Wehrli, p. 2](https://arxiv.org/pdf/0807.1432#page=2) cite an announcement. There is an actual proof attempt in [Andersen's 2012 preprint, Theorem 10 and Corollary 1](https://arxiv.org/pdf/1206.2785#page=6). The route would distinguish $+1$ surgery from $S^3$ by the absolute value of a quantum invariant at some level. Equality of all colors would give equality at every level by the surgery formula.

The difficulty is the last inference on [pp. 38–40](https://arxiv.org/pdf/1206.2785#page=38). The local asymptotic rule has hypotheses on the phase, and an irreducible intersection does not by itself supply a nonzero contribution after summing, much less a difference of absolute values. For an elementary check take phases $x^2+y^2+z^2$ and $x^2-y^2-z^2$ with smooth compact cutoffs equal to one near the origin. The leading stationary-phase factors are $e^{3\pi i/4}$ and $e^{-\pi i/4}$ times the same positive power-law factor, and higher coefficients vanish because the phases are quadratic and the cutoffs locally constant. They cancel to every order. This example tests the inference about oscillatory integrals only. No topological counterexample is implied.

[Trial 24](../../Detection_7/jones-trial-24/unity.md#what-happens-when-all-colors-equal-one) supplies distinct core traces, which suggest separating the contributions **before** summing. The [conditional note](core.md) gives a precise implementation using a recent unverified asymptotic expansion. The simplest sufficient event is a single irreducible with vanishing adjoint first cohomology, unique at its core trace and Chern–Simons action, on one $1/n$ surgery. We have no theorem forcing that event for all nontrivial knots.

## Record

This is a local review at Jones repository revision `86ed3865ded031693776f7a9decb3c9e98f73b95` plus prototype notes through 33. Run `python3 -IB check_five.py | cmp - check_five.txt` in this directory. The check uses only the standard library. It verifies the cyclotomic identities for writhe five. The conceptual steps are reviewed in [four.md](four.md). No formal verification or external peer review by this project is claimed.
