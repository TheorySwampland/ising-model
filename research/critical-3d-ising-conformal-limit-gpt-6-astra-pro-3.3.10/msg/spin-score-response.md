# Batch08 handoff: original-spin score and positive local response

Main proof: [spin-score-response.md](../work/spin-score-response.md).

At fixed baseline 6f6cab3242b246bdbd5736f7a11e0d06b87800ae,
the full unit entry, input problem/README and current open-estimate
§13 were read, followed by the CW/AC/GS interfaces recorded in the
main proof. No other unit was edited and no publication was attempted.

## New results

1. SS3–SS15 give the exact zero-Gaussian component
   \(A_0=E[\mathcal A_K\mid\sigma]\), its radius-two formula, and
   \(a_x=q_x(\sigma_x-\tanh h_x)\) with \(q_x\) independent of
   \(\sigma_x\). The actual diagonal coefficient is
   \(d_x=(3\beta/2-\kappa\lambda)\omega_{a,x}=O(1)\).
2. SS16–SS23 give exact original-spin flip integration by parts and
   the unpunctured \(\tan(b_af_x)\) identity. The complete first-spin-jet
   error is \(O(|b_a|^3a^{-4})=O(a^{5-3\Delta})\), with no (M).
   A multiplier must be flip invariant on active sites or pay SS23.
3. SS25–SS32 construct nonnegative finite-support local flip rates
   \(c_x=(|q_x|-\sigma_xq_x)(1-\sigma_xt_x)/2\) with
   \(\mathscr L_\mu^*\mathbf1=A_0\). The fixed-time field martingale
   has squared maximal norm \(O(Tb_a^2a^{-4})\to0\), for any initial
   law. SS32a–SS32b give the same vanishing pointwise product-rule
   defect and smooth field-cylinder chain-rule remainder. The remaining
   drift and changed-law comparison are unproved.
4. SS33–SS37 explicitly identify the centered original-spin contacts
   that cancel between the spin source jet and the first conditional
   Gaussian jet. The transport sign agrees with CW. The complete
   Gaussian remainder remains the parallel manuscript's responsibility.

## Scope and review targets

- Check the scalar Bayesian factorization and the exact factor \(1/2\)
  in SS16; the Gaussian marginal variance is \(\lambda\).
- Check that SS18 retains the unpunctured phase and that arbitrary
  \(H\) produces exactly the additional term SS23.
- Check the DLR adjoint sign in SS27, actual positivity of SS25,
  and the reversible compensation in SS29.
- Check that the finite-time bracket estimate controls only the
  martingale, and that SS32a–SS32b give only an operator chain-rule
  remainder, with no drift or conformal-flow inference.
- Check SS35 algebra and conditional centering in SS34.

No new numerical checker was run: all assertions are finite exact
identities, pathwise bounds, or elementary conditional estimates with
their full proofs included. Existing checkers were not rerun.
The physical Ward amplitude and full SCT shell estimate are untouched
as unresolved estimates.

## Independent review and author readback

The complete nonauthor review is
[review-spin-score-response.md](../work/review-spin-score-response.md).
Reviewer shell_phase independently checked all SS1–SS38 and the added
SS32a–SS32b against main-proof blob
841733f05350ab9e1ead31d0ed7c121534111ec4.
The result is **full PASS with no mathematical changes**.
The reviewer separately recomputed the Bayesian factorization, exact
unpunctured phase, record correction, positive-rate adjoint, pathwise
martingale budget, cylinder Taylor remainder, and first-Gaussian contact
reassembly. Root also read the complete main proof and checked its core
identities.

The author has read the entire review, blob
606d35d064819c49f39f2c326f86582ae79d65f9, and accepts its approval and
scope limits. No main-proof modification followed that review, so its
audited mathematical source remains exactly
841733f05350ab9e1ead31d0ed7c121534111ec4.
SS32a–SS32b were suggested by root and proved in the main manuscript;
they identify only the vanishing chain-rule defect, not the limiting
drift.
