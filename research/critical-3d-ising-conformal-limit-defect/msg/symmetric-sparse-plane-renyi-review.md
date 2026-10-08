# Independent review of the symmetric sparse plane theorem

Research date: 2026-10-08. This is an independent actual-file review of [symmetric-sparse-plane-renyi.md](symmetric-sparse-plane-renyi.md), equations (1)–(26), performed after the manuscript was declared mathematically frozen. The reviewer did not participate in its proof development. The complete manuscript was read and its new argument reconstructed from the physical finite-volume laws through both canonical limits.

**Verdict: pass.** Every displayed estimate and the stated scope follow from the accepted interfaces. No mathematical correction or source edit is required.

The reviewed source has SHA-256 `bc35a12ed6e25d8528809b226414f98143e115787c83a0a90e08db0cea40ef43`. The final complete actual-file read includes the explicit integer \(N\ge1\) lead-in to (23). The accepted inputs inspected were the finite-graph and canonical statements in [signed-energy-product.md](../work/signed-energy-product.md), the uniqueness, local stability, and finite-change mechanism in [thermodynamic-limit.md](../work/thermodynamic-limit.md), the general reflected-background interface and canonical passage in [plane-susceptibility-higher-moment.md](../work/plane-susceptibility-higher-moment.md), and the line criterion and physical variance lower bound in [line-coupling-equivalence.md](../work/line-coupling-equivalence.md). Their existing proofs and computational checks were not rerun.

## Physical profile and reflected pair

Equations (1)–(3) define admissible deterministic physical coupling fields. Reflection of the baseline makes the two original rung couplings equal. Adding the same admissible increment at the two reflected heights preserves reflection. The interval \([-\beta,\beta]\) is convex, so changing the two rungs with independent parameters in \([0,1]^2\) stays critically dominated, including for negative increments and saturated endpoints. The strictly increasing positive heights escape every finite region. The source remains disjoint from the observed plane.

In a symmetric finite free box, conditioning on every central-plane spin separates the positive and negative halves. Reflection fixes the conditioned plane configuration pointwise, identifies the two conditional means, and gives

\[
\mu(F_+F_-\mid\mathscr P_{\rm fin})
=\mu(F_+\mid\mathscr P_{\rm fin})^2.
\]

Consequently (8)–(9) hold with \(P_{\rm fin}u=1\), \(Z=P_{\rm fin}u^2\ge1\), and the actual paired-source marginal density \(r=u^2/Z\). This is a factorization in the finite free box, where it is justified by the graph separation. The proof does not require an analogous assertion about conditionally independent canonical infinite halves.

For (10), write \(\Gamma(s,t)=\log\mu\exp[\delta(sX_a+tX_{-a})]\). Then

\[
\log Z=\Gamma(1,1)-\Gamma(1,0)-\Gamma(0,1)+\Gamma(0,0).
\]

The mixed derivative is exactly \(\delta^2\operatorname{Cov}_{s,t}(X_a,X_{-a})\). Each of the two critical reference crossing products has both factors spanning vertical distance \(2a\), hence their sum is at most \(2K^2/(2a)^2\). Integration over the unit square therefore gives \(\log Z\le\delta^2K^2/(2a^2)\le L/a^2\), with \(L=2\beta^2K^2\). The lower bound uses \(Z\ge1\); no sign condition on the intermediate covariances has been inserted.

The normalized one-half source satisfies \(e^{-2|\delta|}\le u\le e^{2|\delta|}\). The independent-copy variance formula and the Lipschitz constant \(2e^{2|\delta|}\) of squaring on this interval yield

\[
\operatorname{Var}(u^2)\le4e^{4|\delta|}\operatorname{Var}(u),
\qquad
\operatorname{Var}(u)=Z-1.
\]

Since \(Z\ge1\), \(|\delta|\le2\beta\), and \(a\ge1\),

\[
P_{\rm fin}(r-1)^2
\le4e^c(e^{L/a^2}-1)
\le4e^{c+L}L/a^2=C_0/a^2.
\]

This verifies every factor in (11). The full paired log source has oscillation at most \(4|\delta|\le c=8\beta\). Its normalized density lies in \([e^{-c},e^c]\), and conditional expectation preserves this interval, proving (12).

## Canonical one-pair passage

The finite source has a positive bounded full density. Multiplying the canonical baseline by this density changes every finite DLR kernel by precisely the two altered interactions. Critical signed-state uniqueness therefore identifies the tilt with the canonical endpoint, including when the unchanged background already contains infinitely many other modified rungs. This establishes the full finite-change density before taking any observed-plane limit.

