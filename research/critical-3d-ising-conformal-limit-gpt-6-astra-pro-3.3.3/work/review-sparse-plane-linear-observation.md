# Independent review: sparse plane linear observation

Date: 2026-10-07. Reviewer: audit_old_unit, unit Ising 3.3.3. The author is the main research session; this review is independent. Only scratch files were written. The author's manuscript, the reviewer's frozen cubic candidate, peer files and indices were not edited.

## 1. Fixed object and verdict

The complete 263-line manuscript read was
work/sparse-plane-linear-observation.md:
15,449 bytes; SHA256 **4238041220f24dd4423ea341f19fa0a03938b35ef5e17ca2f3f4b371b299ec22**;
Git blob **925841d880971736a6c5fe5b8e018e8d9940189f**.

**Verdict: no required mathematical correction to SL1–SL25 or their stated limit order and scope.** The finite comparison applies to nonnegative sources and true mask-conditioned posteriors. The stable field limit concerns linear record statistics. Its variational consequence correctly bounds the actual continuum noisy-plane posterior without assuming convergence of the complete microscopic posterior or likelihood. The resolvent is the complete continuum *linear* predictor; the remaining nonlinear improvement is bounded, not asserted zero.

The selected-scale corollary uses the already proved SQ geometry. The primary new conclusions under (P), (R) retain their conditional, same-law status. No result here recovers the complete plane, supplies a cubic lower certificate, rules out a Gaussian actual tangent or solves SG4b.

## 2. Finite nonuniform masks and the exact posterior: SL1–SL6

Fix the actual finite zero-field graph, nonnegative weights \(w_x\), and an independent Bernoulli mask with arbitrary deterministic probabilities \(\pi_z\in[0,1]\). All graph couplings are finite and nonnegative. The initial mean of \(U=\sum w_x\sigma_x\) is zero.

For a fixed mask, reveal its sites once in a fixed order. After each history, the remaining Gibbs law is the original ferromagnet with fields induced by the already revealed spins. Approximate the old pins by finite fields \(K\eta\), apply GF10 at the next site, and then take \(K\to\infty\) in this finite graph. All finite conditioning atoms have positive probability. Thus the half difference \(d_z\) of the two possible conditional means of \(U\) satisfies
\[
0\le d_z\le \sum_xw_xG^0(x,z)=F_z.
\]
The right side is the *original zero-field* quantity. It is not the two-point function of a graph with pins removed, and no comparison between two arbitrary mixed-field covariance matrices is used.

The exact binary increment of the conditional-mean martingale has conditional variance
\[
\operatorname{Var}(\sigma_z\mid\text{history})\,d_z^2
\le F_z^2.
\]
Orthogonality of the finite martingale increments gives
\(E[M^2\mid B]\le\sum_{z\in B}F_z^2\).
Averaging the independent mask proves \(P\le A\). This derivation was checked directly against the frozen GF10–GF11, and also against the explicit pin formulation PO2–PO4.

The nonnegative-source restriction is indispensable here. For signed coefficients the valid bound is
\(\sum_x|w_x|G^0(x,z)\), not the possibly cancelling \(F_z\). The manuscript explicitly retains \(w_x\ge0\) both in §1 and in its bulk application, and does not apply this bound to the coefficients of an optimized signed predictor.

For \(T=\sum_z B_zF_z\sigma_z\), independence and \(B_z^2=B_z\) give exactly
\[
E[UT]=\sum_z\pi_zF_z^2=A,\qquad
ET^2=A+\sum_{z\ne v}\pi_z\pi_vF_zF_vG(z,v)=A+D.
\]
Record measurability gives \(EMT=EUT\). Cauchy therefore yields
\(P\ge A^2/(A+D)\). Nonnegative correlations and nonnegative \(F_z\) give \(D\ge0\). If \(A=0\), every summand in \(D\) also vanishes and \(P=0\), so the stated zero-fraction convention is valid.

Expanding the two squares gives SL4 and SL5 without approximating the posterior:
\[
E|M-T|^2=P-A+D,\qquad
E|M-bT|^2=P-\frac{A^2}{A+D},\quad b=\frac A{A+D}.
\]
Using \(P\le A\) supplies both claimed upper bounds. For each realized mask, \(bT\) belongs to the linear span of its revealed spins. The conditional optimal linear projection therefore has no larger error, proving SL6 even though its coefficients may vary with the mask and have either sign. No DSS estimate is applied to those coefficients.

Finally
\[
D\le\frac12\sum_{z\ne v}\pi_z\pi_v(F_z^2+F_v^2)G(z,v)
=\sum_z\pi_zF_z^2\sum_{v\ne z}\pi_vG(z,v)
\le\kappa_\pi A.
\]
The exclusion of \(v=z\) agrees in every definition.

