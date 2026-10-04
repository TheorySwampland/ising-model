# Coordinate cones suffice: a direct symmetry route for every Ising tangent

Research date: 2026-10-04. Pinned remote before publication: `0b4ca85cd156096becf814529095c4fbba936979`. Original obligation: the Euclidean-symmetry component of O4. This note reconstructs the coordinate-cone and basic tangent inputs needed below, then removes two unnecessary hypotheses from the spectral-cutoff route: a full round spectral cone and an already radial covariance. The predecessor is read-only. The earlier cutoff proof, checker and report are restored byte-for-byte from the pending conversation package; their historical hypothesis statements are not rewritten.

**Result proved by the argument below.** Every subsequential law of the critical free nearest-neighbour Ising field on Z^3 normalized by susceptibility, or by one fixed positive smooth smear, is Euclidean invariant. Its polynomial reflection positivity consequently holds for every affine plane. No Coulomb-tangent exclusion, covariance uniqueness, scaling exponent, or one-dimensional tail integrability is assumed. There is also a full-sequence vanishing of each fixed smeared rotation defect in the normalized lattice family, without a convergence rate.

This is a theorem about the already normalized tangent class, not the target pure-power full limit. O1--O5 remain open as complete obligations: in particular the specified final field has not been constructed, and no positive critical fourth defect or special conformal covariance is proved. This batch uses written proofs, source checks, self-review and finite regressions; no independent-agent or proof-assistant certification and no literature-priority claim is made.

## 1. Proof map and exact dependency change

The [pending spectral-cutoff proof](spectral-cutoff-rotation.md) obtains scalar and Hilbert-valued ordered tubes and an angular bound from double-exponential real point-vector tails. It assumes a radial covariance and the full polynomial round cone. The present proof makes three changes.

* Replace the round margin by the smaller, polyhedral margin `m_1(z)=Re z^0-|Im z^1|-|Im z^2|`. The coordinate spectral bounds `H>=|P_1|,|P_2|` make its translation multiplier contractive. A rotation in the time/first-space plane has zero imaginary second-space coordinate, so its margin is still exactly `d^0 exp(-|b|)`.
* Replace radial monotonicity by the nonradial bound `0<=C_0(x)<=A E(|x|)`, where `E(r)=r^(-3)` for `0<r<=1` and `E(r)=r^(-1)` for `r>=1`. Local integrability of the ACTUAL C_0 is separate; the majorant E is not locally integrable. This bound is enough for every chain and endpoint estimate.
* Begin the two-middle-insertion induction at order zero, `s_0=1`, with both endpoint vectors equal to the vacuum. This proves rotations of s_2 rather than importing radiality as a base case.

Sections 2--4 verify the required inputs without the predecessor's `arbitrary-tangent-covariance.md`, `radial-mass-representation.md`, `polynomial-round-cone.md`, or `lattice-higher-point-convergence.md`. The last file is unnecessary because the present theorem concerns moment distributions of field-law tangents, not pointwise convergence of raw lattice higher correlations. The coordinate-cone and separated-analyticity arguments are reconstructed below; earlier versions are method provenance, not black-box certification.

The primary inputs used are the finite current/GKS pairing recursion; the lattice MMS comparison and transverse spectral representation and sliding-scale susceptibility bound from Aizenman--Duminil-Copin, arXiv:1912.07973v4, Section 5; the bounded operator-valued Hankel representation in Neeb--Olafsson, arXiv:1206.2039v2, Proposition 3.1 and Remark 3.2(b); and the strong-Schwartz-dual tightness theorem of Bierme--Durieu--Wang, arXiv:1706.09326v1, Lemma 5.2 and Theorem 5.1. Exact source scopes and read-only blob locators are in [the source record](../input/sources/axial-cone-tangent-rotation.json). Neither disputed CJN coupling monotonicity nor any four-dimensional Gaussian-limit theorem is used.

## 2. The coordinate cone, with the nontrivial reflection labels retained

Here work with ANY stationary random field with finite continuous polynomial moments, cubic symmetry and polynomial reflection positivity for the coordinate and diagonal site mirrors. No covariance radiality or Wick bound is needed for this section.

