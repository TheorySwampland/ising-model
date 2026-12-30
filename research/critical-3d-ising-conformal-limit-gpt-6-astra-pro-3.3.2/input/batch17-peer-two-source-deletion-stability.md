# Two-source deletion stability from fourth-cumulant Holder bounds

Ising 3.3.1. Research date: 2026-10-07. Read checkpoint: `62d02f30e66973ca54c4914bea6a494c4d6db4e5`. Original obligation investigated: O3. No original O1--O5 obligation is completed.

## Decision and scope

The previous annealed response manuscript proves positivity of the covariance loss after the ORIGINAL current-cluster averaging, but does not establish macroscopic trace capture. This continuation strengthens the positive-source response estimate and passes from second moments to actual deleted-model probe laws. It does not seek another unrestricted transport relaxation or a stronger likelihood moment. The main result bounds deletion of a cluster sampled with source u as observed by an arbitrary second nonnegative envelope v. Neither source has to dominate the other, overlap it, or stay in the same observation window.

There are two separate inputs and deductions. Ding--Song--Sun (DSS) Corollary 1.3 supplies positive semidefinite fourth-cumulant slices; three such slices imply a four-source Holder inequality. Finite current switching identifies its mixed contraction with the genuine free-deletion response. A source-dependent coupling of nested FK configurations and their signs turns that response into a squared Wasserstein bound with constant one. Both spin marginals remain their actual Gibbs laws; the upper spin field is independent of the sampled hole. The coupling may retain the hole record and can be used for signed probes chosen from that record, provided a deterministic nonnegative envelope is retained.

[Source record](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/input/sources/two-source-deletion-stability.json) | [Checker](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/checks/check_two_source_deletion_stability.py) | [Self-review](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/review-two-source-deletion-stability.md)

## 1. Fixed model and notation

Let H be any finite free zero-field pair Ising ferromagnet with finite nonnegative couplings K_e. Spins take values in {-1,1}. For a real coefficient vector a put M_a=sum_x a_x sigma_x, V_a=E_H M_a^2, and

\[
 \mathcal D(a,b,c,d)=-\kappa_4(M_a,M_b,M_c,M_d),\qquad
 d(a)=\mathcal D(a,a,a,a),\quad
 \delta_a=\frac{d(a)}{2V_a^2}\quad(a\ge0,\ a\ne0).
 \tag{1}
\]

For nonzero nonnegative a, V_a>0 and 0<=delta_a<=1 by finite Ising switching. All sources refer to this SAME H, not to separately normalized effective models. D is a symmetric multilinear form. Its coefficients on four nonnegative sources are nonnegative by the finite fourth-defect identity (Lebowitz/switching).

Let u,v be nonzero nonnegative sources. Under Q_u, draw an ORDERED pair a,b with probability u_a u_b G_H(a,b)/V_u, then independent currents with boundaries a triangle b and empty. Retain the complete positive-support component K of the marked a. A repeated pair still marks a. This is one sourced-plus-vacuum experiment, not the independent four-current intersection law. Given K, use the genuine free induced Ising graph H minus K, its original surviving couplings, and source coefficients restricted without retuning. Extend its spin field tau by zero on K. Define

\[
 \varepsilon_{u,v}
 =\mathbb E_{Q_u}\left[1-\frac{V_v^{(K)}}{V_v}\right],
 \quad
 V_v^{(S)}=\operatorname{Var}_{H\setminus S}
                  \left(\sum_{x\notin S}v_x\tau_x\right).
 \tag{2}
\]

## 2. Holder inequality on the nonnegative source cone

For any nonnegative a,b, the matrix T(a,b) with entries D(a,b,e_x,e_y) is positive semidefinite. Indeed, DSS states that each scalar connected covariance Cov_h(sigma_i,sigma_j) is maximal at h=0 for ALL signed fields h. Its Hessian there is the corresponding fourth-cumulant matrix. Negate this Hessian and sum with nonnegative coefficients a_i b_j. This is a zero-field Hessian argument, not a finite-field Loewner covariance claim. It also covers repeated fixed vertices.

