# A fixed longitudinal filter cannot produce the displacement field

Research date: 2026-10-08. The [contact-limit theorem](line-average-limit.md) and [all-order moment bound](line-moment-bound.md) concern either fixed component of the actual straight-twist vector. This note shows that adding any fixed finite linear combination of its longitudinal translates cannot repair the elementary displacement normalization. The statement covers lattice differences of every finite order. It does not cover transverse mixing, nonlinear local observables, coefficients depending on the mesh, or subtraction at the level of Schwinger functionals.

Write \(V(k)=V_i(k)\) for one fixed component, and let \(\chi_V>0\) be its proved finite susceptibility. For every real Schwartz function \(f\),

\[
Y_a(f)=\sqrt a\sum_{k\in\mathbb Z}f(ak)V(k)
\]

has the Gaussian contact limit of covariance \(\chi_V\int fg\), jointly for all finite families of tests and with every mixed moment. The uniform moment estimate also gives, for each finite \(p\),

\[
\|Y_a(f)\|_{L^p}\le C_p\sup_x(1+|x|)|f(x)|,
\qquad 0<a\le1.
\tag{1}
\]

The constants are independent of \(a\). This is the precise uniformity needed below; pointwise convergence for fixed tests alone would not justify a mesh-dependent finite-difference test.

## Filter theorem

Let \((b_j)_{j\in\mathbb Z}\) be a nonzero real sequence of finite support, independent of \(a\). Define

\[
F_b(k)=\sum_j b_jV(k+j),\qquad
\mu_\ell=\sum_j b_jj^\ell,
\qquad
m=\min\{\ell\ge0:\mu_\ell\ne0\}.
\tag{2}
\]

The integer \(m\) exists: if the support has \(s\) distinct indices, the Vandermonde matrix shows that vanishing of \(\mu_0,\ldots,\mu_{s-1}\) would force every \(b_j=0\).

Use the proposed displacement normalization for the elementary line probe,

\[
D_{a,b}(h)=a^{-1}\sum_{k\in\mathbb Z}h(ak)F_b(k),
\qquad h\in\mathcal S(\mathbb R;\mathbb R).
\tag{3}
\]

Then, jointly for every finite family of real Schwartz tests and with every mixed moment,

\[
\boxed{
a^{3/2-m}D_{a,b}(h)
\ \Longrightarrow\
\frac{(-1)^m\mu_m}{m!}\,Y(h^{(m)}).
}
\tag{4}
\]

Here \(Y\) is real white noise of intensity \(\chi_V\), so the limiting covariance for tests \(h,g\) is

\[
\chi_V\frac{\mu_m^2}{(m!)^2}
\int_{\mathbb R}h^{(m)}(x)g^{(m)}(x)\,dx.
\tag{5}
\]

For every nonzero real Schwartz \(h\), this variance is strictly positive. A Schwartz function with identically zero \(m\)-th derivative is a polynomial and hence zero; for \(m=0\), the assertion is immediate.

Consequently:

* If \(m=0\) or \(m=1\), \(D_{a,b}(h)\) is non-tight for every nonzero test, even after arbitrary deterministic centering.
* If \(m\ge2\), \(D_{a,b}(h)\to0\) in every finite \(L^p\), at rate \(O(a^{m-3/2})\). Every finite mixed moment tends to the corresponding zero-field moment.

Thus no nonzero fixed finite longitudinal linear filter produces a nondegenerate random displacement field under (3). Deterministic centering cannot change that conclusion. The possible contact fluctuation dimensions of these fixed descendants are \(m+1/2\), while the proposed displacement dimension is \(2\).

## Proof

All sums are absolutely convergent at fixed \(a\), because the spin observable is bounded, \(b\) has finite support, and \(h\) is Schwartz. Reindexing therefore gives the exact identity

\[
D_{a,b}(h)=a^{-1}\sum_k\left[\sum_jb_jh(ak-aj)\right]V(k)
=a^{m-3/2}Y_a(H_a),
\tag{6}
\]

where

\[
H_a(x)=a^{-m}\sum_jb_jh(x-aj).
\tag{7}
\]

Taylor expansion, with an integral remainder and the cancellations in (2), proves

\[
H_a\longrightarrow H:=\frac{(-1)^m\mu_m}{m!}h^{(m)}
\quad\text{in }\mathcal S(\mathbb R),
\qquad
\sup_x(1+|x|)|H_a(x)-H(x)|=O(a).
\tag{8}
\]

For clarity, every translated remainder samples \(h^{(m+1)}(x-taj)\), with \(0\le t\le1\) and \(j\) in one fixed finite set. Polynomial weights at \(x\) and \(x-taj\) are uniformly comparable for \(0<a\le1\). The same argument after any derivative and with any polynomial weight proves the full Schwartz assertion in (8).

By (1),

\[
\|Y_a(H_a)-Y_a(H)\|_{L^p}=O(a)
\tag{9}
\]

for every finite \(p\). Apply the already proved joint law and moment limit to the fixed tests \(H\). Slutsky's theorem gives joint convergence in law. Hölder's inequality, (1), and (9) transfer convergence of every mixed moment from the fixed tests to the moving tests. Equations (6)–(8) prove (4)–(5).

If \(m\ge2\), (1) and (8) imply

\[
\|D_{a,b}(h)\|_{L^p}
\le C_{p,h,b}a^{m-3/2}\longrightarrow0.
\tag{10}
\]

For \(m=0\) or \(1\), put \(\varepsilon_a=a^{3/2-m}\downarrow0\) and \(Z_a=Y_a(H_a)\). Then \(Z_a\) converges to a non-atomic nondegenerate Gaussian. A standard consequence of convergence to a continuous distribution is

