# Independent check of the annular transitions

I used the [round baseline](target.md), including the sibling revision
86ed3865ded031693776f7a9decb3c9e98f73b95 and prototype through 29.
I saw the proposed constants and [tensor implementation](annulus.py)
before writing the independent [planar calculation](ladder-review.py).
Its only pattern data are transcribed from
[Note 08, Section 3](../../Detection_9/jones-moment-08/companions.tex), with the
specified three extra positive crossings.

**Verdict.** For this pattern $P$, with diagram framing or preferred
zero framing, put $h=A^{-2}-1$ near $A=-1$. In the annular skein,
with $e_0=1,e_1=z,e_{r+1}=ze_r-e_{r-1}$,
$$
  [e_{r+2}]P(e_r)=-96r(r-1)(r+4)h^3+O(h^4)
                 \qquad(r\ge 0).
$$
Every larger output index has zero coefficient modulo $h^4$.
In particular this transition exists at every $r\ge2$. One can even
choose a single composite taking $e_2$ to a vector with every index
$2,4,\ldots,2+2a$ present, for any prescribed $a\ge0$.

## Diagram, writhe and framing

Read $\sigma_1^3 B$ from top to bottom, with the cup at incoming
positions 4 and 5, the cap at outgoing positions 1 and 2, and the
ordered seam joining outgoing $3,4,5$ to incoming $1,2,3$. The
extra braid is disjoint from the incoming cup. The permutation of
$B$ is trivial. Starting down incoming 1 traverses the strands of
$B$ in the signed order $2,-1,-4,5,3$ and returns to the start.
This accounts for all strands. Seam orientations are $+,-,+$, giving
winding one, and signs at the start of $B$ are $-,+,+,-,+$.
Reversal negates all signs and preserves the unoriented bracket,
writhe and absolute winding.

The conjugating parts of $B=uTu^{-1}$ cancel in the oriented writhe,
since $T$ is pure. Label 2 is in position 5 at the start of $T$,
where it crosses each of the other four labels twice with a total of
zero signed crossings. Each crossing of the gap has opposite-oriented
arcs, so the writhe is $-3$. In contrast, the exponent sum used to
strip the bracket is $8+3=11$. Thus the diagram bracket of the
$m$-parallel is $A^{11m^2}$ times its stripped value. Restoring only
$(-1)^m$ changes that bracket by a unit with constant term one in
the local coordinate $h$. This preserves the first nonzero order
and coefficient at each fixed positive excess.

The exact ordinary calculation below gives $P(z)=Fz$ in the
diagram framing, with $F(-1)=1$. If $f(x)$ denotes the stripped
coefficient in $x=A^{-2}$, then $F=A^{11}f(x)$. Normalizing the
unknotted closure gives
$$
   W=V_{P(U)}=(-A^3)^3 F=-A^{20}f(x),\qquad t=A^{-4}.
$$
The script verifies exponents $-19$ through $18$ at the two ends,
$W(1)=W(-1)=1$ and $W'(1)=0$. In particular the multiplier has span
37. Preferred embedding preserves linking of disjoint curves in
the torus, since the linking difference factors through the two
homology classes and vanishes on parallel longitudes. Three positive
framing curls on $P$ therefore give preferred zero framing for all
companions. On $e_r$ this multiplies by $\theta_r^3$, with
$\theta_r=(-1)^r A^{r(r+2)}$. Indeed one positive framing change
gives $r$ curls and $r(r-1)$ positive through crossings on the
projector. As $\theta_r(-1)=1$, the displayed cubic coefficient is
unchanged. On ordinary knots the multiplier is $W$, independently
of the orientation chosen, with $V_{P(C)}=WV_C$.

## Direct planar calculation

Use the space $H_{n,k}$ of planar matchings from $k$ inputs to $n$
outputs with every input through, modulo any loss of through strands.
For an endomorphism $D$ on $n$ strands,
$$
   [e_k]\operatorname{cl}_{\rm ann}(D)
       =\operatorname{tr}_{H_{n,k}}(D).
$$
Here is a direct proof. Resolve to planar diagrams and evaluate
contractible loops by $\delta=-x-x^{-1}$. If a diagram has an
adjacent outgoing cup, factor it as $C g$, with $C$ inserting that
cup. Move $C$ to the other end to get $g C$ on $n-2$ strands.
Annular closure is unchanged and so is the trace by cyclicity for
rectangular matrices on $H_{n,k}$ and $H_{n-2,k}$. A diagram lacking
such a cup must be the identity. Its trace is the number of length
$n$ nonnegative up-down paths ending at $k$, by reading a closing
endpoint as a down step and all other endpoints as up steps. This
is $[e_k]z^n$ by the recurrence for $ze_j$. This proves the formula,
including $H_{n,k}=0$ for $k>n$.

