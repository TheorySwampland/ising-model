# A homogeneous thermal window on the positive classical branch

Date: 2026-10-12. Assume \(A_c>0\) in the [classical field-limit theorem](classical-field-limit.md). The prescribed critical state then has \(G_c(x)\asymp(1+|x|)^{-1}\), and its classical spin field converges with all Schwartz moments to the nondegenerate Coulomb Gaussian field. This note extends the preceding compact-cooling result to a temperature change on **every** lattice edge. The finite free-box approximation and its source normalizer are retained throughout.

For every sequence \(\beta_N\le\beta_c\) satisfying

\[
0\le N^2(\beta_c-\beta_N)\le\Lambda<\infty,
\tag{1}
\]

the field \(N^{-5/2}\sum_x\sigma_x f(x/N)\) under the actual homogeneous free state at \(\beta_N\) has the same full strong-\(\mathcal S'\) Gaussian limit and all the same mixed Schwartz moments as at criticality. In particular,

\[
\boxed{A_c>0\quad\Longrightarrow\quad
(\beta_c-\beta)\chi_\beta\longrightarrow\infty
\qquad(\beta\uparrow\beta_c),}
\tag{2}
\]

where \(\chi_\beta=\sum_xG_\beta(x)\) is the original homogeneous susceptibility. This is a strict divergence of the mean-field susceptibility amplitude, not a strict inequality for a susceptibility exponent. It neither decides the sign of \(A_c\) nor contradicts the positive branch.

The proof combines three inherited finite inputs: the fourth-only clock coupling comparison, ordinary free-box variance capture, and the native fourth-root mass estimate. The fourth-root estimate is essential here because it needs no lower bound for the source potential at the free boundary. The preceding square-root compact-mass argument used such a lower bound and cannot simply be applied to a whole free box.

## A fixed free box retains a vanishing defect

Fix \(0\ne f\in C_c^\infty((-1,1)^3)\), \(f\ge0\), and put, for every sufficiently large real \(N\),

\[
w_x=f(x/N),\qquad M_N=\sum_xw_x\sigma_x,\qquad
V_N=E_cM_N^2,\qquad
\delta_N=\frac{3V_N^2-E_cM_N^4}{2V_N^2}.
\tag{3}
\]

The adopted classical theorem gives

\[
N^{-5}V_N\longrightarrow A_c I_f>0,\qquad
I_f=\iint\frac{f(u)f(v)}{|u-v|}\,du\,dv,
\qquad \delta_N\longrightarrow0.
\tag{4}
\]

Let \(B_{N,L}=\{x\in\mathbb Z^3:|x|_\infty<\lceil LN\rceil\}\), with \(L\) fixed and sufficiently large. Write \(V_{N,L}\), \(K_{N,L}=3V_{N,L}^2-E_{B_{N,L},c}^{\mathrm f}M_N^4\), and \(\delta_{N,L}=K_{N,L}/(2V_{N,L}^2)\) for the genuine critical free-box quantities. The inherited [uniform free-box capture](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/native-component-finite-volume-localization.md#deterministic-free-box-variance-capture-is-unconditional), including rounding \(N\) upward in its integer-radius version, gives

\[
1-\rho_L\le\frac{V_{N,L}}{V_N}\le1,
\qquad \rho_L\le\frac{C}{L-1},\qquad \rho_L\longrightarrow0.
\tag{5}
\]

Choose \(L\) with \(\rho_L<1/2\). The fourth-only coupling inequality, in the exact scope adopted and derived in [local magnetic response, (10)–(13)](local-magnetic-response.md#the-fourth-only-coupling-sign-and-its-source-boundary), gives

\[
0\le K_{N,L}\le 2\delta_N V_N^2,
\qquad
0\le\delta_{N,L}\le\frac{\delta_N}{(1-\rho_L)^2}
\longrightarrow0.
\tag{6}
\]

To apply it, embed \(B_{N,L}\) in a larger free box, set all edges leaving or outside \(B_{N,L}\) to zero, retain zero source coefficients outside, and then increase those couplings to \(\beta_c\). The raw fourth deficit increases. Exhaust the larger box at fixed \(N,L\). This uses monotonicity of the **raw** fourth deficit; no monotonicity of its variance-standardized ratio is claimed. The separate finite clock proof is the adopted input, rather than a general higher-cumulant coupling theorem.

## Cooling every edge of the finite box

Let \(Q_{N,L}\) be the genuine critical free-box native law: ordered marks have weights \(w_aw_bG_{B_{N,L},c}(a,b)/V_{N,L}\), and \(S\) is the complete marked occupied parity component. Repeated marks remain marked. For \(x\in B_{N,L}\), set

\[
F_x=E_{B_{N,L},c}[M_N\sigma_x],\qquad
\mathcal B_{N,L}=\big\|(G_{B_{N,L},c}(x,y)^2)_{x,y\in B_{N,L}}\big\|_{\rm op}.
\]

The exact finite [native second-moment estimate](../../critical-3d-ising-conformal-limit-2/msg/native-capacity.md#native-second-moment), equations (9)–(10), is

\[
\left(E_{Q_{N,L}}|S|\right)^4
\le
\frac{4\delta_{N,L}|B_{N,L}|^2\mathcal B_{N,L}
\sum_{x\in B_{N,L}}F_x^4}{V_{N,L}^2}.
\tag{7}
\]

It follows by taking two independent native components, applying the native-to-augmented two-visit upper bound, and comparing their intersection probability with the original fourth defect. The coefficientwise finite statement has no power-exponent restriction. We apply that statement directly at the Coulomb endpoint, rather than invoking a strict-\(p>1\) corollary outside its declared range.

GKS and the actual critical infrared bound give

\[
G_{B_{N,L},c}(x,y)\le\frac{C}{1+|x-y|},\qquad
\sup_xF_x\le C_fN^2,\qquad
\mathcal B_{N,L}\le C_LN.
\tag{8}
\]

The potential bound follows by summing the kernel over the source support; no lower potential bound is needed. The matrix norm is bounded by its maximum row sum, and the shell sum of \((1+|z|)^{-2}\) over a box of radius \(O(LN)\) is \(O_L(N)\). Since \(|B_{N,L}|=O_L(N^3)\) and \(V_{N,L}\ge c_fN^5\), (7) yields

\[
\boxed{E_{Q_{N,L}}|S|\le C_{f,L}N^2\delta_{N,L}^{1/4}.}
\tag{9}
\]

Now change **all** internal edge couplings of this free box from \(\beta_c\) to \(\beta_N\). For large \(N\), (1) keeps them above \(\beta_c/2\), and their common high-temperature attenuation satisfies

\[
1-\frac{\tanh\beta_N}{\tanh\beta_c}
\le C(\beta_c-\beta_N)\le C\Lambda N^{-2}.
\tag{10}
\]

The inherited exact [native attenuation comparison, (4)](../../critical-3d-ising-conformal-limit-2/msg/native-thermal-stability.md#exact-finite-continuity) retains the changed source variance in its Radon–Nikodym derivative. Degree six gives at most \(3|S|\) occupied native edges, so

\[
\boxed{
\max\left\{
1-\frac{V_{N,L}(\beta_N)}{V_{N,L}},\
\|Q_{N,L,\beta_N}-Q_{N,L}\|_{\rm TV}
\right\}
\le C_{f,L}\Lambda\delta_{N,L}^{1/4}\longrightarrow0.
}
\tag{11}
\]

Every edge of the finite free graph is cooled, including those next to its boundary. There is no uncaptured boundary layer. Constants can depend on the fixed \(L\); the vanishing in (6) holds before \(L\) is increased.

## Passage to the homogeneous infinite state

Let \(V_N(\beta_N)=E_{\beta_N}^{\mathrm f}M_N^2\). Ordinary GKS domain and temperature monotonicity give

\[
V_{N,L}(\beta_N)\le V_N(\beta_N)\le V_N.
\tag{12}
\]

For each fixed large \(L\), (5) and (11) therefore imply, uniformly over \(0\le\beta_c-\beta_N\le\Lambda/N^2\),

\[
\liminf_{N\to\infty}\frac{V_N(\beta_N)}{V_N}
\ge1-\rho_L.
\]

Let \(L\to\infty\) only after this limit. Thus

\[
\boxed{\frac{V_N(\beta_N)}{V_N}\longrightarrow1.}
\tag{13}
\]

This is a comparison with the genuine homogeneous subcritical state. It does not identify an infinite uniformly cooled Gibbs law with the bounded local reweighting used for the earlier compensation path.

For any finite family of compact real smooth tests \(g_j\), choose a nonnegative compact smooth envelope \(f\) and constants with \(|g_j|\le C_jf\), enlarging the reference source cube by a fixed factor if necessary. The inherited [ordered FK source-envelope coupling](../../critical-3d-ising-conformal-limit/work/near-critical-normalization.md#a-coupling-controlled-by-a-variance-deficit) yields

\[
E\sum_j\left|
N^{-5/2}\sum_xg_j(x/N)(\sigma_x-\tau_x)
\right|^2
\le C_{(g_j)}N^{-5}[V_N-V_N(\beta_N)]\longrightarrow0,
\tag{14}
\]

where \(\sigma\) has the critical law and \(\tau\) the homogeneous \(\beta_N\) law. Apply the finite coupling first and exhaust at each fixed \(N,\beta_N\); compactness passes the finite spin marginals and their bounded source moments. No globally absolutely continuous likelihood between the two infinite Gibbs measures is asserted.

The common bound \(G_{\beta_N}\le G_c\le C/(1+|x|)\) gives the same Schwartz covariance seminorm bounds and the same even-moment domination as in the classical field-limit proof. Consequently the subcritical fields are tight in strong \(\mathcal S'\), their Schwartz tails are uniformly negligible, and each fixed mixed moment is uniformly integrable. Compact-test identification through (14), followed by Schwartz approximation, proves the field and all-moment assertion after (1), for all real \(N\to\infty\).

## The complete homogeneous native record

The same argument also controls the original complete native parity record under homogeneous cooling. The inherited reflected screen and exact recordwise localization, [equations (17) and (22)](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/native-component-finite-volume-localization.md), hold at every homogeneous \(\beta\le\beta_c\). Put \(n_N=\lceil N\rceil\); the source is supported in \(\Lambda_{n_N}\). They give

\[
\|Q_{N,\beta}-Q_{N,L,\beta}\|_{\rm TV}
\le\frac{12W_N^2G_\beta(2(R_N-n_N)e_1)}{V_N(\beta)},
\qquad R_N=\lceil LN\rceil,
\tag{15}
\]

Here \(W_N=\sum_xw_x=O_f(N^3)\). To retain the scope of that input, first work on a common reflection-symmetric torus, pass its finite boundary-hit cylinder event to the unique homogeneous free state, and then use recordwise domination on all records contained in the box. At fixed \(N,\beta\), the right side tends to zero as the containing integer box radius tends to infinity, proving finiteness of the marked component before the complete-record total-variation identity is used. The proof uses no comparison of normalized parity laws under temperature change.

By (13), \(V_N(\beta_N)\ge c_fN^5\) eventually. GKS and the Coulomb upper bound give \(G_{\beta_N}(2(R_N-n_N)e_1)\le C/[(L-1)N]\) for all sufficiently large \(N\). Thus the limsup of (15) is at most \(C_f/(L-1)\), at both \(\beta_N\) and \(\beta_c\). The triangle inequality and (11), with \(N\to\infty\) first, prove

\[
\boxed{\|Q_{N,\beta_N}-Q_{N,\beta_c}\|_{\rm TV}\longrightarrow0.}
\tag{16}
\]

Each law retains the same source coefficients and its own correct endpoint normalizer. The conclusion concerns the complete marked odd component, not the full spin configuration, the even current counts, or all unmarked background loops.

## Strict susceptibility-amplitude divergence

For every \(\beta<\beta_c\), the convolution bound on \(\ell^2(\mathbb Z^3)\) gives

\[
V_N(\beta)
\le\|w_N\|_2^2\chi_\beta,
\qquad N^{-3}\|w_N\|_2^2\longrightarrow J_f:=\int f^2>0.
\tag{17}
\]

Fix any \(\lambda>0\), put \(\varepsilon=\beta_c-\beta\), and choose the real scale \(N=(\lambda/\varepsilon)^{1/2}\). Equation (13) applies because \(N^2\varepsilon=\lambda\). Equations (4) and (17) imply

\[
\liminf_{\beta\uparrow\beta_c}
(\beta_c-\beta)\chi_\beta
\ge\lambda\frac{A_cI_f}{J_f}.
\tag{18}
\]

The constant \(A_cI_f/J_f\) is strictly positive and independent of \(\lambda\). Since each finite \(\lambda\) is allowed, (18) proves (2). The parameter \(\lambda\) is made arbitrarily large **after** the nearcritical liminf; no uniform rate in growing \(\lambda_N\) is assumed.

Equivalently, a finite subsequential upper bound on \((\beta_c-\beta)\chi_\beta\) would force \(A_c=0\). This is a consequence for the actual thermal family, and supplies no such upper bound. A slowly varying divergence is allowed, so no numerical exponent is inferred.

## Provenance and remaining scope

The native finite second-moment inequality and attenuation identity, the fourth-only clock comparison, the free-box capture theorem, and the FK field transport are inherited inputs whose relevant proof scopes were read. Their combination was developed with the magnetic-response investigator, who identified that the fourth-root finite estimate avoids the missing boundary-potential lower bound. No new independent review or numerical test is claimed. Earlier compact thermal stability and energy-independence statements do not by themselves provide (12)–(13); the fixed-box raw-deficit transfer is what permits cooling every edge before homogeneous exhaustion.

The result still assumes \(A_c>0\). It is compatible with a critical Gaussian spin field whose bare \(N^{-2}\) homogeneous temperature change remains invisible. Identifying the actual thermal crossover or obtaining a nonzero covariance-transported shape response requires further input. Neither a free-half-space Dirichlet upper bound nor the original anomalous, non-Gaussian conformal limit is established here.
