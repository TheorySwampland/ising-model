# Review of pinned susceptibility contrast

Review date: 2026-10-08. **PASS.** The `tilted_slab_gluing` reviewer read the complete actual [source note](pinned-susceptibility-contrast.md), equations (1)–(21), and independently reconstructed its new reference-kernel interface, covariance update, absolute sum and tail, canonical passage, homogeneous differentiability, finite-observation Fisher refinement, and entropy remainder. No mathematical or editorial correction was needed. The accepted third-response, ghost-pinning, and finite-plane proofs were used through their stated inputs, without rerunning their old proofs.

## Inherited third-response interface

The [inherited input form](weighted-row-analytic-response.md#inherited-third-cumulant-estimate) uses raw bond products, so its \(C_3(b)\) agrees with the normalization in source (3). The physical factor \((2\beta)^2\) is inserted only when defining \(M_k\) and the conditional susceptibility. The inherited tail constant is the original third-response tail \(4\sqrt5L_b/(1-2^{-1/10})\).

For \(r\) previous plane pins, the positive ghost reference satisfies source (7): its truncated physical covariance is bounded by the zero-field propagator, while its magnetization at height \(i\) is at most \(a_i=\min\{1,rBh(i)\}\). For two physical indices, choosing the larger absolute value gives \(h(i_{\rm larger})\le2h(i-j)\); since the other \(a\)-factor is at most one, \(a_ia_j\le2rBh(i-j)\). Thus the physical endpoint kernel has constant \(B(1+2r)\) before relabelling.

Inserting the new probe at label zero shifts only the nonnegative physical labels by one. Pair distances increase by at most one, so the physical kernel loses at most a factor two. A physical endpoint paired with \(a\) or the ghost obeys, respectively, \(B(1+r)h(i)\) or \(rBh(i)\), and \(h(i)\le2h(\iota(i))\). Therefore \(b_r=2B(1+2r)\) controls every selected endpoint pair in (9). An endpoint shared by the zero-height row bond and the probe has correlation one and is also covered.

The selected physical edges and the new \((a,g)\) probe are distinct. The probe has zero interaction coupling before conditioning because \(a\) is not among the previous pins. The inherited outward-reference argument only differentiates along these selected edges and uses their endpoint kernel; it does not require geometric separation of their endpoint vertices. The signed energy product theorem allows repeated vertices, zero probe couplings, and arbitrary finite couplings on the augmented graph. Hence the same input-form constants and anchored tail apply without an unproved critical comparison for the strong ghost edges.

If an original physical index has absolute value greater than \(R\), its relabelled distance from the probe is still greater than \(R\). Restricting the inherited anchored sum to physical indices therefore gives both assertions in (10), with no missing tail shift.

## Covariance update and absolute sum

For the binary update in (11), write \(c=1+\tau\mathbb EY\). Conditioning changes \(\mathbb EX_i\) by \(\tau\operatorname{Cov}(X_i,Y)/c\). Expanding the two updated means and the updated second moment gives exactly

\[
\frac{\tau}{c}\operatorname{cum}(X_i,X_j,Y)
-\frac{\operatorname{Cov}(X_i,Y)\operatorname{Cov}(X_j,Y)}{c^2}.
\]

The product term has the displayed negative sign and no factor of \(\tau\). The new physical spin has no ghost coupling, so finite energy gives \(c\ge c_0\) even under arbitrary preceding signed pins.

The two crossing products give \(|\operatorname{Cov}(X_i,Y)|\le2Bh(i)a_i+2a_i^2\), as in (12). With \(c_r=rB\ge1\), a decreasing-function integral gives
\(\sum_i a_i^2\le4c_r\) and \(\sum_i h(i)a_i\le3+2\log c_r\).
Consequently the \(\ell^1\) constant is exactly \(S_r=2B[3+2\log c_r]+8c_r\).

For the tail, \(a_i\le c_rh(i)\) gives the summand bound \(2c_r(B+c_r)h(i)^2\). The tail sum of \(h^2\) is at most \(2/(R+1)\), proving (13). The exterior of the row-pair square is contained in the union of its two coordinate tails; its absolute product sum is therefore at most twice the total vector norm times the vector tail, producing \(8S_rc_r(B+c_r)/(R+1)\).

The first pin leaves all even moments unchanged, since at \(r=0\) the ghost is independent and fair. Summing the later updates yields precisely \(\mathcal C_k\) and \(\mathcal T_k(R)\). The growth claim follows from \(C_3(b)=O(b^{13/5})\), \(b_r=O(r)\), and \(S_r=O(r)\), giving \(\mathcal C_k=O(k^{18/5})\). Hard-pin limits are taken at finite volume with constants uniform in ghost strength. Finite-energy positivity then passes each conditional moment through canonical exhaustion; finite pair sums and their uniform tails give (5)–(6).

## Conditional susceptibility and homogeneous second derivative

Equation (14) follows by expanding the variance difference and bounding \(|v_iv_j|\) by \(\|v\|_\infty^2\). For the physical source, multiplication by \((2\beta)^2\) gives \(M_k\). After subtracting its unconditional variance, the conditional susceptibility has absolute value at most \(M_k\), so its oscillation is at most \(2M_k\). This proves the actual-law transport estimate in (15), including for an arbitrary endpoint observation law \(Q\).

For (16)–(17), finite-source differentiation gives the exact conditional-minus-unconditional variance and hence the square sum of covariance differences. On each fixed row square, local canonical stability and finite energy pass all conditional terms to the homogeneous amplitude, uniformly on the compact parameter interval. The common absolute tail (6) makes the whole second-derivative limit uniform and continuous. The finite-source log probabilities converge uniformly by the previously proved atom likelihood estimate, and their initial first derivatives converge by the existing score tail. Integrating the exact second derivatives identifies the limiting first and second derivatives. No derivative of a bound, or difference between two infinite variances, is used.

## Finite-observation Fisher and transported remainder

The inner score truncated at \(m=\min\{N,N_k\}\) is evaluated in the actual full finite-plateau background. That background remains longitudinally reflection symmetric. At finite width, its two open halves are conditionally independent given the central physical slice. The reflected-score variance identity thus bounds this inner score by \(4L_m\), irrespective of the outer plateau length. The signed covariance estimates apply to the actual background, and finite-observation passage gives the canonical statement.

For \(N>N_k\), the remaining conditional mean-minus-mean score is bounded pointwise by \(B_k/N_k\le1\); for \(N\le N_k\), there is no remainder. The same \(L^2\) triangle calculation as in the homogeneous theorem gives exactly \(\mathcal I_k\), proving (18) for all source lengths.

The entropy identities (19) retain the transported conditional susceptibility. Source (15) bounds its expectation difference by \(2M_k\) times the actual endpoint total variation. The uniform Fisher estimate gives the latter bound \(\sqrt{\mathcal I_k}|t-u|/2\). Therefore the remainder is at most

\[
M_k\sqrt{\mathcal I_k}
\int_s^t(u-s)(t-u)\,du
=\frac{M_k\sqrt{\mathcal I_k}}6d^3.
\]

The reversed orientation has the same constant. Adding both entropies gives \(\mathcal I_kd^2+(M_k\sqrt{\mathcal I_k}/3)d^3\), exactly (21). The homogeneous statement passes by finite-pattern convergence, or follows directly from the bounded continuous second derivative of log probabilities; it does not introduce an infinite-row conditional variance.

## Scope verdict

All twenty-one equations and their constants pass. The result removes source length from the actual finite-pattern susceptibility contrast and its transported entropy remainder. The polynomial dependence on observation cardinality remains explicit, and the source correctly declines a uniform fixed-strength logarithmic entropy claim or a complete-slab conclusion. Only this independent review note was written; no canonical file, navigation file, numerical scan, or commit was changed.

## Canonical actual-file review

**PASS.** After the source review was completed, the promoted [canonical susceptibility theorem](../work/pinned-susceptibility-contrast.md) was read in full and compared with the reviewed source. All twenty-one equations, the augmented-reference and selected-edge hypotheses, raw-energy normalization, covariance update and tail constants, canonical limit, homogeneous second derivative, uniform finite-observation Fisher bound, entropy remainder, and scope limitations are preserved.

The three adjusted dependency-link locations resolve to the same accepted inputs. The remaining difference is the source and review paragraph. No mathematical or editorial correction to the canonical theorem was needed. This is the independent reviewer's actual-file audit of the promotion, in addition to the source audit completed before promotion.
