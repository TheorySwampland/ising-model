# A bounded point insertion and conditional higher rotation

Written 2026-09-29. Complete independent written reviews passed. Under a global covariance power bound with exponent \(1<p<2\), the Ising pairing inequality constructs a bounded heat-sandwiched point insertion on each coordinate-time OS Hilbert space. The full round spectral cone then gives ordered point tubes with a sharp enough growth bound to prove rotational invariance of \(S_n\) whenever \(np/2<4\). In particular, this proves four-point rotations for every hypothetical full pure-power limit in the range posed by the problem. It does not prove existence of that limit, all-order rotational invariance, or special conformal covariance.

The subsequent [endpoint-cluster bootstrap](higher-rotation-bootstrap.md) removes the order restriction under the same global covariance hypothesis and proves rotation invariance of the full hierarchy and law. The direct bound proved below remains the initial step; existence, non-Gaussianity, and special conformal covariance remain unresolved.

## Statement and retained input

Let \(\Phi\) be a real stationary random tempered distribution with continuous tempered moment distributions of every order. Assume cubic invariance, spin-flip symmetry, full polynomial reflection positivity for the coordinate and diagonal mirrors, and the Ising pairing inequality. Suppose its covariance is contact-free and has a representative continuous away from zero and satisfying the global bound

\[
0\le C(x)\le A|x|^{-p},\qquad x\ne0,
\qquad A>0,\quad 1<p<2.
\tag{1}
\]

The pairing inequality means that, on nonnegative test functions, every even moment measure is nonnegative and bounded by the sum over products of its paired covariance measures. In the present contact-free setting the latter have locally integrable densities: each variable belongs to just one pair and \(p<3\). Thus all even moment measures have locally integrable densities, with no contribution on a collision diagonal. On the configuration space of distinct points their representatives \(S_n\) are real analytic by [finite-mirror analyticity](higher-point-analyticity.md). We use that already proved result, but assume no continuous rotation symmetry of \(S_n\).

For any coordinate time, let \(\mathcal H\) be the polynomial OS Hilbert space, \(\Omega=[1]\) its vacuum, and

\[
\tau_{sn}=e^{-sH},\qquad
U_y=e^{iy\cdot P},\qquad s\ge0,
\tag{2}
\]

its forward time and transverse translation operators. The [round cone theorem](polynomial-round-cone.md) gives joint spectral support \(E\ge|k|\) on this entire space. Consequently \(e^{-zH+iy\cdot P}\), defined as a combined joint spectral multiplier, is a bounded holomorphic operator with norm at most one whenever \(\Re z>|\Im y|\).

The conclusions are:

* For every \(t>0\), there is a bounded self-adjoint heat-sandwiched point insertion \(T_t\), with \(\|T_t\|\le B t^{-p/2}\), where \(B\) depends only on \(A,p\). It satisfies \(e^{-sH}T_te^{-sH}=T_{t+2s}\).
* Every strictly time-ordered \(n\)-point function has a joint continuation to its full ordered round tube, with bound \(B_n d^{-np/2}\), where \(d\) is its minimum tube margin.
* For every integer \(n\ge1\) with \(np/2<4\), \(S_n\) is invariant under simultaneous rotations of all insertion points.

The construction produces \(T_t\) directly. It makes no assertion that an unsandwiched point-field operator exists. The global tail in (1), rather than only its short-distance singularity, is essential to the proof below.

## Mollified insertion on the polynomial domain

Fix a nonnegative radial \(\eta\in C_c^\infty(\mathbb R^3)\), of integral one and supported in the unit ball. Put \(\eta_\varepsilon(x)=\varepsilon^{-3}\eta(x/\varepsilon)\) and \(X_\varepsilon(x)=\Phi(\eta_\varepsilon(\cdot-x))\). Radiality makes the mollifier invariant under every coordinate-time reflection, without using rotational invariance of the field.

Write \(\mathcal D\) for the algebra of polynomials in fields smeared with smooth compact tests supported strictly in the positive time half-space. Before quotienting its OS null space, define

\[
T_{t,\varepsilon}A
=X_\varepsilon(tn/2)\,\tau_{tn}A,
\qquad 0<\varepsilon<t/8.
\tag{3}
\]

