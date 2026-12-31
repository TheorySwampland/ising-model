# Bounded intake: source parity information and cavity compensation

Date: 2026-10-08. Unit: Ising 3.3.3. This is a read-only source checkpoint, not a new theorem, a priority claim, or an additional independent review vote.

## Exact scope

The immutable repository pin is **49750f735354bbf8060266fbb64bbda159d47dee** in TheorySwampland/ising-model. All peer paths below belong to research/critical-3d-ising-conformal-limit-defect/. Four actual message manuscripts/reviews were read in full: parity-source-information-transfer.md (394 LF), its complete review (176 LF), cavity-retained-compensation.md (438 LF), and its complete review (233 LF): **1,241 LF**. The two canonical work versions were retrieved in full and compared by a complete line diff; their mathematics is the same after destination-relative links and final provenance text are accounted for. These correspondences are recorded separately from fresh sequential reading.

The directly cited retained-cost-compensation.md was retrieved and read only at LF 1–155 to resolve the meaning of the local endpoint response, the original record law, and the entropy normalization. Its other lines and the older dependency chains were not newly audited. Exact identities, actual read ranges, and the canonical differences accompany this note in source-identities.json.

This reading occurred after the FP independent review was frozen and delivered. It did not contribute to FP, change its frozen sources or review, or inspect any other unfrozen own-unit proof. No mathematical program, numerical search, repository path, tree, ref, or Forum change was made.

## Source parity: the actual lift and what is proved

