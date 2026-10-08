# Same-Q0 conditional-response handoff

Date: 2026-10-09. Author: /root/weyl_contact, following /root's integration proposal.
Main proof: [tensor-conditional-response.md](../work/tensor-conditional-response.md), TC1–TC27.
Status: author proof and new exact checks complete; [independent review](../work/review-tensor-conditional-response.md) by /root/exchange_stress approves TC1–TC27 in full, with no revision request. Author readback is complete and all four new files are frozen. Old metric-field-response and every old manuscript remain frozen. No shared index, other unit, commit or publication was changed.

The extension is now for the **same full traceless Q^0 tensor** from actual loop-energy response, including its diagonal terms and true half-grid off-diagonal positions. Let Π=E[·|all odd spins] and τ_even=m_even, τ_odd=σ_odd. The projected tensor is exactly obtained by substituting τ for σ in the original Q^0 formula. Thus it is explicit, local with one additional NN collar, and staggered by retained parity.

For every fixed smooth compact symmetric E with pointwise zero trace, and every fixed overlapping Schwartz field product F_a under the original moment premise M,
\[
|\mu[(T_a^0(E)-\Pi T_a^0(E))F_a]|
\le C\epsilon_a,\qquad
\epsilon_a=|b_a|a^{-3/2}\sqrt{\log(2/a)}+b_a^2a^{-3}.
\]
For every |H_a(O)|≤1, the same bound with F_a=H_a e^{iΦ_a(f)} is unconditional. Fixed joint characteristic functions are included. Target powers 1/2<Δ<1 make ε_a→0.

The exact conditional decomposition is
\[
\sigma_u\sigma_v-m_um_v
=m_v(\sigma_u-m_u)+m_u(\sigma_v-m_v)
+(\sigma_u-m_u)(\sigma_v-m_v)
\]
for even-even pairs. The last term has no one-field contact: double Bernoulli integration by parts gives only disjoint nonempty source subsets, hence order at least b_a². Summing the O(a^{-3}) actual pairs costs O(b_a²a^{-3}), with all overlaps retained.

The linear part has one-field source v_uΣ_vk_uvm_v, v_u=1−m_u². Its exact leading coefficients are:
- off diagonal: −β E_ij times v_u[m_{u+ei+ej}+m_{u−ei−ej}−m_{u+ei−ej}−m_{u−ei+ej}];
- diagonal: −β/2 times E_11 G^diag_13+E_22 G^diag_23, with G^diag_ij=v_u[m_{u±2ei} sum−m_{u±2ej} sum].

These functions are spin-odd and have two reflection-odd directions. They have wider support than the previous MF7 source, so the manuscript supplies the finite-short-lag argument rather than silently reusing that theorem. If C_n≼0 only for n≥N0, ordinary covariance gives −C0≼C_n≼C0 at short lags and
\[
\sum_{n\ge N0}(-C_n)\preceq(2N0-1)C0/2,\qquad
0\preceq\mathcal C(t)\preceq2(2N0-1)C0.
\]
Two ordinary slices retain the logarithmic finite-line bound. Complete off-diagonal spin support has normal widths two, so coordinate RP begins at N0=4 (factor 14 per slice); diagonal-difference support has projected widths three, so diagonal-coset RP begins at N0=3 (factor 10 per slice and then two cosets). Short-lag contacts are bounded, not removed.

Every actual coefficient displacement in Q^0 is retained initially. Its O(a) approximation error is expanded in fixed odd local functions and paid by the symmetry-free R² Schur bound. Full tensor contraction gives the off-diagonal coefficient −β, not −β/2.

Projection contraction also preserves
\[
\|\Pi T^0(E)\|_2\le C\|E\|_{\ell^2},\qquad
\|\Pi T^0(e^a[h])-\Pi T^0(e(v_h))\|_2\le C_h\sqrt a .
\]
These are ordinary norms; there is no asserted OS spectral improvement.

For the actual calibrated residual R_a^Z=N_a−(1−Z)T^0(e), define
\[
\widehat R_a^Z=A_a+Z\Pi T^0(e).
\]
The exact difference is
\[
R_a^Z-\widehat R_a^Z
=[T^0(e^a)-T^0(e)]+Z[T^0(e)-\Pi T^0(e)].
\]
The first coefficient is one in this continuous-strain convention. Its mixed error is O(√a+|Z|ε_a), with M for polynomial fields and unconditionally for bounded odd-record characteristic multipliers. This pays the microscopic contact of the same Q^0 and leaves the actual loop source plus the explicit predicted tensor. The remaining response and a universal nonzero Ward amplitude are still open.

[The checker](../check/tensor_conditional_response.py) ran successfully; [JSON](../check/tensor_conditional_response.json) is exact Fraction throughout. New checks include:
- complete 22-spin off-diagonal and 26-spin diagonal support, reflection maps and safe first negative lags, for all three polarizations;
- 486 true-position unordered pair coefficients, with β factored out;
- a genuine 12-vertex/12-edge NN graph with two complete even stars: 1024 conditional pair projections and 4096 pointwise innovation decompositions;
- 128 double-IBP and disjoint-subset contact expansions, 32 exact zero one-field contacts, and 128 complete linear-plus-quadratic response checks.

The checker does not establish critical or continuum statements. Main independent-review targets are the matrix tail constant, support-derived lags, exact −β/−β/2 coefficients, midpoint errors, double-contact subset algebra, and TC26's strain coefficient.

