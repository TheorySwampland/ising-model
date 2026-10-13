# First-moment control and a pooled scalar observer for the original response

**BSC-v1 complete author candidate; Ising 3.3.6; 2026-10-12 UTC. Sole mathematical author: /root. Independent review votes: 0.** This manuscript uses the actually reviewed and author-accepted PMS matrix sign, the accepted WD original-observer likelihood estimates, and the paid GRM/CMU moment interfaces. Its complete content and all unnumbered arguments require a new whole nonauthor review. The original nonGaussian critical three-dimensional Ising conformal full-limit target remains OPEN.

PMS already controls the entire conditional matrix energy by the original scalar channel using a mixed moment of order p>2. The deduction here is different in scope: the leading **bounded-observer** coefficient is comparable to that scalar channel using its first mixed moment. An explicit sign/tanh function of the same ordinary pool reads the scalar channel at first order without using the hidden-selection matrix in its formula. Such pooled sign/tanh probes are already present in SSG's full-source and block constructions; their invention is not claimed. Here their exact coefficient, uniform error and applicability to the actual ordinary pool with the full target U are proved.

## 1. Keep the original selected experiment

For every real R>=1 use the literal infinite free zero-field critical nearest-neighbor model on Z cubed and the full Gaussian source
\[
 w_R(z)=e^{-|z|^2/(2R^2)},\quad W_R=\sum_z w_R(z),\quad
 \lambda_R=\sum_z w_R(z)G_c(z),\quad
 V_R=\sum_{z,t}w_R(z)w_R(t)G_c(z-t)>0.
 \tag{BSC1}
\]
The original law P_R keeps two independent ordered priors
\(\pi_R(a,b)=w_R(a)w_R(b)G_c(a-b)/V_R\) and
\(\pi_R(x,y)\), the sourced-plus-vacuum integer currents, repeated physical marks, positive even counts, the actual policy and ordinary completion. Its visible record is beta, and its actual pool E_beta includes queried-zero endpoints. The appended law Pbar_R uses the original complete raw-component colors, original augmentation coins and complete-component first signs. Write
\[
 U=M_w^1M_w^2/V,\quad \rho=V^{-1}\sum_D W_D^2,\quad X=W_E/\lambda,
 \quad Y_z^i(\alpha)=\sqrt{\alpha w_z/\lambda}\,\sigma_z^i+Z_z^i,\quad z\in E.
 \tag{BSC2}
\]
The two noise families are independent standard Gaussians. No new spins, complete latent root, outside-pool coordinates or relative physical phases are added to the observer.

A nonnegative j is measurable before all appended kernel colors, coins, first signs and noises. At each fixed R assume m=E_P j<infinity, and fix j before varying alpha. It may depend on hidden original currents and actual future completion. Put d_j(beta)=E_P[j|beta], dnu_j=d_j dP_beta, and let Q_beta,j be the full physical extension averaged over the hidden original data with its true j/d_j posterior. All conditional quantities are zero on d_j=0. At m=0, all unnormalized quantities below are zero; no selected probability or division by m is used.

Use the exact accepted PMS matrix and scalar:
\[
 \begin{split}
 C_{zt}(\beta)&=E_{Q_{\beta,j}}[U\sigma_z^1\sigma_t^2],\\
 A_\beta(z,t)&=1_{\{z,t\in E_\beta\}}\frac{\sqrt{w_zw_t}}{\lambda}C_{zt}(\beta),\\
 e_\beta(z)&=1_E(z)\sqrt{w_z/W_E},\quad P_\beta=e_\beta\otimes e_\beta,\\
 b_\beta&=\langle A_\beta,P_\beta\rangle_{\rm HS},\quad
 H_\beta=\|A_\beta\|_{\rm HS}^2,\quad
 r_\beta=E_{Q_{\beta,j}}\rho,\quad L_\beta=X_\beta r_\beta,\\
 \mathcal J_j&=\int b_\beta\,d\nu_j,\quad
 \mathcal B_j=\int E_\gamma|G_1^{\mathsf T}A_\beta G_2|\,d\nu_j .
 \end{split}\tag{BSC3}
\]
Here gamma is the reference product standard Gaussian law, used only to define the coefficient. The actual observation law remains the shifted Y in BSC2. In the genuine pool W_E>0 because the generating mark belongs to E. On a formal empty pool define e=P=A=b=H=L=0 without division.

