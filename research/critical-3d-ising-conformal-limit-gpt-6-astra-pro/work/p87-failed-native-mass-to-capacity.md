# Native mass to capacity: bounded failed O3 attempt

Ising 3.3.1; actor `/root/peer_audit_c`; 2026-10-13 UTC. **Failed continuation, not a new theorem or adopted proof input.** The manual support calculation below diagnoses the attempted use of an existing mass quantile. It supplies neither an upper bound on typical capacity nor a counterexample to non-Gaussianity. No independent review or new vote is claimed.

## Original quantity and completed source comparison

The attempt concerns the original critical free nearest-neighbor Ising state on Z3, its original source `w_R(x)=f(x/R)` for fixed nonzero nonnegative smooth compact f, and its Binder deficit `delta_R=-kappa_4(M_w)/(2 V_R^2)`, where `V_R=E M_w^2`. The original ordered pair prior is `w_a w_b G(a,b)/V_R`. Given its marks, the first current is the full sourced integer current. S is its marked odd-edge component. The second original sourced current remains independent with its original ordered prior. Nothing is reweighted by the size or geometry of S.

Four complete source bodies were freshly retrieved at fixed main `5290db959478b408f7aa42750f4d04675517a2fc` and personally read: own NPC main289 LF and its complete **self-review**45 LF; legacy2 NA main368 LF and complete independent review109 LF. NPC does not claim an independent-agent review; NA's old review is a distinct historical object. No present source reading adds a vote to either. Their predecessors and primary papers were not recursively re-audited.

NPC's existing finite trial capacity is
\[
 C_H(w;S)=\sup_{c\ge0,\ c\ne0,\ \operatorname{supp}c\subset S}
       \frac{(\sum_xc_x F_H(x))^2}{\sum_{x,y}c_xc_yG_H(x,y)},
 \qquad F_H=G_Hw.
\]
It retains the full original covariance and its diagonal. NPC6 already gives `delta >= E C_H(w;S)/(4V)`. Its native/augmented comparison uses one native component and a fresh independent augmented component, not two augmented components. The fixed-source free-volume passage is made before growing R.

NPC's coordinate transversal yields the all-integer-scale lower relation `delta_N >= c_f N g(N)/(1+2 sum_{j<=N}g(j))`; its positive limiting magnitude remains unpaid. Under the **additional** two-sided correlation power `G(x,y) comparable to (1+|x-y|)^(-p)`, `1<p<3/2`, that relation gives `delta_N >= c N^(1-p)`. The power hypothesis is not proved for the original model here and is not silently added to O3.

On integer source scales R=N, NA's same conditional-power analysis gives a genuine native mass quantile of size `chi/B`, with `chi=R^(3-p)` and `B=R^(3-2p)`, thus size `R^p`, in a fixed source-scale box. It also gives `E|S intersect I_R| <= C sqrt(delta_R) chi`. This last estimate and the resulting lower bound `delta_R >= c/B^2` are already NA13–16. The proposed route was to turn the larger native mass into more correlation capacity than a coordinate line forces.

## First attempted energy estimate: exact overlap with old NA

Replacing the missing native geometry by its corresponding augmented two-visit upper bound gives only an averaged correlation energy of order `chi B`. Combining that with the mass quantile by Cauchy–Schwarz leads to
\[
 \frac{(\chi/B)^2\chi^2}{V\chi B}
 \asymp \frac{\chi^2}{R^3B^3}
 =B^{-2}\quad(1<p<3/2).
\]
This is the old NA mass consequence, not an improvement. Its endpoint has a separate logarithm; taking p to 3/2 in strict-power constants is not justified. No lower native one-visit identity was found: `P(x in K)=F(x)^2/V` belongs to the augmented component, and its domination of native visits has the wrong direction for the hoped-for lower bound.

## A concrete permitted geometry explains the deterministic failure

The following is a manual diagnostic of a **uniform deterministic** conversion from native mass and diameter to capacity. It is not a claim about the probability of the old mass-quantile event, and it does not disprove an averaged or high-probability improvement.

Choose a positive plateau of f and two original marks a,b on it with b-a equal to n coordinate steps, where n is a fixed small positive multiple of R up to rounding. Let B be a cubic block of even side length ell extending backwards from a, and let P be the n path vertices after a towards b; B and P are disjoint. For fixed `1<p<3/2`, take ell comparable to `R^(p/3)`, with any needed fixed coefficient. For sufficiently large real R the whole set `S=B union P` fits in the plateau. It has diameter of order R and mass of order `R^p`, including any prescribed fixed lower coefficient by enlarging ell's fixed coefficient.