## 3. Selected actual scales: SL7

The own-unit SQ13–SQ15 inputs were reread in the frozen square-root-plane-contacts.md. They give
\(\chi_R\asymp R^3h_j\), plane row mass \(O(R^2h_j)\), and uniform endpoint-to-plane legs comparable to \(h_j\) on the stated blocks. These are deterministic selected scales; no new power exponent is inserted.

For a fixed nonnegative block or smooth source shape, its mass is comparable to \(R^3\), its variance to \(R^6h_j\), and its plane potential to \(R^3h_j\), with constants depending on the fixed shape. After variance normalization, \(\sum_{z\in\Pi_R}F_z^2\asymp R^2h_j\). The chosen probability \(1-e^{-\lambda(R+1)/\chi_R}\) is at most \(C\lambda/(R^2h_j)\). Hence \(A\le C_f\lambda\) and \(\kappa_\pi\le C\lambda\).

For sufficiently large selected \(R\) and \(0<\lambda\le1\), the same probability is also at least \(c\lambda/(R^2h_j)\): SQ19 makes \(R^2h_j\to\infty\), and \(1-e^{-u}\asymp u\) on \(0\le u\le1\). Thus \(A\ge c_f\lambda\). SL3 itself already yields \(P\ge c_f'\lambda\); this verification of the scalar lower bound does not need a fresh certification of the peer's complete clearing-history chain.

The two squared error bounds in SL7 follow from \(D\le\kappa_\pi A=O_f(\lambda^2)\). Their ratio to the explained variance is \(O_f(\lambda)\). This is an annealed claim about the revealed-spin predictor, not the full-plane linear projection of LP and not a claim for each mask.

## 4. Strong field tightness, moments and covariance: SL8–SL11

The stated (P) gives uniform body and plane covariance estimates in fixed Schwartz seminorms by positive absolute-weight envelopes. The plane dimension requires \(p<2\) for the local singularity; the body dimension only needs \(p<3\). Hermite/nuclear Hilbert estimates place both families in a common negative Hilbert space with a compact embedding into a weaker one, giving tightness for the strong Schwartz-dual topology.

Ordinary Wick domination of absolute-coefficient expansions gives every fixed even moment. This is sufficient for uniform integrability of all fixed-test moments. It does not assert a variance-optimal sub-Gaussian estimate for arbitrary signed combinations.

The two-point diagonal contribution has the correct plane powers. The coinciding sites contribute \(O(a^{2-p})\); the remaining \(\epsilon\)-neighborhood contributes \(O(\epsilon^{2-p})\). On its complement (R) gives uniform Riemann-sum convergence. This proves SL10, including its unit Riesz normalization. The bulk/plane cross test has a positive normal gap, so its kernel has no near singularity on the compact source and observation sets. The integral defining \(v_f\) is smooth there and, for the nonzero nonnegative \(f\) used subsequently, is strictly positive.

An already chosen joint law is retained throughout. The proof need not identify the continuum trace sigma algebra with the complete microscopic plane record. It also does not re-extract a spin law when adding the observation noise.

## 5. Stable independent noise: SL12–SL15

Write \(t_a=\alpha c^2a^{2-p}\) and \(k_a=a^\Delta/(\alpha c)\). For fixed \(\alpha>0\), the conditional mean of the linear record is exactly
\[
k_a\sum_z\pi_{a,z}\sigma_z h(az)
=\tau_a\!\left(\frac{1-e^{-t_a\rho}}{t_a}h\right)
=\tau_a(\rho h)+\tau_a(e_ah).
\]
For every fixed smooth seminorm,
\[
e_a=\frac{1-e^{-t_a\rho}}{t_a}-\rho=O(t_a).
\]
This is a smooth compactly supported error with a common support. Its variance is \(O(t_a^2)=O(a^{4-2p})\). Applying the same seminorm estimate to a sufficiently negative Hermite norm proves mean-square convergence to zero in a fixed Hilbert space; this supplies the claimed strong-dual vanishing, beyond scalar convergence.

After conditioning on the entire spin configuration, the centered Bernoulli summands are independent, have mean zero and have deterministic covariance because \(\sigma_z^2=1\). Consequently
\[
k_a^2\sum_z\pi_{a,z}(1-\pi_{a,z})h(az)^2
\to \alpha^{-1}\int\rho h^2.
\]
The sum of their third absolute moments is bounded by
\[
C k_a^3\sum_z\pi_{a,z}|h(az)|^3
\le C a^{3\Delta+2-p-2}=C a^\Delta\to0.
\]
The constants may depend on fixed \(\alpha,c,\rho,h\), as allowed. This uniform bound proves convergence of the conditional characteristic function to the Gaussian one uniformly in every spin configuration. The same statement for each finite test combination provides the complete covariance form \(\alpha^{-1}\int\rho hk\).

Multiplication by any bounded spin-measurable random variable preserves the uniform error estimate. Thus every joint finite-evaluation limit factors between the centered noise and the entire joint spin/plane field. This is the required stable independence, rather than an assertion based only on their zero covariance.

The noise is supported in one deterministic compact set. For \(s>1\) in two dimensions,
\(\|\delta_x\|_{H^{-s}}\) is finite and independent of \(x\), so the expected squared \(H^{-s}\) norm is bounded by a constant times
\(k_a^2\sum_z\pi_{a,z}=O(1)\).
With fixed compact support, the embedding into \(H^{-s-\eta}\), localized inside a larger compact set, is compact for \(\eta>0\). This gives noise tightness in the strong dual. Combining it with spin tightness, the vanishing mean error and the uniform conditional characteristic functions proves the field statement SL14 on the already selected sequence.

No conditional Gaussian likelihood formula, Radon–Nikodym derivative relative to white noise or convergence of the full reveal record is used.

## 6. Source potential and second moments: SL16–SL21

The normalization in SL16 is correct:
\[
c a^{-\Delta}F_{a,z}
=a^3\sum_x f(ax)\,[c^2a^{-p}G(x-(0,z))]
\to v_f(az)
\]
uniformly on the compact observation support. The normal gap gives a common separated compact difference set for (R).

The scaling powers in the two exact second moments are:
\[
A_a:\quad
a^{2-p}\cdot a^p\cdot a^{-2}=1,
\qquad
D_a:\quad
a^{4-2p}\cdot a^p\cdot a^p\cdot a^{-4}=1.
\]
The factors of \(c\) cancel, yielding exactly \(\alpha I_f\) and \(\alpha^2J_f\). The missing diagonal in \(D_a\) is
\(\sum_z\pi_{a,z}^2F_{a,z}^2=O(a^{2-p})\), so it vanishes. The remaining small diagonal neighborhood is controlled by \(p<2\), and (R) handles its complement.

For SL19, replacing \(F_{a,z}\) by \(a^\Delta v_f(az)/c\) gives exactly \(\alpha Z_a(v_f)\). Its error needs only the uniform \(o(a^\Delta)\) estimate, not derivatives of the lattice potential: the centered mask variance is \(o(1)\), and the spin-dependent mean variance is \(o(1)\) by the absolute plane covariance envelope on the fixed compact support. A compact smooth extension of \(v_f\) around that support is legitimate in SL14. Therefore the limiting statistic is
\(\alpha\tau(\rho v_f)+\sqrt\alpha W_\rho(v_f)\).

At every fixed \(a\), both the source and observation patch are finite. Finite free marginals converge, and finite energy makes every limiting conditioning atom positive. The original finite posterior sums therefore converge before \(a\) varies. This is a local finite sum; no uniform outer-volume rate is needed.

Substituting SL18 into SL3–SL6 yields
\[
\frac{\alpha I_f^2}{I_f+\alpha J_f},\quad
\alpha I_f,\quad
\alpha^2J_f,\quad
\frac{\alpha^2I_fJ_f}{I_f+\alpha J_f}
\]
in the exact locations in SL20–SL21. The strength limit is taken only after the mesh liminf/limsup. These inequalities do not assert posterior convergence.

## 7. Variational passage without posterior convergence: SL22

For a bounded continuous cylinder \(q\), the joint field convergence implies convergence in law of \((X_a,q(Z_a))\). The uniform second moment of \(X_a\), combined with boundedness of \(q\), gives the needed uniform integrability. Thus
\[
E[Xq(Z_\alpha)]=\lim_aE[X_aq(Z_a)]
=\lim_aE[M_aq(Z_a)].
\]
The second equality is exact finite-record measurability, not a convergence statement about \(M_a\). Finite Cauchy and \(EM_a^2\le A_a\) yield
\[
|E[Xq(Z_\alpha)]|^2\le \alpha I_f\,E q(Z_\alpha)^2.
\]
Also \(E q(Z_a)^2\to E q(Z_\alpha)^2\), because the cylinder is bounded continuous.

A countable test family separates the random tempered distributions and generates their measurable structure on the separable Hilbert realization used for tightness. Conditional expectations on its first finitely many coordinates approximate every \(L^2\) variable measurable with respect to \(Z_\alpha\). Bounded continuous functions are dense in \(L^2\) of each finite-dimensional probability law. Therefore these cylinders are dense, and the displayed bound extends to every such \(L^2\) function. The norm of the conditional expectation \(m_\alpha\) is at most \(\sqrt{\alpha I_f}\), proving SL22.

Uniform integrability of \(M_a^2\), convergence of \(M_a\), or convergence of a complete likelihood is neither available nor necessary for this argument.

## 8. Complete linear regression and nonlinear remainder: SL23–SL25

Let \(H=L^2(\rho dz)\), with equality of functions understood modulo this measure. Zeros of \(\rho\) create no inverse problem. The finite measure \(\rho dz\) has compact support; compact smooth functions are dense in \(H\).

The kernel operator \(C_\rho\) is symmetric. Its row integral is uniformly finite by \(p<2\) and bounded compactly supported \(\rho\), so Schur gives boundedness. The Riesz covariance on dense smooth functions gives positivity, which extends to \(H\). In particular no pointwise diagonal value of this singular kernel is needed.

For this Hilbert completion,
\[
E[Z_\alpha(h)Z_\alpha(k)]
=\langle h,(C_\rho+\alpha^{-1}I)k\rangle_H,\qquad
E[XZ_\alpha(h)]=\langle v_f,h\rangle_H.
\]
The added independent Gaussian noise gives a positive lower bound
\(\alpha^{-1}I\). Hence the map \(h\mapsto Z_\alpha(h)\) is bounded and bounded below as a map from \(H\) to \(L^2\); its range is exactly the closed span of all linear record tests. It follows that the coefficient
\[
g_\alpha=(C_\rho+\alpha^{-1}I)^{-1}v_f
=\alpha(I+\alpha C_\rho)^{-1}v_f
\]
gives the *complete* linear projection, and its variance is the expression in SL24. No Gaussian premise concerning \(X\) or \(\tau\) is used.

Because this linear subspace is contained in the sigma algebra of the whole record, \(\ell_\alpha\) is also the linear projection of \(m_\alpha\). Therefore
\[
E|m_\alpha-\ell_\alpha|^2=Em_\alpha^2-Q_\alpha\ge0.
\]
Using SL22 and spectral calculus for the positive bounded \(C_\rho\),
\[
\alpha I_f-Q_\alpha
=\alpha^2\langle v_f,C_\rho(I+\alpha C_\rho)^{-1}v_f\rangle_H
\le\alpha^2\langle v_f,C_\rho v_f\rangle_H
=\alpha^2J_f.
\]
This proves every part of SL25 with its signs and constants.

The single statistic \(\alpha Z_\alpha(v_f)\) has cross moment \(\alpha I_f\) with \(X\) and variance \(\alpha I_f+\alpha^2J_f\), proving the additional scalar lower bound for \(Em_\alpha^2\). It yields the same first-order weak-strength coefficient as the microscopic posterior while leaving a possible difference between their full finite-strength posterior energies.

## 9. Provenance and review boundary

The following fixed peer files were fetched through GitHub at
8f1c8991fef2bbb57c8de0a54c35ba5771723568, saved in this scratch directory, checked against their actual Git blobs, and read in full:

| Source | Bytes / lines | SHA256 | Git blob |
|---|---:|---|---|
| plane-erasure-prediction.md | 13,812 / 222 | 28ffb277cc4e27ffdd4cc167912f25da2d1704f9b82cc5fd8a502d0146ae6f1d | d1e40c252d13799ff195ee4cc7b4b3605e201708 |
| plane-erasure-prediction-review.md | 5,294 / 19 | d225b3e7358b040d625df58e04b4fd6e06b358e3d9aa8939b2ed297269187ea3 | bfc3983b36f57c13284ab5d98d9182a5d635d7e5 |

Their path prefix is research/critical-3d-ising-conformal-limit-2/msg/. The review is a file with suffix -review. The peer's complete nonlinear clearing/prediction remainder history was not re-certified merely by reading its review. SL1–SL6 were instead independently obtained from finite probability and the already audited GF10–GF11; SL7's needed source and plane-row estimates were independently rechecked from own SQ13–SQ15. No current-clearing event or derivative-history conclusion is used in SL8–SL25.

The necessary own frozen inputs were reread at the indicated scope: GF9–GF12, PO1–PO6, SQ13–SQ19, and LP's covariance/premise/finite-volume order. Their full original proofs have separate earlier reviews in this session. The present review does not reopen unrelated lifetime, fourth-amplitude or rotation chains.

No new numerical test, simulated current, assumed posterior likelihood or Gaussian spin closure was needed. The author's displayed sources and assumptions accurately delimit the accepted result.

