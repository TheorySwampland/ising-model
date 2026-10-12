# Original Lq selection and whole-pool optimal prediction

Ising 3.3.3. LQP-v1 author candidate, 2026-10-12 UTC. Sole new proof author: `/root/source_response_route`. Parent root supplied the research question and bounded source coordination, with no new formula or proof. This author previously reviewed SSG, PPD, QPF and ACW; those old roles give no independent vote on this manuscript. A new complete noncontributor review is required. The original fixed-power, full-real-scale non-Gaussian conformal-field problem remains **OPEN**.

The result extends the entire original Gaussian-pool optimal-prediction upper bound from a pointwise bounded selection to an actual pre-color density in Lq(P), q>1. It keeps the full integer-current law, both original source priors, the same physical kernel and the same observer. An observable pool gate and a paid Lq tail yield an ungated, unscaled upper bound using only the already proved original second pool moment. Higher genuine pool moments give two sharper bounds, including an ungated alpha-squared estimate when its stricter exponent condition holds. The actual attachment density then supplies quantitative allocation-cost bounds. No positive predictor, bounded cost or simultaneous-collapse family is proved.

## 1. Exact experiment, target and costs

Begin on the original finite connected loopless free zero-field ferromagnetic graph with a common finite J>0 and a nonzero nonnegative source w. Keep an arbitrary finite comparison unit λ>0. Write
\[
 W=\sum_z w_z,\quad M_w=\sum_z w_z\sigma_z,\quad
 V=\langle M_w^2\rangle>0,\quad
 \pi(a,b)=w_aw_bG(a,b)/V,\quad
 \delta=(3V^2-\langle M_w^4\rangle)/(2V^2).
 \tag{LQP1}
\]
P samples both complete independent ordered pairs (a,b),(x,y) with law π, retaining repeated physical marks. Given (a,b), it samples the original two integer currents with sources (a△b,∅), and runs the stipulated nominal NS trajectory to its actual ordinary completion β. The whole pre-color field is D=σ(a,b,x,y,n1,n2,β). E is the original pool determined by β, including the retained root and every queried-zero endpoint. Every positive even count is retained. At a proper prefix the two residual sources are `(a△b)△∂z_F¹` and `∂z_F²`; neither the true second residual nor the ordinary future is removed. No new policy, stop, cap or prior is defined in this section.

Append exactly CFK/SSG's original full-graph physical kernel: independent fair q colors on complete positive-(n1+n2) components; independent augmentation coins 1−exp(−2J) on eligible equal-q edges; then independent fair first-spin signs ε_C on complete augmented components. On C, σ¹=ε_C and σ²=q_Cε_C. Let P̄ denote this probability extension. It is not a fresh terminal or deleted-graph kernel, and the augmentation probability is not the base colored-FK parameter 1−exp(−4J).

Let j≥0 be D-measurable. It may depend on unread original counts and the ordinary future, but not on the later physical coloring, first signs or noise. The real exponent q below is separate from the component colors q_C. For a fixed finite q>1 set
\[
 v=q/(q-1),\qquad A_q=\|j\|_{L^q(P)}<\infty,\quad m=E_Pj,
 \quad X=W_E/\lambda,\quad K_r=\|X\|_{L^r(P)}.
 \tag{LQP2}
\]
All norms are on the same unselected original P. In particular A_q is not a pointwise upper bound on j. Appending a probability kernel leaves these pre-color norms unchanged.

For deterministic finite α≥0 use the unchanged target and channels
\[
 U=M_1M_2/V,\quad M_i=M_w(\sigma^i),\qquad
 Y_z^i=\sqrt{\alpha w_z/\lambda}\,\sigma_z^i+Z_z^i\ (z\in E),
 \qquad O=\sigma(\beta,Y_E^1,Y_E^2).
 \tag{LQP3}
\]
The two sets of Z's are independent standard Gaussians independent of the pre-noise experiment. Under the finite measure F=jP̄ with these same noises, define
\[
 \mathcal E_j(\alpha)=\int\big(E_{F/m}[U\mid O]\big)^2dF\quad(m>0),
 \qquad \mathcal E_j=0\quad(m=0).
 \tag{LQP4}
\]
Only for m>0 is the normalized energy \(e_j=\mathcal E_j/m\) defined. Since m≤A_q and |U|≤W²/V, the fixed-source L2 projections exist without a bounded-density hypothesis. For every O-measurable \(T\in L^2(F)\), conditional projection and Cauchy give \(|\int UT\,dF|^2\le\mathcal E_j\int T^2\,dF\). Thus this energy controls every legal nonlinear pool statistic at its actual L2 normalization; it is not merely the energy of one chosen linear or quadratic trial.

