# Original NS active boundaries: exact padding reduction and the remaining record likelihood

2026-10-08 UTC. Ising 3.3.1, P19 research manuscript. Author: `survey_334_335`. The [independent proof review](../../../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/review-ns-active-boundary-padding-interface.md) records its exact author-payload binding, actual reading scope and reviewer role. This manuscript does not modify the frozen P17/P18 manuscripts. No finite enumeration is used.

The finite results below remove queried padding from one positive-correlation lower criterion. They do not prove that the resulting original parity-record average is positive. A one-neighborhood capacity comparison and an exact legal-record likelihood ratio identify what finite energy does and does not supply. The law throughout is the original two-sourced-current law, before physical collision conditioning.

## 1. Model and retained NS facts

First take a finite free loopless ferromagnetic graph `G` with a common positive finite coupling beta on each present edge. Put `t=tanh(beta)` and `p=t^2`, so `0<p<1`. The critical application is the original nearest-neighbor cubic graph with the one fixed coupling `beta_c`; no coupling is changed in that application. The uniform-coupling convention simplifies constants; the arguments extend to edges with a positive lower bound on their padding probabilities by independent further thinning.

For a nonzero nonnegative source `w`, write `V_w=<M_w^2>` and `delta_w=-kappa_4(M_w)/(2V_w^2)`. Draw two independent ordered source pairs with probabilities `w_a w_b G(a,b)/V_w`, then their original sourced currents. Repeated physical marks are retained.

Let `alpha=(a,b,c,d,F,eta_1,eta_2)` be the NS stopping parity record. The exact density is

\[
 Q_w(\alpha)=
 \frac{w_aw_bw_cw_d}{V_w^2}
 t^{N(\alpha)}
 \left[\frac{\mathcal Z_0(H_\alpha)}{\mathcal Z_0(G)}\right]^2,
 \qquad
 N(\alpha)=\sum_{e\in F}(\eta_1(e)+\eta_2(e)),\quad
 H_\alpha=G\setminus F.
 \tag{AB1}
\]

Here `Z_0` is the even high-temperature parity polynomial. Every vertex is retained in `H_alpha`. The law `Q_w` in this note means the marginal law of `alpha`; padding expectations are written separately.

The exposed positive union has either one marked core containing all four physical occurrences, or two disjoint marked cores `A_-` and `A_+`, containing the two physical pairs separately. Put `A=A_- union A_+` in the latter case. Every queried edge touches `A`. In particular a queried edge from `A` to a vertex outside `A` is double-even: an exposed odd value would already put that vertex in `A`.

Conditional on `alpha`, every queried double-even edge has independent union padding `xi_e~Bernoulli(p)`. These variables are independent of the two vacuum currents on the actual common graph `H_alpha`. The marked padded components are `T_-`, `T_+` when unjoined. The exact residual joining probability `h(alpha,xi)` is one on the joined branch and otherwise the two-set vacuum hit probability in `H_alpha`. Thus

\[
 \delta_w=E_{Q_w}E_\xi h(\alpha,\xi).
 \tag{AB2}
\]

Write `r_+(H;S,T)` for the maximum squared correlation of two nonzero nonnegative spin blocks on disjoint finite sets `S,T`. Set it to zero if either set is empty. The P17 group comparison supplies `h>=r_+/2` on every unjoined record. As in GP21, the other two full port statistics satisfy `r_+<=eta_lin<=eta_pred<=1`; all three are defined to be one on joined records.

The adopted NS facts are NS4–NS13, including the stopping-cylinder and padding proofs. They are not laws for independently augmented components or for complete native odd components.

## 2. Removing isolated port spins is exact

Define `S^act={z in S:deg_H(z)>0}`. If a vertex has degree zero in the actual graph `H`, its spin is an independent fair sign, independent of the entire remaining field. For disjoint port sets, such spins contribute no cross covariance, no prediction of targets in the other port, and no vacuum hit. A coefficient on an isolated target adds only its independent squared coefficient to the variance denominator.

Consequently all four statistics satisfy

