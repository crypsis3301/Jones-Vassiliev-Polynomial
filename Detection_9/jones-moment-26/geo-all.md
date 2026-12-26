# Two perturbative expansions for every knot

The identities (1) of [geo.md](geo.md) actually hold for **every oriented classical knot**. This note removes the input class assumption from the expansion and the single even cable calculation there. The positivity of $C$ was specific to the inputs used in that proof.

## At $-1$ the odd-color coefficients are finite type in all degrees

For each fixed odd dimension $n$, the coefficient of $h^j$ in $J_n(K;-e^h)$ is a rational Vassiliev invariant of degree at most $j$. The same statement at $e^h$ holds in every dimension. Here the Jones variable is $q$, the quantum dimension $[n]$ uses $v=q^{1/2}$ and the color is reduced and zero framed.

Use [Garoufalidis–Lê, Appendix A.2–3](https://letu.math.gatech.edu/Papers/Nahm_Sum.pdf#page=50). In their notation the highest weight is $\lambda=n-1$. Work in the canonical weight basis $u_i$ over Laurent series in $h^{1/2}$, $0\le i\le\lambda$. The generators act by
$$
 E u_i=[n-i]u_{i-1},\quad F u_i=[i+1]u_{i+1},\quad H u_i=(\lambda-2i)u_i
$$
with zero vectors outside the range. The unframed crossing consists of a flip, a scalar $v^{-\lambda(\lambda+2)/2}$, a diagonal $v^{H\otimes H/2}$ and the finite sum with terms
$$
 v^{k(k-1)/2}\frac{(v-v^{-1})^k}{[k]!}\, E^k\otimes F^k .
$$

For $v=i\exp(h/2)$ and $n$ odd, every positive even quantum integer has a simple zero and every positive odd one is a unit. Replace $u_i$ by $h^{-1/2}u_i$ at odd indices, leaving the even indices unchanged. An arrow from an even index to an odd one acquires $h^{1/2}$. An arrow from an odd index to an even one acquires $h^{-1/2}$ but started with a coefficient divisible by $h$. Thus all entries of each of $E,F$ are $O(h^{1/2})$. Each summand with $k\ge1$ has order at least $k-\lfloor k/2\rfloor\ge1$. The diagonal at $h=0$ has entries in $\{1,-1\}$ because the weights are even. It is symmetric in the two factors. The framing scalar is one there since $\lambda(\lambda+2)/2$ is a multiple of four. The constant crossing is consequently a signed flip squaring to one. Its inverse has the same constant term and the two crossings differ by $O(h)$. The trace uses a diagonal power of $v^H$, unchanged by this basis change, and division by $[n]$ is regular. At $v=\exp(h/2)$ one instead uses the original basis directly. Then $[k]!$ is a unit and $(v-v^{-1})^k$ has order $k$.

Write a singular knot with $d$ double points as a closed singular braid by [Birman's theorem, quoted as Theorem 2.2 here](https://numdam.org/item/10.5802/aif.2419.pdf#page=6). Alternating the resolutions replaces the $d$ corresponding crossings by differences. The quantum trace therefore has order at least $d$. The basis change is legitimate on the punctured formal disk and the normalized answer is the ordinary reduced Laurent polynomial, so the bound applies to its rational expansion. This proves the assertion. At $h=0$ the constant invariant equals one by the unknot. The logarithmic coefficients are finite type of the same respective degree bounds by the product rule for finite type invariants (assign each crossing difference to one factor by telescoping). They are additive on connected sums.

## Four test knots suffice through order four

The rational vector space of additive invariants of degree at most four has dimension at most four. Indeed the unframed weight-system dimensions through degree four are $1,0,1,1,3$ in [Bar-Natan, p. 34, row $G_mW$](https://www.math.toronto.edu/~drorbn/papers/OnVassiliev/OnVassiliev.pdf#page=34). The symbol injection bounds the total dimension by six. The constant one and $a_2^2$ are independent modulo additive invariants, by evaluating at the unknot, a trefoil and the sum of two trefoils.

Define $A,B$ for every knot using the $n=2$ ordinary logarithm at $e^h$, dividing the coefficients in orders two and three by $M(2)=3/4$. Define $C,D$ by solving for the coefficients $CM(n)^2+DM(n)$ in order four at $n=2,3$. All four functions are additive and of degree at most four. The values below follow from the computations in [geo.md](geo.md), with the same choice of handedness.
$$
\begin{array}{c|rrrr}
 &A&B&C&D\\\hline
 F & 4&0&28/3&-34/3\\
 T_{2,3}&-4&-8&20/3&-62/3\\
 T_{2,-3}&-4&8&20/3&-62/3\\
 T_{2,5}&-12&-40&52&-174
\end{array}
$$
The two trefoils separate $B$. After ignoring that column, adding the first two rows gives $(0,16,-32)$ and subtracting three times the second row from the last gives $(0,32,-112)$. These are independent. Thus evaluation on these four knots is injective on the space of additive invariants of degree at most four.

For each fixed $n$ both sides of each coefficient identity in [geo.md, (1)](geo.md) lie in this space and agree on the four knots. This proves (1) without restrictions on the knot. In particular, with the same notation,
$$
 \log J_n(K;-e^h)=3AMh^2+9BMh^3+
 (15CM^2+(27D-6C)M)h^4+O(h^5)
 \qquad (n\text{ odd}).
$$
By [Melvin–Morton–Rozansky in the analytic form of Garoufalidis–Lê, Theorem 1.3](https://arxiv.org/pdf/math/0508100), $C/16=[h^4](-\log\Delta_K(e^h))$, by taking $h/n$ in the first expansion and passing to the coefficient limit. Near zero the logarithm is legitimate by uniform convergence on a sufficiently small disk.

## Consequences without any second filling

For any unit $K$, $A=B=0$ and $D=-3C/4$, while $C=-16a_4(K)$ with $a_4$ the fourth Conway coefficient. For every odd $n$ the expansion becomes
$$
 J_n(K;-e^h)=1-16 a_4(K)M(15M-105/4)h^4+O(h^5).
$$
For $n=3$ this recovers the coefficient $-120a_4$ in [the earlier ribbon paper](../../Detection_1/JVP_ribbon.tex#L185). It imposes no vanishing of $a_4$ on an arbitrary unit.

There is a stronger constraint for **every even winding cable presentation of a unit**. The immediate companion $X$ must have $A=B=C=D=0$, and hence $a_2(X)=a_4(X)=0$. Indeed the meridian coefficient is $\pm1$ by determinant one. Equations (2), (3), (5) and (6) of [geo.md](geo.md) now apply with $Q=1$ to arbitrary $X$. The contradiction if $C\ne0$ uses only $3p^2/4-p^2-1\ne0$, regardless of sign. With $C=0$, (5) gives $D=0$. The same vanishing holds for the initial input of any chain of meridian-$\pm1$ cables containing an even winding whose final output is a unit. Take the outermost even step and apply the same equations with $Q$ the remaining odd winding product, then descend through (2)–(3).

These statements do not require the companion itself to be a unit. There is no proof here that any even cable presentation exists for an arbitrary exception, or that fourth-order constraints imply the whole Jones identity. The all-degree finite type property at $-1$ likewise does not recover all odd-colored coefficients from the ordinary Jones polynomial.


## Recovery from one ordinary cable polynomial

For any fixed even $p\ge2$ and any $r$ coprime to $p$, the ordinary Jones polynomial of $C_{p,r}X$ determines **every rational finite type invariant of $X$ through degree four**. In fact the coefficients through degree four at $+1$ and through degree three at $-1$ suffice. This includes $r$ different from $\pm1$.

Compare two inputs $X,Y$ with equal indicated cable data, and write $\delta$ for the difference on inputs. Equation (2) of [geo.md](geo.md) yields $\delta A=\delta B=0$. Therefore the only fourth-order differences in the logarithms of the input colors at $+1$ are $\delta C\,N^2+\delta D\,N$. With dimension two on the output, the weights in the cabling sum at $+1$ are $(p+1)/2,(1-p)/2$ on
$$
 N_+=(p^2+2p)/4,\qquad N_-=(p^2-2p)/4 .
$$
Their first and second weighted moments are $3p^2/4$ and $(3p^2/4)(5p^2/12+1/3)$. Hence
$$
 0=\delta D+(5p^2/12+1/3)\delta C.
$$
At $-1$ the input colors are odd. The degree-four differences are $15\delta C\,N^2+(27\delta D-6\delta C)N$. The outside dimension has a simple zero. After removal of a common nonzero phase the two unreduced terms take opposite signs, exactly as in (6) of [geo.md](geo.md) for any odd $r$. Thus equality through degree three gives the difference of the two degree-four expressions at $N_+,N_-$ equal to zero. Since $N_+-N_-=p$ and $N_++N_-=p^2/2$,
$$
 0=27\delta D+(15p^2/2-6)\delta C .
$$
Elimination yields $-15(p^2/4+1)\delta C=0$. Consequently all four additive coordinates agree. They span the additive subspace, and adjoining $1$ and $A^2$ spans all invariants of degree at most four by the dimension bound above. This proves the assertion.

The ordinary polynomial of $X$ alone does not supply the two cable coefficients used here. This recovery result does not convert $V_X=1$ to $V_{C_{p,1}X}=1$.
