# Critical finite-cell kernels and the physical capacity load

2026-10-11 UTC. Ising 3.3.4. Candidate CCL-v1. Response is the proof and manuscript author; root selected the DPL-to-NPR interface and contributed route/scope requirements, including the post-heavy prefix and the unpaid-load distinction. Neither supplies an independent review here. Native has not received this developing proof. Response's earlier DPL review and NPR direction contribution remain ancestor roles, not new votes. Independent review: pending. The original fixed-power, full-scale non-Gaussian conformal-limit problem is OPEN.

This note proves a fixed finite-cell extension of DPL to the actual critical free-current law and an exact original-P restoration of the NPR attachment carrier. Their combination is a capacity-times-occupation bound. It does not pay that occupation. CK4–9, not CK17 or an IIC conditional law, supplies the new critical-kernel input.

## 1. Fixed finite-cell conditioning in the actual critical free law

Let H be a retained vertex/edge subgraph of the original critical nearest-neighbor model on Z^3, with J=beta_c on retained edges and free zero field. Let A be a fixed finite even source with g_H(A)>0. Write P_H^A for the free current kernel constructed in peer333 CK4–9. In particular, for every fixed finite edge set F,
\[
 P_{H\cap\Lambda_n}^{A}|_F\longrightarrow P_H^A|_F
 \quad\hbox{in total variation}.
 \tag{CCL1}
\]
The source denominator is retained. No estimate uniform as g_H(A) tends to zero or as F grows is being used.

Choose a fixed finite family of vertex-disjoint four-cycles, with edge union C. Condition the first current on every count outside C; a second independent feasible fixed-source current may be conditioned in its entirety. The required first-current boundary at the cell vertices is determined by their finitely many incident outside counts and the source A. For almost every realized exterior it is feasible. On each cell there are exactly two complementary feasible parity patterns, weighted by t to their numbers of odd edges, t=tanh(beta_c). Conditional on the selected parities, every cell edge has the independent count kernel
\[
 K_{J,0}(n)=\frac{1_{\{n\ {\rm even}\}}J^n}{n!\cosh J},
 \qquad
 K_{J,1}(n)=\frac{1_{\{n\ {\rm odd}\}}J^n}{n!\sinh J}.
 \tag{CCL2}
\]
The cell choices are conditionally independent. This is an almost-sure regular conditional law given the full exterior sigma-field, not conditioning on a positive-probability infinite record atom.

Here is the passage from finite boxes. Let K_C denote this block heat bath, with any fixed local definition on infeasible boundary patterns, still fixing all outside counts. It changes only C. For every bounded finite-count cylinder f, K_C f is again a bounded finite-count cylinder: its additional coordinates lie in the finite stars incident to C. In a sufficiently large free box the exact factorial factorization gives E f=E K_C f. CCL1 passes that equality to P_H^A. Applying it to g f, with g any bounded outside cylinder and K_C(g f)=g K_C f, gives
\[
 E[g f]=E[g K_C f].
 \tag{CCL3}
\]
A monotone-class argument first extends g to the complete exterior sigma-field and then f to the complete current product. A countable determining cylinder algebra identifies one conditional version. Feasibility follows from the almost-sure vertex parity constraints, which CK obtains by finite-star convergence. Independent second-current cylinders may be included in g; the product law and a second monotone class give the stated two-colour conditioning. Thus no convergence of complete exterior records in TV, arbitrary infinite-current Gibbs uniqueness, or root-component finiteness is required.

For the actual original P or proper Q at a legal finite NS prefix, the residual currents have their actual fixed sources. This is the existing N/JPA/DPL prefix factorization. It can also be passed to the critical free law by applying CCL1 to the finite queried-count event and a finite residual cylinder; the conditioning denominator is positive at the particular legal prefix. Queried integer magnitudes factor once their parities are fixed. The same finite-cell kernel therefore applies after an actually completed heavy answer and the simultaneous second-colour answer. Cells are selected from that post-answer legal parity prefix, before looking at their unread data, and lie in its unread graph: **none contains the just-queried edge or an earlier queried edge**. Reaching the original stop at this post-prefix does not permit another query; the operation is only a conditional disintegration, not a restart.

