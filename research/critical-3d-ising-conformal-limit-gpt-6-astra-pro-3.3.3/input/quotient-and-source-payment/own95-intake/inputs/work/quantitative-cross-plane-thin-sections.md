# Quantitative cross-plane thin sections at logarithmic deficit scales

Batch 95 adoption, 2026-10-09 UTC: the exact author raw is da49809433dd87b2586ad52454fdcbc7a1f1d7ec. Its pending-review wording below describes the 2026-10-08 author freeze. The [complete independent review](review-quantitative-cross-plane-thin-sections.md), by review_native_initial_cost, passed every QTS1–29 and all prose with zero mandatory changes. Root is the new proof author, not an independent reviewer. The [adoption audit](../input/quantitative-cross-plane-source-audit.md) binds all actual raw objects and this navigation-only insertion.

Unit Ising 3.3.3. Author: root. This is a new quantitative composition of already published COT, NDT and MPC inputs. The original cross-source construction, spectral zero atom and qualitative thin-and-rich geometry belong to COT; the probability-Laplace modulus belongs to NDT; the complete microscopic linear projection limit belongs to MPC. No new proof of those inputs or literature-wide novelty is claimed. At this author freeze a complete independent review of this new composition has not yet occurred.

## 1. State, source, common calibration and the conditional branch

Work in the prescribed zero-field critical infinite free nearest-neighbor Ising state on the complete cubic lattice. Write \(G(x,y)=E(\sigma_x\sigma_y)\). Retain the original full Gaussian source and normalization, without truncation or source-dependent replacement:
\[
 w_R(x)=e^{-|x|^2/(2R^2)},\quad
 X_{w,R}=\sum_xw_R(x)\sigma_x,\quad
 V_{w,R}=EX_{w,R}^2,\quad
 \lambda_R=\sum_xw_R(x)G(0,x),\quad
 S_R=R^3\lambda_R,\quad
 \delta_R=\frac{-\kappa_4(X_{w,R})}{2V_{w,R}^2}.
 \tag{QTS1}
\]
All radii in this note lie on one of the previously selected SQ kernel subsequences. Its actual NKO limit is \(\kappa\). The additional hypothetical branch is \(\delta_R\to0\). For the positive-probability conclusion, the actual Stieltjes measure \(\rho\) of this same \(\kappa\) is assumed not to be supported at a single mass. No existence of this branch is asserted, and no other radii or kernel are substituted.

Let \(P=\{0\}\times\mathbb Z^2\), and use one source-independent natural plane calibration:
\[
 a_R(i)=e^{-|i_\parallel|^2/(2R^2)}1_{\{i\in P\}},\qquad
 \Lambda_R=\|\sqrt{a_R}G_P\sqrt{a_R}\|,\qquad
 q_R=a_R/\Lambda_R,\qquad
 K_R=\sqrt{q_R}G_P\sqrt{q_R}.
 \tag{QTS2}
\]
Thus \(\|K_R\|=1\), \(q_R>0\) at every plane site and \(\sum_Pq_R<\infty\) at each fixed radius. Fix \(0\ne f\in C_c^\infty(\mathbb R^3)\), \(f\ge0\), supported in \(x_1\ge a_0>0\). Let \(\vartheta(x_1,x_\parallel)=(-x_1,x_\parallel)\), \(g=f\circ\vartheta\), and \(h_R(x)=h(x/R)\). Each \(h=f,g,f+g\) satisfies \(0\le h_R\le c_h w_R\), uniformly in \(R\). Put
\[
 X_{h,R}=\sum_xh_R(x)\sigma_x,\quad
 V_{h,R}=EX_{h,R}^2,\quad
 F_{h,R}=Gh_R,\quad
 C_R=E(X_{f,R}X_{g,R})=f_R^{\mathsf T}Gg_R .
 \tag{QTS3}
\]
These variances and \(C_R\) are positive on a scale tail. Ratios \(V_{w,R}/V_{h,R}\) and \(V_{h,R}/C_R\) are bounded on that tail by COT's same-kernel source limits. Constants below may depend on this fixed subsequence, \(f\), and the already fixed input constants; they are independent of \(R,t,N,\epsilon\) on the tail. No effective start of the tail is asserted.

