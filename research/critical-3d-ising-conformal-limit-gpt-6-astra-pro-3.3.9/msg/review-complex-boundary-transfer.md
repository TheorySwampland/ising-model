# Review of the complex boundary transfer

Ising 3.3.9, batch 2, 2026-10-09 Asia/Shanghai. Root read and reconstructed the complete [complex-boundary-transfer.md](../work/complex-boundary-transfer.md), CB1–CB21. The root proposed the continuation from the already independently checked moment-transfer estimate; the typical-boundary branch derived and wrote the full complex theorem and finite contour recipe. This record is a cross-check of that completed derivation, not a claim that the root was uninvolved in its initial idea.

## Entire-function comparison

CB2 follows from the separately proved raw-even-moment GKS monotonicity, for the same positive source supported wholly inside \(A\). Since the source is bounded, both moment generating functions are entire, and their difference has nonnegative even Taylor coefficients. Therefore
\[
|L(z)-L_{\mathrm f}(z)|
\le L(|z|)-L_{\mathrm f}(|z|)
\]
is a legitimate termwise absolute-value estimate. Inserting the real bound at \(|z|\) proves CB3. There is no continuation of an inequality between real logarithms and no division by a function that is allowed to vanish.

Scaling by the finite variance \(v\) gives CB5 with \(\varepsilon=B^2/v\). The upper bound \(V/v\le1+\varepsilon\) comes from the earlier response theorem and is retained in the final deficit constant. The exact error \(e^{S^2/2}\{\cosh(\sqrt\varepsilon S)-1\}\) is smaller than the stated elementary exponential envelope, so the two alternative strict thresholds have the correct direction.

## Contour transfer and the zero constant

The source disk \(|\zeta-i y_0|<\rho<y_0\) is wholly in the upper half-plane. The strict lower bound on its whole boundary gives \(|F-f|<|f|\), which is exactly the hypothesis of Rouché with the perturbation \(F-f\). Its conclusion counts zeros with multiplicity. The root directly checked [DLMF §1.10(iv)](https://dlmf.nist.gov/1.10#iv), both the argument principle and Rouché statement.

By the original positive-source Lee–Yang property the transferred zeros lie on the positive imaginary axis. A zero at \(i s_j\) in the finite-\(v\) coordinate corresponds to a raw zero at \(i s_j/\sqrt v\). Its contribution to \(\sum r_j^2\), \(r_j=y_j^{-2}\), is \(v^2/s_j^4\ge v^2/S^4\). The established identity \(K=12V^{-2}\sum r_j^2\) thus gives
\[
K\ge \frac{12m}{S^4(V/v)^2}
\ge \frac{12m}{S^4(1+\varepsilon)^2}.
\]
Every factor and the multiplicity \(m\) in CB10 are correct. The earlier bound \(K\le6/R_1^2\) has the opposite purpose and cannot itself give this lower certificate. CB11 keeps the two canonical inequalities distinct.

If the finite characteristic value plus its certified error is negative, then the actual characteristic function is negative there and equals one at zero. The intermediate value theorem supplies an actual zero; this verifies CB16–CB17. The even-multiplicity example \(\cosh(\zeta/\sqrt2)^2\) correctly explains why a sign test is less general than the contour method.

## Finite contour calculation

For \(X=M/\sqrt v\), \(EX^2=1\), \(EX^4\le3\), and \(Ee^{uX}\le e^{u^2/2}\). Cauchy–Schwarz consequently gives
\[
|f'(\zeta)|\le e^{(\operatorname{Re}\zeta)^2},
\qquad
|f''(\zeta)|\le\sqrt3e^{(\operatorname{Re}\zeta)^2}.
\]
On the circle, \(|\operatorname{Re}\zeta|\le\rho\). Every contour point lies at arc distance at most \(\pi\rho/n\) from a sampled node, so CB13 is a valid lower bound for the entire contour after including the node evaluation intervals.

The integral in CB14 has the correct orientation and \(2\pi\) normalization: substituting \(d\zeta=i\rho e^{i\theta}d\theta\) into \((2\pi i)^{-1}\oint f'/f\) gives the displayed integrand. If
\[
j(\theta)=\rho e^{i\theta}
\frac{f'(i y_0+\rho e^{i\theta})}
     {f(i y_0+\rho e^{i\theta})},
\]
then differentiating explicitly gives
\[
|j'(\theta)|
\le\frac{\rho D_1}{d_*}
+\rho^2\left(\frac{D_2}{d_*}+\frac{D_1^2}{d_*^2}\right).
\]
This verifies CB15. On each interval of length \(2\pi/n\), integrating the first-derivative error against its left endpoint and then averaging gives \(\pi J_*/n\). This bound is sufficient even without exploiting periodic cancellation. Add the finite interval errors of the node values. Since the exact integral is a real nonnegative integer, an enclosing real interval contained in \((m-1/2,m+1/2)\) certifies the integer \(m\).

The argument-principle integration bound is separate from the nearest-node contour minimum. No polygonal-image homotopy is asserted from an insufficient nearest-node threshold.

## Coupling enclosure

The root made one explicit domain clarification in §5: the interval is now \(0\le\beta_-\le\beta_c\le\beta_+\), so every finite model in the verification interval is ferromagnetic.

With one fixed positive scale \(v_0\), the upper quantities \(v_+\), \(B_+\) give
\[
V/v_0\le\alpha_++\varepsilon_+.
\]
The complex error at the actual critical coupling is bounded by CB19, because both the finite free variance and the squared positive-boundary mean are bounded from above by their upper-endpoint quantities. All coefficients in the error envelope are increasing in these nonnegative upper bounds.

The manuscript requires contour nonvanishing uniformly over the coupling interval. A zero count at one coupling is then constant across the interval by continuity, not by an unproved monotonicity of zero locations. The derivative bounds with \(\sqrt{\alpha_+}\) and \(\sqrt3\alpha_+\) follow from the same Cauchy–Schwarz calculation with \(EX^2\le\alpha_+\), \(EX^4\le3\alpha_+^2\). Hence CB18–CB20 have the correct interval directions.

## Scope

The finite computational inputs have been specified but not supplied for a growing critical source family. In particular, no finite critical zero count or contour margin has been represented as already computed. The polynomial/exponential interval computations in §3 are a concrete verification recipe, not a reported test run.

CB21 is a sufficient uniform-amplitude condition. It still requires bounded normalized zero location and a boundary error smaller than a certified contour margin, for the same domains and source scales. Qualitative fixed-source deep-box approximation does not prove any of these uniform conditions. No full-mesh field convergence, pure-power amplitude, or conformal conclusion is added.

The completed proof and all constants pass this cross-check. No additional numerical test was needed for the finite analytic implication.
