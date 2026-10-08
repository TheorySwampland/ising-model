# Second independent review of homogeneous physical color transport

Research date: 2026-10-08. This is a fresh nonparticipating post-freeze review of the complete [homogeneous physical color transport manuscript](homogeneous-physical-color-transport.md), equations (1)–(17). The reviewed SHA-256 is `71ab03fc6896843c7c430f4df7f302d5890de90cfea5ca5a3599d2be5c03f428`. This reviewer did not read or discuss the argument during its development. The separate peer-Hilbert interface review did not involve this manuscript. The present conclusions come from the actual frozen source and an independent reconstruction, without reading the primary review.

**Verdict: pass.** Both endpoint spin marginals are correct, the majority-root cost has the stated physical-spin normalization, and the annealed reduction, entropy constants, canonical passage, cross-pair telescope, and uniform finite-source consequence all follow. No mathematical correction is required.

The accepted allocation/color interface was checked in [replica-localization.md](../work/replica-localization.md), including its arbitrary nonnegative finite intralayer couplings and signed rung fields. The ordered allocation and canonical profile interfaces were inspected in [boundary-step-response.md](../work/boundary-step-response.md). The existing distinction between complete allocation and observed physical spin reconstruction was checked in [physical-slice-response.md](../work/physical-slice-response.md). Canonical uniqueness, local stability, and the bulk infrared bound are used at their established interfaces. No old proof or numerical verification was rerun.

## Actual allocation and color marginal

In (1), the change of variables to \(s=(\sigma+\tau)/2\) and \(d=(\sigma-\tau)/2\) gives two free zero-field Ising models with couplings \(2J\), on the allocation and its complement. The rung field contributes only to the allocation weight. The accepted allocation lattice condition holds for arbitrary signs of the rung fields and nonnegative \(J\), so \(h^0\le h^1\) permits an ordered finite allocation coupling \(A\subset B\).

For fixed nested color domains \(U\subset V\), extending the smaller graph by isolated vertices and zero omitted-edge parameters puts both free FK laws on a common finite vertex set. The common factor from isolated vertices cancels on normalization. Free FK monotonicity therefore provides the stated bond coupling with \(\omega_U\subset\omega_V\), at the correct parameter \(1-e^{-4J_{ab}}\). Every lower cluster inside \(U\) is contained in one upper cluster.

Conditional on both bond configurations, all sampled lower roots are independent fair signs. For each upper cluster, the weighted sum of its lower roots has a symmetric distribution under simultaneous sign reversal. Taking its sign and resolving ties with an independent fair coin therefore gives a fair upper root, including when all observed weights vanish. Different upper clusters use disjoint lower-root sets and independent tie coins. Their upper roots are consequently independent fair signs conditional on both bond configurations. Averaging over the FK coupling gives exactly the required free color-spin marginal in each domain; the dependence of the root selection on \(D\) does not change either marginal.

The two color couplings are taken independently conditional on \(A,B\). At endpoint zero, their joint marginal is precisely the product of the color kernels on \(A\) and \(A^c\), and depends only on \(A\), not on \(B\). At endpoint one it is the product of the kernels on \(B\) and \(B^c\), depending only on \(B\). Hence integrating the ordered allocation coupling preserves independent colors conditional on each endpoint's own allocation. This endpoint dependence is the required justification; merely mixing unspecified product kernels would not establish it. The construction therefore couples the full actual finite spin laws in (1).

## Majority cost and annealed reduction

At a site whose allocation is unchanged, a color-root mismatch flips both physical spins. For a fixed upper cluster, let \(Y=\sum_iw_i\varepsilon_i\). Twice the weighted number of color mismatches equals \(W_K-|Y|\) under the majority rule, including a tie. Thus (4) already contains the physical factor of two.

Conditioning on every root except one with maximal weight gives

\[
\tfrac12(|x+w_i|+|x-w_i|)=\max\{|x|,w_i\},
\]

so \(E|Y|\ge\max_iw_i\). If the maximum observed weight is positive, it is an integer at least one. Its products with all remaining observed weights already dominate their sum, giving