For ordered marks \(a,b\), use the original complete positive component \(C\) of one current with sources \(a\triangle b\) and an independent vacuum current, with its complete-record free-volume law. The root is retained when the marks coincide. Let
\[
 Z_R(C)=\sum_{i\in C\cap P}q_R(i),\qquad
 L_R(h,k;t)=\sum_{a,b}h_R(a)k_R(b)G(a,b)
     E^{\,a\triangle b,\varnothing}e^{-tZ_R(C)} .
 \tag{QTS4}
\]
The same current kernel and plane rates are used for every endpoint source. Dividing the weights with \(h=f,k=g\) by exactly \(C_R\) defines the positive ordered cross law \(\mathcal Q_R^{fg}\); dividing those with \(h=k=w\) by \(V_{w,R}\) defines the unchanged original law \(\mathcal Q_R^w\). There is no factor two in either cross normalization. This \(C\) is the complete source-plus-vacuum component, not the positive or odd component of a single current, and not an FK cluster.

Under \(\mathcal Q_R^{fg}\), the marks lie on opposite strict sides of \(P\). The sourced nearest-neighbor path crosses \(P\), so \(Z_R>0\) almost surely at each fixed radius. This strict positivity does not give a uniform lower bound on its size.

## 2. Exact inputs and the result

The inputs are the published [COT main](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/cross-plane-occupation-and-thin-sections.md) and its [complete review](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-cross-plane-occupation-and-thin-sections.md), [NDT](../../../../matching-and-growth/own93-intake/sources/work/total-natural-dose-and-growing-plane-comparison.md) and its [complete review](../../../../matching-and-growth/own93-intake/sources/work/review-total-natural-dose-and-growing-plane-comparison.md), and [MPC](../../../../matching-and-growth/own93-intake/sources/work/separated-microscopic-plane-linear-continuity.md) and its [complete review](../../../../matching-and-growth/own93-intake/sources/work/review-separated-microscopic-plane-linear-continuity.md). Their exact immutable identities and actual reading scopes accompany this note.

For clarity the three specific paid assertions are recorded here.

* **COT5, COT10–16:** the same-rate unnormalized small-time comparison for each \(h=f,g,f+g\), the spectral-probability representation of its self linear residual, the source covariance limits, and the reflected full-plane mass-variance identity. COT's source extension, its true descendant law and its original \(\delta_R^{1/68}\) budget are inputs; they are not obtained here by substituting a new source in an older Gaussian-only theorem.
* **NDT14–17:** if two probability Laplace transforms on \([0,\infty)\) differ by at most \(e\) on \([0,t_0]\), their difference on \([0,T]\) is at most \(C_{t_0}\sqrt{(1+T)/N}+C7^Ne\), for every integer \(N\ge2\). No mass moment or exponential-tail assumption is required.
* **MPC4 at one plane of height zero:** the squared projection of \(X_{f,R}\) onto the complete closed real linear span of all actual plane spins, divided by \(S_R\), converges to the full continuum trace energy of the same \(\kappa,f\). The separation restriction is empty for one plane. This is linear prediction, not a conditional sigma-field assertion.

Let \(\Pi_P\) denote that actual microscopic linear projection and define
\[
 d_R=1-\frac{\|\Pi_PX_{f,R}\|_2^2}{C_R},\qquad
 d=\frac{\mathcal R_\kappa(f,f)-\mathcal J_\kappa(f,f)}
           {\mathcal R_\kappa(f,f)} .
 \tag{QTS5}
\]
Here \(\mathcal R_\kappa\) is COT's reflected source covariance, and \(\mathcal J_\kappa\) its full plane trace energy. We will verify \(d_R\to d\). COT's mass-variance identity gives \(0<d<1\) under the stated non-single-mass hypothesis.

