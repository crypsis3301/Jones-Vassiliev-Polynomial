# Arithmetic of Jones counterexamples

This local follow-up concerns the distribution of all oriented prime units in the fixed Jones project. The [proofs](jones-arithmetic.tex) and [verifier](checks.py) use the sum of minimum crossing numbers of oriented prime factors. No use of crossing-number additivity is required.

## What was checked

* Sections 1–6 give Euler inversion, growth, visibility bounds and ordinary signed estimates. Distinguish additive costs from actual crossings, and oriented counts from the unoriented interval statistic. The unweighted dilation input is Detection 5. Separation and the variance estimates are Detection 6.
* Sections 7–9 give the second moment. Independent reconstructions checked the conjugate Euler product, the reflection identity including the endpoint and unknot terms, the all-knot estimate with one common top budget, the growth rate and both Fourier averages. For finite q the sum stabilizes at (1−i)^q. For infinitely many primes keep all subsets of any fixed finite list, then increase that list. The growth theorem is a limsup. No regularity assumption on the prime counts was added.
* Sections 10–14 cover the critical bias, examples, mean law, parity and gap bounds. The simple-pole argument uses the classical parity alternative, cited in the note. The sharp local gap bound was independently checked by testing against functions with Fourier support in the arc. The equal-leading-term models were checked by pairing letters of primitive binary necklaces in both alignments.
* Sections 15–18 use the tangle operation in Trial 21, its verification and the companion argument from Trial 16. Independent review checked the normalized full-twist factor, the lost root at minus one, restoration by the other factors, the sum of the twist costs, the crossing interval and the exponential count. This construction obstructs replacing exact Jones equality with the stated finite tests. It makes no assertion about passing the extra presentation conditions of Trial 25.
* The program uses exact arithmetic. It checks 128 formal prime lists through budget 40, the examples, bracket coefficients, coverage of orders up to 256, sample mixed trees and four large budgets. The computer checks neither classify the satellite exteriors nor establish the asymptotic estimates. The proof review was by models. No formal or human verification is claimed.

## What remains open

No bound on the all-knot signed moment proving finiteness or detection has been obtained. A quantitative next target is an independent estimate on that moment that works without first imposing the Jones identity. Take account of the exponentially many false positives in Theorem 13 before changing the test. The prime gap laws under analytic assumptions are conditional. This round does not claim priority for any result.
