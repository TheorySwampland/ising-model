# Auxiliary-parameter response handoff

Unit Ising 3.3.10, batch 09. Author root / Lacia.
Main: [auxiliary-parameter-response.md](../work/auxiliary-parameter-response.md).
Initial frozen body: 537 lines / 20939 bytes;
Git blob febf60dd11e910f88c0c874d4745694b4ce95e7a.
Nonauthor reviewer: /root/spin_drift; the complete
[review](../work/review-auxiliary-parameter-response.md) passed without
mathematical correction (review blob
99bd36ecd623761c4b69130d4604b44ea84841cc).
The author read it in full and updated only the main's approval status.
No numerical or old finite checker was run.

## New interface

All original spin data, the fixed pure-power field and actual Q0 stay
the same. Only the exact lift's diagonal parameter varies.

- AP5–AP8 give the exact positive scalar integral and uniform
  \(k_\lambda=e^{-\lambda/2}/\sqrt{2\pi\lambda}\) bounds.
  Scalar high-SNR asymptotics are classical and explicitly credited.
- AP11–AP14 prove the needed infinite inverse/source bounds uniformly
  in \(\lambda\), replacing the earlier fixed-parameter constants.
- AP18 pays the complete nonlinear error
  \(N_\lambda=(\sigma-\tanh\phi)^TK\phi\) in conditional absolute mean
  by \(C\sqrt\lambda e^{-\lambda/2}a^{-4}\).
  AP19 retains the full first Gaussian and centered quadratic score.
- AP22 is an exact conditional Gaussian cylinder identity with ordered
  second derivatives. No Gaussian heat average is deleted at this step.
- AP24 allows arbitrary bounded original-spin records in the physical
  deconvolved characteristic bridge. A logarithmic parameter
  \(\lambda_*+\gamma\log(1/a)\), \(\gamma>8\), suffices.
- AP27 explicitly pays the heat average multiplied by the large raw
  coefficients. With \(\lambda_*+a^{-2}\), it gives the physical
  \(C_b^2\) cylinder Ward *interface*, no (M), arbitrary \(|H_a|\le1\),
  with error \(O(\sqrt a+a^{2-2\Delta})\).
- AP29 shows that the minimal SS original-spin process with either
  parameter choice freezes in complete spin-path total variation,
  uniformly over initial laws and every fixed horizon. The full
  auxiliary score retains its first Gaussian transport contraction.

## Remaining input and source

Neither side of the physical Ward interface is proved to vanish.
The common finite nonzero \(Z_T\) and signed SCT shell remain.
The projected score \(A_0\) is not the full auxiliary score;
its vanishing activity cannot identify a finite conformal flow.
Fixed-parameter ordinary-variance lower bounds are not asserted
uniform under these choices.

Full own SS and CG were read; CW1–17 and CW24–29, plus GC sections
0–1, were read in the precise scope stated in the main.
Root read the primary Alvarado–Brännström–Agrell–Koch paper's
Theorem 2, constant (14), and Appendix B for scalar provenance.
The proof here rederives every binary bound needed and adopts no
external critical input. Several peer reports were screened by root
at the batch baseline; none is a premise of AP.

The scalar integral/freezing candidate was shared with spin_drift
before that agent's full review; this is disclosed rather than
described as a blind audit.

