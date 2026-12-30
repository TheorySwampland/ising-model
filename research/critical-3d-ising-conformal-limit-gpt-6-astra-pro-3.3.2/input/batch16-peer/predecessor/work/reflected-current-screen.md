# Reflected current screen

The [positive-cone refinement](../../../../../critical-3d-ising-conformal-limit/work/positive-cone-boundary-screen.md) makes the relative prediction bound uniform over every nonnegative scale-dependent linear target in an inner cube. Its boundary innovation and current-interface identities retain a quantitative critical-flux gap; the signed and nonlinear maximal-correlation extensions are not established.

Written 2026-10-02. In a finite ferromagnetic Ising graph separated into two reflected halves by a set of fixed vertices, the current hitting kernel is at most twice the reflected spin covariance, entry by entry. Combining this estimate with the [current prediction and union bound](current-hit-prediction.md) controls prediction of every nonnegative linear bulk spin sum from a closed cubical boundary. A monotone coupling and association extend the bound to Lipschitz functions of signed bulk smears. Along a hypothetical white covariance tangent, their conditional finite-dimensional laws given the entire cube exterior converge to deterministic white Gaussian laws in the prescribed critical state.

This closes the finite-face joining step for bulk observables with support separated from the cube boundary. It does not prove an absolute sharpness-flux contraction, exclude the white endpoint, or establish the scaling limit required in [the problem](../../../problem.md).

## Finite reflection

Let a finite zero-field ferromagnetic Ising graph have vertex decomposition

\[
V=D\sqcup B\sqcup\theta D,
\tag{1}
\]