\[
 r_+(H;S,T)=r_+(H;S^{\rm act},T^{\rm act}),\quad
 \eta_{\rm lin}(H;S,T)=\eta_{\rm lin}(H;S^{\rm act},T^{\rm act}),
 \tag{AB3}
\]

and the same equality holds for the complete `eta_pred` and for the two-set vacuum hit, with value zero when an active port is empty. This is an exact removal of independent spins, not an assertion that every positive-degree vertex has a useful connection to the other port.

## 3. Close exposed cores already cost original collision probability

Put `d_alpha=0` when the exposed cores have already joined. Otherwise let `d_alpha=dist_G(A_-,A_+)`, with infinity allowed on a disconnected graph. Distances refer to the original graph, not the edge-deleted residual graph.

For a fixed record with finite positive `d_alpha`, choose a shortest original-graph path between the two cores by a deterministic rule. This choice reads only `alpha` and the ambient graph. Conditional on the two complete parity fields, every edge that is odd in either color is certainly occupied in the union. Every double-even edge is independently occupied with probability `p`, including unqueried edges. The NS record conditions only on parities, so this independent magnitude statement remains valid after `alpha` is fixed and after its unqueried parity completion is sampled.

Thus the selected path is entirely occupied with conditional probability at least `p^{d_alpha}`. Its occupied endpoints lie in already occupied marked exposed cores, so that event joins all physical marks. Averaging the unqueried parities and magnitudes gives

\[
 E_\xi h(\alpha,\xi)\ge p^{d_\alpha},
 \qquad p^\infty:=0.
 \tag{AB4}
\]

No successful path has been selected after reading the remainder. The path occupation bound does not assume positive association of total current supports.

For every fixed integer `r>=0`,

\[
 Q_w\{d_\alpha\le r\}\le p^{-r}\delta_w.
 \tag{AB5}
\]

In particular, on a hypothetical vanishing-defect sequence, exposed cores are more than two lattice steps apart with probability tending to one. On the P18 endpoint event `E_L`, its regular-scale bound `Q(E_L)>=p_0` gives

\[
 Q_{w_L}\{E_L,\ d_\alpha\ge3\}
 \ge p_0-p^{-2}\delta_L.
 \tag{AB6}
\]

This is a positive-mass event under the vanishing-defect hypothesis on the same regular scale class. It gives neither capacity nor cross retention by itself.

## 4. The complete pool of possible active ports

Fix a parity record with `d_alpha>=3` and abbreviate `H=H_alpha`. Define

\[
 D_\pm(\alpha)=
 \{z:\deg_H(z)>0\}\cap
 \left(A_\pm\ \cup\
 \{z\notin A:\exists x\in A_\pm,\ \{x,z\}\in F\}\right).
 \tag{AB7}
\]

Every exterior vertex in this set has at least one queried double-even edge attaching it to the corresponding exposed core. Both sets are determined before padding and the remainder are read.

Since `d_alpha>=3`, the two one-neighborhoods `N_1(A_-)` and `N_1(A_+)` are disjoint. Moreover padding cannot join the two cores. To see the latter point, each positive padded edge touches `A`. A path in the padded support that first goes from one core to the other must either use a direct core-to-core edge, or one exterior vertex adjacent to both cores. That would give original distance at most two. Therefore every padding outcome is unjoined, and

\[
 T_\pm^{\rm act}\subseteq D_\pm\subseteq\mathcal N_1(A_\pm),
 \qquad D_-\cap D_+=\varnothing.
 \tag{AB8}
\]

Conversely every exterior vertex in `D_±` can be attached by opening one of its queried double-even anchor edges. Choose one such edge deterministically for each such vertex. Distinct exterior vertices have distinct chosen edges because each chosen edge has exactly one endpoint outside `A`. The chosen minus and plus edges are also distinct.

