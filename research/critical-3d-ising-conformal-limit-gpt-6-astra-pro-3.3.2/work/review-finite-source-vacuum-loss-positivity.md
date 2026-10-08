# Reconstruction review of the at-most-three-source averaged loss

Date: 2026-10-08 UTC. Reviewer: frontier_intake. Mathematical verdict: PASS for TS1--TS16 in the exact raw manuscript identified below. No mathematical correction is required. One scope-wording clarification is recorded in Section 8 and accepted by the coordinating investigator for the later canonical version.

## 1. Role disclosure and exact review boundary

I did not author this TS manuscript, its support-reduction proof, or its written three-point clearing derivation. I did, however, previously communicate the two-source weighted-Gamma calibration and its domain-monotonicity observation to the coordinating investigator, and I proposed the unproved quantitative Gamma-increment candidate discussed in TS Section 7. I am also the author of the earlier SM decomposition. Those are genuine input contributions. This record must not be advertised as a review by someone wholly uninvolved in the mathematical input chain.

I independently reconstructed every displayed TS identity and the full support-reduction argument from the actual complete text, including its new uses of the fresh complement law. This is a complete reconstruction of the new manuscript with the foregoing prior-contribution disclosure, not independent certification of my own earlier SM derivation. The author of TS is occupied_proof_review. The separate four-source addendum is outside this review's mathematical verdict and requires its own complete assessment.

The complete raw text, including Sections 1--8, all TS1--TS16 displays, the nonessential repeated-mark calibration, the three finite numerical values, limitations and source footnotes, was read through all 238 LF. The exact raw identity is:

- Title: Positive averaged vacuum loss for at most three source locations.
- Actual immutable Git blob: 6bbff4ef5ffc0e92adb4eb940265a9377515e767.
- 18,368 ASCII bytes / 238 LF.
- SHA-256: 731a726afdfe4bbab51d7b1568fe8d8a6e022a57dbd608ccd208ae09387a4c9f.

The actual blob was fetched read-only and all byte/LF/hash identities independently recomputed. This report does not yet bind any later canonical text. Its raw-to-canonical map and complete rereading must be recorded separately.

## 2. Exact finite source and current conventions

TS2 uses the original free zero-field finite Ising covariance and the square inside the expectation. Each domain keeps exactly the surviving coefficients and inherited couplings. The two currents defining Gamma are independent original sourceless currents in that domain, not the original four-source collision currents. A physical root is included even when isolated. Extending a remainder covariance and a rooted Gamma by zero when a required endpoint/root is missing is consistent throughout.

I checked the complete-component factorization behind TS3 and TS4. After specifying the whole two-current record on C_z, every crossing edge has count zero and the untouched remainder contributes its original squared vacuum partition function. Conditional on that record, the remainder consists of independent sourceless currents with inherited couplings. Conditioning only on the vertex set preserves the same remainder law because the latter does not depend on the internal component record. This is exact conditional factorization, not an unjustified independent replacement.

The switching identity P^{00}(x connected to y)=G(x,y)^2 is valid on disconnected graphs and with zero couplings. The singleton pair-clearing identity is
E[G(x,y)-G_{H\setminus C_z}(x,y)]=G(x,z)G(y,z).
Its diagonal case has the physical endpoint present even though its pair source cancels. When a pair correlation is zero the raw identity still holds; no normalized zero-mass sourced-current law has to be introduced. Summing with nonnegative h_x h_y yields the exact mean variance loss in TS4.

Expanding Psi in TS5 gives precisely the ordered same-source B quantity of SM/SB:
sum_{z,w} f_z f_w [Gamma_z(H)-E_w Gamma_z(H\setminus C_w)].
The fresh Gamma on the remainder is computed in that remainder, with f restricted to it. There is no silent use of a current resampled in the full H.

## 3. Fixed-graph source monotonicity and the two-source calculation

For a realized removed component C, GKS gives the entrywise nonnegative kernel
K_C(i,j)=G_H(i,j)-G_{H\setminus C}(i,j).
For surviving endpoints this follows by cutting all interactions incident to the deleted vertices. For a missing endpoint it follows from nonnegative correlations. On the diagonal K_C(i,i) is exactly the indicator that i was deleted.

