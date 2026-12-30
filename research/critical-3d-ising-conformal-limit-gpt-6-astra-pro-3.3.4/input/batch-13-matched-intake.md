# Bounded late intake: the 3.3.3 matched-reference posterior chain

2026-10-08 UTC. Reader: posterior13, Ising 3.3.4 batch 13. This late intake was requested after the current 3.3.4 manuscripts and native-floor review were frozen. **No frozen manuscript is changed by this record.** Its scope is exactly two newly published main texts and their coordinating chain record at the fixed head below. No subsequent peer commits, additional linked reviews, archived manuscripts or forum discussions were pursued.

## 1. Sources, provenance and reading depth

The fixed remote commit is `26ebc3e8e93ce3faa28c11520a2e28e4aba868c7`, complete nontruncated tree `6ec83cf6e6d01aa934d2c44a650fbce18c035067`. All three files were freshly fetched by this reader through the GitHub plugin at that commit. Their exact bytes and Git blobs were independently checked against `batch13_late_metadata.json`. The two main texts have adoption banners identifying **3.3.3 batch 46**, while preserving their historical pre-review candidate status in the mathematical bodies. The earlier batch-45 shorthand used in the task handoff is not their final published identification.

| Source | Complete read | Exact bytes / Git blob |
| --- | --- | --- |
| [MP: matched-reference-complete-posterior.md](https://github.com/TheorySwampland/ising-model/blob/26ebc3e8e93ce3faa28c11520a2e28e4aba868c7/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/matched-reference-complete-posterior.md) | All 346 LF, including MP1–MP26, ordered limits and contributions | 22,379 / `048f2557b0e8d47fe43b66fd553752cd8e736916` |
| [MG: matched-reference-moment-budget.md](https://github.com/TheorySwampland/ising-model/blob/26ebc3e8e93ce3faa28c11520a2e28e4aba868c7/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/matched-reference-moment-budget.md) | All 358 LF, including MG1–MG26 and the countable-record criterion | 18,016 / `669969ee848daa645285c6cedcfd8b4a15bc8824` |
| [Coordinating chain record](https://github.com/TheorySwampland/ising-model/blob/26ebc3e8e93ce3faa28c11520a2e28e4aba868c7/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-matched-reference-chain.md) | All 94 LF, including its explicit participation declaration | 11,796 / `098d11446cb7d3ce8fcd18875f32ca1933eef24a` |

The accompanying JSON supplies SHA256 values and cache paths. Mathematical reconstruction covers the newly displayed finite Fisher and Hessian identities, tilt propagation, triangle bound, exact stronger-channel correction, weighted Hermite tail, fixed-degree composition and limit order. **MG's new finite argument and MP's new Gaussian-channel argument pass this independent reconstruction, with their stated retained source inputs.** No mathematical repair is required in those calculations or their displayed parameter ranges. The fixed-order application retains the precise FO18/FO22 dependency described below; this verdict does not claim a new complete proof audit of the upstream FO source or either linked review.

This reader did not participate in 3.3.3's matched-reference proofs. The reader did author 3.3.4's parallel PT tail and proposed its SW optimization, so comparisons with those own contributions are not labeled additional independent reviews of PT/SW. The 3.3.3 chain document itself expressly says its coordinator participated in MG and authored MP. It is an adoption and reconstruction record, **not another nonparticipating review**. It reports two separate complete nonauthor reviews and gives their roles; those linked reviews, their exact frozen bodies and source archives were not read in this bounded intake. Their verdicts are reported as provenance, not independently re-certified here.

The finite DSS input, original EG/GLM comparison and the same SQ/SB source envelope were already read within the scopes recorded by this agent at the earlier `3e02` checkpoint. MP's higher-order FO18/FO22 and fractional integration are used below in precisely the form restated by MP, with their prior proof provenance retained. Their complete upstream proofs and the newly linked FO interface were not freshly read in this three-file intake. Classical switching, Gaussian hypercontractivity and the primary paper history are not newly claimed to have been reviewed in full.

## 2. The exact experiment and what is stronger

Both new papers keep the original zero-field nearest-neighbor critical free Ising law and exactly the retained SQ sequence. They use the same Gaussian source w, target X=sum w sigma, variance V, calibration lambda=(Gw)(0), and half-Binder defect delta=−kappa_4(X)/(2V²). The observation precision is still s_x=alpha w_x/lambda, and the erasure probabilities are still s_x/(1+s_x), with the complete original independent mask observed. The reference change does not replace the Ising prior or drop microscopic observations.

Let q be the complete deterministic common linear benchmark, and Q_{1,E} the complete mask-adaptive erasure linear optimum. The latter is at least q. MP states, for every fixed integer m≥2 and all 0<alpha≤alpha_0≤1/64,

\[
0\le\frac{P_G-q}{\alpha^3V}
\le C_m\delta^{1/(m+1)}+C\alpha^{-2}(2/3)^{2m},
\tag{LI1}
\]

\[
0\le\frac{P_E-q}{\alpha^3V}
\le C_m\delta^{1/(m+1)}+C\alpha^{-2}(2/3)^{2m}
+C\frac{\sqrt{1+\log R}}{\alpha R}.
\tag{LI2}
\]

Thus LI2 also bounds P_E−Q_{1,E}. It is a stronger benchmark statement than merely bounding that smaller adaptive-linear advantage.

At each fixed alpha>0, if delta_R tends to zero along a subsequence of this **same** SQ list, one first lets R tend to infinity for each fixed m and then lets m tend to infinity. Both normalized complete excesses tend to zero. The estimates are also uniform when alpha ranges over any fixed compact subinterval of (0,alpha_0], directly from their displayed constants. They do not assert that a Binder-vanishing subsequence exists.

This is a genuine strengthening of our present SW theorem in the fixed-strength direction. Our frozen SW window shrinks at least like (1+log R)^−1/2 and its useful vanishing-error schedules shrink further. MP permits a fixed positive small strength. Conversely, its stated fixed-degree bounds do not directly give our explicit C delta^{2/3} modulus: C_m may depend on m, and the Binder exponent deteriorates with m. At each fixed alpha the infimum of LI1's right side over m is an abstract modulus tending to zero with delta; no uniform polynomial Binder modulus or arbitrary simultaneous alpha_R→0 conclusion is supplied.

| Issue | Frozen 3.3.4 PT/PC/SW | Published 3.3.3 MG/MP |
| --- | --- | --- |
| Reference for likelihood estimates | Pure noise N(0,I) | Actual output covariance N(0,I+A) |
| Spatial trace used in likelihood moments | Tr A²≤C alpha²(1+log R) | Tr A³≤C alpha³ |
| Complete-tail method | Stronger original channel, variable amplification and exact derivative correction, then weighted Hermite estimate | Stronger original channel, matched-coordinate matrix Mehler transfer with exact derivative correction, then weighted Hermite estimate |
| Explicit low-degree modulus | Third-degree C delta^{2/3} | Every fixed degree, with C_m delta^{1/(m+1)} after finite composition |
| Fixed positive alpha and delta_R→0 | Not concluded by the frozen SW estimate | Complete excesses vanish, by R first and then m |
| Positive actual critical amplitude | Not proved | Not proved |

Our contribution description should therefore avoid a claim that the full posterior tail is still missing in this particular same-SQ positive bulk-target experiment, or that this batch is the only complete-tail construction. The different reference, quantitative rate and parameter choices remain specific independent contributions. The original separating-boundary/all-bounded-Lipschitz CP17 target is broader than either positive bulk spin-linear theorem.

## 3. MG's new finite mechanism was reconstructed

For a finite original diagonal channel, write A=sqrt(S) G sqrt(S), C=I+A, p=law(sqrt(S)sigma+Z), Q=N(0,C), and h=log(dp/dQ) in standard whitened coordinates. The channel likelihood changes only the external fields because the diagonal spin-square term is constant. Original DSS gives the required entrywise posterior covariance bound under arbitrary real fields. Ferromagnetic FKG gives its nonnegative lower bound.

Gaussian filtering first proves P_i≤sum_j s_jG_{ij}² for one-spin prediction. The exact relative score is sqrt(S)m−AC^−1Y, with its second term the complete linear predictor. Hence

\[
J(p\Vert Q)=\sum_i s_i(P_i-q_i)
\le\operatorname{Tr}A^2-\operatorname{Tr}[A^2(I+A)^{-1}]
=\operatorname{Tr}[A^3(I+A)^{-1}].
\tag{LI3}
\]

This is an exact linear subtraction before estimating, and its cancellation cannot be obtained by treating the old square budget as bounded.

For B=sqrt(S)Cov_Y(sigma)sqrt(S), entrywise domination plus positivity gives 0≼B≼kappa I, where kappa=||A||. Differentiation yields

\[
\nabla^2h=C^{1/2}BC^{1/2}-A,
\qquad -\kappa I\preceq\nabla^2h\preceq\kappa I.
\tag{LI4}
\]

The upper bound uses kappa C−A=kappa I−(1−kappa)A, so kappa<1 matters. Neither LI3 nor LI4 assumes the unjustified Loewner inequality B≼A.

On a tilt interval t∈[−r,q], b=max(r,q), b kappa<1, the curvature is at least c_*=1−b kappa. Poincare twice bounds the derivative of M(t)=E_t|grad h|² by 2kappa M(t)/c_*. Anchoring at the actual likelihood tilt t=1, where M(1)≤(1+kappa)Tr A³, propagates the budget to all those tilts. With d_*=max(r+1,q−1),

\[
\phi''(t)\le K\operatorname{Tr}A^3,
\quad K=\frac{1+\kappa}{c_*}
\exp\!\left(\frac{2\kappa d_*}{c_*}\right).
\]

The exact values phi(0)=phi(1)=0 imply inverse and positive moments with exponents r(r+1)K Tr A³/2 and q(q−1)K Tr A³/2. The signs and factors agree with MG18–19; the endpoint r kappa≥1 is not covered. The entropy bound follows from the same derivative interval.

On SQ, the normalized 3/2 covariance kernel has a finite triangle integral. Sorting a triangle's smallest and largest distances, the measure cost is (r/R)³(D/R)³, while its kernel cost is (R/r)^{3/2}(R/D)³. The remaining (r/R)^{3/2} makes the nested dyadic sum finite. Coinciding sites occupy the smallest bin, and far Gaussian tails leave at most one unsaturated kernel factor. Thus Tr A³≤C alpha³ uniformly, as MG25 states. No two-sided power or new radius selection appears.

For the complete countable record, finite original-coordinate covariance marginals of Q are consistent even though their whitening maps are not. Uniform Lq, q>1, makes dp_I/dQ_I a uniformly integrable Q-martingale. A permitted positive inverse moment makes the limit density positive. This verifies MG's mutual absolute continuity criterion in its stated range. It is a matched Gaussian comparison of the output record, not a complete erasure-versus-Gaussian posterior-law theorem.

## 4. MP's stronger-channel and fixed-degree steps were checked

With rho=4, the conditional physical Gaussian coupling is exactly the original weaker channel. In matched coordinates its reversible Gaussian matrix is

\[
M=\rho^{-1/2}C_1^{-1/2}C_\rho^{1/2},\qquad
M^2=\frac{I+\rho A}{\rho(I+A)}.
\]

The matrices commute because they are functions of A. For kappa≤1/64, ||M||²≤17/65 and 3||M||²<1. The likelihood and target numerator transfer by Gamma_M, but the residual needs the extra term. Gaussian integration by parts gives

\[
\Gamma_M(z\nu)=Mz\,\Gamma_M\nu+(I-M^2)\Gamma_M\nabla\nu,
\]

and hence r_1=Gamma_M(r_rho+a_rho·grad nu_rho), with a_rho=(I−M²)bar f_rho. The correction's sign and coefficient in MP15 are correct.

DSS makes the odd strong posterior residual Lipschitz. Poincare on that residual and its square gives its second and fourth moments without a dimension factor. The matched score's Hessian and Fisher bounds give the analogous fourth-moment estimate for grad h. With the strong fourth likelihood moment, these estimates yield ||B_rho||_2²≤C alpha V. Hermite contraction, the L3 hypercontractive factor 2^n, and the inverse third matched moment yield the actual likelihood-weighted tail, with the stated (2/3)^{d+1} decay. The indispensable L3 step is present; an unweighted L2 estimate is not directly multiplied by an inverse moment.

For the low degrees, the exact residual source satisfies (I+K)z=1, with K nonnegative and row norm at most alpha. The paired Neumann formula z=(I−K²)^−1(1−K1) proves z≥0, and z=1−Kz then proves 1−alpha≤z≤1. This is positivity for that vector, not positivity of every entry of the inverse.

The matched Fock transform includes both the conditional-noise covariance factor and the derivative of the subtracted linear predictor. Its linear root coefficient cancels, and its exponent loses every covariance pair block. MP24 is correctly a formal finite Taylor identity. After applying the stated FO18/FO22 tensors, contractions by H=(I+A)^−1/2 and symmetrization cannot increase tensor norms, and every partition contains one rooted block of at least three legs and unrooted blocks of at least four legs. The fixed-degree bound follows with constants depending on that degree. This use never requires a labelled all-order Wick-defect inequality or a uniform complex zero-free neighborhood.

The finite free box is exhausted before the infinite-state FO budgets are invoked. The summable positive source is restored at fixed observation window, and complete observation windows are taken only at fixed R. Scalar energies and linear projections then converge in their increasing Hilbert spaces. There is no monotonicity claim for finite-volume higher cumulants and no claim that a countable white-noise vector belongs to ell². These quantifiers are compatible with the root's existing full-source/full-window setup.

## 5. A bounded successor calculation, not an adopted new theorem

The following possibility emerged during this intake and was sent to root. It is **not stated as a theorem of MG/MP and is not incorporated into the frozen PT/PC/SW manuscripts**. It indicates a direct way to combine the new matched reference with our already obtained third-degree Binder budget. Root independently completed the same calculation and has written the separate [MF manuscript](../work/matched-cubic-complete-response.md). Its v2 expressly credits this reader's independent late-intake reconstruction. This reader is consequently a participant in that synthesis and is not its nonauthor reviewer; root assigned the separate review to cumulants13.

Keep a fixed small eta<1/16 and let rho=eta/alpha in the exact MP14–MP15 identities. On the original same-SQ source, the strong channel has operator norm at most eta and triangle trace at most C eta³. Its required positive matched moments are therefore uniform by MG. The displayed strong-target Lipschitz and linear-coefficient budgets become O(eta V), and the same score calculation bounds

\[
\|B_\rho\|_2^2\le C_\eta V,\qquad
\|M\|^2\le\frac{\alpha(1+\eta)}{\eta}.
\tag{LI5}
\]

The constants can absorb the fixed eta. For alpha small enough that 3||M||²<1, r_1 is odd with vanishing first Hermite degree. The L4 hypercontractive bound on its tail above degree three, followed by the weak inverse second moment, therefore suggests directly

\[
\int\frac{|r_1-\mathcal H_3r_1|^2}{\nu_1}\,d\gamma
\le C_\eta\alpha^5V.
\tag{LI6}
\]

MP23–MP24 identify the third coefficient as the contracted tensor kappa_4(Xhat,Hu,Hu,Hu), with ||H||≤1 and 0≤what≤w. Our frozen PC direct absolute source-fold third-degree estimate uses exactly that coefficient domination and the original source's delta; it would give the C alpha³V delta^{2/3} low-degree term. Subject to a full separate write-up and review of this combination, the intended strengthened bounds are

\[
\frac{P_G-q}{\alpha^3V}\le C(\delta^{2/3}+\alpha^2),\qquad
\frac{P_E-Q_{1,E}}{\alpha^3V}
\le C\left(\delta^{2/3}+\alpha^2+\frac{\sqrt L}{\alpha R}\right)
\tag{LI7}
\]

on a fixed small-strength window. They would improve the explicit logarithmic error in frozen SW, while not superseding MP's different fixed-alpha, delta-vanishing conclusion. Balancing the displayed errors chooses alpha_R=R^−1/3 L^{1/6}, with error L^{1/3}R^−2/3. The independently audited native floor would again absorb this error into C delta_R^{2/3}. The schedule is larger than frozen SW7 by a factor L^{2/3}, so its cubic normalization is larger by L².

The MF v2 object observed for this correspondence has 13,507 bytes, SHA256 `7f138e15c64aba199023056acbfc3ee902ec83a052283a7fec7ccb3315f1f533`, Git blob `244b1c4cd61d409eafc6149454be5d3f7b95822e`. Its bytes were hashed for source binding; its new manuscript body was not additionally read or audited in this three-source intake. The displayed derivation above is this reader's independently recorded contribution, while the formal theorem, final assumptions and adoption status belong to that separate manuscript and review.

This last section is a new synthesis with MG/MP explicitly credited. It does not relabel the frozen results or claim that the whole original objective has been solved. The present bounded intake stops at these three peer sources. The actual positive Binder amplitude, full fixed-power scaling limit and conformal covariance remain open.
