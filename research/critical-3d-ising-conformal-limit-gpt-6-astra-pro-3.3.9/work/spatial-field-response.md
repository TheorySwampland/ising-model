# Spatial connected response: integrate the even ghost currents at the actual field

**Unit:** Ising 3.3.9. **Batch:** 12. **Author:** patch_response. Published baseline: 60ba64860e3fa9414f83d673532a0076c490d4d3. Read-only mathematical intake: bc175f5bff3d515466877fba44e8a886c1953bf3. The [complete problem](../input/problem.md) remains open. This manuscript is an author candidate requiring the designated independent review.

The new estimate concerns the actual connected covariance at a nonnegative, spatially varying field. In its exact double-current representation, retain every physical current and every odd ghost incidence, and integrate the remaining ghost numbers. If \(C_x\) is the physical component of \(x\), the remaining factor is exactly
\[
\exp\!\left[-2\sum_{z\in C_x}\log\cosh b_z\right].
\]
This gives a multiplicative approximation of every connected covariance, with an error bounded by \(\exp(\sum_z b_z^2)-1\), independent of the outer graph and of the observation vertices. Both the actual field and its complete normalizers are retained.

For the original source field \(b_{N,x}=t w_N(x)/\sqrt{V_N}\), the exponent is \(O_f(t^2/\chi_{\lceil N\rceil})\). Thus the approximation holds on a growing interval \(0\le t\le T_N\) whenever \(T_N^2=o(\chi_{\lceil N\rceil})\). It also applies to a homogeneous field on a genuine finite patch of volume \(O(N^3)\), with its correct field and denominator. A global homogeneous field on the infinite lattice has a different budget and is not covered by that finite total-mass estimate.

The retained odd incidences still have their original interacting current distribution. The result does not replace them by independent pins, a zero-field ensemble, or a Gaussian law. It identifies a contribution that is uniformly negligible at the variance field, while keeping the collective contribution intact. No positive fourth amplitude is proved. The original problem allows a non-Gaussian witness at any real Schwartz test; the nonnegative field hypothesis here does not add a positivity restriction to that target.

## 1. Physical graph, field, and the two different correlation functions

Let \(H=(\mathcal V,E)\) be a finite simple graph, with finite pair coefficients \(J_e\ge0\), each unordered edge counted once. The physical law is
\[
\mu_b(\sigma)=\frac{1}{Z_{\rm spin}(J,b)}
\exp\!\left\{\sum_{\{i,j\}\in E}J_{ij}\sigma_i\sigma_j
                  +\sum_i b_i\sigma_i\right\},
\qquad b_i\ge0,\quad \sigma_i\in\{-1,1\}.
\tag{SFR1}
\]
The coefficient \(b_i\) is the field in the exponent; there is no additional factor of \(\beta\). Write
\[
m_b(x)=E_b\sigma_x,\quad
G_b(x,y)=E_b(\sigma_x\sigma_y),\quad
\Gamma_b(x,y)=G_b(x,y)-m_b(x)m_b(y).
\tag{SFR2}
\]
At zero field \(G_0=\Gamma_0\). At positive field they must be distinguished. GKS gives \(\Gamma_b\ge0\) entrywise and \(G_b\ge G_0\). GHS, only on this same graph with nonnegative field coordinates, gives \(\Gamma_b\le G_0\) entrywise.

For clarity, the FK ghost representation gives the exact identity
\[
\Gamma_b(x,y)=
\phi_b(x\leftrightarrow y,\ x\not\leftrightarrow g)
+\operatorname{Cov}_{\phi_b}
 \big(1_{\{x\leftrightarrow g\}},1_{\{y\leftrightarrow g\}}\big).
\tag{SFR3}
\]
Here physical edge parameters are \(1-e^{-2J_e}\), ghost parameters are \(1-e^{-2b_i}\), and the ghost spin is fixed plus. This follows directly by expanding each interaction into an equality constraint: conditionally on the FK graph, every non-ghost cluster receives an independent fair spin and the ghost cluster receives plus. The pair expectation consists of non-ghost connection and simultaneous ghost connection, whereas the one-point mean is the ghost-connection probability. Subtracting the product of means gives SFR3. FK positive association makes its second term nonnegative. Dropping that term supplies a lower bound, not the upper covariance estimate needed in the magnetic comparison.

