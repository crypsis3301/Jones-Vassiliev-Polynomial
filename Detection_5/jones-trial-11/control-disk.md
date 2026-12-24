# A scalar disk obstruction for arbitrary cuts

The [25-crossing example](control.md) refutes `hit_coverage`. Here is a **different** example for the other route in [the planner](planner.md). It refutes `coverage` with flypes omitted. The version allowing flypes and the Jones detection conjecture remain open from this test.

Use the same normalization as in [control.md](control.md). For **any** two distinct open edges of a unit drawing, define $R_{ab}$ by summing only the bracket states in which their marks lie on one state circle, retaining the usual Jones normalization. No common face is needed for this state sum.

Suppose a proper disk has scalar bracket on its actual endpoint pairing $H$. Every interior traversal arc with at least one crossing visit joins two boundary points on distinct edges, since at least one crossing lies outside the disk. For those edges $R_{ab}=1$. Indeed fix an exterior smoothing. Whether the two marks on the boundary are connected after gluing depends only on the interior smoothing's pairing and the exterior smoothing. The interior loops have already contributed their factors to each matching coefficient. The restriction to one circle is therefore a linear functional on the interior bracket at fixed exterior smoothing. On $H$ it keeps every term since the two endpoints are paired. Summing over exterior smoothings yields the full value one.

Consequently, enumerate unordered pairs with $R_{ab}=1$ and give each a binary vector recording parity of each crossing label along the interval between its marks. Taking the complementary interval gives the same vector. A proper scalar disk would give a **nonempty subset with zero vector sum**. Its nonempty interior arcs have disjoint visit sets, with each crossing either wholly present or wholly absent. No unordered edge pair can occur twice, since two disjoint nonempty intervals for the same pair would together exhaust all visits. Empty arcs can be ignored. This argument allows arbitrarily many cuts of one edge.

## The 32-crossing drawing

Run the [short replay](control_disk_check.py) from the Detection_5 directory.

```sh
python3 -IB jones-trial-11/control_disk_check.py
```

It starts by certifying the 25-crossing unknot, then reads [the data](control_candidate32.txt), a triple of signed visits, crossing signs and a move log from that unknot. List entries in the log are type III triangles and tuple entries are bridge replacements as in [the original replay](control.md). The new diagram has no immediate I, II or III move.

The function [all_pairs](control_disk.py) evaluates $\delta R$ at the same finite-field point as the 25-crossing control. Partial smoothings are grouped by their surviving endpoint matching. The two marked paths are tracked by a representative endpoint, with a distinct negative representative assigned to each newly closed circle. If the representatives coincide, all continuations contribute, computed by a backwards sum. If one closes separately, the term is lost. The unrestricted value is checked against $\delta$.

Of all $\binom{64}2=2016$ pairs only $(31,55)$ survives modulo the prime. Numbers indicate edges following zero-based visits. Its parity mask is $1676206324$ with bit $i-1$ for label $i$. In particular it is nonzero. Hence no nonempty subset of actual hits has zero vector sum and there is **no proper scalar disk**, independently of the cost or adjacent-pair restriction.

This controls only the original drawing and its planar isotopies. Exploratory flype tests in the same file do not enter the certificate. In particular a candidate flype of 10 across the block of labels 13, 12, 9 may expose a bigon involving 10 and 19. The test makes no exclusion of reductions after flypes.
