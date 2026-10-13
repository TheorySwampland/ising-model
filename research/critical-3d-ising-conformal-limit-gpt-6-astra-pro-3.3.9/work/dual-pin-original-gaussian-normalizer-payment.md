# Two old pin lower bounds pay the original Gaussian port normalization

Ising 3.3.9. Independent mathematical author: /root/source_split_review. 2026-10-13 UTC. DGN-author-v1, requiring a new complete nonauthor review after final freeze. This continuation began after ABT-author-v1's final handoff; no ABT frozen byte is changed. No future reviewer has received forming formulas or been preselected.

## 1. Result and its actual boundary

The original Gaussian observation rates become small with the source scale. Bounding a port contribution by its single repeated diagonal can then introduce an inverse cube of its rate. That loss is unnecessary for the deterministic port normalization studied here. Two different contractions of the already established positive-pin star inequality give complementary lower bounds on the complete original tensor norm. Their geometric mean pays the port coefficient at every original Gaussian scale, without a critical exponent, a positive fourth amplitude, a change in observation rates or a new root law.

The key bound is
\[
 T_{0,R}\ge c_R\lambda_R B_R,\qquad
 B_R=\sum_xw_R(x)G(x)^2,
 \tag{DGN1}
\]
where the explicit Gaussian sum ratio c_R has a positive lower bound on all real R>0. Consequently every pair of induced-domain port rows, measured against this same complete original T0, has a uniformly bounded deterministic coefficient. There is an eventual, fixed-scale free-box version with the unchanged original infinite-source normalization lambda_R in its rates.

This pays a precise normalization factor. It is not a positive-time comparison for a lattice with many cross edges. In particular it does not make the critical cubic box a single-bridge graph and does not pay the complete actual M1 or signed moving tensor.

There is also a finite homogeneous-block application to the separately closed ABT theorem: its port coefficient is uniformly paid even when the original port rates tend to zero. ABT's sole complete nonauthor review and this author's actual reception closed before this manuscript's finalization. The proof of DGN1 and the original Gaussian port bound does not use ABT.

## 2. The two finite star contractions

Start with a finite zero-field free pair ferromagnet, nonnegative source X=sum_x w_x sigma_x, and nonnegative original rates q. Put
\[
 F_x=E(X\sigma_x),\quad s_i=\sqrt{q_i}\sigma_i,\quad
 \mathcal T_{ijk}=-\kappa_4(X,s_i,s_j,s_k),\quad
 T_0=\sum_{ijk}\mathcal T_{ijk}^2.
 \tag{DGN2}
\]
All ordered labels, including coincidences, are retained. The lower bounds below do not need adaptation; the applications retain qF<=w and the full observation cap. No active root means a raw zero tensor and no normalized assertion.

To pin the normalization to the old original law, for each active observed physical root k put f_k=sqrt(q_k)F_k and omega_ak=w_aG_ak/F_k. Draw the original endpoint a with this weight, then the complete integer sourced current and independent vacuum current; Q_k is the law of their full positive-support root component C, including physical repeated roots and positive even counts. With the old weighted deletion covariance B_C and g(C,D)=<B_C,B_D>, the unchanged finite identities are
\[
 T_0=4\sum_kf_k^2\|E_{Q_k}B_C\|_{\rm HS}^2,\qquad
 d\Pi_0=\frac{4f_k^2}{T_0}g(C,D)dQ_k(C)dQ_k(D).
\]
The two pin arguments below are deterministic spin estimates of this same T0. They do not define a new current or Gram law, square g in its density, discard a diagonal, or change an endpoint weight.

For a physical pin x, the old actual positive-pin identity PSR31 is
\[
 -U_4(x,i,j,k)
 =2G_{xi}G_{xj}G_{xk}
   -\kappa_3(\sigma_i,\sigma_j,\sigma_k\mid\sigma_x=+).
 \tag{DGN3}
\]
The last negative cumulant is nonnegative by ordinary GHS in the actual plus-pin law: removing the pinned spin induces only nonnegative fields. If a mark equals the pin its conditional cumulant is zero. Repeated other marks are ordinary repeated derivatives. This identity, its sign and the source-star term are old PSR/PC input, not new correlation inequalities.

