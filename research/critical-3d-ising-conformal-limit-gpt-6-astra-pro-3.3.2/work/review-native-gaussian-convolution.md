# Independent review of the native Gaussian-convolution obstruction

Reviewer: amplitude_batch16. Research date: 2026-10-06 UTC.

Reviewed complete manuscript: /workspace/scratch/721cd34a7607/batch16-radial-native-gaussian-convolution-obstruction.md, all sections and GC1--GC28. Frozen reviewed bytes: 16,577. SHA256: 18070d4d6c0290b6a2ef1be00881f7d7a00f98022212af9278437bf97fd523a6. Mathematical checkpoint supplied by root: ddff5bbf64b1068af6b1abfe727342a64bf02927; retained own-source versions originate in publication bfe620bfd789c0d0b9aac7b5f316db4e8df96658.

The root's independent GC review was not read before this reconstruction. Neither the radial manuscript nor any repository file was edited by this reviewer. The new proof passes within its stated scope; no mathematical correction is requested.

## 1. Decision and exact scope

The construction stays in the prescribed critical, homogeneous, nearest-neighbor, zero-field free Ising state on \(\mathbb Z^3\). Only the deterministic source coefficients change. It proves the existence of nonnegative finitely supported sources \(g_D\) for which

\[
\frac{B(g_D)}{B(P_{2D}*g_D)}\longrightarrow0.
\tag{GA1}
\]

In particular, normalized fourth deficit can increase under genuine lattice Gaussian convolution. The relative increase is unbounded. The same input/output ordering holds for the Gaussian log-MGF deficit at every fixed nonzero real tilt, uniformly on any prescribed bounded tilt interval away from its zero value in the sense of GC25.

This disproves the universal inequality \(B(P_R*f)\le B(f)\) over all nonnegative summable sources in the exact model. The centers, their number and the source shape vary with \(D\). It gives no counterexample along the single origin-centered Gaussian, no counterexample along a single fixed rescaled Schwartz profile, and no negative result about all possible spatial monotonicity arguments. These distinctions are explicit in the submitted proof and must survive any summary.

## 2. Independently read dependencies and the lower-bound passage

The complete own manuscripts read directly for this review are:

* native-path-capacity-anchor.md, including the finite native/augmented comparison, the augmented one- and two-visit argument, finite capacity, source-distance bound, strict fourth-defect consequences and final geometry discussion;
* weighted-radial-moment-growth.md, including all-real-scale strictness and composition with the capacity estimate;
* review-native-path-capacity.md and review-weighted-radial-moment-growth.md, in full;
* review-native-collision-and-occupation.md, in full, keeping its finite comparison separate from its inherited full-record dependency;
* lee-yang-coordinates.md, in full;
* pair-palm-signed-flow.md and even-taylor-surplus-radial-flow.md, in full.

The fifteenth-batch scope document was read only at its BS12--BS14 unlocalized diagnostic and immediate context. The source ledger records exact file fingerprints and these read boundaries.

The native fourth-defect input is

\[
D^{3/4}\log(2+D)\,B_D\longrightarrow\infty.
\tag{GA2}
\]

Its use is legitimate for the fixed Gaussian probe \(w_D(x)=e^{-|x|^2/(2D^2)}\), at every large real scale. The reviewed source-distance theorem first applies the native/independently augmented comparison on a finite free graph. Conditional on the original native odd component, an independent full-domain augmented component supplies the second-moment capacity bound. A path joining the two native marks supplies shell vertices with covariance energy at most \(C(d+1)\log(2+d)\). With source scale fixed, the required lower source potential is obtained at finitely many deterministic possible vertices by free-volume exhaustion. Only spin moments and finite deterministic sums then pass to the infinite state.

Consequently, GA2 does **not** use a quantitative double-current reflection screen, an infinite-component record limit, or a bound uniform jointly in source scale and outer volume. The finite native/augmented comparison is the adopted peer theorem, reconstructed in the read collision audit; it is not replaced by a comparison of two augmented components.

