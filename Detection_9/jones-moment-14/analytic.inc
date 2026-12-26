\np{A pole of the reciprocal Alexander polynomial}
Abbreviate $\Delta_K$ to $\Delta$. Write $f_n(z)=J_n(e^{z/n})$ and $\mathcal L_n(z)=f_n(z)f_n(-z)$. Near zero,
$\mathcal L_n$ converges locally uniformly to $1/\Delta(e^z)^2$. Suppose
$\Delta\ne1$. By symmetry and normalization $\Delta$ has at least two
terms, so it has a nonzero root. Thus the limit has a pole at some
$z_0$. What happens when our disk reaches past that pole?

\begin{theorem}\label{thm:alexander-growth}
If $\Delta(e^{z_0})=0$ and $R>|z_0|$, then for all sufficiently large $n$,
\[
  \left(\max_{|z|\le R}|f_n(z)|\right)^2
  \ \ge\ \max_{|z|\le R}|\mathcal L_n(z)|\ \ge\ e^{c_R n}
\]
for some $c_R>0$. Moreover for constants $a,A>0$ depending only on
$K$, at least $an$ roots of $J_n$, with multiplicities, satisfy
\[
  |1-\alpha|\le A/n,\qquad |\log|\alpha||\ge a/n .
\]
\end{theorem}

The point attaining the maximum can vary with $n$. In the $q$-plane
the maximum of $|J_n|$ on $|q-1|\le R/n$ also grows at least
exponentially. Apply the first bound with $|z_0|<R'<R$ and use
$|e^{z/n}-1|\le R'e^{R'/n}/n$ for $|z|\le R'$.

