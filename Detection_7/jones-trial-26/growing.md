# Allowing the tests to grow with crossing number

Use the [baseline](BASELINE.md) and the [Taylor-depth construction](depth.md). In this note $N$ is the lower end of the crossing interval. Logarithms with subscript 2 use base two.

**Theorem.** Fix $0<\alpha<1/9$. For every sufficiently large integer $N$ and every integer $20\le h\le\alpha\log_2 N$ there are at least
$$
                 \exp\!\left(c\,N\,2^{-9h}\right)
$$
distinct unoriented knot types $K$ with all of the following properties. Here $c>0$ is independent of $h,N$.

* $N<c(K)\le2N$, membership in C2 and fourth-cover rank zero over $\mathbb F_5$.
* $V_K(\zeta)=1$ at **every** root of unity of order at most $h$, including order twenty.
* $V_K(t)-1$ is divisible by $(t-1)^{h+1}$ in the Laurent polynomial ring, yet $V_K\ne1$.

Thus at $h=\lfloor(\log_2 N)/18\rfloor$ there are at least $\exp(c\sqrt N)$ such nonunits for all sufficiently large $N$. If $h\to\infty$ with $h=o(\log N)$ the lower bound is $\exp(N^{1-o(1)})$. All estimates are asymptotic and the constants and cutoff here are not optimized.

## Uniform costs

Put $j=\operatorname{lcm}(1,\ldots,h)$. Then $20\mid j$ and $j\le4^h$. For the latter, the lcm up to $h$ divides the product of the lcm up to $\lceil h/2\rceil$ and the central binomial coefficient $\binom h{\lfloor h/2\rfloor}$. Each prime power strictly between $\lceil h/2\rceil$ and $h$ or equal to $h$ contributes one to the corresponding valuation of the binomial coefficient by the factorial formula. This pays for every increase in the lcm. Induct using $\binom h{\lfloor h/2\rfloor}\le 2^h$ for even $h$ and $\le2^{h-1}$ for odd $h$ by the two central terms. The base $h=1$ is immediate.

Choose $i=\lceil h/2\rceil$ in the [fixed summand $P_i$](depth.md). Its diagram cost $L$ satisfies $L\le C_1 2^{2h}$ with an absolute $C_1$, since the conjugator length obeys $\ell_{i+1}=2\ell_i+12$ for the unreduced words, and the middle block costs $60j$. This summand has strictly positive Jones span in $t$, hence at least one.

The variable summand $B_h(H)=C_j(W^h(H))$ has
$$
        c(B_h(H))\le C_2'2^{7h}(m+1),\qquad m=c(H),
$$
with an absolute $C_2'$. Indeed each Whitehead step has diagram cost at most eight times the previous cost plus a fixed clasp cost. Cabling costs at most twice $j^2$ times the previous cost plus $j-1$, by correcting writhe before taking parallels. Use $8^h j^2\le2^{7h}$. The number of oriented companions giving one unoriented output is at most $2D_W^h$ with $D_W$ fixed. In the [satellite lemma](../../Detection_6/jones-trial-16/satellite.md#1-a-bounded-number-of-companions-for-a-fixed-pattern), the outer cable is a single cabling vertex, so its inverse bound is two independently of $j$. Only the fixed Whitehead pattern is iterated. All companions are nontrivial.

## Counting and checking every diagram

Use the [exponential construction](exponential.md) with
$$
               m=\lfloor\delta N\,2^{-9h}\rfloor
$$
for a sufficiently small absolute $\delta>0$. Uniformly over the allowed range, $N2^{-9h}\ge N^{1-9\alpha}$ dominates $\log N$. For large $N$ the variable summand therefore has crossing number at most $2C_2'\delta N2^{-2h}$. Choose $\delta$ so this is at most $N/(16C_1 2^{2h})$, hence at most $N/(16L)$.

As in [the Taylor-depth proof](depth.md), take the first $v$ for which $K=B_h(H)\#P_i^{\#v}$ has $c(K)>N$. Then $c(K)\le N+L\le2N$, $N/(2L)<v\le N+1$, and its span $S$ in $A$ satisfies
$$
          2N/L<S\le 8N .
$$
All the root, Taylor, rank, F1 and nonunity checks in that proof are exact at each $h$. For F2, the remaining span $S_F$ from $B_h(H)$ is at most $4N/(16L)< S/8$. The number $M_P$ of distinct nonzero $A$-roots of the repeated factor is at most $4L$.

We must use the quantitative [Wronskian estimate](asymptotics.md#padding-by-a-fixed-polynomial) before taking its fixed-polynomial corollary. Failure of F2 would imply
$$
         (d-3)!<R_*=(d-2)M_P+S_F,\qquad S<3R_* .
$$
Since $M_P\le S$ and $S_F\le S$, this implies $d=O(\log(2+S))$ with absolute constants. But $M_P\log(2+S)/S=O(L^2\log(2+N)/N)=o(1)$ uniformly because $4\alpha<1$. Therefore $3R_*\le 3S/8+o(S)<S$, a contradiction. No assumption of a uniform cutoff for arbitrary fixed polynomials enters this proof.

The [two-bridge enumeration](https://arxiv.org/pdf/1606.04677#page=7) gives $\gg 2^m$ inputs. Divide by at most $2D_W^h$ for satellite fibers, by $N+1$ for possible repetition counts, and by two for forgetting orientation after cancellation. The logarithm of the loss is $O(h+\log N)=o(m)$ uniformly. This proves the estimate.

The knots may vary with $N$. This is a lower bound for the number of false positives of the specified tests. It supplies no estimate from below for the number of knots satisfying the exact identity.
