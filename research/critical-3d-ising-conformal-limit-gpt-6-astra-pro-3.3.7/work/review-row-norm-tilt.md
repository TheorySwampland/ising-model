# Independent review of RT: vanishing interaction row norm and critical law separation

Unit **Ising 3.3.7**, batch **009**. Date **2026-10-09 UTC**.
Author reviewed: **root**. Reviewer: **iic_capacity009**.
Status: **PASS for RT1–RT18, with the dimensional and source restrictions stated below. No author revision is required.**

I did not participate in RT's candidate, derivation, writing, tail estimate, or distance calculation. Root assigned this review only after freezing the RT proof and handoff. My own IIC work includes a different four-dimensional scope comparison; root contributed that comparison. Neither that authorship relationship nor my completed independent RS review is counted as an independent check of RT. No result from either IC or RS is a premise of the proof assessed here.

The complete RT proof and handoff, complete LYS proof and handoff, complete frozen independent LYS review and its handoff, and the relevant complete SD Sections 2–3 were read. I independently reconstructed all RT calculations and the LYS comparison needed for its critical floor. No mathematical or scope defect requiring author revision has been found. The primary theorem and product assumptions were checked below. No numerical experiment or mathematical checker was executed during this review.

## 1. Exact input identities

Metadata verification at **2026-10-09T11:04:25.512418+00:00** agrees with /tmp/rt009-author-freeze.json:

| Artifact | Bytes | LF / CR | SHA-256 | Git blob SHA-1 |
|---|---:|---:|---|---|
| [RT proof](row-norm-tilt.md) | 16651 | 240 / 0 | b685ded532f69d02a9b114300545d1c6e4c6623bafb5ec7dd2e457c1b7575ff8 | c94aa427624abf243bc853e9954474190a1bfe13 |
| [RT handoff](../msg/row-norm-tilt.md) | 8044 | 59 / 0 | e098697d67e203715b16eba2757262180b6196b986e3dbd791120db59d56569a | 46198623d4c94ed6d35d8a9ce4d936c3a22d875a |
| [LYS proof](lee-yang-spectrum.md) | 24599 | 401 / 0 | 7d0954f9fe2e021f520ad8341ccb4cba5a1d8e2b0462c0d827043fa64c6279ee | 862e7464635531f23ac828e978795f93358b12d3 |
| [LYS handoff](../msg/lee-yang-spectrum.md) | 16952 | 201 / 0 | f4842277b9034a50da6c8ac6097e9ff71ffc326cffebec1fe9d0b2202619a22c | 9d58b5bf4d0d9fdf8612f1107c803e67d9a8e252 |
| [SD ancestor](scale-density.md) | 15092 | 358 / 0 | 09edb7eedf675c58345d5af7d7517c31c1c6c40858647bfaafeb15703f4b40d1 | b0354a4e162e9373efef280f10a35c5fbd24708a |

The first four objects were read in their entirety. SD was read from its opening through the complete Sections 2–3, including SD9–SD15; the incidental opening of Section 4 is not a newly adopted scale-selection input. The complete dimensional Gaussian comparison is proved anew in RT and is checked in Section 5 below. The metadata-only record is /tmp/iic009-rt-review-input-identities.json.

The RT author's recorded formatting repair occurred before the identified freeze. The reviewed proof has the corrected inline TeX delimiters and source equation numbers. No pre-freeze formatting issue is being described as a mathematical test failure.

## 2. The required LYS theorem was reconstructed independently

RT needs the fourth-deficit floor, the normalized product, and the bounded fixed-source passage. Its use does not require the sharpness claim over the abstract Lee–Yang class or the exploratory monotonicity search.

For a variance-one original positive-source variable \(X\), quadratic tilting by \(e^{sX^2/2}\) adds the pair coefficient \(s w_xw_y/v\). Its denominator uses the original variance. The diagonal is constant. All added pair couplings are nonnegative, so every finite tilted law is still a zero-field ferromagnetic Ising system. The weighted Lee–Yang theorem consequently applies at each \(s\); it is not an assumption that an arbitrary family of probability measures is closed under quadratic tilting.