The subsequent radial-growth proof preserves the unsquared Duminil-Copin--Panis denominator and the one-constant all-ratio sliding estimate. Its fixed-earlier-scale argument proves divergence of the normalized third moment, not merely an unbounded subsequence. Grouping axial indices in blocks of three then gives GA2. No positive limiting Binder value enters.

Fresh primary checks in this review included:

* ADC arXiv:1912.07973v4, complete Proposition A.3 proof (A.10)--(A.16): finite same-domain augmented visits only;
* ADC v4, complete printed Theorem 5.6 proof (5.24)--(5.35), including its \(d>2\), all-ratio and critical-continuity hypotheses;
* DCP arXiv:2404.05700v2, sharp-length definition, \(L(\beta_c)=\infty\), and complete Theorem 1.3 derivation (1.14)--(1.19);
* ADC v4, switching and Ursell statements in §§3.1--3.2, including footnote 3's fixed-finite-source qualitative absence of infinite positive paths at \(\beta\le\beta_c\).

These are limited primary read scopes, not fresh complete reconstructions of every deep input. In particular, the actual all-ratio theorem is retained as stated and audited in the existing unit. The printed final intermediate prefactor in ADC (5.35) is inconsistent with the Gaussian Fourier normalization in (5.30); it is not used verbatim here. Restoring the \(L^d/\ell^d\) Fourier normalization to the change of variables yields the \((L/\ell)^2\) scale ratio in the theorem. Likewise, the individual off-axis positive-measure shorthand in DCP's footnote to (1.17) is not adopted: the retained Hardy/source audit supplies the positive quadratic transverse test \(q(j)+G((j,x_\perp))\) and its complete corrected derivative argument. Neither printed shorthand is needed for the new source-cloud calculation.

## 3. Gaussian and covariance comparisons

The lattice sums \(W_R\asymp R^3\), uniformly over a real shift of the center, follow from lower cube retention and Gaussian shells. Completing the square gives exactly

\[
(w_R*w_R)(x)
=e^{-|x|^2/(4R^2)}
\left(\sum_y e^{-|y-x/2|^2/R^2}\right).
\tag{GA3}
\]

Both factors are nonnegative.

Hence \(w_{\sqrt2R}\le CR^{-3}(w_R*w_R)\). The covariance form is a positive semidefinite quadratic form, so its square root is a seminorm. Applying its triangle inequality to finite translation sums and then taking their \(\ell^1\) limit gives

\[
\|w_R*w_R\|_G
\le W_R\|w_R\|_G.
\tag{GA4}
\]

Together with nonnegative covariance entries, this proves \(V_{2R}\le CV_R\) by two applications at ratio \(\sqrt2\). No regular variation is hidden in this step. The native pointwise infrared upper bound and GA3 then give \(V_R\le CR^5\).

## 4. The collision accounting is exact

Write \(g=\sum_{i=1}^n\delta_{X_i}\), with independent uniform \(X_i\) in \(\Lambda_D\). The auxiliary sampling proves existence of deterministic source coefficients; it does not randomize the Ising state.

Partition the four ordered *sample indices* by their equality pattern. The numbers of terms, and the corresponding repeated-spin fourth kernels, are:

| Index pattern | Number of terms | Kernel |
| --- | ---: | --- |
| \(4\) | \(n\) | \(2\) |
| \(3+1\) | \(4n_{[2]}\) | \(2G(x-y)\) |
| \(2+2\) | \(3n_{[2]}\) | \(2G(x-y)^2\) |
| \(2+1+1\) | \(6n_{[3]}\) | \(2G(x-y)G(x-z)\) |
| \(1+1+1+1\) | \(n_{[4]}\) | averaged \(Q(p_D)\) |

The spin formulas follow from \(\sigma_x^2=1\) and the zero-field cumulant expansion. They remain true when distinct sample indices land at the same physical site. Thus GC11 includes every physical-site collision without conditioning on distinct positions.

