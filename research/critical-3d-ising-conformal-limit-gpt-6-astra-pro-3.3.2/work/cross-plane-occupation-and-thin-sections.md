# Cross-source plane occupation and forced thin sections

2026-10-08 UTC. Unit Ising 3.3.2. Authors: batch71_recovery and hpc_author_sanity. Root supplied the research direction and cross-source/SMR interface suggestions as an author-side contributor. This is new joint author work; none of those contributions is an independent review. Hpc_author_sanity's earlier completed independent SMR review is a separate historical role and does not certify this new source extension or native conclusion. A new complete nonauthor review of this manuscript is required before adoption. The canonical links the [complete nonauthor review](review-cross-plane-occupation-and-thin-sections.md), which found no required mathematical, normalization, source-attribution or scope correction. Statements above about a pending review describe the author freeze; the completed review and subsequent immutable-object preservation are separate later acts.

We work on the original critical nearest-neighbor zero-field infinite free Ising state, the prescribed full Gaussian normalization, and the same already selected SQ radii. The result is conditional: along a kernel subsequence with the original full-Gaussian fourth deficit tending to zero, a non-single-mass tangent covariance forces a positive original probability of arbitrarily thin natural occupation on one crossed plane, even while order \(R\) other sections carry order \(\Lambda_R\) weighted vertices. It gives a precise necessary geometry of that hypothetical branch. It does not prove such geometry impossible, exclude the single-mass alternative, or solve the original non-Gaussian conformal-limit problem.

The proof first extends the actual deletion-semigroup comparison to three dominated nonnegative sources built from a reflected halfspace pair with a common plane rate. It then polarizes before taking limits, identifies the positive cross-law hard atom by the already proved spectral mass-variance identity, and transfers the resulting small-mass event back to the unchanged original Gaussian source law. Finally the independent-layer theorem of P333 supplies globally rich sections on the very same current sample. Each source and limit-order distinction is retained below.


## Cross-source natural-plane Laplace law

Write \(G(a,b)=E(\sigma_a\sigma_b)\), \(P=\{0\}\times\mathbb Z^2\), and \(X_{h,R}=\sum_xh(x/R)\sigma_x\), with \(w(x)=e^{-|x|^2/2}\). Covariances and current laws below are those of the original critical nearest-neighbor zero-field infinite free state. All limits in \(R\) are along the same prescribed SQ subsequence and its chosen NKO kernel subsequence; no full-real-mesh uniqueness is claimed.

Fix a nonzero nonnegative \(f\in C_c^\infty(\mathbb R^3)\) with \(\operatorname{supp}f\subset\{x_1\ge d\}\), \(d>0\). Put \(\vartheta(x_1,x_\parallel)=(-x_1,x_\parallel)\), \(g=f\circ\vartheta\), and \(f_R(x)=f(x/R)\), \(g_R(x)=g(x/R)\). The original Gaussian quantities and one common plane calibration are
\[
 w_R(x)=e^{-|x|^2/(2R^2)},\quad
 V_{w,R}=E\Big(\sum_xw_R(x)\sigma_x\Big)^2,\quad
 \lambda_R=(G w_R)(0),\quad S_R=R^3\lambda_R,\quad
 \delta_{w,R}={-\kappa_4(X_{w,R})\over2V_{w,R}^2},
 \qquad
 a_R(i)=e^{-|i_\parallel|^2/(2R^2)}1_{\{i\in P\}},\quad
 \Lambda_R=\|\sqrt{a_R}G_P\sqrt{a_R}\|,\quad q_R=a_R/\Lambda_R.
 \tag{COT1}
\]
These rates are independent of the endpoint source. In particular no variance, potential or covariance norm associated with \(f_R\), \(g_R\), or their sum replaces \(\lambda_R,\Lambda_R,q_R\). Their compact supports imply \(0\le h_R\le C_h w_R\), with constants independent of \(R\), for each \(h=f,g,f+g\). For example take the supremum of \(h(x)e^{|x|^2/2}\) on its fixed support.

At lattice points use \(\kappa_R(z/R)=R^3G(0,z)/\lambda_R\), with the multilinear interpolation fixed in NKO. Select one NKO kernel subsequence of these same SQ radii, on which \(\kappa_R\to\kappa\) locally uniformly off zero, and assume \(\delta_{w,R}\to0\) along that very subsequence. The true kernel and plane trace have the actual SMR/TDC representation
\[
 \kappa(x)=\int e^{ik\cdot x}F(k)\,dk,\quad
 F(k)=\int_{[0,\infty)}{\rho(d\lambda)\over |k|^2+\lambda},
 \quad
 m(p)=\pi\int{\rho(d\lambda)\over a_\lambda(p)},\quad
 a_\lambda(p)=\sqrt{|p|^2+\lambda},\quad
 \omega_p(d\lambda)={\pi\,\rho(d\lambda)\over m(p)a_\lambda(p)}.
 \tag{COT2}
\]
Here \(\rho\ne0\) and \(\int(1+\lambda)^{-1/2}\rho(d\lambda)<\infty\). The symbol \(\lambda\) in this spectral measure is unrelated to the lattice calibration \(\lambda_R\). For \(p\ne0\), \(0<m(p)<\infty\), \(\omega_p\) is a probability, and \(m(p)\le C\max(1,|p|^{-1})\). All following integrals disregard the null point \(p=0\). Non-single-mass support of \(\rho\) will be imposed only for the final strictness conclusion, not for the Laplace identification.

For nonnegative summable lattice sources \(h,k\), let
\[
 C_R(h,k)=h^{\mathsf T}Gk,\qquad
 L_R(h,k;t)=\sum_{a,b}h(a)k(b)G(a,b)
       E_{a,b}^{\,\mathrm{source}+\mathrm{vac}}
       \exp\{-t Z_R(C)\},\qquad
 Z_R(C)=\sum_{i\in C\cap P}q_R(i).
 \tag{COT3}
\]
The component is the complete marked positive-union component of one current with boundary \(a\triangle b\) and an independent vacuum current, retaining the physical root at repeated marks. There is no collision conditioning or native-component replacement. At fixed \(R\), the established complete-record law and \(\sum_Pq_R<\infty\) define these quantities. The component law is symmetric in the ordered endpoints because the source set and the complete component through both endpoints are unchanged by reversal. Thus \(L_R\) is a symmetric bilinear form in its endpoint coefficients, with nonnegative entries.

