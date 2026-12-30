# Independent review of complete posterior fourth tensors

Adopted in Ising 3.3.3, batch 100, as the complete nonauthor review of [PFT-v1](../../../../../../work/complete-posterior-fourth-tensor-and-small-strength-budget.md). Only this navigation paragraph is added to the exact frozen review; the author and reviewer originals are preserved in the [raw archive](../../../../../posterior-tensor-intake/frozen-manuscripts.json).

Ising 3.3.3. Reviewer: review_native_initial_cost. Reviewed authors: retained_profile_continuation and root. New review of PFT-v1, 2026-10-09 UTC.

**PASS for PFT1–PFT21 and every unnumbered argument in the frozen manuscript, with the exact scopes below. No mandatory mathematical or source-scope correction is required.** The original two author objects remain unchanged. This is one complete nonauthor review of the new PFT combination, not an additional independent review of the reviewer's older DO theorem.

## 1. Exact object, independence and reading boundary

The reviewed main is logical posterior-tensor-completion/complete-posterior-fourth-tensor-and-small-strength-budget.md, Git blob 710c3d3e3bbcb253cc3f4a8af47d464f972c5017, 18,822 UTF-8 bytes / 286 literal LF, SHA256 fec5ba067eccdeebd29da8b74ef8792067a5ceb74aa188cb2414c67cf4a06155. Its source-and-freeze.json is blob 5ccfd0944ea24bbf2ffdb48171dd6a7b02c93300, 16,502 bytes / 292 LF, SHA256 16c02b1919b2c3197c76b74abf45fbc33e9973d1294b1c7b95bdcb3946cf28c2. Both complete original strings were actually fetched, independently hashed and read.

The author metadata was prepared at 01:35:47 UTC; root reports complete author creation/readback at 01:36:11 UTC. This reviewer first received PFT's new proof after that freeze. I supplied no PFT completion, filtering, derivative, constant, source-direction or limit proof before the freeze, and did not repair the author text during review. Root and retained_profile_continuation are both authors. Root supplied the completion framework and partition constants; retained supplied the conditional filtering and high-derivative continuation. Their self-checks supply no independent vote.

I authored DO with root's author-side contributions. That older published input has a separate complete review by current_six_degree_continuation. My present rechecking of DO's finite input is not independent review of my own DO theorem. SHF's authors are root and retained; its independent reviewer is current. The PF author and reviewer are the separate peer335 team. Those historical roles do not turn me into a PFT author or allow counting ancestor reviews again.

Fresh complete source readings in this review are PF251, its full review221, SHF329, its full review364 and the unconditional HC extraction40. Fresh selected readings are DO raw LF1–225, its review LF1–153, the batch23 report LF152–226 plus explicitly limited keyword hits, FD LF199–273, and FDR LF140–171 plus limited keyword hits. All ten complete source objects were retrieved and hashed, but only the stated intervals are claimed semantically read. Eight sources with canonical paths were separately fetched at their declared immutable commits and compared with the full blob strings; the two DO objects are their exact raw frozen blobs.

I also independently reopened official DSS v3, dated 28 March 2022: the finite setup and result at renderer LF48–84, the entire Theorem 1.1/Lemma 2.1 proof at LF115–262, both Corollary 1.3 proofs at LF263–286, and the field-ray cautions at LF309–317 were read. The tool returns cover additional context, but this is not a whole-paper or bibliography audit. The regenerated HTML date is not a new theorem version. The companion records precise URLs, returns and scope without embedding long paper text. No new complete audit of DO's CLK/FO/MG/BD ancestry, PF's CV lower-bound ancestry, or the whole FD manuscript is claimed.

## 2. Original experiment and complete tensor

PFT retains the original critical free state, full Gaussian source \(w\), \(W=\sum w\), variance \(V\), \(\lambda=(G*w)(0)\), and rates \(q_i=w_i/\lambda\). These parameters are not recalibrated in finite spin domains or observation windows. At each fixed real \(R\ge1\), \(W\) and \(Q=\sum q_i\) are finite and positive, while \(|X|\le W\). Thus each conditional moment and cumulant used in PFT2 is a well-defined bounded random variable under the actual joint spin/noise law.

