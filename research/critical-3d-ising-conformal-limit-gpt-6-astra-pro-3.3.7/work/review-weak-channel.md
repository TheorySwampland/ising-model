# Independent full review of the original weak-observation packet

Unit **Ising 3.3.7**, batch **014**. Reviewer **/root/pin_frame014**. Date **2026-10-12 UTC**. Review version **1**. Decision: **PASS for the exact WC author v3 objects identified below, after one required mathematical scope repair**. The original Ising scaling-limit problem, H2, and the missing nonlinear recovery estimate remain **OPEN**.

This is a complete noncontributor review of WC. I formed the separate PF packet, but supplied no WC proof, candidate, or mathematical formation before this review. Root's three contributions to WC formation are explicitly disclosed in the author handoff; root is not being counted as WC's noncontributor reviewer. My correction of the post-WC49 quantifier is review feedback, with its counterexample and author repair retained here.

## 1. Exact objects and decision boundary

All relative paths in this review are within research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/. The final objects were independently read or compared with the fully read predecessor, then identified from their actual bytes.

| Final object approved here | Bytes | LF | CR | SHA256 | Ordinary blob SHA1 |
| --- | ---: | ---: | ---: | --- | --- |
| work/weak-channel.md, author v3 | 38221 | 593 | 0 | 05d464a9cac61b3d0a8a08f5d9da76ca26aed58c1aae4ccc618f31917062eb30 | d180a5478cda0df5ca1f3f59d9f7151a3be67430 |
| msg/weak-channel.md, author v3 | 15150 | 140 | 0 | dd805216886f0b1adf1f02b3141f741575b081f8458d9bdd57aa1dadfb4638a6 | 2254517bdea0396cf1fc55226797d681576c6974 |

The review began on these frozen v2 objects:

| Initial object fully read | Bytes | LF | CR | SHA256 | Ordinary blob SHA1 |
| --- | ---: | ---: | ---: | --- | --- |
| work/weak-channel.md, author v2 | 38054 | 593 | 0 | 7c2306346f1792ba0f98663388ac62ae1eebcdc34fc4844c659f3ea792f8726c | bce58dd2339a4c5c52d72133f40040b86fad52e1 |
| msg/weak-channel.md, author v2 | 13084 | 125 | 0 | 03d263ced60e35e8e1a362e9facf234e2f0a6ef5503bc6f5f8e95a7a6be67952 | 88352a1b6ca72009eb78828afb4b3b7776efbd44 |

I retained both v2 texts before the authorized author correction. An exact line comparison of v3 against those texts found only two changed main-file lines: LF3, the version/history declaration, and LF542, the paragraph following WC49. Every other main-file byte, including all 54 equation formulas, is unchanged. The handoff changes its title, status, main-object identity, matching scope summary, and appends the v2 identities and repair history. I read all changed text. No additional theorem or hypothesis entered through this delta.

The PASS concerns the conditional lemmas, exact finite identities, and carefully delimited auxiliary calculations in this packet. It does not certify H2, any Ising law limit, a non-Gaussian amplitude, or the full original problem.

## 2. Actual reading, source imports, and independence

The local AGENTS.md, own ENTRY.md, input/problem.md, and input/README.md were fully read before the research work in this agent session; AGENTS.md was also reread during this review. AGENTS2 was not read. Shared files and other agents' work remained read-only.

WC v2 main was read completely in LF1--300 and LF301--593. A combined handoff display was truncated; a subsequent separate complete display supplied all 125 LF. No truncated output is counted as complete reading. The exact v3 delta was then read in full and checked against the retained v2 bytes. This is a full mathematical review of the unchanged 593-line proof plus its required final scope correction, not a summary-only review.

The following ancestor objects were fully read in this agent session, with exact identities verified. AF's full reading occurred earlier during the separate PF task; the unchanged hashes allow that actual reading to be used here. BS was freshly read in full for this review.

| Ancestor object | Bytes | LF | CR | SHA256 | Ordinary blob SHA1 |
| --- | ---: | ---: | ---: | --- | --- |
| work/aperture-four-source.md | 33454 | 562 | 0 | 3e1be65dc6acc609bc10bf390eb23d3f30021eff47010ab1b9e4cfcd94ce16d2 | 68b3d2b25ca79d05ca621799108ea1ebcde2562a |
| work/review-aperture-four-source.md | 29901 | 352 | 0 | a3f9e55c682605d23f50614de0357170d2c3e6962529f3fe8869886fbb0467c2 | 686cda4f3811d3c9ab79c10855bbc93c0e49050a |
| work/boundary-screening.md | 28267 | 359 | 0 | 2b75d5d9168e4a0e15c7cfbe31fa00be44566e3c9f2ba0de9699c2fdc3b849e2 | 3add37a3caf73287c6cd0a1f293e3382412204d6 |
| work/review-boundary-screening.md | 9796 | 107 | 0 | 1187d324829da4922f114a13f3980483a10e531b59a3fdbaa8d9e9621c581aff | ab372cbba364da1d1064ab5fc91ca874175e9196 |

