# A Euclidean-invariant field tangent

Written 2026-09-29. The exact critical free nearest-neighbor Ising model has a nonzero susceptibility-normalized field subsequence whose full law is Euclidean invariant. The proof selects a summable covariance tail when the susceptibility has a strictly subquadratic upper growth rate. In the complementary case, a different selection forces an exact Coulomb covariance, and the Ising fourth-cumulant inequality makes that field Gaussian. Neither branch proves a unique scaling limit, a fixed pure-power normalization, non-Gaussianity, or special conformal covariance of the target field.

The subsequent [endpoint and scale-flow theorem](gaussian-endpoint-scale-flow.md) extends the insertion lemma below to \(1<u<3\), identifies Coulomb convergence from one saturated susceptibility ratio, and proves Euclidean invariance for every minimal compact dilation family. The [thermal constraint](coulomb-thermal-constraint.md) uses this note's specific quadratic selector to derive stability and loss-biased deletion transfer. Neither extension selects the non-Gaussian branch.

## Statement

Use the fixed model in [the problem](../input/problem.md), and write

\[
G(x)=\langle\sigma_0\sigma_x\rangle_{\beta_c}^{\mathrm f},
\qquad
\chi_N=\sum_{|x|_\infty\le N}G(x),
\qquad Q=[-1,1]^3.
\tag{1}
\]

There are integers \(N_j\to\infty\) for which

\[
Y_j(f)=\frac{1}{\sqrt{N_j^3\chi_{N_j}}}
\sum_{x\in\mathbb Z^3}\sigma_xf(x/N_j)
\tag{2}
\]

