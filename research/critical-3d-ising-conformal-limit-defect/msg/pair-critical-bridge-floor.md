# A polynomial critical support-bridge floor

Research date: 2026-10-08. Baseline: `3868ff8`. This note proves a polynomial lower bound at the original critical endpoint, in the original source-excluding thick collar and with the original source weights. The proof combines a reflected spin-difference inequality with a three-segment coordinate path. Its auxiliary reflected points are used only to estimate homogeneous critical correlations; they are not new physical sources, probes, or cooled edges.

The resulting powers are deliberately weak. The ordinary-leg sum and its actual current support-bridge interpretation are at least \(cR^{-8}\); the existing charged-leg response theorem then gives \(\delta_R(0;W_R)\ge cR^{-27}\). These are endpoint lower bounds, rather than deductions from the already known integrated loss. They do not prove a nonzero continuum fourth amplitude or the intended bulk non-Gaussian conclusion.

## Original quantity and input

Retain the four nonnegative nonzero smooth profiles, their pairwise disjoint compact supports \(K_i\), and all the geometry from [the original thermal collar](../work/fourth-monotone-response.md#fixed-source-excluding-geometry). In particular \(P\) is the already chosen finite union of closed axis-parallel cubes, \(K_1\subset\operatorname{int}P\), and \(P\) misses the other three supports. Every support has sup-norm distance at least \(10\eta\) from \(\partial P\), and

\[
\Omega=\{x:\operatorname{dist}_\infty(x,\partial P)<3\eta\},
\qquad
W_R=\{e:\operatorname{mid}(e)/R\in\Omega\}.
\tag{1}
\]

No thin-neighborhood condition on \(P\), convexity of \(P\), or source alignment is assumed. Let \(S_{i,R}\) be the original lattice source support and \(\rho_{i,R}\) its original normalized nonnegative weight. Each \(\rho_{i,R}\) has total mass one for all sufficiently large \(R\). Write \(G(x,y)=G_c(x-y)\) for the actual homogeneous critical two-point function. The accepted [critical pointwise envelopes](../work/collective-response-transfer.md#critical-quantitative-consequence) are

\[
\frac{c_0}{(1+\|x-y\|_\infty)^2}
\le G(x,y)
\le\frac{C_0}{1+\|x-y\|_\infty}.
\tag{2}
\]

The lower bound in (2) is used only in this homogeneous infinite-volume critical state. No lower bound near the boundary of an arbitrary finite box is imported. The allocation FKG theorem needed below is the accepted finite theorem in [Spatial folding, equations (6)--(7)](../work/replica-localization.md#allocation-law).

For an original pair \(a\in S_{1,R}\), \(b\in S_{j,R}\), \(j\in\{2,3,4\}\), put

\[
\mathcal L_R(a,b)
=\sum_{e\in W_R}\partial_{J_e}\log G_J(a,b)\big|_{J\equiv\beta_c},
\qquad
\Lambda_{R,e}
=\sum_{j=2}^4\sum_{a,b}
\rho_{1,R}(a)\rho_{j,R}(b)
\partial_{J_e}\log G_J(a,b)\big|_{J\equiv\beta_c}.
\tag{3}
\]

Each derivative refers to its actual local physical coupling. GKS makes it nonnegative. The proof will give, uniformly over every original pair,

\[
\boxed{
\mathcal L_R(a,b)\ge cR^{-8},
\qquad
\sum_{e\in W_R}\Lambda_{R,e}\ge cR^{-8}.}
\tag{4}
\]

Constants may depend on the four fixed profiles, the already fixed \(P,\eta\), and the lattice model, but not on \(R\) or on the source labels.

## A multiplicative reflected difference

First fix the coordinate bond reflection
\(\theta(x_1,x_\perp)=(1-x_1,x_\perp)\) and its left half-space \(H_-:=\{x_1\le0\}\). For \(x,y\in H_-\), define

\[
H_\theta(x,y)=G(x,y)-G(x,\theta y).
\tag{5}
\]

All statements in this section hold first in finite free boxes symmetric about \(x_1=1/2\). Fold their spins into two layers indexed by their left half: \(\sigma_x\) is the original left spin and \(\tau_x\) its reflected right spin. Set
\(s_x=(\sigma_x+\tau_x)/2\), \(d_x=(\sigma_x-\tau_x)/2\), and let \(S=\{x:d_x\ne0\}\). The exact folded exponent is

\[
2\beta_c\sum_{xy\in E(H_-)}(s_xs_y+d_xd_y)
+\beta_c\sum_{x:x_1=0}(s_x^2-d_x^2),
\tag{6}
\]

with all sums restricted to the finite half-box. Conditional on \(S\), the nonzero \(d\) spins are the zero-field Ising model on its induced graph with coupling \(2\beta_c\). The complementary \(s\) spins form the other independent conditional Ising model. This doubled coupling is an auxiliary conditional color coupling, not a change in the original physical model.

The exact allocation weight, up to one common factor, is

\[
Z_{H_-[S],2\beta_c}\,
Z_{H_-[S^c],2\beta_c}\,
\exp\{-2\beta_c|S\cap\{x_1=0\}|\}.
\tag{7}
\]

It satisfies the FKG lattice condition by the cited allocation theorem: induced ferromagnetic partition functions are log-supermodular, taking complements preserves that inequality, and the last factor in (7) is log-modular. This is an exact normalized allocation law; no partition ratio has been discarded.

Define

\[
F_{xy}(S)=\mathbf1_{\{x,y\in S\}}
G_{H_-[S],2\beta_c}(x,y),
\qquad T(x,y)=\mathbb E F_{xy}(S)=\mathbb E(d_xd_y).
\tag{8}
\]

The function \(F_{xy}\) is nonnegative and increasing in \(S\), by ferromagnetic domain monotonicity. For every fixed allocation and any \(x,y,z\), conditional Ising GKS gives
\(F_{xy}\ge F_{xz}F_{zy}\). If any relevant label is absent, the right side is zero or the same assertion reduces to the conditional Ising inequality. Repeated labels are also allowed, with an active spin having square one. Allocation FKG therefore gives

\[
T(x,y)\ge\mathbb E[F_{xz}F_{zy}]
\ge T(x,z)T(z,y).
\tag{9}
\]

Reflection symmetry of the two physical halves yields
\(T(x,y)=\tfrac12[G(x,y)-G(x,\theta y)]\). Passing finite symmetric free boxes to the actual critical state, with all labels fixed, proves

\[
\boxed{
H_\theta(x,y)\ge0,
\qquad
H_\theta(x,y)\ge\tfrac12
H_\theta(x,z)H_\theta(z,y).}
\tag{10}
\]

The finite-volume statements involve only bounded local spin moments. Their passage uses the accepted critical free-exhaustion state and its symmetries, and does not require an infinite allocation measure. Translation, coordinate permutation, and coordinate reversal give (10) for every coordinate bond plane.

In particular, reflecting one point across the midpoint plane of a nearest-neighbor step away from a fixed source cannot increase its correlation with that source. Iteration proves coordinatewise monotonicity as the absolute coordinate separations increase. This one-step statement follows from (10) itself; no off-axis spectral convexity is used.

## A polynomial axial decrement

Put \(g_m=G(0,me_1)\), \(m\ge0\), and \(d_m=g_m-g_{m+1}\). The preceding one-step monotonicity gives \(d_m\ge0\).

Reflection positivity also gives axial convexity directly at criticality. For \(m\ge1\), take \(F=\sigma_0-\sigma_{e_1}\) and reflect about the plane \(x_1=(m+2)/2\). Both spins lie strictly on one side. In a symmetric finite free box, reflection positivity gives \(\langle F\theta F\rangle\ge0\). For a site plane this follows by conditioning on the plane spins, after which the two halves are independent reflected copies and the conditional product is a square. For a bond plane, expanding its crossing factors as \(\cosh\beta_c(1+\tanh\beta_c\,\sigma_x\sigma_{\theta x})\) gives a sum of squares with nonnegative coefficients. Fixed-site exhaustion consequently gives

\[
g_m-2g_{m+1}+g_{m+2}\ge0,
\qquad d_m\ge d_{m+1}\quad(m\ge1).
\tag{11}
\]

For \(m\ge1\), set \(N=\lceil2C_0/g_m\rceil\). Equation (2) gives \(N\ge2(m+1)>m\) and \(g_N\le g_m/2\). Since the decrements decrease,

\[
\frac{g_m}{2}
\le\sum_{k=m}^{N-1}d_k
\le(N-m)d_m,
\qquad
\boxed{d_m\ge c_1g_m^2\ge\frac{c}{(m+1)^4}\quad(m\ge1).}
\tag{12}
\]

Indeed \(g_m\le1\), so \(N-m\le(2C_0+1)/g_m\), and one may take \(c_1=[2(2C_0+1)]^{-1}\). The final bound uses (2). The stronger first inequality in (12), measured by the actual axial correlation level, will be used below. It needs neither a critical exponent nor an unproved off-axis convexity statement.

## An off-axis decrement from distant auxiliary points

Fix \(1\le B<\infty\). In the coordinates of (5), let
\(a=(-n,\alpha)\), \(u=(0,\xi)\), and \(v=\theta u=(1,\xi)\), where
\(0\le n\le BR\) and \(\|\alpha-\xi\|_\infty\le BR\). The constant \(B\) will cover all original sources and path vertices. For \(R\ge1\), define the deterministic positive level and then an auxiliary depth by

\[
M_0=\lceil2BR+2\rceil,\qquad D=2M_0-1,\qquad
h=\frac{c_0}{(1+D)^2},
\qquad
M=\min\{m\ge M_0:g_{2m+1}\le h/2\},
\]
\[
z=(-M,\alpha),\qquad w=(-M,\xi).
\tag{13}
\]

The envelopes give \(g_D\ge h\), while \(h\le g_D\le C_0/(2M_0)\). In particular \(\lceil C_0/h\rceil\ge M_0\) and is an eligible depth by the infrared upper bound. Thus the minimum exists, \(M_0\le M\le\lceil C_0/h\rceil\le CR^2\), and \(h\ge cR^{-2}\). If \(M=M_0\), then \(g_{2M-1}=g_D\ge h\); if \(M>M_0\), minimality gives \(g_{2M-1}>h/2\).

For every \(k\in[M-n,M+n]\), and also for \(k=M\), one has \(1\le k\le2M-1\), since \(M\ge2BR+2\) and \(n\le BR\). Monotonicity therefore gives \(g_k\ge h/2\), and (12) gives \(d_k\ge ch^2\). The normal axial differences consequently satisfy

\[
\begin{aligned}
H_\theta(a,z)
&=g_{M-n}-g_{M+n+1}
=\sum_{k=M-n}^{M+n}d_k
\ge c(n+1)h^2,\\
H_\theta(w,u)&=g_M-g_{M+1}\ge ch^2.
\end{aligned}
\tag{14}
\]

For the transverse middle factor, (2) and \(D\ge BR\) give \(G((0,\alpha-\xi))\ge h\). Coordinatewise monotonicity from (10) gives \(G((2M+1,\alpha-\xi))\le g_{2M+1}\). Hence

\[
\begin{aligned}
H_\theta(z,w)
&=G((0,\alpha-\xi))-G((2M+1,\alpha-\xi))\\
&\ge h-g_{2M+1}\ge h/2.
\end{aligned}
\tag{15}
\]

Here \(G(q)\) denotes the homogeneous correlation at displacement \(q\). Only coordinatewise monotonicity is used, not a diagonal reflection inequality. The argument includes \(\alpha=\xi\); no distinctness of the auxiliary labels is needed.

Apply (10) first through \(z\), then through \(w\). Equations (14)--(15), and \(h\ge cR^{-2}\), give the uniform estimate

\[
\boxed{
G(a,u)-G(a,v)=H_\theta(a,u)
\ge\tfrac14H_\theta(a,z)H_\theta(z,w)H_\theta(w,u)
\ge c(n+1)h^5\ge c(n+1)R^{-10}.}
\tag{16}
\]

Every auxiliary point is finite when \(R\) is fixed. The depth \(M\) is selected solely from the homogeneous axial two-point function at the deterministic level \(h\); it does not select or alter a physical source, probe edge, window, or cooling parameter. The folding inequalities are first established in the actual critical state by fixed-point exhaustion; only then are (2) and the choices (13) applied. No uniform finite-box lower correlation estimate or exchange of the growing auxiliary scale with exhaustion is needed.

## The local physical response

For four distinct vertices \(a,b,u,v\), finite-volume switching gives a useful determinant lower bound. Under the normalized current pair with boundaries \(\{a,b,u,v\},\varnothing\), let \(p_1\) and \(p_2\) be the probabilities of the two separate source partitions \(\{a,u\}\mid\{b,v\}\) and \(\{a,v\}\mid\{b,u\}\). A component containing all four sources contributes equally to the two crossed pair products. The switching identities therefore give

\[
\begin{aligned}
\langle\sigma_a\sigma_b\sigma_u\sigma_v\rangle-G(a,b)G(u,v)
&=\langle\sigma_a\sigma_b\sigma_u\sigma_v\rangle(p_1+p_2),\\
G(a,u)G(b,v)-G(a,v)G(b,u)
&=\langle\sigma_a\sigma_b\sigma_u\sigma_v\rangle(p_1-p_2).
\end{aligned}
\tag{17}
\]

All products carry the ordinary vacuum normalization. Thus the covariance in the first line dominates the absolute value of the second line. Both expressions pass through free exhaustion as bounded local moments. Differentiability with respect to the fixed physical edge is the already established normalized finite-edge spin tilt, as in [the current-response identity (CB15)](../work/pair-current-bridge-response.md#original-collar-and-tangent-coordinate). For a physical edge \(e=uv\), the actual limiting local derivative is consequently bounded by

\[
\partial_{J_e}\log G_J(a,b)\big|_{\beta_c}
\ge\frac{|G(a,u)G(b,v)-G(a,v)G(b,u)|}{G(a,b)}.
\tag{18}
\]

The denominator is strictly positive by (2). The current law used to verify (17) is only a finite switching device; it does not replace the physical pair law in (3).

Take a nearest-neighbor coordinate-monotone path from \(a\) to \(b\), moving along coordinate 1, then coordinate 2, then coordinate 3, with the required sign on each leg. For an oriented edge \(u\to v\) on the leg in coordinate \(i\), the source \(a\) lies on the \(u\) side of its midpoint plane and \(b\) lies on the \(v\) side. Let
\(n_e=|u_i-a_i|\). The reflection from (5), after an isometry, exchanges \(u,v\), and (16) applies whenever all points lie in a fixed \(BR\) box.

Coordinatewise monotonicity from (10) gives both
\(G(b,v)\ge G(b,u)\) and \(G(b,v)\ge G(b,a)\): every coordinate separation of \(v\) from \(b\) is no larger than the corresponding separation of \(a\) from \(b\). Hence

\[
\begin{aligned}
G(a,u)G(b,v)-G(a,v)G(b,u)
&=G(b,v)[G(a,u)-G(a,v)]\\
&\quad+G(a,v)[G(b,v)-G(b,u)]\\
&\ge G(a,b)H_\theta(a,u).
\end{aligned}
\]

For any such path edge in the source-excluding window, all four vertices are distinct for large \(R\). Equations (16) and (18) therefore give

\[
\boxed{
\partial_{J_e}\log G_J(a,b)\big|_{\beta_c}
\ge H_\theta(a,u)
\ge c(n_e+1)R^{-10}.}
\tag{19}
\]

The original pair normalization has canceled through the monotonicity comparison. It incurs no additional inverse power of \(R\).

## Crossing the unchanged collar

Use the coordinate path just defined for each original source pair. All its vertices lie in one fixed \(BR\) box, uniformly over the original labels, because each coordinate remains between its endpoint coordinates. Its continuous piecewise-linear interpolation meets \(R\partial P\), since it starts in \(\operatorname{int}(RP)\) and ends outside \(RP\). Choose any first such crossing point \(q\).

Both endpoints have sup-norm distance at least \(10\eta R\) from \(R\partial P\). The path therefore has at least \(10\eta R\) of lattice arclength on each side of \(q\). All edge midpoints within arclength \(\eta R\) of \(q\) have sup-norm distance at most \(\eta R\) from \(q\), and hence lie strictly inside the collar in (1). For all large \(R\), this supplies a set \(\mathcal E(a,b)\) of at least \(c_2R\) distinct path edges contained in \(W_R\).

There are at most three straight coordinate legs. On each leg the depths \(n_e\) are successive distinct integers starting at zero. Consequently any integer depth occurs at most three times on the entire path. If the \(N=|\mathcal E(a,b)|\) selected values of \(n_e+1\) are arranged in increasing order as \(r_1,\ldots,r_N\), then \(r_k\ge k/3\). Therefore

\[
\sum_{e\in\mathcal E(a,b)}(n_e+1)
\ge\frac{N(N+1)}6
\ge c_3R^2.
\tag{20}
\]

This argument applies to the already fixed \(P\), including nonconvex cubical unions and a source support surrounding another. Neither an axis ray exiting \(P\) before reaching a selected source coordinate nor a thinner replacement collar is required.

Sum (19) over \(\mathcal E(a,b)\). GKS makes all the remaining terms of the full window nonnegative. Thus

\[
\mathcal L_R(a,b)
\ge cR^{-10}\sum_{e\in\mathcal E(a,b)}(n_e+1)
\ge cR^{-8}.
\tag{21}
\]

The path and its selected edges may depend on \(a,b\), but (21) bounds the full original window sum separately for every pair, with one uniform constant. Only after this comparison do we average with \(\rho_{1,R}(a)\rho_{j,R}(b)\). The pair weights retain total mass one, and the other source coordinates in the original fourfold mixture retain their own independent sums. Summing the three pair averages proves (4). There is no source selection penalty or correlation reweighting.

## Actual bridge count and charged endpoint

Let \(t_c=\tanh\beta_c\) and \(a_c=t_c/(1-t_c^2)>0\). The accepted [actual current bridge identity, (CB15d) and (CB16)](../work/pair-current-bridge-response.md#actual-current-record-at-fixed-scale) identifies

\[
a_c\mathcal L_R(a,b)
=\mathbb E_{\beta_c}^{ab,\varnothing}N_{W_R}(a,b),
\tag{22}
\]

where the two currents are the actual infinite sourced and independent vacuum currents, each with its original normalizer. The count removes the whole physical support edge, including all its current copies. Applying the already established identity, without repeating its construction, gives

\[
\boxed{
\mathbb E_{\beta_c}^{ab,\varnothing}N_{W_R}(a,b)\ge cR^{-8},
\qquad
\sum_{j=2}^4\sum_{a,b}\rho_{1,R}(a)\rho_{j,R}(b)
\mathbb E_{\beta_c}^{ab,\varnothing}N_{W_R}(a,b)
\ge cR^{-8}.}
\tag{23}
\]

Finally the accepted [critical charged-leg inequality (14)](../work/parity-charged-leg-response.md#critical-spatial-refinement) is
\(\delta_R(0;W_R)\ge cR^{-11}(\sum_{e\in W_R}\Lambda_{R,e})^2\).
Its source law, normalizer, tangent coordinate, and physical window are exactly those in (3). Hence (4) proves

\[
\boxed{\delta_R(0;W_R)\ge cR^{-27}.}
\tag{24}
\]

Equivalently, in the original physical cooling coordinate,
\(\mathcal R_R(0)/Q_R(0)\ge cR^{-27}\), because the tangent conversion factor at criticality is the fixed \(a_c\). The common source normalization is held fixed, so the logarithmic derivative is unchanged by its multiplicative factor.

The prescribed staircase has not entered the proof or been altered. Equations (4), (23), and (24) are new critical-endpoint floors. Their small powers do not locate the previously proved large integrated response at criticality, and do not supply a nonvanishing continuum fourth amplitude, a scaling exponent, or a bulk non-Gaussian limit.

## Development and review

The bulk-bridge lead proposed the switched determinant lower comparison, the axial decrement estimate, and the distant auxiliary-point construction. The compact-contact lane checked the homogeneous reflection signs and axial positivity, identified the failure of an axial-ray argument for the existing arbitrary \(P\), and subsequently reconstructed the complete folded and staircase argument. The collective-response lane, with its far-parity and projection readers, derived the reflected multiplicative inequality from the accepted allocation FKG theorem and checked the distant-point estimate. The research lead independently reconstructed that folded mechanism and proposed using \(G(b,v)\ge G(a,b)\) to retain the exact source normalization, and retaining the full normal-depth factor. The bulk-bridge lead supplied the depth-multiplicity summation (20). The research lead subsequently proposed the stronger decrement bound in (12) and the minimal-depth selection in (13); the bulk-bridge lead reconstructed that improvement and chose the deterministic envelope level \(h\), which removes any need for a diagonal reflection comparison. The compact-contact lane also reconstructed the complete upgraded decrement, anchor, and exponent calculation. These are all development contributions.

The allocation FKG theorem, critical propagator envelopes, actual current-law bridge identity, and charged-leg inequality are credited inputs. The new content is their reflected-difference application and the resulting polynomial floor in the unchanged original collar. The complete saved proof passed the [fresh nonparticipating review](pair-critical-bridge-floor-review.md), covering the original full manuscript and the final strengthened decrement and auxiliary-depth argument. The research lead and bulk-bridge lead also read the complete source and written review as development-side checks. The [canonical manuscript](../work/pair-critical-bridge-floor.md) retains all 24 tagged equations and their full proofs. The original reviewer's append-only [canonical transfer audit](pair-critical-bridge-floor-review.md#canonical-transfer-audit) records complete correspondence, the three scoped pointers, and the prior current note's introductory qualification. Only this review-status footer changed after the proof-review freeze. No shared navigation, source profile, thermal window, staircase, or commit is changed.
