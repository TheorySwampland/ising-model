# Critical radial magnetization through a GHS coupling flow

Unit **Ising 3.3.2**, prospective publication batch **90**. Author **/root/batch90_magnetic**. Formation checkpoint **3f4424e14234e47fa5fc8c49252d5959a7e515cd**. Status: complete analytic author candidate for a separate full nonauthor review. The original critical three-dimensional Ising non-Gaussian conformal-limit problem remains **OPEN**.

## 1. Result and relation to the current magnetic obstruction

RFM proves a quantitative comparison between the actual logarithmic radial Gibbs state at the original coupling \(\beta_c\) and the original critical Ising magnetization. Its finite heat-bath argument pays an added interaction row \(D\) by a field increment \(D\). Here the classical Ising GHS inequality permits a smaller payment controlled by the magnetization itself. The proof works on each finite graph, even with nonuniform couplings and fields. Its finite comparison constant is independent of the graph's size.

As a consequence, write \(m(h)=m_c(h)\) for the original dimensionless homogeneous Ising magnetization and \(m_t(h)\) for the same actual radial thermodynamic magnetization used in RFM. At fixed \(h_*>0\), whenever \(m(h)/(th)\) is sufficiently small,
\[
 \left|\frac{m_t(h)}{m(h)}-1\right|
 \le \frac{K}{t}\left(1+\frac{m(h)}h\right),
 \qquad 0<h\le h_*.
 \tag{MCF1}
\]
The exact inequalities and constants are given below. No magnetic exponent, critical susceptibility, or GHS theorem for the radial field is assumed.

For the original full Gaussian source, put
\[
 w_R(x)=e^{-|x|^2/(2R^2)},\quad
 X_R=\sum_xw_R(x)\sigma_x,\quad
 W_R=\sum_xw_R(x),\quad C_R=EX_R^2,\quad
 \lambda_R=\frac{C_R}{W_R},
 \qquad R\ge1\text{ real}.
 \tag{MCF2}
\]
The symbol \(\lambda_R\) in this note is this variance-to-mass ratio; it is not the older WS notation \(F_R(0)\). Define
\[
 E_R(u)=\frac{W_Rm(u/\sqrt{C_R})}{u\sqrt{C_R}},
 \qquad
 E^{\rm rad}_{R,t}(u)
 =\frac{W_Rm_t(u/\sqrt{C_R})}{u\sqrt{C_R}}.
 \tag{MCF3}
\]
For every choice \(t_R/\lambda_R\to\infty\), boundedness of either response on a fixed positive compact \(u\)-interval implies boundedness of the other and their uniform relative agreement. Thus the existence of one fixed amplitude \(u_0\ge2\) with an eventual margin below one is equivalent for the two responses under the weaker condition
\[
 \frac{t_R}{C_R/W_R}\longrightarrow\infty.
 \tag{MCF4}
\]
RFM required \(t_R/\sqrt{C_R}\to\infty\) for its unconditional relative comparison. MCF4 is sufficient for the stated bounded-response transfer and margin equivalence; no bounded response or margin is proved here.

MGB shows that the existing scalar magnetic envelope, flat response rows, diverging row bubble and LC modulus do not by themselves force a Binder floor. The present argument uses the actual coupling path of the same reference Ising model, not an abstract scalar envelope alone. The result improves the parameter range of a concrete actual-model comparison; it does not pay the original magnetic margin.

## 2. Finite GHS identity, including the interaction convention

On a nonempty finite set \(V\), let \(J,\Delta\) be symmetric matrices with zero diagonal and nonnegative entries. All couplings are finite. The Gibbs exponent is
\[
 \sum_{\{x,y\}\subset V}J_{xy}\sigma_x\sigma_y
 +\sum_{x\in V}b_x\sigma_x,
 \qquad \sigma_x\in\{-1,1\}.
 \tag{MCF5}
\]
Every unordered pair is counted once. Write \(m_x=E\sigma_x\) and
\(C_{xy}=\operatorname{Cov}(\sigma_x,\sigma_y)\).
At nonnegative fields, finite Ising GKS/FKG gives \(m_x,C_{xy}\ge0\), while GHS gives
\[
 \kappa_3(\sigma_x,\sigma_y,\sigma_z)\le0 .
 \tag{MCF6}
\]
This includes repeated labels. The general finite-graph GHS theorem is a credited classical input; the proof below does not assume it for a continuous-spin measure.

