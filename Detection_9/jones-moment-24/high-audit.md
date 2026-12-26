# Uniform correction of logarithmically many coefficients

## Scope and conclusion

I reconstructed the proposed quantitative lemma from the assignment and
[Round 24 target](target.md), based on Papers I–V and revision
9886e08473f894aaa4a4941c458e15037a510631. I then compared conventions
with [the fixed-order calculation](balance.md) and the opening of
[the draft](jones-jets.tex). The argument below verifies the quantitative
step. The braid derivatives, the two leading signs, the prescribed
evaluations and the prime closure are separate inputs. The estimates
do not decide whether a nontrivial Jones unit exists.

Write \(u=A-1,\ t=A^{-4}\) and
\(\ell_j(F)=[u^j]\log F\) for a series with constant coefficient one.
All knot polynomials below have integral series in \(u\) and zero
linear term. Put \(a=24M,\ D=2a,\ b_d=3D^d/4\) with \(M\) a fixed
positive integer. Suppose the braid closures described below give
polynomials \(F_{d,n}^{\pm}\) for all \(d\ge2,\ n\ge1\), with
\[
 \log F_{d,n}^{\pm}=\pm b_dn^d u^d+O(u^{d+1}).
\]
Here and below the signs can be relabeled separately for each \(d\).
The coefficient in (5) of the fixed-order calculation acquires the
factor \((-4)^d\) on changing \(h\) to \(-4\log(1+u)\), as required.

Fix \(k\ge2\), \(B=10\), \(R=D^{B(k+1)}\), \(R_j=D^{B(k-j)}\)
for \(2\le j\le k\). Let \(W\) be a product of \(O(N)\) knot
polynomials from a fixed finite alphabet and one further knot polynomial
from a diagram of \(O(k)\) crossings. Then one can multiply \(W^R\)
by a product of the \(F_{d,n}^{\pm}\) to obtain \(1\bmod u^{k+1}\).
The total diagram cost **of the added corrections** is at most
\(C_{\rm in} L^k\sqrt N\) for \(N\ge1\), where \(L>1\) can be
chosen independently of the alphabet. The input constant may depend
on that alphabet and on the implicit bounds for the number of letters
and marker cost. The same proof works for every integer \(B\ge 3\)
using the sharper estimate below. In particular \(k\le\gamma\log N\)
permits \(o(N)\) correction cost when \(\gamma\log L<1/2\).

The power \(R\) here includes the extra knot. For a construction with
one copy supplied by closing a word, the other \(R-1\) copies must be
accounted for, or equivalent divisibility supplied separately.
The cost of repeating an arbitrary length-\(N\) word \(R\) times can
exceed \(N\). To stay within budget one can take the base multiset
short enough and permute its \(R\) copies. A further unpowered target
polynomial \(V_P\) can multiply the corrected product to obtain
agreement with \(P\) through degree \(k\). One additional degree-\(k\)
factor with \(n=1\) then gives disagreement in exactly degree \(k\).
Indeed \(V_P(1)=1\) and \(t-1=-4u+O(u^2)\) preserves order over
\(\mathbb Q\). The target cost need not enter the correction bound.

## A complex disk independent of commutator depth

In the five-strand Temperley–Lieb diagram basis over \(\mathbb Z[[u]]\)
use \(\delta=-A^2-A^{-2}\). All fixed normalized braid operators and
their inverses are Laurent polynomial diagrams in \(A\). The three
fixed pure braids \(G_i\) have expansion
\[
 G_i=1+ua X_i+O(u^2),\qquad X_i=\pm e_i+c_i1
 \quad (i=1,2,3)
\]
with \(c_i\) integral. Set \(T_1=G_2^n\) and
\(T_{i+1}=H_iT_iH_i^{-1}T_i^{-1}\), where \(H_i=G_1^n\)
except that \(H_{d-1}=G_3^n\) for odd \(d\). Close \(T_d\) or
\(T_d^{-1}\) against the fixed braid \(\beta=\sigma_1\cdots\sigma_4\).
Its unmodified closure has polynomial one. The braid length recurrence
\(m_{i+1}\le 2m_i+C n\) gives cost at most \(C_0 2^d n\).

