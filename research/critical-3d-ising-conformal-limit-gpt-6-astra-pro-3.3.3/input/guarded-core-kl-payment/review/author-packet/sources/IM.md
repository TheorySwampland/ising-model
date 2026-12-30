# Initial full-Gaussian source-response moments on the same H/SQ scales

2026-10-08 UTC. Ising 3.3.1; author-stage scratch candidate by `peer_audit_a` for P25. Repository reference inspected: `af963525edfaa99e6a50b92c84ebebe627a43117`. No repository file, peer unit, branch or remote ref was changed. Independent nonauthor review is still required before adoption.

## 1. Result and exact scope

For the actual critical nearest-neighbor zero-field free Ising state on \(\mathbb Z^3\), the initial first-color response has uniformly bounded moments of every fixed finite order under the **full, uncut Gaussian original ordered-pair law**, on each family of real scales satisfying the one fixed H envelope below. The existing integer H/SQ families meet that envelope. This proof neither declares arbitrary real scales H-regular nor intersects a new sequence with an existing one.

The new input beyond a bounded macroscopic source sector is an exponentially weak **original-lattice** lower covariance envelope, relative to the full Gaussian susceptibility. Axial transfer positivity extends a fixed-annulus calibration to arbitrarily distant marks; the full Gaussian source then pays that exponential loss. This argument does not apply to a graph after adaptive query deletions.

The precise antecedent in peer Ising 3.3.3 is [CIC], fully read at the fixed reference: CIC7–CIC11 calibrate the same SQ Gaussian normalizer and original pair probabilities; CIC16 proves bounded initial height on every pair inside its core cube. Its CIC19? explicitly leaves the later distinguished-query height unpaid. The present theorem extends the initial-height control to all endpoint positions in the original Gaussian mixture, with every finite moment. It does not resolve CIC19?, cumulative-clock uniform integrability, positive original capture, any fixed positive fourth-deficit floor, or O1–O5.

Write
\[
 G(z)=\langle\sigma_0\sigma_z\rangle_{\beta_c},\qquad
 g(n)=G(ne_1),\qquad t=\tanh\beta_c\in(0,1).
 \tag{IM1}
\]
All covariance and spin expectations in this note are those of the actual infinite critical state. Set, for real \(L\ge1\),
\[
 \begin{gathered}
 w_L(a)=e^{-|a|_2^2/(2L^2)},\qquad
 M_L=\sum_aw_L(a)\sigma_a,\\
 F_L(a)=\sum_xw_L(x)G(a-x),\qquad
 \Theta_L=F_L(0),\qquad V_L=\langle M_L^2\rangle=\sum_aw_L(a)F_L(a).
 \end{gathered}
 \tag{IM2}
\]
Every sum is absolutely convergent at fixed \(L\), since \(w_L\in\ell^1\) and correlations are bounded by one. No target cutoff is part of these definitions.

Let \(\mathcal H\subset[1,\infty)\) be any family with one constant \(A<\infty\) such that, at every \(L\in\mathcal H\),
\[
 G(z)\le
 \begin{cases}
 A\Theta_LL^{-3/2}(1+|z|_\infty)^{-3/2},&|z|_\infty\le L,\\
 A\Theta_LL^{-3},&|z|_\infty>L.
 \end{cases}
 \tag{IM-H}
\]
Constants below may depend on \(A\), the fixed model and a specified moment order, but not on \(L\in\mathcal H\), the endpoints, or \(\delta_L\). No vanishing-deficit premise is imposed.

### Relation to the inherited H/SQ statements

The own-unit [NB] §5, NB12 states this same pointwise bound with \(\chi_N=\sum_{|z|_\infty\le N}G(z)\) in place of \(\Theta_N\), on its common H/SQ scales. On \(Q_N\), \(w_N\ge e^{-3/2}\), so \(\chi_N\le e^{3/2}\Theta_N\); hence NB12 directly implies IM-H with one enlarged constant. Conversely its outer bound and the full Gaussian sum give \(\Theta_N\le C\chi_N\). Thus this is the existing full-source normalization, not an additional power normalization.

