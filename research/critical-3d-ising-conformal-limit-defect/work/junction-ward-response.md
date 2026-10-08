# Exact response identity at a physical unit junction

Research date: 2026-10-08. The canonical unit-junction relocation identity gives an exact discrete response identity for every bounded local observable. In its physical bond-energy channel, allocation association turns that identity into a monotone junction profile and an explicit susceptibility sum rule. A connected version gives an exact nonpositive diagonal sum of third cumulants and a convergent formula for the original straight-line energy covariance in terms of junction cumulants. The formula retains a nontrivial third-response term; it does not prove that the native vector satisfies \(n^2C_V(n)\to0\).

## State and notation

Put \(\beta=\beta_c\), and use the coordinates of [junction-relocation.md](junction-relocation.md). The original straight field \(\kappa^0\) has negative bonds

\[
\{(x,0,z),(x,1,z)\},\qquad x\ge1.
\]

Its unit translate \(\kappa^1\) instead has these negative bonds only for \(x\ge2\). Thus the two fields differ on

\[
e(z)=\{(1,0,z),(1,1,z)\},\qquad
X_z=\sigma_{(1,0,z)}\sigma_{(1,1,z)}.
\]

Let \(\mu_0,\mu_1\) be the stationary canonical states for the two plateaus. Let \(\mu_J\) be the canonical sharp junction that uses \(\kappa^0\) for \(z\le0\) and \(\kappa^1\) for \(z\ge1\). All vertical couplings are positive and equal to \(\beta\). These are actual critically dominated Gibbs states, rather than infinite exponential tilts of one another.

Write

\[
s=\sinh(2\beta),\qquad c=\cosh(2\beta),\qquad
q=\mu_0(e^{2\beta X_0}),\qquad
a=\frac{c-q}{s}.
\tag{1}
\]

The accepted straight-segment theorem gives \(0<q<1\), and the endpoint symmetry and pressure calculation give

\[
\mu_0(X_0)=-a,\qquad \mu_1(X_0)=a,
\qquad a>\tanh\beta>0.
\tag{2}
\]

The same compensated reflection identifies the centered energy covariances in both plateaus. Denote their common value by

\[
C_X(k)=\operatorname{Cov}_{\mu_0}(X_0,X_k)
=\operatorname{Cov}_{\mu_1}(X_0,X_k),\qquad k\in\mathbb Z.
\tag{3}
\]

These accepted facts are recorded in [softened-pressure-regularity.md](softened-pressure-regularity.md), equations (2), (5), and (9). The stationary vector has the separate comparison

\[
\frac{C_V(k)}{v^2}\le C_X(k)\le\frac{2C_V(k)}{v^2},
\qquad v=s/q,
\tag{4}
\]

from [segment-vector-bridge.md](segment-vector-bridge.md) and [physical-slice-response.md](physical-slice-response.md). No spectral measure for a junction correlation is substituted into (4).

## A finite relocation identity

