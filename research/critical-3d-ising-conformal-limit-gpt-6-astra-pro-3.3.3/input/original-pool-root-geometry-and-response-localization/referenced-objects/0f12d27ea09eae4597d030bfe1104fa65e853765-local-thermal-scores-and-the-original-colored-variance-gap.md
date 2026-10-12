# Local thermal scores and the original colored-variance gap

Ising 3.3.3. LTS-v1 author candidate, 2026-10-12 UTC. Sole new-argument author: `/root/main_frontier_audit`. This is a new author exploration after the separate complete GCV review; it is neither a supplemental GCV/WPV review nor an ACW repair. Root supplied the question and a bounded overlap report, not any proof below. No independent review of this manuscript has yet been received. The original problem remains **OPEN**.

The question is whether the difference between the coloring-only field and the complete colored-FK field has a quantitatively usable local description in the actual nearest-neighbor model. The previously read contracts construct the complete critical field but provide no growing-source cluster-exit rate or original thermal-response lower bound. The finite-graph GCV example is not repeated here.

This manuscript gives an exact local score and its conditional coin-noise budget, a variance witness for the complete field and for its gap beyond the coloring field, and a quantitative transfer to the actual unselected physical-spin source density. The nearest-neighbor geometry pays a volume-order noise term. The lower thermal ratio needed for a positive variance or physical-response floor remains an explicit additional hypothesis. None of these statistics is identified with the original selected terminal-pool Gaussian predictor.

## 1. The same base, output density and three fields

First let G be a finite loopless free zero-field Ising graph with finite positive couplings J_e. Write μ for its original one-spin law and η=μ⊗μ for two independent original replicas. Take the same nonzero nonnegative source w, and let
\[
 M_i=\sum_z w_z\sigma_z^i,\quad V=E_\mu M_w^2>0,\quad
 \delta=\frac{3V^2-E_\mu M_w^4}{2V^2},\quad
 \mathcal H_w=\frac{M_1^2+M_2^2}{2V}.
 \tag{LTS1}
\]
The actual base colored-FK extension B is CFK's original construction. Set q_z=σ_z¹σ_z². Conditional on both spins, different edges have independent coins and
\[
 p_e=1-e^{-4J_e},\qquad
 I_e=1_{\{\sigma_u^1=\sigma_v^1,\ \sigma_u^2=\sigma_v^2\}},\qquad
 P_B(\omega_e=1\mid\sigma^1,\sigma^2)=p_eI_e.
 \tag{LTS2}
\]
The FK graph is Ω. On this finite graph, conditional on q alone this is cluster-weight-two FK on its agreement graph at couplings 2J. This finite description will not be used to identify a new critical random-domain Gibbs measure. The base coin p_e is distinct from the current augmentation coin 1−exp(−2J_e). The latter belongs to the actual sourced-current construction whose hidden output is represented by the density below; it is not substituted in LTS2.

Let \(\mathscr G=\sigma(q,\Omega)\), \(\mathscr Q=\sigma(q)\), and \(\mathscr S=\sigma(\sigma^1,\sigma^2)\). Both larger fields contain Q; neither larger field is assumed to contain the other. Complete FK components include all isolates. Write W_D=Σ_(z∈D)w_z. The exact CFK/SSG/BFV/WPV contracts give
\[
 \rho_w=\frac{\sum_DW_D^2}{V}=E_B[\mathcal H_w\mid\mathscr G],\quad
 m_w=E_B[\rho_w\mid\mathscr Q]=E_B[\mathcal H_w\mid\mathscr Q],\quad
 h_w=E_B[\rho_w\mid\mathscr S].
 \tag{LTS3}
\]
Here m_w is the original coloring density, not a selected measure's total mass. The one-spin measure μ is not used as the variance law of a function of q. Set
\[
 v=\operatorname{Var}_B\rho_w,\quad
 a=\operatorname{Var}_Bm_w,\quad
 v_{\rm spin}=\operatorname{Var}_\eta h_w.
 \tag{LTS4}
\]
The same-person sources supply
\[
 E_B\rho_w=1,\quad E_B\rho_w^k\le k!\ (k\ge1),\quad
 E_B\rho_w^2\le2-\delta,\quad
 0\le a\le v_{\rm spin}\le v\le1-\delta\le1.
 \tag{LTS5}
\]
The comparison a≤v_spin follows because Q⊂S and E[h_w|Q]=m_w; the other comparisons follow from conditional Jensen. The factorial estimate is the already proved full-field estimate, not a smaller-field estimate passed to a larger field.

