# Spectral-cutoff tubes and rotation with a Coulomb tail

Research date: 2026-10-04. Starting remote main: `0b4ca85cd156096becf814529095c4fbba936979`. Original obligation addressed: the Euclidean-symmetry component of O4. The fixed-power full limit, non-Gaussianity and special conformal covariance are not proved. Only the continuation unit is writable.

This note resolves the analytic obstruction left in [logarithmic-chain-insertions.md](logarithmic-chain-insertions.md) under the explicit hypotheses below. Spectral cutoffs have bounded products. Their errors on real point vectors are doubly exponentially small; the maximum principle propagates those errors to complex domains. The resulting scalar and vector limits, rather than unjustified products of unbounded operators, supply ordered tubes. A quantitative two-middle-insertion argument then gives angular growth `O((1+|b|) exp(3|b|))` and kills every nonconstant cubic angular mode.

The general implication is proved here. Its application to all lattice tangents remains separately conditional on inherited radiality, separated continuity and the full polynomial round-cone construction. Those entire predecessor chains have not been independently re-audited in this batch. In particular, the registry does not promote the all-tangent application to an unconditional new lattice theorem.

## 1. Precise hypotheses and conclusions

Use a regular moment functional with symmetric, translation-invariant, spin-flip-symmetric densities s_n in three dimensions, s_0=1. Each s_n is locally integrable and continuous on the configuration space of distinct points. Suppose all compact smooth moment forms are continuous, all coordinate reflections preserve the functional, and polynomial reflection positivity holds for the coordinate time directions. Assume cubic invariance, meaning invariance under signed coordinate permutations. For every even order assume

\[
0\le s_{2m}(x_1,\ldots,x_{2m})
\le\sum_{\pi\in\mathcal P_2(2m)}\prod_{\{i,j\}\in\pi}C_0(x_i-x_j).
\tag{1}
\]

The covariance C_0 is nonnegative, radial, nonincreasing in radius and locally integrable. Write

\[
A_0=\int_0^1 r^2C_0(r)\,dr<\infty,
\qquad C_0(r)\le A_\infty/r\quad(r\ge1).
\tag{2}
\]

On each coordinate-time polynomial OS Hilbert space assume the strongly continuous forward-time and transverse-space translations are represented by H>=0 and jointly commuting P, with vacuum Omega and **full polynomial spectral support** E>=|p|. Thus, for the same Hilbert space and all z in the round tube,

\[
Q(z)=\exp(-z^0H+i z^\perp\!\cdot P),\qquad
\mathfrak m(z)=\operatorname{Re}z^0-|\operatorname{Im}z^\perp|>0,
\qquad\|Q(z)\|\le1.
\tag{3}
\]

The combined spectral multiplier is meant in (3); it is holomorphic in operator norm locally inside the tube. Its derivative bounds follow by absorbing polynomial energy factors in the strict exponential margin. The round cone is an explicit hypothesis, not a consequence of covariance radiality alone. It is not inferred from the one-particle sector.

The canonical self-adjoint A_t from the preceding note is used in this same OS space. Its raw action on a positive-time smooth polynomial is point insertion at t/2 followed by translation through t. Its closure and the contact-normal-order identification were established without boundedness. No assertion below changes the Gaussian unboundedness counterexample in that note.

**Conclusions.** Under (1)--(3):

* Every strictly time-ordered s_n has a holomorphic continuation to the full ordered round tube. Positive-time point-cluster vectors have a holomorphic Hilbert-valued continuation and the exact polarized Gram identity.
* Every s_n is invariant under simultaneous rotations. The proof does not assume one-dimensional integrability of the covariance tail, exclusion of the Coulomb Gaussian tangent, or a uniform bound on A_t.
* If a full moment hierarchy has covariance `c delta_0+C_0 dx` and the Gaussian partial-contact expansion, its moment distributions inherit these rotations. If its law is determined by its moments, its law is Euclidean invariant as well.

These are implications about an already supplied hierarchy. They do not construct the specified Ising full limit. The argument never uses CJN coupling monotonicity, a Gibbs deconvolution or ordinary stochastic positivity of the regular hierarchy.

## 2. Uniform real point-vector tails

