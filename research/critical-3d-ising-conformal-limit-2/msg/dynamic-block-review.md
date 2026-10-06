# Local correction audit

Date: 2026-10-06. This review checks the complete [local correction note](dynamic-block-corrector.md), equations (1)–(30), including its translation-covariant operator, actual-state susceptibility bound, stationary relaxation estimate, bounded Lipschitz cylinder recovery, martingale limit, and uniform path freezing. It concerns validity of the argument, not a claim of literature novelty.

**Verdict: pass.** The displayed estimates follow in the prescribed critical free Gibbs state. The power-law consequences retain their explicit upper-envelope hypothesis. A wording clarification identifies the compensator integral in (28); no mathematical correction was needed.

## Projection and polynomial

The infinite parity layers are legitimate conditional-expectation projections. Conditional independence of the updated parity makes their action on every cylinder a finite product of single-site projections; each layer introduces only neighboring coordinates of the other parity. This also justifies enumerating the active even sites in the proof of (6).

For \(V=PF\), all odd-site energy terms vanish initially. The even update losses \(\delta_j\) telescope orthogonally in squared norm. Each odd-site residual is bounded by the losses at its at most six neighboring updates, and each update contributes to at most six such residuals. The factor \(36\) in (6) is therefore valid. This is the local projection-loss mechanism underlying [Masaoka–Soejima–Watanabe, Appendix E, proof of the detectability lemma](https://arxiv.org/pdf/2502.09908v2), proved directly here without a finite-volume gap or a limiting interchange.

The second-kind Chebyshev identity gives both \(R_m\le1\) and \((1-s)R_m\le m^{-2}\). Therefore \(s(1-s)R_m^2\le m^{-2}\), proving (10). Squaring the polynomial before substituting \(\sqrt s\) indeed gives a polynomial in \(s\), with the stated degree and endpoint value.

For separation greater than \(3m\), every effective projection in \(A^k\sigma_y\), \(k\le m\), avoids the site \(x\). Successively moving these projections against \(\sigma_x\) proves the exact cancellation (11); no factorization of distant equilibrium spins is used. The parity average (12) is a positive self-adjoint contraction. Translation invariance of the state and exchange of the two parity orders give its translation covariance. Convexity of the quadratic form preserves (10), without requiring the two filtered operators to commute.

## Susceptibility and energy

The nonnegative covariance matrix restricted to an \(m\)-cube has every absolute row sum at most \(\chi_m\). Its operator norm therefore gives (14) for arbitrary signed real weights. This uses the covariance of the prescribed infinite-volume state, not a free-boundary covariance inside the cube.

Positivity of \(D_m\), the cancellation radius, and the bounded number of neighboring cubes prove (15). Separately, the enlarged supports of \(T_mF_B\) have uniformly bounded overlap. Equation (4) makes the energy cross term exactly zero for disjoint coordinate supports: each summand then has at least one vanishing discrete derivative. Form Cauchy–Schwarz proves (16). Equilibrium independence is unnecessary for this second localization as well.

Thus both estimates remain valid in the susceptibility form before imposing \(\chi_m\le Cm^{3-p}\). The constants are uniform in the support and signs of \(h\), and in integers \(m\ge1\).

## Limit and scope

The stationary reversible semigroup identity (17) and its spectral inequality apply to every filtered cylinder. The coefficients \(8\) and \(4\) in (18) follow from the squared triangle inequality and stationarity. The choice \(m=\lceil\sqrt{1+t}\rceil\) proves (2), with no restriction relating the block size to the support of \(h\). Since \(\|h_a\|_2^2=O(a^{3-p})\), equations (19) and (20), including the exponent \((p-1)(3-p)/2\), are correct.

The cylinder extension (22) also passes: the two-spin-value Lipschitz inequality gives \(|D_x\psi(Y)|^2\le K^2\sum_j|D_xY_j|^2\) directly. Together with (21), it gives recovery sequences with vanishing rescaled energy for every bounded Lipschitz field cylinder when \(p>1\). Their interpretation in a limiting closed form correctly retains the stated strong-convergence identification and Mosco lower-bound premise.

## Martingale and path

The bracket (26) is correct for rate-one heat-bath resampling: the flip rate is \((1-\sigma_xm_x)/2\), and a linear smear changes by \(-2h_x\sigma_x\). Thus its predictable density involves \(\kappa_x=1-\sigma_xm_x\), not \(v_x\). Their expectations agree. The local FKG covariance bound, stationarity, and the deterministic Riemann-sum error give (27) without temporal mixing.

The deterministic bracket-rate bound and vanishing jump maximum give continuous-limit tightness by the stopping-time second-moment criterion. Together with (27), they satisfy the predictable-bracket form of the [multidimensional martingale functional central limit theorem](https://arxiv.org/pdf/0712.1929). The compensator integral in (28) differs from minus one half of the bracket increment by at most a constant times the jump bound. The full complex exponential in (28) is bounded and has conditional expectation one. Consequently (29) is uniform over bounded variables measurable at the starting time, which justifies iteration over intervals and independence from any limiting initial static field vector.

The exact time-reversal identity (30) uses the necessary backward left limit. Direct substitution cancels the two drift integrals with the displayed signs; deterministic endpoints have no jumps almost surely. The reflected-left path map is continuous at continuous paths. Joint continuous-limit tightness of the forward and backward martingales therefore transfers to the anchored field process. Equation (20) identifies every such limit as the zero path.

The claimed strengthening from probability to squared-mean supremum convergence is also valid. For a scalar martingale \(N_a\), the deterministic bounds \(\langle N_a\rangle_T\le C_T\) and \(|\Delta N_a|\le\epsilon_a\) give

\[
 \mathbb E\bigl([N_a]_T-\langle N_a\rangle_T\bigr)^2
 =\mathbb E\int_0^T\!\int z^4\,\nu_a(du,dz)
 \le \epsilon_a^2 C_T.
\]

Hence the martingale moment inequality bounds the fourth moment of each martingale supremum uniformly. Equation (30) gives uniform integrability of the squared anchored-field supremum and proves the first assertion of (25). The exact relation \(I_a=M_a-(X_a-X_a(0))\) then proves joint convergence to the same Brownian path, rather than two independent Brownian paths. Since \(I_a\) is continuous, its convergence holds in the uniform topology on \(C([0,T],\mathbb R^n)\).

The path theorem concerns any finite list of fixed smears at the natural acceleration. The broader range of accelerations \(t_a=o(a^{-2})\) retains the deterministic-time increment conclusion; the note does not extend its time-supremum claim to that entire range. Neither result establishes tightness in a spatial distribution-valued path space. A fixed positive white-noise mobility in a nondegenerate Gaussian Ornstein–Uhlenbeck field limit contradicts the frozen smear paths; Gaussian static laws remain compatible with them. The unconditional \(p=1\) envelope and the hypothetical stronger \(p>1\) envelope are kept distinct throughout.
