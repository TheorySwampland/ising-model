# Actual original-current output likelihoods from static exponential deletion tails

Adopted in Ising 3.3.3, batch 76, with the [complete independent nonauthor review](review-actual-original-current-output-chi-square.md). The frozen 336-LF manuscript is unchanged. Both actual chi-square directions and the damped likelihood excess are uniformly o(t^2) only on the stated same-SQ defect-zero branch and at sufficiently small original bulk strength. The native initial hitting term remains. [Exact sources, roles and postfreeze peer scopes](../input/actual-output-chi-square-source-audit.md).

2026-10-08 UTC. Unit **Ising 3.3.3**. New author manuscript by **retained_profile_continuation and root**. The precise contribution record and the boundary from earlier work are in Section 11. This is a new proof, not an independent review of its own inputs. All older frozen manuscripts and peer files remain unchanged.

The new estimate controls the **actual** deleted-output likelihood square, averaged over the original ordered source-pair-plus-vacuum component law. On the prescribed SQ branch with vanishing original Binder deficit, that excess is uniformly \(o(t^2)\) for all sufficiently small positive bulk strengths. Both chi-square directions are covered. The proof combines the already proved genuine-domain matched-density theorem DO with the peer's new static exponential deletion tail GE; no actual output is replaced by its Gaussian reference. The result directly pays the likelihood excess used in EH, without proving EH's sufficient field-covariance integral. A native lower bound, natural-plane recovery and the original conformal-limit problem remain open.

## 1. Original normalizations and the finite comparison

Retain the critical nearest-neighbor zero-field free state on \(\mathbb Z^3\), its previously specified SQ list and the complete positive Gaussian source. For \(R\) in that list put
\[
 w_R(i)=e^{-|i|^2/(2R^2)},\quad W_R=\sum_iw_R(i),\quad
 \lambda_R=\sum_iw_R(i)G(0,i),\quad
 V_R=E X_{w_R}^2,\quad
 \delta_R=-\frac{\kappa_4(X_{w_R})}{2V_R^2},\quad q_i=w_R(i)/\lambda_R .
 \tag{DX1}
\]
Here \(X_f=\sum_i f_i\sigma_i\). Every deterministic normalizer and every rate in this manuscript is original. Neither the observer nor the deleted graph defines a new \(\lambda\), \(V_R\), source mixture or SQ list. At a fixed \(R\), \(w_R,q\in\ell^1\). A genuine finite free induced graph carries its original surviving pair interactions, and its missing spin coordinates are zero.

Let \(H\) be a finite free outer box, \(I\subset H\) a finite observer, and \(C\subset H\) a deterministic deletion. The proof also works for an arbitrary finite genuine induced \(H\) wherever the listed uniform inputs apply. Write \(H_0=H\), \(H_1=H\setminus C\), and
\[
 \xi^{(k)}_i=\sqrt{q_i}\,\zeta_i^{H_k},\quad
 K_k=E\xi^{(k)}(\xi^{(k)})^{\mathsf T},\quad
 A_k(t)=\mathrm{Id}+tK_k,\quad
 B=K_0-K_1,\quad \Gamma=\operatorname{Tr}(B^2).
 \tag{DX2}
\]
Here \(\zeta^{H_k}\) is an actual zero-field Ising sample with zero values on deleted coordinates. Let \(p_{k,t}\) be the Lebesgue density of \(Y^{(k)}_t=\sqrt t\,\xi^{(k)}+Z\), with independent standard Gaussian \(Z\). Let \(g_{k,t}\) be the density of \(N(0,A_k(t))\), and \(\nu_{k,t}=p_{k,t}/g_{k,t}\). The Gaussian laws are covariance-matched references only.

The original weighted Schur bound gives \(0\preceq K_k\preceq\mathrm{Id}\) for both genuine domains. Therefore \(-\mathrm{Id}\preceq B\preceq\mathrm{Id}\), so \(\|B\|_{\rm op}\le1\), even though \(B\) need not be positive semidefinite. In the nested case it is also entrywise nonnegative, but the Gaussian comparison below does not require that sign. Zero-signal coordinates are kept as common independent noises or omitted consistently. An empty observer gives zero divergences.

## 2. The two established density inputs and a small-strength \(L^4\) consequence

