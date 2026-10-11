# Auxiliary separator locality for the complete magnetic experiment

Date: 2026-10-12. This note retains the actual critical free nearest-neighbor Ising state and one fixed auxiliary lift. It compares two finite observations on the same deterministic separator: its physical spins and its auxiliary field. Two parameter-independent kernels reconstruct either observation from the other with explicit source-scale errors. For a suitable vanishing-density separator network, both errors vanish on an increasing magnetic-parameter window, and either record reconstructs the whole original magnetic experiment.

The result pays a conditional-law issue left open by the microscopic auxiliary action: an auxiliary boundary record contains an additional Gaussian observation of spins on both sides of the separator. That channel is included below. The theorem does not compress either complete record to fixed smooth continuum observations and therefore does not establish a continuum domain Markov property or exclude a Gaussian tangent.

## Original law, source, and record

Let \(\mu=\mu_{\beta_c}^{\mathrm f}\), write \(\beta=\beta_c\), and fix \(\lambda>6\beta\). Use the exact auxiliary lift already fixed in [Native instability](native-instability.md):

\[
B=\lambda I+\beta\mathsf A,\qquad
\phi=B\sigma+\xi,\qquad
\xi\sim N(0,B)\text{ independently of }\sigma.
\tag{1}
\]

Let \(P\) denote this joint law. Choose a finite observed set \(S\) and finite pairwise disjoint interior domains \(I_1,\ldots,I_k\), with every exterior neighbor of each interior in \(S\). Write \(I=\bigcup_jI_j\); distinct interiors have no connecting edge. The unobserved remainder outside \(I\cup S\) may be infinite. For real coefficients \(a\) supported in \(I\cup S\), put

\[
X=X_I+X_S=\sum_{x\in I}a_x\sigma_x+\sum_{s\in S}a_s\sigma_s,
\qquad
\frac{dP_t}{dP}=e^{tX-K(t)},\qquad K(t)=\log E_Pe^{tX}.
\tag{2}
\]

At every fixed scale \(X\) is bounded, so this entire source family is well defined. No normalization is recomputed under a tilt or conditional law. Later \(a=w/\sqrt V\), where \(V\) is the original source variance.

Let \(G_I^{\mathrm f}\) be the zero-field free covariance on the actual induced graph \(I\), at coupling \(\beta\); it is block diagonal across its interiors. Define

\[
\begin{aligned}
\kappa_\lambda&=\frac{36\beta^2}{\lambda-6\beta},\\
\mathcal A_S&=\sum_{s\in S}a_s^2,\\
\mathcal B_I&=\kappa_\lambda
\sum_{u\in I:\,u\sim S}
\left(\sum_{x\in I}|a_x|G_I^{\mathrm f}(x,u)\right)^2,\\
\mathcal C_I&=\sum_{x,y\in I}|a_xa_y|G_I^{\mathrm f}(x,y).
\end{aligned}
\tag{3}
\]

The distinction between these budgets matters: \(\mathcal A_S\) pays the magnetic field on observed spins, \(\mathcal B_I\) pays the additional auxiliary observation of interior boundary spins, and \(\mathcal C_I\) pays reconstruction of the unobserved source.

## Two fixed kernels and their error

Define the two zero-field kernels

\[
\begin{aligned}
\mathsf K_0(z,d\eta)
&=\bigotimes_{s\in S}
\frac{e^{\eta_sz_s}}{2\cosh z_s},\\
\mathsf R_0(\eta,dz)
&=P(\phi_S\in dz\mid\sigma_S=\eta).
\end{aligned}
\tag{4}
\]

The first produces signs from the auxiliary record. The second generates the auxiliary record from the original conditional joint law. Both kernels are fixed before \(t\) varies. Every finite spin pattern has positive probability, so the second is defined on every \(\eta\in\{-1,1\}^S\).

For every real \(t\),

\[
\boxed{
\begin{aligned}
\|P_t^{\sigma_S}-P_t^{\phi_S}\mathsf K_0\|_{\rm TV}
&\le\tfrac12|t|\sqrt{\mathcal A_S},\\
\|P_t^{\phi_S}-P_t^{\sigma_S}\mathsf R_0\|_{\rm TV}
&\le\tfrac12|t|\sqrt{\mathcal B_I}.
\end{aligned}}
\tag{5}
\]