Let \(\mathsf t_-F\) translate every spin in a local observable \(F\) down one longitudinal row; in particular \(\mathsf t_-X_n=X_{n-1}\). Moving the sharp junction from after row zero to after row one changes the coupling on \(e(1)\) from \(+\beta\) to \(-\beta\). Its canonical relative pressure is zero. The already proved [relocation density](junction-relocation.md#exact-isolated-relocation) therefore gives

\[
\boxed{
\mu_J(e^{-2\beta X_1}F)=\mu_J(\mathsf t_-F)
}
\tag{5}
\]

for every bounded local \(F\). Both sides are expectations in specified canonical Gibbs states, related by one bounded finite insertion. There is no infinite-width Perron-vector assumption.

At \(F=1\), (5) and \(e^{-2\beta X_1}=c-sX_1\) give \(\mu_J(X_1)=\tanh\beta\). Subtracting the mean term in (5) proves the exact response identity

\[
\boxed{
s\,\operatorname{Cov}_{\mu_J}(X_1,F)
=\mu_J(F)-\mu_J(\mathsf t_-F).
}
\tag{6}
\]

This is a discrete identity for the full finite-strength translation. It is not obtained by replacing a lattice translation by an infinitesimal continuum generator.

For an integer \(h\ge1\), the complete finite relocation formula is likewise

\[
\mu_J\!\left(e^{-2\beta\sum_{z=1}^hX_z}F\right)
=\mu_J(\mathsf t_-^hF).
\tag{7}
\]

Only finitely many bonds occur in each insertion. In particular its partition ratio is one, but its tilted law need not be close to the unshifted junction law.

## Profile and positive susceptibility

Set

\[
m_n=\mu_J(X_n),\qquad
K_j=\operatorname{Cov}_{\mu_J}(X_1,X_{1+j}),\qquad j\in\mathbb Z.
\tag{8}
\]

Equation (6) gives

\[
\boxed{
sK_j=m_{1+j}-m_j.
}
\tag{9}
\]

The physical energy process \((X_n)_{n\in\mathbb Z}\) is associated in this nonstationary junction. Indeed, fold through \(y=1/2\). Both open half-spaces are ferromagnetic, and every signed or changed bond is a crossing rung. The row \(X_n\) is an allocation variable \(\sigma\tau\). The [allocation lattice condition](replica-localization.md#allocation-law) permits arbitrary signed rung fields, and its [inhomogeneous-row application](../msg/softened-energy-fluctuation.md#exact-fold-and-association) permits an arbitrary deterministic choice of the softened row parameters. Here the selected rung equals \(-\beta\) for \(n\le0\) and \(+\beta\) for \(n\ge1\). Finite free-fold association passes to the canonical junction by local convergence. Thus

\[
K_j\ge0,
\qquad m_{n+1}\ge m_n.
\tag{10}
\]

Moving a fixed observation far to the left or right makes the locally observed coupling field converge to its respective plateau. Canonical local uniqueness therefore gives

\[
\lim_{n\to-\infty}m_n=-a,
\qquad
\lim_{n\to+\infty}m_n=a.
\tag{11}
\]

There is also an exact reflection. Reflect \(x\mapsto2-x\) and \(z\mapsto1-z\), and reverse all spins in the half-space \(y\ge1\). This preserves the junction specification and sends \(X_n\) to \(-X_{1-n}\). Consequently

\[
m_n=-m_{1-n},\qquad
m_0=-\tanh\beta,
\qquad K_j=K_{-j}.
\tag{12}
\]

Telescoping (9), using (10)–(12), gives the explicit sum rules

\[
\boxed{
K_0=\operatorname{sech}^2\beta,
\qquad
\sum_{j\in\mathbb Z}K_j=\frac{2a}{s},
\qquad
\sum_{j=1}^\infty K_j=\frac{1-q}{s^2}>0.
}
\tag{13}
\]

The last equality follows from \(s\tanh\beta=c-1\) and \(sa=c-q\). It determines the entire off-contact susceptibility of this actual junction response from the elementary bulge ratio \(q\).

The accepted signed energy comparison applies also to this inhomogeneous canonical field. For \(j\ne0\), the two bond endpoint pairings are separated by at least \(|j|\), hence

\[
0\le K_j\le\frac{2K_{\rm IR}^2}{j^2}.
\tag{14}
\]

Together with (9) and (11), this gives, for integers \(n\ge1\),

\[
\boxed{
a-m_n=s\sum_{j=n}^\infty K_j,
\qquad
0\le a-m_n\le2sK_{\rm IR}^2\sum_{j=n}^\infty j^{-2}.
}
\tag{15}
\]

In particular the profile approaches its plateau at order \(O(n^{-1})\), with the analogous left tail by reflection. For \(n=1\), the exact deficit is \((1-q)/s\).

The sequence

\[
\pi_J(j)=\frac{sK_j}{2a}
\tag{16}
\]

is an even probability mass function on the longitudinal integers. It has contact mass \((c-1)/(c-q)\), off-contact mass \((1-q)/(c-q)\), and finite absolute moments of every order below one by (14). This is a response probability on positions. No positive transfer spectral measure, stationarity of the junction, or complete monotonicity of \(K_j\) is asserted.

For a finitely supported real weight \(w\), discrete summation by parts gives the exact weighted version

\[
s\sum_jw_jK_j
=\sum_n(w_{n-1}-w_n)m_n.
\tag{17}
\]

For an arbitrary bounded local \(F\), write \(F_n\) for its longitudinal translates. Summing (6) over \(n\) in a finite interval gives a boundary difference of the two endpoint expectations. Its symmetric partial-sum limit is

\[
\lim_{N\to\infty}
s\sum_{n=-N}^{N}\operatorname{Cov}_{\mu_J}(X_1,F_n)
=\mu_1(F)-\mu_0(F).
\tag{18}
\]

This last statement is a telescoping limit; absolute convergence for every arbitrary \(F\) is not being claimed. In the bond-energy case above, association and (14) give absolute convergence.

## Exact column transport

Let \(\varrho_h\) be the law of the entire physical energy column \((X_n)_{n\in\mathbb Z}\) in the junction relocated by \(h\) rows. Equip \(\{\pm1\}^{\mathbb Z}\) with the extended Hamming cost

\[
d_{\rm Ham}(x,y)=\sum_{n\in\mathbb Z}\mathbf1_{\{x_n\ne y_n\}}.
\]

For \(h\ge1\), relocating the junction lowers its rung couplings on rows \(1,\ldots,h\). Allocation comparison therefore gives \(\varrho_h\preceq\varrho_0\). The finite-coordinate monotone couplings extend to a coupling of the full column by compactness: the set of couplings with these fixed marginals is compact, and imposing coordinatewise order on increasing finite sets gives nested nonempty closed subsets. Under such a coupling, every disagreement has a fixed orientation. Consequently Tonelli and (9) give

\[
\begin{aligned}
\mathbb E d_{\rm Ham}(X,Y)
&=\frac12\sum_{n\in\mathbb Z}(m_n-m_{n-h})\\
&=\frac{sh}{2}\sum_{j\in\mathbb Z}K_j
=ah.
\end{aligned}
\]

Every coupling has mismatch probability at coordinate \(n\) at least half the difference of the two coordinate means. Thus the same sum is a lower bound for every coupling. Reversing the order handles negative \(h\), and proves the exact optimal transport cost

\[
\boxed{
W_{1,\rm Ham}(\varrho_0,\varrho_h)=a|h|.
}
\tag{18a}
\]

In particular an optimal monotone coupling has finitely many column disagreements almost surely. For a one-row relocation, its expected number of disagreements outside the changed row itself is also exact:

\[
\boxed{
\mathbb E\sum_{n\ne1}\mathbf1_{\{X_n\ne Y_n\}}
=a-\tanh\beta=\frac{1-q}{s}>0.
}
\tag{18b}
\]

These are transport statements for the energy/allocation column, not for the entire physical spin slice or all three-dimensional spins. They require no entire-plane overlap and assert no pathwise coboundary for the stationary vector.

## Connected multipoint identity

The finite-strength identity also determines all connected corrections; simply differentiating a translated covariance without these corrections would be incorrect. For bounded local \(F_1,\ldots,F_r\), define, near the origin,

\[
L(\boldsymbol t)=\log\mu_J e^{\sum_a t_aF_a},
\qquad
L_-(\boldsymbol t)=\log\mu_J e^{\sum_a t_a\mathsf t_-F_a}.
\]

Apply (5) to the exponential and divide by its expectation. If \(\mu_{J,\boldsymbol t}\) denotes the corresponding bounded finite-source tilt, then

\[
\boxed{
\mu_{J,\boldsymbol t}(X_1)-\mu_J(X_1)
=\frac{1-e^{L_-(\boldsymbol t)-L(\boldsymbol t)}}s.
}
\tag{19}
\]

Differentiating the finite expression yields, for every \(r\ge1\),

\[
\boxed{
\kappa_J(X_1,F_1,\ldots,F_r)
=-\frac1s\sum_{\mathcal P}
\prod_{B\in\mathcal P}
\left[
\kappa_J(\mathsf t_-F_a:a\in B)
-\kappa_J(F_a:a\in B)
\right],
}
\tag{20}
\]

where the sum is over set partitions of \(\{1,\ldots,r\}\); singleton cumulants mean expectations. This follows from the finite derivative formula for an exponential, and uses no infinite pressure differentiation.

For \(r=2\), set

\[
C_J(n,m)=\operatorname{Cov}_{\mu_J}(X_n,X_m),
\qquad
T_J(n,m)=\kappa_J(X_1,X_n,X_m).
\]

Since (6) makes each singleton difference \(-sK_{n-1}\), (20) becomes

\[
\boxed{
C_J(n,m)-C_J(n-1,m-1)
=sT_J(n,m)+s^2K_{n-1}K_{m-1}.
}
\tag{21}
\]

The quadratic product is essential. Equation (21) is a connected finite-translation identity, not a statement that the third cumulant alone is a discrete derivative of the covariance.

## An exact diagonal third-response sum

The established [signed third-response theorem](signed-spatial-third-response.md) and its [logarithmic refinement](logarithmic-third-response.md) apply to the actual junction, including its saturated couplings and nonstationary row. In particular,

\[
\sum_{n,m\in\mathbb Z}|T_J(n,m)|<\infty.
\tag{22}
\]

No new fourth-cumulant summability is assumed. Fix an integer lag \(k\), put \((n,m)=(r,r+k)\) in (21), and sum over \(-M\le r\le N\). The left side telescopes. Local convergence far from the junction gives

\[
\lim_{N\to\infty}C_J(N,N+k)=C_X(k),
\qquad
\lim_{M\to\infty}C_J(-M-1,-M-1+k)=C_X(k).
\]

The third sum is absolutely convergent by (22), and the product sum by (13). Hence

\[
\boxed{
\sum_{r\in\mathbb Z}T_J(r,r+k)
=-s\sum_{j\in\mathbb Z}K_jK_{j+k}\le0,
\qquad k\in\mathbb Z.
}
\tag{23}
\]

This sign concerns the diagonal sum, not every pointwise third cumulant. Summing over all lags is legitimate by (22) and the nonnegative summable product. The result is the explicit anchored third susceptibility

\[
\boxed{
\sum_{n,m\in\mathbb Z}\kappa_J(X_1,X_n,X_m)
=-s\left(\sum_jK_j\right)^2
=-\frac{4a^2}{s}.
}
\tag{24}
\]

There is also a signed decay estimate for the diagonal sum. If \(k\ne0\), at least one of \(|j|,|j+k|\) is at least \(|k|/2\). Split the sum in (23) according to that alternative and use (14) on the distant factor and (13) on the other factor. This gives

\[
\left|\sum_rT_J(r,r+k)\right|
\le\frac{16sK_{\rm IR}^2}{k^2}\sum_jK_j
=\frac{32aK_{\rm IR}^2}{k^2}.
\tag{25}
\]

An absolute diagonal sum is not bounded by (25); the connected cancellation in (23) is retained.

## A convergent native-energy bridge

The same identity supplies a direct formula for the original stationary energy channel. Fix \(k\ge0\), and sum (21) at \((n,m)=(r,r+k)\) over \(2\le r\le N\). The covariance at the lower endpoint is \(C_J(1,1+k)=K_k\). Sending \(N\to\infty\) gives

\[
\boxed{
C_X(k)
=K_k
+s\sum_{r=2}^\infty\kappa_J(X_1,X_r,X_{r+k})
+s^2\sum_{j=1}^\infty K_jK_{j+k}.
}
\tag{26}
\]

Both series converge absolutely: the first by the anchored third-response bound (22), the second by the positive susceptibility sum (13). Thus (26) expresses an actual straight-line covariance through bounded local observables in an actual canonical junction state. It does not divide by a limiting Perron overlap and does not replace a translated amplitude by one.

The third-response contribution in (26) has no sign supplied by (23), because only one half of the diagonal is summed. Its full diagonal has the exact value (23), but this does not identify either half separately. The current estimates give neither \(k^2K_k\to0\) nor the little-o control of the half-diagonal third sum needed to deduce \(k^2C_X(k)\to0\). Absolute summability of that double third tensor alone does not supply such a rate along moving diagonals.

Through (4), a little-o inverse-square bound for \(C_X\) would be equivalent to the corresponding native-vector bound. Equation (26) makes a new actual junction response available for that question, while preserving the missing estimate. It gives no equality between the stationary vector spectrum and the dressed second difference of the shifted-segment partition ratio.

The [conditional junction continuation](junction-conditional-response.md) absorbs the quadratic correction into a difference of actual conditional covariances and relates the weighted finite-cylinder junction moment to an overlap derivative. A cube with critical face couplings and a weakened Ising cylinder obstruct general covariance-ordering and positive-moment shortcuts. Neither obstruction determines the critical half-diagonal term.

## Scope and review

The new statements are the exact local identity (6), the profile and susceptibility formulas (9)–(18), the full-column transport identities (18a)–(18b), the finite connected hierarchy (20), the diagonal third-response factorization (23)–(25), and the convergent stationary-energy formula (26). The physical junction, zero-pressure relocation density, canonical uniqueness, allocation association, signed covariance comparison, and absolute third-row summability are established inputs. No old numerical calculation or transfer proof is rerun.

All original coupling fields and the elementary normalization \(q\) are retained. The response probability (16) is not a spectral measure. No positive infinite-plane overlap, infinite-dimensional Perron vector, finite native-vector second inverse-gap moment, unique noncontact limit, or nonzero continuum displacement amplitude is claimed.

The [message proof](../msg/junction-ward-response.md) received an [independent actual-file review](../msg/junction-ward-response-review.md) that passed all equations (1)–(26), including the final transport formulas (18a)–(18b), with no mathematical correction required. The review independently reconstructed the new deductions while treating the previously established inputs as accepted results. This canonical promotion retains that complete proof with relative links adjusted. Its [separate canonical review](../msg/junction-ward-response-review.md#canonical-promotion-review) passed the complete saved theorem and the two pointers from the relocation and segment-vector notes.

The subsequent [junction information theorem](junction-information-limit.md) uses the same finite relocation density to identify both directed entropy rates and the affinity pressure. Its actual Hellinger midpoint block has a lattice local central limit, yielding the parity-dependent overlap factor relative to the exact affinity. The affinity retains its logarithmic boundary correction; no individual kink normalization or native-vector tail is inferred.