For a coordinate time n, forward translations on positive-half-space polynomials are contractions. Indeed, if `f(t)=||tau_(tn) B||_OS^2`, reflection-positive Cauchy--Schwarz gives `f(t)^2<=f(0)f(2t)`, while ordinary stationarity gives `0<=f(t)<=E|B|^2`. Dyadic iteration gives `f(t)<=f(0)`, including null vectors. Symmetry, positivity and moment continuity give a strongly continuous semigroup `exp(-tH)`, H>=0. Transverse translations are commuting unitaries with generators P. The joint spectral theorem applies on the whole polynomial OS completion.

Fix a compact-test polynomial B with supports inside a ball of radius R, take its finite cubic orbit (B_g), and set

\[
 C_B(x)_{gh}=\mathbb E[\overline{B_g}\,\tau_x B_h].
 \tag{1}
\]

This bounded continuous matrix covariance obeys `C_B(theta_n x)=U_n C_B(x)U_n`, where U_n is the permutation involution on orbit labels. For A>2R the OS vectors `tau_(An/2)B_g` have a finite positive matrix spectral measure M_(B,A) with

\[
 U_nC_B(A+t,y)=\int e^{-tE+ip\cdot y}\,dM_{B,A}(E,p),
 \qquad t\ge0,\quad E\ge0.
 \tag{2}
\]

Keeping U_n is essential for general polynomials. It need not commute with the spectral matrix. No rotated identification of OS spaces occurs.

For m>0 multiply C_B by the scalar Yukawa kernel `G_m(x)=exp(-m|x|)/(4 pi |x|)`. The product is L^1 because C_B is bounded. Its delayed reflected positivity follows from the Gram tensor product with the reflection-positive Yukawa kernel. Put `h_m(t,p)=int exp(-ip.y) C_B(t,y)G_m(t,y) d^2y`. Then

\[
 \|h_m(t,p)\|\le {K_B\over2m}e^{-m|t|},
 \qquad
 U_nh_m(A+t,p)=\int e^{-tE}\,dM_A(E,p).
 \tag{3}
\]

The second identity follows from transverse Fourier localization of the delayed reflected form and the bounded matrix Hankel representation. Its finite positive matrix measure is supported on E>=m: a positive scalar polarization having mass below m would contradict the first estimate at large t. Localization gives positivity first in integrated p; continuity of h_m extends it to every p. Constants are uniform in real transverse p. The source representation is applicable to a bounded Hankel-positive matrix function, not just to a scalar covariance already known to be positive definite on the whole line.

The full Fourier transform F_m(q,p) has two holomorphic normal branches, on Re q>0 and Re q<0. Splitting the t integral at plus/minus A gives

\[
 F_m(q,p)=W_A(q,p)
 +e^{-iqA}U_n\int{dM_A(E,p)\over E+iq}
 +e^{iqA}\int{dM_A(E,p)\over E-iq}U_n,
 \tag{4}
\]

where W_A is entire and is the integral over -A<=t<=A. In either half-plane,

\[
 \|F_m(q,p)\|\le C_{B,m,A}e^{A|\operatorname{Im}q|}
                       (1+|\operatorname{Re}q|^{-1}).
 \tag{5}
\]

This holds for each allowed normal, with its own U_n, uniformly in all other real momentum coordinates.

For an orthogonal pair of allowed normals, write positive coordinates as q_1=e^a, q_2=e^b. For 0<alpha<pi/2 choose L>A tan(alpha) and damp by

\[
 \exp[-L(e^a+e^b)-(a^2+b^2)].
 \tag{6}
\]

Equation (5) now gives a uniform L^2 bound on separately shifted a- and b-lines of heights up to alpha. At large positive Re a, `-L cos(Im a)+A|sin(Im a)|<0`; at negative infinity the factor `1+exp(-Re a)/cos(alpha)` is absorbed by the Gaussian. The same calculation applies to b. Contour shifting and Plancherel bound the real two-variable Fourier transform with weight `exp(2 alpha max(|xi|,|eta|))`, after shrinking alpha if necessary. Fourier inversion therefore gives joint holomorphy for `|Im a|+|Im b|<alpha`. Dividing by (6) and increasing alpha gives the logarithmic diamond

\[
 q_1,q_2\text{ in the right half-plane},\qquad
 |\arg q_1|+|\arg q_2|<\pi/2.
 \tag{7}
\]

The untouched momentum is real. Different dampings agree on the positive real quadrant and hence on their overlaps.