The original sourced-plus-vacuum experiment samples the ordered generating pair with π(a,b)=w_aw_bG(a,b)/V, retains every repeated mark, and uses the unchanged current-color-augmentation-spin kernel. After hiding the generating marks, its complete colored output is ρ_w B and its physical-spin output is h_w η. An independent second pair with the same π integrates to one only for these unselected marginals. No completed density j, mark swap, source deletion, fresh terminal law or selected resampling has been inserted into LTS3–5.

## 2. An exact local score and its thermal meaning

Choose a deterministic real coefficient c_e on a finite set of original edges. Define
\[
 E_c(\sigma)=\sum_e c_e\sigma_u\sigma_v,\quad
 L_c=E_c(\sigma^1)+E_c(\sigma^2),\quad
 g_e=E_\mu\sigma_u\sigma_v,\quad
 \tau_c=\operatorname{Var}_\mu E_c,\quad
 D_c=\frac{\operatorname{Cov}_\mu(M_w^2,E_c)}{V}.
 \tag{LTS6}
\]
All sums over c are finite. The local complete-field statistic is
\[
 T_c=\sum_e c_e\left\{\frac{4\omega_e}{p_e}
                  -2\,1_{\{q_u=q_v\}}\right\}.
 \tag{LTS7}
\]
It depends only on q and Ω at these edges. For s_e=σ_u¹σ_v¹ and t_e=σ_u²σ_v², the four possible sign pairs give
\[
 4I_e-2\,1_{\{q_u=q_v\}}=s_e+t_e,
 \qquad E_B[T_c\mid\mathscr S]=L_c,
 \qquad E_BT_c=2E_\mu E_c.
 \tag{LTS8}
\]
Indeed q_uq_v=s_et_e: both plus signs give 4−2=2, both minus signs give −2, and opposite signs give zero. Thus the coefficient 4 and the original p_e are forced for a function of the single-edge agreement/open states whose conditional mean equals s_e+t_e. This elementary statement does not assert optimality among arbitrary nonlocal statistics.

There is also an exact likelihood interpretation. For t near zero so that every J_e+tc_e remains positive, define only the bounded local perturbation
\[
 \mu_t(d\sigma)=Z_c(t)^{-1}e^{tE_c(\sigma)}\mu(d\sigma),\quad
 Z_c(t)=E_\mu e^{tE_c},\quad p_e(t)=1-e^{-4(J_e+tc_e)}.
 \tag{LTS9}
\]
Let B_t use μ_t⊗μ_t and the same conditional-coin construction, changing p_e only on the finite support of c. No whole-lattice temperature shift or moving critical-window hypothesis is made. Direct multiplication of the two spin tilt factors and the conditional Bernoulli likelihoods gives the following density on the full joint, which happens to be G-measurable:
\[
 \frac{dB_t}{dB}
 =Z_c(t)^{-2}\prod_{e:\,c_e\ne0}
 \exp\{-2tc_e1_{\{q_u=q_v\}}\}
 \left\{\frac{e^{4(J_e+tc_e)}-1}{e^{4J_e}-1}\right\}^{\omega_e}.
 \tag{LTS10}
\]
For a single edge, the spin factor is exp(tc_e(s_e+t_e)). Its coin ratio is (p_e(t)/p_e)^ω times exp(−4tc_e(I_e−ω)). LTS8 cancels I_e, leaving exactly the factor in LTS10. Closed ineligible edges cause no division by a zero Bernoulli probability. All remaining factors are finite and bounded locally for sufficiently small t.

