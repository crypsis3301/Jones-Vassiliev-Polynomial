# Ordinary Jones congruences and a fixed third-color obstruction

We work with classical knots and reduced, zero-framed colors $J_2=V$ and $J_3$, both normalized to one on the unknot $U$. Congruences of Laurent polynomials mean congruences of **all** coefficients.

**Theorem.** For every $r,d\ge1$ there are infinitely many pairwise distinct prime knots $K$ presented by four-braids such that

* $V_K\ne1$ and $V_K\equiv1\bmod 30^r$,
* all finite-type invariants through degree $d$ agree on $K$ and $U$,
* $(q+1)^{d+1}$ divides $V_K(q)-1$ over the integers, so in particular $\det K=1$,
* $J_3(K)\not\equiv1\bmod p$ for **each** $p=2,3,5$.

In fact, the following three evaluations are fixed, independently of $r,d$ and of the member of the family. In each row $x$ is the class of the indeterminate in the indicated field, and $q=x^2$.

| Field | Defining polynomial | $J_3(K;x^2)$ | Integer encoding |
|---|---|---|---|
| $\mathbb F_{32}$ | $x^5+x^2+1$ | $x+x^2+x^4$ | 22 |
| $\mathbb F_{27}$ | $x^3-x-1$ | $2+x^2$ | 11 |
| $\mathbb F_{125}$ | $x^3+x+1$ | $x+3x^2$ | 80 |

The integer encodes the coefficients in ascending degree as the digits from least to most significant in base $p$. The theorem gives a sequence along which the ordinary polynomials approach one simultaneously in the three coefficientwise congruence filtrations, with increasing Taylor agreement at both real points. The three third-color evaluations stay fixed away from one. The knots vary, and none has ordinary polynomial one.

## 1. Two braid generators