It follows directly that the quadratic loss for 0<=h<=f is nonnegative and at most the loss for f, pointwise in the same current draw. Squaring preserves this order. Since the vacuum current law is independent of the source coefficients, every Gamma_z is increasing in those coefficients on a fixed graph. Its degree-four polynomial has nonnegative coefficients, and Psi has degree five with nonnegative coefficients. This proves the precise source monotonicity used in TS7, without any claim of current event association or change-of-domain monotonicity.

For h=f-f_w delta_w, the w coefficient disappears from Psi_H(h) entirely. Therefore
Psi_H(f)-Psi_H(h)
=f_w Gamma_w^H(f)+sum_{z!=w} f_z[Gamma_z^H(f)-Gamma_z^H(h)]
>=f_w Gamma_w^H(f).
The f_w Gamma term is not subtracted a second time.

For h=alpha delta_a+beta delta_b with a!=b, the root-a deletion always removes the alpha spin. The remaining source variance is beta^2 if b survives and zero otherwise, even if the remaining graph has many other vertices or cycles. With g=G_H(a,b), the exact loss is
alpha^2+2alpha beta g+beta^2 1_{b in C_a}.
Its indicator has mean g^2. This yields TS8 exactly.

For an explicit coefficient check, that polynomial is
alpha^4+4alpha^3 beta g
 +(6alpha^2 beta^2+beta^4)g^2+4alpha beta^3 g^3.
Every coefficient is nonnegative. The b-root formula exchanges alpha,beta. If both source vertices survive in A, GKS gives g_A<=g_H. If just a survives, Psi_A=alpha^5 and the original a-root contribution is already at least alpha^5; the b-only and empty cases are analogous. A one-source weighted loss is alpha^5 whenever its source survives. This establishes TS9 for every deterministic induced A, including all absent-source cases. It does not establish a comparison for a separate external zero-weight root.

## 4. Support reduction and the strict three-source result

If supp f has at most three vertices and f_w>0, h_w=f-f_w delta_w has at most two. Every actual C_w contains w, so the source restrictions f|_{H\setminus C_w} and h_w|_{H\setminus C_w} are identical. Applying the deterministic TS9 after the realized domain has been specified gives
Psi_{H\setminus C_w}(f)<=Psi_H(h_w)
pointwise in that domain. Averaging requires no coupling or stochastic ordering of current samples.

Multiply by f_w, sum w, and use TS7. This gives
B_f(H)>=sum_w f_w^2 Gamma_w^H(f).
For each such w the scalar loss contains f_w^2 K_{C_w}(w,w)=f_w^2 and all remaining ordered quadratic terms are nonnegative. Thus every squared loss is at least f_w^4 and
sum_w f_w^2 Gamma_w>=sum_w f_w^6>0.
This proves TS1 and TS10 for arbitrary finite ferromagnetic graphs, including cycles, disconnected interaction graphs, zero couplings and support sizes one and two.

For a single isolated nonzero source, B=f_w^6, so the stated sharpness example is correct. The necessary condition that a hypothetical negative B example needs at least four positive source locations follows from this theorem alone; no negative four-source example is supplied. A later independently reviewed strengthening could sharpen that necessary condition, but it is not imported into TS retroactively.

The optional SB comparison is stated correctly. The actual identity is D E_Qhat M_f^2=4 A_f-6 B_f with 0<=A_f<=5F_*^2D. For support size at most three, M_f<=sum f<=3F_* gives a more elementary 9F_*^2 second-moment bound because G(a,a)=1 and all other contributions to F_a are nonnegative. Accordingly TS does not misrepresent its finite-support sign result as a new critical growing-support moment estimate.

## 5. The three-point clearing identities and their bounds

Take distinct a,b,c, with u=G_ab, v=G_ac and g=G_bc. Let C=C_a and g_C be the zero-extended covariance between b,c in H\setminus C. The singleton identity gives E g_C=g-uv.

The event b connected to c in the original double-vacuum record has probability g^2. If its component meets C, it is exactly C and contains all a,b,c, an event of probability p_3. Otherwise both endpoints lie in the unexposed remainder and their connection probability conditional on the complete C record is g_C^2. If either endpoint is deleted, that remainder probability is zero by the convention. Thus
g^2=p_3+E g_C^2.
This reconstructs TS11 directly with the true conditional remainder law.

