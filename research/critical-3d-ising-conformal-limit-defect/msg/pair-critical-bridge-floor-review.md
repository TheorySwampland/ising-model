# Independent review of the critical support-bridge floor

Research date: 2026-10-08. Reviewed source: [A polynomial critical support-bridge floor](pair-critical-bridge-floor.md). Verdict: **PASS**, with no required mathematical correction, for source SHA-256 `a435f8f5f9e9d3e4c126db01489cea3677c8c990966792fff0dd48db43a49bae`.

The proof establishes, uniformly over every original pair \(a\in S_{1,R}\), \(b\in S_{j,R}\),

\[
\mathcal L_R(a,b)\ge cR^{-8},\qquad
\sum_{e\in W_R}\Lambda_{R,e}\ge cR^{-8},\qquad
\delta_R(0;W_R)\ge cR^{-27}.
\]

Its ordinary-leg bound also applies to the actual independent sourced and vacuum current laws through the credited support-bridge identity. The source weights, physical window, and cooling coordinates remain those of the original problem. These conclusions do not establish a nonzero continuum fourth amplitude or complete the bulk non-Gaussian task.

## Version and independence

This review branch first received the complete manuscript after its initial freeze at SHA-256 `45608bccf8e64dfc0cda067f35024588936154eb44bded81dc680b3b84e2bded`. The reviewer read and independently reconstructed all 24 tagged equations and their proofs, including the original \(R^{-16}\) ordinary-leg and \(R^{-43}\) charged conclusions. That complete audit found no required correction. The review was held before final acceptance while the authors prepared an explicit improvement.

The authors then supplied the present frozen hash and an exact delta. The reviewer verified the hashes of both versions, compared their complete difference, and independently reconstructed the changed axial decrement and auxiliary-depth proof in (12)–(16), together with every resulting exponent and provenance change. The unchanged reflection, switching, path geometry, source averaging, and accepted-interface applications retain the completed full-proof audit. Thus the present verdict covers the complete current manuscript, rather than only its improved exponents.

The reviewer did not participate in developing either version. In particular, the research lead, bulk-bridge lead, compact-contact lane, and collective-response lane are development contributors; their checks were not treated as independent proof evidence. The review branch's scoped readers `sampling_check` and `navigation_sparse_graph` independently checked the relevant portions after the first freeze and checked the explicit final delta. Their checks agree with the reviewer's reconstruction. No correction was requested or incorporated on this branch's behalf.

## Accepted interface

The following existing results were read at their stated interface scope and retain their attribution. This review does not claim to reprove them.

