# Fractional attachment-density moments and growing response gates

Ising 3.3.4. DGT-v1, sole new author /root, 2026-10-12 UTC. This candidate combines the exact reviewed RADM density estimate with the previously reviewed OPRM and RGT contracts. Root previously coauthored OPRM and RGT and authored PRT; those roles remain attached to their earlier objects. This candidate has no independent vote at formation.

The new conclusion is an explicit Gaussian attachment response-tail bound on the same record family, including a paid parameter choice on \(E_1\). It also retains the growing-gate observation cost. It supplies no positive response premise, no unscaled density uniform integrability, and no native surplus. The original non-Gaussian conformal-limit problem remains **OPEN**.

## 1. One original probability, one completed experiment

For each real \(R\ge1\), retain the prescribed critical free zero-field nearest-neighbor \(\mathbb Z^3\) Ising state and
\[
 w_R(z)=e^{-|z|^2/(2R^2)},\quad
 \lambda_R=\sum_z w_R(z)G_{0z},\quad
 V_R=\sum_{a,b}w_R(a)w_R(b)G_{ab}>0,\quad
 p=\tanh^2\beta_c>0,\quad \Delta=6.
 \tag{DGT1}
\]
Here \(\Delta\) is the lattice degree, not the spin scaling dimension. The original probability \(\mathbf P_R\) samples an ordered generating pair \((a,b)\) and an independent ordered target pair \((x,y)\), both from \(\pi_R(u,v)=w_R(u)w_R(v)G_{uv}/V_R\), and then currents with boundaries \((a\triangle b,\varnothing)\). A target pair is not a second pair of current sources. Repeated physical marks, all positive even counts, and the original normalizers remain.

Use precisely the original nominal NS query rule, proper stop and actual ordinary completion from the adopted AGO/AD2/RADM and PPD/RGT contracts. At each admitted finite cap \(\Lambda\), let
\[
 Z_0=1_A\min(\xi,\Lambda),\qquad
 j_F=\sum_{k<\nu}h_k^+a_k\mathfrak t_k F_k,\qquad
 a_k=m_k\omega_k/\varpi_k,\qquad 0\le F_k\le1 .
 \tag{DGT2}
\]
The score is measurable before the subsequently appended physical colors and observation noise; it may depend on the original completed current. The actual post-heavy test \(\mathfrak t_k\), original second-current mixture and one allocation factor in the density are retained. Zero-source, zero-normalizer and excluded branches use the source contracts' zero conventions. The original cap bound is a loss bound \(\sum h_k^+\le Z_0\); the separate alive bound is \(L_k\le1_A\xi\), not \(L_k\le Z_0\).

Let \(K_\cup=K_a\cup K_b\) be the union of the complete original positive-current roots, counted once when equal, and let
\[
 Z_\cup=W_{K_\cup}(w_R)/\lambda_R,\qquad
 E=A\cup V(F_{\rm query}),\qquad Z=W_E/\lambda_R .
 \tag{DGT3}
\]
The letter \(F_{\rm query}\) denotes the queried edge set and is distinct from the score \(F_k\). The possible pool \(E\) includes isolated observed vertices. Its padding is averaged only under the original parity field \(\mathscr H_{\rm par}\); the density \(j_F\) is not inserted into that conditional law. The complete root \(K_a\) used by RGT is contained in \(K_\cup\). No equality of the two generating roots is needed in the density estimate.

Append the unchanged full-graph physical kernel: fair colors on complete raw positive-current components, the original coins \(1-e^{-2\beta_c}\) on equal-color edges, fair first-spin signs on augmented components, and second spin equal to raw color times first spin. In the notation of RGT12,
\[
 Y=\frac{E_N(M_w^1)^2}{V_R},\qquad
 D=\frac{E_N[M_w^1M_w^2M_{w1_E}^1M_{w1_E}^2]}
          {\lambda_R V_R W_E},\qquad
 0\le D\le ZY,\qquad E_{\mathbf P_R}e^{Y/8}\le3 .
 \tag{DGT4}
\]
Set \(D=0\) at \(W_E=0\). These are the actual completed response and variance, not their freshly sampled deleted-graph counterparts. All expectations below use \(\mathbf P_R\) and its unchanged physical extension.

