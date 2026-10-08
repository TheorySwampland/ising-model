# Complete non-author review of the exact averaged partition calibration

Review date: 2026-10-08. Unit: Ising 3.3.2. Reviewer: occupied_proof_review.

## 1. Verdict and role

PASS for both complete frozen author and final canonical PA manuscripts, PA1--PA15, with no necessary mathematical correction. I independently reconstructed the finite connected-activity formulas and the actual double-vacuum law, read the full exact driver and output, replayed all checks, and reread the entire final canonical.

For the precise ten-vertex PO graph, source and couplings, the full original-law average B_f is strictly positive, even though seventeen complete partitions have negative fully weighted integrand. The complete weighted Gamma quantity on the full graph also strictly exceeds its value on each of the 1,023 proper induced domains of this particular instance. Neither fact is extrapolated to arbitrary graphs or to the critical cubic lattice.

The author is branch_energy_audit. I did not contribute to this derivation or its code. While reviewing the reported counts, I asked that 4,352 raw parity/support cases be distinguished from 832 merged partition atoms; the final author text makes that distinction. This was a review clarification, not a new averaging method or mathematical premise. I previously independently reviewed PO, SM and SB; I was an author of earlier CPB and NC work, which is not a new input to this finite calibration.

No parent or author PASS label is treated as proof. The later abstract clock discussion is not an input and was not reviewed here. The frozen SM, SB and PO manuscripts and their reviews remain unchanged.

This review was prepared through read-only repository access and pure V8 calculations while the shell backend was unavailable. No source, other unit, remote ref or Forum entry was changed in preparing it. The complete text is supplied to the coordinating investigator for subsequent persistence and publication.

## 2. Exact objects and complete reading

| Object | Exact identity | Scope |
|---|---|---|
| PA frozen author manuscript | 15,253 UTF-8 bytes / 191 LF; SHA256 0a29870f83fd0a6d653fd79db0390f4ed1c80aa0742358e7a50288b756b2ab83; Git blob f68481b90aef25c798b27c077c8f57e598645337 | Fresh full read and reconstruction of all PA1--PA15, including the complete assumptions and comparison limits. |
| Final own work/weighted-partition-average-calibration.md | 16,163 bytes / 191 LF; SHA256 d91e98fd7578c95af3068c7e4016b44319577650de0115cf77150fbf8eb8a31d; Git blob eba7d8d8f368d18fbce0252b6ca6ff8a5e038ef1 | Fresh complete final reread, including both changed provenance paragraphs. |
| Exact driver | 8,101 bytes / 136 LF; SHA256 066e8c0361a79d5ef3a41d2e397d818b22e6b237a471934732e0962d3b4e412a; Git blob 9556f5cfd96ec4a0d67b2d590a9853fef5380728 | Fresh full code read and exact replay, not only inspection of the final output. |
| Exact output | 3,271 bytes / 127 LF; SHA256 b8c5e7405e09e24d7a9aaaeb3fab0a64aa13b432f5fccf728aff890869994bb5; Git blob 72fa142d24bcd55628f153d4f8e369df4e44ce5b | Fresh full read and byte-identical independent replay serialization. |
| Two-replacement canonical binding | 3,345 bytes / 30 LF; SHA256 f8b80a42fcd06c6c406ea66ba1cf5ad376ef3ae2a74b6aea5f7644488741e837; Git blob 60747015c5572aace2a5e80f847bad704db17386 | Full read; exact forward and inverse replacements independently executed. |
| Author source ledger | 5,776 bytes / 113 LF; SHA256 041f2290f6b9f72e6dd49ea675daf4e64e5fba89b7489ee7a36f14d1d40099e6; Git blob dc3ddd4e30a6168e57d71b9f3193b18dda810857 | Fresh complete read. The author's reported source history is distinguished from my reading below. |

The own prefix is research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/. Byte identities bind the actual objects reviewed; hashes do not certify the mathematics.

