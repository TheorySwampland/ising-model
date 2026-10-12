# Uniform overlap for independent marked q/t source components

Unit **Ising 3.3.7**, batch **022**, 2026-10-12 UTC. Author candidate **v1**.
Mathematical contributors: **root / Lacia and peer032**. Author: **peer032**.
**A complete new noncontributor review is pending. The original problem remains OPEN.**

## 1. The two experiments and the precise claim

The original physical reflection experiment has disjoint active q and agreement domains. The already established [FSC](folded-sector-completion.md) and [FCS](folded-cluster-source-law.md) constructions identify its actual conditional FK components and the complete q component selected by a nonnegative squared source. We first supply the same complete-component marking for the agreement sector, including components that meet the once-counted plane.

We then draw **independently** from the two separately source-marked component laws. Under the explicit H2 and \(E_\Delta\) hypotheses, at fixed \(1/2<\Delta<3/4\) and one fixed nonnegative compact upper-half source, their normalized source measures have a scaled lattice overlap with uniformly positive first moment and uniformly bounded second moment. An elementary Paley–Zygmund argument gives a mesh-uniform positive probability that these independent source portions intersect.

The second experiment selects two components from **the same original geometry**, with their simultaneous squared-source weight. It is a well-defined probability law at every sufficiently small fixed mesh, and its two source portions are always disjoint. The intersection event therefore separates it in total variation from the independent experiment by a fixed positive amount. Its marginals retain an additional source weight and are not assumed to be the two singly marked laws.

This is an exact independent-comparator overlap and total-variation gap. It does not replace the actual folded geometry by independent geometries, prove geometric independence on a Gaussian bulk branch, or give a positive original deletion-minus-compensation response. No continuum overlap field, full FK scaling limit or non-Gaussian bulk conclusion is asserted.

## 2. The original state and the two sector kernels

Use the original unit-nearest-neighbor, zero-field critical free state \(\mu=\mu_{\beta_c}^{\rm f}\) on \(\mathbb Z^3\). Put
\[
H=\{x_1>0\},\quad P=\{x_1=0\},\quad K=H\cup P,\qquad
\theta(x_1,x_2,x_3)=(-x_1,x_2,x_3),
\]
\[
q_x=\frac{\sigma_x-\sigma_{\theta x}}2,\qquad
r_x=\frac{\sigma_x+\sigma_{\theta x}}2\quad(x\in H),\qquad
r_i=\sigma_i\quad(i\in P),\qquad D=\{x\in H:q_x\ne0\}.
\tag{MIO1}
\]
The membership law \(\rho=\operatorname{Law}_\mu(D)\) is the actual physical one. FSC14 and FSC16–20 supply the geometric law
\[
\mathbb B(dD,d\eta^q,d\eta^t)
=\rho(dD)\phi_D^q(d\eta^q)\phi_D^t(d\eta^t).
\tag{MIO2}
\]
Conditional on \(D\), these are its genuine canonical free FK kernels. Independent fair signs on the complete components reconstruct the original physical configuration. Upper q edges have exponent coupling \(2\beta_c\); agreement HH and HP edges have \(2\beta_c\), and agreement PP edges have \(\beta_c\). The active t graph is \((H\setminus D)\cup P\). The plane is neither doubled nor omitted.

Under \(\mathbb B\), every active q and t FK component is finite almost surely. This follows on FSC's full-\(\rho\)-probability set, which suffices for all the source-biased laws below. It is not an assertion for all deterministic membership sets or about finiteness of the site-induced domains.

For \(x,y\in H\), let \(x\stackrel\alpha\longleftrightarrow y\) require that both sites be active in sector \(\alpha\in\{q,t\}\) and lie in the same FK component. Define
\[
K_q(x,y)=\mu(q_xq_y)
=\tfrac12\{G(x,y)-G(x,\theta y)\},\qquad
K_t(x,y)=\mu(r_xr_y)
=\tfrac12\{G(x,y)+G(x,\theta y)\},
\]
\[
\mathbb B(x\stackrel\alpha\longleftrightarrow y)=K_\alpha(x,y),
\qquad 0\le K_q(x,y)\le K_t(x,y),\qquad
G(x,y)=\mu(\sigma_x\sigma_y).
\tag{MIO3}
\]
The connection identities follow from fair component signs. The displayed covariance formulas use the symmetries of the original state. Ferromagnetic nonnegativity of \(G(x,\theta y)\) gives the order. At a repeated upper mark, \(K_q(x,x)=[1-G(x,\theta x)]/2\) and \(K_t(x,x)=[1+G(x,\theta x)]/2\). Activity is still required in the appropriate sector.

