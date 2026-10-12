# Initial crossed-pair tails and attachment-density transfer

Ising 3.3.4. ICT-v1 author candidate, 2026-10-12 UTC. New-proof contributors: /root and /root/explore_activation. The latter is the author of MWA and the separate nonauthor reviewer of AGO; neither role supplies an independent review of ICT. Root proposed the AD2 Hölder transfer and a crossed-pair tail/moment reduction. The present author checked the original law, strengthened the tail comparison below, supplied the finite-path calibration, and developed the selected-scale and certificate consequences. Complete separate noncontributor review of this whole candidate and its source ledger is pending. Original problem OPEN.

The initial mass already has superlinear moments on the exact positive-density scale families proved in SUI and extended in GRC. Those are adopted results, not a new moment theorem here. The new statements are an exact original-pair-prior small-value criterion for the remaining initial tail, and its transfer through AD2 to actual attachment densities without the numerical cap in the displayed bound. The allocation cost, original stop, scale selector and actual selected mass remain explicit.

## 1. The original double pair prior and its probability extension

Work in the fixed critical free zero-field nearest-neighbor Ising state on \(\mathbb Z^3\), with every real \(R\ge1\). Write
\[
 \begin{gathered}
 G_{uv}=E(\sigma_u\sigma_v),\qquad
 w_R(z)=e^{-|z|_2^2/(2R^2)},\qquad X_R=\sum_z w_R(z)\sigma_z,\\
 F_R(a)=\sum_b w_R(b)G_{ab},\qquad
 \lambda_R=F_R(0),\qquad V_R=EX_R^2=\sum_aw_R(a)F_R(a).
 \end{gathered}
 \tag{ICT1}
\]
The ordered generating and target pairs have the same original prior
\[
 \pi_R(a,b)=\frac{w_aw_bG_{ab}}{V_R},\qquad
 P_{U,R}=\pi_R\otimes\pi_R,\qquad U=(a,b,x,y).
 \tag{ICT2}
\]
Physical marks remain ordered and may coincide. Only current source sets are reduced by XOR. Put
\[
 A=G_{ab}G_{xy},\qquad B=G_{ax}G_{by},\qquad C=G_{ay}G_{bx},
 \qquad
 \xi=\frac{g_4(a,b,x,y)}{A},\quad U_1=\frac BA,\quad U_2=\frac CA.
 \tag{ICT3}
\]
Here \(g_4=E(\sigma_a\sigma_b\sigma_x\sigma_y)\), including all repetitions. All pair covariances are strictly positive by the finite positive-path bound. The GKS lower pairing bounds and the Lebowitz upper pairing bound give, with the same repeated-label convention,
\[
 \max\{1,U_1,U_2\}\le\xi\le1+U_1+U_2,\qquad
 E_{P_{U,R}}\xi=c_R=\frac{EX_R^4}{V_R^2}\in[1,3].
 \tag{ICT4}
\]
The law and these source identities are the original objects of LC, SL, SUI and GRC10–11.

Let \(P=P_R^{\mathrm{full}}\) be AD2/AGO's original completed probability: conditionally on the marks, draw the original independent integer currents with sources \((a\triangle b,\varnothing)\), retain the original target marks, NS rule, permitted stopping and ordinary completion. In particular
\[
 P(dU,d\omega)=P_{U,R}(dU)\,K_R^{\mathrm{orig}}(U,d\omega),
 \qquad K_R^{\mathrm{orig}}(U,\Omega)=1.
 \tag{ICT5}
\]
For every nonnegative function \(b(U)\), Tonelli gives \(E_Pb(U)=E_{P_{U,R}}b(U)\), including extended moments. This is a probability-kernel extension of the original marked law. It neither changes the current sources nor identifies \(P\) with the proper finite measure \(c_RQ\). The permutations used next apply only inside the four-mark sum; they will not be applied to an original completed-current kernel.

## 2. Exact crossed-pair involution

