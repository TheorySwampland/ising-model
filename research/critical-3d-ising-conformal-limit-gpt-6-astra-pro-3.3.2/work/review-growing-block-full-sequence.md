# Independent review of growing-block normalization

Reviewed 2026-10-06 by the full-sequence research task.

Reviewed draft: [growing-block normalization](growing-block-normalization.md).

## Verdict

All substantive claims pass. The microscopic-block rate, the actual-model macroscopic positive lower limit, the diagonal quantifiers, the exact majority coefficient formula, and the normalized coefficient-growth statement are correct. No mathematical correction is required. The note carefully distinguishes a limitation of its absolute-coefficient estimate from a limitation of the majority observable itself.

## Symmetric linear-block bound

Reindexing yields exactly X_N(T_(R,N)f−f); the sign of the translation is correct. The cube average of z is zero and its average squared Euclidean norm is R(R+1). Taylor's integral remainder therefore bounds the weighted sup seminorm by C(R/N)²p_(s,2)(f) for 1≤R≤N. Bounded physical translations preserve the required Schwartz weights uniformly. Applying the common covariance bound and an even moment above the requested p gives the claimed all-Lp estimate. The same seminorm estimate supplies the characteristic-functional equicontinuity needed for strong-dual convergence to zero.

This estimate does not compare different observation scales. Both sides use the same N and the same normalizer b_N. The draft correctly avoids inferring a normalizer ratio from it.

## Native macroscopic obstruction

For R_N/N→θ>0, the discrete uniform cube measures converge to the continuum uniform cube measure; all their supports lie in one compact set. The convolution convergence therefore holds in every Schwartz seminorm, including weighted derivatives.

The native compactness theorem and moment bounds provide a covariance tangent Q along every selected mesh subsequence. Approximate physical stationarity follows from lattice rounding and the common covariance envelope. Hence Q has a positive tempered spectral measure ν. The normalization gives Q(ψ,ψ)=1.

The C/|h| tail bound is correctly derived from N⁶q(L), the lower bound N³χ_(N/4), MMS q(L)≤Cχ_L/L³, and χ_L/χ_(N/4)≤C(L/N)². If ν were supported only at zero, positivity makes it a multiple of δ₀, so Q(ψ,τ_hψ)=Q(ψ,ψ)=1 for every h. The tail bound rules this out. No rotation symmetry or homogeneity is used.

The cube multiplier is a product of sinc factors. At every nonzero p, at least one factor has modulus strictly below one, while every factor has modulus at most one. Thus the product cannot equal one away from zero. The Gaussian test has nonvanishing Fourier transform everywhere. Its convolution residual therefore has strictly positive variance in every covariance tangent.

The proof of a positive full-family liminf is valid: if the variances approached zero on a sequence, compactness would select a tangent, moment convergence and the varying-test covariance bound would identify the limit as that tangent's strictly positive residual variance, a contradiction. This argument does not need a uniform positive constant for all tangents established in advance; sequential compactness supplies the uniform conclusion. The Gaussian test's noncompact support is permitted because it is Schwartz and all estimates were proved there.

## Diagonal construction

The fixed-local theorem gives uniform tail thresholds for each fixed finite list of tests and moments. Choosing increasing thresholds N_j and imposing N_j≥j diam(supp H_j) yields a valid diagonal family with relative support diameter at most 1/j. It does not produce a prescribed power growth of support. The bounded scalar error array correctly demonstrates that fixed-parameter convergence plus boundedness supplies no such rate. The native linear-block theorem independently rules out a universal extension to proportional support.

## Majority coefficients and projection normalization

The derivative of odd majority with respect to one spin is the indicator that the remaining 2k spins tie. Conditional on that tie, the generating polynomial (1+t)^k(1−t)^k gives the stated coefficient for each odd cardinality. Multiplication by the number of subsets yields the exact integral formula for the absolute coefficient sum. Endpoint Laplace asymptotics give the integral asymptotic 2^k/k, and Stirling's formula then gives A_m∼2^(k+1)/√(πk)∼2^(m/2+1)/√(πm). Both constants check.

A nearest-neighbor spanning tree of the cube has a unique edge subset with any prescribed even boundary. Expanding its edge spin products and applying GKS gives g(B)≥q(1)^(m−1), which proves both sides of the D_H bound.

