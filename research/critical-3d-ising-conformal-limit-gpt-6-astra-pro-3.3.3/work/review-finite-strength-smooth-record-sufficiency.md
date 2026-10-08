# Complete nonauthor review of finite-strength smooth bulk sufficiency

Adopted in Ising 3.3.3, batch 48. Root read the entire 330-LF author and this entire 211-LF review. Current authored upstream LC/LP and disclosed earlier LG/EG roles, but did not participate in new SA before freeze. [Complete coordinating reconstruction](review-finite-strength-general-target-chain.md) and [original identities](../input/finite-strength-general-targets/frozen-manuscripts.json).

2026-10-08 UTC. Ising 3.3.3. Reviewer: current/mixing investigator. **Verdict: accepted as stated; no required mathematical correction.** I read the complete actual 330-LF SA manuscript and reconstructed SA1–SA37, including all-strength spatial approximation, common versions of countable Gaussian degradations, the finite-record nonlinear energy comparison, and the separate small-strength endpoint. The conclusion is conditional on Binder vanishing on the same SQ list. No such vanishing, original separating-plane CP17, or non-Gaussian amplitude is established by this composition.

## 1. Exact object, participation and reading

The frozen author is root-all-strength-density/finite-strength-smooth-record-sufficiency.md: 24,252 bytes / 330 LF, SHA256 844c49ed02e2f4c75a07384369934b7de3c1ca9b3e9deb8785f61672ef2d6f52, Git blob a16937d204c9515f413dbbbc1a4d4a6b4705e2f8. I checked these actual bytes, the adjacent spatial-sufficiency-frozen-v1.json and the complete spatial-sufficiency-source-identities.json. All twelve author-listed source identities matched the files actually present. No author or source file was edited.

I did not participate in the new SA proof before its freeze. I authored the upstream LC spatial and LP latent manuscripts, and the earlier SQ/GH and conditional Hermite inputs; their checks below are application checks, not new independent reviews of my own work. I independently reviewed BD, MG and LG. Before reading LG I had separately proposed the broad half-jump idea to the coordinator, without helping the LG author derive or edit that manuscript; the earlier LG review already discloses this. EG's sharpened one-sided replacement also includes my recorded contribution. These overlaps are retained here. The new spectral-polynomial, arbitrary-bounded-strength and uniform-target composition in SA received a nonauthor reconstruction.

Fresh complete source reads in this task were FA236, its native 158-LF review, CI197, and SA330. I reconstructed FA's square-root-density proof and its required strength ranges instead of accepting its review label. LG1–LG8 were freshly reread in full. The necessary fresh partial reads were LC's original lines 80–215, LP's original lines 60–237, published GLM lines 140–240, and the adopted CI review lines 1–140. Their earlier complete authoring or independent-review scopes remain separately recorded. The complete primary DSS proof, FO's complete matching proof, and the original SQ construction were not all newly reopened in this task. Their existing primary provenance and my earlier complete audits are retained; no new primary-paper audit is claimed.

Principal exact source identities:

| Object | Bytes / LF | SHA256 | Git blob |
|---|---:|---|---|
| FA author | 14699 / 236 | cd1209873732a08ec21f17ba10359bb700c78b55486c3f30efdd0eab59b5ccb0 | d9f04b8c72392b6bc082df7a6dbeb26843bff49b |
| Native FA review | 15671 / 158 | 1e75e0b50b91affe6660c92de5a4b4f3110554d6299de1d059debb4b130865ef | 9044064f3367811b91b50d64018e3cd388a4e875 |
| LP original | 19928 / 325 | e1d0ff43de0d91c1d6b687ff3d1313bcafbd779adac1ca98965ddad0490225c7 | 874ecce1306acf6325fd6580a2c6813066a99954 |
| LG original | 15570 / 204 | 7ee049a6dea344dad116782a6a3cde5c5a22c94a2a0b3c11375a21f1a2dbe897 | 117dbeb1d9a3fbfda9e0494fce79b6b6849b2d76 |
| LC original | 18144 / 296 | c76c8d34a36d2700fa7f63210432bae7cb02f9081b31205357e4dc147455b3aa | c1869fe4c12ea2f4df12fe9d55f34cb740ce2627 |
| CI original | 19416 / 197 | 292b5505e11a4fcda4d70c550dbc99d26aaf7a17bc2f647be4afe461682137c3 | 350308debd630a423c4ae5c3a00f879b7fe2d627 |
| Published GLM | 14786 / 248 | f61b9ceac750fe78fc0fae82010efebdfc5629c2ce5460e5cc8b55be4d601c38 | 711bf6e6c0d8a34be51cda78d0d000bd2599c0d1 |

