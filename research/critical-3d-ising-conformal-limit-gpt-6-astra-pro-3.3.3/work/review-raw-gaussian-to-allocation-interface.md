# Complete nonauthor review of the raw Gaussian to allocation interface

Unit Ising 3.3.3. Reviewer: foundation_audit. Authors: transport_review and root. Review date: 2026-10-09 UTC. **Verdict: PASS for RG1–19, all accompanying limiting and interpretation paragraphs, and the precise v2 object below. Mandatory mathematical corrections: zero. Mandatory provenance or scope corrections: zero.**

The accepted new conclusions are the two actual-law odd-source product comparisons, the exact identification of the even-source curvature term, the induced-observer coefficient bound, and the complete bulk quotient upper bound obtained from the separately proved NCS/FQP machinery. The last conclusion is uniform over raw times in [0,1] on the original SQ, with its stated all-real fixed-radius precursor. It is not a theorem controlling the more informative raw pair, a universal WA0 estimate, or a solution of the non-Gaussian conformal-limit problem.

## 1. Exact subject, role and reading

The accepted main is `raw-gaussian-to-allocation-interface.md`: 20,420 UTF-8 bytes, 232 LF, zero CR, SHA256 `8f07a125400679900b448954d45a9934a7ccc542e7552b73dfd66e1f1c0f9dbf`, Git blob `c1781da74ea8dbe592f95668553c9a8b5ae1adb0`. Its author freeze has 8,179 bytes / 232 LF, SHA256 `ad75a1a6fd7f928f7f28629f8f60f4174c1e1dd1809899f07e68b152fe711827`, Git blob `57caa8109885d22db5b9d753205847010e7af61c`. All 26 bound objects and the author freeze were copied byte for byte into this review's author-packet. The ten-object earlier intake and the separately archived v1 were checked without alteration.

I supplied no RG proof, constant, correction or manuscript text before the final v2 review request. My preceding SFN, DH, IF and other research authorship and my PB nonauthor review are disclosed as ancestor/context roles. They do not constitute authorship of RG, and this review supplies no additional independent vote for those objects. I have previously worked with both authors and have read related source material; this is a nonauthor review, not a claim of blind first contact. Root contributed RG16–19 and is correctly recorded as a coauthor, not an eligible independent reviewer of this manuscript. Transport_review's NCS authorship and earlier FQP review likewise supply no new RG review vote.

I read the entire RG main, review request, author ledger, source intake and scope records. The following source bodies were read completely for this review, with truncated combined outputs reopened before being counted complete:

| Source | Complete fresh LF | Adopted use or boundary |
| --- | ---: | --- |
| Peer335 FD main and complete review | 273 + 197 | Original current identity, predictor bound, all-real normalization and fixed-observer limits |
| Peer335 UC main and complete review | 278 + 343 | Actual cubic estimator, constants 11 and 13, completed observer construction |
| Peer335 GW main and complete review | 1018 + 189 | All-real variance constant and the exact conditional growing-window scope |
| PAI main | 206 | Physical quotient, source insertion, magnitude law and scalar reliability |
| WA main | 377 | Exact deficit comparison, normalization and existing linear witness |
| NCS main and complete review | 185 + 143 | All-degree numerator theorem with spin covariance, source factor and determinant |
| FQP main and complete review | 127 + 112 | Actual denominator, complete magnitudes, numerator matching and countable observer passage |

This is 3,448 distinct fresh source LF, of which the six peer335 bodies account for 2,298. The candidate's 232 LF and administrative metadata are separate. Full source files are copied or bound in this packet. PAI and WA were read more extensively by this reviewer than the authors' selected fresh ranges; their historical author scope is not rewritten. The peer335 batch report and acquisition object are retained identity/provenance objects, not new full semantic readings. NCS/FQP retain their own DL, PTA, QT/PC and primary-source chains; no new complete audit of every such ancestor or external paper is claimed. Exact identity and range records appear in read-scope.json and identity-evidence.json.

## 2. RG1–4: the two genuine observations and source insertion

