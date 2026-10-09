# Independent review of the thermal-capacity failed-route calculation

Reviewer: coordinating root of the present Ising 3.3.3 continuation. Author: foundation_audit. Date: 2026-10-08 UTC. The reviewer did not author TH and did not edit its frozen text. This is one complete nonauthor review of TH1–TH12 and all limiting and attribution prose, not a review vote for the older SCO, NB, NP, PT, RC, IB or source-Harnack theorems.

## 1. Object, decision and contribution boundary

The reviewed object is thermal-capacity-attempt.md, frozen at 2026-10-08T20:12:58.549614+00:00, 9,788 UTF-8 bytes and 200 LF, SHA-256 d1581e3cf6f92e0457364ae13ab21ff4f06f12fcdd9a289322541a90c1741056, Git blob 484a761a044afd7e9fb0a1764993be9e9a323f24. All sections were read completely. The companion source ledger and freeze were also read completely. The mathematical disposition is **PASS in the exact declared scope; no correction requested**.

The useful new route diagnosis is specific: two applications of the already proved physical source-Harnack inequality cannot supply a positive local thermal lower certificate on the actual full-Gaussian critical scale by TH8. The existing marked-source prediction lower bound already forces the error ratio in that formula to diverge. This does not prove a positive critical capacity, refute one, or settle the original field-limit problem.

TH4–TH5 are an explicit application of the older SCO deletion/response bounds and the NB nonnegative observer argument. The general capacity method, the first-current prediction upper budget, the source-Harnack theorem and the marked-observation estimate are credited old inputs. They are not counted as new theorems of this review.

## 2. Source use and independent reading

The review retains the source identities in thermal-capacity-attempt.sources.json. The original source-manifest.json in the author directory has a separately declared commit/tree-label correction; no source blob is altered by that correction.

Fresh bounded rereads performed for this review were:

| Source | Exact fresh range and use |
|---|---|
| SCO, blob a7a78599ff9c6c0a09e032e6a7ca56a605fe14b9 | Literal LF 233–318: zero-edge identities, the complete source-cluster edge lower bound (5.6a), its physical derivative and the beginning of the separate tree counterexample. |
| NB, blob f0797b11651fb04ea370486565a62f087bd3ea19 | LF 101–206: old native hit budget, the nonnegative observer/Rayleigh/Cauchy calculation and ordered source passage. |
| NP, blob fe778f350455c9d04d3357d7e81571d00ab7e121 | LF 185–274: unchanged ordered native law, physical defect normalization, conditional avoidance comparison and NP14–NP16 prediction budgets. |
| Same-unit exact-singleton-product-transport, blob d1e49d2446f7d18e567958f4dfdfcd2ccf9e0337 | LF 1–151: exact theorem statement with marked occurrences, covariance convention and its original-current comparison. The complete main and complete independent review had already been examined during TC. |

The root also previously read the complete present CI manuscript and its nonauthor review, the complete concurrent PT manuscript/review/source audit, and the current CP proof and independent review. Those prior readings supply the stated component, fixed-scale passage and positive-observer conventions. The source-line search used to locate equations is not represented as a complete reread of every source.

The RC/IB Gaussian and infrared estimates are adopted established inputs from those manuscripts, not new primary-literature theorems certified here. Their simple consequences needed below are rederived explicitly. No infinite-volume derivative of susceptibility is assumed.

## 3. TH1–TH2: source-preserving response lower bounds

For the original ordered marks,
\[
q_w(a,b)=w_aw_bG_{ab}/V,
\]
SCO (5.6a) gives a lower bound on the event that the actual first current uses edge e and both its endpoints lie in the positive root component. Multiplying by the original q_w and summing cancels the fixed-pair G_ab denominator. This gives
\[
P(n_e>0,\ u,v\in T)\ge 1-V_{G\setminus e}(w)/V.
\]
Repeated pairs give zero deletion difference but remain in both full probability laws. If a pair has zero correlation, its weight is zero and the undivided identity applies; no nonexistent pair law is normalized.

