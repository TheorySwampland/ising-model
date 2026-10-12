# Batch 032 — the original local odd spin channel

Unit **Ising 3.3.7**, 2026-10-12 UTC. Mathematical contributors: **root / Lacia + audit_020**. Report and final coauthor acceptance: **root / Lacia**. Sole new noncontributor reviewer: **peer032**.

**Original problem: OPEN.** This batch proves a channel theorem for every fixed local odd observable in the original critical model. Its plane scaling consequences require the still-unproved H2. The complete frozen v2 has passed one new full review after a genuine source-provenance correction, and root has actually accepted that complete review as a mathematical coauthor.

## 1. Original target and exact increment

The original state remains the canonical free, zero-field, unit-nearest-neighbor critical Ising state on Z³. No interaction, boundary condition, graph, source prior or normalization is changed. The target remains one fixed c>0 and 1/2<Delta<1 giving a non-Gaussian strong-tempered-distribution limit along **all positive real meshes**, all real Schwartz mixed moments, complete scalar OS including clustering, smooth separated kernels, unit Riesz two-point function and all finite-image Möbius/SCT covariance. The authoritative [problem](../input/problem.md) and [ENTRY](../ENTRY.md) retain that entire conjunction.

Write G(y)=mu(sigma_0 sigma_y). The new [LOS main](../work/local-odd-spin-channel.md) proves that every pair of fixed finite-support real odd spin functions F,H has a finite linear coefficient alpha_F such that
\[
 \frac{\mu(F\,\tau_y H)}{G(y)}
 \longrightarrow \alpha_F\alpha_H
 \quad\hbox{uniformly over all lattice }y\hbox{ outside growing balls}.
\]
Every fixed singleton satisfies alpha_(sigma_x)=1. Hence G(y-x)/G(y)→1 for each fixed x, without H2 or an assumed exponent. Odd monomial coefficients are strictly positive; a signed odd function need not have a positive coefficient.