Differentiation at t=0 therefore gives the full-joint and full-colored-field score
\[
 \left.\partial_t\log\frac{dB_t}{dB}\right|_0
 =T_c-2E_\mu E_c.
 \tag{LTS11}
\]
Its physical-spin marginal score is L_c−2E_μE_c, consistently with LTS8. Let u_c=E_B[L_c|Q]=E_B[T_c|Q]. The q marginal score is u_c−2E_μE_c, while the conditional law of Ω given a fixed q has score T_c−u_c. This follows by dividing LTS10 by its Q-conditional mean before differentiating. On one sufficiently small compact t interval the density and its first two derivatives have deterministic uniform bounds, and its conditional mean is bounded away from zero. A uniform Taylor remainder therefore justifies this conditional differentiation on a common full-measure set of q. It holds for the actual conditional law; no new infinite-volume free-Ising identification on a random q domain is assumed.

The original thermal covariance has the literal interpretation
\[
 D_c=\left.\partial_t\log E_{\mu_t}M_w^2\right|_0.
 \tag{LTS12}
\]
The source w stays fixed in this derivative. The statistic ρ_w and its normalization V in the later score pairing are also the original t=0 objects; no derivative of a moving normalized density is taken. B_t and μ_t are used to identify a covariance and a score at the original model. They are not substituted for the original source law or for an original completed selection.

## 3. Exact local coin noise and the complete variance witness

Define the deterministic noise budget
\[
 Q_c=\sum_e c_e^2\frac{1-p_e}{p_e}(1+g_e)^2,
 \qquad N_c=T_c-L_c.
 \tag{LTS13}
\]
Conditional independence in LTS2 gives Var(T_c|S)=Σ_e16c_e²(1−p_e)I_e/p_e. Replica independence gives E I_e=(1+g_e)²/4. Consequently
\[
 E[N_c\mid\mathscr S]=0,\quad E_BN_c^2=4Q_c,\quad
 \operatorname{Var}_BL_c=2\tau_c,\quad
 \operatorname{Var}_BT_c=2\tau_c+4Q_c.
 \tag{LTS14}
\]
In score language, the full colored-field Fisher information is 2τ_c+4Q_c and the physical-spin information is 2τ_c. The exact additional information is the independent conditional coin noise 4Q_c. These are ordinary L² score identities, not newly claimed general information inequalities.

Since T_c is G-measurable and H_w is S-measurable, LTS3 and LTS8 give
\[
 \operatorname{Cov}_B(\rho_w,T_c)
 =\operatorname{Cov}_B(\mathcal H_w,T_c)
 =\operatorname{Cov}_B(\mathcal H_w,L_c)=D_c.
 \tag{LTS15}
\]
For the last equality the two same-replica covariances each have coefficient 1/(2V); both cross-replica covariances vanish. Thus Cauchy yields the exact original-field witness
\[
 \boxed{\quad v\ge\frac{D_c^2}{2\tau_c+4Q_c}.\quad}
 \tag{LTS16}
\]
For nonzero c on a finite positive-coupling graph, Q_c>0: every local spin agreement has positive probability. The same holds in the prescribed critical finite-energy state. If c=0 all responses are zero; all scalar witness quotients below with zero numerator and zero denominator are assigned zero. This convention does not remove the explicit τ_c>0 restriction in LTS23. The argument does not require a sign condition on c or a positive D_c.

The response E_(ρ_wB)T_c−E_BT_c equals D_c by LTS15. This is an actual unselected complete-colored-output response with the original source normalization. It is not an auxiliary hit score or an estimate of a selected Gaussian-pool coefficient.

## 4. The specific gap after conditioning on all q

