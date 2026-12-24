# Independent check of the leading Jones coefficient

I reconstructed the argument from the proposed commutator and trace strategy, [the template](higher.md), [the braid action](high-color.md) and [the local expansion](skein.md). At [ab17fb76](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/tree/ab17fb76) the question concerns finiteness for nontrivial prime classical knots with $V=1$. For the indicated cyclic choices of conjugators and every $d\ge3$, the examples have **exact order $5d-1$ at $t=1$ for $V-1$**. This excludes these examples from the exact locus.

## Conventions and the braid

Take $h=t-1$, $A=(1+h)^{-1/4}$, and multiply the braid letters in top-to-bottom order. Write the bracket of the chosen generator as $A^\epsilon I+A^{-\epsilon}F$ with $\epsilon=\pm1$ and $F^2=(-A^2-A^{-2})F$. At $A=1$ the generator $S=I+F$ is an involution. Thus the specialized braid map factors through permutations. The square is
```math
 A^{2\epsilon}I+(1-A^{-4\epsilon})F
 = I+\epsilon h(I/2-S)+O(h^2).
```
For a cabled square between consecutive blocks $i,i+1$, replace $S$ in the linear term by the sum $Q_i$ of the four cross-block transpositions and $I/2$ by $2I$. Indeed the first block exchange crosses four different pairs, and the second exchange reverses the word for the first with all crossings still positive, up to commuting disjoint letters. Peeling out the middle square and continuing outward gives four squares conjugated by the preceding letters. Specializing these conjugators identifies the four original pairs.

Allow any binary recursion on consecutive nonempty edge intervals for $P$, splitting into a left and a right part with one vertex in common and using $P_L^{-1}P_RP_LP_R^{-1}$. A leaf is the positive square. Deletion at any vertex kills at least one factor and hence the commutator. On the tuple of $x$'s ending in $y$, the inverse left word sees all $x$'s, the right word brings $y$ to the shared vertex, and the left word brings $y$ to the first vertex. The inverse right word misses this vertex. This proves the required first-coordinate property from the two-vertex case in [the color proof](high-color.md). Splitting $m$ edges as evenly as possible gives depth at most $\lceil\log_2 m\rceil$, so the word has at most $2m\,2^{\lceil\log_2 m\rceil}$ letters by counting leaf occurrences.

For units $X=1+h^r u+\cdots$, $Y=1+h^s v+\cdots$ with $r,s\ge1$, $XYX^{-1}Y^{-1}-1=(XY-YX)X^{-1}Y^{-1}$ has coefficient $[u,v]$ at $r+s$ and none below. Hence $P$ on $m$ edges has coefficient $-\epsilon^m$ times the corresponding Lie word in $Q_i$ at degree $m$, ignoring a scalar for a leaf. Every bracketing equals the right-nested one. In $[[U,V],W]$, the nonempty intervening interval $V$ separates the supports of $U,W$, giving $[U,W]=0$. Jacobi therefore gives $[U,[V,W]]$, and iterated rotations suffice.

Consequently $C_0=UPU^{-1}P^{-1}$ with $U=\sigma_1^{12}$ and $P$ on the suffix has leading candidate
```math
 6\epsilon^{d-1} h^{d-1}[Q_1,[Q_2,\ldots,Q_{d-1}]\cdots].
```
For $C$ take one conjugate for each cyclic rotation of the **whole ordered list** of blocks. These rotations are available from the adjacent transpositions in the tuple stabilizer. Their degree $d-1$ terms add, as conjugation acts at this order by the specialized permutation. Specifying only the images of the first two blocks would leave the other images undetermined.

## Extraction and closure

Compute $H$ by inserting $F-\delta I$ at every site. Subtract the same expression with $C=1$, which vanishes since a top cap annihilates $F-\delta I$. Any term with a straight site cancels in the difference by sliding its bottom cup, deleting the corresponding pair and canceling the shuffles. The other sites are untouched by the slide, even when they carry $F$. The exterior writhe correction is unchanged since the shuffles are inverse and the middle braid is a commutator product. This leaves the all-$F$ evaluation on $C^{(2)}-1$.

