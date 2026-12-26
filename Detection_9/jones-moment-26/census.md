# Which minimum diagrams test the crossing assertion?

The starting question is the last section of the [Note 26 calculation](README.md). For a nontrivial prime of determinant one and curvature zero, must **every minimum diagram** have a crossing whose exterior coefficients have a common nonzero root over a finite field? A weaker version asks for **some minimum diagram** of each such prime. Either would suffice for Jones detection. A knot with Jones polynomial one has no successful cut in any diagram, by the linear gluing formula. Multiplicativity makes the Jones polynomial of each prime factor a Laurent unit, hence one by the usual value and first derivative at one.

The computation found no counterexample to either version. It verifies the weaker assertion through 18 crossings, conditional on the published tables and tabulated Jones polynomials. **The computation does not establish the every-diagram assertion at 17 or 18 crossings.** It checks one diagram per listed prime. A single diagram with all cuts failing would disprove the every-diagram version, and would leave open whether some other minimum diagram works. The results are unchanged under reflection or orientation reversal.

## Screen and cut counts

The [KnotInfo PD file](https://knotinfo.org/homelinks/database_download.php) covers crossing numbers 3–16. I used the nonalternating tables from [Knots at Dartmouth](https://knots.dartmouth.edu/jones_polynomial/) for the larger sizes. The [Regina census](https://regina-normal.github.io/data.html) and [Burton's enumeration](https://doi.org/10.4230/LIPIcs.SoCG.2020.25) supply the classification and minimum-diagram information. There are no nonalternating torus rows at these three larger sizes. A nontrivial alternating knot cannot have determinant one. In a reduced alternating projection the spanning trees in its checkerboard graph count the determinant, and a connected loopless bridgeless graph with at least one edge has at least two trees.

| Source | Diagrams | Determinant one | Also zero curvature |
| --- | ---: | ---: | ---: |
| KnotInfo 3–16 | 1,701,935 | 4,069 | 0 |
| 17 nonalternating hyperbolic | 6,283,385 | 14,346 | 2 |
| 17 satellite | 29 | 2 | 0 |
| 18 nonalternating hyperbolic | 39,866,095 | 66,742 | 9 |
| 18 satellite | 86 | 3 | 0 |
| 19 nonalternating hyperbolic, initial segment only | 7,386,154 | 76,183 | 41 |
| 19 satellite | 245 | 5 | 0 |

The 19-crossing hyperbolic segment is an initial segment in table order. It is neither complete nor random. The [52 records](census.tsv) contain the one-based row within the corresponding hyperbolic file, DT code, cyclic-order bit mask and Jones entry. In the DT conversion index the two visits by $2j$ and $2(k-1)+1$ for zero-based position $j$ and one-based letter $k$. Exchange the visits for an uppercase letter. The first visit is treated as the underpass, up to a global mirror. At each crossing the bit chooses the cyclic order of the overpass ends. The mask can be found by trying masks until the face count is $n+2$. The [checker](census.py) verifies that the diagram has one component and is spherical, then recomputes the Jones polynomial separately by filling every crossing exterior. It matches up to inversion and a signed monomial.

| Crossings | Successful cuts per diagram | Total successful cuts |
| --- | --- | ---: |
| 17 | 14 once, 17 once | 31 / 34 |
| 18 | 16 twice, 17 three times, 18 four times | 155 / 162 |
| 19 sample | 13 once, 15 twice, 16 four times, 17 ten times, 18 seven times, 19 seventeen times | 726 / 779 |

In particular the second 17-crossing diagram, DT code `fLeJpaHOkDnQBiGcM`, fails at positions 7, 8 and 15. It refutes the stronger condition that **every crossing** works even with the curvature hypothesis. The first 17-crossing diagram works everywhere.

Dropping curvature from the every-minimum-diagram question also fails. Exactly 12 of the 4,069 listed determinant-one diagrams through 16 crossings have absolute resultant one at **every** crossing. The other 4,057 each have a certified successful cut. Curvatures of the 12 are as follows.

| Diagram | Curvature | Diagram | Curvature |
| --- | ---: | --- | ---: |
| K10n1 | 48 | K15n8888 | 5,544 |
| K13n743 | 14,376 | K15n53046 | 28,680 |
| K13n955 | 14,376 | K15n76430 | 6,408 |
| K13n1153 | 936 | K15n146044 | 6,120 |
| K14n13683 | 3,768 | K16n97259 | 174,504 |
| K14n22073 | 144 | K16n579950 | 840 |

## The exact checks

Write $f(t)=\sum c_jt^j$ and $d_k=\sum (-1)^j j^k c_j$. The determinant is $|d_0|$. When this equals one, the curvature is $d_1^2-d_0d_2$ by differentiating the log modulus at $t=-1$. These tests are invariant under signed monomials and inversion. The Dartmouth variable has $x^2=t$. For the PD file the [C++ screen](census.cpp) adapts [Note 15's smoothing sum](../jones-moment-15/energy.cpp) and divides out one loop. For $n\le16$ the smoothing sum has absolute coefficient mass at most $2^{2n+1}$, since at most $n+1$ loops form. The same bound works for partial states, whose closed loops persist in a completion. The reduced sum uses one fewer loop. The C++ code bounds $d_1$ before squaring. The Python cut computation packs coefficients in signed digits of base $2^{2n+6}$, checks that shifts for loop factors are exact, and cross-checks two cuts by direct state enumeration.

At a cut remove a separate monomial from each entry and write the remaining polynomials $a,b$ in $t$. Compute the absolute Sylvester resultant $R$. If $R=1$, the determinant of that integer matrix stays invertible in every characteristic. If some prime divisor of $R$ divides neither the gcd of the two leading coefficients nor the gcd of their constant coefficients, the two homogenized polynomials have a common projective zero over the algebraic closure in that characteristic. Neither zero nor infinity is common, so a nonzero common affine root exists over a finite extension. Repeated gcd with the product of the two endpoint gcds tests this criterion without factoring. The test can be inconclusive for other inputs. All claimed successes and failures here were decided by these criteria.

An additional check looked for a common factor over $\mathbb Q$ at **any** crossing in the entire PD file, without requiring determinant one of the knot. Among 26,840,654 cuts, exactly 20,682,230 have $\gcd(a(-1),b(-1))=1$. **Every one of those primitive pairs is coprime over $\mathbb Q[t]$.** The C++ program checks primality of $1,000,000,007$, nonzero entries, preservation of both degrees and constant terms under reduction, and gcd degree zero modulo that prime. This rules out a positive-degree common factor by the resultant criterion. The modular pseudo-division uses products of residues of absolute value less than $10^9+7$, so signed 64-bit arithmetic suffices. This conclusion is compatible with many successful finite-field cuts in other characteristics. It only concerns the specified crossing exteriors.

## Replay

Run from the prototype root with Python 3.10 or later and assertions enabled. The first command checks all 52 retained diagrams and all 975 cuts, without downloading any table.

```bash
python3 -I jones-moment-26/census.py
```

For the full filters, use the [PD archive](https://raw.githubusercontent.com/knotinfo-org/assets/main/PD_3-16.txt.zip) as `$PD_ZIP` and the Dartmouth files in `$D` under their published names. For the 19-crossing hyperbolic sample, use only bytes 0 through 150994943 inclusive, saved as `19n_prefix.tar.xz`. The prefix intentionally ends inside the compressed stream. The replay below ignores the expected end-of-archive diagnostic for that prefix only, checks the row count in the log and compares all selected entries.

```bash
set -eo pipefail
work=$(mktemp -d)
g++ -O3 -std=c++17 -fopenmp jones-moment-26/census.cpp -o "$work/screen"
unzip -p "$PD_ZIP" PD_3-16.txt | OMP_NUM_THREADS=8 "$work/screen" cuts > "$work/det1"
python3 -I jones-moment-26/census.py "$work/det1"
for n in 17 18 19; do
    tar xOf "$D/${n}n_satellite_jones.tar.xz" | "$work/screen" jones
done
for n in 17 18; do
    tar xOf "$D/${n}n_hyp_jones.tar.xz" | "$work/screen" jones
done > "$work/hits"
(tar xOf "$D/19n_prefix.tar.xz" 2>/dev/null || true) |
    (head -n 7386154; cat >/dev/null) | "$work/screen" jones >> "$work/hits"
awk '{print $1, $2 "," $4}' jones-moment-26/census.tsv | cmp - "$work/hits"
```

Input SHA-256 digests follow. Omitting the argument `cuts` skips the optional all-diagram modular gcd check.

```text
984fea5f1276b4c51e39bc4e70e7d1638a8666503b0e57b5afc26e6f9840e8fb  PD_3-16.txt.zip
3487f8baac5de15dcc3d3c457fc7024c39344593c9335ee915d2fa6dc62aa0a1  17n_hyp_jones.tar.xz
570a45394f83208dea31eef558d7d33ed227deda9a9883726d7c3a223bd27905  17n_satellite_jones.tar.xz
75289f0d6e3becaac3347e1b017d0ce362a2663c2c4617199c4f7d1149828307  18n_hyp_jones.tar.xz
a256b133b47bb8d615d294d8fdd9d16465e83e4501b298dd2ea85dd012336a52  18n_satellite_jones.tar.xz
0127115171bb76a44cdef6ee86b52ece88a8f0258f63fc8d1f6daee1adaa0c7e  19n_prefix.tar.xz
f92d030301ea8dcdd300cfb221d788aa35a6327d7233fca618d8598bcb4dd34f  19n_satellite_jones.tar.xz
```
