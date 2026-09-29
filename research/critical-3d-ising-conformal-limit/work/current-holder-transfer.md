# Current Hölder transfer under thermal weakening

Written 2026-09-29. A positive random-current representation and Hölder's inequality transfer a small weighted fourth defect to weaker positive couplings when a partition-function curvature budget stays bounded. The source normalization factors cancel exactly. This proves qualitative Gaussian stability on bounded thermal scales without the unverified fourth-cumulant coupling monotonicity discussed in the [source audit](cumulant-monotonicity-audit.md). It does not prove that the fourth defect decreases under weakening.

Two subsequent results sharpen its scope. The [energy independence theorem](energy-independence.md) uses this bounded-window transfer to prove independence of a hypothetical Gaussian spin field and every jointly limiting normalized bond-energy vector. The [tilt budget audit](current-tilt-budget.md) proves that optimizing and finitely composing the same-event source-mass Hölder bound cannot reach the available uniform variance-collapse schedule with a nontrivial event-probability bound. That method limitation does not negate the transfer theorem below or exclude comparisons using additional information.

## Finite comparison

Let \(V\) be a finite graph with free boundary, zero field, and ferromagnetic couplings \(K_e\). Fix

\[
M=\sum_x f_x\sigma_x,\qquad f_x\geq0,\qquad f\not\equiv0,
\qquad \chi_J=\mathbb E_JM^2,\qquad U_J=-\kappa_{4,J}(M).
\]

Compare \(K\) with \(L\leq K\). Require \(L_e>0\) on every changed edge; unchanged zero edges are allowed. Put

\[
\lambda_e=\log(K_e/L_e),\qquad K_e(t)=K_e e^{-t\lambda_e},\qquad t\geq0,
\tag{1}
\]

and set \(\lambda_e=0\) on unchanged zero edges. Thus \(K(0)=K\), \(K(1)=L\), and every \(K(t)\leq K\). Write \(G_K(a,b)=\mathbb E_K\sigma_a\sigma_b\), and define

