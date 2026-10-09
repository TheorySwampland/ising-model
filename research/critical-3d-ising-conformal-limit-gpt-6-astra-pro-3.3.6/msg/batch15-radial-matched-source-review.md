# Complete nonparticipant review of RV — batch 15

Unit **Ising 3.3.6**. Reviewer: **b15_cycle**. Date: **2026-10-09 UTC**.

**Verdict: PASS for the complete frozen RV1–RV34 manuscript, including every unnumbered mathematical consequence, in its stated finite and ordered-coefficient-limit scope.** No mathematical amendment to the author manuscript is required. The exact finite variance-matching branch, the noncommutative trace calculation, the matched massive multiplier, its coefficient, and the positive Gaussian-source contraction all survive this review. The original critical three-dimensional Ising conformal-limit target remains **OPEN**.

## 1. Independence, reviewed identity, and actual reading

The reviewer independently developed and froze the CB finite-cycle manuscript before reading any RV or RC derivation. Root supplied task framing and progress routing for CB, without contributing to its new mathematical steps. Conversely this reviewer had received only the high-level RV target and its frozen identity before completing CB; the reviewer did not derive RV's response gap, Green estimates, limiting multiplier, or Gaussian-source contraction. This is a subsequent nonparticipant review, not a coauthor verification relabeled as independent review.

The reviewed author file is the complete [RV manuscript](../work/batch15-radial-matched-source.md):

| Artifact | UTF-8 bytes | LF | SHA256 | Git blob |
|---|---:|---:|---|---|
| `work/batch15-radial-matched-source.md` | 25,268 | 428 | `7f51892ad35a12c0f5d049bd3f464e581685bda6631ed84fc2ba8ce63e4653ba` | `c0194526e0feceec0cac4fb0a776c270b2138109` |

All eight manuscript sections, RV1–RV34, and their unnumbered arguments were read in full. The full [root development record](batch15-root-development.md) was read for provenance. At that read it was 7,508 bytes, SHA256 `29388fee7014ed78d8149f7b1430384e9940e66ed606b2e4044db795a57bba24`. Its later proposed synthesis of other branches is outside this review and is not adopted here.

