# Complete nonauthor review of RFM: critical radial positive-field comparison

Unit **Ising 3.3.2**, prospective publication batch **88**. Reviewer **/root/batch88_current**. Date **2026-10-09 UTC**.

**Final disposition: PASS for the complete corrected v2 identified below, after one necessary scope correction to v1.** The correction concerns an introductory claim about the order of the containing-volume limit. The complete v2 was independently read again, and the exact actual difference from preserved v1 was checked. No incorrect displayed formula or missing hypothesis was found in RFM1–RFM23. This is not a zero-correction review. The original non-Gaussian critical three-dimensional Ising conformal-limit problem remains **OPEN**.

## 1. Exact object, actual issue and review independence

The complete author-frozen manuscript, all RFM1–RFM23 displays, proofs, consequence statements, limitations and source/formation disclosure were read. The four direct source manuscripts RP, GW, MR and LC were independently fetched at actual main **9e3c4db3b879bb5690167c51f7c30336b57948de**, read completely and checked at the proof passages actually used. The complete prior RP and GW reviews were also read as source history; this does not add a new review vote to those sources.

The author-frozen v1 is:

| Field | Exact value |
| --- | --- |
| Local preserved body | intake/batch88-global/critical-radial-positive-field-comparison-v1.md |
| Author's working/frozen body at first receipt | intake/batch88-global/critical-radial-positive-field-comparison.md |
| Bytes / LF / CR | 24557 / 367 / 0 |
| SHA-256 | 9d48d03aaf49396639db3e95ca05a2de0c1a8827a9e5865ca1122c0720bb1787 |
| Git blob | 99c886fb8794874d8fdcf9cf094a01f1518db746 |
| Author freeze observed in its record | 2026-10-09 09:04:33 UTC |
| Display labels | RFM1–RFM23 |

An initial task message transcribed the Git blob with missing characters. The actual file, the author's freeze record and the SHA-256 already agreed. The correct forty-character blob above is the one used in this review. Correcting that communication metadata is separate from correcting the manuscript's scope.

The necessary manuscript correction is v1 §1's sentence, “The error is uniform before any containing-box limit and contains no factor equal to its volume.” The error just discussed there is the relative comparison with the infinite original magnetization \(m_c(h)\). The finite lower bound in RFM15–RFM16 instead uses the finite original magnetization. It becomes a lower bound involving \(m_c\) only after the fixed-\(t,h\) exhaustion. The upper bound can already use \(m_c\) before that limit. Thus volume-independent constants in the finite comparisons do not place RFM17–RFM18's two-sided relative estimate before exhaustion.

A direct scope diagnostic is a singleton containing set \(H\). Its radial zero-source squared radius has mean \((t+1)/(t+d)\) and variance \(2(t+1)/(t+d)^2\), so it converges to one as \(t\to\infty\). The uniform exponential moments for \(t\ge1\) justify a fixed linear tilt, so the fixed-positive-field singleton magnetization tends to \(\tanh h\). At positive original coupling a two-spin free Ising magnetization is
\[
 \frac{\sinh(2h)}{\cosh(2h)+e^{-2\beta_c}}>\tanh h
 \qquad(h>0).
\]
Adding vertices and couplings bounds \(m_c(h)\) below by that two-spin value. Hence the finite singleton mean cannot have relative error tending to zero against \(m_c(h)\). This does not affect RFM10 or the derivation of RFM17–RFM18 in their stated thermodynamic setting.

Root first reported this concern after reading the frozen v1. This reviewer independently confirmed it, including the finite-versus-infinite distinction and the diagnostic above. The author then replaced that sentence by: “The finite-volume comparison constants are independent of the containing volume; the stated relative estimate is obtained after exhaustion at each fixed \(t,h>0\).” This is the required scope, and it agrees with every subsequent proof.

The complete v2 was read again, including all unchanged proofs and the final source/formation section. Independent byte comparison established that this single literal sentence replacement transforms the entire v1 into v2. The working body equals the separate v2 body byte for byte. No equation, proof, constant, premise, source attribution or further scope claim changed.

