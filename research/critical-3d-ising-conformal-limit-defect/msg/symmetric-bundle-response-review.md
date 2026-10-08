# Symmetric bundle response review

Research date: 2026-10-08. Independent actual-file audit of [symmetric-bundle-response.md](symmetric-bundle-response.md), equations (1)–(17). The finite-bundle endpoint comparison and complex disk, center-Bernstein estimate, local clock response theorem, exact compensated vector symmetry, and established contact covariance estimate are accepted inputs. This review checks their new common-reference combination, the absolute tensor modulus, the Taylor contraction, and the two source applications.

## Verdict

Pass. No correction is pending. The finite reference may exceed the critical coupling; its endpoint envelope and its positive lower bound on differentiated bundle bonds supply exactly the two ingredients used here. The argument controls an anchored sum of absolute tensor differences, which is sufficient for signed coefficient contraction. It does not assume a fourth absolute row sum or construct an infinite enhanced-reference state.

An additional independent check of equations (14)–(17) also passed. No numerical scan, test, or rerun of the established input proofs was used.

## Common reference and logarithmic tail

The finite-bundle complex covariance construction applies with an arbitrary finite positive initial reference satisfying the endpoint envelope in (1). Its proof uses that envelope in the scalar outward comparison; it does not need the initial reference to be critically dominated. Thus the inherited radius is \(\rho_{m,b}=(8\sqrt m\,qb)^{-1}\), with the same complex bound six and real bound \(\min\{1,8b^2h(i-j)^2\}\).

Applying the accepted center-Bernstein estimate and taking the real \(\ell^2\) dual supremum over every type of the third label gives (2). The factor \(32b^2\log_2(12)/\rho_{m,b}\) is correct. Repeated physical endpoints affect neither the bounded energy observables nor the already established unit-direction normalization.

For an integer annulus radius \(R\ge1\), the factor two from exchanging the distant labels, at most \(2Rm\) distant choices, and at most \(5Rm\) remaining choices give

\[
2(2Rm)\sqrt{5Rm}\,L_{m,b}w(R)
\le4\sqrt5\,m^{3/2}L_{m,b}R^{-1/2}[1+\log(1+R)].
\]

The function \(w(R)=[1+\log(1+R)]/(1+R)^2\) decreases. Summing at radii \(2^jR\) uses the two series \(\sum r_0^j\) and \(\sum jr_0^j\), producing exactly \(C_{\rm tail}(m,b)\) in (3). There are \(9m^2\) central terms at radius one, each at most \(L_{m,b}\). This proves the declared absolute-sum constant and validates both tails used in (8).

## Fourth local response and tensor modulus

For two extra differentiated edges, the clock distinguished-block constant is

\[
\mathcal B_2\le3+2c+c^2,\qquad c=\coth\beta_c.
\]

For a repeated differentiated edge, its even multiplicity factor is \((1+c^2)/2\le c^2\), so this bound still applies. Choose the two probe energies at the most separated longitudinal positions among the four labels. Each crossing propagator is then bounded using (1), and their sum is at most \(2b^2(1+\operatorname{diam})^{-2}\). The clock factor \(2^2\) therefore gives exactly \(K_4(b)=8b^2(3+2c+c^2)\). Overlapping endpoints and repeated energy labels are permitted by the input theorem.

For a triple of positional diameter \(d\), translate its extreme positions to zero and \(d\). The fourth position contributes

\[
\frac{d+1}{(1+d)^2}
+2\sum_{s\ge1}\frac1{(1+d+s)^2}
\le\frac3{1+d}.
\]

The fourth type supplies one factor \(m\). Differentiating along the finite interpolation thus proves (7), with no unnormalized partition ratio.

