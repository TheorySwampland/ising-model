# Review of anisotropic contact covariance

Date: 2026-10-07. The complete [main proof](anisotropic-contact-covariance.md), equations (1)–(46), passes independent reconstruction. This includes the positive contact coefficient, the essential multiplier limit, the quadratic multiplier remainder, the exact lattice gradient bound, and the distinct reflected estimates for symmetric, midpoint, and outgoing sources. All statements concern the actual critical free state.

## Bounded covariance and reflection

For the symmetric bond \(K_i(x)=[B_i(x)+B_i(x-e_i)]/2\), a diagonal reflection exchanging \(i,j\) sends \(S_{ij}=K_i-K_j\) to its negative at the reflected center. Its normal support still has width one on either side of the center. Thus the matrix slicing proof in [anisotropic bond variance](anisotropic-bond-variance.md) applies with the same exceptional short lags. The second slicing uses the pointwise identity \(S_{12}=S_{10}-S_{20}\), and the final body-diagonal line bound still follows from the actual infrared and Lebowitz estimates.

For \(Q=PK\), projecting a coefficient array first gives
\[
\sum_x h_x^{\mathsf T}Q(x)
=\sum_x\big[(Ph_x)_1S_{10}(x)+(Ph_x)_2S_{20}(x)\big].
\]
This proves the full vector covariance bound, including arbitrary varying and signed profiles. Its translation-invariant positive operator has a bounded measurable matrix multiplier \(0\preceq\mathsf F\preceq CP\). Symmetrizing each bond is important: every component is then even under every axial reflection. Consequently \(\mathsf F\) is even separately in the three momentum coordinates and is real symmetric.

## Actual positive transfer

The actual-state construction in the main proof is valid. The cited [peer normal-regularity proof](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/normal-regularity.md), Section 2 at commit d61b33ea525c15c8392e678a069a67374d2029d7, was read for this input. Its site- and bond-plane argument is reproduced correctly; no later regularity theorem from that file is needed.

Site reflection positivity allows observables on the closed half-space: conditioning on the plane fixes every shared plane spin before taking the reflected square. Bond reflection positivity follows from the finite positive expansion of the crossing edge factors. Symmetric finite free exhaustions give the same actual free state in both constructions.

For a closed-half cylinder \(F\), translation satisfies
\[
\|U^nF\|_\theta^2=(F,U^{2n}F)_\theta,
\qquad
\|U^nF\|_\theta^2\le E|F|^2.
\]
Reflection Cauchy–Schwarz first gives
\(\|UF\|_\theta^2\le\|F\|_\theta\|U^2F\|_\theta\). Hence null cylinders remain null. Iterating at dyadic times and using the ordinary \(L^2\) bound proves contractivity on the quotient. Translation symmetry makes the bounded extension self-adjoint, while the bond-plane reflected form gives \(T\ge0\). Thus \(0\le T\le I\) is established directly in the specified state, without a spectral gap or a uniform bound on growing finite tubes.

For \(a\perp\mathbf1\), the field \(X_a=a^{\mathsf T}K\) has zero mean and is axially even. Shifting its tangential finite sum to normal center \(1\) puts its support in layers \(0,1,2\). Reflection and translation therefore give exactly
\[
c_{n+2}[b]=(F_b,T^nF_b)_\theta.
\]
The shift by two accounts for the observable's support. It is not replaced by an unsupported formula starting at lag zero. Positivity of \(T^n(I-T)^m\) proves all the stated Hausdorff differences, also for complex tangential coefficient arrays.

## Fiber measure and essential limit

