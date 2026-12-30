# Total natural dose and a quantitative growing-plane experiment

Batch 93 adoption, 2026-10-08 UTC: frozen raw blob a853a0e0c53e8e4382ce82dbd6580640d34c5080; its original pending-review text below is historical. The [complete review](review-total-natural-dose-and-growing-plane-comparison.md) is frozen PASS with zero mandatory changes. New derivation by current_six_degree_continuation; root's prefreeze author-side scope checks are disclosed. The complete independent nonauthor review is by retained_profile_continuation. Exact source objects and reversible adoption are recorded in [the adoption audit](../input/total-dose-and-quotient-source-audit.md).

2026-10-08 UTC. Unit Ising 3.3.3. Authors: current_six_degree_continuation, with root's disclosed author-side scope checks. New manuscript NDT, version 1; independent nonauthor review is pending. The new derivation is by current_six_degree_continuation. Root's pre-freeze feedback checked the angular endpoint, small-strength split, integer cutoff and zero/large-defect branches; root is therefore not an independent reviewer of this manuscript. No FUV, RLS, VPR or other frozen object is modified.

The finite-union constant can be organized by total natural dose instead of the number of observation copies. For a probability mixture of parallel planes in a normal window of radius \(KR\), all row, moment and cutoff constants are uniform in the size of the family. The only remaining position cost in the fourth-defect transfer is \(e^{2(K+1)^2}\). A self-contained polynomial approximation argument then quantitatively continues a small Laplace discrepancy to larger strengths.

This gives a genuine, explicitly budgeted growing-plane consequence on any hypothesized same-SQ branch with \(\delta_R\to0\). At fixed per-plane strength, one may take order \(\sqrt{\log\log(1/\delta_R)}\) independently sampled physical planes. The actual original Gaussian source is recovered in mean square, while the original-current average of the total variation between complete original and genuinely deleted output records still tends to zero. Total dose grows; no bounded-cost reconstruction or hard-plane conclusion is claimed. The result does not arise merely by choosing a diagonal sequence in a fixed-family qualitative theorem.

## 1. Original law, probability mixtures, and total dose

Retain the original critical nearest-neighbor zero-field free state, the complete Gaussian \(w_R(x)=e^{-|x|^2/(2R^2)}\), \(X_R=\sum_xw_R(x)\sigma_x\), and
\[
 V_R=EX_R^2,\quad \lambda_R=\sum_xw_R(x)G(0,x),\quad
 \delta_R=-\kappa_4(X_R)/(2V_R^2)\in[0,1].
 \tag{NDT1}
\]
All scale-uniform estimates use exactly the existing SQ, with
\(V_R\asymp R^3\lambda_R\), \(cR^{3/2}\le\lambda_R\le CR^2\), \(G*w_R\le\lambda_R\). Set
\[
 \zeta_R(u)=e^{-|u|^2/(2R^2)},\quad W_2=\sum_u\zeta_R(u),\quad
 \Lambda_R=\|\sqrt{\zeta_R}G_P\sqrt{\zeta_R}\|\asymp\lambda_R/R,\quad
 a_0=\Lambda_R/W_2 .
 \tag{NDT2}
\]
The original \(\mathcal Q_R\) is the full marked pair-source-plus-vacuum law of [ID]: ordered marks \(a,b\) have weight \(w_aw_bG(a,b)/V_R\); conditional on them, take one current with boundary \(a\triangle b\) and an independent vacuum current, and retain their complete positive-union component \(C\). Physical repeats keep the root. Complete finite-current records converge in TV at fixed \(R\); the actual component is finite almost surely. No native odd set or response-weighted geometry is substituted.

Let \(\pi\) be any probability of finite support on integer heights \(|s|\le KR\), \(K\ge1\), with no bound on its support size. Define
\[
 z_\pi(s,u)=\pi_s\zeta_R(u),\quad q_\pi=z_\pi/\Lambda_R,\quad
 \nu_\pi=z_\pi/W_2,\quad m_\pi(C)=\sum_{x\in C}q_\pi(x).
 \tag{NDT3}
\]
Thus \(\nu_\pi\) is a probability on physical sites and \(\sum_xq_\pi=W_2/\Lambda_R\). It is the mixture of naturally normalized translated planes; the normal Gaussian factor in the restricted profile cancels in its own plane norm.

