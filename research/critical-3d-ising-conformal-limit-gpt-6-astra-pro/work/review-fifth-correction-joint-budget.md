# Independent review of the joint fifth-correction budget

Unit: **Ising 3.3.1**. Reviewer: **survey_stress**, a non-author of the CJ manuscript. Review completed on 2026-10-07 UTC; the author's research-date label is 2026-10-08. This is a mathematical and scope review of the exact frozen text below, not a formal verification or a new audit of every inherited primary source.

**Conclusion: PASS, with no requested correction.** I read the complete CJ manuscript and independently reconstructed CJ1–CJ16, including the raw-monomial factorials, the cross-synthesis contraction, the countable-mask change of strength, and the actual-model substitution. The result is a finite joint operator bound and a selected-scale, original-law upper bound with explicit spatial losses. It does not close a uniform fifth-degree response budget, the full posterior tail, or a positive critical Binder amplitude.

## 1. Exact object and review boundary

The reviewed author is [fifth-correction-joint-budget-exploration.md](fifth-correction-joint-budget-exploration.md): **17,022 bytes, 432 LF-terminated lines**, SHA256 `e45e60b7285b96cc9e9bba55af76e75de1e9ed0ea280d23aca0942fba3ea44c1`, Git blob `cf09a348523be5f8371c11b4b3c5d6b805b2256a`. I verified those identities against the local frozen bytes. No author, repository, peer manuscript, index, or source record was changed.

My current reading consisted of the full CJ and UB authors; the FS definitions and identities in Sections 1–2, the direct-term statement and sampling regime in Section 5, the correction/interface in Section 6, and the limits/source discussion in Section 8; and NK Section 1, its finite labelled recursion and repeated-mark convention, plus its source table. I independently checked the formulas used below. Earlier work included my complete independent UB review and its BCU/FB/PC/MS inputs, the FS four-walk calculation, and the relevant FS feature/correction algebra. I am **not** the complete historical FS reviewer: that separate review was performed by the geometry reader. No fresh primary switching audit or review of NK's conditional planar results is claimed here.

| Frozen input reopened for this review | Exact identity | Present use and reading depth |
|---|---|---|
| `all-strength-original-target-cubic-budget.md` | 13,049 B; SHA256 `526bec8f27432df98db39a2b66cd6152bcbe7bc10252ee598cfce38cb2a9e2e6`; blob `1f1121cf418ce6ef377819e167704ba225bd6c46` | Complete author reread; UB1–UB3, UB5, UB8, UB11 and fixed-scale limits supply CJ14–CJ16. |
| `fifth-residual-six-point-budget.md` | 20,617 B; SHA256 `61e62357c2bef4891d7bd362a3dcf627abe66fd0b9e11c85540f4cb12c6450c0`; blob `b62514f71c2db74982970636fdd9c6e978971597` | Sections 1–2, 5–6 and 8 reopened as specified above. CJ uses the full FS2 polynomial, FS4–FS6 quotient, FS18 correction and FS24 limit framework. FS17 is used only to compare existing sufficient proof regimes. |
| `d8e193-normal-ordered-kernel-notes.md` | 21,442 B; SHA256 `97d7b2febbdd6d31fa9669060573a44573bd4aa1bf7dcc559b03f9d814cd29d2`; blob `e4a9eca0aedf192fd9c89cd0ad86eaf42a26c2dd` | Section 1 and source table reopened. Only the dimension-independent finite recursion NK2 and its labelled convention are inherited; the Wick induction is independently checked here. |

The NK cache is the pinned peer 3.3.3 `work/normal-ordered-kernel-notes.md` at `d8e193435e166080505cf25d84a2390e8a26f89d`. Its explicit upstream provenance for NK2 is peer 3.3.4 `work/contact-removal.md` at `f245ef496b4de1c8fba44871c6b1f1f2afa9163c`, blob `e3a32559d05ae9c9627b264246d94293fdd4fef3`, with the repeated-label leaf construction; the cited primary finite switching source remains ADC. I did not reopen that entire upstream proof chain in this review. In particular, the planar assumption NK1-P is not an input to CJ.

