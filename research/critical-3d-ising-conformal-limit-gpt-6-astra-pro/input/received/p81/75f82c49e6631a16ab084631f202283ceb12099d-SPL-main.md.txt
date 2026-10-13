# All-real static pair bounds and logarithmic first-power costs

Ising 3.3.3. SPL-v1 denotes only this complete manuscript. Sole author: /root/blc_adoption_recovery. This is a new authored candidate requiring a complete nonauthor review; it carries zero independent-review votes. The earlier FPM candidate, its whole review and my actual author acceptance are unchanged. Their exact identities and the present source-reading boundaries are recorded separately. The original non-Gaussian conformal scaling-limit problem remains **OPEN**.

## 1. Result and scope

The actual inverse-source pair sum left by FPM can be estimated at every real Gaussian radius. Write \(w=w_R\), \(F=G_c*w_R\), \(\lambda_R=F(0)\), and \(V_R=\sum_a w_aF_a\), always in the prescribed original critical nearest-neighbor model. The result is
\[
 1\le\mathfrak L_R
 :=\frac1{V_R^3}\sum_{a,b}
       \frac{w_aw_bF_a^2F_b^2}{G_c(a,b)}
 \le C\left(\frac{\lambda_R^2}{R^3}
                 +\frac{\lambda_R^{3/2}}{R^2}\right)
 \le C\frac{\lambda_R^{3/2}}{R^2}\le CR,
 \qquad R\in[1,\infty).
 \tag{SPL1}
\]
All sums use the full original Gaussian. No source normalizer has been replaced by its expected asymptotic order. Constants throughout depend on the fixed original model, not on R.

For the original two-prior, sourced-plus-vacuum, ordinary-completed pool experiment, let \(X_R=W_E/\lambda_R\), let \(\rho_R\) be the actual full colored-field mass observable, and retain the original likelihood \(\xi_R\). For every separately fixed pair of real numbers \(b,c\ge0\), there is a finite \(C_{b,c}\) such that
\[
 E_{\overline P_R}[\xi_R X_R^b\rho_R^c]
 \le C_{b,c}(1+\log\mathfrak L_R)^{2b+c}
 \le C_{b,c}
       \{1+\log_+(\lambda_R^{3/2}/R^2)\}^{2b+c}
 \le C_{b,c}(1+\log R)^{2b+c}.
 \tag{SPL2}
\]
Here \(\log_+t=\max\{\log t,0\}\). The zero-order case uses \(E\xi_R\le3\). Each pair \(b,c\) is fixed before R varies; there is no assertion uniform in moment order. The density power in SPL2 is exactly one.

This is an actual all-real estimate with an explicit loss. It improves FPM22's square-root dependence on the sufficient static pair test to logarithmic dependence, using stronger already-paid unselected exponential controls. It also gives useful original-measure tail estimates at moving logarithmic thresholds. It does not prove that \(\mathfrak L_R\) or any cost diverges, and does not pay a scale-independent endpoint. No positive original J, positive response, likelihood-cap uniform integrability or conformal limit is obtained.

## 2. Original law, physical kernel and the credited interfaces

Work in the infinite free zero-field critical nearest-neighbor Ising state on \(\mathbb Z^3\), at its fixed \(0<\beta_c<\infty\). Let \(G_{ab}=G_c(b-a)=\langle\sigma_a\sigma_b\rangle\) and \(g(A)=\langle\prod_{z\in A}\sigma_z\rangle\). For every real \(R\ge1\), put
\[
 w_a=e^{-|a|_2^2/(2R^2)},\quad W_R=\sum_aw_a,\quad
 F_a=\sum_z w_zG_{az},\quad \lambda_R=F_0,\quad
 V_R=\sum_aw_aF_a,
\]
\[
 \pi_R(a,b)=\frac{w_aw_bG_{ab}}{V_R},\qquad
 P_R=\pi_R(a,b)\pi_R(x,y)P^{a\triangle b,\varnothing},
 \qquad
 \xi_R=\frac{g(a\triangle b\triangle x\triangle y)}
                 {G_{ab}G_{xy}},
 \quad 1\le\xi_R,\quad E_{P_R}\xi_R\le3 .
 \tag{SPL3}
\]
All labels are physical and ordered, including all coincidences. Source parity uses symmetric difference; it does not remove repeated positions from marked summations. Both full integer currents are retained, including positive even counts. The second current is a genuine vacuum at the starting time. Nothing here changes a later residual source or substitutes the proper four-source law. The finite measure \(\xi_R P_R\) has its actual mass, which is not normalized to one.

