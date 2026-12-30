# Raw and complete-quotient source information on weak random planes

Adopted in Ising 3.3.3 batch98 after the [complete nonauthor review](review-raw-quotient-source-information-separation.md), PASS with no mandatory revisions. The historical pending statement and all original proof bytes are retained. Root is a substantive coauthor, not an independent reviewer. See the [adoption report](../../../../../../output/continuation-raw-quotient-separation-2026-10-09.md), [source audit](../../../../../raw-quotient-source-audit.md) and [exact originals](../../../../../raw-quotient-intake/frozen-manuscripts.json).

Unit Ising 3.3.3. RQS-v1, 2026-10-09 UTC. Authors: current_six_degree_continuation and root. Independent nonauthor review is pending. All earlier frozen author and review objects remain unchanged.

On the existing SQ scales, the same two original Ising replicas, source prior, random plane positions and Gaussian noises give sharply different binary source experiments. At per-plane natural strength \(\alpha_R=\gamma/\sqrt{M_R}\), with sufficiently small fixed \(\gamma>0\) and any finite integer \(M_R\to\infty\), the complete magnitude-retaining physical quotient loses the source label in total variation. The raw records asymptotically retain all of the input experiment's total variation. Their total variation has liminf at least \(1/3\). No assumption that the original fourth deficit tends to zero is made.

This is a successor application of the exact RLS estimator and the complete-posterior QAB bound, not a replacement proof of those inputs. In particular, it uses the actual physical quotient with its true output denominator. It does not concern a Gaussian spin prior, a sign-only record, the full hard overlap configuration, or a native-current positive-information floor.

## 1. Original probability space and normalizations

Let \(\mu\) be the prescribed zero-field critical free Ising state on \(\mathbb Z^3\). Write sites as \((s,u)\in\mathbb Z\times\mathbb Z^2\). At a fixed real \(R\ge1\), put
\[
 g_s=e^{-s^2/(2R^2)},\quad \zeta_u=e^{-|u|_2^2/(2R^2)},\quad
 w(s,u)=g_s\zeta_u,\quad W_1=\sum_sg_s,\quad W_2=\sum_u\zeta_u,
 \quad X=\sum_z w_z\sigma_z,\quad V=E_\mu X^2,\quad x=X/\sqrt V .
 \tag{RQS1}
\]
The source is the full summable Gaussian. It is not truncated or replaced in a source prior. Its variance \(V>0\). Let \(\tau\) be an independent original replica, and write \(X',x'\) for its corresponding source sums. All unadorned expectations below are under the original independent replicas, independently sampled locations and Gaussian noises, before any source weighting.

Write \(G(z,z')=E_\mu\sigma_z\sigma_{z'}\), \(P=\{0\}\times\mathbb Z^2\), and retain the natural physical-plane calibration
\[
 \Lambda=\|\sqrt\zeta G_P\sqrt\zeta\|,\quad q_u=\zeta_u/\Lambda,\quad
 A_s=\sum_u\zeta_u\sigma_{(s,u)},\quad K_0=EA_0^2,\quad
 D_R=W_1^2\Lambda W_2/V .
 \tag{RQS2}
\]
Here \(q_u\) denotes a physical rate; below \(\omega_z=\sigma_z\tau_z\) denotes the overlap so that the two quantities are not confused. The operator is positive trace class, \(\Lambda>0\), and \(K_0\le\Lambda W_2\), \(V\le W_1^2K_0\). On a translated plane the restricted weight and spectral norm both acquire the factor \(g_s\), so its own natural rate is still \(\zeta_u/\Lambda\). There is no extra \(g_s\) in an observed plane's rate.

Only the existing SQ radii are used for uniform scale assertions. Writing \(\lambda_R=\sum_z w_zG(0,z)\), the inherited RLS3 comparisons there are
\[
 V\asymp R^3\lambda_R,\qquad \Lambda\asymp\lambda_R/R,\qquad
 cR^{3/2}\le\lambda_R\le CR^2,\qquad D_R\le D_*<\infty .
 \tag{RQS3}
\]
All fixed-\(R\) identities below precede these comparisons. No claim extends RQS3 to every real radius.

