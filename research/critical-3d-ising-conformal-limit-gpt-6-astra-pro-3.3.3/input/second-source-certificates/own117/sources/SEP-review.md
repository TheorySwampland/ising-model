# Complete nonauthor review of source-endpoint query payment

Publication navigation: [SEP batch report](../../../../output/continuation-source-tails-and-endpoint-query-payment-2026-10-09.md) · [reviewed main](../../../../work/source-endpoint-payment-for-actual-remaining-graph-queries.md) · [eight exact frozen originals](../../../source-tail-endpoint-intake/frozen-manuscripts.json). Only this navigation was added; frozen reviewer text remain unchanged.

Ising 3.3.3. Reviewer: /root/native_query_intake. Author reviewed: /root/review_native_initial_cost (NI). This review concerns the frozen SEP-v1 manuscript, not any new independent certification of its ancestors. The exact object, source scopes and final verdict are recorded below and in the companion source-and-freeze.json.

## 1. Object, timing and independence

The reviewed main is source-endpoint-payment-for-actual-remaining-graph-queries.md, Git blob ec0ea94ae0ea6413ba0e5bcb7232de25ddb3a139, 10,885 UTF-8 bytes / 125 LF, SHA-256 0259d69a3b2c4db95f8d286bf0c111a0545b73da64acccc67cd43f7228e58bdf. The author metadata is a09d03fbb2f6ea7c17d9669913486535d91a62f6, 18,404 bytes / 404 LF, SHA-256 ad5767d3993455da82d8cc0b99bb1087b7e958044c8eeb60bb127b64d01c4302. Both have zero CR and a terminal LF. The author reports preparation at 07:53:14 UTC and complete remote readback at 07:53:27 UTC on 2026-10-09. My first actual acquisition of both frozen bodies began and completed at 07:56:03 UTC. Every line of both objects was read, and their independently calculated identities agree with the supplied immutable IDs.

I had received no SEP formula, derivation or unfrozen manuscript before that acquisition. The earlier navigation that NI was exploring an edge-loss mechanism did not contain its proof. I did not participate in deriving SEP. Root supplied the task and source navigation, not a SEP proof step. NI remains the sole new author.

I am the author of the upstream QVL manuscript. That material is openly reused as an established, separately reviewed input; this review does not count as an independent review of QVL. NI's complete QVL review was freshly read here, but its prior verdict is not a verdict on NI's new SEP combination. My earlier TPC, DPS, PCC and CGP authorships, pin checkpoint and other review roles likewise add no ancestor votes. A postfreeze request to NI asked only for the exact old source location of the SQ susceptibility lower bound; it supplied no new proof or amendment.

All SEP1–9 and every unnumbered mathematical assertion, law distinction, limit claim, example and attribution were reconstructed. The companion ledger distinguishes fresh full reading, selected reading, retained author material and nonadopted navigation. No source helper, checker, repository program, shell, numerical enumeration or symbolic mathematical computation was executed.

## 2. SEP1–2: the overlapping-label endpoint expansion

Fix the finite zero-field ferromagnet, distinct endpoints i,j of the present positive finite edge, and the nonnegative coefficients. Write X=w_i sigma_i+w_j sigma_j+Y, gamma=G_ij and m=min(w_i,w_j). Constant square terms have zero covariance with sigma_i sigma_j. The endpoint cross term contributes exactly 2w_iw_j(1-gamma^2).

For each other physical label z, the two cross terms contribute 2w_z[w_i(G_jz-gamma G_iz)+w_j(G_iz-gamma G_jz)]. The signs follow from GKS applied to sigma_i sigma_z and sigma_i sigma_j, and to sigma_j sigma_z and sigma_i sigma_j, respectively. Products sharing a physical label are legitimate GKS spin products; reduction of the repeated sigma_i or sigma_j gives precisely these correlations. The remaining Y^2 term is a nonnegative sum of GKS covariances. Its diagonal z=z terms vanish rather than producing a missing contribution. This establishes SEP2 with all factors 2 intact.

Put O=sum_(z not i,j) w_z(G_iz+G_jz), which is nonnegative. Since A_z+B_z=(1-gamma)(G_iz+G_jz) and w_i,w_j>=m, the external contribution is at least 2m(1-gamma)O. For the endpoint contribution,
2w_iw_j>=m(w_i+w_j); if w_i<=w_j the difference is w_i(w_j-w_i)>=0, and the other ordering is identical. Therefore
\[
 \operatorname{Cov}(X^2,\sigma_i\sigma_j)
 \ge m(1-\gamma)[(w_i+w_j)(1+\gamma)+2O]
 \ge m(1-\gamma)(F_i+F_j).
\]
The identity for F_i+F_j used in the last step uses the diagonal G_ii=G_jj=1 and the same original source. This proves SEP1 without a distinct-source-label hypothesis, bounded degree or positivity of every source weight.

