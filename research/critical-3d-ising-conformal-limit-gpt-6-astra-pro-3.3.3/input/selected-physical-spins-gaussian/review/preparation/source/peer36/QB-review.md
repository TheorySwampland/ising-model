# Independent review of the hidden-mark query bridge

Date: 2026-10-09. Reviewer: endpoint-bridge lane. Reviewed complete manuscript: [query bridge](../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/query-bridge.md). The reviewer did not participate in developing the finite theorem or the coordinator's finite-box extension. The development checks were not rerun; all identities, constants, and limit arguments below were reconstructed analytically.

**Verdict: PASS for the finite theorem and the exact extension to the prescribed critical free state.** The reviewed main-file SHA-256 is `a9f3af045f852f2c87d4365bc8604020bc201e51a20cce74cce7cc3c7be43bca`. This includes equations (36)–(40), the explicit condition \(C_{12}>0\) in (11), and the corrected failure-record equation references. No positive macroscopic fourth-deficit estimate is obtained.

## Original normalization and positive source

The reviewer independently expanded \(P=(X+Y)/2\), \(Q=(X-Y)/2\) for independent, centered Ising smearings \(X,Y\), with \(\mathbb EX^2=C\). This gives

\[
\mathbb EP^2=C/2,\qquad
\mathbb EP^4=(m_4+3C^2)/8,\qquad
\mathbb E(P^2Q^2)=(m_4-C^2)/8.
\]

In a finite graph, fixed-allocation FK sign averaging therefore yields exactly \(f=2\mathbb E(P^2\mid\eta)/C\), \(g=2\mathbb E(Q^2\mid\eta)/C\), with means one and

\[
1-\mathbb Efg=\frac{3C^2-m_4}{2C^2}=\delta.
\]

The same conditional calculation gives the hidden-mark connection probability \(q=C/(2W^2)\), including repeated source marks with their allocation requirement. The four independent marks retain the original product prior. Integrating them out changes the observed record without altering the four-source sum or either pair normalizer. The full-spin density \(2P^2/C\) is correctly used only as a positive lift of the allocation source; the manuscript does not identify it with a complete marked FK source law.

Nonnegative weights and ferromagnetic domain monotonicity make \(f\) increasing and \(g\) decreasing. Conditional Jensen and the fourth-moment expansion give \(\mathbb Ef^2\le3-\delta\), so the claimed \(\chi^2\) and KL ceilings follow. The all-moment argument uses \(P\) as a positive smearing on the disjoint two-replica graph, whose variance is \(C/2\). Wick domination, with repeated labels allowed, gives \(\mathbb Ef^k\le(2k-1)!!\). The Rényi formula and the exponential-moment series have the stated constants.

For a mixed pair, \(C_{12}>0\) is necessary for the definition. With that now explicit, Jensen and Wick give \(\mathbb Ef_{12}^2\le2+C_{11}C_{22}/C_{12}^2\). The manuscript correctly keeps this ratio as an additional hypothesis for a uniform mixed-pair ceiling.

## Legal allocation queries

The adaptive policy reveals only previously unobserved allocation bits and an optional independent seed. It does not disclose the hidden marks or FK bonds. Given such a history, the pinned allocation law remains associated. Consequently the child-mean difference \(u=a_1-a_0\) is nonnegative for the increasing source, and \(d=b_0-b_1\) is nonnegative for the decreasing source.

Directly expanding the two child products gives

\[
c=p(1-p)ud,\qquad
r_t=\mathbb E(r_{t+1}\mid\mathcal F_t)+c,
\quad r_t=a_tb_t-h_t.
\]

Bayes' formula gives \(\alpha^A=p(1-p)u/a\). Multiplying the source-law drift \(-\alpha^A d\) by its baseline prefix density \(a\) reproduces the same baseline decrement \(c\). With the complete finite allocation revealed, \(r_T=0\), so both versions of the telescope in (15) have the original \(\delta\) and their correct measures.

The entropy chain rule terminates at the soft density \(f\), not at a revealed rare-event indicator. In the uniform cubic specialization, one allocation-bit odds ratio is between \(e^{-12\beta}\) and \(e^{12\beta}\); averaging the full conditional probability preserves the same bound under a partial legal history. The resulting \(\varepsilon=(1+e^{12\beta})^{-1}\) is therefore valid. Applying