Because Q is a subfield of both G and S, u_c=E[T_c|Q]=E[L_c|Q]. Orthogonal projection gives
\[
 \begin{split}
 \operatorname{Var}_B(T_c-u_c)&=2\tau_c+4Q_c-\operatorname{Var}_Bu_c,\\
 \operatorname{Cov}_B(\rho_w-m_w,T_c-u_c)
 &=D_c-\operatorname{Cov}_B(m_w,u_c),\qquad
 \operatorname{Var}_Bu_c\le2\tau_c.
 \end{split}
 \tag{LTS17}
\]
The denominator below is at least 4Q_c. Cauchy, now on the actual Q-orthogonal subspace, gives
\[
 \boxed{\quad v-a\ge
 \frac{\{D_c-\operatorname{Cov}_B(m_w,u_c)\}^2}
 {2\tau_c+4Q_c-\operatorname{Var}_Bu_c}.
 \quad}
 \tag{LTS18}
\]
The covariance correction is not dropped. A simpler valid bound for any real c is
\[
 v-a\ge
 \frac{\bigl(|D_c|-\sqrt{2a\tau_c}\bigr)_+^2}
 {2\tau_c+4Q_c}.
 \tag{LTS19}
\]
To see this, bound |Cov(m_w,u_c)| by √(a Var u_c)≤√(2aτ_c), use the reverse triangle inequality, and enlarge the denominator. The local statistic T_c remains local; its centering u_c may depend on all q. These are complete-field conditional scores, not a claim that a local Gaussian observer can reconstruct that centering.

For completeness, on a fixed nonempty finite edge set define K_ef=Cov_μ(σ_e,σ_f), r_e=(1−p_e)(1+g_e)²/p_e, C=2K+4diag(r_e), z_e=Cov_μ(M_w²,σ_e)/V, and U_e=E[T_e|Q]. Then C is positive definite. With K_q=Cov_B U and b_e=Cov_B(m_w,U_e), conditional projection gives K_q≤2K as matrices, hence C−K_q≥4diag(r_e)>0. Maximizing the same deterministic linear witnesses gives
\[
 v\ge z^{\mathsf T}C^{-1}z,\qquad
 v-a\ge(z-b)^{\mathsf T}(C-K_q)^{-1}(z-b).
 \tag{LTS20}
\]
For example, the first follows by substituting c=C^(-1)z into (c·z)²/(c^TCc), with value zero if z=0. The second is identical on the centered subspace. No numerical matrix was calculated. These formulas describe the optimal bound within this specified finite linear witness class, not the optimal arbitrary colored statistic or original pool predictor. Unknown original covariances remain in the matrices.

## 5. Transfer to the actual unselected physical source density

The physical output h_wη is SSG4's original hidden-mark spin law. It is generally different from both η and H_wη. Define its actual finite-energy response
\[
 \Delta_c^{\rm spin}
 =E_{h_w\eta}L_c-E_\eta L_c
 =\operatorname{Cov}_\eta(h_w,L_c).
 \tag{LTS21}
\]
Using T_c=L_c+N_c and E[N_c|S]=0 gives the exact decomposition and bound
\[
 D_c-\Delta_c^{\rm spin}
 =\operatorname{Cov}_B(\rho_w-h_w,N_c),\qquad
 \left|D_c-\Delta_c^{\rm spin}\right|
 \le2\sqrt{Q_c(v-v_{\rm spin})}.
 \tag{LTS22}
\]
The variance v−v_spin is the actual loss under projection onto the full physical-spin field. It is not set to zero. Combining LTS5 and LTS22 with Cauchy in S gives, when τ_c>0,
\[
 \boxed{\quad
 v_{\rm spin}\ge
 \frac{\bigl(|D_c|-2\sqrt{Q_c(1-\delta)}\bigr)_+^2}{2\tau_c}
 \ge\frac{\bigl(|D_c|-2\sqrt{Q_c}\bigr)_+^2}{2\tau_c}.
 \quad}
 \tag{LTS23}
\]
The simpler right-hand expression remains a lower bound. If τ_c=0, E_c is constant μ-almost surely, so D_c=Δ_c^spin=0; no division is used. An actual positive sign for D_c, if separately available, also gives the signed lower response Δ_c^spin≥D_c−2√(Q_c(1−δ)). The theorem does not require such a sign to prove LTS23.

