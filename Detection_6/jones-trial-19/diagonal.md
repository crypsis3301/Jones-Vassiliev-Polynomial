# Factorization for simultaneous substitutions

Use [the global notation](global.md) and [the two projectors](strategy.md) at input ab17fb76. Let **L** denote
```math
               \liminf_{X\to\infty} r(X)/\log X=0 .
```
Finite prime support **F** implies **L**. This proof only assumes **L** in the conclusions about coloring. We give a further global reduction that tests cancellation across several disks at once.

## Theorem

Take *any* exterior with $k\ge1$ two-wire slots, closing straight wires $I$ to a knot $K_0$. Let $E$ pair the two ends on each side, $\delta=-A^2-A^{-2}$. Suppose that substitution in **all** slots of
```math
                         X(I-E/\delta)+E/\delta
```
gives identically one as a polynomial in the common variable $X$ after multiplying the closed bracket by the writhe correction of $K_0$. We do not assume independent variables. In particular $K_0$ is an exact unit.

For **any** horizontal two-string tangle $T$ with no circular components whose closure $C_0(T)$ by left and right caps is an exact unit, let $J(T)$ fill every slot with the same $T$. Then $J(T)$ is an exact unit. Under **L** we have
```math
                    a(J(T))=a(K_0)\,a(C_0(T))^k .                 \tag{1}
```
Also in every coloring of $J(T)$ the two colors entering each slot are equal to one another, as are the two leaving it. Input and output need not agree with each other.

This applies in particular to a **single** successful reflected repetition in [the degree-gap theorem](strategy.md). For the notation there it gives
```math
                a(K_m)=a(K_0)\,a(C_0(T))^{2mk} .
```
Indeed the leading-degree argument forces the cap closure to be an exact unit and the diagonal polynomial to be one. Horizontal concatenation multiplies cap counts, since closure by the side caps is a connected sum (a sphere between the two tangles meets the knot twice). Reflection does not change the count.

### Exact substitution and growth

Write $[T]=fI+gE$. The scalar $h=f+\delta g$ is the bracket of $C_0(T)$, a signed monomial. Each substitution therefore has the required form multiplied by $h$, with $X=f/h$. The total knot bracket is a signed monomial and its normalized Jones polynomial is one by value and derivative at one. This works for any identical horizontal product in the slots, because its cap scalar is the product of the cap scalars.

We repeatedly use this consequence of [the rank estimate](global.md). If a sequence of exact units with diagrams costing $O(n+1)$ has counts given by a fixed finite sum of real exponentials with positive distinct bases to power $n$, then under **L** just one term survives grouping and cancellation. In fact two or more terms give a positive lower logarithmic rate for prime units by the identical finite-rank equation and crossing argument, with the actual finite number of terms in place of the uniform two-string bound. The assertion also holds on either parity after reindexing. If the formula applies starting at $n=0$, the surviving single term then also gives that initial value.

### A probe with a trivial cap closure

Use as $P$ two zero-framed parallel strands of a long $(2,15)$ torus knot. Its closure by the left and right caps bounds the embedded ribbon along that arc, hence is an unknot. It preserves both colors individually and has the following numbers of extensions on left input $(x,y)$, indexed by the order of $yx^{-1}$:
```math
     D_1=1,\qquad D_2=169,\qquad D_3=169,\qquad D_5=121.
```
Here is a finite verification, using the same crossing convention and parallel construction as the [direct calculation for the doubled trefoil](exact-review.md). Double each positive two-braid crossing into the four-strand word $(2,1,3,2)$. After the fifteen crossings compensate the fifteen turns of blackboard framing by thirty negative crossings in the first pair. Close the last pair strandwise outside the braid with no crossings. The result is a pair of long strands from the first two inputs to the first two outputs, since the undoubled braid interchanges its strands. By right multiplication it suffices to test $(h,1)$. For each of the 60 possible $h$ the following enumeration checks that every extension has the very same two outputs and counts all choices.

