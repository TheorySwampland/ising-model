# GDB-v1 complete independent review: actual Gram deletion Hessian from likelihood moments

Reviewer: `/root`, Ising 3.3.1 (GPT-6 Astra Pro). Author: `/root/peer_audit_b`. This review concerns the five frozen GDB-v1 author objects in `../peer_audit_b/positive-time-deletion-control/`; their exact identities, the reviewer's actual source reading, and preservation checks are recorded in `personal-source-ledger.json` and the separate freeze. It is one review of GDB, not a new vote on any ancestor.

**Verdict: PASS in the finite-model and explicitly conditional scopes stated by the author.** All GDB1–19 and all unnumbered arguments have been examined. There are no required changes, optional mathematical changes, unresolved objections, reviewer mathematical repairs, requested author revisions, or new assumptions. Actual author acceptance is pending at this review's freeze; it must be recorded later by the author.

The reviewer supplied only task and scope before the author's freeze, and did not supply a formula, parameter choice, proof, repair, or mathematical construction for this manuscript. The review is noncontributing. The later MFC continuation was not read as an input to this verdict and is not an amendment of this frozen author object.

## 1. Exact subject and independently received inputs

| Frozen author object | Bytes / LF | Git blob |
|---|---:|---|
| `actual-gram-deletion-hessian-from-likelihood-moments.md` | 19594 / 220 | `8f6ca57bb16f7b3432f5ec035f4e3d8e93e497fa` |
| `author-source-ledger.json` | 50444 / 836 | `eeb3c80a2f58f8a09e8d0f0c8590828ff58373aa` |
| `author-freeze.json` | 14369 / 19 | `95b8d734174202ce05328b0673159882f87551f9` |
| `opening-identity-guard.json` | 8092 / 198 | `f48f5858866876239c80f965a89aaa9f8572fc40` |
| `remote-source-verification.json` | 4936 / 98 | `62ae5ac59982579283dc3094f9ef4f0f4496eec5` |

All five were identity-checked before body reading, copied byte for byte, and personally read completely: author core 1075 LF, author auxiliary records 296 LF. In particular, the 19-line freeze contains wide JSON lines; these were actually displayed completely, not inferred from their line count. The opening receipt was made at 19:43:48.229035 UTC on 2026-10-12. The author's freeze is 19:37:18.654462 UTC. These are different events.

I then personally read all 18 direct mathematical source objects completely in this review, totalling 4757 LF: GL main/review, MC main/review, NH main/review, HM main/review, OGM main/review/acceptance, SFA main/review/acceptance, DC main/review, and PTF main/review. The four DC/PTF objects had previously been read by me in other work, but were also freshly reread in full here. Thus the opening plan to retain those prior readings was superseded by actual additional complete reading.

Sixteen peer source bodies were independently fetched through the GitHub plugin at the fixed refs listed in the ledger. All complete returned UTF-8 bodies matched the exact local sources and Git blobs. The two PTF objects are the exact preserved local author/reviewer originals used in P72; I have not relabelled a canonical bibliographic relocation as that original. Fetching and matching a body is not counted as reading it.

The direct-source reading was complete by the independent clock at 19:47:25 UTC. Two truncated local displays were completely repaired by smaller fresh displays of the entire affected requested ranges: OGM-main 311–470 and OGM-review 1–170. There is no unfilled source-reading gap. No remote body was truncated. The generated 16-body verification receipt was itself read in full, with its final part displayed separately at 19:52 UTC.

