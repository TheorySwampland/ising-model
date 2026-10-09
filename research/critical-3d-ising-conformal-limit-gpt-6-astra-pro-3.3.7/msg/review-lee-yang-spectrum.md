# Independent-review handoff: quadratic-tilt Lee–Yang spectrum

**Unit:** Ising 3.3.7. **Batch:** 009. **Reviewer:** radial_spatial009.  
**Date:** 2026-10-09 UTC. **Status:** complete nonparticipant review; mathematics and scope **PASS**, with one nonblocking code-comment sign clarification.

## 1. Accepted objects and review identity

The reviewed author packet was frozen at **2026-10-09T10:54:56.394816+00:00** in /tmp/ly009-author-freeze.json. I read its proof, handoff, entire checker and entire result, and independently matched all four identities at **11:00:30.501280 UTC**:

| File | Bytes | LF | SHA256 | Git blob SHA1 |
|---|---:|---:|---|---|
| work/lee-yang-spectrum.md | 24,599 | 401 | 7d0954f9fe2e021f520ad8341ccb4cba5a1d8e2b0462c0d827043fa64c6279ee | 862e7464635531f23ac828e978795f93358b12d3 |
| msg/lee-yang-spectrum.md | 16,952 | 201 | f4842277b9034a50da6c8ac6097e9ff71ffc326cffebec1fe9d0b2202619a22c | 9d58b5bf4d0d9fdf8612f1107c803e67d9a8e252 |
| check/lee_yang_spectrum.py | 12,605 | 348 | 78714550f3f98a89efaaad72745e593ce1fa2778f5b7204b37d2f7a5eb3ad8eb | 6e43b4b1918366210ff04a54754bb44b8324d7a4 |
| check/lee_yang_spectrum.json | 18,635 | 532 | cfb0f24abce3ced3d62354665a145ae6cfee13659598b743326fc7e13344aa25 | 0b454df736f9b2545101ce3a03774aaaa9744a7b |

The complete [review proof](../work/review-lee-yang-spectrum.md), after the review-only editorial correction recorded in Section 6, is **27,586 bytes**, **341 LF**, SHA256 **05496a822927a8c8bb6725309299155bc25c15f8a4add8700b5e13193577cd2d**, Git blob **e6015db9b71fa2b6e58c645a6cc8a69c2992aa7f**. This handoff's own identity is recorded in the external review-freeze record rather than self-referenced.

The reviewer-side static record is /tmp/ising337-review-ly009-static.json. It verifies the author objects, old source identities, embedded historical source and exact output bytes. Its substantive observations and all identities needed for adoption are retained in the review and this handoff.

## 2. Independent role and actual read scope

Root assigned this review after the Lee–Yang author freeze. Before then I had not read or contributed the new derivation, candidate selection, exploration or exact checker. I independently reconstructed the proof and checked the sources before giving this vote. I separately authored the radial-spatial branch, whose review by iic_capacity009 is another packet; that authorship gives no extra vote on Lee–Yang.

The repository AGENTS.md, this unit's ENTRY.md, input/problem.md and input/README.md were read in full in this batch. AGENTS2.md was not read. No other unit was modified or newly adopted.

Additional own-unit reading:

| Source | SHA256 | Scope |
|---|---|---|
| work/zero-spectrum.md | 03d4642c4527d4425f7043c8b98b28e26f67868a94b210ef2ae743a656cb6c8f | Complete proof, including stopping condition, family construction, normalizer estimates and failed transfer. |
| msg/zero-spectrum.md | ce2b302e936423bd0700f76a27a886ac489a489ce6ae808fea31bd7d822d586e | Complete handoff. |
| msg/information-flow.md | afac79dec34e59f45e7ede7256861174cfd58ecaa048c1aaf1c8445f8bd7fc29 | Complete file, including the preserved full zero-spectrum independent review and final addenda. |
| work/cluster-compensation.md | ae434efedafe993276b999b7036d929210940663720b432ec1571e7441e806c3 | Complete relevant Section 4, CC16–CC19; overlap only. |
| work/mixed-response.md | 590c71df8b985acc80e5f1bc19c362cb4da370976462505150851e186cbe9fc0 | Relevant index/search entries only; no proof imported. |

