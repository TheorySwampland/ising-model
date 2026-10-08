# Complete nonauthor review of weak-L2 source-pair reweighting

Reviewer: transport_review. Ising 3.3.3, 2026-10-08 UTC.

**Verdict: PASS for frozen PRW v1, with no mandatory mathematical, source-law, endpoint or attribution correction.** I reconstructed every PRW1–PRW21 statement and its surrounding limit and scope argument. The theorem gives a uniform weak-L2 reverse density bound on the specified original H-envelope scales, the resulting square-root bounded-mean comparison for one pair, and the stated logarithmic loss for each fixed finite product. It does not supply a positive capacity, a late response estimate, a comparison between different current kernels, or a solution of the original non-Gaussian conformal-limit problem.

I supplied none of the new deductions before the author freeze. Root supplied the near/far endpoint and product/Gamma route; new_unit_intake verified and wrote the successor, including the bounded-observable and hidden-density arguments. Both are author-side contributors to PRW. This is one complete independent review of PRW, not a new independent review of PR v1 or P25.

The writer's earlier complete independent review of PR v1 preceded this new author work. PR v1 and its review remain unchanged. The later PRW authorship does not alter that earlier chronology or create an independent review vote for PRW. My preceding REC publication-material audit was a scope audit, not another mathematical review.

## 1. Exact freeze, actual reading and execution

The primary frozen objects are:

| Object | Bytes / LF / CR | SHA256 | Git blob |
|---|---:|---|---|
| source-pair-endpoint-reweighting-on-h-scales.md | 15594 / 318 / 0 | d1108daf7c2b5b618dbaf7963d0688c0e29550b48df11d8ba580c363e7e9055c | f3f5bc3e28f3a7c473ec60c8bfe568128573e666 |
| source-manifest.json | 4142 / 79 / 0 | 3e5278fe9fd2a5080871539b25232a06582cbb837a200c0be39dcd11f175a3e1 | 5f1195581dd2fd72a97b181edb772d59a80e4d60 |
| freeze.json | 3203 / 93 / 0 | f4580d3d09858f27806a7ed71cf66ff4880fa207a75995233211b86331ba6fd3 | defb3c4b153685f99cd8b448ca68785b5a02f94c |

I read the complete 318-LF proof, the complete source manifest and freeze, the 14-LF identity verifier and its 51-LF captured JSON. All eight objects bound by the author freeze were independently identity-checked. The four source objects also matched the source manifest and their actual original local copies. Nine exact objects, including the freeze itself, are preserved in this review's author-packet directory.

All four mathematical source objects were freshly read in full:

| Source | Bytes / LF | SHA256 | Git blob |
|---|---:|---|---|
| PR-v1.md | 13845 / 211 | dd15826880b758d6d8239fcc6367b16e1829e8d6b7734324048b3125aee99b56 | b3467f8c0cd1e6358ab90ff813c07cbc6deb561c |
| PR-v1-review.md | 16893 / 173 | a06c64d1c41ba4e5733392a91dab1a927f010ecdba67d00296f888391a9c8006 | bb58815e273133822d55ab751e7d8711dfa902ed |
| P25-IM.md | 20775 / 303 | 64d693ccc44777172d3e1449c64e7a8e40a3f5ad7730210f38c0495f3666316c | dcce50b03e3d44554820b73cd6cbe53f2b8e82dd |
| P25-review.md | 26222 / 194 | f914a6fa318a624f468c65dd024c680165f600f869587ccf3163f1c975c3097c | d3f1919d789ad76d3a226295dcee45b41470dcda |

The P25 objects are the captured source at commit 78f6b73a64659dce9db4ea8d816ecd09305727e4. This review checked the supplied exact strings, not a newly fetched remote ref. The P25 review identifies exactly the adopted IM bytes above. Reading its discussion of FL and BI does not amount to newly reading their full primary manuscripts or their ancestor chains. Likewise, its fresh ADC reading remains that reviewer's source work; I did not reopen ADC or claim a new entire external-paper audit.