The inherited H condition is \(H_m/H_N\le C_H(m/N)^{1/2}\), where \(H_m=\sum_{k\le m}(k+2)g(k)\); NB records the accompanying susceptibility comparisons and the fact that its SQ radii satisfy this same H condition. The proof here uses IM-H itself. It does not derive the existence of H/SQ scales anew and does not add arbitrary Gaussianizing scales to those lists.

Peer [CIC] uses its own already selected \(R_j=\lfloor n_j/16\rfloor\), \(h_j=g(n_j)\), with
\(g(r)\le C_{\rm rec}h_j[(n_j+1)/(r+1)]^{3/2}\) for \(r\le n_j\). CIC8 proves \(\Theta_{R_j}\asymp h_jR_j^3\). For \(r\le R_j\), upper MMS and that envelope give the inner bound in IM-H. At \(r>R_j\), axial monotonicity and the bound at \(\lfloor R_j\rfloor=R_j\) give its outer bound. Therefore this same existing CIC SQ list also meets IM-H. No equality of independently selected H/SQ lists is asserted.

## 2. Established original-lattice facts and full Gaussian marginals

The primary source [ADC], by M. Aizenman and H. Duminil-Copin, supplies MMS (Proposition 5.1, (5.3)), axial transfer positivity (Appendix A.3, Proposition A.6, (A.22)–(A.23)), and GKS/four-point inequalities (§3.2, (3.10)–(3.11)). These are dimension-independent inputs; its four-dimensional main theorem is unused.

In particular,
\[
 g(|z|_1)\le G(z)\le g(|z|_\infty),\qquad
 g(n)=\int_{[0,1]}\lambda^n\,d\nu(\lambda),\quad \nu\ge0,
 \quad\nu([0,1])=g(0)=1.
 \tag{IM3}
\]
IM3 is **axial**. The cited finite-tube proof (A.24)–(A.31) uses a positive semidefinite one-step transfer matrix (mid-edge reflection) and squared single-spin matrix elements, with normalized eigenvalues in \([0,1]\); it applies at \(\beta_c\). No off-axis transverse Fourier weight is assumed positive. Thus even-step repair is unnecessary.

The full Gaussian row bounds, already in QH5 and FB10 and rechecked directly in CIC9, are
\[
 w_L(a)\Theta_L\le F_L(a)\le\Theta_L,
 \qquad cL^3\Theta_L\le V_L\le CL^3\Theta_L.
 \tag{IM4}
\]
Here is a direct explanation to fix the Fourier sign and tail conventions. Translation-invariant spin covariance is positive definite. Its positive measure on the Brillouin torus represents \(G\). The discrete Gaussian has nonnegative Fourier transform, by the Poisson identity
\[
 \widehat w_L(k)=(\sqrt{2\pi}L)^3
       \sum_{m\in\mathbb Z^3}e^{-L^2|k+2\pi m|_2^2/2}>0.
\]
The triangle inequality in that positive integral gives \(F_L(a)\le F_L(0)\). This Fourier positivity is a separate statement from axial transfer positivity. Evenness of \(G\) gives the other bound without a Fourier argument:
\[
 F_L(a)=w_L(a)\sum_z w_L(z)G(z)
               \cosh(a\cdot z/L^2)\ge w_L(a)\Theta_L.
\]
Multiplying by \(w_L(a)\) and summing proves IM4, since both \(\sum_aw_L(a)\) and \(\sum_aw_L(a)^2\) are between fixed positive multiples of \(L^3\) for \(L\ge1\).

Define the unchanged ordered-pair probability and its endpoint marginal by
\[
 \pi_L(a,b)=\frac{w_L(a)w_L(b)G(a-b)}{V_L},\qquad
 \rho_L(a)=\sum_b\pi_L(a,b)=\frac{w_L(a)F_L(a)}{V_L}.
 \tag{IM5}
\]
They are genuine probabilities, with every ordered and repeated label retained. Correlations between any two sites are positive: the GKS product bound along a shortest nearest-neighbor path and \(G(e_1)\ge t\) give
\[
 G(a-b)\ge t^{|a-b|_1}>0.
 \tag{IM6}
\]
IM4 immediately gives the two-sided endpoint bounds
\[
 cL^{-3}e^{-|a|_2^2/L^2}
 \le\rho_L(a)\le CL^{-3}e^{-|a|_2^2/(2L^2)}.
 \tag{IM7}
\]
All results through IM7 hold at every real \(L\ge1\), independently of IM-H.

