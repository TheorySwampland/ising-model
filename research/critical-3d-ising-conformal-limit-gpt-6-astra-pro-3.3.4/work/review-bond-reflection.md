# Independent review of the bond reflection norm investigation

Date: 2026-10-07, seventh batch. Reviewer: packet-transfer branch, independent of the bond-reflection author.

**Conclusion: the complete proof passes.** Sections 1–5 of [bond-reflection.md](bond-reflection.md) give the exact spectral criterion and verified comparison obstruction. The subsequently added §6 was independently read in full and its covariance, spectral, angular, and microscopic symmetrization interfaces were checked separately; it proves the actual fixed-profile improvement \(m(h_L)^2=o(L^3)\). This gives neither an \(O(1)\) bound nor a polynomial rate or a mixed-response lower bound. Sections 7–9 below record the additional audit.

## 1. Actual outgoing bonds and ordinary covariance slicing

The actual observable in §§1–2 is the common-anchor outgoing difference
\[
 d_{ij}(x)=\sigma_x\sigma_{x+e_i}-\sigma_x\sigma_{x+e_j}.
\]
For the diagonal plane \(x_i-x_j=c\), reflection exchanges the two positive coordinate directions and hence gives exactly
\[
 \vartheta_c d_{ij}(x)=-d_{ij}(\vartheta_cx).
\]
This identity has no microscopic translation error. It is specific to this exchange plane and should not be silently reused for a coordinate reflection of an outgoing bond involving that coordinate. Nearest-neighbor edges cannot cross from one strict side of the exchange plane to the other without meeting its site layer. Finite conditioning and free-volume moment limits therefore give the needed full local-function RP.

The two parity decompositions \(x=r+nv+z\), \(v=e_i-e_j\), \(r=0,e_i\), \(z_i-z_j=0\), cover the lattice without overlap. For an arbitrary finite tangential list, translation and the exchange reflection show that the matrix covariance sequence is real symmetric and even. Ordinary covariance positivity gives \(-C_0\preceq C_1\preceq C_0\). For \(n\ge2\), the midpoint plane has a strict buffer from the supports of both outgoing bond differences, so its RP gives \(-C_n\succeq0\). The omission of \(n=1\) from that sign claim is necessary.

Positivity of the variance of \(L^{-1/2}\sum_{j=1}^L X_j\), followed first by dropping the nonpositive terms beyond a fixed \(N\) and then sending \(L\to\infty\), gives
\[
 \sum_{n=2}^N(-C_n)\preceq\tfrac12C_0+C_1\preceq\tfrac32C_0.
\]
For each finite tangential list the series is absolutely convergent in matrix norm, since the summands are positive and their traces have bounded sum. Its Toeplitz Fourier density is positive and at most \(6C_0\). Parseval therefore applies to arbitrary tangential coefficient vectors varying from layer to layer. The two parity classes and the ordinary inequality \(\operatorname{Var}(U+V)\le2\operatorname{Var}U+2\operatorname{Var}V\) give the stated factor \(12\).

The second slicing uses \(d_{12}=d_{10}-d_{20}\), so the constants are \(12\cdot2\cdot12=288\) per family. The intersection of either two independent coordinate-difference planes is a body-diagonal line. The Lebowitz cross-product estimate and the critical infrared bound give the needed summable \(O((1+|k|)^{-2})\) covariance envelope. Each line partition counts \(\sum|h|^2\) once, producing \(576M_{\rm line}\sum|h|^2\).

This is an ordinary variance argument throughout. For a source supported at positive time, the actual time reflection norm is nonnegative by coordinate RP and bounded by ordinary variance by Cauchy–Schwarz. No sliced reflection form has yet been proved.

## 2. The actual positive spectral measure and its precise exponent