Choose time e_0, spatial e_1, real p>0, and the diagonal normals `(e_1+e_0)/sqrt(2)` and `(e_1-e_0)/sqrt(2)`. Their momenta are `(p+q)/sqrt(2)` and `(p-q)/sqrt(2)`. For q=x+iy with |x|<p, (7) is equivalent to `y^2<(p+x)(p-x)`, namely |q|<p. It gives ONE disk continuation across the upper and lower imaginary cuts. It matches (4) from Re q>0 on 0<q<p and from Re q<0 on -p<q<0. Thus the two branches, not just one of them, have the same continuation.

Across q=iE, 0<E<p, W_A and the denominator E'-iq are analytic. The jump in the other Cauchy transform is therefore zero. Stieltjes inversion applied to matrix polarizations, with the invertible left factors `exp(-iqA)U_n` retained, gives `M_A((0,p),p,u)=0`. In particular a nonzero positive matrix mass cannot be hidden by a change of orbit labels. Spatial reflections and exchange of transverse coordinates give support in `E>=max(|p_1|,|p_2|)` for the regularized joint measure.

For precision about fibers and removal of regularization, with `omega_m(k)=sqrt(|k|^2+m^2)` the positive shell measure is

\[
 d\nu_{m,A}(E,p)={e^{-A\omega_m(p)}\over2\omega_m(p)}
       \delta_{\omega_m(p)}(dE){d^2p\over(2\pi)^2},
 \qquad M_{B,m,A}=M_{B,A}*\nu_{m,A}.
 \tag{8}
\]

At fixed p the fiber equals the integral against M_(B,A)(dE,dk) with weight `exp(-A omega_m(p-k))/(2 omega_m(p-k))` and energy shifted by omega_m(p-k). This bounded weight for m>0 identifies (3) and gives the transverse density; positivity turns the fiber conclusion into a joint-measure conclusion.

If tr M_(B,A) had positive mass on a compact set `E<|p_j|-delta`, choose m sufficiently small and a positive-mass shell neighborhood in (8) with `E'<delta/4` and `|p'_j|<delta/4`. The convolution would still have positive mass violating the coordinate cone. Contradiction. No assertion that the shell approaches a delta measure is needed. Forward time shifting a polynomial vector multiplies its spectral measure by a strictly positive factor exp(-2tE), so does not change its support. Shifting an arbitrary compact positive-time polynomial sufficiently far lets (2) apply. Density then proves on the full OS space

\[
 \boxed{H\ge |P_1|,\quad H\ge |P_2|.}
 \tag{9}
\]

In particular

\[
 Q(z)=e^{-z^0H+i z^1P_1+i z^2P_2},\qquad
 \|Q(z)\|\le1\quad\text{if}\quad
 m_1(z):=\operatorname{Re}z^0-|\operatorname{Im}z^1|-|\operatorname{Im}z^2|>0.
 \tag{10}
\]

The combined multiplier is norm-holomorphic locally inside this tube; energy-polynomial derivatives are absorbed by its strict margin. Equation (9) does NOT imply the full round cone. For example (E,p_1,p_2)=(1,1,1) satisfies (9) but is outside E>=|p|. The new rotation proof uses (10), not a falsely enlarged domain.

## 3. Basic tangent input without radiality or a selected scale

For the prescribed critical free state put

\[
 G(x)=\mathbb E\sigma_0\sigma_x,\quad q(n)=G(ne_1),\quad
 \chi_N=\sum_{|x|_\infty\le N}G(x),\quad
 Y_N(f)={\sum_x\sigma_x f(x/N)\over\sqrt{N^3\chi_N}}.
 \tag{11}
\]

All claims in this section hold for every field-law tangent of (11). No field-limit uniqueness is assumed.

