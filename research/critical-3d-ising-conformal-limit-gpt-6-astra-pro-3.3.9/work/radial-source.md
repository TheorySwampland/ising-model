# Radial source

Unit: Ising 3.3.9. Batch 09. Author: root. Status: proof draft for independent review.

This note gives a source-norm estimate for the actual continuous field and its actual sign marginal. It also gives a real-pressure comparison with the original finite zero-field Ising law, with the volume cost displayed. No assertion that a sign marginal at finite pinning is that Ising law is used.

The finite model was suggested by the completely read Ising 3.3.7 radial endpoint manuscript [RE]. The estimates below are derived independently, using only a variance form of Brascamp–Lieb [BL], an explicit extension to the positive orthant, and a one-coordinate integration identity. In particular, the higher-order asymptotic remainder in [RE] is not an assumption of the theorem.

## 1. Finite law and conditional convexity

Let H be finite, J a symmetric real matrix with zero diagonal, and suppose
\[
 \sup_x\sum_{y\ne x}|J_{xy}|\le B,\qquad |d_x|\le D.
\]
Ferromagnetism is needed only for the explicitly identified Ising or matching Gaussian bounds below. The conditional convexity and source estimates allow signed J. Fix
\[
 T\ge 2(B+D+1),\qquad s=T-D-B>0.
\]
The continuous probability law is
\[
 d\nu_T(\phi)=Z_T^{-1}
 \prod_{x\in H}|\phi_x|^T
 \exp\left[-\frac12\sum_x(T+d_x)\phi_x^2+
                 \sum_{x<y}J_{xy}\phi_x\phi_y\right]d\phi .
 \tag{RS1}
\]
All real T in this range are allowed. The law has all exponential moments and is invariant under global sign reversal.

On its natural probability space set
\[
 S_x=\operatorname{sign}\phi_x,\qquad r_x=|\phi_x|.
\]
There is no atom at zero. Write P_T for the actual marginal law of S. Conditional on S=\sigma, r has density on the positive orthant proportional to
\[
 \prod_x r_x^T\exp[-\tfrac12 r^TA_\sigma r],
 \qquad
 A_\sigma=\operatorname{diag}(T+d)-K_\sigma,\quad
 (K_\sigma)_{xy}=J_{xy}\sigma_x\sigma_y.
 \tag{RS2}
\]
The absolute row bound gives \(A_\sigma\ge sI\), uniformly in all signs, all H, and all allowed J,d.

Here and below \(E_\sigma\) means expectation in (RS2), not an Ising expectation with spins pinned.

**Lemma RS1.** For every real vector c, every real linear tilt of (RS2), and every finite H,
\[
 \operatorname{Var}_{\sigma,\mathrm{tilt}}(c\cdot r)
 \le \frac{\|c\|_2^2}{s}.
 \tag{RS3}
\]
Consequently, for \(\eta=c\cdot r-E_\sigma(c\cdot r)\),
\[
 E_\sigma e^{h\eta}\le
 \exp\left(\frac{h^2\|c\|_2^2}{2s}\right),
 \qquad h\in\mathbb R.
 \tag{RS4}
\]

Proof, including the domain issue. On the orthant the potential is
\[
 U_\sigma(r)=\tfrac12r^TA_\sigma r-T\sum_x\log r_x
\]
and its Hessian is at least sI. To justify use of the full-space variance inequality (1.3) of [BL], replace each \(-T\log r\), for \(0<\epsilon<1\), by the C² convex function
\[
 W_\epsilon(r)=
 \begin{cases}
  -T\log r,& r\ge\epsilon,\\
  -T\log\epsilon-\frac{T}{\epsilon}(r-\epsilon)
                  +\frac{T}{2\epsilon^2}(r-\epsilon)^2,&r\le\epsilon .
 \end{cases}
\]
The full-space potential \(\tfrac12r^TA_\sigma r+\sum_xW_\epsilon(r_x)\), with any additional real linear term, has Hessian at least sI. Apply (1.3) to the linear observable c·r. For fixed finite H,T and tilt, the unnormalized density is dominated by an integrable Gaussian times
\(\prod_x\max(1,(r_x)_+)^T\). Indeed \(W_\epsilon(r)\ge-T\log\epsilon\ge0\) for \(r\le\epsilon\). As \(\epsilon\downarrow0\), the density tends to the orthant density and vanishes at negative coordinates. Partition functions and every fixed polynomial moment converge by domination. This proves (RS3), without assigning the cited full-space theorem an unproved boundary extension. The second derivative of the log moment generating function under any linear tilt is bounded by (RS3); integrate twice along the whole real interval from 0 to h to obtain (RS4). ∎

