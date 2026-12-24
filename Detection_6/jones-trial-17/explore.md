# Finite group counts on a fixed cyclic branched cover

**Target.** For ambient isotopy classes of prime classical knots in the 3-sphere, show that the fiber of the normalized ordinary Jones polynomial over 1 is finite. It may be nonempty. An infinite fiber requires unbounded crossing number.

**Independent starting idea, before archive comparison.** Work on every element of a putative infinite family at once. At -1 the unit condition forces the double branched cover to be an integral homology sphere. The derivative at -1 relates its Casson invariant to the knot signature. Compare these restrictions to Floer or instanton homology of that cover, and to Khovanov homology, where the reduced graded Euler characteristic is 1. In particular seek an obstruction to many nonzero groups canceling against one another in every quantum degree, using filtered deformations or additional gradings. The provisional danger is that Euler cancellation leaves room for arbitrarily many nontrivial classes. An alternative local necessary condition comes from cutting any two arcs. The two tangle bracket vectors must pair to a Laurent unit, which forces a unimodularity condition even after specialization.

## A single finite group detects any finite list of distinct profinite types

Fix **one odd prime** $r$, for instance $3$. Let $Y(K)$ be the $r$-fold cyclic cover of $S^3$ branched over $K$. Put
```math
 A_G(K)=|\mathrm{Hom}(\pi_1 Y(K),G)|,\qquad
 t(K)=[\widehat{\pi_1Y(K)}]
```
for finite groups $G$, with brackets denoting isomorphism class of a profinite group. Count homomorphisms without dividing by conjugation. For a set $\mathcal P$ of nontrivial prime knots let $b$ be the number of different $t(K)$ on $\mathcal P$, allowing infinity. The application takes $\mathcal P$ to be **all** prime Jones units. Orientation and mirror conventions only change finite fibers.

**Theorem.** For any finite set $S$ of rational primes, let $A_G^*(K)$ be $A_G(K)$ with all prime divisors in $S$ or dividing $|G|$ removed, with their entire multiplicities. Then
```math
 b=\sup_G\mathrm{rank}_{\mathbb Z}
       \langle A_G^*(K):K\in\mathcal P\rangle_{\mathbb Q_{>0}^{\times}}
  =\sup_G |\{A_G^*(K):K\in\mathcal P\}|.
```
Both equalities also hold with $A_G$ itself. In particular each finite list of $d$ pairwise different types admits a **single** finite $G$ whose $d$ stripped counts are multiplicatively independent. This one integer invariant recovers all nonnegative multiplicities in arbitrary connected sums on that list. The empty set has both suprema zero.

