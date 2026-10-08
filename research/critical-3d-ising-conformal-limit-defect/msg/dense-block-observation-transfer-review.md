# Independent dense block observation review

Research date: 2026-10-08. Read the complete actual [source theorem](dense-block-observation-transfer.md), equations (1)–(20), and independently reconstructed its common-kernel reduction, nonplanar derivative, geometric budgets, constants, and infinite-record passages. Result: approved without mathematical correction. The previously established finite ghost comparison, canonical local stability, and scalar conditional Rényi theorem are accepted interfaces; their old proofs were not rerun. No canonical file existed at this source-review stage.

## Common interior kernel

Every neighbor of a vertex in \(V^\circ\) lies in \(V\), and every neighbor outside \(V^\circ\) belongs to the inner boundary \(\Sigma(V)\). Thus the finite DLR kernel on \(V^\circ\) depends on the exterior only through those observed boundary spins. If all couplings touching \(V^\circ\) are amplitude independent, this kernel is identical under the two amplitudes. Averaging the remaining exterior spins preserves it, proving (4).

For the separated finite collection, no edge joins the different interiors, so the DLR kernel factors into the product of the block kernels. Each is independent of amplitude. The actual likelihood on the full cube union therefore equals the boundary likelihood pointwise. Integration proves (5), including each directed relative entropy, every finite Rényi order, and max-relative entropy. This is a genuine equality for the retained physical observations, proved at each finite collection; no infinite-plane or infinite-union factorization is being assumed.

## Nonplanar score

The finite ghost argument behind (6)–(7) does not use a common longitudinal height for the pins. It uses the signed energy product theorem on the auxiliary graph, positive-reference covariance and magnetization bounds, and the new physical site's degree-six field bound. These remain valid for arbitrary finite pin sets and for repeated probe labels. Thus the spatial envelope in (6) and the factor \(c_0^{-1}\) in (7) are correct.

For a finite set \(F\) with height bound \(H\), every remote propagator is at most \(K/(|z|-H)\). With \(r\) previous pins, the unchanged sequential calculation bounds the next conditional energy change by \(2r(r+1)K^2/[c_0(|z|-H)^2]\). Summing \(r=0,\ldots,k-1\) gives exactly

\[
C_k=\frac{2K^2(k^3-k)}{3c_0}
\]

in (8). The two remote tails satisfy
\(\sum_{|z|>N}(|z|-H)^{-2}\le2/(N-H)\).
Multiplication by the actual coupling increment \(2\beta|v|\) gives the stated log-probability error \(4\beta C_k|v|/(N-H)\).

The comparison is uniform in the admissible intermediate backgrounds. Local stability and positivity of each fixed observed atom pass the remote-source truncation to the actual homogeneous laws. At fixed cutoff the derivative is a bounded-source derivative; the difference quotient error is uniform in its small increment. Sending that increment to zero and then removing the cutoff identifies the actual homogeneous derivative. The same summable tail and local continuity give continuous derivatives. Subtracting the two finite-pattern score series therefore proves the actual conditional identity and estimate (9). No infinite full-row density or transported matching-law substitution is involved.

## Block geometry

For (10), \(p>5a+5/2\) implies \(p>a+1\). Consecutive center separation is at least \(R(j+1)^{p-1}-1\), exceeding the two radii by more than two for \(R\ge8\). The cubes are therefore separated. Also \(Rj^p\ge8r_j\), so they avoid both endpoints of every changed row bond. Their common interior couplings satisfy the hypothesis of (4).

Since \(r_j\ge1\), the exact inner-boundary count is

\[
(2r_j+1)^3-(2r_j-1)^3=24r_j^2+2\le26j^{2a},
\]

verifying (11). At a vertex of block \(j\), the transverse distance to either source-row endpoint is at least \(Rj^p-r_j-1\ge3Rj^p/4\). If \(|z|>Rj^p\), the longitudinal separation is at least \(|z|-r_j\ge7|z|/8\). Thus the propagator is indeed bounded by \(v_j(z)=2K/\max\{Rj^p,|z|\}\).

During the reversed finite reveal, all previous pins lie in blocks of index at least \(j\), including only a partial current boundary. Their row propagator sum is bounded by the deterministic \(W_j\) in (12), which harmlessly includes all of the current block and all higher blocks beyond the finite collection. Setting the remaining factor \(M_A(a)\le1\) gives two copies of \(v_jW_j\) and two copies of \(W_j^2\) in (6). Multiplication by \(2\beta/c_0\) and Cauchy–Schwarz give exactly (13).

## Row summation and explicit constants

The decreasing row kernel has zero term at most \(1/r\) and positive-half-line integral \(2/r\), so its full integer sum is at most \(5/r\). Therefore

\[
\|v_j\|_2\le\frac{\sqrt{20}K}{\sqrt R}j^{-p/2}.
\]

