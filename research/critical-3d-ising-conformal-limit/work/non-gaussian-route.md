# Non-Gaussian route

The target remains the precise nearest-neighbor critical free-state model in [the problem](../input/problem.md). This note isolates a quantitative criterion for its non-Gaussianity, proves the criterion conditionally on the required moment limit, and identifies a misleading replacement estimate. It also checks why the exponent interval and continuum axioms alone do not exclude a Gaussian limit. Source inspection date: 2026-09-29. The reductions below are original deductions from the cited identities; no lattice scaling limit is established here.

## Exact current identity

Write
\[
G(x,y)=\langle\sigma_x\sigma_y\rangle_{\beta_c}^{\mathrm f},
\qquad
U_4(x_1,x_2,x_3,x_4)
=\langle\sigma_{x_1}\sigma_{x_2}\sigma_{x_3}\sigma_{x_4}\rangle
-\sum_{\{ij,kl\}}G(x_i,x_j)G(x_k,x_l),
\]
where the sum has the three pairings. For a finite free box \(\Lambda\), a current is an integer-valued function \(n:E(\Lambda)\to\mathbb N\), of weight \(\prod_e\beta_c^{n_e}/n_e!\). Its source set \(\partial n\) consists of vertices with odd incident current. Let \(\mathbb P_\Lambda^{A,B}\) be the law of two independent currents conditioned on source sets \(A,B\).