\[
W_K-\max_iw_i\le\sum_{i<j}w_iw_j.
\]

When no observed old vertex is present, both sides vanish. A single observed lower component also incurs zero cost. The last sum counts distinct unordered pairs of observed old vertices lying in the same upper cluster and different lower clusters. Under monotone bonds, its expectation is exactly the sum of upper connection probabilities minus lower connection probabilities. The free Edwards–Sokal identity converts these to the normalized propagator difference in (5), with its stated coefficient.

At an allocation-switch site, the two physical products are opposite. Of the two spins, exactly one differs for every pair of orientations. This proves (6) pointwise and justifies the coefficient one in (7), independently of the root choices in the two color channels.

Conditional zero-mean color laws eliminate the mixed \(s,d\) terms in \(P_i(\sigma_a\tau_b)\), giving (8): \(M_i=S_i-T_i\). Both color propagators are symmetric, so \(M_i(a,b)=M_i(b,a)\). The allocation integrand for \(S_i\) is increasing by domain monotonicity and its membership indicator; the one for \(T_i\) is decreasing. Hence \(M_1-M_0\) is entrywise nonnegative, including on the diagonal.

For an unordered pair in the common plus domain, its term in (7) equals the full increment of the increasing allocation integrand. For pairs newly entering the plus domain, the omitted increment is nonnegative. The same argument on the complements bounds the minus-channel term by the decrement of its decreasing integrand. Averaging over the actual allocation coupling yields the unordered off-diagonal sum of \(M_1-M_0\).

On the diagonal, \(M_i(a,a)=P_i\alpha_a\), and

\[
E|D\cap(B\setminus A)|
=\tfrac12\sum_{a\in D}(M_1-M_0)(a,a).
\]

Symmetry changes the unordered off-diagonal sum plus this diagonal contribution into exactly \(\tfrac12\sum_{a,b\in D}(M_1-M_0)(a,b)\), proving (3). There is no missing diagonal, duplicated off-diagonal term, or additional physical factor of two. Empty domains, isolated vertices, zero couplings, and a singleton observed set are covered by the same construction.

## Entropy constant and canonical passage

The entropy section separately restricts to physical cubic degree at most six and coupling magnitudes at most \(\beta\), which is sufficient for the stated constants. Flipping one physical spin changes the exponent by at most \(12\beta\). Pairing each full spin configuration with that flip, while summing all unobserved spins, preserves the same two-sided ratio bound for the observed marginal. Each log probability is therefore \(12\beta\)-Lipschitz in physical Hamming distance.

For \(f=\log P_0^D-\log P_1^D\), the Lipschitz constant is \(24\beta\). Any coupling of its two marginals satisfies

\[
J(P_0^D,P_1^D)
=E[f(X)-f(Y)]
\le24\beta E d_{\rm H}(X,Y).
\]

Combining this with (3) gives the coefficient \(12\beta\) in (9). Jensen in each entropy direction gives \(J\ge-4\log\operatorname{Aff}\); hence (10) has the coefficient \(3\beta\). Both estimates concern the complete observed physical spins.

For fixed finite \(D\), symmetric free folded boxes unfold to critically dominated physical boxes with the prescribed endpoint couplings. Canonical local convergence passes the finite collection of observed probabilities and two-point functions. Physical finite energy keeps every limiting observed atom positive, so both entropy sums converge. A subsequence of the finite observed couplings also preserves the Hamming bound. This construction requires no free-color specification conditional on an infinite allocation. A coupling can be chosen separately for each \(D\), as the source states.

## Homogeneous geometry and cross-pair telescope

The fold (11) maps the original negative bonds at \(y=0\) to \(y=1\) into boundary rungs with the stated sign step. All interactions internal to either open layer remain positive. The shift changes only the rung row \(r=0,x=1\), and its field is exactly \(h^1_{r,x,z}=h^0_{r,x-1,z}\ge h^0_{r,x,z}\). This verifies (12), including its direction.