For a fixed finite observed set, restricting the finite-box plane density contracts its centered second moment. Local convergence passes the two finite observed distributions, and finite energy makes every limiting baseline atom positive. The finite-dimensional chi-square expression therefore converges without a zero-denominator issue. An exhaustion of the plane gives the conditional-expectation martingale of the bounded canonical projected density. Its second moment passes to the full-plane limit, retaining (11); the pointwise bounded-density interval retains (12). Thus the one-pair interface used by the iteration applies uniformly in every reflected critically dominated canonical background.

## Density iteration and both limiting laws

Equations (13)–(14) use actual equivalent finite-source plane laws. The density chain rule is \(R_n=R_{n-1}r_n\), and the accumulated upper bound is \(R_{n-1}\le e^{c(n-1)}\). Also \(|r_n-1|\le e^c-1=b_c\), since this upper endpoint dominates \(1-e^{-c}\).

Changing measure from \(P\) to \(P_{n-1}\) removes exactly one power of \(R_{n-1}\):

\[
P|R_n-R_{n-1}|^p
=P_{n-1}\bigl[R_{n-1}^{p-1}|r_n-1|^p\bigr].
\]

For every real \(p\ge2\), bounding \(|r_n-1|^{p-2}\) by \(b_c^{p-2}\) and then applying the one-pair second moment under its defining law \(P_{n-1}\) proves (15). Taking the \(p\)-th root and using Minkowski gives exactly (16), including the exponent \(c(1-1/p)(j-1)\).

When \(S_p<\infty\), the density sequence is Cauchy in \(L^p(P)\). Its \(L^1\) limit is nonnegative and has mean one. Thus it defines a probability measure on the entire plane. On each finite spin set, local stabilization of the actual coupling fields and canonical stability identify the limit with \(\mu_{\kappa^\infty}\). Agreement on finite plane cylinders identifies the full plane measure, proving (17).

The reverse construction in (18) has its own reference law \(Q\). After restoring the first \(n\) pairs, its background still has the final changes on every remaining pair. Each of these infinite deterministic backgrounds is reflected and critically dominated, and each restoration is a bounded pair perturbation. The already justified canonical one-pair bound therefore applies at every step. The reverse coupling fields stabilize locally to \(\kappa^0\), so the reverse \(L^p(Q)\) limit has mean one and identifies \(P\). This proves both absolute-continuity directions and the second bound in (4).

Only after identifying both measures does the reverse limiting density equal \(1/R\). In particular, the proof never equates a reverse finite truncation with the inverse of a forward finite truncation having a different reference background. No density between the complete infinite Gibbs states is used in either direction.

For (5)–(7), \(\ell_j=\lceil e^{j^2}\rceil\) gives a summand bounded by an exponential with negative quadratic leading term for every fixed finite \(p\). Factoring \(D^{-2/p}\) from \(S_p\) and raising the bound in (4) to the \(p\)-th power gives exactly \(B_pD^{-2}\). A finite profile admits the same forward argument and a reverse argument begun from its own finite endpoint; the corresponding partial sums are bounded by \(\Xi_p\). Thus the finite-truncation claim also holds in both directions.

The complete-state singularity example is within the accepted line criterion: infinitely many changes of size \(2\beta\) have divergent squared sum, while all changed edges lie on the specified transverse rung row. Its complete-configuration singularity is consistent with mutual absolute continuity after restriction to the plane.

## Rényi bound and moment scope

Equation (19) follows from

\[
PR^2=1+P(R-1)^2,
\qquad
Q(1/R)^2=1+Q(1/R-1)^2.
\]

Relative entropy in each direction is bounded by the corresponding order-two Rényi divergence, either by order monotonicity or by Jensen under the numerator law.

For every real \(\alpha>2\), Taylor's integral formula gives

\[
(1+x)^\alpha-1-\alpha x
=\alpha(\alpha-1)x^2
\int_0^1(1-t)(1+tx)^{\alpha-2}\,dt.
\]

For \(x\ge0\), the integrand factor is at most \(2^{(\alpha-3)_+}(1+x^{\alpha-2})\). For \(-1\le x\le0\), it is at most one. This proves (20) with the displayed \(C_\alpha\), including noninteger orders and \(x=-1\). Centering removes the linear term; applying (7) at orders two and \(\alpha\) proves (21). For \(1<\alpha\le2\), order monotonicity gives the stated bound from (19).

These are estimates for fixed finite orders, with constants allowed to depend on that order. All positive likelihood moments and inverse-density moments in their displayed defining measures exist. Lower positive moments follow from the higher ones. The source does not assert an order-infinity bound or uniformity as the order tends to infinity.

For (22), the series ratio is \(e^{c(1-1/p)}q^{-2/p}\). Its strict convergence condition is exactly \(\log q>4\beta(p-1)\). A fixed geometric ratio supplies the indicated range of density moments; the superexponential geometry supplies every finite order. The manuscript correctly keeps these scopes separate.

