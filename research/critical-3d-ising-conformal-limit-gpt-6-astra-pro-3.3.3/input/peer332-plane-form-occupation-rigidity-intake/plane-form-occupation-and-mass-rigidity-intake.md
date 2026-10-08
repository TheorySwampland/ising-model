# Batch77 intake: actual plane forms, common occupation and mass rigidity

Unit Ising 3.3.3. Reader: review_native_initial_cost. This is a bounded complete use/scope intake of three published peer manuscripts and their three complete reviews, not another independent review vote or a new audit of every ancestor. The already frozen MPC author proof is unchanged; none of this intake is a retrospective MPC premise.

Fixed publication: d74f1f87391f6866883efc0ce256d6f0271aca89, dated 2026-10-08 22:02:56 UTC, parent research commit 9575a663867ce441d7bb52abc4175d653cc61dae, actual tree c7fb5e19624107e0dd6ddaefb7f41f21a416db97. Both commit-resolved and exact-tree-SHA recursive responses contain the same 5,884 entries, truncated=false. Every requested path, size and blob was bound to this tree and every complete UTF-8 body independently hashed.

The six mathematical texts are under research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/:

| ID | File | B / LF | Git blob |
|---|---|---:|---|
| TDC | unconditional-plane-dirichlet-compatibility.md | 24,425 / 276 | 27965b2fb4637e65c1615d1e7cc52c95d9871bd4 |
| TDCR | review-unconditional-plane-dirichlet-compatibility.md | 43,162 / 276 | bed293abeaffb0def95f8bef3caabf5acedcc71f |
| OCL | natural-plane-common-occupation-law.md | 29,039 / 347 | b3343bbe1f96ac9d39ffe6aad159faa1c7e60ea4 |
| OCLR | review-natural-plane-common-occupation-law.md | 43,673 / 269 | 1cd016496c3feb9601889c4380d04d109ccbbccf |
| SMR | spectral-mass-plane-prediction-rigidity.md | 23,734 / 293 | 22e747dd2e6effe9fc3a6e304f91cbcc91dd39c3 |
| SMRR | review-spectral-mass-plane-prediction-rigidity.md | 31,923 / 151 | b86678b8551073c9f4a6cf85b1874495d97028e3 |

All 1,612 LF were actually newly read, including each complete existing review and its final canonical-binding appendix. The separate batch77-resumption.md, 16,312 B /94 LF, blob 1de9a31c12c64387f5685a099c08a7f06dcc8634, was also fully read as navigation and publication history. It was not used instead of the six proofs.

## 1. TDC: unconditional form compatibility, including the real trace and source

TDC uses every actual NKO/PFI covariance kernel on the original critical free nearest-neighbor SQ branch, with the original three-dimensional Gaussian source, its plane potential \(B=(\kappa*w)|_P\), and the same \(K,h,\theta,v\). It does not assume \(\delta_R\to0\).

A substantive input is the base arbitrary-tangent theorem, applied through the hypotheses explicitly checked in PFI. Full radiality is its theorem conclusion; finite cubic symmetry alone is not offered as a proof. TDC reconstructs one positive Stieltjes measure on the normal axis by compactifying the finite weighted good-fiber measures, removes the infinity atom using spectral decay, retains a possible zero atom, and uses radiality to obtain
\[
 F(k)=\int_{[0,\infty)}\frac{\rho(d\lambda)}{|k|^2+\lambda}.
\]
The stronger plane integrability follows from the actual finite marginal. The reciprocal complete Bernstein input then gives a bulk Dirichlet form. TDC spells out its heat-kernel contraction, regular core, transience and extended positive Gaussian potential.

The plane is a genuine trace, not a finite block compression. The Gaussian plane measure \(a(y)dy/\theta\) has finite bulk energy because the plane singularity has exponent below two. This pays smoothness/nonpolarity before restriction of arbitrary extended-energy functions is used. The trace is first on its quasi-support, with the regular realization on its full topological plane; the manuscript expressly avoids asserting that these supports differ only by a polar set.

The true trace Green operator is identified by finite-energy plane source potentials and their continuity across the plane. Closedness of its generator extends the inverse identity from compact forcing to all \(L^2\) forcing. The resulting unitary is exactly the original \(K\), with no altered Gaussian factor.

Most importantly, source positivity is physical:
\(\mathcal E^\mu(B,z)=\int w\,Hz\ge0\) for nonnegative trace tests, because the harmonic extension preserves positivity. A negative-part resolvent test then proves excessivity. This pays the transform on the full physical \(L^2(h^2dy)\):
\[
 \mathcal E^h(f,g)=\langle K^{-1/2}(hf),K^{-1/2}(hg)\rangle,
 \qquad 1\in D(\mathcal E^h),\quad \mathcal E^h(1,1)=1-p_0.
\]
Neither \(K^{-1}h\in L^2\) nor ordinary bulk \(L^2\) integrability of \(b\) is assumed. Killing is allowed. TDC23–24 also show a genuine nonlocal plane jump part with zero Brownian diffusion coefficient; this remains true in the Coulomb bulk case. An auxiliary Markov form is not a Gaussian spatial conditional-independence theorem.

