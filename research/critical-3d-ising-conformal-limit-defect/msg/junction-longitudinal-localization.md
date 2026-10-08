# Longitudinal localization of the actual junction response

Research date: 2026-10-08. The actual critical junction response has a depth-uniform longitudinal plane-tail modulus. A binary-field covariance estimate bounds its conditional-covariance half-diagonal tail by \(O((L+k)^{-1})\), where \(L\) is the cutoff and \(k\) the lag, and bounds the native bridge error by a distant profile deficit. The complete-plane conditional covariance difference is a Hilbert–Schmidt operator with quantitative truncation control. These results do not prove the axial inverse-square little-o limit or the native second inverse-gap endpoint.

## Accepted interface

Use the physical fold and notation of [junction-plane-response.md](../work/junction-plane-response.md):

\[
\alpha_{r,x,z}=\omega_{x,-r,z}\omega_{x,1+r,z},\quad r\ge0,
\qquad X_z=\alpha_{0,1,z},
\qquad R_r(x,z)=\operatorname{Cov}_J(X_1,\alpha_{r,x,z})\ge0.
\]

Put \(\beta=\beta_c\), \(s=\sinh(2\beta)\), \(b=\tanh\beta\), \(v_0=\operatorname{sech}^2\beta\), and \(K=K_{\rm IR}\ge1\). Then \(sv_0=2b\). The existing theorem gives, with \(I_M=\{1-M,\ldots,1+M\}\),

\[
sR_r(x,z)=m_r(x,z)-m_r(x,z-1),\qquad
\sum_{x,z}R_r(x,z)=\frac{2g_r}s,
\]
\[
\sum_{x\notin I_M,z}R_r(x,z)\le\frac{8m_c(M)}s,
\quad
g_r=G_c(0,2r+1,0),\quad
m_c(M)=m^+_{B_M(0),\beta_c}(0)\longrightarrow0.
\tag{1}
\]

