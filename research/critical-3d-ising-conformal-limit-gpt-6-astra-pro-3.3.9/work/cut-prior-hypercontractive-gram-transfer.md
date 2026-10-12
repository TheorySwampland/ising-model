# Cut-prior hypercontractive transfer to the original actual Gram mass

Unit Ising 3.3.9; 2026-10-12 UTC. Sole mathematical author: /root/repeated_sector_bounds. Candidate identity: **CPH-author-v1**; zero completed reviews at its author freeze. This is a complete new finite author manuscript. Root previously authorized continuation on the original joint-Gram mechanism and supplied none of the formulas below. This continuation followed root’s reported stream error and does not pre-certify root adoption or publication. The source-navigation helper supplied old-source locations only, not these proof steps. All previous frozen objects remain unchanged.

The finite mechanism is an input-to-output norm transfer from all-linear-field covariance control, followed by an exact cut-prior density calculation. The resulting original Gram fee is a fractional exponential moment of the reverse cut-relative entropy. A critical Curie–Weiss calibration pays that new fee although the previous SCF soft-field fee fails there. No general finite-graph fee payment, original three-dimensional passage, moving tensor comparison, or non-Gaussian conformal-limit theorem is asserted.

The entropy-versus-barycenter principle is prior literature, in particular Chen–Eldan, arXiv:2203.04163v2, Lemmas 31 and 40 and the stochastic-localization entropy computation in Section 3.2.3. The finite proof is written here to fix all constants and the actual observation operator. Neither this principle nor ordinary conditional Jensen is claimed as a new general theorem. Any increment lies in its precise unchanged current/Gram cut-prior application and the stated finite calibration.

## 1. Unchanged finite experiment

Let \(\mu\) be a finite zero-field ferromagnetic Ising law on \(V\), with finite unordered pair couplings \(J_e\ge0\). Keep the full source \(X=\sum_xw_x\sigma_x\), \(w_x\ge0\), \(G_{ij}=E_\mu\sigma_i\sigma_j\), \(F=Gw\), and nonnegative rates \(q_iF_i\le w_i\). On the full observation set \(I=\{i:q_i>0\}\), let
\[
 s_i=\sqrt{q_i}\sigma_i,\qquad
 Q=\operatorname{diag}(q_i)_{i\in I},\quad A=\sqrt QG\sqrt Q,\qquad 0<\rho=\lVert A\rVert_{\rm op}\le1.
 \tag{CPH1}
\]

No probability normalization of \(q\), no bound on \(\sum_iq_i\), and no deletion of observed source-free blocks is imposed. An active root satisfies \(f_k=\sqrt{q_k}F_k>0\). If none exists, the source tensor is zero and no normalized Gram law is formed.

Normalize \(Z_U=2^{-|U|}\sum_{\sigma_U}e^{\sum_{e\subset U}J_e\sigma_e}\). With the original factorial current weights, let \(W_{xk}(C)\) be the two-current weight of a connected complete union on \(C\), with parity sources \(x\triangle k,\varnothing\), both physical marks retained, and singleton components allowed. The original RP law and Gram objects are
\[
\begin{split}
 Q_k(C)&=\frac{\sum_xw_xW_{xk}(C)}{F_k}
              \left(\frac{Z_{V\setminus C}}{Z_V}\right)^2,\\
 B_C&=A-\widetilde{\operatorname{Cov}}_{\mu_{V\setminus C}}(s),\qquad
 g_k(C,D)=\langle B_C,B_D\rangle_{\rm HS},\\
 T_0&=4\sum_kf_k^2\lVert E_{Q_k}B_C\rVert_{\rm HS}^2,\qquad
 \Pi_0(k,C,D)=\frac{4f_k^2}{T_0}Q_k(C)Q_k(D)g_k(C,D).
\end{split}\tag{CPH2}
\]

