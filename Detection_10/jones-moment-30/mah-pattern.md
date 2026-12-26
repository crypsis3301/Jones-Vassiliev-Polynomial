# How finitely many parallels control the first increase in annular degree

This lemma concerns the annular patterns of [Note 08](../../Detection_9/jones-moment-08/companions.tex)
at the [round baseline](target.md). Its purpose is to propagate a finite
colored skein calculation to arbitrarily high colors. It is independent of
the logarithmic estimate in [mah.md](mah.md).

Let $P$ be a fixed framed annular pattern of winding one and wrapping at
most three, also denoting by $P$ the induced **linear** map of annular
skeins. Put $G_m=P(z^m)$, the bracket of its $m$ framed parallel copies,
with $G_0=1$. Here the empty diagram has value one, a trivial circle has
value $-A^2-A^{-2}$, and $z$ denotes a core. Assume $G_1=F(A)z$ and
$F(1)=1$. Write $h=A-1$. All Taylor coefficients below are integral and
the argument also works after reduction modulo a prime. It works at
$A=-1$ with $h=A+1$ and $F(-1)=1$ as well.

**Finite test.** Fix $D\ge1$ and inspect
$$
 b_{m,q,\delta}=[h^q z^{m+\delta}]G_m,
 \qquad 0\le m\le D,\quad 0\le q\le D,\quad \delta>0.
$$
Only even $\delta\le 2m$ can occur, by parity and the meridian disk
bound. If all these entries vanish, they vanish for every $m$ through
order $D$. Otherwise let $d$ be the first nonzero order. It is also the
first such order among **all** $m$. At that order, for each $\delta>0$,
$$
 b_{m,d,\delta}=\sum_{s=2}^{d}\binom ms c_{s,\delta},
 \qquad
 c_{s,\delta}=\sum_{u=0}^{s}(-1)^{s-u}\binom su b_{u,d,\delta}.
$$
In characteristic zero this is a polynomial in $m$ of degree at most
$d$. In particular no $\delta>2d$ occurs at order $d$.

**The divisibility behind the test.** For an ordered $m$-component
annular link $L$, write $L_S$ for its sublink on the indicated components.
Define its joint cumulant by
$$
 C(L)=\sum_{\pi}(-1)^{|\pi|-1}(|\pi|-1)!
                   \prod_{B\in\pi}\langle L_B\rangle ,
$$
where $\pi$ ranges over partitions of the component set into nonempty
blocks. The product is the usual annular skein product by stacking in the
thickness direction. For every $m\ge1$,
$$
                   (A-A^{-1})^{m-1}\ \mid\ C(L).
$$
Indeed for $m=1$ there is nothing to prove. Change a crossing between
components $i\ne j$. In the difference of the cumulants, all partitions
separating $i,j$ drop out. The remaining partitions correspond to
partitions after merging $i,j$, with the same number of blocks. Both
smoothings merge those components. The bracket relation thus gives
$$
 C(L_+)-C(L_-)=(A-A^{-1})(C(L_0)-C(L_\infty))
$$
up to the order of the smoothings. Induction proves the claimed
divisibility of this difference. By changing only mixed crossings,
place one component above all others, so it separates as a product in
the annular skein, also on every sublink containing it. The cumulant
then vanishes for $m>1$. In fact each partition of the remaining
components into $p$ blocks contributes one term with the extra singleton
and $p$ terms joining an existing block. Their common product has total
coefficient $(-1)^p p!+p(-1)^{p-1}(p-1)!=0$. This proves divisibility.

For the parallel link write $C_s$ for its $s$-component cumulant.
The divisibility proof also shows that
$$
                  \deg_z [h^{s-1}]C_s\le s .
$$
Indeed the induction, telescoping along a sequence of crossing changes,
expresses $C_s$ as $(A-A^{-1})^{s-1}$ times a signed sum of brackets of
single merged loops. Each has winding of absolute value at most $s$,
since every merge replaces two windings by their sum or difference up
to sign. At $A=1$ crossing changes preserve the bracket, and a framing
change contributes at most a sign. Thus a loop of winding $w$ can be
replaced up to sign by any freely homotopic loop. A generic homotopy
passes through isolated double points, which are crossing changes.
Choose a $|w|$-strand braid closing to one component when $w\ne0$ or
a contractible circle otherwise. Its degree is at most $|w|$ by the
meridian disk bound. This proves the estimate for the first possible
Taylor coefficient. The same argument works at $A=-1$.

Every $s$-component sublink is the same framed parallel. The inverse
identity is
$$
                   G_m=\sum_{\pi}\prod_{B\in\pi} C_{|B|}.