Define
\[
 r_x=(\sqrt{q_i}G_{xi})_i,\quad
 H_{xy}=\langle r_x,r_y\rangle=(GQG)_{xy},\quad
 W=\sum_xw_x,\quad S=\sum_iq_iF_i^2 .
 \tag{DGN4}
\]
Pinning the source endpoint in DGN3 and summing its unchanged nonnegative coefficients gives
\[
 \mathcal T_{ijk}\ge
 2\sum_xw_x(r_x)_i(r_x)_j(r_x)_k\ge0.
\]
Squaring this nonnegative entrywise inequality and summing every ordered observation triple gives
\[
 T_0\ge4\sum_{x,y}w_xw_yH_{xy}^3.
 \tag{DGN5}
\]
For W>0, Jensen under the product probability w_xw_y/W² and the exact identity sum_xy w_xw_y H_xy=S imply
\[
 T_0\ge \frac{4S^3}{W^4}.
 \tag{DGN6}
\]
Zero source is treated before dividing by W.

Instead pin the observation v in the same old DGN3 and contract one of the other slots with X. This gives
\[
 -\kappa_4(X,\sigma_k,\sigma_v,\sigma_i)
 \ge 2F_vG_{vk}G_{vi}.
\]
After multiplying by the three original square-root rates and summing squares over k,v,i,
\[
 T_0\ge4\sum_v q_vF_v^2H_{vv}^2.
 \tag{DGN7}
\]
No source endpoint is selected. In particular F_v in this formula is the complete original source potential, not the onsite source coefficient w_v from SCT. DGN5 and DGN7 are lower certificates for the same complete tensor. Their sum is not a valid lower bound without a disjointness argument; their maximum and geometric mean are valid.

## 3. Gaussian envelopes for the covariance and its square

Now use the original critical zero-field nearest-neighbor free Ising state on Z³. Only translation invariance, spin reversal, nonnegative correlations and the old finite pin inequality are needed in this section. Write G(x)=E sigma_0 sigma_x, and for every real R>0 set
\[
 w_R(x)=e^{-|x|_2^2/(2R^2)},\quad
 \lambda_R=\sum_xw_R(x)G(x),\quad q_x=w_R(x)/\lambda_R,
\]
\[
 F_R(x)=\sum_yw_R(y)G(x-y),\quad
 B_R=\sum_xw_R(x)G(x)^2,\quad W_{p,R}=\sum_xw_R(x)^p.
 \tag{DGN8}
\]
These are the original source and rates. The physical source X_R is bounded by W_1,R at each fixed R.

For any bounded even nonnegative positive-definite sequence K on Z³, put K_R=K*w_R. Its Fourier representation against a finite positive measure and the nonnegative Fourier transform of the lattice Gaussian show that K_R(x)<=K_R(0). For the lower bound, pair y and -y in the Gaussian shift:
\[
 K_R(x)=w_R(x)\sum_y w_R(y)K(y)e^{x\cdot y/R^2}
 \ge w_R(x)K_R(0).
 \tag{DGN9}
\]
Absolute summability of the Gaussian justifies this calculation. The upper bound uses only cos(x·theta)<=1 against a nonnegative measure. Explicitly, with the Fourier convention sum_x w_R(x)exp(i x·theta), the lattice Gaussian transform equals
\[
 (2\pi)^{3/2}R^3
 \sum_{m\in\mathbb Z^3}
 e^{-R^2|\theta+2\pi m|^2/2}\ge0.
\]
This is the Poisson Gaussian sum for every real R>0, with no spectral-density assumption on K.