## 3. Exact initial density and Rényi identity

The first-color initial response and one comparison density are
\[
 Z_L(a,b)=\frac{\langle\sigma_a\sigma_bM_L^2\rangle}
                   {G(a-b)V_L},\qquad
 T_L(a,b)=\frac{F_L(a)F_L(b)}{G(a-b)V_L}.
 \tag{IM8}
\]
These are initial quantities on the unchanged lattice. In SE/KS notation \(Z_L=R_{1,0}/V_L\). The exact algebraic cancellation is
\[
 \boxed{\quad
 \pi_L(a,b)T_L(a,b)=\rho_L(a)\rho_L(b),\qquad
 T_L=\frac{d(\rho_L\otimes\rho_L)}{d\pi_L},\qquad
 E_{\pi_L}T_L=1.
 \quad}
 \tag{IM9}
\]
For every \(p>1\), as an identity of nonnegative extended quantities,
\[
 E_{\pi_L}T_L^p=E_{\rho_L\otimes\rho_L}T_L^{p-1},\qquad
 D_p(\rho_L\otimes\rho_L\Vert\pi_L)
 =\frac1{p-1}\log E_{\pi_L}T_L^p.
 \tag{IM10}
\]
Thus the relevant initial integrability is the Rényi divergence in the displayed direction, from independent endpoint marginals to the correlated original pair.

The ordinary GKS inequalities with pairings \(ab|xy\) and \(ax|by\), and the Lebowitz four-point upper bound, hold with all coincident labels. Multiplication by \(w_L(x)w_L(y)\) and summation give
\[
 \boxed{\qquad \max\{1,T_L(a,b)\}\le Z_L(a,b)
                    \le1+2T_L(a,b).\qquad}
 \tag{IM11}
\]
Consequently a uniform \(L^p(\pi_L)\) estimate on \(Z_L\) is equivalent, up to fixed elementary constants, to one on \(T_L\). For a repeated original pair \(a=b\), \(Z_L=1\); IM11 then also implies \(T_L(a,a)\le1\), as directly follows from covariance Cauchy–Schwarz.

At first order the exact complete-mixture identity is
\[
 E_{\pi_L}Z_L=\frac{\langle M_L^4\rangle}{V_L^2}
             =3-2\delta_L.
 \tag{IM12}
\]
It is the inherited SE6 cancellation. IM12 is not a higher-moment estimate.

## 4. An exponential relative lower envelope on H scales

**Lemma IM-A.** Under IM-H there exist constants \(c,C>0\), uniform over \(L\in\mathcal H\), such that
\[
 \boxed{\qquad
 G(z)\ge c\,\frac{\Theta_L}{L^3}
                  \exp[-C|z|_1/L]
 \quad (z\in\mathbb Z^3).\qquad}
 \tag{IM13}
\]

**Proof.** First suppose \(L\) exceeds a fixed threshold to be chosen. The number of points on the sup-norm shell of radius \(r\) is at most \(C(r+1)^2\). For \(0<\epsilon<1\), the inner part of \(\Theta_L\) obeys
\[
 \sum_{|z|_\infty\le\epsilon L}w_L(z)G(z)
 \le CA\Theta_LL^{-3/2}
             \sum_{r\le\epsilon L}(r+1)^{1/2}
 \le C'A\Theta_L(\epsilon+L^{-1})^{3/2}.
 \tag{IM14}
\]
Fix \(\epsilon>0\) small enough, and then the lower threshold for \(L\) large enough, that this is at most \(\Theta_L/4\). The onsite contribution is included.

