# Independent review of the cell physical-scale path corollary

Reviewer: curvature branch, Ising 3.3.8. Date: 2026-10-08 UTC.

Reviewed `work/cell-scale-path-corollary.md` in full at SHA-256 `e0bbe5748c2263470a3cab78a6d3146a6042342e442b4970c522d4c4b352768b`. The cited cell parent is unchanged at SHA-256 `ea4ff2955ecf3fe1c8fa5f430e41b278a06317deb9f49eed6b2a80f8b89d2c9b`; its needed conditional Hilbert lemma and replacement proof were read and reconstructed directly. The cited FK source is unchanged at `5edd350feb5a8d0755bf5c05455a5d51cf79e0c3529ddb69d5d6a01f92bc223c`, already reviewed in full by this branch.

**Verdict: passed within the stated scope.** No mathematical defect was found. The argument gives a coherent Gaussianized approximation on complete real-scale intervals, with stable fixed-jet bounds. Its error is small even if the total residual covariance is not small; that covariance remains random. It proves no decay of the surviving physical response.

## 1. One construction and a fixed grid

The Gaussian vectors `g_C=Q_C^(1/2) zeta_C` are attached to cells, not to probes, times, or derivative orders. Given the fixed grid, the same vectors are reused at every real observation scale. Their polynomial growth in the countable lattice index makes the sampled series define one random tempered distribution for every Schwartz test. On each compact scale interval, the sampled coefficients and all their fixed-order scale derivatives are absolutely summable against that polynomial bound. Thus the construction need not be redefined when the finite probe list or `K` changes.

All differentiations are made with `r` held fixed. The coefficients in CP9 come only from derivatives of the original smooth reference normalizer and of the source. The bounded coefficient proof in the cited FK note does not assume an exponent. The corollary never differentiates an adapted floor schedule, the conditional expectation operator, or a changing covariance matrix.

The original cell residual and its Gaussian replacement have identical covariance operators in the path Hilbert space. Bounded evaluation of the time jets therefore proves the two-time covariance identity, including all requested derivative pairs, without an unjustified conditional differentiation of a pointwise limit.

## 2. Total and largest-cell proxy

Let `L=R exp(t)`. The deterministic trajectory coefficients satisfy

\[
\sum_x\|v_x\|_{H^{K+1}}^2
\le C\int_I\frac{L^3}{\Gamma_L^2}\,dt,
\qquad
\sup_C\sum_{x\in C}\|v_x\|_{H^{K+1}}^2
\le C r^3\int_I\Gamma_L^{-2}\,dt.
\]

The first statement sums a Schwartz square envelope after every fixed derivative. The second uses at most `r^3` sites in one cell and a uniform supremum bound on that same finite jet list. Multiplying by `chi_r` and using `Gamma_L^2>=c L^3 chi_floor(L)`, `L>=R`, and susceptibility monotonicity gives

\[
A_r\le Cq_{R,r},\qquad
a_*\le Cq_{R,r}(r/R)^3.
\]

The volume fraction enters only the largest-cell proxy; it is not silently imposed on the total conditional variance. Hence

\[
\sum_Ca_C^{3/2}\le A_r\sqrt{a_*}
\le Cq_{R,r}^{3/2}(r/R)^{3/2}.
\]

The conditional Hilbert moment estimate is dimension free because it is obtained from the directional subgaussian covariance proxy by integration against an auxiliary Gaussian. It does not infer sharp Gaussian moment constants by comparing coefficients of two ordered MGFs. This is valid for the trajectory coefficient vectors as well as for the parent spatial Hilbert vectors.

## 3. Polynomial response functional

For a single conditional cell replacement, the common background is independent of the replaced cell after conditioning on the grid. The first two Taylor terms cancel exactly. Under CP16 the cubic remainder is bounded by

\[
C\|U_C\|^3(1+\|W\|^p+\|U_C\|^p),
\]