Observe \(Y_x(t)=\sqrt{tq_\pi(x)}\sigma_x+N_x\) on all positive-rate sites, using one original spin field. Let \(P_{0,t}^{\pi}\) be its full original output and \(P_{C,t}^{\pi}\) its output in the genuine free complement, with pure noise on deleted sites. The independent geometry is always \(\mathcal Q_R\). As in [VPR; RLS], write
\[
 \begin{split}
 H_\pi(t)&=\text{normalized best complete linear residual for }X_R,\\
 A_\pi(t)&=E\operatorname{Var}(X_R/\sqrt{V_R}\mid Y(t)),\quad
 L_\pi(t)=E_{\mathcal Q_R}e^{-tm_\pi},\\
 D_\pi(t)&=H_\pi(t)-A_\pi(t),\quad
 E_\pi(t)=E_{\mathcal Q_R}
 [e^{-tm_\pi}\chi^2(P_{C,t}^{\pi}\Vert P_{0,t}^{\pi})].
 \end{split}\tag{NDT4}
\]
The fixed-\(R\) exact identity is \(H_\pi-L_\pi=D_\pi+E_\pi\ge0\). Its full-record construction is specified in Section 3; it is not an assumed scale-uniform density estimate.

For a copied family with heights \(s_j\) and strengths \(\alpha_j\ge0\), let \(S=\sum_j\alpha_j\). If \(S>0\), take
\(\pi_s=S^{-1}\sum_{j:s_j=s}\alpha_j\).
The actual copied experiment has the same posterior and likelihood comparison as the aggregate rate \(Sq_\pi\). At each physical site rotate the independent Gaussian copies into their signal direction and pure-noise orthogonal directions. Duplicate planes use the same physical spins. If \(S=0\), all outputs are pure noise. This equivalence holds for every finite number of copies, however large, before any change of scale.

## 2. The small-total-dose estimate has no support-size constant

Put \(d_K=e^{2(K+1)^2}\delta_R\) and \(\bar d_K=\min(1,d_K)\). There are constants \(t_0>0,C<\infty\), depending only on the admitted SQ and Gaussian profile, such that for every probability \(\pi\) as above,
\[
 0\le H_\pi(t)-L_\pi(t)
 \le Ct^2\bar d_K^{1/68}\qquad(0\le t\le t_0).
 \tag{NDT5}
\]
The constants are independent of \(R,K,\pi\), its support size, and any copied representation. Here and below at \(\delta_R=0\) the right side is zero. The explicit exponential contains the entire \(K\)-dependence.

Here are the uniform ingredients. [QT3; NP5] give
\[
 G(x,y)\le Ca_0\mathcal K_R(x,y),\qquad
 \mathcal K_R=\max\{1,(R/(1+|x-y|_\infty))^{3/2}\}.
\]
For every probability mixture of translated planes, two-dimensional ball counting on each plane followed by averaging proves
\[
 (\nu_\pi\otimes\nu_\pi)(\mathcal K_R>L)\le CL^{-4/3},\quad L\ge1,\qquad
 \sup_x\sum_yq_\pi(y)G_H(x,y)\le C
 \tag{NDT6}
\]
for every genuine induced descendant \(H\). The row proof drops normal separation and sums transverse shells; one plane contributes at most \(C\lambda_R/R\) before division by \(\Lambda_R\). The probability weights sum to one. The diagonal atom and overlapping copies remain included.

Fix \(B\ge1\), independent of all parameters, later chosen for the signed resolvent. Set
\(a=w_R+BRz_\pi\).
The actual normalized spin variable \(U=X_a/\sqrt{V_R}=Z+B\sum_s\pi_sT_s\), where
\(Z=X_R/\sqrt{V_R}\) and \(T_s=R\sum_u\zeta_R(u)\sigma_{(s,u)}/\sqrt{V_R}\),
has bounded sixth norm independently of \(K,\pi\). [QT6, QT19, QT24] give
\[
 \|T_{s+h}-T_s\|_2\le C(|h|/R)^{1/4},\qquad \sup_s\|T_s\|_6\le C .
 \tag{NDT7}
\]
Average each \(T_s\) over the exact \(2h+1\) neighboring layers, \(0\le h\le R\), to obtain \(U_h\). The averaged normal weights at any site sum to at most \(1/(2h+1)\). Since \(|x_1|\le(K+1)R\) on the plane part, every positive coefficient of \(U_h\), relative to \(1/\sqrt{V_R}\), is at most
\[
 C_B e^{(K+1)^2/2}\frac{R}{h+1}\,w_R(x).
\]
Its sixth norm is uniformly bounded and
\(\|U-U_h\|_2\le C_B(h/R)^{1/4}\), with exactly zero difference at \(h=0\).

