# One nonunit Jones fiber passing arbitrary finite cyclotomic jets

This strengthens the [band construction](adverse.md) and the [four-braid test](fresh.md) using a compact group argument. The finiteness target from [ab17fb76](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/tree/ab17fb76c90e6d98f90120aca6980a79e43abd7a) concerns the exact constant polynomial one.

**Theorem.** Prescribe a finite product $F$ of cyclotomic polynomials with arbitrary multiplicities, finitely many ring maps $\mathbb Z[t^{\pm1}]\to R_j$ into finite commutative rings, and an integer $E\ge1$. There is **one** nonconstant Jones polynomial $P$ such that

* $F$ divides $P-1$, and every listed map sends $P$ to one.
* Infinitely many distinct prime ribbon knots of bridge number at most five have $V_K=P$ and $\Delta_K=1$. Their number through crossing cost $N$ is $\gg N$ at fixed tests.
* In every cyclic branched cover of every one of these knots all homomorphisms into finite groups whose nonabelian composition factors have exponent dividing $E$ are trivial.

The choice of $P$ can depend on the tests. The multiplicative ranks of triple-cover counts on **this one fiber** are unbounded as the target varies, by [Trial 17](../jones-trial-17/explore.md). By [the perfect group theorem](perfect.md) this persists even for perfect centerless targets with a unique prescribed nonabelian simple quotient. For each fixed target and fixed covering degree the counts on the constructed five-bridge family are bounded by the bridge bound. The ring conditions concern finitely many evaluations in finite rings. They do not impose a coefficientwise congruence of Laurent polynomials over a finite field.

## 1. A variable middle braid

Use the ten-strand plat, cabling convention and bracket notation of [the explicit construction](adverse.md). Replace the six-strand word there by
```math
 R(w)=[[[\sigma_1^2,w],\sigma_4\sigma_3^2\sigma_4^{-1}],\sigma_5^2],
 \qquad
 x=\sigma_2^2,\qquad y=(\sigma_3\sigma_4)^3,\qquad
 w\in\langle x,y\rangle .
```
Both $x,y$ are pure on just the four single strands. As before deleting either band core kills $R(w)$. Therefore cutting either band gives the unlink, and for fixed $w$ the opposite band twists $n,-n$ preserve both $V$ and $\Delta$. The plat is a knot of writhe zero. Nontriviality and variation at the second parallel will be arranged below.

The Alexander calculation works without fixing $w$. Set $n=0$. Use the colors and directions in [the original calculation](adverse.md). If the two colors entering a doubled strand agree, its sides continue to agree whenever they pass a single strand. When the band is over, its two opposite orientations give inverse affine updates on that single color, so the net update is trivial. When it is under, both sides receive the same update. Thus on all other strands one can simply forget the band. The same conclusion holds across a doubled block by applying the observation to each strand of the block.

In particular when $a=b$, all other colors come out of the middle braid unchanged by deletion of the left band. Likewise when $d=e$ use the right band. The middle outputs at the four single positions are linear in the five initial colors, and their deviations from the original colors vanish both when $a=b$ and when $d=e$. Such a linear form must vanish identically, since it must be a multiple of each independent difference. The final shuffle now gives first and last bottom differences $a-b$ and $d-e$ because it puts the single strands over the band sides. Setting those to zero leaves the remaining two differences $b-c$ and $c-d$, by the deletion rule using both bands. This again gives a unit minor and $\Delta=1$. The same one-band theorem as in [the band proof](adverse.md) gives primality for every nontrivial member.

For the witness word $w_0=[x,y]$, [the computation](check_plat.py) at $A=2$ modulo $1000003$ gives
```math
 (B_1(w_0,0),B_2(w_0,0),B_2(w_0,1))
 =(842752,233995,446005),\qquad \delta=749998 .
```
Hence $B_1(w_0,0)-\delta$ and $B_2(w_0,1)-B_2(w_0,0)$ are both nonzero Laurent polynomials. We will preserve just these two nonvanishings.

## 2. A subgroup passing all the tests

Choose $m$ divisible by $E$, all root orders in $F$, and the multiplicative order of the image of $t$ times the characteristic in each nonzero finite ring. Write $D_0=\langle x^m,y^m\rangle$ and let $D_{i+1}$ be its successive derived subgroups $[D_i,D_i]$.