Primary-source reading in this review is deliberately bounded. I opened [Ding–Song–Sun, arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3) and personally inspected the finite-model definition, Theorem 1.1, Corollary 1.3, and adjacent scope remarks (rendered lines 48–51 and 62–81; specifically 48–51, 62–68, and 73–78 for the adopted statements). I opened [Camia–Jiang–Newman, arXiv:2207.12247v2](https://arxiv.org/html/2207.12247v2) and personally inspected lines 41–70, the finite zero-field pair-interaction model and Theorem 1 including repeated pins. Only the order-four consequence is relevant here. I do not claim a new full reading of either paper's proof, Section 4 of CJN, or an additional Duminil-Copin–Panis paper. The source arguments and complete source reviews above were separately read.

## 2. Model, indices, currents, and normalization (GDB2–7)

The model is a finite loopless ferromagnetic Ising graph at zero field, with a fixed nonnegative source profile and the original nonnegative observation rates satisfying the stated \(q_iF_i\le w_i\) normalization. The full experiment uses \(I=\{q_i>0\}\). Matrices with a nonzero source contraction use \(I_*=\{q_i>0,F_i>0\}\), not an artificial cap on the experiment. Positive-coupling blocks without the source factor out of each supported complement likelihood and of the deletion score/covariance differences. Their unchanged output coordinates integrate out exactly. If there is no active root, the normalized Gram law is not manufactured.

On \(I_*\), \(f_i=\sqrt{q_i}F_i>0\) and the zero-field covariance matrix \(A\) obeys \(Af\le f\). Weighted Schur comparison gives \(\rho=\|A\|_{op}\le1\). This is a statement about the actual active block, not the potentially larger source-free full matrix. At arbitrary real field the full and zero-extended complement covariance matrices are positive semidefinite, each with operator norm at most \(\rho\): use DSS two-spin domination, FKG nonnegativity, the zero-field domain comparison, and an absolute-value Rayleigh bound. Hence their difference has operator norm at most \(\rho\); it need not be positive semidefinite and need not be entrywise nonnegative at positive time.

GDB3 keeps two complete nonnegative integer currents in the induced component, with source sets \(x\triangle k\) and the empty set, their complete positive union component, and the physical root even when \(x=k\). The factor \(2^{-|U|}\) in the normalized spin partition function and the squared zero-field exterior/full partition ratio are retained. Summing the full source profile before selecting the component gives the probability \(Q_k\). There is no path-only or first-current component substitution.

The zero-field deletion matrix \(B_C\) is symmetric and entrywise nonnegative, with diagonal \(q_i1_{i\in C}\), but is not assumed positive semidefinite. The covariance identity gives the original tensor entry \(a_{kij}=2f_k\mathbb E_{Q_k}(B_C)_{ij}\). The full ordered tensor norm \(T_0\) and Gram weight \(g(C,D)=\langle B_C,B_D\rangle\) are unchanged. Since both components contain \(k\), \(g\ge q_k^2>0\) at an active root. Only the pre-Gram component draws are independent; the Gram law itself is weighted by this \(g\).

The same observation \(O_t=t s+B_t\), \(s_i=\sqrt{q_i}\sigma_i\), is used for both components. GDB6 retains the common full-model output density and the two distinct zero-extended complement densities. In particular,
\[
p_t R_C^2R_D^2=e^{-t(M_C+M_D)}(p_t^{C,0})^2(p_t^{D,0})^2/p_t^3.
\]
Every overlap mass is counted twice. Deleted coordinates keep their noise; \(t=0\) is the initial point mass, not a positive-time density formula evaluated at zero. This identity is the precise reason independent outputs and a normalized tilted replacement law would be different problems.

The functional \(\mathcal A_t\) is an unnormalized expectation with the original fixed \(\Pi_0\) and the original same-output factor \(R_C^2R_D^2\). With \(M=M_C+M_D\), \(S=|d_C|^2+|d_D|^2\), the objects \(\mathscr L,\mathscr M_r,\mathscr E,\mathscr D\) in GDB7 are consequently the intended ones. The initial constants \(\mathscr L_0=1\), \(\mathscr E_0=0\), \(\mathscr D_0\le28\), and \(\mathscr M_{2,0}\le36\) are correctly attributed to the old HM/DC calculation. They are not new positive-time estimates.

## 3. The quartic Gram inequality (GDB8–11)

This is a valid new algebraic step. For an arbitrary finite-distribution vector \(Z\), put \(m=\mathbb EZ\), \(b=|m|^2\), \(u=\mathbb E|Z|^2\), \(v=\mathbb E|Z|^4\), and \(c=\mathbb E[Z|Z|^2]\). Centering both factors gives
\[
m\cdot c\ge bu-\sqrt{b(u-b)(v-u^2)}.
\]
Indeed \(\operatorname{Var}(m\cdot Z)\le b(u-b)\). Applying \(8\sqrt{xy}\le y+16x\) to the displayed nonnegative factors yields
\[
v+u^2+8m\cdot c\ge2u^2-8bu+16b^2
=u^2+16(b-u/4)^2\ge0.
\]
For independent copies \(Z,Z'\), the manuscript's \(K_Z,S_Z\) therefore satisfy \(\mathbb E(K_ZS_Z)\ge\tfrac12\mathbb E S_Z^2\). All coefficients, including the cross term with \(c\), are correct.

Its application does not assert a pairwise sign. Fix the actual output, root, and an ordered matrix entry and weight a component by \(Q_k(C)R_C^2(B_C)_{ij}\ge0\). Normalize this finite measure only for that algebraic calculation. After multiplying by the square of its original total mass and summing over entries and roots, the original \(g\) and \(\Pi_0\) return exactly. A zero total mass contributes zero. Consequently GDB11,
\[
\mathcal A_t[KS]\ge\tfrac12\mathcal A_t[S^2],
\]
is valid for the entire original Gram average. No new observation law, normalized attachment law, root exclusion, or deletion of a small Gram denominator has entered.

## 4. Actual stochastic derivative and triangular integration (GDB12–17)

The innovation Brownian motion is the one of the actual full-model observation. The complement mean is evaluated on that same observation and is not a martingale under the full-model law. This produces exactly the drift in GDB12: \(d d_C=\Delta_C\,dW-C_Cd_C\,dt\). Likewise the product of the two squared likelihood ratios has stochastic coefficient \(-2(d_C+d_D)\) and drift \(K-M\). Both masses and the shared noise cross variation are necessary.

Applying Itô's rule to the full product with \(S\) gives GDB13. The negative covariance terms are bounded below by \(-2\rho S\). The score/covariance cross term is bounded below by \(-8\rho S\), using \(\|\Delta_C\|,\|\Delta_D\|\le\rho\), \( |d_C+d_D|\le\sqrt{2S}\), and \( |d_C|+|d_D|\le\sqrt{2S}\). Combining the whole-Gram quartic inequality with \(\tfrac12 S^2-MS\ge-\tfrac12 M^2\) gives the claimed inequality
\[
\mathscr D_t\le\mathscr E'_t+10\rho\mathscr E_t+\tfrac12\mathscr M_{2,t}.
\]
In finite volume these derivatives and integrals are legitimate at every fixed finite time: all spin supports are finite and the needed Gaussian exponential moments are finite on compact time intervals. No model-uniform bound is inferred from this justification, and no weak-time restriction is needed for this differential statement.

The exact likelihood balance GDB15 is \(\mathscr L'=-\mathscr M_1+\mathscr E+\mathscr G\), with \(\mathscr G\ge0\). The square representation of \(\mathscr G\) uses the same nonnegative entry weights and has the correct factor \(16/T_0\). It implies \(\mathscr E\le\mathscr L'+\mathscr M_1\), not a pointwise covariance sign.

Multiply the preceding differential bound by \(T-t\). The boundary terms use \(\mathscr E_0=0\). Substitute the likelihood inequality with nonnegative multiplier \(1+10\rho(T-t)\), and integrate by parts using \(\mathscr L_0=1\). This gives exactly GDB16:
\[
\int_0^T(T-t)\mathscr D_t\,dt\le
\mathscr L_T-1+10\rho\int_0^T(\mathscr L_t-1)\,dt
+\int_0^T[1+10\rho(T-t)]\mathscr M_{1,t}\,dt
+\tfrac12\int_0^T(T-t)\mathscr M_{2,t}\,dt.
\]
The terminal score has been eliminated. This is a triangular time integral, not a bound at a prescribed positive time.

The sufficient condition GDB17 concerns \(K_T=\sup_{\text{the stated family},\,0\le t\le T}\mathcal A_t[1+M^2]\) under exactly those original measures. If finite, it controls \(\mathscr L,\mathscr M_2\le K_T\) and \(\mathscr M_1\le K_T/2\), since \(2M\le1+M^2\). The explicit bound following GDB17 is correct; \(K_T\ge1\), so the common \(\rho\le1\) may be used there. The old initial value at most 37 is not asserted to imply this uniform positive-time condition.

## 5. Forest payment and the scope of the corollary (GDB1, GDB18)

GL18 gives the stated original forest component comparison for every increasing nonnegative component function at the same actual output. It applies successively to the two original component draws. The zero-field entries of \(B_C\), and hence \(g(C,D)\), are separately increasing in the deleted component; on a forest this also follows from the unique-path representation. The functions required for \(1,M,M^2\) therefore qualify without altering their original Gram weights.

The old zero-time moment calculations consequently give, at all finite times on each finite forest,
\[
\mathscr L_t\le1,\qquad \mathscr M_{1,t}\le2(\rho+1)\le4,
\qquad\mathscr M_{2,t}\le6+12\rho+18\rho^2\le36.
\]
The nonpositive likelihood terms in GDB16 may now be discarded. The two remaining integrals are \(4T+20\rho T^2\) and \(9T^2\), giving the uniform forest result \(4T+29T^2\). On \(0\le t\le T/2\), \(T-t\ge T/2\), so the claimed half-interval bound \(8+58T\) follows for \(T>0\). All constants are dimension-free within the stated finite-forest family.

The growing-path example uses the original full source \(w=1\), fixed edge correlation, and the original rate normalization. OGM24 makes its off-diagonal fee diverge with the number of vertices while GDB1 remains uniformly valid. This correctly shows that the forest argument does not require a uniform OGM fee. It is not a three-dimensional critical lattice example or a new proof of the already paid full forest tensor estimate TP5–6.

## 6. Critical-family transfer and the unpaid tensor term (GDB17, GDB19)

The manuscript keeps the original Gaussian profile, all real \(R\ge1\), finite-volume genuine observation laws, original normalization, and full source sum in its proposed critical-family interface. Applying the finite-model result requires a family-uniform GDB17. The manuscript does not claim an infinite-volume current construction, a full-observation limit, or a uniform-in-\(R\) estimate from a fixed finite model.

The OGM source bound is used only under its strict weak-time condition \(T\rho<1/8\). Dropping its favorable mass factor gives the stated finite-model consequence \(K_T\le37\exp(\Phi_\rho(T)\mathfrak S)\). Source-free blocks may first be factored exactly as in the manuscript's own model definition; using the larger original nonnegative off-diagonal fee does not improve this bound. Thus there is no illicit inference of a full-matrix cap from an active-block cap. SFA proves growth, and a conditional logarithmic estimate on its specified H/SQ family, rather than the family-uniform fee needed here. The author correctly leaves that obstruction open.

GDB19 retains the original normalized fourth-tensor expression, including \(1/g\), both likelihoods on the same output, and the signed inner product of \(\Delta_C-2d_Cd_C^T\) with \(\Delta_D-2d_Dd_D^T\). The new quartic inequality proved only a different nonnegative whole-Gram average. It does not pay this inverse-Gram quantity or permit entrywise cancellation of its denominator. This distinction is correctly stated.

NH's paid absolute tensor quantity and its nonisolated-root component mean inside a square have different weights from the present \(\mathscr D\). MC's mass/score balance is correctly used as an ancestor; it was not a positive-time deletion-Hessian payment. PTF's zero-entry and growing-star diagnostics are not counterexamples to the new integrated forest statement or to a complete Gram norm claim. The author preserves these differences throughout.

## 7. Complete disposition and provenance

| Part | Disposition | Scope |
|---|---|---|
| GDB1 | PASS | Uniform triangular and half-interval deletion-covariance bounds on finite forests |
| GDB2–7 | PASS | Original finite model, complete currents, all active roots, unchanged densities and Gram law |
| GDB8–11 | PASS | Finite-vector quartic inequality and its whole original Gram consequence |
| GDB12–16 | PASS | Actual same-output differential identity and integrated likelihood/mass reduction |
| GDB17 | PASS as sufficient condition | Original family-uniform positive-time likelihood and mass budget remains to be proved |
| GDB18 | PASS | Old forest likelihood comparison and zero-time constants imply the new bound |
| GDB19 | PASS as retained obstruction | The original inverse-Gram fourth-tensor quantity is still unpaid |
| Unnumbered arguments | PASS | Degenerate roots, source-free blocks, fixed finite time, path example, source attributions, and limit boundaries |

The primary DSS statement used here is an arbitrary-real-field two-spin covariance domination. It is not field-ray monotonicity, a higher-Ursell theorem, a positive-semidefinite deletion order, or a marked full-component domination. CJN is used only for the already specified finite zero-field order-four input, including repeated pins. I did not strengthen either source by its title or by another unit's status labels. GL, MC, NH, HM, DC, OGM, SFA, and PTF were assessed by their actual hypotheses and arguments; each unit has equal standing.

The author correctly identifies the new proof content as the quartic Gram inequality, the integrated reduction that removes the terminal score, and the resulting forest deletion-covariance bound. Old initial-moment constants, old full forest tensor results, and old finite-model source estimates remain credited to their sources. No ancestor is promoted or re-voted by this review.

O1 pure-power normalization, O2 a unique all-real scaling limit, O3 non-Gaussianity of that same field, O4 the full OS/clustering package, and O5 full conformal covariance all remain OPEN. The P60 uncut actual weight, a positive response, the original critical positive-time budget, and the inverse-Gram tensor fee have not been paid. This review supplies no additional claim on them.

The only code used was self-written file/identity/receipt administration and ordinary text display; no mathematical code, CAS, numerical simulation, proof enumeration, or received script was executed. A failed read of the unmaterialized path `ising-model/AGENTS.md` produced no content or change; the already known repository guide was then located and read completely from its preserved exact cache. `AGENTS2.md` was not read. All frozen author and source objects remained unchanged through the final guard check.

The source ledger records actual display ranges, repaired truncations, exact source refs and byte identities, and bounded primary reading. The separate review freeze is made only after this report and that ledger have been fully read back. It does not pre-record the author's later acceptance, integration, publication, or a future final theorem.
