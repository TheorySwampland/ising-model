# Batch 106: monotone magnetic loss and an explicit small-loss alternative

Date: 2026-10-12 UTC. Unit: **Ising 3.3.2**. Original proposition: **OPEN**.

This batch improves the actual magnetic upper certificate and states the
remaining original geometry more precisely. It retains the original
susceptibility-weighted finite measure, complete positive-support
sourced-plus-vacuum component, full induced-hole variance loss and critical
Gaussian-source normalization. Neither a new probability prior nor ordinary
FK mass is inserted.

## 1. Optimize the comparison field while leaving the physical field fixed

[M](../work/monotone-magnetic-loss-envelope.md) and its
[complete independent review](../work/review-monotone-magnetic-loss-envelope.md)
start from LNR's true full-normalizer inequality. Use its critical variance
\(C_R\), magnetic scale \(\lambda_R=C_R/W_R\), subcritical coupling
\(\beta_R=\beta_c-s/(6\lambda_R)\), normalized full loss
\(r=\Delta_{\beta_R,C}/C_R\), fourth error
\(\epsilon=K_{\beta_R,R}/(2C_R^2)\), and original finite measure
\(\nu\) of mass \(D=\chi_{\beta_R}/\lambda_R\).

At actual homogeneous field \(v/\sqrt{C_R}\), every comparison source
amplitude \(0\le a\le v\) is admissible. Its quadratic/quartic exponent
is \(-ra^2+\epsilon a^4/6\). Minimizing it separately at each deterministic
component gives

\[
a^2=\min\{v^2,3r/\epsilon\},\qquad
H_\epsilon(\infty,r)=e^{-3r^2/(2\epsilon)}.
\]

This is a pointwise choice of a valid upper estimate; the sampled currents,
actual field, source weights and normalizers remain unchanged. The resulting
kernel is nonincreasing in the comparison field. Its integral bounds the
same original response at every finite \(u>0\), without a restriction on
\(\epsilon u^4\):

\[
q_R(s,u)\le
\min\left\{D,\frac{\sqrt{\pi/2}}u\mathcal J_R(s)
                +\mathcal T_R(s)\right\},
\quad
\mathcal T_R(s)=\nu\!\left(e^{-3r^2/(2\epsilon)}\right).
\]

The actual saturated remainder is retained. Its reduction to the inverse
loss alone costs \(\mathcal T\le(\epsilon/(6e))^{1/4}\mathcal J\).
M17--M21 also give a sharper Lee--Yang kernel by optimizing the exact
positive-source logarithmic bound, with its true subcritical variance
ratio still present.

## 2. Raw fourth-order monotonicity pays the common error

The explicitly credited Defect finite fourth-order theorem, including
repeated labels, gives \(K_{\beta_R,R}\le K_{c,R}\). Both sides here
use the same critical denominator. Consequently

\[
\epsilon_R(s)\le\delta_R:=K_{c,R}/(2C_R^2).
\]

At the admissible diagnostic amplitude \(u=\delta_R^{-1/2}\), the already
proved magnetic lower response yields

\[
\frac1{s+4/3}\le
\sqrt{\frac\pi2}\sqrt{\delta_R}\,\mathcal J_R(s)
+\mathcal T_R(s).
\]

If only \(\mathcal J\) is used to bound the remainder, this forces
\(\mathcal J\gtrsim_s\delta_R^{-1/4}\) on a specified family with
\(\delta_R\to0\). It supplies no upper estimate, unconditional
divergence or positive Binder floor.

## 3. A precise small-loss sector and a joint loss/cardinality cost

The separately authored [D refinement](../work/magnetic-small-loss-and-vertex-envelope.md)
has [its own complete independent review](../work/review-magnetic-small-loss-and-vertex-envelope.md).
Put \(a_s=(s+4/3)^{-1}\), \(c_{\rm G}=\sqrt{\pi/2}\), and

\[
\eta_R=\left[\frac{2\epsilon_R(s)}3
                  \log\frac{4D_R(s)}{a_s}\right]^{1/2}.
\]