At a fixed tilt, the normalized product is
\[
 E_s e^{zX/\sqrt{V_s}}
 =e^{g_sz^2/2}\prod_j(1+p_{j,s}z^2/2),
 \qquad g_s+\sum_jp_{j,s}=1,\quad g_s\ge0,\ p_{j,s}>0.
\]
Its logarithmic fourth and sixth coefficients give
\[
 D_s=3P_{2,s},\qquad \kappa_{6,s}/V_s^3=30P_{3,s}.
\]
Cauchy–Schwarz with \(\sum p_j\le1\), and the bound \(p_j\le\sqrt{P_2}\), give \(P_2^2\le P_3\le P_2^{3/2}\), including any Gaussian mass. The bounded nonconstant source cannot be Gaussian, so \(D_s>0\). There is no differentiation of a labeled zero.

Direct differentiation of normalized tilted moments gives
\[
 V_s'=V_s^2(1-D_s/2),\qquad
 \kappa_{4,s}'=\tfrac12\kappa_{6,s}+4V_s\kappa_{4,s},
\]
\[
 D_s'=V_s(2D_s+D_s^2-15P_{3,s}).
\]
With \(r_s=\sqrt{D_s/3}\), \(\alpha_s=1/V_s\),
\[
 b(r)=1-\tfrac52r+\tfrac32r^2,\quad
 c(r)=1-\tfrac32r^2,
\]
these imply \(\alpha_s'=-c(r_s)\), \(\alpha_s\ge1-s\), and \(r_s'\ge r_sb(r_s)/\alpha_s\). Below \(r=2/3\) the last derivative is strictly positive. A connected time interval below that value cannot start from a later downward crossing of it. This proves the barrier \(D_s\ge4/3\) once that value has been reached.

For completeness, the nontrivial quotient calculation in LYS19–LYS20 was independently expanded. Before a crossing, fix \(T\le1\), put \(\tau=T-s\) and \(r'=rb/\alpha+u\) with \(u\ge0\). Since \(b-rb'=c\),
\[
 \frac{d}{ds}\frac{\alpha r}{\alpha-b(r)\tau}
 =\frac{\alpha[\alpha-c(r)\tau]}{[\alpha-b(r)\tau]^2}\,u\ge0.
\]
The denominator is positive because \(\alpha\ge1-s\ge\tau\) and \(b<1\); at the terminal time it is \(\alpha_T>0\). All terms without \(u\) cancel. The endpoint values give \(r_T\ge r_0/[1-Tb(r_0)]\). If a crossing occurs instead, the barrier dominates this comparison because \(r_0/[1-b(r_0)]=2/(5-3r_0)\le2/3\). Thus, at \(T=1\),
\[
 D_1\ge
 \min\!\left\{\frac43,\frac{12}{(5-\sqrt{3D_0})^2}\right\}
 \ge\frac{12}{25}.
\]
This proves precisely the LYS input needed by RT. The abstract extremizer is unnecessary for RT's lower bound.

At fixed \(N\), the Gaussian source has a deterministic summable tail, and its variance is bounded below by a positive diagonal contribution. Finite sources in increasing free volumes converge first; the source support then increases at that fixed \(N\). The normalized spin sums remain uniformly bounded during this passage. On every fixed compact interval of tilt parameters, tilted exponentials and the differentiated moments therefore converge uniformly by elementary domination. Locally uniform complex MGFs preserve half-plane nonvanishing by Hurwitz, with value one at zero excluding the zero function. This proves the infinite-source use of the product and the floor. This passage is dimension-independent and works for the prescribed critical free state in both \(d=3\) and \(d=4\).

The separately assigned complete LYS review by radial_spatial009 initially froze at **2026-10-09T11:09:18.049668+00:00**. I then read both reviewer files completely, rather than treating its earlier progress message as a verdict. Its reviewer made the purely editorial corrections described below and issued a replacement freeze at **2026-10-09T11:13:07.531591+00:00**. I checked the entire two-file delta against the identified old bytes. The following final identities bind that corrected review; its accepted mathematical packet remains the exact LYS proof and handoff in Section 1:

