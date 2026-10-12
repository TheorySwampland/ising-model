# Signed-source order of the physical plane response

Unit **Ising 3.3.7**, batch **015**, 2026-10-12 UTC. Formation: **/root** and **/root/audit_response**. **Author manuscript v1; independent noncontributor review pending. The complete original problem remains OPEN.**

## 1. Result, scope, and existing-source boundary

Strengthening ferromagnetic pair couplings inside the separating plane decreases the annealed conditional variance of **every real signed linear upper-half-space source**. For a finite vector of such sources this is a Loewner inequality in the source indices. At every real antisymmetric source strength, the full moment generating function also decreases under the same plane-coupling strengthening. Both conclusions hold in the prescribed infinite critical free state, and need neither a two-point scaling hypothesis nor a Gaussian limit.

The named input is Ding--Song--Sun's arbitrary-field covariance comparison, Corollary 1.3 of [DSS](https://arxiv.org/abs/2107.09243v3). The deduction that its zero-field curvature is a positive-semidefinite four-point kernel is already present in unit 3.3.2 [DG, Section 2, DG10--DG14](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/dss-positivity-and-uniform-gaussian-width-comparison.md). We credit that deduction rather than claim it here as new.

The present step restricts that kernel to antisymmetric sources, identifies it with the **actual** conditional-covariance response using [CC14--CC19](conditional-cumulant.md), and develops its signed-source matrix order and finite-source generating-function consequence. CC already gave the physical plane-tilt interface, its scalar binary-tilt formula, and a stronger even-plane-monomial result when the upper sources have nonnegative coefficients. The new signed-source conclusion here is for a fixed plane pair, or a nonnegative sum of plane pairs. It does not extend CC's arbitrary even-plane-monomial sign to signed upper sources.

Unit 3.3.10 [QR](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/plane-pair-coercivity.md) already proves normalized response upper bounds for **signed** upper sources and **signed** quadratic plane observables, including its variable-range and degree consequences. Those bounds are not a new result of this manuscript. Our new order does not supply a positive scaling lower bound.

## 2. Physical laws and source-index notation

First consider a finite zero-field ferromagnetic Ising graph, with finite nonnegative dimensionless couplings and a reflection \(\theta\). Its vertex set is
\[
 \Lambda=H_\Lambda\sqcup P_\Lambda\sqcup\theta H_\Lambda,
 \qquad \theta i=i\quad(i\in P_\Lambda).
 \tag{PO1}
\]
The couplings are reflection invariant. To interpret the result as a conditional half-space variance, assume that there are no edges joining the two open halves. Given all plane spins, the two halves are then reflection-conditionally-iid by the finite Gibbs factorization. The cylinder and generating-function inequalities proved below require reflection invariance alone; the separator hypothesis is needed for this conditional interpretation.

The infinite law used in applications is exactly
\[
 \mu=\mu_{\beta_c}^{\mathrm f}
 \quad\hbox{on the unit nearest-neighbor graph }\mathbb Z^3,\qquad
 P=\{x_1=0\},\quad H=\{x_1>0\}.
 \tag{PO2}
\]
Let \(\mathcal B=\sigma(\sigma_i:i\in P)\), and write \(\pi\) for its marginal law. We adopt the actual reflection-conditional-product theorem recorded in [PK, Section 2, item 1 and PK10](positive-kernel.md). This is a theorem about the specified original state. No arbitrary half-space boundary uniqueness claim is inserted.

Let
\[
 U_r=\sum_{x\in H}u_{r,x}\sigma_x,\qquad
 u_{r,x}\in\mathbb R,\qquad
 D_r=U_r-\theta U_r,\qquad 1\le r\le m,
 \tag{PO3}
\]
initially with finite source support. Define
\[
 \begin{split}
 \mathsf V_{rs}(\tau)&=\operatorname{Cov}_\mu(U_r,U_s\mid\mathcal B)(\tau),\\
 \mathsf A_{rs}&=\tfrac12D_rD_s,\qquad
 \mathsf K=E_\pi\mathsf V=E_\mu\mathsf A.
 \end{split}
 \tag{PO4}
\]
Thus \(\mathsf V(\tau)\succeq0\) almost surely and \(\mathsf K\succeq0\). Here and throughout, \(\succeq\) is the ordinary real symmetric matrix order in the **\(m\) source indices**. Conditional iid and reflection give
\[
 E_\mu[D_rD_s\mid\mathcal B]=2\mathsf V_{rs},\qquad
 \mathsf K_{rs}=E_\mu(U_rU_s)-E_\mu(U_r\theta U_s).
 \tag{PO5}
\]
The second matrix on the right is symmetric by reflection. For a scalar source \(U\), write \(v_U=\operatorname{Var}(U\mid\mathcal B)\).

