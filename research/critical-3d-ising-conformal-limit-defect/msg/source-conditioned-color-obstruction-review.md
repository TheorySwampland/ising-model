# Independent review of source-conditioned color obstruction

Research date: 2026-10-08. This nonauthor review read the complete actual [source note](source-conditioned-color-obstruction.md), equations (1)–(12), including (7a)–(7b). The reviewer did not contribute its square calculation or pendant-edge strengthening. The full result passes without a mathematical correction.

## Original source normalizer

The density in (1) is the allocation marginal of the original joint law conditioned on its own plus connection event. Its normalization is \(\mathbb E f_{xy}=G(x,y)/2\). It is not a law formed from independent conditioned color marginals.

On the four-cycle, the source-conditioned allocation table is exact. If exactly one interior vertex is occupied, the doubled-coupling path partition function, multiplied by the isolated opposite-color spin factor, is \(16C^2\). Multiplication by its endpoint correlation \(S^2/C^2\) gives \(16S^2\). If both are occupied, multiplying the doubled-coupling cycle partition function by its opposite-corner correlation gives \(32S^2C^2\). The zero-interior configuration cannot connect the sources.

The table sums to \(32S^2(1+C^2)\). Substituting \(S=2t/(1-t^2)\), \(C=(1+t^2)/(1-t^2)\), and \(Z_\beta=16(1+t^4)/(1-t^2)^2\) gives exactly \(t^2/(1+t^4)\) after division by \(Z_\beta^2\). Thus the physical normalizer in (3)–(4), every probability in (5), and the strict negative covariance in (6) agree.

The determinant \(p_{00}p_{11}-p_{10}p_{01}\) is also the covariance of the two coordinate indicators. It proves failure of positive association, in addition to the lattice condition. Since \(p_{01}>0\), conditioning further on \(\eta_v=0\) forces \(\eta_u=1\), so the stated failure of the original finite-energy interval is genuine. The square coordinates in (7) form the complete induced four-vertex cubic graph.

## Actual opposite-color connection probes

A free pendant leaf leaves the core spin law, replica allocation law, and core FK marginal unchanged. Conditional on the root color, its allocation continuation probability and doubled-coupling FK opening probability multiply to \(\tanh\beta=t\). The root-spin orientation does not enter this probability, so the two leaf event randomizations remain independent conditional on the complete core.

The events in (7a) therefore have conditional probabilities \(t\eta_u\) and \(t(1-\eta_v)\). Their covariance after the original plus source conditioning is exactly \(-t^2\operatorname{Cov}(\eta_u,\eta_v\mid A_{ab}^+)\), proving the positive coefficient in (7b). All six displayed event endpoints are distinct. The proposed leaf coordinates have precisely their stated incident edges, so the six-vertex realization is induced and uses unchanged uniform coupling.

## Independent weighted source groups

Each pendant tree contributes a root-spin-independent partition factor. Its source-to-root colored connection probability is the product of the original single-edge \(\tanh J_e\) factors. Different trees are independent once the core is fixed; sharing the fixed root \(u\) for the third and fourth trees creates no additional branch factor. The four source supports are disjoint and exclude their roots.

These observations prove all three conditional formulas in (9), including the joint product. Under the weighted plus tilt, integrating the first two trees multiplies the core density by \(\alpha_1\alpha_2 A_{ab}^+\); that deterministic factor cancels from the tilt normalizer. The core allocation law is exactly the table already computed.

The second connection uses two distinct source groups whose only meeting vertex is the auxiliary root \(u\). Its mean is \(\alpha_3\alpha_4/2\). The joint mean is \((\prod_i\alpha_i)q\,p_{01}\), giving the positive value in (10). Together with \(C_{12}=2\mathbb E Q_{12}^+\) and \(C_{34}=2\mathbb E Q_{34}^-\), this yields the normalized deficit \(C^2/(1+C^2)\) in (11). No actual source coordinate is identified with another, and every source weight is independently summed.

The four leaf coordinates in (12) introduce exactly \(x_1a,x_2b,x_3u,x_4u\) and no unintended edges. This verifies the induced eight-vertex uniform-coupling realization. The statement about arbitrary tree weights is correctly separated from a claim about fixed macroscopic smooth supports in the full cubic lattice.

## Conditional-law scope

The primary [Lemma 3.3 and Remark 3.4](https://arxiv.org/html/2602.05886v1) were inspected directly, together with their surrounding monotonicity discussion. The permitted conditioning fixes allocation variables on \(S\) and plus edges on \(H\subset E(S)\); both endpoint allocations must therefore be known before an edge is queried. The paper distinguishes this from unproved general monotonicity of the plus-edge marginal.

The source correctly distinguishes these admissible complete histories from conditioning on the union of alternative source-connection routes. Forgetting a history can mix its conditional laws, and the square example proves that the resulting mixture need not preserve association. The claimed obstruction does not invalidate the original joint-color FKG theorem, the allocation-only conditional reveal identity, or the admissible-history result.

Every finite-graph formula holds at unchanged bond strength \(\beta_c\). Neither the finite examples nor their weighted decorations are asserted to disprove a theorem restricted to the full homogeneous infinite critical state. No new critical lower bound, test, or numerical approximation was required for this review.

## Scope pointer transfer

The exact saved diff in [opposite-color-cutset-control.md](../work/opposite-color-cutset-control.md) was inspected against this completed review. It adds one scope paragraph linking the source-conditioned color obstruction. The transfer passes: it retains failure of allocation FKG and reversal of opposite-color association for actual pair-connection events, the finite induced cubic examples at unchanged uniform coupling including \(\beta_c\), the exact source normalizers, and the extension with four independent source sums.

The paragraph correctly says that the block theorem cannot automatically be reused after the source tilt. It preserves the distinction from permitted complete exploration histories and explicitly excludes a claimed failure in the full infinite critical state. No proof or hypothesis is changed, and no new canonical theorem is introduced.
