# Independent review of the inverse-loss window manuscript

Reviewer: /root/peer_survey_early. Date: 2026-10-12 UTC.

Reviewed author: /root/peer_survey_recent. Reviewed manuscript: bridge-investigation/inverse-loss-window.md, all sections and IW1--IW33. The read body has SHA256 a1703991425440c93f3d67a63670280e5899e58f50ff1951150b335fca94cf54.

## 1. Role, decision, and required change

This is a complete nonauthor mathematical review of IW. I did not propose, derive, amend, or write IW before its review assignment. My prior work on the separate finite magnetic response/grid manuscript is a development role and supplies no independent review of that other manuscript.

**Decision: the numbered arguments IW1--IW33 pass under their explicitly retained source inputs. One scope clarification is required before adoption; it changes no numbered formula.**

After IW21, the phrase that the two upper inputs give a deficit floor of order \(M^{-2}\) should display the full conclusion
\[
 d_R\ge
 \frac{6\rho(1-\theta)^2}
 {\pi M^2(1+s+\rho)^2}.
\]
A uniform positive floor follows, for example, if \(M\) and \(s\) are uniformly bounded and \(\rho\) is bounded below by a positive constant. If \(\rho\) or \(s\) varies, its displayed factors must be retained. This is a necessary scope qualification to the prose, not a defect in IW19.

For literal divisions by \(\sqrt A\), write \(0<A<\infty\) in Section 7. The case \(A=0\), \(d_R>0\), \(u_R>0\) has no admissible parameters, so this is only an optional notation cleanup.

No claimed original Binder floor, critical exponent, amplitude, uniqueness, or conformal limit follows without the remaining upper estimates. The manuscript's final limitation accurately says this.

## 2. Reading and source boundary

I read the entire IW body and the entire retained LNR body, intake/log-normalizer-inverse-deletion-loss.md, whose SHA256 is 01a50845314a2c711636c22ac3a1b802dc3951341c188756c66bb8c9115f888a.

At the fixed remote main commit 7ba29d5ef91d706ed84c3a845880e4b312dd9a67 I additionally fetched and checked the relevant complete finite derivations in:

* P332, work/exterior-field-normalizer-loss-and-subcritical-response.md: the full-normalizer law EFNR14, and the complete fixed-subcritical component, induced-hole, and row passage EFNR18--EFNR21. Its entire main was read.
* P332, work/critical-radial-magnetic-coupling-flow.md: MCF5--MCF14, including the finite vector barrier and its explicit homogeneous consequence MCF13.
* P338, work/thermal-observation-escape-batch-14.md: the full main, particularly the scalar susceptibility lower bound, all-ratio cutoff-susceptibility comparison, and actual endpoint law OE3--OE10.
* P339, work/magnetic-upper-input.md: the full main, particularly MU26--MU27 and its actual homogeneous field convention.

The existing own NB full main and Defect WICK full finite proof, with the signed-energy clock source, had already been read in this continuation. I checked their fourth-order interface here. The MR20 all-real conclusion \(d_R/q_R^{\rm vol}\to\infty\) is a retained upstream theorem used exactly as stated, not a new theorem established by this review.

This review does not reclassify inherited source reviews, classical Lee--Yang/GKS/GHS/Lebowitz inputs, or unread long primary ancestors as new independent review votes.

The apparent WICK source-ref discrepancy is resolved. Direct GitHub fetches at both 11f4cb071a9f4fc96087f31676fd34b64c152979 and 7ba29d5ef91d706ed84c3a845880e4b312dd9a67 returned the same Git blob, 8adf595f9eb316e9908855e0260afdfddfed08c1, and strictly identical complete text. The author's earlier reading may therefore retain its historical ref; the present fixed-main source binding should separately record the current fetch. The old ref is not a source error.

## 3. Actual laws and the original normalizer

The distinction between the homogeneous field and the Gaussian source tilt is correct and essential. In IW,
\[
 Q_R(s,u)=\frac{m_\beta(h)}{h\lambda_R},
 \qquad h=\frac{u}{\sqrt{C_R}},
 \qquad \lambda_R=\frac{C_R}{W_R},
\]
uses the actual homogeneous exponent field \(h\) at every site. The Gaussian source \(w_R\) enters its full deletion variance and its lower response comparison. No replacement of \(C_R\) by the subcritical variance or by a susceptibility-volume normalizer occurs.

For the critical source tilt, homogeneous field domination gives
\[
 \frac{1}{C_Rh}\frac{d}{dh}
       \log E_c e^{hX_R}
 \le \frac{m_c(h)}{h\lambda_R}=E_R(u).
\]
Lee--Yang Jensen gives the lower bound for the left side used by LNR12. This verifies the direction of the source-to-homogeneous step in IW9.