Fix a nonzero nonnegative source \(w\) with finite support \(S=\{x\in H:w_x>0\}\). Extend its weights by zero to \(K\). Write
\[
W=\sum_xw_x,\quad U_w=\sum_xw_x\sigma_x,\quad
Q_w=\sum_xw_xq_x=(U_w-\theta U_w)/2,\quad
R_w=\sum_xw_xr_x=(U_w+\theta U_w)/2,
\]
\[
z_q=\mu(Q_w^2)=\sum_{x,y}w_xw_yK_q(x,y),\qquad
z_t=\mu(R_w^2)=\sum_{x,y}w_xw_yK_t(x,y).
\tag{MIO4}
\]
Both denominators are positive. For q, use \(K_q\ge0\), one positive source coefficient and the positive probability of disagreement of that physical pair, supplied by finite energy. The t diagonal is positive directly. All sums at a fixed source are finite, and \(0<z_q\le z_t\).

## 3. Complete marking in both sectors, with the actual infinite law

For \(\alpha=q\), a component \(C\) is a finite nonempty subset of \(H\); for \(\alpha=t\), it is a finite nonempty subset of \(K\). Let \(E_C^\alpha\) be the event that \(C\) is a complete active \(\alpha\) FK component, and put
\[
W_C=\sum_{x\in C}w_x,\qquad
M_\alpha=\sum_{C\in{\cal C}_\alpha(\eta^\alpha)}W_C^2.
\]
\[
E[Q_w^2\mid D,\eta^q,\eta^t]=M_q,\qquad
E[R_w^2\mid D,\eta^q,\eta^t]=M_t,\qquad
E_{\mathbb B}M_\alpha=z_\alpha,\quad 0\le M_\alpha\le W^2.
\tag{MIO5}
\]
The conditional expectations in MIO5 refer to the fair component signs added to \(\mathbb B\). There are at most \(|S|\) positive-weight components in either sector, including isolated active vertices; no sum of infinite masses occurs.

**Proposition MIO-A (both actual complete-component source laws).** The formulas
\[
\pi_\alpha(C)=\frac{W_C^2}{z_\alpha}\mathbb B(E_C^\alpha),
\qquad \sum_C\pi_\alpha(C)=1,\qquad \alpha\in\{q,t\},
\tag{MIO6}
\]
define probability laws. The ordered marked law and the mark measure of each positive-mass component are
\[
d\widehat{\mathbb B}^{\alpha}_w(\omega,x,y)
=\frac{w_xw_y}{z_\alpha}
 \mathbf1_{\{x\stackrel\alpha\longleftrightarrow y\}}\,\mathbb B(d\omega),
\quad x,y\in S,
\tag{MIO7}
\]
\[
A_C=C\cap S,\qquad
\nu_C^\alpha(x)=\frac{w_x\mathbf1_{\{x\in C\}}}{W_C}.
\tag{MIO8}
\]
The two marks in MIO7 are ordered. Their complete-component marginal is MIO6, and conditional on that component the marks have law \(\nu_C^\alpha\otimes\nu_C^\alpha\). A t component may contain plane vertices, but its mark measure is supported only on the upper source portion \(A_C\).

For all \(x,y\in S\),
\[
E_{\pi_\alpha}[\nu_C^\alpha(x)\nu_C^\alpha(y)]
=\frac{w_xw_y}{z_\alpha}K_\alpha(x,y),
\tag{MIO9}
\]
\[
m_\alpha(x):=E_{\pi_\alpha}\nu_C^\alpha(x)
=\frac{w_x}{z_\alpha}\sum_{y\in S}w_yK_\alpha(x,y),
\qquad m_\alpha\ge0,\qquad \sum_{x\in S}m_\alpha(x)=1.
\tag{MIO10}
\]
The q case is the FCS marking also used in MSC7. The t assertion is proved here by the same exact sign and component calculation, on its correct graph.