This maps \(\mathcal D\) to itself. With inner product \(\langle A,B\rangle_{\rm OS}=\mathbb E[(\Theta A)B]\), reflection followed by translation by \(tn\) gives

\[
\langle T_{t,\varepsilon}A,B\rangle_{\rm OS}
=\langle A,T_{t,\varepsilon}B\rangle_{\rm OS}.
\tag{4}
\]

Indeed, reflection places the special mollifier at \(-tn/2\) and shifts \(\Theta A\) by \(-tn\); the translation moves these to \(tn/2\) and \(\Theta A\). The radial mollifier keeps the same shape. In particular, writing \(T=T_{t,\varepsilon}\),

\[
\|TA\|_{\rm OS}^2
=\langle A,T^2A\rangle_{\rm OS}
\le\|A\|_{\rm OS}\,\|T^2A\|_{\rm OS}.
\tag{5}
\]

All terms are finite ordinary moments. If \(A\) is OS-null, (5) proves that \(TA\) is null, so \(T\) descends to the quotient without assuming boundedness.

## A power estimate from a summable chain

The \(N\)-th power is an exact algebraic expression:

\[
T^NA
=\left(\prod_{j=0}^{N-1}X_\varepsilon((j+1/2)tn)\right)
\tau_{Ntn}A.
\tag{6}
\]

In its squared OS norm, the \(2N\) special centers lie at the consecutive half-integer times from \(-(N-1/2)t\) to \((N-1/2)t\). For two such centers at distance \(kt\), the mollifier supports are at least \(kt-2\varepsilon\ge kt/2\) apart. Hence their paired covariance is at most \(2^p A(kt)^{-p}\). The sum of covariance weights in every row of this finite chain is at most

\[
K_t=2^{p+1}A\zeta(p)t^{-p}.
\tag{7}
\]

This is finite precisely because the global temporal tail is summable, \(p>1\), and is uniform in \(N\) and \(\varepsilon<t/8\). Every even subset of chain vertices has hafnian at most \(K_t^{r/2}\), where \(r\) is its number of vertices: select one vertex, sum the weight of its possible partner using (7), and induct on the remaining vertices.

Let \(d\) be the maximum degree of the fixed polynomial \(A\). In every expanded term of \(\|T^NA\|^2\), the reflected and unreflected copies of \(A\) provide at most \(2d\) endpoint factors. The following bounds control their pairings uniformly in \(N,\varepsilon\).

* Choose a fixed nonnegative smooth compact envelope for the absolute value of every endpoint test function. Positivity of the even moment measure allows the absolute value of each expanded term to be bounded using these envelopes and the Ising pairing inequality.
* Endpoint–chain covariances are uniformly bounded. Every endpoint test is a positive distance from its original time plane. After translation to an endpoint of the chain, its time distance from every special mollifier is at least \(t/2+\delta-\varepsilon\), for some fixed \(\delta>0\). Bound (1) and the envelope's integral then apply independently of \(N,\varepsilon\).
* Endpoint–endpoint covariances are uniformly bounded by covariance Cauchy–Schwarz and translation invariance. Each envelope has a finite variance by local integrability of \(|x|^{-p}\). Reflection does not change that variance.
* At most \(2d\) endpoint factors can choose a partner among the \(2N\) special vertices. There are at most a constant times \((1+N)^{2d}\) such choices, including all choices of pairings among the remaining endpoints. Removing these selected special vertices leaves an even chain subset, controlled by (7).

In each Wick pairing its covariance integrals factor across disjoint pairs, so these bounds also cover coincident endpoint integration variables. The bounded number of omitted chain pairs changes only a constant depending on \(A,t\). Expanding the finitely many monomials of \(A\) therefore gives

\[
\|T^NA\|_{\rm OS}^2
\le C_{A,t}(1+N)^{2d}K_t^N,
\qquad N\ge1,
\tag{8}
\]

where \(C_{A,t}\) is independent of \(\varepsilon<t/8\). Terms of odd total degree vanish by spin-flip symmetry.

Iterate (5). For every \(k\ge1\),

\[
\|TA\|_{\rm OS}
\le\|A\|_{\rm OS}^{1-2^{-k}}
\|T^{2^k}A\|_{\rm OS}^{2^{-k}}.
\tag{9}
\]

