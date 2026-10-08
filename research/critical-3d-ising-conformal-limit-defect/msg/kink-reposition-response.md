# Canonical response to repositioning a kink

Research date: 2026-10-08. Moving a sharp kink while preserving its two neighboring slice fields has an exactly known isolated cost: only the plateau-pressure term changes. The interaction with the other kinks is bounded by their longitudinal distances, uniformly in transverse cylinder width. This yields a canonical growing-geometry limit after the individual interface costs cancel. Rigid translation of a compact closed excursion has an even stronger cancellation: its isolated ratio is exactly one, with no pressure subtraction, and its response to a remote compact excursion has an inverse-square bound.

The proof uses the normalized signed energy comparison before summing positive costs. It does not impose a width-dependent settling time or replace transfer factors by Perron projectors.

## Fixed palette and actual sign field

Put \(\beta=\beta_c\) and \(K=K_{\rm IR}\ge1\). Fix a finite palette of transverse coupling fields on \(\mathbb Z^2\), all of magnitude at most \(\beta\), which agree outside a common finite transverse edge set \(E_*\). Write

\[
B_*=\max_{a,b}
\sum_{e\in E_*}|\kappa^a(e)-\kappa^b(e)|.
\tag{1}
\]

All longitudinal couplings remain positive and equal to \(\beta\). Thus the vertical transfer matrix is common to all palette elements. This includes a fixed finite collection of actual straight axis-line positions represented by explicitly retained transverse branch paths.

Choose a word \(\kappa^0,\ldots,\kappa^m\) from the palette and integers

\[
t_1<\cdots<t_m,\qquad t_0=-\infty,\quad t_{m+1}=+\infty.
\]

On row \(z\), use transverse field \(\kappa^i\) when \(t_i<z\le t_{i+1}\). Denote the resulting three-dimensional coupling field by \(\kappa_{\mathbf t}\). Kink \(j\) is the transition from \(\kappa^{j-1}\) to \(\kappa^j\) after row \(t_j\); set

\[
b_j=\sum_{e\in E_*}|\kappa^{j-1}(e)-\kappa^j(e)|
\le B_*.
\tag{2}
\]

The word, the complete sign fields, and their common spin coordinates remain fixed when the \(t_j\) move. For a closed excursion relative to one straight background, require \(\kappa^m=\kappa^0\). Returning only to the same geometric line position is not sufficient if the transverse walk has left a closed dual chain. A retraced or palindromic walk restores the sign field and supplies this condition.

Let \(W\subset\mathbb Z^2\) be any finite transverse set containing the endpoints of \(E_*\), with free transverse boundary. Write

\[
\ell_{a,W}=\log\Lambda_{a,W}
\]

