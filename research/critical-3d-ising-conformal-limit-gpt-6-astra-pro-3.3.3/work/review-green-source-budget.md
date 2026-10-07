# Independent review: susceptibility refinement and the Green-source coefficient budget

Date: 2026-10-07. Unit: Ising 3.3.3. Reviewer: root, not the author of the GP manuscript. **Verdict: the complete GP1–GP31 argument passes.** All 309 lines of the frozen candidate were read, and every new estimate and limit passage was independently reconstructed. There is no required mathematical correction.

The result has two distinct scopes. GP3–GP4 and GP13 refine upper bounds in the specified actual critical Ising state. GP29–GP31 prove a deterministic limitation of a particular Dirichlet upper-certificate method. They do not lower-bound the actual Ising reflection error, refute the finite-source input ES30, or provide the missing sixth-order spectrum or nonzero response.

## 1. Frozen candidate, adoption and reading boundary

The reviewed non-author candidate is `audit-native/even-sector-probe/green-source-budget.md`, 18,993 bytes / 309 lines, SHA-256 `84d2464eeae1426efbfaa3e53db9f1f50e04533f4d31e9d59539af81bffc1be7`, Git blob `8345fa241270d81254982905789f1ded1c872be4`. Its author is the native-reflection investigator, a separate branch of this unit. Root independently reviewed the complete mathematical text before adoption.

The adopted [GP manuscript](green-source-budget.md) changes only the opening publication/review status, the already completed correction of the ES source-table display label, and the closing scratch-status wording. GP1–GP31 and their proofs are unchanged. The source called Unit 2 is `research/critical-3d-ising-conformal-limit-2/`; it is not the separate unit ending in `gpt-6-astra-pro-3.3.2`.

The source interface was checked against these fixed actual files:

| Source | Fixed commit | Git blob | Scope used here |
|---|---|---|---|
| 3.3.4 `work/bond-source-limit.md` | `52d694c8b02206c991d8d7483f129b8eeddcbb41` | `b8e7e4b9bc294fa1e0ec56ccbea4bb8d33601277` | B1–B11: actual primitive support, full-bond norms, native transfer derivatives, cutoff and point test |
| 3.3.5 `work/dirichlet-fusion-transfer.md` | `ebb004c0d9f62e2e27cd89c79249941493201241` | `a51e8ffcc5823000693a74635c7f653fd8845463` | DF11–DF13, DF21–DF23 and DF24–DF28: finite cutoff passage, Dirichlet point threshold and entire mixed argument |
| Unit 2 `msg/anisotropic-contact-covariance.md` | `db4d44703309c9d88a38273b44e4dd55c9b21060` | `577686c156996263c9573fa4ab720585d3c9f46c` | Actual symmetric edge averaging and the MMS susceptibility consequence (64)–(65) |
| Own [ES manuscript](even-sector-spectral-certificate.md) | `89b55e30ba15f2bfe8c9728406b2910727fd9037` | `ca8a8764cc94f48bd1d0d29e3d53e33605649809` | Previously fully reviewed actual OS space, joint fifth-order estimate, normal inverse and finite-source certificate |

Root reread the listed peer proof passages in full for this review. The entire fixed HQ audit and its actual-state discharge were already read in the preceding source audit and ES review; that imported interface is not reclassified as a new proof of all historical dependencies. The original MMS comparison in Aizenman–Duminil-Copin, [arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), equation (5.4), was also reopened directly: in dimension three, the separation condition is sufficient when the larger sup norm is at least three times the smaller one. No numerical susceptibility asymptotic or power-law scaling assumption is added.

## 2. Actual susceptibility refinement

Write \(\chi_R=\sum_{|z|_\infty\le R}G(z)\) and \(\delta_R=\chi_R/R^3\). This local notation \(\delta_R\) is not the Binder defect used in the Gaussian-source papers. The MMS comparison, averaged over a cube of radius a fixed small multiple of \(R\), gives
\[
\sup_{|z|_\infty\ge cR}G(z)\le C_c\delta_R.
\]
The constant depends on the fixed separation factor, not on the distant point. This permits all uses at arbitrarily large actual anchor separation later in the proof.

For a centered bond whose primitive endpoints have positive distance comparable to \(R\) from the native plane, the internal pairing is removed by centering. The remaining Lebowitz bound is a sum of two products of cross-plane spin correlations. Each factor is at most \(C\delta_R\), so the reflection norm is at most \(C\delta_R\). This estimate applies to both endpoints in the full-bond calculation and to the external bond in the mixed calculation. It does not require the two spins inside the same bond to be macroscopically separated.

For full bonds, the native transfer difference of order \(s\) costs \(R^{-s}\). The two improved endpoint norms therefore yield \(C_s\delta_R^2R^{-s}\). On the low cutoff box, with \(O(R^3)\) anchors, the same discrete product rule gives the filtered \(\ell^2\) norm \(CR^{3/2}\delta_R^2\). The Fourier point test contributes \(CR^{-3/2-m}\) for total fixed difference order \(m\), with \(2s>3+2m\). Multiplication gives exactly
\[
|\nabla_x^\alpha\nabla_y^\beta\operatorname{Cov}(\bar B_i(x),\bar B_j(y))|
\le C_{\alpha,\beta}\chi_R^2R^{-6-m}.
\]
The susceptibility scale is fixed across the enlarged cutoff box; it is never differentiated. Fixed endpoint shifts preserve the separation once the derivative list is fixed. The three native spaces are used separately and combined only in an ordinary Fourier estimate, as required by the original argument.