For complete augmented components put a_C=W_C, b_C=W_(C∩E), r_C=a_C²/V, and
\[
 \rho=\sum_Cr_C,\quad d=\sum_Cq_Cr_C,\quad r_*=\sup_Cr_C,
 \quad T_4=\sum_Cr_C^2,\quad
 s=\upsilon+\delta,\quad t=\tfrac32\upsilon+\delta,
 \quad\upsilon=\operatorname{Var}_{\mathcal B}\rho .
 \tag{LQP5}
\]
The base colored-FK probability Bcal has independent original physical replicas. The complete CFK/WPV/P62 identities are
\[
 \overline P_{q,\Omega}=\rho\mathcal B_{q,\Omega},\quad E_{\mathcal B}\rho=1,
 \quad E_{\mathcal B}\rho^k\le k!,\quad |d|\le\rho,
 \quad r_*^2\le T_4\le\rho^2,
 \quad E_{\mathcal B}d^2=s,\quad E_{\mathcal B}T_4=t,
 \quad0\le s\le1,\quad s\le t\le\tfrac32s.
 \tag{LQP6}
\]
Include isolates and zero-weight components. The density ρ is only for the displayed hidden-mark marginal, also with its conditional first signs appended; it is not the density of the complete integer-current space. The target prior sums to one only after a factor has become a function of the unselected output alone. It remains inside every weighted expectation containing j or X until an actual Hölder estimate is applied.

## 2. The original conditional posterior calculations still apply to this j

This section reproduces the needed old P62/P64 kernels, explaining why their steps before the pointwise B estimate hold for integrable unbounded j. Given D, the physical probability kernel is unchanged under F/m on the support j>0. The same statement holds after revealing auxiliary physical fields: j is already fixed there. There is no cancellation of a generally observer-unmeasurable density in a conditional predictor.

The exact old sign decomposition and Minkowski inequality on this one selected measure are
\[
 U=d+Z,\qquad Z=2\sum_{C<D:q_C=q_D}q_C\sqrt{r_Cr_D}\,\epsilon_C\epsilon_D,
 \qquad \|P_OU\|_F\le\|P_Od\|_F+\|P_OZ\|_F.
 \tag{LQP7}
\]
Here P_O denotes conditional projection under F/m when m>0. The finite or absolutely convergent sum uses a fixed measurable component enumeration. The two terms may use different upper enlargements only after this inequality.

First reveal A=D∨σ(q,Ω). The independent fair ε_C signs are observed at their exact combined two-channel precisions τ_C=2αb_C/λ. For a fair binary sign in Gaussian noise, with \(N\sim N(0,1)\), SSG/P62's posterior function satisfies
\[
 Q(u)=E\tanh^2(u+\sqrt u\,N)=E\tanh(u+\sqrt u\,N),
 \qquad 0\le Q(u)\le\min\{1,u\},\quad Q(0)=0.
 \tag{LQP8}
\]
The equality is the binary posterior identity; the u bound follows by subtracting the centered tanh(√u N) and using the Lipschitz constant one. Conditional component means are independent and centered. Distinct unordered pair products are orthogonal, even if they share one component. Thus P62's exact enlarged energy and its two elementary bounds give
\[
 \begin{split}
 \mathcal E_j&\le E_{\overline P}\!\left[j\left(d^2+
 4\sum_{C<D:q_C=q_D}r_Cr_DQ(\tau_C)Q(\tau_D)\right)\right]
 \le E[jd^2]+4\alpha E[jX\rho r_*],\\
 \|P_OZ\|_F^2&\le8\alpha^2 E[jX^2r_*^2].
 \end{split}
 \tag{LQP9}
\]
Indeed S=Σr_CQ(τ_C)≤min(ρ,2αr_*X), the pair sum times four is at most 2S², and min(a²,b²)≤ab gives the first bound. Using Q(τ_C)≤τ_C in both factors instead gives 16α²Σ_(C<D)r_Cr_Db_Cb_D/λ²≤8α²r_*²X². These are nonnegative bounds averaged on the actual selected law.

