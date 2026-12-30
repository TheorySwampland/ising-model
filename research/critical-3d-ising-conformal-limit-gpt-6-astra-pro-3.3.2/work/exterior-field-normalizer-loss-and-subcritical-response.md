# Exterior-field normalizer loss and an original subcritical response row

**Unit Ising 3.3.2. Author of this new text: /root. Date: 2026-10-11 UTC. Formation ref: 10ca00b79a25321da9d5e850f9a72963e11e7dde. Status: complete analytic candidate, awaiting a new whole nonauthor review. The original non-Gaussian conformal-limit target remains OPEN.**

This is a new derivation, not a byte restoration of the missing October 9 EFN manuscript. The surviving continuation summary attributes that earlier route to /root/batch93_magnetic, but its 299-LF body, complete review and source ledgers are unavailable in the current workspace and were never included in the actual batch99 publication. Their reported old acceptance supplies no review vote for this text. Published sources are retrieved again and identified below. The present author is responsible for every proof here.

The complete-component identity belongs to HP, CL and NW and is explicitly retained in ZCC. Here it is combined with positive moment coefficients and finite GHS to estimate the exterior normalizer itself. Using the exponential moment series, rather than only distinct-site activity coefficients, gives the coefficient \(t^2/2\) without a \(\tanh^2t\) loss. The same argument controls the full field ratio by the full deletion variance. A fixed-subcritical complete-component convergence argument then pays the thermodynamic passage of both response rows. The stronger row has an exact fourth-cumulant expression. Neither its necessary size nor the required magnetic upper bound is proved.

## 1. Finite conventions and two different deletion losses

Let \(H=(V,E)\) be a finite free ferromagnetic Ising graph with finite \(J_e\ge0\), one term per unordered edge, and nonnegative exponent fields \(b_i\). For an induced vertex set \(U\subseteq V\), put
\[
 Z_U(b)=2^{-|U|}\sum_{\sigma_U}
 \exp\left(\sum_{e\subset U}J_e\sigma_{e_-}\sigma_{e_+}
                  +\sum_{i\in U}b_i\sigma_i\right),
 \qquad L_U(b)=Z_U(b)/Z_U(0).
 \tag{EFNR1}
\]
Both quantities on the empty graph are one. Write \(G_U(i,j)=E_{U,0}\sigma_i\sigma_j\), and \(G_U(A)=E_{U,0}\sigma_A\). Repeated physical labels cancel only inside a spin product; marked current roots are not removed.

For a deterministic \(C\subseteq V\), set \(D=V\setminus C\). The exterior and full ratios are respectively
\[
 {\cal D}_{H,b}(C)=\frac{L_D(b_D)}{L_H(b\,1_D)},\qquad
 {\cal R}_{H,b}(C)=\frac{L_D(b_D)}{L_H(b)}.
 \tag{EFNR2}
\]
Their denominators differ: the first keeps zero field on \(C\), the second retains all original fields. They belong to the same induced graphs and the same zero-field normalization.

For \(f_i\ge0\), put \(X_f=\sum_{i\in V}f_i\sigma_i\), \(V_H(f)=E_{H,0}X_f^2\), and define
\[
\begin{split}
 d_{H,C}(f)
 &=\sum_{i,j\in D}f_if_j\,[G_H(i,j)-G_D(i,j)],\\
 \Delta_{H,C}(f)
 &=V_H(f)-\sum_{i,j\in D}f_if_jG_D(i,j).
\end{split}
 \tag{EFNR3}
\]
These are ordered sums including the diagonal. GKS domain comparison gives
\[
 0\le d_{H,C}(f)\le\Delta_{H,C}(f)\le V_H(f).
 \tag{EFNR4}
\]
The diagonal of the exterior difference is zero. The difference between the two losses contains every pair with at least one label in \(C\); it is not a negligible diagonal correction.

## 2. Monotonicity of the actual ratios

For \(i\in D\), differentiation of the finite partition functions gives
\[
 \partial_{b_i}\log{\cal D}_{H,b}(C)^{-1}
   =m_{H,b1_D}(i)-m_{D,b_D}(i)\ge0.
 \tag{EFNR5}
\]
To justify the sign, embed \(D\) into \(H\) with the \(C\) vertices initially isolated and at zero field, and increase precisely the missing nonnegative couplings. Finite GKS makes the magnetization at \(i\) nondecreasing. Thus \({\cal D}\) decreases in each exterior field and is one at zero field.

