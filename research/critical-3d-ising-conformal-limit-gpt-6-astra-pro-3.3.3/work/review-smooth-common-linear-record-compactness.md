# Review of uniform smooth-record approximation of the common linear score

Adopted in Ising 3.3.3, batch 47. Root read all 296 LF of the author and all 130 LF of this review, including the separately reread middle. Its disclosure of participation in LC25–LC26 is preserved; it is not represented as a wholly nonparticipating audit of that section. See the [coordinating check](review-density-and-smooth-record-chain.md) and [separate CI review](review-cp17-and-matched-posterior-interface.md) for the same noise calculation.

2026-10-08 UTC. Ising 3.3.3. Verdict: **PASS within the stated bulk linear-target scope; no mandatory mathematical repair identified.** All 296 saved lines and LC1--LC30 were read and independently recomputed.

The reviewed author object is audit-mixing/smooth-linear-record/smooth-common-linear-record-compactness.md, 18,144 bytes / 296 LF, SHA256 c76c8d34a36d2700fa7f63210432bae7cb02f9081b31205357e4dc147455b3aa, Git blob c1869fe4c12ea2f4df12fe9d55f34cb740ce2627.

Participation disclosure: this reviewer did not participate in the new spatial argument LC1--LC24. Before the manuscript was written, I supplied the original CP17 location and the finite-noisy-linear-regression formulation used in LC25--LC26, including the exact covariance-matched erasure normalization. I have recomputed those formulas here but do not label that portion a wholly nonparticipating review. LC27--LC30 and their MP/scope use were also checked. The root can supply the additional independent reading of the participated noise interface.

## RLC1. Assumptions and true record class

The spatial theorem uses a centered translation-invariant spin law on \(\{-1,1\}^{\mathbb Z^3}\), with its covariance \(g\) nonnegative and positive definite. This is the ordinary meaning of spin law in LC1--LC3 and is satisfied by the intended actual infinite critical free Ising state. In particular the exact erasure diagonal covariance uses \(\sigma_i^2=1\). The argument is not a theorem for arbitrary real-valued fields specified only by their two-point function.

All Gaussian weights are strictly positive and summable. Since \(g(0)=1\), \(\lambda_R\ge1\), so the precision and mask definitions have no zero denominator. Each \(X_R\) is a bounded random variable at a fixed width. The records in LC3 have the original independent mask law, with no pruning or conditioning on a favorable mask.

For \(i\ne j\), independence of mask flags gives
\[
 E[Y_i^E Y_j^E]=\sqrt{s_i s_j}\,g(i-j).
\]
For \(i=j\), \(E(Y_i^E)^2=(1+s_i)^2\pi_i/s_i=1+s_i\). Moreover
\[
 E[Y_i^E\mid\sigma]=\sqrt{s_i}\sigma_i,\qquad
 \operatorname{Var}(Y_i^E\mid\sigma)=1.
\]
These are the same covariance and target cross-covariance identities as the Gaussian experiment. They verify LC4 exactly, including the diagonal. Removing the factor \(1+s_i\) would lose this identity.

“Complete linear” means the closed linear span of the record variables in LC3. It is not the larger class of erasure predictors whose coefficients may depend arbitrarily on the full mask. The author uses the closed linear span throughout, and the nonlinear posterior comparison requires only that this genuine score be record-measurable.

## RLC2. Fourier width comparison for every real width

Bochner's representation applies to bounded positive-definite \(g\): there is a finite positive torus measure \(\mathfrak m\), of mass \(g(0)=1\), representing it. The \(\ell^1\) Gaussian weight permits interchange with this finite measure. Poisson summation gives LC8 in the stated convention.