The finite experiment uses the full graph's original spin marginal at the observed coordinates, a nonnegative source with V>0, and two independent copies of the entire spin/noise experiment. In particular the spin covariance is G, not the allocation covariance G entrywise squared. From A positive semidefinite and A<=I, its diagonal gives 0<=nu_i<=1. The source-adaptation inequality is exactly UC4 with rates renamed nu; it is not claimed for arbitrary WA-normalized observers.

At each coordinate, simultaneously reversing both latent spins and both Gaussian outputs leaves the quotient unchanged. Independent coordinate noises and the fact that each resulting kernel depends only on the local product Q_i imply the product kernel conditional on the entire Q field. This remains true for correlated spin coordinates. For every source insertion measurable in the latent spin pair, quotient output is conditionally independent of that insertion given Q. This proves the relevant PAI source-insertion Markov identities. A conditional law of the raw pair given Q alone would not prove the same assertion for raw output; the manuscript does not make that replacement.

For the sign product, the two independent one-spin sign biases multiply. Thus beta_i=[2 Phi(sqrt(t nu_i))−1]^2. Integrating the standard normal density from zero to sqrt(t nu_i), bounding it by its value at zero, and squaring gives beta_i<=(2/pi)t nu_i. All copied local noises remain independent conditional on Q. Null zero-output signs and zero rates have the stated harmless conventions. A subsequent randomized garbling also has the required Markov property when its additional randomization is independent conditional on the original quotient.

## 3. RG5–9: actual-law product norms and both error constants

UC20 and UC22–23 give the actual estimator error ||mu−hat_mu||_2<=sqrt(13)t² sqrt(V), including complete observations after their fixed-radius construction. It is not an estimate in a Gaussian reference-output norm. The imported FD current law chooses the original ordered source pair with probability w_a w_b G_ab/V and then the actual source-plus-vacuum component; repeated marks remain present. Since Xi_C>=1 and m_C>=0, FD13 and FD15 imply

\[
P_G/V\le E(1-e^{-tm_C})\le t E m_C
=t\|f\|^2/V\le t.
\]

The final inequality follows from the covariance block of X and sqrt(nu) sigma, not from a trace estimate. This independently checks RG6 and its unchanged current normalization.

Independence between replicas implies E[XX' | Y,Y']=mu(Y)mu(Y'). Combining this with source insertion and the fact that the quotient is a function of the raw pair gives RG7. Conditional expectation is contractive in L². Hence ||d_O||_2²<=||mu(Y)mu(Y')/V||_2²=(P_G/V)²<=t². The factorization is between replicas; no within-replica independence is used.

For e=mu−hat_mu, expand the product difference as e(Y)mu(Y')+hat_mu(Y)e(Y'). Independence and the triangle inequality give ||e||_2(||mu||_2+||hat_mu||_2), bounded by ||e||_2(2||mu||_2+||e||_2). Substitution of ||mu||_2<=sqrt(tV), followed by division by V, gives exactly 2 sqrt(13)t^(5/2)+13t^4. Projection onto the quotient contracts this norm once more. This proves RG8 with both displayed constants.

For RG9 use e_L=mu−L, the actual projection identity ||e_L||_2²=P_G−P_lin, and ||L||_2<=||mu||_2. FD21 with radius at most one gives ||e_L||_2<=t^(3/2)sqrt(V)sqrt(J_3+2t). The same product calculation, now with ||mu||_2+||L||_2<=2sqrt(tV), yields precisely 2t²sqrt(J_3+2t). Both products remain square integrable for the complete observer because the two replicas are independent and their single-replica factors are in L².

The conditional projections defining the two estimators are legitimate, but need not be explicit polynomials of the quotient record. In particular cross-coordinate conditional products cannot be removed by declaring their hidden common orientations independent. The manuscript correctly keeps this distinction.

## 4. RG10–12: the even source and the source-tilt Hessian

Source insertion gives E[m−1 | O]=E[(X²−V)/V | O]. Independence of the second raw experiment then permits conditioning X² first on Y alone, establishing RG10. The disappearance of the second experiment from this inner conditional expectation is not an identity with the odd product or its square.

