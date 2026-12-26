# Three rational tangles at every even order

The [target](target.md) asks for Jones detection for every oriented classical knot and whether the number of oriented nontrivial prime exceptions can be finite and positive. I started with 9886e084 plus local Notes 08–16 and [free](free.md). I also read [gramreview](gramreview.md) and use the rational gap, parity, small orders and simplifications in [branch](branch.md). This is a candidate proof for review.

**Claim.** Let \(k\ge12\) be even, \(\theta=2\pi/k\), \(x=e^{i\theta}\). For a knot \(K\) obtained by cyclically stacking three rational tangles and closing by the vertical trace,
\[
 |V_K(-x)|\ge1.
\]
Equality holds exactly when \(K\) is equivalent to the unknot by \(k\)-moves. Boundary changes on each rational tangle are arbitrary. In the three-leaf case remaining after the simplifications of [branch](branch.md), the inequality is strict. Consequently if the \(E\)-closure of a tangle is such a knot and \(H<0\), then \(Y>1\) by \(Z-vY=dH<0\) with \(Z=|V_K(-x)|^2\).

The small orders \(12\le k\le26\) are treated in [branch](branch.md). Use its sign choice \(d=2\sin(\theta/2)>0\), and put \(s=d^2,\ v=1-s\). Henceforth \(k\ge28\), so \(s<.051\), \(\sqrt v>.974\), \(\cos(\theta/2)>.993\) and
\[
 1\le\theta^2/s\le1.005.
\]
The last bound follows from \(\sin t\ge t-t^3/6\) at \(t=\theta/2\le\pi/28\).

## Small rational representatives

Use \(aI+bE\), \(m=|a|\), \(W=(a+db)/a\) for \(m>0\). For a rational tangle,
\[
 |W|=\rho(m)=\sqrt{v+s/m^2}.
\]
A vertical twist \(U\) multiplies \(W\) by \(x\). A quarter turn \(S\) interchanges \(a,b\) and takes \(W\) to \((W-v)/(W-1)\). The integer pair \((p,q)\) for a representative at \(x=1\) uses the coordinates of [free](free.md), up to phase. The corresponding slope \(q/p\) increases by one under \(U\) and goes to its negative reciprocal under \(S\).

**Lifting lemma.** Suppose \(m>0\) and \(dm\le .72\). There is a \(k\)-move equivalent rational representative with integer pair \((p,q)\), \(p>0\), satisfying
\[
 p\le m\exp(.09s m^2),\qquad
 \left|\frac{\arg W}{\theta}-\frac qp\right|\le \epsilon(m)s m ,
 \tag{1}
\]
where \(\epsilon(\sqrt{4-s})=0\), \(\epsilon(3-s)=.05\), and \(\epsilon=.095\) otherwise. Here any choice of argument is allowed by adjusting the representative. Also, \(m>1\) implies \(m=\sqrt{4-s},\ m=3-s\) or \(m\ge3.84\).

To prove this, use the rational gap in [branch](branch.md). At \(m=1\) a braid representative gives (1) exactly. Otherwise \(m\ge\sqrt{4-s}>1.987\). Use vertical twists to put \(\arg W\) in \([-\theta/2,\theta/2]\), restoring the twists at the end. The new second coordinate has modulus \(n=m|W-1|/d\) satisfying
\[
 \frac{n^2}{m^2}\le\frac{s}{(1+\sqrt v)^2}+
 \frac{1}{2+2\cos(\theta/2)}<.515^2 .
\]
Here \(n>0\) since \(\rho(m)<1\). After \(S\) the first coordinate has modulus \(n\), hence \(n\ge1\). Induct on this descent, which terminates since \(n\le .515m\).

