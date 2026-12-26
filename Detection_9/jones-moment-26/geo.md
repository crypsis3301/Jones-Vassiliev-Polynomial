# A restriction on the exterior of every prime Jones unit

Research draft at [9886e08](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/tree/9886e08473f894aaa4a4941c458e15037a510631) and local Notes 01–25. I wrote my initial proposal in [geo-initial.md](geo-initial.md) before reading the archive. [Note 07](../support/explore-opening.md), [Note 10](../jones-moment-10/README.md) and [Note 25](../jones-moment-25/unit.md) already isolate its missing step. A single unit fixes one closure, whereas the opposite twists require cancellation of the other bracket channels. There is no proof of that cancellation here. The result below takes a different approach.

A unit is an oriented classical knot $K\subset S^3$ with ordinary Jones polynomial $V_K=1$. Write $\mathcal V$ for the total hyperbolic volume of the pieces of an exterior, as in [Note 17](../jones-moment-17/curvature17.tex#L771). Put $F=4_1$ and $v_3$ equal to the volume of the regular ideal tetrahedron.

**Claim.** Each nontrivial prime unit $K$ satisfies one of the following alternatives.

* $\mathcal V(E(K))>3.07$.
* $\mathcal V(E(K))=2v_3$. The only hyperbolic piece is $E(F)$. There is a companion torus for $F$ of absolute winding $W$, where $W$ is even and $W\ge18$. The outermost operation is an odd cable with winding at least three. There are two even cables in different branches of the decomposition. In particular
  $$
  (3-t^W-t^{-W})\mid \Delta_K(t),\qquad
  g(K)\ge W+6,\qquad
  H_1(\Sigma_{2W}(K);\mathbb Z)\twoheadrightarrow(\mathbb Z/5)^W .
  $$

In the second case the Alexander polynomial has Mahler measure $(3+\sqrt5)/2$, since all other factors are torus knot polynomials evaluated on powers. The statement applies factor by factor to any unit, by Jones multiplicativity, additivity of span and the value and derivative at one. No second filling, prior restriction on a diagram, or bound on bridge or genus is assumed. This is a restriction on hypothetical exceptions. It does not prove detection, finiteness, a strict exclusion against the full archived comparison, or a new crossing or Khovanov threshold.

## Reduction from the exterior

Suppose the volume is at most $3.07$. The exterior has positive volume by [Note 17, Theorems 6–7](../jones-moment-17/curvature17.tex#L751). By [Gabai, Haraway, Meyerhoff, Thurston and Yarmola, Theorem 1.5](https://arxiv.org/pdf/2109.14570#page=6), all orientable cusped hyperbolic pieces this small have one cusp, and the least volume is $2v_3>2$. Thus exactly one hyperbolic piece occurs. The rooted description of knot exteriors in [Sakuma, §3](https://arxiv.org/pdf/2002.00564#page=21), also used in [Note 17](../jones-moment-17/curvature17.tex#L383), now builds the knot by sums and cablings from the unknot and one hyperbolic knot $H$. Indeed each nonterminal vertex has at least two boundary tori, hence is Seifert fibered. A one-cusp hyperbolic piece occurring at a leaf or alone is a knot exterior in $S^3$.

[McCoy, Theorem 2.1 and §3](https://www.cambridge.org/core/journals/canadian-mathematical-bulletin/article/characterizing-slopes-for-the-237pretzel-knot/EB3E41FC1A7EAEA1866B0A65910EB271) gives only $4_1,5_2,12n242$, up to mirror and reversal. Their Conway coefficients $a_2=[h^2]\Delta(e^h)$ are $-1,2,12$, respectively. For a cable $C_{p,r}$ take winding $p\ge2$ and meridian coefficient $r$ coprime to $p$. The satellite Alexander formula gives
$$
a_2(C_{p,r}X)=p^2a_2(X)+(p^2-1)(r^2-1)/24 .
$$
This follows by expanding the symmetrized torus polynomial, and $a_2$ adds under sum. A unit has $a_2=0$ since $[h^2]V(e^h)=-3a_2$ as in [Detection 1](../../Detection_1/JVP_unity_extensions.tex#L74). Only $F$ remains possible. Every nontrivial graph knot has $a_2>0$ by the same recursion. Discard all trivial summands and trivial presentations of the unknot. Since $F$ itself has determinant five, the prime output must end in a cable.

## Two expansions through degree four

Write $J_n$ for the reduced zero-framed Jones color of dimension $n$, $J_2=V$ up to variable inversion. Let $M=(n^2-1)/4$. For a knot formed by arbitrary sums and cablings from $F$ and the unknot, there are four rationals $A,B,C,D$ satisfying
$$
\begin{aligned}
 \log J_n(e^h)&=AMh^2+BMh^3+(CM^2+DM)h^4+O(h^5),\\
 \log J_n(-e^h)&=3AMh^2+9BMh^3+
       (15CM^2+(27D-6C)M)h^4+O(h^5)\qquad(n\text{ odd}).
\end{aligned} \tag{1}
$$
In the first line $n$ is any positive integer. In particular $A=-4a_2$. Also $C>0$ if $F$ occurs. On a mirror $B$ changes sign.

For $F$ the coefficients are $(4,0,28/3,-34/3)$. Indeed the [Habiro–Lê formula, given by Murakami](https://math.ac.vn/uploads/files/0803219.pdf#page=15) reads
$$
  J_n(F;q)=\sum_{k=0}^{n-1}\prod_{j=1}^k(q^n+q^{-n}-q^j-q^{-j}).
$$
At $q=e^h$ keep the terms through $k=2$. At $q=-e^h$ for odd $n$, each odd $j$ supplies order two, so keep through $k=4$. Terms beyond the original range vanish because of $j=n$. The fourth-order terms before taking logarithms are $(52M^2-34M)/3$ and $212M^2-362M$, respectively. The unknot has all four coefficients zero, and reduced colors multiply on sums.

Here is a derivation for cabling that also specifies all needed signs. Put $D_n^{\rm un}=[n]J_n$ with $[n]=(q^{n/2}-q^{-n/2})/(q^{1/2}-q^{-1/2})$, and extend by $D_{-n}^{\rm un}=-D_n^{\rm un}$. By [Kalfagianni–Tran, equation (3)](https://arxiv.org/pdf/1501.01574#page=11),
$$
 D_n^{\rm un}(C_{p,r}X)=
 \sum_{k=-(n-1)/2}^{(n-1)/2}q^{rH}D_{2pk+1}^{\rm un}(X),
 \quad H=pM-pk^2-k,\quad N=M(2pk+1)=p^2M-pH ,
$$
where $M(j)=(j^2-1)/4$. The sum is in steps of one. The two calculations use weights $(2pk+1)/n$ at $+1$ and $(-1)^{(n-1)/2+k}$ at $-1$ with $n$ odd. In the latter case $q^{1/2}=i e^{h/2}$, $M$ is even and $p+r(p+1)$ odd, which gives the stated sign after dividing by the outside dimension. In each case these weights sum to one. Call the weighted sum $E$. The log of the dimension divided by its constant is
$$
 uMh^2+(vM^2+wM)h^4+O(h^6)
$$
with $(u,v,w)=(1/6,-1/180,-1/360)$ and $(1/2,-1/12,-1/24)$ respectively, by expanding the hyperbolic sine or cosine quotient.

For both weights $EH=0$. Put $\kappa_j=E H^j$ for $j=2,3$ and $\kappa_4=E H^4-3\kappa_2^2$. The rows in the same order are
$$
\begin{array}{c|cc}
  & +1 & -1\\ \hline
 \kappa_2 & -(p^2-1)M/3 & -(p^2-1)M\\
 \kappa_3 & p\kappa_2 & 3p\kappa_2\\
 [M^2]\kappa_4 & 2(p^4-1)/15 & 2(p^4-1)\\
 [M]\kappa_4 & -(p^2-1)(9p^2-1)/15 & -(p^2-1)(17p^2-1)
\end{array}
$$
These identities follow by summing powers, or by polynomial interpolation as justified in the [exact check](geo-check.py). The last row is important for the $-6C$ in (1).

For either row let $(a,b,c,d)$ denote its four input logarithmic coefficients. Put $\alpha=a+u$, $\gamma=c+v$. After extracting the deterministic terms using $N=p^2M-pH$, the remaining exponent inside $E$ is
$$
 (rh-p\alpha h^2-pb h^3)H+
 (\gamma p^2 H^2-(2\gamma p^3 M+p(d+w))H)h^4+O(h^5).
$$
Taking the logarithm after summation adds
$$
 \frac{\kappa_2}{2}(rh-p\alpha h^2-pb h^3)^2+
 \frac{\kappa_3}{6}(rh-p\alpha h^2)^3+
 \frac{\kappa_4}{24}r^4h^4+\gamma p^2\kappa_2 h^4
 \pmod{h^5}.
$$
The deterministic term in degree four after division by the outer dimension is $(p^4\gamma-v)M^2+(p^2(d+w)-w)M$. Substitution gives
$$
\begin{aligned}
 A'&=p^2 A-(p^2-1)(r^2-1)/6,\\
 B'&=p^2 B+pr(p^2-1)(A/3-(r^2-1)/18),\\
 C'&=p^4 C+(p^4-1)(r^4-1)/180 .
\end{aligned} \tag{2}
$$
The second row gives $3A',9B',15C'$. For the linear coefficient in $M$ at order four, the second row minus 27 times the first gives
$$
 -6p^2 C-6p^2(p^2-1)C-(p^4-1)(r^4-1)/30=-6 C' .
$$
This proves (1) and positivity by induction. When $A=B=0$ and $|r|=1$, the first row also gives
$$
 D'=p^2 D-p^2(p^2-1)C/3 . \tag{3}
$$

## The even cables first encountered from the root

On each branch starting at the output, stop at its first even-winding cable, if present. Call these cables indexed by $i$ the selected cables and denote them by $C_{p_i,\epsilon_i}X_i$. The input containing $F$ must be under one of these cables, indexed by $0$, since odd windings retain the factor $\det F=5$. The determinant formula for a cable follows by evaluating the satellite Alexander formula at $-1$. Thus $\epsilon_i=\pm1$, and every cable above or outside the selected ones has both parameters odd. Let $Q_i$ be the product of the odd windings from the selected cable to the output, excluding the selected winding itself. Set $W=Q_0 p_0 L$, where $L$ is the winding product from $F$ to $X_0$. This is the absolute winding about $F$ by multiplicativity of winding under nesting.

Write $c_i=-6A(X_i)=24a_2(X_i)$ and $e_i=-18B(X_i)$, which are the $c,e$ of [Note 17, §§8–10](../jones-moment-17/curvature17.tex#L420) by (1). Each $i\ne0$ has $c_i\ge24$ and $4|e_i|\le c_i^2$ by the graph-knot bound there. The recursions for the selected step and for all further odd steps from that note apply even when $c_0$ is negative. They use only the first two nonconstant coefficients of (1) for the odd input colors.

For clarity, if
$$
 \log J_{2m}(-e^h)=u h-(\mathcal C/2+ f(m^2-1))h^2+O(h^3),
$$
the triple $(u,f,\mathcal C)$ after a selected step is
$$
 \left(\epsilon_i p_i c_i/2,\ p_i^2 c_i/2,\
 p_i^2 c_i(c_i-1)/4-\epsilon_i p_i e_i\right).
$$
Sums add triples. An odd step with parameters $p,r$ and $R=(p^2-1)(r^2-1)$ sends them to
$$
 \left(u,\ p^2 f+R/6,\ \mathcal C+\tfrac32(p^2-1)f+R/4\right).
$$
Consequently $\mathcal C-\frac32 f$ is unchanged by those odd steps. Let $S\ge0$ sum $R$ over those odd steps, each multiplied by the square of the product of all windings farther toward the output. At a unit $24a_2=u=\mathcal C=0$, whence
$$
\begin{aligned}
 0&=S+\sum_i Q_i^2 p_i^2 c_i,\\
 0&=\sum_i \epsilon_i p_i c_i,\\
 S/2&=\sum_i \left(p_i^2 c_i(c_i-4)/4-\epsilon_i p_i e_i\right).
\end{aligned} \tag{4}
$$
Indeed $f=S/6+\sum_i Q_i^2 p_i^2 c_i/2=-S/3$. All summands on the last line other than the zeroth are strictly positive by $4|e_i|\le c_i^2$ and $p_i\ge2$.

## Why one selected cable cannot suffice

If only cable 0 is selected, (4) gives $c_0=0=S$. Every further operation is therefore a cable with meridian coefficient $\pm1$ or a sum with an unknot. In particular the only remaining nontrivial operations form a chain. Write $p=p_0,\ Q=Q_0,\ P=pQ$ and denote the coefficients of $X_0$ by $A,B,C,D$. Equation (2) and $V_K=1$ give $A=B=0$. At every cable in this chain $A$ and $B$ remain zero. By telescoping (2) and (3), the final pair is
$$
 C_K=P^4 C,\qquad D_K=P^2D-P^2(P^2-1)C/3 .
$$
At $n=2$, $\frac34 C_K+D_K=0$ by unity. Hence
$$
 D=-(5P^2/12+1/3)C . \tag{5}
$$

Now expand at $-1$ at the selected cable. The odd input colors differ from their unknot values first by
$$
 (15C N^2+(27D-6C)N)h^4+O(h^5).
$$
For output color $2m$ the outside dimension has a simple zero. Thus the first output difference from the unknot is at order at least three. Write $k=j+1/2$ and use the functional
$$
 T(g)=\frac{1}{(-1)^{m-1}m}\sum_{j=-m}^{m-1}(-1)^j g(j+1/2).
$$
By reflection and taking successive endpoint differences, $T(1)=T(k^2)=T(k^4)=0$, $T(k)=1$ and $T(k^3)=M-1/2$. Thus $T(N)=p$ and $T(N^2)=2p^3(M-1/2)$. Using the combined phase $(-i)^{\epsilon_0}(-1)^j$ and $[2m]=-i(-1)^m m h+O(h^3)$, the coefficient of $h^3$ in the reduced color is
$$
 -\epsilon_0 p\big(27D-6C+30 C p^2(M-1/2)\big). \tag{6}
$$
Here we subtracted the unknot with the same chain, whose output remains the unknot. The result uses $q^{1/2}=i e^{h/2}$. The overall sign is immaterial.

Each subsequent odd winding $s$ acts on this affine function by replacing $M$ with $s^2M$. Indeed the constant weights at $-1$ after division of the even dimensions are $(2sk+1)/(2m)$, exactly the first row of the computation above, giving $E(N)=s^2M$. Since the inputs agree through degree two there are no lower-order cross terms. At the final color two, (6) must vanish with $M$ replaced by $3Q^2/4$. Substituting (5) gives
$$
 15 C\big(3p^2 Q^2/4-p^2-1\big)=0.
$$
This is impossible. We have $C>0$, and the bracket is negative for $Q=1$ and positive for odd $Q\ge3$.

## Lower bound on the winding

At least two selected cables occur. Thus $c_0<0$ by (4), the root is an odd cable by primality, and its winding $s\ge3$ divides every $Q_i$.

First suppose $p_0=2$ and $Q_0=s$. The first two lines of (4) give
$$
 4s^2|c_0|\ \ge\ \sum_{i\ne0}Q_i^2 p_i^2 c_i
 \ \ge\ 2s^2\sum_{i\ne0}p_i c_i
 \ \ge\ 4s^2|c_0|.
$$
Equality requires $S=0$, every $Q_i=s$, every $p_i=2$ and all $\epsilon_i$ equal. There are no other nontrivial operations outside these cables except sums and the root. We have $\sum_i A(X_i)=0$ and (2) then gives $0=B(K)=4s^2\sum_i B(X_i)$, since the root meridian coefficient is $\pm1$. Thus $\sum_i e_i=0$. The last line of (4) becomes $0=\sum_i c_i^2$, a contradiction.

If $W<18$, the decomposition $W=Q_0 p_0 L$ with $Q_0$ odd and divisible by $s\ge3$ forces $Q_0=3,5,7$, and hence $Q_0=s$. The preceding contradiction leaves only $p_0=4,Q_0=3,L=1$. Then $X_0$ is $F$ summed with graph knots. Since $c_0<0$ and $a_2(F)=-1$, none of these can be nontrivial. So $c_0=-24,e_0=0$. In (4), the first line gives $S/2\le 3^2p_0^2\cdot24/2$ and the last line gives $S/2\ge p_0^2\cdot24\cdot28/4$, a contradiction. This proves $W\ge18$.

## Topological consequences and gap

The Alexander formula gives the displayed factor and Mahler measure, and its breadth is at least $2W+12$. Indeed an incomparable selected cable has a nontrivial graph companion of Alexander breadth at least two and its polynomial is evaluated at an exponent at least $2s\ge6$. Breadths of all factors add, and breadth is at most twice the Seifert genus.

On the figure-eight exterior the character for the $2W$-fold cyclic cover sends the meridian to $\pm W$. Thus the preimage consists of $W$ double exterior covers. On each, filling the doubled meridian gives a surjection on first homology to $H_1(\Sigma_2(F))=\mathbb Z/5$, annihilating the boundary since the lifted preferred longitude already bounds a lift of a Seifert surface. Take the direct sum and set the map to zero on the remaining parts of the branched cover. Mayer–Vietoris gives the asserted surjection, since any free summand from the incidence graph may be mapped to zero. Compare [Trial 25](../../Detection_7/jones-trial-25/03/forward-review.md).

The first unsupported step toward a stronger volume bound would be excluding several selected cables of unequal winding or with unequal products $Q_i$. The equalities in (4) do not give the preceding equality argument when $Q_0>s$ or $p_0>2$. And an exterior with volume above $3.07$ need have no cabling presentation at all. These are genuine gaps in using this method for the original conjecture. The [common-root obstruction](README.md) is independent. There is no deduction here that a required common zero exists at some cut of a hypothetical unit.


## Independent improvements for all cyclic covers

Let $K$ be any nontrivial unit, with $m$ nontrivial prime factors counted with repetition. Then
$$
 \mathcal V(\Sigma_2(K))>1.01749m,\qquad
 \mathcal V(\Sigma_n(K))/n>(1.01749/3)m\quad(n\ge2).
$$
For $n\ge13$ one has $\mathcal V(\Sigma_n(K))/n\ge 2v_3 m$, with equality exactly when every prime factor is in the second alternative above.

For the first two estimates take a prime factor $J$. The double and triple covers have hyperbolic pieces by [Note 17, §§16–17](../jones-moment-17/curvature17.tex#L795). If any such piece has boundary, its volume is at least $2v_3$. Otherwise the cover is itself closed hyperbolic, by irreducibility. The three closed orientable hyperbolic manifolds through volume $1.01749$ in [Gabai et al., Theorem 1.6](https://arxiv.org/pdf/2109.14570#page=6) have first homology orders $25,5,18$. For Weeks and Vol3 see [Agol–Culler–Shalen, p. 2297](https://msp.org/agt/2006/6-5/agt-v6-n5-p10-p.pdf#page=1), with Weeks identified also by its volume interval. Meyerhoff is $(5,1)$ surgery on the figure-eight.

The double cover has trivial first homology. For the triple cover the order is $\Delta_J(\zeta_3)^2$ by the cyclic-cover Alexander formula. Here $\zeta_3$ is a primitive cube root and $\Delta$ is symmetrized with value one at one. The Conway expansion has no quadratic term, hence $\Delta_J(\zeta_3)\equiv1\pmod9$, since $(\zeta_3^{1/2}-\zeta_3^{-1/2})^2=-3$. Thus the order is $1$ modulo nine, excluding all three. For any prime degree $p\ge5$ the stronger normalized lower bound $0.9372$ from Note 17 applies. Pass from a prime divisor of $n$ to $n$ using monotonicity of normalized volume under the cyclic branched covering maps. Then add over factors, exactly as in Note 17.

For $n\ge13$, [Note 17, large-degree estimate](../jones-moment-17/curvature17.tex#L851) gives a normalized lower bound strictly above $3.07(1-4\pi^2/169)^{3/2}>2v_3$ for each prime in the first alternative. For each prime in the second alternative the exterior root is Seifert fibered, so the normalized volume equals the exterior volume by the same proof.

Run `python3 -I jones-moment-26/geo-check.py` at the prototype root. The 600 raw-moment checks and 150 transfer checks are exact polynomial interpolations. The remaining checks are samples of the base case and (6). This is a self-reviewed derivation, without external review or a priority claim.
