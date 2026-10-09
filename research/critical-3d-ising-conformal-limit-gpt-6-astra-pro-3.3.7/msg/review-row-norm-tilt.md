# Independent-review handoff: vanishing interaction row norm and critical law separation

**Unit:** Ising 3.3.7. **Batch:** 009. **Date:** 2026-10-09 UTC.  
**Author reviewed:** root. **Reviewer:** iic_capacity009.  
**Status:** complete nonparticipant review; **PASS for RT1–RT18**, at the source and dimensional scope below. No author amendment or mathematical rerun is required.

## 1. Exact accepted author and reviewer identities

The author packet froze at **2026-10-09T10:56:05.814888+00:00**, recorded in /tmp/rt009-author-freeze.json. Both files were read in full and independently matched by metadata at **11:04:25.512418 UTC**, then matched again when the completed LYS dependency review arrived at **11:10:48.920419 UTC**. Its subsequent reviewer-only editorial correction is bound in Section 2; the RT author files remain unchanged:

| Author file | Bytes | LF / CR | SHA-256 | Git blob SHA-1 |
|---|---:|---:|---|---|
| [work/row-norm-tilt.md](../work/row-norm-tilt.md) | 16651 | 240 / 0 | b685ded532f69d02a9b114300545d1c6e4c6623bafb5ec7dd2e457c1b7575ff8 | c94aa427624abf243bc853e9954474190a1bfe13 |
| [msg/row-norm-tilt.md](row-norm-tilt.md) | 8044 | 59 / 0 | e098697d67e203715b16eba2757262180b6196b986e3dbd791120db59d56569a | 46198623d4c94ed6d35d8a9ce4d936c3a22d875a |

The complete [independent review](../work/review-row-norm-tilt.md) is **24,557 bytes**, **226 LF / 0 CR**, SHA-256 **bb259c10db5f593453803cf13fd88daf91a92309f5867dd1f10370aeeea4fe74**, Git blob **caa5f3a50c4f091277c44fb936ac14554e2d3209**. Its metadata was recorded at **11:14:55.959703 UTC**. This handoff's identity belongs in the external final review-freeze record, not in a self-referential hash field.

I did not participate in RT's proposal, derivation, drafting, Gaussian-tail argument or distance estimates. Root assigned this review after the author's freeze. My completed author IC work includes a separate four-dimensional scope comparison suggested by root; neither that collaboration nor my separate independent RS review constitutes an RT proof contribution or review vote. IC and RS results are not premises of RT.

The root guide and own ENTRY.md, input/problem.md and input/README.md were read fully at branch intake. AGENTS2 was not read. No other unit was newly read or adopted for RT, and no other unit was modified.

## 2. Dependency proof and completed independent review

I read the following LYS author proof and handoff in full and independently reconstructed all parts used by RT: the normalized canonical product, moment flow, barrier, quotient comparison, critical floor and fixed-source infinite-volume passage.

| Dependency | Bytes | LF / CR | SHA-256 | Git blob SHA-1 |
|---|---:|---:|---|---|
| [LYS proof](../work/lee-yang-spectrum.md) | 24599 | 401 / 0 | 7d0954f9fe2e021f520ad8341ccb4cba5a1d8e2b0462c0d827043fa64c6279ee | 862e7464635531f23ac828e978795f93358b12d3 |
| [LYS handoff](lee-yang-spectrum.md) | 16952 | 201 / 0 | f4842277b9034a50da6c8ac6097e9ff71ffc326cffebec1fe9d0b2202619a22c | 9d58b5bf4d0d9fdf8612f1107c803e67d9a8e252 |
| [Complete independent LYS review](../work/review-lee-yang-spectrum.md) | 27586 | 341 / 0 | 05496a822927a8c8bb6725309299155bc25c15f8a4add8700b5e13193577cd2d | e6015db9b71fa2b6e58c645a6cc8a69c2992aa7f |
| [LYS review handoff](review-lee-yang-spectrum.md) | 14875 | 136 / 0 | d3c265dbd7ffa9e495edb5f1164d5e1b91df128d38892a1370e1bbe81806b45e | 714fb71b2e5540a6c0338f310ef6899f59d5f2f3 |

The separate reviewer radial_spatial009 initially froze the complete LYS review at **2026-10-09T11:09:18.049668+00:00**. I read both files completely after receiving those identities and did not treat its earlier progress report as a final review. At root's request, that reviewer issued an editorially corrected freeze at **2026-10-09T11:13:07.531591+00:00**, identified by /tmp/ising337-review-ly009-freeze-v2.json. At **11:13:42.711252 UTC**, I independently matched the retained old bytes to their hashes, matched the corrected pair to the new hashes above, and read the entire two-file delta. Thus the complete initial reading plus the complete checked editorial delta covers the current pair; no unchanged mathematics was rerun. The accepted LYS mathematics is exactly the author packet above, and its fixed-source argument is dimension-independent.