Use the already constructed nominal parity policy through ordinary completion, with its orders fixed before sampling. Its actual pool \(E=A\cup V(F_\beta)\) retains queried-zero endpoints and the marked vertex. The pool is not identified with a raw current component. Its construction is blind to the independent target pair, as specified in the reviewed FPM/SP contract.

Append the original CFK/SSG physical kernel: fair colors on complete raw current components, augmentation with probability \(1-e^{-2\beta_c}\) on agreement edges of the original graph, and independent fair first spins on complete augmented components, with the second spin equal to q times the first. Denote this full extension by \(\overline P_R\) and its vacuum colored-field reference by \(\mathcal B_R\). For the complete augmented components C, define
\[
 p=\tanh^2\beta_c>0,\qquad
 X_R=\frac{W_E}{\lambda_R},\qquad
 \rho_R=\frac1{V_R}\sum_C W_C^2 .
 \tag{SPL4}
\]
The original graph, full support and complete components are essential. There is no free-spin replacement on a deleted terminal graph. In particular \(\rho_R\) is not assumed measurable for the nominal parity conditioning.

The three immediate reviewed contracts used below are FPM7–8/21, GRM14–15, and CMU5. The first gives exact target-mark summation; the second gives the all-real ordinary-pool hyperbolic-cosine bound; the third gives the unselected actual field marginal. Their source statements and paired complete reviews have been personally read at the precise scopes in the ledger. No sublinear-density theorem is substituted for these contracts.

Define the original root marginal, its pair comparison and the true conditional target-likelihood mean:
\[
 \mu_R(a)=\frac{w_aF_a}{V_R},\quad
 d_{ab}=\frac{F_aF_b}{V_RG_{ab}},\quad
 \Phi_{ab}=\langle\sigma_a\sigma_bM_w^2\rangle,\quad
 r_{ab}=\frac{\Phi_{ab}}{V_RG_{ab}}.
 \tag{SPL5}
\]
For every nonnegative target-blind observable H of the generating pair, actual currents, nominal ordinary record and full physical output, the reviewed exact relation and comparison are
\[
 E_{\overline P_R}[\xi_R H]=E_{\overline P_R}[r_{ab}H],
 \quad \max\{1,d_{ab}\}\le r_{ab}\le1+2d_{ab},
 \quad \pi_R(a,b)d_{ab}=\mu_R(a)\mu_R(b),
 \quad E_{\overline P_R}d_{ab}=1,\quad
 E_{\overline P_R}d_{ab}^2=\mathfrak L_R\ge1.
 \tag{SPL6}
\]
The equality is obtained by summing the actual second prior inside the actual likelihood. The remaining sourced-current normalizer \(G_{ab}\) is retained. The comparison follows from the two lower GKS pairings and the three-pairing four-spin upper bound, including collisions. The last lower bound follows by Cauchy from the mean-one identity. Target-blindness will be used for functions of X and \(\rho\), not for an arbitrary selected density j itself.