The companion source-identities.json gives the full paths, actual checks and precise fresh/earlier reading scopes. Upstream reviews are provenance, not substitutes for the reconstructions below.

## 2. The FA input really extends TV, and only the stated metric

Let g=sqrt(nu), f its Hermite projection through degree m, and e²=||g−f||². Finite Fisher information gives e²≤I/[4(m+1)]. Orthogonality gives a=||f||²=<g,f>=1−e². Pairing f² with the finitely many actual Hermite moments of nu gives
\[
\left|\int(\nu-1)f^2\,d\gamma\right|
\le\Delta_{2m}\|f^2\|_2\le3^m a\Delta_{2m}.
\tag{RSA1}
\]
This finite pairing does not require nu in L². The hypercontractive factor is 3^m for f², not 3^(m/2). Therefore ||gf−1||²≤e²+3^m Delta, while nu−1=g(g−f)+(gf−1). The resulting TV bound is e+(1/2)3^(m/2)sqrt(Delta). The fourth root of the squared moment budget is correct.

For an arbitrary finite diagonal precision S the posterior remains a pair-ferromagnetic Ising law with real fields. The original arbitrary-field DSS covariance bound and the binary filtering martingale give P_i≤sum_j s_j G_ij². Exact subtraction of the deterministic linear prediction of sqrt(S)sigma gives
\[
J(p\Vert Q)=\sum_i s_i(P_i-q_i)
\le\operatorname{Tr}\big[A^3(I+A)^{-1}\big]\le\operatorname{Tr}A^3.
\tag{RSA2}
\]
Whitening costs at most 1+||A||. None of these steps requires ||A||<1. The later MG tilt and inverse-moment estimates do require their separate range; SA never imports them at arbitrary M.

The same-SQ triangle estimate is homogeneous: Tr A³≤C alpha³ for every alpha, and ||A||≤alpha. The BD/FO unrooted fixed-order cumulant bound similarly retains its explicit alpha^(2r), without a small-alpha hypothesis in its proof. In matched coordinates H=(I+A)^(-1/2), ||H||≤1, the second cumulant cancels exactly. Fixed Hermite coefficients contain only even blocks of size at least four. At degrees at most 2m, their squared budget is C_(m,M) alpha^4 delta^(1/(m+1)) for alpha≤M. Covariance order r=1 is not included in that cumulant interpolation.

Combining these facts gives FA20. Full countable TV is the increasing limit of finite-coordinate TVs by bounded cylinder approximation under (p+Q)/2. Thus FA22 gives uniform TV on every fixed bounded positive-strength interval, uniformly down to zero. The argument does not infer large-strength inverse moments, chi-square convergence or vanishing relative entropy from TV. This is exactly the input used in SA22.

## 3. Original records and covariance matching

For s>0 and pi=s/(1+s),
\[
E\!\left[\frac{1+s}{\sqrt s}B\sigma\mid\sigma\right]=\sqrt s\,\sigma,
\qquad
\operatorname{Var}\!\left[\frac{1+s}{\sqrt s}B\sigma\mid\sigma\right]=1.
\tag{RSA3}
\]
Distinct centered noises are conditionally independent. Therefore the complete erasure and Gaussian records have covariance I+A and the same target cross-covariance B. The exact 1+s factor is necessary; it is present. Every s_i is positive at fixed R and alpha>0, so zero versus nonzero coordinates retain the flags and observed signs without ambiguity.

