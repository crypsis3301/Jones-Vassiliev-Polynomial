# A strict comparison for the Seifert restriction

**Claim.** Impose [Trial 25's C2 tests](../jones-trial-25/RESULTS.md), any fixed finite list of root orders for exact ordinary Jones agreement with the unknot, and any fixed finite list of pairs $(d_0,r_0)$ for which $Y_{d_0}$ must be $r_0$-congruent to $S^3$. There exist infinitely many actual knots passing all those tests and violating [the Seifert theorem's conclusion](seifert.md) at one further pair $(p,r)$ with $p>2^N$. One can include $(4,5)$ and root order twenty, so the examples can have zero fourth-cover rank modulo five as well.

These knots are composite. Their individual factors need not pass the same tests. The claim concerns the named comparison applied to the **whole knot**. Factorwise Jones tests already detect the torus summands.

## 1. The target cover

Take $M$ divisible by $20$, the prescribed root orders, and all $d_0r_0$. Choose any prime $r\ge7$ not dividing $M$, and by Dirichlet's theorem a prime $p$ with
$$
 2p\equiv1\pmod r,\qquad p>2^{4r^2+1}.
$$
Put $B=r-2$, $D=12\cdot240^4$, and choose $A>1$ by
$$
 A\equiv0\pmod r,\qquad A\equiv1\pmod{216 D B M^2p^2}.
$$
The two moduli are coprime. The integers $A,B,p$ are pairwise coprime and odd. Start with $r^2$ copies of the mirror pair $T(B,A)\#\overline{T(B,A)}$. A mirror pair means a connected sum with the mirror throughout.

We use two facts about these covers.

