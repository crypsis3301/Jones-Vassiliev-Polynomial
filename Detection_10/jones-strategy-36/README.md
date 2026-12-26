# Jones detection strategy competition

**Decision.** No proposal qualifies for a development round. The question remains whether a classical knot with ordinary normalized Jones polynomial one must be unknotted. The finite tests below exclude specific constructions or refute proposed lemmas. They do not exclude arbitrary Jones units.

[Protocol](protocol.md) · [Initial proposals](proposals.md) · [Six-point calculations](six-points.md) · [Geometric comparison](caps.md) · [Khovanov tests](endpoints.md) · [Checkpoint](STATE.json)

## What happened

Three researchers, each starting from the conjecture alone, independently chose to modify an unknot across a six-point cut. Two used rotational symmetry and the third proposed a single equality of bracket coefficients. Because all three were searching for a counterexample, a second pair received the same question with the goal restricted to proving detection. Both proposed that reduced Khovanov homology must have an outer quantum degree visible in the Jones polynomial. Five independent starts thus supplied two main strategies. Independence of context did not ensure diversity of ideas.

| Proposal | Decisive test | Decision |
|---|---|---|
| A. A threefold rotor with rational exterior | The rational-rotor source encounters the earlier [cut-disk obstruction](../../Detection_9/jones-moment-10/rotor.md). The general rational **exterior** case is a different question. | Defer. No suitable asymmetric filling was produced. |
| B. A tangle fixed algebraically by a flip | Braid and turnback presentations give actual symmetry in the unknot closure. A derivative rules out symmetry for every nonzero member of the archived five-strand family with arbitrary three-braid factors. The [finite cap test](caps.md) detected no gap between algebraic and geometric symmetry. | Keep as a possible disproof construction. There is no verified example to develop. |
| C. Undo the braid of a threefold rotor | The three-braid modular quotient and writhe make the rotor equal to its flip. | Retire this implementation. |
| D. Rational Khovanov extreme with a nonzero Euler coefficient away from degree zero | Both ends cancel on a knot summed with its mirror. A tabulated prime also fails the proposed implication. | Retire the lemma. |
| E. Same parity at an outer mod-two Khovanov degree | Direct cube computation gives opposite parities. Taking connected powers defeats any fixed number of outer columns at both ends. | Retire the lemma. |

## What would change the decision

The most concrete surviving test is B. Fix the adjacent cap system $H=(12)(34)(56)$ and a marked boundary braid $\beta$. For a **disproof**, it is enough to exhibit both of the following.

1. The bracket vector of $\beta H$ is proportional to that of $H$ over the Laurent function field.
2. At least one of the three cap curves transported by $\beta$ represents a nontrivial word in the free group of the exterior of $H$.

The first is an exact polynomial identity. The second is a topological certificate that the tangle has changed. [Round 09](../../Detection_9/jones-moment-09/closures.tex) then provides a candidate closing tangle that converts the mismatch to a nontrivial Jones unit. Any positive witness would require independent verification of the braid, the closing diagram and the nontriviality certificate. This construction has no converse for arbitrary knots. The failure of a bounded search cannot prove detection.

A new proposal should supply a reason for such a mismatch, or some other input that closes a missing inference. Increasing the depth limit alone is not a reason. For a proof, require a mechanism acting on every remaining candidate that uses exact unity, and name the first step where a nontrivial knot and the unknot can no longer behave alike. For the next blind comparison, assess distinct mechanisms rather than counting submissions. Replace duplicates before a costly development stage.

## Records and checks

Five fresh candidate contexts were followed by separate reviews of the braid reduction, derivative calculation, cap comparison, search implementation and Khovanov argument. The reviews are by models, with no external peer review or formal verification. The cap comparison checked 28,329 classes, using actual geometric tests on every merge. Its depth bound is eight adjacent signed half twists from the specified caps. The 51,122 merges per run were all certified. The Khovanov example uses a direct calculation over both fields. The separate prime example relies on the Dartmouth table. See the linked records for limitations.

Run the following in this directory with a shell supporting pipefail.

~~~sh
set -eo pipefail
python3 -IB caps.py 8 1000000007 37 | cmp - caps-37.txt
python3 -IB caps.py 8 998244353 179 | cmp - caps-179.txt
python3 -IB endpoints.py | cmp - endpoints.txt
python3 -IB ../../Detection_9/jones-moment-09/explore_powers.py
python3 -IB ../../Detection_9/jones-moment-09/algebra_test.py
sha256sum --check SHA256SUMS
~~~

The [Round 35 paper](../jones-moment-35/README.md) and the sibling Jones repository were kept unchanged. This is a local review, with no new paper or publication.
