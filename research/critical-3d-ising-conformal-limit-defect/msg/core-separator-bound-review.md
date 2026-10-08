# Review of the stopping-core separator bound

Review date: 2026-10-08. Complete actual-file audit of [core-separator-bound.md](core-separator-bound.md), equations (SB1)–(SB16a), covering the deterministic separator, point and weighted-occupation estimates, cube-cover optimization, constants, diameter consequence, fractional moment, projection calibration, and critical limiting scope.

**Verdict: passed.** The new mathematical argument is correct. The requested finite-volume convention was saved immediately after (SB3) and reread: covariances and finite-current connection probabilities are extended by zero when either marked vertex lies outside the current graph. This makes the ambient-cover formulations literal even when a chosen cube extends beyond a finite box. No change to the estimates was needed, and no correction remains outstanding.

The accepted stopping-core construction, exact conditional support kernel, localized restoration, diagonal screen, and internal-record limiting theorem are treated as inputs. Their proofs were not rerun in this audit. The reviewer suggested the separator route during development; the present audit checks the complete saved argument and its additional consequences.

## Separator and point estimate

Fixing the complete record makes \(A,F,U,H\) deterministic. The accepted statement (SB2) applies to every target outside \(U\). For \(D\supseteq U\) and \(z\notin D\), every nearest-neighbor path from \(U\) to \(z\) has a last vertex in \(D\) before its first exit; that vertex belongs to the ambient inner boundary \(\Gamma\). Therefore a restored vacuum connection from \(U\) to \(z\) entails a connection from some \(b\in\Gamma\) to \(z\).

The union bound and exact vacuum switching give the sum \(\sum_{b\in\Gamma}G_G(b,z)^2\). Every boundary vertex actually used by a finite-volume path lies in \(G\); zero extension accounts for the other ambient boundary vertices. GKS and the critical infrared bound then prove (SB5)–(SB6). No independence of boundary events is used, and the point estimate requires no reflection argument on the edge-deleted graph.

For a nonempty \(T\subseteq\mathbb Z^3\setminus D\), its distance \(d_b\) from each boundary vertex is a positive integer. A connection from \(b\) to any point of \(T\) exits the open cube of radius \(d_b\) about \(b\). Applying the accepted diagonal screen in a box containing that cube and its external boundary gives the contribution \(12K_* /(1+2d_b)\). Summing proves (SB7).

This remains valid when \(T\) is infinite: the finite event uses \(T\cap G\), and the distance to the larger ambient set is no greater than the distance to that intersection. If the intersection is empty, its hitting probability is zero. The screen's finite-box containment condition is essential and is retained in the manuscript.

## Weighted exterior occupation

For a nonnegative weight with finite support, linearity of conditional expectation permits summation of (SB5). This gives exactly (SB8), and summing the pointwise minimum in (SB6) can only improve the stated alternative. The weight is fixed by the record, so this operation introduces no selection depending on the unrevealed vacuum configuration.

Nonnegative infinite-support weights follow by monotone convergence after the critical passage. An infinite right side is permitted. In particular, the note does not infer a finite total expected cloud size from an infrared envelope whose unweighted lattice sum can diverge.

## Cube cover and constants

The admissible family in (SB9) is finite after duplicate balls are removed: the center belongs to finite \(A\), and the integer radius ranges from zero to \(\lfloor L/4\rfloor\). Radius-zero balls provide an admissible cover. Thus the minimum defining \(\mathcal H_{2,L}(A)\) exists and is measurable as a function of the record.

Enlarging every cover ball by one step covers \(U\subseteq\mathcal N_1(A)\). If a vertex is in the inner boundary of the union, then it is in the boundary of every covering enlarged ball that contains it: an interior vertex of any such ball would have all its lattice neighbors in the union. Hence

\[
\partial_{\rm in}\Bigl(\bigcup_jD_j\Bigr)
\subseteq\bigcup_j\Gamma_j.
\]

Overlaps therefore cause only an upper bound when individual boundary sizes are summed; they do not invalidate the separator.

For a lattice cube of integer radius \(s=r_j+1\ge1\), the boundary cardinality is

\[
(2s+1)^3-(2s-1)^3=24s^2+2\le26s^2.
\]

This verifies (SB10), including radius-zero cover balls before enlargement. If \(z\) has distance at least \(L\) from \(A\) and \(b\in\Gamma_j\), the center \(a_j\in A\) gives

\[
\|z-b\|_\infty\ge\|z-a_j\|_\infty-\|b-a_j\|_\infty
\ge L-r_j-1\ge L/2.
\]