This uses sourced-plus-vacuum complete support, including positive even edges, and includes all repeated physical labels. Zero-field domain comparison gives \(B_C\ge0\) entrywise, not a PSD assertion. On a supported pair both sets contain \(k\), so \(g_k(C,D)\ge q_k^2>0\), and \(\Pi_0\) is the same original probability.

For the weighted field coordinate \(z\), set \(\zeta_U(z)=E_{\mu_U}e^{z\cdot s_U}\), \(\mu_z=e^{z\cdot s}\mu/\zeta_V(z)\), and \(R_C(z)=\zeta_{V\setminus C}(z)/\zeta_V(z)\). One original spin sample and independent Brownian noise produce \(O_t=ts+B_t^{\rm raw}\), with law \(P_t\). Its density and original target are
\[
\begin{split}
 p_t(z)&=\varphi_t(z)e^{-tq_\Sigma/2}\zeta_V(z),\qquad
 q_\Sigma=\sum_iq_i,\\
 N_{C,D}(t)&=E_{P_t}R_C^2R_D^2,\qquad
 \mathcal L(t)=E_{\Pi_0}N_{C,D}(t).
\end{split}\tag{CPH3}
\]

Here \(\varphi_t\) is the centered Gaussian density with covariance \(tI\), for \(t>0\). Set \(p^0_{C,t}=\varphi_t e^{-t(q_\Sigma-M_C)/2}\zeta_{V\setminus C}\), where \(M_C=\sum_{i\in C}q_i\). The original identity
\[
 p_tR_C^2R_D^2
 =e^{-t(M_C+M_D)}
       (p^0_{C,t})^2(p^0_{D,t})^2p_t^{-3}
 \tag{CPH4}
\]
is retained. \(p^0_C\) is the deleted-signal output, with zero signal and original noise on deleted coordinates. The new cut-prior output used below is a different auxiliary full-spin output and will not be identified with \(p^0_C\).

## 2. Finite entropy-to-norm interpolation

DSS's all-real-field entrywise covariance cap, finite positive association, and the zero-field matrix \(A\) give
\[
 \lVert\operatorname{Cov}_{\mu_z}(s)\rVert_{\rm op}\le\rho
 \quad\hbox{for every }z\in\mathbb R^I.
 \tag{CPH5}
\]
Indeed each covariance is PSD and entrywise between zero and \(A\); \(v^{\mathsf T}\operatorname{Cov}_{\mu_z}(s)v\le |v|^{\mathsf T}A|v|\le\rho|v|^2\). No Loewner bound by the nonscalar \(A\) is used.

Integrating the Hessian of the log partition along a real segment proves
\[
 \log E_{\mu_z}e^{v\cdot(s-E_{\mu_z}s)}
       \le\frac{\rho}{2}|v|^2.
\]
For every probability \(\nu\ll\mu_z\), the relative-entropy variational inequality then gives
\[
 D(\nu\Vert\mu_z)
 \ge v\cdot(E_\nu s-E_{\mu_z}s)-\frac{\rho}{2}|v|^2.
\]
Taking \(v=(E_\nu s-E_{\mu_z}s)/\rho\) proves the known entropic-stability estimate
\[
 |E_\nu s-E_{\mu_z}s|^2\le2\rho D(\nu\Vert\mu_z).
 \tag{CPH6}
\]