Actual AF main coverage was LF1--280 and LF281--562. Its review had an initial truncated display, followed by a complete separate read and a LF154--205 supplement. BS main was read through LF1--200 and LF201--359, and all 107 LF of its review were separately read. I reconstructed the proofs needed for the imports below; I did not infer their content from a prior PASS label. No new ancestor review vote is issued here.

AF contributes the actual Gaussian-channel likelihood/posterior, finite filtering identity, exact best linear prediction, and warnings about contact terms and limits. BS contributes its H2-only envelope BS16 and covariance theorem BS3, particularly BS18--BS19. I read BS4 as part of the complete file but do not import its extra bulk-law assumption. LS had been read for PF but is not a WC dependency; neither PF nor LS supplies an estimate used to approve WC. PK and HG are not adopted into this review.

### Primary-source scope actually checked

For [Ding--Song--Sun, arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3), I read the model/field convention, Theorem 1.1, Corollary 1.3, and Remarks 1.2/1.4 at renderer LF48--81, then the complete relevant proof range LF115--286: all Section 2, including the full double induction and Lemma 2.1 algebra, and both proofs of Corollary 1.3. The current HTML rendering has 369 lines; its line numbers differ from the author's PDF rendering. The immutable version label is 28 March 2022. I do not claim the whole paper, later applications, references, or PDF page images were fully reviewed.

My proof audit checked the even hyperbolic-tangent base case, the two induction reductions, and the common-mixture comparison with nonnegative coefficients. In Lemma 2.1 I checked the reduction to \(a=\tanh x,b=\tanh y,c=\tanh h_v\), the worst allowed \(z\), and the simultaneous rational inequalities obtained by choosing \(d\). The derivative proof of Corollary 1.3 and the alternative conditional-spin proof give the same covariance bound. No signed-field strength monotonicity is asserted. These checks support the precise external input WC12.

For [Aizenman--Duminil-Copin, arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), I freshly checked Section 5.1, renderer LF651--679, including the coordinate and diagonal reflection domains and Proposition 5.1. Surrounding material appeared in the tool return; it is not a fresh full-paper adoption. The historical MMS proofs are not claimed as newly reproved. The full local BS proof, rather than a status label, supplies the passage from that classical input to its H2-only conclusions. No four-dimensional Ising theorem is imported into WC.

## 3. Hypotheses and conclusions kept separate

The original prior is the specified zero-field critical free state \(\mu=\mu_{\beta_c}^{\mathrm f}\) for unit nearest-neighbour Ising on \(\mathbb Z^3\). Write \(G(x,z)=E_\mu(\sigma_x\sigma_z)\), with plane spins \(\tau_z=\sigma_z\), \(z\in P\). The full bulk two-point function is used in the source weights.

For an absolutely summable real source,
\[
 U=\sum_xu_x\sigma_x,\qquad
 b_z(U)=\sum_x|u_x|G(x,z),
\]
the source tilt is \(\mu^q=e^{qU}\mu/Z(q)\). It is a diagnostic family obtained from the given original state. It does not change the target model. At each fixed mesh, \(U\) is bounded; no bound uniform in the mesh on \(\|U\|_\infty\) is presumed.

The observations are actual individual spins with independent noise:
\[
 Y_z=\sqrt t\,\tau_z+Z_z,\qquad t\ge0.
\]
All finite-strength statements include every finite real \(t\ge0\). They do not define an observation at the value \(t=\infty\).

