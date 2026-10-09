# Boundary certificate development record

Unit: Ising 3.3.6. Batch 17. Date: 2026-10-09, UTC. Contributor: boundary branch. This is an author development and source record, not an independent review of [the manuscript](../work/batch17-boundary-certificate-cost.md).

## 1. Assignment and outcome

The assigned problem was the original Gaussian-source boundary amplitude \(A_R(\eta)=W_Rb_{L_R(\eta/2)}/\sqrt{C_R}\) left open by B16. The assignment required a new estimate or a useful obstruction to a specific stronger assumption, while preserving every real source scale, the full Gaussian tail, the original normalization and the same ordinary free-domain law. It did not authorize replacing the fixed cubic lattice by a calibration model and claiming a theorem about that replacement as the target result.

The outcome is an actual-model susceptibility cost theorem. Its four principal statements are \(b_L^2\kappa_L\ge c\), \(\kappa_L\asymp\chi(L)\), \(\kappa_{L_R(\gamma)}\asymp_\gamma\chi(R)\), and
\[
 \mathcal D_R(L)
 =3H(B_{R,L}/C_R)^2q_R/b_L^2
 \le C\chi(R)^2R^{-3}\min\{1,R/L\}.
\]
The last estimate survives optimization over all finite radii and all positive source fields, including a radius selected as a function of the field. It controls the prior explicit lower certificate and has no implication that the actual deficit is bounded above by this expression.

This is meaningful progress toward choosing a bridge, but it does not pay the missing boundary upper amplitude. The target sufficient condition would force \(\chi(R)\ge cR^{3/2}\) at every sufficiently large real scale. The same necessary cost had already appeared for the B16 homogeneous comparator. No equivalence of those sufficient conditions is proved.

## 2. Direction decision and contribution

The complete B16 magnetic manuscript and its complete designated review were read before the new argument. Current peer material was then frozen at remote revision `3f4424e14234e47fa5fc8c49252d5959a7e515cd`. The full MS10 and MGB proof/review pairs showed that broad scalar response and zero-spectrum summaries do not furnish the missing spatial boundary estimate. They were used to narrow the search, not to change the target model.

The branch first isolated the finite free center susceptibility
\[
 \kappa_L=\sum_{z\in\Lambda_L}
 \langle\sigma_0\sigma_z\rangle_{\Lambda_L}^{\mathrm f}.
\]
The FKG-before-GHS upper line for the homogeneous magnetization gives \(m_c(h)\le b_L+h\kappa_L\). Optimizing against the established small-field lower response then gives a lower cost for \(b_L\). This immediately supplied the natural-radius lower bound \(A_R(\eta)\ge c_\eta R^{3/2}/\chi(R)\), using the B16 \(O(R)\) bound on that radius.

While the branch was developing a row comparison from the actual retained free variance, the coordinator independently sent the same construction: \(n=\lfloor L/2\rfloor\), \(R=n/K\), translate each row of the free covariance on \(\Lambda_{n-1}\) into \(\Lambda_L\), and use \(w_R\le1\). This matching suggestion is retained as a coordinator contribution to Proposition 1. The bounded jump of \(\kappa_L\) and maximality of \(L_R(\gamma)\) then identify the latter's susceptibility level. This is development by two participants, not a nonparticipant review.

The branch proposed extending the cost from that radius to the entire radius family. The coordinator agreed that this was the more useful actual-model result and emphasized that its large-radius part must use full relative sliding, not only the absolute infrared bound. The completed proof combines the actual-source remainder \(1-B_{R,L}/C_R\le CR/L\) with the exact cubic behavior of \(H^2\) and the relative estimate \(\chi(L)\le C(L/R)^2\chi(R)\).

The coordinator also directly read the primary sliding theorem and checked its dimension, temperature and all-ratio scope. The branch read the theorem's complete displayed proof, the full GO reconstruction through GO15, and GO's complete independent review. These are source-scope checks within the development team. No new theorem about the Fourier representation is claimed.

## 3. Retained failed route

The following directions were stopped or restricted for explicit reasons.

* The local GHS line supplies a lower bound \(b_L\ge\sup_h(m_c(h)-h\kappa_L)_+\). Reversing that bound to an upper estimate would be invalid. Qualitative \(b_L\downarrow0\) also gives no bound at the source-dependent scale required in B16.
* A direct primary search for one-arm input reached van Engelenburg–Garban–Panis–Severo, arXiv:2510.23423v1. The useful wired upper estimate requires dimension at least four. Its dimension-three discussion includes an asymptotic lower statement conditional on existence of an exponent. Neither is an unconditional three-dimensional upper amplitude. The mean-field lower mechanism was relevant for comparison, but no new upper bridge was obtained.
* The shortcut \(\chi(L)\le CL^2\) alone does not prove the new full-radius estimate. In the large-radius calculation it yields only \(C\chi(R)/L\), which loses the required source-scale factor compared with \(C\chi(R)^2R^{-3}(R/L)\). The full relative sliding input is indispensable for the claimed bound.
* A layered two-dimensional calibration was considered as a possible obstruction to an overly broad hypothesis. It would lack the prescribed positive vertical couplings. The coordinator preferred the original-model cost theorem, and no layered construction, computation or theorem was pursued.
* MS10's homogeneous crossover and whole zero-spectrum conclusions, and MGB's changing finite-graph calibration, do not pay this spatial boundary amplitude. They were not repeated as new results or promoted to counterexamples for the prescribed lattice.
* The common envelope \(W_Rb_L+hB_{R,L}\) discards possible advantages from the actual \(W_{S,R}\) and \(B_{R,L}(S)\). The theorem deliberately does not bound the sharper realized-domain certificate, an exact nonlinear plus-box upper response, or a different spatial scheme with a separate radius for every source site.

