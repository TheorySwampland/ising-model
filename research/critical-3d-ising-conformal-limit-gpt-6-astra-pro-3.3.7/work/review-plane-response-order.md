# Independent review of the signed-source plane-response manuscript

Unit **Ising 3.3.7**, batch **015**, 2026-10-12 UTC. Reviewer: **/root/audit_scale**. **Complete noncontributor review: PASS for the author-v1 object identified below.** The original three-dimensional non-Gaussian conformal-limit problem remains **OPEN**.

## 1. Exact object, role, and verdict

I read the entire [plane-response-order.md](plane-response-order.md), Sections 1--10, every displayed formula PO1--PO40, and its complete [author handoff](../msg/plane-response-order.md). The reviewed main object is:

- Git blob: **33db0e6c1e14daf113b321f090b9346ea5a8e2f7**.
- SHA-256: **fb7d2dbf1996d92ed294e1ca06110d81770b03fc83b60a5ba8edde0fef9c0ace**.
- Bytes: **26215**; LF count: **423**.
- Formation contributors recorded by the author: **/root** and **/root/audit_response**.

I did not propose, form, edit, or repair the Loewner-response proof, the source/plane index distinction, the binary matrix formulas, or the antisymmetric-MGF proof in this manuscript. Before this review I supplied a read-only source-location correction: unit 3.3.10 QR already contains signed-source and signed-pair-coefficient local response bounds, with its stated range and degree consequences. That attribution check is not a mathematical contribution to PO-A or PO-B. My separate finite-weakening manuscript is not an input to the reviewed proof. I therefore provide a noncontributor review of the complete mathematical body, not a review of my own deduction or an amendment I supplied.

**Verdict.** The finite reflection-ferromagnet and prescribed original infinite-state assertions are valid under the explicitly adopted DSS and actual conditional-product inputs. The signed source-index Loewner inequality, finite physical perturbation order, intrinsic one-pair matrix bounds, and all-real antisymmetric-MGF comparison follow as written. I found no correction required before acceptance of this frozen mathematical body.

This verdict does not establish a positive normalized response, the unpaid H2 or Gaussian-branch assumptions, or any of the unresolved original scaling-limit conclusions. It also does not turn adopted external theorems into newly re-proved results of this batch.

## 2. Actual source inspection and attribution boundary

The read-only repository baseline is remote main **93a401730c0d8262bf7eeeee05d8dd5cc145657a**. I used the actual source bodies, with the following scopes.

