# A theorem crawler for frontier mathematics

A local design proposal with two small tests. No background process, skill change or publication is involved. The application asks whether $V_K=1$ implies that a classical knot in $S^3$ is the unknot.

## What should change

The [current derivation theory](../theory.md) and [planner](../planner.py) compute which sets of open premises would suffice in a supplied library. A crawler should discover statements and rules outside that library. Its main task is to find a reason some hypothesis of an imported theorem is true in the original problem. Finding a theorem whose conclusion sounds right is cheap by comparison.

Maintain two separate graphs. One is a working record of analogies, unresolved translations, proof attempts and counterexamples. The other contains verified implications with all side conditions explicit. Only the second graph supplies rules to the planner. Keep one vocabulary fixed to compare gains across a round. If it changes, recompute the baseline on the enlarged vocabulary. A proposed theorem that merely renames the target may have a maximal planner score.

A step in the first graph should record these items.

| Item | Required content |
|---|---|
| Input | A quantified statement, a domain and its provenance |
| Wanted conclusion | The specific missing inference and what it would unlock |
| Translation | Objects, operations and assumptions carried across fields, including information lost |
| Imported theorem | Exact version, source or proof, side conditions and exceptional cases |
| Return to the original problem | What follows back in the original domain, with every open premise named |
| Test | A counterexample to a weaker substitute or a concrete bound that would kill this route |

## Exploration rules

1. Start one search from established facts and another from the desired conclusion. Ask what a missing result would have to **do**, such as turning a local identity into an orbit of large size. Index theorems by hypotheses and effects as well as subject. Follow references when they discharge a specific obligation.
2. Give a fresh explorer a stripped mathematical statement. Let a separate explorer work with the full geometry. Preserve both versions so that a failed abstraction can identify information the next search must retain.
3. Make the explorer propose a translation in both directions. A theorem in a larger class can be used if all its assumptions hold. An example in the larger class refutes a proposed general argument but may have no original realization.
4. Ask an adversary for the cheapest object satisfying the available facts but violating the proposed input. Test examples with the exact quantifiers, signs, normalization, and uniformity in the problem. Keep failed applications searchable under the missing assumption.
5. Let an independent verifier reconstruct the implication before adding it to the trusted graph. Collapse proven equivalences for scheduling. Cyclic implications can be useful for translation, but never supply their own starting premise. Withhold the candidate input and check whether its alleged derivation uses the target.
6. Preserve some search time for intermediate theorems that do not yet reduce the proof obligations. Limit a first excursion to three changes of subject before review. Continue it if it supplies a checkable step or a concrete reason the next theorem could discharge the gap. The cap is a pilot choice.
7. Keep separate records of a useful reusable theorem, a closed proof obligation on a route, and progress on the original conjecture. Score the last category only for a verified change to what can be concluded about the original objects. A new equivalence or an improved estimate compatible with the same counterexamples does not qualify on that basis alone.

The coordinator keeps the graph and selects open questions. Research agents start with compact assignments. Reviewers see the claim and its evidence without the author's verdict. The shortest useful checkpoint identifies what was proved, which tempting step failed and what new input would warrant resuming.

## An example going from knot theory to coding theory and back

**Known input.** Assume [Note 2, Theorem 1](../../Detection_7/jones-moment-02/shadows.tex#L57) as stated. On any labelled shadow of $n\ge 2^{2500}$ crossings, use independent fair binary choices for the resolutions. The probability that the result has a prescribed ordinary Jones polynomial and minimum crossing number at least $n-n^{1/3}$ is at most

$$
p_n=\exp\big(-(\log n)^{3/2}/2000\big).
$$

A single assignment has mass $2^{-n}$. This upper bound allows isolated exceptions.

**Search by effect.** What algebraic data would force one successful point of the Boolean cube to be accompanied by many others? A useful answer comes from the [minimum distance of Reed–Muller codes](https://www.cs.cornell.edu/courses/cs6815/2018fa/Lec_8.pdf#page=3). Here is the entire argument needed over any field. A nonzero multilinear polynomial of degree $d$ on the binary cube has at least $2^{n-d}$ nonzero values. Choose a degree-$d$ monomial with nonzero coefficient. For every fixing of the other variables that coefficient survives. The resulting multilinear polynomial has a nonzero value on the smaller cube, by uniqueness of multilinear interpolation.

**Return to diagrams.** Fix an assignment $a$ giving the knot $K$. Suppose one can exhibit a multilinear polynomial $f$ over a field with $f(a)\ne0$ and prove that every assignment where $f$ is nonzero gives a knot isotopic to $K$. Then

$$
\deg f < \frac{(\log n)^{3/2}}{2000\log 2}
\quad\Longrightarrow\quad
c(K)<n-n^{1/3}.
$$

Indeed, if $c(K)\ge n-n^{1/3}$, all these assignments are in the event with prescribed polynomial $V_K$. Their probability is at least $2^{-\deg f}>p_n$, a contradiction. For a first nontrivial Jones unit at crossing number $n$ one can weaken the support condition to requiring all selected knots to be **nontrivial units**, since every such knot then has crossing number at least $n$.

**Test a tempting shortcut.** Equations of low degree need not give such a support certificate. Over the rationals $\sum_i x_i=0$ singles out the all-zero binary vector despite having degree one. Over $\mathbb F_q$ the common solutions of $g_i=0$ do have an indicator $\prod_i(1-g_i^{q-1})$ of degree at most $(q-1)\sum_i\deg g_i$, after reducing $x_j^2=x_j$. The total cost matters, as does proving the geometric assertion about the selected assignments.

**Verdict.** This is a sufficient certificate for one diagram, conditional on the stated shadow bound and the exhibited polynomial. It is unknown how to produce such a polynomial for a putative minimal unit. Using the indicator of an isolated assignment costs degree $n$. Merely knowing that the selected assignments have the same Jones polynomial omits the crossing-number condition. A crawler should store the support bound and the missing input separately. This example gives no advance on detection.

## How to test the architecture

The first [blind replay](replay.md) was a tie. It compared prompts on one self-contained problem. A stronger experiment would hold out several previously proved transfers, include false versions obtained by deleting one hypothesis, and add at least one unresolved question. Compare a direct solver, the existing coordinator and a crawler with the same aggregate time, model and tool budget. Hide the source and downstream proofs from agents on replay tasks. Randomize labels for the reviewers. Score an applicable proof, a correct rejection, a missed hypothesis and a false acceptance separately. Report discovery on open problems independently of success on known ones.

The crucial comparison is whether a crawler supplies a verified missing inference that the other approaches missed. More retrieved articles, new vocabulary or a larger theorem graph alone would not justify adding another permanent role.