For \(M>2\), the outer part satisfies
\[
 \sum_{|z|_\infty>ML}w_L(z)G(z)
 \le A\Theta_LL^{-3}\sum_{|z|_\infty>ML}w_L(z).
 \tag{IM15}
\]
Uniformly for \(L\ge1\), the last Gaussian tail divided by \(L^3\) tends to zero as \(M\to\infty\). For example, compare the unit lattice cubes with the Gaussian of one fixed broader variance. Fix \(M\) large enough that IM15 is at most \(\Theta_L/4\). Both \(\epsilon\) and \(M\) are now fixed constants, not growing truncations of the source.

At least \(\Theta_L/2\) remains in \(\epsilon L<|z|_\infty\le ML\). Put \(m=\lfloor\epsilon L\rfloor\). Upper MMS and monotonicity bound every covariance in that annulus by \(g(m)\). Its cardinality is at most \(C_ML^3\); as \(w_L\le1\),
\[
 g(m)\ge c_0\Theta_L/L^3.
 \tag{IM16}
\]
Let \(n=2\lfloor\epsilon L/4\rfloor\). Increasing the fixed scale threshold if needed, \(\epsilon L/4\le n\le\epsilon L/2\le m\), and \(n/2\) is an integer comparable to \(L\). Therefore
\[
 g(n)\ge g(m)\ge c_0\Theta_L/L^3,
 \qquad
 g(n/2)\le C_0\Theta_L/L^3.
 \tag{IM17}
\]
The second inequality is exactly the inner bound in IM-H at the axial point \((n/2)e_1\). It is not a bound on a new scale. Set \(K=\max\{1,C_0/c_0\}\); then \(g(n/2)/g(n)\le K\).

The positive measure in IM3 makes \(h(s)=\int_{[0,1]}\lambda^s\,d\nu(\lambda)\) positive and log convex for \(s>0\), by Hölder. Positivity at positive integers follows also from IM6. Convex secant slopes give, for every integer \(r\ge n\),
\[
 \begin{aligned}
 \log g(r)&\ge\log g(n)
  +\frac{2(r-n)}n[\log g(n)-\log g(n/2)]\\
 &\ge\log(c_0\Theta_L/L^3)-\frac{2(r-n)}n\log K .
 \end{aligned}
 \tag{IM18}
\]
For \(0\le r<n\), monotonicity gives \(g(r)\ge g(n)\). Since \(n\ge\epsilon L/4\), these two cases imply
\[
 g(r)\ge c\Theta_LL^{-3}e^{-Cr/L}\qquad(r\ge0).
\]
Lower MMS at \(r=|z|_1\) proves IM13 for large H scales.

There is no discreteness assumption on \(\mathcal H\) hidden in the bounded-scale remainder. For \(1\le L\le L_*\), \(\Theta_L/L^3\le\sum_zw_{L_*}(z)<\infty\), and IM6 gives the desired bound uniformly after taking \(C\ge L_*\log(1/t)\) and decreasing \(c\). This completes the proof for every \(L\in\mathcal H\). \(\square\)

IM13 is a scale-relative exponentially weak lower envelope. It is not a two-sided critical power law, a lower covariance bound uniform over arbitrary deleted domains, or a transfer of original-lattice MMS to an NS remaining graph.

## 5. All finite moments under the original Gaussian pair law

**Theorem IM-B.** For every fixed finite \(p\ge1\),
\[
 \boxed{\quad
 \sup_{L\in\mathcal H} E_{\pi_L}T_L^p<\infty,
 \qquad
 \sup_{L\in\mathcal H} E_{\pi_L}Z_L^p<\infty.
 \quad}
 \tag{IM19}
\]
Equivalently, the Rényi divergences in IM10 are bounded on the same family, for each fixed \(p>1\).