Write the swapped ratio \(W'=\rho'e^{i\beta}\) with \(\rho'=\rho(n)\), \(|\beta|\le\pi\), \(u=\beta/\theta\), \(r=|u|\), \(M=m/n\). Then
\[
 M^2=\frac{(1-\rho')^2+4\rho'\sin^2(\beta/2)}s,\qquad
 |\beta|\le .75,\qquad 1.92\le r\le1.04 M .
 \tag{2}
\]
Indeed \(2\sqrt{\rho'}|\sin(\beta/2)|\le dM\le .72\), giving the angle bound since \(\rho'>.974\). For the lower bound on \(r\), use \(M\ge1/.515\) and \(M^2\le s/(1+\sqrt v)^2+1.005r^2\). For the upper bound use \(\sin t/t\ge1-.375^2/6\) and \(\sqrt{\rho'}>\sqrt{.974}\).

If \(n>1\), then \(m\ge1.987/.515>3.84\). If \(n=1\), \(r\) is an integer by the braid case, and \(m=|\sin(r\theta/2)|/\sin(\theta/2)\). This gives the two small values at \(r=2,3\), and \(m\ge4\cos(\theta/2)\cos\theta>3.84\) at \(r\ge4\).

For clarity, the needed estimate on the change of angle under \(S\) is
\[
 \left|\frac{\arg W}\theta+\frac1u\right|\le .09 s r.
 \tag{3}
\]
In fact \(W=(W'-v)/(W'-1)\). Its small argument has sign opposite to \(\beta\), and \(T=\tan|\arg W|\) satisfies
\[
 \frac{rT}{\theta}=\frac{A B}{1-D},\quad
 A=\frac{2s}{(2-s)\theta^2},\quad
 B=\frac{\beta}{2}\cot\frac{\beta}{2},\quad
 D=\frac{(1-\rho')(\rho'-v)}
 {\rho'(2-s)(1-\cos\beta)}.
\]
Multiplication by \(\overline{W'}-1\) gives this identity. The following estimates allow explicit slack.
\[
 1+.41s\le A\le1+.434s,\qquad
 1-.086\beta^2\le B\le1-\beta^2/12,\qquad
 0\le D\le .277s/r^2.
\]
Indeed \(s/\theta^2\ge1-\theta^2/12\ge1-.084s\), while \(\theta\ge d+d^3/24\) by integrating the derivative of arcsine, so \(s/\theta^2\le(1+s/24)^{-2}\le1-.082s\). For \(t=|\beta|/2\) use \(\sin t-t\cos t=\int_0^t y\sin y\,dy\), bounding \(\sin y\) between \(y\sin(t)/t\) and \(y\). For \(D\) the numerator is at most \(s^2/4\), and \(1-\cos\beta\ge .476\beta^2\).

Using (2), the formula for \(T\) now gives
\[
 1+.41s-.089s r^2\le rT/\theta\le 1+.53s-s r^2/12 .
\]
For the lower bound use \(.086(1.005)(1+.41\cdot .051)<.089\). For the upper bound use \((1+.434s)/(1-.277s/1.92^2)\le1+.53s\). Since \(T-T^3/3\le\arctan T\le T\), this yields
\[
 1+.41s-.089s r^2-.367s/r^2
 \le r|\arg W|/\theta
 \le 1+.53s-s r^2/12 .
 \tag{4}
\]
This proves (3) since \(r\ge1.92\). When \(n=1\) and \(r=2\), the argument is exactly \(-\operatorname{sgn}(u)\theta/2\), from \(T=s\cot\theta/(2-s)=\tan(\theta/2)\). At \(n=1,\ r=3\), (4) improves (3) to an error at most \(.144s\le .05sm\).

Apply induction to \(W'\) with argument \(\beta\) and pair \((p',q')\). Set \(\delta=|q'/p'-u|\le .095sn\le .095(.72)d<.016\), so \(|q'/p'|>1.90\). Undo the quarter turn, obtaining \(p=|q'|\) and slope \(-p'/q'\). For \(n=1\) the error \(\delta\) is zero and (3) gives the required estimate since \(.09r\le .0936m\), with the improvements above in the small cases. For \(n>1\) the total angular error is at most
\[
 .09s r+\frac{.095sn}{1.92\cdot1.90}
 \le sm\left(\frac{.0936}{1.987}+
 \frac{.095\cdot.515}{1.92\cdot1.90}\right)<.095sm .
\]
To estimate the denominator, (2) gives
\[
 \log(r/M)\le -\tfrac12\log\rho'
          -\log(1-\beta^2/24)
 \le .264s\,{\bf1}_{n>1}+.047 s M^2 .
\]
Indeed \(\rho'\ge\sqrt v\), \(\beta^2\le 1.005(1.04)^2sM^2\), and \(-\log(1-t)\le t/(1-t)\). Thus for \(n=1\) the claimed denominator bound follows at once. For \(n>1\),
\[
 \log(p/m)\le .09s n^2+.095s n/r+.264s+.047s M^2
 <.09s m^2
\]
by \(n/m\le.515,\ n>1.987,\ m>3.84,\ r\ge1.92\). Restoring the vertical twists adds the same integer to both terms of the angular comparison. Adding multiples of \(k\) permits any other lift of the argument. This proves the lemma.

## Radial and angular contributions to the trace

We may assume \(m_i>1\) for all three leaves. The reductions of [branch](branch.md) handle all other cases, including equality. Let
\[
 L=\prod_i m_i,\qquad R=\prod_i\rho(m_i),\qquad
 \phi=\sum_i\arg W_i,\qquad c=(v-R)/s .
\]
The trace identity of [branch](branch.md) gives
\[
 |V_K(-x)|^2=s c^2L^2+\frac{4vR L^2}{s}\sin^2(\phi/2).
 \tag{5}
\]
For \(w_i=1-m_i^{-2}\), bound the first square root in \(R\) by its tangent line and the other two by the arithmetic mean of their squares. This gives
\[
 c\ge C(m_1,m_2,m_3):=
 \frac{w_1+w_2+w_3}2-1-.051\frac{w_1(w_2+w_3)}4 .
\]
Here \(C\) is increasing in each \(m_i\). Ordering the \(m_i\) increasingly, the knot pairing and rational gap imply the lower bounds \(1.987,2.949,2.949\) respectively, hence \(c>.24\). If \(|V_K(-x)|\le1\), (5) forces
\[
 d\,m_i\le\frac1{.24\cdot1.987\cdot2.949}<.72.
\]
Apply (1) in all three leaves.

Put \(P=\prod_i p_i\) and \(F=\sum_i\epsilon(m_i)m_i\). The integer \(P\sum_i q_i/p_i\) is odd. Indeed the pairs modulo two encode the endpoint pairings \(I,E,X\) as \((1,0),(0,1),(1,1)\), by the actions of \(U,S\). The moves preserve these pairings since \(k\) is even. Exactly one \(E\) contributes one odd term. In the absence of \(E\), an odd number of \(X\)'s is required for a knot. Two or more \(E\)'s cannot occur. As \(k\) is even,
\[
 D_0=\operatorname{dist}(\phi/\theta,k\mathbb Z)
 \ge P^{-1}-sF .
\]
For \(0\le D_0\le k/2\), concavity up to \(1\) and monotonicity afterwards give \(2\sin(\theta D_0/2)/d\ge\min(1,D_0)\). Also \(L/P\ge\exp(-.09s\sum_i m_i^2)\) and \(vR\ge v^{5/2}\ge1-2.5s\). The second term in (5) is therefore at least
\[
 (1-2.5s)\left(1-.09s\sum_i m_i^2-sL F\right)_+^2
 \ \ge\ 1-s\left(2.5+.18\sum_i m_i^2+2L F\right).
\]

Finally, write \(B=2.5+.18\sum_i m_i^2+2L F\). The table gives lower bounds for \(C^2 L^2\) at the indicated endpoints and upper bounds for \(B\) there, using the listed bounds for the \(\epsilon_i\). For each fixed choice of these error bounds, \(B/L^2\) decreases in all \(m_i\). Thus the endpoint comparisons prove \(c^2L^2>B\) throughout. The first three rows assume \(m_1=\sqrt{4-s}\) and use the gap after \(3-s\) from the lifting lemma. The last handles every remaining case.

| Lower bounds for \(m_i\) | Upper bounds for \(\epsilon_i\) | \(C^2L^2\) | \(B\) |
|---|---|---:|---:|
| \(1.987,2.949,2.949\) | \(0,.05,.05\) | 17.41 | 16.54 |
| \(1.987,2.949,3.84\)  | \(0,.05,.095\) | 35.46 | 30.49 |
| \(1.987,3.84,3.84\)   | \(0,.095,.095\) | 71.10 | 51.28 |
| \(2.949,2.949,2.949\) | \(.095,.095,.095\) | 62.21 | 50.31 |

Thus (5) contradicts \(|V_K(-x)|\le1\) in every remaining case, as claimed.

## Checks and limits

[quant.py](quant.py) checks the endpoint comparisons by rational arithmetic and separately evaluates traces in floating point. For each \(k=12,26,28,30,42,64,100,1000,10000,1000000\), it tests 23,548 triples with choices of total twist parity and the closest phase in each admissible parity. The factors are quarter-turned braids of exponents \(2\le |j|\le9\) and words \(SU^i SU^j I\) with \(|i|,|j|\in\{2,3,5\}\), retaining \(m>1.5\). The smallest moduli at \(k=28,100,10000,1000000\) were approximately \(1.76349547,1.08972937,1.00000947,1.000000000947\). These are checks of the trace conventions. The proof uses the exact inequalities.

In a larger arborescent tree an internal edge can join two negative pieces. The estimate above does not give a rational slope approximation for their negative lines. In particular, the appeal to the rational gap in the descending step has no analogue here without an additional argument. This leaves the general all-orders estimate open in this investigation. I have no strict object exclusion against the [frozen comparison](target.md), no change in attainable crossing numbers or total reduced mod-two Khovanov ranks, and no new bound for the count of oriented prime exceptions through \(N\) crossings. Detection and the possibility \(0<q<\infty\) remain open.
