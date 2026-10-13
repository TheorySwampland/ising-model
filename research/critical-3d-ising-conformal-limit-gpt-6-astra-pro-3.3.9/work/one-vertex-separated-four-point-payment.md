# One-vertex separated four-point contraction and actual tensor payment

Ising 3.3.9. Mathematical author: /root (Lacia). 2026-10-13 UTC.
Author candidate; no complete reviewer designated during formation and no forming formula sent to a prospective reviewer. Original three-dimensional conformal-limit target remains OPEN.

## 1. Finite statement

Let H be a finite free pair Ising ferromagnet with finite J_e>=0.
Write G_xy=<sigma_x sigma_y>_0 and kappa_h for cumulants in its real field h.
For four distinct physical vertices z_1,z_2,z_3,z_4, suppose some vertex v has the following property: after v is removed, the marked vertices other than v lie in pairwise different connected components of the positive-edge graph.
The separating v need not be one of the marked vertices. Zero couplings are omitted only for determining these deterministic graph components; the spin model is unchanged.
Then, for every real field h on the entire original graph,
\[
 |\kappa_h(\sigma_{z_1},\sigma_{z_2},\sigma_{z_3},\sigma_{z_4})|
 \le-\kappa_0(\sigma_{z_1},\sigma_{z_2},\sigma_{z_3},\sigma_{z_4})
 =2\prod_{\ell:z_\ell\ne v}G_{z_\ell v}.                 \tag{OSQ1}
\]
At most one factor is omitted. If a marked component is disconnected from v, its factor is zero and the cumulant vanishes. No division by that factor is made.

The proof uses conditional independence across one actual graph separator and the published Ding–Song–Sun boundary-influence inequality.
It does not extend the two-point comparison to arbitrary four-point functions.
In particular a path with two marked vertices on each side of an internal edge generally has no separator satisfying this hypothesis.

For the original full nonnegative source and observation experiment, the sum of all such eligible source terms, formed before squaring, has an actual normalized time integral at most T times its own initial fraction.
On any finite disjoint union of stars this covers the entire four-distinct sector.
Combining it with the already closed ROT and SCT bounds then pays the complete actual fourth-tensor integral on that class, uniformly in the number of vertices and components.
These statements concern specified finite graph classes, not critical cubic boxes, general M1, a positive fourth amplitude or a scaling limit.

## 2. Conditional four-point identity

Fix h and a separating v. Put S=sigma_v and m=<S>_h.
For z!=v define
\[
 a_z=\tfrac12(\langle\sigma_z\mid S=+1\rangle_h+
                    \langle\sigma_z\mid S=-1\rangle_h),\qquad
 b_z=\tfrac12(\langle\sigma_z\mid S=+1\rangle_h-
                    \langle\sigma_z\mid S=-1\rangle_h).
                                                               \tag{OSQ2}
\]
For z=v use a_v=0,b_v=1. All conditioning events have positive probability because all graph couplings and fields here are finite.
The conditional law of the other graph components factors given S: the Hamiltonian contains no edge between different components of H-v, and conditioning S fixes every incident boundary interaction.
Components unconnected to v also factor and have b_z=0.

For every subset A of the four marked occurrences,
\[
 \left\langle\prod_{\ell\in A}\sigma_{z_\ell}\right\rangle_h
 =E_h\prod_{\ell\in A}(a_{z_\ell}+b_{z_\ell}S).             \tag{OSQ3}
\]
This follows because no component contributes two of the selected non-v spins.
It holds also when the subset contains v.
Thus the entire list of subset moments agrees with that of these four affine functions of the same single spin S.
The partition formula for cumulants, or its multilinearity and vanishing on a constant slot, gives exactly
\[
 \kappa_h(\sigma_{z_1},\ldots,\sigma_{z_4})
 =\kappa_4(S)\prod_{\ell:z_\ell\ne v}b_{z_\ell},\qquad
 \kappa_4(S)=-2(1-m^2)(1-3m^2).                            \tag{OSQ4}
\]
There is no conditional-cumulant correction left over: equality of every required subset moment in OSQ3 proves this directly.
For u=m^2 in[0,1], 1-4u+3u^2 lies in[-1/3,1]; hence
\[
 |\kappa_4(S)|\le2.                                      \tag{OSQ5}
\]
This is an elementary binary-spin statement, not a sign assertion for a general nonzero-field mixed cumulant.