for the straight-cylinder Perron log eigenvalue of palette field \(a\). For a second ordered cut vector \(t'_j=t_j+h_j\), define the actual relative insertion ratio

\[
\mathcal R_W(\mathbf t',\mathbf t)
=\mu_{\kappa_{\mathbf t},W}
\exp\!\left[
\sum_{z,e}
\bigl(\kappa_{\mathbf t'}(e,z)-\kappa_{\mathbf t}(e,z)\bigr)
\sigma_{e,z}\right].
\tag{3}
\]

The sum is finite. If the sign-field word closes, this is also the ratio of the two finite excursion partition ratios in their common straight cylinder. Define the explicit change in plateau pressure by

\[
\Pi_W(\mathbf t',\mathbf t)
=\sum_{j=1}^m h_j
\bigl(\ell_{j-1,W}-\ell_{j,W}\bigr).
\tag{4}
\]

It is the actual change in the lengths of the straight plateaus, multiplied by their pressures.

## One kink and its exact isolated baseline

First move only kink \(j\), from \(t=t_j\) to \(t+h\), without crossing its neighbors. Put

\[
L=t_j-t_{j-1},\qquad R=t_{j+1}-t_j,
\qquad -L<h<R,
\tag{5}
\]

with an infinite gap at an exterior end. Define

\[
\mathcal D(h;L,R)
=\left|
\log\left(1+\frac hL\right)
-\log\left(1-\frac hR\right)
\right|,
\tag{6}
\]

where terms with infinite denominator are zero. Then

\[
\boxed{\quad
\left|
\log\mathcal R_W(\mathbf t+h\mathbf e_j,\mathbf t)
-h(\ell_{j-1,W}-\ell_{j,W})
\right|
\le2K^2b_jB_*\,\mathcal D(h;L,R).
\quad}
\tag{7}
\]

The constant is independent of \(W\), the number of other kinks, and all remote plateau lengths.

To identify the isolated term exactly, take the field with \(\kappa^{j-1}\) on all rows \(z\le t\) and \(\kappa^j\) on all rows \(z>t\). For \(h>0\), moving the interface changes precisely the next \(h\) rows from the right field to the left field. In the sharp transfer convention

\[
S_a=B_W^{1/2}D_aB_W^{1/2},
\]

the corresponding ratio is

\[
\frac{\langle\chi_{j-1},S_{j-1}^{\,h}\chi_j\rangle}
{\langle\chi_{j-1},S_j^{\,h}\chi_j\rangle}
=\left(\frac{\Lambda_{j-1,W}}{\Lambda_{j,W}}\right)^h.
\tag{8}
\]

The same identity holds for negative \(h\), by reversing the replacement. The overlap \(\langle\chi_{j-1},\chi_j\rangle\) cancels exactly. No lower bound or width limit for that overlap is needed. This is a canonical sharp-junction ratio, obtained by removing the longitudinal free ends on both sides of the junction.

## Remote response and the logarithmic gap factor

Let \(V_h\) be the finite source implementing the move. Its absolute coefficient sum on each changed row is \(b_j\). The actual background \(\kappa_{\mathbf t}\) and the isolated junction agree on the entire two-plateau region

\[
t_{j-1}<z\le t_{j+1}.
\]

Their differences are supported on \(E_*\) in the remote rows \(w\le t_{j-1}\) or \(w>t_{j+1}\), with absolute coefficient sum at most \(B_*\) per row.

Interpolate these remote differences independently of the source \(V_h\). The supports are disjoint, and every intermediate coupling stays in \([-\beta,\beta]\). For source row \(z\) and remote row \(w\), both products in the [signed energy comparison](../work/signed-energy-product.md) are at most \(K^2/|z-w|^2\). Therefore

\[
\left|
\log\mu_{\kappa_{\mathbf t},W}(e^{V_h})
-\log\mu_{\rm isolated,W}(e^{V_h})
\right|
\le
2K^2b_jB_*
\sum_{z\in I_h}
\left[
\sum_{w\le t_{j-1}}\frac1{(z-w)^2}
+
\sum_{w>t_{j+1}}\frac1{(z-w)^2}
\right],
\tag{9}
\]

where \(I_h\) consists of the \(|h|\) changed rows. With finitely many remote rows, integrate the two-parameter logarithmic derivative in finite free volumes, then remove those volume boundaries at fixed sources. Canonical local continuity and the summable right side next pass the comparison to the full remote background. Positive-cylinder propagators are dominated by the full critical propagator, so the bound is uniform in free transverse width.

For \(h>0\), write \(z=t+r\), \(1\le r\le h\). The two remote sums begin at distances \(L+r\) and \(R-r+1\). The elementary estimates

\[
\sum_{n=d}^{\infty}\frac1{n^2}
\le\frac1{d-\tfrac12},
\qquad
\sum_{r=1}^{h}\frac1{L+r-\tfrac12}
\le\log\frac{L+h}{L}
\tag{10}
\]

follow by integrating the convex functions \(x^{-2}\) and \(x^{-1}\) over their unit intervals. The right tail similarly contributes at most \(\log[R/(R-h)]\). This proves that the sum in (9) is at most \(\mathcal D(h;L,R)\). Negative \(h\) exchanges the growing and shrinking gaps and gives the same formula. Combining with (8) proves (7).

Thus the error is controlled by the geometric change in the two adjacent gaps. In particular, if both gaps before and after the move are at least \(d>0\), then

\[
\mathcal D(h;L,R)\le\frac{2|h|}{d}.
\tag{11}
\]

## Joint relocation

For arbitrary two ordered cut vectors, set

\[
g_i=\min\{t_{i+1}-t_i,\ t'_{i+1}-t'_i\},
\quad 1\le i<m,\qquad
g_0=g_m=\infty.
\tag{12}
\]

Then

\[
\boxed{\quad
\left|
\log\mathcal R_W(\mathbf t',\mathbf t)-\Pi_W(\mathbf t',\mathbf t)
\right|
\le
2K^2B_*
\sum_{j=1}^m
b_j|h_j|
\left(\frac1{g_{j-1}}+\frac1{g_j}\right).
\quad}
\tag{13}
\]

There is no constraint on the order of kink types or on the transverse area.

For a legal telescoping path, first perform every rightward move in decreasing kink-index order, then every leftward move in increasing order. No move crosses a neighbor. Every adjacent gap along this path is at least the minimum of its initial and final gaps: when two cuts move in the same direction, the cut that makes room moves first; when they move in opposite directions, the relevant mixed gap is bounded below by either the initial or final gap.

For each move, the logarithmic gap factor in (6) is at most

\[
|h_j|\left(g_{j-1}^{-1}+g_j^{-1}\right),
\]

by integrating the reciprocal of its changing gap. Apply (7) at the current configuration and add. Canonical finite-tilt composition makes the relative logarithms telescope. Their isolated terms sum to (4), proving (13). The complete sign-field word is unchanged, so every individual kink has the same local transition data in the two configurations.

## Canonical full-space limit

The free-cylinder pressure differences have limits. Choose a reference palette element and write

\[
\pi_a=\lim_{W\uparrow\mathbb Z^2}
\bigl(\ell_{a,W}-\ell_{{\rm ref},W}\bigr).
\tag{14}
\]

To justify (14), the change from the reference field to \(a\) is a fixed finite transverse packet repeated along \(z\). The periodic packet theorem gives a common error

\[
\left|\Phi^a_{N,W}
-N(\ell_{a,W}-\ell_{{\rm ref},W})\right|
\le Q_N^a,\qquad Q_N^a=O_a(\log(N+1)),
\tag{15}
\]

uniform in \(W\). At fixed \(N\), canonical local convergence sends the finite insertion \(\Phi^a_{N,W}\) to the full-space insertion. Sending \(N\to\infty\) then identifies (14) with its actual periodic packet pressure. This also proves the pressure-difference cocycle \(\pi_a-\pi_b\). The finite palette causes no additional uniformity issue.

The piecewise constant signed fields have unique canonical full-space states. At fixed cut vectors the source in (3) is finite, so its ratio converges locally. Hence (7) and (13) hold in the full-space canonical state with \(\ell_{a,W}-\ell_{b,W}\) replaced by \(\pi_a-\pi_b\). In particular, the isolated sharp-junction ratio is exactly

\[
\mu_{\rm isolated}(e^{V_h})
=\exp\!\left[h(\pi_{j-1}-\pi_j)\right].
\tag{16}
\]

For a palette of actual translates of one straight axis-line defect, all \(\pi_a\) are equal. Each unit move has the already proved zero translation pressure, and finite transverse gauge changes have zero pressure as well. With that common value chosen as zero, the full-space version of (13) bounds the **unsubtracted physical ratio**.

More generally, let the number of kinks and their positions vary with a parameter \(R\), while keeping the palette fixed, and suppose

\[
\mathcal E_R:=
2K^2B_*
\sum_j b_j|h_{j,R}|
\left(g_{j-1,R}^{-1}+g_{j,R}^{-1}\right)
\longrightarrow0.
\tag{17}
\]

Then the pressure-subtracted ratio tends to one in every free cylinder, uniformly in its width, and in the canonical full-space state. Thus the same limit holds along any joint transverse exhaustion \(W_R\uparrow\mathbb Z^2\), after retaining the explicit finite-cylinder pressure term. This is a geometric cancellation estimate, not a substitution of growing widths into a settling-time condition.

A concrete closed sign-field example uses two unit-shifted line positions, \(2R\) alternating kinks at \(t_j=jR^2\), and arbitrary shifts \(|h_j|\le1\). For integer \(R\ge2\), the sign field returns to its initial value, \(b_j=B_*=2\beta\), and

\[
\left|\log\mathcal R_\infty(\mathbf t',\mathbf t)\right|
\le\frac{32\beta^2K^2R}{R^2-2}
\longrightarrow0.
\tag{18}
\]

Both configurations have growing numbers of full-strength kinks. Their ratio tends to one in the actual full-space signed model despite the lack of a width-uniform individual Perron overlap. The pressure-subtracted cylinder ratios have the same limit for arbitrary transverse exhaustion.

There is also a quantitative criterion for uncorrected finite-cylinder ratios. Let \(A_*\) be the endpoint set of \(E_*\), embedded in row zero, and suppose its radius-\(r_W\) neighborhood, together with all adjacent edges, lies in \(W\times\mathbb Z\). Write \(m_c(r)=\langle\sigma_0\rangle^+_{B_r(0),\beta_c}\) for the critical plus magnetization in the lattice \(\ell^1\) ball. The [local junction pressure formula](canonical-junction-bridge.md), equation (16), gives uniformly for every palette pair

\[
\left|
(\ell_{a,W}-\ell_{b,W})-(\pi_a-\pi_b)
\right|
\le C_*m_c(r_W),
\qquad
C_*=2(e^{B_*}-1)|A_*|.
\tag{18a}
\]

This estimate uses the physical midpoint junction for that pair and its fixed local source. Combining it with (13), and writing \(\Pi_\infty=\sum_jh_j(\pi_{j-1}-\pi_j)\), yields

\[
\boxed{\quad
\left|\log\mathcal R_W-\Pi_\infty\right|
\le\mathcal E_R
+C_*m_c(r_W)\sum_j|h_j|.
\quad}
\tag{18b}
\]

For the translated-line example in (18), \(\Pi_\infty=0\) and \(\sum_j|h_j|\le2R\). Thus every joint transverse exhaustion with \(R\,m_c(r_W)\to0\) gives the uncorrected physical cylinder ratio tending to one. A concrete sufficient buffer is

\[
r_W\ge r_R:=
\min\{r\in\mathbb N:r\ge R,\ m_c(r)\le R^{-2}\}.
\tag{18c}
\]

Critical uniqueness makes \(r_R\) finite and tending to infinity. No decay exponent for \(m_c\) is assumed. In the established [straight unit-shift geometry](cylinder-perron-affinity.md), cylinders with \(W\) invariant under \((x,y)\mapsto(2-x,y)\) have exactly equal eigenvalues for the two line positions. Thus \(\Pi_W=0\) already and their physical ratio converges to one without condition (18c). For unrestricted transverse growth outside these cases, the pressure term (4) remains explicit.

## Rigid translation of a compact excursion

There is a stronger cancellation for a closed excursion moved as a whole. Fix two palette fields \(\kappa^0,\kappa^1\), put

\[
V_z=\sum_{e\in E_*}
\bigl(\kappa^1(e)-\kappa^0(e)\bigr)\sigma_{e,z},
\qquad
b=\sum_{e\in E_*}|\kappa^1(e)-\kappa^0(e)|,
\tag{19}
\]

and let \(I\subset\mathbb Z\) be an interval of \(N\) rows. For an integer shift \(h\), set \(I_h=I+h\) and

\[
D=I\triangle I_h,\qquad
|D|=2\min\{N,|h|\}.
\]

Let \(J\subset\mathbb Z\) be any set disjoint from \(I\cup I_h\), finite or infinite. The external field uses \(\kappa^1\) on rows in \(J\) and \(\kappa^0\) elsewhere. Its actual probe insertion is

\[
H_I(J)=\mu_{\kappa^J}\exp\!\left(\sum_{z\in I}V_z\right),
\qquad
\mathcal M_I(h;J)=\frac{H_{I_h}(J)}{H_I(J)}.
\tag{20}
\]

All expectations concern bounded finite insertions in the canonical external state. No absolute partition ratio for the infinite set \(J\) is used.

Then, in the full-space state and uniformly in every free transverse cylinder,

\[
\boxed{\quad
\left|\log\mathcal M_I(h;J)\right|
\le
2K^2b^2
\sum_{p\in D}\sum_{q\in J}\frac1{|p-q|^2}.
\quad}
\tag{21}
\]

For a finite remote excursion \(J\), if the minimum row separation between \(I\cup I_h\) and \(J\) is \(g+1\), this gives

\[
\boxed{\quad
\left|\log\mathcal M_I(h;J)\right|
\le
\frac{4K^2b^2\,\min\{N,|h|\}\,|J|}
{(g+1)^2}.
\quad}
\tag{22}
\]

**Proof.** In the background already containing \(I\), moving it to \(I_h\) is the finite source

\[
U_h=\sum_{z\in I_h\setminus I}V_z
-\sum_{z\in I\setminus I_h}V_z.
\tag{23}
\]

The absolute source norm is \(b\) on each row of \(D\). Without the external \(J\), its insertion ratio is exactly

\[
\frac{H_{I_h}(\varnothing)}{H_I(\varnothing)}=1
\tag{24}
\]

by longitudinal translation invariance of the common straight background. This identity holds in the finite free cylinder and in full space, irrespective of the two plateau pressures.

Compare the source \(U_h\) in backgrounds containing \(I\) and \(I\cup J\). Their difference is the source \(V_q\) on the remote rows \(J\), disjoint from \(D\). The signed mixed comparison gives (21) for finite \(J\), with two propagator products at distance \(|p-q|\). Equation (22) follows from the size of \(D\). Infinite \(J\) follows by canonical local continuity; the exact sum in (21) is automatically finite because \(D\) is finite and \(\sum_{n\ne0}n^{-2}<\infty\). \(\square\)

This is a summable longitudinal interaction bound for repositioning a bounded excursion. It is not a force estimate for an increasingly long or increasingly wide isolated ribbon.

## Infinite remote array and its tail

If \(J_0\subset J\), the same background comparison gives

\[
\boxed{\quad
\left|
\log\mathcal M_I(h;J)-\log\mathcal M_I(h;J_0)
\right|
\le
2K^2b^2
\sum_{p\in D}\sum_{q\in J\setminus J_0}
\frac1{|p-q|^2}.
\quad}
\tag{25}
\]

Consequently the response is independent of the finite exhaustion of the external set, with an explicit summable tail. This limit is the probe response in the canonical infinite background, by the fixed finite insertion in (20), not merely a formal interaction sum.

For a disjoint collection of compact remote intervals \(J_\alpha\), a convenient sufficient upper bound is

\[
4K^2b^2\min\{N,|h|\}
\sum_\alpha\frac{|J_\alpha|}{(1+g_\alpha)^2},
\tag{26}
\]

where \(1+g_\alpha=\operatorname{dist}(I\cup I_h,J_\alpha)\). The exact row sum in (21) can be sharper and remains the underlying estimate.

For example, take \(I=\{0,\ldots,N-1\}\) and the positive-density periodic external array

\[
J=\bigcup_{j\in\mathbb Z\setminus\{0\}}(I+jM),
\qquad M\ge2(N+|h|).
\]

Every remote interval is at row distance at least \(M|j|/2\) from \(I\cup I_h\). Using \(\sum_{j\ge1}j^{-2}<2\), (21) gives

\[
\boxed{\quad
\left|\log\mathcal M_I(h;J)\right|
\le
\frac{64K^2b^2N\min\{N,|h|\}}{M^2}.
\quad}
\tag{27}
\]

Keeping only \(0<|j|\le r\) changes this logarithm by at most

\[
\frac{32K^2b^2N\min\{N,|h|\}}{M^2r},
\qquad r\ge1.
\tag{28}
\]

For a unit-shifted axis line, each interval is an actual compact full-strength excursion and \(b=2\beta\). Thus (27) concerns moving one excursion inside an actual infinite periodically meandering line, with its sign field specified throughout. It needs neither an absolute infinite insertion product nor individual interface counterterms. At fixed probe and array geometry, transverse exhaustion converges to the canonical full-space response, and (25) makes the remote-array exhaustion uniform and interchangeable with it.

## Scope

The new geometric quantity is the relative free energy of configurations with preserved local kink transitions. Equations (7) and (13) remove their common interface costs through an exact isolated-junction identity and retain the actual plateau-pressure change. They give a canonical mesoscopic limit even when individual Perron overlaps vanish with width.

Equations (21)–(28) instead move a whole compact excursion, whose isolated translation cost is exactly zero. Their inverse-square interaction is summable against an infinite bounded-excursion array, including the displayed positive-density periodic example. These conclusions do not establish a summable force for an unbounded single ribbon, a generic one-logarithm tension bound, or a full critical conformal limit.

## Review

The complete actual file, including the quantitative pressure bridge (18a)–(18c), passed the [independent review](kink-reposition-response-review.md). The review checks the isolated pressure sign, both half-line sums, legal joint-move ordering, finite-volume interpolation, the canonical passages, and the growing-geometry and infinite-array constants. The research lead's separate full read also found no correction.
