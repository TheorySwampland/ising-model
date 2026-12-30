# Bounded characteristic Ward traces along any existing spin tangent

Written 2026-10-06. This supplement keeps the actual critical three-dimensional nearest-neighbor Ising state and permits an arbitrary deterministic positive scalar normalizer. Along any subsequence on which its magnetization field already converges, the required spin moments and the separation from the auxiliary vector white noise follow automatically. The exact Ward score then has a controlled trace against bounded exponential insertions, including the Boolean commutator trace. No power normalization or conformal transformation law is assumed or deduced.

The moment argument uses the mechanisms already present in the read-only peer [endpoint-tightness-gaussian-alternative.md](https://github.com/TheorySwampland/ising-model/blob/21bffd256553e5c1d07b0ba5a71c80418b238a84/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/endpoint-tightness-gaussian-alternative.md) and [axial-cone-tangent-rotation.md](https://github.com/TheorySwampland/ising-model/blob/21bffd256553e5c1d07b0ba5a71c80418b238a84/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/axial-cone-tangent-rotation.md): labelled Ising pairing bounds, Paley--Zygmund, positive envelopes, and uniform integrability. The new purpose here is to remove the separate normalization and moment premises from the contact and Ward conclusions, conditional only on an already existing spin tangent. The original three notes retain their independently reviewed statements and hashes.

## 1. Conditional setting and the automatic normalization budget

Let
\[
X_a(g)=d_a\sum_{x\in\mathbb Z^3}g(ax)\sigma_x,\qquad d_a>0.
\tag{1}
\]
Suppose that along a sequence \(a\downarrow0\), these random tempered distributions converge in law in strong \(\mathcal S'\) to a random distribution \(U\). All statements below refer to this sequence. Neither its existence nor nontriviality is asserted here.

For completeness, the probabilistic consequences needed below are:
\[
\sup_a\mathbb E|X_a(g)|^p<\infty
\quad(g\in\mathcal S,\ 0<p<\infty),\qquad
d_a=O(a^2).
\tag{2}
\]
Every fixed joint Schwartz moment converges to the corresponding moment of \(U\).

Here is the short argument, with the full labelled pairing justification recorded in [automatic-spin-tangent-moments.md](automatic-spin-tangent-moments.md), §§1--4. For a nonnegative Schwartz function \(H\), the ferromagnetic Ising pairing bound gives
\[
\mathbb E X_a(H)^4\le3\big(\mathbb E X_a(H)^2\big)^2.
\]
If \(v_a=\mathbb E X_a(H)^2>0\), Paley--Zygmund therefore gives
\[
\mathbb P\big(|X_a(H)|>\sqrt{v_a/2}\big)\ge1/12.
\tag{3}
\]
Tightness of this scalar evaluation forces \(\sup_a v_a<\infty\). The all-order labelled pairing bound gives
\[
\mathbb E X_a(H)^{2k}\le(2k-1)!!\,v_a^k.
\tag{4}
\]
For finitely many signed Schwartz tests choose a fixed nonnegative Schwartz envelope \(H\) dominating their absolute values. Such an envelope can be built by a smooth locally finite annular partition with rapidly decreasing coefficients. Expanding even powers and using nonnegativity of zero-field spin correlations bounds each signed even moment by (4). Hölder controls products. Higher moment bounds give uniform integrability, so finite-dimensional law convergence yields all fixed joint moment convergence. Schwartz sums follow first by truncation at each fixed mesh; their coefficients are absolutely summable.

The normalizer bound uses an actual critical estimate, not a conjectured exponent. [Aizenman--Duminil-Copin, arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), Corollary 5.8, equation (5.39), at criticality where \(\xi=\infty\), gives
\[
G(x)=\mathbb E[\sigma_0\sigma_x]\ge
\frac{c}{(1+|x|)^2}.
\tag{5}
\]
Its proof combines the Simon inequality with MMS monotonicity; the stated nearest-neighbor hypotheses include the present model. Choose one fixed nonnegative compactly supported smooth \(H\) that is at least \(h_0>0\) on a physical ball. That ball contains at least \(c_1a^{-3}\) lattice sites; every pair of these sites has lattice separation at most \(c_2/a\). By positivity and (5),
\[
\operatorname{Var}X_a(H)
=d_a^2\sum_{x,y}H(ax)H(ay)G(x-y)
\ge c_3d_a^2a^{-4}.
\tag{6}
\]
Its bounded variance proves \(d_a\le Ca^2\). In particular
\[
d_a a^{-3/2}=O(a^{1/2})\longrightarrow0.
\tag{7}
\]

The companion infrared upper bound \(G(x)\le C/(1+|x|)\), equation (5.37) of that source, also gives
\(\operatorname{Var}X_a(g)\le C_gd_a^2a^{-5}\) for each fixed Schwartz test, by absolute values and summation of the kernel. If \(U\) is nonzero, one test has positive limiting variance, since its mean is zero and moments converge. Thus \(d_a\ge c_ga^{5/2}\) for small meshes on this sequence. These coarse bounds do not remove either endpoint, determine a power law, or identify a scaling dimension.

## 2. The exact exponential derivative and a deterministic estimate

Use the Boolean derivative and signed generator from [boolean-ward-consistency.md](boolean-ward-consistency.md):
\[
\partial_xF=\frac{F(\sigma)-F(\sigma^x)}{2\sigma_x},
\qquad L_AF=\sum_x(A\sigma)_x\partial_xF,
\qquad W_A=L_A^*1.
\]
For compactly supported smooth \(g\), put \(t_x=d_ag(ax)\). Direct calculation on the two values of \(\sigma_x\) gives the exact identity
\[
\boxed{\quad
\partial_xe^{iX_a(g)}
=e^{iX_a(g)}
\big[i\sin t_x\cos t_x+\sigma_x\sin^2t_x\big].
\quad}
\tag{8}
\]
Consequently \(\mathbb E[W_Ae^{iX_a(g)}]=\mathbb E[L_Ae^{iX_a(g)}]\) is an identity on bounded insertions. There is no Taylor expansion of the random variable \(X_a(g)\).

Fix a real parameter \(\Delta\) and a compactly supported smooth vector field \(v\). This \(\Delta\) specifies the test representation below; it need not be a dimension of \(U\). Let
\[
A_a(v)=\tfrac12\sum_\mu(V_\mu D_{\mu,a}+D_{\mu,a}V_\mu)
+\operatorname{diag}\big[(\Delta/3-1/2)\operatorname{div}v\big],
\]
\[
T_vg=-v\cdot\nabla g+(\Delta/3-1)(\operatorname{div}v)g.
\tag{9}
\]
The central differences use physical mesh \(a\). As proved in the companion note, \(A_a(v)^Tg=T_vg+O(a^2)\) with derivative-controlled smooth remainders.

For \(0<d_a\le1\), (8) and the actual skew pairing give the deterministic bound
\[
\boxed{
\left|L_{A_a(v)}e^{iX_a(g)}
-iX_a(T_vg)e^{iX_a(g)}\right|
\le C\left(\frac{d_a}{a}+\frac{d_a^2}{a^3}
+\frac{d_a^3}{a^3}\right).
}
\tag{10}
\]
It holds for every spin configuration. In particular it needs no spin moment hypothesis.

To see each cancellation explicitly, write \(p_x=\sin t_x\cos t_x\) and \(r_x=\sin^2t_x\). The first term of (8) is \(i e^{iX_a(g)}\sum_x(A\sigma)_xp_x\). The sampled smooth function \(p-d_ag\), together with its fixed-order derivatives, is \(O(d_a^3)\). Moving \(A\) onto it gives an \(O(d_a^3a^{-3})\) sum. Moving \(A\) onto \(d_ag\) and using (9) gives the main term and error \(O(d_a/a)\).

For the second term, split \(A=K+D\), with \(K^T=-K\) and \(D\) diagonal. Then
\[
\sum_x r_x\sigma_x(K\sigma)_x
=\frac12\sum_{x,y}K_{xy}(r_x-r_y)\sigma_x\sigma_y.
\tag{11}
\]
Here \(K_{xy}=O(a^{-1})\), neighbor differences of \(r\) are \(O(ad_a^2)\), and only \(O(a^{-3})\) bonds contribute. This gives \(O(d_a^2a^{-3})\), as does the diagonal. Estimating the site terms separately would lose this factor \(a\).

At any fixed \(a\), all quantities in (8)--(11) involve finitely many spins. Their finite free-box Ward identities therefore pass to the specified infinite free state by local spin convergence. A compact cutoff of a conformal vector field may be chosen equal to that vector field on a neighborhood of the probe supports; changing it outside the needed stencil neighborhood has no effect on the inserted generator. No uncut infinite score is used.

## 3. The limiting characteristic Ward trace and the contact order

Combining (2) with (10) makes the deterministic error \(O(a)\). Uniform integrability from §1 then yields
\[
\boxed{
\lim_{a\to0}\mathbb E\!\left[W_{A_a(v)}e^{iX_a(g)}\right]
=i\,\mathbb E\!\left[U(T_vg)e^{iU(g)}\right].
}
\tag{12}
\]
The right side is the directional derivative of the characteristic functional of \(U\) in the direction \(T_vg\). Its existence follows from the finite first moment proved in §1. Equation (12) identifies that derivative; it does not say that it is zero.

For the normalized contact score
\[
J_i(x)=\frac{\sigma_x-m_x}{1-m_x^2}
(\sigma_{x+e_i}-\sigma_{x-e_i}),\qquad
Z_{a,i}(f)=a^{3/2}\sum_xf(ax)J_i(x),
\]
the exact DLR identity is
\(\mathbb E[J_i(x)F]=\mathbb E[(\sigma_{x+e_i}-\sigma_{x-e_i})\partial_xF]\).
Use (8) in it. For \(F_x=f(ax)\sin^2t_x\), the entire quadratic term satisfies the exact bond identity
\[
\sum_xF_x\sigma_x(\sigma_{x+e_i}-\sigma_{x-e_i})
=\sum_x(F_x-F_{x+e_i})\sigma_x\sigma_{x+e_i}.
\tag{13}
\]
It is \(O(a^{-2}d_a^2)\). The linear term is treated by central summation by parts, with the same cubic sine remainder as above. Thus for compact smooth real \(f,g\),
\[
\boxed{
\frac{\mathbb E[Z_{a,i}(f)e^{iX_a(g)}]}{2a^{5/2}}
=-i\,\mathbb E\!\left[X_a(\partial_i(fg))e^{iX_a(g)}\right]
+O\left(\frac{d_a}{a}+\frac{d_a^2}{a^3}
+\frac{d_a^3}{a^3}\right).
}
\tag{14}
\]
The sign and factor two come from the central derivative:
\(\sum_x f_xg_x(\sigma_{x+e_i}-\sigma_{x-e_i})
=-2a\sum_x\sigma_xD_{i,a}(fg)_x\).

Along every tangent in §1, the right side of (14) converges to
\(-i\,\mathbb E[U(\partial_i(fg))e^{iU(g)}]\). This is a bounded-insertion version of the polynomial contact formula, with no separately assumed moment bounds.

By (7), the joint-independence condition in [vector-contact-white-noise.md](vector-contact-white-noise.md), Theorem 1, is automatic along this sequence. Its strong distribution theorem and the moments from §1 give
\[
(Z_a,X_a)\ \Longrightarrow\ (Z,U)
\quad\text{in strong }(\mathcal S')^4,
\tag{15}
\]
where \(Z\) is the positive-variance vector white noise there and is independent of \(U\). All fixed mixed Schwartz moments converge, by Hölder and uniform higher moments of both fields. Leading independence in (15) loses exactly the \(a^{5/2}\) contact order retained by (14); it does not remove that order.

## 4. A bounded-insertion commutator consequence

The same insertions also remove the separate exponent and moment premises from the already proved Boolean commutator estimate. Put \(A=A_a(v)\), \(B=A_a(w)\), \(C=BA-AB\), and
\[
\mathcal E_{A,B}F
=-2\sum_{x\ne y}\sigma_x
\big[(A\sigma)_xB_{yx}-(B\sigma)_xA_{yx}\big]\partial_x\partial_yF.
\]
The exact identity is \([L_A,L_B]=L_C+\mathcal E_{A,B}\).
For \(x\ne y\), applying (8) twice gives
\[
\partial_x\partial_ye^{iX_a(g)}
=e^{iX_a(g)}
\big[ip_x+\sigma_xr_x\big]\big[ip_y+\sigma_yr_y\big]
=-d_a^2g(ax)g(ay)e^{iX_a(g)}+O(d_a^3).
\tag{16}
\]
The last error is uniform in configurations and the relevant sites.

In the leading term, summing over \(y\ne x\) gives
\(\sum_{y\ne x}B_{yx}g(ay)=(K_a(w)^Tg)_x\).
The coefficient \(g(ax)(K_a(w)^Tg)_x\) is a uniformly smooth compact family. Pairing the remaining skew matrix as in (11), with a smooth coefficient in place of \(r\), bounds that part by \(Cd_a^2a^{-3}\). There are \(O(a^{-3})\) neighbor pairs in the remainder, and its matrix coefficient is \(O(a^{-2})\). Therefore the configurationwise estimate is
\[
\left|\mathcal E_{A,B}e^{iX_a(g)}\right|
\le C(d_a^2a^{-3}+d_a^3a^{-5}).
\tag{17}
\]
This is \(O(a)\) under the automatic bound \(d_a=O(a^2)\).

The companion commutator proof established that \(C\) has fixed range two, skew entries \(O(a^{-1})\), symmetric entries \(O(1)\), and
\[
C^Tg=T_{[w,v]}g+O(a^2),
\quad [w,v]=(w\cdot\nabla)v-(v\cdot\nabla)w.
\tag{18}
\]
The derivative-controlled Taylor remainder and the same pairing proof give (10) with \(A,T_v\) replaced by \(C,T_{[w,v]}\). For the \(O(1)\) symmetric part, the quadratic term is bounded directly by \(Cd_a^2a^{-3}\). Hence
\[
\lim_{a\to0}\mathbb E\big[[L_{A_a(v)},L_{A_a(w)}]e^{iX_a(g)}\big]
=i\,\mathbb E\big[U(T_{[w,v]}g)e^{iU(g)}\big].
\tag{19}
\]
Equivalently, the exact adjoint identity controls the combined score trace:
\[
\mathbb E\!\left[
W_A L_Be^{iX_a(g)}-W_B L_Ae^{iX_a(g)}
-W_Ce^{iX_a(g)}\right]=O(a).
\tag{20}
\]
The inner generators in (20) remain exact. Replacing them individually by continuum approximations before multiplying by the large raw scores is not justified by (10).

The sign in (18)--(19) is the inherited anti-representation convention:
\([T_v,T_w]=T_{[w,v]}\). These formulas supply consistency of the actual inserted response for any chosen \(\Delta\); they do not select a conformal weight or prove a Ward trace vanishes. In particular translation and cubic symmetries inherited by spin tangents are compatible with nonzero dilation or special-conformal traces. The new statements are controlled traces and contact identities conditional on an existing tangent, with the auxiliary white noise now requiring no extra normalization hypothesis.