**Proof.** Summing the component weights in MIO6 gives \(E_{\mathbb B}M_\alpha/z_\alpha=1\) by MIO5. Equivalently, summing the ordered marks in MIO7 gives the same density \(M_\alpha/z_\alpha\). Fixing a component \(C\) with \(W_C>0\), the sum of its ordered mark weights is \(W_C^2\), and division by that value gives the product probability in MIO8.

To prove MIO9, multiply by \(\pi_\alpha(C)\); the two factors \(W_C^{-1}\) cancel \(W_C^2\). For any fixed \(x,y\), the sum of \(\mathbb B(E_C^\alpha)\) over \(C\supset\{x,y\}\) is exactly the active connection probability. A connected active pair has exactly one complete finite component. At \(x=y\), the same statement is conditional on that site's activity. Apply MIO3. Summing MIO9 in \(y\) gives MIO10 because \(\nu_C^\alpha\) is a probability measure. The events \(E_C^\alpha\) over all \(C\) need not be mutually exclusive before fixing the marks; this proof never treats them as such. \(\square\)

Here and below zero-weight components are assigned zero probability, and no division by their \(W_C\) is made. Sign variables have been integrated out for these geometric markings. In particular MIO7 does not claim that the original fair sign kernel survives conditioning the full spin law on the density \(Q_w^2/z_q\) or \(R_w^2/z_t\).

For completeness, the t construction has the same legitimate fixed-source outer-volume passage as the q law in FCS §4. Use finite symmetric free physical boxes and their actual folded FK kernels. For a fixed finite component \(C\), \(E_C^\alpha\) is a finite spin/edge/membership cylinder: all its required vertices are active, its internal open graph is connected, and all its finitely many eligible outgoing edges are closed. In the t case this includes the correct HP/PP edges and its plane vertices. Sufficiently large boxes contain \(C\) and all its neighbors.

FSC's finite Edwards–Sokal kernel, in the reverse spin-then-independent-eligible-edge form justified in FCS §4, passes every such fixed cylinder from free physical boxes to \(\mathbb B\). Also \(z_{\alpha,\Lambda}\to z_\alpha>0\), because the source spin square is a bounded cylinder. Hence every fixed complete-component atom of \(\pi_{\alpha,\Lambda}\) converges to the corresponding atom of MIO6. The limiting atom masses sum to one by MIO5. On the countable space of finite components this implies total-variation convergence: retain finitely many limiting atoms with mass at least \(1-\varepsilon\), pass their probabilities, and bound the remaining masses. Thus both laws are identified before any source mesh changes. No growing component event or source-uniform tail is passed through bare local convergence.

## 4. The explicitly conditional scale family

Fix \(c>0\) and \(1/2<\Delta<3/4\). Retain the full-real-mesh bulk covariance hypothesis H2:
\[
\Phi_a(g)=ca^{3-\Delta}\sum_{x\in\mathbb Z^3}g(ax)\sigma_x,\qquad
\mu[\Phi_a(g)\Phi_a(h)]\longrightarrow
Q(g,h):=\iint g(u)h(v)|u-v|^{-2\Delta}\,du\,dv
\tag{MIO11}
\]
for every real compact smooth \(g,h\) as all positive real \(a\downarrow0\). Also retain the displayed envelope
\[
G(x,y)\le C_E(1+|x-y|)^{-2\Delta}.
\tag{MIO12}
\]
This is \(E_\Delta\). BS16 derives it from H2 for the original model, but both inputs are kept visible in the estimates. Neither is proved unconditionally here. There is no Gaussian hypothesis.

Choose one fixed nonzero nonnegative \(f\in C_c^\infty(\{u_1>0\})\), extended by zero to \(\mathbb R^3\), and put
\[
K_f=\operatorname{supp}f,\quad D_f=\operatorname{diam}K_f,\qquad
w_{a,x}=ca^{3-\Delta}f(ax),\quad
S_a=\{x\in H:f(ax)>0\}.
\tag{MIO13}
\]
Use \(z_{q,a},z_{t,a},\pi_{q,a},\pi_{t,a}\) and the mark measures from §3 for this source. The compact \(K_f\) is a positive distance from \(P\).

