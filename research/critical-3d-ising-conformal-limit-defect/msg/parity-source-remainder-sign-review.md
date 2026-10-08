# Review of the actual-source remainder sign

Research date: 2026-10-08. Reviewer: Lacia, branch `/root/finite_audit/source_sign_review`.

## Verdict

**PASS.** The complete actual saved [source](parity-source-remainder-sign.md), including every statement, proof, domain restriction, and equations (1)–(26), was read and reviewed. The final reviewed source has SHA256:

```text
af7964527fb71547cbb85af8290fe70b7c2e75c31c2b7943cfb37818271be5aa
```

No mathematical correction remains. The source proves the stated finite-tree nonlinear inequality for arbitrary four independently weighted nonnegative source legs, the correctly normalized fused-source conditional covariance identity, the negative finite complete-graph calibration, and the exact transfer of the entire physical core lift to distinct pendant source marks.

The initial frozen version, SHA256 `a749d361b7bb4d57656a2106a7a4f607f26cca13877e4b66f413351ef2cda486`, was also read in full. The review requested one expository correction: the positive semidefinite matrix after (14) needed to be identified explicitly as \(M_{ef}=\mathbb E\operatorname{Cov}(T_e,T_f\mid p)\). The whole expression including the factor \(m_e^3/(4m_f)\) need not be symmetric. The author made that clarification without changing any formula. The final saved version above was then reread in full.

## Proof audit

**Actual lift, (1)–(3).** The source uses the accepted Gram kernel \(P=\mathbb E(X\mid p)\), normalization \(c=D/(2A)>0\), and density \(P/c\) with respect to the four-replica vacuum. Thus the conditional law given the full parity field remains the vacuum conditional law, wherever the source has mass. The higher-replica remainder agrees with the accepted bond definition when \(B=\partial e\). No physical source expectation is replaced by an unprojected signed clock expectation.