| Dependency review | Bytes | LF / CR | SHA-256 | Git blob SHA-1 |
|---|---:|---:|---|---|
| [Complete LYS review](review-lee-yang-spectrum.md) | 27586 | 341 / 0 | 05496a822927a8c8bb6725309299155bc25c15f8a4add8700b5e13193577cd2d | e6015db9b71fa2b6e58c645a6cc8a69c2992aa7f |
| [LYS review handoff](../msg/review-lee-yang-spectrum.md) | 14875 | 136 / 0 | d3c265dbd7ffa9e495edb5f1164d5e1b91df128d38892a1370e1bbe81806b45e | 714fb71b2e5540a6c0338f310ef6899f59d5f2f3 |

The dependency verdict is PASS for LYS1–LYS31, with a nonblocking checker-comment clarification: the frozen finite-Ising checker correctly computes the deficit derivative, while one comment calls it the kurtosis derivative. Its reviewer inspected the complete source and saved run without executing the mathematics. I personally read the LYS proof, handoff and the complete review; I did not separately read or execute the LYS checker and do not claim that additional scope. The RT proof uses the analytic identities reconstructed above and none of the exploratory data.

The initial dependency review had a nonblocking typesetting omission in Section 3: the two terms in the displayed expansion of \(sS^2/(2v)\) lacked a **plus sign**. I informed its reviewer and root. At root's request, that reviewer restored the sign and clarified the original target label to the **two-current, four-physical-source connection probability**. The repaired square expansion is the constant diagonal term plus \(s\sum_{x<y}w_xw_y\sigma_x\sigma_y/v\), as the LYS author proof and coefficient statements already said. The new review handoff preserves the old identities and the exact correction history. These reviewer-only edits changed neither a theorem nor an author/checker object, and introduced no additional mathematical review vote or execution.

A metadata-only pass at **2026-10-09T11:10:48.920419+00:00** matched both RT author files, both LYS author prose files and the then-current dependency-review pair to their initial freezes. That historical record remains /tmp/iic009-rt-final-dependency-identities.json. The replacement review is identified by /tmp/ising337-review-ly009-freeze-v2.json. At **11:13:42.711252 UTC**, a separate metadata-only comparison matched the retained old bytes to their old hashes and the revised pair to its new hashes, and displayed the entire delta, which I read. That record is /tmp/iic009-rt-lys-editorial-diff.json. Thus the initial complete reading plus the complete checked editorial delta covers the exact new pair without rerunning unchanged mathematics. The dependency reviewer explicitly does not vote on RT; the present independent reconstruction supplies the RT vote.

## 3. Actual additional interaction and the all-real row limit

For each fixed real \(N\ge1\), \(M_N\) is bounded by \(W_N<\infty\), and \(v_N\ge\sum_xw_N(x)^2>0\). Hence the tilt density is finite and bounded above and below by positive constants depending on that fixed \(N\). Expanding its square gives, with each unordered pair counted once,
\[
 \frac{M_N^2}{2v_N}
 =\frac{\sum_xw_N(x)^2}{2v_N}
 +\sum_{\{x,y\}}\frac{w_N(x)w_N(y)}{v_N}\sigma_x\sigma_y.
\]
The pair coefficients have total sum at most \(W_N^2/(2v_N)<\infty\). The interaction expansion is consequently absolutely and uniformly convergent in the entire spin configuration.

Conditioning the tilted measure on the exterior of any finite set cancels all terms lying wholly outside. The remaining terms exactly change the finite DLR Hamiltonian by the displayed extra pairs meeting that set. This verifies an actual inhomogeneous ferromagnetic Ising interaction. No infinite total original Ising energy is being assigned a finite value, and no translation-invariant phase diagram is inferred for this added Gaussian-shaped interaction.

The supremum row sum is bounded by \(W_N/v_N\), since \(w_N(x)\le1\). To show its decay, fix a finite radius \(R\) and then let real \(N\ge R\). In the nonnegative covariance sum restrict \(x\in\Lambda_N\) and \(z\in\Lambda_R\). The two Gaussian weights have product at least \(e^{-5d/2}\). Thus
\[
 v_N\ge e^{-5d/2}|\Lambda_N|
              \sum_{z\in\Lambda_R}G_d(z).
\]
The elementary Gaussian-sum upper bound \(W_N\le(1+\sqrt{2\pi})^dN^d\), together with \(|\Lambda_N|\ge N^d\), gives a lower bound on \(v_N/W_N\) by a fixed positive constant times that finite-radius susceptibility. Taking a lower limit over all real \(N\), then \(R\to\infty\), proves RT4. Critical bubble divergence in \(d=3,4\) implies this susceptibility divergence because \(G_d\in[0,1]\).