Reflection symmetry and H2 give
\[
z_{q,a}\longrightarrow z_-:=\tfrac12[Q(f,f)-Q(f,\theta f)]>0,\qquad
z_{t,a}\longrightarrow z_+:=\tfrac12[Q(f,f)+Q(f,\theta f)]>0.
\tag{MIO14}
\]
For the minus sign, the kernel difference is strictly positive on positive upper-half source pairs because \(|u-\theta v|^2-|u-v|^2=4u_1v_1>0\); its singularity is integrable since \(2\Delta<3\). The reflected kernel is nonsingular on \(K_f\times K_f\). For the plus sign, both integrals are finite and the first is strictly positive. These constants use H2's prescribed normalized Riesz kernel; no additional \(c^2\) belongs in their limits.

Choose \(R_f\ge1\) with \(K_f\subset[-R_f,R_f]^3\) and set \(B_f=(2R_f+1)^3\). We can fix \(a_0\le1\) such that for every real \(0<a\le a_0\),
\[
2\le |S_a|\le B_fa^{-3},\qquad
\tfrac12z_-\le z_{q,a}\le2z_-,\qquad
\tfrac12z_+\le z_{t,a}\le2z_+,\qquad
\frac{z_{q,a}}{z_{t,a}}\ge r_0:=\frac{z_-}{4z_+}>0.
\tag{MIO15}
\]
The upper site count follows by counting a containing lattice box. For the lower count, choose a ball on which \(f>0\). A nearest lattice point to its center has scaled distance at most \(\sqrt3a/2\); for all sufficiently small \(a\), that point and one of its coordinate neighbors both lie in the ball. The ball lies in the open upper half, so these are two different sites of \(S_a\). This argument covers all sufficiently small real meshes. The condition \(|S_a|\ge2\) will be used only for strict positivity of the simultaneous source normalizer.

## 5. Independent marked components: exact moments and uniform overlap

Define a new comparison experiment by drawing its two components independently:
\[
\Pi_a^{\rm ind}:=\pi_{q,a}\otimes\pi_{t,a},\qquad
L_a=a^{-3}\sum_{x\in S_a}\nu^q_{C_q}(x)\nu^t_{C_t}(x)\ge0.
\tag{MIO16}
\]
Each draw retains its own singly marked law. This independence is imposed only in the displayed comparison experiment; it is not attributed to \(\mathbb B\). At every fixed mesh \(0\le L_a\le a^{-3}\), so its first and second moments exist.

From MIO10 and \(K_t\ge K_q\),
\[
m_{t,a}(x)\ge\frac{z_{q,a}}{z_{t,a}}m_{q,a}(x),\qquad
E_{\rm ind}L_a=a^{-3}\sum_{x\in S_a}m_{q,a}(x)m_{t,a}(x).
\tag{MIO17}
\]
Since \(\sum_xm_{q,a}(x)=1\), finite Cauchy–Schwarz and MIO15 give
\[
E_{\rm ind}L_a
\ge\frac{z_{q,a}}{z_{t,a}}a^{-3}\sum_xm_{q,a}(x)^2
\ge\frac{z_{q,a}}{z_{t,a}}\frac{a^{-3}}{|S_a|}
\ge c_{\rm ov}:=\frac{r_0}{B_f}>0.
\tag{MIO18}
\]
No pointwise lower bound on \(G(x,y)\), unweighted fixed-root one-arm estimate or cluster volume measure is used here.

Independence and the exact two-mark identity MIO9 give the full second moment
\[
E_{\rm ind}L_a^2
=\frac{a^{-6}}{z_{q,a}z_{t,a}}
\sum_{x,y\in S_a}w_{a,x}^2w_{a,y}^2K_q(x,y)K_t(x,y).
\tag{MIO19}
\]
The physical reflection formulas yield the useful exact product
\[
K_q(x,y)K_t(x,y)
=\tfrac14\{G(x,y)^2-G(x,\theta y)^2\}
\le\tfrac14G(x,y)^2.
\tag{MIO20}
\]
Both factors on the left are nonnegative. Thus the product estimate uses the original \(G\) in the envelope, not a two-point function at \(2\beta_c\).

For \(0<p<3\), a complete lattice annulus count gives
\[
\sum_{\substack{v\in\mathbb Z^3\\|v|\le R}}(1+|v|)^{-p}
\le B_p(1+R)^{3-p},\qquad R\ge0.
\tag{MIO21}
\]
Indeed disjoint unit cubes centered on the points of \(j\le|v|<j+1\) lie in an annulus of bounded enlarged thickness and volume \(O((j+1)^2)\). Summing \((j+1)^{2-p}\), including \(j=0\), proves the bound by an integral comparison.

