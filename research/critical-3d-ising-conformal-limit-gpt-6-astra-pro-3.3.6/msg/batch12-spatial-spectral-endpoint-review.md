# B12 complete nonparticipant review: spectral and bounded-spin endpoint calibration

Reviewer: linear/cycle contributor. Unit: Ising 3.3.6. Date: 2026-10-09 UTC.

**Verdict: PASS, in precisely the stated auxiliary-law scope.** This review covers the entire [spectral endpoint manuscript](../work/batch12-spatial-spectral-endpoint.md), Sections 1–9 and SC1–SC25, including the bounded-spin construction, every claimed comparison and all exclusions. The frozen SHA256 is `c3a9502492ebb10e460d7c9f3c356f196af4f7dfa7e0f8add6e68aae26ef2b21`; the bytes were directly checked. No mathematical change or clarification is required.

## 1. Independence and dependencies

The reviewer did not participate in developing this calibration. The entire frozen manuscript was read and the construction was independently reconstructed below. The argument is analytic and exact; no numerical approximation to a Fourier integral or empirical decay exponent is used.

The companion [RF manuscript](../work/batch12-spatial-reflected-flux.md), SHA256 `f5dc52ec013655c0d2a986280a1ade803af520f760b1c03113592d0313c33a08`, supplies the definition of the ordered reflected functional and the physical comparison target. Its proof received a [separate complete review](batch12-spatial-reflected-flux-review.md). The estimates for \(K\) and \(S\) below do not apply RF's actual-Ising theorem to either auxiliary law. They are proved directly with that same functional.