Let v(y) be the OS vector of a product of k fields at distinct positive-time points y_1,...,y_k. This vector exists: approximate each point by a smooth radial mollifier. Every term in the squared difference of two approximations is a separated s_(2k) value, since reflected and unreflected points have strictly opposite time signs. Separated continuity makes the approximations Cauchy. The polarized inner product is the corresponding separated reflected moment.

Assume for a family of such tuples that all positive time coordinates and all within-tuple distances are at least rho>0. The diameter of the family need not be bounded. Covariances between any two endpoint vertices in a reflected norm, or between an endpoint and the insertion chain, are bounded by a constant U_rho>=1, because their distance is bounded below uniformly. This follows from (2), radial monotonicity and boundedness of C_0 away from zero.

For `0<t<=1`, the special vertices of the norm of `A_t^N v(y)` lie at consecutive half-integer multiples of t. The previous chain estimate gives

\[
K_{t,N}\le96 A_0t^{-3}+4 A_\infty t^{-1}H_{2N},
\qquad 1+K_{t,N}\le B_t\log(e+N),
\quad 1\le B_t\le B_*(1+t^{-3}),
\tag{4}
\]

where B_* is fixed by C_0. It is harmless to take `B_t=B_*(1+t^(-3))` throughout. The factors t^(-3) arise from the actual local integral in (2), not from an assertion that r^(-3) is locally integrable.

At most 2k endpoint vertices choose a partner among the special vertices. The number of these choices is at most `(2N+2k)^(2k)`, including an overcount for endpoint--endpoint pairs. Their weights are at most `U_rho^(2k)`. Each remaining chain hafnian is at most a power of its maximum row sum. Adding 1 in (4) permits removed chain pairs without an inverse row factor. Hence, with a constant D_(k,rho) independent of t,N and y,

\[
\boxed{\|A_t^N v(y)\|^2
\le D_{k,\rho}(1+N)^{2k}
          [B_t\log(e+N)]^N.}
\tag{5}
\]

The vacuum is included with k=0. To justify the operator domain, first apply the preceding note's chain-domain construction to each smooth approximation of v(y). For every fixed N the chain images converge strongly, again by separated continuity of their Gram expressions. Closedness of A_t, applied successively from N=0 upwards, places v(y) in every power domain and identifies its powers with these point-chain limits. Thus (5) is a statement about the canonical self-adjoint operator, not about a second unchosen extension. Forward real time and real transverse translations of these point vectors are the corresponding translated point vectors.

Set `q=R^2/B_t`. Spectral Markov applied to (5) yields constants q_0,c>0, depending only on k,rho and C_0, such that for q>=q_0,

\[
\boxed{\|A_t1_{\{|A_t|>R\}}v(y)\|
\le\sqrt{B_t}\exp[-c\exp(q/16)].}
\tag{6}
\]

Also `||A_t v(y)||<=C_(k,rho) sqrt(B_t)`. Here is a direct choice argument for (6). Put `N=floor(exp(q/16))` and use

\[
\|A_t1_{\{|A_t|>R\}}v\|^2
\le R^{-2N}\|A_t^{N+1}v\|^2.
\]

For sufficiently large q, `log(e+N+1)<=q/8`; the right side is at most `D_(k,rho) (N+2)^(2k) B_t (q/8) 8^(-N)`. The fixed polynomial factor is eventually at most `2^N`, uniformly in t. Since `N>=exp(q/16)/2`, taking a square root proves (6), after changing c. This explains why a threshold uniform in t is available. The analogous unweighted tail bound follows from the same calculation.

## 3. Propagating small holomorphic errors

The following elementary lemma will be used for both scalar and Hilbert-valued functions.

**Propagation lemma.** Let D be a connected complex domain in C^d containing a real cube B, and let f be holomorphic with `||f||<=M` on D and `||f||<=m<=M` on B. On each compact K contained in D there is theta_K>0, depending on D,B,K but not f,m,M, for which

\[
\sup_K\|f\|\le M(m/M)^{\theta_K}.
\tag{7}
\]

For a Hilbert-valued f, apply the scalar statement to every unit dual vector and take the supremum; all constants are the same.

An elementary local proof avoids assuming a several-variable continuation theorem. Shrink B so a product of squares about it lies in D. In a single variable use an upper or lower rectangle whose bottom edge is an interval of B. For the upper rectangle `|x|<a, 0<y<T`, the harmonic function

