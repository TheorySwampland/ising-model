# Three-terminal current data: exact exterior gluing and the missing connectivity parameter

Research date: 2026-10-05. Read remote baseline: `10df197ed559d2a7c23c64a5cc2e402040092e0e`. Original obligation investigated: O3, through the multiple-terminal boundary problem left by the articulation calculation. Only the existing pro unit is writable. No original CFT obligation is discharged.

This note identifies the first boundary information missing from an exact spin-marginal reduction. For a source-free block with two terminals, its normalized two-current parity/connectivity signature is completely determined by one spin correlation, on an arbitrary graph with loops. For three terminals the complete signature is determined by the three spin correlations and ONE additional parameter: the probability that three terminals belong to a single component of two sourceless currents. The additional parameter is necessary, not just a choice of parametrization. A star and a triangle can have exactly the same boundary spin law and different values of that parameter, hence different projected marked-current laws.

The signature gives a positive gluing rule and a total-variation stability estimate uniform over arbitrary source-bearing exterior graphs. This is a genuine multiple-terminal composition statement, but it does not by itself compare full augmented-cluster intersection with the physical fourth defect. Intersections hidden inside the eliminated block require additional two-sample data. A separate all-graph bound for collision PROJECTED onto three source sites is proved below; that restriction must not be omitted.

## 1. The block and its unnormalized signature

Let J be a finite zero-field pair-ferromagnetic Ising graph with finite couplings K_e >= 0. Let B be a set of distinct terminal vertices. No source is allowed in J outside B. Write

\[
 z_A=\sum_{\partial n=A}\prod_e\frac{K_e^{n_e}}{n_e!},
 \qquad g_A=z_A/z_\varnothing.
 \tag{1}
\]

All A used below are even subsets of B, with g_empty=1. Thus g_{ij}=E_J sigma_i sigma_j, computed in the FREE block, with all its interior vertices retained. An edge may be labelled separately from a parallel edge; no self-loop is needed.

For a partition pi of B define the normalized boundary weight

\[
 S_J(A,D;\pi)=\frac{1}{z_\varnothing^2}
 \sum_{\substack{\partial n_1=A\,,\partial n_2=D}}
 w(n_1)w(n_2)\,
 1_{\{\operatorname{Part}_B(n_1+n_2)=\pi\}}.
 \tag{2}
\]

The partition records connectivity through the ENTIRE block, including all unmarked components which touch the boundary. Its total over pi is g_A g_D, not one. This normalization matters when the block is attached to an exterior which chooses its boundary parity. Zero-weight sectors can be omitted without conditioning on an impossible event.

The only graphical inputs are ordinary finite switching, the one-visit identity, GKS, and the component factorization in Aizenman--Duminil-Copin, arXiv:1912.07973v4, Section 3.1 and Appendix A.1--A.2. The uses of that paper are finite-graph statements, not its four-dimensional scaling theorem. Its partial source-monotonicity lemma is not a general FKG assertion for currents. CJN coupling monotonicity is not used. The exact derivations needed here are given below.

## 2. Two terminals close exactly, even in a looped block

For B={1,2}, put g=g_{12}. There are only five potentially nonzero entries of (2):

| Current source sectors | Boundary partition | Weight divided by z_empty squared |
|---|---|---|
| empty, empty | 1 / 2 | 1-g^2 |
| empty, empty | 12 | g^2 |
| 12, empty | 12 | g |
| empty, 12 | 12 | g |
| 12, 12 | 12 | g^2 |

Indeed an individual current with sources 12 connects these terminals, so the last three entries are their whole sector weights. Switching gives P^{empty,empty}(1 connected to 2)=g^2, proving the first two.

These are precisely the five weights of one edge with tanh(K_eff)=g after division by its empty-current partition function squared. Therefore replacing ANY source-free two-terminal block by that effective edge preserves not only the outside spin law but also the full projected two-current connectivity law, for every source configuration outside the block. The finite positive gluing argument in Section 4 proves this assertion without assuming the block is a path or series-parallel.

