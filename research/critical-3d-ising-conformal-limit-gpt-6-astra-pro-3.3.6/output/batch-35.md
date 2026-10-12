# Batch 35 — Whole-pool prediction, its weak-dose matrix, and finite wheel compensation

Unit **Ising 3.3.6**. 2026-10-12 UTC. This batch continues the existing research directory. The original non-Gaussian three-dimensional critical Ising conformal-limit problem remains **OPEN**. It adopts three complete manuscripts at their stated scope, with one complete nonauthor review per manuscript and actual writing-author reception. NW has one required prose correction and a complete continuing review of its separate v2; its original v1 keeps its real revision-required verdict.

All three actual writing-author receptions and root receptions are complete. Historical pending statements in frozen proof objects remain unchanged; the later exact receptions determine their adopted status. NW retains its original required correction and separate complete accepted v2.

## 1. Original target and the step reached

The target is the prescribed unit-coupling nearest-neighbor model on Z3, in its infinite free zero-field state at beta_c. One must find a **fixed** c>0 and Delta in (1/2,1) such that c a^(3−Delta) sum_x sigma_x f(ax) converges, along **every real a down to zero**, to one law on S′. The target includes all real-Schwartz mixed moments, non-Gaussianity, the full specified OS and clustering package, smooth separated kernels, a unit Riesz two-point function, and all prescribed admissible Möbius transformations including special conformal transformations. The scale exponent, pure amplitude, full-mesh uniqueness and conformal closure are still unpaid.

B34 supplied an uncapped original fixed-corridor path response, a finite four-site compensation theorem and an uncapped one-block ceiling. The [verified B34 publication receipt](../msg/publication-batch34.json) records commit 39dfc663966fd0afafc4e4232f745e8105f0b69f, complete remote readbacks and the actual Forum comment. B35 addresses the larger original pool and compensation on a wheel with a four-terminal center.

| Accepted manuscript | What is paid | Main remaining boundary |
| --- | --- | --- |
| [JP1–22](../work/batch35-joint-pool/fixed-corridor-whole-pool-prediction.md) | Optimal entire-pool nonlinear prediction and every bounded-test upper bound, with uncapped j<=xi on the same fixed original corridor; visible weighted-pool tails. | No positive actual-family response, changing corridor or off-corridor uniformity. |
| [WD1–30](../work/batch35-whole-pool-weak-dose/actual-whole-pool-weak-dose-coefficient.md) | Actual hidden-j conditional matrix, weak-dose coefficients, explicit uniform polynomial errors, an original bounded quadratic sign test, scalar decomposition and four equivalent positive-liminf conditions. | No positive macroscopic matrix mass, vanishing scalar coefficient or positive orthogonal remainder. |
| [NW1–28, v2](../work/batch35-wheel-compensation/three-parameter-wheel-native-compensation.md) | Exact three-parameter five-site compensation, strictness and original-law transfer to the finite nine-vertex planar nearest-neighbor grid. | No arbitrary graph, exterior or infinite critical lattice statement. |

## 2. JP: prediction on the entire actual original pool

The experiment keeps the full Gaussian w_R(z)=exp(−|z|²/(2R²)), the original W_R,V_R,lambda_R and both ordered source priors. It retains source-plus-vacuum integer currents, repetitions, positive even counts, actual evolving residual sources and the ordinary completed record beta. The pool E_beta includes queried-zero endpoints. The fixed precolor density 0<=j_R<=xi_R may be hidden from beta; it cannot depend on later physical colors, signs or Gaussian noises.

For U=M_w^1 M_w^2/V_R, X_R=W_E/lambda_R and the original two-channel noisy pool observer, let mathscr E be the unnormalized squared-posterior energy and mathscr A=2 sup_{0<=F<=1}|integral UF| over that observer's bounded tests. The actual finite measure has mass m_R=E j_R<=3; zero mass is not normalized.

Let delta_R be the normalized Ising four-point deficit, upsilon_R the variance of rho=sum_C W_C²/V_R under the original vacuum complete colored-field law, and s_R=delta_R+upsilon_R in [0,1]. CMU has already paid, on exactly one unchanged original corridor U_D,
\[
 M_D(a,b,c)=\sup_{R\in\mathcal U_D}E[\xi_R^aX_R^b\rho_R^c]<\infty,
 \qquad 0\le a<2,\quad b,c\ge0\text{ separately fixed}.
\]
For fixed 0<kappa<1/2, take q=(1−kappa)^−1, a=2/kappa and K=M_D(q,2q,0)^(1/q). With LQE's credited cutoff constants, JP proves for every real R in that same corridor and every finite alpha>=0,
\[
 \mathscr E_{R,j}(\alpha)
 \le C_aK\alpha^2\Psi_a(s_R)^2
 \le C'_{D,\kappa}\alpha^2s_R^\kappa
       [1+\log(A_a/s_R)]^{2-\kappa}.
\]
The right side is zero at s_R=0. K occurs once: the actual joint mixed moment pays the cost directly. The generic posterior/cutoff proof remains LQE's result; JP pays its uncapped same-corridor application using CMU.