The current source law is also retained correctly: one vacuum current and one current with sources \(\{0\}\triangle\{y\}\), with their actual separate normalizers. The physical root remains present at \(y=0\). The component contains every positive union edge, including positive even counts.

For each such component, the full variance deletion loss is a sum of nonnegative ordered pair losses. The touch portion contains the pair \((0,0)\) with coefficient one. Therefore
\[
 1\le \Delta_C\le V_{\beta,R}\le C_R,
 \qquad C_R^{-1}\le r\le1.
\]
In particular \(r^{-1/2}\) is bounded at each fixed \(R\). These are full-loss statements and would fail as stated for an exterior-only loss.

The normalization of \(J_R\) is \(\lambda_R^{-1}\sum_yG_\beta(0,y)\), not a probability normalization. Writing
\[
 D_R=\frac{\chi(\beta)}{\lambda_R},
 \qquad
 J_R=D_R E^\chi[r^{-1/2}]
\]
recovers the precise susceptibility-row factor throughout IW14 and IW20--IW21.

## 4. Raw fourth deficit and fixed-parameter passage

The use of NB6 at order four is legitimate. For the same nonnegative source on the same finite free graph, ordered couplings give
\[
 0\le 3V_\beta^2-E_\beta X^4
 \le 3V_c^2-E_cX^4.
\]
This is monotonicity of the raw fourth Wick remainder. The proof does not require, and IW does not claim, monotonicity of the normalized Binder deficit.

Restrict the fixed summable Gaussian source to enclosing free boxes. Its deterministic absolute bound is \(W_R<\infty\); local free convergence and source-tail truncation pass the second and fourth moments at each of the two fixed temperatures. Dividing by the unchanged \(2C_R^2\) proves IW6. Ordinary GKS for the nonnegative-coefficient fourth moment gives separately
\[
 K_{\beta,R}\ge 3V_{\beta,R}^2-E_cX_R^4
 =2C_R^2d_R-3(C_R^2-V_{\beta,R}^2),
\]
which proves IW7, including its direction and factor \(3/2\).

LNR's logarithmic estimate has the exact required quartic coefficient. Its finite Lee--Yang product gives
\[
 \log L_H(tf)\ge \frac{t^2V_H}{2}-\frac{t^4K_H}{24},
 \qquad
 \log L_D(tf_D)\le\frac{t^2V_D}{2}.
\]
Thus the squared full ratio is at most
\[
 \min\{1,\exp(-t^2\Delta_C+t^4K_H/12)\}.
\]
The homogeneous field dominates \(tw_R\) coordinatewise. With \(v=t\sqrt{C_R}\), the exponent becomes \(-rv^2+\epsilon_Rv^4/6\), exactly IW8.

I checked the needed thermodynamic interface rather than assuming local current convergence was sufficient. EFNR18 gives
\[
 G_{H,\beta}(0,y)P_H(z\in C_0^{12})
 =G_{H,\beta}(0,z)G_{H,\beta}(z,y).
\]
For each fixed \(\beta<\beta_c\) and \(y\), a fixed connecting path supplies \(G_{H,\beta}(0,y)\ge g_y>0\), so
\[
 E_H|C_0^{12}|\le \chi(\beta)/g_y.
\]
An exiting connected component has at least its exit radius many vertices. This gives uniform fixed-source component tightness; finite-edge count convergence then gives total variation convergence of the complete finite vertex-set law. For each fixed hole the Gaussian-weighted variance loss converges by absolute summability. Finally the row is dominated by \(G_\beta(0,y)\), and the inverse-loss row by \(\sqrt{C_R}G_\beta(0,y)\), both summable at fixed \(\beta\).

The integral is over a finite interval for every fixed \(R,\beta,u\). Its bounded integrand requires no lower cutoff on \(u\). Hence IW8 really does extend LNR's presentation from \(u\ge2\) to all \(u>0\). Subsequent choices with growing \(u_R\) are substitutions into already established pointwise inequalities; no uniform current convergence in \(u\) or at criticality has been presumed.

MCF13 also pays its own volume passage. Its finite added-interaction row is \(6(\beta_c-\beta)=s/\lambda_R\), giving \(E_R\le Q_R/(1-sQ_R)\) when \(sQ_R<1\). Rearrangement combined with the critical Lee--Yang lower bound proves IW9. When \(sQ_R\ge1\), the claimed lower bound is automatic. No infinite-volume differentiation is needed.

## 5. Single-deficit optimization and low-loss truncation

