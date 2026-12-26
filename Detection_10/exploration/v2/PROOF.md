# Prescribing the minimum coloring size and meridional rank under Jones constraints

Research draft · Jones exploration, version 2 · [Five strands](FIVE.md) · [Polynomial variation](VARIATION.md) · [Finite certificate](certificate.json)

## Theorem

Use normalized zero-framed Jones polynomials with $J_2=V$ and $J_j(U)=1$. Fix **any** oriented classical knot $K$. Prescribe these data.

* Choose finite-type degree $d\ge0$ and positive integer $r$.
* Choose finitely many complex roots of unity and a finite Taylor order at each.
* Choose finitely many pairs $(R,q_0)$ with $R$ a finite commutative ring with identity and $q_0$ a unit.

For every sufficiently large prime $p$ set

$$
 n=p+7,\qquad G=A_n,\qquad C=\{\text{permutations of type }(5)(p)(1)^2\},\qquad c=|C|=n!/(10p).
$$

For every sufficiently large integer $m$ depending on the preceding choices, there are infinitely many hyperbolic knots $L$ with pairwise distinct ordinary Jones polynomials different from $V_K$, satisfying all the following conditions simultaneously.

1. $L$ has the same integral Alexander module as $K$. All Vassiliev invariants of degree at most $d$ agree, including those with values in arbitrary abelian groups.
2. $V_L-V_K$ is in $30^r\mathbb Z[q^{\pm1}]$. Its prescribed Taylor coefficients vanish at all selected roots, including $-1$ if selected.
3. $J_j(L;q_0)=J_j(K;q_0)$ in every listed ring for **every** positive color $j$.
4. Every finite quandle of size strictly less than $c$ has the same number of colorings on $L$ and $K$. Yet $L$ admits a surjective coloring by the conjugacy quandle $C$. Its knot group surjects onto $G^s$ with $s\ge a_p c^m$ for a constant $a_p>0$.
5. Meridional rank, bridge number and braid index of $L$ are all exactly $m$.

In particular for $K=U$ the **least cardinality of a quandle giving a nonconstant coloring** is exactly $c$. The integral Alexander module is zero. The parameters $c$ and $m$ are unbounded in the indicated order. This realizes an exact topological distinction in the simultaneous fiber of the tests. For a general target, smaller nonconstant colorings of $K$ persist.

The list of rings and the depth of each test are fixed before the knot is chosen. A single Laurent polynomial that vanishes modulo every $30^r$ vanishes identically. No such passage to a single knot follows from the theorem.

## 1. Two local calculations

Read signed generators from left to right. Products of permutations compose right to left. A positive Hurwitz move sends $(a,b)$ to $(aba^{-1},a)$. Use $x=A^{-2}$, $q=x^2$ and Temperley–Lieb parameter $\delta=-x-x^{-1}$. Divide the bracket crossing by its scalar $A$ so a positive crossing has matrix $1+x e_i$ with inverse $1+x^{-1}e_i$. Using the opposite diagram convention throughout replaces $q$ by its inverse. All comparisons keep the writhe fixed.

