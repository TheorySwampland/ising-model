# Review of the compensated source dipole

Date: 2026-10-06. This is an independent complete review of [compensated-dipole.md](compensated-dipole.md), equations (1)–(21), including the weak statement (16a) and the spatial flux section. The full main note, its final weak corollary, and the inherited arguments identified below were read before this review was finalized.

**Verdict: pass.** The compensating positive chord removes the unwanted finite contact term exactly. The source replacement identity, positivity, finite-volume normalizer, and fixed-number-of-stars normalization estimate are valid. The pointwise first-order continuum response has the stated conditional, coordinate-generic scope and uses an actual first-difference theorem. The weak response extends to all separated smooth tests by summation by parts. The spatial flux identity is exact but supplies no missing conformal cancellation.

## Finite coupling identity

For \(X=\sigma_x\sigma_u\) and \(Y=\sigma_x\sigma_v\), one has \(X^2=Y^2=1\) and \(XY=\sigma_u\sigma_v\). Multiplication gives

\[
(1+tX)(1-tY)(1+t^2XY)
=(1-t^4)+(t-t^3)(X-Y).
\]

Since \((t-t^3)/(1-t^4)=t/(1+t^2)=\tfrac12\tanh(2\delta)\), this is precisely (2). The cancellation of the \(XY\) term occurs before normalization.

One can also check the complete Boltzmann factor without suppressing its scalar factor. With \(\kappa=\operatorname{arctanh}(\tanh^2\delta)\),

\[
e^{2\kappa}=\cosh(2\delta),
\qquad
e^{\delta\sigma_x(\sigma_u-\sigma_v)+\kappa\sigma_u\sigma_v}
=e^\kappa\left[1+\frac12\tanh(2\delta)
\sigma_x(\sigma_u-\sigma_v)\right].
\]

If the outer spins agree, both sides reduce to \(e^\kappa\); if they disagree, the identity follows from the displayed relation between \(\kappa\) and \(\delta\). Thus there is no missing spin-dependent factor in (3).

The couplings \(\beta+\delta\) and \(\beta-\delta\) are nonnegative for \(|\delta|\le\beta\), including the endpoint cases where one bond is absent. The new chord is nonnegative and finite. Its endpoints were not joined by a nearest-neighbor bond, so it is explicitly a new interaction, as the main note states. Since \(D\in\{-2,0,2\}\),

\[
R\ge1-|\tanh(2\delta)|>0.
\]

The finite-volume denominator is \(1+s(G_{xu}-G_{xv})\), not automatically one in an arbitrary box. Reflection invariance of the prescribed homogeneous critical free state makes it one after exhaustion. The main note keeps these statements separate.

For a source set containing \(x\) and neither outer vertex, multiplication by \(\sigma_x\sigma_u\) replaces the source at \(x\) by \(u\), and likewise for \(v\). This proves (5) with its exact denominator. The possibly negative coefficient of one shifted correlation causes no positivity problem, since positivity concerns the density \(R\), which was already checked.

## Several insertions and exhaustion

For pairwise disjoint three-vertex stars, all changed original bonds and all added chords are distinct. The product of the single-star Boltzmann identities therefore has density proportional to \(R_A=\prod_i(1+s_iD_i)\). For every subset of chosen dipoles, the original source spin cancels at exactly those centers, leaving the corresponding subset of source replacements. This proves the product formula (7).

All identities are first valid in a finite free box containing the stars. At fixed mesh there are finitely many perturbed edges, and \(R_A\) is a strictly positive local observable. Convergence of its finitely many spin moments and of the reweighted numerator passes the identities through free-box exhaustion. No convergence of a nonlocal current event is required. The resulting law is the local tilt of the prescribed critical free state by those finite coupling changes, not the original nearest-neighbor law on an unchanged graph.

The permitted parameters give a uniform positive lower bound

\[
R_A\ge\left[1-\tanh(2\beta_c)\right]^n.
\]

Thus all denominators remain positive uniformly over the stated parameter interval for fixed \(n\). No monotonicity comparison between the original and mixed strengthened/weakened graphs is used in the subsequent estimates.

## Normalization and current dependency

The inherited input was read directly in [local-vector-contact.md](../../critical-3d-ising-conformal-limit/work/local-vector-contact.md), equation (8) and its switching proof. For disjoint even sets \(B,C\), it gives

\[
0\le\operatorname{Cov}(\sigma_B,\sigma_C)
\le\sum_{b\in B,c\in C}
G_{bc}\,g_{(B\setminus\{b\})\cup(C\setminus\{c\})}.
\]

The switching argument compares \((B,C)\) currents with \((B\cup C,\varnothing)\) currents. A component with an odd number of \(B\)-sources also has an odd number of \(C\)-sources. A union bound over one cross pair and a pair switch gives the displayed upper bound. The inherited source is therefore a monomial inequality, not a sign assertion for arbitrary local functions.