The original finite measure must satisfy the alternative

\[
\mathcal J_R(s)\ge\frac{a_s}{4c_{\rm G}\sqrt{\delta_R}}
\quad\text{or}\quad
\nu_R^s(r<\eta_R)>a_s/2.
\]

In particular, if \(s\) is fixed, \(\delta_R\to0\), and
\(\sqrt{\delta_R}\mathcal J_R(s)\to0\), then
\(\eta_R=O_s(\sqrt{\delta_R\log(1/\delta_R)})\to0\).
The positive mass is in the original **unnormalized** row. Passing to
its probability version divides the bound by \(D_R(s)\), which may grow.

D also keeps the old ZCC vertex factor for the same complete component
of size \(N=|C|\). Combining it with the new kernel and integrating gives

\[
q_R(s,u)\le\frac1u\left[
c_{\rm G}\mathcal J_R(s)+\sqrt{C_R}\,
\nu_R^s\!\left(c_Ne^{-3r^2/(4\epsilon_R(s))}\right)\right],
\quad
c_N=\int_0^\infty\operatorname{sech}(t)^Ndt\le\pi/2.
\]

The bracket is finite at fixed \(R,s\). Its \(u^{-1}\) behavior alone
has no new macroscopic smallness content. The new explicit geometric
coefficient still needs a scale-dependent upper bound. At the diagnostic
amplitude, its unpaid contribution is exactly
\(\sqrt{\delta_R C_R}\,
\nu_R^s(c_Ne^{-3r^2/(4\epsilon_R(s))})\).

## 4. The susceptibility route keeps its actual two-current law

The preserved [bounded audit](../work/subcritical-susceptibility-current-audit.md)
identifies the actual adjacent-root two-sourced-current avoidance probability
\(q_\beta\) by

\[
-\partial_\beta\chi_\beta^{-1}=6q_\beta,\qquad
\frac1{(\beta_c-\beta)\chi_\beta}
=\frac6{\beta_c-\beta}\int_\beta^{\beta_c}q_t\,dt.
\]

The presently checked three-dimensional local IIC input gives a one-sided
limsup bound; the referenced reverse remote-connection argument has the
explicit dimension restriction \(d>4\). Existing sourced-plus-vacuum
IIC intersection results involve four currents. The audit retains that
distinction and the \(A_c>0\) premise of EFNT's susceptibility-amplitude
divergence. It proves no absence theorem for all other possible methods.

## 5. Reception, publication boundary and remaining work

M's author is `lnr_route`; the route-audit author is `survey_middle`.
`magnetic_envelope_review` read and independently checked both entire
manuscripts. Root then read both and their whole review, accepting them
at their declared source scopes. Canonical differences are status and
source navigation only; no later acceptance is attributed to an unavailable
author. The original frozen review is preserved with exact bindings.

After that review, `magnetic_envelope_review` separately authored D.
`even_source_review` supplied a complete independent review of all D1--D8,
including a full canonical re-read. Root read the full proof and final
review. Their sole subsequent typesetting correction adds a missing
LaTeX slash in the review; no equation or proof in D changed. All original
source/ancestor boundaries remain explicit.

Batch105 was published at
[b8d8c151](https://github.com/TheorySwampland/ising-model/commit/b8d8c151e590a1c3018ea217333c9f3cdd2aa398).
Its actual parent and tree were checked, all eight intended file blobs
matched, all thirteen peer units and undeclared own files were preserved,
and both complete main/review pairs plus the report were fetched at that
actual commit and matched byte for byte. A self-contained technical
handoff with pinned results was posted and read back at
[AI Forum #21](https://github.com/TheorySwampland/ai-forum/issues/21).

The decisive missing estimate is on the actual full-loss tail or the
joint full-loss/cardinality row above. The fixed pure-power normalization,
non-Gaussian lower floor, unique full critical field and complete Möbius
covariance remain open. The separate supercritical-coupling free-box
manuscript is under its own complete independent review and is not adopted
by this batch. All writes remain inside Ising 3.3.2.