The two LQE upper information enlargements remain separate. The triangle inequality is applied to the original diagonal and off-diagonal projections before either enlargement is chosen. Their enlarged sigma-fields are never united or given to the observer. The complete target U is preserved. The colored-field marginal is used only after integrating hidden currents and is never treated as a current-space density with j or E inserted.

The original global physical flips give centering, hence
\[
 \mathscr A_{R,j}(\alpha)=\int|E_j[U\mid\mathcal O]|\,j\,d\overline P_R
 \le\sqrt{m_R\mathscr E_{R,j}(\alpha)}.
\]
The beta-visible gate G_L=1_{X_R<=L} gives exact unnormalized energy and absolute-response splittings. Every separately fixed n>0 has energy tail O_D,n(alpha² L^−n) and bounded-response tail O_D,n(alpha L^−n). A hidden density cap instead passes by domination of the true squared conditional quotient; its energy is not claimed monotone in the cap.

Thus s_R tending to zero forces both mathscr E/alpha² and mathscr A/alpha to zero for any supplied same-corridor family and positive finite strengths, even when those strengths vary. A positive scaled-response lower limit, with the other stated hypotheses, would force a positive colored-variance lower limit. JP supplies no such family or lower limit. [Complete review](../msg/batch35-joint-pool/independent-review.md); [actual author reception](../msg/batch35-joint-pool/author-review-acceptance.md).

## 3. WD: the actual matrix, uniform errors and a bounded observer

Put d_beta=E[j|beta] and dnu_j=d_beta dP^beta. The selected conditional physical law Q_beta integrates hidden currents and marks with their actual j weight. For z,t in E_beta,
\[
 C_{zt}(\beta)=\frac{E[jU\sigma_z^1\sigma_t^2\mid\beta]}{d_\beta},
 \qquad A_\beta(z,t)=\frac{\sqrt{w_zw_t}}{\lambda_R}C_{zt}(\beta),
\]
\[
 B_\beta(G)=(G^1)^\top A_\beta G^2,\qquad
 \mathcal H_{R,j}=\int\|A_\beta\|_{\rm HS}^2\,d\nu_j,\qquad
 \mathcal B_{R,j}=\int E_\gamma|B_\beta(G)|\,d\nu_j.
\]
Null-record versions are zero. The reference independent Gaussians define coefficients and are not extra observations. The matrix is a deterministic measurable conditional-law function of beta. It is not an unselected matrix multiplied by d_beta, and no entrywise sign is assumed.

For every fixed real R, fixed j and finite alpha>0, WD proves
\[
 \left|\frac{\mathscr E_{R,j}(\alpha)}{\alpha^2}-\mathcal H_{R,j}\right|
 \le12e\,\alpha E[jU^2X^3].
\]
The shared-first-sign bound pays the fixed-corridor uniform right side 36e M_D(1,3,2) alpha. The actual bounded test and signed response are
\[
 F_{\rm quad}(\beta,Y)=\frac{1+\operatorname{sgn}B_\beta(Y)}2,\qquad
 \mathscr R^{\rm quad}_{R,j}=2\int UF_{\rm quad}\,j\,d\overline P_R.
\]
They use only beta and the original pool coordinates; no efficient computation of the conditional matrix is asserted. On the same corridor,
\[
 \max\left\{
 \left|\frac{\mathscr A_{R,j}(\alpha)}{\alpha}-\mathcal B_{R,j}\right|,
 \left|\frac{\mathscr R^{\rm quad}_{R,j}(\alpha)}{\alpha}-\mathcal B_{R,j}\right|
 \right\}
 \le2\alpha E[j|U|X^2]\le2M_D(1,2,1)\alpha.
\]
The first inequality is valid at every fixed original R with its actual finite moment. A finite-strength signed response is not asserted positive when its error exceeds its leading term.

The actual global flips leave two fair independent phases in an upper enlargement, each at precision h=alpha X. Under the genuine selected Gaussian law the likelihood numerator has odd/odd Hermite degrees and leading alpha B; the denominator has even/even degrees. At h<=1, two explicit estimates each cost 6e alpha m_2 X³. At h>1, the two-phase upper bound replaces exponential estimates by a polynomial bound. Separately fixed polynomial moments are never promoted to an exponential pool moment.

