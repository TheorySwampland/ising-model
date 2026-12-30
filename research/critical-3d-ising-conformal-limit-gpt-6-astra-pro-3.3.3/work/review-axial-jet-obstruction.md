# Independent review of the axial Taylor obstruction

Review date: 2026-10-07. Reviewer: current-mixing investigator, unit Ising 3.3.3. Author under review: old-unit investigator, working in the same unit. The author manuscript was read in full and was not modified.

**Decision: accepted as stated.** AJ1–AJ34 give a valid Gaussian comparison with a strictly positive contact coefficient, the specified native reflection properties and positive transfers, exact constant covariance multipliers on every coordinate axis, and failure of a joint second-order Taylor remainder. The example does not concern the actual Ising even sector or contradict the cited actual Ising theorem. No mandatory revision was found.

## 1. Frozen object and sources checked

The reviewed file is [axial-jet-obstruction.md](axial-jet-obstruction.md), at

research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/axial-jet-obstruction.md.

Its frozen content is 19,608 bytes / 385 lines, SHA256

e7a63ec485d611f2877ed6ecfdcf7dafdb15f9ec3e7d4d833adc283148b0bbfe

and Git blob

f10e7a5cb2e06bef633f12af60c7d0711cb4fcbb.

The source comparison is to the explicitly pinned commit
[ebb004c0d9f62e2e27cd89c79249941493201241](https://github.com/TheorySwampland/ising-model/commit/ebb004c0d9f62e2e27cd89c79249941493201241). A newer remote main was reported during this review; its changes are outside this review's source scope.

| Source | Exact content checked | Read and dependency scope |
|---|---|---|
| Unit 3.3.4, [bond-reflection.md](https://github.com/TheorySwampland/ising-model/blob/ebb004c0d9f62e2e27cd89c79249941493201241/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/bond-reflection.md) | Git blob 73ad69adb4c941fdcd623bc95f6d8df875e08a27 | Full 460-line note read. Recomputed the GFF multiplier, support/reflection scope, decay and positive-gap norm used from §§3–5. The original Hessian construction remains attributed to this peer. |
| Unit 2, [anisotropic-contact-covariance.md](https://github.com/TheorySwampland/ising-model/blob/ebb004c0d9f62e2e27cd89c79249941493201241/research/critical-3d-ising-conformal-limit-2/msg/anisotropic-contact-covariance.md) | Git blob b40f98171767a6d13992d307873b901de4184b8b | Full 628-line note, (1)–(60), read. Checked the actual field conventions, lag-two positive measure, inverse-third kernels, canonical axial jet and retained joint-Taylor gap against the present comparison. This is not a new independent certification of every proof in that peer note. |

The shared scratch copies of these two sources reproduce their advertised Git blobs exactly, including their final newline. No source byte was changed.

## 2. The reflection structures are retained with their correct support

The underlying massive finite-volume Gaussian model is a legitimate starting point. A positive mass removes the constant zero mode. For a coordinate site plane or an integer diagonal plane \(x_i-x_j=c\), a nearest-neighbor edge changes the integer normal coordinate by at most one. It therefore cannot connect the two strict sides without meeting the fixed plane. Conditional on the plane field, the two halves are independent and are reflected copies. This directly proves reflection positivity.

For coordinate mid-edge planes, the cross-edge Gaussian factor has the positive kernel \(e^{uv}\); its power series is a sum of nonnegative reflected squares. Within-half factors can be included in the corresponding test. One first takes infinite volume at positive mass, then sends that mass to zero. The three-dimensional covariance integral is locally integrable at the only singular point. Every fixed local Gaussian polynomial moment consequently converges, preserving the positive forms in the one translation-invariant massless state.

The direction transformation is also correct. The centered second difference
\[
E_i(x)=2\phi_x-\phi_{x+e_i}-\phi_{x-e_i}
\]
is a scalar under coordinate sign reflections. A coordinate permutation permutes its label. Thus \(E_i-E_j\), and later \(Q_i-Q_j\), are odd under the diagonal reflection exchanging \(i,j\). A local difference centered on that diagonal plane generally reaches both sides; it is not a half-side observable. The author consistently requires all stencil vertices, and later both endpoints of every edge used, to be inside the chosen closed half-space.

### 2.1 The transfer argument and its lag are valid

Let \(U\) be one positive coordinate translation on the site-reflection quotient. Reflection gives symmetry and
\[
\|U F\|_\theta^2=(F,U^2F)_\theta
\le\|F\|_\theta\|U^2F\|_\theta.
\]
Iterating at powers of two and using
\(\|U^nF\|_\theta\le(\mathbb E|F|^2)^{1/2}\)
produces AJ8 with exactly its exponents. A null vector stays null already at the first inequality; positive-norm vectors give the contraction after \(m\to\infty\). Mid-edge positivity then gives \(T\ge0\).

For the coordinate-even field, a seed centered at \(e_j\) occupies normal layers \(0,1,2\). Its reflection has center \(-e_j\). Pairing it with \(T^n\) of the original seed gives a center separation \(n+2\), which proves AJ9. All \(T^n(I-T)^m\) quadratic forms are nonnegative. There is no justified extension of this argument to arbitrary unbuffered lag zero or one, and none is used.

For \(q=x_i-x_j\) and \(v=e_i-e_j\), translation by \(v\) changes \(q\) by two. The reflection \(\theta_1\) in the genuine integer plane \(q=1\) obeys
\[
\theta_1(x+v)=\theta_0x.
\]
Thus reflection positivity at \(q=1\), applied to \(U_vF\), proves the positivity of one transfer step on the \(q=0\) quotient. The same contraction proof applies. A seed \(Q_i-Q_j\) centered at \(v\) occupies layers \(1,2,3\); its reflection contributes a minus sign. This gives AJ10.

The other parity class is a translation of this entire construction by \(e_i\): the mirror \(q=0\) becomes \(q=1\), and the seed center \(v\) becomes \(e_i+v\). Its support is then \(q=2,3,4\), within the required half-space. This makes explicit the manuscript's phrase “take base point \(e_i\) and the shifted construction.” It does not put an unbuffered stencil centered at \(e_i\) into the \(q\ge1\) algebra, and does not invoke a nonexistent half-integer diagonal translation.

## 3. The edge Gaussian repair is a valid positive-contact construction

The caution about point vector white noise is necessary. On a diagonal mirror, an odd component fixed spatially by reflection has negative self-pairing under the prescribed label permutation. The proposed point-noise expression in AJ16 would therefore fail closed-half reflection positivity. The author does not use it for the accepted construction.

The replacement uses independent scalar Gaussians on *unoriented physical edges*. Their half-side support is defined by both endpoints. Under a site or integer diagonal reflection, the half-side edge families share exactly the edges entirely contained in the fixed plane. These edges are fixed individually. Conditional on them, the remaining edge families are independent and are reflection images. The resulting positive form is an expectation of a squared conditional mean. At a coordinate mid-edge mirror, the endpoint-contained half-edge families are disjoint, so independence gives the same conclusion. Crossing edges have not been inserted into an inappropriate half-side algebra.

The independent product with the scalar GFF is reflection positive. This may be seen either by the product conditional factorization for the separating site/diagonal mirrors or by tensor products of positive reflected kernels; finite sums of products give the full finite-cylinder form. The edge average \(H_i\) has the same direction transformation and three-layer support as \(E_i\). Thus the transfer arguments just checked apply without change to the combined local field.

Independence of distinct physical edges gives
\[
\mathbb E H_i(x)H_j(y)=\mathbf1_{i=j}
\left(\tfrac12\mathbf1_{x=y}
+\tfrac14\mathbf1_{y=x+e_i}
+\tfrac14\mathbf1_{y=x-e_i}\right).
\]
Different orientations do not share an unoriented nearest-neighbor edge, even if they share a vertex. Its Fourier multiplier is therefore
\[
\operatorname{diag}\left(\frac{1+\cos k_i}{2}\right)
=I-\tfrac14\operatorname{diag}(\omega_i),
\]
exactly as used in AJ18–AJ19.

## 4. Exact matrix algebra and the non-Taylor remainder

Write \(v_i=Pe_i\), \(b=\sum_i\omega_iv_i\) and \(\Omega=\sum_i\omega_i\). The GFF multiplier is \(bb^{\mathsf T}/\Omega\). The elementary weighted-variance identity gives
\[
\sum_i\omega_iv_iv_i^{\mathsf T}
-\frac{bb^{\mathsf T}}{\Omega}
=\frac1\Omega\sum_{i<j}\omega_i\omega_j
(v_i-v_j)(v_i-v_j)^{\mathsf T}.
\]
Since \(v_i-v_j=e_i-e_j\), this is exactly the negative of AJ14. In particular the remainder is negative semidefinite and is \(O(\Omega)\). The estimate may be made explicit through its positive trace:
\[
\|\mathsf J_0-\mathsf F_0\|
\le\operatorname{tr}(\mathsf J_0-\mathsf F_0)
\le \tfrac23\Omega.
\]

The independent edge contribution is \(\kappa P-\kappa\mathsf J_0/4\). This proves AJ19 and all subsequent identities for \(\mathsf J_\kappa\) and the unchanged remainder.

At \(\kappa=4\),
\[
\mathsf F_4=4P+\mathsf F_0-\mathsf J_0.
\]
Its positive-semidefinite character follows from the Gaussian construction. There is also a direct algebraic check: \(0\le\omega_i\le4\) implies
\[
\mathsf J_0\preceq4\sum_i v_iv_i^{\mathsf T}=4P,
\]
so \(4P+\mathsf F_0-\mathsf J_0\succeq0\). The weighted-variance identity gives the other order \(\mathsf F_4\preceq4P\). Both bounds hold over the entire Brillouin zone, not just near zero.

If only \(k_j\) is nonzero, \(\mathsf F_0=\omega_jv_jv_j^{\mathsf T}=\mathsf J_0\). Hence every full axis has \(\mathsf F_4=4P\). For the unmodified GFF, the corresponding Fourier coefficients are \(2v_jv_j^{\mathsf T}\) at lag zero, \(-v_jv_j^{\mathsf T}\) at each nearest-neighbor lag, and zero otherwise. These are coefficients of the *transverse-zero Fourier restriction*, exactly the quantity used in the cited axial theorem; they are not bare point-to-point covariances along a line.

On the body diagonal, \(\omega_0=\omega_1=\omega_2=\omega(t)\), so \(b=0\), \(\mathsf F_0=0\) and \(\mathsf J_0=\omega(t)P\). Since \(\omega(t)/t^2\to1\),
\[
\frac{\mathsf F_4(t,t,t)-4P}{|(t,t,t)|^2}
\longrightarrow-\frac13P.
\]
This is a nonzero matrix on the trace-free component space. It proves the failure of the joint little-\(o\) remainder.

No alternative quadratic Taylor polynomial resolves it. Coordinate reflections make every matrix entry even in each \(k_i\), eliminating mixed quadratic monomials. The constant axes force every pure \(k_j^2\) coefficient to be zero in the \(\kappa=4\) model. Thus a hypothetical joint second-order Taylor polynomial would be the constant \(4P\), contradicted by the body diagonal. The author only calls the nearest-neighbor cosine contact “canonical,” consistently with the source's specified form; arbitrary additional \(O(|k|^4)\) finite-range terms are not being declared unique.

## 5. The explicit fiber really loses inverse-third uniform integrability

For the polarization \(u=e_i-e_l\), with normal axis \(j\), one has
\[
|u|^2=2,\qquad u^{\mathsf T}v_j=0,\qquad
u^{\mathsf T}v_i=1.
\]
At \(k_j=s,k_i=t,k_l=0\), contraction of AJ19 therefore gives
\[
f_t(s)=8-\varepsilon+\frac{\varepsilon^2}{2(1-\cos s)+\varepsilon},
\qquad \varepsilon=2(1-\cos t).
\]
The scalar density lies between \(8-\varepsilon\) and \(8\), and at \(t=0\) is identically \(8\). AJ25 is uniform over the complete normal period.

For \(t\ne0\), let \(\cosh E=1+\varepsilon/2\) and \(\lambda=e^{-E}\). The exact Poisson identity is
\[
\frac1{2(\cosh E-\cos s)}
=\frac1{2\sinh E}\sum_{n\in\mathbb Z}\lambda^{|n|}e^{ins}.
\]
Its denominator equals \(2(1-\cos s)+\varepsilon\). Consequently
\[
c_n(t)=A_E\lambda^n,\quad
A_E=\frac{\varepsilon^2}{2\sinh E},\qquad n\ge1.
\]
The lag-two Hausdorff measure is \(A_E\lambda^2\delta_\lambda\), not \(A_E\delta_\lambda\). This shift is correctly retained in AJ28 and in both following weighted formulas.

Recomputing the generating function gives
\[
\sum_{n\ge2}n^2\lambda^n
=\frac{\lambda(1+\lambda)}{(1-\lambda)^3}-\lambda,
\]
and
\[
\sum_{n\ge2}n^2\lambda^{n-2}
=\frac{4-3\lambda+\lambda^2}{(1-\lambda)^3}.
\]
The second formula is precisely the source kernel in (51), including its value \(4\) at \(\lambda=0\). On the high part it differs from the source Poisson kernel \((1+\lambda)/[\lambda(1-\lambda)^3]\) by \(1/\lambda\), as the source says.

As \(E\downarrow0\), \(\varepsilon\sim E^2\), \(1-\lambda\sim E\) and \(A_E\sim E^3/2\). Thus the total unweighted measure tends to zero, while
\[
\int(1-r)^{-3}\,d\mu_t(r)\to\tfrac12,\qquad
\int\frac{1+r}{r(1-r)^3}\,d\mu_t(r)\to1.
\]
The quadratic covariance sum in AJ29 tends to \(1\) as well. The factor \(1/2\) in the raw inverse-third moment must not be replaced by the Poisson kernel's limit, and the author keeps the distinction.

Every fixed finite sum of \(n^2c_n(t)\) tends to zero, because each coefficient does. Subtracting that finite sum from the limiting full sum leaves exactly AJ31. Hence for any fixed tangential neighborhood of zero, the weighted tails fail to become uniformly small as the lag cutoff increases. This is a failure of uniform integrability, even though the weighted totals stay bounded and the entire unweighted density converges uniformly. It is stronger than a failure to justify exchanging two limits.

No invalid zero-frequency GFF integral enters this computation. At nonzero \(t\) the resolvent is nonsingular; at \(t=0\) the already-cancelled full multiplier is restricted to its constant axis and gives the zero lag-two measure directly.

## 6. The general matrix fiber has the same behavior

For fixed tangential frequencies let \(w=\omega_j\), \(v=v_j\), \(b=\sum_{r\ne j}\omega_rv_r\), \(\Lambda=\sum_{r\ne j}\omega_r\), \(d=b-\Lambda v\). Direct polynomial division gives
\[
\frac{(wv+b)(wv+b)^{\mathsf T}}{w+\Lambda}
=wvv^{\mathsf T}+vb^{\mathsf T}+bv^{\mathsf T}
-\Lambda vv^{\mathsf T}+\frac{dd^{\mathsf T}}{w+\Lambda}.
\]
Multiplying through by \(w+\Lambda\) recovers the numerator term by term, verifying AJ32.

In \(\mathsf F_4\), the \(wvv^{\mathsf T}\) term cancels. Every remaining dependence on the normal coordinate is the positive matrix \(dd^{\mathsf T}/(w+\Lambda)\). Its Fourier coefficients at every \(n\ge1\) are therefore the positive matrices in AJ33. Differentiating at fixed tangential frequencies gives
\[
\partial_w\mathsf F_4=-\frac{dd^{\mathsf T}}{(w+\Lambda)^2}\preceq0.
\]
The scalar selected fiber is thus part of a full matrix phenomenon, and the monotonicity does not need a short-lag correction in this example.

Since \(\|b\|,\|d\|\le C\Lambda\), the constant tangential matrix terms are \(O(\Lambda)\), and
\(\|dd^{\mathsf T}/(w+\Lambda)\|\le C\Lambda\)
uniformly for \(0\le w\le4\). This independently checks the asserted uniform convergence to the corresponding complete axis for arbitrary tangential approaches.

The \(O(|x|^{-5})\) long-distance covariance follows from the GFF multiplier's derivative bounds and the stated dyadic annulus summation: summing \(C_Nr^5(1+r|x|)^{-N}\), \(N>5\), gives \(C(1+|x|)^{-5}\). The edge correction has finite range and cannot change that tail. At any fixed positive physical reflection gap it contributes exactly zero to sufficiently large-scale reflected profile pairings, so the peer's positive \(c_hN\) reflection-norm asymptotic remains valid.

## 7. Logical scope and practical implication

The comparison has the listed covariance operator bounds, cubic directional symmetry, the correct support-dependent native reflection positivity, positive coordinate transfers and negative diagonal odd-field tails, a strictly positive constant contact, an \(O(|k|^2)\) joint bound, and stronger-than-required axial regularity. Nevertheless its joint order-two remainder is a non-polynomial directional expression. The source's separate conclusions at exact transverse zero momentum therefore cannot, by themselves, yield the additional joint Taylor expansion.

This is compatible with every cited conclusion of the pinned actual Ising note. In particular, its transverse-first reflection limit at exact zero momentum may vanish while a source with transverse and normal scales comparable retains an \(O(N)\) norm. The comparison does not contradict the actual \(O(N)\) upper bound or prove an actual lower bound.

The missing Ising structure is explicit. Under the underlying Gaussian model's natural simultaneous global sign flip, the constructed \(Q\) is odd. The symmetric Ising bond differences are even under spin flip and are bounded products of the original order parameter. The comparison retains neither those product identities nor the original random-current representation. The author therefore does not infer an Ising Ward obstruction, Gaussianity of an Ising limit, or failure of the original non-Gaussian conformal-limit objective.

**Review conclusion:** all AJ1–AJ34 claims are accepted with their stated finite-support and auxiliary-model scope. The precise new obstruction is concentration of the nearby-fiber lag-two positive measure at transfer eigenvalue \(1\), invisible to the exact axis and to unweighted density convergence but visible to the inverse-third spectral weight. No original-model nonlinear or conformal claim is certified by this review.

