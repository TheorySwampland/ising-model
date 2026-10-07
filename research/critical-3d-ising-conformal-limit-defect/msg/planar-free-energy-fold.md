# Planar free-energy follow-up

Full note: [work/planar-free-energy-fold.md](../work/planar-free-energy-fold.md). No new perimeter or \(N\log N\) upper bound was obtained for the full homogeneous critical model. No commit was made.

The exact model nevertheless has additional proved structure:

* Folding gives \(F(S)+F(T)\ge F(S\cup T)+F(S\cap T)\), and finite-interface complement symmetry. Infinite complements are not assigned a free energy.
* Rectangular costs are discretely concave and nondecreasing in each side length. Their long-strip pressure \(\tau(M)=\inf_NF(N,M)/N\) exists, is positive, and satisfies \(\tau(M)/M\to0\), without a width-uniform upper bound.
* The paired plane-gauge integrand is pointwise nonnegative. The existing even boundary lemma improves the depth bound to \(F(S)\le2\beta_c\sum_{p\in S}m_c(d_S(p)-1)\); this improves a constant, not the subarea growth order.

The principal new obstruction is decisive for one candidate route: the uniform comparison \(\operatorname{Cov}_h(\sigma_a\tau_a,\sigma_b\tau_b)\le C G_{H,J}(a,b)^2\), with the propagator of an uncoupled half-graph, is false for every finite graph-uniform \(C\). A chain of square cells at \(J=h=\operatorname{atanh}(1/10)<\beta_c\), with bounded compensating rung fields, has ratio \(\alpha^N\), \(\alpha>1\). Its exact proof and cubic weakened embedding are in [overlap-cactus-obstruction.md](overlap-cactus-obstruction.md). The original full homogeneous half-space and the comparison using full \(G_c\) remain outside that counterexample.

The reason this matters is precise: the successful vector theorem controls the layer-exchange-odd bond difference. Planar free-energy interpolation differentiates the rung field instead, producing the allocation variable \(\sigma\tau\). FKG gives positive covariance in that channel, but it does not supply the opposite-sign factorization used for the vector. The cactus calculation rules out repairing that gap with an unrestricted independent-half comparison.

Independent review covered the exact-model consequences and the cactus algebra. The note also gives an explicit abstract submodular cost with super-perimeter square growth, showing why the structural identities alone do not yield the desired rate. Further work must exploit the full homogeneous geometry or another response identity.
