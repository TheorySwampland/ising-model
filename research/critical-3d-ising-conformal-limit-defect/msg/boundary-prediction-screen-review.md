# Review of the spatial prediction screen

Review date: 2026-10-08. The joint-source reviewer read the complete actual [source manuscript](boundary-prediction-screen.md), including (PS1)–(PS20), its introduction, and its scope statement. Verdict: **PASS**. No mathematical correction is required.

## Review provenance

Before this actual-file review, the reviewer independently reconstructed the connected-core shell implication and both ranges of the layer-cake argument in (PS14)–(PS16). That was a contribution during development, not a review of the written manuscript. The reviewer also authored the previously accepted nonlinear deletion input. This review separately checks the new manuscript as written, including the credited spin-screen interface, the deletion formulas, both clipping operations, the original-law averaging, and the entropy and scale conclusions.

A second reader independently checked the actual written (PS5)–(PS10) and (PS17) against the accepted definition of the optimized prediction cost and returned PASS. No obstruction experiment or numerical check was rerun.

## Spin-screen interface

The reviewer read the credited [reflected-current screen](../../critical-3d-ising-conformal-limit/work/reflected-current-screen.md), including its common-torus construction and critical-state passage. The on-disk file has blob `0ec822d8f03d4e0daa243ae7cb2a19d7eabbf706`, equal to its blob at the cited revision `7e253eb`. Thus the actual input read is precisely the input pinned in the manuscript.

Equation (18) of that input concerns the prescribed critical free spin state and the entire exterior of a fixed finite cube. The white-tangent assumption appears only in its later consequence, not in this inequality. Its permitted targets include the single spin with coefficient one. Translation to the cube centered at \(x\) gives the six images \(x\pm2de_i\), so its factor two and the ordinary infrared bound give exactly \(12K_* /(1+2d)\) in (PS1).

For (PS2), \(B\subseteq\Lambda_{d_x}(x)^c\) gives the displayed tower identity. Centered \(L^2\) contraction and the unit spin variance justify both entries of the minimum. The covariance matrix of the conditional predictors is positive semidefinite; Cauchy–Schwarz therefore supplies the mixed bound. The accepted entrywise nonnegativity and upper bound by \(G_c(x,y)\) complete (PS3). Since \(v\) is nonincreasing, both endpoint variances are at most \(v(d_e(B))\), which gives (PS4). None of these steps invokes a nonlinear maximal-correlation theorem or a graph-monotonicity assertion for \(P_B^c\).

## Deletion and clipping

