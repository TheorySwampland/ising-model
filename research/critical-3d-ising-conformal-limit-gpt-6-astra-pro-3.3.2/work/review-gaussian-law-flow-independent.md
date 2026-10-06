# Independent review of the two batch 10 Gaussian law-flow proofs

Reviewer: source-audit agent, 6 October 2026. Both complete frozen notes were read and their new analytic arguments independently recomputed. No edits were made to either proof. The review passes both notes, within the explicit actual-model and smoothing scope below.

## Frozen proof identities

| Scratch file | SHA-256 |
|---|---|
| batch10-law-flow-entropy-and-projected-score.md | 34f23c1a8e2a190c2031664fe823b49af0acd100be3ec6b614793c651691a16a |
| batch10-law-flow-gaussian-heat-energy.md | 845dbb0c6dde2e4e49a926dd9c93d39a35b91643b578d0b2affc691463383058 |

All claims are for the critical zero-field free nearest-neighbor Ising state on \(\mathbb Z^3\), the fixed Gaussian probe, and real observation scales. Previously reviewed inputs are scalar Lee–Yang factorization, ordinary pairing with absolute coefficients for signed sources, the fixed even-local covariance envelope, the global smoothed DLR projection estimate, Gaussian variance/spectral estimates, and the strict susceptibility/capacity lower bounds. This review checks their exact uses and the new derivations; it does not purport to newly reprove those entire retained source packages. No unproved Loewner covariance domination or entropy-monotonicity theorem is used.

## 1. Hermite, Fisher information and entropy constants

Write \(B=3-EY^4\), with \(EY^2=1\), and \(s=1+\varepsilon^2\). The canonical scalar cumulants give

\[
B=3\sum_jp_j^2,\qquad \kappa_6=30\sum_jp_j^3.
\]

The elementary moment inequality gives \(B\le2\), so \(p_1\le\sqrt{2/3}\) and \(\kappa_6\le10\sqrt{2/3}B<9B\) when \(B>0\). For \(U=Y+\varepsilon G\) and \(H_3(U)=U^3-3sU\), the exact cumulant expansion is

\[
EH_3^2=6s^3-9sB+\kappa_6\le6s^3,
\qquad EUH_3=-B.
\]

This uses scalar canonical coordinates, not the invalid extraction of coefficientwise inequalities from MGF ordering. A possible Gaussian canonical factor causes no change.

With negative score \(S=-p'/p\), Gaussian-mixture integration by parts gives \(ESU=1\) and \(ESH_3=EH_3'=0\). Therefore

\[
E[(S-U/s)H_3]=B/s,
\quad E(S-U/s)^2=I-1/s,
\quad I-1/s\ge B^2/(6s^5).
\]

The factor \(s^5\) is correct: one factor \(s^2\) comes from the pairing and \(s^3\) from the Hermite norm.

At each fixed observation scale the source is bounded, so every positive-noise density is a Gaussian mixture with bounded centers. Entropy differentiation and boundary integrations are valid on compact positive noise intervals. The de Bruijn identity is integrated only after establishing the infinite-noise endpoint:

\[
0\le D(Y+\sqrt rG\Vert N(0,1+r))
\le\tfrac12\log(1+r^{-1})\to0.
\]

The upper bound follows by log-sum/convexity over the component Gaussians and their exact variance-matched divergence. The resulting integral has prefactor \(1/2\); integrating \((1+r)^{-5}\) gives the factor \(1/48\) in

\[
D(U\Vert N(0,s))\ge B^2/(48s^4).
\]

No entropy or Fisher information at zero noise is claimed. The moment-based conditional-projection estimate at zero noise is a separate valid assertion.

## 2. DLR cubic identity and Gaussian tails

For \(\delta_x=b_Nw_N(x)\), direct conditional finite differentiation gives

\[
E[D_xY^3]
=3\delta_xE[v_xY^2]
-6\delta_x^2E[v_x\sigma_xY]
+4\delta_x^3Ev_x.
\]