For d use P64's different enlargement. Let C0 contain the retained marked root a, set q̃_C=q_Cq_a and v_C=ε_Cε_C0, and reveal D,Ω,q̃ and all v_C. Global q reversal leaves every augmentation eligibility and Ω unchanged. The remaining phases A0=ε_C0 and B0=q_aε_C0 are independent fair signs. The independent first-sign law leaves A0 fair after taking ratios, and the q involution leaves q_a fair without altering the revealed field. The D-measurable weight j does not change these four conditional probabilities. With d0=Σq̃_Cr_C,
\[
 \sigma^1_z=A_0v_{C(z)},\quad \sigma^2_z=B_0\widetilde q_{C(z)}v_{C(z)},
 \quad d=A_0B_0d_0,
 \quad S_1=\sqrt{\alpha X}\,A_0+N_1,
 \quad S_2=\sqrt{\alpha X}\,B_0+N_2.
 \tag{LQP10}
\]
The sufficient statistics orient the actual pool coordinates by those known sign patterns and use coefficients √(w_z/W_E); their orthogonal complements are pure noise. Both noises remain independent standard Gaussians. In the supported experiment w_a>0 and a∈E, hence W_E>0. A formal zero-weight pool has zero dose and gives zero phase prediction. The exact conditional squared norm is d0²Q(αX)², so
\[
 \|P_Od\|_F^2\le E[jd^2Q(\alpha X)^2]\le\alpha^2E[jX^2d^2],
 \qquad
 \sqrt{\mathcal E_j}\le\alpha\left[(E[jX^2d^2])^{1/2}
                      +2\sqrt2(E[jX^2r_*^2])^{1/2}\right].
 \tag{LQP11}
\]
This is precisely the old phase kernel before inserting B or a pool gate. It now applies directly to unbounded j because the conditional law and fixed-source L2 integrability have been checked. No limit of differently selected conditional predictors is assumed. In particular E_j(0)=0. Absolute q is not revealed for d, and the two enlarged fields are not merged into a purported legal observer.

## 3. Source-biased moments with explicit constants

For every real u≥2 define
\[
 n_u=\lceil u+1\rceil,\quad A_u^*=2+2^{n_u+1}n_u!,\quad
 \Psi_u(0)=0,\quad
 \Psi_u(s)=\{s[1+\{2\log(A_u^*/s)\}^{u-1}]\}^{1/u}\ (0<s\le1),
 \qquad D_u=\left[1+2\sqrt2(3/2)^{1/u}\right]^2.
 \tag{LQP12}
\]
The symbol A_u^* is a deterministic cutoff constant, distinct from the actual selection norm A_q. This is the old ACW cutoff function. The factorial bound in LQP6 and the binomial series give, for integers n≥0,
\[
 E_{\mathcal B}e^{\rho/2}\le2,\quad
 E_{\mathcal B}[\rho^ne^{\rho/2}]\le2^{n+1}n!,\quad
 E_{\mathcal B}[\rho^{u+1}e^{\rho/2}]\le A_u^* .
 \tag{LQP13}
\]
The last step uses ρ^(u+1)≤1+ρ^n_u; no noninteger factorial formula is needed. For L≥1, on ρ≤L the terms ρ|d|^u and ρr_*^u are bounded by L^(u−1)d² and L^(u−1)T4. On the complement each is at most ρ^(u+1). Choosing L=2log(A_u^*/s)>1 and using t≤3s/2 proves
\[
 \|d\|_{L^u(\overline P)}\le\Psi_u(s),\qquad
 \|r_*\|_{L^u(\overline P)}\le(3/2)^{1/u}\Psi_u(s),
 \qquad
 \|\rho r_*\|_{L^p(\overline P)}
       \le(3/2)^{1/p}\Psi_{2p}(s)^2\quad(p\ge2).
 \tag{LQP14}
\]
For the third bound use the actual marginal to write Ē(ρr_*)^p=E_B[ρ^(p+1)r_*^p]. On ρ≤L this is bounded by L^(2p−1)T4 since p−2≥0; on the complement it is at most ρ^(2p+1). LQP13 with u=2p and the same cutoff proves the last inequality. These calculations retain the extra source-bias ρ. The first two are ACW's existing source cutoff; the mixed factor is its elementary application to the P62 energy integrand.

If s=0, nonnegativity makes d=0 and T4=0 B-almost surely, hence r_*=0, also P̄-almost surely by absolute continuity. The zero convention in all these formulas follows without dividing by s. For each fixed u, Ψ_u(s)→0, and Ψ_u(s)≤2s^(1/u)[log(A_u^*/s)]^(1−1/u). No uniformity as u tends to infinity is asserted.

## 4. Every q>1: actual pool gate, actual tail, and ungated energy

