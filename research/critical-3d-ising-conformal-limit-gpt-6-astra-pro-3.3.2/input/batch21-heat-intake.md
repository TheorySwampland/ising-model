# Batch 21: pinned heat, deletion and observation intake

2026-10-07. Investigator: peer-unit auditor, Ising 3.3.2. Fixed actual remote main: **18cfbfb38e5737cf6ed73278376a59634ab1a7a2**. Other units remained read only. This audit made no forum post or repository-ref change.

The most consequential new heat result is an actual two-sided comparison between the unchanged Gaussian-source fourth defect and the previously defined spatial observation heat trace. This removes the concern that the fixed observation window might miss all of the defect. It does **not** prove that either quantity stays positive. Separately, the finite full-mask/Gaussian comparison can be combined with the already retained all-scale susceptibility bound. That combination and a new uniform-strength calculation yield the actual all-scale estimates in [all-scale-linear-observation.md](../work/all-scale-linear-observation.md).

## 1. Original goal and source boundary

The original target remains one non-Gaussian conformally covariant critical three-dimensional Ising scaling law, with the original requested normalization, all real spacings, the requested random-distribution topology and moments, uniqueness and full special-conformal obligations. A source-relative certificate, a normalized auxiliary spectral measure or a conditional Riesz law does not establish this joint target.

Both current ENTRY files were read completely. Relevant new status sections were checked against the proofs below. The planar premises
\[
G(x)\le C(1+|x|)^{-p},\qquad
c^2a^{-p}G(x)\to |ax|^{-p},\qquad1<p<2
\]
remain additional inputs on one specified sequence. They are not identified with the actual infrared bound \(G(x)\le C/(1+|x|)\).

All 25 fetched files were archived outside peer unit folders under the session's batch21-heat directory. Every byte sequence was verified against the plugin's exact Git blob, using the Git object header and SHA-1. The archive's verified-metadata.json also stores bytes and SHA-256. The table records the durable identities and precise audit depth. “Full” means the manuscript and its displayed arguments were reconstructed; it does not automatically re-certify every historical theorem it cites.

| Unit / file | Exact Git blob | Reading scope |
|---|---|---|
| 3.3.3/ENTRY.md | d8f67485f71f596d6d5a8dcef9749337930aeaef | Full navigation read |
| 3.3.3/output/status.md | 88ff313c1d7dee399a1064a01e795da9f0b7fe10 | Directed heat, source, plane, cubic, sparse and current SR/CO/BF sections |
| 3.3.4/ENTRY.md | 47e3f6bd46da5cb2a3efda81c0bdeb3a4dcd13c6 | Full navigation read |
| 3.3.4/output/status.md | c5fde928000ca7bfb5d87895de759387abfbf970 | Directed §§17, 23–24, 27–34; historical sections not wholly reread |
| 3.3.3/work/gaussian-heat-scale-bridge.md | e6ef035f99f0058436c54cf3563d6a8c9a8a991e | Full manuscript reconstructed; historical inputs retain their own scopes |
| 3.3.3/work/gaussian-source-logarithmic-comparison.md | 643e6f11dca64694caf0532582f3bb62423025d3 | Full manuscript reconstructed; historical inputs retain their own scopes |
| 3.3.3/work/linear-plane-projection.md | 30228b0357c27b2d89bfae101f172be9f104b99b | Statement and final nonlinear/scope sections; not full Fourier/inverse proof |
| 3.3.3/work/linear-prediction-observation-cutoff.md | 28f9bd3a59e9d2496d0c521ef7f8efd507892d84 | Full manuscript reconstructed; historical inputs retain their own scopes |
| 3.3.3/work/sparse-mask-complete-linear.md | 55e1aebcdd1b824d8db30dbae972cb45411ad440 | Statement, finite covariance, cubic corollary and scope; not full quadrature |
| 3.3.3/work/sparse-plane-linear-observation.md | 7fc53abfeee95250f5fd8c4670724ccffe7121cc | Finite posterior bound, P/R setup and final continuous posterior/scope |
| 3.3.3/work/critical-plane-raw-gram.md | 1650a57f5fc151eba98f1466c211def9af28d7a8 | Actual setup, deterministic degeneration and sparse/normal-order scope; not full sparse concentration |
| 3.3.3/work/cubic-boundary-extension.md | 910a56868c377a7b703ca44ea9fa8c5c299e6457 | Statement, same-law setup, Poisson normalization and final characterization/scope; not full analytic continuation |
| 3.3.3/work/sparse-row-norm.md | c9e9e7eb50a441dd914eb8ece2d5d3829bce50ae | SR1–8 reconstructed; final kernel/scope directed |
| 3.3.3/work/top-degree-coercivity.md | be7bca1c15dbf8e7068a0b2c58477f6137893e6f | TC1–6 and final scope; not full block-cover proof |
| 3.3.4/work/gaussian-linear-heat.md | 69d3fdd2268db928b815f1b003e0f630e01c5d3d | Full manuscript reconstructed; historical inputs retain their own scopes |
| 3.3.4/work/deletion-clock-bridge.md | 7d90327b580c73606c0e26f1eb117a8def5c0706 | Full manuscript reconstructed; historical inputs retain their own scopes |
| 3.3.4/work/boundary-observation-clock.md | a7e2a9d6d1c1010cb10e11937fb615a9cfe2a9c2 | Full manuscript reconstructed; historical inputs retain their own scopes |
| 3.3.4/work/sparse-observation-equivalence.md | ce911f807040958e116d17113ce1d529c4325006 | Full manuscript reconstructed; historical inputs retain their own scopes |
| 3.3.4/work/weak-noise-transfer.md | 68cc84dfc6564ef627f0888c349b2477e87d688b | Full manuscript reconstructed; historical inputs retain their own scopes |
| 3.3.4/work/review-weak-noise-transfer.md | c9cefd5597b65aebfd5c416d7c987d159c180602 | Fetched and byte-verified only |
| 3.3.4/work/review-sparse-observation-equivalence.md | 7e0551ca306f01f7b3b7b6e9dd9e0775d68686c4 | Directed initial finite/source checks; no blanket review adoption |
| original/work/susceptibility-bound.md | 4e52753101323f8d104c95965d2e9829aebdff97 | Full manuscript reconstructed; historical inputs retain their own scopes |
| original/work/susceptibility-growth-refinement.md | 291f4e8547cb2201c2b0be9a8de993ea032d4d8b | Full manuscript reconstructed; historical inputs retain their own scopes |
| 3.3.2/work/review-susceptibility-growth-adoption.md | 22771a99697143861cf82558d14db4f56ecc305f | Directed retained adoption scope |
| 3.3.2/work/variance-density-envelope.md | e4d63ad019252def59647351b0bc8caa105bda5d | Directed §§1–3, source envelope and normalization |

