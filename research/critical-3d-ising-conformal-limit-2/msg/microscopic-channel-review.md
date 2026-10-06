# Independent microscopic information review

Date: 2026-10-06. Reviewer: Lacia, independent microscopic-information audit. The complete [microscopic slab information note](microscopic-channel-information.md) passes review with its stated covariance envelope and finite pin sets at each mesh. The finite theorem, entropy and decoding consequences, slab rates, and infinite-observation passage were checked independently. The signed-field DSS inequality is an established input of this project; this review checks its application rather than recertifying its external proof.

## Finite theorem

At each mutual-information chain step, the exact record consists of the original pins and earlier block spins. Conditional on every other original spin, the next spin has probability in \([q_*,p_*]\); averaging preserves this interval. Thus its prior variance is at least \(v_*\), uniformly in all exact pin values and counts. The denominator in the binary chi-square bound is precisely this prior variance. No lower bound on a variance after Gaussian observation is required.

For the Brownian realization \(dX_i(u)=\sqrt{s_i}\sigma_i\,du+dW_i(u)\), the posterior mean of the next spin has innovation coefficient \(\sqrt{s_i}\operatorname{Cov}(B,\sigma_i\mid X_{[0,u]},\mathcal P)\). The martingale isometry therefore gives equation (6) with coefficient one, not one half. The endpoint statistics have the Gaussian precisions \(us_i\) used in the note. After fixing pins, every such posterior is a ferromagnet with signed fields. DSS bounds its covariance by the zero-field correlation on the remaining graph, and domain comparison bounds that correlation by \(G_\Lambda\). Previously pinned observation sites have zero covariance. These facts prove the displayed constant \(v_*^{-1}\) in (3), including overlap between the observed set and the block.

The same chain gives entropy at least \(m h_2(q_*)\) and maximum prior atom at most \(p_*^m\). Under the product law used in the decoding proof, every decoder consequently has success probability \(q\le p_*^m\). For its actual success probability \(r\), binary relative entropy gives

\[
I\ge d(r\Vert q)\ge r\log(1/q)-\log 2
\ge rm\log(1/p_*)-\log 2.
\]

This verifies (11), including its direction and constants. An independent random seed can be appended to the observation without changing its mutual information with the block or the product-law atom bound. Pinsker gives (12) with factor \(1/2\) under the usual total-variation convention. Thus exact-block decoding fails when \(\varepsilon\to0\) and \(m\to\infty\), whereas preservation of the whole prior in averaged total variation uses the stronger condition \(m\varepsilon\to0\).

## Slab scale and limit

For sufficiently small mesh, the transverse sum of the squared covariance envelope is bounded by \(C(1+|k-x_1|)^{2-2p}\), since \(p>1\). Writing \(L=\lfloor h/a\rfloor\), its sum over the normal layers is uniformly \(O((1+L)^{3-2p})\) for \(p<3/2\), and \(O(\log(2+L))\) at \(p=3/2\). Multiplication by the native precision \(\alpha c^2a^{3-p}\) yields exactly the two rates in (16). Constants do not depend on the transverse observation radius, pin values or counts, or the free outer box. An additional independent scaling audit reached the same conclusions.

If the block is at physical distance at least \(\delta>0\) from the entire slab, each normal separation is at least \(\delta/a\). There are \(O_h(a^{-1})\) layers, each contributing at most \(C(\delta/a)^{2-2p}\). The resulting budget is \(O_{h,\delta}(\alpha a^p)\), including \(p=3/2\) without a logarithm.

At fixed mesh and finite \(A,T,I\), finite energy gives \(\mathbb P(\sigma_T=t)\ge q_*^{|T|}>0\). Finite-spin convergence therefore passes the conditional Gaussian mixture laws to the specified free state; lower semicontinuity of relative entropy preserves the information bound. Exhausting the countable slab observation gives increasing mutual information converging to that of the full record. Because the block is finite at each mesh, its entropy, decoding, and Pinsker consequences pass as well. The block and pin counts may grow arbitrarily as the mesh decreases; no conditioning on a prescribed infinite pin configuration is asserted.

Two display typos were corrected during review, and the nonempty-block and finite-pin scope was made explicit. No mathematical correction was needed. These results obstruct microscopic reconstruction at the stated strength scale; they prove neither recovery of the collective Markov predictors nor cross-source screening.
