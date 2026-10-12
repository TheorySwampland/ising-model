# Adaptive native loop geometry

Date: 2026-10-12. Batch baseline: \(\texttt{370ae505}\). The [entry](../ENTRY.md) was reread in full. This note makes the hidden-square construction into an exact conditional percolation experiment and obtains probability bounds for its adaptive exploration hull. There is no geometric admissibility event and no prescribed anchor that must belong to the native component.

Let \(B_k\) be the union of reference parity components reachable from the reference native component using at most \(k\) hidden squares, allowing every possible activation. On the \(A_c>0\) branch, the original native law satisfies

\[
 \boxed{
 E\operatorname{cap}_G(B_k\cap U_N)
 \le C_f p^{-k}\delta_NN,\qquad
 E|B_k\cap I_N|
 \le C_{f,L}p^{-k}N^2\sqrt{\delta_N},
 \quad p=\frac{\tanh^2\beta_c}{1+\tanh^2\beta_c}.}
 \tag{1}
\]

Here \(U_N\) is the usual fixed inner source plateau, \(I_N\) is a fixed macroscopic observation cube, and \(\delta_N\to0\) is the original normalized fourth deficit. The bounds apply to arbitrary finite edge-disjoint square packings, including squares sharing corners and families prescribed from the source marks. They control a diverging number of adaptive attachment generations, without a restriction on the number of contacts examined.

These are upper restrictions on actual adaptive geometry. No positive-probability macroscopic capacity lower bound is established.

There is also a full-record law consequence: an independent original augmented probe hits \(B_k\) with probability at most \(p^{-k}(2\delta_N-\delta_N^2)\). This is exactly the total-variation cost of replacing that probe by its correctly normalized law in the complement of the adaptive hull, while retaining the original coarsened record.

## Exact conditional hypergraph

First work on a finite free graph \(H\subset\mathbb Z^3\), with every present coupling equal to \(\beta_c\). Put \(t=\tanh\beta_c\), let \(Y_H\) be its even-parity partition polynomial, and let \(w\ge0\) be the original nonzero source. The full marked parity law is

\[
 Q_w(a,b,\eta)=
 \frac{w_aw_b t^{|\eta|}}{V_wY_H}
 \mathbf1_{\{\partial\eta=\{a\}\triangle\{b\}\}},
 \qquad V_w=E_H\left(\sum_xw_x\sigma_x\right)^2.
 \tag{2}
\]

Both physical marks remain present when they coincide.

Given the marks, prescribe a finite family \(\mathcal P\) of edge-disjoint elementary squares. Squares may share vertices. The family does not inspect the sampled parity graph. Condition first on the marks, all parity edges outside these squares, and each square's internal boundary

\[
 b_P=\partial(\eta\cap P).
 \tag{3}
\]

Exposing (3) is essential when squares share corners: it retains the contributions of individual squares to the global source constraint. For every feasible record, each square has exactly two complementary patterns with that boundary. Their probabilities factor over squares, since their edge sets are disjoint and switching either pattern by the full square changes no boundary.

Hide the bit of each square for which \(b_P\) consists of two adjacent vertices. Reveal the patterns of all other squares. Call the resulting coarsened record \(\mathcal R\). A hidden square has a unique one-edge pattern joining its adjacent boundary vertices and a complementary three-edge detour. Define \(\eta_0(\mathcal R)\) by setting every hidden square to its one-edge pattern and keeping all revealed edges. Its boundary is still the original pair of physical marks.

Conditional on \(\mathcal R\), the hidden activation bits \(I_P\), with one indicating the three-edge pattern, are exactly independent, with

\[
 \boxed{P(I_P=1\mid\mathcal R)=p=\frac{t^3}{t+t^3}
 =\frac{t^2}{1+t^2}.}
 \tag{4}
\]

The denominator \(V_wY_H\), the source coefficients, and the conditioned outside-parity factor cancel only within this same fibre. The distribution of \(\mathcal R\) itself retains all integrated factors. It is not a fresh vacuum law.

Every reference component of \(\eta_0\) remains connected after any set of activations. Indeed each removed one-edge anchor has its own three-edge replacement joining its endpoints. Different replacements have disjoint edge sets even when their squares meet at corners. Thus every old reference path can be replaced by an actual path. All four vertices of an activated square are connected by its detour.

Contract each complete reference component, including isolated vertices, to a quotient vertex. A hidden square becomes a hyperedge joining the reference components of its four corners. Since its anchor already joins two corners, this hyperedge has at most three distinct quotient vertices. Let \(S_0\) be the reference component containing the source marks.

Then, for every bit configuration,

