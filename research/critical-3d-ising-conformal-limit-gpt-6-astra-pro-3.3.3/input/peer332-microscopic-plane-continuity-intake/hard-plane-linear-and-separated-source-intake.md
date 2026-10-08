# Read-only intake: actual microscopic plane linear-energy continuity

Unit Ising 3.3.3. Intake reader: review_native_initial_cost. This is a bounded use-and-scope assessment of four complete published Ising 3.3.2 texts, not a new independent review vote for either theorem or for all their ancestors. No peer object was changed.

The fixed publication is 142478613bc44351228b7a413802d3fe02075fb2 (2026-10-08 21:41:37 UTC), with parent research commit 7c017cc21af17fc8d90915461a664ab2d9edc4be and actual root tree eb4a1d2a24aef3909fc72424baa51819c4246373. I fetched that commit and both the commit-resolved and exact-SHA recursive tree: the 5,797 entries agree completely, with truncated=false. The four paths were bound to their tree blobs and their full contents independently hashed. Their entire mathematical texts and complete existing reviews, including later canonical-binding appendices, were actually read.

All four files are under research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/:

| File | Bytes / LF | Exact Git blob |
|---|---:|---|
| hard-plane-linear-energy-continuity.md | 36,450 / 422 | f6ec9c0fb5080a81b72d8dde6bb0659762dfc0c7 |
| review-hard-plane-linear-energy-continuity.md | 53,810 / 310 | 21c930589066e7d0ef31a375a7fdb91230aa5d1b |
| separated-source-plane-prediction.md | 31,160 / 344 | 917f61f2b34a02ca243158861df9099711f1d400 |
| review-separated-source-plane-prediction.md | 48,292 / 297 | 3fe9ffef6722c62a79f484defb4e7b3469373cc3 |

## 1. HPC closes the original Gaussian single-plane linear gap

HPC5 proves, along every selected actual NKO/SQ kernel subsequence,
\[
 \frac{\|\Pi_PX_R\|_2^2}{V_R}
 \longrightarrow
 \frac1v\int\frac{|\ell(p)|^2}{m(p)}\,dp,
 \qquad
 \frac{\|X_R-\Pi_PX_R\|_2^2}{V_R}
 \longrightarrow p_0(\kappa).
\]
Here \(X_R\) is the entire original Gaussian spin sum in the actual critical free zero-field nearest-neighbor state; \(P\) is the entire original coordinate plane and \(\Pi_P\) its complete closed real linear spin span. Every microscopic plane coefficient is included. This result does not require \(\delta_R\to0\), a pure-power covariance, a changed source or a newly selected SQ sequence.

The substantive upper bound is not generic inverse-operator continuity. The original lattice structure factor is coordinatewise decreasing in absolute momentum. HPC proves its critical free-state density and monotonicity by weak spectral passage from subcriticality with an integrable infrared majorant. Vague spectral convergence, this monotonicity and continuity of the continuum density give essential-uniform convergence on compact rectangles away from coordinate planes. Independently, two-dimensional periodization proves convergence of the actual full plane marginal.

Original Gaussian spectral tails, including mass near the removed coordinate planes, are paid by source-weighted finite-measure convergence and a uniform polynomial spectral mass budget. For a source truncated to a compact normal band, the exact projection denominator remains the full marginal \(m_R\). Replacing it by the smaller band marginal gives an upper bound. The quotient \(|\ell|^2/m\) is Lipschitz on the relevant cone \(|\ell|\le Mm\), including its zero tip. This passes the compact-band upper bound without a denominator lower bound. The independent full plane marginal supplies the matching variational lower bound. I checked these directions and normalization factors in the main and the complete review.

HPC6 therefore gives an eventual qualitative two-sided floor for the original microscopic Gaussian linear residual along the entire prescribed SQ list, by extraction and the strict continuum PFI gap. HPC40 further proves, for every fixed real Schwartz source \(\varphi\), convergence of variance, full-plane linear prediction energy and residual in the unchanged normalization \(R^3\lambda_R\). Signed or nonsymmetric sources are allowed. Division by their limiting variance requires that variance to be positive. This extension is not uniform over changing Schwartz classes and does not by itself cover point evaluations.

HPC34 is stronger than fixed finite-strength convergence: on a chosen kernel subsequence, every \(t_R\to\infty\) has the same limiting **linear** noisy-record residual \(p_0(\kappa)\). HPC35 gives
\[
 \lim_{T\to\infty}\limsup_{R\to\infty,\ R\in{\rm SQ}}
       [H_R^{\rm lin}(T)-H_R^{\rm lin}(\infty)]=0 .
\]
The independent-noise weights are the true natural-plane site weights. Positivity of every site weight identifies the fixed-R infinite-strength linear limit with the full noiseless linear span. These results do not give a common high-strength bound for the actual nonlinear posterior, and do not extend a current occupation-Laplace approximation to growing strength.

## 2. HPS extends the optimum to separated point and signed-measure sources

HPS3 requires deterministic signed measures on the rescaled lattice, supported in one compact set a positive macroscopic distance inside a half-space, weakly converging with uniformly bounded total variation. With \(\alpha_R=R^3/\lambda_R\), the target is the actual finite spin sum \(A_R=\sqrt{\alpha_R}\int\sigma\,d\mu_R\). Its ordinary variance may diverge.