| Corrected/revision object | Bytes / LF / CR | SHA-256 | Git blob |
| --- | --- | --- | --- |
| intake/batch88-global/critical-radial-positive-field-comparison-v2.md | 24624 / 367 / 0 | af5e38d53273bc5af7ab59de3fac7fc5655d14b99c4d61780ac35531c81f30a6 | 0a27556c21b770da6955d9be7c88f814bde63bf7 |
| intake/batch88-global/critical-radial-positive-field-comparison-v1-v2.diff | 2055 / 11 / 0 | 516ba0cd7e2b977f7f7952c4f79a927a34e8269be2861a0dda7516632b1ab9ca | 67f36a47b4f68484918c5526a506763d03c357d4 |
| intake/batch88-global/candidate-v2-freeze.json | 1766 / 31 / 0 | d2091e6625c3a99102a2466a18ecc7c82704be40f071cdb3685d56be9454fbe7 | d7a8be5311613211338fafaba0732ac63dd1c504 |

The author froze v2 at 2026-10-09T09:13:12.926066+00:00. The complete amended body, actual difference and freeze record were read and their identities independently verified by 2026-10-09 09:15:27 UTC. The unchanged v1 remains separately preserved with its original identity above. These facts close the actual one-sentence correction, rather than silently replacing the original reviewed object.

This reviewer authored the separate ACT candidate before this assignment. ACT is not a premise of RFM. The reviewer did not originate, develop, calculate, write or edit the RFM candidate before its freeze, and has not edited the author's v1 or v2. Root's reported scope issue is disclosed rather than presented as this reviewer's first discovery. It does not replace the complete independent derivation audit here; root's read is not an additional independent review vote. No contribution from prior RP/GW authors to the formation of RFM is inferred merely from use of their published theorems.

## 2. Actual radial law, state and thermodynamic derivatives

RFM1–RFM3 keep exactly the retained-diagonal RP/GC family. At the fixed original coupling \(\beta_c\), \(d=6\beta_c\), \(q=t+d\), each unordered pair appears once and every boundary site keeps the same \(q\). For a finite \(H\),
\[
 q\sum_{x\in H}\phi_x^2
 -2\sum_{\{x,y\}\subset H}J_{xy}\phi_x\phi_y
 \ge t\sum_{x\in H}\phi_x^2.
\]
This gives the positive quadratic margin needed both for finite integrability and the comparison expansions, uniformly in the shape of \(H\). It is not the containing-set-dependent PT interpolation.

The RP moment argument was checked in the original main proof, not inferred from its review label. Integration by parts on the two half-lines gives the corrected RP10 recurrence. Its origin boundary term vanishes throughout \(t>0\). Young's inequality and the bounded-degree quadratic margin yield all fixed even moments, uniform in the finite set at fixed \(t,\beta,h\), with a positive exponential-square moment radius. The doubled GKS expansion is absolutely integrable under the remaining Gaussian tails. Adding vertices first as isolated variables and then restoring nonnegative bonds makes every fixed local monomial expectation monotone when the field is nonnegative.

These ingredients justify RP's complete local moment and weak exhaustion, moment determinacy, and the stated translation-invariant Gibbs state. The fixed positive field and fixed \(t\) are retained during this limit. RFM uses its first moment, so the required passage is already part of that construction. It does not need uniqueness of all radial Gibbs states at positive field.

The pressure bridge was also checked, because a statement about a chosen zero-field free mean would not identify the spontaneous branch. Finite bond interpolation has a uniform second-moment cost. Tiling boxes and deleting the wrapping bonds then gives a common free/periodic thermodynamic pressure \(p(h)\). For \(h\ge0\), a finite-site mean is bounded above by the free-exhaustion mean \(m_t(h)\), while sites away from the boundary dominate a translated fixed subbox mean. Spatial averaging, followed by subbox exhaustion, gives convergence of finite pressure derivatives to \(m_t(h)\).