The bilinear fourth-moment identity and the shared-sign eighth-moment inequality E_epsilon U^4<=105 rho^4 give
\[
 K_D=\max\{1,105M_D(1,4,4)\},\qquad
 \frac{\mathcal H^{3/2}}{3\sqrt{K_D}}
 \le\mathcal B\le\sqrt{m_R\mathcal H}\le\sqrt{3\mathcal H}.
\]
For a supplied same-corridor family and deterministic alpha_R down to zero, positive lower limits of mathcal H, mathscr E/alpha_R², mathscr A/alpha_R and the signed mathscr R^quad/alpha_R are equivalent. None is proved positive. Normalized versions require m_R>=m_0>0 and incur 1/m_0.

Countable observation approximations retain the full target, original currents, completion, hidden selector and normalizers. Positive L2-consistent likelihoods, actual conditional projection convergence and Hilbert–Schmidt tails pay the passage and the jointly measurable quadratic test. Hidden clipping uses domination; visible gates give exact splittings and all fixed polynomial mass tails. [Complete review](../msg/batch35-whole-pool-weak-dose/independent-review.md); [actual author reception](../msg/batch35-whole-pool-weak-dose/author-review-acceptance.md).

## 4. WD: the old scalar coefficient and its exact remainder

For W_E>0 let e_beta(z)=sqrt(w_z/W_E) and P_beta=e_beta tensor e_beta, with Hilbert–Schmidt norm one. CMU's positivity after the **complete original physical-kernel average** gives
\[
 k_\beta=\langle A_\beta,P_\beta\rangle_{\rm HS}
 =\frac{E[j\mathcal T_N/V_R\mid\beta]}{d_\beta\lambda_R W_E}\ge0,
 \qquad\mathcal J_R(j)=\int k_\beta\,d\nu_j.
\]
Root's author contribution WD26–28 proves, for m_R>0,
\[
 \mathcal H_{R,j}=\frac{\mathcal J_R(j)^2}{m_R}
 +\int\left(k_\beta-\frac{\mathcal J_R(j)}{m_R}\right)^2d\nu_j
 +\underbrace{\int\|A_\beta-k_\beta P_\beta\|_{\rm HS}^2d\nu_j}
              _{\mathcal H^\perp_{R,j}}.
\]
Null and empty-pool cases have the explicit zero conventions; J/m is not formed at zero mass. The orthogonal matrix need not have nonnegative entries. Full-kernel positivity is not fixed-field or entrywise C positivity. Quartic control pays
\[
 0\le\mathcal H-\mathcal H^\perp=\int k_\beta^2\,d\nu_j
 \le\mathcal J^{2/3}K_D^{1/3}.
\]
If J tends to zero in a supplied family, both the scalar mean square and its record variance vanish. A separately supplied positive H floor would then persist in H^perp. Neither premise is proved. UB suppresses only a certified small block's contribution; it supplies no upper bound for the other entries of the full matrix.

## 5. NW v2: five-site compensation and the finite planar grid

The center0 has native spoke strengths p on01,03 and q on02,04; the four rim edges have common native strength y. There are no diagonals13,24. All strengths are finite and nonnegative, and original strengths are their halves. Mark A={1,3}, B={2,4}. The credited NG identity C=lambda D+d c_++/4 and NQ entrywise ceiling C<=D/2 remain the exact interface. D is the original spin-moment covariance; d=1+m²+n²+k² and lambda=(m²+n²)/d.

Put u=1+cosh(2p), v=1+cosh(2q), H=3+cosh(4y),
\[
 F=\cosh(4y)(u-1)(v-1)
  +\sinh(4y)\sqrt{u(u-2)v(v-2)}+u+v-1,\qquad T=F+H+2u+2v.
\]
On the double-plus overlap-parity event the actual four orbit weights are F,H,2u,2v. Their native vectors are
\[
 (1-2v/F,1-2u/F),\quad(1-4/H,1-4/H),\quad(1-2/u,0),\quad(0,1-2/v).
\]
The original normalization is rho(E)=T/(64 Z_original²)=d/4. The proof retains the actual negative product-of-means term; no arbitrary mixture or allocation-FKG assertion replaces it. The graph forces F>=F_0=uvH/4. Writing Delta=F−F_0 gives the explicit certificate
\[
 B_*=\frac{(H-4)(u-2)(v-2)}2+\frac{(u+v)(H-4)^2}{H}
      +\Delta\left(2-\frac{32}{H^2}\right)\ge0,
\]
\[
 c_{++}\ge4B_*/T^2,\qquad
 \lambda D+dB_*/T^2\le C_{\rm wheel}\le D/2.
\]
The original half-strength trace also proves c_++>0 and C_wheel>0 exactly when y>0, including zero spokes. At y=0, D=0 and the full covariance is zero.