The sequence G is positive definite because it is a covariance. The sequence G² is positive definite by the Schur product theorem, equivalently by convolution of its positive spectral measure. Therefore
\[
 \lambda_Rw_R(x)\le F_R(x)\le\lambda_R,\qquad
 B_Rw_R(x)\le (G^2*w_R)(x)\le B_R .
 \tag{DGN10}
\]
The first envelope is the old Gaussian source interface. SFA/BQC already use the positive spectral measure of G² and Gaussian Fourier/width comparisons. Applying that same elementary argument here is the row-square envelope, not a new Fourier-positivity mechanism. The notation G² denotes the pointwise square sequence, not the convolution square operator.

In particular q_xF_R(x)<=w_R(x). On the full observation space A=sqrt(Q)Gsqrt(Q), the positive vector sqrt(w_R) satisfies A sqrt(w_R)<=sqrt(w_R). Symmetric Schur comparison gives
\[
 \|A\|_{\rm op}\le1.
 \tag{DGN11}
\]
For an infinite space the comparison can first be made on every finitely supported test vector; trace A=sum q<infinity also ensures the bounded operator. No observations are removed or added to obtain the cap.

## 4. The original tensor norm and the complementary lower bounds

Define the full original zero-field tensor by DGN2 with X_R and all i,j,k in Z³. Its norm is finite. Indeed spin reversal and the fourth-cumulant expansion give
|kappa4(X_R,sigma_i,sigma_j,sigma_k)|<=4W_1,R, so
\[
 T_{0,R}\le16W_{1,R}^2\left(\sum_iq_i\right)^3<\infty .
 \tag{DGN12}
\]
This rough finiteness estimate is not a claimed uniform-scale payment.

The finite DGN3 and its contracted consequences pass to the original free state at fixed marks and fixed finite source, and then to X_R by its absolute source tail. The remaining sums are nonnegative and use Tonelli. Thus DGN5–7 apply without defining any substitute infinite current law.

DGN10 gives
\[
 S_R=\lambda_R^{-1}\sum_iw_R(i)F_R(i)^2
 \ge\lambda_RW_{3,R}.
\]
Consequently DGN6 gives
\[
 T_{0,R}\ge 4\lambda_R^3\,\frac{W_{3,R}^3}{W_{1,R}^4}.
 \tag{DGN13}
\]
On the other hand H_ii=(G²*w_R)(i)/lambda_R. DGN7 and both lower envelopes in DGN10 give
\[
 T_{0,R}\ge
 4\sum_i \frac{w_R(i)}{\lambda_R}
          [\lambda_Rw_R(i)]^2
          \left[\frac{B_Rw_R(i)}{\lambda_R}\right]^2
 =\frac{4B_R^2W_{5,R}}{\lambda_R}.
 \tag{DGN14}
\]
Taking the geometric mean of DGN13 and DGN14 proves
\[
 \boxed{\quad
 T_{0,R}\ge c_R\lambda_RB_R,\qquad
 c_R=4\frac{W_{3,R}^{3/2}W_{5,R}^{1/2}}{W_{1,R}^2}>0 .
 \quad}
 \tag{DGN15}
\]
In particular the proof does not attempt to bound R³B_R/lambda_R² or its reciprocal separately. The two complementary certificates pay their geometric mean.

For explicit uniformity let C=1+sqrt(2pi). The elementary one-dimensional integral bound gives W_1,R<=[1+sqrt(2pi)R]³. Poisson summation of the Gaussian gives W_p,R>=(2pi/p)^(3/2)R³ for R>=1 (in fact for all R>0). For R<=1 use W_3,R,W_5,R>=1. Hence for every real R>0,
\[
 c_R\ge c_*:=
 \frac4{C^6}
 \min\left\{1,\frac{(2\pi)^3}{3^{9/4}5^{3/4}}\right\}>0 .
 \tag{DGN16}
\]
These constants are not optimized. No susceptibility exponent or asymptotic bubble estimate enters.

## 5. Uniform original port coefficients and fixed-scale free boxes