**Theorem 1.** For a,b,c,d>=0,

\[
 \boxed{0\le\mathcal D(a,b,c,d)
 \le[d(a)d(b)d(c)d(d)]^{1/4}.}
 \tag{3}
\]

In particular

\[
 \boxed{\mathcal D(u,u,v,v)^2\le d(u)d(v).}
 \tag{4}
\]

**Proof.** First write A=d(u), B=D(u,u,u,v), C=D(u,u,v,v), D=D(u,v,v,v), E=d(v). Cauchy--Schwarz in T(u,u), T(u,v), T(v,v), respectively, gives

\[
 B^2\le AC,\qquad C^2\le BD,\qquad D^2\le CE.
 \tag{5}
\]

If C=0, (4) is immediate. Otherwise C^4<=B^2 D^2<=AC^2E, so cancellation gives (4). No strictly positive assumption on A or E is needed. Next apply Cauchy--Schwarz in T(c,c):

\[
 D(a,b,c,c)^2\le D(a,a,c,c)D(b,b,c,c)
                 \le d(c)\sqrt{d(a)d(b)}.
\]

Cauchy--Schwarz in T(a,b), followed by this bound for c and d, proves (3). All divisions were handled before cancellation. QED.

A consequence is the triangle inequality on the NONNEGATIVE cone,

\[
 d(u+v)^{1/4}\le d(u)^{1/4}+d(v)^{1/4},
 \tag{6}
\]

by expanding the four multilinear slots and applying (3) to each term. No extension to a norm on all signed sources is asserted. More generally, for arbitrary signed h_i, the coefficientwise Lebowitz signs give |D(h_1,h_2,h_3,h_4)|<=D(|h_1|,|h_2|,|h_3|,|h_4|), so (3) applies to these ABSOLUTE envelopes, not necessarily to d(h_i).

**Guard.** Slice positivity does not mean that [D(u_i,u_i,u_j,u_j)] is positive semidefinite as a matrix indexed by arbitrary positive sources. On one edge with tanh K=3/5, take u_1=e_0, u_2=e_1, u_3=e_0+e_1. Its quadratic form at (2,2,-1) is -32/25. Algebraically that combination of source squares is (e_0-e_1) squared, whose signed-source negative fourth cumulant is -32/25. The pairwise Holder bounds remain true. This prevents using a nonexistent full tensor positivity.

## 3. Exact reciprocity of real deletion and its uniform estimate

The first equality of ADC (A.7), together with (3.11), gives at fixed feasible source pair ab

\[
 G_H(x,y)-\mathbb E_{Q_{ab}}G_{H\setminus K}(x,y)
 =\frac{D(e_a,e_b,e_x,e_y)}{2G_H(a,b)}.
 \tag{7}
\]

The deleted correlation is zero whenever a query coordinate is deleted, also for x=y. Complete-component factorization forces both crossing counts to zero and sums all exterior vacuum currents. Zero-correlation source pairs have zero mixture mass; disconnected positive-coupling components or finite continuity handle all zero cases. Formula (7) is a finite source-switching identity, not a stochastic order for all current support events.

Multiply by u_a u_b G_H(a,b)/V_u, then by v_x v_y and sum. This proves the exact identity

\[
 \boxed{\varepsilon_{u,v}=\frac{D(u,u,v,v)}{2V_uV_v}
                          =\varepsilon_{v,u}.}
 \tag{8}
\]

GKS ensures that each loss in (2) is in [0,1]. Theorem 1 now gives

\[
 \boxed{0\le\varepsilon_{u,v}\le\sqrt{\delta_u\delta_v}
                                      \le\sqrt{\delta_u}.}
 \tag{9}
\]

This estimate uses v's OWN original variance V_v. It is uniform in both source locations, their support sizes and relative amplitudes. For v=u it is equality, epsilon_(u,u)=delta_u. This is stronger than merely knowing the annealed covariance loss is at most G. It is a positive-cone quadratic bound; it does not assert L_u<=sqrt(delta_u)G in Loewner order for arbitrary signed test vectors.

