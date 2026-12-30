# Independent review of the complete Gaussian posterior cubic energy

2026-10-08 UTC. Ising 3.3.5, batch 16. Reviewer: metric_predictor. Subject author: root.

**Verdict: PASS for PE1–PE29 and their stated original-source, same-SQ, small-strength and complete-record qualifications. No mandatory mathematical repair was found.** In particular PE8 identifies the normalized actual prediction energy with coefficient one, and PE9 constructs an approximation to the posterior residual in the actual output law. Neither statement supplies a positive limiting Binder defect or solves the original non-Gaussian conformal-limit problem.

I did not contribute to the PE author derivation. My separate metric-predictor manuscript MX was complete before I began this audit; it is not a premise of PE. This review reconstructs the relevant arguments rather than adopting the author's checker or the acceptance labels of earlier reviews.

## 1. Frozen subject, direct reading and source identities

I read the complete [PE manuscript](posterior-cubic-energy.md), its complete [source record](../input/posterior-cubic-energy-source.json), the complete author checker and its saved result. I independently computed their whole-byte identities:

| Object | UTF-8 bytes / LF | Git blob | SHA-256 |
| --- | ---: | --- | --- |
| work/posterior-cubic-energy.md | 18837 / 283 | 1839577089baefe3086f2005038ed7e530201b0d | 327ba2be1cfd1c3f543f8d360ac82964cd24a9373e518a310b428f5df8c2bd55 |
| input/posterior-cubic-energy-source.json | 14997 / 292 | 08b04f0b7eadd08a7429a92a9a6574e80c6176c8 | a1f0e3556ba52b5b7d3adcd5872979dd98846bfb3f4af50afa3346363ecdf34f |
| check/batch16_posterior_cubic_check.py | 13635 / 342 | 91b3cfb811980e98000017358bfba9c165be322e | bf02f50da8df150477ac7777d70411820b323d80721892fcdeaa40b6c1091dad |
| check/batch16_posterior_cubic_check.json | 9757 / 308 | 42c547ce946b9c0980413b67cfda65354dd331e8 | 744f63bcfff51d17f711a9c4997b0e17e72fefacb95ec28e6941a8d9f7e7d677 |

All four end in LF and contain no CR. This review binds the 183957 manuscript above. An earlier candidate mentioned in the author's handoff was not my review object, and I make no byte reconstruction claim for it. The author's source index still records the author-side pending status; this separate review records the nonauthor decision.

The fixed repository checkpoint is 7404060d9785cf63ea89bda20f6b87b621e46131, tree d06d87cc0e6ef25fa82b10ec5494388c10f259ff, not truncated. I independently matched all ten adopted-source blobs and byte sizes against that tree and recomputed their SHA-256 and LF counts from the exact local or cached bytes. The detailed index is [posterior-cubic-energy-review-source.json](../input/posterior-cubic-energy-review-source.json). Byte verification and proof reading have distinct recorded scopes.

The six peer objects were read completely in this review:

| Unit and source | Bytes / LF | Exact Git blob | Mathematical use |
| --- | ---: | --- | --- |
| 3.3.3, gaussian-likelihood-moment-budget.md | 14786 / 248 | 711bf6e6c0d8a34be51cda78d0d000bd2599c0d1 | GLM1–GLM10: finite likelihood moments and the original-SQ square budget; complete countable construction also read |
| 3.3.3, review-gaussian-likelihood-moment-budget.md | 21300 / 220 | 43c1e50f5f9a9dd188de31b77cf57a83a9f91812 | Full review, including the current adoption banner and historical binding boundary |
| 3.3.4, full-posterior-cubic-reduction.md | 19557 / 352 | dea8802f825e04fcac70c2b132b6beeaabf25972 | PC1–PC29 and Appendix A: exact residual, weighted coefficient control and limits |
| 3.3.4, gaussian-complete-posterior-tail.md | 17481 / 404 | bb2102f844708412276d02b54f9de7181603e94e | PT0–PT29 and appendix: corrected amplified OU preimage and entire tail |
| 3.3.4, posterior-strength-window.md | 5536 / 115 | 278f3231b5b41bd3b34e7c5e42bc3bf0f35d62b7 | SW1–SW9 and endpoint/limit text: the existing logarithmic choice of stronger precision |
| 3.3.4, review-full-posterior-cubic-reduction.md | 28215 / 343 | 88beb4be7d8b9c5f1abe3353592ec1540d60ae17 | Full audit of the exact current PC/PT/SW objects and its recorded earlier revisions |