Entrywise positivity of the negative fourth kernel and Hölder \(2,6,6,6\), including the covariance products, therefore give
\[
 0\le-\kappa_4(U)
 \le C_B\{d_K[R/(h+1)]^4+(h/R)^{1/4}\}
 \le C_B\bar d_K^{1/17}.
 \tag{NDT8}
\]
When \(0<d_K<1\), use \(h=\lfloor R d_K^{4/17}\rfloor\). If it is zero, the replacement error is zero and \(d_KR^4\le d_K^{1/17}\). At \(d_K=0\), use \(h=0\) directly. When \(d_K\ge1\), the uniform sixth norm of \(U\) bounds its fourth cumulant by a constant, without a large-window penalty. This proves the last inequality in all branches.

The existing all-label finite fourth comparison [CLK16], precisely used in [VPR16], transfers NDT8 to every genuine finite descendant:
\[
 0\le D_{a,H}:=-\kappa_{4,H}(X_a)
 \le C_B V_R^2\bar d_K^{1/17}.
\]
It is only a zero-field fourth-order statement. As in VPR, let \(V_{a,H}=E_HX_a^2\), \(F_{a,H}=G_Ha\), and \(c_H=V_{a,H}/V_R\), and interpret \(c_HE_{\mathcal Q_{a,H}}\) as the undivided positive marked measure divided by \(V_R\); it is zero if its total mass is zero. Write \(\Delta_CG_H=G_H-G_{H\setminus C}\), with the genuine complement covariance zero-extended on removed sites. This loss is entrywise nonnegative, but need not be PSD. For \(b_C^H=\Delta_CG_H/a_0\), the exact [NW18; NP7] response and GKS give
\[
 c_HE b_C^H(i,z)\le
 \frac{F_{a,H}(i)F_{a,H}(z)}{V_Ra_0}\le C_B,\qquad
 c_H\int E b_C^H\,d\nu_\pi^{\otimes2}
 \le\frac{D_{a,H}}{2V_RR^2\Lambda_RW_2}
 \le C_B\bar d_K^{1/17}.
 \tag{NDT9}
\]
Indeed \(F_{a,H}\le C_B\lambda_R\) by NDT6, \(c_H\le C_B\), and \(a\ge Rz_\pi\). There is no lower bound on \(V_{a,H}\).

The conversion is now exactly
\(\Gamma_{\pi,H}=\sum_{i,z}q_\pi(i)q_\pi(z)\Delta_CG_H(i,z)^2
=\int (b_C^H)^2d\nu_\pi^{\otimes2}\);
no support-size factor occurs. The weak-\(4/3\) cutoff, using the pointwise mean for its high region, gives
\[
 \frac{V_{a,H}}{V_R}E\Gamma_{\pi,H}
 \le C_B\{L\bar d_K^{1/17}+L^{-1/3}\}
 \le C_B\bar d_K^{1/68}.
 \tag{NDT10}
\]
For \(0<\bar d_K\le1\), take \(L=\bar d_K^{-3/68}\). The zero branch follows by positivity and Tonelli. Rates restricted to a finite observer only reduce this square.

