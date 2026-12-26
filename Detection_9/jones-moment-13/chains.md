# What a long switch walk forces on the oriented smoothing

This is a proposed argument with self-review, starting from the [target](target.md) at 9886e08473f894aaa4a4941c458e15037a510631 plus Notes 08–12. The unrestricted problem is whether every oriented classical knot in $S^3$ with normalized Jones polynomial one is the unknot. Prime finiteness is also open. I obtain a geometric restriction on any sufficiently long walk of the kind in [Note 12 §§21–27](../jones-moment-12/descent.tex), including the threshold case in [the strategy note](../jones-moment-12/strategy.md). I do not assume an extra successful filling or claim a strict global object exclusion relative to Trial 26 C2 plus the Note 05 tests.

## Statements

Use ordinary reduced Khovanov homology over $\mathbb F_2$ with cohomological degree $i$, full quantum degree $j$, and the unknot in $(0,0)$. Put $z=j/2-i$, $d=j-i$ and let $h$ denote total reduced rank.

Consider any finite or infinite directed walk $K_0\to K_1\to\cdots$ of nontrivial Jones units. The switch at step $n$ is from the negative crossing of $K_n$ to the positive crossing of $K_{n+1}$. Its nonoriented smoothing $U$ is an unknot and its oriented smoothing $L_n$ has linking number zero. Set
$$
 R=\max\big(\{0\}\cup\{-z:H^{i,j}(K_0)\ne0\}\big),\quad
 S=\max\big(\{0\}\cup\{z:H^{i,j}(K_0)\ne0\}\big),\quad
 M=\max\big(\{1\}\cup\{|i|:H^{i,j}(K_0)\ne0\}\big),
 \qquad B=2\max(R,S)+2M+2.
$$
These are intrinsic to the starting homology. In particular $R,S\le\lfloor c(K_0)/3\rfloor$ by Note 12, and $M\le c(K_0)$. The following conclusions use no restriction on diagram cost unless specified.

1. At each edge with $n>R$,
   $$
   P_{n+1}-1=q^2(P_n-1),\qquad P_{L_n}=q P_n+q^{-1},
   $$
   with $P$ the reduced bigraded dimension polynomial in $x^iq^j$. Throughout the walk $h(K_n)\le h(K_0)+2R$, and the rank is constant from $K_{R+1}$ onwards. In an infinite walk the same rank thus occurs on infinitely many distinct prime units. The conclusion about rank along the walk is independent of the marked Nahm comparison.
2. At each edge with $2n>3B+6$, **at least one component of $L_n$ is an unknot**. In fact, for the other component $E$ exactly one copy has $d=0$, every other copy has $2n-B\le d\le2n+B$, and $2h(E)\le h(K_n)+1$. Also $L_n$ is nonsplit.
3. Suppose $N$ is the crossing count of the diagram exhibiting such a switch, including its distinguished crossing. Let $a$ count self-crossings of the unknotted component, $b$ the mixed crossings in $L_n$ and $e=N-1-a-b$ the self-crossings of $E$. If $E$ is nontrivial and $N<4n-2B-2$, then
   $$
    3n-\tfrac32(B+M)-\tfrac34 b\ \le\ c(E)\ \le\ e,\qquad
    a+\tfrac14 b\ \le\ N-1-3n+\tfrac32(B+M).
   $$
   In particular if $N\le3n+O(1)$, every sufficiently late edge has either two unknotted components in $L_n$, or only $O(1)$ crossings involving the unknot, with $c(E)=3n+O(1)$. In the latter case $s_{\mathbb Q}(E)=0$, $g_4(E)=O(1)$, and all its reduced classes other than a single $(0,0)$ have $i=O(1)$ and $j=2n+O(1)$. This applies to the $+3$ equality chain. The constants may depend on $K_0$ and the additive crossing allowance.

## 1. Persistent translation and the exceptional ranks

