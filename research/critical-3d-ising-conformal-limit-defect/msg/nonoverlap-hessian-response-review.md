# Review of the nonoverlapping source Hessian

Research date: 2026-10-08. Verdict: **PASS** for the actual [source manuscript](nonoverlap-hessian-response.md), equations (1)–(17), including the concluding full-pair convergence criterion. No correction remains outstanding.

The reviewer contributed the logarithmic difference estimate and its constants during development, before reading the completed manuscript. That contribution is distinguished from the present full actual-file audit, which reconstructs the saved estimate and checks the canonical source passage, tensor contraction, all real derivatives, touching-support kernel representation, and both observable criteria. The separately reviewed finite-bundle and common-reference fiber results and the noncontact spectral theorem are accepted inputs; their proofs were not rerun.

## Logarithmic difference bound

The amplitude convention and four-bond coefficients agree with the fixed vector. The functions \(F,G\) are absolutely continuous members of \(W^{1,1}\cap H^1\), so the sampling and fundamental-theorem estimates apply to them despite their absolute values.

For \(N=\lfloor1/a\rfloor\), the near part in (6) is bounded by \(2\ell_a\|H'\|_2^2\). For the tail, the weight is decreasing, and direct integration gives

\[
\int_N^\infty\frac{1+\log(1+x)}{x^2}\,dx
=\frac{1+\log(1+N)}N+\log(1+1/N)
\le\frac{2+\log(1+N)}N.
\]

Using \(N^{-1}\le2a\), \(N+1\le2/a\), and \(\ell_a\ge1+\log2\) for \(a\le1/2\) bounds this by \(4a\ell_a\). Multiplication by four sampled square norms gives \(32\ell_a\|H\|_2^2+8\ell_a\|H'\|_2^2\). Adding the near contribution proves precisely \(2\ell_a M(H)\).

The pointwise product \(F_iG_i\) vanishes. Expanding one product of translated differences consequently gives the two negative cross terms, one for each displacement orientation. Summing yields (7) with no extra factor two. The diagonal is zero; the nonnegative cross sum and the finite weighted difference norms justify all infinite sums. The argument requires pointwise nonoverlap, not a positive distance between closed supports.

## Common reference and third contraction

On each fixed real source rectangle, the positive coefficient envelope has weighted potential \(O(\varepsilon_a\ell_a)\). The stated hypothesis therefore eventually supplies a single positive reference with endpoint constant \(2B\), dominating every signed source field in the rectangle. The accepted logarithmic fiber estimate applies to these finite dominated fields, including outward fields and shared endpoint copies.

At each fixed mesh the source Hamiltonians are absolutely summable, bounded, and continuous. Uniform tails and baseline local convergence pass the finite reference inequalities to the actual source Gibbs laws. The auxiliary positive reference is not passed to an infinite Gibbs state. Truncating the raw source observables at this fixed mesh is also uniform, so their derivatives and cumulants have the required limiting interpretation.

For the third raw profile, sampling gives \(\|d_a^h\|_2\le2ba^{-1/2}\|h\|_{H^1}\). The other two profiles have slice absolute sums \(2bF_i\) and \(2bG_j\). Multiplying these factors, the fiber constant, and the factor \(2\ell_a\sqrt{M(F)M(G)}\) from (7) gives exactly

\[
16b^3\mathcal L_3a^{-1/2}\ell_a
\|h\|_{H^1}\sqrt{M(F)M(G)}.
\]

Thus the constant in (9) is correct. Cumulant symmetry allows the separated pair to remain in the two spatially controlled positions when the third profile is \(f\) or \(g\). No uniform bound on the square mass of the raw coefficient array is needed.

## All derivatives through order two

The radial derivative of the actual tilted covariance is the displayed third cumulant with coefficient \(\varepsilon_a\). Equation (9) and the triangle inequality in the vector \(H^1\) norm give (10). This is uniform on the selected rectangle, with constants independent of the mesh.

Since \(\partial_s\partial_tJ_a=C_a\) and both axis values vanish, integration gives the factor \(K_{f,g}/2\) in (11). In particular, writing \(H_f=\|f\|_{H^1}\), \(H_g=\|g\|_{H^1}\), the first-derivative errors satisfy

\[
\begin{aligned}
|\partial_sJ_a-t\mathcal B_a|
&\le K_{f,g}\delta_a
(|st|H_f+t^2H_g/2),\\
|\partial_tJ_a-s\mathcal B_a|
&\le K_{f,g}\delta_a
(s^2H_f/2+|st|H_g).
\end{aligned}
\]

For the pure second derivative, subtraction of the two logarithms leaves exactly the variance difference in the manuscript. Integrating its derivative with respect to the other source gives \(\varepsilon_a\int\operatorname{cum}(Y_f,Y_f,Y_g)\). After permuting the separated pair into the first two positions, (9) gives the first inequality of (12); the other is identical with the labels exchanged. The pure second derivatives of \(st\mathcal B_a\) are zero. These estimates, (10), and (11) prove the full \(C^2\) norm in (5), for either sign of each real parameter.

The sufficient identification condition is therefore \(\delta_a\to0\). It implies the weaker reference condition and permits every power \(\varepsilon_a=a^p\) with \(p>1/2\). At contact strength the displayed error grows logarithmically, so no contact-strength coefficient is identified.

## Touching-support kernel passage

The accepted spectral subsequence gives convergence of \(Q_a(h)\) for every Schwartz profile. The exact local pairing vanishes under (2), so polarization determines the limit of the raw covariance.

For the integral representation, the continuum difference product obeys the same nonoverlap identity as its lattice counterpart. The cross terms become nonnegative after changing sign. Tonelli followed by Cauchy–Schwarz in the difference-form Hilbert space gives (14), with no extra factor and a finite right side on \(H^1\). This controls the possible touching diagonal and the far field simultaneously. The bound \(|f(x)\cdot g(y)|\le F(x)G(y)\), together with \(k(r)\le A/r^2\), makes (15) absolutely convergent and identifies it with the polarized form.

Combining this covariance limit with (5) proves (16) in \(C^2_{\rm loc}\) along every accepted spectral subsequence. The result is a bilinear identification in this amplitude window; it does not make the spectral cluster point unique.

## Observable criteria and scope

For the positive-pair criterion, a nonzero positive Laplace measure gives \(k(r)>0\) for every \(r>0\). Two nonzero continuous nonnegative scalar profiles have positive values on open sets, so their finite pairing in (15) is strictly positive whenever \(k\ne0\). Thus a zero full limit for one such actual interaction, with fixed \(s,t\ne0\), forces every spectral cluster kernel to be zero. Spectral compactness then gives \(k_a(1)\to0\), and the lattice subsequence \(a=1/n\) gives the asserted tail limit. The converse is the zero case of the accepted noncontact criterion combined with (16). This proves (17).

Under the same \(\delta_a\to0\) hypothesis, convergence for every nonoverlapping pair is likewise equivalent to existence of the tail limit. Equation (5) transfers the source convergence to all baseline pairings. Disjoint compact tests identify each positive-distance value of every kernel cluster point; uniqueness and the exact mesh-rescaling identity then force \(k(r)=\kappa/r^2\). Conversely that tail limit supplies full covariance convergence and hence full source convergence. The criterion does not assert that the actual Ising tail meets it.

The manuscript correctly distinguishes this identified window from the wider regime of bounded and precompact scaled nonlinear interactions. It proves no nonzero coefficient, unique actual spectral kernel, vanishing actual tail, second inverse-gap endpoint, displacement field, or Ward identity. The original source coefficients and normalization remain unchanged. No old scan, navigation edit, or commit was used in this review.