At each finite graph, and for every fixed summable infinite-lattice Gaussian source, X is bounded. Consequently differentiation twice under the actual conditional expectation in D_h is legitimate at fixed radius and observation sigma field. Since EX=0, the second derivative of log E e^(hX) at zero is V. The corresponding conditional derivative is Var(X | Y). Therefore H_t=Var(X | Y)−V and

\[
E[X^2\mid Y]-V=\mu_t(Y)^2+\mathcal H_t(Y),
\qquad E\mathcal H_t=-E\mu_t^2=-P_G.
\]

The even posterior is centered; the positive mean of mu² cannot be discarded. Centering both terms separately does not remove their covariance. L² control of an estimator error gives an L¹ bound on the difference of squares by Cauchy–Schwarz, but does not by itself give a uniform L² bound on that difference or on the projected Hessian. No external-tilt differentiation of UC is used. These are precise limitations of the cited input, not a nonexistence theorem for another method.

For the sign-only quotient, WA6 applies at its separate-coordinate squared strengths beta_i²<1. The actual source densities, original variance and zero-field allocation prior are unchanged. It gives 0<=||d_B||_2²−Var(m_B)<=delta. The odd bound from RG7 then gives Var(m_B)<=t². This remains valid at raw t=1: every finite local beta_i is strictly less than one, so the separate-coordinate WA interface remains inside its domain. The manuscript appropriately reserves the printed WA17 witness use for 0<t<1.

## 5. RG13–15: observer normalization, all-real source coefficient and finite current rewrite

For t>0 put tau=t² and u_i=beta_i/t. Then sqrt(tau)u_i=beta_i and u_i<=(2/pi)nu_i<=1. The observer profile is fixed separately for each t; a fixed-profile differential formula is not applied along this curve.

The Schur product theorem, or its elementary tensor-Gram proof, gives (I−A) entrywise-multiplied by A positive semidefinite. Since diag(A)=nu, this says

\[
A\circ A=D_\nu(G\circ G)D_\nu\preceq D_\nu.
\]

On positive rates congruence by D_(u/nu) bounds D_u(G entrywise squared)D_u by diag(u_i²/nu_i)<=diag(nu_i)<=I. Zero rates have zero u and can be removed. This spells out the direction of RG13; the converse from an overlap-kernel normalization to the two UC premises is not claimed.

For the exact full Gaussian rate nu=w_R/lambda_R, the spectral Gaussian convolution maximum from FD gives F_i<=lambda_R on every real R. GW4c follows by completing the square in V and bounding the shifted Gaussian sum below by e^(−3)R³; hence V>=e^(−3)R³lambda. Also W_2=Σ exp(−|i|²/R²)<=(2+sqrt(pi))³R³ for R>=1. These inequalities imply

\[
\sum_i u_i^2F_i^4/V^2
\le(4/\pi^2)(\lambda^2/V^2)W_2
\le [4e^6(2+\sqrt\pi)^3/\pi^2]R^{-3}.
\]

The same upper bound holds under observation restriction. It bounds the value of the old linear lower witness; it is not a full odd-posterior upper theorem with that rate, and does not show that every possible observer lacks information. The fixed-width all-real scope here does not require the later SQ hypothesis.

Finally, FD13 rearranges its likelihood cost as E(1−e^(−tm_C))−P_G/V. UC1 says that P_G/V=P_lin/V+t³J_3 with absolute error at most 11t^4. Subtracting proves RG15, including its sign and error. This remains a finite-current rewrite with the original joint soft occupation and likelihood. No new infinite deleted-output density, component event, capacity estimate or NS history budget is inferred.

## 6. RG16–18: full-magnitude numerator and the complete bulk constants

For rho_i=t nu_i, PAI gives the local response b(rho_i) and the exact averaged squared conditional bias e_i=b(rho_i)²<=rho_i². This is the magnitude-averaged full quotient quantity. It differs both from beta_i² for the sign-only garbling and from a pointwise bound on conditional reliability at every magnitude.

