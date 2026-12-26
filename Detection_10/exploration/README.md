# Mathematical exploration system

## Latest run

[Version 4 research record](v4/README.md) · [Bridge construction](v4/TRANSFER.md) · [Current planner](v4/round-05/index.html)

Every Jones unit has independent bracket vectors on the two sides of every bridge sphere with at least two bridges, at every nonzero complex specialization in the full matching space. A related test at reciprocal values modulo 11 rules out unity for knots that pass all finite-type tests through any prescribed order. A separate integral vector would give a counterexample if it were realized by a braid. Realization and Jones detection remain open.

## Version 3

[Version 3 research record](v3/README.md) · [Interpolation theorem](v3/INTERPOLATION.md) · [Current planner](v3/round-04/index.html)

Version 3 determines exactly which finite Jones expansions are possible in a prescribed integral Alexander module. It also gives an algorithm producing four-braid representatives of every attainable unrestricted expansion. Exact Jones detection remains open.

## Version 2

[Version 2 and its research record](v2/README.md) · [General theorem](v2/PROOF.md) · [Five-strand theorem](v2/FIVE.md) · [Version 2 planner](v2/round-03/index.html)

The new experiment combines finite braid actions, alternating groups and Jones calculations. Hyperbolic knots can match the full collection of tests specified in the theorem at the unknot while having any sufficiently large prescribed bridge number. The least size of a quandle giving a nonconstant coloring can be prescribed along an unbounded sequence. Exact Jones detection remains unresolved. The first two runs below are retained as the baseline.

[Open the Jones report](jones/round-02/index.html) · [Read the proofs](jones/PROOFS.md) · [Inspect the code](../math_explorer/) · [Reproduce the run](../math_explorer/check.py)

The first project asks whether the normalized Jones polynomial detects the unknot in all classical knots. **Unresolved.** The first two snapshots have six minimal sets of open premises. They reduce to four classes when we test interchangeability without passing through the target. Three single-premise plans are individually equivalent to detection. The remaining plans need the ordinary-to-higher-color lift and a separate full-sequence detection theorem.

## What changed in this run