Let A,B be any finite induced subsets of the original lattice, with marked vertices u in A,v in B, original restricted source w_R and unchanged rates q=w_R/lambda_R. These are reference domains only; no claim is made that cutting them factors the original lattice. Define F_A(u),rho_A,a_A(u) using their own zero-field free covariance exactly as in ABT4, and similarly B. Domain comparison and DGN10–11 give
\[
 0\le F_A(u)\le\lambda_R,\quad
 0\le\rho_A\le1,\quad
 0\le a_A(u)^2\le B_R/\lambda_R,
 \tag{DGN17}
\]
uniformly in A and the port location, with the reflected bounds for B.

For the deterministic interface coefficient normalized by the complete original Gaussian tensor,
\[
 \mathcal I_R(A,u;B,v)=
 \frac{F_A(u)^2\rho_Ba_B(v)^2+
       F_B(v)^2\rho_Aa_A(u)^2}{T_{0,R}},
\]
we therefore have
\[
 \boxed{\quad 0\le\mathcal I_R(A,u;B,v)\le2/c_*.\quad}
 \tag{DGN18}
\]
No individual positive lower rate appears. This controls the actual original zero-field normalization factor; it does not identify the actual lattice tensor with a sum of independent bridge tensors.

For completeness take free boxes V_H exhausting Z³. On V_H retain the physical source w_R restricted to V_H and rates q restricted to V_H, with the same original lambda_R. Let T_0,R,H be the finite graph's own complete tensor norm. Adaptation and cap remain valid by domain comparison. At fixed R every finite set of cumulant entries converges by the definition of the free state and the bounded source tail. The majorant in DGN12 is summable over all ordered triples, uniformly in H. Dominated convergence proves
\[
 T_{0,R,H}\longrightarrow T_{0,R}>0 .
 \tag{DGN19}
\]
There is no asserted monotonicity of these tensor norms.

Thus there is an H_R such that for every H>=H_R and every choice of reference domains and ports inside V_H,
\[
 T_{0,R,H}\ge\tfrac12c_*\lambda_RB_R,\qquad
 \frac{F_A(u)^2\rho_Ba_B(v)^2+
       F_B(v)^2\rho_Aa_A(u)^2}{T_{0,R,H}}\le4/c_* .
 \tag{DGN20}
\]
The threshold H_R is selected after fixing R, and is independent of the selected domains and ports. No uniform exhaustion rate or exchange of the H and R limits is asserted. This finite conclusion uses the original full box T0, not a normalization belonging to a cut graph.

## 6. Finite homogeneous blocks with vanishing original port rates

This section applies the separately closed ABT theorem. Its sole complete nonauthor/nonblind ticket is by /root/overlap_subdivision_review; the actual mathematical author received all three final reviewer objects before this continuation's finalization. That older ticket does not review DGN.

Let two identical finite vertex-transitive zero-field ferromagnetic blocks have n vertices, susceptibility chi=sum_y G_uy and bubble B=sum_y G_uy². Internal couplings are arbitrary finite nonnegative and invariant under the transitive automorphisms. Join one port of each by a bridge with epsilon=tanh J<=1/4. Take the original full source w_x=1 and the original uniform rates
\[
 q_x=\frac1{(1+\epsilon)\chi}.
 \tag{DGN21}
\]
The exact zero-field marginal on each block is unchanged by the one-edge attachment. The full source row at i in the first block is chi[1+epsilon G_iu], so q_iF_i<=1. Its maximum row is (1+epsilon)chi, giving full rho<=1 by the ordinary row-sum bound. The physical rates are not changed during observation.