At fixed full magnitudes, conditional Parseval over a finite set of formal quotient signs gives the nonnegative sum of squared original-source coefficients. Only afterward does independent actual magnitude averaging replace its product of conditional squares by e_S. Thus the displayed N_o and N_e are exactly FQP6/10's numerators, with original d, m, Q and V. Empty coefficients vanish. Magnitudes are independent of the entire latent fields, but are not asserted independent of the observed quotient signs. The posterior denominator remains the actual FQP denominator.

The matrix A=D_sqrt(nu) G D_sqrt(nu) is positive semidefinite. A weighted Schur calculation with vector sqrt(nu) on any finite restriction bounds its weighted row ratio by Σ_j G_ij nu_j<=F_i/lambda<=1. Therefore ||A||<=1 uniformly in the finite restriction, with the same full-source lambda. Nonnegative entries and covariance positivity both matter here.

For lambda>=4 and 0<=t<=1, e_i<=t²/lambda²<=1/16. The elementary integral formula for arctanh gives vartheta_i<=2e_i<=2t²nu_i². Consequently max_i(vartheta_i/nu_i)<=2t²/lambda. Congruence of A yields

\[
r=\|D_{\sqrt\vartheta}G D_{\sqrt\vartheta}\|
\le 2t^2/\lambda\le\tfrac12.
\]

For f_i=sqrt(nu_i)F_i the normalized source/observation covariance block is positive semidefinite. Its Schur complement is ff^T/V<=A. Testing in the direction f (or taking its rank-one norm) gives ||f||²/V<=||A||<=1; no trace of A appears. Hence

\[
a=\sum_i\vartheta_iF_i^2/V
\le(2t^2/\lambda)\sum_i\nu_iF_i^2/V
\le2t^2/\lambda.
\]

Because G_ii=1, Tr T=Σ vartheta_i<=2t²W_2/lambda². The eigenvalues of positive semidefinite T lie in [0,r], so H=Tr T²<=r Tr T<=4t^4 W_2/lambda³. This is a bound on the spin-G matrix's squared Hilbert–Schmidt norm. It does not silently replace that matrix by the overlap covariance, and it does not require the large raw total trace Σnu to be small.

NCS6 applies with (1−r²)^−1<=4/3. Its exponent is bounded by

\[
H/[2(1-r^2)]\le (8/3)t^4W_2/\lambda^3.
\]

Its odd prefactor is at most (8/3)t²/lambda. Its even prefactor retains NCS's additional r/4 and is at most (4/3)t^4/lambda². These are exactly RG17 and E_t, including the factor one quarter. Both a and r vanish at t=0, the numerator coefficients then have zero weights, and there is no division by t. Empty restrictions and zero coordinates present no exceptional case. The proof is uniform in every observation restriction, including the complete bulk after the limits below.

## 7. RG19: actual denominator, same-SQ decay and order of limits

On the original SQ, NCS12 supplies lambda>=cR^(3/2). The all-real bound W_2<=CR³ therefore gives W_2/lambda³<=CR^(−3/2) and E_t→1 uniformly over the entire interval 0<=t<=1. RG17 gives eventual envelopes N_o<=C/lambda and N_e<=C/lambda², with constants independent of t. This step assumes neither a vanishing deficit nor a relation between t and R.

FQP's finite-sign proof works for arbitrary copied coordinates, not only planes: the magnitudes have their actual probability law, f is the positive reference-sign density, and the source-specific moment hierarchy bounds the actual small-density event. Its denominator argument is therefore available for these bulk coordinates. It gives J_h<=1000 psi(N_h), psi(x)=sqrt(x)(1+log_+(1/x)), with psi(0)=0. For 0<x<1 its derivative is [log(1/x)−1]/(2sqrt(x)); thus eventual small upper envelopes may be inserted without a lower bound on the actual numerator. This proves exactly

\[
J_o\le C\lambda^{-1/2}(1+\log\lambda),\qquad
J_e\le C\lambda^{-1}(1+\log\lambda).
\]

