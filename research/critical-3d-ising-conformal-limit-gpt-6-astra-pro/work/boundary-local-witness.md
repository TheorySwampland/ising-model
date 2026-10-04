# Source-weighted boundary coupling and a genuinely local meeting witness

Research date: 2026-10-04. Pinned remote: `1aac338635cddcd576b1459ffa459639dc9f71ad`. Original obligation: O3, a positive normalized fourth defect for the prescribed critical lattice and a fixed dilated smooth source. This note removes complete marked-cluster enclosure from a sufficient LOWER certificate. It also replaces the exponential Fourier-inversion boundary cost in the still-preserved exhaustion archive by a source-weighted FK boundary budget. Neither the required scale-uniform positive margin nor a critical one-arm rate is proved. The concurrent [FK cut-transfer obstruction](fk-parity-cut-transfer.md), source bias and CJN quarantine are retained.

## 1. Finite boundary experiment and its source normalization

Let a finite graph Lambda have nonnegative finite pair couplings K_e, and let B be its boundary vertices. All vertices through which a larger graph can attach must belong to B. A boundary condition xi is a partition of B, interpreted by identifying the vertices of each block. Free means the discrete partition; wired, denoted +, means one block. Quotient loops contribute only a spin-independent constant; parallel edges are retained in the graphical descriptions. There is no magnetic field in the quotient spin model. Giving its boundary cluster a fair common sign has the same EVEN moments as fixing that sign plus.

Fix w>=0 supported away from B, not identically zero, and M=sum_x w_x sigma_x. In any boundary condition set V_xi=E_xi M^2. This is a second moment, NOT the connected variance in a plus-field model. Let F be a finite set of observed interior edges and Q its endpoints. The source need not be supported on Q.

Use FK-Ising with p_e=1-exp(-2K_e), t_e=tanh K_e. For an FK configuration omega write W_C=sum_(x in C)w_x and S2=sum_C W_C^2. Independent fair cluster colours give E_phi^xi S2=V_xi. The source-averaged marked parity law is obtained by tilting phi^xi by S2/V_xi, choosing an ordered pair a,b from a cluster with unnormalized weight w_a w_b, and choosing uniformly an affine subgraph eta subset omega with boundary a triangle b. Equivalently its unnormalized marked measure has weights

\[
 d\nu_\xi(a,b,\eta_F)
 =w_aw_b\,d\phi^\xi(\omega)\,
 1_{\{a\leftrightarrow b\text{ in }\omega/\xi\}}
 \operatorname{UG}^{ab}_{\omega/\xi}(d\eta_F),
 \qquad \nu_\xi(1)=V_\xi.                 \tag{1}
\]

All parity constraints are in the quotient; the observed edge labels remain the original labels. Repeated source endpoints are allowed. Uniform affine fibres have the same size when feasible, so (1) is exactly the odd part of the sourced current with endpoints sampled by w_a w_b G_xi(a,b)/V_xi. This is the finite HJK Proposition B.2 coupling and the source normalization rederived in the preserved FK note. No ordinary, untilted FK overlap event is substituted for (1).

Let P_xi^F=nu_xi/V_xi on (a,b,eta restricted to F). The two-replica source law is the product of two such marked laws. Total variation below means one half of the L1 distance.

## 2. A common part shared by all boundary conditions

Under the ordinary fully wired FK law on Lambda let C_B be the wired boundary cluster, and put

\[
 S_{2,\mathrm{int}}=\sum_{C\ne C_B}W_C^2,
 \quad G_F=1_{\{C_B\cap Q=\varnothing\}}S_{2,\mathrm{int}},
 \quad g=E_{\phi^+}G_F,
 \quad \tau=1-g/V_+,\quad \beta=1-(1-\tau)^2.       \tag{2}
\]

Both tau and beta lie in [0,1]. They are finite, source-weighted quantities computed in the WIRED model, not an unknown infinite-volume current expectation.

**Theorem 1.** For any two boundary partitions, and also between the free marked law and the restriction of an arbitrary finite outer free graph with the same couplings in Lambda,

\[
 \boxed{\|P_\xi^F-P_\zeta^F\|_{TV}\le\tau,\qquad
 \|(P_\xi^F)^{\otimes2}-(P_\zeta^F)^{\otimes2}\|_{TV}\le\beta.} \tag{3}
\]

Consequently every [0,1]-valued functional of the four marks and the two observed parity configurations has expectation difference at most beta. For a general bounded signed function the oscillation, not just its positive range, must multiply the TV bound.

