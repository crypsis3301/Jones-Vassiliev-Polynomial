# Trial 15 — counting and visibility

**Target.** Does the dilation theorem together with the asymptotic visibility law rule out every nontrivial classical knot with Jones polynomial one?

**Status.** General detection remains open. These two asymptotics are compatible with an exception in a formal model. No realization of that model by a knot is claimed.

The starting revision is [ab17fb76](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/tree/ab17fb76c90e6d98f90120aca6980a79e43abd7a/Detection_5). The input papers are the dilation and row papers. See the [proofs](../jones-visibility.tex) and the [seven-page draft](../jones-visibility.pdf).

## Results and review

* Sections 1 and 2 establish a uniform harmonic lower bound from a single prime exception and give leading constants for every positive finite number of oriented exceptional primes. The argument uses additive ordinary genus and subadditive crossing number.
* Lemma 2 controls gaps in every admissible residue class using independence of rotated powers and an Euler Wronskian. Theorem 3 gives a common finite index separating visibility for nontrivial units from visibility for nonunits at bounded quantum span. It gives no lower bound of that size for a general nontrivial knot.
* Theorem 1 considers all knot types in the crossing budget. Section 5 proves the summability threshold and the interval criterion. The latter received a separate model review. Section 6 gives the formal model with one exceptional prime, sparse units and the same asymptotics.
* Independent model reviews checked the algebra, constants and probability argument. Further reviews covered the growth laws and the formal model. Clarifications include the order of reversal, the reciprocal polynomial at an endpoint and a uniform bound for the extra formal primes. These are model reviews, without external peer review or machine-verified proofs.

## Reproduction

Run the following in this directory.

~~~sh
python3 -IB check_gap.py
cd ..
python3 -IB check.py --build
~~~

The exact integer check passed on 55,954 eligible triples, 119,366 admissible classes and 5,916,092 blocks. The additional test in residue zero covered 3,914,940 blocks. It also checked 3,740 shifted binomial distributions. These are finite tests. The draft was compiled in three pdfLaTeX passes, with all seven pages inspected.

## Remaining inference

A limit for each fixed knot does not justify exchanging a limit and a growing sum. Theorem 3 handles that problem for nonunits. An upper bound for the absolute contribution of low-visibility types is still missing. One discriminating next step is to test a bound on the sum of the weights over crossing intervals from N to 2N, using a property of realizable diagrams that fails for the formal example. For a single exceptional prime P, subadditivity gives c(P_m)/m tending to a positive constant by Fekete's lemma and the genus lower bound. Therefore the powers in each such interval contribute a quantity tending to A_P log 2 even with weights evaluated at the upper budget. A vanishing interval estimate based on genuine diagram structure would suffice. No such estimate is claimed here.