At a prescribed root other than $-1$, the bracket of $x^m$ is scalar at that point. At $-1$ the bracket of $y^m$ is scalar. In fact in the rescaled braid representation of [the four-braid proof](fresh.md), the minimal identities for $x,y$ divide $(X-1)(X-t^2)$ and $(X-1)(X-t^3)$ respectively. Use the geometric sums there, with both powers equal to identity at $t=1$ in that rescaling. In each listed finite ring the same geometric sums vanish after adjoining an invertible fourth root of $t^{-1}$. The extension is free, and rescaling by a unit does not affect scalarity.

Thus every element of $D_1$ has bracket equal to the identity at each listed root and each ring specialization. Around a complex root each commutation of two matrices congruent to identity to order $u$ is identity to order at least $2u$. The same holds in the diagram algebra by the commutator identity. Therefore $D_j$, with $j\ge1$ and $2^{j-1}$ at least the maximum requested multiplicity, gives the required jets. When inserting $w$ in $R(w)$, the four single strands are uncabled and contiguous, so the congruences pass to the entire plat. Omitting $w$ leaves an unknot. For this step use the **reduced** closing bracket, a state sum with one fewer loop factor, which has no pole or division at $\delta=0$. The variable change $t=A^{-4}$ has nonzero derivative at all these complex points. The resulting divisibility is integral by monicity.

For the covering tests in [the band proof](adverse.md), the element $x^m$ acts trivially on every tuple with the prescribed cyclic projections. Its two single strands have opposite projections. The element $y^m$ preserves this set of tuples since it is pure. Thus the permutation action of $D_0$ on that set is cyclic, so $D_1$ acts trivially. This holds for all covering degrees simultaneously. The same induction through a composition series as in the band proof gives the assertion for targets with the stated nonabelian factors.

## 3. Preserve both nonvanishings inside every derived subgroup

Consider concurrently the ordinary bracket of $w$ on four strands and that of its untwisted two-parallel on eight strands. These are homomorphisms on this pure braid group with the given diagram framing. Use the direct sum of the left regular representations of the two complex Temperley–Lieb diagram algebras. The matrix of left multiplication determines its element by evaluation on the identity. In particular each bracket used in §1 depends continuously on the two matrices of $w$ and their inverses at a fixed $A$.

Choose a transcendental complex number $A$ on the unit circle sufficiently close to 1. The two representations can be made unitary. Here are details avoiding assumptions about unitarity at arbitrary parameters. Let star be conjugation of coefficients and reflection interchanging top and bottom, so braid generators have star equal to inverse for $|A|=1$. On each algebra take the Hermitian part of the sesquilinear form
```math
                  (u,v)=\mathrm{Tr}(L_{u^*v})
```
with $L$ denoting left multiplication. At $A=1$ the braid representation factors through the symmetric group. Average a positive definite form over that finite group on the regular space. Then $L_{u^*}=L_u^\dagger$ in this averaged form for all $u$, since the braid images span the algebra by $e_i=\sigma_i-1$ at one. Thus the displayed trace form at one is positive definite. Its Hermitian part varies continuously in the diagram basis, stays positive definite near one, and is invariant under the left braid action since $g^*g=1$ for every braid image $g$. This gives the required unitarity.

Let $X,Y$ be the simultaneous matrices for $x,y$. Each specializes to identity at $A=1$ by purity, including after cabling. For either matrix its eigenvalues $\lambda_i$ at our chosen parameter satisfy
```math
 \prod_i\lambda_i^{n_i}\text{ a root of unity}
 \quad\Longrightarrow\quad
 \prod_i\lambda_i^{n_i}=1,\qquad n_i\in\mathbb Z .
```
Otherwise, with the nonidentity root $\zeta$ fixed, multiply $(\prod_i\lambda_{\pi(i)}^{n_i}-\zeta)$ over all permutations $\pi$. This symmetric Laurent expression is a Laurent polynomial in the matrix parameter with algebraic coefficients. Indeed the matrices and their inverses have Laurent entries over the integers, and the determinants are Laurent units. At one the expression is nonzero. It cannot vanish at a transcendental argument.