No covariance exponent, regular variation, or rate is used. The constants in the bounded tilt at fixed \(N\) need not stay bounded as \(N\to\infty\); no step asserts that they do. The changed-law deficit floor holds after the fixed-\(N\) passages of Section 2, before taking the scale limit.

## 4. Uniform moments and the distance constants

The standardized canonical product immediately gives the Gaussian even-moment upper bound: the positive coefficients of each \(1+p_ju\) are bounded by those of \(e^{p_ju}\), and multiplication followed by increasing finite products preserves this relation. The Gaussian coefficient \(g\) completes the total mass to one. In particular both standardized laws \(P_N,Q_N\), and every nonnegative compact-source standardization below, satisfy
\[
 E|Y|^6\le15,\qquad E|Y|^8\le105.
\]
The argument also follows from the classical repeated-label Ising pairing bound. It is valid for the changed law by the fixed-source finite-Ising approximation, not by asserting the new interaction leaves the original moments unchanged.

For an arbitrary coupling \((U,V)\), factor \(U^4-V^4\). The \(L^2\) norm of each of the four cubic absolute-value terms is at most \(\sqrt{15}\). For the mixed terms this uses Hölder with the two marginal sixth moments; independence of \(U,V\) is not assumed. Cauchy–Schwarz consequently yields
\[
 |EU^4-EV^4|\le4\sqrt{15}\,\|U-V\|_2.
\]
Infimizing over couplings gives the \(W_2\) estimate.

For the total-variation convention in RT, a maximal coupling has disagreement probability exactly \(\|P-Q\|_{\rm TV}\). Cauchy–Schwarz on the disagreement event and
\[
 (U^4-V^4)^2\le2U^8+2V^8
\]
give
\[
 |EU^4-EV^4|\le\sqrt{420}\sqrt{\|P-Q\|_{\rm TV}}.
\]
There is no missing factor two from an \(L^1\)-rather-than-supremum convention. If \(D_N\to0\), the difference of fourth moments has lower limit at least \(12/25\). The constants therefore are exactly
\[
 \frac{12/25}{4\sqrt{15}}=\frac3{25\sqrt{15}},
 \qquad
 \frac{(12/25)^2}{420}=\frac{12}{21875}.
\]
The sixth and eighth moment bounds are the necessary uniform integrability here. A fourth-moment difference without them would not justify the TV conclusion.

Both scalar laws are standardized by their own actual variance, as stated. Their standardized fourth deficits are invariant under deterministic nonzero rescaling, so this distinction is not produced merely by a change in the variance unit. No lower TV bound for local spin cylinders or for the full configuration measures is inferred from these two differently normalized scalar pushforwards.

## 5. The full Gaussian tail and ADC's compact-source theorem

The spectral argument is exact. The covariance kernel has a finite positive spectral measure, and the Gaussian weights are absolutely summable. Poisson summation gives
\[
 \widehat w_N(k)=(\sqrt{2\pi}N)^d
    \sum_{m\in\mathbb Z^d}e^{-N^2|k+2\pi m|^2/2}>0.
\]
For every real \(\lambda\ge1\), comparing terms gives \(\widehat w_{\lambda N}\le\lambda^d\widehat w_N\). Squaring and integrating against the positive spectral measure proves \(v_{\lambda N}\le\lambda^{2d}v_N\). This uses positive definiteness; it does not assume a spectral density or a power law.

Let \(f_K=e^{-|\cdot|^2/2}\eta_K\) with the compact smooth cutoff specified in RT. Its omitted part is nonnegative and satisfies
\[
 0\le w_N(x)-f_K(x/N)
 \le e^{-K^2/4}w_{\sqrt2 N}(x).
\]
Indeed any omitted point is outside the inner cube, hence has Euclidean norm at least \(KN\). Nonnegative covariance entries bound the tail variance by the variance of this pointwise majorant. Applying the spectral comparison gives the uniform estimate
\[
 \frac{\|M_N-M_{N,K}\|_2}{\sqrt{v_N}}
 \le2^{d/2}e^{-K^2/4}=:\varepsilon_{K,d}.
\]
All real \(N\ge1\) are included.