The LCF addendum was reconstructed in full while its inherited LP Fourier theorem was not. WT's conditional Riesz/trace branches were read but are not premises of the new AL theorem. Latest CO/BF developments were read at status-summary level only; their full kernel chains are not adopted here. No historical rotation or stress-tensor chain was newly reviewed.

## 2. Exact original-source heat comparison

The 3.3.4 Gaussian-linear-heat proof retains
\[
w_N(x)=e^{-|x|^2/(2N^2)},\quad V_N=\operatorname{Var}M_{w_N},
\quad\delta_N=-\kappa_4(M_{w_N})/(2V_N^2).
\]
The positive compression \(A_N\), vector \(\psi_N\), cutoff and killed random-walk operator do not replace the magnetic source. Its kernel envelope and
\(\psi_N^{\mathsf T}A_N\psi_N=\delta_N\)
give
\[
h_N(t)\le C_\chi t^{-3/2}\delta_N.
\]
This is linear in the original defect, improving the earlier square-root Hilbert–Schmidt bound.

The 3.3.3 GHSC proof supplies the converse for its fixed geometry:
\[
c_*\delta_N\le h_N(t)\le C_\chi t^{-3/2}\delta_N,
\qquad0<t\le1.
\]
The audited mechanisms are distinct:

1. Positive definiteness of the actual covariance and Gaussian convolution give \(w_N(x)F_N(0)\le F_N(x)\le F_N(0)\), hence global Gaussian bounds on \(\psi_N^2\).
2. DSS in signed fields yields convexity of the positive-source fourth-defect functional and subadditivity of its fourth root. Gaussian widening controls its normalized endpoint law independently of its possibly small amplitude.
3. That four-defect endpoint law puts at least \((e^{-3}/16)^4\) mass in the fourfold original core. It is not equated to the original \(Q_w\) source-current law.
4. In the box of radius \(\lceil3N\rceil\), the first Dirichlet eigenvector dominates a fixed multiple of \(\psi_N\) on the core and has uniformly bounded eigenvalue. The heat-semigroup ground-state inequality is Loewner; trace comparison uses \(A_N\succeq0\). Restriction to the core separately uses entrywise positivity.

Thus the fixed-window heat trace detects a fixed proportion of the original amplitude. GHSC's normalized auxiliary spectral measures have nonzero locally finite subsequential limits, but division by \(\delta_N\) is essential. This is no positive unnormalized critical spectral mass and no new native transfer-spectrum estimate.

