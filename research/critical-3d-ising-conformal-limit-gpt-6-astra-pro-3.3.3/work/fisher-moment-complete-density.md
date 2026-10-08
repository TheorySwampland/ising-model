# Complete Gaussian output convergence at every fixed finite strength

Adopted in Ising 3.3.3, batch 48, after the [complete nonauthor review](review-fisher-moment-complete-density.md). The mathematical body is unchanged. Complete original Gaussian-output TV convergence is uniform on each fixed finite strength interval; large-strength chi-square, entropy and inverse moments are not inferred. [Exact source and role record](../input/finite-strength-general-target-source-audit.md).

2026-10-08 UTC. Ising 3.3.3. New root/coordinator candidate, requiring complete nonparticipating review before adoption. The new argument is a finite Gaussian Fisher/moment lemma applied to the actual original diagonal experiment. It extends the strength range for total variation; it does not extend BD's chi-square or vanishing relative-entropy statements to large strength. It does not assert the existence of a Binder-vanishing SQ subsequence or solve the original conformal-limit problem.

Contribution record: MG supplied the actual one-spin Fisher cancellation, BD supplied the Binder-sensitive nonrooted tensor interpolation, and CH Section 4 supplied the self-contained Gaussian hypercontractive inequality. Those inputs were previously written and separately reviewed. Root developed the square-root-density projection argument below after those manuscripts were frozen. No statement from the contemporaneous general-target posterior or Lipschitz erasure candidates is used.

## FA1. A dimension-independent Gaussian lemma

Let \(\gamma_d\) be standard Gaussian measure on \(\mathbb R^d\), and let \(p=\nu\gamma_d\) be a probability measure with a positive smooth density. Suppose its Gaussian relative Fisher information

\[
I=\int \nu|\nabla\log\nu|^2\,d\gamma_d
=4\int |\nabla\sqrt\nu|^2\,d\gamma_d<\infty
\tag{FA1}
\]

and all moments required below are finite. Fix an integer \(m\ge1\). In ordered multivariate Hermite tensor conventions, define

\[
D_n=\int H_n(z)\nu(z)\,d\gamma_d(z),\qquad
\Delta_{2m}^2=\sum_{n=1}^{2m}\frac{\|D_n\|_{\rm HS}^2}{n!}.
\tag{FA2}
\]

These are the nonconstant moments of \(\nu\), even when a uniform full \(L^2\) bound on \(\nu\) is unavailable. The following estimate has no dimension factor:

\[
\boxed{\quad
\|p-\gamma_d\|_{\rm TV}
\le \sqrt{\frac{I}{4(m+1)}}
 +\frac12\,3^{m/2}\sqrt{\Delta_{2m}}.
\quad}
\tag{FA3}
\]

Our convention is \(\|p-q\|_{\rm TV}=\sup_B|p(B)-q(B)|\), equal to one half the \(L^1\) density difference. The fourth root implicit in FA3 is intentional: \(\Delta_{2m}^2\) is a sum of squares, and FA3 contains \(\sqrt{\Delta_{2m}}\).

### Proof of the lemma

Put \(g=\sqrt\nu\), and let \(f\) be its orthogonal projection onto the Hermite chaoses of degrees at most \(m\). The Gaussian Dirichlet form has eigenvalue \(n\) on degree \(n\). Gaussian integration by parts on Hermite polynomials, followed by polynomial closure in the Gaussian Sobolev norm, therefore gives

\[
e^2:=\|g-f\|_2^2\le\frac{I}{4(m+1)},\qquad
a:=\|f\|_2^2=\langle g,f\rangle=1-e^2.
\tag{FA4}
\]

The closure step can equivalently be obtained by Ornstein–Uhlenbeck smoothing of \(g\) and finite chaos truncation, followed by monotone convergence of its nonnegative Dirichlet coefficients. Thus it does not require a finite Hermite expansion of \(g\). In particular \(0\le a\le1\).

The polynomial \(f^2\) has degree at most \(2m\). Hermite orthogonality and finite-dimensional coefficient Cauchy–Schwarz show

\[
\left|\int(\nu-1)f^2\,d\gamma_d\right|
\le\Delta_{2m}\|f^2\|_2.
\tag{FA5}
\]

There is no need to regard \(\nu-1\) as a full \(L^2\) vector: FA5 is the pairing of a finite polynomial with its finitely many actual moments. Gaussian hypercontractivity for degree at most \(m\), proved in the already archived CH Section 4, gives

