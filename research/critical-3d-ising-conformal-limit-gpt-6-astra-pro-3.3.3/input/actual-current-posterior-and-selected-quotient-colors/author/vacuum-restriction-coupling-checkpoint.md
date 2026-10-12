# A paid coupling for a fixed actual two-current query set

Working checkpoint by /root/positive_response_recovery, unit Ising 3.3.3. Hand-derived after the selected-posterior checkpoint and saved before reading the later formal CQA main/review/acceptance. At saving, parent has supplied their fixed locators and identities only. This is not independently reviewed and gives no positive original J or adaptive selected-record lower bound.

The purpose is to replace the factor-free total-parity attempt ruled out by AP7 with an explicit overlap in the actual full-integer query channel. The query set in this lemma is fixed conditional on Omega and marks, before either current is drawn. It is not the random final set of an adaptive ordinary policy.

## 1. A source-path coupling with the same queried total integers

On a finite supported Omega take two feasible sources A and A'=A triangle x triangle y. Suppose a fixed x-y parity path pi exists in Omega minus F, for a deterministic queried edge set F. A repeated target has pi empty. In the exact posterior kappa_{A,Omega}, draw eta uniformly. Put eta'=eta triangle pi; this is the uniform A'-source affine flow, with eta'_F=eta_F.

For every edge off pi, use the same conditional integer draw from AP section 2 under the two posteriors. On each edge of pi, one total parity is odd and the other is even. Couple their respective conditional integer laws in any way; the odd edge is always positive and the even edge is positive with probability tanh J_e. These are their actual odd/even laws, with the modified even zero mass. The resulting N,N' have their correct marginal laws and satisfy N_F=N'_F exactly.

Let omega=supp N and omega'=supp N', I=omega intersect omega' and U=omega union omega'. Their only possible differences are on pi; in particular their F-edge sets are identical. The path is in U, and an edge of pi is in I exactly when its even-side draw is positive. No independent new vacuum is inserted.

## 2. Exact overlap of the real second-vacuum restrictions

Let Z(L) be the vector space over F_2 of even subgraphs of L, and let S_L be its image on F. Put
\[
 r_L=\dim S_L=b_1(L)-b_1(L\setminus F).
 \tag{VR1}
\]
Conditional on N, the actual second-current parity alpha is uniform on Z(omega), so its restriction is uniform on S_omega. The corresponding primed restriction is uniform on S_omega'. A maximal coupling of these two uniform finite laws has equality probability
\[
 \vartheta(\omega,\omega';F)
  =2^{\dim(S_\omega\cap S_{\omega'})
                  -\max(r_\omega,r_{\omega'})}.
 \tag{VR2}
\]
Indeed the common mass at each vector in the intersection is the smaller of 2^{-r_omega} and 2^{-r_omega'}, and it is zero off the intersection. After sampling this restriction coupling, fill each full alpha uniformly in its affine fibre. This preserves each complete vacuum-flow marginal.

On the equality event, conditionally on the shared N_F and shared alpha_F, use the same edgewise Binomial(N_e,1/2) draw conditioned on that parity for n_{2,e} on F. Then both actual queried integer answers (n_1,n_2)_F agree. Off F finish each posterior with its proper conditional binomial allocation. There is no assertion that the hidden full integers agree.

Thus, if K_A^F and K_A'^F denote the true full-integer answer laws on this fixed F given Omega, the explicit coupling proves
\[
 1-\|K_A^F-K_{A'}^F\|_{\rm TV}
       \ \ge\ E\,\vartheta(\omega,\omega';F).
 \tag{VR3}
\]
The expectation is under the preceding genuine total-current coupling. Total variation is the supremum over events. Equality of the total parity restriction alone would omit exactly VR2's vacuum cost.

## 3. A computable connectivity bound for the cost

Since I is a subgraph of omega and omega', and both are subgraphs of U, all with the same F-edge set,
\[
 S_I\subseteq S_\omega\cap S_{\omega'},\qquad
 S_\omega,S_{\omega'}\subseteq S_U .
\]
It follows that
\[
 \vartheta\ge2^{-q_F},\qquad
 q_F:=r_U-r_I\ge0,\qquad
 q_F\le\min\{|F\cap\omega|,\ |\pi\setminus I|\}.
 \tag{VR4}
\]
For the last bound, add the missing pi edges to I one at a time. They are outside F. Adding such an edge either changes neither cycle rank, changes both by one, or changes only b_1(L) by one. The excluded case of changing only b_1(L minus F) is impossible because connectivity in L minus F implies connectivity in L. Hence r_L is increasing, with increment at most one. Also every S_L is a subspace on the common F-edge set. These observations prove both bounds in VR4 without any independence assumption about q_F.

The projection space S_L has an equivalent concrete description. Collapse the connected components of L minus F. A vector on the surviving F edges belongs to S_L exactly when it has even total incident multiplicity at every collapsed component, with F loops contributing twice. Necessity follows by taking the boundary of an even full flow. Conversely any even set of boundary vertices inside a connected component of L minus F can be joined by paths, so every such vector can be completed to an even full flow.

Therefore, if I minus F and U minus F induce the same connectivity partition on the endpoints of the common F edges, then S_I=S_U and
\[
 q_F=0,\qquad \vartheta=1.
 \tag{VR5}
\]
This is a sufficient zero-cost geometry for the genuine vacuum answers. It concerns the unqueried actual supports under the coupling; it is stronger than target connectivity in Omega minus F.

## 4. What is and is not paid

VR1–5 are exact finite handwritten statements for the actual posterior, with a specified coupling of all original integer variables. They give a positive overlap for every fixed finite query set under the path condition, at least the displayed expected rank factor. They do not claim that this factor has a positive scale-uniform limit. The crude 2^{-number of queried positive edges} bound can vanish as the query set grows.

An adaptive ordinary terminal record chooses its final F from the answers. One may write each deterministic-policy leaf as a fixed-answer cylinder, but choosing a different source path or coupling separately after seeing each leaf is not automatically a coupling of the entire record laws. Such an extension must pay its actual conditional probabilities. Likewise agreement of the observed integer answers does not equate hidden j weights depending on unqueried currents. The exact selected kernel S^j_M in CS6 remains required.

This is the concrete attempted positive bridge: enough stable unqueried connectivity gives a cost-one actual query coupling, and the remaining failure is measured by the precise cycle-projection rank defect. No proof here shows that the actual original selected rows place positive normalized mass on that geometry. The critical complete-posterior construction in the previous checkpoint permits fixed finite component calculations to be interpreted in the real model, but does not remove this macroscopic or adaptive cost.

The argument uses AP's real posterior and elementary finite vector-space counting, not a fresh FK parity law. It is an author formation checkpoint with zero independent votes, no mathematical program, no enumeration or simulation, no received helper execution, no remote write and no other-unit edit.
