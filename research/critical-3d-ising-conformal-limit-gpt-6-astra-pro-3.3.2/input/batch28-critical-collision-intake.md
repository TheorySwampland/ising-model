# Read-only intake: the actual critical collision occupation budget

Unit **Ising 3.3.2**, batch28. This intake records the owner's complete reading of the 3.3.1 canonical main at **995e3259167d8cbda3e8b6b28ae0d73178d0737a**. Other-unit files were not changed. The result belongs to its stated original law and source class; it is not replaced by the new deterministic four-profile certificate or by an augmented/native comparison.

## Exact source and reading scope

Source: [critical-collision-occupation-budget.md](https://github.com/TheorySwampland/ising-model/blob/995e3259167d8cbda3e8b6b28ae0d73178d0737a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/critical-collision-occupation-budget.md).

Its full content has **12855 bytes /382 lines**, Git blob **c63824888ac55f4063728e43da1e10a592d3295f**, SHA-256 **7c41d07541d86e864e59c92872ba75f2538e3f90132b910a8f10ebecf20f87d9**.

The owner read the complete main and reconstructed its finite occupation identity, stronger seed, bubble split and final quotient. The newly linked peer reviews and the upstream scalar source-comparison proof were not freshly read in full for this intake. The latter is an explicitly retained premise of the source's OC12 proof. This intake therefore does not claim an independent new proof of that whole upstream comparison chain.

## The law and the stronger budget

Fix one nonzero nonnegative compact smooth profile f, with a positive core, and its source \(f_R(x)=f(x/R)\). Work first in finite free outer boxes at the critical coupling. Put \(V_R=E M_R^2\), \(D_R=-\kappa_4(M_R)\), and condition the original two independently sourced currents on the actual physical collision of all four marked occurrences. This conditioning has probability \(D_R/(2V_R^2)\). Let \(C_{n,R}\) be the conditional expected number of vertices of their common complete occupied component in the specified positive core \(\Omega_R\).

Writing \(F_R(z)=E[M_R\sigma_z]\), \(L_R(z)=-\kappa_4(M_R,M_R,M_R,\sigma_z)\), and \(T_z\) for the corresponding unnormalized one-hub mass, CL supplies
\[
T_z\ge\tfrac12 F_R(z)L_R(z)\ge F_R(z)^4.
\]
The exact conditioned occupation identity is
\[
D_R C_{n,R}=2\sum_{z\in\Omega_R}T_z
\ge\sum_{z\in\Omega_R}F_R(z)L_R(z)
\ge2\sum_{z\in\Omega_R}F_R(z)^4.
\]
All source coordinates remain summed in the original self-source law. The scalar comparison premise transports the fourth deficit of f to a smaller nonnegative profile h inside its positive core. Positivity of the fourth kernel then gives a core sum of L at least a fixed multiple of \(D_R\). The critical potential on that core is comparable to \(\chi_R\). These steps prove the source's
\[
\liminf_{n\to\infty}C_{n,R}\ge c_f\chi_R.
\tag{CI1}
\]
The constants depend on the fixed source profiles and core. This is a liminf in the declared free-box order; no new infinite conditional event is required.

## Bubble comparison and the certificate limitation

Using the accepted infrared pointwise bound, split the truncated bubble at distance M. The inside contribution is at most \(CM\), while the exterior contribution is at most \(C\chi_R/M\), with fixed-window comparisons for \(\chi_{AR}\). Taking \(M\) of order \(\sqrt{\chi_R}\) gives
\[
\mathcal B_{AR}:=\sum_{|x|\le AR}G(0,x)^2\le C_A\sqrt{\chi_R}.
\tag{CI2}
\]
Thus the actual conditional occupation in CI1 grows faster than this bubble bound. This is an actual conditional occupation obstruction, not merely failure to estimate a hypothetical majorant.

For \(S_R=\sum_{\Omega_R}F_R^4\), potential and variance comparisons give \(S_R\le CR^3\chi_R^4\), \(V_R\ge cR^3\chi_R\). Consequently even using the exact occupation divisor in that product-seed quotient yields
\[
\limsup_{n\to\infty}\frac{2S_R}{C_{n,R}V_R^2}
\le C\frac{\chi_R}{R^3}\le\frac C R\longrightarrow0.
\tag{CI3}
\]
The source retains the finite/infinite quantities in the appropriate order. CI3 bounds this specific product-seed certificate; it does not upper-bound the actual normalized fourth deficit.

## Relation to this batch

FI12–FI16 in the [hub/Schur intake](batch28-hub-schur-intake.md) concern the best quadratic root from an existing scalar two-hub majorant for four fixed profiles and deterministic pivot weights. CI1–CI3 concern one actual physical self-source collision law and its exact conditional occupation. Their hypotheses, normalizations and conclusions are distinct.

The WB theorem in [weighted-occupied-branch-domination.md](../work/weighted-occupied-branch-domination.md) might later be applied under this collision conditioning with its conditioning cost retained. That has not been proved in batch28. Neither this intake nor CI1 provides native odd-current capacity, a positive original Binder amplitude, diffuse/unique auxiliary measures, a full-field limit or the specified conformal covariance.