Apply MIO21 with \(p=4\Delta<3\), use the source box count and \(w_{a,x}\le c\|f\|_\infty a^{3-\Delta}\). MIO12 and MIO19–20 give
\[
\begin{split}
E_{\rm ind}L_a^2
&\le\frac{c^4\|f\|_\infty^4 C_E^2}{4z_{q,a}z_{t,a}}\,
 a^{6-4\Delta}
 \sum_{x,y\in S_a}(1+|x-y|)^{-4\Delta}\\
&\le\frac{c^4\|f\|_\infty^4 C_E^2B_fB_{4\Delta}}
 {4z_{q,a}z_{t,a}}\,
 a^{3-4\Delta}(1+D_f/a)^{3-4\Delta}\\
&\le C_{\rm ov}<\infty .
\end{split}
\tag{MIO22}
\]
For example, one may take \(C_{\rm ov}\) to be the maximum of \(c_{\rm ov}^2\) and
\[
\frac{c^4\|f\|_\infty^4 C_E^2B_fB_{4\Delta}}{z_-z_+}
 (1+D_f)^{3-4\Delta}.
\]
All constants are fixed independently of \(0<a\le a_0\).

No repeated mark is discarded. Its contribution in MIO19 satisfies
\[
\frac{a^{-6}}{z_{q,a}z_{t,a}}
\sum_{x\in S_a}w_{a,x}^4K_q(x,x)K_t(x,x)
\le C_{\rm diag}a^{3-4\Delta}\longrightarrow0.
\tag{MIO23}
\]
Here \(K_q(x,x)K_t(x,x)=[1-G(x,\theta x)^2]/4\le1/4\). The same strict range that controls the full off-diagonal shell makes this diagonal term vanish.

**Theorem MIO-B (uniform independent overlap).** With the fixed assumptions and constants above,
\[
\Pi_a^{\rm ind}\{L_a\ge c_{\rm ov}/2\}
\ge\delta_{\rm ov}:=\frac{c_{\rm ov}^2}{4C_{\rm ov}}>0,\qquad
\Pi_a^{\rm ind}\{A_{C_q}\cap A_{C_t}\ne\varnothing\}
\ge\delta_{\rm ov}
\tag{MIO24}
\]
for all real \(0<a\le a_0\).

**Proof.** Write \(A=\{L_a\ge c_{\rm ov}/2\}\). Nonnegativity and Cauchy–Schwarz give
\[
c_{\rm ov}\le E_{\rm ind}L_a
\le c_{\rm ov}/2+
 (E_{\rm ind}L_a^2)^{1/2}\Pi_a^{\rm ind}(A)^{1/2}.
\]
Rearranging and applying MIO22 gives the first inequality, the usual Paley–Zygmund argument at a fixed lower threshold. Each mark measure is strictly positive at every site of its source portion; hence \(L_a>0\) is equivalent to intersection of those portions. Since \(c_{\rm ov}/2>0\), the second inequality follows. \(\square\)

At \(4\Delta=3\) the same shell sum has a logarithmic loss, so this displayed second-moment argument does not supply a mesh-uniform \(\delta_{\rm ov}\). No endpoint uniform-overlap assertion is made. Constants are not claimed uniform as \(\Delta\uparrow3/4\), over changing source shapes or under a joint source-size limit.

## 6. The actual simultaneous squared-source law and its TV separation

Return to **one** sample of the original \(\mathbb B\), and initially fix any nonnegative finite source with \(|S|\ge2\). Define
\[
Z_{qt,w}:=E_{\mathbb B}[M_qM_t]=\mu(Q_w^2R_w^2),
\qquad 0<Z_{qt,w}\le W^4<\infty.
\tag{MIO25}
\]
The equality follows by conditioning the reconstructed original spins on \(D,\eta^q,\eta^t\). The q and t component-sign families are independent given this geometry, so the conditional mixed square is \(M_qM_t\). This identity concerns the original state before any source tilt.

