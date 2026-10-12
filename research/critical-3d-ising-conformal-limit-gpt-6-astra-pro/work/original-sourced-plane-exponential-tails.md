# Original sourced plane-count exponential tails with an absolute information payment

Unit **Ising 3.3.1**. Author **/root/plane_core_successor**. Research date **2026-10-12 UTC**.
Candidate **RXT-v1**. Independent noncontributor review is pending. This is a separate batch after the frozen OCT-v1 and its actual author acceptance. Root supplied the original remaining target, source locators and a request to check source weights and limit order; root supplied no formula, parameter, proof or repair. All deductions here were made by this author by hand.

**Result.** At the original selected radii, for the original bulk sourced-plus-vacuum complete component and a fixed original plane patch \(\Pi=\Pi_{LR}\), define
\[
 b_{R,L}=\left(\sum_{z,z'\in\Pi}G(z,z')^2\right)^{1/2},
 \qquad K_R^*=\left\lceil4b_{R,L}\log(e+R)\right\rceil .
\]
For every unnormalized positive-count submeasure dominated by the original bulk count law, the mass above \(K_R^*\) is \(O_L(R^{-2})\), and its within-bin relative entropy against the **full original plane reference** is \(O_L(R^{-1})\). The cost of splitting this numerator is also paid, so deleting this tail changes the original conditional information by at most \(O_L(R^{-1})\). Here \(K_R^*=O_L(R\log^{3/2}(e+R))=o(|\Pi|)\), and \(a_RK_R^*\to\infty\). Only numerator mass in the upper overflow is removed; all compact bins and the entire original overflow reference remain present.

The exact sourced-current coloring is the known HJK coupling, reconstructed by unit 3.3.6 in CC. The vacuum mixed-domain determinant and root-insertion method are in MR; the scalar coefficientwise rooted bounds with exponent \(3/2\), and their derivative, are already MCC(14)–(15). Ordinary Wick domination, the original count reference floor, its linear-count information use and the binary-mixture identity are also old. The present contribution is their explicitly normalized cross-source specialization, its original critical-free plane passage, and this original-weight information payment. It is not a new coloring theorem, a new vacuum moment bound, a pure-chain many-visit estimate, or a payment of the retained original activity ratio.

## 1. The original finite experiment

Let \(H=(V,E)\) be a finite free zero-field Ising graph with finite nonnegative couplings \(J_e\). Disconnected graphs and zero couplings are allowed. Write \(G_H(A)\) for the ordinary spin moment with parity source set \(A\), \(G_H(a,b)=G_H(a\triangle b)\), and \(\mathcal Z_A\) for its current partition sum. Current weights are the original \(\prod_eJ_e^{n_e}/n_e!\). Fix deterministic nonnegative sources \(u,v\) with
\[
 C_{uv}=\sum_{a,b\in V}u_av_bG_H(a,b)>0.
 \tag{RXT1}
\]
The original ordered mark prior is \(u_av_bG_H(a,b)/C_{uv}\). Given a feasible pair, draw the independent full currents with boundaries \((a\triangle b,\varnothing)\) at the original couplings. Denote this mixed law by \(Q_{uv,H}\). Zero-weight pairs are omitted. Let \(\mathcal C\) be the **complete positive-total-current component** containing the physical mark \(a\). It also contains \(b\); when \(a=b\), the parity source is empty but the mark remains and selects a component. No current amplitude, color, positive vacuum attachment, or complete zero edge boundary is removed.