All finite plane perturbations below are bounded, \(\mathcal B\)-measurable changes of density. They leave the actual conditional half-space kernels and the function \(\mathsf V(\tau)\) unchanged, up to the same null sets. Only the plane marginal used to average this function changes.

## 3. The signed-source response theorem

For distinct plane vertices \(i,j\), put
\[
 e=\{i,j\},\qquad S_e=\sigma_i\sigma_j,\qquad
 \mathsf B_e=-\operatorname{Cov}_\pi(\mathsf V,S_e),
 \tag{PO6}
\]
where the covariance is taken entrywise.

**Theorem PO-A.** In the finite separator model or the specified original infinite state,
\[
 \boxed{\mathsf B_e
   =-\tfrac12
     [\kappa_\mu(D_r,D_s,\sigma_i,\sigma_j)]_{r,s=1}^m
   \succeq0.}
 \tag{PO7}
\]
For every finite nonnegative pair combination
\[
 W=\sum_{e\in E}\alpha_eS_e,\qquad \alpha_e\ge0,
\]
we consequently have
\[
 -\operatorname{Cov}_\pi(\mathsf V,W)
       =\sum_{e\in E}\alpha_e\mathsf B_e\succeq0.
 \tag{PO8}
\]
Pairs are unordered and distinct; duplicate coefficients are aggregated. Diagonal products are constants and have zero response.

**Proof on a finite graph.** For fixed \(i,j\), arbitrary real spin coefficients \(d_x\), and \(X_d=\sum_xd_x\sigma_x\), DSS says
\[
 F_{ij,d}(t):=\operatorname{Cov}_{t d}(\sigma_i,\sigma_j)
       \le G(i,j)=F_{ij,d}(0)
       \quad(t\in\mathbb R).
 \tag{PO9}
\]
The subscript means that \(tX_d\) is added to the Gibbs exponent. Finite partition-function differentiation at the maximum gives
\[
 F_{ij,d}''(0)
      =\kappa(\sigma_i,\sigma_j,X_d,X_d)\le0.
 \tag{PO10}
\]
Equivalently, the already credited DG kernel
\[
 H^{ij}(x,y)=-\tfrac12\kappa(\sigma_i,\sigma_j,\sigma_x,\sigma_y)
 \tag{PO11}
\]
is positive semidefinite in \(x,y\). Repeated physical labels are allowed.

For every plane vertex \(i\), reflection gives \(E(D_r\sigma_i)=0\). All individual means vanish at zero field. Therefore the two cross-products in the four-cumulant formula vanish, and PO5 gives
\[
 \begin{split}
 \kappa(D_r,D_s,\sigma_i,\sigma_j)
 &=\operatorname{Cov}(D_rD_s,S_e)\\
 &=2\operatorname{Cov}_\pi(\mathsf V_{rs},S_e).
 \end{split}
 \tag{PO12}
\]
Apply PO10 with \(X_d=\sum_ra_rD_r\) for an arbitrary \(a\in\mathbb R^m\). This proves \(a^{\mathsf T}\mathsf B_ea\ge0\), and summing with \(\alpha_e\ge0\) proves PO8.

Without the separator assumption, the same argument through the first line of PO12 proves \(-\operatorname{Cov}(\mathsf A,S_e)\succeq0\). It becomes the actual conditional-covariance statement precisely when PO5 is available. The infinite-state passage is given in Section 8. QED.

For single upper-spin sources the resulting kernel is
\[
 B_e(x,y)
   =\kappa(\sigma_x,\sigma_{\theta y},\sigma_i,\sigma_j)
     -\kappa(\sigma_x,\sigma_y,\sigma_i,\sigma_j),
      \qquad x,y\in H.
 \tag{PO13}
\]
This is the CC16 difference, now positive semidefinite on arbitrary real upper-source coefficients. CC's nonnegative-source theorem separately makes this raw-spin kernel entrywise nonnegative. Neither property says that the difference of arbitrary two nonpositive cumulants has a sign without the reflection structure.