This does not preserve intersection of two independently sampled clusters INSIDE the removed block. The earlier [serial-refinement calculation](serial-refinement-current-contact.md) already gives an exact example of that distinction. In this section the word projected always means that only vertices outside the deleted interior remain observable.

## 3. Three terminals: a complete table with one extra scalar

Let B={1,2,3}; abbreviate g_{12}=a, g_{13}=b, g_{23}=c and set

\[
 \tau_J=P_J^{\varnothing,\varnothing}
                (1,2,3\text{ all connected}).
 \tag{3}
\]

The even source sectors are empty,12,13,23. Their 16 ordered pairs and the five partitions of three terminals give 80 entries. Exactly the following 29 entries can be nonzero; every omitted entry is zero. In rows indexed by ij, let k denote the third terminal.

| Source sectors (A,D) | Partition | S_J(A,D;pi) |
|---|---|---|
| empty, empty | 1 / 2 / 3 | 1-a^2-b^2-c^2+2 tau |
| empty, empty | ij / k | g_ij^2-tau |
| empty, empty | 123 | tau |
| ij, empty or empty, ij | ij / k | g_ij-g_ik g_jk |
| ij, empty or empty, ij | 123 | g_ik g_jk |
| ij, ij | ij / k | g_ij^2-tau |
| ij, ij | 123 | tau |
| P,Q distinct nonempty pairs | 123 | g_P g_Q |

**Theorem 1.** This table is exact for every finite block J as above. In particular (a,b,c,tau_J), together with the irrelevant common partition factor z_empty squared, is a complete signature for projected two-current gluing on three terminals.

**Proof.** In the empty/empty sector, each pair connects with probability g_ij^2 by switching. An intersection of any two pair-connection events is exactly the triple event, so inclusion-exclusion gives the first three rows. In sector ij/empty, the pair is forced to connect; the one-visit switching identity gives the unnormalized all-three weight g_ik g_jk, and subtraction from the total g_ij gives its complement. In sector ij/ij, switching the pair between the two currents, with any function of their SUM retained, identifies its weights with those in the empty/empty sector restricted to i connected to j. This gives the next two rows. If P and Q are distinct nonempty pairs, their forced paths share a terminal, so their union connects all three. Its entire weight is g_P g_Q. These arguments include disconnected graphs and vanishing sectors at the level of unnormalized sums. QED.

The table alone imposes

\[
 \max\{0,(a^2+b^2+c^2-1)/2\}\le\tau
       \le\min\{a^2,b^2,c^2\},
 \qquad a\ge bc,\ b\ge ac,\ c\ge ab.
 \tag{4}
\]

These are necessary nonnegativity conditions, not a claim that every table satisfying them is realized by a graph.

### An extremal star and an exact deletion-loss identity

There is the stronger lower bound

\[
 \boxed{\tau_J\ge abc.} \tag{5}
\]

To check its precise input, assume a>0 and in the ij=12/empty experiment let E be the event that the component C_3 avoids both 1 and 2. The endpoints 1 and 2 are connected in both the 12/empty and 12/12 experiments. The finite component factorization of ADC Lemma A.1 gives

\[
 P^{12,12}(E)
 =E^{12,\varnothing}
   \left[1_E\frac{g_{12}^{J\setminus C_3}}{a}\right]
 \le P^{12,\varnothing}(E).
\]

Here the correlation in the numerator is in the FREE DELETED graph, with unchanged surviving couplings. GKS gives its upper bound by a. Using the table or one-visit switching on the complementary triple event proves the more informative identity

\[
 \boxed{\tau_J-abc
  =a^2E_J^{12,\varnothing}
       \left[1_E\left(1-\frac{g_{12}^{J\setminus C_3}}{a}\right)\right]
  \ge0.} \tag{6}
\]

