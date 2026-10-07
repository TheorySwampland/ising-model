# Seventeenth-batch scope: an actual endpoint contraction and the remaining scale primitive

Research date: 2026-10-07 UTC. Independent unit: critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2. The original problem remains open. This report records a completed analytical research batch and the precise mathematical boundary reached; it does not report a constructed continuum field.

## 1. Original objective and source boundary

The model is exactly the infinite free-box critical state of the zero-field nearest-neighbor Ising model on \(\mathbb Z^3\), with unit coupling. The target is one exponent \(\Delta_\sigma\in(1/2,1)\), one fixed \(c>0\), and convergence of
\[
\Phi_a(f)=c\,a^{3-\Delta_\sigma}\sum_x\sigma_xf(ax)
\]
for every real mesh \(a\downarrow0\), without extraction, in \(\mathcal S'\), together with every real Schwartz mixed moment. Non-Gaussianity, the scalar OS conjunction, smooth separated correlations, the specified two-point amplitude and all admissible Möbius maps remain required. A varying variance normalizer or a slowly varying correction does not fulfill the fixed-power obligation.

The initial remote checkpoint is 24ec79bc14b0d014a86616548f0d9550ccb45df8, tree 7845b256119f32c93f284b436dfaca3f7ffa8620. All 378 own-unit files agree with the preceding publication before integration. Relative to that publication, the initial change contains fifteen peer files and no own change. A bounded later checkpoint, 874d79e46dae54191e2227a9a500a8901da04b24, tree 76fbf582a41a84aae0572d56bc189086aa0190f3, adds five replica-deletion files. Its three proof/review/source texts were read separately.

Every peer remains an equal-status read-only source. Exact copies are archived only within this unit. Upstream review labels and reported program counts are not accepted as proof without inspecting the argument. Publication uses a later fresh parent if necessary and preserves all unrelated changes. The source manifest maps original staging files, canonical proofs, final independent reviews and exact source objects.

## 2. The positive result: the right endpoint space contracts

For a nonnegative source \(f\) with original variance one, write
\[
X=M_f,\qquad
\pi_f(a,b)=f_af_bG_{ab},\qquad
\nu_f(a)=f_a(Gf)_a.
\]
Both probabilities are original-state probabilities. The physical kernel is
\[
p((a,b),(c,d))
=\frac{-\kappa_4(\sigma_a,\sigma_b,\sigma_c,\sigma_d)}
       {2G_{ab}G_{cd}}.
\]
It uses two pair-sourced currents and no additional vacuum. Repeated source occurrences are retained. In a finite model, zero-correlation channels lie in independent positive-coupling components and contribute zero cumulant before cancellation; in the prescribed cubic state all pair correlations are positive.

The [complete contraction proof](centered-endpoint-contraction.md) defines the closed centered additive space
\[
\mathcal H_f=J_fL_0^2(\nu_f),\qquad J_fr(a,b)=r(a)+r(b),
\]
and compresses the actual pair operator orthogonally onto it. If \(Y=M_{fr}\), \(A=E_{\nu_f}r^2\), \(B=EY^2\), then
\[
\|J_fr\|^2=2(A+B),\qquad
A-B=\tfrac12E_{\pi_f}(r(a)-r(b))^2\ge0.
\]
The lower estimate \(B\ge0\) makes the range closed. For an infinite \(\ell^1\) source, the completion only needs spin \(L^2\) convergence of \(Y\) and boundedness of \(X\) at that fixed source. It does not assume \(fr\in\ell^1\), a fourth moment for arbitrary \(Y\), or a uniform source \(\ell^1\) norm as the scale grows.

The exact additive identity and zero-field cumulant formula give, for \(E_\nu r=EXY=0\),
\[
\langle Jr,P_fJr\rangle=2D(f,f,fr,fr)
=2B-2E[X^2Y^2].
\]
Thus the difference from half the endpoint norm is exactly
\[
(A-B)+2E[X^2Y^2]\ge0.
\]
The retained DSS fixed-slice theorem gives the other sign. Consequently
\[
\boxed{0\le T_f=Q_fP_f|_{\mathcal H_f}\le\tfrac12 I,\qquad
\|(I-T_f)^{-1}\|\le2.}
\tag{S17.1}
\]
The [complete independent current-branch review](review-centered-endpoint-contraction.md) reconstructs every domain, normalization and constant. The flow branch also independently reconstructed the argument. The conclusion is a compression, without an unproved invariance of \(\mathcal H_f\) under \(P_f\).

Two independent equal-weight spins attain \(1/2\), so the finite-ferromagnet constant is sharp. At each fixed actual Gaussian scale, positivity of every pair mass and compactness give strict norm less than \(1/2\), but no scale-independent improvement is proved.

### The static inverse is identified in actual spin coordinates

The [endpoint supplement](endpoint-resolvent-interface.md) introduces the original conditional partner operator
\[
(Kr)(u)=\sum_v\frac{f_vG_{uv}}{(Gf)_u}r(v)
\]
and the squared-spin form
\[
\langle r,Ws\rangle_\nu=E[X^2M_{fr}M_{fs}].
\]
Their signs are proved, rather than inferred from entries: \(0\le K\le I\), and DSS gives \(0\le W\le K+2|1\rangle\langle1|\le3I\). On the centered endpoint space, \(0\le W_0\le K_0\le I\). The pulled-back pair metric is \(2(I+K_0)\), so
\[
J^{-1}(I-T)^{-1}J=(I+W_0)^{-1}(I+K_0).
\tag{S17.2}
\]
The order of these noncommuting factors is essential. Ordinary self-adjointness applies after conjugation by the square root of the metric, not to their arbitrary product in the unweighted endpoint norm.

Let \(m(u)=E_\pi[(P1)(U,V)\mid U=u]\), \(\delta=E_\nu m=D(f,f,f,f)/2\). The exact cubic response is
\[
m(u)=\frac{3-(W1)(u)}2
=-\frac{E[\sigma_u(X^3-3X)]}{2(Gf)_u}.
\]
For \(h=m-\delta\), the corrector has endpoint coordinate \(v=(I+W_0)^{-1}h\), and
\[
\|v\|_\nu^2+E[X^2M_{fv}^2]\le\delta(1-\delta).
\tag{S17.3}
\]
This controls a real, exactly weighted fixed-source object. It does not identify a change of lattice scale.

### A genuine derivative cancellation still leaves a signed radial quantity

For the original Gaussian source and \(\tau=\log N\),
\[
a_N(x)=|x|^2/N^2-\tfrac12\partial_\tau\log V_N,\qquad
\nu_N'/\nu_N=a_N+K_Na_N.
\]
The four-mark kernel stays fixed while the two source probabilities move. Thus
\[
\delta_N'=2\langle Ja_N,Q_NP_N1\rangle
=4\langle a_N,m_N-\delta_N\rangle_{\nu_N}.
\tag{S17.4}
\]
The positive block including constants bounds \(\|Q_NP_N1\|^2\le\delta_N/2\) and \(|\delta_N'|^2\le2\delta_N\|Ja_N\|^2\). These are speed bounds.

Differentiation of \(W_N\) exposes the polarized form
\[
\langle r,C_Ns\rangle_{\nu_N}=E[X_NX_N'M_{f_Nr}M_{f_Ns}].
\]
Its action on the constant cancels exactly: \(C_N1=W_Na_N\). This gives the actual endpoint equation
\[
m_N'=\tfrac32(K_N-W_N)a_N-m_NK_Na_N.
\]
Using the exact Gaussian score derivative and the changing \(\nu_N\), the next scalar identity is
\[
\boxed{\delta_N''+2\delta_N'
=6D(f_N,f_N,a_Nf_N,a_Nf_N)
-4\delta_NE[(X_N')^2]
+4\operatorname{Cov}_{\nu_N}(m_N,a_N^2).}
\tag{S17.5}
\]
Root independently reconstructed the first derivative and supplied the scalar second-derivative check; the flow branch and sequence branch reconstructed the same factors.

The final supplement and deterministic interface also control the static polarized size. Since \(q_Nf_N\ge0\) for \(q_N=|x|^2/N^2\), DSS and Gaussian broadening bound \(E[(X_N')^2M_{f_Nr}^2]\) uniformly by \(C\|r\|_{\nu_N}^2\). Consequently
\[
C_N^2\le C W_N,\qquad
\|C_Nv_N\|^2\le C\delta_N(1-\delta_N).
\]
The inequality does not give a sign or integrable decay. Score multiplication and changing centering still need their proper domains when differentiating a corrector; boundedness of the static inverse is insufficient.

S17.5 therefore exposes a specific original-state signed covariance whose sign and scale integral remain uncontrolled. Controlling that term alone has not been shown sufficient: the other two quantities on the right still depend on scale, and no closed dissipative inequality for their combination is proved. Neither this equation nor S17.1 proves a Cauchy primitive or a limiting exponent.

## 3. Why full pair positivity cannot replace that calculation

The [native dipole proof](native-dipole-translation.md), fully [reviewed by the sequence branch](review-native-dipole-translation.md), fixes \(h=Le_1\) in the original critical state. Its four-point translation kernel has values
\[
\mathcal K_L(0)=\mathcal K_L(h)=c_L=2G(h)^2,\qquad
0\le d_L=\mathcal K_L(2h)\le2G(2h)^2<c_L.
\]
Root checked the repeated-spin identities, alternative pairing bound, strict axial spectral argument, finite matrix, actual Gaussian weight cancellation and Palm sector factors. The strictness uses a probability measure on the compact interval \([0,1]\), allows an atom at zero, and obtains the critical free state by GKS/finite continuity or a free-slice transfer construction. No critical exponent or identification with a different critical state enters.

The matrix at three dipoles has negative vector \((1,-2,1)\), determinant \(-c_L(c_L-d_L)^2\), and a normalized negative gap on arbitrarily large dyadic scales. The weighted \(L^2(\pi_N)\) witness is exactly centered but its norm can grow. This disproves unrestricted pair-kernel PSD in the actual microscopic model, not the positivity of the additive endpoint compression.

The physical bond comparison and translation-walk negative curvature are exact further consequences. The latter rejects a nonnegative Laplace/heat spectral representation, not ordinary monotonicity. Coincident or shared marks are essential to the short certificate; its effect after complete smooth-source integration is not bounded below.

The actual order-two spectator mass is \(z^2/(2M_N(z))\), and its inverse-component observable is \(2/3\) of the physical contact indicator. Higher even sectors remain in the full scale equation. A conditional negative dipole matrix is not assigned the sign of the actual radial covariance.

## 4. Scale concentration is proved around a moving deterministic law

The [scale-germ proof](sequence-scale-germ.md) and [complete flow review](review-sequence-scale-germ.md) were fully read by root. Gaussian square completion and the already verified all-ratio susceptibility inequality give
\[
V_N\asymp N^3H_N,\qquad H_M/H_N\le C(M/N)^2,\qquad
E[Y_NY_M]\le C(N/M)^{1/2}.
\]
The unequal-width inner Gaussian sum is bounded uniformly in its translated center; no additive lattice-error floor remains. The all-ratio input is applied once at each pair of radii, not iterated with an accumulating constant. Root freshly checked the small Fourier cube repair in the retained variance-envelope review and the complete displayed primary sliding-bound proof. The critical passage can be made directly for the prescribed free two-point state.

A positive dyadic Gaussian envelope gives the same scale decay for every real Schwartz Lipschitz cylinder with a \(p>3\) seminorm. The factor from width enlargement and the cross-width comparison is exactly absorbed by the geometric series with exponent \(p-3\). Signed Schwartz profiles are controlled by their positive envelope.

The nonodd centered coordinate-oscillation MGF comparison is retained earlier work. Its heat-bath sandwich does not presume association of a nonlinear tilted measure; its exponent is the centered bound \(s^2\operatorname{Var}(A)\), not the stronger odd-function coefficient. For a logarithmic average over length \(T\), its exact covariance integral is
\[
4T-8(1-e^{-T/2})\le4T.
\]
Finite source truncation and finite free exhaustion occur before the uniform large-\(T\) estimate. The resulting sub-Gaussian tail and Borel–Cantelli bound hold for every real \(T\) after the deterministic filling estimate.

These statements compare an empirical observation with its deterministic moving mean. The [deterministic interface](deterministic-scale-interface.md) proves uniform local scale moduli and writes the actual characteristic-functional derivative for a determining Schwartz family. Neither statement selects the limiting deterministic law.

### The complete exact far record retains microscopic information

For \(A_m=\sum_{|x|^2=m}\sigma_x\),
\[
\sum_xe^{-|x|^2/(2N^2)}\sigma_x
=\sum_{m\ge0}A_m e^{-m/(2N^2)}.
\]
Polynomial coefficient bounds make the generating series analytic in the open unit disk. Values on a dense subset of any finite open width interval determine all coefficients. The compact coefficient-space injection has a measurable inverse, so this is a sigma-algebra identity, not just formal analytic uniqueness.

Root also checked the weighted \(\ell^1\) Hahn–Banach density argument. It supplies finite signed combinations approximating \(\sigma_0\) uniformly over all spin configurations; the coefficients have no uniform size bound. The true joint law of \(\sigma_0\) and the full far record differs from their product by TV exactly \(1/2\).

The actual finite-cylinder sensitivity estimate reconciles this with decorrelation: prediction with \(L^2\) error \(e<1\) from widths at least \(R\) requires total Lipschitz sensitivity at least \(c\sqrt R(1-e)\). Each fixed bounded microscopic observable still becomes asymptotically independent of each fixed bounded Lipschitz field cylinder. No recovery conclusion is made for arbitrary discrete widths whose only accumulation point is infinity.

These facts prevent a whole-record TV or zero-one shortcut. They do not obstruct distributional field convergence or prove that different tangent laws exist.

## 5. Fixed-order annular normalization is closed; its colored remainder is not

The [higher-insertion proof](higher-annular-insertion.md) and [root reconstruction](review-higher-annular-insertion-root.md) establish every fixed \(r\) chain mass \(1+O_r(1/L)\). The proof derives an absolute aggregate two-link error from the old two-chain mass and one-sided regularity, then telescopes the strictly ordered chain products. The near-root comparison cancels the common far-source factor only after each mixture is divided by its own mass.

The exact finite colored identity preserves the observed color and subtracts a fresh vacuum only in its explicitly retained base. Its \(r\)-th source-normalized outer budget is \(C_rM^{2r+1}/N\), including \(M^9/N\) at order four. All graph normalizers remain finite-graph normalizers until fixed-parameter exhaustion.

The multi-hole gain is an alternating difference over complete unhit target components. A homogeneous square with a specified positive-probability current record gives \(H_2=-\tanh^4\beta\). Root and the current branch checked the exact two paths and empty/full polygon weights. The result concerns a record, not the sign after all vacuum records are averaged.

The positive repeated-scale measure has mass at least \(1-(L)_r/L^r\). Sampling without replacement removes those collisions algebraically and leaves
\[
\mathscr R_{x,4}^\Gamma(F)
=E_\Gamma[R_4F]
+\sum_{j=1}^4(-1)^{j+1}\binom4j
\left[(\widetilde c_{x,j}^\Gamma-1)\Pi_{x,j}^\Gamma(F)
+\widetilde{\mathcal G}_{x,j}^\Gamma(F)\right].
\]
It has zero constant-test mass. The still-unproved HI43 is a uniform finite-limsup exterior variation bound \(C_*/L^2\), including all these terms and independent of every admissible scale parameter.

The concrete conditional choice \(n\le N^{1/100}\), \(m=\lceil N^{1/40}\rceil\), \(M=\lfloor N^{1/12}\rfloor\) pays the regular-scale hierarchy and gives an integrable \((\log N)^{-2}+N^{-3/200}+N^{-1/4}\) comparison if HI43 holds. No unconditional improvement of the batch16 \(C/\log N\) exterior modulus is reported.

The [full-current boundary theorem](full-current-boundary-source.md), with [complete independent review](review-full-current-boundary-source.md), proves a different actual-model fact. Revealing all internal counts changes the future source set to \(A\triangle\partial k\), and a disjoint plaquette-orbit argument gives order \(R^2\) interface sources except with probability \(\exp(-c_\beta R^2)\). Root read and reconstructed the full proof. These sources may be microscopic crossing-loop ports. The theorem identifies the failure of the particular unconditioned fixed-pair iteration; it does not rule out every selective exploration.

## 6. Peer updates were audited as mathematical inputs

The [initial peer audit](review-peer-deletion-transport.md) preserves four complete source proofs and all four reviews. It independently reconstructs the actual deleted-field coupling, boundary screen, exchangeable contact comparison and exact wire/strong-tree transfer. Their precise model and probe hypotheses remain attached.

The four-source Hölder inequality was already proved in this unit's AT2–AT6, and the scalar FK sign-selector construction was already audited. Neither is counted as new. The useful newer interface fixes the actual random hole, independent second envelope and simultaneous signed/Hilbert control. The transported mean-field examples retain their variable couplings, missing lattice edges and changing sources.

The [later replica audit](review-replica-deletion-iteration.md) fully checks a genuine new source package. Its source-square tilted original replica difference equals the averaged difference of two spins sharing one deleted set and independent conditional on that set. Exact sixth-order balance gives
\[
E_Q D_{H\setminus K}
=D_H+6V_H^2E_Q\ell_K^2-\kappa_6(M_w)/(2V_H)
\le4D_H.
\]
The finite scalar sixth sign is independently closed using the bounded nonnegative source and an order-at-most-one paired Hadamard factorization. The general order-two summability shortcut in the inspected primary display is not treated as a complete proof of that larger assertion. Root also read the weighted statement, class definition and complete displayed Proposition 13 proof.

The actual unweighted deletion process and accepted exchangeable subprobability have different recurrences. The proved total-loss horizon is \(4^m\delta\to0\), not the older qualified linear-step budget. Original variances remain in final field distances. Fixed finite source and fixed deletion count precede outer exhaustion; a Gaussian-source extension of the peer's stated finite-source limit is not silently inserted.

For a probe orthogonal in covariance to the deletion source, one actual deletion retains between one half and all of its annealed variance. This is the same cumulant algebra behind S17.1. Later holes need not preserve that orthogonality. There is no deletion-count-to-lattice-scale map, no bound on HI43's retained-color exterior test, and no spatial lower loss contradicting a vanishing-defect branch.

## 7. The next estimate is a remote-tail Cauchy bound

The uniform local estimates and the static corrector are now explicit. The decisive missing quantity is their signed integral on the actual lattice scale path.

For the fixed power, one must prove a \(\kappa=3-\Delta_\sigma\in(2,5/2)\) such that
\[
\lim_{T\to\infty}\sup_{v\ge u\ge T}
\left|\int_u^v\left[\tfrac12\partial_t\log V_{e^t}-\kappa\right]dt\right|=0.
\tag{S17.6}
\]
This is equivalent to a finite positive Gaussian variance amplitude for that pure power. Matching that reference variance is not, by itself, identification of the required separated two-point function or its final unit amplitude.

For full normalized field-law uniqueness, a determining rational Schwartz span requires
\[
\lim_{T\to\infty}\sup_{v\ge u\ge T}
\left|\int_u^v
iE[\dot X_t(\psi)e^{iX_t(\psi)}]\,dt\right|=0.
\tag{S17.7}
\]
The earlier tightness and moment criteria keep their stated hypotheses. A bound for one Gaussian probe or one fourth cumulant is not the whole hierarchy.

The complete pair-Palm equation does imply that the integral of its signed radial covariance over any interval is bounded, because \(0\le\log M_N(z)\le z^2/2\). Its average over length \(T\) is therefore \(O(1/T)\). Bounded primitive is not Cauchy primitive: the supremum over an arbitrary remote interval in S17.6–S17.7 must tend to zero. Neither empirical concentration, one-scale half-contraction, bounded polarized response nor logarithmic deletion stability supplies that estimate.

The intended continuation is to estimate the actual source-dependent signed response in S17.4–S17.5 and the corresponding full spectator/characteristic hierarchy, or to prove HI43 and then a justified transfer into that law. A new unconditioned mixing statement alone, or another abstract contraction without a scale identity, would not close the original priority. This batch ends at that explicit mathematical boundary, with all original obligations open.

## 8. Verification and publication scope

Root read every complete principal manuscript and every final mathematical amendment, the complete current and scale interaction reviews, both peer audit packages, and the final source records. Exact per-source ranges are in the root read ledger; historical files only searched or partly reread are not labeled fresh complete reads. The branch reviews disclose their collaborations and independent reconstruction scopes.

The only exploratory mathematical execution in this batch is the current branch's finite floating-point search for a negative averaged two-target gain. Its limited record preserves attempted cases, infeasible-sector rejection and the absence of a certified negative example. No displayed theorem uses it. Root read the script and record but did not rerun them. No peer checker, earlier mathematical program, critical simulation or formal proof assistant was run.

The artifact checker verifies exact file bytes, JSON, local original-text links, source-copy blobs, the unchanged 374 old nonoverview files and reconstruction of all four old overview bodies. The manifest and report exclude recursive self-hashes and are verified by final Git readback. Every repository write is inside this unit. Tree comparison, non-forced expected-parent publication and complete changed-file readback establish preservation and publication identity; they are not mathematical certification.
