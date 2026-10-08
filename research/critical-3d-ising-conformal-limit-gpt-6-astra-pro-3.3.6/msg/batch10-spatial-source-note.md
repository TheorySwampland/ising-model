# Batch 10 spatial-source handoff

Unit: Ising 3.3.6. Developer: endpoint-bridge, with the coordinator's contribution to the all-diagonal extension. No earlier batch, index or source unit was edited. No commit or forum post was made by this contributor.

Manuscript: [batch10-spatial-response-bridge.md](../work/batch10-spatial-response-bridge.md).

Initial mathematical freeze SHA256:

7dc941967e0078c8df1d5dd4ea29fc7f5270df44b7ca26745296a863cb2b32fb

Scope-clarified freeze SHA256:

0641de02966e56c4564150dd681b2bc580c459b22399727fdb7cf0dc1f738403

The only subsequent changes identify the exact source location as Appendix A.2, Proposition A.3, and state explicitly that the critical passage of (SP16) uses spin moments for its left side and the existing source-plus-vacuum record completion for its right side. Identity (SP15) is used at finite volume, without asserting a new two-sourced-current completion. All formulas are unchanged.

Final canonical manuscript SHA256:

2248a84855dd6701be418bc702c27ccd382d76c7f1eec271f9d3fb4cc6df2ad3

Status: the query contributor's [complete nonparticipant review](batch10-spatial-response-review.md) passed SP1–SP16 including SP9a without mathematical revisions. The final canonical update changes only the review metadata. The coordinator is a developer after contributing (SP9a), so its earlier reading is not counted as a nonparticipant review.

## Main result and its meaning

For the original full Gaussian source at every fixed real \(R\ge1\), the radius-\(R\) ball of observers and the original covariance normalization,
\[
\sup_{u:\,D_ucD_u\preceq I}A(u)
\asymp A_{\rm ad}\asymp A_{\rm unif}
\asymp\frac{\lambda_R^2}{R^3\mathcal B(2R)}.
\]
No power law, exact exponent, reflection positivity or radial correlation monotonicity is assumed for this statement.

The endpoint contribution proves a positive-definite mass lemma, a uniform cubic boundary-row lower bound and the comparison of the old uniform/Perron choices. The coordinator then observed
\[
D_ucD_u\preceq I\Longrightarrow cD_{u^2}c\preceq c
\Longrightarrow\sum_i u_i^2b_i^2\le\sum_i b_i.
\]
Endpoint independently verified this extension, including zero weights and singular covariance matrices. With the proved row comparison it bounds every admissible diagonal choice. It is a genuine boundary on this class of proposed refinements, not an obstruction to all physical queries or to other observer windows.

The same elementary mass lemma gives \(\lambda_R\asymp\chi_E(R)\). Hence the unresolved spatial condition is exactly, up to constants,
\[
\frac{\lambda_R^2}{R^3\mathcal B(2R)}
\asymp\frac1{N_R\sum_{x\in I_R}\nu_R(x)^2},
\qquad
\nu_R(x)=G(x)/\chi_E(R).
\]
The desired bound asks that this two-point mass not have an \(L^2\) concentration on a vanishing fraction of the observation volume. Mass doubling alone is insufficient.

## Current bridge: exact object and wrong direction

The classical source-plus-vacuum component identities, with exactly the same ordered source marks as the completed current construction, yield
\[
P(i\in K)=s_i,\qquad
P(i,j\in K)\le2G_{ij}\sqrt{s_i s_j}.
\]
Consequently two independent completed components satisfy
\[
P(K\cap K'\cap I\ne\varnothing)\ge A(u)/4
\]
for every admissible diagonal normalization. The manuscript reconstructs the finite two-visit comparison and handles repeated marks/zero-mass sectors. Existing full-component completion, rather than a new infinite-current assertion, passes it to the fixed critical summable source.

The classical disentangling comparison is
\[
\delta\le P(K\cap K'\ne\varnothing).
\]
Thus the lower collision bound does not imply a lower fourth-deficit bound. The two extra independent vacuum currents cannot be deleted from the event without another theorem. This is a calibration and failure record; the underlying random-current identities and the completed record law are credited, not claimed as new.

## Bounded primary intake

The directly checked primary locations were:

1. Duminil-Copin–Panis, [arXiv:2404.05700v2](https://arxiv.org/pdf/2404.05700v2), 10 January 2025, [fixed HTML](https://arxiv.org/html/2404.05700v2): Theorem 1.3 with its proof (1.14)–(1.19), the introduction's MMS comparison, and Theorem 1.8's Cauchy–Schwarz reduction to PDF (1.40), p. 8. The displayed pointwise bound applies below the sharp length, which is infinite at the target critical point. No complete new audit of Theorem 1.2's reflected-current proof was performed.
2. Aizenman–Duminil-Copin, [author's PDF dated 18 June 2020](https://www.unige.ch/~duminil/publi/20194dising.pdf): (2.13)–(2.14), printed pp. 10–11, and Appendix A.1–A.2 (Lemma A.1, Corollary A.2 and Proposition A.3), especially (A.10)–(A.13), pp. 49–50. The [arXiv version history](https://arxiv.org/abs/1912.07973) dates v2 to 18 June 2020. The fixed v2 arXiv PDF/HTML fetch failed in this window; the linked, dated author PDF was the text actually read. No assertion of byte identity between these two URLs is made.

The new spatial application of the first input is only
\[
\lambda_R^2/[R^3\mathcal B(2R)]\ge c/\mathcal B(2R)^2.
\]
It is not a uniform positive constant. The primary's exponent conclusion assumes exponent existence, and bubble divergence has the wrong role to replace the missing reverse Cauchy estimate.

The bounded search used “Ising random current lower bound truncated four point bubble diagram intersection probability same source” and “critical three dimensional Ising reverse Cauchy Schwarz susceptibility bubble finite volume non Gaussian lower bound,” followed only the two primary papers above, and stopped after the exact comparison direction was identified. It found no further same-source \(\delta\ge cA\) theorem. This is not a claim that none exists. The inaccessible AG83 full text was not searched again, no numerical experiment was run, and the old axial/spectral examples were not repeated.

## Frozen inputs and review targets

- Gaussian-source input canonical SHA256: 0fbd8b4b89148c296f70a4780185a1bfe14edff27be1926a6e76e501030b7939.
- Current/FK completion canonical SHA256: 7e80d21e1cb076158774b3f9e53ec958c41a4996ec57fb82668508a5b0c8eec5. Its earlier priority record for Ising 3.3.3 FE/ID remains in force.
- The complete review checked SP1–SP16 including SP9a; the tent-convolution Fourier sign, cover for noninteger radii, ties/zero coordinates in the boundary sector, covariance square positive definiteness, all-\(u\) singular-matrix argument, source-pair cancellations, and the critical fixed-source then \(\ell^1\) passage.

The original target is unchanged. No fourth-deficit constant, exponent, full-mesh limit or conformal covariance has been proved. The actionable conclusion is that the specified diagonal weighting freedom cannot overcome the spatial ratio, while the direct second-moment collision route needs a reverse physical comparison that was not found.
