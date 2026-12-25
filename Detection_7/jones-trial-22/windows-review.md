# Moving windows and the surgery hypothesis

**Verdict.** I checked [windows.md](windows.md) against the definitions in [the question](CONJECTURE.md) and the baseline in [STATE.json](STATE.json), starting with the proposed argument. Its inequalities and limit hold. The coefficient five still needs an extra comparison. Below I rederive it using only the jump and rank parts of that assumption. I also find a homological obstruction to supplying the hypothesis of [surgery.md](surgery.md). Both detection and finiteness of the oriented prime exceptions remain open.

## Windows

Any factor of a unit is a unit. Indeed the only Laurent units are signed monomials, and the values of $V,V'$ at one fix both sign and exponent. The derivative vanishes because differentiation of the oriented skein relation at one makes it invariant under crossing changes on knots. Appending a unit of crossing number at most $b$ to a nonunit prime adds exactly its number of distinct oriented prime types. This proves $D(b)\le F_b(K)$ for every allowed reference, uniformly even if the reference varies with $b$.

The trefoil cubic $1+t^2-t^3$ is primitive with neither possible rational root. Inverting $t$ preserves its irreducibility. Unique factorization then gives exactly one nonunit prime $H$ in every mate, with $V_H=V_T$. Thus $\omega(H\#U)-1=\omega(U)$, and [Lackenby, Theorem 1.1](https://arxiv.org/pdf/0805.4706#page=1) applied to the prime factors bounds $c(U)$ by $152(b+3)-3$. Only subadditivity is needed to put the unit pieces back together. Since $D(b)$ tends to $q$ by taking finite lists, $D(b)\le M(b)\le F_b(T)\le q$ proves the asserted limit even for $q=\infty$. The distinction between one prime type and one prime factor matters for a general reference.

For an irreducible reference with $c=S$, a strict excess over $D(b)$ would give $c(U)>b$ and $c(H)\ge S(H)=c(K)$. This witnesses strict subadditivity for that very sum. For the additive cost $J+w$ the same reasoning leaves exactly the multiset budget asserted in the note. Finiteness there concerns the range of the integer statistic. No finiteness of the underlying family follows from a bound on the number of factors.

## Rechecking the gradings

Over $\mathbb F_2$ mark the sum along the marked circles. In the reduced cube the marked circle has one fixed label, and the remaining labels and crossing choices are independent on the two sides. The multiplication or comultiplication at that circle acts as on the corresponding reduced side. This identifies the sum complex with the tensor product up to overall shifts, so Künneth adds both spans. Mirror duality negates both degrees up to shifts and preserves these spans.

In a state with $k$ one-resolutions and $s$ circles the full reduced quantum degree $2j$ ranges from $k-(s-1)$ to $k+s-1$ up to the same diagram shift. The bounds $s\le a+k$ and $s\le b+c-k$ give $2J\le c+a+b-2$. The [quasi-tree grading calculation, Theorem 3.4 and Corollary 3.1](https://www.math.csi.cuny.edu/~ikofman/dkh_agt.pdf#page=6) identifies $j-i$ with quasi-tree genus up to sign and an overall shift. Their quantum index corresponds to our $2j$. The relevant fact is confinement to an interval of length $g$, stronger than just a count of occupied indices. The integral deformation retract survives tensoring with $\mathbb F_2$. Hence $w\le g$ on the same diagram and $J+w\le c$ for a minimal diagram.

By [Kronheimer–Mrowka](https://arxiv.org/abs/1005.4346) and universal coefficients the reduced rank exceeds one for a nontrivial knot. Setting $H=0$ in [Lewark–Zibrowius, Theorem 3.16](https://arxiv.org/pdf/2208.13612#page=18) gives a singleton of $i=0$ and pairs of increments $(1,r)$ in $(i,j)$ with $r>0$. Thus $J\ge1$. If $w=0$, each row has a single sign and its Euler coefficient has absolute value its rank. A unit would have rank one. Hence $w\ge1$ for any nontrivial unit. The Euler polynomial gives $J\ge S$ for all knots. Summing over prime factors now gives the unconditional coefficient two and the stated total prime count using Laurent factor multiplicity.

### A shorter check of the conditional coefficient

Assume only the following from [Trial 14, Section 1](../../Detection_5/jones-widths.tex). On the $h$ reduced mirror generators the square-zero matrix $N$ has entries $W^e$ of jumps $\Delta i\ge3$ odd and $\Delta j=\Delta i-1+e$, $e\ge0$. Its homology ranks over $\mathbb F_2(W)$ and at $W=0$ are respectively $1$ and $R=\dim\widehat{HFK}$. We need no identification of the gradings of its mod-$W$ connecting map.

For a nontrivial unit $R>3$. Indeed [genus detection](https://arxiv.org/abs/math/0311496) and conjugation give occupied levels $\pm g_K$ with $g_K>0$. The Euler polynomial $\Delta$ has value one at one, so $R$ is odd. At rank three there would be one generator on each of $\pm g_K,0$, with the two extreme signs equal. This gives $\Delta''(1)=\pm2g_K^2$, whereas $V''(1)=-3\Delta''(1)=0$ by the skein derivative identity in Trial 14. Thus $N$ must have a positive power entry, forcing $J\ge3$.

It suffices to exclude $(J,w)=(3,1)$. Name the four consecutive rows $A,B,C,D$ and use subscripts $0,1$ for $j-i$ measured from its minimum. Give weight $+1$ to $A_1,D_0$, weight $-1$ to $B_1,C_0$ and zero elsewhere. The only possible constant arrows of $N$ are $A_1\to C_0,B_1\to D_0$, each of total weight zero. The only possible positive powers are $A_s\to D_s$ of exponent one, each of weight one. Every Bar–Natan pair has weight at most zero, since the only partners of $A_1,D_0$ are respectively $B_1,C_0$.

Set $k=(h-1)/2$. Choose $k$ independent columns of $N$ over the fraction field. Their coordinate subspace meets the kernel trivially, so the image, contained in the kernel, projects injectively onto the complementary coordinates. Choose $k$ rows there giving a nonsingular minor. Each nonzero determinant term is a disjoint matching leaving one singleton. Its $W$-exponent is the total weight of all generators minus that singleton's weight. Both this singleton and the Bar–Natan singleton have even $i$ by the Euler sum at one. Positive vertices have a common $i$ parity opposite to the negative vertices, so the two singleton weights differ by at most one. The total weight is at most the Bar–Natan singleton weight. Thus the minor has order at most one in $W$.

Its rank at zero is at least $k-1$, since a rank loss of two would force divisibility by $W^2$ by constant column operations. Hence $R\le h-2(k-1)=3$, a contradiction. This suffices for $J+w\ge5$ under the stated assumptions, independently of the stronger inherited exclusion at $J=3$.

## A preliminary obstruction to the surgery strategy

Put $h(Y)=|H_1(Y;\mathbb Z)|$, with value zero for infinite first homology. Every $r$-move in [A](a.md) preserves $h$ modulo $r$ up to sign. Indeed the common exterior $X$ has $b_1\ge1$ by Euler characteristic. Filling along $\alpha$ quotients first homology by the image of $\alpha$. For $b_1>1$ both orders are zero. For $b_1=1$ write $H_1(X)=\mathbb Z\oplus T$ with $T$ finite and let $f$ be projection of the boundary classes onto the free coordinate. The order is $|T|\,|f(\alpha)|$, including the case $f(\alpha)=0$. The two slopes agree up to sign modulo $r$. This proves the assertion through arbitrary intermediate manifolds and orientation changes.

Consequently the description required in [surgery.md](surgery.md) forces
$$
 h(Y_d(K))\equiv\pm d\pmod r,
$$
since surgery on a knot in $S^3$ of reduced slope $n/(sr)$ has homology of order $|n|$. As $2d\equiv\pm1$ and $r\ge5$, **every integral homology sphere fails this test**. In particular it fails for the unknot and every knot with $\Delta=1$ at every admissible level.

More generally, for determinant-one knots the order is a square. By [Fox's formula](https://www.mi.uni-koeln.de/~stfriedl/papers/survey_twialex_050209.pdf#page=27) it is the absolute product of symmetric Alexander evaluations on the $d$th roots. No evaluation vanishes for prime-power $d$ since the corresponding nontrivial cyclotomic factors have value $p$ at one. The factors at $1$ and $-1$ when present have absolute value one. Pair the other roots with their inverses. Each pair has equal evaluations, and the product of one evaluation per pair is a Galois-invariant algebraic integer.

Thus one of $2,-2$ must be a square modulo $r$ since $\{\pm d\}=\{\pm2^{-1}\}$. By the supplementary laws of quadratic reciprocity, $2$ is a square at primes $1,7\bmod8$ and $-2$ at primes $1,3\bmod8$. Roots lift to odd prime powers and one sign must work simultaneously. This excludes all levels having a prime divisor $5\bmod8$ and all having both a prime divisor $3\bmod8$ and another $7\bmod8$. Passing this square test only checks the residue classes available to a square.

The actual order test can vary even inside one exact Jones fiber. Use [B's computed knots](b.md) at $d=3,r=7$. The two nontrivial cube roots give $u=-3$, so $\Delta_L=-17$ there and $\Delta_R=1$. Hence
$$
 h(Y_3(L\#L))=17^4\equiv4\equiv-3\pmod7,\qquad
 h(Y_3(R\#R))=1.
$$
These determinant-one knots have identical nonconstant Jones polynomial $P^2$. This example distinguishes passing the order test from failing it. It does not construct a surgery description or show any freedom at $V=1$.

## Recommendation

Changing reference alone leaves a lower bound by the very quantity whose boundedness is in question. [B](b.md) explains why universal polynomial identities in colors miss a condition special to actual units. [C](c.md) requires independent successful choices and rules out the proposed one-slot unknot versus composite construction. Neither supplies such choices from one unit. [A](a.md) can constrain a single cover, but the special surgery hypothesis cannot be automatic even for all determinant-one knots other than the unknot. Before trying to force low-complexity descriptions, test the homology residue first. A route that also treats $\Delta=1$ must use a different description or an independent exclusion of that case. No argument here excludes a nontrivial unit with $\Delta=1$ or bounds $q$.
