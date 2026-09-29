# Rotational invariance of the full hierarchy

Written 2026-09-29. Complete independent written reviews passed. The bounded point insertion theorem admits an induction that removes its restriction on correlation order. Rotational invariance of \(S_{2k}\) bounds the norms of two endpoint clusters under an imaginary rotation; only two bounded insertions remain between them. Their angular growth is below the first nonconstant cubic mode, independently of \(k\).

The conclusion is conditional on a contact-free tangent with the global covariance bound below. It does not construct the full pure-power limit, establish non-Gaussianity, or prove special conformal covariance.

## Statement and retained input

Use the hypotheses and conclusions of [the bounded point insertion theorem](point-operator-rotation.md), with covariance continuous away from zero and

\[
0\le C(x)\le A|x|^{-p},
\qquad x\ne0,\qquad 1<p<2.
\tag{1}
\]

Assume also that \(S_2(x,y)=C(x-y)\) is rotationally invariant. For the actual Ising tangents under consideration, this is already provided by [the covariance radiality theorem](arbitrary-tangent-covariance.md); for a hypothetical nonzero full pure-power limit it follows from [mirror radiality](mirror-radiality.md). All statements below concern that same field and its full polynomial OS spaces.

Then every moment distribution, every separated \(S_n\), and the random-distribution law are rotationally invariant. Together with the inherited translation and reflection symmetries, this supplies full Euclidean invariance.

Fix one coordinate time, denote its unit normal by \(\nu\), and write

\[
Q(z)=e^{-z^0H+i z^\perp\cdot P},
\qquad
\mathfrak m(z)=\Re z^0-|\Im z^\perp|.
\tag{2}
\]

The round polynomial spectrum gives \(\|Q(z)\|\le1\) when \(\mathfrak m(z)>0\). The bounded point note constructs self-adjoint \(T_t\) with

\[
\|T_t\|\le B t^{-p/2},
\qquad
Q(s\nu)T_tQ(s\nu)=T_{t+2s},
\qquad s\ge0.
\tag{3}
\]

It also identifies every ordered point correlation with a bounded product of these operators, and continues that product to the full ordered round tube. These are constructions in the same coordinate-time OS space; no rotation map between different OS spaces is assumed.

## A positive-half-space cluster vector

For ordered complex points \(z=(z_1,\ldots,z_k)\), require

\[
\mathfrak m(z_1)>0,\qquad
\mathfrak m(z_{j+1}-z_j)>0\quad(1\le j<k).
\tag{4}
\]

For sufficiently small \(t>0\), define

\[
V_t(z)=
Q(z_1-t\nu/2)T_t
\left(\prod_{j=1}^{k-1}
Q(z_{j+1}-z_j-t\nu)T_t\right)\Omega.
\tag{5}
\]

The factors are ordered from left to right in increasing \(j\). It suffices to choose \(t<2\mathfrak m(z_1)\) and \(t<\mathfrak m(z_{j+1}-z_j)\). All factors are bounded and the vector is jointly holomorphic on this domain.

For real points, the mollified construction in the bounded point note identifies (5) with the OS vector of their product. Independence of \(t\) also follows directly from (3): if \(0<s<t\), replace each \(T_t\) by \(Q((t-s)\nu/2)T_sQ((t-s)\nu/2)\). Adjacent heat factors merge with the intervening \(Q\)'s, the first half changes \(z_1-t\nu/2\) to \(z_1-s\nu/2\), and the last half acts trivially on \(\Omega\). Hence \(V_t(z)=V_s(z)\). This works equally for complex points; write the vector as \(V(z)\).

Let \(\vartheta\) denote geometric reflection of the chosen time coordinate, acting complex linearly. For two tuples \(w,z\) satisfying (4), the exact polarized Gram identity is

\[
\langle V(w),V(z)\rangle
=
S_{2k}(\vartheta\overline w_k,\ldots,
\vartheta\overline w_1,z_1,\ldots,z_k).
\tag{6}
\]

On the right use the indicated ordered-tube continuation. To verify the identity, choose a common sufficiently small \(t\), take the adjoint of (5), and combine the central factors:

\[
Q(w_1-t\nu/2)^*Q(z_1-t\nu/2)
=Q(z_1-\vartheta\overline w_1-t\nu).
\tag{7}
\]

