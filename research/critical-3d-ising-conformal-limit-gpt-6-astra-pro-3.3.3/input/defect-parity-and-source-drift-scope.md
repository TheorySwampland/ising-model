# Defect parity information and source-cluster drift: scope intake

2026-10-08 UTC. Ising 3.3.3. Read-only intake by retained_profile_continuation, requested by root after the UT freeze. Fixed repository commit: `710d79ed85f41d0b3c3fd706532c90ae9441b417`. This is a source/scope checkpoint, not a new independent review, a new theorem, or an adoption of every cited ancestral result. All four requested canonical/review objects were read completely, including their final correspondence appendices: 386 + 154 + 447 + 225 = 1,212 LF. No peer file, old freeze, numerical checker, current enumeration or repository ref was changed.

## Result of the intake

[PCIF] pays a genuine uniform **conditional thermal-information** floor without a source-frequency premise. Its observable is the finite thermal score of four replicas conditioned on their entire sitewise product parity. The consequence is a lower bound for source-lift Fisher loss, two conditional-kernel entropy gaps, and failure of reconstruction through a specified mismatched physical vacuum kernel. It does not pay a lower bound for the original fourth-source thermal response, or for the independent native-plus-Gaussian prediction experiment.

[SCED] gives a genuine nonnegative **actual source-exploration** aggregation of the compensated deletion loss, including a bounded certificate comparable to the actual deficit. It proves an order-\(\log R\) source-query information budget and removes the sparse-defect sector with an exponentially small relative error. Its own final equation leaves the needed paired-response lower bound open. A fixed fraction of a deficit that may vanish is not a positive scale-uniform deficit.

Both distinctions are explicit in the manuscripts and in their complete existing reviews. Neither result can be substituted for a native or ordinary-site recovery floor merely because its normalization involves an original fourth cumulant.

## 1. What the parity floor actually controls

In [PCIF], equations (1)–(2), for the prescribed zero-field Ising state, \(\mathbb V_J=\mu_J^{\otimes4}\), \(p_x=\prod_{j=1}^4\sigma_x^{(j)}\), and \(\mathscr P=\sigma(p_x:x\in\mathbb Z^3)\). For a finitely supported real edge field \(d\),
\[
 B_d=\sum_e d_e\sum_{j=1}^4
          \sigma_{e_-}^{(j)}\sigma_{e_+}^{(j)},\qquad
 U_J(d;p)=\operatorname{Var}_{\mathbb V_J}(B_d\mid\mathscr P),
\]
and the proved almost-sure inequality is
\[
 U_J(d;p)\ge c_*\|d\|_2^2,\qquad
 c_*=\frac{e^{-88\beta_c}}{18}>0.
\]
It holds in a simple graph of maximum degree six whenever \(|J_e|\le\beta_c\). It is not an inequality that first requires the source process to visit a favorable parity event.

The proof conditions on all exterior raw spins as well as complete parity, chooses one of 72 separated edge colors, and retains the 64-state parity fiber in each two-vertex block. Four orthogonal internal Walsh characters contribute \(4d_e^2\) before the uniform density comparison \(dq/d\lambda\ge e^{-88\beta_c}\). Variational comparison of variances, independent blocks and conditional total variance give the displayed constant. The infinite-state step uses a finite DLR set directly; there is no assertion that the parity marginal is Markov or that full-parity conditional kernels pass pointwise from boxes. [PCIFR] checks these exact restrictions and constants.

For a finite coupling change \(J_u=J_0+ud\) in \([\beta_c/2,\beta_c]\), the original positive source family is
\[
 \mu_u^{\rm src}(dp)=\frac{P_u(p)}{c_u}\pi_u(dp),\qquad
 c_u=\frac{D_R(J_u)}{2A_R}>0,\qquad
 \nu_u=\mu_u^{\rm src}K_u,\qquad
 K_u=\mathbb V_u(\,\cdot\mid p).
\]
The four original endpoint sums, normalization \(A_R\), and the matching conditional kernel are retained. Bounded tilting gives common continuous versions of
\[
 K_u(d\sigma\mid p)
   =\frac{e^{uB_d}}{E_{K_0(\cdot\mid p)}e^{uB_d}}K_0(d\sigma\mid p).
\]
Equivalence of the parity laws and a rational-parameter argument make the lower floor simultaneous in \(u\), on one full parity set. It consequently survives the original absolutely continuous source reweighting.

The specific paid quantity in equation (13) is
\[
 \mathcal I_\nu(u)-\mathcal I_{\rm par}^{\rm src}(u)
     =E_{\mu_u^{\rm src}}U_u
     \ge c_*\|d\|_2^2.
\]
The source-dependent score is parity measurable and cancels from this difference. This cancellation is exactly why the inequality does not give a sign or lower mean for that source score itself. The inherited source Fisher/disintegration theorem is used as an explicit input; this intake has not reopened its whole proof or the current agent's PSI/cavity queue.

