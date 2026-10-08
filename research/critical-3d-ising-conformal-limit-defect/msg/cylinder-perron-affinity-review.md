# Free cylinder Perron affinity review

Research date: 2026-10-08. Independent full read of [free-cylinder-spin-bound.md](free-cylinder-spin-bound.md), equations (1)–(15), and [cylinder-perron-affinity.md](cylinder-perron-affinity.md), equations (1)–(18): **pass**. The stated polynomial bound concerns the actual full physical slice law of each compatible finite free cylinder. It does not identify that law with a growing restriction of the infinite-width state.

The existing signed energy comparison, bulk infrared estimate, and compatible line-shift transfer construction are treated as established inputs. The new separator proof, moment summation, endpoint response, overlap identity, and scalar susceptibility interface were independently reconstructed. No earlier script or verification was rerun.

## Separator and free-boundary passage

The self-contained vertex Simon proof is valid. Under the two positive currents with sources \(\{x,y\},\varnothing\), the first current's component containing \(x\) also contains \(y\), by source parity. Any path inside that component meets the prescribed vertex separator. Switching the two current colors along an \(x\)-to-\(z\) path gives

\[
G(x,z)G(z,y)
=G(x,y)\,
\mathbb P^{\{x,y\},\varnothing}(x\leftrightarrow z).
\]

For the switched source pair \(\{x,z\},\{z,y\}\), the required connectivity is automatic. Summing over the separator proves the inequality with both two-point functions on the full comparison graph. The cases \(z=x\) or \(z=y\) are harmless. This proof is independent of planarity. The author's bibliographic attribution is not needed for this reconstruction.

Every finite free subgraph of \(W\times\mathbb Z\) is ferromagnetically dominated by the corresponding larger positive cylinder, and then by the full homogeneous critical lattice. The limit is longitudinally stationary. Thus each separator factor over a distance \(L\) is at most \(K/L\), while the second is at most \(g_W(n-L)\).

With \(A=|W|\), \(L=\lceil2KA\rceil\), the separator has exactly \(A\) vertices and gives the contraction coefficient \(KA/L\le1/2\). Iterating only \(\lfloor n/L\rfloor-1\) times leaves a distance in \([L,2L)\). Applying the infrared bound to that residual distance retains the factor \(K/L\). This proves the displayed exponential tail, including the case \(n=L\). Connectedness or bounded diameter of \(W\) is not required.

The graph comparisons use free transverse boundary. They do not support a periodic or wired transverse extension. The stated finite-free-volume interface preserves this restriction correctly.

## Weighted square sum

For \(1\le n<L\), the weighted bound is \(n g_W(n)^2\le K^2/n\). In the \(q\)-th tail block \(qL\le n<(q+1)L\), the retained prefactor and the geometric decay give

\[
\sum_{n=qL}^{(q+1)L-1}(n+1)g_W(n)^2
\le K^2(q+1)4^{-(q-1)}.
\]

The elementary sum is exactly
\[
\sum_{q\ge1}(q+1)4^{-(q-1)}
=\frac{2}{1-1/4}+\frac{1/4}{(1-1/4)^2}
=\frac{28}{9}.
\]

The same bound controls the tail weighted by \(n\). Adding the initial harmonic sum proves the constants in both notes. The additional \(\pi^2/6\) and the \(n=0\) contribution in the first note's second moment bound are also correct. Since \(L=O_K(A)\), the logarithmic area cost follows without a claim about an optimal cylinder correlation length.

## Endpoint response and overlap sum

The endpoint interaction is the actual four-corner logarithmic ratio for two distinct rung flips at separation \(k+1\). Each coupling increment has magnitude \(2\beta\). The two crossed propagator products are each bounded by \(g_W(k+1)^2\), so the coefficient is

\[
(2\beta)^2\cdot2=8\beta^2.
\]

The interpolation stays inside \(|\kappa_e|\le\beta_c\). It may be proved in finite free cylinders using their positive cylinder comparison, then passed to the finite-width infinite cylinder. This retains the useful tail which would be lost by replacing the comparison propagator with the bulk infrared bound too early.

The compatible line-shift involution supplies equal endpoint Perron eigenvalues. The positive probability moment representation of \(H_{N,W}\) therefore has support in \([0,1]\) and limit
\[
H_{\infty,W}=\langle\chi_0,\chi_1\rangle^2>0.
\]

Its successive ratios \(r_k\) increase to one. Thus
\[
-\log r_n=\sum_{k\ge n}\mathcal E_{k,W},
\qquad
-\log H_{\infty,W}
=\sum_{k\ge0}(k+1)\mathcal E_{k,W}.
\]

All sums are nonnegative, so their exchange is justified. Inserting the endpoint response and the weighted cylinder sum gives the exponent \(8\beta^2K^2\) for \(H_\infty\), and half that exponent, \(4\beta^2K^2\), for the bond-centered overlap. No positive infinite-width atom is inferred.

## Physical Perron normalization

The bridge from the bond-centered to the physical Perron convention has the correct operator order:

\[
\begin{aligned}
\langle\chi_0,\chi_1\rangle
&=\Lambda^{-1}
\langle\psi_0,D_0^{1/2}BD_1^{1/2}\psi_1\rangle\\
&=\Lambda^{-1}\langle\psi_0,T_0Q^{1/2}\psi_1\rangle
=\langle\psi_0,Q^{1/2}\psi_1\rangle.
\end{aligned}
\]

The last step uses the left Perron equation; it does not commute \(Q\) past \(T_0\).

From the involution, \(UQU=Q^{-1}\), and the positive weight \(\psi_0(s)\psi_0(Us)\) is invariant under \(s\mapsto Us\). Averaging \(Q^{1/2}\) with \(Q^{-1/2}\) inside the last inner product is therefore legitimate. The binary unit source gives their pointwise average as \(\cosh\beta\). Consequently
\[
\langle\chi_0,\chi_1\rangle
=\cosh\beta\,\langle\psi_0,\psi_1\rangle
\]
exactly. The physical slice affinity is the latter overlap because its two stationary probabilities are \(\psi_0^2,\psi_1^2\).

The bound \(L\le3KA\) and the compatible set cardinality \((2R+3)(2R+4)\) give the stated powers \(A^{-4\beta^2K^2}\) and \((1+R)^{-8\beta^2K^2}\), with width-independent prefactors.

## Scalar fidelity susceptibility

The imported physical-transfer derivative identity uses the scalar seam energy, with its \(\beta^2\) prefactor. Its spectral kernel expands as
\[
\left(\frac{1+\lambda}{1-\lambda}\right)^2
=1+4\sum_{n\ge1}n\lambda^n.
\]

At finite width the positive transfer spectrum lies below one after removal of the Perron component. The signed energy comparison gives \(0\le C_{t,W}(n)\le2g_W(n)^2\), and \(C_{t,W}(0)\le1\). Thus the coefficient \(8K^2\) in the final susceptibility bound follows exactly. The bound is uniform over the admissible scalar path and grows logarithmically with transverse area.

This does not concern the inadmissible pure-vector tangent, a width-independent second inverse-gap moment, or an unrestricted finite-shift inference from Fisher path length. The endpoint affinity was proved separately through the endpoint interaction sum.

## Review result

All new equations, constants, operator orders, degenerate separator cases, and limit scopes pass. The proof concerns full physical slice laws of the finite free cylinders. Their fixed-observable convergence does not turn the width-dependent bound into an estimate for growing restrictions of the infinite-width slice law. Relative entropy, positive infinite-width fidelity, and continuum displacement normalization remain outside the conclusion.

Only this review was written; no source, canonical file, navigation, or commit was changed.
