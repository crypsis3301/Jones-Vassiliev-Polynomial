# Arbitrarily large parity defects deep in Jones gaps

**Scope.** The target at dcdfcce1 is whether every classical knot with ordinary normalized Jones polynomial one is the unknot. I read the [plan](planner.md), [Hall argument](hall.md) and Trial 11 state before this analysis. I use standard reduced Khovanov invariance and the field tensor product for connected sum as in the plan. This is an obstruction to local tests for the global conjecture. It supplies no Jones-unit counterexample.

**Claim.** There is a sequence of classical knots $K_k$, $k\ge1$, with normalized reduced Jones Euler polynomial $F_k$ having exactly eight terms and sum of absolute coefficients nine, satisfying
$$
 F_k\equiv 1\pmod{q^{12k}-1},\qquad
 [q^J]F_k=0\quad(|J|\le k),\qquad
 H_J(K_k)\ge4k\quad(J\text{ even},\ |J|\le k).
$$
Here $H_J$ is the total reduced Khovanov homology dimension in quantum degree $J$ over $\mathbb F_2$. For each of those even degrees on the presentation with curls of [the review](hall-review.md), the support in that row is connected. Its Cartesian powers eventually have perfect matchings, yet their matching size exceeds the differential rank by exactly $H_J^n/2$. This uses the actual enhanced-state maps with their square-zero relations.

## Computing a persistent pair

Take $D_m$ to be the closure of the positive three-braid $(\sigma_1\sigma_2)^m$. Use the raw reduced cube, with degrees $i=|S|$, $j=|S|+\#1-\#X+1$ including the marked $X$. Normalization adds $2m$ to $j$ and leaves $i$ unchanged. We use the whole Euler polynomial. In the raw convention it is
$$
 q^{-2}+q^2+\begin{cases}
 2q^{2m},&3\mid m,\\
 -q^{2m},&3\nmid m .
 \end{cases}                                                   \tag{1}
$$
For every $k\ge1$ and $m\ge3k+2$, the entire raw row $j=6k+2$ has precisely one homology class in each of $i=4k+1,4k+2$. We give the calculation to avoid relying on a table of torus-knot homologies.

Filter by the first two crossings. The subcomplex with first bit 1, then the subquotient with bits 01, then the quotient with bits 00 give respectively the raw complexes of
$$
 E_1=\operatorname{cl}(e_1\sigma_2(\sigma_1\sigma_2)^{m-1}),
 \qquad E_2=\operatorname{cl}(e_2(\sigma_1\sigma_2)^{m-1}),
 \qquad D_{m-1}.
$$
Here $e_i$ is the turnback replacing $\sigma_i$. Each $E$ has an extra shift $(1,1)$ from the chosen bit. Keep a basepoint on a closure arc. For $m=3a+r$ with $1\le r\le3$ the following table gives every contribution of the two $E$ pieces **before** connecting maps. Entries $(i,j)$ are to be translated by $(4a,6a)$.

| $r$ | $E_1$ | $E_2$ |
|---|---|---|
| 1 | $(1,0)$ | $(1,0),(1,2)$ |
| 2 | $(3,4)$ | $(2,2)$ |
| 3 | $(4,4),(4,6)$ | $(4,6)$ |

To check the table, slide the bottom cup through a positive half twist $\sigma_i\sigma_{3-i}\sigma_i$. The first crossing is a kink and the remaining two on the through strand cancel by II, moving the cup to the other pair. Thus a full twist disappears, returning the cup to its original position. The braid relation lets each full twist commute past the other crossings to sit next to the cup. The strands at a cup have opposite orientations, so each full twist has four negative and two positive crossings. For the small cases write $s=\sigma_1,t=\sigma_2$. A neighboring crossing on a turnback can be removed as a kink, also cyclically in the closure. At $r=1$ the closures are $e_1t$ and $e_2$, an unknot and two-component unlink. At $r=2$ reduce $e_1tst=e_1sts$ and $e_2st$ to $e_1t$ and $e_2s$, both unknots. At $r=3$ the first becomes $e_1$ by inserting an adjacent kink $s$ to complete a full twist. The second is $e_2stst$, reducing cyclically to $e_2sts=e_2tst$ and then $e_2s$.

