# A volume gain for the original critical endpoint bridge

Research date: 2026-10-09. Unit: Ising 3.3.6. This note retains the specified nearest-neighbor critical free-exhaustion Ising state on \(\mathbb Z^3\), the four original nonnegative smooth source profiles, and the unchanged source-excluding collar from the frozen Defect unit. It proves a stronger original-average support-bridge floor. It does not prove a nonzero continuum fourth amplitude or any of the other missing assertions in [the full problem](../input/problem.md).

## Result

Let \(f_i\in C_c^\infty(\mathbb R^3)\), \(i=1,2,3,4\), be the four nonzero nonnegative profiles with pairwise disjoint compact supports \(K_i\). Keep the frozen finite cubical union \(P\), \(K_1\subset\operatorname{int}P\), with \(P\cap K_j=\varnothing\) for \(j>1\). Keep the same \(\eta>0\) such that every support has sup-norm distance at least \(10\eta\) from \(\partial P\). At lattice scale \(R\), define

\[
\rho_{i,R}(x)=\frac{f_i(x/R)}{\sum_y f_i(y/R)},\qquad
W_R=\{e:\operatorname{dist}_\infty(\operatorname{mid}(e)/R,\partial P)<3\eta\}.
\tag{E1}
\]

Every source weight in (E1) is the original weight. For the actual homogeneous critical propagator \(G\), put

\[
\ell_e(a,b)=\partial_{J_e}\log G_J(a,b)\big|_{J\equiv\beta_c},\quad
L_R(a,b)=\sum_{e\in W_R}\ell_e(a,b),\quad
\Lambda_{R,e}=\sum_{j=2}^4\sum_{a,b}\rho_{1,R}(a)\rho_{j,R}(b)\ell_e(a,b).
\tag{E2}
\]

There are deterministic subcubes \(A\subset\{f_1>0\}\) and \(B\subset\{f_2>0\}\), constants \(c,R_0>0\), and an orientation of each coordinate such that, for every \(R\ge R_0\),

\[
\inf_{a\in RA\cap\mathbb Z^3,\ b\in RB\cap\mathbb Z^3} L_R(a,b)\ge cR^{-6}.
\tag{E3}
\]

Both subcubes have a uniformly positive amount of their original source weight. Consequently

\[
\boxed{\sum_{e\in W_R}\Lambda_{R,e}\ge cR^{-6}.}
\tag{E4}
\]

Writing \(t_c=\tanh\beta_c\), \(a_c=t_c/(1-t_c^2)\), the original sourced-current plus independent-vacuum-current bridge count has the unchanged normalization and obeys

\[
\boxed{
\sum_{j=2}^4\sum_{a,b}\rho_{1,R}(a)\rho_{j,R}(b)
\mathbb E_{\beta_c}^{ab,\varnothing}N_{W_R}(a,b)
=a_c\sum_{e\in W_R}\Lambda_{R,e}\ge cR^{-6}.}
\tag{E5}
\]

For the original fourth-deficit tangent response, the frozen charged-leg inequality then gives

\[
\boxed{\delta_R(0;W_R)\ge cR^{-23}.}
\tag{E6}
\]

Thus the unchanged original-average floor improves from \(R^{-8}\) to \(R^{-6}\), and its resulting fourth-deficit logarithmic-response floor improves from \(R^{-27}\) to \(R^{-23}\). The old pointwise \(R^{-8}\) theorem still applies to every source pair, including degenerate coordinate separations. The stronger pointwise assertion (E3) is only claimed for the explicitly retained positive-weight subcubes; no stronger every-pair assertion is made.

## Credited input

