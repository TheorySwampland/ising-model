# A finite cluster representation for the actual joint scale law

Date: 2026-10-08 UTC. Unit: Ising 3.3.8. Status: rigorous finite-scale deductions for the prescribed critical state; no full-sequence spin-field convergence or pure-power amplitude is proved.

## 1. Result and increment over the existing FK argument

All scales in this note are observations of the same infinite-volume, zero-field, nearest-neighbor critical free Ising state on \(\mathbb Z^3\). The main result is a quantitative approximation of the *joint* field at \(N\) and \(2N\), retaining their actual FK dependence.

For any fixed finite list of probes, condition on the FK bonds and sort the cluster-weight vectors by Euclidean norm. Keep the first \(J\) signed clusters, and replace the remaining independent cluster signs by a Gaussian vector whose covariance is their full random conditional covariance. This gives an error at most \(C_H/(J+1)\) for every fixed bounded \(C^4\) observable, every fixed characteristic function, and every fixed mixed moment. In particular, the Gaussian replacement preserves the cross-scale covariance block; it is not a separate approximation of the two marginal laws.

A separate native estimate deletes clusters of diameter at most \(r\), with squared \(L^2\) error at most
\[
 C\,\frac{\chi_r}{\chi_N},\qquad
 \chi_N=\sum_{\|z\|_\infty\le N}G(z).
 \tag{BC1}
\]
Using the already proved critical bound \(\chi_N\ge cN^{4/3}\), the deterministic cutoff
\[
 r_j=\left\lfloor\frac{(2^j)^{2/3}}{(1+j)^p}\right\rfloor,\qquad p>\tfrac12,
 \tag{BC2}
\]
has summable smooth-observable and fixed-moment errors along the dyadic scale sequence. Summability of the stronger same-sample \(L^2\) norms holds when \(p>1\). An adaptive cutoff proportional to \(\sqrt{\chi_{2^j}}/(1+j)^p\) gives the same bounds and can be larger. Combining this deletion with \(J_j=\lceil(1+j)^{1+\varepsilon}\rceil\) leaves only a power of \(\log N\) explicit cluster vectors plus one finite covariance matrix, with summable approximation error for every fixed smooth observable and every fixed mixed moment.

These are controlled approximations, not a proof that the retained random data converge. They show precisely which part of the FK geometry still needs an interscale estimate. The deleted short clusters make only a summable correction to the scalar normalizer cocycle.

The elementary FK coloring and fourth-moment balance are prior input, not new claims. At frozen main \(27f594bc58edea146ca5e5fe31786d3809807ef5\), the equal-standing unit's [FK fourth-defect note](https://github.com/TheorySwampland/ising-model/blob/27f594bc58edea146ca5e5fe31786d3809807ef5/research/critical-3d-ising-conformal-limit/work/fk-fourth-defect.md), [conditional-white note](https://github.com/TheorySwampland/ising-model/blob/27f594bc58edea146ca5e5fe31786d3809807ef5/research/critical-3d-ising-conformal-limit/work/fk-conditional-white-noise.md), [contact-splitting note](https://github.com/TheorySwampland/ising-model/blob/27f594bc58edea146ca5e5fe31786d3809807ef5/research/critical-3d-ising-conformal-limit/work/fk-contact-splitting.md), and [Gaussian-dust note](https://github.com/TheorySwampland/ising-model/blob/27f594bc58edea146ca5e5fe31786d3809807ef5/research/critical-3d-ising-conformal-limit/work/fk-gaussian-dust.md) already retain the conditional sign representation, conditional Jensen bounds, the fourth balance, and diameter-marked covariance formulas. The specific increment here is the uniform finite-\(J\) replacement estimate for joint scales, including all fixed moments, together with a summable ultraviolet deletion and normalizer comparison. No literature-wide priority claim is made.

## 2. Exact state, normalization, and moment bound

Throughout this note \(N\) and \(L\) are positive integers. The theorem concerns integer and dyadic observation sizes; it does not assert the full real-mesh limit required in the target. Write
\[
 Q_N=\{0,\ldots,N-1\}^3,\quad
 S_N=\sum_{x\in Q_N}\sigma_x,\quad
 \Gamma_N^2=\mathbb ES_N^2,\quad
 X_N(f)=\Gamma_N^{-1}\sum_x f(x/N)\sigma_x.
 \tag{BC3}
\]
The sharp block normalizer is used only as a convenient deterministic reference. It does not replace the fixed pure power required in the original problem.