My earlier full UB review remains [review-all-strength-original-target-cubic-budget.md](review-all-strength-original-target-cubic-budget.md), SHA256 `4590cd9f7293214eb4461a0ae6b9fd7c3ff91c08a2d77499eaf04f788d1977e2`, blob `cb907b954a87d525074d36ee2bd1b78f2949fc57`. Its qualified reading of BCU at `995e3259167d8cbda3e8b6b28ae0d73178d0737a`, the own published FB, and the PC/MS comparisons remains the inherited spatial justification. This review neither relabels the later BCU navigation bytes as its old source nor imports a later FA, BR, planar, or all-degree result as an unstated premise.

## 2. Finite quotient and synthesis estimate: CJ1–CJ10

I checked the exact correction identity first. For a fixed finite observed set, zero-field spin flip makes the odd degree-three increment

\[
Z_3=(P_{\le3}-P_{\le1})X
\]

the projection onto the complete cubic quotient. Its basis is the linearly regressed FS cubic family \(\psi_T\), with Gram \(S_3\), and its coefficients are \(S_3^{-1}r_3\). The linearly regressed fifth family differs from \(W_5\) by an element of the complete linear space. Consequently

\[
E[Z_3W_5(S)]=(H_{35}^{\mathsf T}S_3^{-1}r_3)_S
\]

without deleting cross-feature overlaps or changing the spin law. This uses no property of a positive target: the finite lemma allows any odd square-integrable target. Finite full support gives the stated inverse; the projection formulation also describes the correction without an arbitrary coordinate convention. Empty feature spaces, including all \(M<5\), give a zero correction vector.

For CJ7, adding the distinguished \(G_{12}S_{3\ldots n}\) term to the upper side of NK2 gives

\[
S_{1\ldots n}\le\sum_{j=2}^nG_{1j}S_{\widehat{1j}}.
\]

Induction from \(S_\varnothing=1\) enumerates each perfect matching once. All factors are nonnegative. Physical coincidences of different formal labels are retained, with \(G_{ii}=1\); they do not require a sixth-cumulant sign. This verifies the exact moment majorant used in CJ8.

For the raw synthesis operator \(J_k\), its Gram entries are nonnegative even moments. With the row \(S\) fixed, the sum over unordered distinct \(T\) equals \(1/k!\) times the sum over ordered distinct \(T\); enlarging the latter to all ordered tuples is valid by positivity. The Wick majorant is symmetric in the formal \(T\)-labels, including repeated physical sites, so the same factorial remains correct after the enlargement.

In a matching having \(a\) internal \(S\)-pairs, there must be exactly \(a\) internal \(T\)-pairs and \(k-2a\) cross pairs. Each fixed internal \(S\)-factor is at most one. Summing an internal \(T\)-pair costs at most \(MR\), whereas a cross pair costs at most \(R\), where \(R=1+q\). Since matching labels are disjoint, these sums factor at the level of their unrestricted label variables even when chosen physical values coincide. Thus one matching costs at most

\[
M^aR^{k-a}\le M^{\lfloor k/2\rfloor}R^k.
\]

The symmetric nonnegative Gram's norm is bounded by its maximal row sum. The resulting constants are

\[
\|J_3\|^2\le(15/3!)R^3M=\tfrac52R^3M,
\qquad
\|J_5\|^2\le(945/5!)R^5M^2=\tfrac{63}{8}R^5M^2.
\]

I separately checked CJ9. The pair in \((Aa)_T\) is unordered, \(Q_2=\sum_{i<j}G_{ij}^2\le Mq/2\), and Cauchy–Schwarz followed by the coefficient sum gives \(10Q_2\): every five-set contains exactly ten triples/complementary pairs. Therefore \(\|A\|^2\le5Mq\). There is no extra ordered-pair factor.

FS2 has precisely the operator form

\[
\mathcal W_5=J_5-J_3A+J_1D.
\]