\[
\|f\|_4\le3^{m/2}\|f\|_2,
\qquad \|f^2\|_2\le3^m a.
\tag{FA6}
\]

Consequently

\[
\|gf-1\|_2^2
=\int\nu f^2\,d\gamma_d-2\langle g,f\rangle+1
\le (a+3^m a\Delta_{2m})-2a+1
\le e^2+3^m\Delta_{2m}.
\tag{FA7}
\]

All these integrals are finite by the stated moment assumption. The exact decomposition \(\nu-1=g(g-f)+(gf-1)\) and ordinary Cauchy–Schwarz give

\[
2\|p-\gamma_d\|_{\rm TV}
\le e+\sqrt{e^2+3^m\Delta_{2m}}
\le2e+3^{m/2}\sqrt{\Delta_{2m}}.
\tag{FA8}
\]

This proves FA3. The polynomial projection \(f\) may have either sign; neither positivity of \(f\) nor division by it is used. In particular no small-denominator estimate or inverse moment is hidden in the lemma.

## FA2. The actual Ising Fisher cancellation needs no small strength

Start with a finite ferromagnetic pair-Ising model with zero external field. Choose a finite set of observed sites, a nonnegative diagonal precision matrix \(S\), and write

\[
u=\sqrt S\sigma,\quad A=E[uu^\mathsf T],\quad C=I+A,
\qquad Y=u+Z,quad p_Y=\mathcal L(Y),\quad Q_Y=N(0,C).
\tag{FA9}
\]

Here \(Z\) is standard Gaussian independent of the spins. Neither \(\|A\|<1\) nor a small entry of \(S\) is assumed in this section. Let \(m_i(Y)=E[\sigma_i\mid Y]\), let \(P_i=E m_i^2\), and let \(q_i\) be the squared norm of the deterministic best linear prediction of \(\sigma_i\) from \(Y\).

The posterior after any partial Gaussian reveal is still the same ferromagnetic pair model with arbitrary real fields: the diagonal term \(\sum_i s_i\sigma_i^2\) is constant. Reveal \(Y(t)=t u+B(t)\), \(0\le t\le1\), with its usual innovation Brownian motion. The finite Bayes differentiation calculation gives

\[
dm_i(t)=\sum_j\sqrt{s_j}\operatorname{Cov}_t(\sigma_i,\sigma_j)\,dW_j(t).
\tag{FA10}
\]

DSS's entrywise arbitrary-field bound is \(0\le\operatorname{Cov}_t(\sigma_i,\sigma_j)\le G_{ij}\). Starting from zero mean and using the martingale isometry proves \(P_i\le\sum_js_jG_{ij}^2\). The score relative to the covariance-matched Gaussian is exactly

\[
\nabla_Y\log(p_Y/Q_Y)=E[u\mid Y]-AC^{-1}Y.
\tag{FA11}
\]

Since \(AC^{-1}Y\) is the full deterministic linear projection of \(u\), orthogonality gives

\[
\begin{split}
J(p_Y\Vert Q_Y)
&=\sum_i s_i(P_i-q_i)\\
&\le\operatorname{Tr}A^2-\operatorname{Tr}(A^2C^{-1})\\
&=\operatorname{Tr}(A^3C^{-1})\le\operatorname{Tr}A^3.
\end{split}
\tag{FA12}
\]

This is the MG Fisher calculation, reproduced here to verify its strength range. Its proof has not used MG's later Hessian or tilted strong-concavity argument. The covariance order used in FA10 is entrywise; a Loewner bound by \(G\) is not assumed.

After the finite invertible whitening \(z=C^{-1/2}Y\), let \(\nu\) be the density relative to \(\gamma_d\). The score transforms by \(C^{1/2}\); hence

\[
I_\gamma(\nu)\le(1+\|A\|)J(p_Y\Vert Q_Y)
\le(1+\|A\|)\operatorname{Tr}A^3.
\tag{FA13}
\]

The finite density is a smooth Gaussian mixture. Its square root belongs to the required Gaussian Sobolev space by FA13, and all its polynomial moments are finite. Thus FA3 applies. Gaussian log-Sobolev also gives the finite bound \(D(p_Y\Vert Q_Y)\le I_\gamma(\nu)/2\), but no vanishing of that bound is claimed when the strength is held away from zero.

## FA3. Same-SQ Binder-sensitive moments for any bounded strength interval