**Theorem.** On the stated scale tail, for every integer \(N\ge2\) and every \(t\ge0\),
\[
 \left|
 E_{\mathcal Q_R^{fg}}e^{-tZ_R}
 -\frac{\Psi_R(f,g;t)}{C_R}
 \right|
 \le C_f\left[\sqrt{\frac{1+t}{N}}+
                    7^N\delta_R^{1/68}\right],
 \tag{QTS6}
\]
where \(\Psi_R\) is the actual common-channel linear residual defined below. For \(0<\delta_R<1\), set
\[
 \ell_R=\log(1/\delta_R),\qquad
 N_R=\left\lfloor\frac{\ell_R}{136\log7}\right\rfloor .
 \tag{QTS7}
\]
The following conclusions are used only on the tail \(N_R\ge2\). For every \(\epsilon>0\),
\[
 \begin{split}
 \mathcal Q_R^{fg}(0<Z_R\le\epsilon)
 \ \ge\ d_R
 -C_f\left[N_R^{-1/2}+(N_R\epsilon)^{-1/4}
                         +\delta_R^{1/136}\right]
 -e^{-\sqrt{N_R\epsilon}} .
 \end{split}
 \tag{QTS8}
\]
A negative right side is simply a trivial lower bound. Thus every deterministic sequence \(\epsilon_R\to0\) with \(N_R\epsilon_R\to\infty\) satisfies
\[
 \liminf_R\mathcal Q_R^{fg}(0<Z_R\le\epsilon_R)\ge d.
 \tag{QTS9}
\]
In particular one may prescribe
\[
 \epsilon_R=\frac{(\log N_R)^2}{N_R},\qquad
 t_R=\frac{N_R}{\log N_R},\qquad N_R\ge3.
 \tag{QTS10}
\]
The discrepancy in QTS8 is then bounded by
\(C_f[N_R^{-1/2}+(\log N_R)^{-1/2}+\delta_R^{1/136}]+N_R^{-1}\).
This is an explicit threshold in the original deficit. The residual \(d_R\to d\) remains qualitative; no unproved rate for kernel convergence is inserted.

There is a finite \(D\ge1\), independent of \(R\) on the tail, with \(d\mathcal Q_R^{fg}/d\mathcal Q_R^w\le D\). Let \(E_R^{\rm cross}\) be the actual ordered-mark event \(a\in\operatorname{supp}f_R,\ b\in\operatorname{supp}g_R\). COT's same-law RLS rich-section event is denoted by \(\mathcal A_R^\xi\) below. With \(\xi=d/(2D)\), every sequence in QTS9 also satisfies
\[
 \liminf_R\mathcal Q_R^w
 (E_R^{\rm cross},\,0<Z_R\le\epsilon_R,\,\mathcal A_R^\xi)
 \ge \frac{d}{2D}>0.
 \tag{QTS11}
\]
No law is conditioned on being rich, and no independence between the events is needed.

## 3. Quantitative continuation is applied before cross polarization

For the same \(q_R\), the exact self linear residual is
\[
 \Psi_R(h,h;t)=V_{h,R}
 -t\langle\sqrt{q_R}F_{h,R},
              (I+tK_R)^{-1}\sqrt{q_R}F_{h,R}\rangle.
 \tag{QTS12}
\]
Define the symmetric bilinear form \(\Psi_R(h,k;t)\) by polarization. COT5, on one common \(0\le t\le t_0\), gives
\[
 0\le\Psi_R(h,h;t)-L_R(h,h;t)
 \le C_h V_{w,R}t^2\delta_R^{1/68},
       \qquad h=f,g,f+g.
 \tag{QTS13}
\]
Only the original, undeleted self variances are divided out in the next step. Their positive scale-tail lower ratios are already paid. No descendant variance is given a lower bound or canceled after an inequality.

