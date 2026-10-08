# A periodic cancellation identity for kink pressure

Research date: 2026-10-08. Moving every kink of a periodic word by one row translates the whole physical coupling field, so its pressure change is exactly zero. Comparing that simultaneous change with the sum of the individual changes gives an inverse-square bound on their **signed sum**. The argument uses full-strength finite differences, not a differentiability assumption. A balanced binary symmetry also converts this cancellation into an inverse-square bound for one actual duty-cycle increment; general individual shape forces retain their existing inverse-gap bound.

## Actual periodic word

Put \(\beta=\beta_c\) and \(K=K_{\rm IR}\ge1\). Fix a finite palette of transverse coupling fields of magnitude at most \(\beta\), agreeing outside a finite edge set \(E_*\), with common positive vertical couplings \(\beta\). Choose a closed word

\[
\kappa^0,\kappa^1,\ldots,\kappa^k=\kappa^0
\]

and repeat it with integer longitudinal period \(T\). The complete sign fields close; equality only of the marked geometric line positions is not substituted for this condition.

Let the cyclic kink positions be \(t_1,\ldots,t_k\), and put \(z_i=t_i+1\pmod T\). Moving kink \(i\) one row to the right changes its row \(z_i\) from \(\kappa^i\) to \(\kappa^{i-1}\). Define

\[
V_{i,n}=\sum_{e\in E_*}
\delta_i(e)\sigma_{e,z_i+nT},
\qquad
\delta_i(e)=\kappa^{i-1}(e)-\kappa^i(e),
\qquad
b_i=\sum_{e\in E_*}|\delta_i(e)|,
\qquad b_{\max}=\max_i b_i.
\tag{1}
\]

After choosing the origin and cyclically relabeling the closed word, take representatives \(0\le z_1<\cdots<z_k<T\), and assume the minimum cyclic gap is

\[
d=\min\left(
\{z_{i+1}-z_i:1\le i<k\}
\cup\{T+z_1-z_k\}\right)\ge2.
\tag{2}
\]

Thus every subset of these unit motions keeps the cuts ordered and preserves the complete kink word. The changed rows are distinct modulo \(T\), so all independent source interpolations remain in the admitted coupling interval.

Let \(\kappa\) be the original periodic field and \(\mu_\kappa\) its canonical state. For a subset \(S\subset\{1,\ldots,k\}\), define the actual pressure increment per full period by

\[
P(S)=\lim_{N\to\infty}\frac1N
\log\mu_\kappa
\exp\!\left[
\sum_{n=0}^{N-1}\sum_{i\in S}V_{i,n}
\right],
\qquad P(\varnothing)=0.
\tag{3}
\]

The periodic packet theorem gives this limit. At finite free transverse width \(W\), denote the corresponding pressure by \(P_W(S)\). It equals the difference of Perron log eigenvalues of the two actual period products of the sharp matrices \(S_z=\mathsf B_W^{1/2}D_z\mathsf B_W^{1/2}\).

For fixed \(T\) and the fixed palette, the packet endpoint error is uniform in \(W\). Local convergence at each finite insertion length therefore gives \(P_W(S)\to P(S)\). All statements below hold at the same finite width and in the canonical full-space limit.

## Periodized mixed response

For \(i\ne j\), define the symmetric nonnegative comparison kernel

\[
\mathcal K_{ij}
=2K^2b_ib_j
\sum_{r\in\mathbb Z}
\frac1{|z_j-z_i+rT|^2}.
\tag{4}
\]

No denominator vanishes because the source phases are distinct. For pairwise disjoint index sets \(C,I,J\), the full-strength pressure rectangle satisfies

\[
\boxed{\quad
|P(C\cup I\cup J)-P(C\cup I)-P(C\cup J)+P(C)|
\le\sum_{i\in I,j\in J}\mathcal K_{ij}.
\quad}
\tag{5}
\]

The identical bound holds for \(P_W\), with the same kernel.