Use the operator norm of left multiplication in the fixed diagram
basis, at each complex \(u\) near zero. This is a faithful submultiplicative
norm with \(\|1\|=1\). Applying left multiplication to the basis vector
of the unit controls the coordinate norm of any diagram, so the closing
functional including \(\beta\) is uniformly bounded by some \(C_1\).
There is a fixed \(C_2\) with \(\|G_i-1\|\le C_2 |u|\).
On \(|u|\le c/n\),
\[
 \|G_i^n-1\|\le e^{C_2 c}-1\le\epsilon.
\]
Choose \(\epsilon\) small first, then \(c\). If \(\|T_i-1\|\le\epsilon\),
the exact identity
\[
 T_{i+1}-1=[H_i-1,T_i-1]H_i^{-1}T_i^{-1}
\]
with algebra commutator gives
\(\|T_{i+1}-1\|\le 2\epsilon(1-\epsilon)^{-2}\|T_i-1\|\).
Take the multiplier below one and \(C_1\epsilon/(1-\epsilon)<1/2\).
Then both choices of the final sign give \(|F_{d,n}^{\pm}-1|<1/2\)
on this disk, including the inverse by the geometric series bound.
The logarithm at one has modulus at most \(\log 2\). Cauchy's
inequality gives, with \(C\) independent of \(d,n,j\),
\[
                   |\ell_j(F_{d,n}^{\pm})|\le(Cn)^j .
 \tag{1}
\]
Using a bound exponential in \(d\) inside this last \(j\)-th power
would cause a quadratic exponent in the final cost.

## Divisibility above the leading term

Fix \(p\mid D\), \(\nu=v_p(D)\), and \(j=d+s\) with \(s\ge1\).
I obtain
\[
 v_p(\ell_{d+s}(F_{d,n}^{\pm}))\ \ge\
 (d-4-3s)\nu .
 \tag{2}
\]
In fact
\[
 v_p(\ell_{d+s}(F_{d,n}^{\pm}))\ \ge\
 v_p(b_{d+s})-3s\nu .
 \tag{3}
\]
The second bound allows \(B=3\). For \(B=10\), (2) suffices.

Keep the full \(u\)-dependent multiplication law. After constructing
the \(T_i\), define integral linear operators on the diagram module by
\[
 L_i(S)=[H_i-1,S]H_i^{-1}T_i^{-1}
       =\pm uan\operatorname{ad}_{e_{r_i}}(S)+u^2E_i(S),
\]
where \(r_i=1\) or \(3\) according to \(H_i\).
The operators \(E_i\) are integral since both inverses are integral
and equal to one modulo \(u\). Thus
\[
 T_d-1=L_{d-1}\cdots L_1(uanX_2+u^2Y),\qquad Y\in\mathrm{TL}_5.
\]
Each of \(d\) positions contributes either a leading or an error term,
counting the initial vector as one position. For the inverse multiply by \(-T_d^{-1}\)
on the right. This and the closing functional are integral maps,
and subtraction of the unmodified closure gives \(F-1\).

A summand using \(t_0\) error positions has the factor
\(u^{d+t_0}a^{d-t_0}\), so \(t_0\le s\) for a contribution in degree
\(d+s\). At least \(d-2-t_0\) leading \(\operatorname{ad}_{e_1}\)
operators occur in at most \(t_0+1\) runs. The possible exceptional
\(e_3\) occurs only at the end. Since \(e_1^2=\delta e_1\),
\[
 (\operatorname{ad}_{e_1})^3=\delta^2\operatorname{ad}_{e_1}.
\]
Each nonempty run of length \(m\) therefore contributes at least
\(m-2\) scalar \(\delta\) factors. In all there are at least
\(d-4-3t_0\) such factors. At most \(s-t_0\) can use positive powers
of \(u\). Every remaining factor contributes \(-2\), giving
\[
 v_p([u^{d+s}](F-1))
 \ge (d-s)v_p(a)+(d-4-3s)v_p(2).
 \tag{4}
\]
Negative lower bounds on the number of factors are harmless.
Keeping \(\operatorname{ad}_{e_1}\) over the series ring makes the
run identity exact, so specializing the multiplication too early
is unnecessary.

Equation (4) implies (2) for the linear logarithm term. For (3),
at odd \(p\mid D\) use \(d-s\ge d-2s+1\) and \(v_p(3)\le\nu\).
At 2 use \(\nu\ge4\) to get
\[
 (d-s)(\nu-1)+d-4-3s=(d-s)\nu-4-2s
 \ \ge\ (d-2s)\nu-2 .
\]
For any other logarithm term \((F-1)^q/q\) with \(q\ge2\),
one needs \(s\ge(q-1)d\), hence \(s\ge d\) and
\(v_p(q)\le q-1\le s/2\). Integrality of \(F-1\) gives valuation
at least \(-s/2\), enough for (2) and (3) since
\(v_p(b_{d+s})-3s\nu\le (d-2s)\nu+1\le-s+1\) and \(s\ge2\).
This checks both bounds for the full logarithm.

As an arithmetic cross-check, I tested (3) for \(2\le d\le40\),
\(1\le s\le40\), \(p=2,3,5\) and \(1\le\nu\le10\) with
\(\nu\ge4\) at 2. For each \(0\le t_0\le\min(d,s)\) I used
\((d-t_0)v_p(a)+\max(0,d-4-2t_0-s)v_p(2)\) before weakening to (4).
For \(2\le q\le1+s/d\) I used \(-v_p(q)\). All 693,387 comparisons
passed. This tests only the numerical inequalities in the argument.