Expansion yields E(g-g_C)^2=2guv-p_3. GKS gives 0<=g-g_C<=g. Therefore the upper square bound E(g-g_C)^2<=g E(g-g_C)=guv gives p_3>=guv. Jensen gives E(g-g_C)^2>=u^2v^2 and hence p_3<=2guv-u^2v^2. Permuting the distinguished root preserves guv and gives the maximum of the three squared pair products in TS12. All equalities and inequalities also cover zero correlations without division. These are same-graph identities and bounds, not comparisons of p_3 across domains.

For f=x delta_a+y delta_b+z delta_c, write s=yu+zv and A_0=x^2+2xs. The exact loss is A_0+L_Y, where
L_Y=y^2 I_b+z^2 I_c+2yz(g-g_C).
TS4 gives E L_Y=s^2. The required other moments are
E I_b=u^2, E I_c=v^2, E I_b I_c=p_3,
E[I_b(g-g_C)]=gu^2 and E[I_c(g-g_C)]=gv^2.
The last two follow because g_C vanishes when either endpoint is deleted. Squaring L_Y contributes 2y^2z^2p_3 from the indicator product and 4y^2z^2(2guv-p_3) from the covariance loss. Their net coefficient is y^2z^2(8guv-2p_3). All other mixed coefficients are the ones in TS13. The A_0^2 and 2A_0s^2 terms restore the source weight at the root. This proves the entire formula, including x=0 and y=0 or z=0 cases.

The independent derivation uses only TS3, component factorization and GKS; the optional q/T representation is not a premise.

## 6. Optional repeated-mark and exact finite calibrations

I separately checked TS14. The mixed fourth kernel for three b occurrences and one a is 2u, and for b,b,c,a it is 2gu. The other terms follow symmetrically, giving the stated cubic q_a(Y). For T_a(Y), four identical source marks produce u^2 or v^2. Three-one multiplicities have four ordered placements, each with the raw singleton-hit mass uv. Two-two multiplicities have six placements: two vacuum/vacuum and four bc/bc. Switching the latter to vacuum/vacuum inserts the necessary b-c connection; requiring the root a in that component gives p_3 in all six. No source-correlation denominator or extra arbitrary current event is inserted. Substitution into 3Gamma=2Fq-T reproduces TS13 at x=0.

I did not reuse the author's in-memory extension to the old SM code. I wrote a separate exact BigInt-rational verification program. It directly enumerates finite spin configurations for every induced-domain variance it needs, using the integer edge weight 2+sigma_u sigma_v at tanh J=1/2. It separately enumerates each of the two vacuum parity subgraphs and every allowed even-union support; an unforced edge has exact occupancy 1/4. Thus the unbounded count sum is performed analytically by parity factorization, with no integer-count cutoff or floating tolerance.

The complete current-case totals are 11, 68 and 11 for the three specified domains. Direct root-component averaging and TS13 agree as follows:

| Graph/source/domain | u,v,g | p_3 | E g_C | E g_C^2 | Gamma, both routes |
| --- | --- | --- | --- | --- | --- |
| Triangle, f=(1,2,3) | 2/3,2/3,2/3 | 1/3 | 2/9 | 1/9 | 11503/27 |
| Diamond ab,ac,cb,ad,db, f=(2,3,4,0), full | 11/14,5/7,5/7 | 85/196 | 15/98 | 15/196 | 579661/196 |
| Same diamond/source, delete d | 2/3,2/3,2/3 | 1/3 | 2/9 | 1/9 | 60796/27 |

Each probability sum is exactly one. The program also checks both equalities involving g_C in TS11. This independently corroborates all three numerical values in the manuscript. It is finite calibration, not evidence of general domain monotonicity or a substitute for the analytic proof.

The frozen reviewer program and complete output are separate text artifacts:

- Program: 3,748 bytes / 66 LF; SHA-256 615303e444919732304f0623e696adbd30262140c0fc593794cadee2ca24efa7; expected Git blob 97c07757e5f1bc0a5253694d5e0092197df0b5d3.
- Output: 1,241 bytes / 73 LF; SHA-256 95447ab4fb16e3a338c16de3c47467d3ecfd553703d38e51002094cbcea87aab; expected Git blob 513b6a851702ea13998e0b67f68f98a6009c100c.

These identities record the executed complete strings. They are not claims that those separate artifacts have already been stored remotely.

