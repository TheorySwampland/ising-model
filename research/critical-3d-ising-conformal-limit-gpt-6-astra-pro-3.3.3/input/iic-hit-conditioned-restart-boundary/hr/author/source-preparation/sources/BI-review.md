# Complete nonauthor review of BI v1

Reviewer: foundation_audit. Date: 2026-10-09 UTC. Verdict: **PASS; zero mandatory corrections**. This verdict concerns the complete 224-LF manuscript, BI1–BI17, all unnumbered arguments and limit/scope prose, and all eleven review-request items. It is one new review of BI, not a new review of GM, H2, ADC, DCP or Panis.

The precise reviewed main is independent-iic-intersections-and-bubble-growth.md, 14380 bytes / 224 LF / 0 CR, SHA256 4079e82b41685ae7c4fc2bcb6356f08527218278f3b8d6cdd0c9f3f7b01011d4, Git blob 93134d8bc2b34dfc4e82f9706c5519e8ea33e785. Its 20-file author packet is bound by freeze SHA256 8fd4ff9e0c8336479f9ff5ae380b8153e415ea1e629bdabbd37b9a2ea4034230. The copied author packet remains byte-for-byte identical.

## 1. Independence, evidence and precise outcome

I froze a separate 15-file old-source preparation before receiving the candidate directory, main, request or formulas. That freeze is c414a9f089d917c564bbc446d6a77ae9d2d4e338dfaf94c96adc6513eefd53e2. The author then handed off BI v1. I read the whole candidate and the request, author-history file, source ledger and source-preparation scope; the proof reconstruction below is my own. I supplied no new BI proof step, example, repair or constant. Root supplied direction and received announcements, not a BI proof. The author is transport_review, also the author of the AR/GM antecedents.

My old roles include authorship of source-history and core/geometry continuations, authorship or coauthorship of several posterior continuations, and review of RM and other distinct predecessors. Those roles are disclosed rather than counted as evidence of BI. I was not the author or coauthor of BI or GM. No new ancestor review ticket is issued. H2's old reviewer explicitly disclosed targeted participation before its final freeze; this review does not relabel that old work as an untouched blind review.

The valid new conclusion is a lower bound of \(1/4\) for the probability of infinitely many common vertices in two independent, complete sourced-plus-vacuum IIC root components, for every specified finite root displacement. It is not an almost-sure conclusion, a common observation radius, a macroscopic-window intersection theorem, a native or proper-\(Q\) payment, a finite-source non-Gaussian amplitude or a conformal scaling result. The original research goal remains open.

## 2. Actual IIC law and inherited input (BI1–BI5)

The two random objects are independently sampled under \(P^{0\infty,\varnothing}\) and \(P^{x\infty,\varnothing}\). Each comprises its own sourced IIC current and its own independent vacuum current. Thus there are four currents in the product experiment, including when \(x=0\). The product rule used below is independence between the two complete experiments; it is not independence of two membership events inside either one.

I freshly read the complete frozen GM main and its complete NI review before candidate access. GM gives exactly the one-point law \(P(y\in C_r)=G(y-r)\) and the two-hit upper kernel
\[
 K_r(y,z)=\min\{G(y-r),G(z-r),G(y-z)[G(y-r)+G(z-r)]\}.
\]
Their complete-event/IIC limiting convention is retained. In particular no proper four-source normalization, shared vacuum, target conditioning or one-output denominator enters BI2. Repeated observation sites are included.

The spin kernel in BI1 is the critical free covariance of the prescribed zero-field nearest-neighbor Ising model on \(\mathbb Z^3\). It is nonnegative, even and positive definite, with \(G(0)=1\). Every fixed-distance value \(G(x)>0\) follows by comparison with a finite positive-coupling path. These are the properties used in the finite-width diagrams.

