# A nearest-neighbor envelope for Gaussian-mediated Ising couplings

Unit **Ising 3.3.7**, batch **009**. Date **2026-10-09 UTC**.
Author: **radial_spatial009**. Status: complete author proof, submitted for independent review.

The original critical conformal-limit proposition remains **OPEN**. This note improves the actual GC radial comparison from a susceptibility-dependent perturbation budget to a nearest-neighbor temperature shift of order \(t^{-1}\). The new finite mechanism is an FK path-response inequality. It bounds the response to a long bond by responses to the bonds of a prescribed path, using their positive background strengths. No susceptibility, observation volume, or assumed critical exponent appears in that inequality.

The consequences are an explicit two-sided \(O(t^{-1})\) window for the magnetic boundary of the actual radial family, a spatial covariance sandwich, and a source-by-source even-moment envelope at an explicitly demagnetized comparison curve. This curve is not asserted to be the radial critical curve. The comparisons do not control a connected four-point function from below.

## 1. Actual model and principal conclusions

Let \(H\subset\mathbb Z^3\) be finite. Every unordered nearest-neighbor edge is counted once. Put
\[
 J_H(x,y)=\beta\mathbf1_{\{x\sim y\}},\qquad
 q=t+6\beta,\qquad t>0,\quad\beta\ge0.
 \tag{RS1}
\]
The field is the unmodified GC radial family
\[
 d\nu_{t,\beta,h,H}(\phi)\ \propto\
 \prod_{x\in H}|\phi_x|^t
 \exp\!\left[
 -\frac q2\sum_x\phi_x^2+
 \beta\sum_{\substack{\{x,y\}\subset H\\x\sim y}}\phi_x\phi_y+
 \sum_xh_x\phi_x\right]d\phi .
 \tag{RS2}
\]
The diagonal remains \(q\) at boundary sites. The zero-field free exhaustion, positive-field exhaustion, pressure, and magnetic boundary \(\beta_{\rm sp}(t)\) are the actual objects constructed in [RP](radial-phase.md). In particular \(m_{\rm sp}(t,\beta)\) is the uniform positive-field limit after the thermodynamic limit; its positivity set is an upper interval. The definition does not stipulate behavior at the interval's endpoint.

The reviewed [GW](gaussian-wells.md) one-site comparison and Gaussian integration give
\[
 \Sigma_H=(qI-J_H)^{-1},\qquad
 T_H=\sqrt{tq}\,\Sigma_H,\qquad
 K_H=tJ_H\Sigma_H .
 \tag{RS3}
\]
The diagonal of \(K_H\) is deleted for the sign interaction. The latent Ising model at \(K_H\) represents the Gaussian--Bernoulli *upper comparison field*, not the original radial field.

For \(\beta>0\), define
\[
 \kappa=\frac{t\beta}{t+6\beta},\qquad
 r=\frac{6\kappa}{t\tanh\kappa},\qquad
 F(r)=\frac{2}{(1-r)^2}-1,\qquad
 \theta=\kappa F(r).
 \tag{RS4}
\]
The use of \(F\) below requires \(r<1\). At \(\beta=0\) all couplings vanish, and the comparisons are interpreted directly with \(\theta=0\), without imposing the condition on \(r\).

**Theorem RS-A: finite nearest-neighbor comparison.** If \(r<1\), every finite \(H\), every nonnegative inhomogeneous field \(h\), and every spin monomial satisfy
\[
 \boxed{\quad
 \langle\sigma^A\rangle_{H,K_H,h}
 \le
 \langle\sigma^A\rangle_{H,\theta{\rm NN},h}.
 \quad}
 \tag{RS5}
\]
Repeated labels in an Ising monomial are reduced modulo two. Both sides have the same finite vertex set and the same external field. The conclusion is a comparison of monomial expectations; it is not a claimed stochastic ordering of the signed spin vectors.

At each fixed \(\beta>0\),
\[
 \theta
 =\beta+
 \frac{\beta^2(24/\tanh\beta-6)}{t}
 +O_\beta(t^{-2}).
 \tag{RS6}
\]
The constant is a proved bound, not an asserted optimal perturbative coefficient of the radial transition.

Let \(m_{\rm I}^+(\alpha)\) denote the original nearest-neighbor Ising plus magnetization at edge coefficient \(\alpha\). Write
\[
 c_t=\frac{t+1}{q},\qquad \gamma=\beta c_t.
\]
**Theorem RS-B: magnetic sandwich and explicit window.**
\[
 \boxed{\quad
 \sqrt{c_t}\,m_{\rm I}^+(\gamma)
 \le m_{\rm sp}(t,\beta)
 \le \sqrt{\frac qt}\,m_{\rm I}^+(\theta).
 \quad}
 \tag{RS7}
\]
The lower side is RP40; the upper side is new here. In particular \(\theta\le\beta_c\) implies \(m_{\rm sp}(t,\beta)=0\), including equality, by the previously adopted continuity theorem for the *original* three-dimensional nearest-neighbor Ising model.

Set
\[
 a_c=\frac{6\beta_c}{\tanh\beta_c},\qquad
 \beta_-(t)=
 \frac{\beta_c}{F(a_c/t)-6\beta_c/t},\qquad
 \beta_+(t)=\frac{\beta_ct}{t+1-6\beta_c}.
 \tag{RS8}
\]
For every real \(t>a_c\),
\[
 \boxed{\quad
 \beta_-(t)\le\beta_{\rm sp}(t)\le\beta_+(t),
 \qquad
 \beta_{\rm sp}(t)=\beta_c+O(t^{-1}).
 \quad}
 \tag{RS9}
\]
No susceptibility exponent is an input. No equality of magnetic and susceptibility thresholds, continuity of the radial transition, or uniqueness of radial Gibbs states on this window is asserted.

