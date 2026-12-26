# Growth and Jones detection among all knot types

[Paper VII](all-knots.pdf) · [LaTeX](all-knots.tex) · [Paper VI](../jones-moment-24/jones-jets.pdf) · [Paper V](../jones-moment-23/exponential-gap.pdf)

## What can one exception do?

Let $U_N$ count **all** nontrivial oriented knots with $V_K=1$ through minimum crossing number $N$. Let $A_N$ count all nontrivial oriented knots of determinant one through the same bound. Both counts include composites, in every genus.

[Theorems 1 and 2](all-knots.pdf#page=1) give a growth rate and an exponential gap. For some $b>0$ and all sufficiently large $N$,

$$
1<\Lambda=\lim_{N\to\infty} A_N^{1/N}<\infty,
\qquad
U_N/A_N\le e^{-bN},
\qquad
\limsup_{N\to\infty}U_N^{1/N}<\Lambda.
$$

The same conclusions hold if $A_N$ counts all nontrivial oriented knot types, or if the determinant-one population also passes any fixed finite list of the Jones evaluations on page 1. The constants depend on the population. With a suitable $a>0$, the estimate covers every polynomial with coefficient norm below $e^{aN}$. The counts are cumulative. No numerical exponent is claimed.

**Detection remains open.** One prime exception $P$ would give distinct connected powers and $U_N\ge\lfloor N/c(P)\rfloor$. Even $\liminf U_N/N=0$ would rule that out. The estimate above divides by an exponentially growing count. [The last paragraph](all-knots.pdf#page=22) explains why finitely many prime exceptions would give polynomial growth and infinitely many would give faster growth than every fixed power. Neither is excluded.

## Why the proof extends to composites

1. [Section 3](all-knots.pdf#page=3) puts tethers around the boundaries of small regions in a projection. The protected cycle in [Figure 1](all-knots.pdf#page=5) confines the cuts used to separate large modified prime factors. The row is drawn with the small factors still attached. We cancel them when reading the row by prime decomposition. This avoids assuming monotonicity or additivity of crossing number. With sublinearly many summands the growth rate equals the prime rate. Equality in the unrestricted case is open.
2. [Section 4](all-knots.pdf#page=11) adds three fixed letters at bounded cost. [Figure 2](all-knots.pdf#page=12) shows how successive lifts link. The threefold branched cover of the resulting large prime has enough simplicial volume to apply [Agol and Liu, Theorem 4.1](https://arxiv.org/pdf/1006.5262#page=17). Maps from the bounded residual cover groups cannot obscure this prime in the group calculation.
3. [Section 5](all-knots.pdf#page=13) projects the diagram to one prime by a degree-one map. A compactly supported class survives in the appropriate cover. All selected arcs stay in one part when the knot is split, so their feet keep their cyclic order. The constants in Proposition 10 are independent of the size threshold on residual primes.
4. [Sections 6 and 7](all-knots.pdf#page=18) count actual disjoint marker balls. Theorem 12 gives linearly many such balls outside an exponentially small fraction. [Theorem 3](all-knots.pdf#page=2) gives linear divisibility in each fixed eligible ideal. No conclusion about linearly many incompressible tori in a composite cover is asserted.
5. [Section 8](all-knots.pdf#page=20) gives the full exponential rate for every prescribed first nonconstant Jones coefficient at one in degrees from two to $\gamma\log N$. A single polynomial suffices for each choice of $N$ and degree. Thus the gap for $U_N$ still holds if the comparison knots must pass the Taylor tests through degree $\lfloor\gamma\log N\rfloor-1$. [Paper VI, Theorem 6](../jones-moment-24/jones-jets.pdf#page=11) separately bounds the order of a **nonzero** polynomial difference. It cannot tell which knot realizes an identical polynomial.

## Evidence and scope

The integrated manuscript governs. The [frame](frame-audit.md), [row](row-audit.md), [volume](volume-audit.md), [projection](project-audit.md), [packing](pack-audit.md), [additivity](additive-audit.md) and [integrated](referee.md) reviews are independent model checks of the stated steps conditional on their cited inputs. There has been no external peer review, formal verification or study of priority.

The [initial construction](composite.md), [cover argument](shield.md) and [reduction](reduction.md) document development. The manuscript uses the commutator subgroup in the quotient argument, assumes cover degree at least two in the disk argument, and uses the additive packing number for the general marker pair of III. See [selection](selection.md), [target](target.md) and [checkpoint](STATE.json).

The deterministic [finite examples](check.py) check the row separation bound for even sizes 4 through 18, a finite case of the mod-three coinvariant argument, and the charging arithmetic. They do not verify the topology or the asymptotic theorems. Run with Python 3.10 or later, pdfLaTeX, TikZ and mathpazo.

~~~sh
sha256sum --check SHA256SUMS
python3 -I check.py | cmp - check.txt
mkdir -p build
for pass in 1 2 3
do
    pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error -output-directory=build all-knots.tex
done
~~~
