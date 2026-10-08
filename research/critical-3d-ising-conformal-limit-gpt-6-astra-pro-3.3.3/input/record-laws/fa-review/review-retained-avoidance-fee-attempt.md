# Independent review of the retained-avoidance failed-route audit

Reviewer: transport_review, Ising 3.3.3. Review completed 2026-10-08 UTC. This is one complete nonauthor mathematical review of the frozen FA v1 manuscript, not an additional review of each cited ancestor. The reviewer supplied no part of the FA derivation before its freeze. foundation_audit wrote the manuscript; new_unit_intake supplied the adopted FA4 Jensen strengthening; root supplied the original-law question and the scalar alignment with prior results. Those three are author-side contributors for this manuscript and are not counted as its independent reviewers.

**Decision: PASS within the explicitly stated scope, with no required mathematical or wording correction.** FA1–FA14 and the surrounding boundary and limit arguments are correct under the credited repository inputs. They identify two invalid attempts to make an upper bound small. They do not prove that the actual attachment fee, the clipped retained-avoidance budget, or its stronger avoidance-weighted version is bounded below. No new estimate paying an actual critical gap is obtained, and the original non-Gaussian conformal-limit problem remains unsolved.

## 1. Frozen objects, actual reading and execution

The review binds the following exact original objects in averaged-transport-application/single-current-positive. All counts are raw bytes and newline bytes; all three have zero CR bytes.

| Object | Bytes / LF | SHA256 | Git blob |
|---|---:|---|---|
| retained-avoidance-fee-attempt.md | 12427 / 165 | 031ec9ad9429c5204611f8a1e873491c79e834ced10407a94b108a653a7f7b42 | 9f7d48e064227f582b61de44df8fac58baf126c3 |
| retained-avoidance-fee-attempt.sources.json | 2913 / 44 | 807e69c18929342179f78f0f4d667b32a1d06e388d2e79bd16278b7b9796d551 | 6a4f6677443dbb249fca9869faabfc9e508acee0 |
| retained-avoidance-fee-attempt.freeze.json | 1014 / 22 | c046147065895104392dd2b32be4b1408fb5ab5d7194ab2bfec7072817d0001d | 29fa34c50ad537f9b5b6c109cc819f3175ee7222 |

I read the complete manuscript, all FA1–FA14 displays, all scope and limit prose, the entire author source ledger, and the entire author freeze. I independently reconstructed the proof analytically. No author mathematical checker is attached to FA, and I ran no new numerical or symbolic mathematical test and no finite-graph scan. The executed Python work only computes file identities, checks original-versus-copy byte equality, and records reading scope; it is not counted as mathematical verification by computation.

Ten exact source objects are preserved in this review directory's sources subdirectory. Their original paths, copy paths, bytes/LF/CR counts, SHA256 values and Git blob identities are recorded in retained-avoidance-review-evidence.json. The author freeze's two object identities match. The four full source objects identified by the author source ledger also match the captured objects. No author manuscript, other unit, repository ref or remote object was modified.

This review distinguishes its own reading from the author's ledger. The ledger's statement that the author read CCC and its review in full is not a claim that I newly did so. My actual source scope is:

| Source | Identity and provenance | My reading for this review |
|---|---|---|
| ZA main | blob eb7919f9dc4903a171e40af6d81703a7a7679b95; commit 74cbd4b46942c393345d1d760e64bcfbc5b38af8 | Full text, 231 LF |
| ZA existing review | blob cd0cce7f2d708f0b5c87bdda893c7ce0f2a0901a; same commit | Full text, 188 LF |
| PT main | blob 5586b35a10d8bdb0cb18f779bf27400ae2d91c76; captured concurrent batch88 source | Full text, 241 LF; an output elision at the opening law was repaired by rereading lines 1–45 |
| IB main | blob fae51cf77c23b866f732ae2cbf0a3a7ba0048a0b; commit b8490728fd7e6368fde0f9ba0a750b19ee18b92c | Full text, 239 LF, sections 1–6; FA uses its original Gaussian/SQ/infrared inputs |
| RC main | blob f69e616b5f9132d285a33df8bd3cc67958c647dd | Lines 1–115, including the precise SQ definition, Gaussian comparisons and RC1–RC10 |
| CCC main | blob 2aacf2854237eb8ffd88b0677d99776a76f84f69; commit 0ca839d19f3fb81fa032fba6a413e91c56888cbe | Lines 1–69, 323–466 and 528–552; the original-source path example and claim boundaries |
| CCC existing review | blob 928a8d38ba81d23c782a38f80042386e8fa2d10d; same commit | Lines 1–62 and 230–261 |