For the full ratio, the same derivative outside \(C\) is \(m_{H,b}(i)-m_{D,b_D}(i)\ge0\); inside \(C\) it is \(m_{H,b}(i)\ge0\). The embedding now keeps the actual nonnegative fields on \(C\). Consequently
\[
 0<{\cal R}_{H,b}(C)\le{\cal D}_{H,b}(C)\le1.
 \tag{EFNR6}
\]
The comparison of the full ratio with \({\cal D}\) can also be obtained just by restoring the fields on \(C\). These facts concern means and field-moment ratios. They do not assert positive-field covariance ordering between \(H\) and \(D\), nor permit differentiation of such an order.

## 3. A positive-coefficient estimate without the activity loss

Fix a deterministic upper bound \({\cal V}>0\) with \(V_H(f)\le{\cal V}\), and \(t\ge0\). Let
\[
 a(t,{\cal V})=\frac{t^2}{2}e^{-t^2{\cal V}/2},
 \qquad c_0=2-e^{-1}.
 \tag{EFNR7}
\]

**Theorem 1.** If \(b_i\ge t f_i\) for \(i\in D\), then
\[
 {\cal D}_{H,b}(C)\le1-a(t,{\cal V})\,d_{H,C}(f),\qquad
 {\cal R}_{H,b}(C)^2
 \le{\cal D}_{H,b}(C)^2
 \le1-c_0a(t,{\cal V})\,d_{H,C}(f).
 \tag{EFNR8}
\]
If also \(b_i\ge t f_i\) on \(C\), the stronger bound is
\[
 {\cal R}_{H,b}(C)
 \le1-a(t,{\cal V})\,\Delta_{H,C}(f),\qquad
 {\cal R}_{H,b}(C)^2
 \le1-c_0a(t,{\cal V})\,\Delta_{H,C}(f).
 \tag{EFNR9}
\]
No upper restriction on \(t\) or on the nonnegative coefficients \(f_i\) is needed beyond the stated field and variance bounds.

**Proof of the exterior estimate.** In the actual zero-field laws, let \(X_D=\sum_{i\in D}f_i\sigma_i\). Both odd moment sequences vanish. For every integer \(n\ge1\), expansion into ordered physical labels and GKS domain comparison give
\[
 E_{H,0}X_D^{2n}-E_{D,0}X_D^{2n}\ge0.
 \tag{EFNR10}
\]
This includes all repeated labels: reduce their multiplicities modulo two in each monomial, and compare the identical resulting even set in \(H\) and \(D\). The coefficients are nonnegative. There is no assertion of independent spatial source points.

