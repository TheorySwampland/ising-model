# Complete independent review: actual FK boundary cost as a middle-current parity event

Unit: **Ising 3.3.2**, proposed batch **88**. Reviewer: **/root/batch88_global**, a nonauthor of BPC. Review date: **2026-10-09 UTC**. Verdict: **ACCEPT the exact frozen v1, with zero required corrections found in this review**. This verdict concerns BPC1–BPC28 and their stated conditional and fixed-domain scope. It does not establish the moving-root-set probability left open by the manuscript or solve the original conformal-limit problem.

## 1. Exact object, independence and reading boundary

The complete reviewed object is:

- Path: /workspace/scratch/cdace60ee3c4/intake/batch88-boundary/boundary-cost-parity-clearance-v1.md.
- Author freeze: 2026-10-09T09:08:21.056750+00:00.
- Body: **24,754 bytes; 353 literal LF characters**.
- SHA256: **14b36e7c970c3be439f00c63422c49a483617705659c49180eaa381a8d5d929f**.
- Git blob: **74664fdf52d26d9f4e4049cb126aae1a5aaa6f11**.
- Authors recorded in the manuscript and freeze record: **batch88_boundary and root**.
- Equations reviewed: **BPC1–BPC28**, together with the prose proofs, source statement, calibrations and limitation paragraphs.

The full body was received after its freeze and read completely beginning at approximately 09:09 UTC; the complete body was then reread while preparing this record. Its actual file identities were independently recomputed and match the supplied freeze. The named freeze record was read in full. File identity calculations establish the reviewed byte object, not mathematical correctness.

Before receiving the candidate, the reviewer completed source preparation at **09:07:28 UTC** by reading the entire immediate FBR and NBB main manuscripts at the pinned remote main below. That phase was recorded separately in:

/workspace/scratch/cdace60ee3c4/intake/batch88-global/boundary-review-source-preparation.json.

No BPC draft, candidate proof, suggested derivation, four-cycle calibration or author argument was supplied to this reviewer during that preparation. The reviewer did not contribute to BPC's formation. Root's three-block organization, proposed cluster-count certificate and square calibration are disclosed author contributions; root is consequently not counted as an independent reviewer. This review is independent of those authors. The reviewer's separate authorship of the RFM radial comparison does not create authorship of BPC.

The direct source pin is **9e3c4db3b879bb5690167c51f7c30336b57948de**. Complete immediate-source readings were:

| Immediate source | Exact Git blob | Review use |
| --- | --- | --- |
| own work/fk-root-mass-boundary-remainder.md | b2aac4ce2837e5819dd7662f3d374d09bf049031 | Complete main read; physical FK ratio, fixed-domain completion cost, original root-mass normalization, covariance deficit and exact containment mixture checked. |
| own work/fk-cut-edge-response-and-boundary-density.md | a7c5b53b65038c8622b00f07b9a0700e39e3014c | Complete main read; the same actual cut cost, common-edge convention, covariance cancellation and the positive-quantile limitation checked. |

The full BPC source table is the authors' reading record. This reviewer does **not** convert that table into a claim to have independently read every listed ancestor or primary paper in this review. In particular, no new complete review of BS, BMQ, FRA, CM, the plain-pro partition-ratio manuscript or their primary antecedents is claimed. The existing FBR covariance estimate is credited through the fully read FBR proof and its disclosed source chain. No new independent-review vote is assigned to those old sources. The new finite switching identity and its local current limit are reconstructed directly below.

Root AGENTS was read in full. AGENTS2 was not read. There was no mathematical simulation, enumeration, symbolic model calculation, numerical critical-value input, formal verification or mathematical program. All checks below are analytic.

## 2. Model and normalization: BPC1–BPC5

The model remains a finite zero-field ferromagnetic Ising graph, with the normalized spin partition function equal to the vacuum-current partition sum. Putting every graph on the common vertex set is valid: each isolated spin contributes one after the factor \(2^{-|V|}\). In particular, deleting cross edges decomposes the normalized partition as a product without an extra factor for a free block's spin color.