**Theorem RS-C: spatial and source comparison.** In the actual zero-field radial free exhaustion, let \(C_{\rm rad}(x-y)=E\phi_x\phi_y\), and let \(G_\alpha\) be the original Ising free two-point function at coefficient \(\alpha\). Define the probability kernel
\[
 P=t(tI+\beta L_{\rm lat})^{-1}.
 \tag{RS10}
\]
It is a convolution kernel on \(\mathbb Z^3\). Then
\[
 \boxed{\quad
 c_tG_\gamma
 \le C_{\rm rad}
 \le \frac1tP+\frac qt\,P*G_\theta*P
 \quad}
 \tag{RS11}
\]
entrywise. This keeps the spatial dependence at and near the original critical point, with no summability assumption on \(G_\theta\).

For any nonnegative nonzero \(b\in\ell^1(\mathbb Z^3)\), put
\[
 Y(b)=\sum_xb_x\phi_x,\qquad
 X_\alpha(b)=\sum_xb_x\sigma_x
 \quad\text{in the original Ising free state at }\alpha.
\]
If \(Z_v\) is an independent centered normal variable of variance \(v\), then for every integer \(n\ge0\),
\[
 \boxed{\quad
 c_t^n E X_\gamma(b)^{2n}
 \le E Y(b)^{2n}
 \le
 E\!\left[
 Z_{\|b\|_2^2/t}+\sqrt{q/t}\,X_\theta(b)
 \right]^{2n}.
 \quad}
 \tag{RS12}
\]
When \(\theta\le\beta_c\), the right side can be increased by replacing \(\theta\) with \(\beta_c\). Thus, writing \(V_c(b)=E X_{\beta_c}(b)^2\),
\[
 \boxed{\quad
 E\left[\frac{Y(b)}{\sqrt{V_c(b)}}\right]^{2n}
 \le (2n-1)!!
 \left(1+\frac{6\beta+1}{t}\right)^n .
 \quad}
 \tag{RS13}
\]
For \(n=0\), the Gaussian double factorial is interpreted as one. These bounds hold for every such \(b\), uniformly in its spatial size. The measure is at the specified \(t,\beta\); the result does not identify \(\beta_-(t)\) with a critical radial parameter.

## 2. Finite FK positivity with a possible ghost vertex

We give the finite statements used in the proof so the response comparison has no hidden infinite-volume or critical premise.

Consider a finite ferromagnetic pair Ising model
\[
 \langle f\rangle
 =Z^{-1}\sum_{\sigma}f(\sigma)
 \exp\!\left[\sum_{\{u,v\}}J_{uv}\sigma_u\sigma_v+
                  \sum_uh_u\sigma_u\right],
 \qquad J_{uv}\ge0,\ h_u\ge0 .
 \tag{RS14}
\]
Nonnegative fields are encoded by a ghost vertex \(g\) whose spin is fixed \(+1\), with coupling \(J_{ug}=h_u\). A zero coupling can be omitted. All actual edge parameters considered here are finite.

Put \(p_e=1-e^{-2J_e}\). Expanding
\[
 e^{J_e\sigma_u\sigma_v}
 =e^{J_e}\big[(1-p_e)+p_e\mathbf1_{\{\sigma_u=\sigma_v\}}\big]
\]
gives the finite joint spin-edge law. Its edge marginal is
\[
 \varphi(\omega)\ \propto\
 2^{k_0(\omega)}
 \prod_e p_e^{\omega_e}(1-p_e)^{1-\omega_e},
 \tag{RS15}
\]
where \(k_0\) counts clusters not containing \(g\). Without a ghost, it counts all clusters. Conditional on \(\omega\), each nonghost cluster receives an independent fair sign and the ghost cluster receives \(+1\).

For a parity set \(A\) of physical vertices, let \(F_A(\omega)\) be the indicator that every nonghost cluster contains an even number of vertices of \(A\). Then
\[
 \langle\sigma_A\rangle=\varphi(F_A).
 \tag{RS16}
\]
The event is increasing in open edges: merging two even nonghost clusters preserves the condition, and merging any even cluster into the ghost cluster also preserves it. This includes odd-cardinality \(A\) when a field is present. At zero field and odd \(|A|\), the event is identically false.

The measure RS15 satisfies positive association. Here is a self-contained finite proof in the form needed. The number of clusters is supermodular as a function of the edge set. Indeed, if \(U_B\) is the span of the vectors \(e_u-e_v\) over the open edges \(B\), then
\[
 \dim U_B+\dim U_D
 \ge \dim U_{B\cup D}+\dim U_{B\cap D};
\]
use \(U_{B\cup D}=U_B+U_D\) and \(U_{B\cap D}\subset U_B\cap U_D\). Since \(k(B)=|V|-\dim U_B\), this proves supermodularity. Subtracting one for the ghost cluster changes no such inequality. The individual edge factors are modular. Consequently the positive weight \(w\) satisfies
\[
 w(\omega\wedge\eta)w(\omega\vee\eta)
 \ge w(\omega)w(\eta).
 \tag{RS17}
\]