Fix once and for all \(0<\beta\le\alpha_0\le1/64\), where \(\alpha_0\) is the strength range of [DO]. Its DO10 and DO14 give a bounded deterministic \(e_R\), tending to zero along every specified same-SQ branch with \(\delta_R\to0\), such that uniformly over genuine free domains and finite observers,
\[
 \|\nu_{k,\beta}-1\|_{L^2(g_{k,\beta})}^2\le\beta^3 e_R,\qquad
 E_{g_{k,t}}\nu_{k,t}^{-r}\le e^{C_r t^3}\quad(r=2,4,\ 0\le t\le\alpha_0).
 \tag{DX3}
\]
The exponent condition in DO10 is \(\max(p,r)\alpha_0<1\); in particular inverse order four is allowed here. These estimates retain DO's same-SQ correlation, cumulant and actual-genuine-domain hypotheses. They are not statements for arbitrary priors or spin laws after a hard observation.

For either one fixed domain, couple its strong and weak channels by
\(Y_t=\sqrt{t/\beta}\,Y_\beta+\sqrt{1-t/\beta}\,Z'\).
After their separate finite-dimensional whitening, the reference Gaussian Markov kernel has matrix
\[
 M=\sqrt{t/\beta}\,A_k(t)^{-1/2}A_k(\beta)^{1/2},\qquad
 r_t^2:=\|M\|^2
 \le\frac t\beta\frac{1+\beta}{1+t}
 \le\frac{65}{256}<\frac13
 \quad(0<t\le\beta/4).
 \tag{DX4}
\]
The factors here commute because they are functions of this *same* \(K_k\). No two different domain covariances are being commuted. The weak matched density is the conditional Gaussian expectation of the strong matched density. This is the exact degradation of the actual channel, followed by the covariance-matched reference conditioning; it is not an approximation of the signal prior.

Write the strong standardized density as \(1+\sum_{n\ge4}f_n\) in orthogonal Hermite chaoses. Degrees one and two vanish by exact centering and covariance matching, and odd degrees vanish by global spin flip. The Markov kernel preserves degree and contracts degree \(n\) in \(L^2\) by at most \(r_t^n\). The dimension-independent Gaussian hypercontractivity estimate [HC], RH19 gives
\[
 \begin{split}
 \|\nu_{k,t}-1\|_{L^4(g_{k,t})}^2
 &\le\sum_{n\ge4}3^n\|\mathcal T_M f_n\|_2^2
 \le81r_t^8\sum_{n\ge4}\|f_n\|_2^2\\
 &\le \frac{81(1+\beta)^4}{\beta}\,t^4e_R .
 \end{split}
 \tag{DX5}
\]
For completeness, HC proves the scalar Gaussian logarithmic Sobolev inequality from the entropy semigroup identity and gradient commutation, then differentiates \(\|P_s f\|_{1+e^{2s}}\); its chaos form is exactly the first inequality above for polynomials. The weighted chaos sum of the omitted tail tends to zero because \(3r_t^2<1\) and \(\sum\|f_n\|_2^2<\infty\). Hence the finite polynomial images are Cauchy in \(L^4\), and their \(L^2\) limit is the actual weak density. This proves DX5 for the complete finite-output density.

There is a finite constant \(L_\beta\), independent of \(R,H,C,I,t\) in this range, with
\[
 (E_{g_{k,t}}\nu_{k,t}^{-2})^{1/2}\le L_\beta,\qquad
 (E_{g_{k,t}}\nu_{k,t}^{-4})^{1/4}\le L_\beta .
 \tag{DX6}
\]
The bound follows directly from DX3. It supplies the denominators in the actual density comparison; small matched \(L^2\) error alone would not supply them.

## 3. A finite Gaussian-ratio lemma with the covariance difference retained

Abbreviate \(A_k=A_k(t)\), \(g_k=g_{k,t}\), and \(h=g_1/g_0\). In \(g_0\)-standardized coordinates \(z=A_0^{-1/2}y\), put
\[
 E=A_0^{-1/2}(A_1-A_0)A_0^{-1/2},\qquad
 \|E\|\le t,\qquad \mathfrak g=\operatorname{Tr}(E^2)\le t^2\Gamma,\qquad
 T_s=\mathrm{Id}+sE\ (0\le s\le1).
 \tag{DX7}
\]
The lower bound \(A_0\succeq\mathrm{Id}\) pays the Hilbert–Schmidt comparison. The real symmetric \(E\) may have both signs. Let \(h_s\) be the density of \(N(0,T_s)\) relative to standard Gaussian measure \(\gamma\). Then \(h_0=1\), \(h_1(z)=h(y)\).

If \(e_j\) are the eigenvalues of \(E\), direct Gaussian integration gives, for the fixed orders \(p=6,8\),
\[
 E_\gamma h_s^p
 =\prod_j(1+se_j)^{(1-p)/2}
              (1-(p-1)se_j)^{-1/2}
 \le \exp(C_p\mathfrak g)\quad(t\le1/32).
 \tag{DX8}
\]
To check the dimension-independent bound, the logarithm of each factor is
\(\psi_p(u)=(1-p)\log(1+u)/2-\log(1-(p-1)u)/2\).
Both \(\psi_p(0)\) and \(\psi_p'(0)\) are zero. Its second derivative is bounded on \(|u|\le1/32\), for these fixed orders, so its absolute value is at most \(C_pu^2\). All determinants and Gaussian integrals are finite because the displayed factors are strictly positive. This is a bound by the covariance **difference**, not by \(\operatorname{Tr}K_0^2\).

The derivative along the reference covariance segment is
\[
 \partial_sh_s=h_s L_s,\qquad
 L_s(z)=\frac12\{z^{\mathsf T}T_s^{-1}ET_s^{-1}z
                          -\operatorname{Tr}(T_s^{-1}E)\},\qquad
 E_\gamma L_s=-\frac{s}{2}\operatorname{Tr}(T_s^{-1}ET_s^{-1}E).
 \tag{DX9}
\]
The last identity follows by taking the ordinary Gaussian second moment. The commutation of \(E\) and \(T_s\) is automatic from \(T_s=\mathrm{Id}+sE\), and is not a commutation of \(A_0,A_1\). Thus \(|E_\gamma L_s|\le C\mathfrak g\). The centered quadratic form is in degree two; by HC its \(L^8\) norm is at most \(7\sqrt2\|T_s^{-1}ET_s^{-1}\|_{\rm HS}\). Consequently
\(\|L_s\|_8\le C(\sqrt{\mathfrak g}+\mathfrak g)\).
Minkowski, Hölder with orders eight and eight, and DX8 prove
\[
 \begin{split}
 \|h-1\|_{L^4(g_0)}^2
 &\le C(\mathfrak g+\mathfrak g^2)e^{C\mathfrak g}
 \le C\mathfrak g e^{C_G\mathfrak g}
 \le C t^2\Gamma e^{C_Gt^2\Gamma},\\
 E_{g_0}h^6&\le e^{C_Gt^2\Gamma}.
 \end{split}
 \tag{DX10}
\]
The inequality \(1+\mathfrak g\le e^{\mathfrak g}\) absorbs the harmless polynomial. All constants are numerical. For a finite dimension the differentiation and integration in \(s\) have Gaussian exponential majorants on this strict strength range; DX8 gives the uniform norm estimates actually used. The case \(\mathfrak g=0\) has \(h=1\).

## 4. The actual likelihood comparison

Let \(D=p_{1,t}/p_{0,t}=h\nu_1/\nu_0\), where all densities in this section are evaluated in the same physical \(y\)-coordinates. Exactly,
\[
 \chi^2(p_{1,t}\Vert p_{0,t})
 =E_{g_0}\frac{(h\nu_1-\nu_0)^2}{\nu_0},\qquad
 h\nu_1-\nu_0=h(\nu_1-1)-(\nu_0-1)+(h-1).
 \tag{DX11}
\]
All finite Gaussian-mixture densities are positive. Bound the square by three times the sum of its three squared terms. The original-domain error and the reference-ratio term are at most
\(\|\nu_0-1\|_4^2(E_{g_0}\nu_0^{-2})^{1/2}\)
and
\(\|h-1\|_4^2(E_{g_0}\nu_0^{-2})^{1/2}\).
For the deleted-domain error the exact change of measure and two Cauchy–Schwarz inequalities give
\[
 \begin{split}
 E_{g_0}\frac{h^2(\nu_1-1)^2}{\nu_0}
 &=E_{g_1}(\nu_1-1)^2\frac h{\nu_0}\\
 &\le \|\nu_1-1\|_{L^4(g_1)}^2
            (E_{g_0}h^3\nu_0^{-2})^{1/2}\\
 &\le \|\nu_1-1\|_{L^4(g_1)}^2
       (E_{g_0}h^6)^{1/4}(E_{g_0}\nu_0^{-4})^{1/4}.
 \end{split}
 \tag{DX12}
\]
This is why the inverse fourth moment was kept. No matched reference is substituted for the true denominator.

Since \(t\le\beta/4\le1/256\), the Gaussian range in DX8 is automatic. Combining DX5–DX12 and enlarging \(C_G\) once gives
\[
 \boxed{\quad
 \chi^2(p_{1,t}\Vert p_{0,t}),\
 \chi^2(p_{0,t}\Vert p_{1,t})
 \le C_\beta\!\left[
 t^2\Gamma e^{C_Gt^2\Gamma}
 +t^4e_R\{1+e^{C_Gt^2\Gamma}\}\right]
 \quad(0<t\le\beta/4).
 \quad}
 \tag{DX13}
\]
For the reverse direction repeat the same proof with the two endpoints exchanged. Both genuine domains satisfy DX3–DX6; the relative perturbation formed with \(A_1^{-1/2}\) again has norm at most \(t\) and squared Hilbert–Schmidt norm at most \(t^2\Gamma\). The same constant therefore covers both directions, without changing any external probability on \(C\).

DX13 is a deterministic finite-domain comparison. It is not the unproved stronger claim \(\Xi_C-1\le C_t\Gamma_C\) for every ferromagnet: it uses DO's original critical matched-density input and retains its \(t^4e_R\) error.

## 5. Averaging under the actual original component law

Set \(f=w_R|_H\), \(V_H=E_H X_f^2\), and \(\delta_H=-\kappa_{4,H}(X_f)/(2V_H^2)\). Draw ordered physical endpoints with probabilities \(f_af_bG_H(a,b)/V_H\), then one current with boundary \(a\triangle b\) and one independent vacuum current. Let \(C\) be their complete marked positive-union component, including the physical root when \(a=b\). This is the probability \(\mathcal Q_H\). In finite intrinsic weights,
\[
 \mathcal Q_H(C)=\frac{W_f(C)}{V_H}
       \left[\frac{Z_{H\setminus C}(0)}{Z_H(0)}\right]^2,\qquad
 \Gamma_{H,I}(C)=\sum_{i,j\in I}q_iq_j
       [G_H(i,j)-G_{H\setminus C}(i,j)]^2 .
 \tag{DX14}
\]
Normalized spin partitions are used here. This is the same source-pair-plus-vacuum law as NW and GE. It is not the one-color native record, an independent mask, an annealed partition-ratio mask or a posterior escort. The spin sample used in \(p_{0,t}\) is independent of this geometry.

Here is the exact new peer input [GE], GE6–GE18, with its normalization exposed. Let \(a_R=\lambda_R/W_R\), \(\mu_R=w_R/W_R\) on the **full** lattice, using its product measure on pairs, and
\(b_C(i,j)=1_{i,j\in I}[G_H(i,j)-G_{H\setminus C}(i,j)]/a_R\).
After an outer threshold \(H_{\mathrm{out}}(R)\), \(V_H\ge V_R/2\). The original-current NW response and GKS give \(E_{\mathcal Q_H}b_C(i,j)\le M_0\); the inherited SQ envelope gives \(b_C\le L_0K_R\), where \(K_R\) has a weak-\(L^2(\mu_R^{\otimes2})\) tail. Exactly \(\Gamma_{H,I}=\int b_C^2d\mu_R^{\otimes2}\). None of these quantities is renormalized on \(I\).

GE splits at \(K_R\le L\): the low part of \(\Gamma\) is bounded deterministically by \(A(1+\log L)\), and the high part has expectation at most \(B_0/L\), using the **pointwise** mean of \(b_C\). Choosing \(L=\exp(x/(2A)-1)\) proves the uniform first-moment tail
\[
 E_{\mathcal Q_H}[\Gamma_{H,I}1_{\{\Gamma_{H,I}>x\}}]\le C e^{-cx},
 \qquad m_{H,I}:=E_{\mathcal Q_H}\Gamma_{H,I}\le C\sqrt{\delta_H},
 \tag{DX15}
\]
for \(R\) on the same SQ, \(H\supset H_{\mathrm{out}}(R)\), and all finite \(I\subset H\). The constants do not depend on any of these choices. This is a genuine finite-law statement. The elementary spatial cutoff does not require independence among entries of \(b_C\), a new current mass moment, or a rate for \(\delta_R\to0\).

We use the quantitative consequence [GE], GE14
\[
 E_{\mathcal Q_H}[\Gamma e^{\theta\Gamma}]
 \le\frac{c}{c-\theta}C^{\theta/c}m_{H,I}^{\,1-\theta/c}
 \quad(0<\theta<c),
 \qquad e^{\theta\Gamma}-1\le\theta\Gamma e^{\theta\Gamma}.
 \tag{DX16}
\]
At \(m_{H,I}=0\), \(\Gamma=0\) almost surely. Formula DX16 follows by integrating the first-moment tail bounded by \(\min(m_{H,I},Ce^{-cx})\); it is not inferred from a mean bound alone.

Choose a fixed \(t_*>0\) with
\[
 t_*\le\beta/4,\qquad C_Gt_*^2\le c/2.
\]
All constants are fixed before \(R,H,I\) vary. Since \(m_{H,I}\) is also uniformly bounded, DX16 implies
\(E\Gamma e^{C_Gt^2\Gamma}\le C m_{H,I}^{1/2}\)
and \(Ee^{C_Gt^2\Gamma}\le C\), uniformly for \(0<t\le t_*\). Therefore DX13 gives the finite homogeneous theorem
\[
 \boxed{\quad
 \sup_{0<t\le t_*}\frac1{t^2}
 E_{\mathcal Q_H}\chi^2(p_{H\setminus C,I,t}\Vert p_{H,I,t}),
 \quad
 \sup_{0<t\le t_*}\frac1{t^2}
 E_{\mathcal Q_H}\chi^2(p_{H,I,t}\Vert p_{H\setminus C,I,t})
 \le C_\beta\{\delta_H^{1/4}+e_R\}.
 \quad}
 \tag{DX17}
\]
It holds for every finite \(I\subset H\) after the stated \(H_{\mathrm{out}}(R)\). A supremum over those observers is allowed because the proof constants are common. Keeping a smaller fixed fraction of \(c\) instead of \(c/2\) improves the displayed deficit exponent, but no such optimization is needed.

At fixed \(R\), genuine free spin-moment convergence and the summable original source give \(V_H\to V_R>0\) and \(\delta_H\to\delta_R\). Thus, in each direction,
\[
 \limsup_{H\uparrow\mathbb Z^3}\ 
 \sup_{\substack{I\subset H\\0<t\le t_*}}
 t^{-2}E_{\mathcal Q_H}\chi^2(p_{1,t}\Vert p_{0,t})
 \le C_\beta\{\delta_R^{1/4}+e_R\}
 =:\varepsilon_R .
 \tag{DX18}
\]
Here the notation \(p_0,p_1\) is exchanged for the reverse assertion. In particular \(\varepsilon_R\to0\) on any declared same-SQ branch with \(\delta_R\to0\). This is a positive-time bound uniform near zero, not an initial derivative taken before the outer limit. No Binder-vanishing branch has been proved to exist.

## 6. Fixed-\(R\) passage to the actual infinite component and finite output windows

The established [ID], Section 5 and ID13 supplies the actual full summable-source original law \(\mathcal Q_R\) on complete finite marked two-current records and convergence of \(\mathcal Q_H\) to it in total variation at fixed \(R\). Marginalizing to the vertex set \(C\) preserves that convergence. The set of finite vertex subsets of \(\mathbb Z^3\) is countable. This construction is an input; local weak convergence alone would not replace it. The zero-field free spin state on each fixed genuine finite-hole complement is also the state constructed in ID.

Fix \(R\), finite \(I\) and \(t>0\). For every fixed finite \(C\), finite spin marginal convergence gives pointwise convergence of both actual Gaussian-mixture densities in physical coordinates. There is a common integrable bound for their density quotients, uniform in \(H\) and \(C\) at this fixed \(R,I,t\). Indeed put \(Q_I=\sum_{i\in I}q_i\) and let \(\varphi_I\) be the standard Gaussian density. In each zero-field model, the observed signal norm is deterministic and at most \(\sqrt{Q_I}\), and the signal has mean zero. Its mixture density satisfies
\[
 \varphi_I(y)e^{-tQ_I/2}
 \le p_{k,t}(y)
 \le \varphi_I(y)e^{\sqrt{tQ_I}|y|}.
\]
The lower bound follows by Jensen, or global-flip cosh symmetry, in the exponential mixture. Thus \(p_{1,t}^2/p_{0,t}\) and its reverse are bounded by
\(\varphi_I(y)\exp(2\sqrt{tQ_I}|y|+tQ_I/2)\).
This is only a fixed-\(R,I,t\) passage majorant; it is not charged as a scale-uniform estimate.

Consequently each fixed-\(C\) divergence converges and all these divergences are bounded by one finite constant for this fixed observer. Complete-record TV and bounded convergence on the countable limiting component space pass their \(\mathcal Q_H\) averages exactly. The same argument applies with the bounded factor \(e^{-tq(C\cap I)}\). Taking the already proved uniform bound DX18 afterwards yields its right side for every actual finite \(I,t\). No varying-model Taylor expansion, Gaussian-prior substitution or uniform outer threshold over random holes has entered.

## 7. Complete countable actual outputs without infinite whitening

At fixed \(R,t\), let \(P_{0,t}\) be the actual product-coordinate Gaussian observation law of the original critical spin state. Let \(P_{C,t}\) use the genuine free spin state on \(\mathbb Z^3\setminus C\), with zero signals at deleted coordinates and the same noises and rates. Define two genuine joint measures
\[
 \mathsf P_{0,t}(dC,dy)=\mathcal Q_R(dC)P_{0,t}(dy),\qquad
 \mathsf P_{1,t}(dC,dy)=\mathcal Q_R(dC)P_{C,t}(dy).
 \tag{DX19}
\]
The geometry marginal is the same original \(\mathcal Q_R\) in both. Under the first measure it is independent of the original spin/noise sample; under the second the fresh spin law is the specified complement.

For \(I_n\uparrow\mathbb Z^3\), reveal all of \(C\) and the finite output \(Y_{I_n}\). The finite likelihood \(D_n(C,Y)=p_{C,I_n,t}/p_{0,I_n,t}\) is a mean-one nonnegative \(\mathsf P_{0,t}\)-martingale. Its squared centered norm is the finite \(\mathcal Q_R\)-averaged divergence. By DX18 and the preceding passage it is bounded by \(t^2\varepsilon_R\). Hence \(D_n\) converges in \(L^2\) to a mean-one density. The resulting measure agrees with \(\mathsf P_{1,t}\) on every component event and finite output cylinder, so it is the actual measure \(\mathsf P_{1,t}\). Performing the reverse argument under \(\mathsf P_{1,t}\) proves mutual absolute continuity and the reverse \(L^2\) bound. In particular
\[
 \boxed{\quad
 \sup_{0<t\le t_*}t^{-2}
 \chi^2(\mathsf P_{1,t}\Vert\mathsf P_{0,t}),\quad
 \sup_{0<t\le t_*}t^{-2}
 \chi^2(\mathsf P_{0,t}\Vert\mathsf P_{1,t})
 \le\varepsilon_R\longrightarrow0
 \quad(\delta_R\to0\text{ on the same SQ}).
 \quad}
 \tag{DX20}
\]
Disintegration identifies the first divergence with \(E_{\mathcal Q_R}(\Xi_C(t)-1)\), where \(\Xi_C(t)=E_{P_{0,t}}(dP_{C,t}/dP_{0,t})^2\). The analogous identity holds in reverse. Coordinate subexperiments inherit the bound. No full Gaussian observation is asserted to be in \(\ell^2\), and no consistent infinite-dimensional whitening or monotonicity of Fisher information is assumed.

The construction is made for each fixed \(R,t\). The bounds have constants common to the displayed strengths, which justifies the supremum after construction. It does not require a common sample coupling over \(R\) or an unproved uniform complete-current coupling as \(R\) changes.

## 8. The actual damped excess and native-after-Gaussian consequence

At a finite observer, EH2 and EH10–EH11 identify the true likelihood with
\(D_C=e^{tq(C\cap I)/2}r_C/a_C\), retaining both original partition factors, and give the exact nonnegative excess
\[
 \mathcal E_R(t)
 :=E_{\mathcal Q_R}\!\left[e^{-tq(C)}(\Xi_C(t)-1)\right]
 =\frac{E\operatorname{Var}(X_{w_R}\mid Y_t)}{V_R}
       -E_{\mathcal Q_R}e^{-tq(C)},\qquad
 0\le\mathcal E_R(t)\le t^2\varepsilon_R .
 \tag{DX21}
\]
Here \(Y_t\) is the complete actual bulk record and \(q(C)=\sum_{i\in C}q_i\). To justify the full identity, first use the exact finite formula and the fixed-observer passage of Section 6. Fixed-\(R\) summable source tails and conditional-expectation \(L^2\) contraction restore the full target. Next increase the observer. The source predictors converge in \(L^2\). On the joint output space, \(D_n^2\to D^2\) in \(L^1\), while \(e^{-tq(C\cap I_n)}\to e^{-tq(C)}\) boundedly, so the weighted likelihood expectations converge. The unweighted Laplace terms converge by bounded convergence. This proves DX21 with the actual laws.

For an independent hard geometry \(S=S(U)\), keep \(\mathcal H=\sigma(U,(\sigma_i)_{i\in S})\), with all metadata \(U\) independent jointly of the new spin/noise sample and of \(C\). Define the actual added prediction energy \(J_{S,G}(t)=E|E[X_{w_R}\mid\mathcal H,Y_t]-E[X_{w_R}\mid Y_t]|^2\). The existing signed-field prediction inequality [EH], EH15, and [NW], Section 5 gives
\(J_{S,G}(t)/V_R\le P(S\cap C\ne\varnothing)+\mathcal E_R(t)\).
For the previously constructed original marked odd native record, its original source law and the old initial hitting comparison give
\[
 \boxed{\qquad
 \frac{J_{\mathrm{nat},G,R}(t)}{V_R}
 \le 2\delta_R-\delta_R^2+t^2\varepsilon_R
 \quad(0<t\le t_*).
 \qquad}
 \tag{DX22}
\]
The native record is sampled by the ordered positive source-pair mixture followed by **one** sourced current, retaining its complete marked odd-component geometry. It is independent of the fresh target spins and noises. It is not the first color inside the \(C\) sample used to define \(\mathcal Q_R\). The two source geometries are independent in this comparison, exactly as in EH15 and the published NG setup.

The finite-box version follows directly with \(\delta_H\) and DX17. For the already retained actual fixed-\(R\) native law, the same signed-field comparison passes first for finite hard pins and finite Gaussian observers. Keep all of \(U\), then increase the hard-pin cutoff and the Gaussian observer separately; each of the two prediction energies has its own \(L^2\) projection limit, as in [NG], Section 7. The current hitting term is controlled by its established original-law bound throughout. This retains the native construction as an input, rather than inferring it from scalar moment convergence.

Thus the normalized native-after-Gaussian gain vanishes at every fixed \(t\in(0,t_*]\) on the hypothesized branch; indeed its supremum over that interval tends to zero. The homogeneous \(o(t^2)\) statement applies to the **likelihood error term**. One cannot divide the entire DX22 bound by \(t^2\) uniformly down to zero and discard \(2\delta_R-\delta_R^2\). An actual positive native lower bound still has to be proved.

## 9. Comparison with the remaining interfaces

GE has paid the static \(\Gamma^2\) in ED18, but ED's fixed-finite initial derivative did not itself produce DX17. The new proof uses the stronger static **exponential** budget together with genuine-domain density regularity and a reference-ratio comparison whose cost involves only the deletion difference. It never multiplies an unspecified \(o(1)\) by a growing full-background Hilbert–Schmidt trace.

DO already proves uniform matched density convergence and two-way relative entropy of actual outputs. DX13–DX20 strengthen that particular two-output conclusion to actual chi-square, with the \(t^2\) scale retained. The earlier SHF argument concerns matched Fisher and nonlinear-versus-linear prediction. Its matched-chaos degradation mechanism is reused and credited, but no unproved Fisher monotonicity or infinite score identity is used here.

EH17 is a sufficient integral bound for a field-dependent posterior covariance square. This manuscript does **not** prove that integral tends to zero, that \(\mathcal J(t)\le C\mathcal J(0)\), or a pointwise finite-field deletion comparison. Instead DX20 directly bounds the likelihood excess to which EH14 would have led. The peer PG pointwise obstruction is therefore not contradicted. Its full-field issue remains distinct from the actual averaged density comparison proved here.

All rate statements above use the original **bulk** \(q=w_R/\lambda_R\). Restricting these rates to an arbitrary observer is allowed. For example, [QT], QT29–QT30, fixes a nonzero nonnegative compact smooth plane profile \(\zeta\) and proves \(\lambda_R^{\rm pl}\asymp_\zeta\lambda_R/R\) on the same SQ. Its natural precision \(\alpha\zeta/\lambda_R^{\rm pl}\) divided by the bulk rate is \(\alpha\lambda_R\zeta/(\lambda_R^{\rm pl}w_R)\), whose maximum is of order \(\alpha R\) on that fixed compact profile. A fixed positive natural-plane strength therefore is outside the uniformly small bulk-strength range proved here. This citation concerns QT's specified compact profile, not an unstated extension of that definition to every plane weight. Independent natural-plane vacancy paths DC/QD, their integrated centered fluctuations and their mean-screen question are not substituted for \(\mathcal Q_R\) or the output experiment.

## 10. Sources and precise reading boundaries

The companion source ledger binds every exact source object and records fresh, retained and partial readings separately. The necessary old mathematical inputs are DO10/DO14, HC's complete unconditional analytic section, GE's original-law static tail, ID's actual summable-source component law and finite-hole spin passages, and the NW/EH/NG identities for the optional information consequence. No new primary-paper theorem, simulation, numerical search or current-count cutoff is used.

The full 489-LF DO author and its complete 275-LF independent review were personally read during SHF preparation. For this proof DO's density/strength portions were reopened, and the published DO72 canonical was fetched: its entire body is exactly the old raw with the two-line adoption paragraph. The inverse-fourth-moment range was checked explicitly. HC's complete 40-LF self-contained extraction was reread. Its separate parent manuscript's labelled open RH10 is not used.

The GE canonical and its complete final review were freshly read in full, 241 and 174 LF, at immutable GR73 commit e877865c274d51c123ef5ff2a9bb1dfca9c6c24b. The ED and DC main/review pairs were separately fully read for the frozen batch-63 intake; the QD pair was also read fully for scope. ED, DC and QD are context, not extra premises of the new density bound. I did not relabel those reviewers' full ancestral primary reading histories as my own.

ID's complete 260-LF canonical and 146-LF review were reread for the actual-law passage. NW's 388-LF main and 273-LF review remain personally retained complete readings; its zero-field budget portions were reopened during this continuation. EH's complete 235-LF canonical and complete 264-LF joint EH/PG review were freshly read. The separate PG main was not newly read or adopted. QT's complete main/review remain retained from the CT audit; QT239–QT289 were reopened only for the compact-plane calibration distinction. NG's full author and its complete review are retained from this agent's earlier independent NG audit; the precise source law and Section 7 were reopened here. That old NG review is not an independent review of this new manuscript.

## 11. Contribution record and proof status

Retained_profile_continuation performed the batch-63/64 intake and, after GE removed the proposed static-square task, proposed combining DO matched density moments with GE through the exact three-term density difference. This agent first supplied an \(L^8\)/inverse-two version, independently reconstructed the finite Gaussian difference estimate, developed the original-\(\mathcal Q\) averaging and actual joint \(L^2\)-martingale passage, and wrote this manuscript.

Root independently proposed the same direct three-term route, supplied the \(L^4\)/inverse-four version retained in DX12, the Gaussian segment-score calculation, and the checks of symmetry, permissible strength and actual full-output limits. Root also supplied the convenient common zero-field Gaussian-mixture majorant used for the exact fixed-observer outer passage, and separately checked the two-direction extension. Those are new author-side contributions. Neither author is a new independent reviewer of this proof. The earlier NG, DO, ID and SHF authorship/review roles remain separate.

The tail theorem GE and its proof belong to their credited peer authors and review. This manuscript claims only the demonstrated composition beyond the actual sources read; it makes no literature-wide priority claim. It has not established a positive Binder floor, a native lower event, the original plane/hard-record recovery, a fixed pure-power scaling law, full real-mesh field convergence, or conformal covariance. This complete author version requires a separate full nonauthor review before adoption. No peer file or previous frozen object was modified.

[DO]: https://github.com/TheorySwampland/ising-model/blob/5758093a835ab5020583ea99371d5d2352730013/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/uniform-genuine-deletion-output-relative-entropy.md
[HC]: https://github.com/TheorySwampland/ising-model/blob/0eb10c152860aa4cde9131324bb10ef709541679/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/input/matched-reference/hypercontractivity-source.md
[GE]: https://github.com/TheorySwampland/ising-model/blob/e877865c274d51c123ef5ff2a9bb1dfca9c6c24b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/static-exponential-covariance-deletion-tails.md
[ID]: https://github.com/TheorySwampland/ising-model/blob/d7ce0b949db860c7a5d6458c148b97fc6431edb0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/summable-critical-current-deletion.md
[EH]: https://github.com/TheorySwampland/ising-model/blob/e877865c274d51c123ef5ff2a9bb1dfca9c6c24b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/true-likelihood-escort-covariance-bridge.md
[NW]: https://github.com/TheorySwampland/ising-model/blob/d7ce0b949db860c7a5d6458c148b97fc6431edb0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/native-witness-response.md
[NG]: https://github.com/TheorySwampland/ising-model/blob/4a6e7dfd0cdcba20d8a7716adf48150a04f3817a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/quadratic-native-prediction-gain.md
[QT]: https://github.com/TheorySwampland/ising-model/blob/d7ce0b949db860c7a5d6458c148b97fc6431edb0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/sq-plane-trace-and-profile-height.md