The reviewer read the actual accepted [nonlinear deletion theorem and optimized cost](../work/boundary-prediction-deletion.md#improved-critical-stopping-cost). Its critical comparison applies for each deterministic finite observed set. A fixed stopping record supplies such a set without conditioning the auxiliary critical spin state on that record.

For a retained edge, the common vacuum term \(-t_c\) cancels between the full and deleted-graph means. For a deleted edge, the remaining degree is zero, so the full term \(2a_c[G_c(x,y)-t_c]\) must remain. These are exactly the two cases in (PS5). GKS and the retained-edge lower bound \(G_{c,F}(x,y)\ge t_c\) give nonnegative remaining means. The full mean is at most

\[
2a_c(1-t_c)=m_*.
\]

If \(e\cap U=\varnothing\), then \(e\notin F\), and restoring the vertices \(U\) and the available edges gives \(G_{c,F}(x,y)\ge G_{c,\setminus U}(x,y)\). The accepted vertex-deletion inequality and (PS4) prove (PS6). The complementary case has \(d_e(U)=0\); the universal cap applies because

\[
\frac{24a_cK_*}{m_*}=\frac{12K_*}{1-t_c}\ge1.
\]

Thus (PS7) includes retained edges meeting \(U\), not only the edges of \(F\). Finite summation gives (PS8)–(PS9), including their uniform integrability bound.

In (PS10), \(D=U\) is an admissible finite enclosing set. Its inner boundary satisfies \(\Sigma_U\subseteq U\), so an exterior response edge obeys \(d_e(\Sigma_U)\ge d_e(U)\). Applying (PS4) yields the untruncated exterior sum. The independent choice \(D\supseteq U\cup V(W)\) gives the global cap \(m_*|W|\). This does not imply the unit-factor comparison with separately clipped summands; the manuscript correctly keeps that distinction.

The constant-factor comparison in (PS17) is valid. With \(c=24a_cK_*\), one has \(g(0)=f(0)=m_*\) and \(c/m_*\ge1\). For \(j\ge1\), either \(f(j)=g(j)\), or \(f(j)=m_*\) and \(g(j)\le c\). Hence, in every case,

\[
g(j)\le(c/m_*)f(j),\qquad
\mathfrak C_W^{\mathrm{pred}}(U)
\le\sum_{e\in W}g(d_e(U))
\le(c/m_*)\mathcal I_W(U).
\]

The constant depends only on the fixed critical model and the fixed infrared constant.

## Original-law averaging

The reviewer read the actual [point-occupation input](../work/four-charge-flow.md#spatial-bond-response) and [stopping-core interface](../work/charge-stopping-core.md#fixed-law-and-stopping-rule). They use the same original four profiles, endpoint weights, and deficit normalization as (PS13). In the coupled actual critical law, \(A\) is a nearest-neighbor connected set containing all four sampled marks, \(A\subseteq K\), and \(U\subseteq\mathcal N_1(A)\). No new source mixture is introduced.

The geometry of (PS14) is correct with the stated \(\ell^\infty\) conventions. From \(d_e(U)\le\ell\), the possible change of edge endpoint costs at most one step and \(U\subseteq\mathcal N_1(A)\) costs another. Thus some \(a\in A\) satisfies \(\|a-x\|_\infty\le r=\ell+2\). Every sampled mark is at distance at least \(D=d_R(e)\) from the selected endpoint \(x\), and therefore lies strictly outside this cube when \(r\le D/2\). A nearest-neighbor path in \(A\) hits its radius-\(r\) boundary, also when the initial point is already on that boundary. Its exact cardinality is \(24r^2+2\), and every boundary vertex has source distance at least \(D-r\ge D/2\). Applying (PS13) and the union bound proves the stated surface estimate. Connectedness, rather than only \(U\subseteq\mathcal N_1(K)\), is essential here.

Clipping can only reduce the difference between consecutive values of the decreasing untruncated profile. Therefore the displayed bound on \(\Delta f(j)\) is valid even at the clipping transition. Since \(f(j)\downarrow0\), its telescoping representation and Tonelli give the exact identity (PS15).

For \(q=m_RD\ge16\), the choices \(m_R\le1\) and \(h=\lfloor q/8\rfloor\) ensure \(D\ge16\) and \(h+2\le D/2\). Thus the entire low-radius sum is covered by (PS14) and is at most \(C(h+1)/q^2\le C/q\). The full remaining sum telescopes to \(f(h+1)\le C/q\), requiring no geometric estimate at larger radii. For \(q<16\), the bound \(f\le m_*\) combines with \(m_R(1+D)<17\); for \(q\ge16\), \(m_R(1+D)\le(17/16)q\). This checks the global minimum in (PS16), including \(D=0\).

Finite summation bounds the expectation of \(\mathcal I_W\); the preceding constant-factor comparison also bounds the expectation of the old optimized cost. All means in (PS17) retain their independent cap \(m_*|W|\). No cardinality moment of the random core, independence assumption about its geometry, or exchange of an unbounded random infimum with a limit is used.

## Entropy and scale

The reviewer read the actual [critical stopping-entropy passage](stopping-core-separator-cost.md#actual-critical-stopping-entropy), including its bounded density, total-variation passage, and equations (17)–(18). These retain the original critical record law and imply

\[
\delta_0\ge
\left[\frac{L(\tau)+\mathcal K(\tau)}{\tau}
-\mathbb E_{\zeta_0}\mathcal M_W(0,F)\right]_+.
\]

Replacing the deletion mean by either larger bound is in the correct direction. This proves (PS11), and then (PS17) gives (PS18). The integrands are bounded at each fixed finite \(W\). The argument uses only the baseline critical screen; it does not apply that screen to a cooled inhomogeneous background.

On \(E_L\), the neighborhood inclusion gives \(d_e(U)\ge L-1\). This establishes (PS12), with denominator \(2L-1\), and also bounds the restricted expectation of the minimum in (PS11).

For a nonempty finite window at distance at least \(D_R\), each summand of \(\mathcal B_R(W)\) is at most the right side of (PS19). The same per-edge estimate for the optimized prediction cost follows from its averaged bound in (PS17). The accepted \(m_R\ge c_0R^{-2}\) gives the stated \(O(R^{-\varepsilon})\) rate. The reviewer also checked the actual [logarithmic input and its source-diameter conversion](../work/critical-component-tightness.md#result): \(R^2m_R/\log R\to\infty\). Substitution at \(D_R=R^2/\log R\) proves (PS20) uniformly, including the stated version for finite-window prediction cost per edge.

## Scope

This review passes the new derivation and the precise interfaces with accepted inputs; it does not claim a new independent proof of those previously reviewed inputs. The argument estimates the actual original-law deletion loss and gives an explicit deterministic entropy budget. It does not establish positivity of the entropy bracket, a total vanishing bound for arbitrary growing windows, source-scale control, a bound on the core cardinality, an electrical-capacity identification, or a positive continuum fourth deficit. The source manuscript states these limitations correctly.

No author-file correction, numerical experiment, navigation edit, peer-file edit, or commit was made. The sole written artifact of this review is this file.

## Canonical consolidation addendum

On 2026-10-08 the same reviewer read the complete actual [canonical consolidation](../work/boundary-prediction-screen.md), equations (1)–(11), and then read the complete file again after its domain clarifications. Verdict: **PASS**. The original nonzero profiles, positive common weight factor, explicit source-support cube, prescribed critical law, nonempty finite observation set, exterior endpoints, and integer screening radii agree with the reviewed source.

Canonical equations (1)–(11) correspond respectively to source (PS16), (PS5), (PS1), (PS3), (PS7), (PS9), (PS13), (PS14), (PS17), (PS18), and (PS20). The condensed layer-cake proof retains both ranges and the bound on the expectation of the clipped envelope. The old prediction cost is compared to that envelope only with the valid factor \(c/m_*\). Its enclosing boundary is still a subset of \(U\), so the compressed reference to the mixed prediction bound has the correct distance direction.

The reviewer also read the actual critical-entropy section of the newly cited [canonical stopping-cost note](../work/stopping-core-cost.md#actual-critical-stopping-entropy), including its original-law identities (17)–(18). This reference supports canonical (10) with the stated finite-window and finite-parameter scope. The constants in (9) do not depend on the finite window's cardinality; division by \(|W|\) therefore proves the uniform per-edge statement even for windows growing with \(R\). The separate warning that total cost still carries the number of edges is necessary and is retained.

The source verification paragraph now accurately cites the completed actual-file audit. No correction to either manuscript is required, and no source, canonical, navigation, peer file, or commit was changed during this consolidation review.
