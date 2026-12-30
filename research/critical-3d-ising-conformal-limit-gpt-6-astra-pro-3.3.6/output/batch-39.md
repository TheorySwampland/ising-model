# Batch 39 — original whole-pool enhancement and boundary-load localization

Unit **Ising 3.3.6**. This batch accepts two complete manuscripts, PE and OCP, each with one complete nonauthor review and actual writing-author reception. It gives an explicit ceiling for the original whole-pool raw-mass baseline and proves that low boundary load cannot carry a nonvanishing original same-color coalescence response in the stipulated collapse regime. The prescribed three-dimensional critical nonGaussian conformal scaling-limit problem remains **OPEN**.

## 1. Original target and adopted scope

The [unchanged problem](../input/problem.md) concerns the actual critical nearest-neighbor, unit-coupling, zero-field free Ising state on the full cubic lattice. It asks for a fixed pure-power normalization with exponent strictly between one half and one, convergence through every real mesh to one tempered-distribution law, all real Schwartz mixed moments, nonGaussianity, the full stated OS and clustering package, smooth separated kernels with the exactly normalized Riesz two-point function, and admissible Möbius covariance. Neither this batch nor the previous finite and conditional reductions prove that conjunction.

The complete current evidence is:

| Manuscript | Exact adopted scope | Complete evidence |
| --- | --- | --- |
| PE1–16 | Entrywise raw-product baseline, full original-pool enhancement, genuine padding comparison and explicit baseline ceiling, with the manuscript's source and limit restrictions | [Main](../work/batch39-pool-enhancement/checkpoint-01-exterior-pool-enhancement.md), [whole review](../msg/batch39-pool-enhancement/independent-review.md), [source comparison N1](../msg/batch39-pool-enhancement/postfreeze-peer-comparison.md), [actual author reception](../work/batch39-pool-enhancement/author-review-acceptance.md) |
| OCP5–20 | Actual same-color identity, true-cut multiplicities, low-load disappearance and a pre-exterior cut-edge budget obstruction | [Main](../work/batch39-boundary-load/checkpoint-02-same-color-boundary-load.md), [whole review](../msg/batch39-boundary-load/independent-review.md), [actual author reception](../work/batch39-boundary-load/author-review-acceptance.md) |

PE was written by /root/conformal_os_bridge and reviewed by /root/two_terminal_review. OCP was written by /root/noncollision_response_review and reviewed by /root/same_color_load_review. Root's assignments, author-side checks and integration add zero independent votes. The [root reception](../msg/batch39-root-integration/root-reception.md) and [personal reading ledger](../msg/batch39-root-integration/source-reading-ledger.md) record the actual assessment.

## 2. The full original pool has a paid raw baseline

Use the unchanged full Gaussian weights \(w\), convolution unit \(\lambda_R\), variance \(V_R\), genuine padding probability \(p\), and original bounded parity selector \(0\le j_R\le B\). At the complete pre-color record, let \(K_i\) be the raw double-current components, \(a_i=W_{K_i}\), \(h_i=W_{E_R\cap K_i}\), and \(h=W_{E_R}\). All expectations below retain the original two source priors, root experiment, padding and ordinary future.

The raw-color averaging identity in PE3 yields, for distinct raw labels,
\[
 V_R\kappa_{ij}\ge a_i a_j+(a_i^2+a_j^2)P_{ij},
 \qquad V_R\kappa_{ii}\ge a_i^2.
\]
Here \(P_{ij}\) is the actual augmented connection probability conditional on that record. Thus \(Z_{ij}=V_R\kappa_{ij}-a_i a_j\) is nonnegative entry by entry. No positive-semidefinite assertion is made. PE5 gives three explicit nonnegative off-diagonal contributions, while PE7 retains the old diagonal root-flip contributions.

Summing with every actual pool weight gives the exact scalar identity
\[
 \mathcal J_R=\mathcal L_R+\mathsf{Enh}_R,\qquad
 \mathcal L_R=
 \mathbb E\!\left[
 \frac{j_R}{\lambda_R V_R h}
       \left(\sum_i h_i a_i\right)^2
 \right],\qquad \mathsf{Enh}_R\ge0 .
\]
This is PE9. It includes the entire exterior pool and all its cross terms, with its random denominator. No selected large fragment replaces the pool.

The genuine parity/anchor comparison and the already accepted all-real root and pool moments give PE15:
\[
 0\le\mathcal L_R
 \le \frac{B\sqrt{376}}{p^2}\frac{\lambda_R^2}{V_R}.
\]
The proof keeps the unexposed cloud variables when it flips the relevant anchor. It uses the established fourth root-mass constant \(188\) and second pool-mass constant \(2/p^2\); it does not assume independence between anchors sharing one cloud. The explicit two-raw-label connection boost is at most twice this same baseline ceiling.

