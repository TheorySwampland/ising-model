# Weighted thermal gradients, complete bond weakening, and a growing response window

**Source qualification.** The conclusions here that import CJN coupling monotonicity (7) are conditional on an unresolved proof input; (7) itself is not refuted. The instantaneous weighted response bound is repaired; integration using D4(K-theta h)<=D4(K) still needs CJN7. See the [source reassessment](reassessment-2026-10-04.md) and [current registry](../input/research-plan.json) (`WEAKENING_WINDOW`).

Research date: 2026-10-04. The previous finite-tilt theorem maintained a positive source-potential floor on a fixed interval and used exponential integrability for limiting energy/spin independence. The estimate here takes a different route: first control the weighted square sum of ALL bond responses, then integrate in coupling space. It removes the pointwise-potential and spin-row-sum premises for the resulting weakening stability, includes complete closure of selected bonds, and permits strengths growing at a specified rate. It neither proves a positive critical response nor improves the previous fixed-interval square-root rate under its stronger premises.

## 1. Finite model and dependencies

Let H be a finite simple graph with the free zero-field pair-ferromagnetic Ising law at finite K_e>=0. Fix a nonzero nonnegative source w, retain it under coupling changes, and put

\[
 M=\sum_iw_i\sigma_i,\quad V=E M^2>0,\quad D_4=3V^2-E M^4,\quad
 F_i=E(M\sigma_i),\quad Q_e=\operatorname{Cov}(M^2,\sigma_i\sigma_j),\quad e=\{i,j\}.
 \tag{1}
\]

Choose a set E_* of positive-coupling edges, let D contain all its endpoints, and define

\[
 C=(G_{ij}^2)_{i,j\in D},\quad B=\|C\|_{op},\quad A=\sum_{i\in D}F_i^4.
 \tag{2}
\]

The source may be outside D; some or all selected endpoint potentials can be zero. No source-potential denominator will be used. An empty selected set produces zero change and is treated separately.

The reused finite sparse-bond theorem, `sparse-bond-response.md`, states for every amplitude profile 0<=a_e<=K_e, with k=max_i sum_(e incident i) a_e and E_a=sum_(e=ij) a_e max(F_i^2,F_j^2) Q_e,

\[
 D_4\ge 2pE_a-16p^2k^2BA,\qquad0\le p\le1.                 \tag{3}
\]

Its nonnegative isolated-source term is discarded only for this corollary. The proof uses the actual sourced-plus-sourceless component law, two-visit bound, and the all-probability dilution argument. The prior note attributes that method to Liu--Panis--Slade, arXiv:2405.17353v2, Appendix B. Its source-localized free-graph version also uses Camia--Jiang--Newman (CJN), arXiv:2207.12247v2, Theorem 1 (7), to bound the mixed coupling Hessian. Both source records were rechecked; no high-dimensional torus limit is used here.