The functions \(L_R(h,h;t)/V_{h,R}\) and \(\Psi_R(h,h;t)/V_{h,R}\) are both probability Laplace transforms. The first is the actual positive self endpoint law. For the second, COT's exact representation uses \(q_b=w_R/\lambda_R\), \(K_b=\sqrt{q_b}G\sqrt{q_b}\), \(v_h=K_b^{1/2}(h_R/\sqrt{q_b})\), and
\(B_R=K_b^{1/2}\operatorname{diag}(q_R/q_b)K_b^{1/2}\).
It gives
\[
 \Psi_R(h,h;t)=\langle v_h,(I+tB_R)^{-1}v_h\rangle,
 \quad \|v_h\|^2=V_{h,R},\quad 0\preceq B_R\preceq I.
 \tag{QTS14}
\]
Thus its spectral measure divided by \(V_{h,R}\) is a probability on \([0,1]\). At spectral value \(\beta>0\), \((1+t\beta)^{-1}\) is the Laplace transform of an exponential variable of mean \(\beta\); at \(\beta=0\) use the constant zero. The possible zero atom is retained. This is a Hilbert-space identity in the actual Ising covariance, not an assumption that the Ising spins are Gaussian.

After division by \(V_{h,R}\), QTS13 has small-interval error at most \(C'_h\delta_R^{1/68}\). Apply NDT14 separately to these three pairs of probabilities, for arbitrary \(T,N\). Multiply back by \(V_{h,R}\), then use the exact common-rate identities
\[
 \begin{split}
 2L_R(f,g;t)&=L_R(f+g,f+g;t)-L_R(f,f;t)-L_R(g,g;t),\\
 2\Psi_R(f,g;t)&=\Psi_R(f+g,f+g;t)-\Psi_R(f,f;t)-\Psi_R(g,g;t).
 \end{split}\tag{QTS15}
\]
The bounded scale-tail ratios \(V_{h,R}/C_R\) prove QTS6 by taking \(T=t\). The cross error has no asserted sign. In particular the proof never treats a signed polarized spectral measure as a probability to which NDT could be applied directly.

## 4. The exact microscopic hard floor pays the moving-time step

The next argument stays at fixed \(R\) until the displayed projection limit is invoked. In the real \(L^2\) of the actual Ising state, define the bounded operator
\[
 T_R:\ell^2(P)\longrightarrow L^2,\qquad
 T_Rc=\sum_{i\in P}\sqrt{q_R(i)}c_i\sigma_i .
 \tag{QTS16}
\]
The sum converges by \(\sum_Pq_R<\infty\). Its Gram operator is \(T_R^*T_R=K_R\), and \(T_R^*X_{h,R}=\sqrt{q_R}F_{h,R}\). Since every \(q_R(i)\) is positive, the closure of \(\operatorname{ran}T_R\) is exactly the full plane-spin linear space. In particular it is not a finite test class. The spectral theorem, or the bounded \(T_R^*T_R/T_RT_R^*\) identity, gives
\[
 \begin{split}
 A_R(t)&:=t\langle T_R^*X_{f,R},
                   (I+tT_R^*T_R)^{-1}T_R^*X_{f,R}\rangle\\
 &=\langle X_{f,R},\,tT_RT_R^*(I+tT_RT_R^*)^{-1}X_{f,R}\rangle
 \ \uparrow\ \|\Pi_PX_{f,R}\|_2^2 .
 \end{split}\tag{QTS17}
\]
Indeed \(t\beta/(1+t\beta)\) increases to \(1_{\{\beta>0\}}\), so the strong limit is the orthogonal projection onto the closure of \(\operatorname{ran}T_R\).

Reflection fixes every plane point and the original covariance, hence \(F_{g,R}=F_{f,R}\) on \(P\). The polarized correction in QTS12 is therefore exactly \(A_R(t)\), including when \(f\) is not tangentially symmetric. Consequently
\[
 \frac{\Psi_R(f,g;t)}{C_R}
       =1-\frac{A_R(t)}{C_R}
       \ \ge\ 1-\frac{\|\Pi_PX_{f,R}\|_2^2}{C_R}
       =d_R,\qquad t\ge0 .
 \tag{QTS18}
\]
No estimate uniform in \(R\) for the approach \(t\to\infty\) is needed. Nor does this argument need an additional assumption that \(d_R\) is nonnegative at each prelimit radius; its positive limiting value will suffice.

Apply MPC4 with one plane, height zero and the fixed Schwartz source \(f\). It gives
\[
 \frac{\|\Pi_PX_{f,R}\|_2^2}{S_R}\longrightarrow
 J_{\{0\},f},\qquad
 \frac{C_R}{S_R}\longrightarrow\mathcal R_\kappa(f,f)>0 .
 \tag{QTS19}
\]
Here the second assertion is COT13. To identify the first limit with precisely COT's \(\mathcal J_\kappa\), retain the same Fourier convention \(\kappa(x)=\int e^{iQ\cdot x}F(Q)\,dQ\) and \(\widehat f(Q)=\int e^{-iQ\cdot u}f(u)\,du\). In one plane the MPC Gram denominator is \(m(p)=\int F(q,p)\,dq\), and its source numerator is \(b(p)=\int\widehat f(q,p)F(q,p)\,dq\). With
\[
 \begin{gathered}
 F(q,p)=\int\frac{\rho(d\lambda)}{q^2+|p|^2+\lambda},\qquad
 a_\lambda(p)=\sqrt{|p|^2+\lambda},\\
 m(p)=\pi\int\frac{\rho(d\lambda)}{a_\lambda(p)},\qquad
 \omega_p(d\lambda)=\frac{\pi\,\rho(d\lambda)}
                         {m(p)a_\lambda(p)},\\
 A_f(p,\lambda)=\int f(u)e^{-u_1a_\lambda(p)}e^{ip\cdot u_\parallel}\,du,
 \qquad
 b(p)=m(p)\overline{E_{\omega_p}A_f(p,\lambda)},
 \end{gathered}\tag{QTS20}
\]
the last identity is the elementary normal Fourier integral, already used and absolutely justified in COT15. Thus
\[
 \begin{split}
 J_{\{0\},f}
 &=\int\frac{|b(p)|^2}{m(p)}\,dp
   =\mathcal J_\kappa(f,f),\\
 \mathcal R_\kappa(f,f)
 &=\int m(p)E_{\omega_p}|A_f(p,\lambda)|^2\,dp,\\
 \mathcal R_\kappa(f,f)-\mathcal J_\kappa(f,f)
 &=\int m(p)\operatorname{Var}_{\omega_p}(A_f(p,\lambda))\,dp .
 \end{split}\tag{QTS21}
\]
The null transverse point \(p=0\) can be discarded; the actual trace measure and its integrability are COT's established inputs. There is no change of Fourier density or extra \(2\pi\) factor. This is equality of the full trace Hilbert spaces, not an identification from a finite list of smooth observers. COT's strictness proof for nonnegative halfspace \(f\) and non-single-mass \(\rho\) gives \(0<d<1\). Equations QTS19–21 prove \(d_R\to d\) with no quantitative convergence hypothesis.

The hard-floor inequality QTS18 is why the following moving \(t_R\) is allowed. Using only fixed-\(t\) convergence to a continuum Laplace transform, without QTS18 and QTS19, would not justify the prescribed threshold.

## 5. Shrinking thresholds and the original law

The actual full-Gaussian deficit is strictly positive at each finite \(R\). Indeed the repeated-label fourth identity gives \(-U_4(x,x,x,x)=2\), and entrywise fourth-deficit nonnegativity gives
\[
 -\kappa_4(X_{w,R})
 =\sum_{x_1,\ldots,x_4}\prod_{j=1}^4w_R(x_j)
                [-U_4(x_1,x_2,x_3,x_4)]
 \ge2\sum_xw_R(x)^4>0 .
 \tag{QTS22}
\]
These sums converge absolutely since \(w_R\in\ell^1\) and the spin cumulants are bounded. Also \(V_{w,R}>0\). The assumed \(\delta_R\to0\) therefore permits the logarithm in QTS7 on a tail, without an unhandled actual zero-deficit branch.

For any \(\epsilon,t>0\), strict crossing implies
\[
 E_{\mathcal Q_R^{fg}}e^{-tZ_R}
 \le \mathcal Q_R^{fg}(0<Z_R\le\epsilon)+e^{-t\epsilon}.
 \tag{QTS23}
\]
Combine QTS6, QTS18 and QTS23. With \(N=N_R\), the floor in QTS7 gives \(7^{N_R}\delta_R^{1/68}\le\delta_R^{1/136}\). Choose \(t=\sqrt{N_R/\epsilon}\); then
\[
 \sqrt{\frac{1+t}{N_R}}
 \le N_R^{-1/2}+(N_R\epsilon)^{-1/4},\qquad
 t\epsilon=\sqrt{N_R\epsilon}.
 \tag{QTS24}
\]
This proves QTS8 for every positive \(\epsilon\). If \(\epsilon_R\to0\) and \(N_R\epsilon_R\to\infty\), every error there tends to zero. Together with \(d_R\to d\) it proves QTS9 and the particular QTS10. No Portmanteau assertion for a changing test set is used, and no convergence rate for \(d_R\) has been invented.

For transfer to the unchanged original Gaussian law, compute the actual ordered-mark density:
\[
 \frac{d\mathcal Q_R^{fg}}{d\mathcal Q_R^w}(a,b,\text{currents})
 =\frac{f_R(a)g_R(b)}{w_R(a)w_R(b)}
       \frac{V_{w,R}}{C_R}
 \le D<\infty .
 \tag{QTS25}
\]
The component kernel given the marks is identical. Source domination and the positive limits of \(V_{w,R}/S_R\) and \(C_R/S_R\) give this common bound; increase it to be at least one. The cross law is supported on \(E_R^{\rm cross}\), so
\[
 \mathcal Q_R^w(E_R^{\rm cross},\,0<Z_R\le\epsilon_R)
 \ge D^{-1}\mathcal Q_R^{fg}(0<Z_R\le\epsilon_R).
 \tag{QTS26}
\]
This is a one-way domination under actual complete-record laws, not a total-variation replacement or reweighting of the original source.

Use the already published RLS conclusion, in exactly COT25's convention: for every fixed \(0<\xi<1\) there are \(K_\xi,c_\xi>0\) such that on the same SQ tail,
\[
 \begin{gathered}
 \mathcal Q_R^w(\mathcal A_R^\xi)\ge1-\xi,\\
 \mathcal A_R^\xi=
 \left\{
 \#\left\{s\in\mathbb Z: |s|\le K_\xi R,\
       \sum_{u:(s,u)\in C}e^{-|u|^2/(2R^2)}
                          \ge c_\xi\Lambda_R\right\}
       \ge c_\xi R\right\}.
 \end{gathered}\tag{QTS27}
\]
This result concerns the very same full Gaussian endpoint law and complete component \(C\). Its original independent-layer proof and all-\(M\) risk budget belong to RLS; their thin-and-rich intersection belongs to COT. There is no fixed transverse localization in QTS27.