For an arbitrary measurable choice h(K) with |h_x(K)|<=v_x, coefficientwise GKS under each deterministic deletion implies

\[
 \left|\operatorname{Var}_H M_{h(K)}
       -\operatorname{Var}_{H\setminus K}M_{h(K)|H\setminus K}\right|
 \le V_v-V_v^{(K)}.
 \tag{10}
\]

Therefore its expected absolute value is at most V_v sqrt(delta_u delta_v). This limited adaptive statement uses a deterministic ENVELOPE and an absolute-value bound. It does not move an arbitrary K-dependent signed probe inside an annealed PSD inequality.

## 4. A finite deletion coupling with the exact envelope cost

**Lemma 2.** Fix a deterministic deleted set S and a nonnegative envelope v. There is a coupling of sigma with the ORIGINAL H spin law and tau with the free H minus S spin law, extended by zero, such that

\[
 \boxed{E\left[\left(\sum_xv_x(\sigma_x-\tau_x)\right)^2\right]
                         =V_v-V_v^{(S)}.}
 \tag{11}
\]

For the same coupling, every deterministic h with |h_x|<=v_x obeys

\[
 E\left[\left(\sum_xh_x(\sigma_x-\tau_x)\right)^2\right]
                         \le V_v-V_v^{(S)}.
 \tag{12}
\]

The coupling is chosen from v and S, not from h, so (12) holds simultaneously for every such h.

### 4.1 Nested FK geometry with both marginals correct

Set p_e=1-exp(-2K_e). Expanding exp(K_e sigma_x sigma_y)=exp(K_e)[(1-p_e)+p_e 1_(sigma_x=sigma_y)] shows that the bond law has weight 2^(number of components) times product p_e/(1-p_e) over open edges, with all isolated vertices retained. Given bonds, independent fair component signs give the original Ising law. This is the Edwards--Sokal representation; the elementary expansion specifies its normalization here.

Put zero bond parameter on all edges incident to S. Its spin law is the free H minus S law together with irrelevant isolated spins at S. A nested coupling omega' subset omega exists: in a FK single-edge heat-bath update the conditional open probability is p_e when the endpoints are already connected off that edge, and p_e/[p_e+2(1-p_e)] otherwise. This probability increases with the parameter and the other open edges. Run the two finite chains with the same updates and uniforms from ordered initial states. Finite-state convergence (or an invariant subsequential coupling) gives both correct FK marginals and preserves inclusion. Zero parameters are harmless frozen edges. Nothing relies on a changed Ising temperature or on an arbitrary current-edge FKG statement.

Each remaining lower cluster lies in one upper cluster. For an upper cluster C, write its total v mass as A, its remaining lower cluster masses as B_1,...,B_k, and its deleted v mass as B_0=A-sum_j B_j>=0. Ignore zero-mass children when selecting a sign. Give all remaining lower clusters independent fair signs xi_j. If A>0, select j with probability B_j/A and use xi_j as the upper sign; with remaining probability B_0/A use a fresh fair sign. If A=0 use a fresh fair sign. Make selections and new signs independently between upper clusters.

Conditional on both bond configurations, the upper signs are independent and fair, because different upper clusters use disjoint independent lower signs. The lower signs are still independent and fair. Hence BOTH spin marginals are correct. Assigning one common upper sign to every lower cluster would instead destroy the lower Ising law; it is not the construction above.

### 4.2 Exact cost and signed-envelope control

On C, the upper envelope variable is A zeta and the lower is sum B_j xi_j. The construction gives