The transposition \(\tau(a,b,x,y)=(a,x,b,y)\) exchanges \(A\) and \(B\), fixes \(C\), and leaves \(g_4\) and \(w_aw_bw_xw_y\) unchanged. Its action on the three ratios is
\[
 (U_1,U_2,\xi)\circ\tau
   =(U_1^{-1},\,U_2/U_1,\,\xi/U_1).
 \tag{ICT6}
\]
For every nonnegative measurable function \(f\) of these three positive variables,
\[
 \boxed{\quad
 E_{P_{U,R}}\!\left[U_1f(U_1,U_2,\xi)\right]
 =
 E_{P_{U,R}}\!
 \left[f(U_1^{-1},U_2/U_1,\xi/U_1)\right].
 \quad}
 \tag{ICT7}
\]
Indeed the summand on the left has weight \(w_aw_bw_xw_yB/V_R^2\). Rename its four ordered summation indices by \(\tau\); that weight becomes the original \(w_aw_bw_xw_yA/V_R^2\), and the argument transforms by ICT6. All terms are nonnegative, so the identity precedes any integrability assertion. The index map is a bijection also on tuples with coincidences. No distinct-mark restriction or discarded diagonal is needed.

The transposition \(x\leftrightarrow y\) preserves \(P_{U,R}\) and exchanges \(U_1,U_2\). Consequently these two variables have the same law, and ICT7 gives
\[
 E U_1=E U_2=1,\qquad
 E[U_1\mathbf1_{\{U_1>t\}}]=P_{U,R}(U_1<t^{-1})\quad(t>0),
 \qquad E U_1^p=E U_1^{\,1-p}\quad(p\in\mathbb R).
 \tag{ICT8}
\]
The power identity is an equality of extended nonnegative sums. It is not an assertion of finite moments for arbitrary \(p\). All expectations without a further subscript in Sections 2–4 are under \(P_{U,R}\).

## 3. An exact initial-tail and denominator interface

Define
\[
 H_R(K)=E[\xi\mathbf1_{\{\xi>K\}}],\qquad
 \Psi_R(u)=P_{U,R}(U_1<u).
 \tag{ICT9}
\]
For every real scale \(R\ge1\) and every \(K\ge3\),
\[
 \boxed{\qquad
 \Psi_R(1/K)\le H_R(K)\le6\Psi_R(3/K).
 \qquad}
 \tag{ICT10}
\]
For the lower bound, \(\xi\ge U_1\) implies
\(H_R(K)\ge E[U_1\mathbf1_{\{U_1>K\}}]\), and ICT8 identifies the latter probability. For the upper bound let \(M=\max(1,U_1,U_2)\). On \(\{\xi>K\}\), \(M>K/3\ge1\), so one of \(U_1,U_2\) attains \(M\) above that threshold. Thus the following pointwise inequality holds on the whole mark space:
\[
 \xi\mathbf1_{\{\xi>K\}}
 \le3\left(U_1\mathbf1_{\{U_1>K/3\}}
            +U_2\mathbf1_{\{U_2>K/3\}}\right).
 \tag{ICT11}
\]
Integrate, use the identical crossed-ratio laws and ICT8. This proves ICT10, including the strict-event convention at \(K=3\).

For any family \(\mathcal S\subset[1,\infty)\), ICT10 gives the equivalence
\[
 \lim_{K\to\infty}\sup_{R\in\mathcal S}H_R(K)=0
 \quad\Longleftrightarrow\quad
 \lim_{u\downarrow0}\sup_{R\in\mathcal S}\Psi_R(u)=0 .
 \tag{ICT12}
\]
The right side asks that this original crossed ratio stay uniformly away from zero in probability. It is not a lower bound on every tuple. A quantitative bound \(\Psi_R(u)\le C u^\epsilon\) for \(0<u\le u_0\), uniformly in the specified family, gives
\(H_R(K)\le6C(3/K)^\epsilon\) for \(K\ge\max(3,3/u_0)\). Such a tail yields uniform moments of \(\xi\) of order \(1+\delta\) for each \(0<\delta<\epsilon\) by the usual nonnegative layer integral. No endpoint \(1+\epsilon\) moment follows merely from this tail estimate.