Subtracting \(\mathcal Q_R^w((\mathcal A_R^\xi)^c)\le\xi\) from QTS26, then using QTS9 with \(\xi=d/(2D)\), proves QTS11. When \(\epsilon_R<c_\xi\), the zero plane is not one of those rich sections. The result does not imply that a single-current component has those rich sections by reversing an inclusion.

## 6. Quantified inverse-occupation growth

For every fixed exponent \(p>0\), QTS9 implies, for any of its admitted threshold sequences,
\[
 \liminf_R \epsilon_R^p
          E_{\mathcal Q_R^{fg}}[Z_R^{-p}]\ge d .
 \tag{QTS28}
\]
Expectations may be infinite. The proof is the elementary bound
\(Z_R^{-p}\ge\epsilon_R^{-p}\) on \(0<Z_R\le\epsilon_R\); it involves no transport of unbounded moments through weak convergence.

For the original law define the measurable nonnegative variable \(H_{R,p}\) to equal \(Z_R^{-p}\) on \(E_R^{\rm cross}\cap\mathcal A_R^\xi\), and zero elsewhere. There is no \(0\cdot\infty\) convention: on \(E_R^{\rm cross}\) the component crosses the zero plane and \(Z_R>0\). Equation QTS11 gives
\[
 \liminf_R\epsilon_R^p E_{\mathcal Q_R^w}H_{R,p}
 \ge\frac{d}{2D}.
 \tag{QTS29}
\]
For QTS10 this is explicit growth at least at scale
\([N_R/(\log N_R)^2]^p\). This excludes a bounded inverse-occupation moment for these cross events under the hypothetical branch. COT already identified uniform inverse moments as a sufficient obstruction; the new conclusion supplies an explicit necessary divergence scale.

