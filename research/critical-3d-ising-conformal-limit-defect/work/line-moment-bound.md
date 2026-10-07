# Exponential moment control for one line component

Research date: 2026-10-08. This note proves an all-order bound for the actual straight-twist component \(V_x\). The exact transverse quarter-turn transfers the entire scalar-process statement to \(V_y\) separately. It uses the spatial fold and allocation FKG theorem in [replica-localization.md](replica-localization.md), the normalized signed raw-moment comparison, and the ferromagnetic Gaussian moment inequality. The bound is uniform in finite free symmetric boxes and passes to the canonical infinite critical signed state.

Set

\[
v=\frac{\sinh(2\beta_c)}q,\qquad
\mathcal B=4K_{\rm IR}^2\left(\frac{\pi^2}{3}-1\right),
\qquad
B_*=2v\sqrt{\mathcal B}
=4vK_{\rm IR}\sqrt{\frac{\pi^2}{3}-1}.
\tag{1}
\]

Here \(K_{\rm IR}\ge1\) is the established homogeneous spin two-point constant. For a finite real weight sequence \(w=(w_j)\), write \(X(w)=\sum_jw_jV_x(j)\).

## Moment theorem

For every integer \(m\ge1\),

\[
\boxed{\mathbb E X(w)^{2m}
\le[(2m-1)!!]^2\,B_*^{2m}\|w\|_2^{2m}.}
\tag{2}
\]

The law of \(X(w)\) is symmetric. In particular, for \(|t|B_*\|w\|_2<1\),

\[
\boxed{
\mathbb E\cosh(tX(w))
\le\frac1{\sqrt{1-t^2B_*^2\|w\|_2^2}},
\qquad
\mathbb E e^{|t||X(w)|}
\le\frac2{\sqrt{1-t^2B_*^2\|w\|_2^2}}.}
\tag{3}
\]

These bounds extend to every \(w\in\ell^2(\mathbb Z)\), with \(X(w)\) defined by the \(L^2\) limit of finite sums; in fact those sums converge in every finite \(L^p\).

Thus for every real Schwartz function \(f\) and

\[
Z_a(f)=\sqrt a\sum_{j\in\mathbb Z}f(aj)V_x(j),\qquad 0<a\le1,
\tag{4}
\]

all moments are uniformly integrable. Combining this with the proved [one-component weighted central limit theorem](line-average-limit.md) gives convergence of every mixed Schwartz moment. The theorem is about one component of this fixed-lattice line process at a contact normalization; it does not assert a joint Gaussian limit for the two vector components or a displacement-field scaling limit.

## Folded insertion

Use the notation of the exact fold. At each folded site \(a\), the two spins are \(\sigma_a,\tau_a\), and

\[
s_a=(\sigma_a+\tau_a)/2,\qquad
d_a=(\sigma_a-\tau_a)/2.
\]

For the two folded endpoints \(p_j,q_j\) at longitudinal slice \(j\),

\[
V_x(j)=v(s_{p_j}d_{q_j}+d_{p_j}s_{q_j}).
\tag{5}
\]

Conditional on the allocation \(\mathcal A=\{a:s_a\ne0\}\), the nonzero \(s\) and \(d\) spins are independent zero-field ferromagnets on the induced graphs \(\mathcal A\) and \(\mathcal A^c\). The allocation law satisfies FKG, even though its modular field has both signs.

Consider a product of \(2m\) insertions in (5), with repeated longitudinal labels allowed. Each of its \(2^{2m}\) orientation terms has precisely \(2m\) factors of \(s\) and \(2m\) factors of \(d\). Write one term as

\[
\prod_{r=1}^{2m}s_{a_r}\prod_{r=1}^{2m}d_{b_r},
\qquad
\{a_r,b_r\}=\{p_{j_r},q_{j_r}\}.
\tag{6}
\]

Let \(A_{\rm all}\) be the set of all sites appearing among the \(a_r\), and \(A_{\rm odd}\) the subset appearing with odd multiplicity. Its conditional \(s\)-moment is

\[
f(\mathcal A)=
\mathbf1_{\{A_{\rm all}\subset\mathcal A\}}
\left\langle\prod_{a\in A_{\rm odd}}s_a
\right\rangle_{H[\mathcal A],\,2\beta_c}.
\tag{7}
\]