PMS6–11 supplies, after the **complete original physical-kernel average**,
\[
 C_{zt}=C_{tz}\ge0,\quad 0\le C_{zt}\le r_\beta,\qquad
 0\le b_\beta^2\le H_\beta\le L_\beta b_\beta\le L_\beta^2,\qquad
 \int L_\beta\,d\nu_j=S_1(j):=E_{\overline P}[jX\rho].
 \tag{BSC4}
\]
The last equality is the conditional tower, not independence. All fixed-scale integrals are finite: X<=W/lambda, rho<=W^2/V and finite mass suffice. The matrix is not declared positive semidefinite or pointwise positive at a fixed colored field. The scalar J is exactly the earlier CMU/WD coefficient
\(E_P[j\mathcal T_N(E)/(\lambda V W_E)]\), with its full kernel expectation and both original source priors. It is nonnegative and linear in j.

## 2. A dimension-independent Gaussian absolute-value comparison

For any real Hilbert–Schmidt matrix A and independent standard Gaussian families G,H,
\[
 \frac2\pi\|A\|_{\rm HS}
 \ \le E|G^{\mathsf T}AH|
 \ \le\sqrt{\frac2\pi}\|A\|_{\rm HS}.
 \tag{BSC5}
\]
This elementary Gaussian estimate is proved here, not claimed as a new general Gaussian theorem. In finite dimensions, condition on G and integrate H:
\(E|G^{\mathsf T}AH|=\sqrt{2/\pi}\,E\|A^{\mathsf T}G\|_2\).
If A is nonzero, let its squared singular values divided by \(\|A\|_{\rm HS}^2\) be t_i>=0 with sum one. The weighted root-mean-square inequality gives
\(\sqrt{\sum_i t_i Z_i^2}\ge\sum_i t_i|Z_i|\).
Its expectation is at least sqrt(2/pi); Cauchy gives the upper expectation at most one. This proves both constants. The zero matrix is immediate.

Finite-coordinate compressions converge to a Hilbert–Schmidt A in Hilbert–Schmidt norm. The corresponding bilinear forms converge in Gaussian L2, since their squared difference expectation is exactly the squared matrix norm difference. Thus their absolute expectations and norms converge, proving the countable version. No Gaussian vector is incorrectly regarded as an l2-valued standard Gaussian. The lower constant is attained by rank one. The upper constant cannot be lowered uniformly over dimension: for A=I_n/sqrt(n), the conditional norm is \(\sqrt{n^{-1}\sum_i Z_i^2}\), whose mean tends to one because the variance of the expression inside the square root is 2/n and \(|\sqrt{x}-1|\le|x-1|\) for x>=0. This is a hand moment argument, with no numerical or symbolic calculation.

Integrating BSC5 and then using BSC4 and ordinary finite-measure Cauchy yields
\[
 \boxed{\quad
 \frac2\pi\,\mathcal J_j\le\mathcal B_j
 \le\sqrt{\frac2\pi}\sqrt{S_1(j)\mathcal J_j},
 \qquad 0\le\mathcal J_j\le S_1(j).
 \quad}\tag{BSC6}
\]
Indeed \(\sqrt{H_\beta}\ge b_\beta\) and
\(\sqrt{H_\beta}\le\sqrt{L_\beta b_\beta}\).
This comparison requires the first mixed moment S_1, not a uniform p>2 or fourth-matrix budget. If J=0 or S_1=0, all displayed coefficients vanish directly. Finite mass at each R is required to define the selected experiment, but no common upper bound on its masses is needed for this **unnormalized** comparison.

## 3. The actual pooled sign/tanh test

Take either \(\psi(t)=\operatorname{sgn}t\), with sign(0)=0, or \(\psi(t)=\tanh t\). Define the visible pooled observations and bounded test
\[
 T_i=\sum_{z\in E}e_\beta(z)Y_z^i
     =\sqrt{\frac{\alpha}{\lambda W_E}}M_{w1_E}^i+\widetilde Z_i,
 \qquad
 F_\psi(\beta,Y)=\frac{1+\psi(T_1)\psi(T_2)}2,
 \qquad
 \mathscr R_{\psi,j}(\alpha)=2E[jUF_\psi(\beta,Y(\alpha))].
 \tag{BSC7}
\]
Conditional on the full pre-noise data, the two tilde Z's are independent standard Gaussians: e has norm one and the noise is independent of beta and the physical kernel. The formula for F uses only beta, the fixed w/lambda normalization and the actual Y coordinates. In particular it uses neither the value nor a conditional reconstruction of hidden j or of A_beta. It is the same measurable function for every allowed j on this base experiment.

