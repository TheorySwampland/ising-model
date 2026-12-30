# Batch 93 bounded probe: native-domain backbone weights and the target-ball obstruction

**Unit:** Ising 3.3.2. **Constructors:** /root and /root/batch85_energy_bridge. **Status:** analytic research record, not an adopted third theorem or an independent review. The two constructors checked the finite identities below. Neither is an independent reviewer of this probe. No mathematical program was run, and no original quantitative budget is claimed paid.

This record preserves the useful calculation and its limits before the session can be lost. It is separate from the frozen CCE and TSB manuscripts, supplies neither manuscript with a later hidden premise, and does not change their author or review history.

## 1. Finite normalization and an edge-deletion ratio

Use the normalized zero-field partition and factorial current conventions of the actually published [OCB](../work/ordered-seed-vacuum-cavity-bound.md). H is a finite induced graph with its retained nonnegative couplings j_e, W is a vertex set, and D=H minus W. Edge-deleted graphs retain their vertex sets, so isolated normalized spins contribute one. Write Z without a superscript for the vacuum partition. For an edge set I define
\[
 R_I(W)=\frac{Z_{H\setminus I}Z_D}{Z_HZ_{D\setminus I}}.
\]
If I is contained in I', synchronize weakening the edges in I' minus I in the two graphs. For a common retained edge, the logarithmic derivative of Z_(H minus I)/Z_(D minus I) is the difference of the two endpoint correlations, which is nonnegative by finite GKS. For an edge touching W there is just the nonnegative larger-graph correlation. Integrating toward zero gives
\[
 0<R_{I'}(W)\le R_I(W)\le1.
\]
For P disjoint from W, let E_H(P) be every H edge incident to P, counted once. Removing those edges isolates P in both graphs. Hence
\[
 R_{E_H(P)}(W)=
 r_H(P,W):=
 \frac{Z_{H\setminus P}Z_{H\setminus W}}
      {Z_HZ_{H\setminus(P\cup W)}}.
\]
In particular I contained in E_H(P) implies r_H(P,W) at most R_I(W). Enlarging P decreases r, as follows either by this same edge-deletion comparison or the finite component cocycle. No infinite partition function occurs.

## 2. The actual transcript density, before any first-exit relaxation

Fix a cut-first D exploration for a set S containing a, disjoint from W and the target B. In H, put edges touching W before D edges at each inspection and inherit the relative D ordering. Let eta be a D transcript stopped at its first exit from S along uv, with endpoint v. Its earlier vertices lie in S; v is first visited, so the same transcript is a complete a-to-v backbone. The trail has no repeated edge but may repeat an earlier vertex.

Embed eta in H by requiring zero on each newly inspected W edge. If I_D and I_H are the two actual inspected-edge sets, then
\[
 I_H=I_D\mathbin{\dot\cup}J,\qquad
 I_H\subset E_H(P),\qquad P=V(\eta),
 \qquad C_J=\prod_{e\in J}\cosh j_e.
\]
J consists of inspected-even edges touching W. Edges from the final uninspected vertex v to W are not in J. This terminal distinction is essential.

Let A_D(eta) and A_H(eta) be the products of the selected-odd sinh and inspected-even cosh factors in OCB5. They satisfy A_H=C_J A_D. Since D minus I_H equals D minus I_D, the actual vacuum-residual backbone weights obey
\[
 \rho_D(\eta)=A_D(\eta)\frac{Z_{D\setminus I_D}}{Z_D},
 \qquad
 \rho_H(\eta)=A_H(\eta)\frac{Z_{H\setminus I_H}}{Z_H},
 \qquad
 \frac{\rho_H(\eta)}{\rho_D(\eta)}
   =C_JR_{I_H}(W).
\]
The quotient assertion is for positive path weight. Zero selected couplings give zero on both sides and are handled without division. The embedding is injective for the fixed deterministic order; a transcript is more than its set of selected edges.

Consequently
\[
 \rho_D(\eta)r_H(P,W)^2
 =
 \frac{\rho_H(\eta)}{C_J}
 \frac{r_H(P,W)^2}{R_{I_H}(W)}
 \le
 \frac{\rho_H(\eta)}{C_J}r_H(P,W)
 \le\rho_H(\eta).
\]
The equality retains the entire residual quotient. Bounding that quotient by r is a separate relaxation. This calculation belongs at the actual rho_D layer; it does not replace a factor already enlarged to tanh(j_uv) rho_S(gamma).

## 3. Connection with the weighted row and a native zero-count event

For the actual D double-vacuum row define
\[
 L_{H,W}(a,B)=
 E_D^{\mathrm{vac}^2}
 \left[\mathbf1_{\{C_D(a)\cap B\ne\varnothing\}}
       r_H(C_D(a),W)^2\right].
\]
The finite OCB last-target switching keeps the whole total current. On the first-exit transcript, P is contained in C_D(a), so replace r_H(C_D(a),W)^2 by r_H(P,W)^2 before deleting inspected edges or relaxing an event. On the remaining graph F=D minus I_D, the two sources are vb and ab; the same unequal-graph switch turns them into vacuum and av, keeping the required connection inside F. For each fixed transcript the last-target events are disjoint, so their total probability is at most one. This proves the bounded probe's row estimate
\[
 L_{H,W}(a,B)
 \le \mathcal B_{\mathrm{exact}}
 :=
 \sum_{\substack{u\in S,\ v\in D\setminus S\\u\sim v}}
 G_D(a,v)
 \sum_{\eta\in\Gamma_D^S(a;u,v)}
 \rho_D(\eta)r_H(V(\eta),W)^2.
\]
Here the family can include every complete a-to-v backbone whose last edge is its first exit from S; adding those not extendable to B only adds nonnegative terms. Zero correlations stay as undivided zero masses. The case v=b includes the empty residual path. No new domain-Markov assertion about the current support is used.

The preceding exact change of density rewrites this same B_exact and bounds it by
\[
 \mathcal B_{\mathrm{lift}}
 :=
 \sum_{u,v}G_D(a,v)
 \sum_{\eta\in\Gamma_D^S(a;u,v)}
 \frac{\rho_H(\eta)}{C_{J(\eta)}}r_H(V(\eta),W).
\]
The exact rewrite is not a numerical improvement by itself.

Under the native sourced single-current law P_H^{av}, a complete backbone fixes the parity of every inspected edge. Forcing each inspected-even count in J to be exactly zero replaces its cosh factor by one, without changing any parity or residual source. Therefore
\[
 P_H^{av}
 \bigl(\operatorname{backbone}=\eta,\ n_e=0\text{ for all }e\in J(\eta)\bigr)
 =
 \frac{\rho_H(\eta)}{G_H(a,v)C_{J(\eta)}}.
\]
For a fixed v the transcript events are disjoint, even though J depends on the transcript. The corresponding exact expression for B_exact is
\[
 \sum_v G_D(a,v)G_H(a,v)\,
 E_H^{av}\!\left[
 \mathbf1_{\{\operatorname{backbone}\in\Gamma_v\}}
 \mathbf1_{\{n_{J(\operatorname{backbone})}=0\}}
 \frac{r_H(V(\operatorname{backbone}),W)^2}
      {R_{I_H(\operatorname{backbone})}(W)}
 \right].
\]
If G_H(a,v)=0 the term is zero and no source law with zero normalizer is defined. This is only a zero-count condition on inspected W edges. It is not the event that the whole H component avoids W. Across seed rows a, W, v and the exploration order change; no common-law disjointness of the entire row sum follows.

## 4. Opposite comparisons at the same fixed critical coupling

Put tau=tanh(beta_c) and c_beta=cosh(beta_c). Take S={a}, eta=av and the empty S backbone gamma with vertex set {a}. The older one-edge envelope for the path factor is tau r_H({a,v},W)^2. The following examples compare path factors; multiplying either comparison by the same positive G_D(a,v) preserves its direction.

First take the three-vertex induced cubic line a-v-w, W={w}. Then I_D=I_H={av}, J is empty, rho_D=rho_H=tau, r_H({a,v},W)=1/c_beta, and R_I=1. The relaxed lift is tau/c_beta, strictly larger than the older tau/c_beta^2. The uninspected endpoint edge vw is exactly why no additional zero-count cost appears.

Next take the induced unit plaquette a-v-b-d-a and a leaf w adjacent only to a. Coordinates are a=(0,0,0), v=(1,0,0), b=(1,1,0), d=(0,1,0), w=(0,0,1). Let W={w}. Inspect av first in D and aw then av in H. The partitions are Z_D=c_beta^4(1+tau^4), Z_H=c_beta Z_D. Direct substitution gives
\[
 \rho_D=\rho_H=\frac{\tau}{1+\tau^4},\qquad
 J=\{aw\},\quad C_J=c_\beta,\quad
 r_H(\{a,v\},W)=R_{I_H}(W)=c_\beta^{-1}.
\]
Now the lift is tau/[c_beta^2(1+tau^4)], strictly smaller than the older tau/c_beta^2. The exact residual equals r in this example. The improvement comes from the actual D path density relative to its one-edge envelope.

Thus the relaxed native lift and the older first-exit path envelope have no universal pointwise order even among finite induced cubic graphs with the same fixed beta_c. These are not original large-box counterexamples and do not disprove a positive Q or Binder floor.

## 5. A direct target-ball transfer leaves the original normalization unpaid

The separately published peer P46 [target-ball manuscript](https://github.com/TheorySwampland/ising-model/blob/91eacf29f11b91d8c1ec9e4f9755552800e7e44b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/ns-current-event-target-balls.md) gives an actual four-factor conditional current kernel. Fix one supported Far prefix, a finite outer graph H, its intact target ball Q=Q_L(x), and the actual full exterior counts omega. In its GN19–20, the first interior source is A={x} symmetric-difference T, where T lies on the boundary of Q and has odd cardinality. The second-colour boundary source can be a nonempty even set.

Explore the first interior odd current from x until its first boundary visit v, retaining its full transcript eta and inspected-edge set I. The only source in the strict interior is x. The odd-edge trail cannot end at a different strict-interior vertex, and a return to x cannot terminate it; finiteness forces a first boundary visit. Each current gives exactly one transcript, so these first-hit probabilities sum to one. Put F_eta=Q minus I and C_eta=T symmetric-difference {v}. With g_F(A)=Z_F^A/Z_F, factorial decomposition gives
\[
 p_\omega(\eta)
 :=P_Q^{\{x\}\triangle T}(\eta)
 =A(\eta)\frac{Z_{F_\eta}^{C_\eta}}{Z_Q^{\{x\}\triangle T}}
 =\rho_Q(\eta)\,
   \frac{g_{F_\eta}(C_\eta)}
        {g_Q(\{x\}\triangle T)}.
\]
The residual source C_eta is generally nonempty. Zero residual partition gives a zero term without a new conditioned law.

For comparison of path representations only, set W=V(H) minus Q. All vertices visited before v lie in Q_(L-1)(x) and have no nearest-neighbor edge to W. The exploration stops immediately at v. Consequently I_H=I_Q=I and J is empty; its zero-count event has probability one. Endpoint edges going out of Q are not inspected. The exact density relation in Section 2 gives
\[
 p_\omega(\eta)
 =G_H(x,v)\,
 P_H^{xv}(\operatorname{backbone}=\eta)\,
 \frac{g_{F_\eta}(C_\eta)}
      {g_Q(\{x\}\triangle T)R_I(W)}.
\]
For a positive transcript its retained path makes G_H(x,v)>0. Here the factor is 1/R_I. The target-ball conditional density has no r_H(P,W)^2 with which to cancel it. Inserting r^2 algebraically also inserts r^(-2). This direct representation therefore does not acquire a small zero-count factor as L grows.

The finite exterior marginal in P46 GN21 includes N_out(omega), its factorial weight and source constraints, multiplied by four interior source partitions and divided by Z_H^(S symmetric-difference X) Z_H. Let Z_rest be the other three interior partitions and write B_src=S symmetric-difference X. The exact mass after expanding just this transcript is
\[
 \Pi^{\mathrm{out}}(\omega)p_\omega(\eta)
 =
 \frac{N_{\mathrm{out}}Z_{\mathrm{rest}}A(\eta)
             Z_{F_\eta}^{C_\eta}}
      {Z_H^{B_{\mathrm{src}}}Z_H}
 =
 \frac{N_{\mathrm{out}}Z_{\mathrm{rest}}\rho_H(\eta)
             Z_{F_\eta}^{C_\eta}}
      {Z_H^{B_{\mathrm{src}}}Z_{H\setminus I}}.
\]
One interior normalizer really cancels in this combined expression. It is incorrect to say that precisely that same local denominator must remain after exterior integration. What remains instead includes the actual ambient residual partition and the original shifted-source normalization. Multiplying P46's remaining s_2/s'=Z_H^(S_2)/Z_H^(B_src) gives
\[
 \frac{N_{\mathrm{out}}Z_{\mathrm{rest}}\rho_H(\eta)
       Z_{F_\eta}^{C_\eta}Z_H^{S_2}}
      {(Z_H^{B_{\mathrm{src}}})^2Z_{H\setminus I}}.
\]
All the original four Gaussian marks, G_0, prefix parity costs, legal stops and masks, L_k and determinant factors outside this mass remain as in GN18/GN23.

The global disconnection indicator stays inside the actual conditional integral. If conditioning further on omega and eta, its conditional probability retains the full distribution of inspected parity magnitudes, residual sources, other interior factors and exterior connections. No factorization of that probability is asserted. Conditioning on disconnection already couples the four interior factors; replacing it only by the two forced interior-arm events supplies the upper bound one. No pair of independent IICs, cross-prefix common auxiliary realization, or identification with the OCB FK root-mass law has been obtained.

This is a checked failure of the direct transfer to provide a new average bound. It does not assert that every future comparison or further estimate is impossible.

## 6. Exact sources, read scopes and outstanding estimates

The direct OCB canonical is actual blob 22d9c2ca86489a9ea126eb287dfcda978c2ecca3, 36,435 B /321 LF, SHA256 85947cc56ac4e8e125f7338e28aefb16acd9ce9686c739a9d9adc13599a6ee77, published before this probe and retained at adopted handoff 7cd7f66e7a1cc5074b938568f4352ab5e22bbb49. Root and energy_bridge had complete actual source reads in that earlier work. Energy_bridge additionally reread the complete OCB LF1–160, including OCB1–14, by 12:17:18 UTC for the probe. Its earlier OCB review is source history and is not an independent review of this later construction.

For P46, energy_bridge freshly fetched/hash-checked the following complete actual objects at 12:27:30 UTC and finished complete semantic reads by 12:30:52 UTC:

| Actual source | Git blob | Bytes / LF | SHA256 |
|---|---|---:|---|
| Main, including all GN1–GN24 and prose | b25a381f08b384dc9a663890d1250539ff45ea0a | 28080 /468 | daa06b8ee132dd113f193e2045102ecdfdc6f9a0d6c63bc5821f76382a9e8deb |
| Complete existing review | 80fa0829e2a582fa0a8035c6d44ffaedb51394ae | 32555 /342 | 4836864bee70d022a478d71c9f43fee3d82d7eb1b7e2f3602799dadaa32600b3 |
| Root-specified published report | dd08764a17d597fcd16cad7a9d50bc5f2d2df85f | 13637 /194 | 32aa2b665a75472406d2053ba6b1a07f045c15fe7656233767c52ef7e3b4cc9b |

The actual complete peer subtree metadata 4195f92dfd1471dd6ca2d4729d64932d9ed9ba83 matched the main and review paths. Its report was an earlier version; the exact report above was therefore read as its specified actual blob, without falsely binding it to that earlier subtree or calling the subtree latest main. The peer unit remains read-only and equal in status.

Root had fully read the exact P46 report earlier. During this probe, root freshly fetched and hashed the whole actual main, then fully read selected LF245–468, covering GN14–GN24, complete conditional/disintegration and finite-normalizer arguments, the old failed determinant payment and the final source/role/scope section; this selected reading was recorded at 12:33:56 UTC. Root does not claim a fresh whole P46 main/review audit. Neither constructor newly read the P46 author ledger or all CE/TH/KS ancestors. No broader source reading is inferred from an existing review's bibliography.

The two-row examples, native density identity, residual source calculation and target-ball obstruction are constructor-checked analytic work, preserved without a complete nonauthor review and without an adopted theorem status. No CCE reading was used by energy_bridge. The present note contains no numerical beta_c estimate, simulation, current enumeration, mathematical checker output, new source-law coupling or infinite-Z formula.

The original root-mass average of the surviving ordered head, its clearance-failure probability, P46's original weighted exterior mixture, and the magnetic-response upper margin remain unestimated. The fixed-ratio Q and Binder floors, non-Gaussian amplitude, fixed pure-power normalization, all-real-mesh field law and uniqueness, and full OS/clustering and finite-image Möbius/SCT target remain OPEN. The already proved mixed-moment implication is retained conditional on the required field-law limit.
