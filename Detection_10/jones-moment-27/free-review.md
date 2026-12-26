# Two-string insertions for the cyclic construction

I checked the multiplicity step in [cycle.md](cycle.md) against
[synth.md](synth.md) and [synth.py](synth.py), starting from
Jones-Vassiliev-Polynomial 86ed3865ded031693776f7a9decb3c9e98f73b95
and local notes through 26. The four measurements work. Here is a shorter
independent construction for the cycle, followed by the check of the
original argument.

## A direct binary construction

For every $m\ge 0$ there are $2^m$ two-string tangles with at most $15m$
crossings, through matching in order, no closed components and unknot
cap closure. Their normalized through coefficients are pairwise distinct
even at $t=3/2$. The orientations are up on the left and down on the
right. Normalize by dividing the bracket by $(-A^3)^{\mathrm{wr}}$
using those orientations, with $\sigma_j=A I + A^{-1}e_j$ and
$t=A^{-4}$. Write $I,E$ for the through and cup-cap matchings.

Start with $T=I$. Set $D=(\sigma_1\sigma_2)^3$ in four strands and
$H=\sigma_3D\sigma_3^{-1}$. For $i=0,1$ form $F_i(T)$ by joining
positions 2 and 3 to each other at both ends of
$$
            H\,(I_1\otimes T\otimes I_1)\,D^i\,\sigma_3 ,
$$
where $I_1$ is one idle strand and the rightmost factor is at the bottom.
The endpoint matching is that of the partial closure of $\sigma_3$,
which is the identity with one curl. The diagram adds $9+6i$ crossings.

On closing the two surviving ends at each level we have nested caps.
The braid $D$ twists about a curve separating three points from the
fourth on the four-punctured sphere. Its twist is trivial for unframed
punctures, since the complementary disk contains just one puncture
and a full rotation of that disk can be untwisted fixing its center.
This applies to any conjugate as well. To see why the mapping class
suffices, move the cap ball along the braid in a spherical collar.
The final boundary map is isotopic to the identity fixing the marked
points, so the resulting cap system is isotopic to the original one
relative to the boundary. Indeed the boundary isotopy extends radially
over the ball and the residual homeomorphism fixing its boundary is
isotopic to the identity by the Alexander trick. Thus in a collar of the
upper caps we can therefore erase $H$, and in the lower collar we
erase $\sigma_3^{-1}D^i\sigma_3$ after writing the lower braid as
$\sigma_3(\sigma_3^{-1}D^i\sigma_3)$. In the remaining closure the
upper inner cap joins the two top ends of $T$. The two lower ends
are joined by a single outside arc with one curl. Thus capping $F_i(T)$
gives the cap closure of $T$. In particular every step preserves the
unknot cap, which also precludes a local knot.

The four orientations above the lowermost crossing are $(+,+,-,-)$
with $+$ upward. This induces exactly the chosen orientations on $T$.
The crossing $\sigma_3$ contributes $+1$. A full twist on three
mixed strands contributes $2(1-1-1)=-2$. This holds for $H$ as well
because its two conjugating crossings cancel and the twisted triple
is again mixed. Hence
$$
     \operatorname{wr} F_i(T)=\operatorname{wr} T+1-2(1+i).
$$

Put $z=A^{-2}$, $x=t^{-1}$, $d=-z-z^{-1}$, $s=d^2$, $\lambda=x^3$.
If the normalized through coefficient of $T$ is $a$, its normalized
bracket is $aI+(1-a)E/d$ by the unknot cap. I get the following
polynomial recursion for the through coefficient of $F_i(T)$,
$$
 \boxed{\quad a'=1-m_0+m_i a,\qquad
 m_0=(1-x)(1+x^2),\qquad m_1=m_0(1-x+x^3).\quad}
$$

To verify the recursion, use column basis vectors $b_1,b_2,b_3$ for
the four-strand states with one cup in adjacent positions and two
continuing strands. Discard states with fewer through strands since
these cannot contribute to a through coefficient. Stacking gives
$e_j=b_j b_j^tG$ where $G$ has diagonal $d$, adjacent entries $1$
and other entries zero. Write $w=b_2^tG$, $g=I+z e_3$, $v=g b_2$.
Then $g^{-1}=I+z^{-1}e_3$ and $wv=d+z=-1/z$. The normalized
matrix of $D$ is
$$
 M=A^6(\sigma_1\sigma_2)^3
   =\lambda\big((I+z e_1)(I+z e_2)\big)^3
   =I+(\lambda-1)P,\qquad
 P=p b_3^t,\qquad p=(1,-d,s-1)^t/(s-1).