Every remaining left gap is the corresponding reversed reflected conjugate of a \(w\)-gap. Thus the resulting scalar product is precisely the bounded \(2k\)-point product. Its central margin is positive because

\[
\mathfrak m(z_1-\vartheta\overline w_1)
\ge\mathfrak m(z_1)+\mathfrak m(w_1)>0.
\tag{8}
\]

This proves that the whole reflected tuple lies in the required ordered tube. Equivalently, (6) follows first for real \(w,z\) from the OS identity and then throughout the connected product domain by holomorphic continuation in \(z,\overline w\). In particular, no heat slack remains in the tuple on the right of (6).

## An invariant lower moment fixes the cluster norm

Fix a coordinate rotation plane containing the chosen time direction and write \(R_\theta\) for its complex rotation. Let \(y_1,\ldots,y_k\) be real, strictly positive-time ordered points. For real \(\beta\), the points \(z_j=R_{i\beta}y_j\) satisfy (4): a real displacement with positive time component \(a\) has round margin \(ae^{-|\beta|}\) after that imaginary rotation.

Complex conjugation and time reflection give the exact identity

\[
\vartheta\overline{R_{i\beta}y}
=R_{i\beta}\vartheta y.
\tag{9}
\]

Consequently (6) yields

\[
\|V(R_{i\beta}y)\|^2
=S_{2k}\!\left(
R_{i\beta}(\vartheta y_k,\ldots,
\vartheta y_1,y_1,\ldots,y_k)\right).
\tag{10}
\]

Suppose \(S_{2k}\) is already rotationally invariant on real separated configurations. Then the right side of (10) equals its value at \(\beta=0\), for every real \(\beta\). This continuation does not require genericity of the reflected tuple. Its real time coordinates are strictly ordered, and remain so on a small real angular interval around zero. Above that interval the ordered tube gives a holomorphic vertical strip containing the entire imaginary axis: each ordered gap has positive real time projection, and its margin after the imaginary part of the rotation is that projection times \(e^{-|\beta|}\). On the real interval, rotational invariance makes the function constant; the identity theorem makes it constant on the whole strip. Therefore

\[
\boxed{\quad
\|V(R_{i\beta}y)\|=\|V(y)\|,
\qquad \beta\in\mathbb R.
\quad}
\tag{11}
\]

## Two middle insertions

Set \(n=2k+2\) and take a real configuration \(x_1,\ldots,x_n\) in strict increasing order of the selected coordinate time. Choose cuts on the time axis,

\[
c_L=a\nu,\qquad c_R=b\nu,
\qquad
x_k^0<a<x_{k+1}^0,\qquad
x_{k+2}^0<b<x_{k+3}^0.
\tag{12}
\]

Define the two positive-time ordered endpoint tuples

\[
Y_L=(\vartheta(x_k-c_L),\ldots,
\vartheta(x_1-c_L)),\qquad
Y_R=(x_{k+3}-c_R,\ldots,x_{2k+2}-c_R),
\tag{13}
\]

and three real displacements with positive time components,

\[
d_1=x_{k+1}-c_L,\qquad
d_2=x_{k+2}-x_{k+1},\qquad
d_3=c_R-x_{k+2}.
\tag{14}
\]

Put \(g_\ell=R_{i\beta}d_\ell\), \(V_L=V(R_{i\beta}Y_L)\), and \(V_R=V(R_{i\beta}Y_R)\). The exact factorization is

\[
\begin{aligned}
S_{2k+2}(R_{i\beta}x)
=\langle V_L,\,
&Q(g_1-t\nu/2)T_t
Q(g_2-t\nu)T_t\\
&{}\cdot Q(g_3-t\nu/2)V_R\rangle .
\end{aligned}
\tag{15}
\]

For real points before continuation, expanding (5) verifies the identity: the left prefix combines with the first connector, the right prefix with the last, and each full consecutive point gap has exactly the subtraction \(t\nu\) required by the ordered product. The reconstructed points are the original \(x_j-c_L\); common translation removes \(c_L\). The polarized continuation leading to (6) proves the complex identity. The possibly nonreal transverse components of \(R_{i\beta}c_L\) and \(R_{i\beta}c_R\) are retained in the connectors; neither cut has been incorrectly held real after rotating the points.

