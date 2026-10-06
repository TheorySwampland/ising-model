# Compensated source dipole

Written 2026-10-06. A finite ferromagnetic perturbation on a three-vertex triangle gives an exact displacement identity for an Ising insertion. Opposite changes of its two incident bonds produce an unwanted even contact term. Adding an explicit positive coupling between their outer endpoints cancels that term algebraically. The resulting normalized density is a positive linear energy dipole, and an inserted spin converts it exactly into a difference of two neighboring source locations.

For several macroscopically separated insertions, the same construction has normalization \(1+O(a^{2p})\) under the covariance upper bound \(G(x)\le C(1+|x|)^{-p}\). With the inherited uniform first-difference convergence on coordinate-generic compact sets, its normalized moment response converges to the geometric displacement derivative. This controls the finite contact term left open for the uncompensated two-bond perturbation in [the source-bond note](../../critical-3d-ising-conformal-limit/work/source-bond-defect.md). It does not prove that a special-conformal response vanishes.

## Finite identity

Start with a finite free nearest-neighbor graph containing three distinct vertices

\[
u=x+e_\mu,\qquad v=x-e_\mu,
\]

whose two incident bonds have coupling \(\beta>0\). There is no original \(\{u,v\}\) edge. For \(|\delta|\le\beta\), set

\[
t=\tanh\delta,\qquad
\kappa=\operatorname{arctanh}(t^2),\qquad
s=\frac{t}{1+t^2}=\frac12\tanh(2\delta).
\tag{1}
\]

Change the couplings on \(\{x,u\},\{x,v\}\) to \(\beta+\delta,\beta-\delta\), respectively, and add the chord \(\{u,v\}\) with coupling \(\kappa\ge0\). All resulting couplings are ferromagnetic. The added chord is an auxiliary interaction of length two, so this perturbed graph is not being identified with the original nearest-neighbor model.

For \(X=\sigma_x\sigma_u\), \(Y=\sigma_x\sigma_v\), one has \(XY=\sigma_u\sigma_v\) and \(X^2=Y^2=1\). Direct multiplication gives

\[
\begin{aligned}
&(1+tX)(1-tY)(1+t^2XY)\\
&\hspace{2em}=(1-t^4)+(t-t^3)(X-Y)
=(1-t^4)\,[1+s(X-Y)].
\end{aligned}
\tag{2}
\]

The product of the three hyperbolic-cosine factors in the Boltzmann reweighting is independent of the spins and cancels from normalization. Consequently, writing

\[
D=\sigma_x(\sigma_u-\sigma_v),\qquad R=1+sD,
\]

the perturbed measure satisfies exactly

\[
\boxed{\quad
\frac{d\mu^\delta}{d\mu}=\frac{R}{\langle R\rangle},\qquad
\langle R\rangle=1+s(G_{xu}-G_{xv}).
\quad}
\tag{3}
\]

There is no omitted quadratic spin product in (3). Moreover,

\[
R\ge1-2|s|=1-|\tanh(2\delta)|>0.
\tag{4}
\]

Formula (3) retains its finite-box denominator. Only after free-box exhaustion in the homogeneous critical state on \(\mathbb Z^3\) does reflection symmetry give \(G_{xu}=G_{xv}\), and hence \(\langle R\rangle=1\).

For any source set \(A\) containing \(x\) but neither \(u\) nor \(v\), let \(A^u\), \(A^v\) replace \(x\) by the indicated vertex. The elementary identity \(\sigma_A\sigma_x\sigma_u=\sigma_{A^u}\) now proves

\[
\boxed{\quad
 g_A^\delta
 =\frac{g_A+s(g_{A^u}-g_{A^v})}
 {1+s(G_{xu}-G_{xv})}.
\quad}
\tag{5}
\]

Thus in the infinite homogeneous state the numerator in (5) is already the normalized correlation. The coefficients of the two shifted correlations need not be positive; positivity is instead the exact density bound (4).

