# A microscopic obstruction in the actual localized-response integral

Unit Ising 3.3.2. Formation author: /root/localized_response_frontier.
Date: 2026-10-12 UTC. Status: unchanged author-v1 with completed independent review;
the [complete report and actual author reception](review-actual-localized-response-microscopic-obstruction.md) are preserved.
The original non-Gaussian conformal scaling-limit problem remains open.

[CP](clock-positive-integral-scalar-deletion-bound.md) makes an integral of the actual localized-field susceptibility row an upper certificate for the original inverse loss. The integral itself has an unavoidable microscopic contribution. This is a lower bound on the actual response, with coefficient \(1/\lambda_R\), rather than RV's lower bound on a relaxed certificate with coefficient \(D_\chi\). It proves that this particular complete response-integral certificate cannot stay bounded on the original all-real scale tail. Removing any fixed finite collection of endpoint sectors or complete-component sets does not repair the obstruction.

None of these lower bounds is a lower bound on the inverse-loss row. Section 6 quantifies why the two quantities can differ greatly on a fixed microscopic component. No homogeneous source, conditioned prediction, changed endpoint probability, or deletion-matrix order is substituted.

## 1. Literal original quantities

Fix the original nearest-neighbor Ising model on \(\mathbb Z^3\), its zero-field free state, real \(R\ge1\), and \(s>0\). Retain the admissible actual temperature and original critical normalization:

\[
\begin{gathered}
w_R(x)=e^{-|x|^2/(2R^2)},\quad W_R=\sum_xw_R(x),\quad
C_R=E_{\beta_c}^{\rm f}\left(\sum_xw_R(x)\sigma_x\right)^2,\quad
\lambda_R=C_R/W_R,\\
\beta=\beta_R(s)=\beta_c-\frac{s}{6\lambda_R}\in(0,\beta_c),\qquad
b^{(u)}_x=\frac{u}{\sqrt{C_R}}w_R(x),\quad u\ge0 .
\end{gathered}
\tag{MO1}
\]

At each fixed \(R,s,u\), this summable field gives the actual bounded tilt of the prescribed free state. Put

\[
\begin{split}
S_R(u)&=\frac1{\lambda_R}\sum_y
 \operatorname{Cov}_{\beta,b^{(u)}}(\sigma_0,\sigma_y),\\
\nu(A)&=\frac1{\lambda_R}\sum_yG_\beta(0,y)
 E_\beta^{\varnothing,\{0\}\triangle\{y\}}
             \mathbf1_A(y,\mathcal C),\qquad
D_\chi=\nu(1)=\frac{\chi_\beta}{\lambda_R}.
\end{split}
\tag{MO2}
\]

The currents are the independent original zero-field currents, with their actual source normalizers and every positive even count retained. The component \(\mathcal C\) is the complete positive-support union component of the physical root zero. At \(y=0\), the parity source set is empty but the root and its component remain. At these fixed strictly subcritical parameters the component is finite almost surely.

For each realized component use the genuine infinite induced free complement and the full Gaussian, restricted only in the numerator:

\[
\begin{gathered}
\Delta_{\beta,C}=V_\beta(w_R)-V_{\beta,\mathbb Z^3\setminus C}(w_R1_{C^c}),
\quad r(C)=\Delta_{\beta,C}/C_R,\quad C_R^{-1}\le r\le1,\\
\mathcal R_u(C)=
 \frac{L_{\beta,\mathbb Z^3\setminus C}(b^{(u)}1_{C^c})}
      {L_{\beta,\mathbb Z^3}(b^{(u)})},\qquad
\mathcal J_R(s)=\nu(r^{-1/2}).
\end{gathered}
\tag{MO3}
\]

Both transforms are normalized in their own zero-field laws. EFNR's exact identity and fixed-subcritical passage give \(S_R(u)=\nu(\mathcal R_u^2)\). CP gives \(e^{-u^2r}\le\mathcal R_u^2\le1\) at every finite amplitude. Thus

\[
\frac{\sqrt\pi}{2}\mathcal J_R(s)
 \le I_R:=\int_0^\infty S_R(u)\,du .
\tag{MO4}
\]