The coefficient 4 in the last term is essential: it includes the expansion of \((Y-\delta_x\sigma_x)^2\) and the separate cubic finite-difference term. Summing with the displayed DLR normalization yields the stated error \(O(N^{-1}+b_N+b_N^2)\). The first term is bounded by the even-local average fluctuation times \(\|Y^2\|_2\le\sqrt3\); the remaining sums use \(\sum w_N^r\le\sum w_N^2\) for \(r\ge2\).

The noncompact extension is legitimate. The even-covariance numerator is \(O(N^4)\) after completing the Gaussian square and summing the \((1+|x-y|)^{-2}\) kernel, while the squared averaging denominator is of order \(N^6\). Hence \(\|\bar v_N-1\|_2=O(N^{-1})\). Fixed-scale \(\ell^1\) Gaussian tails justify the finite-support passage, including the finite-difference identities.

The resulting Hermite pairing error is independent of \(\varepsilon\), because the noise contributions cancel using \(ETY=1\). Thus the displayed projected-score lower bound is uniform even at zero noise. The retained capacity bound dominates its \(O(N^{-1})\) error. By contrast the upper comparison with a density score uses positive noise and the established weighted Gaussian estimate. For fixed \(\varepsilon>0\), the error is integrable in \(t=\log N\); the note does not improperly assert such integrability uniformly for arbitrary shrinking noise.

## 3. Entropy contact and its missing conditional covariance

For a fixed noise width, differentiating the mixture gives \(\partial_tp=-\partial_uE[Z_N\gamma_\varepsilon(u-Y_N)]\). Gaussian-mixture bounds on compact scale intervals justify differentiation of entropy and give

\[
\partial_th=E[Z_NS(U)].
\]

The entropy is uniformly between that of the observation noise and that of a Gaussian with the same total variance. The exact preprojection contact is \(ET_NZ_N=j_N-k_N\). Writing

\[
R_N=E\operatorname{Cov}(T_N,Z_N\mid U)
=ET_NZ_N-E[E(T_N\mid U)Z_N]
\]