For finite J_e, cosh J_e-sinh J_e G_uv is strictly positive. Deleting one interaction edge and using the exact single-edge partition identity gives
\[
1-\frac{V_{G\setminus e}}V
=\frac{\sinh J_e}
       {\cosh J_e-\sinh J_eG_{uv}}\,
  \frac{\operatorname{Cov}(X_w^2,\sigma_u\sigma_v)}V.
\]
This checks the multiplicative factor and the sign in TH1. The derivative is at fixed finite graph and fixed source, with respect to the physical interaction coupling.

Each candidate in TH2 is a genuine one-visit lower bound. The endpoint event has probability
\[
P(a=i\text{ or }b=i)=(2w_iF_i-w_i^2)/V.
\]
Here G_ii=1 and F_i≥w_i, so it is nonnegative. The source covariance in the vertex-deleted model is extended by zero on removed source sites. The deletion bound and every incident-edge bound use the unchanged original source. Taking their finite maximum preserves the lower-bound direction without asserting independence or a union estimate.

## 4. TH3–TH5: the exact covariance capacity and zero branches

Fix a nonnegative deterministic observer alpha with support in {F_i>0}. For every realized T, put
\[
b_i(T)=\alpha_i1_{\{i\in T\}}/F_i,\quad
Y=\sum_{i\in T}\alpha_i,\quad
Z=\sum_{i,j}b_i(T)G_{ij}b_j(T).
\]
If Y>0 then b is nonzero and Z>0 by finite spin full support. If Y=0, b=0 and the trial contribution is defined as zero. The nonnegative covariance-capacity trial gives
\[
\operatorname{Cap}_w(T)\ge \frac{Y^2}{VZ}.
\]
Cauchy–Schwarz on the actual random record yields
\[
(EY)^2\le E(Y^2/Z)\,EZ
\le V E\operatorname{Cap}_w(T)\,EZ.
\]
Expanding EY and EZ is exactly TH3. The spin law is the original independent fresh spin sample after fixing T; observing the current is not added information in that spin experiment.

The valid coupling T⊂C transfers the **upper** two-visit bound:
\[
p_{ij}^+\le P(i,j\in C)\le 2F_iF_jG_{ij}/V.
\]
Since alpha_i alpha_j G_ij≥0, every summand in the pair energy can be bounded in this direction. Both potentials and V cancel, leaving precisely the factor 2 in TH4. Replacing p_i^+ by r_i decreases the numerator, hence remains a valid lower certificate. No lower two-visit bound or signed-observer variant is inferred.

For a finite observation support, G∘G is strictly positive definite. One direct proof uses two independent full-support Ising configurations and eta_i=sigma_i sigma_i': E eta_i=0 and E eta_i eta_j=G_ij², while eta has full support. Thus every nonzero linear combination has positive variance. The nonnegative Rayleigh quotient in TH5 is finite and well-defined, with r=0 yielding zero. Its feasible set must remain alpha≥0; an unconstrained inverse may have the wrong signs.

The upper bound E Cap_w(T)≤2delta_w−delta_w² is the already published PT theorem, not a consequence newly extracted from TH4. Combining the old upper bound with the new explicit lower certificate is legitimate because both use the same source, covariance, observed T and normalizer.

## 5. TH6–TH8: the two Harnack losses are real

At zero field, all first moments vanish. Direct expansion of the fourth cumulant gives
\[
\kappa_4(X_w,X_w,\sigma_u,\sigma_v)
=\operatorname{Cov}(X_w^2,\sigma_u\sigma_v)-2F_uF_v.
\]
Consequently TH6 has the correct Wick factor 2. Nonnegativity of Q_w follows by nonnegative smearing of the fourth-defect inequality, including repeated occurrences.

For every fixed pair of the two X_w source labels, the old transport theorem at three ports says that replacing one singleton u by z costs the actual two-point factor G_zu. The theorem explicitly allows collisions of physical labels, so smearing introduces no missing diagonal correction.