## 3. Boundary transmission comparison

The finite ferromagnetic FKG inequality gives b_z>=0. More explicitly,
Cov_h(sigma_z,S)=(1-m^2)b_z, with 1-m^2>0, and this covariance is nonnegative.
For its upper bound, apply DSS Theorem 1.1 with boundary set{v}: set the nonnegative comparison field equal to+infinity at v and zero elsewhere, and take the real background field h away from v.
The value of the finite background at v is immaterial to the two conditioned laws.
The theorem yields
\[
 2b_z\le
 \langle\sigma_z\mid S=+1\rangle_0-
 \langle\sigma_z\mid S=-1\rangle_0=2G_{zv}.                \tag{OSQ6}
\]
The equality uses zero-field spin flip and P_0(S=+1)=P_0(S=-1)=1/2.
It is valid on the original full graph, including arbitrary ferromagnetic structure inside each branch.
Consequently
\[
 0\le b_z\le G_{zv}.                                     \tag{OSQ7}
\]
At h=0 the separator spin has m=0 and b_z=G_zv.
Equations OSQ4–7 prove OSQ1, with all normalizers and conditional events belonging to the original finite model.
The proof neither requires a tree inside a branch nor assigns a monotonicity sign along a signed field ray.

For a star with center v and a leaf z, the same transmission bound is elementary:
\[
 b_z=\frac{\tanh(h_z+J_{vz})-\tanh(h_z-J_{vz})}{2}
 =\frac{t_z(1-\tanh^2h_z)}{1-t_z^2\tanh^2h_z}\le t_z,
 \quad t_z=\tanh J_{vz}=G_{zv}.                            \tag{OSQ8}
\]
The denominator is positive for every finite J. At t_z=0 both sides are zero.
Thus the star specialization can also be obtained without the general DSS boundary theorem.

## 4. Original source and deterministic quartet mask

Keep the original finite full source X=sum_a w_a sigma_a, w_a>=0, all rates q_a>=0, F=Gw, and the original adaptation qF<=w.
Observed coordinates are I={i:q_i>0}; s_i=sqrt(q_i)sigma_i.
Unobserved source vertices remain in X.
For the uses of ROT/SCT below impose their explicit whole-observed-space cap
rho=||sqrt(D_q)Gsqrt(D_q)||<=1.
The pointwise OSQ1 and the masked estimate in this section do not themselves need adaptation or a spectral cap.

Let chi(a,i,j,k) be the deterministic indicator that the four physical vertices are distinct and admit at least one separator as in OSQ1.
It is a single indicator, not a sum over possible separators, so no quartet is multiply counted.
Define, on all ordered observed triples,
\[
 D_{ijk}(h)=-\sqrt{q_iq_jq_k}
       \sum_a w_a\chi(a,i,j,k)\,
          \kappa_h(\sigma_a,\sigma_i,\sigma_j,\sigma_k).
                                                               \tag{OSQ9}
\]
Source summation precedes its square. OSQ1 and w_a>=0 give
\[
 |D_{ijk}(h)|\le D_{ijk}(0).                              \tag{OSQ10}
\]
Different eligible source terms may have different separators and different signs at h; the triangle inequality is used before invoking their individual zero-field bounds.
All resulting source cross terms are retained in D(0)^2.

Let the original full tensor and initial normalization be
\[
 {\cal T}_{ijk}(h)=-\kappa_h(X,s_i,s_j,s_k),\qquad
 T_0=\sum_{ijk}{\cal T}_{ijk}(0)^2.                       \tag{OSQ11}
\]
Use only the nondegenerate T_0>0 case when dividing. The usual inactive raw-zero case needs no division.
The zero-field finite four-point current identity, already used in SCT5, gives nonnegativity of every point-source coefficient of -kappa_4, including repeated labels.
Therefore
\[
 0\le D_{ijk}(0)\le{\cal T}_{ijk}(0),\qquad
 \eta_{\rm sep}:=\|D(0)\|_{\rm HS}^2/T_0\in[0,1].          \tag{OSQ12}
\]
The original observation is O_t=t s+B_t, with its actual full output law P_t.
Its posterior equals the Ising law at fields h_i=sqrt(q_i)O_i(t), h=0 on unobserved sites: the likelihood's quadratic spin term is constant since s_i^2=q_i.
OSQ10 holds for every such output, so for every finite T>=0
\[
 \boxed{\quad
 B_D(T):=\int_0^T E_{P_t}\|D(h(t,O_t))\|_{\rm HS}^2/T_0\,dt
 \le T\eta_{\rm sep}\le T.\quad}                          \tag{OSQ13}
\]
This is an actual-law bound. No static-law replacement, tail assumption, output truncation or conditional-event renormalization is involved.
It remains true for any stochastic field taking finite real values; the displayed application keeps the original actual observation.
No positive uniform lower bound on eta_sep is asserted.