\[
 E[\zeta\xi_j\mid\omega,\omega']=B_j/A,
\quad
 E[(A\zeta-\sum_jB_j\xi_j)^2\mid\omega,\omega']
                         =A^2-\sum_j B_j^2.
 \tag{13}
\]

Sum over upper clusters. Their signs are independent across clusters. The expected sums of squared cluster masses are V_v and V_v^(S), respectively, proving (11).

For (12), the CONDITIONAL covariance kernel of the error sigma-tau is entrywise nonnegative. Within the same upper cluster it is 2(1-B_i/A) for two sites in the same remaining child i; it is 1-(B_i+B_j)/A for different children; it is 1-B_i/A for one deleted site and a site in child i; and it is 1 for two deleted sites. Between different upper clusters it is zero. Each value is nonnegative. Consequently h^T C_error h<=v^T C_error v whenever |h|<=v. A=0 clusters have no allowed nonzero h. Averaging gives (12). The positivity concerns the coupling's ERROR covariance, not the generally indefinite deterministic matrix G-G^(S).

The same proof allows Hilbert-space coefficients z_x satisfying ||z_x||<=v_x: replace h_xh_y by <z_x,z_y> and bound it by v_xv_y. Thus (12) extends to the squared norm of sum_x z_x(sigma_x-tau_x).

## 5. Actual joint deleted-field stability

Sample K with its actual Q_u law, and for each K apply Lemma 2. The upper field conditional on K always has the H law, hence it is INDEPENDENT of K. The lower conditional field is the genuine free H minus K law. Therefore, with scalar envelope probes normalized by the ORIGINAL sqrt(V_v),

\[
 \boxed{W_2^2\left(\mathcal L_H(M_v/\sqrt{V_v}),
     \mathbb E_{Q_u}\mathcal L_{H\setminus K}(M_{v|H\setminus K}/\sqrt{V_v})\right)
      \le\varepsilon_{u,v}\le\sqrt{\delta_u\delta_v}.}
 \tag{14}
\]

W_2 denotes quadratic Wasserstein distance. The proof establishes a coupling, not merely a comparison of two variances. The envelope coupling also proves (14) for any signed h with |h|<=v, retaining sqrt(V_v) rather than replacing it by the potentially tiny sqrt(V_h). For r probes with |h_i|<=b_i v, the squared Euclidean vector cost is at most (sum_i b_i^2) sqrt(delta_u delta_v). An equivalent Hilbert version uses ||z_x||<=v_x and has constant one.

This joint coupling retains the actual hole record. A measurable signed probe rule depending on K remains covered if the same deterministic envelope bound holds for every possible record. No total-variation assertion for the entire spin field, and no arbitrary adaptive source-changing current law, follows.

For any fixed t, the characteristic-function difference for one envelope-normalized probe is at most |t| (delta_u delta_v)^(1/4). Finite mixed probe moments also converge whenever that product tends to zero: ordinary Ising Wick bounds make both envelope-normalized marginals uniformly sub-Gaussian (the deleted variance is no larger). In the coupling, write the difference of monomials as a telescoping sum and use Cauchy--Schwarz with its squared error bound and uniformly bounded fixed moments. For total degree k this gives C_k (delta_u delta_v)^(1/4) for fixed probe envelope constants. No Gaussian limit is asserted for the unchanged original probe itself.

### Sharpness and the distinction from total variation

For n independent equal-source spins, take u=v=(1,...,1). Then Q_u deletes one uniformly chosen site, epsilon=delta_u=delta_v=1/n. The normalized scalar laws are M_n/sqrt(n) and M_(n-1)/sqrt(n). Every point of the first support is at distance at least 1/sqrt(n) from the second. Dropping one spin attains that distance exactly, so

\[
 \boxed{W_2^2=1/n=\sqrt{\delta_u\delta_v},\qquad
         TV(\mathcal L(M_n),\mathcal L(M_{n-1}))=1.}
 \tag{15}
\]

The latter laws have opposite parity supports. Thus constant one in (14) is sharp, and full probability TV cannot replace W_2 even on a common-source small-defect sequence.

The exponent in the uniform bound using ONLY delta_u is sharp as well. Take k^3+1 independent spins, let u_0=k and u_i=1 at the other k^3 sites, and let v=e_0. Exactly,

\[
 \delta_u=\frac1{k(k+1)},\quad\delta_v=1,\quad
 Q_u(K=\{0\})=\frac1{k+1}=:p_k.
\]

The original v variable is a fair sign; after deletion it has law (1-p_k)Rad+p_k delta_0. Its squared W_2 distance from Rad is exactly p_k, so p_k/sqrt(delta_u)->1. No o(sqrt(delta_u)) bound on squared W_2 can hold for arbitrary nonnegative second probes. This is a finite independent-spin calibration, not a critical cubic source.

## 6. Fixed-lattice passage and the missing positive signal

All estimates above apply in every ACTUAL critical free outer box, with the box's own u,v variances. For fixed finite sources, fourth spin moments converge through free exhaustion, so (3), (8)'s spin expression and (9) pass directly to the prescribed infinite critical free state. In particular the bound is uniform over any subsequently chosen finite nonnegative probe v, with no assumption on its distance, relative support or variance ratio.

A concrete field-law formulation avoids asserting unexplained infinite-current convergence. Fix source scale N and finite u_N,v_N; exhaust genuine free boxes H_R. The left side of (14) uses the actual Q_(u_N,H_R)-averaged free-deleted scalar law in that same box, and the original finite V_(v_N,H_R). Its upper bound converges to sqrt(delta_(u_N,infinity) delta_(v_N,infinity)). Original finite-probe spin laws converge. Thus every weak subsequential limit of those deleted scalar laws obeys the same W_2 bound, by lower semicontinuity of transport cost; bounded finite-source variables give tightness. Equivalently, the limsup of the finite-box distance is bounded by the limiting expression. No uniqueness of the deleted-law limit is required.

Only AFTER that fixed-source statement may N grow. Consequently a hypothetical delta_(u_N,infinity)->0 forces all these second-envelope normalized deleted probe laws to approach their corresponding original laws at worst at rate delta_(u_N,infinity)^(1/4). For v_N=u_N the W_2 rate is sqrt(delta_(u_N,infinity)). This is a real law-level necessary condition on a small-defect branch, with the original critical state and normalizer retained. Neither delta_(u_N,infinity)->0 nor a conflicting positive response is proved.

An independently established W_2 gap gamma>0 for one of the actual deleted probe laws would imply gamma^4<=delta_u delta_v<=delta_u. This is a sufficient lower certificate only. The new result does not supply gamma. The boundary-area screen at the inspected remote head is compatible: it bounds small deterministic holes, whereas this note controls the full source-weighted random hole through its true mixed fourth contraction. No step infers positive contact from the microscopic trace, deterministic pinning response, or an arbitrary minimum-contact coupling.

## 7. Evidence and maintenance

The DSS and finite-current source statements were reopened at their primary locations. The preceding annealed-response batch was re-executed without changing its checker or expected report; its local source record remains credited rather than counted as independent review. The new proof is self-contained apart from those explicitly named primary results and ordinary finite GKS/Wick facts. Edwards--Sokal is cited for historical attribution, and both the expansion and monotone finite coupling needed here are derived above.

The new checker independently sums spin moments for selected nonnegative sources and separately reconstructs Q_u from the unchanged all-multiplicity integer-current oracle. It checks all-source Holder products without evaluating fourth roots, true mixed free-deletion identities, and the scalar sharpness laws. For small graph/deletion pairs it enumerates both FK laws, constructs an exact rational monotone coupling by flow, and enumerates the sign-selector rule. Both full spin marginals, the error kernel, the exact envelope cost and dominated signed costs are checked. Larger or infinite critical systems are not simulated.

Evidence is a complete derivation, self-review and exact finite calculation, not independent-agent, external-referee or formal certification. Only Ising 3.3.1 is writable. No peer proof is adopted without inspection. The ordinary Git attempt failed DNS; full-checkout consistency and central generated-view maintenance remain unrun, not replaced by a partial inventory. Publication and replay results are recorded after actual execution.
