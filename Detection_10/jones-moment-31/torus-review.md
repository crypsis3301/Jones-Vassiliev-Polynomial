# Independent review of the embedded-torus calculation

I checked [torus.md](torus.md) against the [round 31 target](target.md) and the generic two-strand decomposition and gluing convention of [Note 15B](../../Detection_9/jones-moment-15/satellite15.tex). I also read [torus_check.py](torus_check.py) before running a separate Laurent calculation. This is a verification of the supplied argument. I found no gap in the stated family theorem, the mixed-link formula or the local-knot extension.

## Surface and skein conventions

The determinant of a genus-one Seifert matrix is both the leading and constant coefficient of the degree-at-most-two Alexander determinant. For a unit Alexander polynomial the determinant polynomial is a monomial with value 1 at 1, so these two coefficients must vanish. The skew part is unimodular. Writing the rank-one matrix as an integral primitive outer product times its content then gives content one and determinant of the two primitive vectors equal to $\pm1$. Primitive perpendiculars form a basis. Simple slopes on the punctured torus realize this basis with a single intersection. In that basis the matrix has just one nonzero entry, an off-diagonal $\pm1$.

For a direct resolution, choose slope signs with $c=x+y$ the $A$-smoothing of $xy$ and $z=x-y$. The two crossings of $zc$ have the same oriented intersection sign as the crossing of $xy$. Both $A$-smoothings together give two copies of $x$, and both inverse smoothings give two copies of $y$. The two mixed states follow the two disk faces of this grid on the filled torus, one face per state. The puncture lies in one face, giving $b$ and $\delta$ respectively. This verifies the order in (1). The two diagonal slopes have self-linkings of opposite sign and absolute value one, and either cross-pairing has absolute value one. Evaluating parallels of the zero-framed curves gives $1+dJ_3$ and the vacuum terms cancel since $A^2+A^{-2}+\delta=0$. Reversing stacking exchanges the two scalar coefficients. Under $V_K=1$ we get
$$
E((b-\delta)^2)=1+dJ_3(K)-\delta^2=d(J_3(K)-1).
$$
The linear independence of the three parallel states does not decide whether an embedded evaluation satisfies this extra identity.

## Topology and recoupling

The final transposition pairs roots $1,3$ and $2,4$. The flat turnarounds give orientable bands with alternating attachment intervals, hence one boundary and Euler characteristic $-1$. Deleting either pair from the pure part is a homomorphism into the abelian two-strand pure braid group. The remaining two strands untwist by framed braid isotopy, and the terminal crossing disappears. Each core is a zero-framed unknot. For the mutual pairing the pure part contributes zero since each signed pairwise crossing sum vanishes. Switching the height at the disk intersection, with the one external crossing fixed, gives linking numbers zero and $\pm1$. The same matrix holds for the empty word, whose two untied strips separate to opposite sides of the disk and give the unknot. Every crossing of ribbons contributes two positive and two negative boundary crossings, so the normalization divides the closed bracket by $\delta$.

Only the sector of four $W$ labels varies with $w$. The cap pairing after the permutation requires identical labels at opposite legs. The other allowed sectors have at most two $W$ labels and invariant space of dimension one. A pure braid preserves each such line and commutators act by one.

I used the trace pairing on the three normalized idempotents in $W\otimes W$. The crossing squares have eigenvalues $A^{-16},A^{-8},A^8$ by the twist ratios. Specialization to the flip at $A=1$ gives the minus sign exactly on the middle summand. For the rotation matrix put $u=(1,0,0)^T$, $p=(1,\sqrt d,\sqrt f)^T/d$, $f=d^2-d-1$. Rotation takes $u$ to $p$ since the bent vacuum becomes the identity divided by $d$. The half-turn preserves the idempotents by duality. The projected disk matching survives with coefficient one on its original planar diagram and has a turnback against channel 2. It is fixed by rotation and independent of $u+p$. Thus the orthogonal involution is
$$
F=I-\frac{(u-p)(u-p)^T}{1-1/d}.
$$
Its fixed vector with last entry zero and first entry one is the stated $D$. With $\Lambda=\operatorname{diag}(A^{-8},-A^{-4},A^4)$, substitution gives $F\Lambda p=\Lambda^{-1}p$ using $d=1+A^4+A^{-4}$. Hence $v$ has the claimed coordinates in both bases and $Xv=Y^{-1}v$.

