# Batch 104: growing local heating and actual FK/current mass separation

Date: 2026-10-12. Unit: **Ising 3.3.2**. Original proposition: **OPEN**.

This batch contains two completed deductions. They use actual original-model
laws, keep their normalizers, and retain distinct assumptions and reviewers.
The preceding fixed-strength result was published and read back at
[4af10b00](https://github.com/TheorySwampland/ising-model/commit/4af10b00ac22092d1e9f75960ca2123916ded156).
No other research unit is modified.

## 1. A growing local heating window

[GLH](../work/growing-local-energy-heating-window.md) and its
[complete independent review](../work/review-growing-local-energy-heating-window.md)
make the batch103 continuation quantitative. For a normalized nonnegative
local energy \(H\), let \(v_s=\operatorname{Var}_{\mu_s}H\) and
\(T_s=\operatorname{Tr}(G_s^{1/2}AG_s^{1/2})^2\). The actual two-replica
likelihood gives
\[
 |T_s'|\le3\sqrt2\,T_s\sqrt{v_s}.
\]
A one-sided exponential tail bound gives
\[
 v_s'\le\kappa v_s\log(B_*/v_s)
\]
while the explicitly stated trace and variance bounds hold. A first-exit
argument pays those bounds throughout the proposed interval; no derivative
of a Laplace upper bound or energy-variance monotonicity is used.

For bounded local profiles supported in a cube of diameter \(LR\), choose
the original common energy-variance upper bound
\(v_R=\max\{\operatorname{Var}_{\mu_c}E_R,R^{-1}\}\to0\).
For a fixed trace constant \(C\ge1\), set
\[
 h_R=\frac{\theta}{4\sqrt{2C}}\log\log(512C/v_R),
 \qquad 0<\theta<1.
\]
Every nonnegative local heating of strength \(0\le s\le h_R/2\) has vanishing
original-base forward χ². For **signed** profiles, both directions of χ²
and relative entropy, and full-spin TV, vanish uniformly on
\(|s|\le h_R/4\). The actual coupling change is \(s a_e/R^2\).
The regularization makes \(h_R=O(\log\log R)\), paying every needed cooling
coupling through \(2h_R\). The signed comparison's factor eight is explicit.

All fixed likelihood orders transfer on \(|s_R|=o(h_R)\); at larger fixed
multiples the stated moment-order budget must be kept. Field maps and
already bounded mixed moments inherit the same original normalization.
No rate for the underlying critical energy variance is invented.

The quantitative proof is by `survey_early`; root supplied the regularized
upper-bound choice and read the complete proof. `survey_late` independently
reviewed the continuous and discrete derivations and the final canonical
GLH1–22, including all constant and parameter corrections. The complete
review binds the actual final bytes. The earlier local-cooling participation
of that reviewer is disclosed; its separate unused finite-energy observation
is not an input to GLH.

## 2. Ordinary physical FK mass versus the original double current

[FM](../work/physical-fk-source-mass-separation.md) and its
[complete root review](../work/review-physical-fk-source-mass-separation.md)
retain the original ordered pair weight \(w_xw_yG(x,y)/C\), one sourced
current and one independent vacuum current. Only the sourced current is
augmented by Bernoulli edges with probability \(1-e^{-J_e}\). Its physical
FK marginal is precisely the ordinary FK law conditioned on the same pair
being connected. Positive even current multiplicities are retained.

Write \(\lambda=C/W\), \(m=m_c(1/\lambda)\), and let \(S\) be that ordinary
FK marked cluster's source mass. The credited magnetic FK tilt gives the
new size-biased estimates
\[
 Q(S\le L\lambda)\le\frac{Lm}{\tanh L},\qquad
 E_Q\sqrt{\lambda/S}\le\sqrt{2m}.
\]
For the retained original double-current component's source mass \(A\),
one-visit switching gives exactly
\[
 EA=C^{-1}\sum_z w_zF_z^2\le\sup_zF_z.
\]
The full Gaussian envelope supplies \(\sup F\le K\lambda\). In the same
joint experiment,
\[
 P(A\ge\eta S)
 \le(1+\coth1)\sqrt{Km/\eta}\longrightarrow0,
 \qquad0<\eta\le1.
\]
Critical magnetic continuity and susceptibility divergence pay \(m\to0\).
No Coulomb-amplitude alternative, Binder collapse, or anomalous exponent is
assumed. The restored Gaussian source and all real scales are retained.

The subcritical version applies directly to LNR's **original endpoint row**.
With endpoint weight \(G_\beta(0,y)/\chi_\beta\), the physical FK root law
has size bias \(|K_0|/\chi_\beta\), while
\(E_{\rm row}|C_0^{12}|=\chi_\beta\). Therefore
\[
 P_{\rm row}(|C_0^{12}|\ge\eta|K_0|)
 \le(1+\coth1)\sqrt{m_c(1/\chi_\beta)/\eta}\to0.
\]
This gives an actual-model obstruction to substituting a large ordinary FK
cluster for a large original double-current component.

The FM author is `survey_middle`. Root independently reviewed every FM1–29,
the actual coupling and source weights, the critical/full-source limits,
and the separate subcritical row. The final nearest-neighbor graph premise
and approach-from-below wording are explicit. MC3–MC9, single-current
augmentation, one-visit switching, the Gaussian envelope and critical
current completion retain their prior sources. The current completion
ancestor is adopted at its declared scope, not re-certified in its entirety.

## 3. Consequences for the original research route

The full initial [fourteen-unit intake](../input/batch103-frontier-intake.md)
and original problem remain in force. Later main changes are preserved by
the actual parent selected for publication. The current batch has two
complete analytic results and their complete separate reviews; no new
numerical test is needed for their deterministic deductions.

The FK mass lower scale is \(\lambda/m\), which is not proved to be a fixed
fraction of \(\sqrt C\). The FK fourth-mass term still carries an actual
cluster-law variance cost. Likewise, the full induced-exterior variance
loss in LNR is not the component's cardinality or its touched source mass.
FM supplies no upper or lower estimate for that full loss and no bound on
\(J_R(s)\).

The next work is to test the viability of the existing inverse-loss route
under its actual susceptibility-weighted endpoint law and to transfer local
temperature control to the original integer currents with all source-sector
normalizers paid. These successors are not adopted by this report. The
fixed anomalous power and amplitude, non-Gaussian positive floor, unique
full field, and complete Möbius covariance remain unresolved.