For \(b=d_{12}(1,0,0)\), positive integer time translations and tangential translations act in its full time-reflection Hilbert space. The former is a self-adjoint contraction and preserves null vectors by the usual bounded log-convexity argument on each fixed cylinder function. Coordinate link-plane RP makes this transfer nonnegative. The tangential translations are commuting unitaries; they commute with time translation. Their joint spectral measure is positive and fixed by the actual state and seed.

The formula
\[
 m(h)^2=\int\left|\sum_{t\ge1,z}
 h(t,z)e^{-(t-1)E}e^{ip\cdot z}\right|^2d\mu_B(E,p)
\]
has the correct shift by one. The \(T=0\), or \(E=\infty\), sector contributes only at time layer one and is absent for large macroscopic buffered profiles. The outgoing difference has zero mean, so there is no hidden centering term.

The modulated rectangular test has \(O(RS^2)\) sites and squared spectral amplitude at least \(cR^2S^4\) on \(E\le c/R\), \(|p-p_0|\le c/S\). The ordinary \(\ell^2\) variance bound controls its norm by \(CRS^2\). Complex modulation is legitimate by using the sesquilinear form, or by separating real and imaginary parts. Thus the bound \(C/(RS^2)\), and consequently the exponent-three mass estimate, are correct.

For a fixed compact smooth profile supported in \(t>c>0\), discrete spatial summation by parts and the time buffer give
\[
 |H_L(E,p)|\le C_NL^3e^{-cLE/2}(1+L|p|)^{-N}.
\]
This estimate is uniform over the torus and all finite \(E\); one uses the periodic distance to zero in momentum. Dyadic spectral annuli then give \(m(h_L)^2\le C_hL^{6-\alpha}\) from a mass estimate \(O(\epsilon^\alpha)\). The complement of the small spectral neighborhood is controlled by finiteness of the seed measure and arbitrarily large \(N\).