**Boundary exploration proof.** For FK with q=2, the one-edge conditional open probability is p_e when its endpoints are already connected and p_e/[p_e+2(1-p_e)] otherwise. These probabilities increase with connections, establishing the usual monotone conditional coupling under ordered wiring and revealed edges. Explore the wired boundary cluster in the upper configuration, revealing the same tested edges in a lower configuration with monotone conditional uniforms. When the upper cluster is complete, its crossing edges are all closed in both configurations. On the unexamined complement the domain Markov law is the SAME free FK law; sample it once for both. Thus every upper FK component outside C_B, including its complete edge configuration, is identical in the lower model. This argument works for each partition xi. The upper marginal is always phi^+.

On C_B avoiding Q, the complete FK components containing the observed edges agree. Choose source pairs only in upper components other than C_B; those components agree as well. Conditional affine subgraphs factor over complete FK components, so use the same uniform affine variables on all the common components. The resulting unnormalized distribution of marked observed parity data is a submeasure nu_* of EVERY nu_xi, independent of xi, with total mass exactly g. This statement retains the source factors w_a w_b; source pairs lying in C_B have been explicitly discarded, not normalized away.

Stochastic FK order implies V_xi<=V_+. Hence nu_*/V_+ is a common submeasure of every normalized law P_xi^F and has mass g/V_+=1-tau. Their TV distance is at most the missing mass. Its tensor square is a common part of the two-replica laws with mass (1-tau)^2, proving (3).

For a finite larger graph first condition its ordinary FK configuration on all exterior edges. They induce a boundary partition xi on B, so the same common submeasure works for every exterior configuration. The marked source ensemble must be normalized AFTER this mixture; its mass V_outer is also at most V_+. All sources are internal. The restriction of a uniform affine subgraph of the larger FK graph is uniform on the internal affine class with exterior components identified: each feasible internal restriction has the same number of exterior completions, by the binary incidence-fibre count. In particular, on the common components just used, no exterior completion can change the local parity law. Integrating the unnormalized common part and only then dividing by V_outer proves the outer-graph assertion. It would be wrong to average separately normalized boundary-source experiments without their variance weights. QED.

This is a comparison between complete probability laws of related boundary models. It does NOT contradict the parallel obstruction for arbitrary fixed FK supports: equality of the relevant enclosed FK components, not merely overlap of their vertex sets, is used in this coupling. It also does not assert monotonicity of odd-edge occupation under domain enlargement.

## 3. Bounds in terms of ordinary wired probabilities

Write

\[
 k_\partial=\frac{E_{\phi^+}W_{C_B}^2}{V_+},\qquad
 p_Q=\phi^+(C_B\cap Q\ne\varnothing),\qquad
 p_{Q,w}=\phi^+(C_B\cap(Q\cup\operatorname{supp}w)\ne\varnothing).
\]

Then

\[
 \boxed{\tau\le\min\{1,k_\partial+\sqrt{3p_Q},\sqrt{3p_{Q,w}}\}.} \tag{4}
\]

Indeed S2 is the conditional second source moment under fair cluster colouring, so Jensen and the ordinary zero-field four-point inequality on the quotient give

\[
 E_{\phi^+}S2^2\le E_+M^4\le3V_+^2.              \tag{5}
\]

Also V_+-g=E W_(C_B)^2+E[1_(C_B hits Q) S_(2,int)]. Cauchy--Schwarz proves the first nontrivial bound. The same lost mass is at most E[S2 1_(C_B hits Q union supp w)], proving the last bound. No six-point or coupling-monotonicity theorem enters (5). The plus-boundary second moment is not replaced by its smaller connected variance.

In a lattice box with its inner boundary vertices wired, the identity

\[
 \phi^+(x\leftrightarrow B)=m^+_{\mathrm{interior}}(x)
\]

uses the plus Ising law on the interior with those boundary spins fixed. Thus p_(Q,w)<=sum_(x in Q union supp w) m^+(x), and

\[
 \boxed{\beta\le\min\{1,2\sqrt{3\sum_{x\in Q\cup\operatorname{supp}w}m^+(x)}\}.} \tag{6}
\]

There is no product over observed edges, no exp(constant |F|), and no factor (sum w)^2/V in (4)--(6). The coarser union bound can nevertheless be large when Q grows. The exact tau in (2) is the useful finite budget; (6) is only a sufficient upper estimate.

The source term cannot be omitted. On a four-vertex path with tanh K=1/2, source weights w_1=w_2=1 and w_0=w_3=0, and NO observed edges, p_Q=0. Wiring the two boundary endpoints changes the correlation of the source sites from 1/2 to 2/3, so the TV distance between the ordered marked-endpoint laws is exactly 1/15. The positive term k_partial accounts for this change. Conditioning on a rare source pair first and losing its normalizer would miss it.

