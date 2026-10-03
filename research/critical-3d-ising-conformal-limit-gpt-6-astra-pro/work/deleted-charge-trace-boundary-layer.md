# A quantitative deleted-charge boundary layer on a vanishing-defect branch

Research date: 2026-10-03. Baseline: `e6f928606433b02049b3e206b21fd8870a512697`. This combines the annealed independent-pairing theorem with the existing positive-source FK martingale. It makes the outstanding boundary issue quantitative: on a putative vanishing-defect Coulomb branch, mesoscopically smoothed deleted-field pairings converge to a nonzero random variable although the exact microscopic pairings vanish. This is a NECESSARY noncommutation, not a contradiction and not a proof of a critical non-Gaussian limit.

## 1. Actual deletion and a loss-weighted trace estimate

Use the finite graphs, positive smooth source, observation region, source-current law Q_N and cell charge mu_N from `annealed-current-charge-trace.md`. The source has a fixed positive lower bound on a neighborhood U of D, so every sufficiently narrow mollified charge is dominated by a multiple of that SAME source. Write

\[
 \ell_N(S)=1-V_N^S/V_N,\qquad
 \delta_N={3V_N^2-E M_N^4\over2V_N^2}=E_{Q_N}\ell_N(S_N).
 \tag{1}
\]

The final equality is the retained finite current cluster-factorization identity. The variance V_N^S is evaluated in the free INDUCED complement, with removed spins padded by zero. It is not the variance of a masked original sample.

After choosing the entire marked geometry, use the source-adapted FK coupling. The upper field Psi_N has the original law independently of that geometry; the lower field Psi_N^(S_N) has, conditionally, the fresh deleted-graph law. For every deterministic coefficient h with |h_i|<=L w_i, the coupling gives

\[
 E[|M_h(\sigma)-M_h(\tau)|^2\mid S_N]\le L^2V_N\ell_N(S_N).
 \tag{2}
\]

This can be used with a geometry-dependent h by conditioning first. It does not require h to be independent of S_N or assert an expected supremum over h. The coupling itself is the source-martingale construction at the baseline, whose color probabilities and positive error covariance have been read and checked before reuse.

For the nonnegative unit mollifier varphi_epsilon, define

\[
 T_N^\varepsilon=\langle\Psi_N,\varphi_\varepsilon*\mu_N\rangle,
 \qquad W_N^\varepsilon=\langle\Psi_N^{S_N},\varphi_\varepsilon*\mu_N\rangle.
 \tag{3}
\]

At epsilon=0, W_N^0=0 EXACTLY: the field is zero on every occupied charge cell. The upper T_N^0 is the nonzero independent pairing studied in the companion.

Cell averages of varphi_epsilon*mu_N are at most ||varphi||_infinity epsilon^(-3) Z_N, where Z_N=mu_N(E). The field normalization turns these cell averages into coefficients a_N times the same quantities. If the source plateau lower bound is m, the domination constant in (2) is at most ||varphi||_infinity epsilon^(-3) Z_N/m. Therefore

\[
 E|T_N^\varepsilon-W_N^\varepsilon|^2
 \le C\varepsilon^{-6}E[Z_N^2\ell_N(S_N)].
 \tag{4}
\]

A bounded mean for Z_N^2 alone would not allow its removal from the loss-weighted expectation. The exponential mass estimate in the companion does. More generally, if 0<=L<=1, EL=delta and Ee^(t_0 Z)<=C_0 for Z>=0, then

\[
 \boxed{E[Z^2L]\le C\delta[\log(e/\delta)]^2.}
 \tag{5}
\]

To prove it, split at Z=R. The part below R is at most R^2 delta. The tail is at most C exp(-t_0 R/2), because Z^2<=C exp(t_0 Z/2) and the full exponential moment is bounded. Choose R=(4/t_0)log(e/delta), absorbing fixed small-R cases into the constant. At delta=0, L=0 almost surely and the expression is defined as zero. This estimate does not suppose any independence between Z and L.

Combining (4)--(5) proves the quantitative result