It is nonnegative and increasing in \(\mathcal A\): the correlation is an even spin product, and adding vertices and positive couplings can only increase it. Likewise the corresponding conditional \(d\)-moment \(g(\mathcal A)\) is nonnegative and decreasing.

The occupancy indicator in (7) must retain every touched site, including even multiplicities. For example \(s_a^2=\mathbf1_{\{a\in\mathcal A\}}\), not \(1\). If a site occurs in both colors in (6), the term vanishes, and the same bounds remain valid.

Conditional independence and allocation FKG therefore give the general mixed-color inequality

\[
0\le
\mathbb E\left[\prod_rs_{a_r}\prod_rd_{b_r}\right]
=\mathbb E[f(\mathcal A)g(\mathcal A)]
\le\mathbb E\prod_rs_{a_r}\ \mathbb E\prod_rd_{b_r}.
\tag{8}
\]

This is the all-even-order extension of the two-pair argument in the spatial-folding note.

## Gaussian bound for each color

For a zero-field finite Ising ferromagnet, the Gaussian correlation inequality says

\[
\left\langle\prod_{r=1}^{2m}\sigma_{x_r}\right\rangle_+
\le
\sum_{\pi\in\mathcal P_2(2m)}
\prod_{\{r,\ell\}\in\pi}G_+(x_r,x_\ell).
\tag{9}
\]