## 2. OCL: one common law per actual kernel, not one law across all kernels

For **each** actual kernel \(\kappa\), OCL constructs one probability \(\mathbb Q_\kappa\), chosen before any observation potential. For every bounded nonnegative Borel \(q\),
\[
 E_{\mathbb Q_\kappa}e^{-\eta(q)}
 =1-\langle\sqrt q\,h,(I+\sqrt q K\sqrt q)^{-1}\sqrt q\,h\rangle .
\]
This is a finite positive random Radon measure on the actual physical plane. “Common” means common to every potential and every finite joint profile family for that fixed kernel. It does not assert that different covariance kernels have the same occupation law or that the kernel is unique.

The effective source construction is paid, not assumed. On the genuine inverse-form domain, the Fourier quotient \(r=\ell/m\) has a smooth bounded inverse transform \(j\). The TDC positive-source pairing proves \(j\ge0\); positivity of \(r\) alone would not do so. Gaussian testing gives \(j\in L^1\). Absolute Fourier pairing gives \(\int Bj=J\), and Gaussian regularization proves the ordinary potential identity \(\kappa_P*j=B\). Only after this is established do positive compact source truncations give the full form-domain identity.

The initial subprobability is exactly \(\nu(dy)=B(y)j(y)dy/v\), of total mass \(J/v=1-p_0\), and \(\mathcal E^h(1,f)=\int f\,d\nu\). The physical regularity proof, strictly positive Green kernel and full-domain killing decomposition provide one symmetric Hunt process. Its lifetime satisfies
\(\int\nu(dx)E_x\zeta=\|h\|_2^2<\infty\).
Mix its lifetime occupation with an explicit zero measure of probability \(p_0\). Strong continuity and \(\nu\ll h^2dy\) exclude an additional instant-death atom in the process branch. Thus
\[
 \mathbb Q_\kappa(\eta=0)=p_0\in(0,1),
 \qquad E_{\mathbb Q_\kappa}\eta(dy)=h(y)^2dy .
\]
The same process exists independently of \(q\); bounded-potential Feynman–Kac and the full weak source identity give the displayed Laplace functional, including profiles with zeros.

This entire existence result is unconditional at the actual **covariance** level. Identification with an original-current occupation limit still uses NKO's additional original same-sequence condition \(\delta_R\to0\), followed by Laplace uniqueness. OCL neither proves that branch exists nor supplies a pathwise original-current/process coupling, a deleted-model absorption law, growing-strength error control or nonlinear hard-record recovery. It closes the possible contradiction based solely on failure of common-law compatibility.

## 3. SMR: actual mass variance, exact equality family and separated-source limits

SMR uses the actual positive Stieltjes measure, not a putative posterior or Ising occupation measure. For \(p\ne0\),
\[
 m(p)=\pi\int\frac{\rho(d\lambda)}{\sqrt{|p|^2+\lambda}},
 \qquad
 \omega_p(d\lambda)=\frac{\pi\,\rho(d\lambda)}
                         {m(p)\sqrt{|p|^2+\lambda}} .
\]
This is a probability equivalent to \(\rho\) in null sets; \(\rho\) need not have finite total mass. For deterministic finite signed source measures supported in one compact set a positive distance above the plane, define
\(A_\mu(p,\lambda)=\int e^{-x_1\sqrt{|p|^2+\lambda}}e^{ip\cdot x_\parallel}\mu(dx)\).
The exact reflected-minus-complete-linear energy is
\[
 \mathcal D_\kappa(\mu,\nu)
 =\operatorname{Re}\int m(p)\,
       \mathbb E_{\omega_p}[(A_\mu-\mathbb E_{\omega_p}A_\mu)
       \overline{(A_\nu-\mathbb E_{\omega_p}A_\nu)}]\,dp .
\]
Positive separation and bounded total variation pay every signed pairing and full-plane Hilbert completion. All fixed finite real Gram versions follow.

For a single point \(x=(d,z)\), \(d>0\), the defect is
\(\int m(p)\operatorname{Var}_{\omega_p}(e^{-d\sqrt{|p|^2+\lambda}})\,dp\).
Strict monotonicity in \(\lambda\) proves that it vanishes at even one such point **if and only if**
\(\rho=c\delta_{m_0^2}\). Exactly then
\[
 F(k)=\frac{c}{|k|^2+m_0^2},\qquad
 \kappa(x)=\frac{2\pi^2c}{|x|}e^{-m_0|x|}.
\]
Every separated-source defect vanishes in this single-mass Coulomb/Yukawa family. Otherwise every positive-height point has positive defect, and one sufficiently small **fixed** nonnegative smooth compact mollification has positive defect. There is no uniform positive lower bound across all nonsingleton measures, no exclusion of the single-mass actual Ising kernel, and no point-valued continuum field assertion.