All Defect references in this note are read at the frozen commit [`11f4cb071a9f4fc96087f31676fd34b64c152979`](https://github.com/TheorySwampland/ising-model/commit/11f4cb071a9f4fc96087f31676fd34b64c152979), not at a moving branch.

* The [critical bridge manuscript](https://github.com/TheorySwampland/ising-model/blob/11f4cb071a9f4fc96087f31676fd34b64c152979/research/critical-3d-ising-conformal-limit-defect/work/pair-critical-bridge-floor.md), blob `27831e4f225bf9ef818a48026658536010b67407`, proves the reflected-difference comparison in equations (10) and (16), the switched determinant comparison (18), and the old path bound (19). Its full proof was read. The strengthened result below reuses the same single-edge estimate and changes how much of the existing collar is used.
* The [charged-leg manuscript](https://github.com/TheorySwampland/ising-model/blob/11f4cb071a9f4fc96087f31676fd34b64c152979/research/critical-3d-ising-conformal-limit-defect/work/parity-charged-leg-response.md), blob `457e8be0a06df6f885b2c639c19951074f8b6889`, proves its equation (14): \(\delta_R(0;W_R)\ge cR^{-11}(\sum_e\Lambda_{R,e})^2\). The full three-trial, source-mixture, norm, and tangent-normalization derivation was read.
* The [actual current-bridge manuscript](https://github.com/TheorySwampland/ising-model/blob/11f4cb071a9f4fc96087f31676fd34b64c152979/research/critical-3d-ising-conformal-limit-defect/work/pair-current-bridge-response.md), blob `684d6bcf1dae29bc875e1c4fd366c3e17854ad67`, supplies \(\mathbb E^{ab,\varnothing}N_W=a_cL_R(a,b)\). The bridge means deletion of the whole physical support edge, including every current copy. Positive even vacuum multiplicities remain present.
* The [allocation manuscript](https://github.com/TheorySwampland/ising-model/blob/11f4cb071a9f4fc96087f31676fd34b64c152979/research/critical-3d-ising-conformal-limit-defect/work/replica-localization.md), blob `b49d7ef20eef11a42eb84717902d1e3ca7863714`, equations (6)–(7), was read at the point needed to check the FKG input to the reflected difference. Its finite conditional color coupling \(2\beta_c\) is auxiliary, while all physical derivatives here are at \(\beta_c\).
* The critical envelopes \(c/(1+\|x\|_\infty)^2\le G(x)\le C/(1+\|x\|_\infty)\) are the homogeneous infinite-volume statements sourced in [the collective-response manuscript](https://github.com/TheorySwampland/ising-model/blob/11f4cb071a9f4fc96087f31676fd34b64c152979/research/critical-3d-ising-conformal-limit-defect/work/collective-response-transfer.md), blob `f6de60cf919603ecba5d9536c538a88cbf82f4fc`. Their original formulas (1.6)–(1.7) and state prescription were checked in [Duminil-Copin–Panis, arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2). They are never inserted as uniform lower bounds in arbitrary finite boxes.

The new proofs are the ordered-box extension and the volume geometry below. The credited infinite-current construction is used as an interface; it has not been relabeled as a new independent verification in this note.

## Ordered-box response

After a lattice coordinate reversal if needed, suppose \(a\le b\) coordinatewise. Let \(e=(u,v)\), with \(v=u+e_i\), be any physical edge whose endpoints are in the coordinate box \([a,b]\). All coordinates remain in a fixed bounded physical box after dividing by \(R\).

The reflection across the midpoint plane of \(e\) puts \(a\) on the \(u\) side and \(b\) on the \(v\) side. Coordinatewise propagator monotonicity and the frozen off-axis reflected estimate give

\[
G(b,v)\ge G(b,u),\qquad G(b,v)\ge G(b,a),
\]

\[
G(a,u)-G(a,v)\ge c(n_e+1)R^{-10},\qquad n_e=u_i-a_i.
\tag{E7}
\]

The bound does not require \(e\) to belong to one preselected three-segment path. The proof of the frozen off-axis estimate already covers all such coordinates. Its path restriction was used only for the later summation.

The switched four-spin determinant therefore has sign and lower bound

\[
\begin{aligned}
G(a,u)G(b,v)-G(a,v)G(b,u)
&=G(b,v)[G(a,u)-G(a,v)]\\
&\quad+G(a,v)[G(b,v)-G(b,u)]\\
&\ge G(a,b)[G(a,u)-G(a,v)].
\end{aligned}
\]

The local physical covariance dominates the absolute determinant, so the original pair normalization cancels exactly and

\[
\boxed{\ell_e(a,b)\ge c(n_e+1)R^{-10}}
\tag{E8}
\]

for every such edge in the source-excluding collar. All four labels \(a,b,u,v\) are distinct there for sufficiently large \(R\).

## Positive-weight source box

Choose \(a_0\) in the open nonempty set \(\{f_1>0\}\). The open nonempty set \(\{f_2>0\}\) cannot be covered by the union of the three coordinate hyperplanes \(\{x_i=(a_0)_i\}\). Choose \(b_0\) outside that union. Small closed axis-parallel cubes \(A\) and \(B\), centered at these two points, lie in their respective positive sets and satisfy

\[
\inf_A f_1>0,\qquad\inf_B f_2>0,\qquad
|b_i-a_i|\ge\varepsilon>0\quad(a\in A,b\in B,i=1,2,3).
\tag{E9}
\]

Shrink them until the sign of each coordinate difference is constant. Reversing the corresponding coordinates makes all three differences positive. This is a symmetry of the physical lattice and maps \(P\), the existing collar, and the original weights with it. It introduces no new model or window.

The original source weights satisfy

\[
\sum_{a\in RA\cap\mathbb Z^3}\rho_{1,R}(a)\longrightarrow
\frac{\int_A f_1}{\int f_1}>0,
\qquad
\sum_{b\in RB\cap\mathbb Z^3}\rho_{2,R}(b)\longrightarrow
\frac{\int_B f_2}{\int f_2}>0.
\tag{E10}
\]

The deterministic subbox choice will only omit nonnegative summands. Neither source variable is conditioned under a different normalizer, and no compensating source-probability factor is hidden.

## Volume inside the unchanged collar

Fix \(a\in RA\cap\mathbb Z^3\), \(b\in RB\cap\mathbb Z^3\). Let \(L\) be a fixed upper bound on \(\|b-a\|_\infty/R\) over these cubes. The straight segment

\[
z(t)=a+t(b-a),\qquad 0\le t\le1,
\]

starts inside \(RP\) and ends outside \(RP\), so it has a point \(q=z(t_*)\in R\partial P\). This topological fact does not require convexity of \(P\). The source-boundary distance gives

\[
t_*\ge\frac{10\eta}{L},\qquad
1-t_*\ge\frac{10\eta}{L}.
\]

By (E9), every coordinate of \(q\) is consequently at least \(\varepsilon(10\eta/L)R\) from the corresponding face of the ordered source box \([a,b]\).

Set \(\gamma=10\varepsilon\eta/L>0\), and choose a fixed \(r>0\) with \(r<\min\{\eta,\gamma/4\}\). The ordinary cube

\[
Q_R(q)=q+[-rR,rR]^3
\]

has three useful properties for all large \(R\):

* Every edge with both endpoints in \(Q_R(q)\) lies in the already fixed collar \(W_R\), since its midpoint has sup-norm distance at most \(rR<\eta R\) from the boundary point \(q\).
* Both endpoints lie in \([a,b]\). For each positively oriented coordinate edge in this cube, \(n_e+1\ge(\gamma/2)R\).
* Even one orientation contributes at least \(c_rR^3\) distinct physical edges. This follows by taking a slightly smaller concentric cube of lattice initial vertices; no path counting or multiplicity assignment is involved.

Applying (E8) to this one orientation yields

\[
L_R(a,b)\ge
\sum_{e\subset Q_R(q),\ e\parallel e_1}\ell_e(a,b)
\ge c R^3\cdot R\cdot R^{-10}=cR^{-6}.
\tag{E11}
\]

GKS makes every omitted edge response nonnegative. The constants are uniform over the original source labels in \(RA\times RB\). The point \(q\) and the retained cube may depend on the pair; (E11) is a bound on the full unchanged window sum for each pair. Averaging only afterward and using (E10) proves (E4). The other original source sums have total weight one, and the other two leg responses are nonnegative.

## Fourth-deficit normalization

For \(M_{i,R}=\sum_x f_i(x/R)\sigma_x\), set

\[
A_R=\prod_{i=1}^4\sum_xf_i(x/R),\qquad
D_R(J)=-\operatorname{cum}_J(M_{1,R},M_{2,R},M_{3,R},M_{4,R}),\qquad
\bar c_R(J)=\frac{D_R(J)}{2A_R}.
\]

These are the frozen original quantities. The physical cooling is \(J_e(s)=\beta_c-s\mathbf1_{W_R}(e)\), and

\[
u(s)=\log\frac{\tanh\beta_c}{\tanh(\beta_c-s)},\qquad
\delta_R(u;W_R)=-\partial_u\log\bar c_R(J(s(u))).
\]

The conversion \(-\partial_uJ_e=a_c\) at \(s=0\) is constant in \(R\). The charged-leg bound retains the vacuum normalizer and every independent source weight:

\[
\delta_R(0;W_R)\ge cR^{-8}\sum_{e\in W_R}\Lambda_{R,e}^2
\ge cR^{-11}\left(\sum_{e\in W_R}\Lambda_{R,e}\right)^2.
\tag{E12}
\]

Inserting (E4) proves (E6). No source mass is changed when taking any derivative.

At the conjectured field normalization \(a=R^{-1}\), the four-test connected moment is \(c^4R^{-12+4\Delta_\sigma}D_R\), equivalently a fixed asymptotic multiple of \(R^{4\Delta_\sigma}\bar c_R\). Neither (E6) nor a stronger logarithmic-response floor alone bounds this absolute quantity from below: every logarithmic derivative and every cooling ratio is unchanged upon multiplication of \(D_R(\cdot)\) by a positive scale-dependent constant. The proved source-star lower bound remains the stronger presently available absolute lower certificate. The present gain concerns where and how much original critical response is available for a future amplitude bridge.

## Actual-level refinement

The proof can retain the correlation level used by the reflected construction instead of immediately inserting its inverse-square envelope. Choose its fixed geometry constant \(B_0\) large enough for all source and retained edge coordinates. With \(M_0=\lceil2B_0R+2\rceil\) and \(D=2M_0-1\), define

\[
h_R=\min\left\{g_D,\ \min_{\|\xi\|_\infty\le B_0R}G(0,\xi_1,\xi_2)\right\},\qquad g_m=G(me_1).
\tag{E13}
\]

This is a deterministic minimum of actual homogeneous correlations. It satisfies \(cR^{-2}\le h_R\le CR^{-1}\). The frozen minimal-depth argument, with \(M=\min\{m\ge M_0:g_{2m+1}\le h_R/2\}\), applies without change: \(g_D\ge h_R\), every required transverse correlation is at least \(h_R\), and \(M\le C/h_R\). The single-edge bound becomes \(\ell_e(a,b)\ge c(n_e+1)h_R^5\). Consequently

\[
\boxed{\sum_{e\in W_R}\Lambda_{R,e}\ge cR^4h_R^5.}
\tag{E14}
\]

This refinement avoids an unproved off-axis spectral positivity or pointwise \(R^{-3/2}\) input. It still loses five factors of the correlation level in the reflected gluing; that remains a serious analytic bottleneck.

## Limit order

At fixed \(R\), fixed original labels, and fixed probe edge, the finite free-box reflection, GKS, and switched determinant inequalities pass to the specified critical state through bounded local moments. Local physical derivatives are represented by bounded finite-edge spin tilts. Only then are the deterministic auxiliary depth, the pair-dependent cube, the finite source sums, and the finite collar sum used. Finally \(R\to\infty\). The number of auxiliary points may grow with \(R\), but no growing-depth lower bound is inserted before free exhaustion. The current identity is the credited actual infinite-current identity at each fixed \(R\); no new infinite current law is posited.

## An axial obstruction

The desired uniform relative decrement \(g_n-g_{n+1}\ge cg_n/n\) does not follow from the axial spectral and envelope inputs alone. An explicit normalized sequence demonstrates the limitation. Let

\[
M_k=2^{3^k}\quad(k\ge1),\qquad
Z=1+\sum_{k\ge1}M_k^{-1},\qquad
g_n=\frac{(n+1)^{-2}+\sum_{k\ge1}M_k^{-1}e^{-n/M_k}}{Z}.
\tag{E15}
\]

It has the positive moment representation \(g_n=\int_0^1\lambda^n\,d\mu(\lambda)\), where

\[
d\mu(\lambda)=\frac{(-\log\lambda)\,d\lambda+
\sum_{k\ge1}M_k^{-1}\delta_{e^{-1/M_k}}(d\lambda)}{Z}.
\]

Thus \(g_0=1\), every Hankel reflection form is positive semidefinite, the sequence is completely monotone, \(g_{n+m}\ge g_ng_m\) by positive association of powers of one variable, and \(\mu(\{1\})=0\). In particular its positive decrements decrease.

The base term gives \(g_n\ge Z^{-1}(n+1)^{-2}\). To bound the atom sum for \(n\ge1\), split at \(M_k\le n\). On that part \(e^{-n/M_k}\le(M_k/n)^2\), and \(\sum_{M_k\le n}M_k\le2n\), so its contribution is at most \(2/n\). On the remaining part \(\sum_{M_k>n}M_k^{-1}\le2/n\). Together with the base term this proves \(g_n\le C/(n+1)\).

Set \(n_k=M_k^{2/3}\), an integer. The current atom dominates \(g_{n_k}\). All earlier atoms are bounded by a constant times \(e^{-M_k^{1/3}}\); all later atoms have total mass \(O(M_k^{-3})\); the base term is \(O(M_k^{-4/3})\). Hence

\[
g_{n_k}\sim \frac{1}{Z M_k}.
\]

For the decrement \(d_n=g_n-g_{n+1}\), the base contributes \(2M_k^{-2}(1+o(1))/Z\), the current atom contributes \(M_k^{-2}(1+o(1))/Z\), and the earlier and later atoms contribute \(o(M_k^{-2})\). Consequently

\[
\boxed{d_{n_k}\sim\frac{3}{Z M_k^2},\qquad
\frac{d_{n_k}}{g_{n_k}^2}\longrightarrow3Z,\qquad
\frac{n_kd_{n_k}}{g_{n_k}}\longrightarrow0.}
\tag{E16}
\]

The frozen axial lower bound \(d_n\ge cg_n^2\) therefore has the correct possible order under these axial assumptions, even if they are strengthened to complete monotonicity. Replacing its stopping depth \(O(1/g_n)\) by \(O(n)\) requires more information.

This is an auxiliary one-dimensional sequence. It is not asserted to extend to the full spatial propagator of a cubic nearest-neighbor Ising model. It does not impose the full-space reflected-difference multiplication, every spatial GKS inequality, or the original model's local Gibbs equation. It excludes only an upgrade based on the listed axial-sequence premises, while leaving a new spatial mechanism open.

## Failure and next question

The second attempt used an axis ray from the first source. An arbitrary fixed cubical union \(P\) can contain that ray segment while excluding a diagonal second source, so an axis ray need not cross the unchanged collar before the opposite source coordinate. The three-dimensional cube at a crossing of the straight segment removes that geometric defect; the straight segment is used only for locating a cube, not as a new interaction path.

The primary lower-bound paper supplies a different potentially useful input: its Theorem 1.2 gives a positive scale-integrated reflected difference weighted by a reflected propagator. It is stronger than inserting the old pointwise envelope separately in every factor. Its probes are reflected pairs, often separated by order \(R\); a direct conversion to physical nearest-neighbor responses in the present prescribed collar was not obtained. This remains a concrete bridge question, not an adopted inequality.

The same paper's \(d=3\) statement \(\eta\le1/2\) is conditional on existence of the exponent and does not authorize the uniform pointwise replacement \(G(x)\ge c|x|^{-3/2}\). Also, no nonnegative fixed-transverse spectral measure is used: off-axis convexity cannot be inferred from axial reflection positivity. The elementary Gaussian covariance \((m^2+r^2)^{-1/2}\) has a negative second derivative in \(m\) when \(2m^2<r^2\); this is a warning about a proposed inference, not a counterexample to the specified Ising target.

Further improvements confined to the collar volume count have reached their natural limit: there are only \(O(R^3)\) edges in this fixed bounded collar. A useful next gain must change the reflected response estimate, the trial-norm comparison, or the passage from response to the absolute fourth amplitude.

## Review

The endpoint-bridge lane derived and wrote this note. The new ordered-box and crossing-cube proof has a complete written derivation above; independent review is pending. No prior manuscript's review label is counted as an independent review of this new argument.
