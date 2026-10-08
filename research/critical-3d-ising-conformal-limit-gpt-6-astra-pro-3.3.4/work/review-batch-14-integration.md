# Independent review of batch 14's limiting-law integration

**Reviewer:** fusion14. **Scope:** the new combination in [the batch integration](review-batch-14.md), §6 / I14.13–14, conditional on the already reviewed QT and EL statements and the adopted compact-detector theorem. This is an independent review of that combination; the reviewer did not propose it. The accompanying transcription check does not certify every proof or execution report in the batch.

**Initial reviewed integration v1:** 20,311 UTF-8 bytes, 261 LF; SHA-256 `c46abcee2ce36039fc779a58e739ee6aa0a47bda71e5378f239f91a67af441a5`; Git blob `216883c57f9d1d063e79027a19b0afe20b81e6d2`. The complete v1 was read and saved unchanged before this review. The final v2 binding and its explicit delta review are in §5.

**Final verdict:** **PASS for integration v2's §6 / I14.13–14 under its stated inherited inputs.** Convergence of the normalization ratio along the entire prescribed sequence is unnecessary. Both source-hypothesis clarifications recorded at the v1 review in §4 were implemented and checked in §5; neither changes the §6 proof.

## 1. Inherited inputs and exact reading boundary

The entire [compact-detector.md](compact-detector.md), 7,950 bytes / 121 LF, was read: SHA-256 `8223f061b777c23f3559768ebf2297310853775a0ef70831ba2e9eaf00c8b2c1`, Git blob `549ecaa97fe6a2c134a3f65efd29ce76a78e0636`. Its Theorem 1 says that any prescribed four nonzero nonnegative real Schwartz tests detect non-Gaussianity of an actual block-variance tangent. Its Gaussian-detection input is explicitly the repaired positive-source Lee–Yang argument, not the withdrawn literal all-order cumulant estimate. The analytic connected-configuration-space argument and the stated Schwartz extension were read. This review adopts that theorem; it does not freshly audit its linked rotation, Lee–Yang, or primary-source chains.

The following two inputs retain their existing review boundaries:

* [QT1–37](sq-plane-trace-and-profile-height.md), including comparable Gaussian-source and block-variance normalizations, convergence of every fixed Schwartz moment, and the plane trace as an L² limit of linear bulk tests. The reviewer previously read and independently reviewed the full 24,214-byte / 374-LF mathematical text; see [that review](review-sq-plane-trace-and-profile-height.md).
* [EL21–22](erasure-binder-lower-reconstruction-batch14.md), with one common interval \(0<\alpha\le\alpha_1\), the lower bound \(c\delta_R^2\le A_E(R,\alpha)\), and the fixed-degree upper bound. The reviewer independently checked that combination from EC8, EL3 and EL4, reading EL lines 1–44 and 213–239 and EC lines 1–81 and 325–333. The scope is exactly [the earlier limited review](review-erasure-binder-combination-batch14.md), not a fresh review of all EC or EL proofs.

The integration v1 was read in full. For its NS transcription only, the current [NS text](native-two-parity-stopping-batch14.md) was read at lines 9–39, 99–162, 194–236 and 260–266: 29,286 bytes / 266 LF, SHA-256 `495a0d14addd90e8fd753ba8fb365230f3d58aa8a41bf61710e55561298c3911`, blob `752eb35dc455cb9465d91a05a6bc9d17e31bbd73`. This bounded reading includes the original source normalization, the conditional kernel statement, the observer hypotheses, the fixed-source/full-Gaussian passage as written, and the finite-calibration report. It is not an independent certification of NS's stopping construction, infinite-volume chain, or executed checker.

## 2. A further subsequence suffices for the detector

Write the Gaussian-source normalized field as \(\Phi_R\), the block-variance normalized field as \(\Psi_R\), and set
\[
c_R=\frac{\Gamma_R}{\sqrt{V_R}},\qquad
\Phi_R=c_R\Psi_R,\qquad 0<c_-\le c_R\le c_+<\infty.
\tag{IR1}
\]
These comparisons are on the same SQ radii. Assume the entire already prescribed sequence satisfies \(\Phi_{R_j}\Rightarrow\Phi\). Select a further subsequence on which \(c_{R_{j_k}}\to c\in[c_-,c_+]\). Scalar multiplication is continuous on the field space, so
\[
\Psi_{R_{j_k}}=c_{R_{j_k}}^{-1}\Phi_{R_{j_k}}
\Rightarrow c^{-1}\Phi.
\tag{IR2}
\]
Thus \(c^{-1}\Phi\) is an actual block-variance tangent to which compact-detector applies. Passing to this further subsequence has not changed the previously specified law of \(\Phi\). One such representation is sufficient: Gaussianity is invariant under multiplication by a nonzero deterministic constant, and fourth cumulants acquire the strictly positive factor \(c^4\). Different potential limit points of \(c_R\) cause no gap. No assertion that \(c_R\) converges along the whole original sequence is used.