For the normalization calculation, every \(\langle D_i\rangle\) vanishes in the homogeneous state. A product with at least two dipoles can consequently be written as the covariance in (10). On expanding the dipoles, \(B\) is a two-vertex monomial from the chosen star, and \(C\) is the union of two vertices from each other selected star. These sets are disjoint and even.

Every cross factor \(G_{bc}\) is \(O(a^p)\). After removing \(b,c\), exactly one vertex of \(B\) remains. Every pairing of the remaining even set pairs that vertex with a vertex of \(C\), giving a second \(O(a^p)\) factor. The other two-point factors are at most one.

The union forming \(C\) has a diameter that grows in lattice units, but this does not invalidate the argument. Only its fixed cardinality and its macroscopic separation from \(B\) are used. There are finitely many expansion and pairing terms for fixed \(n\). Taking their absolute values proves (12), without assigning a sign to any product of dipoles. Summing the finite subset expansion gives \(\mathcal Z_A=1+O(a^{2p})\), uniformly in the allowed defect parameters and on separated compact sets.

The normalizer error is therefore \(o(a)\) when \(p>1/2\). This is the correct threshold for this part of the argument. It is weaker than the exponent assumptions in the retained scaling application.

## First-difference dependency and continuum response

The required inherited result was read in [current-source-transport.md](../../critical-3d-ising-conformal-limit/work/current-source-transport.md), equations (21a)–(21f), including its proof. It gives uniform forward, backward, and centered first-difference convergence on compact sets without coordinate projection ties. The proof uses a positive matrix-valued spectral measure for a strict coordinate cut, uniformly bounded holomorphic interpolants, and identification of their derivatives by Cauchy's formula. Its exact two-cut decomposition then isolates a single-label derivative. This is additional control supplied by the native spectral argument; smoothness of a limiting function and uniform convergence of values alone would not establish it.

The main note invokes that result precisely on a slightly enlarged coordinate-generic compact neighborhood. Thus

\[
\nabla_i^{\mathrm{lat}}S_{n,a}
=2a\left(\partial_{i\mu_i}S_n+\varepsilon_{i,a}\right),
\qquad\|\varepsilon_{i,a}\|_\infty\to0,
\]

uniformly on the neighborhood. For a second distinct label \(j\), the difference of the two errors has magnitude at most \(2\|\varepsilon_{i,a}\|_\infty\), and the difference of the limiting derivatives tends uniformly to zero by continuity. Hence two unnormalized differences produce \(o(a)\). Further unnormalized differences multiply a supremum bound by at most two, so (16) follows for every fixed subset of size at least two. No second-derivative convergence or rate for the first derivative has been used.

Expanding the exact product in (7), the single-difference terms divided by \(a\) converge to

\[
\sum_i2s_i\partial_{i\mu_i}S_n
=\sum_i\tanh(2\delta_i)\partial_{i\mu_i}S_n.
\]

The multiple-difference terms vanish after division by \(a\), and the normalizer contributes \(O(a^{2p-1})\), because the undeformed separated moment densities are locally bounded. This proves (15) with the stated coordinate-generic scope. The bounded coefficients and the uniform normalizer estimate also justify uniformity over all \(\delta_i\in[-\beta_c,\beta_c]\).

With only one nonzero defect parameter, reflection symmetry makes the normalizer exactly one. Its response therefore does not require the covariance upper bound for this normalization step. It still requires the actual first-difference input. No pointwise derivative conclusion at a coordinate tie is asserted.

## Weak response

The final corollary (16a) is valid across coordinate projection ties, with the stated fixed defect parameters. A compact subset of configuration space has positive pair separation, so a slightly enlarged neighborhood contains every source tuple shifted by the finitely many lattice differences for sufficiently small mesh. The star construction and its uniform normalization estimate therefore hold throughout the required sums.

The numerator in (7) is locally bounded by a fixed finite sum of shifted \(S_{n,a}\) values. Removing its normalizer from the weak divided response thus has uniformly bounded magnitude \(O(a^{2p-1})\) after division by \(a\), and its weighted lattice integral tends to zero when \(p>1/2\).

For the numerator differences, exact lattice summation by parts gives

\[
a^{3n}\sum_z F(z)\nabla_i^{\mathrm{lat}}S_{n,a}(z)
=-a^{3n}\sum_z S_{n,a}(z)\nabla_i^{\mathrm{lat}}F(z).
\]

With \(k\) distinct differences, transfer contributes the sign \((-1)^k\) and a test difference of order \(O(a^k)\). Local boundedness of \(S_{n,a}\), compact support, and the factor \(a^{3n}\) make every \(k\ge2\) term vanish after division by \(a\). For one difference, \(a^{-1}\nabla_i^{\mathrm{lat}}F\to2\partial_{i\mu_i}F\) uniformly. Local value convergence and Riemann summation identify the limit as \(2s_i\langle\partial_{i\mu_i}S_n,F\rangle\), with the correct distributional sign. This proves (16a).

