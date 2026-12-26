# A local test for shortening a Jones unit

Local research note, round 37. The baseline is Jones-Vassiliev-Polynomial at 86ed3865ded031693776f7a9decb3c9e98f73b95 and the prototype through [round 36](../jones-strategy-36/README.md). Detection for all classical knots remains open.

## Two simpler diagrams

Let $D$ be a classical knot diagram with $V_D=1$, normalized by $V_U=1$. A circle in the projection sphere, transverse to four regular points of $D$, cuts it into two marked tangles $X,Y$ with $s,t\ge 2$ crossings. Write $n=s+t$. We keep the four boundary points fixed. There are three pairings of them. For a planar pairing take its crossing-free model. For the diagonal pairing take either single crossing. Denote the chosen models by $X_0,Y_0$ and write $XY$ for the original gluing.

**Proposition.** Suppose

$$
V_{X_0Y}=V_{XY_0}=1 .
$$

One can identify a side and two specific auxiliary knot diagrams, each with fewer than $n$ crossings and Jones polynomial one, with the following property. If both auxiliary knots are trivial, the identified side can be replaced by its model by isotopy relative to the boundary. This shortens $D$ without changing the knot. Otherwise one of the auxiliary knots is a smaller nontrivial Jones unit.

In particular, in a least-crossing diagram among all nontrivial Jones units the two displayed equalities cannot hold together at any such circle for any choice of models. The minimality here is among *all* nontrivial units. A minimal diagram of a later unit would still allow the second outcome.

### Proof

The two pairings of $X$ and $Y$ are different since their union is a single circle. Consequently all four gluings are knots and at most one model has a crossing. Thus $X_0Y_0$ is an unknot.

Use the two crossing-free tangles as the bracket basis over $\mathbb Q(A)$. Align the bases at the boundary. With one circle valued at one, the pairing matrix is

$$
G=\begin{pmatrix}\delta&1\\1&\delta\end{pmatrix},
\qquad \delta=-A^2-A^{-2}.
$$

Orient $D$ and orient each model by the same endpoint data as its original. Every gluing inherits these local orientations. Write $u(T)=(-A^3)^{-w(T)}[T]$, where $[T]$ is its two-entry bracket column and $w(T)$ counts the signed crossings in that disk. Writhe adds across the cut. With $t_{\rm Jones}=A^{-4}$ the four Jones values form the matrix

$$
\begin{pmatrix}1&1\\1&1\end{pmatrix}
=[u(X)\ \ u(X_0)]^{\mathsf T} G [u(Y)\ \ u(Y_0)] .
$$

Since $\det G=\delta^2-1\ne0$, at least one pair of columns is proportional. Its proportionality constant is one by pairing with the opposite model. Choose that side $T$, with model $T_0$. In particular $[T]$ and $[T_0]$ differ by a framing monomial.

For each of the two endpoint pairings different from that of $T$, cap $T$ with the simplest drawing of that pairing. Use either sign if a crossing is needed. Each closure is a knot. Each uses at most $\#T+1\le n-1$ crossings, where $\#T$ is the crossing count on the chosen side. With $T_0$ in place of $T$ the same closure has at most one crossing, hence is an unknot. Therefore the bracket of each auxiliary closure is a signed monomial. Reorienting for the new closure can change the writhe correction, but its normalized Jones polynomial is still a signed monomial. The identities $V(1)=1$ and $V'(1)=0$ for knots force it to be one.

If both auxiliary knots are unknots, the tangle $T$ admits two different unknotting closures. It is rational by [Nogueira and Salgueiro, Theorem 4.5 and Remark 4.6](https://arxiv.org/pdf/2110.15645#page=13). Here rational means a pair of simultaneously boundary-parallel arcs with a specified marking. The projective bracket determines a marked rational tangle since its specialization recovers the rational slope, including infinity. See [Sikora, Sections 6–7](https://doi.org/10.4153/S0008414X23000755). Thus $T$ is isotopic to $T_0$ relative to its boundary. Replacing it saves $\#T-\#T_0\ge1$ crossings. This proves the proposition.

## A restriction on disjoint replacements

There is a version in which neither proposed replacement has to be a simple model. Keep $V_{XY}=1$ and take $2\le s\le t$. Suppose

1. $X'$ has fewer than $s$ crossings, keeps the endpoint pairing of $X$, and has the same two bracket coordinates up to a common signed monomial.
2. $Y'$ has fewer than $t$ crossings, keeps the endpoint pairing of $Y$, and satisfies $V_{XY'}=1$.

**Claim.** Either the diagram $XY$ can be shortened without changing the knot or there is a nontrivial unit of fewer than $n$ crossings. No isotopy assumption on either proposed replacement is needed.

**Proof.** The diagrams $X'Y$ and $X'Y'$ are both smaller units by hypothesis 1 and the monomial argument. If either is nontrivial we are done. If both are unknots and $Y'$ is isotopic to $Y$ relative to the boundary, we can perform that replacement. Otherwise $X'$ has two distinct unknotting closures so is rational by the same two-closure theorem.

