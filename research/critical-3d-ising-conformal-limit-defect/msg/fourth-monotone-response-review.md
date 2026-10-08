# Fourth thermal response review

Review date: 2026-10-08. This is an independent reading of the complete [canonical manuscript](../work/fourth-monotone-response.md), including its final boundary-conditioning, staircase-extension, coupling-vector notation, and infinite-volume clarifications. The repository base was `4cb7417031d9f6c0af3560d7a3e21e99cf9a218e`; the reviewed manuscript was an uncommitted addition. The reviewer did not author or modify that file.

**Verdict: pass.** Equations (5)–(9) follow with the stated hypotheses and qualifications. The result concerns the actual mixed fourth deficit of the four fixed profiles along a compact source-excluding thermal perturbation. It establishes neither a large derivative at the critical endpoint nor a positive limiting fourth amplitude.

## Geometry

Pairwise disjoint compact supports have positive separation. A finite cubical neighborhood of the first support can therefore contain that support in its interior while missing the other three, including when a support has several components or surrounds another support. Its boundary has a finite rectangular face cover. This justifies both a fixed positive distance from every source and the \(O(R^2)\) bound on the lattice boundary layer \(Z_R\); no regularity of the original support boundaries is assumed.

For \(z\in Z_R\), an edge touching \(B_\infty(z,\lfloor\eta R\rfloor)\) has midpoint at sup-norm distance at most \(\eta R+O(1)\) from \(R\partial P\). It consequently belongs to the prescribed midpoint window for all sufficiently large \(R\), including when the edge crosses the local ball boundary. The shell is fixed in physical coordinates, its closure misses every support, and its lattice edge count is \(O(R^3)\).

Every lattice path from the first source support to the second crosses \(R\partial P\); a vertex of the crossing edge lies in \(Z_R\). Its distance from both source endpoints exceeds the local ball radius. The path therefore supplies a connection from that vertex to the ball exterior. This proves the deterministic event inclusion used before (14).

## Subcritical estimate