Let $W$ be the four-strand word [W30](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/blob/86ed3865ded031693776f7a9decb3c9e98f73b95/01-applications/JVP_check.py). Let $Z$ be the conjugated [Bigelow commutator](https://arxiv.org/pdf/math/9904100#page=7) on five strands specified in the accompanying code. Take $D=[W,Z]$ on the first five strands, with $[a,b]=aba^{-1}b^{-1}$. The words are included in full in [compatibility.py](../../math_explorer/compatibility.py). Run the following from the workspace root.

~~~sh
python3 -B -m math_explorer compatibility
~~~

The finite checks used below are as follows.

* $W$ maps to the identity in the full diagram algebra $\mathrm{TL}_4$ over $(\mathbb Z/30)[x^{\pm1}]$.
* $Z$ has identity unreduced integral Burau matrix, with positive block $\bigl(\begin{smallmatrix}1-t&t\\1&0\end{smallmatrix}\bigr)$. Also its full $\mathrm{TL}_5$ element is the identity modulo $x^2+1$.
* $D$ is pure with exponent zero. On the one-defect module at $x=2\bmod 11$ its first row is $(10,1,9,3,10)$, in the basis $(23)(45),(25)(34),(12)(45),(12)(34),(14)(23)$. Thus it is generically nonscalar.
* With zero-based one-line notation set $a=12340$, $b=13042$, $f=24310$ and $t=(a,a,b,f,a)$. Then
  $t\cdot D=(30421,12340,12340,13042,24310)\ne t$.

These are finite computational lemmas. To reproduce the diagram calculation without any choice of basis reduction, store a noncrossing matching of the $2k$ boundary points and a Laurent exponent. Start with the vertical matching. For a letter of sign $\epsilon$, retain the matching and add its reconnection at the two active points with exponent shift $\epsilon$. If those points already pair together, the combined coefficient instead multiplies by $1+x^\epsilon\delta=-x^{2\epsilon}$. Combine equal keys after every letter. For the second check reduce even and odd exponents with $x^2=-1$ only after integral multiplication. The one-defect calculation uses the same reconnection on the five link states. Matrix multiplication for Burau and tuple substitution for Hurwitz are independent. The larger finite permutation search in [the five-strand result](FIVE.md) is unnecessary for the general theorem.

## 2. A subgroup preserving the tests

Take $M\ge1$ divisible by the orders of $-\zeta$ for all selected roots $\zeta\ne-1$. In $B_m$, $m\ge5$, write $N$ for the normal closure of $D$ and $T$ for the normal closure of $\sigma_1^{2M}$. Use

$$
 F=[N,T]^{(\ell)},\qquad 2^\ell>\max\{d,r,\text{all prescribed Taylor orders}\},
$$

where the superscript denotes the derived series, starting at zero. The empty list of Taylor orders contributes zero.

The subgroup $N$ is pure of exponent zero and has identity Burau matrix. This follows from the computation on $Z$, normality and the block inclusion. For a closed braid the Fox matrix for the relations $\beta(x_i)x_i^{-1}$ is Burau minus identity up to a transpose convention. More explicitly, differentiating $(x_i x_{i+1}x_i^{-1},x_i)$ with every generator sent to $t$ gives precisely the block above. With inputs updated left to right the chain rule may put the blocks in reverse product order. If $P=\operatorname{diag}(1,t,\ldots,t^{m-1})$, then every generator block $U$ and its inverse satisfy $U^T=PUP^{-1}$. Thus the reversed product is $P^{-1}\operatorname{Burau}(\beta)^T P$, with exactly the same kernel. The boundary to degree zero is $(t-1)(1,\ldots,1)$. Multiplication by an element of $N$ leaves this whole Alexander chain calculation unchanged, hence preserves the integral module.

In the full normalized diagram algebra $N$ is trivial modulo 30 and modulo $x^2+1$. For $q=\zeta\ne-1$, either square root $x$ gives $\delta\ne0$. The generator is the identity on $1-e_i/\delta$ and multiplies $e_i/\delta$ by $-q$, so $T$ specializes to the identity. Thus $[N,T]$ has all these properties. Commutators of units congruent to 1 modulo an ideal $I^j$ are 1 modulo $I^{2j}$, by multiplying the difference of the two products by the inverses. Apply this separately to each ideal, including the complex local parameter $x-x_0$ at each chosen square root. This gives the desired powers for $F$. Braid closure uses the linear matching trace with loop contribution $\delta^{\#\text{circles}-1}$, so no division by a possibly zero loop occurs. The unchanged writhe and the locally invertible change $q=x^2$ at nonzero $x$ give the claimed ordinary Laurent congruence and jets. The substitution into Laurent powers of $x$ preserves coefficientwise divisibility.

For finite type, use the augmentation ideal $I$ of $\mathbb Z[P_m]$ for the pure braid group. Then $h-1\in I^{2^\ell}$ for $h\in F$. Each pure difference is a sum of translated single crossing differences since setting all $\sigma_i^2=1$ gives the symmetric group and $\sigma_i^2-1=(\sigma_i-\sigma_i^{-1})\sigma_i$. In the expansion from products of conjugates each resolution of each such difference is pure. Products of $k$ differences give $k$ designated double points after closure against a knot-closing braid. All resolutions have the same knot permutation. This proves equality through degree $d$ without assuming additivity of individual invariants.

### Finite tests, including all colors

We further intersect $F$ with normal kernels of finite actions. In each finite ring disregard a zero ring and put $h=\mathrm{char}(R)$, $T_0=\mathrm{ord}(q_0)$. By [Habiro's expansion, as stated by Garoufalidis and Lê, equations (11)–(12)](https://arxiv.org/pdf/math/0508100#page=9), the $k$th integral coefficient is multiplied by

$$
 \prod_{i=1}^k(q^j+q^{-j}-q^i-q^{-i}).
$$

At $q_0$ this vanishes for $k\ge T_0$ and depends on $j$ only modulo $T_0$. The expansion can be extended by zero terms past $k=j-1$. It is enough to compare $1\le j\le T_0$.

For clarity about singular quantum dimensions, the unreduced zero-framed colored bracket is the ordinary bracket of the annular Chebyshev combination $S_{j-1}$ of parallel cables, with $S_0=1$, $S_1=z$, $S_{i+1}=zS_i-S_{i-1}$. Its value is $\Delta_j(A)J_j(q)$ with $\Delta_j=(-1)^{j-1}[j]$ the bracket dimension and $q=A^{-4}$. This is the [usual skein definition](https://users.math.msu.edu/users/kalfagia/paper.pdf#page=9) of the colored Jones polynomial. Here the empty link evaluates to 1 and an ordinary circle to $\delta$. Equal braid writhe gives identical zero-framing corrections. For parallel multiplicity $b\le j-1$ the blackboard cable is a braid homomorphism into $B_{bm}$, replacing each crossing by its block crossing. The framing correction can be placed on one designated closing strand, since the closure is a knot.

Require identical cable matrices in the bracket algebra over the finite ring

$$
 S_j=(\mathbb Z/h)[A^{\pm1}]/\big(\Delta_j(A)(A^{4T_0}-1)\big).
$$

The outside coefficients of the modulus are units, giving finiteness. The resulting equality of unreduced brackets gives divisibility of $\Delta_j(J_j(L)-J_j(K))$ by $\Delta_j(A)(A^{4T_0}-1)$ modulo $h$. Cancel $\Delta_j$ in the Laurent ring **before** evaluation, valid by its unit leading coefficient. The substitution $q=A^{-4}$ embeds the quotient by $q^{T_0}-1$ in the quotient by $A^{4T_0}-1$ by the residue monomial bases. This proves the asserted reduced equality even when the specialized dimension vanishes.

There are at most $4^{bm}$ basis diagrams on $bm$ strands. The logarithm of the size of the image of this finite algebra action is at most $4^{bm}\log |S_j|$, since a unit is an element of the algebra. In addition require the full braid permutation on $X^m$ to be unchanged for each finite quandle $X$ of size **less than $c$**. These are finitely many tables up to labeling. The quandle axioms give the braid action and fixed points are exactly the colorings of the closure. Each log image order is at most $m|X|^m\log|X|$.

Choose $p>5$ prime so large that $(p+1)/2>M$ and $c>4^{T_0-1}$ for every listed ring. All larger primes work as well. Fix $p$ from now on. Denote the intersection of the finite kernels by $Q$ and put $H=F\cap Q$. For $m$ tending to infinity we have

$$
 \log [B_m:Q]=o(c^m).
$$

The constants in this estimate may depend on the entire list and on $p$.

## 3. A large permutation action left free by these tests

The two fixed letters make $C$ a single $G$-class, inverse closed. It generates $G$ by simplicity. The centralizer of a fixed $g\in C$ in $\operatorname{Aut}(G)=S_n$ is the abelian group $A=C_5\times C_p\times C_2$. In particular $|C|=n!/(10p)$. Here we use the standard automorphism theorem for alternating groups, with $n>7$.

Consider generating product-one tuples of $m+1$ elements of $C$, modulo simultaneous automorphisms of $G$. For all sufficiently large $m$, every braid orbit $\Omega$ has image containing $\operatorname{Alt}(\Omega)$ and cardinality $b_\Omega$ with

$$
 b_\Omega\ \ge\ (1-o(1))\frac{c^{m+1}}{2|G||\operatorname{Aut}(G)|}.
$$

Indeed use [Roberts–Venkatesh, Theorem 5.1, Lemma 4.1 and (3.7), (4.6)](https://arxiv.org/pdf/1401.7379#page=8) with a single repeated conjugacy class. Their inverse Hurwitz generators give the same permutation group. The group is nonabelian simple, the class is unambiguous and abelianization is trivial. For the homological condition the fiber square is the direct product, with multiplier the product of the two multipliers by perfectness. The reduced relations also separate by taking a centralizing element trivial in the other coordinate. The reduced multiplier has order at most two by the [Schur multiplier of $A_n$ for $n\ge8$](https://londmathsoc.onlinelibrary.wiley.com/doi/full/10.1112/blms.12624). Formula (3.7) counts the inner quotient asymptotically as $c^{m+1}/|G|^2$. In (4.6) division by the stabilizer of a lifting class costs at most $|\operatorname{Out}(G)|$ more. There are boundedly many lifting classes for fixed $p$, giving the stated uniform bound.

**Mark the last slot.** The action of $B_m$ on the first $m$ positions already contains $\operatorname{Alt}(\Omega)$. The stabilizer of the last slot in $B_{m+1}$ has index $m+1$. Its permutation image contains the alternating group by simplicity and the order bound on a coset action of degree at most $m+1<b_\Omega$. This stabilizer is generated by $B_m$ and $\sigma_m^2$. Indeed, Reidemeister–Schreier representatives $u_j=\sigma_m\cdots\sigma_j$, $u_{m+1}=1$, give, besides generators of $B_m$ and identities, $u_{i+1}\sigma_i^2u_{i+1}^{-1}$. The braid relation rewrites these as conjugates of $\sigma_m^2$ by $\sigma_{m-1}\cdots\sigma_i$ with the inverse on the left. On product-one tuples let $w$ be the product of the first $m-1$ entries. Squaring the last crossing conjugates its pair by $w^{-1}$. Simultaneous conjugation by $w$ identifies this operation with the full twist of the first $m-1$ entries, a braid in $B_m$.

**Select an orbit.** Use the first five letters of Section 1 as permutations on a five-element set and multiply each by the same disjoint $p$-cycle $u$. These are now in $C$. Their first two entries coincide. The five-strand calculation still changes the tuple under $D$, since the common disjoint factor passes unchanged through every crossing. Append two entries $a u,a v$, with
$u=(0\,1\,\ldots\,p-1)$ and $v=(0\,1\,\ldots\,p-2\,p)$ on a separate alphabet of $p+1$ symbols. The permutation $uv$ has cycles $(0,2,\ldots,p-1)$ and $(1,3,\ldots,p-2,p)$, each of length $(p+1)/2$. Thus $(uv)^M$ moves the unique fixed symbol of $u$ on that alphabet, and conjugation by it changes $u$. The $2M$th power of the crossing on this pair changes it.

Append a fixed list generating $G$ from $C$, then enough letters to give product one at length $m+1$. This is possible at every sufficiently large length because $C$ generates, is inverse closed, and admits identity words of lengths 2 and $5p$. The generating list rules out any simultaneous automorphism identifying the changed tuple with the original. Take $\Omega$ containing this label. The two normal closures $N,T$ act nontrivially on it. Also $\sigma_1$ fixes at least two labels with their actual representatives, since applying $\sigma_3$ to this tuple gives a different label and leaves the first pair equal.

Each nontrivial normal image contains $\operatorname{Alt}(\Omega)$ by simplicity and the trivial centralizer of that alternating group. Thus $[N,T]$ and every derived term project onto the alternating group. The projection of $H$ is still the entire alternating group. Otherwise simplicity forces it to be trivial, giving $[F:H]\ge b_\Omega!/2$, impossible since $[F:H]\le[B_m:Q]$ and $\log[B_m:Q]=o(c^m)$.

## 4. Correcting the actual tuples

Fix the last entry $g$ of the chosen representative. Above each label take all actual representatives with this last entry. Each fiber is a torsor for $A$, freely and transitively, because the tuple generates $G$. Choose an origin in each. The action $E$ of $B_m$ on this union commutes with $A$ and thus embeds in $A^\Omega\rtimes\operatorname{Sym}(\Omega)$. Let $J$ be the image of $H$.

We have $E'=J$. Indeed $H\subseteq B_m'$ and $E/J$ is an extension of a group of order at most two by an abelian group, since $J$ projects onto $\operatorname{Alt}(\Omega)$. Also $B_m'$ is perfect for $m\ge5$. In its abelianization the elements $\sigma_1\sigma_4^{-1}$ and $\sigma_2\sigma_4^{-1}$ satisfy the braid relation and commute, so they are equal. This makes $\sigma_1=\sigma_2$ modulo $B_m''$, forcing all generators equal. Perfectness passes to $E'$ and proves the equality. Put $B=E'\cap A^\Omega$, an additive group invariant under even permutations of coordinates.

Let $\beta$ be any $m$-braid closing to a knot and let $e$ be its exponent sum. In $E/J$ it agrees with $\sigma_1^e$. We claim some element of this coset fixes every actual tuple above all but at most two labels.

1. Start with $\sigma_1^e$, fixing a label $o$ with zero shift. The commutator subgroup of the stabilizer of $o$ projects onto the alternating group on the remaining labels and has zero shift at $o$ because $A$ is abelian. Multiply by an element of that subgroup so the base permutation is the identity or a single transposition. Reserve two labels away from $o$ containing its support, and call one of them $s$.
2. For each other label $i\ne o$ outside the reserved pair, let $v$ be the current shift at $i$. There exists a vector $u\in B$ with $u_o=0$ and $u_i=v$. To see this, multiply temporarily by a conjugate of $\sigma_1^{-e}$ fixing both fibers pointwise. Such a conjugate exists by the two fixed fibers from Section 3 and double transitivity. The product lies in $E'$ and retains those two shifts. The derived subgroup of the pointwise stabilizer of the two labels projects onto the alternating group on the complement and shifts neither fiber. Use it to cancel the remaining base permutation. The resulting element is the desired $u$.
3. Take distinct $x,y,z$ outside $\{o,i,s\}$. With permutations acting on coordinate vectors by permuting the unit vectors, the expression
   $$
    (1-(i\,s\,z))(1-(o\,i)(x\,y))u=v(\mathbf e_i-\mathbf e_s)
   $$
   belongs to $B$. Indeed the inner difference is supported on $o,i,x,y$ with value $v$ at $i$. Subtract this correction from the current shifts. It eliminates the shift at $i$ without changing any other unreserved fiber. One may precompose the current action by this translation in the right action convention. Repeat for every such $i$.

This proves the claim for either parity. Choose $h\in H$ with $h\beta$ having the resulting action. The permutation of the **braid strands** is unchanged because $H$ is pure.

## 5. Topological consequences and variation

Stabilize a braid for $K$ to any sufficiently large width $m$ and take it for $\beta$. The fixed tuples above yield at least $b_\Omega-2$ distinct epimorphisms up to automorphism from the knot group of the closure of $h\beta$ to $G$. Indeed the last entry is determined by the other entries, the other entries generate, and the Wirtinger relations for the closed braid say exactly that the top tuple is fixed. The conjugacy quandle images are surjective because the meridian images generate $G$ and conjugate their own image onto the full class. Distinct epimorphism classes have distinct kernels. The joint map surjects onto the product by induction. If a subdirect subgroup of $G^j\times G$ misses the last factor as a kernel of projection to $G^j$, simplicity forces it to be the graph of a surjection $G^j\to G$. Such a map factors through a single coordinate since the images commute and are normal. That would repeat a kernel.

A knot group generated by at most $m-1$ meridians has at most $c^{m-1}/|\operatorname{Aut}(G)|$ epimorphism classes sending oriented meridians into $C$, since $C=C^{-1}$ and automorphisms act freely on epimorphisms. The ratio of our lower bound to that upper bound has limit inferior at least

$$
 \frac{c^2}{2|G|}=\frac{n!}{100p^2}>1.
$$

The meridional rank is therefore at least $m$. Bridge arcs generate by meridians, and a closed $m$-braid has a presentation with $m$ bridges, giving equality of all three invariants. For the unknot every quandle coloring is constant, so Section 2 and the surjective coloring give the exact minimum size asserted in the theorem.

Finally restrict further insertions to $H$ intersected with the kernel of the whole finite tuple action. This preserves the witnesses as actual tuples. [The polynomial variation argument](VARIATION.md) proves that this coset gives infinitely many distinct ordinary polynomials and that each of arbitrarily many pairwise separated values can be retained in a separating finite quotient while making the closure hyperbolic. Inductively separate the next value from $V_K$ and the finite list already obtained. This finishes the proof.

## What this decides

No fixed battery of the indicated tests, even including exact integral Alexander data and **all** colors in the listed finite rings, forces a bound on bridge number at the unknot value. The same is true if one also prescribes the unknot's coloring counts for any fixed finite list of finite quandles. The family can be chosen with distinct integral $V$ throughout. An argument using the entire equality $V=1$, or a depth that grows with the actual diagram, is outside this obstruction. The threshold for $m$ here is existential.