For every fixed real \(R>0\), the Gaussian observer is summable, so all masses and their second moments are finite even before invoking a diagram estimate. The Gaussian bubble is \(b_R=\sum w_RG^2\), distinct from \(\lambda_R=\sum w_RG\). DCP v2 Theorem 1.8 supplies divergence of the full critical bubble in dimension three. Monotone convergence gives \(b_R\uparrow\infty\). This is enough for BI16.

The stronger logarithmic box-bubble input is old H2. I read its full proof within H-main LF 1–175 and the relevant old review LF 1–210. The Gaussian is at least \(e^{-3/2}\) on the cube \(|y|_\infty\le R\), proving BI5 for \(R\ge1\). The author correctly distinguishes this old Hardy consequence from the literal DCP Remark 1.9, whose three-dimensional logarithm is a lower bound on the *square* of the box bubble. Later H annular or matrix statements are not premises.

## 3. Positive-definite contraction and second moments (BI6–BI10)

Let \(f\ge0\) be summable with nonnegative Fourier transform and \(f\not\equiv0\). Since \(f\) is real, the stated Fourier condition gives the requisite evenness and positive definiteness. A nonzero positive-definite function has \(f(0)>0\): the two-point positive semidefinite test bounds \(|f(z)|\le f(0)\). Hence \(b_f\ge f(0)>0\). The zero observer must be omitted from ratios, as the manuscript does.

The pointwise square \(A=G^2\) is positive definite by the Schur product theorem. Equivalently its finite positive spectral measure is the convolution of those of \(G\). Convolution with \(f\) multiplies that measure by the nonnegative continuous function \(\widehat f\), so \(A*f\) is positive definite. Its two-point test gives \(|(A*f)(r)|\le(A*f)(0)\); all summands are nonnegative, yielding \(0\le b_f(r)\le b_f\).

Weighted Cauchy gives \(h_f(x)^2\le b_fb_f(x)\le b_f^2\). Independently, GKS applied to \(\sigma_0\sigma_x\) and \(\sigma_0\sigma_y\) gives \(G(y-x)\ge G(x)G(y)\), even for repeated labels. Summation yields \(h_f(x)\ge G(x)b_f>0\). Thus BI7 has the right direction and no hidden root-independent lower constant.

For \(K_r^2\), the third term of the minimum and the elementary squared-sum inequality give
\[
 K_r(y,z)^2\le2A(y-z)[G(y-r)^2+G(z-r)^2].
\]
Symmetry in \(y,z\) converts the resulting double sum into \(4\sum_y f_yG(y-r)^2(A*f)(y)\). Bounding the convolution at its origin gives \(S_f(r)\le4b_fb_f(r)\). This reconstructs the factor four in BI8; no source or normalization is dropped.

Cauchy on the finite measure \(f_yf_z\) now gives
\[
 \mathscr D_f(x)\le\sqrt{S_f(0)S_f(x)}
 \le4b_f^{3/2}\sqrt{b_f(x)}\le4b_f^2.
\]
All sums include \(y=z\). At coinciding roots the two experiments are still independent, so \(EJ_f=b_f\), not the mass of a single IIC. The actual product law gives \(EJ_f^2=\sum f_yf_zp_0(y,z)p_x(y,z)\le\mathscr D_f(x)\), where \(p_r\) is the actual two-hit probability, not \(K_r\) itself.

For \(0<\theta<1\), Paley–Zygmund gives \(P(J_f\ge\theta h_f)\ge(1-\theta)^2h_f^2/EJ_f^2\). Replacing the denominator by \(4b_f^2\) weakens this lower bound in the correct direction. Combining with GKS proves every statement in BI10, including \(\mathscr D_f/h_f^2\le4/G(x)^2\). The all-observer fixed-root constant may depend on \(x\).

The Gaussian Fourier positivity is also verified in the selected GW source through Poisson summation. Finite nonnegative mixtures remain positive definite. For \(f=v*\widetilde v\), with nonnegative summable \(v\), one has \(f\ge0\), \(f\in\ell^1\), and \(\widehat f=|\widehat v|^2\ge0\). These change only deterministic observers, not the IIC source law. The diagram argument needs neither a critical spectral density nor critical square summability.