The all-real Gaussian facts already paid in FPM24/27 are
\[
 1\le\lambda_R,\quad 1\le V_R,\quad
 0<F_a\le\lambda_R,\quad
 c_W R^3\le W_R\le C_W R^3,\quad
 V_R\ge c_GW_R\lambda_R,\quad
 \lambda_s\le(s/R)^3\lambda_R,\quad
 W_s\le(s/R)^3W_R\quad(s\ge R).
 \tag{SPL7}
\]
Here \(c_W,C_W,c_G>0\) are fixed. One can take the positive \(c_G\) stated explicitly in FPM27/SSG31. That comparison concerns the original homogeneous Gaussian convolution, not a random deleted covariance. For clarity about noninteger radii, Poisson summation gives
\(\widehat w_s(k)=(2\pi)^{3/2}s^3\sum_{\ell\in\mathbb Z^3}e^{-s^2|k+2\pi\ell|^2/2}\).
Every summand after division by \(s^3\) decreases with s. Integrating against the finite positive covariance spectral measure gives the \(\lambda\) dilation; evaluating at zero gives the W dilation. The same positivity bounds \(F_a\) by \(F_0\). For \(s\le R\), direct nonnegative summation gives \(\lambda_s\le\lambda_R\). These facts use every real radius, with no rounded-scale selector.

## 3. The actual critical two-point input

Use Duminil-Copin–Panis, *New lower bounds for the (near) critical Ising and \(\varphi^4\) models' two-point functions*, [arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2), revision 2025-01-10. Theorem 1.3 at criticality, together with the MMS and infrared statements recorded in that paper, supplies the following contract. With
\(q(n)=G_c(ne_1)\) and \(\chi_m=\sum_{|z|_\infty\le m}G_c(z)\),
\[
 q(n)\ge\frac{c}{\chi_{4n}+n\sum_{k=0}^{4n}(k+2)q(k)}
 \quad(n\ge N),\qquad
 q(n)\text{ decreases},\qquad
 G_c(z)\ge q(|z|_1),\qquad
 G_c(z)\le\frac{C}{1+|z|_\infty}.
 \tag{SPL8}
\]
The factor \(\beta_c\) is absorbed only into the fixed c. Critical sharp length is infinite, so the theorem has no upper distance cutoff here. These are statements about the prescribed critical nearest-neighbor Ising state. No existence of a critical exponent is assumed. The paper's Ising proof and the actual source-depth boundaries are recorded in the reading ledger; no fresh whole reading of its \(\varphi^4\) extension or all spectral ancestors is asserted.

The following bounds are new calculations from that contract. First, for each integer \(m\ge0\),
\[
 \sum_{k=0}^{m}(k+1)^2q(k)\le C\chi_m,
 \qquad
 S_m:=\sum_{k=0}^{m}(k+2)q(k)\le C\sqrt{\chi_m}.
 \tag{SPL9}
\]
For the first inequality group k into \(3\ell,3\ell+1,3\ell+2\). If \(|z|_\infty=\ell\), then \(|z|_1\le3\ell\), so lower MMS and monotonicity give \(G_c(z)\ge q(3\ell)\ge q(k)\). The shell has \(24\ell^2+2\) vertices for \(\ell\ge1\), and one vertex for \(\ell=0\). Thus the at most three terms in the group are bounded by a fixed constant times this shell mass. The shells used have radius at most \(\lfloor m/3\rfloor\le m\); an incomplete last group causes no problem. This proves the first assertion, also for \(m=0,1,2\).

For the second assertion, the infrared part of SPL8 gives \((k+2)q(k)\le C\). Put \(K_m=\lfloor\sqrt{\chi_m}\rfloor\), which is at least one because \(\chi_m\ge1\). If \(K_m\ge m\), sum this bound over at most \(m+1\le K_m+1\le2\sqrt{\chi_m}\) terms. If \(K_m<m\), the part \(k\le K_m\) has that same upper bound, while
\(\sum_{k>K_m}(k+2)q(k)\le 2(K_m+1)^{-1}\sum_{k\le m}(k+1)^2q(k)\le C\chi_m/(K_m+1)\le C\sqrt{\chi_m}\).
This proves both statements without a power-law ansatz for q.