**Moments and finite mirrors.** The finite switching recursion gives the Wick bound on each labelled spin tuple, also with repetitions: remove repeated pairs, or use the equal-site pairing summand if the selected source repeats. Expanding nonnegative weights and then taking absolute values gives `E|Y_N(f)|^(2k)<=(2k-1)!![E Y_N(|f|)^2]^k`. A fixed positive compact plateau has bounded variance: its support contains O(N^3) sites and the covariance sum is bounded by `C N^3 chi_(CN)`, while the sliding-scale bound controls chi_(CN)/chi_N at fixed C. Partitioning space into N-sized cubes and using covariance Cauchy--Schwarz gives a uniform Schwartz envelope bound for all tests. The characteristic functionals consequently obey `|E exp(iY_N(f))-E exp(iY_N(g))|<=C p(f-g)` for one common Schwartz seminorm p. Lemma 5.2 and Theorem 5.1 of Bierme--Durieu--Wang, arXiv:1706.09326v1, give tightness and subsequential law convergence in the STRONG dual S′, not just convergence of finitely many evaluations. The normalization is nondegenerate: the plateau-pair lower comparison in Section 6 gives a positive uniform smear variance, and the fourth-moment bound makes this variance pass to a law limit. All moments are uniformly integrable along any law-convergent subsequence, and all mixed moments converge there. The same bounds give exponential moments for each linear combination of smeared fields and hence moment determinacy. The already constructed nonzero tangent class is not enlarged by assuming moment convergence as a separate premise.

Continuum translations follow by replacing any real shift by lattice shifts and using the common Schwartz covariance seminorm. Cubic symmetry passes exactly. Each coordinate or diagonal site plane separates nearest-neighbour edges: its integer normal-coordinate numerator changes by at most one across an edge, so no edge joins the two open half-spaces. In a reflection-symmetric finite free volume, conditional on plane spins the halves are independent and reflection-identical. The reflected expectation of a complex polynomial is therefore an expected absolute square. Pass to the critical free state and then to the field tangent with tests strictly on one side. This gives the FULL polynomial finite-mirror hypotheses of Section 2, not only linear reflection positivity.

**Off-origin covariance and the envelope.** Only the following published bounds are needed from arXiv:1912.07973v4, whose stated scopes include d=3:

\[
 q(|x|_1)\le G(x)\le q(|x|_\infty),\quad q\text{ nonincreasing},
 \qquad {\chi_M\over M^2}\le C{\chi_N\over N^2}\quad(M\ge N\ge1).
 \tag{12}
\]

The fixed beta_c factor in Theorem 5.6 is absorbed in C. This theorem includes beta=beta_c. The positive transverse spectral representation is used only for finitely supported transverse tests and through inequalities uniform as beta approaches beta_c.

For completeness the additive gradient bound is reconstructed, avoiding the suspicious relative ratio in the displayed (5.45) of that source. Write x=(n,x_perp), n=|x|_infty>=2, and `v_j=G(j,x_perp)`, `w_j=q(j)+v_j`. The transverse test `(delta_0+delta_(x_perp))/sqrt(2)` gives `w_j=int exp(-js)dmu(s)` with positive measure. MMS makes q and v nonincreasing and v_j<=q(j). Since `exp(-js)(1-exp(-s)) <= (2/j)exp(-floor(j/2)s)`,

\[
 0\le v_j-v_{j+1}\le {4\over j}q(\lfloor j/2\rfloor).
 \tag{13}
\]

For a transverse coordinate k=x_i, the diagonal planes with equations y_1+y_i=n+k and y_1-y_i=n-k successively reflect x-e_1 to x+e_i and x+e_i to x+e_1. The origin is on the required side in both comparisons; at zero offset symmetry gives equality. Hence `G(x-e_1)>=G(x+e_i)>=G(x+e_1)`, and similarly for -e_i. Applying (13) at n-1,n proves

\[
 |G(x\pm e_i)-G(x)|\le {16\over n}q(\lfloor n/4\rfloor).
 \tag{14}
\]

A cube of radius proportional to r is contained in |y|_1<=r, so (12) gives `q(r)<=C chi_r/r^3` for r>=1. Positivity of chi and (12) therefore give, at lattice points with m=|x|_infty,

\[
 {N^3G(x)\over\chi_N}\le
 \begin{cases}C(N/m)^3,&1\le m\le N,\\ C N/m,&m\ge N.\end{cases}
 \tag{15}
\]

Using (14) on an annulus rN<=|x|_infty<=RN gives a uniform Lipschitz bound for interpolants of N^3G(x)/chi_N. Arzela--Ascoli provides local uniform subsequential convergence off zero. The positive covariance measures `C_N=chi_N^(-1) sum_x G(x) delta_(x/N)` have uniformly bounded mass on compact sets by (12). Along a further subsequence they converge vaguely; the local uniform interpolants identify their off-origin limit. Thus every tangent covariance has the form