For any \(c\ge1\), each term of the periodized sum satisfies
\[
 e^{-c^2R^2|\theta+2\pi n|^2/2}
 \le e^{-R^2|\theta+2\pi n|^2/2}.
\]
After including the prefactor \((cR)^3\), this proves pointwise
\[
 0<\widehat w_{cR}(\theta)\le c^3\widehat w_R(\theta).
\]
Integrating against \(\mathfrak m\) proves \(\lambda_{cR}\le c^3\lambda_R\), with no monotonicity hypothesis on \(g(x)\) and no summability of \(g\). It holds for every real \(R\ge1\), not only integer widths.

The convolution \(F_R=g*w_R\) has positive spectral measure \(\widehat w_R\mathfrak m\). A positive-definite function satisfies \(|F_R(i)|\le F_R(0)\), and nonnegative summands make \(F_R(i)\ge0\). This is exactly the credited GHSC2 potential argument, not an entrywise-to-Loewner comparison.

For completeness, the lower variance estimate is correctly uniform over the fractional shift in LC11. Complete the square in \(w_iw_{i-z}\):
\[
 w_iw_{i-z}=e^{-|z|^2/(4R^2)}e^{-|i-z/2|^2/R^2}.
\]
A product box with \(|i_\ell-z_\ell/2|\le R\) contains at least \(R^3\) sites when \(R\ge1\), and every enclosed summand is at least \(e^{-3}\). Since the first factor is at least \(w_R(z)\), LC11 bounds \(V_R\) below by \(cR^3\lambda_R\). The Gaussian lattice sum satisfies \(W_R\asymp R^3\); LC10 supplies the upper bound \(V_R\le W_R\lambda_R\). Thus LC12 and the universal bounds on \(c_R\) are valid without a critical exponent.

## RLC3. All-site resolvent and its normalization

The operator \(T_R\) is positive on bounded functions and has row sums at most one by LC10. In the weighted Hilbert space \(L^2(\mu_R)\), its quadratic form on finitely supported vectors is
\[
 \frac1{W_R\lambda_R}\sum_{i,j} w_i h_i\,g(i-j)\,w_jh_j\ge0.
\]
The weighted kernel is symmetric. Schur's test with vector \(\sqrt w\) yields the bounded extension \(0\preceq A_R\preceq\alpha I\), and hence \(0\preceq T_R\preceq I\) on \(L^2(\mu_R)\). The unitary equivalence LC14 has the exact factor \(\alpha\).

One directly checks
\[
 f=\sqrt{\alpha W_R\lambda_R}\,U_RT_R1.
\]
Applying the resolvent and dividing by \(\sqrt{V_R}\) gives LC16. This check retains the actual \(V_R\); it does not replace \(V_R\) by an asymptotic equivalent. The source satisfies \(\|f\|^2\le\alpha W_R\lambda_R<\infty\), so all-site linear prediction is well defined.

The Neumann series for \(H_R\) converges uniformly in the lattice coordinate for every \(0<\alpha\le\alpha_0<1\), because \(T_R\) is an \(\ell^\infty\) contraction. It converges in the weighted Hilbert space as well. No pointwise interpretation of an arbitrary Hilbert-space equivalence class is required: the bounded Neumann representative is explicitly constructed.

## RLC4. The new discrete translation estimate

The sign and shift in LC17 were checked directly. At \(i+e_\ell\), replace the old summation variable by \(j+e_\ell\); the correlation argument becomes \(i-j\). Thus
\[
 (T_Rh)(i+e_\ell)-(T_Rh)(i)
 =\lambda_R^{-1}\sum_jg(i-j)
 [w_{j+e_\ell}h(j+e_\ell)-w_jh(j)].
\]
Add and subtract \(w_jh(j+e_\ell)\). The term containing the difference of \(h\) is bounded by \(\operatorname{Lip}_R(h)/R\), since the original Gaussian convolution is at most \(\lambda_R\). The other term is bounded using \(\|h\|_\infty\).