Total variation is \(\sup_A|P(A)-Q(A)|\). The first direction is exact if the source vanishes on \(S\). The second direction is generally an approximation even then: the auxiliary observation carries additional information about nearby interior spins.

### Auxiliary record to spin record

Conditional on the complete auxiliary field under \(P_t\), the spins are independent with means \(\tanh(\phi_x+t a_x)\), with \(a_x=0\) off the source. The factor concerning \(\sigma_S\) depends only on \(\phi_S\). It can therefore be taken outside the integration over every remaining auxiliary and spin coordinate. This proves the exact statement

\[
P_t(\sigma_S=\eta\mid\phi_S=z,\sigma_{S^c})
=\prod_{s\in S}\frac{e^{\eta_s(z_s+t a_s)}}{2\cosh(z_s+t a_s)}
=:\mathsf K_t(z,\eta).
\tag{6}
\]

Thus \(\sigma_S\) is conditionally independent of the entire complementary spin configuration given only \(\phi_S\), including when the source acts on \(S\). The observation here is the finite vector \(\phi_S\), not the entire auxiliary exterior.

For each fixed \(z\), the product Bernoulli exponential family and \(0\le(\log\cosh)''\le1\) imply

\[
D(\mathsf K_t(z,\cdot)\Vert\mathsf K_0(z,\cdot))
\le\tfrac12t^2\sum_{s\in S}a_s^2.
\tag{7}
\]

The reverse entropy has the same upper bound. Pinsker and the exact identity \(P_t^{\sigma_S}=P_t^{\phi_S}\mathsf K_t\) prove the first line of (5). This pays the separator source directly; no source spins are removed.

### Spin record to auxiliary record

Put \(T=\{u\notin S:u\sim S\}\). Conditional on \(\sigma_S=\eta\), the actual observation is

\[
\phi_S-B_{SS}\eta=B_{ST}\sigma_T+\xi_S,
\qquad \xi_S\sim N(0,B_{SS})
\text{ independently of the remaining spins}.
\tag{8}
\]

The set \(T\) includes neighbors on **both** sides of the separator. After whitening, its observation matrix is

\[
L=B_{SS}^{-1/2}B_{ST},\qquad
L^{\mathsf T}L\preceq\kappa_\lambda I_T.
\tag{9}
\]

Indeed \(B_{SS}\succeq(\lambda-6\beta)I\) and \(\|B_{ST}\|\le6\beta\). No diagonal or independence approximation to the correlated noise in (8) is made.

The whitened channel is a parameter-independent randomization of the independent Gaussian observations

\[
Y_u=\sqrt{\kappa_\lambda}\,\sigma_u+Z_u,
\qquad u\in T,
\tag{10}
\]

where the \(Z_u\) are independent standard Gaussians. Explicitly, send \(Y\) to

\[
\kappa_\lambda^{-1/2}LY+Z',
\qquad
\operatorname{Cov}Z'=I_S-\kappa_\lambda^{-1}LL^{\mathsf T}\succeq0,
\tag{11}
\]