For the finite family \(J+s\Delta\), differentiating its finite partition function at fixed field gives
\[
 \begin{aligned}
 \partial_s m_x
 &=\sum_{\{y,z\}}\Delta_{yz}
     \operatorname{Cov}(\sigma_x,\sigma_y\sigma_z)\\
 &\le\sum_{\{y,z\}}\Delta_{yz}
          (m_yC_{xz}+m_zC_{xy})
 =\sum_z C_{xz}\sum_y\Delta_{zy}m_y
 =(C\Delta m)_x .
 \end{aligned}
 \tag{MCF7}
\]
Indeed
\(\operatorname{Cov}(\sigma_x,\sigma_y\sigma_z)
=\kappa_3(\sigma_x,\sigma_y,\sigma_z)+m_yC_{xz}+m_zC_{xy}\).
The unordered-edge sum in MCF7 already supplies both terms of the ordered matrix expression. There is no further factor two.

For any finite differentiable field path \(b(s)\ge0\), the same calculation gives
\[
 \frac d{ds}m_x(J+s\Delta,b(s))
 \le\bigl[C(s)(\Delta m(s)+b'(s))\bigr]_x.
 \tag{MCF8}
\]
All derivatives are finite sums. No derivative of an infinite-volume expectation has been taken.

## 3. A finite vector barrier

**Lemma 1.** Fix nonnegative vectors \(a,b,M\) such that
\[
 m(J,b)\le M,\qquad b-\Delta M\ge a\ge0
 \quad\text{coordinatewise}.
 \tag{MCF9}
\]
Then
\[
 m(J+\Delta,a)\le M
 \quad\text{coordinatewise}.
 \tag{MCF10}
\]
This is a magnetization comparison, not a stochastic-order assertion for all spin observables.

**Proof.** Let \(b(s)=b-s\Delta M\), \(0\le s\le1\). Its coordinates stay nonnegative by MCF9. Let \(m(s)=m(J+s\Delta,b(s))\), and put
\[
 g(s)=\max_{x\in V}(m_x(s)-M_x)_+,\qquad
 D=\max_x\sum_y\Delta_{xy}<\infty .
\]
Every \(m_x(s)\) is continuously differentiable, so \(g\) is locally Lipschitz. Because \(C(s)\) and \(\Delta\) have nonnegative entries, MCF8 implies
\[
 m_x'(s)
 \le\sum_z C_{xz}(s)\sum_y\Delta_{zy}(m_y(s)-M_y)
 \le D\,g(s)\sum_z C_{xz}(s)
 \le D|V|\,g(s).
 \tag{MCF11}
\]
The last bound uses \(|C_{xz}|\le1\), from Cauchy–Schwarz and unit spins. Since \(m_x(0)-M_x\le0\), integration gives
\[
 g(s)\le D|V|\int_0^s g(r)\,dr .
\]
For example, the nonnegative function \(G(s)=\int_0^s g(r)\,dr\) obeys \(G(0)=0\) and \(G'\le D|V|G\); multiplying by \(e^{-D|V|s}\) proves \(G=g=0\). Hence \(m(J+\Delta,b-\Delta M)\le M\). Decreasing the field to \(a\) gives MCF10 by nonnegative covariance monotonicity. \(\square\)

The proof allows arbitrary finite geometry and nonuniform added interactions. Its finite intermediate Gronwall constant contains \(|V|\), but the final assertion MCF10 contains no volume constant or error. It therefore passes to a thermodynamic limit by inequalities, without a volume-dependent limiting remainder. The case \(M=0\) is included, with no division by magnetization. At zero free field both finite models are spin-flip symmetric.

For a scalar bound \(M_0\ge\max_x m_x(J,v\mathbf1)\), it follows that
\[
 v-DM_0\ge h\ge0
 \quad\Longrightarrow\quad
 \max_xm_x(J+\Delta,h\mathbf1)\le M_0.
 \tag{MCF12}
\]
Here \((\Delta M_0\mathbf1)_x\le DM_0\). The literal vector barrier uses \(b-\Delta M\); MCF12 only decreases its final field further to the stated constant \(h\).

## 4. Nonlinear perturbation bound against a fixed Ising reference

Let \(m_0:(0,\infty)\to(0,1]\) be an upper bound for every finite reference magnetization at homogeneous field \(v>0\):
\[
 \max_{x\in V}m_x(J_V,v\mathbf1)\le m_0(v).
\]
Assume \(m_0\) is nondecreasing and obeys
\(m_0(av)\le a m_0(v)\) for \(a\ge1\).
The original homogeneous critical magnetization has these properties by finite volume comparison and GHS concavity. So do the original subcritical homogeneous magnetizations used below.

**Lemma 2.** If \(\Delta_V\ge0\) has added row sum at most \(D\), then, for every \(h>0\) with
\[
 k=\frac{Dm_0(h)}h<1,
\]
one has
\[
 \max_{x\in V}m_x(J_V+\Delta_V,h\mathbf1)
 \le \frac{m_0(h)}{1-Dm_0(h)/h}.
 \tag{MCF13}
\]

**Proof.** Set \(v=h/(1-k)\) and \(M_0=m_0(v)\). By the assumed scalar property,
\[
 M_0\le\frac{m_0(h)}{1-k},\qquad
 v-DM_0\ge\frac{h-Dm_0(h)}{1-k}=h.
\]
Apply MCF12 at these fixed finite values. No finite susceptibility bound appears. \(\square\)

More generally MCF12 gives the variational bound
\[
 \max_xm_x(J_V+\Delta_V,h\mathbf1)
 \le \inf_{\substack{v>0\\v-Dm_0(v)\ge h}}m_0(v)
 \tag{MCF14}
\]
whenever the set on the right is nonempty. MCF13 is the explicit bound obtained from concavity. No assertion of optimality is made.

All applications in this note use free finite reference graphs. A fixed plus boundary can also be included in Lemma 1 as its actual nonnegative boundary field, but its magnetization must then be bounded in MCF9; it cannot be silently bounded by an infinite zero-field free mean. For the present free graphs, GKS increases vertices and couplings to the infinite homogeneous reference state at each fixed positive field. That provides the upper envelope required in Lemma 2.

## 5. Actual radial state and retained finite comparison

Fix the original cubic coupling \(\beta=\beta_c>0\). Following RP, GW and the corrected RFM, put
\[
 d=6\beta,\quad q=t+d,\quad
 s_t=\sqrt{q/t},\quad
 \ell_t=\sqrt{(t+1)/q},\quad
 D_t^+=d^2/q,\quad
 D_t^-=d(1-\ell_t^2)_+
       =d(d-1)_+/q,\quad
 a_t=\min\{1,\ell_t^2\},
 \qquad t>0.
 \tag{MCF15}
\]
No numerical critical coupling or assumed sign of \(d-1\) is needed.

For a finite \(H\subset\mathbb Z^3\), retain exactly
\[
 d\nu_{t,H,h}(\phi)\propto
 \prod_{x\in H}|\phi_x|^t
 \exp\left[
 -\frac q2\sum_{x\in H}\phi_x^2
 +\beta\sum_{\substack{\{x,y\}\subset H\\x\sim y}}\phi_x\phi_y
 +h\sum_{x\in H}\phi_x\right]d\phi .
 \tag{MCF16}
\]
The diagonal \(q\) remains unchanged at boundary sites. RP constructs its zero-exterior thermodynamic limit with all local polynomial moments at every fixed \(t>0,h\ge0\). Define \(m_t(h)\) by its one-site mean. This is the actual state used in RFM, with the containing-volume limit completed before any limit in \(t\) or in the original source scale. No uniqueness theorem for every radial Gibbs state is assumed.

The finite lower Wells comparison is
\[
 E_{\nu_{t,H,h}}\phi_x
 \ge\ell_t\,\langle\sigma_x\rangle_{\ell_t^2J_H,\ell_th},
 \qquad J_H=\beta A_H.
 \tag{MCF17}
\]
The finite upper model has Gaussian–Bernoulli a priori law
\(\sqrt{t/q}\,\varepsilon+q^{-1/2}Z\).
Its exact Gaussian integration gives
\[
 \Sigma_H=(qI-J_H)^{-1},\quad
 T_H=\sqrt{tq}\,\Sigma_H,\quad
 K_H=tJ_H\Sigma_H,
\]
\[
 E_{\nu_{t,H,h}}\phi_x
 \le h(\Sigma_H\mathbf1)_x
 +\sum_y(T_H)_{xy}
   \langle\varepsilon_y\rangle_{K_H^{\rm off},hT_H\mathbf1}.
 \tag{MCF18}
\]
Only the diagonal of \(K_H\) is removed. The independent Gaussian mean in MCF18 is retained.

RP35–RP39 and GW4/GW23 prove these comparisons by their full Wells cones and finite noncompact integrability argument. GW25–GW28 and RFM11–RFM13 prove the exact Gaussian identity and
\[
 \Sigma_H\mathbf1\le t^{-1}\mathbf1,\quad
 T_H\mathbf1\le s_t\mathbf1,\quad
 K_H^{\rm off}\le J_H+\Delta_H,\quad
 \Delta_H\ge0,\quad
 \max_x\sum_y(\Delta_H)_{xy}\le D_t^+.
 \tag{MCF19}
\]
Indeed the off-diagonal terms of \(t\sum_{n\ge2}J_H^n/q^n\) suffice, with row bound \(t\sum_{n\ge2}(d/q)^n=d^2/q\). These are credited finite premises, including their exact containing-set and field scope.

## 6. Critical nonlinear magnetization sandwich

Write \(m(h)=m_c(h)\). The established original input gives
\[
 \tanh h\le m(h)\le1,\quad
 m(0+)=0,\quad
 m\text{ nondecreasing and concave}.
\]
Finite positive-field free and plus limits of the original Ising model agree. Concavity is inherited from finite GHS by pointwise positive-field limits. It does not require differentiating the infinite model.

**Theorem 3.** For every \(t>0,h>0\),
\[
 \boxed{\quad
 m_t(h)\ge
 \frac{a_t m(h)}{1+D_t^-m(h)/h}.
 \quad}
 \tag{MCF20}
\]
When \(D_t^+m(h)/h<1\), there is also the upper bound
\[
 \boxed{\quad
 m_t(h)\le\frac ht+
 \frac{s_t^2m(h)}{1-D_t^+m(h)/h}.
 \quad}
 \tag{MCF21}
\]

**Upper proof.** In MCF18, increase the nonnegative sign field to \(s_th\) and the sign couplings to \(J_H+\Delta_H\) by GKS. Lemma 2 applies to the fixed original envelope \(m\) at field \(s_th\). Concavity gives
\[
 \frac{m(s_th)}{s_th}\le\frac{m(h)}h,\qquad
 m(s_th)\le s_tm(h).
\]
Thus the assumed denominator condition suffices for that lemma, and every sign mean in MCF18 is at most
\[
 \frac{s_tm(h)}{1-D_t^+m(h)/h}.
\]
Use MCF19 and take the actual radial exhaustion at the fixed \(t,h\). This proves MCF21, retaining \(h/t\).

**Lower proof.** If \(\ell_t\ge1\), increase both the Ising couplings and the field in MCF17 from \(J_H,h\). Exhaustion gives \(m_t(h)\ge\ell_tm(h)\ge m(h)\). Here \(a_t=1,D_t^-=0\), so MCF20 follows.

Suppose \(\ell_t<1\). Let \(m_-(v)\) be the original homogeneous Ising magnetization at coupling \(\ell_t^2\beta_c\), with dimensionless field \(v>0\). It is a subcritical Ising reference at this fixed \(t\); positive-field free limits and concavity are standard original Ising inputs. Adding \((1-\ell_t^2)J_H\) gives the original coupling, with row sum at most \(D_t^-\). Put \(x=m_-(h)\), \(y=m(h)\).

If \(D_t^-x/h<1\), Lemma 2 followed by original Ising exhaustion gives \(y\le x/(1-D_t^-x/h)\). Rearrangement yields
\[
 x\ge\frac{y}{1+D_t^-y/h}.
\]
If \(D_t^-x/h\ge1\), the same lower bound follows from
\(x\ge h/D_t^->y/(1+D_t^-y/h)\).
Consequently it holds without a smallness hypothesis. Concavity of \(m_-\) from zero gives \(m_-(\ell_th)\ge\ell_t m_-(h)\). The fixed-\(t,h\) limit of MCF17 now proves MCF20 with \(a_t=\ell_t^2\). \(\square\)

The comparison denominators use \(m(h)/h\), which is finite at every positive field. They never use the infinite zero-field susceptibility. Both sides are compared to \(m_c\) only after the prescribed fixed-\(t,h\) thermodynamic passages.

## 7. Relative error and a genuinely smaller field-dependent regime

For fixed \(h_*>0\), put \(c_*=h_*/\tanh h_*\). Then \(h/m(h)\le c_*\) for \(0<h\le h_*\). Define \(k_\pm=D_t^\pm m(h)/h\). MCF20–MCF21 give
\[
 \frac{a_t}{1+k_-}
 \le\frac{m_t(h)}{m(h)}
 \le\frac{c_*}{t}+\frac{1+d/t}{1-k_+}
 \quad(k_+<1).
 \tag{MCF22}
\]
If \(k_+\le1/2\), the excess of the upper expression over one is at most
\(c_*/t+2d/t+2k_+\). The deficit of the lower expression below one is at most
\[
 1-a_t+k_-\le\frac{(d-1)_+}{t}+k_-.
\]
Thus MCF1 holds, for example with
\[
 K=c_*+2d+(d-1)_++2d^2+d(d-1)_+.
 \tag{MCF23}
\]
It follows that \(0<h_t\le h_*\), \(t\to\infty\), and
\[
 \frac{m(h_t)}{t h_t}\longrightarrow0
 \tag{MCF24}
\]
imply \(m_t(h_t)/m(h_t)\to1\). The small-denominator condition is then eventually automatic. Since \(m(h)/h\ge\tanh h/h\ge1/c_*\), condition MCF24 itself implies \(t\to\infty\) if it is not separately stated.

This improves the sufficient relation \(th_t\to\infty\) in RFM. To demonstrate the difference without a magnetic exponent, let \(h\downarrow0\) and choose \(t(h)=\sqrt{m(h)}/h\). Then \(t(h)\to\infty\), using \(m(h)\ge\tanh h\), while
\[
 \frac{m(h)}{t(h)h}=\sqrt{m(h)}\longrightarrow0,
 \qquad t(h)h=\sqrt{m(h)}\longrightarrow0.
\]
The new comparison therefore applies even in this example where the earlier sufficient product condition fails. This choice is only an analytic parameter example in terms of the actual unknown magnetization; it supplies no magnetic power or amplitude bound.

## 8. Original-source comparison at the variance-to-mass scale

Retain exactly MCF2–MCF3. MR5 proves, through all real scales,
\[
 W_R\asymp R^3,\quad C_R\asymp R^3\chi(R),\quad
 \lambda_R\longrightarrow\infty,\quad
 \lambda_R\le C_0R^2,\quad
 \frac{\lambda_R}{\sqrt{C_R}}
 =\frac{\sqrt{C_R}}{W_R}\le C_1R^{-1/2}.
 \tag{MCF25}
\]
Here \(\chi(R)\) is the original truncated spatial susceptibility. These are retained source estimates. No variance of the radial state is substituted.

At \(h=u/\sqrt{C_R}\), one has exactly \(m(h)/h=\lambda_RE_R(u)\). Substitution in MCF20–MCF21 gives
\[
 \boxed{\quad
 E^{\rm rad}_{R,t}(u)\ge
 \frac{a_tE_R(u)}{1+D_t^-\lambda_RE_R(u)} ,
 \quad}
\]
\[
 \boxed{\quad
 E^{\rm rad}_{R,t}(u)\le
 \frac1{t\lambda_R}
 +\frac{s_t^2E_R(u)}{1-D_t^+\lambda_RE_R(u)}
 \quad(D_t^+\lambda_RE_R(u)<1).
 \quad}
 \tag{MCF26}
\]
These pointwise inequalities contain the exact original source mass and variance and require no limit in \(R\).

**Theorem 4.** Fix \(0<u_-\le u_+<\infty\) and a deterministic \(t_R>0\) satisfying \(t_R/\lambda_R\to\infty\) through every real \(R\). If either
\[
 \sup_{\substack{R\ge R_0\\u\in[u_-,u_+]}}E_R(u)<\infty
 \quad\text{or}\quad
 \sup_{\substack{R\ge R_0\\u\in[u_-,u_+]}}
 E^{\rm rad}_{R,t_R}(u)<\infty ,
 \tag{MCF27}
\]
then both bounds hold, and
\[
 \sup_{u\in[u_-,u_+]}
 \left|\frac{E^{\rm rad}_{R,t_R}(u)}{E_R(u)}-1\right|
 \le K'\frac{1+\lambda_R}{t_R}
 \longrightarrow0
 \tag{MCF28}
\]
for all sufficiently large real \(R\). The constant \(K'\) may depend on the finite bound in MCF27, the fixed interval and \(\beta_c\), but not on \(R\).

**Proof, original response bounded.** If \(E_R(u)\le B\), then
\(D_t^+\lambda_RE_R(u)\le d^2B\lambda_R/t_R\to0\), uniformly in \(u\). Since \(\lambda_R\to\infty\), one also has \(t_R\to\infty\). For large \(R\), all fields \(u/\sqrt{C_R}\) lie below a fixed \(h_*\), and MCF1 applies uniformly:
\[
 \left|\frac{E^{\rm rad}}{E_R}-1\right|
 \le\frac K{t_R}(1+\lambda_RE_R)
 \le\frac K{t_R}(1+B\lambda_R).
\]
Every denominator \(E_R\) is positive by \(m(h)\ge\tanh h\). This proves MCF28 and bounds \(E^{\rm rad}\).

**Proof, radial response bounded.** Suppose \(E^{\rm rad}\le B\). The unconditional lower bound in MCF26 implies
\[
 a_tE_R
 \le E^{\rm rad}+D_t^-\lambda_RE^{\rm rad}E_R,
\]
so
\[
 \bigl(a_t-D_t^-\lambda_RE^{\rm rad}\bigr)E_R
 \le E^{\rm rad}.
 \tag{MCF29}
\]
The coefficient in parentheses is at least \(1/2\) for large \(R\), uniformly in \(u\), because \(a_t\to1\) and
\(D_t^-\lambda_R B\le d(d-1)_+B\lambda_R/t_R\to0\).
It follows first that \(E_R\le2B\). The already proved first case then gives MCF28. This order obtains the original bound before using the upper comparison's small-denominator condition; it has no circular boundedness assumption. \(\square\)

For a single fixed \(u_0>0\), the same proof applies with the compact interval reduced to that point. If either response has an eventual bound \(\theta<1\), choose a slightly larger bound still below one and apply MCF28, in the appropriate direction. Consequently:
\[
 \begin{aligned}
 &\exists\,u_0\ge2,\ \theta<1:
       E_R(u_0)\le\theta\text{ eventually for all real }R\\
 &\qquad\Longleftrightarrow\\
 &\exists\,u_0\ge2,\ \widetilde\theta<1:
       E^{\rm rad}_{R,t_R}(u_0)\le\widetilde\theta
       \text{ eventually for all real }R .
 \end{aligned}
 \tag{MCF30}
\]
The same chosen amplitude transfers; the margin and starting scale may change. Positivity allows both margins to be taken in \((0,1)\). No premise in MCF27 or MCF30 is asserted for the actual model.

The unconditional source bound in MCF25 supplies the simple sufficient choice \(t_R=R^{2+\epsilon}\) for any fixed \(\epsilon>0\). More intrinsically, if \(0<\epsilon<1/2\), the choice
\[
 t_R=\lambda_R R^\epsilon
 \quad\text{satisfies}\quad
 t_R/\lambda_R\to\infty,\qquad
 t_R/\sqrt{C_R}\le C_1R^{\epsilon-1/2}\to0 .
 \tag{MCF31}
\]
Thus the new margin equivalence includes an actual range disjoint from the earlier sufficient scale \(t_R/\sqrt{C_R}\to\infty\). The parameter remains the radial pinning strength. It is not a spin observation count, an original-current stopping parameter, or a change to the normalization of the field.

## 9. Relation to the original target and failed shortcuts

LC7 and the original inhomogeneous-to-homogeneous field comparison already prove
\[
 E_R(u_0)\le\theta<1
 \quad\Longrightarrow\quad
 \delta_R\ge\frac3{u_0^2}(\theta^{-1}-1)>0,\qquad
 \delta_R=\frac{3C_R^2-EX_R^4}{2C_R^2}.
 \tag{MCF32}
\]
This is credited prior work. The new theorem enlarges the range in which its unproved premise can be compared with the actual radial state. Neither the original margin nor the radial margin is proved.

Two tempting shortcuts remain invalid. A reference scalar function without domination along the actual common coupling family does not justify Lemma 2; MGB's nonimplication still applies to its stated hypotheses. Also an upper magnetic bound at positive fields cannot be differentiated four times at zero after a thermodynamic limit. The GHS derivatives in this note occur only in finite Ising systems, inside a nonnegative field path. The continuous radial model is used through proved finite Wells inequalities and RP's independently constructed fixed-parameter exhaustion.

An initial alternative was to bound \(m_c(h)\) using a finite plus-boundary magnetization and a zero-field block susceptibility. Such a bound still needs a spatial upper estimate for the plus-boundary term at the source-variance scale. The bounded primary check below did not pay that term in dimension three. That exploratory alternative is not an extra theorem or an input in MCF1–MCF32.

The original non-Gaussian continuum field, fixed pure-power normalization and amplitude, full-real-mesh field-law convergence, smooth separated kernels, scalar OS including clustering and full Möbius/SCT covariance remain open. The previously paid Schwartz mixed-moment implication remains available after the appropriate field-law limit. No extra independent moment/UI gap is introduced.

## 10. Source and formation scope

Every repository source in the following table was fetched read-only at the formation checkpoint above. Complete source bodies were matched to their actual Git blobs and preserved in the assigned intake directory. Reading a prior review is source intake, not a new independent review vote.

| Source | Actual Git blob | Actual reading and use |
| --- | --- | --- |
| Root AGENTS.md | a25aef365903faa0f4faed1f8b6255385620b25d | Complete guide; AGENTS2 was not read |
| Own current ENTRY | 6713483b7a78a9927e3cf30b01c061bd90841a7b | Objective and complete current batch89 section, relevant batch88/87 context and final research/publication instruction; not the entire historical entry |
| Own MGB main | 9e1052ee6bc9017dd681b7db35f85f705d8caab0 | Complete main; scalar nonimplication and its original-model boundary, comparison only |
| Own MGB complete review | b1da1584e4559951e1be8ee9deb8f3a06f8e5401 | Complete direct review and canonical binding, source history only |
| Own batch89 report | b5e820f9d1dde359696109b52b7bdc2aa0c98fb6 | Complete report, actual own88/89 reconciliation and open frontiers |
| Own batch89 magnetic-source intake | 6a7c1441486967e9ba7e194547bca1e70f7aa728 | Complete note; bounded prior magnetic-power check, no new adoption of its unread primary proofs |
| Own batch89 frontier intake | d05d6bb69f0cd7c23ebf2e066dd8b8f3b1d2c3f0 | Complete note; report-level peer scope, no adoption of unread linked proofs |
| Own corrected RFM main | 0a27556c21b770da6955d9be7c88f814bde63bf7 | Complete main; exact density, actual positive-field comparisons and old \(O(t^{-1}(1+h^{-1}))\) scope |
| Own RFM complete review | 4d0660e5ac8994b8ef6cef478d889a53a7174041 | Complete review; the actual one-sentence finite-volume correction remains credited |
| P336 MR main | 656b67288e43c8fc86d6941276f735e669c8e25b | Complete main; original source, all-real-scale estimates, physical reference and matched-amplitude condition |
| P336 LC main | 6ab7dd5a4b84df8275e6c5e7d1bee2a661c3b7f6 | Complete main; credited Jensen/Binder implication and exact source normalization |
| P337 RP main | f32b8eb45ab8e253c9229f15a6eac0782b6c4221 | Complete main; actual thermodynamic construction and finite lower Wells comparison |
| P337 GW main | 7c07936884c3886826403f28cd5f2f535b5981fd | Complete main; upper cone, finite integrability, Gaussian identity and added row budget |

P336 and P337 denote the corresponding unit directories ending in 3.3.6 and 3.3.7. The direct RP/GW review objects and the long primary proofs in their ancestry were not newly read for this candidate. The full RFM review was read, including its reported earlier complete source-review scopes; those reported scopes are not relabeled as this author's new reads. Existing computational checks mentioned in RP/GW were not rerun or used as proof of MCF.

**Classical GHS input.** The general finite-graph statement was freshly read as Theorem 1.5, with Corollary 1.6 and the displayed finite derivative explanation, in F. Camia, C. Garban and C. M. Newman, *The Ising magnetization exponent on \(\mathbb Z^2\) is 1/15*, arXiv:1205.6612v4, 17 June 2013, pp. 3–4, https://arxiv.org/pdf/1205.6612. The field convention on p. 1 and the plus-boundary upper-bound argument through p. 5 were also read. Only the general GHS theorem is adopted; the planar exponent, RSW comparison and planar variance amplitudes are not. The original theorem belongs to Griffiths–Hurst–Sherman (1970), DOI https://doi.org/10.1063/1.1665211; its entire original proof is not claimed newly reconstructed. Coupling/magnetization differential inequalities are classical; the new derivation here specializes them by a finite vector barrier and applies them to the exact actual radial comparison.

**Bounded one-arm check.** D. van Engelenburg, C. Garban, R. Panis and F. Severo, *One-arm exponents of the high-dimensional Ising model*, arXiv:2510.23423v1, 27 October 2025, https://arxiv.org/html/2510.23423v1. The actual introduction through Theorem 1.2, Section 2.4, the complete Section 3.1 lower-bound proof, Section 3.2.1 and its upper-bound-input scope, and Section 4.6.3 were read, with limited adjoining passages. The general one-arm statement there is a lower bound; its magnetic upper input and proved wired upper bound require dimension at least four. The three-dimensional passage retains existence of \(\eta\). This is a scope check, not a complete paper review or a proof that no applicable spatial estimate exists. It supplies no premise in MCF1–MCF32.

The root assigned the original amplitude problem, suggested examining a common-cubic spatial ingredient or the actual radial family, and later requested explicit checks of the finite barrier, nonuniform row bound and noncircular boundedness transfer after receiving this author's proposed coupling-flow route. No root mathematical amendment or formula has been incorporated before this author freeze. The author derived and wrote MCF1–MCF32. An initial progress synopsis used a conservative factor \(2D\); direct unordered-edge bookkeeping sharpened it to \(D\) before the first manuscript save. That is formation history, not a revision of a frozen proof.

All new mathematics is analytic. No mathematical program, numerical integration, simulation, symbolic checker, graph enumeration or formal checker was run. Code was used only to retrieve/save text and verify file identities. All changes are confined to the assigned scratch intake directory; no existing research file, peer unit, repository tree, commit or ref was written. A separate nonauthor must review this entire candidate before adoption.