For L>0 let G_L=1_(X≤L), j_L=jG_L, m_L=E j_L and ε_L=E[j1_(X>L)]. Hölder on the actual P̄ with exponents q,v, followed by LQP14 at u=2v, proves from LQP11
\[
 \boxed{\quad
 \mathcal E_{j,L}(\alpha)\le
 \alpha^2 L^2 A_q D_{2v}\Psi_{2v}(s)^2.
 \quad}
 \tag{LQP15}
\]
For example E[j_LX²d²]≤L²A_q||d||_(2v)² and the r_* term has the factor (3/2)^(1/v). Taking the two square roots and then the external square gives exactly D_(2v). This is the complete optimal energy under j_L, not merely a component statistic. It is valid for every finite α≥0, with no selected-mass assumption. Dividing by α² for α>0 is allowed only on this same gated statement; dividing by actual m_L additionally requires m_L>0.

The gate is β-measurable and therefore O-measurable. Consequently its factors cancel in E[jG_L U|O]/E[jG_L|O] on the support. This cancellation uses the measurability of G_L, not of j. If a_j=E_(F/m)[U|O], then, including zero-mass cases,
\[
 0\le\mathcal E_j-\mathcal E_{j,L}
   =\int 1_{\{X>L\}}a_j^2\,dF
   \le E_{\overline P}[j1_{\{X>L\}}U^2].
 \tag{LQP16}
\]
There is no such common-predictor assertion for arbitrary different observer-unmeasurable densities.

P62's unselected physical exponential budget is
\[
 E_{\overline P}e^{|U|/4}\le2.
 \tag{LQP17}
\]
For completeness, under the base replicas set H=(M1²+M2²)/(2V). Then |U|≤H, E_Bρ²≤2, and ordinary nonnegative-source Wick domination and base replica independence give E_B exp(H/2)≤2. The physical-output identity with source density ρ and Cauchy yield Ē exp(|U|/4)≤(E_Bρ²)^(1/2)(E_B exp(|U|/2))^(1/2)≤2. Nothing exponential is assumed about the selected density.

For any nonnegative tail density h≤j with ε=E h, Hölder and LQP17 give
\[
 E[h1_{\{|U|>t\}}]\le\min\{\epsilon,\,2^{1/v}A_qe^{-t/(4v)}\}.
 \tag{LQP18}
\]
For A>0, 0<ε≤A, define the explicit increasing-in-ε allowance
\[
 T_q(A,\epsilon)=16v^2\epsilon\left[\ell^2+2\ell+2\right],\quad
 \ell=\log(2^{1/v}A/\epsilon),\qquad T_q(A,0)=0,
 \quad T_q(0,0)=0.
 \tag{LQP19}
\]
Integrating 2t times LQP18 and splitting at t=4v log(2^(1/v)A_q/ε) proves E[hU²]≤T_q(A_q,ε). The derivative of ε[ell²+2ell+2] is ell²≥0; A-derivatives are also nonnegative on this range. This justifies replacement by an upper bound on the actual tail mass, rather than substituting it in an uncontrolled logarithm. Thus
\[
 \boxed{\quad 0\le\mathcal E_j-\mathcal E_{j,L}
                       \le T_q(A_q,\epsilon_L),\qquad
 \epsilon_L\le A_q\min\{1,(K_r/L)^r\}^{1/v},
 \quad m_L=m-\epsilon_L.\quad}
 \tag{LQP20}
\]
The second inequality uses only an actual finite K_r for r≥1: Hölder followed by Markov, before any selected reweighting. There is no independence assertion concerning X and U. If A_q≤A0 and m≥m0>0, any L≥K_r(2A0/m0)^(v/r) retains m_L≥m0/2. If K_r=0, X=0 P-almost surely and the energy is zero by the conditional phase calculation.

Combining LQP15–20 with K=K2>0 gives the explicit original full-pool upper bound
\[
 \boxed{\quad
 \mathcal E_j(\alpha)\le\inf_{L>0}
 \left\{\alpha^2L^2A_qD_{2v}\Psi_{2v}(s)^2
       +T_q\big(A_q,A_q\min\{1,(K/L)^2\}^{1/v}\big)\right\}.
 \quad}
 \tag{LQP21}
\]
Both terms have been paid on the same original experiment. The infimum is a deterministic choice of an observable proof gate; it does not alter the full selected law whose energy appears on the left.