For the mixed source, the low \(Q\) endpoint retains the established actual Dirichlet cost. Replacing only the external norm gives the functional bound
\[
|\langle h,\nabla_{-v}^{s}\operatorname{Cov}(Q,X)\rangle|
\le C_s\delta_RR^{-s}\mathcal E(h)^{1/2}.
\]
The compact multiplier/cutoff argument still tests only finite sources. Its filtered norm becomes \(C_s\delta_R\); the Dirichlet point test has size \(CR^{-5/2-m}\), under \(2s>2m+5\). The result is precisely
\[
|\nabla^m\operatorname{Cov}(Q_i(x),\bar B_j(y))|
\le C_m\chi_RR^{-11/2-m}.
\]
The more general external pair in GP11 must have the common separating gap specified in DF24. The manuscript explicitly keeps that condition. It does not infer the estimate for two arbitrarily situated external spins.

The original infrared bound \(\chi_R\le CR^2\) makes these estimates at least as strong as the prior ones. Writing \(r_R=\chi_R/R^2\), their gains are respectively \(r_R^2\) and \(r_R\). Nothing here proves \(r_R\to0\).

## 3. Summation to a genuine inverse source

For every \(S\ge R\), summing the preceding uniform MMS bound outside \(\Lambda_R\) gives
\[
\chi_S\le \chi_R+CS^3\chi_R/R^3
\le C(S/R)^3\chi_R.
\]
The constant is uniform for the whole unbounded range \(S/R\); a fixed-factor doubling estimate would not suffice for the next sum.

In the native reflection product \(\langle T^nq,T^Rb_e\rangle\), every admissible positive-half bond has normal separation at least \(R+n+1\). If its full anchor separation is \(D\), GP4 and the last comparison give
\[
C\chi_DD^{-11/2}
\le C\chi_RR^{-3}D^{-5/2}
\le C\chi_RR^{-3}(R+n+1)^{-5/2}.
\]
The already proved absolute series \(a=\sum_{n\ge0}(n+1)T^nq\) can be paired term by term. Since
\(\sum_{n\ge0}(n+1)(R+n+1)^{-5/2}\le CR^{-1/2}\), this gives
\[
|\langle a,T^Rb_e\rangle|\le C\chi_RR^{-7/2}.
\]
Uniformity in the location of one positive-half bond is justified by its normal gap. A finite linear combination carries its actual coefficient \(\ell^1\) mass. The estimate has not removed that mass by density or by taking a supremum over growing sources.

## 4. Poisson averaging and its actual-source interpretation

The auxiliary random walk defines a spatial averaging kernel only. Its lazy one-dimensional normal coordinate hits zero almost surely, so the first-hitting measure \(\Pi\) has mass one. The discrete harmonic recurrence is
\[
u_{n+1}+u_{n-1}=(2+w_\parallel)u_n,
\qquad u_0=1.
\]
Its bounded solution is \(u_n=\alpha^n\), where \(\alpha=e^{-\omega}\), \(\cosh\omega=1+w_\parallel/2\). At zero frequency it equals one by almost-sure hitting. Thus the convolution operator \(A=\sum_z\Pi(z)U_z\) exists in operator norm, has nonnegative multiplier \(\alpha\), and commutes with the positive native transfer \(T\). A probability convolution alone would not establish spectral positivity; the explicit multiplier does.

Consequently \(S=TA\) is a positive contraction in the same actual OS space. Since \(A\) is a commuting contraction,
\(\|T^nA^nq\|\le C(n+1)^{-5/2}\). The inverse series
\[
a_P=\sum_{n\ge0}(n+1)T^nA^nq
\]
therefore converges absolutely in OS norm. Each fixed convolution term is also an ordinary \(L^2\) limit of finite bounded spin observables, with all primitive spins in the positive half-space. The infinite inverse itself is asserted only in OS norm. It need not coincide with the normal inverse \(a\).

The joint inverse multiplier \(\eta=1-e^{-E}\alpha(p)\) is comparable to \(\max(E,|p|)\) near zero. The existing joint fifth-order mass bound transfers to \(\mu_q\{\eta\le t\}\le Ct^5\). The Abel inverse has multiplier \([\eta+\varepsilon(1-\eta)]^{-2}\). Splitting at \(\eta=\varepsilon\) bounds the squared difference integral by
\[
\int_0^\varepsilon \eta^{-4}\,d\mu_q
+C\varepsilon^2\int_\varepsilon^1\eta^{-6}\,d\mu_q
\le C\varepsilon.
\]
The first contribution is order \(\varepsilon\); the second integral is order \(\varepsilon^{-1}\) before multiplication. Frequencies outside a fixed neighborhood of zero cause no singularity.