For clarity about the last step to NDT5, the existing finite [VPR19–25] algebra is the following. Delete at root \(z\) its complete component in two fresh vacuum currents in the genuine remaining domain. The resulting semigroup has
\(P_t^qV_f=V_fE_{\mathcal Q_{f,H}}e^{-t\sum_Cq}\).
For the actual linear residual \(\psi_t(G)\), its signed corrected source is
\[
 r_t=f-t\sqrt q(I+t\sqrt qG\sqrt q)^{-1}\sqrt qGf,\qquad f=w_R .
\]
NDT6 and a Neumann series give \(|r_t|\le w_R+BRz_\pi\) for a fixed \(t_0\) with \(t_0C\le1/2\); \(B\) is fixed after this choice using \(\lambda_R/\Lambda_R\le CR\). Completion of the quadratic after a deletion \(G'=G-\Delta\) gives the exact noncommuting correction
\(-t(\sqrt q\Delta r_t)^{\mathsf T}(I+t\sqrt qG'\sqrt q)^{-1}(\sqrt q\Delta r_t)\).
The inverse is a positive contraction although \(\Delta\) need not be PSD. The exact squared-loss identity is
\(E_z^{00}[(\Delta_zF_i^a)^2]=V_{a,H}E_{\mathcal Q_{a,H}}\Delta_CG(i,z)^2\), including \(i=z\).
Consequently the nonnegative semigroup remainder is bounded by NDT10. Positive-semigroup Duhamel gives
\[
 0\le \psi_t(G_{H_0})-P_t^{q_\pi}V_f(H_0)
 \le C V_Rt^2\bar d_K^{1/68}.
 \tag{NDT11}
\]
This derivation never applies \(I-T_z\) to a pointwise inequality and never resets a signed posterior to a free state.

## 3. Actual complete outputs and one-ray spectral probabilities

All current and output construction is at fixed \(R,\pi,t\), however large its finite support or total precision. Increase free outer boxes first for a finite observer, keeping the original source and normalization. [ID] passes the full ordered marked/current record in TV, not merely spin cylinders. For each fixed finite \(C\), the genuine complement spin marginals converge. The summable source passes \(X_R,V_R\). The actual finite-observer density-square integrand has the common integrable bound
\[
 \frac{p_{C,I}(y)^2}{p_{0,I}(y)}
 \le\varphi_I(y)\exp\{t\sum_Iq_i/2+2\sum_I\sqrt{tq_i}|y_i|\}.
\]
The bound follows from original zero-mean Jensen in the denominator and \(|\sigma_i|\le1\) in the numerator. Hence complete-record TV plus bounded/dominated convergence on the countable component space passes the exact finite current-output identity.

Increase the observer next. Its joint likelihood martingale on
\(\mathcal Q_R(dC)P_{0,t}^{\pi}(dY)\)
has second moments at most \(e^{t\sum q_\pi}<\infty\). This comes from
\[
 A_{\pi,I}(t)
 =E_{\mathcal Q_R}[e^{-t\sum_{C\cap I}q_\pi}
                  E_{P_{0,I}}(dP_{C,I}/dP_{0,I})^2]\le1 .
\]
It therefore converges in joint \(L^2\) to the actual complete alternative likelihood. Rate tails make survival factors converge uniformly in \(C\), while the target projections converge in \(L^2\). This proves NDT4's \(H-L=D+E\) on complete records and passes NDT11 to NDT5. This exponential is only a fixed-radius existence bound, not a quantitative scale estimate.

Use the positive bulk coordinates
\(K_b=\sqrt{w_R/\lambda_R}\,G\sqrt{w_R/\lambda_R}\),
\(u=\sqrt{\lambda_Rw_R}\), \(v=K_b^{1/2}u\).
Let \(B_s=K_b^{1/2}\operatorname{diag}(q_s/(w_R/\lambda_R))K_b^{1/2}\), with \(q_s\) the naturally normalized plane rate at height \(s\). At fixed \(R,K\), its multiplier is bounded, possibly growing with \(R,K\). The exact \(A^*A/AA^*\) identity gives \(B_s\succeq0\), \(\|B_s\|=1\), and \(\|v\|^2=V_R\). Thus
\[
 B_\pi=\sum_s\pi_sB_s,\quad 0\preceq B_\pi\preceq I,\quad
 H_\pi(t)=\frac{\langle v,(I+tB_\pi)^{-1}v\rangle}{V_R}
         =\int_{[0,1]}(1+t\ell)^{-1}\nu_\pi^{\rm sp}(d\ell).
 \tag{NDT12}
\]
This is only a one-ray spectral law. The last transform is the Laplace transform of the probability law of \(\ell E_0\), with \(E_0\) an independent mean-one exponential. A zero atom is allowed. The exact original first/two visits give
\[
 E_{\mathcal Q_R}m_\pi\le1,\qquad
 E_{\mathcal Q_R}(m_\pi^2+\Gamma_\pi)
       =2\langle v,B_\pi^2v\rangle/V_R\le2 .
 \tag{NDT13}
\]
All physical repeats and diagonal queries remain. These identities first pass at fixed \(R\) using summable rate tails, then supply the displayed uniform bounds. No commutation of different \(B_s\) is used.

## 4. A quantitative continuation lemma for two probability Laplace transforms

Here is a self-contained approximation estimate. Let \(F_1,F_2\) be Laplace transforms of arbitrary probabilities on \([0,\infty)\), and suppose
\[
 |F_1(t)-F_2(t)|\le\epsilon\quad(0\le t\le t_0),\qquad t_0>0.
\]
For every integer \(N\ge2\) and \(S\ge0\),
\[
 \sup_{0\le t\le S}|F_1(t)-F_2(t)|
 \le C_{t_0}\sqrt{(1+S)/N}+C7^N\epsilon .
 \tag{NDT14}
\]
Its right side may be replaced by its minimum with two. No moment or exponential-tail assumption is needed.

Only \(t\ge t_0\) requires approximation; \(0\le t\le t_0\) is already controlled by \(\epsilon\). Set \(h=t_0/N\), \(p=t/h\ge N\), and \(y=e^{-hx}\). Then \(e^{-tx}=y^p\). Under \(y=(1+\cos\vartheta)/2\), the even periodic function
\(f_p(\vartheta)=((1+\cos\vartheta)/2)^p\)
lies in \([0,1]\), and
\[
 |f'_p(\vartheta)|
 =p\,y^{p-1/2}\sqrt{1-y}\le\sqrt{p/2}.
 \tag{NDT15}
\]
Indeed its squared maximum occurs at \(y=(2p-1)/(2p)\) and is at most \(p/2\). We use \(p\ge N\ge2\). For \(p<1/2\), the periodic angular function is not Lipschitz at the endpoint, and no such assertion is made.

Let \(m=\lfloor N/2\rfloor+1\). On the circle use the nonnegative normalized kernel
\[
 J_m(\vartheta)=c_m
       \left(\frac{\sin(m\vartheta/2)}{\sin(\vartheta/2)}\right)^4,
 \qquad \frac1{2\pi}\int_{-\pi}^{\pi}J_m(\vartheta)d\vartheta=1.
 \tag{NDT16}
\]
It is an even trigonometric polynomial of degree \(2(m-1)\le N\). Its unnormalized integral is comparable to \(m^3\): use
\(|\sin(m\vartheta/2)/\sin(\vartheta/2)|
 \le C\min(m,|\vartheta|^{-1})\)
for the upper bound, and \(|\vartheta|\le c/m\) for the lower bound. The unnormalized first absolute angular moment is at most
\(C[m^4\int_0^{1/m}\vartheta d\vartheta+
\int_{1/m}^{\pi}\vartheta^{-3}d\vartheta]\le Cm^2\).
Consequently its normalized first angular moment is at most \(C/m\).

The convolution \(J_m*f_p\) is an even trigonometric polynomial, takes values in \([0,1]\), and differs from \(f_p\) uniformly by at most \(C\sqrt p/N\). Write it as an algebraic polynomial \(P_{N,p}(y)\) by replacing \(\cos(k\vartheta)\) with \(T_k(2y-1)\). Its degree is at most \(N\), and
\[
 \sup_{0\le y\le1}|P_{N,p}(y)-y^p|\le C\sqrt p/N,\qquad
 \sum_{k=0}^N|\,[y^k]P_{N,p}\,|\le C7^N .
 \tag{NDT17}
\]
For the coefficient bound, its cosine coefficients have magnitude at most two since the polynomial is bounded by one on the circle. The monomial coefficient norm of \(T_k(2y-1)\) is at most \(7^k\): start with \(1,2y-1\), whose norms are \(1,3\), and use the recurrence with bound \(a_{k+1}\le6a_k+a_{k-1}\). Summing proves the displayed estimate.

For a probability law of \(x\), the expectation of \(y^k=e^{-khx}\) is its Laplace transform at \(kh\in[0,t_0]\). Applying NDT17 to both probabilities therefore bounds their difference at \(t\ge t_0\) by
\(C\sqrt{t/(Nt_0)}+C7^N\epsilon\).
The original \(\epsilon\) bound handles the remaining interval. Enlarging the constant proves NDT14. This is a constructive continuation bound, not analytic uniqueness without a modulus.

## 5. Explicit total-dose and actual-TV bounds

Apply NDT14 to the actual mass law of \(m_\pi\) and the exponential-mixture law in NDT12, using NDT5. For every \(N\ge2\),
\[
 \sup_{0\le t\le S}(H_\pi(t)-L_\pi(t))
 \le C\sqrt{(1+S)/N}+C7^N\bar d_K^{1/68}.
 \tag{NDT18}
\]
All constants are independent of \(\pi\), its support size, and the copied record dimension. The same original current and target are retained.

If \(\delta_R=0\), NDT5 gives exact equality on an interval. Either probability-Laplace uniqueness, or NDT18 followed by \(N\to\infty\) at fixed \(S\), gives \(H_\pi=L_\pi\) for every finite strength. NDT4 then gives zero damped error; since \(m_\pi\le\sum q_\pi<\infty\) at fixed \(R\), the actual joint TV is zero as well. This is a formal zero-defect branch, not an assertion that such a radius exists.

If \(0<d_K<1\), set
\[
 D_K=\log(1/d_K),\qquad
 N_K=\left\lfloor\frac{D_K}{136\log7}\right\rfloor .
 \tag{NDT19}
\]
Use the next bounds only if \(N_K\ge2\). If \(d_K\ge1\) or this integer condition fails, retain the trivial bounds \(0\le H-L\le1\) and TV at most one; no logarithm of a nonpositive quantity is used. When \(N=N_K\ge2\),
\(7^Nd_K^{1/68}\le e^{-D_K/136}\le7^{-N}\), and hence
\[
 \sup_{0\le t\le S}(H_\pi(t)-L_\pi(t))
 \le C\sqrt{(1+S)/N}+C7^{-N}.
 \tag{NDT20}
\]
The bound is useful, for example, when \(S=o(N)\). The construction bound \(e^{t\sum q_\pi}\) has not entered it.

For actual output TV, the mass cutoff in the same original law gives for every \(A>0\)
\[
 \sup_{0\le t\le S}
 d_{\rm TV}(\mathcal Q_RP_{C,t}^{\pi},\mathcal Q_RP_{0,t}^{\pi})
 \le \tfrac12e^{SA/2}
   \sqrt{\sup_{t\le S}(H_\pi(t)-L_\pi(t))}+\frac2{A^2}.
 \tag{NDT21}
\]
The last term is NDT13. Choosing
\(A=\log N/[8(1+S)]>0\) and using NDT20 gives the fully explicit bound
\[
 \boxed{\quad
 \sup_{0\le t\le S}
 d_{\rm TV}(\mathcal Q_RP_{C,t}^{\pi},\mathcal Q_RP_{0,t}^{\pi})
 \le C(1+S)^{1/4}N^{-3/16}
       +CN^{1/16}7^{-N/2}
       +C\left(\frac{1+S}{\log N}\right)^2 .
 \quad}\tag{NDT22}
\]
For example \(S=o(\log N)\) makes every term vanish. The likelihood square remains survival-weighted; this TV conclusion does not assert undamped chi-square or relative-entropy convergence.

Thus the total-dose small region is \(S\le t_0\), independent of the number of copies. At larger strengths it is the proved polynomial approximation and the explicitly paid mass cutoff, rather than iteration with fresh zero-field priors, that control the same complete record.

## 6. A prescribed growing number of original random planes

Consider a branch of the original SQ with \(0<\delta_R\to0\). Fix the per-copy natural strength \(0<\alpha<\infty\), and define deterministic model-dependent schedules
\[
 L_R=\log(e^e/\delta_R),\qquad J_R=\log L_R,\qquad
 M_R=\lfloor\sqrt{J_R}\rfloor\ge1,\qquad K_R=\sqrt{J_R}.
 \tag{NDT23}
\]
The symbols \(L_R,J_R\) in this section are logarithmic schedules, not the Laplace function \(L_\pi\). Sample \(S_1,\ldots,S_{M_R}\) independently with the unchanged [RLS5] probabilities
\(p_R(s)=e^{-s^2/(2R^2)}/W_1\), \(W_1=\sum_ne^{-n^2/(2R^2)}\),
independent of the original spins, current geometry and all noises. Include their full ordered list as observed metadata. Use the original copied Gaussian record
\[
 Y_{j,u}=\sqrt{\alpha\zeta_R(u)/\Lambda_R}\,
                 \sigma_{(S_j,u)}+N_{j,u},
 \qquad j\le M_R,\ u\in\mathbb Z^2.
\]
This is a single spin field, also when planes repeat. The alternative uses one genuine complement spin field and zero signal at deleted coordinates.

The original probability that the list leaves the window is
\[
 \Pr(\max_j|S_j|>K_RR)
 \le CM_R e^{-cK_R^2}
 \le C\sqrt{J_R}\,L_R^{-c}\longrightarrow0 .
 \tag{NDT24}
\]
On the complementary event the aggregate mixture is
\(\pi_s=M_R^{-1}\#\{j:S_j=s\}\), and its total natural strength is \(S=\alpha M_R\).
For this growing \(K_R\),
\[
 D_{K_R}=\log(1/\delta_R)-2(K_R+1)^2
 =L_R-e-2J_R-4\sqrt{J_R}-2 .
\]
It tends to infinity and is asymptotic to \(L_R\). Thus \(N=N_{K_R}\asymp L_R\) and eventually \(N\ge2\). Uniformly over every good location list,
\[
 \begin{split}
 H_\pi(\alpha M_R)-L_\pi(\alpha M_R)
 &\le C_\alpha J_R^{1/4}L_R^{-1/2}+C7^{-cL_R},\\
 d_{\rm TV}(\mathcal Q_RP_C^\pi,\mathcal Q_RP_0^\pi)
 &\le C_\alpha J_R^{1/8}L_R^{-3/16}
        +C_\alpha J_R^{-1}+C L_R^{1/16}7^{-cL_R}.
 \end{split}\tag{NDT25}
\]
Constants in the exponential terms may be adjusted. The same bounds plus the failure probability NDT24 hold after averaging over all actual lists. Equal location and current marginals make that average precisely the TV of the complete joint geometry/location/output laws. The same survival and nonlinear-minus-linear discrepancies are averaged without replacing the location law.

The exact RLS estimator of the original full source has
\[
 \frac{E|\widehat X_{M_R}-X_R|^2}{V_R}
 =\frac{W_1^2K_0-V_R}{M_RV_R}
  +\frac{W_1^2\Lambda_RW_2}{\alpha M_RV_R}
 \le\frac{D_*(1+\alpha^{-1})}{M_R}
 \le C_\alpha J_R^{-1/2}\longrightarrow0 .
 \tag{NDT26}
\]
Here \(K_0=E(\sum_u\zeta_R(u)\sigma_{(0,u)})^2\) and \(D_*\) is the existing SQ constant from RLS. Thus the actual posterior MSE tends to zero in this very experiment, while NDT25 shows its original-current joint output comparison tends to zero. The RLS Gaussian estimator is already linear conditional on the observed location list, so its existing risk bound also pays the averaged best linear residual. The new addition here is the simultaneous quantitative actual-output comparison and vanishing nonlinear-minus-linear excess. Random metadata allows coefficients depending on the locations; it is not ignored in this linear-prediction assertion.

This conclusion is quantitative in the displayed schedules, not an unspecified diagonal choice. The per-plane strength remains \(\alpha\), the total natural dose \(\alpha M_R\) diverges, and the total physical precision mass is \(\alpha M_RW_2/\Lambda_R\). No bounded-total-dose claim is made. The number of distinct planes can be less than \(M_R\); the formulas count observation copies and already pay repetitions. No claim that this is a full microscopic grid, an all-spins recovery, or a hard separating-plane experiment is made.

## 7. Order, credit, and open boundaries

At each fixed \(R\), every displayed schedule first defines a finite integer number of channels and a finite total rate. One completes free outer-volume passage, the full Gaussian source/current construction, and the complete countable observation on that radius. Only then does \(R\) vary along the same SQ branch. NDT6–22 have constants uniform in support size and explicitly controlled in \(K\); this is what permits insertion of NDT23. Fixed-family qualitative convergence by itself would not permit it.

The normalized-mixture method is a new extension of the FUV/VPR proof architecture; the exact finite-current algebra remains [DS; NW] through the fully read [VPR] and its complete review. The full fourth comparison remains [CLK16], and the actual infinite marked law remains [ID]. [QT] supplies all-space and translated-layer bounds; [NP] supplies the cutoff mechanism and zero-field response. [PC] supplies the original natural Gaussian plane calibration. [RLS] already proves exact reconstruction for every finite number of independent physical layers; NDT26 uses it rather than claiming a new estimator theorem.

FUV was genuinely frozen before this draft. Its four objects remain unchanged and its independent review is separate. The present proof does not require a PASS for FUV: Sections 2–3 reconstruct the normalized uniform estimates and exact adopted VPR interfaces directly. Neither draft is supplied as a repair premise to the other's review.

The polynomial continuation lemma is proved here by a normalized nonnegative trigonometric kernel; no external approximation theorem or unstated rate is adopted. Only \(t\ge t_0\), hence \(p\ge N\), uses its angular Lipschitz bound. Root independently flagged the same necessary endpoint split before freeze and checked the integer/large-\(d_K\)/zero branches and the location-tail schedule. That feedback is author-side and makes root ineligible as this manuscript's independent reviewer. Current_six_degree_continuation supplied the mixture normalization, all uniform constants, kernel construction, actual-TV optimization, growing schedules and manuscript. Historical joint authorship of VPR and authorship of ID/IHR/CT/RLS are retained without adding review votes.

No arbitrary high-cumulant sign theorem, exponential plane-deletion moment, posterior free-state reset, simultaneous noncommuting spectral law, numerical search or external paper audit is used. Source-reading ranges retained from the immediately preceding FUV round are distinguished from fresh new text and exact rebinding. Root's unrelated peer and concurrent-unit notifications are not premises.

The result is conditional on the original hypothetical deficit-zero branch; it does not establish that branch or contradict it. It does not supply a positive native or Binder amplitude, late-response height integrability, physical thermal lower bound, hard-plane recovery, all-mesh uniqueness, a fixed scaling power, or conformal invariance. The original problem remains open.

[VPR]: https://github.com/TheorySwampland/ising-model/blob/84be39b1ff138f463055724155c0ae7b0e2f6a8a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/natural-plane-deletion-resolvent-and-actual-output.md
[QT]: https://github.com/TheorySwampland/ising-model/blob/49750f735354bbf8060266fbb64bbda159d47dee/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/sq-plane-trace-and-profile-height.md
[NP]: https://github.com/TheorySwampland/ising-model/blob/210aca4c025ef5a8908ce30d9deaacdd4933eeaa/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/natural-plane-deletion-moments-batch17.md
[PC]: https://github.com/TheorySwampland/ising-model/blob/49750f735354bbf8060266fbb64bbda159d47dee/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/plane-channel-trace-recovery-batch15.md
[ID]: https://github.com/TheorySwampland/ising-model/blob/4a6e7dfd0cdcba20d8a7716adf48150a04f3817a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/summable-critical-current-deletion.md
[RLS]: https://github.com/TheorySwampland/ising-model/blob/d9e22797bd21cd536d18bb0bf04b99bca742ecf4/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/random-natural-plane-recovery-and-section-mass.md
[DS]: https://github.com/TheorySwampland/ising-model/blob/dc2f081faeb40e8d6db2e76f7d93ebbe9a9bde34/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/deletion-semigroup-marked-laplace.md
[NW]: https://github.com/TheorySwampland/ising-model/blob/e43a0527ec79695d74c5f27062c1b2ae5797b290/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/native-witness-response.md
[CLK]: https://github.com/TheorySwampland/ising-model/blob/29b0c25b8764898bb24a2923ecec48dee1841edc/research/critical-3d-ising-conformal-limit-defect/work/signed-energy-product.md
