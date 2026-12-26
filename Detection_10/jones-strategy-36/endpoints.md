# Why the two proof proposals stop

After all three initial submissions sought counterexamples, two new researchers received only the ordinary detection question and a request for a proof strategy. Each sent an initial proposal before being shown the archive. The following are their first unsupported lemmas.

* **D, over the rationals.** Use a filtered deformation of reduced Khovanov homology to a single survivor. If extra intervals occur, at least one of the two outermost occupied quantum columns should have nonzero Euler characteristic in a quantum degree different from zero.
* **E, over the field of two elements.** On at least one extreme of greatest absolute quantum degree, all reduced generators of a nontrivial knot should have the same homological parity. Even a weaker requirement that some extreme have nonzero Euler characteristic would rule out complete cancellation there.

The intended endpoint of each argument was the rank-one [Kronheimer–Mrowka detection theorem](https://arxiv.org/abs/1005.4346). The signed Euler characteristic of the reduced groups is $V_K(q^2)$ in our variable. At a given quantum degree the alternating sum of dimensions is taken in the integers, including for coefficients in characteristic two. An edge connecting different quantum degrees in a deformation does not prevent the sources of different edges at the same degree from cancelling. We can test the proposed lemmas without assuming anything about that deformation.

## A test on classical knots

Take $J=10_{132}$. The [Knot Atlas diagram and table](https://katlas.org/wiki/10_132#Khovanov_Homology) give a check on the normalization. [González-Meneses, Manchón and Silvero, §6](https://arxiv.org/pdf/1511.05845#page=15) already discuss the extreme behavior of this knot. The [local computation](endpoints.py) uses the reduced cube and computes the extreme columns directly over both fields. The graded Euler polynomial is

$$
 V_J(q^2)=-q^{-14}+q^{-12}-q^{-10}+q^{-8}+q^{-4}.
$$

| Reduced quantum degree | Homological degrees of the generators |
|---|---|
| $-14$ | $-7$ |
| $-2$ | $-1,0$ |

Each indicated group has dimension one. There are no groups outside these quantum endpoints. For reproducibility the calculator marks arc 1 with the label $X$ in the Frobenius algebra $X^2=0$, shifts the quantum degree by one, and checks that the successive differential matrices multiply to zero in every tested column. It uses exact rational and binary elimination.

Write $B=J\#\overline J$ with $\overline J$ the mirror. Over a field the reduced Khovanov groups of a connected sum are the bigraded tensor product. Indeed choose the two marks at the join. In each resolution the marked circles combine to give one marked circle, leaving the other labels independent. With the reduced shift this identifies the chain groups and the local differentials with the tensor product and its differential. Mirroring dualizes and negates both gradings, as follows by interchanging resolutions and dualizing multiplication and comultiplication. Hence the reduced outer columns of $B$ are

$$
 q^{12}(t^6+t^7),\qquad q^{-12}(t^{-6}+t^{-7}),
$$

where $t$ records homological degree. Both have zero Euler characteristic. The Jones polynomial has quantum endpoints $\pm10$, so the knot is nontrivial. This refutes D and E in their stated global form.

The same example also defeats a fixed number of outer columns. Quantum degrees $10$ and $-10$ are occupied in $B$ because their Jones coefficients are nonzero. In $B^{\#m}$, tensoring classes at $12$ and $10$ gives an occupied column at $12m-2r$ for every $0\le r<m$, and the mirrored choices give the negative columns. All lie outside the Jones range $[-10m,10m]$. Thus at least the outermost $m$ occupied columns at each end cancel. The determinant of $B$ is 25. This construction leaves open a lemma with extra hypotheses specific to a prime Jones unit.

## A prime control for the rational version

The [Dartmouth Khovanov table](https://knots.dartmouth.edu/khovanov_polynomial/) for 16-crossing nonalternating hyperbolic knots contains DT code **khijoLnabcgMEpdf**. We independently re-extracted the indicated [compressed data row](https://knots.dartmouth.edu/~rmaguire/knot_data/khovanov/16n_hyp_khovanov.csv.xz). The outer terms in its unreduced polynomial are $q^{-25}(t^{-9}+t^{-8})$ and $q^1t^4$. The [database generator](https://github.com/ryanmaguire/knot_data/blob/main/scripts/create_database_khovanov.py#L73-L80) uses [JavaKh's rational default](https://github.com/ryanmaguire/knot_data/blob/main/JavaKh/src/org/katlas/JavaKh/JavaKh.java#L69-L84).

For the reduced complex $R$ and unreduced complex $C$, the short exact sequence with subcomplex $R$ shifted down one quantum degree and quotient $R$ shifted up one identifies the outer reduced columns with the outer unreduced ones shifted inward by one. At the lower outer degree only the subcomplex can contribute, and at the upper only the quotient can contribute. The reduced extremes here are therefore $-24$ and $0$, with Euler values zero and one respectively. This is a prime failure of the proposed rational nonzero-degree lemma. It is a table-based check, separate from the direct cube calculation on $10_{132}$.

## Consequence for strategy

The archive had already investigated what ranks and cancellations can do in [Round 04](../../Detection_7/jones-moment-04/README.md), [Round 05](../../Detection_7/jones-moment-05/README.md) and [Round 06](../../Detection_7/jones-moment-06/README.md). A new attempt would have to use the full unit hypothesis and supply a reason these cancellations cannot exhaust the nontrivial homology of a unit. The two proposals do not supply that reason.

~~~sh
python3 -IB endpoints.py | cmp - endpoints.txt
~~~