The old product, heat equation, Gaussian-polynomial family, normalizer crossover and qualitative nontransfer are correctly attributed. The present comparison does not rely on the old sharp normalizer estimates. Prior peer references in those old files are historical attribution; I do not claim fresh complete reads or independent votes on those peer proofs.

Fresh primary-source reading on 2026-10-09 UTC:

- **Newman 1975**, [original PDF](https://fig.if.usp.br/~marchett/rg/inequalities-ising-models-field-theories-which-obey-lee-yang-theorem_newman.pdf), [DOI 10.1007/BF01608542](https://doi.org/10.1007/BF01608542): full Section 1 theorem statement and assumptions; Section 2 through Theorem 7 and displayed proofs. The classical weighted theorem and Proposition 2 are the inputs. Later field-construction results are not adopted.
- **Camia–Jiang–Newman**, [arXiv:2111.05146v2](https://arxiv.org/html/2111.05146v2), [journal DOI](https://doi.org/10.1007/s10955-022-02935-1): main definitions, complete Theorem 1 statement with hypotheses, Remarks 1–3; Section 2.1 including the convolution proof; Section 2.2; Lemma 3 and complete proof, equations (43)–(48). The later classification proof is not imported or counted as fully reviewed. The transform and qualitative critical-tilt phenomenon are already present there.

## 3. Mathematical findings

The review accepts LYS1–LYS31 at the stated scope, including:

1. **Actual model identification.** For \(X=S/\sqrt v\), with \(v\) fixed in the original law, \(e^{sX^2/2}\) adds exactly \(s w_xw_y/v\) to each unordered pair. Positive sources preserve ferromagnetism. No moving variance is inserted into the Hamiltonian.
2. **Canonical coefficients and regularity.** The normalized product has \(g+\sum p_j=1\); \(D=3\sum p_j^2\) and \(\kappa_6/V^3=30\sum p_j^3\). Both power-sum inequalities are directly proved. Bounded sources are regular for every finite \(s\); the expressly defined abstract class has sufficient square-exponential margin only on its stated interval.
3. **Flow.** Direct raw-moment differentiation independently gives
   \[
   D'=\frac{m_4^2-\tfrac12Vm_6-\tfrac12m_4V^2}{V^3}
   =V(2D+D^2-15P_3),
   \quad V'=V^2(1-D/2).
   \]
   No derivative of a labeled zero and no global Binder monotonicity are assumed.
4. **Quotient.** With \(\alpha=1/V\), \(r=\sqrt{D/3}\), \(\tau=T-s\), \(b=(1-r)(1-3r/2)\), \(c=1-3r^2/2\), and \(r'=rb/\alpha+u\), the derivative of
   \[
   F=\frac{\alpha r}{\alpha-b\tau}
   \]
   has numerator \(\alpha(\alpha-c\tau)u\). The exact cancellation is \(b-rb'=c\). On the relevant below-barrier segment, \(\alpha\geq1-s\geq\tau\) and \(0<b<1\), so its denominator is positive even when \(T=1\). At \(\tau=0\), positivity comes from \(\alpha_T>0\).
5. **Every branch.** A trajectory below \(r=2/3\) is strictly increasing; after it touches the barrier it cannot cross down. A hit before or at \(T\) already dominates the comparison. \(r_0=2/3\) and \(r_0>2/3\) are handled separately. \(T=0\) is equality. The upper estimate is never integrated through \(s=1\).
6. **Sharpness.** The old actual density
   \[
   \varphi_{1-p}(x)\left(1-\frac{p}{2(1-p)}
     +\frac{px^2}{2(1-p)^2}\right),\quad 0<p\leq2/3,
   \]
   is nonnegative and normalized. Direct Gaussian integration verifies every tilted product and its integrability. Its single standardized atom is
   \[
   r_s=\frac{p}{1-s(1-p)(1-3p/2)},
   \]
   attaining the entire lower comparison. Its \(D_1=12/(5-3p)^2\) tends to \(12/25\). This is sharpness in the specified actual Lee–Yang path class; a finite-Ising realization is not claimed.
7. **Fixed-source passage.** First finite volumes with a fixed finite source, then source support at fixed \(N\). Deterministic \(\ell^1\) tails, variance bounded away from zero, compact-parameter domination and Hurwitz justify the tilted infinite law. The theorem applies to each real \(N\geq1\), with a common constant. No scaling/volume interchange occurs.
8. **Conditional Gaussian limit.** If \(D_s\to0\), then the maximal zero mass tends to zero; the product logarithm converges locally uniformly to \(z^2/2\). This supplies the all-moment Gaussian conclusion at a fixed subcritical tilt under its explicitly unproved original-deficit hypothesis.

The accepted bounds are
\[
\begin{aligned}
0<D_0\leq4/3&\ \Longrightarrow\
D_s\geq \frac{D_0}{[1-sb(\sqrt{D_0/3})]^2}
&& (0\leq s\leq1),\\
D_s&\geq\min\{D_0,4/3\}
&& (\text{bounded paths},\ s\geq0),\\
D_s&\leq D_0/(1-s)^2
&& (0\leq s<1),\\
D_1&\geq
\min\left\{\frac43,\frac{12}{(5-\sqrt{3D_0})^2}\right\}
\geq\frac{12}{25}. &&
\end{aligned}
\]
The varying subcritical amplification and order-\(\sqrt{D_0}\) crossover inequalities follow with their endpoint restrictions correctly separated. No single crossover function is implied.

## 4. Checks, exact provenance and one comment

**Reviewer mathematical runs: zero.** I did not run the author's checker, exploration, any old checker or a new mathematical checker. Static reads, AST parsing, hashing and JSON comparisons were sufficient.

The retained exact run is Python **3.12.14**, **2026-10-09 10:51:49.287522–10:51:49.314138 UTC**, result **PASS, 225 assertions**. The total is \(4+50+169+2\): four polynomial identities; ten finite graph/source cases with five assertions each; twenty one-zero states with eight assertions each plus four endpoint and five barrier assertions; two signed-edge assertions. The finite graph cases enumerate 572 configurations, with a separate four-configuration signed edge. The rational source weights and rational \(\tanh J\) factors represent actual finite ferromagnetic laws.

**Comment clarification:** in finite_ising_checks, the comment immediately preceding d_dot_raw says “d/ds of normalized \(E_sX^4/(E_sX^2)^2\)”. The actual expression is its negative, \(D'_0\), and the variable names, code, labels, saved values and manuscript all consistently use \(D'\). This is a nonblocking comment issue, not a mathematical sign error. The author and root were informed and agreed to retain the frozen executed source unchanged; this review records the correct reading.

The earlier exploration is preserved as data and not executed by the exact checker. Its source is **1,172 bytes**, SHA256 **93e03b28118cf39e703fadd2e8e6f6f1c738512f94a2ba2b179bb2ffe47bb9d7**. Its original output is **475 bytes**, SHA256 **db9733c9702a119b551345ad07877e3556af4a55b9b793155bb7c79e5e353825**. Both match their retained scratch copies and embedded records. The output uses two-space JSON indentation plus final LF, also verified by the source's literal suffix, code point 10.

The exploratory timestamp **10:35:21.863424 UTC** is created at completion. Seed 337009, six sizes, 1,500 completed systems each, and absence of \(2m_4^2-m_6-m_4<-10^{-7}\) give exactly the limited 9,000-model floating statement reported. They are not a theorem on global monotonicity or exact signs.

One reviewer metadata attempt failed before writing a report: ast.literal_eval cannot evaluate the list comprehension inside the historical output dictionary. The replacement pass inspected that field syntactically and compared the saved data. Neither attempt imported or executed checker mathematics. The author's separate malformed Add File hunk is disclosed in its own handoff; no additional mathematical execution was introduced here.

## 5. Original-model boundary and disposition

The independent-spin example has \(D_{n,0}=2/n\to0\) and locally uniform Gaussian mgfs, while the new theorem gives a positive limiting critical-tilt deficit. The Gaussian convolution identity has the correct \(H_1\) and original variance normalization and is attributed to the classical transform. The signed edge has variance one, fourth moment four and off-axis zeros, so positivity is a real restriction.

The accepted endpoint theorem changes the law. It gives no original three-dimensional deficit floor, rank-one-removal estimate, estimate of the original two-current, four-physical-source connection probability, pure-power normalization, full field convergence, signed Schwartz moment convergence, OS/clustering or Möbius covariance. Global monotonicity above \(4/3\), a unique crossover law, and sharpness within finite Ising graphs also remain open. The main target remains **OPEN**.

The root's separate coupling-norm application is not reviewed by this packet. iic_capacity009 was informed that this review would be frozen and that any root application needs its own proof audit. This review does not supply a second vote on an application to which it did not reconstruct the argument.

**Disposition:** accept the frozen author packet with the recorded nonblocking comment clarification. Preserve all existing author bytes and run records. No proof amendment or additional mathematical computation is needed.

Only the two assigned reviewer files and /tmp metadata were written for this review. Author files, concurrent task work and other units remain untouched. No git or forum action was performed. The external review-freeze record carries both review-file identities and confirms the unchanged author packet.

## 6. Review-only editorial correction and new freeze

On 2026-10-09 UTC, after the initial review freeze, root, iic_capacity009 and the batch009_audit reviewer identified a transcription omission in this review's Section 3: the displayed expansion was missing the addition sign between the constant diagonal term and the pair term. The corrected formula is
\[
\frac{sS^2}{2v}=\frac{s}{2v}\sum_xw_x^2+\frac{s}{v}\sum_{x<y}w_xw_y\sigma_x\sigma_y.
\]
The author formula, the surrounding coefficient derivation and the review handoff's model-identification statement were already correct. The review proof now also names the remaining original event precisely as the two-current, four-physical-source connection probability in Section 8; Section 5 of this handoff uses the same description.

These are editorial corrections to the two reviewer files only. They do not change the accepted mathematics, the review verdict or the comment clarification in Section 4. No author-frozen file was edited, and the correction involved **zero mathematical executions** and no new mathematical review vote.

The superseded review identities, originally frozen at **2026-10-09T11:09:18.049668+00:00**, are retained explicitly:

| Superseded reviewer file | Bytes | LF | SHA256 | Git blob SHA1 |
|---|---:|---:|---|---|
| work/review-lee-yang-spectrum.md | 27,564 | 341 | 2b4a0c2d3fd882897687a9b549857797e11c4ba6ed4704349f976cd278886872 | ed08a4c57ef6819016746b642c25c5fdd3ea3bc8 |
| msg/review-lee-yang-spectrum.md | 12,551 | 117 | 8fa932326ba01b9d842a4daaa16a345f8343661f6fadcb5ca1979f50602c03b5 | 6ede5365c89e8f3ada4045ebee2024bed31cdccc |

The superseded bytes and initial freeze record are preserved in /tmp/ising337-review-ly009-pre-editorial/. The old /tmp/ising337-review-ly009-freeze.json remains the historical freeze. The **new** pair is bound by /tmp/ising337-review-ly009-freeze-v2.json, containing both new byte identities, the predecessor identities, the precise editorial delta and the author-file identity checks. Section 1 gives the new main-review identity; this handoff's new identity is placed in that external record to avoid a self-hash. Root, iic_capacity009 and batch009_audit receive the new pair directly.
