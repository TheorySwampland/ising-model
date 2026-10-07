# Independent review of the single-contact half-space bound

Publication note: the complete 124-line frozen review is reproduced unchanged below, with this note added. Frozen identity: 15,346 bytes; SHA256 ba509a6684c443b3c7b0f9f0b35beb917c65cf7e9958c69c311faa3f5d61b3bf; Git blob 4625d66a9e9a32f7c8c3714711fa638380ec2bd4. The adopted [author text](single-contact-halfspace-bound.md) corrects the required Unit 2 source-table label/path and otherwise changes only publication/provenance text.

2026-10-07; Ising 3.3.3; audit_old_unit. Scratch non-author review. The complete frozen SH author text (215 lines) was read and every displayed claim SH1–SH22 was independently reconstructed. **Mathematical verdict: pass within the stated scope. One source-label/path correction is required at adoption.** No author or repository file was changed.

## 1. Frozen author and inspected source identities

Author: audit-mixing/entropy-probe/single-contact-halfspace-bound.md, 15,858 bytes; SHA256 157957473e27ea2bec7a81a37baac6de0a06f5d9173fdd9ee817fc175ed9bd34; Git blob f692dc0c7f90e2b365c777b54309d539a45e5099. These bytes were independently rehashed.

The following source material was directly read for this audit:

* Plain-unit work/white-source-occupation.md, blob 61fdeddfa35fc7f014c18f5e737ce4c904ee103a, exact local SHA256 546cd4bf49da7ef11c1a1983fc5e9191043a5283b7a8ee98fb169ea1bf55282f, 18,206 bytes. The complete unconditional free-graph screen section, equations (7)–(11), was reread. The subsequent hypothetical-white assertions are not inputs.
* Unit 2 research/critical-3d-ising-conformal-limit-2/msg/plane-vacuum-clearing.md at 76bb137fbaa4b37527ad948e6eb10d8d02e0b08a, blob f858933975587f6cb144c791107958c9fa82beb7, exact SHA256 d8ad6d4a5a66d1954b43c976e6598cecfd0a10634a87cb525abf5469132febde, 66,381 bytes. Read (1)–(4), all of whole-plane localization (31)–(36), the ordered-state passage, and connected-support definitions (53)–(54), including their proofs. The finite-count identity (33) was recomputed below. The current audit does not adopt later contact-modulus or likelihood criteria.
* Own square-root-plane-contacts.md: the selected-radius construction and SQ10–SQ15 were directly rechecked. This source and its companion were previously fully independently reviewed by this reviewer; no fresh assertion of an all-radius power law is imported.
* Peer unit 3.3.1 work/fixed-count-source-comparison-audit.md at c3f7add0236531688e29a4e6b82e1539f11e8cf4, expected blob c42ebd41a1fe0e0219a8b6a8e17d7b65f0e01020. All 308 local lines were read. The cache audit-mixing/entropy-probe/refresh-c3/work/fixed-count-source-comparison-audit.md has one extra terminal LF: 13,038 bytes and blob 724fef6a945f711f0f2ea443d4bde392652d30bd. Removing that one LF in memory gives 13,037 bytes and exactly the expected blob. The cache was not modified. This is a scope comparison, not a premise of SH's proof.

**Source correction:** SH §7 calls its second row “Unit 3.3.2 work/plane-vacuum-clearing.md”. The fixed blob is actually **Unit 2, msg/plane-vacuum-clearing.md**, at the path above. The author's earlier 76bb intake already recorded the unit correctly. Root and author have been informed; author remains frozen. This is a provenance correction, not a mathematical repair.

The common-torus reflected-current theorem, prescribed critical free spin state, infrared bound, MMS and sliding susceptibility inequality remain established inherited inputs. The present review checks their exact use and the full intermediate free-graph and current-exhaustion argument; it does not claim to reprove every historical primary theorem. The author's two 1980s primary-literature paragraphs are a bounded search report, not prerequisites for SH1–SH22. Their full PDFs were not newly independently audited here, and no new critical free-surface theorem is adopted from them.

## 2. SH1–SH3: exact full-current normalization

Expanding each exponential in the spin partition function and averaging normalized independent spins gives
\[
 2^{-|V|}\sum_\sigma e^{\sum_eJ_e\sigma_i\sigma_j}
 =\sum_{\partial n=\varnothing}\prod_e J_e^{n_e}/n_e!=Z_H.
 \tag{RSH1}
\]
For the pair of currents with sources ab and empty, the total partition sum is \(G_H(a,b)Z_H^2\). For a fixed complete component S of their union, each crossing occupation in each current equals zero. The two exterior current sums are independently \(Z_{H\setminus S}\). The internal connected-spanning coefficient is precisely W_S. Therefore SH2 follows with the square of the normalized exterior ratio and no powers of two.

The event describes the complete union-support component, including any vacuum attachment. Restricting only the sourced current would change W_S and invalidate this proof. Since a,b are distinct sources of a single current, parity forces them into the same support component. The cross-plane source supports are disjoint, so no repeated-endpoint sector is needed in this theorem.