Finite GKS and the fourth-Ursell sign give 0<=Q_e<=2F_iF_j. CJN gives D_4(K')<=D_4(K) when 0<=K'<=K and w stays nonnegative. Entrywise GKS gives F(K')<=F(K), G(K')<=G(K). The operator comparison B(K')<=B(K) follows by testing entrywise nonnegative symmetric matrices on absolute vectors, not from a Loewner order on G-G'. The CJN theorem includes repeated source labels and is an attributed input, not independently proved by finite regression.

## 2. A replica envelope and the weighted square-response bound

Take two independent replicas. Set X_i=sigma_i sigma'_i, Y=M M', and r_i=F_i^2. The overlap vector is centered with covariance C, Var Y=V^2, and Cov(Y,X_i)=r_i. Thus

\[
 A^2=\operatorname{Cov}\left(Y,\sum_i r_iX_i\right)^2
 \le V^2r^TCr\le V^2BA.
\]

Dividing only when A>0 proves

\[
 \boxed{A\le BV^2.}                                      \tag{4}
\]

No inverse of C is required, so singular covariance matrices or vanishing selected potentials cause no problem. This is an elementary replica-regression fact, not a new critical estimate.

An endpoint-safe inversion of (3) is

\[
 E_a\le D_4+4k\sqrt{BAD_4}.                               \tag{5}
\]

Indeed, if E_a<=16k^2BA, the optimizing p gives E_a<=4k sqrt(BAD_4); if E_a>16k^2BA, p=1 gives D_4>E_a. Degenerate kA=0 implies E_a=0. Taking the sum of the two bounds as in (5) handles both optimizer locations.

Since Q_e<=2F_iF_j<=2max(F_i^2,F_j^2), one has sum_e a_eQ_e^2<=2E_a. Combining (4)--(5) gives the finite theorem

\[
 \boxed{\sum_{e\in E_*}a_eQ_e^2
 \le2D_4+8kBV\sqrt{D_4}.}                                \tag{6}
\]

All nonnegative amplitudes admissible in (3) are permitted. Equation (6) controls the collection of responses even when their endpoint potentials vanish or become small. For example, when a_e=a>0 on a selected degree-d graph,

\[
 \sum_{e\in E_*}Q_e^2\le {2D_4\over a}+8dBV\sqrt{D_4}.    \tag{7}
\]

The estimate does not prove a matching lower bound, and the fourth-root consequence below is not claimed optimal.

## 3. Complete finite weakening, with an integrable zero-coupling endpoint

Choose deterministic decreases h_e with 0<=h_e<=K_e, supported on E_*. Choose positive reference amplitudes a_e<=K_e on every changed edge, set a_e=0 off E_*, and define

\[
 \mathcal H(h,a)=\sum_{e\in E_*}{h_e^2\over a_e},\qquad
 k=\max_i\sum_{e\ni i}a_e.                               \tag{8}
\]

Zero h_e contributes zero; no positive h_e is divided by zero. The weights a_e are comparison amplitudes, not temperatures, source coefficients or electrical resistances. Let V^- be the variance at K-h with the SAME vertices and source. Then

\[
 \boxed{0\le L:=V-V^-\le
 \sqrt{\mathcal H(h,a)}\left[2\sqrt{2D_4}
                   +\sqrt{8kBV}\,D_4^{1/4}\right].}       \tag{9}
\]

The trivial upper bound L<=V can always be imposed too. Equation (9) includes h_e=K_e, i.e. complete bond closure. It does not remove the isolated source spins at those endpoints.

**Proof.** Use the actual straight coupling path K(theta)=K-theta h for 0<=theta<1. It satisfies K_e(theta)>=(1-theta)K_e. Apply (6) at that model with amplitudes (1-theta)a_e. Raw defect, V, and B are bounded above by their ORIGINAL values, so

\[
 \sum_e a_eQ_e(\theta)^2
 \le {2D_4\over1-\theta}+8kBV\sqrt{D_4}.                  \tag{10}
\]

Weighted Cauchy--Schwarz and the exact Gibbs derivative give

\[
 -{dV(\theta)\over d\theta}
 =\sum_eh_eQ_e(\theta)
 \le\sqrt{\mathcal H(h,a)}
       \sqrt{{2D_4\over1-\theta}+8kBV\sqrt{D_4}}.          \tag{11}
\]

Integrate. The bound sqrt(x+y)<=sqrt(x)+sqrt(y) and integral_0^1(1-theta)^(-1/2)dtheta=2 give (9). The finite spin partition sum is analytic up to zero couplings. The displayed singular majorant is integrable, so passing to theta=1 introduces no unproved limiting derivative exchange. D_4=0 gives Q=0 directly from (6); in a nonzero finite Ising source that case is only a limiting/degenerate convention. QED.

A slightly sharper certificate integrates (11) exactly. For x=2D_4>0 and y=8kBV sqrt(D_4)>0, replace the bracket in (9) by

\[
 \int_0^1\sqrt{x/(1-\theta)+y}\,d\theta
 =\sqrt{x+y}+{x\over\sqrt y}\operatorname{arsinh}\sqrt{y/x}. \tag{12}
\]

This follows by u=sqrt(1-theta); the simpler (9) is the stated acceptance bound in the checker. No use of (12) is needed for the asymptotic rate.

The result can be inverted without choosing a response derivative. If Hcal>0 and L>0, (9) implies

\[
 \boxed{D_4\ge\min\left\{
 {L^2\over32\mathcal H},\quad
 {L^4\over1024\mathcal H^2 k^2B^2V^2}\right\}.}           \tag{13}
\]

At least one of the two positive terms in (9) is at least L/2, which proves (13). In normalized units epsilon_4=D_4/V^2 and lambda=L/V, the same formula reads epsilon_4>=min{lambda^2/(32Hcal),lambda^4/(1024Hcal^2 k^2B^2)}. It is a valid finite-response witness, not a proof that a prescribed critical perturbation has lambda bounded below.

## 4. Uniformity over every induced remainder and signed probes

The bound (9), with ORIGINAL D_4,V,B and the full Hcal,k, also controls the incremental loss after first deleting an arbitrary vertex set S. To verify this, recompute the zero-field free model on H minus S, keep w on surviving vertices, and apply the theorem there. Its V_S and D_4,S are at most the original V,D_4 by GKS and CJN (the latter includes the isolated-source correction documented in `ursell-monotonicity-domain-control.md`). Pad its covariance by zero; then B_S<=B. Its retained amplitude and perturbation sets are subsets of E_*, so k_S<=k and Hcal_S<=Hcal. All right-hand factors in (9) are nonnegative and increasing. A zero remaining source gives zero incremental loss and requires no division by V_S.

For real signed coefficients |z_i|<=c w_i, entrywise GKS gives

\[
 |V_z-V_z^-|\le c^2L.                                    \tag{14}
\]

A signed variance can INCREASE under weakening; only the absolute-value comparison in (14) is asserted. The finite indexed Wick-deficit estimate, with absolute source coefficients and raw monotonicity at the second endpoint, gives

\[
 \boxed{|E_{K-h}e^{iuM_z}-E_Ke^{iuM_z}|
 \le {c^2u^2\over2}L+
       {c^4u^4D_4\over8}\exp(c^2Vu^2/2).}                \tag{15}
\]

This is the same two-endpoint finite Wick argument as in `weak-thermal-tilt-independence.md`, now with the endpoint-complete, potential-free L from (9). It follows by inserting Gaussians with the ACTUAL two variances and using the 1/16 one-endpoint Wick coefficient. It is valid for any u and handles a finite vector of dominated probes via a linear combination. No Gaussian scaling limit is required for the finite estimate.

There is also genuine law transport rather than only characteristic comparison. The previously constructed source-adapted FK coupling extends to arbitrary monotone weakening: nest the FK configurations; independently color lower clusters; within each upper cluster inherit a lower color with probability equal to its share of positive source mass. The conditional upper-source mean equals the lower source. Its error covariance is nonnegative, at most twice the original two-point function, and has exact positive-source cost L. Consequently, for any finite family |z^(j)|<=c_j w, ONE coupling gives

\[
 E\sum_j|M_{z^{(j)}}-M_{z^{(j)}}^-|^2\le L\sum_jc_j^2.    \tag{16}
\]

This reuses the source-specific construction in `thermal-curvature-kernel.md`, not a signed or vector martingale. The error covariance is distinct from G-G^-, which need not be PSD. Conditional on an externally selected S or weakening profile, the upper marginal is still the same original law. No statement about profiles generated from the sampled upper spins is made.

## 5. A polynomially growing weakening window with fewer premises

Consider finite outer free graphs in Z^3 with a nonnegative source at each scale and original V_N>0. Select at most C_E N^3 actual bonds of degree at most d_0 and coupling at least kappa>0. Let chi_N>0 remain FIXED during every change. Suppose only

\[
 B_N\le C_B m_N,\qquad m_N=\chi_N^2/N^3,\qquad
 \epsilon_{4,N}:=D_{4,N}/V_N^2\longrightarrow0.            \tag{17}
\]

A nonempty original endpoint set has B_N>=1, so (17) already bounds m_N below. These are explicit assumptions, not newly proved facts at every critical lattice scale. Neither min F_i>0 nor R_G<=C chi_N is required by this corollary; no positive lower source/bubble ratio is required either. In applications to a full field, the separate reference-source domination, field tightness and moment assumptions must still be supplied.

For ANY deterministic bounded nonnegative profile b_(N,e)<=b_*, allow a strength t_N depending on N and set h_(N,e)=t_N b_(N,e)/chi_N, subject only to h_(N,e)<=K_(N,e). Choose a_e=kappa on the selected bonds. Then k<=d_0 kappa and Hcal<=C_E b_*^2 t_N^2/(kappa m_N). Substitution in (9) proves

\[
 \boxed{0\le{V_N-V_N^-\over V_N}
 \le C t_N\left[\sqrt{\epsilon_{4,N}/m_N}
                       +\epsilon_{4,N}^{1/4}\right]
 \le C' t_N\epsilon_{4,N}^{1/4}.}                         \tag{18}
\]

The constants depend on C_E,C_B,d_0,kappa,b_* but NOT on the profile, t_N or a perturbed source-potential floor. The final inequality uses m_N>=1/C_B and epsilon_4<=2. Taking the minimum with one handles a large right side.

Therefore

\[
 t_N\epsilon_{4,N}^{1/4}\to0                              \tag{19}
\]

implies vanishing relative source loss, EVEN WHEN t_N->infinity. For example t_N=epsilon_4^(-1/8) gives an O(epsilon_4^(1/8)) loss whenever the coupling changes remain admissible. One can always also restrict t_N=o(chi_N) if chi_N->infinity. These t_N are multipliers of the local physical change 1/chi_N, not a temperature exponent or a macroscopic field dimension. No optimality of the exponent 1/4 is proved.

If the original normalized dominated probe fields have a subsequential law and bounded source variance, (15)--(16) give the SAME law and mixed moments after these N-dependent weakenings. Moment transfer follows from (16), Holder and uniform finite Ising pairing bounds. Field tightness in a stronger local topology requires the hypotheses below; it is not inferred from a finite list of probes.

For a prescribed family of nonnegative profiles, define a response threshold as the first admissible t at which (V_N-V_N(t))/V_N>=eta, where eta>0 is fixed. Equation (18) gives

\[
 t_{\mathrm{response},N}(\eta)\ge c\eta\epsilon_{4,N}^{-1/4}, \tag{20}
\]

whenever that threshold exists; if it does not exist use infinity. This is a necessary delay in a vanishing-defect sequence, not a new critical lower response estimate. Conversely, a fixed finite t with a uniformly positive relative loss would exclude the premises by (13) or (18).

The previous theorem gives O(sqrt(D_4)) on a fixed interval under stronger potential/row premises and proves energy/spin independence by uniform exponential integrability. It remains stronger at that fixed interval. The present statement has an O(D_4^(1/4)) bound under fewer premises and handles growing strengths directly, without claiming uniform integrability of exponentially growing Gibbs densities or independence at those growing tilts. Strengthening is NOT covered: the original raw defect need not dominate the strengthened model's defect.

## 6. Simultaneous source deletions and weakening

Assume now the reference source is w_(N,i)=(N^3 chi_N)^(-1/2)f(i/N) with one nonnegative smooth plateau f on the local observation region, and 0<v_-<=V_N<=v_+. Add the previously used cell-kernel envelope Ghat_N(x,y)<=K|x-y|^(a-3), with 3/2<a<2 including diagonal cells. These are extra conditions used ONLY for this field-transport corollary.

Choose an external random deleted set S_N, then an arbitrary bounded nonnegative thermal profile on its surviving bonds, and sample a FRESH Ising field on that weakened induced graph. By Section 4 and (18), its total original-normalized source loss is at most

\[
 E\ell_N(S_N)+C t_N\epsilon_{4,N}^{1/4}.                  \tag{21}
\]

The single source-adapted FK coupling from the original graph to this final graph has a nonnegative error covariance bounded by 2Ghat_N. Its double integral is bounded by the plateau times the source loss. The positive Bessel-kernel near/far argument of `random-deleted-field-transport.md` then yields

\[
 E\|\Phi_N-\Phi_N^{S_N,h_N}\|_{H^{-s}_{loc}}^2
 \le C\left[E\ell_N(S_N)+C t_N\epsilon_{4,N}^{1/4}\right]^\eta,
 \quad \eta={a+2s-3\over a},\quad {3-a\over2}<s<{3\over2}. \tag{22}
\]

Use fixed smooth cutoffs supported inside the source plateau to define the local norms. The fields are cell-smoothed, not atomic delta fields at s<=3/2. Equation (22) applies the deterministic coupling once to the final model; constants are not multiplied through each step. Its proof uses Jensen since 0<eta<1. The upper field is independent of the externally sampled history in its marginal, and the lower field is not one of the current-generating replicas.

For m_N unweighted successive source-current deletions, the proved mean-loss budget is E ell_N<=2m_N delta_N, delta_N=D_(4,N)/(2V_N^2). Thus (22) tends to zero when BOTH m_N delta_N->0 and t_N delta_N^(1/4)->0. The deletions and the profile may be dependent on their common external history. This does not control singular contact tests, boundary traces or the entire microscopic spin law.

## 7. A microscopic total-variation guard

A growing thermal interval does not imply that the corresponding Gibbs measures are close on the whole finite spin space. Take n independent dimers, all with tanh K=1/2, and let M=n^(-1/2)sum_(2n vertices) sigma_i. Then

\[
 V=3,\quad D_4=15/n,\quad B=5/4,\quad\delta=5/(6n).
\]

Set n=m^8, chi=sqrt(n)=m^4, and weaken every dimer edge by h_m=atanh(m^(-3)). Its multiplier t_m=chi h_m is asymptotic to m, while t_m epsilon_4^(1/4)->0. The new edge correlation drops by the exact amount

\[
 g_m={3m^{-3}\over4-2m^{-3}},\qquad
 (V-V^-)/V=2g_m/3\to0.                                  \tag{23}
\]

But the n bond products are independent in either model, with respective means differing by g_m and variances at most one. Classify by their empirical mean crossing the midpoint. Chebyshev under the two laws gives

\[
 \boxed{\|P_K-P_{K-h_m}\|_{TV}\ge1-{8\over n g_m^2}\to1.}\tag{24}
\]

Thus a source law may be asymptotically unchanged while the full microscopic experiments are asymptotically distinguishable. This is a disconnected finite family, not the critical cubic lattice or its smooth-source normalization. It shows why direct source/field transport is the correct conclusion and why the large exponential density cannot simply be declared uniformly integrable. It does not demonstrate sharpness of the fourth-root exponent.

## 8. Evidence and remaining obligation

The standalone checker directly enumerates spin laws, responses and all required induced domains. It verifies (4)--(7), complete and partial coupling changes, the original-normalized domain extension, the inverted finite-response bound and signed-probe characteristic comparisons. Coupling changes are represented by rational tanh endpoints. Actual atanh distances are upper-bounded rigorously in the positive comparison cost, never replaced in an equality. Radicals and transcendental test functions are enclosed by exact rational intervals; a LOWER bound on the theorem's right side is used for acceptance. The independent dimer family is checked by direct small products and exact all-size algebra.

The old sparse-bond checker is rerun from its original bytes to audit the reused computational input; its universal proof, CJN and finite Wick inequalities remain attributed dependencies. No independent-agent, proof-assistant or literature-wide novelty certification is claimed. The critical input still missing is a nonzero finite thermal response, or another positive-defect mechanism. The original non-Gaussian, pure-power, unique conformal-limit target is not established by the conditional window (18).