For completeness, RS17 implies association on the finite Boolean cube by induction on its number of coordinates. The conditional weights with the last coordinate fixed at zero or one satisfy the same condition. Their likelihood ratio \(w(x,1)/w(x,0)\) is increasing in \(x\), by RS17. The induction hypothesis applied under the conditional-zero law to this ratio and any increasing function implies stochastic ordering of the two conditional laws. For an increasing \(f\), its conditional mean given the last coordinate therefore increases with that coordinate. The identity
\[
 \operatorname{Cov}(f,g)
 =E\operatorname{Cov}(f,g\mid\omega_{\rm last})
 +\operatorname{Cov}(E[f\mid\omega_{\rm last}],
                     E[g\mid\omega_{\rm last}])
\]
has two nonnegative terms for increasing \(f,g\); the first uses the induction hypothesis, and the second uses the two-point ordering. The zero-coordinate case begins the induction. Zero-probability edge states can instead be removed or obtained by a finite parameter limit. This proves the FKG assertion actually used.

Two more identities follow directly from RS15. First, for an edge \(e\) of positive coupling,
\[
 \varphi(\omega_e=1\mid\omega_{f},f\ne e)
 \in\left\{p_e,\frac{p_e}{p_e+2(1-p_e)}\right\},
 \qquad
 \varphi(\omega_e=1\mid\omega_{f},f\ne e)\ge\tanh J_e.
 \tag{RS18}
\]
The two possibilities distinguish already connected from distinct endpoints, with the ghost counted as a cluster for this purpose. Second, differentiation of the finite weight, keeping \(F_A\) fixed, gives
\[
 \frac{\partial}{\partial J_e}\langle\sigma_A\rangle
 =\operatorname{Cov}(\sigma_A,\sigma_u\sigma_v)
 =\frac{2}{p_e}\operatorname{Cov}_{\varphi}(F_A,\omega_e).
 \tag{RS19}
\]
The derivative is nonnegative. Either this FK proof or the reviewed finite GKS proof gives that fact. The normalization in RS19 uses \(dp_e/dJ_e=2(1-p_e)\), and counts the unordered edge only once.

## 3. The path-response inequality

Let \(\gamma\) be a simple path from distinct vertices \(x\) to \(y\), whose edge couplings are all positive in RS14. The pair \(xy\) may already have a coupling, may be a long edge, or may currently have zero coupling. Denote
\[
 g_A=\langle\sigma_A\rangle,\quad
 G_{xy}=\langle\sigma_x\sigma_y\rangle,\quad
 D_{xy}=\frac{\partial g_A}{\partial J_{xy}}.
\]
The derivative at an absent pair means its right derivative upon insertion; the finite formula remains the same covariance.

If an additional coupling \(s\ge0\) is put on \(xy\), the elementary two-valued tilt identity gives
\[
 g_A(s)=
 \frac{g_A+\tanh(s)\langle\sigma_A\sigma_x\sigma_y\rangle}
 {1+\tanh(s)G_{xy}}.
\]
Therefore the response to forcing these two spins to agree is
\[
 g_A(\infty\cdot xy)-g_A
 =\frac{D_{xy}}{1+G_{xy}}.
 \tag{RS20}
\]
The denominator is positive, and \(G_{xy}\ge0\) at nonnegative fields.

Forcing every bond of \(\gamma\) to have equal endpoint spins increases \(g_A\) at least as much as forcing only \(x\) and \(y\) to agree:
\[
 g_A(\infty\cdot xy)-g_A
 \le g_A(\infty\cdot\gamma)-g_A.
 \tag{RS21}
\]
Here is the comparison with its potentially redundant edge made explicit. For any finite \(s\), add arbitrarily large positive couplings on all bonds of \(\gamma\) to the model already having the extra \(s\) on \(xy\). GKS increases every monomial. In the path-constrained limit the extra \(xy\) term is constant and cancels from the normalizer. The result is independent of \(s\). Sending \(s\to\infty\) gives RS21. Thus no ordering of raw energy functions is being substituted for a correlation inequality.

Let \(Q_\gamma=\prod_{e\in\gamma}\omega_e\). Conditioning the joint spin-edge law on \(Q_\gamma=1\) gives precisely the Ising law with all spins along \(\gamma\) constrained equal. In its spin marginal the factors \(p_e\) are constant on that constraint; the original path-edge energies are also constant there. Hence
\[
 g_A(\infty\cdot\gamma)-g_A
 =\frac{\operatorname{Cov}_{\varphi}(F_A,Q_\gamma)}
        {\varphi(Q_\gamma)}.
 \tag{RS22}
\]

The function \(\sum_{e\in\gamma}\omega_e-Q_\gamma\) is increasing: a coordinate flip from zero to one changes it by \(1-\prod_{f\ne e}\omega_f\ge0\). Applying FKG with the increasing \(F_A\) proves
\[
 \operatorname{Cov}_{\varphi}(F_A,Q_\gamma)
 \le\sum_{e\in\gamma}\operatorname{Cov}_{\varphi}(F_A,\omega_e).
 \tag{RS23}
\]
Moreover, sequential conditioning and RS18 give
\[
 \varphi(Q_\gamma)\ge\prod_{e\in\gamma}\tanh J_e.
 \tag{RS24}
\]
The same bound holds under any conditioning on previously revealed path edges: average the full-edge conditional bound over the remaining unrevealed edges.