At t=0 both energies vanish, and for arbitrarily small positive t the same envelopes remain valid. These are upper bounds for the complete quotient and, by contraction, every measurable garbling. Data processing supplies no upper bound on the raw pair from them. The rate claim remains on SQ; RG17 alone has the stated all-real fixed-R domain lambda>=4.

The limiting order is sound. With finitely many observations and finite source support, use the finite ferromagnetic source-moment inequalities in genuine free outer boxes. The full chosen lambda is held fixed in the rate profile; it is not replaced by a truncated-source or box-dependent normalizer. Pass the finite spin moments to the original free state, then restore the fixed summable source. The limiting variance stays positive and the covariance-block inequalities retain the original limiting V. No convergence of allocation conditional disintegrations is presumed.

At fixed R, Σ vartheta_i is finite. Exhaust the bulk signs while retaining the complete magnitude sigma field from the outset. Positive numerator sums increase by Tonelli; actual conditional expectations of d and m−1 converge in L² because those sources are square integrable. The finite bounds are uniform under restriction. FQP's source moment estimate and denominator bridge pass in the same way. No infinite reference-sign density, determinant or inverse covariance is needed. Only after this completion is R varied along SQ.

For RG7–14, the separately constructed UC full linear and cubic variables converge in actual L² at fixed R,t. Independent replica products then converge in L²; for example the product difference has the same factorized norm estimate as in Section 3. Conditional expectation onto the full quotient is contractive. The countable kernel has the source-insertion property by its finite-cylinder construction, so the complete-observer identities also follow directly without an assumption about conditional independence of hidden common signs. Fixed-radius source tilts remain bounded conditional-expectation likelihoods. No derivative is interchanged with a growing-scale limit.

## 8. Provenance, typography and final disposition

The six peer335 bodies and their stated fixed commit are bound in the original intake; their reviews are read as prior theorem-status and scope evidence, not as new votes generated by this review. Their all-real FD/UC result is distinguished from GW's conditional growing windows and scalar non-Ising obstruction. PAI owns the physical quotient and source insertion, WA the allocation deficit comparison and linear witness, NCS the positive coefficient summation, and FQP the actual complete denominator bridge. Root's RG16–19 contribution is substantive and correctly separated from transport_review's RG7–15 contribution.

The exact typography mapping replaces two byte strings `7b 0d 6d 20 66 69 6e 69 74 65 7d` by `7b 5c 72 6d 20 66 69 6e 69 74 65 7d`. I checked equality of the entire resulting main with accepted v2, not merely the absence of CR. The original main/freeze match the untouched 24-file sibling v1 archive, and that archive's original bindings verify. The v1-to-v2 correction changes no mathematical statement or LF count. It preceded reviewer delivery and is not a mathematical repair supplied by this reviewer.

The manuscript records that own97 QNB/QAB summaries and a potentially stronger author-side application were communicated before freeze, but their actual proof/review bodies were not read or used there. Root has since notified this reviewer of own97/98 QAB and random-plane RQS. I have not read those new bodies for this review and certify none of their statements from announcements. RG's frozen FQP-dependent proof stands on the exact inputs reviewed here; later stronger adoption requires its own separate source record. No repository-wide or literature-wide first-result claim is approved.

| Requested area | Disposition |
| --- | --- |
| Genuine raw/quotient/sign experiments and source insertion | PASS |
| Independent product errors and actual projected estimators | PASS |
| Source tilt, Hessian, centering and L² boundary | PASS |
| Time/profile map, Schur product and all-real coefficient bound | PASS |
| Complete bulk r, a, H, constants, numerator and denominator | PASS |
| Full source/observer limits, t=0 and SQ versus all-real scope | PASS |
| Exact sources, two-token mapping, roles and concurrent frontier | PASS |

There are zero mandatory changes. This is one complete nonauthor RG review and zero new ancestor-review votes. Mathematical programs, symbolic checks, numerical integrations, scans and test replays executed for this review: **zero**. The calculations were analytic. Metadata operations only read/copy bytes, count LF/CR, parse manifests, compare exact versions and compute identities. No frozen author object, repository file, remote object or other unit was changed. The original critical non-Gaussian conformal scaling-limit conjunction remains open.
