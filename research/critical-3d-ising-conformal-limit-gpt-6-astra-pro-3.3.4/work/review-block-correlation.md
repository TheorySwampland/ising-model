# Independent review of common critical block correlations

Date: 2026-10-07. Reviewer: root research branch, independently of the author. Reviewed [block-correlation.md](block-correlation.md) in full, including its primary-source scopes and the generalized-free-field counterexample.

**Verdict: pass.** The note proves positive cross-block covariances for a fixed finite family on one common actual critical scale subsequence. It does not prove the corresponding statement at every scale. Its counterexample concerns a different, explicitly specified Gaussian model.

## 1. Actual regularity input

The original ADC v4 [Definition 5.11 and Theorem 5.12](https://arxiv.org/html/1912.07973v4) were opened and checked. P1 is annular comparability; P4 is \(\chi_{2R}\ge(1+c_{\rm r})\chi_R\). The theorem supplies common constants on infinitely many dyadic radii at criticality in \(d>2\), and a logarithmic count in sufficiently broad windows. It is not restricted to the paper's main \(d=4\) Gaussianity theorem.

The proof only needs these two properties and MMS. No pointwise scaling exponent or unreviewed improvement of the regular-radius count is used. The separate statement that Duminil-Copin–Panis v2 [Theorem 1.5](https://arxiv.org/html/2404.05700v2) assumes existence of \(\eta\) was checked directly: its \(\eta\le1/2\) conclusion cannot be converted into an unconditional pointwise \(r^{-3/2}\) lower bound.

## 2. Susceptibility-to-point comparison

For every regular \(R\),
\[
c_{\rm r}\chi_R
\le\sum_{\Lambda_{2R}\setminus\Lambda_R}G
\le125C_{\rm r}R^3G(Re_1).
\]
The point \(Re_1\) and every summed point belong to the same regular annulus. The factor \(125R^3\) overbounds the annulus cardinality for every integer \(R\ge1\). Therefore
\(G(Re_1)\ge a_*\chi_R/R^3\), with
\(a_*=c_{\rm r}/(125C_{\rm r})\).

For \(\|z\|_1\le R\), the two successive MMS comparisons are
\[
G(z)\ge G(\|z\|_1e_1)\ge G(Re_1).
\]
Their directions are correct. This extends the lower envelope inside the annulus; no reverse monotonicity or doubling inference is made.

## 3. Common geometry and normalization

The fixed cores \(0\le\psi_i\le f_i\) exist for every nonzero nonnegative continuous Schwartz function. Their positive masses and the Riemann lower bounds are independent of scale. A single dyadic \(K\) exceeding the diameter of their union ensures that all selected differences satisfy \(\|x-y\|_1\le KL\). The same regular radius \(R=KL\) therefore handles every pair of cores.

For that radius, the unnormalized cross covariance is at least
\[
a_*K^{-3}a_i a_jL^3\chi_R.
\]
The denominator is the actual \(\Gamma_L^2\), and the needed direction is the upper bound
\[
\Gamma_L^2\le L^3\chi_{L-1}\le L^3\chi_R.
\]
Dividing yields \(b_{ij}=a_*K^{-3}a_i a_j\). No constant comparing \(\chi_R\) from above with \(\chi_L\) is needed here. Uniform variance upper bounds \(p(f_i)^2\) then give the correlation-coefficient lower bound. The proof is also valid for \(i=j\); it does not rely on disjointness to establish nondegeneracy.

For four tests, both products of the \(b_{ij}\)'s equal
\(a_*^2K^{-6}\prod_i a_i\), so their sum gives the displayed factor two in \(W\). The correlation version has denominator \(\prod_i p(f_i)\), not its square. Both factors were checked.

The abundance refinement uses
\((Kn)^{5/2}\le Kn^3\) once \(n\) exceeds a threshold depending on the fixed \(K\). There are \(c\log n\) good dyadic \(L\)'s in \([n,n^3]\). This has no bounded-gap or fixed-window consequence. The manuscript correctly retains the need for an intersection argument if an even-response estimate is obtained on some other scale set.

## 4. Passage to a field

The already reviewed tightness theorem supplies a field-law subsequence inside any increasing selection of the good scales. The automatic moment theorem applies to the same subsequence, so all cross covariance and \(W\) lower bounds pass. This gives a genuine limiting positive denominator for the four fixed tests. It supplies no negative fourth cumulant until a strict even-response gain is proved on those same scales.

For separated supports, the resulting covariance cannot be purely contact: the limiting cross covariance is positive. This observation is consistent with [two-point-kernel.md](two-point-kernel.md), without using that later note as an input to the present theorem.

## 5. Independent check of the Gaussian obstruction

The covariance
\[
C(x)=\frac1{4\pi|x|}\sum_jR_j^{-1/3}e^{-|x|/R_j},
\quad R_{j+1}=R_j^2,
\]
is a positive sum of massive three-dimensional Green covariances. The sum is well defined on Schwartz tests since the weights are summable and each massive quadratic form is bounded by the massless form. Its partial Fourier representation gives the reflected form as an integral of squared Laplace transforms. This verifies actual reflection positivity of the Gaussian example, not merely positivity of a scalar function.

After rescaling the susceptibility integral, \(\chi(R)/R^2\) has a positive integrand decreasing in \(R\); its all-ratio bound with constant one is exact. Between \(R_j\) and \(R_j^2\), retain the \(j\)th and \((j+1)\)st terms:
\[
\chi(R)\ge c(R_j^{5/3}+R^2R_j^{-2/3}).
\]
Taking powers \(2/7\) and \(5/7\) of these two terms cancels \(R_j\), giving \(cR^{10/7}\). Thus \(\chi(R)/R^{4/3}\to\infty\), since \(10/7-4/3=2/21>0\). The pointwise lower envelope \(cr^{-5/3}\) also follows from the \((j+1)\)st term, with the correct direction \(R_j^{-2/3}\ge r^{-2/3}\).

At \(L_j=R_j^{13/12}\), a fixed positive interior core gives
\(\operatorname{Var}M_{f,L_j}\ge cL_j^3R_j^{5/3}\).
The cross supports are at least \(2L_j\) apart. The earlier-mass contribution is exponentially small, and the later-weight tail is \(O(R_j^{-2/3})\). Dividing the resulting \(CL_j^5\) bound by the variance gives exponents
\[
2(13/12)-5/3=1/2,\qquad
2(13/12)-5/3-2/3=-1/6.
\]
Hence the correlation tends to zero as claimed.

This example has full Gaussian probability realizability and the stated covariance properties. It does not have the prescribed local Ising interaction. It therefore rules out only the abstract all-scale implication stated in the note, not the target model's possible all-scale lower bound.

## 6. Review boundary

No numerical estimate of \(\beta_c\), no finite-size extrapolation, and no assumed critical exponent enter the positive subsequence theorem. The elementary algebra and Gaussian integrals were reconstructed analytically; additional finite enumeration would not verify the outstanding critical even-response estimate.