## 2. Simultaneously paid source parameters

Define exactly the OPRM/GRC records
\[
 \Xi(R)=\sum_z e^{-|z|^2/(4R^2)}G_{0z},\quad
 s_j=\log_2\Xi(2^j),\quad
 {\cal I}_\eta=\{j\ge1:s_j-\eta j>\max_{0\le i<j}(s_i-\eta i)\},
 \quad E_\eta=\bigcup_{j\in{\cal I}_\eta}[2^j,2^{j+1}).
 \tag{DGT5}
\]
The width in \(\Xi\) is not the width in \(\lambda_R\); no equality between them is used. Fix \(0<\eta<3/2\), and put
\[
 S_\eta=\frac3{3-\eta},\qquad
 P_\eta=2+\frac{2\eta}{3-2\eta}.
\]
The reviewed original-\(\mathbf P_R\) contracts give, for every fixed strict choice,
\[
 1<s<S_\eta,\quad 1\le r_d,r_g<P_\eta,\quad
 C_{\xi,s}:=\sup_{R\in E_\eta}E\xi_R^s<\infty,\quad
 C_{\cup,r}:=\sup_{R\in E_\eta}EZ_\cup^r<\infty
 \quad(r=r_d,r_g).
 \tag{DGT6}
\]
These are unconditional moments under the same original marked law. They do not assert uniform moments under arbitrary rare histories or under a different source law. Constants are allowed to depend on the fixed exponents.

Choose once and for all
\[
 1<q<2,\qquad q'=\frac q{q-1},\qquad
 \alpha=1-\frac1q,\qquad
 \frac q s+\frac{q-1}{r_d}\le1,\qquad r_g>q',
 \quad F_k\le w_R(z_k)^\alpha .
 \tag{DGT7}
\]
The two root exponents may be equal but serve different purposes: \(r_d\) pays the joint density moment; \(r_g\) pays the pool-response tail. All these requirements must hold on this very same \(E_\eta\). Scores bounded by \(\sqrt{w_R(z_k)}\) are included because \(\alpha<1/2\).

**Density input.** RADM, RAD12 and RAD18–21, followed by Hölder on the same original probability, give
\[
 \begin{split}
 E j_F^q
 &\le \Delta^{q-1}\lambda_R^{q-1}E[\xi_R^qZ_\cup^{q-1}]\\
 &\le \Delta^{q-1}\lambda_R^{q-1}
             C_{\xi,s}^{q/s}C_{\cup,r_d}^{(q-1)/r_d},\\
 B_q(R):=\|j_F\|_q
 &\le C_{\rm den}\lambda_R^\alpha,\qquad
 C_{\rm den}:=\Delta^\alpha C_{\xi,s}^{1/s}C_{\cup,r_d}^{\alpha/r_d},
 \qquad 0\le m_R:=Ej_F\le3 .
 \end{split}
 \tag{DGT8}
\]
If the Hölder reciprocals have slack, the missing factor is the constant one. This is not a product-of-means assertion. RADM first performs the legal actual-hit coarse projection and only then uses the same-sample root clock. We adopt that proved order, rather than conditioning its global root bound on a current history. The constant is uniform for every already admitted finite cap; this does not construct an infinite-cap process.

**Pool input.** RGT4–5 applies to the original unselected parity field and \(K_a\subseteq K_\cup\), hence
\[
 E Z^{r_g}\le K_g:=p^{-r_g}C_{\cup,r_g}.
 \tag{DGT9}
\]
There is no samplewise \(W_E\le p^{-1}W_{K_\cup}\) inference and no selected-measure padding step.

## 3. Fractional-density response tail

