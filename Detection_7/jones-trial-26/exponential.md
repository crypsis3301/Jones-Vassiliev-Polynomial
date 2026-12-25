# Exponentially many surviving knots in each crossing interval

Use the [fixed comparison class](BASELINE.md), writing $T$ for the primitive twentieth-root condition alone and $r$ for fourth-cover rank over $\mathbb F_5$. Count unoriented knot types, distinguishing distinct mirrors.

**Theorem.** Fix any finite set $\mathcal D$ of positive integers. There are $a>0$ and $N_0$ depending only on this list such that for every integer $N\ge N_0$ and every $0\le k\le \lfloor N/48\rfloor$ there are at least $\exp(aN)$ distinct types $K$ satisfying
$$
 N<c(K)\le 2N,\qquad K\in C_2,\qquad V_K\ne1,\qquad r(K)=2k.
$$
For $k=0$ all the types constructed also satisfy $V_K(\zeta)=1$ for every $\zeta$ of order in $\mathcal D$ and pass $T$. For $k>0$ all the types constructed fail $T$. No converse at positive rank is asserted.

In particular the full class of knots passing C2, rank zero, and any fixed finite list of Jones root tests has exponential size in every large doubling interval. The lower bound uses composite knots. It concerns neither the prime subset nor the count of exact Jones units.

## 1. Many choices for a summand

Fix an even integer $j\ge2$ divisible by 20 and all members of $\mathcal D$. Denote by $W$ the untwisted Whitehead double with a fixed clasp, and by $C_j$ the preferred $(j,1)$ cable. For each nontrivial companion $H$ take
$$
                  B(H)=C_j(W^4(H)).
