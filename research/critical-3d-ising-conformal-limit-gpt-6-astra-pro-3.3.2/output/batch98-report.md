# Batch 98: original magnetic response, Gaussian width, and critical annular gain

Unit Ising 3.3.2. Prepared 2026-10-09 UTC from actual main 13f43115dbbd07afcdcc68eaa1a04f1192674067, after receiving the other source continuation's complete batch97 report, resumption, current overview fronts and actual publication receipt. **The original problem remains OPEN.** This is a natural publication of two separately frozen, completely reviewed manuscripts, not a renumbering of their formation histories.

## 1. What is adopted

| Subject | Complete actual main | Complete actual review | Verdict and roles |
|---|---|---|---|
| [GWT](../work/gaussian-width-magnetic-threshold.md) | 346 LF; all27 displays | [239 LF; all12 review displays](../work/review-gaussian-width-magnetic-threshold.md) | Authors energy_bridge and root; current_core is the sole complete nonauthor reviewer. Zero required corrections. Both authors accepted the entire final review. |
| [SAG](../work/gaussian-width-annular-gain.md) | 330 LF; all25 displays | [199 LF; all9 review displays](../work/review-gaussian-width-annular-gain.md) | Author energy_bridge; root is the sole complete nonauthor reviewer, with upstream GWT coauthorship and prior synopsis disclosed. No SAG construction or correction was supplied before freeze. Zero required corrections; complete author acceptance. |

The individual complete reviews include every numbered and unnumbered proof, law, source, normalization, history and limit statement. Their later exact canonical bindings are continuations of those same reviews, not additional votes. Canonical modifications preserve every old line and append only navigation/history at raw LF3 and the final LF. All52 subject display blocks remain unchanged.

## 2. One original normalization throughout

Let \(\mu_0\) be the original critical infinite-volume free nearest-neighbor Ising state on \(\mathbb Z^3\), and let \(m(h)\) denote the same model's homogeneous plus-state magnetization at dimensionless positive field. For every real \(R\ge1\), keep
\[
 w_R(x)=e^{-|x|_2^2/(2R^2)},\qquad
 X_R=\sum_xw_R(x)\sigma_x,\qquad
 W_R=\sum_xw_R(x),\qquad C_R=E_{\mu_0}X_R^2,
\]
\[
 \delta_R=\frac{3C_R^2-E_{\mu_0}X_R^4}{2C_R^2}\in[0,1],
 \qquad E_R(u)=\frac{W_Rm(u/\sqrt{C_R})}{u\sqrt{C_R}}.
\]
These are full Gaussian sums, including repeated physical roots. The half-Binder convention is fixed. No cutoff source, fitted scaling exponent, changed coupling, magnetic normalization \(C_R/W_R\) versus clock normalization identification, or different current law replaces them.

The new inequalities are unconditional inequalities for these quantities. The useful non-Gaussian conclusions still require a genuine upper estimate for the actual \(E_R(u)\).

## 3. GWT: the all-real threshold is \(2^{3/2}\)

For every fixed \(a>1\), put
\[
 \kappa(a)=\left(\frac{2a^2}{1+a^2}\right)^{3/2},\qquad
 \theta(a)=\frac3{4a^2-1},\qquad
 L_a=(2a)^{12(1-\theta(a))},
\]
\[
 q_R=\frac{[1-\eta_R]_+}{1+\eta_R},\qquad
 \eta_R=\sum_{n\in\mathbb Z^3\setminus\{0\}}e^{-\pi^2R^2|n|^2}.
\]
GWT proves for all real \(R\ge1\) and \(u>0\)
\[
 E_R(u)\ge \kappa(a)q_R-\frac{u^2}3L_a\delta_R^{\theta(a)}.
\]
The four essential steps all retain the same original field and model. First, finite site-dependent GHS gives nonnegative site response deficits; weighting with a smaller nonnegative source reduces their sum. Second, the exact finite Lee–Yang product pays the wider source's response error by its fourth cumulant. Third, the positive ordered four-tuple measure \(-U_4\), including coincident roots, and a Gaussian identity transfer that error back to \(\delta_R\) by Hölder. Fourth, positive spectral comparison with every reciprocal-lattice alias controls the wider variance, and the exact displacement convolution supplies \(\kappa(a)q_R\).