## 5. Complete finite star-forest consequence

A star here is a finite graph with a center and any finite number of leaves, and no leaf-to-leaf edges. Couplings are arbitrary finite nonnegative numbers.
Allow any finite disjoint union of stars, including isolated vertices.
Within one positive-edge star component every four distinct vertices satisfy OSQ1 with its center.
A cumulant with arguments in two independent graph components vanishes, at arbitrary real field.
It follows that D is exactly SCT's complete four-distinct source remainder on this graph class:
\[
 D_{ijk}={\cal F}_{ijk}
 =-\mathbf1_{\{i,j,k\ {\rm distinct}\}}
    \sum_{a\notin\{i,j,k\}}w_a
       \kappa_h(\sigma_a,s_i,s_j,s_k).                    \tag{OSQ14}
\]
No restriction on the full nonnegative source within a component is needed, and zero observation rates are allowed.

Write B_rep for the actual time-integrated full tensor square on repeated observed triples, and B_S for SCT's source-collision square on distinct observed triples, always divided by the same T_0.
Those two existing results give, using their eta_obs<=1 and zeta_src<=1,
\[
 B_{\rm rep}(T)\le3\psi_\rho(T),\quad
 \psi_\rho(T)=T+\frac43\sqrt{\frac{2\rho}{e}}T^{3/2}
                      +\frac{\rho}{e}T^2,
\]
\[
 B_S(T)\le9\zeta_{\rm src}\phi_\rho(T),\quad
 \phi_\rho(T)=T(1+\sqrt{4+\rho T})^2.                     \tag{OSQ15}
\]
The repeated and distinct observation masks are disjoint. On distinct triples the complete tensor is S+D; these terms are not assumed orthogonal or of the same sign.
Hilbert-space Minkowski in the actual path/time L2 norm gives
\[
 \int_0^T E\|{\cal T}(O_t)\|^2/T_0\,dt
 \le B_{\rm rep}(T)+(\sqrt{B_S(T)}+\sqrt{B_D(T)})^2
\]
\[
 \boxed{\quad
 \le3\psi_\rho(T)
   +\big[3\sqrt{\zeta_{\rm src}\phi_\rho(T)}
                           +\sqrt{T\eta_{\rm sep}}\big]^2
 \le3\psi_\rho(T)+T[4+3\sqrt{4+\rho T}]^2.\quad}           \tag{OSQ16}
\]
All constants are independent of the number of star components, leaves, source magnitudes and individual finite couplings, subject to the original adaptation and spectral hypotheses.
No optimality is claimed. This is a complete tensor budget for the specified finite class; it does not assert a bound on each separate signed record term or on general original M1.
The earlier SCT/ROT contributions are credited as premises, not new results of this candidate.

## 6. Placement in the unchanged original record space