The normalization of the truncated source requires a separate step, correctly included in RT. Both source variances are positive. The reverse triangle inequality for their \(L^2\) norms yields
\[
 \left\|\frac{M_N}{\sqrt{v_N}}-
          \frac{M_{N,K}}{\sqrt{v_{N,K}}}\right\|_2
 \le2\varepsilon_{K,d}.
\]
This is valid even when the numerical error bound exceeds one; no hidden small-tail assumption is needed for positivity of the denominator. The already established sixth-moment estimate then gives
\[
 |D_N-D_{N,K}|\le8\sqrt{15}\,\varepsilon_{K,d}.
\]

In dimension four, ADC defines its test variable with the box variance
\[
 \Sigma_N=E\left(\sum_{\Lambda_N}\sigma_x\right)^2,\qquad
 T_{f,N}=\Sigma_N^{-1/2}\sum_x f(x/N)\sigma_x.
\]
This matches RT17–RT18 exactly. For fixed \(K\ge1\), the cutoff equals one on \([-1,1]^4\), and its Gaussian factor is at least \(e^{-d/2}\) there. Nonnegative correlations therefore give \(v_{N,K}\ge e^{-d}\Sigma_N\).

I read the complete ADC Proposition 1.4 and its Section 6.3 proof. At the fixed compact \(f_K\), equations (6.45) with \(n=2\) and (6.48) directly imply
\[
 |\kappa_4(M_{N,K})|/\Sigma_N^2\to0.
\]
One need not differentiate a modulus estimate to obtain this: the source explicitly proves the fourth-moment estimate. At \(\beta_c(4)\), its correlation-length restriction is unlimited. The model is the original unit nearest-neighbor infinite critical state. Its critical uniqueness, already matched to ADCS in the immediately preceding RS review, removes any free/plus state ambiguity in using that original Ising theorem.

Division by the lower variance bound gives \(D_{N,K}\to0\) for every fixed \(K\), along integer \(N\to\infty\) as claimed. The tail comparison then bounds the full Gaussian deficit's upper limit by \(8\sqrt{15}\varepsilon_{K,4}\). Sending \(K\to\infty\) proves RT18's full-source consequence. The correct order is compact cutoff fixed, scale limit, then removal of the cutoff. No bound uniform in a growing compact support is attributed to ADC.

An integer sequence is sufficient for the asserted counterexample to a general critical row-norm stability principle. This review does not silently upgrade the stated four-dimensional separation to all real scales. RT4–RT5 and the tail estimates themselves already hold for all real scales.

## 6. Primary sources, exact versions and reading boundaries

**Newman.** C. M. Newman, *Inequalities for Ising Models and Field Theories which Obey the Lee–Yang Theorem*, CMP 41 (1975), 1–9:
<https://fig.if.usp.br/~marchett/rg/inequalities-ising-models-field-theories-which-obey-lee-yang-theorem_newman.pdf>.
The actual ten-page PDF extraction was freshly read through Section 2, Theorem 7: the finite weighted theorem, growth class, Proposition 2 and its factorization proof, and the cumulant and moment consequences. Tool record turn324view0, renderer lines 17–182. The normalized \(g,p_j\) convention and all coefficients used here were recalculated. The general Lee–Yang theorem is imported as the published theorem cited there; no new proof of it is claimed.

**ADC.** Aizenman–Duminil-Copin, *Marginal triviality of the scaling limits of critical 4D Ising and \(\phi^4_4\) models*, arXiv:1912.07973v4, 17 June 2021:
<https://arxiv.org/html/1912.07973v4>.
Fresh RT-review scope: normalizations (1.14)–(1.15); actual Ising and correlation-length definitions (1.16)–(1.19); complete Proposition 1.4; complete Section 6.3, equations (6.44)–(6.58), through its conclusion. Records turn323view0, turn325view0–1, turn326view0–1 and turn327view0–1; the main proof range is 1215–1286. The first Section 6.3 response ended during term (2), and the continuation recovered its entire end before a complete-read claim was made. Its preceding multiscale theorems are published inputs, not newly re-proved in this review. ADC's Appendix A.2 was separately read for IC and is not the premise for RT's four-dimensional Gaussianity.