\[
h(x,y)=\cos(\lambda x)
       {\sinh(\lambda(T-y))\over\sinh(\lambda T)},
\qquad\lambda={\pi\over2a},
\tag{8}
\]

vanishes on the sides and top and is between 0 and 1 on the bottom. The maximum principle for `log|f|` gives `|f|<=M(m/M)^h`. A smaller rectangle has a strictly positive lower bound on h. Repeat in each coordinate, keeping the other not-yet-continued coordinates real. This gives (7) on a complex neighborhood of the cube, with an exponent equal to a finite product of positive constants. Values on the real interval itself already satisfy the stronger original bound.

Continue to an arbitrary compact K by a finite chain of overlapping balls inside D. The three-circle estimate on each complex line through a ball center propagates smallness from radius r to radius 2r when radius 4r remains inside D; its exponent is 1/2. A finite cover of paths and of K leaves a positive product exponent. Zeros of f are treated by the usual upper-semicontinuous extension of log|f|. This proves (7) directly from the one-variable maximum principle.

The useful feature is that an error `exp[-c exp(R^2/B)]` remains summable after (7), however small a fixed theta_K is. Strong-resolvent convergence alone does not provide this statement.

## 4. Constructing the full ordered tubes by cutoff limits

Use the spectral truncation

\[
A_{t,R}=A_t1_{[-R,R]}(A_t),\qquad A_{t,R}^*=A_{t,R},
\qquad\|A_{t,R}\|\le R.
\tag{9}
\]

At fixed t>0 define

\[
F_{n,t,R}(\zeta)=
\langle\Omega,A_{t,R}
  Q(\zeta_1-t\nu)A_{t,R}\cdots
  Q(\zeta_{n-1}-t\nu)A_{t,R}\Omega\rangle
\tag{10}
\]

on `m(zeta_j)>t`, where nu is the selected time unit vector. These are holomorphic and bounded by R^n on the entire connected tube. This formula uses bounded operators only.

On a compact real cube with every time gap larger than t, the untruncated product is well-defined by Section 2: each successive real Q translates a point monomial, and the next A_t inserts a point separated from it. Its vacuum matrix element is exactly the separated moment. The mollified raw action identifies the point positions; common translation removes their initial t/2 shift.

For uniform estimates as t varies down to zero, choose the real gaps in a fixed cube bounded below by a positive number, and restrict t to less than half that number. Before each insertion the earlier point cluster then has a uniformly positive distance from the time plane. Thus the constants in (5)--(6) do not deteriorate with t. The rightmost input is the vacuum.

Telescope from right to left, putting only truncated factors to the left of the error and actual real point products to its right. Each error is `(A_(t,R)-A_t)v` for a real point vector, bounded by (6); every truncated factor to its left costs at most R. Consequently, for R large compared with sqrt(B_t),

\[
|F_{n,t,2R}-F_{n,t,R}|
\le C R^n\exp[-c\exp(R^2/(16B_t))]
\tag{11}
\]

uniformly on that real cube, whereas its global tube bound is `C R^n`. The same statement holds with Hilbert norm for the truncated cluster vectors

\[
V_{k,t,R}(z)=Q(z_1-t\nu/2)A_{t,R}
 \prod_{j=1}^{k-1}\bigl[Q(z_{j+1}-z_j-t\nu)A_{t,R}\bigr]\Omega,
\tag{12}
\]

on `m(z_1)>t/2` and `m(z_(j+1)-z_j)>t`. The factors in (12) are ordered from left to right in increasing j. Their global norm bound is R^k. In the telescope the leftmost prefix is a contraction and requires no unbounded-domain assertion.

Apply (7) to the differences along `R_j=2^j R_0`. On each complex compact set the resulting series is normally summable, since any polynomial in R_j is dominated by the retained double exponential. Thus (10) and (12) converge locally uniformly, respectively as scalar and Hilbert-valued holomorphic functions. At real arguments the limits are the original moments and real point vectors by the telescope.

For two t values, the limits agree on a nonempty real open subset of the intersection of their nested connected tubes. Holomorphic uniqueness on a maximal totally real slice makes them agree on the whole intersection. Taking the union over t down to zero gives

