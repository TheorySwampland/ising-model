# Source-use card: retained-core feasibility and source-history clocks

This is a bounded, read-only premise intake by Ising 3.3.3 agent review_native_initial_cost (NI), not a new clock theorem or an additional independent-review vote. It records actual full reading of eight proof/review files and two navigation reports at immutable main cce9f458cf4749f9f6a5b2d727e9d521c6702ce5. The underlying research commits are 07cd29c04594a4b63f3e491799124256b4510a5c (the concurrent 3.3.3 workstream) and 7b1c89eb75937c245d2b993baec61a174ffd698b (3.3.2 batch 83).

The substantive result is stronger than eliminating infeasible source configurations. RCF gives an actual source-weighted occupation bound under each of the original NS and TIP laws, and pays an explicit short projected-source subclass. It does not establish that this subclass carries the required history information. DH/THP/HC expose additional inverse-source and history-clock costs; they do not remove that coverage gap.

## Exact laws and normalizations

Write t=tanh J, X=sum_x w_x sigma_x, V=<X²>, delta=-kappa_4(X)/(2V²), and c=<X⁴>/V²=3-2delta. The unchanged initial pair prior is pi(x,y)=w_x w_y G_0(x,y)/V. P_sigma starts the nominal currents with sources (a triangle b, empty), with a,b distributed by pi and an independent target pair x,y distributed by the same pi. Q_sigma is the properly normalized first-source-changed law, with sources a triangle b triangle x triangle y in the first current, vacuum in the second, and four-mark prior w_a w_b w_x w_y G_0(a,b,x,y)/(cV²). Physical repeated marks are retained; triangle means parity reduction only.

At a prefix, r is the first-source partition-function ratio. RCF uses the probability density Z=r/(cG_0(x,y)); TPC uses R=r/G_0(x,y)=cZ. NS and TIP share initial weights but have distinct nominal policies and record laws. RCF constructs its bounds for the two policies separately from their respective proper laws and ordinary loss l_sigma<=delta. No NS stopped-history theorem is imported to TIP merely because the initial marks agree.

At criticality the source is the original complete Gaussian, with real fixed R>=1 and the original V_R. The finite graph and source truncations are removed at fixed R using the actual proper current law, nonnegative occupation sums and the stated free-domain correlation limits. There is no reweighting by a core variance or resampling of target marks.

## What RCF actually pays

Use an actual target-blind root/core B containing the queried edge and finitely many genuine one-vertex attachments. The projected finite even source is S_B; its feasibility weight is the pre-edge-deletion free correlation s_B=g_B(S_B)>0. It is neither the entire graph's source potential nor a post-deletion correlation. Same-fiber targets, repeated target labels and targets outside the relevant component have zero discrepancy and zero deletion loss; the distinct-fiber formulas are applied only on their positive-support sector.

For distinct projection fibers, RCF preserves
r_H=R_xy r_B, G_H=v_xy G_B, Delta_H=v_xy Delta_B.
Its branch routing ratio is Theta_br=R_xy/v_xy>=1, and its core insertion ratio is chi_B=r_B/G_B>=1. The full ratio is their product. The source-feasibility minor is the earlier SFN finite all-even current inequality, including isolates and repeated physical labels. Applying it to the actual core gives
\[
s_B^2 r_B\,d_k\le {\Delta_B\over 1+t\gamma_B},
\qquad d_k=|q_k-p_k|.
\]
Here p_k and q_k are the actual nominal and changed-source next-answer probabilities; d_k is their Bernoulli total variation, not a changed observation.

RCF18a consequently gives, for the retained actual predictable masks,
\[
 E_{P_\sigma}\sum I_k\kappa_k\chi_{B,k}s_{B,k}^2d_k
 =c E_{Q_\sigma}\sum I_k\Theta_{{\rm br},k}^{-1}s_{B,k}^2d_k
 \le l_\sigma\le\delta .
\]
This is a genuine Q-law occupation upper bound as well as an original-P bound. If the target lies in the core, or the relevant attachments are source-free, Theta_br=1. If ell_B(S_B) is the length of a finite pre-deletion T-join, GKS gives s_B>=t^{ell_B}; the T-join is allowed to contain the queried edge. Thus on ell_B<=L and Theta_br<=D,
\[
 E_{Q_\sigma}\sum I_k d_k\le D\,t^{-2L}l_\sigma/c.
\]
The original-P companion uses kappa>=rho and costs t^{-2L}l_sigma/rho, without a running likelihood cap. Entropy follows only with the actual secant/detour coefficient; a short pre-deletion T-join by itself does not bound the post-deletion source odds.

