# Completing the marked parity closure before charging a native bridge

2026-10-08 UTC. Ising 3.3.4, batch 16. Author: native16. **New stopping construction and finite/actual-law combination; non-author review pending.** Fixed peer checkpoint: dd00d5dfbfb0e0529e90ae11a09eb07062a8cdaa. The original three-dimensional non-Gaussian conformal-limit problem remains open.

The existing [NS rule](native-two-parity-stopping-batch14.md) stops when the two exposed parity boundaries first balance. This note gives a DIFFERENT rule: finish the complete components of the union of the two individual odd edge sets that contain the physical marks. Its remaining currents are still genuine independent vacuums on a common queried-edge complement. The credited unit-2/PB pairing theorem then gives a reverse mean bound for the corresponding first-hit prediction cost on every finite graph, without a general graph reverse inequality between linear prediction and vacuum hitting.

The reverse bound is supplied by the already joined branch of the new record. It does not bound a disjoint record's remaining bridge from below, and does not establish a positive original probability of that branch at critical scales. Complete odd-union meeting and its two-thirds comparison themselves are inherited results, not discoveries of this note.

## 1. The unchanged physical source law

Let \(\mathcal G=(V,E)\) be a finite free zero-field ferromagnet with finite couplings \(J_e\ge0\); distinct parallel edges are allowed and loops are excluded. Let \(f\ge0\) be nonzero. Write
\[
 t_e=\tanh J_e,\qquad
 Z_A(L)=\sum_{\substack{\eta\subset E(L)\\\partial\eta=A}}\prod_{e\in\eta}t_e,
 \qquad X_f=\sum_xf_x\sigma_x,\qquad V_f=E X_f^2,
 \qquad \delta_f=-\frac{\kappa_4(X_f)}{2V_f^2}.
 \tag{CP1}
\]
Here \(Z_A\) is the cosh-factored high-temperature polynomial. Sample two independent ordered endpoint pairs with densities \(f_af_bG(a,b)/V_f\) and \(f_cf_dG(c,d)/V_f\), then the two corresponding original sourced integer currents \(n_1,n_2\). Denote this ORIGINAL unconditioned law by \(Q_f\). Set \(\eta_i=\operatorname{odd}(n_i)\). The exact parity weight, already proved in NS3, is
\[
 Q_f(a,b,c,d,\eta_1,\eta_2)=
 \frac{f_af_bf_cf_d}{V_f^2 Z_0(\mathcal G)^2}
 \prod_e t_e^{\eta_1(e)+\eta_2(e)}
 \mathbf1_{\{\partial\eta_1=a\triangle b,\ \partial\eta_2=c\triangle d\}}.
 \tag{CP2}
\]
Zero pair correlations create no division in this formula. Repeated physical occurrences remain marked even when their parity sources cancel. Let \(E_4\) be the event that all four physical occurrences lie in one positive component of \(n_1+n_2\). The retained arbitrary-label current identity gives \(Q_f(E_4)=\delta_f>0\).

The relevant parity support is
\[
 O=\eta_1\cup\eta_2.
 \tag{CP3}
\]
It includes an edge odd in BOTH colors. It is generally larger than the total-odd support \(\eta_1\triangle\eta_2\). Replacing CP3 by that symmetric difference would invalidate the arguments below.

## 2. Complete marked closure is a legal synchronized stopping cylinder

Fix an ambient edge order. Initialize \(U\) as the set of the four physical vertices and \(F=\varnothing\). While an unqueried edge is incident to the currently reached \(U\), query the first such edge in BOTH parities. Add it to \(F\). If at least one queried parity is odd, add both its endpoints to \(U\); a double-even edge adds no vertex. Stop when there is no unqueried incident edge. The finite procedure makes at most \(|E|\) queries. It is run even when the parity boundaries have already balanced, or the marks already meet.

At termination,
\[
 U=\bigcup_{x\in\{a,b,c,d\}} C_x(O),\qquad
 F=\{e:e\cap U\ne\varnothing\}.
 \tag{CP4}
\]
Indeed every enlargement follows an odd-union edge from an already reached vertex, and every such edge incident to the final set has been queried. Conversely, if an odd-union path from a mark first left the final \(U\), its first outgoing edge would have been queried and would have enlarged \(U\). This contradiction proves completeness. The last equality follows from the query rule and the terminal condition.