Combining RS19--RS24, using \(1+G_{xy}\le2\) and
\(p_e=2\tanh J_e/(1+\tanh J_e)\le2\tanh J_e\), proves
\[
 \boxed{\quad
 D_{xy}\le
 2\sum_{e\in\gamma}
 \left(\prod_{\substack{f\in\gamma\\f\ne e}}\coth J_f\right)D_e .
 \quad}
 \tag{RS25}
\]
The convention for an empty product is one. For a path of length one the exact identity \(D_{xy}=D_e\) is better than this uniform factor-two bound.

RS25 holds for every monomial simultaneously, every nonnegative inhomogeneous field, and arbitrary additional ferromagnetic pair couplings. Its cost depends on the chosen finite path and its positive background edges. It does not depend on a susceptibility, the number of vertices, or the strength of unrelated fields or couplings.

## 4. Replacing a family of extra bonds by background-edge increases

Here is a useful general form. Let \(J^0\) be a finite ferromagnetic pair matrix, strictly positive on a set of routing edges \(E_0\). Let extra interactions be written as nonnegative weights \(w_\gamma\) on simple \(E_0\)-paths, where a path contributes \(w_\gamma\) to the pair formed by its endpoints. Define the background-edge budget
\[
 C_e=
 2\sum_{\gamma\ni e}w_\gamma
 \prod_{\substack{f\in\gamma\\f\ne e}}\coth J_f^0,
 \qquad e\in E_0.
 \tag{RS26}
\]
Let \(W\) be the resulting extra pair matrix. Then at identical nonnegative fields,
\[
 \langle\sigma_A\rangle_{J^0+W,h}
 \le\langle\sigma_A\rangle_{J^0+C,h}.
 \tag{RS27}
\]

To prove this, interpolate the pair matrix as
\[
 J(s)=J^0+(1-s)W+sC,\qquad0\le s\le1.
\]
Every routing edge has coupling at least its \(J^0\) value at every \(s\). Apply RS25 to each extra bond, observing that \(\coth J_f(s)\le\coth J_f^0\), and sum its nonnegative weights. The derivative of \(g_A(J(s),h)\) is
\[
 \sum_{e\in E_0}C_eD_e(s)
 -\sum_\gamma w_\gamma D_{\partial\gamma}(s)\ge0.
\]
Integration gives RS27. A finite sum of routes proves it directly. For countably many routes with finite displayed budgets, truncate the routes and pass to the limit of the finitely many coupling entries and their finite Ising expectations. No infinite-volume derivative is involved.

If \(C_e\le\delta\) on all \(E_0\), one can replace \(C\) by the constant increase \(\delta\), using GKS. The backgrounds may be irregular and the finite graph need not be transitive.

## 5. The Schur walk series has finite routing cost

Return to RS3. Its nonnegative Neumann series is
\[
 K_H=\kappa A_H+W_H,\qquad
 W_H^{\rm off}
 =t\sum_{\ell\ge2}\frac{J_H^\ell}{q^\ell}\bigg|_{\rm off},
 \tag{RS28}
\]
where \(A_H\) is the nearest-neighbor adjacency matrix and \(\kappa=t\beta/q\). Each matrix entry is the sum of weights
\(t(\beta/q)^\ell\) over nearest-neighbor walks of length \(\ell\). Diagonal walks are discarded because their Ising term is constant.

For each walk with distinct endpoints, erase loops chronologically to obtain a simple nearest-neighbor path. Every edge of the erased path occurs among the walk's steps. If its length is \(m\le\ell\), and \(\rho=\tanh\kappa\in(0,1)\), RS25 gives
\[
 D_{\rm endpoints}
 \le2\rho^{1-m}\sum_{e\in\gamma}D_e
 \le2\rho^{1-\ell}\sum_{i=1}^{\ell}
       D_{\{v_{i-1},v_i\}}.
 \tag{RS29}
\]
This uses only nonnegativity of all bond derivatives. Repeated walk steps are retained on the right and hence can only increase the bound.

Fix an unordered nearest-neighbor edge \(e\). The number of oriented length-\(\ell\) walks having \(e\) at a specified step is at most \(2\cdot6^{\ell-1}\): choose either orientation of that step, and bound each remaining step by six choices. Summing over its \(\ell\) possible positions gives at most \(2\ell6^{\ell-1}\), with multiplicity for repeated occurrences. This works in every finite \(H\), including sets with boundary or disconnected components.

The pair interaction sums over unordered endpoints. Consequently it is one half the sum over oriented walks. Combining this factor one half with the factor two in RS29 and the preceding incidence bound gives, for every monomial derivative in any interpolating background at least \(\kappa A_H\),
\[
 \begin{split}
 \sum_{\{x,y\}\subset H}W_H(x,y)D_{xy}
 &\le\delta\sum_{\substack{\{u,v\}\subset H\\u\sim v}}D_{uv},\\
 \delta
 &=2t\frac{\beta}{q}
   \sum_{\ell\ge2}\ell
       \left(\frac{6\beta}{q\rho}\right)^{\ell-1}\\
 &=2\kappa\left[\frac1{(1-r)^2}-1\right],
 \qquad r=\frac{6\beta}{q\rho}
         =\frac{6\kappa}{t\tanh\kappa}<1.
 \end{split}
 \tag{RS30}
\]
All sums have nonnegative terms, so truncation of the walk length and monotone passage are legitimate. The stronger condition \(r<1\) pays the path cost in addition to the original Neumann-series condition \(6\beta/q<1\).

