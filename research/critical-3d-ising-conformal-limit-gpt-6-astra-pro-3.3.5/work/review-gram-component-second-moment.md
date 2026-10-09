# Complete independent review of development 41

2026-10-09 UTC. Ising 3.3.5. Reviewer: /root/gram_pair_review40. This reviewer was not an author of development 41 and did not participate in the authors' candidate handchecks. The earlier development-40 review supplies prior verified input, not an additional development-41 vote.

**Verdict: PASS for the exact frozen main/source pair, including every unnumbered argument, under its finite-model assumptions and its explicit new CJN Theorem 1, k=2, input.** The proof pays the stated initial Gram-weighted second moments. No substantive correction of a frozen author file is required. This is one complete nonauthor development-41 review, separate from the earlier complete development-40 review. No positive-time posterior theorem or solution of the original scaling-limit problem follows.

Development 41 is excluded from natural publication 32; this review assigns no later natural publication number. The original three-dimensional non-Gaussian conformal full scaling-limit goal remains **OPEN**. Only this new scratch review and its plain companion batch41-independent-review-source.json are written.

## 1. Frozen identities and actual source intake

The reviewer freshly read the entire main, LF 1--386; author source, LF 1--239; and freeze, LF 1--69, without truncated output. The review covers HM1--HM15, all definitions, all unnumbered calculations, every boundary statement, attribution, and claimed nonresults.

| Frozen file | Bytes / LF | SHA256 | Git blob SHA1 |
| --- | ---: | --- | --- |
| batch41-gram-component-second-moment.md | 22820 / 386 | 235f38c338d7d2c5541ec207c3c319a1dca5421d1fc7835a31ff3f3a9e5db5fa | e49e6d0194262ef4b723a353cd68af2b90aeeeb9 |
| batch41-gram-component-second-moment.source.json | 14707 / 239 | b5efd0076ff2033831a485a96d06e528962142ce24ed05acaa397c1800123e69 | 5c8418491d030c6cc3090005dbc65766592d708f |
| batch41-gram-component-second-moment.freeze.json | 3639 / 69 | 5b64a86b9175a2b2e409994dcd15c2ea9b53720001cf3465ec72bde3fa4c499f | e8048eaa3e3f0e58d76d2cf6fce4b0c6cf9bd0e1 |

All three measured files have zero CR bytes. Their identities agree with the task and the freeze entries; the two JSON files parse as metadata. The source record's main identity agrees as well.

The unchanged development-40 main was fully read and independently reviewed in this reviewer's preceding task. [RP](root-pair-posterior-budget.md) was then fully read, LF 1--266, and its complete immutable body at commit 601aac3804579cd5739063b1ae66197deb2ac26f was personally fetched and exactly matched. For development 41 the reviewer remeasured those local bodies and the earlier review/source identities, finding the same hashes. This is explicit reuse of completed whole readings, not a claim of a fresh complete reread or a new remote RP fetch.

The reviewer freshly read [PM](posterior-martingale-budget.md), LF 842--857, to check provenance. Its CJN paragraph says that the earlier partial reading was not a premise of PM or PP. The present use of CJN is therefore correctly recorded as a new external premise. Neither a prior PM estimate nor an old review vote pays the new theorem.

