# Actual field disintegration and a remaining vacuum-cycle cost

Working checkpoint by /root/positive_response_recovery, unit Ising 3.3.3. Written after the opening file and the further CFK/LH/IRM source rereads. Not independently reviewed. No positive original J floor has been proved. This file preserves the argument before any comparison with later peer posterior/rank work.

## 1. Finite graph and the exact physical kernel

Let G be a finite graph, all J_e positive, and A a feasible even vertex set. Draw the actual independent integer currents with boundaries (A, empty). Write N=n_1+n_2, omega=supp N, and k(omega) for its component count including isolated vertices. Give every complete omega component an independent fair q color. On q-agreement edges append the usual independent coins of probability 1-exp(-2J_e), obtaining Omega containing omega. Give the complete Omega components independent fair epsilon signs and set sigma^1=epsilon and sigma^2=q epsilon. This is the unchanged CCS/CFK physical construction.

CCS/CFK own the current-color/source augmentation and its attribution to HJK. The following is a direct disintegration of that construction, not a claim to a new general coupling. Let B be its vacuum physical field law, equivalently the CFK law obtained from the two physical spin replicas. Put g_G(A)=Z_A(J)/Z_0(J).

For fixed N with boundary A, the labeled-copy allocation count is
\[
 2^{|N|-|V|+k(\omega)}.
\]
The q-color factor cancels k(omega). After summing allocations, the joint (N,q,Omega) weight is proportional to
\[
 \frac{2^{-|V|}}{Z_A(J)Z_0(J)}\,w_{2J}(N)
 \prod_{e\in H(q)\setminus\Omega}e^{-2J_e}
 \prod_{\substack{e\in\Omega\\N_e=0}}(1-e^{-2J_e}).
\tag{AP1}
\]
Its support is boundary N=A and supp N contained in Omega contained in H(q). An open edge has the same total weight sinh(2J_e) in each total-current parity class: for even parity the zero contribution is 1-exp(-2J_e), and the positive even contribution is cosh(2J_e)-1. Thus their sum is sinh(2J_e). This zero term must not be replaced by an ordinary even Poisson weight.

Let F_A(Omega) mean that every Omega component meets A evenly, and b_1(L)=|E(L)|-|V|+k(L). The feasible parity classes on Omega form an affine space of cardinality 2^{b_1(Omega)}. Comparison of AP1 for A and empty therefore gives the exact finite source output
\[
 dB_A=\frac{1_{F_A(\Omega)}}{g_G(A)}\,dB .
\tag{AP2}
\]
The epsilon kernel is unchanged, so AP2 holds on the full physical field as well as on (q,Omega). No q independence conditional on Omega is asserted.

## 2. Actual full-integer posterior, retaining the second vacuum

Given a supported full physical output (q,Omega,epsilon), the conditional actual currents can be generated as follows.

1. Draw eta uniformly from the affine parity flows on Omega with boundary A.
2. Conditional on eta, draw the edge integers N_e independently. If eta_e=1, the law on odd n is (2J_e)^n/[n! sinh(2J_e)]. If eta_e=0, its zero mass is (1-exp(-2J_e))/sinh(2J_e)=1-t_e, where t_e=tanh J_e; its mass at positive even n is (2J_e)^n/[n! sinh(2J_e)]. Off Omega put N_e=0. Thus omega consists of the eta-odd edges together with independent Bernoulli(t_e) additions on eta-even open edges.
3. Draw alpha uniformly from the even parity-flow space of the actual omega. For each edge with N_e>0, independently draw n_{2,e} from Binomial(N_e,1/2) conditioned to have parity alpha_e. Put n_{1,e}=N_e-n_{2,e}; off omega both are zero.

The third step follows because, for every admissible edge-parity alpha, there are exactly 2^{|N|-|omega|} labeled-copy subsets with that parity, and because alpha is constrained to have empty boundary. Their union has the full count 2^{|N|-|V|+k(omega)}. Thus the construction retains the genuine integer counts and the genuine second vacuum current. It does not replace alpha by independent edge coins. Neither q nor epsilon affects this posterior once the supported Omega is fixed.

The only source dependence in this posterior enters through the first affine flow eta, but it then changes omega and hence the actual law of the second flow alpha. It is therefore false to infer a common two-answer kernel merely from a common projection of eta.

## 3. Original four marks and exact source prices

Keep the actual ordered marks (a,b,x,y), including repetitions, and set V=E M_w^2. Under the original probability P, the two ordered priors are pi(a,b) pi(x,y), with pi(u,v)=w_u w_v G_G(u,v)/V; its current boundaries are (a triangle b, empty). Under the proper finite measure Nproper, the mark weight is w_a w_b w_x w_y g_G(a triangle b triangle x triangle y)/V^2 and the current boundaries are (a triangle b triangle x triangle y, empty). Applying AP2 cancels exactly the stated source correlations:
\[
\begin{aligned}
 dP_{\rm field}
 &=\frac{w_aw_bw_xw_y}{V^2}G_G(x,y)
      1_{\{a\leftrightarrow b\text{ in }\Omega\}}\,dB,\\
 dN_{{\rm proper,field}}
 &=\frac{w_aw_bw_xw_y}{V^2}
      1_{F_{a\triangle b\triangle x\triangle y}(\Omega)}\,dB .
\end{aligned}
\tag{AP3}
\]
These are static initial full-current measures with appended physical kernels. They do not continue the proper likelihood or its observed record after T.