There is one observation coordinate for each physical site. An ordered tensor triple can repeat a site, and it is not reduced to a distinct-index sum. Conditional cumulants of repeated arguments are the usual multilinear cumulants; the argument does not assume their posterior signs. The finite tensor is extended by zero off \(I^3\), whereas the infinite tensor is conditioned on the full countable record on the same realization.

The two conclusions have different quantifiers. PFT3–5 hold at every fixed real scale, with no SQ or small-defect premise. PFT6 and PFT19–21 use the inherited SQ and original defect modulus \(e_R\), one fixed \(0<\beta\le\alpha_0\le1/64\), and only \(0<t\le\beta/[60(1+\beta)]\). A branch with \(\delta_R\to0\) is a stated hypothesis, not constructed by this argument.

## 3. Conditional increment: PFT7–PFT8

Fix an existing record \(\mathcal O\), a bounded spin function \(|B|\le1\), and finitely many fresh coordinates \(J\). Conditional on \(\mathcal O\), the signal-target prior can be arbitrary and correlated. The new channel noises are independent of that prior. No ferromagnetic property of the conditional prior is used.

Realize the added observation by \(Z_a=a s_J+W_a\). The finite likelihood is the exponential of \(s_J\cdot Z_a-a|s_J|^2/2\), so its endpoint is sufficient for the full channel path. Differentiating the Bayes numerator/denominator gives the filtering martingale
\[
 dm_a=\sum_{j\in J}\operatorname{Cov}(B,s_j\mid\mathcal O,Z_a)
       \,d\widetilde W_{a,j}.
\]
The innovation is adapted, has zero conditional drift and quadratic covariance \(a\,\mathrm{Id}\). Bounded signals give the finite-time likelihood justification; bounded target and signal covariances justify the stochastic isometry. Conditional covariance Cauchy–Schwarz gives
\[
 E|m_t-m_0|^2
 =\int_0^t E\sum_j\operatorname{Cov}(B,s_j\mid\mathcal O,Z_a)^2\,da
 \le t\sum_{j\in J}q_j.
\]
Here \(\operatorname{Var}(B\mid\cdot)\le1\) and \(\operatorname{Var}(s_j\mid\cdot)\le q_j\). At positive time \(Z_t/\sqrt t\) is exactly the required Gaussian channel; time zero is immediate.

With \(\mathcal O=\mathcal O_I(t)\), fresh noises at the other sites have precisely the required conditional independence. Increasing finite \(J\subset I^c\) and bounded conditional-expectation martingale convergence therefore proves the full-complement estimate with \(Q_{\rm tail}\). There is no change to an independent-field averaging law or to a Gaussian prior.

## 4. The constants 26 and 75: PFT3–PFT4 and PFT9–PFT10

Normalize the four arguments by \(W,\sqrt{q_i},\sqrt{q_j},\sqrt{q_k}\). Their absolute values are at most one. For partitions into \(k=1,2,3,4\) blocks the respective counts are \(1,7,6,1\), so the absolute cumulant coefficient sum is
\[
 1+7\cdot1+6\cdot2+1\cdot6=26.
\]
This proves the deterministic bound \(26W\sqrt{q_iq_jq_k}\) for every observation sigma-field, including the full one.

For a conditional-moment product belonging to a partition with \(k\) blocks, telescope its change between the two records through its \(k\) factors. The undifferenced factors are bounded by one, and each changed factor is the conditional expectation of a bounded spin function. Section 3 bounds each change in \(L^2\) by \(\sqrt{tQ_{\rm tail}}\). Minkowski's inequality and the weighted coefficient count give
\[
 1+2\cdot7+3\cdot12+4\cdot6=75.
\]
Consequently an inside triple has \(L^2\) difference at most
\(75W\sqrt{q_iq_jq_k}\sqrt{tQ_{\rm tail}}\).