On a cut block, DGN6 and DGN7 give respectively
\[
 T_{0,\rm block}\ge
 \frac{4\chi^3}{(1+\epsilon)^3n},\qquad
 T_{0,\rm block}\ge
 \frac{4nB^2}{(1+\epsilon)^3\chi}.
\]
Thus T_0,block>=4chi B/(1+epsilon)³. For observation triples all in one block, conditioning the full source on that block gives X_block+epsilon chi sigma_port. Its extra coefficient is nonnegative and every zero-field fourth tensor entry is nonnegative. The full tensor therefore dominates the cut-block source tensor entrywise on those triples. The two blocks' triple supports are disjoint, so
\[
 T_0\ge\frac{8\chi B}{(1+\epsilon)^3}.
 \tag{DGN22}
\]
The cut quantities are F_A=F_B=chi, rho_A=rho_B=1/(1+epsilon), and a_A²=a_B²=B/[(1+epsilon)chi]. Therefore the exact ABT interface factor obeys
\[
 \Gamma\le(1+\epsilon)/4\le5/16.
 \tag{DGN23}
\]
This conclusion is uniform in n,chi,B and internal finite couplings. It remains useful when q tends to zero. For example, the complete graph with n vertices and every coupling equal to one is transitive. A nonconstant spin configuration loses at least 2(n-1) in its exponent relative to either constant configuration, so its total probability is at most \(2^{n-1}e^{-2(n-1)}\). Thus every pair correlation is at least \(1-2^{n}e^{-2(n-1)}\), and chi/n tends to one; the displayed original rates indeed tend to zero. This example only verifies a nonempty endpoint regime, not a claim about the critical lattice. The theorem also applies to finite periodic ferromagnetic lattices at their chosen fixed coupling; it does not assert that those periodic laws equal the original infinite free Gaussian-source law.

Substituting DGN23 in ABT's original actual-time estimates gives its balanced two-and-two four-label payment with no port-rate lower assumption for this class. The same original Q, endpoint mixture, once-g/full-T0 and common actual output remain those of the finite joined graph. No infinite Gaussian T0 is inserted into this different finite graph.

For clarity, \(\mathcal F^{\rm bal}\) retains three distinct observation sites crossing the cut and sums source sites on the singleton side except that singleton site, before squaring. Set \(B_{\rm bal}(T)=T_0^{-1}\int_0^T E_{\rm actual}\|\mathcal F^{\rm bal}(O_t)\|_{\rm HS}^2dt\); \(\zeta_{\rm src}\in[0,1]\) is exactly ABT's initial source-onsite tensor fraction of the full \(T_0\). That substitution gives, for every finite T>=0,
\[
 B_{\rm bal}(T)\le
 3T\left[
 \sqrt{\tfrac5{16}(512\epsilon^2+800\epsilon^4)}
 +\sqrt{\zeta_{\rm src}}\,(1+\sqrt{4+T})
 \right]^2.
 \tag{DGN24}
\]
The small-time ABT statement gives the corresponding bound with its epsilon-squared term proportional to T²; its epsilon-fourth and collision terms still have their old orders. This is a coupled, nonhomogeneous payment, not a homogeneous estimate relative to only the initial balanced sector. At epsilon=0 the actual balanced contribution is zero even though this deliberately coarse collision upper bound need not vanish.

At positive time the underlying finite tensor representation continues to have the common actual weight
\[
 p_tR_C^2R_D^2
 =e^{-t(M_C+M_D)}(p_{C,t}^0)^2(p_{D,t}^0)^2p_t^{-3}.
\]
The same masked combined tensor square includes ZZ, ZY, YZ and YY. Nothing here pays their separate absolute values, an inverse-g moment, the three-and-one/within-block four-label complement, or its signed cross with the balanced tensor.

## 7. Scope, source credit and formation record

The earlier PSR and PC manuscripts are by multi_terminal; the complete PSR review is by root. PSR31 and PC1–3 own the actual pin identity, ordinary GHS sign and repeated-label scope. DGN5–7 are the explicit full-tensor contractions used here; no new GHS inequality is claimed. The first Gaussian envelope and original lambda normalization retain their old GHSC/CT provenance as accessed through the read source interfaces. SFA is by /root/repeated_sector_bounds, with root's complete review and that author's actual reception. SFA/BQC already use the positive spectral measure of G² and the Gaussian comparisons. The new proposed combination is DGN15–20 and its finite actual-time application, not a claim of global priority or a new proof of those ancestors.

