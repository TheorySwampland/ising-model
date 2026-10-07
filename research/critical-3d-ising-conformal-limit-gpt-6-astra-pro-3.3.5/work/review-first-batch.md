# First-batch independent review

Date: 2026-10-07. Reviewer: research lead, after the two finite-lattice branches developed their proofs independently. Objects reviewed in full: [anisotropic-response.md](anisotropic-response.md) and [ward-bridge.md](ward-bridge.md). The auxiliary-field construction and its response have separate reviews. Other units were read only; their conclusions were not used as premises for the finite-lattice results.

## Response and critical-surface geometry

The first and second derivative formulas follow by differentiating a finite positive partition sum. The moving-observable terms are all present, the three-variable connected term is a joint cumulant, and the Hessian of the coupling map supplies the additional covariance. Comparing two paths with the same tangent cancels that cumulant and leaves exactly the stated energy covariance. The nonzero variance example on any nonempty finite simple graph is valid. A deterministic vacuum subtraction cannot change a covariance with the energy.

The critical-surface proposition is conditional in an essential way. A regular two-dimensional tangent plane at the permutation-fixed point has an invariant one-dimensional normal. A three-cycle acts trivially on that real line and has only the all-ones fixed line in the ambient permutation representation. This establishes the normal and permits the graph representation by the implicit function theorem. The invariant Hessian on the traceless plane is a scalar multiple of its Euclidean inner product. The factor of three in \(c_{\rm crit}=-b/(3a)\) and the factor of \(\|h\|^2\) in the response agree with the stated physical coupling coordinates. None of this proves differentiability of the true Ising critical set.

The smooth arbitrary-curvature and Lipschitz cusp examples have the stated local monotonicity range. They demonstrate what symmetry and monotonicity alone cannot supply; they are not Ising counterexamples. The finite-observable level sets are analytic by the finite partition function and the stated nonzero thermal derivative. Their different curvatures in the cube calculation therefore expose a real ambiguity in a proposed calibration rule, rather than in the exact response formula.

## Tensor and improvement

The off-diagonal rank obstruction uses a single-axis reflection, which acts trivially on undirected nearest-neighbor axis couplings and changes the sign of the corresponding shear basis vector. It therefore kills each of the three off-diagonal derivative directions. The remaining permutation-equivariant linear map is exactly trace plus traceless diagonal scaling. This argument is restricted to the stated three-coupling metric map. The two branches exhibit different valid shear probes in the same zero-source Ising model; neither has been identified as the continuum stress. Their uniform sums differ by an integration-by-parts sign, so their signs should not be silently equated.

The scalar descendant examples, the divergence-free improvement, and its nonzero trace follow from commuting lattice differences. The proof correctly retains possible free-boundary terms. Both displayed quartic harmonic families are harmonic in three dimensions and carry the same cubic representations as the spin-two probes. Thus cubic projection by itself does not identify spin, dimension, or normalization.

## Bond fluctuation and non-tightness

The variance estimate is especially robust: successive conditioning on the two sublattices contributes one conditional spin-variance factor each and counts every bond once. It works for arbitrary signs of the source coefficients. For the characteristic bound, the first conditioning bounds the modulus by an exponential of a sum of local squares. Selecting one of the 27 residue classes guarantees disjoint neighbor sets and retains at least a twenty-seventh of the deterministic squared coefficient mass. Conditioning on the opposite sublattice then permits factorization, and the convex secant bound has the correct direction. All constants are independent of volume and mesh.

The final contradiction uses continuity of a probability characteristic function at zero, not divergence of variance alone. Arbitrary deterministic centering only changes its phase. The scope restriction to bounded source coefficients and diverging squared coefficient mass is necessary and is stated. This is a theorem about raw bond variables, not a theorem excluding contact-renormalized Schwinger insertions or the spin field itself.

## DLR score and continuum bridge

The conditional binary integration-by-parts formula and its division by the nonzero conditional variance are exact. The point-tuple response must evaluate shifted coincident lattice tuples by their spin-product definition; this clarification was requested and added. For disjoint smear supports the discrete product rule has no multiple-use term; overlapping supports require the contact correction noted in the manuscript.

The four-spin coefficient in the global DLR score is \(\cosh^2(2\beta)\sinh^2(2\beta)/4\). The all-neighbor term has a different parity pattern, and the mixed-parity four-site set has a unique possible star center, so the nonzero coefficient cannot cancel through another translate. A finite-range translation-covariant divergence sums to zero on a sufficiently large torus. This proves the stated finite-lattice obstruction. The score itself and the general orbit method were already present in read-only neighboring work; the manuscript records that attribution rather than presenting them as first discoveries.

In the conditional Ward bridge, the signs in the translation contact, trace contact, and conformal generator agree. The tail condition is strong enough for the quadratic growth of a special-conformal generator: its cutoff error is bounded by \(R\) times the shell integral. It is an unproved extra estimate, not a consequence of clustering. The improvement coefficient \(1/(d-1)\) cancels \(\partial^2L\) in the trace with the chosen sign. The inversion factorization is correct; choosing an axis not parallel to any insertion avoids all intermediate poles. These implications close only the formal bridge once their analytic hypotheses hold.

## Reproducible check and correction

The reviewer reran `uv run python check/anisotropic_response.py` and `uv run python check/ward_bridge.py`. All assertions passed using exact rational arithmetic. The former independently expands partition-function ratios to second order, checks both scalar level-set curvatures and the cubic selection rule. The latter checks the nonzero local and translation-orbit coefficients, a signed bond variance bound, two nontrivial DLR pairings, and rational instances of the inversion factorization. These finite checks support the algebra; none is a critical-temperature calculation or a scaling extrapolation.

The latest author list and version for the Meneses et al. reference were corrected to include Joao Penedones, and the shifted-tuple domain was clarified. No further mathematical correction was required. The unit's main target remains unproved: no fixed power exponent, full field limit, stress limit, non-Gaussian law, or special-conformal covariance follows unconditionally from this batch.
