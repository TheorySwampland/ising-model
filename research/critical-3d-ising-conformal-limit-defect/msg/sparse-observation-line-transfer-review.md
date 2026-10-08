# Independent sparse observation review

Research date: 2026-10-08. Reviewed the complete saved [source note](sparse-observation-line-transfer.md), equations (1)–(19), and reconstructed all new estimates, constants, information inequalities, and infinite-observation passages. Result: approved without mathematical correction. The accepted ghost-pinning theorem, actual homogeneous differentiation, critical propagator estimate, and complete-law equivalence criterion were used through their stated interfaces; their old proofs were not rerun.

## Ghost bound and actual score

In the augmented positive reference, fixing the ghost to plus gives the physical plus-field model. Its two-point function decomposes as

\[
G_J(x,a)=\operatorname{Cov}_A^+(\sigma_x,\sigma_a)+m_A(x)m_A(a),
\qquad G_J(x,g)=m_A(x).
\]

The accepted positive-field covariance and sequential-pinning bounds give \(\operatorname{Cov}_A^+\le G_c\) and \(m_A(v)\le\min\{1,\sum_{b\in A}G_c(v,b)\}=M_A(v)\). Thus (5) retains a valid factor \(M_A(a)\), rather than inserting it into an unrelated signed-state estimate.

Apply the accepted signed energy product theorem to the two probes \(\sigma_{x_z}\sigma_{y_z}\) and \(\sigma_a\sigma_g\). The first crossing product is bounded by

\[
G_c(x_z,a)M_A(y_z)+M_A(x_z)M_A(a)M_A(y_z),
\]

and the second supplies its exchanged counterpart. Their sum is exactly \(\mathcal C_{A,a}(z)\) in (1). The hard-pin limit is legitimate because the positive estimates are uniform in the ghost strength. The ghost couplings are not being asserted to lie in the physical critically dominated class.

The further observed site \(a\notin A\) has no ghost edge. Its conditional physical field remains bounded by \(6\beta\), even under arbitrary preceding signed pins, so the exact binary conditioning denominator is at least \(c_0=1-\tanh(6\beta)\). This verifies (6). Canonical passage involves only fixed finite observed atoms, whose probabilities have a finite-energy lower bound.

For each finite planar history, the accepted homogeneous theorem differentiates its actual positive probability and gives an absolutely convergent full-row score series. Subtracting the history score from the augmented-history score cancels the common unconditional row means. This gives (7) with factor \(2\beta\). The products in (1) have inverse-square row tails for every fixed finite history, so summing (6) proves (2). Continuity and one-sided endpoint interpretations are inherited from the same finite-pattern theorem. Empty preceding history gives zero budget and the correct fair single-spin law.

## Conditional information and infinite record

Equation (2) bounds both conditional log-probability derivatives by \(\Gamma_j\), hence the conditional logit derivative by \(2\Gamma_j\). The scalar Bernoulli identity (8) then has coefficient \(\alpha(\alpha-1)d^2\Gamma_j^2/2\), exactly as in the separately derived conditional Rényi transfer lemma. Integrating its scalar log-normalizer curvature uses no extrapolated physical amplitude.

Conditioning the last factor of the finite likelihood product on the previous observed history and iterating proves (9) and (3). All bounds are uniform in that history, so the endpoint law carrying the expectation is retained. The relative-entropy coefficient \(1/2\) per direction and Jeffreys coefficient one follow by the finite-alphabet limit \(\alpha\downarrow1\). Lower positive orders follow by Rényi monotonicity without an asserted extra factor of their order.

With \(\sum_j\Gamma_j^2<\infty\), the actual finite-prefix likelihood martingale is bounded in every fixed \(L^\alpha\), \(\alpha>1\). Uniform integrability yields a mean-one density on the infinite record. Its finite restrictions coincide with those of the actual canonical restriction \(P_t\); finite cylinders determine that record law. Reversing the endpoints proves equivalence. Fatou transfers the positive likelihood moments. Reverse moments supply the inverse-likelihood moments, with their orders shifted by one when changing the integrating law. Thus the claim of all finite positive orders is valid.

If \(\sum_j\Gamma_j<\infty\), each conditional log-likelihood increment is bounded by \(d\Gamma_j\). The resulting series converges uniformly over all infinite spin sequences. Its exponential is bounded above and below, normalization passes by uniform convergence, and finite restrictions identify the canonical observed law. This proves (4). Square summability alone is correctly not used to assert a bounded density.

## Ray geometry and kernel constant

For \(R\ge2\), \(p\ge2\), the observed vertices in (10) are distinct. Each distance to either row endpoint is at least \(\max\{(R/2)j^p,|z|\}\), because
\(\lceil Rj^p\rceil-1\ge(R/2)j^p\).
The standing critical bound \(G_c(v,w)\le K/(1\vee\|v-w\|_\infty)\) therefore gives both propagator envelopes \(u_j\). In (1), the two first terms are at most \(2u_jV_{j-1}\), and the last at most \(2T_jV_{j-1}^2\). Multiplication by \(2\beta/c_0\) gives exactly (11).