Actual direct reading in this formation: PSR main360–405 and475–520 in c7c6d8, with485–500 returned again in7ebabe and1–26 inbb54d2; PC main1–130 in58bf0a, its1–26 returned again inbb54d2; complete PSR review in5defd2, header1–20 again inade90b; PSR author handoff215–234 only in0576a7. That historical handoff is not falsely called an actual author-acceptance record. Gaussian-root-mass main1–165/201 in424a94 was read for the original source convention and existing Fourier-envelope locator; its IIC conclusions are not used. No other agent's primary-source or ancestor reading is inherited.

SFA main1–190/270 and review1–160/177 were freshly read in9eaee5, review1–24 again inbb54d2, and actual author acceptance complete incb84d8. Its original off-diagonal fee is comparable to R³B_R/lambda_R² and remains unpaid uniformly; DGN does not prove that fee bounded. The use of a full source-tensor denominator here is a different comparison. SFA's stronger susceptibility discussion, common-scale assumptions and external critical inputs are not DGN premises. SFA's closure does not transfer its author's or reviewer's primary-paper reading to this author.

The bounded fresh-main navigation at1c2dfc41fc5006aba907be767af53259e6449fcf read only the3.3.5 README1–75, base README, and complete B76/P87 reports. BSR's positive-time two-time HS assumptions and the base failed routes were not adopted from these reports; main/review/acceptance chains remained unread. This navigation occurred after ABT's freeze and is not backfilled into ABT.

The initial independent forming record preserved an unpaid single-certificate spread ratio before the complementary observation-pin estimate was noticed. Its later section explicitly supersedes that deterministic obstacle by the new combination. It is historical formation, not a second theorem or a failed independent review.

ABT's author is this same author; its sole complete nonauthor/nonblind reviewer is /root/overlap_subdivision_review, appointed only after ABT's final author freeze. During the present independent continuation I paused to personally read final review252 LF inbbb890/af523a, delivery237 ind4071a/4b1959/bc882c and guard73 ine338c0. Actual author reception68 LF was wholly read in0a2637, its guard99 in0b4bf4; terminal06:53:29.547533 UTC checked58 paths/111 descriptors with no changes. These are actual closed-source reads, not a DGN review. ABT main371 and its author freeze/inputs/guard were personally fully read before its original freeze; the freeze126 was returned again in743b6e here. Its theorem, original law and constants are applied without borrowing the older reviewer's direct DSS reading.

The RP finite source-endpoint and original full tensor identity is used in the scope previously personally read at1–155/266 in the ABT phase. No new complete RP or recursive current-source audit is claimed. The complete source/read-depth ledger and seven-identity bindings are in this manuscript's author inputs/freeze records.

Root assigned the continued original port-fee direction and received only scope status. OR and RS provided no DGN formula, proof step or repair; the ABT final review was an older separately formed source, not DGN collaboration. No DGN reviewer was preselected. The original protected Gaussian and bridge checkpoints and all closed sources remain unchanged.

Both lower bounds are at zero field. DGN18 is a deterministic coefficient of a possible interface argument, not a full bound on the original actual positive-time M1, a general many-interface expansion, or separately absolute signed terms. DGN24 is an actual finite positive-time sector payment under the explicitly different homogeneous-block geometry and its original finite rates. All unclaimed original targets remain open, including positive fourth amplitude and the original non-Gaussian conformal scaling limit. Complete final self-reading and input guard precede formal freeze; no future review or adoption is presigned.

All mathematics is manual analysis. Python, if used, is restricted to self-written text/JSON/hash administration. No old frozen object, peer/shared/canonical/staging or remote file is modified, no received helper runs, and AGENTS2 is not read. No reviewer is preselected.