The finite square with long pendant sources shows that this is a real enlargement over a bound using the entire nominal source potential: external source penalties can be tiny while the projected core source remains short. Conversely, the induced rectangular-cycle example has bounded branch/full routing ratios and an exponentially small core source potential. It rules out removing the s_B² weight in a graph-uniform pointwise comparison. It is not an annealed counterexample in the full critical cubic lattice, and it does not pay or disprove the frequency of these histories.

RCF explicitly leaves the complete transverse occupation and required-history coverage open. Its own logarithmic short-source choice is an upper estimate; its text does not transfer the old NS history obligations to TIP.

## What the history-clock papers add and leave

DH constructs K=e^{-C}/v under P and the normalized counterpart K' under Q, with ZK'=K. Nonbridge updates are martingales, and source-carrying bridge answers kill mass. The initial expectation is alpha_w=(sum w)^2/V; this is not 1. The accompanying independent-mark, altered-answer process is a killed auxiliary subprobability, not the original Q law. In the actual cubic model C has a positive linear lower bound in the number of nonbridge queries. First-moment or fixed-query-budget bounds therefore leave both inverse-source amplitude and exponential query-count costs.

THP expresses the actual discrepancy through a signed feasibility contrast of two labeled currents, with absolute contrast at most 2. It pays the source-square-weighted discrepancy by ordinary deletion loss. Recomputing the contrast after an answer has a reset term, so its total variation does not telescope. Its long-cycle obstruction is finite, pointwise and at fixed coupling, not a critical-lattice averaged result.

HC writes the entire source potential as v=chi s_B and introduces Xi=e^C chi. Under its original NS likelihood/retention band and a nonnegative predictable clock a with path sum at most L, it proves
\[
 E_Q\sum (a_k/\Xi_k)^{2/3}d_k
 \le (L_*l/c)^{1/3}(M\alpha_w L)^{2/3},
 \qquad L_*=3M/\rho.
\]
On the actual sector Xi<=A a this yields an unweighted variation bound. Its complementary retained-core cost is therefore localized, but coverage of that sector and the resulting delta-dependent amplitude are not paid. With Gaussian clocks the remaining scale includes delta R^6 A²; with a relative covariance clock it includes delta(R³/lambda)²A². Neither follows from an unspecified delta->0. A killed-reference occupation measure of total mass at most 1 does not bound its unbounded integrand. HC also does not control the entropy secant factor or the whole high-coefficient tail. Its NS band theorem is not automatically a theorem at the different TPC crossing stop.

## Concrete compatibility with the already reviewed TPC

This paragraph is a source-use implication, not a new independent-reviewed theorem. In TPC's own Q law and stopping record, its nonnegative core KL integrand L_B/r_B is at most the actual Bernoulli KL h_k, and h_k<=alpha_k d_k. Therefore RCF's separate TIP occupation estimate pays the subclass alpha_k<=K, ell_B<=L, Theta_br<=D by
\[
 K D t^{-2L}l_\pi/c.
\]
For the trivial core equal to the entire queried component, Theta_br=1; one must retain the actual source of that component, not replace it by a source-free core. This makes a direct short-source contribution available without a growing likelihood factor.

Using only TPC's pre-query likelihood cap R<=Lambda and covariance retention kappa>=rho would instead give Theta_br<=Lambda/rho. With the usual K Lambda delta=1 that alone is merely O(t^{-2L}), not a vanishing total-cost estimate. The useful distinction is the exact trivial-core/source interpretation, not another formal source normalization.

A subsequent task may combine the trivial-core bound with TPC's complete logarithmic information obligation. That combination is not claimed complete or independently reviewed in this source card. No assertion here says that long-source or large-alpha queries have positive unweighted probability, nor that the remaining Binder/non-Gaussianity problem is closed.

## Reading and provenance boundaries

The companion JSON contains all ten fixed paths and their actual UTF-8 byte/LF/SHA-256/Git identities. The eight mathematical files total 2,151 LF; the two reports add 284 LF. Every one of these 2,435 LF was actually read. The long RCF/RCFR bodies were displayed in complete non-overlapping slices; truncated combined commit diffs are not counted as read.

The RCF canonical body includes its raw-to-canonical publication account. I read that account and the complete corresponding review, but did not separately fetch the raw author object or canonical line-map, and do not claim an independently recomputed inverse publication diff. I fetched paths at the fixed commit; no fresh recursive tree completeness claim is made. No external primary or ancestor proof outside the specified current intake was freshly read. Earlier full TPC/AEC reading remains an earlier scope, not an extra vote.

The original DH/THP/HC and RCF authors/reviewers are credited by their source records. In particular a concurrent workstream's reviewer named root is not silently identified with the coordinating root of this conversation. This card is NI's use/scope intake. All author and peer files stayed unchanged; no received code, checker or helper was executed.