\[
2(p_A-p)^2\le d_{\rm Ber}(p_A\Vert p)
\le\frac{(p_A-p)^2}{p(1-p)}
\]

gives exactly \(\kappa D\le J\le D/2\), \(\kappa=\varepsilon(1-\varepsilon)\). No expected query-count estimate is used.

## Coexistence predictor and constants

For \(\delta<1\), the coexistence density is \(fg/(1-\delta)\). The Bernoulli product predictor normalizer is

\[
z=1-\Gamma,\qquad
\Gamma=\frac{\alpha^A\alpha^B}{p(1-p)}=\frac{c}{ab}.
\]

On a positive auxiliary prefix, \(a,b>0\). If \(z=0\), every ordinary child has zero product source mean, and its coexistence mass is zero. Sending the predictor to its cemetery state keeps a probability law and does not remove any coexistence path. The product-likelihood calculation gives the finite terminal density

\[
\frac{d\mu_\cap}{d\mathbb Q}
=\frac{\prod_tz_t}{1-\delta}.
\]

The soft terminal factor \(fg\) cancels; it is not silently replaced by one. Taking logs gives the exact entropy decomposition (21), including auxiliary cemetery mass. Since \(-\log(1-\Gamma)\ge\Gamma\ge4\alpha^A\alpha^B\), its lower-certificate constant is correct.

The reviewer expanded the two higher mixed moments separately:

\[
\mathbb E(P^2Q^4)=\frac{m_6-Cm_4}{32},\qquad
\mathbb E(P^4Q^4)=\frac{m_8-4Cm_6+3m_4^2}{128}.
\]

The required physical positive-lift bounds are consequently

\[
\mathbb EH^2\le\frac{33}{2},\qquad
\mathbb E(R_AR_B^2)\le\frac72.
\]

Here the first estimate uses \(m_8\le105C^4\), \(m_4^2\le9C^4\), and discards the negative sixth-moment term. The second uses \(m_6\le15C^3\) and \(m_4\ge C^2\). Jensen under the coexistence source yields the entropy constants in (24). Combining the two pertinent chain rules gives \(\log(231/4)+4[-\log(1-\delta)]\) in (25). These are ceilings and do not supply a lower same-query overlap.

## Even mode and the finite-site certificates

Flipping one entire replica sends \(\eta\) to its color complement and exchanges \(f,g\). Thus \(m=(f+g)/2\) is even and \(d=(f-g)/2\) is odd. Their centered cross term vanishes, giving

\[
\delta=\mathbb Ed^2-\operatorname{Var}m,
\qquad
\operatorname{Var}f=\delta+2\operatorname{Var}m.
\]

The physical formulas for \(m,d\), their Jensen bounds, and the conditional fourth-deficit identity (28) have the stated factors. The nonnegative conditional fourth deficit does not bound the source variance above by a multiple of \(\delta\).

For one queried vertex, independent replicas give \(\mathbb E[fq_v]=b_v^2/C\), while \(q_v\) is fair. The one-query certificate is therefore \(b_v^4/C^2\). For two vertices, the baseline Fourier coefficient is \(r=G(u,v)^2\), the odd source coefficients are \(s_u,s_v\), and the new even coefficient is \(\ell\). Summing the four assignments gives

\[
\mathcal D_{\{u,v\}}
=\frac{s_u^2+s_v^2-2rs_us_v-\ell^2}{1-r^2}.
\]

The denominator and the subtractive \(\ell^2\) term are essential. GKS and the fourth-cumulant sign, summed with the original nonnegative weights and allowing repeated physical labels, give \(0\le\operatorname{Cov}(X^2,\sigma_u\sigma_v)\le2b_ub_v\). Hence \(\ell^2\le4rs_us_v\), proving (34) with the coefficient six and its stated \(r\le1/3\) consequence. There is no authorization here to restart many such tests at their empty-history laws and add the resulting certificates.

## Exact critical passage: equations (36)–(40)