All subsequent estimates use currents and retain the complete connected quantity in SFR2.

## 2. Exact double-current formula, including the denominator

Add a vertex \(g\), retain all physical coefficients, and put \(J_{ig}=b_i\), with one ghost edge per physical site. Multiple contributions to the same physical field must first be added into \(b_i\); splitting that edge into several labelled pieces would change the parity classification used below. Write \(\mathbb N_0=\{0,1,2,\ldots\}\). For a current \(n\in\mathbb N_0^{E\cup E_g}\) on this augmented graph set
\[
w_b(n)=\prod_{e\in E\cup E_g}\frac{J_e^{n_e}}{n_e!},
\qquad
Z_b(B)=\sum_{\partial n=B}w_b(n),\qquad
\mathbb P_b^B(n)=\frac{1_{\{\partial n=B\}}w_b(n)}{Z_b(B)}
\tag{SFR4}
\]
when \(Z_b(B)>0\). Zero coefficients force the corresponding current number to zero. Sources are parity sets, so repeated labels cancel by symmetric difference. In particular \(B_{xy}=\{x\}\triangle\{y\}\) is empty when \(x=y\).

Expansion of the spin partition function, with \(g\) pinned plus, gives
\[
Z_{\rm spin}(J,b)=2^{|\mathcal V|}Z_b(\varnothing),\qquad
G_b(x,y)=\frac{Z_b(B_{xy})}{Z_b(\varnothing)},\qquad
m_b(x)=\frac{Z_b(\{x,g\})}{Z_b(\varnothing)}.
\tag{SFR5}
\]
There is no extra factor two in any of these ratios.

We use the standard finite switching identity. One direct proof fixes the total edge multiplicities of two currents and regards each copy of an edge as separately labelled. The factorial weights then give a common total-current weight times the number of two-colour assignments with the specified source boundaries. Recolouring along paths in each connected component gives a bijection between two admissible assignments precisely when each component contains an even number of the sources to be moved. Summing over the total current proves the identity, including zero edges and repeated marks.

Apply this recolouring with sources \(\{x,g\}\) and \(\{y,g\}\). In the resulting pair with sources \(B_{xy}\) and \(\varnothing\), moving the two ghost-source pairs is possible exactly when \(x\) connects to \(g\). When \(x\ne y\), the sourced current already connects \(x\) and \(y\) in the augmented graph; when \(x=y\), the same identity uses two empty-source currents. Subtracting from SFR5 yields
\[
\boxed{\quad
\Gamma_b(x,y)=G_b(x,y)\,
\mathbb P_b^{\varnothing,B_{xy}}
 \big(x\not\leftrightarrow g\text{ in }n^{(1)}+n^{(2)}\big).
\quad}
\tag{SFR6}
\]
Here \(\mathbb P_b^{A,B}=\mathbb P_b^A\otimes\mathbb P_b^B\): the two currents are independent before the indicated event is imposed. If \(G_b(x,y)=0\), GKS implies \(\Gamma_b(x,y)=0\); every kernel below is defined to be zero at that pair, so no division by a zero source partition is required.

This is the representation actually read in Ott, arXiv:1810.06869v2, §§2.2–2.4 and Lemma 3.2. The argument just given records the finite switching step used here without adding an unreviewed infinite-current premise.

## 3. Condition on physical currents and integrate both even ghost sectors

For a physical current \(n\in\mathbb N_0^E\) and an even physical source set \(B\), let
\[
A_B(n)=\partial_E n\triangle B,\qquad
\tau_i=\tanh b_i,\qquad c(b)=\prod_i\cosh b_i.
\]
The parity of the ghost number at \(i\) is exactly \(1_{\{i\in A_B(n)\}}\). Its total parity at \(g\) is automatically correct because \(A_B(n)\) is even. Hence, conditionally on \(n\), all ghost numbers are independent with
\[
\begin{array}{ll}
\displaystyle
\mathbb P(k_i=2r\mid n)
 =\frac{b_i^{2r}}{(2r)!\cosh b_i},
 & i\notin A_B(n),\\[6pt]
\displaystyle
\mathbb P(k_i=2r+1\mid n)
 =\frac{b_i^{2r+1}}{(2r+1)!\sinh b_i},
 & i\in A_B(n).
\end{array}
\tag{SFR7}
\]
The second line is used only on positive-probability parities, which require \(b_i>0\). At \(b_i=0\), the even distribution is the point mass at zero.