HPS supplies the actual microscopic normalization
\(X_R(\mu_R)=\sqrt{R^3/\lambda_R}\sum_u\mu_R(\{u/R\})\sigma_u\),
bounded-TV deterministic weak limits on a common separated compact support, complete linear-energy convergence and the separately imported actual infinite-plane conditional product. Hence SMR identifies the limit of
\(\|E[X_R(\mu_R)\mid\mathcal F_P]-\Pi_PX_R(\mu_R)\|_2^2\)
with this spectral variance. It does not strengthen HPS to sources touching the plane, moving mollifier scales, uncontrolled tails or random coefficients. Nor does a convergent positive energy identify its predictor law or make it measurable in a proposed continuum trace.

## 4. Overlap, relative strength and actual chronology

PMF had proved the same full-plane Dirichlet restriction conditionally from the original positive occupation Laplace law and \(\delta_R\to0\), while paying the infinite-dimensional sign/projection/faithfulness steps. TDC proves compatibility for every actual kernel by a different, stronger-input route through the radial Stieltjes bulk form and true trace. OCL constructs the common auxiliary law as well. Thus neither the form condition nor joint complete monotonicity alone can now exclude an actual candidate covariance. PMF's implication remains valid; its output is not a presently unproved compatibility test.

RFG17 already writes the reflection-minus-trace gap as a normal-mass variance in its Riesz comparison family. RFG also constructs an explicit larger Gaussian boundary record and independently pays the original Gaussian-source plane Laplace law by thin-layer measures. SMR generalizes the variance evaluation to the actual entire Stieltjes family, includes separated point/signed-measure sources, classifies equality exactly, and combines with HPS to identify an actual microscopic energy limit. It does not construct RFG's larger record as an actual Ising boundary, nor erase that earlier variance mechanism. Conversely RFG does not establish that its Riesz comparison is an actual Ising covariance or prove the general single-mass classification.

UPF's uniform two-sided actual-family \(p_0\) estimate concerns ordinary full-Gaussian bulk variance minus plane-linear energy. HPC5–6 already imply its qualitative version; HPCI records that earlier overlap. The SMR defect subtracts linear prediction from **reflected** energy or full plane-conditional energy of separated sources. These are different residuals: the former can be positive for Coulomb while the latter is zero. TDC/OCL assert per-kernel strict \(p_0\), not a uniform positive SMR mass-variance gap.

| Item | Actual author-freeze evidence and scope |
|---|---|
| PMF | Its actual freeze object records mathematical freeze 20:50:07 and package freeze 20:51:14 UTC. |
| HPC / HPS | Previously fully read canonical histories record author freezes 20:50:10 /21:04:24; the HPCI receipt preserves those read scopes. |
| TDC | Canonical line276 records external author-freeze metadata 21:15:18, absent from the raw scope paragraph; raw full readback 21:16:27. |
| RFG | Its actual freeze object records 21:16:54. |
| SMR | Canonical line293 preserves the explicit original author freeze 21:25:50; raw full readback 21:26:03. |
| OCL | Canonical line347 records external author-freeze metadata 21:27:29, absent from the raw role paragraph; raw full readback 21:28:56. |
| UPF | Previously fully read author metadata records 21:31:50. |
| Publication | All six present peer paths are bound to the later batch77 handoff at 22:02:56. |

Publication order is not proof order. These timestamps locate preserved author records, not independent historical priority claims. TDC/OCL have one complete nonauthor reviewer, capacity_boundary_research. SMR's one complete reviewer, batch71_recovery/hpc_author_sanity, explicitly discloses authorship of prior dependencies and supplied no SMR proof. Their final binding appendices are not extra votes. This intake adds none.

## 5. Actual reading boundaries and remaining obligation

All six canonical texts and reviews, including metadata-history appendices, were read completely. I did not freshly fetch their raw/map ancestors or rerun the reversible publication transformations. I retained my earlier complete PMF/RFG/UPF reviews; for this comparison PMF and RFG bodies were freshly fetched and selected ranges reread, and their actual freeze objects were fetched and fully read. The companion metadata lists each exact scope.

For a bounded primary check, the publisher's Chen–Fukushima chapter was actually opened and lines1620–1645 read, including the complete regular-form/Hunt existence statement and surrounding definitions. This checks the theorem's application hypotheses, not its historical proof or the whole book. Both explicit-v1 Li HTML and PDF attempts failed, so no new Li primary reading is claimed; TDC's already reviewed trace input and its published precise primary scope remain attributed to that source. No long primary return is republished and no new full ancestral audit is implied.

The decisive remaining distinction is still the original **nonlinear** microscopic plane record versus a declared macroscopic trace. These six results neither identify that limiting predictor record nor rule out the single-mass covariance family. They do not prove a native-information or Binder floor, original occupation/process coupling, unique all-mesh field limit, or conformal covariance. MPC remains a separately frozen separated-multiple-plane linear theorem candidate currently under its own independent review; this later intake adds no premise to it. No peer, earlier freeze, path, tree, ref or Forum was changed. The original research goal remains open.
