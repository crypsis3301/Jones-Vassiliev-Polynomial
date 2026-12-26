# Review of the fixed crossing diagram

I checked Theorem `adj` in Note 12 from “Two adjacent crossings” through “Checking the projection and the scope”, including the braid identities from §§12–13 and the cut criterion from §15. The claim holds for each positive knot determinant \(D\). The choices can be fixed before seeing any diagram of that determinant. I found no substantive correction.

## Uniformity in \(D\)

I derived the following slope check, now included in “Preparing the initial diagonals”. In the five-letter expansion of a middle letter of sign \(\epsilon\), write \(X,U,Y\) for the successive central potentials and \(R\) for the companion rail potential. The path weights are \(\epsilon,\epsilon\) and the weights to the rail are \(\epsilon,-\epsilon,\epsilon\). Eliminating \(U=X+Y-R\) has pivot \(\epsilon\), leaves the single edge of weight \(\epsilon\) between \(X,Y\) and sends zero net current to the rail. After all such eliminations the graph is a path with two pendant edges. Its grounded Laplacian is unimodular and its pole resistance is the exponent sum \(1\).

With pole potentials \(1,0\), the path potential at exponent \(t\) is \(1-t\) and the rail potential is \(1-c\) for the chosen attachment \(c=a\) or \(b\). For \(d=t-c\) the five gain magnitudes are
\[
 |d|,\quad |d+\epsilon|,\quad |2d+\epsilon|,\quad |d|,\quad |d+\epsilon|.
\]
At \((-5,5)\), choose \(c=-5\) for \(t\ge1\) and \(c=5\) otherwise. Thus \(|d|\ge5\) and each gain has magnitude at least four. Only the two pendant letters have zero gain.

Put \(M=197596,\ U_8=9211866,\ V=44883140241120,\ R_0=V+M\). At each leaf of the \(k_0\)-fold composition the image of \(D^{-1}\mathbb Z\) is a singleton or a progression with spacing at least \(16^{k_0}/D>2R_0\). There is at most one value in \([-R_0,R_0]\), including endpoints. Choose the eight-strand box with \(k=16\) if that value exists and has modulus at most \(U_8+M\), and \(k=8\) otherwise. The two tables imply every resulting diagonal has modulus greater than \(M\), since the squared gains are zero or one. Both choices work outside the interval. This also covers constant branches and coincident original poles.

## Local tests and boundaries

The mixed cofactor after deleting the two marked edges remains \(b\), as the only contribution linear in the symmetric off-diagonal perturbation is \(2bh\). Thus the third merger gives \(v+w-2b\). Realizing mergers by forced bands on the original black vertex disks also handles repeated black intervals, since a cycle kills the one-circle state. Smoothing the sole possible new crossing gives the two neighboring partitions and the two signs, yielding the stated seventeen tests.

Schur elimination gives the internal form \(sF+agg^t\). Its variable part and that of each child join have rank at most one. The integral affine tests therefore avoid both pairs of targets for \(|p|>M\), including constant tests, and all four terminal maps preserve that range. The only terminal pairs in the closed word are the two removed closure arcs. Hence the internal joins persist under further extensions.

On an old arc the two distinct terminals have common fixed point \(13/4\) for the normalized diagonal update. For \(x=9^h\) each raw entry has coefficients in \((4D)^{-1}\mathbb Z\). After clearing by \(16D^2\), the constant of a test has modulus zero or between \(36D^2\) and \(403D^2\). Subtracting \(\pm16D^2\) or \(\pm16D\) gives nonzero modulus at most \(419D^2<x\). Reduction modulo \(x\) excludes equality, even for arcs returning to a single original crossing. The cap and splice cut argument preserves prime reduced projections.

## Reproduction and scope

I reran `barrier12.py`, `uniform12.py`, `cb12roots.py` and `cb12bracket.py` with `python3 -IB`. I compared all 320 printed letters with the word in the scripts, reconstructed the open black sectors before gluing the closed ones for \(W\) and the five eight-strand words, and compared the path formulas with both four-strand tables. The open-sector check reused the exact inverse routine, which multiplies each proposed inverse back over the integers. I recovered 638 internal arcs of \(W\), 13,152 intercept tests, 131 initial and 150 stabilized forbidden integers, and \(34083\cdot4148=141376284\) crossings at \(D=1\).

These are checks of the fixed substitution theorem on arbitrary drawings. The substitutions can be undone and do not settle the minimum-diagram descent required by `target.md`.
