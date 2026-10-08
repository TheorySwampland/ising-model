# A vanishing thermal weakening away from the four sources

Research date: 2026-10-08. The full proof is [fourth-monotone-response.md](../work/fourth-monotone-response.md). This is an actual relative response estimate for four unchanged nonnegative smooth profiles with pairwise disjoint supports.

Choose a fixed bounded cubical collar separating the first support from the other three, with positive distance from every support. Let \(W_R\) be its \(O(R^3)\) lattice edges. Weaken only those couplings from \(\beta_c\) to \(\beta_c-s\), keeping the critical couplings elsewhere and keeping all four source weights fixed. If \(Q_R(s)\) is the resulting mixed fourth deficit, then

\[
\boxed{
\frac{Q_R(s)}{Q_R(0)}
\le \min\{1,CR^8e^{-\gamma R\mathfrak m(s)}\},
\qquad
\mathfrak m(s)=\inf_{x\ne0}
\frac{-\log G_{\beta_c-s}(0,x)}{\|x\|_1}>0.
}
\]

The homogeneous subcritical exponential bound is the directly checked [Duminil-Copin–Tassion Theorem 2.1(3), printed p. 9](https://www.ihes.fr/~duminil/publi/sharpness%20perco%20Ising.pdf). A finite GHS concavity argument bounds a fully wired softened ball by \(CR^2e^{-cR\mathfrak m(s)}\). Conditioning the FK edges outside such balls permits arbitrary critical exterior wiring, including wiring between opposite sides of the shell. A union over \(O(R^2)\) mid-surface sites bounds cross-shell two-point correlations. Retaining one pair covariance in the source-star lower bound cancels the denominator before the final \(R^8\) estimate.

Since every \(\mathfrak m(s)>0\) for fixed \(s>0\), the canonical note constructs a deterministic nonincreasing \(s_R\downarrow0\) with

\[
\frac{Q_R(s_R)}{Q_R(0)}\le CR^{-4}.
\]

The newly proved [fourth-deficit monotonicity](../work/signed-energy-product.md) makes the shell response
\(\mathcal R_R(s)=-Q_R'(s)\) nonnegative. Therefore

\[
\int_0^{s_R}\mathcal R_R(s)\,ds
\ge(1-CR^{-4})Q_R(0),
\qquad
\int_0^{s_R}\frac{\mathcal R_R(s)}{Q_R(s)}\,ds
\ge4\log R-\log C.
\]

Some intermediate response obeys
\(\mathcal R_R(t_R)/Q_R(0)\ge(1-CR^{-4})/s_R\to\infty\).
All statements use the actual perturbed Gibbs state and the four original source sums. At fixed \(R\), finite local tilting and critical uniqueness justify differentiation and outer-volume passage.

This establishes almost-total relative loss from a vanishing thermal perturbation in a fixed compact source-excluding region. It uses no current Hölder transport. The sharpness input supplies no explicit power for \(s_R\); the large derivative is not proved at \(s=0\), and no positive limiting fourth amplitude follows. The separate [clock-response theorem](../work/clock-response-comparison.md) gives a positive lower budget along this path, but lower-bounding its response products in the changing backgrounds remains additional work.

The independently audited [critical-contact comparison](fourth-monotone-contact.md) converts this loss into an estimate in the **original critical state**. With \(N_R=|K\cap V(W_R)|\), \(\kappa_R=-\log(1-s_R/\beta_c)\), and \(A_c=6\beta_c\coth\beta_c\), it proves

\[
\mathbb E_{\nu_{R,\mathrm{crit}}}e^{-A_c\kappa_RN_R}
\le CR^{-4},
\qquad
\nu_{R,\mathrm{crit}}
\left(N_R\le\frac{2\log R}{A_c\kappa_R}\right)\le CR^{-2}.
\]

The finite component reweighting, partition-ratio comparison, and parity-conditioned multiplicity calculation passed a separate [written review](fourth-monotone-contact-review.md). The resulting contact scale has no proved comparison with the already known deterministic linear scale \(R\); no superlinear claim is made.

The full canonical proof passed the root's independent reading and the [written actual-manuscript review](fourth-monotone-response-review.md), including the wired-ball comparison, all four normalizations, the deterministic weakening sequence, and the limit order. No numerical scan or simulation was used.