Convexity yields the precise two-sided statement
\[
 p'_-(h)\le m_t(h)\le p'_+(h).
\]
Both one-sided derivatives tend to \(p'_+(0)\) as \(h\downarrow0\). Therefore the independently constructed field-limit branch satisfies
\[
 \lim_{h\downarrow0}m_t(h)=p'_+(0).
\]
No differentiability at every positive field, analyticity theorem or Lee–Yang property of the radial law is assumed in this argument. The symmetric free state has \(m_t(0)=0\); identifying this point value with the right limit would be unjustified, and RFM explicitly avoids it. [RP, complete main proof, especially RP9–RP17 and its pressure/field-limit construction.]

## 3. Both Wells comparisons, including their allowed fields

The lower radius is exactly
\(\ell_t=\sqrt{(t+1)/q}\). In RP35–RP39, the radial square is Gamma and its centered-square MGF has nonnegative Taylor coefficients. The Wells criterion's odd/odd case is handled by a nonnegative, increasing polynomial of the square multiplying an odd centered power; the other parity cases are zero or pointwise nonnegative. This proves all required mixed moments, not only a finite list of moment inequalities.

The upper one-site variable is exactly
\[
 a\varepsilon+q^{-1/2}Z,\qquad a^2=t/q.
\]
GW's necessary and sufficient upper-cone threshold is \(qa^2\ge t\). Its proof handles unequal odd indices through the positive power-tilt mixture for the noncentral Gamma square. The coefficient of a mixed monomial with odd difference degree has sign controlled by \(j-t/2+n\theta\), where \(\theta=qa^2/2\); this is nonnegative at and above the claimed threshold. Together with the even-degree coefficients and analyticity near the origin, it proves the full moment cone needed in GW23. The Gaussian component cannot be dropped or replaced by a bounded Bernoulli radius.

Both interacting comparisons apply to the same nonnegative pair couplings and the same nonnegative external field. The \(x^A-y^A\) doubled polynomial and the doubled interaction have nonnegative coefficients in the Wells variables. The row bound \(B\le d<q\) leaves Gaussian decay after taking the absolute exponential expansion. The Gaussian–Bernoulli density contributes only an extra linear exponential factor and the radial density only a factor of polynomial growth. Thus termwise integration is justified for both unbounded laws at every finite set and every fixed nonnegative field.

These are moment comparisons. RFM only takes the first-degree moment at positive field. It does not assert stochastic order of the signed radial and Gaussian–Bernoulli variables, does not apply the positive-field criterion at a signed source, and does not infer a moment inequality by differentiating a complex-modulus MGF bound. The order and scope used by RFM7, RFM13–RFM15 are therefore valid. [RP35–RP39; GW4, GW14–GW23.]

## 4. Finite coupling-to-field comparison

The complete proof of RFM8–RFM9 was independently reconstructed. If \(\sigma\le\tau\), then, for every site,
\[
 h_x+\sum_y(J_{xy}+\Delta_{xy})\sigma_y
 \le h_x+D+\sum_yJ_{xy}\tau_y.
\]
The first coupling uses \(J\ge0\) and order of the outside spins; the added coupling uses \(\sigma_y\le1\) and the actual added row bound. The logistic conditional plus probability is increasing in this field.

Common random-scan sites and common uniform random variables preserve the two chains' order from an ordered initial pair. Finite couplings and real fields make every conditional probability strictly between zero and one, so the finite marginal chains converge to their unique Gibbs laws. An ordered limiting joint law proves the asserted stochastic order. Replacing \(h\) by \(h-D\mathbf1\) gives the reversed writing used by the lower comparison.

The lemma is valid for arbitrary real field vectors even though the Wells application is restricted to nonnegative fields. No coupling-only monotonicity claim at arbitrary signs is being substituted for this field-compensated comparison. Its row budget has no extra factor of two because the matrix uses each pair once in the usual \(\frac12\sigma^{\mathsf T}J\sigma\) notation.

## 5. Upper and lower magnetization bounds at fixed \(\beta_c\)

The finite Gaussian completion in RFM11–RFM13 was checked directly. In the Gaussian–Bernoulli comparison model, conditional on \(\varepsilon\),
\[
 E(\psi\mid\varepsilon)=\Sigma_H(h\mathbf1+\sqrt{tq}\,\varepsilon),
 \qquad \Sigma_H=(qI-J_H)^{-1}.
\]
Integrating the Gaussian gives Ising pair matrix \(K_H=tJ_H\Sigma_H\), up to a diagonal constant, and sign field \(hT_H\mathbf1\), with \(T_H=\sqrt{tq}\Sigma_H\). Consequently
\[
 E\psi_x=h(\Sigma_H\mathbf1)_x+
 \sum_y(T_H)_{xy}\langle\varepsilon_y\rangle_{K_H^{\rm off},hT_H\mathbf1}.
\]
The explicit \(h\Sigma_H\mathbf1\) Gaussian mean is retained. This formula is for the upper comparison model, not a latent representation asserted for the actual radial measure.

The nonnegative matrix series gives the two row bounds
\(\Sigma_H\mathbf1\le t^{-1}\mathbf1\) and
\(T_H\mathbf1\le s_t\mathbf1\). For the sign interactions, the first term \((t/q)J_H\) is bounded by \(J_H\), while the off-diagonal remaining terms have row sum at most
\[
 t\sum_{n\ge2}(d/q)^n=\frac{d^2}{q}=D_t^+.
\]
The nonnegative diagonal may be discarded without increasing the row bound. No assumption that all finite boundary sites have degree six is made.

The sign source is nonnegative and at most \(s_th\). GKS first raises it and the couplings to those of \(J_H+\Delta_H\). The finite lemma then pays \(\Delta_H\) by \(D_t^+\). Finally the finite original free state is bounded by the infinite homogeneous original state at the strictly positive shifted field. Multiplication by the nonnegative \(T_H\) row and the finite Wells upper bound gives
\[
 E_{\nu_{t,H,h}}\phi_x\le h/t+s_tm_c(s_th+D_t^+).
\]
This finite upper bound is volume independent. Fixed-\(t,h\) exhaustion yields the upper half of RFM10.

For the lower half the actual finite Wells input is
\[
 E_{\nu_{t,H,h}}\phi_x
 \ge \ell_t\langle\sigma_x\rangle_{\ell_t^2J_H,\ell_th}.
\]
When \(d\le1\), \(\ell_t^2\ge1\) and nonnegative-field GKS suffices. When \(d>1\), write
\(J_H=\ell_t^2J_H+(1-\ell_t^2)J_H\). The added row is bounded by
\(D_t^-=d(d-1)/(t+d)\); the reversed finite lemma gives the original finite magnetization at \(\ell_th-D_t^-\), when this field is positive. If the shifted field is nonpositive, nonnegativity gives the lower bound zero. At positive shift, the original and radial free exhaustions are both taken at their fixed parameters. This proves
\[
 \ell_t m_c((\ell_th-D_t^-)_+)
 \le m_t(h)\le h/t+s_tm_c(s_th+D_t^+).
\]

The use of \(m_c(0)=0\) occurs in the nonpositive-shift branch. It is supplied by the original critical-continuity input, not by an assumption about finite-\(t\) radial criticality. No finite critical susceptibility, perturbative susceptibility denominator or uniform approach rate of finite original magnetizations is used.

## 6. Original GHS concavity and the relative estimate

The field convention is the coefficient \(h\sum_x\sigma_x\) in the Gibbs exponent. The general finite-graph GHS statement applies with nonnegative couplings and nonnegative, possibly site-dependent fields. A finite plus boundary contributes fixed nonnegative fields to free sites. Twice differentiating a free-site magnetization with respect to their uniform added field sums the nonpositive three-spin truncated correlations. This proves finite-site concavity; fixed-positive-field limits preserve it. Original critical continuity extends the limit to \(m_c(0)=0\). Thus RFM5–RFM6 are valid without differentiating an infinite-volume expectation.

The original independent-spin comparison gives \(m_c(h)\ge\tanh h>0\). Its ratio implies \(h/m_c(h)\le c_{h_*}=h_*/\tanh h_*\) on \(0<h\le h_*\). The derivative test for monotonicity of \(h/\tanh h\) has the sign of \(\sinh h\cosh h-h>0\).

For the upper bound, concavity from zero yields
\[
 \frac{m_t(h)}{m_c(h)}
 \le \frac{h}{t\,m_c(h)}
       +s_t^2+\frac{s_tD_t^+}{h},
 \qquad
 s_t^2=1+d/t,\quad s_tD_t^+\le d^2/t.
\]
These are exactly the constants in RFM17's upper half.

For the lower bound, the \(d\le1\) case gives a ratio at least one. For \(d>1\), \(\ell_t\le1\), and the ratio is bounded below by
\[
 [\ell_t^2-\ell_tD_t^-/h]_+
 \ge\left[1-\frac{d-1}{t}-\frac{d(d-1)}{th}\right]_+.
\]
If the inner shifted field is nonpositive, the first positive part is zero, so the same formula remains valid. If the displayed crude lower bound is zero, the passage to the absolute-error bound still holds: the corresponding error allowance is at least one. RFM18 and its stated choice of \(K_{d,h_*}\) follow for every \(t>0\), not merely asymptotically.

All these scalar operations occur after fixed-\(t,h\) thermodynamic exhaustion. The limiting conclusion requires \(t\to\infty\), \(0<h_t\le h_*\), and \(th_t\to\infty\). It does not cover bounded \(th_t\), assert an optimal threshold, or import a critical magnetic exponent. The §1 correction is necessary to keep the introduction consistent with this proof order.

## 7. Spontaneous magnetization and the order of its limits

For each fixed \(t>0\), \(D_t^+>0\), because \(\beta_c>0\). Concavity makes \(m_c\) continuous at this strictly positive point. Taking \(h\downarrow0\) in the already thermodynamic upper bound therefore gives RFM19:
\[
 0\le m_{\rm sp}(t,\beta_c)
 \le s_t\,m_c(D_t^+).
\]
Only afterwards is \(t\to\infty\) taken. Since \(s_t\to1\), \(D_t^+\to0\), and \(m_c(0+)=0\), the bound tends to zero.

This is an explicit original-magnetization modulus for the same qualitative conclusion already present in RP44. It is a new quantitative consequence of the field-shift comparison; the qualitative hard-limit disappearance is credited prior work. A positive spontaneous magnetization at every finite \(t\) is compatible with the result. No equality of the original \(\beta_c\) and the radial transition point at finite \(t\), radial critical-state uniqueness, or critically tuned curve is inferred.

## 8. Actual Gaussian-source normalization and the remaining magnetic premise

The MR/LC Gaussian source is the full, original summable source
\[
 w_R(x)=e^{-|x|^2/(2R^2)},\qquad
 W_R=\sum_xw_R(x),\qquad C_R=E_{\beta_c}^{\rm f}M_R^2.
\]
Its complete support is restored at each fixed real \(R\), before any \(R\to\infty\) argument. Nonnegative original correlations give
\(C_R\ge\sum_xw_R(x)^2\asymp R^3\), so \(C_R\to\infty\). MR's infrared bound gives \(C_R=O(R^5)\). These bounds use the actual original covariance, not a variance of a radial or sampled variable.

Both response definitions in RFM21 retain this same deterministic \(W_R,C_R\). Their ratio is precisely
\(m_{t_R}(u/\sqrt{C_R})/m_c(u/\sqrt{C_R})\).
For a positive compact interval \(u_-\le u\le u_+\), take \(h_*=1\) and then sufficiently large \(R\). RFM18 gives, uniformly in that interval,
\[
 \left|\frac{E^{\rm rad}_{R,t_R}(u)}{E_R(u)}-1\right|
 \le \frac{K_{d,1}}{t_R}
       \left(1+\frac{\sqrt{C_R}}{u_-}\right)
 \le C_{d,u_-,u_+}\frac{\sqrt{C_R}}{t_R}.
\]
The denominator is strictly positive. This proves RFM22 for any deterministic \(t_R\) satisfying \(t_R/\sqrt{C_R}\to\infty\) along all sufficiently large real \(R\). It does not extract a subsequence or discretize the scale. The sufficient example \(t_R=R^{5/2+\varepsilon}\) follows from MR's upper bound and does not assume a variance exponent.

If either response has an eventual fixed margin below one at a fixed \(u_0\ge2\), multiplicative closeness transfers that property to the other response using a slightly larger margin still below one. The reverse implication uses that the multiplier is bounded away from zero for large \(R\). The transfer keeps the same chosen \(u_0\); the margin and lower scale cutoff may change. This proves equivalence of the two existence statements, without proving either premise.

The LC7 normalization was independently checked. For the source variable \(M_w=\sum_xw_x\sigma_x\), write \(\mathcal M_w(h)\) for its expectation under the field \(hw\). Its finite Lee–Yang Jensen lower bound is
\[
 \mathcal M_w(h)\ge\frac{C h}{1+\delta C h^2/3},
 \qquad
 \delta=\frac{3C^2-EM_w^4}{2C^2}.
\]
For the actual Gaussian weights \(0<w_R\le1\), original monotonicity bounds the inhomogeneous source response above by \(W_Rm_c(h)\). At \(h=u/\sqrt{C_R}\), and after the actual fixed-source infinite-volume passage, this gives
\[
 E_R(u)\ge(1+\delta_Ru^2/3)^{-1}.
\]
Therefore \(E_R(u_0)\le\theta<1\) implies exactly
\(\delta_R\ge3(\theta^{-1}-1)/u_0^2\).
The factor three and the factor two in the diagnostic agree with LC. RFM23 is correctly credited prior work.

The radial response is a homogeneous one-point magnetic expectation. It is not a radial Gaussian-source MGF derivative or a zero-field radial fourth derivative. Positive-field pointwise comparison does not permit four differentiations at zero after a limit. The new result supplies a quantitative representation of the unpaid matching premise; it does not pay that premise.

## 9. Exact source records and limits of fresh adoption

The following copies were independently fetched at the actual pinned commit and read in full. Exact identities were computed from their byte contents; all have zero CR bytes.

| Pinned repository source | Bytes / LF | SHA-256 | Git blob |
| --- | --- | --- | --- |
| P337 work/radial-phase.md | 42063 / 641 | 677dda94655e9ad31ec0b9c9c7cd741421cb8a405e250bd0063d4362a617d242 | f32b8eb45ab8e253c9229f15a6eac0782b6c4221 |
| P337 work/gaussian-wells.md | 26363 / 679 | 459be61e0e2f40f336b33d3c2c27769931d805f5c7c00ab7c66a3927a2c9f71f | 7c07936884c3886826403f28cd5f2f535b5981fd |
| P336 work/batch15-spatial-magnetic-response.md | 24531 / 398 | 0325b79f5b61f358f6d1fdab30d575b72dff853bc34b4a6fc194c36474a3cb16 | 656b67288e43c8fc86d6941276f735e669c8e25b |
| P336 work/batch15-relative-deficit-capture.md | 24714 / 398 | fdb09bd0a7a06ede11d68f9fa9bda056f25f0064c1fc0b350b9ad4c7521c87b1 | 6ab7dd5a4b84df8275e6c5e7d1bee2a661c3b7f6 |
| P337 msg/review-radial-phase.md | 31320 / 349 | 29e76b3d6ec994a96cedc3b4354726266fa789f1d7131e746ab81c9e34a867be | a36d76f75356ef18b684ee694d57f6a314b108b9 |
| P337 msg/review-gaussian-wells.md | 29908 / 357 | bb7a5a6cdaa4d1805aca61851c1ac58ab1e0b72111415f511c71e05d432e334e | 13d8598daf0bb4cee40c4475c28afe0da84b30fd |

Here P337 means research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/ and P336 means the same unit stem with suffix 3.3.6/. The reviewer's exact copies are saved under intake/batch88-current/review-source/. The main proof checks are described in Sections 2–8 above. Reading the rest of these four main manuscripts does not claim a new independent full review of every unrelated conclusion in them.

The complete prior RP/GW reviews confirm their respective final-main binding and actual correction/execution histories. This reviewer did not independently inspect or rerun their mathematical programs or saved checker outputs. Their prior review prose is not evidence of a new execution by this reviewer. The present RFM proof has no mathematical-program dependency.

For route and publication-history context, the own-unit batch87 report was read in full; the complete current batch87 ENTRY segment and its objective were read, followed by limited leading batch86 context. The RS manuscript's opening through its first pinning-budget argument and the SRT manuscript's opening through its conditional sampler and moment identity were read. This was contextual checking, not a new full review of RS, RA, SRT or NRC. The report explicitly explains why the publication batch87 texts retain their earlier local draft label85. That label is not evidence of a different unit or a replacement of the published remote85/86 results.

The source comparison supports RFM §8's distinction: a two-replica complete odd posterior and a one-replica sampled population fourth moment are different observables and experiments. Neither is equated here with the homogeneous radial magnetization or with its pinning parameter \(t_R\). No proper-Q law, affinity measure, ordinary mismatch completion, original spin record or remaining free graph is identified with another.

Primary-source scope was independently checked as follows:

* **Camia–Garban–Newman**, https://arxiv.org/pdf/1205.6612. The retrieved header identifies v4, 17 June 2013. The field convention and complete statements of Theorem 1.5 and Corollary 1.6 were read. They supply the general finite-graph nonnegative-field GHS input. The two-dimensional exponent and RSW estimates are not used. The complete classical GHS proof is an adopted theorem, not reconstructed in this review. The initial explicit-v4 and publisher DOI requests did not provide readable full proofs; they are not counted as successful full-source reads.
* **Aizenman–Duminil-Copin–Sidoravicius**, https://arxiv.org/pdf/1311.1937v3. The original definitions, field-limit convention, C1–C4, theorem/application scope and Corollaries 1.4–1.5 were read. The nearest-neighbor reflection-positive three-dimensional model is within their critical-continuity scope. Its physical field is multiplied by fixed \(\beta_c>0\), which preserves the zero-field limit. The long random-current proof and its full classical ancestry were not newly audited; no rate is imported.

The root AGENTS.md was read; AGENTS2 was not read. All peer sources and published own-unit files remained read-only.

## 10. Research contribution and final limits

Relative to the actual adopted frontier, RFM's new derivation is the finite coupling-row to field-shift payment applied to both genuine positive-field Wells comparisons at the fixed original \(\beta_c\). It retains the Gaussian mean, performs the correct fixed-parameter thermodynamic passage, and obtains an explicit relative error without a critical susceptibility or magnetic exponent. Its spontaneous-magnetization modulus and original-normalization matching equivalence follow rigorously from that comparison.

This does not reproduce GW's subcritical susceptibility payment: the parameter here remains exactly \(\beta_c\), and the extra interaction is paid by a field shift. It does not count RP44's already known qualitative disappearance as new, and it does not count the LC Jensen implication as a new Binder theorem.

The remaining original-model obligations include the actual fixed magnetic matching margin, a nonzero limiting non-Gaussian amplitude, fixed pure-power normalization and amplitude, full-real-mesh field-law convergence, separated-point regularity, complete OS/clustering and the required Möbius/SCT covariance. The already paid implication for Schwartz mixed moments after the required field-law limit is retained. No new independent mixed-moment uniform-integrability gap is introduced.

No mathematical program, numerical quadrature, simulation, computational enumeration, symbolic checker, formal checker or old-checker rerun was used. Code was used only for reading/fetching text, saving review material and computing file identities. The analytic conclusions above are proof checks; hashes establish which text was checked, not mathematical correctness.

**Final disposition: the complete v2, 24624 bytes, SHA-256 af5e38d53273bc5af7ab59de3fac7fc5655d14b99c4d61780ac35531c81f30a6, passes this full nonauthor review. Exactly one necessary introductory scope correction was made and closed. RFM1–RFM23 hold in their stated model, state, field, parameter and limit-order scope; the original scaling-limit problem remains open.**