For an active observed root k use f_k=sqrt(q_k)F_k and the original endpoint weights omega_ak=w_a G_ak/F_k.
Keep the full sourced-plus-vacuum integer-current record Q_ak and its physical root when a=k; a zero G_ak channel has zero raw weight and no conditional division.
Extend the original Pi_0 by its two original endpoint labels a,b, calling this unchanged-marginal law barPi_0.
Its original Gram factor is g=<B_C,B_E>_HS and its full normalizer is T_0; E here names the second component record, not expectation.
Define the entry mask (L_ak H)_{ij}=chi(a,k,i,j)H_{ij}.
The old point-source RP identity, with H_C the old moving deletion/score mark, gives exactly
\[
 D_{kij}=2f_k E_{\omega_{ak}Q_{ak}}
                    [R_C^2(L_{ak}H_C)_{ij}],
\]
\[
 E\|D\|^2/T_0
 =E_{\bar\Pi_0}E_{P_t}
 \left[\frac{R_C^2R_E^2}{g}
   \langle L_{ak}H_C,L_{bk}H_E\rangle_{\rm HS}\right].
                                                               \tag{OSQ17}
\]
The mask is inside the original means; it does not condition the endpoint or current law and does not divide by its event probability.
The denominator uses the full original unmasked g, strictly positive on original Pi_0 support.
No pairwise sign is asserted for the moving masked inner product.
At positive time the common full output density remains
\[
 p_tR_C^2R_E^2
 =e^{-t(M_C+M_E)}(p_C^0)^2(p_E^0)^2p_t^{-3}.             \tag{OSQ18}
\]
Deleted observation coordinates retain their noise. Expanding H=Z+Y in OSQ17 retains ZZ, ZY, YZ and YY.
The argument controls the complete physical cumulant sum before this signed expansion; it does not drop a term, replace g, or introduce independent outputs.
OSQ17–18 are old RP/SCT algebra applied to a new deterministic mask.

## 7. Sources, formation and exact boundary

Primary external input: Ding–Song–Sun, *A New Correlation Inequality for Ising models with external fields*, official arXiv:2107.09243v3, Theorem1.1 and its single-vertex boundary specialization (1.2).
Root directly opened the official HTML this phase (turn302view0), read finite setup48–52, boundary statement53–66 and the signed-ray warnings69–81. The operative new use is the boundary theorem, not merely Corollary1.3.
The root has not newly read the entire inductive proof or whole paper and does not claim to do so.
URL: https://arxiv.org/html/2107.09243v3 .
The finite FKG sign and elementary moment/cumulant and conditional-independence identities are used at their standard scope.

Direct internal premises: closed SCT (source-onsite-and-collision-tensor-payment.md, full378LF, with complete review, actual author receipt and root scope adoption); closed ROT (repeated-observation-tensor-actual-payment.md, full360LF and its complete review/actual receipt); RP's finite point-source tensor and shared-output identities, directly reread1–145 in the preceding batch.
The root's actual earlier SCT five-core1413LF plus three-guard206LF reception, and ROT whole-core/guard reading recorded in batch42, remain actor-specific historical reads. Their old authorship and sole reviews do not become new votes here.
For the star algebra, credit the existing amputated-tensor-reconnaissance.md and review-star-tensor.md: their old zero-field star generating function motivated checking this separate all-real four-distinct statement. This phase read the former1–60 in4e402e and bounded keyword navigation710f4a; no newly complete old-chain adoption is claimed.
The candidate supplies its needed star conditional algebra in full and does not use the old numerical reconnaissance or amputated all-order theorem.

Formation: root considered the star conditional-mean formula before receiving the FBT formal freeze, as recorded by the05:13:48 UTC star-source navigation. The extension to arbitrary branches uses the subsequent direct DSS boundary read.
The already frozen FBT main was then read1–135(afc5e0),136–254(678e33) for scope comparison only. Its bridge constants, limit argument and pending review are not premises here.
FBT treats the complementary two-plus-two bridge mechanism; OSQ does not generalize that mechanism to a pointwise contraction.
No FBT forming content was received or opened. No OSQ formula was sent to its future reviewer during formation.

A separator in an abstract comparison graph is insufficient: it must be an actual separator of the graph whose field-dependent cumulant is being bounded.
Ordinary three-dimensional critical boxes do not supply such separators for arbitrary quartets. Neither selecting a random current support nor deleting a random component changes that fact about the full posterior cumulant without a separate proved comparison.
The size of eta_sep in any critical application, the complementary unseparated quartets, general actual M1, infinite original record/output laws, uniform positive normalized fourth amplitude and every full scaling/conformal requirement remain unpaid.
Mathematics is manual. Code is restricted to text/JSON/path/identity administration; no numerical/CAS/enumeration program, received helper or AGENTS2 body is used.
Only new scratch candidate records are written. Other units and all older frozen objects remain unchanged. Formal freeze follows actual full self-reading and identity checks, with no review or future acceptance presigned.
