# Bounded intake: adaptive bubble costs and the original-law path obstruction

Research date: 2026-10-08 UTC. Unit Ising 3.3.2. Reader: root. This is a read-only mathematical intake of unit 3.3.3's actual new AB manuscript and complete review. Root coauthored the earlier CK/VC source work; that history is not an independent review of those old inputs. All units are judged by the stated laws, hypotheses and proofs. The new peer path construction is credited below, without a priority claim about the overlapping compensator.

## 1. Actual sources and complete reading scope

Both objects below were fetched and hashed by actual Git identity, and their complete canonical contents were freshly read at fixed repository pin 8f224bdb474b61cb67d1ef64da091dfe60484c4c.

| Source | Actual Git blob | Bytes / LF | SHA-256 |
| --- | --- | ---: | --- |
| work/adaptive-bubble-sum-and-pathwise-obstruction.md in unit 3.3.3 | 5064a1698a4e3740263a8551af4636c53aad7275 | 17631 / 190 | 1e57a72ad99881038973ee954a50da68e2a96ab222b8816bdd2a150bcf1730a0 |
| work/review-adaptive-bubble-sum-and-pathwise-obstruction.md in unit 3.3.3 | 2d43a968e3b31010a353da0f660b8d7b458863e6 | 32930 / 259 | 3fe18e20640b76dea97924ccb6c9b3e311935c9da854e5f784b669d8d0e0b555 |