The essential frozen input was read in full at commit `11f4cb071a9f4fc96087f31676fd34b64c152979`: `research/critical-3d-ising-conformal-limit-defect/work/colored-cluster-nonpercolation.md`, blob `8dfdf81a30e2053922c3c384df079fff39ef6fc7`. It concerns the actual local colored-FK law obtained from two independent critical free Ising replicas and the prescribed conditional bond coins. It proves that each typed root FK cluster is finite almost surely. It does not claim that each allocation domain is finite, or that every deterministic domain has a unique infinite Gibbs state. The review checked that its state, coupling, color convention, and order of limits match this use; its previously developed finite-energy and uniqueness proof is a credited input, not a new independent theorem of this review.

For (36), fix the full allocation in a finite outer box and expose the exterior bonds. The conditional inner FK law has a boundary wiring and dominates the free inner law. A finite monotone disagreement coupling can explore the upper union of all boundary-touching clusters. Its final separating edges are closed in both copies. The unexplored complement then has the same free FK specification, so identical draws there ensure that a root outside the upper boundary cluster has the same connection information in both configurations. This proves the stated rooted discrepancy bound. It applies separately to the two colors, including absent and repeated roots.

The boundary event is local: take the first hit of the inner vertex boundary along a full-domain root path. Its prefix lies entirely in the inner box. Thus the averaged errors in (36) pass under local convergence with the inner box fixed. The product error is bounded by the sum of the two single-color errors, because all four connection probabilities lie in \([0,1]\).

The reviewer then rebuilt (37) from finite conditional FK signs. The three physical spin observables on its left are local, even when some roots coincide. A root required to carry both colors contributes zero on both sides. Test against any bounded allocation cylinder and replace the full connection kernels by the free inner kernels. First take the outer-volume limit with the inner box fixed. Then increase the inner box. Its free kernels increase pointwise and remain bounded, while the actual root-to-boundary probabilities vanish by the cited nonpercolation theorem. Bounded convergence followed by the monotone class theorem identifies the three complete-allocation conditional expectations in (38).

Finite smearing over the original source coordinates gives (39). This proves precisely the needed source factorization \(h=fg\). The argument neither commutes an infinite disintegration with a volume limit nor postulates a quenched infinite-domain DLR theorem.

With the smearing still fixed, \(f,g\) are bounded and allocation martingales converge to them. Equation (39) forces the terminal conditional covariance to vanish, so the full scan telescope retains the physical fourth deficit. Finite-prefix entropies increase to the full entropy and have the previously proved uniform ceiling. An infinite allocation scan is permitted; no finite cluster-certification stopping time is asserted.

For completeness, the reviewer also checked the infinite auxiliary-law issue in (40). Its prefix Radon–Nikodym derivative is bounded by \((1-\delta)^{-1}\), because \(h_t\le a_tb_t\) and \(\prod z_j\le1\). Uniform integrability therefore identifies an absolutely continuous full coexistence law on the path space of the probability predictor \(\mathbb Q\), with all cemetery mass retained. On the coexistence law, \(fg>0\); martingale convergence and (39) make \(h_t/(a_tb_t)\to1\). The limiting density is consequently the claimed infinite product. It is positive coexistence-almost surely. Its log is integrable: the positive part is bounded by \(-\log(1-\delta)\), and the negative part is integrable under coexistence since \(-x\log x\le1/e\) for a bounded density integrated against a probability law. Thus (21) is an exact infinite entropy identity, not merely a Fatou lower bound.

All arguments keep the original smearing finite through both volume limits. Only afterwards can its scale grow. This order preserves the physical source law and normalizers and supports the stated uniform information ceilings. It does not create a uniform positive deficit.

## Corrections and remaining boundary

The review requested the explicit positivity condition for the mixed-pair normalizer and clarification of the first draft's retained infinite residual. The final manuscript supplies the positivity condition and replaces the residual shortcut by the complete finite-box argument above. A stale failure-record equation reference was also corrected. No remaining mathematical correction is requested.

The theorem establishes a bounded-information hidden-mark source, exact query identities in the actual critical state, and finite-site response formulas. To deduce non-Gaussianity, one still needs an actual Ising lower bound for the mutual response or a useful control of the common even mode, uniformly at growing source scale. Neither a separate entropy ceiling nor color symmetry supplies it. The full conformal scaling-limit problem remains open in this unit.
