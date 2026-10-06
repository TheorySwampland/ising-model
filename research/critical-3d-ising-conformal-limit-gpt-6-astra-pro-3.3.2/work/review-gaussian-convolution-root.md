# Independent reconstruction of the native Gaussian-convolution obstruction

Research date: 2026-10-06 UTC. Reviewer: root, independent unit 3.3.2. Mathematical source checkpoint: `ddff5bbf64b1068af6b1abfe727342a64bf02927`. The reviewed author manuscript is `batch16-radial-native-gaussian-convolution-obstruction.md`, read completely through GC28 and all prose, 16,577 bytes, SHA256 `18070d4d6c0290b6a2ef1be00881f7d7a00f98022212af9278437bf97fd523a6`. This review records analytical reconstruction, not a computational certificate. The original critical conformal-limit problem remains open.

## 1. Verdict and exact model

The claimed source-uniform monotonicity obstruction is valid. Every spin expectation remains in the homogeneous nearest-neighbor zero-field critical free Ising state on the original cubic lattice. The proof varies nonnegative deterministic source weights only. It constructs sources whose normalized fourth deficit is increased, by an unbounded relative factor, by convolution with an actual normalized discrete Gaussian kernel.

The source family depends on the outer scale through its number and positions of peaks. The conclusion does not decide the sign of the single origin-centered Gaussian dilation flow, and it does not disprove an eventual monotonicity assertion for one fixed rescaled Schwartz profile. The output deficit need not have a positive limit. These limitations are necessary parts of the accepted statement.

## 2. Collision identity with all physical repetitions retained

Write \(K_4=-\kappa_4\), \(Q(f)=\sum K_4\prod f\), and \(B(f)=Q(f)/V(f)^2\). The finite switching/Lebowitz sign gives \(K_4\ge0\), including coincident labels. For \(g=\sum_{i=1}^n\delta_{X_i}\), where the sample indices are independent and uniform on \(\Lambda_D\), nonnegative correlations and the diagonal terms imply \(V(g)\ge n\). No physical distinctness event is imposed.

The five partitions of the four sample indices give the following exact contributions:

| Sample-index multiplicity | Ordered-index count | Spin fourth-deficit kernel | Contribution after source sampling |
|---|---:|---|---:|
| Four equal | \(n\) | \(2\) | \(2n\) |
| Three and one | \(4n_{[2]}\) | \(2G(x-y)\) | \(8n_{[2]}c_1\) |
| Two and two | \(3n_{[2]}\) | \(2G(x-y)^2\) | \(6n_{[2]}c_2\) |
| Two, one and one | \(6n_{[3]}\) | \(2G(x-y)G(x-z)\) | \(12n_{[3]}c_3\) |
| Four different | \(n_{[4]}\) | \(K_4(x,y,z,w)\) | \(n_{[4]}Q(p_D)\) |

For example, at the two-one-one pattern, the terms \(\langle\sigma_x^2\sigma_y\sigma_z\rangle\) and \(G(x,x)G(y,z)\) cancel, leaving the two equal cross pairings. At the three-one pattern, the four-point moment is \(G(x-y)\) while the three pairings sum to \(3G(x-y)\). These calculations remain true when independently chosen sites coincide. In particular, the last row does not exclude physical collisions. This verifies GC11 without a diagonal error or an omitted normalization.

The infrared bound gives, uniformly for \(x\in\Lambda_D\),

\[
\sum_y p_D(y)G(x-y)\le C D^{-1},\qquad
\sum_y p_D(y)G(x-y)^2\le C D^{-2}.
\tag{GR1}
\]

The shell sums include \(y=x\). Therefore \(c_1\le C/D\) and \(c_2,c_3\le C/D^2\). On the source cube, \(p_D\le C D^{-3}w_D\). The raw nonnegative fourth form, followed by \(V_D\le CD^5\), gives

\[
Q(p_D)\le CD^{-12}Q(w_D)\le C B_D D^{-2}.
\tag{GR2}
\]

Dividing the exact collision sum by the deterministic lower bound \(n^2\) for the variance squared yields

\[
E_X B(g)\le C\left(n^{-1}+D^{-1}+nD^{-2}+n^2D^{-2}B_D\right).
\tag{GR3}
\]

The finite sample space contains a minimizer of the actual \(B(g)\). Choosing its first lexicographic representative is a deterministic existence definition, not an assertion that its critical correlation functions have been numerically evaluated.

## 3. The actual output variance is essential

The comparison uses the normalized kernel \(P_R=w_R/W_R\), not a formal continuum heat kernel. For \(y\in\Lambda_D\), elementary Gaussian completion gives

\[
P_{2D}(x-y)\ge cD^{-3}w_D(x).
\tag{GR4}
\]

The constant is uniform in the list, its repetitions and its length. Hence \(h=P_{2D}*g\) obeys \(Q(h)\ge c n^4D^{-12}Q(w_D)\).

For the upper bound on the denominator, countable Minkowski in the actual covariance norm and lattice stationarity give

\[
\sqrt{V(h)}\le nW_{2D}^{-1}\sqrt{V_{2D}}
\le CnD^{-3}\sqrt{V_D}.
\tag{GR5}
\]

The fixed-ratio comparison \(V_{2D}\le CV_D\) follows from the exact lattice identity

\[
(w_D*w_D)(x)=w_{\sqrt2D}(x)\sum_y e^{-|y-x/2|^2/D^2},
\]

the uniform shifted Gaussian sum bounds, and Minkowski, twice. It needs no exponent, slowly varying normalization or scale-limit hypothesis. Both fourth-order powers in GR5 must be retained. They cancel precisely with the numerator bound and yield

