# Research status

Updated 2026-10-04. The [fixed target](../input/problem.md) remains unresolved: critical non-Gaussianity, pure-power normalization, full spin-field limit uniqueness and special conformal covariance have not been established. The latest result is a conditional logarithmically growing two-sided thermal window on vertex-transitive graphs. It is not a free-state critical lower bound.

## New finite theorem: symmetry closes the actual strengthening path

The [bootstrap note](../work/transitive-thermal-bootstrap.md) fixes a finite n-vertex graph and positive pair couplings invariant under a vertex-transitive group. Its degree is d, its initial susceptibility is chi0, and the source is M=(n chi0)^(-1/2)sum sigma, so v(0)=E M^2=1. Strengthen EVERY original edge by t/chi0, leaving the source and normalization fixed. Then

\[
 v(t)=chi_t/chi0,\quad D(t)=3v(t)^2-E_tM^4,
 \quad B(t)=\|G_t\circ G_t\|=\operatorname{tr}(G_t^2)/n.
\]

The alternating sixth-Ursell sign and the covariance trace inequality give

\[
 D'\le4d vD,\qquad B'\le2d vB.
\]

The first is the exact four-slot tensor derivative minus a nonnegative sixth-cumulant contraction. The second does not assume G and graph adjacency commute or that the covariance derivative satisfies a Loewner inequality. The sign theorem is attributed to Shlosman as recorded in CJN (6); CJN (7) supplies raw monotonicity elsewhere.

At every strengthened model, the inherited sparse-bond theorem remains admissible with a constant reference amplitude a<=min K. Transitivity gives F_i^2=(chi0/n)v^2 and A=(chi0^2/n)v^4. With m0=chi0^2/n,

\[
 0\le v'\le D/(a m0 v^2)+4d\sqrt{BD/m0}.
\]

Write S(t)=int_0^t v, alpha=D0/(a m0), beta=4d sqrt(B0D0/m0). Then D<=D0 exp(4dS), B<=B0 exp(2dS) and v'<=alpha exp(4dS)+beta exp(3dS). For any r>1, define

\[
 E_r(t)=\frac{\alpha}{4dr}(e^{4drt}-1)+\frac{\beta}{3dr}(e^{3drt}-1).
\]

If E_r(T)<r-1, then v(t)<=1+E_r(t)<r throughout [0,T], with D(t)<=D0 exp(4drt) and B(t)<=B0 exp(2drt). The entire finite certificate is computed from original data. The old one-shot resolvent has radius t<1/d here; the new first-crossing test can certify a larger interval. The resolvent pole is not identified with a physical transition.

## Conditional logarithmic enhancement and arbitrary signed patterns

For a sequence with n->infinity, degree d<=d_*, uniform a>0, assume EXPLICITLY

\[
 B0_N\le C_B\chi0_N^2/n_N,\qquad D0_N\to0.
\]

For each fixed 0<gamma<1/(6d_*), T_N=gamma log(1/D0_N) obeys

\[
 \sup_{t\le T_N}(v_N(t)-1)\le C D0_N^{1/2-3d_*gamma},
 \quad\sup_{t\le T_N}D_N(t)\le C D0_N^{1-4d_*gamma},
 \quad\sup_{t\le T_N}B_N(t)\le C B0_N D0_N^{-2d_*gamma}.
\]

A first pass with r>1 ensures S(t)-t=o(1); a second pass removes r from these final exponents. At gamma=1/(12d_*), the variance and defect powers are 1/4 and 2/3. No sequence meeting the assumptions at the actual 3D critical point is asserted.

Every deterministic profile |u_e|<=T_N/chi0_N is between uniform K-T_N/chi0_N and K+T_N/chi0_N. The previous complete-weakening estimate controls the lower endpoint and the new bootstrap controls the upper one. The intermediate graph need NOT remain transitive. Uniformly over all signs,

\[
 |V(K+u)-1|\le L_N=C[D0_N^{1/2-3d_*gamma}
       +\log(1/D0_N)D0_N^{1/4}]\to0,
 \qquad D(K+u)\le C D0_N^{1-4d_*gamma}.
\]

The normalized defect uses its actual variance and is at most the latter bound divided by (1-L_N)^2. Lower-endpoint ferromagnetism follows eventually from D0>=2/(n chi0^2)>=2/n^3 and chi0>=sqrt(n/C_B), hence T_N/chi0_N->0. No critical exponent is presumed.

One source-adapted FK coupling for each profile gives squared error at most 4L_N sum_j c_j^2 for any fixed probes |z_i^j|<=c_j/(sqrt(n chi0)). It preserves both full spin marginals but is not a small total-variation assertion or a supremum over all profiles. Finite pairing bounds transfer fixed mixed moments.