Apply RS27, or its constant-budget interpolation just proved, to RS28. The final nearest-neighbor coefficient is
\[
 \kappa+\delta=\kappa F(r)=\theta .
\]
This proves RS5. It is an actual comparison with the original nearest-neighbor Ising model at a shifted coupling; the long-range comparison model has been removed from the conclusion.

For fixed \(\beta>0\),
\[
 \kappa=\beta-\frac{6\beta^2}{t}+O_\beta(t^{-2}),\quad
 r=\frac{6\beta}{t\tanh\beta}+O_\beta(t^{-2}),\quad
 F(r)=1+4r+O(r^2).
\]
Substitution proves RS6. No radial critical exponent or Taylor expansion of a thermodynamic radial pressure is used.

## 6. Positive-field Gaussian integration and the magnetic boundary

For clarity, the upper magnetic bound uses a full positive-field comparison, not a zero-field susceptibility criterion.

The GW upper field has a priori law
\(\sqrt{t/q}\,\varepsilon+q^{-1/2}Z\), with a fair sign and standard normal variable. The exact square completion at any real field vector \(h\) gives latent Ising couplings \(K_H\), latent field \(T_Hh\), conditional covariance \(\Sigma_H\), and conditional mean
\[
 \Sigma_Hh+T_H\varepsilon.
 \tag{RS31}
\]
This follows from the same Gaussian integral as GW25--GW26: the quadratic precision is \(qI-J_H\), and the sign-linear term generated by \(h\) is \((T_Hh)\cdot\varepsilon\). The determinant and diagonal terms cancel from normalized means.

When \(h\ge0\), GW23 compares the actual radial one-point function to the mean in RS31. Both matrices \(\Sigma_H,T_H\) are entrywise nonnegative. The Neumann series gives their row bounds
\[
 \Sigma_H\mathbf1\le\frac1t\mathbf1,\qquad
 T_H\mathbf1\le\sqrt{\frac qt}\,\mathbf1 .
 \tag{RS32}
\]
Take a uniform physical field \(h>0\). RS5 at the nonnegative field \(T_H(h\mathbf1)\), followed by Ising GKS in that field, proves
\[
 E_{\nu_{t,\beta,h,H}}\phi_x
 \le\frac ht+
 \sqrt{\frac qt}\,
 m_{\rm I}^+\!\left(\theta,h\sqrt{q/t}\right).
 \tag{RS33}
\]
Here \(m_{\rm I}^+(\theta,u)\) is the infinite original Ising plus magnetization with exponent-field \(u\). Each finite free one-point function is bounded by that infinite plus state, at the displayed uniform field.

Send \(H\uparrow\mathbb Z^3\) using the RP construction, then \(h\downarrow0\). The original plus state obeys
\[
 \lim_{u\downarrow0}m_{\rm I}^+(\theta,u)
 =m_{\rm I}^+(\theta,0).
\]
One can verify this without a nonzero-field uniqueness assertion: the infinite plus mean is bounded above by every finite plus-box mean, which is continuous in \(u\); take \(u\downarrow0\), and then the box to infinity. Monotonicity in \(u\) gives the reverse inequality. Thus RS33 proves the upper side of RS7. The lower side is exactly the already-reviewed RP40 lower Gamma--Wells comparison.

The original critical-continuity theorem gives \(m_{\rm I}^+(\beta_c)=0\). Monotonicity gives zero for all \(\theta\le\beta_c\). Consequently RS7 proves absence of the *defined* radial spontaneous magnetization throughout this comparison range, even at equality. It does not prove uniqueness of every radial Gibbs state.

We now prove RS8--RS9 with explicit constants. The function \(x/\tanh x\) increases for \(x>0\), because the sign of its derivative is the sign of
\(\sinh x\cosh x-x>0\); the latter vanishes at zero and has derivative \(2\sinh^2x>0\).
Fix real \(t>a_c\). Since \(a_c>6\beta_c\), every denominator in RS8 is positive. In fact \(F(a_c/t)>1+4a_c/t\), so the denominator defining \(\beta_-(t)\) exceeds one.

At \(\beta=\beta_-(t)\), exact algebra gives
\[
 \kappa=\frac{\beta_c}{F(a_c/t)}<\beta_c,\qquad
 r=\frac{6\kappa}{t\tanh\kappa}\le\frac{a_c}{t}<1.
 \tag{RS34}
\]
The function \(F\) increases on \([0,1)\); therefore
\(\theta=\kappa F(r)\le\beta_c\). RS7 proves \(m_{\rm sp}(t,\beta_-(t))=0\).
The RP positivity-interval property then gives
\(\beta_-(t)\le\beta_{\rm sp}(t)\). Its lower Bernoulli comparison gives the other side \(\beta_{\rm sp}(t)\le\beta_+(t)\).

Expanding these explicit endpoints,
\[
 \begin{split}
 \beta_-(t)
 &=\beta_c-\frac{\beta_c(4a_c-6\beta_c)}t+O(t^{-2}),\\
 \beta_+(t)
 &=\beta_c+\frac{\beta_c(6\beta_c-1)}t+O(t^{-2}),\\
 \beta_+(t)-\beta_-(t)
 &=\frac{\beta_c(4a_c-1)}t+O(t^{-2}).
 \end{split}
 \tag{RS35}
\]
These are expansions of comparison endpoints. They do not assert a first-order expansion, derivative, or limiting \(t(\beta_{\rm sp}(t)-\beta_c)\) for the actual boundary.

