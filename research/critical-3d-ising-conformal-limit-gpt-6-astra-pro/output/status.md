# Research status

Updated 2026-10-04. The [fixed target](../input/problem.md) remains unresolved: critical non-Gaussianity, pure-power normalization, full spin-field limit uniqueness and special conformal covariance have not been established. The latest work gives finite perturbation certificates and a conditional growing weakening window, not a positive critical response estimate.

## Latest: a weighted response norm removes the pointwise-potential premise

The [new theorem](../work/thermal-response-metric.md) uses a finite free zero-field pair-ferromagnetic graph, nonnegative source M, V=E M^2, D4=3V^2-E M^4, responses Q_e=Cov(M^2,sigma_i sigma_j), and B=||(G_ij^2)_D|| on all selected bond endpoints. The replica regression inequality gives A=sum_D(E M sigma_i)^4<=B V^2 with no inverse covariance or positive endpoint-potential requirement.

For arbitrary admissible reference amplitudes 0<=a_e<=K_e, k=max_i sum_(e incident i)a_e, the already proved sparse-bond theorem implies

\[
 \sum_e a_e Q_e^2\le 2D_4+8kBV\sqrt{D_4}.
\]

The proof uses Q_e^2<=2max(F_i^2,F_j^2)Q_e and an endpoint-safe inversion of the all-probability sparse certificate. CJN's published raw Ursell monotonicity remains an attributed input. A source outside the selected region, zero potentials, loops, nonuniform couplings and source exhaustion after deletion are permitted.

For a deterministic full or partial weakening 0<=h_e<=K_e, choose a_e>0 on its support and put Hcal=sum h_e^2/a_e. Then, with the source and vertex set fixed,

\[
 0\le L:=V(K)-V(K-h)
 \le\sqrt{\mathcal H}\,[2\sqrt{2D_4}+\sqrt{8kBV}D_4^{1/4}].
\]

Along K-theta h the amplitudes (1-theta)a remain admissible. The response bound produces an integrable endpoint singularity (1-theta)^(-1/2), so COMPLETE closing of selected edges is included. This is bond removal, not dropping the isolated spins. The same original-normalized bound controls any subsequent weakening inside any induced remainder, without a positive remaining variance floor.

Conversely an observed finite loss gives

\[
 D_4\ge\min\{L^2/(32\mathcal H),\ L^4/(1024\mathcal H^2 k^2B^2V^2)\}.
\]

This witness supplies no critical positive lower bound unless a nonvanishing actual response is independently established. Signed source variances can move in the opposite direction; their absolute changes are bounded by the positive-source loss. Finite dominated signed characteristic comparisons and one source-adapted FK coupling retain the full probe laws.

## A growing weakening window under fewer scaling assumptions

Select O(N^3) local bonds of uniformly bounded degree and positive original coupling. Keep chi_N fixed during changes, and suppose B_N<=C chi_N^2/N^3. Write epsilon_(4,N)=D4_N/V_N^2. The new relative loss bound is

\[
 [V_N-V_N(t_N)]/V_N\le C t_N\epsilon_{4,N}^{1/4},
 \qquad K_{N,e}(t_N)=K_{N,e}-t_N b_{N,e}/\chi_N,
\]

uniformly in deterministic nonnegative bounded profiles, as long as the final couplings remain ferromagnetic. This requires neither min_i F_i>0 nor a spin-covariance row-sum bound. The displayed bubble and local bond hypotheses are NOT established here on every critical scale.

If epsilon_(4,N)->0, strengths t_N may tend to infinity subject to t_N epsilon_(4,N)^(1/4)->0. Dominated source laws and their fixed mixed moments are then unchanged along any original convergent sequence with bounded variance. A response threshold of fixed positive relative size, if it exists, must be at least order epsilon_4^(-1/4). This is a conditional necessary delay, not a critical exponent or a proof that the threshold exists. No sharpness of 1/4 is claimed.

Adding the earlier reference-source plateau, bounded nonzero source variance and selected envelope Ghat_N(x,y)<=K|x-y|^(a-3), 3/2<a<2, gives full cell-field transport in local H^(-s), (3-a)/2<s<3/2. For an external random deleted set S_N followed by weakening, the squared field error is at most a constant times