For the Gaussian difference, put \(u=j/R\) and \(t\in[0,1/R]\). The derivative is
\[
 R^{-1}|u_\ell+t|\exp(-|u+t e_\ell|^2/2).
\]
Its ratio to \(R^{-1}\exp(-|u|^2/4)\) is uniformly bounded for \(u\in\mathbb R^3\) and \(|t|\le1\). The mean-value bound LC18 follows with a numerical constant. Importantly, its right side is the full wider Gaussian; a compact-source cutoff would not control far tails uniformly.

The wider convolution is at most \(\lambda_{\sqrt2R}\), then at most \(2^{3/2}\lambda_R\) by the new Fourier comparison. Therefore LC17 holds with a universal constant. Iteration yields
\[
 \|T_R^n1\|_\infty\le1,\qquad
 \operatorname{Lip}_R(T_R^n1)\le Cn.
\]
The absolutely summable series of Lipschitz bounds is \(C\sum_{n\ge0}\alpha^n(n+1)\). Thus termwise differences are justified, and LC19 has the precise \((1-\alpha_0)^{-2}\) dependence. No derivative, modulus of continuity or spatial regularity of \(g\) was assumed.

## RLC5. Fixed smooth spans and the uniform quantifiers

Multilinear interpolation agrees with \(H_R\) at every lattice site. Each coordinate derivative inside a cell is a convex combination of adjacent lattice differences multiplied by \(R\), so it is bounded by \(\operatorname{Lip}_R(H_R)\). The interpolation is continuous across cell faces, and hence globally Euclidean Lipschitz with constant at most \(\sqrt3\operatorname{Lip}_R(H_R)\). This also holds at \(R=1\).

The discrete Gaussian tail LC20 follows by covering sites by cells of side \(1/R\), bounding their weight by a constant times a wider continuous Gaussian, and using \(W_R\ge cR^3\). All constants are uniform in real \(R\ge1\). On a fixed central ball, a fixed smooth nonnegative partition with bounded overlap and sum one approximates any of these interpolated profiles with pointwise error at most \(C\ell\). An outer cutoff gives sum at most one everywhere. Outside the ball, both the profile and approximation are uniformly bounded. The tail bound gives exactly LC21.

Thus the fixed finite partition family works for every \(R\), every \(0<\alpha\le\alpha_0\), and every admissible \(g\). Its coefficients may depend on the profile, but their uniform bound is legitimate; the tests themselves do not vary with \(R\) or with the covariance law. Successive finite families at accuracies tending to zero give a single countable family. Removing linear dependencies preserves every original finite span after possibly increasing its enumeration index. No compactness of a unit ball of bounded operators is used.

For a coefficient difference \(U_R(h-\widetilde h)\), record energy is bounded by \((1+\alpha)\|h-\widetilde h\|_{L^2(\mu_R)}^2\). Combining this with LC16 and the bounded \(c_R\) gives LC22 with the factor \(\alpha V_R\).

Let \(\mathcal L\) be the complete closed linear record span and \(\mathcal L_k\) the finite span. Orthogonality of \(X_R-L_R\) to \(\mathcal L\) implies
\[
 q_R-q_{R,k}=\operatorname{dist}_{L^2}(L_R,\mathcal L_k)^2.
\]
The explicit finite partition trial bounds this distance, proving LC7 with its actual supremum over all \(R\ge1\) and strengths. For small widths some finite-test Gram matrices may be singular; LC7 still makes sense through orthogonal projection, without inverse matrices. Inverses are used only later for fixed \(k\) and sufficiently large widths.

## RLC6. Count records, exhaustions and auxiliary noise

Multiplication of LC3 by \(\sqrt{\mu_R(i)}h(i/R)\) gives the exact LC23 factor \(\sqrt{\lambda_R/(\alpha W_R)}(1+s_i)\). Splitting \(1+s_i\) gives LC24; the new test \(e^{-|\cdot|^2/2}h\) remains fixed, smooth and compactly supported. Enlarging the countable family by these tests realizes the matched scores in the ordinary erasure count record without changing the mask law.