All signed target variances are bounded using their positive envelope: E|T_R|²≤B0. The cross-covariance inequality for each target is B^a(B^a)^T≤E|T^a|² A. Congruence or the rank-one operator norm, not a trace over sites, gives ||B^a||²≤alpha E|T^a|². In particular B has square-summable columns and
\[
\operatorname{Tr}\big[B^T(I+A)^{-1}B\big]\le\alpha B_0.
\tag{RSA4}
\]
This justifies every complete linear series in the manuscript as an L² limit. A sample of the countable Gaussian record is not presumed to belong to ell².

The Schur complement H^lat=K−B^T C^(-1)B is nonnegative: it is the residual covariance after projecting the actual finite target vector onto the closed complete linear record space. This remains valid if it is singular.

## 4. Arbitrary finite strength: the new spectral approximation

The LC operator T is positive self-adjoint on L²(mu), with spectrum in [0,1]. Its positivity here is quadratic-form positivity, supplied by the actual covariance; its kernel is also entrywise nonnegative, which separately supplies the ell-infinity contraction. These two uses are not confused.

With q=alpha/(2+alpha),
\[
\frac1{1+\alpha t}=\frac{1-q}{1+q(2t-1)},\qquad 0\le t\le1.
\tag{RSA5}
\]
Since |2t−1|≤1, truncating the geometric series after N has uniform error at most q^(N+1)≤q_M^(N+1), where q_M<1 for fixed finite M. Spectral calculus gives SA14 with ||T phi||₂≤||phi||∞. No convergence of a geometric series in the ell-infinity norm of 2T−I is needed or claimed.

For each fixed N, expansion of (2T−I)^n produces a finite polynomial in T. Its coefficients have a uniform bound for 0≤alpha≤M; they may grow rapidly with N. The original translation estimate and the positive contraction give
\[
\|T^n\varphi_R\|_\infty\le\|\varphi\|_\infty,\qquad
\operatorname{Lip}_R(T^n\varphi_R)
\le\operatorname{Lip}(\varphi)+Cn\|\varphi\|_\infty.
\tag{RSA6}
\]
The resulting fixed-degree polynomial family is uniformly bounded and Lipschitz on the physical scale. The exact resolvent itself is not asserted uniformly bounded on ell-infinity at large alpha.

Multilinear cell interpolation preserves uniform bounds up to the fixed dimension constant. A smooth partition on a fixed compact cube approximates the interpolated functions uniformly there. Outside the cube, the uniform Gaussian mu tails control the squared error. Choose N first, then the cube and partition. Enumerate these finite smooth families at successive accuracies for the finitely many profiles. This constructs the fixed countable family required by SA, independent of R, alpha and the BL target. It can depend on the fixed M and declared profile list, as the theorem permits. Removing continuum linear dependencies preserves all the needed finite spans.

This is actual spatial compactness of the coefficient family. It is not an inference from bounded covariance norms or weak convergence of a varying covariance kernel.

## 5. Regression normalization and finite noisy scores

Direct substitution gives the coefficient identity
\[
C^{-1}B^a
=\sqrt\alpha\,c_R\,U(I+\alpha T)^{-1}T\varphi_R,
\qquad (Uh)_i=\sqrt{\mu_i}h_i,\quad c_R^2=W\lambda/V.
\tag{RSA7}
\]
The normalization uses the same V, lambda and Gaussian source as the record. Since C≤(1+M)I, an L²(mu) coefficient error produces at most (1+M) times that error as the squared norm of its record statistic. Projection onto the finite linear span can only improve the constructed trial. This gives SA18 with an error e_J tending to zero, uniformly in R and alpha≤M. Covariance matching makes that numerical bound identical in the erasure experiment.

At fixed J the smooth noise Gram matrix converges by a Gaussian-weighted Riemann sum to the positive definite continuum Gram matrix. Deleting dependencies makes its least eigenvalue at least c_J>0 eventually. This is only a fixed-J bound. By RSA4 the finite predictor's coefficient matrix D_J obeys ||D_J||_HS²≤alpha B0/c_J.