Positivity of \(G\), with its diagonal equal to one, gives \(V(g)\ge n\). The two shell sums give \(c_1\le C/D\), \(c_2\le C/D^2\); pointwise \(G*p_D\le C/D\) gives \(c_3\le C/D^2\). The source comparison \(p_D\le CD^{-3}w_D\), fourth-kernel positivity and \(V_D\le CD^5\) give

\[
Q(p_D)\le CD^{-12}B_DV_D^2\le C B_D/D^2.
\tag{GA5}
\]

Dividing the exact positive numerator bound by \(n^2\), rather than by an approximate typical variance, proves GC14. A minimizing source list exists on the finite sample space. Choosing its lexicographically first minimizer is a precise deterministic existence construction, without claiming numerical access to the critical moments.

## 5. Both output normalization factors are retained

For every possible source list, the Gaussian inequality
\(|x-y|^2\le2|x|^2+2|y|^2\), with \(|y|^2\le3D^2\), gives

\[
h(x)=(P_{2D}*g)(x)\ge cnD^{-3}w_D(x).
\tag{GA6}
\]

Fourth-kernel positivity therefore lower-bounds \(Q(h)\) by
\(cn^4D^{-12}Q(w_D)\). On the other hand, stationarity and the covariance seminorm triangle inequality give

\[
\sqrt{V(h)}
\le nW_{2D}^{-1}\sqrt{V_{2D}}
\le CnD^{-3}\sqrt{V_D}.
\tag{GA7}
\]

Squaring GA7 **twice** for the Binder denominator proves \(B(h)\ge c_*B_D\). This is uniform over every source list, including multiplicities, and uses no spin independence. No raw monotonicity is divided by the wrong source's variance.

For \(n=\lfloor D^{7/8}\rfloor\), the four normalized input terms have powers

\[
\frac1{nB_D}=O(D^{-1/8}\log D),\quad
\frac1{DB_D}=O(D^{-1/4}\log D),\quad
\frac n{D^2B_D}=O(D^{-3/8}\log D),\quad
\frac{n^2}{D^2}=O(D^{-1/4}),
\tag{GA8}
\]

once the diverging quantity in GA2 exceeds one. Every term vanishes. This proves GA1 and strict increase at every sufficiently large integer \(D\).

The optional weaker hypothesis \(DB_D\to\infty\) also suffices with \(n\asymp\sqrt{D/B_D}\). Then \(nB_D\to\infty\), \(n/D\to0\); the remaining mixed term equals a constant multiple of \((DB_D)^{-3/2}\) and also vanishes. The stronger retained rate provides the explicit power \(7/8\).

## 6. Real tilt and the mixture path

The scalar Lee--Yang product gives

\[
\frac{z^2}{2}-\log M_f(z)
=\sum_j\left[\frac{p_jz^2}{2}
-\log\left(1+\frac{p_jz^2}{2}\right)\right].
\tag{GA9}
\]

The elementary bounds on \(s-\log(1+s)\), together with \(0\le p_j\le1\) and \(B(f)=3\sum_jp_j^2\), yield GC24 with exactly the factor \(24\). Gaussian canonical mass cancels. GC25 follows uniformly for \(0<|z|\le Z\) by the Binder ratio, with no expansion as \(z\to0\).

The sources here are nonnegative and summable. Their spin sums are bounded at every fixed \(D\), including the Gaussian-convolved source. The finite-source product extends by \(\ell^1\) approximation and the compact product bound; the existing Lee--Yang note establishes precisely this passage. The claim \(B(g_D)\to0\) also uses only the elementary universal upper bound \(B_D\le2\), from \(\mathbb EY^4\ge(\mathbb EY^2)^2=1\). It does not show that the output laws have a non-Gaussian limit.