In particular an even ghost number is zero with probability \(\operatorname{sech}b_i\). Positive even numbers have total unnormalized weight \(\cosh b_i-1\); all even numbers, including zero, have weight \(\cosh b_i\). These are different sums.

The actual marginal law of the physical current is
\[
\mathbb R_b^B(n)=
\frac{w_J(n)\prod_{i\in A_B(n)}\tau_i}{Q_B(b)},
\qquad
Q_B(b)=\frac{Z_b(B)}{c(b)}
=\sum_{n\in\mathbb N_0^E}w_J(n)
       \prod_{i\in A_B(n)}\tau_i.
\tag{SFR8}
\]
Thus integrating the even ghost numbers does not leave a zero-field physical-current measure: the parity weights and the full \(Q_B\) normalization remain. No independence of the odd ghost marks is asserted.

Write \(\mathbb R_b^{A,B}=\mathbb R_b^A\otimes\mathbb R_b^B\). Take independent physical currents with laws \(\mathbb R_b^\varnothing\) and \(\mathbb R_b^{B_{xy}}\), and set
\[
A_1=A_\varnothing(n^{(1)}),\quad
A_2=A_{B_{xy}}(n^{(2)}),\quad
C_x=\text{the component of }x
       \text{ in the physical support of }n^{(1)}+n^{(2)}.
\]
Define
\[
\mathcal A_{xy}=\{C_x\cap(A_1\cup A_2)=\varnothing\},
\qquad
\Lambda_b(C)=\sum_{z\in C}\log\cosh b_z.
\tag{SFR9}
\]
On \(\mathcal A_{xy}\), \(C_x\) contains \(y\). Indeed each physical-current boundary meets a physical union component in an even number of vertices. If \(x\ne y\), absence of \(A_2\) from \(C_x\) and \(\partial_E n^{(2)}=A_2\triangle B_{xy}\) force both source marks into that component. The claim for \(x=y\) is immediate.

If \(\mathcal A_{xy}\) fails, an odd ghost edge already joins \(C_x\) to \(g\), so the event in SFR6 has probability zero. If it holds, the event is exactly that all ghost numbers at vertices of \(C_x\) are zero in both currents. The conditional independence in SFR7 gives their probability \(e^{-2\Lambda_b(C_x)}\). Ghost numbers outside \(C_x\) cannot alter that condition, since the physical support has already been fixed.

We obtain the main finite identity:
\[
\boxed{\quad
\Gamma_b(x,y)=G_b(x,y)\,
E_{\mathbb R_b^{\varnothing,B_{xy}}}
 \left[1_{\mathcal A_{xy}}e^{-2\Lambda_b(C_x)}\right].
\quad}
\tag{SFR10}
\]
The factor 2 is supplied by the two independent currents. Replacing the actual physical marginal in this formula by a different current law would invalidate it.

## 4. A multiplicative kernel estimate and a full support coupling

Define the kernel retaining the odd ghost incidences by
\[
\Gamma_b^{\rm odd}(x,y)=G_b(x,y)\,
\mathbb R_b^{\varnothing,B_{xy}}(\mathcal A_{xy}),\qquad
D(b)=2\sum_i\log\cosh b_i.
\tag{SFR11}
\]
It is nonnegative and symmetric. To see symmetry, on \(\mathcal A_{xy}\) the two physical components coincide, and otherwise the no-ghost condition cannot hold for just one of the two marks. Its name denotes a graphical kernel. It is not asserted to be a covariance matrix, a Lee–Yang object, or the covariance of a modified spin Gibbs law.

Since \(0\le2\Lambda_b(C_x)\le D(b)\), SFR10 proves
\[
\boxed{\qquad
e^{-D(b)}\Gamma_b^{\rm odd}(x,y)
\le\Gamma_b(x,y)
\le\Gamma_b^{\rm odd}(x,y)
\le G_b(x,y),\qquad
D(b)\le\sum_i b_i^2.
\qquad}
\tag{SFR12}
\]
The last inequality follows by integrating \(\tanh u\le u\) from zero. Equivalently,
\[
0\le\Gamma_b^{\rm odd}(x,y)-\Gamma_b(x,y)
\le (e^{D(b)}-1)\Gamma_b(x,y).
\tag{SFR13}
\]
This is a relative estimate even when the covariance is very small, and it is uniform in the positions of \(x,y\).