A canonical rational diagram of $X'$ has $r\le s-1$ crossings by [Kauffman and Lambropoulou, Corollary 5](https://arxiv.org/pdf/math/0311499#page=33). When $r>0$, undo the boundary twists and rotations in its construction until one crossing remains, at a cost of $r-1$ added crossings. Apply exactly the same invertible operations to $X$. The two new brackets are still proportional by a signed monomial and their endpoint pairings still agree. Each of the two planar caps now gives a unit on the transformed $X$ with at most $s+r-1<n$ crossings. When $r=0$ use the two caps of the proposition directly, at cost at most $s+1<n$. In either case a nontrivial cap gives descent. If both caps are unknots, the same rationality and slope argument, followed by the inverse boundary operations, shows $X$ is isotopic to $X'$ relative to the boundary. This proves the claim.

**Consequence.** In a least-crossing nontrivial Jones unit, two disjoint disks meeting the diagram in four points each cannot both admit strictly cheaper diagrams preserving their respective endpoint pairings and bracket vectors up to signed monomials. To see this, take the smaller disk by crossing count as $X$. Its complement $Y$ includes the second disk, and changing just that disk supplies $Y'$. A disk containing only one crossing cannot give a strict saving of this kind unless the crossing is already removable. Indeed, two different strands crossing once have diagonal pairing, while a self-crossing with no other crossings in the disk is a curl.

The argument is related to the bounded rational recognition in [Sikora, Proposition 25 in the preprint](https://arxiv.org/pdf/2005.08162#page=18) and the two planar caps in [round 12](../../Detection_9/jones-moment-12/joint.md). Here the two cheaper substitutions supply the two unknotting closures that force rationality in the first place.

## How an asymptotic result distinguishes the two outcomes

For a knot $J$ use the $1/m$ surgery from [Trial 24, classical traces](../../Detection_7/jones-trial-24/unity.md#what-happens-when-all-colors-equal-one), $m\ge1$. Let $\tau$ be the trace of the surgery core in the coordinate ring over $\mathbb Q$ of the $SL_2$ representation scheme of the filled group. Define

$$
r_m(J)=\dim_{\mathbb Q}\operatorname{span}\{1,\tau,\ldots,\tau^m\}.
$$

Then $r_m(U)=1$ and $r_m(J)=m+1$ for every nontrivial knot. For the unknot the filled group is trivial. For a nontrivial knot, [Zentner, Theorem 7.1](https://arxiv.org/pdf/1605.08530#page=53) supplies an essential circle in the meridian-longitude angle cylinder. It lies in $0<\alpha<\pi$ as explained in Trial 24. The function $\exp(i(\alpha+m\beta))$ has absolute degree at least $m$ on it. At the preimages of one the representations extend over the filling, with distinct core traces $2\cos\beta$ different from two. Indeed equal traces would give equal angles $\beta$ up to sign modulo $2\pi$, and the same sign then relates the two meridian angles. The negative sign is impossible in the interior. Adding the trivial representation gives at least $m+1$ distinct values. Evaluation and the Vandermonde determinant prove independence, even without passing to a reduced ring.

Thus for each auxiliary knot a *single* polynomial relation of degree at most $m$ in $\tau$, with nonzero rational coefficient vector, certifies triviality. The two values of $m$ may be different. One can check such a relation in a polynomial ideal obtained from Wirtinger matrices of determinant one and the filling equation $\mu\lambda^m=I$. In fact $m=1$ suffices in principle. This test uses extra information about the knot group. The Jones hypotheses above do not imply the required relations by any argument here.

## Scope

[Note 2](../../Detection_7/jones-moment-02/README.md) bounds the joint frequency of a prescribed polynomial and an almost minimal crossing count on each shadow. One exceptional assignment costs $2^{-n}$ in the uniform measure, far below that bound. Its geometric shortcut lemma can shorten individual overpasses when its prescribed signs occur.

Here the exact unit equation at the fourth gluing, $XY$, is what makes the matrix singular. The other three entries alone do not force this. The missing step is existence. Some projections have no circle as above, and on a projection admitting one there is no proof that both simpler diagrams are units. A six-point cut has bracket space of dimension five. A singular two-by-two pairing there does not imply either pair of vectors is dependent. Merely replacing four endpoints by six in this proof would be invalid.

For a concrete obstruction, close the three-strand braid shadow $(\sigma_1\sigma_2)^h$ for $h\ge4$ coprime to three. This is one component. Number its $2h$ vertices cyclically. The four neighbors of $i$ are $i\pm1,i\pm2$, by following the two strands at each crossing. Color the vertices by the side of a proposed cut. If there are two changes of color around the cycle and each side contains at least two vertices, four more edges of distance two cross the cut. If there are four changes, at least two distance-two edges cross, since otherwise the colors would be two-periodic. With at least six changes the cycle edges alone suffice. Thus the required four-point cut does not exist. Descending assignments give unknots on all these shadows, so exact unity alone cannot force a suitable circle on the given presentation.

This note records a local implication. It makes no claim of literature priority. The principal proof and the surgery calculation received independent model checks, without formal verification or external peer review.
