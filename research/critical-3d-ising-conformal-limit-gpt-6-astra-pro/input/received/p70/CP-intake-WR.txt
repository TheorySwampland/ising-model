# Event and Laplace weighting can destroy root-current deletion-kernel positivity

2026-10-12 UTC. Ising 3.3.2. Frozen author candidate v4. Author: /root/polarized_loss_route. The coordinating investigator requested the distributional successor, checked the single-site-field block and determinant during formation, and required preservation of the original susceptibility row. The width_successor helper supplied an exact finite-edge small-loss-event example; the present author derived the full-lattice, full-Gaussian extension below. These are formation contributions, not an independent review. This complete author-v4 body is adopted after its own full independent review and actual full-report author acceptance, both preserved in the [complete review record](review-weighted-root-deletion-kernel-obstructions.md).

The new conclusions are two exact obstructions in the actual nearest-neighbor model on the full lattice at every fixed strictly subcritical inverse temperature. A genuine small-loss event for the complete Gaussian can make the averaged zero-field deletion kernel indefinite. The exact EFNR Laplace weight can also make that kernel indefinite, even at a nonnegative single-site field. Neither construction replaces the original source row by a prescribed mask law.

The fourth-cumulant matrix theorem, its absolute-field covariance comparison, and the posterior differentiation machinery were already proved in this unit. They are credited and reconstructed only as needed here. The new obstruction does not change the published same-width first-mean result. It excludes specific proposed distributional shortcuts; the upper inverse-loss estimate and the original non-Gaussian critical conformal-limit goal remain OPEN.

## 1. Finite original law and full-hole quantities

Let H be a finite free zero-field Ising ferromagnet with finite nonnegative pair couplings, with a distinguished physical vertex 0. The normalized spin partition is
\[
 Z_H(b)=2^{-|H|}\sum_{\sigma}
 \exp\!\left(\sum_{\{i,j\}}J_{ij}\sigma_i\sigma_j
                    +\sum_i b_i\sigma_i\right),
 \qquad
 L_H(b)=Z_H(b)/Z_H(0).
 \tag{WR1}
\]
At zero field Z_H(0) equals the vacuum integer-current partition. Put G_H(i,j)=E_{H,0}[\sigma_i\sigma_j] and \(\chi_{H,0}=\sum_yG_H(0,y)\).

For each y with G_H(0,y)>0, take independent original integer currents with source sets \(\{0\}\mathbin{\triangle}\{y\}\) and empty set. Let C be the complete positive-count union component containing the physical root 0. Every positive count, including every positive even count, is retained. When y=0 both currents are vacuum currents, but the repeated physical root remains marked and its component can be the singleton {0}. A zero-correlation channel has zero unnormalized weight and does not require a conditional current probability.

The unnormalized original row is
\[
 \mu_{H,0}(F)=\sum_{y\in H}G_H(0,y)
       E_{H,0}^{\,0y,\varnothing}[F(y,C)],
 \qquad
 \mu_{H,0}(1)=\chi_{H,0}.
 \tag{WR2}
\]
It is important that the source weights are G_H(0,y), with one fixed root. There is no replacement by a same-profile pair average.

