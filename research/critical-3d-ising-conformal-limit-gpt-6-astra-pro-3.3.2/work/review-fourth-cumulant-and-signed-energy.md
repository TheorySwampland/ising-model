# Independent review: quantitative fourth matrix and native signed energy

Reviewer: source-audit agent, 6 October 2026. Both complete final proofs were read and their new mathematics independently rederived. They pass. The primary audit `batch10-source-dss-hessian-and-loewner-audit.md` remains frozen; this is a separate review of the final proof files and their quantitative extensions. No numerical search or new finite regression is used here.

| Final proof | Bytes | SHA-256 |
|---|---:|---|
| batch10-law-flow-matrix-fourth-cumulant-theorem.md | 18060 | 616be76c80f1fcdb409dd86d67d75ff69b19a467e8d2bd397c8f0fa03b26e93a |
| batch10-law-flow-signed-energy-addendum.md | 15851 | eaf2c2bf068d832ae81f61b9a5378127948943ad6d46728ee9ddc711031d84fc |

The addendum's initial review version had one missing LaTeX backslash before `qquad` in (6.2). The author corrected it, and I verified the final display and both final hashes. No mathematical revision was needed.

## 1. Finite matrix theorem and pinning comparison

The DSS arbitrary-signed-field Hessian derivation agrees with the independently verified primary audit. Repeated labels are legitimate repeated log-partition derivatives. Distinct disconnected marks give a zero cumulant matrix; repeated marks give the stated rank-one matrix.

For distinct connected marks, the marked block is \(2g\bigl(\begin{smallmatrix}1&g\\g&1\end{smallmatrix}\bigr)\). Direct substitution of the conditional moments verifies the Schur complement

\[
\mathscr S=\frac{1-g^2}{2}(C^--C^+).
\]

The coefficient, cross terms and sign are correct. The auxiliary graph with edge weights \((H_i\pm h_i)/2\) and an additional positive finite marked edge correctly realizes fields \(H\) and \(h\) under aligned and opposite pins. The extra edge ensures \(0<g<1\) without changing conditional covariances. Thus \(H\ge|h|\) gives the full signed-test-vector Loewner comparison. This does not assert zero-field Loewner domination for every mixed-sign field.

The tree Gram proof was also checked in full: same-attachment conditional pair products are independent of the root value, while different attachments leave the two outer path segments in the four-point function. Both cases give the displayed \(2G_{ab}HG_{P,P}H^T\). The replica mixture formula is correct, and its two-vertex induced-domain difference has determinant \(-r^2\). It is a valid obstruction to that particular proof method, not to the proved matrix theorem.

## 2. Quantitative Schur bound, including degeneracies

For any signed \(r\), let \(s_a=(Gr)_a\). Projection in the PSD form onto the marked coordinates yields

\[
r^TD^{ab}r
\ge\frac{2g}{1-g^2}(s_a^2+s_b^2-2gs_as_b)
\ge\frac{2g}{1+g}(s_a^2+s_b^2)
\ge g(s_a^2+s_b^2).
\]

The cross vector is exactly \((D^{ab}r)_{\{a,b\}}=2g(s_a,s_b)^T\), so no extra factor is missing. For repeated marks the final bound is equality, \(2s_a^2\). For disconnected marks it is zero. Summing with \(f_af_b\ge0\) therefore gives precisely

\[
-\kappa_4(Z,Z,Y,Y)\ge2\sum_a f_a(Gf)_a(Gr)_a^2.
\]

The series passage in the addendum is valid: fixed marked subsets first, then increasing subsets, with fixed-scale \(\ell^1\) domination for the linear spin sums. Neither an infinite covariance inverse nor an infinite-volume pressure derivative is required.

## 3. Positive-source fourth-root contraction

For \(\mathcal F(f)=-\kappa_4(f\cdot\sigma,f\cdot\sigma,f\cdot\sigma,f\cdot\sigma)\), the Hessian at a nonnegative \(f\) is

\[
D^2\mathcal F(f)[r,r]=-12\kappa_4(r\cdot\sigma,r\cdot\sigma,f\cdot\sigma,f\cdot\sigma)\ge0.
\]

Thus \(\mathcal F\) is convex on the nonnegative cone. Every marked-pair contribution is nonnegative after the two remaining legs are contracted, so retaining only repeated marks proves \(\mathcal F(f)\ge2\sum_a f_a^2(Gf)_a^2\ge2\sum_a f_a^4\). This ensures strict positivity for nonzero positive sources.

The fourth-root triangle inequality uses the convex unit sublevel set and four-homogeneity; it does not rely on a generally false preservation of convexity under taking roots. Its proof and the zero-source cases are correct. Translation invariance and \(\ell^1\) continuity then give integer-probability convolution contraction, including infinitely supported probability kernels. This controls the raw fourth defect; it does not divide by the changing variance or imply Binder monotonicity.

## 4. Strict native signs at every scale

The conditional-product argument on the bipartite nearest-neighbor lattice is valid. Conditional on one color, every finite subset of the other color has the product law supplied by DLR. With \(q_*=\operatorname{sech}^2(6\beta_c)\), either conditional variance bound gives