In SH3 the endpoint weight \(u_av_bG_H(a,b)\) cancels exactly one sourced-current normalizer. It does not permit replacing the original C_H by a half-space covariance or by a plane-source variance. Zero numerator terms are harmless and excluded before defining their probabilities.

## 3. SH4–SH6: the deletion comparison has the right direction

Start with H[D] and all other vertices isolated. Interpolate the missing edges. If an edge survives deleting S, logarithmic differentiation of the numerator contributes \(G_{H\setminus S}(i,j)\); otherwise its contribution is zero. The denominator contributes \(G_H(i,j)\) in both cases. Ferromagnetic domain monotonicity gives the nonpositive difference. Adding isolated vertices costs nothing with RSH1's normalization.

Thus for every S⊂D the exterior ratio for H is no larger than the ratio for H[D]. The internal W_S is unchanged. Summing over all S⊂D containing both marks yields exactly
\[
 G_H(a,b)P_H^{ab,0}(C_a\subset D)
 \le \sum_S W_S(a,b)(Z_{H[D]\setminus S}/Z_{H[D]})^2
 =G_{H[D]}(a,b).
 \tag{RSH2}
\]
The last equality is the complete component partition in the finite deleted graph. If its correlation is zero, all nonnegative terms vanish. This argument has no loss depending on |S|, chemical distance or branching.

The comparison is unnormalized mass. It is neither stochastic monotonicity of the source-current law nor a recordwise replacement of connected W_S by an unrestricted induced correlation. It also follows from the inherited clearing identity followed by GKS, but the partition proof is sufficient on its own.

## 4. SH7–SH13: separator, cutvertex and the two leaf factors

No edge crosses directly from V_+ to V_−. In D_z the two side graphs share only z. At zero field, the partition sum on either side with σ_z fixed is independent of its sign by spin flip. Conditional on σ_z, the side spins are independent, and the side conditional mean at a is \(\sigma_zG_{H_{+,z}}(a,z)\). Multiplication and averaging give SH8 exactly. Disconnected side graphs give zero factors consistently.

A component joining a∈V_+ to b∈V_− must meet P. Hence it lies inside D_z if and only if its intersection with P is exactly {z}. The events indexed by z are disjoint. Applying RSH2 to each z, then summing the unchanged nonnegative endpoint weights, proves SH10 with original denominator C_H.

In the nearest-neighbor induced subgraph, removing every plane vertex except z leaves z with at most one neighbor on each strict side: z+e_1 or z−e_1. Integrating the leaf spin gives a factor tanhβ; the partition factor coshβ under the normalized spin convention cancels from the side's probability measure. Thus each of the two ordinary correlations contributes one leaf factor. Their product is \(\tanh^2\beta\), yielding SH13.

Both factors arise from ordinary spin leaf correlations in the deterministic deleted graph; no assertion about a double-current edge-open probability is required. Missing leaf neighbors are assigned zero response.

## 5. SH14–SH17: all infinite components are handled before summing the plane

Fix finite supports, then an endpoint pair and z, before taking any volume limit. The source correlations are positive eventually and in the prescribed infinite state: a fixed finite positive-coupling path already gives a positive lower bound. The finite source normalizers therefore remain bounded away from zero on an eventual tail of outer boxes.

For a fixed finite edge set F and count vector k, directly fixing occupations on F leaves the source set \(A\triangle\partial k\) on its complement. Expressing the latter graph's current partition with the full spin law gives
\[
 P_H^A(n|_F=k)
 =\Bigl(\prod_{e\in F}J_e^{k_e}/k_e!\Bigr)
 \frac{E_H[\sigma_{A\triangle\partial k}
            e^{-\sum_{e\in F}J_e\sigma_i\sigma_j}]}
      {E_H\sigma_A}.
 \tag{RSH3}
\]
This verifies inherited (33), including its exponential and denominator. Finite-spin convergence passes each point mass. Also \(E_H^A n_e=J_eE_H\sigma_{A\triangle\{i,j\}}/E_H\sigma_A\le J_e/E_H\sigma_A\). For finitely many edges this gives tightness on the countable count-vector space. Pointwise convergence plus tightness gives total variation convergence; the two independent currents pass jointly.

For finite S, the event C_a=S is measurable with respect to internal and incident edges of S: every crossing occupation is zero and the internal union is connected. It is an event in a finite-edge count space even though occupations are unbounded. Total variation from RSH3, not only convergence of a few moments, passes it. Finite families of such S therefore pass SH6 to SH15.

There is no circular assumption of finiteness in SH16. For K containing both sources, escape from Λ_K occurs precisely when a positive path reaches the finite external vertex boundary for the first time, using only edges inside Λ_K and its incident boundary edges. It is already a finite-edge event. The inherited six-face free-graph screen bounds its unnormalized mass by the six reflected correlations, with coefficient two per face. For fixed endpoints the infrared bound sends this numerator to zero as K→∞. After the volume limit, division by fixed \(G(a-b)>0\) proves that C_a is bounded almost surely, hence finite on the locally finite lattice.

