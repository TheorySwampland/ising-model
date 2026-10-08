# Review of the local vacuum entropy bound

Review date: 2026-10-08. The joint-source reviewer read the complete actual [source manuscript](local-vacuum-entropy.md), equations (LE1)–(LE17), and reread the complete file after the two-point-comparison and polynomial-normalization clarifications. Verdict: **PASS**. No mathematical correction is required.

## Review provenance

Before the source was written, this reviewer independently reconstructed the local cube estimate, anchor shift, maximal-function bound, degree conversion, and Hölder summation. The reviewer also supplied the explicit elementary weak and strong maximal constants. That formula exchange was a development contribution. The present actual-file review additionally checks the physical-coupling formulation with complete deletions, the explicit finite-spin normalization, the local potential, the amplitude example, and the limiting scope. It is not a claim of independent discovery of every statement.

## Local comparison and anchor

The finite physical perturbation in (LE1) is a bounded positive local spin tilt, including when a coupling is reduced to zero. Free-box convergence therefore identifies its two-point correlations with the corresponding fixed local limits. The clarified comparison before (LE4) is a comparison of two-point correlations by GKS and domain monotonicity; no stochastic ordering of the full spin laws is asserted.

For \(L\ge2\), the response edge is entirely inside the cube centered at its anchor. Deleting \(\Gamma_L(x)\) leaves exactly the finite free interior component. The endpoint distances \(L,L-1\) give the displayed critical boundary error. Finite interpolation of physical couplings weights each covariance by \(r_g\); the repeated-label Lebowitz bound and critical GKS domination yield (LE4), including \(g=e\) and shared endpoints. Changes outside the cube are accounted for by the free-interior lower comparison, so they need not appear in the finite derivative sum.

Every unoriented nearest-neighbor edge has exactly one positive-coordinate anchor. If \(g\) is anchored at \(z\), each endpoint displacement from its anchor is at most one, proving
\[
d(e,g)\ge\max\{0,\|z-x\|_\infty-2\}.
\]
This gives the factor nine in (LE5), including radii zero, one, and two. Each edge inside the cube has its anchor there, and aggregation can only enlarge the sum.

The dyadic sum in (LE5) is valid. Equivalently, summation by parts with the bound
\[
\sum_{\|z-x\|_\infty\le r}R(z)
\le(2r+1)^3\mathsf M R(x)
\]
gives a constant times \(L\mathsf M R(x)\). The chosen integer \(L=\lceil(\mathsf M R(x))^{-1/2}\rceil\) is at least two in the stated small range. The zero-maximal-value case follows by sending \(L\) to infinity, and the trivial covariance cap covers the remaining range. Thus (LE6) has the claimed support-independent scope.

## Vacuum normalization and degree

The explicit identity
\[
\Psi_{0,G}(t)
=\left[Z_G(J)\big/\prod_e\cosh J_e\right]^2
\]
has both the correct exponent and the correct current normalization. Taking its ratio under a fixed finite perturbation gives exactly (LE7): the partition ratio becomes a bounded local spin expectation, and the hyperbolic-cosine ratio is also squared. This supplies a positive limiting scalar without an infinite vacuum-flow law.

Differentiating that finite local expression gives the degree in (LE8), with the factor \(2a_e(f)\) and the subtraction of \(t_e(f)\). The distinct-edge derivative sign used for mean-degree monotonicity is GKS for the Ising energy covariance; the diagonal derivative is a degree variance. Neither statement requires monotonicity of the energy covariance as the couplings vary.

Finite-volume Jensen passes at fixed support and finite amplitudes. Direct local differentiation also gives (LE10), whose integration and edge sum are finite. The upper cap \(\nu_e(f)\le v_c\) and the lower bound zero have the correct limiting interpretation.

The physical decrease satisfies \(r_e(f)\le a_cf_e\), hence the same comparison holds between the two maximal aggregates. The degree expansion after (LE10) is exact. Its last term is nonpositive, while the smooth own-edge term is at most \(C\min\{f_e,1\}\). Since \(f_e\le\mathsf M F(x)\), combining this with (LE6) proves (LE11) for all finite amplitudes. Homogeneity of the maximal operator along \(uf\) and integration of \(\sqrt u\) give the factor \(2/3\) in (LE12).

The local potential (LE13) retains a valid estimate before choosing \(L\). Its sum contains \(g=e\) in every admissible cube, so it absorbs the smooth own-edge term. Taking the infimum and the independent degree cap gives (LE14). Because \(f\) has finite support, sending \(L\) to infinity gives the stated full weighted-sum upper bound for the potential. This proves no subadditivity statement about \(B\).

## Maximal summation

For each positive threshold, finite support gives a finite maximal level set and bounded witnessing radii. The greedy disjoint-cube selection and triple-radius covering are valid for lattice cubes, including radius-zero cubes. The enlargement factor is at most \(27\), proving (LE15).

Truncating \(F\) at \(\lambda/2\) gives the displayed weak estimate with factor \(54\). Layer cake and Tonelli integrate \(\lambda^{p-2}\) through \(2F(x)\), giving exactly
\[
\frac{54p\,2^{p-1}}{p-1}
\]
in (LE16), and \(162\sqrt2\) at \(p=3/2\). Hölder with exponents \(3/2\) and \(3\) therefore has the required powers \(2/3\) and \(1/3\). The three outgoing anchored edges give the final factor \(\sqrt3\). This checks (LE17), without a diameter or supremum-amplitude factor.

The elementary linear cap follows from \(\Phi(f)\le1\), or directly from (LE10). The deterministic amplitude example has sums \(1+n^{1/2}\) and \(1+n^{1/4}\), respectively, and correctly compares envelopes without asserting an entropy asymptotic.

## Scope

All differentiations take place either in a fixed finite cube or in a fixed finite local spin tilt. The support is finite before any free-box passage, the amplitudes are finite, and the constants are independent of the support's size, shape, and location. The result does not introduce an infinite perturbation or an infinite vacuum-flow law.

For uniform cooling, the theorem recovers \(C\sqrt\tau\,|W|\) after division by \(\tau\); it supplies no additional gain for the unchanged thermal shell by itself. The manuscript correctly leaves the complete query count, retained-edge loss, and positive fourth deficit open. No numerical experiment, author-file correction, navigation edit, peer-file edit, or commit was made. Only this review file was written.

## Canonical consolidation addendum

On 2026-10-08 the same reviewer read the complete actual [canonical note](../work/local-vacuum-entropy.md), equations (1)–(8), against the reviewed source, and checked the source's completed-review footer. Verdict: **PASS**, with no correction required.

Canonical (1) is source (LE17); (2) retains (LE7)–(LE9); (3)–(4) retain (LE6) and (LE4); and (5)–(8) retain the degree integral, maximal bound, local potential, and strong maximal estimate. The anchor convention, factor-nine shift, integer cube choices, squared polynomial normalization, \(2/3\) integral factor, and \(162\sqrt2\) maximal constant agree exactly. The own-edge summand is present in every cube used by the local potential.

The physical-coupling statement permits complete finite deletions, while the tangent-cooling statement retains finite amplitudes and finite support. The canonical note preserves that distinction and uses only fixed local spin tilts and finite-cube differentiation. Its uniform-window and nonuniform-amplitude examples have the reviewed scope; neither becomes a bound on the random query count or retained loss. The source footer accurately records the completed audit and its development contribution. The final clarification defining \(\sigma_e\) as the endpoint spin product was also read and is consistent.

Only this addendum was written during the canonical review. No source, canonical, navigation, peer file, numerical experiment, or commit was changed.
