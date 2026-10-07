# Local coboundary algebra review

Date: 2026-10-08. Reviewed the complete [local-observable classification](../work/local-coboundary-obstruction.md), equations (1)–(17), including the finite-word lemma, common-buffer construction, exhaustive alternatives, exact shifted test functions, and the vanishing branch. The prior finite-energy/antichain theorem and the fixed-local-probe \(O(1/n)\) covariance comparison are accepted reviewed inputs, not recomputed here.

## Verdict

The classification is valid for the actual stationary critical straight-twist state. Every fixed local real cylinder observable, after subtraction of its mean, is either non-tight under the stated \(a^{-1}\) line smear, even after arbitrary deterministic centering, or converges to zero on each test in every finite \(L^p\). The pointwise cohomology criterion is exhaustive and admits no loophole from a larger finite memory or transverse support.

The finite-word algebra was checked independently by the reactivated covariance skeptic. A sign typo in that reviewer's initial message was explicitly corrected: for edge weight \(f-c\), the potential is the positive root-to-vertex path sum. The working note already uses the correct sign and needed no correction.

One statement clarification was requested: both non-tight alternatives require a nonzero test \(h\). The proof of the one-difference branch already states and uses this hypothesis; it should be explicit in that theorem bullet as well. The vanishing branch permits \(h=0\).

## Cycle criterion

For \(r\ge1\), the full directed de Bruijn graph on vertices \(E^r\) is strongly connected: appending the letters of any target word supplies a directed path to it. Each constant word has a self-loop. For \(r=0\), the one-vertex graph with one loop per letter is the correct limiting convention.

If \(f=c+g(\mathrm{head})-g(\mathrm{tail})\), every closed-walk sum is \(c\) times its length. Conversely suppose every such centered sum vanishes. Let

\[
g(v)=\sum_{\text{root}\to v}(f-c).
\]

Two root-to-\(v\) paths have the same sum, because appending the same return path to each gives two zero-sum closed walks. Hence \(g\) is well-defined, and extending a path by one edge proves the desired edge identity. The potential depends on \(r\) letters, reducing the memory by one. At \(r=0\), the criterion says exactly that \(f\) is constant.

Taking the root self-loop value for \(c\) is sufficient. If every closed walk had that average, the preceding construction would supply the representation; otherwise a closed walk \(C\) with a different average exists. If the criterion is formulated using simple directed cycles only, decomposition of a closed walk into directed cycles gives the same conclusion.

## Equal-length witness

Let \(P\) run from the constant-word root to the initial vertex of \(C\), and let \(Q\) return to the root. The working note compares

\[
PCQ\quad\text{with}\quad L^{|C|}PQ,
\]

where \(L\) is the root self-loop. Both walks have length \(|P|+|C|+|Q|\), and both begin and end at the same root. Their costs differ by

\[
\operatorname{weight}(C)-c|C|\ne0.
\]

A walk of length \(n\) realizes a spin word of length \(n+r\). Its initial and terminal vertices are exactly its first and last \(r\) letters. Thus these two realizations have identical left and right buffers as well as identical total length. Padding by common root loops preserves both the cost difference and the common buffers, and can make the buffers disjoint.

Conversely a pointwise difference plus a constant gives equal costs on any such pair: the constant contribution cancels by equal length, while the potential contribution depends only on the common endpoints.

If a representation existed with a larger local support, every longitudinally periodic spin configuration would still telescope. Any closed walk in the original graph has a periodic word realization; coordinates not used by the original observable can be extended periodically too. Hence its averages would satisfy the same finite-graph criterion, which already supplies a shorter potential. A larger finite transverse support therefore introduces no exception.

## Intrinsic order and exhaustiveness

The constant and potential are unique up to the expected additive freedom. If

\[
F=c+\delta G=c'+\delta G',
\]