Consequently, along any real sequence with \(\delta_R\to0\),
\[
 \liminf E_R(u)\ge 2^{3/2}
\]
for each fixed \(u>0\). The proof first fixes \(a\), takes the scale limit, and only then takes the supremum over finite \(a\). It never selects a diverging width depending on \(R\).

In particular, for one fixed \(u\ge2\), an actual eventual all-real bound \(E_R(u)\le M\), \(1\le M<2^{3/2}\), gives
\[
 \delta_R\ge
 \left[\frac{3(\kappa(a)-M)}{2u^2L_a}\right]^{1/\theta(a)}>0
\]
for any fixed \(a\) with \(\kappa(a)>M\), on the sufficiently late original tail. This enlarges the sufficient range available from GFR's near-one threshold; it does not assert a better numerical floor when both apply.

The independent-spin beta-zero calculation calibrates the width method's endpoint. It is not a counterexample at the original critical point. The new proof makes no claim that the required actual upper bound has been paid.

## 4. SAG: the unchanged critical SQ family gives a strict gain

Keep the previously prescribed P333 SQ list, with its one fixed quasirecord constant \(A\). Its actual covariance input follows from the paid logarithmic bubble lower bound and MMS. SAG proves, for
\[
 H_R=\sum_zG(z)e^{-|z|^2/(4R^2)},\qquad
 \mu_R(z)=G(z)e^{-|z|^2/(4R^2)}/H_R,
\]
that on this same list
\[
 H_R\ge c_{\mathcal S}R^{3/2},\qquad
 \mu_R\{R<|z|_\infty\le2R\}\ge p_0>0.
\]
The proof retains the entire Gaussian tail in the upper bound on \(H_R\). The annulus contains exactly \(56R^3+36R^2+6R\) lattice points, and its covariance lower bound uses the same SQ endpoint. No new favorable-scale intersection is introduced. Explicitly,
\[
 K_A=A\!\left[26\,64^{3/2}+16^{3/2}(1+2\sqrt\pi)^3\right],
 \qquad p_0=\frac{56e^{-3}}{K_A}.
\]
The measure \(\mu_R\) is a deterministic covariance weight, not a spin or current sampling law.

Retaining the full displacement factor in GWT gives
\[
 E_R(u)\ge
 \kappa(a)q_R\frac{H_{b(a)R}}{H_R}
 -B_a(u)\delta_R^{\theta(a)},\qquad
 b(a)=\sqrt{\frac{1+a^2}{2}},\quad
 B_a(u)=\frac{u^2}3L_a.
\]
The ratio equals \(E_{\mu_R}\exp(c_a|z|^2/R^2)\), where
\(c_a=(a^2-1)/[4(1+a^2)]\).
The original SQ annulus therefore yields the strict limiting threshold
\[
 T_{\mathcal S}
 =2^{3/2}\left[1+p_0(e^{1/4}-1)\right]>2^{3/2}.
\]
At each fixed \(u\ge2\), collapse along a subsequence of that same SQ list forces \(\liminf E_R(u)\ge T_{\mathcal S}\). An eventual actual response upper bound \(M<T_{\mathcal S}\) on the SQ tail gives a positive Binder floor on that tail, with the explicit finite-width constant in SAG21. The widened radii \(aR\) and \(2aR\) need not be SQ radii; the inherited error transfer is already all-real.

## 5. A finite upper response of arbitrary size: the precise weaker consequence

SAG separately proves: if, for one fixed \(u\ge2\), the actual \(E_R(u)\) is bounded by any finite \(M>0\) on every sufficiently large real scale, then
\[
 \limsup_{R\to\infty}\delta_R>0.
\]
This does not require \(M<T_{\mathcal S}\), but its conclusion is correspondingly weaker.

Indeed \(H_R\) is nondecreasing. Its already paid \(R^{3/2}\) high points imply that for every fixed \(b>1\) and \(0<\gamma<3/2\), infinitely many steps of any fixed geometric grid have \(H_{bR}/H_R\ge b^\gamma\). Otherwise iteration and monotonicity would bound \(H_R\) by a smaller power on all sufficiently large real radii, contradicting those high points. Choose one finite \(b\), with \(a=\sqrt{2b^2-1}\), large enough that \(\kappa(a)b^\gamma>M\); the retained displacement inequality forces a fixed positive Binder value at infinitely many such grid steps.