One completely explicit balance is useful. Write ψ=Ψ_(2v)(s). For 0<ψ≤1, choose L=Kψ^(−v/(v+1)), and set h_ψ=ψ^(2/(v+1)), ell_ψ=(log 2)/v+(2/(v+1))log(1/ψ). LQP21 yields
\[
 \boxed{\quad
 \mathcal E_j(\alpha)\le
 A_qh_\psi\left\{\alpha^2D_{2v}K^2
        +16v^2[\ell_\psi^2+2\ell_\psi+2]\right\}.
 \quad}
 \tag{LQP22}
\]
The s=0 energy is already zero, and LQP21 covers other s without this small-ψ restriction. At fixed q, bounded K, bounded α and bounded A_q, the full energy therefore tends to zero whenever s→0. For the normalized conclusion it suffices that A_q/m stay bounded on the given m>0 family; a positive mass floor together with bounded A_q is one sufficient special case. If costs or α vary, the entire displayed bound, divided by m when appropriate, must tend to zero. An alpha-squared normalization of the full energy retains the tail term divided by α²; LQP22 does not erase it.

For the actual critical full-Gaussian source, the existing GM/SP/PPD law gives K2≤K0=√2/p_D at every real R≥1, with p_D=tanh²β_c. Thus LQP21–22 are all-real-scale theorems on the original critical P for **every fixed finite q>1**, with the actual A_q cost. No higher pool moment or special record family is needed for this conclusion. At q=1 the Hölder/exponential-tail allowance above is not available; no L1 endpoint is asserted.

## 5. Two sharper bounds when the genuine higher pool moment is available

First suppose 1<q≤2 and choose a fixed r>v, so p=(1−1/q−1/r)^(-1)>2. Three-factor Hölder in the first LQP9 inequality and the mixed moment in LQP14 give
\[
 \boxed{\quad
 \mathcal E_j(\alpha)\le A_q\left[
 \Psi_{2v}(s)^2+4\alpha K_r(3/2)^{1/p}\Psi_{2p}(s)^2\right].
 \quad}
 \tag{LQP23}
\]
Indeed E[jd²]≤A_q||d||_(2v)² and E[jXρr_*]≤A_qK_r||ρr_*||_p. These are joint-law Hölder inequalities, not products of separately selected expectations. The result is ungated but its first term has no α². For q>2 one may use the valid q=2 version when its K_r is available, with A2≤A_q; LQP21 already covers all q>1 using K2 alone.

For an ungated alpha-squared bound, fix any finite q>1 and instead require
\[
 r>2v,\qquad p=(1-1/q-2/r)^{-1}>1.
 \tag{LQP24}
\]
Hölder with q,r/2,p in LQP11 gives E[jX²d²]≤A_qK_r²||d||_(2p)² and the analogous r_* estimate. Therefore
\[
 \boxed{\quad
 \mathcal E_j(\alpha)\le
 \alpha^2A_qK_r^2D_{2p}\Psi_{2p}(s)^2 .
 \quad}
 \tag{LQP25}
\]
This holds for every deterministic finite α≥0, and uniformly after division by any positive α² when the displayed density/moment/variance costs are controlled. Its strict r>2v condition is stronger than LQP23's r>v. An Lq norm cannot be turned into a bounded j, nor can a K_r moment for r≤2v be used to claim LQP25. No sharpness or impossibility theorem at the strict boundary is asserted.

## 6. The actual attachment density and the paid original record families

Use precisely ACW/ICT's existing admitted finite-cap attachment construction, on the unchanged P. Keep the nonnegative supported answered losses h_k^+, original k<ν, heavy completion, nonnegative allocation a_k=m_kω_k/varpi_k, restored score 0≤t_k≤1, and pre-color masks 0≤F_k≤1 with F_k²≤f_R(z_k) for a deterministic f_R≥0. The cost statements assume the actual κ_f is finite; finite cap alone is not a claim that this allocation cost has been paid. The inherited supported loss bound, actual density and cost are
\[
 \sum_k h_k^+\le\min\{\xi_R,\Lambda_R\},\qquad
 j_F=\sum_{k<\nu}h_k^+a_kt_kF_k,\qquad
 Y_f=\sum_{k<\nu}h_k^+a_k^2t_kf_R(z_k),\quad
 \kappa_f=E_PY_f<\infty,\quad m_F=E_Pj_F,
 \quad j_F^2\le\min\{\xi_R,\Lambda_R\}Y_f,
 \quad \xi_R=\frac{g(a\triangle b\triangle x\triangle y)}{G_{ab}G_{xy}}.
 \tag{LQP26}
\]
The deterministic cap satisfies 0<Λ_R<∞. Every divided term retains its original supported zero convention. These are the actual heavy-completion and allocation weights, not a new selector, a path-edge cost, or a pointwise domination by a free constant. The full current/future dependence of the masks is allowed only before the physical kernel. For each finite partial sum, Cauchy gives \(j_F^2\le(\sum h_k^+t_k)(\sum h_k^+a_k^2t_kF_k^2)\le(\sum h_k^+)Y_f\); nonnegative limits prove the displayed full density bound. Hölder then yields
\[
 \|j_F\|_{q_\ell}\le\|\xi_R\|_\ell^{1/2}\sqrt{\kappa_f},\quad
 q_\ell=\frac{2\ell}{\ell+1},\quad\ell>1,
 \qquad \|j_F\|_2\le\sqrt{\Lambda_R\kappa_f}.
 \tag{LQP27}
\]
For the first inequality apply Hölder to ξ_R^(q_ell/2)Y_f^(q_ell/2) with exponents ell+1 and (ell+1)/ell; for the second integrate j_F²≤Λ_RY_f. Nothing here removes the original finite-cap construction; the first norm's displayed coefficient may omit Λ_R while κ_f and j_F still depend on that cap.