~~~python
from itertools import permutations, product
G = [p for p in permutations(range(5))
     if sum(a>b for i,a in enumerate(p) for b in p[i+1:])%2==0]
m = [[G.index(tuple(a[j] for j in b)) for b in G] for a in G]
inv = [row.index(0) for row in m]
R = [[m[m[x][inv[y]]][x] for y in range(60)] for x in range(60)]
def order(h):
    x = 0
    for i in range(1,6):
        x = m[x][h]
        if x==0: return i
for h in range(60):
    count = 0
    for a,b in product(range(60),repeat=2):
        v = [h,0,a,b]
        for i in [2,1,3,2]*15+[-1]*30:
            j = abs(i)-1
            x,y = v[j],v[j+1]
            v[j:j+2] = [R[x][y],x] if i>0 else [y,R[y][x]]
        if v[2:]==[a,b]:
            assert v[:2]==[h,0]
            count += 1
    assert count=={1:1,2:169,3:169,5:121}[order(h)]
~~~

Insert $P^j$ immediately before $T$ in every slot. All these knots are units by exact substitution, including $j=0$. Base at an exterior segment. Each coloring of $J(T)$ has exactly $(\prod_i D_{o_i})^j$ extensions, where $o_i$ are the orders of its slot differences, and every coloring arises this way. The trivial coloring gives base one. Any unequal pair would give a strictly larger base and all coefficients are positive. Under **L** this cannot happen. The boundary relation in [the transfer proof](transfer.md) gives equality on the output side too.

### Recovering the scalar even at index zero

Apply the result just proved to $J(T^n)$ for all $n\ge0$, including straight insertion at zero. The horizontal transfer preserves the left difference $l=yx^{-1}$, so only the $l=1$ block occurs, at every stage. That block is convolution by $Q_1$ from [the transfer proof](transfer.md). Its entries are nonnegative, its row sum is $D=a(C_0(T))$, and it is symmetric because each element of $A_5$ is conjugate to its inverse under $S_5$. It has no zero eigenvalue by the [modulo two calculation](strategy.md). If it is supported just on the identity it acts by $D$ times the identity and (1) follows at once.

Otherwise its support generates $A_5$ by normality and includes $1$ by the constant coloring. Dividing by $D$ gives a connected symmetric stochastic matrix with positive diagonal. Thus the top eigenvalue is simple and strictly dominates all others in absolute value, by the maximum principle and absence of period two. Its projection is the uniform matrix. Contract the $k$ copies of the $n$th matrix power against the fixed nonnegative exterior coloring table restricted to equal pairs, with an exterior arc based. The result is $a(J(T^n))$. At $n=0$ this contraction works because all colorings of $K_0$ already have equal input pairs by the probe argument for the straight tangle. The leading term is $cD^{kn}$ for a constant $c>0$, since the projection has strictly positive entries and at least the constant exterior coloring occurs.

All eigenvalues are real and nonzero. Restrict to even and odd $n$ separately. Each gives a sum with positive bases from its first index onwards. The dominant term survives on both subsequences with the same coefficient $c$ when expressed in the original $n$. By **L** each has just that term. Evaluating at zero gives $c=a(K_0)$ and at one proves (1).

## Consequence for the global question

In the [global equivalence](global.md) with **L**, one may require the remaining diagrams to admit **neither** the disk reduction **nor** the following simultaneous reduction. Take an exterior and $T$ as above exhibiting $J(T)$ as the given diagram, with $K_0$ and $C_0(T)$ both having strictly fewer displayed crossings. Then (1) descends to these cheaper exact units. Induction on crossings is unchanged, and any prime divisor must persist on one of the cheaper knots. In particular the reflected degree-gap case reduces whenever the constituent tangle has a crossing, since it appears at least twice. Even for a single slot with a crossing-free exterior, one can [absorb the suffix into the exterior](diagonal-review.md) and descend on the first copy. The support question for diagrams without either reduction remains open. One arbitrary exact unit closure has not supplied a general way to produce such an exterior.