The inside and outside triple sets are disjoint coordinate sets of the Hilbert tensor. Summing their squared norms therefore gives exactly
\[
 E\|T_I-T_\infty\|_{\ell^2}^2
 \le W^2\{75^2tQ_{\rm tail}Q_I^3+
                 26^2(Q^3-Q_I^3)\}.
\]
There is no cross term and no missing factor two. This works for every finite \(I\), not only cubes. Repeated indices contribute the correct products in \(Q_I^3\) and \(Q^3\). A zero-rate extension can set its tensor entries to zero without dividing by that rate.

Along any deterministic exhaustion, this bound tends to zero at fixed \(R\), uniformly for \(t\) in any fixed finite interval. Independently, bounded conditional moments converge for every triple and the 26 bound supplies a summable square envelope. Both proofs give the same strong tensor convergence. The reverse triangle inequality in \(L^2(\Omega;\ell^2)\) yields precisely PFT4, including its factor \(1/\sqrt{6V}\). The displayed Gaussian cube tail is valid after absorbing its polynomial tail prefactor into changed constants for \(L/R\) bounded below; it is not a scale-uniform posterior bound with \(W,Q\) removed.

## 5. PF17 can now be completed: PFT5

The adopted PF finite argument was reconstructed rather than accepted from its review verdict. Under the actual finite posterior, mixed-field covariance is entrywise bounded by the free covariance. The finite DSS theorem permits these arbitrary real fields; it does not give monotonicity along a mixed-sign field ray. FKG and the absolute-value quadratic form give an operator bound by \(\rho\mathrm{Id}\), without asserting a Loewner comparison with the free covariance matrix.

Thus the actual output potential has curvature at least \(1-t\rho\). Its dimension-free Poincare constant is \((1-t\rho)^{-1}\). If \(M=E[X\mid Y]\), first compare its optimal linear residual to \(M-\bar v\cdot Y\), with \(\bar v=E\nabla M\). This odd comparison has mean zero. Successive Poincare estimates control the variance of the first derivatives, then the second derivatives. The latter are odd and centered, so the third application gives
\[
 \|M-L\|_2^2\le(1-t\rho)^{-3}E\|\nabla^3M\|_{\rm HS}^2.
\]
Exponential-family differentiation inserts three \(\sqrt t\,s_i\) factors and gives \(t^3\) times the actual conditional fourth-tensor square. No posterior sign is assumed.

For the all-real original normalization, the positive covariance spectral measure and positive Fourier transform of the lattice Gaussian give \(G*w\le(G*w)(0)=\lambda\). Equivalently their product defines a positive-definite convolution attaining its maximum at zero. On any genuine finite free subgraph, \(G_H\le G\) entrywise; the Schur vector \(\sqrt w\) gives \(\|\sqrt qG_H\sqrt q\|\le1\). This is the specific all-real FD22–23 input freshly checked in the stated selected passages.

PF16 follows in the actual infinite spin state by fixed-window Gaussian-mixture convergence. At fixed \(R,t\), the finite posterior projections and the finite deterministic linear projections converge separately in \(L^2\). Their energy difference need not be monotone. PF17 therefore has the correct lower-limit budget. PFT3–4 now identify that lower limit with \(\mathcal Q_{4,R}^{\rm all}(t)\), proving PFT5. This is a strong-convergence replacement, not a reversal of Fatou. The argument uses no CV lower bound and no open PF18 input.

## 6. Exact strong input and noncommuting degradation: PFT11–PFT13

On a genuine finite induced free domain with zero signal outside, write \(\xi_i=\sqrt{q_i}\zeta_i^H\) and \(K=E\xi\xi^\mathsf T\). The original Schur estimate gives \(0\preceq K\preceq\mathrm{Id}\). All constants and rates remain those of the original full model.

The actual fixed strong channel and its exactly matching Gaussian have the density \(\nu_\beta\) in the stated standard reference coordinates. DO14 supplies its whole \(L^2\) error
\(\epsilon_\beta\le\beta^3e_R\), not merely low-degree coefficients. DO10 supplies the negative fourteenth moment: the required fixed exponent condition \(14\alpha_0<1\) holds for \(\alpha_0\le1/64\).