There is also an explicit coupling. Sample the actual physical currents, sample all ghost numbers with SFR7, and in a second copy retain a ghost edge precisely when its number is odd. All physical numbers are unchanged. For any pair of admissible even physical source sets, the probability that the two labelled support pairs differ is at most
\[
1-e^{-D(b)}\le\sum_i b_i^2.
\tag{SFR14}
\]
Conditionally on the physical currents, absence of every positive even ghost number has probability equal to a product of \(\operatorname{sech}b_i\) over some of the two copies of each site, and therefore at least \(e^{-D(b)}\). This proves SFR14 and the corresponding total variation bound for support observables. It does not couple the physical field law to the zero-field law.

For nonnegative test weights \(u\), put
\[
v_b(u)=u^\mathsf T\Gamma_bu,\qquad
v_b^{\rm odd}(u)=u^\mathsf T\Gamma_b^{\rm odd}u.
\]
Then
\[
e^{-D(b)}v_b^{\rm odd}(u)\le v_b(u)\le v_b^{\rm odd}(u).
\tag{SFR15}
\]
For arbitrary real test vectors \(u,v\), the valid substitute is
\[
\begin{split}
\left|u^\mathsf T(\Gamma_b^{\rm odd}-\Gamma_b)v\right|
&\le(e^{D(b)}-1)|u|^\mathsf T\Gamma_b|v|\\
&\le(e^{D(b)}-1)
\sqrt{\operatorname{Var}_0(M_{|u|})
      \operatorname{Var}_0(M_{|v|})}.
\end{split}
\tag{SFR16}
\]
The first line uses the entrywise estimate. For the second use the covariance Cauchy–Schwarz inequality in the actual field law, followed by GHS for the two nonnegative absolute-value sources on the same graph. SFR16 is not a Loewner-order assertion for \(\Gamma_b^{\rm odd}-\Gamma_b\), or for \(G_0-\Gamma_b\). It retains a legitimate interface for signed probes without imposing an extra positivity condition on the original target.

The more local exact version may also be useful. If \(\Gamma_b^{\rm odd}(x,y)>0\), condition \(\mathbb R_b^{\varnothing,B_{xy}}\) on \(\mathcal A_{xy}\). Then
\[
\frac{\Gamma_b(x,y)}{\Gamma_b^{\rm odd}(x,y)}
=E^{\rm odd}_{b,x,y}e^{-2\Lambda_b(C_x)}
\ge e^{-2E^{\rm odd}_{b,x,y}\Lambda_b(C_x)},
\]
\[
0\le1-\frac{\Gamma_b(x,y)}{\Gamma_b^{\rm odd}(x,y)}
\le E^{\rm odd}_{b,x,y}\min\{2\Lambda_b(C_x),1\}.
\tag{SFR17}
\]
This keeps the actual component field mass in place of the global bound. At a homogeneous field \(q\) in a finite graph, that mass is \(|C_x|\log\cosh q\). It is an observable in the stated conditioned current law, not in an independently chosen cluster distribution.

## 5. A nonuniform spatial attenuation bound and its sharp factor

For vertices joined by a physical positive-coupling path define
\[
d_b(x,y)=\min_{P:x\to y\ {\rm simple}}
              \sum_{z\in P}\log\cosh b_z,
\tag{SFR18}
\]
including both endpoints. For \(x=y\) use the singleton path. If there is no physical path, put \(d_b(x,y)=+\infty\); the physical spin components are independent, so \(\Gamma_b(x,y)=0\).