To detect exponential growth we will match a number of Taylor coefficients proportional to $n$.
Rozansky's rationality theorem gives the formal identity
\[
 J_n(e^w)=\sum_{k\ge0} R_k(e^{nw})w^k,\qquad
 R_k(t)=\frac{P_k(t)}{\Delta(t)^{2k+1}},
 \quad P_k\in\Q[t^{\pm1}],\quad P_0=1 .
\]
See \arx{math/0508100\#page=9}{Garoufalidis--L\^e, \S3.1, (10)}
for the identity at every color. Setting $w=z/n$ and stopping at $k=N$
gives agreement with $f_n$ through degree $N$ at zero. To use this on a
circle around $z_0$, we need bounds on the rational functions there
as $N$ grows. We first control the exponents of $P_k$.

\np{How far can the exponents move?}
We use the differential equations for loop coefficients as in
\arx{math/0306229\#page=8}{Garoufalidis, Theorem 3 and \S3},
working in $w=\log q$. By \arx{math/0309214\#page=3}{Garoufalidis--L\^e, Theorem 1},
$\sum_{j=0}^s a_j(q,q^n)J_{n+j}(q)=0$ for Laurent coefficients $a_j$
in $q^{1/2},t$, with at least one nonzero. Indeed, to pass from their unreduced
sequence to ours, multiply its $j$th coefficient by
$q^{j/2}t-q^{-j/2}$, clearing the common factor in the quantum
dimensions. Put $D=t\,d/dt$ and expand
\[
 \sum_{j=0}^s a_j(e^w,t)e^{jwD}=\sum_{\ell\ge0} w^\ell L_\ell,
 \qquad L_\ell=\sum_{p\in S} t^p B_{\ell,p}(D).
\]
Here $S$ is a fixed finite set of exponents and the $B_{\ell,p}$ are
polynomials. The operator annihilates $\sum_k R_k(t)w^k$. Indeed,
$e^{jwD}$ replaces $t$ by $te^{jw}$. After $t=e^x$ each homogeneous
part of the resulting series in $w,x$ vanishes on every line $x=nw$
for large integers $n$, hence vanishes identically. This proves the
identity in rational functions of $t$ since they are regular at $1$.

Some $L_b$ is nonzero. Otherwise testing on $t^m$, $0\le m\le s$,
gives a Vandermonde system with distinct nodes $e^{jw}$ forcing every
$a_j$ to vanish. For the first such $b$,
\[
 L_b R_k=-\sum_{i=1}^k L_{b+i}R_{k-i}.
\]
Let $p_*$ be the largest $p$ with $B_{b,p}\ne0$. If $R_k$ has leading
exponent $v$ at infinity, the left side has leading exponent $v+p_*$
unless $B_{b,p_*}(v)=0$. These exceptions form a fixed finite set.
Otherwise $v$ is at most the largest earlier exponent plus
$\max S-p_*$, since $D$ preserves each monomial line.
Ignoring zero functions gives an upper bound $O(k+1)$ by
induction. Inverting $t$ gives the opposite bound at zero. Clearing
$\Delta^{2k+1}$ leaves every exponent of $P_k$ in $[-C(k+1),C(k+1)]$.

\np{A factorial bound from the first colors}
For every compact $E\subset\{z:\Delta(e^z)\ne0\}$ we claim
\[
 \sup_{z\in E}|R_k(e^z)|\le C_E^{k+1}k! .
\]
This is a Gevrey bound of order one. We will interpolate in the reciprocal color to prove it near zero, then use the degree bound to extend it. The formal identity gives $[z^m]f_n(z)=b_m(1/n)$
for the polynomial
\[
 b_m(X)=\sum_{k=0}^m X^k [z^{m-k}]R_k(e^z).
\]
By \arx{math/0508100\#page=8}{Garoufalidis--L\^e, Theorem 2.2},
the $f_n$ are uniformly bounded on a fixed small disk. Cauchy's estimate
there gives $|b_m(1/n)|\le C^{m+1}$ for every $n$.

Interpolate at $1/i$, $1\le i\le m+1$. The Lagrange basis polynomial
$\lambda_i$ for node $1/i$ satisfies
\[
 \lambda_i(X)=\lambda_i(0)\prod_{j\ne i}(1-jX),\qquad
 |\lambda_i(0)|=\frac{i^m}{(i-1)!(m+1-i)!}\le C_1^{m+1},
\]
using $\binom m{i-1}\le2^m$ and $(m+1)^m/m!\le e^{m+1}$.
The product contributes at most $\binom mk(m+1)^k$ in degree $k$.
Since $(m+1)^k\le k!e^{m+1}$, this yields
\[
 |[z^{m-k}]R_k(e^z)|=|[X^k]b_m(X)|\le C_2^{m+1}k! .
\]
Summing over $m\ge k$ gives the claim on a small disk. Multiplying
by $\Delta(e^z)^{2k+1}$ gives the same form of bound for $P_k(t)$
on a fixed disk about $t=1$.

Multiply $P_k$ by $t^{\lceil C(k+1)\rceil}$ to get a polynomial of
degree $O(k+1)$. Cauchy's estimates at $1$ now bound each Taylor
coefficient by $C_3^{k+1}k!$. Evaluating those $O(k+1)$ terms on
$e^E$, undoing the monomial and dividing by $\Delta^{2k+1}$ costs
at most another exponential in $k+1$. This proves the claim.

\np{Carrying Taylor agreement around the pole}
Suppose the growth bound fails. Since $\mathcal L_n(0)=1$, along a subsequence
$\max_{|z|\le R}|\mathcal L_n|=e^{o(n)}$. Join zero to a small circle $\Gamma$
around $z_0$ by a path inside $|z|<R$ avoiding the zeros of $\Delta(e^z)$.
Take $\Gamma$ inside the disk, enclosing only this zero. Choose $r>0$
so the closed $4r$-neighborhood $E$ of path and circle stays in the
disk and avoids the zeros.

Set $N=\lfloor\eps n\rfloor$. On $E\cup(-E)$, free of poles by symmetry,
\[
 U_n(z)=\sum_{k=0}^N R_k(e^z)(z/n)^k
 \ \longrightarrow\ 1/\Delta(e^z)
\]
uniformly for sufficiently small fixed $\eps>0$. Indeed the factorial
bound gives the majorant $C(CR)^k k!/n^k$, whose successive ratios
through $N$ are at most $CR\eps<1/2$. The sum after $k=0$ is $O(1/n)$.

Thus $G_n=\mathcal L_n-U_n(z)U_n(-z)$ has modulus at most $e^{o(n)}$ on $E$,
and vanishes to order at least $N+1$ at zero by the formal identity. Schwarz's lemma gives
$|G_n|\le 2^{-N-1}e^{o(n)}$ on $|z|\le r$. Follow the path and traverse
$\Gamma$ in finitely many steps of diameter at most $r/2$. If the
bound on an $r$-disk is $e^{-bn+o(n)}$, Hadamard's three circles
at radii $r,2r,4r$ gives $e^{-bn/2+o(n)}$ on the next $r$-disk.
Hence $\mathcal L_n\to1/\Delta(e^z)^2$ uniformly on $\Gamma$.

Let $p$ be the order of the pole. Since $\mathcal L_n$ is entire, the leading Laurent coefficient yields the contradiction
\[
 0=\oint_\Gamma (z-z_0)^{p-1} \mathcal L_n(z)\,dz
 \ \longrightarrow\ \oint_\Gamma\frac{(z-z_0)^{p-1}}{\Delta(e^z)^2}\,dz
 \ne0 .
\]

\np{Which roots supply the growth?}
Fix one such $R$. In the product
\[
 \mathcal L_n(z)=\prod_\alpha\big(1+y_\alpha(2\cosh(z/n)-2)\big),
 \qquad y_\alpha=-\frac{\alpha}{(1-\alpha)^2},
\]
the multiplier of $y_\alpha$ is $O_R(n^{-2})$ throughout the disk.
Using $|1+w|\le e^{|w|}$ at a maximum gives
\[
 c_R n\le C_R n^{-2}\sum_\alpha |y_\alpha|,
 \qquad\text{so}\qquad \sum_\alpha |y_\alpha|\ge c n^3 .
\]

We bound the part supplied by distant roots. Write $v_\alpha=|1-\alpha|$
and let $N_n(v)$ count those with $v_\alpha\le v$. The degree and
coefficient bounds give $\log\max_{|z|\le S}|\mathcal L_n(z)|\le Cn(1+S)$.
Indeed the exponents in $J_n(q)J_n(q^{-1})$ have absolute value at
most $d_n=O(n^2)$ and the coefficient mass is at most $e^{Cn}$.

For $0<v\le1/2$ each counted root gives a zero $n\log\alpha$ of
$\mathcal L_n$ in $|z|\le 2nv$ by the principal logarithm. Distinct roots have distinct images and multiplicity is preserved in $f_n$, since the exponential has nonzero derivative. Since $\mathcal L_n(0)=1$, Jensen's formula at radius $4nv$
gives $N_n(v)\log 2\le Cn(1+4nv)$. Thus for $A\ge1$,
\[
 \sum_{v_\alpha>A/n}|y_\alpha|\le C(n^3/A+n^2).
\]
Indeed on $v<v_\alpha\le\min(2v,1/2)$ with $v\ge A/n$, at most
$O(n^2v)$ roots contribute $O(v^{-2})$ each. Summing at
$v=2^j A/n$, $j\ge0$, gives $O(n^3/A)$. The remaining roots with
$v_\alpha>1/2$ contribute $O(1)$ each.

\np{The radial displacement}
The sum of the absolute values is now bounded above and below by
positive multiples of $n^3$. For the upper bound take $A=1$ in the
tail estimate and use $|y_\alpha|\le Cn^2$ for the $O(n)$ roots left
inside the disk. The
complex sum itself is only $O(n^2)$, as we saw from the coefficient
of $z^2$ in $\mathcal L_n$. This cancellation identifies roots whose radial displacement is comparable to their distance from $1$.

Let $\mathcal B$ consist of roots with $\Re y_\alpha<|y_\alpha|/2$.
Taking real parts gives
\[
 \sum_\alpha |y_\alpha|
 \le 2\left|\sum_\alpha y_\alpha\right|
       +3\sum_{\alpha\in\mathcal B}|y_\alpha| .
\]
Consequently $\mathcal B$ supplies at least $c' n^3$ for large $n$.
Fix $A$ large enough that the tail beyond $A/n$ contributes at most
$c'n^3/2$ for all sufficiently large $n$. Within $v_\alpha\le A/n$,
the zero-free disk gives $v_\alpha\ge c_0/n$, hence
$|y_\alpha|\le C n^2$. At least $c'' n$ roots there belong to
$\mathcal B$.

To read this condition geometrically, put $\alpha=s e^{i\theta}$.
Taking the real part of $1/y_\alpha=2-\alpha-\alpha^{-1}$ gives
\[
  1-\frac{\Re y_\alpha}{|y_\alpha|}
      =\frac{(1-s)^2(1+\cos\theta)}{|1-\alpha|^2}.
\]
For the roots just counted the left side exceeds $1/2$.
Thus $|1-s|\ge v_\alpha/2$. Since $s\le 2$ for large $n$,
\[
  h=|\log s|\ge |1-s|/2\ge c_0/(4n).
\]
This proves Theorem~\ref{thm:alexander-growth}. The same Jensen estimate
gives $N_n(A/n)=O_A(n)$, so the count obtained has the full order of
the number of roots in that disk. \hfill$\square$