For each exterior vertex let `I_z` be its chosen edge's actual padding variable. For each vertex in `A_± cap D_±`, introduce an additional independent artificial `Bernoulli(p)` variable `I_z`; the vertex is always in the true port, so this only discards an available trial coefficient. All variables `I_z` over `D_- union D_+` are independent `Bernoulli(p)`. Whenever `I_z=1`, that vertex belongs to the corresponding true active port. The artificial variables do not alter the NS law or its actual graph.

## 5. A two-sided conditional comparison for positive block correlation

Fix nonzero nonnegative vectors `a,b` supported on `D_-`, `D_+`. Write

\[
 V_a=a^{\mathsf T}G_Ha,\quad V_b=b^{\mathsf T}G_Hb,\quad
 C=a^{\mathsf T}G_Hb,\quad d_a=\sum_z a_z^2,\quad d_b=\sum_z b_z^2.
\]

Let `a^I_z=a_z I_z` and similarly for `b^I`. Define a trial squared correlation to be zero if either thinned vector is zero. The trial is bounded by the actual port `r_+` pointwise. Independence of the two collections and the Ising diagonal `G_H(z,z)=1` give

\[
 E C_I=p^2C,\qquad
 E V_{a^I}=p^2V_a+p(1-p)d_a,\qquad
 E V_{b^I}=p^2V_b+p(1-p)d_b,
 \tag{AB9}
\]

and `E[V_{a^I}V_{b^I}]=E V_{a^I} E V_{b^I}`. Cauchy–Schwarz applied to `C_I/sqrt(V_{a^I}V_{b^I})` and `sqrt(V_{a^I}V_{b^I})` is valid with both factors zero on zero-vector outcomes. It proves the sharper bound

\[
 E_\xi r_+(H;T_-,T_+)
 \ge
 \frac{C^2/(V_aV_b)}
 {[1+(1-p)d_a/(pV_a)]\,[1+(1-p)d_b/(pV_b)]}.
 \tag{AB10}
\]

The extra artificial variables have been averaged out on the left. Nonnegative coefficients and GKS imply `d_a<=V_a`, `d_b<=V_b`. Optimizing over the original deterministic trial vectors yields

\[
 \boxed{
 p^2 r_+(H;D_-,D_+)
 \le E_\xi r_+(H;T_-,T_+)
 \le r_+(H;D_-,D_+),\qquad d_\alpha\ge3.
 }
 \tag{AB11}
\]

The upper bound follows from AB3 and AB8 by allowing all coefficients on the larger active pools. This is a conditional constant-factor comparison for the complete positive-cone block optimization. The nonnegative target and trial coefficient condition is essential to the uniform factor in the lower bound. AB11 is not an analogous two-sided comparison for arbitrary nonlinear observation under thinning.

For either of the larger GP statistics, AB11 still provides the lower bound `E_xi eta>=p^2 r_+(H;D_-,D_+)`, by projection. On a record with two still-disjoint exposed cores and `d_alpha` equal to one or two, the same lower-thinning construction can be applied to pools intersected with two disjoint deterministic windows; padding-joined outcomes are assigned value one and dominate each trial. That gives a valid lower bound but not AB11's upper bound, because the joined outcome contributes one. When `d_alpha=0`, the exposed cores have already joined and the statistic is directly one; no two-core construction is needed there.

## 6. A bounded original parity-law lower criterion

Set

\[
 R_\alpha=r_+(H_\alpha;D_-(\alpha),D_+(\alpha))
 \quad\text{on }\{d_\alpha\ge3\},
 \qquad R_\alpha=0\quad\text{otherwise}.
 \tag{AB12}
\]

It is a measurable number in `[0,1]`, using only the actual residual covariance and a finite set determined by the parity record. Combining AB4 on near records with GP's `h>=r_+/2` and AB11 on far records gives

\[
 \boxed{
 \delta_w\ge
 p^2 Q_w\{d_\alpha\le2\}
 +\frac{p^2}{2}E_{Q_w}[\mathbf1_{\{d_\alpha\ge3\}}R_\alpha].
 }
 \tag{AB13}
\]

This preserves the original source normalizer exactly. There is no collision-conditioned reweighting. In particular, if `delta_L->0`, then

