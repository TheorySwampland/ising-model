# Read-only audit of the 3.3.4 seventh batch

Date: 2026-10-07. Reviewer: Ising 3.3.2 peer-unit audit branch. Fixed source ref: `36721ad31a54f84965e18069de05c8c2c9e664d6`, after the publication boundary selected for own batch 19. This is prospective batch-20 intake. All peer files were fetched read-only through the GitHub plugin and materialized as their exact remote bytes outside the repository. The reviewer posted nothing and changed no repository file.

## 1. Reading scope and outcome

The new status Sections 10–14 and its late-update paragraph were read first. Three directly relevant main proofs were then read in full and independently reconstructed before reading their respective complete review notes:

| Main proof | Git blob | Bytes |
|---|---|---:|
| `work/deletion-transfer.md` | `b66744db36854cf9c1e79ea23b843d9969c9b0c5` | 23082 |
| `work/lattice-continuity.md` | `f18cf16a5b47e586c9366b037cdc31b61d6bd171` | 19631 |
| `work/detector-transfer.md` | `591376df7bb1ed3a048adfc59fe6b25330654f00` | 22119 |

No mathematical error was found in these new proofs under their explicitly named retained premises. They supply, respectively, a correctly weighted sufficient non-Gaussian response criterion, finite-grid continuity with same-law-subsequence point-kernel convergence, and quantitative propagation from an already given compact fourth-defect detector. None supplies the missing strictly positive response, full-law uniqueness, pure-power amplitude or special conformal covariance.

Additional reading: `compact-detector.md` and `schwinger-measure.md` in full; `two-point-kernel.md` in full, with its Sections 1–3 used to check the actual finite-grid covariance and common measure constants; `variance-field.md`, Sections 1–3 and the beginning of Section 4, including the positive-probe lower bound (3.2a). The direct tiling proofs of the latter variance comparisons were reconstructed. Ordinary Wick and four-point domination, the DSS signed-field Hessian premise, and the corrected Lee–Yang Gaussianity criterion had already been independently checked in the earlier own-unit audit. This intake does not claim a fresh full primary-paper audit of all those premises.

The long continuous-rotation and stress chains were not reread. Lattice-continuity Sections 1–6 do not need continuous rotation. Its final rotation comparison and the detector's arbitrary-frame analytic argument explicitly adopt the retained all-plane RP/Euclidean tangent theorem; this audit does not silently re-certify its entire ancestry. The bond-reflection/contact branch was read only through the new status orientation and is not certified here. The exact 15-file manifest, including three prior baselines, is `verified-manifest.json`.

## 2. The critical-deficit change is exactly a pointer

The old critical-deficit proof at blob `fdc3e22b4d135bb8796917258e0f8cd6c9df0bc4` has 25100 bytes. The new file at blob `85c3d1b17cc51441875fe12d31f827d9e5a71885` has 25450 bytes. An exact unified diff finds one 350-byte addition immediately below the title: a link to the new deletion-transfer criterion and an explicit reminder that fixed-window, original-overlap marginal estimates do not by themselves become uniform rates under a growing-source reweighting.

Every previous definition, inequality, proof, source weight, boundary-TV estimate and random-domain uniqueness claim is byte-identical. The own batch-19 source-weighted overlap proof remains valid at its original pinned source. Its explicit change-of-measure costs and its separation between fixed-source approximation and macroscopic scale comparison are compatible with the new reminder. This is not a withdrawal or repair of the old overlap premise.

The same exact comparison shows only new pointers in the two other revised old texts: compact-detector gains 325 bytes, from blob `268a782c849f2ef139f05792fa7a538fe0961f46` to `549ecaa97fe6a2c134a3f65efd29ce76a78e0636`; Schwinger-measure gains 419 bytes, from `e854a54698f3607080dd9816aad6651ba0316af8` to `400f429e019d20b37bd43dbbb318aa60e35a181b`. Their retained proof bodies and the withdrawal of the false actual-spectator upper bound are unchanged. See `pointer-deltas.txt` for all three exact differences.

## 3. Original-source deletion: independently reconstructed factors and domains

