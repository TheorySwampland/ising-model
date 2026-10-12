# Likelihood loss and allocation entropy: a nonclosure checkpoint

Ising 3.3.4, 2026-10-12 UTC. Author exploration by /root/explore_occupation, following root's bounded question about likelihood dissipation and allocation log/fractional moments. Root assigned the question and required the original heavy mixture, original stop and existing-cost comparison. No ICT author or review draft was read. This is a compact failed-route checkpoint, not a new adopted theorem packet or an independent review. All prior frozen objects remain unchanged. The original non-Gaussian conformal-limit problem is OPEN.

**Outcome.** No bound improving the existing natural-clock interpolation was proved. The actual fee can be disintegrated into a precise predictable loss-entropy/fractional-loss cost. Its small-mismatch behavior is not paid by the existing one-step KL identity, or by the telescope of total common loss. The analysis below identifies that remaining quantity without changing the full-current probability.

## 1. Original objects and the correct interpolation baseline

Use exactly AGO-v2, CCL and the final AEV/LC stopped conventions. The probability \(P\) samples the generating ordered pair with \(w_aw_bG_0(a,b)/V_R\), its independent currents of sources \((a\triangle b,\varnothing)\), and an independent ordered target pair with that same pair prior. All four physical slots, integer counts, the true second-answer mixture and original completions remain. The original nominal policy and \(k<\nu\le T\) are unchanged. Here \(w_R(z)=e^{-|z|_2^2/(2R^2)}\), \(c_R=EX_R^4/V_R^2\in[1,3]\), and \(\lambda_R=E(X_R\sigma_0)\).

On a supported positive fee prefix, write \(\eta_k\) for the original-heavy first answer and put
\[
 \epsilon_k=1-r_k,\quad v_k=p_{\eta,k}q_{{\rm op},k}\epsilon_k,\quad
 a_k=\frac{m_k\omega_k}{\varpi_k}
     =\frac{m_k\rho_k}{\epsilon_k},\qquad
 \rho_k=\frac{\epsilon_k\omega_k}{\varpi_k}\in[0,1].
 \tag{EL1}
\]
Here \(r_k\) is the local cross ratio, not the fractional exponent below. The original predictable \(m_k=\mathbf1_{\mathcal E_{R,k}}\mathbf1_{\mathsf{Far}_{k,L}}r_{0,k}\) satisfies \(0\le m_k\le1\); \(\omega_k\in[0,1]\). Define all divided expressions as zero off \(\mathscr I_+\) before evaluating a denominator. The actual supported loss is \(h_k^+=\mathbf1_{\mathscr I_+}h_k\), where \(h_k=\mathbf1_{\{k<\nu\}}(L_k-L_{k+1})\). On the actual heavy answer, \(h_k^+=L_kq_{{\rm op},k}\epsilon_k\); on the opposite answer it is zero.

Let \(0\le u_k\le1\) be measurable at the original pre-answer stopped prefix, and let \(0\le B_k\le1\) be an ordinary completed restriction. Set
\[
 \mathcal C_{u,B}(g)=\mathcal C(u_kB_kg(a_k)),\qquad
 M_{u,B}=\mathcal C(uB)\le3,\qquad
 A_{u,B}=\mathcal C(uaB).
 \tag{EL2}
\]
For \(u_k=w_R(z_k)\), AGO15 gives \(A_{u,B}\le K_R=2\Delta c_R\lambda_R\), \(\Delta=6\). For \(u=\mathbf1_{\{z_k\in D\}}\), finite deterministic \(D\), AGO16 gives \(A_{u,B}\le(6\Delta/V_R)\sum_{z\in D}F_R(z)^2\). The unweighted full-space assertion \(\mathcal C(a)\le K_R\) was never proved; its spatial right side can be infinite. A local \(|z_k|_2\le sR\) restriction instead costs \(e^{s^2/2}K_R\).

The existing finite-measure inequalities, when \(M_{u,B}>0\), are
\[
 \mathcal C(uBa^\alpha)
 \le M_{u,B}^{1-\alpha}A_{u,B}^{\alpha},\qquad 0<\alpha<1,
 \qquad
 \mathcal C(uB\log_+a)
 \le M_{u,B}\log(1+A_{u,B}/M_{u,B}).
 \tag{EL3}
\]
The first is Holder's inequality. The second uses \(\log_+a\le\log(1+a)\) and Jensen. At \(a=0\), set \(\log_+a=0\). At \(M_{u,B}=0\), all these nonnegative restricted integrals vanish. Infinite \(A_{u,B}\) gives only an extended, possibly vacuous bound. EL3 is credited elementary interpolation, not progress on the residual.

## 2. Exact original-heavy disintegration

Define, on the supported domain only,
\[
 \bar t_{k,B}
 =E_P[t_kB_k\mid\mathcal F_k^T,\eta_{1,k}=\eta_k],
 \qquad
 \theta_{k,B}=\bar t_{k,B}/\varpi_k,\qquad
 0\le\theta_{k,B}\le\theta_{k,1}\le1.
 \tag{EL4}
\]
CCL8–12 give \(\bar t_{k,1}=\varpi_k\theta_{k,1}\), where the last fraction is the auxiliary test's conditional target-path probability. For general \(B\), EL4 is the conditional integral in the actual completion, including its true second-source mixture. The auxiliary test source is never used as the actual second source.