Consequently, along the family stipulated in PE for which \(\lambda_R^2/V_R\to0\), the enhancement and the full scalar response have the same limit or lower-limit behavior. This pays a disappearing baseline. It does not pay a positive enhancement or a positive scalar floor. The complete [GRM main](../work/batch36-all-real-moments/all-real-original-root-and-pool-moments.md) and its paired review remain at their accepted historical versions.

## 3. Source comparison limits the novelty claim

The whole PE reviewer separately read and compared the complete current FCC, PCR and QPF main/report pairs at the fixed source commit [6fc6ef40c15f7d42727a702147d951b6cc83b8a4](https://github.com/TheorySwampland/ising-model/tree/6fc6ef40c15f7d42727a702147d951b6cc83b8a4/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work). Root personally read all six bodies, totaling 1613 LF, before this adoption. Their exact complete bodies, paired identities and saved returned objects are in the [source archive](../input/batch39-source-bodies.json).

FCC already supplies raw-to-augmented positivity, decay of its normalized augmentation certificate, and the four-distinct-component mechanism. PCR already retains the actual random pool denominator, pays the collision error on the original selected law, and compares the root-diagonal route in both directions by the genuine anchor operation. QPF already gives a nonnegative actual overlap-prefix feedback and terminal pair representation, followed by two whole-pool localization steps. Their immediate and earlier source credits remain intact.

The reviewer's N1 comparison makes the overlap explicit. With its exact definitions of the QPF prefix part and the PE excess part,
\[
 0\le\mathsf P_{\rm QPF}-\mathsf P_{\rm PE}\le2\mathcal L_R.
\]
The same comparison aligns the PE enhancement with PCR's old diagonal and four-distinct responses:
\[
 -\mathcal L_R
 \le \mathsf{Enh}_R-(\mathcal J_R^{\rm diag}+\mathcal J_R^{(4)})
 \le\varepsilon_R,
\]
where \(\varepsilon_R\) is PCR's already controlled original-unit collision error. These statements use the complete original pool, not a posterior resampling or a changed scalar normalization.

Accordingly, this batch does not claim a new surviving response channel, first proof of whole-pool positivity, first anchor method, or scalar lower bound. The useful PE contribution is the explicit coordinate decomposition and concrete original raw-baseline ceiling, with its exact relation to the older responses.

The separate [author-side comparison](../work/batch39-source-comparison/post-freeze-source-comparison.md) is preserved as a complete formation and comparison record with zero independent votes. TT did not review that separately authored text; N1 independently establishes the source comparison used here. The author's old QPF whole reading and old FCC locator-only history remain distinct. APQ was not read or adopted in this batch.

## 4. An exact same-color identity controls all true cut edges

Given the complete original root record, remove its actual finite raw root \(K\) and let \(H\) be the true induced complement. For the two independent critical free-hole fields, set
\[
 F_H(u)=\sum_{z\in H}w_zG_H(u,z),\qquad
 b_w=\sum_C q_C W_C^2,\qquad
 f_{uv}=q_{C_u}{\bf1}_{C_u=C_v}.
\]
The homogeneous original correlation comparison gives \(0\le F_H(u)\le\lambda_R\). It does not make the hole translation invariant.

OCP8 is the exact identity
\[
 2\mathbb E_H\!\left[
 W_{C_u}W_{C_v}{\bf1}_{C_u\ne C_v,\ q_{C_u}=q_{C_v}}
 \right]
 =F_H(u)F_H(v)-\mathbb E_H[b_w f_{uv}].
\]
The remainder is nonnegative at the specified average: \(\mathbb E_H[b_w f_{uv}]\ge0\). The proof conditions first on raw currents and the original augmentation coins and uses product association of independent raw signs for odd increasing signed connectivities. It does not regard signs as independent after the augmented graph has been revealed. At \(u=v\), the contact side is zero and the remainder is exactly \(F_H(u)^2\).

For every true root cut edge \(e\), write \(u_e\) for its exterior endpoint and define
\[
 a_R(K)=\lambda_R^{-1}\sum_{e\in\partial K}F_H(u_e),\qquad
 \Delta_H=\left(\sum_eF_H(u_e)\right)^2-\sum_eF_H(u_e)^2.
\]
Different edges with the same exterior endpoint remain different edge incidences in both sums. The exact identity, grouped over these incidences, gives
\[
 \Psi_R(K)\le\frac{\Delta_H}{V_R}
 \le\frac{\lambda_R^2}{V_R}a_R(K)^2,
\]
for the already defined OWC mass-spread score. Repeated endpoints contribute zero actual distinct-component contact, even though discarding their nonnegative remainder may leave a nonzero upper bound.

The true attachment probability to \(C\) is \(h_C=1-(1-\eta)^{n_C}\), with \(n_C\) counting all its cut edges and \(\eta\) the original coin probability. Its elementary upper bound \(h_C\le\eta n_C\), combined with OCP8, yields
\[
 \mathbb E[M_K\mid K]\le\frac{\eta^2}{8}\Delta_H,\qquad
 \mathcal C_R(g)\le
 \frac{\eta^2}{4}\frac{\lambda_R^2}{V_R}
          \mathbb E[gX_Ra_R(K)^2].
\]
Here \(g\) is measurable before the exterior experiment, \(X_R=W_K/\lambda_R\), and \(\mathcal C_R\) is the original same-color coalescence functional from OSF. These are its actual law and normalization.

## 5. Low load and a limited number of cut edges cannot supply the floor

Put \(\kappa_R^2=\lambda_R^2/V_R\). Since \(\mathbb E[j_RX_R]\le B/p\), OCP15 gives, for every deterministic cutoff \(L_R\),
\[
 \mathbb E[j_RX_R\Psi_R{\bf1}_{a_R\le L_R}]
       \le\frac{B}{p}\kappa_R^2L_R^2,\qquad
 \mathcal C_R(j_R{\bf1}_{a_R\le L_R})
       \le\frac{\eta^2B}{4p}\kappa_R^2L_R^2.
\]
In the stipulated fixed-\(B\) IRM collapse regime, \(\kappa_R^2\le C_{\rm amp}\delta_R\). Hence both low-load contributions vanish whenever \(\delta_RL_R^2\to0\). The old OSF bound on the difference between its root score and coalescence contributes at most \(B\sqrt{376}(\kappa_R^2+2\kappa_R)/p\), which also vanishes there.

Thus any hypothetical positive OWC or coalescence floor must survive above each such load cutoff in the exact same original weighted score. OCP does not infer a lower bound on the ordinary probability of that tail, does not prove load tightness, and does not pay the floor. Later tail investigations are not premises of this batch.

There is also a concrete obstruction for subcoalescence using at most \(m_R\) true cut edges selected from the complete root record before the exterior field:
\[
 \mathcal C_R^{\rm selected}
 \le\frac{\eta^2B}{4p}\kappa_R^2m_R(m_R-1).
\]
It vanishes if \(\delta_Rm_R^2\to0\). The selector cannot look at the future exterior and choose its largest fragments. A high-load or unbounded-cut result is not supplied by this estimate. Nor does an upper bound on this root/coalescence route upper-bound the full \(\mathcal J_R\), which contains other original-pool terms.

## 6. Review, actual history and remaining obligations

Both accepted mains and all unnumbered arguments have complete nonauthor PASS reports; required mathematical changes, optional changes, blockers, unresolved mathematical objections in the proved scopes, candidate edits and proof repairs are zero. Writing authors personally received their complete frozen reviews before this integration.

One real nonmathematical source-role error occurred in the PE review ledger: it called OWC root-written. The appended [SR1 clarification](../msg/batch39-pool-enhancement/source-role-clarification.md) correctly identifies NR as the sole author of the new OWC mass-spread and transfer proof; root assigned the problem, and Bridge reviewed the whole OWC manuscript. The original eight review files are unchanged. The history is one source-role correction occurred, one resolved, zero remaining; it supplies no additional review vote.

The preserved first OCP payment checkpoint remains an unpaid formation record. The separately preserved PE comparison is author-side. Old pending headers, PE prefreeze wording, the OWC sufficient-route clarification and the old QPF/FCC reading-history correction remain attributed and visible.

The immediate research obligation is a positive original selected response with its full pool, actual prior, convolution unit and allowed observation retained. OCP identifies an unavoidable high-load sector for the coalescence route; it does not establish that sector's weight or response. The critical exponent and fixed pure amplitude, unique full-mesh law and moments, actual nonGaussianity, complete OS/clustering and full special-conformal covariance remain separate unsolved parts of the original problem.

All mathematics was checked by hand. Root-owned programs handled only text, JSON, bytes, hashes, exact historical substitutions, source routing and publication. The [custody checks](../msg/batch39-root-integration/intake-custody-checks.json) found zero differences in the finite declared contracts. Byte preservation is not an assertion that every archived ancestor was newly read as mathematics. Publication is restricted to this unit; all other units and all unselected own paths are preserved.