**DSS.** I opened the original [arXiv:2107.09243v3 HTML](https://arxiv.org/html/2107.09243v3) and checked the finite-graph model convention, Theorem 1.1, Corollary 1.3 equation (1.4), Remarks 1.2 and 1.4, and the Section 3 proof of Corollary 1.3. The needed statement compares a spin covariance under any finite real inhomogeneous magnetic field with the zero-field two-point function on the same finite ferromagnetic graph. The graph has nonnegative couplings, while field signs are unrestricted. The corollary follows by differentiating the symmetric one-site field-influence comparison. I adopt the published full theorem; I did not independently review every induction step of its proof. In particular, its signed-field maximum at zero is not a claim of monotonicity along a signed-field ray.

**DG.** I fetched unit 3.3.2 [dss-positivity-and-uniform-gaussian-width-comparison.md](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/dss-positivity-and-uniform-gaussian-width-comparison.md), blob **cce3b5bb7de1576964dc45c822f072c67309579a**, and read Sections 1--2 and the fixed-support infinite-volume part of Section 3. DG10--DG14 already contain the signed-probe curvature implication used in PO9--PO11. DG's later susceptibility theorem assumes a subcritical coupling, but its finite-graph curvature deduction does not. Applying that finite deduction and the fixed-cylinder limit at criticality inserts no subcritical susceptibility assumption. I did not independently review DG's later width-comparison proof for this report.

**CC and WC.** In the preceding assigned research work I read this unit's full [conditional-cumulant.md](conditional-cumulant.md), blob **0f31bc91afb452a16bf23c863f7caef3dbb7d0ac**, and the model, finite-field passage, and relevant attachment sections of [weak-channel.md](weak-channel.md), blob **d180a5478cda0df5ca1f3f59d9f7151a3be67430**. CC14--CC19 are the existing physical conditional-response and binary-tilt interface. PO does not claim their scalar algebra as new. Its signed-source order is independently justified from DSS and reflection; it does not silently use CC's nonnegative-source folded proof for signed coefficients.

**PK.** I read the model and complete actual-input section of [positive-kernel.md](positive-kernel.md), blob **bd7ecb55c8e1e88e30d93ef7287000d8c5630828**, including Section 2 and PK10, and the conditional-covariance passage surrounding PK33. I adopt its recorded original-state conditional-product theorem and do not claim a fresh full review of its IF/LS ancestry or its complete Gaussian-kernel argument. H2 and G remain additional assumptions for PK33; they are not assumptions of PO-A or PO-B.

**QR.** In the preceding five-unit audit I read Sections 4--6 of unit 3.3.10 [plane-pair-coercivity.md](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/plane-pair-coercivity.md), blob **a9567a4a5df502e379255cda5002241024ddaebe**, including the exact M0 premise, signed \(U,V\), signed aggregated pair coefficients, and the range/degree statements used here. PO39--PO40 correctly credit these existing conclusions. Their upstream LP/GG/M proofs were not independently re-audited for this report. The QR author/source ownership is preserved rather than replaced by a purported new signed extension.

This is a bounded source-overlap check, not an assertion of global literature priority. No other unit was edited.

## 3. Model, conditional kernel, and the factor of two: PO1--PO5

The finite theorem separates two logically different settings. A reflection-invariant, zero-field ferromagnet suffices for the cylinder and antisymmetric-source arguments. To identify them with a conditional half-space covariance, there must also be no direct edge between the two open halves. Conditioning on every plane spin then leaves two independent reflected copies with the same conditional law. The manuscript states this distinction before using it.

For \(m_r=E[U_r\mid\mathcal B]\), conditional iid gives

\[
 E[D_rD_s\mid\mathcal B]
 =2E[U_rU_s\mid\mathcal B]-2m_rm_s
 =2\mathsf V_{rs}.
\]

Consequently the factor \(1/2\) in \(\mathsf A_{rs}=D_rD_s/2\) is necessary and correct. Integrating gives PO4--PO5. The conditional matrix is positive semidefinite because it is an ordinary covariance matrix of the real source vector. Reflection also makes the mixed upper/lower covariance matrix symmetric.

A bounded positive plane density leaves every conditional expectation given \(\mathcal B\) unchanged. Its lower bound is positive at each fixed finite perturbation, so the tilted and original plane marginals have the same null sets. The subsequent use of one fixed function \(\mathsf V(\tau)\), averaged against different actual plane laws, is therefore valid. It is not a comparison of freely chosen conditional boundary kernels.

In the infinite setting the exact original free critical state and the full plane are specified. The conditional-product statement is explicitly adopted for that state, rather than inferred from an unjustified general infinite-volume spatial-Markov assertion.

## 4. Curvature and signed source-index order: PO6--PO14

For the finite log partition function, differentiating twice in a scalar field direction \(X_d\) and once in each of the two marked plane fields gives

\[
 \frac{d^2}{dt^2}
 \operatorname{Cov}_{td}(\sigma_i,\sigma_j)\Big|_{t=0}
 =\kappa(\sigma_i,\sigma_j,X_d,X_d).
\]

DSS supplies a maximum at \(t=0\) for every real vector \(d\). This proves the negative curvature and hence the positive-semidefinite kernel \(H^{ij}=-\kappa(i,j,\cdot,\cdot)/2\). Repeated spin labels cause no exception: partition derivatives allow repeated coordinates. This is precisely the adopted DG curvature deduction.

For every plane spin, reflection gives \(E[D_r\sigma_i]=0\). At zero field all one-point means vanish. Thus both crossed pair contractions in the fourth cumulant vanish and

\[
 \kappa(D_r,D_s,\sigma_i,\sigma_j)
 =\operatorname{Cov}(D_rD_s,S_e)
 =2\operatorname{Cov}_\pi(\mathsf V_{rs},S_e).
\]

The sign and factor in PO7 are correct. Applying the curvature inequality to \(D=\sum_r a_rD_r\) for each real \(a\) proves the Loewner statement in the source indices. It does not require \(a\), the upper-source coefficients, or a mixed source pair to be nonnegative. A finite nonnegative sum of plane-pair directions preserves this order, as PO8 states; arbitrary signed pair sums need not preserve it.

Expanding the two reflected differences gives PO13: reflection identifies the same-side cumulants with each other and the two crossed cumulants with each other. The displayed difference is therefore exactly the restriction of the full curvature kernel to antisymmetric sources. It is not an unsupported sign rule for a difference of unrelated cumulants. The source Cauchy inequality PO14 follows from the 2-by-2 principal covariance-response matrix, including the zero-diagonal case.

The reflection-only variant is also correctly delimited. The cylinder identity through the first line above still holds without separation; only its identification with \(2\operatorname{Cov}_\pi(\mathsf V,S_e)\) uses conditional iid.

## 5. Plane indices and the finite illustration: PO15--PO16

The source-index conclusion cannot be transposed into a matrix inequality in plane endpoints. For fixed \(U\), the diagonal of \(T_{ij}=\operatorname{Cov}(v_U,\sigma_i\sigma_j)\) is zero. Every positive or negative semidefinite matrix with zero diagonal is zero, by its two-dimensional principal minors.

The four-spin graph in PO16 belongs to the stated finite separator class. Given the two plane spins, the upper spin sees the scalar field \(J(\tau_i+\tau_j)\). Its conditional mean and variance are therefore exactly the displayed hyperbolic functions. If \(p_\pm=P(S_e=\pm1)\), then

\[
 T_{ij}=2p_+p_-\bigl(\operatorname{sech}^2(2J)-1\bigr)<0
 \qquad(J>0).
\]

Finite energy ensures both probabilities are positive. The resulting plane-index matrix has one positive and one negative eigenvalue. This is an exact finite example, not numerical evidence or a claimed cubic-lattice scaling obstruction. It verifies the stated index limitation and the distinction between nonnegative pair coefficients and a positive-semidefinite plane coefficient matrix. The accompanying restrictions to linear bulk sources and plane pairs are retained.

## 6. Pair alignment, intrinsic bounds, and attachments: PO17--PO23

Binary conditioning of the same random matrix gives

\[
 \operatorname{Cov}_\pi(\mathsf V,S_e)
 =2p_+p_-(\mathsf K_+-\mathsf K_-)
 =\frac{1-g_e^2}{2}(\mathsf K_+-\mathsf K_-).
\]

This verifies PO18 with its coefficient and sign. Finite energy gives \(g_e<1\) for distinct vertices; zero-field ferromagnetism gives \(g_e\ge0\). Both event-conditioned matrices are positive semidefinite, so the response sign yields \(\mathsf K_-\succeq\mathsf K_+\succeq0\).

Using \(\mathsf K=p_+\mathsf K_++p_-\mathsf K_-\) produces both exact identities in PO19. Since \(\mathsf K_+\succeq0\), the upper bound is \(\mathsf B_e\preceq(1+g_e)\mathsf K\), not an absolute-envelope replacement for the signed-source covariance. If \(v\in\ker\mathsf K\), this inequality gives \(v^{\mathsf T}\mathsf B_ev=0\); positivity of \(\mathsf B_e\) then gives \(\mathsf B_ev=0\). The Moore--Penrose formulation PO20 is therefore valid on the finite-dimensional range without an invertibility assumption.

For PO21, the repeated-spin identity is

\[
 \kappa(\sigma_i,\sigma_j,\sigma_x,\sigma_x)
 =-2G(i,x)G(j,x).
\]

Thus the diagonal of \(H^{ij}\) is the product asserted. Positive semidefiniteness bounds each kernel entry by the geometric mean of its two diagonal entries. The antisymmetric coefficient vector has two reflected copies; reflection makes their diagonal envelopes equal. Its quadratic contraction is bounded by the square of twice the upper-half envelope, explaining the factor \(4\) in PO22. Weighted Cauchy--Schwarz and then PO14 give PO22--PO23. These bounds are valid, even though a different credited attachment argument can sometimes give a better constant. No new local rate is asserted from this elementary consequence.

## 7. Physical finite changes and exact one-pair algebra: PO24--PO29

In PO24 the finite plane perturbation adds exactly \(s\alpha_e\) to each indicated physical pair coupling. Repeated pairs are aggregated and diagonal products are excluded as constants. Along an interval where every resulting coupling is nonnegative, the same DSS/reflection proof applies at each perturbed base. Since the conditional kernel is unchanged,

\[
 \mathsf K'(s)=\operatorname{Cov}_{\pi_s}(\mathsf V,W)
 =-\sum_e\alpha_e\mathsf B_{e,s}\preceq0.
\]

The finite-change order follows by integration; it compares actual physical measures.

For one pair, set \(t=\tanh s\). Expanding \(e^{sS_e}=\cosh s+S_e\sinh s\) gives

\[
 \mathsf K(s)
 =\frac{\mathsf K+tE[\mathsf V S_e]}{1+g_et}
 =\mathsf K-\frac{t}{1+g_et}\mathsf B_e.
\]

Differentiation gives the square denominator in PO26. The denominator is positive for every finite real \(s\), independently of whether the resulting pair coupling remains ferromagnetic. The manuscript correctly separates this algebraic range from the physical nonnegative-coupling range.

At \(s=-J_e\), PO27 has the positive coefficient \(\tanh J_e/(1-g_e\tanh J_e)\). Applying PO19 to the positive or negative scalar multiple in the appropriate direction gives exactly PO28 and the first upper bound in PO29. The final estimate uses

\[
 \frac{1+\tanh J_e}{1-g_e\tanh J_e}
 \le\frac{1+\tanh J_e}{1-\tanh J_e}
 =e^{2J_e}.
\]

The strong positive tilt and formal strong negative tilt converge to the two actual event-conditioned averages. The latter limit is explicitly not claimed to be a ferromagnetic coupling path. The scalar predecessor CC is credited, while the matrix order and intrinsic source-covariance use are stated at their present scope.

## 8. Full antisymmetric generating functions: PO30--PO37

Conditional iid proves the product representation in PO30. Conditional Cauchy--Schwarz gives \(\mathscr R_\xi\ge1\), and a plane density leaves this conditional function fixed. For fixed finite sources all exponentials and derivatives used here are bounded.

The essential symmetry for PO32 is reflection followed by global spin flip. Each transformation separately negates the linear antisymmetric source \(\xi^{\mathsf T}\mathbf D\); their composition fixes it. The same composition negates every plane spin and preserves both the zero-field base law and the physical plane-coupling tilt. Therefore every tilted plane one-point mean is exactly zero.

At each fixed perturbed base \(\mu_s\), the antisymmetric source is an ordinary finite real magnetic field with potentially mixed signs. DSS applies to that field on that same ferromagnetic graph. Since the tilted plane means vanish, its covariance comparison is the raw pair comparison PO33. Differentiating the ratio of the source-tilted and un-tilted partition factors yields PO31. The comparison does not require monotonicity of covariances as a signed source is increased in magnitude. The author explicitly avoids that incorrect inference.

The covariance statement PO34 follows from the same conditional product and the pair comparison. For a single pair, expanding the exponential in the numerator and denominator gives PO35 without any approximation. Since \(g_e(\xi)\le g_e(0)\), its sign is as stated for positive and negative \(s\), and its denominator remains positive at every finite \(s\). Binary conditioning of PO34 gives PO36, a Laplace-transform order for actual alignment-conditioned laws.

Finally, the conditional difference vector has a symmetric law by exchanging the two iid halves. Its second conditional moment is \(2\mathsf V\). The Taylor expansion is therefore \(1+\xi^{\mathsf T}\mathsf V\xi+O(|\xi|^4)\), with no cubic term and with a uniform plane remainder at fixed bounded source. Taking a scalar ray in this expansion recovers PO-A. The manuscript does not infer all higher-moment or cumulant coefficient signs, stochastic order, or convex order from a pointwise real-MGF inequality. These scope restrictions are mathematically necessary and present.

## 9. Infinite volume, summable sources, and the existing scale bounds

The infinite-volume passage uses fixed-support cylinder moments on symmetric free boxes. Fourth cumulants, the reflected differences, and finite source-index matrices pass entrywise through these moment limits. It is not necessary, and would not be justified merely from cylinder convergence, to assert convergence of the finite-box conditional covariance functions with their changing plane sigma-fields. The manuscript instead uses the adopted actual original-state conditional product after the cylinder limit. This ordering of steps is correct.

Every fixed finite plane or magnetic tilt is a bounded cylinder density with a positive normalizing factor. PO38 therefore identifies the finite-box tilted limit with the corresponding density change of the original infinite state. Ferromagnetism is checked on the actual perturbed finite graphs. The tilted covariance inequality and plane-mean symmetry then pass to each such state. Fixed-parameter differentiation can also be performed directly under the bounded finite density; no thermodynamic derivative interchange is required.

For an absolutely summable upper source, truncation converges uniformly as a function of spins. Conditional first and second moments converge in essential sup norm; exponential factors converge uniformly on compact real parameter sets. Consequently the finite-source statements extend as claimed at each fixed physical mesh. The manuscript does not exchange a mesh limit with a volume limit or construct a nonsummable-field Gibbs measure.

PO39 reproduces QR's needed assumptions: the original mesh set and normalization, a bounded second moment for the fixed nonnegative Schwartz envelope, positive physical separation of the compact upper tests from the plane, and endpoints in a fixed bounded physical plane patch. Its source and pair coefficients may be signed. The displayed range and degree bounds are valid consequences of the effective-pair-count estimate; retaining QR's saturation at the patch diameter could sharpen the range upper bound but is unnecessary for the written inequality. At \(b_a=ca^{3-\Delta}\), the two vanishing conditions in PO40 have the correct exponents. They are prior results, not an additional new theorem or an unconditional construction of the power normalization.

The PK33 discussion correctly retains H2 and G as unproved additional assumptions. The signed response order, the one-pair upper bounds, and the MGF comparison are compatible with a deterministic conditional Gaussian innovation covariance in that conditional branch. A finite-graph strict inequality cannot be substituted for a response surviving the original normalization. The remaining original problem is explicitly left open.

## 10. Acceptance scope and work record

I recommend adoption of the identified author-v1 mathematical body. There are **no blocking or required mathematical corrections** in this review. Any later mathematical amendment requires its actual changed object and review scope to be recorded; this report does not prospectively review unseen changes. Editorial adoption/status links may be recorded separately without treating them as a new mathematical proof.

This report supplies one complete independent review. It does not count either formation contributor as an independent reviewer, nor count my earlier QR attribution message as a review of the main theorem.

I made no edit to the reviewed main manuscript, its handoff, or any other unit. I wrote only this newly assigned review file. No checker rerun, Monte Carlo simulation, numerical enumeration, Git commit, push, or Forum publication was performed for this review. The checks above are symbolic proof and source checks; the fixed-object metadata identifies the reviewed text and is not numerical theorem evidence.
