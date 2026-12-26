# A constraint from checkerboard graphs

Initial independent proposal, before reading the archive. For any knot with ordinary normalized Jones polynomial 1, expand the signed checkerboard Potts partition function around the spanning-tree point at Jones variable −1. Its cluster weight vanishes to order two there and its signed edge weights vanish to order one. The zero-order sum gives the familiar signed tree determinant. Try to obtain a constraint at second order on signed forests and cycles which goes beyond determinant and first derivative. Seek an exact integer recurrence and check whether a graph with determinant one and first derivative zero can violate it. The target remains detection for all oriented classical knots and finiteness among prime exceptions.

## A lower bound in terms of Turaev genus and the unsigned tree count

Baseline `9886e08473f894aaa4a4941c458e15037a510631` plus Notes 08–15. Preliminary, self-checked. See [selection](selection.md) and [the target](target.md).

Let $G$ be either plane checkerboard graph of **any** diagram of an oriented classical knot. Give edge $e$ sign $s_e$ when its joining smoothing has bracket coefficient $A^{s_e}$, with $s_e=\pm1$. For a spanning subgraph $S$ let $u=k(S)-1$ (components, including isolated vertices, minus one), $v=|S|-|V(G)|+k(S)$, and set
$$
 m(S)=\sum_{e\in S}s_e,\qquad a(S)=(-1)^u\prod_{e\in S}s_e,\qquad
 D=\sum_{u+v=0}a(S).
$$
The thickened plane subgraph has $1+u+v$ boundary circles. Write $[f]_j=D^{-1}\sum_{u+v=j}a(S)f(S)$ and put
$$
 \mu=[m]_0,\quad b=[1]_1,\quad c=[m]_1,\quad e_2=[1]_2,\qquad
 Q=c+2e_2-\mu b .
$$
Write $\tau$ for the **unsigned** spanning tree count and $g=r(E_+)+r(E_-)-r(E)$ for the diagram Turaev genus, with $r$ graphic rank. Indeed the all-$A$ and all-$B$ state circle counts sum to $2|V(G)|+|E|-2r(E_+)-2r(E_-)$, giving this genus by the Turaev surface Euler formula.

**Claim.** If $V_K=1$, then $|D|=1$ and
$$
 Q\ \ge\ b^2+\frac{g}{4}\left(\tau^{2/g}-1\right). \tag{1}
$$
At $g=0$ take the last term to be zero, in which case $\tau=1$. In particular the signed statistic $Q$ must grow at least quadratically in $\tau$ in genus one. This is an inequality on two- and three-circle states using only a first moment of the tree signs and the underlying unsigned graph. A refinement below controls the squared diagonal currents of [Note 08](../jones-moment-08/fresh.md).

### Proof

Take $A^2=i\exp h$. On removing the separating-smoothing monomial and dividing by $i^{r(E)}$, the bracket becomes
$$
 F(h)=\sum_S a(S)e^{hm(S)}(2\sinh h)^{u+v}.
$$
Indeed $|S|-r(E)=v-u$, the circle factor is $-2i\sinh h$, and $i^{v-u}(-i)^{u+v}=(-1)^u$. Therefore $|D|=|F(0)|=|V_K(-1)|$. **The other use of unity** is that $F$ is a single exponential, so its second logarithmic derivative at zero vanishes. The weaker assumptions $|V_K(-1)|=1$ and $(t\partial_t)^2\log V_K|_{t=-1}=0$ suffice since $t=A^{-4}=-e^{-2h}$. The linear and quadratic derivatives give
$$
 0=[m^2]_0+4c+8e_2-(\mu+2b)^2,
 \qquad Q-b^2=\frac{\mu^2-[m^2]_0}{4}. \tag{2}
$$

Use a reduced oriented incidence matrix $B=(B_+,B_-)$, $\Sigma=\mathrm{diag}(s_e)$, $L=B\Sigma B^t$, $H=B^tL^{-1}B$, $X=H_{+-}$. The signed tree polynomial is
$$
 \sum_T a(T)e^{hm(T)}=\det\!\left(B\,\mathrm{diag}(s_e e^{hs_e})B^t\right)
$$
by Cauchy–Binet. In particular $\det L=D$. The first and second matrix derivatives at zero are $BB^t$ and $L$. Thus the signed second cumulant is
$$
 [m^2]_0-\mu^2=r(E)-\mathrm{tr}(H^2)=-4\|X\|_F^2.