\[
\operatorname{Var}(r\cdot\sigma)
\ge q_*\max\{\sum_{\rm even}r^2,\sum_{\rm odd}r^2\}
\ge(q_*/2)\sum r^2.
\]

Absolutely summable coefficients permit the indicated \(L^2\) limit. Every Gaussian gradient coefficient vector is nonzero. Hence its variance is positive, which forces \(Gr\) to be nonzero somewhere through \(\operatorname{Var}Z=\sum r_a(Gr)_a\). Since the centered Gaussian weights satisfy \(f_a>0\) and \((Gf)_a\ge f_a>0\), the quantitative fourth bound is strict. Reflection removes the Wick cross terms, giving \(\operatorname{Cov}(K_N,Y_N^2)<0\) for every real \(N>0\).

All finite-box tilts retain reflection symmetry. The Loewner comparison for ordered nonnegative fields therefore makes \(Q_N(z)=E_zK_N\) nonincreasing for \(z\ge0\), because each tilted gradient mean remains zero. Global spin flip makes it even. Its second derivative at zero is exactly \(\operatorname{Cov}(K_N,Y_N^2)<0\); analyticity gives a strict decrease near zero, and monotonicity extends this to every nonzero real \(z\). This proves strictness of the whole real-tilt covariance without any uniform-in-scale Taylor neighborhood. No complex-field sign follows.

## 5. Quantitative window bound

The large-scale lower bound \(\operatorname{Var}Z_{i,N}\ge v_0\) follows from the previously established positive mean-energy coercivity and cubic symmetry; the finite-scale finite-energy bound alone would not supply that constant.

The tail estimate with the wider Gaussian is correct. Choosing its \(L^2\) error at most \(\sqrt{v_0}/2\) suffices, since

\[
|\operatorname{Cov}(Z,Z-Z^{(R)})|
\le\sqrt{\operatorname{Var}Z}\,\sqrt{v_0}/2
\le\operatorname{Var}Z/2.
\]

Thus the covariance with the fixed-radius truncation is bounded below uniformly. In \(|a|\le RN\), the lower bounds for \(f_N(a)\) and \((Gf_N)_a\) use \(|u|\le\sqrt3N\) for \(u\in\Lambda_{\lfloor N\rfloor}\). Their constants depend only on the fixed chosen \(R\). The denominator sum in weighted Cauchy–Schwarz is \(O(N^3/\chi_{\lfloor N\rfloor})\); its two factors of \(b_N\) cancel exactly against \(\sum r_{i,N}^2=O(b_N^2N^3)\). Consequently

\[
-\operatorname{Cov}(K_N,Y_N^2)\ge c\chi_{\lfloor N\rfloor}/N^3
\]

holds at every sufficiently large real scale. The strict \(N^{5/3}\)-rescaled consequence correctly credits the retained susceptibility theorem and uses \(\lfloor N\rfloor/N\to1\).

## 6. Raw native monotonicity and the phase correction

For \(A_N=B_NV_N^2/N^{12}\), the derivative of the prefactor is \(-4c_N\) times itself. It cancels the positive Binder growth term exactly. The quantitative energy bound and \(V_N\asymp N^3\chi_{\lfloor N\rfloor}\) give

\[
\partial_{\log N}A_N
\le-c\chi_{\lfloor N\rfloor}^3/N^9+Ce^{-cN}.
\]

The retained infrared bound absorbs the remaining polynomial prefactor into the exponential error. Since \(\chi\ge1\), the negative term eventually dominates uniformly on the real-scale tail. The separate estimate \(A_N\le CN^{-2}\) is correct, proving convergence to zero. This is eventual strict monotonicity of a raw mass-normalized quantity, not the variance-normalized defect.

The real-MGF characteristic formula also has the correct sign. Only its explicit energy term is strictly negative along the displayed amplitude-changing characteristic; the small remainder remains present.

For off-lattice centers, the raw mass-normalized source satisfies the exact heat identity. Differentiation of the four-linear cumulant gives

\[
\partial_t\mathcal A_N(a)
=N^2\Delta_a\mathcal A_N(a)
+12N^2\sum_i\kappa_4(\partial_iW_N,\partial_iW_N,W_N,W_N).
\]

The coefficient 12 and sign are correct. Positivity of the source allows the matrix theorem at each center without dropping off-center Wick terms. Periodicity removes the integrated Laplacian. Finally the cumulant of the random-center mixture differs from the average conditional cumulant by exactly \(-3\operatorname{Var}_U(v_N(U))\). That correction has no established derivative sign and is correctly retained.

## Verdict

Both final proofs pass. They establish the PSD and Loewner theorems, quantitative marked projection, positive-source raw contraction, strict native real-tilt signs, an all-large-scale energy lower bound, and eventual strict raw Gaussian fourth-defect decrease. The former unpublished missing-sign status is corrected explicitly. Competing terms in the variance-normalized flow, the entropy conditional-covariance remainder, the limiting non-Gaussian anchor, fixed pure-power amplitude and full-sequence conformal limit remain unresolved.
