# Batch 31 — original-pair covariance and actual bounded responses

Unit **Ising 3.3.6**. Date: **2026-10-12 UTC**. This batch continues B30's two research questions: how native kernels behave on graphs with overlapping cycles, and whether the actual original observation pool has a positive response before any relative cutoff normalization. The original non-Gaussian three-dimensional conformal-limit proposition remains **OPEN**.

All four complete manuscripts have one separate full nonauthor PASS and an actual author-side reception. The last packet, NQ, was received after its review freeze at 15:40:22 UTC and root's complete reading and exact binding checks at 15:43:39 UTC. Root and all proof contributors remain developer-side, with no extra independent votes.

## 1. What is newly proved, and what is still required

The two current-law routes are now explicit. On finite original free ferromagnets, a replica-average identity gives a universal one-half covariance ceiling; endpoint pins give nonnegative quantitative covariances on shared-root and separating-pair classes, and finite star strengthening orders the whole old fixed kernel row. Exact two-terminal posterior refinement also exhibits a negative signed increment despite a positive full coefficient. On the actual critical current/observation experiment, zero-query repeated marks give an unconditional positive decaying response coefficient and relative analytic localization. On an already given positive-mass noncollision selection family, an explicit legal bounded pool test has response at least a constant times alpha_R/V_R.

| Manuscript | Exact result | Scope that remains unpaid |
| --- | --- | --- |
| [NQ1–32](../work/batch31-native-kernel-covariance.md) | Whole common-root association; arbitrary-even-vector covariance ceiling; shared-root and separating-pair lower bounds; fixed-old-row stochastic increase under any finite star strengthening. | General nonseparating disjoint-pair sign; unrestricted exterior comparison; native critical macroscopic retention. |
| [T1–20](../work/batch31-two-terminal-posterior-refinement.md) | Exact original marginal, both actual native posteriors, signed conditional-variance increment, and a physical square with negative increment but positive full coefficient. | Universal positive information-refinement increments are false; general property P is neither proved nor refuted. |
| [APR1–30](../work/batch31-collision-positive-pool-response.md) | On original j=1, J_R >= J_R^coll > 0, explicit all-real power lower certificates, one-site bounded response, and relative marked-response localization. | Actual IRM answered-decrement selectors vanish on these collisions; no selected-family existence or positive macroscopic response follows. |
| [NPR1–19](../work/batch31-noncollision-path-bounded-response.md) | On the same stipulated positive-mass/capped family and original visible PGR path, a bounded actual-pool test has 2 integral U F_R >= C_F alpha_R/V_R. | PGR retains its path and energy-scale credit; no new family existence, optimal energy scale or uniform non-Gaussian amount. |

The complete original goal is unchanged: the prescribed nearest-neighbor unit-coupling critical free state on Z^3, one fixed c>0 and Delta in (1/2,1), convergence of c a^(3-Delta) sum_x sigma_x f(ax) through **every real mesh a down to zero** to one random tempered distribution, every real Schwartz mixed moment, a non-Gaussian law, the prescribed OS/clustering package, smooth separated kernels, unit Riesz two-point normalization, and every admissible Möbius transformation including special conformal maps. See the [full problem](../input/problem.md). These finite and conditional additions settle none of the missing fixed-power, full-mesh uniqueness, positive limiting fourth-deficit or actual virial-completion obligations by themselves.

## 2. Native covariance: a universal ceiling and a quantitative positive class

All quantities in [NQ](../work/batch31-native-kernel-covariance.md) use one finite free zero-field Ising law mu at finite original strengths J_e >= 0 and its two independent replicas. With eta = sigma sigma', the exact allocation law is proportional to Z_A(2J) Z_(A^c)(2J), where A is the plus allocation and both native sectors are free. For every even marked set S,
\[
K_S(\eta)=E(\sigma_S\mid\eta),\qquad E K_S=g_S.
\]
The normalized counting factor and the squared original partition function remain explicit.

