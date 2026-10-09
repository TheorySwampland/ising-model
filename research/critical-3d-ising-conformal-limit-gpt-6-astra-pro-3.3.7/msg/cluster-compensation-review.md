# Independent review of spatial FK compensation

Date: 2026-10-09 UTC. Unit Ising 3.3.7, batch005. Reviewer: root. Author: cluster-compensation contributor.

**Verdict: PASS for CC5–CC7 and the stated higher-moment consequence, with the exact original-model and fixed-parameter scope in the manuscript.** The original non-Gaussianity problem is not resolved.

Reviewed main manuscript:
- [cluster-compensation.md](../work/cluster-compensation.md)
- SHA256: 2c29a434912c8c001cf16782bb6e6c0a017f24568f4786f816daf52fce1fec2d
- 26,304 bytes.

The root read the complete first frozen proof, SHA256 8b9a72f45ee44697109a354c013c5faa2378f73870ab52e80ee33235686f95f0, and independently reconstructed its estimates. Review feedback requested an unambiguous conditional triangle-integrand notation and a more complete account of two Fourier normalization factors in the imported spatial proof. The author made those changes and linked the newly completed checker; the affected passages in the final identity above were read. No core theorem, source construction, constant in CC5–CC7, or higher-moment inequality needed correction.

The reviewer did not formulate the triangle argument, finite-sign obstruction, source construction or strict ceilings. Before the full draft existed the root suggested checking the positive-cone moment-polynomial justification of joint Gaussianity; the author supplied its complete proof. This was direction/quantifier feedback, not a prior proof of the result. The independent review below covers the actual resulting argument.

## 1. Model, law and normalization

All uses of cluster coloring refer to the ordinary Edwards–Sokal law associated with the prescribed critical free nearest-neighbor state on \(\mathbb Z^3\). The cluster signs are conditionally independent and fair at fixed uncolored geometry. The source is the variance-one positive Gaussian \(a_N\), at every real \(N\), with finite \(\ell^1\) norm for each fixed scale. The result never transfers a variance statement from a heat-bath endpoint or from a two-replica current law.

The old identity
\[
 D_N=2ES_4-3\operatorname{Var}S_2,\qquad ES_2=1
\]
is used with the correct factor three and the same normalization on every term. Ranking is by the original \(a_N\)-cluster masses. The smaller spatial probes do not redefine the ranking or the underlying FK law.

The fixed-source passage was checked: changing the source by a deterministic \(\ell^1\) tail changes the total cluster square sum by at most the deterministic total-mass-square difference. The sum of the largest \(m\) squares is monotone and its increase is bounded by the increase of the full square sum. Consequently the remaining ranked square mass converges uniformly on partitions. Thus no unstable rank-label limit or simultaneous volume/scale limit is hidden in CC7.

## 2. The spatial input really supplies an all-scale covariance gap

