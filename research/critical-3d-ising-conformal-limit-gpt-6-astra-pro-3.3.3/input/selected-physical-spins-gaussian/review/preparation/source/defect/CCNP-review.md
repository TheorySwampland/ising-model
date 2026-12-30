# Independent review of colored-cluster nonpercolation

Review date: 2026-10-08. Status: accepted after an introductory total-variation scope clarification. No displayed equation, constant, or proof step required mathematical correction.

This is a fresh nonparticipant audit of the frozen proof, equations (1)–(21), including (21a). The final reviewed source has SHA-256 `509aa9c903be1a9fd04f1c8322f5ba8296fefee4d76593c2c709e1e394ff17b3`. The reviewer had no role in proposing or developing this proof. A separate supporting reviewer, also assigned after the written freeze, checked the two primary sources and the uniqueness theorem's applicability. The author, research lead, coordinating contributor, and earlier source-checking contributor remain contributors, not independent reviewers.

The audit read the actual cluster-domain identity, the sparse-defect theorem, the original normalization argument in [the transcript note](../../../../../../../critical-3d-ising-conformal-limit-defect/work/admissible-transcript-budget.md), and the conditional-GHS source-star step in [the localization proof](../../../../../../../critical-3d-ising-conformal-limit-defect/work/current-localization.md). The sparse theorem is an accepted input here; its complete combinatorial proof was not re-certified as a new result. The primary Burton–Keane PDF and the Duminil-Copin–Panis equations used below were inspected directly. No old verifier was rerun, no numerical experiment was used, and no budgeted cluster or history scan was substituted for an argument.

## Rechecked clarification

The original introduction said that finite-volume full colored-cluster laws converge in total variation. The reviewer requested that this be explicitly limited to joint complete-cluster laws for any fixed finite collection of typed roots. The author made that introductory change and refroze the source. The reviewer read the actual revised introduction and obtained the final hash above. The body already had the correct finite-root scope; its equations were unchanged. Acceptance does not assert total-variation convergence of the full infinite bond configuration or its entire cluster partition.

## Integrated weight and finite modification

For a fixed allocation, write the first replica spin as the sign variable and the second as that sign times the allocation. An edge with different allocations has zero combined energy. On an edge with equal allocations, the combined Ising coupling is \(2\beta\), and its Edwards–Sokal expansion has closed weight \(e^{-2\beta}\) and open weight \(e^{-2\beta}(e^{4\beta}-1)\). Summing the sign on each resulting component gives exactly (1), with partition function \(Z_G^2\).

The component count must include every vertex, including isolated vertices in either allocation. With this convention, it equals the sum of the two monochromatic component counts. Recoloring an isolated vertex does not create or remove a component in this total count.

The force-open map is valid in each fiber of the other plus bonds. If an endpoint was minus, it had no incident open plus bond. Changing it to plus therefore preserves every previously open plus bond. Closing all incident minus bonds removes every newly invalid minus bond, and no other plus bond is changed. The incident-edge set has at most \(6+6-1=11\) edges. If \(r\) minus bonds are deleted, then

\[
0\le r\le11,\qquad
\Delta o=1-r,\qquad
\Delta k\ge-1,\qquad
\Delta m_{\rm same}\le11.
\]

Consequently the weight ratio is at least

\[
\frac12e^{-22\beta}v_\beta^{1-r}
\ge\frac12e^{-22\beta}\min\{v_\beta,v_\beta^{-10}\},
\]

which is precisely (2). Deleting edges can only increase the component count; the new plus edge reduces it by at most one. This remains true when the edge being opened was itself a deleted minus edge.

For a fixed image, the original two allocations and at most eleven incident minus bits determine a preimage, since the original plus value of the distinguished edge is known to be zero. Thus \(4\cdot2^{11}=2^{13}\) is a valid upper bound, even though many assignments counted this way are invalid. Summing over each fixed-plus fiber gives \(c_\beta Z_0\le2^{13}Z_1\), proving (3)–(4).