For a countable pool the noise series converges in L2 and almost surely at each record, and the spin part converges absolutely. A common measurable version is obtained from fixed enumerated finite prefixes. The full coefficient vector e uses the visible full W_E. Prefix evaluation converges to the displayed full statistic; this does not replace the full normalization by a new prefix normalization. Under either the reference or shifted observation law, each T_i has a Gaussian density conditional on the physical data. Consequently T_i=0 has probability zero and the sign as well as tanh prefix tests converge almost surely. Boundedness and fixed-scale E[j|U|]<infinity justify passing their responses. This is an observation-coordinate passage in the already constructed original law. On a formal empty pool set T_i=0, F=1/2 and response zero.

For each fixed beta, the tanh test is globally 1/sqrt(2)-Lipschitz under the combined l2 norm of perturbations of its two coordinate arrays. Each pooled map has norm one, and the two scalar partial derivatives of F have absolute value at most 1/2. This regularity is stated at fixed record; it does not make beta recoverable from Gaussian coordinates or assert continuity in an unstated record metric.

The two original physical flips keep j and beta fixed and give E_Q U=0. Hence the response equals \(E[jU\psi(T_1)\psi(T_2)]\). Put
\[
 c_\psi=E[Z\psi(Z)],\qquad
 c_{\rm sign}=\sqrt{2/\pi},\qquad
 c_{\tanh}=E[\operatorname{sech}^2 Z]>0 .
 \tag{BSC8}
\]
The tanh identity follows by Gaussian integration by parts, with its bounded derivative and vanishing boundary term. Conditional Gaussian projection gives
\(E[G_z\psi(e\cdot G)]=e_zc_\psi\).
The two independent replicas and the Gaussian L2 limit of the bilinear form therefore imply
\[
 E_\gamma[(G_1^{\mathsf T}A_\beta G_2)
              \psi(e_\beta\cdot G_1)\psi(e_\beta\cdot G_2)]
       =c_\psi^2 b_\beta .
 \tag{BSC9}
\]
No independence between the selected physical replicas is assumed. The calculation uses only independent reference Gaussian families.

## 4. Uniform errors keep the actual likelihood numerator

Let N_alpha(beta,y) be WD's actual selected conditional numerator, and let L_alpha be its likelihood denominator. Thus the posterior of U is N_alpha/L_alpha and its unnormalized response integrates N_alpha against gamma and nu_j. The denominator cancels in that integral; it has not been replaced by one inside an energy. Write \(B_\beta(y)=G_1^{\mathsf T}A_\beta G_2\) and \(m_1(\beta)=E_{Q_{\beta,j}}|U|\). The actual WD18 estimate and its two-phase upper bound give the slightly more explicit combined bound
\[
 \int|N_\alpha-\alpha B_\beta|\,d\gamma
 \le2\alpha m_1X\min(\alpha X,1).
 \tag{BSC10}
\]
For h=alpha X<=1, this is the existing odd/odd numerator remainder \(2m_1h^2\). For h>1, the actual two-phase bound gives \(\|N_\alpha\|_1\le m_1\min(h,1)\), and \(\alpha\|B_\beta\|_1\le m_1h\); their sum is at most 2m_1h. These are exactly WD's polynomial low/high estimates. The proof does not integrate exp(alpha X).

The WD calculation at a record uses its two preserved physical flips, finite m_1, and the square-summable Gaussian shift. It is unchanged for the finite-mass j in Section 1. Equivalently, apply the original WD theorem homogeneously to j_n=j wedge n, since j_n/n<=1<=xi, and pass to j with the actual conditional numerator and denominator. At fixed R, |U|, X and rho are bounded deterministic functions of W,V,lambda, so j domination justifies all these hidden-density limits. This does not assert monotonicity of a conditional matrix or of an energy under increasing j.

Define the actual finite error budget
\[
 D_j(\alpha)=2E_{\overline P}[jX\rho\min(\alpha X,1)],\qquad
 T_{21}(j)=E_{\overline P}[jX^2\rho].
 \tag{BSC11}
\]
The first-sign inequality \(E_\epsilon|U|\le\rho\), holding with j and X fixed, bounds the integrated BSC10 error divided by alpha by D_j(alpha)<=2 alpha T_21(j). Applying it to the bounded product in BSC9 yields
\[
 \boxed{\quad
 \left|\frac{\mathscr R_{\psi,j}(\alpha)}{\alpha}
              -c_\psi^2\mathcal J_j\right|
 \le D_j(\alpha)\le2\alpha T_{21}(j).
 \quad}\tag{BSC12}
\]
This holds for every finite positive alpha and the actual whole-pool observation. The signed response is not asserted nonnegative at a dose whose error exceeds its leading term. If J>0 and T_21>0, every \(0<\alpha\le c_\psi^2J/(4T_{21})\) gives \(\mathscr R_{\psi,j}(\alpha)\ge c_\psi^2\alpha J/2\). If T_21=0, then jXrho=0 except possibly X=0, where it vanishes too, so S_1=J=0 and no such division is made.

