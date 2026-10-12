# Physical fee budget for a finite unread-edge activation depth

Ising 3.3.4; AEV v2 author candidate, 2026-10-12 UTC; first v1 frozen 2026-10-11 UTC. Mathematical author: root. **Pending completion of the same complete independent nonauthor review.** This new text adopts the fixed-source critical kernels and the exact P57 physical projection at the immutable sources in its companion ledger. It edits no previous manuscript, changes no physical law or query policy, and claims no whole-repository novelty.

**Result.** On the data consisting of the complete actual second current and all queried first-current counts, define the minimum number of still unread first-current edges needed to connect an original generating root to the target balls. The three original physical fees have a common exponentially discounted budget for that number over **all** query indices. A depth cutoff growing as a sufficiently small constant times \(\log(1/\delta_R)\) is therefore paid on a stipulated positive-deficit collapse family. This extends P57's zero-depth visible sector. The finite-energy path mechanism itself is already in AB4–5; its use here requires a different single-current kernel, conditional sigma-field, physical measure and actual-loss restoration. The deep-activation complement is not estimated.

## 1. Original physical coefficients and the precise adopted projection

Fix the original zero-field free nearest-neighbour critical model on \(\mathbb Z^3\), with unit coupling and inverse temperature \(\beta_c\), and a real \(R\ge1\). Retain
\[
 t=\tanh\beta_c,\quad a_\beta=1-\operatorname{sech}\beta_c\in(0,1),\quad
 w_z=e^{-|z|_2^2/(2R^2)},\quad
 V=E\left(\sum_z w_z\sigma_z\right)^2,\quad
 \delta_R=\frac{3V^2-E(\sum_z w_z\sigma_z)^4}{2V^2}.
 \tag{AEV1}
\]
The generating ordered marks have mass \(w_aw_bG_0(a,b)/V\), their independent currents have sources \((a\triangle b,\varnothing)\), and the independent **ordered target pair** has mass \(w_xw_yG_0(x,y)/V\). The target coordinates are not independent of one another. All repeated physical labels remain. Let \(P^{\rm full}\) be this original complete-current law and \(K\) its original generating rooted union component, exactly as in PJP11–12.