There is a useful conjugation precision. If one verifies (15) by continuation in a general complex angle \(u\), its left vector must be \(V(R_{-\overline u}Y_L)\), while its right vector and connectors use \(R_u\). The inner product is then holomorphic in \(u\), since \(\vartheta\overline{R_{-\overline u}Y_L}=R_u\vartheta Y_L\). On the imaginary axis \(u=i\beta\), the left vector is exactly the \(V_L\) displayed in (15).

If \(\delta_\ell=d_\ell^0>0\), choose

\[
0<t<
e^{-|\beta|}\min(2\delta_1,\delta_2,2\delta_3).
\tag{16}
\]

All three \(Q\)'s in (15) are then contractions. The endpoint vectors exist using their own sufficiently small slack in (5); independence of that slack permits a common smaller choice when expanding the factorization. If that choice is \(s<t\), first rewrite each middle \(T_t\) as \(Q((t-s)\nu/2)T_sQ((t-s)\nu/2)\) using (3); the connector heat factors recombine and leave (15) unchanged. If order-\(2k\) rotations hold, (3), (11), and Cauchy–Schwarz give

\[
|S_{2k+2}(R_{i\beta}x)|
\le
\|V(Y_L)\|\,\|V(Y_R)\|\,B^2t^{-p}.
\tag{17}
\]

The angular growth exponent is thus \(p\), independently of the correlation order.

## Uniform angular bound and induction