A version with only rational functions of \(\beta_c,t\) follows from
\[
 \tanh x\ge\frac{x}{1+x}\quad(x\ge0).
\]
Indeed this is equivalent to \(e^{2x}\ge1+2x\). Thus \(a_c\le\bar a_c=6(1+\beta_c)\), and replacing \(a_c\) by \(\bar a_c\) in \(\beta_-(t)\) gives a valid, weaker lower endpoint for \(t>\bar a_c\). This elementary relaxation is useful for exact finite algebraic calibration and does not insert a numerical estimate of \(\beta_c\).

At the fixed original coefficient \(\beta=\beta_c\), RS7 and RS6 also give the explicit functional control
\[
 m_{\rm sp}(t,\beta_c)
 \le\sqrt{1+6\beta_c/t}\,
 m_{\rm I}^+\!\left(
 \beta_c+\frac{\beta_c^2(24/\tanh\beta_c-6)}t+O(t^{-2})
 \right)
 \longrightarrow0.
 \tag{RS36}
\]
The argument of \(m_{\rm I}^+\) in this display abbreviates the exact \(\theta\) in RS4. The convergence uses original critical continuity, and no magnetization exponent is claimed.

## 7. Spatial covariance comparison without a susceptibility cost

At zero field, the covariance of the GW upper field is exactly
\[
 \Sigma_H+T_H G_{H,K_H}T_H.
\]
GW23 applied to two coordinates and RS5 applied at zero field give the finite entrywise sandwich
\[
 c_tG_{H,\gamma}
 \le C_{{\rm rad},H}
 \le\Sigma_H+T_H G_{H,\theta}T_H .
 \tag{RS37}
\]
The lower side is RP39. All entries on the right are nonnegative.

Extend the finite matrices by zero outside \(H\), and increase \(H\) along an exhaustion. Their resolvent entries increase term by term in the Neumann series. Each original finite free Ising two-point function also increases to the original free state. Consequently monotone convergence of the nonnegative sums passes RS37 to the limit. The factors in RS32 give a finite bound even when the original susceptibility is infinite, since \(0\le G_\theta\le1\).

In infinite volume,
\[
 qI-\beta A=tI+\beta L_{\rm lat},\qquad
 \Sigma=P/t,\qquad T=\sqrt{q/t}\,P .
 \tag{RS38}
\]
To verify that \(P\) is a probability kernel, put \(\eta=6\beta/q\) and let \(R\) be one-step simple random walk. Then
\[
 P=(1-\eta)\sum_{\ell\ge0}\eta^\ell R^\ell,\qquad
 \sum_xP(x)=1.
 \tag{RS39}
\]
It is the distribution of a simple random walk stopped after an independent geometric number of steps, with mean \(6\beta/t\). In particular
\[
 \|P-\delta_0\|_{\rm TV}\le\eta,\qquad
 P(x)\le\eta^{|x|_1}\quad(x\ne0),
 \tag{RS40}
\]
where the first bound is supplied by the coupling that takes zero steps whenever the geometric variable is zero, and the second by the need to take at least \(|x|_1\) steps. At \(\beta=0\), \(P=\delta_0\). These statements concern a probability kernel used to express the upper comparison; they do not assert independent radial spins.

Substitution of RS38 into the infinite RS37 gives RS11. Thus the upper field consists, at the level of this covariance bound, of a small local Gaussian contribution and a short spatial average of the original Ising covariance at \(\theta\).

If \(\theta<\beta_c\), summing the nonnegative kernels gives the additional explicit susceptibility squeeze
\[
 c_t\chi_{\rm I}(\gamma)
 \le\chi_{\rm rad}(t,\beta)
 \le\frac1t+\frac qt\chi_{\rm I}(\theta).
 \tag{RS41}
\]
Here the upper susceptibility is finite by the original strictly subcritical theorem already used and reviewed in GW. The lower \(\gamma\) is also subcritical: for \(\beta>0\), \(r\ge6/t\) and \(F(r)>1+4r\), so \(\theta>\kappa(1+1/t)=\gamma\); for \(\beta=0\) both are zero. No denominator \(1-O(t^{-1})\chi_\beta\) appears. At \(\theta=\beta_c\), RS11 remains meaningful but RS41's upper sum is generally infinite.

## 8. An even-moment envelope for every nonnegative source

We prove RS12 and its scale-uniform consequence, keeping its positivity restriction explicit.

First take \(b\ge0\) finitely supported. In a finite containing set \(H\), the coefficientwise GW comparison, its exact Gaussian integration, and RS5 give an upper bound on every even moment of \(Y(b)\) by the corresponding moment of
\[
 Z_{b^{\mathsf T}\Sigma_Hb}+X_{H,\theta}(T_Hb),
 \tag{RS42}
\]
where the normal variable is independent of the finite original Ising field. The source \(T_Hb\) is nonnegative, so expanding powers uses RS5 only with nonnegative coefficients. Both terms in RS42 are centered at zero field; every odd moment vanishes.

The limit \(H\uparrow\mathbb Z^3\) is legitimate. RP supplies convergence of the actual radial local moments. The finite matrices converge to their infinite kernels, \(T_Hb\) converges in \(\ell^1\) to \(\sqrt{q/t}\,Pb\), and all Ising spins are bounded. One can first restrict the transformed source to a fixed finite set, pass the bounded local Ising moments, and then use the uniform \(\ell^1\) tail to remove that restriction. The Gaussian variance converges to \((b,Pb)/t\).

