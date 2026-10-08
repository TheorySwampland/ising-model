# Independent review of the weighted factorial step in complete erasure prediction

2026-10-08 UTC, Ising 3.3.4, batch 14. Reviewer: native14. **PASS for the scopes identified below.** The author of [EC](erasure-complete-small-strength-batch14.md) is erasure14. I was assigned after its mathematical draft was frozen, did not supply its proof seed or develop its weighted graph lemma, and did not modify the author text. My simultaneous-parity stopping work is a separate contribution. This is an independent mathematical review of EC's likelihood and weighted factorial mechanism, not a complete second audit of every inherited spatial and all-degree input.

## 1. Exact reviewed object and scope

The complete author manuscript actually read is *Complete erasure gain at arbitrarily small strengths*: **24,110 UTF-8 bytes, 351 LF, SHA-256 `8578af6903ca7c6b04190018bb39ee07f720f73702b3cf8dc61b99dc9665be38`, Git-blob identity `c8f05dee49f7c6e326feee4252a8048acf50ca44`**. A byte-exact independent review target is preserved. The whole 351-line manuscript was freshly read; the mathematical reconstruction certified here covers EC10--EC20, the positive-polynomial and repeated-flag interfaces in EC22 and EC24--EC25, the retained bad-mask mechanism EC30, and the finite-to-complete order needed for those steps.

The original SB covariance and source-moment estimates used numerically in EC23, and the complete Gaussian coefficient bounds EC26--EC29, were read in EC for context. This review does not replace the root's separate full-chain audit of those parts. EC6--EC9 consequently inherit that separate audit and all their stated spatial/US assumptions. I found no necessary correction to the weighted-factorial part of the frozen EC text.

The fixed peer checkpoint is `6e7c48b5a02105e248f7ca77c085e90682216006`. I freshly read SB lines 206--224 and 289--352 for its exact good-row event, Neumann bound, factorial bad-row proof and limit order. The cached full SB string was rehashed and matched to that checkpoint's tree: **24,761 bytes, 380 LF, blob `b8d267416c47a9aa9f248b79839e96772333d1fd`**. This is a fresh reading of those specified ranges and a full-body identity check, not a fresh complete mathematical reading of the entire SB source.

