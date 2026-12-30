# Independent review: raw and complete-quotient source information

Adopted in Ising 3.3.3 batch98 for the [RQS manuscript](raw-quotient-source-information-separation.md). This is retained_profile_continuation's complete nonauthor review of the new RQS application; ancestor roles are preserved. Only this navigation was inserted. See the [adoption report](../../../../../../output/continuation-raw-quotient-separation-2026-10-09.md), [source audit](../../../../../raw-quotient-source-audit.md) and [exact originals](../../../../../raw-quotient-intake/frozen-manuscripts.json).

Unit Ising 3.3.3. Reviewer: retained_profile_continuation. 2026-10-09 UTC. **PASS for all RQS1–RQS24 and the unnumbered constructions, limit passages and scope claims; no mandatory mathematical or scope corrections.** This is a complete nonauthor review of RQS, not a new certification of every ancestor. The original non-Gaussian conformal-limit problem remains open.

The exact reviewed author main is cb2a70de0c8e55c2d944df052461f1e3f6e4ae9c, 19,317 UTF-8 bytes / 255 LF, SHA256 e31674a1e3a565890515eead976a741e9df24cd73329abc796bebb5aa0978b04. The exact author metadata is dd20a657d4178586c3b23c6862cf8b2c74410cbd, 20,403 bytes / 329 LF, SHA256 75b8e0891c0d45ab9570625d439a3b09f1726b2032fa9bb95127ad8a543d0c3d. Both full objects were read and independently matched in all four identity fields. Both remain unchanged.

The authors are current_six_degree_continuation and root. Root supplied substantive source-experiment and test ideas, so root is not an independent reviewer. My first complete retrieval of the two new objects occurred at 2026-10-09 00:43:01 UTC, after the reported final two-object freeze/readback at 00:41:55 UTC. I had neither read their uncompleted proof nor supplied a proof step or repair. I authored the older QNB and QAB theorems and independently reviewed RLS, PAI, QPI and NDT. Those historical roles are disclosed, not recast as new ancestor votes. RQS uses those earlier results as stated inputs; I independently reconstruct the new application and its interfaces below.

## 1. Original law and the natural rate: RQS1–RQS5

Fix R first in the original critical free state. The full Gaussian source w(s,u)=g_s zeta_u is nonnegative and summable, so X is bounded at this fixed R, V is finite, and V>0. The two replicas are independent before source weighting. Their source sums use the same coefficients and the same V. No allocation, source-current, Gaussian-spin or truncated-source prior is substituted.

The plane operator has an elementary genuine construction. The random vector v_u=sqrt(zeta_u) sigma_(0,u) has deterministic squared norm W2. Its covariance E(v tensor v) is positive trace class, has trace W2, and has positive norm Lambda. Its quadratic form on sqrt(zeta) is K0, hence K0<=Lambda W2. Translation invariance makes EA_s^2=K0. Covariance Cauchy–Schwarz then gives
\[
 V=\sum_{s,t}g_sg_t E(A_sA_t)\le W_1^2K_0\le W_1^2\Lambda W_2.
\]
This is a statement in the infinite original state, not an assertion that a finite free box is translation invariant.

On plane s the restricted source weight is g_s zeta. Its weighted covariance operator is multiplied by g_s, so its norm is g_s Lambda. Since g_s>0, the natural rate is zeta_u/Lambda, with no remaining g_s. This verifies the normalization in both the estimator and the quotient comparison. The RLS3/PC/NP scale comparisons are inherited only on the existing SQ: V is comparable to R^3 lambda_R, Lambda to lambda_R/R, and lambda_R>=cR^(3/2). They imply D_R<=D_* and Lambda>=c sqrt(R) there. Nothing in this proof extends those comparisons to every real radius or assumes Binder-defect collapse.

The two physical records share one ordered IID height list. Every copied coordinate has independent noise, including distinct copies at the same physical site. Conditional on the spin fields and heights there is no copying of a new spin configuration. The spaces of heights and observations are standard Borel countable products; the displayed observation sigma-fields can therefore be represented by actual measurable record variables and Markov kernels. The quotient map keeps both magnitudes, the product sign, every copied label and exactly the same heights.

## 2. Actual two-source probability measures: RQS6–RQS9