## 7. Deduplication, proof boundary and what remains

The quantitative addition is QTS6–11 and QTS28–29, obtained by composing the three credited inputs and the fixed-radius hard-floor argument. COT20–26 already prove the zero atom, positive probability of arbitrarily thin crossed sections, coexistence with many rich sections, and an unprescribed slow diagonal. Those results are not newly claimed here. NDT14 already supplies the constructive continuation modulus, and MPC4 already supplies the all-coefficient microscopic trace limit. The present choice \(N_R\asymp\log(1/\delta_R)\) creates no new SQ selection, source normalization, covariance kernel or current measure.

All current laws are completed at fixed \(R,t\) as in COT before the scale limit. The hard limit in QTS17 is also taken at fixed \(R\), and then used only as an inequality valid for every \(t\). The independently paid MPC limit identifies \(d_R\), so the subsequent moving time requires no exchange of hard observation and mesh limits. Positive self laws are used in the probability-Laplace lemma; only afterward are the unnormalized forms polarized.

The thresholds are explicit in \(\delta_R\), with a qualitative radius tail and a qualitative residual limit. In particular the note does not assert a computable lower probability at a prescribed numerical radius, or an estimate uniform over varying \(f,\kappa\), all real radii, or growing observer classes. The non-single-mass hypothesis is essential to the strictly positive lower bound. A single mass gives \(d=0\) and is not excluded.

