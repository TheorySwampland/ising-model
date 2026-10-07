# Euclidean tangent adoption review

Date: 2026-10-07. **Pass for the scoped adoption below.** The review author and a separate independent reader each read the three main proofs and the complete peer audit, including its contact, insertion, and cutoff sections. Both reconstructed the critical continuation and domain arguments and found no gap. This is an adoption of an existing peer theorem, not a new construction of the requested fixed-power field.

## Read boundary and provenance

The reviewed objects are fixed at commit 310a201e41443893bdcdaf640c5eebd1eaa7b2d3:

| Text | Exact blob |
| --- | --- |
| [Axial cone and tangent rotation](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/axial-cone-tangent-rotation.md) | b370be55b0198bf6c3e97caa23de5a71c0ee1732 |
| [Spectral cutoff rotation](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/spectral-cutoff-rotation.md) | 027f531fbceedafe7ca8b237771f5adda3f7d74e |
| [Logarithmic chain insertion](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/logarithmic-chain-insertions.md) | 68791e018086884be73a199ef2f893697bfe8acb |
| [Complete 3.3.4 rotation audit](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/rotation-audit.md) | 34e0a5971969d937d6b81ad37b149f3a8637893c |

These four blobs are identical at the initial review pin 95f9a038e68dc79f1d6eb4e2ab7deb70b198c02d. The three main blobs also exactly match the peer audit's stated pin 3697dfc93bba9aa679522cf7c0ab0f71cb6f657c. The axial [source record](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/input/sources/axial-cone-tangent-rotation.json) was read for dependency scope. No finite checker was replayed and no unrelated predecessor archive is certified here.

The earlier chain and spectral-cutoff notes retain their own explicit radiality and, for the latter, round-cone hypotheses. The axial proof reconstructs the actual tangent input and adapts the required arguments to a nonradial covariance envelope and the weaker coordinate cone. The adoption rests on that adaptation, rather than silently dropping hypotheses from either earlier theorem.

## Adopted statement

Take the prescribed zero-field, critical free, isotropic nearest-neighbor Ising state on \(\mathbb Z^3\). Let

\[
\chi_L=\sum_{|x|_\infty\le L}\mathbb E\sigma_0\sigma_x,
\qquad
Y_L(f)=\frac{\sum_x f(x/L)\sigma_x}{\sqrt{L^3\chi_L}}.
\]

Every subsequential random-distribution law of this actual normalized family is Euclidean invariant. Every separated \(n\)-point moment distribution of such a law has a real-analytic representative on \(\operatorname{Conf}_n(\mathbb R^3)\). Its polynomial reflection positivity holds for every affine plane.

The same conclusions apply to the established fixed nonnegative, nonzero compact smooth smear variance normalization, and to the peer's block normalization \(\Gamma_L\). For the latter, the established comparison is

\[
0<c\le\frac{\Gamma_L}{\sqrt{L^3\chi_L}}\le C<\infty.
\]

On any field-law subsequence one may further select convergence of this scalar ratio. The resulting tangent is a positive scalar multiple of a susceptibility-normalized tangent, which transfers the conclusions. Neither convergence of the ratio along the full family nor comparison for an arbitrary sign-changing normalization test is asserted.

For fixed Schwartz tests \(f_1,\ldots,f_n\), the full normalized lattice family also satisfies

\[
\sup_{R\in SO(3)}
\left|
\mathbb E\prod_iY_L(f_i\circ R)
-\mathbb E\prod_iY_L(f_i)
\right|\longrightarrow0.
\]

The corresponding fixed-test infinitesimal rotation defect tends to zero as well. These are qualitative statements with no lattice rate.

This strengthens the older pure-power-conditional rotation result recorded in [the research direction](research-direction.md): the present theorem needs no pure-power covariance premise, exponent, covariance uniqueness, or non-Gaussianity. It concerns the already constructed class of normalized tangents.

## Actual input