converges in law in strong \(\mathcal S'(\mathbb R^3)\), and every mixed Schwartz moment converges along the same sequence. Its limit \(Y\) is centered, nonzero, and Euclidean invariant. Its covariance has no contact term and is a continuous function away from zero, with

\[
\mathbb E[Y(f)Y(g)]
=\iint f(x)g(y)C(y-x)\,dx\,dy,
\qquad
\int_Q C(x)\,dx=1.
\tag{3}
\]

The law is reflection positive for every affine plane, and all polynomial Schwartz moments cluster under large translations. The following dichotomy is sufficient for the construction. Define only the upper growth rate

\[
\rho=\limsup_{N\to\infty}\frac{\log\chi_N}{\log N}.
\tag{4}
\]

No limit of the expression in (4) is assumed.

* If \(\rho<2\), the selected covariance can be chosen with
    \[
    C(x)\le A
    \begin{cases}
    |x|^{-3/2},&0<|x|\le1,\\
    |x|^{-v},&|x|\ge1,
    \end{cases}
    \qquad 1<v<3/2.
    \tag{5}
    \]
    Its integrable radial tail permits bounded point insertions and the all-order rotation bootstrap.
* If \(\rho=2\), a selected field is exactly the massless Gaussian field with covariance
    \[
    C(x)=\frac{1}{I_Q|x|},
    \qquad
    I_Q=\int_Q\frac{du}{|u|}.
    \tag{6}
    \]
    In particular, for real \(f\in\mathcal S\), its characteristic functional is
    \[
    \mathbb E e^{iY(f)}
    =\exp\left[-\frac{1}{2I_Q}
    \iint\frac{f(x)f(y)}{|x-y|}\,dx\,dy\right].
    \tag{7}
    \]

The infrared bound gives \(\rho\le2\), so these cases exhaust the possibilities. The second statement is conditional on the equality in (4); the proof does not assert that this equality occurs in the three-dimensional Ising model.

## Retained exact-model input

The [susceptibility estimate](susceptibility-bound.md) and critical bubble divergence give

\[
cN^{4/3}\le\chi_N\le CN^2,
\qquad
\sup_N\frac{\chi_N}{N^\alpha}=\infty
\quad\hbox{for every }\alpha<3/2.
\tag{8}
\]

For the last assertion, an eventual bound \(\chi_N\le CN^\alpha\) with \(\alpha<3/2\), combined with MMS, would make \(\sum_xG(x)^2\) finite. This contradicts [Duminil-Copin–Panis, Theorem 1.8](https://arxiv.org/html/2404.05700v2). In particular \(3/2\le\rho\le2\). If \(\rho=2\), the definition of limsup strengthens the unboundedness in (8) to every \(\alpha<2\).

We also use the following previously proved inputs for this same normalization.

* The [compactness theorem](compactness-route.md) and [block variance comparison](susceptibility-bound.md#normalization-consequence) give strong-\(\mathcal S'\) tightness of (2), uniform Schwartz moment bounds, and convergence of every mixed moment along each convergent field subsequence.
* MMS and the [additive two-point gradient estimate](two-point-regularity.md#additive-gradient-estimate) give locally uniform covariance extraction away from zero.
* Every covariance tangent is radial and has the positive mass representation in [the mass-mixture theorem](radial-mass-representation.md). These statements include a possible contact term before selection.
* The moment limits inherit spin-flip symmetry, nonnegative moment measures, Wick pairing domination, and full polynomial reflection positivity for the coordinate and diagonal mirrors. Their separated moments are [real analytic](higher-point-analyticity.md), and each coordinate polynomial OS space has the [full round spectral cone](polynomial-round-cone.md).

The current identity gives the additional fourth-order estimate

\[
0\le-U_4(x_1,x_2,x_3,x_4)
\le 2\min\{C_{12}C_{34},C_{13}C_{24},C_{14}C_{23}\}
\tag{9}
\]

for separated points of every contact-free field tangent, where \(C_{ij}=C(x_i-x_j)\). This is [Aizenman's Theorem 5.4, equation (5.13)](https://arxiv.org/html/2112.04248), applied to the three pairings. It passes to the separated continuum functions by [local uniform lattice moment convergence](lattice-higher-point-convergence.md). Alternatively it first passes as a measure inequality and then pointwise by continuity. The minimum in (9) will be essential; an upper bound on the full Wick pairing sum alone is not a substitute.

## A selector with exact ratio constants

Suppose that exponents \(\alpha_j\uparrow\alpha_*\) and a fixed \(\beta>\alpha_*\) satisfy

\[
1<\alpha_0\le\alpha_j<\alpha_*<3,
\qquad \beta<3,
\qquad
\sup_n\chi_n/n^{\alpha_j}=\infty,
\qquad
\chi_n/n^\beta\longrightarrow0.
\tag{10}
\]

Here the last limit is a separate large-scale condition and need not be uniform in \(j\). For each \(j\), set

\[
B_j=j+\max_{1\le n\le j}\frac{\chi_n}{n^{\alpha_j}}.
\]

Choose an integer \(m_j\) with \(\chi_{m_j}/m_j^{\alpha_j}>4B_j\), and put \(T_j=m_j\). Maximize, over all integers \(n\ge1\),

\[
\frac{\chi_n}{n^{\alpha_j}+T_j^{\alpha_j-\beta}n^\beta}.
\tag{11}
\]

The last condition in (10) makes the expression tend to zero as \(n\to\infty\), so a maximum exists. Its value at \(m_j\) exceeds \(2B_j\), whereas its value for every \(n\le j\) is at most \(B_j\). Choose a maximizer \(N_j\); then \(N_j>j\). This is an explicit diagonal selection and requires no uniform rate in the varying exponent.

With \(s_j=(N_j/T_j)^{\beta-\alpha_j}\), maximality gives, for every integer \(m\ge1\),

\[
\frac{\chi_m}{\chi_{N_j}}
\le
\frac{(m/N_j)^{\alpha_j}+s_j(m/N_j)^\beta}{1+s_j}
\le
\begin{cases}
(m/N_j)^{\alpha_j},&m\le N_j,\\
(m/N_j)^\beta,&m\ge N_j.
\end{cases}
\tag{12}
\]

The constants in the second inequality are exactly one.

For completeness, the covariance identification uses the measures

\[
\nu_j=\frac{1}{\chi_{N_j}}\sum_xG(x)\delta_{x/N_j}
\quad\hbox{and}
\quad
H_j(x/N_j)=\frac{N_j^3}{\chi_{N_j}}G(x).
\tag{13}
\]

MMS bounds \(H_j(z)\), away from its origin cell, by a uniform constant times
\(|z|^{\alpha_0-3}+|z|^{\beta-3}\). The additive gradient bound gives local equicontinuity away from zero. After extraction, interpolation therefore converges locally uniformly there to a nonnegative locally Lipschitz function \(C\). At each fixed nonzero point one may use \(\alpha_j\) in (12) before taking the limit; hence

\[
C(x)\le A
\begin{cases}
|x|^{\alpha_*-3},&0<|x|\le1,\\
|x|^{\beta-3},&|x|\ge1.
\end{cases}
\tag{14}
\]

All comparison constants are uniform in \(j\), since the exponents remain in fixed compact subsets of \((1,3)\). Euclidean and maximum norms only change these constants.

The origin cannot carry limiting mass. Indeed, for \(rN_j\ge1\) and \(0<r\le1\),

\[
\nu_j(rQ)=\frac{\chi_{\lfloor rN_j\rfloor}}{\chi_{N_j}}
\le r^{\alpha_j}\le r^{\alpha_0}.
\tag{15}
\]

If \(rN_j<1\), the left side is \(1/\chi_{N_j}\le C N_j^{-\alpha_0}\), using (12) at \(m=1\). Thus the measures converge on all compact sets to \(C(x)\,dx\), with no contact remainder. On a fixed cube boundary away from the origin, the local uniform bound controls the mass of a shrinking layer, so the exact identity \(\nu_j(Q)=1\) passes to the limit. In particular, if

\[
M(r)=\int_{rQ}C(x)\,dx,
\]

then

\[
M(1)=1,
\qquad
M(r)\le
\begin{cases}
r^{\alpha_*},&0<r\le1,\\
r^\beta,&r\ge1.
\end{cases}
\tag{16}
\]

Extract a further field-law subsequence using the compactness input. Writing its covariance as a discrete convolution against \(\nu_j\), as in [the selected-tangent proof](radial-tangent-field.md#field-extraction-and-symmetry), proves (3) first for compact smooth tests and then for Schwartz tests by the common seminorm bound. This proves existence, nonzero normalization, and contact exclusion simultaneously; none is inferred merely from pointwise convergence away from zero. Radiality and the positive mass representation apply to this actual field tangent.

## An integrable-tail point-insertion lemma

The global single power in [the bounded point theorem](point-operator-rotation.md) can be replaced by a summable radial envelope. Retain its moment, symmetry, reflection-positivity, separated-analyticity, and round-cone hypotheses. Suppose its entire covariance is a function with

\[
0\le C(x)\le w(|x|),
\quad w\text{ nonincreasing},
\quad w(r)\le Ar^{-u}\ (0<r\le1),
\quad \int_1^\infty w(r)\,dr<\infty,
\quad 1<u<2.
\tag{17}
\]

Then the heat-sandwiched point operators exist, satisfy the same heat consistency, and obey

\[
\|T_t\|\le B t^{-u/2}\qquad(0<t\le1).
\tag{18}
\]

Here is the necessary modification of that construction. With a nonnegative radial unit mollifier of radius \(\varepsilon<t/8\), set
\(T_{t,\varepsilon}A=\Phi_\varepsilon(t\nu/2)\tau_{t\nu}A\)
on the positive-half-space polynomial algebra. It is symmetric in the OS form, preserves its null space, and its \(N\)-th power has \(2N\) reflected special insertions on the half-integer time grid. The covariance row sum is bounded by

\[
K_t=2\sum_{k\ge1}w(kt/2)<\infty.
\tag{19}
\]

For \(0<t\le1\), split the sum at \(k=2/t\). The inner part is at most \(C_uAt^{-u}\), and monotonicity bounds the outer part by
\(C A+4t^{-1}\int_1^\infty w(r)\,dr\).
Consequently \(K_t\le B^2t^{-u}\). In the two-power case with outer exponent \(v>1\), the same estimate is simply the convergence of the two relevant zeta sums; no large-\(t\) estimate of the form (18) is required.

For a polynomial \(A\) of degree at most \(d\), Wick domination gives

\[
\|T_{t,\varepsilon}^N A\|^2
\le C_{A,t}(1+N)^{2d}K_t^N.
\tag{20}
\]

Indeed, at most \(2d\) endpoint factors pair with grid insertions, yielding the displayed polynomial number of choices. Their covariances are uniformly bounded by a fixed positive time separation. Endpoint–endpoint covariances are bounded by covariance Cauchy–Schwarz and fixed compact envelopes. The remaining grid hafnian is at most the corresponding power of \(K_t\), by removing one vertex and summing its possible partners. These estimates use local integrability of \(|x|^{-u}\), fixed endpoint separation, and (19); they do not use one common power at all distances.

Iterating the OS inequality
\(\|TA\|^2\le\|A\|\|T^2A\|\)
and taking \(2^k\)-th roots of (20) proves \(\|T_{t,\varepsilon}\|\le\sqrt{K_t}\), uniformly in the mollifier. To remove that mollifier, expand the squared norm of the difference of two such operators on a fixed polynomial. The two distinguished reflected points remain a distance \(t\) apart and stay separated from all endpoint supports. Wick bounds leave only endpoint–endpoint singularities, each integrated against compact envelopes and bounded locally by \(|x-y|^{-u}\). The paired variables are disjoint, so this is an integrable majorant. Separated continuity and dominated convergence give a strong limit on the dense polynomial domain, and the uniform operator bound extends the limit to the whole OS Hilbert space. This proves (18), self-adjointness, and

\[
Q(s\nu)T_tQ(s\nu)=T_{t+2s},
\qquad
Q(z)=e^{-z^0H+iz^\perp\cdot P},
\qquad
\|Q(z)\|\le1\quad
(\Re z^0>|\Im z^\perp|).
\tag{21}
\]

These are bounded sandwiched operators; no unsandwiched point field is asserted.

For consecutive complex gaps \(\zeta_j\), let
\(d=\min_j(\Re\zeta_j^0-|\Im\zeta_j^\perp|)>0\).
The bounded product

\[
\left\langle\Omega,
T_t\prod_{j=1}^{n-1}\bigl[Q(\zeta_j-t\nu)T_t\bigr]
\Omega\right\rangle,
\qquad t=\min(d/2,1/2),
\tag{22}
\]

therefore gives the full ordered round tube and the bound

\[
|S_n(\zeta)|\le C_n\max\{1,d^{-nu/2}\}.
\tag{23}
\]

The real-point identity follows from the mollified polynomial formula, and overlap uniqueness glues different choices of \(t\), exactly as in the bounded point theorem. In particular, the cap \(t\le1/2\) does not restrict the tube.

If the covariance is radial, all higher moments now rotate. To make the growth in this assertion explicit, assume rotations at order \(2k\), absorb the two endpoint clusters of size \(k\) into the exact OS vectors of [the endpoint-cluster bootstrap](higher-rotation-bootstrap.md#two-middle-insertions), and retain two middle \(T_t\)'s. Under \(R_{i b}\), the reflected endpoint norms are constant by the order-\(2k\) identity and
\(\vartheta\overline{R_{ib}x}=R_{ib}\vartheta x\).
The exact factorization uses three contraction connectors; their real cut gaps have margins proportional to \(e^{-|b|}\). On each finite angular subchart choose

\[
t=c_xe^{-|b|},\qquad 0<c_x\le1,
\]

small enough for all connectors. Equation (18) then yields

\[
|S_{2k+2}(R_{a+ib}x)|\le C_xe^{u|b|},
\qquad a,b\in\mathbb R.
\tag{24}
\]

The constants are uniform in \(a\): for a generic configuration, the two coordinate-time choices in its rotation plane give a finite cover with uniformly positive real projected gaps, and all reflected endpoint tuples stay in a compact separated set. The tube (22) glues these vertical angular strips into an entire function. Cubic symmetry gives period \(\pi/2\). Since \(u<2<4\), shifting the contour in its Fourier coefficient for \(e^{4i\ell\theta}\) sends every nonzero coefficient to zero. The exponent in (24) is independent of the correlation order.

Induction from radial \(S_2\), followed by continuity from generic to all separated configurations, proves rotations at every order. Wick domination excludes collision-diagonal moment mass, so the same identities hold for full moment distributions. Moment determinacy then gives Euclidean invariance of the field law. This establishes the summable-envelope extension without an unbounded-operator domain argument or signed quadratic-form Wick comparison.

For an actual radial tangent, (17)'s infrared condition has an exact spectral meaning. Its positive mass representation gives, by Tonelli,

\[
\int_1^\infty C(r)\,dr
=2\pi^2\int_{[0,\infty)} E_1(m)\,d\nu(m),
\qquad
E_1(m)=\int_1^\infty\frac{e^{-mr}}r\,dr.
\tag{25}
\]

With \(E_1(0)=\infty\), this is finite exactly when \(\nu(\{0\})=0\) and
\(\int_{(0,1)}\log(1/m)\,d\nu(m)<\infty\).
The large-mass part is already integrable under the retained condition \(\int(1+m^2)^{-1}d\nu(m)<\infty\). No assertion is made that this logarithmic condition holds for every tangent.

## The strictly subquadratic branch

Suppose \(\rho<2\). Choose

\[
\rho<\gamma<\beta<2,
\qquad \alpha_j\uparrow3/2,
\qquad 1<\alpha_0\le\alpha_j<3/2.
\tag{26}
\]

The limsup definition gives \(\chi_n\le C_\gamma n^\gamma\), and hence \(\chi_n/n^\beta\to0\). Equation (8) supplies the other unboundedness required in (10). The selector applies with \(\alpha_*=3/2\). Its field covariance satisfies (5) with \(v=3-\beta\in(1,3/2)\), is radial, and has unit cube mass. The piecewise envelope in (5) is nonincreasing, has the required ultraviolet exponent \(u=3/2\), and is integrable at infinity. The preceding lemma proves all-order Euclidean invariance.

## The quadratic upper-growth branch

Suppose \(\rho=2\). Choose

\[
\alpha_j\uparrow2,
\qquad 1<\alpha_0\le\alpha_j<2,
\qquad 2<\beta<3.
\tag{27}
\]

The limsup definition gives \(\sup_n\chi_n/n^{\alpha_j}=\infty\), and the infrared bound \(\chi_n\le Cn^2\) gives \(\chi_n/n^\beta\to0\). The same selector supplies a contact-free nonzero field tangent with

\[
M(1)=1,\qquad M(r)\le r^2\quad(0<r\le1).
\tag{28}
\]

The positive mass representation states

\[
C(x)=\frac{2\pi^2}{|x|}\int_{[0,\infty)}e^{-m|x|}\,d\nu(m),
\qquad
\frac{M(r)}{r^2}
=2\pi^2\int\!\int_Q\frac{e^{-mr|u|}}{|u|}\,du\,d\nu(m).
\tag{29}
\]

The last expression is nonincreasing in \(r\). Its value at one is one, so (28) forces it to equal one throughout \((0,1]\). Positivity in (29) then excludes every positive mass: for \(0<r<s\le1\), the integrand's difference is strictly positive for every \(m>0\) and almost every \(u\in Q\). Thus \(\nu((0,\infty))=0\). The normalization determines

\[
\nu(\{0\})=\frac{1}{2\pi^2 I_Q},
\]

which proves the exact covariance (6) on all of \(\mathbb R^3\setminus\{0\}\) and as a full distribution. The selector already excluded a contact term; one has not discarded a possible diagonal contribution in obtaining (29).

It remains to identify the field law, since the massless tail does not satisfy (17).

## Coulomb covariance forces a Gaussian Ising tangent

Let a field tangent in the retained Ising class have the entire covariance \(C(x)=a/|x|\), with \(a>0\) and no contact term. Fix a coordinate reflection \(\vartheta\). For real \(g\in C_c^\infty\) supported strictly in the positive half-space, its one-field OS vector satisfies

\[
\|\Phi(\Delta g)\|_{\mathrm{OS}}^2
=\iint \Delta g(x)\Delta g(y)C(\vartheta x-y)\,dx\,dy=0.
\tag{30}
\]

Indeed the two reflected supports are separated, and \(a/|z|\) is harmonic there; integration by parts in either variable gives zero. This is a null vector for the OS form, not a zero random variable in ordinary \(L^2\).

OS Cauchy–Schwarz against a product of three positive-half-space smeared fields gives

\[
\Delta_{x_1}S_4(x_1,x_2,x_3,x_4)=0
\tag{31}
\]

distributionally on the open set where \(x_1\) is strictly on the negative side and the other three points are strictly on the positive side. Restrict to separated configurations. The representative \(S_4\) is real analytic there, so its Laplacian is real analytic. The ordered configuration space of four distinct points in \(\mathbb R^3\) is connected; the identity theorem extends (31) to all of it.

Fix distinct \(x_2,x_3,x_4\). Each covariance pairing is harmonic in \(x_1\) away from these three points. Hence
\(x_1\mapsto U_4(x_1,x_2,x_3,x_4)\)
is harmonic on their complement. The minimum estimate (9) makes each apparent singularity removable. Near \(x_2\), for example, use \(2C_{13}C_{24}\), which stays bounded; near \(x_3\) or \(x_4\), use a pairing that does not join the approaching pair. A bounded harmonic function on a punctured three-dimensional ball extends harmonically over its center. After these three extensions, \(U_4\) is harmonic on all of \(\mathbb R^3\). At infinity, any channel in (9) gives \(|U_4|=O(|x_1|^{-1})\). The bounded-harmonic Liouville theorem therefore yields

\[
U_4(x_1,x_2,x_3,x_4)=0
\quad\hbox{on every separated configuration.}
\tag{32}
\]

Contact-free Wick domination makes both \(S_4\) and its covariance pairings locally integrable densities on the full configuration space. There is no moment measure on a collision diagonal. Thus (32) is also the zero fourth-cumulant distribution, for all compact smooth tests and, by tempered continuity, all Schwartz tests.

For this class, vanishing fourth cumulants force the whole Gaussian hierarchy. Specifically, for \(n\ge2\), [Aizenman's Proposition 7.2](https://arxiv.org/html/2112.04248), in the notation of [the Wick-defect note](non-gaussian-route.md#weighted-connection-criterion), gives

\[
0\le\mathcal W_{2n}[C]-S_{2n}
\le\frac32\sum_{i<j<k<l}
(-U_4(x_i,x_j,x_k,x_l))\,
\mathcal W_{2n-4}[C](\text{remaining arguments}).
\tag{33}
\]

The inequality is valid for the Ising approximants and their moment limits. One may also use its integrated form: for a nonnegative compact test \(h\), the right side is a fixed finite combinatorial constant times
\(-\kappa_4(\Phi(h))\,\mathbb E[\Phi(h)^2]^{n-2}\),
which is zero. It follows that every such test has Gaussian moments. For a signed compact test, dominate its absolute value by a nonnegative compact smooth envelope in the nonnegative Wick-defect kernels. This again gives zero defect. Moment determinacy and compact-test approximation then prove Gaussianity of every Schwartz evaluation; polarization or Cramér–Wold gives the joint Gaussian law. Applied to (6), this proves (7).

This argument uses the specific Ising minimum bound and the all-order Wick-defect inequality. It does not infer Gaussianity of a general random variable from a zero fourth cumulant, and it does not invoke a conformal reconstruction theorem.

## Consequence and limitation

Both branches now supply the field asserted in (2)–(3). The covariance decays at infinity in either branch, so the inherited association and uniform moment bounds give polynomial clustering by [the compactness argument](compactness-route.md#clustering-from-covariance-decay). Full Euclidean invariance transports coordinate reflection positivity to every affine plane.

The construction proves existence of a Euclidean-invariant susceptibility-normalized tangent without deciding which branch occurs. It does not extend the bounded point operator to every covariance with an \(O(1/r)\) tail. Instead, the only branch where the selected argument leaves that nonsummable tail is identified as an exact Gaussian field by a separate OS-null argument.

In particular, neither \(\rho\) nor the selected covariance exponent is declared to be a critical exponent. The normalization \((N_j^3\chi_{N_j})^{-1/2}\) remains scale dependent, the selected law need not be unique, and no nonzero fourth-cumulant lower bound or special conformal identity has been established for the requested target. The target in [the problem](../input/problem.md) remains unresolved.

## Review

The research lead and three independent collaborating reviewers read and passed the complete note. A fourth reviewer independently read the selector and the complete Coulomb-Gaussian argument, including the applicability of the earlier finite-mirror analyticity theorem at the Coulomb exponent. The checks covered the exact selector constants and diagonal choices, contact exclusion and unit cube normalization, the summable-envelope chain estimate and strong operator limit, the capped heat parameter and full ordered tubes, the order-independent angular bootstrap, the logarithmic mass criterion, the positive-mixture Coulomb normalization, and the OS-null, minimum-bound, and Wick-defect steps identifying the Gaussian law. No pure-power, uniqueness, non-Gaussianity, or special conformal conclusion is included.