The three disjoint cuts are correctly separated:
\[
 \mathsf a=E(K,D),\qquad
 \mathsf b=E(D,O),\qquad
 \mathsf c=E(K,O),\qquad D=A\setminus K.
\]
The actual physical FK probability ratio from FBR contains the factor
\[
 e^{-J_{\mathsf c}}.
\]
This factor is independent of the subsequent normalization by current partition functions. Its retention in BPC3 is necessary and agrees with the exact physical parameter \(p_e=1-e^{-2J_e}\).

Deleting only \(\mathsf c\) gives the algebraic decomposition
\[
 L_A^H(K)=J_{\mathsf c}
 +\log(Z_H/Z_{H^\circ})
 -\log\!\left(\frac{Z_AZ_{H\setminus K}}{Z_{H^\circ}Z_D}\right).
\]
No conditional law or approximation enters this identity. Turning on only those edges differentiates the log partition function into
\[
 \sum_{e\in\mathsf c}J_e
 \langle\sigma_{e_-}\sigma_{e_+}\rangle.
\]
Each correlation is in \([0,1]\) at every interpolation parameter, including in the other fixed couplings. Consequently \(0\le B_H\le J_{\mathsf c}\). This check uses the actual interpolating correlations and does not substitute an original two-point function, so the mixed-cut cancellation is retained.

Positive FK root-set support is the correct domain for BPC3. The later counting proof itself only requires a finite partition of the vertices, but that greater algebraic generality does not extend the physical ratio to unsupported root sets. Empty blocks and zero couplings are covered by the normalization and zero-count convention.

**Finding:** BPC1–BPC5 are correctly normalized and retain the actual common-edge cost.

## 3. Complete labelled-copy reconstruction: BPC6–BPC12

Fix a total current \(N\) with empty total source on \(H^\circ\). On the base edge set \(E_0\), replace each multiplicity \(N_e\) by that many labelled copies. Write \(L_0\) for their total number and \(k_0\) for the number of positive-support base components, including isolated vertices.

For a component with \(v\) vertices and \(\ell\) copies, its incidence map over \(\mathbb F_2\) has rank \(v-1\): a spanning tree supplies \(v-1\) independent incidence columns, and every column has even coordinate sum. Its image is therefore exactly the even vertex-parity vectors. The affine fiber of an admissible prescribed source has size \(2^{\ell-v+1}\). Multiplying over all components yields exactly
\[
 2^{L_0-|V(H)|+k_0}.
\]
An isolated vertex has one allowable empty-source assignment and no assignment for an odd source. Parallel copies and even multiplicities do not change the rank argument. Edges of coupling zero contribute only zero counts. Thus BPC9 applies to every contributing total current, with no multiplicity truncation.

For the denominator product \(Z_{H^\circ}Z_{H_0}\), all cut counts belong to the first current. The base copies assigned to the second current must have empty source. This is always an admissible parity vector; after that assignment, the first current is sourceless because the total current is sourceless. The number of allocations is the kernel size above.

For the numerator product \(Z_{E_0\cup\mathsf a}Z_{E_0\cup\mathsf b}\), all \(\mathsf a\) copies are forced into the first current and all \(\mathsf b\) copies into the second. The first current's base copies must have source
\[
 S_{\mathsf a}=\partial(N|_{\mathsf a}).
\]
If that prescribed vector has even parity in every base component, its affine fiber has the same size as the denominator's kernel. Otherwise the numerator allocation count is zero. The second current is then sourceless automatically, by the empty total-source condition.

The multiplicity weights are also exact. Assigning \(r\) labelled copies of an edge to one current contributes the binomial factor
\[
 \binom{N_e}{r},
\]
which multiplies \(J_e^{N_e}/N_e!\) into the two original factorial weights. Thus the labelled allocation counts reproduce the actual current products, rather than merely a uniform coloring surrogate. Every summand is nonnegative, so summing all integer totals uses Tonelli without any current cutoff or limiting correction.

It remains to identify the admissible-source test. For a positive-support base component inside \(K\), the only cross-edge exits are in \(\mathsf a\), because \(\mathsf c\) was removed. Summing the even degrees of \(N\) over the component shows its \(\mathsf a\) parity is automatically even. For a component inside \(O\), there is no \(\mathsf a\) incidence. The only nonautomatic conditions are those on the positive-support components inside \(D\). They are exactly
\[
 \alpha_U=\sum_{\substack{e\in\mathsf a\\e_D\in U}}n_e
 \pmod2=0.
\]
Here \(m_e=0\) on \(\mathsf a\), so \(N_e=n_e\). The unique \(D\) endpoint convention counts each entrance once.

