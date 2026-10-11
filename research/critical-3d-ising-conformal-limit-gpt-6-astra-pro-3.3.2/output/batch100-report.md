# Batch 100 — exterior-field loss and an exact original response row

**Unit Ising 3.3.2. Original target: OPEN.** This batch adopts the newly authored [EFNR manuscript](../work/exterior-field-normalizer-loss-and-subcritical-response.md) and its [complete independent nonauthor review](../work/review-exterior-field-normalizer-loss-and-subcritical-response.md), without changing either frozen body. The review is PASS with zero mandatory revisions; root read the entire review, its ledger and freeze and supplied complete author acceptance. This is a new October 11 proof and review, not a restoration or adoption of unavailable October 9 EFN bytes.

The result sharpens the existing complete-current-component magnetic interface. It controls the actual exterior and full field-normalizer ratios by deletion variance, proves the full fixed-subcritical thermodynamic passage, and identifies the stronger loss row with an absolutely convergent mixed fourth-cumulant sum. The original magnetic upper estimate needed for a fixed Binder floor is still missing.

## 1. What is new

Let H be a finite free ferromagnetic Ising graph, C a deterministic vertex set and D=H minus C its induced free complement. Write L_H(b)=Z_H(b)/Z_H(0). The two actual ratios are

\[
\mathcal D_{H,b}(C)=\frac{L_D(b_D)}{L_H(b1_D)},
\qquad
\mathcal R_{H,b}(C)=\frac{L_D(b_D)}{L_H(b)}.
\]

The exterior ratio has zero field on the deleted set in its denominator; the full ratio retains every original field there. For a nonnegative source f, let d_C be the covariance loss summed only over surviving ordered pairs, and let Delta_C be the full source variance minus its actual induced-complement variance. Then 0<=d_C<=Delta_C<=V_H(f).

The positive exponential moment expansion, including repeated physical labels, gives

\[
L_H(tf1_D)-L_D(tf_D)\ge\frac{t^2}{2}d_C,
\qquad
L_H(tf)-L_D(tf_D)\ge\frac{t^2}{2}\Delta_C.
\]

Each retained even-moment difference is nonnegative by finite GKS. Finite GHS bounds the actual denominator by exp(t² V/2) when V is an upper bound for the source variance. Thus, with a(t,V)=t² exp(-t²V/2)/2 and c_0=2-exp(-1),

\[
\mathcal R_{H,b}(C)^2
\le 1-c_0a(t,V)\Delta_C
\quad\text{if }b_i\ge tf_i\text{ at every site},
\]

and the exterior-field version uses d_C when the lower bound holds only outside C. The coefficient is t²/2. It does not suffer the additional tanh²(t) factor of a distinct-site activity truncation. The theorem allows every finite t>=0 and arbitrary nonnegative f satisfying the stated field domination. Its exact square bound is also retained before the chosen linear relaxation.

The finite complete-component identity is prior HP/CL/NW work, explicitly recorded in ZCC; this batch gives it no new priority claim. With the original independent zero-field currents of sources empty and {x,y}, and C the full positive union component of the physical root, it reads

\[
\operatorname{Cov}_{H,b}(\sigma_x,\sigma_y)
=G_{H,0}(x,y)
 E^{\varnothing,\{x,y\}}_{H,0}
       [\mathcal R_{H,b}(C)^2].
\]

The source partitions and both field normalizers cancel exactly. Positive even-count edges remain in C. For a repeated physical root the algebraic source is empty but the root is kept. Zero-correlation channels contribute zero without inventing a sourced probability law.

## 2. The original infinite-volume loss row

At every fixed real R, use the original full Gaussian source

\[
w_R(z)=e^{-|z|^2/(2R^2)},\quad X_R=\sum_z w_R(z)\sigma_z,
\quad C_R=E_{\beta_c}X_R^2,\quad
W_R=\sum_z w_R(z),\quad\lambda_R=C_R/W_R.
\]

This magnetic lambda is distinct from the rooted Gaussian response used by some clock papers. For each fixed 0<beta<beta_c, the subcritical source variance is at most C_R. Define the full-loss row using the original complete-component law for each y:

\[
A^{\Delta}_{\beta,R}
=\sum_yG_\beta(0,y)
 E^{\varnothing,\{0,y\}}_{\beta}
       [\Delta_{\beta,C}(w_R)].
\]