First transport v to z and sum w_z. Then transport the remaining singleton u and sum its original w weights. Multilinearity gives
\[
F_vQ_w(u,v)\le Q_{3w}(u),\qquad
F_uQ_{3w}(u)\le-\kappa_4(X_w)=2\delta_w V^2.
\]
This independently reproduces TH7. Dividing only where F_uF_v>0 gives
\[
\partial_{J_{uv}}\log V
\ge 2g_{uv}^{\rm src}-2\delta_w/g_{uv}^{\rm src}
=2g_{uv}^{\rm src}\left(1-\frac{\delta_w}{(g_{uv}^{\rm src})^2}\right).
\]
Both source-potential denominators are required. Dropping one would incorrectly improve the bound by a scale-dependent factor.

GKS separately gives the lower bound zero. A negative TH8 is a valid but useless lower estimate; it is not a negative physical thermal response.

## 6. TH9–TH12: actual critical scale and order of limits

For the original full Gaussian source at fixed real R, the adopted estimates are
\[
\lambda w_i\le F_i\le\lambda,\qquad
V\asymp\lambda R^3,\qquad \lambda\le CR^2.
\]
The two-sided V comparison follows directly from
\[
\lambda\sum_iw_i^2\le V\le\lambda\sum_iw_i
\]
and the Gaussian sums of order R³. In a fixed central R-box, w_u and w_v are bounded below by a positive constant; hence g_uv^src=F_uF_v/V is comparable to u_R=lambda/R³. Its upper bound alone will suffice for the divergence below.

The native odd root component contains the original first mark a even when the two marks coincide. Observing that single spin permits the exact nonnegative trial F_a²/V, because G_aa=1. Its first-mark marginal is w_aF_a/V. Averaging and using the old NP prediction upper budget gives
\[
2\delta_R\ge E\operatorname{Cap}_w(S)
\ge \frac{\sum_a w_aF_a^3}{V^2}.
\]
The stronger PT bound would also suffice but is unnecessary. Now
\[
\frac{\sum_a w_aF_a^3}{V^2}
\ge\lambda\frac{\sum_a w_a^4}{(\sum_a w_a)^2}
\ge c\lambda/R^3.
\]
All four Gaussian sums and all source marginals are in the original law. There is no selection of separated marks or conditional normalization.

Since g_uv^src≤C u_R and delta_R≥c u_R,
\[
\frac{\delta_R}{(g_{uv}^{\rm src})^2}
\ge c/u_R.
\]
The infrared estimate gives u_R≤C/R→0, so this ratio diverges, uniformly on the specified central edges. The bracket in TH8 is eventually negative. No conjectural rate for delta_R, no assumed exponent and no hypothetical defect-collapse branch are needed for this failure statement. It remains valid if delta_R actually tends to zero.

All quantities in this comparison are taken after the existing fixed finite source, free outer exhaustion, and fixed-R summable-source passage. Finite coupling derivatives are merely labels for the corresponding finite covariance sums; the argument does not commute a thermodynamic limit with a critical susceptibility derivative. The original full-source Harnack inequality passes by the same moment and summability control. This is a fixed-state comparison followed by R→∞, not a uniform finite-box threshold.

## 7. Remaining prose, diagnosis and final decision

TH correctly keeps the actual one-current pair energy in TH3. Replacing it by the larger full-Q bubble may discard useful information when the first occupation scale is smaller. Neither a matching improved pair estimate nor a positive lower bound on the nonnegative program Gamma_G(r) is proved.

The singleton-source illustration is also correct: V=1 is coupling-independent, so every edge derivative/deletion certificate vanishes; the current component still contains its deterministic marked spin and its normalized prediction capacity equals one. This shows that the response bounds are sufficient certificates rather than occupation identities. It is not a counterexample at the original Gaussian source.

The old odd-current thermal/even-remainder identity has a different observer law from the first complete positive component; the text preserves that distinction. The conclusion rules out only the displayed absolute-Harnack shortcut. It does not rule out a relative-response estimate, a matched pair-energy bound, another trial measure, positive native capacity, non-Gaussianity or the original conformal limit.

No mathematical numerical program, simulation, current cutoff or fitted asymptotic was used in this review. The evidence is the full written proof, the bounded source rereads and the independent algebra above. Identity hashing is recorded separately and is not counted as mathematical testing. The frozen text needs no correction and remains unchanged.