The exact CP main and its actual author acceptance are identified in Section 8. Their separate independent reception is not a review vote for this successor, and root adoption or publication is not presumed. The response lower bounds below do not need CP; CP only identifies the inverse-loss and small-loss upper certificates.

## 2. A lower bound on the actual response

For the actual root mean \(m_0(u)=E_{\beta,b^{(u)}}\sigma_0\), finite energy and the six neighbors give

\[
0\le m_0(u)\le
 \tanh\left(\frac{u}{\sqrt{C_R}}+6\beta\right).
\tag{MO5}
\]

Conditioning on all spins except the root proves the upper bound. Finite positive-field GKS proves the lower bound; both pass under the fixed summable-field limit. Every covariance in MO2 is nonnegative by FKG. Retaining the actual \(y=0\) term therefore gives

\[
\boxed{\quad
S_R(u)\ge\frac{1-m_0(u)^2}{\lambda_R}
 \ge\frac1{\lambda_R}
 \operatorname{sech}^2\left(\frac{u}{\sqrt{C_R}}+6\beta\right).
\quad}
\tag{MO6}
\]

This does not reverse the DSS upper comparison. Integrating the nonnegative lower bound proves

\[
\boxed{\qquad
I_R\ge (1-\tanh(6\beta))\frac{\sqrt{C_R}}{\lambda_R}.
\qquad}
\tag{MO7}
\]

Both sides are finite. The already paid root-cosh upper bound is
\(S_R(u)\le D_\chi\operatorname{sech}^2(u/\sqrt{C_R})\), and therefore
\(I_R\le D_\chi\sqrt{C_R}\). The coefficient in MO7 is \(1/\lambda_R\);
multiplying it by \(\chi_\beta\) would be unjustified.

## 3. Growth on the original all-real scale tail

The retained original critical source estimates give constants \(c_W,A>0\) with

\[
W_R\ge c_WR^3,\qquad \lambda_R\le AR^2,\qquad R\ge1 .
\tag{MO8}
\]

Their source scope is explicit. The completely read GFR14 is the retained all-ratio critical susceptibility inequality
\(\chi_R\le C_{\rm sl}(R/r)^2\chi_r\); GFR17 proves
\(C_R\le K W_R\chi_R\). Taking \(r=1\) gives the second inequality in MO8 with \(A=K C_{\rm sl}\chi_1\), where \(\chi_1\le27\). GFR18 gives \(c_W=e^{-3/2}\). This uses its already checked all-ratio theorem and corrected Fourier proof boundary. No critical exponent or positive Coulomb amplitude is assumed.

Since \(C_R=\lambda_RW_R\),

\[
\frac{\sqrt{C_R}}{\lambda_R}
 =\sqrt{\frac{W_R}{\lambda_R}}
 \ge\sqrt{\frac{c_W}{A}}\,R^{1/2}.
\tag{MO9}
\]

Also \(1-\tanh(6\beta)\ge1-\tanh(6\beta_c)>0\). Consequently

\[
\boxed{\qquad I_R\ge c R^{1/2}\longrightarrow\infty .\qquad}
\tag{MO10}
\]

This holds on the original all-real admissible tail at each fixed \(s>0\), with one fixed positive model constant. No scale-uniform bound on this complete actual integral can prove a uniform \(\mathcal J_R(s)\) through MO4. The one-sided inequality MO4 does not make MO10 a divergence theorem for \(\mathcal J_R(s)\). Neither does MO10 rule out a bound with an explicit vanishing critical-deficit factor, if a sufficiently strong rate for that distinct application can be proved.

## 4. Amplitude optimization retains a microscopic floor

Within CP's scalar small-loss comparison define

\[
U_R(\eta)=\inf_{u\ge0}e^{\eta u^2}S_R(u),\qquad \eta>0 .
\tag{MO11}
\]

The infimum is over finite amplitudes and need not be attained. At fixed parameters the actual response is continuous by bounded tilt and summable zero-field row domination. The infimum can thus be taken over the nonnegative rationals and is measurable in \(\eta\). CP gives \(\nu(r\le\eta)\le U_R(\eta)\); \(u=0\) gives \(U_R(\eta)\le D_\chi\).