Substituting SPL9 into SPL8, and treating the finitely many missing n by the original positive path bound, yields
\[
 q(n)^{-1}\le C\{\chi_{4n}+n\sqrt{\chi_{4n}}\}
 \quad\text{for every integer }n\ge0.
 \tag{SPL10}
\]
For \(1\le n<N\), \(q(n)\ge(\tanh\beta_c)^n>0\), so a single finite constant suffices. For \(n=0\), \(q(0)=\chi_0=1\), and the formula is immediate. This short-distance completion does not change the model.

The infrared bound also gives the elementary original Gaussian upper bound
\[
 \lambda_R\le C\sum_{n\ge0}(n+1)e^{-n^2/(2R^2)}
             \le CR^2,\qquad R\ge1.
 \tag{SPL11}
\]
Indeed the shell of \(\ell^\infty\)-radius n has at most \(C(n+1)^2\) sites and each Gaussian weight is at most \(e^{-n^2/(2R^2)}\). Comparison of the last nonnegative sum with its Gaussian integral, or grouping n into intervals of length between R and R+1, gives its \(CR^2\) bound uniformly for real \(R\ge1\). This uses no continuum scaling limit.

## 4. Paying the original Gaussian pair sum

For every integer \(n\ge1\), the Gaussian of radius \(4n\) is at least \(e^{-3/2}\) on the box of that radius. Comparison with SPL7 therefore gives, at every original real R,
\[
 \chi_{4n}\le e^{3/2}\lambda_{4n}
 \le C\lambda_R(1+n/R)^3,\qquad
 \chi_0=1\le\lambda_R.
 \tag{SPL12}
\]
If \(4n\le R\), the middle comparison is monotonicity; if \(4n>R\), it is the real-radius Fourier dilation. This is a deterministic comparison of Gaussian sums. The experiment and its source remain at R.

Applying lower MMS with \(n=|a-b|_1\) to SPL10 and then SPL12 gives the actual denominator bound
\[
 \frac1{G_{ab}}\le C\left\{
   \lambda_R(1+n/R)^3
    +n\sqrt{\lambda_R}(1+n/R)^{3/2}\right\},
 \qquad n=|a-b|_1,
 \tag{SPL13}
\]
including the diagonal. This is the only insertion used to pay the remaining original \(1/G_{ab}\).

For completeness, the full Gaussian product has every fixed scaled displacement moment:
\[
 \frac1{W_R^2}\sum_{a,b}w_aw_b
          (1+|a-b|_1/R)^s\le A_s<\infty,
 \qquad s\ge0\text{ fixed},\quad R\ge1.
 \tag{SPL14}
\]
To prove this, use \(|a-b|_1/R\le\sqrt3(|a|_2/R+|b|_2/R)\) and
\(1+x+y\le(1+x)(1+y)\) for \(x,y\ge0\).
For fixed s, the continuous function \((1+\sqrt3\,t)^s e^{-t^2/4}\) has a finite supremum \(D_s\) on \(t\ge0\). Thus
\(w_a(1+\sqrt3|a|_2/R)^s\le D_s w_{\sqrt2R,a}\).
The two separate sums are at most \(D_sW_{\sqrt2R}\le2^{3/2}D_sW_R\) by SPL7. Their product proves SPL14. The enlarged Gaussian here is only a deterministic summation bound.

Use \(s=3\) and \(s=5/2\) in SPL14 and the inequality
\(n(1+n/R)^{3/2}\le R(1+n/R)^{5/2}\). Equation SPL13 yields
\[
 \sum_{a,b}\frac{w_aw_b}{G_{ab}}
       \le CW_R^2(\lambda_R+R\sqrt{\lambda_R}).
 \tag{SPL15}
\]
All terms are nonnegative, and the displayed finite bound also proves the required summability. Retaining the four original F factors until their homogeneous bound is used, we get
\[
 \begin{split}
 \mathfrak L_R
 &\le \frac{C\lambda_R^4W_R^2}{V_R^3}
                  (\lambda_R+R\sqrt{\lambda_R})\\
 &\le \frac{C\lambda_R}{W_R}
                  (\lambda_R+R\sqrt{\lambda_R})\\
 &\le C\left(\frac{\lambda_R^2}{R^3}
                     +\frac{\lambda_R^{3/2}}{R^2}\right).
 \end{split}
 \tag{SPL16}
\]
The second line uses exactly \(V_R\ge c_GW_R\lambda_R\), and the third uses \(W_R\ge c_WR^3\). By SPL11, the ratio of the first last-line term to the second is \(\sqrt{\lambda_R}/R\le C\). The second term is at most CR. Together with SPL6 this proves SPL1.