The former sufficient bracket has acquired its necessary direction **after** a positive lower bound for \(\delta_N\) permits choosing one sufficiently small fixed heat time. It does not assert a positive smaller bracket at every preassigned time. None of the equivalent positive-amplitude conditions is proved at the actual critical point.

## 3. Exact radial and deletion controls still leave a sign

The full Gaussian-source logarithmic comparison retains this unit's lattice balance
\[
\partial_{\log N}H_N(z)=\lambda_ND_N(z)
 -N^2\mathscr D(|z|f_N)+\epsilon_N(z),
\qquad |\epsilon_N(z)|\le CN^{-2}|z|^4B_N,
\]
and adds
\[
0\le N^2\mathscr D(|z|f_N)\le C|z|^4B_N,\quad
0\le\lambda_N\le C,\quad|\partial_{\log N}B_N|\le CB_N.
\]
Here \(\lambda_N\) denotes the radial variance coefficient, **not** AL's plane spectral norm. The common original normalization, Gaussian convolution envelope and arbitrary signed-test covariance estimate are material. The estimates give no sign in which dissipation dominates normalization compensation.

GHSC writes the exact radial derivative as
\[
\partial_{\log N}\log B_N
=E_{\Pi_N^{(4)}}\sum_{i=1}^4|X_i/N|^2
 -2E_{\Pi_N^{(2)}}\sum_{i=1}^2|X_i/N|^2 .
\]
Both positive endpoint measures have uniform exponential moments, and the first two logarithmic derivatives are bounded. Their **signed cumulative integral** is still the amplitude question. The independent-spin calculation in GHSC demonstrates that the general geometric estimates permit decay; it is not a critical-model counterexample.

The complete 3.3.4 deletion-clock proof retains the initial Gaussian normalization during the true \(Q_w\) history. Domain covariance jumps are entrywise nonnegative but need not be positive semidefinite; their conditional compensators are positive semidefinite. Expected full-lifetime compensation recovers the initial matrix. Exact jump identities and localization give square-variation and martingale bounds, but do not force one macroscopic jump or a positive initial defect. Many small compensated losses remain compatible with those bounds.

Prior environmental deletion response \(\Gamma_N\) conclusions retain their finite-cutoff/subsequence and measurable-selection scopes. Neither heat equivalence nor the new matrix martingale upgrades that response to a unique infinite-source history. No new current resampling is substituted for the original deletion law.

## 4. Boundary observation: tail control and hidden information

The full LCF addendum proves
\[
\mathcal T_L(T)\le\|g\|_2^2/T
\]
for the complete microscopic predictor \(L=g\cdot\sigma_B\), by the elementary estimator \(g\cdot Y(T)/T\). Coefficients may have either sign. Finite energy controls their squared norm. Under the separate power upper bound, the discarded nonlinear-residual tail is
\[
C_f\{a^{p-2}e^{-T/8}+T^{-1}\}.
\]
A logarithmic horizon makes this vanish. Its positive limiting complete nonlinear energy uses LP's additional P/R premises; this audit did not independently re-prove that whole inverse theorem.

The full BO manuscript proves two different improvements. With the original diagonal microscopic experiment, the inverse Gaussian heat polynomial is an unbiased estimator with exact risk
\[
\sum_{k=1}^{d}\frac1{k!}
E\langle D^kP(S),Q_T^{\otimes k}D^kP(S)\rangle.
\]
For each fixed polynomial under P, its degree leaves the leading logarithmic horizon. Constants and derivative moments still depend on the polynomial; there is no growing-degree approximation theorem.

Without P, a separated compact source normalized by actual
\(\Gamma_{\lfloor N\rfloor}\) and the rates
\(r_{N,z}=1+\log(1+|z|_\infty/N)\)
give
\[
0\le D_{N,M}-I^r_{N,M}(T)
 \le C_f(N^2e^{-T/8}+T^{-1})
\]
uniformly in containing finite boxes. The remote acceleration removes the infrared far-plane logarithm. It changes the experiment; it does not prove a homogeneous-clock cutoff.

The resulting \(1/\log N\) error is **not** integrable against \(dN/N\). These Brownian times are unrelated to the spatial heat time or sparse strength. Small omitted tail provides no lower bound for the retained nonlinear response.

Directed LP/CP/SL/SM intake confirms an actual advance **under P/R**: all microscopic linear plane prediction is identified, including complete mask-adaptive coefficients in SM. The cubic characterization still requires a same-law non-Gaussian signal. Its decomposition allows a positive microscopic regression deficit to remain entirely hidden from a Gaussian macroscopic trace. None of these statements proves the strong nonlinear approximation SG4b.