**Proof.** IM4 and IM13 imply the pointwise bound
\[
 T_L(a,b)\le C\exp(C|a-b|_1/L).
 \tag{IM20}
\]
For \(p>1\), use the exact density IM10, then IM7 and \(|a-b|_1\le|a|_1+|b|_1\):
\[
 \begin{aligned}
 E_{\pi_L}T_L^p
 &=E_{\rho_L\otimes\rho_L}T_L^{p-1}\\
 &\le C^{p-1}
 \left[CL^{-3}\sum_a
  \exp\left(-\frac{|a|_2^2}{2L^2}
             +C(p-1)\frac{|a|_1}L\right)\right]^2.
 \end{aligned}
 \tag{IM21}
\]
For any fixed \(b\ge0\), Young's inequality gives
\(b|a|_1/L\le |a|_2^2/(4L^2)+3b^2\). The remaining Gaussian lattice sum is at most \(CL^3\), uniformly for real \(L\ge1\). Thus IM21 is bounded by a constant depending only on \(p\) and the fixed constants. No Gaussian mark tail is dropped. The case \(p=1\) is IM9. Finally IM11 and \((u+v)^p\le2^{p-1}(u^p+v^p)\) prove the second assertion. \(\square\)

For completeness, every fixed real scale has every finite initial moment even without IM-H. Use IM6 in the definition of \(T_L\), the finite bound \(F_L\le\sum w_L\), and Gaussian decay in the two original weights. The resulting constants can grow with \(L\). On bounded real intervals the same comparison is uniform. This fixed-scale fact does not prove \(\sup_{L\ge1}E Z_L^p<\infty\).

## 6. What the estimate transfers under the original NS law

Let \(\mathbf P_L\) denote the complete original sourced-plus-vacuum NS law, whose initial ordered pair has law \(\pi_L\). Its initial sigma field \(\mathcal F_0\) retains that pair. Put \(z_k=R_{1,k}/V_L\), frozen after \(\tau\), and \(A_1=\mathcal X_1/V_L\). The source-by-source critical killed-tail identity KS9 gives
\[
 E_{\mathbf P_L}[A_1+V_{H_\tau}(w_L)/V_L\mid\mathcal F_0]
 =Z_L.
 \tag{IM22}
\]
For an event \(E\in\mathcal F_0\), Hölder and IM19 imply
\[
 E_{\mathbf P_L}[A_1\mathbf1_E]
 \le E_{\pi_L}[Z_L\mathbf1_E]
 \le C_p\,\pi_L(E)^{1-1/p}.
 \tag{IM23}
\]
The same last bound applies to \(E_{\mathbf P_L}[z_T\mathbf1_E]\) for any stopping time \(T\), with stopping at \(\tau\) understood. For bounded \(T\) this is the nonnegative supermartingale inequality; for an unbounded \(T\), use bounded stopping and Fatou. Thus initial endpoint sets of small original probability cannot hide positive normalized response or extinction mass on H scales. This is an initial-mark transfer under the existing original law.

There is **no corresponding conclusion here for an event selected from later history**. If \(E\in\mathcal F_T\), the analogous future-extinction bound involves \(E[z_T\mathbf1_E]\). IM19 controls \(z_0\), not \(z_T\), and gives no upper bound on the latter expression. A nonnegative supermartingale may have large later values after rare allowed histories even if its initial value is bounded. The usual weak first-moment maximal inequality does not estimate response-weighted mass on those histories; an initial \(L^p\) estimate cannot be substituted into a terminal \(L^p\) Doob bound.

This limitation already has an exact peer calibration: [RHC] §§4–6, RHC14–RHC22, give induced cubic cycles at fixed coupling with \(z_0\le1/t\) on every initial atom, but divergent cumulative-extinction \(p\)-moments for every \(p>1\). The same calculation displays the large \(z_1\) after its first query. Its two-site source and thin finite domains are outside the present critical full-Gaussian setting. It is cited to refute the abstract inference, not as an actual-lattice counterexample or a new result of this note. The remaining critical problem is still later height or another genuinely original-law capture estimate.

## 7. Why no all-real uniform theorem is claimed

The proof needs IM-H to supply mass outside a fixed small Gaussian core and calibrate two axial values a fixed fraction of \(L\) apart. The presently quoted H/SQ input supplies it only on its stated scale families. No actual-model failure of all-real initial \(L^p\) bounds is proved here.