Put \(B=6\beta\) and \(t=u/\sqrt{C_R}\). Since
\(\cosh(t+B)\le e^t\cosh B\), MO6 yields

\[
e^{\eta u^2}S_R(u)
 \ge\frac{\operatorname{sech}^2B}{\lambda_R}
       e^{\eta C_Rt^2-2t}
 \ge\frac{\operatorname{sech}^2B}{\lambda_R}
       e^{-1/(\eta C_R)} .
\tag{MO12}
\]

The second inequality is the minimum of the real quadratic over \(t\ge0\). Taking the infimum proves

\[
\boxed{\quad
U_R(\eta)\ge
 \frac{\operatorname{sech}^2(6\beta)}{\lambda_R}e^{-1/(\eta C_R)}
 \ge\frac{c_*}{\lambda_R}
 \quad(\eta\ge C_R^{-1}),\qquad
c_*=e^{-1}\operatorname{sech}^2(6\beta_c)>0 .
\quad}
\tag{MO13}
\]

Accordingly, the optimized layer-cake upper certificate obeys

\[
\begin{split}
\mathcal J_R(s)&\le
 Q_R:=D_\chi+\frac12\int_{C_R^{-1}}^1
                         \eta^{-3/2}U_R(\eta)\,d\eta.
\end{split}
\boxed{\quad
Q_R\ge D_\chi+\frac{c_*}{\lambda_R}(\sqrt{C_R}-1)
       \ge c_*\frac{\sqrt{C_R}}{\lambda_R}.
\quad}
\tag{MO14}
\]

The last step uses \(D_\chi\ge1/\lambda_R\) and \(c_*\le1\). A further minimum with \(D_\chi\) changes nothing because \(U_R\le D_\chi\). MO9 gives the same unavoidable \(R^{1/2}\) growth of this optimized certificate. MO13 and MO14 do not lower-bound the actual loss probability or inverse moment lying below them.

## 5. Fixed finite sector removal does not repair the obstruction

Let \(A\subset\mathbb Z^3\) be a fixed finite set of excluded endpoints and let \(\mathscr K\) be a fixed finite collection of excluded finite component vertex sets. Neither depends on \(R\). Define the explicitly restricted actual measure

\[
\nu_*(F)=\nu\bigl(\mathbf1_{\{y\notin A,\ C\notin\mathscr K\}}F\bigr),
\qquad D_*=\nu_*(1),\qquad S_*(u)=\nu_*(\mathcal R_u^2).
\tag{MO15}
\]

When \(\mathscr K=\varnothing\), this equals the physical covariance row
\(\lambda_R^{-1}\sum_{y\notin A}\operatorname{Cov}_{\beta,b^{(u)}}(\sigma_0,\sigma_y)\).
With a component restriction it is a filtered quantity in the original current law; it is not called an unfiltered spin covariance row. Its mass is \(D_*\), not one.

Choose an integer \(L\ge1\) such that \(y_L=Le_1\notin A\) and
\(P_L=\{0,e_1,\ldots,Le_1\}\notin\mathscr K\). This is possible because both exclusions are finite. Write \(N=L+1\), and let \(M=5L+6\) be the number of cubic edges touching \(P_L\), counted once.

First use a finite free graph \(H\) containing this path and all its incident edges, with normalized spin partitions as in EFNR1. Inside the two-current coefficient for \(C=P_L\), choose count one on every path edge in the sourced current and zero on all other edges touching \(P_L\); choose zero on those edges in the vacuum current. The exterior currents are two vacuum currents on \(D=H\setminus P_L\). This one valid term has weight \(\beta^L\), so the complete internal coefficient satisfies \(k_H^{0y_L}(P_L)\ge\beta^L\). Selecting one term for a lower bound does not remove positive even counts from the original law.

The actual source normalizers and complete field ratio cancel exactly:

\[
\begin{split}
&G_{H,\beta}(0,y_L)
 P_{H,\beta}^{\varnothing,\{0,y_L\}}(C=P_L)
                    \mathcal R_{H,b}(P_L)^2\\
&\qquad =
 k_H^{0y_L}(P_L)\frac{Z_D(b_D)^2}{Z_H(b)^2}
 \ge \beta^L\frac{Z_D(b_D)^2}{Z_H(b)^2}.
\end{split}
\tag{MO16}
\]