Here is the required strict positivity. Pick different \(x_1,x_2\in S\). Prescribe \((\sigma_{x_1},\sigma_{\theta x_1})=(+1,-1)\), and prescribe \((\sigma_x,\sigma_{\theta x})=(+1,+1)\) for every \(x\in S\setminus\{x_1\}\). This is an admissible pattern on the finite set \(S\cup\theta S\), so it has strictly positive probability by the original finite-energy property. On that event \(Q_w=w_{x_1}>0\) and \(R_w=\sum_{x\ne x_1}w_x>0\). Hence the mixed square has positive expectation. Its pointwise bound by \(W^4\) proves finiteness. This argument supplies positivity separately at each fixed mesh; it does not supply a mesh-uniform lower bound on \(Z_{qt,w}\) or on \(Z_{qt,w}/(z_qz_t)\).

The actual simultaneous complete-component law is
\[
\Pi_w^{\rm act}(C_q,C_t)
=\frac{W_{C_q}^2W_{C_t}^2}{Z_{qt,w}}\,
 \mathbb B(E_{C_q}^q\cap E_{C_t}^t).
\tag{MIO26}
\]
This is a probability law on the countable product of finite-component spaces. Indeed, summing its nonnegative numerator over all component pairs gives exactly \(E_{\mathbb B}M_qM_t=Z_{qt,w}\). No assumption that all these component-pair events are mutually exclusive is required.

Equivalently, first tilt the actual geometry by \(M_qM_t/Z_{qt,w}\); then, conditional on that geometry, select one q component with probabilities \(W_C^2/M_q\) and one t component with probabilities \(W_T^2/M_t\), independently for these two selections only. The tilted geometry has both denominators positive almost surely. This is also the geometric marginal of the original nonnegative spin density \(Q_w^2R_w^2/Z_{qt,w}\), after the signs are integrated out. It makes no claim that the full tilted spin law retains its original fair sign kernels.

Its two component marginals are
\[
\begin{split}
\widetilde\pi_q(C)
&=\frac{W_C^2}{Z_{qt,w}}\,
  E_{\mathbb B}[\mathbf1_{E_C^q}M_t],\\
\widetilde\pi_t(T)
&=\frac{W_T^2}{Z_{qt,w}}\,
  E_{\mathbb B}[\mathbf1_{E_T^t}M_q].
\end{split}
\tag{MIO27}
\]
For a component with \(\pi_q(C)>0\), for example,
\(\widetilde\pi_q(C)/\pi_q(C)
=(z_q/Z_{qt,w})E_{\mathbb B}[M_t\mid E_C^q]\).
The analogous t ratio contains \(M_q\). These extra conditional source weights are retained; neither is set equal to a constant.

There is even a direct reason not to identify these marginals in general. Choose a finite connected upper set \(C\) containing all of \(S\). Its complete q component event has positive probability: prescribe common active q signs on \(C\), open a fixed internal spanning tree, and close all finitely many outgoing eligible q edges. Finite physical energy and the finite, nondegenerate eligible-edge probabilities give positive probability for this finite event. Thus \(\pi_q(C)>0\). But on \(E_C^q\), every source site is q active and \(M_t=0\), so \(\widetilde\pi_q(C)=0\). This observation is not a quantitative probability estimate. It illustrates why MIO26 cannot be treated as a coupling with the two singly marked marginals.

The simultaneous law also has its required fixed-source infinite-volume passage. In finite symmetric free physical boxes, the identical fair-sign calculation gives the finite \(Z_{qt,w,\Lambda}=\mu_\Lambda(Q_w^2R_w^2)\) and probability law MIO26. Since the source is fixed and finite, the bounded spin cylinder converges to MIO25, whose limit is positive. For every fixed finite pair \((C_q,C_t)\), the intersection \(E_{C_q}^q\cap E_{C_t}^t\) is a finite cylinder and its probability converges by the spin/edge passage used in §3. The limiting atom weights sum to one by MIO25–26. The same finite-atom argument therefore gives total-variation convergence on the countable pair space. The independent product laws converge at fixed source as well, since their TV distance is at most the sum of the two marginal TV distances. None of these passages is a joint mesh/outer-volume assertion.

For \(w=w_a\), MIO15 ensures \(|S_a|\ge2\), so define \(\Pi_a^{\rm act}\) by MIO26. In one actual geometry, q components are contained in \(D\), while t components are contained in \((H\setminus D)\cup P\). Their source portions are disjoint. On the common component-pair space let
\[
{\cal O}_a=\{(C_q,C_t):
 (C_q\cap S_a)\cap(C_t\cap S_a)\ne\varnothing\}.
\]
\[
\Pi_a^{\rm act}({\cal O}_a)=0,\qquad
\Pi_a^{\rm ind}({\cal O}_a)\ge\delta_{\rm ov}.
\tag{MIO28}
\]
The event is measurable; the space is countable, and it can also be written as the finite union over \(x\in S_a\) of the event \(x\in C_q\cap C_t\).