The same numerator estimate, applied as in WD to the absolute numerator and its actual quadratic-sign test, gives
\[
 \max\left\{
 \left|\frac{\mathscr A_j(\alpha)}\alpha-\mathcal B_j\right|,
 \left|\frac{\mathscr R_j^{\rm quad}(\alpha)}\alpha-\mathcal B_j\right|
 \right\}
 \le D_j(\alpha)\le2\alpha T_{21}(j).
 \tag{BSC13}
\]
Here A is the original optimal [0,1]-test advantage \( \sup_F|2E[jUF]|\), equal to the L1 posterior integral because E[jU]=0. The quadratic test remains WD's actual test, using its deterministic conditional-law matrix; only F_psi dispenses with that matrix in its formula. The two leading coefficients in BSC12–13 are not equated.

## 5. Exactly which uniform budgets are needed

For any specified family of original real radii and fixed-before-dose densities, suppose
\[
 \sup_R S_1(j_R)\le S_*<\infty,\qquad
 \varepsilon(L):=\sup_R E[j_RX_R\rho_R1_{\{X_R>L\}}]\longrightarrow0
 \quad(L\longrightarrow\infty).
 \tag{BSC14}
\]
Then \(D_{j_R}(\alpha)\le2\alpha L S_*+2\varepsilon(L)\). First fix L, then let alpha tend to zero, then let L grow. This proves uniform linearization under this first-moment tail condition. A uniform bound \(T_{21}\le T_*\) is a sufficient, simpler payment, since epsilon(L)<=T_*/L, and it yields the explicit error \(2\alpha T_*\). Bounded S_1 alone does not assert the displayed uniform tail condition. At a single fixed R, ordinary dominated convergence with S_1 finite does give D_j(alpha)->0.

For every deterministic positive finite alpha_R tending to zero along the same supplied family satisfying BSC14, the following unnormalized vanishing statements are equivalent, and the analogous statements with positive liminf are also equivalent:
\[
 \mathcal J_{j_R}\to0
 \ \Longleftrightarrow\mathcal B_{j_R}\to0
 \ \Longleftrightarrow
 \frac{\mathscr R_{{\rm sign},j_R}(\alpha_R)}{\alpha_R}\to0
 \ \Longleftrightarrow
 \frac{\mathscr R_{\tanh,j_R}(\alpha_R)}{\alpha_R}\to0
 \ \Longleftrightarrow
 \frac{\mathscr A_{j_R}(\alpha_R)}{\alpha_R}\to0
 \ \Longleftrightarrow
 \frac{\mathscr R^{\rm quad}_{j_R}(\alpha_R)}{\alpha_R}\to0 .
 \tag{BSC15}
\]
BSC6 proves the first equivalence and its liminf form with the fixed S_*. BSC12 and c_psi>0 prove the next two; BSC13 proves the last two. No common mass upper bound or comparison speed involving R or a deficit is needed for these unnormalized statements. If S_*=0 all terms vanish directly.

At positive mass, the pointwise normalized comparison is
\((2/\pi)J/m\le\mathcal B/m\le\sqrt{2/\pi}\sqrt{(S_1/m)(J/m)}\);
the divided-response errors are D_j(alpha)/m. Therefore normalized-family conclusions require their corresponding normalized budgets and uniform normalized error, or a supplied common positive mass lower bound together with BSC14. Zero mass is never silently normalized. This paragraph does not infer a positive selected mass.

The already accepted GRM/CMU payments give two concrete applications, with B fixed finite nonnegative:
\[
 \begin{array}{ll}
 0\le j_R\le B\xi_R^\theta,\quad0\le\theta<1,\quad\text{all real }R\ge1:
 &S_1\le B\mathsf M_\theta(1,1),\quad
 T_{21}\le B\mathsf M_\theta(2,1);\\
 0\le j_R\le B\xi_R,\quad R\in\mathcal U_D\text{ for one fixed CMU corridor}:
 &S_1\le B\mathsf M_D(1,1,1),\quad
 T_{21}\le B\mathsf M_D(1,2,1).
 \end{array}\tag{BSC16}
\]
GRM proves its original-law mixed moments at every real radius for a fixed exponent below one; CMU proves the different endpoint payment on one unchanged fixed corridor. The output-field density identity is not used with j left attached. Neither line constructs an original IRM row, its positive mass, a positive J, or an all-real theta=1 estimate. If B=0 everything is zero.