## 7. Domain increments and the unproved general condition

In TS15 all marked vertices survive. The polynomial P_x consists of TS13 with the -2y^2z^2 p_3 term removed. Every coefficient of u,v,g is nonnegative for x,y,z>=0. GKS therefore makes P_x(H)-P_x(A)>=0. Rearranging TS13 gives exactly the signed increment in TS15. The identity does not imply a sign for p_3(H)-p_3(A), nor for the full Gamma increment.

For the general source define Delta F=F_H-F_A and Delta q=q_H-q_A with the missing-root convention. SB5 gives their nonnegativity. The product difference is
F_H q_H-F_A q_A=F_A Delta q+q_H Delta F.
Using 3Gamma=2Fq-T, the proposed Gamma upper increment is equivalent to
T_H-T_A<=2F_A Delta q+(2+3C)q_H Delta F,
exactly TS16. The two-domain separate inequalities for T do not supply this difference estimate.

If the proposed Gamma inequality held uniformly, multiplying the original w-root expectation by f_z f_w and using E_w Delta F_z=G_zw F_w would give
B_f>=-C sum_z f_z q_z sum_w f_w G_zw F_w
>=-C F_*^2D.
This verifies the conditional implication while retaining D. Its premise remains unproved. This is precisely the candidate I had communicated earlier, not a new theorem proved by the TS author or by this review.

## 8. Wording clarification, scope and source readings

The raw Section 4 says that expectation and support reduction "remain essential." The proof does use them, but necessity of that proof route is not established. I recommended the narrower wording "are the steps used in this proof." The coordinating investigator accepted this purely expository clarification for the canonical version. It changes no formula, theorem or proof inference. In particular the raw does not need a mathematical correction.

The source-role disclosures in Section 1 are necessary. My independent reconstruction of the new support-reduction and three-point proof must not erase my prior contribution of the two-source calibration or my authorship of SM. Likewise, the author's earlier non-author review of SM/SB does not independently review the new TS text.

The following exact finite inputs were checked with their actual reading scopes:

- HP: research/critical-3d-ising-conformal-limit/work/current-hit-prediction.md at 96a3713d1d218cd7ff91208f6275fdaed3a4d859; blob 3c3876178ed92e47961d7ee0aaa6c2ab057ca9da; 23,256 UTF-8 bytes / 474 LF; SHA-256 d75ee9d401c23bdbf7189a3642e9bbc9fa2bf7f4db8860dbfbf0a10be8ab94cc. A previously exact-fetched full string was rehashed and matched; the complete clearing passage through 15b--15c and singleton identity 18 were freshly reread here. The manuscript was read completely in earlier work, but that is not relabeled a new full rereading.
- SM: own work/collision-mass-signed-remainder.md, published at 511bb633b9fea4a6377ec56cbca23174b99c7188; blob c979d46cbec1fa60fd524d72a55d55d31984e2a8; 22,621 bytes / 349 LF; SHA-256 38c157fcd538edac84f5ffe906a6ee1e164426a96bb7244f1793af0f892f3f07. This is my authored input. Its exact identity, law conventions and complete first finite clearing section had just been freshly read in the SO investigation; the identities needed here were independently recomputed, not claimed as a new non-author review of SM.
- SB: own work/collision-mass-vacuum-square-remainder.md at the same actual publication; blob 858e202d49151814556553d45359d31920710184; 19,282 bytes / 258 LF; SHA-256 a5c07848a409b68c72ddd7ee82c1ba417df84c640c688fe0e987f818b2d65a09. The complete canonical text was freshly fetched, read and hashed in this review. The finite clock/source monotonicity and B/A budget used by TS were reconstructed from its reproduced finite proof. Its unrelated critical and peer-orientation chains are not re-certified by this report.

Ordinary finite GKS and current switching are retained finite mathematical inputs; no fresh comprehensive primary-literature audit is claimed. No scope inference is based on a unit's status or a PASS label. The separate PO/PA, BG, BL and SO manuscripts are not hidden premises of TS1. No external current stochastic monotonicity theorem or current positive association is assumed.

TS is finite and has source support at most three. It does not provide the growing-support critical B budget, a lower collision quantile, a positive Binder amplitude, native odd-component energy or the original conformal limit. All these boundaries are correctly retained.

## 9. Decision and preservation boundary

