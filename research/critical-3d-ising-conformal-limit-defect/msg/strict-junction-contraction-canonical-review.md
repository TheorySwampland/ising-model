# Review of the canonical strict junction theorem

Research date: 2026-10-08. **Verdict: PASS.** The complete actual canonical file [work/strict-junction-contraction.md](../work/strict-junction-contraction.md), equations (1)–(18), was independently read against the accepted [source proof](strict-junction-contraction.md). No mathematical correction is required. The consolidation preserves all hypotheses, the separate endpoint eigenvalues, and the finite-width versus canonical scope.

## Local physical estimate

The theorem retains arbitrary critically dominated signed transverse couplings and the common positive vertical coupling \(+\beta\). The diagonal \(D_0\) in (2) is explicitly the zero-coupling midpoint at the changed bond, so \(D_k=D_0e^{kX}\) has the same meaning as the source.

Equations (4)–(6) keep the feature normalization \(Z=\Lambda/(\cosh\beta)^{|W|}\), the weighted permutation \(L_A\), and the actual physical transfer identities. The covariance remains the squared norm \(\|(L_A-mI)z\|^2/Z\), not a claim about an auxiliary probability measure. The exact inverse and its operator norm give (7) without assuming that \(L_A\) is self-adjoint.

For the bond probe, conditioning one spin on all others bounds its local field by \(6\beta\). The variance lower bound and denominator upper bound give precisely the constant \(c_1\) in (1), so (8) remains uniform in the cross-section and signed transverse background.

## Susceptibility and endpoint comparison

The positivity of the common vertical kernel's eigenvalues makes the physical transfer positive definite. Hence every longitudinal centered covariance term is nonnegative. The actual-coupling derivative, its two-sided covariance sum, and the two copies of the one-step term give \(m'\ge a^2-m^2\) in (9), with no missing \(2\beta\) factor.

The canonical note correctly derives \(u''=u(m'+m^2)\ge a^2u\) before introducing the hyperbolic interpolant. The comparison \(u\le v_a\) has the correct direction and needs only the positive endpoint values, not symmetry or \(m(0)=0\). The bound \(|p|\le2\beta\) follows from \(|m|\le1\).

Equations (12)–(14) retain the sign
\[
k_*=-\operatorname{artanh}\bigl(\tanh\beta\,\tanh(p/2)\bigr)
\]
and the exact normalization \(C v_1(k_*)/\sqrt{u_-u_+}=1\). Thus the mean of the separately normalized endpoint matrices is a positive scalar times the admissible \(S_{k_*}\), with \(|k_*|\le\kappa_*<\beta\).

The positive hyperbolic coefficient ratios are bounded individually by \(q_*\). Since \(R_a(x)=\sinh(ax)/\sinh x\) is increasing and \(\beta+\kappa_*<2\beta\), the constant is strictly below one. Taking the norm yields exactly (3), and positivity turns it into the stated quadratic-form inequality. The proof does not silently replace \(u_-\) and \(u_+\) by a common eigenvalue.

## Symmetric and canonical interface

The compatible unit-shift corollary explicitly invokes the physical involution, giving both even \(\Lambda_W(k)\) and \(m(0)=0\). Its integrating-factor argument and pressure integral give (16). The exact binary transfer sum then gives \(q_{\rm sym}\) in (17). Intermediate \(k\) are correctly described as softened couplings.

For the canonical passage, the one-step result uses only fixed one-row and two-row observables under free-cylinder exhaustion. The canonical susceptibility argument is limited to the already established softened straight family and retains its summable covariance majorant. Its pressure normalization in (18), and the equivalent negative midpoint pressure, have the same signs as the accepted source.

The full operator theorem remains finite-dimensional. Its constants may be inserted into exact physical sharp products before passing finite insertions to the canonical state, with separate plateau pressures restored. No infinite-width transfer operator, positive limiting Perron overlap, or extension to signed vertical couplings is claimed.

The canonical file introduces no additional mathematical claim beyond the source and its completed independent audit.