Adjoining independent epsilon eta does not change the full target posterior. Evaluating D_J on Z+epsilon eta costs epsilon²||D_J||² in squared prediction error; its cross term with the original error is zero by independence. The optimal noisy linear predictor is no worse. This proves SA21, including both its factor alpha and its limit order. It holds for either complete record law.

## 6. One common measurable degradation without large-strength equivalence

Fix 0<a≤alpha≤M. The strong channel has strength 4alpha. Let D=S_alpha^(-1/2)[v^1,...,v^d]/sqrt(V). The exact Gaussian envelope gives
\[
\|D\|_{\rm HS}^2
=\frac{\lambda}{\alpha V}\sum_{i,a}\frac{(v_i^a)^2}{w_i}
\le\frac{B_0}{c_0\alpha}.
\tag{RSA8}
\]
Choose one theta>0 with theta²B0/(c0 a)≤3. Then the map Lh=(h/2,theta D^T h/2) has L*L≤I. Hence I−LL* is a positive covariance operator, defining a consistent centered Gaussian output family independent of the input.

Every additional row of L is square summable. Finite partial linear sums are Cauchy in L² under the actual strong record law and under its matched Gaussian law, because both have the same bounded covariance I+4A. They are therefore Cauchy in L²((p+Q)/2). For the finite number of extra rows, choose a common almost surely convergent subsequence and define a value on its null complement. This yields one measurable map usable under both laws, with no assumption of mutual absolute continuity. The same construction applies to the finite vector of complete regression means.

Under the actual spins, the strong channel plus covariance-complement noise has mean (sqrt(S_alpha)sigma,theta T) and conditional noise covariance exactly I. Its Gaussian noises are thus independent across these output coordinates and independent of the spins. It is exactly (Y_alpha,theta T+Z0). In particular the construction is not a DSS argument after adding a nonlocal rank-one spin precision.

Under the matched strong Gaussian law, the resulting joint covariance is [[C,theta B],[theta B^T,I+theta²K]]. It admits the Gaussian latent representation with conditional law N(m(Y),H^lat). Data processing bounds both the joint and the weak marginal TV differences by tau_R from SA22. All these statements use the same original coordinate spaces, even though their covariances vary with R and alpha.

## 7. Uniform BL posterior comparison and Gaussian sufficiency

For a fixed frequency t, the function exp(|t|²/(2theta²)) exp(it·U/theta) is bounded and deconvolves the independent target noise exactly. Comparing its complex-weighted marginal measures on Y gives
\[
E_p|E_p[e^{itT}\mid Y]
 -e^{it\cdot m(Y)-t^T H^{\rm lat}t/2}|^2
\le4\big(e^{|t|^2/(2\theta^2)}+1\big)\tau_R.
\tag{RSA9}
\]
The extra weak-marginal term is essential and is included in the +1. Both conditional characteristic functions have magnitude at most one; this is the step converting the L¹ bound to L².

For the whole unit BL class, cutoff on a fixed large box and product Fejer averaging give globally bounded trigonometric polynomials with a common finite frequency set and bounded coefficients. The cutoff error is controlled by B0/L² for the actual latent law. The reference Gaussian latent has the same second moment under Q; its conditional tail, evaluated under p, costs at most the additional marginal TV error. Consequently the squared posterior BL distance is at most C(e²+B0/L²)+C_(L,e,theta) tau_R. Here theta is fixed uniformly on [a,M]. Taking the scale limit before increasing the frequency set proves SA23 uniformly on that interval. No deconvolution estimate at arbitrarily large frequencies is used.

For each F in BL1, the convolution Phi_F(x)=E F(x+(H^lat)^(1/2)N) stays bounded by one and one-Lipschitz. Its evaluation at the finite noisy linear approximation is an admissible trial. The squared error to the true full conditional mean is at most twice the preceding squared BL error plus twice the linear mean approximation error. Orthogonal projection onto the noised-record sigma-field then gives SA24. Retaining the same full latent covariance H^lat is correct; replacing it by a different finite conditional covariance would be an unjustified change, and is not done.

## 8. General-target channel comparison at all bounded strengths

