# Trial 22. What does exact Jones equality force on a single knot?

**Jones detection and finiteness of prime exceptions remain open.** In this round the most useful consequence concerns the topology of cyclic branched covers. It applies to every classical knot $K$ with $V_K(t)=1$ and requires no second successful tangle replacement. The notes below give proofs and independent model reviews. They make no claim of priority over the literature.

Let $Y_d(K)$ be the degree $d$ cyclic branched cover of the three-sphere along $K$. An $r$-move is a Dehn surgery on any knot in the closed manifold, replacing its meridian $\mu$ by a primitive slope $n\mu+sr\lambda$ with $n\equiv\pm1\bmod r$. Here $\lambda$ completes a basis. We call manifolds $r$-congruent when a sequence of such moves connects them. No move has to preserve the covering action.

## A topological exclusion for all units

**Example at degree two.** For every $K$ with $V_K=1$, the double cover $Y_2(K)$ cannot be changed by any sequence of 5-moves into
$$
                 L(3,-5)\mathbin{\#} L(8,15)
$$
in either orientation. Here $L(u,v)$ denotes $u/v$ surgery on the unknot. This excluded class contains the double cover of an actual knot of determinant one. The [construction](balanced.md) joins the two surgery components by a third unknot with coefficient $1/5$. Its first homology presentation has determinant $-1$. The half-turn on the presentation realizes the resulting integral homology sphere as a knot cover. Thus trivial first homology of the original cover does not suffice to explain this exclusion.

**General statement.** Let $d=p^a$ with $p$ any prime and $a\ge1$. Let $r\ge5$ be any prime divisor of $2d-1$ or $2d+1$. If $Y_d(K)$ is $r$-congruent, in either orientation, to
$$
        S^3_{n/(kr)}(C)\mathbin{\#} L(n',lr),
        \qquad n\equiv\pm d,\quad n'\equiv\pm2\pmod r,
$$
for reduced slopes with $kl\ne0$, then
$$
              c(C)\ge \operatorname{span} V_C\ge (r-3)/2 .
$$
In particular $C$ cannot be the unknot. For every such $d,r$ the excluded pair of lens spaces can be chosen so that its $r$-congruence class contains an integral homology sphere. Only in the example above do we need to realize that sphere as a knot cover. [Proof](balanced.md) and [review](balanced-review.md).

## How the ordinary polynomial enters

The starting point is the trace formula of [Gilmer, §8](https://arxiv.org/pdf/q-alg/9501004#page=27). Write $B_d(K)$ for the normalized odd-level quantum invariant in the structure fixed in [the cover proof](a.md). For every odd $r\ge5$ dividing $2d\pm1$, at the corresponding primitive $r$th root $t$ one has
$$
                 B_d(K)\equiv V_K(t^d)\pmod p .
$$
The full polynomial identity forces this congruence with value one **at all the indicated levels and degrees**. A meridian insertion changes the weights in the degree-one trace from $[j]$ to $[2j]/[2]$. Raising to $p^a$ in characteristic $p$ restores $[j]$ precisely in the residue classes used here. This avoids assuming that the ordinary Jones polynomial determines all colors. [Review of the transfer and normalizations](a-review.md).

The [torus calculation](surgery.md) shows that squared absolute values are preserved by the surgery moves at every odd level, including composite levels. Applying it at all divisors of $r$ converts the condition to divisibility by $1+t+\cdots+t^{r-1}$ modulo $p$. In particular, fix any nonunit $J$ of Jones span $s$ and take $p$ not dividing either extreme coefficient of $V_J$. For $d=p^a>s$ the covers $Y_d(K)$ and $Y_d(J)$ cannot be $(2d+1)$-congruent, even allowing orientation reversal. Otherwise $V_J(t)V_J(t^{-1})-1$ would be divisible modulo $p$ by that geometric sum with $r=2d+1$. At a divisor three the cube-root evaluation supplies the same vanishing. The polynomial has span $2s$ modulo $p$, below $2d$. The threshold is independent of the choice of unit $K$. [Review of this comparison](colors-review.md#ordinary-two-color-comparison).

For a **single** surgery $S^3_{n/(sr)}(C)$ with $n\equiv\pm d\bmod r$ the [span bound](surgery.md) is at least $d$ for $r=2d+1$. It improves to $d+1$ for odd $d$ and to $2d-1$ if $2d+1$ is prime. See the [independent verification](surgery-review.md). There is a significant limitation. The order of first homology is preserved up to sign modulo $r$, and the displayed single-surgery target has order $\pm d$ modulo $r$. It cannot apply to any integral homology sphere at these levels. This would miss every Alexander-trivial candidate. That observation motivated the two-summand theorem above. [Homology check](windows-review.md).

## What would contradict prime finiteness?

At an odd prime $p\ge5$, let $m(p)$ be the odd one of $(3p-1)/2,(3p+1)/2$. Assume a finite nonempty set of prime units. There is a constant $M\ge1$ such that for all sufficiently large $p$, a nontrivial unit $K$ with $Y_p(K)$ $m(p)$-congruent to the sphere has at least
$$
                        \frac{m(p)-1}{2M}
$$
prime factors with repetitions. Consequently examples along unbounded primes with $o(p)$ factors would imply infinitely many prime units. A single fixed nontrivial knot with recurrent congruences would already have third reduced color one. Its connected powers would produce infinitely many prime unit cables. [Proof](colors.md) and [review](colors-review.md).

**The missing implication is topological.** The ordinary-color congruences do not supply a sequence of surgeries at the third-color levels. Nor do we know that every nontrivial candidate must have even one cover in an excluded surgery class. The present results give no bound on the number of prime exceptions.

## Which steps survived the change of method?

| Proposed step | Outcome | Evidence |
|---|---|---|
| Move the reference prime inside a crossing window | Every reference already admits all units of cost at most the extra budget as summands. At the trefoil, any strict excess over that maximum would disprove crossing additivity. With additive Khovanov cost, the attainable unit multisets agree exactly. | [Window proof](windows.md), [review](windows-review.md) |
| Extract higher colors by acting on the ordinary polynomial | Two determinant-one knots with the same nonconstant polynomial have multiplicatively independent higher-color ratios for all dimensions at least three. Their covers agree on the stated ordinary-color quantum residues and differ on third-color tests for large primes. The formal quotient is not an actual knot. | [Two braids](b.md), [review](b-review.md), [cover comparison](colors.md) |
| Obtain two independent equations from an unknot and a composite unit closure | A single rational tangle site cannot have an unknot and a composite determinant-one knot as closures. For several independent sites, all-composite determinant-one choices force a common local knot or a sphere splitting the sites. The sphere step uses the determinant alone. | [Tangle proof](c.md), [review](c-review.md) |

For every knot $L$, twice its number of nontrivial unit prime summands, with repetition, is bounded by $c(L)-\operatorname{span} V_L$. The coefficient becomes five under the extra marked comparison in [the window argument](windows.md). This bound grows with the allowed crossing slack.

## Research record

The [protocol](PROTOCOL.md) kept the three opening arguments separate from the archive until recorded. The [checkpoint](STATE.json) identifies the frozen revision and local supplement. This was one exploratory round. It gives no controlled comparison of the effectiveness of the architectures.

Run `python3 -IB replay.py` in this directory. The [recorded output](replay.txt) includes two independent calculations of the braid polynomials, the Whitehead-double arithmetic, finite tests of the torus action, and the surgery example. The finite checks supplement the general arguments. The reviews were performed by separate model contexts. No external peer review or proof-assistant verification has been conducted.