The exact density already shows a substantive obstruction such a theorem would need to exclude. For any endpoint set \(E\subset\mathbb Z^3\times\mathbb Z^3\), Hölder gives
\[
 E_{\pi_L}T_L^p\ge
 \frac{[(\rho_L\otimes\rho_L)(E)]^p}
      {\pi_L(E)^{p-1}}
 \quad(p>1).
 \tag{IM24}
\]
Take \(E_L=A_L\times B_L\), where \(A_L,B_L\) are two fixed positive-volume separated boxes dilated by \(L\), with bounded macroscopic locations. By IM7, \(\rho_L(A_L),\rho_L(B_L)\ge c>0\) for all sufficiently large real \(L\). Consequently any actual scale sequence for which \(\pi_L(A_L,B_L)\to0\) would make every initial \(p>1\) moment diverge. It would even violate initial uniform integrability: \(E_{\pi_L}[T_L\mathbf1_{E_L}]\ge c^2\) while \(\pi_L(E_L)\to0\), and IM11 gives the same obstruction for \(Z_L\).

For example, a hypothetical source-normalized white-noise covariance tangent would force that separated-pair mass to vanish. To make that implication without discontinuous-test assumptions, choose nonnegative smooth compact envelopes \(f,g\) equal to one on the two boxes and with disjoint supports. Since \(w_L\le1\),
\[
 \pi_L(A_L,B_L)\le
 V_L^{-1}\sum_{a,b}f(a/L)g(b/L)G(a-b).
\]
A white-noise covariance limit in precisely this \(V_L\) normalization makes the right side tend to zero. Existence of such a tangent is not asserted. This is a conditional obstruction identifying what an all-real moment theorem would itself rule out, rather than a counterexample to that theorem in the actual critical model.

## 8. Reading, attribution and review boundary

The mathematical contribution offered for review is IM9–IM10, the elementary initial-density equivalence IM11, the H-envelope-to-exponential-lower-bound argument IM13–IM18, and its full-Gaussian moment consequence IM19–IM23. All component localization, critical free-state construction, H/SQ existence, NS response recurrences and fixed-scale killed passages are inherited. The covariance inequalities, Fourier facts and convexity principle themselves are not claimed as new. No whole-repository or literature novelty claim is made.

Fresh [ADC] reading covered Proposition 5.1, Proposition 5.3, all Appendix A.3, and §3.2's cited formulas. Only the axial mass-one specialization is used, not its general transverse mass bound. This is not a full-paper audit. The current proof does not newly adopt an external critical-continuity theorem: the actual critical state and fixed-scale current identities are established SE/KS inputs.

Direct own-unit reading for this candidate covered all of KS; SE definitions and one-step recurrence through SE8, its bridge/budget statements and final passage; QH and the cited FB full-Gaussian bounds; NB §5 and its explicit scale condition. These are source reads, not independent reviews. Earlier audit reading and partial searches are not inflated into complete manuscript checks. Peer CIC was fetched at the fixed reference and read in full; RHC §§4–6 were read directly, alongside its response-height discussion. No CIC or RHC review was freshly read or counted as this note's review.

No numerical oracle, regression suite, simulation or approximation of \(\beta_c\) was used. The manipulations are analytical. A separate reviewer should check all assumptions, the spectral sign, the annulus constants, preservation of the full Gaussian and original law, and the initial-versus-late distinction before any adoption.

[ADC]: https://arxiv.org/html/1912.07973v4
[NB]: https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/native-mean-bubble-bridge.md
[CIC]: https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/sq-core-calibration-of-the-extinction-clock.md
[RHC]: https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/source-response-height-and-cycle-obstruction.md

Own-unit source names in the text denote the following immutable paths under the same `af963525edfaa99e6a50b92c84ebebe627a43117` tree:

- SE: `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/ns-two-color-source-extinction.md`.
- KS: `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/killed-source-critical-passage.md`.
- QH: `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/ns-extinction-query-horizon.md`.
- FB: `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/ns-terminal-fragment-budget.md`.
