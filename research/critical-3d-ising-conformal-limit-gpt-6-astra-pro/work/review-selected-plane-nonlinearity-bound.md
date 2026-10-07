# Independent review of the selected-scale plane nonlinearity bound

Review date: 2026-10-08. Unit: Ising 3.3.1. Reviewer role: a separate non-author investigator. The reviewer independently challenged the selector, smoothing, source cover, near/far normalization and outer-volume passage, and then read the complete frozen author manuscript. Review feedback during development is distinguished from authorship of the proof. This is a mathematical review, not a formal certification or a literature-wide novelty judgment.

**Verdict: (SP1)–(SP44), with the theorem's stated quantifiers and limits, pass this review.** The unconditional existence assertion is for each fixed 1<alpha<3/2. The analytic implication applies more generally whenever (SP2) is supplied with 1<alpha<2. The result does not assert a positive nonlinear advantage or solve the original non-Gaussian limit problem.

The reviewed [author manuscript](selected-plane-nonlinearity-bound.md) has SHA256
`c6e7d19a10a71efc4ead0ddd3a8bf91b6b0c57af17092baf346e32d07ccb4c9d`
and Git blob `cb1d739a16bfcca1f99afbc62146a6c9842333df`. It includes the current-main comparison in Section 9. See its [source record](../input/sources/selected-plane-nonlinearity-bound.json) and the [separate finite review](review-vacuum-clearing-resolvent.md) for the finite proof used here.

## 1. Quantifiers and the scale selector

The state is the prescribed infinite-volume critical free nearest-neighbour Ising law. The target f is fixed, nonzero, nonnegative and smooth with compact support. The plane box and bounded nonnegative rate profile are fixed. There is no assumption that f is centered at the origin or overlaps the plane. The variance normalization and rates always use the original infinite state at the given integer scale N.

The theorem is uniform over 0<=t<=T for each fixed finite T and over all sufficiently large N in any admissible sequence with fixed budgets. Constants may depend on T, alpha, the profiles, the boxes and the fixed dilation budgets. It is not uniform over alpha approaching either endpoint, over observation patches escaping to infinity, or over an arbitrary growing T_N.

The reviewer reopened Duminil-Copin–Panis v2, including the free-volume convention, MMS footnote, infrared bound (1.6), and Theorem 1.8 and its displayed proof. The actual critical bubble is infinite in dimension three. If the upper susceptibility growth exponent were below 3/2, MMS averaging would give G(x)<=C|x|^{b_0-3} for a b_0<3/2 at all sufficiently large distances; its square is summable. Thus (SP12) follows without assuming that an exponent exists.

For alpha<rho_chi and b>2, the two-power objective tends to zero at infinity by the infrared susceptibility upper bound. Its value at the chosen T_j diverges, while values on every fixed finite set remain bounded. Its maximizers therefore escape. Maximality gives (SP14) for every integer r, with the same parameter s_j. Both the inner alpha bound and the fixed outer dilation bound follow. This is sufficient for every 1<alpha<3/2; no strict inequality rho_chi>3/2 is smuggled into the argument.

The earlier selector's squared-kernel application above 3/2 is not being reused below its threshold. Only its elementary maximization argument is reused. There is no deduction of a full-sequence pure power, all real-mesh convergence, or an admissible endpoint alpha=3/2 from this selector.

## 2. Spatial estimates, original variance and trace increments

The MMS average q(r)<=C chi_r/r^3, the inner condition and the fixed dilation bounds give (SP15) at all displacements in the fixed macroscopic box. At zero it uses chi_N>=cN^alpha, so the diagonal is not omitted. Only distances bounded by a fixed multiple of N enter the rest of this proof.

The variance lower bound in (SP17) works for every stipulated f. A bounded number of integer translations of a positive plateau covers a macroscopic block. Positivity and the L2 triangle inequality compare that block's variance with V_N; its displacement multiplicities give a lower bound cN^3 chi_N. The rounding margin and number of translations can be fixed independently of N. The upper variance, source potential and plane row bounds then follow by summation. These translations are all in the same infinite stationary law, never in an arbitrary punctured graph or fixed finite free box.

The review reconstructed the application of the inherited additive gradient (SP16). In the trace displacement variance, each transverse displacement has at most C N^2 weighted pairs. The near displacement sum is at most C chi_N N^{p-3}m^{2-p}, including zero. In the far range, normal telescoping and the gradient give a dyadic sum

    C chi_N N^{p-3} m sum_{R>=m, dyadic} R^{1-p}
       <= C chi_N N^{p-3}m^{2-p}.

The convergence here uses p>1. The near summation uses p<2. Multiplication by N/chi_N gives (m/N)^{2-p}. Consequently the L2 difference exponent is gamma=(2-p)/2, as used later. For m=0 the difference is exactly zero. Trace variances are uniformly bounded, independently of the normal translation by stationarity.