\[
 Q_{w_L}\{d_\alpha\le2\}\longrightarrow0,
 \qquad E_{Q_{w_L}}R_\alpha\longrightarrow0.
 \tag{AB14}
\]

A positive lower bound on this actual-graph, original-parity-law active-pool mean would therefore rule out that branch. It has not been established here. The reduction removes the independent queried padding as an obstacle to this particular positive-correlation route; the probability distribution of the exposed cores and their residual active pools remains the substantive issue.

AB13 is an alternative sufficient lower criterion for the original port mean. It does not assert that the particular full-G capacity-minimizer expression `B_L` in P18 NC17 is monotone when trial sets are enlarged. Its retention factor is tied to its own minimizing profiles and can change with those profiles.

## 7. Padding cannot create macroscopic full-G capacity from a thin core

Set `Cap_G(empty)=0` throughout this section and all subsequent formulas. For a finite nonempty set `S`, define

\[
 \operatorname{Cap}_G(S)=
 \left(\min_{a\ge0,\ \sum a=1,\ \operatorname{supp}a\subseteq S}
 a^{\mathsf T}G_Ga\right)^{-1}.
 \tag{AB15}
\]

This section deliberately uses the original covariance `G_G`, not the deleted covariance. If `z` is equal or adjacent to `x`, then GKS and the single-edge correlation imply `G_G(z,x)>=t`. Two successive GKS inequalities give, whenever `pi(z)` is equal or adjacent to `z`,