Take a finite integer \(M\ge1\) and a positive natural strength \(\alpha\). Draw \(S_1,\ldots,S_M\) independently with \(p_s=g_s/W_1\), independently of both spins. The complete ordered list \(\mathbf S\) is observed. For each copy/site label \((j,u)\) observe
\[
 Y_{j,u}=\sqrt{\alpha q_u}\,\sigma_{(S_j,u)}+N_{j,u},\qquad
 Y'_{j,u}=\sqrt{\alpha q_u}\,\tau_{(S_j,u)}+N'_{j,u}.
 \tag{RQS4}
\]
All noises are standard normal, independent of spins and locations and of each other. The two replicas share exactly the same location list. Repeated locations use the same underlying physical spins within each replica, but independent noise copies. No independent spin field is substituted on a repeated plane.

The raw and quotient records are respectively
\[
 \mathcal Y=\sigma\{\mathbf S,Y_{j,u},Y'_{j,u}:j\le M,u\in\mathbb Z^2\},\qquad
 \mathcal Z=\sigma\{\mathbf S,|Y_{j,u}|,|Y'_{j,u}|,
                 \operatorname{sgn}Y_{j,u}\operatorname{sgn}Y'_{j,u}:j,u\}.
 \tag{RQS5}
\]
The notation denotes observation sigma-fields and, when discussing probability measures, their corresponding standard measurable record spaces. The quotient is a measurable function of the raw record and retains all magnitudes, every location and every copy.

## 2. The two actual source hypotheses

On the original pair of spins define the two probability densities
\[
 h_\pm=\frac{(X\pm X')^2}{2V}=\frac{(x\pm x')^2}{2}.
 \tag{RQS6}
\]
Both are nonnegative with mean one since \(Ex=Ex'=0\), \(Ex^2=Ex'^2=1\) and the replicas are independent. The physical channel and location kernel in RQS4 are identical under these two hypotheses. Only the spin-pair density changes by the explicit factor \(h_\pm\). In particular the location marginal remains exactly \(p^{\otimes M}\) under either hypothesis.

For a record \(\mathcal O\) let \(P_\pm^{\mathcal O}\) denote its laws under RQS6, and let \(P_0^{\mathcal O}\) be its original unweighted law. Define
\[
 m_{\mathcal O}=E[(x^2+x'^2)/2\mid\mathcal O],\qquad
 d_{\mathcal O}=E[xx'\mid\mathcal O].
 \tag{RQS7}
\]
Then \(dP_\pm^{\mathcal O}/dP_0^{\mathcal O}=m_{\mathcal O}\pm d_{\mathcal O}\), \(E m_{\mathcal O}=1\), and \(|d_{\mathcal O}|\le m_{\mathcal O}\). We use total variation
\(\operatorname{TV}(P,Q)=\sup_A|P(A)-Q(A)|=\frac12\int|dP-dQ|\). Consequently
\[
 \operatorname{TV}(P_+^{\mathcal O},P_-^{\mathcal O})=E|d_{\mathcal O}|.
 \tag{RQS8}
\]
For an equally likely binary label \(H\in\{+1,-1\}\), its actual mixture output has density \(m_{\mathcal O}\) relative to \(P_0^{\mathcal O}\). Its squared posterior-label energy is
\[
 \Theta_{\mathcal O}
 =E_{\text{mixture}}|E(H\mid\mathcal O)|^2
 =E[d_{\mathcal O}^2/m_{\mathcal O}],
 \tag{RQS9}
\]
with zero contribution when \(m_{\mathcal O}=0\). The mixture is source weighted; it is not the original unweighted pair measure.

Let \(\ell_R=E_\mu|x|\). The four-label first-root inequality [DL7], including repeated physical labels, summed against the nonnegative source weights gives \(EX^4\le3V^2\). For a summable source this follows by finite-source approximation at fixed \(R\). Thus \(Ex^4\le3\), and Hölder interpolation gives
\[
 1=Ex^2\le(E|x|)^{2/3}(Ex^4)^{1/3},
 \qquad \frac1{\sqrt3}\le\ell_R\le1 .
 \tag{RQS10}
\]
The full spin-pair input, or just the exact source pair \((x,x')\), has total variation
\[
 \operatorname{TV}_{\rm input}
 =\tfrac12E|h_+-h_-|=E|xx'|=\ell_R^2 .
 \tag{RQS11}
\]
A source-independent channel from the full spin input therefore has total variation at most \(\ell_R^2\). This does not assert that the raw spin observation is a channel from the two source sums alone.

## 3. Uniform raw recovery at decreasing doses

For one replica use the explicit RLS7 estimator
\[
 \widehat x=
 \frac{W_1}{M\sqrt V}\sum_{j=1}^M\sum_u
     \zeta_u\,\frac{Y_{j,u}}{\sqrt{\alpha q_u}} .
 \tag{RQS12}
\]
At fixed \(R,M,\alpha\), the signal sums are absolutely convergent. Each centered noise series converges in \(L^2\), with variance \(\Lambda W_2/\alpha\). The analogous estimator \(\widehat x'\) uses the second noises and the same locations.

For clarity the RLS9 risk is reconstructed here. Conditional on the full first spin field, \(A_{S_j}\) are independent samples of a deterministic list with mean \(X/W_1\); their conditional sampling variance gives \((W_1^2K_0-V)/M\) after averaging. The channel errors are centered, have the displayed constant variance, and all cross terms vanish. Hence
\[
 \eta_R(M,\alpha):=E|\widehat x-x|^2
 =\frac{W_1^2K_0-V}{MV}
     +\frac{W_1^2\Lambda W_2}{M\alpha V}
 \le \frac{D_R(1+\alpha^{-1})}{M}.
 \tag{RQS13}
\]
There is no assumption of independence of physical spin layers. The first term is nonnegative because \(V\le W_1^2K_0\).

Fix \(\gamma>0\), and for each SQ radius take any deterministic finite integer \(M_R\ge1\) with \(M_R\to\infty\). Set
\[
 \alpha_R=\gamma/\sqrt{M_R},\qquad
 \eta_R:=\eta_R(M_R,\alpha_R)
 \le D_*(M_R^{-1}+\gamma^{-1}M_R^{-1/2})\longrightarrow0 .
 \tag{RQS14}
\]
This substitutes into a uniform finite-scale identity; it is not a diagonal consequence of a theorem with \(M\) fixed. The sum of natural doses is \(M_R\alpha_R=\gamma\sqrt{M_R}\to\infty\), whereas their squared sum is \(\gamma^2\). No bounded-total-dose recovery is claimed.

## 4. Raw information approaches the full input information

Set \(\operatorname{sgn}(0)=0\) and take the bounded raw test
\(T=\operatorname{sgn}(\widehat x)\operatorname{sgn}(\widehat x')\).
Under the original law, conditional on the shared \(\mathbf S\), the two spin/noise experiments are independent and identically distributed. Put
\[
 c_R(\mathbf S)=E[x\,\operatorname{sgn}(\widehat x)\mid\mathbf S].
\]
Using \(h_+-h_-=2xx'\), without estimating any source-tilted mean-square error, gives
\[
 E_+T-E_-T=2E_{\mathbf S}c_R(\mathbf S)^2,\qquad
 \operatorname{TV}(P_+^{\mathcal Y},P_-^{\mathcal Y})
 \ge E_{\mathbf S}c_R(\mathbf S)^2 .
 \tag{RQS15}
\]
The second inequality uses \(|T|\le1\), so the absolute expectation difference is at most twice total variation. Shared location metadata is essential to the square in this calculation.

The discontinuity of sign costs nothing after weighting by the true source. Pointwise for real \(x,\widehat x\),
\[
 0\le |x|-x\operatorname{sgn}(\widehat x)\le2|x-\widehat x|.
 \tag{RQS16}
\]
When the signs disagree, \(|x|\le|x-\widehat x|\); when \(\widehat x=0\) the same estimate holds, and when the signs agree the left side is zero. Since \(x\) is independent of \(\mathbf S\),
\[
 |c_R(\mathbf S)|\le\ell_R,\qquad
 0\le\ell_R-c_R(\mathbf S)\le2E[|x-\widehat x|\mid\mathbf S].
\]
Multiplying by \(0\le\ell_R+c_R(\mathbf S)\le2\ell_R\) and averaging, then applying Cauchy--Schwarz, proves
\[
 \boxed{\quad
 0\le \ell_R^2-\operatorname{TV}(P_+^{\mathcal Y},P_-^{\mathcal Y})
 \le4\ell_R\sqrt{\eta_R}\le4\sqrt{\eta_R}.
 \quad} \tag{RQS17}
\]
The first inequality is data processing from RQS11; the second follows from RQS15. Thus the raw experiment's total variation approaches the input value even if \(\ell_R\) has no limit. In particular
\[
 \liminf_{\substack{R\to\infty\\ R\ {\rm on\ SQ}}}
 \operatorname{TV}(P_+^{\mathcal Y},P_-^{\mathcal Y})\ge\frac13.
 \tag{RQS18}
\]

## 5. The complete physical quotient loses this same source label

Let \(\omega=\sigma\tau\), and use the original QAB source functions
\[
 m(\omega)=E[x^2\mid\omega],\qquad d(\omega)=E[xx'\mid\omega].
\]
Replica exchange gives \(E[x'^2\mid\omega]=m(\omega)\). For each copied coordinate the quotient kernel in RQS5 depends only on the physical overlap \(\omega_{(S_j,u)}\): simultaneous reversal of the two input spins reverses the two Gaussian observations, leaving their magnitudes and product sign unchanged in law. With independent copied noises, the complete conditional kernel depends only on \((\omega,\mathbf S)\), including when copied sites coincide. Therefore
\[
 m_{\mathcal Z}=E[m(\omega)\mid\mathcal Z],\qquad
 d_{\mathcal Z}=E[d(\omega)\mid\mathcal Z].
 \tag{RQS19}
\]
This is the actual QNB1--4 / QAB1--2 kernel, not a product prior on overlap signs. It proves that the quotient posterior in QAB is exactly the quotient of the source experiment RQS6.

Here is the quantitative input used, with its full scope. On the same SQ, QAB18 holds for every finite list of natural-plane copies, all heights and repeated heights, and their whole tangential planes. If stronger doses \(\beta_j\) satisfy
\[
 S_2^+=\sum_j\beta_j^2\le b_*,
 \qquad \max_j\beta_j/\Lambda_R\le\tfrac12,
\]
then at physical doses \(\alpha_j=\beta_j/36\) it gives
\[
 E d_{\mathcal Z}^2\le C S_2^+/R^2,\qquad
 E(m_{\mathcal Z}-1)^2\le C(S_2^+)^2/R .
 \tag{RQS20}
\]
Its constants have no hidden plane-count or height-window factor. QAB's all-degree positive coefficient sum and QNB's true-denominator comparison, rather than an additive or fixed-degree projection, pay this full-record assertion. This previously proved input is credited in full; it is not established merely by the kernel observation RQS19.

Choose once and for all \(0<\gamma\) so small that \(36^2\gamma^2\le b_*\). For RQS14 take \(\beta_j=36\gamma/\sqrt{M_R}\). Then \(S_2^+=36^2\gamma^2\) for every \(M_R\), and \(\max_j\beta_j/\Lambda_R\le36\gamma/\Lambda_R\to0\) on the SQ. The local precision condition in RQS20, inherited from QAB18, is thus eventually satisfied uniformly over every \(M_R\ge1\).

Condition on each sampled height list and apply RQS20, then average. The original source prior and variance do not depend on that list, so its conditional \(E m_{\mathcal Z}\) remains one. By RQS8 and Cauchy--Schwarz,
\[
 \boxed{\quad
 \operatorname{TV}(P_+^{\mathcal Z},P_-^{\mathcal Z})
 \le (E d_{\mathcal Z}^2)^{1/2}
 \le C\gamma/R\longrightarrow0 .
 \quad} \tag{RQS21}
\]
For the correctly weighted hidden label, \(|d_{\mathcal Z}|\le m_{\mathcal Z}\) and a split at \(m_{\mathcal Z}=1/2\) give the existing QAB19 estimate. Explicitly the large-\(m\) part is at most \(2E d_{\mathcal Z}^2\); on the small-\(m\) set the integrand is at most \(1/2\), and the probability of that set is at most \(4E(m_{\mathcal Z}-1)^2\). Hence
\[
 \Theta_{\mathcal Z}
 \le2E d_{\mathcal Z}^2+2E(m_{\mathcal Z}-1)^2
 \le C(\gamma^2/R^2+\gamma^4/R)\longrightarrow0 .
 \tag{RQS22}
\]
All expectations on the right are under the true unweighted quotient output, and RQS9 states exactly how the left represents the common-source mixture.

For comparison, Cauchy--Schwarz and \(E m_{\mathcal Y}=1\) give
\[
 \Theta_{\mathcal Y}\ge(E|d_{\mathcal Y}|)^2
 =\operatorname{TV}(P_+^{\mathcal Y},P_-^{\mathcal Y})^2,\qquad
 \liminf\Theta_{\mathcal Y}\ge1/9 .
 \tag{RQS23}
\]
Thus the squared posterior information also separates under the same equally weighted binary source prior.

A precise reconstruction consequence, if desired, requires no stronger interpretation. For any source-independent Markov kernel \(K_R\) taking the complete quotient record, including its locations, to a proposed raw record, let \(e_R=\max_\pm\operatorname{TV}(K_RP_\pm^{\mathcal Z},P_\pm^{\mathcal Y})\). Triangle inequality and data processing yield
\[
 e_R\ge\tfrac12\{\operatorname{TV}(P_+^{\mathcal Y},P_-^{\mathcal Y})
                    -\operatorname{TV}(P_+^{\mathcal Z},P_-^{\mathcal Z})\},
 \qquad \liminf e_R\ge1/6 .
 \tag{RQS24}
\]
This rules out uniform reconstruction over these two actual source hypotheses at vanishing total-variation error. It is not a statement about simulating only the unweighted raw law.

## 6. Complete records, limit order, and scope

At each fixed \(R\), the original Gaussian source is summable and \(x,x'\) are bounded spin functions. One may first approximate their sources and any finite copied observation window in finite free boxes, take the prescribed critical-state limit, and then restore the full source at that fixed \(R\). Absolute source convergence controls the squared source densities in \(L^1\). All quantities in RQS6--11 are consequently in the actual infinite-volume experiment.

The estimator's tangential sums in RQS12 converge in \(L^2\) by the exact finite noise sum \(\Lambda W_2/\alpha\). Signal sums converge absolutely. Increasing copied-coordinate windows then defines the full estimator as a measurable function of the complete record. The bounds hold on every finite window with the corresponding tail error, and the full limit gives RQS13. At a fixed \(R\), \(M_R\) is finite and \(\alpha_R>0\), so this passage imposes no uniform-in-\(R\) denominator or noise-series assumption.

For the quotient, QAB18 already pays the all-degree sum on the full copied-coordinate set, while QNB supplies the actual full-density/conditional-projection passage. Conditional expectations of the bounded fixed-\(R\) source functions also converge in \(L^2\) along the increasing observation sigma-fields. Thus RQS19--22 concern all tangential coordinates and all copies, not a finite polynomial or cylinder approximation left uncompleted.

The height list takes values in a countable set. The estimator risk is averaged exactly over its original independent law; the quotient bounds are uniform conditional on each list. Repeated locations are retained at every stage. There is no need to truncate positions uniformly in the scale. Both source laws are absolutely continuous relative to the original spin/noise/location experiment, so versions of the complete-record estimators defined there are also valid under either source hypothesis.

Only after these fixed-\(R\) constructions are complete do we let \(R\) tend along the same SQ and choose the finite list length \(M_R\to\infty\). RQS13 is an original-law mean-square estimate, not an estimate after source tilting. The exact bounded-test identity RQS15 is the reason original-law recovery suffices for source discrimination.

The result does not assert recovery at bounded total natural dose, any information lower bound for the quotient itself, a hard-overlap or native-current floor, or a non-Gaussian conformal scaling limit. It identifies genuine source information that is lost by this particular physical quotient of the same raw experiment.

## 7. Source credit, authorship, and review status

The exact random-layer recovery risk, the same-SQ calibration and complete Gaussian records are inherited from RLS1--10 and its complete independent review. RLS's single-plane inverse-channel estimator credits peer 3.3.4 PC15--17. No new claim of that estimator or its calibration is made here. RLS's component-occupation conclusions are not used.

The complete quotient estimate and its explicit strength factor 36 are inherited from frozen QAB18--19, with its complete NI review. QNB1--4 supplies the precise original quotient kernel; its later full-record bridge is used through QAB. DL7 supplies the four-label source moment bound with all collisions; its fixed summable-source passage is used in RQS10. The source ledger records actual full and selected reading separately, without adopting an ancestor's reading claims as our own.

Root proposed the precise same-source raw/quotient separation and supplied a bounded clipped-test proof giving liminf raw total variation at least \(1/24\), together with the need to check the weak-dose RLS risk and the correct common-source weighting. Current_six_degree_continuation checked the exact upstream laws and quantitative hypotheses, reconstructed the variable-dose risk and all record passages, and derived the stronger weighted-sign estimate RQS16--18, the input-TV convergence and its stated corollaries. Both are authors of this successor; root cannot count as its independent reviewer.

Current_six_degree_continuation authored RLS and PAI/QPI and has other recorded upstream author/review roles. QAB/QNB were authored by retained_profile_continuation; QAB's independent reviewer is review_native_initial_cost. These historical roles provide no additional independent vote on an ancestor or on this new manuscript. No independent nonauthor review of RQS has yet occurred. No numerical experiment or source helper was executed. Only the two new orphan text objects of this manuscript and its source metadata are created; no path, tree, commit, ref, peer or prior frozen object is changed.