For a deterministic C, let D=H\setminus C be its induced free complement. Extend every spin covariance on D by zero at deleted coordinates. Define the zero-field kernel and, for a nonnegative source f, its full deletion loss by
\[
 d_C^0(i,j)=G_H(i,j)-G_D(i,j),\qquad
 \Delta_C(f)=\sum_{i,j}f_if_jd_C^0(i,j).
 \tag{WR3}
\]
GKS and induced-domain monotonicity give \(0\le d_C^0(i,j)\le G_H(i,j)\). They also give entrywise \(d_{C'}^0\ge d_C^0\) when C' contains C. These are entrywise assertions, not matrix order. In particular, \(\Delta_C(f)\ge0\), and it increases under further deletion for f>=0.

The full EFNR ratio is
\[
 R_b(C)=\frac{L_D(b|_D)}{L_H(b)}.
 \tag{WR4}
\]
The denominator contains the complete original field. It is not the exterior-only denominator \(L_H(b1_D)\). With actual field-dependent spin covariances \(\Gamma_{H,b}\), the established complete-component identity is
\[
 \Gamma_{H,b}(0,y)=G_H(0,y)
             E_{H,0}^{\,0y,\varnothing}[R_b(C)^2].
 \tag{WR5}
\]
For nonnegative b this is EFNR14. The finite all-real-field version is already part of the earlier component-ratio calculus used by JD. It can also be obtained directly here: both sides of WR5 are real analytic on \(\mathbb R^H\), their denominators are strictly positive there, and they agree on the open positive orthant. The identity therefore holds on the connected real field space. This is analytic continuation of a finite identity, not a probability on signed ghost currents.

For clarity, complete-component factorization fixes the whole C and leaves two vacuum partitions on D and zero cut-edge counts. If k_{0y}(C) is the internal two-current activity with its specified complete marked component, then its zero-field probability is
\[
 \frac{k_{0y}(C)Z_D(0)^2}
      {Z_H(0)Z_H^{0y}(0)}.
 \tag{WR6}
\]
Here \(Z_H^{0y}(0)=G_H(0,y)Z_H(0)\), including the repeated-root convention. Multiplying WR6 by G_H(0,y) and WR4 squared gives exactly \(k_{0y}(C)Z_D(b)^2/Z_H(b)^2\). This is the normalization in WR5. Positive even counts are not removed by that factorization.

The switching one-visit identity, with the same complete component, is
\[
 G_H(0,y)P_{H,0}^{\,0y,\varnothing}(z\in C)
       =G_H(0,z)G_H(z,y).
 \tag{WR7}
\]
It includes y=0, z=0, and y=z. It is the already established EFNR18 identity, not a multiple-hit estimate.

## 2. Correct differentiation after an event or a Laplace weight

Let \(h(y,C)\in[0,1]\) be a fixed deterministic function of the endpoint and complete component. It is chosen before varying the field. A loss event defined using the original zero-field graph is allowed; the indicator is not differentiated with the field. Put
\[
 {\cal S}_{H,h}(b)=\mu_{H,0}[hR_b^2],\qquad
 {\cal S}_{H}(b)={\cal S}_{H,1}(b)
               =\sum_y\Gamma_{H,b}(0,y).
 \tag{WR8}
\]
For signed directions p,q, define the genuine mean and covariance differences
\[
 \begin{split}
 u_{C,b}(p)&=E_{H,b}[p\cdot\sigma]
                   -E_{D,b|_D}[p|_D\cdot\sigma],\\
 v_{C,b}(p,q)&=\operatorname{Cov}_{H,b}(p\cdot\sigma,q\cdot\sigma)
       -\operatorname{Cov}_{D,b|_D}
                    (p|_D\cdot\sigma,q|_D\cdot\sigma).
 \end{split}
 \tag{WR9}
\]
The second line includes the actual field-dependent means. Except at zero field, it is not \(d_C^0(p,q)\). Each of the two Gibbs covariance matrices in WR9 is positive semidefinite. This gives no matrix order for their difference v or for the separately weighted zero-field deletion matrix in Section 5. No positive-semidefinite order for the fixed-hole difference v is assumed.

Direct differentiation of \(\log R_b=\log L_D-\log L_H\) gives
\[
 \begin{split}
 D_pR_b^2&=-2R_b^2u_{C,b}(p),\\
 D_pD_qR_b^2&=R_b^2
       \{4u_{C,b}(p)u_{C,b}(q)-2v_{C,b}(p,q)\}.
 \end{split}
 \tag{WR10}
\]
Thus the exact finite event-weighted identities are
\[
 \begin{split}
 D_p{\cal S}_{H,h}(b)
   &=-2\mu_{H,0}[hR_b^2u_{C,b}(p)],\\
 D_pD_q{\cal S}_{H,h}(b)
   &=\mu_{H,0}\!\left[
       hR_b^2\{4u_{C,b}(p)u_{C,b}(q)-2v_{C,b}(p,q)\}\right].
 \end{split}
 \tag{WR11}
\]
These are elementary specializations of the genuine partition-ratio differentiation underlying JD2--JD11, now written with the literal root row and a fixed event. They are not claimed as a new posterior filtering theorem.

If \(\mu_{H,0}(h)>0\), introduce the probability
\[
 \pi_{H,h,b}(dy,dC)
       =\frac{h(y,C)R_b(C)^2}{{\cal S}_{H,h}(b)}
                         \,\mu_{H,0}(dy,dC).
 \tag{WR12}
\]
Logarithmic differentiation gives
\[
 \begin{split}
 D_p\log{\cal S}_{H,h}(b)&=-2E_\pi u_{C,b}(p),\\
 D_pD_q\log{\cal S}_{H,h}(b)
   &=4\operatorname{Cov}_\pi(u_{C,b}(p),u_{C,b}(q))
                          -2E_\pi v_{C,b}(p,q).
 \end{split}
 \tag{WR13}
\]
The covariance of the mean differences in this formula is positive semidefinite. It does not imply that the last expected covariance difference is positive semidefinite, because the Hessian on the left has no sign supplied here. Dropping either this Hessian or the covariance-of-means term changes the identity.

At zero field both means vanish and v becomes the original zero-field deletion kernel. Consequently
\[
 D_pD_q{\cal S}_{H,h}(0)
              =-2\mu_{H,0}[h\,d_C^0(p,q)].
 \tag{WR14}
\]
For h=1, DSS Corollary 1.3 states \(\Gamma_{H,b}(0,y)\le G_H(0,y)\) for every signed real field. Hence \({\cal S}_H(b)\le\chi_{H,0}={\cal S}_H(0)\); its curvature at zero proves the already known unfiltered kernel positivity.

For an arbitrary event h, the same reasoning gives only
\[
 0\le{\cal S}_{H,h}(b)\le{\cal S}_H(b)\le\chi_{H,0},
 \tag{WR15}
\]
not \({\cal S}_{H,h}(b)\le{\cal S}_{H,h}(0)\). For b>=0, GKS does give R_b(C)<=1 and therefore this latter inequality on the nonnegative orthant. That restricted inequality does not supply the all-signed directional curvature required for a positive-semidefinite matrix. Section 4 exhibits positive curvature in an actual signed direction after a genuine small-loss event.

## 3. Fixed-subcritical infinite volume, full sources, and derivatives

From this section onward use the actual nearest-neighbor Ising model on \(\mathbb Z^3\), each edge with coupling \(\beta\), with
\[
 0<\beta<\beta_c,\qquad
 G(i,j)=G_\beta(i,j),\qquad
 \chi=\sum_yG(0,y)<\infty.
 \tag{WR16}
\]
All limits in this manuscript are first taken at this fixed beta. The zero-field state and every induced-hole state are the free states obtained from actual finite free boxes.

We use the genuine infinite current law and the fixed-subcritical complete-component passage established in EFNR18--EFNR21. The needed mechanism is worth making explicit. Finite-edge integer-current laws converge. For fixed y, the finite one-visit identity yields, in the limiting current law,
\[
 G(0,y)P^{\,0y,\varnothing}(z\in C)
                   \le G(0,z)G(z,y)
 \tag{WR17}
\]
initially by approximating connection by paths in finite edge sets. Summing over z bounds \(E|C|\le\chi/G(0,y)\); thus C is finite almost surely. For a specified finite vertex set F, the event C=F is determined by connectivity inside F and zero counts on its finite edge boundary. Its probability therefore converges by finite-edge convergence. The limiting component law has total mass one, so convergence of all these atoms gives total variation on the countable space of finite vertex sets. This also upgrades WR17 to the exact infinite one-visit identity.

The resulting unnormalized original row and its basic masses are
\[
 \begin{split}
 \mu_0(F)&=\sum_yG(0,y)E_\beta^{\,0y,\varnothing}[F(y,C)],
       &\mu_0(1)&=\chi,\\
 \mu_0[1_{\{z\in C\}}]&=G(0,z)\sum_yG(z,y)
                     =\chi G(0,z),
       &\mu_0(|C|)&=\chi^2.
 \end{split}
 \tag{WR18}
\]
The equality \(G(0,z)\sum_yG(z,y)=\chi G(0,z)\) uses translation invariance of the full infinite model. On a finite free graph the corresponding mass is \(G_H(0,z)\chi_{H,z}\); its susceptibility row cannot be replaced by \(\chi_{H,0}\) without justification.

For any real \(b\in\ell^1(\mathbb Z^3)\), define
\[
 L(b)=E_{\beta,0}\exp\!\left(\sum_i b_i\sigma_i\right),\qquad
 L_D(b|_D)=E_{\beta,D,0}\exp\!\left(\sum_{i\in D}b_i\sigma_i\right).
 \tag{WR19}
\]
These are bounded-spin expectations in genuine infinite-volume states. There is no quotient of formal infinite partition functions. Since the base states are spin-flip symmetric, for \(\|b\|_1\le B\),
\[
 1\le L(b),L_D(b|_D)\le e^B,\qquad
 e^{-B}\le R_b(C)\le e^B.
 \tag{WR20}
\]
This class includes a complete Gaussian field and a single-site field. A nonzero homogeneous infinite field is not an \(\ell^1\) field and is not included in this differentiation theorem.

Use the actual tilted spin states defined by WR19 in WR9. For signed \(p,q\in\ell^1\), covariance Cauchy--Schwarz and bounded spins give, uniformly in every finite C,
\[
 |u_{C,b}(p)|\le2\|p\|_1,\qquad
 |v_{C,b}(p,q)|\le2\|p\|_1\|q\|_1.
 \tag{WR21}
\]
Consequently, throughout \(\|b\|_1\le B\),
\[
 \begin{split}
 |D_pR_b^2|&\le4e^{2B}\|p\|_1,\\
 |D_pD_qR_b^2|&\le20e^{2B}\|p\|_1\|q\|_1.
 \end{split}
 \tag{WR22}
\]
The deterministic factor \(\chi<\infty\) pays the complete original source sum for these bounds.

Here is the full order of passage. First fix beta,b,p,q and a finite component C. Uniform \(\ell^1\) tails of the fields and probes, together with local free-state convergence on the original graph and its fixed induced hole, give convergence of all partition ratios, means, covariances, and derivatives in WR10. For a fixed y, truncate to finitely many component atoms and use complete-component total variation for the rest; WR20--WR22 dominate the tails. Finally sum in y using \(G_H(0,y)\le G(0,y)\) and its summability. This proves the infinite versions of WR5 and WR8--WR14, with \(\mu_0\) in place of \(\mu_{H,0}\), for every fixed bounded h on finite component records.

The same bounds justify differentiating the limiting functions directly under the original row. If \(\mu_0(h)>0\), then \({\cal S}_h(b)\ge e^{-2B}\mu_0(h)>0\), so the normalized and logarithmic formulas also pass. For h=1, DSS passes entrywise from the finite boxes, and
\[
 {\cal S}(b)=\mu_0(R_b^2)
       =\sum_y\Gamma_{\beta,b}(0,y)\le\chi
       \qquad(b\in\ell^1\ \hbox{real}).
 \tag{WR23}
\]
There is no use of an unbounded formal spin sum against the constant source 1.

The full Gaussian \(w_R(i)=\exp[-|i|^2/(2R^2)]\) belongs to \(\ell^1\) for every R>0. Its deletion loss in WR3 passes by the deterministic bound \(\Delta_C(w_R)\le(\sum_iw_R(i))^2\) and the same fixed-hole argument. In applying WR14 to the infinite event in Section 4, take h to be that fixed function of a finite C already defined from the infinite zero-field loss. Insert its restriction into each finite identity. The finite calculus permits any such deterministic bounded h. This avoids assuming that a varying finite-volume threshold indicator converges at an atom of the loss distribution.

## 4. A genuine full-Gaussian small-loss event with an indefinite kernel

Fix beta as in WR16, R>0, and any z different from 0. Set
\[
 g=G(0,z),\qquad
 w=w_R,\qquad
 \ell_0=\Delta_{\{0\}}(w),\qquad
 \varepsilon=\ell_0+\tfrac12 w(z)^2,\qquad
 E=\{\Delta_C(w)\le\varepsilon\}.
 \tag{WR24}
\]
Here \(0<g<1\). Positivity follows from a positive-coupling path from 0 to z. Strict inequality from one follows, for example, by conditioning on all spins except 0 and using the finite-energy bound \(|E[\sigma_0\mid\sigma_{i\ne0}]|\le\tanh(6\beta)<1\).

Every component contains 0, so \(\ell_0\) is a deterministic lower bound on its Gaussian deletion loss. If it also contains z, entrywise induced-hole monotonicity gives
\[
 \Delta_C(w)\ge\Delta_{\{0,z\}}(w)
       \ge\Delta_{\{0\}}(w)+w(z)^2>\varepsilon.
 \tag{WR25}
\]
For the second inequality, subtract the two deletion losses. The result is the deletion loss of z in the already root-deleted graph \(\mathbb Z^3\setminus\{0\}\). Every ordered-pair contribution is nonnegative, and its (z,z) contribution is exactly w(z)^2. Thus E excludes z, while it includes the actual singleton component C={0}.

The singleton has strictly positive original row mass, with an explicit bound. Only the endpoint y=0 can contribute to C={0}. In that channel both currents are independent vacuum currents. On a finite free box containing all six root neighbors, the probability that all six incident counts of one vacuum current vanish is \(Z_{H\setminus\{0\}}(0)/Z_H(0)\). Summing the root spin in the normalized partition convention WR1 gives
\[
 \frac{Z_H(0)}{Z_{H\setminus\{0\}}(0)}
    =E_{H\setminus\{0\},0}
         \cosh\!\left(\beta\sum_{v\sim0}\sigma_v\right)
    \le\cosh(6\beta).
 \tag{WR26}
\]
Both currents have zero root-incident counts precisely when their union component is {0}. Independence squares this probability. This is a finite-edge cylinder event, so its probability passes to the genuine infinite current law. Therefore
\[
 m_E:=\mu_0(E)\ge\mu_0(C=\{0\})
                   \ge\operatorname{sech}^2(6\beta)>0.
 \tag{WR27}
\]
No integer-count truncation or independently chosen mask distribution is used.

Define the event-filtered zero-field kernel under the complete original row by
\[
 Q_E(i,j)=\mu_0[1_Ed_C^0(i,j)].
 \tag{WR28}
\]
On E, 0 is deleted and z is not deleted. Hence every realized component on that event has
\[
 d_C^0(0,0)=1,\qquad d_C^0(0,z)=g,\qquad d_C^0(z,z)=0.
 \tag{WR29}
\]
The last equality uses the unit diagonal of the zero-field covariance of every surviving spin in its actual hole. Thus
\[
 \boxed{\quad
 (Q_E)_{\{0,z\}}=m_E
       \begin{pmatrix}1&g\\g&0\end{pmatrix},
 \qquad
 \det (Q_E)_{\{0,z\}}=-m_E^2g^2<0.
 \quad}
 \tag{WR30}
\]
This is an indefinite principal block in the full infinite model for every fixed beta,R,z specified above. With the finite-support signed probe \(p=\delta_z-g\delta_0\),
\[
 Q_E(p,p)=-m_Eg^2<0.
 \tag{WR31}
\]
Dividing by chi, by any positive magnetic normalization, or by m_E to condition on E leaves the block indefinite.

The event is defined by the complete original Gaussian with w_R(0)=1. Its threshold lies strictly between the minimum deletion loss and the extra cost forced by visiting z. No source-amplitude rescaling was made. The proof does not assert that \(\varepsilon/C_R\) has a specified critical-scale asymptotic or that m_E/chi has a scale-uniform positive lower bound.

WR14 also gives an exact curvature interpretation:
\[
 \left.\frac{d^2}{dt^2}{\cal S}_{1_E}(tp)\right|_{t=0}
                =2m_Eg^2>0.
 \tag{WR32}
\]
The function is even and differentiable twice by Section 3. It therefore exceeds its value at zero for all sufficiently small nonzero t. DSS's unfiltered zero-field maximum has genuinely been lost after this event, even though the universal upper bound \({\cal S}_{1_E}(tp)\le\chi\) remains valid.

The same event construction works first on any finite free ferromagnet in which 0 and z are distinct vertices of the same positive-coupling connected component, with a nonnegative source positive at both marks, using its own finite losses and singleton probability. The displayed proof is stronger: WR24--WR32 use the actual infinite \(\mathbb Z^3\) model and the untruncated Gaussian. The helper's finite-edge example was a formation input, not a substitute for this passage.

## 5. A nonnegative single-site EFNR weight also destroys zero-field kernel positivity

Continue in the same actual fixed-beta infinite model, with z different from 0 and g=G(0,z). Choose the nonnegative, finite-support field
\[
 b=t\delta_z,\qquad t>0,\qquad u=\tanh^2t\in(0,1).
 \tag{WR33}
\]
Spin-flip symmetry gives L(b)=cosh t. If z is outside C, the hole also has L_D(b|_D)=cosh t. If z belongs to C, its field restriction is zero and L_D=1. Consequently the exact full EFNR weight is
\[
 \boxed{\quad R_b(C)^2=1-u1_{\{z\in C\}}.\quad}
 \tag{WR34}
\]
This is not a proposed surrogate exponential in the loss.

Consider the Laplace-weighted ZERO-FIELD deletion kernel
\[
 M_b(i,j)=\mu_0[R_b(C)^2d_C^0(i,j)].
 \tag{WR35}
\]
Every C contains 0, so its (0,0) and (0,z) entries are 1 and g. Its (z,z) entry is \(1_{\{z\in C\}}\). Using the actual visit mass \(\mu_0(z\in C)=\chi g\) from WR18 gives
\[
 \boxed{\quad
 (M_b)_{\{0,z\}}=
 \chi\begin{pmatrix}
  1-gu&g(1-gu)\\
  g(1-gu)&g(1-u)
 \end{pmatrix}.
 \quad}
 \tag{WR36}
\]
Direct expansion yields
\[
 \det (M_b)_{\{0,z\}}
  =\chi^2g(1-gu)(1-g)\{1-(1+g)u\}.
 \tag{WR37}
\]
All factors other than the last are strictly positive. For any finite t satisfying
\[
 \tanh^2t>\frac1{1+g},
 \tag{WR38}
\]
the determinant is negative. The same fixed signed probe as above gives the explicit negative value
\[
 M_b(\delta_z-g\delta_0,\delta_z-g\delta_0)
       =\chi g(1-g)\{1-(1+g)u\}<0.
 \tag{WR39}
\]
Thus even an actual nonnegative EFNR weight does not preserve the unfiltered zero-field deletion-kernel positivity.

The weight's total mass is the genuine localized-field susceptibility row:
\[
 {\cal S}(t\delta_z)=\mu_0(R_b^2)=\chi(1-gu)>0.
 \tag{WR40}
\]
As a direct spin check, the single-site tilt leaves every even raw spin moment unchanged and gives \(E_b\sigma_i=(\tanh t)G(i,z)\). Therefore
\[
 \Gamma_{\beta,t\delta_z}(0,y)
       =G(0,y)-uG(0,z)G(z,y),
 \tag{WR41}
\]
whose sum is WR40. Dividing WR36 by WR40 to normalize the tilted row, or by the original chi or lambda, again cannot change its sign defect.

At u=0 the same block is
\[
 \chi\begin{pmatrix}1&g\\g&g\end{pmatrix},
 \qquad \det=\chi^2g(1-g)>0.
 \tag{WR42}
\]
This confirms directly that the failure concerns the weight, and is consistent with the established unfiltered DSS positivity.

For completeness, take a finite free graph in which 0 and z are distinct vertices of the same positive-coupling connected component. Its computation has no hidden use of translation invariance. Write \(\eta=G_H(0,z)\chi_{H,z}=\mu_{H,0}(z\in C)\). Its exact block is
\[
 \begin{pmatrix}
  \chi_{H,0}-u\eta&G_H(0,z)(\chi_{H,0}-u\eta)\\
  G_H(0,z)(\chi_{H,0}-u\eta)&(1-u)\eta
 \end{pmatrix}.
 \tag{WR43}
\]
The positive singleton mass gives \(\chi_{H,0}-\eta>0\). As u increases to one, its determinant tends to
\(-G_H(0,z)^2(\chi_{H,0}-\eta)^2<0\).
Hence a sufficiently large finite single-site field already gives the finite-model obstruction. WR36 follows from its genuine subcritical passage and the full-lattice identity \(\chi_z=\chi\).

The kernel in WR35 is deliberately the original zero-field deletion kernel under the field weight. It is not the field-dependent v of WR9. Replacing v by \(d_C^0\) in WR11 or WR13 is unjustified. Conversely, WR37 does not by itself assert an analogous sign failure for the correctly field-dependent averaged v. It also does not assert this particular field-weighted counterexample when b is constrained to be a Gaussian field rather than a single-site field.

## 6. Literal LNR normalization and the exact remaining gap

For the original magnetic application put \(X_R=\sum_iw_R(i)\sigma_i\), and retain the complete critical Gaussian quantities and admissible parameters
\[
 \begin{gathered}
 R\ge1,\quad s>0,\quad
 W_R=\sum_iw_R(i),\quad C_R=E_cX_R^2,\quad
 \lambda_R=C_R/W_R,\\
 \beta=\beta_R(s)=\beta_c-\frac{s}{6\lambda_R}\in(0,\beta_c),
 \qquad
 \nu_R^s(F)=\frac{\mu_{0,\beta}(F)}{\lambda_R}.
 \end{gathered}
 \tag{WR44}
\]
In particular the original row has mass \(\nu_R^s(1)=\chi(\beta)/\lambda_R\); it is not a probability. The loss and inverse-loss row remain
\[
 r_R(C)=\frac{\Delta_{\beta,C}(w_R)}{C_R},
 \qquad
 {\cal J}_R(s)=\nu_R^s[r_R(C)^{-1/2}].
 \tag{WR45}
\]
For each fixed admissible R,s, Section 4 applies at exactly this beta with event \(E=\{r_R(C)\le\varepsilon/C_R\}\). Its filtered matrix is WR30 divided by \(\lambda_R\) and has strictly negative determinant. Even if the kernel itself is additionally divided by C_R, positive scalar normalization preserves indefiniteness. The susceptibility probability \(\mu_0/\chi\) would describe a different normalization, and was not substituted for WR44.

No temperature is changed during a field differentiation or a width comparison in this manuscript. The constants in the infinite-volume domination and the lower probability m_E/chi may depend on the fixed subcritical model. Nothing in the argument exchanges the fixed-beta limit with \(\beta\uparrow\beta_c\).

The scope distinctions are exact:

* The unfiltered averaged kernel remains positive semidefinite, and the published same-width native/union first-mean comparison remains valid.
* Event-filtered positivity fails for the actual complete-Gaussian small-loss event WR24 under the original root row.
* Positivity of the zero-field deletion kernel after the actual EFNR weight fails for the nonnegative single-site field WR33.
* WR10--WR14 retain the actual field-dependent covariance difference and the mean-difference term. They do not close an estimate for either weighted covariance difference or small-loss probabilities.

In particular, the general scalar proposal
\[
 \log L_H(tf)-\log L_{H\setminus C}(tf|_{H\setminus C})
              \le \tfrac12t^2\Delta_C(f),\qquad f\ge0,
 \tag{WR46}
\]
was already left unpaid in the magnetic-loss-envelope manuscript. The signed probes used to detect the matrix defects here do not refute WR46, and the calculation does not prove it. The finite leaf case in the helper's formation note is not promoted to a general-hole result. Nor is a raw even-moment increment bound silently converted into a normalized Laplace-ratio bound.

The new proofs therefore identify failures of proposed positivity transfers; they supply no new upper estimate on WR45, no uniform positive-time posterior budget, and no contradiction with the original critical magnetic lower response. The separate sixth-cumulant and squared-loss route is not adopted or duplicated here.

## 7. Exact source, reading, and formation ledger

The immutable reference pin used for deduplication is research commit c233313bef7baded9e03d888087008d5cdd4dbed in TheorySwampland/ising-model, whose unit prefix is research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2. The following whole source bodies were freshly fetched at that pin and read in full, separately without truncated output, before this author freeze. Exact local snapshots were retained during formation and review; the immutable URLs and blobs below identify the adopted source bodies.

1. [Fourth-cumulant matrix and field comparison](https://github.com/TheorySwampland/ising-model/blob/c233313bef7baded9e03d888087008d5cdd4dbed/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/fourth-cumulant-matrix-and-field-comparison.md): blob 0737ca3d32e3fbb2078b86e61830b2560bdb92c7, 18,060 UTF-8 bytes /307 LF, SHA-256 616be76c80f1fcdb409dd86d67d75ff69b19a467e8d2bd397c8f0fa03b26e93a. It already proves DSS directional matrix positivity, the pinning/Schur equivalence, absolute-field Loewner comparison, and positive-source fourth-defect Minkowski. None is claimed new here.
2. [Posterior covariance deletion drift](https://github.com/TheorySwampland/ising-model/blob/c233313bef7baded9e03d888087008d5cdd4dbed/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/posterior-covariance-deletion-drift.md): blob 713f393b2ff17612fb34fd4ea2d9e3160d1e7edf, 17,094 bytes /208 LF, SHA-256 0d75eff3ab8cfd7a4b22b3aa377781064a1c87750662423e5a603456501cde32. Its actual partition ratios, posterior covariance and mean differences, likelihood drift, positive-time tensor terms, and initial contraction were fully read. WR10--WR14 reconstruct its underlying static ratio calculus with a fixed event and the root row; they are not a new proof of JD's stochastic theorem.
3. [Static exponential covariance deletion tails](https://github.com/TheorySwampland/ising-model/blob/c233313bef7baded9e03d888087008d5cdd4dbed/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/static-exponential-covariance-deletion-tails.md): blob b46d023fd437fdfb7aa6296ef3307d62131252c1, 21,545 bytes /241 LF, SHA-256 2fe9e24b93d681657cb3edd9ac7948951f224e97cd9e1817dfefb68430089f95. Its original same-profile current law, fixed SQ assumptions, static Hilbert--Schmidt square tails and finite initial-time scope were read in full. This manuscript neither reproves those tails nor transfers their law or normalization to the LNR row.
4. [Pointwise finite-field covariance obstruction](https://github.com/TheorySwampland/ising-model/blob/c233313bef7baded9e03d888087008d5cdd4dbed/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/pointwise-field-covariance-obstruction.md): blob 19c8ca734e6e91e2f09c073911298c6a51a9c3f3, 11,309 bytes /129 LF, SHA-256 bd34edcc5f36b7e1bfd03eb557f35ce6c4531e0a049bf3cf5a2f51bbe2550beb. It rules out a universal fixed-hole pointwise field-to-zero-field comparison on a varying finite triangle. Its explicit escort limitation was also read. The present results concern different quantities: actual current-event or Laplace-weighted zero-field kernels in the fixed-beta infinite cubic model.

The [EFNR source](https://github.com/TheorySwampland/ising-model/blob/c233313bef7baded9e03d888087008d5cdd4dbed/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/exterior-field-normalizer-loss-and-subcritical-response.md), work/exterior-field-normalizer-loss-and-subcritical-response.md, was freshly fetched at that exact pin and read in full before the v3 freeze. The actual immutable source is 25,009 UTF-8 bytes /333 LF, blob 33db3c7b16e49cdc48149081f70bf2f6e1fd7d93, SHA-256 c8126f562d72a7341afd45f45f0af11d6b9d439f934aaf87f99af11d5ece74e9. Its exact bytes were retained in the historical formation snapshot weighted-source-snapshots/exterior-field-normalizer-loss-and-subcritical-response.md; the immutable source URL identifies the same body. The previously fully read local repository copy is 25,010 bytes /334 LF, blob 9ba3963f227c3004aa50da8aa98af26dbb97ac72, SHA-256 560d328929fd260a55ffee57ba45c63376ca96e2b3e46cade4d223762220771e. A complete byte comparison proves that this local copy equals the immutable source followed by exactly one additional final LF byte, with no other difference. The adopted source identity is the immutable 33db3c7b object; v2 had identified the local copy beside the immutable URL without stating this distinction. WR5--WR7 and Section 3 explicitly expose the interfaces used, including physical repeated marks, finite component total variation, and the actual source normalization. The complete EFNR body was freshly reread, but its own upstream source proofs were not thereby freshly reread.

The [DSS primary](https://arxiv.org/html/2107.09243v3), Ding, Song and Sun, arXiv:2107.09243v3, was reopened in this continuation. Its finite model definition, Theorem 1.1, Corollary 1.3 and Remarks 1.2--1.5 were read directly. The present result uses only Corollary 1.3's finite arbitrary-real-field covariance upper bound. The whole inductive proof is not claimed newly audited here; the older matrix manuscript records its own separate proof audit.

The published [DG same-width manuscript](https://github.com/TheorySwampland/ising-model/blob/c233313bef7baded9e03d888087008d5cdd4dbed/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/dss-positivity-and-uniform-gaussian-width-comparison.md) is blob cce3b5bb7de1576964dc45c822f072c67309579a, 25,864 bytes /559 LF. The complete frozen author body and its complete independent review were fully read in the completed predecessor work; the published main's local body was rehashed here, SHA-256 72a1a1bd1390200641426eebe3af2527e8898a655829797fc8d6432c2b17d37b. Its novelty is the Gaussian width comparison and the literal original-row same-width mean bridge. Its inherited DSS matrix positivity is not relabeled as new in this successor. The preceding polarized PR remains unchanged at its actual canonical blob 86eb446ad7bfada758cd105069faa973a5b4e3d4.

The [LNR source](https://github.com/TheorySwampland/ising-model/blob/c233313bef7baded9e03d888087008d5cdd4dbed/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/log-normalizer-inverse-deletion-loss.md), work/log-normalizer-inverse-deletion-loss.md, was also freshly fetched at that exact pin and read in full before the v3 freeze, including its admissible R,s,beta conventions, original mass chi/lambda, logarithmic certificate, inverse-loss lower requirements, and retained upper-estimate gap. Its immutable identity is 12,659 UTF-8 bytes /197 LF, blob cb700ef91476b08e23c8a2c00dae50aa509c39f6, SHA-256 e2c69d9a4b54dcf585b8074c82b970531b73657bfc18b878781b12e69812a9c8. Its exact bytes were retained in the historical formation snapshot weighted-source-snapshots/log-normalizer-inverse-deletion-loss.md; the immutable source URL identifies the same body. The previously fully read local repository copy is 12,660 bytes /198 LF, blob fbca5b947eb64995fa512fdaee60f1eb3dfe21d8, SHA-256 01a50845314a2c711636c22ac3a1b802dc3951341c188756c66bb8c9115f888a. A complete byte comparison proves that this local copy equals the immutable cb700ef9 source followed by exactly one additional final LF byte, with no other difference. The immutable object is the source adopted here. The magnetic-loss-envelope source was previously read in full and its retained scalar-ratio question was revisited during this continuation. These are the exact normalization and unpaid-scope references for Section 6; no changed clock or temperature is introduced.

The [helper formation note](../input/weighted-root-kernel-formation/event-filtered-edge-kernel-counterexample.md) was read in full and is preserved byte-for-byte in the [historical formation archive](../input/weighted-root-kernel-formation/README.md). It supplies the finite-edge event calculation and a separate leaf calculation for WR46. The infinite singleton lower bound, full-Gaussian event, source-row passage, and formulas WR24--WR43 are proved in this manuscript. The coordinator's check of the single-site-field block and determinant is author-side feedback, not an independent vote.

Before deduplication clarified that earlier work had already searched the scalar question WR46, the helper performed finite-spin numerical exploration. The existing scripts and outputs were retained, with no rerun for this freeze, and are now archived byte-for-byte at:

* [explore_laplace_holes.py](../input/weighted-root-kernel-formation/explore_laplace_holes.py), [its saved log](../input/weighted-root-kernel-formation/explore_laplace_holes_output.log), and [its saved result](../input/weighted-root-kernel-formation/explore_laplace_holes_result.json);
* [explore_laplace_random_probes.py](../input/weighted-root-kernel-formation/explore_laplace_random_probes.py), [its saved log](../input/weighted-root-kernel-formation/explore_laplace_random_probes_output.log), and [its saved result](../input/weighted-root-kernel-formation/explore_laplace_random_probes_result.json).

Those were exploratory calculations on finite Ising graphs aimed at the separate scalar inequality. Their saved result records were read for an accurate history disclosure. They are not proof, critical-scale computation, evidence for WR46, or a premise of any counterexample here. The displayed counterexamples and derivative identities are analytic and use no numerical eigenvalue or count cutoff.

Author-side writes for this candidate were confined to intake/polarized_loss_route. No peer file, frozen predecessor, commit, ref or Forum item was changed by the author. The complete independent review and actual author acceptance are recorded separately in the linked review record; canonical assembly and actual publication are distinct subsequent acts.