The specified external targets were checked in [Duminil-Copin–Panis, 2404.05700v2](https://arxiv.org/html/2404.05700v2), Theorems 1.2–1.3, and the relevant [Aizenman–Duminil-Copin, 1912.07973v4](https://arxiv.org/pdf/1912.07973v4) spectral statements. These serve to identify the inequalities being calibrated, not to confer an Ising Gibbs specification on an auxiliary field. All fractional-kernel, Gaussian reflection-positivity and association steps needed for SC are supplied in the manuscript and independently checked here. No unverified outside theorem about fractional fields is an extra premise.

## 2. Finite covariance, positivity and both coordinate reflections

Near the origin \(\lambda(k)\asymp |k|^2\), so \(\lambda^{-3/4}\asymp |k|^{-3/2}\) is integrable in three dimensions. This proves finite positive \(Z\). The density is positive almost everywhere. A finite nonzero linear combination of distinct lattice characters is a nonzero trigonometric polynomial and has nonzero squared integral against that density. Thus SC5 proves strict positive definiteness for every finite set, rather than just semidefiniteness of the convolution operator. Normalization, translations and cubic symmetries follow directly.

The Laplace representation can be interchanged with the Fourier integral absolutely: the integral of \(t^{\alpha-1}e^{-t\lambda(k)}\) over \(t,k\) is exactly \(\Gamma(\alpha)Z\) up to the stated Fourier normalization. Its Fourier coefficient is the product of the three difference-of-Poisson kernels. Each is strictly positive at each integer site for \(t>0\), proving entrywise positivity. Positive definiteness and \(K(0)=1\) imply \(K(x)\le1\), with strict inequality for \(x\ne0\) by the two-site determinant.

The Stieltjes identity has the correct coefficient: after \(s=uv\), its remaining integral is \(\int_0^\infty v^{-\alpha}/(1+v)\,dv=\pi/\sin(\pi\alpha)\). For the one-dimensional resolvent, let \(r+r^{-1}=D+2\), \(0<r<1\). Then

\[
\sum_{m\in\mathbb Z}r^{|m|}e^{-ikm}
=\frac{1-r^2}{1-2r\cos k+r^2},
\qquad r^{-1}-r=\sqrt{D(D+4)}.
\]

These two identities verify exactly the prefactor in SC7. Under a site reflection, the longitudinal distance between a reflected \(x\) and \(y\) is \(x_1+y_1\); under the specified bond reflection it is \(1+x_1+y_1\). Transverse Fourier transformation therefore gives a squared absolute value with the nonnegative prefactor in the manuscript, and one extra factor \(r\) in the bond case. The sign chosen for transverse Fourier phases only conjugates the same squared expression.

For a finitely supported test function, the absolute value of each resolvent entry is bounded by its diagonal entry. Integrating the finite sum against the Stieltjes weight is consequently bounded by its coefficient sum times \(Z\). Thus the positive mixture preserves both reflection forms without a conditional-convergence issue at small \(s\) or transverse momentum zero. Translation and coordinate symmetry give all coordinate site and bond planes. No off-axis positive scalar spectral measure is involved.

## 3. Heat-kernel log-concavity and all stated MMS directions

The Poisson sequence, extended by zero to negative indices, has interval support and decreasing ratios \(t/(m+1)\); its reflection has the same log-concavity property. A log-concave nonnegative sequence with interval support has a Toeplitz matrix with nonnegative order-two minors: the inner-index product dominates the outer-index product with the same total index. Conversely, adjacent minors give log-concavity. Applying Cauchy–Binet to a finite set of intermediate indices proves nonnegative minors for the truncated Toeplitz product. Increasing those index sets and using convergence of the nonnegative convolutions proves the infinite-sequence assertion. This justifies the convolution step despite the Poisson sequences' one-sided infinite supports.

Their convolution \(p_t\) is positive, symmetric and log-concave. Symmetry and log-concavity imply \(p_t(1)\le p_t(0)\); decreasing ratios then imply monotonicity on nonnegative indices. Comparing the \(b\) ratios starting at \(a\) with those starting at zero gives

\[
\frac{p_t(a+b)}{p_t(a)}\le\frac{p_t(b)}{p_t(0)}.
\]

Applying this twice gives the lower norm comparison, while reducing the other two factors to \(p_t(0)\) gives the upper comparison using the coordinate of maximal absolute value. Positive integration preserves both directions in SC9. The same product representation is separately decreasing in each absolute coordinate, so SC10 follows since \(|2n-x_1|\ge|x_1|\) whenever \(x_1\le n\). This supplies the nonnegativity needed to discard terms in the reflected lower estimate.

## 4. Fourier comparisons, asymptotic coefficient and difference estimate

The density decreases separately in every \(|k_j|\in[0,\pi]\), giving SC11. On the axis,

\[
t^2[2(1-\cos t)]^{-\alpha}
=t^{2-2\alpha}\left(\frac{t}{2\sin(t/2)}\right)^{2\alpha}
\]

is increasing: both factors are increasing, and \(\sin u-u\cos u\ge0\) follows by differentiating it. The trigonometric identity in Section 4 is exact. Combining two nonnegative coordinate moduli with total at most \(\pi\), then adding the third, gives \(\lambda(k)\le2(1-\cos\|k\|_1)\). The negative exponent reverses this comparison and proves SC12. Finally \(\lambda^{1-\alpha}\le12^{1-\alpha}\), yielding SC13 with a finite constant. No claim equates it with the physical model's optimal infrared constant.

The dyadic symbol estimate in Section 5 is valid with the stated \(\gamma>-3\). On an annulus of radius \(\rho\), its \(L^1\) size is \(O(\rho^{3+\gamma})\); integrating by parts along a coordinate with maximal \(|x_j|\) gives the additional \((1+\rho|x|)^{-N}\) factor. The annuli below \(1/|x|\) sum as a convergent geometric series because \(3+\gamma>0\); those above it sum with the same final power when \(N>3+\gamma\). Smooth periodic pieces away from zero have arbitrarily rapid decay on lattice sites.

The differentiated expansion of \(\lambda\) shows that subtracting the cutoff homogeneous symbol leaves order \(2-2\alpha=1/2\). Hence its coefficient is \(O(|x|^{-7/2})\). The continuum homogeneous transform may be derived using the same gamma integral and the Gaussian Fourier transform: substitution \(u=|x|^2/(4t)\) yields the coefficient in SC15. At \(\alpha=3/4\), its numerator and denominator gamma factors cancel, leaving \(1/(2\pi)^{3/2}\). Dividing by \(Z\) gives exactly the stated positive \(A\).

Removing the homogeneous cutoff is legitimate in the distributional argument. The function \((1-\eta)|k|^{-3/2}\) vanishes near zero and each sufficiently high derivative is integrable at infinity. Distributional integration by parts therefore bounds its transform away from \(x=0\) by arbitrarily high inverse powers; choosing a maximal coordinate gives a uniform estimate in direction. No absolutely convergent integral of the uncut homogeneous symbol is falsely asserted.

For the first lattice difference, the multiplier \(e^{ik_j}-1\) raises the symbol order from \(-3/2\) to \(-1/2\). The same argument gives \(O(|x|^{-5/2})\); finitely many remaining sites are harmless. This proves both assertions in SC2 with the claimed normalizations and uniformity.

## 5. Sums, precise reflected endpoint estimate and small scales

The positive asymptotic and entrywise positivity imply a global comparison \(K(x)\asymp(1+|x|)^{-3/2}\). Dyadic cube or ball annuli then contribute order \(r^{3/2}\) to \(\chi\) and order one to \(B\). The resulting sums give SC16 for all real \(R\ge1\); monotonicity handles noninteger radii, and fixed constants absorb the bounded range. They also give the coarser real-space constraints in SC14 and the susceptibility upper ratio bounded by \(C(R/r)^2\). In fact the available ratio order is \(3/2\), so even setting \(r=1\) contradicts every proposed uniform lower exponent \(3/2+\varepsilon\). SC17 follows.

The native reflected lower bound uses a genuinely three-dimensional set of sites. With the stated inward rounding, there are order \(n^3\) sites in the retained block, their norms lie between \(n/4\) and \(\sqrt{3/8}\,n\), and their reflected norms are at least \(9n/4\). The positive leading coefficient in SC2 therefore leaves a fixed positive gap times \(n^{-3/2}\), while the uniform error is \(O(n^{-7/2})\). The retained neighbor has unchanged first coordinate, so its second factor is comparable to \(n^{-3/2}\). Each retained edge is internal. Nonnegativity of every other term proves SC18.

For the upper bound, the far half contributes at most \(Cn^{-3/2}\chi_K(n)\le C\). In the near half, the entire segment used for the difference estimate stays at norm at least \(n/2\). Its length is \(2h\), so its contribution is at most \(Chn^{-5/2}\). The neighbor variable \(t\ge0\) obeys \(|t-h|\le1\), hence \(q_K(2t)\le C(1+h)^{-3/2}\). In particular \(t=0\) allows only \(h=0\) or \(h=1\); the enlarged finite constant covers \(q_K(0)=1\), and \(h=0\) already has zero first difference. There are \(O(n^2)\) sites per slab. Thus the sum is bounded by

\[
Cn^{-1/2}\sum_{h=0}^{n}h(1+h)^{-3/2}\le C.
\]

This checks the potentially largest plane-adjacent term rather than discarding it. At any remaining positive integer \(n\), the edge \(x=0,y=e_2\) is internal; strict two-site positive definiteness gives \(K(2ne_1)<1\), and positivity gives \(q_K(2n)>0\). Consequently the finitely many small-\(n\) lower bounds can be absorbed into one positive constant. The exact original ordered functional therefore has order one on every positive integer scale.

For SC20, \(q_K(n)\asymp n^{-3/2}\), while \(\chi_K(4n)\asymp n^{3/2}\) and \(\sum_{k\le4n}(k+2)q_K(k)\asymp n^{1/2}\), including the onsite term. Both bracket contributions have the same order. This establishes the stated numerical calibration, without claiming a sharpness criterion or a temperature parameter for \(K\).

## 6. Gaussian law reflection positivity, including shared-plane sites

Strict finite covariance positivity supplies consistent nonsingular centered Gaussian marginals. The resulting stationary field has all the stated symmetries, and every finite orthant has positive probability. Passing to signs therefore yields full finite-pattern support and global spin-flip symmetry.

To check law-level reflection positivity independently, choose a common finite list of plus-half sites for the cylinder functions involved. Reflection invariance gives equal within-side covariance \(A\), and the covariance reflection form proved in Section 2 gives a real symmetric positive semidefinite cross matrix \(B\). The joint vector may be degenerate when sites lie on a site-reflection plane; the Gaussian characteristic formula remains valid in that case. For frequencies \(a,b\), it gives exactly SC21, with the positive sign on \(a^TBb\).

The kernel \((a,b)\mapsto a^TBb\) is positive definite, even though some of its entries can be negative. Each of its tensor powers is positive definite, and their exponential series converges on any finite list of frequencies. Thus \(e^{a^TBb}\) is positive definite. Multiplication by the two real diagonal factors in SC21 preserves the corresponding finite quadratic forms.

Characters span a dense subspace of the finite Gaussian \(L^2\) space: a vector orthogonal to them defines a finite complex measure, by \(L^2\subset L^1\), whose Fourier transform is zero, hence the measure itself is zero. The reflected bilinear form is continuous with respect to the two \(L^2\) norms by Cauchy–Schwarz and reflection invariance. It consequently extends from characters to bounded cylinder functions, including those using shared-plane coordinates. The coordinate sign map commutes with either reflection; composition of a bounded spin cylinder function with that map gives a bounded Gaussian cylinder function. Both types of law-level reflection positivity therefore pass to the spin field.

## 7. Association, arcsine covariance and its Fourier limitation

For a finite union of coordinates, the interpolation \(W=tZ+\sqrt{1-t^2}Z'\) has covariance blocks \(K,tK,K\). At \(0<t<1\), Gaussian covariance differentiation applied to \(f(Z)g(W)\) gives one half the sum over both cross blocks, which is precisely the right-hand side of SC22. Every matrix entry and every partial derivative of smooth increasing \(f,g\) is nonnegative. Integrating in \(t\) gives the product expectation at \(t=0\) bounded by the same-field expectation at \(t=1\). Mollification preserves monotonicity and boundedness, and dominated convergence at the finite Gaussian marginal extends this to the required increasing functions. In particular one can apply it to monotone functions of the signs; discontinuities are contained in Gaussian-null coordinate hyperplanes. This proves association, without asserting the stronger full GKS hierarchy.

For two standardized Gaussian coordinates, write them as projections of an isotropic planar Gaussian onto directions with angle \(\arccos u\). The two sign-disagreement sectors have total angle \(2\arccos u\), so their probability is \(\arccos u/\pi\). This independently gives \(S=(2/\pi)\arcsin K\), including the onsite value by continuity. Monotonicity of arcsine transfers both real MMS inequalities and the reflection difference sign.

Away from finitely many sites \(K\) is small. The cubic remainder in arcsine is \(O(K^3)=O(|x|^{-9/2})\), smaller than the existing \(O(|x|^{-7/2})\) error. Its first derivative is bounded there, so the coordinate difference estimate transfers as well. The sum and reflected estimates from Sections 5–6 can thus be repeated verbatim for \(S\), with a different positive leading coefficient. They yield SC24 and the same vanishing reflected/bubble ratio.

Finally, the continuous ratio \((\arcsin u-u)/u^3\), with its limit assigned at zero, is bounded on \([0,1]\). Hence the sequence \(H=S-(2/\pi)K\) is nonnegative and absolutely summable, since \(K^3\asymp |x|^{-9/2}\) at infinity. Its Fourier transform is bounded. The proposed density in SC25 is integrable and has Fourier coefficients \(S\). Uniqueness of finite spectral measures for a lattice covariance, or the equivalent positivity test against squared trigonometric polynomials, makes that density nonnegative almost everywhere. Adding its bounded correction to \(h_K\) preserves an upper bound \(C/\lambda\), because \(\lambda\le12\). Exact Fourier axis monotonicity and pointwise Fourier norm comparisons need not survive such a correction; the manuscript correctly declines to claim them for \(S\).

## 8. Accepted conclusion and precise boundary

Accepted for \(K\): all SC1–SC20 covariance claims, exact coordinate site/bond reflection positivity, the stated real and Fourier comparisons, decay and difference bounds, bubble and susceptibility orders, and the native reflected functional of constant order. Accepted for the sign field: full finite-pattern support, bounded Ising-valued coordinates, stationarity and symmetries, association, law-level coordinate reflection positivity, the real comparisons, the same endpoint orders and a Fourier infrared upper bound, precisely as stated in SC21–SC25.

These constructions do not give the actual nearest-neighbor critical Ising law. Full finite-pattern support is not a uniform conditional finite-energy estimate. Association is not the full GKS hierarchy. A numerical reflected inequality is not a current switching identity or a sharpness theorem. Neither construction has been assigned the original nearest-neighbor Gibbs specification or a physical critical temperature family. The manuscript states each of these limitations explicitly.

Thus the calibration demonstrates insufficiency of the enumerated two-point and positivity constraints for a positive normalized reflected flux. It does not refute that flux lower bound for the actual model, and it proves no non-Gaussian or conformal scaling limit. This is a complete nonparticipant review of the frozen manuscript; no old manuscript was altered and no unrelated finite-model scan was used.