On \(\mathcal A_{xy}\) the physical component contains such a path. Therefore SFR10 directly gives
\[
\boxed{\quad
\Gamma_b(x,y)\le G_b(x,y)e^{-2d_b(x,y)}.
\quad}
\tag{SFR19}
\]
For a uniform field \(b_z=q\ge0\) on a connected finite graph,
\[
\Gamma_q(x,y)\le
G_q(x,y)\operatorname{sech}^{\,2(d_H(x,y)+1)}q.
\tag{SFR20}
\]
Ott's Lemma 3.2 gives the weaker factor \(\cosh(q)^{-d_H(x,y)}\) by using insertion tolerance in one of the copies. The finite refinement here conditions both copies completely. The elementary parity and insertion-tolerance ingredients are credited to the actual source; no exhaustive priority claim for SFR19 is made.

The factor 2 in SFR19 is sharp without any asymptotic calculation. Take a single physical edge \(\{u,v\}\) with \(J>0\), field \(b_u=q\), and \(b_v=0\). With \(a=\tanh J\) and \(\tau=\tanh q\),
\[
G_b(u,v)=a,\quad m_b(u)=\tau,\quad m_b(v)=a\tau,\quad
\Gamma_b(u,v)=a\operatorname{sech}^2q.
\tag{SFR21}
\]
To verify these formulas, summing over \(\sigma_v\) gives \(2\cosh J\) for either \(\sigma_u\), and \(E(\sigma_v\mid\sigma_u)=a\sigma_u\). The only path has \(d_b=\log\cosh q\), so equality holds. In the two physical-current marginals both odd ghost sets are empty: the only possible field site is \(u\), while a ghost parity set must be even. Hence \(\Gamma_b^{\rm odd}(u,v)=a\), and the lower side of SFR12 is also exact. Since \(2\log\cosh q=q^2+O(q^4)\), the leading quadratic total-field cost cannot be uniformly removed.

On the original infinite nearest-neighbor lattice with a fixed homogeneous \(q>0\), finite free boxes and ordinary positive-field uniqueness pass SFR20 to
\[
\Gamma_{\beta_c,q}(x,y)\le
G_{\beta_c,q}(x,y)
\operatorname{sech}^{\,2(\|x-y\|_1+1)}q.
\tag{SFR22}
\]
This passage needs only the physical one- and two-point limits, not a new infinite-current construction. It gives an explicit spatial bound for every positive \(q\). Its small-\(q\) rate remains of order \(q^2\); the fixed-field Ornstein–Zernike theorem does not turn it into the needed critical magnetic scale.

The prefactor in SFR19–SFR22 is the total pair expectation at that actual field. In general it is larger than \(G_0\). Replacing it by \(G_0\), or using a positive-field covariance order under adding physical couplings, would be an additional unproved step.

## 6. Original variance normalization and a growing real-field interval

Fix a nonzero nonnegative real \(f\in\mathcal S(\mathbb R^3)\), and for every sufficiently large real \(N\) set
\[
w_N(x)=f(x/N),\quad
M_N=\sum_xw_N(x)\sigma_x,\quad
V_N=E_{\mu_{\beta_c}^{\rm f}}M_N^2,\quad
S_N=\sum_xw_N(x)^2,\quad n=\lceil N\rceil.
\]
The original-state interfaces already proved in MW24–MW27 and the retained susceptibility inputs give
\[
S_N\asymp_fN^3,\qquad
V_N\asymp_fN^3\chi_n,\qquad \chi_n\longrightarrow\infty.
\tag{SFR23}
\]
The compact-source case is also covered by the earlier whole-space source-potential construction. No pure-power susceptibility exponent is assumed.

Let \(H\) be any actual finite nearest-neighbor subgraph with \(0\le J_e\le\beta_c\), of arbitrary outer depth, and let \(0\le w^H\le w_N\) vanish outside \(H\). Apply the actual field
\[
b_{N,t}^H(x)=\frac{t\,w^H(x)}{\sqrt{V_N}},
\qquad t\ge0.
\]
Its exact even-ghost cost obeys
\[
D(b_{N,t}^H)\le
\frac{t^2}{V_N}\sum_{x\in H}w^H(x)^2
\le\frac{t^2S_N}{V_N}
\le C_f\frac{t^2}{\chi_n}.
\tag{SFR24}
\]
Thus SFR12–SFR16 hold at this actual field, uniformly over \(H\), its retained couplings, and all observation sites. For its unchanged source \(M_{w^H}\), GKS at zero field and GHS at nonnegative field imply \(v_{H,b}(w^H)\le v_{H,0}(w^H)\le V_N\). Consequently
\[
0\le
\frac{v_{H,b}^{\rm odd}(w^H)-v_{H,b}(w^H)}{V_N}
\le \exp(t^2S_N/V_N)-1.
\tag{SFR25}
\]
For \(T_N^2=o(\chi_n)\), the right side tends to zero uniformly on \(0\le t\le T_N\), through all real \(N\to\infty\). The multiplicative error in SFR12 and the support coupling error SFR14 vanish uniformly on the same interval. The physical variance is not being approximated by its zero-field value.

