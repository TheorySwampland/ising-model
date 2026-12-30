# B13: exact two-terminal elimination and the generated energy insertion

Unit: Ising 3.3.6. Author: root / Lacia. Date: 2026-10-09 UTC. Complete development freeze; full nonparticipant review pending. All previous mathematical manuscripts remain unchanged.

Eliminating a region with two retained terminals preserves a pair-ferromagnetic spin law and a nonnegative linear conditional source. Its conditional source variance is no longer constant. This manuscript identifies the additional energy insertion, bounds its coefficient by the two effective source weights, and proves a positive quadratic coefficient comparison. The identities hold in the original normalized allocation experiment at every common observation strength. A coefficient comparison at zero field is not asserted to compare the full Gaussian posterior variance.

The starting point is the fully reviewed one-terminal result [AP](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch12-thermal-articulation-reduction.md), [complete review](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/msg/batch12-thermal-articulation-review.md). The new argument below includes the changed retained interaction and the nonconstant variance explicitly. This is a finite-graph theorem, with arbitrary cycles allowed on both sides. It does not eliminate the multiply attached exterior of a finite region of the critical cubic lattice.

## 1. Finite original model and the auxiliary branch

Let the original law be a finite, free, zero-field pair Ising ferromagnet on V, with finite couplings J at least zero. Ignore zero edges. Let H be a nonempty retained vertex set containing the observation set I. Every connected component B of the complement is assumed to have at most two neighboring vertices in H. Keep the original nonnegative, nonzero source

\[
X=\sum_{x\in V}w_x\sigma_x,\qquad C=EX^2>0,
\qquad X_B=\sum_{x\in B}w_x\sigma_x.
\tag{TP1}
\]

For a component with two distinct terminals a,b, its auxiliary free branch graph has vertices B together with a,b, all edges internal to B, and all original edges from B to a or b. **It has no edge internal to H.** In particular an original edge ab remains in the retained graph and is not counted in this auxiliary branch. Denote this auxiliary expectation by E_B, and set

\[
g_B=E_B(\sigma_a\sigma_b),\quad
f_a=E_B(X_B\sigma_a),\quad f_b=E_B(X_B\sigma_b),
\quad c_B=E_BX_B^2,\quad h_B=E_B(X_B^2\sigma_a\sigma_b).
\tag{TP2}
\]

Here 0 at most g_B less than 1: GKS gives nonnegativity and finite full support gives strict inequality at 1. In formulas within a single branch write g for g_B. Define

\[
\begin{aligned}
\eta_{B,a}&=\frac{f_a-gf_b}{1-g^2},&
\eta_{B,b}&=\frac{f_b-gf_a}{1-g^2},\\
u_{B,0}&=\frac{c_B-gh_B}{1-g^2},&
u_{B,1}&=\frac{h_B-gc_B}{1-g^2},\\
\nu_{B,0}&=u_{B,0}-\eta_{B,a}^2-\eta_{B,b}^2,&
\nu_{B,1}&=u_{B,1}-2\eta_{B,a}\eta_{B,b}.
\end{aligned}
\tag{TP3}
\]

For one-terminal components use the AP coefficient eta at the sole terminal and its constant conditional variance nu_0, putting nu_1 equal to zero. Detached components have no eta, nu_0 equal to their source variance, and nu_1 equal to zero. All sums below include these cases as specified.

## 2. Exact retained law and branch moments

Spin flip makes the branch partition function Z_B(s_a,s_b) depend only on s_a s_b. The free marginal of its two terminals is (1+g s_a s_b)/4. Consequently

\[
Z_B(s_a,s_b)=k_B e^{j_Bs_as_b},\qquad
j_B=\operatorname{atanh}(g_B)\ge0,
\qquad k_B>0.
\tag{TP4}
\]

The two independent boundary values are positive, so this statement is exact and has no singular inverse. Integrating all complementary components proves that the retained spin marginal is the free zero-field pair ferromagnet with

\[
J^H_{ab}=J_{ab}+\sum_{B:\,\partial_HB=\{a,b\}}j_B.
\tag{TP5}
\]

Other retained couplings have the same convention with an empty sum. One-terminal and detached components contribute only constants to the retained partition function. Write E_H for this **effective** law, not for the original induced-H law.

