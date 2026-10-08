# Independent review of polynomial sparse plane transport

Research date: 2026-10-08. This review covers the complete frozen [polynomial sparse plane transport manuscript](polynomial-sparse-plane-transport.md), equations (1)–(34), with SHA-256 `b84af2fccba52e16534700867dc6b50fac0f0bcb67e945dfc259cce9c004dc7f`. The reviewer received and read this manuscript after its freeze and did not participate in developing its argument. The physical measure construction, every displayed constant, both limiting measures, and all transport and integrability scopes were reconstructed independently.

**Verdict: pass.** All 34 equations and the stated conclusions follow from the accepted interfaces. No mathematical correction is required.

The accepted inputs are the finite-graph signed covariance comparison in [signed-energy-product.md](../work/signed-energy-product.md), critically dominated canonical uniqueness and local stability in [thermodynamic-limit.md](../work/thermodynamic-limit.md), and the general reflected-background bound in [plane-susceptibility-higher-moment.md](../work/plane-susceptibility-higher-moment.md). The linear physical row-variance lower bound is consistent with the uniform finite-energy estimate in [line-coupling-equivalence.md](../work/line-coupling-equivalence.md). These interfaces were already inspected in the preceding actual-file review in this task; their proofs and old verification were not rerun. No claimed result below depends on a positive likelihood moment imported from the earlier sparse-profile theorem.

## Physical affinity calculation

The geometry and admissibility conditions in (1)–(3) preserve reflection at every symmetric endpoint. At each changed rung, the coupling interpolates inside the convex interval between two allowed values. Thus the independent two-half interpolation rectangle in (6) remains critically dominated even for increments of different signs. Increasing positive integer heights escape every finite region, which is the local stabilization needed later. The nonnegative double series in (3) gives \(q_n\to0\) whenever \(q_0<\infty\).

In a symmetric finite free box, conditioning on all central-plane spins separates the positive and negative halves. Reflection leaves the conditioned plane configuration unchanged. Consequently the conditional factor for a symmetric source is \(u_s^2\), and the mixed conditional product is \(u_su_t\). Both are strictly positive. Normalizing gives exactly

\[
\frac{dP_s}{dP_0}=\frac{u_s^2}{Z(s,s)},
\qquad P_0(u_su_t)=Z(s,t),
\]

and hence the affinity formula (7), with no missing one-half normalizer. Reflection also gives \(Z(s,t)=Z(t,s)\). Taking minus twice the logarithm of the affinity produces the rectangle difference in (8). Its mixed derivative is the actual covariance of \(A_+\) and \(A_-\) under the independent physical tilts.

For the rung pair at heights \(a_i,-a_j\), both critical crossing products have both factors spanning vertical distance \(a_i+a_j\). The signed product theorem and triangle inequality give the coefficient \(2K^2\) in (9), with \(|\delta_i\delta_j|\). Integrating the absolute covariance bound over a square of side \(|t-s|\) yields the upper bound in (10). Nonnegativity comes from affinity, rather than a covariance sign assumption. With the convention (4),

\[
H^2=2(1-e^{-D_{1/2}/2})\le D_{1/2},
\]

so the stated Hellinger constant is correct.

The canonical passage first restricts to a fixed finite physical observation, where affinity increases and local convergence passes its finite probability sum. Exhausting the plane then recovers full affinity by the conditional-density martingale under a common dominating measure. Equivalently, the finite source has a positive bounded canonical Gibbs density: the DLR kernels identify its tilt, and uniqueness identifies the canonical endpoint. This reasoning applies in a reflected baseline with infinitely many other changed rungs. Only the resulting spatial bound is used in the canonical state; the finite-box conditional factorization is not assumed there.

## Forward and reverse actual measure

For each finite profile, the bounded physical tilt gives the density \(R_n\) in (11). Hellinger distance is independent of the chosen dominating measure. Applying the finite-block estimate in the actual preceding background therefore proves (12) under the common reference \(P\), with the tail bound \(q_m\).

The square roots have \(L^2(P)\) norm one and are Cauchy. Their limit lies in the closed nonnegative cone and also has norm one. The identity

\[
|R_n-v^2|=|\sqrt{R_n}-v|(\sqrt{R_n}+v)
\]