\[
 [E\ell_N(S_N)+C t_N\epsilon_{4,N}^{1/4}]^{(a+2s-3)/a}.
\]

For m_N unweighted successive source-current deletions, use E ell_N<=2m_N delta_N, delta_N=epsilon_(4,N)/2. One coupling to the final model gives a vanishing error when BOTH m_N delta_N and t_N delta_N^(1/4) vanish. Fresh final fields, external histories, and current-generating replicas remain different objects. Singular boundary traces or contact observables are not covered.

A guard uses n=m^8 independent dimers at tanh K=1/2 and source n^(-1/2)sum sigma. They have V=3, D4=15/n, B=5/4. Weakening each edge by atanh(m^(-3)) has t_m=chi h_m asymptotic to m for chi=sqrt(n), and obeys the new growing-window condition. Relative source loss tends to zero, but a midpoint test of the independent bond-product average gives microscopic TV at least 1-8/(n g_m^2), tending to one, with g_m=3m^(-3)/(4-2m^(-3)). This finite product family is not the critical cubic model and does not show exponent sharpness.

## Earlier results and original obligations retained

The [previous thermal-tilt theorem](../work/weak-thermal-tilt-independence.md) maintains a source-potential floor using a spin row sum and gives the STRONGER fixed-window O(sqrt(D4)) rate under its additional hypotheses. Its two-sided energy exponential moments prove full limiting energy/spin independence and invariance under fixed weak tilts. The new growing window is obtained directly from response norms; it does not assert uniform exponential density integrability at growing strength, extend to strengthening, identify the energy law, or replace that independence theorem. The restored [thermal-curvature kernel](../work/thermal-curvature-kernel.md), [microscopic energy/Wick-square distinction](../work/microscopic-energy-and-wick-square.md), and [restoration record](../input/restored-thermal-energy-2026-10-04.json) retain their statements.

[Finite bond resummation](../work/finite-bond-resummation.md), [diffuse tree guard](../work/branching-source-response-guard.md), [sparse dilution](../work/sparse-bond-response.md), [published Ursell control](../work/ursell-monotonicity-domain-control.md), and [many source deletions](../work/many-source-deletions.md) keep their precise scopes. Neither bounded degree nor nondegenerate source ratio alone proves an energy-response lower bound.

[Parity-core comparison](../work/parity-core-source-comparison.md), [optimal cut allocation](../work/optimal-cut-allocation.md), [electrical contact](../work/electrical-source-contact.md), [sequential occupations](../work/sequential-occupation-and-contact.md) and [boundary screening](../work/boundary-prediction-and-screening.md) remain parallel routes. The conditional Brownian occupation law is not convergence of paths or absorbing domains. Positive native contact and averaged absorption estimates remain unproved. [Selected scales](../work/selected-bubble-source-scales.md) and [operator tangents](../work/overlap-operator-tangent.md) retain their strict growth and separated-convergence assumptions. Infinite-state marginals are not replaced by same-size finite free boxes. Earlier channel/posterior routes and restoration mappings remain accessible through the [research ledger](../work/research-ledger.md).

## Verification

The standalone [checker](../checks/check_thermal_response_metric.py) directly enumerates finite spin laws on ten models and their induced, weakened graphs. It checks the replica source envelope, weighted response norm, complete and heterogeneous weakening certificates, inverted response witnesses and signed-probe comparisons. The final report uses exact integer/Fraction arithmetic, with radical and transcendental inequalities accepted through proved rational enclosures. Actual atanh coupling distances are only upper-bounded in positive costs, not substituted into identities. Small direct dimer products and all-size algebra check the TV guard.

See [report](thermal-response-metric-checks.json), [sources](../input/sources/thermal-response-metric.json), [self-review](../work/review-thermal-response-metric.md), and [ledger](../work/thermal-window-ledger.md). The original sparse-bond and scalar thermal-curvature checkers were rerun from unchanged bytes and reproduced their reports. The new checker is rerun and clean-replayed before publication. Other historical suites are not claimed rerun. General results rest on written proofs and explicit primary inputs; no independent-agent, proof-assistant or literature-wide novelty certification is claimed.

The next substantive input is a finite thermal-response lower bound on the prescribed cubic critical sequence, or another positive-defect mechanism. The original four conformal-limit obligations remain unproved. All changes stay within this continuation unit.