Fix any coordinate rotation plane and an original generic configuration \(x\), in the sense used in [the bounded point note](point-operator-rotation.md#entire-simultaneous-angular-continuation): every planar pair displacement is nonzero, and no two such displacements are orthogonal. These conditions form an open dense set.

That note constructs, for every order, an entire function

\[
h_x(\theta)=S_{2k+2}(R_\theta x),
\tag{18}
\]

and proves its period \(\pi/2\) using cubic symmetry. The entire continuation does not require the order-dependent growth threshold. It uses the two coordinate-time choices in the selected plane, whose projection-tie sets are disjoint on a generic configuration.

The same finite angular cover makes (17) uniform in the real part of \(\theta\). Let \(\gamma>0\) be a uniform lower bound on the chosen projected pair gaps on each member of that cover, after taking finitely many smaller subintervals if necessary. At real angle \(\alpha\), sort \(R_\alpha x\) by the selected time and choose midpoint cuts in its two gaps flanking the middle points. Then \(2\delta_1,\delta_2,2\delta_3\ge\gamma\). Choose \(t=(\gamma/2)e^{-|\beta|}\) in (17).

The real reflected endpoint tuples in (10) remain uniformly separated. Within one side their distances are bounded below by the minimum original pair distance; across the reflection plane their time separation is at least \(\gamma\). The Ising pairing bound and (1), or continuity on each compact angular subchart, consequently bound both endpoint norms uniformly in \(\alpha\). Under the order-\(2k\) rotation hypothesis this gives

\[
|h_x(\alpha+i\beta)|\le C_x e^{p|\beta|},
\qquad \alpha,\beta\in\mathbb R.
\tag{19}
\]

Since \(p<2<4\), an entire \(\pi/2\)-periodic function with this bound is constant. Its coefficient \(c_\ell\) for \(e^{4i\ell\theta}\), after moving the integration contour to height \(b\), satisfies

\[
|c_\ell|\le C_xe^{p|b|+4\ell b}.
\tag{20}
\]

Sending \(b\) to the appropriate infinity kills every \(\ell\ne0\). This proves the order-\(2k+2\) rotation identity on generic real configurations. Continuity extends it to all separated configurations, and the three coordinate rotation planes generate \(SO(3)\).

Starting with the known rotational invariance of \(S_2\), induction proves this for every even order. Odd moments vanish by spin-flip symmetry. The endpoint norms use only lower-order invariance, so the induction is not circular.

## Moment distribution, law, and scope

The contact-free pairing domination from the bounded point note makes every moment measure absolutely continuous, with locally integrable density and no mass on collision diagonals. The separated rotation identities therefore hold for the full moment distributions. Tempered continuity extends their compact-test formulation to all Schwartz tests.

The Ising moment bound makes the random-distribution law determined by its full moment hierarchy; see [the moment-determinacy argument](compactness-route.md#moment-convergence-and-determinacy). Every real Schwartz evaluation has exponential moments of every order, and every finite real linear combination of evaluations is again such an evaluation. The rotation identities for all mixed moments therefore identify all finite-dimensional laws and the field law itself.

Full Euclidean invariance also transports polynomial reflection positivity to every affine plane. Indeed, an isometry mapping the original coordinate half-space to the desired half-space takes its polynomial observables and reflected products to the corresponding ones; invariance of the law identifies their expectations. Thus the original coordinate reflection-positive form proves the transported form is nonnegative.

For the fixed nearest-neighbor model, suppose a nonzero full pure-power limit with the moment convergence specified in the problem exists at \(\Delta\in(1/2,1)\). The covariance results already give a contact-free radial covariance \(C(x)=A|x|^{-2\Delta}\). Taking \(p=2\Delta\), this note proves rotational invariance of its entire moment hierarchy and law, without adding that symmetry as an assumption. In combination with the previously inherited properties, full Euclidean invariance is therefore automatic for such a hypothetical limit.

The global bound \(1<p<2\) remains a hypothesis of this version. Tangents with only an \(O(|x|^{-1})\) far-field bound are not automatically covered, because the summable-chain construction of \(T_t\) still needs an integrable tail. The later [Euclidean tangent theorem](euclidean-tangent-field.md) extends this proof to a summable radial envelope and combines a new selector with an exact Coulomb Gaussian alternative. It thereby constructs one Euclidean-invariant field tangent unconditionally. Neither theorem proves full-limit existence, a non-Gaussian witness, or a special conformal transformation law.

## A covariance-only rotation defect

There is also a consequence that does not assume convergence of the full field law. Suppose only that the covariance of the problem's prescribed pure-power fields \(\Phi_a\), at a fixed \(\Delta\in(1/2,1)\), converges as \(a\downarrow0\) for every pair of Schwartz tests to a finite nonzero covariance form. The [homogeneous covariance bridge](homogeneous-spectral-density.md) and mirror radiality identify that covariance with \(A|x-y|^{-2\Delta}\). The uniform variance and pairing bounds give tightness and convergence of all moments along any convergent field subsequence by [the compactness theorem](compactness-route.md).

Every such field limit therefore has the same global contact-free covariance and satisfies the present theorem. Consequently, for every fixed \(m\), rotation \(R\), and real Schwartz tests \(f_1,\ldots,f_m\), putting \(f_j^R(x)=f_j(Rx)\) gives

\[
\lim_{a\downarrow0}
\left(
\mathbb E\prod_{j=1}^m\Phi_a(f_j^R)
-
\mathbb E\prod_{j=1}^m\Phi_a(f_j)
\right)=0.
\tag{21}
\]

If this failed, a sequence with a nonzero defect would have a further convergent field subsequence; its moment convergence and rotation-invariant limit would force the defect to vanish, a contradiction. This proves a rotation identity at every fixed moment order under full covariance convergence. It does not show that different subsequential field laws have identical moments or that the full field limit exists.

The infinitesimal version follows by the same argument. For example, put \(Bf(z)=z_1\partial_2f(z)-z_2\partial_1f(z)\), and let \(B_a\) replace each derivative by its centered mesh-\(a\) difference on the smooth test before lattice restriction. As in [the bounded point note, equations (26)–(28)](point-operator-rotation.md#application-and-remaining-gap), \(B_af-Bf=O(a^2)\) in every Schwartz seminorm. Uniform moment bounds make this replacement negligible. Differentiating each tangent's continuous multilinear rotation identity and applying the subsequence argument gives, at every fixed order,

\[
\lim_{a\downarrow0}
\sum_{i=1}^m
\mathbb E\left[
\Phi_a(B_af_i)\prod_{j\ne i}\Phi_a(f_j)
\right]=0.
\tag{22}
\]

Both (21) and (22) also hold with the corresponding joint cumulants in place of joint moments, because each fixed cumulant is a finite polynomial in lower moments. The fourth-order signed current cancellation in the cited note remains a consequence, now within an all-order hierarchy of tested rotation identities.

## Conformal-flow limitation

The induction does not directly extend by replacing imaginary rotations with imaginary special conformal transformations. An individual positive-time point stays in the positive round tube under that flow, but any pair of distinct positive-time points reaches a parameter where its difference belongs to no strict ordered round tube for any real time axis.

Fix a real unit normal \(\nu\), and write \(x^0=\nu\cdot x\). For real \(\tau>0\), define

\[
k_{i\tau\nu}(x)
=\frac{x-i\tau\nu|x|^2}{D_x(\tau)},
\qquad
D_x(\tau)=1-\tau^2|x|^2-2i\tau x^0.
\tag{23}
\]

If \(x^0>0\), its denominator never vanishes. Writing \(x=(x^0,x^\perp)\), direct calculation gives

\[
\mathfrak m(k_{i\tau\nu}(x))
=\frac{x^0}{1+2\tau|x^\perp|+\tau^2|x|^2}>0.
\tag{24}
\]

Nevertheless, let \(x\ne y\) with \(x^0,y^0>0\), and set

\[
\tau_*^2
=\frac{x^0+y^0}{x^0|y|^2+y^0|x|^2}>0.
\tag{25}
\]

At this parameter, \(\Im(D_xD_y)=0\). Both factors have strictly negative imaginary part. More explicitly, if \(D_x=a-ih\), \(D_y=b-ik\), with \(h,k>0\), vanishing of the product's imaginary part gives \(ak+bh=0\), and hence \(D_xD_y=-(k/h)(a^2+h^2)<0\).

Using the complex bilinear square, the elementary Möbius distance identity gives

\[
\bigl(k_{i\tau_*\nu}(x)-k_{i\tau_*\nu}(y)\bigr)^2
=\frac{|x-y|^2}{D_x(\tau_*)D_y(\tau_*)}<0.
\tag{26}
\]

The identity follows by expanding the two rational expressions in (23); no covariance property of a field is involved. Write their difference as \(u+iv\), with real \(u,v\). Equation (26) says \(u\cdot v=0\) and \(|v|>|u|\). Therefore, for every real unit normal \(e\),

\[
(e\cdot u)^2+(e\cdot v)^2\le|v|^2.
\tag{27}
\]

A strict round-tube gap for that normal would require \(e\cdot u>|v-e(e\cdot v)|\), contradicting (27) after squaring. Reversing the pair does not help. Thus neither a different ordering nor a different real OS time direction repairs this pair's gap at \(\tau_*\). Sums of strict round-tube gaps remain strict, so embedding this pair as nonadjacent points in a larger ordered tuple cannot avoid the obstruction.

This is a precise obstruction to transporting the ordered cluster vectors globally along imaginary special conformal flow. It is not a counterexample to conformal covariance, and it does not rule out a larger analytic continuation or another argument using the now-established Euclidean symmetry. In particular, the rotational induction above has not proved inversion or special conformal invariance.

The later [shifted-cut calculation](conformal-cut-defect.md) gives a distinct obstruction inside the existing tube: the weighted one-endpoint norm is not preserved, and an explicit reflected four-point tuple has a conformal discriminant forbidden for every real Euclidean configuration. Thus a common complex Möbius map cannot in general identify the shifted endpoint norm with any real reflected norm, even before the domain boundary reached above.

## Review

Two independent collaborating reviewers, the compactness team, and the research lead read and passed the complete proof. Additional focused checks verified the four- and six-point product expansions. The review covered the polarized Gram identity, reflection-conjugation formula, general-angle left-vector convention, exact cut translations, heat-slack cancellation, uniform angular induction, and the moment-distribution and law conclusions. The covariance-only consequences through (22), including the affine-plane reflection positivity and the distinction from uniqueness of subsequential laws, received separate complete written reviews from the compactness review branch and the research lead. No existence, non-Gaussianity, or special conformal conclusion is asserted.

The conformal-flow limitation (23)–(27) received complete written reviews from an independent collaborator, the compactness reviewer, and the research lead. These checked the individual-point margin, the universal pair parameter, the negative bilinear square, and the obstruction for every real time normal, retaining its restriction to the direct ordered-tube transport argument.