For \(b_x=t w_R(x)\), \(0\le b_x\le t\). Integrating the path spins against their independent uniform reference measure gives

\[
\frac{Z_H(b)}{Z_D(b_D)}\le e^{\beta M+tN}.
\tag{MO17}
\]

All interaction terms touching the path have absolute sum at most \(\beta M\), and its source sum is at most \(tN\). The \(2^{-N}\) reference normalization is retained: no extra \(2^N\) occurs. This is a finite partition comparison; no infinite partition quotient is defined.

Pass MO16--17 at fixed \(\beta,R,u\) by EFNR's complete-component convergence and fixed-component full/hole transform passage. Only the single endpoint \(y_L\) is retained. Its component \(P_L\) is in the retained sector of MO15. Therefore

\[
\boxed{\qquad
S_*(u)\ge \frac{k_L(\beta)}{\lambda_R}
       e^{-2Nu/\sqrt{C_R}},\qquad
k_L(\beta)=\beta^L e^{-2\beta M}>0 .
\qquad}
\tag{MO18}
\]

Positive integration and another exact quadratic minimum prove

\[
\begin{gathered}
\boxed{\quad
\int_0^\infty S_*(u)\,du
 \ge \frac{k_L(\beta)}{2N}\frac{\sqrt{C_R}}{\lambda_R}.
\quad}\\
U_*(\eta):=\inf_{u\ge0}e^{\eta u^2}S_*(u)
 \ge\frac{k_L(\beta)}{\lambda_R}e^{-N^2/(\eta C_R)}
 \ge\frac{k_L(\beta)e^{-N^2}}{\lambda_R}
 \quad(\eta\ge C_R^{-1}).
\end{gathered}
\tag{MO19}
\]

CP and layer cake also hold in this explicitly restricted measure. Its optimized upper certificate is at least
\(D_*+k_L(\beta)e^{-N^2}(\sqrt{C_R}-1)/\lambda_R\).
At \(u=0\), MO18 gives \(D_*\ge k_L(\beta)/\lambda_R\).

The retained original source fact \(\lambda_R\to\infty\) gives
\(\beta_R(s)\to\beta_c\). Eventually \(\beta\ge\beta_0:=\beta_c/2>0\), so
\(k_L(\beta)\ge\beta_0^L e^{-2\beta_cM}>0\). MO9 proves divergence of both certificates at least as a fixed positive multiple of \(R^{1/2}\). Constants depend on the fixed excluded sets through \(L\). No uniformity over growing excluded sets or growing \(L\) is asserted.

Thus deleting only \(y=0\), any fixed endpoint ball, any fixed finite list of component sets, or both, cannot make either of these complete scalar-response certificates uniformly bounded.

## 6. The true microscopic inverse cost can be much smaller

Define the actual full-Gaussian root sum

\[
F_0(R,s)=\sum_xw_R(x)G_{\beta_R(s)}(0,x)\ge1 .
\tag{MO20}
\]

The complete ordered-pair loss retains every pair touching the physical root. EFNR22 and GKS consequently give, for every sampled \(C\ni0\),

\[
\Delta_{\beta,C}(w_R)\ge 2F_0(R,s)-1\ge F_0(R,s).
\tag{MO21}
\]

The surviving-pair contribution and all additional removed-pair terms are nonnegative. This is a direct full-loss estimate, not a reversed hard-prediction comparison.

For a fixed finite endpoint set \(A\), its actual contribution to the original inverse row is therefore bounded by

\[
\boxed{\quad
\nu\bigl(\mathbf1_{\{y\in A\}}r^{-1/2}\bigr)
 \le\frac{\sqrt{C_R}}{\lambda_R\sqrt{2F_0(R,s)-1}}
                  \sum_{y\in A}G_\beta(0,y)
 \le\frac{|A|}{\sqrt{2F_0(R,s)-1}}
                   \frac{\sqrt{C_R}}{\lambda_R}.
\quad}
\tag{MO22}
\]