Here \(m_r(x,z)=\mu_J\alpha_{r,x,z}\), and its two longitudinal limits are \(M_r(x-1)\) and \(M_r(x)\). The accepted [signed energy product theorem](../work/signed-energy-product.md#theorem) explicitly allows arbitrary probe pairs, not only interaction edges. Thus it applies to \(\alpha_{r,x,z}\) also at \(r>0\).

## Uniform longitudinal plane tail

The two anchor sites are \((1,0,1),(1,1,1)\); the two probe sites are \((x,-r,z),(x,1+r,z)\). Every cross-pair has sup-norm separation at least \(\max\{r,|x-1|,|z-1|\}\). The signed product comparison and bulk infrared bound therefore give

\[
\boxed{
0\le R_r(x,z)
\le\frac{2K^2}{[1\vee r\vee|x-1|\vee|z-1|]^2}.
}
\tag{2}
\]

Repeated anchor/probe sites cause no exception, since the comparison includes repeated vertices and the denominator in (2) is at least one.

For integers \(N\ge1\), define the complete longitudinal tail on one depth plane by

\[
\mathcal L_r(N)=\sum_{x\in\mathbb Z}\sum_{|z-1|>N}R_r(x,z).
\]

Split the transverse sum into \(I_M\) and its complement. Equation (1) bounds the entire complement, while (2) and \(\sum_{j>N}j^{-2}\le N^{-1}\) give

\[
\sum_{x\in I_M}\sum_{|z-1|>N}R_r(x,z)
\le4K^2(2M+1)\sum_{j>N}j^{-2}
\le\frac{4K^2(2M+1)}N.
\]

Consequently the nonincreasing explicit modulus

\[
\Lambda_N=
\inf_{M\in\mathbb Z_{\ge0}}
\left\{\frac{8m_c(M)}s+\frac{4K^2(2M+1)}N\right\}
\tag{3}
\]

satisfies

\[
\boxed{
\sup_{r\ge0}\mathcal L_r(N)\le\Lambda_N
\le\frac{8m_c(\lfloor\sqrt N\rfloor)}s
+\frac{12K^2}{\sqrt N}\longrightarrow0.
}
\tag{4}
\]

The explicit choice uses \(2\lfloor\sqrt N\rfloor+1\le3\sqrt N\), valid for \(N\ge1\). The infimum is nonincreasing in \(N\), since every function being minimized is. Neither attainment of the infimum nor a rate for \(m_c\) is needed. The bound is uniform in depth and sums all transverse coordinates; fixed-column inverse-square decay by itself would not permit that full transverse sum.

The same estimate supplies a local plateau approximation. Telescoping (1) at each fixed \(r,x\), followed by (2), gives for \(N\ge1\)

\[
\boxed{
0\le M_r(x-1)-m_r(x,N+1)\le\frac{2sK^2}N,
\qquad
0\le m_r(x,-N)-M_r(x)\le\frac{2sK^2}N.
}
\tag{5}
\]

Indeed the first difference is \(s\sum_{z\ge N+2}R_r(x,z)\), and the second is \(s\sum_{z\le-N}R_r(x,z)\). Both denominator sums start at \(|z-1|=N+1\). Thus (4) can equivalently be viewed as uniform finite-width profile approximation (5), followed by transverse localization (1). All constants are independent of \(r,x\).

## Whole-plane conditional observation

Let \(\nu_J^\pm\) be the complete allocation laws conditioned on \(X_1=\pm1\). In any ordered coupling of these actual conditional laws, write

\[
D_{r,x,z}=\frac{\alpha^+_{r,x,z}-\alpha^-_{r,x,z}}2\in\{0,1\}.
\]

The accepted conditional transport identity is \(\mathbb E D_{r,x,z}=R_r(x,z)/v_0\). Therefore (4) yields both

\[
\boxed{
\sup_{r\ge0}\mathbb E\sum_{x,\,|z-1|>N}D_{r,x,z}
\le\frac{\Lambda_N}{v_0},
}
\tag{6}
\]
\[
\boxed{
\sup_{r\ge0}
\left\|\nu_J^+\big|_{\{r\}\times\mathbb Z\times\{|z-1|>N\}}
-\nu_J^-\big|_{\{r\}\times\mathbb Z\times\{|z-1|>N\}}\right\|_{\rm TV}
\le\frac{\Lambda_N}{v_0}\longrightarrow0.
}
\tag{7}
\]

The coupling inequality uses the probability of any disagreement, bounded by its expected count. Thus (7) observes the entire two-sided longitudinal tail of the plane, with all transverse coordinates present. It is an allocation statement, not a total-variation comparison of the complete physical spin halves.

For the one-row relocated junction, the corresponding ordered mismatch probability is \(sR_r(x,z)/2\). Its expected number of mismatches in the same tail is at most \(s\Lambda_N/2\), uniformly in depth. These conclusions do not require an infinite-slice Markov property or connectedness of the discrepancy set.

## Binary-field covariance estimate

Consider a finite allocation law satisfying the FKG lattice condition, and three of its \(\{-1,1\}\)-valued coordinates \(B,Y,Z\). Repeated coordinates are allowed. Tilt only \(Z\) by a real dimensionless coefficient \(h\). Conditional on \(Z=\pm1\), the law does not depend on \(h\). Write

\[
p_h=\mathbb P_h(Z=+1),\qquad
c_\pm=\operatorname{Cov}(B,Y\mid Z=\pm1),\qquad
\delta_B=\mathbb E(B\mid Z=+1)-\mathbb E(B\mid Z=-1),
\]

and define \(\delta_Y\) similarly. Conditional FKG and conditional stochastic order give \(c_\pm,\delta_B,\delta_Y\ge0\). The exact total-covariance formula is

\[
C_h:=\operatorname{Cov}_h(B,Y)
=p_hc_++(1-p_h)c_-+p_h(1-p_h)\delta_B\delta_Y.
\tag{8}
\]

All three summands are nonnegative. Since \(p_h'=2p_h(1-p_h)\), the logarithmic derivatives of their three weights are respectively \(2(1-p_h)\), \(-2p_h\), and \(2(1-2p_h)\), all of absolute value at most two. Differentiating the finite normalized tilt proves

\[
\boxed{
|\operatorname{cum}_h(B,Y,Z)|=|C_h'|\le2C_h,
\qquad
e^{-2|h|}C_0\le C_h\le e^{2|h|}C_0.
}
\tag{9}
\]

If \(C_0>0\), every \(C_h>0\), and integrating \(|\partial_h\log C_h|\le2\) proves the second assertion. If \(C_0=0\), every nonnegative coefficient in (8) is zero because \(0<p_0<1\), so \(C_h=0\) for every finite \(h\). Thus there is no division by a vanishing covariance. At deterministic \(Z\), the tilt is constant and the cumulant vanishes; the assertion is immediate. Repeated coordinates simply make some conditional covariances zero.

Putting each coordinate in the tilt position and using cumulant symmetry gives

\[
\boxed{
|\operatorname{cum}(B,Y,Z)|
\le2\min\{\operatorname{Cov}(B,Y),
\operatorname{Cov}(B,Z),\operatorname{Cov}(Y,Z)\}.
}
\tag{10}
\]

This is an absolute estimate, with no GHS sign or conditional-covariance ordering conclusion. It uses the lattice condition and its conditional consequences, not merely unconditioned association.

The canonical folded states inherit (9)–(10) by finite free-fold convergence of bounded local moments. A fixed finite tilt passes by its bounded density and positive normalizer. Further finite allocation-field tilts preserve the lattice condition because their factors are modular. Repeated use of (9) therefore bounds every covariance under \(\exp(\sum_a h_a\alpha_a)\) between \(e^{-2\sum_a|h_a|}\) and \(e^{2\sum_a|h_a|}\) times its original value. The plane mass and its tail bounds remain valid up to these factors. This is a finite-density statement; it asserts no critically dominated nearest-neighbor interpretation for arbitrary nonlocal allocation sources.

## Actual midpoint bound

Let \(\mu_J^\pm=\mu_J(\,\cdot\mid X_1=\pm1)\). For arbitrary folded sites \(a,c\), set

\[
\Delta(a,c)=\operatorname{Cov}_{\mu_J^+}(\alpha_a,\alpha_c)
-\operatorname{Cov}_{\mu_J^-}(\alpha_a,\alpha_c),\qquad
R(a)=\operatorname{Cov}_J(X_1,\alpha_a).
\]

The actual midpoint law of [junction-conditional-response.md](../work/junction-conditional-response.md#midpoint-and-conditional-reflection) sets only the selected row-one coupling to zero. It equals \((\mu_J^++\mu_J^-)/2\), and its allocation law satisfies (10). Binary conditioning gives

\[
\Delta(a,c)=2\operatorname{cum}_{\rm mid}(X_1,\alpha_a,\alpha_c),
\qquad
\operatorname{Cov}_{\rm mid}(X_1,\alpha_a)=\frac{R(a)}{v_0}.
\tag{11}
\]

Indeed, if the conditional means of \(\alpha_a\) differ by \(\delta_a\), then \(R(a)=v_0\delta_a/2\). The midpoint anchor has mean zero and covariance \(\delta_a/2\); its third cumulant has no conditional-mean product correction because the two anchor probabilities are equal. Applying (10) yields

\[
\boxed{
|\Delta(a,c)|\le\frac4{v_0}\min\{R(a),R(c)\}.
}
\tag{12}
\]

The quadratic correction in the original junction cumulant formula has been absorbed by the exact midpoint identity, not omitted.

## Fixed-lag half-diagonal and native bridge

Restrict (12) to the original column, writing \(K_j=R_0(1,1+j)\) and \(\Delta(n,m)=\Delta((0,1,n),(0,1,m))\). For integers \(L\ge2\), \(k\ge0\), put \(S_a=\sum_{j\ge a}K_j\). Summing (12) and bounding its minimum by the farther-anchor covariance gives

\[
\boxed{
\sum_{r=L}^{\infty}|\Delta(r,r+k)|
\le\frac4{v_0}S_{L+k-1}
\le\frac{8K^2}{v_0}\sum_{j\ge L+k-1}\frac1{j^2}.
}
\tag{13}
\]

No monotonicity of \(K_j\) is used. The last input is the established \(K_j\le2K^2/j^2\), \(j\ge1\), also supplied by (2). For \(L+k\ge3\), the inverse-square sum is at most \((L+k-2)^{-1}\). Thus the whole half-diagonal has absolute bound \(O(k^{-1})\), by taking \(L=2\), and its truncation has bound \(O((L+k)^{-1})\). This is sharper on this actual half-diagonal than the generic anchored third-tensor tail \(O(L^{-1/2}\log L)\).

The finite connected relocation identity is \(C_J(r,r+k)-C_J(r-1,r-1+k)=b\Delta(r,r+k)\). The finite approximation to the native-energy bridge is therefore exactly

\[
K_k+b\sum_{r=2}^{L-1}\Delta(r,r+k)
=C_J(L-1,L-1+k).
\]

Its stationary limit \(C_X(k)\) has error

\[
\boxed{
|C_X(k)-C_J(L-1,L-1+k)|
\le\frac{4b}{v_0}S_{L+k-1}
=2[a-m_{L+k-1}],\qquad L\ge2,\ k\ge0.
}
\tag{14}
\]

Here \(m_j=\mu_JX_j\). The accepted profile identity is \(a-m_j=sS_j\), and the equality uses \(sv_0=2b\). In particular,

\[
\boxed{
|C_X(k)-C_J(L-1,L-1+k)|
\le\frac{8bK^2}{v_0(L+k-2)},
\qquad L\ge2,\ k\ge0,\ L+k\ge3.
}
\tag{15}
\]

This bounds the actual critical correction while retaining its sign cancellations inside the finite covariance. No positive junction spectral measure is used.

## Compact conditional covariance difference

Let \(\mathcal A_r=\{(r,x,z):x,z\in\mathbb Z\}\) and \(\mathcal S_r=\sum_{a\in\mathcal A_r}R(a)=2g_r/s\). Equation (12) gives \(|\Delta(a,c)|^2\le16R(a)R(c)/v_0^2\). Summing over the two planes proves

\[
\boxed{
\|\Delta_{r,q}\|_{\rm HS}
:=\left(\sum_{a\in\mathcal A_r,c\in\mathcal A_q}|\Delta(a,c)|^2\right)^{1/2}
\le\frac4{v_0}\sqrt{\mathcal S_r\mathcal S_q}
=\frac4b\sqrt{g_rg_q}.
}
\tag{16}
\]

For finitely supported real profiles \(f,g\) on the respective planes, Cauchy–Schwarz on the two-index sum gives

\[
\boxed{
\left|
\operatorname{Cov}_{\mu_J^+}\!\left(\sum_a f_a\alpha_a,\sum_c g_c\alpha_c\right)
-\operatorname{Cov}_{\mu_J^-}\!\left(\sum_a f_a\alpha_a,\sum_c g_c\alpha_c\right)
\right|
\le\frac4b\sqrt{g_rg_q}\,\|f\|_2\|g\|_2.
}
\tag{17}
\]

Equivalently, this is the mixed Hessian at the origin of the difference of the two finite conditional log-moment generating functions. Only the covariance-difference bilinear form extends by density to arbitrary \(\ell^2\) profiles. Neither individual infinite spin sum nor its covariance is thereby defined.

For finite \(A\subset\mathcal A_r\), \(B\subset\mathcal A_q\), let \(\epsilon_r(A)=\sum_{a\notin A}R(a)\) and \(\epsilon_q(B)=\sum_{c\notin B}R(c)\). Removing entries outside \(A\times B\) gives

\[
\boxed{
\|\Delta_{r,q}-\mathbf1_A\Delta_{r,q}\mathbf1_B\|_{\rm HS}^2
\le\frac{16}{v_0^2}
[\epsilon_r(A)\mathcal S_q+\mathcal S_r\epsilon_q(B)].
}
\tag{18}
\]

The two omitted regions cover every removed entry; counting their overlap twice preserves the bound. Finite rectangular exhaustion makes both tails vanish. Thus finite-matrix truncations converge in Hilbert–Schmidt norm, proving compactness. On a single plane the matrix is real symmetric, hence self-adjoint. Positivity and trace class are not inferred.

The same removed-entry calculation also holds for infinite strips. With transverse strips \(I_M\times\mathbb Z\), (1) gives

\[
\|\Delta_{r,q}-\mathbf1_{I_M}\Delta_{r,q}\mathbf1_{I_M}\|_{\rm HS}
\le\frac8b\sqrt{m_c(M)(g_r+g_q)}.
\tag{19}
\]

With longitudinal strips \(\mathbb Z\times\{|z-1|\le N\}\), (4) gives

\[
\|\Delta_{r,q}-\mathbf1_{\{|z-1|\le N\}}\Delta_{r,q}
\mathbf1_{\{|z-1|\le N\}}\|_{\rm HS}
\le\frac4{v_0}\sqrt{\frac{2(g_r+g_q)}s\,\Lambda_N}.
\tag{20}
\]

These quantify separate directions of truncation; compactness itself uses finite rectangles in (18).

## Remaining endpoint

Equation (4) is a genuine longitudinal localization modulus, but its \(m_c\) term has no established power upper rate. Equation (13) improves the absolute half-diagonal truncation and includes the lag. Its \(O(k^{-1})\) full-sum bound is nevertheless weaker than the \(O(k^{-2})\) signed total already implied by the native bridge and the existing two covariance bounds. To make the error in (15) \(o(k^{-2})\), this estimate alone still requires \(L/k^2\to\infty\); it does not control the retained growing junction covariance at the needed scale.

No scale-uniform spatial spreading or Harnack comparison is proved here. Plane summability is not used to infer axial little-o, and the discrepancy cloud is not assumed connected. Replacing the transverse \(m_c(M)\) tail by a power would require an actual signed-background comparison; a positive-reference deletion inequality cannot be imported into the frustrated profile without that step. Compactness of the conditional covariance difference likewise supplies no weighted native spectral endpoint. Consequently neither \(k^2K_k\to0\), nor \(k^2C_X(k)\to0\), nor the vector's second inverse-gap endpoint follows.

The accepted signed product theorem, junction relocation, conditional allocation order, and plane-tail identities were used only at their established interfaces. The binary-field lemma was derived by the coordinating author and independently reconstructed during development by contact_skeptic and this source author. The compact-operator consequence was independently derived by contact_skeptic and checked here. The research lead, who did not develop these new arguments, subsequently read the complete actual file and recorded an [independent review](junction-longitudinal-localization-review.md) passing all twenty equations, inherited interfaces, final constants, and endpoint limitations without correction. That audit is separate from the disclosed development checks. No prior verifier, numerical scan, proof, or test was rerun.
