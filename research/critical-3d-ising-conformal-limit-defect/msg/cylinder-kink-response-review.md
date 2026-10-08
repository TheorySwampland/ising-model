# Independent review of the cylinder kink response

Research date: 2026-10-08. Reviewer: `graphical_estimate/cycle_review`, who did not author the canonical synthesis or either principal source proof.

**Result: PASS** for the actual current [canonical cylinder theorem](../work/cylinder-kink-response.md), equations (1)–(13), within its stated finite-free-width and common-positive-vertical-matrix scope.

The review read the canonical file in full and both complete sources, [local affinity](cylinder-local-affinity.md) and [signed gap and gluing](cylinder-signed-gap-gluing.md). It also checked the used Newman–Walsh interface in [critical-modulus.md](../work/critical-modulus.md#transfer-to-a-local-observable). The reviewer had independently audited the complete [free-cylinder spin bound](free-cylinder-spin-bound.md), including its positive-current separator proof and moment constants. No primary-literature re-audit or numerical experiment was needed for this synthesis review.

## Unequal-pressure local affinity

The two transfer conventions have the claimed common spectrum. For the positive common vertical matrix, each one-spin factor of \(B^{1/2}\) has positive entries, so both \(T_i\) and \(S_i\) are entrywise positive as well as positive definite. With

\[
X_i=B^{1/2}D_i^{1/2},
\]

they are \(X_i^{\mathsf T}X_i\) and \(X_iX_i^{\mathsf T}\), and the normalized vector correspondence is

\[
\chi_i=\Lambda_i^{-1/2}B^{1/2}D_i^{1/2}\psi_i.
\]

The physical changed-slice ratio has exactly the source identity

\[
H_N=\langle\chi_0,(S_1/\Lambda_0)^N\chi_0\rangle.
\]

After multiplication by \(e^{-Np}\), its spectral measure is a probability measure on \((0,1]\) with mass \(a_\chi^2\) at one. Thus the logarithmic second difference is nonnegative, its pressure term cancels, and the weighted telescoping sum is

\[
-2\log a_\chi
=\sum_{k\ge0}(k+1)\mathcal E_k.
\]

The two added endpoint slices are disjoint and are separated by \(k+1\). The signed energy comparison gives \(\mathcal E_k\le2b^2g_W(k+1)^2\), with the factor two coming from the two crossing products. This proves the canonical exponent \(b^2M_W\) without assuming equal Perron eigenvalues or a sign for the interpolating signed covariance.

The physical bridge also has the correct unequal-pressure factors. Applying the left \(T_0\) and right \(T_1\) Perron equations separately gives

\[
a_\chi=e^{-p/2}\langle\psi_0,e^{V/2}\psi_1\rangle
=e^{p/2}\langle\psi_0,e^{-V/2}\psi_1\rangle.
\]

Their sum gives canonical (5). Positive Perron coordinates and \(|V|\le b\) then give (4); for a single bond, \(\cosh(V/2)\) is the constant \(\cosh(\delta/2)\), so the one-bond bridge is exact. The physical slice affinity is that of \(\psi_i^2\), not \(\chi_i^2\).

## Full signed gap

For arbitrary longitudinally constant signed vertical couplings, the physical \(T\) remains a real symmetric matrix with strictly positive entries, but its non-Perron eigenvalues may be negative. The proof correctly detects those modes by even longitudinal separations.

For a unit eigenvector \(v\perp\psi\), the observable \(f=v/\psi\) is finite at fixed width, has mean zero and variance one, and its covariance at distance \(2n\) equals \((\lambda/\Lambda)^{2n}\). The Newman–Walsh comparison can retain the positive free cylinder as its reference: expand on the finite slice and bound every reference spin correlation by \(g_W(2n)\). Taking \(2n\)-th roots at fixed width removes the finite Walsh prefactor and yields \(|\lambda|/\Lambda\le2^{-1/L}\).

Real symmetry then gives the full operator-norm estimate and the arbitrary-observable covariance estimate (6)–(7). The dimensionless absolute gap satisfies \(1-\rho\ge(\log2)/(2L)\). This argument does not require positive definiteness of the signed-vertical transfer matrix.

The canonical file keeps the distinction correctly: this broader signed-vertical gap is not used to extend the affinity or sharp \(S_i\) product beyond their common positive \(B\).

## Actual sharp product and cone estimate

Products of the \(S_i\) have one complete transverse weight at every physical slice and the original common vertical weight between slices. A direct product of the \(T_i\) would instead create geometric-mean interface weights. The canonical product (8) therefore uses the correct convention. For equal exterior fields, its actual stationary-cylinder ratio is exactly (9), including every factor \((\Lambda_{j_i}/\Lambda_0)^{N_i}\).

The gluing estimate controls the complete ordered product. With adjacent unit-vector overlaps at least \(a\), write the propagated vector as \(c_i(u_i+r_i)\), where \(r_i\perp u_i\). The source recursion has

\[
c_i=c_{i-1}[b_{i-1}+\langle u_i,r_{i-1}\rangle],
\qquad
\|r_i\|\le\frac{2\varepsilon_i}{a}\le a/4.
\]

The denominator is at least \(3a/4\), so every coefficient is positive. Each subsequent overlap, including the final exterior pairing, has relative error at most \(2\varepsilon_i/a^2\le1/4\). The bound \(|\log(1+t)|\le(4/3)|t|\) yields \(8/(3a^2)\sum_i\varepsilon_i\), and hence the stated constant \(3/a^2\). No commutativity or uncontrolled projector replacement is used.

The dwell conditions in (11) and its total-error variant give exactly the required individual error bounds. With fixed local source strength, \(a=e^{-b_*^2M_W}\) is polynomial in \(|W|\), giving the claimed \(O(|W|\log(|W|+1))\) scale. Positivity of entries and operator-norm contraction separately imply \(0<Z_W\le1\), even when the dwell condition fails.

The linked arbitrary-positive-boundary alternative is also consistent: the source establishes a relative entrywise projector approximation using the lower Perron-coordinate bound, and only then multiplies nonnegative matrices. Its longer \(O(A^2+A\log(k/\epsilon))\) scale is not silently replaced by the shorter Perron-boundary scale.

## Periodic and sparse normalization

For the periodic word, repeating \(r\) blocks \(q\) times with both exterior vectors equal to the last block's Perron vector gives exactly \(q\) copies of every cyclic overlap; the final exterior self-overlap is one. The finite gluing error is \(q\) times the per-word error. Since the ordered period product is entrywise strictly positive, its positive-matrix Perron limit identifies the normalized logarithm with \(\log r(\mathsf M)\). This proves (12) without applying a self-adjoint gap theorem to the nonsymmetric product.

The physical pressure per superperiod is \(\sum_iN_i\log\Lambda_{j_i}+\log r(\mathsf M)\). The inequality \(r(\mathsf M)\le1\) follows from operator-norm contraction. Thus the pressure-subtracted periodic kink cost is nonnegative and has the stated interface estimate. Closing the actual slice sign fields, rather than only their marked line positions, remains essential and is explicitly retained.

For the sparse sequence, the matching right Perron endpoint gives \(Z_k=c_k\). Hence the remainder is a partial sum of local logarithmic corrections: the residual of block \(i\) first affects the extension to block \(i+1\). The correct tail starts at \(i=k\), as in (13), rather than \(i=k+1\). The displayed schedule gives \(\varepsilon_i\le(a^2/8)(i+1)^{-1-\eta}\), and the integral tail bound yields exactly \(3k^{-\eta}/(8\eta)\).

## Scope

The source comparisons start in finite free cylinders and pass to their fixed-width states. The overlap and sharp-product conclusions retain a common positive vertical matrix, explicit plateau pressures, actual sign-field closing conditions, and their stated boundary vectors. The sparse limit first fixes the transverse section. No infinite-width overlap, arbitrary dense-kink gluing, generic one-logarithm ribbon tension, unnormalized infinite partition ratio, or continuum displacement normalization is inferred.

No substantive correction is required for adoption of the canonical synthesis within this scope.
