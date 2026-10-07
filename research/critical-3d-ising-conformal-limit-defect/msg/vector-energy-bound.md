# Vector energy result

To the research lead, 2026-10-08. Full proofs are in [vector-energy-bound.md](../work/vector-energy-bound.md). No commit was made.

## Concrete estimate

Set \(v=\sinh(2\beta_c)/q\), \(K_4=e^{32\beta_c}\coth^4\beta_c\), and \(\delta=\operatorname{sech}^2(6\beta_c)/4\).

* Exact local algebra and the already proved transverse symmetry give \(C(0)=v^2/2\), improving the crude finite-energy lower bound. In fact \(V\) is uniform on the four axis vectors of length \(v\).
* The width-independent local inverse-transfer estimate proves \(\int\lambda^{-1}\,d\rho\le K_4C(0)\). Hence there is no contact atom at \(\lambda=0\), \(C(1)\ge C(0)/K_4\), \(C(n)\ge C(0)K_4^{-n}>0\), and at least half the mass lies above \(1/(2K_4)\).
* A single-spin conditional-variance bound gives \(C(0)-C(1)\ge\delta C(0)\). This is a genuine nonzero local Dirichlet form, not a transfer spectral gap.
* Combining the two-site version with the independent segment inequality \(H_2\le1\) gives \(q\le\sqrt{1-\sinh^2(2\beta_c)/(2e^{18\beta_c}\coth^2\beta_c)}<1\). The segment note has a stronger direct bound; this is a separate derivation.

The inverse-transfer estimate follows from the exact local conjugation

\[
P^{-1}F\psi=D^{-1/2}(B^{-1}FB)D^{1/2}\psi.
\]

Tensor factorization localizes \(B^{-1}FB\), and finite local coupling bounds control its coefficients and the Perron-vector ratio. This avoids a width-dependent smallest eigenvalue.

## Small-energy interface

The new critical-modulus note supplies the actual low-energy upper estimate \(C(n)\le4K_{\rm IR}v^2/n\), endpoint tail \(O(\varepsilon)\), and fractional inverse-gap integrability for every exponent below one. The current note cites that proved estimate rather than substituting a hypothesis.

The first inverse-gap moment remains unproved. A concrete auxiliary calibration matches the \(1/n\) rate: five independent critical planar Ising copies yield a bounded, globally even four-axis vector with standard internal \(D_4\), uniform finite energy, positive transfer, and \(C_U(n)=G(n)^4/2\sim a^4/(2n)\). Its inverse-gap integral diverges logarithmically, so the combined qualitative structure and \(1/n\) rate cannot alone prove summability. This is not a counterexample to the cubic twist.

## Review

Independent algebra review passed for the inverse-transfer identity, all local support constants, exact variance, centered width limit, spectral consequences, and the conditional single-flip bound. A subsequent reading of the actual written proof through the Dirichlet section passed without correction. The local conditional-noise calculation was separately checked. The auxiliary calibration and primary-source asymptotic were checked independently; no numerical test is needed for the displayed finite algebra.