and Cauchy–Schwarz give the stated \(L^1\) bound with coefficient two. Thus the limit is a probability density, without loss of mass. Local stabilization and canonical stability identify its finite plane marginals with those of the actual final Gibbs state. Finite plane cylinders determine the complete plane law. Taking the limit in (12) proves (13), including \(H^2(P,Q)\le q_0\) at \(n=0\).

The reverse sequence is constructed from the actual final state and restores the first \(n\) pairs while keeping the final changes on all remaining pairs. Each such infinite background remains reflected and critically dominated, and each finite restoration has a bounded density relative to \(Q\). Its square-root Cauchy estimate uses the same \(q_n\). Local stabilization is now to \(\kappa^0\), so its probability-density limit identifies \(P\), proving (14).

Both directions are therefore established using their own actual Gibbs laws and references. Only after these identifications is the reverse density the reciprocal of the forward density. No positive lower bound survives by assumption, and no density between the complete infinite Gibbs states is needed.

## Squared Hellinger tail and entropy

The oscillation of the first \(n\) paired source terms is at most

\[
4\sum_{j\le n}|\delta_j|\le8\beta n=cn.
\]

Normalizing the full density, then conditionally projecting it, proves both intervals in (15). Pointwise,

\[
R\le2R_n+2(\sqrt R-\sqrt{R_n})^2.
\]

Integrating over an arbitrary complete-plane event gives the forward inequality (16), with coefficient two on \(q_n\). The reverse construction gives its second inequality under the correct reference measure.

On \(R>4e^{cn}\), one has \(\sqrt{R_n}\le\sqrt R/2\). Thus

\[
Q(\log R>t_n)
=P[R\mathbf1_{\{R>4e^{cn}\}}]
\le4P(\sqrt R-\sqrt{R_n})^2\le4q_n.
\]

The same calculation for \(S\) proves (17). The square of Hellinger distance, rather than its square root, is indeed available here.

For (18), \(\log x\le x-1\) gives \(h(x)\le(x-1)^2\), with the continuous value at zero included. On \([0,4]\), the factorization \((x-1)^2=(\sqrt x-1)^2(\sqrt x+1)^2\) gives the coefficient nine. On \(x>4\), dropping \(-x+1\) gives the upper-tail bound. Since \(PR=1\), the nonnegative extended expectation \(Ph(R)\) equals relative entropy; the possible negative part of \(R\log R\) is bounded and causes no ambiguity.

The layer-cake identity above \(t_0\) contributes \(t_0Q(\log R>t_0)\) and the integral of the remaining tail. Applying (17) on each interval \([t_n,t_{n+1}]\), of length \(c\), gives exactly

\[
D(Q\Vert P)\le(9+4t_0)q_0+4c\sum_{n\ge0}q_n.
\]

Repeating this under \(Q\) for \(S\) proves the other direction in (5). The index identity \(\sum_{n\ge0}\mathbf1_{\{i>n,j>n\}}=\min(i,j)\) verifies (20) by Tonelli. Its rank factor is neither \(\min(i,j)-1\) nor \(\max(i,j)\).

For the additional logarithmic moments in (21), set \(y=\sqrt x\) on \(1\le x\le4\). Since \(1\le y\le2\),

\[
x(\log x)^k
\le4\,2^k(y-1)^k
\le2^{k+2}(y-1)^2,
\qquad k\ge2.
\]

This proves the small-fluctuation coefficient for every real \(k\ge2\). The upper-tail layer cake gives \(4t_0^kq_0\) and the increments \(4(t_{n+1}^k-t_n^k)q_n\). Summing those increments up to \(n=\min(i,j)-1\) gives exactly the second line of (21). Both formulas remain valid with an infinite right side. The finite conclusions concern positive parts of logarithms under the numerator laws; they are not positive likelihood moments above one.

## Polynomial budget and finite profile

For \(s>1\), the heights in (22) are strictly increasing integers. Grouping ordered pairs with indices above \(n\) by their maximum \(j\) gives exactly \(2(j-n)-1\) pairs. The bound \(|\delta_i\delta_j|\le4\beta^2\) gives the first coefficient \(8\beta^2K^2\) in (23); replacing the pair count by \(2j\) gives the second coefficient \(16\beta^2K^2\).

With \(\eta=2s-2>0\), the remaining sum satisfies

\[
\sum_{j>n}j^{-1-\eta}
\le(n+1)^{-1-\eta}+\eta^{-1}(n+1)^{-\eta}
\le(1+\eta^{-1})(n+1)^{-\eta}.
\]