At anchored radius \(n\ge1\), there are \(8n\) positional pairs in the square boundary and their triple diameter is at least \(n\). Hence the reciprocal-diameter sum through radius \(R\) is at most \(1+8R\); the two free type indices supply \(m^2\). Combining this local sum with the two absolute tails gives (8) for the sum of \(\lvert T_{\kappa'}-T_\kappa\rvert\), not only the absolute value of a signed sum.

For \(0<\delta\le1\), set \(\ell=3+\log(1/\delta)\) and \(x=\delta^{-2/3}\ell^{2/3}\). The integer choice \(R=\lceil x\rceil\) satisfies

\[
\delta(8R+1)\le17\delta^{1/3}\ell^{2/3},
\qquad
R^{-1/2}(1+\log R)\le\delta^{1/3}\ell^{2/3}.
\]

The latter follows from \(R\le2x\) and \(1+\log2+\frac23\log(1/\delta)+\frac23\log\ell\le\ell\). Thus the coefficient \(51m^3K_4+2C_{\rm tail}\) in (9) is valid. For \(\delta>1\), the two absolute tensor sums are sufficient; at \(\delta=0\), the two fields coincide. The stated \(\omega\) is increasing on both sides of one. Equation (10) follows with the displayed constant.

## Taylor contraction and infinite score

Under (11), the single finite reference \(J=\beta_c+|\lambda||d|\) dominates the whole signed segment from \(\kappa\) to \(\kappa+\lambda d\), including either sign of \(\lambda\). Its propagator envelope is \(2Bh\), while every differentiated bundle edge has \(J_e\ge\beta_c\). Thus the common-reference theorem applies with \(b=2B\) uniformly along this segment.

In the triple contraction of the tensor difference, bound one coefficient by \(\varepsilon\) and use \(2|d_Ad_B|\le d_A^2+d_B^2\) on the other two. Full cumulant symmetry allows either squared index to serve as the anchor in (10). The result is exactly \(H_{m,2B}\varepsilon R_d^2\omega(|t|\varepsilon)\), with no missing factor or dependence on the support size. Integrating against the kernel \((|\lambda|-s)^2/2\) and using monotonicity of \(\omega\) gives the factor \(1/6\) in (13).

For fixed finite-support canonical scores, bounded local tilts justify the finite-volume passage directly. For infinite square-summable coefficients, truncation decreases every norm and potential in the estimates. The bound \(|\lambda|r\le1/4\) leaves a uniform exponential bound at twice the parameter, including the closed admissible endpoints. Together with the established score moment bounds and \(L^2\) convergence, this passes the exponential expectation, its real logarithm, variance, and third cumulant. No infinite-volume auxiliary \(J\) is needed.

## Vector source and contact subtraction

The composition of the two accepted compensated transverse reflections sends the entire fixed vector process to its negative. Every real scalar evaluation therefore has symmetric law and zero third cumulant. This uses the original baseline normalization; applying a source does not redefine the observable.

For the contact-normalized source, the exact four-bond coefficient array has \(\varepsilon=O_f(\sqrt a)\) and \(R_d^2=O_f(1)\). Its potential tends to zero, so every fixed real \(\lambda\)-interval is eventually allowed. Consequently

\[
\varepsilon R_d^2|\lambda|^3\omega(|\lambda|\varepsilon)
=O_{f,\Lambda}\!\left(a^{2/3}[1+\log(1/a)]^{2/3}\right).
\]

The established \(O_f(a)\) variance localization error is absorbed by this bound. Equation (14) follows uniformly on the stated real interval. The result concerns a real logarithmic moment generating function and does not require a chosen complex logarithm.

For the raw source multiplied by \(t_a\), the coefficient estimates are \(\varepsilon=O_f(|t_a|)\) and \(R_d^2=O_f(t_a^2/a)\). Condition (16) implies \(|t_a|=o(a^{3/4})\), which in turn gives \(|t_a|[1+\log(1/a)]\to0\). Thus its potential vanishes and \(\lambda=1\) lies in (11). Dividing the Taylor remainder by \(t_a^2\) gives precisely

\[
O_f\!\left(
\frac{|t_a|^{4/3}[1+\log(1/|t_a|)]^{2/3}}a
\right)=o(1).
\]

Subtracting the contact quadratic term then leaves
\(\frac12[\operatorname{Var}F_a-\chi_V\sum_k|f(ak)|^2]=-\frac12Q_a(f)\).
The sign and normalization in (17) are correct. The example \(|t_a|=a^p\), \(p>3/4\), satisfies the required smallness. At each fixed mesh the Schwartz coefficients are absolutely summable, so the existing bounded Hamiltonian perturbation identifies the actual unique Gibbs source law.

The conclusion transfers an existing contact-defect limit; it supplies neither its full-family existence nor a nonzero value. It also does not establish a fourth-cumulant asymptotic, a fourth pressure derivative, or a bulk-field conclusion.