An empty source, or m=0, gives a valid zero lower bound. A source on only one endpoint does not claim sharpness. In the two-spin graph with equal weights, Y=0 and 2w_iw_j=m(w_i+w_j), so the claimed equality calibration is exact. A disconnected ambient graph or a bridge edge does not affect the argument. All source coefficients, including those at isolated vertices, remain present.

## 3. SEP3–4: exact deletion and the uniform microscopic constant

Deleting only e multiplies the original spin density by exp(-J_e sigma_i sigma_j). Since the bond variable takes values ±1, division by its expectation gives
\[
 E_{H\setminus e}X^2
 =\frac{E_HX^2-tE_H[X^2\sigma_i\sigma_j]}{1-t\gamma},
 \qquad t=\tanh J_e.
\]
The denominator is at least 1-t>0. Subtracting this expression from V_H gives SEP3 with coefficient t/(1-t gamma). This is the old single-edge Radon–Nikodym identity, rederived correctly; the source and the denominator V in the later query application are unchanged.

For a genuine remaining cubic graph, every retained edge has beta_c and every degree is at most six. Conditional on all other spins, the absolute mean of sigma_i is bounded by g_*=tanh(6 beta_c). Multiplying by sigma_j and averaging gives gamma<=g_*. GKS supplies gamma>=0, although the upper comparison is the essential part. The derivative of (1-g)/(1-tg) is (t-1)/(1-tg)^2<0. Hence its value at gamma is at least its value at g_*, proving
\[
 \Delta_eV\ge
 \frac{t(1-g_*)}{1-tg_*}\,
       \min(w_i,w_j)(F_i+F_j).
\]
Thus c_beta is fixed and strictly positive for the original finite critical coupling. There is no graph-size dependence, source-normalizer division, susceptibility derivative or inference from a signed fourth-deficit absolute bound. The same constant applies at every genuine edge-deleted prefix. SEP does not sum the initial graph's single-edge costs in place of successive remaining-graph costs.

## 4. SEP5–6: the exact probability and the actual remaining graph

The proper probability here is
\[
 Q(a,b,x,y)=\frac{w_aw_bw_xw_y g_G(abxy)}{cV^2},
 \qquad c=E_GX^4/V^2=3-2\delta,
 \qquad (n_1,n_2)\sim P_G^{abxy,\varnothing}.
\]
It is not the one-pair augmented current law, the physical two-pair experiment, original NS probability P, or the TIP policy. The nominal query source begins at (ab,empty), despite the actual changed first-current source. Physical ordered marks remain when their parity cancels. In particular a=b gives the empty nominal trace and x=y has no target-separating edge.

The rule, pre-separation stop T and queried edges are exactly QVL's. H_k has only its preceding queried edges removed. Its spin potential F_Hk is computed in the genuine zero-field free law of that graph, with the original w. It is not a conditional covariance under source-current observations, and V is always the original variance.

At every realized allowed prefix, SEP4 gives B_k <= [V_w(H_k)-V_w(H_(k+1))]/(c_beta V). The increment is nonnegative. QVL19 bounds the expectation of the entire original-Q series by
\[
 \mathcal B(\delta)=
 \min\{1,3(2\delta-\delta^2)/(3-2\delta)\}.
\]
Summing the pointwise inequality proves SEP6. There is no second change of measure, omitted c, conditional-on-marks strengthening or differentiation of the measure selecting the record. An earlier stop and any measurable masks between zero and one are valid by pathwise domination. No new graph exploration is introduced.

For clarity, QVL's finite source of this budget is its color-blind complete-root comparison; it does not switch color-dependent histories. Every original nominal query origin stays in the actual full union of components rooted at a or b, contained in the four-mark union. Consequently all queried edges touch that union and their ordinary variance losses are bounded by its vertex-deletion loss. SEP uses only the resulting QVL19 upper bound. It does not use the finite complete-union lower bound as a lower bound on query loss.

## 5. Infinite critical and complete-source passage