then \(\delta(G-G')=c'-c\). Iterating the shift and using boundedness forces \(c=c'\). A local shift-invariant function is constant: translate its finite support far enough to make two copies disjoint, assign arbitrary spin patterns to the two copies, and use shift invariance to equate their values. Therefore \(G-G'\) is constant.

This also proves that whether the potential is itself a difference up to a constant does not depend on its choice. Applying the finite-word criterion twice gives exactly the working note's alternatives. If the second potential is constant, \(F\) was constant and belongs to the vanishing case. Stationarity identifies \(c_0=\mu F\); no probabilistic approximation is involved in these algebraic identities.

## Weighted block and exact difference

The common buffers ensure that replacing one word changes only fully contained observable windows, independently of the exterior spins. The selected spacing \(L+2r+2\) also ensures that no observable window meets two selected blocks and no nearest-neighbor edge joins them. The finite DLR product law therefore applies to the block contributions for all block configurations, before extracting the two special atoms.

Equation (10) retains the required weighted error:

\[
a^{1-\Delta}
\sum_j h(a(b+j))d_j
=a^{1-\Delta}\bigl[h(ab)\sum_jd_j+O(a)\bigr].
\]

Its error is uniform because the word is fixed and \(h'\) is bounded. A fixed-sign interval for \(h\) gives a uniform nonzero atom gap for small \(a\). The atom locations may depend on the conditioned exterior; the antichain estimate only needs their gap and lower masses, so this dependence is harmless.

For \(F=c_0+\delta G\), the exact test is

\[
q_a(x)=\frac{h(x-a)-h(x)}a
=-\int_0^1h'(x-at)\,dt,
\]

not simply \(-h'\). It converges to \(-h'\) in the Schwartz topology and has uniformly bounded first derivative. A nonzero Schwartz function cannot have identically zero derivative. Thus a common fixed-sign interval and value-gap bound exist, and the uniform noise theorem applies at effective exponent one. This verifies equation (5) without a moving-test CLT.

## Vanishing branch

For two differences, exact summation by parts gives the weights in (14), with sum zero. The integral representation

\[
w_{a,k}
=a\int_0^1\int_0^1h''(ak-a(s+t))\,ds\,dt
\]

gives the claimed uniform \(\ell^1\) bound and \(O(a)\) squared \(\ell^2\) bound. For example shifted-grid sampling gives

\[
a\sum_k|h''(ak-u)|
\le\|h''\|_1+a\|h'''\|_1,
\]

uniformly in \(u\), and the corresponding squared sampling estimate controls \(\ell^2\).

The fixed Walsh expansion of \(H\), together with the existing critical comparison, yields \(C_H/(1+|n|)\) after increasing \(C_H\) to include the finitely many overlapping-support separations. Splitting at \(N=\lceil1/a\rceil\) then gives exactly

\[
\operatorname{Var}\sum_kw_{a,k}H_k
\le C_H\left[
\|w_a\|_2^2\sum_{|n|\le N}(1+|n|)^{-1}
+a\|w_a\|_1^2\right]
=O_{F,h}\big(a\log(2/a)\big).
\]

Stationarity and the zero coefficient sum make the mean exactly zero. The deterministic bound \(\|H\|_\infty\|w_a\|_1\) upgrades convergence in \(L^2\) to every finite \(L^p\), and Hölder handles mixed tests. No common rate across all \(p\) is implied.

## General-order calculation

The proposed further extension is algebraically valid. Iterating the memory-reducing construction for a nonconstant \(F\) must stop after finitely many steps, at some \(m\le r\), with

\[
F-\mu F=\delta^mH,
\]

where \(H\) is not a difference up to a constant. Reaching a constant instead would make \(F\) constant. The uniqueness argument above makes this order independent of a larger-memory representation.

At general scaling \(a^{1-\Delta}\), use the exact tests

\[
q_{a,m}(x)=a^{-m}\delta_{-,a}^{\,m}h(x)
\longrightarrow(-1)^mh^{(m)}(x)
\]

in the Schwartz topology. For a nonzero Schwartz function, no finite derivative is identically zero. The word-noise theorem therefore applies at effective exponent \(\Delta-m\), giving non-tightness when \(\Delta>m+1/2\).

The coefficients obey

\[
\|w_a\|_1\le C_ha^{m-\Delta},
\qquad
\|w_a\|_2^2\le C_ha^{2m+1-2\Delta}.
\]

The same covariance split yields

\[
\mathbb E|T_a^{F-\mu F}(h)|^2
\le C_{F,h}a^{2m+1-2\Delta}\log(2/a).
\]

For \(m=0\), \(H\) is centered; for \(m\ge1\), the coefficient sum vanishes. This proves \(L^2\) convergence to zero when \(\Delta<m+1/2\). The direct all-\(L^p\) upgrade requires a uniformly bounded \(\ell^1\) weight norm, available when \(\Delta\le m\), including the working note's \(\Delta=2,\ m\ge2\) case. No endpoint law or Gaussian conclusion follows at \(\Delta=m+1/2\).

Thus the suggested half-integer restriction on possible nondegenerate pure-power line limits is a valid consequence, with existence left open. This paragraph audits the proposed extension; it does not enlarge the core displacement theorem's claim without the corresponding statement in the working note.

## Scope

The proof concerns fixed finite cylinder observables in the actual stationary critical signed state. The noise branch needs only the finite Gibbs specification; the quantitative vanishing branch additionally uses its established critical covariance estimate. Mesh-dependent functions, growing supports, nonlocal dressing, and contact-renormalized source functionals remain outside the classification.

For ordinary random-distribution limits, one compactly supported smooth test suffices to detect the non-tight branches. In the vanishing branch every centered fixed-test limit is zero, so any distributional limit after deterministic additions can only be deterministic. The result uses one-dimensional line smearing and does not constrain the exponent range in the original three-dimensional bulk-field problem.
