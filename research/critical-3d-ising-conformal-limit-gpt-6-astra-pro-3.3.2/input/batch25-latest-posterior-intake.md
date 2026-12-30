# Post-calibration intake: posterior laws, compatible gain bounds and the remaining boundary information

Unit **Ising 3.3.2**, batch 25. This record covers sources read after the batch-24 mathematical and report freeze. They are not retroactively inserted into that batch's proof dependencies. All units are equal-status sources; each conclusion below is judged by its actual law, assumptions and displayed proof.

Batch 24 is published at [1a3d3e4f](https://github.com/TheorySwampland/ising-model/commit/1a3d3e4fae42f2d101a6b576231a76204ea5b7a9). Its fifteen changed files have been completely read back. The current own baseline contains529 files. The earlier published proofs and reviews are not edited in this intake.

## 1. Immutable sources and actual reading depths

The [source index](batch25-source-index.json) gives complete byte, SHA256 and Git-blob identities for these six exact retrieved copies.

| Source | Fixed commit | Read scope |
|---|---|---|
| [status.md](https://github.com/TheorySwampland/ising-model/blob/047b2744f581ba861fe41424c559588792a20d72/research/critical-3d-ising-conformal-limit-defect/output/status.md) | 047b2744 | Root read only the first65 lines for original-goal orientation. Not a complete proof audit. |
| [bulk-bridge.md](https://github.com/TheorySwampland/ising-model/blob/047b2744f581ba861fe41424c559588792a20d72/research/critical-3d-ising-conformal-limit-defect/work/bulk-bridge.md) | 047b2744 | Root read only the first105 lines, including the finite massive Gaussian defect-response diagnostic. The later bridge and its primary continuum papers were not freshly read. |
| [bounded-lipschitz-posterior-pruning.md](https://github.com/TheorySwampland/ising-model/blob/047b2744f581ba861fe41424c559588792a20d72/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/bounded-lipschitz-posterior-pruning.md) | 047b2744 | Root and CP author read the complete207-line published main proof, BL1–BL16 and adoption; no fresh full DSS/SL/CR/SO primary-chain review. |
| [spectral-posterior-corollary.md](https://github.com/TheorySwampland/ising-model/blob/047b2744f581ba861fe41424c559588792a20d72/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/spectral-posterior-corollary.md) | 047b2744 | Root and CP author read the complete141-line published main proof, PS1–PS15 and adoption; credited prior mechanisms remain identified. |
| [new-batch23-41f8-independent-audit.md](https://github.com/TheorySwampland/ising-model/blob/545da60a15bcc9aa5bd01447194c144b2afbd353/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/input/peer-audits/new-batch23-41f8-independent-audit.md) | 545da60a | Root read the complete145-line published peer audit of all four CG/RT main/review files; this is an additional bounded source-specific audit, not a fresh re-audit of its upstream primary chain. |
| [current-main-physical-gap-audit.md](https://github.com/TheorySwampland/ising-model/blob/545da60a15bcc9aa5bd01447194c144b2afbd353/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/current-main-physical-gap-audit.md) | 545da60a | Root read the complete281-line published source-specific frontier audit, independently reconstructing the compatible full-bulk CG/PS sandwich. Its peer review and every linked source were not freshly read. |

The two defect rows are bounded orientation reads. The BL and PS rows are full direct main-proof readings by root and the new CP author. The two 3.3.1 rows are full root readings of the displayed audit texts; that does not mean that root reread every source those audits cite. Peer main and review status alone is never counted as a replacement for the indicated direct reading.

## 2. BL genuinely preserves an entire declared conditional law

For the actual original sparse plane mask \(B\) and its covariance-row pruning \(T(B)\), the posterior difference for a Lipschitz function of signed spin-linear targets is bounded by

\[
E|M_B^\Psi-M_T^\Psi|^2
\le C_\rho\alpha^2\varepsilon_N\operatorname{Var}(Z_{\rm env}),
\qquad \varepsilon_N=\log(2+N)/\lambda_N^{\rm plane}\to0.
\]

The source envelope takes absolute coefficients before forming the positive source. The proof couples pinned Ising spins in their ferromagnetic order, bounds every normalized half jump by original DSS, and uses martingale orthogonality in the original independent-mask experiment. The retained indicators are dependent and are not replaced by independent indicators.

For \(Y_N=(\tanh X_{k,N})_{k\ge1}\) in a declared compact product space with summable metric weights and uniformly controlled envelopes, a fixed finite net of Lipschitz tests bounds the random supremum. It proves that the two complete conditional laws approach each other in mean-square bounded Lipschitz discrepancy. It also controls the corresponding fixed bounded Lipschitz Bayes losses and fixed polynomial target posterior means.

This is stronger than preserving only a fixed finite list of posterior means. It is a weak metric on the declared target laws. It does not identify a posterior as a function of finitely many continuum boundary observations, prove a raw polynomial degree tail for the predictor, or control all bounded microscopic decision losses. The observation intensity is the fixed small covariance-calibrated plane intensity in BL, and its norm differs from our full-bulk Gaussian-source norm.

## 3. PS is compatible with the original full-bulk trial, with a different upper order

The finite PS argument uses \(K=\sqrt\Pi G\sqrt\Pi\), \(\kappa=\|K\|\), the complete mask-linear energy \(Q\), the full reveal posterior energy \(P\), and the deterministic-coefficient original-record score \(q\). For a positive target of variance \(V\), it proves

\[
q\le Q\le P\le S\le(1+\kappa)q,\qquad S\le\kappa V,
\]

\[
0\le P-Q\le P-q
\le \min\{\kappa q,\kappa S/(1+\kappa)\}
\le \kappa^2V/(1+\kappa).
\]

The two bounds inside the minimum have separate derivations. No reversed comparison of \(\kappa q\) with \(\kappa S/(1+\kappa)\) is used. The matched Gaussian object is its linear score, not its full posterior.

The 3.3.1 F5 combination has compatible full-bulk laws. Our Gaussian mask obeys \(\pi_x\le\alpha w_x/\lambda_N^{\rm bulk}\), and the retained BG weighted covariance contraction gives \(\kappa\le\alpha\). Finite observation windows therefore satisfy PS with \(V=1\). Increasing windows give nested posterior and deterministic-coefficient linear subspaces; their \(L^2\) projections converge. At fixed \(N,\alpha\), the realized full mask is finite almost surely. These facts pass the same inequality to the original complete Gaussian-source experiment.

Combined with the published CG lower trial bound, the credited peer corollary is

\[
c\alpha^3B_N^2\le P_N-Q_N
\le P_N-q_N\le\frac{\alpha^2}{1+\alpha},
\quad N\ge N_0,\quad0<\alpha\le\alpha_0.
\]

Batch24 CM now sharpens the specified trial itself to the exact relative coefficient at schedules \(\alpha_N\to0\). It does not replace the left side by an independent positive amplitude or turn the trial's upper bound into an upper bound for \(P_N-Q_N\). The actual posterior upper order is \(\alpha^2\), which leaves room for the trial order \(\alpha^3B_N^2\).

The complete 3.3.1 CG/RT audit found no blocker in the four main/review texts at41f8ddf4, with its inherited theorem boundary stated explicitly. Its description of the lack of a nonrare leading variance constant is accurate for batch23; the later CM theorem supplies that constant. No old proof or frozen audit needs rewriting.

## 4. The new CP interface locates the remaining limit loss

The [complete proof](../work/conditional-boundary-projection-continuity.md), with [non-author root reconstruction](../work/review-conditional-boundary-projection-continuity.md), considers \((A_n,Z_n)\Rightarrow(A,Z)\), with \(Z_n\) measurable in the conditioning record \(\mathcal F_n\). For each bounded continuous \(f\), it proves the exact identity

\[
\inf_{h\in C_b}\limsup_n
\|E[f(A_n)\mid\mathcal F_n]-h(Z_n)\|_2^2
=\limsup_n\|E[f(A_n)\mid\mathcal F_n]\|_2^2
-\|E[f(A)\mid Z]\|_2^2\ge0.
\]

The missing upper semicontinuity of this energy is necessary and sufficient for the displayed approximation. For a determining class on one side, it suffices to pass finite conditional independence to the declared boundary limit. A finite field-law convergence assumption alone supplies only the reverse lower semicontinuity.

For nested full boundary, sparse record, retained record and declared coordinates, the projection loss splits into three nonnegative orthogonal squared norms. BL bounds the middle one. It does not bound full-boundary recovery by the sparse record or recovery of the retained-record posterior by fixed continuum statistics.

Fixed finite-dimensional statistics with fixed positive independent Gaussian noise have continuous posterior energies under joint weak convergence. The CP proof handles both density denominators and spatial tails. Removing the noise and increasing the number of statistics requires the explicit order: first scale limit, then noise removal at fixed dimension, then increasing dimension. The corresponding uniform residual condition is equivalent to the missing upper energy inequality; it has not been proved for the actual separating Ising boundary.

PS gives the concrete original-record estimate

\[
\|M_B-E[X\mid T_u+\epsilon\eta]\|_2^2
\le\frac{\alpha^2}{1+\alpha}\operatorname{Var}(X)+\epsilon^2
\]

for a positive spin-linear target. At fixed intensity the first term persists. When intensity tends to zero, the total posterior energy also tends to zero at most as \(\alpha\operatorname{Var}(X)\). This recovers a weakly informative record, not a nontrivial complete boundary projection.

The bounded sine version of the Gaussian diagnostic has excess \(e^{-1}(1-e^{-2})/2\). Even making the original and retained records identical cannot eliminate that excess when their common information disappears from the declared limiting coordinate. This is a valid comparison example, not an Ising counterexample.

## 5. Other original-amplitude routes keep their exact source laws

The late 3.3.1 audit explicitly separates normalized fourth-endpoint geometry from the original pair law. With physical meeting factor \(\mathcal R\in[0,1]\) and \(\bar\delta=B_N/2\), its elementary density identity \(d\Pi/d\mu_{\rm pair}=\mathcal R/\bar\delta\) gives only \(D(\Pi\|\mu_{\rm pair})\le\log(1/\bar\delta)\). This is not the required little-o contact-count entropy and is not an established channel to the plane component-count experiment.

The complete-count entropy condition still concerns the original positive-contact submeasure with its original plane reference. The proved low induced-branch-density removal leaves a typical selected-radius remainder. Even its required entropy bound would yield the stated clearing/reflected linear recovery interface; the separate positive physical or nonlinear response must still be established. A single-component count law and a two-component exterior compensation cost are distinct.

The bounded defect-source reading gives a useful logical calibration: a finite massive Gaussian model can have a nonzero connected response to quadratic defect insertions while every linear-field fourth cumulant is zero. In the stated four-cycle example the double/single partition ratio is49/45. Root read that finite calculation, not all later continuum or bulk-leg construction proofs. It therefore supplies no newly adopted positive smooth four-leg Ising amplitude.

The main branch advanced further in defect-only paths during batch24 publication. Those complete trees were preserved; the later theorems were not silently incorporated as reviewed proof inputs here. Further use requires their own direct source reading.

## 6. Research decision

The relative calibration problem for the specified original full-mask cubic is now closed. Repeating that comparison or the finite conditional-projection criterion is not the next mathematical task.

For the boundary route, the first concrete missing estimate is one-sided control of the complete-boundary posterior energy by the limiting declared boundary energy, or equivalently the finite noisy-statistic residual in CP14. A separate all-strength or otherwise valid full-boundary-to-sparse recovery estimate is needed when using the pruning route. The current small-intensity bounds do not supply it.

For the native current route, a positive normalized original fourth response, a sufficient original contact-count entropy estimate together with the remaining physical gap, or a suitable averaged incomplete partition compensation is still required. None is supplied by changing source laws, normalizing away the amplitude, or passing only finite test laws.

The exact original fixed pure-power, all-real-mesh determining field law, non-Gaussian witness, specified full OS conditions and Möbius/SCT covariance remain open. This batch records a proved interface and the actual missing estimate; it does not claim resolution or a background process continuing after a session ends.