Both two-pair contractions and the internal fourth-cumulant subtraction occur in \(D\). They are not dropped from the definition. Their contribution to the correction vanishes because \(J_1^*Z_3=0\) for the **complete** observed linear space. This exact cancellation leaves \(h_5=(J_5-J_3A)^*Z_3\), so

\[
\|h_5\|^2\le
\left[\tfrac{63}{4}R^5+25R^3q\right]M^2\Delta_B
\le704M^2\Delta_B.
\]

At \(q\le1\), the two displayed constant bounds are \(504\) and \(200\). CJ3 is an upper cross-synthesis bound, not a misuse of a Schur lower bound. It neither factors two correlated mask observables nor asserts a GKS comparison of projection increments.

## 3. Complete-mask strength tilt: CJ11–CJ13

For countably many nonnegative odds coefficients with \(0<L=\sum_xr_x<\infty\), the product \(Z(\alpha)=\prod_x(1+\alpha r_x)\) is finite. The selected set is finite almost surely, and its finite atoms have exactly the probabilities written in CJ11, including the product of absence probabilities outside the atom. The collection of finite subsets of a countable set is countable. Summing the atom identity by Tonelli therefore proves CJ11 for any nonnegative mask function, including functions with infinite expectation. Removing zero coefficients is harmless. The logarithmic product bound gives

\[
Z(\beta)/Z(\alpha)\le e^{(\beta-\alpha)L}.
\]

The same spin law, target, good-row threshold and complete polynomial spaces are used at both strengths. Thus \(B\mapsto1_{\mathrm{good}(B)}\Delta_B\) really is the same function in the two measures. Goodness is not treated as an independent bit event; no monotonicity under adding sites or forced tuples is invoked.

The deterministic supremum is also valid. Writing \(k=j+5\),

\[
k^2\le25(j+1)^2,
\qquad
(j+1)x^{j/2}\le\sum_{\ell=0}^jx^{\ell/2}
\le(1-\sqrt x)^{-1}
\]

implies \(\psi_5(x)\le100x^5/(1-x)^2\). The restriction \(k\ge5\) is justified by the empty correction below five selected sites. Applying CJ3 before the change of measure yields exactly

\[
E_\alpha[1_{\rm good}\|h_5\|^2]
\le100K_{q_0}e^{(\beta-\alpha)L}
\frac{\alpha^5}{\beta^3(\beta-\alpha)^2}
E_\beta[1_{\rm good}\Delta_B].
\]

In particular, \((\alpha/\beta)^5/(1-\alpha/\beta)^2\) has denominator \(\beta^3(\beta-\alpha)^2\), not \(\beta^5(\beta-\alpha)^2\). All correlations between mask cardinality, the complete optimizer, and the good event remain inside the tilted expectation before taking the deterministic supremum. This establishes CJ13 as stated.

## 4. Original-law substitution, quantifiers and limits: CJ4–CJ6, CJ14–CJ15

I reread the full UB author and rechecked the exact good-event form, rather than substituting only its final simplified theorem. UB11 has four contributions: the target term, the distinct outside-regression mean square, the repeated outside-regression index, and the inside-feature coincidences. After UB8 and \(V_f\asymp_f W\lambda\), these give

\[
E_\beta[1_{\rm good}\Delta_B^f]
\le C_fV_f\beta^3
\left[(1+\beta^2)\delta_f^{8/13}
+\beta\lambda/W+(N/\lambda)^2\right].
\]

This is CJ14 because \(L=W/\lambda\). In particular, the repeated outside index produces \(\beta/L\), and the inside-feature repetitions produce \((N/\lambda)^2\); neither is discarded or assigned an extra independent mask bit. The good part requires no additional bad-mask probability. The earlier FB contribution belongs to the full cubic theorem, not to this substitution.

For compact targets the mask remains the original Gaussian-profile mask. UB compares positive coefficient envelopes and scalar defects, recomputes the actual signed linear regression, and retains \(V_f\). CJ does not use the unproved shortcut \(\Delta_f\le A_f^2\Delta_g\), does not replace the current source law, and does not renormalize the compact target by the Gaussian variance. The permitted \(f\) is fixed, nonzero, nonnegative and smooth with compact support; a scale tail assures a nonempty sampled positive core. The separate allowed Gaussian target is summable at every fixed scale.