The small negative counts for $(E_1,E_2)$ are $(0,0),(2,1),(3,3)$. For example assign downward/upward orientations immediately below the turnback as $(+--,+-+)$, $(+-+,++-)$, $(+-+,+-+)$ respectively. Swap the strands at every letter, counting opposite signs. The ends satisfy the cap and closure conditions. With $N$ remaining crossings of which $b$ are negative, passing from normalized unlink homology to the raw contribution shifts by $(b+1,3b-N+1)$. The two-component unlink contributes both quantum shifts $\pm1$, proving the table. Starting with the three-component unlink at $m=0$ and adding signed contributions gives (1).

At $m=3k+2$ the sole possible class of degree $4k+3$ lies at $j=6k+4$. It survives, since no other entry has that quantum degree. There is nothing in higher cohomological degrees. The *only* possible class of degree $4k+2$ is at $j=6k+2$. It must survive as well. Indeed the reduced Bar–Natan deformation of this knot has a single survivor in degree zero and all its differentials raise cohomological degree by one. Thus an odd top class requires a predecessor.

For completeness, in characteristic two deform $X^2=0$ to $X^2=X$, adding $1\otimes1$ to $\Delta(1)$ and keeping $\Delta(X)=X\otimes X$. This filtered Frobenius algebra has orthogonal idempotents $X,1+X$, each splitting into two equal labels. The mark stays $X$. The new terms raise quantum degree by two, so the finite filtration starts on ordinary reduced homology after taking the degree-preserving differential. Fix idempotent colors on diagram arcs. A crossing allows both smoothings exactly when monochromatic, and otherwise at most one. Each compatible coloring with a free crossing gives a contractible cube, since changing that crossing acts by the identity. With no free crossings the colors must change along both strands at every crossing. On this one-component diagram the mark fixes at most one such coloring. Alternating colors across the three braid positions, kept constant vertically, realizes it with all oriented smoothings, in degree zero. This proves the survivor assertion directly.

At $j=6k+2$ the table supplies just two possible contributions, one each at $i=4k+1,4k+2$. Equation (1) forces equal surviving dimensions there. Both therefore survive. All later pieces start strictly above that quantum degree, proving persistence by the exact sequences. In particular an unbounded number of different rows with hidden pairs occur in a single gap.

A second observation uses the same argument at $m=3a+1$ for any $a\ge1$. There is a unique top class at $(4a+1,6a+2)$ because nothing else contributes in its quantum degree and nothing lies higher in cohomological degree. Its required predecessor in degree $4a$ has only the two possible quantum degrees $6a-2,6a$. At least one survives. Fix $r_a\in\{-2,0\}$ giving such a survivor. The entire row $6a+r_a$ persists for all $m\ge3a+1$ since later pieces start at $6a+2$ or higher. Its Euler coefficient is zero by (1), so its homology has dimension at least two.

## Amplification and limitation

The two-factor construction incorporates the suggestion of the independent reviewer to count many pairs of rows. Set $m=24k+1$, $b=30k+1$ and let $K_k$ be the connected sum of $D_m$ and the reverse mirror of $D_b$. Both are knots. The full normalized reduced Euler polynomial is
$$
 F_k=(q^{48k}+q^{48k+4}-q^{96k+4})(q^{-60k}+q^{-60k-4}-q^{-120k-4}) .
$$
Both factors reduce to $1$ modulo $q^{12k}-1$. The exponent groups are $-12k+\{-4,0,4\}$, $-72k+\{-4,0\}$, $36k+\{0,4\}$ and $-24k$. They are disjoint and avoid $[-k,k]$. All coefficients have absolute value one except the coefficient two at $-12k$. Taking $k$ a multiple of any prescribed finite collection of orders gives value one on all the corresponding roots of unity. For ordinary Jones variable $t=q^2$ this gives the same conclusion by choosing square roots of the prescribed roots of unity.