$$
Here the four operations $W$ are iterated satellites. They have winding zero and geometric wrapping two. Both patterns take the unknot to the unknot. See the [Whitehead pattern facts](../jones-trial-24/growth-review.md) and [satellite lemma](../../Detection_6/jones-trial-16/satellite.md#1-a-bounded-number-of-companions-for-a-fixed-pattern). By the satellite Alexander formula $\Delta_{B(H)}=1$, so $a_2=0$, the determinant is one and the fourth cover has trivial integral first homology by the cyclic resultant formula. At every $t^j=1$ the cable polynomial equals one by the [cabling and cyclotomic calculation](../jones-trial-24/direct.md), equation (3). Indeed the reduced colors $j\pm1$ both have unknot value. At $-1$ use the determinant and $V(-1)\equiv V(1)-2V'(1)\equiv1\bmod 4$.

Here is a direct check of the Taylor condition. Use the [framed bracket skein of the solid torus](../../Detection_6/jones-trial-16/satellite.md#3-a-test-at-every-unknotted-axis-of-wrap-at-least-two) over $\mathbb Z[A^{\pm1}]$. Write $E_H$ for evaluation in the zero-framed neighborhood of $H$, retaining the loop factor $\delta=-A^2-A^{-2}$ for every circle. At $A=-1$ the two crossings agree in the skein and curls act trivially. Thus $E_H-E_U$ vanishes modulo $A+1$ on every skein element, since evaluation there depends only on the number of components. Let $F$ be the linear operator induced by the zero-framed Whitehead embedding into the solid torus. It preserves the empty link. Modulo $A+1$ its image is scalar. Every image component is null-homotopic by winding zero, and a homotopy to an unlink can be implemented by isotopies and crossing changes. Therefore
$$
              F(X)=b\,\varnothing+(A+1)Y
$$
for some scalar $b$ and skein element $Y$. Iterating gives a scalar plus $(A+1)^4Y'$ for $F^4(X)$. Apply $E_H-E_U$ to this expression with $X$ the zero-framed cable pattern. With preferred framings throughout the embeddings compose to give the stated satellites. Indeed pairwise linking changes by the product of windings times the change in longitude framing, here zero. The resulting bracket difference is divisible by $(A+1)^5$. Division by $\delta$, nonzero at $-1$, and the local change $t=A^{-4}$ give $V_{B(H)}-1=O((t-1)^5)$. Thus $B(H)\in C_0$.

There exist constants $b_0,b_1,D_0$ depending only on $j$ such that
$$
          c(B(H))\le b_0+b_1 c(H)
$$
and each output has at most $D_0$ possible oriented input types. Apply the [same satellite lemma](../../Detection_6/jones-trial-16/satellite.md#1-a-bounded-number-of-companions-for-a-fixed-pattern) separately at each stage. All intermediate knots stay nontrivial by the bridge inequality. By [Ernst–Sumners' count as recorded by Suzuki](https://arxiv.org/pdf/1606.04677#page=7) there are at least a constant times $2^m$ unoriented choices of $H$ of crossing number $m$ for large $m$, even with mirrors identified. Choose one orientation for each. Taking $m$ proportional to $N$ with sufficiently small fixed proportionality constant thus gives exponentially many distinct $B(H)$ with $c(B(H))\le N/w$, where $w=30j+18$.

## 2. Put all sums into the interval

Use the [six-plat computation and fixed-factor lemma](asymptotics.md). The knots $L_i$ have Jones span $w_i=30i+18$ in $t$ and diagrams costing $2w_i-10$. They are in C0. The knot $L_1$ has rank two and fails $T$ with field norm $39055818038761$ at a primitive twentieth root. The knot $L_j$ has rank zero and $V_{L_j}=1$ at all $j$th roots. Set
$$
         v=\left\lfloor\frac{N-48k}{w}\right\rfloor+1,\qquad
         K=B(H)\ \#\ L_1^{\#k}\ \#\ L_j^{\#v}.
$$
Then $N<48k+wv\le N+w$ and $k+v>N/w$. Jones spans add. The ordinary Jones span lower bound on crossing number therefore gives $c(K)>N$, in particular nonunity. The diagrams give
$$
 c(K)\le N/w+2(N+w)-10(k+v)<2N+2w-9N/w\le 2N
$$
for all large $N$. This uses no crossing additivity. For fixed $N,k$ the added summands are fixed. Oriented prime decomposition gives cancellation, and forgetting orientation costs at most a factor two. The exponential count persists uniformly in $k$.

Rank adds. At primitive twentieth roots the norm for $K$ is $39055818038761^k$, giving the asserted split. At rank zero all listed root conditions hold. The C0 tests persist by multiplicativity.

## 3. Check every presentation

A failure of F1 in some presentation with winding $m'\equiv2\bmod4$ would require a nontrivial companion $J^{\#s}$ with $\det J>1$ by the [peripheral calculation](../jones-trial-25/01/forward.md). The [prime extraction lemma](../../Detection_6/jones-trial-16/satellite.md#1-a-bounded-number-of-companions-for-a-fixed-pattern) then gives a prime factor which is a satellite of that same companion with the same nonzero winding up to sign. Removing local summands preserves winding. Its bridge number is at least $2(s+1)>3$, and its Alexander polynomial is nontrivial because it contains the nonunit factor $\Delta_J(t^{m'})^s$. This is impossible. All prime factors of $B(H)$ have trivial Alexander polynomial by multiplicativity. Those of each six-plat have bridge number at most three by bridge additivity minus one. This proves F1 without any assumption that F1 is closed under connected sums.

For F2 use [the Wronskian estimate for a fixed factor](asymptotics.md#padding-by-a-fixed-polynomial). The proof there applies verbatim to powers of two fixed polynomials. Charge at most $d-2$ for each root in the **union** of their distinct nonzero root sets, and use multiplicity of the remaining polynomial elsewhere. This union has constant size independent of $k,v,N,H$. Here the remaining span in $A$ is at most $4c(B(H))\le4N/w$, while total span exceeds $4N$. The remaining fraction is less than $1/w<1/4$. Thus F2 holds for every diagram when $N$ is sufficiently large, uniformly in the input and $k$. This proves the theorem.

## Logical consequence

An upper bound obtained merely by counting **all** these rank-zero survivors as potential units cannot be subexponential, even after any fixed finite set of root tests. The actual nonunit contribution to $Z_N$ remains exponentially small in $N^2$ by the [visibility estimate](../../Detection_6/jones-visibility.tex). The result gives no lower bound on $Z_N$, no change to the best upper bound for exact units, and no inference about the density of survivors among all knots.
