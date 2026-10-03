# Research status

Updated 2026-10-04. The [fixed target](../input/problem.md) remains unresolved: critical non-Gaussianity, pure-power normalization, full spin-field limit uniqueness and special conformal covariance have not been established. The new conditional result strengthens energy/spin decoupling; it does not exclude or construct a critical Gaussian branch.

## Latest finite result: stability along actual thermal tilts

The [new theorem](../work/weak-thermal-tilt-independence.md) fixes a nonnegative source M, its original variance V and raw fourth defect D4 on a finite zero-field free pair-ferromagnetic graph. Select edges with positive coupling lower bound k_-, selected degree d, endpoint potentials in [f_-,f_+] with f_->0, spin row sum R_G, squared-correlation norm B and A=sum F_i^4. For 0<=b_e<=b_* put E_b=chi^(-1)sum b_e(sigma_i sigma_j-G_ij) and K_e(t)=K_e-t b_e/chi. This is an exact Gibbs tilt by exp(-t E_b), not an observation channel.

An endpoint-safe consequence of the prior sparse-bond theorem is Acal<=D4+4k sqrt(B A D4). With a0=k_-/4, define

\[
 t_* = \min\{\chi k_-/(2b_*),\ \chi f_-/(2d b_* R_G f_+)\},
 \qquad C_H={4b_*\over a_0\chi f_-^2}[D4+4a_0d\sqrt{BA D4}].
\]

Throughout 0<=t<=t_*, the potentials stay above f_-/2 and V(0)-V(t)<=t C_H. The proof uses the explicit derivative Cov(M sigma_i,sigma_j sigma_k)<=F_j G_ik+F_k G_ij to establish that floor, then applies raw CJN monotonicity and the sparse theorem at the deformed couplings. No finite-volume Taylor remainder or circular stability assumption is used.

For positive scalar C2 observables the response is at most ||phi''|| t C_H/2 by the restored source-specific martingale. For signed probes |h|<=c w, the indexed finite Wick-deficit comparison with the TWO actual variances gives

\[
 |E_t e^{iuM_h}-E_0e^{iuM_h}|
 \le c^2u^2t C_H/2+(c^4u^4 D4/8)e^{c^2Vu^2/2}.
\]

This is not a signed-source convex-order or microscopic total-variation statement.

## Uniform exponential energy moments

Let Gamma=G_D and J_ij=b_ij/(2chi), with zero diagonal, T=Gamma^(1/2) J Gamma^(1/2), Lambda=||T|| and H2=tr(T^2). T can be indefinite. The finite bounds are

\[
 E e^{sE_b}\le e^{-s\operatorname{tr}T}\det(I-2sT)^{-1/2}
 \le e^{s^2H2/(1-2s\Lambda)}\quad(2s\Lambda<1),
 \qquad 1\le E e^{-tE_b}\le e^{t^2H2}\quad(K(t)\ge0).
\]

The positive bound sums raw nonnegative-coefficient Wick comparisons; the negative bound integrates the log-normalizer's variance along the actual weakening path. Bounds Lambda<=d b_* R_G/(2chi) and H2<=d^2 b_*^2 sum_D G_ij^2/(4chi^2) do not require commuting matrices. Signed profiles are split and Holder is used. A common ferromagnetic interval is required for the uniform two-sided neighborhood.

## Conditional independence and thermal stability

Assume the explicitly selected scale conditions: w_(N,i)=(N^3 chi_N)^(-1/2)f(i/N) with fixed nonnegative smooth f; bounded V_N; chi_N->infinity; m_N=chi_N^2/N^3 bounded below; O(N^3) selected endpoints; F_(N,i) between fixed positive multiples of sqrt(chi_N/N^3); R_(G,N)<=C chi_N; and B_N<=C m_N. Selected couplings and degrees have uniform bounds as in the finite theorem. These premises are not proved for every critical scale. The two-point ROW bound is explicit, not inferred just from a bubble norm.

Then t_* has a positive N-independent lower bound, C_H<=C sqrt(D4_N), and the energy exponential constants are uniform. If additionally D4_N->0, every joint subsequential limiting vector of bounded-profile bare energies is INDEPENDENT of the controlled local spin field. A separate Gaussian assumption is unnecessary for this deduction: indexed Wick-deficit estimates Gaussianize convergent dominated spin probe vectors. Existence, uniqueness and nondegeneracy of the full field limit remain distinct issues.