The used KS input was freshly read in full: for each fixed finite even source the critical current law is the genuine local free-box limit, and for each finite deleted edge set the spin law is the original critical free state tilted by exp(-beta_c sum_F sigma_e), with its actual positive normalizer. The inverse finite tilt gives uniqueness for that finite perturbation. The source's ADS and rooted-exhaustion inputs remain inherited repository dependencies, not fresh whole-primary reviews by me.

For a fixed finite deleted set and finite source, SEP4 passes through genuine free boxes because every spin moment in it has this limit. A fixed summable nonnegative w may then be restored: |X_w-X_v|<=||w-v||_1 uniformly in the spin configuration, and all fixed-scale quadratic moments and potentials converge uniformly in the relevant source approximation. Thus the finite graph inequality holds on each actual H_k obtained after finitely many queries. There are countably many such finite sets, so the pointwise deterministic inequality is available at every prefix.

QVL's infinite budget itself uses finite marks and a finite horizon, local free-box convergence, the full source at fixed scale and then increasing horizon. Its local emergency-stop extension majorizes the intended pre-separation prefix without pretending target separation is a cylinder event. For a source cutoff v, the exact proper-law overlap is E X_v^4/E X_w^4; repeated tuples are retained. Uniform source control of normalized variance losses and convergence of that probability law allow the cutoff removal. Nonnegative increments then pass by monotone convergence.

SEP needs no separate convergence of a random terminal graph, finite expected lifetime, uniform inverse source normalizer, complete-component equality in infinite volume or critical thermodynamic derivative. The inequality at each finite prefix, followed by QVL19 and monotone convergence of the nonnegative SEP charges, proves the stated actual infinite SEP6. Taking R to infinity or selecting SQ comes only after this fixed-scale construction.

## 6. SEP7–8: central source factors and the lost lambda

For neighboring lattice sites in the Euclidean ball B_(LR), the difference of their squared distances is at most 2LR+1. Dividing by 2R^2 gives the safe ratio bound min(w_i,w_j)/max(w_i,w_j)>=exp[-L/R-1/(2R^2)]>=a_L for R>=1 and fixed L>=0. Therefore
\[
 \min(w_i,w_j)(F_i+F_j)
 \ge a_L(w_iF_i+w_jF_j),
\]
with all potentials still evaluated on H_k. Restriction to the central edges is a mask, so SEP7 follows. This comparison does not replace F_Hk by F_G in the charged quantity.

The full original Gaussian convolution satisfies F_G(i)<=lambda_R. I separately reread WS4–5 and its actual proof: the sampled Gaussian has a nonnegative torus Fourier transform and the translation-invariant covariance has a positive spectral measure, so the convolution has absolute value at most its value at zero. This requires no radial monotonicity of G. Its lower bound F_G(i)>=lambda_R w_i follows by pairing opposite displacements and using cosh>=1. Ordinary GKS gives F_Hk(i)<=F_G(i). The original translational covariance comparison is not asserted on a punctured graph.

On the central window min(w_i,w_j)>=b_L=exp(-L^2/2). Since 0<=F_Hk<=lambda_R,
\[
 F_Hk(i)^2+F_Hk(j)^2
 \le \lambda_R[F_Hk(i)+F_Hk(j)]
 \le (\lambda_R/b_L)\min(w_i,w_j)[F_Hk(i)+F_Hk(j)].
\]
This proves SEP8 with precisely its extra lambda_R. No factor can be dropped by source rescaling because the displayed original Gaussian coefficients are fixed. These square responses belong to separate free remaining spin laws, not an actual same-spin pin filtration.

The endpoint bound retained in CAP TH11 is in the same original Gaussian normalization: the original first mark has marginal w_aF_a/V, its marked odd component contains a even at collisions, and its singleton trial has capacity F_a^2/V. The established native prediction upper budget therefore gives 2delta_R >= sum_a w_aF_a^3/V^2 >= c lambda_R/R^3, using F_a>=lambda_R w_a, V<=lambda_R sum w and the full Gaussian sums. I read the complete CAP proof and review; I do not add a review of its older native prediction theorem.

I traced the SQ statement beyond the author's END shorthand to the actual square-root-plane-contacts construction SQ5–14, its corresponding review range and the self-contained SB5–SB9 Gaussian deduction. These select R_j=floor(n_j/16) from the actual logarithmic bubble bound, retaining the bounded-amplitude and unbounded-amplitude cases and one fixed past-envelope constant. They give h_j=q(n_j)>=c(n_j+1)^(-3/2); on the R_j cube, MMS gives G(z)>=h_j. The Gaussian weight there is bounded below, so lambda_R>=cR^3h_j>=cR^(3/2) on exactly those SQ radii. This uses no intersection with a different record family or an arbitrary Gaussianizing sequence. The separate strict-super-marginal selected-bubble paper was read while locating the source but is not the source of this SQ conclusion.