Fix an even $J$ with $|J|\le k$. For each $3k\le a<4k$ choose $r=2$ if $6\mid J$, and $r=r_a$ otherwise. The row $6a+r$ is available on either braid, with dimension at least two before mirroring. One of $r-2,2-r$ is congruent to $J$ modulo six. Pair raw quantum degrees $(x,y)$ of $(D_m,D_b)$ as follows, using the first choice if both apply.
$$
\begin{array}{c|c|c}
 \text{condition}&a'&(x,y)\\ \hline
 J\equiv r-2\pmod6 & a-2k+(r-2-J)/6 & (6a+r,6a'+2)\\
 J\equiv 2-r\pmod6 & a+2k+(J-2+r)/6 & (6a'+2,6a+r)
\end{array}
$$
The fractional correction is integral and has absolute value at most $(k+4)/6<k$. Thus $1\le a'<7k$, so $3a'+2\le m,b$. In both choices $2m+x-2b-y=J$. Different $a$ give distinct ordered pairs because within each choice the position of $6a+r$ is fixed, and when both choices are used that position is distinguished by its residue differing from two modulo six. By reduced Künneth and mirror duality these are different direct summands in degree $J$, each of dimension at least four. This proves the bound simultaneously throughout the interval.

Add the curls after forming the knot. The marked-curl argument makes the row connected, and the zero Euler coefficient balances its bipartition. It has at least two vertices, so by the product lemma it is eventually perfectly matchable in powers. If the row has $L$ vertices then the total rank on its $n$th tensor power is $(L^n-H_J^n)/2$ by square-zero and Künneth. This gives the claimed rank defect in a genuine component. Other quantum words sharing its total degree have no differential edges into it.

Fix any integer radius $W>0$, even $J>W$ and $k\ge J+W$. The unknot also has all coefficients zero on $[J-W,J+W]$ and admits a presentation with a nonempty row at $J$ and zero homology there. Add $J/2$ positive curls, whose all-zero resolution with every unmarked circle labeled $1$ reaches $J$, then add the preparatory split and final marked merge curls. The original row embeds with the original degree by choosing the oriented smoothing at each extra curl and the extra circle labeled $1$ on the negative preparatory curl. Its contribution to the shift is $1-2+1=0$. At the last positive curl the mark moves to the isolated circle with label $X$, the former marked circle can retain $X$, and the shift is $0+1-1=0$.

Consequently even at a prescribed degree a bound based only on a fixed window of zero coefficients, together with row connectivity, square-zero and the prescribed local Frobenius rules, fails. The example can even match any finite collection of root-of-unity values of a Jones unit while keeping the sum of absolute coefficients at nine, by taking $k$ suitably divisible. A global argument exploiting the absence of **every** other term remains possible. An informative further test would be whether, for ordinary knots, a hidden row always forces at least two distinct nonzero Euler degrees somewhere. Together with the Bar–Natan matching this would settle detection, since a unit with extra homology cannot have all its classes in degree zero in the quantum grading. The obstruction above excludes placing the required nonzero term at any fixed distance. A narrower test still open here is whether large central rank can persist with the coefficient at zero changed to **one** and all other coefficients in a growing central interval zero. The constructed sequence has coefficient zero at zero, which distinguishes it immediately from a unit.

**Finite check.** Run `python3 -IB jones-trial-12/strategy_check.py` from the Detection_5 directory. Direct enhanced-state elimination for $m=1,\ldots,5$ checked square-zero and (1), and recovered $(5,8),(6,8),(7,10)$ as the complete list at $j\ge8$ for $m=5$. The script also tests all possible predecessor choices in the paired-row index formulas, the gap, coefficient norm and congruence for $1\le k\le60$. The general proof uses the table and deformation above.
