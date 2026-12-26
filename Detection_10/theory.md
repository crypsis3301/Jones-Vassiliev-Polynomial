# When do partial inequalities imply the general theorem?

*A computational proposal for choosing the next mathematical assignment*

A coordinator can ask two precise questions about a research program. Which additional hypotheses would suffice to reach the original goal? How much information is lost when an inequality proved on substructures is extended to the entire object? The first question admits a finite calculation. The second requires mathematics specific to the problem. This note connects them through an example with a sharp threshold.

## 1. Compute what would suffice

Freeze the meaning of every proposition, including its quantifiers and constants. Fix a finite vocabulary $H$ of potential lemmas, a goal $G$, a set $K$ of checked facts and a library $R$ of checked implications. A rule

$$
P_1\land\cdots\land P_s\Longrightarrow Q
$$

is one possible way to obtain $Q$. Include coverage, compatibility, side conditions, exceptional cases and uniformity among the premises whenever they are needed. A proposed implication still awaiting proof can be represented by including its validity as an extra open premise. A proposition proved under hypotheses stays conditional until those hypotheses are discharged.

For any $S\subseteq H$, let $\mathrm{cl}_R(K\cup S)$ be the least set containing the inputs and closed under the rules. Define

$$
F(G)=\{S\subseteq H:G\in\mathrm{cl}_R(K\cup S)\},\qquad
M(G)=\min_{\subseteq} F(G),\qquad
D(G)=2^{|H|}-|F(G)|.
$$

The minimal sets $M(G)$ display alternative proof plans. The integer $D(G)$ counts hypothetical premise sets still insufficient in this library. The empty family means there is no recorded route. The family consisting of the empty set means the supplied facts already suffice.

**Proposition.** With $H$ fixed, adding facts or rules can only decrease $D$ or leave it unchanged. A strict decrease occurs precisely when some previously insufficient set becomes sufficient. $D=0$ exactly when the goal has a finite derivation from the checked inputs alone.

**Proof.** Every old derivation remains available. The sufficient sets are upward closed. They contain every subset precisely when they contain the empty set. Membership in the least closure has a finite derivation by induction on the round in which each fact was added. Conversely, induction on proof height shows every finite derivation enters the closure. In particular the cycle $A\Rightarrow B\Rightarrow A$ cannot establish either claim without an independent starting point.

**Computation.** Give each fact the single support $\varnothing$ and each open lemma $h$ the support $\{h\}$. For each rule, choose one support per premise and combine them by union. Retain only inclusion-minimal supports at the conclusion. Repeat until unchanged. Deleting supersets is safe because union preserves inclusion. Every genuine update expands some upward-closed family in a finite space. The number of minimal supports can still be exponential. This calculation is related to Johan de Kleer's [assumption-based truth maintenance](https://www.dekleer.org/Publications/An%20Assumption-Based%20TMS.pdf). The prototype handles positive rules and does not detect inconsistent assumptions.

The coordinator can now compute the exact conditional benefit of a proposed lemma $h$,

$$
\Delta_h=D(G;K,R)-D(G;K\cup\{h\},R).
$$

Use this to select questions. Keep estimated difficulty and the risk that $h$ is false separate. A lemma equivalent to the goal might score maximally while offering no simplification. Introducing synonyms or splitting one hypothesis into several changes the measure. Freeze the vocabulary for a comparison and recompute both baselines when it changes. A portfolio should also include exploration outside that vocabulary. Neither the count nor the optional planning weights estimate a probability of success.

## 2. Derive the missing condition from how an inequality lifts

Suppose the target is $Q(X)\le1$ for all admissible $X$, with $Q$ nonnegative. For each fixed $X$, construct larger objects $X_m$ for unbounded positive integers $m$. Suppose one proves

$$
Q(X)^m \le A_m Q(X_m), \qquad
Q(X_m)\le L_m B_m.
$$

Here $B_m$ is the bound proved on the chosen substructures, $L_m$ is the cost of passing to the full object, and $A_m$ accounts for any loss in the construction. All factors are positive and may depend on $X$. The resulting upper bound is

$$
Q(X)\le \inf_m (A_m L_m B_m)^{1/m}.
$$