All assertions so far fix the source, finite prefix and finite family. They may subsequently be mixed over the original countable four physical marks at each fixed Gaussian width R. No uniform outer-box choice over those marks is necessary, since this mixes already constructed exact conditional laws. Repeated marks are reduced only in parity sources; all four physical labels and weights remain.

## 2. What DPL geometry now gives, and what it still does not give

At such a post-prefix retain DPL's exterior record: all first-colour counts outside C, all second-colour counts everywhere, and the prefix. Let eta_0 be its canonical crossing-zero pattern, if it exists, with each anchor odd. Form Gamma_0 from the fixed full positive support and the reference odd cell edges. With root r=a, let K_0 be its root component. DPL's strong guard requires both anchor endpoints in K_0, both opposite endpoints outside K_0, and connectivity on all K_0 after deleting every selected anchor, even one backed by positive second-colour count. Call the guard A_C. Let B be K_0 together with all reference components incident to opposite cell endpoints.

These are measurable events/sets of the complete exterior record. All conditional statements in this section hold separately under original P and proper Q; their exterior-record distributions are not identified. Components may be infinite. DPL's deterministic proof still applies: deleting finitely many edges from a connected component leaves each resulting piece incident to a deleted edge unless no deletion occurred. Its selected crossing then joins that piece to the protected core. Adding positive even padding cannot spoil connection. Hence, in every cell filling on A_C,
\[
 K_0\subseteq K_a\subseteq B,\qquad
 P(z\in K_a\mid\mathscr R)\ge
 p_\dagger:=1-\frac{\operatorname{sech}\beta_c}{1+t^2}>0
 \quad(z\in B).
 \tag{CCL4}
\]
Here K_a is the root component of the **original full two-current support**, including queried positive edges. This is not the remaining first-current component, an auxiliary (A,C)-test component, or a newly sampled current experiment. The finite number of variable edges is what permits the component argument; no infinite family of cells is claimed.

Let G_* be a fixed symmetric positive semidefinite kernel with nonnegative entries and diagonal one, for example the unchanged full critical covariance. For a finite set D define
\[
 {\rm cap}_{G_*}(D)=
 \left[\min_{\nu\ge0,\ \nu(D)=1,\ {\rm supp}\nu\subset D}\nu G_*\nu\right]^{-1},
 \qquad {\rm cap}_{G_*}(\varnothing)=0.
 \tag{CCL5}
\]
Fix a deterministic finite observation set U. Then B cap U is finite even when B is infinite, so the original DPL equilibrium-charge argument gives
\[
 E[{\rm cap}_{G_*}(K_a\cap U)\mid\mathscr R]
 \ge p_\dagger\,{\rm cap}_{G_*}(B\cap U),
 \tag{CCL6}
\]
and, when the latter capacity is positive,
\[
 P\!\left({\rm cap}_{G_*}(K_a\cap U)\ge
 \frac{p_\dagger}{2}{\rm cap}_{G_*}(B\cap U)
 \ \middle|\ \mathscr R\right)\ge\frac{p_\dagger}{2-p_\dagger}.
 \tag{CCL7}
\]
Both hold on A_C. Choose one minimizing probability charge separately for each of the finitely many possible nonempty subsets of U; this is a measurable choice, and the energy is positive since it is at least the sum of squared charges. The random charge proof therefore needs no infinite equilibrium measure or covariance inverse. DPL owns the constants and thinning argument. Only its fixed finite-cell critical conditional-law extension is new here. Neither CCL6 nor CCL7 supplies a macrocapacity probability for eligible records, a predictable compensator, or a sum over histories.

## 3. Exact restoration of the NPR physical attachment fee

