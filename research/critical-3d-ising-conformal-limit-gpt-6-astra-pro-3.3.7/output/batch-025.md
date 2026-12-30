# Batch 025 — four source marks and the actual joint continuum limit

**Ising 3.3.7 / scientific report / 2026-10-12 UTC.** AMJ025 has received a complete new noncontributor review, PASS without required changes, followed by actual complete author reading and unreserved acceptance. This report covers that exact object, AMJ1–38 and its unnumbered proofs. It is a contributor's scientific summary, not another independent vote. The original problem remains **OPEN**. No administrative publication event is asserted here.

## 1. Original target, hypotheses and the advance

The [original problem](../input/problem.md) asks for one \(c>0\) and \(\Delta_\sigma\in(1/2,1)\) giving the original critical nearest-neighbor, unit-coupling, zero-field free Ising model a non-Gaussian limit of \(ca^{3-\Delta_\sigma}\sum_x f(ax)\sigma_x\) in \(\mathcal S'(\mathbb R^3)\), along all positive real meshes without subsequence extraction. Every finite mixed moment of real Schwartz tests must converge. The limiting Schwinger functions must satisfy the full stated scalar OS and clustering requirements, be smooth away from coincidences, have normalized Riesz two-point function, and obey the complete finite-image Möbius covariance law, including special conformal transformations. The exponent, normalization and whole conjunction remain unproved.

AMJ first proves an exact finite-source theorem in the original state without scaling hypotheses. Its continuum application fixes one \(c>0\), \(1/2<\Delta<3/4\) and one nonzero nonnegative \(f\in C_c^\infty(H)\), where \(H=\{u_1>0\}\), with reflection \(\theta(u_1,u_2,u_3)=(-u_1,u_2,u_3)\). Write \(K=\operatorname{supp}f\), \(d_0=\operatorname{dist}(K,\{u_1=0\})>0\), \(D_K=\operatorname{diam}K>0\), and assume **H2**:
\[
 \Phi_a(g)=ca^{3-\Delta}\sum_xg(ax)\sigma_x,\qquad
 \mu[\Phi_a(g)\Phi_a(h)]\longrightarrow
 Q(g,h)=\iint g(u)h(v)|u-v|^{-2\Delta}\,du\,dv
 \quad(g,h\in C_c^\infty(\mathbb R^3;\mathbb R)).
\]
The limit is along every positive real mesh. The additional **G** premise is finite-dimensional Schwartz spin-field convergence in law to the centered Gaussian field with covariance \(Q\). G is separate from H2. The exact theorem below gives a nonnegative scalar deficit \(\delta_a\); H2 plus \(\delta_a\to0\) already suffices for the new geometric consequences. H2+G is one fully paid sufficient route to that scalar condition, through a correct exponential uniform-integrability argument. Neither hypothesis is proved here.

The new conclusions concern the **actual simultaneous squared-source experiment**. They identify its four-mark moment limit and, for every actual joint subsequential marked law, construct a continuous intersection measure from a joint \((2,2)\) moment factorization. They do not assert full independence or unique marked laws. Two lattice/smoothing limit orders are shown to differ; a sufficiently slow deterministic simultaneous schedule exists, but no arbitrary schedule or rate is obtained.

## 2. Actual complete components, four marks and the exact TV bound

On upper lattice sites let \(q_x=(\sigma_x-\sigma_{\theta x})/2\) and \(r_x=(\sigma_x+\sigma_{\theta x})/2\). Use the actual physical folded FK law \(\mathbb B\) supplied by FSC/FCS and MIO. Conditional on its actual membership set, the two canonical free sectors and their fair component colors reconstruct the original state. All active components are finite almost surely for that actual law. With \(P=\{x_1=0\}\), the t graph has exponent couplings \(2\beta_c\) on HH/HP edges and \(\beta_c\) on once-counted PP edges; its plane vertices carry no upper source weight. No arbitrary hidden-domain uniqueness or new unconditioned physical replica is substituted.

Fix a finite nonnegative upper source \(w\) with at least two positive sites. Define
\[
 Q_w=\sum_xw_xq_x,\quad R_w=\sum_xw_xr_x,\quad
 z_q=\mu Q_w^2>0,\quad z_t=\mu R_w^2>0,\quad
 N=z_qz_t,\quad Z=\mu(Q_w^2R_w^2)>0.
\]
To prove \(Z>0\), prescribe one positive source pair disagreeing with q sign plus and all remaining source pairs agreeing with r sign plus. The original finite-energy property gives this fixed finite cylinder positive probability, with \(Q_w,R_w>0\). This is not a bound uniform in growing source support. A one-positive-site source has \(Z=0\) and is excluded from simultaneous normalization.

For complete active q/t components \(C,T\), let \(W_C=\sum_{x\in C}w_x\), \(W_T=\sum_{x\in T}w_x\), with complete-component events \(E_C^q,E_T^t\). The actual and comparison laws are
\[
 \Pi_w^{\rm act}(C,T)
 =\frac{W_C^2W_T^2\mathbb B(E_C^q\cap E_T^t)}Z,\qquad
 \Pi_w^{\rm ind}=\pi_{q,w}\otimes\pi_{t,w},\qquad
 \pi_{\alpha,w}(C)=\frac{W_C^2\mathbb B(E_C^\alpha)}{z_\alpha}.
\]
Conditional fair colors identify \(Z=E_{\mathbb B}(M_qM_t)\), where \(M_\alpha\) is the sum of squared component source weights, so the actual law has mass one. The events for all unspecified components need not be disjoint. Its actual q marginal retains \(W_C^2E[\mathbf1_{E_C^q}M_t]/Z\), and its t marginal the corresponding \(M_q\). They are not canceled into the singly marked priors.

Apply the same Markov observation to both experiments: sample two ordered independent marks from \(w_x\mathbf1_C(x)/W_C\) and two from \(w_u\mathbf1_T(u)/W_T\). Repetitions are allowed. The four denominators cancel the two squared weights. A fixed connected active pair lies in one complete finite component, and original fair coloring gives the joint connection probability. Thus the observed measures are \(\alpha=A/Z\), \(\beta=B/N\), where
\[
 A(x,y,u,v)=w_xw_yw_uw_v\,\mu(q_xq_yr_ur_v),\qquad
 B(x,y,u,v)=w_xw_yw_uw_v\,K_q(x,y)K_t(u,v),
\]
with \(K_q(x,y)=\mu(q_xq_y)\), \(K_t(u,v)=\mu(r_ur_v)\). Within-sector repeated marks retain activity. A cross-sector collision makes the actual mixed term zero. Summing gives \(\sum A=Z\), \(\sum B=N\), with no factorial or ordering correction. Fixed-source infinite-state identification uses MIO's complete cylinder/normalizer passage and countable finite-atom truncation before varying the mesh.

FPO6 proves, including every repeated-label case,
\[
 0\le\mu(q_xq_yr_ur_v)\le K_q(x,y)K_t(u,v).
\]
In a finite symmetric free box, CC gives an FKG actual membership law; the conditional positive q pair increases with the disagreement domain, while the t pair decreases. Opposite-monotonicity FKG gives the inequality, and fixed four-spin cylinder convergence passes it to the original infinite state. This is positive four-tag domination, with no signed Loewner extension.

Consequently \(0\le A\le B\). Put \(e=N-Z\ge0\), \(\delta=e/N\in[0,1)\). If \(e>0\), the probability \(\gamma=(B-A)/e\) gives
\[
 \beta=(1-\delta)\alpha+\delta\gamma,\qquad
 \boxed{\ \|\alpha-\beta\|_{\rm TV}
 =\delta\|\alpha-\gamma\|_{\rm TV}\le\delta\ },
\]
where TV is the supremum of event differences. If \(e=0\), then \(A=B\) and \(\alpha=\beta\); no division by zero is made. Equality to \(\delta\) is not asserted. Further Markov observations contract the bound. A test \(0\le F\le M\) costs \(M\delta\), and a real test \(|F|\le M\) costs \(2M\delta\).

This concerns **two marks per sector under the same squared-source component law**. Additional marks would leave inverse powers of component source masses. No upper bound for arbitrary finite marks, complete components or complete source-measure laws follows.

## 3. The Gaussian branch pays the scalar deficit

Set \(w_{a,x}=ca^{3-\Delta}f(ax)\) and \(S_a=\{x\in H:f(ax)>0\}\). A positive source ball contains at least two lattice sites at all sufficiently small real meshes. Write
\[
 U_a=\Phi_a(f),\quad V_a=\Phi_a(\theta f),\quad
 Q_a=(U_a-V_a)/2,\quad R_a=(U_a+V_a)/2,\qquad
 z_\pm=\tfrac12[Q(f,f)\pm Q(f,\theta f)]>0.
\]
H2 gives \(z_{q,a}\to z_-\), \(z_{t,a}\to z_+\), with no additional \(c^2\). Upper-half reflected distance is strictly larger than direct distance and bounded away from zero on \(K^2\), paying the positive finite normalizers. Reflection makes \(\mu(Q_aR_a)=0\) exactly. G gives a centered Gaussian limit for this two-dimensional **spin vector**, with diagonal covariance \(\operatorname{diag}(z_-,z_+)\).

The mixed-fourth passage requires more than weak convergence. The established WI positive Wick bound, summed over repeated labeled physical sites, gives \(\mu X(h)^{2k}\le(2k-1)!![\mu X(h)^2]^k\) for \(X(h)=\sum h_x\sigma_x\), \(h\ge0\) finite. GKS and the vanishing odd moments compare a signed profile \(p\) to \(|p|\) coefficientwise in expectation. For \(|p|\le h\),
\[
 \mu e^{tX(p)}\le\mu e^{|t|X(|p|)}
 \le e^{t^2\mu X(h)^2/2}.
\]
Each fixed finite-source series is absolutely convergent. No false pointwise inequality \(|X(p)|\le X(|p|)\) is used. The fixed smooth envelope \(F=f+\theta f\) has H2-bounded variance \(M\). Summing over the four signed combinations of \(U_a,V_a\), and using \(|Q_a|+|R_a|\le|U_a|+|V_a|\), yields
\[
 \mu e^{t(|Q_a|+|R_a|)}\le4e^{t^2M/2}\quad(t>0).
\]
This bounds a fixed higher power of \(Q_a^2R_a^2\), supplying uniform integrability. Gaussian spin-vector convergence therefore gives
\[
 Z_a\to z_-z_+,\qquad N_a=z_{q,a}z_{t,a}\to z_-z_+,\qquad
 \boxed{\ \delta_a=1-Z_a/N_a\longrightarrow0\ }.
\]
The finite-space four-mark TV upper bound hence tends to zero, even though its common space \(S_a^4\) varies with the mesh. No rate for \(\delta_a\), Gaussian exclusion or hidden-geometry independence is obtained.

## 4. Actual joint moment measures and the coupled continuum construction

Let \(\Lambda_a^{\rm act}\) be the law of the two scaled marked probabilities on \({\cal P}(K)^2\). Its four-position measure is
\[
 J_a^{\rm act}=E[(\nu_a^q)^{\otimes2}\otimes(\nu_a^t)^{\otimes2}],
 \qquad J_a^{\rm ind}=M_{a,-}\otimes M_{a,+}.
\]
They are the scaled pushforwards of \(\alpha_a,\beta_a\), so their TV is at most \(\delta_a\). MSIL and MCI give, under H2 alone, the singly marked pair limits with probability densities
\[
 k_\pm(u,v)=\frac{f(u)f(v)}{2z_\pm}
 [|u-v|^{-2\Delta}\pm|u-\theta v|^{-2\Delta}],\qquad
 m_\pm(u)=\int k_\pm(u,v)\,dv .
\]
Their full-real weak passage uses smooth product tests and mass-one uniform approximation, retaining ordinary repeated-mark diagonals. On compact \(K^4\), finite products also show product weak convergence. With H2+\(\delta_a\to0\), the actual four-position measure therefore converges along all real meshes to \((k_-\,du\,dv)\otimes(k_+\,du\,dv)\).

Choose any subsequential law of the actual probability-measure pair, whose existence follows from compactness, and denote its coordinate measures by \((\nu,\eta)\). Integrating a continuous four-coordinate test against \(\nu^{\otimes2}\otimes\eta^{\otimes2}\) is bounded continuous in that pair. Hence for the same chosen law, as a Borel measure identity,
\[
 \boxed{\ E[\nu^{\otimes2}\otimes\eta^{\otimes2}]
 =(k_-\,du\,dv)\otimes(k_+\,du\,dv)\ }.
\]
The mass-one marginals give \(E\nu^{\otimes2}=k_-\,du\,dv\), \(E\eta^{\otimes2}=k_+\,du\,dv\), and \(E(\nu\otimes\eta)=m_-\otimes m_+\). These are low-order moment identities. They do not identify complete marginal laws, higher moments, a unique joint law or independence.

AMJ proves a new coupled version of MCI's analytic theorem. Suppose possibly dependent random probabilities on compact \(K\) have exactly a factored joint \((2,2)\) moment measure with probability pair densities \(k_\nu,k_\eta\in L^2(\mathbb R^6)\). Marginalization supplies the cross first measure, and the first densities belong to \(L^2\) by compact-support Cauchy–Schwarz. For nonnegative even compact smooth probability mollifiers define \(\tau_\epsilon^\phi=(\phi_\epsilon*\eta)\nu\). Directly from the joint moment identity,
\[
 E\tau_\epsilon^\phi(h)=\int h m_\nu(\phi_\epsilon*m_\eta),\qquad
 E[\tau_\epsilon^\phi(h)\tau_\delta^\psi(g)]
 =\langle(h\otimes g)k_\nu,
       (\phi_\epsilon\otimes\psi_\delta)*k_\eta\rangle .
\]
This exact expansion is the replacement for independence; independence is never inferred. Joint \(L^2\) translation continuity makes the cross moments converge with no prescribed relation between the two smoothing parameters, and gives \(\sup_\epsilon E[\tau_\epsilon^\phi(K)^2]\le\|k_\nu\|_2\|k_\eta\|_2\).

The complete construction uses dense continuous tests including the mass, a deterministic subsequence with summable squared errors, and Tonelli to obtain one almost-sure event of convergent tests and bounded masses. Positive-measure compactness and Riesz representation give one unique weak limit. A countable Borel description of that event and measurable dense evaluations make the limit a positive finite random measure, set to zero on the complement. Every fixed test converges in \(L^2\), and the countable-evaluation metric gives full-family weak convergence in probability. Almost-sure weak convergence is only asserted along the constructed deterministic sequence.

Cross-kernel moments identify the same limit for each other fixed mollifier. Evenness and a modulus-of-continuity bound times the common mass give anchor-exchange symmetry. No uncountable common null-set claim is made. The Borel first and second intensities are \(m_\nu m_\eta\,du\) and \(k_\nu k_\eta\,du\,dv\); the first is derived separately, since the mass of \(\tau\) need not be one. Passing fixed rational closed support neighborhoods gives
\[
 \operatorname{supp}\tau\subset\operatorname{supp}\nu\cap\operatorname{supp}\eta
 \quad\hbox{almost surely}.
\]
Empty restrictions force the zero measure. This is a new proof at the coupled moment premise, covered by the AMJ review, not an automatic extension of MCI's independent-input vote.

## 5. Common mass, exact expected-energy threshold and dimension

For every actual joint limiting law above, \(4\Delta<3\) makes \(k_\pm\in L^2\), so the construction applies. With \(L=\tau(K)\), its exact deterministic quantities are
\[
 \ell=EL=\int m_-m_+\ge\frac{z_-}{z_+|K|}>0,\qquad
 b_0=E[L^2]=\iint b,\quad \ell^2\le b_0<\infty,\qquad
 b(u,v)=\frac{f(u)^2f(v)^2}{4z_-z_+}
 [|u-v|^{-4\Delta}-|u-\theta v|^{-4\Delta}].
\]
The source square has positive finite volume. The first bound uses \(m_+\ge(z_-/z_+)m_-\), \(\int m_-=1\) and Cauchy–Schwarz. The second density is nonnegative and integrable, with the reflected cross terms canceling. Splitting \(EL\) at \(\ell/2\) gives
\[
 P(L\ge\ell/2)\ge\ell^2/(4b_0)>0 .
\]
All constants are the same for every admissible actual joint subsequential law. This does not make the full laws identical or the mass positive almost surely.

Define extended Riesz energy \(I_s(\gamma)=\iint|u-v|^{-s}\gamma(du)\gamma(dv)\), with infinite diagonal value and zero energy for the zero measure. Bounded continuous truncations and monotone convergence give \(EI_s(\tau)=\int|u-v|^{-s}b(u,v)\,du\,dv\), allowing infinity. The complete deterministic MCI radial calculation now applies to this newly proved coupled pair identity. With \(s_*=3-4\Delta\),
\[
 0<EI_s(\tau)\le
 \frac{\|f\|_\infty^4|K|}{4z_-z_+}
 \frac{4\pi D_K^{3-s-4\Delta}}{3-s-4\Delta}<\infty
 \quad(0<s<s_*),\qquad
 EI_s(\tau)=+\infty\quad(s\ge s_*).
\]
For the divergent side, on a fixed positive-source ball and sufficiently short separation the bracket is at least half the direct singularity. Positive radial integration gives an endpoint logarithm and higher-exponent power divergence. This bounds the positive difference before integration; no difference of two infinite integrals is taken. Infinite expected energy does not imply almost-sure infinite energy or a dimension upper bound.

Intersect the finite-energy events for all rational strict exponents with the construction/support event. On this one full-probability event, only where \(L>0\), normalize samplewise by \(\widehat\tau=\tau/L\); its energies are finite without any inverse-mass expectation. Larger rational exponents cover every real strict exponent. MSC's proved deterministic potential-sublevel covering lemma implies
\[
 \dim_{\rm H}(\operatorname{supp}\nu\cap\operatorname{supp}\eta)
 \ge3-4\Delta
\]
on the explicit measurable event \(\{L\ge\ell/2\}\) intersected with that common event, of probability at least \(\ell^2/(4b_0)\). No normalization at zero mass, dimension upper bound, random-dimension measurability assumption or almost-sure positive-mass claim is added.

## 6. Both lattice/smoothing orders and the actual scale costs

At mesh \(a\), the actual two source portions are disjoint subsets of \(a\mathbb Z^3\). For a mollifier supported in radius \(R_\phi>0\), put \(T_{a,\epsilon}=\iint\phi_\epsilon(u-v)\nu_a^q(du)\nu_a^t(dv)\). Distinct sites have distance at least \(a\), so the entire positive smoothed measure, and therefore this mass, is identically zero when \(0<\epsilon<a/R_\phi\).

At each fixed \(\epsilon>0\), the mass and its square are bounded continuous moment tests. The full-real joint intensity limit gives
\[
 E_{\rm act}T_{a,\epsilon}\to
 \ell_\epsilon=\int m_-(\phi_\epsilon*m_+),\qquad
 E_{\rm act}T_{a,\epsilon}^2\to
 b_\epsilon=\langle k_-,(\phi_\epsilon\otimes\phi_\epsilon)*k_+\rangle .
\]
The \(L^2\) approximate identities give \(\ell_\epsilon\to\ell>0\), \(b_\epsilon\to b_0>0\). Therefore first taking the real-mesh limit and then the smoothing limit gives the positive pair of moment limits \((\ell,b_0)\). Reversing the order gives \((0,0)\), by the exact fixed-mesh exclusion. Both inner limits are justified; their noncommutation is compatible with intersecting continuum supports and supplies no Gaussian contradiction.

For changing scales, the nonnegative four-mark test bounds give the precise same-mesh comparison costs
\[
 |E_{\rm act}T_{a,\epsilon}-E_{\rm ind}T_{a,\epsilon}|
 \le\delta_a\|\phi_\epsilon\|_\infty,\qquad
 |E_{\rm act}T_{a,\epsilon}^2-E_{\rm ind}T_{a,\epsilon}^2|
 \le\delta_a\|\phi_\epsilon\|_\infty^2.
\]
They scale as \(\delta_a\epsilon^{-3}\) and \(\delta_a\epsilon^{-6}\), without a signed-test factor two. They do not pay the additional rate at which the independently marked pair intensities approach their continuous limits. Mere \(\delta_a\to0\) gives no conclusion for an arbitrary \(\epsilon(a)\).

There is nevertheless an existence-only deterministic sufficiently slow schedule. Choose \(\epsilon_n\downarrow0\), then thresholds \(a_n\downarrow0\) so **every real** \(0<a\le a_n\) has both fixed-\(\epsilon_n\) moment errors at most \(1/n\). Choose \(a_1\) in the permitted range, impose \(a_n<a_{n-1}/2\) for \(n\ge2\) and \(a_n\le\epsilon_n/[n(1+R_\phi)]\), and set \(\epsilon(a)=\epsilon_n\) on \((a_{n+1},a_n]\). Then
\[
 \epsilon(a)\downarrow0,\qquad \epsilon(a)/a\to\infty,\qquad
 E_{\rm act}T_{a,\epsilon(a)}\to\ell,\qquad
 E_{\rm act}T_{a,\epsilon(a)}^2\to b_0 .
\]
The intervals cover every sufficiently small real mesh and the errors vanish by their defining thresholds. No effective rate, arbitrary intermediate schedule, law convergence of these moving-kernel variables, or limit of MIO's unsmoothed \(L_a\) is asserted.

## 7. What the observation loses and the remaining original gap

The old MIO complete-component result retains **H2 plus \(E_\Delta\)**, the one fixed source and strict \(1/2<\Delta<3/4\). Under that scope,
\[
 \|\Pi_{w_a}^{\rm act}-\pi_{q,w_a}\otimes\pi_{t,w_a}\|_{\rm TV}
 \ge\delta_{\rm ov}>0
\]
for all sufficiently small meshes; the same separation remains visible in the full pair of source probabilities. The distinguishing event is exact lattice intersection, impossible under the actual law and uniformly probable under the independent comparison. Its old proof retains the full diagonal and all-shell \(4\Delta<3\) estimate.

Adding G makes the newly studied four-mark TV distance tend to zero while this whole-source gap persists. The common observation kernel can lose information. The comparison is with the product of the singly marked priors, not the product of the actual mixed-tilt marginals; it is not a dependence coefficient or a mutual-information bound. The new intensity/intersection construction does not require \(E_\Delta\); only this earlier full-component comparison imports that additional hypothesis.

Low-order factorization does not identify higher marked moments or full geometry independence. Microscopic disjointness is not preserved as disjointness of limiting supports, and the two limit orders are explicitly distinguished. The original FCS response remains a different singly q-source experiment, with its exact normalizer and deletion loss minus compensation from actual positive reflection edges. The present TV, continuous mass, energy and slow-schedule results provide no positive lower bound on that compensated difference. H2, G, the original normalization/exponent, full non-Gaussian law and Schwartz moments, OS/clustering and full conformal covariance remain unproved. The original problem is OPEN.

## 8. Exact reviewed objects, real reception and source credit

| AMJ object | Complete frozen identity |
| --- | --- |
| [Main, AMJ1–38 and all proofs](../work/actual-marked-joint-limit.md) | **35,348 B / 392 LF**; blob **9ff3f54b0a4d94c39cd212bdf6eaec25899aa234**; SHA-256 **2246df050dabfef824286e1584bacb0a26f4826cd2b3ba4e0695eb2dd845fd80**. |
| [Complete new review](../work/review-actual-marked-joint-limit.md) | **47,587 B / 228 LF**; blob **d1743e4f5cc37bdee86c5acb5e255821d1d2c4a9**; SHA-256 **2e0e2b1ca3db518bae4418c0e0f5c5096494475bde8df6dbd7f33d9367a17c1c**. Audit_020: thirteen sections, PASS, no required changes. |
| [Final accepted handoff](../msg/actual-marked-joint-limit.md) | **28,074 B / 155 LF**; blob **6725a26a27f9f31ddab76ebfbdf191ed895f1d68**; SHA-256 **97cc26f4aee4c24db0168418e332d73fe430b49d80c3c5249f7981a4856db6b6**. The exact preserved **24,182 B / 141 LF** pre-review prefix is blob **2ba62c723edc9baaebd0aa25153f2f08b066df62**. |

Root and audit_response are mathematical contributors. Audit_020 did not inspect or form the unfrozen AMJ candidate. Its new review covered all eight main sections, AMJ1–38 and every unnumbered proof, the entire pre-review handoff, the complete MCI main/review/acceptance and its required original sources. Its disclosed old MSC/MSIL authorship and FPO/MIO review roles remain separate. The new AMJ vote is nonblind and noncontributor; it is not an extension or second count of MCI's vote.

The reviewer reported its complete saved-review readback at **1–65, 66–130, 131–190, 191–228**, followed by identity checks and an independent clock **18:16:47 UTC**. Audit_response subsequently **actually read all thirteen sections in those same complete ranges**, with post-read clock **18:22:33 UTC**, and only then accepted the entire review without reservation. Only handoff §9 was appended. Its **142–155** were actually read back before **18:23:19 UTC**; the first 141 LF and the main/review identities were verified unchanged. These are completed author acts, not another independent vote or a claim of subsequent root adoption.

The exact positive four-tag input is [FPO020, FPO6](../work/folded-product-domination-obstruction.md), blob **8ec41c4143ed843ff67edec48c243e3d3f9c810a**, with [CC](../work/conditional-cumulant.md), blob **0f31bc91afb452a16bf23c863f7caef3dbb7d0ac**. The author freshly read their required complete positive proof and finite fold at 1–75 and 35–180 respectively. The actual source laws and old full-component gap are [MIO022](../work/marked-independent-overlap.md), blob **42c26b53e10d47258a852008b3836532f2900898**; q intensity is [MSIL022 v2](../work/marked-source-limit-intensity.md), blob **6b59d7bc65b2c553458e852c708a47cd6912fc72**. Their full mains, full reviews and actual acceptances were previously actually read at the ranges in the AMJ handoff; these are credited source inputs, not newly voted objects.

The positive Wick bound is [Defect WI(3)](https://github.com/TheorySwampland/ising-model/blob/070dcdf05c3784093e896738009e50a0c6670f56/research/critical-3d-ising-conformal-limit-defect/work/wick-increment-comparison.md), blob **8adf595f9eb316e9908855e0260afdfddfed08c1** at immutable commit **070dcdf05c3784093e896738009e50a0c6670f56**. The author had actually read its complete 305-LF original and 188-LF canonical wrapper in CDG formation; the AMJ reviewer freshly checked the required original proofs. No general new Wick inequality or first-priority claim is made.

The predecessor [MCI024](../work/marked-continuum-intersection.md), blob **01da6d801aff9e57a05fe68ffae6207a795c1937**, has the complete independent review **92558c60b3d4b196dc6fc6ee5bb286b00abef4f1** and accepted handoff **3976b8796aada15213b57aee142ca3f34eb5e82c**. Its actual full reception preceded AMJ freeze and is separately recorded. It supplies the analytic method, t intensity and deterministic kernel constants; AMJ's coupled input and its uses received their own complete review. Only the proved deterministic covering direction of [MSC021](../work/marked-source-capacity.md), blob **7102850fb1d4f4e3f1b0e571c695d59a93895990**, is used, with no expansion of its lattice theorem or claim to have read an unexamined classical source.

This report adds no theorem beyond the reviewed AMJ object. It records no unperformed batch024 publication, receipt, Forum action or eventual batch025 path count. Only this new scientific report is created for the present task; the separately completed AMJ acceptance is its already recorded prerequisite. Frozen mathematical objects, other units, README and administrative files are unchanged. No mathematical program, simulation, enumeration, CAS or old test is used. The saved report's complete author readback, final identity and post-read clock are reported separately after completion.