For $G_m=P(z^m)$ the script works on $3m$ endpoints, appends $m$
nested cups, acts by the $m^2$ crossings for each braid letter and
then removes $m$ nested pairs at the left. It moves the rightmost
strand of the left bundle first. Each letter acts by $I+x^s E_i$
for $s=\pm1$ and the planar cup-cap $E_i$. When the positions are
already paired this is $-x^{2s}$ times the state. Joining two
defects kills the $E_i$ term. Any other join reconnects the former
partners. Final caps charge $\delta$ for each loop. Only the original
matching contributes to each diagonal entry.

The calculation uses integer coefficient tuples modulo $h^4$ with
$x=1+h$, plus an untruncated Laurent calculation for $m=1$.
Run from the Detection_10 directory using

~~~sh
python3 -I jones-moment-30/ladder-review.py
~~~

The script completed with all assertions passing. The exact
$[e_3]G_1$ is zero. The positive excess coefficients
$[e_k]G_m$ through cubic order, with the stripped sign restored, were

| $m$ | $k$ | orders $0,1,2,3$ |
|---|---|---|
| 1 | 3 | $0,0,0,0$ |
| 2 | 6 | $0,0,0,0$ |
| 2 | 4 | $0,0,0,-1152$ |
| 3 | 9 | $0,0,0,0$ |
| 3 | 7 | $0,0,0,0$ |
| 3 | 5 | $0,0,0,-4032$ |

The parity of winding and the $3m$ seam bound exhaust the cases.
The nonzero degree-four term for $m=2$ already forces wrapping
three, since a one-point meridian would give degree at most two
for every framed double. The gap adds no extrema. Cutting at the
seam still gives one monotone arc and two with one extremum each,
all individually unknotted. Thus the local-knot and prime satellite
arguments of Note 08, Sections 7–8, apply to nontrivial companions.
The untwisted crossing bound is $63+15c(C)$ by the same construction.

## Tensor cross-check

I reran the six corresponding entries of [annulus.py](annulus.py)
and the [ordinary tensor check](mah-ordinary.py). Both give the same
table modulo $h^4$. The first uses colored inputs and powers of $w$
for $z=w+w^{-1}$. The second uses uncolored inputs and powers of
$w$. These tables agree at the largest positive excess at its first
order, by monic triangularity in both variables. The planar check
above avoids both reductions.

In the tensor formulas the cup $U=01-x10$ and cap
$C=\langle10|-x^{-1}\langle01|$ are inverse matrices under bending
one leg, with $CU=\delta$. The apparent exchange of 0 and 1 from
Note 08 is a global basis swap. At a positive crossing $10$ has
stay coefficient $1-x^2$ and at a negative crossing $01$ has stay
coefficient $1-x^{-2}$. The other unlike pair only swaps, and all
swaps have coefficient $x^s$ after stripping. The diagonal weight
$D=\operatorname{diag}(w,w^{-1})$ preserves the cup and cap under
$D\otimes D$. Hence the trace weighted by $D^{\otimes n}$ can move
past cups by the same rectangular trace argument as above. Its value
on the identity is $(w+w^{-1})^n$, proving the annular trace rule.

For completeness let $S_i=I+xU_i C_i$. The projection used in
[the tensor discussion](synth.md) actually belongs to the planar
algebra over $\mathbb Q(x)$. One expression is
$$
 Q_r=\frac{\sum_{\pi\in\mathfrak S_r}x^{-2\ell(\pi)}S_\pi}
             {\sum_{\pi\in\mathfrak S_r}x^{-2\ell(\pi)}} ,
$$
where $S_\pi$ uses a reduced positive braid lift. The braid relations
give independence of the reduced word. Pairing permutations related
by left or right multiplication by an adjacent transposition and using
$S_i^2=(1-x^2)S_i+x^2I$ proves $S_iQ_r=Q_rS_i=Q_r$. It acts as
identity on the common cap kernel and is symmetric by transposition.
In weight $a$ this kernel has basis
$v_a=\sum_{|u|=a}x^{-\operatorname{inv}(u)}u$, by adjacent swaps.
Thus $Q_r=\sum_a v_a v_a^t/N_a$, $N_a=v_a^t v_a$, with
$N_a(1)=\binom ra\ne0$. Its weighted closure equals
$\sum_a w^{r-2a}=e_r(w+w^{-1})$, proving the claimed color.

