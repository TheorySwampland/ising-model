# Native spherical response and the fourth-order limitation

Written 2026-10-12. This note gives an exact current representation and an all-order estimate for the unchanged lattice source in [the spherical Ward criterion](spherical-ward.md). It also constructs a finite-source obstruction inside the prescribed critical infinite-volume state: the covariance and fourth Ward responses can both vanish while the sixth response does not. This rules out a proposed fourth-only bound for one source; it does not rule out conformal invariance of a scaling limit or an implication from the complete four-point Ward identity with additional hypotheses.

The new estimate controls the full source response by a nonnegative fourth *amplitude*. It succeeds on a Gaussian branch. For a non-Gaussian compactified limit, the universal positive envelope has a strictly positive fourth deficit, so absolute suppression of that amplitude cannot prove the desired interacting Ward cancellation. The remaining task is a signed cancellation in the original currents.

## Exact rooted current response

Begin in a finite zero-field ferromagnetic graph. For real finite source vectors \(t=(t_x)\) and \(q=(q_x)\), put

\[
X=\sum_xt_x\sigma_x,\qquad
Y=\sum_xq_x\sigma_x,\qquad
\phi(t)=\mathbb E e^{iX},\qquad C=\mathbb E[XY].
\tag{1}
\]

For an even list of \(2m\) labeled sites, designate label zero as the root and write

\[
\begin{aligned}
S_{2m}(\mathbf x)&=\mathbb E\prod_{j=0}^{2m-1}\sigma_{x_j},\\
\mathfrak D_{2m}(\mathbf x)
&=\sum_{j=1}^{2m-1}
G(x_0,x_j)S_{2m-2}(\mathbf x\setminus\{x_0,x_j\})
-S_{2m}(\mathbf x).
\end{aligned}
\tag{2}
\]

The root has a different role from the other labels. Let \(A\) be the parity set of the labeled occurrences, and consider two currents with sources \((A,\varnothing)\). Let \(M_0\) count all labeled occurrences in the union component of \(x_0\), with multiplicity. Switching the root with every other mark gives

\[
\mathfrak D_{2m}(\mathbf x)
=Z_\varnothing^{-2}
\sum_{\substack{\partial n_1=A\\\partial n_2=\varnothing}}
w(n_1)w(n_2)(M_0-2).
\tag{3}
\]