For the majority amplitude upper bound, conditioning on the distant spin produces stochastically ordered ferromagnetic measures. Under a monotone coupling, a change of majority requires at least one changed coordinate, so its difference is bounded by the sum of coordinate differences. Spin-flip symmetry turns this into the displayed correlation inequality and the upper bound L≤m.

For the lower bound, conditional FKG makes the conditional covariance of majority and the remote spin nonnegative. The covariance of their conditional means, conditioning on σ_z, is exactly E[Maj σ_z]G(x−z) by spin-flip symmetry. At least one z has E[Maj σ_z]≥1/m because their sum is E|M_B|≥1. Thus L≥1/m>0. The stronger lower bound follows from E|M_B|≥√(Var M_B/3), using fourth-moment pairing and interpolation.

Since D_(H/L)=D_H/L for positive L, these bounds give precisely the exponential lower and upper estimates after projection normalization. No conclusion about the best possible composite-field moment constant follows from the absolute Fourier coefficient sum, and the note states that limitation explicitly.

## Disposition

The note provides a valid actual-model obstruction to replacing a proportional-scale block by its fixed-local spin projection, together with a quantitative valid microscopic regime. It establishes no full spin-field limit, fixed exponent, or pure-power amplitude, and does not claim otherwise.

## Supplement: independently reviewed stronger finite-scale and diagonal results

The additions (4.6)–(4.11) and the strengthened all-Schwartz diagonal argument in Section 5 also pass.

For the Hilbert-space comparison, if \(|u|_\infty\le R\), the cube overlap has at least one eighth of the cube's sites. The squared triangle inequality gives \(d(u)\le2d(z)+2d(z-u)\); summing over the overlap yields the factor 32 in (4.7). Decomposing \(H\) into \(q=\lceil|H|_\infty/R\rceil\) admissible integer increments and applying the unsquared triangle inequality yields \(d(H)\le32q^2\operatorname{avg}d(z)\). Finally \(\operatorname{avg}d(z)=2\langle Y_0,Y_0-\overline Y_R\rangle\). Since \(d(H)=2D(H)\), Cauchy–Schwarz gives \(\|\overline Y_R-Y_0\|_2\ge D(H)/(32q^2\sqrt V)\), exactly the squared constant \(1/1024\) in (4.9).

For the normalized lattice translated probe, stationarity and variance one are exact. The native tail permits a fixed large physical separation with covariance at most \(1/2\); its rounded lattice representative satisfies \(q\le(h+2)\max\{1,N/R\}\). This proves the claimed lower order \(\min\{1,(R/N)^2\}\). The microscopic Taylor estimate and the large-radius Minkowski bound prove the matching upper order. For \(p<2\), the interpolation inequality \(\|Z\|_2\le\|Z\|_1^{1/3}\|Z\|_4^{2/3}\), together with the matching L² lower and L⁴ upper bounds, produces the same order in L¹ and therefore in every finite Lp. No reversal of a moment inequality occurs.

The coarse covariance bound in (4.10) follows from the native tail beyond a fixed multiple of N and the variance-one Cauchy–Schwarz bound inside that radius. Its displacement sum is \(O(NR^2)\) for \(R\ge N\). The number of contributing pairs at each displacement is at most \(|B_R|\), giving \(\operatorname{Var}\overline Y_R=O(N/R)\). The covariance with \(Y_0\) satisfies the same bound, so the residual variance equals \(1+O(N/R)\). This is an estimate at one fixed observation scale and does not compare normalizers.

The strengthened diagonal proof correctly supplies what an arbitrary growing-constant countable-test argument lacks. For fixed \(K_j\), the near-displacement test sum is bounded independently of the displacement by discrete Cauchy–Schwarz: each shifted lattice square sum equals the original sum. Thus the near/far estimate produces a single scalar \(\eta_j(N)\to0\) multiplying \(p_s(f)^2\) for every Schwartz test simultaneously. The higher even-moment bounds have finite constants \(D_{K_j}\). Interpolating them with the test-uniform L² estimate allows one threshold to make each of the first j even norms at most \(j^{-1}p_s(f)\), for every f and every later N. The chosen thresholds may absorb arbitrarily large fixed \(D_{K_j}\). The resulting field sequence has a common covariance seminorm, all-test Lp convergence, and strong-dual law convergence to zero, while its stated support-diameter bound is \(o(N)\).

These extensions sharpen the original conclusions and require no additional unproved scaling or spectral hypothesis.