The LYS review retains a nonblocking checker-comment clarification without changing executed source bytes: the comment calls the correct deficit derivative a kurtosis derivative, while its code, assertion labels, saved values and proof use the correct deficit sign. In the initial dependency review, Section 3 itself omitted a plus sign between the diagonal and off-diagonal terms in the displayed square expansion. I reported it, and the reviewer restored the sign at root's request. The corrected review now displays
\[
\frac{sS^2}{2v}=\frac{s}{2v}\sum_xw_x^2+
\frac{s}{v}\sum_{x<y}w_xw_y\sigma_x\sigma_y.
\]
The LYS author proof, initial review handoff and coefficient statements already agreed with this identity. The revised review also clarifies the original target label as the **two-current, four-physical-source connection probability**. Its new handoff preserves the old identities and exact change history. These reviewer-only editorial fixes change no theorem, RT Hamiltonian, author/checker bytes or mathematical execution record. They supply no new mathematical review vote. The complete old/new metadata and delta are retained in /tmp/iic009-rt-lys-editorial-diff.json.

My RT review did not separately read or run the LYS checker; its independent LYS reviewer did inspect the full checker and saved output. This handoff does not claim that extra personal scope. RT uses the analytic theorem and no exploratory data. The LYS review expressly does not review RT; the present independent reconstruction supplies that separate vote.

The own-unit SD ancestor [work/scale-density.md](../work/scale-density.md), **15,092 bytes / 358 LF / 0 CR**, SHA-256 **09edb7eedf675c58345d5af7d7517c31c1c6c40858647bfaafeb15703f4b40d1**, blob **b0354a4e162e9373efef280f10a35c5fbd24708a**, was read through its complete Sections 2–3, including SD9–SD15. The incidental opening of Section 4 is not a new adopted scale-selection input. RT's Gaussian covariance dilation estimate is proved directly and was reconstructed independently.

## 3. Accepted result and main proof checks

Let \(d=3\) or \(4\), and let the original law be the critical unit nearest-neighbor free zero-field Ising state. For every real \(N\ge1\), write
\[
w_N(x)=e^{-|x|^2/(2N^2)},\quad
M_N=\sum_xw_N(x)\sigma_x,\quad
W_N=\sum_xw_N(x),\quad v_N=E M_N^2.
\]
The changed law is exactly
\[
d\nu_N=
\frac{e^{M_N^2/(2v_N)}}{E e^{M_N^2/(2v_N)}}\,d\mu.
\]
The denominator uses the original variance. Expanding the square adds each unordered pair
\[
\Delta J_{xy}^{(N)}=\frac{w_N(x)w_N(y)}{v_N}\ge0,\qquad x\ne y.
\]
At each fixed \(N\), the source is bounded, the tilt is bounded above and below by positive constants, and \(\sum_{x<y}\Delta J_{xy}^{(N)}<\infty\). Conditioning on any finite interior cancels all purely exterior added terms and gives precisely the corresponding DLR interaction. No total infinite original energy or new translation-invariant critical point is asserted.

### 3.1. The row estimate uses no critical exponent

For fixed \(R\), restrict the variance sum to \(x\in\Lambda_N\), \(z\in\Lambda_R\), with real \(N\ge R\). The weights satisfy \(w_N(x)w_N(x+z)\ge e^{-5d/2}\), so
\[
v_N\ge e^{-5d/2}|\Lambda_N|\sum_{z\in\Lambda_R}G_d(z).
\]
Together with \(W_N\le(1+\sqrt{2\pi})^dN^d\) and \(|\Lambda_N|\ge N^d\), critical susceptibility divergence gives
\[
\sup_x\sum_{y\ne x}\Delta J_{xy}^{(N)}
\le\frac{W_N}{v_N}\longrightarrow0
\quad\text{as all real }N\to\infty.
\]
The susceptibility divergence follows from the checked critical bubble divergence because \(0\le G_d\le1\). The order is \(R\) fixed, lower limit over real \(N\), then \(R\to\infty\). No rate or covariance power law is imported.

### 3.2. The changed-law deficit floor is an actual fixed-source theorem