No mathematical numerical, symbolic, enumeration or simulation program was needed or run. There is no PRW mathematical checker to replay. The only executed code performed independent raw-byte preservation and SHA256/Git-blob/LF/CR identity checks. Those operations are recorded as zero mathematical tests. The original manuscripts, predecessor packets, unit files and remote state were not modified.

## 2. Original priors and the exact adopted interface

The quantities in PRW1 retain the actual critical free nearest-neighbor cubic state and the complete Gaussian source. At fixed R, positivity and summability of w and bounded spin correlations make F and V finite, with V>0. The path GKS lower bound makes G(a-b)>0 at every finite displacement, including the diagonal G(0)=1. Thus both pair priors have positive mass at every ordered physical pair, and
\[
 \sum_b\pi_R(a,b)=\rho_R(a),\qquad
 r_R(a,b)=\frac{\pi_R(a,b)}{\rho_R(a)\rho_R(b)}
         =\frac{V_RG(a-b)}{F_R(a)F_R(b)}.
\]
The denominator law for r is exactly nu=rho tensor rho. It is not a bare Gaussian prior. Repeated marks and coincidences between marks are not removed or conditioned away.

PRW-H is the same two-branch H-envelope antecedent as PR-H and P25 IM-H. Its fixed constant, model and admitted scale family remain fixed. The proof does not claim this envelope for all real scales, select a new scale list, or intersect an arbitrary Gaussianizing sequence with an existing list.

The Gaussian marginal upper bound PRW2 follows from the full-state row bound F<=lambda and V>=c lambda R^3. It holds at all real R>=1. The stronger pointwise reverse-density estimate PRW3 uses the H envelope and PR7's global lower row bound. The exact source chain is:

1. P25 IM13 calibrates the full susceptibility on a fixed annulus using IM-H, then applies the positive axial moment representation and its log-convex secant bound to obtain G(z)>=c lambda R^{-3} exp(-C|z|_1/R).
2. PR7 sums that bound over a fixed cube of order R in the full Gaussian row, giving F(a)>=c lambda exp(-C|a|_1/R). Only the lower-bound sum is restricted; the source is unchanged.
3. Combining that row lower bound with V<=C lambda R^3 and the two H branches gives PRW3 with the stated power 3/2 and cancellation of lambda.

I checked these applicable derivations in the complete source texts. The inherited axial positivity, MMS and critical-state construction retain their cited repository/primary-source status; PRW is not a new proof of those primary inputs. The estimates are for the original lattice, not a query-deleted or random punctured domain.

PR's q<2 strong moments and logarithmic q=2 upper bound are stated accurately. A uniform weak-L2 bound is compatible with that logarithmic upper bound. Neither statement proves actual divergence, a uniform strong second moment, or endpoint optimality.

## 3. Near-pair weak endpoint count, PRW5–PRW7

On d=|a-b|_infinity<=R, the inequalities
\[
 |b|_1\le |a|_1+3R,\qquad
 \frac R{1+d}\ge\frac R{1+R}\ge\frac12
\]
hold for every real R>=1. Therefore the constant term in PRW3 can be absorbed into its singular term, producing PRW5 with fixed B,D independent of the endpoints and scale.

If r(a,b)>s, that upper bound implies strictly
\[
 1+d<L_a,\qquad
 L_a=R\left(\frac{B e^{D|a|_1/R}}s\right)^{2/3}.
\]
The strict inequality matters at the lattice endpoint. If L_a<1 there is no point; if L_a=1 there is still no point. If L_a>1, the possible b lie in a sup-norm ball with at most (2L_a+1)^3<=27L_a^3 lattice points. At L_a=1 the same numerical upper bound is harmless although the actual set is empty.

Thus the proof does not replace a subunit lattice ball by a fictitious continuum volume containing a point. The diagonal d=0 is included exactly when permitted by 1<L_a, and no repeated pair is dropped.