For \(p\ge1\), ICT4, the convex sum inequality and ICT8 also give
\[
 E U_1^p\le E\xi^p
 \le3^{p-1}\bigl(1+2E U_1^p\bigr)
 \le3^p E U_1^p.
 \tag{ICT13}
\]
The last inequality uses Jensen and \(EU_1=1\); it remains valid when the moment is infinite. Therefore for each fixed \(\epsilon>0\) and each specified scale family, a uniform \(L^{1+\epsilon}\) moment bound for the initial mass is equivalent to a uniform bound on the following exact original-source denominator sum:
\[
 \boxed{\begin{aligned}
 D_\epsilon(R)
 &:=E U_1^{-\epsilon}=E U_1^{1+\epsilon}\\
 &=\frac1{V_R^2}\sum_{a,b,x,y}
 w_aw_bw_xw_y\,
 \frac{G_{ab}^{\,1+\epsilon}G_{xy}^{\,1+\epsilon}}
      {(G_{ax}G_{by})^\epsilon},\\
 D_\epsilon(R)&\le E\xi^{1+\epsilon}
                    \le3^{1+\epsilon}D_\epsilon(R).
 \end{aligned}}
 \tag{ICT14}
\]
This equality identifies precisely which original two-point denominators require control. SUI16 and GRC21 already use the equivalent positive crossed-moment sum. The new content here is the two-sided small-value tail criterion and its negative-moment formulation; the old original-prior cancellation is credited to those sources. ICT14 itself does not bound \(D_\epsilon(R)\) uniformly over all real scales.

## 4. What positivity alone pays, and a finite Ising calibration

At each fixed finite \(R\), all finite positive powers of \(\xi\) are integrable. Indeed \(g_4\le1\) and
\(G_{uv}\ge t^{|u-v|_1}\), \(t=\tanh\beta_c\in(0,1)\), imply for \(p\ge1\)
\[
 E\xi^p\le\frac1{V_R^2}
 \left[
 \sum_{a,b}w_R(a)w_R(b)
 e^{(p-1)|\log t|\,|a-b|_1}
 \right]^2<\infty.
 \tag{ICT15}
\]
Every fixed linear endpoint exponent is absorbed by a Gaussian at that fixed scale. The absorption constants are allowed to grow with \(R\); this argument does not make them uniform. This bounded-scale step is already present in SUI/GRC and is not claimed anew.

The distinction between a finite-source identity and uniformity in a family can be realized within a finite ferromagnetic Ising model. Let the graph be a free path of \(n\) nearest-neighbor edges with fixed coupling \(\beta>0\); put mark weights one on the two endpoints \(\ell,r\) and zero elsewhere. Set \(v_n=(\tanh\beta)^n\). The exact free-tree description by one uniform root sign and independent edge signs of mean \(\tanh\beta\) gives \(G_{\ell r}=v_n\). With \(X=\sigma_\ell+\sigma_r\),
\[
 V_n=EX^2=2(1+v_n).
 \tag{ICT16}
\]
Use the same ordered original pair prior \(w_aw_bG_{ab}/V_n\), independently twice. Let \(E_n\) be the event that both ordered pairs have different endpoints. Each pair has total off-diagonal weight \(2v_n\), so
\[
 P(E_n)=\frac{4v_n^2}{V_n^2},\qquad
 \xi_n=v_n^{-2}\ \hbox{on }E_n,\qquad
 \xi_n=1\ \hbox{off }E_n .
 \tag{ICT17}
\]
To check the last statements directly, a diagonal pair contributes spin product one; an off-diagonal pair contributes \(\sigma_\ell\sigma_r\). With exactly one off-diagonal pair the numerator and denominator are both \(v_n\), and with two the four-spin numerator is one.
It follows for every \(p>1\) that
\[
 E\xi_n=\frac2{1+v_n}\le2,\qquad
 E\xi_n^p=
 1-\frac{4v_n^2}{V_n^2}
       +\frac4{V_n^2}v_n^{-2(p-1)}
       \longrightarrow\infty .
 \tag{ICT18}
\]
For each fixed \(K>1\), all sufficiently large \(n\) satisfy
\[
 E[\xi_n\mathbf1_{\{\xi_n>K\}}]=\frac4{V_n^2}\longrightarrow1.
 \tag{ICT19}
\]
Thus finite positive couplings, the original double pair normalization, all repeated-label GKS/Lebowitz bounds and even \(E\xi\le2\) do not by themselves imply uniform integrability over arbitrary finite systems. This is an analytic exact-path computation, with no enumeration or mathematical program.