With \(q=p/2-2a>1\), Minkowski and (11) give

\[
\|W_j\|_2\le\frac{26\sqrt{20}K}{\sqrt R}
\sum_{\ell\ge j}\ell^{-q}
\le\frac{26\sqrt{20}KZ_q}{\sqrt R}j^{1-q},
\]

where \(Z_q=1+(q-1)^{-1}\). This proves both parts of (14) and the claimed \(\ell^2\) existence of the deterministic infinite envelope.

Substitution in (13) gives

\[
\frac{80\beta K^2}{c_0R}
\left[26Z_qj^{2a+1-p}+26^2Z_q^2j^{4a+2-p}\right].
\]

The second exponent is larger by \(2a+1>0\), so (15)–(16) follow for \(j\ge1\). Multiplying the squared bound by the boundary size gives exponent \(10a+4-2p<-1\). Integral comparison yields exactly the coefficient

\[
26A_{a,p}^2\left(1+\frac1{2p-10a-5}\right)
\]

in (17).

For the concrete \(a=1,p=8\), \(q=2\), \(Z_q=2\), and

\[
80(26\cdot2+26^2\cdot4)=80(52+2704)=220480.
\]

Also \(2p-10a-5=1\), so \(C_{a,p}=52A_{a,p}^2\). This checks the complete explicit normalization \(A_*=220480\beta K^2/c_0\), \(C_*=52A_*^2\) in (2).

## Rényi transfer and infinite record

Every finite deterministic reversed order is legitimate for the conditional Bernoulli theorem: (9) is uniform in its actual observed history and amplitude, and the scalar cost per reveal is \((\alpha/2)d^2\gamma^2\). Equations (11), (16), and (17) therefore bound both Rényi directions on the boundary union. Exact common-kernel equality then gives (18) for all physical spins in the finite cube union.

The source correctly separates this calculation order from the order used for infinite observation. The finite joint divergence is independent of its reveal order. On the natural increasing sigma-fields of cubes \(1,\ldots,n\), the actual consistent canonical likelihood ratios form a mean-one martingale. The uniform finite joint Rényi bounds make this martingale bounded in every fixed \(L^\alpha\), \(\alpha>1\), hence uniformly integrable. Its mean-one limit identifies the actual full observed law on finite cylinders. The reverse bound proves mutual absolute continuity, and Fatou passes each finite likelihood moment. Reverse moments also supply every finite inverse-likelihood moment. Thus (3), including its infinite-record and full-strength scope, is justified.

Relative entropy follows either by the finite-alphabet order limit followed by increasing observations, or by the same finite-observation entropy bounds. Each direction has coefficient \(C_*/2\), and their Jeffreys sum has coefficient \(C_*\), as stated.

## Bounded density and scope

For the stronger condition \(p>6a+3\), the unsquared boundary budget has exponent \(6a+2-p<-1\). Integral comparison gives exactly \(L_{a,p}\) in (19). Every finite-prefix log likelihood is pointwise bounded by \(dL_{a,p}/R\), even though that bound was proved in a different reveal order for each prefix. The natural likelihood martingale is therefore bounded between the same positive constants, and its limit retains these bounds. This proves (20); no uniformly convergent reverse-order infinite series is being asserted.

For radius \(j\), the example \(p=10\) satisfies \(p>9\). The main choice \(p=8\) is correctly given only square-summable information control, not a bounded-density conclusion. Restrictions to the planar squares or other subsets inherit the bounds by data processing. The full countable union is still spatially sparse; no dense-plane or complete-slab result is inferred. Global complete-configuration singularity at distinct homogeneous amplitudes is consistent with equivalence of these observed restrictions.

## Verdict

All equations (1)–(20), explicit constants, physical source domains, common-kernel identities, actual nonplanar derivatives, and finite-to-infinite passages pass without correction or an added hypothesis. The theorem concerns actual physical spins inside growing dense blocks, not merely their boundary as a substituted observation. Its exact boundary likelihood reduction preserves that distinction. Only this review note was written; no source, canonical file, navigation file, numerical test, or commit was changed.

## Canonical promotion review

Read the complete actual [canonical theorem](../work/dense-block-observation-transfer.md) and compared it with the independently reviewed source. Approved without correction. All twenty equations, explicit constants, common-kernel likelihood identity, nonplanar homogeneous derivative, reveal-order argument, natural-prefix martingale limit, and stronger bounded-density condition are unchanged. The separated-block scope and distinction from a complete plane or slab are preserved.

The diff consists only of three dependency-link relocations and the final review-attribution paragraph. The links correctly identify the sparse-observation theorem, homogeneous finite-pattern theorem, scalar conditional Rényi source, and completed source review. The final paragraph accurately records that the source and its independent audit were read before promotion. No new proof, numerical scan, navigation change, or commit was performed for this saved-file promotion check.