\[
 \boxed{E|T_N^\varepsilon-W_N^\varepsilon|^2
 \le C\varepsilon^{-6}\delta_N[\log(e/\delta_N)]^2.}
 \tag{6}
\]

The power six is an unoptimized consequence of the L-infinity norm of a three-dimensional mollifier. Its validity is stronger than a fixed-smoothing assertion: it specifies an allowed moving mesoscopic regularization. The finite scalar-coupling part needs no critical covariance assumption; the uniform exponential moment is supplied here by the selected envelope a>3/2.

## 2. Joint limit at an explicitly allowed moving resolution

Assume delta_N=>0, the off-diagonal covariance/source-potential tangent hypotheses in the companion, and an identified original local field limit Phi. Select a subsequence of charge laws mu_N=>mu. For any epsilon_N=>0 such that

\[
 \boxed{\varepsilon_N^{-6}\delta_N[\log(e/\delta_N)]^2\longrightarrow0,}
 \tag{7}
\]

Theorem 1 of the companion and (6) give

\[
 (\mu_N,W_N^{\varepsilon_N})\Longrightarrow(\mu,\Phi(\mu)),
 \qquad E(W_N^{\varepsilon_N})^2\longrightarrow E I_C(\mu).
 \tag{8}
\]

For example epsilon_N=[delta_N log^2(e/delta_N)]^(1/12) satisfies (7) whenever delta_N>0 tends to zero; fixed upper support cutoffs are imposed for the finitely many early scales. One may replace it by the maximum with any other sequence tending to zero. Nothing in the proof identifies binary-channel reliability with this spatial resolution.

The prior H^(-s) field transport, applied on the same coupling, further gives for s>(3-a)/2

\[
 (\Psi_N^{S_N},\mu_N,W_N^{\varepsilon_N})
 \Longrightarrow(\Phi,\mu,\Phi(\mu)),
 \qquad\Phi\text{ independent of }\mu.
 \tag{9}
\]

The first coordinate uses a fixed smooth localization and the corresponding H^(-s) topology. This triple limit does not imply that the third coordinate is a continuous function of the first two in those deterministic topologies; it is the annealed L2 extension constructed by approximation. Conditional on a Gaussian Phi with Coulomb covariance, the last coordinate has the conditional characteristic function (20) in the companion. It is not independent of the field or necessarily independent of the charge.

All law-convergence claims retain the original field tangent as a hypothesis. Without that hypothesis the finite estimates and covariance lower bounds below remain available; this batch does not create a field limit merely by finding a charge limit.

## 3. A noncommuting limit, even at the level of variances

At every fixed N, approximate-identity convergence on the two finite step functions gives

\[
 W_N^\varepsilon\longrightarrow W_N^0=0\quad\text{in }L^2\text{ as }\varepsilon\downarrow0.
 \tag{10}
\]

The finite-dimensional bound may depend on N; it is not passed to a supremum.

On the other hand, along the subsequence and branch assumptions in Section 2, at each fixed epsilon>0, (6) and independence of the upper field identify

\[
 \lim_N E(W_N^\varepsilon)^2
 =E I_C(\varphi_\varepsilon*\mu).
\]

Then the companion trace theorem gives

\[
 \boxed{\lim_{\varepsilon\downarrow0}\lim_N E(W_N^\varepsilon)^2
       =E I_C(\mu)>0,\qquad
       \lim_N\lim_{\varepsilon\downarrow0}E(W_N^\varepsilon)^2=0.}
 \tag{11}
\]

For the explicitly fixed smooth ball source on the Coulomb candidate, the first value exceeds 3 pi^2 c^3, by the exact reference calculation and fixed smoothing in the companion. This is a concrete necessary boundary-layer phenomenon, not a claim that the two legitimate iterated limits have to agree.

For a radial mollifier the LIMIT independent pairing has mean-square smoothing error at most C epsilon, by Newton's shell formula. Together with (6), this separates three errors: lattice-to-tangent error (no rate supplied), independent-charge smoothing (controlled), and the genuine deleted-field boundary smoothing (not uniformly small). The charge being of finite Newtonian energy does not set the last error to zero.

