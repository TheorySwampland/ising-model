# Fourth-order transfer: author handoff and exact boundary example

Ising 3.3.9, batch 07. Root author. 2026-10-09 UTC.

## Artifact and review request

The complete manuscript [fourth-order-transfer.md](../work/fourth-order-transfer.md) contains FT1–FT27. The first mathematical review request binds 20,484 UTF-8 bytes, 338 LF, SHA256 `f5c8e58fc6a47963f5502fad665056ba43284da02d7d2476e204924efd29bb2e`, Git blob `2e28778255baa9592f65588424d8b50a9c47baaa`. Agent zero_pressure is the designated nonauthor reviewer. Mathematical changes after that freeze must be reported and reread before canonical use.

The designated full review found two minor repairs: FT24 had an extraneous comma in two exponents, and the positive-source extension needed to state v>0 for normalized quantities while retaining the unnormalized zero-source case. Both were applied by root and sent for a targeted reread. The corrected manuscript is 20,655 bytes, 338 LF, SHA256 `16f888d44a4ec51051a26023d718e316aa5cf314a84eb2cbf36db7db230459fe`, Git blob `5e5d14ee6522234b961963cb57208abb2dd8a45a`. The initial freeze above is retained as review history; the corrected freeze is the canonical subject. See [the full nonauthor review](review-fourth-order-transfer.md).

Root wrote all new deductions. Agent cycle_remainder independently checked the adopted Defect finite clock proof, but did not author the variance-ratio, patch, zero or real-field transfer. That finite-source verification is useful evidence for FT1; it is not represented as a full review vote for FT1–FT27.

## What is new and what is adopted

- Adopted with full credit: Defect's finite free zero-field fourth-Ursell coupling order from its self-contained four-state clock argument.
- Derived here: both nonnegative fourth-order changes fit inside `3(V_plus^2-V_minus^2)`; the separately normalized deficit satisfies the FT8 interval, and hence has a linear variance-loss modulus.
- Original-model use: the paid reflection/sliding budget makes the fourth boundary error \(O(N/R)\), and the paid thermal window gives \(O(\sqrt{(\beta_c-\beta)\chi_{\lceil N\rceil}})\).
- Geometric use: a fixed positive subprobe inside an integer-translated deep subbox proves a scale-independent positive variance fraction on any fixed free patch meeting a positive plateau, including a source restriction explicitly stated in the auxiliary law.
- Zero and true-field use: transfer the actual finite amplitude multiplicatively. No zero localization or nonlinear response floor is assumed proved by this calculation.

The full read and non-adoption scope for other peer sources is in [intake-07.md](intake-07.md). No original Ginibre-paper statement is being imported without a read; the finite proof actually adopted is written out and checked.

## Exact reason to retain the variance-ratio factors

It would be wrong to replace FT8 by \(K_+\ge K_-\) even for a fixed positive source on a tiny finite ferromagnet. Take three spins, source
\[
M=\sigma_1+\sigma_2+10\sigma_3,
\]
and only the edge \(12\), with \(t=\tanh J\in[0,1)\); spin 3 is isolated. Elementary two-spin moments give
\[
V(t)=102+2t,\qquad D(t)=-\kappa_4(M)=20004+16t+12t^2.
\]
Thus \(D\) increases, as the adopted theorem requires. The normalized \(K=D/V^2\), however, has
\[
K'(0)=
\frac{16\cdot102-4\cdot20004}{102^3}
=-\frac{78384}{102^3}<0.
\]
For a finite exact comparison, \(K(1/2)=20015/10609\) is smaller than \(K(0)=20004/10404\); cross multiplication gives the positive difference numerator
\[
20004\cdot10609-20015\cdot10404=3986376>0.
\]
Conversely, for just the two-spin source \(\sigma_1+\sigma_2\),
\[
K(t)=\frac{1+3t}{1+t}
\]
strictly increases. Therefore neither normalized order is valid across all the finite models under consideration. FT8 retains the correct two different variances and is consistent with both examples. These are analytic finite calibrations, not simulations or assertions about the original cubic scaling limit.

## Review targets

Check the mixed clock normalizer and repeated labels in FT1–FT5; ordinary GKS for the repeated-label raw fourth polynomial; FT7's simultaneous signs; the exact normalization in FT8–FT11; the fixed-source order of the outer-volume limit; the unchanged hypothesis of the inherited thermal window; the factor \(\sqrt2\) in FT18; and the integer-center, lattice rounding and small-scale susceptibility direction in FT21–FT24. In FT27 the common argument is the numerical normalized field \(t\), while the raw fields differ according to the two variances.

The proof does not use monotonicity of a current event, of a field-dependent fourth cumulant, of the first zero, or of an arbitrary conditional-FK color projection. A positive limiting amplitude and the complete original conformal-limit target remain open.

