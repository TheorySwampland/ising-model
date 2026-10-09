# Independent review of the physical FK column bound

**Unit:** Ising 3.3.9. **Batch:** 06. **Reviewer:** `vacuum_remainder`.
**Author of the reviewed manuscript:** `cluster_tensor`.
**Date:** 2026-10-09, Asia/Shanghai.

## Subject, role and verdict

The complete frozen `work/cluster-tensor.md` was read in one untruncated
return and independently reconstructed after its author freeze. The
reviewer did not participate in its finite column-count derivation,
packing choice, constants or manuscript authoring. The reviewer's separate
same-source current/forest work concerns a different graphical law and is
not an input to this manuscript.

- Subject bytes: **20,803**.
- Subject lines: **395**.
- SHA-256: `feb632029d3be2e14f3b09ada2699f6680d819f1271b2cb0ae4c3188a6cabb74`.
- Git blob: `c46394a5e6eb8caabb447512cee2a50e268081a2`.

**PASS.** CT1–CT32 are valid in their stated finite-graph, critical
free-box and fixed-source infinite-volume scopes, with the already
reviewed spatial and fourth-moment interfaces identified below. No
mathematical or normalization correction is required. CT33 is correctly
presented as a distinct peer-law interface and is not a premise of the
new result; its displayed law and formula were checked against the actual
peer object in a bounded read. This is not a new independent review of
that peer's full ancestry.

The principal conclusion is the proved lower bound

\[
r_{k,N,R}(f)\ge c_fk^{-4}
\]

for every fixed nonzero nonnegative smooth compact probe, all integers
\(k\ge1\), all **real** \(N\ge B_fk\), and every genuine integer free
box \(R\ge L_fN\), and then for the prescribed infinite free state with
its own variance. The discarded quantity is total squared physical FK
source mass. The text does not convert it to a positive fourth deficit,
an individual macroscopic cluster, or a lower distance between marginal
laws. Those scope restrictions are mathematically necessary and retained.

## 1. Finite column inequality

The review first reconstructed CT5 without using the author's later
packing. Under genuine zero-field Edwards–Sokal coloring, each cluster
provides one nonnegative column \(a_{iD}\). For a column maximum
\(a_{jD}\), every other square obeys
\(a_{iD}^2\le a_{jD}a_{iD}\). The star of products involving that
maximum is a sub-sum of all pairwise products. This proves CT6 with no
assumption on disjointness of the source supports.

At most \(k\) retained columns can have at most \(k\) assigned maximizing
indices. Consequently the vector \(B_i\) in CT7 has at most \(k\)
nonzero entries, even when several selected columns are assigned to the
same index. It obeys \(B_i\le Q_{ii}\) realization by realization.
The successive estimates are

\[
E\sum_iB_i\le E\sqrt{k\sum_iB_i^2}
\le\sqrt{k\sum_iEQ_{ii}^2}
\le\sqrt{k\sum_iEM_i^4}.
\]

The last step is conditional Jensen applied to
\(Q_{ii}=E(M_i^2\mid\omega)\); it does not use an unproved sign for a
geometry covariance. The expected retained off-diagonal sub-sum is at
most \(C=\sum_{i<j}C_{ij}\). Subtraction from the exact total diagonal
mass \(S=\sum_iV_i\), and the fact that each discarded total-source
square dominates its diagonal part, prove CT5. The fourth-spin Lebowitz
bound gives its second inequality because all source weights are
nonnegative.

The selection can be any edge-measurable family of at most \(k\)
physical clusters, including one chosen using a different larger source.
The estimate uses its cardinality and nonnegative masses before
expectation. It does not assume a rank bound for the averaged matrix
\(EQ\). If \(w\ge u\), comparison of discarded squared masses holds
for each cluster before averaging. Thus the comparison with the fixed
target source is valid for the very same chosen family.

## 2. Spatial and finite-box interface

The inherited boundary manuscript's complete Sections 3 and 4 were read
for this review, including BS11, its finite reflected-image proof and
explicit event enlargements, and BS16–BS19. The review uses their already
established critical nearest-neighbor scope. It does not claim a fresh
full reading of the original external papers or a new proof of the
sliding infrared theorem.

The new uses of that interface were checked directly:

1. A translated plateau of width \(s\) has at least \(cs^3\) lattice
   pairs for each displacement in a smaller cube, uniformly in the
   fractional part of the real center. Sliding susceptibility comparison
   gives the lower part of CT11 at \(\chi_{\lceil s\rceil}\). Counting
   at most \(Cs^3\) sites and displacements of order \(s\) gives the
   upper part. Enlarging one fixed \(s_0\) pays the smaller plateau and
   integer rounding, uniformly over every real center.
2. If centers are \(Dsh\) apart, every support pair is at least
   \((Dh-2)s\ge Dhs/2\) apart. Since \(D\ge32\) and \(s\ge1\),
   this is at least \(6\lceil s\rceil\). BS17 therefore bounds the
   pair covariance by \(C\chi_{\lceil s\rceil}/(Dh s^3)\).
   Multiplying the two total source masses of order \(bs^3\) proves
   CT12. True finite-free covariances have the same upper bound by GKS.
3. All subprobes lie in one fixed physical cube scaled by \(N\).
   Choosing \(L_f\) to contain that cube well inside the centered outer
   cube makes all six reflected separations comparable to \(R\).
   Apply BS17 with index \(\lceil s\rceil\), not
   \(\lceil N\rceil\). Summing the reflected bound over the two
   subprobe masses gives
   \(Cb^2s^4\chi_{\lceil s\rceil}/R\), precisely CT13.
   Since \(s\le N\) and \(R\ge L_fN\), one enlargement of \(L_f\)
   halves the lower variance bound for all \(s,k,N,R\) in the proof.

Thus \(a_0\mathcal B_s\le V_i\le b_0\mathcal B_s\) is simultaneous
for all packed probes in both models. No equality of translated finite
box variances, noninteger translation symmetry, special sequence of
scales or boundary wiring is used.

## 3. Packing, constants and the exponent four

The chosen parameters were recomputed:

\[
m=\ell^3,\quad Ak\le m\le8Ak,\quad
D=d_0\ell^2,\quad s=\frac{r_0N}{2d_0m},\quad
Ds=\frac{r_0N}{2\ell}.
\]

The maximal center displacement is
\(r_0N(\ell-1)/(4\ell)<r_0N/4\) in each coordinate.
Adding the support half-width \(s\le r_0N/(2d_0)\) leaves every
probe in the plateau. Separation \(D\ge32\) makes the supports
disjoint, so \(\sum_jw_j\le f(x/N)\) at every lattice point. All
centers and widths remain proportional to the actual real \(N\).
The target \(f\) itself is chosen first and is not changed with \(k\).

From \(m\le8Ak\),
\(s\ge r_0N/(16d_0Ak)\). The stated choice
\(B_f\ge16d_0As_0/r_0\) ensures \(s\ge s_0\) for every real
\(N\ge B_fk\). This is the only new lower scale restriction.

The exact cubic shell count is
\((2h+1)^3-(2h-1)^3=24h^2+2\). Its weighted sum over the finite
grid is at most \(13\ell^2\). Thus CT12 yields

\[
C\le\frac{13C_*}{2d_0}m\mathcal B_s\le S/8
\]

under \(d_0\ge52C_*/a_0\). Also
\(\sum_iV_i^2\le b_0\mathcal B_sS\) and
\(m\ge12b_0k/a_0\), giving
\(\sqrt{3k\sum_iV_i^2}\le S/2\).
The finite column inequality therefore leaves \(3S/8\), with precisely
the constants in CT22.

For \(s\le N\) and \(N\ge1\), BS16 gives

\[
\chi_{\lceil s\rceil}\ge
\frac1{4C_{\rm IR}}(s/N)^2\chi_{\lceil N\rceil}.
\]

The denominator is the **actual** finite source variance and is bounded
above by \(C_{\rm var}(f)N^3\chi_{\lceil N\rceil}\). Consequently
the retained lower fraction is a fixed constant times

\[
m(s/N)^5=(r_0/(2d_0))^5m^{-4}
\ge(r_0/(2d_0))^5(8A)^{-4}k^{-4}.
\]

This verifies CT24 and CT1, with constants independent of \(k,N,R\).
No fitted or conjectural mass exponent is being substituted for this
calculated lower-bound exponent.

## 4. Outer limit, probability and color error