* Changing a knot by $q$ full twists on a disk preserves $r_0$-congruence of degree-$d_0$ covers whenever $d_0r_0\mid q$. On the disk's boundary circle this is surgery with slope $\mu\pm q\lambda$. In the branched cover the meridian lifts with degree one and the longitude with degree $d_0/\gcd(d_0,w)$, where $w$ is the linking with the knot. The new meridian therefore differs from the old by a multiple of $r_0$ upstairs. The covering character extends and is still the required one since a branch meridian maps to one. This is [Trial 23's lifted-slope argument](../jones-trial-23/quantum.md). The torus knot comes from $T(B,1)$ by $(A-1)/B$ full twists, so its earlier cover tests all hold.
* The degree-$p$ cover of the torus knot is $\Sigma(B,A,p)$, Seifert over $S^2$ with multiplicities $B,A,p$ and integral first homology zero as in [§7](seifert.md#7-nonvacuity-and-scope). The homology presentation of [§1](seifert.md#1-what-the-cover-supplies) gives $\left|\prod_i\alpha_i\sum_i\beta_i/\alpha_i\right|=1$. Reducing modulo $r$ gives $\beta_A Bp\equiv\pm1$. Since $Bp\equiv-1$, the $A$-filling is congruent up to sign to the fiber slope. Replacing it with that slope splits off the two lens spaces of orders $B,p$.

For the splitting, more generally take the product of a disk with $l$ open disks removed and a circle. Fill the outer boundary along the fiber and the inner ones along $\alpha_i x_i+\beta_i f$. Disjoint arcs from outer boundary to itself separate the holes one at a time. Their products with the circle are annuli, capped by disjoint meridian disks of the outer filling. Cutting on the resulting spheres and capping yields the annulus-times-circle fillings with the same inner data and a fiber meridian on the other side. These are lens spaces of orders $|\alpha_i|$, and varying the primitive coefficients $\beta_i$ realizes either orientation of any such lens space. Equivalently, with just the outer filling made, one has the exterior of $l$ unlinked parallel copies of the zero-framed unknot, by taking $D^2\times S^1$ with its outer fiber killed.

The branched cover respects connected sum, as a sum sphere meeting the branch set twice lifts to a sum sphere. Thus the initial degree-$p$ cover is $r$-congruent to a sum of $4r^2$ lens spaces, half of each order $B,p$. Conversely realize this sum by the preceding construction and replace the outer fiber filling by $(\alpha,\beta)=(r,1)$, an $r$-move. The new description over the sphere has
$$
 k=1,\quad s=4r^2,\quad N=4r^2+1 .
$$
It violates the conclusion since both $B$ and $p$ are outside $0,\pm1$ modulo $r$. Every subsequent correction has degree-$p$ cover $r$-congruent to $S^3$.

## 2. A correction that leaves the cover test unchanged

Use six-strand plats with adjacent caps at both ends, top-to-bottom braid words, and
$$
 g=\sigma_4\sigma_3\sigma_2^2\sigma_3^{-1}\sigma_4^{-1}\sigma_3,\quad
 T=(\sigma_1\sigma_2)^3,\quad E=\sigma_2\sigma_4,\qquad
 L_n=\operatorname{plat}_6(gT^n g^{-1}E).
$$
These are knots since their permutation is that of $E$, whose plat is an unknot. Set $n_0=rMp$ and use $n$ divisible by $n_0$. The lifted-slope argument at the $T$ site shows that all required earlier cover tests hold and that $Y_p(L_n)$ is $r$-congruent to the sphere. These plats have bridge number at most three.

Write $V_n=V_{L_n}$. The signs at the top are $+--++-$ with $+$ downward. The first triple at $T$ has signs $+-+$, so each full twist has writhe $-2$. In the notation $t=x^{-4}$ the normalized triple twist $U=x^6 T$ satisfies
$(U-I)(U-t^{-3}I)=0$ in the bracket representation. Indeed it acts identically on the two turnbacks and as $x^{12}$ in their quotient, as in [Trial 25's triple twist](../jones-trial-25/03/adversary.md). This gives
$$
 V_n=1+(V_1-1)\frac{t^{-3n}-1}{t^{-3}-1},\qquad
 V_1=-3+4(t+t^{-1})-3(t^2+t^{-2})+2(t^3+t^{-3})-(t^4+t^{-4}).
$$
The second equality is a finite bracket evaluation reproduced by [seifert_check.py](seifert_check.py). In that check the cup has entries $1,-x^2$ on $01,10$ and the cap has entries $-x^{-2},1$, zero elsewhere. They obey the two straightening identities and their closed circle is $-x^2-x^{-2}$. Each positive crossing is $xI+x^{-1}e_i$, each negative one interchanges $x,x^{-1}$, and the normalization uses writhe $2-2n$. This tensor calculation follows the independent [Trial 25 check](../jones-trial-25/03/verify.py).

At each prescribed root $V_n=1$ by the displayed formula, using normalization and $V_1=1$ at the cube roots when the denominator vanishes. At the same roots $V_{T(B,A)}=1$ by the [torus Jones formula](../jones-trial-23/quantum.md), since $A\equiv1\bmod M$ and $B$ is odd. At $-1$ all torus exponents are even, and $n$ is even in the plat.

For any knot $J$ let $w_j(J)=j![h^j]\log V_J(e^h)$, additive under connected sum. For the plat,
$$
 w_2(L_n)=-12n,\qquad
 w_4(L_n)=-216n^3-108n^2-384n.                                      \tag{1}
$$
Indeed $V_1(e^h)-1=-6h^2-276h^4/24+O(h^6)$ and the quotient in the formula for $V_n$ has terms $n,-3n(n-1)h/2,3n(n-1)(2n-1)h^2/4$ through second order, also for negative $n$. Expanding the logarithm gives (1).

## 3. Cancelling the two even derivatives

Put $W_j=w_j(T(B,A))$. For $j=2,4$ the torus formula gives $D W_j\in(A-1)\mathbb Z[A]$ for fixed $B$. Indeed after removing the linear zero and neglecting the monomial, the logarithm is the difference of the logarithms of two series with constant one. Their coefficients at degree $i\le4$ are
$$
 \frac{(B+1)^{i+1}+(A+1)^{i+1}-(A+B)^{i+1}}{2(i+1)!},
 \qquad \frac{2^i}{(i+1)!}.
$$
All denominators divide $240$, and taking logarithms to order four costs at most the additional denominator $12$ after clearing the fourth powers. At $A=1$ the expression vanishes. Consequently the integers
$$
 K_0=\frac{r^2W_2}{12 n_0},\qquad H=\frac{W_4-32W_2}{108 M^2p^2}
$$
are even by the choice of $A$.

Choose a finite multiset of $u\in\{1,-1,-2\}$ such that
$$
 \sum u=K_0,\qquad \sum (u^2+2n_0u^3)=H .
$$
Take $|K_0|$ ones with the required sign. For the second sum the block $(1,1,-2)$ adds $6-12n_0<0$ and the block $(1,-1)$ adds $2$, both preserving the first sum. Lower the current even value sufficiently, then raise it to $H$. There are arbitrarily many solutions by adding one triple and $6n_0-3$ pairs repeatedly.

Adjoin one mirror pair of $L_{n_0u}$ for each entry. Mirror pairs kill odd logarithmic derivatives. For the even ones, after dividing out the common doubling, the new second derivative is $r^2W_2-12n_0K_0=0$, and the fourth is
$$
 r^2W_4-384n_0K_0-108n_0^2H=0 .
$$
The Taylor agreement through order four follows, including vanishing Conway $a_2$ by the second derivative identity. Together with the exact root tests, these give C0.

## 4. All presentations in the two geometric tests

For [F1](../jones-trial-25/01/VERDICT.md), wrapping at least two around a nontrivial companion produces a prime factor of bridge number at least four with an essential companion torus by [Trial 16's extraction lemma](../../Detection_6/jones-trial-16/satellite.md). In the extracted pattern exterior incompressibility follows from wrapping, and boundary parallelism would make that exterior a torus product and the pattern a core. Such a prime factor cannot be a torus knot by the [torus and satellite distinction](https://arxiv.org/pdf/2012.09599#page=1). All other prime factors have bridge number at most three by bridge additivity minus one applied to the individual plats. The trivial companion has zero peripheral quotient, so F1 holds in every diagram.

For [F2](../jones-trial-25/02/VERDICT.md) let the number of added cancelling blocks tend to infinity, with all other choices fixed. Only finitely many knot factors occur, so the number of distinct nonzero roots of the whole polynomial in the bracket variable stays bounded. Its span tends to infinity by multiplicativity and $w_2(L_{n_0})\ne0$. The [uniform estimate in Trial 26](../jones-trial-26/asymptotics.md) bounds span by a function of the distinct root count for every determinant-one knot failing F2 in any presentation. All sufficiently padded examples therefore lie in C2. The growing spans give infinitely many distinct knots. Each still has the forbidden Seifert description at the same $(p,r)$, as claimed.

Run `python3 -IB seifert_check.py` in this directory to reproduce the finite bracket evaluation, the sample even derivatives and five checks of the cancellation arithmetic. The small arithmetic samples do not use the large prime inequality. The argument for all parameters is above.


## 5. Arbitrary fixed Taylor depth

The same strict comparison holds if the Taylor agreement is required through **any fixed degree**. One can simultaneously impose $V-1\in I$ for any fixed finite-index ideal $I$ of $\mathbb Z[t^{\pm1}]$. Here the auxiliary prime, degree and knots may depend on the tests.

Choose $b\ge2$ with $2b$ at least the requested degree and put $l=2b-1$. The vector $P(n)=(w_{2j}(L_n))_{1\le j\le b}$ has integer values. The derivatives before taking the logarithm are integer moments of a Laurent polynomial, and the derivatives of the logarithm are integral polynomials in these moments by differentiating $V'=V(\log V)'$ at zero in the variable $h$. Its $j$th entry is a rational polynomial in $n$ of degree exactly $2j-1$ with leading coefficient $4j(-3)^{2j-1}$. Indeed
$$
 V_n(e^h)-1=(2h+O(h^2))(e^{-3nh}-1)
$$
with the first factor independent of $n$ by §2. In degree $2j$, powers of this expression of exponent $a$ have degree at most $2j-a$ in $n$.

There is a positive integer $C_b$ depending only on $b$ such that for every positive integer $n_0$ the sums of vectors $P(n_0u)$ with **nonnegative integer multiplicities**, $u\in\mathbb Z\setminus\{0\}$, contain
$$
 C_b n_0^l\mathbb Z^b .
$$

First allow signed multiplicities. Let $Q$ be the $b\times l$ rational matrix whose columns are the coefficients of $n^i$, $1\le i\le l$, in $P$. It has rank $b$ by the distinct degrees. Choose a rational right inverse $J$. The columns at $u=1,\ldots,l$ form the matrix $Q\,\operatorname{diag}(n_0^i)\,U$, where $U_{iu}=u^i$ is invertible by Vandermonde. A right inverse is $U^{-1}\operatorname{diag}(n_0^{-i})J$. Clearing the fixed denominators of $U^{-1}$ and $J$ and multiplying by $n_0^l$ gives the claimed lattice.

To remove signs, every nonzero real linear functional takes both signs on $P(n_0u)$, since the resulting polynomial has odd leading degree. The open sets where the value is negative cover the unit sphere of functionals, so a finite subset suffices. Include the first $l$ columns as well. The convex hull of this finite set contains zero in its interior by separation. Consequently each generator's negative is a nonnegative real combination of the set. A representation of minimal support uses linearly independent columns, by subtracting a suitable multiple of any dependence, so its coefficients are rational. If clearing denominators represents $-qv$ with $q\ge1$, adding $q-1$ copies of $v$ represents $-v$. This also yields a nonempty zero sum that can be added arbitrarily many times using only finitely many factors. Each generator has nonzero $w_2$ by (1).

Now take $M$ as before, also divisible by the product of the characteristic of the finite quotient and the order of the image of $t$ there, if a nonzero finite quotient is prescribed. The torus formula has coefficients $W_{2j}$ in $(A-1)D_b^{-1}\mathbb Z[A,B]$ for a fixed denominator $D_b$, by §3 using the series through order $2b$. Choose $r\ge7$ prime to $C_b D_b M$, put $B=r-2$, and choose prime $p$ with
$$
 2p\equiv1\pmod r,\qquad p>2^{4r^l+1}.
$$
Take $A>1$ congruent to zero modulo $r$ and to one modulo $C_b D_b B(Mp)^l$. Use $r^l$ torus mirror pairs. With $n_0=rMp$, their vector before the doubling belongs to $C_b n_0^l\mathbb Z^b$. Cancel it by the plat vectors as proved above, including their mirrors. This kills all logarithmic derivatives through order $2b$. The same cover proof has $N=4r^l+1$, and the same unbounded padding by a fixed zero sum gives F2.

The optional finite quotient also sees the value one. For the plats, the geometric sum in §2 vanishes there for $n$ a multiple of $n_0$, by grouping complete periods, including for negative $n$. In the torus formula the quotient after the monomial is
$$
 1+(1-t^{A-1})\frac{t^2-t^{B+1}}{1-t^2}.
$$
The last fraction is a polynomial since $B$ is odd, so no division in the finite ring is needed. The monomial and this expression are both one. The same facts hold after $t\mapsto t^{-1}$, regardless of whether $I$ is inversion invariant.