The reviewer independently opened the official [CJN version 2 paper](https://arxiv.org/html/2207.12247v2), read its defining cumulant/model and Theorem 1 at rendered lines 41--70, and read Section 4 at 629--714 concerning repeated arguments. The [versioned abstract page](https://arxiv.org/abs/2207.12247v2) confirms authors, version date 7 March 2023, and DOI 10.1007/s00220-023-04693-x. Theorem 1 explicitly permits repeated pins in a finite zero-field pair ferromagnet. Only its negative-fourth-cumulant coupling monotonicity is adopted here. The complete combinatorial proof in Sections 2--3 was not independently reconstructed.

The HTML retrievals also displayed surrounding ranges 0--189 and 576--768. Those windows are not a whole-paper proof reading. An initial combined abstract retrieval returned only its header; a subsequent standalone opening supplied the complete metadata page. The author record's earlier truncated lookup and failed unversioned request remain author-reported provenance, not successful reviewer proof intake.

## 2. HM1--HM4: unchanged model, active block, and auxiliary sources

The source-active restriction agrees with the previously reviewed GM argument. Strictly positive-coupling components factor at zero field and under every real-field tilt. An \(F_i=0\) component contains no positive source weight. Its one-source cumulant channels vanish, and deletion of an original source-root component leaves its factor unchanged. Hence its rows of the deletion covariance and score difference vanish. A positive-weight root component cannot enter it. Zero-rate rows vanish after weighting.

It follows that \(q(C)=\operatorname{tr}\mathsf B_C\) on the fixed original \(I_{\rm src}\), without changing \(X,V,q\) or the actual observation law. The Schur vector \(f_i=\sqrt{q_i}F_i>0\) gives \(Af\le f\) and \(\rho\le1\). This norm bound does not cover unrelated source-free coordinates with arbitrarily large rates.

The second auxiliary source is fully paid. With the original \(q,F\) held fixed,
\[
 G(qF)\le Gw=F,\qquad 0\le qG(qF)\le qF\le w.
\]
The physical coefficients of \(X_1\) and \(X_2\) are respectively \(qF\) and \(qG(qF)\). On coordinates outside the active block the latter coefficients vanish by zero rates or source-free factorization, so the stated zero extension is consistent. Linearity through the nonnegative zero-field physical-source fourth-response kernel gives
\(0\le\mathfrak b_2\le\mathfrak b\le\mathfrak a\).
These are comparison observables; neither replaces the original source or variance. Each \(A^{(r)}\) has Hilbert--Schmidt operator norm at most \(\rho\), and a two-leg or repeated-leg action has norm at most \(\rho^2\).

The partitions, parity source, complete two-current union, retained repeated root, and \(Q_k\) normalization are exactly RP's. The notation \(\alpha_C\) only renames the old scalar \(a_C\). At zero field, the covariance deletion matrix is entrywise nonnegative, its diagonal is \(q_i\mathbf1_{\{i\in C\}}\), and no positive-semidefinite deletion order is assumed.

For an active root, the repeated diagonal gives \(\mathfrak a_{kkk}=2q_k^{3/2}F_k>0\), \(T_0>0\), \(V\ge F_k^2>0\), and \(g_k(C,D)\ge q_k^2>0\). HM3 normalizes precisely because the component expectation stays inside the squared norm. The no-active-root case is excluded from all normalized formulas and has a zero one-source tensor at every real field.

The weighted field convention \(h_i=\sqrt{q_i}z_i\) makes \(\nabla\log R_C=-d_C\). Multiplying RP8 by \(f_k\) yields
\[
 f_k E_{Q_k}[R_C^2(M_C-\|d_C\|^2)]
 =\sqrt{q_k}\sum_\ell q_\ell
   \operatorname{Cov}_h(X,\sigma_\ell)
   \operatorname{Cov}_h(\sigma_k,\sigma_\ell)
 =(C(z)r(z))_k.
\]
Thus HM4 has the correct factor. Its \(f_k,Q_k,q\) are fixed zero-field data during differentiation. The reuse of GM7 is accurate and does not count its old twice-field-derivative proof anew.

## 3. HM5: cross moment and mixed-term orientation

Let \(U_C=M_C\mathsf B_C+\mathsf B_C^2\). Direct multiplication gives
\[
 \langle U_C,U_D\rangle
 =M_CM_Dg
  +M_C\langle\mathsf B_C,\mathsf B_D^2\rangle
  +M_D\langle\mathsf B_C^2,\mathsf B_D\rangle
  +\langle\mathsf B_C^2,\mathsf B_D^2\rangle.
\]
This checks the \(M_C\mathcal K(D,C)\) orientation in the frozen HM5. Every entry product is nonnegative even though \(\mathsf B_C\) need not be positive semidefinite.

Under the original independent \(Q_k\otimes Q_k\), the expectation is \(\|E_{Q_k}U_C\|^2\). Multiplication by the original Gram density cancels \(g\), and GM7 cancels \(4f_k^2\), giving exactly
\[
 \frac{\|A^{(1)}\mathfrak a+\mathfrak b\|^2}{T_0}
 \le(\rho+1)^2\le4.
\]
Dropping the three nonnegative extra costs pays \(E_{\Pi_0}M_CM_D\). It gives no same-component second moment by itself. The cross-moment statement is HM5 in the frozen body; the earlier task shorthand does not change its label.

## 4. HM6: valid deletion comparison with repeated pins

The adopted CJN premise applies to the model in HM1: the Ursell function is the mixed derivative of the log moment generating function with occurrence labels, and the coupling derivative has the required sign at \(k=2\), including coincident physical pins.

For pins all outside \(C\), decrease every coupling touching \(C\) to zero while holding the original spin weights fixed. The outside marginal then is the induced-complement law. Integrating the monotonicity in the finitely many couplings proves \(D_C^{(4)}\ge0\). Finite partition continuity covers zero couplings. Adaptation need not be maintained along this comparison path: only the original nonnegative weights and the ferromagnetic coupling hypothesis enter this step.

For a pin in \(C\), its zero-extended complement observable is identically zero, so the complement cumulant vanishes by multilinearity. The old full-model fourth sign proves the desired nonnegativity. This separate case does not identify zero extension with an independent nonzero spin.

As an additional hand check of collisions,
\[
 \kappa_4(\sigma_a,\sigma_a,\sigma_b,\sigma_c)
 =-2G_{ab}G_{ac}.
\]
Thus the repeated-four-pin deletion comparison also follows directly from the old zero-field two-point domain comparison when those pins survive. Four copies of one deleted weighted spin instead give the full cumulant \(-2q_i^2\) and deletion difference \(2q_i^2\). The proof never uses Remark 1's zero-coupling-vanishing sentence for that case. No higher-order or positive-field monotonicity, broader-spin extension, or cited reduction lemma is needed.

## 5. HM7--HM8: complete fourth derivative on the component side

Write \(\phi=\log R_C\), \(H=e^{2\phi}\), \(L=M-\|d_C\|^2\), \(B=\mathsf B_C\), \(D=D_C^{(4)}\), and \(E=B^2\). At zero, \(\phi'=0\), \(\phi''=-B\), \(\phi^{(4)}=D\), \(d'_u=B_{u\cdot}\), and \(d'''_u=-D_{u\cdot\cdot\cdot}\). Spin flip makes \(H,L\) even and \(d_C\) odd. Consequently
\[
 H_{ab}=-2B_{ab},\quad
 H_{abcd}=2D_{abcd}+4(B_{ab}B_{cd}+B_{ac}B_{bd}+B_{ad}B_{bc}),
\]
\[
 L_{ab}=-2E_{ab},\quad
 L_{abcd}=2\sum_u
 (B_{ua}D_{ubcd}+B_{ub}D_{uacd}
  +B_{uc}D_{uabd}+B_{ud}D_{uabc}).
\]
These independently reproduce every term of HM7. The \(L^{(4)}\) coefficient counts the \(1+3\) and \(3+1\) assignments in differentiating the score square.

For labelled slots \(i,j,\ell,\ell\), the product derivative contains \(H^{(4)}L\), \(HL^{(4)}\), and all six \(H''L''\) assignments. The latter are exactly
\[
 4(B_{ij}E_{\ell\ell}+B_{\ell\ell}E_{ij}
       +2B_{i\ell}E_{j\ell}+2B_{j\ell}E_{i\ell}).
\]
The other two lines agree with the frozen expansion: the \(H^{(4)}L\) cross term is \(8MB_{i\ell}B_{j\ell}\), and the two repeated \(\ell\) terms in \(HL^{(4)}\) have their stated factor two. Every term is nonnegative by the two-case HM6 and entrywise \(B,E\ge0\).

Retaining \(4MB_{ij}B_{\ell\ell}\) and summing \(\ell\) therefore gives \(4M^2B_{ij}\), because \(\operatorname{tr}B=M\). This proves HM8. If all four labels coincide, the mixed product has coefficient \(6H''L''\), as the ordinary one-variable fourth derivative requires; the occurrence-label calculation already includes this case. There is no distinct-pin exception or hidden factorial. The original finite sum over possible component sets permits the derivative exchange with \(E_{Q_k}\).

## 6. HM9--HM10: sixth derivatives without an all-order premise

In the joint log generating function, \(\partial_\ell^2K+(\partial_\ell K)^2=q_\ell\) holds under every finite auxiliary tilt because \(s_\ell^2=q_\ell\). Give the four odd observables independent occurrence labels, even if their physical directions coincide. After four labelled derivatives, zero-field odd cumulants kill the \(0+4\), \(2+2\), and \(4+0\) assignments between the two first-derivative factors. The four \(1+3\) assignments and their four complements pair to give exactly the factor two and negative sign of HM9.

The two-auxiliary-derivative version gives
\[
 \mathfrak a_{m\ell\ell}=2f_\ell A_{m\ell},
 \qquad P_{km\ell\ell}=2A_{k\ell}A_{m\ell}.
\]
As a collision check, six copies of one weighted spin give \(16q_\ell^3\) from HM9. This is a finite hand differentiation check; no external sixth-cumulant sign or observation-strength series is used.

Tracing the four HM9 terms gives, respectively, \(\mathfrak b\) and the three observed-leg actions on \(\mathfrak a\). This proves the first line of HM10. In the pure-spin expression contracted with \(f_m\), three terms become \(\mathscr A\mathfrak b\), and the remaining contraction is
\(\sum_\ell(Af)_\ell P_{\ell kij}=\mathfrak b_{2,kij}\).
This proves the second line, including its coefficient. The second source is not replaced by a covariance trace.

The fixed-matching bound \(P_{kmij}\le2A_{km}A_{ij}\) follows from RP1 with the one-spin source and \(0\le\mathsf B_C(i,j)\le A_{ij}\). If \(A_{km}=0\), source-root factorization gives a zero channel without normalizing it. Every repeated-pin pattern is included. This is an old four-point component consequence, separate from the new CJN deletion-monotonicity premise.

## 7. HM11--HM12: all three derivative groups and constants

In \(\Gamma=\partial_i\partial_j\Delta(Cr)_k\), both factors are even. The \(0+4\) and \(4+0\) groups are therefore exactly
\[
 \Gamma^{(1)}=2A^{(1)}(\mathfrak b+\mathscr A\mathfrak a),
 \qquad
 \Gamma^{(2)}=2(\mathscr A\mathfrak b+\mathfrak b_2).
\]
Their norms are bounded by \(2\rho(1+3\rho)\|\mathfrak a\|\) and \(2(1+3\rho)\|\mathfrak a\|\). The six \(2+2\) assignments give the four terms of the manuscript's \(\Gamma^{(3)}\), with multiplicities \(1,1,2,2\).

Using the repeated fourth identities, its first term is exactly \(2\mathfrak b_2\), and its second is \(2(A^2)^{(1)}\mathfrak a\). For the third term the fixed matching \(P_{kmi\ell}\le2A_{km}A_{i\ell}\) gives \(4A^{(1)}A^{(2)}\mathfrak a\); the fourth gives \(4A^{(1)}A^{(3)}\mathfrak a\). Symmetry of the three observed slots justifies the index order and adds no factor.

All arrays in this comparison are entrywise nonnegative, so the entrywise upper bound also bounds the norm. Triangle inequalities give
\[
 \|\Gamma^{(3)}\|\le(2+10\rho^2)\|\mathfrak a\|.
\]
The complete sum is consequently
\[
 \|\Gamma\|
 \le[2\rho(1+3\rho)+2(1+3\rho)+2+10\rho^2]\|\mathfrak a\|
 =(4+8\rho+16\rho^2)\|\mathfrak a\|
 \le28\|\mathfrak a\|.
\]
Thus HM11--HM12 have all source terms and all constants. Each covariance factor acts on a tensor leg or on the explicitly dominated auxiliary source. No observation-count factor, unweighted trace, or positive-time generator closure is concealed.

## 8. HM13--HM14: exact same-component pairing

Differentiating HM4 and applying HM8 gives
\[
 \Gamma_k\ge4f_kE_{Q_k}[M_C^2\mathsf B_C]
 =2\mathfrak c_{2,k}
\]
entrywise. The original Gram measure and original pre-weighting independence give
\[
 E_{\Pi_0}M_C^2
 =\frac{\langle\mathfrak a,\mathfrak c_2\rangle}{T_0}
 \le\frac{\|\Gamma\|}{2\|\mathfrak a\|}
 \le2+4\rho+8\rho^2\le14.
\]
The first bound uses nonnegativity and Cauchy--Schwarz. It does not move a squared norm inside a component expectation. The nondegeneracy check in HM3 supplies every denominator, and the contraction uses the full sum over original roots.

Exchange of \(C,D\) gives the other same-component bound. Adding the two squares and twice HM5 yields
\[
 E_{\Pi_0}(M_C+M_D)^2
 \le2(2+4\rho+8\rho^2)+2(\rho+1)^2
 =6+12\rho+18\rho^2\le36.
\]
Hence the stated \(L^2\) norm bound \(6\) and tail \(36/L^2\) follow. These are uniform finite-model initial moments under HM1, with no claim of optimality, rootwise conditional bounds, an exponential moment, or an all-order recursion.

## 9. HM15, source attribution, and remaining scope

The full \(X,V,q\), one original spin sample, and one Gaussian observation record are retained. The actual and deleted densities have the common Lebesgue reference and the same output coordinates. Substitution of \(R_C=e^{-tM_C/2}p_{C,t}^0/p_t\) in the old RP pair identity reproduces the exponent \(e^{-t(M_C+M_D)}\) and denominator \(p_t^3\). There are two auxiliary components, not two independent posterior records. Source-free output factors are identical in all relevant densities and integrate to one without changing the actual experiment.

The positivity of \(\Pi_0\) supplies no sign assumption for the posterior Hessian/score contraction. This review uses no claimed explicit negative-kernel construction. HM13--HM14 do not bound the common density quotient, the Hessian/score contraction divided by \(g_k(C,D)\), or their cancellation at fixed positive \(t\). They do not justify an absolute-kernel substitution.

The new result is the initial second-moment payment with its explicit CJN fourth-order premise. The old dissipative initial slope is not counted again. No convergent observation-time Taylor series is assumed; finite field derivatives at zero have a different role. The manuscript supplies no infinite-spin or complete-observation component-law passage, original non-Gaussian amplitude, full scaling-limit uniqueness, or conformal covariance.

The authors /root and /root/complex_strip_author remain on the author side. The child's message-level partial check did not read the final package and supplies zero complete independent votes. Their reported activities, including failed or truncated lookups, were read as provenance; this reviewer does not claim to have reconstructed their sessions. Every source dependency is identified by its stated mathematical scope, with no priority assumption about other equal-status units.

## 10. Execution and handoff

The complete root AGENTS.md reading from the preceding review is reused after an exact identity recheck. AGENTS2.md was never read. Python was used only as uv run python for text, JSON, byte/LF/CR metadata and hashes. No mathematical program, enumeration, simulation, quadrature, symbolic/numerical checker, or old test was run.

The only writes are the two new batch41 independent-review files. No author freeze, earlier review, canonical file, other unit, or remote object is modified. This task performs no current-main or concurrent-writer audit and makes no statement that an old backend stopped or unpublished work was recovered. The companion source binds this review's exact final bytes; both final files must receive a complete readback before the identity handoff.