Equations (14)–(17) preserve the endpoint averaging laws. The reverse full-versus-parity source entropy gap averages under \(\mu_s^{\rm src}\), while both divergences comparing \(\nu_t\) with \(\widetilde\nu_{t;s}=\mu_t^{\rm src}K_s\) average under \(\mu_t^{\rm src}\). The affinity bound, rather than the KL bound alone, proves
\[
 \|\nu_t-\mu_t^{\rm src}K_s\|_{\rm TV}
 \ge1-\exp[-c_*(t-s)^2\|d\|_2^2/8].
\]

For the unchanged capped cooling staircase, \(|W_R|\asymp R^3\) and \(s_R\ge\beta_c/(2R)\) imply
\(\|-s_R\mathbf1_{W_R}\|_2^2\ge a_\Omega R\).
Thus equation (21) gives both reconstruction divergences at least \(cR\) and TV at least \(1-e^{-\kappa_\Omega R}\). This concerns reuse of \(K_0\), or another specified physical baseline \(K_s\), not every reconstruction kernel. Physical-\(s\) and normalized-\(\theta\) Fisher bounds differ by \(s_R^2\), exactly as stated in LF372. The weak interval \(s=\varepsilon R^{-2}\) has squared perturbation norm \(O(\varepsilon^2/R)\), so the theorem does not conflict with its previously proved vanishing-error upper bounds.

A conditional variance measures fluctuation around a conditional mean. No equation in these four texts identifies that fluctuation floor with the sign of the original thermal-response remainder or with a positive normalized native prediction gain. In particular, the original source parity tilt and its matching raw-spin lift are not the independent original current geometry plus Gaussian observation experiment used by NG/AS. A new identity preserving the joint law and conditional sigma-fields would be required for that application. PCIF's LF380 and its review's LF120 expressly preserve this gap.

## 2. The exact source-exploration gain and what is still missing

[SCED] uses the original two-replica allocation and its plus/minus FK colors at conditional coupling \(2\beta\). All four marks have their independent original product prior. With
\[
 q_{ij}=\frac{C_{ij}}{2W_iW_j},\quad
 A=A^+_{x_1x_2},\quad B=A^-_{x_3x_4},\quad
 \mathbb P^A=\mathbb P(\,\cdot\mid A=1),
\]
repeated pairs still require the appropriate allocation. Equation (2) is the exact original normalization
\[
 \delta=\frac{-\kappa(M_1,M_2,M_3,M_4)}{2C_{12}C_{34}}
       =1-\frac{E^A B}{q_{34}}.
\]
This is an actual conditioned two-color law, not an independent-vacancy path, a retained Gaussian flag record, a source-tilted escort, or an identification with the one-current native record.

The allowed exploration queries allocation bits and plus bonds only, with both endpoint allocations revealed before an edge; it never queries minus bonds or replica spins. The complete marks and answer transcript are retained. Conditional association is used under the **original law at a legal history**, with a decreasing minus-pair mean. It is not asserted after source-only conditioning or after forgetting boundary answers.

Let \(a_t=E(A\mid\mathcal F_t)\), \(b_t=E(B\mid\mathcal F_t)\), and let \(p_t\) be the original probability of the next answer. Write
\[
 u_t=a_t^1-a_t^0\ge0,\quad d_t=b_t^0-b_t^1\ge0,\quad
 \alpha_t=p_t^A-p_t=\frac{p_t(1-p_t)u_t}{a_t}\ge0 .
\]
Deterministic queries contribute zero; histories with \(a_t=0\) have zero source probability. Equations (5), (9) and (10) retain
\[
 r_t=a_tb_t-E(AB\mid\mathcal F_t),\quad
 r_t=E(r_{t+1}\mid\mathcal F_t)+p_t(1-p_t)u_td_t,
\]
\[
 E^A(b_{t+1}-b_t\mid\mathcal F_t)=-\alpha_td_t,\qquad
 E^A(B\mid\mathcal F_t)=b_t-r_t/a_t .
\]
Thus the original-law posterior is a source-law supermartingale, while the actual source posterior is still a martingale. The conditional covariance term cannot be discarded.

At a legal determining/completion time \(T\),
\[
 \mathcal D_T=\sum_{t<T}\alpha_td_t\ge0,\qquad
 \delta=\frac{E^A\mathcal D_T}{q_{34}},
\]
and equation (12) identifies **the averaged** coarse deletion-minus-rung gap with \(2E^A\mathcal D_T\). It does not give a nonnegative score at each cluster set. After source certification \(a_t=1\), all subsequent \(\alpha_td_t\) vanish; continuing to explore a large cluster does not automatically create gain.

The predictable-crossing argument proves
\[
 E^A(\mathcal D_T-s)_+\le P^A(\mathcal D_T>s),\quad
 E^A\mathcal D_T^k\le k!\,q_{34}\delta,\quad
 E^A(e^{\lambda\mathcal D_T}-1)
       \le q_{34}\delta\,\frac{\lambda}{1-\lambda}\quad(0\le\lambda<1).
\]
Hence for \(\mathcal H_T=1-e^{-\mathcal D_T}\),
\[
 \frac{\delta}{2}\le\frac{E^A\mathcal H_T}{q_{34}}\le\delta .
\]
These are actual-law, query-count-independent bounds. They do not turn a vanishing mean into a positive one. In particular, dividing the \(k\)-th moment by \(q_{34}^k\) gives a bound proportional to \(q_{34}^{1-k}\delta\), not a new uniform moment bound for the normalized drift when \(q_{34}\to0\).