\[
B(P_{2D}*g)\ge c_*B_D.
\tag{GR6}
\]

This also explains why the proof is compatible with raw positive-cone monotonicity. Those raw numerator comparisons alone would not compare normalized deficits; here the denominator is estimated separately and explicitly.

## 4. Native lower input and the scale budget

The retained native estimate is

\[
D^{3/4}\log(2+D)B_D\longrightarrow\infty.
\tag{GR7}
\]

Root freshly read the complete own `native-path-capacity-anchor.md`, `weighted-radial-moment-growth.md`, and `review-native-collision-and-occupation.md`. The relevant chain was reconstructed: the finite native/augmented comparison supplies a lower bound on the physical fourth defect through a Green capacity; one point from each radial shell of the native odd path gives a one-dimensional energy denominator; the infrared upper bound makes that denominator logarithmic; the unsquared Duminil-Copin–Panis lower relation and the single-constant sliding comparison give the strict weighted radial growth. For the moment of order three, the resulting power is \(9/4\), and division by the source volume \(D^3\) gives GR7. Only fixed-source spin moments are passed in the capacity argument. No separately postulated infinite augmented component law is required there.

This is an accepted earlier proof chain, with its stated published infrared, critical-state and two-point inputs. Root's fresh read of the adoption review does not independently recertify every deeper theorem or the unrelated broad reflected-screen claim mentioned in that review. Neither the present author proof nor GR7 uses that broad screen to pass the capacity inequality. That distinction prevents an unrelated source issue from being silently included as a premise.

Take \(n=\lfloor D^{7/8}\rfloor\). Dividing GR3 by \(B_D\), the four terms are bounded, on the eventual tail where \(B_D\ge D^{-3/4}/\log(2+D)\), by constants times

\[
D^{-1/8}\log(2+D),\quad
D^{-1/4}\log(2+D),\quad
D^{-3/8}\log(2+D),\quad
D^{-1/4}.
\tag{GR8}
\]

Every term tends to zero. This proves the unbounded amplification after GR6. The optional weaker premise \(DB_D\to\infty\) also suffices: \(n\asymp\sqrt{D/B_D}\) has \(nB_D\to\infty\), \(n/D\to0\), and makes all four ratios tend to zero. This optional choice may depend on the actual unknown value of \(B_D\); the explicit \(7/8\) choice does not.

## 5. Lee–Yang and the common-width response

Root freshly read the entire own Lee–Yang coordinate proof; the initially truncated opening was reread separately. For the present summable source, the spin sum is bounded and the weighted Lee–Yang product has total root mass one. The compactified representation with a possible Gaussian mass is a harmless weaker form. Since \(0\le p_j\le1\), integrating \(s/(1+s)\) and summing gives exactly

\[
\frac{z^4B(f)}{24(1+z^2/2)}
\le \frac{z^2}{2}-\log M_f(z)
\le \frac{z^4B(f)}{24}.
\tag{GR9}
\]

There is no small-\(z\) truncation. GR9 proves the simultaneous strict MGF order on each fixed compact real tilt interval punctured at zero. The lower endpoint \(z=0\) itself has equality. The sparse-source deficit tends to zero, but the output deficit may do so too, so the result supplies no persistent non-Gaussian witness.

At each fixed \(D\), summable-source continuity permits an arbitrarily narrow positive Gaussian convolution to replace the sparse input. It is enough to choose the width after fixing \(D\). No interchange of the microscopic width limit and \(D\to\infty\) occurs.

Along the common-width mixture path with centers fixed at that \(D\), the exact source derivative is \(\dot f=a f\), and its pair-weight mean vanishes by differentiation of \(V(f)=1\). The root occurrence-switch identity in GC28 can be checked directly without a separate mixing premise. At root \(u\), summing over all odd Taylor spectators gives

\[
z^2 f(u)(Gf)(u)-zf(u)m_u(z)
=z^2\Pi_{f,z}\!\left[\left(1-K_u^{-1}\right)\mathbf1_{\{U=u\}}\right].
\tag{GR10}
\]

The auxiliary partner index is selected from the original occurrence list. \(K_u\) counts other occurrences in its original two-current total component, including all repeated sites. Multiplying by \(a(u)\), summing, and using the exact zero pair mean proves the covariance identity and its sign. Gaussian moment majorants justify the quadratic mixture score at fixed \(D,r,z\), after finite-source current identities. Because the MGF at width \(2D\) is smaller than its limit at width zero, some intermediate logarithmic width derivative is negative. The corresponding actual Palm covariance is positive. There is no lower bound on that intermediate width; this does not settle the original single-Gaussian large-scale covariance.

## 6. Accepted statement and reading boundary

The full new proof is accepted. Its decisive checks are the five exact collision coefficients, physical repetition handling, the matching output variance powers, the strict native lower input, and the distinction between a moving mixture shape and a fixed macroscopic probe. The result closes a proposed source-uniform monotonicity route by a counterexample in the target microscopic state. It proves none of exponent existence, a fixed amplitude, full-sequence field uniqueness, a positive limiting Binder deficit or conformal covariance.

The author and source ledger preserve the exact primary versions and actual direct reading scopes. Root reconstructed the new finite and analytical steps, and freshly read the complete own prerequisites specified above. Classical weighted Lee–Yang, the critical-state input, the spatial infrared bound and the cited two-point theorem remain published theorem inputs with their existing proof audits; they are not presented as new theorems of this batch. No numerical critical estimate, sampled configuration, source-cloud experiment, finite graph enumeration or mathematical executable was used.