This includes \(n=0\), and proves the displayed \(A_s\). Consequently all \(s>1\) satisfy the absolute-continuity hypothesis. Summing \((n+1)^{-\eta}\) proves (24) exactly when the stated sufficient condition \(\eta>1\), or \(s>3/2\), holds. The logarithmic-moment series in (21) is bounded by a constant times \(\sum(n+1)^{k-1-\eta}\), giving its stated sufficient condition \(\eta>k\).

A finite truncation can be treated as the same construction with zero increments after its last changed index. Its forward and reverse budgets are bounded by the corresponding infinite-profile budgets, so the finite-truncation claims are valid in both directions. Divergence of a sufficient budget is not promoted to an impossibility claim about the actual plane measures.

## Actual susceptibility and transported moment

The accepted matching-law theorem applies to every reflected critically dominated original background, including the infinite final sparse profile. Its linear variance lower bound gives (26) from the finite source (25), with \(A\) uniform in the profile, increments, \(N\), and real moment order \(p\ge2\). For each fixed event threshold, the forward inequality (16) first takes \(N\to\infty\) at fixed \(n\), then \(n\to\infty\); this proves (27) using only \(q_0<\infty\). The reverse statement uses the final background's own susceptibility and matching-law estimate. Equivalence ensures that these conditional observables are well defined under the opposite plane law regardless of their original null-set versions.

For the unbounded moment argument, Markov applied to (26) gives

\[
P(F_N>x)\le\varepsilon(Ap^2/x)^p.
\]

At \(p=2\), this is the coefficient \(16A^2\) in (28). For \(x\ge T=4e^2A\), the admissible real order \(p=\sqrt{x}/(e\sqrt A)\ge2\) gives the exact exponential factor \(e^{-\lambda\sqrt x}\), with \(\lambda=2/(e\sqrt A)\).

For (29), \(n=\lfloor v/(2c)\rfloor\) satisfies \(cn\le v/2\) and \(n+1\ge v/(2c)\), also when \(n=0\). Substituting the event probability and (23) into (16) gives the displayed coefficient \(2A_s(2c)^\eta\). Taking \(v=L+\lambda\sqrt x\) gives (30).

The change of variables \(y=\lambda\sqrt x/L\) gives exactly

\[
\int_0^\infty r x^{r-1}(L+\lambda\sqrt x)^{-\eta}\,dx
=2r\lambda^{-2r}L^{2r-\eta}
\operatorname B(2r,\eta-2r).
\]

Its integrability condition is \(\eta>2r\), as stated in (31). This is a condition for integrating the supplied upper bound, not a necessary condition for the actual susceptibility moment.

The small-\(x\) split is valid for sufficiently large \(N\). The first interval contributes at most \(\varepsilon^{r/4}\le\varepsilon^{1/4}\) for \(r\ge1\). On the second bounded interval, take \(v=L/2-\log(16A^2)\); eventually \(v\ge L/4>0\). Equation (29) then gives the stated uniform bound \(O(\varepsilon^{1/4}+D^{-2}L^{-\eta})\). The exponential part of the large tail integrates to \(O_r(\varepsilon^{1/2})\), while (31) controls the polynomial part. Since \(L^{-\eta}\le L^{2r-\eta}\) for \(L\ge1\), these terms combine to (32) with the displayed exponent \(2r+2-2s\) and threshold \(s>r+1\).

Equation (32) bounds the absolute \(r\)-th moment. Its norm rate is the \(r\)-th root, exactly as the manuscript states. The reverse proof has the same constants and uses the final state's own susceptibility under expectation in \(P\). The couplings may stay fixed throughout \(N\to\infty\), including infinitely many increments of magnitude \(2\beta\); none is required to shrink with \(N\).

## Denser example and scope

The integer heights in (33) are strictly increasing because their explicit \(j\) term increases and the remaining term is nondecreasing. For \(t=\log(j+1)\), completing the square gives \(t^2\ge st-s^2/4\), hence

\[
a_j\ge D e^{-s^2/4}(j+1)^s\ge D e^{-s^2/4}j^s.
\]

Thus every polynomial comparison is available for the same fixed height sequence, with its budget constant enlarged by at most \(e^{s^2/2}\). Choosing \(s>r+1\) proves each fixed susceptibility moment; choosing it still larger gives any prescribed negative logarithmic power. The entropy and logarithmic moment claims follow from their respective budgets. The heights are subexponential since \(\log a_j=O((\log j)^2)\) for fixed \(D\). None of these observations supplies a Rényi order above one.