Every queried odd edge has both endpoints in \(U\), and every edge crossing from \(U\) to its complement is even in each color. Therefore, for the exposed restrictions \(\widehat\eta_i=\eta_i|_F\),
\[
 \partial\widehat\eta_1=a\triangle b,\qquad
 \partial\widehat\eta_2=c\triangle d.
 \tag{CP5}
\]
For a vertex of \(U\), all its incident edges have been read; outside \(U\), no queried edge can be odd. This proves CP5 vertex by vertex, including repeated marks and empty source boundaries.

Let \(\alpha=(a,b,c,d,F,\widehat\eta_1,\widehat\eta_2)\) retain every queried zero. The query order and reached sets are recovered from \(\alpha\). Every completion agreeing with that record follows the identical adaptive queries and stops at the same time. Conversely every pair of vacuum parities on \(H=\mathcal G\setminus F\) is a legal completion: by CP4 no unqueried edge touches \(U\), so no future parity value changes the terminal condition. Thus CP2 gives
\[
 \boxed{\begin{aligned}
 Q_f(\alpha)
 &=\frac{f_af_bf_cf_d
       \prod_{e\in F}t_e^{\widehat\eta_1(e)+\widehat\eta_2(e)}
       Z_0(H)^2}
       {V_f^2Z_0(\mathcal G)^2},\\
 (\eta_1|_{E(H)},\eta_2|_{E(H)})\mid\alpha
 &\sim \nu_H^0\otimes\nu_H^0.
 \end{aligned}}
 \tag{CP6}
\]
This proves the whole cylinder, rather than infer independence from balanced boundaries alone. All vertices are retained in \(H\); the vertices of \(U\) are isolated there. The remaining interacting graph is precisely the induced complement \(\mathcal G\setminus U\), with those additional isolated vertices.

Each odd-union component in \(U\) has an even number of the two formal occurrences of each color. Hence the endpoints of each physical pair belong to the same component. There is either one marked component or exactly two, carrying the two pairs separately. This remains true when a pair repeats, since its marked singleton is never discarded. If two pairs share a physical vertex they are necessarily together. If all four occurrences coincide the new procedure can still query a nonempty odd-union component, but the physical meeting decision is one throughout. These records differ from NS's earlier immediate empty-query convention; their original source weights have not changed.

## 3. Queried padding and the new prediction cost

Conditional on the full parities, all integer magnitudes factor over edges and colors. On a queried double-even edge, the union count is positive with probability \(t_e^2\). Sample these independent flags \(\xi_e\), independent also of the two vacuum currents on \(H\), and put
\[
 B_\alpha=O|_F\ \cup\
   \{e\in F:\widehat\eta_1(e)=\widehat\eta_2(e)=0,\ \xi_e=1\}.
 \tag{CP7}
\]
Every positive queried edge touches \(U\), so each nontrivial component of \(B_\alpha\) contains physical marks. Let \(J\) denote the event that \(B_\alpha\) already joins all marks. Otherwise let \(T_-\) and \(T_+\) be its two marked component vertex sets. There are no further nontrivial queried-support components through which a connection could alternate.

Exactly as in NS11--NS12, conditional on \((\alpha,\xi)\) the complete original support is \(B_\alpha\cup\operatorname{supp}(m_1+m_2)\), where \(m_1,m_2\) are independent genuine vacuum currents on \(H\). Consequently
\[
 h(\alpha,\xi)=
 \begin{cases}
 1,&J,\\
 P_H^{00}\{\text{one component meets both }T_-\text{ and }T_+\},&J^c,
 \end{cases}
 \qquad E_{Q_f}h=\delta_f.
 \tag{CP8}
\]
All queried edges have been removed from the interactions before this vacuum is sampled. The actual restrictions of the original currents to the complement have the asserted law. If full queried colored counts are needed, their parity-conditioned laws, additionally conditioned on \(\xi\) in the double-even cases, restore the original full colored record. No new independent sourced experiment replaces the original two colors.