Under the base product law, Ex=Ex'=0, Ex^2=Ex'^2=1 and E(xx')=0. Therefore h_plus=(x+x')^2/2 and h_minus=(x-x')^2/2 are nonnegative mean-one densities. The same spin-independent location and noise kernels are used under both. Weighting the spins cannot change the marginal height distribution.

For any of the records, conditional expectation gives its two densities relative to its base output law:
\[
 E[h_\pm\mid\mathcal O]
 =m_{\mathcal O}\pm d_{\mathcal O},\qquad
 m_{\mathcal O}=E[(x^2+x'^2)/2\mid\mathcal O],\quad
 d_{\mathcal O}=E[xx'\mid\mathcal O].
\]
The pointwise inequality 2|xx'|<=x^2+x'^2 proves |d_O|<=m_O and Em_O=1. With TV equal to one half the density L1 distance, the difference of the two densities is 2d_O, so TV=E|d_O| exactly. There is no missing factor two.

Under the equal binary hypothesis prior, the mixture output density is m_O. Bayes' formula gives posterior label mean d_O/m_O where m_O>0. The set m_O=0 also has d_O=0 and has zero mixture mass. Thus the actual squared posterior energy is
\[
 \Theta_{\mathcal O}=E_{\rm base}\frac{d_{\mathcal O}^2}{m_{\mathcal O}},
\]
with the specified zero convention. This is neither the unweighted second moment Ed_O^2 nor an energy under a product overlap reference. All later information inequalities use the correct measure.

## 3. Full-source fourth moment and input TV: RQS10–RQS11

The only moment estimate needed is the ordinary four-label first-root bound. For a formal list a,b,c,d it gives
\[
 E(\sigma_a\sigma_b\sigma_c\sigma_d)
 \le G_{ab}G_{cd}+G_{ac}G_{bd}+G_{ad}G_{bc}.
\]
The current proof for distinct labels uses that the first source component must contain another source and switches that chosen pair. Repeated physical labels are allowed: a matching repetition already supplies the parity-canceled left side because G_aa=1, with all remaining terms nonnegative. Therefore summation over four nonnegative source weights gives EX^4<=3V^2. Finite-source approximations pass by uniform absolute convergence at fixed R; finite free-box moment inequalities pass to the prescribed state before restoring that source.

Hölder applied to |x|^(2/3)|x|^(4/3) gives
\[
 1=Ex^2\le(E|x|)^{2/3}(E|x|^4)^{1/3}.
\]
Since Ex^4<=3, ell_R=E|x|>=1/sqrt(3), while ell_R<=1 follows from its second moment. The input density difference is 2xx'. Original replica independence yields input TV=E|xx'|=ell_R^2. The same TV is obtained after recording the exact source pair because both densities are functions of that pair. The raw channel need not be a channel from the source pair alone; its upper TV bound follows from the full-spin input by data processing, which is the valid claim made in the manuscript.

## 4. Complete copied-plane estimator and exact MSE: RQS12–RQS14

For one copy, substituting Y into sum_u zeta_u Y/sqrt(alpha q_u) gives A_(S_j) plus a centered Gaussian series. Its squared coefficient sum is
\[
 \sum_u\frac{\zeta_u^2}{\alpha q_u}
 =\frac{\Lambda W_2}{\alpha}<\infty.
\]
The signal sum converges absolutely and the noise series converges in L2. Hence the full-plane estimator is a genuine measurable variable. No infinite Euclidean noise vector or covariance inverse is invoked.

Condition temporarily on the complete first spin field. The A_s are then deterministic bounded numbers, and the IID sampled heights give conditional sampling mean X/W1. For the sample average, its averaged variance is
\[
 \frac1M E\!\left[W_1^2\sum_s p_s A_s^2-X^2\right]
 =\frac{W_1^2K_0-V}{M}.
\]
The channel errors have mean zero conditional on spins and heights; their mixed terms with the sampling error vanish. Errors from distinct copies are uncorrelated even when their heights coincide. Their total variance after the estimator coefficient is W1^2 Lambda W2/(M alpha). Dividing by V gives precisely RQS13, including its subtraction of V.

The bounds on K0 give eta_R(M,alpha)<=D_R(1+alpha^(-1))/M. This is an identity/inequality for every finite M and every alpha>0 at fixed R. Consequently substitution alpha=gamma/sqrt(M_R) is legitimate for any deterministic finite M_R tending to infinity on SQ:
\[
 \eta_R\le D_*(M_R^{-1}+\gamma^{-1}M_R^{-1/2})\longrightarrow0.
\]
There is no use of a theorem whose constants were allowed to depend on a fixed M or fixed alpha. Total natural dose is gamma sqrt(M_R), which diverges; its squared-dose sum is gamma^2. The manuscript correctly refrains from bounded-total-dose recovery.

## 5. Weighted sign stability and sharp TV transfer: RQS15–RQS18

Let T=sgn(xhat)sgn(xhat') with sgn(0)=0. It is a bounded measurable raw-record test. Conditional on the common height list, the two base-law replica/noise experiments are independent and identically distributed. This independence is used only before source weighting. Therefore, if c(S)=E[x sgn(xhat)|S],
\[
 E_+T-E_-T=E[(h_+-h_-)T]
 =2E_S c(S)^2.
\]
Duality for a [-1,1]-valued test gives TV_raw>=E c(S)^2, with exactly the stated constant. Conditioning on different lists or treating source-weighted replicas as independent would not justify this calculation; neither error is present.

For all real x,y, 0<=|x|-x sgn(y)<=2|x-y|. Opposite signs cost 2|x|, controlled by 2|x-y|; y=0 costs |x|; equal nonzero signs cost zero. No small-ball regularity of x is required. Since x is independent of S, |c(S)|<=ell_R and
\[
 0\le\ell_R-c(S)\le2E[|x-xhat|\mid S].
\]
Multiplying by the nonnegative factor ell_R+c(S)<=2ell_R gives
\[
 \ell_R^2-Ec(S)^2
 \le4\ell_R E|x-xhat|
 \le4\ell_R\sqrt{\eta_R}.
\]
Together with the input data-processing upper bound, this proves all of RQS17. It does not require L2 recovery under either tilted source law; the exact bounded-test identity has already handled that change of law. Thus TV_raw approaches the radius-dependent input value ell_R^2, even if that value does not converge, and its liminf is at least 1/3.

## 6. Why QAB applies to this exact quotient: RQS19–RQS20

Given the two full spin configurations and heights, noises make the copied quotient kernels independent. At a site, the two possible input pairs with the same overlap differ by simultaneous reversal. Reversing the corresponding independent Gaussian noises realizes the same transformation of both observations, under which their magnitudes and product sign are unchanged. Thus each local kernel depends only on the overlap bit, and its full copied product depends only on (omega,S). Repeated physical sites do not alter this argument: their noises are still independent conditional on the spins, and each resulting factor is already a function of the repeated overlap bit. One does not assert independent overlap bits or independent physical orientations.

This conditional sufficiency proves
\[
 E[(x^2+x'^2)/2\mid\mathcal Z]=E[m(\omega)\mid\mathcal Z],
 \qquad E[xx'\mid\mathcal Z]=E[d(\omega)\mid\mathcal Z].
\]
Here replica exchange conditional on omega gives E[x'^2|omega]=E[x^2|omega]. Thus the source functions, the denominator and the output law are exactly QAB's, not just variables with matching marginals.

I freshly read the entire QAB independent review and checked the stated QAB18 interface against the frozen author proof. Its full-posterior mechanism is substantive: QNB preserves the true denominator by a common moving-reference OU comparison; QAB sums the positive squared coefficients over all copied subsets, retaining the factorial. With stronger local reliabilities it uses
\[
 J=\sum_{ij}e_i e_jG_{ij}^2,\quad
 T_0=\sum_i e_i (EX\sigma_{x_i})^2/V,\quad
 A=\sum_i e_i((EX\sigma_{x_i})^2/V)^2.
\]
The exact inherited bounds for J<1 are
\[
 E d_-^2\le A\frac{1+10J+4J^2}{(1-J)^4},\qquad
 \operatorname{Var}(m_-)\le T_0^2\frac{2+J}{(1-J)^3}.
\]
For J<=1/2 the constants are 112 and 20. In particular the even bound is not spuriously replaced by A. The whole-plane same-SQ estimates give A<=C S2plus/R^2, T0<=C S2plus/sqrt(R), J<=C(S2plus)^2, uniformly in every finite height list, including coincidences. The all-degree sum and density-martingale completion are actually paid. This inherited theorem is stronger than a growing finite-degree statement and does not rely merely on a PASS label.

At weak/strong rate ratio 1/36 and stronger per-site rates at most 1/2, QNB applies with curvature bound 1/2. The choices beta_j=36gamma/sqrt(M_R) have S2plus=36^2 gamma^2. A single sufficiently small fixed gamma pays J<=1/2; Lambda_R>=c sqrt(R) makes max beta_j/Lambda_R<=1/2 eventual uniformly for M_R>=1. Neither the original source/V nor the height list nor the plane normalization changes when multiplying the doses by 36. RQS20 therefore has exactly the claimed scope.

## 7. Quotient TV, both Theta energies and common reconstruction: RQS21–RQS24

Condition on each entire sampled height list. Its conditional base source still satisfies Em_Z=1, and RQS20 applies with constants independent of that list. Averaging thus introduces no extra height-variance term. Cauchy–Schwarz and the exact TV formula give
\[
 \operatorname{TV}_{\rm quotient}\le\sqrt{E d_Z^2}
 \le C\gamma/R.
\]
For Theta_Z, on m_Z>=1/2 the integrand is at most 2d_Z^2. On m_Z<1/2 it is at most m_Z<=1/2; Chebyshev bounds this event by 4E(m_Z-1)^2. Hence
\[
 \Theta_Z\le2E d_Z^2+2E(m_Z-1)^2
 \le C(\gamma^2/R^2+\gamma^4/R).
\]
These expectations are under the actual base output; the m-weighting in the definition of Theta is already accounted for. Both complete quotient quantities vanish.

For the raw record, |d_Y|=sqrt(d_Y^2/m_Y) sqrt(m_Y) almost surely with the zero convention, so Em_Y=1 gives Theta_Y>=(E|d_Y|)^2=TV_raw^2. Therefore liminf Theta_Y>=1/9. No comparison of the two output reference measures is needed.

Finally let K_R be one Markov kernel used for both hypotheses, and let e_R be the larger of its two approximation errors. Triangle inequality and TV contraction give
\[
 \operatorname{TV}_{\rm raw}
 \le 2e_R+\operatorname{TV}(K_RP_+^Z,K_RP_-^Z)
 \le2e_R+\operatorname{TV}_{\rm quotient}.
\]
This proves the liminf error lower bound 1/6. It covers every common randomized reconstruction, including kernels using all observed heights. A different kernel for each hidden source label would not be constrained by this proof and is not the manuscript's claim. Simulation of the base raw law alone is likewise not excluded.

## 8. Genuine free state, infinite planes and order of limits

At fixed R the summable source gives bounded x,x'. To construct from finite free boxes, first keep finite source and finite copied window, pass ordinary bounded spin moments to the prescribed original state, and restore the summable source. Uniform source convergence and eventual positivity of V control h_plus/h_minus in L1. The channel kernel and its normalization are held at the intended fixed experiment during this passage. The argument does not assume a global finite-volume allocation disintegration converges under local weak convergence.

For raw records, full tangential estimators converge in L2 because the explicit Gaussian coefficient square sum is finite. Their signal tails are absolutely summable; after averaging heights they are controlled by the same fixed-R bounds. The full estimator is consequently measurable in the increasing union of copied-coordinate records. Applying the sign stability inequality to that full L2 limit avoids any need to pass a discontinuous sign function through a weak convergence theorem.

For quotient records, QAB has already uniformly bounded the positive all-subset sums on the complete copied index set. QNB gives the genuine density and signed-density martingale completion; alternatively the actual finite conditional source projections converge in L2 since the fixed-R source functions are bounded. This is the paid full-record statement, not a cylinder or polynomial truncation left over at the scale limit.

For each R, M_R is finite and alpha_R>0. The height list belongs to a countable set with its exact IID law. The quotient bounds hold on each fiber and average uniformly; the raw risk averages exactly over that law. No scale-uniform height truncation or exchange of a large-M limit with an uncompleted observation limit is required. Both tilted source measures are absolutely continuous with respect to the base experiment, so its chosen estimator versions remain valid under them. Only afterward is the same-SQ scale limit taken.

## 9. Reading scope, chronology and verdict

Both RQS author objects were completely read. RLS canonical 289 LF and the QAB independent review 160 LF were freshly read in full. My earlier complete readings of RLS and its own review, my QNB/QAB author reconstructions, and my full DL/DL-review reading from the QAB task are retained history, not fabricated fresh reads. For this review I freshly reread the precise QAB strength/full-record/mixture sections, QNB kernel and countable-passage sections, DL first-root and summable-source sections, and the RLS review's first 132 LF. The companion gives exact ranges and all source identities. Fetching a full object for hashing is distinguished from reading every line.

During the review a transient memory reset required exact re-fetching of the original blobs; no missing author text or old frozen object was reconstructed from a summary. A previous reviewer identity-helper blob returned 404, so I used a newly written identity-only SHA-1/SHA-256 routine, calibrated on empty/abc and the independently supplied author/source hashes. No received author code, mathematical checker, enumeration or filesystem operation was executed. Only the two new review orphan blobs are authorized outputs.

Root subsequently notified the reviewer of publication of QNB/QAB at 9f82b1f85c40bbdb83d7dada9b50c45f6144fde2 and of a separate concurrent QP manuscript. Those are post-RQS-freeze facts, not new original inputs. The QP text was not read or used for this review, and no scope claim about it is certified here. The raw frozen source objects, including their historical pending-status wording, remain unchanged.

**Final verdict: PASS, zero mandatory revisions.** The result is a rigorous separation of two explicitly defined source experiments at the same original physical observations. The raw lower bounds 1/3 and 1/9 and the common reconstruction lower bound 1/6 have the correct constants and laws. The quotient upper bounds are for sufficiently small fixed squared dose on the existing SQ and use the actual complete posterior. No Binder-collapse hypothesis, native-information floor, hard-overlap recovery result, all-scale calibration, or solution of the original Ising problem follows. No new independent vote is assigned to any ancestor.