Even if only the Coulomb TWO-POINT tangent and delta_N=>0 are postulated, an iterated lower bound already follows, without a Gaussian field identification. The deterministic mean charge tends to u_f^2/v_f on D. Positivity of the covariance quadratic form gives E(T_N^0)^2>=I_(h_N)(E mu_N), which tends to the positive mean-charge energy. Uniform independent smoothing, and (6) at fixed epsilon, therefore imply

\[
 \lim_{\varepsilon\downarrow0}\liminf_N E(W_N^\varepsilon)^2
 \ge I_C\left({u_f^2\over v_f}1_D dx\right)>0.
 \tag{12}
\]

The exact right iterated limit in (11) is zero unconditionally. The spectral/field conclusions are not used to turn (12) into a contradiction.

## 4. A precise sufficient boundary estimate, and a failed route

One missing positive-input estimate can now be stated entirely on finite current/deleted-graph experiments:

\[
 \lim_{\varepsilon\downarrow0}\limsup_N
 E_{Q_N} E_{H_N\setminus S_N}
 \left|\langle\Psi_N^{S_N},\varphi_\varepsilon*\mu_N-\mu_N\rangle\right|^2=0.
 \tag{13}
\]

Since the unsmoothed term is exactly zero, this is a uniform boundary-regularization statement, not a usual test-function estimate. If established on the stated Coulomb candidate scales, it would contradict (12) under delta_N=>0 and hence exclude that vanishing-defect candidate. A still weaker estimate at one fixed narrow resolution with a small enough upper bound would suffice. No such estimate is proved here.

A quantitative finite version makes the needed strength explicit. Suppose an independent trace has E(T_N^0)^2>=e_0>0 and, at one chosen epsilon,

\[
 E|T_N^0-T_N^\varepsilon|^2\le e_0/16,\qquad
 E(W_N^\varepsilon)^2\le e_0/16.
\]

The L2 triangle inequality and (6) imply

\[
 \boxed{\delta_N[\log(e/\delta_N)]^2\ge c e_0\varepsilon^6.}
 \tag{14}
\]

A uniform version would prevent delta_N from tending to zero. The first premise has a route from the independent trace theorem; the second is the genuine unresolved boundary response. It is not inferred from capacity, the actual field's negative Sobolev norm, or the independently proved conditional-law convergence.

The unproved shortcut would replace the deleted-field smoothing error by the independent-field smoothing error merely because G_N^S<=G_N entrywise. Its test is SIGNED (varphi_epsilon*mu_N-mu_N), so entrywise comparison does not order the quadratic forms. An explicit one-edge guard makes this failure immediate. Let G=[[1,t],[t,1]], remove vertex 0, and take coefficient a=(1,-1). Then a^T G^S a=1 but a^T G a=2(1-t)<1 for t>1/2. This is actual Ising deletion, not a non-Ising kernel construction. It is not a counterexample to (13) on the critical scaling sequence; it rules out that particular deduction from GKS. The checker certifies it at t=3/4.

Thus the independent singular pairing has now been constructed, and the exact quantitative resolution window is known. The missing statement concerns how the FRESH DELETED model responds when tested across its own microscopic holes. It cannot be supplied by assigning independent-field regularity to that model.

## 5. Verification, publication, and original target

The standalone checker separately enumerates original spin tables and every retained current support/parity state, then resamples spins on each induced complement. It checks annealed energy formulas, exponential-moment coefficients, zero unsmoothed deleted traces, their fixed-mesh quadratic onset under a finite smoothing operator, and exact one-dimensional Wasserstein costs below the dominated-source coupling budget. The latter tests the scalar consequence and does not claim to reconstruct the full FK coupling again. Source-current mean deletion identities, weighted-loss cutoffs and the exact Coulomb ball integral are also checked. No singular continuum integral is replaced by a diagonal grid point.

The new statements rest on written analytic proofs and identified finite inputs. No independent-agent, proof-assistant or literature-wide novelty claim is made. The original problem still requires the critical non-Gaussian pure-power field limit, its uniqueness and special conformal covariance. This batch provides an annealed trace theorem and a sharper necessary boundary-layer condition, not any of those completed conclusions.