For fixed \(D\), convolution with \(P_\epsilon\) tends to the identity in \(\ell^1\). The resulting spin sums converge in \(L^\infty\), so both variances and fourth moments are continuous. Choosing a separate sufficiently small \(\epsilon_D\) preserves the strict input/output gap. There is no limit interchange.

The common-width mixture \(w_r^{(D)}\) has fixed centers only for that particular \(D\). Its log-width derivative is \(q_r^{(D)}w_r^{(D)}\), and normalizing by its actual variance gives
\(\partial_{\log r}f_r=(q_r-k_r)f_r\). Direct differentiation of the variance gives

\[
\sum_{u,v} a_r(u)f_r(u)f_r(v)G(u-v)=0.
\tag{GA10}
\]

Thus the centering used in GC28 is exact for the mixture, not borrowed from radial symmetry of one Gaussian.

## 7. The original Palm probability and the sign in GC28

At fixed nonnegative normalized \(f\), the comparison probability draws an ordered pair with mass \(f(u)f(v)G(u-v)\), an independent complete even Taylor spectator list with its actual \(M_f(z)\) denominator, and the two indicated original currents. It has total mass one. There is no additional vacuum and no replacement total.

For a fixed root \(u\) and an odd remaining list, switching each possible partner and summing preserves every occurrence:

\[
\sum_i G(u,p_i)g_{A_{\setminus i}}\,\gamma_{u,i}(dT)
=g_{\{u\}\triangle A}\,K_u(T)\,\nu_u(dT).
\tag{GA11}
\]

If a partner is physically at \(u\), its pair source cancels but its self-connection remains true; the identity still holds. In every finite configuration, the number \(K_u\) of other occurrences in the root component is odd and at least one, whether or not \(u\) survives in the parity source set.

Multiplying GA11 by \(1-K_u^{-1}\) and summing the complete factorial series reproduces the actual surplus. At a fixed root the resulting identity is

\[
z^2f(u)(Gf)(u)-zf(u)m_u(z)
=z^2\Pi_{f,z}\!\left[(1-K_u^{-1})\mathbf1_{\{U=u\}}\right].
\tag{GA12}
\]

For a variance-normalized source path, multiply by \(a_r(u)\) and sum. GA10 removes the first term; differentiation of the real log-MGF gives the second. Therefore

\[
\partial_{\log r}\log M_{f_r}(z)
=-z^2\operatorname{Cov}_{\Pi_{f_r,z}}(a_r(U),1-K_U^{-1}),
\tag{GA13}
\]

with the negative sign in the submitted proof.

Fixed finite-source qualitative current passage is enough here; the bound \(0\le1-K^{-1}\le1\) and complete even Taylor majorants permit subsequent source-cutoff removal. A fixed Gaussian mixture has summable quadratic-score majorants on every compact positive \(r\)-interval, so the score need not be bounded uniformly in \(x\). These steps do not require a growing-source cardinality theorem or any quantitative arm bound for two currents.

GC25 and continuity at \(r=0\) give two positive radii with a strict decrease of the log-MGF. Smoothness forces its derivative to be negative at some intermediate radius, so GA13 forces a positive native covariance there. The location of that radius need not grow with \(D\). This is an exact-model sign witness on varying mixture paths, and remains separate from the unresolved covariance for the single origin-centered Gaussian.

## 8. Research consequence and evidence boundary

The new obstruction is consequential: positivity of the raw fourth kernel, translation invariance and actual Gaussian convolution do not give normalized monotonicity uniformly over positive source shapes, even in the prescribed microscopic model. The exact diagonal variance budget of a sparse source and the output variance normalization explain the failure.

The original fixed-power scalar amplitude, single-Gaussian signed primitive, full mixed-source law, positive non-Gaussian limiting witness and conformal covariance remain open. This review neither weakens that target nor infers a global impossibility from one disproved route.

No mathematical executable, source sampling, Ising simulation, current-count cutoff or numerical estimate was used. Metadata hashing only identifies the exact reviewed texts. The analytical reconstruction above is independent of the root's parallel review.
