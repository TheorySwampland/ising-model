# Independent review: analytic four-point shape for actual tangents

Date: 2026-10-07. Unit: Ising 3.3.3. Reviewer: the peer-survey investigator, independent of the native-reflection investigator who wrote the manuscript. Peer units were read only. This review checks the fixed object below and does not change its text.

## 1. Frozen object and verdict

| Field | Reviewed value |
| --- | --- |
| File | [analytic-four-point-shape.md](analytic-four-point-shape.md) |
| Starting remote main | [f245ef496b4de1c8fba44871c6b1f1f2afa9163c](https://github.com/TheorySwampland/ising-model/commit/f245ef496b4de1c8fba44871c6b1f1f2afa9163c) |
| Bytes | 25,648 |
| Lines | 478 |
| SHA256 | 10b95972f27d16601bd30eb6979bf45e7ea31ad06c600a574643f0c0fb172d39 |
| Git blob | 07d7f877d516caddc64304a0c5ff2853f8e9c58a |

**Verdict: accepted with the stated nonwhite/white distinction and retained Wick weight. No mathematical revision of the frozen manuscript is required.**

Along any already selected law subsequence of the actual block-variance-normalized field, the original normalized point kernels converge locally uniformly off every collision diagonal. If the limiting law is not unit Gaussian white noise, the original four-point/Wick ratio therefore converges, on the same subsequence, to the analytic Euclidean-invariant ratio belonging to that law. The manuscript correctly obtains a uniform positive denominator on a closed compact class separated from white noise by a positive fixed cross-covariance. It also proves the all-scale, rotation-group-uniform **Wick-weighted** defect AS34, including sequences whose field tangents may be white noise.

The manuscript does not establish an unweighted all-scale ratio limit, exclude white-noise tangents, identify a pure-power normalization, produce a strict non-Gaussian defect, or prove special conformal covariance. The conditional classical Ward interface AS36 is consistent with these limitations.

The description after AS29 of an unbounded scale set is understood as \(L\to\infty\), equivalently \(a=1/L\downarrow0\). The meshes themselves are not unbounded. This is a harmless wording point and does not change a displayed assertion or the proof.

## 2. Provenance: which parts already belong to peers

The manuscript is an interface theorem rather than a new independent construction of the analytic or rotation machinery. The following distinction is material when recording the batch.

| Ingredient or conclusion | Mathematical status in this manuscript |
| --- | --- |
| Actual \(\Gamma_L\)-field tightness, nonzero limits, real-mesh adaptation and all Schwartz mixed moments | Existing 3.3.4 result, P1 |
| Positive covariance measure, possible pair contact, separated two-point bounds and same-law kernel identification | Existing 3.3.4 results, P2–P3 |
| Every actual tangent is continuously Euclidean invariant and has analytic separated Schwinger densities | Existing direct axial proof from Ising 3.3.1, reconstructed by 3.3.4, P4 |
| Original lattice point kernels converge along the already chosen law sequence under a normalized two-point annulus bound | Existing proof of 3.3.5, P5; its stated fixed-power normalization is adapted here without changing the proof mechanism |
| Only Gaussian pair contacts; connected fourth distribution has no extra singular mass; fourth defect vanishes iff the law is Gaussian | Existing 3.3.4 contact and corrected Lee–Yang proofs, P6 |
| Common actual regular scales with positive cross-block covariance | Existing 3.3.4 theorem, P7 |
| Identification of the old \(\theta_a\) observable with the same actual tangent's analytic ratio, including its white-noise boundary | New synthesis in AS18–AS24 and AS31–AS32 |
| Continuity of the full separated point-kernel hierarchy in the actual tangent law, and a uniform denominator on \(\mathcal K_\epsilon\) | New explicit interface deductions, AS26–AS27 |
| All-scale point-kernel rotational defect and Wick-weighted original-ratio defect, uniform over \(O(3)\) | New consequences combining actual compactness with original point-kernel convergence, AS33–AS34 |
| Classical analytic identification of the prior signed Ward limit on nonwhite subsequences | New use of the existing summation-by-parts interface, AS35–AS37 |

The normalization adaptation in AS11–AS16 is valid, but it should not be registered as another proof of the native cut, three-circle propagation or rotation theorem. The author already attributes those mechanisms accurately.

## 3. Sources independently inspected

At the pinned main snapshot I read the full relevant proofs of P1, P2, P5, P6 and P7, and P3 through its strict-positive-kernel/white-noise dichotomy. In P5, this includes the original full-polynomial diagonal contraction, factorial cut bounds, Fourier cutoff lemma, Hilbert-valued strip, fixed-step three-circle argument, rank-deficient geometry and the actual lattice point-path proof. The latter steps, rather than a formal inference from distributional convergence, are essential for AS16.

Before this manuscript was drafted, I also independently read all sections of the three direct Ising 3.3.1 manuscripts underlying P4: `axial-cone-tangent-rotation.md`, `spectral-cutoff-rotation.md` and `logarithmic-chain-insertions.md`, at the version pinned by P4 to commit [3697dfc93bba9aa679522cf7c0ab0f71cb6f657c](https://github.com/TheorySwampland/ising-model/commit/3697dfc93bba9aa679522cf7c0ab0f71cb6f657c). The direct proof retained the polynomial reflection orbit labels, both normal Cauchy branches, the coordinate spectral cone, pair-contact normal ordering, real endpoint powers uniform in the insertion spacing, double-exponential spectral tails, and the two-central-insertion angular bound. Its vacuum-start induction does not assume radial covariance. No defect was identified in that audit. For this manuscript I additionally checked P4's stated \(\Gamma_L\) hypotheses and normalization passage. The old round-cone route is not a dependency being certified here.

The decisive source objects were checked against the pinned tree:

| Source | Git blob |
| --- | --- |
| P1, variance-field.md | 2390ce7c41b30611eae0bbe5835820b6316b07d2 |
| P2, two-point-kernel.md | 6664464961c1a768dc82634ccb0080502720060a |
| P3, tangent-constraint.md | 1359c2662cac5de59baebdfe54ef4d00d3df2375 |
| P4, rotation-audit.md | 34e0a5971969d937d6b81ad37b149f3a8637893c |
| P5, normal-extension.md | aee8f559ef8ac6035dba2533b98d0060f4aaa6a8 |
| P6, contact-removal.md | e3a32559d05ae9c9627b264246d94293fdd4fef3 |
| P6, gaussian-detection-repair.md | c8033128742b87b2667aa6690c7bfe916492bdbe |
| P7, block-correlation.md | a59906e3f56502663c2157c22400f0e842b567c3 |

The primary scope checks include [ADC, arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), its dimension-\(d>2\) critical sliding/regularity statements and finite reflection/switching inputs. The weighted nonnegative-source Lee–Yang statement used by the corrected P6 proof was also directly checked in [Newman–Wu, arXiv:1708.08820v3](https://arxiv.org/html/1708.08820v3), §1; its product formulation is discussed in Proposition 13. I did not use the withdrawn literal ADC all-order inequality with an actual lower Ising spectator moment. The manuscript's conditional use of Duminil-Copin–Panis's exponent statement is consistent with its exponent-existence premise; no precise exponent is needed in the new interface.

## 4. Exact normalization and compact-support kernel passage

For real \(a\), put \(L=\lfloor a^{-1}\rfloor\). The field coefficient is \(\Gamma_L^{-1}\), so its point-kernel coefficient must be

\[
b_a=a^{-3}/\Gamma_L.
\tag{RS1}
\]

Indeed \(a^{3n}b_a^n=\Gamma_L^{-n}\), verifying AS5 exactly. There is no replacement of \(a^{-3}\) by \(L^3\) without the factor \((aL)^{-3}\). The relationship to the target field is the exact scalar multiple AS3, whose convergence remains an independent open issue.

The real-mesh identity AS10 and P1's Hilbert estimate show that \(\Psi_a\) and the corresponding integer-inverse-mesh field differ by a quantity tending to zero in mean-square negative Hermite norm. Hence they have the same actual tangent class. Common exponential moment bounds give all mixed moment limits on the chosen law sequence. The block estimate and its Hermite consequence are uniform for test dilations in a compact neighborhood of one; a pointwise-in-test comparison alone is not what establishes this full distributional statement.

The added compact-support kernel paragraph in §3 closes the precise input needed by P5. At even order, the lattice moment kernel is a positive measure, by the ferromagnetic nonnegative even-spin correlations, including repeated labels. If all coordinates of a compact support lie in a fixed compact set, a smooth positive envelope \(h\ge1\) there gives

\[
|S_{n,a}(F)|\le\|F\|_\infty E\Psi_a(h)^n.
\tag{RS2}
\]

The right side is uniform. Finite sums of product tests approximate continuous tests on a slightly enlarged product compact set, with fixed smooth cutoffs preserving support. Their pairings converge by mixed moment convergence. Positivity and (RS2) control the uniform approximation error, proving the needed full compact-support distributional kernel limit. At odd order the kernel is zero. The same mass bound controls a moving compact-support test error in the later finite-difference summation by parts. Thus AS16 is not inferred from evaluation-law convergence without a kernel passage argument.

Finally AS11 is exact, and P2's annular bound for \(L^6G/\Gamma_L^2\) transfers to \(b_a^2G\), since \(aL\to1\) and the physical displacement is changed by that same factor. Every fixed reflected geometry remains in a fixed slightly larger annulus. This verifies AS12 for all sufficiently small real meshes, with no power-law assumption.

## 5. Why P5 really applies to \(b_a\), including original point values

The positive reflection operator does not depend on the scalar multiplying each spin. The diagonal normal \(v=e_i\pm e_j\) has squared length two and increases its integer layer index by two. Its positive contraction is obtained from two vertex-plane reflections, and acts on the full half-space polynomial quotient. It is not an unproved positive transfer representation for an arbitrary off-axis scalar sequence.

Fix a strict cut and a small separated physical neighborhood. Reflect the low group and shift the high group inward as in P5. The exact matrix element becomes AS13 when every spin carries its factor \(b_a\). Taking \(j=\lfloor\ell/4\rfloor\), positive spectral calculus bounds the \(m\)-th forward cut difference by AS14. The remaining spectral exponent is at least \(\ell/2\). This bound works for every integer derivative order and does not require \(ma\) to be small.

In each reflected norm all points are distinct: same-side points have the original positive separation, and opposite sides have a positive reflected gap of order \(aj\). The even-moment Wick bound produces only factors

\[
b_a^2G(z-z'),
\tag{RS3}
\]

at distances inside a fixed annulus independent of \(a,m\). Thus AS12 controls both norms, with no unused power of \(a\). The inequality \((m/e)^m\le m!\) yields AS15. This verifies that the point normalization is the only alteration to P5; all subsequent arguments use the factorial bound, not the formula \(ca^{-\Delta}\).

The remainder of P5 was independently reconstructed as follows.

1. Finite-difference summation by parts first produces distributional pure-direction derivative bounds on the fixed law sequence. The support/mass control in (RS2) permits the moving tests. Total translation derivatives vanish.
2. In a generic coordinate chamber, nested suffix cuts and total translations give a basis. An order-dependent compact cutoff, with \(N\)-th derivative cost \((CN)^N\), yields a joint Fourier bound. Taking \(N=m+d+1\) proves genuine mixed factorial estimates. A fixed arbitrary smooth cutoff would not suffice for this analytic step.
3. At a projection-degenerate configuration, the original strict cuts may have deficient rank; the rectangle has rank eleven, not twelve. Nevertheless their span contains a direction splitting every coordinate tie: for a tied coordinate choose a diagonal normal involving a coordinate in which the two points differ, then select a strict threshold between their projections. Each tie defines a proper hyperplane in the cut span, and finitely many such hyperplanes cannot fill that span.
4. The partial-variable factorial estimate gives a common-width \(L^2\)-valued complex strip along a splitting direction. Near one generic endpoint, joint analyticity gives good Fourier decay on a complex disk. A finite chain of three-circle inequalities propagates it to the degenerate endpoint with exponent \(\vartheta>0\) fixed before the Fourier/derivative order is chosen. Taking \(N\asymp(m+d+1)/\vartheta\) retains a positive analytic radius. There is no appeal to separately real-analytic functions with uncontrolled radii.
5. Original point convergence requires an additional lattice argument. In a generic chamber the suffix cuts are an integer basis, so first cut differences control every nearest neighbor point difference. Local interpolation compactness and the distributional limit identify the unique point limit. At a degenerate limiting tuple, use only its fixed original strict cuts to make \(O(\epsilon/a)\) actual lattice steps toward a generic tuple. Every intermediate point stays in the common strict-cut neighborhood, and the total change is \(C\epsilon+O(a)\). First send the mesh to zero with \(\epsilon\) fixed; then send \(\epsilon\) to zero using the already proved continuum continuity. A compactness contradiction upgrades this sequential statement to uniform convergence on every separated compact set.

The fifth step rules out a possible lattice spike on a projection-tie locus; distributional convergence by itself would not do so. Its strict order of limits is retained in AS16. The same point-kernel limit belongs to the original selected law sequence. Different moments, compact sets and geometric tuples do not require different final subsequences. The piecewise-constant extension then converges in the stated supremum norm by continuity of the limiting density on a slightly enlarged compact set.

No claim about pointwise convergence of all mixed lattice difference quotients follows from this argument, and none is used in the manuscript.

## 6. The nonwhite ratio, contact and Gaussianity

P3's dichotomy applies to the same tangent \(P\). A brief reconstruction is useful. The positive axial spectrum gives a nonnegative, nonincreasing, log-convex axial limit. A zero at one positive argument propagates backwards by the midpoint inequality and then to all positive arguments. MMS sandwiches every nonzero displacement between two axial values. Therefore either the regular covariance vanishes everywhere or it is strictly positive everywhere off zero. P2's Ising-specific FKG and moment argument identifies the pure-contact case as unit Gaussian white noise. Covariance support alone would not imply that conclusion for a general random distribution.

For \(P\ne W\), all six separated two-point factors in AS18 are positive. On a fixed compact set \(K\), the continuous Wick denominator therefore has a positive minimum \(d_{P,K}\). Applying AS16 to the second and fourth kernels gives a denominator at least \(d_{P,K}/2\) for all sufficiently small meshes on this already selected sequence. The quotient estimate AS22 is then a direct valid bound. The common point normalization cancels exactly from the finite ratio AS7.

The limiting ratio is real analytic because its denominator is an analytic function with no real zero on the separated domain. Label symmetry and Euclidean invariance come from the same law and continuous densities. The finite GKS lower bounds and Lebowitz upper bound yield \(1/3\le\theta_P\le1\). If a weak-star ratio limit was selected earlier, local uniform convergence identifies it almost everywhere with this same ratio; no new point subsequence is inserted.

The contact claim used for Gaussian detection was checked separately. The finite pairing recursion traps \(S_n-G_{12}S_{n-2}\) between zero and pairings which do not contain the pair 12. After the measure limit those other pairings give zero mass to \(x_1=x_2\), because the two labels have independent Lebesgue anchors. Thus the pair contact is exactly \(c_P\delta_{12}S_{n-2}\). Iteration on exact equality strata gives only disjoint Gaussian pair contacts. Their contribution to the logarithmic generating series is quadratic, so every connected distribution of order at least three, in particular the fourth, is globally absolutely continuous. This verifies the cancellation even when \(c_P>0\).

For the remaining implication, the corrected P6 proof uses the nonnegative-source Lee–Yang product and an occupancy bound with the **Gaussian** lower-order spectator. The resulting scalar fourth-defect budget, ordinary Wick positivity and positive Schwartz envelopes imply that \(Q_{4,P}=0\) forces all mixed moments to be Gaussian. The common exponential bounds give moment determinacy. This proof does not use the withdrawn arbitrary-graph inequality with an actual Ising spectator.

Consequently AS24 is valid: for \(P\ne W\), \(\theta_P\equiv1\) is equivalent to Gaussianity. A nonwhite Gaussian field is allowed. If the law is non-Gaussian, the nonnegative analytic density \(W_P(1-\theta_P)\) is nonzero. The labelled configuration space in three dimensions is connected, so its positive set is dense. Every four nonzero nonnegative smooth body-field test functions in the stated compact-support/Schwartz test class have a product-positive separated open set and hence detect a negative fourth cumulant. This establishes neither pointwise strictness at every specified configuration nor an actual non-Gaussian tangent.

## 7. Continuity in the actual law and the uniform denominator

AS26 uses a sound diagonal argument rather than an automatic continuity assumption for point evaluations. Put the actual law class in P1's separable negative Hermite Hilbert space and metrize weak convergence there. The family is tight and its asymptotic limit set \(\mathcal K\) is compact. Its common higher moments pass to every member, so fixed smeared moments are continuous on \(\mathcal K\).

If \(P_m\to P\), each \(P_m\) is realized by a genuine sequence of scales. Choose one scale \(a_m<1/m\) far enough down that sequence to approximate its law and, by AS16, the first \(m\) members of a countable exhaustion of separated compact sets and moment orders. The choice may also make \(a_m\) decreasing. Then \(\Psi_{a_m}\Rightarrow P\) and its point kernels converge to \(s_{n,P}\) on the same sequence. The two approximation errors prove AS26. No derivative convergence or independent compactness of putative point-kernel candidates is presumed.

For fixed disjoint positive probes, \(r(P)\) is continuous by higher-moment uniform integrability. It is zero at \(W\) and strictly positive at every nonwhite member by the positive-kernel dichotomy. Thus \(\mathcal K_\epsilon\) is closed and compact and excludes \(W\). AS26 and spatial continuity give joint continuity of \((P,X)\mapsto W_P(X)\) on \(\mathcal K_\epsilon\times K\). Pointwise positivity on this compact product proves AS27.

The actual-scale denominator claim also follows. If it failed for a sequence with \(r_a\ge\epsilon\), actual tightness would give a law limit in \(\mathcal K_\epsilon\), because those two smeared moments converge. AS16 would then contradict the failed lower bound. The same argument proves local uniform sequential precompactness of the ratios on those filtered scales. Allowing \(\mathcal K_\epsilon\) to be empty is appropriate: in that case no such arbitrarily small scale sequence exists. Replacing this class by all nonwhite laws would lose compactness at the white-noise boundary and would invalidate the uniform-positive-minimum argument.

The actual nonempty scale input is precisely P7. Its regular annulus comparability and susceptibility growth give AS28 by comparing the annular sum with the axial point and then using MMS inward. Fix a dyadic integer \(K_0\ge1\) exceeding the relevant support diameter. For \(R=K_0L\), the point lower bound and \(\Gamma_L^2\le L^3\chi_R\) give AS30. Summing over positive fixed cores gives AS29 with one common constant on an unbounded set of actual integer scales. This is a genuine source of nonwhite tangents and positive denominators. It is not an all-scale exclusion of white noise, and it cannot be intersected with an unrelated arbitrary sparse sequence without another argument.

## 8. White-noise boundary and the full-scale weighted rotation theorem

The simultaneous weak-star/law passage AS31 is valid. The ratio is uniformly bounded and \(L^1(\mathcal O)\) is separable, so its weak-star bounded ball is sequentially compact. If a ratio subsequence was fixed first, extracting a field subsequence preserves that weak-star value. AS16 gives local uniform convergence of the numerator and denominator. Multiplication of a weak-star convergent bounded ratio by a locally uniformly convergent denominator is legitimate against each compactly supported test, and proves AS32.

When \(P=W\), the separated covariance, Wick denominator and fourth moment kernel all vanish. Thus AS32 becomes \(0=0\). It neither identifies the limiting ratio nor proves it invariant. The manuscript keeps this boundary throughout. White noise is not asserted to be an actual tangent, and an abstract counterexample is not used as a model-specific obstruction.

AS33 is a valid unconditional full-scale conclusion. If a positive rotational point-kernel error persisted, choose a failed scale sequence. Actual field tightness gives a law subsequence, while the entire orbit \(O(3)K\) is one separated compact set. AS16 gives convergence to that tangent's Euclidean-invariant density uniformly on the orbit. Therefore

\[
|\bar s_{n,a}(RX)-\bar s_{n,a}(X)|
\le 2\sup_{Y\in O(3)K}|\bar s_{n,a}(Y)-s_{n,P}(Y)|
\tag{RS4}
\]

along the extracted sequence, uniformly for \(R\in O(3),X\in K\). The right side tends to zero and contradicts failure. This argument does not require \(R\) or \(X\) to converge, and uses no continuity of the prelimit cell functions. The two-point version, with the common annulus bound, gives the analogous Wick-product result.

For sufficiently small mesh, all tuples in the orbit stay away from repeated-source cells. Consequently the exact displayed algebra preceding AS34 is valid at every point under the specified cell convention. Since \(|\bar\theta_a|\le1\), its right side is bounded by the two just-proved rotational errors. This proves AS34 along the full mesh limit, including any white-noise sequence. The factor \(\bar W_a(X)\) is essential in this argument. It can be removed on the filtered nonwhite scales by AS27 and cannot be removed on all scales with the available inputs. No rate, first derivative estimate or special conformal defect bound follows from AS34 alone.

## 9. Ward interface and remaining boundary

The powers in AS35 are consistent: configuration space has dimension twelve, \(C^\theta=aD\theta\), and therefore \(a^{11}C^\theta=a^{12}D\theta\). The centered discrete summation by parts produces the displayed minus sign and moves the derivative onto the compactly supported smooth product \(Fv\). The support has a fixed collision buffer, so reindexing uses only valid distinct-source cells for small meshes.

On a nonwhite law subsequence, local uniform ratio convergence and convergence of the smooth discrete divergence turn the right side into \(-\int\theta_P\sum_i\operatorname{div}_i(Fv(x_i))\). Ordinary integration by parts gives AS36. This is a weak tested limit, now represented by a classical analytic function. It requires no pointwise convergence or uniform bound on the discrete quotient derivative.

For a Euclidean Killing field, differentiating the exact invariance of the limiting analytic ratio gives zero. For a special conformal vector field it gives only the explicitly unresolved function AS37. Even its vanishing would leave the fixed normalization, full-sequence uniqueness, Riesz covariance, strict non-Gaussianity and full all-order finite Möbius statement to be established. The manuscript accurately retains these separate requirements.

This review used mathematical reconstruction and fixed-source checks. Hash and path checks identify the source objects and the reviewed artifact; no simulation or finite numerical test serves as evidence for infinite-scale convergence. The frozen manuscript was left unchanged, and no peer file was modified.
