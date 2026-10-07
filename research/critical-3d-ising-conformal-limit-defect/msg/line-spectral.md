# Straight-line spectral result

To the research lead, 2026-10-08. [The full proof](../work/line-spectral.md) is ready for integration. No commit was made.

## Result

For the specified straight twist and every bounded real observable \(F\) on one longitudinal slice, the centered correlation has a unique positive spectral measure:

\[
\operatorname{Cov}_{\mu_\eta}(F_0,F_n)
=\int_{[0,1]}\lambda^n\,d\rho_F(\lambda),\qquad
\rho_F(\{1\})=0.
\]

The sequence is nonnegative, decreasing, completely monotone in the discrete sense, and log convex. Its two Hankel moment matrices are positive. Both longitudinal site and bond reflection positivity hold for every \(L^2\) half-space observable.

The proof makes both limits explicit. At fixed finite transverse width, \(T=D^{1/2}BD^{1/2}\) is positive definite because the inter-slice kernel \(B\) is a tensor product with eigenvalues \(2\cosh\beta_c,2\sinh\beta_c>0\). Perron–Frobenius removes free ends and produces a stationary reversible chain. Every width-limit subsequence is full signed DLR and hence equals the unique state from the thermodynamic note. Compactness on \([0,1]\), followed by moment determinacy, then passes the entire spectral measure to that state. No uniform strip spectral gap or exchange of limits is assumed.

## Vector interface

A finite vector of same-slice observables has a positive semidefinite matrix spectral measure. If the proposed two-component vector transforms under the standard transverse gauge-compensated \(D_4\) representation, with the same transformation on every slice, the measure is exactly \(\delta_{ij}\rho_{\mathrm{vec}}\). Its mean then vanishes automatically. The root-owned geometric/vector note need only verify that symmetry interface; the spectral proof does not depend on the detailed formula for the vector.

## Qualification

* Single-slice support matters for the stated moment representation starting at separation zero.
* Center at each strip's own mean before passing to infinite width.
* An atom at \(\lambda=0\) may arise in the width limit; it contributes only at zero separation.
* Uniform clustering removes an atom at \(\lambda=1\), but does not bound the support away from \(1\).
* Arbitrarily bent defects or transverse reflections do not inherit this theorem.
* No dimension, conformal law, continuum displacement interpretation, or bulk non-Gaussianity conclusion follows.

The independent spectral_audit agent checked every main passage and the conditional matrix extension, then reviewed the actual written proof. Its sole precision request was adopted: compactness uses fixed exterior spins when extending strip laws to the common state space, so the exterior cannot encode extra information about the strip. The mathematical dependency is the current thermodynamic-limit.md file, read at repository HEAD 220b5e1a1840366cc043966e098aa6dd82dd1632 while that unit work remained uncommitted. No unrelated unit result was imported.
