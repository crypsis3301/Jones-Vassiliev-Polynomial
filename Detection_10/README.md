# Jones detection X · What a bridge sphere can reveal

[Two-page guide](guide.pdf) · [Guide source](guide.tex) · [Bridge theorem](exploration/v4/README.md) · [Construction](exploration/v4/TRANSFER.md) · [Earlier collection](../Detection_9/README.md)

**If a classical knot has Jones polynomial one, the two bracket vectors on opposite sides of every bridge sphere with at least two bridges are linearly independent at every nonzero complex specialization.** The statement uses the full space of planar matchings, including at parameters where the usual pairing becomes singular. [The proof](exploration/v4/README.md#a-restriction-from-exact-unity) applies at every bridge number.

**Jones unknot detection remains open.** The papers use the normalization $V_U=1$ for the unknot. A *Jones unit* is a knot satisfying the Laurent polynomial identity $V_K=1$.

## Two knots with the same scalar answers

Work modulo 11. The values 2 and 6 are inverses. Both knots below have determinant one, and both satisfy $V(2)=V(6)=1$ modulo 11. Cut each into two trivial three-string tangles and take the first side to be the standard closing matching $u$. Keeping the [five coordinates](exploration/v4/plat/README.md#coordinates-and-equations) of the other side gives more information.

| Half twists in the example | Column at 2 | Column at 6 | Span of the full Jones polynomial |
| ---: | --- | --- | ---: |
| 136 | $-u$ | $[7,6,9,9,9]$ | 34 |
| 148 | $-u$ | $-u$ | 68 |

The **second row alone rules out Jones unity**, even without computing the span. For three bridges put $D=t+2+t^{-1}$. If $V=1$, the product of the ideal of the coordinates away from $u$ and its image under inversion must contain $1+D$. The two proportional reductions would make every element of that product vanish to order at least two at $2$. But $1+D$ has a simple zero there. [Braid words and computation](exploration/v4/README.md#genuine-braids-at-the-exceptional-prime) · [Independent matching calculation](exploration/v4/lift.py)

### Beyond each fixed finite-type order

[The transfer theorem](exploration/v4/TRANSFER.md) starts with **any knot** and any prescribed order. It preserves the signed value at $-1$ and all finite-type invariants through that order while forcing the obstruction at both reciprocal points. Starting with the unknot gives infinitely many prime three-bridge knots of determinant one for each fixed order. The construction changes the knot. It gives no reason why the original knot must have such a pair of reductions.

### A possible counterexample and the missing braid

The [proposed integral column](exploration/v4/plat/README.md) has the same residues as the first row. It satisfies the exact unit closure and norm equations and extends to an integral isometry. Its reduction at 2 would exclude the unknot by [uniqueness of unknot bridge positions](exploration/v4/README.md#the-ideal-of-a-pair-of-tangles). **One braid realizing the entire column up to a scalar would disprove detection.** The 136-letter example matches the residues only.

The [finite search](exploration/v4/plat/README.md#an-unconditional-length-bound-for-this-vector) rules out words of length at most 21 in the six cyclic half twists and their inverses. The [symmetry theorem](exploration/v4/SYMMETRY.md) shows that a realizing tangle could not share the threefold symmetry of its bracket. Neither argument settles unrestricted realization.

## Five papers and their supporting notes

| Round | Manuscript | Main result |
| --- | --- | --- |
| [27](jones-moment-27/) | [Paper IX](jones-moment-27/simultaneous-tests.pdf) · [TeX](jones-moment-27/simultaneous-tests.tex) | Exponentially many primes pass growing lists of tests despite Jones spans approaching the crossing bound. |
| [29](jones-moment-29/) | [Paper X](jones-moment-29/modular-growth.pdf) · [TeX](jones-moment-29/modular-growth.tex) | Among knots congruent to one modulo 6, imposing 36 preserves the exponential growth rate. Imposing 30 leaves an exponentially small fraction. |
| [30](jones-moment-30/) | [Paper XI](jones-moment-30/third-color.pdf) · [TeX](jones-moment-30/third-color.tex) | The Mahler measure of the third color can exceed every prescribed fixed power of the ordinary coefficient norm. This refutes the general estimate proposed in [Note 15C](../Detection_9/jones-moment-15/products15.pdf). |
| [31](jones-moment-31/) | [Paper XII](jones-moment-31/two-bands.pdf) · [TeX](jones-moment-31/two-bands.tex) | An exact formula on a one-holed torus identifies mixed terms. Third-color detection is equivalent to excluding ordinary units among untwisted Whitehead doubles of nontrivial companions. |
| [35](jones-moment-35/) | [One moving color](jones-moment-35/moving-colors.pdf) · [TeX](jones-moment-35/moving-colors.tex) | Agreement at infinitely many primitive roots of orders $N$ in dimension $\lfloor\sqrt N\rfloor$ forces agreement of the entire reduced colored Jones sequence. |

### What is missing for a positive proof?

The [third-color route](jones-moment-34/README.md) needs two general statements. First, ordinary unity must imply $J_3=1$. Then [Note 15B, Theorem 5](../Detection_9/jones-moment-15/satellite15.tex#L486) would give unity in every color. Second, the full sequence must detect the unknot. The moving-color paper supplies a way to establish equality of sequences if its sampling hypothesis can be proved.

The intervening notes record tests of those steps and a separate approach by diagram simplification.

- [28](jones-moment-28/README.md) gives crossing constraints and [formal plat solutions](jones-moment-28/exact.md) that fail braid realization.
- [32](jones-moment-32/README.md) studies the smoothing of an unknotting crossing and proves a [fifth-root identity](jones-moment-32/lift.md).
- [33](jones-moment-33/obstruction.md) shows why arbitrarily deep congruences modulo powers of 30, even with finite-type agreement, do not force the proposed lift.
- [34](jones-moment-34/four.md) records the writhe-five exclusion on four strands, with attribution, and a separate [conditional surgery argument](jones-moment-34/core.md).
- [36](jones-strategy-36/README.md) tests six-point tangle symmetry and Khovanov cancellations. [37](jones-minimality-37/README.md) proves a shortening criterion at a four-point cut under two auxiliary unit hypotheses.

## Exploration records and reproduction

The [exploration index](exploration/README.md) links the [initial proof search](exploration/jones/PROOFS.md), [simultaneous finite tests](exploration/v2/PROOF.md), [exact Taylor interpolation at a prescribed Alexander module](exploration/v3/INTERPOLATION.md) and the [bridge results](exploration/v4/README.md). The [planner](math_explorer/) records dependencies. Its replay verifies the stated logical relations and finite calculations. Mathematical arguments in the drafts received internal checks of varying scope and have not been externally peer reviewed as a collection.

Run from this directory in a full checkout with Bash, Python 3.10 or newer, a C++17 compiler and GNU coreutils.

~~~sh
set -eo pipefail
sha256sum --check --quiet SHA256SUMS
python3 -B -m unittest discover -s tests -q
python3 -B -m math_explorer.check
python3 -B -m math_explorer verify exploration/v4/round-05
python3 -IB exploration/v4/local.py
python3 -IB exploration/v4/lift.py
python3 -IB exploration/v4/plat/check.py
python3 -IB exploration/v4/plat/height.py
work=$(mktemp -d)
g++ -std=c++17 -O3 exploration/v4/plat/search.cpp -o "$work/search"
"$work/search"
~~~

Each round has its own checks. The optional external diagram scan in [28](jones-moment-28/README.md#reproduction-and-scope) uses the [Note 26 data instructions](../Detection_9/jones-moment-26/census.md). Compile each standalone TeX manuscript in its own directory with repeated passes of pdflatex. Earlier paths are adjusted to the repository. Historical review identifiers refer to the snapshots reviewed at the time. The collection manifest covers this edition.