Here all priors have finite support. Let \(r>0\) be any fixed function on the original spin configurations, not necessarily normalized, and put
\[
 F_a(z)=E_{\mu_z}r^a,\qquad
 \mu_{z,a}=\frac{r^a}{F_a(z)}\mu_z,\qquad
 D_a(z)=D(\mu_{z,a}\Vert\mu_z).
\]
The original signal has constant squared norm, so the posterior given \(O_t=z\) is exactly \(\mu_z\), with no nonconstant quadratic tilt. Write \(m_{z,a}=E_{\mu_{z,a}}s\) and \(m_z=E_{\mu_z}s\). For each fixed \(a\), \(F_a(O_t)\) is the conditional-expectation martingale. Under the original observation innovation,
\[
 dF_a(O_t)=F_a(O_t)(m_{z,a}-m_z)\cdot dW_t,\qquad
 D_a=a\,\partial_a\log F_a-\log F_a.
 \tag{CPH7}
\]
The Brownian \(W_t\) is the observation innovation, not the independent raw noise before conditioning. Directly, the expectation generator is \(\mathscr L=\tfrac12\Delta+m_z\cdot\nabla\). The numerator \(E_\mu[r^ae^{z\cdot s}]\) and denominator \(\zeta_V(z)\) both satisfy \(\Delta H=q_\Sigma H\), because \(|s|^2=q_\Sigma\) is constant. Their quotient therefore has \(\mathscr LF_a=0\), while \(\nabla F_a=F_a(m_{z,a}-m_z)\). This also verifies CPH7 without an unproved drift cancellation.