If a patch has \(v_{H,0}(w^H)\ge\eta V_N\) and one uses its own-variance coordinate \(s\), the raw field is \(s w^H/\sqrt{v_{H,0}(w^H)}\). Its bound is instead
\[
D\le\frac{s^2S_N}{\eta V_N}.
\tag{SFR26}
\]
Keeping this denominator is necessary when comparing different genuine patches.

For the homogeneous patch field needed by MW35–MW36, put \(A_N=\|w_N\|_\infty\) and
\[
b_x=q_N=\frac{A_Nt}{\sqrt{V_N}}\quad(x\in H).
\]
Then the correct cost, before imposing any volume condition, is
\[
D(b)\le \frac{A_N^2t^2|H|}{V_N}.
\tag{SFR27}
\]
If \(|H|\le C N^3\), this is \(O_{f,C}(t^2/\chi_n)\), so SFR25's conclusion for the actual field covariance extends to that homogeneous finite patch and every retained nonnegative test source. A positive retained variance fraction is a separate condition, not a consequence of the volume bound.

In contrast, at the homogeneous field on the whole infinite lattice \(\sum_x b_x^2=\infty\). SFR27 gives no outer-volume-uniform approximation as \(H\uparrow\mathbb Z^3\) at fixed \(q>0\). Its local replacement is SFR17 and would require actual component-mass control. At \(q_N=A_Nt/\sqrt{V_N}\) and pair distance \(O(N)\), the explicit exponent in SFR22 is only \(O_f(t^2/(N^2\chi_n))\). Thus even the improved path attenuation tends to one on those separations at fixed \(t\); this observation concerns that paid factor, not the unknown actual covariance.

For a finite localized field of the form SFR24, there is a still stronger deterministic obstruction to using even-ghost killing as a fixed contraction:
\[
2\Lambda_{b_{N,t}^H}(C)\le t^2S_N/V_N
\quad\hbox{for every physical component }C.
\tag{SFR28}
\]
No choice of current path, component, or source-adapted subset can increase this bound. Hence the even sector alone cannot account for a fixed relative covariance loss in the stated interval. Any such loss of the actual covariance must also occur, up to the explicit error, in the retained odd-incidence kernel with its interacting physical-current law.

## 7. Fixed-source limits and the full Schwartz field

The finite graphical theorem is independent of an infinite-current uniqueness assumption. Its original-state use respects the following order.

First fix \(N\), a finite real \(T\), and the full summable \(w_N\). In free boxes \(H_L\uparrow\mathbb Z^3\), use the restricted source \(w_N1_{H_L}\) and the physical tilt \(tM_{w_N1_{H_L}}/\sqrt{V_N}\). The deterministic omitted \(\ell^1\) source norm tends to zero. All source variables are bounded by \(W_N=\sum_xw_N(x)<\infty\), uniformly in the box. Zero-field free convergence, followed by the bounded positive tilt, therefore gives convergence of the physical first and second moments. It is uniform over \(0\le t\le T\): exponential and differentiated exponential integrands are uniformly bounded at this fixed \(N,T\), deterministic source truncation is uniform, and the zero-field cylinder laws converge. The denominator is at least one by spin-flip symmetry.

This proves convergence to the variance
\[
v_N(t)=\operatorname{Var}_{\,e^{tM_N/\sqrt{V_N}}\mu_{\beta_c}^{\rm f}/
E_{\mu_{\beta_c}^{\rm f}}e^{tM_N/\sqrt{V_N}}}(M_N).
\tag{SFR29}
\]
The state is the localized source tilt of the prescribed critical free state. It is not the homogeneous positive-field state.

