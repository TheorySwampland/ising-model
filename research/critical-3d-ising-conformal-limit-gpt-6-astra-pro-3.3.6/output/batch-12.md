# Batch 12 — original-source cycles, exact elimination and reflected flux

Unit: **Ising 3.3.6**. Date: 2026-10-09, Asia/Shanghai. This batch continues the unchanged [full problem](../input/problem.md) and the frozen Defect starting point. **The prescribed non-Gaussian conformal scaling-limit proposition remains unresolved; no rigorous negation of that exact proposition is obtained.**

The new work consists of six complete mathematical manuscripts: an arbitrary unicyclic source budget, two articulation results, a positive forest-cover transfer with an actual critical obstruction, an actual-model reflected-flux equivalence and its explicit endpoint calibration. Three separately credited complete-source intakes update the available premises. In particular, the old general finite M4 gap is closed by adopting an existing Defect proof; that adoption is not claimed as a new theorem of this unit.

## 1. Common source and the two remaining quantitative requirements

In a finite free zero-field ferromagnetic Ising model let

\[
X=\sum_xw_x\sigma_x,\qquad w_x\ge0,\qquad
C=EX^2>0,\qquad F_i=E(X\sigma_i),
\]
\[
K=-\tfrac12\kappa_4(X),\qquad \delta=K/C^2,
c_{ij}=G_{ij}^2,\qquad s_i=F_i^2/C.
\tag{B12.1}
\]

The retained [VO theorem](../work/batch11-positive-linear-optimization.md) identifies the same optimized coefficient on each finite observation set:

\[
\mathcal O(c,s)
=\min_{z\ge s}z^Tc^{-1}z
=\max_{a\ge0,\ a^Tca\le1}(a^Ts)^2
=\sup_{D_ucD_u\preceq I}A(u),
\qquad A=\sum_i u_i^2s_i^2.
\tag{B12.2}
\]

For the two original independent replicas, q = sigma tau, the source functions remain