For each counted b, the uniform bound rho(b)<=CR^{-3} is legitimate. Keep the Gaussian upper bound for rho(a). The product-prior event mass is then at most
\[
 CR^{-6}\sum_a e^{-|a|_2^2/(2R^2)}L_a^3
 =Cs^{-2}R^{-3}\sum_a
   e^{-|a|_2^2/(2R^2)+2D|a|_1/R}.
\]
The factors of R and the exponent two on s agree with PRW7: L_a^3 contributes R^3 and the square of B e^{D|a|_1/R}/s.

Young's inequality bounds the linear term by |a|_2^2/(4R^2) plus a fixed constant, leaving a lattice Gaussian sum O(R^3), uniformly for real R>=1. This cancels the remaining R^{-3}. Allowing the count to include extra b outside the near region only enlarges an upper bound; it does not apply the near estimate to those extra pairs. Discarding the b-Gaussian factor also only enlarges the bound and does not alter the underlying source law.

This proves a uniform Cs^{-2} bound on the near-pair contribution for every s>0, including thresholds where some L_a are below one and others are very large.

## 4. Far-region strong moment and the combined weak bound

For d>R the bracket in PRW3 is at most two. Squaring and using both Gaussian marginal bounds gives
\[
 E_\nu[r^2\,1_{\{d>R\}}]
 \le CR^{-6}\sum_{a,b}
 e^{-(|a|_2^2+|b|_2^2)/(2R^2)
                  +2C(|a|_1+|b|_1)/R}
 \le C.
\]
The last double Gaussian sum is O(R^6), with constants independent of admitted R. Markov's inequality gives the far contribution Cs^{-2}. This is a strong second-moment estimate only on the far region. The proof does not assign it to the whole density.

Adding the disjoint near and far contributions and increasing A_2 to at least one yields
\[
 \nu\{r>s\}\le\min\{1,A_2s^{-2}\}
\]
for all s>0. The separate probability bound by one handles small s; no restriction to s>=1 or to a selected macroscopic endpoint sector is hidden in PRW4.

## 5. One-pair complete-record comparison, PRW9–PRW11

For the same probability kernel K(a,b;d omega) under both priors, direct testing against any nonnegative measurable function gives
\[
 d\mathbb P/d\widetilde{\mathbb P}=r(a,b)
\]
on the marked complete record. Because each conditional kernel integrates to one, the tail of this density under the auxiliary marked law equals its nu-prior tail. It is immaterial whether the later experiment contains dependent current families, query histories or additional coins, provided it is the same conditional law at each fixed marked pair.

For 0<=U<=1 and epsilon=tilde E U, Tonelli gives
\[
 E U=\int_0^\infty\widetilde E[U\,1_{\{r>s\}}]\,ds.
\]
Each integrand is at most epsilon and at most the density-tail probability, hence at most min{epsilon,A_2s^{-2}}. If epsilon>0, splitting at S=sqrt(A_2/epsilon) gives exactly epsilon S+A_2/S=2sqrt(A_2 epsilon). Combining with E U<=1 proves PRW11.

At epsilon=0, U vanishes auxiliary-almost surely and absolute continuity gives E U=0. No undefined infinite cutoff is inserted into the calculation. At epsilon=1, the separate upper bound one is valid. The same reasoning covers indicators and any other common bounded observable, not just events determined by initial marks.

The whole-record scope does not change the density itself: it remains the initial-prior density. Therefore a later-history event is allowed under the common kernel, while a later response-selected experiment with an extra density is not thereby controlled. The theorem preserves the original deterministic G,F,V in any capacity or budget used as U.

The inherited forward Holder bounds remain valid. The new reverse estimate improves the previous exponent to one half, but a square-root bound does not preserve a claimed linear O(delta) payment. It supplies no positive mean if neither law has one proved.

## 6. Fixed products, log positive parts and Gamma domination

Under nu tensor m, the factors r_j are independent because the initial pair priors are independent. This remains their marked marginal after any common conditional kernel of all 2m marks is applied. It does not require the current experiments themselves to be conditionally independent.

