# Trial 26 · How many knots survive increasingly precise Jones tests?

**For all sufficiently large crossing intervals $(N,2N]$, at least $\exp(c\sqrt N)$ distinct knots pass the tests below and still have nonconstant Jones polynomial.** Here $c>0$ is an absolute constant, and the tests get stronger with $N$.

Set $h=\lfloor(\log_2 N)/18\rfloor$. Count unoriented classical knot types by minimal crossing number, distinguishing distinct mirrors. The examples simultaneously

* belong to [C2](BASELINE.md), including both geometric tests from Trial 25 in **every** presentation,
* have $H_1(\Sigma_4(K);\mathbb F_5)=0$,
* agree with the unknot on every Jones evaluation at a root of unity of order at most $h$, and
* agree with the unknot in the Taylor expansion of $V_K(t)$ at one through degree $h$.

Order twenty is included once $h\ge20$. For any $0<\alpha<1/9$ the [quantitative theorem](growing.md) gives the bound $\exp(cN2^{-9h})$ uniformly for $20\le h\le \alpha\log_2 N$. For **any fixed** Taylor depth and any fixed finite list of root orders the lower bound is exponential in $N$, with list-dependent constants. These are statements about the population selected by the tests. They do not require a single knot to pass tests of arbitrarily high precision. They do not assert that the constructed knots are prime.

## How the count works

Take many distinct companions and apply iterated untwisted Whitehead doubling. Each iteration gains one order of Taylor agreement in the bracket calculation. Cabling at a common multiple of the chosen orders supplies the exact values. Then add copies of one carefully chosen nonunit with matching tests. Stop the first time the crossing number exceeds $N$. The cost of one extra copy puts the result in the interval without assuming crossing additivity. Unique factorization controls collisions. A Wronskian estimate ensures that the repeated polynomial factor is enough to pass the braid test in every diagram. Controlling the costs as the tests grow is essential for the stated uniform conclusion.

| Proof | What was checked | Independent review |
|---|---|---|
| [Braid estimate](asymptotics.md) | Multiplicities of repeated factors and the crossing filtration | [Review](asymptotics-review.md) |
| [Exponential count](exponential.md) | Satellite construction, first four Taylor orders and a finite root list | [Review](exponential-review.md) |
| [Arbitrary fixed depth](depth.md) | Nonconstant polynomial with prescribed Taylor agreement, and first crossing of the budget | [Review](depth-review.md) |
| [Growing tests](growing.md) | Uniform bounds on costs, fibers, span and multiplicities | [Review](growing-review.md) |

The input count uses the [enumeration of two-bridge knots recorded by Suzuki](https://arxiv.org/pdf/1606.04677#page=7). The output estimate concerns all knot types in the stated comparison, allowing composites.

## Score under the revised coordinator

Write $T$ for agreement at a primitive twentieth root, equivalently all its conjugates. Write $r$ for the fourth-cover rank over $\mathbb F_5$. The [previous trials](../jones-trial-25/RESULTS.md) realized every even rank in C2.

| Outcome | Decision |
|---|---|
| Objects | $C_2\cap T$ is strictly smaller than $C_2$. This is a diagnostic extra Jones evaluation. No independent global consequence of the exact identity is promoted, so the standing comparison remains C2. |
| Attainable values | $0$ survives in $C_2\cap T$. Whether **any** positive rank survives there is open. Eliminating known rank-two examples does not settle the question. |
| Asymptotics | The new lower bound rules out a polynomial upper bound on the total number of survivors even for the specified growing tests. No improved upper bound on genuine Jones units was proved. |

The [two previous rank-two examples](../jones-trial-25/03/VERDICT.md) have twentieth-root field norms $429580484401$ and $39055818038761$ for their 84- and 86-crossing diagrams, respectively. Both norms exceed one, so no positive connected power passes T. See the [direct bracket calculation](replay.py) and [output](replay.txt). More generally, the [exponential count](exponential.md) gives exponentially many C2 nonunits failing T at each rank $2k$ for $1\le k\le\lfloor N/48\rfloor$.

The [three-strand argument](forward.md) and [review](forward-review.md) explain why the ordered pair of pure commutator words from Trial 25 cannot restore positive rank under T. A separate [bounded search](adversary.md) and [review](adversary-review.md) give an obstruction for a different set of words. Both are checks on particular constructions. There is no reduction of arbitrary knots to either form.

## What remains for detection and finiteness

For the original [questions](CONJECTURE.md) the [Trial 21 upper estimates](../jones-trial-21/RESULTS.md) remain in force. With the [Detection 6 definitions](../../Detection_6/README.md), $B_N=o(9.855^N)$ for the cumulative number of unoriented units and $Z_N=o(9.855^{2N})$ for the weighted interval statistic. In contrast, $Z_N\to0$ along one unbounded sequence would prove detection, and $Z_N=O(N^D)$ there for some fixed finite $D$ would prove prime finiteness. These sufficient bounds remain open.

The [visibility estimate](../../Detection_6/jones-visibility.tex) already makes the combined contribution of **all nonunits** to $Z_N$ at most $O(e^{-bN^2})$ for some $b>0$. The survivors counted here are among them. Their number demonstrates exactly what is lost when one replaces the weights by a headcount. The estimate neither obstructs a sharper argument using the actual weights nor proves any new density statement. A concrete check for any proposed nonnegative upper estimate is to evaluate it on the constructed knots. If it assigns at least $N^{-D}$ to every survivor, for a fixed $D$, its sum is at least $N^{-D}\exp(c\sqrt N)$ and cannot give a polynomial bound. This applies to that estimate alone. The actual visibility weights pass this check.

## Reproduction

Run these commands from this directory.

~~~sh
sha256sum -c SHA256SUMS
python3 -IB replay.py
~~~

The Python calculation uses the standard library and [integer norm code](order20.py). It evaluates both earlier examples and checks the first three recursion depths. The separate JavaScript block in [the bounded search](adversary.md) reproduced 2,236,095 words, 1,017,288 modular passes and zero simultaneous positive-rank hits. Counts of words are not counts of knot types. The new mathematical arguments received independent model reviews. The computations are finite checks, with no formal proof certification. The [checkpoint](STATE.json) and [baseline](BASELINE.md) describe this one local follow-up. No changes were made to the Jones repository or to the meta-theory.
