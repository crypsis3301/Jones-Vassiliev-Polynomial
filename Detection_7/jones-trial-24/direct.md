# The exact double-cover identity and the higher powers of two

**Status.** This is a limitation on combining quantum invariants with the entire ordinary Jones polynomial. Detection and finiteness of nontrivial oriented prime exceptions remain open. The starting point is [the archive at 1cef0bf](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/tree/1cef0bf04425265b9c0c4023190469d831350e9f), supplemented by [Trial 23](../jones-trial-23/RESULTS.md) (manifest prefix bad36e8d). The argument below adds every higher power of two simultaneously to the odd-degree calculation. It uses the ordinary specialization of the cabling formula from [JVP Detection 02, §5](../../Detection/02-connected-sums/JVP_sums.tex) and the prime-level quantum order bound. It assumes no detection property for any color.

Write $Y_d(K)$ for the degree-$d$ cyclic branched cover, and $X_d(K)$ for its squared absolute Fibonacci invariant divided by the corresponding value for the sphere. The [double-cover formula](../../Detection_6/jones-trial-19/quantum.md) gives
$$
 X_2(K)=|V_K(e^{\pi i/5})|^2.
$$
In particular the degree two value is a quadratic expression in Jones coefficients. The result below starts at degree four on this tower.

## Theorem

Let $D$ be any finite set of integers each of which is either a power of two at least four or an odd integer greater than one coprime to five. Let $N$ be the least common multiple of the odd members, with empty lcm one. Fix $M=10u$ where $u$ is any odd positive integer coprime to $N$. Work just on knots satisfying
$$
                      V_K(t)=1\quad\text{whenever }t^M=1.             \tag{1}
$$
Thus their determinants and $X_2$ are one. For each fixed $h\ge1$ and finite $E\subset\mathbb N^D$ suppose
$$
 \sum_{e\in E} L_e\left(\prod_{j=1}^h V_K(t_j)\right)
               \prod_{d\in D} X_d(K)^{e_d}=0                         \tag{2}
$$
for every such knot. The $L_e$ are arbitrary complex linear functionals on Laurent polynomials in $h$ independent variables. **Each summand vanishes separately for every such knot. In particular every $L_e(1)=0$.**

This permits bounded-degree expressions in all ordinary Jones coefficients or their complete JVP lists, with arbitrary coefficient arrays. The JVP basis change is linear on Laurent polynomials, with every knot giving a finite list. Lower degrees are included by setting unused variables to one. Taking $u=1$ already fixes the degree-two evaluation and the fifth-root value controlling the dyadic Frobenius congruences. With no odd degrees, one may additionally fix all odd roots of any prescribed finite set of orders, and their negatives, by choosing $u$.

## 1. Two tests for the value at five