For each fixed real \(N\), the target source has finite lattice support.
Under a monotone free FK exhaustion, its induced finite-support
partition only coarsens and hence stabilizes almost surely. The
largest-\(k\) squared source-mass sum depends only on that finite
partition and is bounded by \((\sum_xw_N(x))^2\). Bounded convergence
passes the numerator and the spin variance first at fixed \(k,N\),
with a positive limiting variance. The uniform constants then retain all
real \(N\) and all \(k\) subject to \(N\ge B_fk\). No entire-cluster
containment or random-domain convergence is required.

For variance-one physical masses, conditional Jensen gives
\(EQ=1\) and \(EQ^2\le EX^4\le3\). The residual satisfies
\(0\le T_k\le Q\), so \(ET_k^2\le3\). Paley–Zygmund at half
the actual mean, followed by \(ET_k\ge c_fk^{-4}\), gives exactly
the probability \(c_f^2k^{-8}/12\) in CT25. The threshold in CT25 is
no larger than half that mean. This is a total quadratic residual, with
no lower bound on the next individual cluster mass.

The retained colors in CT26 are the original fair colors of the selected
edge-measurable physical clusters. Conditional orthogonality gives the
exact squared \(L^2\) error \(ET_k\). This verifies the stated
coupling claim and its distinction from a lower bound on an optimally
coupled or marginal distance.

## 5. Tensor and phase boundary

The conditional fourth-moment expansion is its three quadratic pairings
minus twice the all-four-on-one-cluster term. Subtracting the three
products of unconditional covariances proves CT27 for all repeated or
distinct probe labels.

For positive probes, every nonzero term in the conditional fair-color
expansion is nonnegative. Hence the one-cluster cubic-linear sub-sums
are bounded by \(EX_i^3X_j\le3\rho_{ij}\). Cauchy–Schwarz over FK
configurations and cluster counting then gives
\(ET_{iijj}\le3\rho_{ij}\). Applying the ordinary mixed fourth
Lebowitz sign to CT27 proves the stated bound on
\(\operatorname{Cov}(Q_{ii},Q_{jj})+2\operatorname{Var}(Q_{ij})\).
No separate sign for either covariance is needed.

For one source, CT29 follows directly. Cauchy–Schwarz among the largest
\(k\) columns and then Jensen give
\(ES_4\ge(1-r_k)^2/k\). Combining this with CT29 and \(K\ge0\)
proves CT30. The complete Section 1 of `zero-boundary-transfer.md`,
including ZB1–ZB5 and its separately normalized ZB4, was read for CT31.
The finite masses and \(Q\) use \(V_{N,R}\); the concluding deficit
uses \(V_N\), and the one-sided loss is precisely
\(\Psi(\delta_{N,R})\). The new lower bound on \(r_k\) is not an
upper residual input to that criterion.

Finally, the conditional phase comparison follows from telescoping a
product of cosine factors, each of absolute value at most one, and
\(1-\cos x\le x^2/2\). It holds even when individual cosine factors
are negative. CT32 has the correct upper-bound direction. A physical
cluster projection is not silently assigned an Ising or Lee–Yang law.

## 6. Bounded peer check and verification scope

The actual Ising 3.3.2 `work/fk-root-mass-boundary-remainder.md` was
fetched at `608d4b0c7548a225b38057faef6b4ed588ec7d8a`, with blob
`b2aac4ce2837e5819dd7662f3d374d09bf049031`, matching the reviewed text.
The complete passage FBR19–FBR31 was read, including the two laws FBR25,
the division leading to FBR26 and the remaining positive Laplace factor.
The surrounding returned FBR17–FBR18 were also read; the full manuscript,
its separate review and CM/FRA ancestry were not freshly audited here.
This bounded read confirms CT33's actual source normalization, fixed
root and finite-free root-set law, and its distinction from CT1. CT33 is
an attributed neighboring interface, not an adopted missing-amplitude
theorem.

The reviewer has fully read the new subject and the mandatory own input.
The finite ingredients, real-center packing, constants, normalization,
limit order and all stated consequences were independently checked as
above. Existing mathematical checkers, simulations and calibration
programs were not rerun: the concrete risks were analytic and were
resolved by the full derivations. A `uv run` hash calculation checked
only the frozen artifact identity and is not counted as a mathematical
test. The reviewed manuscript and all other author files were left
unchanged.

The original pure-power, all-real non-Gaussian conformal limit remains
unproved. This PASS certifies the stated polynomial physical-cluster
residual theorem and its qualified consequences, not completion of that
full target.