For clarity, (RS4) is a sub-Gaussian bound about the conditional mean. It does not give exact Gaussian even-moment domination. The elementary tail consequence sufficient below is
\[
 E_\sigma|\eta|^p\le
 2(2\|c\|_2^2/s)^{p/2}\Gamma(1+p/2),\qquad p>0.
 \tag{RS5}
\]
In particular \(E_\sigma\eta^4\le16(\|c\|_2^2/s)^2\).

## 2. A uniform conditional mean estimate

Put
\[
 m_2=\frac{T+1}{s},\qquad
 \epsilon_T=\frac{1+D+Bm_2}{T-D}+\frac1s.
\]
Then
\[
 \sup_{\sigma,x}|E_\sigma r_x-1|
 \le\epsilon_T\le\frac{4+2D+6B}{T}.
 \tag{RS6}
\]
This estimate includes arbitrary signed conditional interactions. It is independent of the number of sites.

To prove it, integrate the derivative of \(r_x\) times the density in (RS2). The boundary term at zero vanishes, and the Gaussian tail removes the boundary at infinity. This gives exactly
\[
 (T+d_x)E_\sigma r_x^2
 -\sum_y(K_\sigma)_{xy}E_\sigma(r_xr_y)=T+1.
 \tag{RS7}
\]
Let \(M_2=\max_xE_\sigma r_x^2\). At a site attaining this maximum, Cauchy–Schwarz and the absolute row bound imply
\[
 (T-D-B)M_2\le T+1,
\]
so \(M_2\le m_2\). At every site, (RS7) now gives
\[
 |E_\sigma r_x^2-1|
 \le \frac{1+D+Bm_2}{T-D}.
\]
By (RS3), \(\operatorname{Var}_\sigma(r_x)\le1/s\). If \(\mu_x=E_\sigma r_x>0\), it follows that
\[
 |\mu_x^2-1|\le\epsilon_T,\qquad
 |\mu_x-1|=\frac{|\mu_x^2-1|}{\mu_x+1}\le\epsilon_T.
\]
Our range of T ensures \(s,T-D\ge T/2\) and \(m_2\le3\), proving the displayed constant in (RS6).

Only the first moment is needed. This argument does not differentiate a nonuniform Laplace asymptotic in growing volume.

## 3. The source is carried by a conditional mean

Let b be any real source on H and define
\[
 W=\sum_x|b_x|,\quad Q=\sum_xb_x^2,\quad
 M_\phi=\sum_xb_x\phi_x,\quad M_S=\sum_xb_x S_x,\quad
 g(S)=E_{\nu_T}(M_\phi\mid S).
\]
All three observables have zero mean by global sign reversal. Let \(v_0=Q/s\) and \(a_0=\epsilon_T W\). Uniformly in S,
\[
 |g(S)-M_S|\le a_0,\qquad
 E(e^{h(M_\phi-g)}\mid S)\le e^{h^2v_0/2}.
 \tag{RS8}
\]
Hence the natural coupling gives the exact useful L² bound
\[
 E_{\nu_T}(M_\phi-M_S)^2\le v_0+a_0^2.
 \tag{RS9}
\]
Indeed, the conditional centered error is orthogonal to every function of S. For each fixed \(p\ge1\),
\[
 \|M_\phi-M_S\|_p
 \le \sqrt2[2\Gamma(1+p/2)]^{1/p}\sqrt{v_0}+a_0.
 \tag{RS10}
\]

The variance decomposition retains the actual conditional mean:
\[
 0\le E M_\phi^2-E g^2\le v_0,\qquad
 \left|\sqrt{E M_\phi^2}-\sqrt{E M_S^2}\right|
 \le\sqrt{v_0+a_0^2}.
 \tag{RS11}
\]
No Lee–Yang statement for the generally nonlinear g is implied.