Fix a valuation $v$ of $\overline{\mathbb Q}$ above five. If $Y_d$ is an integral homology sphere, $v(X_d)=0$. Indeed its normalized Habiro invariant has constant Taylor coefficient one and the fifth root reduces to one, as in [Trial 23, §3](../jones-trial-23/spectrum.md#3-extrapolation-to-degree-zero). If instead $Y_d$ is a rational homology sphere with positive first Betti number modulo five, then $v(X_d)>0$ allowing infinity. Use [Cochran–Melvin, Theorem 4.3 and Remark 4.1](https://arxiv.org/pdf/math/9809129#page=24) at $p=5$. Their quantum order is at least one. For rational homology spheres their surgery normalization has no nullity factor, agrees with the sphere-normalized odd-color sum up to the root convention, and valuation above five is unchanged by conjugation in the fifth cyclotomic field. Squaring the absolute value preserves positivity of the valuation.

For every knot satisfying (1), all $X_{2^i}$ are **nonzero**. Indeed in [Trial 22's transfer formulas (1) and (2)](../jones-trial-22/a.md) at level five, write $a,b$ for the two transfer traces. The two equations are
$$
 a+[3]_w b=1,\qquad a+[3]_{w^2} b=1,
$$
since $w$ has order five and the ordinary polynomial evaluates to one. The two weights are distinct, so $a=1,b=0$ exactly. The matrices are integral away from five. Frobenius gives the corresponding traces of the $2^i$ powers as $1,0$ modulo two. Hence the unmarked value in the transfer structure is one modulo two. In particular it cannot vanish. The magnitude is independent of the choice of structure.

## 2. Separating the powers of two by knot probes

Fix $b\ge2$ with $2^b\in D$, put $w=M2^{b-2}$, and let $m>1$ run through odd multiples of five congruent to one modulo $N$. Use
$$
             C=C_w(T(2,m)),\qquad H=C\#\overline C,
$$
where $C_w$ is the winding-$w$ cable with one meridional turn in zero framing. Its Alexander polynomial is $\Delta_{T(2,m)}(t^w)$ by the satellite formula. The companion polynomial up to a Laurent unit is $(1+t^m)/(1+t)$. In particular $C$ has determinant one. For $i<b$, the $2^i$-th roots all become one after taking $w$-th powers, so $Y_{2^i}(C)$ is an integral homology sphere by the cyclic resultant formula. For $i\ge b$ the image includes $-1$, at which the companion polynomial has absolute value $m$. All other images are roots of two-power order different from $-1$ and give nonzero values. The product of the remaining evaluations is a nonzero algebraic integer, so the homology order is finite and divisible by five. For odd $d\in D$ both $w$ and $m$ are invertible modulo $d$. The numerator and denominator products therefore cancel, giving an integral homology sphere.

To check (1), write $[n]=(t^{n/2}-t^{-n/2})/(t^{1/2}-t^{-1/2})$ and $U_n=[n]J_n$ for the unreduced color. By [Kalfagianni–Tran, formula (3)](https://arxiv.org/pdf/1501.01574#page=19),
$$
 [2]V_C(t)=t^{(w-1)/2}U_{w+1}(T(2,m))
              -t^{(w+1)/2}U_{w-1}(T(2,m)).                     \tag{3}
$$
For $t^M=1$ the two reduced colors equal one by the first factor of the [cyclotomic expansion](../jones-trial-23/spectrum.md), since $t^{w\pm1}=t^{\pm1}$. Thus (3) gives the same value as on the unknot wherever $[2]\ne0$. At $-1$ the determinant gives absolute value one, and the sign is positive since $V_C(-1)\equiv V_C(1)-2V'_C(1)=1\bmod4$. This proves (1) also for $H$. By §1 and multiplicativity,
$$
 v(X_d(H))=0\quad(d\text{ odd or }d=2^i,\ i<b),\qquad
 0<v(X_{2^i}(H))<\infty\quad(i\ge b).                           \tag{4}
$$

Two features of the *whole* Laurent polynomial will be needed. For $n=w\pm1$ odd, the same cabling formula gives
$$
 U_n(T(2,m))=\sum_{k=-(n-1)/2}^{(n-1)/2}
      t^{m((n^2-1)/2-k(2k+1))}[4k+1].                            \tag{5}
$$
For fixed $w$ and all sufficiently large $m$ the extreme coefficients of $V_C$ are units $\pm1$. In (5) the largest slope in $m$ is $(n^2-1)/2$, uniquely at $k=0$, and the smallest is $(n-1)/2$, uniquely at $k=(n-1)/2$. In (3) the highest therefore comes from $w+1$ and the lowest from $w-1$, each with extreme coefficient $\pm1$. Dividing by $[2]$ preserves both extreme coefficients. The span $s_C$ is positive.

Given any finite collection of nonzero algebraic arguments of valuation zero we may choose arbitrarily large such $m$ with all their Jones evaluations $V_C$ and the evaluations at their inverses of valuation zero. Require $m\equiv1$ also modulo the orders of the residues of all these arguments. These orders are prime to five. The exponents multiplying $m$ in (5) are integers. Thus away from residues $\pm1$, (3) reduces to its value at $m=1$, where $C$ is the unknot. At $\pm1$ use the actual Laurent values in (1). Consequently for any fixed finite tuple $x$ of nonzero algebraic arguments the chosen probe satisfies
$$
 v\left(\prod_j V_H(x_j)\right)=-s_C\sum_j |v(x_j)| .            \tag{6}
$$
For nonzero valuations this follows directly by the unique extreme terms of $V_C(x_j)V_C(x_j^{-1})$.

## 3. Combining the tests with odd degrees and arbitrary coefficient arrays

Use all the probes above and also $H=T(A,m)\#\overline{T(A,m)}$ where $A=5a$, $a$ is odd and coprime to $NM$, and $m>1$ satisfies $m\equiv1\bmod AM$. Either take $m\equiv1\bmod N$ or $m\equiv n\bmod N$ for an odd $n\in D$. All satisfy (1) by the torus Jones formula in [Trial 23, §1](../jones-trial-23/quantum.md). At $-1$ use determinant one. Their dyadic covers are integral homology spheres by the torus Alexander formula, since both parameters are odd and permute the roots of each two-power order. For odd $d\in D$ the [Fibonacci calculation and review](../jones-trial-23/quantum-review.md) give
$$
                v(X_d(H))=2(\gcd(m,d)-1)v(1+\phi^2),
                \qquad \phi=(1+\sqrt5)/2.
$$
All these values are finite and $v(1+\phi^2)>0$. For any finite tuples of arguments we can obtain (6) also with these probes, replacing $s_C$ by $A+m-2$. Choose $A\equiv1$ modulo all residue orders at valuation-zero arguments, possible since those orders are prime to five and the extra coprimalities are compatible. Then the Jones numerator reduces to $1-t^2$ away from $\pm1$. The extreme coefficients have absolute value one.

For a probe $H$ let $F_H(x)=\prod_j V_H(x_j)$, $W_H(e)=\prod_{d\in D}X_d(H)^{e_d}$. Suppose for two exponent vectors $e,f$ and two algebraic tuples $x,z$ of length $h$ in the multiplicative group,
$$
                 W_H(e) F_H(x)=W_H(f)F_H(z)
                 \quad\text{for all probes } H.                     \tag{7}
$$
Use the odd torus probes with $m\equiv1\bmod N$ satisfying (6) simultaneously on both tuples. All quantum weights have valuation zero there, hence $\sum_j |v(x_j)|=\sum_j |v(z_j)|$. Now taking $m\equiv n\bmod N$ successively shows that the odd entries of $e-f$ vanish, by invertibility of $[\gcd(n,d)-1]$ on the odd degrees. Indeed this is a Gram matrix with positive weights $\varphi(k)$ at divisors $k>1$, and the incidence submatrix for $k$ in the list itself is triangular with diagonal one. If any dyadic entries differ, choose the largest such index $b$. Apply (4) and (6) at that $b$ to (7). The strictly positive valuation at $2^b$ forces equality at that index too, a contradiction.

For clarity, the passage from (7) to arbitrary $L_e$ needs closed images. Use the [finite-module argument of Trial 23, §§3–4](../jones-trial-23/quantum.md). The family includes $h+1$ probes with $A=5$ and distinct $m\equiv1\bmod 5MN$. Their symmetric Laurent polynomials $V_H(t)=Q_H(t+t^{-1})$ have pairwise disjoint root sets as proved there. In elementary symmetric coordinates for $x_j+x_j^{-1}$, the leading forms of $F_H$ have only the origin as common zero. Indeed a common zero would give a polynomial of degree at most $h-1$ vanishing at a root of each of the $h+1$ different $Q_H$. Thus the coordinate ring is finite over the algebra generated by these $F_H$, by reducing high-degree monomials against those leading forms. Adding coordinates preserves finiteness, as does scaling each by a nonzero $W_H(e)$.

The Nullstellensatz gives a finite set of probes for which (7) is impossible for all distinct $e,f\in E$. Include the initial $h+1$ probes. The scaled images are closed by finiteness, hence pairwise disjoint closed sets. There is a polynomial taking value identically one on any one image and zero on the others. For a base knot satisfying (1), take the linear combination of (2) encoded by this polynomial, interpreting each monomial as adjoining the corresponding probes by connected sum. All new knots satisfy (1). Multiplicativity acts on the tensor *inside* $L_e$, so precisely the selected summand survives unchanged. Evaluation on the unknot gives the last assertion of the theorem.

## 4. Prime knots satisfying arbitrary finite orders and the exact specializations

There is also a limitation involving **individual prime knots**, independent of polynomial identities valid on all knots. Fix any $n\ge2$, any $M=10u$ with $u$ odd and positive, and an integer $b\ge2$. There are prime knots $K_s$ for every $s\ge1$, satisfying (1) and agreeing with the unknot on all finite-type invariants of order at most $n$, such that
$$
 \begin{aligned}
 &V_{K_s}\ne1,\qquad X_2(K_s)=1,\\
 &\max_{\sigma}|\sigma(B_{5,2^i}(K_s))|
             \ \ge\ 5^{2^{b-1}s/6}\qquad(i\ge b).
 \end{aligned}                                                   \tag{8}
$$
Here $B$ denotes the sphere-normalized invariant before squaring as in [Trial 23](../jones-trial-23/spectrum.md), and $\sigma$ runs over embeddings. In particular at $b=2$ the bound grows without limit uniformly over **all** higher powers of two. The dyadic trace congruences of §1 still hold. The knots can be taken distinct. This uses the pure-braid idea from [JVP Applications, §2](../../01-applications/JVP_applications.tex) with the following elementary construction.

On the triple of strand colors $(a,b',c)$ over $\mathbb F_5$ a positive crossing acts by $(x,y)\mapsto(2x-y,x)$. On differences $(a-b',b'-c)$ the two three-braid generators act by the two elementary shears, lower with parameter $1$ and upper with parameter $-1$. Their squares generate $\mathrm{SL}_2(\mathbb F_5)$ by row reduction. This group is perfect, since conjugating each shear by $\mathrm{diag}(2,3)$ multiplies its parameter by $4$, so commutators already give every shear. Thus the $(n+1)$-st lower central subgroup of the pure three-braid group still maps onto this group. Insert a braid from that subgroup into the closure of $\sigma_1\sigma_2$ so that the total action on differences is identity. The closure $J$ is a knot. All triples of colors close, since $a-b'+c$ is invariant and distinguishes constant translates. Therefore
$$
                    \dim H_1(Y_2(J);\mathbb F_5)=2.
$$
Indeed Fox colorings modulo constants are the homomorphisms from the double branched cover group to the additive field. To see this, quotient the knot group by a meridian square and split the resulting extension by its order-two meridian. The kernel is the cover group by the branched filling. Conjugation by that meridian negates every abelianized kernel generator, since the kernel is generated by products of a Wirtinger meridian with the fixed meridian, both involutions. Thus every additive homomorphism extends uniquely to the dihedral group after fixing the chosen meridian as reflection about zero. The other meridian images are reflections, with precisely the crossing rule above.

Take $K_s=C_w(J^{\#s})$ where $w=M2^{b-2}l$ for a positive odd $l$ to be chosen. This is prime by the [satellite argument](../../Detection_6/jones-trial-16/satellite.md#1-a-bounded-number-of-companions-for-a-fixed-pattern), since $J$ is nontrivial, the pattern has wrapping at least two and its closure on the unknot is unknotted. Bridge number grows strictly with $s$ by the cable bridge formula, or distinctness follows directly from the Jones evaluation below. As in (3), (1) holds for this cable of any companion of this winding, using determinant one at $-1$.

All finite-type values through order $n$ agree with those of the unknot. Indeed parallelizing the pure insertion with $w$ strands per strand in the diagram framing defines a homomorphism on the pure braid group, so the parallel insertion remains in the $(n+1)$-st lower central term. Its original writhe is zero, being a product of commutators, so the zero-framing correction of the cable is unchanged. Removing the $s$ insertions one at a time therefore preserves all the required invariants, by the augmentation-ideal proof of [JVP Applications, pure braid insertions](../../01-applications/JVP_applications.tex). In detail an element of that lower central term differs from one by an element of the $(n+1)$-st power of the augmentation ideal. A pure braid difference telescopes into ordinary crossing differences by the normal generation by squares. Products of $n+1$ such differences in disjoint braid segments vanish upon testing by the indicated invariants. Removing all insertions gives a cable of the unknot.

The determinant of $J$ is divisible by five, so $V_J(t)V_J(t^{-1})-1$ is nonzero. Choose a sufficiently large odd prime $r$ coprime to $M$ and a primitive $r$-th root $z$ with $0<|V_J(z)|\ne1$. Choose $l$ odd so that $w\equiv1\bmod r$. At this root in (3) the lower color has zero quantum dimension. The other coefficient of the reduced color is one, by evaluating on the unknot. The cyclotomic expansion identifies $J_{w+1}(J^{\#s};z)$ with $J_2(J^{\#s};z)$ since $w+1\equiv2\bmod r$. Thus $V_{K_s}(z)=V_J(z)^s$, proving distinctness and nonunity.

It remains to check the uniform lower bound. For degree $d=2^i$, $i\ge b$, the preimage of the companion exterior consists of $g=\gcd(w,d)=2^{b-1}$ copies of its cyclic exterior cover of degree $e=d/g$. This follows from the meridian character taking the companion meridian to $w$. Each boundary torus is connected on its copy, with lifted meridian power and lifted preferred longitude as generators. The former dies upon filling to the $e$-fold branched cover and the latter bounds a lifted Seifert surface. Hence the direct sum of the homology maps of these pieces to their filled covers, extended by zero on the complementary piece, factors by Mayer–Vietoris through a surjection
$$
 H_1(Y_d(K_s);\mathbb F_5)\longrightarrow
                  H_1(Y_e(J^{\#s});\mathbb F_5)^{\oplus g}.
$$
The filling maps on first homology are surjective because filling kills the meridian slope. Since $e$ is even, $Y_e(J^{\#s})\to Y_2(J^{\#s})$ has degree $e/2$ prime to five. Pullback on first cohomology is injective by Poincaré duality and the degree formula, also for this branched map. The target double cover is the connected sum of $s$ copies of $Y_2(J)$. Thus the mod-five first Betti number upstairs is at least $2gs$.

The dyadic covers are rational homology spheres since no irreducible cyclotomic polynomial of two-power order greater than one can divide an Alexander polynomial taking value one at one. Their invariants are nonzero by §1. Cochran–Melvin's theorem gives order at least $2gs/3$ in the prime generated by $1-\zeta_5$ for the normalized invariant in $\mathbb Q(\zeta_5)$, which differs from the trace normalization up to Galois conjugacy and phase. Its nonzero integral norm is therefore at least $5^{2gs/3}$ in absolute value. Taking the fourth root yields (8).

## What remains

Thus even fixing the exact Jones values that supply $X_2=1$ and the dyadic congruences does not give a polynomial identity of type (2) that constrains the higher values upon substituting the full unit polynomial. The probes added here are genuine nonunits of positive Jones span. In §4 the order $n$ is fixed before constructing the knots. No single nonunit passes all orders. They cannot be used inside a proof whose hypothesis already requires $V_K=1$ identically. No conclusion follows about bounds special to that exact fiber, inequalities, identities restricted to prime knots, or relations of unbounded degree. In particular the test does not settle the size or recurrence bounds of Trial 23.