The Abel coefficients are nonnegative within each of the two distinct tangential orientations. The symmetric-neighbor averaging preserves their total mass. Accordingly the collected physical-edge mass is exactly
\[
2\sum_{n\ge0}(n+1)(1-\varepsilon)^n=2\varepsilon^{-2}.
\]
There is no cancellation between the two orientations, because they label different edges. Tangential probability convolution cannot decrease this mass. The current error bound certifies \(O(R^{-1})\) norm error at \(\varepsilon\asymp R^{-2}\), which has mass order \(R^4\). The improved one-bond pairing also holds for \(a_P\), by its positive averaging and the same normal gap, but does not reduce this mass calculation.

## 5. The complete Dirichlet barrier

The explicit positive-time profile is \(h(t,z)=t\Pi^{*(t-1)}(z)1_{t\ge1}\). Its Abel Fourier limit is
\[
\widehat h(k)=\frac{e^{ik_0}}{(1-\alpha(p)e^{ik_0})^2}.
\]
The root equation gives the exact identity
\[
|1-\alpha e^{ik_0}|^2=\alpha W(k),
\qquad W=4\sin^2(k_0/2)+w_\parallel.
\]
Since \(5-\sqrt{24}\le\alpha\le1\), the transform has magnitude comparable to \(|k|^{-2}\) near zero, is locally integrable in three dimensions, and has finite homogeneous Dirichlet norm: \(W|\widehat h|^2\) behaves like \(|k|^{-2}\). The explicit locally integrable representative fixes the zero-frequency ambiguity.

For the Abel profile, subtraction of the squared denominators gives
\[
|\widehat h-\widehat h_\varepsilon|
\le \frac{C\varepsilon}{W(\sqrt W+\varepsilon)}.
\]
Squaring this bound, multiplying by \(W\) and integrating in three-dimensional radial shells reduces its energy to
\(C\varepsilon^2\int_0^1(r+\varepsilon)^{-2}\,dr+O(\varepsilon^2)\le C\varepsilon\).
Each Abel profile is \(\ell^1\), so finite positive-time truncations converge in \(\ell^2\) and hence in Dirichlet norm. The previously established actual HQ bound passes first through these finite truncations, then through the Abel limit, giving the valid upper certificate
\[
\|a_P-Q(g)\|_\theta^2\le C_H\mathcal E(vh-g),\qquad v=(0,1,-1).
\]

For a finite trace-free symmetric profile, collecting actual edge coefficients gives
\(c_i(x)=\frac12(g_i(x)+g_i(x+e_i))\). On a fixed sufficiently small frequency ball the averaging multipliers have modulus at least \(1/2\). Hence
\[
|\widehat g(k)|\le2\sum_i|\widehat c_i(k)|\le2\mathsf B(g),
\qquad \mathsf B(g)=\sum_{i,x}|c_i(x)|.
\]
This remains valid for signed profiles; possible high-frequency cancellations are irrelevant on this ball. Since \(|v\widehat h(k)|\ge c|k|^{-2}\), the target dominates this bound by a factor two on a ball of radius \(c'(1+\mathsf B(g))^{-1/2}\). Integrating the energy there gives exactly
\[
\mathcal E(vh-g)\ge c(1+\mathsf B(g))^{-1/2}.
\]
The same proof applies to the stated absolutely summable profiles. For the positive Abel profiles, mass \(2\varepsilon^{-2}\) and the upper energy estimate make this lower bound sharp in exponent: their squared Dirichlet error is of order \(\varepsilon\).

To make this specific upper certificate of squared OS error of order \(R^{-2}\), the Dirichlet energy must be of that order. The last deterministic lower bound then forces \(\mathsf B(g_R)\ge cR^4-1\). This contradicts the desired budget \(CR^2/\chi_R\le CR^2\) for all sufficiently large \(R\). It excludes the entire specified Dirichlet-certificate method, including signed finite profiles, rather than merely one chosen cutoff.

It is essential to keep the direction of the inequalities. Actual reflection error is bounded above by the Dirichlet error; a lower bound on the latter gives no lower bound on the former. A general centered-bond source allowed by ES30 also need not arise from a trace-free symmetric profile. The manuscript states both limitations. Neither ES30 nor the joint sixth-order spectrum has been disproved.

## 6. Effect on the original target

The actual mixed and full-bond estimates retain the original lattice, state, native reflection, centering, derivative order and common primitive gap. They provide the susceptibility ratios claimed, without assuming a scalar scaling limit. The Fourier argument rigorously identifies why the proposed Green approximation cannot be certified at the required coefficient budget from HQ alone.

No step improves the existing actual Q–Q fifth-order bound to sixth order. Neither a small susceptibility ratio nor an inverse-vector construction gives a nonzero separated stress response. The original fixed-power all-mesh law, positive non-Gaussian amplitude, SG4b boundary recovery, and complete SCT covariance therefore retain their prior open status.

The complete GP candidate is approved for adoption with the stated source and method boundaries.