\[
 C=c\delta_0+C_0(x)\,dx,\quad c\ge0,\quad C_0\ge0,
 \quad C_0\in L^1_{\rm loc},\quad C_0\text{ locally Lipschitz off zero},
 \quad C_0(x)\le A\mathcal E(|x|).
 \tag{16}
\]

Here `E(r)=r^(-3)` at r<=1 and `E(r)=r^(-1)` at r>=1, and constants absorb norm equivalence. The actual local integrability follows from finite limiting measure mass; it does not follow from the r^(-3) majorant. No radiality has been proved or used. The covariance identification follows by writing the smeared covariance as the integral of `N^(-3)sum_x f(x/N)g(x/N+z)` against C_N. Uniform compact mass and Schwartz tail bounds justify the Riemann limit.

## 4. Separated continuity and contact reduction, with their proofs exposed

These are the only further tangent facts required by the insertion construction. They follow before any rotations.

**Separated analytic representatives.** Fix distinct real centers, a strict allowed-mirror cut L|R with projection gap gamma>0, and mollify each field by a radial unit bump of radius epsilon. Reflect the left cluster and move the right cluster slightly toward the cut to obtain two positive-half-space polynomial vectors A_1,A_2. The matrix `H_ab(t)=E[(Theta A_a) tau_(tn) A_b]` is Hankel-positive for t>=0. Its diagonal entries are bounded uniformly in t and small epsilon: internal center separations stay positive, reflected cross separations are at least a fixed fraction of gamma, and (16) and Wick domination bound every pairing. Contacts contribute zero on these separated supports. The bounded matrix Hankel theorem therefore continues this whole-cluster translation holomorphically into a half-plane with an epsilon-independent bound on a disk about the real configuration.

If three independent allowed normals strictly order all centers, their nested cut translations and common translations form a basis for all point displacements. On a small real cube in these coordinates the one-variable holomorphic disks yield Chebyshev coefficient bounds `|a_nu|<=B R^(-nu_j)` for every j. Taking their minimum gives `|a_nu|<=B R^(-|nu|/d)`, where d is the finite number of coordinates. The tensor series is a uniformly bounded joint holomorphic germ in a smaller product ellipse, independent of epsilon.

At a projection-tie configuration p, let V be the span of all strict cut directions and common translations there. If x_a and x_b have equal i-th coordinates but differ in coordinate j, the allowed diagonal normal e_i+e_j gives a strict cut separating them; moving the upper cluster changes their i-coordinate difference. Hence p+V is contained in none of the finitely many coordinate-projection tie hyperplanes. Choose a nearby generic q=p+s_0 in p+V. The preceding cut arguments give partial holomorphy on a fixed complex V-ball at p with the complementary real variables y as parameters, uniformly bounded in epsilon. The generic point gives a joint germ near s_0 with exponential decay of the Chebyshev coefficients in y.

Here is the required propagation, not an assumption of generic-density continuity. Choose the V-ball of radius R_0, with |s_0|<R_0/8. For |s|<R_0/16 restrict a y-Chebyshev coefficient to the line `s_0+zeta(s-s_0)`. On |zeta|<=4 it is bounded uniformly because the argument stays within 7R_0/8. On |zeta|<=r, with r>0 fixed sufficiently small, it has bound `B_1 R^(-|nu|)` from the generic germ. The three-circle bound at zeta=1 gives `B_0^(1-alpha)B_1^alpha R^(-alpha|nu|)`, with `alpha=log(4)/log(4/r)>0`. The Chebyshev series converges jointly near p. Montel compactness and the distributional convergence of tensor mollifications identify a unique analytic representative at every separated configuration. This argument is precisely the needed content of the predecessor's higher-point note and has been rechecked here; quantitative higher-point lattice convergence is not imported.

**Gaussian pair contacts.** For even n, the finite GKS and switching recursion, including repeated labels, give the measure inequality

\[
 0\le S_n-S_2^{12}S_{n-2}^{\widehat{12}}
 \le\sum_{j=3}^n S_2^{1j}S_{n-2}^{\widehat{1j}}.
 \tag{17}
\]

It passes first to limiting measures on disjoint variable blocks, by moment convergence and Wick local bounds. Only then restrict it to x_1=x_2. Every Wick pairing on the right places labels 1 and 2 in distinct covariance factors, whose anchor marginals are diffuse; it has zero mass on this diagonal. Thus the restriction is `c delta_12 S_(n-2)`. Wick domination similarly excludes triple collisions. Iteration over exact disjoint-pair equality strata proves