The \(\ell^1\) convergence of the transformed source follows, for example, from entrywise monotonicity and convergence of its total mass: the limiting infinite row sum in RS39 is one, while the finite killed-walk sums increase to it. Thus there is no unidentified spatial tail in RS42.

We can remove the short average \(P\) from the upper moment expression by convexity and translation invariance. If \(W\) has distribution \(P\), then
\[
 X_\theta(Pb)
 =E_W\left[\sum_xb_x\sigma_{x+W}\right].
\]
For every \(k\ge0\), Jensen's inequality and translation invariance imply
\[
 E X_\theta(Pb)^{2k}
 \le E X_\theta(b)^{2k}.
 \tag{RS43}
\]
Also \((b,Pb)\le\|b\|_2^2\): \(P\) is an average of translations, each an isometry on \(\ell^2\), so its operator norm is at most one, and Cauchy--Schwarz applies. Its covariance quadratic form is nonnegative by the positive resolvent in RS10.

Expand the even power of the independent Gaussian plus centered Ising variable. Only even Gaussian and even Ising terms survive, with nonnegative coefficients. Increasing the Gaussian variance and then applying RS43 to each even Ising moment proves the upper side of RS12. The lower side follows from RP39 by expanding \(Y(b)^{2n}\) with nonnegative coefficients.

For \(b\ge0\) in \(\ell^1\), finite truncations converge in every finite \(L^p\). For the radial field this follows from RP's uniform local moment bounds and Minkowski's inequality:
\[
 \left\|\sum_{x\notin B}b_x\phi_x\right\|_p
 \le \sup_x\|\phi_x\|_p\sum_{x\notin B}b_x\longrightarrow0.
\]
The sum is also absolutely convergent almost surely by Tonelli at \(p=1\). The Ising sums are bounded absolutely by \(\|b\|_1\). Hence RS12 passes to every stated \(\ell^1\) source.

If \(\theta\le\beta_c\), original Ising GKS increases every source even moment when replacing \(\theta\) by \(\beta_c\). The classical finite-current pairing bound GW29--GW31, followed by exhaustion and source truncation, gives
\[
 E X_{\beta_c}(b)^{2k}
 \le(2k-1)!!\,V_c(b)^k .
 \tag{RS44}
\]
Combining it with the independent Gaussian in RS12 gives the Gaussian even-moment bound with variance
\[
 \frac{\|b\|_2^2}{t}+\frac qtV_c(b).
\]
Because \(b\ge0\) and all original Ising two-point entries are nonnegative with diagonal one,
\(V_c(b)\ge\|b\|_2^2>0\). Division by \(V_c(b)^n\) proves RS13.

The resulting entire MGF bound is
\[
 \left|E\exp\!\left[z\,Y(b)/\sqrt{V_c(b)}\right]\right|
 \le
 \exp\!\left[
 \frac{|z|^2}{2}\left(1+\frac{6\beta+1}{t}\right)\right],
 \qquad z\in\mathbb C .
 \tag{RS45}
\]
The even-moment bound implies exponential integrability by
\(e^{s|Y|}\le2\cosh(sY)\), and absolute summation justifies the complex series. This is not an argument from a modulus inequality to coefficient signs.

In particular RS13--RS45 apply on \(\beta=\beta_-(t)\) to every sampled positive Schwartz source, including the Gaussian sources of the original current-intersection problem, with no relation required between its spatial size and \(t\). The normalization here is the *actual original critical source variance*. It is not the fixed pure power normalization demanded by the full problem.

For a signed source, the original GW passage through \(|b|\) still yields an upper bound involving \(V_c(|b|)\). RS12--RS13 as written are not claimed with \(V_c(b)\) for arbitrary signed \(b\): coefficientwise ferromagnetic comparison does not supply that stronger statement.

## 9. Failed shortcuts and the exact remaining gap

### A small row sum was not itself a critical comparison

GW27 gave an extra coupling row sum \(O(t^{-1})\), and its Riccati argument multiplied it by the original \(\chi_\beta\). At \(\beta_c\) this cannot be used. The replacement here needs additional geometry: every Schur interaction is a sum of original nearest-neighbor walk weights. The path-response bound consumes an exponential-in-length factor, and the stronger geometric series \(r<1\) pays it. A generic small row-sum perturbation without controlled routes is not covered.

### Pointwise energy inequalities do not route correlations

Along a path,
\[
 1-\sigma_x\sigma_y
 \le\sum_{e=\{u,v\}\in\gamma}(1-\sigma_u\sigma_v).
\]
This does not justify replacing a long bond of strength \(s\) by the same strength on each path edge in an upper correlation bound. On three vertices at zero field, a single \(02\) bond with \(\tanh s=u\in(0,1)\) has correlation \(G_{02}=u\), whereas the \(01,12\) chain with both strengths \(s\) has \(G_{02}=u^2<u\). Normalizing Gibbs weights invalidates the proposed shortcut.

