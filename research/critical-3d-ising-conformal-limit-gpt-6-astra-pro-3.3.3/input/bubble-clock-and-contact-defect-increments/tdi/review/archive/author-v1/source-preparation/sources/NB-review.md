# Independent review of the native mean / ordinary-bubble bridge

Ising 3.3.1, 2026-10-08 UTC. Reviewer: survey_stress; author: survey_early.

**PASS in the stated finite and selected-scale scopes. No mandatory correction is requested.** I read the complete NB1–NB14 manuscript and its complete adjacent manifest, independently reconstructed the finite observer calculation, and checked the actual infinite-source limit order and all three parts of the Gaussian bubble estimate. This is a non-author mathematical review, not formal verification or a claim that the upstream primary literature has been audited anew.

## 1. Frozen object and reading boundary

The reviewed [author manuscript](../../../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/native-mean-bubble-bridge.md) is exactly 12,758 bytes with 307 LF characters, SHA256 **2666e3efcc6ec5f020ce95a26d53697ad1b32e8e24cfdd303c2f047d97a932d3**, Git blob **f0797b11651fb04ea370486565a62f087bd3ea19**. Its [author manifest](../../../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/native-mean-bubble-bridge.json) is exactly 9,808 bytes with 150 LF characters, SHA256 **88f92497c190af19e7baa3f2e3512c1269fd8dd00214f08631dff6a1b1ccfcc4**, Git blob **7aa43cbb35455d01ad9e622dea2bae43aa16f6bb**. The manifest's historical “review pending” status is preserved; this separate record supplies the completed review.

I rehashed all twelve objects identified in that manifest: its author manuscript, eight listed external/context files, and three retained own files. Every advertised byte count, LF count, SHA256 and Git blob agrees. Hash agreement is not a mathematical premise, and it does not mean that every context file was freshly read.

My mathematical reading for this review is as follows. Exact local locations and source identities are recorded in the adjacent review JSON.

| Input | Actual review scope |
|---|---|
| NP, blob fe778f350455c9d04d3357d7e81571d00ab7e121, at 3697a11d80889fd7528b783d0475c0cf00db55ff | Fresh sections 1–4 through NP16 and the complete section 7 limiting argument; reconstructed NP7–NP14 and their use here. The previously completed bounded intake is retained, not represented as a new full audit of all NP applications. |
| NA, blob 2054dd3117b45bc616415c53e01df5fb7f92c416, at 140d7bffe8643d9d196b846f1ed2aa037e2b5c74 | Fresh complete 368-line author reading. Reconstructed the finite native/augmented comparison and checked the earlier mass conclusions NA13–NA16. Later conditional boundary applications were read for attribution, not independently readopted. |
| Native capacity, blob 32998b974c7a06e130d0c59549b2e682b873f3c8, at the same 140d checkpoint | Fresh lines 120–255, including (9)–(11), to verify the two-native versus native/augmented distinction. Comparison context only. |
| SQ, blob 77a199ed444beac95363118679e9e1748b455c94, at 8811b98e0a1c7f423462d6dcc67bdeb66314c847 | Fresh lines 65–190, including SQ6–SQ16: record geometry, normalization, envelope and the exact two-visit upper bound. Its older complete source audit remains inherited. |
| Own SI intake, blob 82df4270508055e892a5ca1b22ca518aa67af849 | Fresh section 5, SI16–SI20; independently checked the SQ-to-H and H-to-susceptibility deductions. |
| Independent SI review, blob 605ceaf7627699299ae96440305f9b0536234a86 | Fresh sections 2–3 for the same composition, plus its reading/scope statements. This review's pass label is not used as a substitute for the calculation. |
| Own BR, blob fd02042a9b9a10c937295baa60cac8e0521b967d | Fresh definitions and sections through BR14, including the H denominator and Gaussian potential comparisons. I previously completed BR's non-author review; no new claim is made about a complete re-audit of its upstream sources. |

