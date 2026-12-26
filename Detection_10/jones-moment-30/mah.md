# A two-color lower bound on torus knots

This is a self-reviewed lemma for the [round target](target.md), at the
frozen sibling revision 86ed3865ded031693776f7a9decb3c9e98f73b95 and prototype
through Note 29. Use normalized Haar measure $\mu$ on the circle, natural
logarithms and reduced zero-framed colors of dimension $r$.

**Lemma.** Let $j\ge19$ be odd and let $n>6j-4$ be coprime to three.
For $H=T(3,n)$ one has $\|V_H\|_\infty\le3$ and
$$
 \int \log\max\{|J_3(H)|,|J_j(H)|\}\,d\mu
 \ \ge\ \frac14\log(j/18)-\frac38-\log 2 .
$$
The choice $n=6j+1$ also gives determinant one.

**Proof.** Use the torus cabling formula in the conventions of
[synth.md](synth.md), from [Note 15C](../../Detection_9/jones-moment-15/products15.tex)
and its cited Kalfagianni–Tran equation (3). Up to a monomial and inversion
$V_H=1+t^2-t^{n+1}$, which proves the ordinary claims. For odd $r$ the
same formula, with signed quantum dimensions $[6k+1]$ divided by $[r]$,
gives on the circle almost everywhere
$$
 |J_r(H;t)|=\frac{|F_r(t)|}{|1-t^{-r}|},\qquad
 F_r(t)=\sum_{|k|\le(r-1)/2} t^{-nk(3k+1)}
                         (t^{3k}-t^{-3k-1}).
$$
Inversion has no effect on the modulus because the coefficients are real.

Index the $2j$ terms of $F_j$ by $a=\pm(6k+1)$, with the corresponding
sign of the term. These indices are distinct, have $|a|\le D=3j-2$,
and give exponents
$$
 E_a=-n\frac{a^2-1}{12}+\frac{a-1}{2}.
$$
Both fractions are integers. If $E_a+E_b=E_c+E_d$, the difference
$(a+b-c-d)/2$ is divisible by $n$ and has magnitude at most $2D<n$.
Thus the two pairs have equal sums and equal sums of squares, so they
agree as unordered pairs. In particular exponents are distinct.
By orthogonality, for $X=|F_j|^2$ we have
$$
 \int X\,d\mu=2j,\qquad
 \int X^2\,d\mu=2(2j)^2-2j .
$$
The two permutations of each pair both give positive contributions to
the fourth moment, with equal entries counted only once.

Since $|F_3|\le6$ and both denominators are at most two,
$$
 \max\{|J_3|,|J_j|\}\ge
 \frac{|F_3|}{2}\max(1,|F_j|/6).
$$
The polynomial $F_3$ is a nonzero integer Laurent polynomial, so
$\int\log|F_3|\,d\mu\ge0$ by Jensen's formula. For $0<u<2j$,
Cauchy–Schwarz applied on $\{X>u\}$ yields
$$
 \mu(X>u)\ge\frac{(2j-u)^2}{8j^2-2j}
 \ge\frac12(1-u/(2j))^2.
$$
Consequently the integral of $\log^+(|F_j|/6)$ is
$$
 \frac12\int_{36}^{\infty}\mu(X>u)\,\frac{du}{u}
 \ \ge\ \frac14\int_{18/j}^{1}(1-v)^2\,\frac{dv}{v}
 \ \ge\ \frac14\log(j/18)-\frac38 .
$$
This proves the lemma.

**Use in the pattern argument.** A fixed finite set of surviving colors
containing $3,j$ has at least the same lower bound for its integrated
logarithmic maximum. The color $3$ survives the action on $e_2$ of
every iterate of a winding-one pattern. At $A=-1$, crossing switches
preserve the skein class, as does a framing twist. Thus each component
may be replaced by a freely homotopic curve, and two parallel copies of
the pattern specialize to two parallel cores. The coefficient of $e_2$
therefore evaluates to one. For each fixed $a\ge0$, one can choose
$j$ from any unbounded set of surviving odd colors so that the lemma's
lower bound exceeds $a\log 3$. The companion argument in
[mah-pattern.md](mah-pattern.md) gives all odd $j\ge3$ by suitable
choices of twists. The limit argument for finite exponential
sums in [synth.md](synth.md) then applies to each fixed pattern. The
ordinary second derivative test there works for $d=n+1>2$.

The lemma bounds an integrated maximum. It does not estimate the Mahler
measure of $J_j$ alone, nor exclude any knot with $V=1$. The detection,
finiteness and growth questions remain open in this argument.