Finally the product factorization is
\[
 \frac{(Z_AZ_O)(Z_KZ_{H\setminus K})}
 {Z_{H^\circ}(Z_KZ_DZ_O)}
 =
 \frac{Z_AZ_{H\setminus K}}{Z_{H^\circ}Z_D}.
\]
All factors use the same normalized vertex convention. This proves BPC8 exactly as a probability under the specified independent pair and simultaneously gives \(q_H\le1\). Positivity follows either from the nonzero partition products or the later fixed-cut comparison.

The middle-law warning is substantive and correct. The first \(D\)-restriction inherits sources determined by the active cut counts; it is not sampled as a \(D\)-vacuum current. Only the second \(D\)-restriction is a genuine independent vacuum on the induced \(D\) graph. The proof never replaces either current by a merged FK cluster law, a sourced-current attachment law or a uniform parity law.

**Finding:** BPC6–BPC12 provide a complete valid finite restricted-switching identity with actual integer-current weights.

## 4. Common edges and exact failure event: BPC13–BPC19

For a vacuum current on \(H\), the event that every \(\mathsf c\) count is **zero** has probability
\[
 Z_{H^\circ}/Z_H.
\]
Conditioning on it leaves precisely the vacuum current on \(H^\circ\), because the remaining absolute factorial weights are unchanged. Independence of the second current persists under conditioning on this first-current event. Multiplying by the separate FK factor \(e^{-J_{\mathsf c}}\) proves BPC13. Replacing zero count by even count would give the wrong probability; the manuscript does not do so.

For a \(D\)-component of the support of \(N|_{E(D)}\), the degree sum of the even total current has no positive internal exit to another \(D\)-component. It yields \(\alpha_U+\gamma_U=0\) modulo two. This proves BPC14 and shows that every offending component has a positive, odd entrance count on each cut.

The parity of the **number** of offending components is another constraint. Summing even degrees of \(n\) over all of \(K\) gives an even total count on \(\mathsf a\) when \(\mathsf c\) is absent. That total has parity \(\sum_U\alpha_U\). Hence
\[
 Q_K\in 2\mathbb N_0,\qquad
 \mathcal E_K=\{Q_K=0\},\qquad
 \mathcal E_K^c=\{Q_K\ge2\}.
\]
This is not a statement about how many geometrical cut edges are incident to \(K\). It concerns full current multiplicities. Without the zero-common-edge restriction, the \(\mathsf c\) counts may change the parity, exactly as the manuscript warns.

Every offending component contributes to \(M_K\), so \(Q_K\le M_K\). Thus \(M_K\le1\) is sufficient for the exact event. It is not necessary. The factorial-moment inequality follows pointwise from
\[
 1_{\{M_K\ge2\}}\le M_K(M_K-1)/2.
\]
Likewise \(1_{\{Q_K\ge2\}}\le Q_K/2\) gives the alternative bound. Both expectations remain in the precise pair BPC6. The positive-part operation is harmless because probabilities are nonnegative.

Combining the probability lower bound with \(B_H\le J_{\mathsf c}\) yields
\[
 L_A^H(K)\le2J_{\mathsf c}-\log\eta
\]
under the stated \(\eta\)-probability premise. No estimate for that premise is manufactured by this algebra.

**Finding:** BPC13–BPC19 correctly distinguish the exact parity event, its sufficient two-channel certificate, and the unpaid probability of that certificate.

## 5. Fixed critical local current limit: BPC20–BPC22

The order of limits is correct. First \(A=B_T\) and the finite supported set \(K\) are fixed. Once the containing free box contains all their neighbors, the cut edge lists and \(E(D)\) are fixed. The event, \(Q_K\), and \(M_K\) depend on this finite list only. No positive-support component in the infinite exterior is queried.

For any fixed finite edge list \(F\), scaling only the selected couplings by \(z_e\in[0,1]\) multiplies each current weight by \(\prod z_e^{n_e}\). The corresponding spin partition ratio is the expectation of the finite-spin function in BPC20. The generating-function formula is therefore exact, including at \(z_e=0\).