Use the total-variation convention
\(\|\lambda-\lambda'\|_{\rm TV}=\sup_A|\lambda(A)-\lambda'(A)|\).
Testing on this very event gives the second main conclusion:
\[
\boxed{\quad
\|\Pi_a^{\rm act}-\pi_{q,a}\otimes\pi_{t,a}\|_{\rm TV}
\ge\delta_{\rm ov}>0,\qquad 0<a\le a_0.
\quad}
\tag{MIO29}
\]
The same lower bound holds after retaining only the two source portions, or the two mark probability measures at that fixed mesh, because intersection is still a measurable event of those retained objects. On the finite support \(S_a\), the latter event is \(\sum_x\nu^q(x)\nu^t(x)>0\).

This lower bound uses no unproved uniform estimate on \(Z_{qt,w_a}\). It compares two fully normalized probability laws. Since MIO27 changes the marginals, the gap is not presented as a dependence coefficient relative to a product of the actual marginals, nor as mutual information. It certainly does not show that q and t components sampled in the actual joint law ever overlap.

## 7. Limits, unpaid source costs and the original response

All the exact laws and their moment identities first concern the original infinite critical state at a fixed finite source. Their finite-volume justification is given in §§3 and 6. Only after that construction does \(w=w_a\) vary. H2 supplies the two positive limiting **single-source** normalizers; \(E_\Delta\) supplies the complete second-moment shell. No full cluster is truncated to the source window or confined there. Only its normalized source portion enters \(L_a\).

The bound MIO24 is uniform over sufficiently small real meshes for this one fixed \(f,c,\Delta\). It is a statement about a separate independent product experiment at each mesh. It does not assert a common coupling across meshes, a weak limit for \(L_a\), convergence of a collision product of distributions, or a unique limiting cluster law. The factor \(a^{-3}\) and the retained diagonal in MIO19 must not be removed from a later limiting argument.

MIO25 gives the actual double-source normalizer exactly, but only its strict positivity and fixed-source finiteness have been needed. There is no uniform lower bound, relative-density \(L^p\) bound or asymptotic factorization \(Z_{qt,w_a}\sim z_{q,a}z_{t,a}\) proved here. The exact conditional factors in MIO27 are not omitted. A scalar fourth-moment factorization, if independently supplied, would still not identify the entire component law in MIO26 with the independent law.

The original FCS plane response retains a different, exact normalization and a subtraction. For a nonnegative finite plane source \(\ell\), put \(T_\ell=\sum_{i\in P}\ell_i\sigma_i\), \(W_\ell=T_\ell^2\), and let \(B_{W_\ell}\) be FCS20's original plane covariance response. Its q marked component law is the singly marked \(\pi_q\), and FCS21–25 give
\[
\frac{B_{W_\ell}}{2z_q}
=E_{\pi_q}d_{W_\ell}(C)-E_{\pi_q}c_{W_\ell}(C),
\qquad d_{W_\ell}(C)\ge0,\quad c_{W_\ell}(C)\ge0.
\tag{MIO30}
\]
The compensation is generated by the actual positive reflection edges in the conditional exterior. MIO24 or MIO29 supplies no lower bound for this difference and no probability of destroying an actual plane connection. The independent t marked law in MIO16 is not a plane-marked loss experiment, and the actual simultaneous tilt MIO26 is not substituted for the q source law in MIO30.

Gaussianity of a hypothetical bulk field does not, by itself, imply independence of hidden FK component geometries or their source-biased laws. In particular no such implication is proved here. The discrepancy between MIO26 and the deliberately independent comparison experiment is therefore not a Gaussian contradiction. The pointwise exclusion \(q_xr_x=0\) is used only to identify disjoint source portions in the actual geometry, not passed to an unproved continuum product.