The actual raw-Gram degeneration in RG and the highest-degree Schur lower bound in TC are compatible. A uniform inverse in all raw linear/cubic coordinates is false, while the cubic Schur complement after lower-degree adjustment may stay coercive. New SR/CO/BF summaries concern further conditional kernel estimates. Only SR1–8 were reconstructed here; no full normal-equation limit or positive cubic amplitude is imported.

## 5. The actual all-scale observation deduction

SO optimizes separately for every complete mask and keeps its random covariance inverse:
\[
Q^B-q^G=E_Br_B^{\mathsf T}G_B^{-1}r_B
 \le\eta^{-1}\beta_Iq^G,\qquad
\eta=\tfrac12\operatorname{sech}^2(6\beta_c).
\]
Its actual plane normalization obeys
\[
c_\rho\chi_{\lfloor N\rfloor}/N\le\lambda_N\le C_\rho N.
\]
I reconstructed the translation/Cauchy patch argument and checked that \(\chi\) is precisely the infinite-state **cube susceptibility** of the retained original result. It is neither finite-box susceptibility nor a selected radius.

SO had left the all-scale input \(\lambda_N/\log N\to\infty\) open. The already proved
\(\chi_R/R^{4/3}\to\infty\) supplies
\[
\lambda_N/N^{1/3}\to\infty,\qquad
\varepsilon_N:=\log(2+N)/\lambda_N
 =o(N^{-1/3}\log N).
\]
The weaker constant lower bound suffices for the displayed big-O rates. This is a full-real-scale consequence, without P/R.

The new AL manuscript fixes the original full Gaussian variance \(V_N\) and plane \(\lambda_N\) throughout every finite outer box. Its source normalization differs by a bounded actual factor from SO's block normalization; the needed estimates are explicitly proved from
\(V_N\asymp N^3\chi_{\lfloor N\rfloor}\).
In particular \(EX_{N,\Lambda}^2\le1\), and retaining \(q^G\le\alpha\) gives the improved complete-linear error \(C\alpha^2\varepsilon_N\).

For the specific covariance-generated three-test cubic, AL preserves every odd conditional noise cumulant's remaining spin factor. For example, with \(d_N=\lambda_N/N^2\),
\[
\kappa_3(\zeta^B(g)\mid\sigma)
 =d_N\alpha^{-2}T((1-t)g^3).
\]
A crude site-count estimate would lose the useful strength dependence. Exact mixed moments through order six and the known Gaussian cubic score give
\[
\left|\alpha^{-3}\mathfrak G^B_{N,\Lambda}
 -\frac{A_{N,\Lambda}^2}{6n_N^3}\right|
 \le C\left(\alpha+\frac{\varepsilon_N}{\alpha}
                    +\frac{d_N}{\alpha^2}\right).
\]
One constant works for all sufficiently large real \(N\), containing finite free outer boxes and \(0<\alpha\le1\). The actual fixed-\(N\) outer-volume limit follows afterwards.

The deterministic large-\(N\) schedule
\[
\alpha_N=N^{-1/6}\sqrt{\log(2+N)}
\]
therefore has error \(O(N^{-1/6}\sqrt{\log N})\), integrable against \(dN/N\), and actual reveal count comparable to \(\alpha_NN^2/\lambda_N\). This is simultaneous weak-strength control for the covariance-generated arrays, not a diagonal limit for fixed continuum tests with unknown approximation rates.

The Gaussian resolvent formula, mixed-to-pure defect comparison and random-inverse identity retain WT/SO attribution. New content is the use of the existing all-scale susceptibility input and the parity-sensitive uniform-strength mask calculation. The main investigator's independent finite polynomial check concerns finite identities only and cannot certify the infinite-scale estimates.

## 6. Remaining target and next comparison

AL converts a positive normalized nonlinear score into an original Gaussian fourth-defect lower bound, and GHSC then converts that into a heat lower bound. AL does **not** produce the positive score: its leading coefficient is still the actual mixed cumulant \(A_N\).

This intake closes neither that positive amplitude nor GS12's sign/cumulative target, HI43 retained-color transport, complete nonlinear posterior convergence, or the original full field's uniqueness and special conformal covariance. It establishes an actual all-scale observation comparison with an integrable calibration error while retaining the unresolved amplitude.

The main investigator has proposed examining a full-bulk Gaussian observation profile so that its distinguished statistic is proportional to the original \(X_N\). That could replace the independent mixed leading coefficient by an explicit multiple of the original fourth defect itself. This is a separate proposed continuation, not a result silently included in the frozen plane manuscript.

The remote pin is final for this intake. Later changes require a new bounded source record; no continuing head chase is implicit.