\[
 S_n=\sum_{\pi\text{ partial pairing}}c^{|\pi|}\delta_\pi s_{R_\pi},
 \qquad
 0\le s_{2m}\le\sum_{\pi\in\mathcal P_2(2m)}\prod_{\{i,j\}\in\pi}C_0(x_i-x_j).
 \tag{18}
\]

The density s_n is the separated analytic representative just constructed and is locally integrable by this Wick bound: distinct factors use disjoint variable pairs. It is not assumed to define an ordinary positive probability law after deconvolution.

For compact tests set `W_c=exp[-(c/2)sum_(i,j)(int f_i f_j) partial_i partial_j]` on polynomials. On reflected and unreflected strict half-space supports there are no cross contacts, so

\[
 L_0((\Theta P)Q)=L((\Theta W_cP)(W_cQ)).
 \tag{19}
\]

W_c is triangular and invertible, and commutes with translations and cubic reflections. It therefore gives a unitary between the regular and full polynomial OS spaces. The whole-space coordinate cone (9) transfers through this unitary. It also intertwines a new point insertion at t/2 with a previously existing polynomial translated through t, because these supports are disjoint. This is the only contact removal needed. Neither ordinary positivity of the regular hierarchy nor an independent white-noise decomposition is used.

## 5. Cutoff rotations with a nonradial envelope and the coordinate cone

Work now on the regular OS space with (16), (18), separated continuity, and (10). All statements in this section are about that same space.

**Insertion domain and tails.** For a positive-time smooth polynomial define `T_(t,epsilon)P=X(eta_epsilon(.-t nu/2)) tau_t P`. Reflection and stationarity give symmetry and `||TP||^2=<P,T^2P>`, which proves null descent. In the norm of its N-th power the special centers lie on a chain of length 2N with spacing t. For 0<t<=1 and epsilon<t/8, their covariance row is bounded using (16) by

\[
 K_{t,N}\le32 A t^{-3}+4A t^{-1}H_{2N},
 \qquad 1+K_{t,N}\le B_t\log(e+N),\quad B_t\le B_*(1+t^{-3}).
 \tag{20}
\]

To obtain the first term use `2sum_(k>=1) A(kt/2)^(-3)<=32At^(-3)`; the long-distance part is harmonic. For endpoint smears, integrate the ACTUAL locally integrable C_0 at possible internal collisions and use its bounded envelope at separated pairs. The pairing recursion bounds a chain hafnian by its maximal row sum to the number of pairs. At most twice the fixed polynomial degree endpoints choose chain partners. Consequently

\[
 \|T_{t,\epsilon}^N P\|^2\le C_{P,t}(1+N)^{2d}[B_t\log(e+N)]^N.
 \tag{21}
\]

Radiality has not entered. Mixed Gram limits of finite point chains exist by separated continuity and the actual integrable endpoint-pair majorants. Adjoin these limits to the polynomial domain and define insertion by shifting the chain length. The identity `||Tv||^2=<v,T^2v>` passes through the limits and makes the shift well-defined on null equivalence classes. This dense invariant domain consists of entire analytic vectors by (21). The deficiency-vector argument applied to the entire series `sum (is)^nT^nv/n!` gives a unique self-adjoint closure A_t. This reuses the proved analytic-vector construction with the explicit envelope replacement, not an assumption that the old radial theorem applies unchanged.

For point endpoint tuples with time margin and pair separation at least rho>0, the same proof has a constant D_(k,rho) independent of t, the tuple diameter, and N:

\[
 \|A_t^N v(y)\|^2\le D_{k,\rho}(1+N)^{2k}[B_t\log(e+N)]^N,
 \quad
 \|A_t1_{|A_t|>R}v(y)\|\le\sqrt{B_t}
                 \exp[-c\exp(R^2/(16B_t))].
 \tag{22}
\]

The vacuum k=0 is included. For the second estimate use spectral Markov with `N=floor(exp(R^2/(16B_t)))`, as in the preceding cutoff proof; the threshold for R^2/B_t depends only on k,rho and A. Point-vector power domains follow successively by closedness of A_t after mollified Gram convergence. These arguments use no uniform Hilbert-unit-ball estimate.

