# Energy independence under Gaussian spin convergence

Written 2026-09-29. The [current Hölder transfer](current-holder-transfer.md) has a further consequence: if the critical spin fields converge to a Gaussian field, every joint subsequential limit of appropriately normalized microscopic bond-energy fields is independent of that spin field. The proof uses actual local Gibbs tilts and uniform one-sided exponential integrability. It does not identify an energy limit as a Wick square, prove that an energy limit vanishes, or assert convergence of its second moments.

The exact nearest-neighbor free-state model in [the problem](../input/problem.md) is retained. Old cumulant monotonicity assertions are not used.

## Setting

Assume the critical upper bound

\[
G_c(x)\leq C(1+|x|)^{-p},\qquad1\leq p\leq3/2,
\tag{1}
\]

and put

\[
A_p(N)=
\begin{cases}
N^{3-p},&p<3/2,\\
N^{3/2}\sqrt{\log(2+N)},&p=3/2.
\end{cases}
\tag{2}
\]

The case \(p=1\) is supplied by the infrared bound; larger \(p\) is an additional hypothesis. Let

\[
X_N(f)=b_N\sum_xf(x/N)\sigma_x,\qquad b_N>0.
\tag{3}
\]

Suppose \(X_N\) converges in law in strong \(\mathcal S'(\mathbb R^3)\), with all mixed Schwartz moments, to a centered Gaussian field \(\Phi\). The same argument applies along a subsequence with these properties. The normalization \(b_N\) is fixed across all spin tests; no relation between \(b_N\) and (2) is imposed.

For each positive coordinate direction \(i\in\{1,2,3\}\), define the centered bond field

\[
\mathcal E_{N,i}(h)=
\frac1{A_p(N)}
\sum_{x\in\mathbb Z^3}
h\!\left(\frac{x+e_i/2}{N}\right)
\bigl[\sigma_x\sigma_{x+e_i}-G_c(e_i)\bigr].
\tag{4}
\]

Bond centers make the action of the cubic symmetry on the three labels exact. The sum is absolutely convergent for every Schwartz \(h\), at each fixed \(N\).

Then the joint family

\[
\bigl(X_N,\mathcal E_{N,1},\mathcal E_{N,2},\mathcal E_{N,3}\bigr)
\tag{5}
\]

is tight in the product of four strong Schwartz duals. Every subsequential limit

\[
\bigl(\Phi,\mathcal E_1,\mathcal E_2,\mathcal E_3\bigr)
\tag{6}
\]

has \(\Phi\) independent of the complete vector \((\mathcal E_1,\mathcal E_2,\mathcal E_3)\).

There is also a finite-vector formulation which does not require discussing energy fields as random distributions. For any finite collection of compact smooth directional profiles \(\mathbf h^j=(h^j_1,h^j_2,h^j_3)\), every joint limit of

\[
\left(X_N,H_{N,1},\ldots,H_{N,m}\right),\qquad
H_{N,j}=\sum_{i=1}^3\mathcal E_{N,i}(h_i^j),
\tag{7}
\]

factors as the Gaussian spin law times the energy-vector law.

## Energy tightness

For nearest-neighbor bonds \(e=\{a,b\}\), \(d=\{c,d'\}\), GKS and the four-point bound give

\[
0\leq\operatorname{Cov}_c(\sigma_e,\sigma_d)
\leq G_c(a,c)G_c(b,d')+G_c(a,d')G_c(b,c).
\tag{8}
\]

The same upper bound holds under any weaker ferromagnetic couplings, with the critical correlations on the right. In the stationary critical state, (1) therefore gives

\[
0\leq
\operatorname{Cov}_c
(\sigma_x\sigma_{x+e_i},\sigma_y\sigma_{y+e_j})
\leq C(1+|x-y|)^{-2p}.
\tag{9}
\]

Neighboring or coincident endpoints are absorbed into the constant.

For a lattice cube of side comparable with \(N\), the variance of its centered bond sum is at most

\[
C N^3\sum_{|z|\leq CN}(1+|z|)^{-2p}
\leq C A_p(N)^2.
\tag{10}
\]

Partition the lattice into such cubes, indexed by \(k\in\mathbb Z^3\). Each block sum normalized by \(A_p(N)\) has uniformly bounded variance, and every pair of block sums has covariance bounded in absolute value by the same constant, by Cauchy–Schwarz. For \(m>3\), the maximum of \(|h|\) on block \(k\), including the bond-center displacement, is at most

\[
C_m p_m(h)(1+|k|)^{-m},\qquad
p_m(h)=\sup_z(1+|z|)^m|h(z)|.
\]

Positivity in (9), followed by summing these maxima, yields

\[
\sup_N\mathbb E_c|\mathcal E_{N,i}(h)|^2
\leq C_m p_m(h)^2.
\tag{11}
\]

This proof also handles signed \(h\): take absolute values of its coefficients before comparing the nonnegative covariance sums.

The characteristic functionals are consequently equicontinuous on the Schwartz space. The strong-dual tightness criterion already checked in the [compactness note](compactness-route.md#one-test-compactness-criterion), applied to a finite direct sum of Schwartz spaces, gives the asserted joint tightness. Its primary input is [Biermé–Durieu–Wang, Lemma 5.2 and Theorem 5.1](https://idpoisson.fr/bierme/Recherche/Publications/LevyTheorem.pdf). The spin component is tight by hypothesis. This step does not assume that an energy covariance has a limit.

## Positive energy tilt

First take all the directional profiles \(h_i^j\) in (7) to be nonnegative. Their supports lie in one fixed compact region. For each edge \(e=\{x,x+e_i\}\), write

\[
q_{N,e}^j=
A_p(N)^{-1}h_i^j\!\left(\frac{x+e_i/2}{N}\right),
\qquad
H_{N,j}=\sum_e q_{N,e}^j(\sigma_e-G_c(e)).
\tag{12}
\]

For \(\mathbf t=(t_1,\ldots,t_m)\in[0,\infty)^m\), put

\[
Q_{N,e}(\mathbf t)=\sum_jt_jq_{N,e}^j,\qquad
M_N(\mathbf t)=
\mathbb E_c\exp\!\left(-\sum_jt_jH_{N,j}\right).
\tag{13}
\]

For every fixed \(\mathbf t\), all couplings

\[
K_{N,\mathbf t}(e)=\beta_c-Q_{N,e}(\mathbf t)
\tag{14}
\]

are positive once \(N\) is large. Only finitely many edges change for each fixed \(N\). The centered constants in (12) cancel when the tilt is normalized, so its exact spin Radon–Nikodym derivative is

\[
\frac{d\mu_{K_{N,\mathbf t}}^{\mathrm f}}
{d\mu_{\beta_c}^{\mathrm f}}
=\frac{\exp(-\sum_jt_jH_{N,j})}{M_N(\mathbf t)}.
\tag{15}
\]

This identity is obtained first in a finite free box containing the changed edges and then by free-box exhaustion. It uses a bounded local spin tilt at fixed \(N\), not an infinite partition function.

### Exponential integrability

Let

\[
\Lambda_N(s;\mathbf t)=
\log\mathbb E_c\exp\!\left(-s\sum_jt_jH_{N,j}\right),
\qquad 0\leq s\leq1.
\]

Centering at the critical expectation gives \(\Lambda_N(0;\mathbf t)=\partial_s\Lambda_N(0;\mathbf t)=0\). Differentiating the finite local tilt gives exactly

\[
\partial_s^2\Lambda_N(s;\mathbf t)
=\operatorname{Var}_{K_{N,s\mathbf t}}
\left(\sum_e Q_{N,e}(\mathbf t)\sigma_e\right).
\tag{16}
\]

There is no current occupation term here: the spin couplings vary linearly with \(s\). Equation (8), the fixed compact support, and the normalization (2) imply

\[
0\leq\partial_s^2\Lambda_N(s;\mathbf t)
\leq C_{\mathbf h}\|\mathbf t\|_1^2.
\tag{17}
\]

Thus, for each fixed \(\mathbf t\geq0\) and all sufficiently large \(N\),

\[
1\leq M_N(\mathbf t)
\leq \exp\!\left(C_{\mathbf h}\|\mathbf t\|_1^2/2\right).
\tag{18}
\]

The lower bound is Jensen's inequality. Applying (18) also to \(2\mathbf t\) proves uniform integrability of \(\exp(-\sum_jt_jH_{N,j})\). The endpoint factor \(1/\sqrt{\log(2+N)}\) in (2) is required for (17) at \(p=3/2\); the argument gives no uniform bound for the unmodified endpoint energy normalization.

### Spin law under the tilt

Choose a fixed box \(\Lambda_{RN}\) containing all changed edges. Since

\[
0\leq Q_{N,e}(\mathbf t)\leq C_{\mathbf h,\mathbf t}/A_p(N),
\tag{19}
\]

the state (14) lies between the critical state and the state obtained by weakening every edge inside \(\Lambda_{RN}\) by \(C_{\mathbf h,\mathbf t}/A_p(N)\). The bounded-window [Gaussian field transfer](current-holder-transfer.md#gaussian-field-transfer) applies to this uniform weakening. Replacing the fixed box factor \(4\) there by \(R\) changes only its constants: the number of changed edges and the critical bubble sum have the same orders.

For every nonnegative compact spin envelope, GKS bounds its variance deficit under (14) by the deficit under that uniform weakening, which tends to zero. The FK envelope coupling and the common Schwartz moment bound therefore give

\[
X_N\text{ under }\mu_{K_{N,\mathbf t}}^{\mathrm f}
\ \Longrightarrow\ \Phi
\quad\text{in strong }\mathcal S',
\tag{20}
\]

with the same mixed Schwartz moment limits. The conclusion holds for every fixed \(\mathbf t\geq0\). It does not claim uniformity when \(\mathbf t\) grows with \(N\).

## Factorization of a joint limit

Take any joint convergent subsequence

\[
(X_N,H_{N,1},\ldots,H_{N,m})
\ \Longrightarrow\ (\Phi,H_1,\ldots,H_m).
\tag{21}
\]

For bounded continuous \(F\) on strong \(\mathcal S'\), the exact tilt identity gives

\[
\mathbb E_c
\left[F(X_N)e^{-\mathbf t\cdot H_N}\right]
=M_N(\mathbf t)\,
\mathbb E_{K_{N,\mathbf t}}F(X_N).
\tag{22}
\]

The uniform integrability from (18), together with (21), passes both exponential expectations to the limit. Equation (20) passes the other factor. Therefore

\[
\boxed{
\mathbb E\left[F(\Phi)e^{-\mathbf t\cdot H}\right]
=\mathbb EF(\Phi)\,
\mathbb E e^{-\mathbf t\cdot H},
\qquad \mathbf t\in[0,\infty)^m.
}
\tag{23}
\]

The vector \(H\) is real-valued, so this is a bilateral Laplace transform evaluated on the positive parameter cone, not a transform of a measure assumed supported on a half-line.

To justify uniqueness, fix \(\mathbf t_0\) in the interior of that cone. For any bounded continuous \(F\), let

\[
\nu_F(B)=
\mathbb E\bigl[(F(\Phi)-\mathbb EF(\Phi))\mathbf1_{\{H\in B\}}\bigr].
\]

The finite signed measure \(e^{-\mathbf t_0\cdot h}\nu_F(dh)\) has a moment-generating function in a neighborhood of zero, by (18) and its limiting version. Equation (23) makes that transform identically zero there. Uniqueness of the moment-generating function, or its holomorphic continuation to characteristic functions, implies \(\nu_F=0\). Bounded continuous functions determine the spin law, so \(H\) and \(\Phi\) are independent.

## Signed profile and field statement

A real compact smooth profile admits a smooth nonnegative decomposition. Choose \(g\in C_c^\infty\) with \(g\geq|h|\) and write

\[
h=\frac{g+h}{2}-\frac{g-h}{2}.
\tag{24}
\]

For any finite collection of signed directional profiles, include both nonnegative parts in the joint energy vector. The preceding proof makes this enlarged vector independent of \(\Phi\), hence also its signed linear image. If one starts with convergence only of the signed vector, use tightness to extract a further subsequence for the nonnegative parts; the given signed limit is unchanged. This proves the finite-vector assertion (7).

For a joint energy-field limit in (6), all these evaluations already converge by continuity. Independence of every finite family of compact smooth energy tests from the spin field follows from (23)–(24). A countable dense collection of compact smooth tests determines a tempered distribution and its Borel law. Thus the entire energy-field vector is independent of \(\Phi\). Schwartz evaluations follow either by distributional continuity and cutoff approximation or directly from the common covariance bound (11).

The bound (11) ensures uniform integrability of each first energy moment, so all limiting energy evaluations are centered. It does not by itself ensure uniform integrability of their squares.

## Consequence and limitation

For \(1<p<3/2\), the [microscopic bond isotropization theorem](higher-mirror-route.md#conditional-isotropization-of-the-microscopic-bond) also gives

\[
\mathcal E_{N,i}(h)-\mathcal E_{N,j}(h)\longrightarrow0
\quad\text{in }L^2
\tag{25}
\]

under (1). Thus a joint limit has one common scalar energy field, independent of the Gaussian spin field. The endpoint isotropization statement is not imported: the earlier no-contact proof required \(2p<3\).

Independence is stronger than the second-chaos orthogonality previously obtained from the [weighted thermal response](thermal-response-route.md#critical-energy-consequence), but it does not force this scalar energy field to vanish. As a consistency example for the resulting continuum relations, a Gaussian Riesz spin field with covariance \(|x-y|^{-p}\) can be paired with an independent centered Gaussian scalar field with covariance \(c|x-y|^{-2p}\), for \(1\leq p<3/2\) and \(c>0\). The Gamma-integral representation in the [non-Gaussian note](non-gaussian-route.md#gaussian-countercheck) applies to every power \(|x|^{-q}\) with \(1<q<3\), so it covers the energy covariance as well; the spin case \(p=1\) is the massless free covariance. The energy covariance satisfies the same Wick upper order, and all mixed connected spin-energy moments vanish. This is not a construction from the fixed Ising model.

An additional proof that an energy limit is measurable with respect to \(\Phi\) would, together with independence and centering, force that limit to be zero. Microscopic measurability with respect to all lattice spins does not establish that limiting measurability. Even weak convergence of an energy average to zero would not imply vanishing of its variance without uniform integrability of its square. These are separate missing steps in replacing the curvature bound by a smaller quantity.

The [tilt-budget note](current-tilt-budget.md) records another limitation: the microscopic energy has a uniform ultraviolet variance floor, and exact sequential Hölder certificates cannot improve on the direct endpoint certificate. These statements concern the thermal comparison method; they do not prove or disprove Gaussianity of the critical spin field.

## Review

Two independent reviewers and the research lead read and passed the full written argument, including the fixed-support free-state tilt, exponential uniform integrability, nonuniform-profile comparison, endpoint normalization, signed decomposition, bilateral Laplace uniqueness, and strong-dual energy-field tightness. No energy second-moment convergence or Wick-square identification is used.
