# Research status

Updated 2026-10-04. The [fixed target](../input/problem.md) remains unresolved: critical non-Gaussianity, pure-power normalization, full spin-field limit uniqueness and special conformal covariance have not been established. The newest result is a conditional nontransitive, double-logarithmically growing local thermal window, with an application to the exact free state under explicit selected-scale and small-defect premises.

## Latest: local covariance feedback replaces transitivity

The [new finite theorem](../work/nonuniform-thermal-bootstrap.md) keeps a nonnegative source M normalized once by E_0 M^2=1, a fixed chi>0, and local strengthening K_e(t)=K_e+t b_e/chi. Let D contain the changed endpoints, n=|D|, d=max_i sum_(e incident i)b_e, K_e>=a b_e, and omega=min_D sqrt(n chi)w_i>0. Sources outside D remain in the model. Define Gamma_t=G_t restricted to D, r(t)=||Gamma_t||/chi, q_i(t)=n sum_j G_t(i,j)^2/chi^2, q=max_i q_i, u=max_i sqrt(n/chi)E_t M sigma_i, v=E_tM^2 and D4=3v^2-E_tM^4. The weighted response theorem and the fourth/sixth signs give

\[
 q_i'\le2d r q_i,\quad u_i'\le d\sqrt{q_i r v},\quad
 D4'\le(4d/\omega)uD4,\quad
 v'\le\sqrt{dD4/(a m)}+2d\sqrt{qv}D4^{1/4},\quad m=\chi^2/n.
\]

The essential extra closure is, with z(t)=d int_0^t q,

\[
 \| (\Gamma_t-\Gamma_0)/\chi\|_{op}
 \le\| (\Gamma_t-\Gamma_0)/\chi\|_F
 \le\sqrt{z(t)(v(t)-1)}/\omega.
\]

It combines a pointwise positive covariance-increment bound with the total positive increment measured by the source. The difference matrix is not assumed PSD. A simultaneous first-crossing argument for v<2 and r<rho0+1 yields an explicit finite certificate using only original Q>=q(0), rho0>=r(0), u0>=u(0), a, omega and d. No intermediate covariance bound is assumed beyond the barrier being proved. All repeated labels and hidden source sites are retained.

Under uniform a>=a_*>0, omega>=omega_*>0, d<=d_*, q(0)<=Q_*, u(0)<=U_*, n->infinity and D0->0, put kappa_*=d_*(1+sqrt(Q_*)). For fixed 0<gamma<1,

\[
 T_N={\gamma\over\kappa_*}\log\log(1/D_{0,N})\to\infty.
\]

For every fixed 0<eta<1/8, uniformly in strengthening times up to T_N,

\[
 v_N(t)-1\le C_\eta D_{0,N}^{1/4-\eta},\quad
 D_N(t)\le C_\eta D_{0,N}^{1-\eta},\quad
 \|(\Gamma_{N,t}-\Gamma_{N,0})/\chi_N\|_{op}
 \le C_\eta D_{0,N}^{1/8-\eta}.
\]

The row energy is bounded by Q_*[log(1/D0)]^(2gamma). The old complete-weakening bound and raw CJN monotonicity then sandwich every signed local pattern |h_e|<=T_N b_e/chi_N, giving the same vanishing source width and raw defect. Actual normalized defect needs its changed variance denominator. One FK gluing transports dominated probes and cell fields in local H^(-s), s>3/2. No microscopic total-variation or singular boundary-trace conclusion is asserted.

## Conditional application to the prescribed infinite free critical state

The [free-state companion](../work/free-state-local-thermal-window.md) takes G from the actual infinite critical free state, chi_N=sum_(|z|<=N)G(0,z), and one fixed smooth nonnegative source f with a platform covering D_N. Assume the PREVIOUSLY STATED selected-scale bounds chi_r<=C chi_N(r/N)^alpha, chi_(6N)<=C chi_N with 3/2<alpha<2. They imply the original square-row and potential upper bounds, including the lattice diagonal, and positive bounded source variance. Normalize that source once to variance one and additionally suppose its normalized fourth defect epsilon_N tends to zero. The preceding finite theorem then gives the local signed loglog(1/epsilon_N) window.

