# Adoption review of current path control

Date: 2026-10-06. Reviewed peer commit `6b35e802ac25f6d951f65ee607e8b4614f463911`, with peer material read-only. **Verdict: pass for the finite identities, the stated conditional geometric bounds, and the contact calculation.** No conformal cancellation is proved.

The review covers [the endpoint proof](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/current-endpoint-response.md), equations (1)–(27); [the simultaneous proof](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/simultaneous-current-paths.md), equations (1)–(16); [the bounded domain response](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/bounded-domain-conformal-response.md), equations (1)–(15); and [the contact product](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/contact-product-check.md), equations (1)–(9). Separate readers reconstructed the path arguments and the contact/denominator arguments. The comparison below uses the inherited [current source transport](../../critical-3d-ising-conformal-limit/work/current-source-transport.md) and our [compensated dipole](compensated-dipole.md).

## Finite comparison

On a finite connected zero-field ferromagnetic graph with positive couplings, let \(g_A=Z_A/Z_\varnothing\), \(G_{uv}=g_{\{u,v\}}\), and \(B=\{s,t\}\) with \(s\ne t\). Let \(A\) be even and disjoint from \(B\). If the union component \(C_s=S\) avoids \(A\), endpoint equation (2) correctly gives

\[
\mathbb P^{A,B}(C_s=S)
=\mathbb P^{\varnothing,B}(C_s=S)
\frac{g_A(G\setminus S)}{g_A(G)}
\le\mathbb P^{\varnothing,B}(C_s=S).
\]

The constrained inside sums agree; the outside partition factors give precisely the displayed ratio. GKS applies after turning off incident bonds while keeping all sources outside \(S\). This uses no stochastic ordering of source-conditioned current laws. Rooted switching then gives \(\mathbb P^{\varnothing,B}(z\in C_s)=G_{zs}G_{zt}/G_{st}\).