Write $P_-=P_n$, $P_+=P_{n+1}$. The two short exact sequences of Note 12 §23 arise from the same exterior. The equality of the negative crossing counts outside the distinguished crossing follows from $\operatorname{lk}L_n=0$. Let $a_-,a_+\in\{0,1\}$ be the ranks of the respective connecting maps. The entire correction in each sequence is concentrated at the shifted unknot generator and the adjacent degree at the same quantum grading. Hence
$$
 P_-=q^{-1}P_{L_n}+x^{-1}q^{-2}-a_-(1+x^{-1})q^{-2},
 \qquad P_+=qP_{L_n}+xq^2-a_+(1+x)q^2.
 \tag{1}
$$
For $|i|\ge2$ this gives exact translation of $z$ by $+1$ at every step. At $i=-1$ at most one copy is lost at $z=0$ before translation, and at $i=1$ at most one is added at $z=0$ after translation. These assertions use only (1).

**Splitting the two sequences together.** Mark the exterior four-punctured sphere with vertical slope $\infty$ for $U$, horizontal slope $0$ for $L_n$. The exterior string matching is horizontal, since $L_n$ has two components. The crossings have slopes $1,-1$ in some order. By [Kotelskiy, Lidman, Moore, Watson and Zibrowius, proof of Theorem 1.2 and Remark 4.1](https://arxiv.org/pdf/2109.14049#page=11), the reduced Khovanov multicurve has just one rational component $r_1(k)$, $k$ an even integer, and the remaining components are special at $\infty$. This uses the rank-one unknot pairing with the vertical arc and the horizontal matching. Each special component contributes zero to $U$.

The skein triangles split over the components of that same exterior multicurve, as explained in [Remark 4.1](https://arxiv.org/pdf/2109.14049#page=14). Explicitly, the one-crossing complex on the filling side is a two-term cone on the saddle between the smoothing objects. Pair by the morphism complex with a representative of the exterior which is a direct sum over curve components. The cone and its two ends are direct sums over that representative, since the saddle acts on the filling side alone. This construction works for each sign using the same exterior. Thus in every special summand the two endpoints in (1) just have the two indicated shifts of the corresponding $L_n$ summand. The two $a_\pm$ come entirely from the rational summand. In particular (1) holds again with $P_\pm,P_{L_n}$ replaced by their rational summands and the same shifted unknot terms.

The rational endpoint ranks are $|k-1|,|k+1|$ in some order. If $k=0$, the rational $L_n$ term has rank two by the parallel rational arc and figure-eight pairing, equivalently by the two-component unlink. Both endpoint ranks on that summand are one, forcing $a_-=a_+=1$. This gives the two formulas of claim 1.

If $k\ne0$ one endpoint has rank larger by two. The larger endpoint's rational term is a translate in bidegree of the reduced homology of a two-braid torus knot with odd exponent of absolute value $|k|+1\ge3$. Indeed $r_1(k)$ represents a rational tangle up to overall grading by the rational tangle calculation [in the same paper, §2.4](https://arxiv.org/pdf/2109.14049#page=8), and gluing the two integer tangles gives this two-braid. The translate has a single $z$ and its $i$-span is at least three. One can see this directly from the diagonal estimate of Note 12 §22 for the alternating two-braid diagram, where $s_A+s_B=c+2$. Its reduced Euler polynomial has half-quantum span equal to the crossing count by the reduced alternating span theorem. On a single diagonal this span equals the homological span.

When the larger endpoint is positive, $(a_-,a_+)=(1,0)$, and (1) on the rational terms reads $P_+^{\rm rat}-q^2P_-^{\rm rat}=1+xq^2$. Thus the positive rational diagonal contains $(0,0)$. When the larger endpoint is negative, $(a_-,a_+)=(0,1)$ gives $P_-^{\rm rat}-q^{-2}P_+^{\rm rat}=1+x^{-1}q^{-2}$. In both cases the larger endpoint has **a class with $|i|\ge2$ and $z=0$**, since three consecutive degrees $-1,0,1$ span only two. Translation in those persistent degrees places its index at most $R$. Thus an increase can only end at an index $\le R$, and a decrease can only start at an index $\le R$. This proves claim 1. Each edge has prime endpoints by the unknot surgery argument in Note 12 §§19–20. Eventual distinctness follows from the grading shift once the noncentral part is separated below, since the reduced rank exceeds one by unknot detection.

## 2. The link splitting calculation

At index $n>R$ all copies with $i\ne0$ have $|i|\le M$ and
$$
 n-R\le z\le n+S.
$$
Indeed a birth in degree one requires $a_+=0$ and so occurs only at a rank increase, necessarily by index $R$. In degree zero, for every $j\ne0$ the unit Euler identity requires a companion in some nonzero $i$ at the same $j$. For $2n>3B+6$ this gives one central copy $(0,0)$ and all other $j$ in $[2n-B+2,2n+B-2]$. For the latter copies $d=j-i$ is in the same interval, by $d=2z+i$ at $i\ne0$ and the companion argument at $i=0$.

Now pass to **unreduced** mod-two homology. This multiplies the dimension polynomial by $q+q^{-1}$ for any based link. In the cube the sum of formal derivatives in the circle variables commutes with the differential in characteristic two and anticommutes with marked multiplication up to the identity. This splits off the image of marked multiplication with an isomorphic quotient shifted by two, as in [the project's Whitehead rank proof](../../Detection_1/JVP_escape.tex). Therefore the second equation of claim 1 gives the following unreduced $d$-distribution of $L_n$.

* There are four central copies at $-2,0,0,2$.
* All other levels lie in $I=[2n-B,2n+B]$.

The [Batson–Seed splitting spectral sequence](https://arxiv.org/pdf/1303.6240#page=18) for weights $0,1$ has differential increasing $\ell=i-j=-d$ by one. Its total homology is the unreduced homology of the split components, with zero shift because the linking number is zero. There is no way to cancel any of the four central copies on any page, as none has a neighbor at distance one. Consequently the split homology has exactly these copies near zero and all its other levels still in $I$.

Write $X,Y$ for the multisets of **reduced** $d$-levels of the separate knots. The unreduced split multiset is the sum
$$
 X+Y+\{-2,0,0,2\}
$$
with multiplicities. A sum $r\in X+Y$ contributing at any central level must be zero, since $r-2,r,r+2$ must all be present and $I$ starts above 4. Exactly one pair $(x_0,y_0)$ sums to zero. All other pair sums lie in $I$. If $x\ne x_0$ and $y\ne y_0$ were further copies, then $x+y=(x+y_0)+(x_0+y)$ would be at least $2(2n-B)>2n+B$. Thus one of $X,Y$ has cardinality one. By [Kronheimer–Mrowka, Corollary 1.3 and Proposition 1.4](https://arxiv.org/pdf/1005.4346#page=2) and universal coefficients this component is an unknot, whose only level is zero. The remaining component $E$ has the stated levels. Rank comparison gives $4h(E)\le 2h(L_n)=2(h(K_n)+1)$.

Finally $L_n$ is nonsplit. Its double cover is the longitudinal surgery on the knot given by the unknot filling. That knot is nontrivial by Note 12 §19. A split $L_n$ would give an $S^1\times S^2$ summand, and longitudinal surgery on a nontrivial knot in $S^3$ cannot have such a summand by [Gabai's irreducibility theorem as stated in Gordon, Corollary 6.6](https://arxiv.org/pdf/math/9704223#page=21).

## 3. The crossing allowance in the one-unknot case

First there is a useful filtered version of the above comparison for this diagram,
$$
                 |i|\le M+b/2\qquad\text{on }\widetilde{Kh}(E).
 \tag{2}
$$
Choose the smaller set of switches making one component entirely over the other. Its size $r$ is at most $b/2$. Work with the unreduced weighted complex. In characteristic two with weights $0,1$ the crossing isomorphism of [Batson–Seed, Proposition 2.3 and §4.2](https://arxiv.org/pdf/1303.6240#page=27) identifies the underlying labelled smoothings with the corresponding resolution bits flipped. The writhe before and after all switches agrees since the linking number starts and ends at zero and the self-crossings are unchanged. Thus $d$ is unchanged and $i$ changes on each generator by at most $r$. So the full quantum filtrations $j=i+d$ differ by at most $r$ on chains and hence on homology, in either direction. More explicitly the filtrations are by upper bounds on $j$, and the level of a nonzero class is the least bound achieved by a representing cycle. The chain identifications increase this bound by at most $r$, as do their inverses.

For fixed $d$, the associated graded of the original homology in this filtration is a subquotient of ordinary $Kh(L_n)$, supported at $|j-d|\le M$. On the split side [filtered Reidemeister invariance, Proposition 3.2](https://arxiv.org/pdf/1303.6240#page=13) identifies the filtered homology with that of separated diagrams, where the backward differential vanishes. Hence all $|j-d|$ on split homology are at most $M+r$. Taking off the two unknot grading factors does not change $i$, proving (2).

Make the same $r$ mixed switches in the nonoriented smoothing $U$. The result is a band sum of the split pair $E$ and the unknot. It is concordant to $E$ up to reversal by [Miyazaki's band theorem, recalled by Zemke](https://annals.math.princeton.edu/wp-content/uploads/annals-v190-n3-p05-s.pdf#page=4). The two components may be oriented to make the band oriented. Resolving one crossing change by two oriented saddles costs genus one, so $2g_4(E)\le 2r\le b$. Also $2g_4(E)\le e$ by the diagrammatic Seifert surface. Write $s=s_{\mathbb Q}(E)$. By [Rasmussen, Theorem 1 and §3](https://arxiv.org/pdf/math/0402131#page=6),
$$
  |s|\le\min(b,e)\le (N-1)/2,
$$
and rational unreduced homology has classes at $(0,s\pm1)$ by the two survivors of Lee's spectral sequence. Their bidegrees occur over $\mathbb F_2$ by universal coefficients. Unreduced $d$-levels of $E$ consist of $-1,1$ and levels at least $2n-B-1$. Under $N<4n-2B-2$ we have $|s|<2n-B-1$. In particular $s-1$ is a low level and therefore $s\in\{0,2\}$. The value $s=2$ is excluded because level 3 is absent. Thus $s=0$ and the unique reduced copy at level zero occurs at $(0,0)$.

For any diagram of $E$ with $p,m$ positive and negative crossings and $s_A$ all-$A$ circles, this central class forces
$$
                  p-s_A+1\le 2m .
$$
Indeed $i=0$ uses exactly $m$ one-resolutions, with at most $s_A+m$ circles. Hence $j=p-m+u\ge p-2m-s_A+1$ there. Apply the general reduced diagonal estimate of Note 12 §22 and take a minimum diagram, giving
$$
               2z\le p-s_A+1\le\min(p,2m)\le 2c(E)/3 .
$$
Since $E$ is nontrivial, it has some further copy. For that copy
$$
            2n-B\le d=2z+i\le 2c(E)/3+M+b/2
$$
by (2). Substituting $c(E)\le N-1-a-b$ gives both inequalities of claim 3. This proof only needs the ordinary central class of $E$, with no assumption that $E$ is a unit.

## Status and checks

These implications are uniform for finite walks as well. The displayed threshold uses only the initial bigraded homology. For a walk all of whose oriented smoothings have two nontrivial components, it bounds the length by $\lfloor(3B+6)/2\rfloor+1$. The rank argument uses the actual tangle summands. Pure numerical persistence would permit infinitely many births in degree one. The splitting argument uses the grading $j-i$ with full $j$. In contrast, the [marked Floer input](../../Detection_5/marked-grading.md) uses half-quantum grading in its $M-A$ comparison, so that width would grow at rate one per step, compatible with a crossing cost of three.

The remaining cases include nonsplit links of two unknots and, at the threshold crossing allowance, the one-unknot case with boundedly many crossings involving that component. I have no argument excluding these cases. The argument leaves open a bound on the length of all walks, a terminal prime allowing three extra crossings, and global detection or finiteness. An arbitrary knot with trivial Jones polynomial need not come equipped with even one such crossing. The results concern the consequences if a chain starts.

One possible continuation is to put the other component in the solid torus complementary to the unknotted one. A direct rank estimate from ordinary to annular Khovanov homology would need further input. [Yang, Theorem 1.2](https://arxiv.org/abs/2109.02036) gives a spectral sequence from the annular homology to the reduced homology of the augmented link, hence only a lower bound on annular rank from the rank here. If both components are unknotted, the local band giving $U$ also produces a theta graph with all three constituent cycles unknotted by taking the two exterior strings and the shared band core. Such constituent unknotting alone does not establish planarity.