For a nonnull \(A\), substitute (8) and let \(k\to\infty\). The fixed constant and the polynomial in \(2^k\) disappear after taking the indicated roots. Together with null descent, this proves

\[
\|T_{t,\varepsilon}\|\le\sqrt{K_t}
=B t^{-p/2},
\qquad B=(2^{p+1}A\zeta(p))^{1/2}.
\tag{10}
\]

The operator consequently has a unique bounded extension from the dense polynomial quotient to \(\mathcal H\). Its symmetry makes that extension self-adjoint.

## Removing the mollifier

Fix \(A\in\mathcal D\). The three inner products in

\[
\|(T_{t,\varepsilon}-T_{t,\varepsilon'})A\|^2
\tag{11}
\]

have two special insertions near the distinct points \(-tn/2\) and \(tn/2\), and endpoint tests translated to the two sides beyond times \(-t\) and \(t\). All special-to-special and special-to-endpoint separations are uniformly positive. Outside the endpoint collision diagonals, the real-analytic representatives of the moment distributions therefore make every such integrand converge to the same point-insertion integrand as \(\varepsilon,\varepsilon'\downarrow0\).

There is an integrable majorant independent of these mollifiers. In each Wick term, every pair involving a special insertion has uniformly bounded covariance by the preceding separations. Each remaining endpoint–endpoint pair is bounded by a constant times \(|x-y|^{-p}\), integrated against fixed compact envelopes. The pairs use disjoint variables, so the product is integrable for \(p<3\). The moment measure has no diagonal part, as observed after (1). Dominated convergence proves that (11) tends to zero.

The uniform bound (10) extends this Cauchy limit from the dense domain to a strong operator limit on all of \(\mathcal H\):

\[
T_t=\operatorname*{s-lim}_{\varepsilon\downarrow0}T_{t,\varepsilon},
\qquad T_t^*=T_t,\qquad
\|T_t\|\le B t^{-p/2}.
\tag{12}
\]

For \(s\ge0\), the raw expression (3) gives the exact identity \(e^{-sH}T_{t,\varepsilon}e^{-sH}=T_{t+2s,\varepsilon}\). Passing to strong limits yields

\[
e^{-sH}T_te^{-sH}=T_{t+2s}.
\tag{13}
\]

Thus \(T_t\) is a consistent bounded heat-sandwiched point insertion. One can also define its spatial translate \(U_yT_tU_{-y}\). No unsandwiched point-field operator is needed in what follows.

## The full ordered point tube

Fix real points in strict increasing order of the chosen coordinate time. By stationarity, use their consecutive differences

\[
\zeta_j=(\zeta_j^0,\zeta_j^\perp),\qquad 1\le j<n.
\tag{14}
\]

For a fixed \(t>0\), define the product

\[
F_t(\zeta)=
\left\langle\Omega,
T_t\left(\prod_{j=1}^{n-1}
e^{-(\zeta_j^0-t)H+i\zeta_j^\perp\cdot P}T_t\right)
\Omega\right\rangle,
\tag{15}
\]

where the factors are ordered from left to right in increasing \(j\). For real \(\zeta_j\) with \(\zeta_j^0>t\), this is the original \(S_n\). To check the identity without presupposing point operators, first replace each \(T_t\) by \(T_{t,\varepsilon}\). Applying the raw algebraic formula from right to left yields precisely the product of the \(n\) mollified fields with those consecutive differences, with the first point at time \(t/2\) and spatial position zero. Its vacuum expectation is the mollified moment. Translation invariance removes this base point, and strong convergence of the bounded factors and separated-point moment convergence let \(\varepsilon\downarrow0\).

The round cone makes each combined exponential in (15) a holomorphic contraction on

\[
\mathcal T_t=
\{\zeta:\Re\zeta_j^0-t>|\Im\zeta_j^\perp|
\text{ for all }j\}.
\tag{16}
\]

These are connected convex domains. Holomorphy follows directly from joint functional calculus: on a compact subdomain the multiplier and every derivative are controlled by a polynomial in \(E\) times \(e^{-cE}\), using \(|k|\le E\). Products with the bounded \(T_t\)'s are consequently jointly holomorphic. For two choices \(t,t'>0\), the domains are nested, and the products agree on the real open ordered set in their intersection by the preceding identity. Uniqueness for holomorphic functions on a connected domain, using this open subset of its maximal totally real slice, makes them agree throughout the intersection.

Their union is the full ordered round tube

\[
\mathcal T=
\{\zeta:d(\zeta):=
\min_j(\Re\zeta_j^0-|\Im\zeta_j^\perp|)>0\}.
\tag{17}
\]

For \(n\ge2\), choose \(t=d(\zeta)/2\) in (15). Equations (10)–(12) and the contraction property give

\[
|S_n(\zeta)|\le B^n 2^{np/2}d(\zeta)^{-np/2}.
\tag{18}
\]

There is no restriction on real spatial differences or imaginary time differences. Permuting labels gives the analogous tube for every strict time ordering. The order-one moment is identically zero.

## Entire simultaneous angular continuation

Fix a coordinate plane spanned by \(e_i,e_j\), and let \(R_\theta\) be its complex rotation. First restrict to the open dense set of separated real configurations \(x=(x_1,\ldots,x_n)\) for which every planar pair displacement is nonzero and no two planar pair displacements are orthogonal:

\[
v_{ab}=\pi_{ij}(x_a-x_b)\ne0,
\qquad v_{ab}\cdot v_{cd}\ne0
\quad(a<b,\ c<d).
\tag{19}
\]

This excludes finitely many proper polynomial zero sets. Define the two projection gaps

\[
g_i(\alpha)=\min_{a<b}|e_i\cdot R_\alpha(x_a-x_b)|,
\qquad
g_j(\alpha)=\min_{a<b}|e_j\cdot R_\alpha(x_a-x_b)|.
\tag{20}
\]

Their zero sets are disjoint. A simultaneous zero would give a planar pair displacement parallel to the \(j\)-axis and another parallel to the \(i\)-axis after the same rotation, contradicting (19). Compactness therefore gives

\[
\delta_x:=\min_{\alpha\in[0,2\pi]}
\max\{g_i(\alpha),g_j(\alpha)\}>0.
\tag{21}
\]

At every real angle choose one of these two coordinate-time axes with gap at least \(\delta_x\). On a small real interval about that angle, the chosen ordering persists and its gap remains at least \(\delta_x/2\). Finitely many such intervals cover a real period; use their translates to cover the real line.

Each interval supplies a holomorphic function on the entire vertical angular strip above it, by the ordered tube just proved. Indeed, write \(\theta=\alpha+i\beta\) and let \((a,b,c)\) be any consecutive real displacement in that interval's chosen order, after applying \(R_\alpha\). If the time is the \(i\)-coordinate, \(a>0\), and

\[
R_{i\beta}(a,b,c)
=(a\cosh\beta-i b\sinh\beta,
b\cosh\beta+i a\sinh\beta,c).
\tag{22}
\]

Its tube margin is exactly \(a(\cosh\beta-|\sinh\beta|)=ae^{-|\beta|}\). For the \(j\)-coordinate time the same computation uses \(b>0\) and gives \(be^{-|\beta|}\). Consequently these strips retain a margin at least \((\delta_x/2)e^{-|\beta|}\) for every finite \(\beta\).

On a nonempty overlap of two strips, both holomorphic functions equal the same original Euclidean \(S_n(R_\alpha x_1,\ldots,R_\alpha x_n)\) on the real interval. This includes overlaps with different chosen time axes or label orderings; it uses only the symmetry of the ordinary moment distribution under permutation of its labels. The one-variable identity theorem glues the strips to a single entire function

\[
h_x(\theta)=S_n(R_\theta x_1,\ldots,R_\theta x_n).
\tag{23}
\]

The right side at nonreal angles denotes this continuation, not an assumed covariance identity. No spacelike commutativity or continuous rotation symmetry was invoked in the gluing.

The finite angular cover and (18) give a uniform global growth bound

\[
|h_x(\alpha+i\beta)|\le C_x e^{np|\beta|/2},
\qquad \alpha,\beta\in\mathbb R.
\tag{24}
\]

Real cubic symmetry gives \(h_x(\alpha+\pi/2)=h_x(\alpha)\); the identity theorem extends this period to complex angles. Let \(c_k\) be its Fourier coefficient for \(e^{4ik\theta}\). Shifting its integral to height \(b\) gives

\[
|c_k|\le C_x e^{(np/2)|b|+4kb}.
\tag{25}
\]

For \(k>0\) send \(b\to-\infty\), and for \(k<0\) send \(b\to+\infty\). When \(np/2<4\), every \(k\ne0\) has \(c_k=0\). The continuous periodic function \(h_x\) is therefore constant on the real line, and then on the complex plane by the identity theorem.

This proves simultaneous rotations in the selected coordinate plane on the dense set (19). Continuity of \(S_n\) on configuration space extends the identity to every separated real configuration. Applying the argument in all three coordinate planes, whose rotations generate \(SO(3)\), proves the stated rotational invariance. Since the moment measures are absolutely continuous and their collision diagonals have zero mass by the domination following (1), the same rotations hold for the full moment distributions and smeared moments.

## Application and remaining gap

Suppose the exact nearest-neighbor model has the nonzero full pure-power field and moment limit requested in the problem, at some \(\Delta\in(1/2,1)\), without assuming any higher rotation or conformal property. The [homogeneous covariance bridge](homogeneous-spectral-density.md) and [mirror radiality theorem](mirror-radiality.md) give its contact-free covariance \(C(x)=A|x|^{-2\Delta}\), with \(A>0\). Thus (1) holds globally with \(p=2\Delta\in(1,2)\), and all the other hypotheses follow from the field and moment limit. The critical bubble theorem further restricts the candidate range to \(\Delta\le3/4\), but is unnecessary for the four-point conclusion.

For this hypothetical limit, the theorem proves rotations of \(S_n\) whenever \(n\Delta<4\). In particular \(S_4\), and hence its connected four-point function, is rotationally invariant throughout the candidate range. It also proves rotations of \(S_6\) if \(\Delta<2/3\). The strict inequality matters: at equality the angular estimate by itself permits a nonconstant fourth angular mode.

There is a consequence assuming only full covariance convergence, without a full field-law limit. Suppose the fixed pure-power normalization in the problem has a nonzero full second-moment limit for every Schwartz pair, with \(\Delta\in(1/2,1)\). The homogeneous covariance bridge gives the same \(A|x|^{-2\Delta}\). The [compactness argument](compactness-route.md) makes this pure-power field family tight: one bounded positive bump variance controls all Schwartz variances, and the pairing bound gives uniform higher moments. Every sequence of meshes therefore has a law-convergent subsequence with convergence of all mixed moments. Every such tangent has this same Riesz covariance, so the theorem gives its fourth-moment rotation identities.

Consequently, for every fixed rotation \(R\) and four Schwartz tests, the difference between the original fourth moment and the moment with all tests rotated by \(R\) tends to zero along the full mesh family. Indeed, any scalar difference staying away from zero would have a law-convergent subsubsequence on which both moments converge to the equal rotated tangent moments. This assertion gives neither a unique fourth-moment limit nor a unique field law.

The infinitesimal version also holds. For a coordinate rotation write

\[
Bf(z)=z_1\partial_2f(z)-z_2\partial_1f(z),
\qquad
B_af(z)=z_1D_{2,a}f(z)-z_2D_{1,a}f(z).
\tag{26}
\]

The centered difference is evaluated on the smooth test at real \(z\), before lattice restriction. Taylor's formula gives \(B_af-Bf=O(a^2)\) in every Schwartz seminorm. Uniform variance control and the pairing inequality make its contribution to each fourth moment and cumulant \(O(a^2)\). Differentiating each tangent's smeared rotation identity gives zero for the continuum Ward sum. The same subsequence argument therefore yields

\[
\mathcal D_{4,a}:=
\sum_{i=1}^4\kappa_{4,a}
(f_1,\ldots,-B_af_i,\ldots,f_4)
\longrightarrow0.
\tag{27}
\]

For compact tests with pairwise disjoint supports, the exact decomposition in the [rotation response note](rotation-response-route.md#exact-fourth-cumulant-response), equation (11), now proves

\[
a^{12}\sum_{z_1,\ldots,z_4}
F(z_1,\ldots,z_4)H_a(z_1,\ldots,z_4)
\mathscr B_a\Pi_a(z_1,\ldots,z_4)
\longrightarrow0,
\tag{28}
\]

with \(F,H_a,\mathscr B_a,\Pi_a\) as defined there. Its covariance error tends to zero under the present full Riesz covariance convergence, and its lattice remainder is \(O(a)\); the positive amplitude \(A\) only changes constants. Thus the formerly missing fourth-order signed angular current cancellation follows from full pure-power covariance convergence alone. This does not bound the connection probability away from zero or establish its unique limit.

The earlier selected contact-free tangents have a short-distance bound of this kind but only an \(O(|x|^{-1})\) far-field bound. That is insufficient for the uniform chain row sum (7), so this theorem does not automatically apply to them. The direct angular estimate has the finite threshold \(n\Delta<4\); the subsequent endpoint-cluster bootstrap removes that threshold under the same global bound. A later [summable-tail extension and new scale selection](euclidean-tangent-field.md) construct a Euclidean-invariant tangent unconditionally; its nonsummable branch is identified as an exact Coulomb Gaussian field by a separate argument. Full-limit existence, non-Gaussianity, and special conformal covariance remain open.

## Infrared extension limitation

One possible replacement for the summable chain estimate would bound the point insertion only on the one-field OS subspace. Pointwise Lebowitz negativity does not supply the reflected quadratic-form Wick domination that this shortcut would require.

Consider the free nearest-neighbor Ising model on the rectangle \(\{-1,0,1,2\}\times\{0,1,2\}\), at \(\tanh\beta=1/2\), with reflection \(\theta(x,y)=(1-x,y)\). Put \(z=(1,1)\), \(u_j=(2,j)\), \(j=0,1,2\), and

\[
K_{ij}=-U_4(\theta u_i,\theta z,z,u_j).
\]

Every four-point tuple here consists of distinct sites at coordinate times \(-1,0,1,2\); there are no coincident insertions or zero time gaps. Exact calculation gives

\[
K=\frac1{337272392}
\begin{pmatrix}
142314916&166025498&140433124\\
166025498&194360449&166025498\\
140433124&166025498&142314916
\end{pmatrix}.
\]

Although every entry is positive, for \(v=(3,-5,3)\),

\[
v^{\mathsf T}Kv=-\frac{13053935}{337272392}<0.
\tag{29}
\]

Thus the signed endpoint observable \(A=3\sigma_{(2,0)}-5\sigma_{(2,1)}+3\sigma_{(2,2)}\) violates positivity of the reflected \(-U_4\) quadratic form. The [exact checker](reflected-cumulant-check.py) verifies the matrix independently by enumerating all \(2^{12}\) spin configurations, with weights \(3^{\#\text{agreeing edges}}\), and all \(2^{17}\) edge subsets in the high-temperature expansion, with weights \(2^{-|\eta|}\). Both calculations use rational arithmetic.

This rules out deriving that stronger quadratic-form inequality solely from nearest-neighbor ferromagnetism, reflection positivity, and pointwise Lebowitz negativity. It is not a counterexample to the critical three-dimensional scaling target, and it does not exclude other methods of extending the ordered tube to the tangents with an \(O(|x|^{-1})\) infrared tail.

## Review

Two independent collaborating reviewers, the compactness team, and the research lead read and passed the complete mathematical proof. The collaborating reviewers and compactness team also reread the repaired final text. Checks covered null descent, the uniform endpoint pairing estimate, removal of the point mollifier, the real identity for the ordered bounded products, joint holomorphy and overlap uniqueness, the generic two-axis cover, the strict angular growth threshold, and passage from separated correlations to full moment distributions. The global covariance tail and the restriction to orders with \(np/2<4\) remain explicit hypotheses and limitations.

A separate complete written review passed the covariance-only corollary (26)–(28) and its historical updates in the rotation response note, checking the full-family hypothesis, subsequential moment passage, generator approximation, and successive limits in the current cancellation without assuming uniqueness or non-Gaussianity.

The infrared limitation was independently checked by the compactness reviewer and research lead. Spin and edge-subset enumeration agree exactly, and a separate direct calculation of the signed reflected observable confirms the negative quadratic form. The checker preserves both enumeration methods.