The graph and the endpoint-supported weights in this calibration differ from the fixed infinite homogeneous critical lattice and its full Gaussian weights in ICT1. It is not a counterexample to uniform initial integrability for that original model. Nor does it prove formal independence from all of its stronger susceptibility, axial and selected-scale inputs. It identifies the failure of the generic finite-source/first-moment shortcut, not a failure of the original conjecture.

## 5. The already paid selected-scale initial moments

We adopt the fully reviewed SUI and GRC contracts on the original lattice. To specify exactly where the following density consequences are available, for fixed \(0<\eta<3/2\) let
\[
 \begin{gathered}
 \Xi(R)=\sum_z e^{-|z|_2^2/(4R^2)}G_{0z},\qquad
 s_j=\log_2\Xi(2^j),\\
 H_\eta=\{j\ge1:s_j-\eta j>
                     \max_{0\le i<j}(s_i-\eta i)\},\qquad
 E_\eta=\bigcup_{j\in H_\eta}[2^j,2^{j+1}).
 \end{gathered}
 \tag{ICT20}
\]
These are GRC3's exact strict records and half-open real intervals. GRC6–7 prove
\[
 \overline d_{\log}(E_\eta)\ge\frac{3/2-\eta}{3-\eta}>0,
 \qquad
 \underline d_{\log}(E_\eta)\ge\frac{4/3-\eta}{3-\eta}>0
       \quad(0<\eta<4/3)
 \tag{ICT21}
\]
with the logarithmic densities defined by
\(\limsup\) or \(\liminf\) of
\((\log T)^{-1}\int_1^T\mathbf1_{E_\eta}(R)\,dR/R\).
The smaller range in the second assertion is essential.

Most directly needed here, GRC11 gives, for every fixed
\[
 1<s<\frac3{3-\eta},\qquad
 C_{\eta,s}:=\sup_{R\in E_\eta}E_{P_{U,R}}\xi^s<\infty .
 \tag{ICT22}
\]
The same constant controls \(E_P\xi^s\) by ICT5. No current comparison or optional-stopping argument is needed for this mark-only lifting.

