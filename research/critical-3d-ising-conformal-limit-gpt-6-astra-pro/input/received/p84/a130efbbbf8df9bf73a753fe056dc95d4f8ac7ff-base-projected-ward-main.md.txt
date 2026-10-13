# Projected Ward score

Status: a proved ultraviolet bound and conditional convergence theorem, followed by an exact identification of the Ward obstruction. These estimates alone establish neither arbitrary rotation nor special-conformal symmetry. Derived 2026-09-29 for the spin score in [the lattice Ward note](lattice-ward-route.md).

Later update: the [all-order rotation theorem](higher-rotation-bootstrap.md) supplies projected rotational-score cancellation under full nonzero pure-power covariance convergence, without assuming a unique field-law limit. The corollary below uses that theorem and the original strong norm limit. Special-conformal score cancellation remains unproved.

## Result

Fix a finite list of smooth compactly supported tests and a positive Gaussian smoothing scale \(\eta\). Project the microscopic Ward score onto their noisy smeared spin vector. Conditional on bounded second moments of the corresponding smeared generator, the projected squared norm stays bounded as \(a\downarrow0\), despite the raw score's \(\Theta(a^{-5})\) heat-bath norm.

With the proposed field and moment limit, the projected norm converges to a finite continuum expression. Its vanishing is exactly the desired Ward identity for that probe family. Thus smoothing removes a proved microscopic obstruction, but it does not by itself supply a symmetry estimate.

## Setup

Use the prescribed free critical state, \(w_a=c\,a^{3-\Delta}\), and \(\Delta\in(1/2,1)\). Fix \(f_1,\ldots,f_m\in C_c^\infty(\mathbb R^3)\), and a compactly supported smooth vector field \(v\) which agrees with the desired rotation or special-conformal generator near their supports. Write

\[
X_a=(\Phi_a(f_j))_{j=1}^m,\qquad
A_a=B_a(v)+\operatorname{diag}(d_a),
\qquad
d_a(x)=\left(\frac{\Delta}{3}-\frac12\right)\operatorname{div}v(ax),
\]

with the skew matrix \(B_a(v)\) defined in the lattice Ward note. Let

\[
r_x=-\frac12\sigma_x(A_a\sigma)_x,\qquad
\mathcal L_aF=\sum_xr_x[F(\sigma^x)-F(\sigma)],
\qquad
U_a=\mathcal L_aX_a=(\Phi_a(A_a^Tf_j))_{j=1}^m.
\]

The exact local score \(W_a\) satisfies

\[
\mathbb E[W_aF]=\mathbb E[\mathcal L_aF],
\qquad
\mathbb E W_a=0.
\tag{1}
\]

All objects at fixed \(a\) depend on finitely many spins. They can first be defined in a free box and then passed to the specified infinite free state. The Gaussian noise introduced below is independent auxiliary noise on the finite observation vector; it does not change the spin model.

Let \(G\sim N(0,I_m)\) be independent, let \(Z_a=X_a+\eta G\), and let \(\varphi_\eta\) denote the \(N(0,\eta^2I_m)\) density. Define

\[
p_a(z)=\mathbb E\varphi_\eta(z-X_a)>0,\qquad
q_a(z)=\mathbb E[W_a\varphi_\eta(z-X_a)],
\]

\[
s_a(z)=\frac{q_a(z)}{p_a(z)},\qquad
\mathcal I_{a,\eta}=\int_{\mathbb R^m}\frac{q_a(z)^2}{p_a(z)}\,dz.
\tag{2}
\]

Equivalently, \(s_a(Z_a)=\mathbb E[W_a\mid Z_a]\). This norm depends on the chosen probes; it is not a global norm over all spin observables.

Changing the cutoff of \(v\) outside a fixed neighborhood of all probe supports leaves \(q_a\) unchanged for all sufficiently small \(a\): the two cutoffs then agree on the one-lattice-step neighborhood entering every relevant row of \(A_a\). Apply (1) to \(F=\varphi_\eta(z-X_a)\), and observe that \(\mathcal L_aF\) only uses rows where some \(f_j\) is nonzero. This avoids the excessive global requirement that invalidated the earlier raw-score criterion.

## Exact Gaussian representation

Write \(f(ax)=(f_1(ax),\ldots,f_m(ax))\). A spin flip changes the observation vector by

\[
\delta_xX_a=-2w_a\sigma_xf(ax).
\]