The reverse density is exactly the product R_m=product_j r_j. Coincident physical vertices across distinct pairs remain possible and do not affect the independence of the draws as random pairs. No distinctness conditioning occurs.

Define Y_j=log max{1,r_j}. For y>=0,
\[
 P(Y_j>y)=P(r_j>e^y)\le\min\{1,A_2e^{-2y}\}.
\]
At y=0 this remains a valid inequality even if Y_j has an atom at zero. With a_2=(log A_2)/2>=0, the displayed upper tail is the exact upper tail of a_2+Z_j for an exponential Z_j of rate two; at and below a_2 that tail is one. For y<0 both nonnegative variables have tail one, so full scalar stochastic domination follows.

Independent quantile couplings can realize this domination simultaneously for all j. Independence is used here at the prior level. Thus sum_j Y_j is dominated by ma_2 plus a sum of m independent rate-two exponentials.

For s>=1, product_j r_j>s implies sum_j Y_j>log s, even when some r_j are below one. When log s>ma_2, the Gamma tail is
\[
 e^{-2(\log s-ma_2)}
 \sum_{j=0}^{m-1}\frac{[2(\log s-ma_2)]^j}{j!}.
\]
The exponential equals A_2^m s^{-2}. Bounding each polynomial term by its corresponding coefficient times (1+log s)^{m-1} gives PRW14 and the stated choice
\[
 D_m=A_2^m\sum_{j=0}^{m-1}2^j/j!.
\]
If 1<=s<=e^{ma_2}, then A_2^m s^{-2}>=1, so the probability bound one suffices. For 0<s<1, D_m s^{-2}>=1 as well. Therefore the unified minimum form in PRW15 is correct for every positive threshold, including the transition value and A_2=1.

For m=1 the logarithmic factor has exponent zero. For any fixed m the constants are finite; no estimate uniform in growing m or assertion that the logarithmic loss is sharp is made. This is a scalar prior-tail argument, not a geometric current coupling.

## 7. Product bounded-observable cutoff, PRW16–PRW18

For k=m-1>=0 and S>=1, repeated integration by parts gives
\[
 \int_S^\infty s^{-2}(1+\log s)^k\,ds
 =S^{-1}\sum_{j=0}^k
      \frac{k!}{(k-j)!}(1+\log S)^{k-j}.
\]
The boundary term at infinity is zero. Since 1+log S>=1, replacing all smaller powers by its kth power gives the bound with B_k=sum_{j=0}^k k!/(k-j)!, including k=0.

For epsilon in (0,1], set t=log(1/epsilon) and
\[
 S=\epsilon^{-1/2}(1+t)^{k/2}.
\]
Then S>=1, and the same direct layer-cake bound gives
\[
 EU\le\epsilon S+D_mB_kS^{-1}(1+\log S)^k.
\]
Here log S=t/2+(k/2)log(1+t), so 1+log S<=(k+1)(1+t) for all k,t>=0. Substitution bounds the first term by sqrt(epsilon)(1+t)^{k/2} and the second by the same expression times a fixed constant. For example, C_m=1+D_mB_k(k+1)^k is sufficient, with the usual value 1 for the zeroth power. This verifies the power (m-1)/2 in PRW18.

The proof directly estimates the density integral for U. It neither assumes concavity of sqrt(epsilon)[1+log(1/epsilon)]^{k/2} nor applies Jensen to an event comparison in order to extend it to bounded observables. Such a concavity shortcut would be unjustified in general; it is not used.

The expression tends to zero as epsilon decreases to zero for every fixed k. At epsilon=0 absolute continuity handles the result separately; at epsilon=1 the minimum with one handles the endpoint. Combining with the inherited forward product comparison proves the stated mutual-contiguity and vanishing-bounded-mean conclusions along every sequence inside the same admitted scale family. It still does not prove the unknown mean is positive.

## 8. Hidden observations and allowed constant changes

For a common measurable observation Y, bounded-observable and event comparisons pass by composing with the observation map. This does not change their constants, because they are already valid for every common observable on the full marked record.