These statements give distributional information about precisely that unselected physical source. Jensen transfers E h_w^k≤k!. Since E|h_w−1|³≤E(h_w+1)³≤16, Cauchy gives
\[
 \|h_w\eta-\eta\|_{\rm TV}\ge\frac{v_{\rm spin}^2}{32},
 \qquad
 \|\rho_wB-B\|_{\rm TV}\ge\frac{v^2}{32}.
 \tag{LTS24}
\]
Here total variation is half the L¹ density difference. Indeed (E|h−1|²)²≤E|h−1|·E|h−1|³. The same proof applies to ρ. This is a standard moment interpolation consequence with the already paid factorial budget; it is not a new channel-comparison theorem.

## 6. What the actual nearest-neighbor geometry pays

Now work at the prescribed critical free zero-field nearest-neighbor state on Z³, with the original unshifted Gaussian source w_R(z)=exp(−|z|²/(2R²)) and its full V_R at each real R≥1. Fix deterministic finite edge coefficients c_R; they must not depend on realized q, currents, hidden marks or selected observations. Lattice symmetry gives constants
\[
 p_*=1-e^{-4\beta_c}\in(0,1),\quad
 g_*=E_{\mu_{\beta_c}}\sigma_0\sigma_{e_1},\quad
 q_*=(1-p_*)(1+g_*)^2/p_*,\quad
 Q_{c_R}=q_*\sum_e c_{R,e}^2.
 \tag{LTS25}
\]
If the edge set lies inside the cube of radius ⌈A R⌉ and |c_(R,e)|≤C for fixed finite A>0 and C≥0, its number of unoriented nearest-neighbor edges is at most three times its number of vertices. Thus
\[
 Q_{c_R}\le3q_*C^2(2\lceil AR\rceil+1)^3=O(R^3).
 \tag{LTS26}
\]
This is a genuine fixed-coupling, bounded-degree spatial input. It is not available with the same constant on a complete graph whose individual couplings tend to zero. It pays only the coin-noise contribution, not the original energy variance τ or thermal covariance D.

The complete-field and gap implications can now be stated without replacing unknown data by exponents. If on a specified unbounded real-R family
\[
 \liminf_R\frac{D_{c_R}^2}{2\tau_{c_R}+4Q_{c_R}}>0,
 \tag{LTS27}
\]
then LTS16 gives a positive full colored-variance floor there. If a_R→0 on the same family, LTS19 puts a positive floor in v_R−a_R: after division by √(2τ+4Q), the subtracted term is at most √a_R. No intersection with another prescribed family is asserted.

A stronger sufficient interface gives physical-source control. Suppose τ_(c_R)>0 and, on one and the same real-R family,
\[
 \liminf_R\frac{|D_{c_R}|}{\sqrt{2\tau_{c_R}}}=d_*>0,
 \qquad Q_{c_R}/\tau_{c_R}\longrightarrow0.
 \tag{LTS28}
\]
Then LTS22–23 give
\[
 \liminf_R v_{{\rm spin},R}\ge d_*^2,\quad
 \frac{|D_{c_R}-\Delta_{c_R}^{\rm spin}|}{\sqrt{2\tau_{c_R}}}\longrightarrow0,
 \quad\liminf_R\|h_{w_R}\eta-\eta\|_{\rm TV}\ge d_*^4/32.
 \tag{LTS29}
\]
The liminf may be stated for any finite lower constant below the displayed liminf if a chosen family has no limit. LTS16 and v≤1 also prevent a valid family satisfying LTS28 from having d_*>1. If a_R→0 as well, the positive physical variance lies beyond the coloring density too, since a_R≤v_spin,R.

