# Extreme mask boundary review

Research date: 2026-10-08. **Verdict: PASS.** The research lead read and independently reconstructed the complete actual [source](extreme-mask-boundary.md), equations (1)–(23), including all constants, normalization factors, probability bounds, and limiting regimes. The reviewer assigned the endpoint question but did not develop these arguments. No correction remains; no numerical scan or previously completed verification was rerun.

## Physical boundary comparison

The block state and homogeneous softened state have the same interior coupling. Raising only the two exterior half-lines is an admissible allocation-field interpolation. Allocation order supplies the sign, and the critical energy bound supplies the inverse-square upper estimate. Summing its two boundary tails gives \(2\sum_{r\ge1}\min(n,r)/r^2\le2L_n\), which verifies the constants in (3).

The physical source coefficient is \(2\beta\), so differentiating the finite insertion and accepted pressure gives \(0\le B_n'\le16\beta^2\theta K^2L_n\). Integration proves (5). At the midpoint, the exact mask identity gives \(-\log A_n-\rho n=B_n(1/2)\), and the squared-parameter difference is \(3/4\), producing the coefficient six in (6). No midpoint bulk pressure is confused with the full-interval boundary cost.

The exterior interpolation is first finite; canonical local convergence and its uniform summable tail identify the infinite stationary endpoint. This does not posit an infinite exponential density between homogeneous line states.

## Fugacity identity

For each \(X=\pm1\),
\(e^{2\beta X}+z=D(z)e^{2\beta\theta(z)X}\)
holds exactly. The derivative of \(\theta\) is \(-s/(2\beta D^2)\), and its values stay in the admissible interval. Thus (9) is the exact sum of the full-strength geometric masks. Its logarithmic ratio relative to the actual full interval equals \(B_n(1)-B_n(\theta(z))\).

Since \(D^2\ge1\), the estimate \(1-\theta^2\le sz/\beta\) yields (10) with coefficient \(8\beta sK^2\). Equation (11) follows throughout \(z_n\log(n+1)\to0\), retaining the exact pressure and the actual \(H_n\). No finite limit for \(c_n\) is required or inferred.

## Conditional hole law

The exact joint law has spin marginal \(\nu_{n,\theta(z)}\). Conditional holes are independent and their probability is the affine function in (13). The full-shift field exchange gives \(q=c-sa\), with the established strict elementary cost ensuring \(0<q<1\).

The difference between \(a\) and the block energy mean splits into the homogeneous parameter change and the two boundary tails. This proves (15). The pointwise error between \(\pi_z(X)\) and \(ze^{-2\beta X}\) is at most \(z^2e^{4\beta}\). Together with the physical covariance sum, this gives the mean and variance estimates (16), including \(D_*=e^{4\beta}+s^2\chi_*\).

The Poisson comparison in (17) retains all three errors. A Bernoulli variable of mean \(p\) differs from \(\operatorname{Pois}(p)\) in total variation by \(p(1-e^{-p})\le p^2\). The Poisson probability vector has second derivative of \(\ell^1\) norm at most four, so Taylor expansion and cancellation of the centered intensity's first moment give mixed-Poisson error at most \(\operatorname{Var}\Lambda_n\). Finally, changing a Poisson mean costs at most its absolute change. These produce the exact coefficient \(2D_*\) in (17).

Equation (18) follows with \(z=\lambda/n\). Both error terms vanish for \(\lambda_n=o(\sqrt n)\), including a varying Poisson mean. This is a statement about the partition-weighted hole law, not the independent prior mask law.

## Normalization and extreme occupancy

Differentiating the exact pressure gives \(g'(0)=q\). The numerator of \(g'(z)-q\) is
\(s[a-m(\theta(z))]+z-q(2cz+z^2)\).
For \(0\le z\le1\), its absolute value is at most \((s^2\chi_*+2c+2)z\), proving the claimed \(C_g\). Integration and the boundary estimate give (19), hence (20) throughout the stated mesoscopic window.

The fixed-hole identity divides the actual probability of \(r\) holes by that of zero holes, then by \(n^{-r}\binom nr\). At \(z=1/n\), the limiting zero mass is \(e^{-q}>0\), so the quantitative Poisson bound permits division. The resulting factor is \(q^r\), with error \(O_r(\log(n+1)/n)\). It concerns the average over all masks with \(r\) holes and retains the exact full interval in the denominator.

For the larger diverging-hole regime, conditional total variance gives
\(\operatorname{Var}K_n\le nz_ne^{2\beta}+s^2\chi_*nz_n^2\).
Together with the mean estimate this proves (22). The binary run-count identity for actual kinks, including exterior transitions, is valid also for the empty and full masks. Adjacent-hole pairs have mean at most \(nz_n^2e^{4\beta}\), proving (23). The example \(z_n=\log^{-2}(n+1)\) uses the exact pressure in (11); the source correctly does not extend the linear-pressure or Poisson window to that scale.

The new endpoint normalization is quantitative and applies to actual critical finite geometries. It does not decide convergence or divergence of the isolated interval self-cost, furnish a universal corner factor, or establish a dense continuum defect theory.

## Canonical promotion review

**PASS.** A separate reviewer who did not develop the extreme-mask argument read the complete actual [canonical note](../work/extreme-mask-boundary.md), all fifteen numbered equations and their proofs, this source review, and the corresponding exact [source manuscript](extreme-mask-boundary.md). Only the two new continuation paragraphs in [dense-mask-normalization.md](../work/dense-mask-normalization.md) and [dilute-kink-normalization.md](../work/dilute-kink-normalization.md) were inspected in those existing notes. No mathematical claim was added or lost in the condensation.

The source-to-canonical correspondence is complete:

| Canonical equation | Source equation | Preserved content |
| --- | --- | --- |
| (1)–(3) | (1)–(6) | Physical block, pressure-subtracted boundary cost, exterior comparison, and boundary derivative |
| (4)–(8) | (7)–(11) | Exact fugacity sum, actual pressure, and endpoint normalization |
| (9)–(12) | (12)–(18) | Conditional hole law, intensity bounds, and quantitative Poisson comparison |
| (13)–(14) | (19)–(21) | Linear-pressure window and uniform fixed-hole deletion average |
| (15) and following proof | (22)–(23) | Diverging holes and actual kink count |

The canonical boundary comparison retains parameter zero on both exterior half-lines and uses allocation order only in its valid folded physical family. The source factor remains \(2\beta\). The constants \(8\beta\theta K^2L_n\), \(16\beta^2\theta K^2L_n\), and \(8\beta^2K^2(v^2-u^2)L_n\) have not changed, and the midpoint comparison retains its coefficient six. The finite exterior interpolation, canonical passage, and one-sided endpoint derivatives remain explicit. The pressure identity \(p(1)=0\) is still the actual canonical translation identity, without an assertion for arbitrary finite-width geometries.

The fugacity representation retains every full-strength mask and the original complete exterior sign field. Its exact pressures \(g\) and \(\psi\), prior normalization \((1+z)^n\), and actual full-interval denominator \(H_n\) are preserved. The logarithmic ratio in (7) is bounded by \(8\beta sK^2zL_n\), with the same nonnegative sign. Thus the window \(z_n\log(n+1)\to0\) recovers the boundary self-cost without assuming a limit for that cost. The softened parameter is an exact representation of the mask sum, not a change in the individual summands.

The conditional hole probabilities and their affine coefficient retain \(D(z)^2\). The intensity mean and variance bounds keep \(D_*=e^{4\beta}+s^2\chi_*\), the coefficient \(8\beta sK^2\), and all three Poisson comparison errors. The condensed proof still explains conditional independent coupling, the mixed-Poisson variance error, and the final mean shift. The rate at fixed \(\lambda\) remains \(O_\lambda(\log(n+1)/n)\), and the varying-mean regime remains \(\lambda_n=o(\sqrt n)\). These are statements under the partition-weighted joint law, not the independent prior mask law.

The linear-pressure estimate retains \(0\le z\le1\) and \(C_g=s^2\chi_*+2c+2\). The fixed-hole statement retains a fixed integer \(r\), the uniform average over all \(r\)-hole sets, the exact denominator \(H_n\), and division by a probability converging to \(e^{-q}>0\). Its error is unchanged. The growing-hole proof keeps both conditions \(z_n\to0\), \(nz_n\to\infty\), the conditional variance estimate, and the adjacent-hole correction in the run-count identity, including exterior transitions. The example \(z_n=\log^{-2}(n+1)\) uses the exact pressure and is explicitly outside the claimed Poisson and linear-pressure window. No additional rate or fluctuation law is inferred there.

One pointer wording clarification was requested and made by the author: the dense-mask continuation now says “the uniform fixed-\(r\) deletion average” before the \(q^r\) formula. The exact saved final diff was read back. This prevents interpreting the theorem as a ratio for one prescribed set of hole locations. That paragraph retains the endpoint fugacity condition, the exact bulk subtraction, and \(H_n\). The dilute continuation likewise retains the actual straight unit shift and the same isolated self-cost; its diverging-hole statement is an allowed regime, not a claim that every vanishing fugacity produces diverging holes.

Both pointers and the canonical note leave finiteness or divergence of the large-length self-cost, a universal corner factor, and dense continuum normalization open. No correction remains. Only this promotion-review section was written by this reviewer; no author file, shared navigation, commit, old proof, verifier, or numerical scan was changed or rerun.
