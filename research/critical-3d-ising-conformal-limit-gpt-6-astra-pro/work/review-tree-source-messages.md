# Self-review: source-bearing branch messages

Date: 2026-10-02. The bridge density is normalized relative to the two disconnected component measures. Zero field makes the normalization of (1+t sigma_L sigma_R) equal to one for each replica. This would need modification under a boundary condition with nonzero root magnetization.

Simultaneous reversal of both replicas, which preserves every overlap observation, removes exactly the odd-parity terms used in the derivation. The cross-source terms include both a_L a_R and b_L b_R. The root in the displayed recursion stays on the left; a root change preserves likelihood and the h response but not necessarily the other messages.

The positive sector update was implemented independently of the normalized formulas and compared to the same direct target-mass tables. Its cone is a sectorwise second-moment PSD constraint. All polynomial coefficients are nonnegative for t in [0,1], and B/A lies in [0,1] where A is nonzero. The written theorem retains finite couplings t<1 and does not take a strong-coupling limit through impossible observation events.

The fixed-output operation count is linear on a tree. This does not bound the number of outcomes, exact rational bit complexity, or the cost of averaging all masks. The direct checker uses exhaustive enumeration only on finite small models. The claimed uniform information inequality is not assumed in those checks.

Both all-source trees with multiple junctions and a cyclic component joined by a genuine bridge were checked. The latter does not validate replacing a non-bridge cubic-lattice edge by independent components. A one-edge example also rejects induction on the scalar component information alone.

There were 5,952 normalized and 5,952 positive-sector table comparisons, 64 root checks, and 243 cyclic-block bridge checks, all in exact Fraction arithmetic. The remaining issue is a depth-uniform averaged bound for the quadratic-over-linear information functional, not the algebraic closure. This is self-review, not independent-agent or formal certification.
