# Review of the strict junction contraction

Research date: 2026-10-08. **Verdict: PASS.** The complete actual file [strict-junction-contraction.md](strict-junction-contraction.md), equations (1)–(29), including the unequal-pressure argument (25a)–(25h), was independently read and reconstructed. No mathematical correction is required.

## Feature identity and local lower bound

The expansion (8) is the actual positive vertical Ising kernel. With \(h=D^{1/2}\psi\), its feature norm gives \(\Lambda=(\cosh\beta)^{|W|}\|z\|^2\). Multiplication by the physical monomial \(X=\sigma_A\) acts by the weighted symmetric-difference permutation \(L_A\). Its two-cycle weights multiply to one, so \(L_A^2=I\), while its largest weight is \(t^{-|A|/2}\).

The two Perron identities in (13) have the correct physical normalization. They give

\[
m=\langle L_Az,z\rangle/\|z\|^2,
\qquad
\mathbb E(X_0X_1)=\|L_Az\|^2/\|z\|^2.
\]

Thus the covariance is exactly the squared norm in (14), even though \(L_A\) need not be self-adjoint. Since \(|m|<1\), its stated inverse is valid. The inverse norm bound proves (7).

For a nearest-neighbor bond, conditioning one endpoint on all other spins bounds the conditional field by \(6\beta\). Hence \(1-m^2\ge\operatorname{sech}^2(6\beta)\). The denominator in (7) is at most \((t^{-1}+1)^2\), giving precisely

\[
c_1=\frac{t^2\operatorname{sech}^4(6\beta)}{(1+t)^2}.
\]

This step uses the ordinary physical finite-energy bound and remains uniform in transverse width and signed transverse couplings.

## Susceptibility and symmetric case

The common positive vertical kernel is positive definite. Congruence by \(D_k^{1/2}\) therefore makes the physical transfer positive definite, so the centered covariance at every nonnegative longitudinal separation has nonnegative spectral coefficients and eigenvalue powers. At fixed width, the strict Perron gap permits the susceptibility identity (21).

The row energy satisfies \(X^2=1\), and the two occurrences of \(C(1)\) in that identity account for the factor \(2c_1\). Thus \(m'\ge1-m^2+2c_1=a^2-m^2\) has the correct parameter normalization: differentiation is with respect to the actual coupling \(k\), not a rescaled seam amplitude.

In the compatible unit-shift geometry, the involution sends \(k\) to \(-k\), giving \(m(0)=0\) and equal endpoint eigenvalues. The integrating-factor comparison with \(a\tanh(ak)\) has the correct inequality direction, and integration gives (3). The binary identity for \(D_{-\beta}+D_{+\beta}\) survives congruence by the common vertical square roots, proving the exact mean-transfer identity (23) and the symmetric constant in (24).

## Unequal endpoint pressure

The general argument does not reuse \(m(0)=0\). From \(u'/u=m\) and the susceptibility lower bound it obtains

\[
u''=u(m'+m^2)\ge a^2u.
\]

The Dirichlet comparison has the correct direction: \(u-v_a\) has zero endpoint data and satisfies \(w''-a^2w\ge0\), so a positive interior maximum is impossible. Hence \(u\le v_a\).

The elementary \(|m|\le1\) bound gives \(|p|\le2\beta\). Therefore

\[
|k_*|
=\left|\operatorname{artanh}\bigl(\tanh\beta\,\tanh(p/2)\bigr)\right|
\le\operatorname{artanh}(\tanh^2\beta)
<\beta,
\]

retaining an admissible intermediate coupling. The pointwise binary calculation in (25e) is exact:

\[
C\cosh k_*=\cosh\beta\cosh(p/2),
\qquad
C\sinh k_*=-\sinh\beta\sinh(p/2).
\]

These identities verify both the sign of \(k_*\) and \(C^2=\cosh^2\beta+\sinh^2(p/2)\). They also give the cancellation \(C v_1(k_*)/\sqrt{u_-u_+}=1\) in (25f).

The ratio of each hyperbolic interpolation coefficient at parameter \(a\) to its parameter-one counterpart is \(R_a(\beta\pm k_*)/R_a(2\beta)\). Both coefficients and endpoint weights are positive. Since \(R_a(x)=\sinh(ax)/\sinh x\) is strictly increasing and \(\beta+\kappa_*<2\beta\), each ratio is at most the stated \(q_*<1\). Combining this coefficient comparison with \(u\le v_a\) and the exact normalization proves (25h), hence (2a). Each endpoint transfer is normalized by its own Perron eigenvalue.

## Canonical interface and scope

The one-step covariance bound passes through transverse exhaustion as a fixed one-row and two-row physical observable. The source's canonical susceptibility passage uses the established summable \(2K_{\rm IR}^2/n^2\) covariance majorant in the actual softened straight family, with the coupling reparametrization retained. Its midpoint-pressure sign in (29) is consistent with endpoint pressure zero.

The general normalized-mean contraction is a finite-width operator statement for arbitrary free \(W\) and signed transverse backgrounds with common positive vertical couplings. The symmetric constant additionally uses the indicated line-shift structure in its proof. Width-independent scalar consequences can be passed to bounded finite physical insertions after restoring the actual plateau-pressure factors; no infinite-width transfer operator or Perron-vector limit is assumed.