For provenance, SUI proved the original likelihood integration for \(0<\eta<1\). GRC extends the same selector to \(\eta<3/2\), using the already established all-real susceptibility growth and its limsup exponent, and pays the on-site covariance by the record comparison at radius one. Its original-lattice lower covariance estimate is
\(G(z)\ge c_\eta(\lambda_R/R^3)e^{-C_\eta'|z|_1/R}\) on the selected large scales. Together with its upper envelope and Gaussian summation, this pays precisely the negative powers in the original crossed sums. We use the completed reviewed theorem; we do not claim a new independent audit of all SD/ADC/critical-growth ancestors, and we do not impose this lower estimate after adaptive deletions.

Neither the selector nor its positive logarithmic density implies that it meets an arbitrary prescribed collapse sequence or another good-scale family \(\mathcal H\). We do not intersect independently chosen families, let \(\eta\) or \(s\) vary with \(R\), include the endpoint \(s=3/(3-\eta)\), or assert all-real initial uniform integrability.

## 6. AD2 transfer on the actual original completion

Retain the exact frozen AD2-v1 and AGO-v2 objects under \(P\):
\[
 \begin{gathered}
 h_k^+=\mathbf1_{\mathscr I_+}\mathbf1_{\{k<\nu\}}(L_k-L_{k+1})\ge0,\qquad
 \mathfrak a_k=m_k\omega_k/\varpi_k,\qquad
 0\le\mathfrak t_k\le1,\\
 \sum_kh_k^+\le Z_{0,R}
    :=\mathbf1_{\mathcal A}\min\{\xi,\Lambda\}\le\xi .
 \end{gathered}
 \tag{ICT23}
\]
Here \(\Lambda<\infty\) is an admitted original cap. All divided terms use their supported zero convention before division, and the proper stopped prefix excludes the answer at \(k=\nu\). Only supported actual heavy completions contribute. Neither the heavy mixture, the source factors, the unique factor \(m_k\), nor the restored physical hit score \(\mathfrak t_k\) is altered.

Let \(0\le F_k\le1\) be a function of the original pre-color complete marks, currents and completion. It can depend on unread original currents and future ordinary completion; it need not be predictable. It is measurable before the later physical coloring kernel. No probabilistic independence of \(F_k\) and those colors is assumed. Let \(f:\mathbb Z^3\to[0,\infty)\) be deterministic with \(F_k^2\le f(z_k)\). AD2 defines
\[
 \begin{gathered}
 j_F=\sum_{k<\nu}h_k^+\mathfrak a_k\mathfrak t_kF_k,\qquad
 \mathfrak m_F=E_Pj_F=\mathcal C(F)\le3,\\
 Y_f=\sum_{k<\nu}h_k^+\mathfrak a_k^2\mathfrak t_k f(z_k),\qquad
 \kappa_f=E_PY_f=\mathcal C(\mathfrak a f(z_k)).
 \end{gathered}
 \tag{ICT24}
\]
The equality for \(\kappa_f\) uses AGO/AD2's nonnegative truncation of the actual unbounded cost. We adopt their completed actual-heavy integration and proper \(c_RQ\) transfer only in the previously proved predictable-prefix cost estimate. We do not repeat that transfer for a future-completion event.

AD2.4, proved first on finite query horizons and then by monotone convergence, gives the pointwise input
\[
 j_F^2\le
 \left(\sum_{k<\nu}h_k^+\mathfrak t_k\right)Y_f
 \le Z_{0,R}Y_f\le\xi Y_f .
 \tag{ICT25}
\]
Assume \(\kappa_f<\infty\). If \(E_P\xi^s<\infty\) for some fixed \(s>1\), set
\[
 q_s=\frac{2s}{s+1},\qquad
 \alpha_s=1-\frac1{q_s}=\frac{s-1}{2s}.
 \tag{ICT26}
\]
Hölder applied to \(j_F^{q_s}\le\xi^{q_s/2}Y_f^{q_s/2}\), with exponents \(s+1\) and \((s+1)/s\), proves
\[
 E_Pj_F^{q_s}\le
       (E_P\xi^s)^{1/(s+1)}\kappa_f^{s/(s+1)},\qquad
 \boxed{\quad
 \|j_F\|_{L^{q_s}(P)}
       \le (E_P\xi^s)^{1/(2s)}\sqrt{\kappa_f}
       =\|\xi\|_{L^s(P)}^{1/2}\sqrt{\kappa_f}.
 \quad}
 \tag{ICT27}
\]
No independence of \(\xi\), the stopping time and \(Y_f\) is used. The displayed bound contains no \(\Lambda\); it applies to each admitted finite-cap construction for which its stated \(\kappa_f\) is controlled. It does not construct a \(\Lambda=\infty\) process, exchange a cap limit with the original stopping rule, or remove the spatial cost. AD2's separate \(L^2\) bound \(\|j_F\|_2^2\le\Lambda\kappa_f\) remains available; neither bound uniformly improves the other for all costs and caps.

For every \(B>0\), Cauchy–Schwarz on the same full \(P\), followed by ICT5, yields
\[
 \boxed{\quad
 E_P[j_F\mathbf1_{\{\xi>B\}}]
 \le \sqrt{\kappa_f H_R(B)}.
 \quad}
 \tag{ICT28}
\]
One may retain AGO's actual support \(\mathsf H_L=\{(K_a\cup K_b)\cap B_L\ne\varnothing\}\), where \(K_a,K_b\) are the original complete positive-support union components through the generating roots and \(B_L=Q_L(x)\cup Q_L(y)\) consists of the original integer target cubes. These are actual \(P\) components, including positive even counts. Then \(j_F^2\le \xi\mathbf1_{\mathsf H_L}Y_f\), so the right side can be reduced to
\(\sqrt{\kappa_f E_P[\xi\mathbf1_{\mathsf H_L}\mathbf1_{\{\xi>B\}}]}\).
The larger mark-only bound ICT28 requires no source-dependent hit estimate. For \(B\ge3\), ICT10 further gives
\[
 E_P[j_F\mathbf1_{\{\xi>B\}}]
       \le\sqrt{6\kappa_f\,\Psi_R(3/B)} .
 \tag{ICT29}
\]
For any pre-color event \(E\), ICT27 and Hölder also give
\[
 E_P[j_F\mathbf1_E]\le
       \|\xi\|_s^{1/2}\sqrt{\kappa_f}\,P(E)^{\alpha_s}.
 \tag{ICT30}
\]
In particular \(E=\mathsf H_L\) is allowed; the probability is the actual original \(P\) hit probability. No history or future event has been moved to \(Q\).

If \(\mathfrak m_F>0\), define the actual normalized selection density
\(\widehat j_F=j_F/\mathfrak m_F\). Then
\[
 \|\widehat j_F\|_{q_s}
   \le\frac{\|\xi\|_s^{1/2}\sqrt{\kappa_f}}{\mathfrak m_F}.
 \tag{ICT31}
\]
A uniform normalized conclusion therefore still needs the real positive selected mass. If that mass is zero, \(j_F=0\) almost surely and every selected integral is zero; a normalized law is not defined. If \(\kappa_f=0\), the same zero conclusion follows from ICT25. Appending MCE's physical probability kernel preserves these pre-color norms without a further density factor.

## 7. Concrete selected-scale costs and tails

Combine the adopted ICT22 with ICT27–29. On the *same* \(E_\eta\), for fixed \(1<s<3/(3-\eta)\),
\[
 \boxed{\begin{aligned}
 \|j_F\|_{q_s}&\le C_{\eta,s}^{1/(2s)}\sqrt{\kappa_f},\\
 E_P[j_F\mathbf1_{\{\xi>B\}}]
       &\le \sqrt{C_{\eta,s}\kappa_f}\,
                           B^{-(s-1)/2}\quad(B>0).
 \end{aligned}}
 \tag{ICT32}
\]
The second inequality uses
\(H_R(B)\le B^{1-s}E_P\xi^s\).
Equivalently each fixed \(1<q<6/(6-\eta)\) can be obtained by choosing \(s=q/(2-q)\) in this range. Endpoints and \(R\)-dependent exponent choices are excluded.

AGO15–16 and AD2.6 already pay the following actual allocation costs, with \(\Delta=6\):
\[
 \begin{array}{c|c}
 \text{allowed score envelope} & \kappa_f\ \text{is at most}\\ \hline
 F_k\le\sqrt{w_R(z_k)}
     &K_R=2\Delta c_R\lambda_R\le36\lambda_R\\
 F_k\le\mathbf1_{\{|z_k|_2\le rR\}},\quad r<\infty
     &e^{r^2/2}K_R\\
 F_k\le\mathbf1_{\{z_k\in D\}},\quad D\text{ finite and deterministic}
     &\dfrac{6\Delta}{V_R}\sum_{z\in D}F_R(z)^2 .
 \end{array}
 \tag{ICT33}
\]
For the ball row one takes the deterministic envelope \(f=e^{r^2/2}w_R\). The norm cost is consequently multiplied by \(e^{r^2/4}\). These are Gaussian or finite-region costs; there is no finite whole-space \(K(1)\) supplied by this table. The hit score retained in \(j_F\) distinguishes it from the raw CCL occupation after discarding that score.

A concrete fixed choice is \(\eta=5/4\), \(s=3/2<12/7\). Then GRC supplies lower logarithmic density at least \(1/21\) for this exact family, while
\[
 q_s=6/5,\qquad \alpha_s=1/6,\qquad
 \|j_F\|_{6/5}\le C\sqrt{\kappa_f},\qquad
 E_P[j_F\mathbf1_{\{\xi>B\}}]\le
                          C\sqrt{\kappa_f}\,B^{-1/4}.
 \tag{ICT34}
\]
Even here a Gaussian envelope can cost order \(\sqrt{\lambda_R}\). This is not an absolute uniform tail bound for \(j_F\) over scales with unbounded \(\kappa_f\). For example, using only \(\kappa_f\le C\lambda_R\) in ICT34, a sufficient high-threshold balance is
\(\lambda_R B_R^{-1/2}\to0\) along these scales; equivalently \(B_R/\lambda_R^2\to\infty\) suffices. No such cutoff is inserted into the original process, and this sufficient bound is not claimed necessary or optimal.

## 8. MCE certificate transfer with the retained cost

For the identical original completed probability, use MCE's full positive-support current components, including positive even edges and isolated sites. Let
\[
 W_K=\sum_{z\in K}w_R(z),\qquad
 C_N=\sum_{K\in\mathcal C(N)}W_K^2,\qquad
 X_N=C_N/V_R,\qquad d_R=E_PX_N,
 \tag{ICT35}
\]
and let \(Y_N=E[(M_w^1)^2\mid\text{pre-color complete data}]/V_R\) use MCE's appended physical kernel \(K_G(N)\). In particular no queried count is deleted from \(N=N_1+N_2\), and \(Y_N\) uses physical domain colors, not free component signs.

For \(0<d_R\le1\), set \(\mathscr L_R=\log(e/d_R)\) and \(q_s'=1/\alpha_s=2s/(s-1)\). MCE11,23 already prove
\[
 E_PX_N^p\le A_p d_R\mathscr L_R^{p-1},\qquad
 E_P(X_NY_N)^r\le D_r d_R\mathscr L_R^{2r-1},
 \tag{ICT36}
\]
at the required fixed \(p,r>1\), with
\[
 A_p=(4p)^{p-1}+3(4p)^pe^{-p},\qquad
 D_r=(32r)^{2r-1}+3\,4^{-r}(32r)^{2r}e^{-2r}.
\]
Apply Hölder with the actual pre-color density bound ICT27, using \(p=2q_s'\) and \(r=q_s'\):
\[
 \boxed{\begin{aligned}
 E_P[j_FX_N^2]
 &\le A_{2q_s'}^{1/q_s'}\,
       \|\xi\|_s^{1/2}\sqrt{\kappa_f}\,
       d_R^{\alpha_s}\mathscr L_R^{\,2-\alpha_s},\\
 E_P[j_FX_NY_N]
 &\le D_{q_s'}^{1/q_s'}\,
       \|\xi\|_s^{1/2}\sqrt{\kappa_f}\,
       d_R^{\alpha_s}\mathscr L_R^{\,2-\alpha_s}.
 \end{aligned}}
 \tag{ICT37}
\]
For example the first line is
\(\|j_F\|_{q_s}(E_PX_N^{2q_s'})^{1/q_s'}\); its logarithmic power is
\((2q_s'-1)/q_s'=2-\alpha_s\).
These are unnormalized selected integrals. Normalized selection divides each by the actual positive \(\mathfrak m_F\).

For any actually admissible pre-color pool with \(0\le v_\beta\le w_R\), its raw square certificate obeys the inherited pathwise domination
\[
 V_R^{-2}E_P\!\left[
 j_F\left(\sum_K W_Kv_\beta(K)\right)^2\right]
       \le E_P[j_FX_N^2].
 \tag{ICT38}
\]
Its use as an actual observation retains MCE's separate observation-measurability requirement; the inequality does not make a latent component observable. We use no additional ordinary comparison here. For \(d_R=0\), \(X_N=0\) almost surely and both integrals in ICT37 vanish. For \(d_R>1\), one may use MCE's global moment bounds with ICT27; the displayed small-\(d_R\) logarithmic formula is not asserted in that range.

On \(E_\eta\), ICT22 supplies a fixed bound for \(\|\xi\|_s\). A sufficient condition for both unnormalized integrals in ICT37 to vanish is therefore
\[
 \kappa_f\,d_R^{2\alpha_s}
                 [\log(e/d_R)]^{\,4-2\alpha_s}\longrightarrow0 .
 \tag{ICT39}
\]
If the separately identified reviewed MCE5/MPC first-moment rate \(d_R\le C R^{-1/3}\) is adopted, eventual monotonicity of the entire function
\(d^{\alpha_s}[\log(e/d)]^{2-\alpha_s}\) gives, for sufficiently large selected real scales,
\[
 E_P[j_FX_N^2]+E_P[j_FX_NY_N]
 \le \widetilde C_{\eta,s}\sqrt{\kappa_f}\,
        R^{-\alpha_s/3}(\log R)^{2-\alpha_s}.
 \tag{ICT40}
\]
Here \(\widetilde C_{\eta,s}\) is a finite fixed constant, distinct from the exact moment supremum in ICT22. A sufficient rate balance is
\(\kappa_f=o(R^{2\alpha_s/3}/(\log R)^{4-2\alpha_s})\).
At the fixed choice ICT34 this is
\(\kappa_f=o(R^{1/9}/(\log R)^{11/3})\).
The natural Gaussian bound in ICT33 does not prove this balance. Neither a new covariance power nor decay of the original selected remainder is inferred by deleting its growing cost.

## 9. Remaining original interfaces and source status

The original-model initial-tail question is now exactly ICT12; an original uniform \(L^{1+\epsilon}\) bound is exactly the boundedness of ICT14. This note proves neither over all real \(R\ge1\). Existing selected-scale integration pays them on \(E_\eta\), and ICT27–40 show how that already paid source input enters the actual completed attachment density. A hypothetical extension to all real scales would require a new estimate of these original crossed denominators, or another argument giving the equivalent small-value control, rather than a first-moment or proper-law substitution.

The new transfer retains the actual \(\kappa_f\), spatial envelope, supported \(h^+\), original \(k<\nu\), pre-color measurability and selection mass. It does not remove the deep-history source denominator, extend the cost to whole space, supply a native prediction surplus, or identify a physical remainder with the raw certificate. CMS's component-square direction places the physical selected moment above that raw square; reversing it is not justified by ICT37–38. No new stop, source re-pairing of currents, physical projection or repeated ordinary comparison has been inserted.

The comparison read of peer3310 batch 15, IF, SL, IGM and IGL did not supply a replacement double-pair moment theorem. The single-source-history, proper-pair and initial Gram laws in those files have different densities and source contracts. Only their explicitly identified matching statements are used; no unit receives priority by label or chronology. SUI/GRC's existing moment theorem and AD2/AGO's exact original-density cost are the substantive adopted inputs.

After formation of this draft, the later immutable peer333 MGC report was read in full at commit \(40fb5e264b34821eef1c6ff3fc630fa392466b93\). Its main and review were not read here and are not adopted premises. The report distinguishes a large-pool response-tail theorem requiring bounded density or a fixed \(q>2\) norm from the already available fixed-\(q>1\), \(V_R^2\)-normalized mixed-certificate cost. ICT's actual \(q_s<2\) norm is not asserted to pay that response tail or a positive pool response \(\mathcal J_R\). The generic Hölder/MCE cost is existing analysis; the new interface in this note is the paid norm for this particular actual attachment density. Reading a later report adds no review vote and no right to infer an unexamined theorem.

The original fixed-power, all-positive-real-mesh, mixed-Schwartz-moment, non-Gaussian, OS/clustering and full Möbius/SCT requirements remain OPEN. No mathematical software, simulation, enumeration, numerical experiment or formal checker was used. The accompanying complete source ledger records immutable source identities, actual full versus retained reads, authored contributions and the finite-scope calibration. An independent review of ICT is still required; ancestor reviews and the present author's earlier AGO review are not new votes on this result.