Consequently every occurrence of C_a⊂D_z is in one of the finite component events already counted. The finite families increase monotonically to that entire event. The deterministic deleted-graph free spin correlation also has its GKS limit. The cutvertex/leaf identities survive on their own deterministic exhaustions. At this stage one may sum the finitely many endpoints and then all z by Tonelli. This proves SH17. No growing plane sum was moved across a finite-volume limit. An infinite sum on the right is allowed and yields only the trivial bound after taking min with one.

The proof applies to the prescribed actual full-current law, rather than a newly resampled half-space current experiment. Only the bounding ordinary spin responses are the free half-space correlations. No plus boundary, wired boundary or enhanced surface coupling is present.

## 6. SH18: finite patch is a separate event

At the previously selected SQ radii R, write h=q(n_j), with 16R≤n_j<16(R+1). The reread SQ construction gives \(\chi_R\le C(R+1)^3h\) and \(G(a-b)\ge h\) uniformly for a,b in the opposite blocks. Sliding susceptibility plus MMS gives
\[
 q(s)\le C\chi_R/(sR^2)\le C hR/s,\qquad s\ge R.
 \tag{RSH4}
\]
The reflected separations from endpoints in Λ_{4R} to external planes of Λ_{LR} have infinity norm at least LR for integer L≥8. Each image numerator is at most Ch/L. Division by the endpoint denominator h proves the uniform C/L screen. Arbitrary deterministic nonnegative endpoint mixtures inherit the same constant; no reflection-matching of source weights is needed.

As in the inherited source, taking integer L≥8 is sufficient. If L is interpreted as real, floor/ceiling its localization radius and use an integer L' comparable to L; this only changes the universal constant and does not alter SH18 or the ordered limit.

On no escape, M_{R,L}=1 implies the complete component has exactly one contact with the entire plane, located in the patch. The converse is not needed. Apply the fixed-z bound only to z in that patch, and bound the excluded escape event by C/L. This gives SH18. It is wrong to identify singleton patch contact with singleton whole-plane contact unconditionally; the author explicitly retains the escape error.

The outer box is exhausted at fixed R,L. The source-scale limit is then along the inherited selected sequence, and L can be increased last. SH17 itself, for fixed finite sources, needs no selected-radius hypothesis. SH18's uniform C/L statement does. Neither is converted here into an all-radius contact lower tail.

## 7. SH19–SH22: the proposed analytic input is sufficient and remains unproved

Under SH20, nonnegativity and the square of the summed response give
\[
 \sum_zF_u^+(z)F_v^-(z)
 \le C b_R^2R^{6-p-2x_1}
      \sum_{z\in\mathbb Z^2}(1+|z|/R)^{-2s}
 \le C b_R^2R^{8-p-2x_1}.
 \tag{RSH5}
\]
The final shell sum is O(R²) exactly because s>1. Dividing the separately assumed same-sequence lower bound \(C(u_R,v_R)\ge cb_R^2R^{6-p}\) leaves \(CR^{2-2x_1}\). Thus x_1>1 suffices. The positive scalar b_R cancels. Neither this boundary exponent nor the required decaying response envelope follows from a full-space Riesz covariance statement alone.

For SH22 put a_z=F_u^+(z), Y=Σ_{z∈B}a_zσ_{z+e_1}. Then Cov(X,Y)=Σ_B a_z². Covariance Cauchy–Schwarz and the matrix norm bound give
\[
 \|a\|_2^4\le\operatorname{Var}(X)\,a^\mathsf TS_Ba
 \le\operatorname{Var}(X)\|S_B\|\|a\|_2^2.
\]
Cancel for a≠0; the zero case is automatic. A bounded nonnegative symmetric surface row sum gives \(\|S_B\|\le\chi_\partial\). Increasing finite B is valid by monotone sums. This is a bounded norm budget, without a vanishing factor in R. Comparison of bulk variances to the cross normalizer is a further premise where used. The author correctly refrains from ruling out some other Ising-specific way to obtain decay from finite surface susceptibility.

The example of a vector of height R^{-1} on R² sites accurately disproves a purely pointwise-to-ℓ² inference. It is not an actual half-space Ising counterexample. Likewise, ordinary high-temperature path bounds cannot be silently used at β_c.

Even SH19 would suppress only the singleton event. It does not suppress components with 2,3,… contacts, does not yield a uniform positive lower quantile of normalized contact count, and does not bound the relevant likelihood entropy. No original fourth-amplitude or conformal conclusion follows.

## 8. Relation to the fixed-count obstruction and final scope

The peer fixed-count source comparison was read in full for this distinction. Its tree example disproves replacing a conditional product of support likelihoods by the product of the count-projected likelihoods; the exact conditional covariance is positive. SH makes no such replacement. It retains a sum over hole positions of two *deleted-graph half-space* responses. The probabilities, normalizers and bounding graphs are therefore different. There is no conflict and no removal of that peer obstruction by renaming its factors.

The accepted result is an exact finite full-component comparison and its ordered actual-state consequence for one contact. The useful new reduction isolates an unproved boundary-to-bulk response budget. The mathematics SH1–SH22 requires no repair. Before formal adoption, correct the Unit 2 source label/path noted in section 1 and record that provenance-only change. The author object and all inspected caches remain unchanged.