where the involution \(\theta\) fixes every vertex of \(B\), preserves all couplings, and there are no edges between \(D\) and \(\theta D\). All couplings are finite and nonnegative. Use the normalized partition functions and component coefficients \(W_{xy}(C)\) of the [current identity](current-hit-prediction.md#signed-field-component-identity).

Explicitly, for any induced vertex set \(U\),

\[
Z_U(h)=2^{-|U|}\sum_{\sigma\in\{-1,1\}^U}
\exp\left(\sum_{e\subset U}J_e\sigma_e+\sum_{i\in U}h_i\sigma_i\right),
\qquad Z_\varnothing=1.
\tag{1a}
\]

This normalization identifies \(Z_U(0)\) with the sourceless current partition function, without a vertex-count factor.

For \(\eta\in\{-1,1\}^B\), write

\[
q_\eta=2^{-|B|}e^{H_B(\eta)},\quad
h_i^\eta=\sum_{b\in B}J_{ib}\eta_b,\quad
Z(\eta)=Z_D(h^\eta),\quad Z_0=Z_D(0).
\tag{2}
\]

Reflection and conditional independence give

\[
Z_V=\sum_\eta q_\eta Z(\eta)^2,\qquad
\mu_B(\eta)=\frac{q_\eta Z(\eta)^2}{Z_V}.
\tag{3}
\]

For \(C\subseteq D\), put

\[
L_C(\eta)=Z_{D\setminus C}(h^\eta),\quad
L_{C,0}=Z_{D\setminus C}(0),\quad
r_C=L_C/Z,\quad r_{C,0}=L_{C,0}/Z_0.
\tag{4}
\]

Deleted vertices and their incident edges are removed; the remaining field is only restricted, without adding fields from deleted spins.

## Partition comparison

For \(U\subseteq D\), define the boundary polynomial

\[
p_U(\eta)=\frac{Z_U(h^\eta)}{Z_U(0)}.
\tag{5}
\]

Both \(p_U\) and \(p_D-p_U\) have nonnegative coefficients in the Walsh expansion in the boundary spins. To see this, let \(E(U,B)\) be the edges joining \(U\) to \(B\). Expanding those edges gives

\[
p_U(\eta)=
\prod_{e\in E(U,B)}\cosh J_e
\sum_{F\subseteq E(U,B)}
\left(\prod_{e\in F}\tanh J_e\right)
\langle\sigma_{\partial_U F}\rangle_{U,0}
\eta_{\partial_B F}.
\tag{6}
\]

The parity boundaries specify the odd incident degrees of \(F\) on the indicated vertex sets. Every coefficient is nonnegative by GKS. In the expansion for \(p_D\), retain only subsets \(F\subseteq E(U,B)\). Their spin correlations are at least their counterparts in (6), by zero-field GKS domain monotonicity. Their common prefactor has the additional factors \(\cosh J_e\ge1\) for edges incident to \(D\setminus U\). All omitted terms are nonnegative. Grouping terms with the same boundary monomial proves the coefficientwise comparison.

The product \(p_U(p_D-p_U)\) therefore also has nonnegative Walsh coefficients. Every spin moment under the zero-field ferromagnetic boundary weight \(q\) is nonnegative, again by GKS. Its normalization is irrelevant. Consequently

\[
\sum_\eta q_\eta p_U(\eta)
\bigl(p_D(\eta)-p_U(\eta)\bigr)\ge0.
\tag{7}
\]

Taking \(U=D\setminus C\), multiplying out the constants, and using (3) yields the crucial comparison

\[
\boxed{
\mathbb E_{\mu_B}r_C^2
\le r_{C,0}\,\mathbb E_{\mu_B}r_C.
}
\tag{8}
\]

Indeed, its two sides are respectively \(Z_V^{-1}\sum qL_C^2\) and \(Z_V^{-1}(L_{C,0}/Z_0)\sum qZL_C\). This is an averaged comparison in the squared boundary weight (3). No pointwise comparison of partition ratios in mixed-sign fields is asserted.

## Current comparison

Fix labelled vertices \(x,y\in D\), allowing \(x=y\). Write

\[
g=G_V(x,y),\quad g_0=G_D(x,y),\quad
Q=\mathbb E[m_x(B)m_y(B)],\quad
H=H_{xy}(B),\quad K=g-H.
\tag{9}
\]

Here \(H\) is the unnormalized current hitting mass defined in (2) of the [current note](current-hit-prediction.md#finite-graph-convention). For distinct sources, the source component contains both labels; on the diagonal it is the component of the retained label in two sourceless currents.

All components avoiding \(B\) and containing \(x\) lie in \(D\). The signed-field component identity, the full-graph avoidance decomposition, and the zero-field identity on \(D\) give respectively

\[
\begin{aligned}
g-Q&=\sum_{C\subseteq D:\,x,y\in C}
W_{xy}(C)\mathbb E r_C^2,\\
K&=\sum_{C\subseteq D:\,x,y\in C}
W_{xy}(C)(\mathbb E r_C)^2,\\
g_0&=\sum_{C\subseteq D:\,x,y\in C}
W_{xy}(C)r_{C,0}^2.
\end{aligned}
\tag{10}
\]

For the middle identity, \(\mathbb E r_C=Z_{V\setminus C}/Z_V\): deleting \(C\) changes one half partition function to \(L_C\), leaving the other equal to \(Z\).

Apply (8), then Cauchy–Schwarz to the two vectors with coordinates \(\sqrt{W_{xy}(C)}r_{C,0}\) and \(\sqrt{W_{xy}(C)}\mathbb E r_C\). Equations (10) give

\[
g-Q\le\sum_C W_{xy}(C)r_{C,0}\mathbb E r_C
\le\sqrt{g_0K}.
\tag{11}
\]

The left side is nonnegative because the conditional Ising covariance is nonnegative. If \(g_0>0\), domain monotonicity gives \(g_0\le g\), and therefore

\[
\boxed{
H\le g-\frac{(g-Q)^2}{g_0}
\le2Q-\frac{Q^2}{g}\le2Q.
}
\tag{12}
\]

If \(g_0=0\), positivity of the partition ratios in the last identity of (10) forces every coefficient \(W_{xy}(C)\) in that sum to vanish. The first two identities then give \(g-Q=K=0\), so \(H=Q=g\); the final bound remains valid. This also covers \(g=0\) without dividing by it.

The halves are independent given \(\sigma_B\), and reflection identifies their conditional means. Thus

\[
Q=G_V(x,\theta y).
\tag{13}
\]

Combining (12)–(13) proves the entrywise screen estimate

\[
\boxed{H_{xy}(B)\le2G_V(x,\theta y),\qquad x,y\in D.}
\tag{14}
\]

For every \(M=\sum_{x\in D}w_x\sigma_x\) with \(w_x\ge0\), summation yields

\[
\boxed{H_M(B)\le2\mathbb E[M\,\theta M].}
\tag{15}
\]

The argument is entrywise; it requires no positive-semidefinite assertion about the current remainder. Nonnegative weights are essential to this summation.

The quadratic correction also survives summation. Put \(S=\mathbb E M^2\) and \(Q_M=\mathbb E[M\,\theta M]\). If \(S>0\), weighted Cauchy–Schwarz gives

\[
\sum_{x,y:G_V(x,y)>0}
w_xw_y\frac{G_V(x,\theta y)^2}{G_V(x,y)}
\ge\frac{Q_M^2}{S}.
\]

Pairs with \(G_V(x,y)=0\) have zero reflected covariance and zero hitting mass by (10)–(13). Thus (12) yields

\[
\boxed{H_M(B)\le2Q_M-\frac{Q_M^2}{S}.}
\tag{15a}
\]

If \(S=0\), every mass in this inequality vanishes, so (15) remains valid.

## Common torus

To join six offset coordinate planes, use one common even torus \(V_L=(\mathbb Z/2L\mathbb Z)^3\) with the nearest-neighbor Ising law at \(\beta_c\). Fix an integer \(r\) and the cube

\[
\Lambda_r=\{x\in\mathbb Z^3:|x_i|<r,\ i=1,2,3\}.
\]

Take \(L>4r\), embed this cube in the torus, and suppose \(M\) has nonnegative weights supported in \(\Lambda_r\). For each of the six choices \(i\in\{1,2,3\}\), \(s\in\{-r,r\}\), the reflection

\[
\theta_{i,s}(x)_i=2s-x_i\pmod{2L}
\]

fixes the two vertex planes \(x_i=s\) and \(x_i=s+L\). Let \(B_{i,s}\) be their union. Their complement consists of two reflected open slabs with no edges between them, so (15) applies. The entire target support lies in one slab for each of these reflections.

Let \(B_*\) be the union of these six pairs of planes. It lies outside \(\Lambda_r\) and contains its external vertex boundary \(\partial_{\rm ext}\Lambda_r\). The finite Gibbs Markov property gives

\[
\mathbb E_L[M\mid\sigma_{B_*}]
=\mathbb E_L[M\mid\sigma_{\partial_{\rm ext}\Lambda_r}]
=\mathbb E_L[M\mid\sigma_{V_L\setminus\Lambda_r}].
\tag{16}
\]

The [current prediction and union inequality](current-hit-prediction.md#nonnegative-linear-target-and-union), followed by (15) separately for the six pairs in this same graph, proves

\[
\boxed{
\operatorname{Var}_L\bigl(
\mathbb E_L[M\mid\sigma_{\partial_{\rm ext}\Lambda_r}]\bigr)
\le2\sum_{i=1}^3\sum_{s\in\{-r,r\}}
\mathbb E_L[M\,\theta_{i,s}M].
}
\tag{17}
\]

The distant companion planes are necessary for the common-torus reflection argument. No incompatible collection of separately centered free boxes is used.

## Critical-state passage

Keep \(r\) and the finite target \(M\) fixed while taking \(L\to\infty\). Every subsequential local torus limit is a Gibbs state, because any fixed finite-volume conditional specification agrees with the lattice specification once the torus is large enough. Critical uniqueness for the nearest-neighbor Ising model on \(\mathbb Z^3\), following from vanishing critical spontaneous magnetization, identifies that limit with the prescribed free state \(\mu_{\beta_c}^{\rm f}\). The critical-continuity input and the equivalence between vanishing plus magnetization and uniqueness are given in the archived Aizenman–Duminil-Copin–Sidoravicius source, at the corollary labelled `cor:main` and the appendix proposition labelled `prop:GScont`, respectively.

Both sides of (17) depend on finitely many spins once \(r\) is fixed. The predictor uses only the finite external vertex boundary. Its second moment is a continuous function of the corresponding finite joint probabilities, by the finite-observation formula in the [current note](current-hit-prediction.md#exhaustion-and-infinite-observation). The reflected target supports do not wrap around the torus for large \(L\). Thus (17) passes to \(\mu_{\beta_c}^{\rm f}\):

\[
\boxed{
\operatorname{Var}_\mu\bigl(
\mathbb E_\mu[M\mid\sigma_{\Lambda_r^c}]\bigr)
\le2\sum_{i=1}^3\sum_{s\in\{-r,r\}}
\mathbb E_\mu[M\,\theta_{i,s}M].
}
\tag{18}
\]

The replacement of the finite boundary by the entire exterior uses only the DLR specification of the finite cube. No infinite-current limit is needed: currents were used only before the finite-spin torus limit. This passage does not assert conditional independence of two infinite half-spaces, convergence of whole current components, or convergence of an infinite-plane current hitting event.

## Nonlinear envelope

Let \(D\) be a finite cube, \(B=\partial_{\rm ext}D\), and use its actual boundary marginal under \(\mu\). Take finitely many signed spin smears

\[
V_i=b\sum_{x\in D}f_{i,x}\sigma_x,\qquad b>0,
\]

and a real function \(F\) with finite coordinate Lipschitz constants \(a_i\), so that

\[
|F(v)-F(v')|\le\sum_i a_i|v_i-v_i'|.
\]

Define the nonnegative linear envelope and the two conditional means by

\[
M=b\sum_{x\in D}\left(\sum_i a_i|f_{i,x}|\right)\sigma_x,
\quad m_M(\eta)=\mathbb E[M\mid\sigma_B=\eta],
\quad m_F(\eta)=\mathbb E[F(V)\mid\sigma_B=\eta].
\tag{18a}
\]

For ordered boundary conditions \(\eta\le\xi\), the ferromagnetic finite-volume conditional laws admit a monotone coupling \(\sigma\le\tau\). In this coupling,

\[
|F(V(\tau))-F(V(\sigma))|
\le b\sum_x\left(\sum_i a_i|f_{i,x}|\right)(\tau_x-\sigma_x)
=M(\tau)-M(\sigma).
\]

Taking expectations shows \(|m_F(\xi)-m_F(\eta)|\le m_M(\xi)-m_M(\eta)\). Both \(m_M+m_F\) and \(m_M-m_F\) are therefore increasing functions of the boundary spins. The actual boundary marginal is associated, as a marginal of the ferromagnetic Ising state. Hence

\[
0\le\operatorname{Cov}(m_M+m_F,m_M-m_F)
=\operatorname{Var}m_M-\operatorname{Var}m_F.
\]

Together with finite-cube DLR, this proves

\[
\boxed{
\operatorname{Var}_\mu\bigl(\mathbb E_\mu[F(V)\mid\sigma_{D^c}]\bigr)
\le\operatorname{Var}_\mu\bigl(\mathbb E_\mu[M\mid\sigma_{D^c}]\bigr).
}
\tag{18b}
\]

The means of \(F(V)\) need not vanish, and neither \(F\) nor the signed smears need be increasing. This is an averaged inequality under the actual boundary law.

## White-sequence consequence

Use the notation of the [white domain-transfer analysis](../../../../../critical-3d-ising-conformal-limit/work/white-tangent-domain-transfer.md#vanishing-image-loss-along-a-white-tangent):

\[
\chi_N=\sum_{|z|_\infty\le N}G(z),\qquad
b_N=(N^3\chi_N)^{-1/2},\qquad
M_N=b_N\sum_x f(x/N)\sigma_x,
\tag{19}
\]

where \(f\ge0\) is bounded, compactly supported strictly inside a fixed cube. Choose \(r_N\) proportional to \(N\) so that the support stays a fixed positive macroscopic distance from each face. Along a hypothetical white covariance tangent, the established uniform separated-point estimate is

\[
\frac{N^3}{\chi_N}
\sup_{cN\le|z|\le CN}G(z)\longrightarrow0
\tag{20}
\]

for fixed \(0<c<C<\infty\). Every target point and reflected target point appearing on the right of (18) have a separation in such an annulus. Since there are \(O(N^6)\) pairs and \(b_N^2=(N^3\chi_N)^{-1}\), each reflected covariance is bounded by a constant times the quantity in (20). Consequently

\[
\boxed{
\operatorname{Var}_\mu\bigl(
\mathbb E_\mu[M_N\mid\sigma_{\Lambda_{r_N}^c}]\bigr)
\longrightarrow0.
}
\tag{21}
\]

The order of limits is first the common-torus exhaustion at fixed \(N\), then the white-tangent sequence \(N\to\infty\).

Now let \(f_1,\ldots,f_k\) be fixed real smooth compactly supported tests whose supports stay a positive distance inside that cube, and set

\[
V_N=(X_N(f_1),\ldots,X_N(f_k)),\quad
V=(W(f_1),\ldots,W(f_k)),\quad
\mathcal E_N=\sigma(\sigma_x:x\notin\Lambda_{r_N}).
\]

For any bounded coordinatewise Lipschitz \(F\), the envelope in (18a) has the fixed bounded compactly supported weight \(\sum_i a_i|f_i|\). Applying (21) and (18b), then using unconditional white convergence, gives

\[
\boxed{
\mathbb E_\mu[F(V_N)\mid\mathcal E_N]
\longrightarrow\mathbb E F(V)
\quad\text{in }L^2(\mu).
}
\tag{22}
\]

A countable bounded-Lipschitz determining family and unconditional tightness imply that the conditional law of \(V_N\) given \(\mathcal E_N\) converges weakly in probability to the deterministic law of \(V\). Conditional tightness follows in probability from the unconditional tail bound by Markov's inequality.

There is also conditional moment convergence. The uniform moments of all orders supplied by the [normalized compactness argument](../../../../../critical-3d-ising-conformal-limit/work/compactness-route.md) and the [white tangent criterion](../../../../../critical-3d-ising-conformal-limit/work/contact-white-noise-criterion.md) allow every fixed polynomial \(P\) to be approximated by bounded Lipschitz truncations, uniformly in any fixed finite \(L^p\). Conditional expectation is an \(L^p\) contraction for \(p\ge1\). The bounded approximation in (22) converges in every finite \(L^p\), using boundedness for \(p>2\). The truncation errors tend to zero by a higher moment, so

\[
\boxed{
\left\|\mathbb E_\mu[P(V_N)\mid\mathcal E_N]-\mathbb E P(V)\right\|_{L^p(\mu)}
\longrightarrow0,\qquad 1\le p<\infty.
}
\tag{23}
\]

In particular, for any uniformly bounded sequence of \(\mathcal E_N\)-measurable random variables \(Y_N\), either a bounded Lipschitz \(F\) or a polynomial \(F=P\) satisfies

\[
\mathbb E_\mu[F(V_N)Y_N]-\mathbb EF(V)\,\mathbb E_\mu Y_N
\longrightarrow0.
\tag{24}
\]

These conclusions supply the previously missing joining of the six faces for compact bulk tests separated from the boundary. They do not control a supremum over imposed boundary conditions or the absolute sharpness functional, whose numerical value would have to be below one for a contraction. Exclusion of a white endpoint and the full conformal-limit problem remain separate tasks.

## Review

Three independent readers passed the complete written derivation through (21), including the coefficientwise partition comparison, the sourced component identities and zero-covariance case, the common-torus construction, finite-spin passage to the critical free state, and order of limits. Two independent readers then passed the full updated note, including the explicit normalization, weighted quadratic refinement, nonlinear envelope, conditional weak convergence, conditional polynomial moments in every finite \(L^p\), and decorrelation from uniformly bounded exterior observables.

The [exact rational checker](../../../../../critical-3d-ising-conformal-limit/work/current-hit-prediction-check.py) passes 690 current-prediction checks on four finite graphs and 10 reflected-pair checks on four mirrored graphs. The latter include a pair connected only through the boundary, with \(g_0=0<g\), and mixed-sign boundary fields. These finite checks verify representative algebra and normalization; the argument above supplies the general proof.