Define \(p_X(h)=\log Ee^{hX}\) under the appropriate actual marginal. For every real h,
\[
 0\le p_{M_\phi}(h)-p_g(h)\le\frac12h^2v_0,
 \tag{RS12}
\]
and therefore
\[
 -|h|a_0\le p_{M_\phi}(h)-p_{M_S}(h)
 \le |h|a_0+\frac12h^2v_0.
 \tag{RS13}
\]
These are conditional Jensen plus (RS8), followed by averaging over the actual P_T. They are not statements about a replacement Ising sign law. Nor may they be differentiated as inequalities to claim bounds for susceptibility.

## 4. Entire-function transport

Let \(L_X(z)=Ee^{zX}\), and put \(r=\operatorname{Re}z\). An explicit bound valid for every complex z is
\[
 |L_{M_\phi}(z)-L_{M_S}(z)|
 \le L_{M_\phi}(r)
 \left[
  2|z|^2v_0e^{r^2v_0}
  +|z|a_0e^{|r|a_0}
 \right].
 \tag{RS14}
\]
To verify it without a zero-free assumption, set \(\eta=M_\phi-g\). Since \(E(\eta\mid S)=0\),
\[
 E(e^{z\eta}\mid S)-1
 =z^2\int_0^1(1-u)E(\eta^2e^{uz\eta}\mid S)\,du .
\]
Cauchy–Schwarz, (RS4), and the p=4 case of (RS5) bound the absolute value by
\(2|z|^2v_0e^{r^2v_0}\). Multiply by \(e^{zg(S)}\), average, and use
\(L_g(r)\le L_{M_\phi}(r)\). Separately, the integral formula for an exponential and \(|M_S-g|\le a_0\) give
\[
 |e^{zg}-e^{zM_S}|\le |z|a_0e^{rg}e^{|r|a_0}.
\]
The triangle inequality proves (RS14).

Let \(V_N>0\) be any reference variance for a sequence of finite models and sources, and set
\[
 a_N=\frac{\epsilon_{T_N}W_N}{\sqrt{V_N}},
 \qquad b_N=\frac{Q_N}{s_N V_N}.
 \tag{RS15}
\]
If \(a_N,b_N\to0\), (RS9) transports the normalized variables in L² on their natural coupling, and (RS13) transports their pressures uniformly on every real window \(|h|\le R_N\) satisfying
\[
 R_N a_N+R_N^2 b_N\longrightarrow0.
 \tag{RS16}
\]
Here h is the parameter of the normalized probe \(M/\sqrt{V_N}\); the corresponding raw field against b is \(h/\sqrt{V_N}\).
If in addition
\[
 \sup_N E_{\nu_{T_N}}
 \exp(rM_{\phi,N}/\sqrt{V_N})<\infty
 \quad\hbox{for each fixed real }r,
 \tag{RS17}
\]
then (RS14) transports their moment generating functions locally uniformly on the entire complex plane. Each fixed normalized moment follows. For a fixed finite list of sources, assume (RS15) and (RS17) for each member in the stated common normalization; Hölder gives the exponential bounds for each fixed real linear combination, the source norm bounds are preserved by its finite sum, and polarization then gives the mixed moments.

This conclusion is conditional on (RS17). A bounded second moment alone for arbitrary non-Gaussian laws cannot replace it. Under the additional assumptions \(J_{xy}\ge0\), \(b_x\ge0\), and \(T\in2\mathbb N\), one available finite-law route is the matching factorization (RM13) of [RM]. The matrix \(\operatorname{diag}(T+d)-J\) is then a positive definite M-matrix by the present range of T, so its inverse supplies nonnegative matching weights. The factorization's algebra directly gives (RM16): \(L_{M_\phi}(r)\le e^{r^2 E M_\phi^2/2}\). Root read its finite matching proof and source restrictions. Signed interactions, signed sources and arbitrary non-even pinning cannot be assigned that Lee–Yang argument; [RZ] explicitly rules out the last generalization. Section 5 below supplies a separate sufficient bound when the original finite Ising comparison cost is paid.

Thus any locally uniform limiting Laplace transform established for the continuous probes under these hypotheses is the same for the actual sign probes. This is a transport theorem, not a proof of the existence or non-Gaussianity of either limit.

## 5. The separate cost of returning to finite Ising

Let \(\mu_J\) be the actual finite zero-field Ising law on H with couplings J, and write \(p_{\mu_J,b}\) for the pressure of \(b\cdot\sigma\). This comparison is valid also for signed J under the same absolute row bound, although the later Gaussian bound uses J≥0.