The numerical reverse density on the retained observation is a different object:
\[
 \overline R(Y)=E_{\widetilde{\mathbb P}}[R_m\mid Y].
\]
The auxiliary conditional expectation is the correct direction. It is not a conditional expectation under the original law, is not in general the unrevealed product function, and need not factor into separate conditional densities.

For one pair let e=tilde P(bar r>s). If e>0, then
\[
 se<\widetilde E[\bar r\,1_{\{\bar r>s\}}]
       =P\{\bar r>s\}\le2\sqrt{A_2}\sqrt e.
\]
Consequently e<=4A_2s^{-2}; if e=0 the claim is immediate. Combining with one gives PRW20. The factor four is an allowed loss, not a false claim of weak-L2 quasi-norm contraction with constant one.

For the product, put L=s/2>=1 when s>=2. The conditional expectation of R_m 1_{R_m<=L} is at most L. On {bar R>s}, the remaining conditional expectation therefore exceeds s/2, so Markov and the tower property yield
\[
 \widetilde P\{\bar R>s\}
 \le \frac2s\,\widetilde E[R_m\,1_{\{R_m>s/2\}}].
\]
The exact tail identity
\[
 E[R_m\,1_{\{R_m>L\}}]
 =L P(R_m>L)+\int_L^\infty P(R_m>u)\,du
\]
holds with the strict threshold, including any atom at L. PRW15 and PRW16 bound this by D_m(1+B_k)L^{-1}(1+log L)^k. Thus one may use 4D_m(1+B_k)s^{-2}(1+log s)^k for s>=2. For 0<s<2, enlarging the constant to at least four and using probability at most one supplies the all-threshold form.

This reconstructs PRW21 without inverting a nonmonotone logarithmic expression or invoking a nonexistent uniform strong L2 estimate. The hidden density inherits the product tail form with a changed constant, exactly as the manuscript says.

## 9. Actual-law passage and remaining restrictions

The reweighting proof acts directly on already constructed actual critical fixed-source kernels. At each fixed R both priors are countable probabilities. The original pi and auxiliary nu share marginal rho; finite source cutoffs therefore have vanishing omitted mass, and PRW2 explicitly controls their Gaussian tails.

If finite free volumes are used to construct the kernels, the adopted order remains fixed finite physical marks, free outer exhaustion, then restoration of the full summable source at that fixed R. The new lattice counts and Gaussian sums concern the resulting infinite-state G,F,V and priors. They do not assert uniform whole-current convergence over moving sources or interchange that exhaustion with R tending to infinity. No infinite partition function is introduced.

The source/kernel restrictions remain necessary:

- The same conditional probability kernel must be used at each fixed ordered tuple in both experiments.
- Product estimates require independent initial pairs under the product prior and a fixed finite m; they allow arbitrary common dependence in the subsequent experiment.
- The covariance, potentials, variance and definitions of bounded observables stay those of the original source.
- Re-pairing independent auxiliary marks preserves their prior distribution but generally changes the sourced-current kernel. It is not controlled by these RN identities.
- A response-selected law can add a history-dependent density or change the conditional kernel. Its late-height, entropy or moment budget is not provided by the initial endpoint bounds.

There is no scale extension beyond PRW-H, no source separation restriction, no deleted-domain lower envelope, and no inferred positive capacity or non-Gaussian amplitude. The theorem is a quantitative comparison tool under these exact hypotheses.

## 10. Disposition and evidence boundary

Every required endpoint and normalization check passes, including real R>=1, all s>0, L_a<=1, the diagonal, epsilon=0 and 1, m=1, fixed larger m, and hidden observations. No required amendment was found. The recorded pending-review wording in the frozen author object is historical; this separate report supplies the complete independent review without altering it.

The PR and P25 source roles are preserved. This report does not claim that a whole-source read independently certifies every external ancestor discussed by an existing review. It adds one PRW review judgment, zero mathematical program executions, and a separately recorded exact identity audit. The original non-Gaussian conformal-limit target and the actual mean capacity/fee and source-pairing-kernel gaps remain open.