\[
 G_G(z,z')\ge
 G_G(z,\pi(z))G_G(\pi(z),\pi(z'))G_G(\pi(z'),z')
 \ge t^2G_G(\pi(z),\pi(z')).
 \tag{AB16}
\]

Choose one such map from a subset of `N_1(S)` into `S`. Pushing a positive unit-mass coefficient vector forward by `pi` preserves its total mass, including when several vertices map to one anchor. AB16 compares its original covariance energy to `t^2` times the pushed-forward energy. Taking the minimum proves

\[
 \boxed{
 \operatorname{Cap}_G(S)\le\operatorname{Cap}_G(\mathcal N_1(S))
 \le t^{-2}\operatorname{Cap}_G(S).
 }
 \tag{AB17}
\]

The left inequality is set monotonicity. This proof is valid at finite positive coupling in a finite box and in the original infinite free state. It would not be valid with `G_H` in place of `G_G`, because the anchor edge has actually been removed from `H`.

On any unjoined NS record, `T_± subset N_1(A_±)`. For a deterministic window `U_±`, let `U_±^{+1}` be its one-step original neighborhood and put `S_±=A_± cap U_±^{+1}`. Then

\[
 \operatorname{Cap}_G(T_\pm\cap U_\pm)
 \le t^{-2}\operatorname{Cap}_G(S_\pm).
 \tag{AB18}
\]

For the P18 NC17 expression, discarding only its retention factor (which is at most one) therefore yields the necessary estimate below. On the joined branch `J`, define the entire integrand as zero; no two-core sets or weights are assigned on that branch. In particular this covers a parity record whose exposed cores were already joined.

\[
 \mathcal B_L\le t^{-4}E_{Q_{w_L}}E_\xi
 \left[\mathbf1_{E_L\cap J^c}
 (m_R\operatorname{Cap}_G(S_-))
 (m_R\operatorname{Cap}_G(S_+))\right].
 \tag{AB19}
\]

The `S_±` depend only on `alpha`. For large regular `L`, the slightly enlarged fixed windows remain within the NC3 lower-correlation geometry, so each scaled capacity in AB19 is at most one. Thus a positive `B_L` requires positive probability of genuinely large scaled capacity of both exposed cores in their enlarged windows. Padding supplies no missing spatial thickness beyond the fixed factor in AB18. A lower bound on those two capacities would still need the same-record residual cross retention.

For comparison, independent Bernoulli thinning does preserve an already existing positive capacity in conditional mean. If `D^I={z in D:I_z=1}` with independent `Bernoulli(p)` indicators, choose a minimizing normalized vector `a` for `D`. Cauchy–Schwarz and AB9 give

\[
 E\operatorname{Cap}_G(D^I)
 \ge\frac{(E\sum_z a_zI_z)^2}{E[(a^I)^{\mathsf T}G_Ga^I]}
 \ge p\operatorname{Cap}_G(D),
 \tag{AB20}
\]

with `Cap(empty)=0`. Since the random capacity is at most `Cap(D)`, this also implies

\[
 P\{\operatorname{Cap}_G(D^I)\ge(p/2)\operatorname{Cap}_G(D)\}
 \ge\frac{p}{2-p}.
 \tag{AB21}
\]

These facts retain capacity that is already in `D`; they do not prove that the original record provides such a set or a cross-retained covariance. They also do not allow the two good-capacity events and a good-retention event to be multiplied without a joint argument. AB10 is preferable when an actual deterministic pair of residual trial blocks is available, because it keeps numerator and both denominator costs in one expectation.

On the P18 straight-core parity record, every padding realization is contained in the one-neighborhood of the same two straight lines. AB17 and P18 NC30 therefore show that their scaled full-G capacities tend to zero uniformly over padding. This is stronger than checking one all-zero-padding fiber for capacity, but that parity record still has exponentially small original mass. It supplies no upper bound tending to zero for the entire original average or for the actual-H nonlinear predictor under all padding realizations.

## 8. Exact record likelihood and a precise missing insertion statement

Padding a queried double-even edge is a valid operation on a fixed `alpha,H`: its conditional odds are exactly `p/(1-p)`. Conditioning additionally on the event that the cores remain unjoined can destroy those odds; an edge that would join them is then forced closed. Sections 3–6 average under the original padding law and do not make that additional conditioning.

Changing the parity record is a different operation. For two positive-probability **legal NS records** `alpha,alpha'` with the same physical source tuple in the same graph, AB1 gives the exact ratio

\[
 \frac{Q_w(\alpha')}{Q_w(\alpha)}
 =t^{N(\alpha')-N(\alpha)}
 \left[\frac{\mathcal Z_0(H_{\alpha'})}{\mathcal Z_0(H_\alpha)}\right]^2.
 \tag{AB22}
\]

There is no extra source covariance or defect denominator. Moving the marks instead would add the ratio of their four source coefficients; it is not included in AB22.

For one edge `e={x,y}` present in a graph `K`, the parity expansion gives

\[
 \frac{\mathcal Z_0(K\setminus e)}{\mathcal Z_0(K)}
 =\frac{1}{1+tG_{K\setminus e}(x,y)}\in[(1+t)^{-1},1].
 \tag{AB23}
\]

Adding/removing edges one at a time proves, if `r=|F_alpha triangle F_alpha'|` and `|N(alpha')-N(alpha)|<=s`,

\[
 t^s(1+t)^{-2r}
 \le\frac{Q_w(\alpha')}{Q_w(\alpha)}
 \le t^{-s}(1+t)^{2r}.
 \tag{AB24}
\]

This is an exact finite-energy consequence for two outputs already verified to be legal stopping records. It does not construct an output surgery. Appending queries to a terminated NS record is not legal: both residual source vectors are already empty. Even toggling a short source-preserving parity cycle can change the later query order and query set far away; a bound on the number of toggled parity bits is not by itself a bound on `r`.

A concrete missing sufficient likelihood lemma can be stated without hiding these points. Fix constants `epsilon,c_0>0` and let `Good_L` be the original parity records on the P18 source event, with `d_alpha>=3` and `R_alpha>=epsilon`. One would need a relation of legal, same-source-tuple surgeries from a positive-original-mass input set `Input_L` into `Good_L` such that:

- every input has at least `M_L` distinct outputs;
- each output has at most `K_L` input preimages;
- every pair in the relation satisfies a likelihood lower bound `Q(output)>=c_L Q(input)`;
- `M_L c_L/K_L>=c_0`, uniformly along the required scales.

Counting the same relation in its two directions then proves

\[
 Q_{w_L}(\mathrm{Good}_L)
 \ge \frac{M_Lc_L}{K_L}Q_{w_L}(\mathrm{Input}_L).
 \tag{AB25}
\]

AB24 supplies only a possible `c_L=t^{s_L}(1+t)^{-2r_L}` after a legal surgery with those costs has been constructed. None of NS6, local padding finite energy, the fixed two-point estimates or the bulk RC variance budget supplies the outputs, controls their number of preimages, or compensates an increasing surgery cost. The good-event requirement also involves the actual changed residual graph, not only a thicker undeleted set.

Equivalently, a source-preserving insertion kernel on actual legal records with uniformly bounded likelihood relative to the original record law, and uniformly positive probability of producing `Good_L`, would suffice. Such a kernel has not been constructed here. This is the precise missing probabilistic input for this angle, rather than an unproved assertion that local finite energy automatically produces macroscopic active capacity.

## 9. Critical passage, source depth and present boundary

For fixed source scale and a fixed finite physical tuple, use the already adopted NS/P17 critical localization and complete-record total-variation passage. On a fixed finite record, `F,A_±,D_±` are finite. Covariances on that same edge-deleted graph converge through finite free outer boxes, and the finite coefficient-simplex maximization defining `R_alpha` is continuous. The fixed integer-distance events used in AB5 and AB11–AB14 are eventually unchanged for each fixed record, since paths of at most the fixed threshold length lie in a finite neighborhood of its cores. The quantities averaged in those formulas are bounded. Record truncation followed by total variation therefore passes them. The full Gaussian source is restored at fixed scale using its deterministic l1 tail and the same original source variance normalization. No uniform growing-core localization rate is claimed.

The original-covariance one-neighborhood comparison AB16–AB19 is also proved directly in the limiting spin state by the same GKS argument. For AB19 one can keep that original infinite kernel as the fixed reference while exhausting the current records. All capacity supports lie in deterministic finite enlarged windows, and their regular-window scaled capacities are bounded by one after fixing the NC3 constants. The resulting bounded averages pass by the same record argument.

AB25 requires a different formulation. The threshold indicator `1_{R_alpha>=epsilon}` is not automatically continuous under outer exhaustion when `R_alpha=epsilon`; no convergence of that threshold probability is asserted. Instead, after taking the fixed-source limit, finite stopping records form a countable space with the original limiting probabilities. If a relation of legal records satisfying the stated output, preimage and likelihood conditions is supplied on that limiting space, the two nonnegative sums in the proof of AB25 are directly justified by Tonelli and give AB25 there. AB22 and AB24 pass for each fixed pair of finite records through their fixed-deletion spin partition ratios. This does not produce a macroscopic insertion family or a bound on its multiplicities merely by taking the outer limit.

Actual source reading for this note: NS `native-two-parity-stopping-batch14.md` was reread through NS13, including the full stopping and padding proofs; its full fixed-source passage had been read in the preceding survey. P17 `stopped-source-hit-comparison.md` GP21–GP27 was reread; the complete finite proof of its group factor-two theorem was reconstructed during P17. P18's exact frozen NC1–NC33 payload is `62a7614baff27f8d7ee8c04674a44c8f1245838891f9bf47053e011441442db2`, previously read in full and separately reviewed with contributor roles disclosed.

A bounded local prior-art scan also reread the augmented branch-measure and two-source base discussion in `work/current-native-7a89-intake/intake.md`, through I1–I2 and its explicit limitation on native capacity. That different augmentation theorem is not used as a law for the current stopping cores. The scan does not establish historical priority for Bernoulli thinning, GKS comparisons or a counting-of-surgeries argument. The inherited peer baseline remains `82493f8bc3a68db1e1cbff2ad6d7195f9ac1cb04`; no peer file was edited.

The substantive new finite reduction is AB11–AB13, with AB17–AB19 identifying a capacity requirement that independent one-step padding cannot create. The original active-pool average in AB13, the NC17 joint capacity-and-retention lower bound, the ordinary-fold Gamma floor, and all original O1–O5 obligations remain unproved.