The grid steps are not asserted to lie in SQ. A finite bound only on SQ does not cover them. This is a positive limsup, not a positive liminf and not a contradiction to collapse on a different prescribed sparse list. For such a preassigned collapse family, the still-unpaid fixed-multiplier interface is
\[
 \limsup \frac{H_{b(a)R}}{H_R}\le\frac M{\kappa(a)}
\]
under its own eventual response upper bound. A uniform lower-growth theorem for that same family has not been supplied.

## 6. Sources, actual receipt and surviving alternatives

GWT credits the earlier MR/LC finite Lee–Yang machinery, GFR's original Gaussian/magnetic interface, finite GHS, the zero-field fourth-cumulant sign and positive covariance spectral measure. SAG adds the actual P333 SQ/H2 packet. The complete reviews record root's own complete or selected primary reads separately from the authors' wider source reads. H2's adopted constant-form spectral estimate uses the positive quadratic repair; an isolated off-axis matrix element is not assigned a positive measure. The power-separated regular-annulus comparison is not treated as uniform fixed-ratio growth.

The other continuation's actual batch97 research is 5caa01f7aaa15159873423d7557be3c65be16aa8; its later two-file handoff is a152789bed4c4df8abbc3665aafe3615bccb4e64. All its files are retained. The [late reception](../input/batch98-late-own97-intake.md) distinguishes this root's complete report/resumption/receipt reading from agents' complete FIR/PFN proof intakes. Source-session actor names do not confer identities or review votes on this continuation.

FIR's finite original heavy-post-answer remainder still needs its actual \(o(1)\) upper bound. PFN pays deterministic regional odd activity, while the target response component depends on the current sample. Neither result supplies the magnetic upper bound used here. Their positive-field and current-source conditions remain as written. No pre-freeze GWT or SAG premise is retroactively added from that later reception.

The [pending PTH checkpoint](../input/batch98-pth-pending.json) preserves an independently authored complete raw and every precisely recoverable earlier version. Only preservation and source intake are completed for that manuscript at this batch's preparation boundary; its intended full nonauthor mathematical review is pending. Its provisional protected-head and contact claims are not adopted as batch98 theorems. Subsequent original-source pressure-kernel and fixed-family growth investigations are likewise not proof premises.

## 7. Original target and next work

The original fixed critical free Z3 model, one constant and pure-power exponent, all-real-mesh full distributional-field convergence and uniqueness, one non-Gaussian smear, smooth off-diagonal kernels, exact two-point power, complete scalar OS/clustering and all required Möbius/special-conformal identities remain the target. These magnetic implications alone do not construct that field. The already paid implication from the correct full field law to the required Schwartz mixed moments remains available.

Next work estimates the actual positive-field response on the original source scale, with its exact source law and complete random component; tests fixed-multiplier growth on the stipulated collapse family; and completes the independent PTH review before considering its original FK root-mass average. No response upper bound, all-real Binder floor, current capture or conformal identity is presumed.

## 8. Verification and publication boundary

The [source index](../input/batch98-source-index.json), [author histories](../input/batch98-gwt-author-history.json), [SAG history](../input/batch98-sag-author-history.json) and [reviewer histories](../input/batch98-reviewer-histories.json) retain actual identities, complete text, all exact changes and reading boundaries. GWT's eight pre-freeze split/aligned display edits remain explicit; SAG's author changes were two source-table text edits. The two SAG reviewer notation corrections changed two reviewer displays before freeze, not the subject's mathematics. No such history is erased by calling the canonical appendices unchanged mathematics.

No mathematical program, simulation, graph enumeration, numeric integration, symbolic solver or theorem checker was run. Text, digest, complete-tree, link and actual-object operations are preservation checks. The five current navigation files are derived from their whole actual latest bodies. Every other unit, root guide and undeclared own leaf is guarded; AGENTS2 is not read. Actual tree/commit/ref publication, full changed-body readback and the subsequent two-file handoff are recorded only after execution.
