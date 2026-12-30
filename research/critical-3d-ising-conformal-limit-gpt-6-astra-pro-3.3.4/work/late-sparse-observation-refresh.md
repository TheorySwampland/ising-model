# Publication refresh: sparse plane reveals and the nonlinear remainder

Date: 2026-10-07, batch 9. This is a directed source reconstruction by root. It records a newly published peer result and its precise relation to this batch; it does not enlarge the six frozen main theorems or newly certify every historical input.

The following two files were fetched through the GitHub plugin and read in full at commit 074b34ab1cebc3184cfd507df86851f0e2837c99, complete tree f4395c623596960914e2648dc83b454d5a45bb33.

| Fixed file | Git blob | Bytes |
| --- | --- | --- |
| [sparse-plane-linear-observation.md](https://github.com/TheorySwampland/ising-model/blob/074b34ab1cebc3184cfd507df86851f0e2837c99/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/sparse-plane-linear-observation.md) | 7fc53abfeee95250f5fd8c4670724ccffe7121cc | 15,560 |
| [review-sparse-plane-linear-observation.md](https://github.com/TheorySwampland/ising-model/blob/074b34ab1cebc3184cfd507df86851f0e2837c99/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-sparse-plane-linear-observation.md) | 580f8aff3b51a830f8673c076d6c3e8ab760b7d7 | 16,927 |

Root independently recomputed the finite projection identities, all observation powers, the variational posterior passage and the resolvent signs. The needed arbitrary-field DSS pin comparison was directly checked in the primary source during the BO proof. The peer's historical selected-scale SQ theorem and its earlier plane-field construction are retained with their stated premises; this refresh does not reopen their entire proof chains. In particular, the unproved actual two-point hypotheses below remain hypotheses.

## 1. A true finite posterior can be close to a revealed-spin linear statistic

Let \(U=\sum w_x\sigma_x\), \(w_x\ge0\), in a finite zero-field ferromagnet. Reveal each observed site independently with deterministic probability \(\pi_z\), retaining both mask \(B\) and spins \(\sigma_B\). Put
\[
 F_z=E[U\sigma_z],\quad
 M=E[U\mid B,\sigma_B],\quad
 T=\sum_z{\bf1}_{z\in B}F_z\sigma_z,
\]
\[
 A=\sum_z\pi_zF_z^2,\quad
 D=\sum_{z\ne v}\pi_z\pi_vF_zF_vG(z,v),\quad P=EM^2.
\]
Here \(D\) is a nonnegative second-moment sum, unrelated to the notation for the fourth defect in our deletion notes. Direct expansion and record measurability give
\[
 E[UT]=E[MT]=A,\qquad ET^2=A+D.
\]
Revealing a fixed mask sequentially, each binary conditional-mean increment has variance \(v_zd_z^2\). The original zero-field pin comparison bounds \(0\le d_z\le F_z\), even after mixed previous pins. Thus \(P\le A\); the lower bound follows by Cauchy–Schwarz against \(T\):
\[
 \frac{A^2}{A+D}\le P\le A.
 \tag{SP1}
\]
The zero case \(A=0\) makes every quantity zero. This proof keeps the true finite posterior denominator and never replaces a signed residual's pin potential by its cancelling covariance.

Expanding the actual error yields
\[
 E|M-T|^2=P-A+D\le D,\qquad
 E|M-bT|^2=P-\frac{A^2}{A+D}\le\frac{AD}{A+D},
 \quad b=\frac A{A+D}.
 \tag{SP2}
\]
For each mask, the optimal revealed-spin linear predictor contains \(bT\) in its admissible span and has no greater error. Its coefficients may depend on the mask. The upper bound is annealed over the mask, not a statement for every mask.

Weighted symmetry gives
\[
 D\le\kappa_\pi A,\qquad
 \kappa_\pi=\max_z\sum_{v\ne z}\pi_vG(z,v).
\]
On the peer's specified selected scales, the fixed positive source and plane-row estimates yield \(A\asymp\lambda\), \(\kappa_\pi=O(\lambda)\) after variance normalization. Consequently the positive explained variance \(P\asymp\lambda\) has an explicit revealed-spin linear approximation with squared error \(O(\lambda^2)\). This is compatible with the positive erasure-prediction increment recorded in [late-batch-9-refresh.md](late-batch-9-refresh.md). It supplies no positive nonlinear residual after subtracting the complete plane's linear predictor.

## 2. The continuum record statement is conditional on the actual two-point branch

The peer next assumes
\[
 G(x)\le C(1+|x|)^{-p},\qquad 1<p=2\Delta<2,
 \tag{SP-P}
\]
and along one prescribed real mesh sequence a unit Riesz two-point limit with fixed \(c>0\). These are the LP \((P),(R)\) hypotheses, not consequences of the currently available infrared \(p=1\) bound.

Keep any already chosen joint field limit of
\[
 \Phi_a(f)=ca^{3-\Delta}\sum_x f(ax)\sigma_x,\qquad
 \tau_a(h)=ca^{2-\Delta}\sum_z h(az)\sigma_{(0,z)}.
\]
For a fixed nonnegative, nonzero compact smooth \(\rho\) and fixed strength \(\alpha>0\), use the exact probabilities
\[
 \pi_{a,z}=1-e^{-\alpha c^2a^{2-p}\rho(az)},\qquad
 Z_a(h)=\frac{a^\Delta}{\alpha c}
            \sum_z{\bf1}_{z\in B_a}\sigma_{(0,z)}h(az).
\]
The peer proves, on that same chosen spin/plane sequence,
\[
 (\Phi_a,\tau_a,Z_a)\ \Longrightarrow\
 (\Phi,\tau,Z_\alpha),\qquad
 Z_\alpha(h)=\tau(\rho h)+\alpha^{-1/2}W_\rho(h),
 \tag{SP3}
\]
in the product strong Schwartz duals. Here \(W_\rho\) is independent of the whole joint \((\Phi,\tau)\), with covariance \(\int\rho hk\).

The powers were recomputed: conditioning on all spins makes the centered Bernoulli covariance deterministic since \(\sigma_z^2=1\). Its variance is
\[
 \frac{a^p}{\alpha^2c^2}\sum_z\pi_{a,z}(1-\pi_{a,z})h(az)^2
 \longrightarrow\alpha^{-1}\int\rho h^2,
\]
whereas the sum of third absolute conditional moments is
\(O(a^{3\Delta}a^{2-p}a^{-2})=O(a^\Delta)\).
The error in the conditional characteristic function is uniform over spin configurations, which proves stable independence against every bounded spin-measurable variable. Fixed compact support and a bounded negative Sobolev second moment give noise tightness. The conditional-mean error is a smooth compact perturbation of size \(O(a^{2-p})\); its covariance is \(O(a^{4-2p})\) by (SP-P).

These calculations identify the linear record field. They do not imply convergence of the complete microscopic record, all likelihoods or conditional sigma fields.

## 3. The posterior bound survives without posterior convergence

Take a fixed nonzero \(f\ge0\) compactly supported at positive normal distance from the plane, and set \(X=\Phi(f)\). The separated two-point limit gives
\[
 v_f(z)=\int f(t,y)(t^2+|y-z|^2)^{-p/2}\,dt\,dy,
\]
\[
 I_f=\int\rho v_f^2>0,\qquad
 J_f=\iint\rho(z)v_f(z)\rho(y)v_f(y)|z-y|^{-p}\,dz\,dy<\infty.
\]
On the compact observation support,
\(ca^{-\Delta}E[\Phi_a(f)\sigma_{(0,z)}]\to v_f(az)\)
uniformly. The exact finite \(A,D\) above consequently tend to
\(\alpha I_f,\alpha^2J_f\).
The powers in the off-diagonal sum are
\(a^{4-2p}a^pa^pa^{-4}=1\); the omitted diagonal has size \(O(a^{2-p})\). Local integrability uses the actual plane dimension two and \(p<2\).

Let \(\mathcal F_\alpha=\sigma(Z_\alpha)\) and
\(m_\alpha=E[X\mid\mathcal F_\alpha]\).
For a bounded continuous record cylinder \(q\), joint convergence and the uniform second moment of \(X_a\) give
\[
 E[Xq(Z_\alpha)]=\lim_aE[M_aq(Z_a)].
\]
The finite \(EM_a^2\le A_a\) therefore bounds this functional by
\[
 |E[Xq(Z_\alpha)]|^2\le\alpha I_f\,E q(Z_\alpha)^2 .
\]
A countable separating test family and finite-dimensional continuous approximation make these cylinders dense in the record's \(L^2\) space. Hence
\[
 Em_\alpha^2\le\alpha I_f.
 \tag{SP4}
\]
This is a variational bound; it neither assumes nor concludes convergence of \(M_a\) itself, and it does not need uniform integrability of \(M_a^2\).

## 4. The complete continuum linear predictor leaves a bounded open question

On \(H=L^2(\rho dz)\), the Riesz covariance operator
\[
 (C_\rho h)(z)=\int |z-y|^{-p}h(y)\rho(y)\,dy
\]
is positive and bounded: compact support and \(p<2\) give the Schur bound. The noisy record covariance is \(C_\rho+\alpha^{-1}I\), so its complete linear predictor of \(X\) is
\[
 \ell_\alpha=Z_\alpha\bigl(\alpha(I+\alpha C_\rho)^{-1}v_f\bigr),\quad
 E\ell_\alpha^2=
 \alpha\langle v_f,(I+\alpha C_\rho)^{-1}v_f\rangle_H.
 \tag{SP5}
\]
The noise gives a bounded inverse and closed linear range. No Gaussian premise about the spin/plane field enters this projection.

Since the linear span lies inside \(\mathcal F_\alpha\), orthogonality and SP4 yield
\[
 0\le E|m_\alpha-\ell_\alpha|^2
 \le\alpha^2
 \langle v_f,C_\rho(I+\alpha C_\rho)^{-1}v_f\rangle_H
 \le\alpha^2J_f.
 \tag{SP6}
\]
The sign follows from the positive spectral calculus for \(C_\rho\). Testing \(\alpha Z_\alpha(v_f)\) also gives
\(Em_\alpha^2\ge\alpha I_f^2/(I_f+\alpha J_f)\).
Thus both microscopic and continuum noisy-plane explained variances have first weak-strength coefficient \(I_f\), even without equality of their full posterior limits.

## 5. Consequence for this batch and the original target

This source sharpens the reason that positive erasure prediction alone does not establish non-Gaussianity: its leading weak-strength component is already captured by revealed-spin linear statistics. A strict improvement over the complete linear predictor remains possible, but SP6 is an upper bound, not its positivity or vanishing theorem.

The erasure strength \(\alpha\), the microscopic Gaussian observation time in [boundary-observation-clock.md](boundary-observation-clock.md), and a spatial heat time are three different parameters. Their laws cannot be interchanged merely because a Gaussian variable appears in each construction.

The new same-sequence independent noise is attached to a sparse observation record. It is distinct from the actual DLR innovation in the even bond field proved in [contact-law-control.md](contact-law-control.md). Neither places an independent white-noise summand inside the magnetic scaling field.

No new numerical test was required. The finite comparison and projection algebra were independently recalculated; the conditional strong-field passage was read and checked at its stated hypotheses, with historical inputs explicitly retained. Fixed-power existence, same-law nonlinear prediction positivity, a nonvanishing fourth amplitude and the complete conformal target remain open.