Use the four-strand words and the unreduced Burau matrices $\rho$ of [Two applications, modular four-braid closures](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/blob/86ed3865ded031693776f7a9decb3c9e98f73b95/01-applications/JVP_applications.tex#L485). The exact [word definitions](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/blob/86ed3865ded031693776f7a9decb3c9e98f73b95/01-applications/JVP_check.py#L10) also serve as inputs to the scripts. Write

$$
 W=W_{30},\qquad B=(\sigma_1\sigma_3^{-1})^2,\qquad P=\sigma_1\sigma_2\sigma_3.
$$

Both $W$ and $B$ are pure of writhe zero and have trivial image under the fold identifying $\sigma_3$ with $\sigma_1$. For $W$ this follows from the commutator construction using $F=\sigma_1\sigma_3^{-1}$ and the permutation check. Also $\rho(W)-I$ has coefficient content 30. For every pure braid $Y$ in the fold kernel the four-strand trace formula gives

$$
 (1+q)(V_{\widehat{YP}}-1)
     =q(1+q+q^2)\,\mathrm{tr}((\rho(Y)-I)\rho(P)).
 \tag{1}
$$

Here $P$ closes to $U$, and $YP$ closes to a knot by its permutation. The block of $\rho(\sigma_i)$ is $\left(\begin{smallmatrix}1-q&q\\1&0\end{smallmatrix}\right)$.

## 2. A finite calculation

Specialize the dimension-three braid action at the three fields of the table and take the product of the resulting representations, denoted by $\pi$. We give the conventions to make the finite certificate reproducible.

For the ordinary two-dimensional space, use the crossing $I+x e$ after removing the scalar bracket factor, with $e$ zero on $00,11$ and matrix $\left(\begin{smallmatrix}-x&1\\1&-x^{-1}\end{smallmatrix}\right)$ on $01,10$. The inverse uses $x^{-1}$ in place of $x$. Restrict a doubled crossing, with local letters $2,1,3,2$ of the given sign, to the tensor product of the spaces with bases $00,01+x\,10,11$. Each space is the kernel of $e$, hence the image of the two-strand Jones–Wenzl projector. These matrices preserve the sum $w$ of the four basis indices $0,1,2$. The weight spaces have dimensions the coefficients of $(1+z+z^2)^4$, at most 19.

For a word of writhe $a$ closing to a knot, sum the block traces with weights $q^{4-w}$ and multiply by $q^a/(q+1+q^{-1})$. Indeed the ordinary trace weights are $-x,-x^{-1}$ and thus the projected weights are $q,1,q^{-1}$. Zero framing of the doubled knot uses $-2a$ internal crossings acting as the identity on this subspace. The doubled writhe then equals $2a$, and the removed scalar and normalization together give $x^{2a}$. The quantum dimension is nonzero in all three fields. This is the convention of [verify.py](verify.py).

For a field size $s=p^b$ in the table, a common exponent for the invertible matrices on these weight spaces is

$$
 E_s=p^{\lceil\log_p19\rceil}\ \mathrm{lcm}_{1\le j\le19}(s^j-1).
$$

Indeed each eigenvalue has degree at most 19 and every unipotent Jordan block has size at most 19. Put $E=\mathrm{lcm}(E_{32},E_{27},E_{125})$, and let $n_*$ be its part supported on $2,3,5,13,31$. The exact checks in [powers.py](powers.py) and [recheck.py](recheck.py) give

$$
 n_*=2^6 3^4 5^2 13^2 31=678974400.
$$

They give $\pi_s(B)^{s-1}=I$ in each field. The table above is the trace evaluation on $[W^{n_*},B]P$ with $[a,b]=aba^{-1}b^{-1}$. The two computations use respectively a full quantum trace and partial traces with an open strand. See [full output](powers.txt) and [independent output](recheck.txt). The large powers are computed by matrix squaring.

## 3. Keeping the three evaluations at arbitrary depth

Write $M=E/n_*$. Choose $N>0$ divisible by $30^r n_*$ and congruent to $n_*$ modulo $M$. This is possible by coprimality. Then $N\equiv n_*\bmod E$, so $A=\pi(W^N)$ has order dividing $M$. The order of $T=\pi(B)$ divides $\mathrm{lcm}(31,26,124)$, coprime to $M$.

Put $H=\langle W^N,B\rangle$ and $G=\pi(H)$. Write $\gamma_1 H=H$ and $\gamma_{i+1}H=[\gamma_i H,H]$. For every $l\ge2$ there is an $h_l\in\gamma_l H$ with

$$
                         \pi(h_l)=[A,T].
 \tag{2}
$$

Indeed $G/\gamma_lG$ is finite nilpotent. Its elements of coprime orders commute by its decomposition into Sylow subgroups, so $[A,T]\in\gamma_lG$. Surjectivity maps $\gamma_lH$ onto $\gamma_lG$. This is the step allowing the finite-field calculation to survive arbitrarily many vanishing finite-type orders.

In the ordinary representation $\rho(W^N)\equiv I\bmod30^r$. For each prime $p\mid30$, raising $I+p^aX$ to the $p$th power increases the divisibility by at least one for $a\ge1$. Thus the image of $H$ modulo $30^r$ is cyclic, generated by the image of $B$. Equation (1) gives the desired congruence for every $Y\in\gamma_2H$. Multiplication by $1+q$ is injective even over the residue ring since it is monic.

## 4. Two consequences of lower central depth

For $Y\in\gamma_l H$, $Y-1$ belongs to the $l$th power of the augmentation ideal of $\mathbb Z[H]$, by expanding commutators. Each difference $g-1$ for $g\in H$ is a sum of single crossing differences since $g$ is pure and imposing $\sigma_i^2=1$ gives the symmetric group. Products give at least $l$ distinguished crossing differences. On closing with $P$ all resolutions are knots. Consequently all finite-type invariants of degree less than $l$ agree with $U$. Also $\rho(g)(1)=I$, so $\rho(Y)-I$ is divisible by $(q-1)^l$.

At $q=-1$ use the flag

$$
 0\subset\langle v\rangle\subset D\subset\mathbb Q^4,\qquad
 v=(1,1,1,1)^t,\qquad D=\ker(1,-1,1,-1).
$$

The generators fix $v$ and preserve the displayed covector. On $D$, $(\rho(\sigma_1)-\rho(\sigma_3))z=(z_1-z_2)v$ at $-1$. Thus the action on $D/\langle v\rangle$ factors through the fold. Every $\rho(g)(-1)-I$ for $g\in H$ lowers this flag. Any product of three such differences vanishes, so each triple over the Laurent ring supplies a factor $q+1$. The augmentation ideal argument gives

$$
 (q+1)^{\lfloor l/3\rfloor}\ \mid\ \rho(Y)-I .
$$

One factor is lost in (1). This explains the simultaneous agreement at $-1$.

## 5. Ensuring nontriviality and infinitely many distinct knots

Fix an odd $j\ge3d+5$ and take $h=h_{j+8}$ from (2). Define

$$
 T_0=W^N,\qquad T_{i+1}=[T_i,B],\qquad
 Y_k=h T_j^{kE},\qquad K_k=\widehat{Y_kP}\quad(k\ge1).
$$

Since $T_j\in\gamma_{j+1}H$ and $\pi(T_j)^E=I$, all conclusions of Sections 2–4 hold. In particular $\lfloor(j+1)/3\rfloor-1\ge d+1$.

For clarity, the exact first nonzero term is computed here. Use the orthogonal directions $(1,1,-1,-1)$, $(1,-1,1,-1)$, $(1,-1,-1,1)$ complementary to $v$ at one. In these coordinates the leading coefficient of $\rho(W)-I$ at degree seven in $q-1$, that of $\rho(B)-I$ at degree one, and $\rho(P)(1)$ are respectively

$$
 M_7=\begin{pmatrix}15360&30720&69120\\30720&-15360&-15360\\69120&-15360&0\end{pmatrix},\quad
 L=\begin{pmatrix}0&0&0\\0&0&2\\0&2&0\end{pmatrix},\quad
 R=\begin{pmatrix}0&0&1\\0&-1&0\\-1&0&0\end{pmatrix}.
$$

The coordinates are obtained by applying the Hadamard matrix $H_4$ with rows $v^t$ and the three displayed directions and its inverse $H_4/4$. The leading differences kill $v$ and have image in its orthogonal complement since the Burau action fixes $v$ and preserves $(1,q,q^2,q^3)$. These integer computations can also be checked on the unreduced matrices in [powers.py](powers.py).

Set $X_0=M_7$ and $X_{i+1}=X_i L-L X_i$. Expanding the commutator at one gives coefficient $NX_j$ at degree $7+j$ for $\rho(T_j)-I$, with all earlier coefficients zero. For odd $j$, $X_j$ is skew-symmetric. Its first row equals the first row of $M_7 L^j$, so

$$
 \mathrm{tr}(X_j R)=-2(X_j)_{13}=-2\cdot 30720\cdot 2^j.
$$

The factor $h$ cannot affect this term by Section 4. Equation (1) gives the first nonzero coefficient of $V_{K_k}-1$ at order $7+j$ as

$$
                -92160\cdot 2^j N k E .
$$

This distinguishes all $K_k$ and the unknot. Finally, by [Birman and Menasco's braid-index formula](https://researchconnect.buffalo.edu/en/publications/studying-links-via-closed-braids-iv-composite-links-and-split-lin/), a composite knot presented on at most four strands must have a nontrivial two-braid factor. Such a factor is a $(2,m)$ torus knot of determinant $|m|>1$, contradicting multiplicativity and $\det K_k=1$. This proves primeness and completes the theorem.

The proof uses only finite matrix certificates and algebraic existence of the lifts in (2). It provides no small crossing bound. It rules out a uniform inference from the prescribed congruences and finite-type data to any one of the three third-color congruences. Exact equality for one fixed knot is a separate question.