\[
\mathfrak m(\zeta_j)>0
\quad\text{and}\quad
\mathfrak m(z_1)>0,\ \mathfrak m(z_{j+1}-z_j)>0,
\tag{13}
\]

the full ordered scalar and vector tubes. Denote the resulting functions by s_n and V_k. There is no assumption that a complex Q preserves Dom(A_t), and no equality of maximal unbounded-product domains is claimed.

In particular, **finite spectral cutoffs are not assumed to preserve the heat-sandwich identity**. Even scalar truncations do not commute with a change of t. Independence of t was proved only after taking the holomorphic limits.

## 5. Gram identity and the lower-order endpoint norm

Let theta be the geometric time reflection, extended complex linearly. Joint spectral calculus gives `Q(w)^*=Q(-theta conjugate(w))`. At a common t,R the inner product of two vectors (12) is exactly (10) for the reflected tuple: the central prefixes combine to `Q(z_1-theta conjugate(w_1)-t nu)`. Every other gap is retained in the reversed reflected order. Passing to the established locally uniform limits proves

\[
\boxed{\langle V_k(w),V_k(z)\rangle
=s_{2k}(\theta\bar w_k,\ldots,\theta\bar w_1,z_1,\ldots,z_k).}
\tag{14}
\]

The central margin is at least `m(z_1)+m(w_1)>0`; thus the right side is in its scalar tube. This Gram identity has no leftover heat slack.

Choose a coordinate rotation plane containing nu. For a real, strictly positive-time ordered tuple y,

\[
\theta\overline{R_{ib}y}=R_{ib}\theta y,
\qquad
\mathfrak m(R_{ib}d)=d^0e^{-|b|}\quad(d\text{ real},\ d^0>0).
\tag{15}
\]

The second identity follows from `cosh(b)-|sinh(b)|=exp(-|b|)`; untouched transverse coordinates remain real. Suppose rotations of s_(2k) are already known on real configurations. Its reflected tuple in (14) remains in one ordered tube throughout a vertical angular strip about the imaginary axis. On the real interval the rotated moment is constant; holomorphic uniqueness therefore gives

\[
\boxed{\|V_k(R_{ib}y)\|=\|V_k(y)\|\quad(b\in\mathbb R).}
\tag{16}
\]

The same conclusion holds with a small real angular part, with the norm equal to the norm of the correspondingly real-rotated tuple. This uses only order 2k, not order 2k+2.

## 6. Two middle cutoffs, with a quantitative removal bound

Take a real configuration of n=2k+2 points in strict time order. Pick time-axis cuts c_L=a nu and c_R=b nu in the gaps immediately before and after the middle two points. Set

\[
\begin{split}
Y_L&=(\theta(x_k-c_L),\ldots,\theta(x_1-c_L)),\\
Y_R&=(x_{k+3}-c_R,\ldots,x_{2k+2}-c_R),\\
d_1&=x_{k+1}-c_L,\quad d_2=x_{k+2}-x_{k+1},\quad
 d_3=c_R-x_{k+2}.
\end{split}
\tag{17}
\]

Every displayed positive-time tuple is strictly ordered and every d_l has positive time component. For complex u in a sufficiently narrow vertical strip set g_l=R_u d_l and define the bounded-middle scalar

\[
\begin{split}
H_{t,R}(u)=\langle V_k(R_{-\bar u}Y_L),\ &
Q(g_1-t\nu/2)A_{t,R}Q(g_2-t\nu)A_{t,R}\\
&\cdot Q(g_3-t\nu/2)V_k(R_uY_R)\rangle .
\end{split}
\tag{18}
\]

The left vector is anti-holomorphic in u, so the inner product (antilinear in its first slot) is holomorphic. The **minus conjugate** in that vector is essential: `theta conjugate(R_(-conjugate(u))Y_L)=R_u theta Y_L`. Cut locations rotate with the original configuration through the connectors; they are not held real after continuation.

Assume order-2k rotations. Restrict the real angular part to `|Re u|<a_*`, where all real projected gaps and positive endpoint margins stay above a fixed gamma>0. Equation (16) bounds both endpoint-vector norms uniformly in the imaginary part and the real part of this strip, by a constant depending only on the initial configuration and subchart. Choose T=B+1 for a target height B>=0 and