No original-law upper bound contradicting QTS11 has been proved. The deterministic thin-connector examples and the distinction between a random-layer average and a fixed crossed section in COT remain valid. QTS28 is a conditional lower growth statement, not the missing upper estimate. The full critical model could not be declared non-Gaussian from this statement alone.

No positive native information or attachment quantile, uniform Binder-deficit floor, fixed pure-power normalization, unique full-real-mesh \(\mathcal S'\) law with all Schwartz mixed moments, or Möbius/OS package follows. The original non-Gaussian three-dimensional conformal-limit problem remains open. No simulation, mathematical checker, received helper program, numerical spectral computation or empirical critical fit was used to derive this proof.

## 8. Authorship and source-adoption boundary

Root is the author of this composition and previously supplied author-side scope checks for NDT. Root is therefore not an independent reviewer of NDT or of the present proof. MPC was authored by review_native_initial_cost and independently reviewed by retained_profile_continuation. COT's authors and root contributor are members of the separate Ising 3.3.2 unit; its sole complete independent reviewer is capacity_boundary_research. Those historical roles and completed reviews remain unchanged.

The present root work read the entire COT main and complete existing review, retained the already completed NDT main/review readings and freshly rechecked NDT14–17 with its review, and read the complete MPC main/review, including the Fourier and full-space identification used in QTS19–21. Exact fresh-versus-retained scopes are in the companion source ledger. The broader MPO, seeded-vacuum, FK and thermal-frontier files are not premises. No new complete audit of every COT/MPC spectral or current ancestor, or every original primary paper, is claimed.

At this author freeze the new 29-display proof is complete and has received root's author-side algebra, normalization and limit-order check. A complete independent nonauthor review of this new composition is still pending. Its subsequent preservation, any such review, canonical navigation and repository publication are separate acts; none is asserted to have already occurred by this frozen paragraph.