To prove it, begin with \(N\) repeated periods and the finite sources for \(C,I,J\). Interpolate the \(I\)- and \(J\)-sources independently in the background already containing the \(C\)-source. Distinct phase rows have disjoint edge supports, so every mixed field is critically dominated. The two products in the signed energy comparison are each bounded by \(K^2/|z_j-z_i+rT|^2\). At relative period shift \(r\), there are exactly \((N-|r|)_+\) source pairs.

The mixed logarithm is first integrated in finite free volumes. Remove the volume boundaries at fixed finite sources, divide by \(N\), and then take the packet pressure limits. Since \((N-|r|)_+/N\le1\), the summable full periodization in (4) proves (5). In a finite cylinder, its positive comparison correlations are bounded by the same full critical propagator. No third cumulant or infinite pressure derivative is used.

## Discrete interaction remainder

Write \(F_i=P(\{i\})\) for the actual pressure change from moving only kink \(i\). Repeatedly apply (5) with a singleton and the previously added indices. This gives

\[
\boxed{\quad
\left|P(S)-\sum_{i\in S}F_i\right|
\le\sum_{\substack{i<j\\i,j\in S}}\mathcal K_{ij}.
\quad}
\tag{6}
\]

The constant has no dependence on the number of previously moved kinks. This is a comparison of actual periodic coupling fields, including all interactions among their repeated copies.

The ordered periodic point set \(\{z_j+rT\}\) has spacing at least \(d\). From a fixed point \(z_i\), its \(n\)-th point to either side is at distance at least \(nd\). Hence, with \(\zeta(2)=\sum_{n\ge1}n^{-2}\),

\[
\sum_{j\ne i}\sum_{r\in\mathbb Z}
|z_j-z_i+rT|^{-2}
\le\frac{2\zeta(2)}{d^2}.
\tag{7}
\]

The left side omits the other periodic copies of type \(i\), so it is bounded by the full ordered-point sum. Consequently

\[
\sum_{j\ne i}\mathcal K_{ij}
\le\frac{4\zeta(2)K^2b_{\max}^2}{d^2},
\qquad
\sum_{\substack{i<j\\i,j\in S}}\mathcal K_{ij}
\le\frac{2\zeta(2)K^2b_{\max}^2|S|}{d^2}.
\tag{8}
\]

This is a period-uniform summable interaction bound for simultaneous unit motions.

## Translation cancellation

Let \(E=\{1,\ldots,k\}\). Moving every kink one row right changes \(\kappa(z)\) into \(\kappa(z-1)\), including the complete branch-path sign fields. Therefore

\[
P(E)=0,\qquad P_W(E)=0.
\tag{9}
\]

For precision, in every finite cylinder the two sharp period matrices differ by a cyclic rotation of their row factors. The factors are invertible, so the products are similar and have the same Perron eigenvalue. This proves the second equality exactly. The fixed-period packet convergence above then proves the first equality canonically; no absolute full-space partition function is introduced.

Combining (6), (8), and (9) yields the new cancellation:

\[
\boxed{\quad
\left|\sum_{i=1}^k F_i\right|
\le
\sum_{i<j}\mathcal K_{ij}
\le
\frac{2\zeta(2)K^2b_{\max}^2k}{d^2}.
\quad}
\tag{10}
\]

The same formula holds for the finite-width increments \(F_{i,W}\). Per longitudinal row, its right side is \(2\zeta(2)K^2b_{\max}^2k/(Td^2)\).

The bound concerns the absolute value of the signed sum. It does not bound \(\sum_i|F_i|\) by that right side. The earlier one-kink relocation estimate still gives inverse-gap control for individual forces. Exact simultaneous translation is the additional cancellation responsible for the extra inverse gap in (10).

The plateau-pressure terms remain explicit. At finite width the isolated increment for kink \(i\) is

\[
a_{i,W}=\ell_{i-1,W}-\ell_{i,W},
\qquad \ell_{i,W}=\log\Lambda_{\kappa^i,W}.
\tag{11}
\]

Since the word closes, \(\sum_i a_{i,W}=0\) exactly. The same holds for their canonical limits \(a_i=\pi_{i-1}-\pi_i\). Thus (10) is also the bound on the signed sum of the pressure-subtracted increments \(F_i-a_i\), without assuming equality of separate plateau pressures.

## Complementary equal-occupancy motion

