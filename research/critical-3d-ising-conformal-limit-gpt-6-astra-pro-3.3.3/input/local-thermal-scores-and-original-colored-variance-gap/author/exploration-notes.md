# Actual geometry and the colored variance gap: exploration notes

Actor/new argument author: /root/main_frontier_audit. Started after the immutable GCV review. This is an unfrozen author exploration, not an independent review or a final candidate. Root supplied the question and scope, not the proof below. ACW's independent review was pending at opening and its eventual author response takes priority.

## 1. What the already read contracts actually pay

Current full rereads: WPV393, BFV343, CFK350, CCS289 and FCC301. Their existing full reviews are exact prior same-actor source/review readings, not new votes. The original root AGENTS30 was reread. SSG's already personally complete original physical-kernel scope is retained; no new SSG whole-body reread is claimed in this stage.

CFK proves complete critical components and the actual output law through fixed-source outer-box and complete-component arguments, then restores each fixed summable source. It explicitly does not give a growing-source-scale cluster-exit rate. WPV's original critical geometry supplies the Gaussian convolution and pool-norm bound; it does not give a lower response. BFV identifies an exact original marked attachment budget. FCC/MPC's already paid critical raw-current mass decay does not bound the full physical moment by the vanishing lower certificate.

Thus fixed-root nonpercolation cannot by itself remove or lower-bound the growing-R gap between the coloring-only field and the full colored-FK field. Nor can a bound on full colored variance be changed into a lower bound for the actual IRM-weighted whole-pool coefficient.

## 2. Fixed finite model and the unchanged complete field

Let G be a finite free zero-field ferromagnet with finite positive couplings J_e. Let w be the same nonzero nonnegative source, V=E_mu M_w^2, and eta=mu tensor mu the two original independent spins. Under the exact base colored-FK law B, let q=sigma^1 sigma^2 and omega_e be its actual FK edge indicator. Given both spins, the omega_e are independent, with
\[
 p_e=1-e^{-4J_e},\qquad
 P(\omega_e=1\mid\sigma^1,\sigma^2)
 =p_e I_e,\qquad
 I_e=1_{\{\sigma^1_u=\sigma^1_v,\;\sigma^2_u=\sigma^2_v\}}.
\]
This is CFK's original base edge law. It is not the different current augmentation coin probability 1-e^{-2J_e}.

Write F=sigma(q,Omega), Q=sigma(q),
\[
 H=\frac{(M_w^1)^2+(M_w^2)^2}{2V},\quad
 \rho=E[H\mid F],\quad m=E[H\mid Q],\quad
 \upsilon=\operatorname{Var}_B\rho,\quad a=\operatorname{Var}_\mu m.
\]
The equalities are the checked full-field BFV/WPV two-replica identities, including complete components and isolates. In particular upsilon-a=E Var(rho|q). Here m is the coloring density, not a selected measure's total mass.

## 3. A finite-edge observable with an exact physical conditional mean

Choose deterministic finitely supported real edge coefficients c_e. Define the single-replica local energy and its variance by
\[
 E_c(\sigma)=\sum_e c_e\sigma_u\sigma_v,\quad
 \tau_c=\operatorname{Var}_\mu E_c,\quad
 g_e=E_\mu\sigma_u\sigma_v,\quad
 D_c=\frac{\operatorname{Cov}_\mu(M_w^2,E_c)}{V}.
\]
The new complete-field local statistic is
\[
 T_c=\sum_e c_e\left(\frac{4\omega_e}{p_e}
                         -2\,1_{\{q_u=q_v\}}\right).
 \tag{A1}
\]
It is a function of q and Omega on only the selected finite edge set. It does not expose integer currents or source marks and does not change any law.

