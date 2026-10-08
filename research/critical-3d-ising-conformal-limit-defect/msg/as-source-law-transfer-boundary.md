# The source-law and relative-strength boundary of the AS theorem

Research date: 2026-10-09. This proof packet keeps the four original profiles and the homogeneous critical free state. It proves two limitations of transferring the reviewed [all-strength theorem AS](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/all-strength-native-gain-and-mass-resolvent.md): its pair-plus-vacuum component law does not dominate the original collision component with the otherwise valid conditioning cost, and its normalized resolvent gap has a nonvanishing \(t\)-relative tail at every fixed source scale. Neither statement refutes AS or supplies a macroscopic fourth-deficit lower bound.

## Original law and AS calibration

Fix nonzero nonnegative \(f_i\in C_c^\infty(\mathbb R^3)\), with pairwise disjoint supports, and retain

\[
h_{i,R}(x)=b_Rf_i(x/R),\qquad
M_i=\sum_xh_{i,R}(x)\sigma_x,\qquad
C_{ij}=\langle M_iM_j\rangle,\qquad
D_h=-\kappa(M_1,M_2,M_3,M_4)>0.
\tag{B1}
\]

Here \(b_R>0\) is the original normalization, and \(R\) is sufficiently large that every sampled source is nonzero. The original law first draws four ordered physical marks with weight
\(\prod_i h_{i,R}(x_i)G(x_1,x_2)G(x_3,x_4)/(C_{12}C_{34})\), then draws exactly the two corresponding sourced currents. Its joining event has probability

\[
p_h=\frac{D_h}{2C_{12}C_{34}}.
\tag{B2}
\]