The complete [peer main](https://github.com/TheorySwampland/ising-model/blob/8f224bdb474b61cb67d1ef64da091dfe60484c4c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/adaptive-bubble-sum-and-pathwise-obstruction.md) was read in ranges 1--130 and 131--190; the complete [peer review](https://github.com/TheorySwampland/ising-model/blob/8f224bdb474b61cb67d1ef64da091dfe60484c4c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-adaptive-bubble-sum-and-pathwise-obstruction.md) in 1--86, 87--173 and 174--259. Root reconstructed the finite compensator, volume-dependent square estimate, actual fixed-hole interface, variance telescope and entire rare path argument from those texts. The older FE/HP/CK/DS/WX and infrared inputs retain their earlier source depth; reading the complete AB review is not a fresh full read of each ancestral primary proof. The separate peer raw/adoption map was not freshly reconstructed here. The actual canonical proof, rather than its header or a review label alone, is the adopted source.

AB's headers retain its historical author/review freeze and later adoption states. Its later peer42 intake explicitly recognizes the substantive overlap with this unit's published VC. The exact identities above determine this intake's evidence; no result is inferred from a batch number.

## 2. The common compensator and its additional bounded-mass estimate

Given CK's complete charge-zero record alpha and its independent optional seeds, work on the actual residual edge-deleted graph H, then successively remove complete double-vacuum components meeting the seed set T. Skip seeds already removed. Let X_j be each newly discovered observer mass, b_j its conditional expectation in the current induced remainder, M=sum X_j and Astar=sum b_j. All components here are residual components after queried-edge deletion; they are not the original unique E4 component considered as one block.

This is the same nonredundant component compensator as VC, in the same conditional total-current kernel. The mean identity, martingale square bound, relative overestimation exponential and susceptibility-scale equivalence overlap VC and keep their original hypotheses. Neither unit's independent derivation or review establishes priority, a new native-current identification, or the open normalized second moment.

AB6 additionally records a useful direct estimate. Put W=sum g and A_j=sum_{i<=j}b_i. Finite algebra and predictability give
\[
 E\left[Astar^2+\sum_j b_j^2\right]
 =2E\sum_j A_jb_j
 =2E\sum_j A_jX_j
 \le2E(Astar M)\le2W\,EM.                                   \tag{IAB1}
\]
The masses are disjoint and sum to M<=W; A_j is known before X_j and is at most Astar. These observations prove each step without an estimate of the seed count. In particular, conditional on any fixed alpha,T, the right side is at most 2W^2. With the known critical source mean, the global result is only O(W_R chi_R), where W_R is of order R^3. It does not yield O(chi_R^2).

The peer's actual infinite-volume construction conditions an original double vacuum to be zero on the finitely many queried edges, then uses complete-record total variation with the endpoints of those edges included. Its positive conditioning lower bound is exp(-2 beta_c |F|). This is consistent with the separately bounded finite-edge-hole inference in this unit's batch43 deletion intake. It is not necessary to replace SX/VC's already established total-category construction by an unspecified exterior law. AB's displayed application here keeps its compact smooth nonnegative source with a positive core; SX has its own separately reviewed Schwartz extension.

## 3. Why the ordinary variance telescope loses scale

For a fixed nonnegative source restricted to each successive remaining domain D_j, let V_j=E_{D_j}X_f^2 and F_j=E_{D_j}X_f sigma_{t_j}, with zeros at skipped roots. The original singleton clearing identity gives
\[
 E[V_j-V_{j+1}\mid{\cal F}_{j-1}]=F_j^2,\qquad
 V_j-V_{j+1}\ge0,\qquad \sum_j(V_j-V_{j+1})\le V_1.             \tag{IAB2}
\]
Using exp(-x)<=1-(1-exp(-1))x on [0,1], conditioning and multiplying finite factors proves
\[
 E\exp\!\left\{(1-e^{-1})\sum_j F_j^2/V_1\right\}\le e
 \quad(V_1>0).                                               \tag{IAB3}
\]
This is an actual potential bound on the full variance scale. It does not identify the bubble b_j=sum_z f_z G_{D_j}(t_j,z)^2 with the rank-one quantity F_j^2.

The hoped-for uniform termwise estimate b_j<=C R^{-3}F_j^2 fails on an isolated surviving source root t with f_R(t) bounded below: the exact values are b_j=f_R(t) and F_j=f_R(t). A useful replacement would have to account for the probability of such descendants under the actual stopping law. Ordinary GKS and telescoping alone do not provide that account.

## 4. The actual critical rare event

Let the fixed compact smooth source satisfy f>=epsilon>0 on a box. For every sufficiently large real R choose an integer rectangular Q_R in that dilated core, with N_R=|Q_R|>=cR^3, and a nearest-neighbor Hamiltonian snake P_R with distinct endpoints a,b. Use the single ordered physical tuple (a,a,a,b). Its first pair has empty parity boundary and its second has boundary {a,b}.

On all edges incident to Q_R prescribe the first original current to be zero; prescribe the second to have count one on P_R and zero on every other incident edge. Outside those edges sum both unrestricted vacuum currents. This event belongs to E4 and makes the complete original marked component exactly that path. It is a permissible event of the original current law, with physical repetitions retained.

For a containing finite free graph Gcal, cancellation of the tuple's G(a,b) factor against the sourced-current normalizer gives conditional probability
\[
 \frac{2f_R(a)^3f_R(b)}{D_{R,Gcal}}\,
 \beta_c^{\,N_R-1}
 \left(\frac{Z_0(Gcal\setminus{\cal E}(Q_R))}
                 {Z_0(Gcal)}\right)^2
 \ge
 \frac{2f_R(a)^3f_R(b)}{D_{R,Gcal}}\,
 \beta_c^{\,N_R-1}e^{-2\beta_c|{\cal E}(Q_R)|}>0.               \tag{IAB4}
\]
Here all quantities use the same finite graph. There is no factor for permuting the chosen repeated tuple, and normalized spin/current partitions introduce no extra power of two. Hold R fixed, use the finite cylinder and the convergent positive D denominator, and only then pass to the actual infinite critical state. The lower probability remains positive for that R; it is not uniform in R.

The lifted residue on the path is the unit flow from a to b for physical charges p_a=3,p_b=1. Under every fixed legitimate CK query order, the nonzero queried edges form advancing prefix and suffix portions of the path. Querying zero edges changes no charge. Charge vanishes at every vertex only when the two frontiers meet, so all path edges are queried and the mandatory core is Q_R. This reasoning does not choose an order after inspecting the current.

All queried zero-residue edges in this event are actually empty; no optional seed is added. After removing the queried edges, each mandatory seed has a singleton sampled residual component. The ambient remaining graph can nevertheless contain unqueried edges with observed zero counts. Its ordinary covariance is not that of a graph with all those edges removed. Accordingly b_j need not equal f_R(t_j); the valid diagonal lower bound is b_j>=f_R(t_j).

Every vertex of Q_R is processed separately, and hence
\[
 Astar_R\ge\sum_{z\in Q_R}f_R(z)\ge cR^3,\qquad
 Astar_R/\chi_R\ge c'R,                                      \tag{IAB5}
\]
using the retained critical infrared upper bound chi_R<=CR^2. The initial unscreened stopping-record cost has the same diagonal lower bound from its mandatory seed set. Thus a uniform deterministic C_f chi_R bound on actual supported samples/records is false.

The event can have probability exponentially small in the volume. IAB5 says nothing adverse about the averaged O(chi_R^2) budget, the sign of B, or the existence of a non-Gaussian limit. It rules out a particular deterministic shortcut and supports keeping the exact original weights in further moment analysis.

## 5. Relation to this continuation

HM's restricted multihit theorem and SMV's seed-mean/covariance decomposition are proved separately. They do not assume AB's path construction or turn a finite positive list into a general current-event monotonicity theorem. The original non-Gaussian amplitude and full conformal-limit target remain open.

This intake adopts only the precisely reconstructed AB conclusions above with their retained source inputs. The unit 3.3.3 two-hub positivity main was separately viewed only at lines 1--45 for scope at this reading stage; its uniform-coupling/zero-hub-source theorem and certificate proof are not adopted here. No peer file, old frozen proof, numerical driver or Forum entry was edited, and no additional simulation or count truncation was performed for this intake.