The author also credits the cfa native-cover theorem and review, the old decoration note, and OE. I verified their listed identities but did not freshly audit those complete texts for this review. The new cfa theorem is contextual rather than a premise of NB2 or the deterministic NB13 estimate. No new primary-paper browsing or full primary-paper proof audit was performed. No model enumeration, numerical checker, assembly or repository edit was performed.

## 2. Finite law, zero branches, and the precise use of NP

The standing finite assumptions are sufficient: a finite free graph, zero field, finite nonnegative pair couplings, and a nonzero nonnegative source \(w\). Full spin support makes every finite covariance submatrix strictly positive definite. Thus \(V=w^{\mathsf T}Gw>0\), even for a disconnected graph. Nonnegative \(G\) makes \(F=Gw\) nonnegative; the observer condition \(a_z=0\) on \(\{F_z=0\}\) excludes every division by zero that would otherwise be relevant.

The same ordered endpoint law \(w_xw_yG_{xy}/V\) is used in all source-averaged quantities. A diagonal endpoint pair has empty parity boundary but retains its physical marked vertex. Its native odd component can be a singleton. For distinct marks, the parity rule forces both marks into the same finite odd component. Zero-normalizer pairs have zero endpoint mass. These conventions match NP and are retained in NB.

There are two different uses of an augmented component:

1. \(K\) is obtained by adding an independent vacuum to the already sampled native current; this gives a coupling with \(S\subseteq K\).
2. \(K'\) is an independent new augmented experiment, with the same original source, used to define \(\theta=P(S\cap K'\ne\varnothing)\).

The first construction supplies an upper bound for native one/two-site occupation. It does not supply independence. The second construction supplies the deterministic hitting functional averaged over \(S\). The manuscript never interchanges these constructions or assigns the augmented one-hit equality to \(S\).

