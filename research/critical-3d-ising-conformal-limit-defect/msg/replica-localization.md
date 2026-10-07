# Spatial folding handoff

Full proof: [work/replica-localization.md](../work/replica-localization.md). No commits were made.

The actual straight critical twist now has the product bound

\[
0\le C(n)\le v^2[G_c(0,0,n)^2+G_c(0,1,n)^2]
\le2K_{\rm IR}^2v^2/n^2,
\qquad v=\sinh(2\beta_c)/q.
\]

This proves a finite first inverse-gap moment \(\sum_{n\ge0}C(n)\le v^2(1/2+\pi^2K_{\rm IR}^2/3)\), a finite two-sided vector susceptibility, a quadratic spectral-tail bound \(\rho([1-\varepsilon,1])\le32K_{\rm IR}^2v^2\varepsilon^2\), fractional inverse-gap moments below order two, and \(O(N^{-1})\) variance of the line average.

The normalization loss is removed by a model-specific exact fold. Reflect across \(x=1/2\), and gauge the right half by \(\gamma_y=+1\) below the cut and \(-1\) above. Both spatial halves become identical ferromagnets; only on-site interlayer couplings \(\beta_c\gamma_y\) remain signed. With \(s=(\sigma+\tau)/2\), \(d=(\sigma-\tau)/2\), the allocation law has weight \(Z_{S,2\beta}Z_{S^c,2\beta}e^{2\sum h_a1_S(a)}\). The partition factors satisfy the ferromagnetic lattice condition, and the arbitrary signed site factor is modular. Thus allocation FKG holds.

The vector is exactly \(V_x=v(s_p d_q+d_p s_q)\). Cross-color FKG gives a product bound for its four terms. Grouping them with \(\mathbb E(ss)+\mathbb E(dd)=\mathbb E(\sigma\sigma)\) yields the two original-temperature propagators. Finite-free signed raw-moment domination then bounds each by \(G_c\), and uniqueness passes the result to the actual infinite line.

This differs essentially from the failed independent-replica allocation of the full signed model: here the induced color models are ferromagnetic, and frustration enters only a modular allocation field. The theorem applies to the straight geometric vector, not arbitrary signed energy covariances.

The explicit planar corollary (19)–(21) also covers arbitrary finite branch patches in the reflection plane. For mirrored intrahalf bonds representing opposite normal bulges of a planar closed line, let \(\mathcal N_e=(Q_{e,\rm L}-Q_{e,\rm R})/(2q_e)\), with the local common reflection mean \(q_e\). Then \(\mu_\Sigma(\mathcal N_e\mathcal N_f)\ge0\) and is bounded by \(\sinh^2(2\beta_c)/(q_eq_f)\) times the two cross products of \(G_c\), uniformly in the patch. A three-dimensional coordinate example identifies the actual plaquette moves and distinguishes an attached bulge from adding a disjoint small loop. The theorem controls the signed combination of normalized ratios, not a single mixed logarithm.

The two independent reviewers `graphical_estimate/ginibre_product` and `graphical_estimate/even_fk_audit` checked the fold, FKG mechanism, coefficient interface, and volume limit. The expected \(n^{-4}\) displacement behavior, its nonzero amplitude, operator matching, and the original bulk non-Gaussian conformal limit remain unproved.