* [The fixed original collar](../work/fourth-monotone-response.md#fixed-source-excluding-geometry) supplies the already chosen cubical union \(P\), the support distances at least \(10\eta\), and the unchanged thick collar \(\operatorname{dist}_\infty(x,\partial P)<3\eta\).
* [The critical pointwise envelopes](../work/collective-response-transfer.md#critical-quantitative-consequence), equation (12), supply the homogeneous infinite-volume lower bound \(c_0(1+\|x-y\|_\infty)^{-2}\) and upper bound \(C_0(1+\|x-y\|_\infty)^{-1}\). Their all-direction scope is sufficient. No lower estimate at an arbitrary finite-box boundary is used.
* [The finite allocation theorem](../work/replica-localization.md#allocation-law), equations (6)–(7), applies to the product of the two induced ferromagnetic partition functions with a modular allocation field of either sign.
* [The physical derivative and actual current identity](../work/pair-current-bridge-response.md#original-collar-and-tangent-coordinate), equations (CB15), (CB15d), and (CB16), supply fixed-scale local differentiability, the actual infinite-current law, and the exact tangent factor.
* [The charged-leg critical refinement](../work/parity-charged-leg-response.md#critical-spatial-refinement), equation (14), supplies the original-weight inequality \(\delta_R(0;W_R)\ge cR^{-11}(\sum_e\Lambda_{R,e})^2\). Its source definition and unchanged thermal coordinate were also checked directly.

The definitions in (1)–(3) agree with these interfaces. In particular, \(\Lambda_{R,e}\) is a sum of logarithmic physical-edge derivatives with the original normalized pair weights, without correlation reweighting.

## Reflection

Equations (5)–(10) are valid in the asserted finite symmetric free boxes. For the bond reflection, the two within-half interactions become \(2\beta_c(s_xs_y+d_xd_y)\), and each plane-crossing interaction is \(\beta_c(s_x^2-d_x^2)\). With \(S=\{d\ne0\}\), the latter gives the allocation factor \(\exp(-2\beta_c|S\cap\{x_1=0\}|)\) after removing one allocation-independent factor. This agrees with the exact weight (7); its negative coefficient is harmless because the factor is log-modular.

Conditional on the allocation, \(F_{xy}\) is a nonnegative induced-ferromagnet correlation, extended by zero when a label is absent. It is increasing in \(S\). Conditional GKS applied to \(\sigma_x\sigma_z\) and \(\sigma_z\sigma_y\) gives \(F_{xy}\ge F_{xz}F_{zy}\). The same inequality holds when a label is absent or repeated. Allocation FKG then gives \(T(x,y)\ge T(x,z)T(z,y)\).

Reflection symmetry yields \(H_\theta=2T\), so the multiplicative coefficient in (10) is exactly \(1/2\). The same conditional representation gives \(H_\theta\ge0\). Fixed-label free exhaustion passes these bounded local moments to the accepted critical state; no infinite allocation law is needed.

The claimed one-step coordinate monotonicity follows directly. For a nearest-neighbor step away from a fixed source in one coordinate, the midpoint bond plane places the source and the nearer point in the same half-space. The sign \(H_\theta\ge0\), followed by translation and cubic symmetries, compares precisely the two required correlations. Iteration gives monotonicity in the absolute coordinate separations. There is no appeal to an unproved off-axis convexity assertion.

## Axial decrement

For (11), reflection of \(F=\sigma_0-\sigma_{e_1}\) about \(x_1=(m+2)/2\) gives the quadratic form

\[
\langle F\theta F\rangle
=g_{m+2}-2g_{m+1}+g_m.
\]

For every \(m\ge1\), both labels of \(F\) lie strictly on one side of the plane. The supplied site-plane conditioning argument and bond-plane positive-square expansion establish finite-volume reflection positivity for both parities of \(m\). Passing fixed-site moments to criticality proves \(d_m\ge d_{m+1}\ge0\) for \(m\ge1\).

The strengthened (12) is correct. Since \(g_m\le C_0/(m+1)\), the choice \(N=\lceil2C_0/g_m\rceil\) has \(N\ge2(m+1)\) and \(g_N\le g_m/2\). Telescoping and decreasing decrements imply

\[
\frac{g_m}{2}\le(N-m)d_m,
\qquad
N-m\le\frac{2C_0+1}{g_m}.
\]

The displayed \(c_1=[2(2C_0+1)]^{-1}\) therefore gives \(d_m\ge c_1g_m^2\). Inserting the accepted lower envelope also recovers the older \(c(m+1)^{-4}\) estimate. No assumption on a critical exponent enters this step.

## Auxiliary depth

The new depth selection in (13) is well-defined and uniform. Since \(1+D=2M_0\), its deterministic level is \(h=c_0/(4M_0^2)\). The envelopes give

\[
h\le g_D\le\frac{C_0}{2M_0}.
\]

Consequently \(m_*:=\lceil C_0/h\rceil\ge M_0\), while the upper envelope gives \(g_{2m_*+1}\le C_0/(2m_*+2)\le h/2\). Thus an eligible depth exists and \(M\le m_*\le CR^2\). Also \(M_0\le(2B+3)R\) for \(R\ge1\), so

\[
h\ge\frac{c_0}{4(2B+3)^2}R^{-2}.
\]

The minimality step has no missing boundary case. If \(M=M_0\), then \(g_{2M-1}=g_D\ge h\). If \(M>M_0\), ineligibility of \(M-1\) gives \(g_{2M-1}>h/2\). Hence \(g_{2M-1}\ge h/2\) in both cases.

Every decrement index in (14), including \(M\), lies in \([1,2M-1]\): the assumptions \(M\ge2BR+2\) and \(n\le BR\) suffice. Coordinate monotonicity and (12) therefore give \(d_k\ge c_1h^2/4\) at every required index. In particular,

\[
H_\theta(a,z)\ge\frac{c_1}{4}(n+1)h^2,
\qquad
H_\theta(w,u)\ge\frac{c_1}{4}h^2.
\]

For (15), the actual transverse distance is at most \(BR\le D\), so its homogeneous lower envelope is at least \(h\). Increasing its transverse coordinate separations from zero gives \(G((2M+1,\alpha-\xi))\le g_{2M+1}\le h/2\). The middle factor is consequently at least \(h/2\). This uses only the already proved coordinatewise monotonicity, with no diagonal reflection comparison.

Applying (10) twice yields the explicit valid lower bound

\[
H_\theta(a,u)
\ge\frac{c_1^2}{128}(n+1)h^5
\ge c(n+1)R^{-10}.
\]

This verifies (16), including \(n=0\), \(M=M_0\), and \(\alpha=\xi\). In the last case \(z=w\), which is permitted by the repeated-label form of (10). The depth is chosen only after the homogeneous infinite-volume inequalities have been established. For each fixed \(R\), it is finite. It neither modifies an original source or window edge nor requires an exhaustion estimate uniform in growing \(R\).

## Physical response

For (17), under the finite current pair with sources \(\{a,b,u,v\},\varnothing\), each total-support component contains an even number of sources. Switching expresses \(G(a,b)G(u,v)/G(abuv)\) as the probability that the indicated pairing is feasible. Its complement is exactly the disjoint union of the two separate crossed partitions counted by \(p_1,p_2\). The all-four-connected partition contributes equally to the two crossed pair products. Thus the covariance has coefficient one times \(G(abuv)(p_1+p_2)\), and the crossed determinant has coefficient one times \(G(abuv)(p_1-p_2)\), as written.

The absolute determinant is bounded by the covariance. Fixed-local-moment exhaustion and the accepted physical tilt derivative then give (18), with its exact positive denominator \(G(a,b)\). The auxiliary finite four-source current law used in this calculation is not substituted for the actual pair-current law appearing later.

On the specified coordinate-monotone path from \(a\) to \(b\), each oriented edge separates \(a\) and \(b\) into the required sides of its midpoint plane. Both comparisons \(G(b,v)\ge G(b,u)\) and \(G(b,v)\ge G(b,a)\) follow from the already proved coordinatewise monotonicity. Consequently the determinant is at least \(G(a,b)H_\theta(a,u)\). Division by \(G(a,b)\) cancels the original pair normalization exactly and gives (19), without an extra inverse power of \(R\). The source-excluding collar guarantees four distinct physical labels for all sufficiently large \(R\).

## Original collar

The path geometry in (20)–(21) works for the previously fixed \(P\), with no convexity, thin-neighborhood, or source-alignment condition. The coordinate-monotone three-leg path stays in a uniform \(BR\) box and must meet \(R\partial P\) because its endpoints lie inside and outside \(RP\), respectively.

At a boundary meeting \(q\), each endpoint is at least \(10\eta R\) away in sup norm, so at least that much path arclength is available on each side. The edge midpoints at arclength distance at most \(\eta R\) from \(q\) lie within sup-norm distance \(\eta R<3\eta R\) of \(R\partial P\). For large \(R\), there are at least \(2\eta R-1\ge cR\) such midpoints. Their edges are distinct because the full coordinate-monotone path is self-avoiding. They belong to the original \(W_R\), regardless of holes or multiple components of \(P\).

On each of the at most three straight legs, \(n_e\) runs through consecutive integers starting at zero. Every depth therefore occurs at most three times on the full path and on its selected subset. The ordered values \(r_k=n_e+1\) satisfy \(r_k\ge k/3\); hence their sum is at least \(N(N+1)/6\ge cR^2\). Combining this with (19) gives \(R^{-10}R^2=R^{-8}\). Nonnegativity of all remaining physical derivatives extends the estimate from the selected edges to the complete original window.

This lower bound holds for every original source pair with one constant before any source average is taken. Averaging afterward preserves the total mass one of each original \(\rho_{i,R}\). The other two source coordinates retain their independent sums of mass one in the fourfold mixture. Equations (4) and (21) therefore contain no source-selection loss, conditional source law, or correlation reweighting.

## Current interpretation and charged response

Equation (22) is the stated application of the accepted actual-current result, not merely a claim about limiting finite-volume event probabilities. That interface identifies independent infinite sourced and vacuum currents, with their individual exact normalizers, and the complete root record needed to measure removal of a whole physical support edge. The count \(N_{W_R}\) concerns all copies of that edge; it is neither path length nor current multiplicity. The fixed-\(R\) and fixed-source scope of the accepted construction is sufficient for each application here.

At criticality, tangent cooling has \(-\partial_uJ_e=a_c=t_c/(1-t_c^2)\) on the window. Therefore

\[
a_c\mathcal L_R(a,b)
=\mathbb E_{\beta_c}^{ab,\varnothing}N_{W_R}(a,b).
\]

The factor is positive and independent of \(R\). Equation (23), including its unchanged original source mixture, follows with exponent \(-8\).

The charged input uses exactly the \(\Lambda_{R,e}\) of (3). Its application gives

\[
\delta_R(0;W_R)
\ge cR^{-11}(cR^{-8})^2
\ge c'R^{-27},
\]

which verifies (24). The physical-cooling logarithmic response differs by the same fixed tangent factor at the critical endpoint. The common source normalization is constant along coupling changes and therefore disappears from the logarithmic derivative. The introduction, boxed conclusions, local-response estimate, bridge estimate, and physical-coordinate remark consistently use the improved exponents.

## Scope

The manuscript proves an endpoint lower bound in the unchanged original law and window. It does not infer that bound from integrated loss, alter the prescribed cooling staircase, or claim that the resulting lower bound remains nonzero at continuum normalization. It does not assert a new critical exponent or a bulk non-Gaussian limit. The development paragraph correctly attributes the stronger decrement and depth choice to development contributors, distinct from this post-freeze review.

This review wrote only this new file. No source manuscript, canonical output, shared navigation, source profile, window, staircase, or commit was changed. No simulation, old verifier, or accepted-proof rerun was performed.

## Canonical transfer audit

Research date: 2026-10-08. Verdict: **PASS**, with no required correction, for the five frozen content files identified below. This is the original nonparticipating proof reviewer's complete correspondence and scoped-edit audit of the authorized canonical promotion. The preceding proof review remains intact as the exact 14,450-byte prefix with SHA-256 71ebd51bc68adb1c10d32de2b9ed90543852c4ab557b119825f584ebdeb12b8b.

The reviewer read the complete [canonical manuscript](../work/pair-critical-bridge-floor.md), compared the complete source-to-canonical difference, and read the complete differences between the five saved preimages and their corresponding changed files. The canonical file is new; its proof preimage is the previously accepted source. For the three existing work notes, the reviewer also read the actual changed paragraphs in their surrounding context. The review branch's scoped readers independently checked the complete canonical correspondence and the three pointer differences. Their findings agree with this audit. Development-side checks by the research lead and bulk-bridge lead retain their development attribution.

The original proof source at SHA-256 a435f8f5f9e9d3e4c126db01489cea3677c8c990966792fff0dd48db43a49bae was the accepted mathematical baseline. Its current [source file](pair-critical-bridge-floor.md) differs solely in the final review-status paragraph: pending review is replaced by the completed review, development-side readback, canonical destination, and this transfer-audit backlink. Every earlier byte of that source is unchanged. This accurately updates the proof's status without modifying its statement, derivation, or development credit.

The canonical manuscript preserves the full accepted proof, including all 24 tagged equations in their original order and every intervening argument. Outside the last provenance paragraph, its only differences from the current source are six destination-relative link rewrites: the original collar, critical envelopes, allocation theorem, local physical derivative, actual-current bridge identity, and charged-leg refinement now point directly to their neighboring work files. The canonical footer points back to the source and this review, explicitly retains the full-proof scope, and distinguishes development-side checks from the nonparticipating review.

Complete body comparison after those six link-path substitutions confirms exact correspondence up to the final provenance paragraph. All 177 displayed and inline mathematical spans also match the accepted source byte for byte, and the equation tags are exactly (1) through (24). This file comparison supplements the full manuscript read; it is not a new proof check or a rerun of an earlier verifier.

The transferred content therefore retains the original four profiles and normalized source weights, the already fixed arbitrary cubical union and thick collar, the local physical coupling derivatives, the finite-label exhaustion order, and the actual independent sourced/vacuum current interpretation. In particular, the stronger decrement and deterministic-level auxiliary depth are present in full, as are the switching determinant, three-leg depth sum, normalization cancellation, and charged transfer. The \(R^{-8}\) ordinary-leg and support-bridge floors and \(R^{-27}\) charged endpoint floor have not been weakened, strengthened, or detached from their hypotheses by the transfer.

The three scoped pointer edits are correct:

* [Charged-leg response](../work/parity-charged-leg-response.md#scope-and-provenance) adds exactly one paragraph after its existing current-bridge pointer. It states the original-weight \(R^{-8}\) leg-sum floor, inserts it into that note's unchanged equation (14), and obtains \(\delta_R(0;W_R)\ge cR^{-27}\). The paragraph distinguishes the subsequent endpoint result from the earlier integrated certificate and retains the unresolved continuum-amplitude qualification. All pre-existing text and mathematical expressions in that file are unchanged.
* [Current bridge response](../work/pair-current-bridge-response.md) adds exactly one paragraph after its introduction. It correctly covers every original pair's actual critical support-bridge expectation and the unchanged weighted ordinary-leg sum, then states the charged \(R^{-27}\) consequence in the same collar. The only other edit changes the introduction's final stale sentence from a globally open endpoint statement to the precise historical statement that this note alone did not supply a polynomial endpoint floor. The existing current identities, exact normalizers, \(CR^5/L\) approximation, and finite cubic cooling counterexample remain unchanged. The new paragraph expressly preserves the finite test's scope.
* [Fourth monotone response](../work/fourth-monotone-response.md) adds exactly one paragraph after its previous charged-cut endpoint pointer and before the fixed-geometry section. It gives the correctly converted physical response \(\mathcal R_R(0)/Q_R(0)\ge cR^{-27}\) and the \(R^{-8}\) ordinary-leg/current estimates. It retains the four profiles, collar, cooling coordinates, and staircase, and explicitly does not move the large mean-value response of its equation (9) to the endpoint or claim a nonzero continuum fourth amplitude. All pre-existing text and mathematical expressions in that file are unchanged.

Every new pointer resolves to the canonical file. The six canonical input links and their anchors resolve to the same accepted interfaces as in the source. The source, canonical, and review backlinks resolve, and this heading supplies the advertised canonical-transfer-audit anchor. No scope, normalization, source, window, or theorem correction is needed.

The exact content snapshot reviewed for this transfer is:

* [Canonical manuscript](../work/pair-critical-bridge-floor.md): SHA-256 215cb75eeb7838fe42e1e16d2b29d60d6d43da1936414e0fd4585ad0e0fcdf3d.
* [Proof source](pair-critical-bridge-floor.md): SHA-256 ca3cdb947d600f237ed86f953db09a2632caff9c1edc02da4ab01f8451169f5b.
* [Charged-leg pointer](../work/parity-charged-leg-response.md): SHA-256 6d3d183b029d98b1b05ed7403aa4d8a93eab206f48e4a86c7d6c48cc470aac7c.
* [Current-bridge pointer and introductory qualification](../work/pair-current-bridge-response.md): SHA-256 21901effc4b6d39bfb87d85117f04972334795779e391a3a8d0a9ac6d3c0151d.
* [Thermal-response pointer](../work/fourth-monotone-response.md): SHA-256 45c72580ef6f7211fb8936538d76e2ad7065f0d472831eb3f90ec06eab6d788e.

The saved preimages were also hash-verified. The charged, current, and thermal notes had SHA-256 cd4da5d9e0636101df51f99ffd3a2a46518d05a24a9c2fe9d1c74db494e9d333, 410e3aad2d0c13bf56f33a86a0dfb67cf8c56dfe7a436b802c8bcafbc82ecd8d, and 524db287a39e4defd2230428c02791981f960732d94ba5408464937a4cdb0f82, respectively. These identify the exact comparison scope without asserting an audit of unrelated concurrent work.

This audit appends only this section to the existing review. Its prior bytes are preserved; no seventh audit file was created. No source, canonical, pointer, shared-navigation, or commit edit was made by this reviewer. No old accepted dependency was reproved, no simulation was run, and the bulk non-Gaussian task remains outside the proved endpoint conclusion.