For clarity, I reconstructed the exact NP chain used here. For deterministic \(T\), the hitting matrix has the boundary rows \(H_{t,\cdot}=G_{t,\cdot}\) and is positive semidefinite by its vacuum-deletion rank-one telescoping representation. This implies the Schur lower bound and hence
\[
\mathcal L_w(T)\le w^{\mathsf T}H(T)w
=V\,P(K'\cap T\ne\varnothing).
\]
The coefficients in the variational definition of \(\mathcal L\) may be signed; the actual source and the observer here are nonnegative. The spin conditional expectation, if used as the intermediate NP quantity, is computed for each deterministic \(T\) before evaluating at \(S\). There is no spin law conditioned on the current record.

At a native record, NP/NA retain the deleted-domain factors \(0<a_S\le b_S\le1\). Their two exact avoiding masses are \((1-\ell)E a_S^2\) and \((1-\ell)E(a_Sb_S)\). Cauchy–Schwarz and \(b_S\le1\) give \(h(S)\le2\rho(S)-\rho(S)^2\). The deleted-source cemetery branch has \(\ell=\rho=h=1\) and introduces no division. Averaging and Jensen give
\[
\frac{E\mathcal L_w(S)}{V}\le\theta
\le2\delta_w-\delta_w^2,\qquad 0\le\delta_w\le1.
\]
The same-source fourth normalization is precisely \((3V^2-E M_w^4)/(2V^2)\). No factor of two is lost by replacing a mixed-source deficit with this diagonal specialization.

## 3. Independent finite observer calculation

For the manuscript's \(b_z(S)=a_zF_z^{-1}\mathbf1_{\{z\in S\}}\), define \(Y=\sum_Sa_z\) and \(Z=b^{\mathsf T}Gb\). Then \(b\cdot F=Y\) exactly. If \(Y=0\), nonnegativity of \(a\) implies \(b=0\) on the realized set, so the stipulated zero branch is consistent. If \(Y>0\), positive definiteness gives \(Z>0\). Thus the variational inequality and Cauchy–Schwarz yield
\[
(EY)^2
\le E(Y^2/Z)\,EZ
\le E\mathcal L_w(S)\,EZ
\le V\theta\,EZ.
\]
All finite expectations are finite. The step remains valid if the native set is empty in an auxiliary formulation.

The exact entrywise calculation is
\[
EZ=\sum_{z,u}\frac{a_za_uG_{zu}}{F_zF_u}
                 P(z,u\in S)
\le\frac2V\sum_{z,u}a_za_uG_{zu}^{\,2}
=\frac{2\mathcal B_a}{V}.
\]
This uses only \(S\subseteq K\), nonnegative summands, and the sourced-plus-vacuum upper bound \(P(z,u\in K)\le2G_{zu}F_zF_u/V\). The bound includes \(z=u\); the factor two is an allowed upper bound there even though the exact one-visit expression is sharper. Ordered repeated marks were already included in the source averaging. The bubble is the entrywise square of \(G\), not \(G^2\) as an operator.

Both \(F\) factors and the original source variance cancel. Consequently
\[
m_a^2\le2\mathcal B_a\theta
\le2\mathcal B_a(2\delta_w-\delta_w^2)
\le4\mathcal B_a\delta_w.
\]
This proves the displayed coefficient and the stronger quadratic-defect form of NB2. It requires no comparison of source distributions, no positive native one-hit lower bound, and no signed-observer matrix domination.

For \(\mathcal B_a>0\), put \(x=m_a^2/(2\mathcal B_a)\). The derived inequality gives \(0\le x\le2\delta-\delta^2\le1\). Since \(0\le\delta\le1\), \((1-\delta)^2\le1-x\) gives NB11 with its stated direction. The elementary \(1-\sqrt{1-x}\ge x/2\) supplies the second inequality. If \(\mathcal B_a=0\), the diagonal terms \(a_z^2G_{zz}^2=a_z^2\) force \(a=0\), already covered.

The finite-region corollary \(a=\mathbf1_D\) is valid subject to the standing \(F>0\) support condition, automatically satisfied on the connected actual critical lattice. No asymptotic premise enters this specialization.

## 4. Infinite-volume and observer limits

The manuscript correctly imports NP's fixed-source construction instead of treating global component events as cylinder events. Its dependency is the previously established local current convergence and almost-sure finiteness obtained from the double-vacuum law by the bounded local fixed-source parity transformation. The determining record includes first-current parity, not just the positive union support. This supplies total variation of the native finite-set law after localization in a fixed cube. Those are inherited inputs, not new uniform arm bounds.

At fixed source scale, first keep a finite endpoint source and take the genuine free outer-box limit. The limiting spin marginal on each finite observation set retains full support by finite energy. Potentials, moments, and finite Schur matrices converge without an infinite matrix inverse. The native component law and its coupling pass by the preceding localization. Bounded deterministic-set prediction energies allow averaging.

Next remove the source cutoff under the same infinite current kernel. The exact endpoint-law total variation error is \(1-V_{w^{(R)}}/V_w\); it includes ordered diagonal pairs. Source fields and fourth moments converge by the deterministic \(\ell^1\) tail. For a fixed finite observer, its limiting positive potentials can also be used directly in the established infinite NP inequality. This preserves the same original native law, not a collision-conditioned law or a renormalized restriction to a source window.

Finally let the observer cutoff increase at that fixed source scale. Nonnegative summable \(a\) gives
\[
E\sum_{S}a^{(L)}\uparrow E\sum_{S}a,\qquad
\mathcal B_{a^{(L)}}\uparrow\mathcal B_a\le(\sum_z a_z)^2.
\]
No summability of \(a/F\) is needed: every inverse-potential test was made on a finite observer set before this limit. Only after these operations may the source scale run through the specified selected radii. The proof claims neither a uniform free-box threshold nor an interchange of the growing-source scale with the outer limit.

## 5. H/SQ normalization and the complete Gaussian bubble

The H condition has one fixed constant, allowed in every subsequent bound. Choosing a fixed small \(\varepsilon\) with \(C_H\sqrt\varepsilon\le1/2\) forces at least half the H mass into the annulus above \(\varepsilon N\). The MMS shell comparison then gives \(\chi_N\asymp NH_N\). Together with the retained lower bound \(H_N\ge c\sqrt N\), this gives \(\chi_N\ge cN^{3/2}\). The upper estimate \(\chi_m\le CmH_m\) gives the inner ratio exponent \(3/2\) for \(m\ge1\); the lower bound on \(\chi_N\) controls the separate \(m=0\) term.

MMS and axial monotonicity therefore yield NB12 at every such \(N\), both inside and outside its radius. The SQ history bound independently places the SQ radii in this H-regularity class with an enlarged fixed constant. This is inclusion in a class defined by an inequality; it is not an intersection theorem for two separately chosen record sequences. An arbitrary subsequence, including a hypothetical Gaussianizing one, need not be H-regular.

For the original full Gaussian observer/source, completing the square gives the exact shifted Gaussian expression in the text. The bound on its lattice sum is uniform in the half-integer or real center. Thus
\[
\mathcal B_{w_N}\le CN^3\sum_d
 e^{-|d|_2^2/(4N^2)}G(d)^2.
\]
I checked the three contributions separately:

| Region | Contribution after the exterior \(N^3\) factor |
|---|---|
| \(d=0\) | \(CN^3\le C\chi_N^2\). |
| \(1\le\lVert d\rVert_\infty\le N\) | Shell size \(O((r+1)^2)\) times \(C\chi_N^2N^{-3}(r+1)^{-3}\), giving \(C\chi_N^2\sum_{r\le N}(r+1)^{-1}\). |
| \(\lVert d\rVert_\infty>N\) | \(G(d)^2\le C\chi_N^2N^{-6}\) and the complete remaining Gaussian sum is \(O(N^3)\), giving \(C\chi_N^2\). |

Consequently NB13 has the stated \(1+\log(2+N)\), with no discarded diagonal, no truncated Gaussian tail and no changed endpoint weights. Applying NB2 with \(a=w_N\) and dividing by \(\chi_N^2\) proves NB3.

The final second-moment statement is also correct. Here \(\lambda_N=\sum_z w_N(z)G(z)\) is the retained BR Gaussian potential maximum: \(F_N(z)\le\lambda_N\) and \(\lambda_N\asymp\chi_N\). The two-visit upper bound gives
\[
E\left(\chi_N^{-1}\sum_Sw_N\right)^2
\le \frac{2\lambda_N^2}{V_N\chi_N^2}
       \sum_{z,u}w_N(z)G(z-u)w_N(u)
=\frac{2\lambda_N^2}{\chi_N^2}\le C.
\]
The same full Gaussian source appears in the middle sum, so its exact value is \(V_N\). This uniform bound alone does not imply uniform integrability of these squares or convergence in \(L^2\).

## 6. Attribution, consequences and unresolved original target

NA13–NA16 already contain a square-root-defect bound on native mean mass under their additional two-sided critical power assumption, including endpoint logarithms and a conditional log-cubed certificate. The manuscript's attribution is accurate. The earlier two-native capacity estimate uses a different collision experiment and produces a fourth power of the mean. NB does not advertise either historical mechanism as new.

The independently checked contribution is the explicit finite arbitrary nonnegative observer cancellation, with the sharper NP quadratic-defect expression, and the full Gaussian ordinary-bubble consequence on the established H/SQ class without assuming a two-sided critical power law. I make no general priority claim for that formulation.

The precise lower-bound consequence is conditional: a susceptibility-normalized native mean bounded below gives \(\delta_N\ge c/[1+\log(2+N)]\). Such a mean lower bound has not been proved. Conversely, native normalized mass vanishes in \(L^1\), hence in probability, under the stronger rate hypothesis \(\delta_N\log(2+N)\to0\), not under \(\delta_N\to0\) alone. Even the conditional logarithmic lower bound tends to zero and does not furnish a positive limiting fourth deficit.

The augmented diffuse mass may lie in \(K\setminus S\); the native inclusion and upper two-visit bound do not reverse that loss. Nothing here identifies the native law with an ordinary-fold allocation or proves a positive same-past connector \(\Gamma\), a full posterior degree tail, or any of O1–O5. All original amplitude and conformal-limit obligations remain open.

This review requested no author change. Only scratch source reading, deterministic byte hashing and the present review pair were performed. No existing frozen artifact or repository file was modified.