## 4. Translation energy and free critical passage (BI11–BI13)

I independently read official ADC v4 §5.2, including its subcritical Fourier passage. The model satisfies the nearest-neighbor reflection-positive infrared contract. On \(\beta_c/2\le\beta<\beta_c\), the constants in \(\widehat G_\beta(p)\le C/\mathcal E(p)\) can be uniform, absorbing the fixed lower bound on \(\beta\) and Fourier normalization. Subcritical summability gives a genuine Fourier function and Plancherel; the manuscript never applies that square directly to a critical spectral measure.

For \(a=|x|_2\ge1\), \(|e^{ip\cdot x}-1|^2\le\min(4,a^2|p|^2)\), while \(\mathcal E(p)\ge c|p|^2\) on the fundamental torus. Extending the nonnegative upper integrand to the enclosing ball is legitimate. In dimension three the radial integral is
\[
 C\int_0^{\pi\sqrt3}\min(4,a^2r^2)r^{-2}\,dr
 \le C\left(a^2\int_0^{1/a}dr+\int_{1/a}^{\pi\sqrt3}r^{-2}dr\right)
 \le Ca.
\]
This checks both the dimension and power of the displacement in BI12. At \(x=0\) the energy is exactly zero and no split is needed.

For fixed sites, free-boundary GKS monotonicity and finite-volume continuity give \(G_{\beta_c}^{\mathrm f}=\sup_H\sup_{\beta<\beta_c}G_{H,\beta}^{\mathrm f}=\sup_{\beta<\beta_c}\sup_HG_{H,\beta}^{\mathrm f}\). These are suprema of the same bounded family; their interchange is not an interchange of an infinite susceptibility sum with a limit. Therefore \(G_\beta(y)\uparrow G(y)\) in the specified critical free state.

The squared differences need not be monotone in \(\beta\); pointwise convergence plus Fatou is exactly the available argument. Applying it to the uniform BI12 bound gives \(\sum_y[G(y-x)-G(y)]^2\le C_{\rm tr}|x|_2\). No critical uniqueness, critical \(G\in\ell^2\), summability of the critical covariance or four-dimensional triviality is assumed. In particular this argument remains compatible with the divergent bubble.

## 5. Finite scales, growing roots and infinite intersection (BI14–BI17)

The sign \(b_R-h_R(x)\ge0\) is a consequence of BI7, not a sign of its individual summands. Cauchy and \(w_R\le1\) separately give the absolute-value upper bound \(|b_R-h_R(x)|\le\sqrt{b_R\mathcal E_{\rm tr}(x)}\). Dividing by \(b_R>0\), retaining nonnegativity of \(h_R\), proves BI14, including \(x=0\).

For \(q=C_{\rm tr}|x|_2/b_R<1\), substituting \(h_R/b_R\ge1-\sqrt q\) into BI9–10 proves both inequalities in BI15. For fixed \(x\), \(b_R\to\infty\) makes this ratio tend to one. The explicit estimate also proves the stated deterministic-family assertion when \(|x_R|=o(b_R)\). The sufficient \(o(\log R)\) range follows from H2; a small model-dependent multiple of \(\log R\) gives a fixed \(q<1\). The quantitative criterion, rather than an unspecified uniformity over all families, is the operative bound.

For roots at displacement comparable to \(R\), the displayed method does not prove the required lower bubble bound. The real-space infrared estimate yields only the upper bound \(b_R\le CR\) by Gaussian shells. The author does not reverse it, assume a two-point exponent, or turn a limitation of this proof into a counterexample.

To prove BI16, keep a single fixed \(x\) and the same two independent IIC samples as \(R\) changes. Then \(J_R\uparrow N_x\). The mean \(h_R\to\infty\), and \(h_R/b_R\to1\). For each fixed integer \(m\) and \(\theta\in(0,1)\), all sufficiently large \(R\) have \(\theta h_R\ge m\), so \(\{J_R\ge\theta h_R\}\subseteq\{N_x\ge m\}\). The limiting Paley–Zygmund lower bound is \((1-\theta)^2/4\).