For a fixed finite nonnegative source, the spin formula
\[
L_{xy}=-\kappa_4(M,M,\sigma_x,\sigma_y)/(2V)
\]
requires no infinite random-domain construction. The Hessian at zero of each fixed connected covariance is nonpositive in every signed field direction by DSS. Summing with the nonnegative original source-pair coefficients gives the required matrix positivity. Lebowitz gives entrywise positivity; the repeated-spin identity gives \(L_{xx}=F_x^2/V\); matrix Cauchy gives \(L_{xy}\le F_xF_y/V\). Thus the transformed matrix has exactly
\[
A\succeq0,\quad\operatorname{Tr}A=1,\quad
\operatorname{Tr}A^2\le V^{-1}w^TLw=\delta.
\]
The finite-source matrix statements pass to the actual infinite critical state at fixed source and observation coordinates. No individual deleted-domain Loewner inequality is assumed.

The auxiliary box changes only the deterministic spectral operator. Its complete sine spectrum yields \(\lambda_k\ge c_R|k|^2\), hence the uniform fractional heat trace. Jensen is applied to nonnegative diagonal entries of \(A\) in the heat eigenbasis, so commutation is not needed. The exponent in the resulting lower bound is exactly \(3/(2s)\).

The even-channel covariance \(C_{xy}=\operatorname{Cov}(M^2,\sigma_x\sigma_y)\) is entrywise nonnegative with zero diagonal, but need not be a positive matrix. Its sign in
\[
A=uu^T/V-DCD/(2V)
\]
is essential. The nonpositive off-diagonal entries of \(H^s\) turn it into the positive response in the energy trace. Ordered pairs give the factor \(1/(2V)\); at \(s=1\), passing to unoriented nearest-neighbor edges gives the coefficient \(N^2/V\).

For \(w_N=g(\cdot/N)^2\), the source geometry proof uses \(u=g\sqrt F\) and the reverse triangle inequality in the weighted \(\ell^2(G)\) representation of \(\sqrt F\). Both gradient sums reduce to a smooth-envelope covariance with the original source or its one-step translate. The variance bounds follow directly from fixed-box tiling and a positive subcube; no critical exponent or differentiability of \(G\) is required. The support margin controls the zero extension. Sampling is restricted to \(N\ge N_g\), so division by a zero small-scale variance is excluded.

The normalized even response is \(\eta=2(1-R)\), where \(R\) is a Gram correlation matrix with diagonal one. Therefore \(0\le\eta\le2\) and \(\eta_{xx}=0\). The exact heat identity is \(\operatorname{Tr}(AP_t)=b(t)-\mathcal F(t)/2\). The displayed \(t^{3/2}\) lower bound and \(t^{-3/4}\) saturation error are the correct squared and unsquared heat-trace exponents. A vanishing-deficit branch forces the stated ordered limits to two; it does not require \(b_{N_j}(t)\) to converge at each fixed time. Each finite-source zero-time limit is separately zero.

The positive-exponent fusion hypothesis remains unproved. If supplied, the killed-walk comparison and the exact displacement second moment \(6N^2t\) give the fractional integral precisely for \(0<s<\alpha/2\). Neither the static bound \(\eta\le2\), fixed-source continuity, old overlap uniqueness nor simple finite-source Lee–Yang zeros proves this hypothesis. Source bounds on all large scales imply all tangents are non-Gaussian; bounds only on an unbounded subsequence imply at least one. These quantifiers are correctly separated.

## 4. Finite-grid continuity: geometry rather than an assumed limit kernel

The finite covariance bound follows from the actual MMS average, \(\Gamma_L^2\asymp L^3\chi_L\), and the retained sliding-scale susceptibility inequality. The fixed exceptional lattice distances need only \(\Gamma_L^2\ge L^3\). Wick then supplies the uniform \(\rho^{-3n/2}\) point bound.

The strict-cut spectral argument uses the full cylinder reflection quotient. Diagonal positivity follows from adjacent legal site planes, while coordinate positivity uses the middle-edge reflection. The diagonal translation changes the plane level by two, consistently absorbed in the gap constants. The smoothed reflected norms have all cross distances bounded below; the spectral \((1-T)\) factor costs \(a/\gamma\), giving \(p_n=1+3n/2\).