On {-1,0,1}²×{0}, retain the center and four side midpoints. The four corners are separate degree-two interiors. Original corner-leg strength r produces original effective edge kappa=atanh(tanh²r) and therefore native rim y=2kappa. Original marginalization occurs **before** native doubling. The genuine conditional tower and binary common GKS direction give a completely positive difference of the whole retained covariance matrices. Adding the four nested true marginal differences yields
\[
 \lambda D+dB_*/T^2\le C_{\rm wheel}\le C_{\rm grid}\le D/2,\qquad
 C_{\rm grid}>0\ \Longleftrightarrow\ r>0.
\]
This includes the uniform finite positive-strength grid, and is a nine-vertex twelve-edge planar graph. The four-terminal center is retained. The argument does not eliminate it by a three-terminal rule or make c_++ monotone under elimination. No exterior or infinite critical lattice is added.

### Required R1 and continuing whole review

The [original full v1](../work/batch35-wheel-compensation-v1/three-parameter-wheel-native-compensation.md) asserted that its four rows are not equally weighted throughout the domain. The [complete v1 review](../msg/batch35-wheel-compensation/independent-review-v1.md) required R1: at p=q=y=0, every scaled weight is4 and every probability is1/4. The [actual v1 author reception](../msg/batch35-wheel-compensation/author-reception-v1.md) accepts this objection; the [exact revision record](../msg/batch35-wheel-compensation/revision-record.json) retains the unique LF116 replacement. All formulas, proofs and other main bytes are unchanged; inverse replacement restores the full v1 SHA256.

The [complete continuing v2 review](../msg/batch35-wheel-compensation/independent-review-v2.md) covers the entire new main and confirms R1. The history has required total1, resolved1, remaining0 and zero proof repairs, with **one continuing nonauthor vote**. V1 is not relabelled zero-revision PASS. [Actual final author reception](../msg/batch35-wheel-compensation/author-review-acceptance.md).

## 6. Evidence and current-main intake

The [source map](../input/batch35-source-map.md), [exact object archive](../input/batch35-source-bodies.json) and [formation record](../input/batch35-review-and-formation.json) preserve complete original UTF8 bodies, original path aliases, full acquisition responses, frozen versions, individual source-reading depth, prefreeze history and actual reception order. Published mains/reviews retain their exact bytes; companion locators resolve original references without rewriting them.

Each manuscript has one complete nonauthor review and actual writing-author reception. Root and developing authors remain author side with zero additional votes. Root's complete main/review/reception readings and exact earlier source reuse are recorded individually. Source reviews, parent reports and checksums do not create extra reading or review votes. Large root JSON audits are full-data administrative checks, not manual whole readings of every guarded ancestor.

The [bounded peer intake](../input/batch35-peer-intake/intake-report.md) pins actual remote main at 4271625947f2e8aca103bbbc38ebed1f80bface7. It completely reads eight changed reports and the base unit README while preserving all fifteen research-entry identities. It adds zero full-proof adoptions. The reports retain their respective boundaries: local obstacle lower certificates; surrogate versus actual response; qualitative early-loss clocks; finite all-order root moments; expected intensity versus sample dimension; collapse of a specified parity-matching certificate; cross-temperature tails versus interior control; and near-core versus far-core costs. The later complete OM/AM59 reading is separate GRM work and does not backfill this earlier report-level intake.

Only this unit's existing research subtree is written. The commit uses the actual current parent root tree and selected own paths, then an expected-parent nonforce update. Other research units, root/shared entries and unselected own blobs remain unchanged. GitHub uses fresh plugin requests; no cache-clear capability was exposed or claimed used. The authorized Forum post follows its current README and is read back from the returned comment.

All mathematics is hand analytic. Python is restricted to self-written uv run --no-project text/file/JSON/byte/hash/link work. No mathematical, numerical, symbolic, enumeration, scan or simulation program, received helper, Actions, AGENTS2 contents or peer edit was used.

## 7. Next obligation

The unresolved whole-pool estimate is a positive liminf of H for the **same actual original family**, with its required nonvanishing mass. WD makes that sufficient for the original bounded quadratic observer and isolates scalar and orthogonal contributions; JP supplies the upper constraint. The old decaying path coefficient and certified one-block response do not pay it.

A separate GRM candidate develops the all-real complete-root passage, original-pool moment payment and fixed sublinear density powers. It has its own frozen packet and nonauthor review; it is not an adopted B35 theorem. The unrelated arbitrary-strength wheel checkpoint is also not promoted by its custody guard. Their complete proofs/reviews and any all-real weak-dose composition belong to subsequent natural batches.

A macroscopic non-Gaussian lower bound, fixed exponent, pure power amplitude, one full-real-mesh law and the complete OS/Möbius package remain to be proved. The original target remains **OPEN**.