The proof establishes mixed Laplace/Fourier factorization on an open cone of small positive energy parameters. Uniform exponential moments allow passage to the joint limit; analytic uniqueness of the Laplace transform gives independence. It does not infer independence from vanishing covariance or from the previous zero-conditional-mean theorem. Signed energy profiles follow by jointly treating positive and negative parts. With the separately stated energy-field tightness, countable tests give independence of the two local field sigma-fields. The energy can be zero or an unidentified independent field; no energy Gaussianity or positive energy variance is proved.

Consequently local perturbations K_N+s b_N/chi_N, for small fixed signed s and uniformly bounded signed b_N, have the same spin limit under these premises. For nonnegative b_N, every fixed weakening t>=0 also preserves the limit; the negative exponential bound at 2t supplies the required uniform integrability. There is no growing-t statement, no quantitative rate at all t, and no assertion about uniform-temperature changes of the whole infinite lattice. A nontrivial thermal-response lower bound at this scale would contradict the premises but has not been established.

The restored [mesoscopic Wick-square theorem](../work/microscopic-energy-and-wick-square.md) remains a contrast: on its Gaussian tangent, D4_N epsilon_N^(-6)->0 produces the same-replica Wick square, a spin-measurable composite with nonzero source response. The independent bare energy cannot equal that composite at fixed normalization. Excluding a growing renormalization or identifying a nondegenerate microscopic energy/composite correspondence is still a substantive missing step.

## Restoration and concurrent results retained

All nine original files from local `ced43862b580ea7bd6d8159b2da47806d4e0c225` are now published as `f04a86071daa41ea6300e8e66b72d6439d16d6f1`, above actual main `7dcbbf1f09d93149a63ffbd3be8290d8d58a7df4`. See [restoration mapping](../input/restored-thermal-energy-2026-10-04.json). Original blobs and the prior thermal report match exactly; this record supersedes historical unpushed wording. No explicit plugin-cache deletion is claimed.

The concurrent [finite-bond theorem](../work/finite-bond-resummation.md) retains its exact loss tanh(a)Q_e/[1-tanh(a)G_e], raw-defect square budgets and improved dilution certificate. The [diffuse binary-tree guard](../work/branching-source-response-guard.md) has fixed degree and coupling, divergent bubble, nondegenerate source ratio and vanishing all-bond response efficiency, while its source limit is non-Gaussian. It excludes an overly general efficiency premise, not the cubic critical problem. The present row/potential scale assumptions remain explicit.

The [parity-core comparison](../work/parity-core-source-comparison.md) and [optimal minimum-cut hierarchy](../work/optimal-cut-allocation.md) remain intact, including source averaging and conditional BK requirements. No critical odd-core meeting or finite-cut lower bound is supplied here. [Many deletions](../work/many-source-deletions.md), [occupation resolvents](../work/source-occupation-resolvent.md), [boundary screening](../work/boundary-prediction-and-screening.md), [selected scales](../work/selected-bubble-source-scales.md) and all preceding records retain their conditions. Infinite-state window marginals are not same-size free boxes; Brownian occupation limits are not absorbing-domain limits. Earlier routes remain linked through the [research ledger](../work/research-ledger.md).

## Verification and remaining task

The [new checker](../checks/check_weak_thermal_tilt.py) treats ten finite models and twenty profile cases. It independently reconstructs forty complete Gibbs-reweighted spin laws; checks 240 finite interval inequalities, 720 signed-probe variance comparisons and 692 deformed correlations; compares 180 raw energy moments with Gaussian bounds, including 54 moment identities obtained separately by Wick pairing; and certifies 200 exponential inequalities by exact rational interval arithmetic, plus forty mixed-transform bounds. Gaussian determinants use rational elimination, not rounded eigenvalues. Exponential enclosures use a proved remainder and positive interval squaring. Exact signed-coefficient and zero-conditional-mean counterexamples prevent invalid shortcuts.

See [report](weak-thermal-tilt-checks.json), [sources](../input/sources/weak-thermal-tilt.json), [self-review](../work/review-weak-thermal-tilt.md), and [ledger](../work/thermal-tilt-ledger.md). The new, restored thermal and original sparse reports are reproduced locally and byte-compared; other historical suites are not retrospectively certified. The infinite/conditional results rest on the written proof, not finite extrapolation. No independent-agent, proof-assistant or literature-wide novelty claim is made. All writes remain in the continuation unit.

The remaining energy task is a nonvanishing microscopic response or an operator correspondence ruling out this decoupling, under the actual critical cubic model. Native contact and boundary absorption remain parallel alternatives. None of the four original conformal-limit obligations is completed by this batch.