If s_e=sigma^1_u sigma^1_v and t_e=sigma^2_u sigma^2_v, then q_u q_v=s_e t_e. A direct check of the four sign pairs gives 4I_e-2 1_{q_u=q_v}=s_e+t_e. Therefore
\[
 E[T_c\mid\sigma^1,\sigma^2]
   =E_c(\sigma^1)+E_c(\sigma^2)=:L_c.
 \tag{A2}
\]
This equality keeps the correct p_e on each original edge; it is not a changed-parameter FK comparison.

## 4. Exact noise budget and whole-colored variance witness

Put
\[
 Q_c=\sum_e c_e^2\frac{1-p_e}{p_e}(1+g_e)^2.
\]
Given both spins, the only randomness of T_c is independent original edge coins. Since E I_e=(1+g_e)^2/4 under two independent replicas,
\[
 E\operatorname{Var}(T_c\mid\sigma^1,\sigma^2)=4Q_c,\qquad
 \operatorname{Var}_B T_c=2\tau_c+4Q_c.
 \tag{A3}
\]
Because T_c is F-measurable while H is spin-measurable, successive conditioning and original replica independence give
\[
 \operatorname{Cov}_B(\rho,T_c)
 =\operatorname{Cov}(H,T_c)
 =\operatorname{Cov}(H,L_c)=D_c.
 \tag{A4}
\]
Indeed the two diagonal replica covariances contribute 2 Cov(M_w^2,E_c)/(2V), and both cross covariances vanish. Cauchy then yields
\[
 \boxed{\quad
 \upsilon\ge\frac{D_c^2}{2\tau_c+4Q_c}.
 \quad}
 \tag{A5}
\]
For nonzero c and finite positive J_e, Q_c>0, so this denominator is positive. For c=0 every displayed response vanishes and the inequality is interpreted as zero. No sign restriction on c is needed for A1-A5. With c>=0, GKS additionally gives D_c>=0.

The exact hidden-mark source-output density is rho B, so A4 also means E_{rho B} T_c-E_B T_c=D_c. This is a response of the actual unselected complete colored output. The independent second target prior integrates to one only in this unselected marginal. The theorem says nothing yet about the response under the actual j or about the Gaussian pool observer.

## 5. The specific gap beyond the overlap field

Let u_c(q)=E[L_c|q]. By A2, E[T_c|q]=u_c(q). Hence
\[
 \begin{split}
 \operatorname{Var}(T_c-u_c)
 &=2\tau_c+4Q_c-\operatorname{Var}u_c,\\
 \operatorname{Cov}(\rho-m,T_c-u_c)
 &=D_c-\operatorname{Cov}(m,u_c),\qquad
 \operatorname{Var}u_c\le2\tau_c.
 \end{split}
 \tag{A6}
\]
The first denominator remains at least 4Q_c. These are orthogonal projection identities; the fields F and the spin field need not be nested beyond their common subfield Q. Consequently
\[
 \upsilon-a\ge
 \frac{(D_c-\operatorname{Cov}(m,u_c))^2}
      {2\tau_c+4Q_c-\operatorname{Var}u_c}.
 \tag{A7}
\]
For c>=0, a simpler sufficient lower bound is
\[
 \boxed{\quad
 \upsilon-a\ge
 \frac{(D_c-\sqrt{2a\tau_c})_+^2}{2\tau_c+4Q_c}.
 \quad}
 \tag{A8}
\]
The correction is an actual covariance on the original q law; it has not been declared zero. T_c is local, but its q-conditional centering u_c may depend on all q. The centered statistic is an analysis device on the complete colored field, not a claim that this centering is available from a local Gaussian pool.

## 6. Original thermal meaning without changing the critical background

For a fixed finite edge set and fixed w, define the bounded local tilt
\[
 \mu_t(d\sigma)=\frac{e^{tE_c(\sigma)}}{E_\mu e^{tE_c}}\mu(d\sigma).
\]
Elementary differentiation at t=0 gives
\[
 D_c=\left.\frac{d}{dt}\log E_{\mu_t}M_w^2\right|_{t=0}.
 \tag{A9}
\]
This is a local energy perturbation used only to identify an original-measure covariance. It is not a global shift of beta_c, an assumption about a near-critical scaling window, or a derivative of a newly reweighted selected experiment. The w profile stays fixed when differentiating.

