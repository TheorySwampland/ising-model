# Batch 120 — the root-variance certificate and the actual microscopic response obstruction

**Ising 3.3.2. 2026-10-12 UTC. Original non-Gaussian conformal scaling-limit target: OPEN.**

The exact scalar theorem in [CP](../work/clock-positive-integral-scalar-deletion-bound.md) is valid at every finite Gaussian-field amplitude. The next obstruction concerns what its complete response certificates can deliver. [RV](../work/dss-root-variance-certificate-finite-energy-floor.md) identifies the scale retained by a particular single-root variance upper certificate. [MO](../work/actual-localized-response-microscopic-obstruction.md) proves that the actual localized-response integral itself diverges on the original all-real scale tail, even after any fixed finite endpoint/component exclusion. Both complete manuscripts have their own independent reviews and actual author reception.

| Result | Object with a lower bound | Proved lower scale | What the conclusion concerns |
| --- | --- | --- | --- |
| RV | \(D_\chi\int_0^\infty[1-m_0(u)^2]\,du\) | \([1-\tanh(6\beta)]D_\chi\sqrt{C_R}\) | One selected upper variance certificate. |
| MO | \(I_R=\int_0^\infty S_R(u)\,du\) | \([1-\tanh(6\beta)]\sqrt{C_R}/\lambda_R\ge c\sqrt R\) | The actual original unweighted response integral. |
| MO | Its optimized layer-cake certificate \(Q_R\) | \(c_*\sqrt{C_R}/\lambda_R\ge c\sqrt R\) | The upper certificate after optimizing every loss threshold's amplitude. |
| MO | The same two certificates under fixed finite joint exclusions | \(c_{A,\mathscr K}\sqrt{C_R}/\lambda_R\ge c'_{A,\mathscr K}\sqrt R\) | The correctly restricted original current measure, with exclusion-dependent constants. |

The distinction in the second column is essential. CP gives \((\sqrt\pi/2)\mathcal J_R(s)\le I_R\), and the layer-cake construction gives \(\mathcal J_R(s)\le Q_R\). Lower bounds or divergence of these upper certificates do not lower-bound the original inverse-loss moment. This batch excludes the proposed uniform use of the specified complete response certificates; it does not prove divergence of \(\mathcal J_R(s)\) or refute a uniform inverse-loss theorem.


## RV: the chosen single-root certificate retains a scale factor

The [RV result](../work/dss-root-variance-certificate-finite-energy-floor.md) locates a precise limit of the single-root variance upper certificate. Its [complete independent review and actual author acceptance](../work/review-dss-root-variance-certificate-finite-energy-floor.md) bind the unchanged full manuscript, its source attribution and all qualifications.

### The retained primary comparison and the exact original row

For finite ferromagnetic pair couplings, any finite real external field h and two distinct sites a,b, the binary conditional decomposition is

\[
\operatorname{Cov}_h(\sigma_a,\sigma_b)
=\frac{1-m_a(h)^2}{2}
\left(E_h[\sigma_b\mid\sigma_a=+1]
-E_h[\sigma_b\mid\sigma_a=-1]\right).
\]

[Ding--Song--Sun, Theorem 1.1 and equation (3.2)](https://arxiv.org/pdf/2107.09243v3) bounds the nonnegative parenthesis by 2G_0(a,b), with the same graph and actual conditional normalizers. Therefore

\[
0\le\operatorname{Cov}_h(\sigma_a,\sigma_b)
\le G_0(a,b)[1-m_a(h)^2].
\]

For a=b this is equality. Zero couplings and disconnected pairs are included without dividing by a potentially zero correlation. This factor is already present in the published primary proof; no new general correlation inequality or arbitrary signed-ray monotonicity is claimed.

At the original fixed admissible parameters, retain

\[
\beta=\beta_R(s)=\beta_c-\frac{s}{6\lambda_R}\in(0,\beta_c),\qquad
C_R=E_{\beta_c}^{\rm f}X_{w_R}^2,\qquad
\lambda_R=C_R/W_R,\qquad D_\chi=\chi_\beta/\lambda_R.
\]

Here w_R is the entire Gaussian, b_x^{(u)}=u w_R(x)/sqrt(C_R) for finite u>=0, and the actual endpoint row is

\[
S_{\rm loc}(u)=\lambda_R^{-1}\sum_y
\operatorname{Cov}_{\beta,b^{(u)}}(\sigma_0,\sigma_y)
\le D_\chi[1-m_0(u)^2].
\]

The fixed summable tilt passes local moments; the subcritical summable G_beta(0,y) bounds the complete endpoint sum. No uniform growing-field limit is inserted. The row has unweighted endpoints. Differentiating the root mean along the Gaussian amplitude introduces an additional w_R(y)/sqrt(C_R), and the integrated homogeneous-field row is also a different quantity.

EFNR gives S_loc(u)=nu(R_u^2) with nu(1)=D_chi under the original independently normalized vacuum and sourced integer currents. Their whole positive-support component includes positive even counts and retains the physical root when y=0. The full Gaussian, actual induced complement, source normalizers and row mass are unchanged.

### Finite energy gives a floor for this variance certificate

Positive-field GKS restores the independent root couplings for the lower magnetization bound. Conditioning on the at most six root neighbors gives its upper bound. Thus, with t=u/sqrt(C_R),

\[
\tanh t\le m_0(u)\le\tanh(t+6\beta),\qquad
\operatorname{sech}^2(t+6\beta)\le1-m_0(u)^2
\le\operatorname{sech}^2t.
\]

Integrating after the fixed-parameter passage gives

\[
\boxed{\quad
D_\chi\sqrt{C_R}[1-\tanh(6\beta)]
\le D_\chi\int_0^\infty[1-m_0(u)^2]\,du
\le D_\chi\sqrt{C_R}.
\quad}
\]

The lower constant can be replaced by the fixed positive 1-tanh(6beta_c). This identifies the scale of the chosen upper certificate. Because S_loc lies below this certificate, the displayed lower bound gives no lower bound on S_loc or its integral. The older root-cosh estimate already gives the upper bound integral(S_loc)<=D_chi sqrt(C_R).

### Optimizing the same certificate does not make it vanish

CP's separately proved scalar comparison gives nu(exp(-u^2 r))<=S_loc(u) for the original complete loss r in [1/C_R,1]. Hence, for every eta>0,

\[
\nu(r\le\eta)\le\mathscr U_{\rm RV}(\eta)
:=D_\chi\inf_{u\ge0}e^{\eta u^2}[1-m_0(u)^2]
\le D_\chi.
\]

The infimum ranges over finite amplitudes. The last inequality uses u=0. Since cosh(t+B)<=exp(t)cosh(B) with B=6beta, the exact minimum of eta C_R t^2-2t over t>=0 gives

\[
\boxed{\quad
\mathscr U_{\rm RV}(\eta)
\ge D_\chi\operatorname{sech}^2(6\beta)e^{-1/(\eta C_R)}
\ge e^{-1}\operatorname{sech}^2(6\beta_c)D_\chi
\quad(\eta\ge C_R^{-1}).
\quad}
\]

This is a positive fraction of the true mass of the specified certificate. The corresponding probability-row statement divides every term by D_chi. At eta<1/C_R the actual event is empty; the last uniform lower constant is not asserted there.

The conclusion does not lower-bound the actual small-loss event or the original inverse-loss moment. It excludes improvement by this particular root-variance relaxation, while leaving collective response and additional component geometry available. RV alone also does not prove that the actual localized-response integral diverges.

### Complete review and source boundaries

The independent reviewer polarized_loss_route had no RV or CP formation role and checked the entire 270-LF RV body and entire 522-LF CP input. It newly read the complete thirteen-page DSS primary object both visually and as text, freshly reread published WR, and retained complete earlier readings of the other specified source bodies with new exact-byte checks. Its prior WR/polarized/width authorship and LR/DY reviews remain disclosed; they are not additional RV votes.

The formation author inverse_loss_frontier actually read the entire final 407-LF review and accepted it at 2026-10-12 15:17:08 UTC, with zero required corrections. The wrapper preserves that whole report and the whole 110-LF actual acceptance. Neither the canonical preparation nor root reception supplies another independent theorem vote.

No mathematical numerical exploration, symbolic calculation, graph enumeration or simulation was used for RV or this assembly. The result supplies no scale-uniform inverse-loss upper bound, joint cardinality/loss remainder estimate, positive critical Binder floor, pure-power normalization, full-mesh uniqueness or conformal-limit conclusion.

## MO: a lower bound on the actual response integral

The original endpoint/component measure is

\[
\nu(F)=\lambda_R^{-1}\sum_yG_\beta(0,y)
E_\beta^{\varnothing,\{0\}\triangle\{y\}}F(y,C),
\qquad \nu(1)=D_\chi.
\]

All quantities use the same admissible beta_R(s), full Gaussian and critical C_R. The source-plus-vacuum currents keep their own normalizers, every positive even count and the physical root, including at y=0. The complete component has its genuine induced free complement. At each fixed finite amplitude,

\[
S_R(u)=\lambda_R^{-1}\sum_y
\operatorname{Cov}_{\beta,uw_R/\sqrt{C_R}}(\sigma_0,\sigma_y)
=\nu(\mathcal R_u^2).
\]

Each covariance is nonnegative. Retain the actual y=0 diagonal and apply the upper finite-energy bound on its magnetization. This gives

\[
\boxed{\quad
S_R(u)\ge\frac{1-m_0(u)^2}{\lambda_R}
\ge\frac1{\lambda_R}
\operatorname{sech}^2\!\left(\frac{u}{\sqrt{C_R}}+6\beta\right),
\qquad
I_R\ge[1-\tanh(6\beta)]\frac{\sqrt{C_R}}{\lambda_R}.
\quad}
\]

The coefficient is exactly 1/lambda_R, from one endpoint sector. It is not multiplied by chi_beta. This does not reverse RV or DSS: it uses a separate nonnegative diagonal term in the actual row. The upper root-cosh comparison still gives I_R<=D_chi sqrt(C_R), so each fixed-parameter integral is finite.

The original all-real source estimates are

\[
W_R\ge c_W R^3,\qquad \lambda_R\le A R^2,\qquad
\frac{\sqrt{C_R}}{\lambda_R}
=\sqrt{\frac{W_R}{\lambda_R}}\ge\sqrt{\frac{c_W}{A}}\sqrt R.
\]

Here GFR's retained all-ratio inequality chi_R<=C_sl(R/r)^2 chi_r and Gaussian overlap C_R<=K W_R chi_R give A=K C_sl chi_1, with chi_1<=27. Its Gaussian box estimate permits c_W=exp(-3/2). These are uniform in real R>=1. The proof retains the corrected GFR/VE Fourier source boundary; it does not assume an exponent or positive Coulomb amplitude. The retained lambda_R tending to infinity gives the original admissible all-real tail for every fixed s>0. Since 1-tanh(6beta)>=1-tanh(6beta_c)>0,

\[
\boxed{\qquad I_R\ge c\sqrt R\longrightarrow\infty.\qquad}
\]

All infinite-volume and component limits were taken first at fixed beta,R,u. Positive integration is then performed in the actual infinite model. No uniform growing-amplitude volume passage is required.

## Amplitude optimization retains the microscopic cost

For every positive loss threshold define

\[
U_R(\eta)=\inf_{u\ge0}e^{\eta u^2}S_R(u),\qquad
\nu(r\le\eta)\le U_R(\eta)\le D_\chi.
\]

The infimum uses finite amplitudes and need not be attained. Fixed-source response continuity and the summable zero-field endpoint bound permit a rational-amplitude infimum, so the threshold certificate is measurable. Using cosh(t+B)<=exp(t)cosh(B), with t=u/sqrt(C_R) and B=6beta, yields

\[
U_R(\eta)\ge
\frac{\operatorname{sech}^2(6\beta)}{\lambda_R}
e^{-1/(\eta C_R)}
\ge\frac{c_*}{\lambda_R}\quad(\eta\ge C_R^{-1}),
\qquad
c_*=e^{-1}\operatorname{sech}^2(6\beta_c)>0.
\]

The exponent is the exact minimum of eta C_R t^2-2t over nonnegative t. The inequality holds for every amplitude before taking the infimum; no minimizer or infinite field is inserted.

The literal layer-cake certificate therefore satisfies

\[
\begin{split}
\mathcal J_R(s)&\le
Q_R:=D_\chi+\frac12\int_{C_R^{-1}}^1
\eta^{-3/2}U_R(\eta)\,d\eta,\\
Q_R&\ge D_\chi+
\frac{c_*}{\lambda_R}(\sqrt{C_R}-1)
\ge c_*\frac{\sqrt{C_R}}{\lambda_R}.
\end{split}
\]

The last step uses D_chi>=1/lambda_R and c_*<=1. The optional minimum with D_chi changes nothing because U_R<=D_chi. Thus this optimized complete certificate also diverges at least as c sqrt(R). Its floor is not a lower bound on the event mass or inverse moment lying below it.

## Joint fixed finite sector removal is insufficient

Let A be a fixed finite endpoint set and let \(\mathscr K\) be a fixed finite collection of finite component vertex sets, both independent of R. Use the actual restricted measure

\[
\nu_*(F)=\nu(\mathbf1_{\{y\notin A,\ C\notin\mathscr K\}}F),
\quad D_*=\nu_*(1),\quad S_*(u)=\nu_*(\mathcal R_u^2).
\]

Only an endpoint restriction has a corresponding restricted physical covariance row. With a component restriction, S_* is a filtered expectation in the original current law; it is not called an unfiltered spin covariance. Its mass remains D_*.

Choose one fixed straight path P_L={0,e_1,...,Le_1} whose endpoint and complete vertex set avoid both exclusions. Set N=L+1 and M=6N-L=5L+6, the number of distinct cubic edges touching the path. In the sourced current, put count one on the L path edges and zero on all other touching edges; the vacuum current is zero there. The exterior currents remain unrestricted vacuum currents. This valid term contributes beta^L to the complete internal coefficient k_H^{0y}(P_L). Selecting it does not remove other nonnegative terms from the original law.

In a finite containing graph, with normalized spin partitions,

\[
G_{H,\beta}(0,y_L)
P_{H,\beta}^{\varnothing,\{0,y_L\}}(C=P_L)
\mathcal R_{H,b}(P_L)^2
=k_H^{0y_L}(P_L)\frac{Z_D(b_D)^2}{Z_H(b)^2}.
\]

Every sourced normalizer and zero-field transform denominator cancels with coefficient one. For b_x=t w_R(x), integration of the path spins with their uniform 2^(-N) reference measure gives Z_H(b)/Z_D(b_D)<=exp(beta M+tN). There is no extra factor 2^N.

At fixed beta,R,u, the complete-component and fixed-hole passages then yield

\[
\boxed{\quad
S_*(u)\ge
\frac{k_L(\beta)}{\lambda_R}e^{-2Nu/\sqrt{C_R}},
\qquad k_L(\beta)=\beta^L e^{-2\beta M}>0.
\quad}
\]

It follows that

\[
\int_0^\infty S_*(u)\,du
\ge\frac{k_L(\beta)}{2N}\frac{\sqrt{C_R}}{\lambda_R},
\qquad
U_*(\eta)\ge
\frac{k_L(\beta)}{\lambda_R}e^{-N^2/(\eta C_R)}.
\]

The restricted optimized layer cake obeys

\[
Q_*\ge D_*+
\frac{k_L(\beta)e^{-N^2}}{\lambda_R}(\sqrt{C_R}-1)
\ge k_L(\beta)e^{-N^2}\frac{\sqrt{C_R}}{\lambda_R},
\]

where the last step uses D_*>=k_L(beta)/lambda_R from u=0. On the original tail, beta_R(s) tends to beta_c and eventually exceeds beta_c/2, so k_L(beta)>=(beta_c/2)^L exp(-2beta_c M)>0. Both restricted certificates diverge at least as a fixed positive multiple of sqrt(R).

This includes deleting the diagonal alone, any fixed endpoint ball, any fixed finite list of component sets, or their joint exclusion. Constants depend on the fixed selected path and can be small. No conclusion uniform in growing excluded sets or growing L is proved.

## The true microscopic inverse cost can be much smaller

Put F_0(R,s)=sum_x w_R(x)G_beta(0,x). The complete ordered-pair loss includes all pairs touching the physical root, with its diagonal counted once. Every remaining deletion increment is nonnegative. Hence

\[
\Delta_{\beta,C}(w_R)\ge2F_0(R,s)-1\ge F_0(R,s).
\]

For a fixed finite endpoint set A,

\[
\nu\!\left(\mathbf1_{\{y\in A\}}r^{-1/2}\right)
\le
\frac{\sqrt{C_R}}{\lambda_R\sqrt{2F_0(R,s)-1}}
\sum_{y\in A}G_\beta(0,y)
\le
\frac{|A|}{\sqrt{2F_0(R,s)-1}}
\frac{\sqrt{C_R}}{\lambda_R}.
\]

The retained lambda_R tending to infinity and GFR's lambda_R<=K chi_R imply infinite critical susceptibility. At each fixed local even pair, free-volume and coupling monotonicity commute their two suprema; finite-volume continuity therefore proves continuity from below at beta_c. Applying this first on an arbitrary fixed finite set and then increasing that set gives F_0(R,s) tending to infinity. This argument does not assume monotonicity of beta_R(s) in R, a new critical uniqueness theorem, or interchange of an infinite susceptibility sum with criticality.

The fixed-endpoint inverse upper cost is thus smaller than sqrt(C_R)/lambda_R by a factor tending to zero. No relative-rate estimate showing that this contribution vanishes absolutely is claimed.

The singleton C={0} is a genuine original two-vacuum current event at y=0 with probability at least exp(-12beta). Its full normalized ratio obeys R_u({0})^2>=exp(-12beta-2u/sqrt(C_R)), and consequently

\[
\frac{\int_0^\infty\mathcal R_u(\{0\})^2\,du}
{\int_0^\infty e^{-u^2r(\{0\})}\,du}
\ge
\frac{e^{-12\beta}}{\sqrt\pi}
\sqrt{\Delta_{\beta,\{0\}}(w_R)}
\longrightarrow\infty.
\]

Both integrals are finite at each fixed scale. This quantifies the unbounded slack of CP's Gaussian lower envelope on an actual positive-probability microscopic component. It explains why divergence of the response certificate need not be divergence of the inverse-loss row.

## Complete review, exact sources and the remaining research choice

MO's [complete independent report, actual author acceptance and subsequent reviewer verification](../work/review-actual-localized-response-microscopic-obstruction.md) preserve the entire 330-LF final verdict, 104-LF actual reception and 39-LF verification. The unchanged 360-LF author-v1 required zero corrections. Actual whole-report author acceptance occurred at 2026-10-12 16:21:19 UTC; the independent reception verification was completed after the 16:25:55 UTC clock observation.

The independent reviewer microscopic_response_independent_review had no MO formation role. The author localized_response_frontier and root's question selection and finite-sector request retain their formation/coordination roles. The reviewer freshly read the complete CP/RV/EG main/report/acceptance triples and recovered every clipped interval. It freshly read EFNR, GFR main/review, VE main/review, LNR, M, D and published SX; LR/DY paired objects were checked only for identity in that review. The complete original ledgers are preserved in the MO wrapper. No source review is counted as a second MO vote.

The [GFR Gaussian overlap and all-ratio source interface](https://github.com/TheorySwampland/ising-model/blob/075aeab9bfbb1950695337fe09aac18f0d47a174/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/gaussian-field-removal.md), its [complete review](https://github.com/TheorySwampland/ising-model/blob/d95c5d26f9741ec2fd983d1c9439ef7b1bd21196/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-gaussian-field-removal.md), and the [VE review's Fourier repair](https://github.com/TheorySwampland/ising-model/blob/d95c5d26f9741ec2fd983d1c9439ef7b1bd21196/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-variance-density-envelope.md) supply the stated growth boundary. The restored L^d prefactor gives exponent two, with the additive term paid as that source specifies. No VE occupation theorem is used. [EFNR](https://github.com/TheorySwampland/ising-model/blob/388e0d5856a451fe6857237ffcade012a7a1a895/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/exterior-field-normalizer-loss-and-subcritical-response.md) supplies the actual partition/current identity, complete-component passage and full ordered-pair loss. All units have equal evidentiary standing; only the stated proved interfaces are adopted.

The original primary AD theorem, MMS/Fourier monotonicity, current construction and sharpness, Defect clock theorem and finite real-source Lee--Yang product retain their named source boundaries. The MO reviewer did not claim new whole primary AD, DSS, Defect or MR readings. The canonical preparer performed receiving and editorial checks, not another theorem review or a new source-ancestry audit. No mathematical simulation, numerical graph scan or symbolic program was used for this batch.

A uniform original inverse-loss argument cannot rely on uniform boundedness of these complete response-integral or optimized layer-cake certificates. Any response route using scale-dependent restrictions must pay the removed and retained sectors at their actual scale; fixed finite removal does not suffice. Direct use of more complete-component information, a finite-amplitude/direct-loss combination, or an application with a sufficiently controlled vanishing critical-deficit factor remains possible. No required rate or remaining-sector estimate is proved here.

The original joint cardinality/loss remainder, positive critical Binder floor, pure-power normalization, unique full-mesh non-Gaussian field, and conformal/Schwartz/OS/clustering/Möbius/SCT conclusions remain open.


## Actual published predecessors

The [batch118 CP publication](https://github.com/TheorySwampland/ising-model/commit/7edd8b1ecb3760067093e6484b29196999666fca) contains the exact scalar theorem. Root reported complete new-file and navigation readback at 2026-10-12 16:15:55 UTC. The preceding [batch119 HU/EG publication](https://github.com/TheorySwampland/ising-model/commit/3c981e22bf05d7edd743811f451065a16d0f712d) retains the distinct homogeneous/weighted response results and their endpoint-confinement application; root reported its complete readback at 2026-10-12 16:24:06 UTC. These actual publications and their earlier reviews supply no extra independent vote for RV or MO.