$$
The last equality follows by multiplying the three-by-three matrices.
The normalized matrix of $H$ is $N=gMg^{-1}$.
The end crossing gives the factor $A/(-A^3)=-z$, so partial
closure reads
$$
     a'=-z\,w N\big(aI+(1-a)b_2w/d\big) M^i v.
$$
Since $wp=0$, we have $wM^i=w$. Also $Nv=v$ and $Pv=zp$.
With $\kappa=b_3^tGp=d(s-2)/(s-1)$ and
$j=b_3^tg^{-1}p=1+\kappa/z=-t^{-2}/(s-1)$, one has
$wgp=z\kappa$ and $b_3^tg^{-1}b_2=z^{-1}$. Therefore the two
endpoint values of this affine function of $a$ are
$$
 a'(0)=wNb_2/d=1+(\lambda-1)\kappa/d,\qquad
 a'(1)=-z\,wNM^iv=1-i z^3\kappa j(\lambda-1)^2.
$$
Now $(1-\lambda)\kappa/d=(1-x)(1+x^2)$ and
$z^3dj(1-\lambda)=x-x^3$. This proves the recursion over the
rational function field and gives integral polynomials starting at
$a=1$.

At $t=3/2$ the slopes are $m_0=13/27$ and $m_1=221/729$,
both strictly between zero and one half. The two affine maps have
fixed points $1$ and $l=(1-m_0)/(1-m_1)<1$. They preserve $[l,1]$
and take it to disjoint intervals adjacent to opposite endpoints
because their slopes sum to less than one. The last applied map is
therefore determined by the value. Inverting successively recovers
every bit for words of fixed length $m$, proving the count.