Every component contains an even number of marks; the root component contains at least two. Thus \(\mathfrak D_{2m}\ge0\). The argument permits repeated locations: their parity sources cancel as appropriate, while their marks remain in \(M_0\). If the switched mark has the same location as the root, its connection indicator is one and switching changes no parity source. Equivalently, attach separate ferromagnetic leaves for repeated marks and cancel the common leaf factor, as in [the parity note](conformal-route.md#repeated-label-and-infinite-volume).

This is the source-counting form of the ordinary switching lemma, [Duminil-Copin, Lemma 4.3, printed p. 41](https://www.ihes.fr/~/duminil/publi/2017PIMS.pdf). The repeated-mark derivation and ordinary Wick domination were already recorded in [the inherited Lee–Yang repair, §3](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/lee-yang-fourth-defect-repair.md). The all-order Ward use below is the addition here.

Let \(W_{2m}\) be the Gaussian Wick polynomial with covariance \(G\). Since ordinary Wick domination bounds every remaining moment in (2),

\[
0\le\mathfrak D_{2m}\le W_{2m}-S_{2m}.
\tag{4}
\]

Contract the root with \(q\) and the other marks with \(t\), and call the result \(d_m(q,t)\). Directly from (2),

\[
d_m(q,t)=(2m-1)C\,\mathbb E X^{2m-2}
-\mathbb E[YX^{2m-1}].
\tag{5}
\]

The signed contraction need not be positive. Entire Taylor expansion gives the exact identity

\[
\boxed{
\mathbb E[Ye^{iX}]-iC\phi(t)
=-\sum_{m\ge2}\frac{i^{2m-1}}{(2m-1)!}d_m(q,t).
}
\tag{6}
\]

At fourth order, \(d_2(q,t)=-\kappa_4(Y,X,X,X)\). At higher orders, the source insertion probes the surplus number of marks in the rooted current component, with the full source signs retained. The formula involves no stress field and no spatial derivative of a current law.

## All-order positive-envelope estimate

For \(r>0\), choose a nonnegative source vector \(w\) with

\[
w_x\ge|t_x|+r|q_x|,
\qquad
M=\sum_xw_x\sigma_x,
\quad V_w=\mathbb E M^2,
\quad K_w=3V_w^2-\mathbb E M^4\ge0.
\tag{7}
\]

Then

\[
\boxed{
\left|\mathbb E[Ye^{iX}]-iC\phi(t)\right|
\le\frac{K_w}{24r}e^{V_w/2}.
}
\tag{8}
\]

This is an estimate for actual Ising observables with arbitrary signed \(t,q\). The signed sources themselves are not assumed to have Lee–Yang zeros.

To prove it, let

\[
\mathcal D(z)=\exp\{\tfrac12z^TGz\}
-\mathbb E\exp\{\textstyle\sum_xz_x\sigma_x\}.
\tag{9}
\]

Ordinary Wick domination says that every multivariate Taylor coefficient of \(\mathcal D\) is nonnegative. Equations (4) and (6) therefore give

\[
\left|\mathbb E[Ye^{iX}]-iC\phi(t)\right|
\le\partial_{|q|}\mathcal D(|t|)
\le\frac{\mathcal D(|t|+r|q|)}r
\le\frac{\mathcal D(w)}r.
\tag{10}
\]

The middle inequality is the Taylor expansion in the nonnegative direction \(r|q|\); all its other terms are nonnegative.

The positive-source estimate

\[
0\le e^{V_w/2}-\mathbb E e^M
\le\frac{K_w}{24}e^{V_w/2}
\tag{11}
\]

is inherited from [the Lee–Yang repair, §2](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/lee-yang-fourth-defect-repair.md). Its precise primary input is the nonnegative weighted Ising Lee–Yang property in [Newman–Wu, §1](https://arxiv.org/html/1708.08820v3#S1) and its product representation in §3. For clarity, a bounded positive source has

\[
\mathbb E e^{zM}=\prod_j(1+r_jz^2),
\quad r_j>0,\quad
\sum_jr_j=V_w/2,\quad
\sum_jr_j^2=K_w/12.
\tag{12}
\]

Pairing the imaginary zeros in its entire product proves (12); boundedness excludes a positive quadratic exponential factor. Then \(0\le u-\log(1+u)\le u^2/2\) at \(u=r_j\), followed by \(1-e^{-v}\le v\), proves (11). The coefficientwise version also follows by telescoping the product. Combining (10) and (11) proves (8).

There is a useful source-amplitude version. If one nonnegative source \(w^0\) satisfies \(|t|\le T w^0\), \(|q|\le Qw^0\), and has variance \(V_0\) and fourth deficit \(K_0\), coefficientwise differentiation of the inherited Lee–Yang bound gives

\[
\left|\mathbb E[Ye^{iX}]-iC\phi(t)\right|
\le\frac{QK_0}{24}(4T^3+V_0T^5)e^{V_0T^2/2}.
\tag{12a}
\]

This follows by domination of each mixed coefficient by its all-\(w^0\) coefficient; it is not a differentiation of a merely numerical inequality. Removing the exact fourth term from (6) similarly bounds the remaining tail by

\[
\left|\mathbb E[Ye^{iX}]-iC\phi(t)
+\frac i6\kappa_4(Y,X,X,X)\right|
\le\frac{QK_0}{24}
\left[(4T^3+V_0T^5)e^{V_0T^2/2}-4T^3\right].
\tag{12b}
\]

Thus scaling both sources by \(\varepsilon\) gives a uniform \(O(\varepsilon^6)\) remainder after the signed fourth response, whenever \(V_0,K_0\) remain bounded. It does not turn that remainder into zero.

The finite-graph proof first passes to the free infinite-volume state at a fixed finite source. For an absolutely summable source, truncate its coefficients and then exhaust free boxes. At fixed mesh, the deterministic bounds \(|X|\le\sum|t_x|\), \(|Y|\le\sum|q_x|\), and \(|M|\le\sum w_x\) give convergence of moments and entire source functions. Thus (6) and (8) hold for the countable spherical sources as well. No global current-connectivity event is passed through a local weak current limit; the moment identities and inequalities are passed instead.

## Spherical specialization and Gaussian branch

Retain exactly the notation, covariance envelope, and limiting hypotheses of [the spherical criterion](spherical-ward.md). In particular \(b_a=ca^{3-\Delta}\), \(f_h=\omega^{3-\Delta}h\circ P\), and

\[
t_x=b_af_h(ax),\qquad
q_x=b_af_{Jh}(ax),\qquad
X=\Psi_a(h),\qquad Y=\Psi_a(Jh).
\tag{13}
\]

The complete expression \(f_{Jh}\) is retained. No estimate separates its Euclidean transport and scalar-weight terms.

Choose any smooth nonnegative \(H\) on \(S^3\) such that
\(H\ge|h|+r|Jh|\). In (7), take \(M=\Psi_a(H)\). This gives the native bound

\[
\boxed{
\left|\mathcal W_a(h)
-i\,\mathbb E[\Psi_a(Jh)\Psi_a(h)]\,
\mathbb E e^{i\Psi_a(h)}\right|
\le\frac{-\kappa_4(\Psi_a(H))}{24r}
\exp\{\tfrac12\mathbb E\Psi_a(H)^2\}.
}
\tag{14}
\]

The limiting spherical covariance makes the displayed covariance factor tend to zero. The envelope hypothesis makes its positive-source variances bounded uniformly in the mesh. Thus a vanishing envelope fourth amplitude is sufficient for the full Ward response to vanish, with no separate bounds for its higher orders.

This sufficient condition must not be confused with the signed fourth Ward condition. Let \(K_a(1)=-\kappa_4(\Psi_a(1))\). A constant envelope
\(H=\|h\|_\infty+r\|Jh\|_\infty\) works for every fixed \(h\). Therefore \(K_a(1)\to0\) would imply every spherical Ward condition. It would also imply that the entire compactified limiting field is Gaussian: every smooth source is dominated by a multiple of this constant envelope, and the coefficientwise bound following (11) makes every source's characteristic function equal its covariance Gaussian limit. Finite linear combinations of sources give the joint statement.

Conversely, if the compactified limiting field is non-Gaussian, moment convergence forces

\[
-\kappa_4(\Psi(1))>0.
\tag{15}
\]

Indeed equality would give the preceding Gaussian conclusion directly in the limit. The nonnegative fourth-defect kernel permits domination of every bounded spherical source by the constant envelope. Thus the universal absolute-envelope route has a precise limitation: it proves the Ward identity through Gaussianity when its controlling amplitude vanishes. It does not prove the interacting cancellation required by the original proposition. A nonzero right-hand side in (14) neither proves nor disproves a zero left-hand limit.

The current formulation (6) leaves the missing condition explicit. After the covariance term has disappeared, all signed contractions of the rooted surplus must cancel in the source series. Absolute values replace that unresolved geometry by a nonzero amplitude in the non-Gaussian branch.

## An obstruction inside the actual critical state

There exist finite real sources in the prescribed three-dimensional critical free state for which

\[
\mathbb E[YX]=0,\qquad
\kappa_4(Y,X,X,X)=0,\qquad
\kappa_6(Y,X,X,X,X,X)\ne0.
\tag{16}
\]

This is an exact statement in that state, not a replacement Gaussian or independent-spin model. The construction uses independent signs only as the explicitly controlled limit of three distant actual spins.

Choose three lattice sites \(z_i(L)\) whose mutual distances tend to infinity. The critical free two-point function tends to zero; for example the infrared bound \(G(z)\le C/(1+|z|)\) in dimension three suffices. Its critical application is recorded in [Duminil-Copin's lecture, §4.3, printed p. 43](https://www.ihes.fr/~/duminil/publi/2017PIMS.pdf). Since the state is spin-flip symmetric, the joint law of these three spins is exactly

\[
\mathbb P(\sigma_i=s_i, 1\le i\le3)
=\tfrac18\left(1+\sum_{i<j}G(z_i-z_j)s_is_j\right).
\tag{17}
\]

Thus their law converges to three independent fair signs. Put

\[
X_L=\sigma_1+2\sigma_2+3\sigma_3,\qquad
a_i(L)=\mathbb E[\sigma_iX_L],\qquad
d_i(L)=\mathbb E[\sigma_iX_L^3],
\]

\[
q(L)=-\tfrac1{12}\,a(L)\times d(L),
\qquad Y_L=\sum_iq_i(L)\sigma_i.
\tag{18}
\]

The cross product gives \(\mathbb E Y_LX_L=\mathbb E Y_LX_L^3=0\) exactly at every \(L\). At the independent-sign limit,

\[
a\longrightarrow(1,2,3),\qquad
d\longrightarrow(40,68,72),\qquad
q\longrightarrow(5,-4,1).
\tag{19}
\]

For one fair sign the second, fourth, and sixth cumulants are \(1,-2,16\), obtained by expanding \(\log\cosh s\). Independence therefore gives

\[
\kappa_6(Y_L,X_L,X_L,X_L,X_L,X_L)
\longrightarrow16[5-4\cdot2^5+3^5]=1920.
\tag{20}
\]

The lower mixed cumulants in (16) vanish exactly by (18), so \(\mathbb E Y_LX_L^5\) equals this sixth cumulant. For all sufficiently large finite \(L\), it is nonzero. This proves (16) in the actual critical state. Analytic expansion then gives

\[
\mathbb E[Y_Le^{i\varepsilon X_L}]
=\frac{i\varepsilon^5}{120}\mathbb E[Y_LX_L^5]
+O(\varepsilon^7),
\tag{21}
\]

which is nonzero for every sufficiently small nonzero real \(\varepsilon\).

### Realization by the complete spherical source

At any fixed mesh, the finite-source pair above can be realized with \(X_L=\Psi_a(h)\), \(Y_L=\Psi_a(Jh)\) for one smooth sphere function \(h\). Select the three sites away from the zero set of the sphere vector field \(J\). Each finite lattice atom \(P(az_i)\) has a sphere neighborhood containing no other lattice atom. Take three disjoint such neighborhoods. In each, prescribe independently the value and the derivative along the nonzero vector field \(J\):

\[
h(P(az_i))=
\frac{(1,2,3)_i}{b_a\omega(az_i)^{3-\Delta}},
\qquad
Jh(P(az_i))=
\frac{q_i(L)}{b_a\omega(az_i)^{3-\Delta}}.
\tag{22}
\]

A local linear function times a bump equal to one near the atom realizes both prescribed jets. Sum the three functions. Outside their supports both \(h\) and \(Jh\) vanish at every other lattice atom. Equation (22) therefore realizes the source pair exactly and retains the relation \(q=f_{Jh}\); it does not treat the Ward insertion as a freely chosen unrelated field.

For the scaled source \(\varepsilon h\), the response in (21) has one additional factor \(\varepsilon\). Its covariance and fourth Ward responses still vanish identically, while the first nonzero term has order \(\varepsilon^6\). Thus there is no finite-source estimate that bounds the entire Ward response solely by the absolute values of those first two *signed* responses and vanishes when both do.

The construction is deliberately limited. These bump functions depend on the selected mesh and sites, and their smooth norms need not be uniform. It does not produce a single fixed source with an anomalous scaling-limit response. It also does not assert that the four-point Ward identity fails to imply higher identities when that identity is imposed for every source together with additional field structure. It excludes the narrower fourth-response closure that would otherwise appear to follow from the Ising Gaussianity criterion.

## Remaining direction

The exact model now supplies an all-order rooted-current balance, a quantitative positive-envelope estimate, and a model-specific obstruction to one-source fourth closure. No bound tending to zero for the non-Gaussian signed response has been obtained. A successful next step must exploit the special spatial form \(q=f_{Jh}\) at fixed smooth sources across scales, or prove a simultaneous signed current identity; suppressing the universal positive fourth envelope would remove the interaction required by the target.