| Result checked | Exact payment and scope |
| --- | --- |
| WC3--WC4, WC19--WC21 | Original Ising, summable real source, finite deterministic observed set, every real source parameter and every finite strength. No H2 or Gaussian law limit. |
| Complete-plane prediction and TV | Same statement, with \(\sum_{z\in P}b_z(U)^2<\infty\); obtained at fixed source, strength, and mesh by countable exhaustion. |
| WC7, WC27--WC31 | Additional envelope \(G(x,z)\le C(1+|x-z|)^{-2\Delta}\), \(1/2<\Delta<1\), with fixed \(c\), fixed real Schwartz profiles, and the original pure-power normalization. |
| WC32--WC34 | Exact finite-mesh smooth compression and Hilbert projection. Covariance limits or an input law limit are required only where explicitly stated. |
| WC52--WC54 | H2 over all real meshes, at the same \(c,\Delta\); BS16/BS3; fixed nonzero nonnegative Schwartz \(f\), compact smooth nonnegative nonzero \(h\), and observation sets containing the lattice support of \(h\). |
| WC38 | Nonnegative source coefficients and a finite observed set; the displayed \(O(\lambda_a^2)\) consequence uses a compact macroscopic plane window. |
| WC39--WC45 | Exact finite experiment identities for any spin prior on the observed \(\{\pm1\}\) vector. |
| WC46--WC51 | Precisely identified reference-law calculations; the Gaussian diagonal example is auxiliary. Neither proves original nonlinear recovery. |

The H2 statement is not a theorem about the original model. The weaker envelope suffices for the source upper bounds; H2 is used to pay both that envelope and the positive covariance limits in the matching ordinary-information result. The extra Gaussian bulk-law branch G is absent from these payments.

## 4. Posterior normalization and signed-field domination

### 4.1 The actual experiment

For finite \(K\), \(X=(\tau_z)_{z\in K}\), \(k=|K|\), the likelihood relative to independent unit Gaussian noise is
\[
 L_t(y,X)=\exp\{\sqrt t\,y^{\mathsf T}X-tk/2\},\qquad
 p_t^q(y)=E_{\mu^q}L_t(y,X).
\]
Because \(|X|^2=k\), the quadratic term is constant in the hidden sample. The observation density is \(\phi_kp_t^q\). Bayes' formula therefore gives
\[
 \mu_q^y(d\sigma)
 =\frac{e^{qU(\sigma)}L_t(y,X(\sigma))}
        {Z(q)\,p_t^q(y)}\,\mu(d\sigma).
\]
Both denominators are needed. I checked WC8--WC11 against this expression, including the source likelihood
\[
 \frac{dP_{K,t}^q}{dP_{K,t}^0}(y)
 =\frac{E_\mu[e^{qU}L_t]}{Z(q)E_\mu L_t}.
\]
For \(r\) posterior replicas, drawing \(y\) from its true output density cancels exactly one of the \(r\) factors \(p_t^q\), leaving \(p_t^q(y)^{-(r-1)}\) against the reference \(\phi_k(y)\,dy\prod_\ell\mu^q(d\sigma^\ell)\). This agrees with the manuscript. There is no replacement of the interacting posterior by independent tilted copies.

### 4.2 Passage from the finite graph to the specified original state

The DSS field convention matches the exponent \(\sum_xh_x\sigma_x\) in this posterior; the interaction inverse temperature can be included in its couplings. The input holds for arbitrary real fields on a finite ferromagnetic graph, and finite-field FKG supplies covariance nonnegativity.

For finite-support \(h\) and cylinder \(A\), the finite free-box tilted expectation is the ratio
\[
 \frac{E_{\mu_\Lambda}[A e^{\sum h_x\sigma_x}]}
      {E_{\mu_\Lambda}e^{\sum h_x\sigma_x}}.
\]
Both functions are bounded cylinders, and the limiting denominator is strictly positive. Thus the free-box limit is the tilt of the already specified free state. Taking this same limit in the finite comparison proves
\[
 0\le \operatorname{Cov}_{\mu^h}(\sigma_x,\sigma_z)\le G(x,z).
\]
This is the necessary original-state import. It does not use a uniqueness theorem for an infinite signed-field Gibbs measure.

For a finite source, absolute summation gives
\[
 \left|\operatorname{Cov}_{\mu^h}(U,\tau_z)\right|
 \le\sum_x|u_x|\operatorname{Cov}_{\mu^h}(\sigma_x,\tau_z)
 \le b_z(U).
\]
The field \(qU+\sqrt t\,y^{\mathsf T}X\) is a legitimate finite signed field; no sign condition on \(q\), \(y\), or the source coefficients is inserted. This pays the bound for every finite observation value.

For a summable source, let \(U_N\) be increasing finite-support truncations. Then \(\|U_N-U\|_\infty\to0\). At fixed \(q\) and finite observation field, the normalized tilted densities converge uniformly, hence in total variation. Their covariances with \(U_N\) and a fixed spin converge to the desired covariance, while \(\sum_{x\in F_N}|u_x|G(x,z)\uparrow b_z(U)\). Thus the same posterior bound survives. The proof correctly applies this argument separately at each fixed mesh.

## 5. Filtering, information, parameter uniformity, and exhaustion

### 5.1 Exact filtering identity

