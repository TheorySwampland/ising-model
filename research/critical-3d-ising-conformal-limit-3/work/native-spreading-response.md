# Native exterior-loop attachment

Date: 2026-10-12. Batch baseline: `10ca00b7`. The [entry](../ENTRY.md) was reread in full. This note gives a probabilistic attachment mechanism in the original native parity law. A local plaquette move can merge an arbitrarily large pre-existing exterior even component at a cost independent of its size. For an appropriate finite family of such moves, conditioning on the actual parity fibre gives independent Bernoulli attachments and a capacity lower bound with no exponential cost in the number of moves.

The mechanism does not prove that exterior components with the required macroscopic capacity occur with positive probability. That is the remaining input, stated below. The positive-amplitude branch is not excluded.

## Original law and one exposed plaquette

First take a finite free subgraph \(H\subset\mathbb Z^3\), with the original homogeneous coupling \(\beta_c\), and put \(t=\tanh\beta_c\). For a nonzero nonnegative source \(w\), let \(V_w=E_H(\sum_xw_x\sigma_x)^2\) and let \(Y_H\) be the even-parity partition polynomial. The full parity configuration \(\eta\), together with its ordered source marks, has the exact native law

\[
 Q_w(a,b,\eta)=\frac{w_aw_b t^{|\eta|}}{V_wY_H},
 \qquad \partial\eta=\{a\}\mathbin\triangle\{b\}.
 \tag{1}
\]

The native vertex set \(S\) is the odd-edge component containing the marks. When the marks coincide, that marked vertex is retained even if isolated. The factor \(G_H(a,b)\) in the original mark law has canceled its matching sourced-parity normalizer in (1); neither factor was discarded separately.

Fix an oriented plaquette with successive vertices \(u,v,q,p\). Its anchor is \(uv\), and its opposite edge is \(pq\). Consider the event

\[
 E_P=\{uv\in\eta,\ u,v\in S,\ p,q\notin S\}.
 \tag{2}
\]

Both crossing edges \(up,vq\) then have zero parity. Let \(T_P\) be the union of the exterior odd components containing \(p\) and \(q\), including isolated vertices. Toggle the four edges of \(P\), writing \(\Phi_P\eta=\eta\triangle P\). On (2),

\[
 \boxed{S(\Phi_P\eta)=S(\eta)\cup T_P(\eta),\qquad
 \frac{Q_w(a,b,\Phi_P\eta)}{Q_w(a,b,\eta)}
 =t^{2-2\eta(pq)}\in\{t^2,1\}.}
 \tag{3}
\]

If \(pq\) is absent, the new three-edge detour replaces the removed anchor and joins the two exterior components. If \(pq\) is present, its exterior component has even degree at every vertex. An edge in a finite even component is not a bridge. Removing \(pq\) therefore leaves an alternate \(p\)-to-\(q\) path, which, together with the two new crossing edges, replaces the anchor and attaches the entire exterior component. These arguments also show that every old native vertex remains in the marked component. No other odd component is reached.