For any chosen \(\varepsilon_N\downarrow0\) and any finite \(T_N\), choose a sufficiently large actual free box at each real \(N\) so that its physical variance divided by \(V_N\) differs from SFR29 by at most \(\varepsilon_N\), uniformly on \([0,T_N]\). The finite SFR25 then supplies graphical approximants with
\[
\sup_{0\le t\le T_N}
\left|
\frac{v_{H_N,b_{N,t}}^{\rm odd}(w_N1_{H_N})}{V_N}
-\frac{v_N(t)}{V_N}
\right|
\le\varepsilon_N+\exp(T_N^2S_N/V_N)-1.
\tag{SFR30}
\]
For \(T_N^2=o(\chi_n)\) this vanishes. There is no claimed bound on the necessary outer-box depth; the approximation theorem itself is independent of it. No subsequence of source scales was selected. A separate stand-alone infinite-volume law for the odd kernel at each fixed \(N\) is not asserted or needed for SFR30.

The same fixed-source truncation argument permits arbitrary real Schwartz observation profiles in SFR16, with the explicitly displayed zero-field absolute-value-source variances as denominators. That extension does not claim comparability of a signed source's variance with the variance of its absolute value.

## 8. Sources, failed upgrades, and the remaining spatial input

The new primary read is Sébastien Ott, [Sharp Asymptotics for the Truncated Two-Point Function of the Ising Model with a Positive Field](https://arxiv.org/pdf/1810.06869v2), version 2, 26 June 2019. The field convention and fixed-\(h\) quantifier were read in §1; the current conventions and covariance representation in §§2.2–2.4; the complete Lemma 3.2 proof in §3; and the complete conditional parity proof of Lemma A.1 in Appendix A.1. The relevant printed pages 5–7, 9–10 and 26 were also actually viewed from a locally rendered copy. Its general Ornstein–Zernike proof, the ancestor behind Lemma 3.1, and the separate infinite-current mixing arguments are not premises here.

One source detail was checked directly against the page image. In this v2, the parity-current display on printed p. 6 assigns a factor \(\cosh J_e\) to the state labelled positive even. The sum over positive even integers is instead \(\cosh J_e-1\); the sum including zero is \(\cosh J_e\). SFR7 is derived from the original factorial weights and does not use that display. Lemma A.1 on printed p. 26 has the correct positive-even conditional probability. This localized source discrepancy does not replace the actual current and switching proof.

The new P332 [homogeneous-field-variance-budget](https://github.com/TheorySwampland/ising-model/blob/bc175f5bff3d515466877fba44e8a886c1953bf3/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/homogeneous-field-variance-budget.md) and its complete review were read at the pinned intake. Their Riccati lower response and exact squared-weight factor give necessary average and earlier-field variance budgets if the homogeneous magnetic upper margin already holds. Those are valid necessary directions, and supply no new upper margin for the present task. They are source context, not premises for SFR7–SFR30. None of their unread primary ancestors is promoted by this intake.

The old MW35–MW36 remainder, PSR1–PSR7 physical field comparison, and MA's finite-forest Loewner scope were checked to avoid duplicate claims. In particular the old scalar \(0\le V-v_b\le(E_bM)^2\) is not presented as new, and no general signed matrix order is inferred from entrywise GHS. Root reported the P338 whole-\(\ell^1\) lower comparison with \(G_0\); that report was not used as a proof premise or counted as this author's full read. SFR12 compares with the specified odd-incidence kernel and is not an \(\ell^2\) replacement for a lower bound by \(G_0\).

The parity factorization and finite switching principle are classical ingredients. The present composition retains both ghost sectors, the spatial component, the actual field normalizers, and the original scale in a uniform relative approximation. The sharp two-spin identity serves as a complete analytic check; no numerical enumeration, parameter search, symbolic checker, simulation, or old-program rerun was needed.

The original non-Gaussian question still requires control of the physical-current geometry and the odd ghost incidences at the variance field. They remain interacting under SFR8 and may carry a Gaussian-compatible collective response. A fixed covariance reduction under a homogeneous field is still only the necessary budget identified in MW/HVB, unless a further actual-source response comparison is supplied. No fixed Binder floor, pure-power normalization, all-mesh field/moment limit, OS/clustering result, or full Möbius covariance follows from the present estimates.