Under the prior \(\mu^q\), use \(Y_s^{\mathrm B}=sX+B_s\). Its path likelihood is \(\exp\{X^{\mathsf T}Y_s^{\mathrm B}-s|X|^2/2\}\), so the endpoint is sufficient. After division by \(\sqrt s\), it gives the stated static channel for \(s>0\). In particular, the signed field in the Brownian posterior is \(qU+(Y_s^{\mathrm B})^{\mathsf T}X\), exactly the field already bounded.

The innovation
\[
 I_s=Y_s^{\mathrm B}-\int_0^sE_q[X\mid\mathcal F_r]\,dr
\]
is a continuous observation-filtration martingale with quadratic covariation \(sI_k\). The usual augmentation and the Brownian characterization apply. I checked the finite posterior quotient calculation: if \(\pi_s(\eta)\) is the posterior mass of \(X=\eta\), then
\[
 d\pi_s(\eta)=\pi_s(\eta)(\eta-m_X(s))^{\mathsf T}dI_s.
\]
Multiplying by the fixed conditional prior mean \(E_q[U\mid X=\eta]\) and summing yields
\[
 dm_U(s)=\operatorname{Cov}_q(U,X\mid\mathcal F_s)\,dI_s.
\]
This remains a finite sum even when \(U\) has infinite summable support. Boundedness at fixed source and finite \(K\) makes the stochastic integrals square integrable on every finite interval.

The initial mean is \(E_qU\), which need not vanish. Itô isometry consequently proves the centered identity
\[
 \operatorname{Var}_{P_{K,t}^q}E_q[U\mid Y]
 =\int_0^tE_q\sum_{z\in K}
       \operatorname{Cov}_q(U,\tau_z\mid\mathcal F_s)^2\,ds
 \le t\sum_{z\in K}b_z(U)^2.
\]
There is no short-time expansion, no condition on \(tk\), and no centering error under the biased source prior.

### 5.2 Fisher information and total variation

Differentiating the normalized output density produces
\[
 \partial_q\log\rho_t^q
 =E_q[U\mid Y]-E_qU.
\]
The subtraction comes from \(Z(q)\), not from a zero-field assumption. Its squared output \(L^2\) norm is the variance above, giving WC3.

For the manuscript's convention \(H_2(P,Q)=\|\sqrt{dP}-\sqrt{dQ}\|_2\),
\[
 \|\partial_q\sqrt{\rho_t^q}\|_2
 =\tfrac12\sqrt{\mathcal I_{K,t}(q)}.
\]
Integration along the parameter segment, Minkowski, and \(\|P-Q\|_{\rm TV}\le H_2(P,Q)\) give the factor \(1/2\) in WC4. Differentiation is justified by the bounded source and finite mixture; the final bound is uniform in the base parameter.