The full multiplier bound makes every normal Fourier coefficient \(c_n(k')\) a bounded measurable function. Testing the Hausdorff inequalities against squared moduli of arbitrary tangential trigonometric polynomials implies their pointwise nonnegativity almost everywhere. Intersecting the full-measure sets for the countably many integer pairs \((n,m)\) gives one fiber set on which the complete moment theorem applies.

The resulting positive measure has mass \(c_2\le C_a\) and moments \(c_n=\int\lambda^{n-2}\,d\mu\) for \(n\ge2\). Uniqueness and uniform polynomial approximation give a measurable measure kernel. The Riemann–Lebesgue lemma applies on almost every fiber because its normal multiplier is bounded; hence \(c_n\to0\) and \(\mu(\{1\})=0\).

The split at \(\lambda=1/2\) correctly avoids dividing by small eigenvalues. The high part is
\[
g(\omega)=\int_{[1/2,1)}\lambda^{-2}P_\lambda(\omega)\,d\mu,
\]
which is nonnegative, integrable, and decreasing on \(0<\omega<\pi\). Its Fourier coefficients at lags zero and one must be removed. The remainder in (19) includes precisely
\[
-\int_{[1/2,1)}\lambda^{-2}(1+2\lambda\cos\omega)\,d\mu.
\]
Together with the low part, this yields \(|R'|\le50C_a\sin\omega\). The numerical bound follows from \(\sum_{n\ge2}n^2 2^{-(n-2)}=22\). Matching Fourier coefficients is an \(L^1\) argument; it does not assume pointwise convergence of the original Fourier series.

The correction must have the minus sign:
\[
\widetilde f_a=f_a-50C_a\sum_j(1-\cos k_j).
\]
Its coordinate derivatives are nonpositive in the distributional sense. Positive mollification preserves these inequalities. Passing the same mollifier to zero at two coordinatewise ordered Lebesgue points gives their order comparison.

Choosing one Lebesgue point arbitrarily close to the essential supremum then bounds every sufficiently small positive Lebesgue point from below by almost that supremum. This proves a uniform essential corner limit. Axial evenness extends it to all octants. No value on a measure-zero ray or diagonal is used to identify the limit.

Finite polarization determines the limiting symmetric matrix \(\Sigma\). Coordinate-permutation covariance and \(\Sigma\mathbf1=0\) force \(\Sigma=\kappa P\). The covariance scaling follows by lattice Parseval: normalized Fourier mass outside any fixed origin neighborhood vanishes by the discrete-gradient estimate, while inside it the essential multiplier approximation is uniform. This applies to Schwartz profiles, cell averages, and the stated \(C_c^1\) profiles.

## Positive coefficient

The finite-energy lower bound in (26) is valid with the stronger constant used in the final text. Put \(s=\operatorname{sech}^2(6\beta_c)\). Conditioning outside the finite set of even endpoints makes those spins independent, each with variance at least \(s\). For
\[
F=\sum_{x\ {\rm even}}\sigma_x A_x,
\qquad
A_x=\sum_{y\sim x}c_{\{x,y\}}\sigma_y,
\]
this gives \(\operatorname{Var}F\ge s\sum_x E A_x^2\).

For each fixed \(x\), condition instead outside its six odd neighbors. Those neighbors have no internal nearest-neighbor edges, so their conditional independence gives \(E A_x^2\ge s\sum_{y\sim x}c_{\{x,y\}}^2\). Every bond has exactly one even endpoint. Thus
\[
\operatorname{Var}F\ge s^2\sum_e c_e^2.
\]
Both conditionings are finite-set DLR operations in the actual infinite state.

For a symmetric smooth source the physical edge coefficient is \(a_i[f(x/N)+f((x+e_i)/N)]/2\). Its squared sum divided by \(N^3\) tends to \(|a|^2\int f^2\). This proves \(\kappa\ge\operatorname{sech}^4(6\beta_c)>0\). The lower bound is on the actual edge coefficients; it is not an assertion that symmetric averaging preserves the norm of every lattice coefficient array. A single directional difference has contact coefficient \(2\kappa\).

## Diagonal transfer and alias

The quantitative argument keeps the correct lattice. With \(v=e_i-e_j\) and \(w=e_i+e_j\), the sites \(nv+mw+ze_l\) form an index-two sublattice. Its dual variables obey \(\alpha=k_i-k_j\) and \(\eta=k_i+k_j\). Normalized Haar disintegration gives
\[
H_{ij}(\alpha,\eta,\zeta)
=\tfrac12\big[f_{ij}(k_i,k_j,\zeta)
+f_{ij}(k_i+\pi,k_j+\pi,\zeta)\big].
\]
The factor \(1/2\) and the high-momentum term are both necessary.

The diagonal transfer is also a positive contraction in the actual reflection quotient. Translation by \(v\) increases \(x_i-x_j\) by two. Its one-step positivity uses the genuine site plane \(x_i-x_j=1\): this reflection sends the translated positive-half observable back to its reflection at the zero plane. There is no half-lattice translation.

The symmetric difference is odd under the diagonal reflection. Its shifted support has normal levels \(1,2,3\), and therefore
\[
-c_{n+2}[b]=(F_b,T_v^nF_b)_{\vartheta_0}.
\]
The minus sign persists in every Hausdorff difference. The Poisson decomposition consequently has the form \(H=-g+R\), so its normal behavior is approximately increasing. This gives (33) with the stated direction.

The passage through exceptional fibers is handled correctly. Axial Poisson formulas bound the first two derivatives uniformly when the corresponding coordinate is away from zero. For almost every fixed remaining coordinate, these bounds give bounded weak derivatives in the other two coordinates and a jointly continuous local representative away from their axes.

For a good nonzero \(\eta\), the normal origin corresponds to \((\eta/2,\eta/2)\), where this representative is continuous. It therefore agrees with the normal fiber limit in (33). The endpoint at \(\alpha=2t\) is also in that continuity region when \(|\eta|<t\). Taking good \(\eta\to0\), first for rational \(t>0\), justifies the comparison without ever assuming that the fiber \(\eta=0\) is good.

Near \((\pi,\pi)\), periodic axial evenness makes each first derivative vanish at its corresponding \(\pi\). The uniform one-coordinate second-derivative bounds then control the change from the corner by \(C(s^2+t^2)\), moving one coordinate at a time. Mixed derivatives are unnecessary. This is enough to remove the alias in the limiting comparison.

Axial evenness changes \((t,-t)\) to \((t,t)\). Combining the resulting lower estimate with axial approximate decrease, and then sandwiching a general pair between its corner and \((r,r)\), proves
\[
|f_{ij}(k_i,k_j,\zeta)-L_{ij}(\zeta)|
\le C(k_i^2+k_j^2).
\]
The constants are uniform in the good remaining-coordinate fibers.

## Matrix boundary and missing coordinate

The scalar derivative constant is proportional to \(|a|^2\). A countable dense set of polarizations therefore gives one common matrix correction
\[
\mathsf M(k)=\mathsf F(k)-A\sum_r(1-\cos k_r)P
\]
that decreases in Loewner order. The interior representative is locally Lipschitz, so this order holds pointwise there.

The closed-octant right limit used in the main proof exists by bounded matrix monotonicity. Its compatibility with fixed positive coordinates is justified by the uniform axial derivative bound when such a coordinate stays away from zero: shifting that coordinate by \(\epsilon\) changes the matrix by \(O(\epsilon)\), uniformly in coordinates tending to the boundary. Thus the pair estimate passes to this boundary convention, including a zero remaining coordinate. At the origin the value is the already established \(\Sigma\).

Consequently
\[
\mathsf A(k)=\Sigma-\mathsf F(k)
+A\sum_r(1-\cos k_r)P
\]
is positive semidefinite. At \(k=t e_l\), the pair estimate bounds its quadratic forms on \(u_{il}\) and \(u_{jl}\) by \(Ct^2\). Their pair-corner values have all momenta zero and hence come from \(\Sigma\).

The identity \(u_{ij}=u_{il}-u_{jl}\), applied in this positive form, bounds the previously missing quadratic form by twice the sum of those two bounds. This is a matrix-positivity step; estimates for three unrelated scalar functions would not justify it. Combining it with pair flatness controls every directional difference by \(C|k|^2\). The three difference quadratic forms determine the symmetric matrix on the two-dimensional trace-free space.

This proves the local operator bound \(\|\mathsf F-\kappa P\|\le C|k|^2\). Axial evenness and boundedness away from zero extend it to the global lattice weight \(\sum_r(1-\cos k_r)\), as stated in (30).

## Gradient estimate and source convention

Fourier Cauchy–Schwarz with that lattice weight gives (42) for arbitrary finite real vector arrays. The normalization is correct because its Fourier quadratic form is one half of the squared discrete-gradient norm.

The final support hypothesis before (43) is sufficient: every anchor with \(Ph_x\ne0\), and the endpoints of the bonds used there, lies strictly in the positive half-space. The projected reflected coefficient support is then disjoint. The contact term vanishes exactly at each lattice scale, while reflection preserves the gradient norm. Thus the nonnegative squared OS norm is bounded by \(C\mathcal D(Ph)\).

For a fixed \(C_c^1\) symmetric profile, the gradient coefficients are \(O(N^{-1})\) on \(O(N^3)\) sites, giving \(O(N)\). For the midpoint convention, \(C_c^2\) regularity improves the endpoint-average error to \(O(N^{-2})\); the infrared and Lebowitz sum is \(O(N^4)\), so the centered remainder has ordinary variance \(O(1)\). The OS triangle inequality preserves the symmetric \(O(N)\) bound.

The outgoing convention has only an \(O(N^{-1})\) coefficient error under the stated assumptions. Its remainder variance is \(O(N^2)\), and the same OS triangle inequality gives the separate \(O(N^2)\) result. The midpoint source stays explicitly centered, and the fixed positive physical support gap survives all one-site shifts. No source convention is silently exchanged.

## Scope and status

The main proof establishes actual covariance limits and bounds. It does not establish a Gaussian field law, higher-moment convergence, absolute summability of the covariance kernel, or moment identification for an arbitrary weak limit without uniform integrability. A positive contact coefficient does not give a positive separated OS norm.

The bounds \(O(N)\) and \(O(N^2)\) remain upper bounds that diverge with \(N\). They supply neither a uniform stress norm nor a nonzero scalar-packet response. The main proof retains these limits explicitly.

Review complete for equations (1)–(46). An additional independent check of the finite-energy lower bound and the final source estimates also passed.