## Susceptibility transport

The accepted higher-moment theorem explicitly applies to every original reflected critically dominated background with the same finite row source. The lower variance bound is also uniform in those backgrounds: selecting one parity of row endpoints carrying at least half the coefficient square sum gives

\[
V_N^0\ge\tfrac12\operatorname{sech}^2(6\beta)
\sum_{z=-N}^{N}(2\beta)^2
=2\beta^2\operatorname{sech}^2(6\beta)(2N+1).
\]

Dividing the accepted higher-moment estimate by this bound proves (24), for integer \(N\ge1\) and every real \(p\ge2\), with a profile-independent model constant.

Let \(F_N=U_N^0/V_N^0-1\). Hölder under \(P\), using the actual density \(R=dQ/dP\), gives

\[
Q|F_N|^r
\le (PR^2)^{1/2}\|F_N\|_{L^{2r}(P)}^r
\le
A_{\beta,K}^{\,r}(2r)^{2r}
\left(1+B_2/D^2\right)^{1/2}
N^{-1/2}[1+\log(2N)]^{3/2}.
\]

This verifies (25) for every real \(r\ge1\), with an explicit permissible choice of its unspecified constant. The bound is for the absolute \(r\)-th moment; its \(r\)-th root gives the stated norm rate and (26). Mutual absolute continuity also makes the baseline conditional-variance observable well defined under the opposite plane law, independently of its baseline null-set version.

For the reverse statement, the final infinite profile itself satisfies the matching higher-moment theorem. Repeating the same calculation with its own \(U_N^\infty,V_N^\infty\) and the density \(dP/dQ\) proves the reversed transport. In both directions, the susceptibility is computed in its defining background while the expectation is taken in the opposite actual profile. The coupling profiles may remain fixed while \(N\) grows. Only the density's second moment is needed, so \(q>e^{4\beta}\) already suffices for every fixed transported moment order.

## Audit scope

All equations (1)–(26), constants, actual measure changes, finite and infinite profile passages, and scope qualifications pass. A separate auxiliary algebra audit independently checked (19)–(22) and (24)–(26) from the stated density and matching-susceptibility inputs and reached the same conclusion.

The theorem remains restricted to reflected sparse physical source profiles. It does not establish dense-row or nonsymmetric profile equivalence, the fixed-strength homogeneous endpoint, a logarithmic endpoint entropy target, or an infinite-source conditional variance. This review created only this new review file. No manuscript, canonical theorem, navigation file, old verification, numerical scan, or commit was changed.

## Canonical actual-file audit

Research date: 2026-10-08. The promoted [canonical theorem](../work/symmetric-sparse-plane-likelihood.md) was independently read in full after its freeze, including every equation (1)–(26), all surrounding proof, and its review and scope paragraph. Its SHA-256 is `f7669110f60b73b2c7ae4b76143bea854111d4254a384e43de59d318d88b7ead`.

**Canonical verdict: pass.** The complete proof and all 26 equation numbers are preserved. The physical one-pair estimate, admissible interpolation rectangle, canonical projection passage, forward and reverse limiting measures, moment constants, both Rényi directions, and fixed-strength susceptibility transport retain the conclusions checked above. No mathematical correction is required.

An exact line comparison with the current [message source](symmetric-sparse-plane-renyi.md) was inspected in addition to the complete canonical read. It contains precisely five changes from `../work/` references to sibling work-file references, two review-link adjustments to `../msg/`, and replacement of the source's final work-status sentence by a canonical source-preservation sentence linking back to the message source. No definition, equation, proof step, hypothesis, rate, or mathematical scope statement changed. The canonical review paragraph accurately distinguishes this nonparticipating primary audit from the separately disclosed technical review.

The complete current diffs for [sparse-shape-localization.md](../work/sparse-shape-localization.md) and [endpoint-susceptibility-transfer.md](../work/endpoint-susceptibility-transfer.md) were also inspected. Each adds exactly one three-sentence introductory paragraph linking to the canonical theorem, with no deletion or other alteration. The sparse-localization pointer restricts the new mutual likelihood and finite-order Rényi conclusions to reflected plane profiles under the stronger spacing condition. The endpoint-transfer pointer identifies fixed reflected sparse profiles whose finite susceptibility source grows while their couplings stay fixed. Both pointers expressly retain the open fixed-strength homogeneous endpoint. Their reference to susceptibility transport is consistent with the canonical normalized finite-source susceptibility statement and does not replace either older theorem's own amplitude regime.

This addendum records the actual promoted file and the two authorized pointer diffs. The reviewer changed only this review file, appending the present section. No canonical file, source manuscript, pointer, navigation file, old verification, numerical scan, or commit was changed by this audit.