At the exact critical point of the prescribed nearest-neighbour Z^3 model, ADS Corollary 1.4 and its continuity/uniqueness conclusion imply m^+_Lambda(x)->0 for each fixed x. Therefore tau and beta tend to zero for fixed w,F as the outer wired boundary recedes. No quantitative three-dimensional one-arm exponent is claimed. Bounds proved for d>=4 in other sources are not imported here.

## 4. A local lower witness does not require enclosing every marked cluster

For the true two sourced currents let eta_1,eta_2 be their odd sets. Given them, the rest of the total support is an independent Bernoulli decoration with probability t_e^2 on edges not already forced. This follows by summing even current multiplicities: the probability that two even counts are both zero is sech(K_e)^2. It is equivalent to sprinkling Bernoulli(t_e^2) on ALL edges and ignoring its bits on already forced edges.

Let J(a,b,c,d) be ANY deterministic mask in [0,1]. For a finite observed edge set F define

\[
 L_F(a,b,c,d,\eta_1,\eta_2)
 =J(a,b,c,d)\,E_\zeta
 1_{\{a\leftrightarrow c\text{ in }(F\cap(\eta_1\cup\eta_2))\cup\zeta_F\}},
 \quad\zeta_e\sim\operatorname{Bernoulli}(t_e^2).            \tag{7}
\]

All source vertices are retained as vertices of this local graph, even if isolated; equal marks remain connected to themselves. A four-distinct or macroscopic-separation mask removes those trivial coincidences. The source denominator is never changed by J. Equation (7) uses only the four marks and eta_1,eta_2 restricted to F. Exact finite reliability, or any explicitly proved lower estimate of it, is allowed.

Every connection counted in (7) is a connection in the full physical double-current support. The standard finite switching identity therefore gives

\[
 E_{P_{w,H}^{\otimes2}}L_F\le\delta_H
 :=\frac{3(E_HM^2)^2-E_HM^4}{2(E_HM^2)^2}.                \tag{8}
\]

This lower direction does not need the complete odd components to be enclosed. Extra outside paths can only help PHYSICAL connection. For fixed underlying parity and decoration bits the local event is increasing as F grows; unlike a bounded-length canonical packing, exact reliability respects that nesting. This is not a stochastic ordering of the sourced parity measures for different H.

Combine (3) and (8). If A_(Lambda,F)=E_((P_free^F)^tensor2) L_F, then EVERY outer free graph H containing Lambda obeys

\[
 \boxed{\delta_H\ge[A_{\Lambda,F}-\beta_{\Lambda,F,w}]_+.} \tag{9}
\]

At fixed finitely supported w, spin-moment convergence through genuine outer FREE boxes gives the same lower bound on the specified infinite-volume free-state defect:

\[
 \boxed{\delta_\infty(w)\ge[A_{\Lambda,F}-\beta_{\Lambda,F,w}]_+.} \tag{10}
\]

No CFT, small-defect premise, current-cluster radius estimate, or no-infinite-double-cluster theorem is needed for this finite lower certificate. Critical continuity is needed only when asserting that the boundary error tends to zero at fixed w,F. In particular (10) does not replace the infinite-state marginal by the free law on Lambda: it explicitly pays beta for that replacement.

The preceding pending exhaustion note obtained a bracket by sealing all relevant odd components and Fourier-inverting a marked local distribution. That remains useful for FULL geometry or upper bounds. For the lower-bound task (10), sealing every component is unnecessary, and Theorem 1 avoids the Fourier exponential. The pending proof and numerical records are preserved, not silently reclassified as published or as assumptions of this proof.

## 5. Why the old factor three is not available after localization

The previous factor-three corridor bound uses DISTINCT components of the COMPLETE odd union; same-source symmetry then bounds optional-decoration contributions by delta/3. Distinct components in F may already be connected outside F. Consequently the local decoration contribution C_F=L_F-J 1_(a connected to c in the local odd union) need not satisfy 3 E C_F<=delta.

Here is an exact guard on a uniform finite induced nearest-neighbour subgraph of Z^3. Form a chain of L squares, each with one top edge and a three-edge bypass, successive squares sharing only a top vertex. To obtain an induced cubic embedding, the top vertices are (j,0,0), and square j uses lateral direction cycling through +y,+z,-y,-z. No unintended nearest-neighbour edges occur. Put source weight one at the two end top vertices, and observe only the top path F.

At uniform t=tanh K set