The switching identity gives
\[
-U_{4,\Lambda}(x_1,x_2,x_3,x_4)
=2G_\Lambda(x_1,x_2)G_\Lambda(x_3,x_4)
\mathbb P_\Lambda^{\{x_1,x_2\},\{x_3,x_4\}}
 [x_1\longleftrightarrow x_3\text{ in }n_1+n_2].
\tag{1}
\]
Repeated labels are interpreted modulo two in the source set. Connectivity of a vertex to itself holds even if all incident currents vanish. The identity remains valid with repeated labels under these conventions. The source is [Aizenman, Theorem 5.4, equation (5.13)](https://arxiv.org/pdf/2112.04248), which attributes the switching proof to his 1982 work.

It is unnecessary to assume an infinite-volume current theorem for the following reduction. Define
\[
p(x_1,x_2,x_3,x_4)
:=\frac{-U_4(x_1,x_2,x_3,x_4)}{2G(x_1,x_2)G(x_3,x_4)}.
\tag{2}
\]
The denominators are positive. Free finite-volume correlations converge, so (1) proves that (2) is the limit of the finite-volume connection probabilities, and \(0\le p\le1\). It also proves \(U_4\le0\). Calling \(p\) a current probability below refers to this limit; all claimed lower bounds can equivalently be imposed in sufficiently large free boxes before taking their limit.

The constant sign is crucial. The lattice field being individually non-Gaussian, and even \(U_4<0\) at each fixed lattice scale, does not imply that a normalized cumulant stays separated from zero as the lattice spacing tends to zero.

## Weighted connection criterion

Fix \(0\le f\in C_c^\infty(\mathbb R^3)\), \(f\ne0\), and put
\[
A_a=c\,a^{3-\Delta},\qquad
Z_a(f)=\sum_{x,y}f(ax)f(ay)G(x,y),\qquad
V_a(f)=A_a^2Z_a(f).
\]
Define a probability on ordered pairs of lattice sites by
\[
\nu_{a,f}(x,y)=\frac{f(ax)f(ay)G(x,y)}{Z_a(f)}.
\]
Draw two independent endpoint pairs from \(\nu_{a,f}\), and average the limiting connection probability:
\[
\overline p_a(f)
=\sum_{x_1,\ldots,x_4}
\nu_{a,f}(x_1,x_2)\nu_{a,f}(x_3,x_4)
p(x_1,x_2,x_3,x_4).
\tag{3}
\]
Multiplying (1) by the four test weights and summing gives the exact identity
\[
\kappa_4(\Phi_a(f))
:=\mathbb E\Phi_a(f)^4-3[\mathbb E\Phi_a(f)^2]^2
=-2V_a(f)^2\overline p_a(f).
\tag{4}
\]

**Conditional proposition.** Suppose the law and moment convergence requested in the problem hold along a sequence \(a\downarrow0\), with \(V_a(f)\to V(f)>0\). Then
\[
\liminf_{a\downarrow0}\overline p_a(f)>0
\quad\Longleftrightarrow\quad
\kappa_4(\Phi(f))<0.
\tag{5}
\]
In fact the limit of \(\overline p_a(f)\) exists, because both moment terms and the denominator in (4) converge. A positive lower bound \(\varepsilon\) gives
\[
\kappa_4(\Phi(f))\le-2\varepsilon V(f)^2<0,
\]
which directly establishes the problem's one-real-test-function definition of non-Gaussianity. This reduction needs neither conformal covariance nor a pointwise four-point scaling limit.

Within moment limits of ferromagnetic Ising fields, testing the fourth cumulant is also sufficient to detect every possible failure of Gaussianity. The comparison with Wick's law is
\[
0\le \mathcal W_{2n}[G]-S_{2n}
\le \frac32\sum_{1\le i<j<k<l\le2n}
(-U_4(x_i,x_j,x_k,x_l))\,
\mathcal W_{2n-4}[G](\text{remaining argument}),
\tag{6}
\]
where \(\mathcal W\) sums all pairings. See [Aizenman, Proposition 7.2](https://arxiv.org/pdf/2112.04248). For \(n\ge2\), with \((-1)!!=1\), and a nonnegative test \(h\), its integrated form reads
\[
0\le (2n-1)!!V_a(h)^n-\mathbb E\Phi_a(h)^{2n}
\le\frac32\binom{2n}{4}(2n-5)!!
[-\kappa_4(\Phi_a(h))]V_a(h)^{n-2}.
\tag{7}
\]
If every nonnegative compactly supported smooth test has zero limiting fourth cumulant, (7) gives all Gaussian moments for each such test. For a signed compactly supported smooth \(f\), choose a nonnegative compactly supported smooth \(h\ge|f|\). The absolute value of each integrated Wick defect for \(f\) is bounded by the corresponding defect bound for \(h\), because the kernels on the right of (6) are nonnegative. Thus every signed compact test also has Gaussian moments. The Gaussian moment problem is determinate. Finally, approximation of a Schwartz test by compactly supported smooth tests and almost-sure continuity of the limiting tempered distribution extend Gaussianity to every Schwartz test. Consequently, under the target moment convergence, some nonnegative compact test must have a strictly negative fourth cumulant whenever the field is non-Gaussian.

This last conclusion uses special Ising inequalities. A general non-Gaussian random variable can have zero fourth cumulant.

## Separated source criterion

A more geometric sufficient condition for (5) uses four fixed, mutually disjoint balls \(B_1,\ldots,B_4\subset\mathbb R^3\). Let \(f_i\in C_c^\infty(B_i)\) be nonnegative and nonzero. Suppose
\[
\liminf_{a\downarrow0}\inf_{\substack{x_i\in\mathbb Z^3\\ax_i\in\operatorname{supp}f_i}}
p(x_1,x_2,x_3,x_4)\ge\varepsilon>0.
\tag{8}
\]
Suppose also that the two mixed covariances converge to positive values \(V_{12}\) and \(V_{34}\). Multiplying (1) by \(\prod_i f_i(ax_i)\) gives
\[
\limsup_{a\downarrow0}
\kappa_4(\Phi_a(f_1),\Phi_a(f_2),\Phi_a(f_3),\Phi_a(f_4))
\le-2\varepsilon V_{12}V_{34}<0.
\tag{9}
\]
With the target covariance, positivity follows from
\[
V_{ij}=\iint f_i(u)f_j(v)|u-v|^{-2\Delta}\,du\,dv>0,
\]
since these supports are separated and no contact term contributes.

Let \(f=\sum_i f_i\). Every term in the multilinear expansion of the integrated fourth cumulant is nonpositive, and the 24 permutations that use each ball once give the same strictly negative mixed cumulant. Hence
\[
\kappa_4(\Phi(f))\le24\,
\kappa_4(\Phi(f_1),\ldots,\Phi(f_4))<0.
\]
Thus (8) yields an explicit nonnegative test witnessing non-Gaussianity. A weaker average lower bound in (3) already suffices; uniformity over all source quadruples in (8) is a convenient stronger target, not a necessary condition.

## Intersection estimate and its direction

For two sourced currents in a finite free box, let
\[
I_D=\left|C_{n_1}(x_1)\cap C_{n_2}(x_3)\cap D\right|,
\]
where \(C_n(x)\) is the component of \(x\) in the positive-current support and \(D\) is a finite set. Because each sourced component joins its source pair,
\[
\{I_D>0\}\subseteq\{x_1\longleftrightarrow x_3\text{ in }n_1+n_2\}.
\]
Cauchy-Schwarz gives the exact useful lower-bound mechanism, whenever \(\mathbb E_\Lambda I_D^2>0\),
\[
p_\Lambda(x_1,x_2,x_3,x_4)
\ge\mathbb P_\Lambda(I_D>0)
\ge\frac{(\mathbb E_\Lambda I_D)^2}{\mathbb E_\Lambda I_D^2}.
\tag{10}
\]
For independent sourced currents, define
\[
q_{ij}(u)=\mathbb P^{\{x_i,x_j\}}(u\in C_n(x_i)),\qquad
r_{ij}(u,v)=\mathbb P^{\{x_i,x_j\}}(u,v\in C_n(x_i)).
\]
Then
\[
\mathbb E I_D=\sum_{u\in D}q_{12}(u)q_{34}(u),\qquad
\mathbb E I_D^2=\sum_{u,v\in D}r_{12}(u,v)r_{34}(u,v).
\tag{11}
\]
Uniform estimates
\[
\mathbb E I_D>0,\qquad
\mathbb E I_D^2\le C(\mathbb E I_D)^2
\tag{12}
\]
for macroscopically separated source quadruples, uniformly as their separation grows and then as the free box grows, would prove (8) with \(\varepsilon=1/C\). The set \(D\) may depend on the source scale. Formula (12), or another estimate directly lower-bounding (3), is the unresolved estimate of this route. No claim is made that (12) follows merely from a two-point exponent.

There is an important change of direction if sourceless currents are added. Continue working in the finite free box \(\Lambda\). Let \(n_3,n_4\) be independent sourceless currents, independent also of \(n_1,n_2\), and set, for \(D\subseteq\Lambda\),
\[
J_D=\left|C_{n_1+n_3}(x_1)\cap C_{n_2+n_4}(x_3)\cap D\right|.
\]
The switching identity for a sourced-plus-sourceless cluster gives
\[
\mathbb E_\Lambda J_D
=\frac{\sum_{u\in D}G_\Lambda(x_1,u)G_\Lambda(x_2,u)G_\Lambda(x_3,u)G_\Lambda(x_4,u)}{G_\Lambda(x_1,x_2)G_\Lambda(x_3,x_4)}.
\tag{13}
\]
But the known comparison has the direction
\[
p_\Lambda(x_1,x_2,x_3,x_4)
\le\mathbb P_\Lambda[J_\Lambda>0],
\tag{14}
\]
not the reverse. Taking larger free boxes yields \(p\le\liminf_\Lambda\mathbb P_\Lambda[J_\Lambda>0]\); no infinite-volume current law is assumed here. Equations (13)-(14) underlie the tree diagram upper bound, which passes to the infinite-volume correlations by monotone convergence. See [Aizenman, equation (5.9) and Lemma 8.1](https://arxiv.org/pdf/2112.04248). A lower bound on the probability in (14), even obtained from a second-moment calculation, therefore supplies no lower bound on \(p\). Also, replacing the exact union-connectivity event in (1) by intersection of the two unaugmented source clusters changes an equality to a lower bound as in (10); alternating connections through other current components can occur in the union.

## Power-law obstruction and endpoint audit

For comparison, assume the global upper estimate
\[
G(x,y)\le C(1+|x-y|)^{-2\Delta},\qquad \tfrac12<\Delta<1.
\tag{15}
\]
The tree diagram inequality is
\[
0\le-U_4(x_1,x_2,x_3,x_4)
\le2\sum_u\prod_{i=1}^4G(x_i,u).
\tag{16}
\]
It follows from (13)-(14), or directly from [Aizenman-Duminil-Copin, equation (1.22)](https://arxiv.org/pdf/1912.07973). Here is a direct bound for compact tests. Put \(L=a^{-1}\), and choose \(R\) such that \(\operatorname{supp}f\subset B_R\). For
\[
H_L(u)=\sum_{x\in\mathbb Z^3}|f(x/L)|G(x,u),
\]
(15) gives
\[
H_L(u)\le
\begin{cases}
C_fL^{3-2\Delta},&|u|\le 2(R+1)L,\\
C_fL^3(1+|u|)^{-2\Delta},&|u|>2(R+1)L.
\end{cases}
\]
The first estimate is a shell sum; the second uses separation of \(u\) from the support. Since \(8\Delta>3\), the outer sum is finite and
\[
\sum_uH_L(u)^4\le C_fL^{15-8\Delta}.
\]
Consequently
\[
|\kappa_4(\Phi_a(f))|
\le2c^4L^{-12+4\Delta}\sum_uH_L(u)^4
\le C_fL^{3-4\Delta}.
\tag{17}
\]
If \(\Delta>3/4\), this tends to zero. Given the problem's moment convergence, (6)-(7) then force a Gaussian limiting field. The separate [exponent obstruction](exponent-obstruction.md) obtains the stronger model-specific conclusion that the requested scaling assumptions already force \(\Delta\le3/4\), through divergence of the bubble diagram. Bubble divergence alone does not imply non-Gaussianity: the four-dimensional critical model has a divergent bubble and Gaussian scaling limits.

At \(\Delta=3/4\), (17) is only bounded. One cannot substitute the title of Panis' effective-dimension theorem for its hypotheses. [Panis, version 2 of 2025-04-30, Theorem 5.4](https://arxiv.org/pdf/2309.05797v2) covers a two-point upper bound with \(d+2\eta>4\), corresponding here to \(\Delta>3/4\). His marginal theorem for \(d\le3\), Theorem 7.1 and Corollary 7.3, additionally requires the two-sided interaction bound
\[
c|x|^{-d-d/2}\le J_{0x}\le C|x|^{-d-d/2}.
\]
Nearest-neighbor coupling has zero interaction beyond nearest neighbors and violates this positive lower tail. The marginal result therefore does not eliminate \(\Delta=3/4\) for the stated lattice model. The paper was checked at the theorem level, including condition (7.1); no strict endpoint exclusion has been established by this audit.

## Gaussian countercheck

The statement “\(\Delta>1/2\) excludes Gaussianity” is false for the continuum axioms in the problem. For any \(\Delta\in(1/2,1)\), define
\[
C_\Delta(x)=|x|^{-2\Delta},\qquad
Q_\Delta(f,g)=\iint f(x)g(y)C_\Delta(x-y)\,dx\,dy.
\]
Its Fourier transform is
\[
\widehat C_\Delta(p)
=2^{3-2\Delta}\pi^{3/2}
\frac{\Gamma(3/2-\Delta)}{\Gamma(\Delta)}|p|^{2\Delta-3}.
\]
This is a nonnegative, locally integrable tempered density. Minlos' theorem yields a centered Gaussian random tempered distribution with characteristic functional \(\exp[-Q_\Delta(f,f)/2]\).

Reflection positivity can be checked without a conformal representation theorem. Let \(G_m(x)=e^{-m|x|}/(4\pi|x|)\), the massive free covariance in three Euclidean dimensions. The Gamma integral gives
\[
C_\Delta(x)=\frac{4\pi}{\Gamma(2\Delta-1)}
\int_0^\infty m^{2\Delta-2}G_m(x)\,dm.
\tag{18}
\]
For reflection \(\theta(t,z)=(-t,z)\) and a positive-time test \(f\),
\[
Q_m(\theta\overline f,f)
=\int\frac{d^2k}{(2\pi)^2\,2\sqrt{|k|^2+m^2}}
\left|\int_0^\infty e^{-t\sqrt{|k|^2+m^2}}
\widetilde f(t,k)\,dt\right|^2\ge0.
\]
The weight in (18) is positive and locally integrable at zero because \(\Delta>1/2\). Integration proves positivity of the reflected covariance. For Gaussian exponential cylinder observables, the reflection matrix is a positive diagonal rescaling of the entrywise exponential of the reflected covariance matrix; the Schur product theorem proves its positivity. Differentiation or density gives polynomial reflection positivity.

All Schwinger functions are Wick sums
\[
S_{2n}(x_1,\ldots,x_{2n})
=\sum_{\pi\in\mathcal P_2(2n)}
\prod_{\{i,j\}\in\pi}|x_i-x_j|^{-2\Delta},\qquad S_{2n+1}=0.
\tag{19}
\]
Each pairing uses disjoint variable pairs, so \(2\Delta<3\) ensures local integrability even at coincidences. The functions are smooth away from coincidence and define tempered distributions. Continuity of \(Q_\Delta\) gives a Schwartz seminorm \(q\) with
\[
|S_{2n}(f_1,\ldots,f_{2n})|\le(2n-1)!!\prod_iq(f_i),
\]
providing the Gaussian regularity bound; the moment generating functional is entire. Euclidean invariance and symmetry are immediate. For separated translates of two Schwartz tests, the mixed covariance tends to zero by the Riemann-Lebesgue lemma applied to the integrable Fourier integrand. Wick expansion then proves clustering for arbitrary separated groups.

Finally every Euclidean Möbius map on its finite domain obeys
\[
|gx-gy|^2=\Omega_g(x)\Omega_g(y)|x-y|^2.
\]
Applying this identity to every pair in (19) gives exactly the problem's conformal transformation law, including inversion and special conformal transformations, at every admissible tuple. This construction satisfies the requested continuum OS, normalization, regularity, clustering and conformal conditions, while remaining Gaussian. It does not provide a nearest-neighbor Ising approximation and therefore does not refute the full problem.

An independent check of the reflected power-kernel range is [Neeb-Olafsson, Proposition 6.1](https://arxiv.org/pdf/1206.2039). Generalized free fields with continuous positive mass measures and conformal symmetry are studied directly by [Dütsch-Rehren, introduction and section 2.2](https://arxiv.org/pdf/math-ph/0209035). The proof above supplies the concrete parameters and full finite-image domain check needed here.

## Conditional spectral exclusion

There are two ways additional operator information could exclude the Gaussian counterexample. Both require a unitary conformal operator theory with a convergent \(\sigma\times\sigma\) operator product expansion (OPE), beyond merely naming the limiting random distribution and its off-diagonal correlators.

First, a generalized free field has bilinear primaries in this OPE with dimensions
\[
2\Delta+2n+\ell,\qquad n\ge0,\quad\ell=0,2,4,\ldots.
\]
In particular the lowest nonidentity even scalar has dimension \(2\Delta\) and unit-normalized OPE coefficient \(\sqrt2\). These statements follow by forming two-particle states from the conformal one-particle field; the lowest scalar is the normal-ordered bilinear, and the higher states add derivatives with even spin. A proved gap strictly above \(2\Delta\) for **every** nonidentity even scalar appearing in \(\sigma\times\sigma\) would exclude Gaussianity. Identifying one energy operator above \(2\Delta\) is insufficient, since another scalar could remain at \(2\Delta\).

Second, assume a conserved traceless spin-two primary \(T\), of dimension three and finite positive two-point coefficient \(C_T\), whose Ward identities implement translations and dilations on \(\sigma\). Those identities force
\[
\lambda_{\sigma\sigma\widehat T}=k_3\Delta/\sqrt{C_T}\ne0
\]
with a nonzero convention-dependent constant \(k_3\); see [Osborn-Petkou, equations (6.20), (7.3)-(7.4)](https://arxiv.org/pdf/hep-th/9307010). But the lowest spin-two primary in the generalized-free \(\sigma\times\sigma\) channel has dimension \(2\Delta+2>3\). Positivity and the convergent spectral expansion prevent cancellation of a dimension-three stress contribution. These assumptions therefore exclude Gaussianity. A stress tensor in a decoupled sector does not suffice unless it acts on \(\sigma\) through the Ward identity.

The finite-norm condition cannot be dropped casually. [Dütsch-Rehren, section 3, equations (3.6)-(3.8)](https://arxiv.org/pdf/math-ph/0209035) construct a singular stress-tensor quadratic form for generalized free fields, but its vacuum fluctuations are infinite and it is not a Wightman field. Also, the scalar bilinear above is a conformal/Wightman OPE state: the naive Euclidean Gaussian Wick square is a finite-variance random distribution only when \(4\Delta<3\), because its covariance is \(2|x-y|^{-4\Delta}\). The OPE argument should not be replaced by an unproved Euclidean Wick-square construction at larger exponents.

Neither a complete scalar gap nor such a finite-norm Ward stress tensor has been derived here from the specified critical lattice measure. The exact Ising lower-bound route (3) remains usable without either additional structure.

## Remaining target

The quantitative unresolved step is a positive limiting current connection probability such as (3), or the stronger separated-source condition (8), for this exact three-dimensional nearest-neighbor critical free state. Equation (10) states one sufficient pair of geometric moment estimates. A two-point power law, divergence of the bubble, an upper tree bound, a generalized-free-field unitarity bound, or approximate bootstrap data does not supply that lower bound.

The 2017 paper titled [Non-gaussianity of the critical 3d Ising model](https://arxiv.org/abs/1612.02436) computes its four-point diagnostic from conformal bootstrap data. Its rigorous inequality permits the Gaussian endpoint, so it is not a proof of (3) for the fixed lattice measure. The original [Aizenman geometric account, section 11](https://arxiv.org/pdf/2112.04248) explicitly leaves the three-dimensional current route unresolved and distinguishes a constructed nontrivial \(\phi^4_3\) theory from identification of critical Ising scaling limits. The later primary results inspected above add a two-point exponent restriction and extend Gaussianity in appropriate effective-dimension regimes; neither supplies the missing lower estimate.