\[
m=E(X^2/C\mid q),\quad d=E(XX'/C\mid q),\quad
f=m+d,\quad g=m-d,
\quad\delta=Ed^2-\operatorname{Var}(m).
\tag{B12.3}
\]

The linear route asks for a lower comparison between the original delta and O on the relevant graph. The Gaussian observation route asks for a scale-independent, genuinely positive-time bound on the original even prediction variance, or its averaged source-Hessian square, in units of A. A nonvanishing spatial value of the optimized A is a separate requirement. The fixed power normalization, full-mesh limit and Möbius covariance do not follow from establishing only one of these quantitative inputs.

## 2. Existing finite clock proof closes the initial M4 gap

The complete [clock source audit](../msg/batch12-clock-source-audit.md) adopts the finite part of Defect's `signed-energy-product.md`, with the full original proof and review preserved in [the fixed archive](../input/batch12-peer-intake.json). The normalized four-state clock comparison gives, for finite pair-coupling fields J >= |L|,

\[
|U_{4,L}(x_1,x_2,x_3,x_4)|
\le -U_{4,J}(x_1,x_2,x_3,x_4).
\tag{B12.4}
\]

The proof includes repeated formal labels. In the ferromagnetic region it proves monotonicity of the unnormalized negative fourth Ursell function in every pair coupling, including a pair initially absent from the graph. The two-clock expansion retains the mixed partition function Z_J Z_L; it is not an unnormalized numerator argument.

Applying this existing result to the already reviewed decomposition L = P + R proves, in its finite and fixed critical-source scope,

\[
R\le0,\qquad
\|L\|_{\rm HS}^2\le2304 A,\qquad
V_m''''(0)\le2496 A.
\tag{B12.5}
\]

The normalized deficit K/C² is not asserted monotone when C changes. The fourth derivative in (B12.5) is at observation time zero; no uniform remainder or positive-time posterior estimate follows. The same initial-budget composition had already been reported by the Defect/QL and Ising 3.3.3 work. This batch corrects this unit's current frontier and credits that prior result, while preserving its older failed direct attempts as historical mathematical records.

A second complete intake reconstructs the peer [fixed-matching sixth inequality](../work/batch12-thermal-fixed-matching-intake.md). For a reference matching M_0 of six formal positions,

\[
0\le U_6\le\frac94
\sum_{M\cap M_0=\varnothing}\prod_{\{i,j\}\in M}G_{ij}.
\tag{B12.6}
\]

Choosing M_0 to pair the two source legs prevents a source-source factor from surviving in the eight matchings on the right. The associated original-source tensor estimates give the alternative bounds 6084 A and 6276 A. They are weaker than (B12.5) but explain a different cancellation missing from the failed six-root upper. Both the complete peer original and its review are [archived](../input/batch12-thermal-peer-fixed-matching.json). No new priority is claimed for (B12.4)–(B12.6).

## 3. A uniform source budget on arbitrary unicyclic graphs

The [UC manuscript](../work/batch12-linear-unicyclic-budget.md) proves

\[
\boxed{\mathcal O(c,s)\le32\delta}
\tag{B12.7}
\]

for every finite free zero-field ferromagnet whose positive-edge connected components have at most one cycle. Couplings may be heterogeneous; every vertex can carry the original nonnegative source; attached trees and any finite observer subset are allowed. Zero couplings, disconnected components and repeated source labels are included. The constant has no dependence on cycle length, attached-tree size or number of components.

The proof has two distinct ingredients. On a cycle, let A,B,C,D be the products of tanh couplings along the four consecutive arcs between four formal marked positions. Empty arcs have product one. The exact raw four-point kernel is

\[
-\frac12U_4
=\frac{AC(B^2+D^2)+BD(A^2+C^2)}{(1+ABCD)^2}.
\tag{B12.8}
\]

Its derivative in any one arc product is nonnegative; a displayed two-term numerator proves the sign even when formal positions coincide. Exact bridge factorization transports the result through every attached tree. Thus deleting a cycle edge does not increase the raw fourth source deficit. This part is proved directly and does not rely on the adopted general clock inequality.

For the two-point response, assign cycle edge length minus log(tanh J_e). Either a single edge has at least half the total length, or two edges can be selected at opposite positions of the resulting weighted circle. The corresponding two cut trees T_1,T_2 satisfy

\[
G_H(x,y)\le
\frac{G_{T_1}(x,y)+G_{T_2}(x,y)}{1+P},
\qquad P=\prod_{e\in\mathrm{cycle}}\tanh J_e.
\tag{B12.9}
\]

The cover holds at all vertices, including attached trees. The existing forest source estimate, Cauchy–Schwarz and the unchanged original C give the sharper connected constant 32/(1+P)^4. A final componentwise Cauchy–Schwarz sum gives (B12.7) without a component count.

At the fixed weak logistic strength theta = 1/6, every nonnegative variance-normalized linear statistic therefore has

\[
b_{1/6}^2\le\frac89\delta,
\qquad
\operatorname{Cov}(f,g\mid Y)\le-\frac19\delta.
\tag{B12.10}
\]

The optimal such statistic also satisfies

\[
\frac{121}{5184}\mathcal O
\le b_{1/6,\mathrm{opt}}^2
\le\frac1{36}\mathcal O.
\tag{B12.11}
\]

Thus a fixed-strength original-source observation is available on an unrestricted single cycle, beyond the earlier forest class. This proof does not establish the old theta = 1/3 constant, a converse O >= c delta on these graphs, or a comparison on the full critical cubic lattice. See the [complete UC review](../msg/batch12-linear-unicyclic-review.md).

## 4. Which forest reduction can extend, and where it necessarily fails

The [FC manuscript](../work/batch12-forest-cover-transfer.md) isolates a sufficient comparison hypothesis on an arbitrary finite graph H. Every comparison forest T_j has exactly the same vertices and original weights w, and couplings between zero and those of H. Suppose on the observation set

\[
F_H(i)^2\le\sum_j\eta_jF_{T_j}(i)^2,
\quad\eta_j\ge0,\quad B=\sum_j\eta_j<\infty.
\tag{B12.12}
\]

Then

\[
\boxed{\mathcal O_H\le2B^2\delta_H.}
\tag{B12.13}
\]

A linear cover F_H <= sum alpha_j F_Tj of total mass S implies (B12.12) with total mass B = S², and hence O_H <= 2 S^4 delta_H. Positive finite mixtures obey the same statement.

The proof uses only entrywise comparison against a nonnegative testing vector, the full-vertex forest inverse-energy estimate, and the newly adopted raw inequality K_T <= K_H. It divides by the original C_H only at the end. It does not assert a positive-semidefinite ordering of c_H − c_T or a comparison of differently normalized source deficits. A bounded B gives a fixed-strength logistic channel with source covariance at most −delta_H/2.

There is, however, a rigorous **actual critical obstruction** to this particular bounded-mass hypothesis. Put t = tanh(beta_c) < 1. Every ordinary free forest made solely from physical cubic-lattice nearest-neighbor edges, with each coupling <= beta_c, obeys

\[
G_T(x,y)\le t^{|x-y|_1},\qquad
\sum_yG_T(x,y)\le
L_\beta:=\left(\frac{1+t}{1-t}\right)^3.
\tag{B12.14}
\]

The same statement holds for its infinite free state. The lattice has only polynomially many physical sites at a given ambient distance; no abstract tree-volume assumption enters the sum.

For the original critical Gaussian weights w_R <= 1, every such forest response at the origin is at most L_beta, while the original response lambda_R is at least cR by the retained critical two-point bound and the infrared estimate. Therefore a cover even at the origin requires

\[
\boxed{S_R\ge\lambda_R/L_\beta\ge cR,
\qquad B_R\ge\lambda_R^2/L_\beta^2\ge cR^2.}
\tag{B12.15}
\]

Increasing the number of forests or randomizing a positive mixture cannot remove the total-mass requirement. The statement also has a finite-box version: fix R first, then take the outer free box large enough to recover half the original response. No joint outer-box rate is assumed.

This rules out a uniformly bounded positive cover by ordinary physical subforests. It does not refute O <= C delta on the actual model, and it does not cover hidden vertices, stronger effective couplings, signed combinations or a conditionally sampled forest law. The [complete FC review](../msg/batch12-forest-cover-review.md) independently reconstructs both the cover argument and its finite clock premise.

## 5. Articulation: an exact all-time reduction and a different failed induction

### Exact source elimination for every common observation

The [AP theorem](../work/batch12-thermal-articulation-reduction.md) retains a vertex set H containing every observer. Each unobserved connected component must meet H through at most one vertex. Both retained and removed graphs may have arbitrary cycles; several edges can lead to the same attachment and several branches can share an attachment.

Integrating a branch at a fixed attachment sign gives a sign-independent partition function. Its conditional first source moment is beta_B times that sign, and its conditional variance nu_B is constant. Hence the original retained spin marginal is unchanged, the pushed weights are nonnegative, and

\[
E(X\mid\sigma_H)=\widetilde X,\qquad
E(X^2\mid\sigma_H)=\nu+\widetilde X^2,
\quad C=\nu+\widetilde C.
\tag{B12.16}
\]

Let alpha = C_eff/C. If C_eff > 0, projecting the **original** allocation source to any output Y of a common kernel of q_H gives

\[
\boxed{m_Y=1-\alpha+\alpha\widetilde m_Y,
\qquad d_Y=\alpha\widetilde d_Y.}
\tag{B12.17}
\]

In particular, at every Gaussian observation field and every time t >= 0,

\[
V_m(t)=\alpha^2V_{\widetilde m}(t),\qquad
H_t^m=\alpha H_t^{\widetilde m},\qquad
A=\alpha^2\widetilde A,
\qquad M=\widetilde M.
\tag{B12.18}
\]

The same true partition function appears in both experiments. Consequently the normalized positive-time even-variance and Hessian-square estimates are exactly equivalent before and after the elimination. A source supported entirely in one removed branch and its attachment has effective source at one spin, so its even response is exactly constant at **all** times, although its odd response and A can be nonzero.

The zero-effective-source case is handled without division. A limited free-limit passage keeps H finite, the one-vertex geometry intact and the original source fixed and summable. The full critical cubic exterior of a nontrivial finite core does not satisfy this attachment hypothesis. Nothing here identifies an exponential X² tilt with an exponential effective-source tilt. See the [complete AP review](../msg/batch12-thermal-articulation-review.md).

### Fixed articulation subtraction cannot provide a uniform budget

The separate [AO manuscript](../work/batch12-linear-articulation-obstruction.md) joins two arbitrary finite blocks at one vertex v. Using the exact effective source of each block and the same full source response F_v, it proves

\[
K_H=K_{L,\mathrm{eff}}+K_{R,\mathrm{eff}}-F_v^4,
\]
\[
\mathcal E_H=
\mathcal E_{L,\mathrm{eff}}+
\mathcal E_{R,\mathrm{eff}}-F_v^4,
\qquad\mathcal E=p^Tc^{-1}p,\quad p_i=F_i^2.
\tag{B12.19}
\]

The source split at v is counted once, and both effective sources are independent of how that split is chosen. The precision identity is a direct Schur-complement identity and requires v in each observer set. It does not allow the separate obstacle minimizers to choose incompatible values at v.

The matching counterterms suggest controlling E − F_v^4 by K − F_v^4. This candidate, even with E replaced by its smaller obstacle optimum, is false. On a single edge of fixed 0 < t = tanh J < 1, take X = sigma_v + epsilon sigma_u. The source charge is explicitly positive, so the obstacle is inactive, and

\[
K-F_v^4=4t(1-t^2)\varepsilon^3+(1-t^4)\varepsilon^4,
\]
\[
\mathcal E-K=
\frac{4t^2(1-t^2)}{1+t^2}\varepsilon^2.
\tag{B12.20}
\]

Thus, with the same original variance everywhere,

\[
\frac{\mathcal O(c,s)-s_v^2}{\delta-s_v^2}
\sim\frac{t}{1+t^2}\varepsilon^{-1}\longrightarrow\infty,
\qquad
\frac{\mathcal O(c,s)}{\delta}\longrightarrow1.
\tag{B12.21}
\]

This excludes the specified anchored induction hypothesis while leaving the ordinary source budget untouched. It is independent of the all-time AP reduction and has its own [complete AO review](../msg/batch12-linear-articulation-review.md).

## 6. The actual spatial gap is a normalized reflected flux

Return now to the unchanged critical nearest-neighbor free state on the full cubic lattice. Let Lambda_n = [-n,n]^3 intersect Z³ and define

\[
\chi_\square(n)=\sum_{x\in\Lambda_n}G(x),\qquad
B_\square(n)=\sum_{x\in\Lambda_n}G(x)^2,
\quad\mathcal R_nx=(2n-x_1,x_2,x_3).
\]
\[
\mathcal F_n=
\sum_{\substack{x,y\in\Lambda_n\\y\sim x}}
[G(x)-G(\mathcal R_nx)]\,G(y-\mathcal R_ny).
\tag{B12.22}
\]

The sum contains ordered internal nearest-neighbor edges. Terms touching the reflection plane retain G(0) = 1; no positive-distance estimate is applied at zero.

The [RF theorem](../work/batch12-spatial-reflected-flux.md) proves for the actual critical model

\[
0\le\mathcal F_n
\le C\frac{\chi_\square(n)}{n^{3/2}}\sqrt{B_\square(n)}
\le CB_\square(n).
\tag{B12.23}
\]

It then proves equivalence of the following **unproved positive conditions**:

\[
\mathcal F_n\ge aB_\square(n)
\quad\hbox{for every sufficiently large integer }n;
\tag{B12.24}
\]
\[
B_E(R)\le C\frac{\chi_E(R)^2}{R^3}
\quad\hbox{for every real }R\ge1;
\tag{B12.25}
\]
\[
\frac{\chi_E(R)}{\chi_E(r)}
\ge c(R/r)^{3/2+\varepsilon}
\quad\hbox{for every }1\le r\le R,
\quad\varepsilon>0\hbox{ fixed}.
\tag{B12.26}
\]

The equivalence between the last two was proved in B11 HG. The new contribution is the actual native reflected functional and both implications involving it. The upper bound uses a positive quadratic spectral measure for q(j) + G((j,z)); it never assumes a positive measure for a general off-axis entry alone. Its converse combines an inner cube whose reflected mass is small with a far axial value forced by the assumed strict growth. Every relative scale and the finite initial range are retained.

Duminil-Copin–Panis [v2, Theorem 1.2](https://arxiv.org/html/2404.05700v2) gives F_n >= c at criticality for this exact functional. The completely read and reconstructed peer [bubble theorem](../input/batch12-spatial-peer-bubble.json) gives B(n) >= c log(2+n). The missing lower bound is therefore a bubble-sized contribution, not a larger fixed numerical constant. The [complete RF review](../msg/batch12-spatial-reflected-flux-review.md) binds the new equivalence.

### An explicit calibration preserves the listed positivity inputs

The [SC manuscript](../work/batch12-spatial-spectral-endpoint.md) uses the normalized lattice covariance with Fourier density

\[
\widehat K(k)=Z^{-1}
\left[2\sum_{j=1}^3(1-\cos k_j)\right]^{-3/4}.
\tag{B12.27}
\]

The construction itself is standard; the manuscript supplies the full proofs needed to calibrate the exact functional (B12.22). It verifies finite strict positive definiteness, entrywise positivity, coordinate site and bond reflection positivity, real MMS comparison, the specified Fourier monotonicities and infrared bounds. The resulting orders are

\[
K(x)=A_0|x|^{-3/2}+O(|x|^{-7/2}),\quad
\chi_K(R)\asymp R^{3/2},\quad
B_K(R)\asymp\log(2+R),\quad
\mathcal F_n(K)\asymp1.
\tag{B12.28}
\]

In particular F_n(K)/B_K(n) tends to zero. Taking signs of the corresponding Gaussian field gives a separate bounded spin law with covariance S(x) = (2/pi) arcsin K(x). The proof verifies full finite-pattern support, association and reflection positivity for the spin law, with the same susceptibility, bubble and reflected-flux orders. The exact Fourier monotonicities are asserted for K only; the sign field is only given its proved infrared bound.

Neither auxiliary law is claimed to satisfy the nearest-neighbor Ising Gibbs specification, the full GKS hierarchy or current switching. The example proves insufficiency only of the expressly verified input list. It does not decide (B12.24) for the actual model and is not a counterexample to the original target. The [complete SC review](../msg/batch12-spatial-spectral-endpoint-review.md) separately covers the entire covariance and sign-field construction.

## 7. Review, reproducibility and next research question

Every new main manuscript is frozen separately and has its own complete nonparticipant review. The [direction and intake record](../msg/batch12-direction-and-intake.md) identifies developers, reviewers, shared earlier premises, exact source read scopes, failed lookups, the capped GitHub comparison correction and the decisions not to repeat earlier failed routes. The [linear](../msg/batch12-linear-development-note.md), [thermal](../msg/batch12-thermal-development-note.md) and [spatial](../msg/batch12-spatial-development-note.md) development notes preserve unused calculations and the boundaries of each result.

No numerical experiment or new mathematical checker was needed. The evidence is complete finite algebra, exact conditional expectations, spectral and real-space estimates, and independently reconstructed proofs. The immutable publication snapshot binds all proof and review hashes, full-source archive integrity, original instruction blobs and the preservation of unselected local work. Publication advances from a freshly verified main parent without force; a concurrent change requires a new parent and the same frozen contents.

The next substantive questions are now concrete:

1. Can the **original reflected-current geometry** supply a lower contribution of order B(n), with overlap and conditioning controlled? RF shows exactly how this would close the spatial input for the retained optimized observation route. The available endpoint constant and logarithmic bubble growth do not suffice.
2. Can the **actual normalized positive-time even response on multiply attached cores** be controlled by A? AP removes every admissible single-attachment branch without changing that ratio. The clock and fixed-matching intakes control initial tensors but do not control the random posterior at positive time.
3. Is there a **direct original-source obstacle/deficit comparison** for extensive cycles, using a mechanism beyond bounded positive physical-forest covers and fixed articulation subtraction? UC proves that one arbitrary cycle is manageable; FC and AO precisely delimit two attempted extensions. Any stronger effective model would need its exact source and normalizer transfer proved first.

The original pure-power exponent and normalization, full-mesh S′ convergence, all Schwartz mixed moments, positive macroscopic non-Gaussianity, the complete OS package, smooth normalized correlation kernels and full admissible Möbius covariance remain open. No finite graph, fractional covariance or sign-field calibration is substituted for that law. The [continuation checkpoint](continuation.md) carries these requirements forward.