The restored attachment \(\mathcal C(F)=E_P\sum h_k^+a_kt_kF_k\), followed by that original conditional integral, gives for every nonnegative \(g\)
\[
 \boxed{\quad
 \mathcal C(uBg(a))
 =E_P\sum_{k<\nu}\mathbf1_{\mathscr I_+}
 L_kp_{\eta,k}q_{{\rm op},k}\epsilon_k
 m_k\omega_k\theta_{k,B}u_kg(a_k).
 \quad}
 \tag{EL5}
\]
The base coefficient contains \(m_k\) once. A score \(a^\alpha\) adds \(m_k^\alpha\); only the cost at exponent one has the \(m_k^2\) of the earlier second-moment calculation. Heavy probability is integrated once, and the second-answer probabilities are not multiplied a second time. Prove EL5 first at bounded horizon and with bounded \(g\); nonnegative truncation and Tonelli give the stated extension.

In particular, the precise remaining predictable quantities are
\[
 \Xi_{\log}(u,B)
 =E_P\sum_{k<\nu}\mathbf1_{\mathscr I_+}
 L_kp_{\eta,k}q_{{\rm op},k}u_k
 \epsilon_km_k\omega_k\theta_{k,B}
 \log_+(m_k\rho_k/\epsilon_k),
\]
\[
 \Xi_\alpha(u,B)
 =E_P\sum_{k<\nu}\mathbf1_{\mathscr I_+}
 L_kp_{\eta,k}q_{{\rm op},k}u_k
 m_k^{1+\alpha}\omega_k\theta_{k,B}
 \rho_k^\alpha\epsilon_k^{1-\alpha}.
 \tag{EL6}
\]
They equal the respective fees in EL5. Their unstructured envelopes contain \(\epsilon\log(1/\epsilon)\) and \(\epsilon^{1-\alpha}\). No better bound for these actual joint sums was proved.

The actual hit support remains \(t_k\le\mathbf1_{\mathsf H_L}\), with \(\mathsf H_L=\{(K_a\cup K_b)\cap B_L(x,y)\ne\varnothing\}\) under the original full \(P\). Consequently
\[
 \theta_{k,B}\le
 \min\{\theta_{k,1},P(\mathsf H_L\mid\mathcal F_k^T,
                         \eta_{1,k}=\eta_k)/\varpi_k\}.
 \tag{EL7}
\]
As in the JH checkpoint, a global original hit bound does not pay this posterior divided by the auxiliary normalizer. If a predictable term of EL6 is later transferred using \(L_k\le\mathcal R_k\), the same \(P\)-conditional \(\theta_{k,B}\) must remain a function of the prefix. It is not the indicator of a proper-\(Q_R\) completed future.

## 3. Why the common-loss telescope leaves a new entropy cost

On an actual supported heavy answer let \(d_k=h_k^+/L_k\). The original update and EL1 give
\[
 d_k=q_{{\rm op},k}\epsilon_k
     =1-q_{\eta,k}/p_{\eta,k},\qquad
 a_kd_k=m_k\rho_kq_{{\rm op},k}\le1.
 \tag{EL8}
\]
After the legitimate integration in EL5, the factor \(m_k\omega_k\theta_{k,B}\le1\) can be dropped. Therefore, with zero summands when \(h_k^+=0\),
\[
 \mathcal C(uB\log_+a)
 \le E_P\sum_{k<\nu}h_k^+u_k\log(L_k/h_k^+),
 \qquad
 \mathcal C(uBa^\alpha)
 \le E_P\sum_{k<\nu}u_kL_k^\alpha(h_k^+)^{1-\alpha}.
 \tag{EL9}
\]
These are bounds after conditional integration, not pathwise removal of the physical test \(t_k\). Dropping its conditional fraction loses the helpful hit dependence rather than proving a hit factor.

The entropy left in EL9 does not telescope to \(\sum h_k\). To see exactly what happens, fix a finite horizon \(N\), pad \(L\) constantly after \(\nu\), and use **all** original losses \(h_k=L_k-L_{k+1}\), not just \(h_k^+\). On \(L_0>0\), put \(d_k=h_k/L_k\) when \(L_k>0\), and use the zero convention otherwise. The ordinary finite splitting identity is
\[
 \sum_{k<N}L_k H_{\rm bin}(d_k)
 =L_0\left[
   \sum_{k<N}\frac{h_k}{L_0}\log\frac{L_0}{h_k}
   +\frac{L_N}{L_0}\log\frac{L_0}{L_N}\right],
 \tag{EL10}
\]
where \(H_{\rm bin}(d)=-d\log d-(1-d)\log(1-d)\) and \(0\log0=0\). Direct expansion cancels the successive \(L_k\log L_k\) terms and proves this identity. The bracket is the Shannon entropy of the finite mass partition \((h_0,\ldots,h_{N-1},L_N)/L_0\), not an entropy already bounded by the original mass budget.

