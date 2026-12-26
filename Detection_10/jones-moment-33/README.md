# The modular test for lifting ordinary Jones unity to color three

[Theorem and proof](obstruction.md) · [Exact coefficients test](modular.py) · [Finite-field check](verify.py) · [Checkpoint](STATE.json)

**Decision.** Prioritize the universal implication $V=1\Rightarrow J_3=1$ for classical knots. Pause extensions of the genus-one formula. The proposed tests give a reason to focus on the exact hypothesis. The implication over the integers and detection by the full colored sequence both remain open here.

## What happens on the archived words

We used [the three four-braid controls of Note 28](../jones-moment-28/README.md#what-survived-testing) and the definitions at [86ed3865](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/blob/86ed3865ded031693776f7a9decb3c9e98f73b95/01-applications/JVP_check.py#L10). Write $u=q-1$. The content column is the positive gcd of the integer coefficients of $V-1$. The last two columns give the **first nonzero Taylor terms** modulo $p$.

| Knot | Content | $p$ | $J_3-1$ | $H_2$ |
|---|---:|---:|---:|---:|
| $\widehat{W_6Q}$ | 6 | 2 | $u^{20}$ | $u^{12}$ |
| $\widehat{W_6Q}$ | 6 | 3 | $2u^5$ | $2u$ |
| $\widehat{W_5P}$ | 5 | 5 | $u^9$ | $2u$ |
| $\widehat{W_{30}P}$ | 30 | 2 | $u^{33}$ | $u^{25}$ |
| $\widehat{W_{30}P}$ | 30 | 3 | $2u^{10}$ | $2u^6$ |
| $\widehat{W_{30}P}$ | 30 | 5 | $3u^{11}$ | $u^3$ |

Every listed knot has $V=1$ in the indicated Laurent polynomial ring and $J_3\ne1$ in that ring. For the Habiro expansion in [Note 15B, §4](../../Detection_9/jones-moment-15/satellite15.tex#L289), put $Z_i=q^i+q^{-i}$. Since $Z_2-Z_1$ stays nonzero in every field, the ordinary congruence implies $H_1=0$ modulo $p$. Hence

$$
 J_3-1=(Z_3-Z_1)(Z_3-Z_2)H_2
     =q^{-6}(q-1)(q^2-1)(q^4-1)(q^5-1)H_2 .
$$

The factor has order 8, 4 and 8 at $q=1$ in characteristics 2, 3 and 5 respectively. The computation divides in the Laurent ring before finding the first Taylor term.

The [stronger result](obstruction.md) keeps three fixed nontrivial evaluations of $J_3$ even on infinitely many prime determinant-one knots presented on four strands, with any prescribed finite-type agreement and $V\equiv1\bmod30^r$ for any prescribed $r$. Thus no fixed amount of such data forces even these three third-color evaluations to be trivial. The quantifiers matter. A fixed knot satisfying all powers of a single prime already has $V=1$ integrally. The witnesses here vary with the required depth. Arguments using all depths on the same knot, other primes or integral information remain possible.

## Assessment of the two steps

1. [Paper XII, p. 9](../jones-moment-31/two-bands.tex#L440) shows that third-color detection is equivalent to ordinary detection on untwisted Whitehead doubles of nontrivial companions. In the two-band formula the mixed terms prevent a deduction from the separated product formula alone. The exhibited boundary with both kernel colors one has $V\ne1$. This disproves sufficiency of the band conditions and leaves necessity on units open.
2. [Note 15B, Theorem 5](../../Detection_9/jones-moment-15/satellite15.tex#L486) requires the implication for **all** knots. It is reapplied to cables. If $J_{p-1}=J_{p+1}=1$ for even $p$, the two cables with winding $p$ and meridional coefficients $\pm1$ have $V=1$. Applying the implication to both recovers $J_{2p-1}=J_{2p+1}=1$ by the two-sign system. Starting at $p=2$ and increasing by two recovers every odd color. Then $Z_n-Z_m$ divides the fixed $1-J_m$ for arbitrarily large odd $n>m$, forcing $J_m=1$. Detection would still require excluding a nontrivial knot with the full sequence trivial.
3. The implication has a high proof burden. Subject to the representation and separation inputs of [Note 15A, Theorem 2](../../Detection_9/jones-moment-15/matrices15.tex#L99), it would imply faithfulness of the full generic fundamental tensor braid action in every width. In width four this includes generic Burau faithfulness. The [equal-Jones pairs](../jones-moment-31/b4.md) obstruct recovering $J_3$ from arbitrary $V$, leaving special behavior at the unknot value possible.
4. [Note 32](../jones-moment-32/README.md) gives the three-unknot example and the precise gap in the mixed-symbol argument. A single clasp switch supplies one edge. A second difference requires the opposite edge as well. [Paper X, Theorem 3](../jones-moment-29/modular-growth.tex#L105), applied with $K=U$ and with the untwisted Whitehead pattern, gives nontrivial doubles agreeing with the unknot through any prescribed fixed finite-type order. This limits fixed lists of invariants. It does not exclude arguments about the geometry of marked crossings or an order growing with the diagram.
5. The cited virtual example needs care. [Dye, §1](https://arxiv.org/pdf/math/0402308#page=1) reports that Kishino's knot escapes the one- and two-strand brackets and is detected by the three-strand bracket. The classical reduced $J_3$ uses two parallel strands. That example alone does not show a virtual failure of this precise implication, nor establish a logical necessity for a particular proof method.

## A direct verification for graph knots

For every nontrivial graph knot $L$, all reduced colors $J_n(L)$ for $n\ge1$ are pairwise distinct. In particular every $n\ge2$ detects the unknot on graph knots. This follows from prior inputs.

Let $a_2$ be the quadratic Conway coefficient. By [the satellite and torus formulas](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/blob/86ed3865ded031693776f7a9decb3c9e98f73b95/Detection_1/JVP_unity_extensions.tex#L84) it is additive on connected sums, and a cable of winding $p\ge2$ with coprime meridional coefficient $s$ satisfies

$$
 a_2(C_{s,p}L)=p^2a_2(L)+(p^2-1)(s^2-1)/24.
$$

The added term is positive except for $|s|=1$, which preserves positivity on nontrivial inputs and gives $U$ on $U$. Since graph knots arise by [cabling and connected sums of torus knots](https://arxiv.org/pdf/1501.01105#page=8), induction proves $a_2(L)>0$ off the unknot. The Habiro expansion gives $[h^2]J_n(L;e^h)=(n^2-1)H_1(1)$, and $[h^2]V_L(e^h)=-3a_2(L)$ gives $H_1(1)=-a_2(L)$. This proves the claim. The [odd-color calculation of Note 17](../../Detection_9/jones-moment-17/curvature17.tex#L420) also supplies a nonzero coefficient for $J_3$ at $-1$.

## A concrete characteristic-zero test

For exact ordinary units, [the fourth-order calculation](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/blob/86ed3865ded031693776f7a9decb3c9e98f73b95/Detection_1/JVP_ribbon.tex#L183) and the displayed factor above give

$$
 40 H_2(1)=[h^4](J_3(K;e^h)-1)=-40a_4(K).
$$

The existing determinant argument yields $4\mid a_4$. A first partial target is to force $a_4=0$ using the full Laurent identity on one fixed classical knot. This would address the first possible term, with higher terms still to control. The modular examples with high finite-type agreement already have $a_4=0$.

## Reproduction

Use Python 3.10 or newer in the Jones checkout. Each script also accepts the path to that checkout as its first argument. Run inside this directory.

~~~sh
set -o pipefail
python3 -IB modular.py | cmp - modular.txt
python3 -IB verify.py | cmp - verify.txt
python3 -IB powers.py | cmp - powers.txt
python3 -IB recheck.py | cmp - recheck.txt
~~~

* [modular.py](modular.py) adapts [b4.py](../jones-moment-31/b4.py) to Laurent coefficients. It uses the basis $00,v\,01+v^{-1}10,11$ at $q=v^{-4}$ and takes the left quantum trace over the first three strands, leaving the fourth open. The global framing factor is $q^{2a}$ for writhe $a$ in this convention. Shifting every local exponent by two makes all shifts nonnegative. Base-64 digits store residues modulo 30, with no interdigit carries. Each sum before reduction is at most 60. [Output](modular.txt) includes support sizes and ranges.
* [verify.py](verify.py) independently checks the ordinary Laurent congruences, then evaluates the third color by the projected trace and by the direct eight-strand parallel in all 1,430 planar matchings. Both routes agree at all six [finite-field witnesses](verify.txt).
* [powers.py](powers.py) and [recheck.py](recheck.py) evaluate the commutator used in the proof by different matrix constructions. They also check the pure word, exponent arithmetic, trace coefficients and generator orders. See [powers.txt](powers.txt) and [recheck.txt](recheck.txt).

These are exact computations with independent model reviews. No formal verification, external refereeing or novelty claim is asserted.