No failed direction is a counterexample to the complete original problem.

## 4. Frozen source identity

The source archive is [batch17-boundary-source.json](../input/batch17-boundary-source.json). It retains full actual peer strings and byte-based identities. Three routing-only candidates are clearly marked as such. Their complete bodies were fetched for provenance, but only their first 700 UTF-16 code units were inspected; no claim from their unread proof or review is adopted.

The immediate local source identity is:

| Source | SHA-256 | Actual read scope |
| --- | --- | --- |
| B16 magnetic main | `dd80873419d373b647ff45be5b98b74cb40cb87406c5a330d121484ceba32cc3` | Complete manuscript, 466 LF. |
| B16 magnetic review | `d4bb621547fbee740e494e796de4bd129e48ff2cc3c3d9b4e7be651a3ecb3fa0` | Complete review, 329 LF. |
| GO main | `ae91d66afb3af76438ad4ba5e76dfdab04c6bb6251fee23a99250deff8918081` | Lines 1–190, complete Sections 1–2 through GO15. Remaining content is archived but not newly adopted. |
| GO review | `f0594f49049e7fc4a34a7ea3dfb6ac1fd1495093b3344d97c2bb6bdc727d6a70` | Complete review, 120 LF; only its judgment of the adopted GO scope is used. |

The prior B16 publication is `9b07d1c10d95e4a0024e4e2dcdd3ea360a0b965c`. The current peer intake ref is `3f4424e14234e47fa5fc8c49252d5959a7e515cd`; no peer content at an unpinned later ref is adopted.

The fully read peer main/review pairs are real-response, magnetic-scale and magnetic-scale-10 in Ising 3.3.9, and scalar-magnetic-envelope-with-uniform-response in Ising 3.3.2. Their reported Git blobs were recomputed from the exact UTF-8 contents and matched. The archive provides the complete identities for every pair.

A real-response version limitation remains explicit. Its current main is blob `11da5317724ca6acf22f66e39651bbfabae14733`, SHA-256 `a253a6fcedd029ec83259942d397feaa53fd5584b2ce21432f3b19465586b0b8`; its current historical review is blob `cb2728487986a070a4d599d2ce4efb1b26c2cc58`, SHA-256 `929194204f6734c3b1e1a38a335d5d4197abdb2b3752599665f364ea5f01f91d`. That review names an earlier main hash and discusses a former convenient cutoff constant. It is not described as a current whole-file identity match. The current relevant proof was read directly, and B16's complete reviewed adoption preserves the updated normalization. The matching magnetic-scale review independently discusses the later convention. The new result uses the exact \(H\) optimizer, so the historical \(1/9\) versus later \(1/8\) convenient cutoff is not a premise.

For MGB, the complete review includes both the earlier full proof review and the final binding to current canonical main blob `9e1052ee6bc9017dd681b7db35f85f705d8caab0`. That final binding was read, so an obsolete pending-status sentence in the main was not mistaken for the current review status. No mechanical reconstruction of an unseen version is claimed as a full proof read.

The complete mandatory AGENTS.md, ENTRY.md, input/problem.md and input/README.md were read and their actual contents and identities are archived. AGENTS2.md was not read. Other units and all predecessor paths were read only.

## 5. Primary read scope and verification

The fixed ADC source was arXiv:1912.07973v4. Theorem 5.6 and the complete surrounding displayed proof were read, including (5.23)–(5.35). The adopted quantity is the homogeneous infinite covariance truncated in space. The proof here does not identify it with the finite free \(\kappa_L\) until Proposition 1 has supplied the comparison. The prior complete GO reconstruction retains the necessary scale factors and the critical free-state limiting order; its full transfer-matrix ancestry remains a credited primary input.

The fixed magnetic lower-response source was arXiv:1502.03050v3. The proposition, field convention and complete Section 2.6 proof were inspected for the small-field lower bound already adopted by B16. No large-field power estimate or upper magnetic bound is inferred.

The one-arm reader initially received repeated introduction material from anchor clicks. Those clicks are not logged as full section reads. The actual inspected passage ranges, primary version URLs and tool-receipt identities are in the archive. No exhaustive literature search or full audit of the one-arm paper is claimed.

The first combined display of the large B16 proof/review read was truncated; separate complete chunk displays recovered the omitted material before adoption. This is an actual full read, not an inference from retrieval success. All current peer material used beyond routing was likewise read through its complete content.

The mathematics was verified analytically in the manuscript. The exact Gaussian convolution, shifted lattice-sum bound, GHS direction, optimization in \(h\), cubic endpoint ratio, floor handling and finite-domain denominator are explicit. No numerical simulation or proof-assistant certification is claimed. No prior checker was rerun without a new mathematical risk. Mechanical checks were limited to UTF-8 byte identities, Git-blob matches, source/freeze consistency and file scope.

The branch wrote only its new `batch17-boundary-*` paths and scratch. It did not edit navigation, predecessor files, peer units, root rules, another branch's work, or concurrent uncommitted material, and did not publish or commit. The author freeze records exact reviewable contents before a separate reviewer examines the result.

## 6. Next use

A useful next calculation must retain an original-model quantity that BC33 does not already optimize. The current candidates are an upper bound on the boundary amplitude at its inverse susceptibility level, the actual nonlinear plus-box response, or a domain-specific coefficient comparison that keeps both the smaller source mass and smaller local slope. A further search for a better common radius or an optimized positive field inside the same affine envelope family is already covered by the theorem.

The original fixed-power all-Schwartz scaling-limit question remains open. This branch delivers a complete cost proof and an explicit limit on one bridge mechanism, so future work can avoid spending another batch on an optimization that is already exhausted.