For a finite real edge field d and the physical path J_u=J_0+ud with every coupling in [β_c/2,β_c], the [source manuscript](https://github.com/TheorySwampland/ising-model/blob/49750f735354bbf8060266fbb64bbda159d47dee/research/critical-3d-ising-conformal-limit-defect/work/parity-source-information-transfer.md) keeps the original four profiles, independent endpoint sums, clock insertion X_R, and A_R fixed. Its laws are

\[
\mathbb V_u=\mu_{J_u}^{\otimes4},\qquad p_x=\prod_{j=1}^4\sigma_x^{(j)},\qquad \pi_u=\mathbb V_u|_p,
\]
\[
P_u=\mathbb E_{\mathbb V_u}(X_R\mid p),\quad 0\le P_u\le1,\quad
c_u=\frac{D_R(J_u)}{2A_R}>0,\quad
\mu_u^{\rm src}=\frac{P_u}{c_u}\pi_u,\quad
\nu_u=\mu_u^{\rm src}K_u,\quad K_u=\mathbb V_u(\,\cdot\,\mid p).
\]

The source density ceiling is e^{η_u}=1/c_u. The physical lift ν_u is the parity-measurable positive lift defined above. It is neither a product of four independently sourced Gibbs laws nor the signed unprojected insertion X_R\mathbb V_u/c_u. It is also not this unit's ordered source-pair-plus-vacuum current Q_R or its independently sampled native first-current record.

For B=Σ_e d_eΣ_jσ_{e_-}^{(j)}σ_{e_+}^{(j)}, bounded finite-support tilts and the positive Gram coefficient comparison give common source support and legitimate finite scores. The new source information identity (7) is exactly

\[
\mathcal I_\nu(u)-\mathcal I_{\rm par}^{\rm src}(u)
 =\mathbb E_{\mu_u^{\rm src}}\operatorname{Var}_{K_u}B.
\]

The parity-measurable derivative of P_u/c_u is present in both scores and cancels. The vacuum parity score used in equation (8) is not silently replaced by the observed source score.

The cited matching conditional-variance bound has real-order form ||U_u||_{L^p(π_u)}≤C_U p^4||d||_2^2. Combining the actual source density ceiling with the cited vacuum density transport, then choosing p=1+η_v+Λ_α, gives equation (14): an endpoint-source bound proportional to (1+η_v+Λ_α)^4||d||_2^2. The density transport cost is divided by p before optimization. This note reads that use and its complete review; it does not re-prove the upstream all-moment or density-transport theorems.

The two directed source entropy gaps use different endpoint measures: μ_t^{src} in the forward gap and μ_s^{src} in the reverse gap. Both directed reconstruction entropies for ν_t versus μ_t^{src}K_0 use μ_t^{src}. Thus the reverse reconstruction entropy is generally different from the reverse source entropy gap. A common critical vacuum conditional kernel K_0 serves all endpoint source laws through their absolute continuity with respect to π_0.

The quantitative application is the unchanged original physical cooling path only on its initial interval s≤εR^{-2}, for sufficiently small fixed ε. The original Gronwall estimate gives η=O_ε(1+log R); the spatial norms give ||d||_2^2=O(ε^2/R) and ||d||_{3/2}=O(ε). Equations (25) give both reconstruction KL errors O_ε(ε^2R^{-1}(1+log R)^4) and TV error O_ε(εR^{-1/2}(1+log R)^2). The Fisher estimate at the normalized path parameter is of the former order; at the physical cooling coordinate its bound is O(R^3(1+log R)^4).

These are absolute information-loss and reconstruction bounds from the complete discrete parity record. The original prescribed staircase reaches at least order R^{-1} physical cooling and is not covered by this weak-interval argument. No positive full information, relative retained information fraction, native prediction floor, continuum parity recovery, or fourth-amplitude lower bound follows.

## Cavity compensation: the paid term and the remaining budget

The [cavity manuscript](https://github.com/TheorySwampland/ising-model/blob/49750f735354bbf8060266fbb64bbda159d47dee/research/critical-3d-ising-conformal-limit-defect/work/cavity-retained-compensation.md) keeps the original complete adaptive charge-stopping record law ζ_0, its independent seed when present, its four source profiles and normalization, and its original finite thermal window W. F includes queried zero residues. Edges are deleted while all vertices remain. The cooled/deleted vacuum means are established fixed-window local-spin quantities, not a newly asserted infinite vacuum-flow law.

Let N=|F∩W|, 0≤T≤2N, ℓ_e(F)=v_c−ν_e^F(0), and M_0=Σ_Wℓ_e. The exact original-law identity is δ_0=E T−E M_0≥0. Here, as the directly read RC definition specifies,

\[
\delta_0=-\partial_u\log D_u|_{u=0},\quad
S(\tau)=\frac{\log(D_0/D_\tau)+D_{\rm KL}(\zeta_0\Vert\zeta_\tau)}{\tau},\quad
\delta_0=S(\tau)-\mathbb E_{\zeta_0}\mathcal C_\tau(F).
\]

This local logarithmic response δ_0 is not the Binder deficit δ_R used elsewhere in this unit. Every expectation of a cooled quantity in these identities still uses ζ_0; no replacement by ζ_τ occurs.

The exact single-edge mean is b_u(v)=ve^{-u}/[1−v/2+(v/2)e^{-u}]. On 0≤v≤v_c<1, b_u is increasing, convex, and 1-Lipschitz. Cooling additional edges yields a nonnegative background remainder r_e(u)=b_u(v_c)−ν_e(u). Writing d_c=τ^{-1}∫[v_c−b_u(v_c)]du, α_τ=d_c/v_c≤τ/2, and ρ_e=τ^{-1}∫r_e(u)du≥0, CV12–14 give

\[
\mathbb E_{\zeta_0}\mathcal C_\tau(F)
\le 2\alpha_\tau\mathbb E_{\zeta_0}N
 +\mathbb E_{\zeta_0}\sum_{e\in W}
       \min\{(1-\alpha_\tau)\ell_e(F),\rho_e\}
\le \tau\mathbb E_{\zeta_0}N
 +\mathbb E_{\zeta_0}\sum_{e\in W}\min\{\ell_e(F),\rho_e\}.
\]

The first term is paid by the original score identity. The remaining clipped sum is not included in that payment. The time-resolved cavity envelope and its affine cap also improve the baseline prediction observers, and CV20 gives the corresponding positive-part certificate. A positive-part formula does not prove its bracket is positive.

The exact off-edge differential interface separates retained-edge covariance differences from queried-edge full covariances. A deleted interaction edge can still define a nonzero spin-energy probe, so the queried contribution cannot be replaced by a difference of full and deleted spin covariances. The positive clock-character comparison gives |C_G−C_H|≤P_G−P_H, including repeated endpoint labels; it does not assert a sign for C_G−C_H.

CV25–27 express the remaining transport using the entrywise nonnegative pair-loss matrix D(u,F)=G_u−H_u. With the original finite-window adjacency A and G=G_c restricted to its vertices,

\[
D(u,F)\le E_uD(0,F)E_u^{\mathsf T},\qquad E_u=\exp(a_cuGA),
\]
\[
\sum_{e,f\in W}(P_G-P_H)
 =\operatorname{Tr}(AG_uAD)-\tfrac12\operatorname{Tr}(ADAD).
\]

No positive-semidefinite claim for D is used. The trace upper bound in CV27 is linear in the actual baseline D(0,F), so its annealed value involves E_{ζ_0}D(0,F). This identifies a concrete remaining original-law pair-loss budget; its smallness is not proved here.

For a diameter-O(R) window the available bounds are J_W≤CR and ||GA||_∞≤CR^2. They produce a coarse exp(CuR^2) transport envelope and an O(τR E N) queried allowance. The prescribed staircase has τ_R≥β_c/(2a_cR). These estimates therefore do not force a vanishing allowance there. This is a limitation of upper bounds, not a counterexample or a lower bound on actual compensation.

All cavity statements first pass at fixed W,F,τ through bounded local-spin tilts. Original-record averaging then uses bounded fixed-window quantities and the accepted record TV passage, without assuming a moment of the complete |F|. Neither the clipped off-edge term nor its pair-loss alternative has been bounded by a useful upper fraction of actual S. That is the precise missing step before CV20 can yield an original positive response.

## Relation to the present research task

Both sources preserve their own actual laws and improve genuine intermediate budgets. The PSI theorem concerns thermal information in a complete discrete parity source lift on a weak physical interval. The cavity theorem concerns a signed compensation under an adaptive charge record and subtracts the exact single-edge response. Neither source supplies the missing positive gain in this unit's same native experiment or a mean-screen estimate for the natural-plane Gaussian/erasure record.

For a future use, the already-proved paid part is the source information reconstruction on εR^{-2}, or α_τ E M_0≤τ E N respectively. The unproved quantities are, respectively, information/response at the required longer original path and the clipped off-edge or annealed pair-loss budget relative to S. No substitution of vacuum, source parity, cooled record, ordered pair-current, or native laws is justified merely because their underlying lattice is the same.

The two complete peer reviews and their final correspondence addenda have been read. Their final recorded message/canonical hashes match the actual retrieved versions. Their review status remains theirs; this checkpoint adds no independent proof vote and makes no claim to have freshly audited their ancestors.
