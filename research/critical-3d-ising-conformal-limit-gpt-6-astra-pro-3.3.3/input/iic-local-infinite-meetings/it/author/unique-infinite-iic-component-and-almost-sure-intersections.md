# The original current IIC: one infinite component and almost-sure independent intersections

IT-v1. Foundation author continuation, 2026-10-09 UTC. This manuscript concerns the original critical nearest-neighbor zero-field Ising currents on \(\mathbb Z^3\). It is an author-frozen candidate for a separate complete nonauthor review. Root posed the question and supplied no proof step or repair. Existing CK, DV, EH, BI and Panis inputs retain their authorship and scope.

## 1. Laws and conclusions

Write \(\mathbb E^3\) for the unoriented nearest-neighbor edges, \(\Lambda_L=[-L,L]^3\cap\mathbb Z^3\), and \(\Omega=\mathbb N^{\mathbb E^3}\) with its count-product sigma-field. A current's positive support consists of edges with strictly positive integer count. All cluster statements below refer to vertices in the positive support, including an isolated marked vertex when appropriate. For a deterministic root \(a\), the actual Panis law is
\[
 \mathsf I^a=P_{\beta_c}^{a\infty,\varnothing}
 =P^{a\infty}\otimes P_{\beta_c}^{\varnothing},
 \qquad C_a=C_{n_1+n_2}(a).
 \tag{IT1}
\]
It is the local far-endpoint limit of the infinite-volume free law \(P_{\beta_c}^{ab,\varnothing}\) as \(|b|\to\infty\). This is not a finite-graph odd-source normalization. The product and its local limit preserve the independent vacuum color. For two deterministic roots, including \(a=c\), use two independent experiments
\[
 \mathsf J^{a,c}=\mathsf I^a\otimes\mathsf I^c,
 \qquad C=C_{n_1+n_2}(a),\quad C'=C_{n_3+n_4}(c).
 \tag{IT2}
\]
In particular the vacua \(n_2,n_4\) are independent and are not identified.