**CJN.** Camia–Jiang–Newman, *Ising model with Curie–Weiss perturbation*, arXiv:2111.05146v2, 12 April 2022:
<https://arxiv.org/html/2111.05146v2>.
Fresh reading covered the actual definitions, (6)–(14), the full Theorem 1 statement and Remarks 1–3, including the infinite-state block version. Records turn323view1, turn325view2, turn326view2 and turn327view2; relevant renderer range 60–132. They support the RT attribution of the qualitative critical-tilt phenomenon. The later density-classification proof is not imported for RT and was not newly read in full. No general literature-priority conclusion follows from this scope.

**DCP.** Duminil-Copin–Panis, *New lower bounds for the (near) critical Ising and \(\varphi^4\) models' two-point functions*, arXiv:2404.05700v2:
<https://arxiv.org/html/2404.05700v2>.
During this same branch's preceding IC research I already read the model definitions and the complete Theorem 1.8 proof and Remark 1.9 at the specified version. That checked bubble-divergence input is reused here; it was not needlessly re-read as though a new hypothesis had arisen. Only divergence of \(\sum G_d^2\) in \(d=3,4\) is used. The source's preceding lower-bound theorem remains an established paper input, not a new proof claimed by this branch.

**Frozen RT bibliography erratum.** RT Section 6 writes the second author's initial as “C. Panis.” The correct name is **Romain Panis**, hence **R. Panis**. After the batch auditor raised the discrepancy and root relayed it, I freshly checked the fixed v2 source header on 2026-10-09, retrieval turn329view0, renderer lines 33–36. This targeted new check resolves the new bibliographic question; it does not claim another full proof reading. The exact arXiv source and adopted theorem never changed. Root preserves the author bytes and records the erratum in the batch synthesis; this review records the same correction.

The SD source and reading range are bound in Section 1. Its separate scale-selection and dynamical-response results are not RT premises. The root guide and own ENTRY, input/problem and input/README had been read fully at branch intake. AGENTS2 was not read. No other unit was read for RT, and no other unit or author artifact was modified.

## 7. Scope, failures and final disposition

There is no RT numerical checker, and no numerical experiment is needed to verify these analytic inequalities. This review did not execute the LYS exploratory program, LYS exact checker, any older checker, or a new mathematical test. Metadata hashing is recorded separately and does not count as independent mathematical evidence.

No mathematical author correction has been requested. The frozen bibliography's initial is corrected by the explicit erratum in Section 6, without changing the author-file identity. The main proof already handles the potentially invalid shortcuts: finite covariance powers are not inserted into the row limit; full Gaussian tails are not silently called compact support; moment differences are not converted to TV without uniform integrability; and the tilted floor is not returned to the original law.

The unconditional four-dimensional result is a sequence of actual additional ferromagnetic interactions with vanishing supremum row sum and standardized collective-coordinate laws that stay a definite distance apart. The older CJN qualitative phenomenon is credited, while the present Gaussian-source row estimate and explicit distance bounds are identified as this corollary's delivery. The contrast concerns normalized macroscopic laws, and is compatible with local convergence of spin observables.

In the original three-dimensional model, the row estimate and the changed-law floor are unconditional. Its original deficit tending to zero is **not** established, so the displayed separation remains conditional in dimension three. Nothing here proves an original positive deficit, a fixed pure-power normalization, convergence along all real meshes, all signed Schwartz mixed moments, OS/clustering, smooth off-diagonal kernels or Möbius covariance.

The calculation places a precise limit on what a bare small interaction row norm can justify. It does not invalidate the independent RS comparison, which uses explicit short-route geometry and a compensated temperature shift. A theorem specific to that geometry and the relevant growing-source thermal window still requires its own evidence.

**Final disposition: PASS for RT1–RT18 at the exact author identities in Section 1.** The completed, editorially corrected LYS dependency review is bound in Section 2. Its retained checker-comment clarification and the RT bibliography erratum in Section 6 do not affect an adopted formula or theorem. No RT mathematical proof correction or further mathematical computation is required.

Only this review, its assigned [handoff](../msg/review-row-norm-tilt.md), and metadata records in /tmp were written for this RT review. All author files, other reviewer files, concurrent branch work, old unit files and other units remain untouched. No git or forum action was taken.
