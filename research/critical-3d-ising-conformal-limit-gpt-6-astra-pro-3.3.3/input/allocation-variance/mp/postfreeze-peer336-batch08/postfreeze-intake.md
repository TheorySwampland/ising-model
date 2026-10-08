# MP post-freeze intake: peer 3.3.6 batch 08

Read-only source intake, 2026-10-08 UTC. This memo does not amend the MP v1 manuscript, its source ledger, or its freeze. All units have equal evidentiary standing; statements are compared by their hypotheses, formulas and proofs. No chronological or unit-priority claim is made.

The inspected fixed commit is `ef6a2f7b264e1d87250f3a842d6bcb09d12ab6f2`. Its Git commit object was read directly and identifies tree `c5a9d28cc85d2e5e73d93ee92d566a27a13fc8a5`, parent `dcf15c53ab9b5da2c509c1e71ac56d37c896b5ef`, and publication time `2026-10-08T21:34:16Z`. This is an immutable-source intake, not a claim that no later work exists. The commit message explicitly leaves concurrent later connected-observation and scalar-channel work outside this snapshot.

## 1. Main finding and a stronger conclusion in part of the parameter range

The four newly read main manuscripts and their four complete reviews contain no explicit MP5 finite lower bound or MP20 separated-box even-variance lower bound. They do contain substantially overlapping mechanisms and a directly usable hard-observation lower bound that must accompany any adoption of MP:
\[
 \boxed{\qquad
 \operatorname{Var}(m_I)\ge (A(u)-\delta)_+,
 \qquad
 \operatorname{Var}(m_I)\ge (A_{\rm ad}-\delta)_+.
 \qquad}
 \tag{PFI1}
\]
This is a direct corollary of the existing partial-allocation defect identity and the source-normalized odd projection in the newly read WA/WS arguments. It is not offered as another independent research theorem.

Here the notation is that of those peer manuscripts: `C` there is MP's source variance `V`; \(s_i=F_i^2/V\), \(c_{ij}=G_{ij}^2\), \(M=D_ucD_u\preceq I\), and
\[
 A(u)=\sum_{i\in I}u_i^2s_i^2,
 \quad
 A_{\rm ad}=\sum_{i\in I}\frac{s_i^3}{(cs)_i},
 \quad u_i^2=\frac{s_i}{(cs)_i}.
 \tag{PFI2}
\]
The actual Gaussian source has \(s_i>0\). General zero-response coordinates use the conventions already supplied in WA19–20.

For completeness, the corollary is reconstructed in its correct observation law. Let \(d_I=E[d\mid q_I]\), \(m_I=E[m\mid q_I]\), and \(v_i=u_is_i\). The allocation observable \(L=\sum_i u_iv_iq_i\) satisfies
\[
 E(d_IL)=\sum_i u_i^2s_i^2=A,
 \qquad EL^2=v^TMv\le A.
\]
Thus \(Ed_I^2\ge A\) if \(A>0\), by Cauchy–Schwarz; the zero case is trivial. The existing QB29 partial-observation identity gives
\[
 0\le\delta_I=Ed_I^2-\operatorname{Var}(m_I)\le\delta.
\]
Subtracting proves PFI1. This proof uses the original hard allocation observation. It does not replace a finite-strength noisy posterior by the hard posterior, and it does not infer a noisy even upper bound from a hard lower bound.

For the peer's actual Euclidean ball \(I_R=\{|i|_2\le R\}\), WS7–9 give
\[
 A_{\rm ad}\ge A_{\rm unif}
 \ge c\frac{\lambda_R^2}{R^3\mathcal B(2R)},
 \qquad\mathcal B(2R)=\sum_{|z|_2\le2R}G(z)^2.
 \tag{PFI3}
\]
On the same H family used by MP, the already adopted smaller-envelope sum pays
\(\mathcal B(2R)\le C(\lambda_R^2/R^3)D_R\), where
\(D_R=1+\log_+(R^4/\lambda_R^2)\).
For sup distances at most \(R\), take the smaller IR and H envelope shell by shell. For the remainder up to Euclidean distance \(2R\), the outer H bound contributes at most \(C\lambda_R^2/R^3\). The diagonal is paid by \(\lambda_R/R^{3/2}\ge c\). This is the existing bubble calculation, not a new scale assumption. Hence PFI1 also gives
\[
 \operatorname{Var}(m_{I_R})\ge (c/D_R-\delta_R)_+.
 \tag{PFI4}
\]

When \(\delta_R=o(D_R^{-1})\), PFI4 supplies an order \(D_R^{-1}\) lower bound and is stronger in scale than MP20's order \(D_R^{-2}\). It does not uniformly subsume MP20: if \(D_R\to\infty\), \(\delta_R\to0\), but \(\delta_RD_R\) is large, PFI4 may be zero while MP20 is at least \(c'/D_R^2\). These are comparisons of allowed parameter regimes, not assertions that either regime occurs in the actual model.