For F in BL1 the deterministic spin Lipschitz envelope is b_i=V^(-1/2)(sum_a(v_i^a)²)^(1/2). It obeys b_i≤sqrt(B0)w_i/sqrt(V), so V_b≤B0 by entrywise nonnegative original covariance.

Under any common fields and signed pins, the ordered coupling used in LG and the original normalized DSS half-jump give |a_i(F)|≤sum_x b_xG_xi. There is no monotonicity requirement on F. At each binary site channel the energy gain is a_i² times the spin gain. For a Gaussian channel that gain M satisfies M≤s(1−m²); for an erasure it is pi(1−m²). The two one-site replacement directions and the hybrid background bound use only pi≤1/2, not a bound on the macroscopic operator norm.

For fixed M, lambda→infinity on SQ, so every site has s_i≤M/lambda≤1 eventually, uniformly over 0<alpha≤M. Thus the finite LG theorem applies on this tail. GLM9–10, freshly checked, use only pi≤s and homogeneous factors of alpha:
\[
\max(\pi_*,\beta_*)\le
C\alpha\min(R/\lambda,\lambda(1+\log R)/W)
\le C\alpha\sqrt{1+\log R}/R.
\tag{RSA10}
\]
Together with ||sqrt(Pi)Gsqrt(Pi)||≤alpha and the rank-one envelope bound, this proves SA27. Its right side is uniform in F, and the common prior mean squared cancels for the uncentered energies. No Binder hypothesis is involved in this part. The finite-to-infinite passage is exactly LG's original law passage; no clipping or altered mask is introduced.

## 9. The independent small-strength endpoint

The direct reveal estimate is even simpler than replacing two experiments. For every hybrid or partially revealed background the envelope half-jump remains bounded by A_i^b. An erasure contributes at most pi_i(A_i^b)² and a Gaussian contributes at most s_i(A_i^b)². Centered target increments are orthogonal in the reveal filtration, including for a target with nonzero original mean.

On a finite observation window, covariance Cauchy–Schwarz for Z_b gives A^b(A^b)^T≤V_b G. After congruence by sqrt(S), the left side is rank one, hence
\[
\sum_i s_i(A_i^b)^2
\le \|\sqrt S G\sqrt S\|V_b\le\alpha B_0.
\tag{RSA11}
\]
The same bound applies to the erasure sum because pi≤s. It passes through outer volume, summable source cutoff and increasing observation windows. This proves SA28 for every fixed R and alpha, without a small site precision, Binder vanishing or a latent Gaussian comparison.

The finite noised-record energy is at least the common mean squared. Its complete-to-finite loss is therefore bounded by alpha B0, independently of J and epsilon. This is the correct tool at alpha tending to zero; no constant from RSA9 is required uniformly there.

## 10. Exact stable finite-record comparison on a positive compact interval

The Gaussian decomposition is Z^G=sqrt(alpha) S_R+N_R, where S_R^j=sum_i w_i h_j(i/R)sigma_i/sqrt(W lambda) and N_R has the deterministic noise Gram covariance. All coordinates of (T_R,S_R) have uniformly bounded second moments, even if the bounded Lipschitz profiles phi_a are not compactly supported. The Gaussian envelope gives the needed tightness directly.

For erasures the centered noise summand is
\[
\sqrt{\frac{\lambda}{\alpha W}}h(i/R)
\big[(1+s_i)B_i-s_i\big]\sigma_i.
\tag{RSA12}
\]
Its conditional mean is zero. Its conditional variance sum is exactly sum_i mu_i h(i/R)², because Var((1+s)B−s)=s and sigma_i²=1. In particular it is not only asymptotically the desired variance.

For alpha in [a,M], each summand is bounded by C_h sqrt(lambda/(aW)) max(1,M/lambda), which tends to zero using lambda≤CR² and W comparable to R³. For each fixed linear combination of the finite tests, the sum of third-order characteristic-function errors is at most a constant times that maximum jump times the variance sum. The logarithm error is bounded by the maximum single variance times the total variance. Both bounds vanish uniformly in the spins and alpha in [a,M].