Every odd function of two signs is linear in those signs; every even function is a constant plus their product. Conditional on the two terminal spins, the first moment of X_B is odd and its second moment is even. Solving the two elementary moment equations with the fair-terminal marginal gives precisely

\[
\begin{aligned}
E(X_B\mid\sigma_H)&=\eta_{B,a}\sigma_a+\eta_{B,b}\sigma_b,\\
E(X_B^2\mid\sigma_H)&=u_{B,0}+u_{B,1}\sigma_a\sigma_b,\\
\operatorname{Var}(X_B\mid\sigma_H)&=\nu_{B,0}+\nu_{B,1}\sigma_a\sigma_b.
\end{aligned}
\tag{TP6}
\]

The auxiliary branch law gives these conditional functions even when the outside retained graph changes the terminal probabilities. Once the terminals are fixed the outside weight is a constant in the branch configuration.

GKS applied to the two spin products X_B sigma_a and sigma_a sigma_b gives f_b at least gf_a, and the reversed version gives f_a at least gf_b. Expanding the nonnegative source proves eta at least zero. Likewise

\[
u_{B,1}=\frac{\operatorname{Cov}_B(X_B^2,\sigma_a\sigma_b)}{1-g^2}\ge0,
\qquad \nu_{B,0}\ge|\nu_{B,1}|.
\tag{TP7}
\]

The last assertion is the nonnegativity of the conditional variance at each of the two possible terminal products. These uses of GKS retain the full ordered source sum, including repeated source labels.

## 3. A bound on the generated energy coefficient

The coefficient nu_1 is allowed to be signed. The following bound is sufficient for a positive quadratic comparison and does not assume its conjectural nonpositivity:

\[
\boxed{
-2\eta_{B,a}\eta_{B,b}
\le\nu_{B,1}
\le2g_B\min\{\eta_{B,a}^2,\eta_{B,b}^2\}
\le2\eta_{B,a}\eta_{B,b}.}
\tag{TP8}
\]

The first inequality is u_1 at least zero. For the upper bound pin sigma_a to +1 in the auxiliary branch. This leaves an ordinary pair ferromagnet with nonnegative fields at all remaining spins. GHS, summed with the nonnegative two source weights, applies to the third cumulant of X_B,X_B,sigma_b. Under this pinned law sigma_b has mean g, and, by (TP6),

\[
E(X_B\mid\sigma_b)=\eta_{B,a}+\eta_{B,b}\sigma_b,
\quad
E\big[(X_B-E X_B)^2\mid\sigma_b\big]
=\nu_{B,0}+\nu_{B,1}\sigma_b
 +\eta_{B,b}^2(\sigma_b-g)^2.
\tag{TP9}
\]

Taking covariance with sigma_b, using sigma_b squared equal to one, gives

\[
\kappa_3^{a+}(X_B,X_B,\sigma_b)
=(1-g^2)(\nu_{B,1}-2g\eta_{B,b}^2)\le0.
\tag{TP10}
\]

Pinning b instead gives the analogous bound with eta_a squared. Since g at most one and min(eta_a squared,eta_b squared) at most eta_a eta_b, (TP8) follows. This uses GHS only in a nonnegative-field **single-spin** Ising law after a positive pin. It does not use GHS or Ding–Song–Sun in an allocation posterior or under a mixed-sign terminal pin.