For the stated free-volume exhaustions on a graph with fixed edge deletions, GKS monotonicity gives limits of all even finite-spin moments; odd moments vanish at zero field. Those moments determine each finite spin distribution by finite Fourier expansion. Thus the bounded local spin expectation on the right of BPC20 has a limit even though that function need not itself be monotone.

Differentiating the current partition in one positive edge coupling, or reading the factorial series directly, gives
\[
 E n_e=J_e\langle\sigma_{e_-}\sigma_{e_+}\rangle\le J_e.
\]
At zero coupling the count is identically zero. A union bound and these finite means give uniform tightness of the count vector on the fixed finite edge list. Any subsequential limit has the same generating function; uniqueness of probability generating functions on \(\mathbb N_0^{|F|}\) identifies the limit. Since the state space is countable and the limiting probability has total mass one, pointwise probability convergence strengthens to total variation: choose a finite set carrying almost all limiting mass and control the complementary masses. This supplies convergence for the exact count events, not just their polynomial approximations.

For two independent currents, finite-list product laws also converge in total variation. The variables \(Q_K\) and \(M_K\) are bounded by \(|D|\) at fixed \(K,T\), so their bounded moments in BPC18 pass without a separate integrability assumption. The same argument handles the zero-\(\mathsf c\)-count event for the alternative pair on \(H\).

The existence and positivity of \(q_T(K)\) have both been paid. For clarity, one can rewrite the finite logarithm as the difference between the increment from adding \(\mathsf a\) to the isolated base graph and the increment from adding \(\mathsf a\) after \(\mathsf b\). The first increment is nonnegative; the second is at most \(\sum_{\mathsf a}J_e\). Hence
\[
 e^{-\sum_{\mathsf a}J_e}\le q_H(K)\le1.
\]
This fixed-\(K\) lower bound allows passage of the logarithm. Its exponent may grow with a moving \(K\); it is not a uniform geometric estimate.

The interpolation defining \(B_H\) uses only finitely many common edges. For each interpolation parameter the relevant local spin correlation has a free-volume limit, and the integrand is bounded by a finite sum of couplings. Dominated convergence therefore gives \(B_T\) with the same bounds. Combining these limits with the actual fixed-domain FBR ratio produces BPC22.

The resulting infinite-current notation is a notation for these consistent local limits on the prescribed graphs. It does not evaluate an infinite partition function. No statement about absence of infinite components in a sum of currents, whole-current total variation, positive-field current uniqueness or a simultaneous \(T,H\) limit is needed.

**Finding:** BPC20–BPC22 give a sufficient and correctly ordered fixed-domain passage at the original critical coupling.

## 6. Original FK mass law and conditional scale statement: BPC23–BPC26

The original measure remains
\[
 d\nu_{R,T}^{\rm f}
 =\frac{|K_T\cap B_R|}{\chi_{R,T}^{\rm f}}\,
 d\phi_{B_T}^{\rm f}.
\]
The integer mass counts physical sites, and the coupling is the prescribed critical physical FK coupling. The manuscript does not substitute a current-component mass, square this bias, add a boundary tilt or renormalize it by the desired event.

For fixed finite \(T\), there are finitely many possible root sets \(K\), so mixing the just-constructed conditional current laws against this root-set distribution defines the experiment \(\Pi_{R,T}\) without an additional measurable-selection issue. Its \(K\) marginal is exactly \(\nu_{R,T}^{\rm f}\). This conditional construction does not identify \(K\) with any component of the sampled currents.

Substituting the exact cost identity into the existing FBR containment mixture gives the equality in BPC24. Conditional on \(K\),
\[
 q_T(K)\ge P(M_K\le1\mid K),
 \qquad
 e^{-\beta_cN_T-B_T}\ge e^{-2\beta_cN_T}.
\]
Averaging these inequalities proves its lower bound. Restricting to \(N_T\le n_*\) proves BPC25. Applying the factorial-moment inequality within that same sector proves BPC26. These are full-experiment probabilities; no favorable conditional event is taken as having unit mass.