**Tree conditioning, (4)–(8).** On a finite free tree the clock root is uniform and its increments are independent. Total source charge four removes the root factor, including for repeated marks. Full site parity is equivalent to root parity and edge parity, and the root is independent of the edge increments. Conditioning therefore separates over edges. Insertion of \((1+s(-1)^{\delta+\delta'})/2\) yields precisely (5), with the second clock contributing \(c_2=t^2\). The denominators \(1\pm t^4\) are strictly positive for \(0<t<1\), and the displayed factors are nonnegative, including the zero factor at \(r=2,s=-1\).

Tilting by the product of these factors preserves independence of the four-spin bond vectors across edges; it does not make the four replicas independent under the source. Averaging the vacuum conditional mean \((t+st^3)/(1+st^4)\) against the correctly tilted parity probabilities gives every entry of (6). The factorization (8) expands to the stated polynomial and proves the nontrivial \(r=1,3\) case of (7). The \(r=0\) and \(r=2\) cases also hold on the entire stated interval.

**Even character and weighted mixture, (9)–(11).** The unique edge set with odd boundary \(B\) gives the exact spin character identity on a tree. Independence across edge vectors therefore proves both products in (9) and their fourth-power comparison. The correct mixture weights are the posterior weights \(\rho(\boldsymbol x)\propto\omega(\boldsymbol x)c_{\boldsymbol x}\), because

\[
\frac{\sum_{\boldsymbol x}\omega(\boldsymbol x)P_{\boldsymbol x}}{\sum_{\boldsymbol x}\omega(\boldsymbol x)c_{\boldsymbol x}}
=\sum_{\boldsymbol x}\rho(\boldsymbol x)\frac{P_{\boldsymbol x}}{c_{\boldsymbol x}}.
\]

All four original coordinate sums remain independent in \(\omega\); the posterior mixture need not factor. Convexity gives \(y_B\ge x_B^4\). The parity-measurable density is invariant under permutation of the four physical replicas, so the four single-replica means agree. Finally,

\[
x_B^4-4m_B^3x_B+3m_B^4
=(x_B-m_B)^2(x_B^2+2m_Bx_B+3m_B^2)\ge0.
\]

The empty character and the extension to any two-vertex or larger even character are correctly handled. No assertion of tree factorization on a graph with a cycle is used.

**Fused-source normalization, (12)–(14).** The four-state clock identity gives \(X=\frac14\sum_jY_f^{(j)}\), hence \(P_f=m_f+S_f^\pi/4\) and \(c_f=m_f\). Since \(\mathbb V H_e=0\), the source mean is \(\mathbb E(H_eS_f^\pi)/(4m_f)\). Replica independence and parity measurability give

\[
\mathbb E(H_eS_f^\pi)
=m_e^3\left[4\operatorname{Cov}_\mu(Y_e,Y_f)-\mathbb E(S_e^\pi S_f^\pi)\right].
\]

Total covariance identifies the bracket with \(M_{ef}\). This verifies the full factor \(m_e^3/(4m_f)\), rather than only the sign. Connectedness and positive couplings ensure \(m_f>0\). The clarified assertion that \(M\) is positive semidefinite is valid, and positive semidefiniteness alone does not constrain its off-diagonal signs.

**Complete graph, (15)–(21).** The three spin-count classes give the stated partition function and moments. Fourier inversion gives the parity law, and differentiation with respect to the single physical coupling \(J_f\) gives (17): the three pair derivatives are \(V,C_1,C_0\), while \(\partial_{J_f}n=m(1-n)\). This is not a simultaneous derivative of the six couplings. The parity orbit counts are \(2,8,2,4\), with the last two classes contributing the separate squared numerators in (18). Each \(A\) is positive because the vacuum has full support at finite coupling. The independent exact check below confirms the orbit formula, every coefficient in (19), both leading coefficients in (20), and the complete rational value (21).

**Pendant transfer, (22)–(26).** Free leaf insertion leaves the core vacuum law unchanged. The individual leaf bond signs are independent of the entire physical core and of one another, so observing extended parity adds only the independent leaf-parity noises to the core parity. This proves (24) for an arbitrary bounded four-replica core observable, not merely a parity observable.

Selected leaves from different source legs are distinct, even when their parents coincide. Their conditional clock expectations therefore multiply. Requiring a common \(\tau_i\) within each moved leg yields the single attenuation \(\tau=\prod_i\tau_i\); the individual source totals \(A_i\) remain unchanged. Unmodified legs contribute factor one and may be retained under the stated support condition. Thus (25) holds with every original source coordinate still summed separately.

For a core-parity test \(g\), projection and (25) legitimately give

\[
\mathbb E_{\widehat\mu_{\rm ext}}g
=\frac{\mathbb E(X_{\rm ext}g)}{c_{\rm ext}}
=\frac{\mathbb E(X_{\rm core}g)}{c_{\rm core}}
=\mathbb E_{\widehat\mu_{\rm core}}g.
\]

For a general physical core observable, the argument then uses (24) and the retained vacuum conditional kernel. This second step proves the full physical marginal identity (26); it does not infer that identity from raw signed insertion against an arbitrary physical observable. Applying it to three leaves at vertex \(1\) and the retained mark at vertex \(2\) gives four distinct source marks, a disjoint probe \(34\), the same vacuum probe mean, and exactly the same negative remainder.

## Exact algebra check

Reviewer-only child `/root/finite_audit/source_sign_review/exact_k4_check` performed a new targeted calculation. It reconstructed Fourier denominators and conditional physical-energy numerators state by state, verified the four orbit contributions symbolically, and used finite exact polynomial division to check every coefficient through \(z^8\), including the zero coefficients. It obtained

\[
M_{ef}=-192z^8+O(z^9),\qquad q_e=-48z^8+O(z^9).
\]

Separately, direct enumeration of all \(16^4=65{,}536\) physical four-replica configurations at the single value \(x=19\) aggregated integer vacuum weights and physical-energy numerators by parity. That calculation evaluated \(P(p)/m\) and the conditional remainder directly, without using the manuscript's orbit expression to obtain the finite value. It returned exactly

\[
-\frac{1560955843773896993948281242440938889717919}
{601849059130962635586304783051013512445285642553800},
\]

and independently verified \(q=m^2M_{ef}/4\). Every exact assertion passed. This was one finite certificate, not a parameter scan.

The review read the complete new temporary script, `/tmp/lacia-k4-independent-review.py`, and verified its SHA256 `5ea006820e7c96676eefd61f772070686086f699632050ad7d228fc171ee189a`. The recorded successful execution, from `/tmp`, was:

```text
uv run --no-project --with sympy python -u /tmp/lacia-k4-independent-review.py
```

The environment used Python 3.14.6 and SymPy 1.14.0; exit status was zero. An initial slow symbolic simplification was interrupted and replaced by finite polynomial division. The successful check did not depend on the interrupted computation. The temporary script is auxiliary provenance, not a canonical repository artifact.

## Scope

The standing finite, free, zero-field, ferromagnetic setting; strictly positive finite couplings; nonnegative source weights with positive individual totals; and positive source normalization are sufficient for the arguments. Tree positivity covers every even character. The conditional covariance identity and pendant identity have the general finite-graph scope stated in the source.

The negative example has strong complete-graph core coupling and triangles, even after the pendant construction gives maximum degree six. It establishes failure of a graph-uniform sign claim with four distinct marks. It neither establishes nor refutes the corresponding sign for the original full cubic critical source. The four prescribed smooth profiles, source-excluding thermal window, cooling path, complete-response order, and existing compensated bound are not modified or strengthened.

## Reviewer provenance

Lacia's reviewer branch was commissioned after the initial source was frozen and did not participate in its theorem development, finite calibration, or authors' checks. Its parent `/root/finite_audit` did participate in development; that relationship does not substitute for the complete actual-file review recorded here. The reviewer independently reconstructed the proof steps above from the saved source. The sole requested source change was the post-freeze clarification of the covariance matrix, followed by a complete reread at the final hash.

The accepted source normalization, Gram-kernel definition, vacuum-conditional lift, and bond remainder definition were consulted in [charged-cut-parity-response.md](../work/charged-cut-parity-response.md) and [parity-local-score.md](../work/parity-local-score.md). Their old proofs were not re-audited. The source's historical attribution of author contributions remains author-reported; the independent review does not rely on those development checks as evidence.

The reviewer-only child contributed the new exact algebra check described above and did not develop the manuscript result. No old verifier or simulation was rerun. Neither reviewer branch edited the source, a canonical theorem, a shared navigation file, or a commit. The only new repository file written by this review is this report. The source's frozen statement that independent review was pending is superseded by this PASS report for the exact final hash identified above.

## Scoped canonical integration audit

Audit date: 2026-10-08. **PASS for canonical correspondence and the scoped pointer.** This is a nonauthor integration audit commissioned after the canonical file was declared ready and frozen. Lacia read the complete actual saved canonical file, both complete current source files, both source-backlink footers, the research lead's separate cycle review, and the local-score pointer in its surrounding text and exact Git diff. No transfer, reference, provenance, or scope correction remains.

The source-proof review above remains unchanged. Its original 11,315 UTF-8 bytes retain SHA256 `5d525fbe89d36777d41ee4b9eb620f08e3c4236730590af8901f901252f25a42`, including the original PASS verdict and reviewed source hash. This appendix records later footer and integration snapshots; it does not rewrite that earlier review.

### Frozen snapshot

| Actual saved file | SHA256 |
|---|---|
| [Canonical proof](../work/parity-source-remainder-sign.md) | `3fb7b73786df5f423426d8e1b690d5b903bfe68e502b8517396755d093174183` |
| [Structural source](parity-source-remainder-sign.md) | `a18c65b9d9099cbff05bca2518261767c9d795a4451c24bd336e6f02c22678a4` |
| [Cycle source](parity-cycle-remainder-sign.md) | `ebaa0f7f119b7c79e3ef7b599e59b710f1613d178a85b6cbb3a9a55b3a760492` |
| [Local-score note](../work/parity-local-score.md) | `282726eee3b1be1d285ca72fbe645ea3f0356f93e52de38641cff5d5d3ec062e` |
| [Research lead's cycle proof review](parity-cycle-remainder-sign-review.md) | `80c7ac70decac9c055f7f7f738565f6ecb0188071d51deab470afe54d9f9494b` |

The canonical file has 620 lines. Both complete mathematical bodies are present, including every unnumbered display, the complete cycle class table, all hypotheses, all proof paragraphs, and both scope and development-provenance sections. The structural source's equations (1)–(26) become (S1)–(S26); the cycle source's equations (1)–(18) become (C1)–(C18). No mathematical content was dropped, summarized in place of its proof, or changed during this transfer.

The independent mechanical comparison found exact equality of each complete source body and its canonical section after only replacing the source title with its section heading, demoting subordinate headings, relocating relative links, and changing the equation tags and in-body numeric references to the corresponding namespace. The comparison includes the updated provenance footers. The normalized structural section contains 341 lines and the normalized cycle section 260 lines.

All 44 tags are unique and sequential, ordered S1–S26 followed by C1–C18. All 55 parenthesized namespace references resolve to those tags; all namespace tokens resolve, and no ambiguous bare numeric equation reference remains. All 19 relative link occurrences across the canonical file and both source files resolve, including all 11 fragment occurrences. The canonical section anchors used by the two source backlinks point to the intended structural and cycle sections.

### Footer and pointer

The structural source now links its completed nonparticipating review and the full canonical structural section. Reversing only its two disclosed footer updates reconstructs exactly the earlier proof-reviewed source hash `af7964527fb71547cbb85af8290fe70b7c2e75c31c2b7943cfb37818271be5aa`. Its mathematical body therefore remains exactly the body covered by the original review above.

The cycle source footer links the research lead's completed nonparticipating proof review and the full canonical cycle section. Both sources continue to distinguish the authors' development contributions from the completed manuscript reviews. The canonical footer attributes the cycle proof review to the research lead and the structural proof review to the corresponding saved report. The research lead's cycle review was read for its scope and authority and was not edited.

The exact local-score diff adds only one paragraph and its separating blank line under `Replica-order remainder`; no existing text or formula changes. The paragraph correctly states the nonlinear tree result, the positive four-cycle calibration, and the distinct-mark negative mean on a strongly coupled noncubic graph. Its link resolves to the canonical proof, and its final sentence leaves the original cubic critical source sign open. The surrounding vacuum covariance statement and its critically dominated bound remain untouched.

The new canonical introduction and closing scope accurately distinguish the finite-tree theorem, the general conditional covariance and pendant identities, the strong-coupling complete-graph obstruction, the homogeneous-cycle calibration, and the general Walsh numerator identity. The latter retains its absence of ferromagnetic or zero-field assumptions. The cycle's positive remainder is not confused with nonnegative Walsh coefficients, and neither strong-coupling obstruction is promoted to the original critically dominated cubic setting. The prescribed four smooth profiles, thermal window, cooling path, full-response order, and existing compensated bound retain their original status.

### Integration-review provenance

This appendix certifies correspondence and the correctness of the integration's added framing and pointer. It is not a claim that this reviewer independently developed or re-proved the cycle/Walsh result. The research lead's separate complete cycle proof review remains authoritative and unchanged. The original structural proof review remains the proof audit for the S-section.

Reviewer-only child `/root/finite_audit/source_sign_review/exact_k4_check` supplied a separate mechanical correspondence check and did not author the canonical transfer. Lacia read its complete new temporary script, `/tmp/lacia-canonical-correspondence-review.py`, SHA256 `6bd87bff4d7b95d57edaf77b4cca2e0a901823388f4a727f7e7241afd3d0d396`. Its recorded command, run from `/tmp`, was:

```text
uv run --no-project python /tmp/lacia-canonical-correspondence-review.py
```

The script used Python 3.14.6 and only the standard library, exited with status zero, and passed every correspondence, label, reference, link, and frozen-hash assertion. A separate read-only standard-library check verified the structural footer reversal and the original review's byte length and hash. No proof verifier, exact mathematical calculation, or finite scan was rerun for this integration audit.

Only this appendix was written by the integration reviewer. No source, canonical file, navigation file, cycle review, or commit was edited. The canonical snapshot's final statement that correspondence review was pending is resolved by this PASS appendix for the exact frozen snapshot identified above.

### Final metadata confirmation

On 2026-10-08, a narrow readback of the canonical footer confirms that it now records the completed correspondence PASS and links correctly to `#scoped-canonical-integration-audit` in this review. The final canonical SHA256 is `2b912e2f893ee9f72f79c2b17e2befe83b69d7fcea38d1258d419faeb0b57fce`. This closes the pending-review metadata recorded in the earlier frozen snapshot.

The complete preceding review and integration appendix remain verbatim: their 18,033-byte prefix retains SHA256 `4a1f808c812fa59c3660be5a189a87338ecf2cf0302fd64e12a0c6f97ff6a45a`. The research lead's cycle review remains unchanged at SHA256 `80c7ac70decac9c055f7f7f738565f6ecb0188071d51deab470afe54d9f9494b`. No proof was reread and no correspondence script was rerun for this footer-only confirmation; only this final metadata note was appended.