$$
For example in commuting variables $x_i$ with $x_i^2=0$, the coefficient
of $\prod_{i\in S}x_i$ in
$\log(\sum_T \langle L_T\rangle\prod_{i\in T}x_i)$ is precisely the
cumulant on the nonempty subset $S$. Exponentiating proves the identity
over the rationals and hence integrally since the displayed sums are
integral.

**Proof of the finite test.** We have $C_s=O(h^{s-1})$, $C_1=Fz$.
Consequently $G_m(1)=z^m$. Suppose inductively that through orders
less than $q$ there is no positive excess $\delta$ in any $G_m$.
The same holds for every $C_s$ by definition. In the inverse identity
a positive excess at order $q$ therefore requires one block carrying
all of order $q$ and all of that excess. Every other block has order
zero and is a singleton. The exceptional block has size $s\le q+1$,
and cannot itself be a singleton. The degree estimate just proved
excludes $s=q+1$ as well. The choice of the exceptional block gives
$$
 b_{m,q,\delta}=\sum_{s=2}^{q}\binom ms
                         [h^q z^{s+\delta}]C_s.
$$
Binomial inversion gives the claimed coefficient formula. Vanishing for
$m\le q$ forces every summand coefficient to vanish, completing the
induction. This proof uses no assumption of multiplicativity of $P$.

**All orders.** Independently, the same partition expansion gives
$[h^q z^{m+\delta}]G_m=0$ for $\delta>4q$. Indeed the nonsingleton
blocks contribute total size at most $2q$ since $s\le 2(s-1)$, and
each contributes excess at most $2s$. For every fixed $\delta$ the
coefficient is a binomial polynomial in $m$ of degree at most $2q$.
To see this, distinguish also singletons carrying positive order.
The union of the distinguished singletons and nonsingleton blocks has
size $u\le2q$. The other components contribute $z$ each. The sum for
each $u$ is thus a constant times $\binom mu$. Equivalently the
coefficient of $\binom mu$ is the alternating subset difference
$$
 [h^q z^{u+\delta}]\sum_{v=0}^{u}
           (-1)^{u-v}\binom uv z^{u-v}G_v .
$$

**Changing to colors.** With $e_0=1,e_1=z,e_{m+1}=ze_m-e_{m-1}$ let
$\Delta$ be the largest positive excess at the first order $d$.
Both basis changes are monic triangular. Therefore
$$
 [h^d e_{m+\Delta}]P(e_m)=b_{m,d,\Delta}
$$
for all $m$, where the left side denotes a coefficient in the $e$ basis.
Indeed lower input terms would require excess greater than $\Delta$
and higher output terms cannot occur at that order. Consequently
nonzero values give actual nonzero skein transitions to higher colors.
If the finite computation uses colored inputs, the same triangularity
at each order detects the first positive excess and its maximum exactly.
If the framing is changed, the $e_m$ input gains a signed monomial,
which does not affect nonvanishing.

## Direct check for the gap of three positive crossings

Use the pattern of [Note 08](../../Detection_9/jones-moment-08/fresh.py) with three
positive first generators inserted before the five-strand word $B$.
Use its diagram framing and $A=-1$ at the classical point. The zero
three-through coefficient is unchanged up to a monomial, since each
additional generator acts by a scalar on the all-through quotient.
Thus $G_1=Fz$ and $F(-1)=1$ by winding one. Work over the rationals
in the local parameter $h=x-1$ for $x=A^{-2}$. This is an invertible
change of parameter. The crossing of sign $s=\pm1$ is stripped of
$A^s$. Over the $m$-parallel this removes $A^{11m^2}$, of value
$(-1)^m$ at the classical point. Restore this sign alone. The
remaining change is multiplication by a unit equal to one at zero,
so the first nonzero positive-excess order and its coefficients are
unchanged.

The script [mah-ordinary.py](mah-ordinary.py) uses ordinary parallel
strands without any projectors. With two basis states $0,1$, the cup
is $01-x10$ and the cap is $\langle10|-x^{-1}\langle01|$. Their snake
identities follow directly, and a contractible circle has value
$-x-x^{-1}$. A stripped crossing is $I+x^s\,\mathrm{cup}\,\mathrm{cap}$.
Thus equal bits stay in place, and unlike bits swap with coefficient
$x^s$. In addition $10$ at a positive crossing or $01$ at a negative
crossing can stay in place with coefficient $1-x^{2s}$.