This weak argument needs no first-difference convergence of \(S_{n,a}\). It does not upgrade the pointwise statement to projection ties, nor remove the retained value-convergence and normalization hypotheses.

## Spatial flux

The discrete identity in (17) is valid in the homogeneous state. Writing \(D_{x,\mu}=E_{x,\mu}-E_{x-e_\mu,\mu}\) and shifting the second finite sum gives

\[
\sum_{x,\mu}b_{x,\mu}D_{x,\mu}
=-\sum_{x,\mu}(b_{x+e_\mu,\mu}-b_{x,\mu})E_{x,\mu}.
\]

For each direction, the mean bond energy is independent of \(x\), and the coefficient difference sums to zero. This justifies the centered version in the main note. That centering uses translation invariance; it is not a claim that an arbitrary finite free box has constant bond expectations.

Overlapping triangles add their coupling changes. The original bond \(\{x,x+e_\mu\}\) receives \(+\varepsilon b_{x,\mu}\) from one center and \(-\varepsilon b_{x+e_\mu,\mu}\) from the next. Each length-two chord has its unique midpoint and direction. These observations give exactly (18).

Finitely supported coefficients are bounded, so sufficiently small positive and negative \(\varepsilon\) keep every combined original-edge coupling nonnegative. The chord couplings are nonnegative for both signs, and their derivatives at zero vanish. The main note correctly uses this small-amplitude condition; the single-star condition \(|\delta|\le\beta_c\) alone would not control arbitrary overlapping changes.

Differentiating the normalized finite local reweighting at \(\varepsilon=0\) gives a covariance with the score \(\sum bD\). Discrete summation by parts gives (19). This differentiation is at fixed mesh and fixed finite support. It does not assert a controlled finite-amplitude limit for a number of triangles growing as \(a^{-3}\).

For \(v_q(z)=2(q\cdot z)z-|z|^2q\), direct subtraction yields

\[
v_{q,\mu}(z+ae_\mu)-v_{q,\mu}(z)
=2a\,q\cdot z+a^2q_\mu
=2a\,q\cdot\left(z+\tfrac a2e_\mu\right).
\]

This is (20), including its midpoint and factor two. The corresponding directional difference is zero for translations and infinitesimal rotations, because a skew matrix has zero diagonal, and equals \(a\) for the unit dilation. The compact cutoff contributes additional terms, all retained in the exact flux formula.

## Remote response dependency and Ward scope

The remote-bond input was read in [source-bond-defect.md](../../critical-3d-ising-conformal-limit/work/source-bond-defect.md), equations (19)–(20) and their anchored pairing argument. For a bond macroscopically separated from the source set, it gives

\[
\operatorname{Cov}(\sigma_A,\sigma_u\sigma_v)
\le\sum_{i\ne j}G_{ux_i}G_{vx_j}
g_{A\setminus\{x_i,x_j\}}
=O(a^{(n+2)\Delta}).
\]

Multiplication by the same moment normalization \(c^na^{-n\Delta}\) makes the individual response \(O(a^{2\Delta})=O(a^p)\). A smooth flux coefficient is \(O(a)\), and a fixed physical volume contains \(O(a^{-3})\) bonds. Thus absolute summation gives only \(O(a^{p-2})\), as stated. In the relevant exponent range this bound fails to tend to zero. It does not prove divergence or nonvanishing of the actual signed sum.

The source-centered terms of (19) are exact neighboring-source differences, because \(\langle D_{x,\mu}\rangle=0\) and the inserted source at \(x\) cancels its own spin. All other centers remain present. The fixed-number-of-stars normalization estimate does not bound their macroscopic sum, and the inherited remote estimate does not supply the needed cancellation.

The final primary operator is \(L_v=\mathcal V_v+(\Delta/3)\sum_i\operatorname{div}v(z_i)\). The local defect response gives its displacement part, without a new zeroth-order source amplitude. Linearity allows finite combinations of these responses; it does not make the deformed measures equal to the original law, remove the primary term, or establish an identity forcing either contribution to vanish. The insertion-dependent defect locations also do not define one transformation of the full limiting field law.

The new finite coupling representation and its conditional first-order limit therefore have the exact scope claimed. No stress tensor, special-conformal Ward cancellation, existence theorem for the scaling limit, or solution of the original research objective follows.

## Verification boundary

The review uses the displayed finite algebra and the three inherited dependencies at the explicit equation ranges above. All three inherited source files were also checked against the pinned predecessor commit `5318328d10ccb2f469af4134f4d691abe71783bb`; their contents are unchanged. This provenance check does not replace the mathematical reading described above.

No new external theorem was imported to justify the compensation. The main note's rational three-spin checks are ancillary to the general proof and are not being used to certify a continuum limit. The pointwise continuum response retains the inherited full-limit and derivative hypotheses; the weak response retains separated value convergence and the stated normalization control without requiring the derivative theorem.