Now use the actual infinite critical free nearest-neighbor Ising state, the existing SQ sequence, and precisely its original Gaussian profile \(w_x=e^{-|x|^2/(2R^2)}\). Put \(W=\sum w\), \(\lambda=\sum w_xG(0,x)\), \(X=\sum w_x\sigma_x\), \(V=EX^2\asymp W\lambda\), and \(\delta=-\kappa_4(X)/(2V^2)\in[0,1]\). Fix any finite \(M>0\), and take arbitrary strengths \(0<\alpha\le M\), with

\[
s_x=\alpha w_x/\lambda.
\tag{FA14}
\]

For each finite observation window, the positive potential bound and the same-SQ triangle sum give

\[
\|A\|\le\alpha,\qquad
\operatorname{Tr}A^3\le C\alpha^3.
\tag{FA15}
\]

The kernel proof of the second inequality is homogeneous in \(\alpha^3\); its finite triangle integrability does not require \(\alpha<1\). First exhaust free containing boxes at the fixed observation window to transfer FA12–FA13. Only then invoke the actual infinite-state SQ and higher-cumulant estimates. Thus

\[
I_\gamma(\nu)\le C(1+M)\alpha^3
\tag{FA16}
\]

uniformly in the window and width on the original SQ list.

For every fixed \(r\ge2\), BD's unrooted absolute-mass interpolation gives

\[
\|\kappa(u^{\otimes 2r})\|_{\rm HS}^2
\le C_r\alpha^{2r}\delta^{1/(r+1)}.
\tag{FA17}
\]

For precision about the imported proof: FO20 bounds the complete positive Gaussian-source absolute cumulant sum by \(C_rV^r\delta\). With \(\mu=w/W\), the normalized kernel \((W/\lambda)^r|\kappa_{2r}|\) therefore has \(L^1(\mu^{2r})\) norm at most \(C_r\delta\). The complete fractional matching/MST proof in FO gives its bounded \(L^{2+1/r}\) moment, including every cluster, every physical repetition and the Gaussian tails. Interpolation gives its squared norm at most \(C_r\delta^{1/(r+1)}\), exactly FA17 after inserting the diagonal precisions. This proof is independent of a small-strength hypothesis; only the explicit homogeneous power of \(\alpha\) changes. Covariance order \(r=1\) remains excluded.

For \(H=(I+A)^{-1/2}\), the exact finite generating function of the matched-density Hermite moments is

\[
\int\nu(z)e^{t\cdot z-|t|^2/2}\,d\gamma_d
=\exp\{-\tfrac12t^\mathsf T HAHt\}\,E e^{t\cdot Hu}.
\tag{FA18}
\]

The covariance term cancels in its Taylor logarithm and all odd terms vanish. Every nonconstant fixed coefficient is a sum over partitions into even blocks of size at least four. Applying \(H\) to each tensor index contracts the Hilbert–Schmidt norm, since \(\|H\|\le1\) at every strength. For a fixed coefficient of degree \(n\le2m\), a product of blocks of orders \(2r_j\) has squared norm at most \(C_n\alpha^n\delta^{\sum_j1/(r_j+1)}\). Its smallest possible \(n\) is four, and each \(r_j\le m\). Finite set-partition summation and \(0<\alpha\le M\), \(\delta\le1\) therefore prove

\[
\Delta_{2m}^2
\le C_{m,M}\alpha^4\delta^{1/(m+1)},\qquad m\ge2.
\tag{FA19}
\]

Constants may grow with \(m\) and \(M\); \(\alpha^{n-4}\) is bounded by \(\max(1,M^{2m-4})\). The identity is used only for finitely many Taylor coefficients. It does not assume uniform convergence of an all-order cumulant series, small complex fields, a labelled rooted inequality, or a higher-Ursell coupling monotonicity theorem.

## FA4. Complete-record theorem and exact limiting order

Combining FA3, FA16 and FA19 proves, for every finite observation window and every fixed \(m\ge2\),

\[
\boxed{\quad
\|p_{R,\alpha}-Q_{R,\alpha}\|_{\rm TV}
\le C_M\frac{\alpha^{3/2}}{\sqrt{m+1}}
 +C_{m,M}\alpha\,\delta_R^{1/[4(m+1)]},
\qquad 0<\alpha\le M.
\quad}
\tag{FA20}
\]

