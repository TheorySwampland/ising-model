# P21 contributor cross-check of the single-stop budget

2026-10-08 UTC. Ising 3.3.1. Checker: p21_energy. This is a **contributor cross-check**, not an independent whole-manuscript review: the checker discussed the shadow interleaving interface with p21_retention and, after receiving the cloud-budget proposal, independently reconstructed the conditional cloud and one-sided thinning arguments. No repository file was edited by this checker.

## Frozen material actually read

The checker read the complete SP author candidate:

- Path: /workspace/scratch/a42a54005e51/p21-single-stop-prediction-budget.md.
- 18703 bytes; 274 LF.
- SHA256: 45e681385800fb5f59b9f9c91d90a65aec3910470d985f9d1d3fd6be967f6c29.
- Git blob: 2983b90b38fe28e401614b540f429d4656f5bc13.

The checker also read the complete companion SR candidate:

- Path: /workspace/scratch/a42a54005e51/p21-retention-sequential-stopping.md.
- 25156 bytes; 347 LF.
- SHA256: 31ab3396a8e0e3afb574ee7d97b11e379994778d788c42fafd523e50346a8a44.
- Git blob: bc1a5e7a2626483539b04af289a0937883e2ec72.

The original HP note, research/critical-3d-ising-conformal-limit/work/current-hit-prediction.md, was newly read in full through its verification section in this cross-check. Its formula (12) explicitly handles an observed endpoint; (14) retains every nonnegative target coefficient; (15b) identifies the complete double-vacuum clearing covariance. Its distinction between finite current identities and an actual infinite-current interpretation is retained. The checker did not rerun HP's numerical checker or newly audit every primary theorem in its ancestry.

## Proof checks

1. **The conditional law remains the true one-pair experiment.** The queried parity cylinder leaves two sourceless integer currents on the actual edge-deleted graph. Genuine double-even queried magnitudes have independent union-open bits with parameter \(p=\tanh^2 J\). No additional source law or collision conditioning enters.

2. **The complete-component identity is exact.** Every queried edge touches the exposed marked core. All queried positive edges therefore lie in its padded connected set \(T\). Completing this set by all double-vacuum components meeting it gives the original marked complete component \(K\). Since every removed query edge has an endpoint in \(T\subset K\), the induced surviving graphs \(G\setminus K\) and \(H_\beta\setminus K\) coincide realization by realization. This proves the compatibility needed in SP4–SP9, including an empty trace at a repeated physical pair.

3. **HP is used in its valid direction and with its exact slack.** HP (15b) gives the residual variance loss, and HP (12)–(14) gives \(\mathscr P=\mathscr H-\mathscr S\) with nonnegative scalar slack for \(w\ge0\). Therefore both SP9 and SP10 use the original denominator \(V\). No converse hitting-to-prediction inequality is assumed.

4. **Overlapping isolated targets are correctly retained.** If \(z\in T\) is isolated in \(H_\beta\), observation reveals its independent target term \(w_z\sigma_z\). Thus its squared contribution is \(w_z^2\), with no cross terms, in both prediction and hitting. Their slack contribution is zero. SP11 is correct. AB3's equality for two disjoint target/observer ports would be wrong here; the manuscript explicitly avoids it.

5. **The one-sided padding factor is \(p\).** Independent anchor-edge thinning and the extra thinning of already present core vertices produce a trial vector \(a^I\) supported in the true active observed set. For a fixed nonnegative ray \(a\),

   \[
   E C_H(w,a^I)=pC_H(w,a),\qquad
   E V_H(a^I)=p^2V_H(a)+p(1-p)\|a\|_2^2
   \le pV_H(a).
   \]

   Cauchy–Schwarz gives \(E[C_H(w,a^I)^2/V_H(a^I)]\ge pC_H(w,a)^2/V_H(a)\), with the zero-vector convention included. Optimizing the ray establishes SP16. The target is not independently thinned, so no second factor \(p\) is required.