then gives \(h'=j-k-R+\rho\), with integrable \(\rho\) at fixed noise. In particular,

\[
\int R\,dt=-\tfrac12\log(V_N/\mathcal A_N)+O(1)
=-\tfrac12\log\chi_{\lfloor N\rfloor}+O(1).
\]

The signs agree with the original contact. The bounded entropy cannot remove this cumulatively nonintegrable conditional covariance. No pointwise sign for entropy or \(R_N\) follows.

## 4. Complex-center estimate and exact Poisson energy correction

The width-\(N\) complex strip estimate passes. For center \(a=u+iv\), the Gaussian modulus is multiplied by \(e^{|v|^2/(2N^2)}\). In \(|v_i|\le N\) this is uniformly bounded. Writing the real part of the complex source as a signed real spin sum, taking absolute coefficients before applying ordinary pairing, and comparing the positive quadratic form with a wider real Gaussian gives a uniform MGF bound on each fixed \(z\)-disk. This does not require a stronger signed Ising Gaussian inequality.

At fixed scale the source is entire in the center and periodic under real integer translations. Shifting Fourier contours by \(-iN\operatorname{sgn}(m_i)\) therefore gives \(e^{-2\pi N|m|_1}\). Summing with the fixed polynomial derivative factors is justified, including the Laplacian and all fixed \(z\)-derivatives. The argument applies specifically to this analytic Gaussian source.

The Poisson formula retains the center phase \(e^{i(p+2\pi m)\cdot a}\). Differentiating that phase produces the conditional mean vector of the alias momenta. The variance derivative instead produces their conditional mean squared length. Their difference is exactly

\[
a_N=c_N-EK_N
=N^2\int\operatorname{Var}_{\pi_{N^2,p}}(p+2\pi m)
\frac{r_{N^2}(p)^2\rho(dp)}{F(N^2)}\ge0.
\]

For \(m\ne0\) in the stated Brillouin cube, \(|p+2\pi m|^2\ge\pi^2\). Bounding the vector variance relative to the \(m=0\) vector leaves only those indices. Gaussian alias sums and the diagonal lower bound \(F(s)\ge cs^{-3/2}\) prove the exponential correction; polynomial powers are harmless. The Brillouin boundary, where two aliases can have equal energy, does not spoil the bound because both then have a strictly positive energy.

## 5. MGF flow, fourth defect, and the numerical average interval

The heat identity is \(\partial_tX=N^2\Delta_aX+c_NX\). Applying it to the MGF and its center Laplacian gives the exact remainder \(R_N(z)=N^2\Delta_aM_N(z,0)\). Adding \(a_Nz^2M_N(z)\) to that remainder cancels the quadratic coefficient, as verified from \(EY_N^2=1\). Evenness and Cauchy estimates then give the claimed \(O(|z|^4e^{-cN})\) bound.

Coefficient extraction gives, with the correct positive covariance sign,

\[
\partial_tB_N=4c_NB_N+12\operatorname{Cov}(K_N,Y_N^2)+O(e^{-cN}).
\]

Reflection removes the Wick cross terms with one gradient and one central source, leaving exactly the stated sum of connected four-point functions with two signed gradient weights. Ordinary entrywise cumulant negativity alone cannot sign that weighted sum.

The proved lower bound on \(B_N\) makes division of the exponential error integrable. Consequently the normalized integrated negative covariance equals

\[
(T-t_0)-\tfrac16\log(V_{e^T}/V_{e^{t_0}})
-\tfrac1{12}\log(B_{e^T}/B_{e^{t_0}})+O(1).
\]

For the lower endpoint use \(V_N\le CN^5\) and \(B_N\le2\), giving \(1-5/6=1/6\). For the upper endpoint use the retained \(V_N\gg N^{13/3}\) and \(B_N\gg N^{-3/4}/\log N\), giving

\[
1-\frac{13}{18}+\frac1{16}=\frac{49}{144}.
\]

The inequalities have the correct directions and require no exponent limit. They imply arbitrarily large scales with the stated negative covariance and conditional-energy norm lower bound, but not a pointwise negative sign at every scale.

## 6. Random phase: exact stationarity, PDE and entropy sign

Uniform phase in a unit cube creates a continuously stationary field. Reducing a translated phase modulo integers induces a phase-dependent integer spin translation; conditional on every phase, stationarity of the lattice state preserves the same spin law. This is sufficient for the joint construction.

Averaging the squared Poisson transform cancels exactly the unequal alias indices. The remaining variance and its logarithmic derivative differ from the central-source values exponentially. The whole MGF is also exponentially close by the complex-strip estimate. Hence the two scalar families have the same tangents and equivalent full-sequence scalar convergence. A phase mixture is not asserted to be Lee–Yang, and no proof step needs it to be.

Differentiating the stationary center expectation twice gives the negative energy term in the exact weak scalar equation. After independent Gaussian smoothing, integration by parts in the noise replaces \(Y\varphi'(U)\) by \(U\varphi'(U)-\varepsilon^2\varphi''(U)\). Therefore, with \(Q(u)=E[\bar K\mid U=u]\),

\[
\partial_tp=-\bar c\,\partial_u(up)
-\partial_u^2[(Q+\bar c\varepsilon^2)p].
\]

At fixed scale \(Y\) and \(\bar K\) are bounded, so both \(p\) and \(Qp\) have Gaussian tail/derivative bounds sufficient for two entropy integrations by parts. With the negative score \(S=-p'/p\), these give

\[
h'=\bar c-E[(Q+\bar c\varepsilon^2)S'],
\qquad
D'=\bar c[(1+\varepsilon^2)I-1]+\operatorname{Cov}(Q,S').
\]

The covariance has the plus sign shown in the proof. The first term is nonnegative, and the second has no established sign. Treating the negative second-derivative term in the PDE as a forward Ornstein–Uhlenbeck contraction would reverse the actual sign.

## Verdict

Both complete new proofs pass. Their quantitative results are actual-model constraints, with carefully retained source normalization, real scales, fixed-noise conditions where required, and an exponentially controlled phase replacement. Their entropy and score lower bounds may still tend to zero, and their conditional-energy equations remain unclosed. They establish neither a scale-independent non-Gaussian anchor nor convergence of the scalar flow, full field law, or pure-power amplitude. The notes correctly preserve these limitations.