Here and in the full-record version, \(Q_{R,\alpha}\) is the Gaussian law with the actual output covariance \(I+\sqrt S G\sqrt S\), which is allowed to depend on \(R\) and \(\alpha\). The weaker constants in FA20 absorb the fixed factor \(3^{m/2}\). The first term is an algebraic degree tail of the square root of the density, not a claimed high-degree tail for the density itself.

To pass to the full countable record, retain the original observation coordinates. The finite \(Q\) marginals are consistent principal covariance marginals, and the actual finite \(p\) marginals come from the same full Ising/Gaussian experiment. For any increasing sequence of finite coordinate windows generating the product sigma-field,

\[
\|p-Q\|_{\rm TV}=\lim_I\|p_I-Q_I\|_{\rm TV}.
\tag{FA21}
\]

For completeness, finite-cylinder bounded functions are dense for the conditional-expectation approximation in \(L^1(p+Q)\). Approximate each bounded measurable test by its finite-coordinate conditional expectation under \((p+Q)/2\); it stays uniformly bounded. Its expectation difference tends to the original difference, proving the reverse inequality in FA21; restriction gives the forward inequality. Thus FA21 does not first assume a full density, a common infinite whitening, or equivalence of the full measures. The uniform finite bound passes directly to the complete experiment. The uniform finite relative-entropy bound also implies absolute continuity by the usual mean-one likelihood martingale and entropy uniform integrability, although that fact is not needed for FA21.

Consequently, on any subsequence of this same SQ list with original \(\delta_R\to0\), for each fixed finite \(M\),

\[
\boxed{\quad
\sup_{0<\alpha\le M}
\|p_{R,\alpha}-Q_{R,\alpha}\|_{\rm TV}\longrightarrow0.
\quad}
\tag{FA22}
\]

The proof fixes \(M,m\), sends \(R\) along that subsequence, then sends \(m\to\infty\). It supplies no growth control in \(M\) or \(m\) sufficient to take an arbitrary \(\alpha_R\to\infty\). It covers every prescribed finite positive strength, as well as arbitrary strengths inside a fixed bounded interval. It does not use the existence of a separate Gaussianizing scale selector.

## FA5. Scope, source identities and remaining interfaces

BD remains stronger in its own small-strength range: it proves chi-square convergence and both entropy directions there. FA22 has a broader strength range for total variation alone. The finite Fisher/entropy upper bound in FA13 is not promoted to vanishing large-strength relative entropy, and no inverse likelihood moment is asserted here.

This is a theorem about the full original **bulk diagonal Gaussian output** under an additional same-SQ Binder-vanishing assumption. It is not a total-variation claim for unsmoothed latent spins or for the full erasure experiment. A separate, explicitly constructed Markov degradation may inherit TV convergence. A retained boundary/plane record with another precision profile does not inherit it merely by being given the same name. No positive amplitude, original CP17, fixed-power full-field limit, uniqueness, or conformal covariance is proved.

Exact mathematical inputs: MG author audit-native/matched-gaussian-likelihood/matched-reference-moment-budget.md, SHA256 9edc27196bb871537425f35247475dd4f8b08f702ee7e7295fb85b9806b67dde, now published with a navigation-only banner in batch 46 commit 2476bd3bd8f67b3aae633737a2f670c71f161088; its full independent review is SHA256 499d6b7b0cd8acda27d3f85f7cf4667e86b41d31fbd0a41f3591bb0551cd6a8a. BD author root-matched-density/binder-sensitive-output-density.md, SHA256 20249e59e3ec931c10828d5c1984a5f853d33cfeb95461f31706dd3501a27f84, with the complete independent review SHA256 6c606c5ca264f22248afd80cc1556e19b82cbb76c34fef40a727aa851fe14082. Published FO is blob 86757448b5cd6219ddf1c062a62f7247c12813b3 at commit 0521c6ce300193d6b20476b7a6943584afec9411. The complete self-contained Gaussian hypercontractive proof is now own input/matched-reference/hypercontractivity-source.md, blob 43a66640335142f6c5402a60740084592d9228d1, in batch 46. Its complete CH original and independent review are archived there with their exact earlier hashes; no CH labelled RH10 is used.

Root's earlier complete source reads and authorship are retained. FA1–FA8 are the new argument requiring a new independent review. FA9–FA19 explicitly recheck the strength hypotheses of the imported calculations; no source's small-strength theorem statement is silently expanded without those proofs. No numerical test is substituted for the analytical argument.