## Integer corrections and their size

Use additive log coefficients \(\ell_j\) of the current product,
initially \(W^R\). Maintain
\[
       v_p(\ell_j)\ge v_p(R_j b_j)\qquad
       (p\mid D,\ 2\le j\le k).
 \tag{5}
\]
For any integral series \(W\) with constant one, the denominator of
each term of its degree-\(j\) logarithm is at most \(j\), so
\(v_p(\ell_j(W))\ge-\lfloor\log_p j\rfloor\).
Now \(R/R_j=D^{B(j+1)}\) and \(v_p(b_j)\le(j+1)\nu\), which proves
(5) initially. An \(R_d\)-fold degree-\(d\) correction preserves (5)
in degree \(j>d\) by (3), since \(R_d/R_j=D^{B(j-d)}\). If using
only (2), it suffices that \((B-4)(j-d)\ge5\).

At step \(d\) all earlier positive log coefficients are zero.
Consequently \(\ell_d\) is the degree-\(d\) coefficient of the
integral product itself. The integer \(R_d b_d\) has prime factors
only among those of \(D=48M\), so \(m=|\ell_d|/(R_db_d)\) is a
nonnegative integer. Write it in base \(2^d\) as
\(m=\sum_r h_r(2^r)^d\) with \(0\le h_r<2^d\). Use
\(R_d h_r\) copies at \(n=2^r\) with the sign opposite to \(\ell_d\).
This clears the degree exactly. For \(m=0\) use no copies.

For \(d\le k\) put
\[
 H_d^*=\max\left(1,\max_{d\le j\le k}
             (|\ell_j|/R_d)^{1/j}\right)
\]
at the start of the step. Then \(m\le(H_d^*)^d\) and, for \(j\ge d\),
\[
 \sum_r h_r 2^{rj}\le m^{j/d}\le(H_d^*)^j,\qquad
 \sum_r h_r 2^r\le 2^{d+1}H_d^* .
\]
The first inequality uses the sum of the \(d\)-th powers and
the second uses the geometric sum up to the last nonzero digit.
Applying (1) to the first gives, for \(d<k\),
\[
 H_{d+1}^*\le D^{B/(d+1)}(1+C)H_d^* .
\]
The second gives step cost at most \(2C_0\,4^d R_d H_d^*\).
Since \(R_d\le D^{Bk}\), summation gives at most \(L_0^k H_2^*\)
for fixed \(L_0=L_0(M,G_1,G_2,G_3,B)\). This avoids multiplying a
factor exponential in \(d\) into \(H_d^*\) at every step.

## Input bound and uniformity

For completeness, any knot diagram of \(q\ge1\) crossings satisfies
\[
                  |\ell_j(V_K)|\le (C_3 q)^j
 \tag{6}
\]
with an absolute constant. Here is a disk proof. On \(|u|\le c/q\)
the skein relation at a switched crossing expresses the current
polynomial as \(t^{\pm2}\) times the switched one plus a smoothing
coefficient bounded by \(C_4|u|\). Switch at most \(q\) crossings to
reach a descending unlink, traversing components in sequence. For
an \(r\)-component input the telescoped formula gives
\(t^b\delta^{r-1}\), \(|b|\le2q\), plus at most \(q\) smoothed
diagrams, each with at most \(q-1\) crossings and \(r+1\) components,
and with coefficient bounded by \(2C_4|u|\).
Indeed \(c\) can be chosen so that \(|t^b|\le5/4\) throughout and
\(|\delta|\le3\). Induct on the crossing bound to obtain
\(|V_L|\le2\cdot4^{r-1}\) there. The crossing-free case is the
unlink, and the smoothing sum has modulus at most
\(4C_4 c\,4^r\), which absorbs into the claimed bound for small \(c\).
For knots \(r=1\), \(|t^b-1|\le C_5 q|u|\), so the same calculation
gives \(|V_K-1|\le C_6q|u|\). Shrink \(c\) once more and apply Cauchy
to the logarithm. This proves (6).

If the number of letters is at most \(C_7N\), their maximum crossing
cost is \(m_0\), and the marker cost is \(q_0\), (6) gives
\[
 |\ell_j(W)|\le C_7 N (C_3m_0)^j+(C_3q_0)^j.
\]
Because \(R/R_2=D^{3B}\), this yields
\(H_2^*=O(1+m_0\sqrt N+q_0)\), with no \(k\)-dependence in the
implicit constant. In particular \(q_0=O(k)\) proves the claimed
estimate. Even \(q_0=O(L_1^k)\) works at the expense of enlarging
\(L\) with \(L_1\). The uniform choice of a positive logarithmic
range requires fixed braid data and a fixed \(L_1\) when varying
the alphabet. This is the point where an alphabet-dependent exponent
could otherwise enter.