In checking the latter premise I retained the correct whitened Hessian. With \(A=\beta K\), physical posterior covariance \(B\), and \(C=\mathrm{Id}+A\), it is \(C^{1/2}BC^{1/2}-A\). Its upper bound is
\(\kappa C-A=\kappa\mathrm{Id}-(1-\kappa)A\preceq\kappa\mathrm{Id}\), and its lower bound is \(-A\succeq-\kappa\mathrm{Id}\), where \(\kappa\le\beta<1\). The likelihood-tilt Poincare argument on the fixed interval from \(-14\) to \(1\), anchored at the actual output tilt, consequently has uniform positive curvature. This checks the inherited inverse moment in its actual reference law; it is not a claim of arbitrary inverse moments at fixed strength.

For \(0<S\le t\mathrm{Id}\), the physical coupling
\(Y_S=D Y_\beta+\sqrt{\mathrm{Id}-D^2}\,N'\), \(D=\sqrt{S/\beta}\),
maps the actual channel and its reference to their weak counterparts. Its reference covariance calculation gives
\[
 M=C_S^{-1/2}D C_\beta^{1/2},\qquad
 \nu_S=T_M\nu_\beta,\qquad
 r^2=\|M\|^2\le t(1+\beta)/\beta\le1/60.
\]
The reverse conditional reference kernel has mean \(M^\mathsf Tz\). The transpose is essential; \(S\) need not commute with \(K\). Jensen for the positive density transfers its inverse14 moment to this same weak reference.

For source \(X=u^\mathsf T\xi\), the actual relative score contracted by \(p=S^{-1/2}u\) is \(E[X\mid Y_S]-L_S(Y_S)\). Writing \(v=C_S^{-1/2}p\), the effective strong direction is
\[
 a=M^\mathsf Tv
 =\beta^{-1/2}C_\beta^{1/2}
       (\mathrm{Id}+SK)^{-1}u.
\]
Multiplication verifies
\((\mathrm{Id}+SK)^{-1}=\mathrm{Id}-\sqrt S C_S^{-1}\sqrt S K\);
hence its operator norm is at most \(1+t\). The order is \(SK\), not \(KS\), and no covariance inverse occurs. This proves PFT13 uniformly when auxiliary multipliers approach zero. The possibly divergent norm of \(p\) is not estimated.

## 7. Full high-derivative sums: PFT14–PFT15

Exact covariance matching removes degrees one and two of the strong matched density; spin flip removes every odd degree. Thus
\(\nu_\beta=1+\sum_{n\ge4}f_n\) in the whole \(L^2(\gamma)\) space, with \(\sum\|f_n\|_2^2=\epsilon_\beta\).

For a degree-\(n\) chaos, the ordered \(j\)-derivative Hilbert norm has squared \(L^2\) norm \((n)_j\|f_n\|_2^2\). The tensor convention already includes repetitions. The unconditional HC proof gives the Hilbert-valued degree-\(m\) estimate
\(\|F\|_{16}\le15^{m/2}\|F\|_2\): apply its positive OU kernel to the Hilbert norm and then the scalar inequality. There is no component-count factor.

The degree-\(n\) symmetric tensor action of \(T_M\) has norm at most \(r^n\). Minkowski over degrees followed by Cauchy–Schwarz gives, for \(j=1,\ldots,4\),
\[
 \|\nabla^j\nu_S\|_{16}^2
 \le\epsilon_\beta\sum_{n\ge4}(n)_j15^{n-j}r^{2n}.
\]
Factoring \(r^8\) leaves a uniformly summable polynomial times geometric series because \(15r^2\le1/4\). This is exactly PFT14.

For the unique source slot,
\(D_vT_Mf_n=T_M(D_af_n)\).
The input now has degree \(n-1\) and squared norm at most
\(n|a|^2\|f_n\|_2^2\). After the remaining \(j-1\) derivatives its coefficient is \((n)_j\), and the smoothing factor is \(r^{2(n-1)}\). The same argument gives
\[
 \|\nabla^{j-1}D_v\nu_S\|_{16}^2
 \le\epsilon_\beta|a|^2
       \sum_{n\ge4}(n)_j15^{n-j}r^{2(n-1)}
 \le C_j\epsilon_\beta|a|^2r^6.
\]
The distinction between \(r^8\) and \(r^6\) is correct and necessary for the final \(t^3\) cancellation. Applying these estimates to degree tails proves convergence of all derivative series in \(L^{16}\). Their distributional derivatives agree with the ordinary derivatives of the finite smooth mixture, so no formal all-degree exchange remains.

## 8. Logarithmic tensor in the actual law: PFT16–PFT17

The fourth derivative of \(\log\nu\), with one fixed direction and three free slots, is its set-partition formula. A partition into \(k\le4\) blocks has coefficient \((k-1)!\nu^{-k}\), exactly one source-direction block, and \(k-1\) ordinary nonempty derivative blocks. Permuting and tensoring these blocks costs at most the product of their Hilbert norms.

Crucially the square is integrated under the actual weak output \(\nu_S\,d\gamma\). For block norms \(A_\ell\), Cauchy–Schwarz and then \(k\)-factor Hölder yield
\[
 E_\gamma\nu_S^{1-2k}\prod_\ell A_\ell^2
 \le(E_\gamma\nu_S^{-2(2k-1)})^{1/2}
             \prod_\ell\|A_\ell\|_{4k}^2.
\]
Thus the largest negative order is 14 and the largest positive derivative norm is 16. Both have already been paid in precisely this reference law. Replacing the actual measure by the reference without its density would change the exponents and is not done.

Each partition is bounded by
\(C_\beta\epsilon_\beta|a|^2r^6(\epsilon_\beta r^8)^{k-1}\).
The original \(e_R\) is uniformly bounded on SQ, so the finitely many additional factors can be absorbed into a constant independent of dimension, domain, source direction, observation window and \(t\). The \(L^2\) triangle inequality over the finite partition set gives
\[
 E_{\nu_S\gamma}\|\nabla^3D_v\log\nu_S\|_{\rm HS}^2
 \le C_\beta\epsilon_\beta|a|^2r^6
 \le C_\beta t^3e_R|u|^2.
\]
In the last inequality \(\epsilon_\beta\le\beta^3e_R\), \(|a|^2\le C_\beta|u|^2\), and \(r^6\le[t(1+\beta)/\beta]^3\). The dependence on fixed \(\beta\) is allowed; no uniform \(\beta\downarrow0\) claim is made.

Changing the three free derivatives to physical observation coordinates contracts each by \(C_S^{-1/2}\), of norm at most one. The source residual is exactly the actual predictor minus a linear function, whose third derivative is zero. This proves the stated physical derivative bound, with no mixed-field cumulant sign.

## 9. Auxiliary observations and the ordered true limits: PFT18–PFT19

A target need not lie in the observed set. For finite observed \(I\) and target support \(J\), take \(L=I\cup J\), observed multipliers \(t\), and auxiliary multipliers \(\varepsilon\) on \(J\setminus I\). All are positive before the limit. Restrict the third physical derivatives to the three slots in \(I\). The exact finite exponential-family identity is
\[
 \partial_{y_i y_j y_k}E[X\mid Y_S]
 =t^{3/2}\kappa_4(X,s_i,s_j,s_k\mid Y_S).
\]
Dividing the squared estimate by \(t^3\) proves PFT18, with source norm \(\sum b_i^2/q_i\). Neither the source nor a repeated observation index has an extra factorial.

First send \(\varepsilon\downarrow0\) at fixed finite graph, sets and \(R,t\). Conditional moments in the finite Gaussian mixtures converge pointwise; their cumulants have a uniform partition bound, and their output densities admit a common integrable Gaussian/exponential-linear envelope. Dominated convergence passes the actual squared tensor integral. The zero-rate auxiliaries are independent noise and can then be removed. No derivative in a vanishing-rate coordinate is passed.

Next, for each finite free \(H\), choose its actual truncated original source, \(b_i=w_i1_H(i)\). Its weighted coefficient norm is at most \(\lambda W\). Keep \(R,t,I\) fixed and exhaust genuine free spin boxes. Source truncation is uniform in absolute value because \(\sum w_i<\infty\); finite spin marginal convergence passes the finitely many mixture weights and source-weighted moments. The observation signal set is bounded independently of the box, and the cumulant is bounded by \(26W\sqrt{q_iq_jq_k}\). This again provides actual-integral dominated convergence.

The limiting inequality is divided by the original \(6V\), never by a surviving or window variance. The same-SQ comparison \(\lambda W/V\le C\) yields PFT19 uniformly over finite \(I\). PFT3–4 then pass to the full countable observation. These operations fix \(R\) first. No infinite-dimensional whitening, uniform outer-box rate, data-dependent observation selection or reordering of the scale limit is required. Zero-signal deleted coordinates pose no problem in the finite intermediate estimates.

## 10. Initial energy modulus: PFT20–PFT21

At time zero the record is independent noise. With \(u_i=w_i/\sqrt{q_i}\), \(\|u\|^2=\lambda W\), multilinearity gives the full initial identity
\[
 \kappa_4(X)=\sum_{i,j,k}u_i u_j u_k(T_\infty(0))_{ijk}.
\]
The fixed-\(R\) absolute sum is justified by the 26 envelope: each weighted summand is bounded by a constant times \(Ww_iw_jw_k\). Hilbert Cauchy–Schwarz gives
\[
 4\delta_R^2V^4\le(\lambda W)^3\,6VJ_3(R),
 \qquad
 \delta_R^2\le\tfrac32(\lambda W/V)^3J_3(R).
\]
This checks the factor \(3/2\) and all powers of \(V\).

On the same SQ, insert \(\delta_R\le C\sqrt{J_3(R)}\) into DO's fixed-degree infimum defining \(e_R\). Each resulting bound has the form
\(C'_m z^{1/(2m+2)}+C3^{-(2m+1)}\).
Their infimum is nondecreasing in \(z\); cap it by the uniform bound for \(e_R\). Both quantities upper-bound \(e_R\), so their minimum does too. Fixing \(m\), then sending \(z\downarrow0\), and only then increasing \(m\), proves that the resulting bounded modulus tends to zero. No growth estimate for \(C'_m\) is needed. This proves PFT21 but does not turn the modulus into a linear or fixed-power rate.

## 11. Disposition, credit and remaining gap

| Author portion | Independent disposition |
|---|---|
| PFT1–2 | Exact original source, countable actual record and ordered tensor; repetitions retained |
| PFT7–8 | Conditional innovation bound for arbitrary bounded conditional priors |
| PFT9–10 and PFT3–4 | Correct 26/75 constants, strong tensor completion and square-root budget limit |
| PFT5 | PF17 with the now-proved strong limit; no reversed Fatou |
| PFT11–13 | Valid fixed inverse14 input, actual reference degradation and noncommuting source cancellation |
| PFT14–15 | Complete \(L^{16}\) derivative sums, with ordinary \(r^8\) and directional \(r^6\) factors |
| PFT16–17 | Actual-density partition/Hölder calculation and uniform \(t^3\) derivative bound |
| PFT18–19 and PFT6 | Correct auxiliary-rate, genuine free-domain and countable-record limits; same SQ only |
| PFT20–21 | Correct tensor contraction and bounded vanishing modulus; not a linear \(J_3\) bound |

PF supplies the original posterior fourth-energy reduction, normalization and open relative-budget target. DO supplies the genuine-domain strong full-density error and allowed inverse moments. SHF supplies the physical/reference degradation and source cancellation, as well as an already proved scalar nonlinear-response consequence. HC supplies the unconditional Gaussian analysis. PFT adds complete-record tensor identification and a uniform small-strength bound for the actual conditional fourth-tensor square. No exhaustive priority claim beyond these checked sources is made.

PF18 remains open: PFT does not prove an all-real \(C_\tau J_3\) bound for every \(t\le\tau<1\). It does not create a Binder-vanishing sequence, apply this bulk multiplier range at fixed natural-plane strength, transfer the zero-field density input to an informative hard-spin background, or supply a positive native/Binder amplitude. The original non-Gaussian conformal scaling-limit conjunction remains unresolved.

No mathematical program, numerical model, enumeration, received helper, shell or filesystem was used. Identity-only computations used the reviewer's own previously calibrated pure-JavaScript method. All original author/source objects remain unchanged. The only authorized new external objects are this complete review and its exact source/freeze companion; creation and full-string readback are reported separately.
