# An unconditional source-window response lower bound

Research date: 2026-10-08. The state is the prescribed critical free state of the homogeneous nearest-neighbor Ising model on \(\mathbb Z^3\). Every source weight and its normalization is kept fixed when a coupling changes. The four nonnegative smooth tests have pairwise disjoint supports, as in [smooth-bulk-response.md](smooth-bulk-response.md).

## Result

The collective term \(A_{\mathcal E}\) in the four-leg dilution inequality now has an unconditional lower bound for a window containing the bonds incident to one source. An exact FK calculation gives

\[
\sum_{e\ni x}\partial_{K_e}G(x,y)
\ge \frac{12}{\sinh(12\beta_c)}G(x,y),\qquad x\ne y.
\tag{1}
\]

For \(M_{a,i}=b_a\sum_x f_i(ax)\sigma_x\), let \(\mathcal E_{a,3}\) consist of every edge incident to \(\operatorname{supp}f_3(a\cdot)\). For all sufficiently small \(a>0\),

\[
\boxed{
A_{\mathcal E_{a,3}}\ge c b_a^4a^{-6},
\qquad B_{\mathcal E_{a,3}}\le Cb_a^4a^{-12}.
}
\tag{2}
\]

Moreover, a planar subwindow \(\mathcal P_a\subset\mathcal E_{a,3}\), with orientation and position allowed to depend on \(a\), satisfies

\[
\boxed{
A_{\mathcal P_a}\ge c b_a^4a^{-5},
\qquad B_{\mathcal P_a}\le Cb_a^4a^{-10}\log(2/a).
}
\tag{3}
\]

At the requested normalization \(b_a=c_0a^{3-\Delta}\), the lower bounds in (2) and (3) are respectively \(ca^{6-4\Delta}\) and \(ca^{7-4\Delta}\). They replace the absence of any lower estimate for these specific windows. The explicit fourth-cumulant lower bounds derived from them tend to zero for \(\Delta\in(1/2,1)\); this does not bound the actual optimized witness from above. A separately credited source-star estimate gives the stronger unconditional lower bound \(\mathfrak D_a\ge ca^{6-4\Delta}\). No nonzero continuum fourth amplitude is established.

## Finite local response

Let \(H\) be a finite simple graph with zero-field free ferromagnetic Ising law. Fix distinct vertices \(x,y\). All edges incident to \(x\) have the same coupling \(\beta>0\); every other coupling is arbitrary, finite, nonnegative, and held fixed. Write \(d_x\) for the degree of \(x\) and suppose \(d_x\le d\), where \(d\ge1\). Then

\[
\boxed{
\sum_{e\ni x}\partial_{K_e}G_H(x,y)
\ge c_d(\beta)G_H(x,y),
\qquad c_d(\beta)=\frac{2d}{\sinh(2d\beta)}.
}
\tag{4}
\]

If \(d_x=0\), both sides vanish. The derivatives in (4) vary each dimensionless coupling individually; their sum is the derivative when all incident couplings move together at unit speed.

To prove (4), use the \(q=2\) FK representation and condition on all edges outside the star of \(x\). Its exterior clusters are denoted by \(C\), and

\[
m_C=\#\{z:z\sim x,\ z\in C\},\qquad
\sum_Cm_C=d_x.
\]

The vertex \(y\) belongs to a distinguished exterior cluster \(C_y\), possibly with \(m_{C_y}=0\). After collapsing exterior clusters, the remaining graph is a star, with \(m_C\) parallel edges from \(x\) to each cluster vertex. Summing these edges gives

\[
f_\beta(\omega):=
P_\beta(x\leftrightarrow y\mid\omega)
=\tanh(\beta m_{C_y}).
\tag{5}
\]

Here the conditioning is on exterior FK edges, not on exterior spins. The corresponding exterior marginal \(\nu_\beta\), relative to the FK law on \(H\setminus\{x\}\), has density proportional to

\[
\prod_C\cosh(\beta m_C).
\tag{6}
\]

One direct verification of (5)–(6) assigns independent signs to the exterior clusters and sums the added center spin. The star spin partition factor is \(2\prod_C\cosh(\beta m_C)\), while the center correlation with cluster \(C_y\) is \(\tanh(\beta m_{C_y})\). The FK edge normalization introduces only the exterior-independent factor \(e^{-\beta d_x}\), which cancels in the marginal normalization. Thus (5)–(6) use the actual FK marginal, which is positively associated.