On \(J\) set \(\mathcal C^{\rm cp}=1\). On \(J^c\) apply the deterministic-order [FH first-hit continuation](native-first-hit-prediction-cost-batch15.md) to \(T_-\) and \(T_+\) in this actual \(H\). At each reached step the current vertex-deleted domain \(D_i\) contains all of \(T_+\); charge
\[
 q_i=G_{D_i}(t_i,T_+)G_{D_i}(T_+,T_+)^{-1}G_{D_i}(T_+,t_i).
 \tag{CP9}
\]
Reveal the complete vacuum component of \(t_i\), stop at its first target hit, and only after a failure delete that component. Skip covered seeds. Define
\[
 \mathcal C^{\rm cp}=\sum_iq_i\quad\text{on }J^c,\qquad
 L^{\rm cp}=E[\mathcal C^{\rm cp}\mid\alpha,\xi].
 \tag{CP10}
\]
The finite Gram matrix is positive definite. HP supplies \(0\le q_i\le p_i\), the corresponding actual trial-hit probability. The already proved FH one-success compensator lemma therefore gives, conditionally on \(J^c\),
\[
 E[(\mathcal C^{\rm cp})^k\mid\alpha,\xi]\le k!h,\qquad
 E[e^{s\mathcal C^{\rm cp}}-1\mid\alpha,\xi]\le h\frac{s}{1-s},
 \quad k\ge1,\ 0\le s<1.
 \tag{CP11}
\]
In particular \(0\le L^{\rm cp}\le h\le1\), with \(L^{\rm cp}=1\) on \(J\). The realized \(\mathcal C^{\rm cp}\) can exceed one on other histories. The bounded recordwise certificate is \(L^{\rm cp}\), not that realized sum.

## 4. Credited pairing input and the new two-sided cost estimates

Let
\[
 I=\{C_a(\eta_1)\cap C_c(\eta_2)\ne\varnothing\},\qquad
 J_o=\{\text{the complete odd-union closure joins all marks}\}.
 \tag{CP12}
\]
The deterministic inclusions are
\[
 I\subset J_o\subset J\subset E_4.
 \tag{CP13}
\]
The first inclusion uses the genuine complete individually marked odd components. Partial NS cores need not contain them. The last inclusion is a statement about the realized original currents, since every queried positive edge belongs to their actual support.