As a simpler check, SPL8 and the infrared bound give \(q(n)\ge c(1+n)^{-2}\), after the same short-distance completion: both terms of its denominator are \(O((1+n)^2)\). Lower MMS and the Gaussian second displacement moment then give the weaker bound \(\mathfrak L_R\le C\lambda_R/R\le CR\). That was the first formation checkpoint. SPL16 retains more of the actual two-point input; neither bound is uniform or proves divergence. No new use of a critical exponent is hidden in either estimate.

## 5. Exponential controls in the actual unselected joint law

Suppress R again. The credited GRM14–15 contract is
\[
 B(\eta)=1+\frac13\tan^2(\eta/\sqrt2)
                   -\frac43\log\cos(\eta/\sqrt2),\qquad
 E_{\overline P}\cosh(\eta\sqrt{pX})\le B(\eta),
 \quad 0\le\eta<\pi/\sqrt2.
 \tag{SPL17}
\]
The appended physical kernel does not alter the original pool marginal. The bound concerns the whole ordinary-completed pool, after GRM's actual fixed-path complete-root passage and genuine parity-padding argument. In particular \(Ee^{\eta\sqrt{pX}}\le2B(\eta)\). This implication is the scalar inequality \(e^u\le2\cosh u\) for \(u\ge0\); it does not assume that \(e^{\eta\sqrt x}\) is convex near zero.

CMU5's full field marginal and factorial moments give, by nonnegative series and Tonelli,
\[
 (\overline P)_{q,\Omega}=\rho\,\mathcal B,\qquad
 E_{\mathcal B}\rho^k\le k!\quad(k\ge1),\qquad
 E_{\overline P}e^{s\rho}
   =E_{\mathcal B}[\rho e^{s\rho}]
   \le\sum_{k\ge0}(k+1)s^k=(1-s)^{-2},
 \quad 0\le s<1.
 \tag{SPL18}
\]
Only this field marginal is used. It is not asserted to be a density formula for hidden currents or records. No factor \(\rho\) or \(\rho^2\) is multiplied through a conditional parity-padding estimate.

Set, once for all radii,
\[
 Y=\sqrt{pX}+\rho,\qquad h=\tfrac14,\qquad
 K=\sqrt{8B(1/2)}>1 .
\]
Cauchy on the actual joint law, with no independence assumption, gives
\[
 E_{\overline P}e^{hY}
 \le\left\{E e^{\frac12\sqrt{pX}}\,
                 E e^{\rho/2}\right\}^{1/2}
 \le K,\qquad
 \overline P(Y>t)\le K e^{-t/4}\quad(t\ge0).
 \tag{SPL19}
\]
All constants are finite because \(1/2<\pi/\sqrt2\) and \(1/2<1\).

## 6. Original first power via its exact pair comparison

For this calculation only, define the analytical probability
\[
 d\nu_R=d_{ab}\,d\overline P_R,\qquad
 T_R=4\log(K\mathfrak L_R)>0 .
 \tag{SPL20}
\]
It is a probability because \(Ed_{ab}=1\). All conditional current, record and physical laws in its integrals are still the original ones. This is a derived device for estimating an integral under the true \(\overline P_R\); no new physical replacement experiment, no arbitrary weighted FK model and no target resampling is asserted.