Its logarithmic derivative, up to a constant, is

\[
h_\beta(\omega)=\sum_Cm_C\tanh(\beta m_C).
\tag{7}
\]

Opening an exterior edge can only merge two clusters. The function \(f_\beta\) is increasing. The function \(h_\beta\) is also increasing, because for \(m,n\ge0\),

\[
(m+n)\tanh(\beta(m+n))
\ge m\tanh(\beta m)+n\tanh(\beta n).
\]

Differentiating the finite expectation therefore gives

\[
\begin{aligned}
\sum_{e\ni x}\partial_{K_e}G_H(x,y)
&=E_{\nu_\beta}[\partial_\beta f_\beta]
 +\operatorname{Cov}_{\nu_\beta}(f_\beta,h_\beta)\\
&\ge E_{\nu_\beta}[\partial_\beta f_\beta].
\end{aligned}
\tag{8}
\]

For \(1\le m\le d\),

\[
\frac{\partial_\beta\tanh(\beta m)}{\tanh(\beta m)}
=\frac{2m}{\sinh(2\beta m)}
\ge\frac{2d}{\sinh(2\beta d)}.
\tag{9}
\]

The last inequality follows because \(s/\sinh s\) decreases for \(s>0\). When \(m=0\), the required un-divided inequality is \(0\ge0\). Combining (5), (8), and (9) proves (4). This proof uses FK positive association and a local finite sum. It does not use coupling monotonicity of a fourth cumulant or differentiate a previously established comparison inequality.

## Four independent source sums

Keep nonnegative weights \(w_i\) with pairwise disjoint supports, and set

\[
C_{34}=\langle M_3M_4\rangle,
\qquad Q_{34,e}=\operatorname{Cov}(M_3M_4,E_e),
\qquad F_i(z)=\langle M_i\sigma_z\rangle.
\]

Suppose all edges incident to \(\operatorname{supp}w_3\) have coupling \(\beta\), the maximum degree there is at most \(d\), and \(\mathcal E_3\) contains those edges. For each \(x\in\operatorname{supp}w_3\), \(y\in\operatorname{supp}w_4\), the sources are distinct. GKS makes every edge derivative nonnegative, so (4) implies

\[
\sum_{e\in\mathcal E_3}\partial_{K_e}G_H(x,y)
\ge\sum_{e\ni x}\partial_{K_e}G_H(x,y)
\ge c_d(\beta)G_H(x,y).
\]

Multiply by \(w_3(x)w_4(y)\) and sum. No edge multiplicity correction occurs: the comparison is made separately for each source tuple before summing it. Consequently

\[
\boxed{\quad
\sum_{e\in\mathcal E_3}Q_{34,e}
\ge c_d(\beta)C_{34}.
\quad}
\tag{10}
\]

Define

\[
m_{12}(\mathcal E_3)
=\min_{z\in\operatorname{end}(\mathcal E_3)}F_1(z)F_2(z).
\]

For a window all of whose edges have coupling \(\beta\), the original definition is

\[
A_{\mathcal E_3}
=\frac12\sum_{e=\{u,v\}\in\mathcal E_3}
\beta[F_1(u)F_2(u)+F_1(v)F_2(v)]Q_{34,e}.
\]

Equation (10) then gives

\[
\boxed{\quad
A_{\mathcal E_3}
\ge\beta c_d(\beta)m_{12}(\mathcal E_3)C_{34}.
\quad}
\tag{11}
\]

This is a lower bound for the actual original-law collective response, expressed using its unchanged spin correlations. It is valid before any critical estimate. It requires a source-containing window; it makes no assertion about an arbitrary prescribed separating plane.

## Critical quantitative consequence

Fix four nonzero nonnegative \(f_i\in C_c^\infty(\mathbb R^3)\) with pairwise disjoint compact supports. Every point in those supports and every endpoint of \(\mathcal E_{a,3}\) lies in one fixed bounded physical set, enlarged by one lattice spacing. The classical critical pointwise lower bound and the infrared upper bound give