Keep the nominal NS policy, ordinary completion, pre-separation stop \(T\), CR observation \(\nu\le T\), cap \(\Lambda>1\), retained event and Far rule. The only added quantities below are restrictions of existing fees, not new stops. Let \(\lambda=(k,\beta_k,x,y)\) be a supported legal parity history and target pair. Write \(H=G\setminus F_k\), \(e=\{u,v\}\), \(D=H\setminus e\), \(E=\{u,v\}\), \(S=S_{1,k}\), \(S_2=S_{2,k}\), \(X=x\triangle y\), and
\[
 \begin{gathered}
 a_i=g_D(S\triangle iE),\quad b_i=g_D(S\triangle X\triangle iE),
 \quad \mathfrak d=a_0b_1-a_1b_0,\quad
 \eta=\mathbf1_{\{\mathfrak d<0\}},\\
 A=S\triangle\eta E,\quad C=S\triangle X\triangle(1-\eta)E,\quad
 s=g_H(S),\quad s'=g_H(S\triangle X),\quad s_2=g_H(S_2),\\
 \mathsf P=g_D(A)g_D(C),\quad
 \mathsf Q=g_D(A\triangle E)g_D(C\triangle E),\quad
 r=\mathsf Q/\mathsf P,\quad q_i=t^ib_i/(b_0+tb_1).
 \end{gathered}
 \tag{AEV2}
\]
Divisions are confined to P57's supported live nonbridge heavy-fee indices \(\mathscr I_+\), where \(|\mathfrak d|=\mathsf P-\mathsf Q>0\); every excluded term is zero before division. Keep
\(m_\lambda=\mathbf1_{\mathcal E_{R,k}}\mathbf1_{\mathsf{Far}_{k,L}}r_{0,k}\in[0,1]\),
with the original integer radius \(L\ge0\). The exact coefficient and actual answered loss are
\[
 \begin{gathered}
 \mathcal W_\lambda=
 \frac{w_aw_bw_xw_y}{V^2}\,t^{n_k+1}\zeta_{F_k+e}^{\,2}
 \frac{s_2}{s'}\,G_0(x,y)L_km_\lambda,\\
 \mathcal W_\lambda|\mathfrak d|
 =\mu_k(\beta_k)\pi(x,y)p_\eta m_\lambda h_\lambda,\qquad
 h_\lambda=L_kq_{1-\eta}(1-r),\\
 h_k=\mathbf1_{\{k<\nu\}}(L_k-L_{k+1})\ge0,\qquad
 \sum_kh_k\le\mathbf1_{\mathcal A}\min\{\xi,\Lambda\}\le\Lambda .
 \end{gathered}
 \tag{AEV3}
\]
Here \(n_k\) is the total queried odd count, \(\zeta\) the original vacuum parity-cylinder factor, and \(\mu_k,\pi,p_\eta,\xi,\mathcal A\) are exactly PJP1–3's original quantities. At an index in \(\mathscr I_+\), on the actual heavy answer \(h_k=h_\lambda\); on the opposite first answer the loss is zero. The sum is a bound for actual answered decrements on the original completed sample.

For the conditional restorations below explicitly set
\(h_k^+=\mathbf1_{\{\lambda_k\in\mathscr I_+\}}h_k\), so
\(0\le h_k^+\le h_k\) and \(\sum_k h_k^+\le\sum_k h_k\le\Lambda\).
This is a restriction of the original loss used in the proof, not a change to \(h_k\) or the process. An excluded fee node, for example \(m_\lambda=0\), need not have \(h_k=0\). Every summand involving a conditional kernel below is defined as zero off \(\mathscr I_+\) before evaluating that kernel; \(h^+\) keeps that restriction explicit.

At this fixed history and heavy answer, retain the exact full completion
\[
 \begin{gathered}
 \Pi_\lambda^{\rm orig}
 =\sum_{\epsilon=0}^1p_\epsilon^{(2)}
       \mathcal Q_{\lambda,\eta,\epsilon}
       \otimes P_D^A\otimes P_D^{T_\epsilon}
 =\alpha_\lambda\otimes\Upsilon_\lambda,\qquad
 \alpha_\lambda=P_D^A,\\
 T_\epsilon=S_2\triangle\epsilon E,\quad
 p_\epsilon^{(2)}
 =\frac{t^\epsilon g_D(T_\epsilon)}
         {(1+t g_D(E))s_2},\qquad
 \mathcal G_\lambda^{2,q1}
 =\sigma\!\left(N_2,(N_f^{(1)})_{f\in F_k\cup\{e\}}\right).
 \end{gathered}
 \tag{AEV4}
\]
\(\mathcal Q\) includes both colours' magnitudes on **all** queried edges and the current edge. \(\Upsilon\) includes the full actual second current and those queried first counts. The remaining first factor is identical for both actual second answers; the test source \(C\) is not the actual \(T_\epsilon\).

Use PJP5–7's unchanged first-current test probability \(\mathfrak t_\lambda(n_1)\), test no-connection/source-hit normalizer \(\varpi_\lambda\), and numbers \(\omega_\lambda,c_\lambda\in[0,1]\). The three densities and fees are
\[
 \begin{gathered}
 d_C=\omega\mathfrak t/\varpi,\quad
 d_K=c\mathfrak t/\varpi,\quad
 d_E=\mathbf1_{\{c>1/2\}}(\omega d_K-1)_+,\quad
 \bar d_X=E_{\alpha_\lambda}d_X\le1,\quad d_E\le d_C,\\
 \mathcal X(bF)=
 \sum_{\lambda\in\mathscr I_+}\mathcal W_\lambda|\mathfrak d|
     b_\lambda E_{\Pi_\lambda^{\rm orig}}[d_XF_\lambda],
 \qquad X\in\{C,K,E\}.
 \end{gathered}
 \tag{AEV5}
\]
Thus \(\mathcal C=\mathcal C_{\rm attach}\), \(\mathcal K=\mathcal K_{\rm conn}\), and \(\mathcal E=\mathcal R^\omega\). At \(\varpi=0\) the divided densities are zero by the existing convention. The test event includes its exterior allocation square; neither \(\mathfrak t\) nor the positive part is moved through another expectation. \(b_\lambda\in[0,1]\) is an original predictable mask; \(F_\lambda\in[0,1]\) may depend on the actual completion. Each fee has the existing finite bound \(J_{0,R}=\sum\mathcal W_\lambda|\mathfrak d|\le3\).

PJP8–10 proves the exact, **coarse-data-only** identity
\[
 F_\lambda\in\mathcal G_\lambda^{2,q1}
 \quad\Longrightarrow\quad
 \mathcal X(bF)=
 E_{P^{\rm full}}\sum_k h_k^+m_{\lambda_k}b_{\lambda_k}
                  \bar d_{X,\lambda_k}F_{\lambda_k}.
 \tag{AEV6}
\]
The unaveraged densities need not be bounded by one. AEV6 does not apply to general events involving the unread first current.

## 2. Finite unread-edge positivity under the actual first-current kernel

For every fixed retained graph \(D\), feasible finite source \(A\) with \(g_D(A)>0\), and finite set \(B\subset E(D)\),
\[
 P_D^A\{n_f>0\text{ for every }f\in B\}\ \ge\ a_\beta^{|B|}.
 \tag{AEV7}
\]
For a finite free graph, condition on its full first-current parity configuration. Counts at different edges are then independent, with kernels
\[
 K_0(j)=\frac{\mathbf1_{\{j\ {\rm even}\}}\beta_c^j}{j!\cosh\beta_c},
 \qquad
 K_1(j)=\frac{\mathbf1_{\{j\ {\rm odd}\}}\beta_c^j}{j!\sinh\beta_c}.
\]
An odd count is positive with probability one; an even count is positive with probability \(a_\beta\). Conditional positivity on all edges of \(B\) is at least \(a_\beta^{|B|}\). Average the parity configuration. The source constraint affects its parity law and does not affect these normalized magnitude kernels.

For the stated critical kernel, exhaust \(D\) by finite free graphs, holding \(A\) and \(B\) fixed. CK4–9 gives local total variation for the full integer vector on \(B\), with positive fixed source denominator; eventual source feasibility is part of this passage. The positivity event belongs to that finite-vector sigma-field, so AEV7 passes directly. This does not condition on an infinite full parity field, pass a nonlocal connectivity event through cylinder convergence, or assert uniform TV for a growing edge family or vanishing source denominator.

The constant is the single-current even-count constant. For calibration only, on a finite free forest with vacuum source the parity is all even and equality holds in AEV7. This is not an example of positive critical cubic fee. AB4–5 already uses the same path activation principle with the **two-current** constant \(p=t^2\) under its original two-sourced stopped parity-record law \(Q_w\). That old \(Q_w\)-bound is not itself a bound for the physical fee in AEV5.

## 3. A measurable count of the still missing edges

Put \(B_L=Q_L(x)\cup Q_L(y)\), and, on the data in AEV4, let
\[
 J_k=\operatorname{supp}_+(N_2)
       \cup\operatorname{supp}_+(N_1|_{F_k\cup\{e_k\}}).
\]
This is the known positive-support graph from PJP11; it can have infinite components. Define
\[
 \mathsf d_k=
 \min\{|B|:B\subset E(D_k)\text{ finite and }
    a\text{ or }b\longleftrightarrow B_L\text{ in }J_k\cup B\},
 \qquad \min\varnothing=\infty .
 \tag{AEV8}
\]
Edges already in \(J_k\) need not be counted. Equivalently, among all finite simple paths in \(J_k\cup E(D_k)\) from a root to \(B_L\), minimize the number of edges outside \(J_k\). A queried first zero edge absent from \(N_2\) is neither in \(J_k\) nor in \(D_k\) and cannot be added. The definition therefore does not reopen any known zero or modify the current graph.

For each fixed history, \(\{\mathsf d_k\le m\}\) is a countable union of measurable finite-path conditions in \(\mathcal G_\lambda^{2,q1}\). For finite \(\mathsf d_k\), enumerate finite simple lattice paths in a fixed deterministic order, choose the first path whose cost attains that integer minimum, and let \(B_k^*\) be its edges outside \(J_k\). Then \(B_k^*\) is a measurable, countably valued finite subset of \(E(D_k)\), selected before the unread first current is observed, and \(|B_k^*|=\mathsf d_k\). A length-zero path is allowed. In particular
\[
 \{\mathsf d_k=0\}=\mathsf V_k,\qquad
 a_\beta^\infty:=0 ,
 \tag{AEV9}
\]
where \(\mathsf V\) is P57's visible-contact event. No monotonicity of \(\mathsf d_k\) along the adaptive query record is asserted. In particular a newly observed zero can remove a previously available edge.

Fix \(\lambda,\eta\) and the data in AEV4. Under its independent unread first-current factor \(\alpha_\lambda\), positivity on \(B_k^*\) suffices to produce a genuine full-sample root-to-\(B_L\) path. Apply AEV7 separately on each of the countably many possible values of \(B_k^*\). Thus, almost surely in that data,
\[
 \begin{split}
 E_{\Pi_\lambda^{\rm orig}}
   [\mathbf1_{\{K\cap B_L\ne\varnothing\}}\mid
         \mathcal G_\lambda^{2,q1}]
 &\ge a_\beta^{\mathsf d_k},\\
 E_{\Pi_\lambda^{\rm orig}}
   [\mathbf1_{\mathsf{Bad}_L}\mid\mathcal G_\lambda^{2,q1}]
 &\ge a_\beta^{\mathsf d_k},
 \qquad
 \mathsf{Bad}_L=\{\operatorname{dist}_\infty(\{x,y\},K)\le L+1\}.
 \end{split}
 \tag{AEV10}
\]
At infinite depth the lower bound is zero. At depth zero it is one. The graph \(K\) on the left is recompleted under the same conditional original law, not held fixed while altering counts. The geometric inclusion \(K\cap B_L\ne\varnothing\Rightarrow\mathsf{Bad}_L\) and \(P^{\rm full}(\mathsf{Bad}_L)\le b_R(L)\), where \(b_R(L)=\min\{1,16(2L+3)^3\delta_R\}\), are the adopted PJP12/GN bound.

The random witness need not lie in a deterministic bounded box uniformly over the data. Its countably valued selection is used only after the fixed-history critical kernel has already been constructed. No growing-scale exhaustion limit is exchanged with this selection.

## 4. Discounted depth and its all-index payment

For any predictable \(0\le b\le1\), AEV6, \(\bar d_X,m,b\le1\), and AEV10 give
\[
 \begin{aligned}
 \mathcal X(b\,a_\beta^{\mathsf d})
 &\le E_{P^{\rm full}}\sum_k h_k^+ a_\beta^{\mathsf d_k}\\
 &\le E_{P^{\rm full}}\sum_k h_k^+\,
     E[\mathbf1_{\mathsf{Bad}_L}\mid
           \lambda_k,\text{ actual heavy answer},\mathcal G_{\lambda_k}^{2,q1}]\\
 &=E_{P^{\rm full}}\!\left[
       \left(\sum_kh_k^+\right)\mathbf1_{\mathsf{Bad}_L}\right]
 \le\Lambda b_R(L),\qquad X\in\{C,K,E\}.
 \end{aligned}
 \tag{AEV11}
\]
The middle conditional notation is read by summing over the disjoint histories in \(\mathscr I_+\) and their actual heavy answers at each index, with \(h_k^+\) retained throughout. On each such piece \(h_\lambda\) is fixed and its conditional law is exactly AEV4, so the equality is ordinary conditional integration; it is not an assertion that these different sigma-fields form a global filtration. Nonnegative Tonelli restores all these histories, ordered marks and indices. Nonheavy and excluded indices contribute zero to \(h^+\), not necessarily to the original \(h\). Finally the original \(\mathsf{Bad}_L\) is the same completed-sample event for every index, and \(\sum h^+\le\sum h\le\Lambda\) proves the last inequality. The displayed equality is not extended to a sum of original losses at excluded fee nodes.

For every deterministic integer \(M\ge0\), positivity and \(a_\beta^{\mathsf d}\ge a_\beta^M\mathbf1_{\{\mathsf d\le M\}}\) imply
\[
 \boxed{\mathcal X(b\,\mathbf1_{\{\mathsf d\le M\}})
       \le\min\{J_{0,R},\,a_\beta^{-M}\Lambda b_R(L)\},
       \qquad X\in\{C,K,E\}.}
 \tag{AEV12}
\]
This is a separate bound for each fee, not their sum. It covers all actual query indices without \(ET\), a bound for \(\sum L_kv_k\), or an initial \(L^p\) hypothesis. At \(M=0\) it reproduces PJP13 exactly. For \(M>0\) it additionally pays specified contact that still needs unread edges. Its direct connected-fee bound uses no ordinary-loss term.

AEV11 does not claim that the fee-weighted completion has conditional activation probability at least \(a_\beta^{\mathsf d}\). The lower probability was proved under the original conditional completion and inserted only **after** AEV6 had integrated the possibly unbounded density. Holding a hidden-first-current restriction fixed would invalidate that step.

## 5. One enlarged paid region with the original full complement

Retain the existing pre-entrance window
\[
 \mathsf M_k=\{k\ge J,\ \mathcal A_k^{\rm clk}\le B_{\rm clk}\lambda_R,\
                     k<\sigma_{\eta_0}\},
 \quad
 \sigma_{\eta_0}=\inf\{k<\nu:\chi_k\le\eta_0\},
 \quad
 \lambda_R=\sum_z w_zG_0(0,z).
\]
Here \(J\ge0\) is an integer, \(B_{\rm clk}>0\), \(\eta_0\in[0,1]\), and \(\inf\varnothing=\infty\). The clock and \(\chi\) are the unchanged PLR/NPR/GAS quantities; the entrance-producing answer at \(\sigma_{\eta_0}-1\) is not included in the subsequent low-response tail.

Let \(\mathsf T_2\) be the event that the two distinct query-endpoint components of the remaining first current both meet \(B_L\). Let \(\mathsf T_{\rm gen}\subset\mathsf T_2^c\) be GAS's event that exactly one such component meets \(B_L\), while the other contains a fixed original mark \(a\) or \(b\). Let \(\mathsf T_\Sigma\) be P57's event that the distinct endpoint components of the remaining **actual union** \(n_1+n_2\) both meet \(B_L\). Define
\[
 \begin{gathered}
 \mathsf R_{M,k}
 =\mathsf M_k\cap\{\mathsf d_k>M\}
       \cap\mathsf T_{2,k}^{c}\cap\mathsf T_{{\rm gen},k}^{c}
       \cap\mathsf T_{\Sigma,k}^{c},\\
 \mathcal X_{\rm rem}^{M}=\mathcal X(\mathbf1_{\mathsf R_M}),\qquad
 h_L=\begin{cases}48L^2+4,&L\ge1,\\2,&L=0,\end{cases}\qquad
 q_*=\lambda_R^2/V\le8\delta_R .
 \end{gathered}
 \tag{AEV13}
\]
All these restrictions are evaluated inside the same actual joint completion in AEV4; neither the split events nor their complement are assumed coarse-data measurable. The depth condition already excludes \(\mathsf V\), so no additional visible-contact budget is charged.

Use GAS14's attachment bound for its paid complement of
\(\mathsf M\cap\mathsf T_2^c\cap\mathsf T_{\rm gen}^c\).
The extra parts removed from that remainder are dominated by
\(\{\mathsf d\le M\}\) and \(\mathsf T_\Sigma\). Drop the other nonnegative future restrictions before applying AEV12 and PJP19. This gives
\[
 \begin{gathered}
 \mathfrak B_R(M,J,B_{\rm clk},\eta_0)=
 (J+a_\beta^{-M})\Lambda b_R(L)
 +(2a_\beta^{-1}+t^{-2})\Lambda h_Lq_*
 +2160/B_{\rm clk}^2+c_R\eta_0+\ell_R,\\
 \boxed{\begin{aligned}
 0\le\mathcal C-\mathcal C_{\rm rem}^{M}&\le\mathfrak B_R,\\
 0\le\mathcal E-\mathcal E_{\rm rem}^{M}&\le\mathfrak B_R,\\
 0\le\mathcal K-\mathcal K_{\rm rem}^{M}&\le\mathfrak B_R+t^{-2}\ell_R.
 \end{aligned}}
 \end{gathered}
 \tag{AEV14}
\]
Here \(c_R=3-2\delta_R\) and \(0\le\ell_R\le\delta_R\). For the second line use \(d_E\le d_C\) on the same enlarged paid event. For the third use PJP21's \(\mathcal K(F)\le\mathcal C(F)+t^{-2}\ell_R\) **once on its entire complement** \(F=\mathbf1_{\mathsf R_M^c}\). The connected line of the older GAS14 is not added again. Similarly \(2a_\beta^{-1}\Lambda h_Lq_*\) pays GAS's whole \(\mathsf T_2\cup\mathsf T_{\rm gen}\); a second standalone \(\mathsf T_2\) payment is not added. This order allows overlapping paid sectors without spending the ordinary loss twice.

For example, the remaining connected fee keeps the explicit original form
\[
 \begin{split}
 \mathcal K_{\rm rem}^{M}
 &=\sum_{\lambda\in\mathscr I_+}
 \frac{w_aw_bw_xw_y}{V^2}t^{n_k+1}\zeta_{F_k+e}^{\,2}
 \frac{s_2}{s'}G_0(x,y)L_km_\lambda|\mathfrak d|\,
       c_\lambda f_{\lambda,M},\\
 f_{\lambda,M}
 &=\frac1{\varpi_\lambda}
 \sum_{\epsilon=0}^1p_\epsilon^{(2)}
 \int\mathcal Q_{\lambda,\eta,\epsilon}(d\mathbf j)
 \int P_D^A(dn_1)P_D^{T_\epsilon}(dn_2)\,
      \mathfrak t_\lambda(n_1)
      \mathbf1_{\mathsf R_{M,\lambda}}(\mathbf j,n_1,n_2),
 \qquad 0\le f_{\lambda,M}\le1 .
 \end{split}
 \tag{AEV15}
\]
At zero \(\varpi\) use the earlier zero convention. The corresponding attachment replaces \(c_\lambda\) by \(\omega_\lambda\); the excess keeps its original positive part inside the full integral. The factors \(s_2/s'\), the true second-source mixture, all queried counts and the inverse hit normalizer remain. AEV6 alone cannot simplify this full complement to an unread-first-only average.

## 6. A logarithmically growing activation window

On a **stipulated** positive-deficit collapse family of this fixed model, retain the existing \(\Lambda=\delta_R^{-\theta}\), \(0<\theta<1\), and prescribed \(L=O(\log(1/\delta_R))\). Choose a deterministic
\[
 M_R=\lfloor\kappa\log(1/\delta_R)\rfloor,\qquad
 0<\kappa<\frac{1-\theta}{|\log a_\beta|}.
\]
Then
\[
 a_\beta^{-M_R}\Lambda b_R(L)
 =O\!\left(\delta_R^{\,1-\theta-\kappa|\log a_\beta|}
                       \log^3(1/\delta_R)\right)\longrightarrow0.
 \tag{AEV16}
\]
More generally the direct criterion is \(a_\beta^{-M_R}\Lambda b_R(L)\to0\). The logarithmic statement is a consequence of the already proved fixed-\(R\), finite-\(M\) estimate; it does not require a new uniform current-kernel passage.

With the previously permitted \(J_R=\lfloor\delta_R^{-\rho}\rfloor\), \(0<\rho<1-\theta\), and any deterministic \(B_{\rm clk}\to\infty\), \(\eta_0\to0\), all errors in AEV14 tend to zero. The split error is \(O(\delta_R^{1-\theta}\log^2(1/\delta_R))\); the remaining ordinary loss is \(O(\delta_R)\). Thus for each of the three fees
\[
 \mathcal X-\mathcal X_{\rm rem}^{M_R}\longrightarrow0 .
 \tag{AEV17}
\]
No collapse family, positive fee mass, depth upper bound, or vanishing of \(\mathcal X_{\rm rem}^{M_R}\) is proved.

## 7. Scope, attribution and the next unpaid estimate

**Version history.** The v1 author main and source ledger remain immutable. Its complete first review found one mandatory issue at the AEV11 restoration: dropping \(m\) did not justify dropping the supported fee-node indicator, because an excluded node need not have zero original \(h_k\). Root made the v2 correction above using \(h_k^+\); the main coefficient, original law, depth, constants, and AEV12–17 conclusions are unchanged. The same reviewer is asked to reread this entire corrected version and the source ledger; no v1 PASS or second review vote is claimed.

The finite-energy path idea and near-distance payment are already AB4–5's results under their two-sourced stopped parity-record law. AEV7 repeats the elementary single-current magnitude proof to establish its exact constant and fixed-edge critical passage. The new application is the depth in AEV8 on P57's particular coarse data and its transfer through **actual** answered losses in AEV11–12; AEV13–17 combine it with the already paid sectors. No legal-record surgery, likelihood-ratio comparison, new physical resampling or new independent ancestor vote is involved.

P57 supplies the exact coefficient, projection and visible bound, its actual-union split and one ordinary comparison. GAS supplies the generator-anchored split union and the already established early/late/first-low complement bound. CK supplies only its fixed-source finite-edge critical TV. Their proof assumptions and review histories remain attached. AB's final review retains its original v1 threshold-passage correction and its disclosed pre-freeze thinning feedback; neither role nor history is relabelled here.

The depth restriction is measurable on the coarse field in AEV4. CCL's eligible core/capacity event generally uses a **finer** exterior field containing additional unread first-current data. A bound for \(E[d_X\mid\mathcal G^{2,q1}]\) cannot be extended to that finer field by declaration. In CCL's already proved upper interface, the additional AEV residual indicators may be dropped before the finite-cell conditional-capacity estimate; that leaves the same unpaid occupation \(\Omega_R\). This observation supplies no bound for \(\Omega_R\), its capacity-weighted mean, or an inverse source ratio.

A positive carrier can still use arbitrarily many unread first-current edges, including a witness in a third endpoint-free first component, while remaining before the first low response and in the moderate clock window. The argument proves no positive probability for, or upper bound on, such cases. It also does not identify the attachment densities with \(\chi_k\), pay nonattachment carriers, or supply a natural-\(\lambda_R\) source-cost estimate.

All new connectivity comparisons are made directly on the constructed critical current. The only finite-volume limit used in AEV7 concerns a fixed finite count vector. For each fixed \(R\), countable histories and marks, measurable finite witnesses, nonnegative Tonelli and the existing common mass suffice. Infinite components or unbounded query lengths cause no finite mean assumption. Every empty source, forced bridge, zero denominator and repeated mark follows the existing supported/zero conventions.

The original problem remains OPEN: a fixed power normalization of the actual critical 3D lattice field at all real meshes, a single distributional limit with all real Schwartz mixed moments, non-Gaussianity, scalar OS including clustering, smooth normalized two-point and separated kernels, and full finite-admissible Möbius/SCT covariance have not been established or refuted here. No program, enumeration, simulation or formal proof checker was used for these mathematical steps.