For fixed spins and \(G\), define

\[
H_a(\sigma,G)=
\sum_xr_x\left[
\exp\left(
\frac{G\cdot\delta_xX_a}{\eta}
-\frac{|\delta_xX_a|^2}{2\eta^2}
\right)-1
\right].
\tag{3}
\]

Indeed,
\(\varphi_\eta(z-X_a-\delta)/\varphi_\eta(z-X_a)
=\exp((z-X_a)\cdot\delta/\eta^2-|\delta|^2/(2\eta^2))\).
Equation (1) therefore gives the exact representation

\[
s_a(Z_a)=\mathbb E[H_a(\sigma,G)\mid Z_a].
\tag{4}
\]

This transfers the problem from the large local polynomial \(W_a\) to the small jumps of the observation vector.

## Ultraviolet bound

For fixed \(\eta>0\),

\[
H_a=\frac{U_a\cdot G}{\eta}+R_a,
\qquad
\|R_a\|_{L^2(\sigma,G)}
\le C_{\eta,f,v}\,a^{-3}w_a^2
=C_{\eta,f,v,c}\,a^{3-2\Delta}.
\tag{5}
\]

The remainder estimate is uniform over spin configurations before Gaussian integration; it needs no moment bound on \(\Phi_a\).

Here is a direct proof retaining the skew-symmetry cancellation. For physical \(y\), put

\[
u_a(y)=2w_af(y)/\eta,\qquad
M_a(y,G)=G\cdot u_a(y),
\]

\[
E_a(y,G)=e^{-|u_a(y)|^2/2}\cosh M_a(y,G)-1,
\]

\[
O_a(y,G)=e^{-|u_a(y)|^2/2}\sinh M_a(y,G)-M_a(y,G).
\]

At fixed \(\eta\), Taylor expansion with Gaussian integrable domination gives

\[
\left\|\sup_y(|E_a|+|\nabla_yE_a|)\right\|_{L^2_G}\le Cw_a^2,
\qquad
\left\|\sup_y(|O_a|+|\nabla_yO_a|)\right\|_{L^2_G}\le Cw_a^3.
\tag{6}
\]

For example, a fixed polynomial in \(|G|\) times \(e^{C|G|}\) bounds the normalized remainders for \(w_a\le1\). Their physical support lies in a fixed compact set.

Writing \(o_x=(B_a\sigma)_x\), the remainder in (3) is exactly

\[
R_a=-\frac12\sum_x
\left[
d_a(x)E_a(ax,G)+\sigma_xo_xE_a(ax,G)
-d_a(x)\sigma_xO_a(ax,G)-o_xO_a(ax,G)
\right].
\tag{7}
\]

Skew symmetry rewrites the second sum as
\(\frac12\sum_{x,y}(B_a)_{xy}(E_a(ax,G)-E_a(ay,G))\sigma_x\sigma_y\).
Nearest-neighbor differences cancel the \(a^{-1}\) matrix entries. In the last sum, transpose \(B_a\) onto \(O_a\). Here
\((B_aO)_x=\sum_y(B_a)_{xy}(O_y-O_x)+O_x\sum_y(B_a)_{xy}\),
and the row sum is
\(\frac12\sum_\mu D_{\mu,a}v_\mu(ax)=O(1)\).
Thus the \(C^1\) bound in (6) controls this term without losing a power of \(a\). Each resulting sum has \(O(a^{-3})\) terms, proving (5).

The first Gaussian linear component is exact:

\[
\mathbb E_G[G H_a\mid\sigma]=U_a/\eta,
\qquad
\mathbb E_G[G R_a\mid\sigma]=0.
\]

Consequently (4) and conditional Jensen give the bound without a cross term

\[
\boxed{
\mathcal I_{a,\eta}
\le\eta^{-2}\mathbb E|U_a|^2
+C_{\eta,f,v,c}a^{6-4\Delta}.
}
\tag{8}
\]

Thus fixed positive Gaussian smoothing removes the raw microscopic divergence whenever \(\sup_a\mathbb E|U_a|^2<\infty\). The target's moment hypotheses imply this bound: \(A_a^Tf_j\) differs from the fixed test

\[
T_vf_j=-v\cdot\nabla f_j+
\left(\frac{\Delta}{3}-1\right)(\operatorname{div}v)f_j
\]