The PT review, RC remainder and RC review were not freshly read for FA. No CCC checker or ancestor checker was executed. No entire external primary paper was newly read or certified. The critical infrared and SQ estimates are adopted repository inputs, cross-checked at the cited local statements; the full external proof of those inputs is not newly certified by this review. Whole-file hashing and preservation do not enlarge the semantic reading ranges above. The commit provenance is taken from the captured source ledgers, not from a new remote fetch; the IB provenance string is a commit, not a tree.

## 2. Original law, retained roots and FA1–FA3

The finite-law definitions are consistent. The ordered physical pair has mass
\[
 \frac{w_aw_bG(a,b)}{V},\qquad
 V=\sum_{a,b}w_aw_bG(a,b)>0.
\]
Repeated marks are retained as physical rooted records, even though their current source set is empty. T is the full positive component of the first sourced current at its root. C is obtained by appending an independent full-domain vacuum current to that same record, so T is a subset of C sample by sample. C' is independently sampled under the same unchanged original source law. The proof does not suppress diagonal pairs or substitute a reweighted exterior source law for the original ensemble.

The bounds on delta in FA1 and PT's FA2 input concern that physical source-averaged current meeting law. They do not concern a common-even allocation variance. PT5 gives E h(T) at most 2 delta minus delta squared, with h(T)=P(C' meets T). Its quantifiers include repeated roots and arbitrary nonzero nonnegative source weights on a finite free ferromagnetic graph.

The required retained-avoidance consequence is correctly extracted from ZA9–ZA12 and PT11:
\[
 1-h(T)=\frac{V_D}{V}\,E_{Q_w^D}[a_T(B)^2],
 \qquad D=G\setminus T,
\]
when V_D is positive. The finite partition-ratio argument gives 0<a_T(B)<=1. It follows that
\[
 0\le \ell_T:=1-\frac{V_D}{V}\le h(T).
\]
The manuscript does not define Q_w^D when V_D=0. In that case h(T)=1, ell_T=1 and the asserted inequality remains exact at its boundary. This is essential: division by a deleted variance is not needed in FA3.

The extension F_D=0 on T is correct and is used consistently. With the unchanged w on D,
\[
 \sum_u w_uF_D(u)=\sum_{u,v\in D}w_uw_vG_D(u,v)=V_D.
\]
Deletion monotonicity and nonnegative weights imply 0<=F_D<=F. The deterministic rho(u)=w_uF_u/V has total mass one. If F_u=0, then rho(u)=0, so choosing x_T(u)=0 introduces no missing mass. In fact w_u>0 implies F_u>=w_u>0 because G(u,u)=1. Sites of zero source weight need not be divided by in this part of the argument.

Thus FA3 is a direct identity, including disconnected graphs, zero couplings, zero source weights, T containing all source support, and the V_D=0 branch:
\[
 \sum_u\rho(u)(1-x_T(u))
 =\frac{V-V_D}{V}=\ell_T,\qquad 0\le x_T(u)\le1.
\]
There is no unrecorded boundary condition at the removed component in this formula; G_D is the genuine free deleted-domain covariance.

## 3. Jensen, deterministic windows and fixed-source passage

FA4 applies Jensen to the product of the original first-current law and an independent rho-distributed probe. This is a probability law, so
\[
 E\sum_u\rho(u)x_T(u)^2
 \ge \left(E\sum_u\rho(u)x_T(u)\right)^2
 =(1-E\ell_T)^2.
\]
Using E ell_T<=2 delta-delta squared gives 1-E ell_T>=(1-delta)^2>=0. Both sides being nonnegative justifies squaring and gives the stated lower bound (1-delta)^4. The upper bound is one because 0<=x<=1. Hence the squeeze to one when delta tends to zero is valid. The extreme delta=1 only gives the harmless lower bound zero; no strict positivity at that endpoint is asserted.

The warning about the probe law is mathematically necessary and correctly stated. Although rho is also the marginal of a generating physical mark, the actual first mark a is coupled to T and lies in T. Therefore F_D(a)=0 for that dependent mark. Replacing the independent probe in FA4 by a would turn its left side into zero and would generally invalidate the conclusion. I found no such substitution elsewhere in the manuscript.

For deterministic I, 1-x^2<=2(1-x) and nonnegativity yield
\[
 E\sum_{u\in I}\rho(u)x_T(u)^2
 \ge \rho(I)-2E\ell_T
 \ge \rho(I)-4\delta+2\delta^2.
\]
A negative right side is simply a weak lower bound, not an asserted probability. The proof does not establish the same statement with the same deterministic rho(I) for a record-adaptive or response-biased query. FA5 is expressly limited to deterministic windows.

The fixed summable-source passage is adequate at the claimed scope. The adopted ZA/PT construction gives tight complete finite component records at fixed source width. For each fixed finite T, the genuine finite-hole free covariance is the appropriate exhaustion limit. Since correlations lie in [0,1], a summable source bounds all potentials by its total mass and controls the tail of the sums involving w. The original V remains positive at fixed nonzero source. On sites with positive limiting rho, the ratios converge; zero-rho sites carry no probe mass. Truncating the probe to a finite set and the component record to a finite family, then using the bound by one, passes FA3–FA5.