Translation covariance of the canonical states then gives (13) for the fixed two-point observable. Entrywise monotonicity has already been obtained by finite-volume allocation/color comparison followed by the canonical limit, so \(F_{r,r',d}(x)\) is nonincreasing in \(x\).

Holding \(r,r',d\) fixed and translating the observation to a fixed location, the coupling fields stabilize locally to all-positive boundary rungs as \(x\to-\infty\). Those rungs glue the two layers into the homogeneous cubic ferromagnet. The physical displacement between the observed spins is \((d,r+r'+1,0)\), so this limit is the displayed positive propagator. As \(x\to+\infty\), the local limit has all-negative boundary rungs. Reversing the entire \(\tau\) layer changes all those rungs to positive and multiplies the cross-layer observable by minus one. Canonical gauge covariance therefore gives the displayed negative propagator limit.

Consequently the nonnegative series telescopes exactly:

\[
\sum_{x\in\mathbb Z}[F_{r,r',d}(x-1)-F_{r,r',d}(x)]
=2G_c(d,r+r'+1,0).
\]

This proves (14) for every specified depth pair and transverse difference. The argument uses local stability of translated canonical fields; it does not assume that translating a fixed finite box preserves its boundary.

## Physical strip and finite-source consequence

For each ordered depth pair \(r,r'\) and difference \(d=x'-x\), the allowed \(x\) values in \(D_{R,L}^2\) form a finite subset of the nonnegative series in (14). Thus

\[
\sum_{a,b\in D_{R,L}}(M_1-M_0)(a,b)
\le2\sum_{r,r'=0}^{R}\sum_{|d|\le2L}G_c(d,r+r'+1,0).
\]

Substitution in (9) gives (15) with coefficient \(24\beta\). In the infrared estimate, the term \(d=0\) is at most \(K_{\rm IR}\), since \(r+r'+1\ge1\), while each nonzero term is at most \(K_{\rm IR}/|d|\). This gives (16) for all integer \(R,L\ge0\), including \(H_0=0\). For \(L\ge1\), \(H_{2L}\le1+\log(2L)\) gives the stated logarithmic bracket. The displayed depth factor remains \((R+1)^2\); it has not been suppressed in a full-plane claim.

For any deterministic \(0\le t_z\le1\), the actual canonical field lies between the two homogeneous endpoint fields. The finite allocation/color argument and local convergence therefore give \(M_0\le M_{\mathbf t}\le M_1\) entrywise. Applying (9) to the ordered pair \((h^0,h^{\mathbf t})\), then bounding its correlation increment by the homogeneous one, proves (17).

For \(t_z=\theta\mathbf1_{\{|z|\le N\}}\), the coupling increment is exactly \(2\beta\theta\) on the selected row. The bounded full Gibbs source written in the manuscript therefore changes the negative rung from \(-\beta\) to \(-\beta+2\beta\theta\), within the admissible interval. The entropy bounds are uniform in its length and in \(0\le\theta\le1\). At \(\theta=1\), local stabilization as \(N\to\infty\) identifies the homogeneous endpoint. No infinite full-configuration exponential density is defined or needed.

## Scope and provenance

All equations (1)–(17), both endpoint marginals, FK refinement, independent fair-root laws, majority cost, annealed \(S-T\) reduction, diagonal coefficient, Hamming-to-entropy constants, canonical passage, homogeneous cross-pair identity, and uniform finite-source statement pass. An auxiliary nonparticipating audit independently checked (1)–(10), assuming only the accepted allocation order and finite FK monotonicity; its detailed marginal and constant check agrees with this reconstruction.

The result applies simultaneously to all physical spins of each stated finite observed set. The source correctly declines to sum it through successively pinned depth columns, since its construction uses free color kernels and independent fair roots. Its logarithmic dependence on the transverse window and retained double depth sum do not give a uniform entropy bound on the infinite strip or complete physical plane. The retained majority cost may permit further improvement, but no such estimate is included in this review or the source.

Only this new second-review file was written. No source manuscript, canonical theorem, navigation file, old verification, numerical scan, or commit was changed.