Cauchy and SPL19 give the actual tail integral bound
\[
 \nu_R(Y>t)
  \le\min\{1,\sqrt{\mathfrak L_R}\,
                 \overline P_R(Y>t)^{1/2}\}
  \le\min\{1,\sqrt{K\mathfrak L_R}\,e^{-t/8}\},
 \qquad
 \nu_R(Y>T_R+s)\le e^{-s/8}\quad(s\ge0).
 \tag{SPL21}
\]
Here \(\mathfrak L_R\) is the original \(E_{\pi_R}d_{ab}^2\), already bounded in SPL1. It is not \(E\xi_R^2\) and is not moved outside an unproved conditional expectation.

For every fixed real \(r>0\), integrate the last nonnegative tail:
\[
 E_{\nu_R}(Y-T_R)_+^r
 \le\int_0^\infty r s^{r-1}e^{-s/8}\,ds
 =8^r\Gamma(r+1).
\]
Using \((u+v)^r\le2^{\max(r-1,0)}(u^r+v^r)\) for \(u,v\ge0\) then gives
\[
 E_{\nu_R}Y^r
 \le2^{\max(r-1,0)}
       \{T_R^r+8^r\Gamma(r+1)\},\qquad
 E_{\overline P_R}Y^r\le K4^r\Gamma(r+1).
 \tag{SPL22}
\]
The second inequality follows by integrating SPL19. These integrals are finite also for \(0<r<1\); no integer-order interpolation gap is left.

For fixed \(b,c\ge0\) with \(r=2b+c>0\), the pointwise bound
\(X^b\rho^c\le p^{-b}Y^r\) and target-blindness of \(X,\rho\) give
\[
 \begin{split}
 E_{\overline P_R}[\xi_R X^b\rho^c]
 &= E_{\overline P_R}[r_{ab}X^b\rho^c]\\
 &\le p^{-b}\{E_{\overline P_R}Y^r+2E_{\nu_R}Y^r\}\\
 &\le C_{b,c}(1+\log\mathfrak L_R)^{2b+c}.
 \end{split}
 \tag{SPL23}
\]
Constants may depend on the fixed orders and p. SPL1 gives
\(1+\log\mathfrak L_R\le C\{1+\log_+(\lambda_R^{3/2}/R^2)\}\le C(1+\log R)\).
For \(b=c=0\), use SPL3 directly. This proves SPL2 for every stated real order without taking a limit in a sublinear density exponent.

## 7. Actual weighted tails at moving thresholds

SPL6 also applies to the target-blind event \(\{Y>T_R+s\}\). Since \(\mathfrak L_R\ge1\), SPL19–21 give
\[
 E_{\overline P_R}[\xi_R1_{\{Y>T_R+s\}}]
 \le\mathfrak L_R^{-1}e^{-s/4}+2e^{-s/8}
 \le3e^{-s/8},\qquad s\ge0.
 \tag{SPL24}
\]
This bound concerns the actual finite measure \(\xi_R\overline P_R\), with its original mass. For each fixed \(b,c\ge0\), the corresponding weighted bound is
\[
 E_{\overline P_R}
    [\xi_R X_R^b\rho_R^c1_{\{Y>T_R+s\}}]
 \le C_{b,c}(1+T_R+s)^{2b+c}e^{-s/8}
 \quad(s\ge0).
 \tag{SPL25}
\]
To verify it for \(r=2b+c>0\), put \(a=T_R+s\) and integrate under the finite measure \(\xi_R\overline P_R\):
\[
 E[\xi_RY^r1_{\{Y>a\}}]
 =a^rE[\xi_R1_{\{Y>a\}}]
        +\int_a^\infty r t^{r-1}
                          E[\xi_R1_{\{Y>t\}}]\,dt.
\]
Equation SPL24 bounds this by
\(3e^{-s/8}[a^r+\int_0^\infty r(a+u)^{r-1}e^{-u/8}\,du]\).
For \(r\ge1\), the same elementary power inequality applied to \(r-1\) bounds the integral by a constant times \(a^{r-1}+1\). For \(0<r<1\), use \((a+u)^{r-1}\le a^{r-1}\le(4\log K)^{r-1}\), since \(a\ge T_R\ge4\log K>0\). In both cases the bracket is at most \(C_r(1+a)^r\). Multiply by \(p^{-b}\). For \(r=0\), SPL24 already proves the claim.