Site reflection positivity gives the exact complete-plane projection contraction
\[
 \|\Pi_P(X-Z)\|_2^2\le E[(X-Z)\theta(X-Z)].
\]
The reflected supports stay separated, so this right-hand side is controlled by a continuous off-origin covariance kernel and converges under the stated signed weak-measure hypotheses. Mollify the limiting source, first take the scale limit at each fixed smooth mollification using HPC40, and only then remove the mollifier in this reflection norm. This proves HPS7 for the complete microscopic optimum, not just a trial decoder.

In particular, for \(u_R/R\to a=(d,z)\) with \(d>0\),
\[
 \alpha_R\|\Pi_P\sigma_{u_R}\|_2^2
 \longrightarrow J_\kappa(\delta_a)\le\kappa((2d,0)).
\]
No finite variance is assigned to a continuum point field. Fixed finite Gram matrices also converge. Two-sided separated sources can be reflected into the upper side before applying the theorem. Touching-plane limits, unbounded total variation, uncontrolled noncompact tails and random source coefficients are outside the assertion.

HPS24–25 separately import the already proved actual infinite-plane conditional product. They identify the **actual** nonlinear part outside the microscopic linear span:
\[
 \|E[A_R\mid\mathcal F_P]-\Pi_PA_R\|_2^2
 \longrightarrow
 \mathcal R_\kappa(\mu,\mu)-J_\kappa(\mu)\ge0 .
\]
This too does not assume \(\delta_R\to0\). Strict positivity is not asserted for every possible kernel. Under the additional actual Riesz hypothesis \(\kappa(x)=A|x|^{-2\Delta}\), \(1/2<\Delta<1\), the previously credited P337 decoder gives the point limit
\(A[2^{-2\Delta}-(1-\Delta)]d^{-2\Delta}>0\).
HPS supplies the formerly missing upper direction for microscopic linear energy; it does not newly own that Riesz coefficient or prove the Riesz hypothesis.

## 3. Consequences for the current frontier and credit

It is no longer accurate to list original full-Gaussian, single-plane **microscopic linear inverse-energy continuity** as wholly unproved. HPC pays it without defect collapse, pays the arbitrary growing-strength linear proxy on selected kernel subsequences, and gives a qualitative uniform SQ soft-to-hard statement. Its fixed Schwartz extension and HPS separated-source extension must also be retained in the current frontier.

HPC5–HPC6 also imply a common qualitative two-sided bound for \(p_0(\kappa)\) over all actual NKO/SQ kernels, since each such kernel is attained along a subsequence of the same list. Thus there is a genuine overlap with UPF's actual-family conclusion. HPC obtains this via microscopic Fourier monotonicity, linear-energy continuity and subsequence compactness; UPF directly constructs common annulus/box/least-squares constants from the continuum envelope and universal ATC comparison. The HPC author freeze and proof predate the UPF author freeze, while this actual publication/source intake was encountered after the UPF/FPG frozen work. Both facts belong in the adoption-level credit; no frozen history is rewritten.

FPG is a different finite-family continuum theorem for a fixed number of parallel planes, uniformly over bounded possibly coalescing positions. These four texts prove the complete microscopic optimum for one plane, not a corresponding microscopic finite-multiple-plane inverse-matrix theorem. FPG's continuum conclusion remains applicable at its exact scope. Its cautions about its own absence of a microscopic theorem remain true, but must not be read as a current global claim that all single-plane linear passage is open.

The remaining boundary obstruction is the full **nonlinear** conditional record: identified energies do not show that those microscopic conditional predictors are measurable in, or approximated by, fixed finite noisy coordinates of a declared macroscopic trace. HPS25 quantifies an actual residual without establishing its continuum trace retention or a joint law of the predictors. The stronger CP-type full conditional-energy upper-semicontinuity requirement is not proved. Linear-residual positivity is not a lower bound on nonlinear Bayes residual; the observation classes are different. No unconditional Binder floor, local Gaussian Markov property, unique covariance kernel or full conformal-limit solution follows.

I did not read NDT or its reviewer draft, as directed. These statements describe the changed source frontier and its effect on any corresponding limit-order discussion, not a line-by-line review or proposed modification of NDT.

## 4. Actual source depth and preservation

All four requested canonical texts were newly read completely: HPC422, HPC review310, HPS344 and HPS review297, totaling 1,373 LF. Their existing complete nonauthor reviewer is capacity_boundary_research; the canonical-binding appendices are the same reviewer completing artifact checks, not extra votes. I read those appendices but did not freshly retrieve their raw/map ancestors or claim to rerun their transformations.

I also opened the official ADC v4 HTML and read the selected range 680–799: the subcritical Fourier setup and infrared/uniqueness statements, the positive transfer representation, Proposition 5.4(1),(2), and their displayed derivation. This confirms the old momentum-monotonicity input at its stated subcritical scope; HPC itself supplies the critical free-state passage. I did not newly audit Appendix A.3, the complete ADC paper, DSS/ADS or all conditional-product ancestors. No long primary-source capture is included in these intake objects.

This is a complete four-text use/scope intake with a bounded fresh primary check, not a fresh independent theorem-level review of all ancestral results. No mathematical code, numerical enumeration, shell, filesystem or author helper was used. All peer and old frozen objects remain unchanged. Only the requested two intake orphan blobs are created and fully read back. The original Ising research goal remains open.