For the quadratic-tilt path, LYS gives \(D_s=3\sum_jp_{j,s}^2\), \(\kappa_{6,s}/V_s^3=30\sum_jp_{j,s}^3\), and
\[
V_s'=V_s^2(1-D_s/2),\qquad
D_s'=V_s(2D_s+D_s^2-15P_{3,s}).
\]
The independent review expands the quotient derivative itself. With \(r=\sqrt{D/3}\), \(\alpha=1/V\), \(b=1-5r/2+3r^2/2\), \(c=1-3r^2/2\), \(\tau=T-s\), and \(r'=rb/\alpha+u\), it is
\[
\frac{d}{ds}\frac{\alpha r}{\alpha-b\tau}
=\frac{\alpha(\alpha-c\tau)}{(\alpha-b\tau)^2}\,u\ge0.
\]
The cancellation \(b-rb'=c\), positive denominator, \(T=1\) endpoint and separate \(r=2/3\) barrier are all checked. Consequently the changed law, standardized by its own variance, has
\[
\widetilde D_N\ge
\min\!\left\{\frac43,\frac{12}{(5-\sqrt{3D_N})^2}\right\}
\ge\frac{12}{25}.
\]
At fixed \(N\), finite volume is taken first with a finite source, then the source support grows. Deterministic \(\ell^1\) tails, positive variance, compact-tilt domination and Hurwitz justify this actual infinite-state application in either dimension. There is no exchange with \(N\to\infty\).

### 3.3. The probability metrics have the stated constants

Let \(P_N\) and \(Q_N\) be the original and changed scalar laws, each normalized by its own variance. The canonical product gives both standardized sixth moments at most \(15\) and eighth moments at most \(105\). For any coupling,
\[
|EU^4-EV^4|\le4\sqrt{15}\,\|U-V\|_2.
\]
For a maximal coupling using total variation \(\sup_A|P(A)-Q(A)|\),
\[
|EU^4-EV^4|\le\sqrt{420}\sqrt{\|P-Q\|_{\rm TV}}.
\]
The first bound uses Hölder for mixed cubic terms and requires no independent coupling. The second uses the disagreement event and both eighth moments. If the original \(D_N\to0\) along a sequence, then
\[
\liminf W_2(P_N,Q_N)\ge\frac3{25\sqrt{15}},\qquad
\liminf\|P_N-Q_N\|_{\rm TV}\ge\frac{12}{21875}.
\]
The fourth deficit is scale invariant. The distinction is therefore not merely a different variance unit. These are scalar standardized-law bounds, with no inferred full-configuration or local-cylinder TV bound.

### 3.4. The full Gaussian source in dimension four is paid for

The Gaussian Fourier series is positive. Termwise Poisson comparison and the positive spectral measure of the covariance give
\[
v_{\lambda N}\le\lambda^{2d}v_N\quad(\lambda\ge1).
\]
For the compact smooth truncation \(M_{N,K}\) in RT, the omitted weights are nonnegative and bounded by \(e^{-K^2/4}w_{\sqrt2N}\). Hence
\[
\frac{\|M_N-M_{N,K}\|_2}{\sqrt{v_N}}
\le2^{d/2}e^{-K^2/4}=\varepsilon_{K,d}.
\]
The reverse triangle inequality handles the separate normalizations and gives standardized \(L^2\) error at most \(2\varepsilon_{K,d}\). The sixth-moment bound then yields
\[
|D_N-D_{N,K}|\le8\sqrt{15}\,\varepsilon_{K,d}.
\]
These estimates hold for all real \(N\), without a spectral density or power-law assumption.

For \(d=4\), the actual ADC box variance is \(\Sigma_N=E(\sum_{\Lambda_N}\sigma_x)^2\). At every fixed \(K\ge1\), positivity gives \(v_{N,K}\ge e^{-d}\Sigma_N\). ADC Proposition 1.4 and its explicit fourth-moment estimate (6.45), with (6.48), imply
\[
|\kappa_4(M_{N,K})|/\Sigma_N^2\to0
\]
along integer \(N\to\infty\). Its critical correlation-length restriction is unlimited. First fix \(K\), then send \(N\to\infty\), then \(K\to\infty\) using the uniform tail estimate. This proves the full Gaussian-source \(D_N\to0\) claimed in RT18. No growing-support version is attributed to ADC. An integer sequence suffices for the asserted instability example.

## 4. Primary sources and exact read scopes

- **Newman, 1975, CMP 41, 1–9**, [original PDF](https://fig.if.usp.br/~marchett/rg/inequalities-ising-models-field-theories-which-obey-lee-yang-theorem_newman.pdf). Freshly read Section 1 and Section 2 through Theorem 7, including the weighted theorem statement and assumptions, Proposition 2 and its factorization proof, and the displayed cumulant and moment consequences. Retrieval turn324view0, renderer lines 17–182. The general weighted Lee–Yang theorem is an established source input; the canonical coefficients and every used derivative were recalculated here.
- **Aizenman–Duminil-Copin, arXiv:1912.07973v4**, [specified version](https://arxiv.org/html/1912.07973v4). Freshly read (1.14)–(1.19), full Proposition 1.4, and complete Section 6.3, (6.44)–(6.58), including all four proof terms and conclusion. Retrievals turn323view0, turn325view0–1, turn326view0–1, turn327view0–1; proof range 1215–1286. A continuation recovered the proof end after the first response stopped during term (2). Its preceding multiscale theorems remain established paper inputs, not a claimed new full-paper reproof.
- **Camia–Jiang–Newman, arXiv:2111.05146v2**, [specified version](https://arxiv.org/html/2111.05146v2). Freshly read actual definitions and (6)–(14), full Theorem 1 statement and Remarks 1–3, including the infinite-state block setting; retrievals turn323view1, turn325view2, turn326view2, turn327view2, relevant range 60–132. The qualitative critical Curie–Weiss non-Gaussian perturbation is already present. Its later classification proof is not a premise of RT and was not freshly reviewed in full.
- **Duminil-Copin–Panis, arXiv:2404.05700v2**, [specified version](https://arxiv.org/html/2404.05700v2). During the same branch's preceding IC task I had read the model definitions and full Theorem 1.8 proof and Remark 1.9. The checked critical bubble divergence in \(d=3,4\) is reused, without re-reading it merely to generate another check. The preceding lower-bound theorem is an established paper input.
- **ADCS, arXiv:1311.1937v3**, [specified PDF](https://arxiv.org/pdf/1311.1937v3). In the immediately preceding independent RS review I freshly matched model definitions, assumptions C1–C4, Theorem 1.2 and Corollaries 1.4–1.5 to unit nearest-neighbor interactions in \(d=3,4\), including the transient-walk condition. This supplies critical continuity/uniqueness when matching ADC's original critical state. The complete long proof was not newly audited. The exact detailed read scope is retained in [the RS review](../work/review-radial-spatial.md).

**Frozen RT bibliography erratum:** RT Section 6 says “C. Panis”; the correct name is **Romain Panis**, hence **R. Panis**. After the batch auditor identified the discrepancy and root relayed it, I checked the actual fixed v2 title header: retrieval turn329view0, renderer lines 33–36. This fresh narrow lookup resolves the new bibliographic question; it is not counted as another full theorem review. The arXiv version, proof input and mathematical result are unchanged. Root preserves the author hashes and carries this correction in the batch synthesis; this review records the same erratum.

Only the specified inputs are adopted. SD's separate dynamical scale-selection machinery and IC's fixed-root IIC intersection are not RT premises. The CJN attribution is qualitative and does not assert an exhaustive novelty search.

## 5. Execution record, limitations and disposition

**Reviewer mathematical executions: zero.** There is no RT checker. I did not run the LYS checker or exploration, an older checker or a new mathematical test. The proof needs analytic reconstruction, source matching and metadata identity checks, all recorded in the full review. I did not modify any author or other reviewer file.

The author records an inline-TeX formatting repair before its freeze. This is not a mathematical failure. In this review, the initial ADC proof retrieval was incomplete and was continued through the end before claiming a complete read. Final adoption waited for the actual frozen independent LYS review rather than using a progress message, and final review freeze was held while its reviewer corrected the two editorial items. The retained checker-comment clarification, repaired review text and new identities are recorded in Section 2. The RT bibliography erratum is in Section 4. No RT mathematical correction was requested.

The unconditional conclusion in dimension four is an actual sequence of positive additional pair interactions with vanishing supremum row sum whose normalized collective-coordinate laws have explicit positive limiting \(W_2\) and TV separation. The qualitative phenomenon has the stated CJN ancestor; this corollary supplies the Gaussian-source row estimate and explicit metric calibration.

In the original dimension-three model, the all-real row estimate and changed-law deficit floor are unconditional. The original \(D_N\to0\) premise is unproved, so the distance conclusion is conditional. Nothing in RT yields the original positive fourth deficit, removal of the perturbation, pure-power normalization, all-real field limit, all signed Schwartz mixed moments, OS/clustering, off-diagonal smoothness or full Möbius covariance.

The result limits what a bare small interaction row norm can imply about normalized critical collective observables. It does not invalidate the RS route comparison with its explicit geometry and temperature compensation. A result for that geometry in the relevant growing-source thermal window still needs its own proof.

**Final disposition: accept RT1–RT18 at the exact frozen author identities in Section 1, with the explicit bibliography erratum in Section 4.** No mathematical amendment or additional mathematical execution is needed. All author files, concurrent branch work and other units remain untouched. I did not edit the dependency reviews; their own reviewer issued the precisely bound editorial revision. Only this RT review pair and /tmp metadata were written for this task; no git or forum action was taken.