This uses the original-current mixing and IIC theorem of [Panis, arXiv:2406.15243v2](https://arxiv.org/pdf/2406.15243v2), with the precise three-dimensional critical quantifiers. It supplies no uniformity over growing supports, conditioned annuli or physical random-domain compensation kernels.

## 2. The exact current mechanism

For a finite odd set A, choose a finite edge set K_A with boundary A symmetric-difference {0}. For each edge in K_A, toggle an even current count j to j+1 and an odd count j to j-1. This is an involution between the two required source classes. Its weight ratio is the product of beta_c/(j+1) on even counts and j/beta_c on odd counts. With the original factorial current weights, it gives exactly
\[
 \frac{\mu(\sigma_A\sigma_y)}{G(y)}
       =\mathbb E^{0y}r_{K_A}.
\]
The normalization is the physical ratio of source and empty-current partition functions; there is no extra half or independent replica substituted for this one-current expectation.

Conditioning on all finite-volume edge parities leaves independent parity-conditioned Poisson weights. Every fixed positive moment of r_K is therefore bounded uniformly in the source, volume and edge locations at fixed |K|. Its first moment lies between t^|K| and t^(-|K|), t=tanh(beta_c). Bounded truncation and these higher moments pass the identity through free volume and the local IIC limit. Thus alpha_A=E^(0,infinity) r_(K_A), independently of the chosen K_A.

For far translated blocks, the two edge toggles are disjoint. Their exact expectation still uses one current with sources {0,y}. Truncate the two positive ratios at M. Panis's inside/outside event estimate, integrated by layer cake, bounds the bounded covariance by M² epsilon. Uniform fourth moments bound the omitted covariance terms by C/M. The order is distance→infinity at fixed M, followed by M→infinity. Translation identifies the second limiting coefficient. Finite signed Walsh expansion completes the channel theorem.

Taking the same fixed singleton at both ends gives a ratio identically equal to one. Its limit is alpha_(sigma_x)²; positivity selects +1. This step avoids an extra scaling or directional assumption.

## 3. Every contact and the full moment budget

The far-separated toggle must not be used for multiple overlapping insertions. LOS23–26 instead take the symmetric difference of **all** translated finite edge sets once. Their boundary is the difference of the parity source set of the centers and that of all target monomials. Repeated centers may cancel to the empty source; repeated physical spins and repeated edges also cancel exactly.

The first-moment toggle bound therefore compares every fixed even product of local odd functions with the product of its center spins. For a fixed F, the cost is
\[
 {\cal C}_F=\sum_{A\ {\rm odd}}|\widehat F(A)|\,t^{-|K_A|}<\infty,
 \qquad
 \left|\mu\prod_{i=1}^{2m}\tau_{z_i}F\right|
 \le {\cal C}_F^{2m}\,\mu\prod_{i=1}^{2m}\sigma_{z_i}.
\]
The constant is uniform over every choice of centers and contacts, but may grow with support and moment order. This is a moment-expansion inequality, not a pointwise comparison of signed spin sums.

The classical switching pairing bound, with its repeated-label recovery explicitly checked, then pays every fixed even moment. The dimension-independent left side of ADC (6.44) is used; no four-dimensional logarithmic improvement is imported. Its needed switching proof is supplied in the existing [BS](../work/boundary-screening.md) and fully checked in the new review.

## 4. H2 and the fixed plane observables

H2 is the all-real-mesh covariance limit for the original bulk fields
\[
 \Phi_a(f)=c a^{3-\Delta}\sum_x f(ax)\sigma_x
\]
against every real compact smooth pair, with covariance kernel |u-v|^(-2Delta), at one fixed c>0, 1/2<Delta<1. It remains unproved. Existing BS pays both its original two-point envelope and the absolute-coefficient plane covariance budget; those are not additional assumptions in LOS.

For a fixed odd F supported on the physical plane and a real plane Schwartz test h, set
\[
 Y_a^F(h)=c a^{2-\Delta}\sum_z h(az)\tau_{(0,z)}F,\qquad
 T_a(h)=c a^{2-\Delta}\sum_z h(az)\sigma_{(0,z)}.
\]
The channel theorem gives the residual covariance o(G(y)), uniformly in direction. At a fixed cutoff R, near pairs cost O_R(a^(2-2Delta)), including all contacts. Far pairs cost at most epsilon times the BS envelope variance. First the whole real mesh limit, then epsilon→0, prove L² decay. Interpolation with the uniform higher moments gives
\[
 \|Y_a^F(h)-\alpha_F T_a(h)\|_{L^p(\mu)}
       \longrightarrow0\qquad(1\le p<\infty,\ p\hbox{ fixed}).
\]

Telescoping and Hölder extend this replacement to every fixed mixed monomial with finitely many fixed original bulk or plane spin sources. **H2 alone does not establish either higher-moment limit.** If the separate bulk joint-law premise of BS4 is supplied, that old trace theorem and the new replacement then identify the composite limits and every fixed mixed moment.

## 5. Strong distributional remainder and its limit of scope

For each fixed F, the plane residual distribution is
\[
 {\cal D}_a=c a^{2-\Delta}\sum_z
  (\tau_{(0,z)}F-\alpha_F\sigma_{(0,z)})\delta_{az}.
\]
With rho(u)=(1+|u|²)^(-2), every rho D_a is an absolutely convergent atomic series in H^(-s)(R²), s>1. The finite truncations and their deterministic norm tails establish a measurable separable-Hilbert random element.

The same near/far variance bound holds uniformly for every Fourier phase because its absolute coefficient is rho. Tonelli with the integrable Fourier weight gives
\[
 \mathbb E\|\rho{\cal D}_a\|_{H^{-s}}^2\longrightarrow0.
\]
Multiplication by rho^(-1), a polynomial, is continuous into the strong dual of Schwartz space: each bounded-set seminorm is controlled by the Hilbert norm and a finite Schwartz-seminorm bound. Thus the **whole fixed-F residual field** converges to zero in probability in strong S'(R²), over every positive real mesh.

A separate finite-dimensional diagonal argument selects some sufficiently slow growing window for any prescribed finite or countable list of tests. It gives the scalar Lp replacement uniformly over its bounded odd functions. It gives neither a prescribed growth rate, a uniform bound on alpha_(F_a), tightness of those changing observables, nor a growing-window strong-distribution theorem. No such assertion is included in this acceptance.

## 6. Sources and the actual v1-to-v2 correction

The deep adopted input is Panis's Theorem 2.5 and critical IIC Theorem 3.1 in d≥3. Actual official PDF **text** reading is recorded separately for each actor. Audit_020 read the model/current and theorem ranges, the complete Section 5 proof at extraction lines 2492–3345, and targeted backbone and ADC regular-scale/concentration ancestors. Peer032 independently read Panis 0–282, 515–963 and 2492–3345. Root's own reading includes complete Section 5 after repairing the missing 3024–3078 interval, and the complete relevant IIC construction. The exact scopes are in the [handoff](../msg/local-odd-spin-channel.md) and [new review](../work/review-local-odd-spin-channel.md). No actor inherits another actor's source reading.

The text of Panis (5.23) uses a smaller finite box in an inverse connection constant although an intermediate endpoint may lie in the fixed larger box. LOS explicitly supplies the valid Lambda_M enlargement and its proof: a finite positive denominator, current-to-FK comparison, and critical absence of an infinite FK cluster close the qualitative outer-scale choice. No rate uniform in M or in the mesh is claimed, and the primary paper is not modified.

The first complete review required **one source-provenance correction**. The author's preserved historical context could not verify an earlier claim of actual screenshot-pixel inspection. The operative v2 withdraws that assertion while retaining the actual official-text reading. It does not assert that the old screenshot was definitely a placeholder and does not backdate a new image inspection. Root's own screenshot retrieval failed; root claims no pixel reading.

Main v2 changes only physical LF3, 473 and 491. Exact reverse substitutions recover the 493-LF v1. The original 106-LF handoff is preserved as historical text, with the operative appended correction expressly superseding its old visual-reading claims. The reviewer actually reread the **entire v2 main and entire expanded handoff**, not just a diff. The final PASS has no remaining required change. This is one new review with a real v1-to-v2 source correction and no mathematical revision.

## 7. Complete review and real author reception

| Frozen object | Bytes / LF | Git blob | SHA256 |
|---|---:|---|---|
| Main v2 | 36,005 /493 | 9036e2f2224a1f544a3883d897e7336cd585157c | e598348bebd3dd71f4336ef2f6e8017a01779547dad2d771def39d82e7238677 |
| Sole new review | 31,008 /200 | 40e5cc608be9fe9174460dc2d3dc6b1f67607b66 | 7c65e8f152d3b4c3d94929cc23f8957f980e278d36bb51a1c8bbba664f7c8da6 |
| Final author handoff with root acceptance | 29,644 /157 | 046fe4917b8682a2deb4f58b844f4660cd31a082 | 612323e06dd64e5440ee40618d097b24786a1ea4284463af96f82b9fb5b93127 |

All three have zero CR and terminal LF. The exact pre-acceptance handoff is 26,316 B /145 LF, blob f84dfa712af832488deec9e1341b5c37424fed3f, SHA256 a9b8105d01e569c6b7aa0a47d3f4a927f50830e3570eae020b582c967d83e2ce; it remains unchanged as the prefix of the final handoff.

Audit_020's complete v2-main reading preceded the separately observed 22:32:05 UTC; its entire operative pre-handoff reading and metadata preceded 22:33:13 UTC. Peer032's entire final main/handoff reading and reverse checks preceded 22:34:23 UTC; the complete saved 200-LF review readback and metadata preceded 22:38:15 UTC.

Root actually read the entire v2 main and expanded pre-handoff, repaired the clipped source interval and checked metadata before 22:37:32 UTC. Root then read the entire saved review LF1–100/101–200 and checked all three identities before **22:38:55 UTC**. As an actual mathematical coauthor, root accepted its entire conclusion without reservation and appended only the true acceptance. The append and preserved prefixes were actually read and checked before **22:39:42 UTC**. Peer032's subsequent actual append/prefix verification ended at 22:40:54 UTC and is not another vote.

Audit_020 became unavailable after backend stream/compaction errors before final acceptance or a report. Those later actions are not attributed to that author. Root's own coauthor acceptance completes reception; it is not a new independent review. Neither source navigation nor another manuscript's old vote is counted as a review of LOS.

## 8. Remaining original-law work and publication boundary

The exact paid class is **fixed local odd observations**. The complete microscopic plane predictor may depend on information that is not uniformly approximable by those windows or by fixed smooth trace coordinates. The optimal plane likelihood is even and can be global. This result does not control it.

The original FCS response still uses the physical q-source tilt, a complete-cluster hole and genuine reflection rungs. Its marked plane disconnection probability remains B_(T_l²)/(2 z_w z_l), with both original source variances and no missing half. Fixed homogeneous current mixing does not estimate that compensated random-domain law. Neither a positive macro response floor nor Gaussian exclusion follows from LOS.

The accompanying [031 receipt](../msg/publication-031.md) records actual publication of commit ec9fb1b2b71308030761029bf08154f1f190d4fd and its verified preservation of every other unit/shared entry. It is a completed historical receipt, not a pre-record of this batch's publication. This batch starts from its **521 own-unit blobs** and plans one README update plus eight new own-unit files. All other existing own files and every peer/shared path remain read-only. Actual parent, candidate attempts, update and immutable readback will be checked at publication and recorded afterward.

A separately read peer .3.2 batch126 capacity/hitting investigation was not used as a LOS premise. No result from an unread title, source ledger or unrelated current law enters this proof. No other unit is ranked by its label or modified.

All new mathematics was checked by hand. Python was used only through uv for text, identities and file custody; no mathematical program, numerical estimate, simulation, enumeration, CAS or old checker was run. The batch's substantive increment is the channel theorem and its conditional plane consequences. **H2, the original non-Gaussian full scaling limit and the entire original conformal conjunction remain OPEN.**