I also reopened the primary [Ding--Song--Sun Theorem 1.1](https://arxiv.org/html/2107.09243v3), reading the finite model, signed infinite-field convention and theorem statement at introduction lines 48--66. Its finite couplings are nonnegative; the background may have either sign, including common pins, with the theorem's stated compatibility condition. I checked the single new pin specialization used below. The complete primary induction proof was not re-audited. The full retrieval capture and precise read ranges accompany this review's source record.

## 2. The finite pin likelihood really pays pair correlations

At a stage of revealing distinct observed spins, write \(m_i\) for the next spin's conditional mean. Monotonicity in pin values and global spin flip imply
\[
|m_i|\le m_i^{\rm all\ previous\ plus}.
\tag{EF1}
\]
This comparison uses the same set of earlier pinned sites, so the all-minus endpoint is the negative of the all-plus endpoint. It is not an assumption that the actual observed pin signs are positive.

To add a single plus pin at \(j\), put
\(a=(E[\sigma_i\mid\sigma_j=+,\mathrm{past}]-E[\sigma_i\mid\sigma_j=-,\mathrm{past}])/2\). DSS with a perturbation only at \(j\) gives \(0\le a\le G_{ij}\). Its infinite-pin condition is satisfied: the background at the newly pinned site is finite, while at each already pinned site the perturbation is zero. Binary regression gives an increment \(a(1-m_j)\). In the successive all-plus background, \(m_j\ge0\), so this is at most \(G_{ij}\). Beginning with zero magnetization proves
\[
|m_i|\le\sum_{j\ {\rm previous}}G_{ij}.
\tag{EF2}
\]
Here \(G\) may be the original zero-field covariance or an explicitly dominating nonnegative influence kernel. The EC application uses the original infinite-state covariance to dominate finite free-box influences.

The new site \(i\) has not itself been pinned and has no added field. Its conditional local field, even after conditioning every other spin, lies between \(-DJ_*\) and \(DJ_*\). Averaging the resulting bounded conditional mean gives the separate bound \(|m_i|\le t_*:=\tanh(DJ_*)<1\). For \(c_*=-\log(1-t_*)/t_*\), monotonicity of \(-\log(1-u)/u\) on \((0,1)\) gives
\(-\log(1-u)\le c_*u\) for \(0\le u\le t_*\). The zero-coupling case is its continuous value \(c_*=1\).

The density with respect to independent fair signs is exactly \(\ell_B=\prod_{i\in B}(1+\varepsilon_i m_i)\). Consequently
\[
-\log\ell_B\le\sum_i-\log(1-|m_i|)
\le c_*\sum_i\sum_{j\ {\rm previous}}G_{ij}
=c_*\tau_B.
\tag{EF3}
\]
Each unordered pair occurs once in the final sum. This proves EC11 with no factor depending on the number of selected sites. The finite-energy bound is essential only for making the proportional constant finite; replacing the pair sum by \(|B|\) would give the weaker cost that the author deliberately avoids.

## 3. Unforced weighted factorial estimate: connected supports before removing the good event

For this combinatorial proof the only kernel assumptions are symmetry, \(0\le G_{ij}\le1\), \(G_{ii}=1\), and the independent mask row budget \(\sup_i\sum_j\pi_jG_{ij}\le\alpha\). No Ising correlation inequality or covariance matrix positivity is needed.

Expand
\[
e^{c\tau_B}=\prod_{\{i,j\}\subset B}(1+f_{ij}),
\qquad f_{ij}=e^{cG_{ij}}-1\le k_cG_{ij},\quad k_c=ce^c.
\tag{EF4}
\]
All terms are nonnegative. A graph term has an active vertex support made of connected components of size at least two; isolated selected spins contribute no factor to the graph term. On the global good event, each connected support \(S\) is itself good because the row condition is hereditary under vertex deletion. Thus its internal pair sum is at most \(q_0|S|/2\).

For a connected support of size \(k\), every connected graph contains a spanning tree. Summing over a choice of tree may count the same connected graph several times, which is valid for the upper bound. Completing all nontree edges by factors \(1+f_{ij}\) gives
\[
\mathbf1_{\mathsf G(S)}\sum_{H\ {\rm connected\ on}\ S}\prod_{e\in H}f_e
\le e^{cq_0k/2}k_c^{k-1}
      \sum_{T'\ {\rm tree\ on}\ S}\prod_{e\in T'}G_e.
\tag{EF5}
\]
The hereditary restriction has been used before the final right side drops it. It would be invalid to start with an unconditioned attractive-gas estimate and simply assume the same per-vertex interaction control.

For one tree on \(k\) abstract labels, keep a selected tree edge to the end. Integrate all its other leaves in any leaf-removal order, retaining the two final endpoint labels as distinct. Each of the \(k-2\) removed leaves costs at most \(\alpha\) by the row budget. Relaxing distinctness for those removed labels only increases the sum. The final edge costs exactly
\(\sum_{i\ne j}\pi_i\pi_jG_{ij}=2B_2\), not a term involving the diagonal trace. Passing from ordered labels to unordered supports divides by \(k!\); Cayley's count gives
\[
\sum_{|S|=k}\pi_S\sum_{T'\ {\rm tree\ on}\ S}\prod_{e\in T'}G_e
\le\frac{2k^{k-2}}{k!}B_2\alpha^{k-2}.
\tag{EF6}
\]
This also checks the case \(k=2\) directly: the bound equals \(B_2\).

Decompose each graph term into its unordered collection of disjoint connected supports. Before disjointness is dropped, independence supplies precisely the product of the probabilities for those distinct supports. Requiring every support to be good is a necessary consequence of the original good event. Dropping disjointness thereafter bounds the sum over all collections by the exponential of the sum of connected-support activities. This explains why the argument controls \(E[\mathbf1_{\mathsf G}e^{c\tau_B}]\) without dividing by \(P(\mathsf G)\).

There is no hidden large-degree constant in this final sum. For example, use \(k^{k-2}/k!\le e^k\) and take
\[
a_c=\min\left\{1,\frac1{2e^{1+cq_0/2}k_c}\right\},
\qquad C_c=4e^2e^{cq_0}k_c.
\tag{EF7}
\]
For \(\alpha\le a_c\), EF5--EF6 sum to at most \(C_cB_2\): after its size-two factor is extracted, the remaining geometric ratio is \(e^{1+cq_0/2}k_c\alpha\le1/2\). Exponentiating proves the first EC13 bound. These constants are not optimized, but depend only on the permitted fixed parameters.

## 4. Forced sites and union flags: the conditional argument closes the root problem

The actual frozen EC text uses a direct conditional argument for a forced set \(T\), which is sufficient; no separate rooted polymer convergence theorem is needed. If \(\pi_T=0\), the desired inequality has zero on both sides. Otherwise condition on \(T\subset B\), and put \(B'=B\setminus T\). Under this conditional law, all remaining bits retain their original independent probabilities.

Pointwise on the original good event,
\[
\tau_B-\tau_{B'}
=\tau_T+\sum_{i\in T,j\in B'}G_{ij}
\le\sum_{i\in T}\sum_{j\in B\setminus\{i\}}G_{ij}
\le q_0|T|,
\qquad\mathsf G(B')\text{ holds}.
\tag{EF8}
\]
The middle row sum counts pairs internal to \(T\) twice, so it is indeed an upper bound for the difference. Applying the already proved unforced bound to the complement of \(T\), whose row budget and \(B_2\) can only decrease, gives
\[
E[\mathbf1_{\mathsf G(B)}e^{c\tau_B}\mathbf1_{\{T\subset B\}}]
\le \pi_T e^{cq_0|T|}e^{C_cB_2}.
\tag{EF9}
\]
Thus the stated \(K_c=e^{cq_0}\) works for arbitrary forced sets, including one whose own row condition is impossible. In the latter case the left side is simply zero. This argument never conditions the final averaging law on goodness.

For a nonnegative polynomial in mask bits, reduce every repeated bit using \(\xi_i^r=\xi_i\) before applying EF9. Each term then pays \(K_c^{|T|}\pi_T\), where \(T\) is its distinct union of selected sites. Since the row budget includes the diagonal, \(\pi_i\le\alpha\); taking \(\alpha\le K_c^{-1}\) ensures \(p_i=K_c\pi_i\le1\). The resulting termwise bound is exactly \(e^{C_cB_2}\) times the expectation under those auxiliary independent probabilities. Nonnegative series pass by monotone convergence.

In the erasure application,
\[
B_2=\sum_{i<j}\pi_i\pi_jG_{ij}
\le\frac{\alpha^2}{2\lambda^2}\sum_{i,j}w_iw_jG_{ij}
=\frac{\alpha^2V}{2\lambda^2}
\le C\alpha^2W/\lambda.
\tag{EF10}
\]
Therefore the factor \(Z=e^{C_cB_2}\) is bounded by a constant depending only on the fixed \(M\) in EC6. The square \(\alpha^2\), rather than \(\alpha\), is indispensable. Neither a growing expected number of revealed spins nor a forced set changes this normalization.

## 5. How this factorial bound interfaces with the complete linear residual

On the original good event the off-diagonal matrix \(C_B=G_B-I\) has row norm at most \(q_0<1\). The Neumann expansion of \((I+C_B)^{-1}\), bounded in absolute value by \((I-C_B)^{-1}\), gives \(|b_i|\le\lambda/(1-q_0)\). No sign condition on the actual regression coefficients is needed. The kernel in the good event can dominate a finite free-box covariance; the same row bound still applies there.

For the exact full mask-linear residual \(Y_B=X-b_B\cdot\sigma_B\), its likelihood numerator satisfies
\[
r_B(\varepsilon)=\ell_B(\varepsilon)
       (E[X\mid\sigma_B=\varepsilon]-b_B\cdot\varepsilon),
\qquad
\Delta_B=E_{u_B}\frac{r_B^2}{\ell_B}.
\tag{EF11}
\]
Spin flip leaves only odd Walsh coefficients; the full linear normal equations remove every singleton coefficient. Parseval and EF3 therefore give EC20 exactly. This step subtracts the true linear projection separately on each realized mask, before applying any absolute-value bound or polynomial expansion.

The subsequent applications of EF9 are legitimate even though \(b_B\) itself is mask-dependent. The author first bounds \(|b_i|\) uniformly on the good event, leaving fixed nonnegative moment or Ursell coefficients times products of flags. Only these resulting positive polynomials are transferred to the auxiliary \(p_i\)-bits. The weighted lemma is never directly applied to a signed coefficient depending on an unbounded regression inverse.

I checked the two repeated-index interfaces explicitly. For a distinct feature set \(S\), the square of an outside sum gives, after its feature flags,
\[
p_S\left[\left(\sum_{\ell\notin S}p_\ell a_\ell\right)^2
              +\sum_{\ell\notin S}p_\ell a_\ell^2\right]
\tag{EF12}
\]
as an upper bound for nonnegative \(a_\ell\). The diagonal outside choice has one additional flag, not its square. For the cubic coefficient, an inside regression index is already a feature site; the identity \(U(i,i,j,k)=2G_{ij}G_{ik}\) has precisely those original three feature flags. EC22 respects both cases.

For the raw moment tail EC24--EC25, an outside diagonal term with odd \(|S|\ge5\) and \(\ell\notin S\) becomes the even set \(T=S\cup\{\ell\}\). There are \(|T|\) choices of the distinguished outside index, giving \(|T|p_TM(T)^2\). For an inside term, \(T=S\setminus\{\ell\}\) has even size at least four and \(\ell\notin T\); Cauchy--Schwarz supplies \(|S|=|T|+1\), while the flag sum over \(\ell\) is bounded by \(\sum_i p_i\). These are exactly the second and third terms of EC25. There is no uncontrolled \(|B|\) factor and no missed repeated flag. The quantitative all-order bounds subsequently applied to those positive series are outside this review's certified scope.

## 6. Bad masks stay under the original probabilities

I reread and reconstructed SB28--SB32, rather than importing only its final display. Its good row is exactly EC17, with \(\eta=\tfrac12\operatorname{sech}^2(6\beta_c)\) and \(q_0=1-\eta/2\). For distinct sites the finite-energy estimate gives \(G_{ij}\le1-\eta\). A single selected near neighbour therefore cannot alone make a selected root's row bad.

At distance \(\ell_R=\lceil R^{1/12}\rceil\), two distinct near neighbours at a selected root cost three distinct flags. Their total probability is bounded by \(C\alpha^3W\ell_R^6/\lambda^3\). In the far row, the infrared bound makes each coefficient at most \(1/s\) with \(s\asymp\ell_R\), and its mean is at most \(\alpha\). The nonnegative factorial remainder
\(\prod_j(1+\xi_j(e^{sa_j}-1))-1-\sum_j\xi_j(e^{sa_j}-1)\)
starts at two distinct selected far sites. Its exponential threshold bound is \(C\alpha^2\ell_R^2e^{-c\ell_R}\). The selected root is absent from that far sum and is independent of it; summing its own flag adds \(\sum_z\pi_z\le\alpha W/\lambda\). Combining the two possibilities proves precisely EC30's original-law bound.

The chosen scale threshold ensuring the exponential estimate is independent of how small positive \(\alpha\) is. The original SQ bounds yield \(W\ell_R^6/\lambda^3\le CR^{-1}\), and the exponentially small far term is also at most \(CR^{-1}\) on one fixed scale tail. Hence the bad-mask contribution to the complete gain is controlled using
\[
E[\mathbf1_{\mathsf G^c}\Delta_B]\le V P_\pi(\mathsf G^c)
\le C\alpha^3 V R^{-1}.
\tag{EF13}
\]
This probability is under the **original** \(\pi\)-mask. The auxiliary enlarged \(p_i=K_c\pi_i\) law is used only to dominate positive good-mask coefficient polynomials. No \(e^{c\tau_B}\) moment is needed on bad masks, and no inverse or Neumann coefficient estimate is used there. Thus removal of the good event occurs in the correct order.

## 7. Fixed-source and complete-record order

The finite likelihood argument, weighted graph expansion and Walsh identity are proved at fixed source and observation supports. Free outer exhaustion then uses finite spin-moment convergence and positive limiting finite pin-atom probabilities. The original infinite covariance can already be used as a dominating kernel for the finite-box good event. No domain monotonicity of the four-cumulant is needed at this stage.

At fixed \(R,\alpha>0\), a deterministic \(\ell^1\) source tail controls the target uniformly over spins. Conditional expectation and linear projection are contractions, so their energies pass uniformly over mask choices. Only after reaching the original full source are the actual SQ source and deficit budgets inserted.

Finally couple all finite observation windows to the one original infinite mask. Since \(\sum_i\pi_i<\infty\), it contains finitely many successes almost surely and eventually equals its window restriction. The full mask's posterior, mask-adaptive linear space and good-row indicator then agree with their window versions. The energies are bounded by \(V\). The positive coefficient series use monotone convergence and the window-uniform EF9 bound; the energy and bad-mask passages use bounded convergence. These statements keep \(R,\alpha\) fixed throughout, and need no convergence rate uniform over a varying strength schedule.

The constants and the eventual allowed scale thresholds are uniform in the declared interval only because the finite inequalities have that property and \(\alpha^2W/\lambda\le M\) bounds \(Z\). This quantifier argument is distinct from interchanging a scale limit and an unbounded mask exponential. The manuscript keeps the distinction.

## 8. Verdict and provenance limits

The normalization of the pin likelihood, the restriction-before-tree-expansion order, the terminal edge factor \(2B_2\), the forced-set factor \(K_c^{|T|}\pi_T\), the exact complete linear subtraction, the repeated outside/inside flag handling, and the original-law bad-mask removal all pass this non-author reconstruction. No correction to the frozen EC text was required by this review.

The small-strength theorem still needs the separately attributed spatial bounds and the all-degree Gaussian moment majorant; its uniform-strength corollary additionally needs US/MP. Those dependencies were not erased by the present finite combinatorial audit. This review asserts no erasure lower bound, no positive critical Binder amplitude, and no completion of the full conformal-limit problem.

No graph enumeration or numerical calculation was used for this review's mathematical verdict. Hashing binds the read texts only. The accompanying source record states the actual primary and repository read ranges. No other unit, author manuscript, repository ref or Forum was modified by the reviewer.