For every actual Omega component C put r_C=W_C^2/V, rho=sum_C r_C, T4=sum_C r_C^2 and d=sum_C q_C r_C. The unmarked proper field density is
\[
 \rho_4=3\rho^2-2T4 .
\tag{AP4}
\]
Indeed, summing all four ordered labels subject to componentwise even multiplicity is exactly the conditional fourth epsilon moment. On the original field support a connected to b, four-source feasibility is equivalent to x connected to y. Consequently the absolutely continuous marked part of Nproper relative to P_field has density
\[
 \frac{1_{\{x\leftrightarrow y\text{ in }\Omega\}}}{G_G(x,y)}.
\tag{AP5}
\]
The unmarked densities of this part and the singular part are respectively rho^2 and 2(rho^2-T4). Under the old physical identities E_B rho=1, v=Var_B rho, E_B T4=3v/2+delta, their finite masses are 1+v and 2-v-2delta, summing to 3-2delta. The separate proper mass with q_a unequal to q_b is E_B(rho^2-d^2)=1, using the old identity E_B d^2=v+delta. These identities concern the marked physical field, not a selected completed original transcript.

## 4. The exact finite query factor left by the vacuum current

Fix Omega and a deterministic queried edge set F. For an actual two-parity answer (u_F,v_F), the total parity restriction is eta_F=u_F triangle v_F. Given eta and its random support omega from step 2, let p_F be the restriction map from even flows on omega to F. Then
\[
 {\mathbb P}(\alpha_F=v_F\mid\omega)
 =1_{\{v_F\in\operatorname{im}p_F\}}\,
   2^{-[b_1(\omega)-b_1(\omega\setminus F)]}.
\tag{AP6}
\]
The exponent is the exact rank of p_F. Thus the two-answer probability conditional on Omega is the uniform sum over all A-source eta with the required eta_F, of the expectation of AP6 under the actual step-2 support law. This leaves a source-dependent rank and feasibility factor even where the first affine projections coincide.

For comparison only, if one observes just eta_F, the two affine source laws for A and A triangle x triangle y have the same projection whenever x and y are connected in Omega minus F: translation by a surviving x-y path is a measure-preserving bijection with zero restriction on F. This restricted assertion does not apply to the actual ordinary policy, which observes both current parities.

## 5. Hand plaquette calibration of the missing factor

Let Omega be the complete four-edge cycle, take common t=tanh J in (0,1), and condition on this supported physical Omega. For the vacuum A=empty, eta is either empty or the whole cycle, each with probability one half. Hence the chance that omega is the whole cycle is (1+t^4)/2. For A equal to two adjacent vertices, eta is either their one-edge path or the complementary three-edge path, each with probability one half, giving full-support probability (t+t^3)/2.

For every edge e of the cycle, alpha_e can be one only on full support, and then its chance is one half. Therefore
\[
 \begin{aligned}
 {\mathbb P}_{A=\varnothing}(\alpha_e=1\mid\Omega)&=(1+t^4)/4,\\
 {\mathbb P}_{A=\partial e_0}(\alpha_e=1\mid\Omega)&=(t+t^3)/4,
 \end{aligned}
 \qquad
 \text{difference}=\frac{(1-t)(1-t^3)}4>0 .
\tag{AP7}
\]
Both total-parity eta_e laws are fair and deleting a single edge from Omega does not disconnect any target pair. The actual second-current parity laws nevertheless differ. The graph is a nearest-neighbor plaquette and this calculation holds at any positive finite coupling, including the prescribed critical coupling when used as a finite conditional calibration. The labels x=a,y=b can realize the source change from adjacent a,b to the proper vacuum while retaining a distinct original pair. Such repeated target labels are retained by the original whole prior; this is not a counterexample on the separated late selector or a claim about an asymptotic J bound.

This calibration rules out only the proposed factor-free passage from the total affine flow to the actual two-answer process. AP6 specifies a concrete remaining quantity that might be estimable. No estimate paying its accumulated actual-j cost, no positive query-restoration gain, and no original J floor has yet been obtained.

## 6. Scope to check before formal adoption

AP1–AP7 were derived by finite exact counting and hand probability calculations, with no mathematical code. The finite general-source coupling is reconstructed from the known CCS/CFK mechanism. The source-posterior split and the explicit actual-vacuum query factor are the present interface calculation; no repository-wide novelty claim is made.

A critical extension must separately justify the actual full-current and complete-physical-cluster limits for the fixed four-source law, then the original full Gaussian mark sums. CFK already proves the base B complete-cluster convergence and nonpercolation, and its local-current generating-function argument can be checked for each fixed feasible even A; those statements are prospective proof inputs, not an automatic extension of its displayed pair-source theorem. A prospective fixed-source density bound is 1/g_G(A), not a uniform source inverse. Summing the actual proper mark law first instead gives rho_4, whose second moment is at most the physical normalized eighth moment by conditional Jensen. Its use must retain the actual fourth-moment mass and the proper stop.

This checkpoint has not been sent to the actor reviewing WMJ. Parent has received only a high-level route report. Frozen QRC and WMJ remain unchanged.
