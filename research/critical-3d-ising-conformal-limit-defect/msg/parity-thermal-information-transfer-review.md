# Independent review of thermal information transfer

Review date: 2026-10-08. This review began after the complete twenty-one-equation [information-transfer source](parity-thermal-information-transfer.md) was declared ready. The reviewer had not participated in its development. The entire saved proof was reconstructed using the separately reviewed [higher-replica moment theorem](replica-remainder-moment-review.md), the accepted local parity-score identity, and the precise centered spatial-score exponential estimate in [spatial-score-concentration.md](../work/spatial-score-concentration.md#endpoint-kernel). A second nonparticipating calculation independently checked the conditional-kernel construction, directed entropy weights, chain rule, and one-kernel reconstruction (12)–(18). No earlier proof or numerical check was rerun.

**Verdict: equations (1)–(21) pass.** No mathematical correction is required. The conditional variance is transported under the actual observed density, the two entropy gaps retain their correct endpoint laws, and a single baseline conditional kernel gives the asserted uniform reconstruction bound. The conclusion concerns the complete discrete parity observation and is not extended to its continuum limit, the source-conditioned experiment, or the prescribed thermal staircase.

## Actual finite perturbation and score

The field \(d\) has finite support, so \(B=\sum_ed_e\sum_jY_e^{(j)}\) is bounded. The canonical bounded-tilt formula for one copy, multiplied over the four independent copies, gives exactly

\[
\frac{d\mathbb V_t}{d\mathbb V_u}
=\frac{e^{(t-u)B}}{\mathbb V_u e^{(t-u)B}}
=\frac{e^{(t-u)T_u}}{\mathbb V_u e^{(t-u)T_u}}.
\]

All full laws and their observed marginals are therefore equivalent. The background restrictions in (1) identify these tilted laws with the actual canonical ferromagnetic laws; no infinite-support perturbation density is used.

The four-copy score is the sum of four independently centered single-copy scores at the same background. Consequently the spatial bound with single-copy numerator \(H^2\lambda^2/4\) yields exactly the four-copy numerator \(H^2\lambda^2\) in (8). The endpoint matrix is defined from the fixed critical propagator and \(|d|\), so \(H\) and \(r\) are common to all backgrounds in the interpolation. The accepted \(\ell^{3/2}\) bounds include shared physical endpoints through their separate labels. No source tilt outside the endpoint-kernel radius is used in the proof.

## Conditional-variance moment

The local identity (5) uses the actual background means \(m_e(u)\), and \(T_u\) is exactly the centered four-replica energy appearing in that identity. Since \(Z_u\) is parity-measurable,

\[
U_u=\operatorname{Var}_{\mathbb V_u}(B\mid p)
=\operatorname{Var}_{\mathbb V_u}(T_u\mid p)
=\operatorname{Var}_{\mathbb V_u}(H_{d/m(u)^3}\mid p).
\]

This proves (6). Conditional expectation is a contraction on \(L^p\) for every real \(p\ge1\), so

\[
\|U_u\|_{L^p(\pi_u)}
\le\|H_{d/m(u)^3}\|_{L^{2p}(\mathbb V_u)}^2.
\]

The moment bound at order \(2p\) contributes \(C_0(2p)^2\); squaring gives \(16C_0^2p^4\). GKS and the positive coupling floor give \(\|d/m(u)^3\|_2^2\le m_-^{-6}\|d\|_2^2\). Thus \(C_U=16C_0^2m_-^{-6}\) in (7) is correct. This is a matching-law moment bound for \(U_u\), not a pointwise bound, and the proof does not subsequently confuse those two statements.

## Observed density and transport

For \(\tau=t-u\), the observed density is the conditional expectation of the full density under \(\mathbb V_u\). Conditional Jensen at exponent \(\alpha>1\) therefore contracts its \(L^\alpha\) norm. The full density norm is exactly

\[
\exp\left[\frac{\psi_u(\alpha\tau)}\alpha-\psi_u(\tau)\right].
\]

Centering gives \(\psi_u(\tau)\ge0\). Applying (8) at \(\alpha\tau\) under the stated condition \(\alpha|\tau|r<1\) gives (9), including the factor \(\alpha\) in its exponent and the denominator \(1-\alpha|\tau|r\). The stronger exponential parameter may point outside the critically dominated path; the accepted score inequality permits this finite-source moment within its radius and does not require that further parameter to be an admissible background.

For \(u\in[s,t]\), both distances to the endpoints are at most \(\ell=t-s\), and the right side of (9) is bounded by \(\mathcal L_\alpha(\ell)\). With \(p=\alpha/(\alpha-1)\), Hölder gives

\[
\mathbb E_{\pi_t}U_u
=\mathbb E_{\pi_u}\left[\frac{d\pi_t}{d\pi_u}U_u\right]
\le\mathcal L_\alpha(\ell)\|U_u\|_{L^p(\pi_u)},
\]

and the same calculation gives the \(\pi_s\) bound. This proves both transported estimates in (11). The proof retains the actual change of observed law instead of replacing a transported expectation by the matching expectation at \(u\).

## Common conditional kernel

Both the four-spin configuration space and the complete parity space are countable products of finite spaces and hence standard Borel. A regular conditional kernel \(K_s\) exists and, outside one \(\pi_s\)-null set, is supported on the configurations with its stated parity. The explicit bounded exponential tilt in (12) then defines \(K_u\) for every parameter on this same set. Equivalence of all observed marginals preserves the null set throughout the interpolation.

Because \(B\) is bounded, the conditional exponential integral is strictly positive and finite for every \(p,u\), and differentiation in \(u\) under \(K_s\) is justified. The resulting kernels and derivatives can be chosen jointly measurable, with smooth parameter dependence. In particular, taking \(U_u(p)=\operatorname{Var}_{K_u(\cdot\mid p)}B\) gives compatible versions satisfying \(A_p''(u)=U_u(p)\). This is stronger than taking unrelated almost-sure versions for each parameter and avoids an uncountable-null-set issue.

All conditional and full likelihood ratios in this finite perturbation are bounded above and below by positive constants at fixed support and parameters. The entropies used in the chain rules are finite; no subtraction of two infinite entropies is hidden in (14).

## Directed entropy weight

Writing \(A=A_p\) and recalling \(A(s)=0\), the conditional forward entropy is

\[
D(K_t\Vert K_s)
=(t-s)A'(t)-A(t)
=\int_s^t(u-s)A''(u)\,du.
\]

The reverse entropy is

\[
D(K_s\Vert K_t)
=A(t)-(t-s)A'(s)
=\int_s^t(t-u)A''(u)\,du.
\]

These calculations verify both weights in (13). The relative-entropy chain rule averages the forward conditional entropy under \(\pi_t\), and the reverse one under \(\pi_s\). Joint measurability and nonnegativity justify the interchange with the parameter integral. This proves (15) with precisely the endpoint expectations shown there.

Integrating either nonnegative weight gives \(\ell^2/2\). Combining with (11) proves (16), including its factor \(C_U/2\). Product additivity gives four times the single-copy full entropy in either direction. The bound controls the absolute data-processing loss; it neither assumes nor proves a lower bound on the full or observed information.

## One baseline reconstruction

The same kernel \(K_0\) is used for every \(t\). Its parity support holds \(\pi_t\)-almost surely because \(\pi_t\) and \(\pi_0\) are equivalent. Therefore \(\pi_tK_0\) has exactly marginal \(\pi_t\) and conditional kernel \(K_0\). The entropy chain rule gives

\[
D(\mathbb V_t\Vert\pi_tK_0)
=\mathbb E_{\pi_t}D(K_t\Vert K_0)
=\mathcal G(t,0),
\]

which is (17). Under \(\alpha r<1\), the bound for all \(t\in[0,1]\) follows by \(t^2\le1\) and \(\mathcal L_\alpha(t)\le\mathcal L_\alpha(1)\). With the stated total-variation convention, Pinsker is \(\mathrm{TV}\le\sqrt{D/2}\); substitution produces exactly \(\sqrt{C_U}p^2\mathcal L_\alpha(1)^{1/2}\|d\|_2/2\) in (18).

The forward observation kernel is the deterministic parity map, and the reverse kernel is the one fixed baseline conditional law. Thus the stated uniform comparison of parameterized experiments follows. The result is existence of a reconstruction kernel; no efficient method for sampling it is inferred.

## Diffuse spatial regime

For a window of at most \(C_WR^3\) edges and coefficient supremum \(\varepsilon R^{-2}\),

\[
\|d^{(R)}\|_{3/2}
\le(C_WR^3)^{2/3}\varepsilon R^{-2}
=C_W^{2/3}\varepsilon,
\qquad
\|d^{(R)}\|_2^2\le C_W\varepsilon^2R^{-1}.
\]

These are exactly (20). The fixed smallness condition in the text ensures \(2r<1\) uniformly in \(R\), and also bounds \(H\) by a constant times \(\varepsilon\). Hence with \(\alpha=p=2\), \(\mathcal L_2(1)\) is uniformly bounded, with constants allowed to depend on a chosen sufficiently small upper bound for \(\varepsilon\). Substitution into (16) and (18) proves both orders in (21), uniformly in the interpolation parameters and the signs of admissible perturbations.

The coupling floor is uniform by hypothesis and is needed for the same uniformity in \(C_U\). Negative changes from the homogeneous critical background provide the stated admissible example for large \(R\). The reconstruction conclusion is absolute and remains valid even if the complete thermal information itself tends to zero; no nondegenerate limiting experiment is claimed.

## Scope

The theorem concerns the actual four-replica ferromagnet under finite physical perturbations and its complete discrete parity observation. It supplies neither recovery from continuum parity white noise nor a source-conditioned conditional kernel. The diffuse endpoint-kernel condition is not identified with the original prescribed staircase. The result adds no non-Gaussian continuum fourth moment or bulk conformal limit. All of these qualifications are explicit in the source.

## Canonical transfer audit

The complete current [canonical theorem](../work/parity-thermal-information-transfer.md) and [source proof](parity-thermal-information-transfer.md) were both read after consolidation. A direct file comparison confirms that every equation (1)–(21), proof paragraph, hypothesis, constant, integration weight, and scope qualification is retained without a mathematical change. The only body differences are the three destination-relative link adjustments for the spatial-score, local-score, and higher-replica moment inputs; all three still resolve to the same inspected statements and section anchors. The final provenance paragraphs differ only to identify the source, canonical copy, and review status.

**Canonical transfer verdict: pass.** In particular, consolidation preserves the \(\alpha\ell r<1\) restriction, the common positive coupling floor, both endpoint laws in (15), the single parameter-independent \(K_0\), and the complete-discrete-parity limitation. No local-parity-score, source, canonical, or navigation file was edited during this transfer audit. The canonical footer's pending audit sentence may now be updated by the coordinating author to link this completed section.

## Scoped pointer audit

The current uncommitted diff in [parity-local-score.md](../work/parity-local-score.md) was read together with its surrounding final scope paragraph. It contains only removal of the superseded information-transfer exclusion and one three-sentence pointer to the reviewed canonical theorem. **Pointer verdict: pass.** The pointer correctly attributes the added result to the combination with spatial score control, identifies both directed entropy losses and the single baseline reconstruction kernel, retains complete discrete parity and the sufficiently weak \(R^{-2}\) regime on \(O(R^3)\) edges, and excludes continuum parity, the positive source law, and application to the original prescribed staircase. It changes no equation or previously reviewed proof. The information-transfer canonical footer was also read back and now links the completed canonical transfer audit. No proof rerun or source, canonical, or navigation edit was made for this narrow check.