The immutable [GLM](https://github.com/TheorySwampland/ising-model/blob/7404060d9785cf63ea89bda20f6b87b621e46131/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/gaussian-likelihood-moment-budget.md), [PC](https://github.com/TheorySwampland/ising-model/blob/7404060d9785cf63ea89bda20f6b87b621e46131/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/full-posterior-cubic-reduction.md), [PT](https://github.com/TheorySwampland/ising-model/blob/7404060d9785cf63ea89bda20f6b87b621e46131/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/gaussian-complete-posterior-tail.md) and [SW](https://github.com/TheorySwampland/ising-model/blob/7404060d9785cf63ea89bda20f6b87b621e46131/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/posterior-strength-window.md) are substantive prior inputs. I independently checked their relevant finite derivations below. The current GLM review describes an older 14571-byte author version in its historical header; I read and verified the current 14786-byte main independently. I did not reconstruct the older header version or relabel the historical review as a fresh audit of those earlier bytes.

For this unit's retained sources I read TE main LF 1–120 and 160–325, TE review LF 1–65 and 150–225, NL main LF 1–180 completely, and NL review LF 1–154 completely. TE contributes the definitions, original-SQ package and its reviewed TE5–TE6 comparison/amplitude bounds. I rechecked the ordered normalization, Gram-error estimates and two comparison directions in those ranges. I did not freshly re-audit the earlier SQ selection, all upstream current/infrared/MMS proofs, or TE's conditional continuum-kernel section. NL supplies only the interpretation in PE section 7; no native component law is required in the Gaussian analytic proof.

I also directly opened Ding–Song–Sun, [A New Correlation Inequality for Ising models with external fields, arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3), and read the finite-model setup, Theorem 1.1, Corollary 1.3 and Remarks 1.2/1.4, parsed HTML LF 43–84. The relevant input is the published arbitrary-real-field covariance comparison. I did not audit the complete double-induction proof or obtain a raw PDF byte hash.

## 2. Exact original experiment and the cubic tensor

At fixed R the full positive Gaussian target X has a deterministic bound W. Finite observed I is a marginal of the actual original Ising prior in an outer free box H containing I. There is no replacement by a free graph on I. The original infinite-state λ remains in S throughout.

Under the actual output density p=ℓγ, Gaussian convolution gives
\[
E[X\mid Y=y]=n(y)/\ell(y),\qquad
E[YY^{\mathsf T}]=I+A,\qquad E[XY]=v.
\]
Thus b=(I+A)^{-1}v is the complete finite linear optimizer and
\[
E_p|m-b\cdot Y|^2=\int(n-\ell b\cdot y)^2/\ell\,d\gamma.
\]
The distinction between h and h/ℓ is retained at every later step.

The generating integral of ℓ(b·y) is
\[
E[b\cdot(u+z)e^{z\cdot u}],
\]
so both the b·u source correction and the b·z multiplication correction are essential in PE14. The relation v−Ab=b makes E[X°u]=b. Expanding the third derivative of PE14 therefore gives
\[
E[X^\circ u_i u_j u_k]
-b_i A_{jk}-b_j A_{ik}-b_k A_{ij}
=\kappa_4(X^\circ,u_i,u_j,u_k).
\]
Spin flip removes the even Hermite degrees and the regression equation removes degree one. The remainder e consequently contains all degrees at least five and is exactly orthogonal to h₃ in the unweighted Gaussian space.

For a symmetric ordered tensor T, the normalization
\[
P_T=\frac16\sum_{i,j,k}T_{ijk}H_{ijk},\qquad
\|P_T\|_2^2=\frac16\sum_{i,j,k}T_{ijk}^2
\]
includes repeated coordinates. A triple with three different labels appears six times; a double label appears three times and has Hermite norm squared two; the triply repeated coordinate has Hermite norm squared six. These three cases all produce the displayed factor. There is no distinct-label restriction in PE2 or PE6.

## 3. Relative replacement by the entire original positive source

Multiplying (I+A)b=v by √S gives
\[
(I+SG_I)d=SF_I,\qquad d=\sqrt S\,b.
\]
In the weighted supremum norm, positivity of G gives
\[
\frac{|(SG_I)z|_i}{w_i}
\le\frac{\alpha}{\lambda}\sum_{j\in I}G_{ij}w_j\,\|z\|_{w,\infty}
\le\alpha\|z\|_{w,\infty}.
\]
The right side SF_I also has norm at most α. Finite-free domination followed by the original convolution maximum supplies F_{H,i}≤λ, including hidden source sites. Neumann inversion proves PE16 for α<1 without any sign assumption on d.

Write U_x(i,j,k)=−κ₄(σ_x,σ_i,σ_j,σ_k). The original finite fourth inequality is nonnegative for every label configuration. Since I⊂H and X_H uses all its positive weights,
\[
|U^\circ-U_{X_H}|
\le\sum_{x\in I}|d_x|U_x
\le r_\alpha\sum_{x\in H}w_xU_x
=r_\alpha U_{X_H}.
\]
This proves the pointwise relative estimate, including source-feature coincidences and locations where the original coefficient is zero. Squaring with the ordered tensor weights gives PE18 directly. No lower bound for U, J or the Binder defect is needed. The bound would not follow from an absolute source estimate alone; the positivity and the full original target are what retain J in the first error term.

## 4. Likelihood moments and the quantitative inverse-weight cost

The imported GLM argument applies to the actual finite likelihood. For f=log ℓ, its Hessian is the tilted covariance of u. Finite FKG gives nonnegative entries, and DSS gives entrywise upper bounds by A. Absolute vectors then imply
\[
0\preceq\nabla^2 f\preceq\kappa I,\qquad
\|\nabla^2f\|_{\rm HS}^2\le T.
\]
This uses the scalar bound κI; an unsupported Loewner inequality between the tilted covariance and the matrix A is unnecessary.

For the probability proportional to e^{tf}γ, curvature is at least c_t I, where c_t=1−tκ for t≥0 and c_t=1 for t≤0. The function f is even, so its gradient has zero mean under every such tilt. Poincaré first on each gradient component and then on f gives
\[
\phi''(t)=\operatorname{Var}_t f\le T/c_t^2,
\qquad \phi(t)=\log E_\gamma\ell^t.
\]
With φ(0)=φ(1)=0, integrating this bound gives the positive and negative moments in PE20. In particular the negative-direction constant is
\[
j(\kappa)=\int_0^1\frac{1-s}{(1-\kappa s)^2}\,ds
=\frac{-\log(1-\kappa)-\kappa}{\kappa^2},
\]
continued by j(0)=1/2. This reconstruction checks that a trace term has not replaced the covariance-square budget.

The finite operator bound κ≤α follows also by the positive Schur vector √w. GLM's dyadic original-SQ estimate controls T by C₀α²L uniformly in both H and I. On the stated window, 2κ<1 and T is bounded. Therefore
\[
\|\ell-1\|_2^2=E\ell^2-1\le e^{CT}-1\le CT.
\]
For the inverse, Jensen gives Eℓ^{-1}≥1, and hence
\[
\|\ell^{-1}-1\|_2^2
=E\ell^{-2}-2E\ell^{-1}+1
\le E\ell^{-2}-1\le CT.
\]
Thus PE21 is a dimension-uniform quantitative estimate with loss O(α√L). It does not follow merely from a qualitative total-variation comparison. Both second moments are uniformly bounded as well; no higher inverse moment is used later.

## 5. Entire high-degree tail and preservation of the leading coefficient

I reconstructed the PT amplification while retaining the optimizer b of the original weak experiment. If ℓ′ and n′ are the same-prior likelihood and numerator at precision cS, its exact preimage is
\[
g=n'-\sqrt c\,(b\cdot y)\ell'
  +\frac{c-1}{\sqrt c}\,b\cdot\nabla\ell',
\qquad P_{c^{-1/2}}g=h.
\]
The OU multiplication identity cancels the last two gradient contributions. Dropping the displayed derivative or recomputing b in the stronger experiment would destroy this identity.

PT bounds the target gradient using DSS in the stronger posterior with the original positive X_H. Its tilted Poincaré step and the covariance block inequality |v|²≤αV_H give exactly the O(ηV_H) preimage bound in PE22, including its bounded exponential when η=a/√L. The original-SQ covariance-square logarithm, not a count of observed sites, is the relevant budget.

Since OU preserves each Hermite degree and is injective on finite-degree layers, g has the same absence of degrees zero, one, two and four as h. On the part above degree three,
\[
P_{c^{-1/2}}
=P_{1/\sqrt3}P_{\sqrt{3/c}},
\]
and Gaussian L²-to-L⁴ hypercontractivity followed by degree-five contraction gives
\[
\|e\|_4^2\le(3/c)^5\|g\|_2^2.
\]
This acts on the whole tail. For c=3 the second factor is the identity, so the closed endpoint in PE7 is legitimate. Substitution η=a/√L gives B≤Cα⁵V_HL². The choice η and logarithmic window are already SW's contribution.

For the energy itself, let w=ℓ^{-1}−1. The exact expansion is
\[
\mathcal A_{G,H,I}-A_3
=\|e\|_2^2+\int w(h_3+e)^2\,d\gamma.
\]
The unweighted cross term is zero before any inequality is applied. With D=||w||₂ and ||h₃||₄²≤27A₃, Hölder gives precisely PE24:
\[
|\mathcal A_{G,H,I}-A_3|
\le B+D(27A_3+2\sqrt{27A_3B}+B).
\]
Using the elementary mixed-term bound, bounded D, and PE18 yields
\[
|\mathcal A_{G,H,I}-A_0|
\le C\{\alpha\sqrt L\,A_0+\alpha^5V_HL^2\}.
\]
The coefficient of A₀ is one. A two-term bound on the entire original residual square would give only a comparison and would not prove PE8. The author's use of orthogonality is the necessary quantitative improvement.

## 6. The polynomial is evaluated on the actual output

In the same finite experiment,
\[
\frac h\ell-h_3=\frac e\ell+h_3(\ell^{-1}-1).
\]
Multiplying the square bound by ℓ gives
\[
E_p|h/\ell-h_3|^2
\le2\int e^2/\ell\,d\gamma
+2\int h_3^2(\ell+\ell^{-1}-2)\,d\gamma.
\]
The second weight is nonnegative and equals (ℓ−1)²/ℓ. Its L² norm is bounded by
||ℓ−1||₂+||ℓ^{-1}−1||₂, so the argument only pays O(α√L), without introducing an unproved fourth inverse moment. Hölder and hypercontractivity give PE27.

For the source replacement, h₃−C_{H,I} lies in the same third chaos. Thus
\[
E_p|h_3-C_{H,I}|^2
\le\|\ell\|_2\|h_3-C_{H,I}\|_4^2
\le C r_\alpha^2A_0\le C\alpha^2A_0.
\]
Combining the two errors proves the finite form of PE9. Both terms being compared are functions of the same observed record. There is no substitution of a fresh pure-noise input into C and no replacement of the actual posterior by its likelihood numerator.

## 7. Full source, outer volume and countable-coordinate limits

The limit order is essential and is correct. At fixed R, α, η and finite I, take free H to the prescribed state while keeping the original λ. The deterministic source tail bounds |X_H|≤W and reduces fixed mixed moments to finite-spin marginals. This yields V_H→V and coefficientwise fourth-cumulant convergence, without assuming that fourth cumulants are monotone in H.

For finite I the output densities are finite mixtures with fixed means √S times signs. The posterior is bounded by W, the finite regression coefficients converge, and the cubic coefficients converge. Polynomial moments against a finite common Gaussian-mixture envelope give domination for the actual squared residual and approximation error. Equivalently, the integrand h²/ℓ can be treated as ℓ(m−b·y)² with |m|≤W. A lower likelihood envelope uniform in increasing observation dimension is neither needed nor invoked in this fixed-I passage.

After H has gone to infinity, all finite I experiments are restrictions of one fixed complete Ising-plus-noise experiment. Conditional expectations E[X|Y_I] converge in L²(p) by their increasing sigma fields. The linear predictors converge by increasing closed linear subspaces. Their limit is also the projection of the complete posterior, because X−E[X|Y] is orthogonal to every square-integrable function of Y.

The positive ordered coefficient sums defining J_I increase to J₃. Accordingly C_I is Cauchy in Gaussian L², then in L⁴ by third-chaos hypercontractivity. For two finite restrictions, compute their actual expectation in I∪J and use the same uniform second likelihood moment:
\[
E_p|C_I-C_J|^2
\le\|\ell_{I\cup J}\|_2\|C_I-C_J\|_4^2
\le C\|C_I-C_J\|_2^2\longrightarrow0.
\]
This proves existence of the complete cubic in the actual output space. It is stronger than convergence only under reference noise and does not require a noise sample to belong to ℓ². The finite-dimensional OU preimages and their derivatives need not be passed to a countable space.

These convergences pass the already uniform finite inequalities to PE8–PE9 at fixed R and α. Only afterwards may R vary on the one retained SQ list with its prescribed strength schedule. The proof makes no diagonal subsequence selection for the target field.

## 8. Same-SQ asymptotics and the existing three-pin interface

If α_R L_R→0, then α_R√L_R→0 and α_R²L_R²→0. The inherited bound J₃≤Cδ_R^{2/3}≤C makes the normalized errors vanish. This schedule eventually lies in PE7. At the permitted upper endpoint α of order L^{-1/2}, the term α²L² can grow; the author explicitly distinguishes validity of the inequality from convergence there.

I rechecked the relevant TE normalization:
\[
6rJ_3=\int Z_R^2\,d\nu_R^3,\qquad
6rK_3=\int_{\rm distinct}(Z_R-\widehat C_T)^2/\rho_T\,d\nu_R^3.
\]
The weak-L4 event estimate, Gram-error term and correction-square term respectively control the collision, covariance and source-correction contributions. The upper difference is O(R^{-1}) because the cross term is nonpositive. Cauchy–Schwarz bounds the lower difference by
Cδ_R^{1/3}R^{-1/2}+CR^{-3/2}. Consequently the symmetric error used in PE11, Cδ_R^{1/3}R^{-1/2}+CR^{-1}, is valid.

Jensen and the same weak-L4 bound give
\[
\tfrac23r^3\delta_R^2\le J_3\le C\delta_R^{2/3},\qquad r\ge c.
\]
Hence the stated positive-limsup and uniform-positive-lower-bound equivalences with the normalized Gaussian advantage follow on any PE10 schedule. They give equivalent missing premises; they do not create one.

NL's original sourced-plus-vacuum identity identifies U_X(i,j,k)/(2F_k) with a fixed-endpoint deletion-response mean. Its square is a square of this mean, including repeated labels. The outer-first infinite-state interpretation is the limit of finite-box numerical means, not a new convergence theorem for a nonlocal component law. PE section 7 observes these restrictions and does not infer a statement about the different single-current marked-odd native gain.

## 9. Independent analytic calibration and author computation scope

As a separate hand calculation, take one fair Ising spin, X=σ, and the actual observation Y=√s σ+Z. Then
\[
m(Y)=\tanh(\sqrt sY),\qquad
\ell_{\rm lin}(Y)=\frac{\sqrt s}{1+s}Y,\qquad U_X=2.
\]
A Taylor remainder with uniformly bounded small-s output moments gives
\[
m-\ell_{\rm lin}=-\frac{s^{3/2}}3H_3(Y)
+O_{L^2(p)}(s^{5/2}).
\]
This is exactly the sign and repeated-coordinate normalization of PE6. Its Gaussian reference energy is 2s³/3. In the actual output,
\[
E_pH_3(Y)^2=6+18s+9s^2+s^3,
\]
using the second, fourth and sixth Gaussian-mixture moments. The corrected-source numerator layer is
\[
h_3=-\frac{s^{3/2}}{3(1+s)}H_3,
\]
since X°=σ/(1+s). Thus the original-source replacement and actual-versus-noise weights differ at higher orders even in this smallest exact original model. This hand calculation is not an executed numerical test or a critical calibration.

I read the author's complete code and saved output without importing or executing the script. The exact part uses rational high-temperature weights on eight original finite graphs, keeps hidden spins in the marginal, expands n²/ℓ through degree six in √α, and subtracts the exact linear-regression series. Its separately formed ordered tensor checks and relative-source inequalities match the stated finite claims. The observed counts in the code and saved result are 342 spin configurations, 24 posterior coefficients, 171 ordered cubic entries and 513 relative-source checks.

The quadrature evaluates ℓ(m−b·y)² and ℓ(m−b·y−C)² in the same finite output experiment. Its two orders and four displayed strengths on three models are consistent with the scope in PE section 8. The reported difference 6.884683795282953×10⁻¹⁸ is a difference between two floating approximations, not a certified integral error. I did not reproduce that number by execution.

The PE author execution count remains one as recorded by the author. **This review performed zero numerical or symbolic checker executions.** Hash computation, JSON validation, proof reading and the hand one-spin algebra are not reclassified as independent runs. No critical simulation, interval certification or verification of an SQ asymptotic by finite data is claimed.

## 10. Final scope

PE8 and PE9 are proved with the same original target, actual output, full linear subtraction, repeated-inclusive tensor and original-SQ normalizer. The additional quantitative steps are PE17–PE18, PE21 at the cubic normalization, PE24–PE25 and PE26–PE29. GLM's likelihood mechanism and PC/PT/SW's complete tail and logarithmic window remain explicitly credited prior work.

No mandatory correction was communicated to the author and no PE author bytes were edited. The finite calibration supports the algebra within its stated scope; the uniform estimates and countable passage are analytic. The unresolved positive amplitude, all-scale pure-power spin-field law and full conformal covariance, including special conformal transformations, remain open.