The complete actual RC main and complete actual RC review were read from the exact strings in [root's peer archive](../input/batch15-root-peer-intake.json), at immutable source commit `96ba7624f113684ccb593facf70e3261f019304d`. Their bytes, SHA256 values, and Git blob identities were independently recomputed. The first combined display was truncated; the omitted main text from Section 4.1 through its end and the review opening/Section 1 were then read in smaller complete ranges. No complete-read claim depends on the truncated output.

| Credited peer text | UTF-8 bytes | SHA256 | Git blob |
|---|---:|---|---|
| Ising 3.3.7 `work/radial-curvature.md` | 31,664 | `510c805f430f10b975b62af7fc7baf19c16050ad798ea0483c0d12bac8d5cb40` | `37ff7629ee6bbc59519d5ad415e3f85471929c98` |
| Ising 3.3.7 `msg/radial-curvature-review.md` | 20,312 | `5cd8bb571aff6572db978362d289c875852e0307cbee0e2b32712419f2e17ccc` | `dd4cf469f6120cab4dd5ab89e02a8353851fbee3` |

The [reviewer's exact-string intake](../input/batch15-cycle-rv-peer-intake.json) separately preserves these complete texts, the frozen RV text, source identities, reading scopes, and the earlier CB author freeze. The root archive snapshot bound there is 149,409 bytes, SHA256 `9751a3e50cb5b1237c6b26320e68176345a56d891aba63b15fafa96509c79b66`. This review reuses authenticated local archived strings as requested; it does not claim a fresh network retrieval.

RC1–RC17, specifically the actual finite response and matching arguments, were checked as RV's adopted premises. The later killed-volume RC18–RC28 proof was also read, but RV does not require that result and this review does not issue a new verdict on it. RE and the peer batch summary were not read for this review and are not premises. The RC PASS label itself is not used as a substitute for its mathematics.

The root repository guide and this unit's complete ENTRY, input/problem and input/README were read during the independent development, and the guide was refreshed before review. AGENTS2 was not read. Existing mathematical files and all peer files were left unchanged. Root explicitly authorized this new review filename; the additional review intake has the reviewer's assigned `batch15-cycle` prefix.

## 2. The adopted RC finite response and matching construction

### 2.1 Normalized differentiation and the distinct-site coefficient

The finite density in RV2 is exactly RC2 with constant on-site Gaussian variance in the transitive case. A sufficiently small common neighborhood of the quadratic parameters keeps a positive lower quadratic form. Restricting the exponent of every coordinate power to a compact subset of \((-1,\infty)\) supplies the local integrability of arbitrary fixed logarithmic powers, with every fixed polynomial insertion. This justifies the actual normalized finite derivatives. It also gives the smoothness needed for the finite implicit function theorem, rather than only two formal derivatives. Global sign reversal centers every coordinate along the path.

The RC regression calculation gives

\[
 \operatorname{Cov}(\phi_u\phi_v,\log|\phi_x|)
 =G_{ux}G_{vx}/g_x,
 \qquad
 \operatorname{Cov}(\phi_u\phi_v,\phi_x^2/2)
 =G_{ux}G_{vx}.
\]

Thus the stationary covariance first jet is exactly \(\tau'_x(0)=1/g_x\). In the matching problem the diagonal equations force the same jet, because their matrix is \(G\circ G\), which is invertible. No stronger, unproved stationarity premise is being imposed on the matching branch.

For the centered stationary logarithmic score, the actual RC Hermite series starts at degree four. Its scalar covariance is

\[
 F(r)=\tfrac12[(\arcsin r)^2-r^2],\qquad
 B(r)=F'(r)=\tfrac23r^3+\tfrac8{15}r^5+O(r^7).
\]

The marked-leg relation in RC10 is consistent with its coefficient recurrence: a mark at each score site gives \(B(r)\), whereas both marks at one score site give \(-rB(r)\). Summing over **ordered** distinct score-site pairs gives the factors two in both the off-diagonal and diagonal entries of RC4. The coincident score-site term vanishes by RC11, using the exact scalar variance of \(|z|^t e^{-(1+t)z^2/2}\); it cannot be obtained by substituting \(r=1\) in the distinct-site formula. The proof handles this separation correctly.

Consequently the exact curvature used in RV4–RV5 is

\[
 \mathsf C''(0)=G(M-\operatorname{diag}\eta)G,
 \quad M_{xy}=\frac{2B(G_{xy}/\sqrt{g_xg_y})}{\sqrt{g_xg_y}} (x\ne y),
 \quad M_{xx}=-\frac2{g_x}\sum_{y\ne x}\rho_{xy}B(\rho_{xy}).
\]

There is no missing normalization term in the score square: centered normalized second differentiation gives its joint cumulant, and the vanishing first derivative removes the additional inverse-covariance quadratic term. Since \(B(r)>0\) for \(0<r<1\), the strict signs used by RV are valid on each connected positive-interaction component. The manuscript's connected interacting case is this interaction-graph case. The isolated scalar case has zero response as explicitly stated.

### 2.2 Exact matching, common coefficients, and the finite endpoint

The finite variance-map Jacobian is \(-G\circ G\). For a nonzero diagonal matrix \(A\),

\[
 \operatorname{tr}(GAGA)=\|G^{1/2}AG^{1/2}\|_{\rm HS}^2>0,
\]

so the matching branch is locally unique and smooth. Every automorphism preserving \(Q\) maps this branch to another branch with the same initial point. Shrinking to a common interval, possible because the finite automorphism group is finite, uniqueness identifies them. Transitivity therefore makes all \(\tau_x(t)\) equal on that interval, not merely their first two jets. A single common \(\eta\) in RV5 is justified.

The finite endpoint statement also has the stated scope. The matching coefficients have positive first derivatives and hence are positive for sufficiently small positive \(t\). A smooth convex splice within that positive interval with a positive coefficient asymptotic to \(t\) preserves the branch near zero. RC provides such an extension. Its Laplace argument is finite: the leading radial potential is \(t\sum_x(\log r_x-r_x^2/2)\), with unique maximum at all radii one, while the remaining diagonal coefficients are bounded and sign independent at that maximum. The inequality

\[
 \log r-r^2/2\le-1/2-(r-1)^2/2
\]

provides a Gaussian majorant after radial rescaling, including fixed polynomial insertions. The endpoint sign weight retains precisely \(J\). Nothing here fixes variances after leaving the local matching interval or provides an interval uniform in volume. RV says exactly this.

## 3. The transitive trace identity does not require commutativity

### 3.1 The common second jet

Transitive invariance makes the diagonal of \(GMG\) and that of \(G^2\) constant. Since every matched diagonal second derivative is zero, its common equation is

\[
 \eta=\frac{(GMG)_{xx}}{(G^2)_{xx}}.
\]

Summing these equal equations and using cyclicity of a finite trace gives

\[
 \eta=\frac{\operatorname{tr}(GMG)}{\operatorname{tr}(G^2)}
      =\frac{\operatorname{tr}(G^2M)}{\operatorname{tr}(G^2)}.
\]

Neither step interchanges \(G\) and \(M\) as matrices. No simultaneous diagonalization or commutative automorphism algebra is assumed. This verifies RV6 in its advertised generality.

### 3.2 The strict susceptibility gap and its factors

The common row sum \(m_0\) exists by transitive invariance. Since \(M\) has nonnegative off-diagonal entries,

\[
 m_0I-M=\sum_{\{x,y\}}w_{xy}(e_x-e_y)(e_x-e_y)^T.
\]

Substitution in the preceding trace quotient gives RV8 with each unordered pair once:

\[
 a=m_0-\eta
   =\frac{\sum_{\{x,y\}}w_{xy}\|Ge_x-Ge_y\|_2^2}
          {\operatorname{tr}(G^2)}.
\]

A positive-interaction pair has positive weight; invertibility of \(G\) makes its columns distinct. Thus \(a>0\) when there is an interaction in the connected model. For \(G\mathbf1=\chi\mathbf1\), contracting RV5 against \(\mathbf1\) gives exactly \(\chi''(0)=\chi^2a\), and \(\chi'(0)=0\). The factor \(|V|^{-1}\) in susceptibility cancels the vector norm \(\|\mathbf1\|^2=|V|\). There is no factor two or volume left over.

As an independent analytic consistency check of these factors, for
\(G=g\begin{pmatrix}1&r\\r&1\end{pmatrix}\), put \(w=2B(r)/g\). Then the trace formula gives

\[
 a=\frac{w(1-r)^2}{1+r^2},\qquad
 \chi^2a=\frac{2gB(r)(1-r^2)^2}{1+r^2}.
\]

The latter is the remaining off-diagonal covariance derivative, since both diagonal derivatives vanish, and agrees with the adopted two-site RC formula after restoring the factor \(g\). This check is algebra in the review, not a checker execution.

### 3.3 Abelian convolution form

On the torus, symmetry and translation invariance give \(H=G*G\) and

\[
 (GMG)_{00}=m_dH(0)+\sum_{z\ne0}w(z)H(z).
\]

Dividing by \(H(0)\) proves RV10. Positivity of \(H\) follows from the positive Green kernel; Cauchy–Schwarz bounds \(H(z)\) by \(H(0)\). Equality at nonzero torus displacement would identify two translated rows of the invertible covariance, so the strict inequality used in the finite gap is sound. This is the actual covariance-square-weighted subtraction. Replacing it by the row sum is a different finite choice, as RC17 and RV both state.

## 4. Fixed-mass thermodynamic coefficients and the Ising dictionary

For \(L\ge5\), the six nearest neighbors of every torus vertex are distinct, so RV11 has diagonal \(\beta(6+\mu^2)\) and edge couplings exactly \(\beta\). The constant vector is an eigenvector with eigenvalue \(\beta\mu^2\); this verifies RV12. At radii one the diagonal mass contributes a sign-independent factor. Thus the finite endpoint retains exactly the stated Ising pair coupling, with periodic boundary condition. This does not identify a free-boundary critical limit.

For fixed \(\mu>0\), the massive Green kernel and its convolution are absolutely summable. Periodizing the Green function solves the finite periodic inverse equation, proving the first RV14 identity; convolving two such periodizations proves the second. The nonlinear definition of \(w\) does not invalidate its thermodynamic passage. In centered torus representatives the Green periodization has an exponential bound in torus distance, with constants uniform for sufficiently large \(L\) at the fixed mass. The Gaussian conditioning bound and a fixed-mass upper bound on the periodized diagonal keep distinct correlations uniformly below one. Consequently \(B(\rho)/\rho^3\) is bounded on their common correlation interval and supplies a summable periodized majorant for \(w\). The diagonal \(M\) sum has an additional Green factor. These bounds justify passage in both sums in RV15.

The same bounds make the covariance derivatives uniformly bounded kernels at each fixed positive mass. A fixed absolutely summable source may therefore be contracted before or after this coefficient limit, by truncating the source and controlling its absolute tails. In particular the later periodized Gaussian source is legitimate for each fixed \(R\). This is a statement about finite derivative coefficients; the proof never requires a positive-\(t\) infinite-volume matching law.

The exact cancellation in RV16 follows directly:

\[
 \widehat M_\mu(k)-\eta_\mu
 =\sum_{z\ne0}w_\mu(z)
   \left[\cos(k\cdot z)-\frac{H_\mu(z)}{H_\mu(0)}\right].
\]

The common diagonal \(m_{d,\mu}\) cancels before any small-mass limit. There is no premise that \(\eta_\mu\) remains bounded. This verifies that the new calculation actually studies the exact local matching branch and does not reintroduce the earlier bounded-jet restriction.

## 5. Massive Green bounds, constants, and domination

### 5.1 Heat-kernel estimate and massive decay

The contour shift in RV19 is valid because the Fourier integrand is entire and periodic in each coordinate for integer \(z\). Its absolute integral after the shift has damping

\[
 \exp[-2s\sum_j\cosh\xi_j(1-\cos k_j)],
\]

whose integral is bounded by \(C(1+s)^{-3/2}\), uniformly in the chosen bounded tilts. The remaining real factor is
\(\exp[-\xi\cdot z+2s\sum_j(\cosh\xi_j-1)]\). Taking \(\xi\) parallel to \(z\) with length \(c_0\min\{r/s,1\}\), and then taking \(c_0\) small, produces \(-c r^2/s\) for \(s\ge r\) and \(-cr\) for \(s<r\). Thus both the prefactor and the stated exponent in RV19 are proved.

The semigroup representations RV20 have the correct powers of \(\beta\) and the correct extra factor \(s\) for the convolution. In the Green integral, the range \(s<r\) gives an exponentially small contribution in \(r\). On \(s\ge r\), split both exponents in half and use \(\mu^2s+cr^2/s\ge c'\mu r\). The remaining \(s^{-3/2}e^{-cr^2/(2s)}\) integral is \(O(r^{-1})\). This gives the first RV17 bound uniformly for \(0<\mu\le1\). In the convolution integral the corresponding residual integral is bounded by \(C\mu^{-1}\), proving the additional exponential convolution bound used in periodization.

### 5.2 Local scaling and continuum normalizations

After Fourier rescaling, the local heat-kernel limit uses
\(q(\mu k)/\mu^2\to|k|^2\) and the global Brillouin-cube lower bound \(q(k)\ge c|k|^2\). The latter gives an integrable Gaussian majorant for every fixed rescaled time. RV21 follows for arbitrary sequences with \(\mu z_\mu\to x\), not only coordinate-aligned sequences.

In the semigroup representations the change of time variable gives

\[
 \mu^{-1}G_\mu(z)
 =\beta^{-1}\int_0^\infty e^{-s}\mu^{-3}p_{s/\mu^2}(z)\,ds,
\]

\[
 \mu H_\mu(z)
 =\beta^{-2}\int_0^\infty s e^{-s}\mu^{-3}p_{s/\mu^2}(z)\,ds.
\]

These confirm both scaling powers in RV18. For \(x\ne0\), the small-time exceptional interval contributes at most a polynomial in \(\mu^{-1}\) times \(e^{-c|x|/\mu}\); it vanishes. The remaining integrands have the displayed \(s^{-3/2}e^{-c|x|^2/s}e^{-s}\) and \(s^{-1/2}e^{-c|x|^2/s}e^{-s}\) majorants. At \(z=0\) the second majorant remains integrable without the spatial exponential. Therefore the three limits in RV18 have exactly the values

\[
 \frac{e^{-|x|}}{4\pi\beta|x|},\qquad
 \frac{e^{-|x|}}{8\pi\beta^2},\qquad
 \frac1{8\pi\beta^2},
\]

respectively. There is no undetermined lattice Green normalization. The sequential argument on compact annuli also gives the uniformity needed for Riemann sums.

### 5.3 The subtraction estimate near zero

The Fourier integral for \(H_\mu(0)\), with \(q(k)\asymp|k|^2\), gives its two-sided order \(\mu^{-1}\). The nonnegative Fourier difference in RV22 is bounded by splitting at \(|k|=r^{-1}\). The lower-frequency radial integrand is at most \(Cr^2\), integrated over length \(r^{-1}\); the higher-frequency integral is bounded by \(C\int_{1/r}^{C_0}u^{-2}\,du\). Each is \(O(r)\), uniformly in the mass. Combining this with the lower on-site bound and \(0\le H_\mu(z)\le H_\mu(0)\) gives precisely

\[
 0\le1-H_\mu(z)/H_\mu(0)\le C\min\{1,\mu|z|\}.
\]

This factor is sufficient to remove the otherwise logarithmic short-distance divergence after rescaling.

The on-site limit \(g_\mu\to g\in(0,\infty)\) follows from domination by the integrable three-dimensional symbol inverse. The on-site variances are also bounded below uniformly for \(0<\mu\le1\), either from the zero-step walk term or from \(g_\mu\ge g_1>0\). The conditional variance inequality

\[
 g_\mu(1-\rho_\mu(z)^2)\ge[\beta(6+\mu^2)]^{-1}
\]

and \(g_\mu\le g\) give a uniform distinct-correlation gap. The continuous quotient \(B(r)/r^3\) is consequently uniformly bounded. The final RV17 bound follows, and the actual cubic coefficient gives

\[
 \frac4{3g^4}\left(\frac1{4\pi\beta}\right)^3
 =\frac1{48\pi^3\beta^3g^4}.
\]

This verifies the coefficient in RV23. The fourth power of \(g\), rather than a third power, is necessary and is present.

## 6. Matched multiplier, \(\log(4/3)\), and global bounds

For \(p\) in a compact set the combined bracket satisfies

\[
 \left|\cos(\mu p\cdot z)-H_\mu(z)/H_\mu(0)\right|
 \le C_p\min\{1,\mu|z|\}.
\]

Together with \(w_\mu(z)\le C e^{-c\mu|z|}(1+|z|)^{-3}\), shell counting makes the region \(0<\mu|z|\le\varepsilon\) contribute at most \(C_p\varepsilon\). The region \(\mu|z|\ge A\) has a uniformly vanishing exponential tail. On the remaining annulus the kernel limits are uniform and give the Riemann sum in RV27. This proves the asserted local uniformity in \(p\); no cancellation of two separately divergent limits is used.

The angular integral contributes \(4\pi\), converting the coefficient just checked to

\[
 \Gamma=\frac1{12\pi^2\beta^3g^4}.
\]

At zero momentum the remaining radial integral is

\[
 \int_0^\infty\frac{e^{-3s}-e^{-4s}}s\,ds=\log(4/3).
\]

The extra \(e^{-s}\) comes from \(H_\mu(z)/H_\mu(0)\), so this constant is specifically the matched-variance constant. Keeping the bracket intact is mathematically necessary near the rescaled origin.

For nonzero momentum, use \(\sin(rs)/(rs)=\int_0^1\cos(rvs)\,dv\). Integrating the convergent cosine difference yields

\[
 \frac12\int_0^1\log(1+r^2v^2/9)\,dv
 =\frac12\log(1+r^2/9)-1+\frac3r\arctan(r/3).
\]

This verifies every term and the continuous value at zero in RV24. In particular the profile decreases from a positive value at zero and becomes negative for sufficiently large \(r\); the manuscript correctly avoids a positive-semidefinite conclusion for the full covariance curvature.

For the susceptibility, the already checked finite identity gives
\(\chi''/\chi=a/(\beta\mu^2)\). Thus its scaled ordered limit is \(\Gamma\log(4/3)/\beta\), exactly

\[
 \frac{\log(4/3)}{12\pi^2(\beta g)^4}.
\]

The extra \(\beta^{-1}\) comes from susceptibility; it has not been lost between RV25 and RV26.

Both RV29 bounds are valid. The lower profile bound uses
\(\frac12\int_0^1(r^2v^2/9)\,dv=r^2/54\). For the global multiplier bound,

\[
 |\mathcal M_\mu(\mu p)-a_\mu|
 \le\frac{\mu^2|p|^2}{2}\sum_{z\ne0}w_\mu(z)|z|^2,
\]

and the final sum is \(O(\mu^{-2})\) by the same exponential shell estimate. The zero-mode term is uniformly bounded by the matched-subtraction estimate. Therefore \(|\mathcal M_\mu(\mu p)|\le C(1+|p|^2)\) holds for all real \(p\), which is stronger than the local convergence and is sufficient for the next contraction.

## 7. The original positive Gaussian profile and its strictly positive contraction

At every fixed real \(R\ge1\), the source in RV30 is positive and absolutely summable. Its finite-torus periodization is an actual positive source, and the fixed-mass passage described above gives RV31. The two derivatives are taken first on actual finite matching branches. The symbols \(V_R\) and \(V_R''\) are then limits of their zero-time values and second derivatives; the latter is not differentiated from an unconstructed infinite-volume function.

The Gaussian Poisson formula has the correct prefactor \((2\pi)^{3/2}R^3\). On the Brillouin cube the nearest reciprocal-lattice images provide a uniform Gaussian bound, including its boundary, and all other images have a uniformly summable exponential tail. After \(k=p/R\), the normalized transform converges to \((2\pi)^{3/2}e^{-|p|^2/2}\). The rescaled denominator satisfies

\[
 R^2(\mu^2+q(p/R))=1+R^2q(p/R)\asymp1+|p|^2.
\]

Combining this with the global RV29 bound gives Gaussian integrable majorants for both integrals over the expanding rescaled cube. Dominated convergence therefore gives the two powers in RV34: the source-transform square contributes \(R^6\), Fourier measure contributes \(R^{-3}\), and the one or two propagator denominators contribute \(R^2\) or \(R^4\). The resulting powers are exactly \(R^5\) and \(R^7\). The factor \((2\pi)^3\) from the transform square cancels the Fourier measure normalization.

Consequently the quotient coefficient is \(\Gamma/\beta\) times the stated integral ratio, verifying the normalization in RV32. No integer restriction on \(R\) enters Poisson summation, the majorants, or the denominator scaling, so the all-real-\(R\) limit is established as claimed.

For positivity, write

\[
 J_2=\int_{\mathbb R^3}\frac{|p|^2e^{-|p|^2}}{(1+|p|^2)^2}\,dp.
\]

Integration of the rapidly decaying vector field
\(p e^{-|p|^2}(1+|p|^2)^{-2}\) gives exactly

\[
 2J_2=3I_2-4\int_{\mathbb R^3}
                 \frac{|p|^2e^{-|p|^2}}{(1+|p|^2)^3}\,dp
 \le3I_2.
\]

Applying the lower profile bound to the numerator therefore gives

\[
 \int\frac{e^{-|p|^2}\mathcal H(|p|)}{(1+|p|^2)^2}\,dp
 \ge[\log(4/3)-1/36]I_2>0.
\]

The factor \(1/36\) is \((3/2)/54\). The upper bound is \(\log(4/3)I_2\). These prove both sides of RV33 and strict positivity without assuming that the full multiplier is positive, and without numerical quadrature. Positivity and finiteness of \(I_1\) justify division in RV32. The proof thus controls the actual Gaussian source's full momentum distribution, rather than only its zero mode.

Multiplying this source by a nonzero deterministic factor independent of \(t\) multiplies its variance and second derivative by the same square. The relative coefficient is unchanged, as stated. This observation concerns the auxiliary response and does not identify a physical Ising normalization or exponent.

## 8. Scope of all remaining conclusions

Every local continuous-spin variance is fixed on each actual finite matching interval, so its derivatives of all orders on that interval vanish. The strictly positive susceptibility second derivative and positive asymptotic Gaussian-source second derivative are compatible with that fact, since off-diagonal covariances remain free to vary. The credited RC obstruction to matching the entire covariance is kept separate from the valid local matching branch used here.

The positive Gaussian-source relative curvature is asymptotic to \(c_{\rm G}R^2\). It therefore precludes a uniform bound on these normalized second-derivative coefficients, even after allowing the exact local matching jets. It does not imply divergence at any fixed positive interpolation parameter. The matching intervals can shrink; no uniform Taylor remainder is supplied; a scale-dependent choice such as \(t\asymp R^{-1}\) cannot be inserted into the finite Taylor expansion from this calculation alone.

The order of operations is preserved throughout: finite differentiation, then thermodynamic limits at fixed strictly positive mass, then small mass, with \(\mu=R^{-1}\) in the growing-source theorem. No parameter derivative is exchanged with an independently asserted thermodynamic law. No positive-time critical radial law is constructed. The exact finite hard endpoint retains the pair coupling at \(\beta=\beta_c\), but it gives no estimate joining this auxiliary start curvature to the original critical Ising fourth deficit or to a free-boundary scaling theorem.

The manuscript's final list of unpaid original requirements is accurate: the specified critical Gibbs state, one fixed exponent and amplitude, all-real-mesh field convergence, all Schwartz mixed moments, non-Gaussianity, full OS including clustering, and admissible Möbius covariance remain open. The new result supplies a concrete long-wave response requirement after local variance matching; it does not discharge any of these original limit obligations by itself.

## 9. Verification boundary and final disposition

No numerical checker, parameter sweep, quadrature, old experiment, or external theorem search was run for this review. The two-coordinate calculation, the heat-kernel domination, the normalization counts, the profile integral, and the source-sign calculation above are analytic checks of concrete risks in the proof. The only executable operations for this review read files, authenticate byte/hash/blob identities, preserve exact source strings, and check the review artifacts. They are not mathematical experiments.

The author manuscript remains at the reviewed frozen identity. The additional intake contains the complete reviewed text and adopted peer proof/review strings, with explicit full versus unused reading scopes. This review does not assign itself a self-referential hash; its eventual handoff reports its external identity.

**Final disposition: PASS, with no author correction required.** RV is a fully supported finite and ordered-coefficient-limit advance after exact local variance matching. Its credited finite RC input is used in its actual proved form, and its long-wave source calculation is independently established in the frozen author manuscript. The original Ising conformal-limit problem is still **OPEN**.
