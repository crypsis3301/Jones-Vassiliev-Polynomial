# Varying the Jones polynomial while keeping the tuple action

Fix $m\ge5$ and $M\ge1$. Embed the five-strand word
$D=[W_{30},Z]$ from [the braid certificate](../../math_explorer/compatibility.py)
on the first five strands. Write $N(b)$ for the normal closure of $b$ in $B_m$.
Let $L$ be either $N(D)$ or $[N(D),N(\sigma_1^{2M})]$. For any $s\ge0$ set

$$
H=L^{(s)}\cap\ker F,
$$

where $L^{(s)}$ is the $s$th derived subgroup and $F$ is any homomorphism
of $B_m$ to a finite group. Once a braid $\gamma$ has the required action
on the chosen tuples, include in $F$ the permutation action on the **full
finite set of tuples**, together with all earlier finite tests. This keeps
the action of $\gamma$ on each tuple, including the choice of lift.

**Claim.** If $\gamma$ has knot closure, the coset $H\gamma$ contains
braids with hyperbolic knot closures of braid index $m$ realizing infinitely
many distinct ordinary Jones polynomials.

## One block can vary independently

Choose a transcendental $x\in\mathbb C$ and put $q=x^2$, $\delta=-x-x^{-1}$.
Use the Temperley–Lieb action $\rho(\sigma_i)=I+x e_i$ with loop value
$\delta$. Write $\rho_a$ for the block on link states $X_a$ with $a$
through strands, where $0\le a\le m$ and $a\equiv m\bmod 2$.

In [Kuperberg's skein convention, §2.2](https://msp.org/gt/2011/15-1/gt-v15-n1-p02-s.pdf#page=5)
take $t^{1/2}=x$, so $t=q$. The crossing with straight coefficient
$-t^{-1/4}$ and turnback coefficient $-t^{1/4}$ becomes $I+x e_i$ after
division by the straight coefficient. Choosing the other crossing inverts
every generator and leaves the generated group unchanged. Thus
[Kuperberg, Theorems 1.1 and 1.3](https://msp.org/gt/2011/15-1/gt-v15-n1-p02-s.pdf#page=2)
give simultaneous complex Zariski density projectively for the distinct
labels $a$. The closure of the joint linear image contains
$\prod_a\mathrm{SL}(X_a)$ by [his Lemma 3.7](https://msp.org/gt/2011/15-1/gt-v15-n1-p02-s.pdf#page=9).

Take $b=m-4$. The five-strand states with one through strand embed
in $X_b$ by appending $m-5$ straight strands. This intertwines the
actions of $B_5$ because the first five strands still have just one
unmatched endpoint.
The functions `link_row` and `run` in the certificate check that the first row
of $D$ there at $x=2$ over $\mathbb F_{11}$ is $(10,1,9,3,10)$.
Thus an off-diagonal Laurent entry is nonzero, so $\rho_b(D)$ is nonscalar
at our transcendental $x$. On the same subspace $\sigma_1$ has eigenvalues
$1$ and $-x^2$, since $e_1$ has nonzero proper image and $e_1^2=\delta e_1$.
Hence $\rho_b(\sigma_1^{2M})$ is nonscalar too.

Let $S$ be $\mathrm{SL}(X_b)$ acting as the identity on all other blocks.
For either word $u=D,\sigma_1^{2M}$, the closure of $\rho(N(u))$ is
normalized by $S$. Its intersection with $S$ contains the commutators
$[\rho(u),S]$. Some such commutator is noncentral, since the class of
$\rho_b(u)$ in $\mathrm{PGL}(X_b)$ is nontrivial and that group has
trivial center. Simplicity of $\mathrm{PSL}(X_b)$ and perfectness of $S$
now give the entire $S$ in this intersection. Taking commutators preserves
this inclusion by regularity of the commutator map and $[S,S]=S$.
Thus the closure of $\rho(L^{(s)})$ contains $S$. Passing to a finite-index
subgroup preserves the identity component of the Zariski closure, since
finitely many translates of the smaller closed subgroup cover the larger.
Consequently the closure of $\rho(H)$ still contains the connected group $S$.

## Closure detects the variation

At this parameter the diagram closure trace is a sum of ordinary block
traces with nonzero coefficients. Indeed, the image of the Temperley–Lieb
algebra in $\bigoplus_a\operatorname{End}(X_a)$ is a closed linear space
containing the product
of special linear groups. Differences from the identity in each factor of
dimension at least two span that matrix block, by elementary shears and
diagonals with entries $z,z^{-1}$. The only one-dimensional block is
$a=m$, supplied by the identity. Dimensions agree by cutting each diagram
across its through strands into two link states. Every cyclic trace on this
sum is a weighted sum of matrix traces. Valuing each circle at $\delta$,
the pairing of diagrams against reflected diagrams has diagonal $\delta^m$ and off-diagonal powers
of lower degree, so its determinant is nonzero. Hence no weight vanishes.

The certificate checks purity of $D$, and its commutator expression
gives exponent sum zero. Both properties pass to $H$. Thus $h\gamma$
has knot closure and the Jones normalization is fixed as $h$ varies.
On $S$ the resulting trace function of $\rho(h)$ is consequently of the form

$$
X\longmapsto c+d\,\operatorname{tr}(X\rho_b(\gamma)),\qquad d\ne0.
$$

It is nonconstant by the same spanning argument and invertibility of
$\rho_b(\gamma)$. A finite set of values on $\rho(H)$ would persist on
its Zariski closure and force constancy on $S$. This proves infinite
variation before imposing hyperbolicity.

## Retaining distinct values on hyperbolic knots

Choose any finite number of distinct polynomials just obtained, represented
by $\gamma_i\in H\gamma$. A single finite reduction separates them.
Substitute $q=A^{-4}$ and choose a nonzero integer $A_0$ avoiding the
zeros of all pairwise differences. Choose a prime avoiding $A_0$ and all
nonzero difference numerators. Reduce the entire normalized
Temperley–Lieb braid action at $x=A_0^{-2}$ over this prime field and
intersect $H$ with its kernel to obtain $H'$. This action has finite
image. On each $H'\gamma_i$ the Jones residue stays fixed by diagram
closure with one circle valued at one and the common writhe.

The subgroup $H'$ is normal in $B_m$, pure and of exponent sum zero.
It is nontrivial by the same finite-index argument for $S$. Apply
[Note 15A, §5](../../../Detection_9/jones-moment-15/matrices15.tex#L691) to $H'$ and
$\gamma_i$ with the singleton alphabet $\{1\}$. Its construction gives
$h_i\in H'$ for which $\widehat{h_i\gamma_i}$ is hyperbolic of braid
index $m$. Their residues remain pairwise distinct, so their Jones
polynomials are pairwise distinct. The size of the finite list was arbitrary.