Now use precisely NPR's actual critical full Gaussian source at each fixed real R>=1:
w_R(z)=exp(-|z|^2/(2R^2)), X_R=sum_z w_R(z)sigma_z,
V_R=E X_R^2, lambda_R=E(X_R sigma_0), and c_R=E X_R^4/V_R^2=3-2delta_R.
P^full chooses (a,b) with w_aw_bG_0(a,b)/V_R, independent currents of sources (a triangle b,empty), and an independent target pair (x,y) with the same pair prior. Run the same original nominal NS and the same pre-separation T, retained stop nu, common loss L_k, cap Lambda>1, initial event and source-hit score m_k. No new policy or source law is substituted.

At NPR's supported positive mismatch index k<nu (a nonbridge query with L_k m_k>0 and nonzero determinant) use its notation H=G-F_k, e=uv, D=H-e, E=u triangle v, X=x triangle y, actual pre-sources S,S_2, and
\[
 a_i=g_D(S\triangle iE),\quad b_i=g_D(S\triangle X\triangle iE),\quad
 N=a_0+t a_1,\quad N'=b_0+t b_1,\quad
 \mathfrak d=a_0b_1-a_1b_0.
 \tag{CCL8}
\]
Put h=1_{\{\mathfrak d<0\}}, A=S triangle hE and C_test=S triangle X triangle(1-h)E. The source C_test is the old auxiliary test source, never the actual second source. Let
\[
 \mathsf P=a_hb_{1-h},\quad
 r=\frac{a_{1-h}b_h}{a_hb_{1-h}},\quad
 p_h=\frac{t^h a_h}{N},\quad q_{\rm op}=\frac{t^{1-h}b_{1-h}}{N'}.
 \tag{CCL9}
\]
Thus |\mathfrak d|=mathsf P(1-r), and q_op is the opposite answer's probability in the shifted first-source kernel, a numerical prefix coefficient rather than a sampled replacement second current. Also p_1=t a_1/N and q_1=t b_1/N'. In the independent auxiliary pair P_D^A tensor P_D^{C_test}, let U_aux be the union of the u and v components and let
\[
 \mathcal B^+=\{u\nleftrightarrow v,\ A\cap U_{\rm aux}\ne\varnothing\},
 \quad\varpi=P_D^{A,C_{\rm test}}(\mathcal B^+),\quad
 \mathfrak t(n)=P_D^{C_{\rm test}}(\mathcal B^+\cap T_L\mid n).
\]
Here T_L is NPR's existing first-current path inside U_aux from its post-source to the target-ball union; it is not resampled or replaced. With NPR's M^0=mathsf P P_D^{A,C_test}(u not connected v,A cap U_aux=empty), retain
omega=(1-M^0/|mathfrak d|)_+ and rho_alloc=(1-r)omega/varpi in[0,1].
These are the original functions, including E_{P_D^A}mathfrak t=varpi f with 0<=f<=1. All null branches are set to zero before division; this note does not change their conventions.

JPA4–8 give the actual marked prefix mass
\[
 P[\mathbf u,\omega]=\frac{w_aw_bw_xw_y}{V_R^2}
    G_0(x,y)t^{n_k}\zeta_{F_k}^2\,s\,s_2,
 \quad s=g_H(S),\quad s_2=g_H(S_2),\quad s'=g_H(S\triangle X).
 \tag{CCL10}
\]
One-edge deletion gives s=N/(1+t gamma), s'=N'/(1+t gamma) and
zeta_{F_k+e}=zeta_{F_k}/(1+t gamma), with gamma=g_D(E). Consequently,
\[
 \boxed{\quad
 P[\mathbf u,\omega]\,p_hq_{\rm op}L_km_k
       =\mathcal W_\iota\,\mathsf P ,
 \quad}
 \tag{CCL11}
\]
Explicitly the unchanged coefficient is
\[
 \mathcal W_\iota=
 \frac{w_aw_bw_xw_y}{V_R^2}t^{n_k+1}\zeta_{F_k+e}^{\,2}
 \frac{s_2}{s'}G_0(x,y)L_km_k .
\]
This is exactly NPR3, including s_2/s', four physical source weights and original G_0(x,y). CCL11 is an equality, not dropping or bounding a source quotient.

Conditional on the actual heavy answer, the second parity epsilon retains probability
t^epsilon g_D(S_2 triangle epsilon E)/[(1+t gamma)s_2].
Given both answers, the remaining actual sources are (A,S_2 triangle epsilon E), with all queried magnitudes retained in NPR2's ancillary kernel. Multiplying CCL11 by rho_alloc mathfrak t and then that same full conditional completion yields, for every completed index restriction 0<=F_k<=1,
\[
 \boxed{\quad
 \mathcal C(F)=E_{P^{\rm full}}\sum_{k<\nu}
 1_{\{\eta_{1,k}=h_k\}}L_km_kq_{{\rm op},k}\rho_k
 \mathfrak t_k(n_1|D_k)\,F_k .
 \quad}
 \tag{CCL12}
\]
Only positive mismatch nodes contribute. This is the NPR attachment measure, not the connected measure before its ordinary correction. In particular the true second-source mixture, its s_2/s' normalization and all completed integer information survive. This equality also keeps any nonlinear or future restriction inside its original expectation.

The tempting removal of mathfrak t is not a paid change of law. For example, before any exterior guard, at the pre-answer sigma-field,
\[
 E_P[1_{\{\eta_{1,k}=h_k\}}L_km_kq_{{\rm op},k}\rho_k\mid\mathcal F_k]
 =L_km_k|p_1-q_1|\,\frac{\omega_k}{\varpi_k},
 \qquad |p_1-q_1|=p_hq_{\rm op}(1-r).
 \tag{CCL13}
\]
The divided equality is used only on its positive domain with the established null convention. This is precisely the old inverse-hit carrier. Each realized summand on the left is at most Lambda, but its sum is not thereby a bounded common loss. Neither an occupation bound nor a once-only argument follows from rewriting it in the original P law.

## 4. The capacity-load contract on the exact nonsplit pre-entrance residual

For deterministic integer J>=0, B>0 and 0<=eta<=1, keep NPR8's predictable b_k^pre=1_{k>=J, A_k^clk<=B lambda_R, k<sigma_eta}, with original pre-answer clock and first live low-chi entrance sigma_eta, as well as its actual future first-current event T_{2,k}. The entrance-producing answer remains before sigma_eta. Do not replace this first-entrance restriction by a test of current chi alone.

For each actual post-heavy, two-answer legal prefix choose a finite vertex-disjoint unread cell family as in section 1, using only that prefix. An empty family is allowed. Fix U_R finite and a deterministic threshold kappa_R>0. Write B_k,A_{C,k},mathscr R_k for its DPL data, and put
\[
 \mathscr E_k=A_{C,k}\cap
 \{ {\rm cap}_{G_*}(B_k\cap U_R)\ge\kappa_R\},\qquad
 \Omega_R=\sum_{k<\nu}1_{\{\eta_{1,k}=h_k\}}b_k^{\rm pre}
 L_km_kq_{{\rm op},k}\rho_k1_{\mathscr E_k}.
 \tag{CCL14}
\]
Eligibility is complete-exterior measurable, not predictable. If U_R is empty, its strictly positive threshold makes eligibility empty. Set it to zero on unused or null nodes. The original root K_a in all these terms is the same completed P root component; no family of simultaneously resampled histories is being defined.

On an eligible exterior fibre first use
0<=mathfrak t_k(n_1|D_k)1_{T_{2,k}^c}<=1.
Then apply CCL6 or CCL7, and only then integrate that exterior and the original heavy-answer prefix. This gives the two rigorous bounds
\[
 \boxed{\quad
 \mathcal C(b^{\rm pre}1_{\mathsf T_2^c}1_{\mathscr E})
 \le\frac{E_P[{\rm cap}_{G_*}(K_a\cap U_R)\Omega_R]}
              {p_\dagger\kappa_R},
 \quad}
 \tag{CCL15}
\]
\[
 \boxed{\quad
 \mathcal C(b^{\rm pre}1_{\mathsf T_2^c}1_{\mathscr E})
 \le\frac{2-p_\dagger}{p_\dagger}
 E_P\!\left[\Omega_R1_{\{
 {\rm cap}_{G_*}(K_a\cap U_R)\ge p_\dagger\kappa_R/2\}}\right].
 \quad}
 \tag{CCL16}
\]
Indeed on mathscr E, 1<=E[cap(K_a cap U_R)|mathscr R]/(p_dagger kappa_R), and the analogous threshold probability is at least p_dagger/(2-p_dagger). The prefix coefficient in CCL14 is fixed by that exterior record. These conditional inequalities apply separately at each actual index. Nonnegative Tonelli then sums them on the original completed P space. It does not commute a future event with a compensator or keep a future score fixed during heat-bath resampling. The right sides may be infinite; the left is the original finite fee.

Writing C_bad=C(b^pre 1_{T_2^c}1_{mathscr E^c}), NPR's exact residual is therefore at most C_bad plus either right side. The excess fee follows its pointwise inequality R^omega(F)<=C(F). For the connected fee one may use NPR7, K(F)<=C(F)+t^{-2}ell_R, **once** for the chosen full restriction, or start from NPR10 and retain its already charged ordinary correction. Do not charge that correction again to several eligibility pieces, and do not move the positive part defining the excess past a conditional average.

## 5. Explicit unpaid inputs and limit order

For example, a sufficient actual-law input on a stipulated sequence R_n->infinity is
\[
 \mathcal C_{\rm bad}(R_n)\longrightarrow0,\qquad
 E_P[{\rm cap}_{G_*}(K_a\cap U_{R_n})\Omega_{R_n}]
       =o(\kappa_{R_n}).
 \tag{CCL17}
\]
Alternatively the weighted threshold expectation in CCL16 may tend to zero. These are precise additional conditions, not consequences proved here. They contain both coverage by eligible protected fibres and the original weighted index occupation. The crude inequality Omega_R<=Lambda N_eligible only replaces that occupation by an unweighted count; it gives no mean lifetime, natural-clock payment or macroscopic probability.

Under the fee-biased conditional law, the original heat bath would acquire density f/E[f|mathscr R] with f=mathfrak t 1_{T_2^c}. Even a single cell's toggle probability would become
p E[f|I=1,mathscr R]/[(1-p)E[f|I=0,mathscr R]+p E[f|I=1,mathscr R]]
where the denominator is positive. DPL's original p lower bound supplies no lower bound for that expression without a comparison of these two actual conditional score means. The source-hit function contains a disconnection condition and T_2^c is not a monotone inclusion event; no current-FKG or score-preserving resampling is assumed. CCL15–16 avoid this issue by dropping f before averaging, at the explicit cost Omega_R. This observation is a formula for the required new input, not a finite-graph counterexample to the critical scaling problem.

The order proved is fixed feasible finite source and fixed finite cells, free-box local-current limit, full exterior conditional identity by monotone classes, a fixed finite legal original prefix, and then the original full Gaussian marked mixture at each fixed R. Complete nonlocal components and hit events are handled in the already constructed product law, not by an unjustified passage of a nonlocal event through local TV. U_R and the cell family are finite at each use; no uniform growing-box rate is supplied. The number or position of cells may depend on that finite prefix, not on unread internal fillings. The original query edge is always excluded. The same P laws, all four marks, stop and source normalization remain throughout.

CK4–9 owns the critical free-current construction and fixed-source local TV; DPL owns the finite geometry, protected-core condition and capacity constants; JPA owns the prefix masses; NPR owns the physical fees, residual and ordinary correction. This note adds their fixed finite-cell critical disintegration and exact capacity-load interface. It gives no negative claim about possible future geometric payment, no positive Binder amplitude, no bad-sequence/fixed-H intersection, no fixed pure-power normalization, and no full-mesh or conformal limit. No mathematical program, simulation, enumeration, received helper, local process or repository path/tree/commit/ref change was used. New immutable objects, if created for review, are separate from publication.