The retained \(\lambda_R\to\infty\), together with GFR17, implies infinite critical susceptibility. Free two-point functions are continuous from below in \(\beta\) at \(\beta_c\): both volume and coupling limits are increasing suprema, so
\(\sup_H\sup_{\beta<\beta_c}G_{H,\beta}
=\sup_{\beta<\beta_c}\sup_HG_{H,\beta}\), using finite-volume continuity.
Since \(\beta_R(s)\to\beta_c\) and \(w_R(x)\to1\) at each fixed \(x\), each fixed finite critical-susceptibility partial sum is a lower limit for \(F_0(R,s)\). Increasing that finite set afterward proves

\[
F_0(R,s)\longrightarrow\infty .
\tag{MO23}
\]

Hence MO22 is smaller than the response-integral scale \(\sqrt{C_R}/\lambda_R\) by a factor tending to zero. This does not assert that MO22 tends to zero; a relative growth rate has not been proved.

The pointwise slack is particularly explicit for the actual possible component \(C=\{0\}\). Its complete-component event in the two-vacuum \(y=0\) sector has probability \((Z_{H\setminus\{0\}}(0)/Z_H(0))^2\ge e^{-12\beta}\) on finite containing graphs, by setting both currents to zero on the six root edges. The fixed-component passage retains that positive lower bound. MO17 with \(N=1,M=6\), together with \(Z_H(0)/Z_{H\setminus\{0\}}(0)\ge1\) from zero-field GKS, yields after the fixed-parameter passage

\[
\begin{gathered}
\mathcal R_u(\{0\})^2\ge e^{-12\beta-2u/\sqrt{C_R}},\\
\frac{\displaystyle\int_0^\infty\mathcal R_u(\{0\})^2\,du}
     {\displaystyle\int_0^\infty e^{-u^2r(\{0\})}\,du}
 \ge\frac{e^{-12\beta}}{\sqrt\pi}
              \sqrt{\Delta_{\beta,\{0\}}(w_R)}
 \longrightarrow\infty .
\end{gathered}
\tag{MO24}
\]

Both integrals are finite by the root-cosh upper bound and \(r>0\). MO21--23 prove the last divergence. The all-amplitude Gaussian lower ratio can therefore lose an unbounded factor on a genuine microscopic component, even though the scalar inequality itself is correct.

## 7. Research consequence and precise limits

MO7 and MO19 exclude a uniform bound on the complete actual localized response integral, including after any fixed finite sector removal. MO13--14 and MO19 give the corresponding obstruction after optimizing CP's single amplitude at each loss threshold. They do not refute a uniform inverse-loss theorem for the original current law.

The excessive contribution occurs already at physical fields \(t=u/\sqrt{C_R}\) of order one. Microscopic spins and fixed positive-current components retain real finite-energy response there. The normalized amplitude interval has length of order \(\sqrt{C_R}\), and the original unweighted endpoint row contributes mass of order \(1/\lambda_R\). Meanwhile the genuine full deletion loss can be much larger than microscopic source mass, as MO21--24 show.

A useful response route must account for this microscopic contribution separately, employ a scale-dependent restriction with its actual costs paid, or exploit more of the complete component ratio than its Gaussian lower envelope. These options remain open. No sufficient estimate on the original remaining sector, no critical-deficit weighted response upper bound, and no bound for D's joint cardinality/loss remainder is proved here.

## 8. Actual sources, scope and formation history

All source objects were read-only. The complete original target was read. The own ENTRY opening through its batch-103 continuation was inspected; no fresh whole reading of its much larger historical body is claimed. Repository AGENTS was wholly read and AGENTS2 was not opened. Only this branch's intake directory was written.

The author actually read LR576, DY557, their complete 522-LF independent report and actual 120-LF author acceptance. Raw identities match that acceptance: LR blob fc88ead00d3c78e6f4bcf916c901e1076860827d, DY blob e521a83eceb8802e5907bf37afde2e0074830f60, report blob 6e32440a8f05480c49146aaf469f119e236a817d. Their fourth-budget threshold is superseded for this investigation by CP's all-amplitude theorem.