The exact PO raw and canonical were completely read and reconstructed during the immediately preceding PO review: raw blob 1de5689ae20d407d49a2f45d86d90949a40176bc, 10,308 bytes / 150 LF, SHA256 b1ee2b9aab27fa4d5b5aa413bcfddca15625d8216548315b8482c9c7e6216609; final blob eff303c02740e20581d41f709509928d14899302, 11,900 bytes / 150 LF, SHA256 662305eac106b16e6b8c8a1b69b18cea4a388963deca16e620893d877f99db21. The complete PO review is blob a2d8331791da53a04ba57990177271e8dbb11654. PA retains exactly that model and common-partition integrand.

The retained SM canonical is blob c979d46cbec1fa60fd524d72a55d55d31984e2a8, 22,621 bytes / 349 LF, SHA256 38c157fcd538edac84f5ffe906a6ee1e164426a96bb7244f1793af0f892f3f07. I previously read and independently reconstructed the complete SM proof. During the PO review I directly fetched its work/collision-mass-signed-remainder.md path at actual published commit 511bb633b9fea4a6377ec56cbca23174b99c7188 and confirmed exact equality with the reviewed bytes. The common-partition identity is independently reconstructed again below from PA's own definitions.

The rational helpers come from the already completely read SM driver, blob 14c4eb489c99f4f248e95da52340fb412cf55507, 6,209 bytes / 93 LF, SHA256 2212dbc7d4457275379903e52a60d8607aed517d365ff1919615ffa70be89fbb. Its published checks/collision-remainder-exact.js path was directly verified at the same 511bb633 commit in the preceding PO review. Here the class as actually embedded in the new PA driver was fully read and checked.

The author ledger's exploratory floating-point searches and preliminary comparisons are not evidence for the exact PA result, and I did not reproduce or independently validate those exploratory searches. The earlier seven-fixture output is not a premise of this review. No new audit of an external paper, the clock monotonicity proof or every historical current source is claimed here.

## 3. The original law and the partition square

The finite graph has no self-loop interactions, finite nonnegative couplings, free boundary and zero field. For each induced A the source remains f restricted to A. The spin mean of its linear observable is zero, so V_A is its variance. Empty domains have V=Psi=0 and sourceless partition function one.

A sourceless current can be decomposed by its odd-edge set P. Summing the counts on an even-parity edge gives cosh J_e, and on an odd-parity edge gives sinh J_e. The possible P are exactly the even subgraphs. Therefore
\[
 Z_0(A)=\prod_{e\in E(A)}\cosh J_e\ \ell_A,\qquad
 {\cal Z}(A)=Z_0(A)^2=\ell_A^2\prod_{e\in E(A)}(1-t_e^2)^{-1}.
\]
This sums all nonnegative integer counts exactly. It is not a truncation of the count distribution. The partition square is positive and finite, including when couplings vanish or the induced graph is disconnected.

The distinction between Z_0 and its square is important: the remaining external record contains two independent sourceless currents and therefore contributes the square. Rational tangents make that square rational without requiring rational values of J_e=atanh t_e.

No four-source collision conditioning is used in these finite vacuum calculations. Psi on a deleted remainder is recomputed under fresh double-vacuum currents on that induced graph, with the same surviving coefficients. It is not the value under a spin law conditioned on the outside spins or under a selected partition.

## 4. The connected activity is an actual current weight

For a nonempty S, choose an anchor a. Every pair of currents on S has a unique complete occupied component T containing a. All counts on edges crossing T and S minus T are zero. The internal record is a pair of sourceless currents whose positive union connects T; its total unnormalized weight is c(T). The arbitrary exterior pair contributes Z_0(S minus T)^2.

This is a disjoint classification of all original integer-current records, proving PA3. The T=S term has factor Z_0(empty)^2=1, so solving for c(S) gives the stated recursion. It follows by induction that the recursively computed c(S) is precisely the nonnegative intrinsic connected activity. Its interpretation does not depend on which anchor is chosen.

For a singleton, the no-self-loop assumption leaves one empty pair of currents and gives c=1. Disconnected induced sets may have c=0; no positive value is incorrectly required there.

In the code the anchor is the least significant bit and domains are processed in increasing integer-mask order. Every proper submask has a smaller integer value, so every c(T) used has already been computed. The loop starts with the largest proper submask, enumerates all proper nonempty submasks once, and retains precisely those containing the anchor. The bitwise difference A xor S is A minus S because S is a submask. This implements the proved recurrence exactly.