**Ordered polyhedral tubes.** Set `A_(t,R)=A_t 1_{[-R,R]}(A_t)`. Use exactly the bounded scalar and cluster-vector products (10), (12) of the preceding cutoff note, replacing EVERY round margin by m_1. Their global bounds remain R^n and R^k, because (10) here supplies contractions. On a fixed real cube of separated ordered gaps, right-to-left telescoping has only actual real point vectors to the right of the error. Equation (22) gives a double-exponentially small error, while the truncated factors on its left cost only powers of R.

For clarity about continuation, a bounded holomorphic error small on a real cube propagates to every compact subset of a connected complex domain as `M(m/M)^theta`, theta>0: use the rectangular harmonic minorant in one coordinate, repeat in all coordinates, then a finite chain of three-circle disks. This works for Hilbert-valued functions by scalar duality. Applying it to successive cutoffs R,2R gives normally summable errors. It constructs holomorphic scalar functions and Hilbert vectors on the FULL ordered m_1-tubes. Independence of t follows from equality on real open subsets after the cutoff limit. The reflected Gram identity holds first for bounded products and then for their limits. No finite-cutoff heat-sandwich identity or complex invariance of an unbounded domain is asserted.

**Start at the vacuum.** For a coordinate-plane rotation R_(alpha+ib) and a real vector d, put y=R_alpha d. With the selected time coordinate y^0>0, the untouched transverse coordinate has zero imaginary part. Therefore

\[
 m_1(R_{ib}y)=y^0(\cosh b-|\sinh b|)=y^0e^{-|b|}.
 \tag{23}
\]

This is the same margin as in the round proof on these particular configurations. The m_1-margin is superadditive, so all reflected Gram tuples and rotated cut connectors still lie in the required tubes.

For n=2 take TWO EMPTY endpoint clusters, V_0=Omega, and real cuts before x_1 and after x_2. Choose both cuts along the chosen time axis with a positive gap. The three connectors are d_1=x_1-c_L, d_2=x_2-x_1, d_3=c_R-x_2. The two-middle-cutoff expression is

\[
 \langle\Omega,Q(R_u d_1-t\nu/2)A_{t,R}
 Q(R_u d_2-t\nu)A_{t,R}Q(R_u d_3-t\nu/2)\Omega\rangle.
 \tag{24}
\]

The outside multipliers act on the invariant vacuum. Its global rectangle bound is R^2; its real-bottom differences have the weighted vacuum tails (22). Thus the same quantitative maximum-principle proof applies WITHOUT any assumed rotations of s_2.

More generally, if order 2k is already rotation invariant, its reflected Gram identity fixes the norms of the two k-point endpoint vectors under imaginary rotation. The left endpoint uses `V_k(R_(-conjugate(u))Y_L)`, not the wrong plus-conjugate; reflection turns it into the desired holomorphic tuple. The two remaining middle factors give a bound C_x R^2 independent of imaginary height. All cut locations rotate in the connectors.

For target height B choose a rectangle of fixed positive real width 2a and height B+1, and `t=t_0 exp(-(B+1))` small enough for (23). Its harmonic minorant at iB is at least `c_a exp(-lambda_a B)`. On cutoff scales `R_j^2=K B_t4^j`, propagation and (22) give differences bounded by

\[
 C_x B_t4^j\exp[-\theta_B\exp(4^j)],\qquad
 \theta_B\ge c_a e^{-\lambda_a B}.
 \tag{25}
\]

The elementary estimate `1+sum_(j>=0)4^j exp(-theta exp(4^j))<=5(1+log(1/theta))` for 0<theta<=1 gives

\[
 |s_{2k+2}(R_{\alpha+ib}x)|\le C_x(1+|b|)e^{3|b|}.
 \tag{26}
\]

It holds starting at k=0. This uses only the growth B_t=O(t^(-3)); small harmonic measure costs a logarithm, not its inverse. The scalar limit is identified with the already constructed polyhedral-tube moment by holomorphic uniqueness from real configurations.

On a generic real configuration, planar pair displacements are nonzero and no two are orthogonal. At every real angle one of the two coordinate-time projections strictly orders all points, so the ordered polyhedral tubes glue into an entire angular function. A finite real-angle cover makes (26) uniform in alpha. Cubic symmetry makes this function pi/2-periodic. Shifting the contour of its frequency-4l Fourier coefficient gives a bound `C_x(1+|b|)exp(3|b|+4l b)`. All l!=0 coefficients vanish because 3<4. First this proves rotations of s_2 from k=0; induction then proves rotations at every even order. Odd orders vanish. Separated continuity extends the identities to all distinct configurations.