Closing only an open plus edge is injective. It leaves the equal-allocation count unchanged, decreases the open count by one, and increases the component count by zero or one. Its weight ratio is at least \(v_\beta^{-1}\), proving (5). Every finite plus pattern has positive marginal weight by choosing all allocations plus and all minus bonds closed. The finite conditional probabilities therefore exist for every other-plus pattern. These are statements about the integrated plus marginal, not unrestricted finite energy of the constrained joint coordinates.

## Infinite marginal

The two free Ising replicas and independent edge coins give exactly the finite joint-color construction. Local spin convergence therefore implies local convergence of allocation and bond data. The free infinite-volume state is translation invariant: translating the exhausting finite graphs gives the same free limit. The coin rule commutes with translations, so its bond marginals are stationary.

Equation (6) follows by averaging the finite conditional inequalities against a nonnegative cylinder function of the other plus bonds. All its terms are local expectations, so the bounds pass to the limit. Conditioning on increasing finite subsets of the other bonds and applying martingale convergence proves (7) for the sigma-field of all other plus bonds, not just for finite conditioning events.

For a finite set \(F\), reveal its prescribed bits successively conditional on \(F^c\). At each step, the one-bit conditional probability is an average of a full-rest conditional probability from (7), and is at least \(\epsilon_\beta\). Multiplication gives (8). More explicitly, for any positive-probability event \(E\), its projection \(B\) onto the outside coordinates satisfies

\[
\mathbb P(\text{overwrite}_{F,a}(E))
\ge\epsilon_\beta^{|F|}\mathbb P(B)
\ge\epsilon_\beta^{|F|}\mathbb P(E)>0.
\]

The projection is measurable because only finitely many coordinates are removed. Thus (8) gives the required finite-modification property without an association assumption.

## Uniqueness and critical decay