- A coding theory approach proposed using low-degree polynomials to turn one resolution into many. The [gap and interlacement argument](jones/PROOFS.md) shows that on an n-crossing shadow, supporting only minimal resolutions with a fixed second Jones coefficient requires degree at least n^(2/3)/7 over **any** field. This also gives a sufficient certificate of nonminimality if a suitable same-knot polynomial is available. No assignment of such certificates to all units is known.
- The exact computation for [Ren’s braid block](https://arxiv.org/pdf/2609.11084#page=4) led to a search for a law across two opposite variable powers. The search recovered an integer root and a scalar dependence without a supplied modulus. A separate dual-number argument verifies the parameter dependence. Under the specified through-coefficient cancellation, k+2 divides three times the knot determinant. For k=3 this excludes a Jones unit for all separate input and output tangles and any companion.
- The [wiring test](jones/wiring.json) found 32 algebraic matches among 7,644 wiring instructions. A geometric argument using the known low-crossing result rules out all of them. The computation itself only checks brackets and connectivity.
- Adding the reviewed divisibility theorem creates a new derived statement. The number of open plans for detection remains the same. This is progress on ruling out a construction. It establishes no exclusion of hypothetical Jones units in general.

## Run locally

Use Python 3.10 or later with the standard library and SQLite FTS5. Run these commands from the prototype root. The offline report needs only a browser. No network account or background service is required.

~~~sh
python3 -B -m unittest discover -s tests -v
python3 -B -m math_explorer.check
python3 -B -m math_explorer run exploration/jones/library-next.json --offline --out /tmp/explorer-replay
python3 -B -m math_explorer verify /tmp/explorer-replay
~~~

Each output directory must be new or empty. The archive crawler reads local Markdown and TeX, selecting the jones-* and prime-jones-distribution folders under the archive root. The large SQLite index is a replaceable cache. The full workspace index used 1,503 source files and 16,771 passages. The counts include repeated sources and structural labels are heuristic.

~~~sh
python3 -B -m math_explorer index
python3 -B -m math_explorer crawl "surgery core trace dimension" --hops 2 --limit 6
python3 -B -m math_explorer run exploration/jones/library-next.json --out /tmp/explorer-with-sources
python3 -B -m math_explorer run exploration/jones/library-next.json --offline --without satellite --out /tmp/no-satellite
~~~

A portable copy without the original papers supports the proof replay, tests and algebraic searches. Rebuilding the full text index requires the original sources. Use the same --index path when building, searching and running against a custom cache. Reading passages never admits a mathematical implication.

## Exploration workflow

1. Define finite sorts, named predicates with precise meanings and a goal in a JSON library. [The initial library](jones/library.json) is an example. Atoms have the form `lift Jones third`. Sorts disallow using statements in the wrong domain. Repeated variables such as `?i` must match. Mathematical meanings are supplied by the curator.
2. Run the planner. It grounds rule schemas over the supplied sorts and propagates inclusion-minimal sets of outstanding obligations. It keeps a replayable trace for each support and checks it against an independent forward closure. A cycle needs an independent input. A contradictory library fails. Conditional routes that imply a refuted fact are flagged. The default limits are 25,000 ground instances and 500,000 premise combinations. Exceeding a limit stops the run explicitly.
3. Compare routes by deleting the goal as an intermediate statement and computing the consequences of each set of open facts. The class comparison is conservative for proposed rules. A separate reverse check asks whether assuming the goal already implies the outstanding statement. Removing one specified rule at a time tests dependency. All results refer only to this library.
4. Open the generated HTML report or the task files. Give an explorer the question and scope, then supply retrieval leads after the independent attempt. Give an adversary the precise proposed implication. Ask a verifier to check a proof against the original quantifiers. Run at least one exploratory search outside the proposed routes. This run used fresh agents for the mathematical work. The local command line generates their assignments and records the results. It does not call a paid model or schedule ongoing agents.
5. Submit the proposed implication and its source as a candidate. New vocabulary may be introduced without altering existing definitions. Keep inputs, hypotheses and refutations distinct. A checked rule requires a review referencing both the proposal and the prior library. Use review evidence only after the independent check. The identifiers protect against stale text. They do not authenticate reviewers or verify cited proofs.
6. Re-run against the new library. Record what changed for the target separately from what changed for related questions. Inspect the archived proof and all hypotheses before claiming a mathematical solution.

### Admission example

The [submission](jones/transfer.json) introduces a new predicate, the parameterized determinant law. Its [review](jones/review.json) records the independent check. Both commands start with the same base. Use a fresh destination for each. The first prints the two IDs a reviewer needs.

~~~sh
python3 -B -m math_explorer submit exploration/jones/library.json exploration/jones/transfer.json --out /tmp/pending.json
python3 -B -m math_explorer submit exploration/jones/library.json exploration/jones/transfer.json --review exploration/jones/review.json --out /tmp/checked.json
~~~

An **input** is a declared dependency. A **checked** statement has an associated internal review. An **open** atom or **candidate** rule is an outstanding obligation. A **refuted** atom is forbidden. All code assumes positive Horn implications with finite sorts. It does not decide arbitrary mathematical logic, infer missing definitions from PDFs or formalize topology. The library is local editable data, so its curator controls the trust boundary.

### Exact experiments

~~~sh
python3 -B -m math_explorer lab --h 4
python3 -B -m math_explorer ren
python3 -B -m math_explorer discover
python3 -B -m math_explorer discover --template '[-2,[-1],-2,4,[5],4]'
python3 -B -m math_explorer wiring
~~~

The lab uses closed three-braids with at most ten crossings. The discovery module accepts signed six-braid generators and two oppositely signed variable twists in singleton lists. Fixed crossings must be even in number. It finds common integer roots of the first matrix at the determinant specialization and tries an integral scalar dependence on the other two. Its degree bound and return to the Jones polynomial are proved in the research record. Any new template still needs interpretation and review. No search result alone is a proof of an isotopy.

## Version 1 checkpoint

Start with [the reviewed snapshot](jones/library-next.json) and [the latest report](jones/round-02/report.json). The direct low-degree route cannot simply assume that every unit has a small support polynomial. The particular two-step cancellation in the parameter family is exhausted in the sense specified in the proof. The next agent should supply a mechanism outside these restrictions and identify the first use of exact ordinary unity. A new route only earns credit toward detection once it changes a necessary inference for all knots or verifies an actual nontrivial unit.