## 5. Root normalization and weighted component density

For S containing a particular root z, the complete-component factorization gives
\[
 p_A(S)=c(S){\cal Z}(A\setminus S)/{\cal Z}(A)
       =P_A^{00}(C_z^A=S).
\]
The event is also that S appears as a component of the full partition. Thus the value is independent of the choice of root within S, but the unanchored sum of all p_A(S) is generally not one: it counts expected components.

For each fixed z in A, the sets S containing z partition the possible rooted-component outcomes, proving their probability sum is one. Multiplying by f_z and summing z proves
\[
 \sum_{\varnothing\ne S\subseteq A}m_Sp_A(S)=W_A.
\]
The code correctly keeps this weighted density rather than treating it as a probability distribution of total mass one. No division by W_A occurs, so domains whose retained source is zero cause no singularity.

Expanding each Gamma_z and grouping roots in the same S then gives PA6. Expanding the outer w sum in PA1 gives PA7, with its first term W_H Psi_H and its second term sum_S m_Sp_H(S)Psi_(H minus S). This retains the source-weight factor exactly once in each rooted sum. In particular there is no missing factor W_H and no additional spurious W_H.

The original source coefficients, including zero gate coefficients, are used in every V, mass and Psi. The six-degree source scaling of B is consistent: V has degree two, Gamma degree four, Psi degree five and the outer weighted root sum adds the sixth degree.

## 6. All 1,024 induced spin domains are checked

The model arrays reproduce the PO vertex order, eleven edges, three rational tangent values and source exactly. No graph, coupling, source or conditioning is changed. Its triangles and inhomogeneous couplings also retain the limitation that it is not the homogeneous critical cubic model.

For the first variance route, every retained leaf whose parent is present has conditional mean epsilon times the parent and conditional variance 1-epsilon^2. Its contribution is absorbed into that parent's effective observable coefficient plus independent variance. A retained leaf whose parent was deleted is instead an isolated source spin of variance one. This latter case is necessary on arbitrary induced domains and is included explicitly in the driver.

The remaining at-most-four-spin core is summed exactly for each of its sixteen induced vertex sets. Integrating a parent-leaf edge contributes cosh J_epsilon to the current normalizer, hence (1-epsilon^2)^(-1) to its square. Isolated vertices contribute one to the normalized current partition sum. This proves the first construction of all V_A and Z_0(A)^2, including empty and disconnected domains.

The independent route enumerates every spin assignment of every induced domain and uses
\[
 \prod_{e=xy\in E(A)}(1+t_e\sigma_x\sigma_y)
\]
as its weight. Since exp(J_e sigma_x sigma_y)=cosh J_e times that factor, this is the exact Gibbs weight up to a common positive multiplier. The ratio of weighted X_f^2 and total weight is V_A. The total weight divided by 2 to the number of retained vertices is ell_A; PA2 then gives the current partition square.

This second route does not use the conditional leaf formulas. It retains only edges whose two endpoints survive, and X_f uses the original coefficients on the surviving vertices. The empty graph has its one empty spin configuration, giving V=0 and partition square one.

There are sum_A 2^{|A|}=3^10=59,049 such domain/configuration pairs, not merely 1,024 configurations. The driver's exact equality assertions compare both V and the partition square for every domain. They all passed in my replay.

## 7. The recursion, Gamma values and finite domain minimum

Using the complete variance and partition tables, the driver calculates every c(S), then every Psi_A from PA6. It checks all 10 times 2^9=5,120 rooted normalizations and all 1,023 nonempty weighted-density identities. The empty weighted-density identity is zero equals zero by definition.

The reported 265 positive connected activities also agrees with a direct connectivity count. Any connected subset containing core vertices may include any leaves attached to its retained gates, and no leaf of a deleted gate. The connected core singleton, pair, triple and full-core contributions to this count are respectively 18,33,144,64. Adding the six leaf-only singletons gives 265. All other nonempty induced subsets are disconnected and have zero connected activity. Because all eleven displayed couplings are positive, a connected subset has a positive even-current spanning-tree record, so its activity is strictly positive.