In particular, a proof that $\liminf_m m^{-1}\log(A_m L_m B_m)\le0$ suffices. The factors must be controlled along the **same** subsequence. Failure of this test alone leaves other arguments open. A proof of the limiting estimate is essential. Finite numerical trends cannot supply it.

This uses the [tensor power trick](https://terrytao.wordpress.com/2008/08/25/tricks-wiki-article-the-tensor-product-trick/) when $X_m=X^{\otimes m}$. A useful special case revisits the distinction between subpolynomial growth and boundedness. A nonnegative function with $f(n)\le C_\varepsilon n^\varepsilon$ for every $\varepsilon>0$ can be unbounded. Add $f(n)^m\le f(n^m)$ for every $n,m\ge1$. Then

$$
f(n)\le C_\varepsilon^{1/m} n^\varepsilon
\longrightarrow n^\varepsilon
$$

for fixed $n,\varepsilon$ as $m$ grows. Sending $\varepsilon$ to zero gives $f(n)\le1$. The task suggested by this calculation is to investigate the product operation and its losses. Improving another decimal place in the exponent has a different role.

## 3. A sharp model for coordinate subalgebras

Let $T$ act on $\mathbb C^4$ with the Euclidean norm. In $\mathbb C^{4^m}$ with coordinatewise multiplication, the vectors supported on a set $S$ form an ideal and hence a subalgebra. Let $P_S$ be coordinate projection. Suppose that for a prescribed sequence of integers $1\le k_m\le4^m$,

$$
\|T^{\otimes m} P_S\|\le1
\quad \text{whenever } |S|=k_m,\quad m=1,2,\ldots .
$$

The target is $\|T\|\le1$. The exact largest norm compatible with these local hypotheses is

$$
\boxed{\sup_T \|T\|=\inf_{m\ge1}\left(\frac{4^m}{k_m}\right)^{1/(2m)}.}
$$

**Proof.** Pick unit singular vectors $u,v$ satisfying $T^*u=\|T\|v$. Applying the adjoint of the restricted operator to $u^{\otimes m}$ gives

$$
\|T\|^m\|P_S v^{\otimes m}\|\le1.
$$

The largest $k_m$ squared coordinates carry at least the fraction $k_m/4^m$ of the total mass one. This proves the upper bound. Write $r$ for the infimum on the right and $v=(1,1,1,1)/2$. For $T=r vv^*$ each restricted norm equals $r^m\sqrt{k_m/4^m}\le1$. This one operator attains the bound simultaneously under all the constraints.

| $k_m$ | Sharp bound on $\|T\|$ | Consequence |
| --- | --- | --- |
| $2^m$ | $\sqrt2$ | Exponentially growing subalgebras still admit a counterexample. |
| $4^m/2$ | $1$ | Control on half the coordinates at every power suffices. |
| $\lceil4^m/(m+1)\rceil$ | $1$ | Even a fraction tending to zero can suffice. |

These schedules start with the same two-coordinate estimate at $m=1$. The first and third both examine a vanishing fraction of the ambient dimension. Their different outcomes are decided by the exponential rate of the loss. For the second schedule, checking only $1\le m\le M$ gives the strictly larger sharp bound $2^{1/(2M)}$ by the same proof.

## 4. A structural alternative when the first route fails

Fix $k_m=2^m$. Seek structure of the **possible extremizers** instead of increasing $k_m$. Fix a unit top right singular vector $v$, write $p_i=|v_i|^2$, and put $H(p)=-\sum_{p_i>0}p_i\log_2 p_i$. The threshold is exact.

**Theorem.** For a prescribed $v$, the local estimates force $\|T\|\le1$ for every operator having $v$ as a top right singular vector if and only if $H(p)\le1$ bit.

**Proof.** Let $M_m$ be the sum of the $2^m$ largest masses of the product distribution $p^{\otimes m}$. The adjoint argument gives $\|T\|^m\sqrt{M_m}\le1$. Conversely $T=r vv^*$ meets every local constraint for $r=\inf_m M_m^{-1/(2m)}$. Thus this $r$ is the sharp bound for fixed $v$.

If $H(p)\le1$, fix $\epsilon>0$. For independent symbols $I_j$ of law $p$, the average of $-\log_2 p_{I_j}$ converges in probability to $H(p)$. Thus words with mass at least $2^{-m(1+\epsilon)}$ have total mass $1-o(1)$, and there are at most $2^{m(1+\epsilon)}$ such words. Taking the heaviest $2^m$ words therefore captures at least $(1-o(1))2^{-m\epsilon}$. Taking roots and then sending $\epsilon$ to zero shows $r=1$, including the endpoint. This is the typical-set idea from [source coding](https://ocw.mit.edu/courses/6-450-principles-of-digital-communications-i-fall-2006/5fd6b5c839a76dd0c52d8480c3dad224_book_2.pdf).

If $H(p)>1$, let $b(q)=2^{q-1}\sum_i p_i^q$. Then $b(1)=1$ and $b'(1)=(1-H(p))\ln2<0$. Choose $q>1$ with $b(q)<1$. Hölder's inequality yields

$$
M_m\le (2^m)^{1-1/q}\left(\sum_i p_i^q\right)^{m/q}
=b(q)^{m/q}.
$$

Consequently $r\ge b(q)^{-1/(2q)}>1$. The rank-one example is a counterexample. This necessity concerns what the local tests and the prescribed vector alone force. A particular operator with high entropy may still be contractive.

For $p=(13,1,1,1)/16$ all four coordinates participate but the entropy is below one bit. For small rational distributions $p_i=a_i/N$ the prototype checks $H(p)\le1$ using the exact comparison $\prod_{a_i>0}(2a_i)^{a_i}\ge N^N$.

## 5. Using the planner in a research round

Take a fixed class of operators and a specified collection of allowed coordinate blocks at every tensor power. In [example.json](example.json) each identifier denotes one uniform mathematical assertion over that class.

| ID | Meaning |
| --- | --- |
| `global` | Every operator in the class has norm at most one. |
| `local` | Every operator passes the $2^m$-coordinate tests for every $m$. This is given for the demonstration. |
| `entropy` | Each operator admits a top right singular vector with squared-coordinate entropy at most one bit. |
| `cover` | The coordinates at power $m$ can be covered by at most polynomially many allowed blocks. |
| `block_bound` | The restriction to each allowed block has norm bounded by a polynomial in $m$ independent of the block. |

The entropy theorem proves one implication. For the other, make a cover disjoint by assigning each coordinate to a single covering block. The bound persists on smaller blocks. With $s_m$ blocks and bound $B_m$, triangle and Cauchy–Schwarz give $\|T\|^m\le\sqrt{s_m}B_m$. Polynomial growth suffices. The reverse implication from `global` to `local` is included to test circular reasoning.

Run the supplied [Python planner](planner.py) in this directory with Python 3.10 or later.

```sh
python3 planner.py --self-test example.json
```

With the same four possible lemmas throughout, the count $D$ changes as follows.

| Given facts | Minimal additional sets | $D$ out of 16 |
| --- | --- | --- |
| None | {local, entropy} or {cover, block_bound} | 9 |
| local | {entropy} or {cover, block_bound} | 6 |
| local and cover | {entropy} or {block_bound} | 4 |
| local and entropy | Empty set | 0 |

The last two rows represent different continuations. After `local`, proving `entropy` would close all six remaining cases. Either block lemma alone closes two. The planner can recommend testing the entropy condition and looking for a flat extremizer in parallel. If that condition is false for the class, retire that premise and recompute. Only an actual member violating the global conclusion refutes the original theorem.

The example weights are illustrative. The planner takes the supplied positive implications on trust. It computes minimal supports for the supplied finite graph, and exact subset counts for up to 16 candidate lemmas. The self-test compares 500 seeded small graphs against exhaustive enumeration, then checks circular rules and rational entropy examples. These tests do not check the mathematical implications.

## 6. Research protocol

Keep exact propositions, proof references, scopes and review status beside the graph. A fresh verifier should check a new implication before the coordinator uses it for a conclusion. Ask a strategist to derive a threshold on a missing parameter and an adversary to test sharpness. Reserve independent attempts for hypotheses outside the current vocabulary. After any apparent closure, reconstruct the full proof against the original target.

The underlying techniques have precedents in [proof planning](https://www.inf.ed.ac.uk/publications/report/1311.html), [hypergraph proof search](https://arxiv.org/abs/2205.11491), and the works linked above. The proposal is to combine a computable comparison of conditional routes with the mathematical analysis of the losses in each route. No claim of historical priority is made.