Continuity from above as \(m\to\infty\), then \(\theta\downarrow0\), gives \(P_x(N_x=\infty)\ge1/4\). The same numerical bound holds for each specified \(x\), hence for the infimum of these global-event probabilities. It does not assert a common radius or a window estimate when the root displacement moves with \(R\). No exchange of probability spaces is hidden in the fixed-\(x\) proof.

The finite-bubble comparison is also correct: the actual one-point product law and Tonelli give \(EN_x=\sum_yG(y)G(y-x)\le\sum_yG(y)^2\) by unweighted Cauchy. Finite expectation then implies almost-sure finite intersection. In the divergent case, infinite mean alone would be insufficient; the diagram second moment is the essential extra input. Omitting the translation estimate still permits the weaker \(G(x)^2/4\) conclusion by GKS, with diverging \(h_R\ge G(x)b_R\).

The proof supplies no tail zero-one theorem. Root-component intersection is not here shown invariant under finite current edits, so neither one-endedness nor finite-edit arguments silently raise \(1/4\) to one. Finite-source pair-plus-vacuum root components are finite under the inherited law, and the event of infinitely many common vertices cannot be passed backwards through local IIC convergence. The explicit finite-source/native boundary is correct.

## 6. Source scope, limiting contract and execution

The independent preparation freshly read GM 201 LF and its complete review 114 LF, H2 main 1–175 and old review 1–210: 700 distinct repository LF. An early message had reported an unrelated historical count of 165 LF for GM-review; the actual complete file read was the correct 18212-byte / 114-LF object. This reporting error was corrected and documented before the preparation froze; no missing review segment is concealed.

After candidate handoff I freshly selected GW main 65–122 and review 45–79: another 93 LF, for 793 distinct repository source LF in this review chain. GM/H2 are copied exactly in the prior preparation; GW is copied exactly inside the frozen author packet. The rest of those long GW and H files is not claimed freshly read. The candidate's 224 LF and review-request/history/ledger are separate from this source count.

Primary reading is parsed official HTML, not downloaded raw PDF or visual page inspection. ADC v4 renderer 680–749 covers complete §5.2; DCP v2 renderer 215–254 covers Theorem 1.8, its complete displayed proof and Remark 1.9. After handoff I independently opened Panis v2, adopting renderer 142–209 and 438–479 for its law, theorem and localized high-dimensional comparison. Total adopted primary scope is 220 renderer lines. Extra returned context is retained in receipts but does not become whole-paper reading or new theorem validation.

Panis's relevant \(P^{0\infty,e_1\infty}\) experiment combines two sourced currents into a single union, with the cited localization statement in dimension \(d>4\). That is different from the present product of two sourced-plus-vacuum IIC experiments. The bounded Panis comparison is not a premise of BI1–17, does not claim a complete reread of its proofs, and does not establish literature-wide novelty or absence.

All IIC complete-event and free-volume conventions are inherited from the explicitly read GM contract. At fixed width the complete deterministic observer follows by Tonelli and the deterministic summable Gaussian bound. The subcritical \(\beta\) passage is a separate spin-correlation calculation completed before applying its conclusion to critical IIC observables. BI does not select or alter an SQ family, assume deficit collapse, or prove a conformal field statement.

Execution is analytical throughout: zero mathematical programs, zero numerical/symbolic experiments and zero received helpers executed. The independent preparation used one self-written metadata invocation; this final review uses one further self-written metadata invocation only to verify hashes, copy bound objects and freeze evidence. Read-only shell displays and official web open/find calls are not mathematical validation. The original author packet, old preparation, repository and remote are unchanged.

All eleven requested risks are resolved within these scopes. No mandatory mathematical, normalization, law, limit, source-attribution or role correction was found. The PASS applies to BI v1 with its stated finite-scale criterion and its global probability lower bound, retaining every open boundary above.
