# Vanishing classical trace at the actual free boundary

Date: 2026-10-12, from batch baseline `36dd5e1c`. The actual critical free half-space satisfies

\[
\boxed{
\chi_\partial(N):=
\sum_{|z|_\infty\le N}
G_H^{\mathrm f}((0,0),(0,z))=o(N).
}
\tag{1}
\]

Here \(H=\{x_1\ge0\}\); translated copies have the same boundary correlation by lattice translation.

Equivalently, its boundary spin field vanishes at the full-space classical plane normalization \(N^{-3/2}\). This is an unconditional upper estimate in the genuine free law, using this unit's native Coulomb dichotomy. The new argument treats the branch \(A_c>0\): it joins two independent free halves through a weak physical interface, controls the actual fourth-cumulant response on the whole interpolation interval, and uses a differential inequality for a symmetric boundary source. The branch \(A_c=0\) follows already from full-space correlation domination.

The [exact deletion formula](free-boundary-response.md) identifies this free law inside the deletion-weighted experiment. Its original magnetic normalizer and extensive boundary cost remain unchanged. No estimate is transferred from typical original auxiliary records to the deletion law. The result improves the free-domain boundary potential-square budget from \(O(N)\) to \(o(N)\); it does not prove that budget is \(o(1)\), identify the free bulk covariance as Dirichlet, or exclude \(A_c>0\).

## Adopted input

All spin laws below have zero external field and nonnegative pair couplings. Four inputs are used.

