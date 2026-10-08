# A positive critical collision-mass quantile from actual deletion

第56批经[完整非作者审稿](review-collision-mass-laplace-quantile.md)采用；下文待审陈述属于原冻结阶段。全部数学正文保持，root 的演化势函数指数改进计为作者贡献。[来源、角色与当前范围](../input/collision-mass-laplace-source-audit.md)。

Scratch research contribution for Ising 3.3.3, 2026-10-08 UTC. Authors: current_six_degree_continuation and root. The first author found the positive-semigroup composition of the existing localization and product-loss bounds, audited its actual-law and repeated-source hypotheses, and developed the dominated-observer and critical applications. Root sharpened the product-loss estimate to retain the evolving potential itself, giving the exponential bound below; both authors reconstructed that improvement. Their verification is author-side work. A separate complete non-author review is required before adoption.

For every fixed nonzero nonnegative Schwartz self-source in the actual critical free Ising model on Z3, the original four-physical-mark collision component has a uniformly positive probability of carrying susceptibility-scale source mass. The same holds for occupation of a fixed positive core and, using the existing total-odd comparison, for total-odd source mass. The free outer limit is taken at each fixed real scale before the scale increases. The proof establishes these quantiles without the still-open conditional second-moment budget.

The finite mechanism is a new composition and sharpening of credited current-localization, clearing, fourth-clock and deletion-semigroup results. The original collision probability remains D/(2V²). No native individual-current odd-component estimate, positive Binder amplitude or non-Gaussian conformal limit is proved.

## 1. Original finite experiment and a dominated observer

Let H be any finite free zero-field Ising graph with finite nonnegative couplings, and let f be a nonzero nonnegative source. For every induced U contained in H, restrict the original coefficients to U. Set
\[
 X_U=\sum_{x\in U}f_x\sigma_x,\quad V(U)=\langle X_U^2\rangle_U,\quad
 D(U)=-\kappa_{4,U}(X_U),\quad
 F_z(U)=\langle X_U\sigma_z\rangle_U,\quad
 q_z(U)=-\kappa_{4,U}(X_U,X_U,X_U,\sigma_z).
 \tag{LQ1}
\]
Rooted quantities are zero if z is absent. All quantities vanish when no source survives. Write D=D(H), F_*=\max_{z\in H}F_z(H). The ordinary four-point current identity gives q_z(U)>=0, D(U)=sum_z f_z q_z(U), and D>=2 sum_z f_z^4>0.

The original law Q_f chooses ordered physical marks (a,b,c,d) with probabilities
\[
 \frac{f_af_bf_cf_dG_H(a,b)G_H(c,d)}{V(H)^2},
 \tag{LQ2}
\]
then exactly two independent integer currents with sources a symmetric-difference b and c symmetric-difference d. Zero-weight tuples are omitted. Let E4 mean that all four physical marked locations belong to one complete positive-union component K. Physical repetitions remain in E4 even if their source parities cancel. Switching gives Q_f(E4)=D/(2V(H)^2); write Qhat_f=Q_f(.|E4).

Fix a nonnegative observer g with g<=a_0 f pointwise for some a_0>0, and use the same restricted g on every U. Define M_g(K)=sum_{z in K}g_z and
\[
 \Phi_g(U)=\sum_zg_zF_z(U)q_z(U),\qquad
 r_g=\frac{\Phi_g(H)}{D},\qquad c_g=5a_0F_*.
 \tag{LQ3}
\]
The source experiment is still Q_f when g differs from f. In particular, g may be an indicator inside a positive part of f. We have 0<=r_g<=a_0F_* and c_g>0. A zero observer gives the undivided zero statements below.

## 2. Exact local inputs, including all repeated marks

In U, expose the complete component C_w of w in a separate pair of actual sourceless currents, including an isolated root, and put U'=U minus C_w. The conditional exterior currents are fresh sourceless currents in that induced U'. Removed vertices and their source coefficients are absent.