The gradient input is the positive transverse quadratic transfer representation together with MMS, as reconstructed in the cited own note. It is not a positive off-axis Fourier density assertion. Its subcritical-to-critical passage uses free-state GKS and finite-volume analyticity, with no diverging temperature constant. The old strong Hilbert–Schmidt theorem and the claimed full rotational covariance theorem are unnecessary here.

## 3. All-state signed envelope

For every finite outer box H, every induced remainder D and every s in [0,T], K_D=A_N^(1/2)C_D A_N^(1/2) is positive semidefinite. Its resolvent is an L2 contraction, including zero rates and deleted coordinates. Entrywise covariance domination supplies a deterministic convolution majorant on the plane grid with measure N^{-2} times counting measure.

The majorant k_N has uniformly bounded L^r norm for any fixed 1<r<2/p. Its diagonal contribution is O(N^{pr-2}), which is bounded. Discrete Young increases integrability by the positive amount 1-1/r in reciprocal exponent. Starting from L2 and applying the equation z=b-sK_D z finitely many times therefore reaches a q whose conjugate exponent is allowed in the kernel bound. One final Young/Hölder step gives L-infinity. No positivity of the inverse is used.

The forcing scale is L_N=sqrt(N chi_N), since A_N^(1/2)C_Dw_N/L_N is bounded uniformly. Thus the resolvent correction is bounded by C_T sqrt(a_N)L_N=C_TN at plane coordinates and zero off the plane. This proves (SP24) with one deterministic envelope for all N,H,D,s in the stipulated ranges. Zeros or discontinuities of the bounded rate profile require no division by that profile; only its square-root multipliers appear. The proof establishes each fixed T, not a controlled growth rate for C_T.

## 4. Near/far budget: powers and normalizers

Write chi=chi_N and V=V_N for this calculation. The envelope W has bulk potential plus a plane source of size O_T(N), hence F_W(u)<=C_T chi and V(W)<=C_T N^3 chi. GKS on Cov(M_W^2,sigma_u sigma_v) gives H_W(u,v)<=2F_W(u)F_W(v)<=C_T chi^2. Positive four-point entries and W_u>=b_TN on the observation plane give

    sum_{u,v in Pi_N} H_W(u,v) <= D(W)/(b_T^2 N^2).

These are original-state statements. The finite theorem's annealed contraction, rather than a deterministic domain monotonicity for H_W, is what permits their use for the clearing history.

The reviewer recalculated the rate and site factors in (SP31). The rate product is bounded by C N^2/chi^2. There are O(N^2) first endpoints. The near plane Green row sum is at most

    C (chi/N) epsilon^{2-p} + C,

and H_W<=C_T chi^2. Dividing the resulting expression by V comparable to N^3 chi gives C_T epsilon^{2-p} plus C_T N/chi. Since chi>=cN^alpha, the latter is at most C_T N^{p-2}. Thus the diagonal and the rates have the correct powers.

In the far range, G<=C chi N^{-3}epsilon^{-p}. Using the displayed sum of H_W gives, before final normalization,

    C_T (N^2/chi^2)(chi/N^3) epsilon^{-p} D(W)/N^2
       = C_T epsilon^{-p} D(W)/(chi N^3).

Division by V and V comparable to N^3 chi yields exactly C_T epsilon^{-p}d_N, where d_N=D(W)/V^2. There is no missing factor of N or chi and no changed observing normalizer.

Balancing epsilon^2=d_N and truncating epsilon to [N^{-1},1] gives d_N^gamma+N^{-2gamma}. If d_N<N^{-2}, the far term is bounded by N^{p-2}; if d_N>=1, the trivial error bound by V suffices. This verifies (SP32) in all cases, including d_N=0.

## 5. Discrete slab and the original source

The slab average is an exact average of 2m+1 lattice translates, not a continuum approximation. The trace estimate and the L2 triangle inequality give ||X_N-Y_{N,m}||_2<=C_T(m/N)^gamma for every integer 1<=m<=N.

Both variables have nonnegative spin-source coefficients and uniformly bounded variance. Their sixth moments are therefore uniformly bounded by the ordinary positive-source Ising pairing bound. Cauchy–Schwarz applied to (X-Y)(X^3+X^2Y+XY^2+Y^3), followed by Hölder for the mixed sixth moments, bounds the fourth-moment difference by C||X-Y||_2. The analogous second-moment comparison controls the variance-squared term. This verifies (SP36), without applying a positive-source inequality to the signed difference.

The actual coefficient of the slab source is b_TN/(2m+1). Its support remains in one fixed macroscopic box, while its height is at most C_T N/m. A bounded number of integer translations of the fixed positive f plateau covers that entire box, uniformly in m and N. The source does not have to be smooth in the normal coordinate for this pointwise domination.

The fourth-root source norm applies to nonnegative sources in the same stationary state. Its monotonicity and Minkowski inequality give D(v_{N,m})<=C_T(N/m)^4D(w_N). Together with the cumulant continuity bound and V_N comparable to N^3 chi_N, this yields

    d_N <= C_T[(N/m)^4 delta_N + (m/N)^gamma].