The entire raw mathematical manuscript passes. The accepted canonical wording clarification, eventual navigation/provenance changes and exact final hashes require a subsequent complete canonical reread and comparison. The expected hashes of reviewer code and output identify explicit reproducible strings, not unperformed publication actions.

This reviewer made no remote write, repository-file edit or Forum action for this review. The raw author text remains frozen. The four-source addendum will be reviewed separately and is not included in this verdict.

## 10. Complete canonical reread and exact final binding

This section is a later final verification, not a change to the frozen raw review reproduced above. The complete preceding raw review remains exactly 17,795 ASCII bytes / 150 LF, SHA-256 cf661d126083e142b378e6e6ff1534b9393e7a00e30c52f913635d8bf3d01bb3, expected Git blob 9099d657230db479f522fe232d7e29daa0d043d8. Its statements that canonical review was still pending describe that earlier stage; the present section completes that pending work. It is not a second independent mathematical review and does not remove any contribution disclosure.

I fetched and completely reread all 238 LF of the actual final canonical manuscript, including the full finite proof, the optional repeated-mark and rational calibrations, the conditional TS16 discussion, the revised role statements, companion navigation and source footnotes. Its exact identity is:

- Intended unit path: work/finite-source-vacuum-loss-positivity.md.
- Actual canonical Git blob: a973466be5c1a5f9b630e32ee61c5f008e05a079.
- 18,965 ASCII bytes / 238 LF.
- SHA-256: e3b97a3b419d9466b9216f5ca6377661d22bb52a264c2c45525facc7783f1a77.

The separately fetched complete canonical-binding record is actual blob 2cc0dbd24e9a90eaada56b35baf209fa94bc8078, 3,774 ASCII bytes / 40 LF, SHA-256 db916f064200bda5aeae5f1c0c80aea6e24f45c04039b94c952746d8f817e7d1. I independently recomputed all byte counts, LF counts, SHA-256 values and Git blob identities for the raw, canonical and binding strings; they match the records exactly.

I did not rely on the binding record's boolean assertions. I applied each of its three exact replacements once, in order, to the actual raw string and obtained the canonical string byte for byte. Applying the inverse replacements in reverse order recovered all 18,368 original raw bytes exactly. A separate extraction and comparison found all 22 displayed mathematical blocks and all 16 numbered tags identical in content and order.

The three changes are limited to:

1. The opening provenance/navigation paragraph now gives batch 36, links this separate review and its source index, and explicitly discloses my earlier two-source calibration as well as the quantitative increment candidate.
2. Section 4 replaces "remain essential" by "are the steps used in this proof," exactly the narrower scope wording requested in this review. It asserts use, not unproved necessity, of that proof route.
3. The final preservation/history paragraph records the already existing raw blob and adds links to the separate four-source extension, review/index and checks guide. It does not import FS as a hidden premise of TS1.

No finite-law convention, inequality, proof inference, calibration value, mathematical display or source quotation changed. In particular the source size remains at most three for TS1, the root is physical when its coefficient vanishes, the current complement is the actual induced-domain law, and the general quantitative increment in TS16 remains explicitly unproved. The title and adjacent prose still describe an averaged result; the wording correction creates no claim of pathwise positivity or of a necessary proof method.

The role disclosure in the canonical opening is accurate. I supplied earlier mathematical input and authored SM; I did not author this new support-reduction manuscript or its written three-point clearing derivation. The complete reconstruction reported here therefore carries those qualifications. Its independent exact finite checks are supplementary and are not a substitute for the analytic reconstruction. They were not rerun merely because prose changed; their frozen code and output identities in Section 6 remain exact and unchanged.

Final verdict: PASS for the entire actual canonical text and TS1--TS16 as stated, including the expressly conditional, unproved research target. The accepted wording clarification is correctly implemented and no further correction is required. The separate FS review is not merged into this verdict. The original critical problem and its growing-support negative-part budget remain open.

At this final-review freeze I performed only read-only remote retrieval and pure in-memory comparison; I made no repository-path, tree, commit, reference or Forum mutation. The canonical and binding objects were already created by the coordinating investigator before my retrieval. The complete final review and unchanged calibration strings are ready for separately authorized preservation, whose actual storage result must be recorded by the coordinating investigator rather than inferred from the expected hashes above.