Applying (5) with \(I=S\), \(J=E\setminus S\), \(C=\varnothing\), and using (9), gives the further actual pressure relation

\[
\boxed{\quad
|P(S)+P(E\setminus S)|
\le\sum_{i\in S,j\notin S}\mathcal K_{ij}.
\quad}
\tag{12}
\]

If moving \(S\) preserves the number of rows assigned to every palette element, then moving its complement does as well: the full translation preserves all those occupancies. In that case both changes have zero plateau contribution at every finite width, and (12) compares their uncorrected physical pressure increments. No cancellation of individual signed covariances is assumed.

## Balanced binary force

There is a symmetry case in which the signed cancellation controls an individual pressure increment. Use the actual straight unit-shift pair \(\kappa_-,\kappa_+\), and take the balanced period-\(2d\) word with \(d\) consecutive rows of each field, \(d\ge2\). There are two kinks, and their source rows are separated by \(d\).

The established [straight-line involution](../work/line-shift.md#symmetric-transverse-strip) \(U\) exchanges \(\kappa_-\) and \(\kappa_+\), preserves the positive vertical interactions, and reverses the changed bond energy. Composing \(U\) with longitudinal translation by \(d\) preserves the balanced periodic background and exchanges the two rightward unit kink motions. Consequently

\[
F_1=P(\{1\})=P(\{2\})=F_2.
\tag{13}
\]

This holds in the full canonical state by uniqueness, and in the reflection-compatible free cylinders where \(U\) preserves \(W\). Shifts of a complete period in a finite source window do not affect the pressure.

The simultaneous motion remains a translation, so \(P(\{1,2\})=0\). The two-source case of (5) therefore gives

\[
\begin{aligned}
|F_1|=|F_2|
&\le\frac{\mathcal K_{12}}2\\
&=K^2b^2\sum_{r\in\mathbb Z}|d+2dr|^{-2}\\
&=\frac{\pi^2K^2b^2}{4d^2}
=\frac{\pi^2\beta^2K^2}{d^2},
\qquad b=2\beta.
\end{aligned}
\tag{14}
\]

The series identity uses
\(\sum_{r\in\mathbb Z}(2r+1)^{-2}
=2(1-\tfrac14)\zeta(2)=\pi^2/4\).
Thus the actual pressure change per full period from duty cycle \((d,d)\) to \((d+1,d-1)\), or its field-exchanged counterpart, is inverse-square:

\[
\boxed{\quad
|\Delta p_{\rm balanced}(d)|
\le\frac{\pi^2\beta^2K^2}{d^2},
\qquad d\ge2.
\quad}
\tag{15}
\]

The total period remains \(2d\). The plateau contribution vanishes because the two compatible finite-cylinder pressures are equal, and their canonical full-space pressure difference is zero. This is therefore an uncorrected physical pressure increment. Its absolute values are summable over this sequence of balanced backgrounds. The conclusion uses precisely the field-exchange and half-period translation symmetry; it does not extend the improved individual bound to arbitrary periodic words or to an isolated ribbon force.

## Scope

These are finite-difference identities and bounds for actual closed periodic kink words. The general comparison and collective cancellation through (12) hold in arbitrary free transverse widths and in the canonical full-space state, with a common positive vertical transfer and retained plateau pressures. The balanced individual-force corollary (13)–(15) uses the stated symmetry, so its finite-width version is restricted to the compatible cylinders; its canonical full-space version is unaffected by that restriction. The gap condition in (2) permits every intermediate subset to remain the same ordered kink word.

The result controls a collective signed pressure response and its summable interaction error. It does not improve the decay of every individual force, give a generic one-logarithm ribbon tension, or identify a continuum displacement field. It is independent of the separate [dense-kink lower cost](dense-kink-pressure.md), which requires the strict two-state contraction and also covers one-row spacing.

## Review

The complete actual file, including the balanced individual-force corollary (13)–(15), passed the [independent review](periodic-kink-ward-review.md). The audit checks the finite-period pair counts, canonical pressure passage, cyclic translation identity, signed-sum scope, equal-occupancy condition, and the field-exchange symmetry and inverse-odd-square constant.