The free Edwards–Sokal representation has parameter \(1-e^{-2\beta_c}\). At criticality all FK clusters are finite almost surely, and conditional on the bond configuration \(\omega\), their colors \(\epsilon_C\) are independent symmetric signs. The spin marginal is exactly the state in the problem. The finite-graph identity follows by summing
\[
 \prod_{xy}
 \bigl[(1-p)\mathbf1_{\{\omega_{xy}=0\}}
       +p\mathbf1_{\{\omega_{xy}=1\}}\mathbf1_{\{\sigma_x=\sigma_y\}}\bigr],
 \qquad p=1-e^{-2\beta_c}.
\]
Summing bonds produces the Ising factor, up to a spin-independent constant; summing spins produces the FK factor \(2^{k(\omega)}\). The critical infinite-volume passage uses absence of an infinite FK cluster. The latter, the free-state prescription and \(G(x-y)=\phi(x\leftrightarrow y)\) are recorded in [Panis, arXiv:2406.15243v2, §1.1, (1.1)–(1.5)](https://arxiv.org/html/2406.15243v2#S1.SS1). No IIC asymptotic or high-dimensional susceptibility theorem is used below.

Translation invariance gives the exact overlap formula
\[
 \Gamma_N^2
 =\sum_zG(z)\prod_{i=1}^3(N-|z_i|)_+.
 \tag{BC4}
\]
Keeping \(\|z\|_\infty\le N\) at scale \(2N\) gives
\(\Gamma_{2N}^2\ge N^3\chi_N\). Tiling \(Q_{2N}\) by eight translates of \(Q_N\) and using the \(L^2\) triangle inequality gives \(\Gamma_{2N}\le8\Gamma_N\). Consequently
\[
 \frac1{64}N^3\chi_N\le\Gamma_N^2\le N^3\chi_N.
 \tag{BC5}
\]
This is the same exact block comparison used in the audited peer [scale-orbit note, §1](https://github.com/TheorySwampland/ising-model/blob/27f594bc58edea146ca5e5fe31786d3809807ef5/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/scale-orbit.md); the proof is included to fix constants and normalization.

For a real Schwartz function, set
\[
 P(f)=\sum_{z\in\mathbb Z^3}
       \sup_{u\in z+[0,1)^3}|f(u)|<\infty.
\]
Partitioning the lattice into translates of \(Q_N\), positivity of \(G\) and the \(L^2\) triangle inequality imply
\[
 \operatorname{Var}X_N(|f|)\le P(f)^2.
\]
The Ising pairing bound, applied first to finite nonnegative coefficient sums and then by absolute convergence, therefore gives
\[
 \mathbb E|X_N(f)|^{2k}
 \le(2k-1)!!\,P(f)^{2k}\qquad(k\ge1).
 \tag{BC6}
\]
For a signed probe this argument uses the variance of its absolute envelope. It does not assume the signed scalar fourth cumulant is nonpositive.

Fix real Schwartz probes \(f_1,\ldots,f_m,g_1,\ldots,g_m\), and consider the actual vector
\[
 Z_N=
 \bigl(X_N(f_1),\ldots,X_N(f_m),
       X_{2N}(g_1),\ldots,X_{2N}(g_m)\bigr)\in\mathbb R^{d},
 \qquad d=2m.
 \tag{BC7}
\]
For each FK cluster define
\[
 v_{C,N}=
 \left(
   \frac{\sum_{x\in C}f_i(x/N)}{\Gamma_N}\ ;\
   \frac{\sum_{x\in C}g_i(x/(2N))}{\Gamma_{2N}}
 \right)_{i=1}^{m}.
 \tag{BC8}
\]
Then, on the single Edwards–Sokal probability space,
\[
 Z_N=\sum_C\epsilon_Cv_{C,N},\quad
 \mathcal Q_N=\sum_Cv_{C,N}v_{C,N}^{\mathsf T},\quad
 Q_N^\mathrm{FK}=\operatorname{tr}\mathcal Q_N
               =\sum_C\|v_{C,N}\|^2.
 \tag{BC9}
\]
In (BC9), \(Q_N^\mathrm{FK}\) is a random scalar, distinct from the spatial block \(Q_N\). Conditional Jensen and (BC6) yield, for every integer \(k\ge1\),
\[
 \mathbb E(Q_N^\mathrm{FK})^k
 =\mathbb E\left(\mathbb E[\|Z_N\|^2\mid\omega]\right)^k
 \le\mathbb E\|Z_N\|^{2k}\le K_k<\infty,
 \tag{BC10}
\]
uniformly in \(N\). The constants depend only on the fixed probe list and \(k\). Explicitly, if the \(d=2m\) probe envelopes are \(P_1,\ldots,P_d\), one may take
\[
 K_k=d^{k-1}(2k-1)!!\sum_{i=1}^{d}P_i^{2k},
\]
using \((\sum_i z_i^2)^k\le d^{k-1}\sum_i|z_i|^{2k}\). The probe dimension \(d\) is fixed; no bound uniform in a growing number of probes is asserted. For two normalized positive block sums \(S_N/\Gamma_N,S_{2N}/\Gamma_{2N}\), one may take \(K_2=12\).

These bounds also give an exponential moment of the conditional covariance trace:
\[
 \boxed{\mathbb E\exp(cQ_N^\mathrm{FK})\le K<\infty}
 \tag{BC10a}
\]
for some \(c>0\) depending only on the fixed probe list. To check this, (BC6) and the positive Taylor series give
\[
 \mathbb E e^{s|Z_{N,i}|^2}
 \le(1-2sP_i^2)^{-1/2}\quad(0\le 2sP_i^2<1).
\]
Hölder over the fixed \(d\) coordinates bounds
\(\mathbb E e^{c\|Z_N\|^2}\) when \(2cd\max_iP_i^2<1\). Conditional Jensen for (BC9) then proves (BC10a). There is no exponential-moment assertion uniform in a growing probe dimension.

All cluster sums are absolutely convergent for each fixed scale and realization, since the lattice Schwartz coefficients are absolutely summable. The formulas also hold for compact or sharp-box probes, where only finitely many clusters meet the support.

## 3. An unconditional finite-\(J\) Gaussian replacement

Order the nonzero vectors in (BC8) so that
\[
 \|v_{1,N}\|\ge\|v_{2,N}\|\ge\cdots.
\]
Ties can be broken using the smallest index in a fixed enumeration of the lattice within each finite cluster. The ordering is measurable. No continuity of the ordered vectors in \(N\), and no derivative through a tie, is assumed. Zero vectors can be appended.

Define the random tail covariance and hybrid vector
\[
 T_{N,J}=\sum_{k>J}v_{k,N}v_{k,N}^{\mathsf T},\qquad
 \widetilde Z_{N,J}
 =\sum_{k\le J}\epsilon_kv_{k,N}+T_{N,J}^{1/2}\gamma,
 \tag{BC11}
\]
where \(\gamma\) is a standard \(d\)-dimensional Gaussian, independent of all bonds and cluster signs. This is a genuine random vector on an enlarged probability space.

The covariance identity is pathwise:
\[
 \operatorname{Cov}(\widetilde Z_{N,J}\mid\omega)
 =\sum_{k\le J}v_{k,N}v_{k,N}^{\mathsf T}+T_{N,J}
 =\mathcal Q_N
 =\operatorname{Cov}(Z_N\mid\omega).
 \tag{BC12}
\]
In particular the \(N\)-versus-\(2N\) cross block is retained exactly. The Gaussian tail is conditionally independent of the retained colors, but its covariance remains coupled to their cluster geometry.

For \(H\in C_b^4(\mathbb R^d)\), let
\[
 M_4(H)=\sup_x\sup_{\|u\|=1}
              |D^4H(x)[u,u,u,u]|.
\]
Then
\[
 \boxed{
 |\mathbb EH(Z_N)-\mathbb EH(\widetilde Z_{N,J})|
 \le\frac{M_4(H)}{6(J+1)}\,\mathbb E(Q_N^\mathrm{FK})^2
 \le\frac{M_4(H)K_2}{6(J+1)}.}
 \tag{BC13}
\]
More strongly, the same inequality bounds
\[
 \sup_{\substack{|A|\le1\\
 A\ \mathrm{measurable\ with\ respect\ to}\,
       (\omega,\epsilon_1,\ldots,\epsilon_J)}}
 \left|\mathbb E\left[
 A\{H(Z_N)-H(\widetilde Z_{N,J})\}\right]\right|.
 \tag{BC14}
\]
Thus this estimate can keep an arbitrary bounded observable of the actual FK environment and every retained sign.

### Proof of the replacement estimate

For fixed geometry and fixed head colors, replace each tail variable \(\epsilon_kv_k\) by \(\gamma_kv_k\), with independent scalar standard Gaussians \(\gamma_k\). The resulting Gaussian tail has covariance \(T_{N,J}\), hence the same conditional law as (BC11).

At one replacement, the background \(W\) is independent of the variable replaced. Taylor's formula in the direction \(v_k\), through order three, has remainder bounded by
\[
 \frac{M_4(H)}{24}\|v_k\|^4|\xi|^4.
\]
The moments of \(\epsilon_k\) and \(\gamma_k\) through order three agree. Since their fourth absolute moments sum to \(1+3=4\), one replacement costs at most \(M_4(H)\|v_k\|^4/6\). Summing gives the pathwise conditional bound
\[
 \frac{M_4(H)}6\sum_{k>J}\|v_k\|^4.
 \tag{BC15}
\]
The ordering yields
\[
 \|v_{J+1}\|^2\le\frac{Q_N^\mathrm{FK}}{J+1},\qquad
 \sum_{k>J}\|v_k\|^4
 \le\|v_{J+1}\|^2\sum_{k>J}\|v_k\|^2
 \le\frac{(Q_N^\mathrm{FK})^2}{J+1}.
 \tag{BC16}
\]
Conditional dominated convergence handles the infinite tail. Taking expectations proves (BC13)–(BC14).

Applying the same argument to \(H(z)=e^{it\cdot z}\), or separately to its real and imaginary parts with the complex Taylor remainder, gives
\[
 \boxed{
 \left|\mathbb Ee^{it\cdot Z_N}
 -\mathbb E\left[
 e^{-\frac12t^{\mathsf T}T_{N,J}t}
 \prod_{k\le J}\cos(t\cdot v_{k,N})\right]\right|
 \le\frac{\|t\|^4K_2}{6(J+1)}.}
 \tag{BC17}
\]
The product-cosine expression is invariant under permutation of the retained vectors. It is often preferable to an arbitrarily labeled list when formulating a future geometric transport estimate.

## 4. Every fixed mixed moment has the same \(1/J\) rate

The Gaussian replacement has uniform moments of every fixed order. Conditional on geometry, a sum of independent Rademacher and Gaussian vectors has each scalar even moment at most the corresponding Gaussian pairing moment with the same covariance. Thus
\[
 \mathbb E|\langle u,\widetilde Z_{N,J}\rangle|^{2k}
 \le(2k-1)!!\,\|u\|^{2k}\mathbb E(Q_N^\mathrm{FK})^k.
 \tag{BC18}
\]

There is a more precise error estimate. For \(k\ge2\), define
\[
 q_u=\sum_i(u\cdot v_i)^2,\qquad
 r_{u,J}=\sum_{i>J}(u\cdot v_i)^4.
\]
For fixed geometry,
\[
 \begin{aligned}
 0&\le
 \mathbb E[\langle u,\widetilde Z_{N,J}\rangle^{2k}\mid\omega]
 -\mathbb E[\langle u,Z_N\rangle^{2k}\mid\omega]\\
 &\le(2k-1)!!\binom{k}{2}\,
        r_{u,J}q_u^{\,k-2}\\
 &\le(2k-1)!!\binom{k}{2}
       \frac{\|u\|^{2k}(Q_N^\mathrm{FK})^k}{J+1}.
 \end{aligned}
 \tag{BC19}
\]
The first two moments agree exactly; odd total moments vanish under the simultaneous sign flip.

To verify the middle inequality, expand the conditional scalar moment. Every nonzero term has an even multiplicity at each cluster index, so its coefficient is nonnegative even when \(u\cdot v_i\) has either sign. Replacing a tail sign by a Gaussian increases its even moments. A term can change only if a tail cluster occurs at least four times. Its increase is bounded by its fully Gaussian coefficient, also replacing all head signs by Gaussians for this upper bound. In a Wick pairing of \(2k\) labels, a changed term assigns two of the \(k\) pairs to the same tail cluster. The union bound over \(\binom{k}{2}\) pair choices gives \(r_{u,J}q_u^{k-2}\) for each pairing. There are \((2k-1)!!\) pairings. This proves (BC19), including repeated probe coordinates.

Taking expectations and applying polarization proves that for every fixed polynomial \(F\),
\[
 \boxed{
 |\mathbb EF(Z_N)-\mathbb EF(\widetilde Z_{N,J})|
 \le\frac{C_F}{J+1}.}
 \tag{BC20}
\]
For example, a mixed product of \(s\) coordinates is recovered from scalar moments by
\[
 \prod_{\ell=1}^{s}z_{i_\ell}
 =\frac1{s!}\sum_{B\subset\{1,\ldots,s\}}
       (-1)^{s-|B|}
       \left(\sum_{\ell\in B}z_{i_\ell}\right)^s.
 \tag{BC21}
\]
The uniform bounds in (BC10) justify every expectation. No moment inequality is being applied to the selected tail as though that tail itself were an Ising model.

The order \(1/J\) cannot be improved using only this moment information. For \(2J\) independent spins with equal weights \(1/\sqrt{2J}\), keep \(J\) signs and Gaussianize the other \(J\). Both variances are one, while their fourth moments differ by
\[
 \frac{2((2J)-J)}{(2J)^2}=\frac1{2J}.
 \tag{BC22}
\]
This is an exact free ferromagnetic example at zero coupling, not a claim about the critical cubic law.

## 5. Remove genuinely short FK clusters with a summable error

Let \(\mathcal F_r\) contain all FK bonds and the signs of the clusters with \(\operatorname{diam}_\infty C>r\). Define
\[
 Z_N^{>r}=\sum_{\operatorname{diam}_\infty C>r}\epsilon_Cv_{C,N}
         =\mathbb E[Z_N\mid\mathcal F_r].
 \tag{BC23}
\]
The equality is exact because the omitted cluster signs remain independent and symmetric. Orthogonality of distinct colors gives
\[
 \mathbb E\|Z_N-Z_N^{>r}\|^2
 =\mathbb E\sum_{\operatorname{diam}_\infty C\le r}\|v_{C,N}\|^2.
 \tag{BC24}
\]

For any scalar component at observation size \(L\in\{N,2N\}\), with probe \(f\), its contribution to (BC24) equals
\[
 \frac1{\Gamma_L^2}
 \sum_{x,y}f(x/L)f(y/L)
 \phi(x\leftrightarrow y,\ \operatorname{diam}_\infty C(x)\le r).
\]
A contributing pair has \(\|x-y\|_\infty\le r\). Taking absolute values of the weights and using \(\phi(x\leftrightarrow y,\cdots)\le G(y-x)\) bounds this by
\[
 \begin{aligned}
 \frac1{\Gamma_L^2}
 \sum_{\|z\|_\infty\le r}G(z)
 \sum_x|f(x/L)f((x+z)/L)|
 &\le\frac{\chi_r}{\Gamma_L^2}\sum_x|f(x/L)|^2\\
 &\le C_f\frac{\chi_r}{\chi_L}.
 \end{aligned}
 \tag{BC25}
\]
The first inequality is the ordinary lattice Cauchy–Schwarz inequality for each shift; the last uses (BC5) and the uniformly bounded lattice Riemann sums of \(|f|^2\). Since \(\chi_{2N}\ge\chi_N\), summing gives the announced native estimate
\[
 \boxed{
 \mathbb E\|Z_N-Z_N^{>r}\|^2
 \le C_{\mathbf f,\mathbf g}\frac{\chi_r}{\chi_N}.}
 \tag{BC26}
\]
This is valid before any limit, for real signed Schwartz probes as well as positive probes. It concerns full-cluster diameter, not the diameter of the portion inside one observation box.

Conditional Jensen makes every fixed moment of \(Z_N^{>r}\) uniformly bounded by those of \(Z_N\). A polynomial difference telescopes into a factor \(Z_N-Z_N^{>r}\) times a polynomial of one lower degree. Cauchy–Schwarz and the uniform high moments imply
\[
 |\mathbb EF(Z_N)-\mathbb EF(Z_N^{>r})|
 \le C_F\left(\frac{\chi_r}{\chi_N}\right)^{1/2}.
 \tag{BC27}
\]
The same rate holds for Lipschitz observables and characteristic functions. For second moments, the conditional covariance difference has nonnegative trace bounded directly by (BC26), so the stronger unsquared ratio is available.

### A centered refinement for smooth observable and every fixed moment

The root investigator observed that the \(L^2\) comparison loses the conditional centering of the deleted colors. Retaining that cancellation gives a stronger estimate, independently checked by the block and amplitude investigators.

For fixed \(N,r\), abbreviate
\[
 B=\sum_{\operatorname{diam}_\infty C\le r}\|v_{C,N}\|^2,\qquad
 Q=Q_N^\mathrm{FK}.
\]
Then \(0\le B\le Q\). Let \(0<\eta\le1\) be any deterministic upper bound on \(\mathbb EB\); it need not equal \(\mathbb EB\). The ratio in (BC26) is one available upper bound when it is small.

Conditional on \(\mathcal F_r\), the residual \(Z_N-Z_N^{>r}\) is centered and has squared norm of mean \(B\). Taylor's formula through first order therefore gives, for every bounded \(C^2\) function,
\[
 \boxed{
 |\mathbb EH(Z_N)-\mathbb EH(Z_N^{>r})|
 \le\tfrac12 M_2(H)\eta,}
 \quad
 M_2(H)=\sup_x\sup_{\|u\|=1}|D^2H(x)[u,u]|.
 \tag{BC27a}
\]
The same bound holds after multiplying the difference by any \(\mathcal F_r\)-measurable random variable of absolute value at most one. This is conditional sign cancellation, not an assertion of independence between the FK geometry and the retained field.

For a scalar direction \(u\), put \(q_u=\sum_C(u\cdot v_C)^2\) and \(b_u=\sum_{\mathrm{small}\ C}(u\cdot v_C)^2\). Conditional even-moment expansion gives, for every \(k\ge1\),
\[
 \begin{aligned}
 0&\le
 \mathbb E[\langle u,Z_N\rangle^{2k}
           -\langle u,Z_N^{>r}\rangle^{2k}\mid\omega]\\
 &\le(2k-1)!!\,[q_u^k-(q_u-b_u)^k]\\
 &\le(2k-1)!!\,k\,\|u\|^{2k}B Q^{k-1}.
 \end{aligned}
 \tag{BC27b}
\]
Every term that changes contains a small-cluster label at least twice. Its coefficient is bounded by its fully Gaussian Wick coefficient, and summing those pairings gives the difference of the two powers on the middle line. The final line is also the union bound over the \(k\) possible small-cluster pair slots. This proves the estimate for signed directions without any selected-tail Ising inequality.

The exponential bound (BC10a) makes the expectation on the last line nearly linear in its small variance. Indeed, for any \(T\ge1\),
\[
 \mathbb E[BQ^{k-1}]
 \le\eta T^{k-1}+\mathbb E[Q^k\mathbf1_{\{Q>T\}}]
 \le\eta T^{k-1}+C_{k,c}K e^{-cT/2}.
\]
The last inequality follows from \(Q^k\le C_{k,c}e^{cQ/2}\). Choosing
\(T=\max\{1,(4/c)\log(e/\eta)\}\) yields
\[
 \boxed{
 \mathbb E[BQ^{k-1}]
 \le C_k\,\eta[1+\log(1/\eta)]^{k-1}.}
 \tag{BC27c}
\]
The case \(\mathbb EB=0\) is immediate; one may also keep any positive upper bound \(\eta\). Polarization using (BC21) proves, for every fixed polynomial \(F\) of degree at most \(2k\),
\[
 \boxed{
 |\mathbb EF(Z_N)-\mathbb EF(Z_N^{>r})|
 \le C_F\,\eta[1+\log(1/\eta)]^{k-1}.}
 \tag{BC27d}
\]
Odd total moments vanish on both sides. Constants may depend on \(k\) and the fixed probe list, and no simultaneous all-degree bound is required.

The infrared bound gives \(\chi_r\le C(r+1)^2\). The reflected critical inequality gives \(\chi_N\ge cN^{4/3}\), with the stronger already proved refinement \(\chi_N/N^{4/3}\to\infty\); see [the frozen susceptibility refinement](https://github.com/TheorySwampland/ising-model/blob/27f594bc58edea146ca5e5fe31786d3809807ef5/research/critical-3d-ising-conformal-limit/work/susceptibility-growth-refinement.md). Only the constant lower bound is needed here. Its inputs are the MMS comparison, [Duminil-Copin–Panis, arXiv:2404.05700v2, Theorem 1.3](https://arxiv.org/html/2404.05700v2#S1.Thmtheorem3), and the all-ratio infrared bound in [Aizenman–Duminil-Copin, arXiv:1912.07973v4, Theorem 5.6](https://arxiv.org/html/1912.07973v4#S5.Thmtheorem6).

For completeness, the constant \(4/3\) exponent follows by writing \(H_N=\sum_{k\le N}(k+2)G(ke_1)\). The infrared bound and a split at \(r\) give \(H_N\le C(r+\chi_N/r)\), hence \(H_N\le C\sqrt{\chi_N}\), after rounding and the case \(r>N\). MMS also gives \(G(ne_1)\le C\chi_{4n}/n^3\). Inserting both into the reflected lower bound yields, with \(X=\chi_{4n}\),
\[
 n^3\le C(X^2+nX^{3/2}),
\]
so \(X\ge c n^{4/3}\). Monotonicity and fixed-factor rounding extend the bound to every sufficiently large \(N\). This quick derivation does not claim the stronger strict refinement.

At \(N=2^j\), (BC2) therefore gives
\[
 \frac{\chi_{r_j}}{\chi_{2^j}}\le C(1+j)^{-2p},\qquad
 \|Z_{2^j}-Z_{2^j}^{>r_j}\|_2\le C(1+j)^{-p}.
 \tag{BC28}
\]
The squared error in (BC28) is summable already for \(p>1/2\); the \(L^2\) norms themselves are summable for \(p>1\). For the smooth-observable and polynomial estimates, choose the deterministic upper bound \(\eta_j=C(1+j)^{-2p}\) in (BC27a)–(BC27d), after a finite initial segment so that \(\eta_j\le1\). Their errors are respectively \(O((1+j)^{-2p})\) and
\[
 O_F\bigl((1+j)^{-2p}[1+\log(1+j)]^{k-1}\bigr).
 \tag{BC28a}
\]
These are summable for every fixed degree when \(p>1/2\). This use of a deterministic upper bound is deliberate: an upper bound on the actual \(\mathbb EB\) does not itself upper-bound \(\log(1/\mathbb EB)\).

The adaptive choice
\[
 r_j=\left\lfloor\frac{\sqrt{\chi_{2^j}}}{(1+j)^p}\right\rfloor
 \tag{BC29}
\]
satisfies the same estimate. It lies between constant multiples of
\(2^{2j/3}/(1+j)^p\) and \(2^j/(1+j)^p\) for large \(j\). Its lower bound is improved by the unbounded factor from the strict susceptibility refinement, if that refinement is retained.

Apply Sections 3–4 to the remaining vectors in \(Z_N^{>r}\), retaining their full joint scale covariance tail. Their trace moments are bounded by those in (BC10), since discarding entire vectors decreases the trace. Denote the resulting hybrid by \(\widetilde Z_{N,J}^{>r}\). For every fixed \(H\in C_b^4\), polynomial \(F\) of degree at most \(2k\), and deterministic \(0<\eta\le1\) with \(\mathbb EB\le\eta\),
\[
 \begin{aligned}
 |\mathbb EH(Z_N)-\mathbb EH(\widetilde Z_{N,J}^{>r})|
 &\le C_H\left[\eta+\frac1{J+1}\right],\\
 |\mathbb EF(Z_N)-\mathbb EF(\widetilde Z_{N,J}^{>r})|
 &\le C_F\left[
       \eta[1+\log(1/\eta)]^{k-1}
       +\frac1{J+1}\right].
 \end{aligned}
 \tag{BC30}
\]
Consequently \(r_j\) from (BC2) or (BC29), \(p>1/2\), and \(J_j=\lceil(1+j)^{1+\varepsilon}\rceil\), \(\varepsilon>0\), make the displayed errors summable over \(j\), for each fixed observable or moment. Choosing \(p>1\) additionally makes the original-to-deleted same-sample \(L^2\) norms summable. The finite-\(J\) Gaussian replacement is a law approximation, not a claimed same-sample \(L^2\) approximation.

This summability is an approximation theorem. It does not say that the sequence of hybrids is Cauchy. Their head-vector distribution and random tail covariance can still move with \(j\).

## 6. The deleted cluster contribution cannot drive an amplitude drift

For the scalar block sum, use any deterministic cutoff \(r_N\) and define the retained variance
\[
 (\Gamma_N^{>r_N})^2
 =\mathbb E_\phi
   \sum_{\operatorname{diam}_\infty C>r_N}|C\cap Q_N|^2.
 \tag{BC31}
\]
The notation denotes a square root of an annealed cluster-mass sum, not the conditional variance in one bond realization.

Let
\[
 q_N=1-\frac{(\Gamma_N^{>r_N})^2}{\Gamma_N^2}.
\]
The sharp-box instance of (BC25) gives
\[
 0\le q_N\le64\,\frac{\chi_{r_N}}{\chi_N}.
 \tag{BC32}
\]
If the right side tends to zero, the retained normalizer is positive on a tail and
\[
 \eta_N:=\log\frac{\Gamma_N}{\Gamma_N^{>r_N}}
 =-\tfrac12\log(1-q_N)\le q_N
 \tag{BC33}
\]
once \(q_N\le1/2\).

At the dyadic cutoffs in Section 5,
\[
 \sum_j\eta_{2^j}<\infty.
\]
For any candidate exponent \(\kappa\), define the actual and retained scalar defects
\[
 e_j=\log\frac{\Gamma_{2^{j+1}}}{\Gamma_{2^j}}-\kappa\log2,\qquad
 e_j^{>}=\log\frac{\Gamma_{2^{j+1}}^{>r_{2^{j+1}}}}
                       {\Gamma_{2^j}^{>r_{2^j}}}-\kappa\log2.
\]
They obey the exact identity
\[
 \boxed{
 e_j-e_j^{>}=\eta_{2^{j+1}}-\eta_{2^j},\qquad
 \sum_j|e_j-e_j^{>}|<\infty.}
 \tag{BC34}
\]
Thus deletion changes the scalar scale defect by an absolutely summable sequence. For any \(\kappa\),
\[
 \frac{\Gamma_N}{N^\kappa}\longrightarrow A\in(0,\infty)
 \quad\Longleftrightarrow\quad
 \frac{\Gamma_N^{>r_N}}{N^\kappa}\longrightarrow A
 \tag{BC35}
\]
along any sequence on which \(q_N\to0\). The limiting constant is the same. The separately variance-normalized full and retained scalar fields also have vanishing \(L^2\) difference.

Absolute summability is a stronger conclusion available for the selected cutoffs, not a necessary condition for amplitude transfer. For an arbitrary cutoff with only \(\eta_{2^j}\to0\), partial sums satisfy
\[
 \sum_{j=j_0}^{M}(e_j-e_j^{>})
 =\eta_{2^{M+1}}-\eta_{2^{j_0}}.
\]
Thus convergence of the two signed defect series is already equivalent under endpoint convergence alone. If the peer strict refinement \(\chi_N/N^{4/3}\to\infty\) is adopted, even \(r_N=\lfloor N^{2/3}\rfloor\) gives \(q_N\to0\) by (BC32). No absolute variation or summable moment-approximation error is supplied at that larger cutoff without a rate. The logarithmic reduction in Section 5 supplies those stronger estimates.

This localizes the fixed-amplitude obstruction to the retained FK geometry. It does not estimate \(e_j^{>}\), determine \(\kappa\), or rule out a slowly varying factor in either normalizer. No claim of a uniform pure-power field difference is made before the corresponding amplitude has been controlled.

## 7. Failure record for two tempting shortcuts

### 7.1 The largest-cluster tail need not satisfy the Ising fourth inequality

The full-field identity
\[
 \kappa_4(S)=3\operatorname{Var}_\phi Q-2\mathbb E_\phi R,\qquad
 Q=\sum_Ca_C^2,\quad R=\sum_Ca_C^4,
 \tag{BC36}
\]
and its consequence \(\operatorname{Var}_\phi Q\le(2/3)\mathbb E_\phi R\) for a nonnegative Ising probe are already proved in the peer fourth-defect note. They cannot be reapplied to an arbitrarily selected tail.

Take the zero-field two-spin ferromagnet with \(\rho=\tanh J=3/4\), using the unnormalized probe \(S=\sigma_1+\sigma_2\). The FK bond is open with probability \(\rho\). If open there is one cluster of mass two; if closed there are two clusters of mass one. Keep the largest one cluster, breaking the closed-case tie deterministically.

The remaining signed tail \(A\) is zero with probability \(3/4\), and is a symmetric sign with total probability \(1/4\). Therefore
\[
 \mathbb EA^2=\tfrac14,\quad
 \mathbb EA^4=\tfrac14,\quad
 \kappa_4(A)=\tfrac1{16}>0.
 \tag{BC37}
\]
Its conditional variance \(T\) is one on the closed-bond event and zero otherwise, and its fourth cluster mass is the same indicator. Hence
\[
 \operatorname{Var}_\phi T=\tfrac3{16}
 >\tfrac16=\tfrac23\,\mathbb E_\phi R_{\mathrm{tail}}.
 \tag{BC38}
\]
This is an exact Edwards–Sokal counterexample to the proposed inheritance. It is a different ferromagnet, so it does not refute any theorem specific to the critical cubic state. It does forbid deriving tail concentration merely by invoking the full-field Lebowitz inequality.

Accordingly (BC11) keeps the random matrix \(T_{N,J}\). Replacing it by its expectation would require a new estimate.

### 7.2 Full law convergence does not require a same-sample Cauchy coupling

At \(\beta=0\) on \(\mathbb Z^3\), let \(U_N=N^{-3/2}\sum_{x\in Q_N}\sigma_x\). The one-dimensional laws converge to a standard Gaussian, while the natural nested-box coupling satisfies exactly
\[
 \mathbb E U_NU_{2N}=2^{-3/2},\qquad
 \mathbb E(U_{2N}-U_N)^2=2(1-2^{-3/2})>0.
 \tag{BC39}
\]
If \(\mathcal G_N\) is generated by the spins in \(Q_N\), then
\[
 \mathbb E[U_{2N}\mid\mathcal G_N]=2^{-3/2}U_N,\qquad
 \mathbb E\operatorname{Var}(U_{2N}\mid\mathcal G_N)=\tfrac78.
 \tag{BC40}
\]
Thus a persistent conditional innovation is compatible with unique limiting marginal laws. A martingale argument whose desired conclusion is
\(\|X_{2N}-X_N\|_2\to0\) on the original spin sample asks for more than the original scaling-limit problem requires.

For this same example, when \(J=o(N^3)\), the tail covariance in the joint hybrid tends to
\[
 \begin{pmatrix}1&2^{-3/2}\\2^{-3/2}&1\end{pmatrix}.
 \tag{BC41}
\]
Discarding its off-diagonal entry changes the actual joint limit. The full matrix in (BC11) is therefore necessary even in the simplest ferromagnetic example.

## 8. Remaining native estimate

For the actual critical model, the next object is the law of
\[
 \left(
   \{v_{k,N}:k\le J_N\},\
   T_{N,J_N},\
   \frac{\Gamma_{2N}}{\Gamma_N}
 \right),
 \tag{BC42}
\]
or its ultraviolet-truncated version, with one coherent joint scale construction. The first component can be treated modulo permutation. Equation (BC17) specifies the bounded continuous transform of this data that determines the corresponding approximate joint characteristic function.

The present estimates remove the infinitely many individually small cluster colors at an explicit cost and remove genuinely short clusters at a summable cost. They do not control the growth of the retained clusters through successive annuli, the redistribution of their mass among macroscopic probes, or the interscale evolution of the random covariance tail. Existing local IIC uniqueness concerns a fixed or sufficiently small observation window around a source; it cannot by itself identify the data in (BC42), whose mass probes occupy an entire scale-\(N\) region. The already retained [growing-window pair-source IIC note](https://github.com/TheorySwampland/ising-model/blob/27f594bc58edea146ca5e5fe31786d3809807ef5/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/growing-window-pair-source-iic.md) is a possible further input, not an unproved macroscopic comparison being assumed here.

The original target therefore remains open: no ratio limit, regularly varying normalization, finite positive pure-power amplitude, unique full field law, non-Gaussian anchor, or Möbius covariance follows from this approximation alone.

## 9. Verification scope

The two-spin tail example, the finite-\(J\) fourth-moment rate, and the cross-scale covariance formula have exact finite calculations. The accompanying check script enumerates small finite free Ising graphs and their FK configurations to verify the conditional covariance identity, Gaussian-replacement moments, the fourth-derivative constant on cosine probes, and the positive fourth cumulant of the selected tail. This is a diagnostic of factors, ordering and covariance bookkeeping; the proofs above establish the infinite-volume statements.

Peer source identity and adopted scope are recorded in the companion source ledger. The manuscript is left uncommitted for root integration, with the original unit entry and input left untouched.