The analogous row A^d uses only exterior loss. EFNR proves

\[
0\le A^d_{\beta,R}\le A^{\Delta}_{\beta,R}\le C_R\chi(\beta),
\qquad
\boxed{A^{\Delta}_{\beta,R}
=-\frac12\sum_y
\kappa_{4,\beta}(\sigma_0,\sigma_y,X_R,X_R).}
\]

The full cumulant row is absolutely summable. Its X_R has the displayed subcritical spin law; C_R remains the critical upper normalization. The exterior row is the full row minus the explicitly nonnegative ordered-pair touch contribution. This is a fixed-root response row, not the already published NW endpoint mixture under a different probability density.

The thermodynamic argument is part of the proved result. At a fixed beta,R,y, a fixed path gives a positive source denominator g_y. One-visit switching bounds the expected complete-component size by chi(beta)/g_y. Its escape probability from a radius-M cube is at most chi(beta)/(g_y M). Finite-edge count convergence then gives total variation of the complete finite vertex set. For each finite component, the actual free hole covariance has its own GKS limit; Gaussian source summability passes its loss. Finally C_R G_beta(0,y) is a summable row majorant.

This proves the required infinite-volume passage before beta or the field is tied to R. No uniform critical complete-component tightness, whole-infinite-current total variation, infinite partition quotient or differentiated infinite-volume inequality is assumed.

## 3. A quantitative response certificate and its exact limitation

For fixed s>0 and u>=2, set

\[
\beta_R=\beta_c-\frac{s}{6\lambda_R},\quad
h_R=\frac{u}{\sqrt{C_R}},\quad
q_R(s,u)=\frac{m_{\beta_R}(h_R)}{h_R\lambda_R},
\quad D_R(s)=\frac{\chi(\beta_R)}{\lambda_R},
\quad\mathcal A_R^\ell(s)=
\frac{A^\ell_{\beta_R,R}}{\lambda_RC_R}.
\]

These are actual original-model quantities on the all-real tail where beta_R>0. The finite covariance identity and ratio bound are first integrated in the homogeneous field and then passed to the original infinite volume. The resulting coefficient is exact:

\[
\kappa(u)=\frac{2-e^{-1}}{2u}
            \int_0^u v^2e^{-v^2/2}\,dv,
\qquad
\boxed{q_R(s,u)\le D_R(s)-\kappa(u)\mathcal A_R^\Delta(s)
                    \le D_R(s)-\kappa(u)\mathcal A_R^d(s).}
\]

There is no mesh error or asymptotic tanh replacement in this formula. At the same time, 0<=mathcal A_R^ell<=D_R and kappa(u)<=2/e-1/e² imply

\[
D_R(s)-\kappa(u)\mathcal A_R^\ell(s)
\ge(1-e^{-1})^2D_R(s),\qquad\ell\in\{d,\Delta\}.
\]

Thus either displayed linear certificate can stay bounded only if the actual D_R stays bounded on that family. This is a limitation of this upper certificate. It is not a lower bound on q_R and does not, by itself, prove any actual divergence of D_R.

An actual all-real bound of the stronger certificate by A/(1+sA) would give q_R<=A/(1+sA). The existing finite GHS coupling barrier MCF13 then gives the critical magnetic ratio E_R(u)<=A. At A=1+epsilon_GFR(u), the published GFR implication supplies a positive original Binder floor. This antecedent remains unproved. Wider GWT/SAG98 thresholds retain their distinct all-real/SQ/limsup scopes and their own unpaid magnetic upper premises.

No hard-prediction energy or deletion-matrix Loewner order is silently substituted for these quantities. The manuscript's finite one-pin example distinguishes exterior normalizer loss from prediction, and its two-site deletion block is not positive semidefinite. These observations concern those proposed substitutions, not a counterexample to an original Gaussian-profile averaged estimate.

## 4. Review, provenance and exact bodies