For the bounded spatial windows in LTS26, τ_(c_R)/R³→∞ is sufficient for the second condition of LTS28. It is not proved here. A positive thermal ratio, super-volume energy variance, or a growing-source cluster-tail rate is not supplied by the previously read CFK/CCS/SSG/BFV/WPV contracts. Neither positivity of each finite D_c nor a susceptibility bound at β_c implies the normalized derivative condition in LTS27 or LTS28.

## 7. Critical construction and exact limits

The finite identities also hold directly on the already constructed original critical joint. For each fixed real R, w_R is absolutely summable, M_i and H_w are deterministically bounded, V_R>0, and every energy/edge statistic uses finitely many edges with p_e>0. The old complete raw-component and separate base-FK passages justify LTS3 and the hidden-mark marginals with all components and both full Gaussian priors; they are not inferred from cylinder total variation alone.

The new local likelihood calculation requires less: a bounded finite-edge spin tilt and finitely many conditional Bernoulli likelihood factors. It can therefore be proved directly on that critical joint by LTS10. Its density is G-measurable. Dividing by the actual Q-conditional expectation and differentiating bounded local factors yields the conditional score without assuming a new random-domain thermodynamic theorem. No perturbed-source current theorem is needed; the response and density statements are at t=0 in the original experiment.

At fixed R all Cauchy, projection, finite-matrix and fixed-source density moment arguments are legitimate L² statements. The local t derivative fixes R, w_R and c_R first. It is not interchanged with an R limit, an integer cap, a completion stop, or a change of source prior. All real-R conclusions are pointwise applications followed by precisely the displayed same-family hypotheses. Discontinuities of an edge window as R varies are harmless because no continuity is claimed.

This separates qualitative fixed-root nonpercolation, which is among the old construction inputs, from a uniform growing-R tail or thermal-response estimate, which is not established. A finite local perturbation proof is not such a rate theorem.

## 8. Credit, actual observability and the remaining gap

CFK owns the current-to-colored-FK output law, original base conditional coins and complete critical construction. SSG owns the actual physical density h_wη and the distinction from H_wη, as well as the unchanged integer completion and Gaussian observer contracts. CCS/BFV/WPV own the conditional source densities and full-field moment/variance identities used here. The covariance, score projection, Cauchy, finite-dimensional Rayleigh optimization and interpolation methods are standard. The contribution under exploration is their explicit original local-edge score, exact noise budget, conditional-q gap and physical-source transfer with its paid spatial noise term.

T_c and T_c−u_c are complete-colored-field statistics, not functions of only the original terminal Gaussian pool. L_c is a full physical-spin energy statistic. Even a positive physical-density variance or the total-variation bound in LTS24 does not by itself produce a positive coefficient for U=M₁M₂/V from that pool. In particular energy is even under either replica's global sign flip, whereas U changes sign under either flip. There is no permission to identify that even energy response with the required odd-in-each-replica prediction coefficient.

The actual completed j, its retained mass, its correlation with both priors and the original counts/pool, and legal Gaussian observability all remain separate. Multiplying an unselected covariance by j and invoking a marginal density would be invalid. No positive original j mass, selected second moment, native-versus-fresh surplus, lower whole-pool J, or Binder deficit is proved here.

The author has not opened unoffered EIV/OV/MCE/MGC/RG or later candidate bodies. Root's bounded statement that its particular EIV/OV readings lacked the proposed thermal/coin-noise bridge is a scope report only, not a proof contribution or a repository/literature-wide novelty certificate. The actual earlier indirect source contacts, own old reviewer roles, pause for ACW author acceptance, resumption time, and exact current/reused source domains are recorded separately. No mathematical program or received helper was executed. The complete original scaling and conformal-limit problem remains OPEN.