The absolute scalar also follows from gluing. The projected terminal caps before crossing are $d e_0$. At the disk each vacuum cap with its projection contracts an adjacent inner arc by $\delta-1/\delta=d/\delta$. The two contractions leave one circle, giving $\delta(d/\delta)^2$ before dividing by $d$ for the normalized vacuum. Thus the disk has unscaled first coordinate $d/\delta$. Dividing the whole closure by $\delta$ yields
$$
 V_{K_w}-1=\frac{d^2}{d+1}(D^Twv-D^Tv),\qquad
 D^Tv=\frac{A^{-8}-(d-1)A^{-4}}{d}=-1/d.
$$

## Degree argument

The terminal changes are right multiplications by $(YX)^{-1}$ and $YX$. They preserve the vector evaluation and equality of the two exponent sums. Each combines the last two syllables, possibly deleting both. A one-syllable survivor violates equal sums, and an empty survivor would force the original word to be a power of $YX$ with both sums zero. Thus a nonempty reduced commutator word leaves at least two syllables with the terminal exponent modified to absolute value at least three as claimed.

From the reflection formula $F_{22}=1/(d(d-1))$, $F_{11}=(d-2)/(d-1)$ with indices starting at zero. Together with the first column and $F_{12}=-\sqrt{df}/(d(d-1))$ this reproduces the degree matrix for either direction. Choose the direction making the first exponent negative. For each index change in the table the gain in crossing degree exceeds even the worst losses from both neighbors.

|Sign|Change|Minimum gain|Maximum loss per neighboring entry|
|---|---|---:|---:|
|negative|$1\to0$|8|2|
|negative|$2\to0$|24|4|
|positive|$1\to2$|16|6|
|positive|$0\to2$|24|8|

At the start only the first change is possible, with loss at most two from $D$ and one neighboring entry. The last neighbor is fixed at zero. Thus there is a unique leading path with nonzero coefficient. The first crossing power supplies at least 16, each interior power at least 8, the last power with terminal overlap at least 12, and each of $k-1$ transitions costs at most 8. The net degree is at least 12 versus $-4$ for $-1/d$. The normalized difference has degree at least 16 in the chosen variable. This proves nontriviality and hence genus exactly one for every nonempty word under the stated hypotheses.

## Direct check and local additions

I propagated Laurent coefficients from the cap matching back toward the disk on eight strands. For each signed ribbon letter $\sigma_j^s$ use fundamental indices $2j,2j+1,2j-1,2j$ in that order, with sign $s$. When the two points are paired multiply by $-A^{-3s}$. Otherwise keep the old matching with weight $A^s$ and pair the two points and their former partners with weight $A^{-s}$. At closure multiply by $\delta^{\#\text{circles}-1}$. This gives
$$
 V_{K_{[X,Y]}}=-q^{-2}+q^{-1}+1+q^2-q^3+q^4-q^5-q^8+q^9.
$$
At $A=2$ this is $-16423702298639/68719476736$. The first three nonconstant coefficients in $A-1$ for $(n,m)=(1,1),(1,-1),(-1,1)$ are respectively $(0,0,-1536),(0,0,3840),(0,0,-768)$. The pure matrices specialize to identities, so truncation through order three makes each coefficient a polynomial of total parameter degree at most three, including for negative powers. Vanishing on the two axes leaves only $nm,n^2m,nm^2$ through that order. The three samples give zero linear and quadratic jets and coefficient $6nm(4+3(n-m))$ of $h^3$ for $A=e^{-h/4}$.

For arbitrary local insertions, a vacuum label erases the corresponding band, leaving the fixed disk contraction and at most one zero-framed core. This verifies the three lower coefficients of the bilinear formula by comparison to Note 15B. Evaluation with both local colors one fixes the mixed coefficient. Reduction of the unit equation modulo $P$ gives $P\mid d(Q_0Q-1)$, and similarly modulo $Q$. Cancellation is valid in the Laurent UFD because the only irreducible factor of $d$ up to units has value 3 at one. A shared nonunit factor is therefore impossible. For the simple commutators with $nm\ne0$ the cubic coefficient survives all local insertions since both local discrepancies vanish to second order and $4+3(n-m)$ cannot vanish on integers.

The degree argument treats the given braid and caps. The full local-insertion conclusion for simple commutators uses their cubic jet. The general mixed-link equation supplies neither a reduction of arbitrary surfaces to these tangles nor a constraint on $E(b^2)$ from $E(b)$. Ordinary detection and the general transfer to the third color remain open in this argument.
