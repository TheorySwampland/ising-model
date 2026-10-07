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

## Dated supplement: axial second-order covariance

Date: 2026-10-07. The appended main-proof supplement, equations (47)–(60), passes independent reconstruction. The previous review remains unchanged. The new result establishes a second-order expansion on each canonical momentum axis, a finite weighted matrix moment, and a restricted reflection estimate with the transverse limit taken first. It does not improve the proved bound for a fixed compact three-dimensional source.

### Canonical axis and positive measure

The boundary representative from (37) gives a path-independent tangential corner limit for fixed nonzero normal momentum. This passage is uniform on every compact normal region away from zero: the normal derivative bound is uniform in tangential momenta, so the fibers and their limit are equicontinuous. A finite covering of such a region upgrades pointwise convergence to uniform convergence.

Near normal momentum zero, (30) controls both the nearby fiber and the axial limit by \(C(t^2+|k'|^2)\) from \(\kappa P\). Choosing the normal region small and then taking \(k'\to0\) proves uniform convergence on the full normal circle. Evenness and the continuous periodic endpoint convention handle negative momenta and \(\pm\pi\).

Consequently every normal Fourier coefficient converges along good tangential fibers, and every matrix Hausdorff inequality passes to the canonical axis. Polarizing the unique scalar measures constructs a positive matrix measure \(M_j\); the quadratic dependence is preserved by moment uniqueness. Since all coefficients annihilate \(\mathbf1\), so does the measure.

The exclusion of an atom at \(1\) is proved anew by the Riemann–Lebesgue lemma for the continuous axial density. It is not inferred merely from weak convergence of measures that individually have no such atom. The coefficients \(C_n^{(j)}\) are those of \(\mathsf F(te_j)\), not the point covariance at displacement \(ne_j\) and not an assumed absolutely convergent transverse covariance sum.

### Abel sum and axial derivative

The Abel step precedes, and justifies, absolute Fourier convergence. The Poisson value at the origin tends to \(\kappa P\), while the tail
\[
2\sum_{n\ge2}r^n C_n^{(j)}
\]
increases in matrix order as \(r\uparrow1\). Removing the two finite terms gives exactly (49). Taking the finite-dimensional trace proves \(\sum_{n\ge2}\|C_n^{(j)}\|<\infty\), so the subsequent cosine identity is valid everywhere:
\[
2\sum_{n\ge2}(1-\cos nt)C_n^{(j)}
=\kappa P-\mathsf F_j(t)-2(1-\cos t)C_1^{(j)}.
\]
Its sign and factor two are correct.

The full left side is positive and bounded by \(Ct^2P\). For every finite partial sum, division by \(t^2\) and the limit \(t\to0\) therefore bound the corresponding sum of \(n^2C_n^{(j)}\). Positivity and the trace give
\[
\sum_{n\ge2}n^2\|C_n^{(j)}\|<\infty.
\]
This order of argument avoids assuming second differentiability in order to prove it.

The moment kernel is exactly
\[
\sum_{n\ge2}n^2\lambda^{n-2}
=\frac{4-3\lambda+\lambda^2}{(1-\lambda)^3}.
\]
Its value at \(\lambda=0\) is \(4\). On the high part, the inverse-third Poisson kernel in (52) exceeds this expression by \(1/\lambda\). That difference is integrable there, and the low part of the displayed kernel is bounded. Thus (51) and (52) have the same integrability content. The loss quotient in (52) includes the correct denominator \(2(1-\cos t)\).

The weighted norm sum permits uniform twice differentiation of the cosine series, giving
\[
\mathsf F_j''(0)=-2C_1^{(j)}
-2\sum_{n\ge2}n^2C_n^{(j)}=2B_j.
\]
This verifies the coefficient and the retained lag-one term in (53). No sign of \(B_j\) follows from the positivity of the large-lag coefficients alone.

For the tail conclusion, the Hausdorff representation gives \(C_r^{(j)}\succeq C_n^{(j)}\) whenever \(2\le r\le n\). Hence, for large \(n\),
\[
n^3\|C_n^{(j)}\|
\le8\sum_{r=\lceil n/2\rceil}^{n}r^2\|C_r^{(j)}\|
\longrightarrow0.
\]
This proves (54) for the stated transverse zero-mode coefficients.

### Cubic form and local subtraction

The stabilizer of axis \(j\) exchanges the other two components. Its eigenspaces within the trace-free plane are the line through \(Pe_j\) and its orthogonal complement. Since \(|Pe_j|^2=2/3\), \(R_j=(3/2)(Pe_j)(Pe_j)^{\mathsf T}\) is the correctly normalized rank-one projection. Commutation with this stabilizer, followed by permutation of the axes, gives the same two real numbers \(b_L,b_T\) in (55).

The multiplier \(2B_j(1-\cos k_j)\) has axial quadratic coefficient \(B_j\). Its Fourier bilinear form is the \(B_j\)-weighted product of discrete gradients, with no extra factor. Thus (56)–(57) identify a specific finite-range contact correction. Its kernel is supported at zero and the six nearest neighbors, so it vanishes between coefficient supports at lattice distance greater than one.

After this subtraction the established remainder is globally \(O(|k|^2)\) near zero and \(o(t^2)\) on each axis. The proof does not interchange the finite inverse-third moment with a tangential limit. Uniform convergence of the unweighted densities alone would not permit that exchange. In particular, no joint \(o(|k|^2)\) remainder or new fixed-profile reflected estimate has been established.

### Transverse-first reflection limit

The additional estimate (58)–(60) is valid with its stated order of limits. At fixed \(N\), only finitely many normal coefficients occur. The transverse square average has normalized squared Fourier transform equal to a product Fejér kernel. The uniform fiber convergence already proved identifies each limiting coefficient, and therefore gives the finite sum in (59). This remains a limit of actual finite observables.

All contributing normal centers are greater than \(\delta N\), so their reflected separation is at least \(2\delta N\). For each prescribed sum \(r=n+m\), there are \(O(N)\) possible ordered pairs. Boundedness of the profile and matrix Cauchy–Schwarz therefore give
\[
0\le J_N\le C_hN\sum_{r\ge2\delta N}\|C_r^{(j)}\|
\le\frac{C_h}{N}\sum_{r\ge2\delta N}r^2\|C_r^{(j)}\|
=o(N^{-1}).
\]
The positivity is inherited from reflection positivity of the finite observables. For smooth profiles, the earlier gradient bound in this same transverse-first limit is \(O(N^{-1})\): its tangential boundary contribution vanishes as \(L\to\infty\) at fixed \(N\).

No rate uniform in \(N\) for that transverse limit is proved. Thus the conclusion does not apply with \(L\asymp N\), and the existing \(O(N)\) bound for fixed compact symmetric or midpoint sources is unchanged.

Supplement review complete for equations (47)–(60). An additional independent audit of the Abel, weighted-moment, and coefficient-decay argument also passed. The full main proof through (60) is reviewed.

## Dated supplement: midpoint source equivalence

Date: 2026-10-07. The appended main-proof supplement, equations (61)–(73), passes independent reconstruction. The previous review remains unchanged. The new result bounds the difference between the centered midpoint and symmetric sources at their original unnormalized coefficients. Its intrinsic hypothesis for vanishing is \(\chi_N=o(N^2)\); this hypothesis is not asserted unconditionally.

### Susceptibility and distant correlation

The fixed-factor comparison uses only the actual spin covariance. For integer \(M\), each displacement \(z\in\Lambda_M\) has at least \((M+1)^3\) ordered realizations inside \(\Lambda_M\). Since the state is spin-flip invariant, the variance of its spin sum is therefore at least \((M+1)^3\chi_M\).

For \(M=\lceil AN\rceil\), partition this block into \(J\le C_A\) boxes of diameter at most \(N\). Each box sum has variance at most its number of sites times \(\chi_N\). The ordinary covariance norm triangle inequality, followed by Cauchy–Schwarz over the \(J\) boxes, bounds the full variance by \(J|\Lambda_M|\chi_N\). The ratio \(|\Lambda_M|/(M+1)^3\) is at most \(8\), proving \(\chi_{AN}\le C_A\chi_N\). This also bounds \(\chi_M\), with the harmless fixed enlargement \(M\le(A+1)N\). The argument works for real \(N\ge1\), including the stated integer rounding.

For the bubble sum, set \(L=\sqrt{\chi_M}\ge1\). The infrared envelope and cubic-shell counting give \(\sum_{|z|_\infty\le L}G(z)^2\le CL\). On the complement inside \(\Lambda_M\), one factor is at most \(C/L\), so the sum is at most \(C\chi_M/L\). If \(L>M\), the complement is empty and the first estimate still suffices. Thus the bubble over a fixed multiple of the source scale is bounded by \(C_A\sqrt{\chi_N}\), as required in (64).

The primary [Aizenman–Duminil-Copin Proposition 5.1, equation (5.4)](https://arxiv.org/html/1912.07973v4#S5.SS1) was checked directly. It compares \(G(u)\) and \(G(z)\) when \(|z|_\infty\ge3|u|_\infty\). With \(b=\min(\delta/4,1/2)\), every \(u\in\Lambda_{\lfloor bN\rfloor}\) satisfies this condition whenever \(|z|_\infty\ge\delta N\). The averaging box lies in \(\Lambda_N\) and contains at least \(c_\delta N^3\) sites for large \(N\). Hence (65) holds uniformly over every such \(z\), without an upper-distance cutoff. This uses the actual critical two-point function and does not assume radial monotonicity or a pointwise scaling limit.

### Centering, support, and the two norms

Reindexing the symmetric source gives the edge coefficient \([f(x/N)+f((x+e_i)/N)]/2\). Its total signed coefficient sum is zero because each directional sum equals \(\sum_xf(x/N)\). Consequently replacing each bond by its centered version leaves that source unchanged, and subtracting it from the explicitly centered midpoint source gives exactly (66).

The midpoint error of a fixed \(C_c^2\) profile is \(O(N^{-2})\), with \(O(N^3)\) possible edge coefficients and total absolute mass \(O(N)\). The support remains in a fixed enlarged physical compact set. Its positive time gap survives the finite endpoint shifts, so both reflection positivity and the distant-correlation estimate apply to the same observable at the original plane.

For ordinary variance, the Griffiths and Lebowitz inequalities bound the absolute contribution of signed coefficients by two nonnegative products of spin correlations. Each row is a finite sum over displacements in a fixed enlarged box, with only bounded endpoint shifts. Applying \(2ab\le a^2+b^2\) and (64) gives
\[
\operatorname{Var}R_N
\le C_fN^{-4}N^3\sqrt{\chi_N}
=C_f\left(\frac{\chi_N}{N^2}\right)^{1/2}.
\]
The mean is exactly zero, so this is also \(E R_N^2\).

For the reflected form, every endpoint displacement in both Lebowitz products has size at least a fixed positive multiple of \(N\). Equation (65) bounds each correlation by \(C_f\chi_N/N^3\). The square of the total absolute coefficient mass is \(O(N^2)\), giving
\[
0\le\|R_N\|_\theta^2
\le C_fN^2\left(\frac{\chi_N}{N^3}\right)^2
=C_f\left(\frac{\chi_N}{N^2}\right)^2.
\]
Its lower bound is actual site-reflection positivity for the centered positive-half observable. The ordinary and reflected estimates use different summations; neither is obtained by silently replacing one covariance with the other.

### Tightness consequence and response scope

For the nonnegative plateau test in (70), the Ising four-point inequality gives \(E X_N^4\le3(E X_N^2)^2\), where \(X_N=\Phi_N(\varphi)\). Applying Paley–Zygmund to \(X_N^2\) yields
\[
\mathbb P\!\left(X_N^2\ge\tfrac12 E X_N^2\right)\ge\frac1{12}.
\]
Therefore tightness along the specified subsequence forces bounded second moments along that same subsequence. Otherwise these probabilities contradict tightness at arbitrarily large fixed thresholds. This inference does not identify the moments of a weak limit.

Since \(\varphi\ge1\) on \([-1,1]^3\), positivity of all spin correlations permits restriction of its variance to \(\Lambda_N\times\Lambda_N\). Each displacement in \(\Lambda_N\) occurs at least \((\lfloor N\rfloor+1)^3\) times. The resulting lower bound is precisely (71), and bounded variance gives \(\chi_N\le CN^{3-2\Delta}\). Substitution into the intrinsic estimates proves the powers \(N^{(1-2\Delta)/2}\) for ordinary variance and \(N^{2-4\Delta}\) for the squared reflection norm. Both vanish when \(\Delta>1/2\). Only tightness of this one fixed test is used; existence of the law subsequence itself remains a premise.

Taking the square root of the reflected bound gives \(\|R_N\|_\theta\le C_fr_N\). Reflection Cauchy–Schwarz proves (73), and the reverse triangle inequality bounds the difference of the two source norms by the same quantity. These conclusions concern norms rather than their squares, and response convergence requires the stated bounded comparison norms. Ordinary response convergence against uniformly \(L^2\)-bounded observables follows from the ordinary bound.

The supplement does not establish a vanishing outgoing-source remainder, a uniform norm for either stress source, a nonzero separated response, or identification with a global Ward score. Its result is the stated conditional equivalence of the exact midpoint and symmetric conventions.

Supplement review complete for equations (61)–(73). An additional independent audit of the susceptibility comparison, bubble estimate, primary MMS input, and tightness consequence also passed. The full main proof through (73) is reviewed.

## Dated supplement: uniform fiber moment and finite window

Date: 2026-10-08. Equations (74)–(89) of the saved main supplement pass independent reconstruction. This review read that supplement in full, checked its field and transfer definitions in (1), (10)–(20), its exact covariance input (42), and the axial argument (47)–(60). The additional pointwise input is the adopted theorem (4) in the [anisotropic fusion adoption review](anisotropic-fusion-adoption-review.md), whose blob is `a0bc42f1bbc8a8862aa6892c0e8a21fd1af27506`. The reviewed main blob is `7ad6c5be7ad6abd0fca5d79ffc0e8c81d71b3d0a`.

The new conclusions are a uniformly bounded positive second moment over all tangential fibers, and an explicit finite-window error for actual positive-half observables. The earlier fixed compact-source bound remains unchanged.

### Input and Fourier representative

The adopted estimate concerns exactly the same symmetric trace-free field, centering, and critical free state. Taking zero differences in its first argument and a fixed number of center differences in its second gives (74), with equivalent Euclidean and maximum norms absorbed into the constants. These are lattice translations of the whole local field. The proof does not replace them by differences of the spin separation inside a bond.

The dependency is not circular: the already proved estimate (42) supplies the peer hypothesis (HQ); that transfer theorem yields the subsequently adopted pointwise estimate; the new supplement combines this estimate with the earlier axial moment (51). Neither the new fiber moment nor the finite-window conclusion is used to establish (42) or the adopted transfer theorem.

The zero-order bound is summable in all three displacement coordinates. Hence the full Fourier series defines a continuous representative of the original covariance multiplier, and each transverse series in (75) converges absolutely. The uniform tangential passage before (48) identifies its value on the axis with the earlier canonical restriction. Thus the identity \(\mathsf K_n^{(j)}(0)=C_n^{(j)}\) is justified, rather than a choice of values for an almost-everywhere multiplier.

Axial coordinate reflections preserve each component of the symmetric field without shifting its center. This gives the required evenness in each tangential coordinate. Together with covariance symmetry and translation invariance, it makes the fiber matrices real symmetric. Their null vector \(\mathbf1\) follows from the exact trace-free identity for \(Q\).

### Tangential estimate and the weighted split

For fixed normal separation \(n\ge2\), two-dimensional shell summation of \((n^2+|z|^2)^{-5/2}\) gives the mass bound \(Cn^{-3}\). Inserting \(|z|^2\) gives \(Cn^{-1}\), since
\[
 \int_0^\infty r^3(n^2+r^2)^{-5/2}\,dr
 =\frac{C}{n}.
\]
The same summation after \(m\) fixed tangential differences gives \(C_mn^{-3-m}\). The first moment is absolutely convergent and vanishes by evenness.

Subtracting this zero first moment and using the quadratic exponential remainder proves the first line of (77) for every displayed torus representative \(p\). For the second line, one coordinate satisfies \(|p_\ell|\ge|p|/\sqrt2\). Summation by parts in that coordinate, justified by absolute convergence of the translated series, supplies the factor \(|e^{ip_\ell}-1|^m\). On \([-\pi,\pi]\), its modulus is bounded below by \(2|p_\ell|/\pi\). Taking the smaller of the resulting bound and the zero-order bound gives \(C_mn^{-3}(1+n|p|)^{-m}\), including \(p=0\).

Write \(q=|p|\). Below the real threshold \(q^{-1}\), the difference from the axial fiber contributes at most
\[
 Cq^2\sum_{2\le n\le q^{-1}}n\le C.
\]
Above that threshold, the second-difference bound contributes at most
\[
 Cq^{-2}\sum_{n>q^{-1}}n^{-3}\le C
 \qquad(0<q\le1).
\]
The existing axial moment controls the remaining lower part. The same second-difference bound applies directly when \(q\ge1\); at \(q=0\), (51) is the desired estimate. Empty lower sums and nonintegral cutoffs cause no exception. This proves (78) with constants uniform in both the tangential momentum and the three normal axes.

### Positive measure and differentiation

Every finite Hausdorff combination is continuous in \(p\). Its almost-everywhere positivity therefore extends to every momentum. Applying the scalar Hausdorff theorem to quadratic forms and using uniqueness for polarization constructs the positive matrix measure in (80). Its total mass is \(\mathsf K_2^{(j)}(p)\), and it annihilates \(\mathbf1\). The bound \(\|\mathsf K_n^{(j)}(p)\|\le Cn^{-3}\) excludes an atom at \(1\).

The kernel identity in (81) is exact:
\[
 \sum_{n\ge2}n^2\lambda^{n-2}
 =\frac{4-3\lambda+\lambda^2}{(1-\lambda)^3}.
\]
In particular, its value at \(\lambda=0\) is \(4\), so no lag-two contribution is lost. Positive partial sums and monotone convergence justify integration up to the singular endpoint. For a positive matrix, its operator norm is at most its trace; conversely, the trace here is at most twice the norm because the matrix acts on the two-dimensional trace-free space. These facts verify both directions of the comparison used in (81).

The numerator of the kernel lies between \(2\) and \(4\) on \([0,1]\), proving (82). On the high half of that interval, the additional Poisson factor \((1+\lambda)/\lambda\) is at most \(3\), so the stated high-part bound follows as well. This establishes uniform boundedness of the inverse-third moments. It supplies no uniform integrability near \(\lambda=1\).

For each fixed \(p\), the weighted absolute series allows two normal derivatives, uniformly in the normal coordinate. The lag-one term is retained with the factor \(-2\cos t\), and is uniformly bounded by the zero-order covariance sum. This gives the formula and uniform bound in (83). The proof does not assert uniform convergence of the differentiated tails over \(p\), so it does not imply joint continuity of the second derivatives at zero momentum.

### Actual finite observable and window error

The sampled coefficients in (84) have finite support for every pair of real scales \(N,L\ge1\). Once \(\delta N>1\), every spin endpoint in every contributing symmetric bond lies strictly in the original positive half-space. Reflection consequently acts on a legitimate finite observable, with zero expectation, and introduces neither an auxiliary state nor an infinite-plane conditioning operation.

Reflecting the center at normal coordinate \(n\) sends it to \(-n\), so the reflected covariance has normal separation exactly \(n+m\). Fourier inversion in the two tangential coordinates therefore gives (85) with the factor \(dp/(2\pi)^2\). For large \(N\), all these lags are at least two. The measure in (80) represents \(J_N(p)\) as the integral of the quadratic form of
\[
 \sum_n\lambda^{n-1}h(n/N),
\]
which has precisely the power needed for \(\lambda^{n+m-2}\). Thus \(J_N(p)\ge0\); independently, the finite observable has a nonnegative reflection norm.

There are \(O_h(N^2)\) contributing ordered pairs, with each denominator \(n+m\ge2\delta N\). The first line of (77) gives \(|J_N(p)-J_N(0)|\le C_hN|p|^2\), as in (86). Boundedness and the fixed support gap of \(h\) suffice; no derivative of \(h\) is used.

For the tangential sample \(b_L(z)=L^{-1}g(z/L)\), each nearest-neighbor coefficient difference is \(O_g(L^{-2})\). Only \(O_g(L^2)\) sites contribute because \(g\) has fixed compact support. Discrete Parseval and the torus comparison between \(|p|^2\) and the sum of squared difference symbols prove (87), uniformly for real \(L\ge1\). Integrating (86) against \(|\widehat b_L|^2\) gives exactly the error \(C_{h,g}N/L^2\) in (88). The factor \(\|b_L\|_{\ell^2}^2\) multiplying the axial value is retained; no Riemann-sum limit for that factor is needed.

For each prescribed integer \(r=n+m\), at most \(C_hN\) ordered pairs occur. The axial weighted tail therefore gives
\[
 0\le J_N(0)
 \le\frac{C_h}{N}
 \sum_{r\ge\lceil2\delta N\rceil}r^2\|C_r^{(j)}\|
 =o(N^{-1}).
\]
For sufficiently large \(N\), the displayed lower cutoff is already at least two. The bounded coefficient mass from (87) and the error in (88) now imply \(Nm_{N,L_N}^2\to0\) whenever \(L_N/N\to\infty\). Both scales may be real and may tend to infinity simultaneously.

### Scope

The simultaneous statement is for the smooth tangential window in (84). The proof gives no corresponding \(N/L^2\) error for a hard square indicator. At \(L\asymp N\), it yields only \(m_{N,L}^2=O(N^{-1})\) with the square-root area normalization; restoring the original tangential amplitude multiplies the squared norm by \(L^2\) and recovers the existing \(O(N)\) compact-source order.

The momentum split leaves a bounded contribution at \(n|p|\asymp1\), rather than a contribution proved to vanish. Consequently the new uniform moment does not remove the possible angular degree-two remainder, justify exchanging the weighted moment with \(p\to0\), or establish a joint quadratic Taylor expansion. No separated response lower bound, uniform compact stress norm, or N/F certificate follows from this supplement.

Supplement review complete for equations (74)–(89), with the earlier review preserved verbatim. The full main proof through (89) is reviewed.

## Dated supplement: logarithmic cutoff and signed plane response

Date: 2026-10-08. Equations (90)–(103) of the saved main supplement pass independent reconstruction. The reviewed main blob is `4e0d10852acbb972706ab5a314b32c6c73a584bb`, with SHA256 `c2e7d45d748a070b5b7e67902e2458287103a8a9feaa4d3261b5beaf37339d2b`. This review independently read the complete new supplement, the field and reflection definitions, (42), the axial weighted tail (51), the susceptibility estimate (65), the tightness consequence (70)–(71), and the fiber estimates (74)–(89).

The [anisotropic fusion adoption review](anisotropic-fusion-adoption-review.md), blob `a0bc42f1bbc8a8862aa6892c0e8a21fd1af27506`, was read in full. The [Dirichlet transfer proof](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/dirichlet-fusion-transfer.md) was independently reconstructed, especially its common-cut geometry (DF8)–(DF10), finite-source filtering (DF13), point test (DF21), and one-sided argument (DF24)–(DF28). Its current blob `2b6c7512428873a6c0e158b45af5ebe0dfcb61b4` differs from the adopted blob `a51e8ffcc5823000693a74635c7f653fd8845463` only in opening provenance and status paragraphs; the mathematical transfer argument is unchanged.

The new conclusions are a finite source with unit amplitude on a physical disk and squared reflection norm \(o(N)\), together with an actual signed whole-plane response that is \(o(\nu_N\sqrt N)\). The second conclusion uses the response tail and is additional to a finite-window norm estimate.

### Arbitrary coefficient and finite capacity estimate

For every real finitely supported tangential coefficient \(b\), the Fourier identity in (85) gives
\[
 \|A_N(b)\|_{\theta_j}^2
 =\int |\widehat b(p)|^2J_N(p)\,\frac{dp}{(2\pi)^2}.
\]
All local spin endpoints are strictly on the positive side once \(\delta N>1\), regardless of the tangential diameter. Axial reflection preserves each component of the symmetric field and sends the normal separation to exactly \(n+m\). Thus this is the actual positive reflection form for a finite centered observable.

Subtracting \(J_N(0)\|b\|_2^2\), using \(|J_N(p)-J_N(0)|\le C_hN|p|^2\), and comparing \(|p|^2\) with the squared nearest-neighbor difference symbols proves both lines of (91). No smoothness or amplitude normalization of \(b\) is needed. The profile \(h\) is only bounded and supported at a fixed positive normal gap; the argument never estimates a normal derivative of \(h\). Positivity of \(J_N(0)\) and the weighted axial tail give \(d_N\ge0\) and \(d_N\to0\).

For the clipped logarithm in (92), a nonzero edge difference is at most \(C/[\max(aN,|z|)\log R]\), and occurs only in the annulus enlarged by one lattice step. A two-dimensional shell contains \(O(r+1)\) sites. Summing squared differences therefore gives \(C/\log R\), with the inner and outer boundary shells contributing at most \(C/(\log R)^2\). This remains uniform for real radii, since \(aN\ge2\) and \(R\ge e\).

The core contributes \(O_a(N^2)\) to the squared coefficient mass. In the annulus the relevant integral satisfies
\[
 \frac1{(\log R)^2}
 \int_{aN}^{aNR}r\big[\log(aNR/r)\big]^2\,dr
 \le\frac{C(aNR)^2}{(\log R)^2}.
\]
Unit-width shell comparison and the bounded boundary terms give the same lattice estimate. These calculations establish (93), including its constants independent of \(N,R\), and substitution into (91) gives (94).

The existence assertion following (94) also includes zero defects. For example, for large \(N\), the choice \(R_N=(d_N+N^{-1})^{-1/4}\) tends to infinity and obeys \(d_NR_N^2\le\sqrt{d_N}\to0\). Every source in this sequence is finite and retains exactly its original central coefficients. Its growing lateral support is an essential part of the conclusion.

### Packet seminorm at the original and native plane

Compactness of \(K\subset\{y_j>0\}\) gives a fixed positive lower bound for its normal coordinate. Hence every endpoint and reflected endpoint in the squared seminorm of a centered pair are separated by \(c_KN\). Lebowitz removes the internal pairing and bounds the remaining covariance by two products of cross-plane correlations. Equation (65) bounds each factor by \(C_K\chi_N/N^3\), so the seminorm of each centered pair is at most \(C_K\chi_N/N^3\). The triangle inequality in the reflection Hilbert quotient proves
\[
 \|P_N\|_{\theta_j}
 \le\sum_{u,v}|c_{uv}^{(N)}|
       \|\sigma_u\sigma_v-G(u-v)\|_{\theta_j}
 \le C_K\nu_N.
\]
This verifies (96) for arbitrary real signed coefficients. Repeated pairs merely enlarge the allowed coefficient mass. A coincident centered pair is identically zero and causes no exception.

The input (65) controls all displacements beyond a fixed multiple of \(N\), not just a shell near \(N\). Its primary MMS statement was checked in [Aizenman–Duminil-Copin, Proposition 5.1 and equation (5.4)](https://arxiv.org/html/1912.07973v4#S5.SS1): in three dimensions, correlations at a point of maximum norm at least three times another's are no larger. Averaging over a box of radius \(\lfloor\min(\delta/4,1/2)N\rfloor\) gives the displayed susceptibility bound with \(c_\delta N^3\) comparison sites. This is the precise uniformity needed for arbitrarily distant native cuts.

For \(x=z+ne_j\), \(|z|\ge a_0N\), and \(\delta N\le n\le MN\), the reflected packet fits in a box of diameter \(O_K(N)\), while its distance from \(x\) is comparable to \(|z|\). Enlarging the fixed \(a_0\) makes that packet box and a sufficiently small source box fit inside the two boxes used in (DF8). The three native normals form a unimodular basis and separate every source endpoint from every packet endpoint. The prescribed inward translation consumes only a fixed fraction of the separation, leaving a common gap \(c|z|\). The finitely many fixed-order source translations used by the cutoff argument fit after increasing the geometric threshold.

In every required reflection form the inward-translated packet consequently has all cross-reflection endpoint distances at least \(c|z|\ge c'a_0N\). Applying (65) at the original scale \(N\) and repeating the centered-pair triangle inequality gives the same bound \(C_K\nu_N\), uniform over these geometries. Native reflections and translations preserve internal displacements up to lattice symmetry, so they also preserve the exact centering. No internal separation condition on a pair is introduced.

### One-sided transfer for the whole signed packet

The extension of the adopted one-sided proof can be made directly at the signed-form level. For each of the three native directions and each fixed difference order \(q\), the positive contraction contributes the spectral cost \(C_q|z|^{-q}\). The source reflection seminorm costs \(C\mathcal D(f)^{1/2}\) by (HQ), while the external packet costs \(C_K\nu_N\) by the preceding argument. Thus the analogue of (DF25) is
\[
 \left|\sum_x\overline{f(x)}^{\mathsf T}
       \nabla_v^q\operatorname{Cov}(Q(x),\theta_jP_N)\right|
 \le C_q\nu_N|z|^{-q}\mathcal D(f)^{1/2}
\]
for every finite source in the selected box. Linearity retains the complete packet and its signs. Each native transfer acts only in its own reflection space.

Put \(r\asymp|z|\), take the finite source cutoff \(\chi\), and apply the ordinary filter \((r^{-2}I+L)^{-1/2}\) as in (DF26). The actual test source is always a cutoff times the filtered vector, hence remains finite and in the required box. The cutoff product estimate yields \(\|\nabla_v^q u_r\|_2\le C_q\nu_Nr^{-q}\). Taking the fixed order \(s=3\) gives \(\|A_{r,3}^{1/2}u_r\|_2\le C\nu_N\). The squared point-test cost in (DF21) is \(Cr^{-5}\), because \(2s=6>5\). Their product proves (97), with exponent \(-5/2\) and the displayed susceptibility normalization. This reconstruction uses neither point-field approximation nor regularity in the internal spin separation.

### Absolute response and logarithmic error

At fixed \(N\), the normal sum has \(O_h(N)\) terms. The bounded tangential region is finite, while the far point estimate is summable in two dimensions. Therefore \(\mathcal B_N\) in (98) is an absolutely convergent scalar sum. Shell summation gives
\[
 N\sum_{|z|\ge TN}|z|^{-5/2}
 \le C\sqrt N\,T^{-1/2},
\]
which proves (99) after multiplying by \(\nu_N\) and the fixed profile bound. The constants are independent of the number and signs of the packet coefficients, except through \(\nu_N\).

The coefficient error vanishes on the central disk. On the transition annulus it is exactly \(\log(|z|/(aN))/\log R\). Its weighted shell sum is bounded by
\[
 \frac{C\nu_N\sqrt N}{\log R}
 \int_1^R u^{-3/2}\log u\,du
 \le\frac{C\nu_N\sqrt N}{\log R}.
\]
The integral to infinity is finite. Unit-width lattice shell bounds give the same estimate with a constant independent of the real radii. Beyond the outer radius, (99) gives \(C\nu_N\sqrt N R^{-1/2}\), and \((\log R)R^{-1/2}\) is bounded for \(R\ge e\). These facts prove (100). Absolute values are used to control this difference; Cauchy–Schwarz is subsequently applied to the original signed cap response. No positivity of a mixed response is assumed.

### Optimization and zero case

For \(0<d_N\le e^{-4}\), set \(\ell=\log(1/d_N)\ge4\) and \(R=e^{\ell/4}\). The bracket in (94) becomes bounded by a constant times
\[
 e^{-\ell}+\frac{16e^{-\ell/2}}{\ell^2}+\frac4\ell
 \le\frac C{1+\ell}.
\]
This proves (101). Cauchy–Schwarz at the original plane, together with (96), bounds the signed cap response by \(C\nu_N\sqrt{N/(1+\ell)}\). Equation (100) contributes at most \(C\nu_N\sqrt N/\ell\), which fits under the same bound. Thus (102) follows with constants independent of the coefficient list and \(N\).

When \(d_N=0\), fix that sufficiently large \(N\) and let \(R\to\infty\). Equation (94) drives the finite-source seminorm to zero, while (100) drives its signed response to the already defined scalar sum. Cauchy–Schwarz therefore proves \(\mathcal B_N=0\). There is no infinite-plane reflection vector in this argument. If \(\nu_N=0\), positivity of \(\chi_N\) forces all displayed coefficients to vanish, so the response is separately zero. On every sequence with \(\nu_N>0\), dividing (102) by \(\nu_N\sqrt N\), and treating zero defects as above, proves (103).

For the fixed-power normalization in (70), a smooth product packet has coefficient mass at most \(CN^{2\Delta-6}N^6=CN^{2\Delta}\). Equation (71) gives \(\chi_N\le CN^{3-2\Delta}\) on the specified law subsequence, so \(\nu_N\le C\). The same estimate holds for a fixed finite linear combination by the triangle inequality for coefficient mass. Consequently \(\mathcal B_N=o(\sqrt N)\) there. The law subsequence is used only for this susceptibility upper bound; the normalized conclusion (103) does not require it.

### Scope

The supplement establishes a new norm gain for the finite logarithmic source and a vanishing gain for an actual signed plane response. It does not show that the enlarged source preserves a prescribed compact source's response: the entire added annulus can contribute at the original \(\nu_N\sqrt N\) scale. Nor does it supply a separated response lower bound, a uniform compact stress norm, or an N/F certificate. The spatial tail estimate used in (99)–(100) does not imply uniform integrability of the weighted transfer measures, remove the spectral transition at \(n|p|\asymp1\), or establish joint second-derivative continuity.

Supplement review complete for equations (90)–(103). The earlier 36,571-byte review was preserved verbatim. The full main proof through (103) is reviewed.