The FBR covariance comparison pays \(1-\delta_{R,T}\) when \(T=cR\) with a sufficiently large fixed \(c\). That known input does not pay either the bounded-\(N_T\) sector or the current-channel probability. The local lower bound \(q_T(K)\ge e^{-\beta_c|\mathsf a|}\) from Section 5 is not uniform on the moving root distribution and cannot be used as a replacement.

The exact extra premise needed for a scale-uniform conclusion can therefore be stated without ambiguity: find fixed finite \(c,n_*\) and a fixed \(p_*>0\) such that, at the chosen growing scales,
\[
 \Pi_{R,cR}(N_{cR}(K)\le n_*,\,M_K\le1)\ge p_*.
\]
Alternatively one may control the less restrictive exact parity-clearing probability in the cost-weighted mixture. The manuscript proves neither alternative. No SQ hypothesis or vanishing-Binder premise is hidden in BPC24–BPC26, and no Binder lower bound follows merely from their algebra.

**Finding:** the averaged form preserves the actual FK law and leaves its one new geometric probability explicitly open.

## 7. Analytic calibrations and scope of the entropy discussion

For the induced square \(k,u,o,v\), the base middle graph has two isolated vertices. The only even edge subsets of the full square are the empty set and the whole cycle, giving
\[
 Z_H=(\cosh J)^4(1+\tanh^4J).
\]
The two three-vertex induced subgraphs are two-edge trees, each with partition \((\cosh J)^2\). Their ratio is BPC27. Equivalently the vacuum-current sectors have all four edge parities even or all four odd, with weights \((\cosh J)^4\) and \((\sinh J)^4\). In the odd sector the two different middle vertices each have odd entrance parity. The event probability is exactly \(1/(1+\tanh^4J)\).

This example checks two distinctions. The full support of an all-odd square current is connected, so counting full-graph components misses the two offending middle components. Giving every edge count two has strictly positive weight and yields \(M_K=2\) but \(Q_K=0\), so the sufficient certificate is genuinely stricter than the exact event.

For the direct single-edge case, \(D\) is empty and \(q=1\). A vacuum current on that edge has even count, and the zero-count probability is \(1/\cosh J\). BPC13 multiplies it by \(e^{-J}\), obtaining
\[
 e^{-J}/\cosh J=1-\tanh J,
\]
the correct FK nonconnection probability. This recovers the already credited FBR pendant calibration, not a newly claimed example.

The entropy limitation is appropriately modest. No product law or uniform conditional law for the parity vector was derived, so its all-zero atom cannot be bounded merely from an unspecified entropy bound. The separate exact relative-entropy identity
\[
 D(P\Vert P_{\rm cont})=E_P L+\log E_Pe^{-L}
\]
is correct whenever the displayed quantities are interpreted on the finite supported law here. By itself it bounds neither of its two cost terms. The manuscript therefore supplies no unjustified color-entropy payment.

These calibrations were checked analytically, not by a finite-graph program.

## 8. Accepted contribution and remaining gap

This review accepts the following bounded contribution:

1. An exact probability representation of the actual FBR completion cost using a specified independent pair of vacuum currents, after the direct common edges are kept explicit.
2. A middle-component parity event whose failure requires an even number of offending channels, at least two.
3. A coarser one-channel sufficient certificate and corresponding conditional factorial-moment bounds.
4. A fixed-domain critical local-current limit and an averaged criterion under the unchanged physical FK root-mass bias.

The general labelled-current switching method is standard and is not accepted as a new general theorem. The bounded novelty claim is the actual-cost specialization, its precise middle event and the same-law conditional test. The authors disclose that their source search was not exhaustive, so this review makes no literature-wide or repository-wide priority claim.

No necessary correction was found in the exact frozen v1. There was no silent manuscript edit, and the reviewer did not become a coauthor by supplying a new proof step to the authors. The analytic reconstructions in this record explain verification of the frozen argument.

The accepted theorem leaves the moving-\(K\) channel probability unpaid. It therefore does not by itself establish a uniform positive root-mass confinement probability, an original non-Gaussian amplitude, a Binder floor, a full-real-mesh law, a pure-power normalization, conformal covariance or complete OS/Möbius conclusions. The original research objective remains **OPEN**.

The manuscript may be advanced with this precise acceptance and limitation. The natural next mathematical target is its explicit actual-law probability or factorial-moment estimate, rather than treating the existence of the representation as an estimate of that probability.