\[
 z=\frac{t+t^3}{1+t^4},\quad g=z^L,\quad
 \alpha_0=\frac1{1+g},\quad\alpha_1=\frac g{1+g},\quad
 r_0=\frac{t^4}{1+t^4},\quad r_1=\frac1{1+t^2}.
\]

The status s=0 or 1 indicates whether a replica's two sampled endpoint marks agree or differ. It has probabilities alpha_s. Conditional on that status, the top parity bits in the distinct squares are independent with probability r_s. Hence, with q_ij=1-(1-r_i)(1-r_j) and q'_ij=q_ij+(1-q_ij)t^2,

\[
 E C_F=\frac12\sum_{i,j=0}^1\alpha_i\alpha_j[(q'_{ij})^L-q_{ij}^L],
 \quad \delta=\frac{1+3g}{2(1+g)}.                       \tag{11}
\]

For L=8 and t=19/20 the exact rational calculation gives

\[
 \boxed{3 E C_F-\delta>9/100.}                           \tag{12}
\]

The local TOTAL witness still satisfies (8). This is the correct same-source average, not a fixed unsymmetrized pairing. The graph/source is not a critical box or a smooth-source sequence, so (12) is a guard against an invalid general inference, not a counterexample to the original target. Our certificate (10) retains coefficient ONE. The original factor-three result for genuinely distinct global cores is unchanged.

## 6. A nonvacuous separated-mark finite test and the actual remaining task

The checker gives a rational nonvacuous test with NO repeated marks. On the path 0,...,12 put t_e=1/8 for the first and last four edges and t_e=2/3 on the central four. Put weight one at vertices 4,5,7,8 and zero elsewhere, observe edges 4,...,7, and require all four sampled marks distinct. Then

\[
 A_{\Lambda,F}=864/34225,\qquad
 \tau=13471/27589201,\qquad
 \beta=743126785501/761164011818401,
\]

so A-beta>3/125. It lower-bounds the full normalized defect in every free extension that changes the outside connectivity only through boundary vertices 0 and 12. The separate wired, affine and direct-spin enumerations verify the normalizers. This is a finite nonuniform path test, NOT the uniform critical cubic lattice. It shows the certificate can be positive, not that the needed critical sequence has such a margin.

For the ORIGINAL goal, take one fixed smooth nonnegative f, its dilates w_(N,x)=f(x/N), and actual beta_c. Choose finite F_N and surrounding boxes Lambda_(R_N). A sufficient, quantitatively explicit next estimate is

\[
 \liminf_{N\to\infty}[A_{\Lambda_{R_N},F_N}-\beta_{\Lambda_{R_N},F_N,w_N}]>0. \tag{13}
\]

It would give a positive fourth defect; moment convergence and the other original obligations remain separate. No such sequence of positive margins is proved or certified numerically here. Qualitative fixed-source vanishing of beta cannot be used uniformly in N. In particular p_(Q,w) may be large on growing sets, and even its smallness would not itself lower-bound A.

This reduces a previous over-demand: a lower-bound route need not first prove scale-tightness of the FULL rooted odd geometry. It now needs a finite local physical witness and a source-weighted FK boundary error at compatible scales. Both retain the correct source bias. The loop background and the parallel opposite-comb obstruction still rule out replacing this pair of requirements by unrooted overlap or a support-uniform conditional FK claim.

## 7. Evidence, route review and preservation

The standalone checker uses integer/Fraction arithmetic throughout. It independently enumerates spins on boundary quotients, FK supports with source mass S2, and affine high-temperature graphs with marked endpoint normalization. It tests free/wired/partially wired boundary laws and their TWO-copy total variation, local optional reliability, and (9) on ten models including zero couplings and source sites outside the observed edge set. A block enumeration checks (11), and an exact coordinate graph check verifies the induced cubic embedding. No Monte Carlo or guessed mixing rate enters any acceptance test.

This proof is self-reviewed with exact regressions, not independently certified by an agent or a proof assistant; no literature-wide novelty claim is made. The statistical diagnostic and prior exhaustion archives are hash-preserved separately. Their earlier unpushed wording must not be silently converted into a publication claim. No historical proof, source, checker or raw sample is overwritten by this note.

The two-auxiliary-batch review trigger is now active. The boundary/law distinction removed here is genuinely relevant to (13), but no original obligation is completed. Another cycle of generic boundary constants or fixed-source convergence alone is not the next success criterion. The active R2 task is an actual compatible-scale positive margin or an obstruction to a specific such margin. The distinct R3 scale-flow route is retained as a bounded challenger: first audit its exact normalization/cocycle assumptions before accepting a new claim. CJN-dependent thermal extensions remain parked.
