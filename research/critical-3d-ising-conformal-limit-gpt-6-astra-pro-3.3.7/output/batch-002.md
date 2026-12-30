# Batch 002: a positive dynamic source law and three transfer boundaries

**Unit:** Ising 3.3.7. **Research date:** 2026-10-08 UTC.  
**Initial main snapshot:** 3af321246c5c24f3961748deda8c5d8b2675df69.  
**Prior published batch:** [82bf8e3](https://github.com/TheorySwampland/ising-model/commit/82bf8e3ae7a60b9241c9a48e1cb4f2cd6264a59f).

The complete target in [input/problem.md](../input/problem.md) remains open. This batch develops an exact positive law on the **original critical Ising state** that represents its standardized fourth deficit. It also resolves three attempted transfers from other mathematical subjects: polynomial stability/Hodge theory, dual gauge topology, and local potential theory. Each has a concrete Ising dictionary, a proof, and an explicit remaining estimate or a counterexample.

The batch's most useful surviving object is a nonlocal positive spin-response weight \(T_f\). It satisfies
\[
3-EY_f^4
=-3\operatorname{Cov}(T_f,Y_f^2)
+2\sum_i a_i^3(Ga)_i,\qquad
ET_f=EY_f^2=1.
\]
The last term vanishes for the growing critical source. A strict negative covariance uniform in the source scale would prove the non-Gaussian fourth-moment witness. **No such uniform estimate is obtained.**

## 1. Route decisions at a glance

| Independent starting connection | Proved result in this batch | Decision |
| --- | --- | --- |
| Stein's zero-bias transform, monotone dynamics and source weighting | Positive original-state law with exact source-pair marginal, chord zero-bias law, fourth-deficit identity, transport criterion and critical time-truncation obstruction | Highest priority continuation: estimate the nonlocal weight |
| Helffer–Sjöstrand potential theory and random conductances | Exact marked-spin derivative operator; a positive-probability critical configuration has negative original killing; finite-volume positive repair and susceptibility normalization | Retain the exact operator; an ordinary local killed-walk transfer requires new control |
| Binary codes, matroid exchange and Lorentzian polynomials | Source-coset polynomial stable/Lorentzian iff forest; homogeneous FK polynomial Lorentzian iff forest for \(q\ge2\) | Direct transfer on these polynomials rejected |
| Gauge defects, annular topology and flat sectors | Exact free-boundary monopole dictionary; all flat multiplicities cancel in spin ratios; explicit curvature nonassociation on the induced cube | Keep the observable dictionary; topology counting and general curvature FKG rejected |

The initial candidates were formed independently, before targeted comparison with other units. The [source ledger](../input/source-002.json) records peer snapshots, exact blobs, reading scopes, and inherited versus newly derived statements. Literature-wide priority is not asserted.

## 2. The positive law retains the original source normalization

The complete proof is [semigroup-stein.md](../work/semigroup-stein.md), with [independent review](../msg/semigroup-stein-review.md).

Let \(\mu\) be a finite zero-field ferromagnetic Ising measure, or the specified nearest-neighbor infinite critical free state. In the latter case take \(a_i\ge0\), \(\sum_i a_i<\infty\). Normalize
\[
Y=\sum_i a_i\sigma_i,\qquad EY^2=1,\qquad
G(i,j)=E[\sigma_i\sigma_j].
\]
The restriction to nonnegative source coefficients is necessary for the positive construction. This is adequate for a possible non-Gaussian witness, while the complete problem still requires all real Schwartz mixed moments.

Use the actual heat-bath generator with rate one per update site:
\[
LF=\sum_i\frac{1-\sigma_im_i}{2}
       [F(\sigma^i)-F(\sigma)],\qquad
m_i=\tanh\!\left(\sum_jJ_{ij}\sigma_j\right).
\]
Let \(P_t=e^{tL}\), and let \(\delta_i\) be the half-difference between the two values of spin \(i\). Ferromagnetic monotone coupling gives \(\delta_iP_t\sigma_j\ge0\). This makes
\[
\mathbb Q_f(d\sigma,i,j,dt)
=\mu(d\sigma)\,
 a_i a_j(1-\sigma_i m_i)\,
 \delta_iP_t\sigma_j\,dt
\]
a nonnegative measure.

Its normalization is exact. Reversibility gives
\[
-\frac d{dt}E[\sigma_iP_t\sigma_j]
=E[(1-m_i^2)\delta_iP_t\sigma_j].
\]
The terminal correlation tends to zero. Conditional averaging of \(1-\sigma_i m_i\) gives \(1-m_i^2\); integration yields
\[
\mathbb Q_f(I=i,J=j)=a_i a_jG(i,j).
\]
Thus its total mass is one. The endpoint marginal agrees with an original random-current source-pair marginal using the same weights. This supplies no comparison of the hidden current records with heat-bath histories.

The configuration marginal is \(T_f\,d\mu\), where
\[
T_f=\sum_i a_i(1-\sigma_i m_i)
       \int_0^\infty\delta_iP_tY\,dt
\ge0,\qquad ET_f=1.
\]
The full-spin factor is essential. Replacing it pointwise by its conditional mean would destroy the selected-flip symmetry used next.

In the infinite critical state the proof constructs the heat-bath semigroup from the increasing sum of conditional-variance forms. The limit domain is dense, the form is closed, and critical Gibbs uniqueness makes its kernel the constants. Its spectral theorem gives \(P_tY\to0\) without a rate. Each nonnegative gradient integral is integrable because
\[
E\!\left[(1-m_i^2)
 \int_0^\infty\delta_iP_tY\,dt\right]=(Ga)_i<\infty
\]
and \(1-m_i^2\ge\operatorname{sech}^2(6\beta_c)>0\). There is no assumption that \(\int_0^\infty P_tY\,dt\) exists in \(L^2\).

The standard closed-form representation and convergence input is also recorded in [source-002](../input/source-002.json): the directly inspected version is Vogt–Voigt, arXiv:1812.03774, Section 1, Theorem 3.1 and the subsequent semigroup convergence. Its hypotheses are satisfied by the bounded nonnegative symmetric finite-update forms. This is a functional-analytic construction, not an assumed critical mixing theorem.

## 3. Fourth moments, zero-bias transport and the missing estimate

Under \(\mathbb Q_f\), uniformly interpolate the selected flip:
\[
Y^\star=(1-U)Y(\widehat\sigma)
          +U Y(\widehat\sigma^I),\qquad U\sim\mathrm{Unif}[0,1].
\]
Detailed balance makes the endpoints exchangeable under the selected-flip law. Integrating the derivative along the segment gives
\[
E[g'(Y^\star)]=E_\mu[Yg(Y)].
\]
This is the classical variance-one zero-bias law. The zero-bias principle is inherited from Goldstein–Reinert; the displayed Ising measure and its finite single-flip correction are proved directly.

Define
\[
B_f=\sum_i a_i^3(Ga)_i
=E_{\mathbb Q_f}[a_I^2]\le\|a\|_\infty^2.
\]
Integrating the square along the chord gives
\[
E(Y^\star)^2=E_\mu[T_fY^2]-\frac23B_f.
\]
Using \(E(Y^\star)^2=EY^4/3\) proves
\[
\boxed{D_f:=3-EY^4=-3\operatorname{Cov}(T_f,Y^2)+2B_f.}
\]

Let \(\nu_f\) be the distribution of \(Y\) under \(T_f\,d\mu\). The same chord supplies
\[
W_2(\nu_f,\mathcal L(Y^\star))^2\le\frac43B_f,\qquad
W_2(\mathcal L_\mu(Y),\nu_f)\ge\frac{(D_f-2B_f)_+}{6}.
\]
For positive variance-one Ising sources with \(\|a\|_\infty\to0\), the actual Lee–Yang product from batch001 gives the equivalence
\[
D_f\to0
\quad\Longleftrightarrow\quad
W_2(\mathcal L_\mu(Y),\nu_f)\to0.
\]
The forward implication uses locally uniform Gaussian convergence of the Lee–Yang mgf when its fourth deficit vanishes, the zero-bias moment formula, and the chord coupling. The reverse implication follows from the displayed bound. This equivalence inherits the Lee–Yang fourth-moment characterization; it does not create a new non-Gaussian estimate.

For a concrete source at every real scale \(N\ge1\), set
\[
w_N(x)=e^{-|x|^2/(2N^2)},\qquad
V_N=E\!\left(\sum_xw_N(x)\sigma_x\right)^2,\qquad
a_{N,x}=w_N(x)/\sqrt{V_N}.
\]
With \(R=\lfloor N\rfloor\) and
\(\chi_R=\sum_{|z|_\infty\le R}G(z)\), direct positive-term restriction in the variance sum gives
\[
V_N\ge cN^3\chi_R,\qquad
\sum_xa_{N,x}^2\le C/\chi_R,\qquad
\|a_N\|_\infty^2\le C/(N^3\chi_R).
\]
Critical susceptibility divergence is an established input. The source theorem of Duminil-Copin–Tassion is stated for the plus state; ADS critical uniqueness identifies it with the prescribed free state. No rate of divergence is assumed.

Consequently
\[
D_N=-3\operatorname{Cov}(T_{f_N},Y_N^2)
       +O((N^3\chi_R)^{-1}).
\]
The precise outstanding estimate is
\[
\boxed{\limsup_{N\to\infty}
       \operatorname{Cov}(T_{f_N},Y_N^2)<0.}
\]
It would give a persistent fourth deficit. Even after that estimate, fixed pure-power normalization and the complete field limit would remain to be proved. The variance normalization used here is not the fixed \(c\,a^{3-\Delta}\) normalization required by the original problem.

## 4. Why bounded-time truncation cannot supply the response

The selected time has the exact survival function
\[
\mathbb Q_f(\mathcal T>t)=E[YP_tY].
\]
The latter is the Laplace transform of the variance spectral measure. Jensen yields
\[
\mathbb Q_f(\mathcal T\le t)
\le1-e^{-t\mathcal E(Y,Y)}
\le t\sum_i a_i^2,\qquad
\mathcal E(Y,Y)=\sum_i a_i^2E(1-m_i^2).
\]
For the critical Gaussian source,
\[
\mathbb Q_{f_N}(\mathcal T\le t_N)
\le C\,t_N/\chi_R\longrightarrow0
\quad\text{whenever }t_N=o(\chi_R).
\]
Equivalently the expected truncated positive weight tends to zero although \(ET_{f_N}=1\). This excludes a bounded-time approximation carrying a nonvanishing share of the exact response measure.

It does not show the required covariance is negative by a fixed amount. Rescaling the generator rescales the auxiliary time but leaves \(T_f\) and the fourth deficit unchanged. The clock is fixed in the proof, but a time-escape statement alone cannot determine the source law. Nor is this heat-bath time a Euclidean coordinate in an OS reconstruction.

## 5. Exact potential theory: the local sign problem and positive repair

The independent [configuration-potential proof](../work/configuration-potential.md), reviewed in [this record](../msg/configuration-potential-review.md), derives an actual discrete version of the derivative mechanism underlying Helffer–Sjöstrand formulas.

A marked state consists of a vertex \(j\) and all spins except \(\sigma_j\). For \(i\ne j\), let
\[
a_{ij}=\tfrac12\bigl[m_i(\sigma_j=+1)-m_i(\sigma_j=-1)\bigr]\ge0.
\]
There is an explicitly specified local operator \(A\) on these states satisfying
\[
\delta L=A\delta,\qquad
A=\mathcal L-k,\qquad
k_j=1-\sum_{i\ne j}a_{ij},
\]
where \(\mathcal L\) is a conservative marked-environment generator. In particular
\[
G(x,y)=\int_0^\infty
 E_\mu[(1-m_x^2)(e^{tA}b_y)(x,\sigma_{\ne x})]\,dt
\]
in every finite volume.

The potential \(k\) can be negative in the actual critical model. An explicit eighteen-spin distance-two shell makes all six neighbor cavity sums equal to one, giving
\[
k_0=1-3\tanh(2\beta_c)\le-\frac2{13}.
\]
The analytic lower bound \(\tanh\beta_c\ge1/5\) suffices for this inequality, and finite energy gives the shell event a positive probability uniform in the surrounding free box. No numerical value of \(\beta_c\) is used. The original derivative semigroup is therefore not a sub-Markov semigroup in these coordinates.

There is a positive finite-volume repair. First solve the scalar Poisson equation, then differentiate:
\[
u=(-L)^{-1}\sum_i\sigma_i,\qquad
h=\delta u,\qquad h\ge1,\qquad Ah=-1.
\]
A Doob similarity by \(h\) gives genuine Markov jumps and killing \(1/h\in(0,1]\). The order of construction proves stability on the full marked space without assuming in advance that \(A\) is invertible. The exact price is
\[
E_\mu[(1-m_x^2)h_x]=\sum_yG(x,y).
\]
This mean diverges along critical free boxes, so the repaired killing has no positive volume-uniform lower bound. It does not imply pointwise or in-probability divergence of \(h_x\). The transformed rates use global ratios of the Poisson potential; their spatial homogenization remains unproved.

A separate exact free-cube calculation shows that \(G^{-1}(x,y)<0\) for both distance-two and distance-three pairs at every \(\beta>0\). Thus the inverse spin covariance is not a literal nearest-neighbor precision operator. The example does not refute a general zero-field inverse-M sign property and does not exclude a Green-kernel average over environments.

The root construction in Sections 2–4 supplies thermodynamic positive gradient integrals for fixed \(\ell^1\) sources. It does not supply a thermodynamic Doob-transformed process for the unweighted divergent total magnetization, or the uniform control of its rates needed by the potential-theory candidate.

## 6. Hodge/stability transfer fails on the exact source polynomials

The complete [code-structure proof](../work/code-structure.md) and [root review](../msg/code-structure-review.md) give two finite classifications.

For every finite simple graph and every admissible source set \(A\), consider
\[
P_A(x)=\sum_{\partial F=A}c_F x^F,\qquad c_F>0.
\]
Then \(P_A\) is real stable iff the graph is a forest. Its degree-\(|E|\) homogenization is Lorentzian iff the graph is a forest. On a cyclic graph two distinct coset words differ by a nonempty even subgraph, hence by at least three edges. The one/two-edge exchange required by jump systems and homogeneous M-convex support is impossible. A separate proof isolates a single cycle into two complementary monomials and constructs a zero with every variable in the upper half-plane.

At the physical FK value the alternative polynomial also fails:
\[
\mathcal Z_{q,G}(z,x)=
\sum_{F\subset E}q^{k(F)}z^{|E|-|F|}x^F
\]
is Lorentzian iff \(G\) is a forest, for every \(q\ge2\). Contract all but two edges of a cycle by differentiation. A final vacancy derivative produces a quadratic with a principal Hessian block having two positive eigenvalues. The proof keeps the factors from the vacancy derivative and applies on every cyclic simple graph, including the original finite free boxes at \(q=2\).

The inspected Brändén–Huh Tutte theorem assumes \(0<q\le1\); its positivity cannot be imported at \(q=2\). The batch does not claim the arbitrary-graph classification throughout \(1<q<2\).

These failures survive positive reweighting of all coset coefficients without changing support. They leave open a different auxiliary polynomial with a proved source-ratio transfer. Exact path/star examples also show why an unmarked code enumerator loses the spatial information needed for covariance and four-point questions.

## 7. Gauge topology: source dictionary retained, shortcuts excluded

The [dual-surface proof](../work/dual-surface.md), with [independent review](../msg/dual-surface-review.md), defines the finite gauge boundary action by the actual cubical incidence matrix. It does not use an unspecified gauge boundary condition.

Put \(u_e=\tanh\beta_e=e^{-2K_e}\). If the cubical complex has \(H_1=0\), an edge chain with \(\partial\gamma=A\) gives
\[
E_I[\sigma_A]=Z_G[\gamma]/Z_G[0].
\]
For nontrivial \(H_1\), both numerator and denominator must be summed over all homology backgrounds with their partition weights. Spin insertions are monopole/Bianchi defects; the Wilson character instead represents frustrated Ising bonds.

The review required and obtained two substantive scope clarifications. In a nontrivial first-homology sector the Wilson character includes \((-1)^{\langle J,h\rangle}\). At a truncated boundary its geometry is a relative dual cycle; the specified exterior completion supplies a closed-walk interpretation. A four-edge square without its face records the omitted-sign counterexample.

Every flat gauge fiber has the same cardinality, so its entire multiplicity cancels from every monopole ratio. In particular a second-homology bit of a three-dimensional shell cannot supply a quantitative spin-cumulant estimate by state counting. Removing one open central cube while keeping its boundary leaves the one-skeleton and \(\partial_2\) unchanged; the Ising measure and all source ratios remain exactly the same.

General curvature association also fails. On the induced eight-vertex cube, let \(q_1,q_2,q_3\) be the three incident curvature occupations at a corner. The increasing observables \(F=q_1q_2\), \(H=q_3\) have
\[
\operatorname{Cov}(F,H)
=-2\left[
\frac{u^4(1+u^2)(1+3u^2)}
     {1+6u^4+16u^6+9u^8}
\right]^2<0.
\]
Individual edge pairs still have positive covariance; pairwise tests would miss the obstruction. The finite example excludes a general finite-volume curvature-FKG transfer, not every possible infinite critical gauge estimate.

The remaining gauge task is a quantitative bound on the correctly normalized four-monopole fusion expression, which subtracts all three spin pairings. Fixed finite strings pass to the specified free-state limit; strings whose lattice length grows like \(a^{-1}\) need a separate uniform estimate.

## 8. Verification, preservation and next research entry

Every main manuscript received independent mathematical review:

| Manuscript | Author | Independent reviewer |
| --- | --- | --- |
| Semigroup and Stein | root | information_flow |
| Configuration potential | information_flow | modular_geometry |
| Code structure | zero_spectrum | root |
| Dual gauge surface | modular_geometry | zero_spectrum |

The finite verification is deliberately scoped. The [code check](../check/code_structure.json) verifies 400 spin/coset identities, 200 MacWilliams identities and 168 explicit support failures. The [gauge check](../check/dual_surface.json) verifies all 128 cube source cosets, 256 spin moments, gauge multiplicities and boundary ranks. The [potential check](../check/configuration_potential.json) verifies the full derivative matrix identity on the three-leaf star, the positive transform, the eighteen-site pattern and exact cube polynomial factorizations; the reviewer independently reconstructed the cube factorization. The [semigroup check](../check/semigroup_stein.json) verifies 42 rational source-pair entries and 20 chord moments; the separate numerical cube has fourth-identity residual \(2.78\times10^{-16}\). Test coupling values are not critical-coupling estimates.

The [manifest](manifest-002.json) identifies the final files and reviewed hashes. ENTRY and both input documents are unchanged. The prior batch's proofs, sources and checks are retained. Publication modifies only this unit's new batch files and its index, using the fresh remote parent and a non-force expected-parent update.

The next research entry is the persistent-negative-covariance estimate in Section 3. A useful candidate must provide actual control of the long-time nonlocal gradients, their dependence on the original spin configuration and their interaction with \(Y_N^2\). The exact source marginal and marked-state operator give two ways to formulate that control. Positivity, long selected times, susceptibility divergence and a local-score self-averaging theorem alone do not provide it.

Direct stability transfer on these same polynomials, annular flat-sector counting, literal nearest-neighbor precision and bounded-time truncation should not be repeated without new evidence that changes their failed premise. A different object remains admissible if its estimate is transferred back to the actual positive source and the original free Gibbs state.

No new exponent, fixed amplitude, complete-mesh spin-field limit, all-test mixed-moment convergence, off-diagonal regularity, full OS conjunction or special conformal covariance has been proved in this batch. Those remain part of the unchanged target.