Close the tangle by taking its trace weighted on each wire by
$\operatorname{diag}(w,w^{-1})$. This gives precisely the annular
bracket at $z=w+w^{-1}$. Indeed the weight matrices slide across
cups and caps since the two bits are complementary, so cyclicity of
the trace permits moving the cut past any elementary piece. After
resolving crossings, each essential circle then contributes the trace
$w+w^{-1}$ and each trivial circle the above contractible value.

For excess $2j>0$, the trace at weight $w^{m+2j}$ runs over all
$3m$-bit inputs with $m-j$ ones. Append $m$ nested cups. If the
first half of their $2m$ bits contains $a$ ones, the second half is
its reversed complement and the coefficient is $(-x)^a$. Each braid
letter is replaced by the $m^2$ crossings interchanging adjacent
bundles. The nested caps on the first two output bundles have the
same bit constraint and coefficient $(-x)^{a-m}$ for $a$ ones on
the first output bundle. The remaining output must agree with the
input. These are exactly the loops of the script with the least
significant bit on the left.

**Integer bounds.** The script sets $h=2^{80}$ modulo $2^{320}$,
so terms of order at least four drop out. This is valid also for
negative powers of $1+h$ since that element is invertible. In each
stripped crossing the maximum absolute column sum of the coefficient
at order $q\le3$ is at most $3^q$. At order zero it is a permutation.
For $q\ge1$ use $x^{\pm1},1-x^{\pm2}$, giving at most $q+2$.
Each elementary cup or cap has corresponding bound $2\cdot3^q$.
With $L=63m^2+2m\le573$ elementary factors, expanding the products
and summing over at most $2^{3m}$ trace inputs bounds each coefficient
at order $q\le3$ by
$$
        2^{5m}3^q\binom{L+q-1}{q}<2^{79}.
$$
Consequently successive centered remainders modulo $2^{80}$ recover
the exact integers. Run from the Detection_10 directory with

~~~sh
python3 -IB jones-moment-30/mah-ordinary.py
~~~

The checks give zero through order three for all positive excesses
with $1\le m\le3$ except
$$
 [h^3 w^{4}]G_2=-1152,\qquad
 [h^3 w^{5}]G_3=-4032 .
$$
Here $G_m$ is evaluated at $z=w+w^{-1}$. Passing back to $z$ preserves
the first nonzero maximal excess by triangularity. Hence $d=3$,
$\Delta=2$ and for all $m$,
$$
 [h^3 e_{m+2}]P(e_m)
   =-1152\binom m2-576\binom m3
   =-96m(m-1)(m+4).
$$
All transitions $m\mapsto m+2$ for $m\ge2$ survive.

## Composition without cancellation

Let $P$ now carry zero framing and let $T$ be the positive meridian
disk twist. In the $e_r$ basis its eigenvalue is
$\theta_r=(-1)^r A^{r(r+2)}$, from the $r$ curls and $r(r-1)$
through crossings on the projector, as in
[Note 25](../../Detection_9/jones-moment-25/structure.md). This change of framing
preserves every established transition. The pattern obtained by $k$
disk twists and given zero framing acts by
$$
                       P_k=T^k P T^{-k}.
$$
Indeed the disk twist changes the linking of a curve with its parallel
by the square of its winding, here one. This follows by counting signed
crossings in a full twist, as in the framing discussion of
[Note 15B](../../Detection_9/jones-moment-15/satellite15.tex). The input twist is
exactly the compensating change of framing.

Suppose $v=\sum_{s\in S} a_s e_s$ has nonzero coefficient at $r\ge2$.
The coefficient at $r+2$ of $P_k(v)$ equals
$$
 \theta_{r+2}^k\sum_{s\in S}
                 a_s [e_{r+2}]P(e_s)\,\theta_s^{-k}.
$$
The term $s=r$ has nonzero coefficient. Since the $\theta_s$ are
distinct in $\mathbb Q(A)$, the Vandermonde matrix for
$0\le k<|S|$ is invertible. Some such $k$ therefore gives a nonzero
output at $r+2$. Starting at $e_2$, after $a$ steps this gives a
composition with nonzero coefficient at $e_{2+2a}$. The coefficient
at $e_2$ also survives, since specialization at $A=-1$ is the identity
at every step by winding one. Thus every odd dimension $j\ge3$ can
occur together with dimension three. Each pattern uses only finitely
many twists. Before step $a+1$ at most $3^a+1$ indices are present
by the degree bound and even parity.

This self-reviewed argument proves access to both colors used in
[mah.md](mah.md). It gives no exclusion of a Jones unit.