If a=0, the pair upper bound in (4) gives tau=0 and abc=0, so (5) remains valid without a division. Equation (6) is not an assertion that all current events are monotone under addition of sources, and not an import of a cumulant coupling derivative.

When a,b,c>0 and the three GKS inequalities are strict, define a three-spoke star with one hidden central spin and

\[
 t_1=\sqrt{ab/c},\qquad
 t_2=\sqrt{ac/b},\qquad
 t_3=\sqrt{bc/a}.
 \tag{7}
\]

All t_i lie strictly between zero and one. Its boundary spin correlations equal a,b,c, so its entire boundary spin law equals that of J: a spin-flip-symmetric law on three signs is determined by these three pair moments. In the star, two sourceless currents have independent edge supports with probabilities t_i^2, hence tau_star=t_1^2 t_2^2 t_3^2=abc. Thus (5) is sharp at fixed boundary spin law. Equality cases in (7) are limiting locked-spoke constructions, not finite couplings disguised as finite ones. The excess tau-abc is not a count of graph cycles; source-free one-terminal loops can leave it unchanged.

## 4. Positive gluing with arbitrary source-bearing exteriors

Let an exterior K and a block J have exactly B in common and no common edges. All source marks and source weights are on V(K), including possible marks on B; the interior of J is source-free. The exterior can have arbitrary loops, arbitrary size, arbitrary finite nonnegative couplings, and source weights throughout. Neither model is replaced by a new boundary condition at its observation boundary.

Restrict a pair of global currents to K. Internal exterior source constraints must hold. The remaining parity discrepancy at B determines the two even boundary sectors A,D required in J. For each exterior support configuration, multiply its weight by z_empty(J)^2 S_J(A,D;pi), add the equivalence relations in pi to its connectivity, and sum over pi. This is an exact positive contraction: edge weights factor on the two disjoint edge sets, parity adds modulo two at B, and global connectivity on V(K) is the join of the exterior connectivity with pi. Every boundary-touching component is included, not only the one initially containing a mark.

In particular, the original source mixture has raw marked weight w_x w_y w(n_1)w(n_2)/(v_H z_empty(H)^2), because the endpoint correlation cancels the sourced-current normalizer. For x=y the mark remains and the same cancellation holds. Thus the contraction includes the actual source weights, rather than a source tilt applied after an unrelated coupling.

**Theorem 2.** Let J and J' have the same three spin correlations a,b,c>0, with parameters tau and tau'. For every such exterior and every nonzero nonnegative source on it, the two models have identical outside spin laws, source distributions, variances, and fourth cumulants. The laws of the full marked double-current components PROJECTED onto V(K) satisfy