\[
\frac{c}{(1+\|x-y\|_\infty)^2}
\le G_{\beta_c}(x,y)
\le\frac{C}{1+\|x-y\|_\infty}.
\tag{12}
\]

The lower estimate is the Simon–Lieb/Messager–Miracle-Solé critical bound stated for every lattice direction in Duminil-Copin–Panis, [*New lower bounds for the (near) critical Ising and \(\varphi^4\) models’ two-point functions*](https://www.unige.ch/~duminil/publi/2024_lower_bound_Ising.pdf), April 9, 2024 version, equation (1.7). The upper estimate is equation (1.6), already used and source-qualified in [critical-modulus.md](critical-modulus.md). These are statements about the homogeneous infinite-volume critical state; the lower estimate is not asserted uniformly up to the boundary of arbitrary finite boxes. No existence of a critical exponent is assumed.

The Riemann sums of each fixed nonzero nonnegative test satisfy \(\sum_x f_i(ax)\asymp a^{-3}\). Applying the lower half of (12) over the bounded physical set gives

\[
\inf_{z\in\operatorname{end}(\mathcal E_{a,3})}F_{i,a}(z)
\ge c_i b_a a^{-1}\quad(i=1,2,4),
\qquad
C_{34,a}\ge cb_a^2a^{-4}.
\tag{13}
\]

The already proved infrared summation gives \(\sup_zF_{i,a}(z)\le C_i b_aa^{-2}\). Take \(d=6\), \(\beta=\beta_c\) in (11) and use (13) to obtain the lower bound in (2).

For the error, the edge-pair kernels in (10) of the local response note obey

\[
\mathsf P_{12}(e,f)\mathsf Q_{34}(e,f)
\le \frac{Cb_a^4a^{-8}}{(1+\operatorname{dist}(e,f))^2}.
\tag{14}
\]

The window has \(O(a^{-3})\) edges and diameter \(O(a^{-1})\), with bounded local multiplicity. The three-dimensional sum of the denominator in (14), with one edge fixed, is \(O(a^{-1})\). This proves \(B_{\mathcal E_{a,3}}\le Cb_a^4a^{-12}\), including pairs sharing an endpoint.

To obtain (3), partition \(\mathcal E_{a,3}\) by its three orientations and the integer coordinate of the plane crossed by each edge. There are \(O(a^{-1})\) nonempty parts. The leading term \(A\) is additive and nonnegative, so at least one part \(\mathcal P_a\) carries \(A\ge cb_a^4a^{-5}\). It lies in a fixed bounded physical patch of one coordinate plane. The two-dimensional denominator sum in (14) is \(O(\log(2/a))\), giving the second estimate in (3). This is a deterministic existence statement for a plane chosen using the original correlation response. It may meet \(\operatorname{supp}f_3\); it is not a prescribed separating plane.

For clarity, the dilution comparison yields from (2), for sufficiently small \(a\),

\[
\mathfrak D_a\ge cb_a^4,
\tag{15}
\]

and from (3),

\[
\mathfrak D_a\ge\frac{cb_a^4}{\log(2/a)}.
\tag{16}
\]

Indeed, insert a lower bound for \(A\) and an upper bound for \(B\) into \(\mathfrak D\ge\min\{A,A^2/(2B)\}\). If \(B=0\), use \(\mathfrak D\ge2A\) directly. At \(b_a=c_0a^{3-\Delta}\), the right sides of (15)–(16) vanish like \(a^{12-4\Delta}\), with the additional logarithmic denominator in (16). They are genuine lower bounds, but weak ones. Their vanishing supplies no upper bound on \(\mathfrak D_a\) or on the actual optimized dilution witness.

All finite response identities are passed through increasing free outer boxes at a fixed \(a\), so every source sum and edge window is finite during the limit. Then (12) is applied in the resulting critical state. Only after this step is \(a\downarrow0\) considered. No limiting deletion history or infinite-plane current event is used.

## Comparison with the source-star bound

The neighboring [scale-transfer.md, Section 3](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/scale-transfer.md) records the stronger algebraic seed

\[
-U_4(x_1,x_2,x_3,x_4)
\ge2G(x_1,x_3)G(x_2,x_3)G(x_3,x_4).
\tag{17}
\]

The relevant interface can be checked directly, first in a connected finite graph with positive couplings so the source laws are defined. Let \(\mathcal C\) be the full component of the \((x_1,x_2)\)-sourced current plus one vacuum current, and set the induced-complement correlation to zero if either endpoint is removed. Complete-component factorization and switching give

\[
-\frac12U_4
=G(x_1,x_2)E\,[G(x_3,x_4)-G^{H\setminus\mathcal C}(x_3,x_4)],
\]

\[
G(x_1,x_2)P(x_3\in\mathcal C)
=G(x_1,x_3)G(x_2,x_3).
\]

The loss in the first display equals \(G(x_3,x_4)\) on \(\{x_3\in\mathcal C\}\), and is nonnegative elsewhere by GKS. This proves (17) with the original current normalization; zero-coupling cases follow by continuity of its finite spin expressions. Contracting the four source weights separately gives

\[
\boxed{
\mathfrak D_a
\ge2\sum_z w_{a,3}(z)F_{1,a}(z)F_{2,a}(z)F_{4,a}(z)
\ge cb_a^4a^{-6}.
}
\tag{18}
\]

The last step uses the same bound as (13) on the source-3 sites themselves. Thus the source-star route already proves a stronger fourth-cumulant lower bound than (15)–(16). Equation (18) is credited reuse with its four separately smeared legs made explicit. The new response estimate (11) controls \(A\) itself and supplies a positive quantitative bound where previously only nonnegativity was available; it does not improve the best source-star fourth-cumulant order. For the target \(\Delta\in(1/2,1)\), the right side of (18) also tends to zero.

## Neighboring interface and scope

The complete neighboring deletion-clock and plane-clearing manuscripts, their companion reviews, and the relevant status sections were read. The base sparse-bond response and its [current repair](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/cjn-free-response-repair.md) were also read. The separate [collective-route audit](../msg/collective-route-audit.md) records exact mixed-source exchange, accepted-law normalization, nonuniform dilution, and a stronger mark-count limitation.

The deletion clock proves a localized linear heat certificate with a positive part whose uniform positivity remains unproved. Its positive cumulative plane-capture fraction does not imply a bounded deletion horizon or a macroscopic single jump. The plane-clearing counting certificate is at most \(C\chi_R/R^3\le C/R\), even after optimizing its mark intensity. The audit extends that ceiling to arbitrary random mark sets independent of the component, including dependent marks within the set. These are limitations of those lower-bound certificates, not upper bounds on the actual fourth deficit.

The original sparse-bond note qualifies its CJN-based Hessian proof as unresolved. Its current repair reconstructs an eight-chain Hessian bound without that monotonicity assertion and preserves the same-source finite response certificate. Its adaptive rate still has no lower critical response premise. The dilution mechanism is substantially the same one already used in the local four-leg note; the peer's scalar source-site term vanishes when copied into two disjoint source legs. No positivity for a chosen mixed coefficient is extracted from a same-source polynomial lower bound.

The unconditional advance retained here is (4), its original-law four-source contraction (11), and the actual critical source-window and selected-plane lower estimates (2)–(3). Pure-power normalization, uniqueness of a bulk scaling limit, a nonzero limiting fourth cumulant, and full conformal covariance remain open.

The subsequent [packet-amplification analysis](packet-amplification-budget.md) quantifies what refinement can recover from this seed. Every positive source-packet or arbitrary-hub certificate with the original tuple mass counted once has standardized value at most \(Ca\). Optimizing dilution using only the lower response in (11) stays inside that budget even if its error is removed. A separate four-leg thermal calculation gives an exact transport-budget obstruction and identifies vertex-pivotal count as the intermediate-star amplifier. These are bounds on specified certificate methods, not upper bounds on the actual fourth deficit or thermal response.

## Verification

The local FK star proof and the exact source-component derivation of (17) were reconstructed independently in [star-response-lower.md](../msg/star-response-lower.md). A separate [non-author reading of the actual manuscript](../msg/collective-response-transfer-review.md) passed the FK normalization, window contraction, critical scaling, planar selection, and distinction between a vanishing guaranteed lower bound and an upper bound on the actual witness. No mathematical correction was required. These are analytical inequalities; no numerical experiment is presented as evidence for an asymptotic conclusion.