The fixed stack in [cycle.md](cycle.md) simply multiplies this variable
coefficient by a fixed nonzero Laurent polynomial. Indeed its normalized
through coefficient is $1$ at $A=1$ by the swap rule and the cap
normalization, as in [Note 11](../../Detection_9/jones-moment-11/approximation.tex#L710).
Thus all $2^m$ products are distinct as polynomials. This deduction
only needs a nonzero multiplier as a polynomial. No special evaluation
of the fixed stack at $3/2$ is required. The variable ball need not
itself be prime when the stack already contains the three fixed
prime slots. These balls are intended for the cycle, whose own blocks
enforce the finite tests. No such high-order agreement is asserted
for the variable balls alone.

As an arithmetic check I evaluated the cup matrices directly with
rational $z$ equal to $11/10,10/9,7/5,1/2,1,3/2,2$. I checked
the three columns of $M$, then the affine formula for $a=0,1,-19/21$
and each $i$. At each of the first two parameters I also iterated the
matrix contraction to depth ten from $1$ and found 1,024 distinct
values. The general conclusion follows from the disjoint intervals.

## Review of the four original measurements

Here restore the letters $X=D^4$, $Y=\sigma_3X\sigma_3^{-1}$ of
[synth.md](synth.md), and put $\lambda=t^{-12}$. Their normalized
matrices are $M_X=I+(\lambda-1)P$ and $M_Y=I+(\lambda-1)Q$ with
$Q=gPg^{-1}$. The same nested-cap argument removes the entire pure
braid $h$ from the capped diagram of $B_h$. Each positive $X,Y$
has writhe $-8$ in the orientations above, each inverse has writhe
$+8$, and the final crossing has writhe $+1$. Thus the commutator
words in the proof have exactly the single curl correction. Equivalently
all pairwise crossing counts vanish on a pure braid commutator, so
arbitrary reorientations give the same correction.

Put $f=1+z\kappa=-t^2/(s-1)$, $j=1+\kappa/z=-t^{-2}/(s-1)$,
$R=fj=(s-1)^{-2}$ and $r=gp-fp$. On $L=\langle p,r\rangle$,
$P=\operatorname{diag}(1,0)$ and $Q=(f,1)^t(j,1-R)$.
The restrictions of $b_3^t,b_3^tg^{-1}$ have determinant $1-R$
on this basis. Hence their common kernel is a complementary fixed
line. A change from the $Q$ eigenbasis to the $P$ eigenbasis is
$$
 T=\begin{pmatrix} f&1-R\\1&-j\end{pmatrix},
 \qquad T^{-1}=\begin{pmatrix}j&1-R\\1&-f\end{pmatrix}.
$$
All entries have degrees at infinity in $[-3,1]$ in $t$.

For a cyclically reduced word with both letters, cyclically rotate
to complete the alternating runs of exponents $m_1,\ldots,m_k$.
The trace expands as a cyclic product of diagonal choices and basis
changes, with one basis change per run. Choosing the larger degree
of $1,\lambda^{m_i}$ in each run gives the unique highest term.
Changing $c$ choices loses at least $12c$ in diagonal degree and
gains at most $8c$ from the at most $2c$ changed transitions.
The winning transitions contribute at least $-3k$. Subtracting the
determinant degree $-12\sum m_i$ from twice the trace degree gives
at least $12\sum |m_i|-6k>0$. A scalar has constant ratio four.
Single powers are visibly nonscalar, and conjugation preserves
scalarity. This proves projective freeness.

The restriction of $w$ to $L$ is $w_L=(0,z\kappa)$. Projection of
$v$ along the fixed line gives $\eta=(z,-jz/(1-R))^t$ from
$Pv=zp$ and $Qv=0$. Therefore
$$
       a_h=1-z\,w_L(M_h-I)\eta .
$$
In the trace pairing, the coefficient for $khk^{-1}$ measures
$M_h-I$ against $M_k^{-1} C M_k$, $C=\eta w_L$.
For $k=1,X^{-1}$ these matrices span the full space supported in
column two, since both entries there are nonzero and conjugation
rescales only the first. For $k=Y^{-1}$ the first column is
$\eta z\kappa(\lambda^{-1}-1)Q_{21}$ by $Q\eta=0$, with both
entries nonzero. For $k=Y^{-1}X^{-1}$ conjugation by $M_X$ fixes
its upper entry and rescales its lower entry by $\lambda^{-1}$.
This gives independence modulo the previous two matrices. The four
coefficients recover the matrix by nondegeneracy of the trace pairing.

With $h_0=XYX^{-1}Y^{-1}$ the word $Y^5h_0Y^{-5}$ begins in $Y$
and ends in $Y^{-1}$. Conjugation by the $2^{m-1}$ positive words
of length $m\ge1$ ending in $X$ has no cancellations at either
seam. All matrices are distinct, hence at least $2^{(m-1)/4}$
values occur in the union of the four lists. The diagram costs are
24 and 26 crossings for $X,Y$. Counting the commutator, the $Y^5$
conjugation, the length-$m$ conjugation, a measuring conjugation
and the final crossing gives at most
$$
       100+260+2(26m-2)+100+1=52m+457 .
$$
This is a bound for the displayed diagrams before any simplification.

I reran [synth.py](synth.py) with Python's isolated mode and bytecode
disabled. All 96 sample contractions and three rank checks passed,
and the example $V-1$ had exponents from $-168$ to $118$ with 285
terms. The factor $t^{12}$ in the generator test is correct because
the code strips one $A$ per positive crossing and the low scalar
before stripping is $A^{-24}$. The exact Laurent update has diagonal
$1+z^{\pm1}d=-z^{\pm2}$ and the two adjacent entries $z^{\pm1}$,
as required. The quotient step forms $(a-1)/(1+t)$ before computing
$t((a-1)/(1+t))^2-(a-1)^2$. This check exercises the algebra of
the two-copy closure in synth.md. The topological cap and the
infinite count rely on the arguments above.

## Scope

I found no gap in the original multiplicity implication. This review
does not certify every separate primeness or satellite argument in
the cycle. Even with the improved count the examples have a nonzero
Jones difference from the target. They do not decide whether every
classical oriented knot in the three-sphere with $V=1$ is trivial,
or bound the number of prime exceptions.