Without the compensating chord, the density numerator would be

\[
1+t\sigma_x(\sigma_u-\sigma_v)-t^2\sigma_u\sigma_v,
\]

and inserting \(\sigma_A\) would leave the three-spin cluster at \(x,u,v\). Equation (2) removes that term before any scaling limit or composite-operator identification. Thermal response has been retained through an explicit coupling rather than discarded.

## Multiple insertion

Let \(A=\{x_1,\ldots,x_n\}\), with the three-vertex stars

\[
K_i=\{x_i,x_i+e_{\mu_i},x_i-e_{\mu_i}\}
\]

pairwise disjoint, and with no other labelled source in a star. Apply the preceding triangle perturbation independently at each star, with parameters \(\delta_i\in[-\beta,\beta]\) and \(s_i=\tfrac12\tanh(2\delta_i)\). The changed edge sets are disjoint. In the original measure put

\[
D_i=\sigma_{x_i}(\sigma_{x_i+e_{\mu_i}}-\sigma_{x_i-e_{\mu_i}}),
\qquad
R_A=\prod_{i=1}^n(1+s_iD_i),
\qquad
\mathcal Z_A=\langle R_A\rangle>0.
\tag{6}
\]

For a function of the source tuple define the unnormalized central difference

\[
\nabla_i^{\mathrm{lat}}F
=F(x_1,\ldots,x_i+e_{\mu_i},\ldots,x_n)
-F(x_1,\ldots,x_i-e_{\mu_i},\ldots,x_n).
\]

The disjoint-star assumption ensures that every subset of source replacements is unambiguous. Expanding the product in (6), with the original source spins cancelling at precisely the chosen stars, proves the exact formula

\[
\boxed{\quad
 g_A^{\boldsymbol\delta}
 =\mathcal Z_A^{-1}
 \prod_{i=1}^n(1+s_i\nabla_i^{\mathrm{lat}})g_A.
\quad}
\tag{7}
\]

This formula first holds in every sufficiently large finite free box, with its own \(\mathcal Z_A\). At fixed mesh and fixed source tuple, free-box exhaustion passes (3), (6), and (7) to finite local reweightings of the prescribed critical free state. There is no thermodynamic limit at a fixed physical outer boundary.

## Normalization estimate

Assume that the critical covariance satisfies

\[
G(x)\le C(1+|x|_\infty)^{-p},\qquad p>0.
\tag{8}
\]

Let the physical points \(z_i=ax_i\) lie in a fixed compact subset of the configuration space of distinct points. Thus all interstar distances are at least \(c/a\) for small \(a\). The parameters \(\delta_i\) stay in \([-\beta_c,\beta_c]\), and \(n\) is fixed. Then

\[
\boxed{\qquad \mathcal Z_A=1+O(a^{2p}).\qquad}
\tag{9}
\]

Here and below constants can depend on the separated compact set and on \(n\).

To prove (9), every one-star expectation \(\langle D_i\rangle\) is zero by reflection symmetry of the unperturbed homogeneous state. For a subset \(I\) of size at least two, choose \(i\in I\) and write

\[
\left\langle\prod_{j\in I}D_j\right\rangle
=\operatorname{Cov}\left(D_i,\prod_{j\in I\setminus\{i\}}D_j\right).
\tag{10}
\]

Expand both factors as finite sums of even spin monomials. For disjoint even sets \(B,C\), the native switching bound is

\[
0\le\operatorname{Cov}(\sigma_B,\sigma_C)
\le\sum_{b\in B,c\in C}
G_{bc}\,g_{(B\setminus\{b\})\cup(C\setminus\{c\})}.
\tag{11}
\]