Write \(\rho_h\) for conditioning on this event and \(K\) for its complete four-mark component. This is the original law used by [neutral-root deletion, NR1](../work/neutral-root-deletion.md#original-source-law); no current is added to \(K\).

At the same fixed scale, use exactly AS1–AS6:

\[
\begin{gathered}
w_x=e^{-|x|_2^2/(2R^2)},\quad
W=\sum_xw_x,\quad \lambda=\sum_xw_xG(0,x),\quad
q_x=w_x/\lambda,\quad X=\sum_xw_x\sigma_x,\quad V=\langle X^2\rangle,\\
K_R=\sqrt q\,G\sqrt q,\qquad
u_x=\sqrt{\lambda w_x},\qquad
r_R=\frac{V}{\lambda W},\qquad
0\preceq K_R\preceq I,\quad 0<r_R\le1.
\end{gathered}
\tag{B3}
\]

The retained AS bound \(G*w\le\lambda\) gives the displayed operator bound. The subscript distinguishes AS's operator \(K_R\) from the original component \(K\). Let \(\mathcal Q_R\) be AS's ordered pair-plus-vacuum law: endpoint mass \(w_aw_bG(a,b)/V\), followed by one \(a\triangle b\)-sourced current and one independent vacuum current, with complete marked component \(C\). Physical repeated endpoints retain their root. Put

\[
M_R=q(C),\qquad L_R(t)=E_{\mathcal Q_R}e^{-tM_R},\qquad
H_R(t)=\frac{\langle u,K_R(I+tK_R)^{-1}u\rangle}{V}.
\tag{B4}
\]

All component laws and finite-hole formulas below are actual critical laws, taken after free-box exhaustion at fixed \(R\) and fixed finite component. Their construction and complete-record passage are credited to [IHR6–IHR15](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/full-plane-hilbert-reconstruction.md#2-no-infinite-component-in-the-actual-fixed-source-law), [AS1–AS4](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/all-strength-native-gain-and-mass-resolvent.md#1-original-laws-normalization-and-statement), and the unit's [collision-component construction](../work/collision-component-escape.md). No quotient of infinite partition functions is introduced.

## The valid conditioning cost

Set

\[
A_i=\sup_x\frac{h_{i,R}(x)}{w_x},\qquad
\mathfrak B_R=\frac{A_1A_2V}{C_{12}p_h}
=\frac{2A_1A_2VC_{34}}{D_h}.
\tag{B5}
\]

Compact support gives \(A_i\le C_i b_R\). This transfer constant \(\mathfrak B_R\) is distinct from AS11's likelihood-existence bound \(B_R(t)\). Let \(\mathcal Q_{12}\) be the pair-plus-vacuum law with source weights \(h_{1,R},h_{2,R}\). On its marked endpoint-and-current record, direct cancellation gives

\[
\frac{d\mathcal Q_{12}}{d\mathcal Q_R}
=\frac{Vh_{1,R}(a)h_{2,R}(b)}{C_{12}w_aw_b}
\le\frac{A_1A_2V}{C_{12}}.
\tag{B6}
\]

Two component laws therefore have density at most \(\mathfrak B_R\) relative to \(\mathcal Q_R\).

* After conditioning the original pair-pair experiment on joining, add a fresh independent vacuum current to its first sourced current, and retain that augmented first-pair component. Before conditioning, this component has law \(\mathcal Q_{12}\); conditioning costs at most \(p_h^{-1}\).
* Define the deficit-loss tilt by

    \[
    \frac{d\widehat{\mathcal Q}_{12}}{d\mathcal Q_{12}}(C)
    =\frac{2C_{12}}{D_h}
    [C_{34}-C_{34}^{\,\mathbb Z^3\setminus C}].
    \tag{B7}
    \]

    Its normalization is the exact bilinear deletion identity
    \[
    D_h=2C_{12}E_{\mathcal Q_{12}}
    [C_{34}-C_{34}^{\,\mathbb Z^3\setminus C}].
    \tag{B8}
    \]
    The bracket lies in \([0,C_{34}]\) by GKS, so (B6) again gives \(\mathfrak B_R\).

For (B8), polarize the finite signed-field covariance expansion [NW3](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/native-witness-response.md#1-原有限模型和采用的分量恒等式) in its two source slots. Differentiate in the external field \(s h_{3,R}+t h_{4,R}\) at \(s=t=0\). Global spin symmetry removes both first derivatives, while the mixed second derivative of the squared complementary partition ratio, divided by its zero-field value, is \(2(C_{34}^{\,G\setminus C}-C_{34})\). This proves the finite identity with the factor two. The bounded loss and the credited fixed-scale complete-record passage prove (B8) in the critical state. All surviving source coefficients remain the original ones.

These two laws need not agree with each other. Neither has been identified with \(\rho_h(K\in\cdot)\). The next proposition proves that using \(\mathfrak B_R\) as a blanket domination constant for that original component law is false.

## An induced tree atom in the unchanged critical lattice

For a finite vertex set \(T\), define the genuine finite-hole factor

\[
r_T=\left\langle\exp\left(-\beta_c
\sum_{e:\,e\cap T\ne\varnothing}\sigma_{e^-}\sigma_{e^+}\right)\right\rangle_c>0.
\tag{B9}
\]

Every incident edge is counted once. In a free box containing all these edges, this expectation is \(Z_{\Lambda\setminus T}/Z_\Lambda\), under normalized spin partitions. The isolated deleted spins contribute factor one. Local spin convergence gives (B9); in particular \(r_T\ge e^{-\beta_c|\{e:e\cap T\ne\varnothing\}|}>0\). This is the same local factor as IHR5–IHR5a.

Suppose that the induced lattice graph on \(T\) is a finite tree with \(m\) edges. Distances \(d_T\) and \(\operatorname{diam}T\) below are intrinsic graph distances. Put

\[
\gamma=\sinh\beta_c\cosh\beta_c,\qquad
\vartheta=\tanh\beta_c\in(0,1),\qquad
W_T=\sum_{x\in T}w_x.
\]

For physical endpoints \(a,b\in T\), let \(W_{ab}(T)\) be the intrinsic connected pair-plus-vacuum current weight. On the unique \(a\)-to-\(b\) path, one current count is odd and the other even, giving edge sum \(\gamma\). Off the path both counts are even and their union must be nonempty, giving \(\cosh^2\beta_c-1=\sinh^2\beta_c=\gamma\vartheta\). Thus, including \(a=b\),

\[
W_{ab}(T)=\gamma^m\vartheta^{m-d_T(a,b)}.
\tag{B10}
\]

Complete-component factorization, or IHR13, now gives

\[
\begin{aligned}
\mathcal Q_R(C=T)
&=\frac{r_T^2}{V}\sum_{a,b\in T}w_aw_bW_{ab}(T)\\
&\le\frac{\gamma^m\vartheta^{m-\operatorname{diam}T}
W_T^2r_T^2}{V}.
\end{aligned}
\tag{B11}
\]

Now suppose \(T\) has exactly four arms from one hub, with tips \(x_1,\ldots,x_4\), and \(h_{i,R}(x_i)>0\). In the original pair-pair experiment, retain just this endpoint tuple. Each tree edge separates one physical mark from the other three, so exactly one of its two current counts is odd. Every edge is therefore occupied, its edge sum is \(\gamma\), and all four marks join. The original joining normalizer is \(D_hZ_\Lambda^2/2\), giving

\[
\rho_h(K=T)
\ge\frac{2}{D_h}\left(\prod_i h_{i,R}(x_i)\right)
\gamma^m r_T^2.
\tag{B12}
\]

To obtain (B11)–(B12) in the full critical state, first fix \(R,T\) and sum the internal currents in a sufficiently large free box. Requiring the component to equal \(T\) sets every crossing count to zero; the two unrestricted exterior current sums give exactly \(r_{T,\Lambda}^2\). Pass the local factor and the source normalizers to their critical limits. The credited complete-record laws identify the resulting positive component atoms. No interaction of the critical lattice has been replaced by a tree interaction: the tree is a rare event in the original current support.

## Four arms for any original positive profile patch

Choose points \(p_i\) and open neighborhoods on which \(f_i\ge c_i>0\), and a hub \(h\) outside these four neighborhoods. Choose a small \(\varepsilon>0\) so the cube \(h+[-4\varepsilon,4\varepsilon]^3\) avoids them. Start four physical arcs along the directions \(e_1,-e_1,e_2,-e_2\), each straight up to distance \(3\varepsilon\). Connect these four tips to \(p_i\) outside the smaller cube \(h+[-2\varepsilon,2\varepsilon]^3\) by simple polygonal arcs meeting no other arc. Such connectors exist in three dimensions: after choosing polygonal routes in the open exterior, perturb their finitely many interior vertices to avoid the previously fixed finitely many segments, while fixing the initial and terminal pieces. A line segment generically misses each disjoint line segment in three dimensions. Denote the resulting arcs by \(\gamma_i\); they meet only at \(h\).

Remove the first length \(2\varepsilon\) from each arc. The four compact tails are mutually disjoint, and each tail is disjoint from every other arm's closed initial stem. Their finitely many relevant distances have a positive minimum \(\eta\). For a lattice hub \(z_R\) nearest \(Rh\), let the allowed vertices of arm \(i\) be its exact lattice axis stem from \(z_R\) to distance \(\lceil2\varepsilon R\rceil\), together with all lattice sites in an \(\eta R/10\)-tube around the translated scaled tail \(z_R+R(\gamma_i^{\rm tail}-h)\). Decrease \(\eta\) if necessary. For all sufficiently large real \(R\), different allowed sets have no nearest-neighbor adjacency except their separate connections to the common hub. Distinct axial stems themselves have no cross-adjacency away from the hub.

Let \(x_{i,R}\) be a nearest lattice point to \(z_R+R(p_i-h)\). Coordinate-crossing digitization of the finitely many polygonal segments stays a bounded lattice distance from each scaled arc and has at most \(CR\) edges. Thus each allowed induced lattice graph contains a route from \(z_R\) to \(x_{i,R}\). Choose a shortest such route in that induced graph. It has no chord in the full lattice, since a chord joins two allowed vertices and would shorten it. The four routes therefore form an induced four-arm tree \(T_R\). Put \(m_R=|E(T_R)|\). Their lengths \(\ell_{i,R}\) obey

\[
cR\le\ell_{i,R}\le CR,\qquad
|T_R|=1+\sum_i\ell_{i,R}\le CR,\qquad
m_R-\operatorname{diam}T_R
=\text{sum of the two shortest arms}\ge cR.
\tag{B13}
\]

The lower length bound follows from the fixed positive hub-to-tip distances. Since \(x_{i,R}/R\to p_i\), the tips satisfy \(h_{i,R}(x_{i,R})\ge c_i b_R\). This construction uses the given four profiles; it does not substitute a special cross-shaped arrangement of their supports.

Both component probabilities in (B11)–(B12) are positive. Divide them and then divide by the valid cost \(\mathfrak B_R\) from (B5). The unchanged \(D_h,V,\gamma^{m_R}\), and positive critical finite-hole factor \(r_{T_R}^2\) cancel exactly:

\[
\frac{\rho_h(K=T_R)}{\mathfrak B_R\mathcal Q_R(C=T_R)}
\ge
\frac{\prod_i h_{i,R}(x_{i,R})}
{A_1A_2C_{34}W_{T_R}^2}
\vartheta^{-(m_R-\operatorname{diam}T_R)}.
\tag{B14}
\]

Here \(W_{T_R}\le |T_R|\le CR\), \(A_i\le Cb_R\), and
\(C_{34}\le(\sum_xh_{3,R}(x))(\sum_yh_{4,R}(y))\le Cb_R^2R^6\). Consequently

\[
\boxed{
\frac{\rho_h(K=T_R)}{\mathfrak B_R\mathcal Q_R(C=T_R)}
\ge cR^{-8}(\coth\beta_c)^{cR}\longrightarrow\infty.
}
\tag{B15}
\]

Thus even a fixed multiple of \(\mathfrak B_R\) fails to dominate the original component law by AS's law. This disproves a blanket density transfer, including at the original power normalization. It does not disprove a comparison for a particular observable that discounts these rare atoms.

## A fixed-scale relative-strength boundary

At every fixed \(R\), AS's mass has a finite inverse first moment. Its component contains both physical endpoints, so

\[
M_R\ge\sqrt{q_aq_b}>0,\qquad
E_{\mathcal Q_R}M_R^{-1}
\le\frac\lambda V\sum_{a,b}\sqrt{w_aw_b}\,G(a,b)
\le\frac\lambda V\left(\sum_a\sqrt{w_a}\right)^2<\infty.
\tag{B16}
\]

The first inequality covers repeated endpoints: then \(M_R\ge q_a\). Since \(t e^{-tM_R}\le1/(eM_R)\), dominated convergence proves

\[
tL_R(t)\longrightarrow0\qquad(t\to\infty,\ R\text{ fixed}).
\tag{B17}
\]

The operator \(K_R\) has trivial kernel. To prove this without assuming a spectral gap, take \(f\in\ell^2\) and put \(a_x=\sqrt{q_x}f_x\). Cauchy–Schwarz gives \(a\in\ell^1\), so \(A=\sum_xa_x\sigma_x\) converges uniformly over spin configurations. Condition on all odd-sublattice spins. The even spins are conditionally independent, and their conditional variances are at least \(v_*:=\operatorname{sech}^2(6\beta_c)\). The law of total variance yields

\[
\operatorname{Var}(A)\ge v_*\sum_{x\ {\rm even}}|a_x|^2.
\]

Conditioning on all even spins gives the analogous bound over odd sites. Both formulas first hold for finite sums, and uniform convergence pays the passage to the absolutely summable series. For complex coefficients, use \(E|A-EA|^2\), or apply the real argument to real and imaginary parts. Therefore

\[
\langle f,K_Rf\rangle
=\operatorname{Var}(A)
\ge\frac{v_*}{2}\sum_xq_x|f_x|^2.
\tag{B18}
\]

Every \(q_x\) is positive, so \(\ker K_R=\{0\}\). This is a weighted lower form; because \(q_x\to0\), it asserts no coercivity on \(\ell^2\).

Spectral calculus now gives \(tK_R(I+tK_R)^{-1}\to I\) strongly: its multiplier is bounded by one and converges to one off the zero eigenspace, which is absent by (B18). Hence

\[
tH_R(t)\longrightarrow\frac{\|u\|_2^2}{V}
=\frac{\lambda W}{V}=\frac1{r_R}.
\tag{B19}
\]

For every finite \(t>0\), the same multiplier bound and \(L_R(t)\ge0\) give \(t[H_R(t)-L_R(t)]\le tH_R(t)\le1/r_R\). Combining this with (B17)–(B19) proves the unconditional fixed-scale assertion

\[
\boxed{
\lim_{t\to\infty}t[H_R(t)-L_R(t)]=\frac1{r_R}\ge1,
\qquad
\sup_{0<t<\infty}t[H_R(t)-L_R(t)]=\frac1{r_R}.
}
\tag{B20}
\]

In fact \(L_R/H_R\to0\) at every fixed scale. No Binder-zero hypothesis is used in (B16)–(B20).

## Consequence for the actual AS output gap

The reviewed [AS18 identity](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/all-strength-native-gain-and-mass-resolvent.md#3-exact-current-decomposition-and-the-linear-resolvent) is

\[
H_R(t)-L_R(t)=\Delta_R(t)+\mathcal E_R(t)\ge0,
\qquad
\mathcal E_R(t)=E_{\mathcal Q_R}
[e^{-tM_R}(\Xi_C(t)-1)].
\tag{B21}
\]

Here \(\Delta_R\) is the actual nonlinear-minus-linear prediction energy divided by \(V\), and \(\Xi_C=1+\chi^2(P_{C,t}\Vert P_{0,t})\) uses genuine complementary free spins and zero signal at deleted sites. The finite identity and its exact normalizers are NW3–NW7 and [EH10–EH11](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/true-likelihood-escort-covariance-bridge.md#4-original-current-averaging-cancels-the-apparent-likelihood-normalization); AS14–AS18 supplies the actual full-source, full-output passage. These proof sections and the [complete AS review](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-all-strength-native-gain-and-mass-resolvent.md) were consulted for the stated input.

As a corollary of (B20) and this credited identity,

\[
\lim_{t\to\infty}t[\Delta_R(t)+\mathcal E_R(t)]
=\sup_{0<t<\infty}t[\Delta_R(t)+\mathcal E_R(t)]
=\frac1{r_R}\ge1
\quad\text{at every fixed }R.
\tag{B22}
\]

Thus a uniform vanishing estimate for \(t(\Delta_R+\mathcal E_R)\) is impossible, including on any same-SQ branch where AS's Binder hypothesis holds. This does not contradict AS8: its uniform absolute gap and its \(t^{-2}\mathcal E_R,t^{-3}\Delta_R\) bounds are different quantities. Every displayed supremum ranges over finite strengths, and no output at an infinite time is constructed. No lower bound for either summand separately is claimed.

For comparison, under either valid law from (B6)–(B7), removing the damping only on \(\{M_R\le m\}\) costs exactly the bound

\[
E_{\rm tilt}[(\Xi_C(t)-1)\mathbf1_{\{M_R\le m\}}]
\le \mathfrak B_Re^{tm}\mathcal E_R(t).
\tag{B23}
\]

Neither (B23) nor AS's absolute all-strength conclusion pays the original collision normalizer or identifies the thermal stopping deletion. The original four-profile law, record \(\zeta_0\), thermal window, and staircase remain unchanged. This note proves no useful upper fraction of their actual entropy term \(S\), and no positive macroscopic fourth deficit.

## Contribution and review boundary

The pair-law transport audit and the four-arm current atom calculation were developed by packet_budget with as_collision_cost; the latter also supplied the explicit arbitrary-patch lattice embedding check. The thermodynamic-limit parent required the unchanged critical finite-hole factor and original normalizer comparison. The fixed-scale mass and injectivity arguments were developed and checked by the parent and lattice_response, with the complete weighted injectivity proof retained here. The research lead authorized this focused packet and requested complete injectivity and a fresh nonparticipating review, then read the full frozen proof and its AS/NW interfaces as a contributing readback. These are development contributions, not independent reviews.

The complete author proof was frozen before the [nonparticipating mathematical review](as-source-law-transfer-boundary-review.md), which passes (B1)–(B23) and the full proof without correction. The review records the original author-freeze identity, its direct input reads, and the separate fresh tree-atom check. No numerical experiment is used as mathematical evidence.

The complete proof is promoted to the [canonical manuscript](../work/as-source-law-transfer-boundary.md); this source retains its author history. The equations, full proofs, original laws, and limitations are unchanged. This promotion updates provenance and relative links and adds one related pointer in [neutral-root deletion](../work/neutral-root-deletion.md#scope-and-provenance). The source development and mathematical review made no earlier-manuscript, peer, or navigation edit and no commit; this promotion makes no peer or shared-navigation edit and no commit.