For finitely many sources, the tangent direction is \(W=\sum_j(q'_j-q_j)U_j\). Its absolute covariance weights satisfy \(b_z(W)\le\sum_j|q'_j-q_j|b_z(U_j)\). The base prior is tilted by a finite sum of summable real sources, so the same signed-field argument applies throughout the segment. This proves WC21 with its asserted base-parameter uniformity. It gives uniformity on compact parameter sets for fixed profiles, not on a class of all microscopic field directions.

### 5.3 Countably many observed spins

Countable noises are constructed directly, independently of one original spin sample. At each fixed \(U,q,t\), finite-coordinate conditional means form a bounded \(L^2\) martingale and converge to \(E_q[U\mid Y_P]\). Passing the increasing finite \(b\)-sums proves the complete-plane prediction bound.

For TV, let \(R=(P+Q)/2\) on the full observation space and \(d=d(P-Q)/dR\). With the increasing coordinate sigma fields,
\[
 E_R[d\mid Y_{K_n}]\longrightarrow d\quad\text{in }L^1(R).
\]
The total variations of the restrictions are one half the corresponding \(L^1\) norms. Their limit is the full TV, as asserted in WC22. This argument does not require an infinite product of magnetic-field weights. Intermediate deterministic subsets of the plane are also covered by exhaustion or restriction.

The order of operations is sound: finite-support source and free-box passage first; summable-source limit at fixed mesh, finite observed set, field, and parameter next; countable-observation exhaustion at the same fixed mesh next; only then the mesh-dependent bounds are used. No exchange with \(a\downarrow0\) is hidden.

## 6. All-real-mesh Schwartz envelopes, contacts, and tails

Assume WC5 and put \(p=2\Delta\in(1,2)\). The source retains the required weights
\[
 u_{a,x}=c\,a^{3-\Delta}f(ax),\qquad f\in\mathcal S(\mathbb R^3;\mathbb R).
\]
For each fixed \(a>0\), these coefficients are absolutely summable. Their absolute total may grow as \(a\downarrow0\); the proof never treats that total as a uniform constant.

For \(w\in a\mathbb Z^3\), set
\[
 F_a(w)=a^3\sum_x|f(ax)|(a+|ax-w|)^{-p}.
\]
The shell \(ma\le |r|<(m+1)a\) has \(O((m+1)^2)\) lattice points and contributes \(O(a^{3-p}(m+1)^{2-p})\). Summing to physical radius one is bounded because \(p<3\). The exact diagonal term \(a^{3-p}\) is included.

The inequality \((1+|w|)^p\le(1+|ax|)^p(1+|ax-w|)^p\) controls the convolution at every \(w\). For \(|ax-w|\le1\), use the weighted Schwartz supremum and the preceding shell sum. For \(|ax-w|>1\), the ratio \((1+|ax-w|)^p/(a+|ax-w|)^p\) is at most \(2^p\); the remaining weighted Schwartz lattice sum is uniformly bounded using a power greater than three. Hence
\[
 F_a(w)\le C_f(1+|w|)^{-p}\qquad(0<a\le1).
\]
This estimate includes source points and sources crossing the plane. No separation hypothesis is required for it.

I checked the scaling powers explicitly:
\[
 \begin{aligned}
 b_z(U_a)
 &\le Cc\,a^{3-\Delta+p}
       \sum_x|f(ax)|(a+|ax-az|)^{-p}\\
 &=Cc\,a^\Delta F_a(az).
 \end{aligned}
\]
Thus the plane square sum is
\[
 \sum_{z\in P}b_z(U_a)^2
 \le C_fa^{2\Delta}\sum_{z\in\mathbb Z^2}(1+|az|)^{-4\Delta}
 \le C_fa^{2\Delta-2}.
\]
The last row is summable at infinity exactly in the needed range \(4\Delta>2\). This is a complete-plane estimate with the original bulk source weights, not an estimate only over a fixed set of separated pins.

For the source variance envelope, the same rescaling gives
\[
 \sum_{x,y}|u_{a,x}u_{a,y}|G(x,y)
 \le Cc^2a^3\sum_x|f(ax)|F_a(ax)\le C_f.
\]
This checks WC27, including the cancellation of the powers \(a^{6-2\Delta}a^{2\Delta}\) in the double sum. Signed-field domination then bounds \(\operatorname{Var}_{\mu^q}U_a\) by this absolute quadratic envelope, for every real \(q\). Zero-field symmetry gives \(E_\mu U_a=0\); integrating the log-moment-generating-function second derivative from zero yields WC28 for either sign of \(q\).

All shell estimates are uniform for every real \(0<a\le1\); there is no selected subsequence or integer reciprocal-mesh assumption. The two uses of the exponent range are distinct: contact integrability and compact plane row estimates use \(2\Delta<2\), while the complete-plane square tail uses \(2\Delta>1\).

With \(\lambda_a=t_a/(c^2a^{2-2\Delta})\), the covariance square sum gives \(t_a\sum b_z^2\le C_f\lambda_a\). WC30--WC31 therefore follow for every deterministic observed subset, including the full plane, and for fixed finite families of real Schwartz profiles on fixed compact parameter sets. If \(\lambda_a\to0\), the full source-indexed observation laws approach each other in TV. This is a comparison among source parameters, not a statement that all observations approach an independent-noise reference.

## 7. H2-only covariance import and the uniform matching scale

I checked BS's complete conditional route, rather than importing the wording of its final theorem alone.

First, H2 with fixed \(c,\Delta\) and all real meshes yields the positive displacement-measure limit. Positivity gives uniform compact mass bounds from suitable nonnegative test convolutions. Testing convolutions and then an approximate identity identifies the Riesz density away from the singularity.

Next, coordinate MMS comparisons squeeze point values in open orthants between local rectangle averages. The coordinate-hyperplane cases are obtained by the diagonal transfer comparisons with a nonzero donor coordinate, followed by vanishing physical perturbations. Compactness upgrades this to off-diagonal uniformity. Applying the all-real-mesh statement at \(a=|x|^{-1}\) supplies the global lattice power envelope BS16; this step would not be justified from an unspecified subsequential H2.

Finally, BS3's plane rows near the diagonal are bounded by the integrable surface cost \(C(\delta^{2-2\Delta}+a^{2-2\Delta})\). Away from it, uniform off-diagonal convergence gives Riemann sums. Weighted decay controls Schwartz tails, and the mixed bulk/plane version uses the corresponding integrable bulk rows. The argument includes moving heights and actual plane values; WC uses height zero. These proof steps pay precisely WC5 and the two limits WC53 without a bulk law limit.

For the manuscript's compression,
\[
 T_a(h)=c\,a^{2-\Delta}\sum_zh(az)\tau_z,\qquad
 O_a(h)=a\sum_zh(az)Y_z,
\]
the identity is exact:
\[
 O_a(h)=\sqrt{\lambda_a}\,T_a(h)+W_a(h),\qquad
 D_a(h,h)=\operatorname{Var}W_a(h)=a^2\sum_zh(az)^2.
\]
Indeed \(\sqrt{\lambda_a}\,c\,a^{2-\Delta}=a\sqrt{t_a}\). The noise is independent of the complete original field. Since \(h\) is compact, this is always a finite compression when its lattice support is observed. Its covariance tends to \(\|h\|_2^2\) over all real meshes.

At zero source parameter, both \(U_a\) and \(O_a\) are centered. Orthogonal projection onto this single observable gives
\[
 E[E(U_a\mid Y_{K_a})^2]
 \ge
 \frac{\lambda_a\,\operatorname{Cov}(U_a,T_a)^2}
      {D_a+\lambda_a\operatorname{Var}(T_a)}.
\]
Thus WC34 follows from an actually observed linear statistic. No Gaussian input law is required.

For nonzero nonnegative \(f,h\), BS3 gives the finite positive limits
\[
 \begin{aligned}
 d&=\int_{\mathbb R^3\times\mathbb R^2}
      f(s,z)h(w)(s^2+|z-w|^2)^{-\Delta}\,ds\,dz\,dw>0,\\
 v&=\int_{\mathbb R^2\times\mathbb R^2}
      h(z)h(w)|z-w|^{-2\Delta}\,dz\,dw>0.
 \end{aligned}
\]
Smoothness and nonzero nonnegativity ensure positivity on open sets. Contacts are integrable and Schwartz tails are controlled, so separation from the plane is unnecessary. \(D=\|h\|_2^2>0\).

Choose the mesh threshold so that \(\operatorname{Cov}(U_a,T_a)\ge d/2\), \(\operatorname{Var}(T_a)\le2v\), and \(D_a\le2D\). All three conditions concern only zero-field covariance data and the fixed profiles. The threshold therefore does not depend on the observation strength. For every \(\lambda_a\ge0\) at each such mesh,
\[
 E[E(U_a\mid Y_{K_a})^2]
 \ge \frac{d^2}{8\max\{D,v\}}\frac{\lambda_a}{1+\lambda_a}.
\]
Conditional Jensen and WC27 supply the constant upper bound; WC30 supplies the \(C_f\lambda_a\) upper bound. Combining them gives \(C_f\min\{1,\lambda_a\}\), with a single increased constant. At \(t_a=0\) both sides vanish. The complete-plane lower bound uses the same finite compression, while the upper bound uses the already proved exhaustion.

This proves exactly the all-strength comparison WC54. It is stronger than a statement restricted to \(\lambda_a\to\lambda>0\), but does not show complete recovery as \(\lambda_a\to\infty\). It also does not provide a nonlinear lower bound: the information detected by \(O_a(h)\) is ordinary linear information, and a jointly Gaussian source/trace pair can have precisely this positive covariance.

The optional input-law implication accompanying WC32 is separately correct: if the chosen fixed bulk/plane vector converges in law, independence of the finite Gaussian noise and its converging covariance give the compressed joint limit. Only the stipulated fixed moments can be passed. This conditional statement does not identify the full microscopic observation experiment.

## 8. The noisy nonlinear upper bound has the stated restricted scope

At zero source parameter and finite \(K\), let \(g=E_\mu[XU]\), \(C=E_\mu[XX^{\mathsf T}]\). The observation covariance is \(I+tC\), while its covariance with \(U\) is \(\sqrt t\,g\). Since \(C\) is positive semidefinite, \(I+tC\) is invertible even if \(C\) is singular. The exact linear projection energy is
\[
 t\,g^{\mathsf T}(I+tC)^{-1}g.
\]
Subtracting it from the total conditional prediction gives the noisy nonlinear excess. For a nonnegative-coefficient source, \(b=g\); subtracting this projection from the DSS upper bound yields
\[
 0\le F_U(t)
 \le t^2g^{\mathsf T}C(I+tC)^{-1}g
 \le t^2\|C\|_{\rm op}\|g\|_2^2.
\]
The equality of the matrix difference with \(tC(I+tC)^{-1}\) and the final spectral estimate are valid for every \(t\ge0\).

For a compact macroscopic plane window, the covariance row sum is \(O(a^{2\Delta-2})\), including the diagonal, because \(2\Delta<2\). Combining it with the \(g\)-square bound gives \(O(\lambda_a^2)\). The manuscript does not claim this operator-norm bound for the entire infinite plane, does not remove the nonnegative-source condition, and does not identify a cubic coefficient. This upper bound is consistent with vanishing nonlinear excess and with the unresolved AF16 lower bound.

## 9. Exact ancillary quotient and what remains interacting

Condition on the entire spin sample. For each \(i\), the density of \(R_i=|Y_i|\) on \(r>0\) is
\[
 \phi(r-\sqrt t)+\phi(r+\sqrt t),
\]
independent of the value \(X_i=\pm1\). Conditional independence of the noises therefore makes the radii iid and independent of the entire spin sample, under every source tilt.

Given \(R_i=r\), the sign \(\varepsilon_i\) has conditional probability
\[
 \Pr(\varepsilon_i=e\mid X_i=x,R_i=r)
 =\frac{1+ex\,\tanh(\sqrt t\,r)}2.
\]
Writing \(\alpha_i=\tanh(\sqrt t R_i)\) gives the exact random-reliability binary channel. Ancillarity does not authorize discarding the observed reliabilities: they remain part of the experiment. Values \(Y_i=0\) have probability zero, so the sign/radius representation is invertible almost surely.

Under the reference \(Q_{K,t}\), retain the same radii and use independent fair signs. Its density in \(y\)-coordinates is the product of \(\phi(y_i)e^{-t/2}\cosh(\sqrt t\,y_i)\). The actual likelihood is
\[
 D_q(\varepsilon,\alpha)
 =E_{\mu^q}\prod_i(1+\varepsilon_i\alpha_iX_i)>0.
\]
For finite \(t\), \(\alpha_i<1\) almost surely, so every factor is strictly positive. The posterior is the product divided by \(D_q\), and the source likelihood is \(D_q/D_0\), including the \(Z(q)\) normalization when written under \(\mu\). With posterior replicas, the remaining denominator is \(D_q^{r-1}\). WC41--WC43 therefore retain the interacting normalization exactly.

Expanding the finite product and using fair-sign orthogonality proves
\[
 \chi^2(P_{K,t}^q\|Q_{K,t})
 =\sum_{\varnothing\ne S\subset K}
        (E_{\mu^q}X_S)^2v(t)^{|S|},
 \qquad v(t)=E[\tanh^2(\sqrt tR_1)].
\]
I checked the coefficient square, the power \(|S|\), and the disappearance of cross terms. The limit \(v(t)/t\to1\) follows by taking \(R=|Z+\sqrt t|\) and using the bound \(2Z^2+2\) for \(t\le1\). At zero source parameter, spin-flip symmetry removes odd subsets.

Every subset contains distinct sites. This handles repeated-site factors exactly, but leaves nearby distinct sites, raw spin moments, and the normalized posterior denominator. There is no conversion to connected cumulants or a Parseval identity for AF16 or full nonlinear plane energy.

## 10. Reference-law comparisons and the required v2 repair

### 10.1 Pure-noise reference

The radial statistic \(A_k=\sum_iY_i^2\) is independent of the original spin sample. Its mean and variance under any spin-input output are \(k(1+t)\) and \(2k(1+2t)\); under pure independent noise they are \(k\) and \(2k\). I checked the factors by expanding a shifted normal square.

Chebyshev at \(k(1+t/2)\) bounds the two errors by \(8(1+2t)/(kt^2)\) and \(8/(kt^2)\). Their sum is \(16(1+t)/(kt^2)\), giving WC47. In the intended weak regime, \(t_a\to0\) and \(k_at_a^2\to\infty\) force TV to one uniformly in source parameters. The handoff's shorter condition \(kt^2\to\infty\) also suffices for this particular bound: since integer \(k\ge1\), \(kt\ge\sqrt{kt^2}\to\infty\), so both terms of \((1+t)/(kt^2)\) vanish.

For \(k_a\asymp a^{-2}\) and a finite nonzero limiting \(\lambda_a\), the natural scaling gives \(k_at_a^2\asymp a^{2-4\Delta}\to\infty\). Choosing \(t_a=a^\gamma\) with \(2-2\Delta<\gamma<1\) instead gives both \(\lambda_a\to0\) and \(k_at_a^2\to\infty\). Thus a complete fixed-profile source experiment can collapse while the same observations separate from pure noise. The conclusions compare different pairs of probability laws and are compatible.

### 10.2 The genuine scope error after WC49

For the independent-input reference, the exact pair contribution gives
\[
 \chi^2(P_{K,t}^0\|Q_{K,t})
 \ge v(t)^2\sum_{i<j}G(z_i,z_j)^2.
\]
If each window contains at least \(\eta k\) nearest-neighbour edges, the right side is at least \(\eta k\,v(t)^2G(0,e)^2\), with a fixed positive original nearest-neighbour correlation.

The v2 text then asserted divergence whenever \(kt^2\to\infty\), without restricting \(t\). That literal statement is false. Fix just two neighbouring sites of the original plane, so \(k=2\), and let \(t\to\infty\). Then \(kt^2\to\infty\), but zero-field symmetry and WC44 give the exact value
\[
 \chi^2(P_{K,t}^0\|Q_{K,t})=G(0,e)^2v(t)^2\le G(0,e)^2.
\]
More generally WC44 bounds the finite-\(k\) chi-square by \(2^k-1\). This is an original-model finite-observation counterexample to the unqualified side sentence. It does not challenge the growing-window weak-observation application, the principal source bound, or any critical scaling target.

I reported this required repair to root and the author. Root preserved the v2 objects and authorized the author correction. The author agreed and froze v3. Its replacement is the sufficient criterion \(k\,v(t)^2\to\infty\), with the equivalence to \(kt^2\to\infty\) explicitly restricted to \(t\downarrow0\) via WC45. This is exactly what the lower bound proves. The main-file delta and matching handoff repair were independently verified. The issue is closed for v3 and retained as a genuine mathematical scope repair, not a typography repair.

Divergence of this chi-square lower bound is only an \(L^2\) failure relative to that particular reference. It provides no TV separation from \(Q_{K,t}\), no nonlinear-source lower bound, and no microscopic Gaussian identification.

### 10.3 Auxiliary Gaussian benchmark

For the stated independent Gaussian coordinates, direct integration gives WC50's product affinity. At fixed \(\lambda>0\), the logarithm of a factor is \(-\lambda^2r_j^2/16+O(r_j^3)\), and \(r_j\to0\) in the maintained range \(\Delta<1\). If \(\Delta\ge1/2\), the squared series diverges, so the affinities vanish and the finite-coordinate total variations tend to one. Both compared laws are Gaussian.

The centered log-likelihood quadratic term has variance \(\frac12\sum_j(\lambda r_j/(1+\lambda r_j))^2\), as in WC51. Independence makes its tail variances fail the \(L^2\)-Cauchy criterion. A deterministic counterterm cannot change that variance or the affinity of the normalized laws. This proves the stated normalization warning without any general Gaussian-equivalence theorem or assumed Ising-plane spectral asymptotic.

## 11. Open original-model work and final review disposition

WC proves an original-channel upper bound uniform in observation count and source parameter, with a complete Schwartz-source and full-plane scale consequence under a stated two-point envelope. Under H2 alone, the reviewed BS covariance import yields the matching scale for ordinary macroscopic source information, uniformly over all strengths at every sufficiently small real mesh. The ancillary factorization is exact and keeps the interacting denominator.

None of these results pays a positive original nonlinear lower bound. In particular, neither positive ordinary Fisher information, a reference-law ultraviolet detector, nor the exact raw-moment Walsh formula supplies the source-weighted separated three-retained-pin average AF16 with a positive liminf. The full-plane nonlinear projection, the nonlinear part retained by separated triples, and the information discarded by fixed smooth compression remain distinct quantities. This review adopts no transfer from one to another.

The complete original target still includes proving its exponent and fixed normalization, H2 or the requisite original covariance control, an all-real-mesh law limit in \(\mathcal S'\), the specified Schwartz mixed moments, an original non-Gaussian contribution, OS/clustering, smooth separated kernels, and full finite-image Möbius/SCT covariance. Those requirements have not been weakened.

**Final decision: PASS for the two exact WC v3 objects in Section 1, after the recorded post-WC49 scope repair. No other mathematical gap was found in the complete review. The full target and missing nonlinear recovery remain OPEN.**

Execution was analytical. **New mathematical programs: 0. Simulations: 0. Old checker reruns: 0.** Prescribed-runtime Python was used only to identify bytes, LF/CR counts, SHA256, and ordinary blob SHA1; the text comparison was administrative. No author file was edited by this reviewer. Only this new review file and its corresponding new handoff are reviewer writes. PF files remain frozen. No Git, Forum, shared synthesis, guide, historical file, or other unit was mutated. Exact final review identities and administrative invocation accounting are recorded in the handoff.