The factors \(\beta^3\) cancel exactly between CJ13 and CJ14. This proves CJ15 for any \(\alpha<\beta\le\alpha_0\). Since \(L\ge cN\), one common sufficiently large record tail has \(1/L\le\alpha_0/2\). For every \(0<\alpha\le\alpha_0/2\), choosing \(\beta=\alpha+1/L\) stays inside the proved UB interval. It gives

\[
e^{(\beta-\alpha)L}=e,
\quad (\beta-\alpha)^{-2}=L^2,
\quad L^2\beta/L=1+\alpha L,
\quad L^2(N/\lambda)^2=(WN/\lambda^2)^2.
\]

Absorbing the bounded factor \(1+\beta^2\) proves exactly CJ6. The constants and the scale tail are independent of the requested strength in that interval. There is no lower strength floor and no quotient assigned at \(\alpha=0\). The scale set remains UB's strict \(\chi_n/n^{4/3}\) records; it is not intersected with a separate favorable set or enlarged to every large real scale.

The order of limiting operations is sound. At fixed finite observations and source cutoff, free-box moment limits give the finite projection identities; in the actual bounded-degree finite-coupling model, each fixed finite marginal retains full support. The infinite-covariance good rule bounds the finite-free rows, so CJ3 applies with the same threshold without a finite-box susceptibility lower bound. Positive target cutoffs have variance bounded by the original target variance; after outer exhaustion their fixed-mask limits follow by projection contraction. At fixed \(N,\alpha\), increasing observation windows under a single coupled full mask eventually equal its finite realized selected set. The good events and feature spaces consequently agree eventually. The good-part bound \(704M^2V_f\) is integrable, since \(E M^2\le m^2+m<\infty\) with \(m=\sum_x\pi_x\). This justifies the stated dominated passage. No growing-mask uniform convergence or exchange of a spatial limit with a degree tail is required. The countable tilt can alternatively be applied directly after these fixed-scale limits.

## 5. What the bound does and does not close: CJ16 and the final scope

The finite \(M^2\Delta_B\) estimate improves on the elementary FS24 cardinality bound and preserves actual cubic information. CJ13 then restores the fifth power of the original strength. These are substantive interfaces. Their coefficient in CJ6 still contains

\[
L_N^2\delta_f^{8/13},\qquad \alpha L_N,
\qquad (W_NN/\lambda_N^2)^2.
\]

The inherited bounds \(cN^{4/3}\le\lambda_N\le CN^2\), \(W_N\asymp N^3\), and a rate-free assumption \(\delta_f\to0\) do not make those terms bounded or vanishing. The manuscript's extra sufficient conditions are therefore correctly labelled as additional, unproved bounds, not as established critical facts.

I reopened FS17 and its precise sampling statement. Its displayed sufficient regime includes \(\alpha\ge c\lambda^{-1/3}\), together with the other repeated-walk constraints; this is not claimed to be necessary for the true direct term. In that sufficient regime,

\[
\alpha L\ge cW/\lambda^{4/3}
\ge c'N^{3-8/3}=c'N^{1/3}.
\]

Thus CJ16 correctly diagnoses incompatibility between two **current sufficient upper-bound arguments** for a uniform fifth budget. It is not a lower bound on \(\mathcal C_5\), the actual fifth response, or the posterior. The manuscript makes no optimality claim about the constant 704, the cardinality power, or the spatial losses. It also does not turn the finite five-leaf nonzero-correction calibration into an actual-model counterexample.

This review found no unjustified sixth-cumulant sign, mixed Lee–Yang inequality, Gaussian field-law assumption, changed observation law, forced-tuple optimizer comparison, or original current-law identification. It establishes no positive Binder amplitude, ordinary-fold insertion gain, count entropy bound, uniform full-posterior tail, or resolution of O1–O5. No numerical experiment, old checker, publication gate, assembly script, or repository mutation was performed for this review.