The order of limits is correct. Translation invariance and the convolution proof are used in the prescribed infinite free state after free outer exhaustion at fixed finite source and observation supports. At fixed width the omitted magnetic coefficients have a deterministic summable tail. Increasing observation windows then gives the complete linear score by density in the \(I+A\) energy norm. Gaussian noise need not be an \(\ell^2\)-valued random variable. A countable record with bounded covariance on \(\ell^2\) defines all required linear statistics as \(L^2\) limits.

The noise interface LC25--LC26, which I supplied before authorship, was recomputed: fixed linearly independent smooth tests have a positive continuous Gaussian Gram matrix; Riemann sums give a common lower bound \(c_k I\) for large \(R\). If \(a\) is the optimal finite-test coefficient, \(\|a\|^2\le q_{R,k}/c_k\le\alpha V_R/c_k\). Adding independent \(\varepsilon\eta\) increases the old trial's mean-squared error by exactly \(\varepsilon^2\|a\|^2\). Thus LC26 has the right direction, with no uniform \(k\) bound claimed.

## RLC7. MP composition and the surviving limitations

I previously performed the complete nonparticipating review of the exact 344-line MP manuscript bound in the author's source manifest. Its accepted conclusion is imported only in LC27--LC29. At fixed \(\alpha>0\), on a subsequence of the existing SQ list with \(\delta_R\to0\), both complete posterior energies differ from the common \(q_R\) by \(o(\alpha^3V_R)\).

The finite noisy nonlinear posterior is record-measurable after adjoining independent noise. Its energy is at most the full-record posterior energy and at least the finite noisy linear score. Combining these two facts with LC26 gives LC28. After division by \(\alpha^3V_R\), the spatial and noise losses have factors \(\alpha^{-2}\), harmless only because the strength is fixed. First the scale limit, then \(\varepsilon\downarrow0\) at fixed \(k\), then \(k\to\infty\) proves LC29. It does not authorize a decreasing strength schedule without rates.

The source, mask, target variance, SQ sequence and common score match MP exactly. There is no intersection with a different susceptibility selector and no assertion that the Binder defect actually vanishes on any SQ subsequence.

LC30's Gaussian decomposition is exact, including the factor \(\sqrt\alpha/\sqrt{\lambda_R W_R}\) in front of the weighted spin source. The manuscript correctly leaves the full continuum joint law as a separate identification and does not assume that a variance normalization is a fixed-power field normalization.

The exact original CP17 was freshly fully reread with both complete reviews for my separate CI note. It concerns retained boundary records and every bounded Lipschitz target; LC29 concerns original full bulk records and one positive spin-linear target. The author preserves that distinction. My separate stable erasure-noise/subsequence note is not needed for LC7 or LC29 and is not silently made a premise here.

## RLC8. Source reading and conclusion

The complete LC author and its adjacent source manifest were read. GHSC's opening and complete potential proof through GHSC4 were freshly reread, including the positive spectral measure and Gaussian lattice estimates. MP retains my complete independent earlier review and its exact frozen identity; its statement, stronger-channel residual and limit sections were reread in the immediately preceding CP17 investigation. CP main and both complete reviews were freshly read, with a fixed-current-pin fetch showing its original blob unchanged at b5100e5. EG's full earlier proof audit is retained for original experiment conventions; the essential common covariance identity is independently proved in RLC1 here. No fresh complete review of primary DSS or the FO history is claimed for the spatial theorem.

The spatial proof is self-contained given the elementary Fourier representation of a positive-definite lattice covariance. It supplies a genuine new uniform finite smooth-span approximation and closes the spatial gap in the same bulk linear-target MP interface. It does not prove all nonlinear target sufficiency, retained-record measurability, boundary recovery, Binder positivity, fixed-power uniqueness or conformal covariance. No numerical checker is needed for this exact analytic proof. The author object remains unchanged.
