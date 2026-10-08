# Exact deletion semigroup and marked-component Laplace transforms

Research batch 38, 2026-10-08 UTC, unit Ising 3.3.2. Author: branch_energy_audit. Root suggested the deletion-semigroup direction; occupied_proof_review had earlier supplied a finite commuting/idempotent-kernel observation. The complete marked-law and Markov derivation below is this new contribution, not an independent review of itself. The [complete reconstruction review](review-deletion-semigroup-marked-laplace.md) by occupied_proof_review discloses that earlier input and its other roles. The [source index](../input/batch38-source-index.json) binds the exact raw manuscript and editorial map. The finite identities retained in HP/SM/SB are credited below; no historical novelty is asserted for the semigroup construction. All conclusions here are finite-volume unless explicitly called a possible later passage.

## 1. State space and complete-current factorization

Fix a finite loopless free zero-field ferromagnetic graph H=(V,E), finite nonnegative pair couplings, and deterministic rates g_z>=0. For a domain A subset V, keep its original induced couplings. Write Z_0(A) for its sourceless current partition function and Xi(A)=Z_0(A)^2. Sample exactly two independent original sourceless integer currents in A, with the usual factorial weights. Their full positive-union connected components form a partition Pi_A, including isolated vertices.

For nonempty S subset V, let c(S) be the sum of the two-current weights in H[S] over pairs whose two boundaries are empty and whose positive union is connected with vertex set S. In particular c({z})=1. Zero weights cause no difficulty. Complete-component factorization gives
\[
 \Xi(A)=\sum_{\pi\ {\rm partition\ of}\ A}\prod_{C\in\pi}c(C),
 \qquad
 P_A^{00}(\Pi_A=\pi)=\frac{\prod_{C\in\pi}c(C)}{\Xi(A)}.                 \tag{DS1}
\]
Every crossing edge has count zero in both currents. Conditional on a complete component and its full integer record, the complement has exactly two fresh independent original sourceless currents on the induced complement. Its law depends on the removed vertex set, not the internal record. Summing over internal records proves the same assertion conditional on that vertex set. These are direct factorizations of the original current weights, not current positive association.

Define a kernel on functions of domains by
\[
 (K_z h)(A)=
 \begin{cases}
 E_A^{00}h(A\setminus C_z),&z\in A,\\
 h(A),&z\notin A.
 \end{cases}
 \qquad
 L_g=\sum_{z\in V}g_z(K_z-I).                                      \tag{DS2}
\]
The sum equals the problem's sum over z in A.

For a fixed domain, first revealing C_z and then, if needed, the w-component in the true complement has exactly the same law as revealing C_z union C_w in the original pre-sampled partition. The latter union does not depend on the order. Therefore, as operators on all domain functions,
\[
 K_z^2=K_z,\qquad K_zK_w=K_wK_z.                                   \tag{DS3}
\]
When w belongs to C_z, its second kernel is the identity because w has already been removed. This case is necessary for the idempotence and commutation formulas.

## 2. A genuine Markov realization by component clocks

Independently of Pi_H, give every vertex z an independent exponential clock of rate g_z (an infinite waiting time if g_z=0). Remove each original component as soon as the first clock among its vertices rings. Conditional on the original partition, distinct components have independent exponential removal times with rates
\[
 g(C)=\sum_{z\in C}g_z.
\]
Let A_t be the remaining vertex set. Conditional on Pi_H, surviving components are independently retained with probability e^{-t g(C)}.

For a fixed candidate remainder A, the exact marginal is
\[
 P(A_t=A)=
 \frac{e^{-t g(A)}\Xi(A)}{\Xi(H)}
 \sum_{\pi\ {\rm partition\ of}\ H\setminus A}
      \prod_{C\in\pi}c(C)(1-e^{-t g(C)}).                           \tag{DS4}
\]
A component crossing A and its complement cannot occur on this event. Inside A the survival factor is
\[
 \prod_{C\in\Pi_A}e^{-tg(C)}=e^{-t g(A)},
\]
independent of the internal partition. Thus conditional on A_t=A, the unexposed currents inside A have their original free double-vacuum law, including the complete integer counts.