The computed full values are exactly PA9 and PA10:
\[
 \mathfrak B_f(H)=
 \frac{482591267640580253311407427813142518909416555310279462252710103}
 {6883428213934717514540511341256250000000000000000000000000000}>0,
\]
\[
 \Psi_H=
 \frac{95372331280803734156649910868291152408046008791269}
 {2507601283753232671666200250000000000000000000000}.
\]
I checked the displayed fractions against the corresponding exact output fields, not just their signs.

The loop for the weighted domain loss visits every proper mask from zero through 1022. Its exact minimum is the positive fraction stated in PA11, and equality is retained for both masks 1015 and 1019. These remove w and z respectively. All 1,023 comparisons are therefore strictly positive, including the empty remainder.

This is a comparison of the full-domain Psi_H with each proper Psi_A for one graph and source. It does not test or establish all inequalities Psi_A<=Psi_B for arbitrary nested A contained in B, and it does not establish domain comparison for each separate Gamma_z. The manuscript correctly states the narrower result. The minimum is computed after the average and is not assumed in deriving or evaluating PA9.

## 8. Independent parity and occupied-support law

For a single sourceless current the odd-edge graph P has original probability product_{e in P}t_e divided by ell_H. Conditional on two independently sampled parity graphs, every edge odd in either is occupied. If an edge is even in both, each color has zero-count probability 1/cosh J_e, independently. The probability that their union occupies that edge is therefore
\[
 1-\cosh(J_e)^{-2}=t_e^2.
\]
Conditioned on the two parity graphs, the remaining count magnitudes factor over edges. There is no further connectivity conditioning. Thus the Bernoulli support expansion in PA12--PA13 is exact for the original two-current law, including all even multiplicities.

The source-free core has four even parity subgraphs: the empty set, either of the two triangles and their four-cycle symmetric difference. Every pendant edge has even parity. The ordered parity-pair/support expansion has 68 core cases. For the empty, first triangle, second triangle and four-cycle as the first parity, their row counts are 42,10,10,6. Each permits all 64 leaf-support choices, giving 4,352 cases.

The code enumerates every support superset of the forced union once for each ordered parity pair, multiplies the appropriate edge probabilities and aggregates by the complete vertex partition. Its union-find includes all ten vertices, including isolated vertices. It neither conditions on the PO partition nor drops cases with tiny probabilities.

There are thirteen possible connected-component partitions of the four-vertex core: of the fifteen set partitions, the two having {z,w} as a block are impossible because that pair has no internal edge. Each of the six leaves may be isolated or attached to its parent component, independently at the level of admissible partitions. Thus there are 13 times 64=832 distinct full partitions, agreeing with the driver.

All displayed tangents lie strictly between zero and one, so every admissible support has positive probability in the empty-parity fiber. Each merged partition therefore has positive mass. The exact merged masses sum to one in the replay. The numbers 4,352 and 832 describe distinct stages and are not interchanged in the final manuscript.

## 9. The partition average is precisely B_f

The direct support calculation does not use the connected-activity recursion. For each complete partition it evaluates PA14 using only the exact induced-domain V values. Its six-degree mass weighting and ordered distinct-component sum agree with PO3 and SM15.

To verify the common-law interface directly, expose the full component T of the outer root first. In the induced remainder, a different original component S has variance loss L_S-J_ST. Thus the difference defining B_f is the expectation of the diagonal m_S^2L_S^2 and the ordered off-diagonal m_Sm_T(2L_SJ_ST-J_ST^2). Interchanging the two orders gives the PA14 expression because L_(S union T)=L_S+L_T-J_ST. This is an equality under one original double-vacuum partition, with fresh remainder currents exactly where required.

The code computes every diagonal and every ordered pair once. The masks of distinct components are disjoint, so H xor (S or T) is precisely their deleted complement. The same exact rational fractions are used even for extremely small probabilities; no sign tolerance or underflow is involved.

The direct weighted partition average equals the recurrence value of B_f exactly. The same partition list separately gives Psi_H as the expectation of sum_S m_S L_S^2, agreeing with the recurrence again. At the particular masks (3,116,904), its I value is byte-identical to PO11's negative fraction. These checks concern the same graph and source, and retain the positive-probability PO event.