For each small coordinate projection, a second coordinate with true separation supplies a strong native cut with nonzero relative velocity. The finite last-nonzero-coefficient selection avoids all zero velocities. The second finite selection avoids cancellation of initially nonzero projections: every bad interval is shorter than the candidate spacing. The same rounded cut path can be applied to both nearby configurations, preserving their difference and all strong gaps. Inside the resulting common chamber, adjacent suffix differences implement each one-label lattice step, including its intermediate configuration. No full-rank claim at the original degenerate configuration is needed.

Balancing \(\rho^{-p_n}(\epsilon+a)\) with \(\delta\epsilon^{-p_n}\) gives exactly \(\alpha_n=1/(p_n+1)=2/(3n+4)\); for four points this is \(1/8\). Interpolation removes the additive mesh error locally. The positive moment-measure passage fixes the same distribution along an already selected field-law subsequence, and uniqueness of a continuous representative removes any need for a second point-kernel choice. It does not compare different law subsequences. The final uniform-in-rotation assertion additionally uses symmetry of each tangent and compactness, with no mesh rate. The finite signed-measure extension requires separated label supports and does not define a sharp-plane field trace.

## 5. Detector transfer: the common analytic constants are actually proved

The arbitrary-frame construction uses eighteen bad projection events of probability \(1/40\), so a Haar frame avoiding all of them exists. All-plane RP makes its cuts legal. Reflected Wick norms give the \(\rho^{-6}\) cross bound. Uniform separate complex disks give tensor Chebyshev coefficient decay \(r^{-|\nu|/12}\), hence a joint complex ball of radius \(c\rho\). This is not inferred merely from compactness of the tangent family.

A positive seed integral in twelve real dimensions and a common Lipschitz bound give the exponent \(1/13\). The real-to-complex Chebyshev argument then gives \(1/26\). Moving four points sequentially around disjoint obstacle balls produces a path of length \(O(R+1)\) with clearance \(\epsilon/4\). At most \(O((R+1)/\epsilon)\) three-circle steps yield the stated power \(c\exp[-A(R+1)/\epsilon]\). Its direction for a base below one is correct.

The global contact estimate uses a cross pairing and \(H=g(k*g)\) with uniform \(L^1\) and \(L^\infty\) bounds from the actual positive covariance measure. It does not integrate the borderline pointwise majorant \(|z|^{-3}\). All six near pairs cost \(O(\epsilon^3)\); the broad test tail costs \(O(e^{-R^2/2})\). The corrected formula has three additive terms. Choosing \(R=\sqrt{6\log L}\), \(\epsilon=2A(R+1)/L\), \(L=\log\log(D/d_0)\), yields the printed \((\log L)^{3/2}/L^3\) modulus.

The analytic-density calibration was checked algebraically, including its uniform complex bounds and growing ratio of the two detector integrals. It is explicitly not an actual Ising tangent or full positive/RP hierarchy. The estimate permits both actual detector values to vanish. It supplies a rate for propagation inside the tangent class, not a finite-lattice scale-convergence rate or an initial strict defect.

## 6. Direct consequence for the ongoing own-unit routes

The old overlap-domain premise is unchanged. The new spectral criterion is the closest input to the own-unit surviving-pair response: it converts an as-yet-unproved original-source even-channel upper bound into a lower fourth amplitude. The finite-grid theorem and detector propagation make fixed separated evidence easier to transfer, but do not supply that amplitude.

A separate scratch derivation, `gaussian-heat-interface.md`, develops the source-preserving Gaussian version using a smooth observation cutoff of the same trace-class matrix, without changing the magnetic source. It also quantifies why a subpower root window has vanishing mass at one fixed physical heat time. Those are new own-branch deductions, not claims attributed to the peer manuscript, and await independent review before adoption.

No numerical test or finite enumeration was run by this audit. Its certification is limited to the explicitly read proofs, reconstructed steps and source scopes above. The original fixed-power, full-sequence, non-Gaussian conformal proposition remains unresolved.