The same argument holds with the full observed deletion history: each already deleted component contributes only its own current weight and a clock density g(C)e^{-s g(C)} at its removal time, while every current component remaining at time t contributes the common factor e^{-tg(A_t)}. None of these factors tilts the internal current record of A_t. The surviving vertex clocks are memoryless and independent of that record. The deletion process is consequently Markov, with generator exactly L_g. It is not merely a one-time mixture having the right marginal.

Algebraically, DS3 gives its transition operator
\[
 P_t^g=e^{tL_g}
   =\prod_{z\in V}\bigl[e^{-tg_z}I+(1-e^{-tg_z})K_z\bigr].           \tag{DS5}
\]
Equivalently, independently mark vertices with probabilities 1-e^{-tg_z} and delete the union of the original current components containing any mark. The finite product and the component-clock construction agree exactly.

The kernels K_z are positive Markov operators. The commuting idempotents Delta_z=I-K_z are not positive operators on arbitrary functions. In particular DS3 does not permit applying -L_g to an arbitrary pointwise inequality.

## 3. A marked-component clearing lemma

There is a useful class of domain observables beyond formal generator rewriting. Fix a finite list of ordered physical marks x, with nonnegative coefficients a(x) that are restricted unchanged to each domain. Let the two source sets A_1(x),A_2(x) be supported on these marks and have even cardinality. Let U be the union of all positive-union components carrying at least one physical mark. Repeated physical marks remain present even when their parity cancels.

Let E be the same function, in every ambient domain, of the ordered marks and the complete current records in U. Consider the unnormalized-positive observable
\[
 h(B)=\frac1{Z_0(B)^2}
 \sum_{x\ {\rm in}\ B}a(x)
 \sum_{\partial n_1=A_1(x),\,\partial n_2=A_2(x)}
      w_B(n_1)w_B(n_2)\,1_E.                                     \tag{DS6}
\]
If h(H)>0, let nu_h be its normalized marked-current law in H.

For any deterministic set S of query vertices, complete-component factorization proves
\[
 \left(\prod_{z\in S}K_z\right)h(H)
       =h(H)\,\nu_h(U\cap S=\varnothing).                          \tag{DS7}
\]
Here is the normalization argument. On the avoidance event, every component hit by a query is unmarked and has zero boundary in each current. Its internal two-current weights are exactly the vacuum weights in the deletion kernel. Multiplying the kernel weight by the complement value h cancels the complement factor Z_0(B)^2. The resulting sum is precisely the original marked-current numerator on the avoidance event, divided by Z_0(H)^2. Conversely every record on that avoidance event decomposes uniquely this way. The event E is unchanged because it only uses the untouched marked components. Iterating the one-query factorization, or using DS3, proves the stated formula.

Expanding the finite commuting product DS5 now gives the exact Laplace transform
\[
 P_t^g h(H)=h(H)\,E_{\nu_h}e^{-t g(U)}.                            \tag{DS8}
\]
Indeed, conditional on U, all independent marks must avoid U. The probability of this is exactly e^{-t g(U)}. The marked-current mixture is precisely nu_h on H with its already specified event E; no further endpoint retuning or event conditioning is introduced.

More generally, for nonempty S, inclusion-exclusion in DS7 yields
\[
 \left(\prod_{z\in S}\Delta_z\right)h(H)
       =h(H)\,\nu_h(S\subset U).                                 \tag{DS9}
\]
Repeated Delta_z factors are handled by idempotence, matching repeated query indicators. Thus
\[
 (-L_g)^k h(H)=h(H)E_{\nu_h}g(U)^k,\qquad k=0,1,2,\ldots.           \tag{DS10}
\]
All sums, expectations and derivatives are finite or absolutely summable at fixed H. If h(H)=0, the positive numerator vanishes and DS7--DS10 are read in their undivided form, without inventing a conditioned law.

## 4. Exact original-law applications

Fix a nonzero nonnegative source f. It is independent of the rates g until we explicitly set g=f. Set
\[
 V(A)=\langle X_{f|A}^2\rangle_A,\quad
 D(A)=-\kappa_{4,A}(X_{f|A}),\quad
 F_z(A)=\langle X_{f|A}\sigma_z\rangle_A,\quad
 q_z(A)=-\kappa_{4,A}(X_{f|A},X_{f|A},X_{f|A},\sigma_z).
\]
The last two quantities are zero when z is absent.

The standard pair and four-point connected-current expansions put each of V,D,F_z,q_z in DS6:

* For V, nu_h is the original ordered f-pair source law followed by one pair-source current and one independent vacuum. Its marked union is the complete occupied component K of the physical pair; coincident endpoints retain a root.
* For D, use twice the original ordered same-f four-source connected numerator. Its normalized law is exactly the original two-sourced-current law conditioned on all four physical marks joining. The normalization is D/(2V^2), including all repeated marks.
* For F_z, use the original f,delta_z pair-source-plus-vacuum law. Its marked component contains the physical z.
* For q_z, use the original nonnegative mixed fourth source (f,f,f,delta_z), conditioned on physical joining, where the undivided numerator is twice the connected mass. This law is omitted if q_z=0.

In particular, with g=f,
\[
 \boxed{P_t^f V(H)=V(H)E_{Q_f^{\rm pair+vac}}e^{-tM_f(K)},\qquad
 P_t^f D(H)=D(H)E_{\widehat Q_f^{\rm four}}e^{-tM_f(K)}.}           \tag{DS11}
\]
The two laws in this display are different. The second is precisely the critical collision law whose second moment is the remaining SB gate. The semigroup does not transfer the first law's estimates to the second.

Similarly,
\[
 P_t^g F_z(H)=F_z(H)E_{\nu_{F_z}}e^{-tg(K)},\qquad
 P_t^g q_z(H)=q_z(H)E_{\nu_{q_z}}e^{-tg(K)}.                       \tag{DS12}
\]
These are exact positive Laplace representations, with original physical sources.

There is also a useful normalization check. V(A)^2 is represented by two original sourced currents with the original ordered four endpoint density, without imposing joining. Its marked union U is the union of the components carrying all four physical marks, potentially more than one component when they do not join. Therefore
\[
 P_t^g[V^2](H)=V(H)^2 E_{Q_f^{\rm four}}e^{-tg(U)}.                \tag{DS13}
\]
This is P_t applied to the pointwise square, not (P_t V)^2. On the joining event U=K, twice its original numerator gives the second equality in DS11.

The retained singleton identities are recovered directly:
\[
 \Delta_zV=F_z^2,\quad \Delta_wF_z=F_wG_{zw},\quad
 \Delta_zD=2T_z.                                                  \tag{DS14}
\]
DS9 applied to D also gives Delta_w Delta_z D=2T_{zw}, and all higher queried-visit identities in the same physical law. No arbitrary additional event is inserted into a singleton switching identity; DS7 gives the separate full-component factorization.

## 5. Quadratic loss, the product obstruction and the open budget

Now take the rates g=f. Write
\[
 R(A)=\sum_zf_zF_z(A)^2,\qquad
 \Phi(A)=\sum_zf_zF_z(A)q_z(A),\qquad
 \Psi(A)=\sum_zf_z\Gamma_z(A),
\]
with Gamma_z the expectation of the square of the scalar variance loss in A. The exact generator relations are
\[
 L_fV=-R,\qquad
 L_f(V^2)-2V L_fV=\Psi,\qquad
 -L_fD=4\Phi-6\Psi,\qquad
 \mathfrak B_f(H)=-L_f\Psi(H).                                   \tag{DS15}
\]
The last two identities are precisely the retained SM/SB identities, with the square inside the expectation. They are not new sign assertions.

DS11 supplies their real moment interpretation:
\[
 (-L_f)D=D E_{\widehat Q_f}M_f,\qquad
 (-L_f)^2D=D E_{\widehat Q_f}M_f^2.                               \tag{DS16}
\]
Combining DS15--DS16 gives
\[
 D E_{\widehat Q_f}M_f^2
      =4(-L_f)\Phi-6\mathfrak B_f,
\]
which is the earlier exact SB remainder formula. The semigroup identifies the whole positive spectral measure behind the moment, but does not bound its second moment.

The domain monotonicity of F_z and q_z proved by finite GKS and the independent fourth-clock theorem implies Phi(A)<=Phi(H), and thus (-L_f)Phi>=0. It does not prove that Gamma_z or Psi is domain monotone.