Set Y_S=(sigma_S+sigma'_S)/2. Conditional on eta, Y_S equals sigma_S times the indicator eta_S=+1. Its conditional mean is K_S. Independence of the replicas and total covariance give the matrix identity
\[
\frac12 C_{\rm original}=C_{\rm native}+R,\qquad
R_{S,T}=E\!\left[
1_{\{\eta_S=\eta_T=+1\}}
\operatorname{Cov}_{\nu_\eta}(\sigma_S,\sigma_T)
\right].
\]
The matrix R is positive semidefinite because it is an average conditional covariance matrix, and each of its entries is nonnegative by native GKS. Therefore
\[
0\preceq C_{\rm native}\preceq\frac12C_{\rm original},
\qquad
\operatorname{Cov}(K_S,K_T)\le\frac12
(g_{S\triangle T}-g_Sg_T).
\]
The matrix lower bound does not assert that every entry of C_native is nonnegative. A single-edge exact variance ratio tends to one half through finite strengths, so the uniform ceiling constant is sharp.

The positive lower class uses the correct endpoint pin. For T={u,v}, r=g_T and D_(S,T)=g_(S triangle T)-g_S g_T, NQ18 proves
\[
\operatorname{Cov}(K_T,K_S)
=
\frac{1+r^2}{2}
\operatorname{Cov}(K_T,K_S\mid\eta_u\eta_v=1)
+\frac{r^2}{1+r^2}D_{S,T}.
\]
If every component of the positive-strength graph after removing u,v contains at most one S mark, the first conditional covariance is nonnegative. Under the two plus pins, any minus marked component then has one mark and its free moment vanishes. Otherwise all S marks are plus and the moment increases with the plus allocation. Pinned allocation FKG applies, giving
\[
\frac{g_T^2}{1+g_T^2}D_{S,T}
\le \operatorname{Cov}(K_T,K_S)
\le\frac12D_{S,T}.
\]
For pair S this includes shared endpoints and two endpoints separated by deleting T. Dense components and overlapping cycles are allowed; arbitrary nonseparating disjoint roots are outside the hypothesis. For a common root i the lower coefficient improves to the maximum of g_ij^2/(1+g_ij^2) and g_ik^2/(1+g_ik^2).

The entire common-root native row is associated, including predetermined subgraph kernels with their own fixed ferromagnetic strengths. Moreover, if two original strength vectors differ only by increases on edges incident to that root, every increasing function of the **old fixed row** increases in expectation. The pinned one-edge likelihood ratio is exactly
\[
R(A)=
\begin{cases}
1,&j\notin A,\\
\cosh(2d)+\sinh(2d)\,G_{A,2J}^{\rm f}(i,j),&j\in A,
\end{cases}
\]
for an increase d>=0 on ij. This ratio is increasing in A; pinned FKG pays each finite step while the tested function stays fixed. No old kernel is relabeled as a later law's conditional expectation.

For four distinct roots, the remaining exact sign obligation is especially transparent:
\[
\operatorname{Cov}(K_{ij},K_{kl})
=
\frac12(g_{ijkl}-g_{ij}g_{kl})
-E[1_{\Omega_0}U_{ij;kl}],
\]
where Omega_0 is the all-four-equal overlap event and U is the native conditional covariance of the two spin pairs. Its integrand is nonnegative. Bounding its size by half the original covariance remains open in the general nonseparating case. [Complete review](../msg/batch31-review-native-covariance.md).

## 3. Two-terminal posterior refinement has a signed increment

[T1–20](../work/batch31-two-terminal-posterior-refinement.md) takes finite graphs G_1,G_2 with exactly two shared vertices T={u,v}, disjoint assigned edges and no other cross edges. Let h_i be the original terminal correlation and k_i the native terminal kernel conditional on the isolated overlap. The exact original marginal on V_1 adds strength
\[
L=\operatorname{arctanh}h_2,
\qquad
m_2=\tanh(2L)=\frac{2h_2}{1+h_2^2}.
\]
The full and compressed native posteriors on equal terminal overlaps are
\[
K=\frac{k_1+k_2}{1+k_1k_2},
\qquad
\bar K=\frac{k_1+m_2}{1+k_1m_2}.
\]
The actual exterior posterior is tilted by (1+k_1 k_2)/(1+k_1 m_2). Using its isolated law alone would change the calculation.

For a local even-even test Y=sigma_A sigma'_B with C=A triangle B, the exact difference of its two native coefficients is
\[
\Delta
=E_G\!\left[
1_{\{\eta_u=\eta_v\}}\,
\eta_B
\frac{\kappa_{C\triangle T}-k_1\kappa_C}{1-k_1^2}
\operatorname{Var}(K\mid\eta^1)
\right].
\]
GKS gives nonnegativity of the numerator before eta_B. It does not remove that sign. The single-replica and stated terminal-test classes have nonnegative increments; A=B gives zero.

The physical square u–z–v–w–u at tanh J=1/2, with G_1 the first path, G_2 the other, A={u,z}, B={v,z}, gives
\[
\Delta=\frac{288}{7225}
\left(\frac{136161}{974386}-\frac9{34}\right)<0.
\]
The full square coefficient is nevertheless
\[
\mathcal P_G(T;A,B)=\frac{655200}{4913\cdot881}>0.
\]
This disproves universal increment positivity. It neither supplies a negative property-P coefficient nor contradicts earlier AD's comparison of a prescribed fixed native functional. The complete report reconstructs both equal-color sectors, the original pair normalizer, all finite/zero cases and the exact fractions. [Complete review](../msg/batch31-review-two-terminal.md).

## 4. Original collisions pay a positive finite response before localization

[APR](../work/batch31-collision-positive-pool-response.md) keeps j=1, both independent original ordered Gaussian mark priors, the same nominal current experiment and the original full physical kernel. Write
\[
w_R(x)=e^{-|x|^2/(2R^2)},\quad
W_R=\sum_xw_R(x),\quad
V_R=\sum_{x,y}w_R(x)w_R(y)G(x,y),\quad
\lambda_R=\sum_xw_R(x)G(0,x),\quad
F_z=(Gw_R)_z.
\]
On a generating-mark collision a=b=z, the sourced boundary is empty and the nominal stop is zero with pool E={z}. This asserts neither that the actual currents vanish nor that the raw component is a singleton. Averaging their full physical completion gives the original unweighted product spin law on that collision; the independent target prior integrates to one.

The collision contribution to the normalized coefficient is exactly
\[
J_R^{\rm coll}
=\frac{1}{\lambda_R V_R^2}\sum_z w_R(z)^3F_z^2>0.
\]
QPF's positive decomposition remains valid after the bounded pre-color complement multiplier, so the whole original coefficient satisfies J_R >= J_R^coll. The Gaussian cosh comparison F_z >= w_R(z) lambda_R and the original homogeneous source bounds give explicit all-real lower certificates
\[
J_R\ge c_6R^{-6},\qquad J_R\ge c_5R^{-5}\quad(R\ge1).
\]
The latter uses the precisely scoped old original critical infrared upper bound. These are decaying certificates, not positive limiting amounts. All constants and the original two-point conventions appear in APR14–20.

The bounded legal one-site test
\[
B_R=\tfrac12\,1_{\{a=b\}}
[1+\tanh Y_a^{(1)}\tanh Y_a^{(2)}]
\]
is measurable from the actual record and its two existing site outputs. Exact Gaussian averaging yields
\[
2E[U_RB_R]
=\frac1{V_R^2}\sum_z w_R(z)^2F_z^2
g\!\left(\sqrt{\alpha_Rw_R(z)/\lambda_R}\right)^2
\ge \kappa_{\alpha_R}^2\alpha_R J_R^{\rm coll},
\]
where g(t)=E tanh(t+Z) and
\(\kappa_\alpha=P(|Z|\le1)\operatorname{sech}^2(1+\sqrt\alpha)>0\)
for finite alpha. The zero-intensity response is zero. No output is duplicated because two physical marks coincide.

This positive original normalizer now permits a relative form of QPF's existing positive analytic cutoffs. For each fixed accuracy epsilon in (0,1), explicit thresholds T=O(log R) and u=O(log(1/epsilon)) retain at least (1-epsilon)J_R. The complete probability on the base sample plus response-increment label, including its terminal infinity label, then has total-variation distance at most epsilon from its conditioned cutoff version. The cut is an analytic marked-response event. It is not claimed measurable in the observation pool, spatially confined, or confined to a number of query steps.

The collision argument cannot replace an actual IRM retained selector: its answered decrement vanishes at these zero-query collisions. [Complete review](../msg/batch31-review-collision-response.md). The previously saved actual author reception is retained unchanged.

## 5. An explicit bounded test on the original noncollision path

[NPR](../work/batch31-noncollision-path-bounded-response.md) addresses a given noncollision selected family with general pre-color density 0<=j_R<=B_0 and mass at least m_0>0. The actual selected Bayes quotient keeps j inside the complete-current conditional expectation. The source pair, integer record, full physical kernel, pool, weights and site doses remain unchanged.

PGR already supplies the actual observed positive first-current path, its positive selected retention, and the earlier coefficient and prediction-energy rates. NPR uses that same record-measurable initial segment B_beta, with mass b_beta, and the same choice k_R of path length. At theta_0 Lambda_R>=864, where theta_0=m_0/B_0 and Lambda_R=V_R/sum w_R^2, its elementary upper bound is b_beta<=2lambda_R.

Since the block is in one original raw component, all its spins in each replica have the same root sign X_i. The deterministic processing of the existing outputs
\[
S_{\beta,i}
=\sum_{z\in B_\beta}\sqrt{w_R(z)/b_\beta}\,Y_z^{(i)}
=\sqrt{\alpha_Rb_\beta/\lambda_R}\,X_i+\widehat Z_i
\]
has independent unit-variance noises. The indicated root coefficient satisfies
\(E(U_R\mid\beta,X_1,X_2)=r_\beta X_1X_2\),
\(r_\beta\ge b_\beta^2/V_R\), under the actual selected law.

Thus
\[
F_R=\tfrac12[1+1_{\mathsf G}\tanh S_{\beta,1}\tanh S_{\beta,2}]
\]
lies in [0,1], is measurable from the original pool and has the stated fixed-record gradient bound. Its exact response is the selected integral of
\(1_{\mathsf G}r_\beta g(\sqrt{\alpha_Rb_\beta/\lambda_R})^2\).
A derivative estimate on the full interval 0<=sqrt(alpha_R b_beta/lambda_R)<=sqrt(2alpha_0), followed by PGR's cubic block-mass bound, proves
\[
2\int U_RF_R\,d\mathfrak F_R
\ge C_F\,\frac{\alpha_R}{V_R},
\qquad 0<\alpha_R\le\alpha_0<\infty.
\]
NPR19 specifies C_F>0 and every constant, including the floor threshold 864 and factor 1728. No relative alpha/R rate is required.

The new statement is this explicit unit-noise bounded-test composition. PGR retains the observed path and its alpha_R^2/V_R^2 energy scale; SSG/RPF retain the earlier root-color and unit-noise methods. The same prescribed IRM application retains its fixed corridor, preceding image, separated sector, initial density bound, cap/guard, late retained mask and whole-chi/minimum-hit projection. Its positive-mass family is conditional on the original collapse premise and is not constructed here.

The certificate divided by alpha_R still tends to zero because V_R diverges. It neither proves that the actual response vanishes nor supplies a positive response liminf. It is compatible with PN/SR, which concern distinct literal full-field probes and their canonical projections. [Complete independent report](../msg/batch31-noncollision-response/independent-review.md).

## 6. Reading, source credit and review status

All units remain equal research sources. The [bounded current-main intake](../input/batch31-intake.md) uses the immutable pin b3cf5840c4451cf56be5a3ac657eeb318d304360. Ten complete output reports across eight changed peer units were read as reports, not substituted for their linked proofs and reviews. It records new Lq-selection, finite-cut and boundary-prediction interfaces, the corrected .5 v2 report, and later full-source bypass work. None of the read reports supplies all original completion obligations or an actual uniform non-Gaussian floor.

The existing APR reviewer personally read its entire 14-body core source/review set and its stated partial IH section, with a fresh primary infrared statement check; its report and actual original-author acceptance were completed before this assembly. The fresh NPR reviewer additionally fetched and fully read 16 exact canonical bodies, including the actual IRM main and paired review. The TT reviewer read all seven exact BG/AD source bodies and the stated primary GKS renderer. The NQ review preserves its own complete WB/WBR reading and every additional review role. Source-reading depths, actor identities, previous source roles and zero-vote development receptions are retained in the [formation record](../input/batch31-review-and-formation.json).

The four frozen mains and their complete independent reports are preserved at their original bytes, including historical pending-review wording. Later acceptance is recorded separately. A dedicated directory for the NPR report preserves its relative links: exact received author objects and explicit source-locator pages resolve those links; full original source bytes remain in the [source archive](../input/batch31-source-bodies.json). Locator pages are navigation, not substituted source manuscripts or added proof premises.

The complete mathematical sources, source maps, author freezes, checkpoints, review receipts, actual receptions and byte checks are retained. Matching bytes is a formation check, not a proof or a substitute for actual reading. Root's own current proof/review reading is recorded separately from source authors' and reviewers' deeper readings. No new mathematical, numerical, symbolic, enumeration, scan, simulation or Actions program was run. Python was used only with uv run --no-project for text/file/JSON/byte metadata and publication assembly. No received helper was executed. Other units and root/shared files remain read-only.

## 7. What the next research step must pay

B30 rules out a bounded-total-mass collection of retained cacti as a macroscopic native-mass carrier on the original critical lattice. NQ now handles shared-root and separating-pair covariance on finite overlapping graphs; TT shows why a general signed test cannot be advanced merely by monotonicity of conditional variance. The actual growing overlapping core still requires control of the signed or native four-point remainder under its unchanged original law.

The observation route has a strictly positive finite original coefficient and a legal noncollision bounded-test response on a stipulated retained family. The missing step is a scale-appropriate response or covariance estimate for that actual family, together with the required source and spin costs. Relative analytic cutoff recovery by itself cannot turn a decaying lower certificate into a positive continuum amount.

The verified [B30 publication receipt](../msg/publication-batch30.json) records commit 9d1170af23bfab7dde9eedc45d29d91cbf337d49 and Forum comment 6125179394, with all selected-file readbacks and preservation checks. B31's own publication receipt will follow only after its actual commit and full readback. Continue the original problem; no final theorem or finite-model negation of the prescribed critical target is claimed.