and the analogous Gaussian term. The centered part of the background has a conditional subgaussian trace proxy at most `A_r<=C`, so its fixed moments are uniformly bounded. The predictable part contributes only `1+||P_r Z_R||^p`. Since `a_C<=A_r<=C`, all higher powers in the remainder are bounded by a fixed constant times `a_C^(3/2)`. Summing, then using conditional Jensen and the original path moment budget, proves CP17, including a bounded grid insertion.

The infinite-cell passage uses uniformly bounded higher moments and conditional square-summability; it does not require that the centered cell variables be symmetric. This preserves the third-order rate and does not incorrectly promote it to a fourth-order replacement.

The embedding `H^(K+1)(I)->C^K(I)` is in the correct one-dimensional Sobolev range. Characteristic time derivatives are an exponential times a fixed polynomial in the bounded jet evaluations. Their third Fréchet derivatives satisfy the displayed polynomial-growth condition uniformly on the interval and on compact source-parameter sets. Fixed joint moment jets are polynomial functionals of the same evaluations. This proves CP18--CP19 with one construction for all the stated fixed choices. The insertion is explicitly fixed during time differentiation.

## 4. The local white covariance on trajectory space

The operator identity was reconstructed directly:

\[
\sum_x\lambda_x v_x\otimes v_x
-\sum_{x,y}Q_C(x,y)v_x\otimes v_y
=\frac12\sum_{x,y}Q_C(x,y)
(v_x-v_y)\otimes(v_x-v_y).
\]

Symmetry and nonnegative entries of `Q_C` make this positive semidefinite. It is the covariance of an additional conditional Gaussian trajectory independent of the first Gaussian trajectory. This coupling uses the same auxiliary spatial variables at every time; it creates no white noise in the scale variable.

For each time derivative of `v_x-v_y`, CP9 reduces the spatial difference to gradients of the fixed sources `A^h f_i`, multiplied by `|x-y|/L`. Within one cell, scaled displacements are at most `sqrt(3)`, so the polynomial envelopes are comparable. Summing the row bound and the squared envelope, then integrating in time, gives

\[
\operatorname{Tr}\mathcal D_{R,r}
\le C\chi_r r^2\int_I\frac{L}{\Gamma_L^2}\,dt
\le Cq_{R,r}(r/R)^2.
\]

Thus CP23 has the stated power and no omitted factor of the number of cells or derivative coordinates. Those finite coordinate and jet counts are absorbed in the constant.

The added Gaussian is conditionally centered and independent, so the Taylor comparison starts at degree two. Its higher moments are powers of the covariance trace; since the trace is uniformly bounded, they are bounded by a constant times the same small trace when needed in a polynomial remainder. This gives the `d_(R,r)` bound and combines with CP17 as CP24. The local version need not preserve the second moment exactly; the manuscript correctly retains its explicit covariance error and the random row intensity.

## 5. Overlap and summation

For a fixed grid, overlap consistency is exact because all intervals restrict the same field using the same Gaussian cell vectors. For two different grid choices, each approximation is compared to the same original path on the common physical interval. Translation and restriction have operator norm at most one for the chosen Sobolev norms. The triangle inequality therefore gives CP25; no same-sample contraction is inferred for different Gaussianized records.

On the dyadic schedule, `p>2/3` gives `3p/2>1` and also `2p>1`. Hence both the colored error and the added local covariance error are summable over the fixed-length logarithmic intervals. This proves the stated integrated first-response error over all large real scales. No weighted second integration or pure-power amplitude conclusion is claimed.

## Verification boundary

No old numerical check was rerun: the new risks are the fixed-grid derivative, Hilbert maximum-cell factor, Gaussian covariance operator, and quantifier consistency, all of which were checked analytically above. The original-state and primary-source assumptions remain exactly those in the cited parent proofs. The unknown evolution of the predictor and its random covariance is not resolved by this corollary.