\[
 \boxed{
 S(\eta)=
 \bigcup\{\text{reference components in the root cluster of }S_0
          \text{ using the active hyperedges}\}.}
 \tag{5}
\]

This is equality, not just a comparison. Reference components survive; an active square connects exactly its incident components; and every actual edge outside the activated squares already belongs to a reference component. Formula (5) also covers a coincident isolated mark.

The disjoint-cycle conditional product mechanism is inherited from [full-current boundary source](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/full-current-boundary-source.md#4-disjoint-plaquette-orbit). The preceding [attachment note](native-spreading-response.md) used it on an admissible fixed family of exposed ears. Here the one-edge reference preserves every component, so all hidden squares are incorporated into one conditional hypergraph without a geometric validity event or an adaptive preimage count.

## The full adaptive hull

In the unthinned quotient hypergraph, give every hidden hyperedge cost one. Define

\[
 B_k(\mathcal R)=
 \bigcup\{C:\text{the quotient distance from }S_0\text{ to }C
                 \text{ is at most }k\},\qquad k\ge0.
 \tag{6}
\]

In particular \(B_0=S_0\). The definition allows every possible attachment through those squares and reads only \(\mathcal R\). It does not follow just the activated cluster in (5).

For each reference component at distance at most \(k\), choose a shortest quotient path using a fixed deterministic order. It uses at most \(k\) distinct hidden bits. If all these bits are active, the entire component is native. Independence in (4) therefore gives, simultaneously as a statement about each vertex,

\[
 \boxed{P(x\in S\mid\mathcal R)\ge p^k
 \quad\text{for every }x\in B_k(\mathcal R).}
 \tag{7}
\]

No independence of different vertex-inclusion events is asserted.

For the actual covariance capacity \(\operatorname{cap}_G\), the positive-kernel thinning lemma from [native spreading response](native-spreading-response.md#capacity-survives-this-thinning) applies conditionally to
\(Z=S\cap B_k\cap U\), where \(U\) is any finite deterministic observation set. It gives

\[
 \boxed{
 E[\operatorname{cap}_G(S\cap U)\mid\mathcal R]
 \ge p^k\operatorname{cap}_G(B_k\cap U).}
 \tag{8}
\]

For completeness, choose an equilibrium charge \(\nu\) on \(B_k\cap U\), and put
\(\mu_x=\nu_x\mathbf1_{\{x\in S\}}/P(x\in S\mid\mathcal R)\).
Its conditional expected mass is one, while its expected \(G\)-energy is at most \(p^{-k}\nu G\nu\), because joint inclusion is at most either marginal and \(G\ge0\). Apply Cauchy–Schwarz to
\((\sum\mu)^2\le\operatorname{cap}_G(Z)\mu G\mu\).
This proves (8) without any component-independence assumption.

The same inclusion estimate, summed over vertices, gives

\[
 E[|S\cap I|\mid\mathcal R]\ge p^k|B_k\cap I|
 \tag{9}
\]

for every deterministic observation set \(I\).

Both (8) and (9) apply to a hull found by any adaptive exploration rule whose discovered reference components have quotient distance at most \(k\). Such a discovered set is contained in \(B_k\), even if the rule reads hidden bits while deciding where to search next. The theorem controls the full set of possible discoveries before choosing a rule.

## Actual critical probability bound

At fixed source scale and fixed finite packing, first exhaust the original free graph. The local parity law converges. Every fixed-root vacuum parity component is finite by the inherited localization theorem applied with coincident marks. A finite deterministic source-path toggle transfers this finiteness to all fixed-root components in a pair-source law, with bounded density ratios at the fixed marks.

Only finitely many square edges are changed when forming \(\eta_0\), so its components rooted at the marks and square corners are also finite. Complete finite records for these components, together with the finitely many square data, therefore exhaust their limiting probability. Each record is locally determined. This passes the conditional product construction, the quotient-cluster identity and the bounded observations in (8)–(9) to the prescribed critical state. Conditional identities against outside cylinder tests pass first; the monotone-class theorem retains the full coarsened record. No probability law on a random reference complement is replaced.

Now take the original fixed smooth source \(w_{N,x}=f(x/N)\). On \(A_c>0\), define

\[
 \delta_N=-\frac{\kappa_4(M_N)}{2V_N^2}\longrightarrow0.
 \tag{10}
\]

The inherited bounds used here are

\[
 E\operatorname{cap}_G(S\cap U_N)\le C_f\delta_NN,\qquad
 E|S\cap I_N|\le C_{f,L}N^2\sqrt{\delta_N}.
 \tag{11}
\]

The first is [the actual Coulomb capacity bound](native-coulomb-geometry.md#actual-capacity-in-the-positive-amplitude-branch); the second is [the native–augmented mass estimate at the Coulomb endpoint](collective-shape-response.md#native-thermal-scale-at-the-coulomb-endpoint). Both refer to the unchanged original native law. Averaging (8)–(9) proves (1).

In particular, uniformly in the finite packing and integer \(k\ge0\),

\[
 \boxed{
 \begin{aligned}
 Q_{w_N}(\operatorname{cap}_G(B_k\cap U_N)\ge cN)
 &\le \min\{1,C_f c^{-1}\delta_Np^{-k}\},\\
 Q_{w_N}(|B_k\cap I_N|\ge cN^2)
 &\le \min\{1,C_{f,L}c^{-1}\sqrt{\delta_N}p^{-k}\}.
 \end{aligned}}
 \tag{12}
\]

For \(0<\theta<1\), set

\[
 k_N=\left\lfloor
 \frac{\theta\log(1/\delta_N)}{\log(1/p)}
 \right\rfloor.
 \tag{13}
\]

Then \(k_N\to\infty\), and the first probability in (12) is at most
\(C_fc^{-1}\delta_N^{1-\theta}\to0\).
If \(0<\theta<1/2\), the second is at most
\(C_{f,L}c^{-1}\delta_N^{1/2-\theta}\to0\).
Thus a diverging number of possible adaptive attachment generations still has submacroscopic capacity, and through the stated smaller depth has \(o(N^2)\) mass in probability.

The depth in (13) is measured in the reference hypergraph. The inherited [native path-capacity bound](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/native-path-capacity-anchor.md#6-conditional-power-envelope-improvement) gives \(\delta_N\ge c_f/\log(2+N)\) on the Coulomb branch. Hence this certified depth is at most \(O(\log\log N)\). No polynomial physical exploration distance follows from (13).

Equivalently, define the random distance to macroscopic capacity

\[
 D_N(c)=\inf\{k\ge0:\operatorname{cap}_G(B_k\cap U_N)\ge cN\},
 \qquad \inf\varnothing=\infty.
 \tag{14}
\]

The hulls increase with \(k\), so
\(Q_{w_N}(D_N(c)\le k)\le C_fc^{-1}\delta_Np^{-k}\).
This gives an actual exploration-distance lower bound in probability. It is not a claim that \(D_N(c)\) is finite.

## A bound at arbitrary depth for small packings

Let \(V_{\mathcal P}\) be the set of all distinct square vertices, with \(|V_{\mathcal P}|\le m\), prescribed from the marks before parity sampling. In the actual sampled configuration, let \(T_{\mathcal P}\) be the union of the unmarked odd components rooted at these vertices. Every reference component in \(B_\infty:=\bigcup_kB_k\), other than \(S_0\), meets a square vertex. Every reference component is contained in an actual component. Therefore, pathwise,

\[
 \boxed{B_\infty\subseteq S\cup T_{\mathcal P}.}
 \tag{15}
\]

Use capacity subadditivity, (11), and [the prescribed exterior-query probability theorem](native-loop-capacity.md#queries-prescribed-from-the-original-marks). For \(m\ge1\) and \(h>0\),

\[
 \boxed{
 Q_{w_N}(\operatorname{cap}_G(B_\infty\cap U_N)\ge h)
 \le\min\left\{1,\frac{C_f\delta_NN+Cm\log(2m)}h\right\}.}
 \tag{16}
\]

Thus \(m=o(N/\log N)\) excludes order-\(N\) capacity even at arbitrary exploration depth. For larger packings, (12) still controls a diverging depth without a query-count restriction. Equation (15) uses actual unmarked components; it never assigns a vacuum distribution to the canonical reference.

One may also hide squares with empty internal boundary, using the empty reference and the full-square activation. Those activations preserve every reference component and join up to four of them. Their independent probability is \(p_0=t^4/(1+t^4)\). Every statement above remains valid with \(p\) replaced by the smallest retained activation probability, in particular \(p_0\) if both types are hidden.

## An original probe after deleting the adaptive hull

This consequence is first finite and does not require \(A_c>0\). Take an independent full-domain augmented component \(K\) with the same original source \(w\): its source pair has the original \(w_aw_bG_H(a,b)/V_w\) law, and its component is formed from one sourced and one sourceless current on \(H\). Write \(\mathsf A_H\) for its complete record law.

Conditional on \((\mathcal R,K)\), the hidden bits still have the product law (4). On \(K\cap B_k\ne\varnothing\), choose the first vertex in that intersection using a fixed order. Its inclusion in \(S\) has conditional probability at least \(p^k\) by (7). Consequently the inherited [native–augmented collision comparison](../../critical-3d-ising-conformal-limit-2/msg/native-augmented-collision.md#physical-avoidance-and-collision) gives

\[
 \boxed{
 P(K\cap B_k\ne\varnothing)
 \le p^{-k}P(K\cap S\ne\varnothing)
 \le p^{-k}(2\delta_w-\delta_w^2),\qquad
 \delta_w=-\frac{\kappa_4(M_w)}{2V_w^2}.}
 \tag{17}
\]

The source pair of the fresh probe has not been replaced by a root at the selected hit. The selected vertex is used only inside the conditional proof.

To identify the law meaning of (17), let \(A\subseteq H\) be any deterministic finite hole and \(D=H\setminus A\). Use the actual restricted source and variance \(V_D\) in the augmented law \(\mathsf A_D\). The inherited complete-record factorization does not require \(A\) itself to be native. With \(Z_U\) the sourceless integer-current partition function, put

\[
 a_A(K)=
 \frac{Z_{H\setminus K}/Z_H}{Z_{D\setminus K}/Z_D}\le1.
\]

For every complete inside record \(r_K\), the same factorization as in [native–augmented collision, (5)–(6)](../../critical-3d-ising-conformal-limit-2/msg/native-augmented-collision.md#complete-record-factorization) is

\[
 \mathsf A_H(r_K)=\frac{V_D}{V_w}a_A(K)^2\mathsf A_D(r_K)
 \le\mathsf A_D(r_K).
 \tag{18}
\]

Thus, with the probability convention for total variation,

\[
 \|\mathsf A_H-\mathsf A_D\|_{\rm TV}
 =P_{\mathsf A_H}(K\cap A\ne\varnothing),\qquad
 1-\frac{V_D}{V_w}
 \le P_{\mathsf A_H}(K\cap A\ne\varnothing).
 \tag{19}
\]

If \(V_D=0\), use the cemetery record: every positive-source mark lies in the hole, both right-side quantities are one, and the same statements hold.

Now apply (19) to \(A=B_k(\mathcal R)\), retaining the induced original law of \(\mathcal R\). Disintegration of total variation and (17) give

\[
 \boxed{
 \begin{aligned}
 \bigl\|\mathcal L(\mathcal R)\otimes\mathsf A_H
   -\mathcal L(\mathcal R)\mathsf A_{H\setminus B_k(\mathcal R)}
       \bigr\|_{\rm TV}
 &=P(K\cap B_k\ne\varnothing)\\
 &\le\min\{1,p^{-k}(2\delta_w-\delta_w^2)\},\\
 E\left[1-\frac{V_w(H\setminus B_k)}{V_w(H)}\right]
 &\le\min\{1,p^{-k}(2\delta_w-\delta_w^2)\}.
 \end{aligned}}
 \tag{20}
\]

This comparison retains the entire coarsened-record marginal and controls every bounded statistic of the coarsened and augmented records. Its deleted probe uses the actual surviving-source normalizer; no conditional reference block is treated as a vacuum sample.

At each fixed source scale and finite packing the hull is finite almost surely. The inherited full augmented-record localization and fixed-hole passage therefore extend (17)–(20) to the prescribed critical state, first for each finite hole and then by averaging the countable hole law. On \(A_c>0\), the depth (13) gives an \(O(\delta_N^{1-\theta})\) error for every \(0<\theta<1\). Thus the complete adaptive potential hull is a negligible hole for the original probe through this diverging depth, in addition to its capacity and mass bounds.

## Remaining spatial input

The conditional hypergraph and its reference geometry are fully specified by the original source experiment. The missing lower bound is now a statement about that actual random geometry, such as reaching macroscopic capacity with fewer attachment generations than (14) permits on the Gaussian branch. No such event has been proved.

The new free-boundary theorem \(\chi_\partial(r)=o(r)\) concerns flat free domains. Direct covariance Cauchy–Schwarz bounds the squared potential on an \(O(r^2)\)-site boundary patch by \(o(r)\), and its sum by \(o(r^{3/2})\) for a unit-variance root observable. This alone does not improve the existing tube contraction, whose longitudinal scale \(L\asymp r^2\) uses the smaller bulk sum \(O(r^2/L)\). No additional bulk-to-boundary decay or bound on the irregular canonical reference geometry was obtained from that surface theorem here.

The proved addition is the exact independent-hyperedge representation, the actual adaptive capacity, mass and distance bounds (12)–(16), and the full augmented-probe law comparison (20). They do not give a native capacity floor, exclude \(A_c>0\), or resolve the requested non-Gaussian conformal-limit problem.