In the actual [Burton–Keane PDF](https://sites.math.northwestern.edu/~auffing/papers/BurtonKeane.pdf), Definition 2 and Theorem 2 appear on printed p. 503. The hypotheses are stationarity and finite energy; ergodicity is not an additional hypothesis. The proof performs its own ergodic decomposition. The numbered theorem is formally a site theorem, while the abstract on printed p. 501 explicitly announces the extension of the arguments to bond percolation. The frozen proof accurately identifies that distinction. The nearest-neighbor cubic bond marginal with (8) lies within this bond extension.

Equation (9) is obtained before any assertion of equality between an infinite connection probability and a correlation. For distinct roots, a plus-bond path constrained to a fixed finite box is local and is contained in the finite model's unrestricted colored connection event. Its finite probability is therefore at most \(G_\Lambda(x,y)/2\). Local convergence followed by increasing the path box proves (9), since every connection has a finite witnessing path.

For (10), stationarity gives mean \(\vartheta\) for the spatial average of infinite-component indicators, and Jensen bounds its second moment below by \(\vartheta^2\). Uniqueness turns every off-diagonal product of infinite-component indicators into a connection indicator. The diagonal and all pairs at distance at most \(L\) contribute at most \((2L+1)^3/|Q_N|\); the remaining normalized contribution is bounded by half the indicated correlation supremum. Ordinary graph connectivity at identical roots is not incorrectly identified with colored connectivity.

The free-volume state and the maximum-norm convention are explicit in [Duminil-Copin–Panis v2, introduction and equation (1.6)](https://arxiv.org/html/2404.05700v2#S1.E6). That equation gives \(G_c(0,z)\le C/|z|_\infty\) for nonzero \(z\) in dimension three. Enlarging the constant permits \(1+|z|_\infty\) in the denominator. Thus the supremum in (10) tends to zero. Taking \(N\) large first and \(L\) large second proves \(\vartheta=0\); countability of the vertex set excludes every infinite plus component. Flipping the second zero-field replica exchanges the two colors and excludes every infinite minus component. Neither an ergodic theorem for these indicators nor independence among them is required.

## Complete root cluster

The empty state is essential. A root outside the plus allocation is an isolated vertex of the ordinary plus-bond graph but has empty plus cluster in the colored convention. For a nonempty finite set \(S\), the full-cluster event specifies plus allocation on \(S\), internal plus connectivity, and closure of every plus edge on its ambient boundary. It is local once that boundary lies in the finite box. The empty event is local as well.

This proves pointwise convergence of the masses in (11). Nonpercolation makes the limiting masses sum to one on the countable space of finite cluster sets together with the empty state. Pointwise convergence to a probability mass function implies convergence in total variation, proving (12). A finite tuple of typed roots has the same countable-state argument: each fixed tuple event is a finite intersection of local events, and every limiting cluster is finite. Repeated roots, opposite types at one root, and coincident cluster sets cause no exception.

Membership of a fixed vertex is a bounded observable of its complete root cluster, so (13) follows from this total-variation conclusion and the finite colored connection identity. For repeated marks, it gives \(A_{xx}^+=\mathbf1_{\{\eta_x=+\}}\), rather than the always-true ordinary graph connection. The exact identity is therefore established after nonpercolation and is not used circularly in (9)–(10).

## Actual four-mark law

The original nonnegative weights give \(W_i>0\), the prior \(\pi_{\mathbf x}\) sums to one, and the finite source union has only finitely many marked tuples. Positivity of the critical two-point function makes both limiting pair normalizers positive. Averaging (13) with the original weights gives exactly \(\mathbb P_c(A)=q_{12,c}\) and the analogous partner normalizer \(q_{34,c}\).

For each tuple, the joint complete-cluster laws of \(C_{x_1}^+\) and \(C_{x_3}^-\) converge in total variation. Their finite mixture with \(\pi_{\mathbf x}\) does too. The first-pair event is a fixed membership event on these variables and has a positive limiting probability. Conditioning therefore preserves total-variation convergence, proving (15). The physical marginal is precisely the original law tilted by \(Q_{12}^+/\mathbb E Q_{12}^+\). All four marks and both original normalizers remain present.

To check (16), condition in finite volume on the allocation and both FK colors. Each monochromatic cluster has an independent fair sign. Averaging \(\varphi_{x_3}^-\varphi_{x_4}^-\) gives the minus connection indicator, including when the two marks coincide. The event \(C_{x_1}^+=S\) is invariant under every minus-cluster sign flip, so it can be retained in this averaging. Its spin-and-coin expression is local. The joint cluster total-variation result identifies the limiting left side as the actual infinite-volume numerator. Dividing by a positive limiting cluster mass gives the stated conditional-partner limit.

The finite deficit identity can also be reconstructed directly, including repeated marks. With \(s=(\sigma+\widetilde\sigma)/2\) and \(a=(\sigma-\widetilde\sigma)/2\), replica expansion and cluster-sign averaging give

\[
\mathbb E(A_{12}^+A_{34}^-)
=\mathbb E(s_1s_2a_3a_4)
=\frac{U_4(x_1,x_2,x_3,x_4)+2G_{12}G_{34}}8.
\]

Independent weighted summation of all four marks and disintegration by the complete first cluster yield (17) with exactly \(-\kappa/(2C_{12,c}C_{34,c})\). Its coefficients form a probability distribution under the actual first-pair source law. Since \(0\le y\le1\) and \(q_{34,c}>0\), the score is bounded, giving absolute convergence without a sign assertion for individual terms.

The stronger signed-measure claim also holds. The conditional joint law in (15) converges in total variation; the scores \(1-\mathbf1_{\{x_4\in C_{x_3}^-\}}/q_{34,\Lambda}\) converge uniformly to a bounded score because \(q_{34,\Lambda}\to q_{34,c}>0\). Multiplication and projection onto \((\mathbf x,C_{x_1}^+)\) preserve this convergence. Hence the signed contribution converges uniformly over all choices of cluster sectors at this fixed source scale. No uniform convergence of individual conditional kernels is needed.

## Moving boundary

Total-variation convergence supplies a finite family of marked limiting cluster states with arbitrarily large source-conditioned mass. The complete cluster and its ambient one-neighborhood for every state in this family lie inside all sufficiently large boxes. Thus every boundary-touching state eventually lies outside this family, whose finite-volume probability is arbitrarily small. This proves disappearance of the moving boundary sector, rather than only convergence of a fixed local event.

The score is uniformly bounded throughout a sufficiently large box tail at fixed \(R\), so the absolute signed contribution of that sector also vanishes. This argument applies to any geometric selection of the whole cluster. It makes no uniform-rate assertion when the source supports and \(R\) grow.

## Whole-cluster sparse bound

The borrowed sparse theorem uses the ambient induced graph on \(S\), retains all internal FK configurations, and bounds the sum of the entire class with \(b(S)+c(S)\le\gamma(|S|-1)\). Its root-uniform tail is the stated \(F_\gamma(L)\), with \(\gamma=1/4096\) and \(\theta=99/100\). The finite-box condition is that the full ambient boundary is present.

For each fixed finite domain, that condition eventually holds and its probability has the local limit already established. Applying the nonnegative sum bound to finite subfamilies and then increasing them proves the same full tail bound in the critical law. Since the actual source cluster is finite and contains both successful marks, separation at least \(L\) implies \(|S|-1\ge L\). Averaging with the unchanged prior, whose total is one, and dividing by the actual \(q_{12,c}\) gives (19), without an extra source-tuple count. The moving-boundary argument and (15) identify this as the limit of the unrestricted finite-box whole-cluster sector.

For (20), \(|1-y/q_{34,c}|\le1/q_{34,c}\), so the absolute signed contribution is bounded by \(F_\gamma(L)/(q_{12,c}q_{34,c})\). The exact identity

\[
\delta_c=\frac{\bar c_c}{4q_{12,c}q_{34,c}}
\]

cancels both normalizers in the relative bound when \(\bar c_c>0\).

The union-of-supports diameter condition is the one needed for the all-direction critical lower bound recorded in [Duminil-Copin–Panis, equation (1.7)](https://arxiv.org/html/2404.05700v2#S1.E7). It gives both pair normalizers a lower bound \(cR^{-2}\). The actual conditional-GHS calculation in the localization proof yields \(-U_4\ge2G_{12}G_{13}G_{14}\), including repeated labels. Independently averaging every original source coordinate therefore gives \(\bar c_c\ge cR^{-6}>0\). Taking \(L=\lceil\rho R\rceil\) proves precisely the powers \(R^2,R^4,R^6\) in (21).

The successful first-pair separation makes \(|\mathcal C|-1>0\). The complement of the sparse event is exactly the strict inequality in (21a). This is extensive defect in the ambient induced support graph; it is not a lower bound on cycles or branch vertices in a chosen open FK tree.

## Acceptance scope

The accepted upgrade proves nonpercolation of both original colors in the stationary critical free state on \(\mathbb Z^3\). It proves joint total-variation convergence for any fixed finite collection of complete typed root clusters, then for the original four-mark source-conditioned cluster variables and their bounded signed deficit measure at each fixed source scale. It identifies the actual source normalizers, removes the moving outer-boundary sector, and applies the accepted sparse-defect estimate to the whole actual source cluster, yielding (19)–(21a).

It does not assert unrestricted finite energy or FKG for the full constrained joint law, ordinary FK structure of the plus marginal, FKG after source-only conditioning, total-variation convergence of the global infinite configuration, a uniform exhaustion rate in growing \(R\), or a positive macroscopic fourth-deficit lower bound. The infinite-volume passage occurs with the original finite profiles and scale fixed, and only afterward is \(R\) increased. Within this scope, the final refrozen proof has no remaining mathematical issue.

## Canonical correspondence and pointer addendum

Addendum date: 2026-10-08. Status: the complete canonical transfer and the final pointer paragraph pass. This addendum preserves the historical source review, its accepted hash, and its scope above.

The same nonparticipant reviewer read the entire saved [canonical nonpercolation proof](../../../../../../../critical-3d-ising-conformal-limit-defect/work/colored-cluster-nonpercolation.md), compared it with the current message source and the previously accepted source, and checked all 22 numbered displays: (1)–(21) and (21a). A supporting reviewer independently checked the transcript pointer and the sparse note's later-scope paragraph. Only this review addendum was written during the correspondence audit; no source, canonical proof, navigation file, or commit was changed, and no old verifier was rerun.

The audited current SHA-256 values are:

| File | SHA-256 |
| --- | --- |
| Current message source | `dd196a28027f3ed16a9d582056cd85b16f229d778a52c04ed53478dd7d52cc5e` |
| [Canonical nonpercolation proof](../../../../../../../critical-3d-ising-conformal-limit-defect/work/colored-cluster-nonpercolation.md) | `699260eb2093ab301b99fa48e928613bcf42593223b007e176f816457cf3f843` |
| [Canonical sparse-defect note](../../../../../../../critical-3d-ising-conformal-limit-defect/work/sparse-defect-cluster-sum.md) | `f3410f8163d47a2636372b580158032f6c99012d96e0e4b5e91fa691816db318` |
| [Canonical cluster-domain note](../../../../../../../critical-3d-ising-conformal-limit-defect/work/colored-cluster-domain-control.md) | `13ef0a8ee43e62e0d2685c657c0c62866cba826d7868062c61f878b28659cd9b` |
| [Transcript-budget note with final pointer](../../../../../../../critical-3d-ising-conformal-limit-defect/work/admissible-transcript-budget.md) | `b3068ba0460eee29788cce1fc2681e81f741e51000e7e9bdf49bb0c25eec11cc` |

The changed message-source hash reflects only its final contribution paragraph: the request for a future review was replaced by a completed-review link and a canonical-work backlink. Reversing exactly that final prose replacement in memory reproduces the originally accepted hash `509aa9c903be1a9fd04f1c8322f5ba8296fefee4d76593c2c709e1e394ff17b3`. Thus no mathematical source delta is concealed by the provenance update.

The complete canonical proof before its scope section is identical to the current source, including the clarified introductory restriction to a fixed finite collection of typed roots. The full reading confirmed the following correspondence.

* Equations (1)–(5) retain the integrated allocation/color weight, all-vertex component convention, force-open map preserving every other plus bond, eleven-edge bound, weight ratio, \(2^{13}\) preimage count, and force-close estimate.
* Equations (6)–(10) retain passage to conditional probabilities given all other plus bonds, finite-overwrite positivity, stationarity, the primary Burton–Keane theorem and its bond scope, and the connection upper bound before tightness. The diagonal distinction and the nonergodic second-moment argument remain explicit, as does the replica flip proving the second color's nonpercolation.
* Equations (11)–(15) retain the empty cluster state, repeated-root convention, countable-state proof of joint total variation for finitely many complete typed roots, and subsequent identification of the actual infinite connection probabilities. The four independent original mark weights and the positive actual first-pair source normalizer are unchanged.
* Equations (16)–(17) retain the local partner numerator, its conditional-sign justification, the actual conditional partner law given the complete first cluster, the signed score, absolute convergence, and signed-measure total variation. No positivity of each sector or FKG after source-only conditioning is added.
* The full moving-boundary argument and equations (18)–(21a) retain the complete-cluster interpretation of the sparse theorem, the original pair-normalizer cancellation, the critical source-star input, the powers \(R^2,R^4,R^6\), and the strict induced-defect-density conclusion. Exhaustion is performed with the original finite source profiles and scale fixed; growing \(R\) comes afterward. No uniform growing-scale rate or positive macroscopic deficit lower bound appears.

The remaining canonical changes are organizational: the source's scope/contribution ending is split into a scope section and a source/review section. The source-only conditioning obstruction now has the correct `../msg/` relative path. The cluster-domain and sparse-defect links intentionally resolve to their canonical companions; the former's actual equation (18) was inspected and retains the same \(\pi_{\mathbf x}\), \(q_{12}\), \(q_{34}\), complete-cluster conditional \(y_{\mathbf x,S}\), and signed score. Every local link in the nonpercolation source and canonical note resolves. The external primary-source links are unchanged. The completed-review and source backlinks identify the correct files, while all proof developers and earlier contributor checks remain explicitly classified as contributions rather than nonparticipant reviews.

The audit also read the one new paragraph in [the transcript-budget note](../../../../../../../critical-3d-ising-conformal-limit-defect/work/admissible-transcript-budget.md), both in the actual saved text and in its diff. Another reviewer requested a nonblocking attribution clarification in its first clause; the final saved paragraph was read after that change. It now attributes the implicit sum to the sparse-defect theorem using the boundary-normalized cluster law. Its remaining text preserves the original \(\pi_{\mathbf x},q_{12},q_{34}\) and the signed-score form \(1-y/q_{34}\), explicitly with \(y\) conditioned on the complete cluster. This is the correct cluster disintegration and does not equate cluster-conditioned \(y\) with the earlier transcript-conditioned kernel. The pointer attributes boundary and infinite-cluster removal to the separate critical nonpercolation result after fixed-source exhaustion. It asserts neither complete-record enumeration nor source-only FKG, global-configuration total variation, or a positive macroscopic gap.

Finally, the separately labeled “Later critical scope” paragraph in [the canonical sparse-defect note](../../../../../../../critical-3d-ising-conformal-limit-defect/work/sparse-defect-cluster-sum.md#later-critical-scope) correctly preserves the earlier counting theorem's limitations while identifying the subsequent upgrade. The [earlier sparse review](../../../../../../../critical-3d-ising-conformal-limit-defect/msg/sparse-defect-cluster-sum-review.md) remains valid as a historical review of that finite-cluster counting theorem, including its full-boundary hypothesis and its unremoved escape/infinite-cluster sector. Those residual limitations are superseded for the actual critical source law by the separately accepted nonpercolation and source-law theorem, not by sparse counting alone. The finite-box counting theorem itself still requires \(S^{+1}\subset\Lambda\). The later paragraph keeps the original coupling, the fixed-source order of limits, and the absence of a uniform growing-scale rate or a positive macroscopic deficit lower bound.

No mathematical or scope discrepancy remains in this canonical transfer, final pointer, or later critical-scope attribution.

## Final metadata check

Check date: 2026-10-08. Status: accepted. The reviewer read the actual final additions in the message source and canonical proof. Each adds exactly one provenance sentence linking the completed correspondence-and-pointer addendum above; both relative links resolve to this review and its existing heading. Removing only that sentence from each file in memory recovers, respectively, the immediately preceding audited hashes `dd196a28027f3ed16a9d582056cd85b16f229d778a52c04ed53478dd7d52cc5e` and `699260eb2093ab301b99fa48e928613bcf42593223b007e176f816457cf3f843`. Therefore the mathematical body, scope, and every earlier link are unchanged by this update.

The final message source has SHA-256 `d8b2c20ce453e80193a52363c081640e8e8debcfaad9113f77db4d7e934dd59c`. The final [canonical proof](../../../../../../../critical-3d-ising-conformal-limit-defect/work/colored-cluster-nonpercolation.md) has SHA-256 `f4d581055bf50ebf9e6cffd30df5bebbb82c72992f5d46bd0ef4c7ec0998a565`. This metadata acceptance adds no mathematical claim and leaves the prior source, correspondence, and final-pointer acceptance intact. All earlier review text is preserved.