In particular, DS12 cannot be multiplied to obtain a formula for P_t(F_z q_z). The same deletion kernel acts on both factors, while their separate marked-current representations each already have denominator Z_0(A)^2. Their product has denominator Z_0(A)^4. Multiplying by the double-vacuum deletion weight cancels only one factor Z_0(A)^2, leaving a genuine remaining-domain normalizer. Even cancelling the redundant vacuum partition factor in the pair representation of F_z leaves an inverse Z_0(A) factor. Replacing the remaining normalizer by a fixed reference or by independent deletion would change the law.

The exact all-time product identity is only
\[
 \begin{aligned}
 \Phi(H)-P_t\Phi(H)
 =\sum_z f_z\{&
 F_z(H)[q_z(H)-P_tq_z(H)]\\
 &+q_z(H)[F_z(H)-P_tF_z(H)]\\
 &-E[(F_z(H)-F_z(A_t))(q_z(H)-q_z(A_t))]\}.
 \end{aligned}                                                   \tag{DS17}
\]
The last expectation is nonnegative by the finite domain comparisons. Differentiating DS17 at zero recovers the SB cross-loss term; discarding it in the wrong direction would lose the remaining issue.

There is one useful boundary on what is already controlled. From DS14,
\[
 (-L_f)R
 =2\sum_{z,w}f_zf_wF_zF_wG_{zw}
   -\sum_{z,w}f_zf_wE_w^{00}(F_z-F_z^{A\setminus C_w})^2.
\]
This identity is evaluated at a domain A, with all displayed quantities taken in A. Because the realized loss satisfies 0<=F_z-F_z^{A\setminus C_w}<=F_z, the right side lies between one and two times its first sum without the coefficient two. In particular,
\[
 0\le(-L_f)^2V\le2F_*^2V.
\]
This reproduces the older occupied two-visit moment bound under the pair-plus-vacuum law. It is not a collision-conditioned moment bound.

Let D_t=P_tD. DS11 gives complete monotonicity and
\[
 (\log D_t)''=\operatorname{Var}_{\widehat Q_{f,t}}(M_f)\ge0,
 \qquad
 \widehat Q_{f,t}\propto e^{-tM_f}\widehat Q_f .
\]
This supplies lower curvature, not an upper curvature estimate at t=0. The required bound D_t''|_{t=0}<=C F_*^2D is exactly the unresolved second-moment question. The pointwise inequality -L_fD<=4F_*D does not allow applying -L_f as an order-preserving operator. Its valid positive-semigroup consequence is only the lower Laplace bound P_tD>=e^{-4F_*t}D, consistent with the known first moment.

Thus this contribution proves the Markov realization and exact original-law Laplace formulas. It proves neither Psi excessivity nor a uniform bound on the critical negative part of mathfrak B_f. It also supplies no positive Binder amplitude or native odd-component lower event.

## 6. Source, role and limit boundary

The exact complete-component factorization and singleton clearing inputs are the same actual free-current inputs retained in HP and reproduced in SM/SB. The adopted own finite texts are SM, blob c979d46cbec1fa60fd524d72a55d55d31984e2a8, and SB, blob 858e202d49151814556553d45359d31920710184. Both complete texts were available and read in the recent work; this derivation does not claim a fresh primary-paper audit or a new independent review of my earlier SB contribution.

The connected-activity decomposition in DS1 is also the decomposition already used in my PA contribution, work/weighted-partition-average-calibration.md, published canonical blob eba7d8d8f368d18fbce0252b6ca6ff8a5e038ef1. It is reconstructed directly here, not claimed as a new formula or a fresh complete PA review.

The fourth-domain comparison used only in DS17 and the monotonicity of Phi is the independent finite clock proof, blob 4b31d0e121b4678328a042b8ca4518afc62bb4b0, completely reread in the immediately preceding CJN impact check. No rejected restricted-coefficient assertion is used.

All formulas here are for finite H and fixed rates/source. DS11 can be a starting point for a separately justified fixed-source outer-volume passage using the already retained complete-record law, but no infinite graphical construction or simultaneous large-scale limit is asserted in this note. At its author-draft freeze no numerical test, external new theorem, remote write or file modification had been used. The complete frozen text was subsequently saved exactly as Git blob 209bf1578c823a0e84f25ac033cae95dd10375bd under limited preservation authority and fetched back in full. The [complete reconstruction review](review-deletion-semigroup-marked-laplace.md) and [source index](../input/batch38-source-index.json) record the separate review, its input overlap and the later canonical binding. The original critical problem remains open.