For clarity the exact GRC/OPRM/ACW scale family used below is, for 0<η<3/2,
\[
 \Xi(R)=\sum_z e^{-|z|^2/(4R^2)}G(0,z),\quad b_j=\log_2\Xi(2^j),\quad
 I_\eta=\{j\ge1:b_j-\eta j>\max_{0\le i<j}(b_i-\eta i)\},\qquad
 E_\eta=\bigcup_{j\in I_\eta}[2^j,2^{j+1}).
 \tag{LQP28}
\]
The notation b_j is separate from both observed component mass b_C and variance s_R. On this exact family the old original-P contracts give
\[
 \sup_{R\in E_\eta}E_P\xi_R^\ell=C_{\eta,\ell}^\xi<\infty
       \quad(1<\ell<3/(3-\eta)),\qquad
 K_{r,R}\le\mathcal K_{\eta,r}<\infty
       \quad(1\le r<p_*(\eta)=2+2\eta/(3-2\eta)).
 \tag{LQP29}
\]
Here K_r is the genuine original pool norm. ACW16 obtains it from the original root moment via p_D W_E≤E[W_T|H_par], T⊂K_a, and conditional Jensen on H_par=σ(β̄,x,y), **before selection**. Thus K_r≤p_D^(-1)(sup E_P(W_Ka/λ_R)^r)^(1/r). No j is inserted in that conditioning, no full integer field is added to it, and no pointwise pool-to-root inequality is asserted. The original marks and external normalization V_R have already been restored in the old root moment theorem.

### 6.1 The existing E_(13/10) family, including q=6/5 and q=2

Set η=13/10, ell=3/2, r=8. The old ceilings are 30/17>3/2 and p_*=17/2>8. Define \(a_0=(C_{13/10,3/2}^{\xi})^{1/3}\) and \(K_8=\mathcal K_{13/10,8}\). On every real R∈E_(13/10), LQP27 gives A_(6/5)≤a0√κ_f and A2≤√(Λ_Rκ_f). The original record family has lower logarithmic density at least 1/51 and upper logarithmic density at least 2/17; these are distinct old quantifiers, not bounded-gap or arbitrary-intersection assertions.

The choices \((q,v,r,p)=(6/5,6,8,24)\) and \((2,2,8,8/3)\) give the following known functions for the unscaled bounds:
\[
 F_0(s,\alpha)=a_0[\Psi_{12}(s)^2+4\alpha K_8(3/2)^{1/24}\Psi_{48}(s)^2],
 \qquad
 F_1(s,\alpha)=\Psi_4(s)^2+4\alpha K_8(3/2)^{3/8}\Psi_{16/3}(s)^2.
 \tag{LQP30}
\]
Applying LQP23 separately to the two actual norms, on the same j_F and P, proves
\[
 \boxed{\quad
 \mathcal E_{j_F,R}(\alpha_R)
   \le\sqrt{\kappa_f(R)}\min\{F_0(s_R,\alpha_R),
                                  \sqrt{\Lambda_R}F_1(s_R,\alpha_R)\}.
 \quad}
 \tag{LQP31}
\]
For any fixed upper bound on α, both deterministic functions tend to zero as s→0. They are respectively O(s^(1/24)log^(47/24)(A_48^*/s)) and O(s^(3/8)log^(13/8)(A_(16/3)^*/s)); the separate diagonal terms in LQP30 remain valid also as α vanishes. The exact whole functions, not just these orders, control varying costs and strengths.