The positive mass in (4) is justified by [Duminil-Copin–Tassion, Theorem 2.1(3), printed p. 9](https://www.ihes.fr/~duminil/publi/sharpness%20perco%20Ising.pdf). The inspected January 20, 2018 version gives an exponential upper bound for the homogeneous finite-range plus-state two-point function below criticality. Ferromagnetic comparison places the free two-point function below it. Thus the infimum defining \(\mathfrak m(s)\) is strictly positive, and its definition gives the required exponential bound without a prefactor depending on \(s\).

For a finite ball with its exterior neighbors fixed to plus, retaining the crossing edges produces the finite fields \(h_y=\beta'\#\{u\notin B:u\sim y\}\). They are nonnegative, supported on the inner boundary, and uniformly bounded by \(6\beta_c\). Along their common interpolation, the second derivative of the center magnetization is the nonnegative-field-weighted sum of third cumulants. The finite-graph, nonuniform-field form of [GHS stated in Camia–Garban–Newman, Theorem 3.6, printed p. 27](https://arxiv.org/pdf/1205.6610) makes that derivative nonpositive. Spin symmetry at zero field then gives \(F(1)\le F'(0)=\sum_y h_yG^{\rm free}_{B,\beta'}(z,y)\).

All sites carrying these fields are at graph distance at least the ball radius from its center. Domain monotonicity and the \(O(r^2)\) number of inner boundary sites yield (12), with a prefactor uniform for \(0<s\le\beta_c/2\).

The final manuscript correctly conditions on FK edges with neither endpoint in the ball. Its internal and crossing edges remain random. The conditioned outside graph supplies a partition of the exterior neighbors; full wiring dominates every such partition for this increasing connection event. Fixing the common wired cluster spin to plus identifies its connection probability with the finite-field magnetization just estimated. This proves (13) with the same crossing-edge convention on both sides. Multiplying the \(O(R^2)\) boundary-layer count by the \(O(R^2)\) ball estimate gives precisely \(CR^4e^{-\gamma R\mathfrak m(s)}\) in (14), with \(\gamma=\eta/2\) valid at large \(R\).

## Normalization

The switching upper bound contracts to \(Q_R(s)\le2C_{12,R}(s)C_{34,R}(s)\). Replacing only the second covariance by its critical value and bounding the first by the maximal first-to-second correlation gives (15).

The source-star inequality centered at the third marked source retains \(G_c(x_3,x_4)\). The other two factors have the uniform lower bound \(c_*R^{-2}\), since all physical source locations lie in one bounded set. Independent summation over the four original coordinates gives (17), including its coefficient two. Dividing cancels \(A_{1,R}A_{2,R}C_{34,R}(0)\), rather than estimating it again. The additional factor \(R^4\) in (18) therefore changes the shell estimate's \(R^4\) into the asserted \(R^8\).

All four weights remain fixed and nonnegative, and the arbitrary common normalization \(b_R\) cancels. For sufficiently large \(R\), each source mass is positive. Positive couplings, finite-path correlation lower bounds, and the source-star inequality make both deficits strictly positive. The separate clock theorem supplies the upper bound by one and the nonnegative edge derivatives; ordinary two-point GKS alone is not being used as a substitute for fourth-deficit monotonicity.

## Staircase

For each fixed integer \(n\), \(\mathfrak m(s_n)>0\), whereas \(12\log R/(\gamma R)\to0\). Thus the finite set in (19) is eventually nonempty and eventually contains any prescribed \(n\), proving \(n_R\to\infty\). Above a fixed sufficiently large scale, the threshold decreases and the integer cap increases, so the admissible set only enlarges. Its maximum is nondecreasing, and \(s_R\) is nonincreasing.

The final constant extension to earlier scales preserves this property even for real-valued \(R\). This replaces the draft's arbitrary-extension wording. Substitution gives \(e^{-\gamma R\mathfrak m(s_R)}\le R^{-12}\), hence (6). The construction uses homogeneous two-point data and the fixed geometry, with no selection based on the unknown fourth deficit and no claimed quantitative relation between \(s\) and its exponential mass.

## Infinite-volume response

At each fixed \(R\), the perturbed edge set, every source sum, and every energy insertion are finite. Ferromagnetic domination by the homogeneous critical model makes every plus-state magnetization vanish along the path. The plus and minus states coincide, so the finite free-volume limit is the unique Gibbs state with the modified couplings.

The normalized tilt of the critical state by \(\exp[-s\sum_{e\in W_R}\sigma_e]\) has exactly that Gibbs specification. Its denominator is strictly positive and its exponent is a bounded local observable. Differentiating this quotient therefore gives the edge derivatives and the path chain rule. The same finite local expressions converge through free-box exhaustion, including their derivatives. The argument does not differentiate a growing-window limit.

Fourth-deficit monotonicity passes to these derivatives. Strict positivity of \(Q_R(s)\) justifies the logarithmic integral. The fundamental theorem of calculus gives both identities in (20), and (6) yields (8). Continuity of the finite-tilt response gives an interior point attaining its integral average, proving (9). The critical pointwise lower bound is used after outer-volume exhaustion at fixed \(R\), with no assertion near arbitrary finite free boundaries.

## Limitation

The intermediate point in (9) lies on the softened path. Neither the local tilt nor the staircase controls its derivative by the derivative at \(s=0\) uniformly in \(R\). The mass-based choice also supplies no explicit power scale for \(s_R\). Finally, almost-total relative loss does not lower-bound \(Q_R(0)\) at a nonzero continuum scale. These limitations are stated in the manuscript and are necessary to interpret the result.

The verification is analytic. No numerical experiment or additional external asymptotic input is needed for the bounds under review.

The later research-lead integration adds a short critical-contact consequence without changing equations (1)–(20). Its two displayed inequalities are direct restatements of (2) and (12) of [the separately audited contact manuscript](fourth-monotone-contact.md), whose [review](fourth-monotone-contact-review.md) checks the original critical component law, conditional multiplicity constant, and limit order. The research lead independently reconstructed that proof and the added summary. This distinction preserves the scope of the original thermal-path audit above.
