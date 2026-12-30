# Independent source audit of growing blocks and microscopic projection

Reviewed file: [growing-block normalization](growing-block-normalization.md).

Reviewed SHA-256: `b4d115ec209376bbadb210da572f8b373c33ae2b0d1d192e7b4b4f7b91f7fc8e`.

Reviewer: the independent source-audit agent. The existing research units were read only. This review concerns the complete revised note, including its direct Hilbert-space strengthening, finite \(L^p\) extension, large-radius estimate, and repaired all-Schwartz diagonal construction. No additional numerical tests were needed: the new claims have direct analytic proofs.

## Verdict

The mathematical conclusions in the reviewed version pass this audit. In the prescribed critical free nearest-neighbor Ising model, the symmetric linear-block residual on the normalized reference probe has the uniform two-sided order

\[
\left\|X_N(T_{R,N}\psi-\psi)\right\|_p
\asymp_{p,\psi}\min\{1,(R/N)^2\},
\qquad N\ge N_0,\quad R\in\mathbb N,
\]

for every fixed finite \(p\ge1\). The quantifier over \(N\) is over all sufficiently large positive real numbers. For \(R/N\to\infty\), its variance tends to one, with error \(O(N/R)\). These conclusions use neither a critical exponent nor a limiting field.

The separate spectral argument also correctly proves a positive actual-model macroscopic residual lower limit for a Gaussian test on every prescribed family \(R_N/N\to\theta>0\). Its use of covariance tangents does not assume their uniqueness, radiality, homogeneity, or conformal invariance.