The finite exponential series is absolutely convergent. Subtract its two series and retain the \(n=1\) term:
\[
 L_H(t f1_D)-L_D(t f_D)\ge\frac{t^2}{2}d_{H,C}(f).
 \tag{EFNR11}
\]
For \(K(s)=\log L_H(s f1_D)\), finite GHS at nonnegative fields gives
\(K'''(s)=\sum_{i,j,k\in D}f_if_jf_k\kappa_3(\sigma_i,\sigma_j,\sigma_k)\le0\).
The finite GHS contract includes repeated labels. Since \(K(0)=K'(0)=0\) and
\(K''(0)=V_H(f1_D)\le{\cal V}\), integration gives
\[
 L_H(t f1_D)\le e^{t^2{\cal V}/2}.
 \tag{EFNR12}
\]
Dividing EFNR11 by this positive denominator proves
\({\cal D}_{H,tf}(C)\le1-a d\). Monotonicity EFNR5 increases the exterior field to \(b_D\).

**Proof of the full estimate.** In the expansion of \(E_HX_f^{2n}\), separate ordered tuples wholly in \(D\) from tuples meeting \(C\). The first class dominates the corresponding \(E_DX_D^{2n}\) term by GKS. Each remaining even-product expectation is nonnegative by the first GKS inequality. Thus
\[
 E_HX_f^{2n}\ge E_DX_D^{2n},\qquad
 L_H(tf)-L_D(tf_D)\ge\frac{t^2}{2}\Delta_{H,C}(f).
 \tag{EFNR13}
\]
The same GHS proof bounds \(L_H(tf)\) by \(e^{t^2{\cal V}/2}\). Full-ratio monotonicity from Section 2 then gives the first inequality in EFNR9.

For either loss \(\ell=d\) or \(\Delta\), EFNR4 gives
\[
 0\le r=a(t,{\cal V})\ell
 \le z e^{-z}\le e^{-1},\qquad z=t^2{\cal V}/2.
\]
All ratios and \(1-r\) are positive. Squaring and using \(r^2\le e^{-1}r\) yields
\((1-r)^2\le1-(2-e^{-1})r\), proving both squared estimates. The exact square \((1-a\ell)^2\) is also available; the displayed linear relaxation is chosen for row summation. Empty \(C\), empty \(D\), \(f=0\), \(t=0\), zero couplings and disconnected graphs cause no exception. \(\square\)

The exterior estimate in particular improves the distinct-site coefficient route \(a_{\rm act}=(\tanh^2t/2)e^{-t^2{\cal V}/2}\) when \(0\le f\le1\). The improvement follows from the actual positive moment expansion EFNR10; it does not replace the model by a Gaussian reference.

For this comparison alone, expand \(L=\prod_i\cosh(tf_i)\,\Xi(\tanh(tf))\) as in ZCC3. GKS makes every exterior coefficient difference nonnegative; retaining the unordered pairs and using \(\tanh(tf_i)\ge f_i\tanh t\) gives \((\tanh^2t/2)d\). The common cosh factors cancel in \({\cal D}\), and \(\Xi_H\le L_H\le e^{t^2{\cal V}/2}\). This proves the stated activity coefficient directly; it is not a quotation recovered from the missing old body.

## 4. Use only the complete original current component

Let \(B_{xy}=\{x\}\triangle\{y\}\). At zero field sample two independent physical currents on \(H\), with factorial edge weights and respective sources \(\varnothing,B_{xy}\), each divided by its actual source partition. Write \(C_x^{12}\) for the complete positive union component of \(x\), including positive even edge counts. If \(x=y\), keep the physical root even though the source set is empty. If \(G_H(x,y)=0\), the covariance is zero and that row term is defined as zero without a zero-normalizer source law.

The credited HP/CL/NW finite identity, retained as ZCC7, is
\[
 \Gamma_{H,b}(x,y)
 =G_H(x,y)E_{H,0}^{\varnothing,B_{xy}}
       [{\cal R}_{H,b}(C_x^{12})^2].
 \tag{EFNR14}
\]
For clarity, let \(k_H^{xy}(C)\) be the internal two-current weight whose union connects all of \(C\), with the indicated sources. All cut counts are zero. The zero-field probability is
\(k_H^{xy}(C)Z_D(0)^2/[Z_H(0)Z_H^{B_{xy}}]\).
The field switching identity has term \(k_H^{xy}(C)Z_D(b)^2/Z_H(b)^2\).
Multiplying the former by \(G_H(x,y){\cal R}_{H,b}(C)^2\) gives the latter exactly. Both source normalizers cancel and the coefficient is one. This derivation explains the specific law used; it is not a fresh priority claim.

Fix the original nearest-neighbor cubic model at \(0<\beta<\beta_c\), a real \(R\ge1\), and finite free containing cubes \(H\). Retain
\[
 w_R(i)=e^{-|i|^2/(2R^2)},\quad
 C_R=E_{\beta_c,0}^{\rm f}\left(\sum_iw_R(i)\sigma_i\right)^2,\quad
 W_R=\sum_iw_R(i),\quad\lambda_R=C_R/W_R .
 \tag{EFNR15}
\]
The variance \(C_R\) is always the original critical one, even when the current and spin law below are at \(\beta<\beta_c\). It is positive and finite at each \(R\). GKS and source restriction give \(V_{H,\beta}(w_R)\le C_R\).

For \(\ell=d,\Delta\), define the finite original row
\[
 A^\ell_{H,\beta,R}
  =\sum_{y\in H}G_{H,\beta}(0,y)
       E_{H,\beta,0}^{\varnothing,B_{0y}}
          \ell_{H,C_0^{12}}(w_R|_H).
 \tag{EFNR16}
\]
Every source law and its prefactor depend on \(y\). No common source law is substituted across the sum. We have
\(0\le A^d_H\le A^\Delta_H\le C_R\chi_H(\beta)\),
where \(\chi_H(\beta)=\sum_{y\in H}G_{H,\beta}(0,y)\).

In the homogeneous field \(t\ge0\), \(t\ge t w_R(i)\) at every site, so EFNR9 and EFNR14 give
\[
 \frac{d}{dt}m_{H,\beta}(t;0)
 =\sum_{y\in H}\Gamma_{H,\beta,t}(0,y)
 \le\chi_H(\beta)-c_0a(t,C_R)A^\Delta_{H,\beta,R}.
\]
Using \(m_{H,\beta}(0;0)=0\), integrate on the finite graph:
\[
 m_{H,\beta}(h;0)
 \le h\chi_H(\beta)
   -c_0A^\Delta_{H,\beta,R}
                   \int_0^h\frac{t^2}{2}e^{-t^2C_R/2}\,dt .
 \tag{EFNR17}
\]
Replacing \(A^\Delta\) by \(A^d\) gives the exterior-only relaxation. The row is zero-field and independent of \(t\); an endpoint covariance has not been substituted for its integral.

## 5. Complete-component convergence at fixed subcritical parameters

The original free zero-field susceptibility \(\chi(\beta)=\sum_yG_\beta(0,y)\) is finite at every fixed \(0<\beta<\beta_c\), by the sharpness input retained in ZCC. ZCC13 constructs the fixed-source free current process by finite-edge generating functions, with total variation convergence of every finite count vector. We now need more than that local statement because the deletion observable depends on the whole component.

Fix \(\beta,R,y\) first. A fixed finite positive-coupling path gives \(G_{H,\beta}(0,y)\ge g_y>0\) on all sufficiently large cubes; \(g_0=1\). Finite one-visit switching (ZCC17) gives
\[
 G_{H,\beta}(0,y)\,P_H(z\in C_0^{12})
    =G_{H,\beta}(0,z)G_{H,\beta}(z,y).
 \tag{EFNR18}
\]
Since each correlation is at most one and \(G_H\le G_\beta\), summing \(z\) yields
\[
 E_H|C_0^{12}|\le\chi(\beta)/g_y.
 \tag{EFNR19}
\]
A connected nearest-neighbor component rooted at zero which exits the cube of radius \(M\ge1\) has at least \(M\) vertices. Its exit probability is therefore at most \(\chi(\beta)/(g_yM)\), uniformly in the containing cube. This is a fixed-source, fixed-\(\beta\) bound, not a bound uniform as \(\beta\uparrow\beta_c\) or \(y\) moves.

In the limiting local current process, the components formed with only edges in a fixed inner cube have the same size bound. They increase to the full component. Monotone convergence proves EFNR19 for that component too, so it is finite almost surely. Local parity and its finite zero cut imply that it contains \(y\). No critical component finiteness is asserted.

For each finite connected vertex set \(C\) containing \(0,y\), the event that it is the complete component is a finite-edge event: the internal union connects \(C\) and every incident cut edge has both counts zero. On a locally finite graph this event is determined by finitely many count coordinates. Its probability converges by the finite-vector total variation convergence. There are only finitely many candidate \(C\)'s inside any fixed inner cube, and the complementary probability is uniformly bounded by EFNR19 and then tends to zero. Consequently
\[
 {\cal L}_H(C_0^{12})\longrightarrow{\cal L}_\beta(C_0^{12})
 \quad\hbox{in total variation on finite vertex sets}.
 \tag{EFNR20}
\]
This is not total variation convergence of the entire infinite current configuration.

For a fixed finite \(C\), let \(G_\beta^{\,\mathbb Z^3\setminus C}\) be the zero-field free two-point limit on the actual induced hole graph. It exists by ordinary GKS exhaustion. Define \(d_{\beta,C}(w_R)\) and \(\Delta_{\beta,C}(w_R)\) by EFNR3 with the infinite original and hole correlations. The ordered sums converge absolutely because \(\sum_iw_R(i)<\infty\), and satisfy \(0\le d\le\Delta\le C_R\).

For this fixed \(C,R,\beta\), the finite original and hole correlations converge at every pair, and \(w_R(i)w_R(j)\) is a summable dominating function. Hence each finite loss tends to its stated infinite counterpart. Combine this pointwise convergence on finite sets with EFNR20 and the common bound \(C_R\): first restrict to a finite collection of component sets with arbitrarily high probability, pass there, then bound the complement. This proves convergence of each fixed-\(y\) loss expectation. Finally,
\(G_{H,\beta}(0,y)E_H\ell\le C_RG_\beta(0,y)\) is summable in \(y\). Thus
\[
 A^\ell_{H,\beta,R}\longrightarrow
 A^\ell_{\beta,R}:=
 \sum_yG_\beta(0,y)
 E_{\beta,0}^{\varnothing,B_{0y}}\ell_{\beta,C_0^{12}}(w_R),
 \qquad
 0\le A^d_{\beta,R}\le A^\Delta_{\beta,R}\le C_R\chi(\beta).
 \tag{EFNR21}
\]
The constants needed for component tightness may depend on \(y,\beta\); the last summable domination avoids any claim that those constants are uniform.

Positive-field free exhaustion gives \(m_{H,\beta}(h;0)\to m_\beta(h)\) at fixed \(\beta,h>0\), while \(\chi_H(\beta)\uparrow\chi(\beta)\). Passing EFNR17 now proves the same integrated inequality with infinite-volume \(m,\chi,A^\Delta\), and its weaker \(A^d\) version. All source, hole, component and row passages have been completed before any scale limit. No infinite partition quotient or infinite-volume field derivative is used.

## 6. What the full loss adds: a precise fourth-cumulant row

Let \(F_i=\sum_j f_jG_H(i,j)\). Directly splitting the ordered variance sum gives
\[
 \Delta_{H,C}(f)=d_{H,C}(f)+T_{H,C}(f),\qquad
 T_{H,C}(f)=2\sum_{i\in C}f_iF_i
                 -\sum_{i,j\in C}f_if_jG_H(i,j)\ge0.
 \tag{EFNR22}
\]
The last sign follows also by writing \(T\) as the sum over ordered pairs with at least one label in \(C\).

There is an exact identity for the fixed-source full loss. Apply two derivatives in the finite field \(\rho f\) to EFNR14 at zero:
\[
 G_H(x,y)E_H^{\varnothing,B_{xy}}\Delta_{H,C_x^{12}}(f)
 =-\frac12\kappa_{4,H}(\sigma_x,\sigma_y,X_f,X_f).
 \tag{EFNR23}
\]
Indeed every first derivative of \({\cal R}\) vanishes by spin flip, and
\((\log{\cal R}_{H,\rho f}(C))''|_{\rho=0}
 =V_D(f_D)-V_H(f)=-\Delta_{H,C}(f)\).
The second derivative of its square is therefore \(-2\Delta\). The left covariance's second field derivative is the stated fourth cumulant. These are finite analytic identities. Derivatives from \(\rho\ge0\) suffice, or one can use the earlier CL signed-field identity. The case \(x=y\) includes the repeated spin rather than deleting the root.

Multiply EFNR23 by \(f_xf_y/V_H(f)\) and sum over \(x,y\), when \(V_H(f)>0\). Its left side is then the original Gaussian endpoint mixture with density \(f_xf_yG_H(x,y)/V_H(f)\), giving the already published NW19 identity
\(E_{{\cal Q}_f}\Delta=\delta_f V_H(f)\), with
\(\delta_f=-\kappa_4(X_f)/(2V_H(f)^2)\).
This credit belongs to NW. Its endpoint mixture is different from the fixed-root subcritical row EFNR16.

At each fixed \(\beta,R,y\), source summability passes the spin fourth cumulant to the original infinite free law, and Section 5 passes its component side. EFNR23 bounds its absolute value by \(2C_RG_\beta(0,y)\). Consequently its full \(y\)-sum is absolutely convergent and
\[
 A^\Delta_{\beta,R}
 =-\frac12\sum_y
       \kappa_{4,\beta}(\sigma_0,\sigma_y,X_R,X_R),\qquad
 A^d_{\beta,R}=A^\Delta_{\beta,R}
 -\sum_yG_\beta(0,y)E_{\beta,0}^{\varnothing,B_{0y}}T_{\beta,C_0^{12}}(w_R).
 \tag{EFNR24}
\]
Here \(X_R\) is evaluated under the displayed \(\beta\) law; only the normalization \(C_R\) is critical. This is a limit of finite identities, not a derivative of an infinite magnetization. It separates an actual full fourth response from the exterior fraction still required if one uses only \({\cal D}\).

## 7. Exact original-scale magnetic coefficient

Fix \(s>0,u\ge2\), and retain every real \(R\) large enough that
\[
 \beta_R=\beta_c-\frac{s}{6\lambda_R}>0,\quad
 h_R=\frac{u}{\sqrt{C_R}},\quad
 q_R(s,u)=\frac{m_{\beta_R}(h_R)}{h_R\lambda_R},\quad
 E_R(u)=\frac{m_{\beta_c}(h_R)}{h_R\lambda_R},\quad
 D_R(s)=\frac{\chi(\beta_R)}{\lambda_R},\quad
 {\cal A}^{\ell}_R(s)=\frac{A^\ell_{\beta_R,R}}{\lambda_RC_R}.
 \tag{EFNR25}
\]
The all-real source facts \(W_R\asymp R^3\), \(C_R\asymp R^3\chi_{\beta_c}(R)\), \(\lambda_R\to\infty\) and \(\lambda_R\le CR^2\) are the unchanged GFR/MCF/ZCC inputs. In particular this is an all-real tail. There is no assumed bound on the full subcritical \(\chi(\beta_R)\). This magnetic \(\lambda_R=C_R/W_R\) is not the rooted response used by the clock manuscripts.

Substitute \((\beta,h)=(\beta_R,h_R)\) only after Section 5. With \(v=t\sqrt{C_R}\), the normalized coefficient is exactly
\[
 \kappa(u)=\frac{c_0}{2u}\int_0^u v^2e^{-v^2/2}\,dv>0,
 \qquad
 \boxed{\quad
 q_R(s,u)\le D_R(s)-\kappa(u){\cal A}^{\Delta}_R(s)
             \le D_R(s)-\kappa(u){\cal A}^{d}_R(s).
 \quad}
 \tag{EFNR26}
\]
There is no asymptotic \(\tanh\) replacement, no \(h_R\le1\) restriction and no scale-dependent error in \(\kappa(u)\). The two actual normalized losses satisfy
\(0\le{\cal A}^d_R\le{\cal A}^\Delta_R\le D_R\).

The bounds \(z e^{-z}\le e^{-1}\) and EFNR7 give
\[
 0<\kappa(u)\le 2/e-1/e^2<1,\qquad
 D_R-\kappa(u){\cal A}^{\ell}_R
       \ge(1-e^{-1})^2D_R\quad(\ell=d,\Delta).
 \tag{EFNR27}
\]
Thus either displayed linear upper certificate can be bounded on a family only if \(D_R\) is bounded there. If \(D_R\) is unbounded along a family, that certificate is unbounded there too. This is a limitation of this explicit certificate, not a lower bound on \(q_R\), and not an assertion that the actual \(D_R\) is unbounded.

For example, an actual estimate of
\(D_R-\kappa(u){\cal A}^\Delta_R\le A/(1+sA)\)
on an all-real tail would imply \(q_R\le A/(1+sA)\). The retained finite GHS coupling barrier MCF13 then gives \(E_R(u)\le A\), since \(s q_R<1\). Choosing \(A=1+\varepsilon_{\rm GFR}(u)\) invokes the published GFR positive Binder implication. Its antecedent remains unpaid. Later wider GWT/SAG thresholds also retain their original upper premises; none is silently used as a proved response estimate here.

## 8. Limits of the geometric substitution and source boundary

On a finite graph, put \(B_C(i,j)=G_H(i,j)-1_{i,j\notin C}G_D(i,j)\). This matrix has nonnegative entries. It need not be positive semidefinite: if \(i\in C\), \(j\notin C\), and \(G_H(i,j)>0\), its principal two-site block is
\[
 \begin{pmatrix}1&G_H(i,j)\\G_H(i,j)&0\end{pmatrix},
\]
whose determinant is negative. Hence no projection or Loewner order for this deletion matrix is being used. This does not dispute the different published DSS fourth-cumulant matrix theorem.

An exterior field on a single remaining site \(z\) also shows why arbitrary hard prediction cannot replace \({\cal D}\). Zero-field spin flip gives
\(L_H(t1_{\{z\}})=L_D(t1_{\{z\}})=\cosh t\), hence \({\cal D}=1\).
Yet for \(i\in C\) connected to \(z\),
\(E[\sigma_z\mid\sigma_i]=G_H(z,i)\sigma_i\) and its squared prediction has positive mean \(G_H(z,i)^2\). This is a finite comparison of two different observables. It neither refutes an original Gaussian-profile averaged inequality nor pays its needed exterior fraction.

The full loss EFNR24 and the exterior loss EFNR21 are therefore concrete actual-model quantities, with correct normalizers and limit order. They have not been shown to yield a fixed response reduction strong enough to close EFNR26. No positive native witness, non-Gaussian continuum field, fixed pure-power exponent, unique full-mesh limit, separated smooth kernels, full OS/clustering package or Möbius/SCT covariance follows from this manuscript. The previously paid implication from the correct field-law limit to the required Schwartz mixed moments is retained.

## Direct sources and reading boundary

All five source pairs below were fetched again at the listed immutable refs and read in full by this author, including the paired complete reviews. This is source reading, not a new ancestor review vote. The new source ledger records exact Git/SHA256/byte identities and display recovery. Long primary ancestors cited inside these manuscripts were not newly read in full or independently re-proved here.

1. Own GFR main and full review, at 075aeab9bfbb1950695337fe09aac18f0d47a174: [Gaussian field removal](https://github.com/TheorySwampland/ising-model/blob/075aeab9bfbb1950695337fe09aac18f0d47a174/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/gaussian-field-removal.md) and work/review-gaussian-field-removal.md. Used for the explicit original-source conventions, inherited all-ratio Gaussian bounds and conditional Binder margin.
2. Own MCF main and full review, same immutable ref: [critical radial magnetic coupling flow](https://github.com/TheorySwampland/ising-model/blob/075aeab9bfbb1950695337fe09aac18f0d47a174/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/critical-radial-magnetic-coupling-flow.md) and work/review-critical-radial-magnetic-coupling-flow.md. Used only for its credited finite general-graph GHS scope, original source estimates and finite coupling barrier; no radial GHS theorem.
3. Own ZCC main and full review, at actual research batch99 34a52b18a51842d9b1ecde276df4c6f42626d4ab: [zero-field complete-component response](https://github.com/TheorySwampland/ising-model/blob/34a52b18a51842d9b1ecde276df4c6f42626d4ab/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/zero-field-complete-component-response.md) and work/review-zero-field-complete-component-response.md. Direct finite identity, local fixed-source construction, one-visit switching and fixed-subcritical sharpness scope.
4. P335 NW main and full review, at b883edded72866a889c6f40cf63433a7aad4c704: [native witness response](https://github.com/TheorySwampland/ising-model/blob/b883edded72866a889c6f40cf63433a7aad4c704/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/native-witness-response.md) and work/native-witness-review.md. Prior complete-component ratio, exact full deletion fourth moment and the distinction from actual Gaussian output likelihood. Its historical programs were not executed or used as proof here.
5. P333 CL main and full review, at 472fd74f18c1200ea51e901e61199aec39289567: [conditional current likelihood](https://github.com/TheorySwampland/ising-model/blob/472fd74f18c1200ea51e901e61199aec39289567/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/conditional-current-likelihood-and-erasure-budget.md) and work/review-conditional-current-likelihood-and-erasure-budget.md. Earlier normalized signed-field identity and HP attribution. HP is received through the fully read CL/NW proofs; no new whole HP reading is claimed.

The current 817-byte AGENTS was read in full; AGENTS2 was not opened. The exact original 2616-byte problem is unchanged. All new mathematics above is analytic. No mathematical program, numerical probe, graph enumeration, symbolic/formal check or received helper was executed. Code performed text, JSON, identity, path and tree bookkeeping only. This author has contributed to old GFR and is the author of this new re-derivation; neither role can be counted as an independent review of this manuscript. A new nonauthor whole review is required for its adoption.