This passage requires neither an infinite partition function nor source-uniform convergence in R. It supplies fixed-source identities and inequalities before the subsequent source-width limit. It does not justify moving an R-dependent or response-dependent conditioning through an unproved uniform current limit. The manuscript does not claim that stronger passage.

The result rules out smallness of the isolated averaged relative square under this independent probe. It does not bound the correlations of that square with the crossing count or retained avoidance, so it does not remove those possible mechanisms for a true fee estimate.

## 4. Full-state Gaussian comparison and the count in FA6–FA8

The critical section changes setting explicitly to the actual translation-invariant nearest-neighbor critical state on Z^3 and the unchanged Gaussian w_u=exp(-|u|_2^2/(2R^2)). It does not introduce a substitute covariance or a new source list.

The inputs lambda w_u<=F_u<=lambda and V comparable to lambda R^3 are adopted from RC/IB for this original state. The upper comparison is used as that credited input; it is not asserted to follow merely from arbitrary translation invariance and ferromagnetism. The lower comparison can be recovered by pairing z and -z in
\[
 \frac{F_u}{w_u}
 =\sum_z G(z)w_z e^{u\cdot z/R^2}
 =\sum_z G(z)w_z\cosh(u\cdot z/R^2)
 \ge\lambda.
\]
The Gaussian makes these sums convergent for fixed u and R. On Q_{MR}, w_u>=exp(-3M^2/2), and FA6 follows. These are full-state comparisons, not corresponding assertions for a punctured covariance.

The extension J_T=0 on T is consistent with the zero extension of F_D. With Gaussian weights all w_u are positive, and the equality in FA7 is exact:
\[
 \rho(u)\frac{F_u}{w_u}x_T(u)^2
 =\frac{F_D(u)^2}{V}.
\]
Multiplication by the nonnegative count J_T and FA6 proves both sides of FA8 without a change of law. Tonelli applies to the nonnegative sums; fixed-source finiteness is also established in section 6 of this review.

Consequently, for this particular unclipped upper count, making E L_I tend to zero requires H_I=o(1/lambda), and bounding E L_I by a constant times delta requires H_I=O(delta/lambda). For fixed M the upper inequality gives the converse sufficiency at the same order. FA4 alone has no implication of either joint estimate. The manuscript correctly limits this necessary condition to the attempted payment through E L_I. A smaller clipped budget, the quantity retaining pi_{w,T}, or the actual fee need not satisfy it.

## 5. The monotonicity contraction and unchanged source normalization

For a crossing edge e=(x,y) with x in D and y in T, the ZA7 bound is
\[
 A_e^T(u)\le G_D(u,x)G(u,x)\le G(u,x)^2.
\]
The GKS product inequality gives
\[
 G(u,y)\ge G(u,x)G(x,y)\ge tG(u,x),
 \qquad t=\tanh J>0.
\]
The last step retains the actual positive edge coupling J and compares with the single-edge graph. There is no division by zero coupling in the critical section. At most six crossing edges can be incident to a given y on Z^3, establishing FA9, including the harmless zero extension at u in T.

The subsequent use of F_D<=F, T subset C and P(y in C)=F_y^2/V gives exactly
\[
 E L_I
 \le \frac{6t^{-2}}V\sum_{u\in I}F_u^2
                 \sum_yG(u-y)^2P(y\in T)
 \le \frac{6t^{-2}}{V^2}
       \sum_{u\in I,y}F_u^2F_y^2G(u-y)^2.
\]
Both factors of the original V have a specified origin: the first is the source variance in L_I; the second is the full augmented one-visit probability. Neither becomes V_D. No independence between different visits to T is used, and no unsupported lower bound for P(y in T) is invoked.

This is a valid upper bound, not an equality. It loses the deleted potential, the original target avoidance, and the difference between positive and augmented visits. A positive lower bound on its final right-hand proxy cannot be transferred back through these upper inequalities.

## 6. Gaussian convolution lower bound and same-SQ assertion

The box B in FA11 is a fixed multiple M_0 of the source width. V_B is the original full-state weighted covariance restricted to two endpoints in B. It is not the variance of a free-boundary Ising model on B and is not identified with a deleted-source variance.

Choose M_0 once, using the uniform Gaussian tail estimate and the constant in V>=c_0 lambda R^3. Nonnegative pair weights and F<=lambda give
\[
 V-V_B
 \le 2\sum_{u\notin B}w_uF_u
 \le 2\lambda\sum_{u\notin B}w_u
 \le \frac{c_0}{2}\lambda R^3
 \le\frac V2.
\]
The factor two allows pairs with either endpoint outside; double counting pairs with both outside only makes the upper bound larger. This proves FA11 with constants fixed before taking R large.