This proves conditional characteristic-function convergence to deterministic Gaussian noise, uniformly enough to multiply by any bounded function of the spin vector before averaging. Given any sequence alpha_R in [a,M], extract alpha_R→alpha_* and a joint weak limit of (T_R,S_R). Both finite experiments then converge to the same (T,sqrt(alpha_*)S+N), with N independent of (T,S). No Gaussianity or unique limit of the spin vector is used. The fixed strength lower bound a is needed in this CLT; the proof does not claim it for arbitrary vanishing-alpha schedules.

## 11. Finite-noise posterior continuity and the whole BL class

At fixed epsilon>0, integrate the epsilon-Gaussian observation kernel against the joint law of (T,Z). The observed density and its bounded F-weighted numerator converge pointwise under joint weak convergence; bounded kernel derivatives make this convergence uniform on compact observation sets. The limiting density is continuous and strictly positive there. The squared numerator divided by the denominator therefore converges on each compact.

The same integrand is bounded by ||F||∞² times the observed density. Tightness of the noised observations handles the complement of the compact without a global denominator lower bound or inverse-density estimate. This proves posterior-energy continuity for each fixed bounded continuous F in the two experiments.

To cover a varying F in BL1, the restricted class on {|t|≤L} has a finite sup-norm e-net chosen from BL1 itself. For each approximant,
\[
E|F(T_R)-F_\ell(T_R)|^2
\le e^2+4B_0/L^2.
\tag{RSA13}
\]
For any observation sigma-field and unit-bounded F,H, the energy difference is at most 2||F(T_R)−H(T_R)||₂. This is Cauchy–Schwarz applied to the difference and sum of the conditional means; their norms are at most one. Applying the estimate in both experiments gives precisely the factor 4 in SA35's subsequent use.

The finitely many net tests converge after every extracted sequence above. Letting L grow and e decrease proves SA29 uniformly in F. If uniformity in alpha failed, a contradicting alpha_R sequence would have the same extraction. Thus compact-alpha uniformity is justified, rather than inferred merely from pointwise convergence. This argument proves a difference of finite-record energies, not TV equivalence of the discrete and continuous record experiments.

## 12. Exact composition, limits and accepted scope

SA36 is an exact three-term identity between four numerical energies of their declared experiments. It needs no coupling of the two complete posterior random variables. The first term tends to zero uniformly by SA27; at fixed J and epsilon the last tends to zero by SA29. The middle is bounded by SA24 under the stated Binder-vanishing SQ hypothesis. This gives SA37 for each a>0, with the very same test family constructed independently of a.

The order is R first, epsilon down to zero at fixed J, then J to infinity. On (0,a), RSA11 bounds the loss by aB0 for every R,J,epsilon. Splitting the strength supremum, taking the stated limits, and finally sending a down to zero proves SA8 uniformly over the entire interval (0,M]. The nonnegative losses are compatible with the limits: adding tests increases information, and a smaller Gaussian noise level is a Markov refinement, so the corresponding optimal energies increase. All constants depending on M,J or the spectral degree are fixed at the places required by this argument.

At fixed width, the source and full-record limits retain their original orders. Fixed smooth records are finite lattice sums. General target sources have a deterministic summable Gaussian envelope; their Lipschitz images converge uniformly after source cutoff. Full conditional means converge by increasing-sigma-field L² martingales. The spatial spectral approximation is performed in the one prescribed infinite state and fixes its polynomial degree before spatial approximation. No scale-degree interchange, new power-law assumption, or alternative record selector is introduced.

The accepted theorem is full bulk smooth-record sufficiency for every unit bounded Lipschitz function of the fixed finite profile vector, uniformly over every fixed bounded strength interval, conditional on delta_R→0 along the original SQ list. It is not divided by alpha³ and does not cover strengths tending to infinity. It neither makes these coordinates measurable in a retained separating boundary nor controls complete-boundary-to-sparse loss. It supplies no latent TV, erasure/Gaussian experiment equivalence, positive Binder lower bound, unique fixed-power field limit, or conformal covariance. Those restrictions in the author manuscript are accurate.

No numerical check was needed. The proof and all exact source checks above support acceptance; the author remains at its original frozen identity.