$$
The last equality follows from $\mathrm{tr}(H\Sigma H\Sigma)=r(E)$ and symmetry of $H$. Consequently $Q=b^2+\|X\|_F^2$. Also $H\Sigma H=H$ implies for $p_i=s_i H_{ii}$ that
$$
 Q-b^2=\tfrac12\sum_i p_i(p_i-1)+
 \sum_{i<j,\ s_i=s_j}H_{ij}^2. \tag{3}
$$
All terms are nonnegative by integrality. The signed tree proportion through $i$ is $p_i$, by differentiating the determinant in its edge weight.

Two further facts extract a bound independent of the signed inverse. First, $X$ has rank $g$. On $\mathrm{im}(B_-)$, the kernel of $B_+^tL^{-1}$ is exactly $L\ker B_+^t$, since $L$ maps this kernel into $\mathrm{im}(B_-)$ and is invertible. Its dimension is $r(E)-r(E_+)$. Second, replacing all negative signs by positive ones and applying the determinant lemma gives
$$
 \tau/D=\det(I+2H_{--}),\qquad
 \tau^2=\det(I+4X^t X).
$$
Indeed $X^t X=H_{--}+H_{--}^2$ by $H\Sigma H=H$, and $D^2=1$. The arithmetic–geometric mean inequality on $1+4\lambda_j$ for the $g$ nonzero eigenvalues $\lambda_j$ of $X^tX$ gives (1). For rank zero the determinant is one.

**Integer upper bound.** The same hypotheses give
$$
 Q-b^2\le\frac{\tau^2-5^g+4g}{4},
 \qquad Q-b^2\equiv\frac{\tau^2-1}{4}\pmod4.
$$
Indeed determinant expansion and Cauchy–Binet give $\tau^2=1+4\|X\|_F^2+\sum_{j=2}^g4^j M_j$, where $M_j$ is the sum of squares of all order-$j$ minors of $X$. It is at least $\binom gj$ since each choice of $j$ rows within a fixed independent set of $g$ rows has a nonzero integral minor. Summing proves both assertions. Thus for $g=1$ the bound in (1) is exact. The weaker inequality $\tau^2\ge5^g$ by itself already follows from determinant one and carries no extra Jones information.

### A diagram test

Take a triangle with parallel bundles of checkerboard signs and sizes $(-2,3,7)$. Its unsigned tree count is $41$ and its signed count $1$. Its medial diagram is a knot since the bracket at $A=1$ modulo two counts trees, is invariant under switching and is zero for a multicomponent unlink. The ranks are $2,1,2$ for positive, negative and full sets. Direct enumeration gives
$$
 (D,\mu,[m^2]_0,b,c,e_2)=(1,42,84,-4,140,-44).
$$
For reproduction, range $(i,j,k)$ from zero through $(2,3,7)$ coordinatewise. Put $r'=\min(2,\#\text{nonzero coordinates})$, $u=2-r'$, $v=i+j+k-r'$, $m=-i+j+k$. Add with weight $(-1)^{u+i}\binom2i\binom3j\binom7k$. Thus $Q=220$ whereas (1) requires $436$.

Join this diagram to its mirror by connected sum, taking a one-vertex join of graphs. This guarantees $V(-1)=1$ and $V'(-1)=0$ by mirror inversion and multiplicativity. The quantities $u,v,m$ add across the join and $a$ multiplies. Mirroring the rank-two graph negates $m$ and multiplies $a$ by $(-1)^{u+v}$. Hence $\mu=b=0$, $c=280+336=616$, $e_2=-88-16=-104$, $Q=408$. Here $g=2$ and $\tau=41^2$, so the lower bound is $840$. The inequality therefore has content beyond both earlier scalar tests together.

### Scope and first gap

[Trial 11](../../Detection_5/jones-trial-11/explorer.md) treats the first logarithmic derivative and disproves vanishing of the diagonal sum. [Note 12](../jones-moment-12/joint.md) shows even the unknot can have exponentially large currents at every crossing. Equation (3) accommodates that growth through the other states. [Trial 21](../../Detection_7/jones-trial-21/strategy.md) uses pairings in the tree activity expansion. The new step relative to those arguments is the genus-dependent lower bound for $Q$ from the unsigned determinant and the rank of $X$. No claim of literature priority.

Equation (2) alone would only repackage a derivative. Inequality (1) drops that signed second moment and requires no inverse. Its proof still uses only the indicated jet of $V$, so it cannot separate examples matching that jet. No upper bound forcing a contradiction on a crossing-minimum nontrivial unit is shown. In particular nothing here controls large genus, improves a Khovanov rank or crossing threshold, or changes the through-$N$ count of oriented prime exceptions. No exclusion relative to the frozen comparison class is asserted.