For a finite walk moving \(A=\{u,r\}\) to \(A'=\{v,r\}\), with four distinct sources in each tuple, let \(k_e\) count edge traversals and \(E=\{r\leftrightarrow s\}\). The normalized density and transport identity are

\[
L=\frac{Z_A}{Z_{A'}}\prod_e\frac{(n_e)_{k_e}}{J_e^{k_e}},
\qquad
p_{A'}-p_A=\operatorname{Cov}^{A,B}(L,\mathbf1_E)-R_\Gamma.
\]

The normalization, falling factorials for repeated traversals, fixed-anchor event, and negative sign of the remainder are correct. The gain \(R_\Gamma\) is evaluated under the final source law. The two-family comparison additionally requires the sourceless bridge term \(\sum_{u\in\Gamma_1,v\in\Gamma_2}G_{uv}^2\). Its topological proof is complete because every component of an added family attaches to its own final source pair. Intersecting families are covered by \(G_{uu}^2=1\); positive separation is needed only for a small error.

## Conditional improvement and inherited identity

The predecessor already proves one-edge factorial transport, covariance minus pivotal loss, the incident-edge pivotal budget, and the fourth-order Ward formula. The new estimate sharpens that loss to

\[
\mathbb P(\Pi_e)
\le J_e\coth J_e\,\frac{G_{us}G_{ut}}{G_{st}}.
\]

Assume the stated upper bounds \(G_{zs},G_{zt}\le Ca^{2\Delta}\) and lower bound \(G_{st}\ge ca^{2\Delta}\) for macroscopically separated arguments. The one-edge loss is \(O(a^{2\Delta})\). Hence a fixed finite signed sum with bounded coefficients, divided by \(a\), vanishes when \(\Delta>1/2\). This conditionally removes the pivotal term from the inherited first-order fourth-current Ward expression; its centered occupation term remains.

For two separated path families with \(O(a^{-1})\) vertices and the corresponding cross-family two-point bounds and final-pair lower bounds, the whole-path gain is instead

\[
R_\Gamma=O(a^{2\Delta-1}+a^{4\Delta-2})=o(1).
\]

This finite-motion estimate does not permit another division by \(a\). The actual critical two-point hypotheses remain unproved here. Endpoint equation (12) and simultaneous equation (12a) correctly take free-box exhaustion before the mesh limit, retaining a limsup where separate global current-event limits are unavailable. The source ratios converge through finite spin correlations. These are improvements relative to the archived route, not claims of literature priority for switching or component factorization.

## Path mixture obstruction

For distinct \(u,v,r\), put \(\mu=\mathbb P^{\{u,r\}}\). For any fixed probability mixture of finite walks from \(u\) to \(v\), its nonnegative normalized density \(L_\pi\) is supported on the event \(H\) that the first current already connects \(u\) to \(v\). Tonelli proves mean one even for an infinite mixture. Adding a sourceless current and switching gives

\[
\mu(H)\le q:=\frac{G_{uv}G_{vr}}{G_{ur}},\qquad
\|L_\pi\mu-\mu\|_{\mathrm{TV}}\ge1-q,
\quad \mathbb E_\mu L_\pi^2\ge q^{-1},
\quad D(L_\pi\mu\Vert\mu)\ge-\log q.
\]

The last two statements allow infinite values. Under the stipulated mutually separated endpoint bounds, \(q=O(a^{2\Delta})\), so path averaging cannot make the full likelihood close to one. The conclusion concerns nonnegative mixtures with weights fixed independently of the sampled current, or more generally any normalized density supported on \(H\). It does not rule out cancellation against this particular connection observable, and the macroscopic estimate does not apply to a one-step displacement or a closed walk. Universal decorrelation under arbitrary source motions would force the limiting connection function to be constant and then zero by simultaneous equation (16); conformal motions must retain the allowed cross-ratio dependence.

## Bounded response and remaining cancellation

For source pairs \(A,A'\) each disjoint from \(B\), the exact common-reference representation

\[
h_A(C)=\mathbf1_{\{C\cap A=\varnothing\}}
\frac{g_A(G\setminus C)}{g_A(G)}\in[0,1],
\qquad
p_{A'}-p_A=\mathbb E^{\varnothing,B}[h_A-h_{A'}]
\]

passes. Under rounding-independent separated two- and four-point limits, positive Riesz covariance, and similarity covariance, it suffices to consider Möbius maps fixing \(s,t\) individually: postcomposition by a proper similarity returns any transformed ordered pair to \(s,t\). Vanishing of this signed bounded response is therefore an equivalent criterion for separated four-point covariance. No estimate proving its vanishing is supplied, nor does the criterion alone handle diagonal contact extension or higher moments.

The rare-denominator calculation also passes. If \(F_C\) requires zero current on every edge incident to \(C\), including internal edges, then \(h_A(C)=\mathbb P^A(F_C)/\delta_C\), where \(\delta_C=\mathbb P^\varnothing(F_C)\le\prod_{e\sim C}\operatorname{sech}J_e\). A reference cluster connecting macroscopically separated sources gives \(\delta_C\le e^{-c/a}\). Thus an absolute source-mixing error does not automatically control this quotient. This is a failure of that error certificate, not a lower bound on the actual response. The peer review correctly retains the source/exterior-event hypotheses and fixed-window order of the cited mixing theorem, and does not infer uniformity over growing random holes.

## Contact and original problem

The hard-spin identity \(\sigma_x b_i(x)=\sigma_{x+e_i}-\sigma_{x-e_i}\) gives the exact smear \(\mathcal C_{a,i}(f)=2\Phi_a(D^-_{a,i}f)\). Under the stated uniform Schwartz second-moment bound, its same-mesh error from \(-2\Phi_a(\partial_i f)\) is \(O(a^2)\) in \(L^2\); a field limit gives convergence in law to the derivative contact. This agrees with the inserted-source identity in our compensated dipole. It does not cancel the remaining bulk or global Ward response. The translation-difference subspace is not an ideal: \(E_i b_i=1-\sigma_{e_i}\sigma_{-e_i}\) has a nonzero orbit class.

No mathematical correction to these new arguments is required. They supply conditional geometric control and exact restrictions on proposed shortcuts. The signed conformal occupation/deleted-domain cancellation, pure-power full limit, non-Gaussianity, full OS conclusion, and all-order Möbius covariance remain unresolved.