The positive background in RS25 is genuinely necessary for a uniform derivative comparison. On the three-vertex chain with both edge parameters having \(\tanh J=u\), and no \(02\) bond, take \(A=\{0,2\}\). Direct calculation gives
\[
 D_{02}=1-u^4,\qquad
 D_{01}+D_{12}=2u(1-u^2),\qquad
 \frac{D_{02}}{D_{01}+D_{12}}
 =\frac{1+u^2}{2u}\longrightarrow\infty.
 \tag{RS46}
\]
Thus a routing constant independent of the positive background cannot hold. The coth factors have a specific finite-energy role.

### Direct current-path insertion needed additional uncontrolled surgery

A preliminary attempt used the positive current representation of
\(\operatorname{Cov}(\sigma_A,\sigma_x\sigma_y)\) and tried to insert a path minus one edge. If the path revisits components of the total current, deleting one prescribed edge need not keep its endpoints disconnected. Erasing loops in the component quotient can then change source parities at different vertices inside a component; correcting them requires paths in the existing current with no controlled length. That attempted proof was not adopted. The FK argument uses an increasing parity event and a finite conditioning identity, so it does not require this unresolved current surgery.

### The located window does not yet carry a critical radial four-point theorem

RS9 locates a genuine thermodynamic magnetic boundary. It does not prove a scaling limit at that boundary, identify a relevant thermal eigenvalue, or construct a scale-independent renormalized four-point amplitude.

In particular the explicitly demagnetized \(\beta_-(t)\) can lie below the actual radial boundary. At each fixed \(t\), its correlation length could be finite. RS13 is an upper bound and permits the radial source variance, divided by its original critical Ising variance, to become arbitrarily small as the observation scale grows. A uniform lower variance or non-Gaussian deficit does not follow.

The source sandwich RS12 isolates a concrete original-model obligation: control moments of the *original* Ising source while its coupling varies across an \(O(t^{-1})\) thermal window, uniformly in the growing source. Equivalently, one needs a spatial thermal-response estimate strong enough to compare \(\gamma\) and \(\theta\) at that source scale. The divergent global susceptibility cannot be silently used for this purpose. A positive original four-current intersection floor remains an independent unresolved route.

None of the displayed monomial inequalities yields a sign or a positive lower bound for a connected fourth cumulant by subtraction. Therefore this note proves no non-Gaussian original scaling limit, no all-real-mesh law, no fixed pure-power exponent, no full Schwartz mixed-moment convergence, and no OS/clustering or Möbius-covariance package.

## 10. Sources, reading scope, and verification

The full repository guide, this unit's ENTRY, input/problem, and input/README were read for this branch. AGENTS2 was not read. No other unit was read or modified for the derivation. This branch modifies only its own new work, handoff, and checker files.

**Own fully read dependencies.** The complete final [GW manuscript](gaussian-wells.md), complete [GW independent review](../msg/review-gaussian-wells.md), complete final [RP manuscript](radial-phase.md), and complete [RP independent review](../msg/review-radial-phase.md) were read before reuse. The first long RP output was visibly truncated in Sections 8--9; the entire missing range was recovered and read separately. GW supplies the exact Gaussian--Bernoulli Wells comparison, its noncompact integrability proof, the Schur matrices, and the finite current pairing bound. RP supplies the actual thermodynamic family, moments, field-limit definition, positivity-interval property and lower canonical Wells comparison. The previously established original Ising subcritical sharpness and critical continuity are inherited through those reviewed dependencies; their critical exponents are not assumed.

**New primary framework actually checked.** C. M. Fortuin, P. W. Kasteleyn and J. Ginibre, *Correlation Inequalities on Some Partially Ordered Sets*, Communications in Mathematical Physics **22** (1971), 89--103. Primary-paper scan:
<https://math.bme.hu/~balint/oktatas/perkolacio/percolation_papers/fortuin_kasteleyn_ginibre.pdf>.
The complete Proposition 1 statement, lemma and proof in Section 2, printed pp. 90--93, and the full random-cluster application in Section 3, printed pp. 100--102, were freshly read. The scan was retrieved as 15 pages. Equations (3.29)--(3.33) contain the pair Ising normalization and cluster-parity event used above. The finite Boolean-cube proof, ghost extension, derivative normalization, and path comparison needed here are given explicitly in Sections 2--3. The theorem is classical; the present routed Schur application is the claimed contribution, with no claim of exhaustive literature priority.

**Original critical input freshly matched.** M. Aizenman, H. Duminil-Copin and V. Sidoravicius, *Random Currents and Continuity of Ising Model's Spontaneous Magnetization*, arXiv:1311.1937v3, 29 June 2014:
<https://arxiv.org/pdf/1311.1937v3>.
Fresh reading covered the actual definitions (1.1)--(1.4), conditions C1--C4, the transition convention, Theorem 1.2, and Corollaries 1.4--1.5 with their nearest-neighbor/transience hypotheses. These match the prescribed three-dimensional model and the already adopted critical-continuity theorem. The historical infinite-current proof was not newly rerun or represented as freshly audited in full. The direct field-limit passage in Section 6 above avoids any additional uniqueness assumption for a radial positive-field state.

The earlier exploratory searches returned several unrelated long-range and correlation-inequality papers; none is a premise. No unverified path-comparison theorem was imported. The failed current surgery and energy comparison are retained in Section 9.

**Verification scope.** A new exact rational checker is supplied with a saved execution record in the handoff. Its purpose is to test the finite FK/Ising conditioning and derivative normalizations, the routed edge counts, and the explicit budget algebra; it does not extrapolate finite cases to prove FKG, the all-order path inequality, or thermodynamic conclusions. No older checker is rerun merely for this branch or its independent review.