Legal original queries have a finite-energy probability interval. The exact marked information budget is
\[
 \mathcal I=E^A\log(1/a_0),\qquad
 \mathcal J=E^A\sum_{t<T}\alpha_t^2,\qquad
 \varkappa_\beta\mathcal I\le\mathcal J\le\mathcal I/2,\qquad
 \mathcal I\le\log(1/q_{12}).
\]
The last inequality retains the first-pair mark-relative-entropy correction. Under the stated finite-support, diameter and first-pair separation assumptions, equation (20) gives
\(\log R-C\le\mathcal I\le2\log R+C\) and \(\mathcal J\asymp\log R\).

The source-time probability measure \(\Pi\), weighted by \(\alpha_t^2/\mathcal J\), therefore yields the exact remaining interface (23):
\[
 \delta=\frac{\mathcal J}{q_{34}}E_\Pi(d_t/\alpha_t).
\]
It gives no mass to \(\alpha_t=0\). A lower bound \(E_\Pi(d_t/\alpha_t)\gtrsim q_{34}/\log R\) would give a positive macroscopic deficit. Neither a positive proportion of such responsive queries nor that weighted mean lower bound is proved. Finite energy controls \(p_t\), not a nonzero lower value of the opposite-pair difference \(d_t\). Large induced defect count does not preserve source uncertainty after certification.

The sparse-defect result is correspondingly relative: on the actual whole critical cluster,
\[
 \frac{E^A[\mathbf1_{\mathcal A_\gamma^c}\mathcal H_T]}{q_{34}}
 \ge \frac12(1-CR^6\theta^{\rho R})\delta,\qquad\theta=99/100.
\]
The sparse contribution has absolute normalized bound \(CR^4\theta^{\rho R}\). The accepted source-star estimate \(\bar c\gtrsim R^{-6}\) pays this exponentially small **relative** removal; it does not make \(\delta\) bounded below by a positive constant. Selected positive certificates and selected signed coarse cluster terms remain different quantities.

The infinite-law argument first exhausts genuine free boxes at fixed source scale and finitely many marks. Critical nonpercolation and complete-cluster/local-cylinder convergence identify the legal history law. Almost-sure finite completion then suffices for bounded/monotone convergence; no mean cluster size or mean exploration time is assumed. The entropy tail uses the bounded original-law expression \(-a\log a\), not a false direct domination of \(-\log a\). Only afterwards is \(R\) increased. The complete audit [SCEDR], including its canonical correspondence appendix, retains precisely these law and limit qualifications.

## 3. Use for Ising 3.3.3 and source boundaries

The parity theorem provides a concrete obstruction to one particular physical-kernel reconstruction argument. The exploration theorem provides a more useful positive quantity than a signed cluster score for any future geometric lower-bound proof. These are worth retaining as different inputs.

They do not yet supply the requested positive capture/native/ordinary-site thermal-response floor. The precise open target exposed here is the paired source-query response under \(\Pi\), with the original \(q_{12},q_{34}\), full legal history and pre-certification condition preserved. Moving to the current law, erasure law or conditional Gaussian model would additionally require a proved identity at that joint-law level; equal scalar fourth-cumulant normalizations do not provide it.

Here “original” means each paper's explicitly fixed source model. In particular, SCED's scale estimates invoke finite source weights, a support union of diameter at most \(C_0R\), and separated first-pair marks. They do not silently replace Ising 3.3.3's summable Gaussian source or its bulk/plane observation rates. Any such extension needs its own same-law and fixed-scale passage.

No new external paper was opened for this intake. SCED and its review explicitly cite Alcalde López–Heeney–Lis Lemma 3.3/Remark 3.4 as the conditional-history input, and identify their critical and source-star inputs. PCIF and its review identify the earlier PSI, local-score and original thermal-collar interfaces. Those are accurately credited as the authors' accepted inputs, not promoted to a personal fresh audit of every primary proof. Root assigned old PSI/cavity intake elsewhere, so it was not duplicated here.

[PCIF]: https://github.com/TheorySwampland/ising-model/blob/710d79ed85f41d0b3c3fd706532c90ae9441b417/research/critical-3d-ising-conformal-limit-defect/work/parity-conditional-information-floor.md
[PCIFR]: https://github.com/TheorySwampland/ising-model/blob/710d79ed85f41d0b3c3fd706532c90ae9441b417/research/critical-3d-ising-conformal-limit-defect/msg/parity-conditional-information-floor-review.md
[SCED]: https://github.com/TheorySwampland/ising-model/blob/710d79ed85f41d0b3c3fd706532c90ae9441b417/research/critical-3d-ising-conformal-limit-defect/work/source-cluster-exploration-drift.md
[SCEDR]: https://github.com/TheorySwampland/ising-model/blob/710d79ed85f41d0b3c3fd706532c90ae9441b417/research/critical-3d-ising-conformal-limit-defect/msg/source-cluster-exploration-drift-review.md