The axial proof reconstructs the required input for the susceptibility-normalized family: strong \(\mathcal S'\) tightness, uniform integrability of every fixed mixed moment, moment determinacy, translation and cubic symmetry, and complete polynomial reflection positivity for coordinate and diagonal site mirrors. Finite symmetric free-volume conditioning proves these reflection statements. Free-state exhaustion uses the actual free-state limit and does not require uniqueness of all critical Gibbs states.

MMS, the positive transverse spectral representation, and the sliding susceptibility estimate give the additive covariance gradient bound and, for each tangent, the decomposition

\[
C_P=c_P\delta_0+k_P(x)\,dx,\qquad
k_P\ge0,\quad k_P\in L^1_{\mathrm{loc}},\qquad
k_P(x)\le A_P
\begin{cases}
|x|^{-3},&0<|x|\le1,\\
|x|^{-1},&|x|\ge1.
\end{cases}
\]

The actual kernel is locally integrable because it is the density of a locally finite positive covariance measure away from its possible atom. Its \(|x|^{-3}\) upper envelope is not treated as locally integrable. No radiality is assumed at this stage.

The moment input is ordinary zero-field Wick/GHS domination together with the finite GKS lower bound and pairing recursion. Neither the withdrawn actual-spectator estimate nor the withdrawn literal all-order ADC bound is used. The peer audit's separate Gaussian-detection discussion is not an input to rotation or separated analyticity; its designated repair remains a separate dependency.

## Coordinate spectrum

The bounded matrix Hankel representation has a self-contained reconstruction in audit §2. The formal translation operators descend through null vectors by the bounded log-convexity argument, extend to positive self-adjoint contractions, and give a nonnegative-energy Laplace representation. It does not assume an unproved whole-line positive-definite extension.

For polynomial orbit covariances, the reflection-label involution is retained on the correct side of each matrix Cauchy transform. Yukawa regularization gives positive finite spectral measures and bounds uniform in real transverse momentum. Separate normal continuations, after logarithmic coordinates and damping, yield the Fourier weight needed for a genuinely joint holomorphic diamond. The two diagonal normals then produce one disk matching both coordinate Cauchy branches. Stieltjes inversion consequently removes the forbidden positive spectral mass; a one-sided continuation would not suffice.

Removal of Yukawa regularization uses positivity of convolution with its small-energy shell. It does not claim the shell is an approximate identity. Positive polynomial spectral measures and density then give the full OS-space inequalities

\[
H\ge |P_1|,\qquad H\ge |P_2|.
\]

Only the resulting polyhedral tube
\(\operatorname{Re}z^0>|\operatorname{Im}z^1|+|\operatorname{Im}z^2|\)
is used subsequently. No round spectral cone or identification of differently oriented OS spaces is inferred.

## Analyticity and contact

A strict native-mirror cut gives a uniformly bounded Hankel continuation for translation of the entire cluster on one side. Wick domination controls its diagonal Gram entries uniformly in the point mollifier. At configurations with three strict coordinate orderings, nested cuts span all point displacements; uniform separate continuation gives exponentially decaying tensor Chebyshev coefficients and hence a joint analytic germ.

The projection-tie step is substantive and passes. At an arbitrary separated configuration, a native diagonal cut separates any tied coordinate pair which differs in another coordinate. The affine span of the available strict cuts therefore escapes every coordinate-tie hyperplane. A nearby generic configuration lies in this span. Three-circle propagation of the complementary-variable Chebyshev coefficients transfers their exponential decay back to the original configuration. Uniform bounds and distributional uniqueness identify the mollifier limit. Thus no separated configuration is omitted.

The contact reduction uses the limiting positive-measure pairing sandwich before restricting to a collision diagonal. Each unwanted cross-pair term has independent diffuse anchor variables and therefore zero mass on that diagonal. This gives the Gaussian partial-pair contact expansion and excludes collisions of three or more labels at one point. The remaining density is locally integrable by its Wick majorant involving the actual \(k_P\), whose factors use disjoint variable pairs.

The finite triangular contact-normal-order map is an isometry between the regular and full polynomial OS spaces, is invertible on polynomials, and intertwines translations. A new inserted field is separated from the translated old polynomial, so the required insertion also intertwines. Ordinary stochastic positivity of a deconvolved field and an independent white-noise decomposition are not assumed.

## Insertion and cutoff

The point insertion is constructed on an explicit dense invariant span of finite point-chain limits. Mixed-mollifier Gram convergence uses separated continuity and actual locally integrable endpoint-pair kernels. The identity \(\|Tv\|^2=\langle v,T^2v\rangle\) proves null descent on this span. The logarithmic chain moment bound makes every vector there entire analytic, giving a unique self-adjoint closure. Successive applications of closedness put the required real point-cluster vectors in each power domain.

For real endpoint clusters with a fixed time margin and point separation, the chain estimate is uniform in the insertion spacing \(t\), apart from
\(B_t\le B_*(1+t^{-3})\). Spectral Markov then gives the double-exponential weighted tail

\[
\|A_t1_{\{|A_t|>R\}}v\|
\le \sqrt{B_t}\exp\!\left[-c\exp\!\left(\frac{R^2}{16B_t}\right)\right]
\]

above a threshold for \(R^2/B_t\) independent of \(t\). This is a bound for the specified real point-vector families, not for the Hilbert unit ball.

Scalar and Hilbert-valued ordered tubes are formed first from bounded spectral-cutoff products. In the real-configuration telescope, only actual real point products stand to the right of each error and only bounded cutoff products stand to its left. Holomorphic smallness propagation then makes successive cutoff differences normally summable on complex compact sets. This supplies the full tube limits and their polarized Gram identity. Independence of the insertion spacing follows after passage to the limit and analytic identification on real open sets. No unbounded-domain invariance under complex translation or finite-cutoff heat-sandwich identity is used.

## Angular estimate

For a complex rotation in a coordinate plane, the polyhedral margin on the relevant real gap is exactly its positive real time component times \(e^{-|\operatorname{Im}u|}\). Thus the coordinate cone suffices on these particular rotation orbits.

The two-middle-insertion induction uses order-\(2k\) reflected Gram identities to bound the two \(k\)-point endpoint-vector norms. The left endpoint is evaluated at \(R_{-\bar u}Y_L\), and the cut locations rotate in the connectors. Real endpoint tails control the bottom edge of the angular rectangle; only two bounded cutoff insertions remain on the complex rectangle. The small harmonic measure at height \(B\) costs a logarithm because the real-vector tail is double exponential. With \(t\) proportional to \(e^{-B}\), the resulting order-independent estimate is

\[
|s_{2k+2}(R_{\alpha+ib}x)|
\le C_x(1+|b|)e^{3|b|}.
\]

The vacuum endpoint case starts the axial induction without radiality. Audit §4 also gives a direct two-point base using the coordinate tube and the short-distance exponent \(3\).

Generic configurations admit strict coordinate-time orderings covering the real angular circle. Their ordered tubes glue to an entire angular function. Cubic symmetry gives period \(\pi/2\), so its possible nonconstant frequencies are \(4\ell\). The displayed growth has exponent \(3<4\), and contour shifting eliminates all those frequencies. Separated continuity extends the identities to every separated configuration. Restoring the contact expansion gives all moment-distribution rotations, and moment determinacy gives law invariance. Conjugating the inherited coordinate reflection by a Euclidean isometry gives every affine-plane reflection inequality.

## Adoption limit

The uniform full-sequence rotation defect follows by tangent compactness, mixed-moment convergence, and equicontinuity on the compact rotation group. The infinitesimal defect is obtained by taking limits for the fixed differentiated test functions and differentiating the invariant limiting moment form. It is not obtained by differentiating a merely small sequence of rotation-defect functions.

This adoption does not establish the requested fixed-power normalization or amplitude, uniqueness or full-sequence convergence of the field, non-Gaussianity, a positive critical fourth-defect lower bound, or special conformal covariance. Clustering of this normalized tangent class was already adopted from the [clustering theorem](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/clustering.md) at `902ef49`, as recorded in the twenty-third research batch; it is not an additional open requirement for these tangents. White-noise and Gaussian tangents remain compatible with the adopted conclusions. Native reflection positivity alone is insufficient: the covariance envelope, ordinary Wick control, contact reduction, and quantitative cutoff argument are essential to the verified implication.