* The critical pointwise bound \(G_c(x,y)\le C/(1+|x-y|)\), and GKS domination of every free or weakened graph by the prescribed critical state.
* Full-space classical plane Gaussianity on \(A_c>0\), including fourth moments, from [auxiliary boundary scaling, the trace input](auxiliary-boundary-scaling.md#the-trace-input-and-its-auxiliary-version) and its credited predecessor. In particular the raw fourth deficit of every fixed smooth classical plane source tends to zero.
* The fourth-order part of the accepted [ordered Wick comparison](../../critical-3d-ising-conformal-limit-defect/work/wick-increment-comparison.md), including repeated physical labels and the fixed-observation free-exhaustion passage. Thus the raw fourth deficit decreases under deleting edges.
* The ordinary repeated-label sign \(U_6\ge0\) for every finite zero-field pair ferromagnet. Its replica proof and scope are recorded in [the sixth-Ursell note, Section 2](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/fixed-matching-sixth-ursell-and-initial-fourth-budget.md#2-the-inherited-replica-sign-mechanism-with-the-required-charges). Only this sixth-order sign is used, not a higher-cumulant monotonicity assertion.

The [native momentum theorem](native-momentum-response.md) gives \(|x|G_c(x)\to A_c\ge0\). If \(A_c=0\), summing \(G_c=o(1/|x|)\) over a plane patch gives classical plane variance \(o(1)\). The Ising fourth-moment bound then makes its raw fourth deficit tend to zero as well. Consequently the vanishing smooth plane deficit needed below is available on both branches; no assumption about the sign of \(A_c\) remains in (1).

The new step is propagation of a fourth-deficit tensor across a weak interface. Its initial mixed-half entries vanish exactly, making the later interface insertion controllable by a smooth initial fourth deficit despite the growing number of interface sites.

## Actual gluing law

Use the adjacent half-spaces \(H_+=\{x_1\ge1\}\) and \(H_-=\{x_1\le0\}\), reflected by \(\vartheta(x_1,z)=(1-x_1,z)\). For a finite patch

\[
P_N\subset[-LN,LN]^2\cap\mathbb Z^2,\qquad m_N=|P_N|\le C_LN^2,
\tag{2}
\]

write \(z+=(1,z)\), \(z-=(0,z)\), and \(\mathcal B_N=P_N\times\{+,-\}\). First take two finite reflected induced free domains in these half-spaces containing the patch. Their internal coupling is \(\beta_c\); their spins are independent at \(t=0\). Join exactly the matched edges \(\{z+,z-\}\), \(z\in P_N\), with coupling \(t/N\):

\[
E_N=\frac1N\sum_{z\in P_N}\sigma_{z+}\sigma_{z-},
\qquad
d\mu_{N,t}=\frac{e^{tE_N}}{\mathcal Z_N(t)}\,d\mu_{N,0},
\qquad
\mathcal Z_N(t)=E_{N,0}e^{tE_N}.
\tag{3}
\]

Every derivative below is taken in this normalized law. For \(0\le t\le\beta_cN\), all its couplings are bounded by the original ones. Thus

\[
0\le G_t(x,y)\le G_c(x,y)\le\frac{C}{1+|x-y|}.
\tag{4}
\]

Define the nonnegative sources

\[
H_N^\pm=N^{-3/2}\sum_{z\in P_N}\sigma_{z\pm},
\qquad X_N=H_N^++H_N^-,
\qquad V_N(t)=E_{N,t}X_N^2.
\tag{5}
\]

The empty patch is trivial and is omitted below. The infrared bound gives, uniformly in \(N\), the two finite domains, and \(0\le t\le\beta_cN\),

\[
V_N(t)\le C_L.
\tag{6}
\]

Indeed a planar row sum of the kernel in (4) over this patch is \(O_L(N)\), and the squared source normalization is \(N^{-3}\).

Choose a fixed nonnegative \(h\in C_c^\infty(\mathbb R^2)\) which is at least one on \([-L,L]^2\), and put

\[
T_N(h)=N^{-3/2}\sum_z h(z/N)\sigma_{(0,z)},
\qquad
D_N=-U_{4,c}(T_N(h),T_N(h),T_N(h),T_N(h)).
\tag{7}
\]

The two-branch argument above implies \(D_N\to0\). Positivity of the fourth-deficit coefficients and ordered coupling comparison give, for either initial half,

\[
0\le -U_{4,0}(H_N^\pm,H_N^\pm,H_N^\pm,H_N^\pm)\le D_N.
\tag{8}
\]

The discontinuous patch indicator causes no limiting issue: the positive smooth envelope is used before taking the limit.

## Exact tensor propagation

For four formal spin labels, including possible repetitions, write

\[
d_t(x_1,x_2,x_3,x_4)=-U_{4,t}(x_1,x_2,x_3,x_4)\ge0.
\tag{9}
\]

For one coupling \(J_{ab}\), differentiating the actual log moment generating function gives

\[
\partial_{J_{ab}}U_4(x_1,x_2,x_3,x_4)
=U_6(x_1,x_2,x_3,x_4,a,b)
+\sum_{i=1}^4
\left[
G(x_i,a)U_4(x_{\ne i},b)
+G(x_i,b)U_4(x_{\ne i},a)
\right].
\tag{10}
\]

To check the normalization and multiplicity, use
\(\partial_{J_{ab}}\log Z(h)=\partial_a\partial_b\log Z(h)+(\partial_a\log Z(h))(\partial_b\log Z(h))\).
Among four source derivatives of the product, only the \(1+3\) and \(3+1\) splits survive at zero field. This gives exactly the eight terms displayed in (10). Formal labels are retained if sites coincide.

Let \(\bar y\) be the site on the opposite side paired with \(y\in\mathcal B_N\). On tensors with all four arguments in \(\mathcal B_N\), (10) and \(U_6\ge0\) imply the coefficientwise inequality

\[
\frac{d}{dt}d_t\le
\sum_{i=1}^4 M_t^{(i)}d_t,
\qquad
M_t(x,y)=\frac1N G_t(x,\bar y).
\tag{11}
\]

There is no Gaussian approximation in (11). Define the positive matrix

\[
k_N(x,y)=\frac1{N(1+|z_x-z_y|)}.
\tag{12}
\]

Its row and column sums are uniformly bounded, and

\[
M_t\le C k_N,\qquad k_N^2\le C_L k_N
\tag{13}
\]

coefficientwise. For the second inequality, if \(r=|z_x-z_y|\), at least one of \(|z_x-u|\) and \(|u-z_y|\) is at least \(r/2\). Hence

\[
\sum_{u\in P_N}
\frac1{(1+|z_x-u|)(1+|u-z_y|)}
\le\frac{C}{1+r}\sum_{u\in P_N}
\left[\frac1{1+|z_x-u|}+\frac1{1+|u-z_y|}\right]
\le\frac{C_LN}{1+r}.
\tag{14}
\]

The two copies of the patch only change the constant.

Comparison with the time-independent positive generator \(Ck_N\), followed by the finite tensor Duhamel formula, yields

\[
\boxed{
d_t\le S_t^{\otimes4}d_0,\qquad
S_t=e^{Ct k_N}=I+R_t,\qquad
0\le R_t(x,y)\le C(e^{Ct}-1)k_N(x,y).
}
\tag{15}
\]

Constants may be increased between displays. The row and column sums of \(S_t\) are at most \(e^{Ct}\). All bounds hold for every \(0\le t\le\beta_cN\), not just a fixed limiting time.

At \(t=0\), independence makes a joint fourth cumulant vanish whenever its labels occur in both halves. Thus \(d_0\) is supported on four labels from one half. This exact support property is the part not supplied by a generic smooth-field Gaussian approximation.

## The interface fourth loss

Let

\[
\mathcal E_N(t)=\frac1N\sum_{a\in P_N}
d_t(X_N,X_N,a+,a-).
\tag{16}
\]

The two source coefficients in (5), after applying \(S_t^{\mathsf T}\), are bounded by \(e^{Ct}N^{-3/2}\) on each half. To contribute to an initial same-half tensor in (15), at least one of the two inserted labels \(a+,a-\) must use \(R_t\). By (13)–(15), in either initial half,

\[
\frac1N\sum_{a\in P_N}
(\mathbf1_{\{a=b\}}+R_t(a+,b))R_t(a-,c)
\le\frac{Ce^{Ct}}{N^2(1+|b-c|)}.
\tag{17}
\]

Here \(b,c\) refer to coordinates in the chosen half; reversing the sides gives the same bound. The term with two spread endpoints uses \(k_N^2\le Ck_N\). Consequently, with \(H_N\) denoting the initial source in one half,

\[
\boxed{
\mathcal E_N(t)\le
\frac{Ce^{Ct}}{N^2}
\sum_{b,c\in P_N}
\frac{d_0(H_N,H_N,b,c)}{1+|b-c|}.
}
\tag{18}
\]

All contractions here have nonnegative coefficients. No fourth tensor is assumed positive semidefinite as a matrix of pairs.

Put \(f_b=E_0[H_N\sigma_b]\). GKS and the fourth moment identity give

\[
0\le d_0(H_N,H_N,b,c)\le2f_bf_c,
\qquad
f_b\le CN^{-1/2}.
\tag{19}
\]

The first upper bound follows from
\(\operatorname{Cov}_0(H_N^2,\sigma_b\sigma_c)=2f_bf_c-d_0(H_N,H_N,b,c)\ge0\).
The second follows by summing (4) over the planar patch.

Split (18) at \(|b-c|=\varepsilon N\), \(0<\varepsilon\le1\). The near part is at most \(C(\varepsilon+N^{-1})\) by (19). In the far part, use \((1+|b-c|)^{-1}\le(\varepsilon N)^{-1}\) and

\[
N^{-3}\sum_{b,c}d_0(H_N,H_N,b,c)
=d_0(H_N,H_N,H_N,H_N)\le D_N.
\tag{20}
\]

This proves the uniform finite estimate

\[
\boxed{
\sup_{0\le t\le T}\mathcal E_N(t)
\le Ce^{CT}\left(\varepsilon+N^{-1}+\frac{D_N}{\varepsilon}\right)
\le Ce^{CT}\eta_N,
\qquad
\eta_N=\sqrt{D_N}+N^{-1},
}
\tag{21}
\]

whenever \(D_N\) is sufficiently small and \(0\le T\le\beta_cN\). For the second bound take \(\varepsilon=\max\{\sqrt{D_N},N^{-1}\}\). In particular the loss tends to zero uniformly on every fixed interval.

## Boundary variance inequality

Reflection symmetry gives

\[
F_a(t):=E_t[X_N\sigma_{a+}]
=E_t[X_N\sigma_{a-}].
\tag{22}
\]

Differentiating the normalized covariance in (3), retaining its partition-function derivative, gives exactly

\[
V_N'(t)=\frac2N\sum_{a\in P_N}F_a(t)^2-\mathcal E_N(t).
\tag{23}
\]

The identity \(V_N(t)=2N^{-3/2}\sum_aF_a(t)\) and Cauchy–Schwarz imply

\[
\boxed{
V_N'(t)\ge\frac{N^2}{2m_N}V_N(t)^2-\mathcal E_N(t)
\ge c_LV_N(t)^2-\mathcal E_N(t).
}
\tag{24}
\]

GKS also gives \(V_N(t)\ge V_N(0)\). Suppose \(V_N(0)\ge v>0\) along a subsequence. Choose a fixed \(T>2/(c_Lv)\). By (21), for large \(N\), \(\mathcal E_N(t)\le c_Lv^2/2\) throughout \([0,T]\). Thus

\[
V_N'(t)\ge(c_L/2)V_N(t)^2,
\qquad
\frac1{V_N(T)}\le\frac1{V_N(0)}-\frac{c_LT}{2}<0,
\tag{25}
\]

a contradiction. The variance is finite and bounded by (6) throughout this actual interpolation. Since the initial halves are independent, \(V_N(0)=2\operatorname{Var}_{\mathrm f}H_N\). Therefore

\[
\boxed{
\operatorname{Var}_{\mathrm f}
\left(N^{-3/2}\sum_{z\in P_N}\sigma_{z+}\right)\longrightarrow0.
}
\tag{26}
\]

The constants in (21) also give a quantitative version. If \(\epsilon_T=Ce^{CT}\eta_N\), the same argument shows

\[
V_N(0)\le\frac{2}{c_LT}+\sqrt{\frac{2\epsilon_T}{c_L}}.
\tag{27}
\]

For small \(\eta_N\), take \(T=(2C)^{-1}\log(1/\eta_N)\). Since \(\eta_N\ge N^{-1}\), this \(T\) is \(O(\log N)\) and lies below \(\beta_cN\) for large \(N\). Enlarging constants gives

\[
\boxed{
\operatorname{Var}_{\mathrm f}H_N
\le\frac{C_L}{1+\log(1/\eta_N)}
\qquad(\eta_N\text{ sufficiently small}).
}
\tag{28}
\]

This bound expresses the free surface suppression in terms of the actual full-plane fourth deficit. It does not assign a power-law decay rate to that deficit.

## Passage to the free half-space and potential square

For fixed \(N\), exhaust the two halves symmetrically by finite free domains. The added interaction \(E_N\) and every source used above have fixed finite support and are bounded. Therefore the normalized tilted expectations and their derivatives converge uniformly on compact \(t\)-intervals. Alternatively, each finite differential inequality can be integrated before exhaustion. All constants above are independent of the containing domains, and the canonical limit is the actual free-half-space product at \(t=0\). This proves (26)–(28) in that law without using any auxiliary zero-record conditioning.

For \(P_N=[-N,N]^2\cap\mathbb Z^2\), tangential translation invariance gives

\[
\operatorname{Var}_{H}^{\mathrm f}H_N
=N^{-3}\sum_z |P_N\cap(P_N-z)|\,G_H^{\mathrm f}((0,0),(0,z))
\ge\frac cN\chi_\partial(N).
\tag{29}
\]

Equations (26) and (29) prove (1). Positivity and an enclosing patch show that every bounded compactly supported signed boundary test also has vanishing classical trace variance.

There is a direct consequence for the actual free-domain potential budget. Let \(I_N\) be a free cube of side \(O(N)\), \(A_N\) one boundary face, and \(U_N\) a source with a positive absolute-coefficient envelope \(\overline U_N\) satisfying \(\operatorname{Var}_{I_N}^{\mathrm f}(\overline U_N)\le C\). Classically normalized compact bulk sources have this bound by the infrared estimate. Put

\[
F_s=E_{I_N}^{\mathrm f}[\overline U_N\sigma_s],
\qquad
C_{A_N}=(G_{I_N}^{\mathrm f}(s,u))_{s,u\in A_N}.
\tag{30}
\]

Domain monotonicity compares the face matrix with the free half-space boundary correlations. Hence its maximum row sum, and therefore its operator norm, is at most \(\chi_\partial(CN)=o(N)\). Covariance Cauchy–Schwarz gives, for every unit vector \(v\),

\[
|v^{\mathsf T}F|^2
\le\operatorname{Var}_{I_N}^{\mathrm f}(\overline U_N)
\,v^{\mathsf T}C_{A_N}v.
\]

Taking the supremum proves

\[
\boxed{
\sum_{s\in\partial I_N}
\left(E_{I_N}^{\mathrm f}[\overline U_N\sigma_s]\right)^2=o(N),
}
\tag{31}
\]

after summing over the six faces. The same conclusion holds for bounded patches of an actual half-space boundary. For a cube it is a strict improvement over the bulk-only \(O(N)\) budget, though not the \(o(1)\) estimate needed to make a fixed-lift auxiliary boundary channel negligible.

## Relation to the deletion-weighted source

For a finite separator around such a cube, retain the notation of [exact deletion](free-boundary-response.md):

\[
dq_N=\frac{W_{S_N}}{E_\nu W_{S_N}}\,d\nu,
\qquad
L_{N,t}=\frac{E[e^{tU_N}\mid\phi_{S_N}]}{Z_N(t)},
\qquad
z_{I_N}^{\mathrm f}(t)=Z_N(t)E_{q_N}L_{N,t}.
\tag{32}
\]

The retained spins under \(q_N\) are precisely the free spins appearing in (30)–(31). Thus (31) is a new bound on the actual deletion endpoint's boundary potential, rather than on a conditional law averaged under the original auxiliary measure. The surface-order entropy and exponential separation of \(q_N\) from that original measure remain in force.

Ordered Wick comparison also makes every fixed classical bulk vector in these deleted graphs asymptotically Gaussian along its covariance subsequences: its raw Wick remainder is bounded by that of a full-space positive smooth envelope. Uniform Ising exponential moments then give, uniformly for bounded source parameters,

\[
E_{q_N}L_{N,t}
=\exp\left\{\frac12t^{\mathsf T}
\left(C_{I_N}^{\mathrm f}-C_{\mathrm{native},N}\right)t\right\}+o(1).
\tag{33}
\]

Here both covariance matrices use the original source coefficients, and \(Z_N(t)\) remains the original magnetic normalizer. This last reduction follows from the inherited Wick comparison; it is not the new interface estimate. The actual free bulk covariance in (33) is still unidentified. Neither (26) nor (31) alone establishes its Dirichlet value.

## Scope and provenance

The weak-interface proof was developed with the surface-gluing investigator. The initial normalized second-response cancellation led to the tensor propagation in (10)–(21), which supplies the finite-time control required for (24). No independent review was organized. The full entry was reread; the used fourth comparison and sixth-sign scopes were read in their existing source notes.

The proved new conclusion is the actual free-boundary upper estimate (1), together with the quantitative deficit bound (28) and the potential-square improvement (31). The new gluing argument treats \(A_c>0\), while the already established zero-amplitude alternative completes the unconditional statement. The sign of \(A_c\), a fixed-lift \(o(1)\) boundary budget, a full free-domain Dirichlet covariance upper bound, and the requested anomalous non-Gaussian conformal limit remain unresolved.