For the kernel in (12), its positive-half-line summand is decreasing. The zero term is \(1/(rq)\le1/q\), and

\[
\int_0^\infty\frac{dx}{\max(r,x)\max(q,x)}
=\frac{2+\log(q/r)}q.
\]

Counting both half-lines yields \((5+2\log(q/r))/q\), including the displayed constant five. Substituting \(r=(R/2)i^p\), \(q=(R/2)j^p\) gives the source's next kernel bound with coefficient \(2K^2/R\).

The inequality \(\sum_{i<j}\log(j/i)\le j\) makes the first sum in (13) at most \((2K^2/R)(5+2p)j^{1-p}\). Sorting the double sum in \(V_{j-1}^2\) by its larger index, and counting its diagonal twice, gives the second coefficient \(4K^2(5+2p)/R\). Thus both estimates in (13) are valid.

The ceiling difference is at least \(R(j^p-i^p)-1\), which is at least \((R/2)(j^p-i^p)\) in the stated range. Also

\[
j^p-i^p\ge j^{p-1}(j-i)
\]

because \((i/j)^p\le i/j\). The pair propagator sum then gives
\(T_j\le(2K/R)j^{1-p}H_{j-1}\).
Combining this with both terms of (13) gives (14), including the factor \(4K/R\) multiplying its harmonic product. No rounding loss or extra factor is missing.

## Quadratic-ray constant

Setting \(p=2\) in (14) gives \(A_p=9\) and \(G_R=72\beta K^2/(c_0R)\), as in (15). With \(L_j=1+\log j\ge1\),

\[
[1+(4K/R)H_{j-1}^2]^2
\le(1+4K/R)^2L_j^4.
\]

For \(f(x)=(1+\log x)^4/x^2\), direct integration gives

\[
\int_1^\infty f(x)\,dx=65,
\qquad \max_{x\ge1}f(x)=f(e)=16/e^2.
\]

The positive function is unimodal. Bounding its integer sum by the integral plus twice its maximum gives
\(\sum_{j\ge1}f(j)\le65+32/e^2<70\).
This verifies the explicit constant 70 in (16). Finally \(R\ge2\) gives \(1+4K/R\le1+2K\), producing exactly the displayed \(C_2\).

The general likelihood theorem now proves (17) for every finite prefix and for the actual full infinite quadratic-ray record. Its \(R^{-2}\) entropy and Rényi costs hold for the full homogeneous line change, including \(d=1\). No max-relative entropy is claimed in this case.

## Faster-ray bound

For \(p>2\), integral comparison gives

\[
\sum_{i\ge1}i^{1-p}\le1+\frac1{p-2}=Z_p.
\]

The function \(x^{1-p}(1+\log x)\) is decreasing on \([1,\infty)\), and its integral there is \((p-2)^{-1}+(p-2)^{-2}\). Hence its integer sum is at most the displayed \(Y_p\). In (14), use \(H_{j-1}\le1+\log j\), the partial sum bound \(Z_p\), and \(1\le1+\log j\). Summation yields exactly \(\Lambda_{R,p}\) in (18), of order \(R^{-1}\) at fixed \(\beta,K,p\).

The uniform log-likelihood result (4) proves (19). Since the budgets are nonnegative, \(\sum_j\Gamma_j^2\le(\sum_j\Gamma_j)^2\le\Lambda_{R,p}^2\), validating the additional Rényi and relative-entropy claims. The bounded inverse density is justified by the actual uniform log-likelihood limit.

## Scope verdict

The complete-configuration singularity statement uses the accepted line-coupling theorem in its precise geometry: distinct homogeneous amplitudes differ by the same nonzero increment on infinitely many disjoint transverse bonds, so the squared-increment sum diverges. Sparse observation is a measurable restriction and can have equivalent laws, as proved here. No contradiction or reverse data-processing assertion occurs.

All equations (1)–(19), explicit constants, canonical identifications, and stated information consequences pass. The source correctly distinguishes sparse observed spins from sparse source changes and from a complete slab or dense plane. No mathematical correction or additional hypothesis is required. No navigation file or commit was changed.

## Canonical promotion review

Reviewed the complete actual [canonical theorem](../work/sparse-observation-line-transfer.md) after promotion and compared it with the reviewed source. Approved without mathematical or editorial correction. All nineteen equations, constants, proof steps, infinite-observation identifications, and scope qualifications are unchanged. The three relocated dependency links correctly point to the homogeneous finite-pattern theorem, the scalar Rényi source, and the complete-law equivalence theorem. The new final paragraph correctly records the completed source and scalar reviews. This check is of the saved canonical file itself; it does not rely only on an intended copy operation.

The scalar source's pending-interface prose was also updated to link the completed canonical geometry and both independent reviews; none of its mathematical statements or constants changed. No navigation file or commit was changed.