The last inequality follows from \(r_j\le\lfloor L/4\rfloor\) and \(L\ge4\); it is valid at the endpoint \(L=4,r_j=1\). It also shows that the target set is outside every enlarged ball.

For the point bound, every boundary contribution is at most \(4K_*^2/L^2\). Multiplying by \(26(r_j+1)^2\) gives the coefficient \(104K_*^2\). For the radius bound, each diagonal-screen contribution is at most \(12K_*/L\); multiplication gives \(312K_*\). Thus both constants in (SB12) are correct.

Every admissible cover bounds the same conditional event under the same original source law. Taking the minimum over covers changes only the deterministic upper bound. The optimizing cover is fixed after the record is given; it is not selected from the residual vacuum flow. These observations justify the optimization without altering a source profile or a probability normalization.

The point estimate holds for every target at distance at least \(L\), with the same covering cost, so its supremum has the stated bound. Summation against a nonnegative weight supported on that target region proves (SB13), with the mass factor \(\sum_zq(z)\). The more detailed boundary-kernel estimate remains available when discarding the individual distances would be wasteful.

## Diameter bound and moment

The first inequality of (SB14) uses the \(|A|\) radius-zero balls, each with cost one. A ball centered at any member of \(A\) with radius \(d_A=\operatorname{diam}_\infty A\) contains all of \(A\). It is admissible whenever \(L\ge4d_A\), giving cost \((d_A+1)^2\). These observations prove (SB14).

Let \(M(A)=\min\{|A|,(d_A+1)^2\}\). If this minimum is \(|A|\), the accepted cardinality tail has coefficient \(84K_*\), which is bounded by the new convenient constant \(312K_*\). If the minimum is \((d_A+1)^2\), the one-ball cover gives the required estimate for \(L\ge\max\{4,4d_A\}\). Below that range, \(312K_*(d_A+1)^2/L\ge1\), so the probability bound is trivial and valid. This establishes (SB15) for every integer \(L\ge2\), including the small-radius case.

With \(B=312K_*M(A)\ge1\), the integer tail implies

\[
\mathbb P(\mathcal D>s\mid\alpha)\le\min\{1,B/s\},\qquad s>0.
\]

For \(s<1\), the upper bound is simply one; otherwise use the integer threshold \(\lfloor s\rfloor+1\). Integrating the tail below and above \(B\) gives

\[
\mathbb E[\mathcal D^p\mid\alpha]
\le B^p+\frac{p}{1-p}B^p
=\frac{(312K_*)^p}{1-p}M(A)^p,
\qquad0<p<1.
\]

This verifies (SB16) and its coefficient.

## Projection calibration

For \(A=B_\infty(0,r)\) and \(L\ge\max\{4,4r\}\), the ball centered at zero with radius \(r\) is admissible and costs \((r+1)^2\). Project any admissible cover onto a coordinate plane. Its projected union covers the \((2r+1)^2\) projected sites of \(A\). The projection of its \(j\)-th cube has at most

\[
(2r_j+1)^2\le4(r_j+1)^2
\]

sites. Counting the projected union by the sum of those cardinalities gives the lower bound \((2r+1)^2/4\) in (SB16a). Overlapping projections do not affect that inequality.

Thus the covering coefficient has area order for a solid cube, whereas its vertex cardinality has volume order. This proves a genuine improvement of the bound for that deterministic shape. It makes no assertion that the shape is typical for the charge-stopping core. The thin-path discussion is also accurate: when \(|A|\) is comparable to its diameter, the minimum can retain the original cardinality term.

## Critical limiting scope

At each fixed original source scale and each positive-probability stopping record, the separator, cover, target cutoff, and every finite-support occupation weight are deterministic. The accepted joint record convergence passes the corresponding bounded events or observables to the actual critical law. For each such fixed choice, all required screening cubes are contained in sufficiently large outer boxes.

The pointwise covariance bounds use the prescribed critical kernel. Countably many target vertices and integer cutoffs may be imposed on a common full-probability collection of record atoms; no interchange of an uncontrolled supremum with a probability limit is necessary. General nonnegative occupation weights are then obtained by monotone convergence, as stated.

All new claims consequently apply to the actual conditional critical law. No global exterior-current construction, arbitrary current-event monotonicity, current FKG inequality, exponent assumption, or positive limiting fourth amplitude is used. The manuscript correctly leaves the direct response-cost extension outside its scope.

The result is a geometric separator and covering estimate, not an identification with electrical capacity. It improves the shape dependence of the vacuum extension while leaving the core's own size and diameter uncontrolled. It does not establish a universal linear-in-diameter coefficient or source-scale tightness.

Only this review file was edited. No source, canonical, navigation, or peer research file was changed, and no numerical experiment or commit was made.