By [Kronecker's torus closure theorem](https://encyclopediaofmath.org/wiki/Kronecker_theorem) the closure of the powers of either matrix is connected and unchanged upon replacing it by its $m$th power. In detail the lattice of character relations is saturated by the preceding implication, so an integral basis change identifies the closure with a coordinate subtorus. The compact group $C$ generated topologically by $X,Y$ is connected since it is generated by two connected subgroups through the identity. The image of $D_0$ is dense in $C$.

The derived group of a connected compact Lie group is closed, connected and semisimple, hence perfect, by [the compact group structure theorem](https://people.math.harvard.edu/~landesman/assets/lie_groups_notes.pdf#page=278). Here $C$ is a closed subgroup of a unitary group. Continuity of commutators and density give that the closure of the image of $D_1$ is $[C,C]$, and inductively the same holds for $D_j$ for every $j\ge1$. In particular it contains $[X,Y]$, the image of $w_0$.

At our transcendental parameter both Laurent polynomials of §1 remain nonzero. By continuity the same holds throughout a neighborhood of the image of $w_0$. Choose a word $w$ in the required $D_j$ with image in that neighborhood. This gives *one fixed word* with the tests of §2 and both nonvanishings. Vary $n$ only. The Taylor coefficients at $A=1$ of the second parallel are polynomial in $n$ by the pure-braid binomial argument of [the band proof](adverse.md). Some coefficient differs between $0$ and $1$, so is nonconstant and has uniformly bounded fibers. This proves the growth claim and the theorem.

## 4. Growing tests and many distinct fibers

Fix a jet multiplicity $s\ge1$, a finite ring list and any fixed divisibilities on $m$. At each sufficiently large crossing budget $N$, one can obtain $\gg N^{3/4}$ **different** such polynomials, each realized by $\gg N$ distinct prime knots through that budget, with the following simultaneous conditions.

* $P-1$ vanishes with multiplicity at least $s$ at all roots of unity of order at most $(\log_2 N)/8$, including $-1$.
* The ring tests hold, and all cyclic covers have only trivial maps to every group of order at most $(\log_2 N)/8$. The same conclusion holds if every nonabelian composition factor has maximum element order at most that bound.

Indeed choose $j$ with $2^{j-1}\ge s$. Apply §3 first at $m=1$, with no tests, choosing one word $w(X,Y)$ in the $j$th derived subgroup of the free group whose value on $x,y$ has both nonvanishings. Such a preimage exists since a surjection maps each derived subgroup onto its counterpart. Now vary the integer $m$ by using $w_m=w(x^m,y^m)$ with this fixed syntax. Section 2 applies whenever the required divisibilities hold.

Each Taylor coefficient at $A=1$ of either bracket is polynomial in $m,n$: all powered blocks, including their parallels, act as identity at one by purity. The finite binomial expansion at any fixed Taylor order also handles negative exponents. Some Taylor coefficient of $B_1(w_m,0)-\delta$ is nonzero at $m=1$ and zero at $m=0$, hence nonconstant. Some coefficient of $B_2(w_m,n)$ differs at $n=0,1$ when $m=1$, so it remains nonconstant in $n$ outside a finite set of $m$. Exclude also the finitely many zeros of the first chosen coefficient. The numbers of preimages under these nonconstant one-variable polynomials are bounded uniformly by their respective degrees. The diagrams cost at most $C(1+m+n)$ for a fixed $C$ depending on the word.

Take $0<m,n\le N/(4C)$. Require $m$ divisible by a fixed integer covering the fixed tests times $M(b)=\mathrm{lcm}(1,\ldots,b)$ for $b=\lfloor(\log_2 N)/8\rfloor$. We use $M(b)\le4^b\le N^{1/4}$. Indeed $M(b)/M(\lceil b/2\rceil)$ divides $\binom{b}{\lfloor b/2\rfloor}$ since each new prime power above $\lceil b/2\rceil$ contributes one to the corresponding factorial valuation difference, and at most one such power occurs per prime. For odd $b$ the binomial coefficient is at most $2^{b-1}$ by symmetry, and for even $b$ at most $2^b$. Induction from $b=1$ gives the claim. This enforces the growing tests and leaves $\gg N^{3/4}$ choices of $m$. The two polynomial bounds on preimages give the claimed numbers of fibers and knots. The implicit constants depend on the requested depth and fixed tests. These polynomials can change with the budget.

## What the argument cannot do

Taking more derived subgroups changes the word and potentially its polynomial. The construction explicitly keeps $P\ne1$. No passage to the intersection of these neighborhoods is justified. A proof of finiteness must control the exact identity or use information stronger than these simultaneous finite tests.