\[
\sup_{x\in\mathbb R}
\mathbb P\bigl(|Z_a-x|\le\delta_a\bigr)\longrightarrow0
\quad\text{whenever }\delta_a\downarrow0.
\tag{11}
\]

One direct proof uses tightness to restrict interval centers to a compact set; any subsequence with a nonvanishing interval mass then has a convergent sequence of centers, and the Portmanteau inequality would give a positive atom in the limiting law. For any deterministic real centering \(c_a\) and any fixed \(M<\infty\), (6) and (11) give

\[
\boxed{
\mathbb P\bigl(|D_{a,b}(h)-c_a|\le M\bigr)
\le\sup_x\mathbb P\bigl(|Z_a-x|\le M\varepsilon_a\bigr)
\longrightarrow0.
}
\tag{12}
\]

This proves the asserted non-tightness, including arbitrary deterministic centering. Taking a nonzero \(h\in C_c^\infty\) rules out tightness as an ordinary random distribution in either \(\mathcal D'\) or \(\mathcal S'\): evaluation at that fixed test is continuous. For \(m\ge2\), the conclusion is stated as finite-test \(L^p\) convergence; no distribution-space tightness theorem is needed or asserted here. \(\square\)

## Example and scope

For \(F_b(k)=V(k+1)-V(k)\), one has \(m=1\), \(\mu_1=1\). Its displacement-normalized smear has a fluctuation of order \(a^{-1/2}\), with \(\sqrt aD_{a,b}(h)\) tending to \(-Y(h')\). One longitudinal difference removes the leading white-noise term but leaves a divergent derivative of white noise at the requested normalization.

For \(F_b(k)=V(k+1)-2V(k)+V(k-1)\), one has \(m=2\), \(\mu_2=2\). The same normalization instead gives \(D_{a,b}(h)\to0\) at order \(a^{1/2}\), while \(a^{-1/2}D_{a,b}(h)\) tends to \(Y(h'')\).

## Mixing both components

The same non-tight-or-zero alternative holds for an arbitrary nonzero fixed finite filter

\[
F_b(k)=\sum_j\bigl[b_{j,x}V_x(k+j)+b_{j,y}V_y(k+j)\bigr].
\tag{13}
\]

Here \(m\) is the first order for which the vector moment \(\boldsymbol\mu_m=\sum_jj^m(b_{j,x},b_{j,y})\) is nonzero. This assertion does not assume joint Gaussianity of the two components.

Indeed the exact moving-test identity becomes

\[
a^{3/2-m}D_{a,b}(h)=Z_a
=Y_a^x(H_{a,x})+Y_a^y(H_{a,y}),
\qquad
H_{a,i}\longrightarrow\frac{(-1)^m\mu_{m,i}}{m!}h^{(m)}.
\tag{14}
\]

The componentwise moment bounds and the triangle inequality give \(\sup_a\mathbb E|Z_a|^p<\infty\) for every finite \(p\). The already proved diagonal covariance matrix, \(\mathbb E[V_x(k)V_y(\ell)]=0\), and scalar covariance convergence give

\[
\mathbb E Z_a^2\longrightarrow
\sigma_b^2:=\chi_V\frac{|\boldsymbol\mu_m|^2}{(m!)^2}
\|h^{(m)}\|_2^2>0
\tag{15}
\]

for nonzero \(h\). If \(m\ge2\), the uniform \(L^p\) bound immediately gives convergence to zero at the same rate as (10).

If \(m=0\) or \(1\), write again \(\varepsilon_a=a^{3/2-m}\downarrow0\). Let \(Z_a'\) be an independent copy of \(Z_a\). Their difference has variance tending to \(2\sigma_b^2\) and a uniformly bounded fourth moment. Paley–Zygmund applied to \((Z_a-Z_a')^2\) gives fixed numbers \(\delta>0\), \(r>0\), and \(a_0>0\), depending on the filter and test but not on the centering, such that

\[
\mathbb P(|Z_a-Z_a'|>r)\ge\delta,
\qquad 0<a<a_0.
\tag{16}
\]

For any deterministic \(c_a\) and fixed \(M\), choose \(a\) still smaller so that \(2M\varepsilon_a<r\). The triangle inequality and a union bound then imply

\[
\delta\le
\mathbb P\bigl(|D_{a,b}(h)-D_{a,b}'(h)|>2M\bigr)
\le2\mathbb P\bigl(|D_{a,b}(h)-c_a|>M\bigr).
\tag{17}
\]

This proves non-tightness under arbitrary deterministic centering. Unlike (12), it does not assert that every bounded interval has probability tending to zero, because no joint Gaussian limit of \(V_x,V_y\) is used. Applying the scalar-output statement to each row covers any fixed finite matrix-valued longitudinal filter as well: every nonzero row either fails tightness or tends to zero at this normalization.

The theorem narrows the operator-matching problem: fixed longitudinal linear improvements of the elementary vector, including mixing its two components, cannot supply the missing displacement operator. A candidate must use additional structure, such as transverse or nonlinear operator mixing, mesh-dependent renormalization, or a precisely defined contact-renormalized Schwinger functional. Those possibilities remain open. No statement here concerns the original three-dimensional bulk spin field's normalization or non-Gaussianity.

## Review

The proof uses the previously audited scalar contact theorem and all-order moment estimate without rerunning their verification. Independent [review](../msg/longitudinal-filter-review.md) passed the moving-test reduction, exact normalization, deterministic-centering argument, and the matrix-filter extension without a joint Gaussian assumption. The separate [finite-energy theorem](local-noise-obstruction.md) covers all fixed single-slice observables, including transverse and nonlinear mixing. The later [finite-word theorem](local-coboundary-obstruction.md) extends the non-tight-or-zero classification to every fixed finite-range local function, while the present result retains its more specific derivative-of-white-noise limit and all-moment normalization.