For \(h=f_R,k=g_R\), \(C_R(f_R,g_R)>0\) on a scale tail. Dividing the weights in COT3 by precisely this covariance gives the positive ordered cross law \(\mathcal Q_R^{fg}\). It is not normalized by either self-variance and has no extra factor two. Its source endpoints are on opposite strict sides of \(P\); nearest-neighbor connectivity of the sourced current forces \(C\cap P\ne\varnothing\). Since \(q_R>0\) at every plane site, \(Z_R>0\) almost surely under this law at every such fixed radius. Consequently its fixed-radius infinite-strength transform is zero.

## The source extension of VPR is paid before polarization

Write \(V_{h,R}=h_R^{\mathsf T}Gh_R\) and \(F_{h,R}=Gh_R\). The exact unnormalized linear residual in the common plane channel is
\[
 \Psi_R(h,h;t)=V_{h,R}
   -t\,\langle\sqrt{q_R}F_{h,R},
           (I+tK_R^P)^{-1}\sqrt{q_R}F_{h,R}\rangle,
 \qquad K_R^P=\sqrt{q_R}G_P\sqrt{q_R}.
 \tag{COT4}
\]
The plane operator has norm one. Bilinear polarization defines \(\Psi_R(h,k;t)\) with the corresponding two target-response vectors. This is actual linear regression, not a Gaussian-spin assumption.

Here is the required extension of VPR5:
\[
 0\le \Psi_R(h,h;t)-L_R(h_R,h_R;t)
 \le C_h V_{w,R}\,t^2\delta_{w,R}^{1/68},
 \qquad 0\le t\le t_0,\quad h=f,g,f+g .
 \tag{COT5}
\]
All three targets use one \(t_0>0\), one original deficit and one plane rate array. It is not obtained by changing the source in the stated Gaussian-source NPM theorem.