**Topological inputs.** For a nontrivial prime knot, $Y(K)$ is closed, orientable, irreducible, and different from $S^3$ by the equivariant sphere theorem and Smith conjecture. For the irreducibility statement see [Boileau–Paoluzzi, proof of Lemma 1](https://arxiv.org/pdf/math/0702783#page=4). Their [Theorem 1(ii)](https://arxiv.org/pdf/math/0702783#page=2) bounds the number of inequivalent prime branch knots for a fixed cover and fixed odd prime by two in their conventions. [Xu, Theorems D and 4.1](https://arxiv.org/pdf/2410.16002#page=20) give the two profinite facts we need.

* A fixed profinite completion occurs for only finitely many homeomorphism types of closed orientable 3-manifolds.
* For closed orientable 3-manifolds, the profinite completion determines the multiset of completed groups of the irreducible factors other than $S^3$ in prime decomposition, along with the number of $S^2\times S^1$ factors.

In particular $b<\infty$ if and only if $\mathcal P$ is finite. No bound independent of the completion on the sizes of the fibers is needed. The separating sphere for a knot sum lifts to a sphere, the cyclic cover of a sphere branched at two points. Capping the two sides upstairs amounts to adding the covers of trivial single-arc balls, themselves balls. Thus $Y(K\#L)=Y(K)\#Y(L)$, and $A_G$ and $A_G^*$ multiply under connected sum.

**Proof, first allowing many groups.** Choose $K_1,\ldots,K_d$ of distinct types. Write $Y_i=Y(K_i)$, $\Gamma_i=\pi_1Y_i$. The integer row vectors
```math
     (v_\ell A_H(K_i))_{i=1}^d
```
for arbitrary finite $H$ and rational primes $\ell$ span $\mathbb Q^d$. Otherwise clear denominators of a nonzero orthogonal vector $z$. For every $H$, the two connected sums of the $Y_i$ prescribed by $z^+$ and $z^-$ have equal numbers of homomorphisms of their groups into $H$, using $S^3$ for an empty sum. Subtract counts into proper subgroups inductively to obtain equal counts of epimorphisms. Equality of the sets of finite quotients implies isomorphic profinite completions here.

For the latter fact take either completion as source and the other as target. The target has a descending cofinal sequence of open normal subgroups by finite generation. The finite nonempty sets of surjections onto the successive finite quotients admit a compatible choice by the infinite path lemma. The resulting continuous map is onto by compactness and density. A surjective endomorphism of a finitely generated profinite group permutes the finite set of open normal subgroups of each given index by inverse image, so its kernel is trivial. Applying this to the composition of surjections in the two directions gives the asserted isomorphism. Now Xu's Theorem 4.1 matches the irreducible factors by completed group, contradicting $z\ne0$.

**Proof, avoiding primes.** We use $H_1(Y_i;\mathbb F_r)=0$. Indeed the quotient of the knot group by the normal closure of the $r$th power of a meridian is $\Gamma_i\rtimes C_r$. The kernel of the map to $C_r$ comes from filling the cyclic exterior cover along the lifted meridian power, and the meridian splits the map. Its abelianization is $C_r$, so the coinvariants of $H_1(Y_i;\mathbb F_r)$ under the deck generator $D$ vanish. As $(D-1)^r=0$, this forces the vector space itself to vanish.

Choose finitely many $H$ whose rows already span, and enlarge $S$ to a finite set $T$ containing $r$ and all prime divisors of their orders. For each of these $H$ put $V=\mathbb F_r[H]$ with the left regular action. Define
```math
 B_{H,m}=V^{\oplus m}\rtimes H,\qquad
 P_{i,H}(X)=\sum_{\rho:\Gamma_i\to H}
       X^{\dim_{\mathbb F_r} Z^1(\Gamma_i;V_\rho)}.
```
A lift of $\rho$ is a tuple of $m$ crossed homomorphisms, hence
```math
 A_{B_{H,m}}(K_i)=P_{i,H}(r^m),\qquad
 P_{i,H}(1)=A_H(K_i),\qquad P_{i,H}(0)=1.
```
For the last equality the trivial representation has no nonzero crossed homomorphism by the homology calculation. Every nontrivial representation gives a nonzero coboundary $\gamma\mapsto\rho(\gamma)v-v$ for some $v$ since the action is faithful.

For **any** finite enlargement $T'$ of $T$, the rows for $B_{H,m}$, $m\ge1$, and $\ell\notin T'$ still span. If an integer $z$ annihilates them, fix $H$ and form
```math
 F(X)=\prod_i P_{i,H}(X)^{z_i}.
```
For each $m\ge1$ the positive rational $F(r^m)$ has prime support in $T'$ and valuation zero at $r$. For each $p\in T'\setminus\{r\}$ choose $a_p>\max_i v_p P_{i,H}(1)$. Take $m$ through positive multiples of all orders of $r$ modulo $p^{a_p}$. The valuations of $P_{i,H}(r^m)$ at these $p$ equal the corresponding valuations at $1$. Consequently $F(r^m)$ is constant on this infinite progression. A rational function taking a constant value at infinitely many distinct arguments is constant, and $F(0)=1$. Evaluating at $1$ recovers every original relation for this $H$. Doing so for the chosen finite list yields $z=0$.

**Proof, one group.** Choose successively $d$ independent amplified rows with targets $B_j$ and pairwise distinct primes $\ell_j$ outside $T$, excluding at each step the primes previously used. The rows at $\ell_j$ for $G=\prod_k B_k^{n_k}$ are
```math
      \left(\sum_k n_k v_{\ell_j} A_{B_k}(K_i)\right)_{i=1}^d.
```
The determinant of these rows is a polynomial in the $n_k$. At first sight its mixed coefficient could cancel. Choose the rows **also** excluding at each step all prime divisors of all earlier target counts on the list, a finite further exclusion. Then row $j$ receives no contributions from $k<j$. The coefficient of $n_1\cdots n_d$ can arise only by choosing $k=j$ in every row, so it is the nonzero determinant of the selected rows. In fact some $n_k\in\{0,1\}$ work. The alternating sum of the determinant on the Boolean cube picks out the full mixed coefficient since the total degree is $d$. Every prime divisor of $|G|$ belongs to $T$. The determinant survives stripping, proving the lower bounds. The upper bounds follow because homomorphisms to finite groups factor uniquely through the profinite completion as continuous maps. This proves the theorem.

## Implication for Jones units

If prime units are infinite, then for **each fixed odd prime** $r$ and each $d$ some single finite group has multiplicative rank at least $d$ on prime units, even discarding primes dividing its order. In particular the number of values of the ordinary homomorphism count on prime units cannot be bounded independently of $G$. A uniform bound on this number, or on the rank, would prove the requested finiteness while permitting nonempty fibers. A bound depending arbitrarily on $G$ does not give this inference.

### Reading the counts from a knot diagram

The unstripped count also equals a coloring count with one prescribed meridian image. Take the wreath product $W=G^r\rtimes\langle s\rangle$, where $s$ has order $r$ and $(s\cdot u)_j=u_{j-1}$ on the cyclically indexed coordinates. Count homomorphisms of the knot group to $W$ sending a chosen meridian to $s$. Each factors through the orbifold group $\Gamma\rtimes C_r$ above and projects onto $C_r$ by the usual meridian quotient. For $\rho:\Gamma\to G$ there is a unique such map with zeroth coordinate $\rho$ on $\Gamma$, given by
```math
   \gamma\longmapsto (\rho(D^{-j}\gamma))_{j\bmod r},
```
where $D$ is conjugation by the meridian. The shift makes this map equivariant and forces every coordinate. Thus the Wirtinger relations with one fixed arc give precisely $A_G(K)$ assignments. Removing primes dividing $|W|$ can also be arranged in the theorem by including $r$ in $S$.

### Counting values at a fixed genus

Suppose $P$ is any prime unit and $g(P)=h$, $c(P)=a$. In the [Trial 16 window](../jones-trial-16/FINITENESS-ROUTES.md) write $N_G(n)$ for the number of different $A_G^*$ among units of genus $nh$ and crossing number at most $na+\lceil\sqrt n\rceil$. If $b$ is infinite then for each $d$ there is a fixed finite $G$ with $N_G(n)\gg_{P,G,d} n^{d/2}$ for all large $n$. Indeed choose $Q_1,\ldots,Q_d$ so that together with $P$ their types are distinct, then choose a common group from the theorem. In a connected sum give $P$ multiplicity $n-\sum_i g(Q_i)k_i$ and $Q_i$ multiplicity $hk_i$. For $0\le k_i\le\lfloor\sqrt n/C\rfloor$, it suffices to use $C=1+\sum_i(g(Q_i)+hc(Q_i))$. Genus additivity and crossing subadditivity put every sum in the window, and the counts recover all multiplicities. Hence for a single such $P$ it would suffice to show that there is a finite exponent $D$ such that for **each** $G$ the bound $N_G(n)=O_G(n^D)$ holds along some unbounded sequence that may itself depend on $G$. Conversely if the number of prime units is finite, ordinary genus bounds every multiplicity by $nh$, giving such a polynomial bound.

## What ordinary Jones information contributes

At the prime of the covering degree, $A_G(K)=1$ for every finite $r$-group $G$ and every knot. A nontrivial image would have a quotient $C_r$, excluded by the coinvariant argument. At another prime $p$ the analogous assertion for all $p$-groups holds exactly when $p$ does not divide $|H_1(Y(K);\mathbb Z)|$. This homology is finite because its mod-$r$ homology vanishes. For $p$ dividing its order already $C_p$ works. For any abelian target $G$ the stripped count is always one, since the set of homomorphisms is then a finite subgroup of $G^a$ for $a$ generators.

Here is a Jones-specific control and a test of its strength at $r=3$. Write $x=t+t^{-1}-2$ and the symmetric normalized Alexander polynomial as $\Delta_K(t)=1+a_2x+\cdots$. For a Jones unit
```math
 \Delta_K(t)=1+x^2(x+4) f_K(x),\qquad f_K\in\mathbb Z[x].
```
Indeed $V_K(-1)=\Delta_K(-1)$ and $V_K''(1)=-6a_2$. For the first identity put $t^{1/2}=i$ in the Jones skein relation $t^{-1}V_+-tV_-=(t^{1/2}-t^{-1/2})V_0$. Multiplication by $(-1)^{\#\text{components}-1}$ gives the Conway skein relation at $2i$ with the same unlink values. For the second, at $t=e^u$ the first derivative in $u$ at zero vanishes on knots and equals $-3\mathrm{lk}$ on two-component links. This follows by switching crossings to unlinks in the skein relation, using the value $(-2)^{\#\text{components}-1}$ at $1$. The change in the coefficient of $u^2$ from a negative to positive knot crossing is then $-3\mathrm{lk}$ of its smoothing. By the Conway relation this is $-3$ times the change in $a_2$, proving the identity. Thus $a_2=0$ and evaluating at $x=-4$ gives the claimed factorization.

At a primitive cube root $x=-3$, so by [the cyclic cover order formula, Livingston, Theorem 3.1](https://msp.org/gt/2002/6-1/gt-v6-n1-p14-p.pdf#page=4)
```math
        |H_1(Y(K);\mathbb Z)|=(1+9 f_K(-3))^2.
```
In particular its order is $1$ modulo $9$.

**Negative test on genuine prime knots.** The conditions $V_K(-1)=1$ and $V_K''(1)=0$ alone allow arbitrarily large multiplicative ranks at $r=3$, even for a single finite abelian target before stripping or a single finite metabelian target after stripping. For each positive $k\equiv1\pmod3$ consider
```math
     \Delta_k=1+kx^2(x+4).
```
These are symmetric normalized knot polynomials by [Seifert realization, recalled in Theorem 7.2](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/murasug4.pdf#page=13). They are irreducible in $\mathbb Q[t,t^{-1}]$. To see this, $1+kx^2(x+4)$ is irreducible as a cubic in $x$ because any real root is below $-4$, while a rational root would have numerator $\pm1$ in lowest terms. At $x=1$ modulo $3$ it has a simple root. Hensel lifting therefore embeds its cubic root field into $\mathbb Q_3$ with a root $\alpha\equiv1\pmod3$. The quadratic $t^2-(\alpha+2)t+1$ has discriminant $\alpha(\alpha+4)\equiv2\pmod3$, a nonsquare. Its root has degree six over $\mathbb Q$ because it recovers $\alpha=t+t^{-1}-2$. This proves irreducibility after clearing $t^{-3}$. In any realization exactly one prime factor carries $\Delta_k$, by multiplicativity and normalization. Take that prime knot.

Choose $k$ successively divisible by all previous $1+9k'$ and congruent to $1$ modulo $3$, possible by the Chinese remainder theorem. The integers $1+9k$ are pairwise coprime and greater than one. For $d$ chosen knots pick one prime divisor $p_j$ of each corresponding integer. In the target $H=\prod_{j=1}^d C_{p_j}$ the $j$th knot has a count equal to a positive power of $p_j$, so the counts are multiplicatively independent. Starting the amplification proof from this abelian $H$ alone gives the stripped assertion because all the resulting groups are metabelian. These knots witness failure of a proposed inference from two specializations. No assertion is made that any has constant Jones polynomial.

## Comparison and remaining gap

The starting revision was [ab17fb76](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/tree/ab17fb76). Its [cyclic-cover argument](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/blob/ab17fb76c90e6d98f90120aca6980a79e43abd7a/Detection_4/03b-gradings.tex) already controls deck characters in even covers. The present argument uses finite quotients of a single fixed odd cover. Unlike counting all types in the [Trial 16 genus window](../jones-trial-16/FINITENESS-ROUTES.md), it suffices to count distinct integers supplied by one finite group at a time. The group may be chosen after any finite list of prime units. A uniform rank bound must hold independently of the target. The profinite argument itself applies to any set of prime knots. The negative test shows why a proof via the displayed Alexander constraints alone cannot yield that uniform bound. I do not know how to impose it from the full Jones identity, and finiteness remains open.