The revised diagonal construction is now valid for all Schwartz tests and for convergence in law in strong \(\mathcal S'\). The earlier countable-test quantifier gap has been repaired by a scalar covariance bound uniform over a fixed Schwartz seminorm, followed by thresholds that compensate for growing local moment constants.

The majority Walsh identities, their asymptotic constants, and the ferromagnetic bounds on the projection amplitude are correct. They demonstrate exponential growth of the particular absolute-coefficient moment bound. They do not prove exponential growth of an optimal moment bound or rule out arguments retaining signed cancellations.

One minor attribution wording should be adjusted at (6.5): the common nearest-neighbor value \(q(1)\) for every orientation uses the model's cubic symmetry in addition to translation invariance. This symmetry is available in the prescribed model, so there is no mathematical gap.

## 1. Inputs actually used and their scope

The local odd projection and its two-window covariance cancellation were inspected in [local odd-field projection](local-odd-field-projection.md), especially Sections 4 and 10, and in the corresponding independent [local odd-field review](review-local-odd-field-projection.md). They concern a fixed local observable before the limit is taken. The proof uses the local current IIC limit and fixed-window current mixing in Panis, [arXiv:2406.15243v1](https://arxiv.org/html/2406.15243v1), Theorems 3.1 and 2.4, respectively. The source-audit agent checked these v1 statements and their finite-window restrictions directly in the preceding audit. The root separately checked the accepted v2 and recorded that the hypotheses needed here are unchanged; its mixing theorem is renumbered 2.5. No growing-support rate is imported from either version.

The two additional quantitative inputs are the ordinary ferromagnetic pairing bound and the sliding infrared inequality of Aizenman–Duminil-Copin, [arXiv:1912.07973v4, Theorem 5.6](https://arxiv.org/abs/1912.07973v4). The latter applies to the nearest-neighbor Griffiths–Simon setting in dimension greater than two and explicitly includes the critical endpoint. With the critical coupling absorbed into constants, it yields

\[
\chi_L\le C(L/K)^2\chi_K\qquad(L\ge K\ge1).
\]

Its proof and endpoint scope were already reviewed from the repository's pinned source TeX. The prior audit recorded the harmless intermediate Fourier-prefactor bookkeeping issue rather than silently treating the source proof as an unexplained black box. Nothing in the present note needs a pointwise power-law asymptotic or a positive anomalous exponent.

The one-test variance normalization and common covariance seminorm are from the independently checked, commit-pinned [compactness-route.md](https://github.com/TheorySwampland/ising-model/blob/f0b3f4bdf6165b10c6b543626709258e0f2dc13d/research/critical-3d-ising-conformal-limit/work/compactness-route.md), equations (1)–(5). In the notation of the reviewed note,

\[
Q_N^+(f)\le C_s p_s(f)^2,
\qquad
\mathbb E|X_N(f)|^{2m}\le(2m-1)!![Q_N^+(f)]^m.
\]

These statements apply uniformly over real \(N\ge2\). The test seminorm is continuous on Schwartz space even though it involves no derivatives. Its purpose here is to bound lattice sums; the absolute value of a Schwartz function is never assumed smooth.

For strong-dual tightness and convergence, the invoked result is Biermé–Durieu–Wang, [*Generalized random fields and Lévy's continuity theorem on the space of tempered distributions*](https://idpoisson.fr/bierme/Recherche/Publications/LevyTheorem.pdf), Lemma 5.2 and Theorem 5.1. Their theorem is explicitly for the strong topology, and the earlier source audit also checked the Borel-field identification needed to identify random-field laws. The present note uses this established compactness mechanism without claiming new topological facts about \(\mathcal S'\).

### Reference variance and distant covariance

The plateau \(\psi\ge1\) on \([0,1]^3\) gives

\[
V_\psi(N)\ge c_\psi N^3\chi_{\lfloor N/4\rfloor}.
\]

Indeed, for each displacement with sup norm at most \(N/4\), at least \(cN^3\) admissible pairs remain in the plateau cube. Integer floors affect constants only. Combining this with MMS, cubic symmetry, and the sliding bound gives, for every sufficiently distant physical translation \(h\),

\[
0\le \mathbb E[X_N(\psi)X_N(\tau_h\psi)]
\le C_\psi/|h|_\infty.
\]

The estimate is uniform over all large real \(N\) and all such \(h\). The two support sums have size \(O(N^3)\) each, their pairwise separations are comparable to \(N|h|\), and

\[
\frac{N^3}{\chi_{\lfloor N/4\rfloor}}
\frac{\chi_L}{L^3}
\le C\frac NL,
\qquad L\asymp N|h|.
\]

This uniformity is the essential native input for both lower-bound arguments below.

## 2. Exact linear-block identity and microscopic rate

For integer \(R\ge0\), the coefficient sum in \(F_R=|B_R|^{-1}\sum_{z\in B_R}\sigma_z\) is one, so the fixed-local theorem gives \(L(F_R)=1\) whenever \(R\) is held fixed. This assertion does not by itself address a varying radius.

The stronger varying-radius identity is elementary and exact:

\[
b_N\sum_x(\tau_xF_R-\sigma_x)f(x/N)
=X_N(T_{R,N}f-f).
\]

Absolute convergence follows from Schwartz decay and bounded spins; the finite block average can be interchanged with the lattice sum. The sign of the shift in \(T_{R,N}\) agrees with reindexing \(x+z\) as the spin location.

The cube has zero first moment. Its mean squared Euclidean radius is

\[
|B_R|^{-1}\sum_{z\in B_R}|z|_2^2=R(R+1)\le2R^2
\quad(R\ge1).
\]

Taylor's integral remainder therefore yields

\[
p_s(T_{R,N}f-f)\le C_s(R/N)^2p_{s,2}(f)
\quad(1\le R\le N).
\]

All shifts remain in a fixed bounded set in this regime, so the Schwartz-weight translation constant is independent of \(R,N\). The pairing bound then gives (3.4) for every finite \(p\ge1\). The case \(R=0\) is identically zero and creates no problem for the later \(R_N=o(N)\) statement.

For residual field laws, the same estimate makes the characteristic functionals uniformly continuous at zero in a common Schwartz seminorm and forces their pointwise limit to be one. The quoted Schwartz-space Lévy theorem yields convergence to the zero law in strong \(\mathcal S'\). This conclusion requires no chosen limiting law for the original fields.

## 3. Actual-model macroscopic lower limit by spectral measures

The spectral proof is logically independent of the later finite-scale strengthening and is valid as written.

1. If \(R_N/N\to\theta>0\), the empirical probability measures on \(B_{R_N}/N\) tend to normalized Lebesgue measure on \([-\theta,\theta]^3\). For a Schwartz test, applying this to each derivative gives convergence of \(T_{R_N,N}f\) to \(T_\theta f\) in every Schwartz seminorm. Compactness of the possible translation parameters controls the weighted tails. This works for arbitrary positive real \(N\), without selecting integer observation scales.

2. Every normalized field subsequence has a further law-convergent subsequence. Uniform higher moment bounds give passage of covariance. If \(k_N/N\to h\) with \(k_N\in\mathbb Z^3\), simultaneous translation by \(k_N/N\) preserves the lattice covariance exactly. Continuity in the common seminorm then passes this identity to the tangent covariance for the arbitrary real translation \(h\).

3. The tangent covariance is a continuous translation-invariant positive bilinear form on real Schwartz space. Its complex sesquilinear extension is positive. The usual Schwartz-kernel reduction gives a positive-definite tempered covariance distribution, so Bochner–Schwartz supplies a positive tempered spectral measure. This is the precise positivity required by that theorem; it is stronger than merely having a pointwise nonnegative covariance function. No assumption of isotropy is inserted.

4. A spectral measure supported at the origin would make every translated reference covariance equal to \(Q(\psi,\psi)=1\). The native \(C_\psi/|h|\) bound passes to each fixed \(h\) tangent covariance and rules this out. Thus the measure has positive mass away from zero. The possibility of additional mass at zero does not affect the argument.

5. For a cube average, the Fourier multiplier is the product of three sinc factors. For every nonzero frequency, at least one factor has modulus strictly below one, and all factors have modulus at most one. The multiplier therefore differs from one at every nonzero frequency. The Gaussian test has a Fourier transform with no zeros. Consequently its residual spectral integrand is strictly positive at every nonzero frequency, and the residual covariance is positive in every tangent.

Positivity separately in every tangent is sufficient for the claimed full-family positive lower limit because the family is relatively compact. If the lower limit were zero, one could select real \(N_j\to\infty\) with residual variance tending to zero, then select a field-law tangent along that sequence. The moving test converges in Schwartz space, and the common covariance bound shows that replacing it by the limiting residual test changes its variance by a quantity tending to zero. Covariance moment passage would then contradict strict positivity in that tangent. This is the missing compactness step in many incorrect pointwise-positive arguments; it is present here.

The Gaussian test is relevant: a generic test may have Fourier zeros containing the spectral support. The separate reference-probe Hilbert proof avoids this issue and gives a stronger finite-scale result for the prescribed positive compact reference probe.

## 4. Direct Hilbert-space lower bound and exact constants

Let \(Y_z\) be a stationary centered real Hilbert-space field with \(V=\|Y_0\|_2^2>0\). Write

\[
d(u)=\|Y_u-Y_0\|_2^2,
\qquad E_R=|B_R|^{-1}\sum_{z\in B_R}d(z).
\]

For \(|u|_\infty\le R\), each coordinate overlap of \(B_R\) and \(B_R+u\) has at least half the original cardinality. Hence the overlap \(I\) has cardinality at least \(|B_R|/8\). For \(z\in I\), stationarity and the squared triangle inequality give

\[
d(u)\le2d(z)+2d(z-u).
\]

Both sums over \(I\) are bounded by the sum over \(B_R\), producing exactly

\[
d(u)\le32E_R.
\]

Every nonzero integer vector \(H\) can be decomposed into
\(q=\lceil |H|_\infty/R\rceil\) integer increments, each of sup norm at most \(R\). The unsquared triangle inequality, followed by the preceding bound on every increment, gives

\[
d(H)\le32q^2E_R.
\]

Stationarity also gives the exact identity

\[
E_R=2\langle Y_0,Y_0-\overline Y_R\rangle
\le2\sqrt V\,\|Y_0-\overline Y_R\|_2.
\]

With \(D(H)=V-\langle Y_0,Y_H\rangle=d(H)/2\), this implies

\[
\|Y_0-\overline Y_R\|_2
\ge\frac{D(H)}{32q^2\sqrt V},
\qquad
\|Y_0-\overline Y_R\|_2^2
\ge\frac{D(H)^2}{1024q^4V}.
\]

Thus the constant and powers in (4.9) are correct. No independence or positive correlation is needed for this Hilbert-space comparison.

For the actual Ising field set \(Y_z=X_N(\tau_{z/N}\psi)\). Exact integer translation invariance gives stationarity and \(V=1\), even for noninteger \(N\). Choose a fixed sufficiently large \(h\), and let \(H_N=\lceil hN\rceil e_1\). The native covariance tail gives \(D(H_N)\ge1/2\), uniformly for all sufficiently large real \(N\). Since \(R\ge1\),

\[
q\le hN/R+2\le(h+2)\max\{1,N/R\}.
\]

Consequently

\[
\|X_N(T_{R,N}\psi-\psi)\|_2
\ge\frac1{64(h+2)^2}\min\{1,(R/N)^2\}.
\]

The small-radius upper bound was proved in Section 2 of this review. At large radii, Minkowski and stationarity give \(\|\overline Y_R-Y_0\|_2\le2\). These two bounds prove the entire claimed range with constants independent of \(R,N\).

### Finite moments and large radii

For \(p\ge2\), monotonicity of norms gives the lower bound, while Taylor plus pairing gives the upper bound for \(R\le N\). For \(R\ge N\), every \(Y_z\) has the same law as \(Y_0\); its fixed \(p\) norm is uniformly bounded by the pairing inequality. Minkowski again yields the upper bound. No growing translated Schwartz seminorm is used in this step.

For \(1\le p<2\), the interpolation inequality

\[
\|Z\|_2\le\|Z\|_1^{1/3}\|Z\|_4^{2/3}
\]

combines the proved \(L^2\) lower and \(L^4\) upper bounds to give the same order in \(L^1\), and norm monotonicity finishes the intermediate values of \(p\). The exponents preserve \(\min\{1,(R/N)^2\}\) exactly.

Finally, positivity, Cauchy–Schwarz, and the distant covariance bound imply

\[
0\le\langle Y_0,Y_z\rangle
\le C_\psi\min\{1,N/(1+|z|_\infty)\}.
\]

For \(R\ge N\), summing cubic shells to radius \(2R\) bounds the displacement sum by \(CN R^2\). Each displacement has at most \(|B_R|\) ordered pairs in the block, so both the block-average variance and its covariance with \(Y_0\) are \(O(N/R)\). Expanding the residual variance gives (4.11). This checks the limit one for \(R/N\to\infty\), including its uniform quantifiers.

## 5. Repaired diagonal construction

The revised proof correctly makes its covariance control uniform over tests. For fixed \(j\), put \(K_j=H_j/L(H_j)-\sigma_0\), and let

\[
C_j(z)=\langle K_j\tau_zK_j\rangle.
\]

The previously proved two-window cancellation says \(C_j(z)/G(z)\to0\) as \(|z|\to\infty\), with \(j\) fixed. For a fixed displacement cutoff \(K\), exact lattice reindexing and discrete Cauchy–Schwarz give

\[
\sum_x|f(x/N)f((x+z)/N)|
\le\sum_x|f(x/N)|^2
\le C_sN^3p_s(f)^2.
\]

Thus the near contribution is bounded by

\[
C_s\frac{\sum_{|z|_\infty\le K}|C_j(z)|}
{\chi_{\lfloor N/4\rfloor}}p_s(f)^2,
\]

and the far contribution by
\(C_s\sup_{|z|_\infty>K}|C_j(z)|/G(z)\,p_s(f)^2\).
The first tends to zero for each fixed cutoff by critical susceptibility divergence; the second tends to zero as the cutoff increases. Taking the infimum over cutoffs produces a scalar \(\eta_j(N)\to0\) valid for every Schwartz test. There is no interchange of two uncontrolled limits.

For fixed \(j\), the local odd moment comparison gives finite even-moment constants proportional to \(D_{K_j}\). Interpolation with the preceding uniform covariance estimate gives a bound tending to zero in every fixed even \(L^q\) norm, uniformly over \(p_s(f)\le1\). A threshold \(N_j\) can therefore enforce the finitely many inequalities with \(q=2,4,\ldots,2j\), for all real \(N\ge N_j\). It need not be uniform in \(j\); growth of \(D_{K_j}\) is explicitly absorbed into these thresholds.

Making the thresholds strictly increasing and at least \(j[1+\operatorname{diam}(\operatorname{supp}H_j)]\) gives the stated support-diameter condition. For every fixed finite \(p\), eventually \(2j\ge p\), and the selected residual has \(L^p\) norm bounded by \(j^{-1}p_s(f)\). This proves all-test convergence without relying on a countable dense list whose extension constants might diverge. The same uniform covariance seminorm gives characteristic equicontinuity and strong \(\mathcal S'\) convergence to zero.

The corrected construction proves existence of some sufficiently slowly growing family. It supplies neither an explicit threshold rate nor a prescribed polynomial support scale. The scalar error-array example in the note correctly demonstrates why fixed-parameter convergence and bounded moments alone do not justify such a rate. Approximating the original field by a block field whose own convergence remains unknown cannot establish convergence of the original field.

## 6. Majority Walsh coefficients and endpoint asymptotic

For \(m=2k+1\), averaging a Walsh coefficient first over one chosen spin in its odd index set replaces majority by the indicator that the remaining \(2k\) spins sum to zero. On this balanced slice, the generating polynomial is
\((1+t)^k(1-t)^k=(1-t^2)^k\). This gives exactly

\[
\widehat{\operatorname{Maj}}(A)
=(-1)^s\frac{\binom{2k}{k}}{2^{2k}}
\frac{\binom{k}{s}}{\binom{2k}{2s}},
\qquad |A|=2s+1.
\]

Summing over all index sets uses
\(\binom{2k+1}{2s+1}/\binom{2k}{2s}=(2k+1)/(2s+1)\), so both the coefficient sum and the integral representation in (6.2) are exact.

For completeness, the dominated-convergence step in the endpoint asymptotic can be written explicitly:

\[
\int_0^1(1+t^2)^k\,dt
=\frac{2^k}{k}\int_0^k
\left(1-\frac uk+\frac{u^2}{2k^2}\right)^k\,du.
\]

The integrand, extended by zero beyond \(k\), converges pointwise to \(e^{-u}\). For \(0\le u\le k\), its base is at most \(1-u/(2k)\), so the integrand is bounded by \(e^{-u/2}\). Dominated convergence therefore makes the integral tend to one. Stirling then gives

\[
A_m\sim\frac{2^{k+1}}{\sqrt{\pi k}}
\sim\frac{2^{m/2+1}}{\sqrt{\pi m}}.
\]

The apparently different powers of two agree because \(m=2k+1\); the square-root conversion supplies the extra factor.

## 7. Correlation denominators and the majority projection amplitude

For a spanning tree of the cube, every even vertex subset is the odd-degree boundary of a subset of the tree edges. That subset has at most \(m-1\) edges. Repeated GKS applied to their spin products gives

\[
g(B)\ge\prod_{e\in E_B}\langle\sigma_{e^-}\sigma_{e^+}\rangle
=q(1)^{|E_B|}\ge q(1)^{m-1}.
\]

The equality uses translation and cubic symmetry. This supplies the upper denominator bound in (6.6); the lower bound follows from \(g(B)\le1\). The parity-toggle bound being estimated remains valid with overlapping translated supports, as checked separately in the preceding source audit and finite regression suite.

For the upper projection bound, conditional ferromagnetic measures given a remote spin are stochastically ordered. In a monotone coupling, the majority difference is at most the sum of coordinate differences. Spin-flip symmetry turns both conditional differences into twice the corresponding correlation. The factors of two cancel, giving

\[
0\le\langle\operatorname{Maj}_{B_R}\sigma_x\rangle
\le\sum_{z\in B_R}G(x-z).
\]

For each fixed block, dividing by \(G(x)\) and using the already proved fixed-translation ratio limit yields \(L(\operatorname{Maj}_{B_R})\le m\).

For the lower bound, condition instead on \(\sigma_z\), with \(z\in B_R\). The conditional Ising state remains ferromagnetic and satisfies FKG, so the conditional covariance of the two increasing observables majority and \(\sigma_x\) is nonnegative. Spin flip gives

\[
\mathbb E[\operatorname{Maj}_{B_R}\mid\sigma_z]
=\langle\operatorname{Maj}_{B_R}\sigma_z\rangle\sigma_z,
\qquad
\mathbb E[\sigma_x\mid\sigma_z]=G(x-z)\sigma_z.
\]

The covariance decomposition then gives (6.8) without an omitted factor. Also

\[
\sum_{z\in B_R}\langle\operatorname{Maj}_{B_R}\sigma_z\rangle
=\mathbb E|M_{B_R}|\ge1,
\]

because the block cardinality is odd. At least one summand is at least \(1/m\), and its far-field limit yields the claimed positive lower projection bound. Pairing gives \(\|M\|_4\le3^{1/4}\|M\|_2\); the same interpolation inequality used earlier implies
\(\mathbb E|M|\ge\sqrt{\operatorname{Var}M/3}\). Thus the stronger optional lower bound is also correct.

Since \(L\) is positive and lies between \(1/m\) and \(m\), division by it changes the coefficient constant by at most these polynomial factors. Equation (6.9) follows directly. Its exponential lower growth is a statement about the absolute Walsh-coefficient estimate, whose signs were deliberately discarded; it is not a lower bound for the physical moments of majority.

## 8. Effect on the original normalization problem

This batch establishes an actual-model obstruction to replacing macroscopic blocking by the fixed-local spin projection. It also supplies a sharp quantitative positive result for microscopic linear blocks and a valid qualitative extension to some growing nonlinear supports.

The results concern smoothing of a field at one observation scale. They do not compare the scalar normalizers at two observation scales, prove convergence of standardized field shapes, or remove a slowly varying factor from an otherwise regularly varying normalizer. No claim of fixed pure-power normalization, full-sequence non-Gaussian convergence, or conformal invariance is established by this note. The distinction is explicitly retained in its final section and is mathematically necessary.

The main productive restriction on subsequent work is concrete: a macroscopic renormalization map must retain the convolution or block transformation. A proof that replaces it by the identity using only a fixed-window IIC theorem would contradict the finite-scale estimate already proved here. For majority, any useful growing-support estimate must additionally improve on the current absolute-coefficient method or control a quantitatively specified regime in which its exponential cost can be absorbed.

## Integration record

The integration changed linked filenames, joined accidentally wrapped prose, and added cubic symmetry to the attribution at (6.5), as requested above. The mathematical claims and proofs are unchanged from the reviewed draft.