The near-linear heights in (34) are also strictly increasing. Maximum-index grouping gives the explicit upper bound

\[
q_0\le16\beta^2K^2D^{-2}
\sum_{j\ge1}\frac1{j(1+\log j)^{2\gamma}},
\]

which is finite for \(\gamma>1/2\). This proves the claimed equivalence, \(O(D^{-2})\) squared Hellinger bound, and both probability transports. The manuscript correctly limits this example to those conclusions.

The full homogeneous unit-strength mask has a divergent \(q_0\) budget, so the theorem does not cover that endpoint. The final qualifications concerning homogeneous susceptibility transport, its logarithmic entropy target, nonsymmetric profiles, and the bulk conformal limit agree with the proved statements.

## Audit scope

All equations (1)–(34), constants, finite-box and canonical passages, both actual limiting measures, entropy and logarithmic-moment conventions, probability and moment rates, and spacing examples pass. An auxiliary independent algebra audit read (28)–(34), taking (16), (23), and (26) as inputs, and separately confirmed the order choice, floor constant, beta integral, small-tail bound, and example scopes. Its result agrees with this full-file reconstruction.

Only this new review file was written. No manuscript, canonical theorem, pointer, shared navigation file, old verification, numerical scan, or commit was changed.

## Canonical actual-file audit

Research date: 2026-10-08. The promoted [canonical theorem](../work/polynomial-sparse-plane-transport.md) was independently read in full after its freeze. This read covers all equations (1)–(34), their complete proof, both denser-profile examples, and the final review and scope paragraphs. The audited canonical SHA-256 is `22b7b67a34ff2d4ae228e1cec71368d201fb66300371f4e499d1cfd030862432`.

**Canonical verdict: pass.** The actual physical finite-box affinity, both canonical square-root likelihood limits, squared Hellinger event and logarithmic tails, entropy constants, polynomial budgets, and susceptibility transport all retain the conclusions established by the independent review above. All 34 equations and their numbering are preserved. No mathematical correction is required.

An exact line comparison with the current [message source](polynomial-sparse-plane-transport.md) was inspected alongside the complete canonical read. Its only differences are four changes from `../work/` links to sibling work-file links, two changes of review links to `../msg/`, and the final provenance sentence: the message source points to the canonical theorem, while the canonical theorem links back to the reviewed source and records preservation of its proof. No equation, definition, hypothesis, proof step, constant, limiting measure, or mathematical scope statement differs. The review paragraph accurately distinguishes this nonparticipating audit from the disclosed development-participating technical review.

The complete current diffs of the three authorized pointer files were also inspected. Each contains exactly one replacement of an existing opening paragraph, with no other change:

* [symmetric-sparse-plane-likelihood.md](../work/symmetric-sparse-plane-likelihood.md) retains its stronger Rényi conclusions under their original spacing hypotheses. Its new pointer correctly attributes near-linear equivalence and probability transport, polynomial entropy for \(s>3/2\), and each fixed susceptibility moment for \(s>r+1\) to the new theorem and its Hellinger-tail proof.
* [sparse-shape-localization.md](../work/sparse-shape-localization.md) retains the older reflected-profile likelihood and finite-order Rényi statement, adds the correct new thresholds and \(O(D^{-2})\) relative-entropy scale, and expressly prevents extending the older Rényi claim to the weaker-spacing profiles.
* [endpoint-susceptibility-transfer.md](../work/endpoint-susceptibility-transfer.md) keeps the stronger likelihood theorem's spacing qualification, states the new probability, entropy, and fixed-order moment conclusions with their respective hypotheses, and preserves each susceptibility's defining background while the actual profiles remain fixed.

All three pointers explicitly retain the open fixed-strength homogeneous row endpoint. Their references to transport without a likelihood power-moment bound describe the proved Hellinger-tail method; they do not claim such moments are impossible or infer a Rényi order above one from the new logarithmic estimates. The canonical theorem separately retains the near-linear example's restriction to equivalence, squared Hellinger control, and probability transport.

This addendum audits the actual canonical artifact and all three pointer diffs. Only this section was appended to the existing review. No canonical theorem, source manuscript, pointer, shared navigation file, old verification, numerical scan, or commit was changed by the reviewer.
