# Independent review of native thermal stability

Date: 2026-10-06. This is a fresh mathematical audit of [native-thermal-stability.md](native-thermal-stability.md), equations (1)–(18), and the stated dependencies. The finite density comparison, actual free-state passage, defect-dependent window, and field-law transport pass. The result concerns a deterministic compact attenuation and the complete marked parity component; it gives no thermal-relevance theorem or Gaussian exclusion.

## Record and normalization

Write \(Z_H=Z_H^{\rm ev}(t)\). For an admissible record \(r=(a,b,S,\xi)\), direct summation over the exterior parity graph gives
\[
Q(r)=\frac{w_aw_b\,t^\xi Z_{H\setminus S}}{VZ_H}.
\tag{R1}
\]
Every crossing edge is absent and contributes weight one. For \(a=b\), the internal parity boundary is empty but the component containing the repeated mark remains part of the record. Thus the same formula includes an isolated marked vertex and a nontrivial even component containing that vertex.

Replacing \(t_e\) by \(s_et_e\) on the fixed set \(F\) in (R1) proves the author's exact density
\[
\frac{Q'(r)}{Q(r)}
=\frac{W(r)J_{H\setminus S}}{J_HR},
\qquad R=V'/V.
\tag{R2}
\]
In particular, \(J_HR\), rather than \(J_H\), is the ratio of the two source-weighted parity partition sums. Summing (R2) proves the second identity in equation (2).

The record must stop at marks, vertices, and occupied parity edges. The factorization used here has summed out the even current counts and exterior parity graph. It does not prove the asserted estimate for an enlarged record containing those counts or an independent background current.

## Domain comparison and total variation

For a surviving edge \(e=uv\) of high-temperature parameter \(t\in(0,1)\), its sourceless parity occupation probability is
\[
\pi_U(e)=\frac{tG_U(u,v)-t^2}{1-t^2}.
\tag{R3}
\]
At fixed \(t\), this is increasing in the spin correlation. GKS therefore gives \(\pi_U(e)\le\pi_H(e)\) for induced \(U\subseteq H\), with occupation interpreted as zero for an edge absent from \(U\).

Along \(t_e(u)=t_es_e^u\), differentiation gives
\[
\frac{d}{du}\log Z_U^{\rm ev}(t(u))
=\sum_{e\in F}\log(s_e)\pi_{U,u}(e).
\]
The coefficients are nonpositive, so integration yields \(J_U\ge J_H\), with the direction in equation (3) correct. Zero original edge parameters can be omitted.

GKS gives \(R\le1\). Equations (R2) and the domain comparison then give
\[
R\ge E_QW,\qquad \frac{dQ'}{dQ}\ge \frac WR\ge W.
\]
With the stated supremum convention for total variation,
\[
\|Q'-Q\|_{\rm TV}
=E_Q(1-dQ'/dQ)_+
\le E_Q(1-W).
\tag{R4}
\]
The same upper bound controls \(1-R\). The product inequality then gives precisely equation (4), without an additional factor two. The argument permits any fixed nonnegative ordered endpoint coefficients with positive normalizer.

## Actual free-state passage

At fixed source scale and fixed finite attenuation set, put \(m=\prod_{e\in F}s_e>0\). Under the original full sourced parity law,
\[
J_HR=E\prod_{e\in\eta\cap F}s_e\ge m.
\]
Also \(WJ_{H\setminus S}\le1\). Hence \(dQ'/dQ\le m^{-1}\), uniformly in the outer free volume, as claimed in equation (5).

The adopted [complete-component localization result](native-localized-mass.md#localization-input) gives tightness and total-variation convergence for the unperturbed records. The density bound transfers tightness to the perturbed records. At fixed finite record, all required ratios converge: a parity partition ratio for finite-edge attenuation equals a finite product of hyperbolic-cosine factors times a finite-edge exponential spin expectation. Free exhaustion gives convergence of that expectation on both the full and vertex-deleted graphs, and of the source normalizers.

The resulting point probabilities identify the tight limit with the native record in the perturbed free state. Thus the complete perturbed marked component is finite almost surely at this fixed scale. Since the right side of equation (4) is a finite sum of bounded occupation observables, the inequality passes to the two actual infinite-volume laws.

This uses the order fixed \(N,F\), then outer volume, then \(N\to\infty\). A bound on \(m^{-1}\) uniform in \(N\) is neither used nor needed.

## Defect and source estimate

The [native second-moment inequality](native-capacity.md#native-second-moment) gives the author's equation (9) directly in the original critical law, or by fixed-scale free exhaustion. Its implication is an upper bound on native mean mass because native meeting is bounded above by the physical fourth defect.

Under equations (6)–(7),
\[
\sup_xP_N(x)\lesssim N^{3-p},\quad
\sum_{x\in D_N}P_N(x)^4\lesssim N^{15-4p},\quad
V_N(f)^2\gtrsim N^{12-2p}.
\]
For \(p<3/2\), inserting \(B_{D_N}\lesssim N^{3-2p}\) and \(|D_N|^2\lesssim N^6\) into equation (9) gives
\[
\big(E|S\cap D_N|\big)^4\lesssim
\delta_N(f)N^{12-4p}.
\]
At \(p=3/2\), the same calculation instead gives \(C\delta_N(f)N^6\log(2+N)\). These are exactly \(\chi_N^4d_N(f)^4\) in both cases.

Because \(F_N\subseteq E(D_N)\), every occupied edge counted in \(\xi\cap F_N\) has both endpoints in \(S\cap D_N\). Cubic degree six gives \(|\xi\cap F_N|\le3|S\cap D_N|\). This verifies the constant-order conversion and the two conclusions in equation (11), uniformly over the deterministic attenuation profile.

For cross-source coefficients \(a_xb_y\), the unperturbed record density relative to the envelope law is at most \(AB/\kappa\) under the stated domination and normalizer hypotheses. Applying the exact comparison to that cross-source law proves the claimed version with its own normalizer. No symmetrization or source replacement is required.

The generic mass-input paragraph is valid: the attenuation comparison only uses the original expected occupied mass. The original conclusion rests on the reviewed fourth-root factor, including its endpoint logarithm; the dated supplement below supplies a stronger input under an additional hypothesis.

## Field-law transport and window

The [inherited ordered FK coupling](../../critical-3d-ising-conformal-limit/work/near-critical-normalization.md#a-coupling-controlled-by-a-variance-deficit) applies to these inhomogeneous ordered nonnegative couplings. It bounds the squared error of every test dominated by the chosen source envelope by a constant times \(V_N(f)-V'_N(f)\). Multiplication by the common \(c_N^2\), followed by equation (11), proves equation (13). The uniform even-moment bounds supply the uniform integrability needed to transfer all fixed mixed moments.

The Hilbert-valued extension in equation (14) also passes. In the inherited cluster calculation, the conditional squared error is
\[
\left\|\sum_{j\ne i}v_j\right\|^2+\sum_{j\ne i}\|v_j\|^2.
\]
The triangle inequality bounds this by the same expression in scalar envelope masses used in the original proof. In \(H^{-s}(\mathbb R^3)\), \(s>3/2\), the norm of \(\delta_z\) is finite and independent of \(z\). The proposed smooth envelope therefore controls the site coefficients. No stronger current-record interpretation enters this field coupling.

Local distribution-valued transfer follows under the stated condition for the required compact envelopes. For the tempered-distribution statement, the common covariance envelope gives tightness and controls the Schwartz tails. Normalizers are asymptotically equal by equation (11).

For \(1<p<3/2\), Gaussian moment convergence of a nondegenerate envelope implies \(d_N(f)=\delta_N(f)^{1/4}\to0\). Thus a slowly diverging \(A_N\) can satisfy \(A_Nd_N(f)\to0\), simultaneously for a countable determining family by diagonal choice. If needed, additionally impose \(A_N\le\chi_N^{1/2}\); this preserves divergence and ensures the attenuations \(\varepsilon_N=A_N/\chi_N\) are admissible and tend to zero. Equations (16)–(17) are therefore a genuine enlarged sufficient continuity window.

At \(p=3/2\), Gaussian moment convergence alone does not control \(\delta_N(f)\log N\). Equation (18), rather than the strict-range condition, is essential. Finally, smoothness of \(\tanh\) near the fixed positive \(\beta_c\) gives the asserted conversion from additive penalties \(K'_e=\beta_c-\lambda_Na_e\) to fractional attenuation.

## Square-root supplement

Added 2026-10-07 after complete independent reads of the original thermal proof and the [native–augmented collision theorem](native-augmented-collision.md). The additional corollary (19)–(24) passes. Its explicitly stronger two-sided power assumption supplies the uniform lower source potential required by the square-root mass theorem; the older weaker-premise theorem remains valid. A fixed rescaling handles a general compact source support. Equation (4), the degree-six edge-to-vertex bound, and the established fixed-scale free-exhaustion argument prove (21). The unconditional mass estimate permits the stated cap at one.

The inherited FK coupling uses the unchanged critical normalization and yields a squared-error bound, hence squared Wasserstein control. Uniform even moments justify mixed-moment transfer, and the existing Hilbert envelope argument gives local distribution-valued control. Cross-source domination retains its original normalizer and envelope defect. The endpoint logarithm is necessary; Gaussian convergence alone supplies no expanding endpoint window. The corollary is a consequence of the new mass theorem and the already established finite attenuation comparison, rather than a new perturbation law.

## Verdict

The complete note passes within its stated scope. The new comparison controls the source variance and the original marked parity-record law, and the established envelope coupling transfers the field law. The expanding strict-range window is a sufficient stability statement. It does not identify the thermal crossover, a limiting local energy operator, or a contradiction to a Gaussian static limit.