\[
\begin{split}
D_K(\lambda)={}&\sum_e\lambda_e^2K_e\\
&+\sum_{e=\{a,b\},\,d=\{c,d'\}}
\lambda_e\lambda_dK_eK_d
\bigl[G_K(a,c)G_K(b,d')+G_K(a,d')G_K(b,c)\bigr].
\end{split}
\tag{2}
\]

The double sum is over ordered edge pairs, including the diagonal. The letter \(d'\) is a vertex label, distinct from the edge index \(d\). All terms are nonnegative.

Normalize every fourth defect by the same upper-coupling variance:

\[
u_J=\frac{U_J}{\chi_K^2}.
\]

Then, for every real \(q>1\),

\[
\boxed{u_L\leq2^{1/q}u_K^{1-1/q}
\exp\bigl((q-1)D_K(\lambda)\bigr).}
\tag{3}
\]

In particular,

\[
\boxed{u_L\leq
2\exp\!\left[-\left(\sqrt{\log(2/u_K)}
-\sqrt{D_K(\lambda)}\right)_+^2\right].}
\tag{4}
\]

When \(u_K=0\), equation (3) directly gives \(u_L=0\). Formula (4) is interpreted by this limit. When \(D_K(\lambda)=0\), take \(q\to\infty\) in (3).

### Positive current sum

For a current \(n\in\mathbb N^E\), write

\[
w_J(n)=\prod_e\frac{J_e^{n_e}}{n_e!},\qquad
Z_J=\sum_{\partial n=\varnothing}w_J(n)
=2^{-|V|}\sum_\sigma\exp\!\left(\sum_eJ_e\sigma_e\right).
\]

Here \(\sigma_e=\sigma_a\sigma_b\) for \(e=\{a,b\}\). Every source pair denotes symmetric difference, so a repeated pair has empty boundary. The exact [sourced-current switching identity](non-gaussian-route.md#weighted-connection-criterion) gives

\[
U_J=\frac{2I_J}{Z_J^2},
\qquad
I_J=\sum_{x,y,z,w}f_xf_yf_zf_w
\sum_{\substack{\partial n=\{x\}\triangle\{y\}\\
\partial m=\{z\}\triangle\{w\}}}
w_J(n)w_J(m)
\mathbf1_{\{x\leftrightarrow z\text{ in }n+m\}}.
\tag{5}
\]

Repeated labels cause no exception: \(x\leftrightarrow x\) is automatic, and the current identity includes the diagonal fourth cumulants.

Use the positive measure \(\mu_K\) on source labels and current pairs whose weights are the summands in (5) before imposing the connection event. Its total mass is

\[
\mu_K(\Omega)=
\left(\sum_{x,y}f_xf_y
\sum_{\partial n=\{x\}\triangle\{y\}}w_K(n)\right)^2
=Z_K^2\chi_K^2.
\tag{6}
\]

Let \(\mathcal E\) denote the connection event in (5), and put

\[
H(n,m)=\exp\!\left[-\sum_e\lambda_e(n_e+m_e)\right].
\]

Then \(I_L=\int\mathbf1_{\mathcal E}H\,d\mu_K\). Hölder gives

\[
I_L\leq I_K^{1-1/q}
\left(\int H^q\,d\mu_K\right)^{1/q}
=I_K^{1-1/q}
\left[Z_{K(q)}^2\chi_{K(q)}^2\right]^{1/q}.
\tag{7}
\]

There is no normalization by a small two-point function. GKS gives \(\chi_{K(q)}\leq\chi_K\), since \(K(q)\leq K\). Dividing (7) by \(Z_L^2/2\), using (5), and then dividing by \(\chi_K^2\) gives

\[
u_L\leq2^{1/q}u_K^{1-1/q}
\exp\!\left(2\left[(1-1/q)\Phi(0)+\Phi(q)/q-\Phi(1)\right]\right),
\qquad \Phi(t)=\log Z_{K(t)}.
\tag{8}
\]

This is the exact source-factor cancellation used below.

### Occupation curvature

Under the sourceless current measure at \(K(t)\), differentiating its exponential tilt gives

\[
\Phi''(t)=\operatorname{Var}_{K(t)}^{\varnothing}
\left(\sum_e\lambda_en_e\right)\geq0.
\]

Alternatively, differentiating the finite spin partition function gives the exact identity

\[
\begin{split}
\Phi''(t)={}&\sum_e\lambda_e^2K_e(t)G_{K(t)}(e)\\
&+\sum_{e,d}\lambda_e\lambda_dK_e(t)K_d(t)
\operatorname{Cov}_{K(t)}(\sigma_e,\sigma_d).
\end{split}
\tag{9}
\]

The first term must be retained; it comes from differentiating the coupling itself along the logarithmic path. For edges \(e=\{a,b\}\), \(d=\{c,d'\}\), GKS and the ordinary four-point inequality give

\[
0\leq\operatorname{Cov}_{K(t)}(\sigma_e,\sigma_d)
\leq G_{K(t)}(a,c)G_{K(t)}(b,d')
+G_{K(t)}(a,d')G_{K(t)}(b,c).
\]

GKS then dominates every correlation and coupling by its value at \(K\). Consequently

\[
0\leq\Phi''(t)\leq D_K(\lambda)
\quad\text{for every }t\geq0.
\tag{10}
\]

In particular, the bound holds throughout \([0,q]\), with no growth of the curvature majorant as \(q\) increases. A function with second derivative at most \(D\) satisfies

\[
(1-1/q)\Phi(0)+\Phi(q)/q-\Phi(1)
\leq\frac{q-1}{2}D.
\tag{11}
\]

Indeed, subtract \(Dt^2/2\) and apply concavity at \(1=(1-1/q)0+(1/q)q\). Substitution into (8) proves (3).

The inequalities \(\chi_J^2\leq\mathbb E_JM^4\leq3\chi_J^2\), followed by GKS, give \(0\leq u_J\leq2\). Put \(\ell=\log(2/u_K)\). The logarithm of (3), after subtracting \(\log2\), is bounded by

\[
-\ell+\frac\ell q+(q-1)D.
\]

If \(\ell>D>0\), choose \(q=\sqrt{\ell/D}>1\). Otherwise take \(q\downarrow1\). This gives (4), with the zero cases handled as above.

## Free-state volume limit

The comparison applies to the prescribed infinite-volume free state when \(f\) and the set of changed edges are finite. First work in a finite free box containing both sets. All normalized fourth defects and variances involve finitely many spin moments, and hence converge along free-box exhaustion. The right side of (2) contains only correlations between endpoints of changed edges, so it also converges. Applying (3) in each box and passing to these limits proves the same inequality for the corresponding infinite-volume free states.

No infinite-volume partition function or current measure is introduced. For completeness, the finite partition-function ratio has the local spin representation

\[
\Phi(t)-\Phi(0)
=\log\mathbb E_K
\exp\!\left[\sum_{e\text{ changed}}(K_e(t)-K_e)\sigma_e\right].
\tag{12}
\]

The integrand is a bounded function of finitely many spins for each fixed comparison. Thus the ratio has a free-state limit and identifies the lower-coupling state by a bounded local Gibbs tilt. In (8), the partition contribution is exactly

\[
2\left[\frac{\Phi(q)-\Phi(0)}q-(\Phi(1)-\Phi(0))\right].
\]

This also makes its cancellation independent of box size explicit. The volume limit is taken for fixed support and fixed changed edge set; it precedes any macroscopic scale limit.

## Thermal window

Assume the critical nearest-neighbor bound

\[
G_c(x)\leq C(1+|x|)^{-p},\qquad1\leq p\leq3/2.
\tag{13}
\]

For \(p=1\), the infrared bound supplies this input. Larger \(p\) is an additional assumption. Fix \(0\leq f\in C_c^\infty(\Lambda_1)\), \(f\not\equiv0\), and use the critical normalization

\[
M_N=\frac{\sum_xf(x/N)\sigma_x}{\sqrt{V_N}},\qquad
V_N=\mathbb E_c\left(\sum_xf(x/N)\sigma_x\right)^2.
\]

Weaken every edge inside \(\Lambda_{4N}\) from \(\beta_c\) to \(\beta_c-s\), leaving other edges unchanged, with \(0\leq s\leq\beta_c/2\). Denote this state by \(K_s\), and put

\[
v_N(s)=\mathbb E_{K_s}M_N^2,\qquad
u_N(s)=-\kappa_{4,K_s}(M_N),\qquad v_N(0)=1,
\]

\[
A_p(N)=
\begin{cases}
N^{3-p},&p<3/2,\\
N^{3/2}\sqrt{\log(2+N)},&p=3/2.
\end{cases}
\tag{14}
\]

In (1), the active logarithmic decrement obeys \(\lambda\leq2s/\beta_c\). Bounded degree and Cauchy–Schwarz bound the double sum in (2) by

\[
C s^2|W_N|\max_{a\in W_N}\sum_{b\in W_N}G_c(a,b)^2,
\]

where \(W_N\) is the endpoint set of the changed edges. This also dominates the first term of (2), since the local bubble sum includes \(G_c(a,a)^2=1\). Equation (13) therefore gives

\[
D_s\leq C s^2 A_p(N)^2.
\tag{15}
\]

The endpoint logarithm is retained. All constants are independent of the free exhaustion box and of \(N,s\).

Taking \(q=2\) in (3) yields

\[
\boxed{u_N(s)\leq\sqrt2\exp\!\left(C s^2A_p(N)^2\right)
\sqrt{u_N(0)}.}
\tag{16}
\]

Hence \(u_N(0)\to0\) implies

\[
\sup_{0\leq s\leq t_N}u_N(s)\longrightarrow0
\quad\text{whenever }\sup_N t_NA_p(N)<\infty.
\tag{17}
\]

This is a comparison to the square root of the initial defect, not to a constant multiple of the initial defect.

### Law transfer

The unconditional [adaptive thermal response estimate](thermal-stability.md#local-thermal-path) gives

\[
0\leq-v_N'(s)\leq C A_p(N)\sqrt{u_N(s)}.
\tag{18}
\]

Combining (16) and (18), with \(r_N=t_NA_p(N)\), proves

\[
0\leq1-v_N(t_N)
\leq C r_N e^{C r_N^2}u_N(0)^{1/4}.
\tag{19}
\]

Thus \(u_N(0)\to0\) and bounded \(r_N\) give both \(v_N(t_N)\to1\) and \(u_N(t_N)\to0\), uniformly over the same window. The Ising [Wick-defect moment comparison](non-gaussian-route.md#weighted-connection-criterion) then gives convergence of every moment of \(M_N\) under \(K_{t_N}\) to the standard Gaussian moment. The uniform pairing bounds supply tightness, and the Gaussian moment problem is determinate. Consequently

\[
M_N\text{ under }K_{t_N}\ \Longrightarrow\ N(0,1).
\tag{20}
\]

In particular, a hypothetical critical Gaussian law with its moment convergence transfers to these weaker states with the same critical variance normalization. This is a one-observable statement; it applies separately to every nonnegative test for which the critical defect vanishes.

The optimized bound (4) gives a larger, still limited, window. Set

\[
R_N=\sqrt{\log(2/u_N(0))}.
\]

For a constant \(c\) from (15),

\[
\sqrt{u_N(s)}\leq\sqrt2
\exp\!\left[-\frac12(R_N-csA_p(N))_+^2\right].
\tag{21}
\]

If \(R_N-c t_NA_p(N)>0\), integration of (18), followed by \(r=R_N-csA_p(N)\), gives

\[
1-v_N(t_N)
\leq C\int_{R_N-c t_NA_p(N)}^{R_N}e^{-r^2/2}\,dr.
\tag{22}
\]

Therefore \(R_N-c t_NA_p(N)\to+\infty\) suffices for the same moment and law transfer. One convenient sufficient condition is

\[
t_NA_p(N)=o\!\left(\sqrt{\log(1/u_N(0))}\right),
\qquad u_N(0)\to0.
\tag{23}
\]

### Gaussian field transfer

There is a field version under a correspondingly stronger hypothesis. Keep (13) and the same changed edge set, but use one common deterministic normalization \(b_N>0\) for all tests:

\[
X_N(f)=b_N\sum_x f(x/N)\sigma_x^c,\qquad
Y_N(f)=b_N\sum_x f(x/N)\sigma_x^{K_{t_N}}.
\tag{24}
\]

Suppose \(X_N\) converges in law in strong \(\mathcal S'\), with all mixed Schwartz moments, to a centered Gaussian field \(\Phi\). If \(t_NA_p(N)\) stays bounded, then \(Y_N\) converges to the same \(\Phi\) in strong \(\mathcal S'\), with the same mixed Schwartz moment limits. The Gaussian field may be degenerate on some tests; no lower variance bound for an envelope is required.

To prove this, fix any nonnegative \(h\in C_c^\infty(\mathbb R^3)\), without restricting its support to the weakened box. With the common coefficients \(b_Nh(x/N)\), let

\[
\chi_{N,s}(h)=\mathbb E_{K_s}X_N(h)^2,\qquad
U_{N,s}(h)=-\kappa_{4,K_s}(X_N(h)).
\]

Here \(X_N(h)\) in the expectations denotes the fixed spin-sum formula in (24), evaluated under the indicated state. The hypothesis gives

\[
\chi_{N,0}(h)=O_h(1),\qquad U_{N,0}(h)\longrightarrow0.
\]

Before dividing by \(\chi_K^2\), the \(q=2\) form of (3) is

\[
U_{N,s}(h)\leq
\sqrt2\,\chi_{N,0}(h)\sqrt{U_{N,0}(h)}
\exp\!\left(Cs^2A_p(N)^2\right).
\tag{25}
\]

The adaptive response coefficient depends on the changed energy edges and their critical covariance, not on the location of the spin weights. It therefore applies to this \(h\) with the same \(A_p(N)\). Integrating its unnormalized version and using (25) gives

\[
0\leq\chi_{N,0}(h)-\chi_{N,t_N}(h)
\leq C r_Ne^{Cr_N^2}
\chi_{N,0}(h)^{1/2}U_{N,0}(h)^{1/4}
\longrightarrow0,
\qquad r_N=t_NA_p(N).
\tag{26}
\]

For a finite family of real compact smooth tests \(f_1,\ldots,f_m\), choose a nonnegative compact smooth \(h\geq\sum_j|f_j|\). The [FK envelope coupling](near-critical-normalization.md#a-coupling-controlled-by-a-variance-deficit) gives a coupling of the two finite vectors with

\[
\mathbb E\sum_{j=1}^m|X_N(f_j)-Y_N(f_j)|^2
\leq m\,[\chi_{N,0}(h)-\chi_{N,t_N}(h)]
\longrightarrow0.
\tag{27}
\]

This transfers their joint laws. GKS and the pairing bound give uniform higher moments for both vectors, so it also transfers their mixed moments.

Finally, the critical field hypothesis supplies a bounded variance for one nonnegative compact bump which is at least one on a unit cube. The [one-test compactness criterion](compactness-route.md#one-test-compactness-criterion), using stationarity of the critical state, gives for each fixed \(m>3\)

\[
\mathbb E X_N(|f|)^2\leq C_m p_m(f)^2,\qquad
p_m(f)=\sup_z(1+|z|)^m|f(z)|.
\tag{28}
\]

GKS transfers this bound to \(\mathbb E Y_N(|f|)^2\), even though the weaker state is inhomogeneous. The corresponding equicontinuity criterion gives tightness in strong \(\mathcal S'\). Compact smooth tests determine every subsequential limit by (27); cutoff approximation in (28) then identifies all Schwartz evaluations. The pairing bound supplies the same uniform higher-moment estimates under both laws, completing the mixed Schwartz moment transfer. This argument neither requires a common coupling on all scales nor changes the common normalization \(b_N\).

## Limitation and review

Equations (3)–(23) do not prove the path comparison \((P)\) in the thermal stability note. They allow a vanishing defect to grow under weakening and lose quantitative strength when the scaled weakening \(t_NA_p(N)\) grows too fast compared with the initial defect. The currently available near-critical variance-collapse schedule is not known to lie in (23). Thus this comparison does not remove the hypothesis from that note's stronger conditional rates or prove a non-Gaussian critical limit.

Actual zeroing of a changed coupling is outside the finite-logarithmic-budget hypothesis. The argument uses nonnegative spin weights, ordinary GKS and four-point inequalities, exact current switching, and Hölder's inequality. It does not use the disputed CJN auxiliary assertion or any sign of a fourth-cumulant coupling derivative.

Two independent reviewers and the research lead checked the full written proof through (28), including its linked moment, response, coupling, and strong-topology inputs. One reviewer also inspected the primary strong-dual tightness theorem cited by the compactness note. No finite-graph numerical test is used as a proof input.