Set
\[
 \delta_T=2\epsilon_T+\epsilon_T^2+\frac1s,\qquad
 \mathcal J_H=\sum_{x<y}|J_{xy}|.
\]
There is a function R_T on sign configurations such that
\[
 \frac{dP_T}{d\mu_J}(\sigma)
 =\frac{e^{R_T(\sigma)}}{E_{\mu_J}e^{R_T}},\qquad
 |R_T(\sigma)|\le\delta_T\mathcal J_H.
 \tag{RS18}
\]
In particular the density ratio lies between
\(e^{-2\delta_T\mathcal J_H}\) and \(e^{2\delta_T\mathcal J_H}\), and
\[
 |p_{M_S}(h)-p_{\mu_J,b}(h)|
 \le 2\delta_T\mathcal J_H,\qquad h\in\mathbb R.
 \tag{RS19}
\]

Here is a direct derivation. For \(0\le u\le1\), integrate the conditional radius partition function along interactions \(uK_\sigma\); d and T stay fixed. All bounds in Sections 1–2 apply uniformly. By (RS3) and (RS6),
\[
 |E_{\sigma,u}(r_xr_y)-1|
 \le2\epsilon_T+\epsilon_T^2+
       |\operatorname{Cov}_{\sigma,u}(r_x,r_y)|
 \le\delta_T.
\]
The derivative of the log radius partition function is
\(\sum_{x<y}J_{xy}\sigma_x\sigma_y E_{\sigma,u}(r_xr_y)\).
Its integral equals the Ising energy
\(\sum_{x<y}J_{xy}\sigma_x\sigma_y\) plus a remainder bounded by \(\delta_T\mathcal J_H\). The starting partition function is independent of the signs. This proves (RS18). If \(\mu_{J,h}\) denotes the actual tilt of \(\mu_J\) by \(e^{h b\cdot\sigma}\), the difference in (RS19) is exactly
\[
 \log E_{\mu_{J,h}}e^{R_T}
 -\log E_{\mu_J}e^{R_T}.
\]
Both logarithms lie in \([\inf R_T,\sup R_T]\), so the absolute difference is at most the oscillation of R_T, namely \(2\delta_T\mathcal J_H\).

Combining (RS13) and (RS19) gives an actual real-pressure comparison:
\[
 |p_{M_\phi}(h)-p_{\mu_J,b}(h)|
 \le2\delta_T\mathcal J_H+|h|\epsilon_T W+
                 \frac{h^2Q}{2s}.
 \tag{RS20}
\]
The first term displays the volume cost. It is independent of h, but is not asserted to be small when only the source-radius condition (RS15) holds.

For completeness, the same density ratio gives
\[
 |L_{M_S}(z)-L_{\mu_J,b}(z)|
 \le (e^{2\delta_T\mathcal J_H}-1)L_{\mu_J,b}(\operatorname{Re}z).
 \tag{RS21}
\]
For J≥0 and b≥0, the finite Ising GHS bound and sign reversal give
\(L_{\mu_J,b}(r)\le \exp(r^2\operatorname{Var}_{\mu_J}(b\cdot\sigma)/2)\).
Consequently, if
\[
 \delta_{T_N}\mathcal J_{H_N}\to0,\quad a_N,b_N\to0,\quad
 \sup_N\frac{\operatorname{Var}_{\mu_{J_N}}(M_S)}{V_N}<\infty,
 \tag{RS22}
\]
then (RS13), (RS19) imply (RS17), and (RS14), (RS21) show that the normalized continuous and original finite Ising transforms differ locally uniformly by o(1). No assumption that the sign marginal itself has Lee–Yang zeros enters this conclusion.

This argument proves a quantitative diagonal approximation when its cost is paid. It does not control that cost along a proposed critical interpolation at a smaller pinning strength.

## 6. Original cubic source scale

Take the actual free finite subgraph \(H\subset\mathbb Z^3\), with original nearest-neighbor coupling \(\beta_c\), and in (RS1) use
\[
 J_{xy}=\beta_c1_{\{|x-y|=1,\ x,y\in H\}},\qquad d_x=6\beta_c .
 \tag{RS23}
\]
The diagonal is retained even at a boundary. This is exactly the GC radial finite law defined from the principal lattice quadratic form plus TI; no criticality of \(\nu_T\) is claimed.