The precise GHS input is that every third spin cumulant is nonpositive for a finite pair ferromagnet with all fields nonnegative, including coincident labels. Its explicitly read primary research statement is Dembo–Montanari, [arXiv:0804.4726v3, Section 3, Theorem 3.2 and equation (17)](https://arxiv.org/html/0804.4726v3#S3), credited there to Griffiths–Hurst–Sherman, [J. Math. Phys. 11 (1970), 790–795, DOI 10.1063/1.1665211](https://doi.org/10.1063/1.1665211). The primary statement in Dembo–Montanari is written for a common edge strength. For completeness, the heterogeneous version used here follows without a new correlation theorem: for a small positive b, choose a common edge strength beta with atanh(tanh(beta)^2)=b, and replace each desired edge ij by floor(J_ij/b) internally disjoint length-two paths. Each path has one distinct new zero-field spin and contributes effective coupling b after its exact sum. The marginal coupling floor(J_ij/b)b tends to J_ij. Apply their finite homogeneous GHS theorem with the original nonnegative fields and zero fields at new spins, then pass the original finite-dimensional third moments to the limit. Repeated labels are expressly permitted. A positive pin is obtained by a nonnegative field tending to infinity; equivalently remove the pinned spin and add its nonnegative incident couplings as fields. No tree-like asymptotic result of that paper is used.

## 4. The positive quadratic insertion on the retained graph

Define the effective source and its variance in the exact retained law by

\[
v_a=w_a+\sum_{B:\,a\in\partial_HB}\eta_{B,a}\ge0,
\qquad X_* =\sum_{a\in H}v_a\sigma_a,\qquad C_*=E_HX_*^2.
\tag{TP11}
\]

Conditional on sigma_H, different removed components are independent. Addition of their means and variances gives

\[
\boxed{
E(X\mid\sigma_H)=X_*,\qquad
Q_H(\sigma_H):=E(X^2\mid\sigma_H)
=X_*^2+\sum_B\nu_{B,0}
 +\sum_{B:\,|\partial_HB|=2}\nu_{B,1}\sigma_{a_B}\sigma_{b_B}.}
\tag{TP12}
\]

In particular C equals E_H Q_H, and total variance gives C at least C_*. Let G_H be the retained two-point function, which is the restriction of the original G. For every observed i,

\[
F_i:=E(X\sigma_i)=E_H(X_*\sigma_i),
\qquad G_{ij}=G^H_{ij}\quad(i,j\in H).
\tag{TP13}
\]

For each unordered distinct pair a,b in H put

\[
\Lambda_{ab}=2v_av_b+
 \sum_{B:\,\partial_HB=\{a,b\}}\nu_{B,1}.
\tag{TP14}
\]

The nonnegative source weights imply
sum_B eta_B,a eta_B,b at most v_a v_b for this pair. Hence (TP8) proves

\[
\boxed{
0\le\Lambda_{ab}\le4v_av_b,\qquad
Q_H-C=\sum_{a<b}\Lambda_{ab}
 (\sigma_a\sigma_b-G^H_{ab}).}
\tag{TP15}
\]

Here the last identity includes the whole original source and its original C; all diagonal terms are constant and cancel. The coefficient upper bound is twice the corresponding coefficient 2v_av_b of X_* squared. It is an inequality between coefficients in the displayed centered spin-product expansion, not a pointwise inequality between centered functions or a matrix Loewner assertion.

For any spin set T in H, GKS in the effective pair ferromagnet consequently gives

\[
0\le\operatorname{Cov}_H(Q_H,\sigma_T)
\le2\operatorname{Cov}_H(X_*^2,\sigma_T).
\tag{TP16}
\]

The empty and odd sets give zero on both sides by centering or spin flip. The statement for even T follows by multiplying each nonnegative covariance of sigma_a sigma_b with sigma_T by the coefficient comparison (TP15).

## 5. Allocation projection, common observations and the exact A

Take the same two independent original replicas and q equal to sigma times tau. Write

\[
m=E(X^2/C\mid q),\qquad d=E(XX'/C\mid q).
\tag{TP17}
\]

If C_* is positive, let alpha equal C_*/C in (0,1], and let m_*,d_* be the normalized source functions for the two independent effective-H spins and the source X_* with denominator C_*. The retained q_H has exactly their base allocation law. Set

\[
e_{ab}(q_H)=E_H(\sigma_a\sigma_b\mid q_H)-G^H_{ab},
\quad
\mathcal E(q_H)=\frac1C
\sum_{B:\,|\partial_HB|=2}\nu_{B,1}e_{a_Bb_B}(q_H).
\tag{TP18}
\]

Both e_ab and the new energy insertion have mean zero. Conditioning first on the two retained spin configurations and then on their product gives

\[
\boxed{
E(m\mid q_H)-1=\alpha(m_*-1)+\mathcal E,
\qquad E(d\mid q_H)=\alpha d_*.}
\tag{TP19}
\]

The first line follows by centering (TP12) at its actual retained expectation, and the second by conditional independence of the two removed-replica systems. No independence of the replicas conditional on q_H is assumed.

For any common Markov observation Y of q_H, independent of further original-spin information given q_H, the two base output laws coincide. Applying conditional expectation in (TP19) proves

\[
\boxed{
m_Y-1=\alpha(m_{*,Y}-1)+\mathcal E_Y,\qquad
d_Y=\alpha d_{*,Y}.}
\tag{TP20}
\]

These identities hold at every Gaussian strength and every deterministic field. In detail, for Z_i=u_iq_i, the original and retained denominators E exp(h dot Z) are identical. The centered original numerator is the sum of alpha times the centered effective-source numerator and the numerator of the energy insertion, all divided by this same denominator. Thus no ratio is factored or estimated separately.

Using the source-Hessian and first mixed kernel of GA11, linearity in a centered source gives, pointwise at every field and hence at all finite observation times,

\[
\boxed{
b_t^m=\alpha b_t^{m_*}+b_t^{\mathcal E},\qquad
H_t^m=\alpha H_t^{m_*}+H_t^{\mathcal E}.}
\tag{TP21}
\]

The observed covariance of Z and its base law are the same in the two experiments. Set s_i equal to F_i squared divided by C, and define the corresponding starred quantities with C_*. Equation (TP13) proves the exact unchanged constraint and signal scaling

\[
\boxed{
M=D_u(G_I\circ G_I)D_u=M_*,\qquad
s_i=\alpha s_{*,i},\qquad
A:=\sum_i u_i^2s_i^2=\alpha^2 A_*.}
\tag{TP22}
\]

There is no new choice of observation strengths. Unlike AP, the even variance and source-Hessian square need not scale solely by alpha squared: they retain the energy insertion in (TP20) and (TP21).

For example define delta_Y as E d_Y squared minus Var m_Y, and use the same definition for the starred observed experiment. Exact expansion gives

\[
\delta_Y=\alpha^2\delta_{*,Y}
-2\alpha\operatorname{Cov}(m_{*,Y},\mathcal E_Y)
-E\mathcal E_Y^2.
\tag{TP23}
\]

This identity alone does not lower bound delta_Y by alpha squared delta_*,Y. For the actual Gaussian channel delta at least delta_Y remains the already proved original physical-source fact, not a new comparison of the two source deficits.

If C_* equals zero, finite full support forces all v_a to be zero. Nonnegative eta and (TP8) then force every nu_1 to be zero as well. Directly before any division by C_*, (TP12) is constant, and all retained or observed even means are one, odd means are zero, A is zero, and b^m,H^m vanish. This includes a source in detached components.

## 6. Coefficient comparison and its precise stopping point

For a spin set T in H let q_T be its allocation character and let G_T=E_H sigma_T. Replica independence and (TP16) imply

\[
\begin{aligned}
E[(E(m\mid q_H)-1)q_T]
 &=\frac{G_T}{C}\operatorname{Cov}_H(Q_H,\sigma_T),\\
\boxed{\quad
0\le E[(m-1)q_T]
 &\le2\alpha E_H[(m_*-1)q_T].\quad}
\end{aligned}
\tag{TP24}
\]

G_T is nonnegative by GKS. Repeated observation labels are reduced by q_i squared equal to one; all cases are thus included. In particular at zero Gaussian time each entry H^m_ij(0) is nonnegative and at most 2 alpha H^{m_*}_ij(0), giving

\[
\|H^m(0)\|_{\rm HS}^2\le4\alpha^2\|H^{m_*}(0)\|_{\rm HS}^2.
\tag{TP25}
\]

This relative transfer is compatible with the separately known universal initial bound GA18; it is not an improved universal numerical constant over that result. The substantive new information is the exact energy term and the coefficient comparison for every T, with no source mass or number-of-branches factor.

The actual posterior even variance involves the centered numerator squared divided by the common output density. Nonnegative moment coefficients in (TP24) do not by themselves order that reciprocal-density quadratic functional. Therefore no all-time Var(m_Y) at most 4 alpha squared Var(m_*,Y), no all-time squared-Hessian comparison, and no full critical A-budget is claimed from (TP24). An additional physical estimate for the energy insertion, or a theorem specifically respecting that reciprocal functional, is needed.

## 7. A minimal physical cancellation and the stronger open sign

Consider the original three-spin path a-z-b, with t_1=tanh J_az and t_2=tanh J_zb strictly between zero and one. Retain H={a,b} and source X=sigma_z only. Its exact source square is one, so m and every observed m_Y are identically one. On the effective edge, g=t_1t_2 and

\[
\eta_a=\frac{t_1(1-t_2^2)}{1-t_1^2t_2^2}>0,
\qquad
\eta_b=\frac{t_2(1-t_1^2)}{1-t_1^2t_2^2}>0,
\quad u_1=0,\quad \nu_1=-2\eta_a\eta_b.
\tag{TP26}
\]

For the two-spin retained allocation,

\[
E_H(\sigma_a\sigma_b\mid q_H)
=\mathbf1_{\{q_aq_b=1\}}\tanh(2\operatorname{atanh}g).
\tag{TP27}
\]

Indeed the two-copy edge energy at fixed q is J^H sigma_a sigma_b times (1+q_aq_b). Both allocation products have positive probability. Thus the effective even source m_* is not constant, whereas the original even source is exactly constant. Equations (TP19) and (TP26) give exact cancellation of its centered term. This finite example rules out extending AP's **affine identity without an energy insertion** to arbitrary two-terminal attachments. It does not refute a uniform upper budget for the original even response; here that response is zero.

The stronger candidate nu_1 at most zero is equivalent to the conditional variance at terminal signs ++ being at most the one at +-. It is not used anywhere above. Writing C_lin=eta_a squared plus eta_b squared plus 2g eta_a eta_b and U_4= h_B-c_B g-2f_a f_b, direct substitution gives

\[
\nu_1=\frac{U_4(X_B,X_B,\sigma_a,\sigma_b)+2g C_{\rm lin}}{1-g^2}.
\tag{TP28}
\]

The ordinary zero-field four-point sign U_4 at most zero is insufficient to conclude this candidate. GHS after each positive pin gives exactly the upper bounds (TP8); it does not set their positive right side to zero. Ding–Song–Sun Corollary 1.3 compares a field covariance to its zero-field value, not these two nonzero boundary conditions.

One new targeted discovery program [batch13-two-terminal-probe.py](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/check/batch13-two-terminal-probe.py), [saved result](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/check/batch13-two-terminal-probe.json), checked 1000 deterministically generated finite graphs with two through six interior spins, nonnegative integer source weights, and rational tanh edge parameters. Floating discovery found no strict violation of the stronger candidate; the largest floating difference was 5.69 times 10 to the minus 14. Its exact-rational witness branch was never entered. This is **not a proof or a sign certificate** and no additional scan was run. The candidate remains unproved in this manuscript, with a reproducible record if new evidence later makes it useful.

## 8. Scope, source reading and remaining bridge

The new finite theorem allows arbitrary retained graph, arbitrary cycles inside a removed component, any number of components and repeated terminal pairs, finite heterogeneous nonnegative couplings, every original nonnegative source, and every common observation on the retained allocation. It keeps all original retained interactions before adding the exact effective ones, the original source variance C, and the original observation operator. There is no finite-volume approximation error in TP1–TP28.

No infinite-volume extension or uniform source truncation rate is newly asserted. Such an extension would require preserving the two-terminal hypothesis and controlling the corresponding limits. A complementary component meeting three or more retained vertices generally produces higher spin interactions and higher odd source terms; the two-sign basis proof no longer applies. The full critical cubic exterior is outside the hypothesis.

In field-theory terms, the linear order-parameter insertion closes under this two-terminal integration, while its quadratic insertion mixes with a centered energy operator. The normalized even-response problem must retain that operator mixing. The bound on its coefficient and the positive quadratic cone are a controlled starting point for such a comparison, not a construction of a continuum energy field or an RG contraction.

Root read AP1–AP17, its complete independent review, and the full GA1–GA29 manuscript for definitions and scopes. The primary GHS input was checked in the finite-model setup and complete Theorem 3.2 of Dembo–Montanari v3, with the heterogeneous reduction supplied above. Only that classical theorem is imported; their tree-limit theorems are not adopted. The GHS original publisher PDF could not be fetched, so no full read of its proof is claimed. The Ding–Song–Sun v3 introduction, Theorem 1.1, Corollary 1.3, remarks and the short corollary proof were inspected for the boundary-comparison scope; no new theorem from it is a premise of TP1–TP28. Peer334's latest two-port work concerns source-switched current kernels; its batch report was read for routing and not used as a mathematical premise here.

The author developed the conditional algebra and energy bounds without mathematical formation input from the other B13 contributors. Full nonparticipant review of this frozen manuscript is pending. Until that review completes these results are not adopted as proved batch premises. The exact critical deficit lower bound, the uniform original positive-time A budget, a fixed pure power and normalization, a full-mesh law and all moments, and full OS and Möbius/SCT covariance remain unresolved.