Since \(\sum_{k<N}h_k\log(L_k/h_k)\le\sum_{k<N}L_kH_{\rm bin}(d_k)\), EL10 yields only
\[
 \mathcal C(uB\mathbf1_{\{k<N\}}\log_+a)
 \le E_PL_0\,\log(N+1)\le c_R\log(N+1).
 \tag{EL11}
\]
Here \(L_0=\mathbf1_{\mathcal A}\xi\) and \(E_P\xi=c_R\); no uniform integrability of \(\xi\) is inferred. If \(L_0=0\), all losses vanish. Similarly, finite-sum Holder in EL9 gives at most \(c_RN^\alpha\) for the fractional score. Both are the existing finite-index/mean-clock scale, not a new payment. For Gaussian weighting, EL3 already gives logarithmic or fractional-power dependence on \(K_R\). Neither the initial cap nor \(\sum h_k^+\le Z_{0,R}\) bounds the mass-partition entropy uniformly in the number of allowed queries.

## 4. Why the existing one-step information identities do not pay EL6

The fully read N-v2 main and review use the same original pair-pair \(P\), proper four-source \(Q_R\), and pre-separation common stop. Their N7–9 give the actual first-colour Bernoulli likelihood ratios and
\[
 \mathfrak d_k=D(\operatorname{Ber}q_k\Vert\operatorname{Ber}p_k),\qquad
 D(Q_T\Vert P_T)=D(Q_0\Vert P_0)+E_Q\sum_{k<T}\mathfrak d_k.
 \tag{EL12}
\]
The second-current kernel is common. The sum is a nonnegative information production and may be infinite. N10 is a lower requirement on a specified H family, not a full upper budget. N18 pays its stated source-free, regular-anchor sector. It supplies neither a charged-source upper bound nor a comparison from EL6 to that KL cost.

A one-step scalar check exposes the missing comparison. Take \(p_\eta=1/2\), \(q_\eta=1/2-s\), \(0<s<1/4\). Then
\[
 q_{\rm op}=1/2+s,\quad v=s,\quad
 r=\frac{1-2s}{1+2s},\quad
 \epsilon=\frac{4s}{1+2s},\quad d=2s.
\]
The allocation bounds used in EL1–EL9 permit the scalar envelope \(m=\omega=\rho=\theta=1,\ \varpi=\epsilon\). With \(L=u=1\), its log and fractional coefficients are
\[
 s\log(1/\epsilon)\asymp s\log(1/s),\qquad
 s\epsilon^{-\alpha}\asymp s^{1-\alpha}.
 \tag{EL13}
\]
By direct Taylor expansion,
\[
 D(\operatorname{Ber}(1/2-s)\Vert\operatorname{Ber}(1/2))
 =2s^2+O(s^4).
\]
The reverse KL has the same leading term; their sum and the squared Hellinger distance are also of order \(s^2\). Even the total variation is only \(s\). Ratios of either coefficient in EL13 to these information costs diverge as \(s\downarrow0\). This rules out a uniform linear pointwise payment from the listed scalar inequalities and likelihood identities alone, even with answer probabilities near \(1/2\).

This calculation is not an Ising-current realization, an actual reached-prefix claim, a many-step counterexample, or a refutation of an averaged Ising estimate. It does not assert that the physical allocation actually attains the scalar envelope. An Ising improvement must use additional joint information forcing \(\omega,\rho,m\) or the original hit fraction \(\theta\) to decrease in the costly regime, or another genuinely paid occupation bound. The existing identities supply no such estimate here.

## 5. Disposition and source boundaries

No improved natural-\(\lambda_R\) cost, vanishing unpaid fee, or new original-event coverage was proved. EL6 is the precise remaining predictable original-\(P\) quantity. EL9–11 explain why the common-loss telescope leaves a splitting entropy; EL12–13 explain why the existing one-step information formula does not itself pay that entropy or its fractional analogue. Reapplying Holder/Jensen returns EL3, and is not recorded as progress.

Direct source bodies are AGO-v2 main (original author full read retained; selected passages refreshed), CCL main and final review (prior own full reads retained), final LC-v2 main and review (prior own full reads retained), P57 main/review and AEV-v2 main/review (prior own full reads retained). This phase newly read all 369 LF of work/stopped-nonbridge-information-batch22.md and all 233 LF of its complete review. Its N7–9 and stated N18 boundary are the information source in section 4. No ancestor reading is inherited from its source ledger or review disposition.

Additional TV main LF1–185, likelihood-band main LF1–90, and selected routed-source/Hellinger and ENTRY search excerpts were scope checks only; their unread remainders and reviews are not adopted premises. One attempted peer navigation path did not exist; the subsequently displayed unsuffixed unit ENTRY identifies itself as 3.3.1 and is not mislabelled 3.3.3. No fresh peer-wide audit or remote-head audit was performed. The companion receipt binds actual reading ranges, source bytes, snapshot metadata and execution incidents. New author exploration and author reception provide zero independent or ancestor votes.