The exact credited [unit-2 theorem](https://github.com/TheorySwampland/ising-model/blob/dd00d5dfbfb0e0529e90ae11a09eb07062a8cdaa/research/critical-3d-ising-conformal-limit-2/msg/native-pairing.md), strengthened to arbitrary pairing-invariant coarse weights in [PB](https://github.com/TheorySwampland/ising-model/blob/dd00d5dfbfb0e0529e90ae11a09eb07062a8cdaa/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/pairing-invariant-native-intersection-window.md), is
\[
 Q_f(I)\ge\frac23\delta_f.
 \tag{CP14}
\]
Its mechanism is worth retaining. On a fixed connected total-current record, each of the three formal pairing fibers has the same labelled-link cardinality. A bad allocation has disjoint red and blue marked odd components. Preserve the ENTIRE blue component and toggle a deterministically selected path between the red marks in its vertex complement. The target has empty red boundary and four blue sources; it recovers the original red partner from the blue component containing the first mark, then recovers the preserved component and the chosen path. Thus all three bad fibers inject into one empty-boundary fiber, leaving at least two thirds good. With repeated occurrences, two of the three formal pairings put any chosen repeated occurrences in different colors, forcing intersection. The original factors \(f_af_bf_cf_d\), total-current weight and source-free exterior partition are invariant under formal pairing permutations; only after this RAW weighting is performed does CP14 follow. This is not an average of three separately normalized channels.

Write \(\gamma_f=Q_f(J)\). CP13--CP14 and CP8 prove
\[
 \boxed{\quad
 \frac23\delta_f\le Q_f(I)\le Q_f(J_o)\le\gamma_f\le\delta_f,
 \qquad E[h\mathbf1_{J^c}]=\delta_f-\gamma_f\le\frac13\delta_f .
 \quad}
 \tag{CP15}
\]
Hence at least two thirds of the original collision probability has already been certified before any remaining vacuum component is read. This is a relative assertion; \(\gamma_f\) need not be uniformly positive.

Combining the exact value one on \(J\) with CP11 gives the new all-graph estimates
\[
 \boxed{\begin{aligned}
 \frac23\delta_f
 &\le E(\mathcal C^{\rm cp})^k
 \le\gamma_f+k!(\delta_f-\gamma_f)
 \le\frac{k!+2}{3}\delta_f,\qquad k=1,2,\ldots,\\
 \frac23\delta_f
 &\le E(L^{\rm cp})^k\le\delta_f,\qquad k=1,2,\ldots .
 \end{aligned}}
 \tag{CP16}
\]
For the bounded certificate, use \(L^{\rm cp}=1\) on \(J\) and \((L^{\rm cp})^k\le L^{\rm cp}\le h\). For the first line, \(k!\ge1\), so the expression decreases with \(\gamma_f\); inserting its lower bound proves the last inequality. In particular
\[
 \frac23\delta_f\le E\mathcal C^{\rm cp}=E L^{\rm cp}\le\delta_f .
 \tag{CP17}
\]
No graph-uniform converse \(P_H^{00}(t\leftrightarrow B)\le Cq_t(B)\) has been proved or used. CP17 comes from the already joined branch of this NEW exploration, not a reverse estimate on every residual trial.

The exponential version, with the same distinction, is
\[
 \boxed{\quad
 \frac23\delta_f(e^s-1)
 \le E(e^{s\mathcal C^{\rm cp}}-1)
 \le\frac{\delta_f}{3}
       \left[2(e^s-1)+\frac{s}{1-s}\right],
 \qquad0\le s<1 .
 \quad}
 \tag{CP18}
\]
Indeed the sharper intermediate upper bound is
\(\gamma_f(e^s-1)+(\delta_f-\gamma_f)s/(1-s)\).
The function \(s/(1-s)\) dominates \(e^s-1\) on this interval, as seen termwise in their nonnegative power series, so CP15 gives CP18.

After the original inequalities have been proved, conditioning on \(E_4\) yields
\[
 Q_f(\mathcal C^{\rm cp}=1\mid E_4)\ge\frac23,\qquad
 E[(\mathcal C^{\rm cp})^k\mid E_4]\le\frac{k!+2}{3}.
 \tag{CP19}
\]
For the upper bound, restrict the nonnegative original moment to \(E_4\) before dividing by \(\delta_f\). The conditioning need not preserve any residual independence. Thus the new cost is automatically nontrivial UNDER collision conditioning, while its original mean can still tend to zero.

The FH weighted first-capture bounds also retain the smaller residual factor. For a nonnegative opposite-port observer \(g\), let \(\Lambda_*\) bound its weighted Gram norms on all reached domains, and set the capture \(Y\) and predictable bubble cost \(\mathcal B\) to zero on \(J\). Then
\[
 E\mathcal B=EY\le\Lambda_*(\delta_f-\gamma_f),\qquad
 E\mathcal B^k\le k!\Lambda_*^k(\delta_f-\gamma_f),\qquad
 EY^2\le2\Lambda_*^2(\delta_f-\gamma_f).
 \tag{CP20}
\]
This is a coefficient refinement for the NEW stopped cross-core capture, not a full-cloud second moment or a positive captured-mass lower bound.

## 5. Retaining a pairing-invariant joint window

On the collision record, PB permits any nonnegative coarse function \(\psi\) of the physical multiplicities, complete uncolored component, total counts, and its independently appended compatible residue lift, invariant under permutations of the last three formal occurrences. It excludes the original allocation and distinguished pairing. Its weighted inequality is
\[
 E_{Q_f}[\psi\mathbf1_I]
 \ge\frac23 E_{Q_f}[\psi\mathbf1_{E_4}],
 \tag{CP21}
\]
where \(\psi\) is zero outside \(E_4\). Since \(I\subset J\) and \(\mathcal C^{\rm cp}=L^{\rm cp}=1\) on \(J\), the SAME probability mass lies in the simultaneous native-intersection and new-cost-one event. No pairing invariance of \(\mathcal C^{\rm cp}\) is claimed or needed.

In particular, PB's adopted JW theorem gives a pairing-invariant event \(\mathscr W_R\), of collision-conditioned probability at least \(p_f>0\), on which the EXISTING five-tuple
\((O_R,M_R,\mathcal A_R,\mu_R,\nu_R)\) lies between \(\ell_f\chi_R\) and \(H_f\chi_R\). These are respectively total-odd mass, total mass, full residual-cloud predictable cost and its two existing conditional means. Applying CP21 gives
\[
 Q_R\{\mathscr W_R,\ I_R,\ \mathcal C_R^{\rm cp}=L_R^{\rm cp}=1\}
 \ge\frac{2p_f}{3}\delta_R.
 \tag{CP22}
\]
The cost \(\mathcal A_R\) in that imported five-tuple is not \(\mathcal C_R^{\rm cp}\). The conditional means in it remain the functions defined under the old collision-conditioned CK law; they are not redefined under conditioning on \(I_R\). The PB/JW window supplies no lower mass for either individual original color and no currently open \(\chi_R^2\) second-moment budget. CP22 still has its explicit original factor \(\delta_R\).

Nor can CP11 or CP18 be multiplied by an arbitrary future-dependent \(\psi\) and retain the same right side. The weighted conclusion used here is the deterministic cost-one inclusion combined with CP21, not a new conditional compensator assertion after a full-record selection.

## 6. Fixed-source, free-outer and complete Gaussian passage

This section uses the previously adopted finite-source free-current local convergence and almost sure finiteness of marked positive-union components at the prescribed critical free state. Their complete primary-paper ancestry is not re-proved in this note. The actual-law construction is the same localized record mechanism already audited for NS/FH, with the modified closure checked explicitly.

First fix a finite physical tuple. In the TOTAL positive support \(\operatorname{supp}(n_1+n_2)\), retain the complete components containing \(a\) and \(c\), with each component's internal integer counts in BOTH original colors and both zero crossing counts. Each also contains its own physical-pair partner; if the two components meet they are one component. Let \(K_{\rm phys}\) be the vertex union of these at most two complete TOTAL-support components. They are not the two individually rooted positive components of \(n_1\) and \(n_2\). Every marked odd-union component lies in the corresponding total-support component, so \(U\subseteq K_{\rm phys}\). On the locally finite cubic lattice CP4 queries only edges in its one-step collar. Thus the new exploration terminates almost surely and is determined by a finite colored record. Every specified complete record is a finite-coordinate cylinder. The retained local convergence and no-escape property give atomwise convergence with limiting total mass one, hence total variation of these countable complete records.

On each fixed \((\alpha,\xi)\), \(F,T_-,T_+\) are fixed finite sets. The remaining graph is exactly \(\mathbb Z^3\setminus F\). Its free double vacuum is obtained by conditioning a full-graph double vacuum to have both currents zero on the fixed finite \(F\), an event of positive probability. Its marked components therefore remain finite. Positive atom ratios and free deleted-graph limits pass CP6--CP8 to that actual conditional kernel; no infinite exterior parity record is inserted into the initial sigma-field.

Every subsequent first-hit component contains a minus port. Restoring the queried positive connections puts it inside \(K_{\rm phys}\). Hence the same finite original record determines the entire reached continuation and each actual vertex deletion. On a fixed record the finitely many residual covariances converge; the target Gram matrix has a positive-definite limit by finite energy. Each \(q_i\) and the realized cost converge pointwise. At this FIXED-TUPLE stage use CP11/FH's generic bound \(E[(\mathcal C^{\rm cp})^{2k}\mid a,b,c,d]\le(2k)!\): the joined branch has value one and every remaining hit probability is at most one. The two-thirds enhancement in CP16 requires the full original same-source pairing average and is not a fixed-channel assertion. The generic higher moment supplies uniform integrability for the fixed-tuple \(k\)-th moment. A finite family of record atoms followed by a Cauchy--Schwarz tail bound passes it. After mixing a finite original nonnegative source, CP14--CP16 and their enhanced constants pass as well. Nonnegative exponential Fatou then gives CP18 under that mixed law; no exponential uniform integrability is assumed.

For \(L^{\rm cp}\), apply the same finite-record truncation inside the conditional first-hit experiment at each positive \((\alpha,\xi)\), then use \(0\le L^{\rm cp}\le1\) to average. This identifies the actual conditional-mean function and passes its powers; it does not infer conditional-mean convergence merely from convergence of spin moments. CP13--CP15 are bounded record events and pass directly.

Now fix any real \(R\ge1\), with the ORIGINAL full Gaussian weights \(f=w_R\), \(w_R(x)=\exp[-|x|^2/(2R^2)]\), and original \(V_R,\delta_R\). After the outer limit for finite source support, remove the source cutoff in the same infinite-current kernel. NS22 gives exactly
\[
 \left\|Q_{w_R\mathbf1_{\Lambda_L}}-Q_{w_R}\right\|_{\rm TV}
 =1-\left(\frac{V_{w_R\mathbf1_{\Lambda_L}}}{V_R}\right)^2\longrightarrow0 .
 \tag{CP23}
\]
The closure and continuation, once marks and currents are fixed, do not depend on the coefficients of the source. Summable spin tails give \(V_{\rm cut}\to V_R\) and \(\delta_{\rm cut}\to\delta_R>0\); the same higher-moment truncation passes CP16. All claimed inequalities therefore hold in the actual complete Gaussian experiment at each fixed real \(R\), before any scale or same-SQ limit. For the weighted CP20 take \(g=w_R\mathbf1_{T_+}\) and the retained deterministic bound \(\Lambda_*\le\sup_x\sum_z w_R(z)G(x,z)\le\lambda_R\); this bound and the fixed-\(R\) mass bound \(Y\le\sum_z w_R(z)\) give the corresponding passage.

The PB weighted comparison is applied directly to the already constructed limiting countable collision records. It consequently permits a closed limiting window with atoms at its thresholds. One does not pass a varying finite-box threshold indicator without checking it. Its compatible residue kernel is appended independently of the original coloring conditional on the total record, as in PB; the new parity query uses the original colors and does not change that extension.

For every sequence of real scales, CP17 now gives the exact equivalence
\[
 \delta_R\longrightarrow0
 \quad\Longleftrightarrow\quad E\mathcal C_R^{\rm cp}\longrightarrow0
 \quad\Longleftrightarrow\quad E L_R^{\rm cp}\longrightarrow0.
 \tag{CP24}
\]
The analogous equivalence holds for each fixed positive integer moment in CP16. These are equivalences of already defined lattice quantities; they establish neither a vanishing-defect sequence nor its impossibility.

## 7. Exact corridor and failure boundaries

Use a nearest-neighbor path with vertices \(0,\ldots,L+2\), \(L\ge3\), at one fixed \(t=\tanh J\in(0,1)\). Mark \(0,1,L+1,L+2\). Specify total count one on its two outer tail edges and total count two on each of the \(L\) middle corridor edges. The total positive component is the entire path. This is the credited doubled-corridor fiber from unit 2, now examined under the new complete query and cost.

In the aligned channel \(01\mid(L+1)(L+2)\), both colors have even parity on all middle edges. Thus \(U=\{0,1,L+1,L+2\}\); the query set consists of the two tails and the two immediately adjacent corridor edges. The fixed positive padding on those two boundary edges creates ports \(2\) and \(L\), while the genuine remaining graph contains the intervening path of length \(L-2\). The other port vertices are isolated there. Along the fixed total-count record this last path is occupied, so the actual continuation succeeds and its only nonzero charge is
\[
 \mathcal C^{\rm cp}=L^{\rm cp}=t^{\,2(L-2)}.
 \tag{CP25}
\]
For \(L^{\rm cp}\) this value follows from singleton-target switching after the zero charges on isolated ports. It is a conditional mean before the middle path is read, even though the specified full record later makes that middle hit certain.

In either crossing channel each middle edge is odd in both colors. The complete odd-union closure joins all marks, so \(J_o=J=1\) and both costs equal one. All three raw fibers have \(2^L\) labelled allocations. Therefore, on this pairing-invariant uncolored fiber, the odd-union and queried-support joined fractions are exactly \(2/3\), and
\[
 E[\mathcal C^{\rm cp}\mid\text{coarse fiber}]
 =E[L^{\rm cp}\mid\text{coarse fiber}]
 =\frac{2+t^{2(L-2)}}3.
 \tag{CP26}
\]
This approaches \(2/3\) at fixed finite positive coupling as the finite corridor grows. It proves sharpness for the weighted/fiber lower bound and the cost-one fraction. It is not a claim of sharpness after the complete source sum at fixed three-dimensional critical geometry. The cost upper constants in CP16 are not claimed sharp.

Every channel here has the SAME total-odd support consisting only of the two tails. Thus total-odd closure cannot detect the two successful crossing channels. The example also shows that complete parity revelation leaves a genuine residual vacuum bridge on some positive records, and that one cannot set \(h=1\) merely because the total-current record used later for a comparison lies in \(E_4\).

For a separate original-law limitation, take an edgeless graph with \(N\) vertices and unit source. Then \(V=N\), \(\delta=1/N\), and both new costs are exactly the indicator that all four physical occurrences coincide. Thus every positive integer moment equals \(1/N\), although CP19's conditional cost is identically one. This proves why an automatic positive conditional cost cannot remove the small original normalization. It is not a counterexample to the connected critical cubic problem.

No version of CP17 is assigned to the old minimally balanced NS cost, whose partial cores can fail to contain the complete native components. No inverse-Gram sign, Loewner monotonicity under deletion, source-uniform no-escape rate, or universal pointwise \(p\le2q\) is used. The new stopped capture CP20 is also distinct from any full collision-component or full-cloud \(\chi_R^2\) budget.

## 8. Finite calibration, source depth and next interface

The accompanying [exact checker](../check/complete_parity_native_cost_batch16.py) and [captured result](../check/complete_parity_native_cost_batch16_result.json) use original parity polynomials and exact Bernoulli support padding. There is no current-count cutoff. Five small finite fixtures cover an edgeless graph, an unequal-coupling triangle, an unequal-coupling plaquette, a lollipop with an unqueried cycle, and a six-vertex corridor, with positive nonuniform source coefficients at every vertex.

The final run checks 5,160 complete physical-parity states, 5,112 stopping cylinders and 14,739 queried-padding atoms, including 16 cylinders with a nontrivial unseen vacuum parity space. Every cylinder has the CP6 weight and the full product of the two residual vacuum parity laws. Direct original-support averages and the conditional kernel both equal an independently summed spin fourth defect. The first three new cost moments and bounded-mean moments satisfy CP16 exactly. The six-vertex fixed-total fiber separately has eight labelled allocations in each channel, costs \(1/4,1,1\) at \(t=1/2\), and exact mean \(3/4\). These finite checks calibrate the construction; the all-graph and limiting claims are proved above.

The first preliminary run had only four fixtures. Its cylinders did not leave a nontrivial vacuum parity cycle, so a lollipop fixture was added specifically to test that remaining risk. The preliminary output is retained in the execution ledger; the final checker was then run once. No previous batch's large enumeration was rerun. A subsequent independent review and replay, if performed, are separate from these author executions.

Fresh complete reads for this contribution were the unit's full problem/ENTRY, root AGENTS.md, NS (266 LF), FH (309 LF), FH review (86 LF), and RT (182 LF); PB's canonical main (283 LF) and [complete review](https://github.com/TheorySwampland/ising-model/blob/dd00d5dfbfb0e0529e90ae11a09eb07062a8cdaa/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-pairing-invariant-native-intersection-window.md) (183 LF); and unit 2's native-pairing main (286 LF). The existing NS/FH localization, singleton switching and HP projection facts remain adopted inputs at their recorded historical source depth. This task did not newly read the entire primary no-infinite-current-path paper or re-review all HP ancestry.

For method selection, the 3.3.2 original-law-frontier-comparisons main and the 3.3.3 quadratic-native-prediction-gain and conditioned-hit-Hilbert main texts were read completely. Their downloaded companion reviews were not read for this construction and their inherited source chains are not new CP premises. The GP primary was fetched only for a bounded question/formula search; that is not a complete new GP audit. Root separately reported the late three-terminal-cell reverse theorem; it was not used or duplicated. Exact identities, read ranges, initial tool error, execution records and author freeze are preserved in the native16 source ledger.

The new usable interface is a complete, localizable two-parity record with a bounded covariance-based conditional-mean certificate and a realized first-hit cost both comparable to the original fourth defect. A positive original mean of either would now be equivalent, up to fixed constants, to the desired nonvanishing amplitude. Proving that mean requires a genuine original critical native-geometry input; neither PB's conditional window nor the remaining-vacuum upper budgets supply it. Pure-power normalization, uniqueness of the full-real-mesh field, all original moment/OS obligations and complete Möbius covariance remain separate parts of the open original target.