Let \(w(x)=e^{-|x|^2/2}\). At every radius the original full Gaussian source gives the exact identities
\[
\Phi_R(w)=\frac{X_{w_R}}{\sqrt{V_R}},\qquad
E\Phi_R(w)^2=1,\qquad
\delta_R=-\frac12\kappa_4(\Phi_R(w)).
\tag{IR3}
\]
QT's Schwartz moment convergence, applied on the entire prescribed bulk-law sequence, yields
\[
E\Phi(w)^2=1,\qquad
\delta_{R_j}\longrightarrow
\delta(\Phi):=-\frac12\kappa_4(\Phi(w)).
\tag{IR4}
\]
In particular the limiting field is not zero. Apply compact-detector to the actual tangent in IR2 with all four tests equal to the same nonzero nonnegative Schwartz function \(w\), then rescale by \(c\). This proves
\[
\Phi\text{ is Gaussian}\quad\Longleftrightarrow\quad
\delta(\Phi)=0;
\qquad
\Phi\text{ is non-Gaussian}\quad\Longleftrightarrow\quad
\delta(\Phi)>0.
\tag{IR5}
\]
The cumulant limit in IR4 is along the whole prescribed sequence, not merely the normalization subsequence used to identify the admissible tangent class. This is the distinction needed in I14.13.

## 3. Strength schedules and the joint plane trace

For one fixed \(\alpha_1>0\), the reviewed EL combination gives, at all sufficiently large relevant radii and every \(0<\alpha\le\alpha_1\),
\[
c_{\rm EL}\delta_R^2\le A_E(R,\alpha)
\le C_m\delta_R^{1/(m+1)}+C(2/3)^m,
\qquad m\ge2\text{ fixed}.
\tag{IR6}
\]
The upper-bound radius threshold may depend on the fixed degree \(m\); it does not depend on \(\alpha\). If \(\delta(\Phi)=0\), first fix \(m\), take the scale limsup of the supremum over \(0<\alpha\le\alpha_1\), and then let \(m\to\infty\). This proves the uniform vanishing in I14.14. It implies vanishing on every individually prescribed positive schedule \(0<\alpha_j\le\alpha_1\).

Conversely, for any one such prescribed schedule, vanishing of \(A_E(R_j,\alpha_j)\), together with the common lower bound in IR6, implies \(\delta_{R_j}\to0\), and hence Gaussianity by IR4–5. The same interval works for every schedule. No positive lower bound on the strengths, convergence of the strengths, or growing polynomial-degree choice is needed. If the bulk law is non-Gaussian, the stronger uniform conclusion is
\[
\liminf_j A_E(R_j,\alpha_j)
\ge c_{\rm EL}\delta(\Phi)^2>0
\tag{IR7}
\]
for every such prescribed schedule. A limiting value of the gain is not established or needed.

The last Gaussian statement in §6 is also valid: when \(\Phi\) is Gaussian, finite vectors of bulk linear tests and the normal mollifiers are Gaussian; QT's L² limit gives the same property jointly with the plane trace. This proves joint Gaussianity of \((\Phi,T)\). The integration does not use the unsupported converse that a Gaussian plane marginal determines Gaussianity of the bulk.

## 4. Bounded integration and transcription audit