\[
t=\min(1/2,\gamma/4)\,e^{-T}.
\tag{19}
\]

All connectors in (18) are contractions on the closed rectangle `|Re u|<=a_*, 0<=Im u<=T`, after choosing the real angular interval slightly inside the strict-gap interval. Hence

\[
|H_{t,2R}-H_{t,R}|\le C_xR^2
\tag{20}
\]

there, with C_x independent of B and R.

On the real bottom edge, fold the first and last real connectors into the endpoint vectors. They are point monomials with a uniform positive time margin and uniform pair separation, independent of t in (19). Their A_t-tail estimate (6) is therefore uniform. Since the middle connector is a contraction, writing the difference as the sum of the two changed insertions gives

\[
|H_{t,2R}-H_{t,R}|\le C_xR^2
       \exp[-c\exp(R^2/(16B_t))]
\tag{21}
\]

on that whole bottom edge, once `R^2>=q_0 B_t`. This uses weighted tails on real endpoint vectors and `||A_t v||<=C sqrt(B_t)`. No tail estimate on a moving complex vector is assumed.

Choose a fixed K_x large enough and put `R_j^2=K_x B_t4^j`. Absorbing the fixed constants in (21), its relative error is at most `exp[-exp(4^j)]`. In the rectangle the harmonic minorant (8), with `lambda=pi/(2a_*)`, gives at iB

\[
\theta_B={\sinh\lambda\over\sinh(\lambda(B+1))}
\ge(1-e^{-2\lambda})e^{-\lambda B}.
\tag{22}
\]

Using the smaller explicit lower bound is also sufficient. The maximum principle applied to each cutoff difference yields

\[
|H_{t,R_{j+1}}(iB)-H_{t,R_j}(iB)|
\le C_x B_t4^j\exp[-\theta_B\exp(4^j)].
\tag{23}
\]

It also supplies locally normal convergence inside the rectangle. On its real bottom the limit is the true moment by (6), and the same local propagation works across a small neighborhood of the real interval. Holomorphic uniqueness with the already constructed ordered s_n therefore identifies the limit throughout the rectangle with `s_n(R_u x)`. It does not identify an everywhere-defined unbounded operator product.

Here is the explicit summation estimate needed in (23): for `0<theta<=1`,

\[
1+\sum_{j\ge0}4^j e^{-\theta e^{4^j}}
\le5\bigl(1+\log(1/\theta)\bigr).
\tag{24}
\]

Put L=log(1/theta) and choose J minimal with `4^J>=2(1+L)`. The sum for j<J is at most `(8/3)(1+L)`. For j>=J, `theta exp(4^j)>=exp(4^j/2+1)>=4^j`, so the tail is at most `sum_(m>=1) m exp(-m)<1`. Including the initial 1 proves (24). Constants c in the exponent or a fixed rescaling of 4^j only change the final fixed constant.

The first cutoff costs at most `C_xR_0^2=C_xK_xB_t`. Equations (19), (22)--(24) and `B_t<=B_*(1+t^(-3))` now prove

\[
\boxed{|s_{2k+2}(R_{iB}x)|\le C_x(1+B)e^{3B}.}
\tag{25}
\]

The lower rectangle proves the same estimate for negative B. Unlike the old operator-norm proof, (25) uses polynomial growth of the cutoff norm balanced against **double-exponential** real-vector tails. An ordinary Gaussian tail would lose an inverse harmonic-measure factor and would not give this same exponent.

## 7. Angular gluing and all-order rotations

For a generic real configuration in a fixed coordinate plane, require that every planar pair displacement be nonzero and no two such displacements be orthogonal. These finitely many nonvanishing polynomial conditions define an open dense set. At each real angle, one of the two coordinate-time projections strictly orders every point: a tie for both projections would make two planar displacements orthogonal.

Strict projection intervals provide vertical angular strips. In each strip, every complexly rotated ordered gap has margin equal to its real projected gap times `exp(-|Im u|)`, by (15). Thus the scalar tubes from Section 4 continue s_n to that whole strip. Overlaps contain real intervals on which the functions are the same original moment, so they glue. Covering the real angular circle gives an entire function h_x(u), of period pi/2 by cubic invariance.