Let T_w(U) be the unnormalized original four-source collision mass with w in K. Let \(T_w^{[z]}(U)\) be the analogous raw mass with source slots (f,f,f,delta_z), without dividing by its mixed deficit. Complete-component clearing and singleton switching give
\[
 \begin{split}
 D(U)-E_w^{00,U}D(U')&=2T_w(U),\\
 q_z(U)-E_w^{00,U}q_z(U')&=2T_w^{[z]}(U),\\
 E_w^{00,U}[F_z(U)-F_z(U')]&=F_w(U)G_U(z,w),\\
 \sum_z f_zT_w^{[z]}(U)&=T_w(U).
 \end{split}
 \tag{LQ4}
\]
These are the retained SC/HP identities, with the same-source contraction made explicit in SM4 and SB6. Every source sum is independently taken, including all coincident choices. An intermediate free partition function cancels between a complete vacuum record and a disjoint marked component; no extra current is inserted into Q_f.

The retained finite localization and scalar clearing formulas are
\[
 F_z(U)q_z(U)\ \le\ 2T_z(U)
 =4F_z(U)q_z(U)-6E_z^{00,U}[V(U)-V(U')]^2
 \ \le\ 4F_z(U)q_z(U).
 \tag{LQ5}
\]
The equality is SC7a/SM5; the square is inside the current expectation. The lower inequality is the sharper CL bound, before its separate GHS product estimate.

Here is the needed repeated-label check of that lower inequality. For fixed (a,b,c,d,z), switch the pair bz on the all-connected event to sources (az,bcdz). The first new current forces a to connect to z, with equality of locations allowed, so that event becomes connectivity of the four physical occurrences b,c,d,z. Add the first-source set az only inside the target {a,z}. On a failure of connection from any one marked entry i to this target, the complete components meeting i avoid az. Current factorization bounds their probability ratio by G_az(U minus C)/G_az(U)<=1, by GKS. Thus each of the three connection probabilities i to z, for i=b,c,d with occurrences counted, increases under this source addition. In both ensembles the second current has boundary bcdz; even parity in the union component of z gives
\[
 {\bf1}_{b\leftrightarrow z}+{\bf1}_{c\leftrightarrow z}
 +{\bf1}_{d\leftrightarrow z}
 =1+2{\bf1}_{\{b,c,d,z\ {\rm connected}\}}.
 \tag{LQ6}
\]
The identity counts occurrences, including every pivot coincidence. Summing the three comparisons and applying the four-point switching identity yields T_z(a,b,c,d)>=-G_az U_4(b,c,d,z)/2. Independent f-smearing proves the lower part of LQ5. Vanishing source normalizers are handled by the unnormalized formula and continuity from strictly positive finite couplings. The source comparison has its required target-containment hypothesis; no general current association or higher-visit inequality is used.

The other essential input is the proved finite fourth-clock comparison, CLK16/SB3. Cutting the couplings incident to removed vertices, applying that comparison to surviving labels, and then restricting the nonnegative source sums gives, for every deterministic U' contained in U,
\[
 0\le F_z(U')\le F_z(U),\qquad
 0\le q_z(U')\le q_z(U).
 \tag{LQ7}
\]
For a deleted z use zero. The clock proof is specifically a fourth-order result with repeated labels. It does not require the qualified general-order cumulant argument. Its normalized finite-group and two-replica proof, and its complete written review, were read and reconstructed for this contribution.

## 3. A product potential that decays at a controlled rate

For functions h of induced domains, let K_w h(U)=E_w^{00,U}h(U minus C_w) if w is present, and K_w h(U)=h(U) otherwise. Put
\[
 L_g=\sum_wg_w(K_w-I),\qquad Q_g=-L_g.
 \tag{LQ8}
\]
Q_g denotes an operator, not the probability Q_f. The generator always samples the fresh actual vacuum in the present induced domain.

By LQ4--LQ5, on every U,
\[
 \Phi_g(U)\le Q_gD(U)\le4\Phi_g(U).
 \tag{LQ9}
\]
LQ7 makes each product loss nonnegative. Expanding that loss and dropping only its nonnegative cross-loss term gives
\[
 0\le Q_g\Phi_g(U)
 \le 2\sum_{z,w}g_zg_wF_z(U)T_w^{[z]}(U)
   +\sum_{z,w}g_zg_wq_z(U)F_w(U)G_U(z,w).
 \tag{LQ10}
\]
Retaining Phi_g, rather than bounding it at this point by a_0 F_*D, is the useful sharpening. For the first term use g_z<=a_0 f_z, F_z(U)<=F_*, and the raw contraction in LQ4:
\[
 2\sum_{z,w}g_zg_wF_zT_w^{[z]}
 \le2a_0F_*\sum_wg_wT_w
 =a_0F_*Q_gD(U)\le4a_0F_*\Phi_g(U).
 \tag{LQ11}
\]
For the second term, sum g_w<=a_0 f_w before estimating the remaining potential:
\[
 \sum_{z,w}g_zg_wq_zF_wG_U(z,w)
 \le a_0F_*\sum_zg_zq_zF_z
 =a_0F_*\Phi_g(U).
 \tag{LQ12}
\]
Consequently the following bound is valid at every actual descendant, with one deterministic initial-domain constant:
\[
 \boxed{\quad 0\le Q_g\Phi_g(U)\le c_g\Phi_g(U),
 \qquad c_g=5a_0F_*.\quad}
 \tag{LQ13}
\]
The domination g restricted to U <= a_0 f restricted to U survives every deletion. Missing roots and empty sources give zero identities. This is not merely an inequality averaged in the initial collision law.

## 4. Positive semigroup, Laplace loss and an explicit quantile

The finite-state Markov semigroup P_t=exp(tL_g) is positive. Apply this positive operator to LQ13 and differentiate the bounded function P_t Phi_g:
\[
 \frac{d}{dt}P_t\Phi_g(H)=-P_tQ_g\Phi_g(H)
 \ge-c_gP_t\Phi_g(H).
 \tag{LQ14}
\]
Gronwall gives P_t Phi_g(H)>=exp(-c_gt)Phi_g(H). Integrating LQ9 against the same positive semigroup therefore yields
\[
 D-P_tD(H)=\int_0^tP_sQ_gD(H)\,ds
 \ge\frac{\Phi_g(H)}{c_g}(1-e^{-c_gt}).
 \tag{LQ15}
\]
No order-preserving property is asserted for Q_g itself, and it is never applied to an inequality.

The credited DS marked-current identity is, for these overlapping sources and queries,
\[
 \frac{P_tD(H)}{D}=E_{\widehat Q_f}e^{-tM_g(K)}.
 \tag{LQ16}
\]
For clarity, complete-component factorization first says that clearing finitely many queried vacuum components multiplies the original marked mass by its probability of avoiding those query vertices. The kernels commute and are idempotent because after a complete reveal the exterior is the true induced vacuum. Independent rate-g clocks then give the marked component its factor exp(-t sum_K g). This proves LQ16 with the unchanged four physical marks and their original pair-pair law. The auxiliary deletion law is not identified with the collision-conditioned law.

Combining LQ15--LQ16 gives the finite theorem
\[
 \boxed{\quad
 1-E_{\widehat Q_f}e^{-tM_g}
 \ge\frac{r_g}{c_g}(1-e^{-c_gt})\quad(t\ge0).
 \quad}
 \tag{LQ17}
\]
For any s>=0, 1-e^{-tM_g}<=ts+1_{M_g>s}. Choose s=eta r_g, 0<eta<1, and t=-log(eta)/c_g. Thus
\[
 \boxed{\quad
 \widehat Q_f(M_g>\eta r_g)
 \ge\frac{r_g}{5a_0F_*}
       (1-\eta+\eta\log\eta).
 \quad}
 \tag{LQ18}
\]
The bracket is positive for 0<eta<1. In particular
\[
 \widehat Q_f(M_g>r_g/2)
 \ge\frac{(1-\log2)r_g}{10a_0F_*}.
 \tag{LQ19}
\]
LQ9 also gives r_g<=E_Qhat M_g<=4r_g. This mean comparison alone would not imply LQ18; the additional input is the controlled evolution of Phi_g in LQ13.

## 5. Actual fixed-scale passage, including Schwartz sources

Now use the prescribed critical free nearest-neighbor state on Z3. Fix a nonzero nonnegative Schwartz function f on R3 and a sufficiently large real scale R. Set f_R(x)=f(x/R). At this fixed R, W_R=sum f_R<infinity. The original ordered four-mark law is the summable version of LQ2. Each sampled tuple still gives two currents with finite parity source sets, and all physical repetitions are retained.

Let g_R be any nonnegative summable lattice observer with g_R<=a_0 f_R. Take genuine free outer boxes H_n and restrict both f_R and g_R to them. The retained complete-record exhaustion and summable marked-source construction, FE/ID and SX2, give total-variation convergence of their original collision-conditioned complete marked-component laws. For a finite tuple list this is the fixed-source theorem; outside that list the raw weights are bounded by summable products of f_R. The source normalizers converge and D_R>=2 sum f_R^4>0 for all sufficiently large R. The limiting K is finite almost surely.

By the proved SX13 global potential estimate and GKS, choose B_R=C_f chi_R so that F_{*,R,H_n}<=B_R in every finite box and all of its induced descendants. Here chi_R=sum_{|x|_infinity<=R}G(x) belongs to the original infinite critical state. The finite proof permits the larger constant 5a_0B_R throughout.

Moreover
\[
 \Phi_{g_R,H_n}\longrightarrow
 \Phi_{g_R,R}:=\sum_z g_R(z)F_R(z)q_R(z),\qquad
 D_{R,H_n}\longrightarrow D_R>0.
 \tag{LQ20}
\]
For each fixed z the rooted spin moments converge by lattice-l1 source truncation and local moment convergence. Uniformly in n and z, |F|<=W_R and |q|<=C W_R^3; hence the discarded observer sum is bounded by C W_R^4 sum_{z outside J}g_R(z). This proves LQ20 by first passing a finite J and then its summable tail.

The mass is bounded by sum g_R at this fixed R. Complete-record TV, together with the same deterministic observer-tail bound, passes its bounded Laplace transform. Consequently LQ17--LQ18 hold in the actual limiting law with r_{g,R}=Phi_{g_R,R}/D_R and c_{g,R}=5a_0B_R. Derive threshold probabilities from that limiting Laplace bound, rather than passing moving threshold events. Only after these fixed-R passages does R increase. No uniform outer-box threshold over random deleted sets, infinite partition quotient, or interchange of the two limits is needed.

This uses the proved finite marked semigroup and actual fixed-scale law. ID additionally provides the actual infinite summable-rate process and its full-history approximation; no new stronger infinite-process assumption is required here.

## 6. Positive-core and full-source quantiles in the critical model

The required initial potential lower bound is in the original spin state. We reproduce the part of SX12--SX15 needed here. Choose z_0,r,m with r,m>0 and f>=m on z_0+[-r,r]^3. Let b_R be a nearest integer vector to Rz_0, k_R=floor(rR/4), and
\[
 C_R=(b_R+[-k_R,k_R]^3)\cap\mathbb Z^3,\qquad \psi_R={\bf1}_{C_R}.
 \tag{LQ21}
\]
For all sufficiently large real R, f_R>=m psi_R. The existing positive-cone fourth-root Minkowski theorem and exact integer-translate cover of the Schwartz source give
\[
 D(\psi_R)\ge c_fD_R,\qquad
 \sup_zF_R(z)\le C_f\chi_R.
 \tag{LQ22}
\]
These are SX12--SX13, in one original translation-invariant state. The cover uses cubes of side 2k_R+1 with summable Schwartz envelope coefficients; it compares scalar fourth deficits without replacing the current endpoint law. The fourth-root input remains the proved positive-cone result, not a signed-source norm or a random-domain translation claim.

For every z in C_R, the displacement set C_R-z contains a reflected octant of side k_R. Coordinate reflection symmetry, covariance positivity and fixed-dilation susceptibility comparison give F_{\psi_R}(z)>=chi_{k_R}/8>=c_f chi_R. Nonnegative two- and four-point source coefficients then imply
\[
 \begin{split}
 \Phi_{\psi_R,R}
 &=\sum_{z\in C_R}F_R(z)q_R(z)\\
 &\ge m^4\sum_{z\in C_R}F_{\psi_R}(z)q_{\psi_R}(z)\\
 &\ge c_f\chi_R D(\psi_R)
 \ge c'_f\chi_RD_R,\qquad
 \Phi_{f_R,R}\ge m\Phi_{\psi_R,R}.
 \end{split}
 \tag{LQ23}
\]
The observer in the first quantity is psi_R, but all four source slots remain f_R. Neither physical marks nor the collision event are conditioned to lie inside C_R.

Apply the limiting LQ19 first with g_R=f_R, a_0=1, and then with g_R=psi_R, a_0=1/m. There exist c_f,p_f>0, independent of all sufficiently large real R, such that
\[
 \boxed{\quad
 \widehat Q_R(M_{f_R}(K)\ge c_f\chi_R)\ge p_f,\qquad
 \widehat Q_R(|K\cap C_R|\ge c_f\chi_R)\ge p_f.
 \quad}
 \tag{LQ24}
\]
These are separate probability assertions; no joint occurrence of the two displayed threshold events is required. Every fixed nonzero nonnegative compact smooth source is included, as is the complete Gaussian source exp(-|x|²/2). No selected-scale or pure-power susceptibility hypothesis enters LQ24.

## 7. Total-odd mass and the precise remaining gap

Let B_K be the vertices of K incident to an edge of odd total multiplicity in n_1+n_2, and put O_R=sum_{z in B_K}f_R(z). This is the total-odd set of the same original two currents. The fully read SX4 theorem gives
\[
 E_{\widehat Q_R}(M_{f_R}-121O_R)_+^2
 \le C_f\{(1+\log R)^2+\chi_R/R\}=o(\chi_R^2).
 \tag{LQ25}
\]
Its full-kernel exploration, original auxiliary joining normalization and fixed-R Schwartz passage are credited inputs. Its stated error uses the already adopted non-strict susceptibility growth bound. No inference from a k=2 current visitation inequality to higher k is made here.

If the first event of LQ24 occurs and its positive error in LQ25 is at most c_f chi_R/2, then O_R>=c_f chi_R/242. Markov applied to that error square therefore proves, after adjusting fixed constants,
\[
 \boxed{\quad
 \widehat Q_R(O_R\ge c'_f\chi_R)\ge p'_f>0
 \quad(R\text{ sufficiently large and real}).
 \quad}
 \tag{LQ26}
\]
Also E_Qhat M_{f_R}<=4C_f chi_R by LQ9. An ordinary first-moment upper tail, combined with LQ26, thus gives constants 0<a_f<b_f<infinity and q_f>0 with
\[
 \widehat Q_R(a_f\chi_R\le O_R\le M_{f_R}\le b_f\chi_R)
 \ge q_f.
 \tag{LQ27}
\]
For example choose b_f so that the Markov upper-tail probability is at most p'_f/2. This uses no second-moment estimate for M itself.

The new conclusions LQ24--LQ27 remove the extra second-moment premise previously sufficient for these particular conditional lower quantiles. They do not bound E_Qhat M²/chi_R², the corresponding total-odd or predictable-cost second moments, or the negative part of the sixth-degree clearing functional. Those stronger budgets remain open.

The original unconditioned law always satisfies Q_R(E4 and A)=delta_R Qhat_R(A), with delta_R=D_R/(2V_R²). A positive conditional quantile does not make delta_R uniformly positive. Total-odd mass inside K is not the first current's native odd component; it may include cycles and pieces joined through even total-current edges. No native capacity or complete hard-spin recovery statement follows without an additional proved bridge. The original fixed-power non-Gaussian conformal-limit problem remains unresolved.

## 8. Exact sources and reading/role boundary

The adjacent source ledger records complete repository paths, immutable commits, recomputed UTF-8 byte/LF/SHA-256/Git-blob identities, local caches and actual reading depths. CL, its older distinct-mark review, SC, SM/SB and both complete reviews, CLK and its complete review, OC and both complete reviews, and the new SX author/review were read in full. HP was freshly read only in its setup and complete clearing/singleton sections, as recorded there. The DS author/review and the FE/ID complete construction retain their previously completed reads; the precise identities and required passages were reopened. PC and MS were also freshly read completely for the scalar/core source scope.

In particular the new SX author is blob 037aa29e1b389c023648ee979052c218202579df at 4bfe526073b4ebd0e62311300de114f03e05a41a, and its complete review is blob 47d01ef2a14a033525ad54acef5d88420285987a. Both were obtained through the GitHub plugin and read completely, including all text initially omitted by an output truncation. Its published mean/odd-error theorem is reused; its still-open second-moment statement is not promoted. OC supplies the earlier compact positive-core mechanism, and SX supplies the all-real-scale Schwartz extension used in Section 6.

No new complete audit of every historical external primary proof is claimed. The finite localization's required source-addition mechanism, every collision pattern, the normalized fourth-clock deduction and the same-source contractions were reconstructed directly; the critical positive-cone, exhaustion and total-odd inputs retain their stated prior proof and primary-reading qualifications. The earlier exact exploratory graph searches, finite spectral probes and two-hub special-family certificates are not inputs to LQ1--LQ27. No numerical evidence is needed for this proof.