For a nonempty \(\Pi\subseteq V\), let \(M=|\mathcal C\cap\Pi|\), allowing \(M=0\). Put
\[
 \begin{split}
 P&=(G_H(z,z'))_{z,z'\in\Pi},\\
 F_u(z)&=\sum_a u_aG_H(a,z),\qquad
 F_v(z)=\sum_b v_bG_H(b,z),\\
 B&=\operatorname{tr}(P^2)=\sum_{z,z'\in\Pi}G_H(z,z')^2,\qquad
 b_\Pi=\sqrt B,\qquad
 \mathcal A=\frac{\|F_u\|_2\|F_v\|_2}{C_{uv}} .
 \end{split}
 \tag{RXT2}
\]
The diagonal gives \(B\ge|\Pi|>0\). All these quantities belong to the original ordinary spin state. In particular, \(P\) is not a covariance conditioned on a selected current support. The notation \(b_\Pi\), and later \(b_{R,L}\), is unrelated to HE's fourth-defect quantity \(D_R\).

For power series, \(\preceq\) means coefficientwise order. The finite assertion is
\[
 \boxed{
 \mathbb E_{Q_{uv,H}}\sinh(tM)
 \preceq
 \frac{t}{C_{uv}}F_v^{\mathsf T}(I-t^2P^2)^{-1}F_u\,
        \det(I-t^2P^2)^{-1/2}
 \preceq
 \mathcal A\,t(1-Bt^2)^{-3/2}.}
 \tag{RXT3}
\]
All displayed upper series have nonnegative coefficients. They converge for \(0\le t<b_\Pi^{-1}\). Coefficientwise differentiation gives
\[
 \mathbb E_{Q_{uv,H}}[M\cosh(tM)]
 \preceq
 \mathcal A(1+2Bt^2)(1-Bt^2)^{-5/2}.
 \tag{RXT4}
\]
Consequently, at \(t_0=(2b_\Pi)^{-1}\),
\[
 \begin{split}
 \mathbb E\sinh(t_0M)&\le\mathcal A/b_\Pi,&
 \mathbb E[M\cosh(t_0M)]&\le4\mathcal A,\\
 \mathbb Ee^{t_0M}&\le1+2\mathcal A/b_\Pi,&
 \mathbb E[Me^{t_0M}]&\le8\mathcal A .
 \end{split}
 \tag{RXT5}
\]
Indeed, the derivative coefficient at \(Bt_0^2=1/4\) is \(16/(3\sqrt3)<4\); the other constants are safe upper bounds. The last line uses \(e^x\le1+2\sinh x\) and \(e^x\le2\cosh x\) for \(x\ge0\). If \(\mathcal A=0\), the first-order identity proved below gives \(M=0\) almost surely, and every assertion still holds.

## 2. Source coloring without changing the current law

Conditional on the two full currents, assign independent fair signs \(\eta\) to **all** positive-union components, including isolated vertices. This auxiliary coloring leaves the original mark/current marginal unchanged. For every feasible fixed pair \(a,b\) and every parity set \(A\),
\[
 \mathbb E_{Q_{ab,H}^{\mathrm{col}}}\eta_A
 =\frac{G_H((a\triangle b)\triangle A)G_H(A)}{G_H(a,b)}.
 \tag{RXT6}
\]
Here is the exact finite switching proof, included to bind the weights. Fix a total integer current \(N\) with \(\partial N=a\triangle b\). The conditional sign moment is the indicator that every positive-support component meets \(A\) evenly. Replace each edge by its \(N_e\) labelled parallel copies. A feasible first-color parity class has exactly \(2^{|N|-|V|+k(N)}\) allocations, where \(|N|=\sum_eN_e\) and \(k(N)\) includes isolated vertices. This count is independent of the feasible class. The class \(a\triangle b\) is feasible, since taking every copy has that boundary. The class \((a\triangle b)\triangle A\) is feasible precisely when \(A\) is even in each component.

For each allocation the common prefactor is \(\prod_eJ_e^{N_e}/N_e!\); grouping allocations by multiplicities recovers exactly the two factorial weights. The sum over currents with boundaries \((a\triangle b,\varnothing)\), with the even-\(A\) indicator, therefore equals the sum with boundaries \(((a\triangle b)\triangle A,A)\). In the latter sum the \(A\)-current makes the same indicator automatic. Divide by \(\mathcal Z_{a\triangle b}\mathcal Z_\varnothing\) to obtain RXT6. The undivided identity also handles infeasible channels: if \(G_H(a,b)=0\), its left total mass and its product of spin moments are both zero. We do not define a conditioned current on such a channel.

This is the usual sourced-current coloring identity of HJK and CC, not a new law. It is a finite-volume assertion here. We will not infer a complete-component coloring kernel on an arbitrary limiting infinite current configuration from CC's limiting coloring-output theorem.

Let \(X_\Pi=\sum_{z\in\Pi}\eta_z\) and \(m_K=|K\cap\Pi|\) for every complete component \(K\). Conditional fair signs give the finite product identity
\[
 \mathbb E_{\mathrm{sign}}[\eta_a\sinh(tX_\Pi)]
 =\sinh(tM)\prod_{K\ne\mathcal C}\cosh(tm_K)
 \succeq\sinh(tM).
 \tag{RXT7}
\]
Every coefficient on the right is nonnegative. This retains the contribution of the other components in the upper expression; it does not make a physical-replica independence assertion after source selection.

For an ordered list \(z_1,\ldots,z_{2n+1}\in\Pi\), let \(Z\) be its parity set. Repetitions remain labelled occurrences in the sums. RXT6 gives
\[
 \mathbb E_{Q_{ab,H}^{\mathrm{col}}}
       [\eta_a\eta_{z_1}\cdots\eta_{z_{2n+1}}]
 =
 \frac{G_H(b\triangle Z)G_H(a\triangle Z)}{G_H(a,b)}.
 \tag{RXT8}
\]
Both numerator factors are ordinary even spin moments and are nonnegative. Multiply by the **original** ordered prior before any comparison. Exactly one \(G_H(a,b)\) cancels, leaving \(u_av_b/C_{uv}\). Infeasible channels contribute zero by the undivided identity. For \(n=0\), this also proves
\(\mathbb E_{Q_{uv,H}}M=F_v^{\mathsf T}F_u/C_{uv}\).
Thus a vacuum bound has not been moved to a sourced probability measure without its source factor.

## 3. Ordinary Wick domination and the determinant calculation

We use only ordinary labelled Wick domination. Its switching proof, already written in the project's ordinary-Wick section of the Lee–Yang repair and in the MCC review, can be given directly. For \(2r\) labelled spin occurrences \(x_1,\ldots,x_{2r}\), let \(A\) be their parity set. In a double current with boundaries \((A,\varnothing)\), let \(m_C\) count the labelled occurrences in the complete component of the first physical mark. Switching this mark with each other labelled occurrence yields
\[
 \sum_{j=2}^{2r}G_H(x_1,x_j)
  G_H(A\triangle x_1\triangle x_j)
 =
 \mathcal Z_\varnothing^{-2}
 \sum_{\partial n_1=A,\,\partial n_2=\varnothing}
       w(n_1)w(n_2)(m_C-1)
 \ge G_H(A).
\]
Parity makes \(m_C\) even, and \(m_C\ge2\) because that component contains the first occurrence. This remains valid when occurrences coincide and cancel from \(A\): the marks are retained, and a coincident pair has covariance one and connection indicator one. Induction and \(G_H\ge0\) give the usual sum over all Gaussian pairings. The stronger defective all-order formula printed in ADC(6.44), the Lee–Yang source-defect lemma, and any old numerical countercheck are not inputs here.

Apply that ordinary Wick bound separately to the two moments in RXT8. Let \(g^{(1)},g^{(2)}\) be independent centered Gaussian vectors with covariance \(G_H\), used **only** to evaluate the nonnegative pairing sum. The resulting majorant is
\[
 \frac1{C_{uv}}\mathbb E\left[
  \left(\sum_bv_bg_b^{(1)}\right)
  \left(\sum_au_ag_a^{(2)}\right)
  \exp\left(t\sum_{z\in\Pi}g_z^{(1)}g_z^{(2)}\right)\right].
 \tag{RXT9}
\]
Its even powers vanish; its odd coefficients are the two ordinary Wick sums with the exact original source denominator. The Ising field is not assumed Gaussian.

For completeness, evaluate this finite Gaussian expression. Put \(x=g_\Pi^{(1)}\), \(y=g_\Pi^{(2)}\). Their independent covariance is \(P\). Finite couplings give every spin configuration positive probability, so \(G_H\), and hence \(P\), are positive definite: a nonzero linear form cannot vanish on every sign configuration. Conditional Gaussian means of the two source insertions are \(F_v^{\mathsf T}P^{-1}x\) and \(F_u^{\mathsf T}P^{-1}y\). The change of variables \(r=(x+y)/\sqrt2\), \(s=(x-y)/\sqrt2\) makes the exponent \(t(\|r\|^2-\|s\|^2)/2\). Gaussian integration gives normalizer \(\det(I-t^2P^2)^{-1/2}\). The normalized mixed covariance is
\[
 \frac12\big[(P^{-1}-tI)^{-1}-(P^{-1}+tI)^{-1}\big]
 =tP^2(I-t^2P^2)^{-1}.
\]
Contract the two conditional source means to obtain exactly the middle expression in RXT3. The required Gaussian integrability holds because \(t^2B<1\) implies \(t\|P\|<1\). No conditional Ising Gaussian law has been invoked.

The matrix \(P\) is positive semidefinite and entrywise nonnegative, so
\[
 0\le F_v^{\mathsf T}(P^2)^nF_u
 \le\|F_u\|_2\|F_v\|_2B^n,\qquad
 \operatorname{tr}(P^{2j})\le B^j
 \quad(n\ge0,\ j\ge1).
 \tag{RXT10}
\]
The first upper bound uses the operator norm \(\|P^2\|\le\operatorname{tr}(P^2)=B\); it is not an entrywise-to-matrix-order deduction. For the second, sum the \(j\)-th powers of the nonnegative eigenvalues of \(P^2\). Expanding the determinant logarithm gives
\[
 \det(I-t^2P^2)^{-1/2}
 =\exp\left(\frac12\sum_{j\ge1}
       \frac{t^{2j}\operatorname{tr}(P^{2j})}{j}\right)
 \preceq (1-Bt^2)^{-1/2}.
 \tag{RXT11}
\]
Exponentiation preserves this order because all compared coefficients are nonnegative. Combining RXT7–11 proves RXT3. RXT4 follows by **coefficientwise** differentiation, not by differentiating a mere pointwise inequality, and RXT5 follows as stated.

MR already supplies this determinant/root method for vacuum mixed-domain contact; its available report is explicitly an author self-review. MCC(14)–(15), with its complete printed independent report, already supplies the scalar rooted \(3/2\) majorant and derivative in that vacuum setting. This finite derivation verifies the cross-source placement needed here instead of importing their vacuum probability laws unchanged. It also retains the determinant contribution of other components; it is not the pure-chain \(k\)-visit bound which the ADC two-visit proof does not provide for \(k>2\).

## 4. The original critical plane and the correct outer-volume order

Now use the original critical **free** nearest-neighbor Ising state on \(\mathbb Z^3\) at \(\beta_c\). Keep the fixed nonzero nonnegative smooth original profiles supported in the opposite blocks \(\pm3e_1+(-1,1)^3\), sampled as \(u_R(a)=u(a/R)\), \(v_R(b)=v(b/R)\), and \(w_R=u_R+v_R\). Work only at the original selected integer radii. Let \(n_R\) be their selected integer with \(16R\le n_R<16(R+1)\), set \(g_R=G(n_Re_1)\), and keep \(a_R=(R+1)/\chi_R\). Fix the original integer \(L\ge8\) before increasing \(R\), and set \(\Pi=\{0\}\times[-LR,LR]^2\) with the original lattice convention.

Define \(P_R,F_u,F_v,C_{uv},B_R,b_{R,L},\mathcal A_R\) from this original infinite free state by RXT1–2. The old HE10/HE13 selected-scale bounds give
\[
 C_{uv}\ge cR^6g_R,\qquad
 \sup_{z\in\Pi}(F_u(z)+F_v(z))\le C_LR^3g_R,\qquad
 a_R\asymp(R^2g_R)^{-1}.
 \tag{RXT12}
\]
Their original profile and selected-radius hypotheses are retained.

We also need the ordinary bound \(G(x,y)\le C(1+\|x-y\|_\infty)^{-1}\) in precisely the critical free state. Here is the short deduction using only the stated susceptibility and MMS inputs. In the infinite subcritical nearest-neighbor state with \(\beta_c/2\le\beta<\beta_c\), ADC Theorem5.6, equation(5.24), with \(\ell=1\), gives \(\chi_r\le C(r+1)^2\), uniformly in this interval; \(\chi_1\) is bounded by the finite number of spins in its fixed cube. For \(n=\|x\|_\infty\ge6\), set \(r=\lfloor n/3\rfloor\). Every \(y\in[-r,r]^3\) satisfies \(\|y\|_1\le n\), so MMS(5.4) gives \(G_\beta(y)\ge G_\beta(x)\). Thus \(G_\beta(x)\le\chi_r/|[-r,r]^3|\le C/n\). Smaller \(n\) is absorbed into the constant.

For a fixed finite free outer volume, its correlations at subcritical \(\beta\) are bounded by the infinite subcritical correlations by GKS. Pass \(\beta\uparrow\beta_c\) at that fixed finite graph, where the spin expectations are analytic, and then exhaust free volumes at fixed \(x\). This gives the stated envelope in the original critical free state. The same order gives \(\chi_R\le C(R+1)^2\). This argument uses Theorem5.6's stated susceptibility bound and the inner-cube MMS comparison; it does not use the first annular arrow printed in ADC(5.36), repair the primary's other recorded typography, or import a whole critical continuity theorem.

Since \(|\Pi|\asymp_LR^2\), these bounds imply
\[
 \mathcal A_R\le C_LR^2g_R\le C_LR,\qquad
 b_{R,L}\ge\sqrt{|\Pi|}\ge c_LR,\qquad
 b_{R,L}^2\le C_LR^2\log(e+R),\qquad
 a_R\ge c/R .
 \tag{RXT13}
\]
For the first bound, \(\|F_u\|_2\|F_v\|_2\le C_LR^8g_R^2\), divided by \(C_{uv}\ge cR^6g_R\). The envelope at \(n_Re_1\) gives \(g_R\le C/R\). For the square-sum bound, at each plane site \(z\) the plane shell of radius \(j\) has \(O(j+1)\) sites and squared covariance \(O((j+1)^{-2})\); sum to \(2LR\), then sum \(z\). Its diagonal is included. In particular \(\mathcal A_R/b_{R,L}\le C_L\). The last inequality follows from the critical-free susceptibility upper bound.

We pass RXT5 without assuming stochastic monotonicity of sourced-current measures or an infinite-component coloring kernel. Fix \(R,L\). Exhaust finite free boxes \(H\) containing all the finite source supports and \(\Pi\). Their correlations and finite source sums converge, \(C_{uv,H}\to C_{uv}>0\), and \(\mathcal A_H\to\mathcal A_R\). GKS gives \(B_H\le B_R\). Use the **fixed** \(t_0=(2b_{R,L})^{-1}\) in all those finite graphs; then \(B_Ht_0^2\le1/4\).

Fix an auxiliary path box \(K\) containing the source supports and \(\Pi\), and count only plane vertices connected to the chosen root by paths inside \(K\). This count is a function of finitely many current coordinates and is at most the full finite-\(H\) count. Each of \(\sinh(t_0m)\), \(m\cosh(t_0m)\), \(e^{t_0m}\), \(me^{t_0m}\) is nonnegative and increasing for \(m\ge0\). Bound it before passing \(H\). The original current cylinder limit, with its actual finite ordered source weights, is the one already fixed by PS and its PVC input. Thus at this fixed \(K\) the bounds pass with the original denominator. Then increase \(K\): every connection has finite witnessing paths, so the cylinder counts increase to the complete positive-union count. Monotone convergence proves the limiting RXT5 estimates with \(b_{R,L}\) and \(\mathcal A_R\). Throughout, \(M\le|\Pi|\); no assertion of almost-sure finite whole components is needed for this step, and no entropy is passed through a weak current limit.

In particular, in the original infinite critical free law,
\[
 \mathbb E_{Q_{uv}}e^{M/(2b_{R,L})}
 \le1+2\mathcal A_R/b_{R,L}\le C_L,\qquad
 \mathbb E_{Q_{uv}}[Me^{M/(2b_{R,L})}]
 \le8\mathcal A_R\le C_LR.
 \tag{RXT14}
\]

## 5. Pay the actual original tail information

Use the full original ordered plane-mark reference \(Q_p\), \(p=1_\Pi\), with normalizer \(V_p=\sum_{z,z'\in\Pi}G(z,z')\). Retain its diagonal marks, sourceless marked-root sector, full positive-current components, actual exterior, zero boundaries and all original records. Its count law \(q_k=Q_p(M=k)\) is a probability on \(1\le k\le K_\Pi=|\Pi|\).

Let \(0\le\alpha_k\le Q_{uv}(M=k)\), \(1\le k\le K_\Pi\), and \(m=\sum_k\alpha_k\le1\). This may be the original dense numerator or any of its actual support/cap restrictions; it is not normalized. The bulk law's \(M=0\) sector and original larger-record cemetery convention are unchanged. A further gate is not itself declared free by proving a bound for the tail of its resulting dominated numerator.

For any finite prescribed partition \(\mathcal B_R\) of the count alphabet, set \(q_B=\sum_{k\in B}q_k\) and \(\gamma_B=\sum_{k\in B}\gamma_k\), and define
\[
 \mathcal R(\gamma)=
 \sum_{B:\gamma_B>0}\ \sum_{\substack{k\in B\\\gamma_k>0}}
 \gamma_k\log\frac{\gamma_kq_B}{\gamma_Bq_k}.
 \tag{RXT15}
\]
All zero terms are zero. In the intended application the partition is exactly CB's compact bins in \(a_RM\in[0,1)\) and its **single whole overflow** \(a_RM\ge1\). No partition or reference restriction is made below.

The old every-integer reference floor, adopted in PS12 from RL/IC, is
\[
 q_k\ge V_p^{-1}e^{-c_{\mathrm{ref}}k},\qquad
 c_{\mathrm{ref}}=12\beta_c+\log_+(2/\beta_c^2),\qquad
 K_\Pi\le V_p\le K_\Pi^2.
 \tag{RXT16}
\]
Its diagonal marked-plane-tree construction retains the full zero boundary and exact exterior factor. Because the reference is the full original \(Q_p\), those thin records are allowed. Neither this floor nor the already explicit linear-count entropy use in PLCT16 is new here.

For \(K\ge0\), let \(\nu_k=\alpha_k1_{\{k>K\}}\) and \(\epsilon=\sum_k\nu_k\). Domination and RXT14 give the **absolute original** mass and first-moment bounds
\[
 \epsilon\le(1+2\mathcal A_R/b_{R,L})e^{-K/(2b_{R,L})},
 \qquad
 \sum_k k\nu_k\le8\mathcal A_Re^{-K/(2b_{R,L})}.
 \tag{RXT17}
\]
Indeed, on \(M>K\) multiply the inequalities
\(1\le e^{(M-K)/(2b_{R,L})}\) and
\(M\le Me^{(M-K)/(2b_{R,L})}\) by its indicator and average under the original law. The bounds do not acquire a spurious factor \(m\).

Since \(\nu_k/\nu_B\le1\) and \(q_k\le q_B\le1\), dropping only the nonpositive numerator logarithm in RXT15 pays
\[
 \boxed{
 \begin{split}
 0\le\mathcal R(\nu)
 &\le(\log V_p)\epsilon+c_{\mathrm{ref}}\sum_k k\nu_k\\
 &\le\left[(1+2\mathcal A_R/b_{R,L})\log V_p
                 +8c_{\mathrm{ref}}\mathcal A_R\right]
                 e^{-K/(2b_{R,L})}.
 \end{split}}
 \tag{RXT18}
\]
Nonnegativity is conditional KL nonnegativity on the finite alphabet. All \(q_k,q_B\) remain the original ones. This upper bound includes the actual tail mass; the relative entropy of a normalized rare tail is not used as its payment.

Choose
\[
 K_R^*=\left\lceil4b_{R,L}\log(e+R)\right\rceil .
 \tag{RXT19}
\]
If this exceeds the count capacity, the tail is empty. RXT13 and RXT16–18 give, uniformly over all allowed numerators,
\[
 \epsilon_R=O_L(R^{-2}),\qquad
 \mathcal R(\nu_R)=O_L(R^{-1}),\qquad
 K_R^*=O_L(R\log^{3/2}(e+R)),\qquad
 K_R^*/|\Pi|\to0,\quad
 a_RK_R^*\ge c_L\log(e+R)\to\infty.
 \tag{RXT20}
\]
The ceiling only improves \(e^{-K_R^*/(2b_{R,L})}\le(e+R)^{-2}\), and contributes at most one to the count threshold. The logarithmic reference term is \(O_L((\log R)/R^2)\), the first-moment term is \(O_L(1/R)\). The last inequality uses both \(a_R\ge c/R\) and \(b_{R,L}\ge c_LR\). Thus eventually the available alphabet extends above the cutoff, while all removed counts lie inside the upper part of the original overflow. This is not a claim that this available tail has a positive original mass.

Put \(\alpha^{\le K}=\alpha-\nu\). The old exact same-reference mixture identity is
\[
 \mathcal R(\alpha)
 =\mathcal R(\alpha^{\le K})+\mathcal R(\nu)-I_K,\qquad
 0\le I_K\le mH_2(\epsilon/m)\le H_2(\epsilon),
 \quad H_2(t)=-t\log t-(1-t)\log(1-t).
 \tag{RXT21}
\]
Expanding the two restricted numerator logarithms leaves the weighted conditional mutual information of the restriction flag and count given the unchanged bin, proving the identity and first bound. For \(0<\epsilon<m\le1\), the derivative in \(m\) of \(mH_2(\epsilon/m)\) is \(\log[m/(m-\epsilon)]\ge0\). This proves the second bound. Continuous conventions cover \(\epsilon=0\), \(\epsilon=m>0\), and \(m=0\), in the last case with all quantities zero.

For large \(R\), \(\epsilon_R\le C_LR^{-2}\le1/2\). Binary entropy monotonicity on that interval, and \(H_2(t)\le t\log(1/t)+t\), give \(I_{K_R^*}=O_L((\log R)/R^2)\). Hence
\[
 \boxed{\left|\mathcal R(\alpha)
        -\mathcal R(\alpha^{\le K_R^*})\right|=O_L(R^{-1}).}
 \tag{RXT22}
\]
The reference mass in the overflow still includes all counts on both sides of the cutoff. No monotonicity of conditional KL under numerator deletion was assumed.

## 6. Composition at the original remaining target

The moment and absolute tail estimates require **no** vanishing-deficit branch. For the original CB/PS16 application, keep exactly its stipulated same selected family with
\(0<\delta_R\le1/2\) eventually, \(\delta_R\to0\), and
\(J_R=\log(1/\delta_R)\to\infty\). No existence of that family is asserted.

Let \(\mu_k=Q_{uv}(M=k,\mathsf D)\) be PS's original unnormalized dense numerator. Keep its already fixed \(T_R=\lceil\max\{8,R^3\}\rceil\), \(N_R=\lceil RT_R\rceil\), and either genuine old numerator
\(\zeta_R=\mu_{N_R}^{\mathrm{sp}}\) or
\(\zeta_R=\mu_{N_R}^{[N_R]}\).
PS8 and RXT22 give
\[
 \left|\mathcal R(\mu)
 -\mathcal R(\zeta_R1_{\{k\le K_R^*\}})\right|
 =O_L(R^{-1})=o(J_R).
 \tag{RXT23}
\]
The \(o(J_R)\) conclusion is only on the stated collapse family; the absolute comparison is already valid at the original selected scales.

In the spatial case the retained density is still exactly
\[
 1_{\{k\le K_R^*\}}\,
 \mathbb E_{Q_p}\!\left[
  1_{\mathsf D(S)}1_{\{S\subset\Lambda_{N_R}\}}
  \frac{V_p}{C_{uv}}\frac{A_{uv}(S)}{A_p(S)}
  \,\middle|\,M=k\right].
\]
Its bin density is the retained original numerator mass divided by the full original \(q_B\). The capped case keeps its genuine capped numerator activity. No current is restarted in \(\Lambda_{N_R}\), and no actual exterior factor, ordered source weight, zero boundary, amplitude or cemetery convention is changed.

One may also keep whichever already paid cutoff is smaller. OCT-v1 supplies \(K_R^\sharp=\lceil a_R^{-2}/s_R\rceil\) for \(1\le s_R\le J_R\), \(s_R\to\infty\), \(s_R=o(J_R)\), on that same family. Define
\[
 K_R^\diamond=\min(K_R^\sharp,K_R^*).
 \qquad
 \left|\mathcal R(\alpha)
       -\mathcal R(\alpha1_{\{k\le K_R^\diamond\}})\right|
 =o(J_R).
 \tag{RXT24}
\]
Here is the explicit payment, without KL monotonicity. The removed event is the union of the two original upper-count events. Its mass is at most the sum of their already bounded original masses, tending to zero. The nonnegative original pointwise reference allowance \(c_{\mathrm{ref}}k+\log V_p\) integrated over that union is at most the sum of the two previously paid such integrals. OCT14/20 bounds the first by \(C_{2,L}c_{\mathrm{ref}}s_R+o(1)=o(J_R)\); RXT18/20 bounds the second by \(O_L(R^{-1})\). The actual binary split is at most the entropy of the union's mass and tends to zero. RXT21 then proves RXT24. Both cutoffs have scaled height tending to infinity and are \(o(|\Pi|)\), so their minimum has these properties too. RXT's cutoff is not claimed uniformly smaller than OCT's.

The retained small and middle counts, including compact-bin integer variation and the surviving overflow interval, still carry the full original \(A_{uv}/A_p\) variation. No bound on that retained conditional information or signed response gap has been proved. A positive original selected mass or four-mark response is not supplied by an upper tail estimate. The original non-Gaussian conformal scaling-limit target and O1–O5 remain **OPEN**.

## 7. Sources, deduplication and formation boundaries

Exact bodies, immutable identities, complete versus bounded reads, prior same-person readings and actual review/acceptance roles are in the personal-source ledger and remote verification. The following names identify mathematical use, not transferred reading credit.

| Source | Actual use | Boundary |
|---|---|---|
| HJK, *A General Coupling for Ising Models and Beyond*, [fixed v2 HTML](https://arxiv.org/html/2506.10765v2), Proposition3 and the recorded appendix proofs | Known finite sourced-current coloring and its exact positive-support conventions | Only the specified operative passages were read; no whole-paper audit or new coupling claim |
| Unit3.3.6 [CC main](../input/peer-audits/p25-peer336-current-color-source.md.txt) and [complete review](../input/received/p76/3c1af2c1626c00203fc3a792144a357ce8612780-CC-review.md.txt) | Direct integer-copy reconstruction and source normalization | Full bodies read; its critical theorem concerns coloring outputs, not an unspecified infinite-component kernel; old reviewer source-contributor role retained |
| [MR main](mixed-rooted-contact-resolvent.md), [MR self-review](review-mixed-rooted-contact-resolvent.md), [MCC main](../input/received/p76/3d3d78e0292c020fef2e77a063e6c2e2f2015a7e-MCC-main.md.txt) and [complete MCC review](../input/received/p76/29f9824c603b8f29f10b80f8d7d7bec256d35adb-MCC-review.md.txt) | Old determinant/root insertion, scalar rooted coefficientwise majorant and derivative | MR's report is author self-review; MCC's printed complete independent scope and coauthor formation note remain as printed; no fresh old vote or claimed fresh recursive ancestor acceptance |
| [Ordinary Wick section](lee-yang-fourth-defect-repair.md), Section3 | Ordinary repeated-label Wick recursion, also reconstructed above | No Lee–Yang source lemma, ADC(6.44) stronger formula, received checker or mathematical program used |
| HE main/review, complete count-CB P27 review/record/adoption | Original selected source/plane scale and carrier | Own earlier full reads plus stated new bounded rereads; old HE report's prior contribution is not called independent |
| ADC, [fixed v4 HTML](https://arxiv.org/html/1912.07973v4), MMS(5.4) and Theorem5.6(5.24) | Subcritical susceptibility and radial comparison for the written critical-free envelope | Exact bounded primary reading only; own inner-cube passage does not use or silently repair the printed(5.36) annular arrow |
| PS full main/review and actual acceptance; PLCT full main/review and actual acceptance | Original q floor, linear-count information cost, unchanged bins, true activity/exterior, and exact mixture | These are old payments/identities, not a new q theorem; original fine entropy still open |
| OCT-v1 with its complete independent report and actual author acceptance | Optional paid minimum-cutoff composition RXT24 | Separate frozen batch; this author is OCT author, so its acceptance and this use add no independent vote |

The full LB and C main/review bodies, the full fixed-count source comparison, reflection gluing and source-move audits, and the distinct boundary-spin CB were read during route selection. LB21a already supplies its stated positive high-induced-branch bulk mass result; it is not counted as new here. C's scalar insufficiency example is abstract, the recordwise gluing obstruction does not disprove every aggregated kernel, and the boundary-spin CB uses its different experiment and remaining positive premise. None of these route-comparison results is an additional RXT theorem premise. The earlier QF intake remains a different-law comparison and is not reused as a sourced moment theorem.

Only the original outer free limit at fixed sources and plane is passed first. The selected \(R\) limit follows at fixed \(L\); no growing-\(L\) estimate, all-real-radius extension, scale-independent fourth-deficit lower bound or existence of a collapse family is proved. Old a's direction in the much earlier SAC continuation does not supply an unsaved RXT proof.

The unfrozen v0 checkpoint is preserved separately with its incomplete reading-status note. The complete CC/MCC reviews, ordinary Wick source and recorded HJK/ADC passages have now actually been read, and complete immutable GitHub bodies verified, as itemized by their actual read receipts. The ledger does not infer an unrecorded exact time for each earlier read from a checkpoint's status text. OCT's independent review and true author reception occurred separately before this final RXT candidate. No mathematical program, simulation, CAS, enumeration, received helper/checker or Git CLI was run; text/JSON/byte/hash administration is not mathematical evidence. All old authors' texts, reviews, acceptances, other units and shared/canonical objects remain unmodified.