Since w<=1 and G>=0,
\[
 \sum_{u,y\in B}G(u-y)\ge V_B.
\]
Cauchy–Schwarz over the |B|^2 ordered pairs gives
\[
 \sum_{u,y\in B}G(u-y)^2
 \ge\frac{V_B^2}{|B|^2}
 \ge c_{M_0}\lambda^2.
\]
The denominator is the number of ordered pairs, not its square. Thus the power of R in FA12 is correct.

For u and y in B, F_u,F_y>=c_{M_0}lambda. If M>=M_0, the domain of the proxy includes B times B. Hence its numerator is at least a constant times lambda^4 times the lower bound c lambda^2 above. Dividing by V^2<=C lambda^2 R^6 gives
\[
 \mathfrak D_R(M)\ge c_{M_0}\frac{\lambda^4}{R^6},
\]
with a strictly positive constant depending on the fixed box and credited model constants. This reconstructs FA13 without assuming pointwise lower infrared decay, a capacity estimate, or an inverse-covariance sign condition.

IB2 and the RC source-list definition concern the already selected SQ radii, and provide lambda>=cR^{3/2} on that same list. Substitution proves FA14. No new subsequence is extracted, and delta tending to zero is not required for this lower bound on the proxy. The RC lines read for this check include the original record or quasi-record construction and the Gaussian comparison yielding that lambda lower bound.

For completeness, the infinite y sum in the proxy is finite for each fixed R and M. The credited infrared upper bound gives G(z)<=C/(1+|z|). Splitting the Gaussian convolution into |z|<=|y|/2 and its complement gives F_y<=C_R/(1+|y|); the complementary Gaussian tail decays more rapidly than this bound requires. For u in the fixed finite window, F_y^2G(u-y)^2 is at most a fixed-R,M constant times (1+|y|)^(-4) away from a finite set. This is summable in dimension three. All lower-bound steps can also be performed on finite sums before increasing the domain. There is no hidden uniform-in-R summability estimate.

The conclusion is exactly that the all-positive deterministic proxy in FA10 cannot itself tend to zero on the stated SQ list. It does not show that E L_I, its clipping, the stronger pi-weighted count, or the true attachment event stays positive. The positive constant may be small; it gives no statement that clipping often reaches one. These limits are all explicitly respected in the manuscript.

## 7. Scalar alignment, CCC context and remaining mathematical gap

Under the same original source law and the literal inclusion T subset C,
\[
 A-\theta_T
 =P(T\cap C'=\varnothing,\ C\cap C'\ne\varnothing)
 =\varepsilon_{\rm ZA}.
\]
Together with the credited inequalities delta<=theta_T<=2delta-delta^2, this yields
\[
 A-\delta=\varepsilon_{\rm ZA}+(\theta_T-\delta),
 \qquad 0\le\theta_T-\delta\le\delta-\delta^2.
\]
Thus epsilon_ZA<=Kdelta gives A-delta<=(K+1)delta-delta^2, while an upper bound on A-delta immediately bounds epsilon_ZA. This is a comparison of scalar averages with the same source normalization. It does not identify epsilon_ZA with the different shared-three-current epsilon_C or identify their conditional events. The manuscript credits the alignment as old and does not claim it as a new FA theorem.

The bounded CCC source check supports the contextual sentence used here. In the free homogeneous path family from the portions read, the common-even conditional-mean variance divided by A-delta diverges with path length; delta and A approach one half while that variance tends to zero. This refutes a universal bound by K(A-delta) for that allocation variance. It does not refute bounds by Kdelta or KA, and does not furnish an actual critical Z^3 counterexample. Its general same-color likelihood kernel is not an input to FA1–FA14, and I have not represented the selected source read as a new complete CCC review.

The actual outstanding input remains an original-law joint avoidance/crossing estimate strong enough to control the retained pi_{w,T}-weighted or clipped quantity, or the true attachment event by another route. FA supplies no such estimate. Nor does it establish a non-Gaussian scaling limit, conformal covariance, uniqueness, or any completion of the original three-dimensional critical problem.

## 8. Final disposition

No required change was found. FA v1 is acceptable as a rigorously delimited failed-route audit: a finite-law independent-probe Jensen obstruction, its justified fixed-source passage, and an actual original-source positive-proxy obstruction on the adopted SQ list. Its frozen statement that it had no independent review yet records the author's pre-review status; this separate report supplies the independent review without rewriting that frozen object.

The review contains one independent mathematical judgment on FA. It creates no additional review votes for ZA, PT, RC, IB, CCC, SC or their reviews. Mathematical program executions for this task are zero. File identity checks, exact copied inputs and actual reading ranges are separately recorded, so those operations cannot be mistaken for a numerical proof or a broader source certification.
