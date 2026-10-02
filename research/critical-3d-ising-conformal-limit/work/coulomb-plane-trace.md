# Coulomb plane trace

Written 2026-10-02. The selected Coulomb sequence has a genuine spin-plane trace limit. Its smooth plane averages capture the conditional predictor from the entire opposite microscopic half-space, so regression onto all individual plane spins is asymptotically sufficient. This strengthens the [half-space saturation theorem](coulomb-boundary-saturation.md) under the selector's additional small-scale control. Fixed local odd plane composites retain only their spin component; the exact DLR innovation has zero conditional predictor from the opposite half-space. None of these conclusions excludes the Coulomb alternative.

## Selected sequence

Use the exact critical free nearest-neighbor state in [the problem](../input/problem.md), and write

\[
G(x)=\mathbb E[\sigma_0\sigma_x],\qquad
\chi_N=\sum_{|x|_\infty\le N}G(x),\qquad
X_N(f)=\frac1{\sqrt{N^3\chi_N}}\sum_xf(x/N)\sigma_x.
\tag{1}
\]

Take the selected sequence in the quadratic-growth branch of the [Euclidean tangent theorem](euclidean-tangent-field.md). The exact inputs, also recorded in the [thermal note](coulomb-thermal-constraint.md#selected-scale-hypothesis), are joint law and moment convergence to the Coulomb Gaussian field \(\Phi\), locally uniform convergence of the rescaled covariance away from zero, and an exponent \(a\in(1,2)\) such that

\[
\begin{gathered}
C(x)=\frac1{I_Q|x|},\qquad I_Q=\int_{[-1,1]^3}|x|^{-1}\,dx,\\
\frac{\chi_m}{\chi_N}\le C_a(m/N)^a\quad(1\le m\le N).
\end{gathered}
\tag{2}
\]

All limits below use this selected sequence. The selector has exponents tending to two, so any one fixed \(a\in(1,2)\) is available after discarding finitely many scales. In particular \(\chi_N\ge c_aN^a\). The usual fixed-factor susceptibility comparison controls \(\chi_{RN}/\chi_N\) for each fixed \(R\). The proof also applies to any Coulomb sequence possessing these inputs; it does not attribute (2) to arbitrary Coulomb convergence.

Put \(P=\{x_1=0\}\), and define the plane field

\[
T_N(h)=\frac1{\sqrt{N\chi_N}}
\sum_{z\in\mathbb Z^2}h(z/N)\sigma_{(0,z)},
\qquad h\in C_c^\infty(\mathbb R^2).
\tag{3}
\]

## Trace passage

Every finite collection of the plane fields (3) and bulk Schwartz smears converges jointly in law and all moments to the corresponding Coulomb field and its plane trace \(T\). In particular,

\[
\mathbb E[T(h)T(k)]
=\frac1{I_Q}\iint\frac{h(z)k(w)}{|z-w|}\,dz\,dw.
\tag{4}
\]

There is an explicit approximation by strict-negative bulk smears. Fix \(0\le\rho\in C_c^\infty((1,2))\), \(\int\rho=1\), put \(\bar r=\int r\rho(r)\,dr\), and let \(\eta_\varepsilon(t)=\varepsilon^{-1}\rho(-t/\varepsilon)\). Then

\[
\boxed{
\lim_{N\to\infty}
\mathbb E\left|T_N(h)-X_N(\eta_\varepsilon\otimes h)\right|^2
=\mathbb E\left|T(h)-\Phi(\eta_\varepsilon\otimes h)\right|^2
\le\frac{4\pi\bar r}{I_Q}\varepsilon\|h\|_{L^2(\mathbb R^2)}^2.
}
\tag{5}
\]

Here \(\varepsilon>0\) is fixed before taking the lattice limit. There is no assertion of a lattice rate uniform over \(\varepsilon=\varepsilon_N\downarrow0\).

To justify restriction to a lattice plane, MMS and (2) give, for each fixed \(R\),

\[
\frac{N^3}{\chi_N}G((j,z))
\le C_R\left(\frac{1+|z|_\infty}{N}\right)^{a-3},
\qquad |j|,|z|_\infty\le RN.
\tag{6}
\]

For \(1+|z|_\infty\ll N\), use \(G((j,z))\le G(|z|_\infty e_1)\), the MMS susceptibility bound at a radius comparable to \(1+|z|_\infty\), and the inner selector. Fixed macroscopic radii use the fixed-factor comparison. The case \(z=0\) follows from \(G\le1\) and \(\chi_N\ge c_aN^a\).

The right side of (6), when converted to transverse cell integrals, is bounded by \(C_R|u-v|^{a-3}\). This is integrable in two dimensions because \(a>1\). It dominates plane-plane, plane-slab, and slab-slab covariance sums on compact sets, uniformly over their normal lattice separations. For each fixed \(\varepsilon\), the sampled normal mollifier weights have bounded total mass and converge to integral one. Local uniform covariance convergence away from zero and dominated Riemann sums therefore give the limits of all three second moments in (5). The exact plane diagonal has size \(O_h(N/\chi_N)\to0\).

The continuum estimate in (5) follows directly from the tangential Fourier covariance \(2\pi e^{-|k||t|}/(I_Q|k|)\). With \(q=|k|\), the variance integrand, apart from \(|\widehat h(k)|^2\), is

\[
\frac{2\pi}{I_Qq}
\left[
1-2\int\rho(r)e^{-\varepsilon qr}\,dr
+\iint\rho(r)\rho(s)e^{-\varepsilon q|r-s|}\,dr\,ds
\right].
\tag{7}
\]

The bracket is nonnegative and at most \(2\varepsilon q\bar r\), using \(1-e^{-u}\le u\) and the upper bound one on the double integral. Integrating with measure \(d^2k/(2\pi)^2\) and using Plancherel proves (5), including its constant.

For fixed \(\varepsilon\), all bulk smears have the assumed joint Gaussian limit. Letting \(\varepsilon\downarrow0\) in (5) proves joint law convergence with the plane variables. The same cell bound uniformly bounds the variance of a nonnegative plane envelope. The Ising pairing inequality supplies all higher plane moments; bulk moment bounds and Hölder give uniform integrability of mixed monomials. Thus all joint moments converge. This argument requires no previously established lattice-plane limit.

The same domination applies to a sharp transverse square. Hence the plane susceptibility satisfies

\[
\boxed{
\frac N{\chi_N}
\sum_{|z|_\infty\le N}G((0,z))
\longrightarrow
\frac1{I_Q}\int_{[-1,1]^2}|z|^{-1}\,dz
=\frac{8\operatorname{arsinh}(1)}{I_Q}.
}
\tag{8}
\]

This identifies a selected-scale ratio, not a full-sequence susceptibility exponent or amplitude.

## Prediction from the spin plane

Let \(\mathcal P=\sigma(\sigma_{(0,z)}:z\in\mathbb Z^2)\), \(\mathcal B_-=\sigma(\sigma_x:x_1\le0)\), and let \(U_N\) be a fixed finite vector of compact smooth smears supported strictly in \(x_1>0\). For a real bounded continuous function or polynomial \(F\), write

\[
q_N^F=\mathbb E[F(U_N)\mid\mathcal B_-],\qquad
p_N^F=\mathbb E[F(U_N)\mid\mathcal P].
\]

Then fixed bounded continuous functions of finitely many plane smears approximate the entire half-space predictor:

\[
\boxed{
\inf_{k,h_1,\ldots,h_k,H}
\limsup_{N\to\infty}
\left\|q_N^F-H(T_N(h_1),\ldots,T_N(h_k))\right\|_2^2=0,
\qquad
\|q_N^F-p_N^F\|_2\longrightarrow0.
}
\tag{9}
\]

Each \(h_j\) is real and compact smooth, and \(H\) may be restricted to real bounded continuous functions. For linear \(F(U_N)=X_N(f)\), one real plane smear \(T_N(h)\) suffices in the infimum. Let \(P^{\mathrm{lin}}_P\) denote orthogonal projection onto the closed linear span of every individual plane spin. The stronger linear conclusion is

\[
\boxed{
\left\|\mathbb E[X_N(f)\mid\mathcal B_-]
-P^{\mathrm{lin}}_P X_N(f)\right\|_2\longrightarrow0.
}
\tag{10}
\]

Here and in (9) the approximating continuum tests are fixed before taking \(N\to\infty\). Equation (10) concerns all microscopic plane spins; (9) additionally identifies a sufficient family of fixed macroscopic observables.

Only the approximating sigma-field changes in the [half-space squeeze](coulomb-boundary-saturation.md#exact-lattice-upper-bound). For completeness, the exact lattice estimate for a linear bulk test and any plane smear is

\[
\begin{aligned}
\left\|\mathbb E[X_N(f)\mid\mathcal B_-]-T_N(h)\right\|_2^2
\le{}&\mathbb E[X_N(f)X_N(f\circ\theta)]\\
&-2\mathbb E[X_N(f)T_N(h)]+\mathbb E[T_N(h)^2].
\end{aligned}
\tag{11}
\]

This follows from the projection identity and the established reflection upper bound. Its nonlinear version replaces \(X_N(f)\) by \(F(U_N)\) and \(T_N(h)\) by \(H(T_N(h_1),\ldots,T_N(h_k))\). The joint trace moments just proved pass this inequality to its continuum counterpart. For the Coulomb field, the continuum predictor is measurable from the trace and its squared norm equals the reflected expectation. Bounded continuous trace cylinders are dense in its \(L^2\) space, and the linear predictor lies in its first Gaussian chaos. More explicitly, its boundary test has Fourier transform \(\widehat h_f(k)=\int_0^\infty e^{-|k|t}\widehat f(t,k)\,dt\), of finite norm \(\int|\widehat h_f(k)|^2|k|^{-1}\,d^2k\). Compact smooth tests are dense in this norm: first cut off and smooth in momentum away from zero and infinity, then cut off the resulting Schwartz function in position. The last approximation converges in Schwartz seminorms, which dominate the trace norm because \(|k|^{-1}\) is locally integrable in two dimensions. These observations prove the approximation assertions.

Since \(\mathcal P\subset\mathcal B_-\), projecting \(q_N^F\) onto \(\mathcal P\) gives \(p_N^F\). The first error in (9) bounds \(\|q_N^F-p_N^F\|_2\); the same nested-projection argument proves (10). Jensen and the uniform higher moments upgrade the conditional-expectation difference \(q_N^F-p_N^F\) to convergence in every fixed finite \(L^r\). Equation (10), involving an orthogonal linear projection, is only asserted in \(L^2\).

The conditional Dirichlet law from the half-space theorem therefore also holds given the actual microscopic plane and centered by its own predictor. If \(m_N^P=\mathbb E[U_N\mid\mathcal P]\), and \(D\) is the Dirichlet covariance matrix defined there, then

\[
\mathbb E\left|
\mathbb E[e^{it\cdot(U_N-m_N^P)}\mid\mathcal P]
-e^{-t^{\mathsf T}Dt/2}\right|^2\longrightarrow0.
\tag{12}
\]

Indeed, first condition the established half-space characteristic estimate onto \(\mathcal P\), using \(L^2\) contraction, and then replace the half-space mean by \(m_N^P\) using its vanishing \(L^2\) difference and the Lipschitz bound on the exponential. The conditional polynomial-moment assertion follows by the same tower step, Hölder, and the higher-moment bounds. No infinite-half-space factorization is used.

## Local odd composite

Let \(O\) be a fixed local odd spin observable and \(D_x=O_x-\lambda_O\sigma_x\), with the coefficient from the [local odd projection theorem](local-odd-projection.md). Define \(T_N^O\) by replacing the spins in (3) by \(O_{(0,z)}\). Then

\[
T_N^O(h)-\lambda_OT_N(h)\longrightarrow0
\quad\text{in every fixed finite }L^r.
\tag{13}
\]

The original plane statement required a global two-point power bound. Here the selected envelope (6) suffices. Given \(\delta>0\), choose a fixed lattice radius \(R\) so that \(|\mathbb E[D_0D_x]|\le\delta G(x)\) for \(|x|>R\). Splitting the plane covariance sum gives the explicit bound

\[
\mathbb E|T_N^O(h)-\lambda_OT_N(h)|^2
\le C_h\delta+C_{O,h,R}\frac N{\chi_N}.
\tag{14}
\]

The far part uses the uniform plane spin envelope; each of the finitely many near offsets contributes \(O_h(N/\chi_N)\). The local odd domination theorem and the pairing inequality give uniform higher moments, proving (13) by interpolation. If \(O\) uses only plane spins, it is a genuine boundary observable. In that case

\[
\operatorname{dist}_{L^2}\!\left(T_N^O(h),\overline{\operatorname{span}\{\sigma_{(0,z)}\}}\right)
\le\|T_N^O(h)-\lambda_OT_N(h)\|_2\longrightarrow0.
\tag{15}
\]

Thus a fixed microscopic cubic, after its correct spin projection, cannot supply a positive macroscopic lower bound against (10). Its positive microscopic diagonal variance alone occurs at the vanishing scale \(N/\chi_N\). This conclusion still permits observables with growing support or complexity, which (13) does not control.

## Exact DLR cancellation

Write \(M_x=\tanh(\beta_c\sum_{y\sim x}\sigma_y)\) and \(\eta_x=\sigma_x-M_x\). The [DLR innovation identity](composite-response.md#dlr-innovation) gives \(\mathbb E[\eta_x\mid\sigma_y:y\ne x]=0\). For every finitely supported weight family \(w\) in the strictly positive half-space, the tower property therefore proves the exact identity

\[
\boxed{
\mathbb E\!\left[\sum_xw_x\eta_x\mid\mathcal B_-\right]=0,
\qquad
\mathbb E\!\left[\sum_xw_x\sigma_x\mid\mathcal B_-\right]
=\mathbb E\!\left[\sum_xw_xM_x\mid\mathcal B_-\right].
}
\tag{16}
\]

The innovation's already proved positive finite-range covariance and [independent white-noise limit](innovation-white-noise.md) consequently do not yield an extra half-space predictor: its conditional contribution is zero at every scale. Expanding \(M_x\) into its exact linear, cubic, and quintic spin terms preserves (16). A lower bound for one unprojected local term is insufficient to lower-bound the nonlinear regression of their conditional sum.

## Optimal microscopic residual

The local nonlinearity remains quantitatively positive even after its best projection onto every individual spin. Let \(\mathscr L_\sigma\) be their closed linear span in \(L^2\), and let \(r\) be any finitely supported real weight family. With the innovation constants \(v=\mathbb E\eta_0^2\), \(b=-\mathbb E[\eta_0\eta_{e_1}]>0\), and the positive degree-five Walsh coefficient \(a_5\) from the [composite calculation](composite-response.md#dlr-innovation),

\[
\boxed{
\begin{aligned}
c_{\beta_c}\sum_xr_x^2
&\le\operatorname{dist}_{L^2}\!\left(\sum_xr_xM_x,\mathscr L_\sigma\right)^2\\
&=\operatorname{dist}_{L^2}\!\left(\sum_xr_x\eta_x,\mathscr L_\sigma\right)^2
\le(v+6b)\sum_xr_x^2,\\
c_{\beta_c}&=3a_5^2\operatorname{sech}^{10}(6\beta_c)>0.
\end{aligned}
}
\tag{17}
\]

The equality follows because \(\sum_xr_x\sigma_x\in\mathscr L_\sigma\), and the upper bound follows from the known innovation covariance operator. For the lower bound, subtract any finite linear spin combination and condition on all odd-sublattice spins. The even spins are independent with conditional variances at least \(s=\operatorname{sech}^2(6\beta_c)\). Every odd center \(x\) contributes six degree-five monomials of coefficient \(a_5r_x\). Each such five-site subset belongs to no other center's neighborhood; two distinct centers of the same parity have at most two common neighbors. Centering the independent spins leaves these coefficients unchanged, and subtracting a linear spin combination cannot affect them. Conditional orthogonality therefore bounds the variance below by \(6a_5^2s^5\sum_{x\text{ odd}}r_x^2\). Conditioning on the other parity and taking the larger bound gives \(c_{\beta_c}\sum_xr_x^2\). Passage to the closed linear span preserves the bound. This extends the earlier innovation coercivity estimate to the distance after an arbitrary linear subtraction.

For \(r_x=(N^3\chi_N)^{-1/2}f(x/N)\) with fixed nonzero compact smooth \(f\), (17) identifies the optimal squared residual order as \(\chi_N^{-1}\), since \(\sum_xr_x^2\sim\chi_N^{-1}\int f^2\). Thus the nonlinearity is present microscopically but vanishes at this macroscopic normalization. Equation (16) additionally annihilates its original innovation's opposite-half-space predictor exactly; (17) is not a lower bound on the boundary regression defect in (10).

## Sparse plane observation

The same predictor can be recovered from a thinning of the actual microscopic plane. Enlarge the probability space by independent Bernoulli variables \(B_{N,z}\), independent of the spins, with parameter \(p_N\in(0,1]\). Suppose

\[
\frac{p_N\chi_N}{N}\longrightarrow\infty.
\tag{18}
\]

Let \(\mathcal O_N=\sigma(B_{N,z},B_{N,z}\sigma_{(0,z)}:z\in\mathbb Z^2)\) contain the mask and every observed plane spin. The observable

\[
T_N^{p}(h)=\frac1{p_N\sqrt{N\chi_N}}
\sum_zB_{N,z}h(z/N)\sigma_{(0,z)}
\]

has the exact sampling error

\[
\boxed{
\mathbb E|T_N^{p}(h)-T_N(h)|^2
=\frac{1-p_N}{p_NN\chi_N}\sum_zh(z/N)^2
\le C_h\frac N{p_N\chi_N}\longrightarrow0.
}
\tag{19}
\]

Expectation includes both spins and masks. Conditional on the entire spin configuration, the centered mask terms are independent, and \(\sigma_{(0,z)}^2=1\); this proves the identity without an estimate on spin correlations.

Consequently, for the same fixed bulk vector and every real bounded continuous or polynomial \(F\),

\[
\boxed{
\left\|
\mathbb E[F(U_N)\mid\mathcal O_N]
-\mathbb E[F(U_N)\mid\mathcal B_-]
\right\|_2\longrightarrow0.
}
\tag{20}
\]

Indeed, the masked trace variables approximate the ordinary ones in probability and in \(L^2\). Every fixed bounded continuous cylinder used in (9) therefore has a masked counterpart with vanishing \(L^2\) difference. It approximates \(q_N^F\) and is \(\mathcal O_N\)-measurable. Projection onto \(\mathcal O_N\), which is contained in the enlarged half-space sigma-field \(\mathcal B_-\vee\sigma(B_{N,z}:z\in\mathbb Z^2)\), can only improve the approximation. Independence of the mask ensures that the predictor onto this enlarged half-space is still \(q_N^F\). This proves (20). Its higher finite \(L^r\) versions follow from Jensen bounds on the predictors; uniform higher moments of the inverse-probability-weighted trace itself are not needed.

Put \(m_N^{\mathcal O}=\mathbb E[U_N\mid\mathcal O_N]\). Applying the tower property and the same mean-replacement argument as in (12) gives

\[
\mathbb E\left|
\mathbb E[e^{it\cdot(U_N-m_N^{\mathcal O})}\mid\mathcal O_N]
-e^{-t^{\mathsf T}Dt/2}\right|^2\longrightarrow0,
\tag{21}
\]

and the corresponding conditional polynomial moments converge in \(L^2\). These are assertions on the joint spin-mask probability space. Since \(\chi_N/N\to\infty\), the sufficient density in (18) can tend to zero. Neither necessity of that density nor a statement for every deterministic sparse plane subset is proved. The complementary [reveal bound](boundary-reveal-bound.md#sparse-plane-patch) proves vanishing centered Lipschitz prediction from a fixed macroscopic plane patch when \(p_N\chi_N/N\to0\); its fixed-patch scope does not establish a necessary density for observing the entire infinite plane.

The new plane conclusions are necessary behavior of the selected Coulomb branch. They neither identify the zero-field free-half-space limit nor prove a nonzero regression defect. The non-Gaussian conformal-limit objective remains unresolved.

## Review

An independent reviewer read the complete plane and sparse-observation proof, then separately reread the explicit trace-density argument and the optimal-residual addition. The checks covered the selector domination, trace normalization, mollifier constant, susceptibility constant, projection order, every conditional \(L^2\) passage, local odd higher-moment domination, masked observation sigma-field, and the checkerboard lower bound after arbitrary linear subtraction. The endpoint coordinator also read and passed the plane and sparse-observation argument. Review clarified that the higher-\(L^r\) upgrade concerns differences of conditional expectations; the orthogonal linear projection in (10) retains only its stated \(L^2\) conclusion. A rendering typo was corrected. Equation numbering, math delimiters, and local links passed mechanical checks. No endpoint exclusion or whole-plane density threshold necessity is asserted.