At the first possible order we may specialize the shuffles and closure at $A=1$. The $a_i$ connects the top of $b_i$ to its own bottom via the two top caps on $(a_i,b_i)$, one at the site. The return strand and the two bottom cups carry the top of $c_i$ to the bottom of $c_{i+1}$. This gives the permutation $\tau=(c_1\,\dots\,c_d)$ fixing the $b$'s. With $\pi$ the inserted permutation from bottom to top, set $k=\#\mathrm{cycles}(\tau\pi)$ including fixed points. Its bracket is
```math
 \mathrm{sgn}(\pi)(-2)^{k-1}
 =\frac{(-1)^d}{2}\mathrm{Tr}(\tau\pi)
```
on tensor powers of $\mathbb C^2$. Indeed at $A=1$ crossing changes preserve the bracket and removing a curl changes its sign. The crossing parity is that of $\pi$ since the shuffles cancel in parity. Changing crossings to unlink the $k$ components gives the first formula, and $\mathrm{Tr}(\tau\pi)=2^k$ gives the second. This argument applies linearly to the specialized permutation expressions.

Expand the nested bracket in choices of transpositions. If consecutive choices use different strands in their shared block, the earlier transposition commutes with the entire inner word, giving zero. Otherwise there is one active strand per block. Partial trace over any active strand kills the word. At an end this follows from the partial trace of a swap being identity. At an interior vertex apply the partial trace to the subbracket beginning at the preceding edge. The outer swap and inner expression act on disjoint other factors, so writing them as sums of elementary tensors reduces their traced commutator to scalar traces of matrix commutators. Earlier edges are independent of this vertex. Thus every choice involving an active $b_i$ vanishes against $\tau$. The remaining choice uses all $c$'s, and tracing the idle $b$'s contributes $2^d$. Cyclic rotation preserves the trace since it commutes with $\tau$.

## Trace and result

On the $c$ factors put $S_i=(i,i+1)$, $\tau=S_1\tau'$, $\tau'=S_2\tau''$, $\tau''=S_3\cdots S_{d-1}$ and $B$ the right-nested word on edges $2,\dots,d-1$. Then
```math
 T_d=\mathrm{Tr}(\tau[S_1,B])
 =\mathrm{Tr}((S_1\tau'S_1-\tau')B)
 =\mathrm{Tr}_{2,\ldots,d}((\tau''-2\tau')B).
```
The last equality traces out factor 1, deleting 1 from the conjugated cycle and giving a factor two for the fixed point in the other term. For $d=3$, $B=S_2$ gives $2-8=-6$. For $d\ge4$, tracing $B$ over 2 kills the $\tau''$ term, giving $T_d=-2T_{d-1}$. Thus $T_d=3(-2)^{d-2}$. Combining the factors gives
```math
 [h^{d-1}]H=6d\epsilon^{d-1}\frac{(-1)^d}{2}2^d T_d
 =18d\,2^{2d-3}\epsilon^{d-1}.
```
The inserted coefficient is $g_M=32n h^4+O(h^5)$ by $s=\log A=-\log(1+h)/4$ and the local expansion. Hence
```math
 [h^{5d-1}](V-1)=18d\,2^{2d-3}\epsilon^{d-1}32^d\prod_i n_i
```
for positive exponents $n_i$, with all lower coefficients zero. For example $d=3$ gives $[h^2]H=18(-1/2)\,8(-6)=432$. This verifies [the symbol proof](symbol.md), including nonvanishing for unequal exponents. The product distinguishes all equal-exponent examples for fixed $d$ as the common exponent varies, and the order distinguishes different $d$. No bound on the number of exact prime units follows.
