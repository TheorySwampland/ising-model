# Review of thermal localization on a finite grid

Date: 2026-10-06. Independent review of the complete [thermal-grid theorem](thermal-grid-localization.md), equations (1)–(21). **Verdict: pass.** The stated total-variation reconstruction theorem follows under the critical upper power bound alone. The proof requires neither a Gaussian spin limit nor a correlation inequality in a state with signed boundary fields.

## Dependency and conditional variance

The exponential and stochastic-tail inputs are the upper-bound-only portions of [native energy independence](native-energy-independence.md): the compact energy exponential estimate and the weighted estimate and tail bound in (24)–(29). The Gaussian independence conclusion of that note is not an input. Reducing the signed parameter interval to control the exponential at \(2\lambda\) is explicit in (4). For nonnegative profiles, the all-fixed-strength negative exponential estimate supplies each compact weakening interval, eventually within the ferromagnetic coupling range. The density in (3) retains the original critical centering and is the actual free-exhaustion perturbation.

The finite grid in (6) contains every relevant cell's complete nearest-neighbor boundary. It also contains the endpoints of each selected grid-grid bond. A nearest-neighbor edge with a nongrid endpoint belongs to one open cell; no such edge joins different open cells. The padding by \(2\ell\) covers all faces even when the macroscopic support boundary cuts through a cell.

The independence assertion uses the correct infinite-state argument. Apply DLR to the finite union of selected cell interiors. Its conditional kernel given the full exterior is a product depending only on boundary spins already in the finite observed set. Taking conditional expectation onto that observed set preserves the product kernel. Each cell energy may depend on its boundary spins, which are fixed under this conditioning. The remaining grid-grid contribution is measurable with respect to the observed set. This proves the equality in (7).

The subsequent inequality in (7) is unconditional total variance for each cell observable. It is valid with either sign of the coefficients and with arbitrary observed boundary colors. The proof does not assert Lebowitz domination after conditioning.

In the original critical state, Lebowitz and the spin envelope give the bond covariance bound (8), including coincident or nearby endpoints after a fixed enlargement of the constant. Each cell has bounded bond multiplicity and diameter \(O(\ell)\), so the row sum is bounded by
\[
 C\sum_{r\le C\ell}(1+r)^{2-2p}
 \le C\ell^{3-2p}.
\]
Schur's inequality then gives (9) for arbitrary real coefficients. Every selected nongrid bond is counted once. Consequently,
\[
 \chi_N^{-2}\ell^{3-2p}\sum_e b_{N,e}^2
 \le C_{L,B}(\ell/N)^{3-2p},
\]
which checks both the normalization and the exponent in (10). The estimate requires no positive lower variance for the energy.

## Likelihood and reconstruction

The kernel in (11) is the critical conditional law on the full spin configuration. It depends only on the observed set and the original state, so the same kernel works for every profile and thermal parameter in the class. Applying it to the actual perturbed grid marginal gives precisely
\[
 \frac{E_c[e^{\lambda E_N}\mid \sigma_T]}
      {E_c e^{\lambda E_N}}\,dP_c.
\]
Replacing this numerator by the exponential of the conditional mean would give a different law; the draft correctly retains the full conditional exponential.

The total-variation estimate (12) has the correct normalization for \(\mathrm{TV}=\sup_A\). Subtracting \(e^{\lambda m}\), conditional \(L^1\) contraction bounds the full density difference by twice its difference from this intermediate variable. The factor \(1/2\) in total variation cancels that two. The displayed exponential difference inequality, Cauchy--Schwarz, and
\[
 E e^{2\lambda m}\le E e^{2\lambda E}
\]
then prove the claimed coefficient \(2|\lambda|\). This coefficient is sufficient; no optimal constant is needed. Centering gives \(Z\ge1\), and the uniform exponential bound at \(2\lambda\) completes (13).

The identity (14) also passes. The original and reconstructed laws have exactly the same grid marginal. Disintegrating their density difference over that marginal gives the average of their conditional total variations, with the averaging measure equal to the actual perturbed grid law. Thus the theorem controls the entire conditional configuration law. It does not merely control selected observables, and it does not compare the perturbed grid marginal with the critical grid marginal.

Uniformity over the bounded profile class is preserved throughout: the grid, reconstruction kernel, covariance constant, and admissible signed exponential interval depend only on the stated common bounds. The interpretation as asymptotic sufficiency for this family is therefore justified.

## Finite observation and spatial tail

Counting coordinate planes in the padded box gives \(C_LN^3/\ell\) observed spins for integer \(2\le\ell\le N\). If \(\ell_N=\lfloor N/L_N\rfloor\) and \(L_N\to\infty\), \(L_N=o(N)\), then eventually \(\ell_N\ge2\), \(N/\ell_N\le2L_N\), and \(\ell_N/N\le L_N^{-1}\). These establish both bounds in (15). A subpolynomial choice gives \(N^{2+o(1)}\) observations and vanishing total-variation error.

For the decaying class (16), the full fixed-\(N\) interaction is absolutely summable. Its energy, exponential likelihood, and perturbed free state are therefore well-defined by the previously justified cutoff passage. The extra unit of padding in (18) includes the second endpoint of every retained anchored bond.

The first inequality in (10) has no dependence on the truncation-box radius. Applying it to \(b_N^{(R)}\) and using the original weighted square sum \(\sum_e b_{N,e}^2\le C_{B,m}N^3\) gives the claimed bound uniformly in \(R\). Moreover,
\[
 \|(I-\Pi_T)(E_N-E_N^{(R)})\|_2
 \le \|E_N-E_N^{(R)}\|_2.
\]
This projection contraction proves (19) with one stochastic-tail error, with no extra radius or volume factor.

The reconstruction in (20) continues to use the full original likelihood. Only the residual estimate is proved through truncation. The weighted exponential estimate therefore applies directly to (12), proving (20) for the stated signed and weakening ranges. The count \(CR^3N^3/\ell\), and the explicit \(O(N^2\log^4(2+N))\) choice, are correct. Both the mesh error and the stochastic tail then vanish. No infinite grid or deterministic, nonuniform-in-\(N\) energy-tail estimate is used.

## Scope

Equation (21) retains the variance of the grid conditional mean. The theorem gives no reason for that term to vanish. Its conclusion is a finite microscopic reconstruction of the thermal experiment; it neither identifies the grid likelihood with continuum traces nor proves energy vanishing, unchanged spin marginals, a positive macroscopic thermal response, or Gaussian exclusion. The strict range \(2p<3\) supplies the positive decay exponent in the grid error.

The complete draft is consistent with these limits. An additional independent audit of the conditional-variance, exponential-integrability, and total-variation arguments agrees with this review.