The reviewer opened the primary [Aizenman–Duminil-Copin PDF](https://arxiv.org/pdf/1912.07973), retrieved as v4, and read the complete relevant passages: §5.1, Proposition 5.1 and its comparison (5.4); the state/limit statements of §5.2; Proposition 5.3 as the transfer-matrix input, Proposition 5.4 and its proof; Corollary 5.5; and Theorem 5.6 with the displayed derivation (5.24)–(5.35). The deeper transfer-matrix/reflection-positivity theorem is an imported classical input; its full historical proof is not claimed as newly re-read. The nearest-neighbor Ising prior is within the source's hypotheses, \(d=3>2\), and the critical extension is explicit. No four-dimensional Gaussianity assertion is used.

The MMS direction matters. For an observation \(x\) with \(|x|_\infty\ge6n\), every site \(y\) in the inner box of radius \(\lfloor |x|_\infty/3\rfloor\) has \(G(y)\ge G(x)\). Averaging that box, then using the sliding-scale susceptibility bound, gives
\[
 G(x)\le C|x|_\infty^{-3}\chi_{|x|_\infty/3}
 \le C\,\chi_n/(n^2|x|_\infty).
\]
This is a source-scale relative estimate. The absolute bound \(G(x)\le C/|x|\) alone would not prove CC13 after dividing by a possibly smaller \(V_n\).

In the Gaussian convolution for the cross covariance, the near region contributes \(C\Xi(n)/L\). On the far region, factoring out half the Gaussian gives \(e^{-L^2/32}\), and positive definiteness bounds the shifted remaining convolution by its value at zero. Thus
\[
 \rho_n(z)\le C[L^{-1}+e^{-L^2/32}]
\]
uniformly for all real \(n\ge1\) and integer \(z\) with \(|z|_\infty\ge Ln\). This establishes the required fixed gap without record scales.

For the two smaller probes, \(n=N/M\) and \(z=\lceil Ln\rceil e_1\) preserve integer translation invariance. The Gaussian ratio calculation gives
\[
 \sup_x w_n(x-z)/w_N(x)
 \le \exp\!\left(\frac{|z|^2}{2(N^2-n^2)}\right)\le e^{1/6}.
\]
The old exact Gaussian doubling bound gives \(V_N/V_n\le CM^6\) for fixed dyadic \(M\). Both the rounding and source-envelope constants are therefore uniform in real \(N\). A finite number of probes is obtained by increasing this fixed \(M\), never by allowing it to grow in the sequence under study.

### Fourier normalization check for the imported theorem

The retrieved displays (5.34)–(5.35) cannot be used literally with an unscaled additive integral and an omitted Gaussian volume factor. The theorem's stated \((L/\ell)^2\) comparison is recovered by keeping both normalizations. The following reconstruction also avoids pushing a small-momentum comparison outside its advertised cube.

Let \(\alpha=L/\ell\ge1\), \(S(p)=\widehat G_\beta(p)\) for \(\beta<\beta_c\), and
\[
 I_R=\int_{[-\pi,\pi]^d}e^{-cR^2|p|^2}S(p)\,dp .
\]
The Gaussian Poisson comparison gives \(\widetilde\chi_R\asymp R^d I_R\), with harmless fixed changes of the Gaussian constant. Fix a small \(\delta<\pi/(4d)\). Positivity and coordinatewise monotonicity of \(S\) imply
\[
 I_L\le C_\delta
 \int_{|p|_\infty\le\delta/\alpha}e^{-cL^2|p|^2}S(p)\,dp .
\]
Indeed, in each coordinate the ratio of the total Gaussian integral to its integral over \([0,\delta/\alpha]\) is bounded uniformly because \(L\delta/\alpha=\delta\ell\ge\delta\); a nonincreasing positive multiplier can only improve the relative mass in the inner interval. Repeat this one-dimensional observation over the coordinates.

For \(p\) in this smaller cube, \(\alpha p\) and the relevant axis momentum lie in the allowed range. Proposition 5.4 and Corollary 5.5 give
\[
 S(p)\le C\alpha^2\{S(\alpha p)+C/\beta\}.
\]
Changing variables \(q=\alpha p\) retains the sharper additive Gaussian integral:
\[
 I_L\le C\alpha^{2-d}
       \left\{I_\ell+\frac{C}{\beta\ell^d}\right\}.
\]
Multiplying back by \(L^d\), and using \(I_\ell\asymp\widetilde\chi_\ell/\ell^d\), yields
\[
 \widetilde\chi_L
 \le C\alpha^2\{\widetilde\chi_\ell+C/\beta\}.
\]
For the fixed Ising prior, \(\widetilde\chi_\ell\ge G(0)=1\), so the additive term is absorbed at fixed positive \(\beta\). The critical limit follows by the stated continuity/free-state monotone passage. MMS compares smeared and sharp susceptibilities.

This check is verification of the imported theorem's normalization, not a new literature-priority claim or a rejection of its statement. In particular, the unit does not use the decreasing susceptibility power appearing in the retrieved (5.35).

## 3. The Lee–Yang absolute-moment estimate

For the standardized source, the canonical factors obey
\[
 q_{\max}\le\sqrt{D/3},\qquad
 \sum q_j^2=D/3 .
\]
At \(0\le t\le(3/D)^{1/4}\), every \(q_jt^2/2\le1/2\), so the product has positive characteristic function and
\[
 0\le-\log\varphi(t)-t^2/2\le Dt^4/12.
\]
The reviewer checked both the logarithm inequality and the integration constant:
\[
 \frac2\pi\frac D{12}
 \int_0^\infty t^2e^{-t^2/2}\,dt
 =\frac D{6\sqrt{2\pi}}.
\]
The complementary integral is at most \(4/(\pi T)\). For \(D\in[0,2]\) their sum is bounded by \(2D^{1/4}\). Undoing variance normalization gives \(2F(X)^{1/4}\) exactly; there is no extra inverse variance. The \(D=0\) and zero-variance cases are separately covered.

The positive envelope controls the **raw** deficit through the entrywise four-point sign, including repeated sites. The three sources \(u,v,u+v\) all lie below \(Ka_N\). It would be invalid to replace this with a claim that any signed probe's own small fourth cumulant controls all its higher moments; that replacement is not made.

## 4. Two-source triangle gap and the strict ceilings

For two unit-variance probes with covariance \(\rho\le1/2\), the Gaussian reference absolute-moment gap is at least
\[
 g_0=\sqrt{2/\pi}(2-\sqrt3).
\]
Three applications of the absolute-moment estimate cost \(6KD_N^{1/4}\). Under FK coloring, the largest original cluster contributes a common sign to both positive probes, giving zero pointwise triangle gap on that component. The exact Lipschitz constant two, followed by conditional Cauchy–Schwarz, gives
\[
 \mathcal T\le2\sqrt2K\sqrt{r_{1,N}}.
\]
This proves CC5 with the displayed constants.

The deterministic inequality
\[
 R^2\le S(S-x_*)\le S^2-Q,\qquad
 S=\sum W_C^2,\quad Q=\sum W_C^4,\quad R=S-x_*
\]
then gives
\[
 ES_4\le3-D_N-3r_{1,N}^2,\qquad
 \operatorname{Var}S_2\le2-D_N-2r_{1,N}^2.
\]
If the first term of CC5 is at least \(g_0/2\), then \(D_N\ge(g_0/(12K))^4\). Otherwise \(r_{1,N}\ge g_0^2/(32K^2)\), and \(2r_{1,N}^2\) exceeds that chosen fourth-power constant. This verifies the stated common ceiling gap in CC6.

The inequalities give neither \(D_N\ge\delta\) nor \(\operatorname{Var}S_2\le cES_4\) with \(c<2/3\). Those stronger statements would require an additional estimate.

## 5. Finite cluster signs and the positive cone

For fixed \(m\), use \(p=m+2\) positive probes whose covariance matrix lies in a sufficiently small fixed neighborhood of the identity. The direct quadratic-form eigenvalue bound ensures nondegeneracy. Gaussian density domination proves that the orthant probability is below \(2^{-m}/2\).

The proof of joint Gaussianity was checked carefully. Tight scalar marginals do not suffice by themselves. Here the shared positive envelope sends the raw fourth deficit of every fixed positive linear combination to zero. Uniform marginal Lee–Yang exponential bounds, followed by Hölder, supply uniform joint exponential integrability. At every degree, equality of moments of positive linear combinations is a polynomial identity on an open cone, hence gives every mixed Gaussian moment. The exponential envelope makes the joint moment problem determinate.

The competing lower bound is on the actual unconditioned joint spin/geometry law:
\[
 P(X_i\ge0\ \forall i)
 \ge2^{-m}-\sum_iP(|X_i|\le3t)
                -2\sum_iP(|E_i|>t).
\]
The event that all selected cluster signs are plus has conditional probability at least \(2^{-m}\) for each geometry. The residual square bound is **not** silently re-evaluated under that sign event; a union bound uses its unconditional probabilities. Taking the sequence limit first and then \(t\downarrow0\) yields the contradiction.

A sequence making the infimum of \(D_N+r_{m,N}\) zero would meet this contradiction even if its real scales did not tend monotonically to infinity. Hence the compactness argument indeed yields a uniform positive \(c_m\) above the fixed construction threshold. It supplies no uniform lower bound in \(m\).

## 6. Higher moments

The Lee–Yang coefficient interpretation as sampling atom weights \(q_j\) and a diffuse part \(g\) was checked independently. It reproduces
\[
 EY^{2k}/(2k-1)!!
 =k![s^k]e^{gs}\prod_j(1+q_js).
\]
Repeated sampling of an atom by the first two draws has probability \(D/3\); thus CC31 follows. These abstract atoms are not FK clusters.

For a fixed FK geometry, \(E(Y^4\mid\omega)=S^2+2(S^2-Q)\). Conditional \(L^p\) monotonicity and convexity give
\[
 E(Y^{2k}\mid\omega)\ge S^k+kR^k.
\]
Also \(\sum W_C^{2k}\le x_*S^{k-1}\le S^k-R^k\). Jensen then gives CC32 and the positive fixed-\(k\) gap stated in the manuscript. No sign of an unverified higher Ursell tensor enters.

## 7. Verification actually performed

The author executed the new finite checker once. The root read the complete 9,355-byte script and the complete 6,864-byte JSON result, including all three fixtures and cone rows, without rerunning it.

- [cluster_compensation.py](../check/cluster_compensation.py): SHA256 81573e9ed6ea933b7082ff2e6c1d708aea6bea8764ddbf9368d45e77492a3776.
- [cluster_compensation.json](../check/cluster_compensation.json): SHA256 08a489639e68f93b28ce96ffbdd1fa0da8885545f74be122716f0db84e56c6f1.

The script uses exact Fraction arithmetic. Its spin factors \(1+t_e\sigma_i\sigma_j\) and FK factors \(2^{k(\omega)}\prod_{\mathrm{open}}2t_e\prod_{\mathrm{closed}}(1-t_e)\) give the same finite ferromagnetic model after normalization. The edge, square and cube are finite graph fixtures; their rational tangent couplings are not numerical values of \(\beta_c\). Their tests check dictionaries and deterministic inequalities, not the asymptotic covariance gap.

The recorded coverage is 276 spin atoms, 972 FK partitions and 20,478 coloring atoms; 18 envelope checks, 3,888 rank checks, 1,944 conditional triangle checks and 2,916 conditional moment checks. Eighteen cone union-bound rows are also saved. Most finite cone lower bounds are negative and therefore vacuous as lower-probability certificates; they verify the formula only. No small-system result is offered as evidence that the asymptotic amplitude is positive.

No old tree, Curie–Weiss or other earlier checker was repeated.

## 8. Final permitted interpretation

The accepted result is an original-lattice geometric restriction on possible Gaussian compensation. Several spatial directions inside the same positive source forbid exhausting a Gaussian branch with any fixed number of fair cluster signs. In particular the maximal complete-graph compensation values \(ES_4=3\), \(\operatorname{Var}S_2=2\) cannot be approached in this original geometry.

The result leaves open spatially distributed compensation by more clusters. It neither forces \(ES_4\to0\) nor proves a positive fourth deficit. Fixed pure-power normalization, the complete real-mesh field law and all Schwartz mixed moments, non-Gaussianity, OS/clustering, smooth separated-point kernels, and full Möbius covariance remain unproved.

