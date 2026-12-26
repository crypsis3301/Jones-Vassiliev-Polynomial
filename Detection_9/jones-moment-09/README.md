# Testing a tangle with one knot

[Research draft](closures.pdf) · [TeX](closures.tex) · [Verification log](verification.txt) · [Restart record](STATE.json)

This is a local research round against Jones–Vassiliev revision [9886e08](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/tree/9886e08473f894aaa4a4941c458e15037a510631). A unit is a knot with normalized Jones polynomial one. The existence of a nontrivial unit, finiteness of prime units and the unrestricted prime count remain open.

## What changed

**A single ordinary Jones polynomial recovers a whole annular bracket.** For all knot patterns admitting diagrams of at most $D$ crossings in the annulus, one known companion suffices. Its least possible crossing number is $\max(3,D+1)$. The companion can be prime. Theorem 8 in Sections 18–23 gives examples at every optimal crossing number and a coefficient recovery algorithm. The bound is necessary because the core and a copy of the companion placed inside a ball give the same satellite on that companion. The theorem recovers polynomial data for all companions and twists. It does not classify patterns up to isotopy.

**One unit on a sufficiently large companion.** In Theorem 9, let $C$ have an adequate diagram with $c>0$ crossings and $s$ circles summed over the two extreme states. If $3D<4c+2s-2$ and $V_{P(C)}=1$, the normalized annular bracket of $P$ equals the contractible circle. In particular $V_{P(H)}=1$ for every companion $H$ and $P$ has winding zero. For a reduced alternating diagram the hypothesis is just $D\le 2c$. All diagrams use the preferred longitude.

**The consequence for counting.** By Corollary 10, positive geometric wrapping $r$ in this situation forces exponential growth of prime units, even with common bounds on genus, bridge and unknotting number and one Alexander polynomial. The lower exponential rate per crossing is $(\log 2)/r^2$. Here the input to the earlier [Trial 16 count](../../Detection_6/jones-trial-16/satellite.md) comes from a single equality. No second twist is assumed. In particular if there are only finitely many prime units, every positive-wrapping presentation of any unit on a nontrivial alternating companion of crossing number $c$ needs at least $2c+1$ pattern crossings. A general knot need not admit a positive-wrapping presentation on such a companion.

## What a fixed construction from cuts would require

- Sections 1–7 give one closure detecting a prescribed cap system up to isotopy. For a Jones unit closure, either there are only the specified caps with local units, or infinitely many prime units have one common total reduced Khovanov rank over the field of two elements. The rank divides that of the tested unit. The simultaneous version covers repeated and correlated cuts of arbitrary width. It uses Theorem 9 of [Note 07](../../Detection_8/jones-moment-07/detours.tex).
- Sections 8–11 and 28 show why a fixed exterior accepting every marked cut is so restrictive. If some substitution has wrapping greater than one, the explicitly constructed cuts of the unknot already reveal that wrapping. If the same known test has core bracket, the ordinary closure and its first full twist include a nontrivial unit. Proposition 11 checks the core condition with one ordinary polynomial on any alternating companion of more than $D$ crossings. The argument does not apply to a rule relying on extra information about a selected cut.
- Sections 12–17 rule out every cyclic stack of the specified five-strand blocks, with arbitrary nonzero internal powers and arbitrary three-braid gaps. Every knot in this construction wraps three times, has degree one in the annular variable and fails the unit test on every companion.

## Reproduction

Keep the sibling directories together. From `jones-moment-09` run the following with TeX Live and Python 3. No external Python packages are required.

```sh
pdflatex -halt-on-error -interaction=nonstopmode closures.tex
pdflatex -halt-on-error -interaction=nonstopmode closures.tex
python3 -B algebra_test.py
python3 -B cone.py
python3 -B decode.py
```

The first script uses the exact planar pairing code in [Note 08](../jones-moment-08/fresh.py). The second checks interval endpoints with rational arithmetic. The third tests the recovery algorithm on finite data. Its synthetic degree tests for even companions verify the division logic. For a real even companion, supply its unreduced zero-framed colors to `decode`. The odd companion colors are provided by `odd_color`. Choosing the next odd crossing number always suffices for this implementation.

The proofs are in the paper. Tests provide checks on finite calculations and examples. The review files report model checks, without formal certification or independent human peer review. Working notes cited in these reviews are included for provenance. The paper supersedes intermediate formulations. Older drafts are dependencies and remain subject to their own stated hypotheses.