For the cap-paid q=2 norm, r=8>2v=4, so LQP24 has p=4. Consequently the same original ungated energy also satisfies
\[
 \boxed{\quad
 \mathcal E_{j_F,R}(\alpha_R)
 \le\alpha_R^2\sqrt{\Lambda_R\kappa_f(R)}\,F_2(s_R),
 \qquad F_2(s)=K_8^2D_8\Psi_8(s)^2.
 \quad}
 \tag{LQP32}
\]
This new bound retains alpha-squared without changing the observer or gating the pool. By contrast the displayed q=6/5,r=8 payment has r≤2v=12. It does not justify an ungated alpha-squared claim by LQP25. The valid q=6/5 conclusions here are LQP15 with its gate, LQP20 with its actual unscaled tail, LQP21–22, and LQP31.

For m_F>0 set \(e_R=\mathcal E_{j_F,R}/m_F\). When s_R>0 and e_R>0, and with α_R>0 for the third term, the necessary actual cost is
\[
 \boxed{\quad
 \frac{\kappa_f(R)}{m_F(R)^2}\ge e_R^2
 \max\left\{\frac1{F_0(s_R,\alpha_R)^2},
              \frac1{\Lambda_RF_1(s_R,\alpha_R)^2},
              \frac1{\Lambda_R\alpha_R^4F_2(s_R)^2}\right\}.
 \quad}
 \tag{LQP33}
\]
In particular, on a specified unbounded subfamily of this same E_(13/10), bounded α_R, s_R→0 and liminf e_R>0 imply κ_f/m_F²→∞ by the first term. A positive mass floor then also forces κ_f→∞. For a positive floor of the strength-normalized energy e_R/α_R², the third term instead states κ_f/m_F²≥(e_R/α_R²)²/(Λ_RF_2(s_R)²); the actual cap factor stays. No positivity premise is newly proved.

Equivalently LQP31 gives a sufficient normalized decay condition `(√κ_f/m_F)F_0→0`, or its cap-retaining alternative with √Λ_R F_1. LQP32 gives strength-normalized decay when `(√(Λ_Rκ_f)/m_F)F_2→0`. Removing m_F gives the corresponding unnormalized balances. Merely bounding κ_f by a growing susceptibility unit, or assuming pointwise positive energies tending to zero, does not imply these balances or their converse floors.

### 6.2 A distinct paid family allows a q=6/5 ungated alpha-squared bound

One can meet the stronger condition using the same old general moment theorem, on a different explicitly specified record family. Choose η=7/5, ell=3/2 and r=14. Now 3/(3−η)=15/8>3/2 and p_*(η)=16>14. For q=6/5 one has v=6, r=14>12 and p=(1/6−1/7)^(-1)=42. With a1=(C_(7/5,3/2)^ξ)^(1/3), the actual same-law conclusion is
\[
 \boxed{\quad
 \mathcal E_{j_F,R}(\alpha_R)
 \le\alpha_R^2 a_1\mathcal K_{7/5,14}^2D_{84}
                  \sqrt{\kappa_f(R)}\,\Psi_{84}(s_R)^2
 \qquad(R\in E_{7/5}).\quad}
 \tag{LQP34}
\]
The old strict-record theorem gives this family's upper logarithmic density at least 1/16; its positive lower-log-density statement does not cover η=7/5. No intersection with E_(13/10) or a prescribed collapse sequence is asserted. There is no explicit cap factor in LQP34, but its density is still admitted at an actual finite cap, with the resulting κ_f cost. The exact positive strength-normalized floor would require the reciprocal-square cost of its displayed coefficient, with m_F retained. This is a different paid range, not a repair of the failed r=8 substitution.

If m_F=0 or κ_f=0, nonnegative j_F is zero P-almost surely and every unnormalized energy here is zero; no normalized selected law is formed. If s_R=0 all energy upper bounds already give zero. If α_R=0, LQP11 gives zero and no division by strength is made. All exponents in these applications are fixed strictly inside their old admissible intervals.

## 7. Critical passage and precise nonconclusions

The finite identities above use the complete original kernel. For the actual critical nearest-neighbor free state on Z³, first use the already read CFK/SSG/WPV/P62 fixed-mark, finite-support construction: outer free boxes, complete marked current components, every internal integer and zero boundary, and complete augmented components with their first-sign kernel. Then restore the entire summable Gaussian source \(w_R(z)=\exp(-|z|^2/(2R^2))\), its original unit \(\lambda_R=\sum_z w_R(z)G(0,z)\), the full variance \(V_R=\sum_{u,v}w_R(u)w_R(v)G(u,v)\), and both full ordered priors at each fixed real R. The two-prior probability of all marks lying in a finite source set D is (V_D/V_R)². Nonlocal component convergence is not deduced from cylinder convergence alone.