## 7. Why nearest-neighbor geometry now supplies a real term

In the prescribed homogeneous nearest-neighbor critical free Z3 model, p_e=p_DFK=1-e^{-4 beta_c} is one fixed number strictly between zero and one, and the nearest-neighbor g_e=g_c by the original lattice symmetries. Thus
\[
 Q_c=q_0\sum_e c_e^2,\qquad
 q_0=\frac{1-p_{\rm DFK}}{p_{\rm DFK}}(1+g_c)^2<\infty.
 \tag{A10}
\]
For an edge window contained in a fixed multiple of the spatial R-box and uniformly bounded coefficients, sum c_e^2=O(R^3). This is an actual bounded-degree spatial counting fact with fixed couplings. It must not be replaced by O(R^3) on a changing complete graph.

For each real R>=1, use exactly the original full w_R and V_R, and a deterministic finite edge window c_R. Set
\[
 \Gamma_R=\frac{D_{c_R}^2}{2\tau_{c_R}+4q_0\sum_e c_{R,e}^2}.
 \tag{A11}
\]
A proved liminf Gamma_R>0 on an all-real family would give a positive original full colored variance. If the original coloring-only variance a_R also tends to zero, the same lower floor lies in the missing conditional variance upsilon_R-a_R. No uniform lower bound for Gamma_R is currently proved in these notes. Mere positivity of each finite covariance D_c does not pay it.

The elementary witness method and conditional projection inequalities are standard. The specific local statistic, exact original two-replica coin budget, and the complete-field/overlap correction are the application under exploration; no literature-wide or repository-wide novelty claim has been made.

## 8. Critical and full-source passage actually needed

A1-A4 can be proved directly under the already constructed actual critical base joint: the selected edge set is finite; the physical local independent-coin construction is CFK's actual limiting law; rho=E(H|F) is BFV/WPV's verified critical full-field identity. No growing-hole theorem, conditional free-Ising identification on an infinite random q domain, or passage of an unrestricted connection event by cylinder convergence is added here.

For fixed real R, w_R is summable, so both spin sums and H are bounded by deterministic functions of W_R,V_R. The finite local energy and T_c are bounded. The full-source recovery in CFK therefore passes the products and conditional moment definitions, or they hold directly on the constructed full-source law. The local-tilt derivative is justified by bounded energy and bounded fixed-R spin sum. Only after that fixed-R construction does one vary R through the chosen real family. Edge-window jumps as R changes need no continuity assertion because A5/A8 hold separately at every real R.

## 9. What remains unpaid and what cannot be inferred

The existing CFK/CCS/SSG/BFV/WPV contracts do not presently supply the lower finite-size thermal ratio in A11. A susceptibility lower bound alone does not lower-bound this local derivative at the necessary normalization, and fixed-root nonpercolation is not a scale-rate estimate. The original local energy variance also needs its actual bound or value. Replacing either with an expected critical exponent is not allowed.

T_c uses actual q and FK bonds. It is a local statistic of the full colored output, not a statistic of the unchanged original terminal Gaussian observations. The complete original selection j may correlate with hidden source marks, currents and the pool. A5 is an unselected colored-variance witness; it does not lower-bound J_R, pay E[j W_E r_K/lambda], imply fixed retained mass, or prove a native surplus. WPV only states a necessary variance budget for that legal pool coefficient.

No EIV/OV/MCE/MGC/RG or other unoffered new mathematical body has been opened. Root was asked for a bounded deduplication assessment from its own actual EIV/OV scope; its response, if any, will be recorded as later contact. It will not replace this actor's mathematical source reading or create an independent vote. Original Z3 scaling/conformal problem: OPEN.
