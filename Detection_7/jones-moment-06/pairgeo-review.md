# Independent check of parallel gluing and the lattice comparison

I reviewed [parallel.md](parallel.md) and [farey.md](farey.md) against [target.md](target.md), with the sibling baseline 1cef0bf and [round 05 §21](../jones-moment-05/pairing.tex). I take the transverse formula and the KWZ identifications in [curves.md](curves.md) as inputs. In particular both arguments of the pairing are reduced Khovanov multicurves over $\mathbb F_2$ and the first has already been reflected. I checked the horizontal diagrams in [KWZ, Definition 3.12](https://arxiv.org/pdf/2602.23442#page=17), and the algebra conventions in Definitions 2.6, 2.9, 2.11 and Lemma 7.7.

Both local conclusions hold. For a singleton support the comparison should use $Q=P$ and zero parallel contribution away from $e$ directly, since the balancing parameter need not exist. I give the special-path calculation including its small cases, and elementary proofs of both area estimates below. No literature priority claim is intended.

## The two factors of two

Let $C=\operatorname{Mor}(\gamma,\eta)$ for a parallel pair moved to horizontal. The diagonal corners have basis $1,D$ and the off-diagonal corners have basis $S$ over $\mathbb F_2[G]$. In particular multiplication by $G$ is injective on the chain groups. Postcomposition with the nullhomotopy on $\eta$ makes $G$ zero on $H(C)$. Thus, suppressing quantum shifts, the long exact sequence gives

\[
0\longrightarrow H^i(C)\longrightarrow H^i(C/GC)
  \longrightarrow H^{i+1}(C)\longrightarrow 0.
\]

The pair contributes $\dim H(C)/2=\dim H(C/GC)/4$ to the total reduced rank $h$. The divisor two in $\dim H(C)/2$ comes from the gluing formula $\dim HF(A,B)=2h$. Over the quotient algebra $D=S^2$, $S^3=0$ and the basis between any two vertices consists of the alternating paths of lengths at most two with the prescribed endpoints. Since Mor is a matrix of these corners, reduction computes Hom between the reduced complexes.

Let $P_n$ be the row $B^n$ and $Q_n$ the row $WB^nW$ for even $n\ge2$. Consecutive black vertices are joined by $S^2$ and each change of color by $S$. For either horizontal complex in Definition 3.12, after reduction both rows have these same maps $d_j$ from $j$ to $j+1$. The two vertical arrows are $S^2$ at the first and last positions. They sum to zero for $P_1$. Otherwise let $L$ map each upper position $j$ after the first to the preceding lower position by $S^{2-\deg_{\rm path}(d_{j-1})}$, and map the first to zero. Each internal entry of $dL+Ld$ is $S^2+S^2=0$ and each endpoint entry is $S^2$. This is exactly the vertical part. Adding $L$ to the upper generators splits the two rows. This also checks both white endpoints for $Q_2$.

Each pair now gives four copies, up to shifts, of the same Hom between single rows. Its total homology dimension for **one** copy is therefore the contribution to $h$.

## Hom of two rows

For $P_n,P_m$ only scalar entries can map nontrivially, by
$A\mapsto S^2(J_mA+AJ_n)$ with $J$ a nilpotent Jordan block. The kernel on scalars is the space of module maps $\mathbb F_2[t]/t^n\to\mathbb F_2[t]/t^m$, of dimension $\min(n,m)$. The cokernel on the $S^2$ entries has the same dimension. This computes total homology, allowing all degree shifts.

For $B$ against $Q_m$ the dimensions along the target are $1,2,\ldots,2,1$. Each arrow has rank one because $S^2\ne0$ and $S^3=0$. This is exact and the reversed calculation with fixed target $B$ is exact too. Filtering by the positions of the rational row proves both mixed vanishings.

For $Q_n$ against $Q_m$, number source positions $0,\ldots,n+1$ and target positions $0,\ldots,m+1$. Take target cohomology first. All interior source columns vanish by the preceding exactness. At each of the two white columns the dimensions before cohomology are $2,1,\ldots,1,2$ with rank one only on the first and last arrows. Surviving classes are indexed by

\[
I_m=\{0,m+1\}\cup\{i:2\le i\le m-1\},
\]

represented by $S^2$ at $0$, the identity at $m+1$, and $S$ elsewhere. Thus each column has dimension $m$, including $m=2$.

Only the differential from column $n+1$ to column $0$ is possible. Starting at position $i$, precompose by the last source $S$, then lift through one target arrow. For $i=0$ the precomposition is zero. For an interior representative the composite is $S^2$, lifted by the identity at $i-1$. For $i=m+1$ it is $S$, lifted by the identity at $m$. Continue with the $n-1$ internal source arrows. At a positive target position $j$ with an identity lift, precomposition by $S^2$ lifts to the identity at $j-1$ if $j>1$, and to $S$ at $0$ if $j=1$. Any further internal precomposition at $0$ vanishes. The last source $S$ therefore gives the class indexed by $i-n$ whenever it belongs to $I_m$, and zero otherwise. In particular $S$ at position $1$ is a boundary, while $S^2$ at position $0$ survives.

For $m<n$, evenness gives $m+1<n$ and the map vanishes. For $m=n$, $i=n$ is absent and the top index lands at $1$. For $m\ge n+2$, contributing indices are $n$, the interval $[n+2,m-1]$, and $m+1$, with distinct images. The interval is empty when $m=n+2$. The rank is $(m-n)_+$, giving total dimension $2m-2(m-n)_+=2\min(n,m)$.

As an independent finite check I computed $\dim(C/GC)-2\operatorname{rank}d$ for all 441 ordered pairs of the original two-row diagrams $r_1,\ldots,r_{14}$ and $s_2,s_4,\ldots,s_{14}$ before splitting. The result was $8\min(n,m)$ for equal types and zero for different types. To reproduce the matrix, index the basis by triples $(i,j,r)$ of source vertex, target vertex and path length $0\le r\le2$ of matching color parity. In that column add $(i',j,r+s)$ for every incoming source edge $i'\to i$ of length $s$ and $(i,j',r+s)$ for every outgoing target edge $j\to j'$ of length $s$, omitting terms of length above two. Include both vertical arrows even when coincident and reduce modulo two.

## Lattice bound with all constants

Use nonempty finite supports and weights $a_v,b_v$ equal to the sum of the lengths at each primitive direction, with missing weights zero. Set $N_A(x)=\sum a_v|\det(v,x)|$ and similarly $N_B$. For any lattice basis $e,f$, expansion in that basis and the triangle inequality give

\[
P=\sum_v a_v N_B(v)\le N_A(e)N_B(f)+N_A(f)N_B(e)=Q.
\]

For singleton support take its direction as $e$ and any unimodular companion. Then $P=Q$, including when $P=0$, and $\sum_{v\ne e}a_vb_v=0$.

Otherwise both functions are norms. Choose a nonzero lattice minimizer $e$ of $N_A N_B$, necessarily primitive by homogeneity. Rescale the weights reciprocally to make $N_A(e)=N_B(e)=s>0$. This preserves every cross product. For $N=N_A+N_B$ the arithmetic-geometric mean inequality gives first minimum $\lambda=N(e)=2s$. Let $\mu=N(f)$ be the minimum independent of $e$. If the index of $(e,f)$ is $k>1$, a unimodular companion has form $\pm f/k+te$ with $|t|\le1/2$ after adding a multiple of $e$. Its norm is at most $\mu/k+\lambda/2\le\mu$, so take $e,f$ unimodular. Then $\lambda\mu=2Q$.

Write $c_v=a_v+b_v$, $D=\sum_{v,w} c_v c_w|\det(v,w)|$ and $Z=\sum_v[-c_vv,c_vv]$. Adding a segment increases area by its length times the perpendicular projection length of the previous sum. Projection lengths add, giving $|Z|=4\sum_{v<w} c_v c_w|\det(v,w)|=2D$. The unit ball $K$ of $N$ is a quarter-turn of the polar $Z^\circ$, since a determinant is the scalar product after that rotation.

Two elementary area arguments suffice.

* Normalize a pair of points of $Z$ maximizing absolute determinant to the two coordinate units. The product $|Z||Z^\circ|$ is invariant. The diamond lies in $Z$ and $Z$ lies in the square $[-1,1]^2$ by maximality. If a quadrant has area $a$ in $Z$, points of $Z$ there satisfy $|x|+|y|\le2a$ by the two triangles with the origin and the signed coordinate units. Thus the corresponding signed corner $(\pm1,\pm1)/(2a)$ belongs to $Z^\circ$. Indeed other quadrants give signed sum at most $1\le2a$. The polar also contains the coordinate units, so its area in that quadrant is at least $1/(2a)$. Summing and applying Cauchy gives $|Z||Z^\circ|\ge8$.
* Work in coordinates $e,f$. In $U=\operatorname{int}((\mu/2)K)$ any two points differ by a vector of norm strictly less than $\mu$. At distinct heights congruent modulo one, the horizontal slices project disjointly onto $\mathbb R/\mathbb Z$, since an overlap would give an independent lattice difference. A slice has length $l\le\mu/\lambda$ and projected length $\min(l,1)\ge l\lambda/\mu$. Sum over heights in one residue class and integrate over classes. This gives $|U|\le\mu/\lambda$, or $\lambda\mu|K|\le4$.

Consequently $2Q=\lambda\mu\le |Z|/2=D$. To bound $D$, write $v=y_v(t_ve+f)$ off the direction $e$ and $\nu_v=(a_v-b_v)|y_v|$. Balance gives $\sum\nu_v=0$. Terms involving $e$ in the determinant sum for $a-b$ vanish by that same identity. Thus

\[
D-4P=\sum_{v,w\ne e}\nu_v\nu_w|t_v-t_w|
=-2\int_{\mathbb R}\left(\sum_{t_v\le u}\nu_v\right)^2du\le0,
\]

by counting the two orders of a pair separated by $u$. This proves $Q\le2P$. Moreover $\sum_{v\ne e}a_vb_v\le s^2$ since $|y_v|\ge1$, and $2s^2\le Q$ since $\mu\ge\lambda$. For unit masses in both systems at $(1,1),(1,-1)$ one has $P=4$ and both norms equal $2\|\cdot\|_\infty$. Every basis has $Q\ge8$, attained on the standard basis. This verifies sharpness for abstract weights only.

## What follows for the target

Return to the original lengths. Let $A_{v,\tau,\ge k}$ count components of slope $v$ and type $\tau$ with length at least $k$ and similarly for $B$. Then

\[
C_v=2\sum_{\tau}\sum_{k\ge1} A_{v,\tau,\ge k}B_{v,\tau,\ge k},
\quad h=P+\sum_v C_v,\qquad
\operatorname{rank}T=\frac{\dim E-P-\sum_v C_v}{2},
\]

where the type runs over rational and special and $E$ is the page in round 05 §21. The threshold identity counts $\min(n,m)$ once per threshold. Since $\min(n,m)\le nm$, $\sum_{v\ne e} C_v\le Q$ in both branches. Hence $Q/2+C_e\le h\le 2Q+C_e$. The equality determines the total rank of $T$ given $\dim E$, with no assertion about its bidegrees.

This holds for any four-end cut, including a small disk about a crossing. On a family of Jones units, the desired uniform $\log h=o(c)$ is equivalent to $\log(Q+C_e)=o(c)$ for these choices because $h$ and $Q+C_e$ differ by at most a factor two. The comparison provides no bound on these quantities in terms of crossing number and unity. It establishes neither detection nor finiteness of prime exceptions.