| Item in integration v1 | Result and review role |
|---|---|
| I14.1–2, I14.4–6 | The full Gaussian source, original rational mask, normalization by \(\alpha^3V_R\), exponents \(1/(m+1)\), \(2/3\), and the common strength interval agree with the previously reviewed QT/EL inputs. Fixed \(m\) precedes the radius limit. |
| I14.3 | EC6 explicitly also assumes \(0<\alpha\le\alpha_*\). Add it to this displayed transcription. For fixed \(M\), the displayed \(\alpha^2W_R/\lambda_R\le M\) and \(W_R/\lambda_R\gtrsim R\) already imply this on a sufficiently large tail depending on \(M\), so it is not a §6 obstruction. |
| I14.7–8 | NS12/23 and NS14–15 give the stated kernel, original source denominator, quadratic predictor, and factor \(Q_g+2\Lambda_g\). State explicitly that the nonnegative observer \(g\) is supported on \(B_0\), as in NS14–15. The actual deleted-graph covariance is essential. The bounded source read does not independently prove NS. |
| I14.9–12 | The plane variance/increment powers, original sequence, all fixed moments, \(\lambda_R^{\rm pl}\asymp\lambda_R/R\), and the arbitrary finite-strength complete-energy estimate agree with the fully reviewed QT. No global exponent assumption or new subsequence is introduced. |
| I14.13–14 | Independently checked in §§2–3 above. |
| I14.15 / EH | **Author transcription check only:** the exact pinned-state identity, \(2\max A-\sum A\) bound, and stated star fractions agree with the reviewer's own EH manuscript. They do not give a positive uniform critical defect. |
| Review-role table and calibration table | The declared role boundaries are consistent with this reviewer's actual QT and limited EL reviews and own EH authorship. NS's displayed counts agree with its written calibration paragraph. This check does not rerun or independently certify root's stated executions, other reviewers' full reviews, or unread checker chains. |
| Late two-hub intake | **Author transcription check only:** the reviewer authored the late intake and read the two peer sources in full at their fixed commit. Its finite uniform-coupling \(K_{2,m}\) clearing theorem and limitations are separate from I14.13–14; they are not extra inputs to that proof. Other late-intake proofs are not independently reviewed here. |

At the initial review freeze, the two hypothesis clarifications had been sent to root and accepted, but no future version was certified. The subsequent bounded v2 audit is recorded next. The mathematical integration supplies a characterization conditional on an already existing SQ limit; it does not establish non-Gaussianity, a scale-independent Binder lower bound, or conformal invariance.

## 5. Final integration v2: exact delta audit

**Final reviewed target:** 22,714 UTF-8 bytes / 269 LF, SHA-256 `94febf38b2dab475a8403ab0ac49803db24d960c09609a30e6366aa655b603dc`, Git blob `32defa59cd911b29f5ad322a7946afa63df87fb8`.

The reviewer read the complete v1-to-v2 diff, the author's complete change record, v2 lines 68–89 and 127–147 containing the two hypothesis clarifications, and lines 235–262 containing all of §8. An independently generated diff agrees with the reported changes. A separate exact byte comparison against the reviewer's own v1 snapshot verifies that **the entire §6 is unchanged**. Unchanged portions of v2 were not represented as a new full rereading.

The delta check finds:

* I14.3 now retains \(0<\alpha\le\alpha_*\) explicitly. I14.8 now places the finite ports in the two different marked cores and requires \(\operatorname{supp}g\subseteq B_0\). Both changes match the original source hypotheses.
* The additional EL checker sentence is an execution report by root. Its provenance is not recertified by this reviewer's reading of the report.
* The CO/VC and UE/WF paragraphs state their respective intake authors' reading and applicability boundaries. Their summaries were read; those late primary mathematical manuscripts and their full source chains were not independently reviewed here. They remain separate from the frozen §6 inputs. The elementary bound \(A_E\le\alpha^{-3}\) in the new paragraph does follow directly from \(0\le P_E-Q_{1,E}\le V_R\); this alone excludes extending a positive fixed-radius lower bound of the same form to all strengths.
* The two-hub paragraph agrees with the reviewer's own full-text intake: common edge coupling, zero hub source/query weights, arbitrary nonnegative leaf weights, eleven degree-six coefficient types, the distinction from the spin-boundary even projection, and the raw cubic-lattice obstruction \(m\le2\). This remains an **author transcription check**. No symbolic certificate was newly run or certified. The intake's v2 changed only TH3's ordinary comma to the intended LaTeX multiplication spacing; its v1/v2 byte identities and sole diff are preserved separately.
* The new paragraph describing this integration review accurately limits independence to the new conditional combination and distinguishes the EH author's transcription role.

The initial review itself is preserved at 10,091 bytes / 95 LF, SHA-256 `4d86b3316b4c02620425e06727a1be6aead5560a223d2145cae133a8702aa5a9`, blob `90e99ec4f9f09d2e182513896ef77f80e154e579`; its snapshot and the final review delta are retained with the exact source ledger. The final verdict extends to the actual v2 identity above with the same limited mathematical scope.