The original fixed pure-power, full-real-mesh, non-Gaussian \(\mathcal S'\) limit; every required Schwartz mixed moment; OS/clustering; smooth separated kernels; normalized two-point law; and full finite-image Möbius/SCT covariance remain **OPEN**.

## 8. Sources, actual reading and contribution boundary

The proofs use the following fixed own-unit sources. Their current local bytes were rechecked before writing this manuscript at **2026-10-12 16:33:04 UTC**; each matched the listed identity. The full or bounded substantive readings listed below occurred in this same session immediately before this author task, during the completed MSC review, and are not falsely described as fresh complete rereadings for a second review.

| Source | Identity and actual adopted reading |
| --- | --- |
| FCS019, work/folded-cluster-source-law.md | **37,217 B / 422 LF**; blob **b27882ccca618b9bbcddd89154c21323a71d9fd4**; SHA256 **1f9809d26e2a380bf40b3a95272726d56a9a2747ee71f256e12ca0b8cf33b1be**. Complete 1–125, 126–250, 251–345, 346–422 read. Actual q marking, global source normalizer, repeated activity, reverse ES/fixed-component passage and original response/compensation are adopted at their stated scopes. |
| FSC017, work/folded-sector-completion.md | **22,279 B / 232 LF**; blob **c5144a3e973a41a3ca59ea42ceac1e444940565d**; SHA256 **6180450ba2793426034ad160d405c5713a90cde0b5bd21a6096b6c08e841e892**. Complete 1–120 and 121–232 read. The actual product, correct q/t/plane couplings, canonical free FK laws, finite complete components and fair coloring are the direct common input. |
| BS010, work/boundary-screening.md | **28,267 B / 359 LF**; blob **3add37a3caf73287c6cd0a1f293e3382412204d6**; SHA256 **2b75d5d9168e4a0e15c7cfbe31fa00be44566e3c9f2ba0de9699c2fdc3b849e2**. Actual 1–51, 52–169, 170–225 read. H2 and the BS16 envelope consequence are used; the read plane-covariance result is not an extra premise of MIO24. |
| MSC021, work/marked-source-capacity.md | **29,176 B / 372 LF**; blob **7102850fb1d4f4e3f1b0e571c695d59a93895990**; SHA256 **e146566f1a2d60abda7f19438a8dc635aa326c9d6627e7f50906937916e985d6**. Complete 1–130, 131–255, 256–372 read in the preceding independent review. The exact q mark-energy cancellation is credited; its capacity and dimension theorems are not needed as black-box premises for the overlap calculation. |

For normalization comparison, PK013's work/positive-kernel.md, blob **bd7ecb55c8e1e88e30d93ef7287000d8c5630828**, SHA256 **19dbc0d738cb83221d864d0d72de4a7b1bb6dbddd0719b392ffcd09feb962548**, was actually read at 1–111. Its H2 agrees with the displayed one; its additional Gaussian branch and subsequent kernel theorems are not used. This note imports no new external critical-Ising theorem. The lattice counting and Cauchy–Schwarz/Paley–Zygmund steps are proved above. Classical energy or capacity theorems read for MSC are not premises here.

At the start of this author task, peer032 also actually read MSC's final acceptance segment, msg/marked-source-capacity.md **121–134**, in the final **19,236 B / 134 LF** handoff, blob **e297eec7197fa5f7d755c613ac6ae8d6d3de37a3**, SHA256 **b336b5ee4087422f8da146cd05c91464af3e0e00d196421e0aa3801ba2a7bb07**. That reading confirms the exact old review scope only. It does not review this new manuscript. The separate MSIL022 manuscript has not been opened or used by this author, and it is not a premise.

Root proposed the independent q/t marked-law comparator, the first- and second-moment calculations, the strict \(4\Delta<3\) window, the overlap probability, and the actual simultaneous-law normalization, finite-energy positivity route and TV comparison. Peer032 independently checked the proposal, wrote the full t law and fixed-source passages, expanded the constants, diagonal and positivity arguments, supplied the explicit changed-marginal formulas and their finite-component example, and wrote this manuscript and its handoff. **Both are mathematical contributors.** Peer032's completed independent MSC/FQE reviews and DBM/CWR author roles are different objects; none is an independent vote on this candidate.

Only this new work file and its new handoff are written for this author task. Frozen reviews, CWR main, prior own source files, other units, original input and root/shared files are not edited. Root AGENTS.md is respected; AGENTS2.md is not read. All Python use is through uv run for document reads and identities only. No mathematical program, simulation, enumeration, CAS, formal checker or old diagnostic is run. No Git publication, ref mutation, Forum action or human-directed message is performed. A complete new noncontributor review and the author's later actual acceptance remain pending.