For the bounded quartic budget, integration gives
\[
 Q_R\le \frac{e^T\sqrt\pi}{2u}J_R
 \quad\text{if }\epsilon_Ru^4/6\le T.
\]
Taking \(u=(3/(2d_R))^{1/4}\) gives \(T=1/4\) and \(d_Ru^2/3=\sqrt{d_R/6}\). Raising the resulting lower bound for \(J_R\) to its fourth power yields exactly
\[
 d_RJ_R^4
 \ge\frac{24}{e\pi^2}
       (1+s+\sqrt{d_R/6})^{-4}.
\]
Consequently IW11--IW13 have the stated constants. IW12 uses only \(s>0\) and \(d_R\le1\).

The susceptibility derivative has sign \(0\le\chi'\le6\chi^2\), and critical divergence gives \(\chi(\beta)\ge[6(\beta_c-\beta)]^{-1}\). Hence \(J_R\ge D_R\ge1/s\), with the correct lower direction. The little-o distinction in IW15 is also correct: \(J_R=o(u_R)\) forces \(s_Ru_R\to\infty\), whereas \(J_R\le Bu_R\) gives only a non-strict constant lower bound for \(s_Ru_R\).

The new large-amplitude split is not limited by a global bounded \(\epsilon_Ru^4\) budget. For \(r\ge\rho\), \(\epsilon_Ru^2\le3\rho\), and \(v\le u\),
\[
 -rv^2+\epsilon_Rv^4/6
 \le -(r-\rho/2)v^2\le-rv^2/2.
\]
Integrating on this sector gives \(\sqrt{\pi/2}\,r^{-1/2}\); the low-loss sector is bounded by one. This proves IW17. The choice \(u^2=3\rho/d_R\) is admissible by IW6 and produces IW18 with the exact coefficient \(\sqrt{\pi d_R/(6\rho)}\). Both inequalities in IW19 follow, as does its zero-denominator convention.

Crucially, IW20 retains \(F_R=D_RP^\chi(r<\rho)\). To make \(F_R\) small in the intended \(s\to0\) regime requires an increasingly small low-loss probability, at least on the displayed order of \(s\). A fixed positive probability of large loss does not suffice. This is a substantive strengthening of the missing geometric input, and no such tail estimate is claimed to have been proved.

## 6. Deterministic deletion and actual path support

The proof of IW22 is valid on the actual critical lattice covariance. Since \(G_c\) is positive definite and the lattice Gaussian has nonnegative Fourier transform, \(v_R=G_c*w_R\) is positive definite, so \(v_R(x)\le v_R(0)\). Reflection and the Gaussian identity yield
\[
 v_R(x)=w_R(x)\sum_yG_c(y)w_R(y)
                         \cosh(x\cdot y/R^2)
 \ge w_R(x)v_R(0).
\]
Thus \(C_R\ge W_{R/\sqrt2}v_R(0)\). Gaussian Poisson summation gives \(W_R/W_{R/\sqrt2}\le2^{3/2}\), hence \(v_R(0)\le2^{3/2}\lambda_R\) and \(\lambda_R\ge2^{-3/2}\).

Each removed physical edge costs at most \(2\beta_c v_R(0)^2\) in source variance by the repeated-label Lebowitz inequality. At most \(6n\) edges touch an \(n\)-vertex set. After isolation the deleted spins contribute at most \(n\). Therefore the total cost is bounded by
\[
 12\beta_c n v_R(0)^2+n
 \le(96\beta_c+8)n\lambda_R^2,
\]
which is precisely IW22 after division by \(C_R=\lambda_RW_R\). The same bounded-source exhaustion passes the finite interpolation result.

The prescribed path event is an event under the actual current law. Its finite weight is
\[
 \frac{\beta^{n_R}Z_{H\setminus P_R}(0)^2}
      {Z_H(0)Z_H^{\{0,n_Re_1\}}}
 =\frac{\beta^{n_R}}{G_H(0,n_Re_1)}
      \left(\frac{Z_{H\setminus P_R}(0)}{Z_H(0)}\right)^2
 \ge\beta^{n_R}e^{-2\beta m}.
\]
The pointwise partition bound uses exactly the incident-edge count \(m\), and \(G_H\le1\). Finite-coordinate current convergence passes the fixed path event. Positive even counts have not been discarded in defining the surrounding complete component.

This is only a fixed-parameter positive-support construction. Its probability may be very small and supplies no counterexample to an annealed low-loss tail estimate. IW24--IW26 correctly use it only to show why radius escape alone cannot impose a universal pointwise positive loss on the explicit branch \(a_R=\lambda_R/R^2\to0\). The displayed choices of \(s_R\), \(d_R\), and \(a_R\) obey their stated little-o relations.

## 7. Automatic temperature window obstruction

MU27 concerns the same homogeneous exponent field as IW. Its automatic window \(\tau_R\le Kh_R\) translates exactly to
\[
 s_R\le6K u_R\sqrt{q_R^{\rm vol}},
 \qquad
 q_R^{\rm vol}=C_R/W_R^2.
\]
Together with \(J_R\ge1/s_R\), this gives IW28. A bounded critical quartic budget \(d_Ru_R^4\le A\) then implies
\[
 \frac{J_R}{u_R}
 \ge\frac{1}{6K\sqrt A}
       \sqrt{\frac{d_R}{q_R^{\rm vol}}},
\]
so IW29 follows from the retained MR20 theorem. The variance-to-mass normalization is essential to this calculation.

The entire logarithmic upper certificate also has the asserted lower bound. For \(0\le v\le1\), \(r\le1\), and \(\epsilon_R\ge0\), its clipped exponential is at least \(e^{-v^2}\). The original row sum is \(D_R\). For \(u_R\ge1\) this proves IW30. The manuscript correctly does not convert a diverging upper certificate into a lower bound on the physical response.

If the actual smaller subcritical error is used, \(J_R\le Bu_R\) and IW28 imply
\[
 u_R^2\ge(6KB\sqrt{q_R^{\rm vol}})^{-1}.
\]
Combining this with \(\epsilon_Ru_R^4\le A\) gives
\[
 \epsilon_R\le36K^2B^2Aq_R^{\rm vol},
\]
including the trivial zero-error case. IW7 then proves IW32 with its exact factor \(2/3\). The necessary thermal suppression is genuinely stronger than \(\epsilon_R\le d_R\); the note does not assert that it occurs.

For a variable \(K_R=\tau_R/h_R\), the same calculation gives \(K_R\ge c\sqrt{d_R/q_R^{\rm vol}}\) if \(J_R/u_R\) remains bounded within the critical quartic budget. Therefore \(K_RU(h_R)\to0\) indeed requires IW33. It is a necessary condition for that sufficient transfer criterion, not a proof that every other nonlinear thermal comparison fails.

## 8. Final review boundary

The useful new conclusions are the raw-deficit thermal reduction, the single-deficit compatibility bound, the correctly normalized low-loss truncation, the actual deterministic thin-path support test, and the quantitative incompatibility with the automatic fixed-ratio thermal window. Their assumptions and constants have been checked analytically.

No numerical calculation, simulation, graph enumeration, or symbolic/formal checker was used as mathematical evidence. Tools were used only for source retrieval, exact text comparison, source identities, and writing this review.

After the Section 1 scope clarification is incorporated and the canonical text is bound to the reviewed body by an explicit formula-preserving edit record, this review supports adoption of IW. It supplies no independent review of the separate FC/grid development and no resolution of the original conformal-limit problem.

## 9. Final integrated version: acceptance and exact binding

Reviewer: the same /root/peer_survey_early, 2026-10-12 UTC. This paragraph records a completed integration check, not a prospective acceptance.

I compared the entire author-to-canonical diff and reread the amended paragraph following IW21. The final integrated file is research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch20-inverse-loss-window.md, with SHA256

00820d7f803c11017f92e8793bfaf6718da4ad127134363387e512aad9a3d2a8.

The author draft remains exactly the body identified at the top of this review, SHA256 a1703991425440c93f3d67a63670280e5899e58f50ff1951150b335fca94cf54. The complete integration diff contains only the following changes:

* Publication header and links to the separate review and batch intake.
* The full conditional bound \(6\rho(1-\theta)^2/[\pi M^2(1+s+\rho)^2]\) after IW21, with the required lower bound on \(\rho\), upper bound on \(s\), and fixed \(\theta<1\) for the uniform-floor interpretation.
* The verified WICK source-pin identity and an explicit distinction between the branch author's historical reading, root's reading, and this reviewer's reading.
* Updated review-status prose and direct repository source links.

All numbered formulas IW1--IW33 and their mathematical derivations are unchanged. The added bound follows immediately from IW19 under the already stated \(F_R\) and \(J_R^{\ge\rho}\) hypotheses, and its parameter qualifications are correct. The adjusted source wording agrees with the direct two-pin comparison recorded above. The relative source links resolve to the intended unit paths.

**Final decision: PASS. The sole required clarification is discharged. There are no outstanding mandatory changes to this exact final integrated body.**

This acceptance is bound to the final file hash above. The review's original reading limits and nonauthor role remain unchanged; it remains no independent review vote for FC/grid and makes no stronger claim about the original conformal-limit problem.