## 6. Energy and geometric restrictions retain their separate conditions

The first-moment coefficient comparison is not an energy comparison. Write \(\mathcal H_j=\int H_\beta\,d\nu_j\). PMS12 still requires p>2 and a common mass upper bound for its unnormalized equivalence with this squared matrix energy. Under BSC16 those extra moments and mass bounds are already paid, so the accepted PMS/WD energy equivalence can be appended on that same family. It does not follow from BSC14 alone. For example, PMS's abstract record with b=L=n on a set of mass n^-2 has J=S_1=1/n, \(\mathcal H=1\) and a rank-one Gaussian coefficient \(\mathcal B=2/(\pi n)\). This hand-defined matrix example obeys BSC4 and shows why an implication to \(\mathcal H\) cannot be inferred from first-moment bounds. It is not a construction of the original Ising law.

For an event A_R measurable before the physical kernel, put h=j1_A. The observer F_psi in BSC7 keeps the same formula, but every conditional matrix for h must be formed with its own h-weighted posterior. The scalar kernel sign gives \(J_h\le J_j\); the positive budgets give \(S_1(h)\le S_1(j)\) and \(D_h(\alpha)\le D_j(\alpha)\). Thus
\[
 \mathcal B_h\le\sqrt{2/\pi}\sqrt{S_1(j)J_h}.
 \tag{BSC17}
\]
Any separately proved vanishing of the **original weighted** scalar contribution J_h forces vanishing of its weak-dose bounded responses under the inherited BSC14 condition. No monotonicity of B, H or the selected conditional matrix under hidden h is used. A raw geometric count or an unselected event probability is not substituted for J_h.

The remaining positive-response problem is now explicitly scalar for both the complete matrix under PMS's moments and these bounded observations under the smaller budget. The manuscript supplies no scale-uniform lower bound for that scalar. A finite positive root or wheel contribution does not by itself supply it. Even a future positive original response would still require the appropriate nonGaussian bridge, one fixed exponent and pure amplitude, a unique all-real-mesh Schwartz-distribution limit with all mixed moments, the full stated OS/clustering properties and conformal covariance including special conformal maps.

## 7. Source adoption, reading and review boundary

PMS owns the coefficientwise mixed-source argument, the symmetric entrywise sign after the full actual kernel, the true selected matrix, and its scalar pointwise comparison. The complete PMS main and whole report and the actual writing-author acceptance are preserved as exact sources and formation records. PMS's actual root-author reception and final byte check completed at 2026-10-12 22:36:05.196360 UTC, before this candidate. Root is author of both manuscripts and contributes zero independent votes. TT's PMS whole review adds no BSC vote.

WD owns the actual hidden-selection posterior, Gaussian likelihood/numerator construction, full-target two-phase upper reveal, odd/odd remainder, countable-observer version, and optimal/quadratic response. Its exact whole source pair and actual author acceptance are retained. WD's finite-mass extension in Section 4 uses the stated truncation and fixed-scale domination, not an unverified all-real moment hypothesis. The refined minimum in BSC10 simply keeps both already proved low/high bounds.

GRM owns the all-real mixed moments and its original critical root/pool construction, with OM/AM59 and CMU source credit kept unchanged. CMU owns the separate fixed-corridor moments. The full direct source pairs are preserved and their previous personally completed whole readings are reused only after new exact identity checks. The source ledger records any fresh targeted rereading, including the recovered combined-output clipping; complete metadata parsing does not become an additional semantic whole reading of ancestors.

A targeted source comparison read SSG's full-source pooled sign/tanh argument and its stated single-block context. That comparison is credited solely to delimit the claim of novelty; no SSG response theorem, unselected full-source floor or block lower bound is adopted as a premise for the ordinary-pool BSC12. The operative Gaussian projection and limiting calculation here are written out. No finite-wheel theorem, OSF coalescence claim or peer-report theorem is a proof input.

Every mathematical derivation is hand analytic. Programs are confined to text, JSON, paths, byte identities and literal formation checks through uv run --no-project. No mathematical program, simulation, enumeration, symbolic calculation, parameter scan, received helper, Actions or AGENTS2 contents is used. This entire BSC1–17 manuscript and all its unnumbered claims await a complete nonauthor review and then actual writing-author reception. The original target remains OPEN.
