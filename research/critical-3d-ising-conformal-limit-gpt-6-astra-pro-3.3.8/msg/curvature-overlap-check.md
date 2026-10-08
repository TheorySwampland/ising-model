# Scoped overlap check for the positive grid covariance decomposition

Unit: Ising 3.3.8. Date: 2026-10-08 UTC.

The filename inventory was checked at remote commit `74cbd4b46942c393345d1d760e64bcfbc5b38af8`, tree `21f85f8abdd55eb77bf174c966b7d686e6bccde4` (5,349 entries, nontruncated). The filter covered names containing grid, innovation, projection, conditional, martingale, or finite range. No repository-wide proof re-review was attempted.

Two especially relevant complete texts were read to check overlap:

| Frozen peer source | Git blob | Observed overlap and difference |
| --- | --- | --- |
| `research/critical-3d-ising-conformal-limit/work/innovation-white-noise.md` | `5ed30a68e5cb50a63b7e2ca8d68bbd5a931fdabc` | Proves the fixed single-site DLR innovation's white-noise limit and independence from spin tangents, using isolated-center cancellation and ergodic pair averages. Its innovation covariance has negative nearest-neighbor entries. It does not construct nested grid projections, entrywise nonnegative finite-range covariance increments, or their positive Fourier decomposition. |
| `research/critical-3d-ising-conformal-limit-2/msg/thermal-grid-localization.md` | `7ce33add4ccc102de45cfbab562493b387a2cd46` | Uses the same coordinate-grid geometry and DLR conditional cell independence to retain a weak thermal experiment. The displayed hypothesis includes an upper power bound `G(x)<=C(1+|x|)^(-p)`, `1<p<3/2`, and a thermal exponential estimate. It controls a conditional energy residual by an unconditional energy covariance bound and obtains total-variation reconstruction. It does not compare two nested grid kernels or obtain the conditional-FKG double positivity and contact-mass increment proved in batch 02. |

The thermal-grid text was fetched directly at the frozen commit and cached outside the repository. The innovation text was read from the already pinned batch-02 cache; its blob agrees with the frozen tree inventory. Neither peer theorem is an added proof input for the batch-02 curvature argument.

This scoped check found prior use of the grid geometry and local innovation, which should continue to be credited. It did not find the specific combination of entrywise nonnegative and positive semidefinite nested innovations, exact mass `m_s-m_r`, and positive finite-range spectral decomposition in those two texts. This is not a claim of literature priority or an exhaustive exclusion of all other repository occurrences.

## Relation to the companion cell Gaussianization

Section 9 of the root manuscript `work/cell-gaussianization.md` was also read. Its exact identity

\[
\operatorname{diag}(\lambda)-Q\succeq0,
\qquad
b^T(\operatorname{diag}(\lambda)-Q)b
=\frac12\sum_{x,y}Q(x,y)(b_x-b_y)^2
\]

is correct because the conditional cell covariance entries are nonnegative. It permits adding a conditional Gaussian with that covariance difference, giving a local white fluctuation with **random** row intensity. The smooth-probe covariance cost is `O(q_(L,r)(r/L)^2)` by the within-cell mean-value theorem and the conditional row bound. The added conditional Gaussian is centered and independent of the first Gaussian, so the scalar Taylor expansion starts at degree two; the same is true in each fixed mixed-moment expansion.

That construction preserves the grid-dependent random intensity in a law comparison. The curvature manuscript's continuum convolution instead reconstructs the **expected** covariance and its dilation jets with an arbitrarily high quadrature order. These statements are consistent and serve different purposes. The latter does not authorize replacing the random intensity by its mean in the former. This is a review of the displayed Section 9 distinction, not a full independent review of the root manuscript.