\[
 \boxed{\|\mathcal L(C\cap V(K))-
              \mathcal L(C'\cap V(K))\|_{TV}
       \le \min\{1,L(g)|\tau-\tau'|\},
 \quad L(g)=\max\{3,a^{-2},b^{-2},c^{-2}\}.} \tag{8}
\]

TV denotes one-half of the l1 distance. The same estimate applies to the full projected connectivity partition with marks, and not just the single component. For two independently sampled projected source clusters, their intersection probabilities differ by at most twice the right side of (8), clipped at one.

**Proof.** Equality of boundary spin laws makes the conditional partition functions over the interior proportional by a constant independent of boundary spins. Thus grafting preserves every outside spin marginal and hence the source endpoint mixture. Alternatively, in current coordinates, the total weight of the block in sector (A,D) is z_empty(J)^2 g_A g_D. After normalization, exterior currents and all source marks can be coupled identically in the two models: the common partition factor cancels, and g_A g_D is identical. Conditional on these outside currents and the sectors, only the distribution of pi can change. From the table its exact TV change is

\[
 \begin{cases}
 3|\tau-\tau'|,&A=D=\varnothing,\\
 |\tau-\tau'|/g_P^2,&A=D=P\ne\varnothing,\\
 0,&\text{all other sectors}.
 \end{cases} \tag{9}
\]

The first value comes from changes (2,-1,-1,-1,1)(tau-tau') in the five empty/empty partition weights. The second comes from the two changes (-1,1)(tau-tau') in sector P/P, divided by its mass g_P^2. A maximal coupling of the finite partitions followed by the same connectivity join proves (8). Averaging uses the TRUE sector probabilities in the source-weighted exterior experiment. For two independent samples use the product-measure TV bound. There is no source-size factor hidden in (8). QED.

At fixed g the law of any projected configuration is affine in tau, because its numerator is affine and its normalization uses only g_A g_D. Consequently a collision probability for two independent projected clusters is quadratic in tau. Formula (8) can be sharpened using the actual exterior probabilities of the four diagonal sectors in (9); the displayed bound is uniform over them. Constants deteriorate if terminal correlations tend to zero. If a correlation is zero, omit its impossible sector; tau is then forced to zero, and the table is already fixed.

The corresponding two-terminal statement has zero error at equal g, by Section 2. Thus three is the first number of terminals at which the full boundary spin law fails to determine projected double-current connectivity. The statement concerns source-free interiors: interior source marks must instead be retained as additional boundary data.

The full augmented-cluster collision A is NOT a projected observable. Two different samples can first meet inside the removed block while their projections are disjoint. Even the two-terminal signature does not retain that two-sample interior overlap; the earlier serial-refinement example already proves this. The three-terminal table and (8) cannot be used as an upper bound on that missing event.

## 5. A sharp distinction under exact star-triangle spin equivalence

Take a triangle on B with all edge tanh parameters equal to 1/3. Compare it with the three-spoke star whose three edge tanh parameters are sqrt(3/7), with zero source weight on its center. Both have

\[
 g_{12}=g_{13}=g_{23}=3/7,
 \quad P(\sigma_B=s)=\frac18
      [1+\tfrac37(s_1s_2+s_1s_3+s_2s_3)].
 \tag{10}
\]

This is equality of all eight boundary probabilities, not merely a covariance approximation. Nevertheless exact current sums give

\[
 \boxed{\tau_{\rm star}=27/343,\qquad
         \tau_{\rm triangle}=5/49=35/343.} \tag{11}
\]

The normalized tables therefore differ by 8/343. With equal source weights on the three terminals, the physical fourth defect is the same, namely 379/507. The projected source-cluster collision is

\[
 A_{B,\rm star}=981115/1217307,\qquad
 A_{B,\rm triangle}=6649/8281,
\]

\[
 \boxed{A_{B,\rm star}-A_{B,\rm triangle}
                  =3712/1217307>0.} \tag{12}
\]

For clarity, the FULL star collision is 2941/3549, larger than its own projected collision. The triangle has no hidden interior, so its full and projected collisions agree. None of these values violates the physical factor-two comparison. This example instead refutes a closure of projected current geometry using only an exact spin marginal, even when that marginal is itself an ordinary ferromagnetic triangle. Its radical star couplings cause no numerical uncertainty: all surviving boundary-current weights have even total radical degree and are evaluated as rational numbers.

## 6. A general projected source inequality on three sites

Let H now be any finite zero-field ferromagnetic graph and let a nonnegative source w be supported on three distinct sites B, zero on all other vertices. All hidden vertices stay in H. Set v=E M_w^2, D=-kappa4(M_w), delta=D/(2v^2). Take the original same-source mixture with ordered pair probability w_i w_j g_ij/v and one sourceless partner, retaining repeated marks. Let C be its full marked component and

\[
 A_B=P((C_1\cap B)\cap(C_2\cap B)\ne\varnothing).
\]

Multiplying the projected component law by v gives masses mu. With {i,j,k}=B, the exact table yields

\[
 \mu(\{i\})=w_i^2(1-g_{ij}^2-g_{ik}^2+\tau),
\]
\[
 \mu(\{i,j\})=(w_i^2+w_j^2)(g_{ij}^2-\tau)
                +2w_iw_j(g_{ij}-g_{ik}g_{jk}),
\]
\[
 \mu(B)=\tau\sum_iw_i^2+
                2\sum_{i<j}w_iw_jg_{ik}g_{jk},
 \quad \sum_S\mu(S)=v. \tag{13}
\]

All g and tau are those of the COMPLETE graph H, not a free three-site induced model. Counting the only disjoint projected pairs (two different singletons, or a singleton and its complementary pair) gives

\[
 \boxed{-v^2\frac{d A_B}{d\tau}
       =2\sum_iw_i^2\mu(B\setminus\{i\})\ge0.} \tag{14}
\]

At fixed boundary spin law, the projected collision is thus nonincreasing in the allowed triple-connectivity parameter. In particular its maximum among realizable signatures is achieved by the star in (7), with the usual limiting convention. This does not order the individual component laws by inclusion: their pair-visit probabilities are fixed while their triple probability changes.

There is also an all-source reverse bound which does not need a star comparison:

\[
 \boxed{A_B\le2\delta-\frac{\sum_iw_i^4}{v^2}.} \tag{15}
\]

To prove it, expand F_B=D-v^2 A_B as a quartic polynomial in the three source weights. Its diagonal coefficient is one, and the coefficient of w_i^3 w_j is 4g_ij. For a=g_ij,b=g_ik,c=g_jk, the two other coefficient types are

\[
 [w_i^2w_j^2]F_B=4a^2+2a^4-2(b^2-\tau)(c^2-\tau)\ge0,
\]
\[
 [w_i^2w_jw_k]F_B
      =4[3ab-(a^2+b^2-\tau)(c-ab)]\ge0. \tag{16}
\]

For the first, 0<=tau<=min(b^2,c^2) and bc<=a give (b^2-tau)(c^2-tau)<=b^2c^2<=a^2. For the second, c>=ab and a^2+b^2-tau>=0; moreover (a^2+b^2)c<=2ab by ac<=b and bc<=a. Hence the subtracted term is at most 2ab. These are just finite GKS inequalities. All fifteen source monomials are covered by these cases, proving F_B>=sum_i w_i^4. The argument remains valid with zero source weights or vanishing correlations.

Equation (15) is about collision on the THREE SOURCE SITES. The full A may count many additional meetings at hidden vertices. Replacing A_B by A is not justified by (15), and no claim delta<=A_B is needed. Nor may three macroscopic block magnetizations be substituted for the three binary spins. The source support in the original continuum question grows with scale, and this fixed-three-site result is not a non-Gaussianity theorem for that field.

## 7. Scope and verification

The positive contribution to the original route is exact multiple-terminal boundary bookkeeping and a quantified exterior stability bound, together with an explicit obstruction to a spin-only current renormalization. The graph-uniform full A<=2delta comparison and a positive critical two-current meeting estimate remain open. To use these interfaces on growing regions would require bounds on the extra parameters and on cross-sample interior intersections, with errors controlled in the original source normalization. No such scale estimate is supplied here. Pure-power normalization, full-limit uniqueness and special conformal covariance are unchanged.

The standalone checker computes all parity/connectivity entries by summing the five edge states, and independently obtains correlations and triple connectivity from spin partition functions and induced-component recurrences. It checks the entire table on looped and disconnected examples, all source formulas with repeated marks, the projected inequality, and the exact star-triangle comparison. Its radical calculation uses even powers only. Separate direct all-multiplicity calculations of glued source-bearing exteriors verify the positive contraction and TV estimate. There is no current cutoff, fitted critical parameter, floating sign test, or Monte Carlo certificate.

A preliminary attempt to certify a cube with an arbitrary maximized two-port interior-contact weight did not establish a positive-source inequality. Its coefficient and linear-program explorations are not proof inputs and are not reported as a counterexample to a physical graph inequality. This note uses the exact interface derivation instead. General statements rest on the written proof and explicitly cited finite switching/GKS inputs; no independent-agent, proof-assistant, whole-history, or literature-priority certification is claimed.