The thresholds can be chosen without observing any marks, currents or physical output. From SPL1 choose a fixed \(C_0>0\) with \(T_R\le U_R:=C_0+4\log R\) for all \(R\ge1\). The same proofs give SPL24–25 with T replaced by U. In particular the remainder of the original cost outside
\[
 \{X_R\le p^{-1}(U_R+s)^2,\quad
                       \rho_R\le U_R+s\}
 \tag{SPL26}
\]
is at most \(C_{b,c}(1+U_R+s)^{2b+c}e^{-s/8}\), because its complement implies \(Y>U_R+s\). For any admissible original precolor \(0\le j_R\le\xi_R\), both this upper bound and SPL2 hold with \(\xi_R\) replaced by \(j_R\), simply by domination. There is no attempted exact target collapse of j. No existence of a selected family of positive mass or positive response is inferred.

## 8. Actual J cost, limiting order and unresolved endpoint

The reviewed whole-kernel positivity and FPM5/CMU19 imply for every such precolor density
\[
 0\le\mathcal J_R(j)
 \le3E_{\overline P_R}[\xi_R X_R\rho_R]
 \le C(1+\log R)^3,
 \qquad
 E_{\overline P_R}[\xi_R X_R^2\rho_R^2]
 \le C(1+\log R)^6.
 \tag{SPL27}
\]
The first statement is an upper cost for the actual entire ordinary pool after averaging the original physical kernel. It neither asserts positivity bounded away from zero nor makes a fixed-colored-field signed expansion nonnegative. The second pays the opening FPM mixed order only with a sixth-power logarithmic loss. More generally, every fixed order required by a proposed remainder estimate has its explicitly stated power \(2b+c\), but that estimate must still be matched to its actual application.

All original current, ordinary-completion and complete physical-component objects used here already exist in the fixed infinite critical law through the reviewed source contracts. No new passage from cylinder convergence to complete components is made. The new pair sums use only that original G. At fixed R their sums are nonnegative and finite by SPL15–16; target summation, exponential series and tail integration are justified by Tonelli with the finite bounds subsequently shown. Repeated labels, diagonal pairs, infinite components and all queried zeros are retained. Radius variation begins only after these fixed-law statements. Neither Gaussian comparison radii nor thresholds introduce a new source or new stopping policy.

The first checkpoint's crude static estimate and the refined estimate here are finite original-model calculations, not a fixed finite-model counterexample or a numerical scaling guess. The log improvement uses the actual joint exponential controls and an exactly identified pair density; it does not infer an endpoint from \(\theta<1\). It also avoids the FPM errors of cancelling the second prior after ξ, deleting the remaining \(1/G_{ab}\), moving \(\rho^2\) through parity padding or applying a positive-semidefinite trace inequality to the indefinite inverse-source insertion.

What remains unpaid is precise. A scale-independent first-power budget would still require a uniform bound on \(\mathfrak L_R\), or a genuinely weaker direct original-kernel estimate, or another argument removing the logarithmic loss. The present proof establishes none of those. Moving thresholds in SPL24–26 do not imply fixed-threshold uniform integrability, and no tail bound on \(\xi_R\) itself is proved. The retained original J/response interface, non-Gaussian amplitude, every-real-mesh uniqueness and full conformal transformation law remain OPEN.

The author self-check is not an independent vote. Parent supplied scope and source navigation, not a new proof step. The fixed peer336 B37 report was read only for navigation; no PMS/BSC/OSF/WE theorem is a premise here. No APQ, live adaptive route or live FPM/OCM review was consulted. All mathematics is manual; received programs remain inert. Only a newly self-written, saved and fully read finite file/JSON/hash program may supply metadata. The complete manuscript, all unnumbered reasoning, source boundaries and application restrictions require one complete nonauthor review before adoption.
