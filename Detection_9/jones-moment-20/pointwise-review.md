# Independent review of the pointwise and mean bounds

I compared the TeX revision `a995ace1` with `73cf14e7` and the target in `target.md`. I found no gap in the added counting argument. I checked how the revised estimates use the earlier piece, presentation, multiplicity and growth bounds. This review takes the underlying topological results as inputs.

## Finite comparison

Fix the test list, rational argument, prime and markers as in the multiplicity proposition. Take the crossing cost \(C\) to be a positive integer. For \(L=\lceil e^{a(1+M)}\rceil\ge4\), the bound on \(D_4\) gives \(J\le L\). Substituting \(\lceil e^{L^2}\rceil\) into the presentation bound gives
\[
 \log(1+\#E_M)\le\log 2+\exp(O(L^2))
 \le\log 2+\exp(\exp(bM))
\]
for some absolute \(b\) and all large \(M\). This counts exceptional types regardless of their crossing numbers.

With \(R\ge1\) and \(z=(2hR^C)^{-1}\), the weighted multiplicity sum through \(L\) costs at most \(Q_{N,L}(R)\) because \((1-1/(2h))^h\ge1/2\). For \(l=4,L\), the weight dominates \(z^lD_l\). Outside \(E_M\) this gives at least \(Mz^4\) whenever \(z^{-1}\le2M^{1/4}\) and \(M\) is large, since \(L^2-L\log(1/z)\ge L^2/2\).

## Both estimates

Choose \(c>0\) with \(ac,bc<1\). For \(Z=\min(\log s,\log_2 N)\), \(M=\lfloor cZ\rfloor\) and \(R=1\), we have \(CL\le C(1+e^a s^{ac})\le s\) eventually. Also \(\log(1+\#E_M)\le\log 2+\exp((\log N)^{bc})=N^{o(1)}\). Exponential growth of \(P_N\) makes the exceptional fraction negligible uniformly in \(s\). For \(h\le M^{1/4}\) the remaining fraction is at most \(16h^4/M\). For larger \(h\) this exceeds one, so the trivial bound suffices. This proves uniformity in \(h\) and allows every diverging integer shift, including nonmonotone ones.

For the mean use \(M=\lfloor c\log_2 X\rfloor\). The same estimate with \(X\) makes the exceptional fraction exponentially small in \(\sqrt X\) for \(N\ge\sqrt X\). The upper growth bound in Paper I, Section 2, gives \(\log P_N\le\beta N\) when \(P_N>0\). Disjoint witness intervals end by \(X\log R/(\log R-\beta)\). Their total length times \(\log R\) is at most the total increase of \(\log P\) up to that endpoint. The resulting failure bound is uniform in \(R>e^\beta\). Taking \(R=M^{\eta/C}\) with \(0<\eta<1/4-\delta\) gives an exceptional proportion \(O(1/\log M)\) and a regular contribution \(O(M^{4(\delta+\eta)-1})\) for \(h_X=\lfloor(\log_2 X)^\delta\rfloor\). Thus the mean is \(O(1/\log_3 X)\). Fixed \(h\) follows by inclusion, and fixing one suitable prime for each \(S\) gives the stated dependence for Jones units.

## Scope

For every fixed \(S\) and \(\varepsilon>0\), choose one sufficiently large \(s\) first and then take \(\log_2(N-s)\ge\log s\) with \(N\) sufficiently large. The uniform shift estimate gives \(U_{N-s}\le\varepsilon P_N\). Whenever \(U_N\ge2\varepsilon P_N\), subtraction gives \(U_N-U_{N-s}\ge U_N/2\). The last \(s\) crossing levels remain uncontrolled. Pointwise decay for any specified fixed shift, including zero, finiteness of prime Jones units and full detection remain open.