This is equation (8) of [the local-vector note](../../critical-3d-ising-conformal-limit/work/local-vector-contact.md), derived there by switching and a union bound. In each term of (10), \(B\) is a two-vertex subset of \(K_i\), whereas \(C\) consists of two vertices in every other selected star. The first factor \(G_{bc}\) is \(O(a^p)\). The remaining one vertex in \(B\setminus\{b\}\) must be paired to a vertex of \(C\setminus\{c\}\) in every term of the ordinary pairing upper bound. This supplies a second \(O(a^p)\) factor. All other pair factors are at most one. The finite number of expansion and pairing terms gives

\[
\left|\left\langle\prod_{j\in I}D_j\right\rangle\right|
\le C_Ia^{2p}.
\tag{12}
\]

Expanding \(\mathcal Z_A\), removing the vanishing singleton terms, and summing (12) proves (9). No sign is assigned to a product of dipoles. In particular the estimate does not rely on a covariance inequality for arbitrary signed observables. The only sign-sensitive step uses the spin-monomial bound (11), followed by a finite triangle inequality.

The normalizer error is \(o(a)\) whenever \(p>1/2\). The strict exponent range currently relevant to the original non-Gaussian target is \(1<p<3/2\), which satisfies this weaker threshold.

## First-order limit

Retain the full field-law and all-moment limit with Riesz covariance used in [the source-transport note](../../critical-3d-ising-conformal-limit/work/current-source-transport.md#weak-conformal-limit):

\[
\Phi_a(f)=c a^{3-\Delta}\sum_x\sigma_xf(ax),\qquad
p=2\Delta,\qquad
S_{n,a}(z)=c^n a^{-n\Delta}g_A\longrightarrow S_n(z).
\tag{13}
\]

Use its actual first-difference theorem, equations (21a)–(21f), on a coordinate-generic compact set: all insertion projections in each coordinate remain distinct. On such a compact set, forward, backward, and central differences converge uniformly to the corresponding derivative of the smooth separated moment density. In particular,

\[
\frac{\nabla_i^{\mathrm{lat}}S_{n,a}}{2a}
\longrightarrow\partial_{i\mu_i}S_n
\quad\text{locally uniformly}.
\tag{14}
\]

Ordinary uniform convergence in (13) would not imply (14). The inherited theorem proves (14) by one-cut spectral interpolation and signed matrix-measure control; those are retained inputs here.

Define \(S_{n,a}^{\boldsymbol\delta}=c^na^{-n\Delta}g_A^{\boldsymbol\delta}\) with the same normalization as the unperturbed moment. Then

\[
\boxed{\quad
\frac{S_{n,a}^{\boldsymbol\delta}-S_{n,a}}a
\longrightarrow
\sum_{i=1}^n\tanh(2\delta_i)\,
\partial_{i\mu_i}S_n
\quad}
\tag{15}
\]

locally uniformly on coordinate-generic compact sets. The formula permits zero parameters, so any subset of insertions may be perturbed. Convergence is uniform over all \(\delta_i\in[-\beta_c,\beta_c]\).

For completeness, only first-difference convergence is needed to remove the multiple-shift terms in (7). If \(|I|\ge2\), choose distinct \(i,j\in I\). On a slightly enlarged coordinate-generic compact neighborhood write

\[
\nabla_i^{\mathrm{lat}}S_{n,a}
=2a(\partial_{i\mu_i}S_n+\varepsilon_{i,a}),
\qquad \|\varepsilon_{i,a}\|_\infty\longrightarrow0.
\]

Applying \(\nabla_j^{\mathrm{lat}}\) gives \(o(a)\): the error is at most \(4a\|\varepsilon_{i,a}\|_\infty\), while uniform continuity of the limiting derivative makes its two shifted values differ by \(o(1)\). Every further unnormalized difference multiplies the supremum bound by at most two. Thus

\[
\prod_{i\in I}\nabla_i^{\mathrm{lat}}S_{n,a}=o(a)
\qquad(|I|\ge2),
\tag{16}
\]

uniformly on the compact set. Expand (7), use (14) and (16), and use \(\mathcal Z_A^{-1}=1+O(a^{2p})\). Local boundedness of \(S_{n,a}\) makes the contribution of the normalizer after division by \(a\) equal to \(O(a^{2p-1})\). This proves (15) for \(p>1/2\); the inherited scaling setup here in particular has \(\Delta>1/2\).

For one perturbed insertion \(\mathcal Z_A=1\) exactly, so its version of (15) needs no use of (8) or of the normalization threshold. The general first-difference input remains necessary. No derivative rate, mixed second-derivative theorem, or asymptotic identification of a three-spin local composite is being assumed.

There is a weak version across coordinate projection ties. For fixed \(\delta_i\) and any \(F\in C_c^\infty(\operatorname{Conf}_n(\mathbb R^3))\),

\[
\boxed{\quad
\lim_{a\downarrow0}a^{3n}\sum_{z\in(a\mathbb Z^3)^n}
F(z)\frac{S_{n,a}^{\boldsymbol\delta}(z)-S_{n,a}(z)}a
=\left\langle
\sum_i\tanh(2\delta_i)\partial_{i\mu_i}S_n,F
\right\rangle.
\quad}
\tag{16a}
\]

The sum only uses the separated support of \(F\). To prove this statement, remove the normalizer using the uniform error \(O(a^{2p-1})\). Transfer every source difference in the expansion of (7) to \(F\) by exact lattice summation by parts. Each difference is antisymmetric under this transfer. A term with \(k\ge2\) differences of the smooth test is uniformly \(O(a^k)\), so after division by \(a\) its normalized sum against the locally bounded \(S_{n,a}\) vanishes. The first-difference terms converge to the distributional derivatives on the right of (16a), by local value convergence and Riemann summation. Thus this weak conclusion needs the inherited separated value convergence, but does not need (14). No pointwise derivative assertion at a projection tie is inferred.

## Spatial flux

There is also an exact connection to thermal response. Put \(E_{x,\mu}=\sigma_x\sigma_{x+e_\mu}\), so \(D_{x,\mu}=E_{x,\mu}-E_{x-e_\mu,\mu}\). For any finitely supported lattice coefficients \(b_{x,\mu}\),

\[
\boxed{\quad
\sum_{x,\mu}b_{x,\mu}D_{x,\mu}
=-\sum_{x,\mu}(b_{x+e_\mu,\mu}-b_{x,\mu})
(E_{x,\mu}-\langle E_{x,\mu}\rangle).
\quad}
\tag{17}
\]

The centered form uses translation invariance and telescoping of the coefficient difference. Both sums are finite, and the identity is discrete summation by parts.

In fact (17) is the score of an actual finite ferromagnetic coupling curve. At every selected center apply a triangle perturbation with \(\delta_{x,\mu}(\varepsilon)=\varepsilon b_{x,\mu}\). Overlap of triangles causes no difficulty for multiplication of their Boltzmann factors. The resulting original-edge coupling and added chord coupling are

\[
J_{\{x,x+e_\mu\}}(\varepsilon)
=\beta_c+\varepsilon(b_{x,\mu}-b_{x+e_\mu,\mu}),
\qquad
J_{\{x-e_\mu,x+e_\mu\}}(\varepsilon)
=\operatorname{arctanh}\!\left(\tanh^2(\varepsilon b_{x,\mu})\right).
\tag{18}
\]

For sufficiently small positive or negative \(\varepsilon\), every original-edge coupling remains nonnegative and every chord coupling is nonnegative. The chord derivative at zero vanishes. Differentiating the normalized finite reweighting gives, for every spin observable \(F\),

\[
\left.\frac{d}{d\varepsilon}\langle F\rangle_\varepsilon\right|_{0}
=\operatorname{Cov}\!\left(F,\sum_{x,\mu}b_{x,\mu}D_{x,\mu}\right)
=-\sum_{x,\mu}(b_{x+e_\mu,\mu}-b_{x,\mu})
\operatorname{Cov}(F,E_{x,\mu}).
\tag{19}
\]

Take \(b_{x,\mu}=v_\mu(ax)\) with a smooth compact cutoff. On an edge whose endpoints lie in a region where \(v\) is an uncut special-conformal generator \(v_q(z)=2(q\cdot z)z-|z|^2q\), its coefficient is exactly

\[
v_{q,\mu}(a(x+e_\mu))-v_{q,\mu}(ax)
=2a\,q\cdot a\left(x+\tfrac12e_\mu\right).
\tag{20}
\]

Thus the interior flux is a position-weighted response to the sum of directional bond energies. Formula (20) has no Taylor remainder. The corresponding interior difference is zero for translations and rotations, and is \(a\) for the unit dilation. The cutoff region still contributes to (17)–(19); none of its terms is being dropped.

The source-displacement term appears within (19) by selecting the centers \(x\in A\): at such a center \(\langle\sigma_A D_{x,\mu}\rangle=g_{A^{x+e_\mu}}-g_{A^{x-e_\mu}}\). All other centers remain in the same exact formula. The fixed-number-of-stars bound (9) does not control their macroscopic sum. For example, the inherited remote-bond estimate bounds an individual normalized response \(c^n a^{-n\Delta}\operatorname{Cov}(\sigma_A,E_{x,\mu})\) by \(O(a^p)\) on a fixed region separated from the sources. There are \(O(a^{-3})\) such edges and the smooth flux coefficient is \(O(a)\), giving only \(O(a^{p-2})\) by absolute summation, which does not vanish in the relevant range. Neither this estimate nor (9) supplies the signed thermal cancellation needed for a Ward identity.

## Ward scope

A single compensated source dipole implements the derivative of the full moment, with no extra zeroth-order source amplitude. Finite sums of the responses in (15) therefore represent

\[
\mathcal V_v S_n=\sum_{i,\mu}v_\mu(z_i)\partial_{i\mu}S_n
\]

for any fixed smooth vector field, by linearity and a fixed nonzero choice of \(\delta\). The pointwise assertion holds on a coordinate-generic source region; equation (16a), with the smooth vector-field coefficient absorbed into the test, gives its weak form on every separated source region. This is a linear combination of exact responses to local ferromagnetic triangle perturbations. It is not a claim that all those responses come from one nearest-neighbor Ising Gibbs measure.

For a special-conformal vector field, the scalar primary Ward operator additionally contains

\[
L_v S_n=\mathcal V_v S_n+
\frac{\Delta}{3}\sum_i(\operatorname{div}v)(z_i)S_n.
\tag{21}
\]

Neither term in (21) has been shown to cancel the other. The defect locations depend on the insertion tuple; the construction does not give a single transformation of the limiting field law. Its useful new content is the exact removal of the finite two-bond contact term, the normalized full-moment displacement formula, and the uniform multi-insertion normalization estimate. It does not construct a stress tensor, prove critical normalization, or establish special-conformal invariance.

## Check

The general identity (2) and positivity (4) have the displayed algebraic proofs. An exact rational enumeration additionally checked all eight assignments of the three spins at each of \(t=1/3,2/5,-2/5,4/5\); all 32 identity and positivity checks passed. This checks the new finite formula, rather than rerunning the inherited Ward scripts.

The [independent complete review](compensated-dipole-review.md) passed equations (1)–(21), including the weak statement (16a), after directly reading the three inherited dependency arguments at their cited equation ranges. The research lead also read and passed the complete main note and the weak extension. Checks retained the finite-box denominator, added-chord scope, two-cross-pair normalization estimate, pointwise versus weak derivative distinction, overlapping-star small-amplitude condition, and the uncontrolled macroscopic thermal response. The inherited dependency files were verified unchanged from predecessor commit `5318328d10ccb2f469af4134f4d691abe71783bb`; the review records the precise provenance and verification boundary.