It is the classical Newman inequality; a primary statement and proof on arbitrary finite graphs appear in [Lis, arXiv:2009.12131v2, §6, Proposition 20](https://arxiv.org/pdf/2009.12131), specialized to zero four-spin coupling. Its use here does not require planarity.

For completeness, its positive-current proof is short. For a distinct even source set \(S\), choose \(x\in S\). In the union of currents with sources \(S\) and \(\varnothing\), the component of \(x\) contains another source. Hence the indicators that \(x\) connects to \(y\in S\setminus\{x\}\) sum to at least one. Switching each such event gives

\[
Z_S Z_\varnothing
\le\sum_{y\in S\setminus\{x\}}Z_{\{x,y\}}Z_{S\setminus\{x,y\}}.
\]

Divide by \(Z_\varnothing^2\) and induct on \(|S|\) to obtain (9). If two insertion labels coincide, cancel that pair in the spin product and retain on the right only pairings that pair those two labels; their factor is \(G_+(x,x)=1\). Induction therefore covers repeated labels too.

Now expand a marginal color moment in (8) using \(s=(\sigma+\tau)/2\) or \(d=(\sigma-\tau)/2\). There are \(2^{2m}\) terms, each with coefficient of absolute value \(2^{-2m}\). The inverse fold turns each into a product of original signed spins at plaquette corners, with a possible overall gauge sign. The normalized signed raw-moment comparison bounds its absolute expectation by the corresponding free ferromagnetic spin moment. Apply (9), then ferromagnetic domain monotonicity to replace its pair factors by the infinite critical \(G_c\).

If the two physical corners belong to slices \(j\) and \(k\), their distance in the sup norm is at least \(|j-k|\). The convenient dominating kernel is

\[
K(n)=\frac{2K_{\rm IR}}{1+|n|}.
\tag{10}
\]

For \(n\ne0\), this dominates \(K_{\rm IR}/|n|\); at \(n=0\), it dominates every spin two-point function since \(K_{\rm IR}\ge1\). Define the labelled pairing sum

\[
\mathcal W_K(j_1,\ldots,j_{2m})
=\sum_{\pi\in\mathcal P_2(2m)}
\prod_{\{r,\ell\}\in\pi}K(j_r-j_\ell).
\tag{11}
\]

Each marginal color moment in (8) is at most \(\mathcal W_K\). There is no extra color-expansion factor because the \(2^{2m}\) terms cancel \(2^{-2m}\). Summing the orientation terms gives

\[
\boxed{0\le\mathbb E\prod_{r=1}^{2m}V_x(j_r)
\le(2v)^{2m}\mathcal W_K(j_1,\ldots,j_{2m})^2.}
\tag{12}
\]

The proof is first made in finite free symmetric boxes. Every bound is uniform in box size; local convergence to the unique straight-twist state passes the inequality for each fixed tuple. Odd insertion moments vanish because exchanging the folded layers reverses every \(V_x(j)\).

## Gaussian bilinear comparison

The kernel in (10) is positive semidefinite:

\[
K(n)=2K_{\rm IR}\int_0^1r^{|n|}\,dr,
\tag{13}
\]

and \(r^{|n|}\) is the covariance kernel of a stationary Gaussian autoregressive process for \(0\le r<1\). Thus there exist independent centered real Gaussian processes \(g,h\) with covariance \(K\). Wick's formula gives

\[
\mathbb E\prod_{r=1}^{2m}g_{j_r}h_{j_r}
=\mathcal W_K(j_1,\ldots,j_{2m})^2.
\]

The insertion moments on the left of (12) are nonnegative. Expanding a finite weighted power, replacing its weight product by the product of absolute weights, and applying (12) proves

\[
\boxed{\mathbb E X(w)^{2m}
\le(2v)^{2m}
\mathbb E\left(\sum_j|w_j|g_jh_j\right)^{2m}.}
\tag{14}
\]

The Gaussian processes are an auxiliary moment comparison, not a proposed microscopic description of the defect.

For the finite support \(J\) of \(w\), let \(K_J\) be the covariance matrix and set

\[
A=K_J^{1/2}\operatorname{diag}(|w_j|)K_J^{1/2}.
\]

The Gaussian bilinear form \(Y=\sum_j|w_j|g_jh_j\) has the law

\[
Y=\sum_r\lambda_r\xi_r\eta_r,
\tag{15}
\]

where \(\lambda_r\ge0\) are the eigenvalues of \(A\) and \(\xi,\eta\) are independent standard Gaussian vectors. Its squared Hilbert–Schmidt norm obeys

\[
\begin{aligned}
\sum_r\lambda_r^2
&=\sum_{i,j}|w_iw_j|K(i-j)^2\\
&\le\left(\sum_{n\in\mathbb Z}K(n)^2\right)\|w\|_2^2
=\mathcal B\|w\|_2^2.
\end{aligned}
\tag{16}
\]

The inequality is Young's convolution inequality applied to the nonnegative sequence \(|w|\); the sum is

\[
\sum_nK(n)^2
=4K_{\rm IR}^2\left[1+2\sum_{n\ge1}(1+n)^{-2}\right]
=4K_{\rm IR}^2(\pi^2/3-1).
\]

Conditioning on \(\eta\) in (15), followed by Minkowski in \(L^m\), gives

\[
\begin{aligned}
\mathbb EY^{2m}
&=(2m-1)!!\,\mathbb E\left(\sum_r\lambda_r^2\eta_r^2\right)^m\\
&\le[(2m-1)!!]^2\left(\sum_r\lambda_r^2\right)^m.
\end{aligned}
\tag{17}
\]

Equations (14), (16), and (17) prove (2). No hypercontractivity theorem is needed.

All Gaussian matrices above act on the finite support \(J\). No bounded infinite convolution operator with kernel \(K\) is assumed; that kernel is not in \(\ell^1(\mathbb Z)\). The exact finite Gaussian moment-generating function is

\[
\mathbb E e^{tY}=\det(I-t^2A^2)^{-1/2}.
\tag{18}
\]

For \(t^2\sum_r\lambda_r^2<1\), the elementary inequality \(\prod_r(1-x_r)\ge1-\sum_rx_r\), with \(x_r=t^2\lambda_r^2\), bounds this by \((1-t^2\sum_r\lambda_r^2)^{-1/2}\). Equivalently, sum (2) in the nonnegative \(\cosh\) series, using

\[
\sum_{m\ge0}\frac{[(2m-1)!!]^2}{(2m)!}z^{2m}
=(1-z^2)^{-1/2}.
\]

Monotone convergence justifies the series and yields the first inequality in (3); \(e^{|x|}\le2\cosh x\) gives the second.

## Infinite weight and uniform integrability

Apply (2) to differences of finite truncations of any \(w\in\ell^2\). They form a Cauchy sequence in every even \(L^{2m}\), hence define the same limit \(X(w)\) in all these spaces. The moment bound passes by norm convergence. The exponential bound passes by almost-sure subsequences and Fatou's lemma. Symmetry passes through convergence in law.

For a Schwartz \(f\), (4) is already absolutely convergent at every fixed \(a>0\), because \(V_x\) is bounded and \(\sum_j|f(aj)|<\infty\). It agrees with this \(L^2\) construction. Put

\[
M_f=\sup_{x\in\mathbb R}(1+|x|)|f(x)|.
\]

Monotonicity of \((1+x)^{-2}\) gives

\[
a\sum_{j\in\mathbb Z}|f(aj)|^2
\le M_f^2\left[a+2a\sum_{j\ge1}(1+aj)^{-2}\right]
\le3M_f^2,\qquad 0<a\le1.
\tag{19}
\]

Define \(R_f=B_*\sqrt3\,M_f\). Uniformly in \(0<a\le1\),

\[
\boxed{\mathbb E e^{|t||Z_a(f)|}
\le\frac2{\sqrt{1-t^2R_f^2}},
\qquad |t|R_f<1.}
\tag{20}
\]

In particular every power \(|Z_a(f)|^p\) is uniformly integrable. This conclusion is quantitative and does not assume that a limit is Gaussian.

## Upgrade of the one-component limit

Let

\[
\chi_V=\sum_{n\in\mathbb Z}C_V(|n|)\in(0,\infty).
\tag{21}
\]

Its finiteness follows from the folding product bound and its positivity from \(C_V(0)=v^2/2>0\). The [weighted one-component central limit theorem](line-average-limit.md), whose shared-block and Schwartz-smearing steps were independently reviewed, identifies the finite-dimensional law limit of (4) as centered real white noise of intensity \(\chi_V\):

\[
\bigl(Z_a(f_1),\ldots,Z_a(f_r)\bigr)
\ \Longrightarrow\
\bigl(Z(f_1),\ldots,Z(f_r)\bigr),\qquad
\mathbb E[Z(f)Z(h)]=\chi_V\int_{\mathbb R}f(x)h(x)\,dx.
\tag{22}
\]

Here and below every observable uses the same component \(V_x\). Once the scalar weighted CLT is known for every real Schwartz function, (22) follows by applying it to all real linear combinations of the test functions. The exact \(D_4\) quarter-turn identifies the scalar process law of \(V_y\) with that of \(V_x\), up to an overall sign convention, so the same exponential bounds and all-moment conclusions hold for the separately fixed component \(V_y\).

For any fixed \(n\) test functions, Hölder and (2), (19) bound

\[
\sup_{0<a\le1}
\mathbb E\left|\prod_{r=1}^nZ_a(f_r)\right|^2
\le
\prod_{r=1}^n
\left(\sup_{0<a\le1}\mathbb E|Z_a(f_r)|^{2n}\right)^{1/n}
<\infty.
\tag{23}
\]

Thus the products are uniformly integrable. Combining their convergence in law from (22) with (23) proves convergence of all mixed moments:

\[
\lim_{a\downarrow0}\mathbb E\prod_{r=1}^{2m}Z_a(f_r)
=\chi_V^m
\sum_{\pi\in\mathcal P_2(2m)}
\prod_{\{r,\ell\}\in\pi}\int_{\mathbb R}f_r(x)f_\ell(x)\,dx.
\tag{24}
\]

Odd products have expectation zero already on the lattice and in the limiting Gaussian law. The moment upgrade uses the independently established law convergence; the exponential estimate (20) is unconditional for the actual critical line process.

This is a Gaussian contact limit of a one-dimensional line average. The subsequent [Hermite-space argument](line-distribution-limit.md) upgrades each scalar law to convergence in \(\mathcal S'(\mathbb R)\) and proves joint two-component tightness. Neither result identifies a nontrivial separated displacement field under the \(a^{-2}\) normalization, establishes the joint law of \(V_x,V_y\), or settles any of the original three-dimensional bulk field obligations.

## Source and review

The exact fold and allocation FKG are the current [replica-localization.md](replica-localization.md); the signed raw-moment comparison is [fk-domination.md](fk-domination.md). Their previously reviewed proofs were not rerun. Repository HEAD when this investigation began was 9ba7eae4efd7f557610de05e0b3df9bff40a3a3d. The complete written [line-average-limit.md](line-average-limit.md) was read as the separately reviewed same-batch dependency for (22)–(24); the bounds (2)–(20) do not depend on it.

The classical Gaussian Ising inequality was checked directly in the cited primary paper and independently through the positive-current proof, including coincident labels. An independent folded-moment audit checked allocation monotonicity with repeated sites, all orientation and color-expansion factors, the signed-moment interface, kernel positivity, and passage through finite free boxes. A separate Gaussian audit checked the Hilbert–Schmidt constant, moment-generating function, infinite weights, and the uniform-integrability upgrade. No numerical experiment or unverified continuum input is used.