Fix \(p>1\) and a finite terminal time \(T\ge0\). For \(0\le t\le T\), choose
\[
 a(t)=p-(p-1)e^{-\rho(T-t)},\qquad
 a'(t)=-\rho(p-a(t)),\qquad
 a(T)=1.
 \tag{CPH8}
\]
Thus \(1\le a(t)\le p\). For \(Y_t=F_{a(t)}(O_t)^{p/a(t)}\), the actual expectation derivative, including the moving input exponent, is
\[
\begin{split}
 \frac d{dt}E_{P_t}Y_t
 &=E_{P_t}\left[Y_t\left\{
       \frac{p(p-a)}{2a^2}|m_{z,a}-m_z|^2
       +\frac{pa'}{a^2}D_a\right\}\right]\\
 &\le\frac p{a^2}\,[\rho(p-a)+a']E_{P_t}(Y_tD_a)=0.
\end{split}\tag{CPH9}
\]
For fixed finite \(r>0\), all these quantities and the needed smooth coordinate derivatives are bounded uniformly in \(z\) and \(0\le t\le T\); Ito expectations are justified directly. The zero initial observation has posterior \(\mu\). Hence the exact norm transfer is
\[
 \boxed{
 E_{P_T}\big(E_{\mu_{O_T}}r\big)^p
 \le\left(E_\mu r^{\alpha_p(T)}\right)^{p/\alpha_p(T)},
 \qquad \alpha_p(T)=p-(p-1)e^{-\rho T}.}
 \tag{CPH10}
\]
The assertion extends to \(r\ge0\) by adding a positive \(\epsilon\) and taking the finite monotone limit; zero \(r\) is immediate. At \(T=0\), \(\alpha_p=1\) and equality holds. For \(p=1\), it is simply preservation of expectation. This is the original input/output operator, not AC's normalized-pair Langevin semigroup.

## 3. Exact cut prior and unchanged Gram fee

For any deterministic \(C\subseteq V\), let \(\nu_C=\mu_C\otimes\mu_{V\setminus C}\) be the full-vertex zero-field prior with only crossing couplings removed. Keep every rate and every signal coordinate. Write
\[
 V_C(\sigma)=\sum_{e\in\delta C}J_e\sigma_e,\qquad
 \Xi_C(u)=E_{\nu_C}e^{uV_C},\qquad
 I_C=D(\nu_C\Vert\mu).
 \tag{CPH11}
\]
Flipping all spins in \(C\) leaves \(\nu_C\) invariant and negates \(V_C\). Thus \(\Xi_C\) is even, \(\Xi_C(0)=1\), and \(\Xi_C(u)\ge1\). The exact full-prior density is
\[
 r_C=\frac{d\nu_C}{d\mu}=\Xi_C(1)e^{-V_C},\qquad
 I_C=\log\Xi_C(1),\qquad
 E_\mu r_C^a=\Xi_C(1)^{a-1}\Xi_C(a-1).
 \tag{CPH12}
\]
The entropy formula uses \(E_{\nu_C}V_C=0\). It is reverse cut-relative entropy, not the usual mutual information of the full prior; no boundary-cardinality entropy cap is asserted.

The actual output density of this full cut prior divided by the original output density is
\[
 \ell_C(z)=E_{\mu_z}r_C
       =\frac{\zeta_C(z)\zeta_{V\setminus C}(z)}{\zeta_V(z)}
       =\zeta_C(z)R_C(z)\ge R_C(z).
 \tag{CPH13}
\]
The normalized Gaussian factors cancel because both full-spin signals have the same constant norm. The last inequality follows from zero-field spin-flip symmetry and Jensen, \(\zeta_C(z)\ge1\), for all real mixed fields.

Set \(u_t=3(1-e^{-\rho t})\), so \(\alpha_4(t)=1+u_t\). CPH10 and CPH12 give
\[
 E_{P_t}R_C^4
 \le [\Xi_C(1)^{u_t}\Xi_C(u_t)]^{4/(1+u_t)}.
 \tag{CPH14}
\]
Cauchy--Schwarz is applied at the same actual output for \(C,D\), then the original \(\Pi_0\) is restored without changing its source, root, normalizer, or one power of \(g\):
\[
\begin{split}
 K_C(t)&=[\Xi_C(1)^{u_t}\Xi_C(u_t)]^{2/(1+u_t)},\\
 N_{C,D}(t)&\le K_C(t)K_D(t),\\
 \boxed{\mathcal L(t)\le E_{\Pi_0}[K_C(t)K_D(t)].}
\end{split}\tag{CPH15}
\]

For \(0\le\rho t\le\log(3/2)\), \(0\le u_t\le1\). Convexity of \(\log\Xi_C\) gives \(\log\Xi_C(u_t)\le u_t\log\Xi_C(1)\). Therefore
\[
 \boxed{
 \mathcal L(t)\le
 E_{\Pi_0}\exp\{\kappa_\rho(t)(I_C+I_D)\},\qquad
 \kappa_\rho(t)=\frac{4u_t}{1+u_t}\le2.}
 \tag{CPH16}
\]
The time coefficient tends to zero, with \(\kappa_\rho(t)=12\rho t+O(t^2)\) at fixed \(\rho\). There is no \(q_\Sigma\) or off-diagonal covariance trace in this bound. The new original Gram entropy fee is not yet controlled on general finite graphs or on the original three-dimensional sequence.

## 4. Critical Curie--Weiss calibration of this new fee

This subsection concerns exactly the already closed CWS family: \(K_N\), each unordered edge \(J=1/N\), \(w_i=1\), \(q_N=1/\chi_N\), \(\rho_N=1\), \(N\ge2\). It does not tune deleted blocks back to criticality. The needed old CWS conclusions are the original \(Q_k\) identity \(E_{Q_k}S_C=1\), \(S_C=q_N|C|\); \(\chi_N/\sqrt N\to v_0>0\); and a fixed-size window of positive \(Q_k\) probability on whose pairs \(g\ge g_*>0\). The complete CWS1–18 review and the actual author's full reception have now occurred; their exact identities are bound in the source table and companion author freeze.

Let
\[
 {\cal Z}_{n,N}=E_{\mathrm{iid}}\exp(M_n^2/(2N))
   =\sqrt{\frac N{2\pi}}\int_{\mathbb R}
       e^{-Ny^2/2}\cosh(y)^n\,dy.
\]
The constant \(e^{-n/(2N)}\) converts this to the actual normalized Ising partition. For \(m=|C|\), those constants cancel exactly in
\[
 \Xi_C(1)=\frac{{\cal Z}_{N,N}}
                    {{\cal Z}_{m,N}{\cal Z}_{N-m,N}}.
 \tag{CPH17}
\]

There are constants independent of \(N,m\) such that
\[
 {\cal Z}_{N,N}\le c_1N^{1/4},\qquad
 {\cal Z}_{N-m,N}\ge
       c_2\,\frac{N^{1/4}}{\sqrt{1+m/\sqrt N}}
       \quad(0\le m\le N/2).
 \tag{CPH18}
\]
For the upper bound, on a fixed small interval use \(\log\cosh y\le y^2/2-cy^4\), and outside it use the strictly positive quadratic gap \(y^2/2-\log\cosh y\ge c_\epsilon y^2\). Multiplication by the prefactor \(\sqrt N\) gives \(O(N^{1/4})\). This is the same elementary critical partition estimate behind the prior CWS zero-field tails, not a new quartic limit theorem.

For the lower bound use \(\log\cosh y\ge y^2/2-Cy^4\) on \([-1,1]\), and integrate only over \(|y|\le(\sqrt N+m)^{-1/2}\). There the exponent is at least \(-my^2/2-CNy^4\ge-1/2-C\). The prefactor times the interval length is a constant times the right-hand side of CPH18. This proves a lower bound uniform even when \(m/\sqrt N\) is not in a fixed compact window.

Since \({\cal Z}_{m,N}\ge1\), symmetry in the two block sizes and CPH18 imply \(\Xi_C(1)\le c\sqrt{1+\min(m,N-m)/\sqrt N}\). The existing uniform upper bound on \(\chi_N/\sqrt N\) then gives a fixed \(K\ge1\) with
\[
 1\le\Xi_C(1)\le K\sqrt{1+S_C}
 \qquad\hbox{for every }N\ge2,\ C\subseteq V.
 \tag{CPH19}
\]
Finitely many small \(N\) are absorbed in a finite deterministic constant; no numerical enumeration is used or needed.

Write \(D_N=E_{Q_k\otimes Q_k}g_k(C,D)\), independent of \(k\) by root exchangeability. The same original CWS window and pointwise Gram upper bound imply constants \(0<d_0\le c_0<\infty\) with
\[
 D_N\ge d_0,\qquad 0\le g_k(C,D)\le c_0
 \qquad(N\ge2).
 \tag{CPH20}
\]
For large \(N\), the lower bound is \((3/32)^2g_*\) by the original \(Q_k\otimes Q_k\) window; the upper is CWS12. For finitely many remaining sizes, \(D_N\ge q_N^2>0\) and \(g\le\lVert A_N\rVert_{\rm HS}^2\le N\) suffice. This is a finite-family uniform constant, not a denominator dropped from \(\Pi_0\).

With \(X_{C,D}=\Xi_C(1)\Xi_D(1)\ge1\), CPH19, CPH20, the exact \(\Pi_0=(1/N)Q_kQ_k g/D_N\), and \(E_{Q_k}(1+S_C)=2\) prove
\[
 E_{\Pi_0}X_{C,D}^2
 \le \frac{K^4c_0}{d_0}
       \frac1N\sum_k
          \big(E_{Q_k}(1+S_C)\big)^2
 \le {\cal M}:=\frac{4K^4c_0}{d_0}<\infty .
 \tag{CPH21}
\]
The \(Q_k\) pair is independent only in this base expression before its exact \(g/D_N\) tilt. The moment bound is for the actual joint \(\Pi_0\), not for an unweighted pair substitute.

For \(0\le\kappa\le2\), Jensen gives \(E_{\Pi_0}X^\kappa\le{\cal M}^{\kappa/2}\). Consequently the new entropy fee and its original actual target obey
\[
 \boxed{
 1\le E_{\Pi_0}e^{\kappa_1(t)(I_C+I_D)}
       \le{\cal M}^{\kappa_1(t)/2},\qquad
 \mathcal L_N(t)\le{\cal M}^{\kappa_1(t)/2},
 \quad 0\le t\le\log(3/2),\ N\ge2.}
 \tag{CPH22}
\]
In particular the new fee tends uniformly to one as \(t\downarrow0\). This does not assert \(\mathcal L_N(t)\to1\) as \(N\to\infty\) at fixed positive time, nor a sharp constant \({\cal M}\).

The old OGM theorem already pays actual \(\mathcal L_N\) on a smaller explicit interval and on every uniformly coupled complete graph. That existence of an actual small-time bound is not claimed new. The specific new calibration pays the cut-relative-entropy fee, unlike the divergent old SCF soft-field fee in CWS17, and this written argument supplies the displayed interval for the prescribed critical family.

## 5. Sources, present scope, and review boundary

The original RP current/Gram law and actual output are prior facts, restated to prevent a law substitution. The already authored and reviewed OGM and SCF contain the precise DSS covariance cap and cut/full-output identities; those elementary identities are reconstructed above. CPH6 is an existing entropic-stability principle. Chen–Eldan's primary PDF at https://stanford.edu/~montanar/TEACHING/Stat319/PAPERS/chen2022localization.pdf identifies arXiv:2203.04163v2, 2022-06-06. The author directly read the text of Lemma 31, the Section 3.2.3 entropy computation and Proposition 39, and Lemma 40 with its proof via retrieved primary text. The entire paper was not read or independently audited. No global originality claim for a general hypercontractivity theorem follows from a bounded search.

The author personally fully reread the cached MC main and the complete SFA audit during this new continuation. The helper's frozen fixed-cut-prior-and-score-source-navigation.md was personally read in its entirety, 91 LF. Its five complete old-main readings and FCM partial reading remain the helper's actual read ledger, not this author's new readings. In those specified bodies it located GL22's existing forest discounted-score payment and distinguished AC's fixed-pair Langevin semigroup from the original observation operator. That finite source-location assistance contains none of CPH7–22's proof steps and gives zero review votes.

CWS main/freeze, the just-delivered complete 562-LF nonauthor review, and the author's 75-LF actual reception remain frozen. The author personally read the review as 1–190, 191–380, 381–562, then wrote and completely read the actual reception before starting this checkpoint. CWS's one full review is not a review of CPH.

CPH16 still requires an original \(\Pi_0\) moment of the reverse cut-relative entropy. No bound for it in the original fixed-coupling three-dimensional critical Gaussian probe is proved here; \(I_C\) is not bounded by a mere information-bit count, and q-adaptation alone has not paid its average. The likelihood factor \(R_C\) and frozen initial matrix Gram are not the moving deletion Hessian \(H_C(z)\). CPH22 pays neither that moving comparison nor the original positive amplitude.

The present finite arguments do not define or interchange an infinite current law, an infinite observation, a source exhaustion, or the original \(\lambda_R\) limit. All-real-Schwartz, pure power, full positive meshes, OS/clustering and full conformal covariance retain their original OPEN status. No source renormalization, independent pair output, current-support FKG, CJN all-order input, or normalization deletion is used.

Only new scratch author material is written. No mathematical program, CAS, numerical search, spin/current enumeration, quadrature or simulation has been run. Text and hash tools are administrative only. The main, this exact source ledger, and the companion author freeze require a new complete nonauthor review before adoption. Root’s undelivered CIG review draft remains unopened and uncounted; CPH neither completes it nor announces any remote publication. All repeated-label, source/rate, original output, current and Gram normalizations are retained. At zero time the ratios and targets are interpreted directly, not via a degenerate Lebesgue density. Empty/full cuts have zero crossing energy and satisfy the same bounds.


## 6. Exact local sources and personal read ledger

All listed files are under /workspace/scratch/8adc72944d9b/. These are exact historical objects, not a claim to have queried current remote main. Hashes bind bytes; the final column separately states the author’s own actual semantic reading. A prior review does not review CPH.

| Source | Bytes / LF / CR | SHA256 | Git blob | Author’s actual read and scope |
| --- | ---: | --- | --- | --- |
| RP main — peer_alb_upstream/root-pair-posterior-budget.md | 15923 / 266 / 0 | 58a07c1d99e17b5ab0afa396c79b827fa08987cefa3ac94c9b82f77ca62c5bcf | 016dbf0d0bddadbda6910aa0f24852657732f497 | Earlier personal complete reading retained; original finite current/Gram identity is restated here. No new complete ancestor review. operative prior identity | 
| RP complete review — peer_two_terminal_reference/review-root-pair-posterior-budget.md | 18961 / 217 / 0 | a63c11701a0c4354c7388bb1624d78883837b2adc1a903385cc0aef39e83128d | d8ba732cb9a75395b695a3120ae7a3bfea6b6e9e | Earlier personal complete reading retained. This is a prior source review, not a CPH vote. prior source status | 
| OGM main — off-diagonal-gram-mass-payment.md | 33458 / 470 / 0 | 010fbe8794ed4482507d10467ee5faf95a454bd8a61b2f6954ecf5236b098172 | 83b12715ebba64c18abbe823cb5ba09babc3a01c | Own earlier complete formation/self-read; current fresh reread LF 1–210. CPH uses original setup, DSS cap, and the stated old complete-graph comparison. operative setup and covariance cap; comparison | 
| OGM author freeze — off-diagonal-gram-mass-payment-author-freeze.json | 13422 / 273 / 0 | 200e99248aee3b004aa482081dd78f9842e0eedd05964a8e6af690f49553eeb1 | 755854128820bfee433f90d61c475c7f7e138bcd | Earlier complete author self-read retained; current identity check only. prior frozen identity | 
| OGM complete review — off-diagonal-gram-mass-payment-review.md | 43249 / 494 / 0 | 13491a264687177bf5b298c9ab5ace681e8db7d13b2ceda53697c86ade48805d | c93ac695535a7690f18f32748facfd0d11d1b71f | Earlier actual-author reception included full LF 1–200 and 201–494; no new complete reread in CPH. prior complete review status | 
| OGM actual reception — off-diagonal-gram-mass-payment-acceptance.md | 12656 / 126 / 0 | f4403b9e648a136ce2a065f7a082b9033df8d539dd74d51b3dc017f7b72aa67c | a9c1c6e22255ab6a4a83eaf793974d04d9c771c1 | Own earlier actual author reception and complete 126-LF self-read retained. prior actual acceptance | 
| SCF main — soft-cut-field-gram-fee.md | 29010 / 395 / 0 | 39978f1c039a920516d9eb04a59a24ce55ddc8141e809f3c5d882d6d85feed8f | edc993fdb464068a06657668f63cb5d4d5bd30fb | Own complete author reading LF 1–200 and 201–395 retained; exact cut/output identity is rederived here. operative cut definition and prior covariance interface | 
| SCF author freeze — soft-cut-field-gram-fee-author-freeze.json | 34049 / 499 / 0 | d0c27083304baf344527c32f5b6ba93d078214ae58e530aaa606b2531a396f94 | 6c9ae83bbb4d49c2df3f36a809217175a0c34739 | Own complete freeze reading LF 1–230, 231–460 and 461–499 retained. prior frozen identity | 
| SCF complete review — soft-cut-field-gram-fee-review.md | 34702 / 438 / 0 | 04d4ea7e42cb860a9c184095d22ca77ceec9a456cd2b0ad503244af86b68f239 | 689a78854753aec06fe2959f71c3c81903754e99 | Personally fully read LF 1–150, 151–300, 301–438 for actual author reception in this continuous task. prior complete review status | 
| SCF actual reception — soft-cut-field-gram-fee-acceptance.md | 10448 / 84 / 0 | 84de418bb5527f7707320bdd3ce82a3e35d39dfb15d723e5c44ca97ee5c880fb | 388e5a8dcb02ac9491eded029cd7f576e31a226a | Own actual reception and complete single 84-LF self-read retained. prior actual acceptance | 
| CWS main — critical-curie-weiss-soft-fee-obstruction.md | 28998 / 327 / 0 | 2b21c501eb55f10c37c9c6e265b822e10f4cfa90f44464cbae373cad8bd86fb1 | bc3abeea25453860d6e4af44984a4c46ae8dda6b | Own complete author self-read LF 1–180 and 181–327 retained. Operative CWS4–13, and old OGM attribution in CWS18. operative critical-family moment, window and Gram facts | 
| CWS author freeze — critical-curie-weiss-soft-fee-obstruction-author-freeze.json | 18036 / 304 / 0 | 440dc1c48ef530ce3f3e3775755ed0150d7758012c3192dee638602553cf9d1c | 4e79dabd94de6d04be361f78c1bdbb17742ab5aa | Own complete freeze self-read LF 1–160 and 161–304 retained. prior frozen identity | 
| CWS complete review — critical-curie-weiss-soft-fee-obstruction-review.md | 40041 / 562 / 0 | 58c7ad1aa3bada1af78862376b32b143852e53ff7c62480f97c7e6973509f5e0 | 1b2ea8f6e38bb192f0000eccde19591789227272 | Fresh personal full reception read LF 1–190, 191–380, 381–562, completed by 17:16:22 UTC. operative prior complete review status | 
| CWS actual reception — critical-curie-weiss-soft-fee-obstruction-acceptance.md | 10930 / 75 / 0 | ac86c72e704716322469d45794f8b42d0f3ab111f085dd5df57eb2dec6247dd0 | 635b62bef9fcf2cf930270e11fd5e88474e4d8b0 | Own newly completed actual reception; final entire 75-LF self-read before 17:19:25 UTC. operative prior actual acceptance | 
| MC main — peer_alb_upstream/mass-curl-likelihood-interface.md | 18005 / 408 / 0 | 56e7af73395f242df954f30fa9e7b7b1423c5c630826563c02b429c9e0eab0a8 | e821fff6a3d7b041b8aca91b6af6fc36631125f3 | Fresh personal single complete read of all 408 LF during CPH exploration; original mass/curl and moving boundary only. scope comparison, not a premise for CPH10 | 
| Finite source navigation — fixed-cut-prior-and-score-source-navigation.md | 11197 / 91 / 0 | d07193b30e8007c56797d8fc7c115f3709f739393ab42dbeac78536fdd6b52ee | 9d98866c8c22403d9baba804216df94b0cd35a97 | Personally read all 91 LF in one complete output. Helper source reads remain its own; zero proof-formation contribution and zero review votes. bounded source/attribution navigation | 
| Primary source scope — cph-primary-source-scope.md | 2600 / 20 / 0 | a9721755c37545dcf5cfec8432d7fe2142a7f7da187ff3ac1ba7456fb8a2683a | 0f87760b64c0f203a02c02f6da7c9940461d9961 | New exact scope record for the author’s direct Chen–Eldan primary passages and previously read DSS passages; all 20 LF personally read in one complete output before freeze. primary input attribution and read-scope record | 

The primary scope record binds only the declared reading and locators; it is not a byte-frozen copy of either entire external paper. The limited source navigation gives no global absence or priority proof. No complete new review of RP, OGM, SCF, CWS, MC or Chen–Eldan is counted here.

The three preservation guards are the 253-LF CPH checkpoint, the 352-LF CIG author main and its 274-LF freeze. Their exact identities and historical scope are in the companion freeze. Neither the root’s undelivered review nor any other forming manuscript is included. The author independently started a later original-lattice fee calibration in another scratch checkpoint; it is not used as a CPH premise and is not part of this candidate’s review scope. The CPH finite theorems retain exactly the stated unpaid original-state fee boundary.

This complete main preserves the checkpoint’s CPH1–22 proof content while making the rate matrix, Gaussian density, quotient-generator verification and source ledger explicit. It is a distinct author version, not a claim that its bytes equal the checkpoint. The author must personally read the final main and the final freeze in full, then deliver their exact identities before a designated nonauthor first opens the candidate. The same author’s later actual review reception is a separate act and contributes no additional review vote.
