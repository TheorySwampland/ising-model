# Native inverse-covariance comparison

Date: 2026-10-12. Written from eighth-batch baseline `da3e5bcf`. The [entry](../ENTRY.md), [signed scale response](signed-scale-response.md), and the relevant current status were read. This note proves an unconditional finite-record covariance comparison under actual local pair-coupling changes. It does not prove exponent existence, a constant amplitude, or covariance scale convergence for the [target model](../input/problem.md).

The substantial input is the already adopted [DSS fourth-cumulant matrix theorem](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/fourth-cumulant-matrix-and-field-comparison.md#1-the-theorem-and-its-source), also scoped in [Gram response](gram-response.md). Its assertion is retained without another independent review: for every finite zero-field pair-Ising ferromagnet and every fixed marked pair \(u,v\),

\[
\mathsf D^{uv}_{xy}:=-\kappa_4(\sigma_x,\sigma_y,\sigma_u,\sigma_v)
\quad\text{is positive semidefinite as a matrix in }x,y.
\tag{1}
\]

The marked sites may coincide. No Gaussian-law hypothesis is used. The new deduction here is an inverse-covariance order, its exact finite-record denominator, and its passage to the prescribed critical state with local heating or cooling.

## Finite-record theorem

Let \(\mu=\mu_{\beta_c}^{\mathrm f}\) be the actual critical infinite-volume state. Let \(D\subset\mathbb Z^3\) be finite, and let

\[
C_0=(\mu\sigma_x\sigma_y)_{x,y\in D}.
\tag{2}
\]

Let \(B\) be a symmetric matrix indexed by \(D\), with zero diagonal and \(B_{uv}\ge0\) for \(u\ne v\). Define the genuine local heated law by

\[
\frac{d\mu_B}{d\mu}
=\frac{\exp\{\tfrac12\sigma_D^{\mathsf T}B\sigma_D\}}
{\mu\exp\{\tfrac12\sigma_D^{\mathsf T}B\sigma_D\}},
\qquad
C_B=(\mu_B\sigma_x\sigma_y)_{x,y\in D}.
\tag{3}
\]

The tilt is bounded at each fixed finite \(D,B\), and is invariant under global spin reversal. Thus these matrices are the actual centered covariance matrices. Heating may add finite-range or other finitely supported positive pair couplings; it need not preserve the nearest-neighbor form of the perturbed Hamiltonian. The initial law in (3) is always the exact model in the problem.

The matrices are strictly positive definite. Indeed every finite spin pattern on \(D\) has positive probability under the original finite-energy state, and the bounded positive tilt preserves that property. A nonzero linear spin polynomial cannot therefore have zero variance.

The unconditional inverse inequality is

\[
\boxed{C_B^{-1}+B\succeq C_0^{-1}.}
\tag{4}
\]

If, in addition, its explicitly computable denominator is positive definite, then

\[
\boxed{
C_0^{-1}-B\succ0
\quad\Longrightarrow\quad
C_B\preceq(C_0^{-1}-B)^{-1}.
}
\tag{5}
\]

In particular (5) controls every signed vector \(f\in\mathbb R^D\):

\[
\operatorname{Var}_{\mu_B}\!\left(\sum_{x\in D}f_x\sigma_x\right)
\le f^{\mathsf T}(C_0^{-1}-B)^{-1}f.
\tag{6}
\]

There is a complementary cooling statement. Suppose the only nonzero entries of \(B\) are on native nearest-neighbor edges and \(0\le B_{uv}\le\beta_c\), so subtracting them leaves every pair coupling nonnegative. Let \(\mu_{-B}\) be the actual normalized local cooling tilt. Then

\[
\boxed{
C_0^{-1}+B\succ0,
\qquad
C_{-B}\succeq(C_0^{-1}+B)^{-1}.
}
\tag{7}
\]

The positivity of the denominator in (7) is a conclusion, including when the zero-diagonal matrix \(B\) itself has negative eigenvalues. No such automatic positivity is asserted for the heating denominator in (5).

These are matrix inequalities, not entrywise assertions about inverse covariance. In particular they do not claim that the inverse covariance has nonpositive off-diagonal entries, or that actual covariance increases in Loewner order under heating.

## Exact inverse response

First work in a finite zero-field Ising ferromagnet on a graph \(V\). Write \(J\) for its symmetric interaction matrix with zero diagonal, so the Hamiltonian exponent is \(\tfrac12\sigma^{\mathsf T}J\sigma\). Let \(J(t)\) be a differentiable coordinatewise increasing path, and let \(G_t\) be the full spin covariance matrix. Pair-coupling differentiation and the fourth-cumulant identity give

\[
\begin{aligned}
\dot G_t(x,y)
&=\sum_{u<v}\dot J_{uv}(t)
\operatorname{Cov}_t(\sigma_x\sigma_y,\sigma_u\sigma_v)\\
&=(G_t\dot J_tG_t)_{xy}-T_t(x,y),\\
T_t&=\sum_{u<v}\dot J_{uv}(t)\mathsf D_t^{uv}\succeq0.
\end{aligned}
\tag{8}
\]

The two Wick cross-pairings are exactly the two orientations in \(G_t\dot J_tG_t\). The sign of \(T_t\) is (1), not an attempted promotion of GKS entrywise order to matrix order. Differentiating the inverse gives

\[
\boxed{
\frac d{dt}(G_t^{-1}+J_t)
=G_t^{-1}T_tG_t^{-1}\succeq0.
}
\tag{9}
\]

Hence for arbitrary ordered finite ferromagnetic coupling fields \(J_0\le J_1\),

\[
G_1^{-1}+J_1\succeq G_0^{-1}+J_0.
\tag{10}
\]

The conclusion also has an exact positive remainder. Along the linear path \(J_t=J_0+tB\), \(0\le t\le1\),

\[
G_1^{-1}=G_0^{-1}-B+\mathcal R_B,
\qquad
\mathcal R_B=\int_0^1G_t^{-1}T_tG_t^{-1}dt\succeq0.
\tag{11}
\]

It is \(\mathcal R_B\), formed from the actual fourth cumulant in the changing Ising background, that separates the response from the Gaussian resolvent.

For a local change supported on \(D\subset V\), there are two compatible ways to retain the correct denominator. Directly restrict (8) to \(x,y\in D\). Since both endpoints of every changed pair lie in \(D\), the matrix product closes exactly:

\[
\dot C_t=C_tBC_t-T_{t,D},\qquad
T_{t,D}=\sum_{u<v\in D}B_{uv}(\mathsf D_t^{uv})_{D,D}\succeq0.
\tag{12}
\]

Thus

\[
C_B^{-1}=C_0^{-1}-B+
\int_0^1C_t^{-1}T_{t,D}C_t^{-1}dt.
\tag{13}
\]

The marginal on \(D\) need not itself have a pair-Ising Hamiltonian. Equation (12) only uses the actual pair perturbation in the full model and the principal restrictions of its fourth matrices.

Alternatively, apply (10) in the full graph and take a Schur complement. In block notation for \(D\) and \(V\setminus D\), the Schur complement of \(G_0^{-1}-\widetilde B\), where \(\widetilde B\) is the zero extension of \(B\), is precisely

\[
C_0^{-1}-B.
\tag{14}
\]

The untouched complementary block is positive definite. Therefore the full Gaussian denominator is positive definite if and only if (14) is, and its inverse restricted to \(D\) is \((C_0^{-1}-B)^{-1}\). This verifies that no inverse of a truncated kernel has been substituted for the correct Schur denominator.

Equations (4)–(5) follow from (13) and the order-reversing property of matrix inversion on positive definite matrices. For cooling, apply (10) with the cooled background as the lower-coupling endpoint. It gives

\[
C_{-B}^{-1}\preceq C_0^{-1}+B.
\tag{15}
\]

The left side is positive definite, so the right side is automatically positive definite. Inverting proves (7).

## Actual critical passage

Choose increasing free boxes containing \(D\) and all changed edges. Their zero-field laws converge to the prescribed \(\mu\). At fixed \(D,B\), the numerator and denominator in (3) are expectations of bounded local functions, and the denominator is bounded away from zero. Thus every locally tilted covariance converges to \(C_B\). The same applies to cooling.

The limit covariance matrices remain strictly positive definite by the finite-energy argument above, so their inverses converge. Passing finite-volume (4) and (15) to the limit proves the infinite-state inverse inequalities without any infinite covariance inverse. If \(C_0^{-1}-B\succ0\), it is also positive definite in all sufficiently large approximating boxes; the resolvent inequality then passes as well.

One can equivalently differentiate the bounded local critical tilt directly. The fourth matrices along that tilt are limits of the finite ferromagnetic fourth matrices, and hence are positive semidefinite. This gives (12)–(13) in the actual critical state at every finite record size. No uniform control in a growing record is assumed in this passage.

## Explicit susceptibility window

Let \(D_N\) lie in a cube of diameter at most \(cN\), with \(c\) fixed. Put

\[
\Xi_N=\sup_{x\in D_N}\sum_{y\in D_N}G(x-y)
\le\chi_{c'N},\qquad
\chi_R=\sum_{|z|_\infty\le R}G(z).
\tag{16}
\]

Since \(C_0\) has nonnegative entries, \(\|C_0\|_{\rm op}\le\Xi_N\). Suppose \(B_N\) is supported on native edges within \(D_N\), each of magnitude at most \(\varepsilon\). Its row sums and operator norm are at most \(6\varepsilon\). Hence

\[
\|C_0^{1/2}B_NC_0^{1/2}\|_{\rm op}
\le r_N:=6\varepsilon\Xi_N.
\tag{17}
\]

The resolvent theorem gives, for heating with \(r_N<1\),

\[
\boxed{C_{B_N}\preceq\frac1{1-r_N}C_0.}
\tag{18}
\]

For any allowed cooling, with \(\varepsilon\le\beta_c\), it gives

\[
\boxed{C_{-B_N}\succeq\frac1{1+r_N}C_0.}
\tag{19}
\]

For (19), the matrix \(I+C_0^{1/2}B_NC_0^{1/2}\) is positive definite by (7) and is at most \((1+r_N)I\); inversion proves the assertion without a smallness assumption on \(r_N\). These bounds apply simultaneously to all signed linear probes supported in the record.

For nonnegative probes, GKS supplies the other, elementary direction: heating increases their variance and cooling decreases it. In particular \(\varepsilon\chi_{c'N}\to0\) gives relative variance stability for every nonnegative probe in this window. For arbitrary signed probes, only the one-sided matrix bounds (18)–(19) are asserted. Covariance need not increase in Loewner order under heating, because even the individual spin variances remain equal to one while off-diagonal entries increase.

The susceptibility-sized window alone is not a new temperature-to-length identification. Its new feature is the exact record resolvent and the simultaneous signed-probe order. It is unconditional on Gaussianity, applies at each finite record size in the original critical law, and retains the actual perturbed normalizer. It is therefore distinct from the earlier subthreshold finite-rank MGF comparison on a hypothesized Gaussian scaling branch.

## Translation-invariant inverse flow

The same formula gives an exact Fourier diagnostic below criticality. Let \(G_\beta(x)\) be the homogeneous nearest-neighbor two-point function for \(\beta<\beta_c\), and \(\chi(\beta)=\sum_xG_\beta(x)<\infty\). Define

\[
T_\beta(x)
=-\sum_{\{u,v\}:u\sim v}
\kappa_{4,\beta}(\sigma_0,\sigma_x,\sigma_u,\sigma_v).
\tag{20}
\]

Its summands are nonnegative by Lebowitz. GKS gives the further entrywise bound

\[
0\le-\kappa_4(\sigma_0,\sigma_x,\sigma_u,\sigma_v)
\le G_\beta(u)G_\beta(x-v)+G_\beta(v)G_\beta(x-u).
\tag{21}
\]

Thus \(\sum_xT_\beta(x)\le6\chi(\beta)^2\). The kernel \(T_\beta(x-y)\) is positive semidefinite by (1) and summation over the marked edge. It follows that

\[
0\le\widehat T_\beta(k)\le\widehat T_\beta(0)
\quad(k\in[-\pi,\pi]^3).
\tag{22}
\]

Use the adjacency symbol \(\widehat A(k)=2\sum_{j=1}^3\cos k_j\). The covariance differentiation in (8) becomes

\[
\partial_\beta\widehat G_\beta(k)
=\widehat A(k)\widehat G_\beta(k)^2-\widehat T_\beta(k).
\tag{23}
\]

All sums and derivatives here are legitimate in the subcritical regime. On a compact subcritical \(\beta\)-interval, dominate the nonnegative derivatives and fourth terms by the two-point products at a larger still-subcritical parameter using (21) and GKS. Their total mass is bounded by \(6\chi^2\). Finite-volume differentiation therefore passes by dominated convergence.

The Fourier covariance is strictly positive. For a finitely supported signed vector \(f\), condition successively on either parity class of the bipartite lattice. Spins in the other class are conditionally independent, with conditional variance at least \(\operatorname{sech}^2(6\beta)\). Hence

\[
\operatorname{Var}_\beta\left(\sum_xf_x\sigma_x\right)
\ge\tfrac12\operatorname{sech}^2(6\beta)\sum_xf_x^2.
\tag{24}
\]

As \(G_\beta\in\ell^1\), its Fourier transform is continuous, so this operator lower bound gives strict positivity at every momentum. Define the corrected inverse covariance

\[
\Sigma_\beta(k)=\widehat G_\beta(k)^{-1}+\beta\widehat A(k).
\tag{25}
\]

Then the actual thermal response satisfies

\[
\boxed{
\partial_\beta\Sigma_\beta(k)
=\frac{\widehat T_\beta(k)}{\widehat G_\beta(k)^2}\ge0.
}
\tag{26}
\]

This is monotonicity in inverse temperature at each fixed momentum. Starting from independent spins, it gives \(\Sigma_\beta(k)\ge1\), recovering the mean-field resolvent bound where that bound has a positive denominator. Equation (26) retains a more informative actual fourth-cumulant remainder, but does not by itself order distinct momenta.

In particular, subtracting the zero-momentum equation gives

\[
\begin{aligned}
\partial_\beta\left[\widehat G_\beta(k)^{-1}-\chi(\beta)^{-1}\right]
={}&6-\widehat A(k)\\
&+\frac{\widehat T_\beta(k)}{\widehat G_\beta(k)^2}
-\frac{\widehat T_\beta(0)}{\chi(\beta)^2}.
\end{aligned}
\tag{27}
\]

The difference on the second line is the unpaid dispersion response. Although both its numerators are nonnegative and ordered by (22), its denominators also change with momentum. Neither (22) nor the inverse-Loewner theorem determines this difference's sign or its joint behavior as \(\beta\uparrow\beta_c\) and \(k\to0\). No inverse of the full critical infinite-volume covariance, and no critical Fourier derivative, is invoked.

The zero-momentum identity has a useful current interpretation. Put

\[
R_\beta(x)
=-\frac1{2\chi(\beta)^2}
\sum_{a,b}\kappa_{4,\beta}(\sigma_a,\sigma_b,\sigma_0,\sigma_x).
\tag{28}
\]

The same inherited fourth-matrix theorem gives a nonnegative Gram kernel with \(R_\beta(0)=1\) and \(0\le R_\beta(x)\le1\). Translation invariance and cubic symmetry give \(\widehat T_\beta(0)=6\chi(\beta)^2R_\beta(e_1)\). Consequently

\[
\boxed{-\partial_\beta\chi(\beta)^{-1}=6[1-R_\beta(e_1)].}
\tag{29}
\]

The native switching formula identifies \(R_\beta(e_1)\) as a joining probability for two independent source currents: sample their second endpoints \(a,b\) with respective weights \(G_\beta(0,a)/\chi\) and \(G_\beta(e_1,b)/\chi\), and take source pairs \(\{0,a\}\) and \(\{e_1,b\}\). Thus a temperature-to-length argument still needs a quantitative annular estimate for the nonjoining probability as these endpoint distributions spread. The positivity in (29) is not such an estimate.

## Why ordered dilution does not identify a critical scale

The new [all-order Wick increment comparison](../../critical-3d-ising-conformal-limit-defect/work/wick-increment-comparison.md) is already an adopted theorem. Its coupling order does not directly compare the original model at two physical scales. A canonical attempt has a quantitative obstruction in the actual nearest-neighbor model.

Fix an integer \(\lambda>1\), and retain only the subdivided coarse cubic skeleton with vertices \(\lambda\mathbb Z^3\): each nearest-neighbor coarse edge is represented by its straight length-\(\lambda\) native path. Delete every other bond. Interior path vertices have degree two, and different paths meet only at coarse vertices. Summing the degree-two spins exactly gives the homogeneous coarse-lattice coupling

\[
J_{\rm eff}(\lambda)
=\operatorname{arctanh}[(\tanh\beta_c)^\lambda]<\beta_c.
\tag{30}
\]

This endpoint is ordered below the original coupling field, but it is subcritical on the coarse lattice. Choose a fixed \(\lambda\) large enough that \(5(\tanh\beta_c)^\lambda<1\). In the high-temperature expansion, selecting a self-avoiding path between the two sources and dropping its exclusion constraint on the remaining even subgraph bounds the correlation by the sum of path weights. Bounding their number by \(6\cdot5^{n-1}\) at length \(n\) gives the explicit susceptibility bound

\[
\chi_{\rm dil}\le
1+\frac{6(\tanh\beta_c)^\lambda}
{1-5(\tanh\beta_c)^\lambda}<\infty.
\tag{31}
\]

For a fixed nonzero nonnegative compact smooth source sampled on the coarse sites, write \(V_N^{\rm dil}\) for its variance in this diluted model and \(V_N^{\rm crit}\) for its variance in the unchanged critical model. The finite diluted susceptibility gives \(V_N^{\rm dil}=O(N^3)\). A positive plateau of the source gives

\[
V_N^{\rm crit}\ge cN^3
\sum_{|z|_\infty\le c'N}G(\lambda z),
\qquad
\boxed{\frac{V_N^{\rm dil}}{V_N^{\rm crit}}\longrightarrow0.}
\tag{32}
\]

The sampled susceptibility in (32) diverges. To see this without a power law, write any lattice site as \(x=\lambda z+r\), with \(r\) in a fixed finite residue box. GKS applied to the two spin products through \(x\) gives \(G(\lambda z)\ge G(x)G(r)\). The finitely many \(G(r)\) have a positive minimum. Thus convergence of the sampled susceptibility would imply convergence of the full critical susceptibility, a contradiction.

In the original normalization, this ordered dilution loses asymptotically all the source variance. Already at second order its normalized increment tends to one. At order \(2m\), the contracted Wick-increment upper bound is \((2m-1)!![1-(V_N^{\rm dil}/V_N^{\rm crit})^m]\), which remains of full Gaussian size. It does not produce a small scale increment.

To make the coarse endpoint exactly critical by this series construction instead requires retained fine-edge couplings

\[
J_{\rm lift}(\lambda)
=\operatorname{arctanh}[(\tanh\beta_c)^{1/\lambda}]>\beta_c.
\tag{33}
\]

They exceed the original couplings on the skeleton and vanish off it. The resulting coupling fields are unordered, so neither Wick increment monotonicity nor (10) supplies a signed comparison between the two critical observations. This rules out that particular ordered-dilution bridge, not all possible coarse-graining constructions.

## Scope

The proved addition is the native inverse-Loewner flow and its finite-record heating and cooling resolvents. The critical passage keeps the original state, actual local Gibbs normalizers, exact Schur denominator, and every signed recorded linear probe. It requires no Gaussian tangent and no critical exponent.

The estimate orders couplings at fixed observed sites. It does not order physical dilation. Its translation-invariant form exposes the remaining momentum-dependent fourth-cumulant quotient in (27); the susceptibility form exposes a source-current nonjoining probability in (29). Neither is controlled by the present positivity arguments. The canonical ordered dilution also has the macroscopic variance loss (32), so the all-order Wick theorem does not repair that particular scale comparison.

No summable signed curvature estimate, convergence of \(V(2N)/V(N)\) or \(V(3N)/V(N)\), or fixed pure-power amplitude follows here. The full target and those normalization requirements remain open.