Restoring (18), its diffuse contact-pair anchors and regular densities are all rotation invariant. The identities therefore hold on the full moment distributions, including collisions. Moment determinacy gives invariance of the field law. Translation and cubic reflections supply the whole Euclidean group. Conjugating an inherited coordinate reflection by a Euclidean isometry transports polynomial reflection positivity to every affine plane.

## 6. Exact lattice consequence and what remains open

The preceding sections verify every required hypothesis for each field-law tangent of (11), using the declared finite and primary inputs. The round-cone and radial-mass chains are bypassed, not silently certified. The claimed Euclidean symmetry now has this separate direct proof.

The result also covers arbitrary meshes and fixed-smear variance normalization. Put N=floor(1/a), so aN tends to one. The one-smear variance is comparable to N^3 chi_N: the upper bound was used above; the lower bound follows by restricting pairs to a plateau cube so that each displacement in a fixed smaller cube has at least cN^3 possible anchors, and comparing susceptibilities at fixed factors using (12). The ratio of normalizations stays between positive constants. Along any field subsequence take a further subsequence where this ratio converges. The test replacement f(aN .) -> f is harmless by the common Schwartz seminorm. The limit is a positive scalar multiple of a tangent in (11), and hence is Euclidean invariant. The same argument does not prove a pure-power amplitude.

For fixed Schwartz tests f_1,...,f_n and R in SO(3), define the smeared rotation defect

\[
 D_N(R)=\mathbb E\prod_iY_N(f_i\circ R)
                 -\mathbb E\prod_iY_N(f_i).
 \tag{27}
\]

Then D_N(R)->0 along the FULL sequence N. Otherwise tightness and uniform moments would give a subsequence with a limiting nonzero defect, contrary to the proven invariance of its field-law tangent. Equicontinuity of the compact rotation action on Schwartz tests and the uniform multilinear moment bounds in fact give `sup_(R in SO(3))|D_N(R)|->0`. This is qualitative asymptotic isotropy, not a quantitative lattice mesh estimate or uniqueness of the tangent law.

There is also a tested infinitesimal version. With `L_ij=x_i partial_j-x_j partial_i`,

\[
 \sum_{r=1}^n\mathbb E\left[Y_N(L_{ij}f_r)
                 \prod_{s\ne r}Y_N(f_s)\right]\longrightarrow0.
 \tag{28}
\]

To prove it, take field subsequential limits for these fixed Schwartz tests and differentiate the invariant limiting moment form, which is continuous multilinear. It is NOT obtained by differentiating a merely uniform sequence of small functions D_N.

No O4 completion for the requested final field is claimed: that field is still missing at the prescribed fixed-power normalization and full-sequence quantifiers. O1/O2, positive critical fourth defect O3, and special conformal covariance O5 remain independent missing tasks. No normalizing amplitude, exponent, critical connected-four-point lower bound, or conformal Ward identity follows from (27)--(28).

## 7. Verification and route decision

The [checker](../checks/check_axial_cone_rotation.py) tests lattice mirror separation, the additive-gradient reflection geometry, exact coordinate/round-cone distinctions and planar complex margins, delayed matrix-Cauchy residues with noncommuting label involutions, contact normal ordering, and the vacuum base-case algebra. It records exact symbolic/rational checks separately from any numerical diagnostics. The [report](../output/axial-cone-rotation-checks.json) also records the reproduced pending spectral-cutoff report. Finite tests support the indicated identities; the spectral measure, holomorphic continuation and infinite-dimensional conclusions rest on the written proof.

Self-review specifically searched for a lost orbit involution, one-sided rather than two-sided Cauchy continuation, an invalid positivity claim for the regular hierarchy, a substituted round tube, use of radiality before proving it, a nonuniform t-threshold, a missing vacuum base case, and differentiating unquantified convergence. These are addressed in the respective sections. The primary representation and lattice bound scopes were checked online; the larger predecessor archive was not declared audited by those checks.

This closes the named all-tangent Euclidean-symmetry gap of the challenger via weaker inputs. Do not spend the next batch strengthening insertion estimates. Return effort to a native positive fourth defect, or the separate scale-normalization/uniqueness problem. The exact model's original CFT conjunction remains unresolved.