Thus attaching a pre-existing large exterior component need not pay the cost of constructing a large loop. This is more specific than the general length-paid toggle inequality in [native Coulomb geometry](native-coulomb-geometry.md#what-a-local-loop-argument-must-pay).

For a finite deterministic observation set \(U\), use the actual covariance capacity

\[
 \operatorname{cap}_G(A)=
 \left[\inf_{\substack{\nu\ge0,\ \operatorname{supp}\nu\subseteq A\\\sum_x\nu_x=1}}
       \sum_{x,y}\nu_xG(x,y)\nu_y\right]^{-1},
 \qquad \operatorname{cap}_G(\varnothing)=0.
 \tag{4}
\]

Here \(G\) can be the unchanged full-space critical covariance, also while the parity experiment is finite. Since \(\Phi_P\) is an involution, (3) gives

\[
 \boxed{
 E_{Q_w}\!\left[\mathbf1_{E_P}
       \operatorname{cap}_G((S\cup T_P)\cap U)\right]
 \le t^{-2}E_{Q_w}\!\left[\mathbf1_{\Phi_PE_P}
       \operatorname{cap}_G(S\cap U)\right].}
 \tag{5}
\]

In particular, for \(h\ge0\),
\[
 Q_w(E_P,\operatorname{cap}_G(T_P\cap U)\ge h)
 \le t^{-2}Q_w(\operatorname{cap}_G(S\cap U)\ge h).
 \tag{6}
\]

### Adaptive selection retains its inverse load

For any finite plaquette family and nonnegative selection weights \(a(r,P)\) supported on \(E_P\), where \(r=(a,b,\eta)\) denotes the complete configuration, define

\[
 b(r)=\sum_P\mathbf1_{\{\Phi_Pr\in E_P\}}a(\Phi_Pr,P).
 \tag{7}
\]

Changing variables separately for each fixed plaquette in (3) proves

\[
 \boxed{
 E\sum_Pa(r,P)\operatorname{cap}_G((S(r)\cup T_P(r))\cap U)
 \le t^{-2}E[b(r)\operatorname{cap}_G(S(r)\cap U)].}
 \tag{8}
\]

This formula pays reconstruction multiplicity exactly through \(b\). If \(b\le B\), the right side is at most \(Bt^{-2}E\operatorname{cap}_G(S\cap U)\). Choosing one eligible plaquette uniformly at each input gives forward weights summing to one, but does not imply \(b\le1\). No such adaptive multiplicity bound is assumed.

## An exact Bernoulli attachment fibre

Fix finitely many vertex-disjoint plaquettes \(P_i=(u_i,v_i,q_i,p_i,u_i)\), with their anchor orientations prescribed before sampling. Condition on the marks and all parity edges outside their union. Call this record \(\mathcal R\). On every feasible fibre, the parity constraint leaves exactly two complementary edge patterns on each square. Their weights factor over the squares. This is the exact disjoint-cycle orbit construction already proved in [full-current boundary source, Section 4](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/full-current-boundary-source.md#4-disjoint-plaquette-orbit); the connectivity use below is additional.

If each square has a pattern in which both crossing edges are absent, that pattern is unique. Use these patterns to define the canonical reference \(\eta_0\) for the fibre. Let \(S_0\) be its native component. Require every anchor to be occupied in \(S_0\) and every \(p_i,q_i\) to lie outside \(S_0\). Let \(T_i\) be the union of the reference exterior components containing \(p_i,q_i\). The following are two sufficient, alternative geometric conditions:

* The sets \(T_i\) are pairwise disjoint.
* The occupied graph of \(S_0\) remains connected on all its vertices after deleting every anchor edge.

Let \(\mathcal A\) be the event that the canonical reference exists and satisfies these requirements and at least one of these conditions. It is an event of the conditioned record \(\mathcal R\); it does not select favourable sampled toggle outcomes. Define its full attachable set

\[
 B(\mathcal R)=S_0\cup\bigcup_iT_i.
 \tag{9}
\]

Put \(d_i=\eta_0(p_iq_i)\). Conditional on \(\mathcal R\), the bits \(I_i\) indicating a toggle away from \(\eta_0\) are independent and have the exact probabilities

\[
 \boxed{
 P(I_i=1\mid\mathcal R)
 =p_i=\frac{t^{2-2d_i}}{1+t^{2-2d_i}}
 \in\left\{\frac{t^2}{1+t^2},\frac12\right\},
 \qquad p_*:=\frac{t^2}{1+t^2}.}
 \tag{10}
\]

Under the first geometric condition, (3) applies simultaneously without changing another ear's exterior component. Every removed anchor has its own replacement, and

\[
 S=S_0\cup\bigcup_{i:I_i=1}T_i.
 \tag{11}
\]

Under the second condition, the surviving reference core remains connected for every choice of the bits. An exterior reference component \(C\) is attached if some selected ear is incident to it. To check that all of \(C\) remains attached even when several opposite edges are deleted, consider the components left after these deletions. Every resulting piece contains an endpoint of a deleted edge; otherwise it would already have been disconnected in \(C\). Each such endpoint has a new crossing edge directly to the surviving core. If no opposite edge of \(C\) was deleted, any selected incident crossing attaches the unchanged component. Empty-opposite ears attach both their endpoint components as well. Hence in this case

\[
 S=S_0\cup
 \bigcup_{C:\,\exists i\text{ incident to }C,\ I_i=1}C.
 \tag{12}
\]

The inclusion probability of a component in (12) is
\(1-\prod_{i\text{ incident to }C}(1-p_i)\ge p_*\).
In both cases every vertex of \(B\) has conditional native inclusion probability at least \(p_*\), and no vertex outside \(B\) is included. The second case does not assert independent inclusion of different exterior components.

## Capacity survives this thinning

The following elementary lemma applies to the actual positive kernel \(G\). Let a random subset \(Z\subseteq B\) of a deterministic finite set satisfy \(P(x\in Z)=q_x\ge p>0\) for every \(x\in B\). Then

\[
 \boxed{E\operatorname{cap}_G(Z)\ge p\operatorname{cap}_G(B).}
 \tag{13}
\]

Choose an equilibrium probability charge \(\nu\) on \(B\) and use the unnormalized random charge
\(\mu_x=\nu_x\mathbf1_{\{x\in Z\}}/q_x\).
Its expected mass is one. Since \(G(x,y)\ge0\) and
\(P(x,y\in Z)\le\min(q_x,q_y)\),

\[
 E(\mu G\mu)
 \le p^{-1}\nu G\nu.
 \tag{14}
\]

For every realization, homogeneity of (4) gives
\((\sum_x\mu_x)^2\le\operatorname{cap}_G(Z)\,\mu G\mu\),
with zero on both sides when \(Z\) is empty. Cauchy–Schwarz after averaging proves (13). No independence of vertex or component selection is needed.

Apply this lemma conditionally to (11) or (12), after intersection with any finite deterministic \(U\). On \(\mathcal A\),

\[
 \boxed{
 E[\operatorname{cap}_G(S\cap U)\mid\mathcal R]
 \ge p_*\operatorname{cap}_G(B(\mathcal R)\cap U).}
 \tag{15}
\]

Capacity is monotone and \(S\subseteq B\). Consequently, when the capacity on the right is positive,

\[
 \boxed{
 P\!\left(\operatorname{cap}_G(S\cap U)
       \ge\frac{p_*}{2}\operatorname{cap}_G(B\cap U)
       \ \middle|\ \mathcal R\right)
 \ge\frac{p_*}{2-p_*}.}
 \tag{16}
\]

Indeed an \([0,1]\)-valued random variable with mean at least \(p_*\) has probability at least \(p_* /(2-p_*)\) of being at least \(p_*/2\). If every opposite edge is occupied in the reference, \(p_*=1/2\) can be used in (15)–(16): at least one quarter of the full capacity survives with conditional probability at least one third.

These are genuine probability and expectation estimates in the original native law, retaining its marks and normalizer. The constants do not deteriorate with the number of plaquettes, the diameter of an exterior component, or the number of its occupied edges. Neither a typical fibre nor an adaptive choice of the entire plaquette family has been assumed.

## Critical passage and the positive-amplitude branch

At each fixed source scale, keep the source, observation set and plaquette family finite while taking the actual free outer boxes to infinity. The adopted [native localization theorem](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/native-component-finite-volume-localization.md#4-a-uniform-critical-escape-estimate-without-a-critical-exponent) supplies the local parity limit and finiteness of every fixed-source native component. In particular, take coincident marks at any given vertex: the vacuum parity component there is finite almost surely. Countability gives this simultaneously at all vertices.

For fixed distinct marks, toggling a deterministic finite path between them identifies the sourced and vacuum parity sectors with density ratios bounded above and below by fixed powers of \(t\). A finite path toggle can merge only finitely many finite vacuum components. Thus every odd component rooted at the finitely many plaquette vertices is finite also in the sourced law. This also holds after any of the finitely many plaquette toggles.

Consequently the finite complete records determining the canonical reference, \(\mathcal A\), and \(B\cap U\) can be exhausted by local records. The probabilities of each record converge, and their limiting masses exhaust one. This gives the needed complete-record convergence. Since \(U\) is fixed and finite, \(\operatorname{cap}_G(A)\le |U|\) for \(A\subseteq U\), using the positive diagonal and nonnegative kernel. Bounded convergence passes (5), (8) for bounded finite selections, and (15)–(16). The finite source-pair average is retained throughout. Only afterwards may the source scale and the deterministic family grow.

Now assume the conditional alternative \(A_c>0\) from [native momentum response](native-momentum-response.md) and [classical field limit](classical-field-limit.md). For the original fixed positive smooth source \(w_{N,x}=f(x/N)\), let \(U_N\) be a fixed inner positive plateau and

\[
 \delta_N=-\frac{\kappa_4(M_N)}{2V_N^2}\longrightarrow0.
 \tag{17}
\]

The inherited native capacity theorem, evaluated with the Coulomb potential as in [native Coulomb geometry, equation (4)](native-coulomb-geometry.md#actual-capacity-in-the-positive-amplitude-branch), gives

\[
 E_{Q_{w_N}}\operatorname{cap}_G(S\cap U_N)
 \le C_f\delta_NN.
 \tag{18}
\]

For every finite deterministic plaquette family at scale \(N\), (15) therefore proves the new restriction

\[
 \boxed{
 E_{Q_{w_N}}\!\left[\mathbf1_{\mathcal A}
       \operatorname{cap}_G(B(\mathcal R)\cap U_N)\right]
 \le C_f p_*^{-1}\delta_NN.}
 \tag{19}
\]

For each fixed \(c>0\), this implies
\[
 Q_{w_N}(\mathcal A,\operatorname{cap}_G(B\cap U_N)\ge cN)
 \le\frac{C_f}{cp_*}\delta_N\longrightarrow0.
 \tag{20}
\]

Conversely, a deterministic family for which the event on the left has probability bounded below by a positive constant would, through (16), yield the missing positive-probability order-\(N\) native capacity and contradict \(A_c>0\). Equation (8) gives another sufficient route through a bounded inverse-load adaptive selector.

No lower bound for that event is proved here. Conditional on the original complete native record, the untouched exterior parity is the actual sourceless law on the induced complement, with its own normalizer. Bulk Coulomb covariance and augmented-current visit identities do not supply a lower capacity bound for its single-parity components adjacent to the native graph. Replacing these components by augmented components would change precisely the random geometry used in (3), (11) and (12).

The other exploration in this batch likewise did not establish a source-scale continuation law for a native backbone. Its actual exit point uses an edge-depleted source potential, whereas the existing simultaneous hole transfer controls diffuse block quadratic forms after vertex deletion. Averaging over first-exit flux is already treated in [remote deletion and prefix variation](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/remote-deletion-prefix-variation.md#6-separated-scale-consequence-and-the-remaining-history-obstruction): its exact background comparison retains the near-history survival denominator. No new control of that denominator or deterministic free-boundary upper comparison was obtained. The new result here is the paid local merger and the exact conditional capacity thinning, not a resolution of that continuation gap or of the full research problem.