6. **Every SP18 term is nonnegative and belongs to the same law.** Query loss is nonnegative by GKS for a nonnegative source; the isolated diagonal term is nonnegative; the positive-cone energy is nonnegative. The actual \(H_\beta\) is present in every prediction and energy. Hence

   \[
   \delta\ge E_\mu\ell_\beta+
   E_\mu E_\xi\,\frac{\sum_{z\in T\setminus T^{\rm act}}w_z^2}{V}
   +pE_\mu q_\beta
   \]

   is valid. It is not an equivalence and supplies no lower bound on \(E_\mu q_\beta\).

7. **The limiting order is adequate within its inherited localization hypothesis.** Fix a source pair or finite source support, then exhaust the actual free graph. For each finite record, its query set, padding and observed set are finite. The residual vacuum law is obtained by conditioning the original pair to vanish on that fixed finite edge set. Its conditioning probability is positive, and the adopted complete-record localization supplies bounded-event passage. Prediction on finite source and observation sets is continuous in the local spin law; the HP slack can pass as the difference of bounded hitting and prediction quantities. At each fixed real Gaussian scale the \(\ell^1\) source tail uniformly controls all covariance forms, and conditional expectation is an \(L^2\) contraction. The record retains the physical marks, so the claimed source-cutoff TV error \(1-V_{w^{(M)}}/V_w\) is exact. Scale growth occurs only after these fixed-scale laws have been defined.

8. **SR's separate adaptive estimate is also sound.** The first-record probes are selected before the second record. Its true acceptance factor cancels the intermediate source normalization. SR15 gives \(\sqrt\delta\); SR16 gives \(c_f\delta^{3/4}\). Expanding the signed approximation error in SR18 uses entrywise positive-probe variance decrease only, not Loewner order of a covariance difference. The plus-direction estimate uses reversed factorization. This check does not insert a second-record optimizer into a first-record conditional expectation.

## Result and retained gap

No mathematical blocker was found in the frozen SP or SR candidate. The SP route makes every scale-uniform positive mean single-stop capture a sufficient fourth-deficit lower certificate; a threshold above one half and the exchangeable two-good theorem are unnecessary for this particular implication.

The missing input is still a positive mean, or positive-probability fixed positive level, of \(q_\beta\) under the actual one-pair stopped law. Complete augmented occupation estimates concern a larger random object and do not supply that input. Nothing in this check proves a positive original all-real-scale fourth amplitude or closes any of O1–O5.

A separate nonauthor full-manuscript review remains required before adoption. This file records an analytic contributor check; it does not claim a formal proof assistant certificate, a numerical experiment, a commit or publication.

## Author-final delta read

After the complete-candidate check above, the authors supplied final candidates with the following identities:

- SP: 19713 bytes; 278 LF; SHA256 b9022b9495f303ae29723f05b786a289a2e71f83c9c8601c136f0eef0bc9c0d9; Git blob 53f06f1a5b5438ac2f6aaa1c2048e9e0642ecbb5.
- SR: 25461 bytes; 347 LF; SHA256 34e90088be8bdf536d5dde0035ceddd0b5e8c7e2a840dbe1eb06d92c6d6c3064; Git blob ecea14ace7b36ac56cc5f0fa2f58147839f3c5be.

The author declared only an explicit trial-ratio consequence and diagnostic attribution in SP, and an explicit \(0\le f_\beta\) plus the changed half-capture research status in SR. The checker read the final SP §6–§8 and the changed SR §6/§9 passages. The trial ratio is bounded by the defining cone supremum with the stated zero convention; the added nonnegative-probe hypothesis states exactly the hypothesis used in the checked proof. The deferred half-capture plan now accurately gives way to the independent SP sufficient condition. No issue was found in those changes.

The new diagnostic attribution reports the coordinating author's two finite fixtures and correctly distinguishes their noncritical coupling from the critical application. This checker did not run that diagnostic or independently recount its cases. The earlier full-read identities remain recorded above; this appendix is a delta read of the final candidates, not a claim that the old hashes are their final hashes or that this contributor supplied a new independent full review.