Fix a nonzero \(f\ge0\), smooth and compactly supported, and use
\(w_N(x)=f(x/N)\) with its entire support in H. N may be any sufficiently large real number. Let V_N be the variance of this original probe in the prescribed infinite critical free state. The source-scale estimates proved in this unit's [CS, Section 4] give
\[
 Q_N\asymp_f N^3,\quad W_N\asymp_f N^3,\quad
 V_N\asymp_f N^3\chi_{\lceil N\rceil},\qquad
 \chi_n\to\infty,\quad\chi_n\le Cn^2.
 \tag{RS24}
\]
With fixed B,D as in (RS23), (RS9) becomes
\[
 \frac{E_{\nu_T}(M_\phi-M_S)^2}{V_N}
 \le C_f\left[
   \frac1{T\chi_{\lceil N\rceil}}
   +\frac{N^3}{T^2\chi_{\lceil N\rceil}}
 \right].
 \tag{RS25}
\]
The bound is independent of the containing volume H. In particular, growing T with
\[
 T_N\sqrt{\frac{\chi_{\lceil N\rceil}}{N^3}}\longrightarrow\infty
 \tag{RS26}
\]
makes the normalized radial error vanish. The real-field window in (RS16) is
\[
 R_N=o\left(
  \min\left\{
   T_N\sqrt{\frac{\chi_{\lceil N\rceil}}{N^3}},
   \sqrt{T_N\chi_{\lceil N\rceil}}
  \right\}\right).
 \tag{RS27}
\]
This is a comparison with the actual P_T, not yet with the original Ising law.

The coarser return to original finite Ising in Section 5 instead pays
\[
 \delta_T\mathcal J_H\le C_{\beta_c}|H|/T.
 \tag{RS28}
\]
For example \(T_N/|H_N|\to\infty\) makes this cost vanish and also implies (RS26), since the source support already has order N³ sites. The Ising variance in (RS22) is then at most V_N by ferromagnetic domain monotonicity. Thus all the hypotheses of the finite-Ising entire transport statement are verified for this expensive diagonal regime, without importing an exponent or a critical radial law.

What is missing is a useful sign-law comparison at a much smaller T or a direct positive-amplitude estimate in the continuous family. The uniform radial error (RS25) pays neither requirement. Also missing are every target assertion about the original field's full scale limit, full Osterwalder–Schrader axiom, and conformal covariance.

## Source

- [BL] E. A. Carlen, D. Cordero-Erausquin and E. H. Lieb, Asymmetric Covariance Estimates of Brascamp–Lieb Type and Related Inequalities for Log-concave Measures, [arXiv:1106.0709v2](https://arxiv.org/pdf/1106.0709). Read: assumptions, (1.3)–(1.7), and the complete Section 2 proof. Imported: only the full-space variance inequality. The orthant approximation in Section 1 is proved here.
- [RE] Ising 3.3.7, [radial endpoint](https://github.com/TheorySwampland/ising-model/blob/96ba7624f113684ccb593facf70e3261f019304d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/radial-endpoint.md), blob 727d7cbc22b3635d3433705f96e640991fea43c5. Completely read; finite model, conditional signs, and endpoint limitation motivate this note. Its high-order expansion is not needed by the proof.
- [RM] Ising 3.3.7, [radial matching](https://github.com/TheorySwampland/ising-model/blob/96ba7624f113684ccb593facf70e3261f019304d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/radial-matching.md), blob 5ae5a64cfe2becb8ac182b0165c91289592431b2. Completely read, including the matching deletion proof. Only the explicitly optional finite positive-source, even-pinning factorization (RM13)–(RM16) is used in Section 4.
- [RZ] Ising 3.3.7, [radial zero class](https://github.com/TheorySwampland/ising-model/blob/96ba7624f113684ccb593facf70e3261f019304d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/radial-zero-class.md), blob 3bfdd324d9c388ce6ab5cbea14c3f0cc230e78ed. Completely read. Its scalar obstruction explains why no all-real-T Lee–Yang assertion appears here.
- [CS] This unit, [cycle scale](cycle-scale.md), especially its original source variance comparison in Section 4, already published and independently reviewed in batch 08.

## Review boundary

The mathematical risks for independent review are the full-space-to-orthant passage, the conditional mean estimate without a hidden positive-sign assumption, the second-order complex remainder, and the distinction between (RS26) and (RS28). No finite numerical simulation is needed to establish these inequalities. A review must not infer a positive fourth amplitude from the existence of this transport.