## 4. Where the matrix order acts

For two signed upper sources, PO7 gives the useful source Cauchy inequality
\[
 |\mathsf B_e(U,V)|^2
       \le\mathsf B_e(U,U)\mathsf B_e(V,V).
 \tag{PO14}
\]
It does not require their mixed response to be positive. The order says that every signed linear combination has nonincreasing conditional variance; it does not say that every mixed covariance entry is nonincreasing.

There is no corresponding general Loewner inequality in the **plane indices** \(i,j\) for a fixed \(U\). Indeed the matrix
\[
 T_{ij}=\operatorname{Cov}_\pi(v_U,\sigma_i\sigma_j)
 \tag{PO15}
\]
has diagonal zero. A negative-semidefinite matrix with zero diagonal must vanish identically. Nonzero plane pair responses are possible.

For an explicit finite reflection graph, take plane vertices \(i,j\), one upper spin \(x\), its reflection \(x'\), and the four edges \(xi,xj,x'i,x'j\), each of coupling \(J>0\). There is no other edge. For \(U=\sigma_x\),
\[
 E(U\mid\mathcal B)=\tanh[J(\sigma_i+\sigma_j)],\qquad
 v_U=
 \begin{cases}
   \operatorname{sech}^2(2J),&S_e=+1,\\
   1,&S_e=-1.
 \end{cases}
 \tag{PO16}
\]
Both plane events have positive probability. Hence \(T_{ij}<0\), and the \(2\)-by-\(2\) plane-index matrix has eigenvalues \(\pm|T_{ij}|\). This example checks the index boundary in the finite theorem's class; it makes no scaling claim about the prescribed cubic model.

Consequently, a plane quadratic form with a positive-semidefinite coefficient matrix is not in general an allowed monotone direction: its off-diagonal coefficients can have either sign. The permitted direction in PO8 is nonnegativity of the individual aggregated pair coefficients. Nor does PO10 control an arbitrary even plane monomial or arbitrary nonlinear upper observable. The source must remain linear in the spins for the stated DSS application.

## 5. Pair alignment and an intrinsic matrix bound

Let \(g_e=E_\pi S_e\), \(p_\pm=(1\pm g_e)/2\), and
\[
 \mathsf K_\pm=E_\pi[\mathsf V\mid S_e=\pm1].
 \tag{PO17}
\]
Finite energy makes \(p_\pm>0\) for distinct vertices in the original finite-coupling model and its finite perturbations. In a zero-field ferromagnet \(0\le g_e<1\). Binary conditioning gives the exact identity
\[
 \boxed{\mathsf B_e
   =\frac{1-g_e^2}{2}(\mathsf K_--\mathsf K_+).}
 \tag{PO18}
\]
Thus PO-A proves \(\mathsf K_-\succeq\mathsf K_+\succeq0\): annealed conditional fluctuations are no smaller when this plane pair is misaligned. This comparison is between two actual event-conditioned averages of the same conditional kernel.

Since \(\mathsf K=p_+\mathsf K_++p_-\mathsf K_-\), we also have
\[
 \begin{split}
 \mathsf B_e
   &=(1+g_e)(\mathsf K-\mathsf K_+)\\
   &=(1-g_e)(\mathsf K_--\mathsf K),
 \end{split}
 \qquad
 \boxed{0\preceq\mathsf B_e\preceq(1+g_e)\mathsf K\preceq2\mathsf K.}
 \tag{PO19}
\]
This estimate uses the actual signed-source conditional variance, not the variance of an absolute source envelope. In particular, \(\ker\mathsf K\subseteq\ker\mathsf B_e\). On the range of \(\mathsf K\), its Moore--Penrose normalization satisfies
\[
 0\preceq
 \mathsf K^{\dagger/2}\mathsf B_e\mathsf K^{\dagger/2}
 \preceq(1+g_e)I.
 \tag{PO20}
\]
This is a finite-dimensional statement and assumes no invertibility or unspecified infinite-operator domain.

For completeness, the credited DSS kernel also gives an elementary pointwise bound. PO11 and the repeated-spin identity imply
\[
 H^{ij}(x,x)=G(i,x)G(j,x).
 \tag{PO21}
\]
A positive-semidefinite kernel is bounded by the product of its diagonal square roots. With \(b_i(U)=\sum_{x\in H}|u_x|G(i,x)\), reflection of \(i,j\) and Cauchy--Schwarz give
\[
 \begin{split}
 0\le B_e(U,U)
 &\le
   \left(2\sum_{x\in H}|u_x|
                   \sqrt{G(i,x)G(j,x)}\right)^2\\
 &\le4b_i(U)b_j(U).
 \end{split}
 \tag{PO22}
\]
Combining PO22 and PO14 yields
\[
 |B_e(U,V)|
   \le4\sqrt{b_i(U)b_j(U)b_i(V)b_j(V)}.
 \tag{PO23}
\]
This self-contained bound is a consequence of the source-index positivity. It is not claimed to replace QR's sharper or more general coefficient-sensitive attachment analysis.

## 6. Physical pair perturbations and the exact one-pair formula

Let \(W=\sum_{e\in E}\alpha_eS_e\), \(\alpha_e\ge0\), with \(E\) finite, and set
\[
 \frac{d\mu_s}{d\mu}
       =\frac{e^{sW}}{E_\mu e^{sW}},\qquad
 \mathsf K(s)=E_{\pi_s}\mathsf V.
 \tag{PO24}
\]
This adds \(s\alpha_e\) to each indicated plane pair coupling; an absent edge has initial coupling zero. On any parameter interval on which all final couplings remain nonnegative, PO-A applies at every \(\mu_s\). Because the conditional kernels stay fixed,
\[
 \boxed{\mathsf K'(s)
   =\operatorname{Cov}_{\pi_s}(\mathsf V,W)
   =-\sum_e\alpha_e\mathsf B_{e,s}\preceq0.}
 \tag{PO25}
\]
Integrating gives the corresponding finite-change matrix order. This proves an order of actual physical measures; the derivative does not compare two freely chosen conditional boundary kernels.

For one pair with unit coefficient, binary algebra gives the signed-source matrix version of CC19:
\[
 \boxed{
 \begin{split}
 \mathsf K(s)-\mathsf K(0)
     &=-\frac{\tanh s}{1+g_e\tanh s}\,\mathsf B_e,\\
 \mathsf K'(s)
     &=-\frac{\mathsf B_e}
             {(\cosh s+g_e\sinh s)^2}.
 \end{split}}
 \tag{PO26}
\]
The identities hold for every finite real \(s\), since the density is positive and bounded. Their ferromagnetic interpretation uses \(J_e+s\ge0\). In particular, deleting an existing plane edge of strength \(J_e\ge0\) gives
\[
 \boxed{\mathsf K_{\mathrm{del}}-\mathsf K
    =\frac{\tanh J_e}{1-g_e\tanh J_e}\,\mathsf B_e\succeq0.}
 \tag{PO27}
\]
For the original nearest-neighbor plane edge \(J_e=\beta_c\).

Combining PO26 with the intrinsic PO19 gives the one-edge relative bounds
\[
 \frac{1-\tanh s}{1+g_e\tanh s}\,\mathsf K
        \preceq\mathsf K(s)\preceq\mathsf K
        \quad(s\ge0),
 \tag{PO28}
\]
and
\[
 \mathsf K\preceq\mathsf K_{\mathrm{del}}
   \preceq\frac{1+\tanh J_e}{1-g_e\tanh J_e}\,\mathsf K
   \preceq e^{2J_e}\mathsf K.
 \tag{PO29}
\]
The strengthening limit \(s\to+\infty\) is \(\mathsf K_+\). The formal negative-infinite tilt converges to \(\mathsf K_-\), but it is not a ferromagnetic path with nonnegative pair strength. Multi-edge scale estimates and their divergence costs are separate batch work, not a claimed new result of this one-edge calculation.

## 7. Full antisymmetric moment generating functions

For any real vector \(\xi\in\mathbb R^m\), define
\[
 \begin{split}
 \mathscr R_\xi(\tau)
    &=E[e^{\xi^{\mathsf T}\mathbf U}\mid\mathcal B]\,
      E[e^{-\xi^{\mathsf T}\mathbf U}\mid\mathcal B]\\
    &=E[e^{\xi^{\mathsf T}\mathbf D}\mid\mathcal B],\\
 \mathcal Z_s(\xi)&=E_{\mu_s}e^{\xi^{\mathsf T}\mathbf D}
                   =E_{\pi_s}\mathscr R_\xi .
 \end{split}
 \tag{PO30}
\]
The second equality uses actual conditional iid. At fixed finite support these functions are bounded for every fixed \(\xi\), and \(\mathscr R_\xi\ge1\) by conditional Cauchy--Schwarz. As in PO24, the function \(\mathscr R_\xi(\tau)\) is unchanged by the plane tilt.

**Theorem PO-B.** For each fixed \(\xi\in\mathbb R^m\) and every physical ferromagnetic interval of PO24,
\[
 \boxed{
 \frac{d}{ds}\log\mathcal Z_s(\xi)
 =E_{\mu_s^{\,\xi\mathbf D}}W-E_{\mu_s}W
 \le0.}
 \tag{PO31}
\]
Here \(\mu_s^{\,\xi\mathbf D}\) is the actual normalized source tilt by
\(e^{\xi^{\mathsf T}\mathbf D}\). Thus all real multivariate antisymmetric moment generating functions are ordered under nonnegative pair strengthening.

**Proof.** Reflection followed by global spin flip leaves the zero-field base law invariant. It also leaves \(\xi^{\mathsf T}\mathbf D\) invariant, while sending every plane spin to its negative. Hence
\[
 E_{\mu_s^{\,\xi\mathbf D}}\sigma_i=0\quad(i\in P).
 \tag{PO32}
\]
The source is a real linear external field of arbitrary signs. DSS, applied to this field at the same plane-coupling base, therefore gives
\[
 g_{e,s}(\xi):=E_{\mu_s^{\,\xi\mathbf D}}S_e
   =\operatorname{Cov}_{\mu_s^{\,\xi\mathbf D}}(\sigma_i,\sigma_j)
   \le E_{\mu_s}S_e=g_{e,s}(0).
 \tag{PO33}
\]
Summing with \(\alpha_e\ge0\) and differentiating the two finite-density normalizing factors proves PO31. It also proves
\[
 \operatorname{Cov}_{\pi_s}(\mathscr R_\xi,S_e)\le0.
 \tag{PO34}
\]
The generating-function argument itself needs only reflection invariance and zero-field symmetry; the conditional product in PO30 identifies its plane function in the separator model. QED.

For a single pair, let \(g_e(\xi)=E_{\mu^{\,\xi\mathbf D}}S_e\) at the unperturbed base. Exact binary partition algebra gives
\[
 \boxed{\frac{\mathcal Z_s(\xi)}{\mathcal Z_0(\xi)}
   =\frac{\cosh s+g_e(\xi)\sinh s}
          {\cosh s+g_e(0)\sinh s}
   =\frac{1+g_e(\xi)\tanh s}
          {1+g_e(0)\tanh s}.}
 \tag{PO35}
\]
All denominators are strictly positive for finite real \(s\). By PO33, this ratio is at most one for \(s\ge0\), and at least one for \(s\le0\). In particular PO35 is a full-source exact counterpart of the deletion formula PO27.

If \(\mathcal Z_\pm(\xi)=E[e^{\xi^{\mathsf T}\mathbf D}\mid S_e=\pm1]\), PO34 and binary conditioning give
\[
 \mathcal Z_+(\xi)\le\mathcal Z_-(\xi)
       \qquad(\xi\in\mathbb R^m).
 \tag{PO36}
\]
This is a Laplace-transform comparison for the actual pair-alignment events. It asserts neither stochastic order nor convex order of these vector laws.

The quadratic expansion, uniform in the plane at fixed bounded source, is
\[
 \mathscr R_\xi
       =1+\xi^{\mathsf T}\mathsf V\xi+O(|\xi|^4).
 \tag{PO37}
\]
The conditional law of \(\mathbf D\) is symmetric by iid exchange, so its odd total-degree terms vanish. Expanding PO34 at zero recovers PO7. Conversely, the second-order inequality alone would not imply PO31 at all source strengths. No coefficientwise sign for every higher even moment or cumulant is inferred from the full generating-function order.

Nor is PO31 monotonicity in the magnitude of a signed magnetic source. DSS's Remark 1.4 warns that the latter inference fails in general. The monotone variable here is a nonnegative **plane pair coupling**, with the antisymmetric source held fixed.

## 8. Infinite-state and summable-source passages

All initial differentiations can be performed on finite reflection-symmetric free boxes containing the marked vertices and finite source supports. Zero-field cylinder moments converge to the prescribed free state. The finite quadratic inequality PO10, its reflected difference PO12, and the resulting finite source matrices therefore pass entrywise to that state.

After this limit, the already proved original conditional-product theorem identifies the cylinder \(\mathsf A\) with \(E[\mathsf A\mid\mathcal B]=\mathsf V\). We do not assume that finite-box conditional covariances, conditioned on different finite planes, themselves converge to the full-plane conditional covariance.

Finite plane tilts and finite magnetic source tilts cause no additional limit problem. For every bounded cylinder observable \(F\) and fixed finite perturbation \(T\),
\[
 E_{\mu_\Lambda^T}F
   =\frac{E_{\mu_\Lambda}(Fe^T)}{E_{\mu_\Lambda}e^T}
   \longrightarrow
     \frac{E_\mu(Fe^T)}{E_\mu e^T}.
 \tag{PO38}
\]
The numerator and denominator are cylinder expectations and the limiting denominator is positive. In the relevant finite boxes the perturbed couplings are nonnegative. Thus the same argument passes DSS and PO33 to each \(\mu_s\); this is the finite-field passage already written in [WC, Section 3](weak-channel.md).

For an upper source with \(\sum_x|u_x|<\infty\), finite truncations converge in the spin sup norm. Conditional first and second moments consequently converge in \(L^\infty(\pi)\), and exponential source factors converge uniformly on every compact real source-parameter set. All displayed finite-source identities and inequalities extend by this truncation, performed at each fixed physical mesh before any mesh limit. This covers summable upper-half-space Schwartz sources. It does not assert a Gibbs construction for a nonsummable external field.

For compact smooth upper tests with a positive physical distance from the plane, \(U_a=ca^{3-\Delta}\sum_x f(ax)\sigma_x\) has finite support at every \(a>0\). The signs above hold at each original real mesh, regardless of whether the power normalization has a limit.

## 9. Actual scale information and the unpaid gap

The response matrix order rules out cancellation in a signed-source **quadratic form** and makes plane coupling a controlled direction for the antisymmetric bulk experiment. PO19 is an intrinsic relative bound, PO22 is an attachment upper bound, and PO35 retains the entire real source dependence under a single pair perturbation. None of these upper bounds gives a nonzero continuum-scale response.

There is already a substantially stronger obstruction for local normalized quadratic witnesses in unit 3.3.10 QR. Its premise QR11 is \(b_a\ne0\) and
\[
 \sup_{a\in\mathcal A}
 E_\mu\left[\left(b_a\sum_x\rho(ax)\sigma_x\right)^2\right]\le M<\infty,
 \qquad
 \rho\in\mathcal S(\mathbb R^3),\quad
 \rho\ge0,\quad \rho\ge1\ \hbox{on }[-2,2]^3.
\]
The mesh set \(\mathcal A\) and normalization \(b_a\) are the original ones; put \(q_a=a^3/|b_a|\). Take \(U_a=b_a\sum_x f(ax)\sigma_x\) and \(V_a=b_a\sum_x g(ax)\sigma_x\), with fixed real \(f,g\in C_c^\infty(H_{\mathbb R})\) at a positive physical distance from the plane. For a nonzero aggregated pair coefficient vector whose endpoints lie in a fixed bounded physical plane patch, QR13--QR16 give
\[
 \frac{|\operatorname{Cov}(A_{U_aV_a},W_{\alpha_a})|}
      {\sqrt{\operatorname{Var}(W_{\alpha_a})}}
 \le C M^2q_a^2\sqrt{N_{\mathrm{eff}}(\alpha_a)},
 \qquad
 N_{\mathrm{eff}}=\frac{\|\alpha_a\|_1^2}{\|\alpha_a\|_2^2},
 \tag{PO39}
\]
with the corresponding bounds \(CM^2q_a^2r_a/a\) for pair range \(r_a\), and \(CM^2q_a^2\sqrt{D_a}/a\) for maximum pair degree \(D_a\). The original conditional-product input identifies this same cylinder response with the response of \(\mathsf V\). QR's coefficients \(\alpha_a\) may have either sign.

At \(b_a=ca^{3-\Delta}\), QR already proves vanishing for
\[
 r_a=o(a^{-(2\Delta-1)}),\qquad
 D_a=o(a^{-(4\Delta-2)}).
 \tag{PO40}
\]
These are prior results and not new signed extensions. They explain why the present sign does not turn a bounded-degree local plane-bond witness into a positive normalized scaling certificate.

Under the additional, still unpaid H2 and G of PK, the actual conditional covariance of every fixed finite upper-source vector converges in every finite \(L^p\) to the deterministic Gaussian innovation covariance \(V-C^{\mathrm{ref}}\) (PK33). The order proved here is compatible with that conclusion. A useful contradiction would still require a strictly positive response that survives the original normalization with a justified change-of-measure cost, or another direct non-Gaussian observable. Neither follows from a nonzero finite-graph response or from positivity alone.

The full original problem also still requires the pure power normalization and exponent, all real mesh convergence, all Schwartz mixed moments, non-Gaussianity, the OS and clustering requirements, separated-point regularity, and the complete conformal covariance stipulated in the input. No part of this manuscript silently supplies those remaining conclusions.

## 10. Source, read-scope, and formation record

The repository baseline for this continuation's read-only audit is remote main **93a401730c0d8262bf7eeeee05d8dd5cc145657a**. Other units were not edited.

**DSS.** Jian Ding, Jian Song, Rongfeng Sun, *A New Correlation Inequality for Ising Models with External Fields*, [arXiv:2107.09243v3](https://arxiv.org/abs/2107.09243v3), version dated 28 March 2022. The original HTML/PDF model convention, Theorem 1.1, Corollary 1.3 equation (1.4), Remarks 1.2/1.4, and Section 3's deduction of the corollary were inspected. The adopted external statement is precisely the finite nonnegative-coupling comparison PO9 for arbitrary finite real fields. The complete induction proving Theorem 1.1 was not independently re-audited.

**DG.** Unit 3.3.2, work/dss-positivity-and-uniform-gaussian-width-comparison.md, Git blob **cce3b5bb7de1576964dc45c822f072c67309579a** at the baseline. Its core Sections 1--8 were inspected during the assigned unit audit; Section 2 and the fixed-support passage of Section 3 were read again for this derivation. The zero-field curvature kernel PO11 is already DG14. A targeted search of that full body did not find this physical plane conditional-response or antisymmetric-MGF statement. This bounded overlap check makes no global literature priority claim.

**CC.** This unit's work/conditional-cumulant.md, blob **0f31bc91afb452a16bf23c863f7caef3dbb7d0ac**. Section 5 was read in full, including CC14--CC19, along with the stated signed-source limitation and relevant scaling and Gaussian-compatibility sections. The original physical conditional-response identity and single-pair algebra are credited to CC; they are rederived at the needed matrix scope here. The folded disagreement proof is not a premise of PO-A.

**WC and PK.** This unit's work/weak-channel.md, blob **d180a5478cda0df5ca1f3f59d9f7151a3be67430**, Section 3 was read in full. work/positive-kernel.md, blob **bd7ecb55c8e1e88e30d93ef7287000d8c5630828**, Sections 2 and 6 were read for the adopted conditional-product interface and the Gaussian conditional-covariance conclusion. This manuscript does not claim a fresh independent review of PK's IF/LS ancestry.

**QR.** Unit 3.3.10, work/plane-pair-coercivity.md, blob **a9567a4a5df502e379255cda5002241024ddaebe**, was fetched from the fixed baseline and read in full. PO39--PO40 are explicitly its existing results. Its upstream LP/GG/M sources were not independently re-audited for this manuscript. The broader PL/PV/NP related results were reported by the parallel source audit; no theorem from an unread body is used here.

Root supplied the core antisymmetric-source curvature idea and is a contributor. The present author checked its source/index boundary, developed the pair-alignment matrix and full-source generating-function arguments, and checked overlap with DG and QR. Neither contributor is an independent reviewer. The author handoff records this freeze and the requested review scope.

No old checker, Monte Carlo, numerical enumeration, or numerical theorem test was run for this manuscript. PO16 is an exact four-spin calculation in the text. Only this new main manuscript and its assigned new handoff were written; no GitHub or Forum mutation was made by this author.