The projector passes a bundle crossing by the braid relations,
and it passes a nested turn by bending the projector through
$180^\circ$, which fixes the displayed symmetrizer. Equivalently
the nested cup is a sum of $u\otimes\overline{u^{\rm rev}}$ with
coefficient $(-x)^a$ for $|u|=a$. Reversed complement preserves
inversion count, so applying the projector on one side projects both
and gives coefficient $(-x)^a/N_a$ on $v_a\otimes v_{r-a}$.
The nested cap evaluates this pair to $(-x)^{a-r}N_a$.
Since the closure is one knot, its single projector can be duplicated
along it by idempotence and sliding. No separate unprojected loop
is lost. The three seam weights sum to $r-j$ ones for the power
$w^{r+2j}$. The trace at this weight is the sum of diagonal entries
in the projected basis, without extra factors of $N_a$. This checks
the normalization and all cup, cap and trace factors independently
of the finite data.

## Passage to every index

The divisibility argument of [mah-pattern.md](mah-pattern.md)
applies to blackboard parallels, whose sublinks inherit the
parallel framing. In the cumulant difference at a mixed crossing,
partitions separating the two components cancel, and both smoothings
merge them. Putting one component above the rest by mixed crossing
changes gives cumulant zero. Repeating expresses the size-$s$
cumulant $C_s$ as $(A-A^{-1})^{s-1}$ times a signed sum of merged
loops, each of absolute winding at most $s$. At $A=-1$ a crossing
change and a framing curl both preserve the bracket. Any loop then
has the same value as a freely homotopic representative meeting
a meridian $|\operatorname{wind}|$ times. This gives
$$
 C_s=O(h^{s-1}),\qquad \deg_z [h^{s-1}]C_s\le s.
$$
The parameter is valid over $\mathbb Q$ since $A=-(1+h)^{-1/2}$.

In the inverse partition formula for $G_m$ the order-zero singleton
is $z$. At the first possible positive excess at order $q$, all
order $q$ must be on one block, since products of lower orders
cannot increase degree above total block size. The other blocks
are singletons. The displayed bound excludes block size $q+1$
and the exact ordinary calculation excludes size one. Thus only
sizes $2,\ldots,q$ can occur. By induction the six entries above,
converted to powers of $z$ by triangularity, rule out positive
excess at orders below three for every $m$. They also rule out
excess greater than two at order three. At excess two they give
$$
 [h^3 z^{m+2}]G_m
   =-1152\binom m2+(-4032+3\cdot1152)\binom m3
   =-96m(m-1)(m+4).
$$
Lower input powers in $e_m$ would need excess greater than two.
Higher output powers cannot occur at this order. This proves the
claimed colored formula, including the exceptional inputs 0 and 1.

## Retaining all the chosen colors in one composition

Give the pattern zero framing. A positive disk twist $T$ acts by
$\theta_s$ on $e_s$. It changes the linking with a parallel by
the square of the winding, here one. Indeed each ordered pair
of passages, one from each component, contributes the product of
its signs to the change. Thus the zero-framed twisted pattern acts
by $P_k=T^k P T^{-k}$. Specialization at $A=-1$ gives the identity
on the entire skein, since $G_m(-1)=z^m$.

For a finite vector $v=\sum_{s\in S}a_s e_s$ with all $a_s\ne0$,
the coefficient at a desired $t$ after applying $P_k$, divided
by $\theta_t^k$, is
$$
 \sum_{s\in S} a_s [e_t]P(e_s)\,\theta_s^{-k}.
$$
If one summand has nonzero coefficient, at most $|S|-1$ distinct
nonnegative integers $k$ give zero. Otherwise the matrix on $|S|$
such integers would annihilate a nonzero vector. Its determinant
has a unique highest power of $A$ by strict rearrangement of the
distinct integers $k$ against the distinct exponents $-s(s+2)$.
The monomial signs do not change this conclusion.

Start with $e_2$. If $2,4,\ldots,2+2a$ are present, their diagonal
transitions are nonzero by specialization, and the new index
$4+2a$ has a nonzero incoming transition by the cubic formula.
The union of forbidden integers for these $a+2$ targets omits
some $0\le k\le(a+2)(|S|-1)$. This proves the simultaneous assertion
by induction. Also $|S|\le3^a+1$ by parity and the seam bound.

These conclusions verify local skein transitions and their survival
under a suitable sequence of twists. The ordinary multiplier already
has positive span. The calculation supplies no decision of the
original detection question, no new exclusion in the round comparison,
and no finiteness or absolute counting result for prime units.