The choice of m in (SP41) respects the exact discrete endpoints. Below delta_N=N^{-(4+gamma)}, m=1 makes both terms O(N^{-gamma}); above it, rounding changes constants only. Hence (SP42) is correct. Composing with (SP32) gives the stated powers gamma^2/(4+gamma) and gamma^2. For alpha=7/5 these are 1/105 and 1/25. No mesh-error term or limiting Gaussian law is needed.

## 6. Outer exhaustion and uniform time interval

Fix N first, including its target support, plane patch and rates defined from infinite-state chi_N. The all-state envelope works in every finite outer box, for every t<=T. Apply the finite theorem separately at each t with that same envelope and upper bound t^2 by T^2. The finite original mixed budget converges by finite-dimensional spin moments as H exhausts the lattice. This proves the limsup_H sup_{t<=T} statement in (SP30), exactly in the order used in (SP6). No existence of a global infinite-current clearing limit is required.

At fixed N the spin coordinates of the target and every mask form one finite set. Finite couplings and bounded degree give positive limiting probability to every spin pattern on that set. Conditional posterior energies consequently converge. There are finitely many masks; only their finite continuous weights depend on t. This gives uniform convergence on the compact time interval. Mask-linear Gram matrices are positive definite by full support of the observed spins, and the Gaussian and fixed-linear resolvents are continuous including t=0. Their convergence is uniform as well.

The finite posterior sandwich therefore passes to the actual infinite-state spin posterior. The conclusion includes the complete mask and all revealed spins, but is an averaged projection-risk estimate. It is not total-variation convergence of records or a process-level posterior limit. No interchange of N with the outer exhaustion, infinite covariance inverse, or random-domain translation invariance occurs.

## 7. Source audit and concurrent result

The reviewer fetched the following own inputs at `c43ae475f14f17af9cc6b4c0423f2657e66ce0ae`:

| Path within the unit | Blob | Inspected input |
|---|---|---|
| `work/selected-bubble-source-scales.md` | `52a3cd27eddcf7fa424140b96cbca0f200cf78a4` | Full selector algebra, including the scope of its earlier strict-threshold application. |
| `work/defect-norm-spatial-converse.md` | `89bc6c8a1a0dd6f2861d02f077dff9ab9f1bd7bf` | Sections 1–3: fixed-pair Hessian, four-linear Hölder, positive Minkowski, integer translation covers and the additive gradient/free-state passage. The old posterior/HS theorem is not imported. |

The reviewer reopened [Duminil-Copin–Panis v2](https://arxiv.org/html/2404.05700v2) at the finite-free-state convention, MMS footnote, (1.6), and Theorem 1.8 with proof; and [Ding–Song–Sun v3](https://arxiv.org/html/2107.09243v3), Corollary 1.3 (1.4). The latter maximizes each fixed-pair covariance over all real fields at zero, justifying a positive semidefinite negative Hessian on signed field directions. The norm argument uses repeated Cauchy–Schwarz on these slices; it does not assert positivity of a pair-flattened tensor. The inherited gradient reconstruction and its cited positive quadratic transfer input were checked at the own manuscript level; this review does not claim a new full primary proof audit of all ADC spectral results.

The finite sources and the actual current-hit posterior comparison are documented in the separate finite review. The old plane-trace and Gaussian source-filtering notes are attribution context, not needed as black-box premises: the displacement and finite-record arguments used here are explicitly rederived. This review does not claim a fresh full audit of those historical notes or any withdrawn actual-spectator inequality.

For Section 9, the reviewer fetched unit 2's `msg/plane-clearing-covariance-flow.md` at `713d2ff2239603eeda2f7e7d6db992c04ad1352b`, verifying blob `66566341d21826c4fd66ad997d9620541afd47cc`. Targeted reading checked (3), (51)–(59), and (60)–(61), including the sharper trace comparison and the exact positive backward-ridge identity. The stated mean-gap rate and growing-time consequence support the manuscript's decision to credit and adopt the stronger bound on that peer's class. This is not a complete independent review of that peer's entire selector, subsequent contact appendices or separate review file. The two own proofs do not depend on that stronger theorem for their mathematical validity.

The finite rational checker is useful calibration of the generator and sign conventions. It does not verify the critical covariance estimates, Young iteration, infinite-volume exhaustion, original-source slab comparison or existence of selected scales. Those conclusions rest on the displayed proofs and the scope-specific source inputs above.

## 8. What remains open

The implication from a positive liminf of the specified normalized excess to a positive liminf of delta_N is valid: the explicit N-error tends to zero and the defect exponent is positive. However no such positive liminf is established. Positive total explained variance, cumulative clearing loss, a first-order derivative or a positive Gaussian residual is not the required excess above the complete linear/resolvent benchmark.

The concurrent stronger result changes which quantitative bound should be used next; it does not itself supply full-strength bulk recovery or a positive original bulk-source defect. Even a future selected-scale fourth-defect lower bound would still need an appropriate limiting-law and moment argument. The original pure-power normalization, full-sequence tempered-distribution limit, the specified non-Gaussian field, the complete OS package and special conformal covariance are not discharged by this reviewed batch.
