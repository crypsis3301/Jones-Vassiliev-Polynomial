# Every possible 5-primary fourth-cover group occurs in C0

Adversary, Trial 25 round 1. Starting point [baseline](../BASELINE.md) and [Trial 24, §4](../../jones-trial-24/direct.md#4-prime-knots-satisfying-arbitrary-finite-orders-and-the-exact-specializations). The [Jones question](../CONJECTURE.md) remains open. These witnesses disprove restrictions derived solely from C0. They do not refute any implication requiring the full identity $H$.

**Claim.** For each finite abelian 5-group $A$, there is a prime knot in C0 with $V\ne 1$ for which the 5-primary part of $H_1(\Sigma_4;\mathbb Z)$ is $A\oplus A$. In particular ranks modulo five are exactly $0,2,4,\ldots$ in C0, even if restricted to prime nonunits. The deck action and linking form together permit no finer exclusion from C0 among determinant-one knots.

Indeed for any determinant-one knot the fourth cover is a rational homology sphere by the Alexander resultant formula ($\Phi_4(1)=2$). On its 5-primary homology $G$, the deck generator $D$ has $D^2=-1$. The invariant part under $D^2$ equals the 5-primary homology of the quotient double cover, which vanishes. One can take cellular chains over $\mathbb Z_{(5)}$ on a subdivided equivariant triangulation, so quotient chains are coinvariants and averaging identifies them with invariants, an exact functor. Now $D$ splits over $\mathbb Z_5$ with eigenvalues $i,-i$ for a fixed lift $i^2=-1$ of $2\bmod 5$. The nonsingular symmetric linking form is deck invariant, hence vanishes on each eigenspace separately and identifies them as perfect duals. This classifies the triple up to isomorphism by the abelian group of one eigenspace, since the cross pairing becomes evaluation under that identification. This also proves even rank.

## One explicit knot for rank two

Use $[x,y]=xyx^{-1}y^{-1}$. Put $a=\sigma_1^2$, $b=\sigma_2^2$ and
$$
 \gamma=[[a,b^{-1}],[[b,a],b^{-1}]],\qquad
 \beta=\sigma_1\sigma_2\gamma,\qquad J=\widehat\beta.
$$
The insertion belongs to $[\Gamma_2 P_3,\Gamma_3 P_3]\subseteq\Gamma_5 P_3$ and has zero writhe. The permutation is a 3-cycle. For every $s\ge1$ take
$$
 K_s=C_{10}(J^{\#s})
$$
in the notation of Trial 24, the zero-framed $(10,1)$ cable. More generally we will use the same construction with distinct companions $J_j$ made with additional $\Gamma_5 P_3$ insertions.

By the pure insertion proof of Trial 24 §4 these cables agree with the unknot on all invariants of order at most four. Specifically the zero framing survives deletion of the pure insertions, and parallelizing preserves the lower central series. Each difference is in the fifth augmentation power, annihilated by these invariants. This applies to $a_2$ and the Jones Taylor coefficients through degree four (each crossing difference contributes a factor of $t-1$ in the Jones skein relation). The Alexander polynomial of the cable is $\prod_j\Delta_{J_j}(t^{10})$, giving determinant one. For $t^{10}=1$ and $t\ne-1$, the reduced colors 11 and 9 in Trial 24 (3) agree with those on the unknot by the cyclotomic factor, giving $V=1$. At $-1$ use determinant and $V(-1)\equiv1\pmod4$. Thus all C0 tests hold. These are prime by the cable argument of Trial 24 §4 once the companion is nontrivial.

Here is a small arithmetic certificate. For three braids write
$$
 R_1=\begin{pmatrix}-t&1\\0&1\end{pmatrix},\qquad
 R_2=\begin{pmatrix}1&0\\t&-t\end{pmatrix},\qquad
 V_{\widehat\alpha}=(-\sqrt t)^{e(\alpha)}
       (t+t^{-1}+\operatorname{tr}R(\alpha)).
$$
The matrices obey the braid relation and $R_j^2=(1-t)R_j+tI$, giving the Jones skein relation for the displayed expression. After writhe removal and cyclic permutation inside the trace or closure, all words reduce by this quadratic relation and braiding to $1,\sigma_1,\sigma_2,\sigma_1\sigma_2$. Indeed alternating words of length at least four develop a square by braiding and length three does so cyclically. The displayed values give respectively the three-component unlink, two copies of the two-component unlink value, and the unknot value. This proves the formula.

Direct products give the following rows, with the last two calculated in $\mathbb F_{23}$.

| $t$ | $R(\beta)$ in row order | $V_J(t)$ |
|---|---|---|
| $-1$ | $(-4992,-3199,8191,5249)$ | $-255$ |
| $2$ | $(1,4,10,21)$ | $3$ |
| $12$ | $(11,21,16,6)$ | $4$ |

Thus $\det J=255$ and its double cover has 5-primary group $\mathbb Z/5$. At a primitive eleventh root $z$, $|V_J(z)|^2\ne1$ since reduction $z\mapsto 2$ modulo 23 sends this product to $12\ne1$ ($2$ has order 11 and inverse 12). In Trial 24 (3), the 11-colored term vanishes at $z$ and the reduced color 9 equals color 2 by the cyclotomic expansion, symmetric in $z^n,z^{-n}$. The remaining scalar is one by testing the unknot. Thus $V_{K_s}(z)=V_J(z)^s\ne1$.

For **any** companion $L$ here, the fourth-cover resultant is $\det(L)^2$, as $t^{10}$ takes the four fourth roots twice each to $1,-1$. The surjection of Trial 24 §4 onto two double-cover groups of $L$ works integrally. Each of the two exterior pieces maps in homology onto its branched filling, killing both peripheral generators since the lifted longitude bounds and the meridian power is filled. Extend by zero across the other pieces and apply Mayer–Vietoris. Equality of finite orders makes this map an isomorphism. Connected sums split the double cover homology, so the explicit $K_s$ have rank exactly $2s$.

The zero group also occurs on a prime nonunit. Use $C_{100}(J)$, so all fourth roots now map to one. The same C0 argument works since $10\mid100$. In the eleventh-root test $100\equiv1\pmod{11}$, so the color 99 vanishes and the reduced color 101 agrees with color 2, again giving $V_J(z)$.

## Prescribing every elementary divisor

For each $k\ge1$ append to $\beta$ a word $\delta_k$ in
$\Gamma_5\langle\sigma_1^{22},\sigma_2^{22}\rangle$. At $z$ both generating matrices have distinct eigenvalues $1,-z$ before taking powers, so the extra word is invisible. At $-1$ the two powers give opposite elementary shears with parameters $22,-22$. Modulo $5^{k+1}$ they generate all of $\mathrm{SL}_2$ by elementary reduction over this local ring. Indeed a unimodular column has a unit entry, and row interchanges with sign and determinant-one diagonal scalings are elementary products, using $U(u)L(-1/u)U(u)=\left(\begin{smallmatrix}0&u\\-1/u&0\end{smallmatrix}\right)$ for upper and lower shears. The group is perfect since conjugation by $\mathrm{diag}(2,1/2)$ scales the parameters by $4,1/4$ respectively, both differing from one by units. Therefore the fifth lower central term still surjects. Choose $\delta_k$ to achieve
$$
 R(\beta\delta_k)(-1)\equiv
 \begin{pmatrix}1&1\\5^k&1+5^k\end{pmatrix}
 \pmod {5^{k+1}}.
$$
This is constructive by lifting elementary products and replacing each shear by an iterated commutator with the diagonal, dividing its parameter by the corresponding unit at each step.

The writhe remains two, so the new determinant has 5-adic valuation exactly $k$. The double-cover 5-group is cyclic. In fact the Fox action on the two differences of three colors in Trial 24 §4 is exactly $R_j(-1)$ in reversed coordinate order. Read generators acting on columns rightmost first. Its closed difference space has dimension one by the displayed matrix modulo five, and every fixed difference lifts to a closed coloring by the invariant alternating sum. Thus modulo constants these colorings have dimension one. The double-cover group therefore has just one cyclic 5-factor.

For $A\ne0$ take one such companion per cyclic summand of $A$ and cable their connected sum as above. The eleventh-root witness and all C0 checks persist, and the integral isomorphism gives $A\oplus A$. Uniqueness of elementary divisors identifies the deck eigenspace with $A$. Consequently any new restriction on these data must use more than the fixed tests. The construction does not impose an exact Jones identity on a nontrivial knot.