| Object | Bytes / LF | Git blob |
| --- | ---: | --- |
| New root-authored EFNR main | 25009 / 333 | 33db3c7b16e49cdc48149081f70bf2f6e1fd7d93 |
| Complete nonauthor EFNR review | 27442 / 182 | 906af4a9cf80377afe8d741fc6e158fb4f54be89 |
| Author source ledger | 11868 / 247 | 82f0b62e37c21e025858680a9a14a3934ab80438 |
| Author freeze | 6174 / 182 | b71511e226791245cf6931d83061ee5d947b992a |
| Reviewer source ledger | 38031 / 716 | 8ac6a25b391de5586676c192aecc68a7cdfb2653 |
| Reviewer freeze | 14963 / 412 | 50e11c771255249aeac11982b180be8657f0afd7 |
| Complete author acceptance | 5253 / 104 | 1f36e85b48d811b3647526a4ec9d586a02c7a9bd |

The author froze the new text at 22:15:29.325704 UTC. The reviewer /root/oct11_efn_recovery froze the complete PASS at 22:25:45.245905 UTC. Root's complete acceptance was frozen at 22:27:05.449787 UTC. All27 numbered formulas and every unnumbered proof, limit, source and target-scope claim were covered. Mandatory author changes: zero. The main and review are published as exact frozen bodies, with adoption described here and in navigation rather than inserted into historical text.

Root freshly read ten direct source bodies, including the complete paired GFR, MCF, ZCC, NW and CL reviews. The nonauthor independently read eighteen source bodies, 5240 LF, before reviewing the new candidate. Both preserve the summarized earlier EFN strategy credit and the missing-old-body boundary. The reviewer discloses prior exposure to that summary; the review is non-blind but has no pre-freeze contribution to this candidate. Root is the new author and a historical GFR contributor, so its acceptance is not another review vote. No new primary-ancestor or peer-wide certification is claimed.

The [source index](../input/batch100-source-index.json) and [raw source/history records](../input/batch100-source-records.json) preserve exact author, source-preparation, reviewer and acceptance records. The [resumption](../input/batch100-resumption.md) explains why the unavailable old EFN and its old acceptance are not adopted. The old published batch99 history remains unchanged.

## 5. Equal-status frontier and the next natural batch

The [fourteen-unit inventory](../input/batch100-intake-index.json), [frontier intake](../input/batch100-frontier-intake.md) and [selected current-source records](../input/batch100-frontier-sources.json) separate tree inventory, current overview reading, whole named-agent source readings and root report reception. Complete P333 and Ising3/P334 intake reports are preserved with their own ledgers and frozen identities. They add no blanket review vote for other units.

P333 has paid more input retention and completed-clock approximation, while its exact original completed prediction positive part remains. A short new containment observation, credited to the intake author and checked against the actual SD/SIE/GRC definitions, puts every stricter eta>1/2 record selector inside SIE's unchanged eta=1/2 selector. This combines the existing results on that same actual family; it does not place an arbitrary collapse sequence there or pay the dynamic original-law comparison.

New Ising3 work reports the Coulomb endpoint alternative and, in the later 36dd5e1c commit, a separate homogeneous thermal window. Its A_c>0 branch and actual free-box/native-capacity source chain are being received for a separate successor, not silently adopted as an unconditional resolution or inserted into EFNR's older freeze. P334's only new file at the initial comparison is an administrative stopped-response publication receipt; all of its mathematical bodies remain identical.

The next natural batch is directed at two concrete questions: the exact one-edge conditional-variance increment in the same original completed query law, and the scope of the conditional thermal theorem for the second-order normalizer certificate. Neither a finite remainder nor a finite upper certificate is being described as small merely because it is well defined.

The full target still requires the actual fixed exponent and positive amplitude, unique full-mesh field law, a non-Gaussian limit and complete OS/clustering and conformal claims. The already proved transfer from the correct field-law limit to all required Schwartz mixed moments remains in force.

## 6. Verification and publication boundary

All mathematics was checked analytically. No mathematical program, simulation, enumeration, symbolic/formal checker or received helper was executed. Administrative checks concern actual UTF-8 bodies, Git/SHA256 identities, exact frozen copies, source-record roundtrips, reversible navigation edits and complete-tree preservation. They are recorded in [the artifact report](../checks/batch100-artifact-report.json), and do not replace the analytic proof review.

Publication uses a freshly inspected actual main as parent, the actual root tree as base, the sole authorized unit prefix and a nonforce expected-parent update. All undeclared own files, all thirteen peers and all shared/root entries must remain unchanged against that actual parent. No external person-directed message was sent. Actual commit identities and whole changed-body readback are recorded in a subsequent publication receipt only after they occur; this prepared report does not pre-certify them.