by \(O(a^2)\) on a fixed compact support, giving the deterministic smear error \(O(a^{2-\Delta})\). A uniform envelope second-moment bound from [the compactness route](compactness-route.md#lattice-moment-inequality) is already sufficient.

The constants in (5)–(8) depend on \(\eta\). These statements fix \(\eta>0\) before sending \(a\) to zero; they assert no uniform estimate as \(\eta\downarrow0\).

## Limit theorem

The following general finite-dimensional lemma supplies the needed passage to the limit.

**Lemma.** Suppose \((X_k,U_k)\Rightarrow(X,U)\) jointly and \(\{|U_k|^2\}\) is uniformly integrable. For fixed \(\eta>0\), set

\[
\bar p_k(z)=\mathbb E\varphi_\eta(z-X_k),\qquad
\bar q_k(z)=
\mathbb E\left[
\frac{U_k\cdot(z-X_k)}{\eta^2}\varphi_\eta(z-X_k)
\right].
\]

Define \(p,\bar q\) by the corresponding limit variables. Then

\[
\frac{\bar q_k}{\sqrt{\bar p_k}}
\longrightarrow\frac{\bar q}{\sqrt p}
\quad\hbox{strongly in }L^2(\mathbb R^m).
\tag{9}
\]

**Proof.** Bounded Gaussian derivatives and first-moment uniform integrability give locally uniform convergence of \(\bar p_k,\bar q_k\). The limit \(p\) is strictly positive, so the weighted quotient converges on every compact set. For the tail, Gaussian conditional Jensen gives

\[
\int_{|z|>R}\frac{\bar q_k(z)^2}{\bar p_k(z)}\,dz
\le\eta^{-2}
\mathbb E\left[(U_k\cdot G)^2;\ |X_k+\eta G|>R\right].
\tag{10}
\]

Split the event between \(|X_k|>R/2\) and \(|G|>R/(2\eta)\). Gaussian independence bounds the first contribution by \(\mathbb E[|U_k|^2;|X_k|>R/2]\), which tends to zero uniformly by tightness of \(X_k\) and uniform integrability of \(|U_k|^2\). The second is bounded by a uniform second moment of \(U_k\) times a Gaussian tail moment. The same estimates apply to the limit, proving (9).

For the Ising sequence, let
\[
X=(\Phi(f_j))_j,\qquad U=(\Phi(T_vf_j))_j.
\]
The proposed joint field and moment convergence implies \((X_a,U_a)\Rightarrow(X,U)\), and fourth-moment bounds imply the lemma's uniform integrability. Define

\[
p(z)=\mathbb E\varphi_\eta(z-X),\qquad
j(z)=\mathbb E[U\varphi_\eta(z-X)],\qquad
q(z)=-\operatorname{div}j(z).
\]

By (4)–(5), the difference between \(q_a/\sqrt{p_a}\) and its main term \(\bar q_a/\sqrt{p_a}\) has \(L^2\) norm at most \(\|R_a\|_2\). Combining this with (9) proves

\[
\boxed{
\frac{q_a}{\sqrt{p_a}}\longrightarrow\frac q{\sqrt p}
\ \hbox{in }L^2,\qquad
\mathcal I_{a,\eta}\longrightarrow
\mathcal I_\eta:=\int\frac{(\operatorname{div}j)^2}{p}<\infty.
}
\tag{11}
\]

Only convergence, moment control, and the finite spin identity enter here. No Euclidean rotation or conformal invariance is used.

The limit has a direct interpretation: the positive density
\(p_t(z)=\mathbb E\varphi_\eta(z-X-tU)\)
has derivative \(q\) at \(t=0\). Thus \(\mathcal I_\eta\) measures the first-order response of the smoothed finite-dimensional law to the proposed field transformation.

## What vanishing means

Let \(\nu(B)=\mathbb E[U\,\mathbf1_{\{X\in B\}}]\), a finite vector measure. Then \(j=\nu*\varphi_\eta\). With Fourier convention \(\widehat q(t)=\int e^{it\cdot z}q(z)\,dz\),

\[
\widehat q(t)=
i e^{-\eta^2|t|^2/2}\,
t\cdot\mathbb E[Ue^{it\cdot X}].
\tag{12}
\]

Since the Gaussian multiplier never vanishes,

\[
\mathcal I_\eta=0
\quad\Longleftrightarrow\quad
\mathbb E[U\cdot\nabla\psi(X)]=0
\ \hbox{for every }\psi\in C_c^\infty(\mathbb R^m)
\]

\[
\quad\Longleftrightarrow\quad
t\cdot\mathbb E[Ue^{it\cdot X}]=0
\ \hbox{for every }t\in\mathbb R^m.
\tag{13}
\]

Vanishing for one fixed positive \(\eta\) is equivalent to vanishing for every fixed positive \(\eta\). There is no need to remove the Gaussian smoothing.

For this Ising family, the Gaussian/Wick upper bound and an envelope variance bound supply exponential moments of every fixed smear and every finite linear combination. They also supply \(\mathbb E[|U|e^{r|X|}]<\infty\) for every fixed \(r>0\), by Cauchy–Schwarz. Hence (13) is equivalent to

\[
\mathbb E[U\cdot\nabla P(X)]=0
\quad\hbox{for every polynomial }P.
\tag{14}
\]

To see the converse direction explicitly, take \(P(x)=(t\cdot x)^{k+1}/(k+1)\). Equation (14) annihilates every coefficient of
\(\mathbb E[(t\cdot U)e^{it\cdot X}]\);
the exponential moment justifies the series. Existence of all moments alone would not justify this converse for an arbitrary probability law; the Ising exponential bound matters.

There is also a finite-\(a\) quantitative sufficient bound. For a polynomial \(P\), let

\[
Q=e^{-\eta^2\Delta_z/2}P,
\]

where this series terminates because the Laplacian lowers polynomial degree. Gaussian averaging gives
\(\mathbb E_GQ(X_a+\eta G)=P(X_a)\). Therefore

\[
|\mathbb E[W_aP(X_a)]|
\le
\left(\mathbb E Q(Z_a)^2\right)^{1/2}
\mathcal I_{a,\eta}^{1/2}.
\tag{15}
\]

The moment factor is uniformly bounded under the Ising hypotheses. Thus \(\mathcal I_{a,\eta}\to0\) implies every required polynomial inserted cancellation. Conversely, under the joint limit and exponential bounds above, convergence of all polynomial inserted cancellations to zero implies \(\mathcal I_{a,\eta}\to0\), by the lattice product-error estimate, (11), and (14). This is an equivalence after the field limit has been obtained; it is not an additional symmetry theorem.

## Rotation specialization

There is a concrete finite-dimensional interpretation when the chosen tests satisfy \(T_v f=Jf\) for a skew matrix \(J\), so \(U=JX\). For example, the tests \(f_1(y)=y_1\rho(|y|^2)\), \(f_2(y)=y_2\rho(|y|^2)\), with a smooth compact radial envelope, form such a pair for rotations in the first two coordinates.

Differentiating the Gaussian convolution gives
\(\mathbb E[X\varphi_\eta(z-X)]=zp(z)+\eta^2\nabla p(z)\).
Skew symmetry annihilates the trace term and the contraction with the Hessian, so

\[
q(z)=-\operatorname{div}(Jz\,p(z))
=-(Jz)\cdot\nabla p(z),
\qquad
\mathcal I_\eta=
\int |(Jz)\cdot\nabla\log p(z)|^2p(z)\,dz.
\]

Thus the limiting quantity is the squared angular derivative of the smoothed log density. This formula alone does not make that derivative vanish; the rotational corollary below supplies this conclusion under its additional covariance hypothesis.

## Scope of the bound

Uniform boundedness in (8) does not imply vanishing. As a finite-dimensional comparison, take
\[
X\sim N(0,\operatorname{diag}(\lambda_1,\lambda_2)),
\qquad
U=\begin{pmatrix}0&-1\\1&0\end{pmatrix}X.
\]
Direct Gaussian calculation gives
\[
\mathcal I_\eta=
\frac{(\lambda_1-\lambda_2)^2}
{(\lambda_1+\eta^2)(\lambda_2+\eta^2)}.
\tag{16}
\]
All relevant moments are bounded, but the rotational response is nonzero if \(\lambda_1\ne\lambda_2\).

Even isotropic covariance and a finite rotation group do not force (13). For independent symmetric signs \(X_1,X_2\), set \(U=(-X_2,X_1)\). This law has covariance \(I_2\) and the square's rotation/reflection symmetries, but
\[
t\cdot\mathbb E[Ue^{it\cdot X}]
=i\left[t_2\sin t_1\cos t_2-t_1\sin t_2\cos t_1\right]
\]
is not identically zero. These are comparison examples for the logical inference, not counterexamples to the fixed critical Ising model.

Increasing the noise gives a data-processing inequality:
\(\mathcal I_{a,\eta_2}\le\mathcal I_{a,\eta_1}\) when \(\eta_2\ge\eta_1\).
Indeed \(Z_{\eta_2}\) can be obtained by adding independent Gaussian noise to \(Z_{\eta_1}\), and conditional expectation contracts the \(L^2\) norm of the score. Large noise can therefore hide the response. In the limiting formula, \(\mathcal I_\eta\le\eta^{-2}\mathbb E|U|^2\) tends to zero as \(\eta\to\infty\) even without symmetry. A test with \(\eta=\eta(a)\to\infty\) would be insufficient.

## Rotational corollary under covariance convergence

Use the exact critical free state and fix \(c>0\), \(\Delta\in(1/2,1)\). Assume only that the pure-power fields \(\Phi_a(f)=c a^{3-\Delta}\sum_x\sigma_xf(ax)\) have a finite nonzero full covariance limit:

\[
\mathbb E[\Phi_a(f)\Phi_a(g)]\longrightarrow Q(f,g)
\quad\text{for every real }f,g\in\mathcal S(\mathbb R^3),
\qquad Q\ne0.
\tag{17}
\]

Fix a finite list \(f_1,\ldots,f_m\in C_c^\infty\), a noise scale \(\eta>0\), and a genuine rotation vector field \(v_{\rm rot}(x)=\Omega(x-x_0)\), where \(\Omega\) is a fixed real skew matrix and \(x_0\) is fixed. Choose \(v\in C_c^\infty\) equal to \(v_{\rm rot}\) on an open neighborhood of the union of the probe supports. The probes may overlap or be linearly dependent. Define \(p_a,q_a,\mathcal I_{a,\eta}\) using this cutoff as in (2). Then

\[
\boxed{\qquad
\frac{q_a}{\sqrt{p_a}}\longrightarrow0
\quad\text{strongly in }L^2(\mathbb R^m),
\qquad
\mathcal I_{a,\eta}\longrightarrow0.
\qquad}
\tag{18}
\]

**Proof.** The [homogeneous covariance bridge](homogeneous-spectral-density.md) and [mirror radiality](mirror-radiality.md) identify \(Q\) with the global contact-free covariance \(A|x-y|^{-2\Delta}\), for some \(A>0\). The one-test bound in [the compactness theorem](compactness-route.md) gives tightness of the pure-power field family and uniform moments of every fixed Schwartz smear. Every sequence \(a_k\downarrow0\) therefore has a law-convergent subsequence with convergence of all mixed moments. Every such tangent \(\Phi\) has the same Riesz covariance and inherits the polynomial mirror positivity and pairing bound. The all-order rotation theorem makes its entire law rotationally invariant; inherited translations allow the center \(x_0\).

The smooth extension of \(A_a^Tf_j\), formed using the central differences before lattice restriction, differs from \(T_vf_j\) by \(O(a^2)\) in every Schwartz seminorm, on a common compact support. The common variance bound and pairing inequality consequently give \(\|\Phi_a(A_a^Tf_j-T_vf_j)\|_{L^4}=O(a^2)\). Along the extracted subsequence,

\[
(X_a,U_a)\Rightarrow(X,U),\qquad
X=(\Phi(f_j))_j,\quad U=(\Phi(T_vf_j))_j,
\qquad
\sup_{0<a<a_0}\mathbb E\bigl(|X_a|^4+|U_a|^4\bigr)<\infty
\quad\text{for some }a_0>0.
\]

Because the cutoff equals the rotation near every probe support, \(T_vf_j=-v_{\rm rot}\cdot\nabla f_j\) everywhere. Let \(\rho_t(x)=x_0+e^{t\Omega}(x-x_0)\), and set \(X(t)=(\Phi(f_j\circ\rho_{-t}))_j\). Rotation invariance gives \(X(t)\stackrel{\rm law}=X\), while Schwartz differentiability and the covariance bound give \(X'(0)=U\) in \(L^2\). The bounded first and second derivatives of the Gaussian density justify differentiation under expectation. Thus the limiting numerator in (11) satisfies

\[
q(z)=\left.\frac{d}{dt}\mathbb E\varphi_\eta(z-X(t))\right|_{t=0}=0.
\]

The tail passage in the strong norm theorem is uniform even though different subsequences may have different limiting densities. Indeed, its estimate (10) and the displayed fourth-moment bound imply

\[
\begin{aligned}
\int_{|z|>R}\frac{\bar q_a(z)^2}{p_a(z)}\,dz
&\le\eta^{-2}\left(
\mathbb E[|U_a|^2;\ |X_a|>R/2]
+\mathbb E|U_a|^2\,
\mathbb E[|G|^2;\ |G|>R/(2\eta)]\right)\\
&\le C_\eta\left(R^{-2}
+\mathbb E[|G|^2;\ |G|>R/(2\eta)]\right).
\end{aligned}
\tag{19}
\]

The first tail uses Cauchy–Schwarz and \(\mathbb P(|X_a|>R/2)\le16R^{-4}\mathbb E|X_a|^4\). The right side of (19) tends to zero uniformly over all sufficiently small meshes. The difference between the true weighted score and this main term has full \(L^2\) norm at most \(C_{\eta,f,v,c}a^{3-2\Delta}\), by (5), and also tends to zero. Hence (11) proves (18) along every extracted subsequence. If the full-family norm stayed bounded away from zero on some mesh sequence, extracting such a subsequence would contradict this conclusion. This proves (18) without uniqueness of the field law, its higher moments, or the observation density.

Equation (15) now also gives every polynomial inserted rotational cancellation for the same fixed probe family. The cutoff may be chosen separately for each family; its exact irrelevance outside a neighborhood of these supports was proved after (2). This is no assertion of cancellation for probes outside that rotation patch. The noise level and number of probes stay fixed before \(a\downarrow0\); no bound uniform as \(\eta\downarrow0\) or as the probe dimension grows is claimed. Neither a global raw-score estimate nor a special-conformal Ward identity follows from this corollary.

## Cancellation available now

There are restricted cancellations requiring no unknown continuous symmetry.

* If a lattice reflection leaves every probe \(f_j\) unchanged and sends \(A_a\) to \(-A_a\), the free state's reflection symmetry makes \(X_a\) even and \(W_a\) odd under that reflection. Then \(q_a(z)=0\) for every \(z\), exactly at each mesh. For example, use the \(1\)-\(2\) rotation generator with a radial compact cutoff, reflect the first coordinate, and take all probes even in that coordinate. Such probe families cannot test general rotational covariance.
* Conditional on the proposed field limit, the already established translation invariance makes (13) hold for translation generators with arbitrary compact probes. Conditional on the full pure-power limit, the exact scaling identity likewise gives dilation Ward identities. Equation (11) then proves projected-score cancellation for those generators. These are consequences of the [previous symmetry reduction](symmetry-reduction.md), not evidence for the missing generators.

The original norm estimates did not prove (13) for arbitrary rotation or special-conformal probes. The corollary above now supplies its rotational divergence cancellation under (17), using the additional all-order rotation theorem. Positivity, spin reversal, cubic symmetry, uniform moment bounds, and the finite bound (8) alone still do not supply that cancellation. The special-conformal instance of (13) remains unproved.

## Remaining estimate and review

Under the full covariance hypothesis (17), the rotational target is now settled by (18). The remaining special-conformal target is \(\mathcal I_{a,\eta}\to0\) for one fixed \(\eta>0\), for every finite list of compactly supported smooth probes, with the cutoff chosen separately outside each list's support. Without (17), the new rotational conclusion is not asserted for arbitrary existing tangents. Proving only boundedness, or verifying a probe family whose projected score vanishes by a lattice reflection, remains insufficient for the missing symmetry.

The original advance is the uniform ultraviolet control and the strong norm limit (11). They show that the projected quantity remains finite and detects the Ward response. The rotational corollary combines that theorem with a separately proved symmetry mechanism; the equivalence (13)–(15) alone does not prove the missing special-conformal response.

Independent agents checked the exact Gaussian sign, the skew-symmetry improvement in (5), Gaussian orthogonality in (8), the tail argument in (9), and the Fourier/polynomial equivalence. All displayed calculations are analytic; no numerical tolerance is used as evidence.

The later rotational corollary (17)–(19) passed complete written reviews by the research lead and compactness reviewer after certification of the all-order rotation theorem. Checks covered the covariance-only hypothesis, generator sign and approximation, the cutoff scope, uniform weighted tails, and full-family strong convergence without a unique limiting observation density. The fixed noise and probe dimensions, and the absence of any special-conformal conclusion, remain explicit.