The conclusions are: (i) under IT1 the entire positive union has exactly one infinite component, namely \(C_a\); (ii) the spatial tail of the finite-color Panis IIC product is trivial; (iii) under IT2,
\[
 \boxed{\ \mathsf J^{a,c}(|C\cap C'|=\infty)=1
       \quad\text{for every fixed }a,c\in\mathbb Z^3.\ }
 \tag{IT3}
\]
The first conclusion composes the already proved exterior kernel and arbitrary-deletion vacuum finiteness. The second is a consequence of the primary mixing theorem whose exact hypotheses are checked below. The third combines them with the existing BI probability lower bound. The finite-deletion graph argument between the second and third steps uses all surviving infinite branches; it assumes no one-endedness.

## 2. What the existing exterior theorem actually conditions on

For each deterministic retained graph \(H\subset\mathbb Z^3\), let \(Q_H^\varnothing\) be the canonical free critical vacuum current kernel and \(K_H=(Q_H^\varnothing)^{\otimes2}\). CK supplies its Borel dependence on the retained mask, and DV proves
\[
 K_H(\text{every positive-union component is finite})=1
       \quad\text{for every deterministic }H.
 \tag{IT4}
\]
The assertion is separate for each \(H\); it does not require one simultaneous coupling over uncountably many deleted graphs. Finiteness is a Borel event: each fixed vertex is in an infinite component exactly when it has a positive finite path out of every finite cube, and there are countably many vertices. Zero extension on absent edges treats removed vertices as isolated vertices without changing this event.

Set \(H_a=\mathbb Z^3\setminus C_a\), with all induced retained edges, and erase the original two sampled currents outside their restrictions to \(H_a\). Denote these arrays by \(n_1^{\rm out},n_2^{\rm out}\). CK17 gives the actual conditional law given the complete vertex mask \(C_a\). EH2 further gives the same law conditionally on
\[
 Y_a=(C_a,n_1^{\rm in},n_2^{\rm in}),\qquad
 \mathcal L_{\mathsf I^a}(n_1^{\rm out},n_2^{\rm out}\mid Y_a)=K_{H_a}.
 \tag{IT5}
\]
Translation carries their root-zero statements to every fixed \(a\). These are full conditional laws of already sampled currents, not fresh spin kernels and not conditioning ordinary full-lattice vacua on infinitely many zero edges. CK17 alone is sufficient for the next deduction; EH2 records a legitimate larger conditioning field.

Apply IT4 to the Borel kernel in IT5. For every bounded nonnegative measurable \(h(Y_a)\),
\[
 E_{\mathsf I^a}\!\left[h(Y_a)
    1_{\{\text{an exterior component is infinite}\}}\right]
 =E_{\mathsf I^a}\!\left[h(Y_a)
    K_{H_a}(\text{an infinite component})\right]=0.
 \tag{IT6}
\]
Every positive edge crossing from \(C_a\) to its complement has count zero in both colors by the definition of a complete union component. Thus all components other than \(C_a\) are precisely exterior components. Finally \(C_a\) is infinite almost surely. Indeed, local star convergence from the far-endpoint law gives \(\partial n_1=\{a\}\) at all finite vertices simultaneously; local finite degree and a countable intersection justify this assertion. If the sourced-color component of \(a\) were finite, the sum of its count-degrees would be both even, by the handshake identity, and odd, by the singleton source, a contradiction. Adding \(n_2\) preserves that infinite component. Equivalently this is Panis Theorem 3.1(3.3). Together with IT6 this proves conclusion (i).

The existence of this unique infinite component has not established tail triviality. Nor would survival of a component under a finite change establish a zero-one law. The next section supplies the separate input actually needed.

## 3. The exact primary mixing input and its IIC passage

The primary source is Romain Panis, *The incipient infinite cluster of the FK-Ising model in dimensions \(d\ge3\) and the susceptibility of the high-dimensional Ising model*, arXiv:2406.15243v2, version dated 27 November 2025, [versioned HTML](https://arxiv.org/html/2406.15243v2). We use Theorem 2.5 equation (2.8) and Theorem 3.1 equation (3.1). Its definitions (2.6)–(2.7) are independent products of infinite-volume free currents with finite sources. This is the original count law, not a law obtained by erasing source colors or merging vacua.

Here is its relevant contract in our notation. Fix \(d\ge3\), a finite number \(s\ge1\) of colors and \(1\le t\le s\). For every \(\epsilon>0\) and inner radius \(n\), there are \(N\ge n\) and a subcritical lower threshold \(\beta(\epsilon)<\beta_c\) such that for \(\beta\in[\beta(\epsilon),\beta_c]\), all \(x_i\in\Lambda_n\), all \(y_i\notin\Lambda_N\), every event \(E\) on all \(s\) colors' edges with both endpoints in \(\Lambda_n\), and every event \(F\) on all colors' edges with both endpoints outside \(\Lambda_N\),
\[
 \left|P_\beta^{x_1y_1,\ldots,x_ty_t,\varnothing,\ldots,\varnothing}(E\cap F)
 -P_\beta^{x_1y_1,\ldots}(E)P_\beta^{x_1y_1,\ldots}(F)\right|
 \le\epsilon.
 \tag{IT7}
\]
All constants and choices may depend on the fixed dimension, number of colors and inner radius; no rate in \(N\) is asserted. In particular \(\beta=\beta_c\) and \(d=3\) are within the theorem, without an additional decay assumption \(|x|G(x)\to0\). That latter condition appears only in the paper's discussion extending Proposition 3.3, and is not needed for Theorem 2.5. Its one-endedness statement is not used here.

For clarity about the primary proof checked, Section 5 begins with critical FK nonpercolation, uses regular scales and the concentration of its auxiliary source weights, and proves the dimension-three decoupling lemma before its final weighted factorization (5.28)–(5.29). The closing argument obtains (2.8) for the stated inner and outer events. This entire Section 5 and the Theorem 3.1 local-limit proof were read in this continuation. Their cited regular-scale/concentration and backbone results are used as primary theorem inputs, not represented as newly independently proved or newly fully read here. The source ledger records actual renderer ranges and cache hashes outside this packet.

Let \(\mu=P^{x_1\infty,\ldots,x_t\infty,\varnothing,\ldots,\varnothing}\) be the corresponding actual finite-color IIC law. Fix \(E\) and the \(N\) chosen in IT7. First let \(F\) be an exterior event depending on only finitely many edges. Theorem 3.1 applies separately to \(E,F,E\cap F\), all of which are local. Sending every \(|y_i|\to\infty\) at \(\beta_c\) gives the same inequality for \(\mu\).

Now let \(F\) be any event in the full exterior sigma-field \(\mathcal O_N\). The finite exterior-edge event algebra generates \(\mathcal O_N\). There exist events \(F_j\) in that algebra with \(\mu(F_j\mathbin\triangle F)\to0\), by finite-cylinder approximation (or conditional expectations and a fixed threshold). Since the covariance of \(1_E\) changes by at most twice this error, the identical \(\epsilon\) bound passes to \(F\). Thus
\[
 \sup_{F\in\mathcal O_N}
   |\mu(E\cap F)-\mu(E)\mu(F)|\le\epsilon.
 \tag{IT8}
\]
This passage does not exchange a nonlocal event with the far-source limit. It first passes fixed finite-coordinate events and then approximates under the already constructed limiting measure. Uniformity over finite exterior events in IT7 is the crucial property. Arbitrarily large integer counts cause no problem, since Theorem 3.1 covers local events in the count-product space.

Define the raw spatial tail \(\mathcal T=\bigcap_{N\ge1}\mathcal O_N\). For \(T\in\mathcal T\) and a fixed local \(E\), take \(n\) containing its edges and every fixed root. IT8 holds for \(T\) and arbitrary \(\epsilon>0\), hence \(\mu(E\cap T)=\mu(E)\mu(T)\). A monotone-class argument in \(E\) extends this equality to the full count-product sigma-field. Taking \(E=T\) gives
\[
 \mu(T)=\mu(T)^2,
 \qquad \mu(T)\in\{0,1\}.
 \tag{IT9}
\]
The completion of this raw tail is also trivial. We shall explicitly construct a raw tail representative rather than assume that an intersection of completed sigma-fields equals the completion of their intersection. This proves conclusion (ii). It applies in particular to \(s=4,t=2\), after permuting colors from \((a\infty,c\infty,\varnothing,\varnothing)\) into IT2. The product structure is preserved by finite-coordinate factorization and its unique local limit.

## 4. A tail representative that does not select an end

We use a deterministic graph fact. Let a locally finite graph on \(\mathbb Z^3\) have exactly one infinite connected component \(C\). For a finite vertex set \(K\), let \(D_K\) be the union of the vertex sets of **all** infinite components in the graph induced by \(K^c\). Then
\[
 D_K\subseteq C,
 \qquad |C\setminus D_K|<\infty.
 \tag{IT10}
\]
To prove it, deletion cannot turn an originally finite component into an infinite one. If \(C\cap K=\varnothing\), then \(C\) survives intact. Otherwise every component of \(C\setminus K\) has an original edge to \(C\cap K\): take a finite original path from one of its vertices to \(C\cap K\) and use its first entrance into \(K\). Local finiteness and finiteness of \(K\) imply only finitely many such components. The union of those that are finite is finite; adding \(C\cap K\) is still finite. At least one component remains infinite because \(C\) itself was infinite. This proves IT10. There may be several surviving infinite components; none is discarded.

For each experiment in IT2 and integer \(L\ge1\), let \(D_L,D'_L\) be these unions for \(K=\Lambda_L\), computed only from the positive edges with both endpoints outside \(\Lambda_L\). Membership of any specified vertex in \(D_L\) is measurable in \(\mathcal O_L\): it is the intersection, over larger finite cubes, of the events that a positive finite path in this outside graph reaches beyond that cube. Such events are countable unions of finite path events (and first exits can also be used). Therefore
\[
 A_L=\{|D_L\cap D'_L|=\infty\}\in\mathcal O_L.
 \tag{IT11}
\]
Both original experiments have unique infinite components on a common probability-one event by Section 2. On it, IT10 gives finite symmetric differences with the original \(C,C'\), for every \(L\) simultaneously. Removing a finite set cannot change whether their intersection is infinite. Consequently, if \(A=\{|C\cap C'|=\infty\}\),
\[
 1_A=1_{A_L}\quad\mathsf J^{a,c}\text{-almost surely for every }L,
 \qquad
 T_*:=\liminf_{L\to\infty}A_L\in\mathcal T,
 \qquad \mathsf J^{a,c}(A\mathbin\triangle T_*)=0.
 \tag{IT12}
\]
For raw tail measurability, fix \(m\); all \(A_L\), \(L\ge m\), belong to \(\mathcal O_m\), and deleting the finite initial segment does not change the liminf. Hence \(T_*\in\mathcal O_m\) for every \(m\). This explicit construction avoids any inference from a informal finite-modification slogan or from the infinite survival of a root. It also avoids assuming that the root still lies outside the removed cube.

## 5. Upgrading the existing positive probability

BI16, under exactly IT2, proves
\[
 \mathsf J^{a,c}(|C\cap C'|=\infty)\ge\tfrac14
 \quad\text{for every fixed }a,c.
 \tag{IT13}
\]
Its independent vacuum colors, squared-kernel second-moment estimate, critical bubble divergence and fixed-displacement translation-energy argument are unchanged. They are not reproved here. In particular this is not the event that two roots connect in the union of only two sourced colors.

IT9 and IT12 put the left side of IT13 in \(\{0,1\}\). Its positivity forces it to be one, proving IT3. No asymptotic interchange involving a moving root separation has been made. Coincident roots are allowed: the two IIC experiments remain independent, and the same proof yields infinitely many common vertices, not just the trivial common root.

As a literal conditional-probability consequence on the same probability space, for any sub-sigma-field \(\mathcal H\),
\[
 E_{\mathsf J^{a,c}}[1_A\mid\mathcal H]=1\quad\text{almost surely}.
 \tag{IT14}
\]
Thus this holds after any well-defined finite local history and after the admissible EH histories, including a.s. finite stops. It is a consequence of the already established probability-one event; it is not a new conditional-law resampling claim or a uniform bound for each null history. If \(\mathcal H\) already reveals the full root components, the event is already determined there. No positive finite-radius conditional meeting probability uniform in histories follows.

## 6. The original Gaussian reference and the remaining scale problem

For the already defined MI reference retain the entire original four-mark law \(\pi_R^{\otimes2}\), where
\[
 \pi_R(a,b)=w_R(a)w_R(b)G(a-b)/V_R,
 \qquad w_R(x)=e^{-|x|^2/(2R^2)}.
 \tag{IT15}
\]
The reference conditionally replaces each sourced pair by IT1 at its first root and keeps the vacua independent. IT3 holds for every deterministic pair \(a,c\), so summing this countable probability mixture gives \(I_R=1\) in MI13 for every fixed real \(R\ge1\). Although MI's \(q_\infty\) denotes any global meeting, infinitely many common vertices imply that event. With the exact old definitions of \(\Omega_R(M),E_R(M),\Gamma_R\), its subtraction now reads
\[
 \delta_R\ge1-\Omega_R(M)-E_R(M)-\Gamma_R.
 \tag{IT16}
\]
This is only the numerical improvement of the global IIC reference in the existing interface. It pays none of the three residual terms. For each fixed \(R\), \(\Omega_R(M)\to0\) as \(M\to\infty\) already follows from finite path witnesses and bounded convergence. The new proof gives no control after a limsup over the original growing \(R\)-family, no scale of the first meeting at separation of order \(R\), and no rate or uniform history bound. It does not identify the actual finite-source four-current law with this reference. In particular it does not remove MI's macroscopic marked-TV barriers or replace its one-sided event comparison by full-law convergence. The augmentation fee \(\Gamma_R\) is still distinct from both window errors and from proper-\(Q\) information costs.

## 7. Limits, source attribution and boundaries

The only construction limits used are the old free-volume vacuum kernels on each deterministic deleted graph and the original Panis far-endpoint local IIC limit. To transfer mixing, fix the inner event and an error first, choose the primary outer radius second, pass fixed finite outer cylinders third, and finally approximate the whole outer sigma-field under the IIC. To build IT12, work in the already constructed full infinite law and then remove finite vertex cubes. All roots are fixed before these limits. Countable original Gaussian root averaging is a final probability-one summation, not uniform convergence in a root scale. No SQ sequence, normalization or source weight is changed.

The exact conditional-kernel composition is CK/DV/EH. Tail mixing is Panis Theorem 2.5(2.8), with a cylinder-to-full-field argument supplied here. BI supplies the positive intersection probability. The deterministic all-infinite-branches representative supplies the missing event identification. Old boundary-parity-source-martingale (26)–(28) already used Panis v1's exterior-root comparison (2.10) for a particular bounded source likelihood and explicitly did not assert full tail triviality; its selected scope is recorded separately. No literature-wide first-discovery claim is made. All units and primary sources are judged by their actual law and hypotheses.

Nothing here proves one-endedness, current FKG, general support monotonicity, uniqueness of all current Gibbs measures, or an analogous theorem for arbitrary sourced currents on deleted domains. The conclusion is for the particular Panis free-limit IIC product. It neither proves intersection of two unaugmented sourced IICs nor supplies the missing quantitative finite-source/physical-current payment. It is compatible with the finiteness of every fixed finite-source component. The original non-Gaussian conformal scaling-limit objective, including its required normalization and all-real-mesh quantifiers, remains open.

The author wrote DV/EH and earlier SC and reviewed BI/MI/LM; these are disclosed ancestor roles, not new independent votes. Root supplied only the question and coordination, and the assigned reviewer received no new proof before its own source preparation froze. No mathematical program, simulation, symbolic enumeration, or received helper was run. Exact source reading, failed navigation, primary cache identities and self-written metadata execution are recorded in the accompanying ledger. A complete nonauthor review is required before adoption.
