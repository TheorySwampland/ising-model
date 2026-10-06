# Root review of the finite free-boundary flux operator

2026-10-06. **Verdict: accepted as stated.** The root read the complete frozen [free-boundary-flux-differential-operator.md](free-boundary-flux-differential-operator.md), Sections 1–7 and equations (1)–(23), and independently reconstructed the finite derivative, evolution, weight, and spectral arguments. The reviewed object has 15,918 bytes and 360 lines, SHA-256 `09c40fef3c3c3513871e0d6e322c3dc55e842fcf4a6486bd710fbaaef6919025`, Git blob `5468eba6e3e891968c39c3e03ba18eac1efd4ca0`.

The root suggested retaining the boundary profile in the Lebowitz derivative before the author developed this matrix formulation and its norm estimates. That collaboration is disclosed. This review checks a finite reformulation and its exact limitations; it is not an assertion of an independently discovered correlation inequality or external certification. No mathematical code, graph enumeration, or numerical experiment was run.

## 1. Finite hypotheses and the fourth-cumulant remainder

The model has all nearest-neighbor edges of a finite induced set \(S\subset\mathbb Z^3\), a common finite coupling \(\beta>0\), zero field, and free boundary. The set may be disconnected for the derivative statements. Write \(C_{ab}=\langle\sigma_a\sigma_b\rangle_\beta^S\), let \(A\) be the symmetric adjacency matrix, and let \(d_u\) count neighbors of \(u\) outside \(S\). The boundary profile is

\[
\psi=Cd,\qquad \varphi=t\psi,\qquad t=\tanh\beta.
\tag{R1}
\]

Every connected component has a vertex adjacent to \(S^c\). Positive coupling gives positive correlations within a component, so \(\psi_a>0\) for every \(a\), including an isolated vertex. All finite expressions are differentiable in \(\beta\). The full-support finite spin law makes \(C\) positive definite: for a nonzero vector \(v\), the spin configuration aligned with the nonzero coordinates of \(v\) has \(\sum_a v_a\sigma_a\ne0\) and positive probability, so \(v^{\mathsf T}Cv>0\).

With all four occurrences retained, define

\[
U_4(a,b,x,y)=\langle\sigma_a\sigma_b\sigma_x\sigma_y\rangle
-C_{ab}C_{xy}-C_{ax}C_{by}-C_{ay}C_{bx},
\]

\[
\mathcal R_{ab}=-\sum_{\{x,y\}\in E(S)}U_4(a,b,x,y).
\tag{R2}
\]

The zero-field occurrence-list inequality already proved in [exact-singleton-product-transport.md](exact-singleton-product-transport.md) gives \(U_4\le0\), including coincident physical vertices. Direct checks yield \(U_4(a,a,x,y)=-2C_{ax}C_{ay}\) and \(U_4(a,b,a,b)=-2C_{ab}^2\). Thus \(\mathcal R\) is symmetric and entrywise nonnegative. That entrywise property is the one used by the author. It is not being replaced by a positive-semidefinite comparison.

Differentiate one matrix entry in the finite spin sum:

\[
C'_{ab}=\sum_{\{x,y\}\in E(S)}
\bigl[\langle\sigma_a\sigma_b\sigma_x\sigma_y\rangle-C_{ab}C_{xy}\bigr].
\tag{R3}
\]

The bracket is \(C_{ax}C_{by}+C_{ay}C_{bx}+U_4(a,b,x,y)\). The two product terms are the two orientations of that one undirected edge in \((CAC)_{ab}\). Therefore

\[
\boxed{C'=CAC-\mathcal R,\qquad
\psi'=CA\psi-\mathcal R d,\qquad
\varphi'=\frac{t'}t\varphi+CA\varphi-t\mathcal R d.}
\tag{R4}
\]