The complete CP522 main and actual 83-LF author acceptance were read and identified. The unchanged main has 21,296 bytes, blob d672225695cf09bb814de8f6e96ecfd10dbc0a0b, SHA-256 348d1db2ce2f2d7b89e2bc8a03998af8d8b78c45cc0f703500d27983943c6d62. Its positive clock integral, genuine denominator, full Gaussian and fixed-component passage are adopted at their literal scope. This author did not newly read CP's complete 379-LF independent review. The actual acceptance binds it, and /root/successor_intake_audit separately reported a complete read of all three unchanged objects. That receipt is not attributed to this author or counted as another independent vote.

The following mathematical bodies were read in full during this formation:

| Source | Exact bytes / LF; Git blob | Actual use or bounded comparison |
| --- | --- | --- |
| EFNR, commit 388e0d5856a451fe6857237ffcade012a7a1a895 | 25,009 / 333; 33db3c7b16e49cdc48149081f70bf2f6e1fd7d93 | Actual normalized partitions, complete current coefficient, fixed-subcritical passage, ordered-pair loss and retained original source growth. |
| GFR, commit 075aeab9bfbb1950695337fe09aac18f0d47a174 | 20,041 / 335; 3d1a322c706a5cc1312ffdc0bdc0dca8a5178f29 | GFR14,17,18 imply MO8. Its corrected all-ratio proof adoption boundary remains; no separate Binder criterion is used. |
| LNR, commit 070dcdf05c3784093e896738009e50a0c6670f56 | 12,659 / 197; cb700ef91476b08e23c8a2c00dae50aa509c39f6 | Original parameters, mass and inverse target. |
| M, commit 388e0d5856a451fe6857237ffcade012a7a1a895 | 14,534 / 396; 5ed8c409e36d8b5daea4d09a66f12e1ceb75f1df | The distinct homogeneous integrated upper response is not substituted. |
| D, same commit | 7,459 / 123; a7ce6bd19d29859b790f7ce2e1350d34bf918acb | Earlier independent-vertex cosh factor and unpaid joint cardinality/loss remainder. |
| Published SX, same commit | 20,291 / 339; 92431ef323239c2514ec7c030acc5c7469eef502 | Its actual probability square-loss bound has the large-loss direction; no small-loss input is inferred. |
| EG accepted author-v2 | 17,074 / 436; d1c1b3b102679d91ea8f3e6d9c2b2d9843353130 | Existing weighted magnetic integral, endpoint confinement, root-touch bound and growing original inverse upper estimate. |
| RV unchanged main | 11,216 / 270; 93c2cc2b855bb0aa1e6684bb8d78bf9f8df24ec3 | Its earlier variance upper certificate differs from MO6's actual diagonal lower bound and its \(1/\lambda_R\) coefficient. |

The [formation source-identity ledger](review-actual-localized-response-microscopic-obstruction.md#preserved-formation-source-identity-ledger) preserves every raw byte count, LF count, Git blob and SHA-256. No remote ref was fetched by this branch; the supplied immutable raw objects were read and hashed. No fresh audit of every primary ancestor is claimed. GFR's primary all-ratio source remains Aizenman--Duminil-Copin, arXiv:1912.07973v4, Theorem 5.6 (5.24), with its explicitly retained corrected Fourier proof. EFNR's switching, current construction and sharpness ancestry retain their stated source boundaries.

For orientation only, the first 110 LF of HU and the first 240 LF of the unreviewed clock-spectrum successor were read; neither is a premise. The accepted EG/RV report closures were subsequently communicated by the reception agent; this author does not claim a reading of those separate full reports. A bounded text search of the own work directory found the earlier RV certificate discussion but not the actual diagonal-integral lower bound; it is not an exhaustive repository priority search.

The finite-energy and finite-path mechanisms are elementary and are not claimed as new general correlation inequalities. The new deduction is their exact obstruction in the actual localized-response certificates, its persistence after fixed finite sector removal, and its quantified slack relative to the original microscopic full deletion loss. Root requested the precise frontier investigation and finite-sector extension; these are formation roles, not review votes.

No mathematical program, symbolic calculation, numerical experiment, simulation, graph scan, or old checker was executed. Programs only read, identified and wrote text. No positive critical Binder floor, anomalous pure-power normalization, unique full-mesh non-Gaussian field, complete Schwartz/OS/clustering package, or Möbius/SCT covariance is inferred.