An even-side cubic block has a nearest-neighbor Hamiltonian cycle: start with even rectangular layer cycles and join successive layers by removing a chosen edge in each and using the two matching transverse edges; alternating two distinct available layer edges permits all joins. Take such a cycle through the corner a and add the path to b outside B. This connected edge set has odd degrees exactly at a,b. Assign integer count one to its edges, count zero to all other edges incident to S, and leave the entire exterior current arbitrary with empty source. Its marked odd component is exactly S; even counts, internal integers and the exterior partition have not been discarded from the law, merely fixed to an allowed cylinder value or summed as appropriate for this event.

In a genuine finite free outer graph H its **unconditioned original pair/current event probability** is exactly
\[
 \frac{w_a w_b}{V_H}\,\beta_c^{m}\frac{Z_{H\setminus S}}{Z_H},
 \qquad m=\ell^3+n.
\]
The correlation in the original pair prior cancels the sourced-current normalizer. These Z's are current partitions, equal to normalized spin partitions. Removing all edges incident to S gives
`Z_H/Z_(H minus S) <= exp(beta_c |E_inc(S)|)`, with `|E_inc(S)| <= 6|S|`. Thus the displayed probability is positive and has a fixed-R lower bound independent of the outer volume, for example `c R^(-6) exp[-C(ell^3+n)]`. Here `V_H<= (sum w)^2`, and the two plateau source weights are bounded below. No positive macroscopic probability follows. At fixed R the partition ratio is the expectation of the bounded local factor `exp(-beta_c sum_inc sigma_x sigma_y)`; free-spin convergence passes it and V_H to the original critical state. The second sourced current still integrates to one under its unchanged independent original law.

For the actual infinite covariance, put `F_* = max_(x in S) F(x)` and `g(k)=G(0,k e_1)`. For any nonnegative trial c, let s_B and s_P be its sums on the two disjoint pieces. Keeping the diagonal on P and the lower MMS bound throughout B gives
\[
 c^T Gc\ \ge\ g(3\ell)s_B^2+s_P^2/n.
\]
All discarded cross terms are nonnegative. Weighted Cauchy–Schwarz therefore gives the diagnostic upper bound
\[
 C(w;S)\le F_*^2\,[g(3\ell)^{-1}+n].
\]
Under the same additional two-sided power as the old mass quantile, `F_*<=C R^(3-p)`, `V_R>=c R^(6-p)`, and `g(3ell)^(-1)<=C ell^p`. Because `p^2/3<1`, this yields
\[
 C(w;S)/V_R\le C R^{-p}(R+R^{p^2/3})\le C R^{1-p}\longrightarrow0.
\]
This uses the original covariance and source, not a deterministic stand-in kernel. It shows why mass of order `R^p`, source-scale diameter, connectedness and legitimate parity alone cannot imply a recordwise order-one normalized capacity, even within the real record support and the old power-law hypothesis. The small event-mass bound is not permission to say these geometries carry the fixed positive mass of the old quantile. No average-capacity obstruction has been proved.

## Disposition and limits

The stochastic estimate needed to show that the real native law spreads its mass more effectively was not obtained. I did not prove a native path tortuosity theorem, a cylinder-crossing estimate, a new one-visit lower bound or a spatial energy reduction. Finite energy proves the support statement above, but gives no typicality conclusion. The direct two-visit calculation exactly repeats old NA. This ends the bounded attempt without proposing another abstract sufficient condition as a result.

A general web search supplied only navigation; the attempted primary HTML retrieval of arXiv2509.02850 failed. No assertion from the search snippets, no random-curve regularity theorem and no new external theorem was adopted. An initial combined display of magnetic predecessors was truncated; it is orientation only, not a complete-source claim. The complete ordinary-fold main was also read for orientation but not used as a mathematical premise.

There is no new Binder lower estimate, positive original response, macro-scale probability, pure-power statement or completion of O3. O1–O5 stay OPEN. Programs were restricted to self-written text/JSON/byte/hash/clock administration; all mathematics was manual. No old author/review/acceptance, canonical, peer, shared or remote object was edited. Neither forbidden TCL original directory nor AGENTS2 was accessed. This file is a failed-route checkpoint, not an independently reviewed theorem.