Exactly seventeen merged partitions have I<0. Their total original-law probability is the positive PA15 fraction. The output additionally computes E[I^-] and E[I^+] and checks their difference equals B_f. I verified the PA15 fraction against the output and reproduced the full output through replay.

A positive exact average therefore coexists with a non-null negative integrand event on this graph. The calculation does not condition on positivity or negativity, and does not infer the average from a selected record. It consequently supplements PO without weakening or contradicting its pointwise obstruction.

## 10. Full executable audit and replay boundary

I read all 136 driver lines. The fraction class uses reduced BigInt arithmetic with a positive denominator and exact sign checks. Integer masks, spin values and source sums in this ten-vertex implementation remain exactly representable as JavaScript integers before conversion to the rational class.

The all-domain leaf/core tables are checked against separate all-domain spin enumeration. The activity recurrence is then checked against an independent full-graph current parity/support expansion. The latter does not access c(S) or recursively generated rooted probabilities; it uses the exact parity weights and edge padding law. Both averaging routes share the verified V table and arithmetic helpers, whose mathematical roles were independently reconstructed above. Their agreement is not described as independence of every line of code.

I executed the complete frozen driver in pure V8, replacing only its terminal console printing expression by return run(). Every assertion passed. Serializing the result with two-space indentation and one terminal LF reproduced all 3,271 output bytes, its SHA256 b8c5e7405e09e24d7a9aaaeb3fab0a64aa13b432f5fccf728aff890869994bb5 and its Git blob 72fa142d24bcd55628f153d4f8e369df4e44ce5b.

The complete replay checks 1,024 domains, 59,049 direct spin assignments, 5,120 rooted probability sums, 1,023 weighted-density identities, 4,352 parity/support cases and 832 merged partitions. The fractions in PA9, PA10, PA11 and PA15 were additionally matched directly to their output fields. The full variance and designated PO integrand match the earlier PO output exactly.

This is an exact exhaustive verification of the specified finite instance and implementations of the proved finite formulas. It is not a sample estimate, a proof of a general averaged sign theorem or a calculation at the critical coupling on growing cubic boxes. The ancillary floating-point explorations in the author's ledger do not enter this verdict.

## 11. Complete final reread and reversible binding

After reviewing the raw proof and calculations, I fetched and read the entire final 191-line canonical. I also read the complete 30-line binding and 113-line author ledger. The latter distinguishes actual proof inputs from exploratory searches and records historical storage and pending-review status; reading it does not turn the author's reported investigations into my own audit.

Both prescribed old fragments occur exactly once in the sequential forward replacement. Applying the two replacements reproduces every byte of canonical blob eba7d8d8f368d18fbce0252b6ca6ff8a5e038ef1. Applying their inverses in reverse order exactly restores raw blob f68481b90aef25c798b27c077c8f57e598645337.

The replacements update the initial review/source-index provenance and the final execution/storage paragraph. They introduce no formula, coupling, source, law, sign assertion or additional assumption. All twenty displayed mathematical blocks and all fifteen PA tags remain byte-identical and in the same order.

The final canonical therefore receives the same PASS verdict. These object checks supplement the complete proof reconstruction and reread. They do not by themselves prove a theorem, certify a future source index or overview, or establish that a future batch33 publication has already occurred.

## 12. What is and is not established

PA2--PA7 are valid general finite connected-activity and averaging formulas under their stated zero-field free-graph assumptions. PA9--PA11 and PA15 are exact facts for the one unchanged PO model. The actual positive average and the full-domain weighted Gamma comparison are now checked without losing the original current-law normalization.

No general finite-graph inequality B_f>=0, no general domain monotonicity of Psi, no separate Gamma_z monotonicity and no uniform critical-cubic bound for B_f^- has been established. The present graph's triangles and inhomogeneous couplings prevent treating it as a critical cubic calibration by assertion.

The susceptibility-scale collision second-moment criterion in SB, positive Binder amplitude and original non-Gaussian conformal scaling-limit target remain open. The frozen PO obstruction and the present positive averaged calibration are simultaneously valid within these precise scopes.