with independent \(Z'\). The signal and noise covariance are exactly those of the whitened version of (8). This is the direction of comparison used below: independent observations dominate the correlated auxiliary channel in prediction power.

Fix \(\eta\) and \(t\). Given \(\sigma_S=\eta\), DLR makes the finite interiors and the exterior remainder independent. The source on \(S\) is constant in this conditioning. Independent observations (10) preserve the separation of the components. Therefore observations at \(u\in T\setminus I\) provide no information about \(X_I\) and contribute exactly zero to its prediction gain.

Reveal (10) on \(T\cap I\) through the Brownian channels

\[
dY_u(s)=\sigma_u\,ds+dW_u(s),\qquad
0\le s\le\kappa_\lambda.
\tag{12}
\]

The terminal observation is equivalent to (10). Its finite-spin Bayes likelihood is \(\exp\{\sum_uY_u(s)\sigma_u-s\sum_u\sigma_u^2/2\}\). The quadratic term is constant, so the posterior on \(I\) retains the original ferromagnetic pair couplings and merely acquires external fields of arbitrary signs. If \(F_s=E_t[X_I\mid\eta,Y(s)]\), finite-state filtering and Itô's isometry give

\[
E_t[(F_{\kappa_\lambda}-F_0)^2\mid\eta]
=\int_0^{\kappa_\lambda}\sum_{u\in T\cap I}
E_t[\operatorname{Cov}_{s}(X_I,\sigma_u)^2\mid\eta]\,ds.
\tag{13}
\]

For completeness, the posterior mean is a bounded martingale whose differential is \(dF_s=\sum_u\operatorname{Cov}_s(X_I,\sigma_u)d\widetilde W_u(s)\), with the independent innovation Brownian motions \(\widetilde W_u\). This follows by differentiating the displayed finite Bayes formula. Boundedness at fixed source justifies the isometry without stopping or a limiting posterior law.

The arbitrary-field covariance inequality of [Ding–Song–Sun, Corollary 1.3, (1.4)](https://arxiv.org/html/2107.09243v3#S1) applies in each such posterior. Together with nonnegative pair covariances, it gives

\[
|\operatorname{Cov}_{s}(X_I,\sigma_u)|
\le\sum_{x\in I}|a_x|G_I^{\mathrm f}(x,u).
\tag{14}
\]

The reference on the right is the zero-field **free induced interior graph**, regardless of the original observed boundary pattern or the subsequently observed Gaussian fields. Applying (14) to (13), and then the channel comparison (11), proves, uniformly in \(\eta,t\),

\[
\boxed{
E_t\!\left[
\left(E_t[X_I\mid\phi_S,\eta]-E_t[X_I\mid\eta]\right)^2
\,\middle|\,\eta\right]\le\mathcal B_I.}
\tag{15}
\]

### The conditional path has a fixed spin record

Let \(r_t^\eta(z)\) be the conditional density of \(\phi_S\) given \(\sigma_S=\eta\) under \(P_t\). For this entire paragraph, \(\eta\) is fixed. Differentiating its finite Gaussian-mixture formula gives

\[
\partial_t\log r_t^\eta(z)
=E_t[X_I\mid\phi_S=z,\eta]-E_t[X_I\mid\eta].
\tag{16}
\]

The separator source cancels because it is constant given \(\eta\). The conditional Fisher information is therefore bounded by \(\mathcal B_I\) for every \(t,\eta\), by (15). The derivative of its square-root density satisfies

\[
\|\partial_t\sqrt{r_t^\eta}\|_2
\le\tfrac12\sqrt{\mathcal B_I},
\qquad
\|\sqrt{r_t^\eta}-\sqrt{r_0^\eta}\|_2
\le\tfrac12|t|\sqrt{\mathcal B_I}.
\tag{17}
\]

The usual Cauchy–Schwarz inequality for square roots of densities gives \(\|r_t^\eta-r_0^\eta\|_{\rm TV}\le\|\sqrt{r_t^\eta}-\sqrt{r_0^\eta}\|_2\). Only **after** establishing the uniform bound at fixed \(\eta\) do we average with the endpoint marginal \(P_t^{\sigma_S}\). This proves the stronger joint-record statement

\[
\|P_t^{(\sigma_S,\phi_S)}-P_t^{\sigma_S}\mathsf R_0\|_{\rm TV}
\le\tfrac12|t|\sqrt{\mathcal B_I},
\tag{18}
\]

and hence the second line of (5). Here \(P_t^{\sigma_S}\mathsf R_0\) retains the input spin record in the joint pair. No moving-marginal derivative is used, and no finite-strength relative-entropy bound is inferred from the conditional Fisher bound alone.

All observed vectors in this proof are finite. Conditional on \(\sigma_S\), the source-bearing interiors are actual finite DLR kernels. The exterior remainder drops from (13) by conditional independence, not by a volume approximation. The auxiliary noise in (8) is the exact finite marginal of (1). These facts make (5)–(18) statements directly in the prescribed infinite-volume state; no infinite matrix inversion or growing-volume interchange is needed.

## Reconstruction of the complete magnetic source experiment

Let \(\mathsf Q_0(\eta,d\sigma)=\mu(d\sigma\mid\sigma_S=\eta)\) be the original spin conditional kernel. The same conditional variance argument as in [Separator information, (4)–(9)](separator-information.md) gives

\[
\|P_t^{\sigma}-P_t^{\sigma_S}\mathsf Q_0\|_{\rm TV}
\le\tfrac12|t|\sqrt{\mathcal C_I}.
\tag{19}
\]

Indeed, conditional on \(\sigma_S\), the source on \(S\) is fixed and the conditional log moment generating function of \(X_I\) has second derivative at most \(\mathcal C_I\) for every magnetic parameter, by (14) applied to two source legs. Integrating this curvature gives the conditional relative-entropy bound \(t^2\mathcal C_I/2\), after which Pinsker gives (19). This use of an exact conditional log partition function is separate from the Fisher-length argument in (17).

Combining (19) with the first line of (5) yields one parameter-independent reconstruction from the auxiliary record:

\[
\boxed{
\|P_t^\sigma-P_t^{\phi_S}\mathsf K_0\mathsf Q_0\|_{\rm TV}
\le\tfrac12|t|(\sqrt{\mathcal C_I}+\sqrt{\mathcal A_S}).}
\tag{20}
\]

The output is the complete physical spin configuration. If the full joint lift is desired, append its original conditional Gaussian kernel \(\sigma\mapsto\phi\), which is unchanged under the magnetic tilt and does not increase total variation.

## An unconditional vanishing-density construction

Take the diffuse native source family

\[
M_N=\sum_xw_{N,x}\sigma_x,
\qquad 0\le w_{N,x}\le a_0,
\qquad \operatorname{supp}w_N\subset\Lambda_N,
\qquad \sum_xw_{N,x}\ge\zeta N^3,
\tag{21}
\]

with fixed positive \(a_0,\zeta\). Retain its actual zero-field variance and use

\[
V_N=E M_N^2\asymp N^3\chi_N,
\qquad X_N=M_N/\sqrt{V_N},
\qquad a_{N,x}=w_{N,x}/\sqrt{V_N}.
\tag{22}
\]

The variance comparison, fixed-ratio susceptibility comparison, and \(\chi_N\to\infty\) are the established native inputs in [Current route, (14)–(17)](current-route.md). No power law or scaling-limit premise is assumed.

Use cubes of side comparable to \(r\), separated by one-spin-thick coordinate walls. Retain all interiors needed to cover the source box; observe their exterior neighbors and every source vertex on a wall. This gives a finite separator \(S_{N,r}\) and a finite interior union \(I_{N,r}\), with

\[
|S_{N,r}|\le C(N^3/r+N^2),\qquad
|\{u\in I_{N,r}:u\sim S_{N,r}\}|
\le C(N^3/r+N^2).
\tag{23}
\]

The interiors are full cubes, with zero source weights at unused vertices. Spins at intersections of walls that carry source are included in \(S_{N,r}\), even when they are not nearest neighbors of an interior. Every original source spin remains in (2).

Each free interior correlation row is bounded by \(\chi_{Cr}\). Equations (3), (22), and (23) therefore give, for \(1\le r\le N\),

\[
\boxed{
\mathcal A_{N,r}\le\frac{C}{r\chi_N},\qquad
\mathcal B_{N,r}\le
\frac{C\kappa_\lambda\chi_{Cr}^{\,2}}{r\chi_N},\qquad
\mathcal C_{N,r}\le C\frac{\chi_{Cr}}{\chi_N}.}
\tag{24}
\]

In the middle estimate a boundary vertex uses only the source in its own connected interior. The first estimate is an \(\ell^2\) source cost; it does not bound the variance of the entire magnetic source on the walls. No such variance estimate is needed.

Let \(T_N\ge1\) be any deterministic family with

\[
T_N^2=o(\chi_N).
\tag{25}
\]

Choose \(r_N\le\sqrt N\) tending to infinity sufficiently slowly that

\[
\chi_{Cr_N}\le(\chi_N/T_N^2)^{1/4}.
\tag{26}
\]

For example choose the largest admissible integer radius, once the admissible set is nonempty. Every fixed radius is eventually admissible, so \(r_N\to\infty\). With \(\Theta_N=\chi_N/T_N^2\to\infty\), (24) gives

\[
T_N^2\mathcal A_{N,r_N}\le C/(r_N\Theta_N),\qquad
T_N^2\mathcal B_{N,r_N}\le C\kappa_\lambda/(r_N\sqrt{\Theta_N}),\qquad
T_N^2\mathcal C_{N,r_N}\le C \Theta_N^{-3/4}.
\tag{27}
\]

Consequently the same two finite records on the same separator satisfy

\[
\boxed{
\begin{aligned}
\frac{|S_{N,r_N}|}{N^3}&\longrightarrow0,\\
\sup_{|t|\le T_N}
\|P_{N,t}^{\sigma_S}-P_{N,t}^{\phi_S}\mathsf K_{0,N}\|_{\rm TV}
&\longrightarrow0,\\
\sup_{|t|\le T_N}
\|P_{N,t}^{\phi_S}-P_{N,t}^{\sigma_S}\mathsf R_{0,N}\|_{\rm TV}
&\longrightarrow0,\\
\sup_{|t|\le T_N}
\|P_{N,t}^{\sigma}-P_{N,t}^{\phi_S}\mathsf K_{0,N}\mathsf Q_{0,N}\|_{\rm TV}
&\longrightarrow0.
\end{aligned}}
\tag{28}
\]

Here \(S=S_{N,r_N}\), \(P_{N,t}\) is the actual full source tilt by \(tM_N/\sqrt{V_N}\), and every kernel is taken at zero field before \(t\) varies. The fixed lift parameter \(\lambda\) appears only through the fixed constant \(\kappa_\lambda\). This is an unconditional all-scale assertion about the specified critical model, not a statement only on a hypothetical Gaussian branch.

## A single macroscopic boundary remains different

For one cube \(I_R\) of radius \(R\) and its external neighboring separator, let the source have support in \(\Lambda_{cN}\), with \(R\ge2cN\). Write \(W_N=\sum_xw_{N,x}\) and retain \(a=w_N/\sqrt{V_N}\). Free-domain correlation is at most the original bulk correlation, so the exact boundary-channel budget obeys

\[
\mathcal B_{I_R}\le
C\kappa_\lambda\frac{W_N^2}{V_N}R^2
\left(\sup_{|z|_\infty\ge R-cN}G(z)\right)^2.
\tag{29}
\]

The native infrared bound \(G(z)\le C/(1+|z|)\) alone does not produce a decaying factor as \(R\) increases in this expression. Under the **additional** two-sided power envelope \(G(z)\asymp(1+|z|)^{-p}\), with \(1<p<3/2\), the source variance is \(V_N\asymp N^{6-p}\), and (29) becomes

\[
\mathcal B_{I_R}\le C\kappa_\lambda N^pR^{2-2p}.
\tag{30}
\]

At fixed \(R/N=L\), this upper bound is \(C\kappa_\lambda L^{2-2p}N^{2-p}\); it does not prove vanishing. A moving outer boundary does pay the bound: choosing \(R_N=N^\gamma\) with \(\gamma>p/(2p-2)\) makes (30) tend to zero at fixed \(\lambda\). That rescaled boundary goes to infinity and does not establish locality at a fixed continuum domain. The power envelope is explicitly additional; it is not inferred here from fixed-test Gaussian convergence.

For a fixed macroscopic domain, the useful unresolved quantity is the actual free-domain boundary potential square in (3). Replacing it by the bulk majorant loses any suppression specific to a free boundary. Allowing \(\lambda\) to grow could also reduce \(\kappa_\lambda\), but would change the auxiliary representation with scale and does not by itself establish a fixed-lift Gaussian-limit Markov property.

## Research boundary

Equation (28) establishes a quantitative equivalence between complete auxiliary and physical separator observations, including the magnetic source on the separator, and a common reconstruction of the original source experiment. It pays both the correlated Gaussian leakage across the separator and the actual source normalizer. The previously obtained [collective fourth-cumulant preservation](auxiliary-collective-response.md) is not used as an unproved conditional convergence assertion.

The network in (28) has more and more microscopic surfaces inside every fixed source region. Its complete record is not a fixed finite list of continuum tests. Even equivalence of the two records does not identify the microscopic conditional predictor with a functional of the limiting field's smooth trace. For a single macroscopic boundary, the additional budget in (3) is not presently shown to vanish. These two limitations prevent an inference from native locality to the Markov property of a putative Gaussian Riesz limit.

The finite record channel was developed with the delegated auxiliary-Markov exploration; the grid construction and complete-source treatment were developed in coordination with the research lead. The DSS introduction, arbitrary-field setup, Corollary 1.3 and its free-boundary scope were read directly at the linked primary source. The existing separator reconstruction theorem and native susceptibility comparisons are credited at their use. No independent review, numerical validation, or resolution of the full scaling-limit problem is claimed.
