# Independent review: positive-probe packing, tangent tails, and Gaussian diagnostics

Reviewer: pure-power agent, 2026-10-06.
Reviewed the frozen Gaussian-dilation/positive-tail note with SHA256
cb76c968ab15eeeb0a479a067dce1f1c94256cd1168baf3206050f6e3e4906b7.
The main text was read only. This review preserves the all-scale constant check and the probabilistic limit arguments separately from the author's proof.

## Verdict and scope

The native packing theorem and its two-sided scalar-tangent tail consequence pass. In particular, the ratio \(V_{i,N}/V_{f,N}\ge c_fm^{-5/3}\) is valid uniformly for all integers \(m\ge1\) and all real \(N\ge C_fm^{1/3}\). The remainder event, its infinite-support passage, and the closed-set Portmanteau direction are correct. The binary-endpoint gap and the small-Gaussian-width sign calculation also pass.

None of these facts proves a positive lower bound on the fourth deficit, a finite limiting first Lee–Yang zero, pure-power normalization, or a unique spin tangent. The Gaussian law satisfies both the tail lower bound and the moment-generating-function bounds.

## 1. Primary sliding estimate and its all-ratio quantifier

I opened the primary [Aizenman–Duminil-Copin paper, arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4#S5.Thmtheorem6) and checked Theorem 5.6, equations (5.23)–(5.24). It concerns nearest-neighbor ferromagnetic models in \(d>2\), every \(\beta\le\beta_c\), and every \(L\ge\ell\ge1\):

\[
\frac{\chi_L}{L^2}\le\frac{C(d)}{\beta}\frac{\chi_\ell}{\ell^2}.
\]

At the fixed \(\beta_c>0\), this is exactly the constant-uniform input required here. It is not a four-dimensional Gaussian theorem and has no regular-scale restriction. The critical extension is included explicitly in its proof through continuity.

The source's intermediate displayed Fourier scaling contains a normalization typo already documented in the independently retained source review. Keeping the Gaussian error integral as \(O(\ell^{-d}/\beta)\), and using \(\widetilde\chi_s\asymp s^d I_s\), gives

\[
I_L\le C(\ell/L)^{d-2}(I_\ell+C\ell^{-d}/\beta),
\quad\text{hence}\quad
\widetilde\chi_L
\le C(L/\ell)^2(\widetilde\chi_\ell+C/\beta).
\]

The Ising lower bound \(\widetilde\chi_\ell\ge1\) absorbs the additive term. This supplies the stated scale comparison; the malformed intermediate display is not used. The earlier pinned-TeX audit is preserved in the source agent's fourth-moment variance review, Section 1.

MMS gives \(G(z)\le q(|z|_\infty)\), with \(q(r)=G(re_1)\). Summing \(G(y)\ge q(r)\) over a cube of radius at most \(r/3\) gives \(q(r)\le C\chi_r/r^3\). Thus both inequalities in the main note's (2.4) have the required direction.

Crucially, the comparison between \(N\) and \(cM\) is one application of this all-ratio theorem. It is not an iteration with an extra constant at each scale. Therefore no factor depending exponentially on \(\log(N/M)\), and hence no additional power of \(m\), appears.

## 2. The Schwartz upper variance and block lower variance

For every fixed Schwartz \(f\), a common seminorm bounds

\[
\sum_x|f(x/N)f((x+z)/N)|
\le C_{f,s}N^3(1+|z|/N)^{-s}.
\]

The contribution from \(|z|\le N\) is at most \(C_fN^3\chi_{\lfloor N\rfloor}\). On the \(j\)-th exterior dyadic shell, sliding infrared gives a susceptibility multiplier at most \(C2^{2j}\), while the convolution envelope contributes \(2^{-sj}\). Taking \(s>2\) makes the sum converge. Integer parts change these bounds by a fixed factor for \(N\ge2\). This proves the stated upper bound for arbitrary noncompact Schwartz probes.

For the fixed positive bump \(\eta\), the plateau lower bound follows by selecting starting sites and displacements in nested cubes inside the plateau. Each allowed displacement has at least \(cM^3\) starting sites, so

\[
V_\eta(M)\ge cM^3\chi_{\lfloor cM\rfloor}
\]

once \(M\) exceeds a fixed constant. This lower bound is invariant under the exact integer translations used in every packed block.

Combining the two bounds with a single application of sliding infrared gives

\[
\frac{V_{i,N}}{V_{f,N}}
\ge c_f\frac{M^3}{N^3}
\frac{\chi_{\lfloor cM\rfloor}}{\chi_{\lfloor N\rfloor}}
\ge c_f(M/N)^5.
\]

The factor \(a_f^2\), where \(a_f\) is the positive lower bound of \(f\) on its selected cube, is part of the fixed constant. No lower bound on \(f\) outside that cube is needed.

## 3. Packing and the single threshold \(N\ge C_fm^{1/3}\)

For \(k=\lceil m^{1/3}\rceil\), the selected centers have mutual distance at least \(2\ell/k=8\rho_m\) and boundary distance at least \(\ell/k=4\rho_m\), where \(\rho_m=\ell/(4k)\). Integer-coordinate rounding has physical Euclidean error at most \(\sqrt3/(2N)\). Thus a fixed lower bound on \(M=\rho_mN\) suffices to make that error at most \(\rho_m/4\).

The rounded radius-\(\rho_m\) supports are then disjoint and remain inside the positive cube. Each active coefficient is at most \(a_f\), so subtracting the packed bump coefficients from \(f(x/N)\) leaves a nonnegative coefficient at every lattice site. This is an exact coefficient decomposition.

All remaining restrictions also require only \(M\ge M_0\), with one fixed \(M_0\): the plateau count, \(\lfloor cM\rfloor\asymp M\), and applicability of the integer-radius comparison. Since \(k\le2m^{1/3}\),

\[
M\ge\frac{\ell N}{8m^{1/3}}.
\]

One constant \(C_f\ge8M_0/\ell\), enlarged to cover the fixed \(N\ge2\) threshold, therefore suffices for every requirement. Finally,

\[
(M/N)^5=\rho_m^5\ge(\ell/8)^5m^{-5/3}.
\]

This verifies the uniformity in both \(m\) and real \(N\) claimed in the theorem.

## 4. Positive events and passage to scalar tangents

The four-point pairing estimate gives \(\mathbb EA_i^4\le3V_i^2\). Paley–Zygmund applied to \(A_i^2\), followed by spin-flip symmetry, gives

\[
\mathbb P(A_i\ge\sqrt{V_i/2})\ge1/24.
\]

The nonnegative-coefficient remainder \(C_N\) is increasing and spin-flip odd, so \(\mathbb P(C_N\ge0)\ge1/2\). Each of the \(m+1\) threshold events is increasing. FKG gives joint probability at least \(\tfrac12\,24^{-m}\); independence of the blocks is neither true nor required.

For an infinite Schwartz remainder, finite truncations converge uniformly as random variables. Use increasing continuous approximations of the threshold indicators before truncation, then decrease those approximations to the closed threshold events. Bounded convergence preserves the inequality even when a threshold has an atom. This validates the written infinite-support passage.

On the joint event,

\[
\frac{S_{f,N}}{\sqrt{V_{f,N}}}
\ge\sum_{i=1}^m\sqrt{\frac{V_{i,N}}{2V_{f,N}}}
\ge c_fm^{1/6}.
\]

For every fixed \(m\), the scale threshold is eventually satisfied along any subsequence. The set \([c_fm^{1/6},\infty)\) is closed, so

\[
\mathbb P(Y_f\ge c_fm^{1/6})
\ge\limsup_j\mathbb P(Y_{f,N_j}\ge c_fm^{1/6}).
\]

The direction is correct for retaining a lower bound. Taking \(m=\max\{1,\lceil(x/c_f)^6\rceil\}\) gives the uniform \(\exp[-C_f(1+x^6)]\) lower tail. Spin flip gives the negative tail. No limiting density or continuity of the distribution function is used.

Uniform higher moments under own-variance normalization preserve variance one and permit moment passage. The positive-probe variance comparison also connects these scalar tangents to every full-field tangent: the variance of its \(f\)-evaluation is bounded away from zero, so its standardized evaluation has the scalar law just described.

Optimizing \(|t|x-C_f(1+x^6)\) yields the \(6/5\) cumulant-generating growth. The independent multinomial calculation has coefficient \((2m)!/(2!)^m\), and GKS2 applies repeatedly to the nonnegative-coefficient polynomials \(A_i^2\). Its resulting \(m^{1/6}\) moment lower bound is also correct.

## 5. The fourth-moment endpoint gap and local Gaussian calculation

For positive linear sums \(S=A+B+C\), the polynomial \(S^2-2AB\) has nonnegative spin-monomial coefficients. GKS2 and Cauchy–Schwarz consequently give

\[
\operatorname{Var}(S^2)\ge4\operatorname{Var}(AB)
\ge4(\operatorname{Var}A\operatorname{Var}B-\operatorname{Cov}(A,B)^2).
\]

The separated two-bump construction has an exact positive remainder and normalized cross covariance at most \(1/2\), by the previously audited \(C/R\) estimate. Its fixed-scale variance comparison proves the strict gap from the binary endpoint. This controls the opposite endpoint from the non-Gaussian anchor needed for reconstruction: it gives no lower bound on \(3-\mathbb EY^4\).

In the Gaussian small-width expansion, the \(q^2\) second-shell contribution cancels after variance normalization. The remaining coefficient is \(D=\mathbb E(A-a\sigma_0)^2\). Conditioning on the even sublattice gives \(D\ge6\operatorname{sech}^2(6\beta_c)>0\). The derivative \(\partial_{\log N}q=q/N^2\) yields the stated strictly negative initial derivative. The analytic remainder is controlled for small \(q\). This calculation concerns \(N\downarrow0\), not the large-scale sign.

## 6. Endpoint-order diagnostics

The repeated-label kernels give
\(K_4(0,0,x,x)=2G(x)^2\) and \(K_4(0,0,0,2x)=2G(2x)\), with the displayed relative spreads. The strict axial logarithmic lower growth and the infrared upper bound imply the stated divergent ratio. The different coincidence patterns are correctly retained as a limitation.

The two-site endpoint table counts all six arrangements with two endpoints at each site. Their unconditioned weight is \((2+4g^2)q^2\), whereas inserting the meeting event gives \(6g^2q^2\). The unchanged extreme numerators therefore acquire larger probabilities after conditioning, ruling out either direction of stochastic dominance for this restricted endpoint law. The main text correctly declines to infer a sign for the full Gaussian-averaged response from that conditional counterexample.

## 7. Further Lee–Yang consequence and limits

The new moment-generating lower bound does imply a quantitative restriction on the limiting Lee–Yang mass tail. The root agent proposed the stronger form

\[
g+\sum_{j>J}p_j\ge c_fJ^{-2/3}.
\]

I independently checked it and preserve its full proof, derivative justification, sharpness example, and limitations in the separate positive-tail/Lee–Yang appendix. The bound constrains the distribution of variance mass among high-index zeros and the Gaussian factor. It does not control low-root movement across lattice scales or the scalar amplitude.