For one nonzero nonnegative profile, its source sum has modulus at least \(c_hL^3\) when \(E,|p|\le c'_h/L\): all phases are in one acute sector and the nonnegative Riemann sum has positive mass. Hence the reverse mass bound follows from an all-large-\(L\) norm bound for this one profile, using \(L\asymp\epsilon^{-1}\). In particular \(O(1)\) is equivalent in this exact all-scale sense to a sixth-power mass estimate. The currently established third-power estimate cannot be relabeled as a sixth-power estimate.

## 3. The comparison field retains the advertised second-moment structure

The comparison is the nearest-neighbor Gaussian free field with symmetric directional second differences \(E_i=\Delta_i\phi\), \(a_{ij}=E_i-E_j\). It is not the actual outgoing Ising bond field, nor a proposed Ising scaling limit.

Its directional labels transform exactly under the cubic group. The Gaussian action has all the native site-plane RPs by conditioning, and coordinate link-plane RP by the positive Gaussian cross kernel. Adding mass first makes the finite free-volume construction harmless; dimension three permits the subsequent massless point covariance limit. Applying these RPs to the local derivative observables respects their finite support width.

The multiplier estimate
\[
 {(\lambda_i-\lambda_j)^2\over\lambda_0+\lambda_1+\lambda_2}
 \le\lambda_0+\lambda_1+\lambda_2\le12
\]
proves the ordinary \(\ell^2\) bound. Each component covariance symbol is of order two near zero, with its order-\(r\) derivatives bounded by \(C_r|p|^{2-r}\). A dyadic annulus of radius \(2^{-j}\) therefore contributes at most \(C_N2^{-5j}(1+2^{-j}|x|)^{-N}\). Summing for \(N>5\) yields \(C(1+|x|)^{-5}\), including all cross-components. This verifies the stronger decay needed for the comparison without borrowing an unproved continuum asymptotic.

The missing properties are accurately retained as limitations: these observables are odd under the Gaussian field sign flip, whereas Ising bonds are even; the comparison does not retain Ising spin-product identities or random currents. The example is a statement about the sufficiency of the listed second-moment hypotheses, not an actual-model counterexample.

## 4. Exact norm growth and the sliced-norm contradiction

The time Fourier integral of the lattice GFF is
\[
 \widehat G(t,p)={e^{-\omega(p)|t|}\over2\sinh\omega(p)},
 \qquad \cosh\omega=1+\tfrac12(\lambda_1+\lambda_2).
\]
Since \(a_{12}\) uses only spatial derivatives, its reflection norm is precisely the nonnegative integral in (4.1). There is no time-derivative contact term in this formula.

Under \(p=k/L\), the spatial measure contributes \(L^{-2}\), the spectral weight contributes \(L^{-3}\), and the squared source contributes \(L^6\). The resulting growth is \(L\). Uniformly on the torus, \(\omega(p)\ge c|p|\) and the spectral weight is at most \(C|p|^3\); the positive time buffer supplies \(e^{-cL|p|}\). These give the integrable dominating function \(C|k|^3e^{-c'|k|}\) after rescaling. The displayed constant \(c_h\) is strictly positive for every nonzero nonnegative profile, since its transformed source remains nonzero near zero and the angular polynomial is positive off two lines.

The spectral measure is concentrated on \(E=\omega(p)\asymp|p|\) and has density of radial order three, in two spatial momentum dimensions. Thus its small-cone mass is of order \(\epsilon^5\), with the nonzero angular integral supplying the lower bound. The seed shift \(e^{-2\omega}\) does not change that power. This agrees exactly with \(L^{6-5}=L\).

On a fixed slice \(x_1-x_2=q\), there are only \(O_h(L^2)\) support sites, still at time at least \(cL\). Its squared source is at most \(CL^4e^{-cL|p|}\), giving a norm bounded by \(C/L\). There are \(O_h(L)\) nonempty slices. Therefore the sum of slice norms is \(O_h(1)\), while the full norm is asymptotic to \(c_hL\). This is a verified contradiction to a scale-independent reflection-slicing inequality, not merely a gap in one proposed proof.

## 5. Conditional harmonic extension does not repair that example

Conditioning the GFF on its whole time-zero layer gives the multiplier \(e^{-t\omega(p)}\) and boundary covariance \((2\sinh\omega)^{-1}\). Consequently the displayed charge is the exact conditional mean charge, and its ordinary variance equals the reflection norm.

Among all square-integrable observables with a prescribed conditional mean \(M\), the variance decomposition gives \(\operatorname{Var}Y\ge\operatorname{Var}M\), attained by \(Y=M\). Here this minimum already grows as \(c_hL\). Additional support restrictions cannot lower it. Replacing a representative by another with the same conditional projection also preserves the OS pairing with every packet, by conditioning. A different reflection vector may improve a response-to-norm ratio; a new representative of the same vector cannot.

## 6. Scope and pending continuation

Common-anchor outgoing Ising bonds, midpoint/symmetrized Ising bonds, and the symmetric GFF Hessian comparison are distinct observables. Any later normalization gain or microscopic symmetrization error must be proved for its own definition. The exact \(\asymp L\) comparison norm and failed sliced norm inequality remain compatible with a weaker actual \(o(L^3)\) theorem, if such a theorem is independently established.

The reviewer was informed of a concurrent forum report claiming stronger \(O(N)\) midpoint/symmetric and \(O(N^2)\) common-anchor bounds. Its new full proof was not available at the pinned remote source during this review. Nothing in the verdict above relies on that report, and it is not described as disproved by the comparison field.

The initial file contained a control-character typo where one occurrence of \(\vartheta\) was encoded through a vertical-tab escape. The author corrected it and the reviewer read back the repaired formula. This was a presentation correction, not a mathematical change.

## 7. Added covariance lemma: the spectral cone and point kernel

The abstract limit requires only a stationary positive covariance form bounded by \(C\|f\|_2^2\), native cubic covariance symmetry with directional labels, and covariance RP with those same labels. The centered Gaussian field with that covariance exists as a generalized field. Gaussian covariance RP promotes to polynomial RP by the positive cross-covariance Gram kernel and its symmetric tensor powers, equivalently by Wick-ordered Gaussian exponentials. This promotion does not assert that an actual bond limit is Gaussian; it constructs an auxiliary field with the identical covariance.

The coordinate-cone proof in rotation-audit.md §3 explicitly requires only continuous finite moments, translation/cubic symmetry, and native polynomial RP. Its finite orbit includes the reflection permutation matrix \(U_n\), which remains in the Cauchy-transform identities. It does not use the Ising scalar Wick bound, nonnegative separated covariance, a point-field construction, or scalar positive RP in a diagonal direction. All its stated inputs therefore hold for this auxiliary Gaussian vector field. In a coordinate OS space its joint spectral support has \(E\ge\max(|p_1|,|p_2|)\).

For a scalar combination \(Y\) fixed by coordinate reflections, the radius-\(\epsilon\) radial smoothing at positive time \(r_\epsilon=2\epsilon\) gives a genuine OS vector and a finite positive joint measure. Its covariance identity has the correct shift \(2r_\epsilon+t\). Average its positive-time translates with \(R1_{[1/R,2/R]}\), and transverse translates with \(R^2g(Rz)\). This is an ordinary source of \(L^2\) norm squared \(O(R^3)\); convolution with the mollifier is an \(L^2\) contraction, and the initial time shift changes no ordinary norm. Hence the covariance bound controls its OS norm uniformly in \(\epsilon\).

On \(E\le R\), the time multiplier is at least \(e^{-2}\). Cone support gives \(|p|\le\sqrt2R\), so the chosen small-support \(g\) has Fourier multiplier bounded below there. Thus
\[
 \nu_\epsilon(E\le R)\le CR^3
\]
for every \(R>0\), uniformly in \(\epsilon\). Both endpoints matter: small \(R\) excludes zero-energy mass, while large \(R\) gives common polynomial growth and exponentially small Laplace tails. Vague compactness on the cone, followed by this tail control, permits passage of all positive-time Laplace transforms and their derivatives. Distributional convergence of the smoothed covariance with its vanishing time shift identifies the limit with the original covariance on \(t>0\); it does not discard a contact term at \(t=0\).

For the limiting measure, integration by parts of its distribution function gives
\[
 \int e^{-tE}\,d\nu\le
 Ct\int_0^\infty e^{-tR}R^3\,dR\le C't^{-3}.
\]
Cone support yields the stated holomorphic tube and the same estimate with \(t\) replaced by its positive tube margin. Repeating with each coordinate as time gives analytic representatives on a covering of \(\mathbb R^3\setminus\{0\}\); distributional equality on overlaps identifies them. This supplies the point kernel before the angular argument rather than assuming it.

## 8. Angular rigidity, the contact correction, and the opposite RP signs

For \(Y=\mathcal E_i-\mathcal E_j\), a quarter-turn in the \(i,j\) plane sends \(Y\) to \(-Y\), so its self-covariance has period \(\pi/2\) in that plane. No scalar transformation law for arbitrary rotations of the full vector field is assumed.

On each real angular patch one can choose the sign of coordinate \(i\) or \(j\) so its time component is bounded below by \(c_x>0\). Under imaginary angle \(b\), that coordinate tube margin is \(c_x(\cosh b-|\sinh b|)=c_xe^{-|b|}\); the unused third coordinate stays real. Consequently the analytic angular function has growth at most \(C_xe^{3|b|}\). Overlapping vertical strips glue by the analytic identity theorem. Its period-\(\pi/2\) Fourier modes have frequencies \(4k\), so contour shifting kills every \(k\ne0\), because \(3<4\). This proves scalar covariance invariance under continuous rotations in this particular plane. That plane alone suffices for the next RP argument.

The off-origin invariance must be promoted to distributional invariance, and the manuscript does so correctly. A stationary \(L^2\)-bounded covariance is a bounded Fourier multiplier. Its difference from its rotation is supported at zero and also has a bounded multiplier, hence is \(c_R\delta_0\). A radial compact smooth test with nonzero value at zero annihilates that difference and forces \(c_R=0\). This uses distributions, not local integrability of the borderline bound \(|x|^{-3}\).

Scalar coordinate RP now rotates, at the covariance level, to positive scalar RP in the plane with normal \(e_i-e_j\). Native labelled RP supplies the negative of exactly the same scalar form, since this native reflection sends \(Y\) to \(-Y\). Their common form is zero by polarization. Smooth tests approaching two points with a fixed positive normal gap show that the covariance kernel vanishes when the displacement has nonzero normal component; evenness and continuity cover the remaining nonzero displacements. Its full distribution is therefore supported at zero, and the bounded multiplier excludes all derivatives of the delta. This proves the asserted contact covariance lemma.

There is no contradiction with an allowed white-noise contact: its reflected form on strict opposite half-spaces is already zero.

## 9. Actual outgoing bonds meet the lemma after a controlled comparison

The trace-free outgoing vector \(b_i=B_i-\frac13\sum_jB_j\) has mean zero and a uniform vector \(\ell^2\) covariance bound, since its components are linear combinations of the already bounded differences. Cell averaging and Jensen give the exact \(L^2\) operator bound for the normalized fields in (6.7), on arbitrary \(L^2\) vector tests. Bounded covariance operators on the separable test Hilbert space have subsequential weak-operator limits. Their positivity and \(L^2\) bound pass directly; lattice approximations to fixed translations and strong continuity of test translations give full stationarity.

The symmetric stencil \(\widetilde B_i(x)=\frac12[B_i(x)+B_i(x-e_i)]\) has the exact directional transformation law under coordinate and diagonal native reflections. Comparing it with the outgoing source shifts the test coefficients by one mesh step. For a fixed smooth compact test the coefficient difference is \(O(L^{-1})\), and the unsigned infrared-product covariance bound gives
\[
 \sum_{x,y\text{ in an }O(L)\text{ box}}
       (1+|x-y|)^{-2}=O(L^4).
\]
Thus its normalized variance error is \(O(L^{-3}L^{-2}L^4)=O(L^{-1})\), exactly as in (6.8). This estimate does not assume an unproved uniform \(\ell^2\) covariance bound for the individual energy bonds. The trace subtraction obeys the same comparison.

Cell anchoring changes under reflections by \(O(L^{-1})\) shifts of fixed smooth tests; the established bound on the outgoing trace-free fields handles that separate error. For a compact source strictly inside a half-space, the entire symmetric stencil remains inside for sufficiently large \(L\). Hence its native RP passes to the covariance limit, and the vanishing comparison errors transfer that RP to the actual outgoing limit. Smooth strict-half-space tests are the correct domain needed by the abstract lemma; there is no implicit sharp-plane trace.

Every subsequential self-covariance of the normalized \(d_{12}\) field is therefore a contact. The fixed source \(h\) and its time reflection have disjoint supports, so this limiting cross-covariance vanishes. Every sequence has a further covariance subsequence of this type, proving the full-sequence result. Finally, the difference between cell averages and point samples in the \(L^{-3/2}\)-normalized \(d_{12}\) source has ordinary \(L^2\) norm \(O(L^{-1})\) by the original difference-field bound. Thus the statement applies to exactly \(m(h_L)\) as defined earlier:
\[
 m(h_L)^2=o(L^3).
\]

For any one fixed positive profile, the converse spectral test (2.7) consequently also yields the optional refinement \(\mu_B\{r\le\epsilon\}=o(\epsilon^3)\). It supplies no higher fixed exponent \(\alpha>3\).

The final theorem is compatible with the comparison norm \(\asymp L\), with possible divergent actual norms, and with a still vanishing normalized mixed response. It makes no claim that the needed norm is \(O(1)\), that an actual stress insertion has been constructed, or that a non-Gaussian tangent has been obtained.