On a finite subcover the real gaps, endpoint separations and rectangle widths have uniform positive lower bounds. Apply (25) with each real-rotated configuration as center, keeping the appropriate minus-conjugated left vector in (18). The constants can be chosen uniformly on this finite cover. If order-2k rotations hold, then

\[
|h_x(\alpha+ib)|\le C_x(1+|b|)e^{3|b|}
\quad\text{for all real }\alpha,b.
\tag{26}
\]

For the Fourier coefficient of frequency 4l, shift its integration contour to height b. The bound is `C_x(1+|b|) exp(3|b|+4l b)`. Let b tend to the sign that makes `4l b` negative. Every coefficient with l nonzero vanishes, because 3<4. Thus h_x is constant.

Start with radial s_2=C_0 and iterate. Odd moments vanish. Separated continuity extends each rotation identity from generic configurations to every distinct-point configuration. The three coordinate-plane rotations generate SO(3), and the inherited reflections give O(3). This proves the entire regular hierarchy is Euclidean invariant.

The regular densities carry no diagonal measure and their Wick majorants are locally integrable: each covariance factor uses disjoint variable pairs. Therefore their full moment distributions, not just their separated restrictions, have these rotations. With a Gaussian contact expansion, each contact-pair anchor and each regular unmatched density is rotation invariant, so the same is true for the full hierarchy. Moment determinacy then transfers it to a supplied random-distribution law. No assertion of the existence or uniqueness of that supplied law at the target normalization is introduced here.

## 8. Dependencies, adversarial checks and exact scope

The self-adjoint insertion construction and its raw point-chain action come from [the preceding proof](logarithmic-chain-insertions.md), Sections 2--5. This note supplies the additional point-vector domain limit, the uniform real-family estimate (5), the weighted spectral tail (6), propagation lemma, cutoff tube construction, and full quantitative angular removal. The older bounded-insertion theorem is not used as an input for these steps.

Read-only predecessor locators at the starting commit, all under `research/critical-3d-ising-conformal-limit/`, are:

* `work/arbitrary-tangent-covariance.md` and `work/radial-mass-representation.md`, for the proposed tangent covariance hypotheses.
* `work/lattice-higher-point-convergence.md` and `work/higher-point-analyticity.md`, for the proposed separated representatives. Only separated continuity is assumed in the theorem here.
* `work/polynomial-round-cone.md`, especially its retained `work/polynomial-coordinate-cone.md` inputs, for the proposed full polynomial round spectrum. This batch read the round-cone statement and argument, but did not independently verify its entire coordinate-cone/delayed-Cauchy dependency chain.
* `work/higher-rotation-bootstrap.md`, Sections “A positive-half-space cluster vector” through “Uniform angular bound and induction”, for the earlier endpoint geometry. Equations (14)--(26) rederive the needed geometry without bounded insertions. The old note is method provenance, not a substitute for the new cutoff proof.
* `work/contact-moment-decomposition.md` and `work/compactness-route.md`, for the inherited contact and moment-determinacy framework. The contact OS reduction used to obtain A_t was reconstructed in the preceding note.

Self-review specifically checked the varying-t tail threshold, right-to-left telescoping on real point domains, Hilbert-valued rather than just scalar continuation, Gram identity without heat slack, the minus-conjugated left endpoint, rotation of the cuts, harmonic-measure loss at height B, and the order-independent exponent 3. Finite cutoffs are never used in a heat-sandwich identity. No independent-agent or proof-assistant certification is asserted.

[The checker](../checks/check_spectral_cutoff_rotation.py) and [its report](../output/spectral-cutoff-rotation-checks.json) cover finite rational chain/endpoint bounds, noncommuting truncated-product identities, exact rotation/reflection algebra, and labelled numerical checks of the harmonic and dyadic estimates. They do not verify an infinite-dimensional theorem or the missing lattice inputs. The written argument is the basis of the general implication.

**Route consequence.** The former Coulomb-tail ordered-product and rotation obstruction is removed under the stated hierarchy and round-cone hypotheses. The next audit must address the actual inherited round-cone and radiality inputs before treating all-tangent Euclidean symmetry as independently established in this continuation. Repeating spectral-cutoff estimates or a bounded-insertion search is not the next objective. Even an unconditional all-tangent rotation theorem would leave pure-power normalization, unique full convergence, the positive critical fourth defect and special conformal covariance unresolved.