This verifies every coefficient in author (6)–(8). There is neither another factor two nor another \(t\) multiplying \(CA\varphi\). The diagonal calculation is an exact consistency check: \(C'_{aa}=0\) and \(\mathcal R_{aa}=2\sum_{\{x,y\}}C_{ax}C_{ay}=(CAC)_{aa}\). Colliding marks therefore supply the cancellation needed to preserve the diagonal one.

## 2. The signed finite evolution is legitimate

Put \(T_\beta=C_\beta A\). It is entrywise nonnegative, and it depends continuously on \(\beta\) on compact finite intervals. The solution of \(\partial_\beta\mathcal U(\beta,s)=T_\beta\mathcal U(\beta,s)\), \(\mathcal U(s,s)=I\), has a convergent time-ordered integral series. Every product in that series is entrywise nonnegative, so \(\mathcal U(\beta,s)\ge0\) for \(\beta\ge s\).

The ordinary finite-dimensional variation-of-constants formula now gives

\[
\psi_\beta=\mathcal U(\beta,\beta_0)\psi_{\beta_0}
-\int_{\beta_0}^{\beta}\mathcal U(\beta,s)\mathcal R_s d\,ds.
\tag{R5}
\]

All entries of the integrand are nonnegative. Its minus sign is exact and survives the noncommutativity of matrices at different parameters. No assumption that \(T_\beta\) is symmetric, or that its matrices commute, appears in this argument. Dropping this integral gives a valid positive comparison; estimating the integral requires further information about the fourth-cumulant expression. Its sign alone gives no decay rate for the resulting boundary profile.

## 3. Fixed and moving positive weights have different derivatives

For a fixed vector \(w>0\), the induced weighted maximum norm of the positive matrix \(T_\beta\) is

\[
\Lambda_\beta(w)=\max_a\frac{(T_\beta w)_a}{w_a}.
\tag{R6}
\]

Indeed \(|T_\beta f|\le\|f\|_{\infty,w}T_\beta w\), and equality of the norm is attained by \(f=w\). At an index maximizing \(\psi_a/w_a\), (R4) bounds its upper Dini derivative by \(\Lambda_\beta(w)\|\psi\|_{\infty,w}\). Grönwall and \(\varphi=t\psi\) imply

\[
\varphi_\beta(a)\le\frac{t_\beta}{t_{\beta_0}}
w_a\|\varphi_{\beta_0}\|_{\infty,w}
\exp\!\left(\int_{\beta_0}^\beta\Lambda_s(w)\,ds\right).
\tag{R7}
\]

Both the initial weighted norm and the final factor \(w_a\) are necessary. In particular, replacing them by an interior-root value when \(w\) is constant would be invalid.

For a connected domain with at least two vertices, every entry of \(T_\beta\) is strictly positive, since \(C_\beta\) is positive within the component and each column of \(A\) has a neighbor. If \(T_\beta w\le\Lambda w\), the weighted matrix norm bounds \(\rho(T_\beta)\le\Lambda\). A positive Perron eigenvector attains equality. Hence \(\inf_{w>0}\Lambda_\beta(w)=\rho(T_\beta)\). This is an identity at a fixed parameter; it is not a construction of one minimizing weight for an interval of parameters.

If \(w_\beta\) changes with the parameter, differentiation at a maximizing coordinate gives instead

\[
D^+\|\psi_\beta\|_{\infty,w_\beta}
\le\max_a\left\{
\frac{(T_\beta w_\beta)_a}{w_\beta(a)}
-\partial_\beta\log w_\beta(a)\right\}
\|\psi_\beta\|_{\infty,w_\beta}.
\tag{R8}
\]

The derivative term has the indicated minus sign. Taking \(w_\beta=\psi_\beta\) gives a norm identically one; (R4) reduces the braces to \((\mathcal R_\beta d)_a/\psi_\beta(a)\). It does not provide a new estimate for the endpoint profile used to define the weight. An instantaneous Perron weight also needs its parameter derivative in (R8).

The author's interior-root diagnostic follows from these same estimates. With \(w=\varphi_{\beta_0}\), \(S=\Lambda_R\), and \(\beta_0\in[\beta_c/2,\beta_c)\), the initial norm in (R7) equals one. Write \(s_0=R/L(\beta_0)\ge1\). The already checked subcritical bound gives \(\varphi_{\beta_0}(0)\le CRs_0e^{-cs_0}\), while the critical finite-domain criterion gives \(\varphi_{\beta_c}(0)\ge1\). Taking logarithms in (R7), and absorbing the bounded ratio \(t_c/t_{\beta_0}\), yields

\[
\int_{\beta_0}^{\beta_c}\Lambda_s(\varphi_{\beta_0})\,ds
\ge cs_0-\log(CRs_0).
\tag{R9}
\]

The sharp length satisfies \(L\ge1\), so \(s_0\le R\). If \(s_0/\log R\to\infty\), the logarithmic term is \(o(s_0)\); the integrated norm cannot then be \(o(s_0)\). This only limits the specified positive-weight certificate. It is not a lower bound on the actual critical-minus-subcritical flux difference.

## 4. The Coulomb comparison matrix has an unavoidable quadratic norm

For \(S=\Lambda_R\), set \(K_{ax}=(1+|a-x|_\infty)^{-1}\). Every row sum is bounded below by \(|\Lambda_R|/(1+2R)\ge cR^2\). For the upper bound, all relative positions lie in \(\Lambda_{2R}\), whose radius-\(r\) shell has \(O(r^2)\) points. Summing \(r^2/(1+r)\) gives \(CR^2\).

The cube's internal degrees lie between three and six. Therefore

\[
cR^2\le(KA\mathbf1)_a
=\sum_xK_{ax}\deg_S(x)\le CR^2.
\tag{R10}
\]

The minimum and maximum row sums bound the positive matrix's Perron eigenvalue. The fixed-parameter weight formula then gives

\[
\rho(KA)\asymp R^2,\qquad
\inf_{w>0}\max_a\frac{(KAw)_a}{w_a}\asymp R^2.
\tag{R11}
\]

This directly verifies author (18). The inequality \(C_{\beta_c}^{\Lambda_R}\le C_{\mathrm{IR}}K\) provides an upper comparison. It provides no reverse comparison, so (R11) concerns the Coulomb majorant only. No lower bound of order \(R^2\) for the actual free-domain operator has been inferred.

## 5. The actual free-cube Perron interval follows from finite cuts

Let \(C=C_{\beta_c}^{\Lambda_R}\). Its maximum row sum is at most the bulk susceptibility in \(\Lambda_{2R}\), by GKS and translation invariance. The critical infrared bound gives

\[
\rho(CA)\le6\max_a\sum_xC_{ax}\le CR^2.
\tag{R12}
\]

For an internal neighbor \(x\sim y\), retain the single edge and use GKS to obtain \(C_{xy}\ge t_c\) and \(C_{ax}\ge C_{ay}C_{yx}\). Summing over the at least three neighbors of \(y\) gives \(CA\ge3t_cC\) entrywise. The Perron eigenvalue is monotone for such matrices, hence

\[
\rho(CA)\ge3t_c\rho(C).
\tag{R13}
\]

To lower-bound \(\rho(C)\), fix \(a\in\Lambda_{\lfloor R/2\rfloor}\). The translated cubes \(a+\Lambda_r\), \(1\le r\le\lfloor R/2\rfloor\), are contained in \(\Lambda_R\). Criticality and the already proved finite Simon–Lieb criterion give

\[
1\le t_c\sum_{u\in\partial(a+\Lambda_r)}
d_{a+\Lambda_r}(u)G^{a+\Lambda_r}(a,u)
\le6t_c\sum_{|u-a|_\infty=r}C_{au}.
\tag{R14}
\]

Summing these disjoint shells shows \(\sum_uC_{au}\ge cR\) for each such inner root. There are order \(R^3\) inner roots. The Rayleigh quotient of the symmetric covariance matrix at the constant vector therefore gives

\[
\rho(C)\ge\frac{\mathbf1^{\mathsf T}C\mathbf1}{|\Lambda_R|}\ge cR.
\tag{R15}
\]

Small integer radii are absorbed into fixed constants. Combining (R12)–(R15) verifies the complete actual-model interval \(cR\le\rho(CA)\le CR^2\). Its lower bound is based on finite free-domain cuts and GKS. It does not transfer the full-space pointwise lower bound to a finite box, and it asserts no sharp exponent for this Perron eigenvalue.

## 6. Inputs and final scope

The [preceding input budget](three-dimensional-flux-input-budget.md) and [its full root review](review-three-dimensional-flux-input-budget.md) contain the needed critical finite-domain criterion and native \(6B_{2R}\) derivative estimate. They also record the primary sharp-length convention in [Duminil-Copin–Panis, arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2), Definition 1.1 and (1.11), including the proof in footnote 3. The three-dimensional use here keeps that definition's \(\beta\)-prefactor and does not invoke the paper's \(d\ge4\) exponent theorem. The bulk infrared input is the applicable two-point bound in [Aizenman–Duminil-Copin, arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4).

The finite cumulant and occurrence-list identities predate this formulation. The author's scoped comparison with [paired-defect-contraction.md](paired-defect-contraction.md) is retained as a local provenance check, not a claim of global priority. The calculations accepted here preserve the actual boundary profile and expose an explicit signed term before replacing correlations by an upper bound.

An improvement to the actual free-domain propagation or a quantitative estimate of the subtraction in (R5) remains necessary. The two Perron estimates neither establish sublinear critical flux nor bound the signed growing-window source derivative. Fixed pure-power normalization, a unique non-Gaussian all-mesh scaling limit, the full Osterwalder–Schrader conditions, and admissible conformal covariance remain unresolved.