Only on that constructed fixed-R law define the actual β,E,j, finite cap and optional G_L. No threshold continuity of finite-volume gates, no identification of differently defined finite-support selectors, and no infinite-cap process is needed. At fixed R, W_R<∞, V_R>0, X≤W_R/λ_R, |U|≤W_R²/V_R, and A_q<∞. Conditional projections are therefore in L2 even for unbounded j. The old complete ordinary pool is finite almost surely. Countable component sign expansions are absolutely dominated by source-mass powers; finite-coordinate conditional expectations and nonnegative sum limits give the same posterior formulas. The root phase in LQP10 follows on all finite relative-coordinate fields and then their generated field; no extra allocation-graph uniqueness theorem is introduced.

The unselected source-biased moments and physical exponential tail hold after that full-source passage. The present Hölder and gate bounds are applied directly on this law. Genuine padding for K_r is used only in its original unselected parity field. Next choose fixed exponents and vary every real R either in the specified arbitrary family for LQP21–22 with the actual norm cost, or in precisely E_η for the paid higher-moment/cost applications. No endpoint r=p_*(η), varying-q uniformity, cap-limit interchange, growing-hole estimate or source-prior translation is asserted.

The old pointwise bounded-density case remains a valid subcase with A_q≤B, and its historical B,m,α obligations are not overwritten. This paper supplies no extension of P63's selected second-moment lower bound or full-Gaussian positive probe to arbitrary Lq j, and no new full-versus-pool innovation theorem. It also makes no comparison of the true physical kernel to independent ordinary FK coins. A vanishing coefficient was never used to reverse a Rayleigh bound. No lower bound for actual pool response, original attachment mass, colored variance, Binder deficit, or a favorable scale family is supplied.

What is newly paid is the complete nonlinear **upper** interface for actual Lq selection, and its explicit original density/moment/tail/allocation costs. Positive response and affordable cost on one suitable original critical family remain separate unproved conditions. The pure-power full-sequence unique non-Gaussian conformal field, all Schwartz mixed moments, OS/clustering and Möbius/special-conformal covariance remain open.

## 8. Attribution, reading and bounded de-duplication

P62's peer331 root/Lacia owns the complete posterior expansion and source-biased energy proof in §§1–5; peer_audit_b owns its separate no-hit transfer and author checks. P64's peer331 root owns the relative-phase diagonal argument. Peer331 peer_audit_c supplied their complete independent reviews. These are distinct historical actors, not the current parent root and not a new vote here. CFK/CCS supply the original physical construction; SSG supplies binary posteriors; WPV/BFV and their ancestors supply the complete-field factorial and colored-variance identities; GM/SP/PPD supply the genuine pool unit and padding. Their mathematical credit is retained.

ACW, by `/root/main_frontier_audit`, supplies its finite-Lq coefficient cutoff, exact attachment norm/cost theorem and the directly stated OPRM/ICT/GRC/PRT same-family contracts. The author's old complete ACW review is unchanged. The new work is applying the conditional physical kernels directly to unbounded pre-color j, paying the all-predictor Lq/gate/tail bounds and the two genuine higher-pool-moment versions, and deriving LQP30–34's actual costs/ranges. Generic Hölder, conditional projection, Gaussian binary posterior, exponential cutoff and layer-cake arguments are standard. The new contribution is this original-law application, not a new abstract inequality attributed to no source.

The separate P62/P63 intake and then fresh P64/P65 intake froze the author's actual full reading, exact source identities and limited formation-container scope before this written candidate. Informal own Hölder thought during source reading was explicitly disclosed, not presented as blind preparation. The fresh fixed main was a4e9f441259957fb5fcd2d68e7991b6c25b81d58; the fully read P64/P65 main/review/source/adoption/report scope did not contain this Lq optimal-prediction bridge. P65 and its route summaries are de-duplication context, not proof premises. Their embedded MP/RL/AR manuscripts were not adopted through summaries. This is not a repository-wide or literature-wide novelty certification.

All new files are confined to this isolated author directory. Old frozen objects and peer paths remain unchanged. No received helper, mathematical program, simulation, numerical enumeration or formal proof checker was executed. Self-written UV scripts check metadata only. The companion exact source/contribution/execution record and complete review request are part of the eventual author freeze; no independent verdict is pre-entered.