Put
\[
 \tau=\left(\frac1{q'}-\frac1{r_g}\right)^{-1},\qquad
 \gamma=\frac{r_g}{q'}-1>0,\qquad
 {\cal J}_R=E[j_FD],\quad {\cal J}_{R,L}=E[j_FD1_{\{Z\le L\}}].
 \tag{DGT10}
\]
For every \(R\in E_\eta\), every admitted finite cap and every \(L\ge1\), the response is finite and
\[
 \begin{split}
 0\le{\cal J}_R-{\cal J}_{R,L}
 &\le 8C_{\rm den}\lambda_R^\alpha(\tau+r_g)\log(eL)
  \left[K_g^{1/q'}L^{-\gamma}
       +K_g^{1/r_g}3^{1/\tau}(eL)^{-(1+\gamma)}\right]\\
 &\le C_{\rm DGT}\lambda_R^\alpha\log(eL)L^{-\gamma},\\
 C_{\rm DGT}
 &=8C_{\rm den}(\tau+r_g)
       \left[K_g^{1/q'}+K_g^{1/r_g}3^{1/\tau}\right].
 \end{split}
 \tag{DGT11}
\]

**Proof.** DGT8 pays the actual density norm, DGT9 pays the actual unselected pool moment, and DGT4 pays the physical exponential moment. These are exactly RGT6–14's three inputs on one probability. More explicitly, split at \(T=8(\tau+r_g)\log(eL)\). On \(Y\le T\), Hölder \(q,q'\) and \(Z^{q'}1_{\{Z>L\}}\le L^{q'-r_g}Z^{r_g}\) give \(B_qTK_g^{1/q'}L^{-\gamma}\). On \(Y>T\), use Hölder \(q,r_g,\tau\), discard the \(Z\) gate, and use
\[
 E[Y^\tau1_{\{Y>T\}}]\le3T^\tau e^{-T/8},
 \quad T\ge8\tau ,
\]
which follows by maximizing \(y^\tau e^{-y/8}\) on \(y>T\). The contribution is at most \(B_qK_g^{1/r_g}3^{1/\tau}T(eL)^{-(1+\gamma)}\). Substitute DGT8 and add. The same Hölder exponents without gates show \(E[j_F ZY]\le B_qK_g^{1/r_g}(8\tau/e)3^{1/\tau}<\infty\), so the subtraction in DGT11 is literal. The cases of zero norm or zero moment give zero response. No independence between the density and the pool is assumed. \(\square\)

This is a direct quantitative synthesis of reviewed inputs, not a new proof of OPRM's high root moments or RGT's tail mechanism. Its \(\lambda_R^\alpha\) is an actual cost. It is not a uniform bound on the unscaled density norm or on a fixed response gate.

## 4. Two explicit record-family choices

### 4.1 The \(E_{5/4}\) choice

Take
\[
 \eta=\frac54,\quad s=\frac53,\quad r_d=r_g=6,\quad
 q=\frac32,\quad q'=3,\quad \alpha=\frac13,\quad
 \gamma=1,\quad \tau=6 .
 \tag{DGT12}
\]
Here \(S_\eta=12/7\), \(P_\eta=7\), and \(q/s+(q-1)/r_d=9/10+1/12=59/60<1\). The strict sixth root moment is paid in OPRM by fixed odd order \(n=27\): its integrated-square tail exponent \(125/31\) exceeds \(6-2=4\). Consequently, for all \(F_k\le w_R(z_k)^{1/3}\),
\[
 \|j_F\|_{3/2}\le
  \Delta^{1/3}C_{\xi,5/3}^{3/5}C_{\cup,6}^{1/18}\lambda_R^{1/3},
 \qquad
 {\cal J}_R-{\cal J}_{R,L}
 \le C_{5/4}\lambda_R^{1/3}\frac{\log(eL)}{L}.
 \tag{DGT13}
\]
The same exact \(E_{5/4}\) has lower logarithmic density at least \(1/21\), by the adopted GRC/OPRM source contract.

### 4.2 A paid choice already on \(E_1\)

Take
\[
 \eta=1,\quad s=\frac{149}{100},\quad
 r_d=r_g=\frac{39}{10},\quad q=\frac{27}{20},\quad
 q'=\frac{27}{7},\quad \alpha=\frac7{27},\quad
 \gamma=\frac1{90},\quad \tau=351 .
 \tag{DGT14}
\]
All endpoints are strict: \(s<3/2=S_1\), \(r_d=r_g<4=P_1\), and
\[
 \frac q s+\frac{q-1}{r_d}
 =\frac{135}{149}+\frac7{78}
 =\frac{11573}{11622}<1,\qquad
 \frac{r_g}{q'}-1=\frac{273}{270}-1=\frac1{90},
 \qquad \frac1{q'}-\frac1{r_g}=\frac1{351}.
\]
For the \(39/10\) root moment, one fixed odd OPRM order \(n=61\) suffices: at \(\eta=1\) its square-tail exponent is \(2(n-2)/(n+1)=59/31\), and \(59/31-19/10=1/310>0\). This is a strict finite-order application, not an endpoint assertion or a limit in moment order. Thus, on this same \(E_1\),
\[
 {\cal J}_R-{\cal J}_{R,L}
 \le C_1\lambda_R^{7/27}\log(eL)L^{-1/90},
 \qquad F_k\le w_R(z_k)^{7/27}.
 \tag{DGT15}
\]
The adopted record theorem gives lower logarithmic density at least \(1/6\) and upper logarithmic density at least \(1/4\) for \(E_1\).

For clarity, if \(\eta_1<\eta_2\), every strict record for \(\eta_2\) is a strict record for \(\eta_1\): for every \(i<j\), \(s_j-s_i>\eta_2(j-i)>\eta_1(j-i)\). Therefore \(E_{\eta_2}\subseteq E_{\eta_1}\). In particular \(E_{5/4}\subseteq E_1\); strict inclusion is not asserted for the actual sequence. This is an enlargement of the available guaranteed record-family interface, not a theorem about intersection with an independently chosen deficit-collapse family.

The old ICT/PRT input at \(\eta=1\) would require \(s<3/2\), hence \(q'_{\rm ICT}=2s/(s-1)>6\), while the available strict root range is \(r_g<4\). It cannot meet RGT's \(r_g>q'\) requirement through those particular old inputs. DGT14 pays it with the different, reviewed RADM density transfer. This is a comparison of specified proofs only; it is not an impossibility theorem for all other methods or a priority claim over unexamined units.

## 5. Growing gates and the complete observation cost

If an actual positive response lower bound \(a_R\le{\cal J}_R\) is separately supplied on this same family, a choice \(L_R\ge1\) with
\[
 \frac{\lambda_R^\alpha\log(eL_R)}{a_RL_R^\gamma}\longrightarrow0
 \tag{DGT16}
\]
gives \({\cal J}_{R,L_R}\ge a_R/2\) eventually. It is also useful to state an unconditional absolute-tail choice, without assuming a growth law for \(\lambda_R\). For any fixed \(\varepsilon>0\), put
\[
 A_R=1+R+\lambda_R,\qquad L_R=2A_R^{\alpha/\gamma+\varepsilon}.
 \tag{DGT17}
\]
Since \(\lambda_R\le A_R\) and \(A_R\ge R\), DGT11 is at most a fixed constant times
\((1+\log A_R)A_R^{-\varepsilon\gamma}\), which tends to zero. The choices in DGT12 and DGT14 have \(\alpha/\gamma=1/3\) and \(70/3\), respectively. The latter gate is especially expensive. The gate is a Gaussian pool-mass gate; it is not a radius bound or a root-diameter localization. A fixed positive \(a_0\), if independently proved, would turn this absolute tail into relative retention; no such \(a_0\) is proved here.

For completeness retain the actual RGT17–22 observation interface. Let the original intensity be \(0<\alpha_R^{\rm ch}\le\alpha_0<\infty\), and set \(H_q=(8q'/e)3^{1/q'}\), \(\overline B_R=C_{\rm den}\lambda_R^\alpha\). In the actual completed experiment form
\[
 S_i=\sum_{z\in E}\sqrt{w_z/W_E}
 \left(\sqrt{\alpha_R^{\rm ch}w_z/\lambda_R}\,\sigma_z^i+\zeta_z^i\right),
 \qquad
 F_{\theta,L}^{\rm obs}=\tfrac12\bigl(1+1_{\{Z\le L\}}\sin(\theta S_1)\sin(\theta S_2)\bigr).
 \tag{DGT18}
\]
On a nonzero pool the coefficient vector has norm one; \(\zeta^i\) are the original independent standard noises. The observable is bounded by one, uses only the original record and outputs on \(E\), and is set to \(1/2\) on the zero-pool branch. If DGT16 has paid \({\cal J}_{R,L_R}\ge a_R/2\), choose
\[
 0<\theta_R^2\le
 \min\left\{1,\frac{3e^{-1}a_R}
 {4H_q\overline B_RL_R^2\alpha_0}\right\}.
 \tag{DGT19}
\]
Positive response excludes a zero density bound. RGT20, with \(B_q\le\overline B_R\), then yields
\[
 \begin{split}
 \mathfrak r_R
 &=2\int U F_{\theta_R,L_R}^{\rm obs}\,d\mathfrak F_R
 \ge \frac{e^{-1}}4\theta_R^2\alpha_R^{\rm ch}a_R,
 \quad U=M_w^1M_w^2/V_R,\quad d\mathfrak F_R=j_F\,d\mathbf P_R,\\
 \mathscr E_R
 &=\int\left(E_{\mathfrak F_R/m_R}[U\mid\mathscr O_R]\right)^2d\mathfrak F_R
 \ge\frac{e^{-2}\theta_R^4(\alpha_R^{\rm ch})^2a_R^2}{16m_R}
 \ge\frac{e^{-2}\theta_R^4(\alpha_R^{\rm ch})^2a_R^2}{48}.
 \end{split}
 \tag{DGT20}
\]
Here \(\mathscr O_R\) is the unchanged original observer field. The last inequality uses the actual attachment mass \(m_R\le3\), not a chosen normalization. The first denominator is the actual mass, which is positive under the response premise. Without positive mass no normalized conditional law is formed. At zero channel intensity only the zero signal conclusion applies.

Indeed the source error is at most \((H_qB_q/3)L_R^2(\alpha_R^{\rm ch})^2\theta_R^4\), and the linear gated response is at least \(e^{-1}\theta_R^2\alpha_R^{\rm ch}a_R/2\). DGT19 makes the former at most half the latter. Centering of \(U\), absolute integrability via \(E[j_FY]\le H_qB_q\), and Cauchy with the bounded centered observable \(2F_{\theta,L}^{\rm obs}-1\) give the energy inequality. These are the existing paid sine steps with the new density cost inserted.

Growing \(L_R\) and the factor \(\lambda_R^\alpha\) can force \(\theta_R\) to shrink. DGT20 therefore does not give a nonvanishing coefficient of \((\alpha_R^{\rm ch})^2\). The density-moment improvement and a growing response gate cannot be used to suppress this loss.

## 6. Source depth, order of limits and remaining obligations

The direct proof inputs are the exact RADM main and complete nonauthor review, OPRM main and complete review, and RGT main and complete review. GRC's exact record theorem and PPD/MGC's actual probability, padding and physical-exponential contracts were also personally read in their complete main/review pairs earlier at the same identities. ICT and PRT are used only for the explicitly stated method comparison. The companion ledger preserves each actual root reading, exact bytes and role; it does not inherit another author's or reviewer's deeper source reads. No new independent vote for an ancestor is issued.

Every calculation is on the already constructed infinite critical original probability at a fixed full Gaussian scale and one admitted finite cap. The adopted complete-root/current passage and restoration of the full original generating and target priors precede variation of \(R\). Finite original-horizon limits internal to RADM were proved there by nonnegative monotone convergence; this synthesis does not replace them with a new stopping theorem. It asserts no total variation for an entire infinite configuration and no uniform growing-hole estimate.

The proof pays the joint density moment and the response tail on exactly \(E_\eta\) under DGT7. It does not pay a rate for \(\lambda_R P_R(\mathsf H_L)\), full-space query-origin escape, a conditional-history root-weighted normalizer, raw CCL occupation, \(\kappa_w=o(\lambda_R)\), a positive selected response, or the native-versus-physical comparison. When an actual smaller \(\kappa_f\) is known, PRT's cost \(C\sqrt{\kappa_f}\) may be preferable; DGT does not universally dominate it.

The original objective still requires the fixed critical power, convergence along all positive real meshes without subsequences, uniqueness of the real tempered field, all real Schwartz mixed moments, non-Gaussianity in that same field, scalar OS including clustering, smooth separated kernels with normalized two-point function, and all finite-admissible Möbius maps including special conformal transformations. None follows from the present tail synthesis alone. Original problem: **OPEN**.