For nearest-neighbor three-dimensional periodic boxes, d=6 and the explicit window is log(1/D0)/72. Summing the SAME coupling over Fourier tests transports the complete cell field in H^(-s)(T^3) for every s>3/2, with squared error bounded by 4L_N times the finite Fourier weight sum. Tightness follows in this coarse topology by a stronger Sobolev norm and compact embedding. The constant Fourier mode converges to N(0,1), by variance normalization and the finite Wick-deficit bound. The full spatial covariance, uniqueness and nonconstant spatial fluctuations are not identified; a constant Gaussian field is not excluded by this result alone.

## Essential boundary and hypothesis restrictions

Vertex transitivity is used in exact equal-row identities; regularity alone is insufficient. Finite boxes with free boundary and the specified infinite-volume critical FREE state do not automatically share this closure. The three-vertex free path has row sums (1+t+t^2,1+2t,1+t+t^2), making that obstruction explicit. A bulk/boundary estimate that permits replacing symmetry is still missing. No free-to-periodic comparison is supplied.

This theorem is geometrically more restrictive than the preceding general-graph fixed signed neighbourhood, although it allows a growing strengthening multiplier. It does not supersede the previously larger one-sided weakening window, prove an optimal logarithmic coefficient, guarantee microscopic Gibbs-density uniform integrability at growing strength, or produce a positive critical response.

## Earlier results retained

The [general Ursell resolvent](../work/ursell-resolvent-strengthening.md) and [fixed signed box](../work/signed-thermal-neighbourhood.md) retain their original source pullback, sixth-sign and comparison-radius hypotheses. The Curie--Weiss fourth-power sharpness and variance-change guards are unchanged. [Complete weakening](../work/thermal-response-metric.md), [weak thermal tilts and energy/spin independence](../work/weak-thermal-tilt-independence.md), [scalar curvature](../work/thermal-curvature-kernel.md) and [microscopic energy/Wick square](../work/microscopic-energy-and-wick-square.md) retain their distinct scopes. Strengthening-smallness propagation is not a positive original-defect lower bound.

[Sparse response](../work/sparse-bond-response.md), [finite resummation](../work/finite-bond-resummation.md), [diffuse tree guard](../work/branching-source-response-guard.md), [many deletions](../work/many-source-deletions.md), [parity cores](../work/parity-core-source-comparison.md), [optimal cuts](../work/optimal-cut-allocation.md), [electrical contact](../work/electrical-source-contact.md) and [boundary screening](../work/boundary-prediction-and-screening.md) remain parallel routes. Conditional occupation laws do not identify absorbing domains. Selected-scale growth and separated covariance assumptions, free-state versus finite-box distinctions, and historical restorations remain accessible from the [research ledger](../work/research-ledger.md).

## Verification and immediate obligation

The [new checker](../checks/check_transitive_thermal_bootstrap.py) treats ten finite symmetric models, including cycles, an anisotropic cube and a disconnected transitive union. It directly differentiates spin moments, independently evaluates sixth cumulants by even partitions, checks trace/bubble and scalar-response inequalities, and certifies finite barrier and signed-profile bounds. A separate cycle formula checks susceptibility and bubble. Small-defect scalar parameter tests, including values past the old resolvent radius, are explicitly abstract and are not claimed to be realizable Ising data.

The final report contains 10,276 spin configurations, 240 independent mixed-cumulant computations, 200 scalar differential checks, 90 finite barrier certificates, 60 signed-window certificates and 180 signed-probe comparisons. Exponentials, radicals and actual atanh increments are controlled by rational enclosures; no floating spectral acceptance is used. See the [report](transitive-thermal-bootstrap-checks.json), [source record](../input/sources/transitive-thermal-bootstrap.json), [self-review](../work/review-transitive-thermal-bootstrap.md), and [ledger](../work/transitive-thermal-ledger.md).

The unchanged sparse-bond, complete-weakening and strengthening checkers reproduce their original reports. The new script is rerun, byte-compared and clean-replayed before publication. Other historical suites are not claimed rerun. All-size and limiting statements rest on written arguments and explicit inputs; no independent-agent, proof-assistant or literature-wide novelty certification is claimed. All writes stay within this unit.

The remaining substantive task is a positive response/contact/absorption estimate for the actual cubic critical sequence, or a way to remove the symmetry/boundary restrictions of this bootstrap. Critical non-Gaussianity, pure-power normalization, full-limit uniqueness and special conformal covariance remain unproved.