Consequently lambda_R delta_R>=c lambda_R^2/R^3>=c'>0 on that SQ. Also 3(2delta-delta^2)/(3-2delta)-delta=delta(3-delta)/(3-2delta)>=0, while 1>=delta on [0,1], so mathcal B(delta)>=delta. The displayed SEP8 right-hand certificate thus cannot tend to zero there. This statement is only about that particular upper certificate. It does not lower-bound the actual square-response sum, assert defect collapse on SQ, or transfer a selected-scale lower bound to all real widths.

## 7. SEP9 and the short-pair cancellation

At zero field the fourth cumulant identity, with all repetitions allowed, is
\[
 \kappa_4(X,X,\sigma_i,\sigma_j)
 =\operatorname{Cov}(X^2,\sigma_i\sigma_j)-2F_iF_j.
\]
Thus 1-c_w equals Cov(X^2,sigma_i sigma_j)/(2F_iF_j). On its expressly positive-denominator domain, SEP1 gives SEP9 exactly. No new random-current measure has been defined by naming this quotient.

For the full Gaussian, F_Hk(i)>=w_i>0 because its diagonal spin variance is one and correlations are nonnegative. Therefore the ratio is legitimate even if H_k is disconnected. On a central retained edge,
\[
 \frac{(1-\gamma)\min(w_i,w_j)}2
       \left(\frac1{F_i}+\frac1{F_j}\right)
 \ge \frac{(1-g_*)b_L}{\lambda_R}.
\]
The direction uses upper bounds on F_i,F_j, not false punctured-domain Harnack lower bounds. This is a positive finite-scale local response. Its inverse-lambda scale is retained and gives no scale-independent relative-response or capacity conclusion.

## 8. Deduplication, comparison experiments and disposition

I read the actually used range of peer335 deletion-response and its complete existing review. The single-edge tilt, exact remaining-graph telescope and the need to freeze a random deletion selection measure are old results. SEP credits them. Its additional finite statement is the explicit endpoint lower bound SEP1, then its use with the separate proper-Q ordinary-loss theorem. Within the bounded read sources I did not find this same endpoint inequality and original-Q payment already stated. This is a bounded attribution judgment, not a literature-wide or repository-wide novelty certificate.

Peer339 DG was read completely with its full review. Its Q is the original ordered one-pair sourced-plus-vacuum probability, and its critical source is compactly supported. Its source-erasure and thin-tube bounds are not estimates under SEP's proper four-mark probability. DG26–29 correctly retain the exact subtraction
V-V_free=Var(E[X|sigma_A])-[V_free-E Var(X|sigma_A)],
whose bracket is nonnegative by the arbitrary-field covariance maximum. The resulting upper comparison cannot turn a predictor-capacity lower bound into a free-deletion lower bound. SEP accurately preserves this obstruction instead of using it to supply positive amplitude.

The selected CR and RQ proofs and corresponding review ranges were also read. CR's conditional-score martingale concerns actual spin pins, under one parameter-independent spin-query algorithm; its conditional Bernoulli variance denominator and first-source history law remain essential. RQ's sites are sampled independently of the spin configuration, and repeated sites reveal the same original spin. Neither observation experiment is a sourced-current parity history. SEP's paid free potentials supply no missing change of observer and no positive same-record odd response.

The manuscript explicitly leaves the proposed positive native/capacity bridge unfinished. Its narrow endpoint payment is mathematically valid and adds a concrete same-law remaining-potential budget to QVL; it is not merely a relabeling of the old one-edge tilt. It does not imply a positive Binder floor, amplitude, pure-power normalization, full scale uniqueness, OS result or conformal limit. Existing upper costs and finite local positivity are not reported as any such lower bound.

**Final mathematical disposition: PASS, zero mandatory revisions and zero unresolved mathematical objections, within the exact scope above.** The frozen author main and metadata require no amendment. This is one complete nonauthor review of SEP-v1 only; it is not a new result, an independent review of my QVL, or an ancestor approval. The two review objects are new immutable orphans; every preexisting object, path, tree, ref and Forum remains untouched. Administrative identity hashing is the only executed computation.