To prove COT5, work first in a finite free ambient graph and every genuine descendant \(H\), with original \(R\)-dependent coefficients and rates restricted unchanged. Let \(G_H\) be zero-extended. For a deleted component \(C\), set \(\Delta_CG_H=G_H-G_{H\setminus C}\) and
\(\Gamma_{q,H}(C)=\sum_{i,j\in P}q_iq_j[\Delta_CG_H(i,j)]^2\).
For each physical root \(z\), let \(E_z^{00}\) sample the rooted complete union component \(C_z\) of two independent vacuum currents in \(H\), retaining the root even when isolated. Define \(T_zu(H)=E_z^{00}u(H\setminus C_z)\) for \(z\in H\) and \(T_z=I\) for absent roots, \(\mathcal L_q=\sum_zq_z(T_z-I)\) and \(P_t^q=e^{t\mathcal L_q}\). The abbreviation \(\Delta_zG_H\) means the sampled \(\Delta_{C_z}G_H\), and \(K'=\sqrt qG_{H\setminus C_z}\sqrt q\). This is a finite-state deletion semigroup before the subsequent free-volume completion. The algebra VPR20–22 holds for any deterministic target coefficient vector \(h_R\). With
\(r_t=h_R-t\sqrt q(I+t\sqrt qG_H\sqrt q)^{-1}\sqrt qG_Hh_R\),
it gives
\[
 \mathcal L_q\Psi_t=\partial_t\Psi_t-t\mathcal R_t,\qquad
 \mathcal R_t(H)=\sum_zq_zE_z^{00}
 \langle\sqrt q\,\Delta_zG_Hr_t,
       (I+tK')^{-1}\sqrt q\,\Delta_zG_Hr_t\rangle\ge0.
 \tag{COT6}
\]
The root kernel in this formula uses two vacuum currents in the genuine current domain. It is related to, but is not identified with, the sourced-plus-vacuum law in COT3. The difference \(\Delta_zG_H\) is entrywise nonnegative, without a positive-semidefinite assertion.

The plane row bound \(\|G_{H,P}q\|_{\infty\to\infty}\le C_0\) is uniform over descendants and observer restrictions. Choose \(t_0C_0\le1/2\). Entrywise covariance comparison and \(h_R\le C_h w_R\) give \(\|F_{h,H}\|_\infty\le C_h\lambda_R\). The absolutely convergent row Neumann series therefore bounds its resolvent by \(2C_h\lambda_R\). Since \(\lambda_R/\Lambda_R\asymp R\),
\[
 |r_t|\le C_h\mathfrak a_R,\qquad
 \mathfrak a_R=w_R+B R a_R,\qquad 0\le t\le t_0 ,
 \tag{COT7}
\]
for one fixed sufficiently large \(B\). The auxiliary positive source is used only for this domination; it does not replace any target or current law.

Precisely the unnormalized descendant estimate VPR19 says
\(V_{\mathfrak a,H}E_{\mathcal Q_{\mathfrak a,H}}\Gamma_{q,H}
 \le C_B V_{w,R}\delta_{w,R}^{1/68}\).
For clarity, its complete error mechanism is as follows. Exact discrete layer averaging gives
\(D_{\mathfrak a}^{\rm original}:=-\kappa_4(\sum_x\mathfrak a_R(x)\sigma_x)\le C_B V_{w,R}^2\delta_{w,R}^{1/17}\);
the all-label fourth comparison transfers this to each genuine \(H\). With
\(c_H=V_{\mathfrak a,H}/V_{w,R}\),
\(a_{\rm pl}=\Lambda_R/\sum_Pa_R\), \(\mu_i=a_R(i)/\sum_Pa_R\), and
\(b_C=\Delta_CG_H/a_{\rm pl}\),
the exact fourth/current identity gives the integrated bound
\(c_HE\int b_C\,d\mu^{\otimes2}\le C_B\delta_{w,R}^{1/17}\).
The pointwise first-moment bound is \(c_HE b_C(i,j)\le C_B\).
The plane envelope is
\(b_C(i,j)\le C\mathscr E_R(i,j)\), where
\(\mathscr E_R(i,j)=\max\{1,[R/(1+|i-j|_\infty)]^{3/2}\}\).
The tail bound
\((\mu\otimes\mu)(\mathscr E_R>L)\le C L^{-4/3}\)
then gives
\(c_HE\Gamma_{q,H}\le C_B[L\delta_{w,R}^{1/17}+L^{-1/3}]\).
Choosing \(L=\delta_{w,R}^{-3/68}\) yields the displayed exponent; zero deficit is handled by zero integrated mean and Tonelli. The local variance never receives a lower bound or a cancellation after an inequality: all products with \(V_{\mathfrak a,H}=0\) mean the zero unnormalized measure.

The exact squared-loss identity VPR11–12, the inverse norm at most one in COT6 and COT7 now bound
\(\mathcal R_t(H)\le C_h^2 V_{\mathfrak a,H}
 E_{\mathcal Q_{\mathfrak a,H}}\Gamma_{q,H}
 \le C_h'V_{w,R}\delta_{w,R}^{1/68}\).
Positivity of the deletion Markov semigroup and differentiation of
\(P_s^q\Psi_{t-s}\) give
\[
 \Psi_t(H_0)-P_t^q V_h(H_0)
   =\int_0^t(t-s)(P_s^q\mathcal R_{t-s})(H_0)\,ds .
 \tag{COT8}
\]
Marked clearing identifies
\(P_t^qV_h=V_hE_{\mathcal Q_{h,H_0}}e^{-tZ_R}\).
This proves COT5 with its true source law. No signed-source probability, order propagation by \(I-T_z\), or covariance Loewner comparison was used.

All passages to the original model occur at fixed \(R,t\). First fix finitely many plane observers and remove true free outer boxes. For each \(h=f,g,f+g\) the lattice source has finite support at this fixed radius. The established complete marked-record TV convergence passes its current mixture with the true \(V_h(H_0)\); finite covariance and source-response matrices converge as well. The Gaussian auxiliary envelope in the bound is justified by positive coefficient truncation with its original infinite normalization. Then increase the observer set. The missing mass is bounded for every component by \(\sum_{P\setminus I}q_R\to0\), while increasing linear spans converge by Hilbert projection. This proves COT5 for the complete original law. No uniform outer cutoff depending on a random hole is needed. COT5 uses no actual-output Gaussian approximation or unpaid likelihood denominator; VPR's semigroup proof already compares the current transform directly to the linear residual.

Define \(\delta_{h,R}=-\kappa_4(X_{h,R})/(2V_{h,R}^2)\) whenever \(V_{h,R}>0\), which holds on the scale tail for each of our nonzero targets. The elementary source deficit comparison is also valid:
\[
 0\le\delta_{h,R}
 \le C_h^4(V_{w,R}/V_{h,R})^2\delta_{w,R}.
 \tag{COT9}
\]
It follows from entrywise nonnegativity of the negative fourth Ursell kernel, with repetitions retained. The continuum covariance limits below give \(V_{h,R}/S_R\to V_\kappa(h,h)>0\), so every one of these normalized deficits tends to zero along the same subsequence. This is a useful consistency check; COT5 uses the original unnormalized budget and does not require a new source-dependent SQ selection.

For completeness COT5 extends to every fixed finite strength before any hard limit. Put \(q_b=w_R/\lambda_R\), \(K_b=\sqrt{q_b}G\sqrt{q_b}\), \(u_h=h_R/\sqrt{q_b}\), \(v_h=K_b^{1/2}u_h\), and
\(B_R=K_b^{1/2}\operatorname{diag}(q_R/q_b)K_b^{1/2}\).
These are well-defined at fixed \(R\), \(\|B_R\|=1\), and \(\|v_h\|^2=V_{h,R}\). The spectral measure of \(B_R\) at \(v_h\), divided by \(S_R\), is a finite positive measure on \([0,1]\). Its total mass equals \(V_{h,R}/S_R\), uniformly bounded by Gaussian source domination. The current measure
\((V_{h,R}/S_R)\operatorname{Law}_{\mathcal Q_h}(Z_R)\)
has the same total mass and, by the exact one-visit identity, first moment
\(\langle v_h,B_Rv_h\rangle/S_R\le V_{h,R}/S_R\).
It is therefore tight as a finite measure. On any joint weak subsequence, COT5 identifies its Laplace transform on \(0<t<t_0\) with \(\int(1+t\beta)^{-1}\eta(d\beta)\), where \(\eta\) is the limiting spectral measure. This is itself a Laplace transform: for \(\beta>0\), use an exponential variable of mean \(\beta\), and at \(\beta=0\) use the zero variable. Thus it is the spectral exponential mixture, with its possible zero atom retained. Analyticity on \(t>0\) and Laplace uniqueness extend the equality to all positive \(t\). Uniform first-moment bounds give equicontinuity on each fixed time interval. The usual subsequence contradiction proves
\[
 \sup_{0\le t\le T}
 {|\Psi_R(h,h;t)-L_R(h_R,h_R;t)|\over S_R}\longrightarrow0
 \quad(T<\infty;\ h=f,g,f+g).
 \tag{COT10}
\]
Using finite measures here avoids imposing a lower source variance inside a descendant. It does not assert a comparison uniform as \(T\to\infty\).

Both unnormalized forms are quadratic in their target coefficients and use the same rates, so
\(2L_R(f_R,g_R;t)=L_R(f_R+g_R,f_R+g_R;t)-L_R(f_R,f_R;t)-L_R(g_R,g_R;t)\),
and the identical polarization formula holds for \(\Psi_R\). Thus COT10 gives
\((L_R(f_R,g_R;t)-\Psi_R(f,g;t))/S_R\to0\), uniformly on every fixed compact time interval. Polarized errors need not be assigned a sign. The cross law itself is positive by COT3.


## Common kernel, source response and the exact cross normalization

Let \(a(y)=e^{-|y|^2/2}\), \(s=\sqrt a\). NKO uses the isometry \(J_R\xi=R\xi_i\) on a plane cell of area \(R^{-2}\). Its operator theorem is
\[
 \theta_R={R\Lambda_R\over\lambda_R}\to\theta>0,\qquad
 \mathcal K_R=J_RK_R^PJ_R^*\to
 K,\qquad K(x,y)={s(x)\kappa_P(x-y)s(y)\over\theta}
 \quad\hbox{in operator norm}.
 \tag{COT11}
\]
No operator in COT11 depends on \(f\). Extend only the source pairing:
\[
 b_h(y)=\int\kappa((0,y)-u)h(u)\,du,\qquad
 {\mathcal h}_{h,R}
 =J_R{\sqrt{q_R}F_{h,R}\over\sqrt{S_R}}
 ={s_R\,b_{h,R}\over\sqrt{\theta_R}}
 \longrightarrow h_h={s\,b_h\over\sqrt\theta}
 \quad\hbox{strongly in }L^2(\mathbb R^2).
 \tag{COT12}
\]
Here \(b_{h,R}\) is cell-constant with value \(F_{h,R}((0,i))/\lambda_R\), and \(s_R\) is cell-constant with value \(\sqrt{a_R((0,i))}\) on the same cell. Also \(\kappa_P(y)=\kappa((0,y))\). The equality of coefficients follows from \(R\lambda_R/\sqrt{\Lambda_RS_R}=\theta_R^{-1/2}\). On compact plane sets the supports of all three targets stay a positive normal distance away, so off-diagonal uniform kernel convergence and ordinary Riemann sums give convergence of \(b_{h,R}\). Globally \(0\le b_{h,R}\le C_h\) follows from \(F_{h,R}\le C_hG w_R\le C_h\lambda_R\). Gaussian tails of \(s_R\) therefore prove strong convergence. No source-dependent plane calibration and no singular plane contact term occurs.

Write \(V_\kappa(h,h)=\iint h(u)h(v)\kappa(u-v)\,du\,dv\). The bulk diagonal budget of NKO gives \(V_{h,R}/S_R\to V_\kappa(h,h)\); its \(O(\varepsilon^{3/2})\) near-diagonal contribution includes all self-sites. The reflected cross support is separated, so direct off-diagonal Riemann convergence gives
\[
 {C_R(f_R,g_R)\over S_R}\longrightarrow
 \mathcal R_\kappa(f,f):=\iint f(u)f(v)\kappa(u-\vartheta v)\,du\,dv>0.
 \qquad b_g=b_f,\quad h_g=h_f .
 \tag{COT13}
\]
The last equalities hold already on the lattice by plane reflection. Positivity follows from the nonzero positive Stieltjes kernel and the nonnegative nonzero sources. These limits also verify the source variance assertion used after COT9. The normalized microscopic smooth spin source is \(\sum f_R\sigma/\sqrt{R^3\lambda_R}\), equivalently \(\sqrt{R^3/\lambda_R}\sum R^{-3}f_R\sigma\); this matches the earlier HPS convention.

Combining COT10–COT13 with bounded resolvent continuity gives
\[
 E_{\mathcal Q_R^{fg}}e^{-tZ_R}
 \longrightarrow
 \mathcal H_{\kappa,f}(t)
 =1-\frac{t\langle h_f,(I+tK)^{-1}h_f\rangle}
               {\mathcal R_\kappa(f,f)}
 \qquad(0\le t<\infty).
 \tag{COT14}
\]
There is one cross covariance in the denominator, not \(V_f\), \(V_w\), or twice that covariance. The factor two in polarization has canceled. At \(t=0\) this is one. The polarized one-visit identity gives \(E_{\mathcal Q_R^{fg}}Z_R=F_{f,R}^{\mathsf T}q_RF_{g,R}/C_R(f_R,g_R)\). The bounds \(F_{h,R}\le C_h\lambda_R\), \(\sum_Pq_R=O(R^3/\lambda_R)\), and COT13 make these means uniformly bounded, giving tightness of \(Z_R\); equivalently the limit transform is continuous at zero. Laplace uniqueness identifies a single limiting law \(Z_{\kappa,f}\) along the entire chosen kernel subsequence. No new subsequence is selected for each \(t\).

The same proof works for any one fixed bounded nonnegative continuous plane potential \(u\), with rates \(q_Ru(i/R)\). The row bound is multiplied by at most \(\|u\|_\infty\), and the descendant square budget by at most its square; the same Gaussian plane envelope controls the signed resolvent. Spectral supports are then in \([0,\|u\|_\infty]\). NKO's compact-operator/multiplication convergence gives the cross Laplace functional
\(1-\mathcal R_\kappa(f,f)^{-1}
\langle\sqrt u h_f,(I+\sqrt uK\sqrt u)^{-1}\sqrt u h_f\rangle\).
This is a fixed-potential conclusion on the same source law, not an inference obtained by relabeling NPM's Gaussian endpoint source.

## Hard limit, the full plane class and strict spectral mass variance

Use the Fourier convention \(\widehat z(p)=\int e^{-ip\cdot y}z(y)\,dy\), with inverse factor \((2\pi)^{-2}\). Define
\(A_f(p,\lambda)=\int f(u)e^{-u_1a_\lambda(p)}e^{ip\cdot u_\parallel}\,du\).
The elementary normal Fourier integral is \(\pi e^{-a|u_1|}/a\); therefore
\[
 \begin{split}
 b_f(y)&=\int e^{ip\cdot y}\ell_f(p)\,dp,\qquad
       \ell_f(p)=m(p)\overline{E_{\omega_p}A_f(p,\lambda)},\\
 \mathcal R_\kappa(f,f)&=\int m(p)E_{\omega_p}|A_f(p,\lambda)|^2\,dp,\\
 \mathcal J_\kappa(f,f)&=\int {|\ell_f(p)|^2\over m(p)}\,dp,\qquad
 \mathcal D_\kappa(f,f)=\mathcal R_\kappa(f,f)-\mathcal J_\kappa(f,f)
       =\int m(p)\operatorname{Var}_{\omega_p}(A_f(p,\lambda))\,dp .
 \end{split}\tag{COT15}
\]
These are SMR's actual full-plane functionals. Since
\(|A_f(p,\lambda)|\le\|f\|_1e^{-d|p|}\) and
\(\int m(p)e^{-2d|p|}dp<\infty\), the reflected double-source integrals, complex Fourier exchanges and mass integrations are absolutely justified. The corresponding \(e^{-d|p|}\) bound also makes \(\ell_f\) integrable. COT2 includes the factor \(\pi\); no normalized Fourier density or additional \(2\pi\) factor is substituted.

Here the full hard-plane norm is genuinely identified, not just bounded using finite observers. For real \(z\in C_c^\infty(\mathbb R^2)\), plane variance is \(\int m|\widehat z|^2\), and its pairing with the source is \(\int \ell_f\overline{\widehat z}\). Fourier transforms of this real class are dense in the Hermitian-symmetric subspace of \(L^2(m\,dp)\). Indeed an annihilator gives the tempered distribution \(m u\) by Cauchy–Schwarz and the polynomially integrable bound on \(m\); its inverse Fourier transform vanishes on every compact smooth test, so \(mu=0\). This proves density without truncating to a finite plane class. Riesz representation thus gives squared functional norm \(\mathcal J_\kappa\).

Under \(z=s\xi/\sqrt\theta\), the same variance and pairing are \(\langle\xi,K\xi\rangle\) and \(\langle h_f,\xi\rangle\). Multiplication and division by the positive smooth \(s\) preserve compact smooth supports. Their density in \(L^2\), boundedness of \(K\) and \(h_f\in L^2\) identify the full variational supremum, giving
\(\|K^{-1/2}h_f\|^2=\mathcal J_\kappa(f,f)\).
This is the minimal finite-energy inverse-square-root solution on \((\ker K)^\perp\), not an assertion that \(K^{-1}h_f\) exists. Spectral monotone convergence in COT14 now proves
\[
 P\{Z_{\kappa,f}=0\}
 =\lim_{t\to\infty}\mathcal H_{\kappa,f}(t)
 ={\,\mathcal D_\kappa(f,f)\over\mathcal R_\kappa(f,f)}=:d_{\kappa,f}.
 \qquad
 \lim_{t\to\infty}\lim_R E_{\mathcal Q_R^{fg}}e^{-tZ_R}=d_{\kappa,f},
 \quad
 \lim_R\lim_{t\to\infty}E_{\mathcal Q_R^{fg}}e^{-tZ_R}=0 .
 \tag{COT16}
\]
The first limit order is essential. This does not assert convergence of prelimit zero-atom probabilities, which are all zero, or a uniform bound on small positive plane mass.

If \(\rho\) is not supported at one mass, choose two disjoint compact mass intervals \(I_1<I_2\), each of positive finite \(\rho\)-mass. At \(p=0\),
\(A_f(0,\lambda)=\int f(u)e^{-u_1\sqrt\lambda}du\)
is real and strictly decreasing in \(\lambda\). Its difference between these separated compact intervals has a strictly positive minimum. Uniform continuity keeps the absolute difference positive for all sufficiently small \(p\). Integrate the pairwise variance formula
\(\frac12E_{\omega_p\otimes\omega_p}|A_f(p,\lambda)-A_f(p,\lambda')|^2\)
over a small annulus separated from \(p=0\). Both intervals have positive \(\omega_p\)-mass there and \(0<m(p)<\infty\), so \(\mathcal D_\kappa(f,f)>0\). Also \(b_f>0\), hence \(h_f\ne0\) and \(\mathcal J_\kappa(f,f)>0\). Therefore \(0<d_{\kappa,f}<1\) for every fixed source admitted here. If \(\rho\) is one mass, the variance in COT15 is identically zero and \(d_{\kappa,f}=0\). No result here excludes that actual-kernel possibility.

The argument establishes a necessary cross-section law on a hypothetical original Gaussian-deficit-zero branch. It does not prove that such a branch exists, remove the single-mass exception, supply uniform small-positive-section control, interchange mesh and hard strength, or close the nonlinear CP/field-law problem.


## Native transfer and forced thin sections

Let \(\mathcal Q_R^w\) be the original full Gaussian marked-current law: its ordered endpoints have probability \(w_R(a)w_R(b)G(a,b)/V_{w,R}\), followed by the unchanged sourced-plus-vacuum current kernel used in COT3. Marks are retained in both probability spaces. Since \(f_R,g_R\le C_fw_R\), cancellation of that common conditional current kernel gives
\[
 \frac{d\mathcal Q_R^{fg}}{d\mathcal Q_R^w}(a,b,\omega)
 =\frac{f_R(a)g_R(b)}{w_R(a)w_R(b)}
       \frac{V_{w,R}}{C_R(f_R,g_R)}
 \le C_f^2\frac{V_{w,R}}{C_R(f_R,g_R)}.
 \tag{COT17}
\]
Every Gaussian endpoint weight is positive. Pairs outside the support of \(f_R\otimes g_R\) have zero cross density; no reverse absolute-continuity assertion is made. The formula uses ordered positive-side/negative-side marks without an orientation factor two.

The already identified limits \(V_{w,R}/S_R\to v_\kappa>0\) and \(C_R(f_R,g_R)/S_R\to\mathcal R_\kappa(f,f)>0\) give a finite \(D\ge1\) bounding the right side on the selected sequence's tail. Here \(v_\kappa=V_\kappa(w,w)\), \(w(x)=e^{-|x|^2/2}\). The constant \(D\) may depend on the chosen kernel and source; no bound uniform over all possible kernels is asserted. This is a one-way change of endpoint weights with the same current kernel.

Choose \(K_f<\infty\) with \(\operatorname{supp}f\subset\{x_1\ge d,\ |x|\le K_f\}\). With physical endpoints denoted \(A^+,A^-\), set
\[
 E_R^{\rm cross}
 =\{A_1^+\ge dR,\ A_1^-\le-dR,\
                    |A^+|,|A^-|\le K_fR\}.
 \tag{COT18}
\]
The cross law gives this event probability one. The distinct physical sources are connected by a positive nearest-neighbor path in the first sourced current, hence in the augmented component \(C\). At each fixed \(R\), the path meets \(P\), where \(q_R\) is strictly positive. Thus
\[
 \mathcal Q_R^{fg}(Z_R>0)=1,\qquad
 \lim_{t\to\infty}E_{\mathcal Q_R^{fg}}e^{-tZ_R}=0.
 \tag{COT19}
\]
Free-volume completion has already been taken at fixed \(R\). Neither an infinite partition function nor an exchange with the scale limit is used.

By COT14–COT16, \(Z_R\) under \(\mathcal Q_R^{fg}\) converges weakly to \(Z_{\kappa,f}\), with zero atom \(d_{\kappa,f}\). For every \(\epsilon>0\), the interval \([0,\epsilon)\) is open relative to \([0,\infty)\), so Portmanteau and COT19 give
\[
 \liminf_{R\to\infty}
 \mathcal Q_R^{fg}(0<Z_R<\epsilon)
 \ge P(Z_{\kappa,f}<\epsilon)
 \ge d_{\kappa,f}.
 \tag{COT20}
\]
No continuity of the limiting distribution at \(\epsilon\) is needed. Combining COT17–COT20 proves the actual original-law statement
\[
 \boxed{\quad
 \lim_{\epsilon\downarrow0}\liminf_{R\to\infty}
 \mathcal Q_R^w(E_R^{\rm cross},\ 0<Z_R<\epsilon)
 \ge \frac{d_{\kappa,f}}{D}.
 \quad}
 \tag{COT21}
\]
On a deficit-zero non-single-mass branch, an original-law event of fixed positive probability must have a crossing section with arbitrarily small natural mass. This is a necessary property of that hypothetical branch, not a contradiction. If the spectral measure is one mass, \(d_{\kappa,f}=0\) and this positive conclusion is absent.

There is also a slow diagonal version: some deterministic \(\epsilon_R\downarrow0\) along the selected sequence satisfies
\(\mathcal Q_R^w(E_R^{\rm cross},0<Z_R<\epsilon_R)\ge d_{\kappa,f}/(2D)\) eventually. Apply the liminf bound successively at \(\epsilon=1/n\), choose increasing tail indices where the probability exceeds \(d_{\kappa,f}/(2D)\), and increase \(n\) only at those indices. This gives no prescribed decay rate.

## Intersecting with the actual rich-section theorem

Adopt P333 RLS with its stated original Gaussian source, complete augmented component \(C\) and same SQ. To avoid confusion with the reflected endpoint source \(g\), write the Gaussian normal profile as \(\gamma_R(s)=e^{-s^2/(2R^2)}\), the tangential profile as \(\zeta_R(u)=e^{-|u|^2/(2R^2)}\), and \(p_R(s)=\gamma_R(s)/\sum_j\gamma_R(j)\). Then
\[
 m_R(s)=\sum_{u:(s,u)\in C}\frac{\zeta_R(u)}{\Lambda_R},
 \qquad
 \rho_{\alpha,R}=\sum_s p_R(s)(1-e^{-\alpha m_R(s)}).
 \tag{COT22}
\]
The RLS symbol \(\lambda_{G,R}\) is exactly our \(\Lambda_R\). In particular \(m_R(0)=Z_R\). RLS19–20 gives, for every fixed \(\alpha>0\), with constants uniform on the inherited SQ,
\[
 E_{\mathcal Q_R^w}(1-\rho_{\alpha,R})^M
 \le\frac{D_*(1+\alpha^{-1})}{M}\quad(M\ge1),
 \qquad
 \mathcal Q_R^w(\rho_{\alpha,R}\le c)
 \le L_\alpha c,\quad
 L_\alpha=8D_*(1+\alpha^{-1}).
 \tag{COT23}
\]
The moments refer to the same original \(C\) as \(M\) varies; the independent \(M\)-plane observation experiment proves them. To see that every joint subsequential limit \(\rho_\alpha\) is positive almost surely, first pass each bounded continuous fixed-\(M\) function and then let \(M\to\infty\). The limiting zero-atom probability is at most \(D_*(1+\alpha^{-1})/M\) for every \(M\), hence zero. This paid conclusion concerns the random-layer average and is compatible with a zero atom for \(Z_{\kappa,f}\).

For the positive conclusions in the rest of this section assume that \(\rho\) is not one mass, so \(0<d_{\kappa,f}<1\). Choose \(c=d_{\kappa,f}/(2DL_\alpha)\). COT21 and the union bound yield
\[
 \lim_{\epsilon\downarrow0}\liminf_R
 \mathcal Q_R^w(E_R^{\rm cross},\ 0<Z_R<\epsilon,\
                         \rho_{\alpha,R}>c)
 \ge\frac{d_{\kappa,f}}{2D}.
 \tag{COT24}
\]
No independence is asserted between the endpoint event, the thin section and the rich profile.

The geometric RLS22 states that for every \(0<\xi<1\), constants \(K_\xi,c_\xi>0\) exist such that
\[
 \mathcal Q_R^w(\mathcal A_R^\xi)\ge1-\xi,\qquad
 \mathcal A_R^\xi=
 \left\{\#\left\{s:|s|\le K_\xi R,\
       \sum_{u:(s,u)\in C}\zeta_R(u)\ge c_\xi\Lambda_R\right\}
       \ge c_\xi R\right\}.
 \tag{COT25}
\]
Here is a direct reconstruction from COT23. Choose \(c>0\) with \(L_1c\le\xi\), then \(K\) with the deterministic Gaussian layer tail
\(\sum_{|s|>KR}p_R(s)\le c/2\) on the SQ tail. On \(\rho_{1,R}>c\), the clipped contribution within this window exceeds \(c/2\). Layers with \(m_R(s)\le c/4\) contribute at most \(c/4\) in total. The remaining layers therefore carry \(p_R\)-mass at least \(c/4\). The Gaussian bound \(\sup_sp_R(s)\le C/R\) forces at least \(cR/(4C)\) such layers, each with weighted mass greater than \((c/4)\Lambda_R\). Decrease \(c_\xi\) and increase \(K_\xi\) if needed. This is the credited RLS many-section mechanism with its finite-window constants made explicit.

No component is conditioned on this event or reweighted by its sections. Choose \(\xi=d_{\kappa,f}/(2D)\); COT21 and subtraction of the exceptional probability prove
\[
 \boxed{\quad
 \lim_{\epsilon\downarrow0}\liminf_R
 \mathcal Q_R^w(E_R^{\rm cross},\ 0<Z_R<\epsilon,\
                                      \mathcal A_R^\xi)
 \ge\frac{d_{\kappa,f}}{2D}>0.
 \quad}
 \tag{COT26}
\]
For \(\epsilon<c_\xi\), the distinguished zero plane cannot be one of the rich sections. As in RLS22, there is no fixed transverse localization assertion. This concerns the complete augmented \(C\); it gives no lower bound for the first-current positive component \(T\) or odd component \(S\) by reversing their inclusions.

## The precise missing upper bound and the limit order

For every nonnegative random variable \(Z_R\) and \(\epsilon,t>0\),
\[
 E e^{-tZ_R}
 \le P(Z_R=0)+P(0<Z_R\le\epsilon)+e^{-t\epsilon}.
 \tag{COT27}
\]
The first term is zero under the cross law at every \(R\). A uniform small-section estimate
\[
 \lim_{\epsilon\downarrow0}\limsup_R
 \mathcal Q_R^{fg}(0<Z_R\le\epsilon)=0
 \tag{COT28}
\]
would contradict the positive atom \(d_{\kappa,f}\). An actual estimate \(C\epsilon^\beta+o_R(1)\) for fixed small \(\epsilon\), or a uniform negative moment of this cross-law \(Z_R\), would suffice. None is proved here. RLS controls small mass and negative moments of \(\rho_{\alpha,R}\), not those of \(Z_R\) or an endpoint-selected section.

At fixed \(R\), crossing gives only strict positivity. A crossing vertex within tangential Euclidean distance \(KR\) contributes at least \(e^{-K^2/2}/\Lambda_R\). The inherited same-SQ bound \(\Lambda_R\asymp\lambda_R/R\ge c\sqrt R\) tends to infinity, so this deterministic lower bound vanishes. Outside a spatial cutoff the Gaussian weight can be smaller. Consequently the two legitimate orders are
\[
 \lim_R\lim_{t\to\infty}E_{\mathcal Q_R^{fg}}e^{-tZ_R}=0,
 \qquad
 \lim_{t\to\infty}\lim_R E_{\mathcal Q_R^{fg}}e^{-tZ_R}
 =d_{\kappa,f}.
 \tag{COT29}
\]
They differ on the stated hypothetical branch without any contradiction in limits.

For the original full Gaussian law, even an analogue of COT28 would only identify its limiting zero atom with the subsequential limit of its actual avoidance probabilities. That endpoint prior does not force crossing a fixed plane. This is why the exact cross-source construction and its positive normalizer matter.

An endpoint-dependent random middle plane also differs from RLS's independent Gaussian layers. Translating to it changes the source in a mark-dependent way. This proof uses one deterministic plane and preserves its calibration. RLS's window estimator retains the omitted-source error \(\eta_I=\operatorname{Var}(X-X_I)/V\); narrowing a layer interval around a putative thin section does not make this error small. Enlarging it enough to approximate the full Gaussian again includes other rich sections. None of those operations pays COT28.

The missing cost can be isolated exactly:
\[
 \mathcal Q_R^w(E_R^{\rm cross},Z_R\le\epsilon)
 \le L_\alpha c+
 \mathcal Q_R^w(E_R^{\rm cross},Z_R\le\epsilon,\
                                  \rho_{\alpha,R}>c).
 \tag{COT30}
\]
RLS pays the first term. COT24 says the second must remain positive on the deficit-zero non-single-mass branch. A future upper bound must concern this same original-law event with the same source and occupation normalization. HPC's microscopic hard-linear energy continuity is a different statement and cannot substitute for it.

## Geometric diagnostics, not probability-law counterexamples

The next construction explains why connectivity and all-\(M\) RLS inequalities alone do not prove COT28. It is not an original Ising-law counterexample, is not assigned any uniform original probability, and is not asserted to satisfy all NPM intensity or energy conditions.

The upper calibration used in this diagnostic is also paid. HPC7–10 gives the actual critical Fourier density \(0\le S_c(k)\le C/\mathfrak e(k)\), with \(\mathfrak e(k)\asymp|k|^2\) on the Brillouin cube, and \(\lambda_R=\int\widehat w_RS_c\,d\bar k\). The Gaussian Poisson formula bounds \(\widehat w_R(k)\le CR^3e^{-cR^2|k|^2}\) there. Radial integration then gives \(\lambda_R\le CR^2\), hence \(\Lambda_R\le CR\) by the already adopted plane calibration. This uses the real critical spectral density, not a pointwise Fourier-to-correlation inference.

Choose \(b>0\) small and \(K\) large so that \(p_R\{bR<|s|\le KR\}\ge3/4\) eventually. Let \(U_R\) be a connected tangential patch containing \(0\) with natural weighted mass at least two. Since \(c\sqrt R\le\Lambda_R\le CR\), a square with \(O(\Lambda_R)\) sites and radius \(O(\sqrt{\Lambda_R})=o(R)\) suffices. Set
\[
 \widetilde C_R=\{(s,0):|s|\le KR\}\ \cup\
 \{(s,u):bR<|s|\le KR,\ u\in U_R\}.
 \tag{COT31}
\]
This finite set is nearest-neighbor connected. Choose opposite-side endpoints strictly inside \((-bR,bR)\). Every layer between them has only its corridor point; its mass is \(1/\Lambda_R\to0\), including the zero plane and any random plane chosen between these endpoints.

Yet \(\rho_{\alpha,R}\ge(3/4)(1-e^{-2\alpha})\). For \(0<\alpha\le1\), concavity bounds this below by \(c\alpha\); for \(\alpha\ge1\), it is at least \(c\), where \(c=(3/4)(1-e^{-2})>1/2>1/e\). Therefore for all positive integers \(M\) and all \(\alpha>0\),
\[
 M(1-\rho_{\alpha,R})^M
 \le M e^{-M\rho_{\alpha,R}}
 \le(e\rho_{\alpha,R})^{-1}
 \le1+\alpha^{-1}.
 \tag{COT32}
\]
Even the entire all-\(M\), all-\(\alpha\) numerical bound with \(D_*=1\) is compatible with a vanishing forced middle section at this geometric level. In contrast, COT26 is a necessary event under the original law after the source proof; it does not assert that this particular set is typical.

More generally, a fixed finite number of pieces in a fixed macroscopic box can be joined using \(O(R)\) sites of nearest-neighbor paths. For a prespecified fixed finite family of parallel planes, do tangential travel on unobserved levels and monotone normal travel, so each observed plane receives only \(O(1)\) new sites. Its added natural mass is \(O(\Lambda_R^{-1})\). The added random-layer clipped average is \(O(\alpha/\Lambda_R)\), since \(\sup_sp_R(s)=O(R^{-1})\) and the total added section mass is \(O(R/\Lambda_R)\). Under the bulk Gaussian rate \(q_b=w_R/\lambda_R\), total connector mass is at most \(O(R/\lambda_R)=O(R^{-1/2})\) on the same SQ. Fixed bounded plane potentials and strengths change their joint Laplace integrand by at most a constant times the added weighted mass, hence by a quantity tending to zero.

This is a geometric perturbation estimate, not an operation on the actual current law. It explains why weak occupation convergence and fixed-profile Laplace functions need not retain nearest-neighbor connectivity. Actual probability control of negligible-mass connectors or a stronger topology-to-mass theorem remains necessary.

## Attribution, scope and next mathematical input

Hpc_author_sanity developed the new source extension, common normalization, polarization and cross occupation identification after completing its separate independent SMR review. That earlier review is not an independent review of this new manuscript. Batch71_recovery supplied the original-law density transfer, the small-section and limit-order diagnosis, the RLS rich-section intersection and geometric calibration. Root supplied the direction and source/SMR interface suggestions as a mathematical contributor. These roles are author-side; a new nonauthor review of the complete frozen manuscript is required.

The NPM/VPR/HS/OP/NKO/HPC/HPS and SMR inputs retain their authors and theorem scopes. P333 RLS supplies the original random-layer recovery and rich-section theorem. Reading these sources or their reviews creates no new independent vote on them. No other unit is modified. No mathematical enumerator, simulation or critical numerical fit is a premise.

The theorem assumes the original full-Gaussian deficit tends to zero along the same SQ kernel subsequence and the tangent spectral measure has more than one mass. It forces a positive-probability thin section together with globally rich sections in the unchanged original law, without proving that event impossible. The single-mass Coulomb/Yukawa alternative remains outside the positive conclusion. No scale-independent Binder-deficit floor, pure-power full-real-mesh field limit, full Schwartz-moment convergence or complete conformal covariance follows.

## Exact source identity and reading ledger

All objects below are existing immutable blobs in TheorySwampland/ising-model. Hpc_author_sanity freshly fetched and independently recomputed bytes, literal LF, SHA-256 and Git identities for NPM, HS, OP, VW, VPR and NKO. Its actual reading is listed separately from batch71_recovery's. No new external primary-paper audit, graph enumeration, simulation or proof program was performed. Hpc_author_sanity's one oversized combined read-only hash command exceeded the shell argument limit; separate read-only hash commands succeeded. No object or local file was written for this manuscript.

| Source and exact Git blob | B / LF; SHA-256 | Actual reading and role |
|---|---|---|
| NPM canonical 2b249ccc73fcafde0c29a4ff00b9e5a721e856c4, work/natural-plane-occupation-measures.md | 31057 /275; 67ddb8b467fd0076288a76622805cd14742ba9494510cff122f04cd301e97e12 | Hpc_author_sanity complete 1–275. Batch71_recovery fresh 1–120. Gaussian endpoint-source scope retained. |
| HS canonical 89f4a6b2e87f5dba506a8d675fbd7e40c6a9ecc4, work/plane-heavy-source-and-hermite-obstruction.md | 29481 /301; 526eaf769b7a346910dee57761d62a3225cd4bac799d3fdd280aa24626d82be8 | Hpc_author_sanity complete 1–301; actual PH1–PH21. Positive-source deficit/source-rate distinction credited; warned-against matched-density extension not used. |
| OP canonical ee24cb9e12350e440852fe6e045462b85e7a5ab5, work/bounded-precision-occupation-spectral-mixtures.md | 34951 /313; c68926d8281fa4637ccd724d2102a17cd93337c51c586846069017acf705a971 | Hpc_author_sanity complete 1–313. Common-rate algebra/continuation; bounded bulk-height theorem not applied to order-R plane height. |
| P333 VPR canonical 0c5c441ae96188888a8000d45ad13448e403a041, work/natural-plane-deletion-resolvent-and-actual-output.md | 39256 /544; a1df17f210d4a8b6181ae05dcbb3caa6509816556f8281a788b195d98b743143 | Hpc_author_sanity complete 1–544; batch71_recovery fresh 146–500. Source extension reconstructs VPR11–26 and finite-strength continuation. Banner correcting FP16 to FP18 and visit references is retained. Separate review/audit not freshly read for this new source proof; no new full DS/ID/NW/CLK/NP ancestor audit claimed. |
| VW canonical 9a7071ed0225d4ee39f42c1102b3600a21eb7515, work/natural-plane-cubic-wasserstein-completion.md | 32594 /286; 28560f52030009ef9b3a0ef7c5a04b46b25750a9e6a57308427775bd5bf00116 | Hpc_author_sanity selected 1–150,256–286. Gaussian profile and source/operator scope; full cubic proof not newly read or needed, no changed-source cubic endpoint presumed. |
| NKO raw 289a30a9b01987abd15db3f4216cf16065d5cbc7 | 34687 /373; bcb636849fb395d3489efc8fc4e0c82a453946c44a49a322d6b4799a6bb2dfac | Hpc_author_sanity complete 1–373; batch71_recovery freshly re-read 1–112 at 22:11:42 UTC after full-object identity verification and is its earlier author, not a new independent reviewer. This exact mathematical body supplies the common subsequence, diagonal budgets, embedding and operator convergence; the present source pairing is derived anew. |
| HPC raw a778737dc93a2e851f0cbe3b457d71b97fde5006 | 35358 /422; 834a1460be185d912b8f5c64f85b97223abeb6348f3a5ed492acdb667dc1342d | Batch71_recovery retained its own actual author body and freshly read 68–105 at 22:15:24 UTC, rechecking its full byte/hash identity. HPC7–10 supplies the actual critical infrared density and Gaussian Poisson formula for the short calibration argument; no new primary-paper audit is claimed. |
| SMR canonical 22e747dd2e6effe9fc3a6e304f91cbcc91dd39c3 | 23734 /293; ab91298f0d2e23d06e23712da8b6e928536b6eb4226f3eb916e48498ae3dc65d | Hpc_author_sanity retained its earlier complete independent read of raw 50635b7deca5d53ea8c90cd2aab58994702fc2c4 and exact canonical binding: all 21 displays/math prose unchanged; two canonical history paragraphs and complete map read. This is an adopted dependency, not review of the present new manuscript. SMR's TDC/PFI spectral input and bounded primary-reading scopes remain credited. |
| P333 RLS canonical f01bc9dac11709684ee0bc990962e7ddac299feb, work/random-natural-plane-recovery-and-section-mass.md | 25042 /289; 857bdbaf6cdca1e2cd3b18f1988258485fc8aac0fd2b0c5e387dd4bf5d4725bb | Batch71_recovery complete main 1–289. Same original full-Gaussian C, all-M clipped-layer bound and rich-section theorem adopted at their stated SQ scope. |
| P333 RLS existing review faaf10fe798d30f03d70dec68aec12cba9a3d62d | 23587 /263; a0f583d3db5d96af02e5ee2eaff90bcd5d288c16430ad91f77df197a955295d0 | Batch71_recovery selected 1–27,133–263; not a complete new review reading and not an extra review vote. |

Unless a P333 prefix is explicit, paths in the table are relative to research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/. P333 paths are relative to the corresponding unit ending 3.3.3/. Batch71_recovery's P333 RLS/VPR tree/path bindings use fixed commit dcf15c53ab9b5da2c509c1e71ac56d37c896b5ef; the raw NKO and canonical SMR are named by actual immutable content, not a guessed publication path. Source identities are byte checks, distinct from the semantic ranges.

The earlier read-only native frontier intake is actually preserved as blob fc73cbf25cab5348530c593458e65404e531e052, 42378 B /682 LF, SHA-256 843421783c0f3f9e9c62ea4ae2d696075a6e83af1ffa5a5c1686bfa9ef99f8ad. It records exact peer readings and route boundaries, not a proof premise beyond the explicitly adopted RLS theorem. The present new derivation was not inserted into that frozen intake. Hpc_author_sanity's pre-assembly author section was separately frozen in memory at 21:59:51 UTC (23195 B /251 LF, SHA-256 53173dcd5f657bd0017f617a2c3198ffa54c5169980d13ae3c3456541ffc7178, computed Git 3ae0afe562d1200a72daf74233ca16332a1b0999), with no save. This joint text edits and renumbers that author contribution; it does not claim byte identity with the child draft or count its internal check as independent review. Hpc_author_sanity subsequently checked the supplied native-chain and geometric-summary claims as a coauthor; that targeted check was not a complete read of this assembled manuscript or an independent review. Canonical history appended after the exact author freeze; all author-date and unsaved/pending-review statements in the preserved raw body describe that earlier freeze, not the subsequent actual-object state. The exact raw was subsequently saved as 6b945fb52c25b9bb6f25bc97afd670e672e38b45 and fully read back at 2026-10-08 22:16:49 UTC. Its separately actual complete raw-review prefix is b561dd1e4854cf4fa4d1c980e202ef54a35d86d9, 44435 B /228 literal LF, SHA-256 b33b6bcc0344bff5414a0f2e3ac9c9e7d81eb6d39b39397b462e2ad668aa2c52, read back at 2026-10-08 22:28:54 UTC. Canonical binding and repository path/tree/commit/ref publication are distinct later operations. No later theorem is inserted as a premise of the frozen proof.