For each fixed N the modified infinite law is EXACTLY a finite-support Gibbs tilt of the specified state. The corresponding identity passes through increasing outer FREE boxes because its density is a bounded finite-support function at that fixed scale. This is neither a periodic-to-free theorem nor a replacement of an infinite marginal by a window-sized free box. The new result removes the previous transitivity restriction for this conditional application. It does not prove the selected-scale or vanishing-defect premise, a nonzero physical response, any original critical exponent, or CFT existence.

The slower double-logarithmic window is not a numerical improvement of the logarithmic transitive window. Its original SQUARE-ROW bound is stronger than just a bound on ||G circ G||. A star family has ||G circ G||<=3 with an unbounded central row sum, ruling out that matrix implication. A source absent from the changed region cannot control its covariance either. Neither guard is a counterexample to the critical model. Positive source-coefficient platforms, rather than lower source potentials, remain required.

## New verification and dependencies

The [standalone checker](../checks/check_nonuniform_thermal_bootstrap.py) covers ten finite models, including nontransitive free paths/rectangles, heterogeneous stars, a punctured cube, local selected subgraphs and hidden source sites. Its report records 570 entrywise smoothing checks, 240 row/potential differential comparisons, 60 fourth-defect derivative comparisons, 140 finite bootstrap certificates, 120 signed-profile comparisons, 180 signed-probe widths and 219 independent even-partition cumulants. The source Schur bound and all acceptance calculations use exact integer/Fraction arithmetic. Nested exponentials, roots and coupling distances are enclosed rigorously; lower enclosures of the claimed upper bounds are used for acceptance. Abstract tiny-defect barrier tests are not presented as realized Ising models.

See [report](nonuniform-thermal-bootstrap-checks.json), [sources](../input/sources/nonuniform-thermal-bootstrap.json), [self-review](../work/review-nonuniform-thermal-bootstrap.md), and [ledger](../work/nonuniform-thermal-ledger.md). Original sparse-bond, complete-weakening and strengthening suites reproduce from unchanged bytes. The new report reproduces, followed by a clean patch replay. General results rest on written proofs and explicitly attributed CJN/Shlosman and finite sparse inputs, not finite extrapolation. No independent-agent, proof-assistant or literature-wide novelty certification is claimed.

The original positive critical-response/contact/absorption gap remains. The previous results below retain their exact scope; their claims of missing transitivity extension are historical and superseded ONLY by the new conditional theorem just stated, not by a boundary-condition equivalence.

## Preserved routes and original obligations

The [preceding transitive bootstrap](../work/transitive-thermal-bootstrap.md) still gives its faster logarithmic signed window only on symmetric graphs. The [fourth-tensor resolvent](../work/ursell-resolvent-strengthening.md), [fixed signed box](../work/signed-thermal-neighbourhood.md), [complete weakening](../work/thermal-response-metric.md), [fixed thermal tilts and energy independence](../work/weak-thermal-tilt-independence.md), [scalar response](../work/thermal-curvature-kernel.md) and [energy/Wick-square distinction](../work/microscopic-energy-and-wick-square.md) retain their scopes and rates. None is called an unconditional critical-response lower bound.

[Finite bond resummation](../work/finite-bond-resummation.md), the [diffuse tree guard](../work/branching-source-response-guard.md), [sparse dilution](../work/sparse-bond-response.md) and [many source deletions](../work/many-source-deletions.md) remain in force. [Parity-core comparison](../work/parity-core-source-comparison.md), [optimal cut allocation](../work/optimal-cut-allocation.md), [electrical contact](../work/electrical-source-contact.md), [sequential occupations](../work/sequential-occupation-and-contact.md) and [boundary screening](../work/boundary-prediction-and-screening.md) remain parallel routes. Weak Brownian occupation convergence is not absorbing-domain or microscopic-contact convergence. [Selected scales](../work/selected-bubble-source-scales.md) and [operator tangents](../work/overlap-operator-tangent.md) keep their explicit assumptions. Historical restoration mappings remain authoritative.

The next substantive input remains a positive response/contact/absorption estimate on the prescribed critical sequence, or another positive-defect mechanism. Neither the susceptibility-growth premises nor vanishing defect are proved to occur or excluded by this batch. Pure-power normalization, full-limit uniqueness and special conformal covariance are also unproved. Only this continuation unit is changed.