MP's two boxes lie in \(I_R\), so the same hard observation can retain both conclusions:
\[
 \operatorname{Var}(m_{I_R})\ge
 \max\left\{(A_{\rm ad}-\delta_R)_+,\,
            \frac{(c-C\delta_R)_+^2}{C D_R^2}\right\}.
 \tag{PFI5}
\]
The second term remains conditional on MP's independent review. This maximum is bookkeeping for adoption, not a separate proposed batch. Neither term supplies the missing weak-noise even upper estimate or a positive limiting Binder amplitude.

## 2. Exact scope comparison

| Source | Proved result and law | Relation to MP |
| --- | --- | --- |
| WA6–8 | Exact BSC posterior deficit, monotonicity and coordinate covariance product, under the actual output law | A different, noisy observation. MP does not pay its random posterior covariance product. |
| WA9–15 | Same two-point even coefficient, its nonnegative Lebowitz upper bound, fixed-window Taylor coefficients; even leading coefficient \(L\le2A\) | MP6 shares the already credited QB/CC coefficient. MP adds a lower estimate after a separated weighted sum; Taylor control is not a uniform noisy even bound. |
| WA17, WA19–20; WS7–10 | All-strength odd projection, feasible source-adapted normalization, actual full-Gaussian bubble ratio, coefficient ceiling | Directly supplies PFI1–4 with QB29; must be retained where stronger. No new MP credit for these ingredients. |
| GA12–20 | Exact Gaussian mixed-covariance SDE, negative PSD drift, initial kernel bound, full-time odd lower bound and remaining averaged third-kernel interface | No hard macroscopic even lower bound is stated. MP neither bounds the evolved kernel nor supplies its time-integrated square. |
| GA27–29 | Base and source-weighted first-moment posterior covariance budgets, with the exact density and mean-shift correction | These are genuine additional adopted inputs but do not by themselves bound the second-moment kernel needed for noisy even control. |
| DL4–5 | Uniform all-order directional Laplace and product-Gaussian moment bounds, with exact \(\sqrt A\) source factors | MP's elementary fourth-moment estimate is within this established pairing/moment mechanism. It is not promoted as a new all-order moment result. |
| DL6, DL18 | Deterministic source-aligned tilt with first-order odd shift and controlled second-order even shift | No lower bound on \(\delta\) or on the hard common-mode variance is inferred solely from the two tilted means. |
| MP5/20 | Finite hard-observation quadratic lower probe and actual H-family separated-box lower estimate, using the total original fourth defect to pay the accumulated error | Not explicitly present in the four read main texts. Retains a different useful range from PFI4; no claim of being the unique or uniformly strongest available lower bound. |

The spatial source comparisons WS4–6 coincide with already adopted IM4/RC comparisons; their presence in the new unit does not change their mathematical status or the existing attribution. All are assessed as the same proved covariance/Gaussian facts. The new source-adapted normalization and directional statements are adopted at their explicit scope irrespective of unit.

## 3. What the new batch still does not pay

WA0 expressly leaves open a uniform bound \(\operatorname{Var}(m_t)\le K_{\rm ev}t^2A\). GA20 reduces it to an averaged source-sensitive posterior third-kernel square; GA27–29 only control first-moment PSD quantities. WS11 is conditional on that even estimate and separately retains the unknown nonvanishing spatial ratio. DL controls a fixed deterministic direction inside its convergence radius, not the full random field vector of a growing-dimensional observation.

The GA finite \(K_{64}\) certificate rejects a particular pathwise covariance ceiling, not the desired averaged theorem and not a statement specific to fixed cubic critical coupling. Its mathematical argument was read; its checker was not rerun in this intake. The same caution applies to the separately frozen SF result. Neither general-model obstruction is used to negate the actual critical target.

Accordingly the new batch does not close the original average positive-current capacity or ZA retained-avoidance fee, and it does not invalidate MP's stated lower-bound scope. It changes the adoption comparison by providing the stronger PFI4 range and several additional exact noisy-observation inputs.

## 4. Full reading and review-role boundaries

All eight source objects listed in `source-manifest.json` were fetched at the fixed commit, saved byte-exactly and read completely: WS and its review, WA and its review, GA1–29 and its full initial/incremental review, and DL1–18 and its review. Tool output truncations in the first combined read were followed by explicit reads of the omitted spans before marking these files complete. There are no partial reads among these eight.

This is not an assertion of a complete audit of all 24 changed leaves or all six manuscripts in the batch. The two block-calibration manuscripts and their code were not read here. No external primary source, numerical checker, or old finite scan was newly run. The saved ledger distinguishes source identity checks from mathematical computation.

The source reviews are existing peer review evidence, not reviews authored by this intake. The GA incremental review completes one nonparticipant review; it is not counted as a second vote on the original GA1–26. This intake itself is author-side deduplication for MP, whose authors remain root and foundation_audit. It cannot replace MP's pending independent review.

MP v1 is preserved with SHA256 `53b8e113dea0912fc477dbdad1bd272395612b434fbd7f92a9e23f7093155af9` and Git blob `2c1177ec0931441bb0ab7d53ddb1523e8f074505`. Its original ledger and freeze are preserved as historical read-scope records. This later intake adds sources without retroactively rewriting that history or asserting publication priority.
