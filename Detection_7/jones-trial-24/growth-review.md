# Independent check of the satellite count and a higher rank bound

I checked [growth.md](growth.md), version `ba7aaf82`, starting from the [two questions](CONJECTURE.md), the [Jones archive at 1cef0bf](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/tree/1cef0bf04425265b9c0c4023190469d831350e9f) and [Trial 23](../jones-trial-23/RESULTS.md). The local Trial 23 manifest has digest beginning `bad36e8d` and its checks passed.

**Verdict.** The conditional count and both stated growth estimates hold. The assumption is a nontrivial classical knot $K$ with reduced zero-framed $J_3(K)=1$. The ordinary Jones identity alone has not supplied this assumption. The last two sections give a stronger bound by a separate argument.

## Pattern, surgery and the two lifts

The two-band description agrees with [Lewark–Zibrowius, Remark 4.4 and Figure 8](https://arxiv.org/pdf/2208.13612#page=20), where the two unknotted second-band choices with one full twist give the Whitehead patterns. A compression along the core of an untwisted unknotted annulus can be made on its side of the plumbing square. It turns the punctured torus into a disk, independently of the knot tied on the other side. Thus untying the first band gives $U$, and untwisting the second band of $W(K)$ gives $U$. The full-twist band and the zero-framed band have Seifert matrix with diagonal $1,0$ in one order and off-diagonal entries $0,\pm1$. Hence $\det(tS-S^T)=t$. The genus is at most one.

A transverse cut of the first band gives two strands. Smoothing the rest of the pattern gives either zero or two essential circles, so the ordinary bracket is a combination of $e_0,e_2$. Their companion evaluations agree for $U$ and $K$ under the assumption on $J_3$, by [Trial 16, §3](../../Detection_6/jones-trial-16/satellite.md#3-a-test-at-every-unknotted-axis-of-wrap-at-least-two). The zero-framed embedding preserves the linking number with a push-off. The same argument with the full annular basis applies to any colored pattern when all companion colors agree. Correcting the writhe of a minimal diagram of $H$ costs at most $c(H)$ curls before doubling, so the variable cost is at most $8c(H)$. The Whitehead pattern has wrap two, and [Schubert's bridge bound, Theorem 3 here](https://www.math.ucdavis.edu/~jcs/pubs/satelliteknots.pdf#page=9) gives $W(K)\ne U$.

One can put the twist in the second band next to a straight segment on which to take the transverse disk. In the double cover of the product ball about this disk the branched double cover of the disk is an annulus. The lifts of the boundary are parallel cores of the resulting solid torus. If $P$ denotes the group of the exterior of this solid torus, adjoining it gives $P/\langle\!\langle\alpha\rangle\!\rangle$ for its meridian slope $\alpha$. Either lifted circle represents a longitude, up to conjugacy and inversion. Killing it kills the entire peripheral group. The alternative tangle filling, which cancels the twist, is again a solid-torus filling, now giving $S^3$. Killing the peripheral group kills its meridian slope too. This proves normal generation by either circle. By [Trial 23, first proposition](../jones-trial-23/maps.md), Smith, Poincaré and residual finiteness give a nontrivial finite quotient $F$ of $\pi_1 M$, where $M=Y_2(W(K))$. Thus the maximum $n$ of the orders of the image of one lifted circle over all maps into $F$ is at least two.

## The extension count

Write $R$ for the twist knot in the candidate. For the first twist parameter $m$ the determinant is $t+m(t-1)^2$. Filling the axis at slope $\mu\lambda^{\pm m}$ has the same effect on maps into $F$ as filling at $\mu$ when $|F|\mid m$. The second filling gives the unknot exterior. This is the [Trial 17 filling argument](../../Detection_6/jones-trial-17/finite-tests.md) with one axis. Thus each map into $G=D\rtimes F$ projects to a cyclic image. Its commutator subgroup maps into the abelian group $D$. In particular the longitude dies, since it is a product of commutators of loops on a Seifert surface whose push-offs have zero linking with the knot.

Fixing the meridian image $(v,f)$ leaves precisely an additive homomorphism from the abelianized commutator subgroup to $D$ intertwining conjugation by the meridian with $f$. Indeed the meridian splits the quotient onto $\mathbb Z$ and conjugation on $D$ is independent of $v$. Such homomorphisms factor through the Alexander module modulo $p$. For $p\equiv1\bmod |F|$ the regular representation restricted to $\langle f\rangle$ is split semisimple. Every $h$-th root of unity occurs $|F|/h$ times for $h=\operatorname{ord}(f)$. The presentation matrix $tS-S^T$ has a unit entry. Each eigenspace therefore contributes its full multiplicity if the determinant vanishes there, and zero otherwise. Choosing $m$ as in [growth.md](growth.md) makes the only roots $\zeta,\zeta^{-1}$ of order $n$. The repeated root when $n=2$ contributes just once since the representation is semisimple and the specialized matrix has nullity one. Among $h\le n$ this gives the factor $p^d$ exactly for $h=n$, and one for the other orders, with
$$
 d=\frac{|F|}{n}|\{\zeta,\zeta^{-1}\}|.
$$

The old mod-two linking homomorphism vanishes on both slopes of the infection axis $C$. It extends trivially on the new exterior and still sends a branch meridian to one, hence is the correct cover. There are two separate copies of $E(H)$ upstairs. In the connected common exterior $T$ of the lifts, fix paths from a common basepoint to each boundary torus. Write $\mu_\pm,\lambda_\pm$ for lifted slopes of $C$. The inserted longitudes map to $\mu_\pm^{\pm1}$ and die. Therefore the restriction of every new map is a unique map on
$$
 \pi_1 T/\langle\!\langle\mu_+,\mu_-\rangle\!\rangle=\pi_1 M.
$$
Conversely such a map prescribes both new meridians via $\lambda_\pm$, which in $M$ are the corresponding lifted circles up to the chosen paths and signs. The gluing graph is a tree with two leaves. Based van Kampen counts matching homomorphisms directly, with no quotient by conjugation and no free stable letter. A connected sum of $j$ copies of $R$ identifies the meridians, and the preferred longitude is a product of the factor longitudes. Each side thus supplies $p^{jd}$ choices at order $n$ and one otherwise. Conjugation and inversion preserve the order test on both sides. Summing gives $A+Bp^{2jd}$ exactly. The trivial map and the inclusion of a maximizing map in the split extension give $A,B>0$. This excludes the unknot, so genus additivity gives genus one and primeness.

## Original estimates and interval transfer

For the original block argument, $u_j-Q^{j-i}u_i=A(1-Q^{j-i})$, and $\sum_{j\ne i}|j-i|\le s(s-1)/2$ in a block of length $s$. Assigning the log-weighted prime columns to maximizing rows bounds each row's lost weight by the sum of its pairwise log gcds. With $s=\lfloor\sqrt M/2\rfloor$, this is at most $M\log Q/8+O(\sqrt M\log A)$, less than half its weight for large $M$. Strict diagonal dominance after summing assigned columns implies independence even over $\mathbb R$, hence rational independence of the original integer rows. The cost of one row is $O_K(M)$ and that of the whole block is $O_K(M^{3/2})$. This verifies both choices of $M$ in the candidate.

Deleting any fixed finite set of rational primes and then quotienting by the single valuation vector of $a_G(W(K))$ costs at most the size of the set plus one in rank. Appending copies of $W(K)$ changes no projected vector, since the separating sphere of a knot sum lifts to a separating sphere giving the sum of the double covers and hence a free product of their groups. Genus goes to infinity, so there is a first step exceeding $X$ crossings. Subadditivity puts this step at most $c(W(K))$ above $X$ without requiring monotonicity. Subset sums of independent projected rows stay distinct after padding, including the empty subset. Distinct counts distinguish even unoriented types. For integral $X$ the [Trial 21 visibility bounds](../jones-trial-21/precision.md) give $9/(80X\sqrt n)\le p_n\le2/\sqrt n$ on these units, thus $np_n^2e^{-np_n^2}\ge81e^{-4}/(6400X^2)$.

## Strengthening with several primes

**Claim.** For every fixed integer $b\ge1$, there is one finite group $G_b$ depending on $K,b$ such that the rank through $X$ crossings on genus-one prime units with $\Delta=1$ is $\gg_{K,b}X^b$. The same rank bound holds on units allowing composites in $X<c\le 2X$. There are at least $\exp(\Omega_{K,b}(X^{b/(b+1)}))$ distinct counts there. Both estimates allow removal of any fixed finite set of primes. The threshold for $X$ can depend on this set. One group works for all $X$ for each fixed $b$.

Choose distinct primes $p_1,\ldots,p_b\equiv1\bmod |F|$ by Dirichlet's theorem. For each $\ell$ choose a primitive $n$-th root $\zeta_\ell$ in $\mathbb F_{p_\ell}$. Let $R_\ell$ have first twist parameter $m_\ell$ satisfying
$$
 m_\ell\equiv0\pmod{|F|\prod_{k\ne\ell}p_k},\qquad
 m_\ell\equiv-(\zeta_\ell+\zeta_\ell^{-1}-2)^{-1}\pmod{p_\ell}.
$$
The moduli are coprime. Set
$$
 G_b=\left(\bigoplus_{\ell=1}^b\mathbb F_{p_\ell}[F]\right)\rtimes F,
 \qquad H_{\mathbf i}=\mathop{\#}_{\ell=1}^b R_\ell^{\# i_\ell},
 \qquad Q_\ell=p_\ell^{2d}.
$$
Every projection from a factor knot group to $F$ is cyclic as before. With the meridian fixed in $G_b$, the commutator homomorphism splits into the additive coordinates. For $R_\ell$ at any other characteristic $p_k$ the normalized Alexander polynomial is $1$ modulo $p_k$, so that coordinate admits just the zero homomorphism. The $\ell$-th coordinate gives precisely the earlier count. Each side of the gluing uses a common meridian on all connected summands. Writing $Q^{\mathbf i}=\prod_\ell Q_\ell^{i_\ell}$ gives
$$
 a_{G_b}(L(H_{\mathbf i}))=u_{\mathbf i}=A+BQ^{\mathbf i},
 \qquad c(L(H_{\mathbf i}))\le C_{K,b}(1+\textstyle\sum_\ell i_\ell).
$$
Here $A,B$ count the maps on $M$ into the new group by the same two order classes. Both remain positive. The genus, primeness and polynomial assertions carry over unchanged.

## Aggregate estimate for the rank

Let $I=\{M,\ldots,M+s-1\}^b$, and let $E$ be the nonzero vectors in $\{1-s,\ldots,s-1\}^b$. Write $\mathbf h=\mathbf h_+-\mathbf h_-$ using disjoint nonnegative parts and set $D_{\mathbf h}=|Q^{\mathbf h_+}-Q^{\mathbf h_-}|$. These integers are nonzero by the distinct prime bases. For $\mathbf j-\mathbf i=\mathbf h$, the combination $Q^{\mathbf h_+}u_{\mathbf i}-Q^{\mathbf h_-}u_{\mathbf j}$ shows that their gcd divides $A D_{\mathbf h}$.

In fact
$$
 \frac{\prod_{\mathbf i\in I}u_{\mathbf i}}{\operatorname{lcm}_{\mathbf i\in I}u_{\mathbf i}}
 \quad\Bigm|\quad \prod_{\mathbf h\in E} A D_{\mathbf h}.
$$
At each prime power $p^r$ let $c$ be the number of rows divisible by it. Its contribution to the left valuation at $p$, summed over levels $r$, is $(c-1)_+$ at that level. If $c>1$, choose one of these rows. The other $c-1$ give distinct differences from it, so at least $c-1$ factors on the right are divisible by $p^r$. Summing over $r$ proves divisibility even when $p$ divides $A$ or a base.

Assign each prime to one row of maximal valuation. The total lost log weight over all rows equals the logarithm of the left side, and hence is at most
$$
 (2s)^b\left(\log A+(s-1)\sum_\ell\log Q_\ell\right).
$$
Each row weighs at least $M\sum_\ell\log Q_\ell$. Choose $s=\lfloor 2^{-b-4}M\rfloor$. For sufficiently large $M$ less than half the rows can lose half their weight or more. Sum the weighted prime columns by owner and retain the square submatrix on the remaining rows and their own columns. Each retained diagonal exceeds the sum of the other entries in its row. This gives $\gg_b M^b$ independent rows. In one dimension the positive differences alone suffice by choosing the first hit at each level.

Take $M$ a sufficiently small fixed multiple of $X$ rounded down to bound the individual costs by $X$. For the subset argument the total cost is $O_{K,b}(M^{b+1})$, so take $M$ a sufficiently small multiple of $X^{1/(b+1)}$. The same projections and interval transfer give the claim.

This strengthens the consequences of a hypothetical third-color example. The target group can grow with $b$. No upper bound contradicting these estimates is established, and neither ordinary detection nor finiteness of prime exceptions follows.
