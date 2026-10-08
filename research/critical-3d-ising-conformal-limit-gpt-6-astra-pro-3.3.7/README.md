# Ising 3.3.7

## Current state

The complete target in [input/problem.md](input/problem.md) remains open. This unit follows [ENTRY.md](ENTRY.md) and retains the full requirements: fixed pure-power normalization, convergence on the complete real mesh in tempered distributions and all Schwartz mixed moments, non-Gaussianity, full OS properties, off-diagonal regularity, and full Möbius covariance.

**Current batch:** [Batch 003 — response scales and Gaussian cluster cancellation](output/batch-003.md).  
**Prior batches:** [Batch 002 — positive dynamic source law and transfer boundaries](output/batch-002.md); [Batch 001 — quadratic sources and boundary information](output/batch-001.md).

Batch 003 starts from remote main `dcf15c53ab9b5da2c509c1e71ac56d37c896b5ef`. In the **specified original infinite critical free state**, it localizes the fourth-deficit response beyond every subdiffusive time on a sequence of susceptibility record scales, without assuming a critical exponent. It also gives an actual finite Ising family in which a macroscopic ordinary FK cluster coexists with a Gaussian spin limit through exact variance compensation. The scale-uniform negative covariance needed for a non-Gaussian witness remains missing.

## Batch 003 results

| Result | Status and scope | Complete proof |
| --- | --- | --- |
| \(\mathbb Q_N(\mathcal T\le t)\le C\chi_{\lceil\sqrt{1+t}\rceil}/\chi_{\lfloor N\rfloor}\), and record scales \(N_k\) with \(\mathbb Q_{N_k}(\mathcal T\le t_k)\to0\) for every \(t_k=o(N_k^2)\) | Proved for the original all-real-scale Gaussian probe, with a subsequence conclusion at diffusive scale. The local-polynomial estimate is explicitly adopted from the checked equal-status unit-2 proof. No static exponent or infrared bound is assumed. | [Response scales](work/response-scales.md) |
| \(\int_0^{t_k}|\operatorname{Cov}(R_{N_k,s},Y_{N_k}^2)|ds\to0\) on the same scales | Proved using the joint positive law and a uniform fourth moment of its endpoint, paid by the single-spin zero-bias chord. The unresolved fourth deficit is localized to the remaining late-time expectation, with an explicit error. | [Covariance localization](work/response-scales.md#5-early-times-contribute-vanishing-signed-covariance) |
| Ordinary-FK \(ES_4\to3\), \(\operatorname{Var}S_2\to2\), but \(D\to0\); selected radius \(\chi_3\) and \(U\chi_3\sim N(0,1)\) | Proved for positive-source Curie–Weiss pair ferromagnets with \(J_n=(1-n^{-\alpha})/n\), \(1/3<\alpha<1/2\). Sharp obstruction to graph-uniform \(D\ge cES_4\), not a cubic-model counterexample. | [Cluster zero bias](work/cluster-stein.md), [Gaussian input](work/mean-field-cancellation.md) |
| General mixed-spectrum response identity; all-time sign for at most two source sites on finite graphs or in the specified infinite critical state, and for finite maximum-degree-two graphs | Proved in the stated zero-field ferromagnetic settings. Complete monotonicity fails on a three-site cubic path, and monotone decay fails on a four-leaf cubic star. Two explicit cone candidates also fail. The general actual-orbit sign is still undecided here. | [Time response](work/time-response.md) |
| Strict positive-source overlap with the simple finite gap mode; homogeneous critical cubic pendant graphs with exponentially small source mass at the global relaxation time | Proved. The qualitative monotone-eigenfunction principle is credited to Peres/Nacu and Salez. The attenuation formula retains the real degree-one endpoint boundary condition. | [Quantum and source spectrum](work/quantum-response.md) |

These are exact source interfaces, scoped obstructions and a native subsequence constraint. None provides the missing non-Gaussian gap, fixed pure-power normalization or full conformal scaling limit.

## Retained batch 002 results

| Result | Status and scope | Complete proof |
| --- | --- | --- |
| Positive heat-bath source law with source-pair marginal \(a_i a_jG(i,j)\), zero-bias chord, and \(D_f=-3\operatorname{Cov}(T_f,Y_f^2)+2B_f\) | Proved in finite zero-field ferromagnetic models and the prescribed critical infinite state for positive \(\ell^1\) sources. No infinite-volume \(L^2\) Poisson inverse is assumed. | [Semigroup and Stein](work/semigroup-stein.md) |
| Critical response mass before \(t_N=o(\chi_{\lfloor N\rfloor})\) tends to zero; zero fourth deficit iff response-weighted source law is asymptotically close in \(W_2\) when \(\|a_N\|_\infty\to0\) | Proved for the all-real-scale Gaussian probe and the stated positive-source class. No rate for susceptibility, dynamic exponent or non-Gaussian lower bound is obtained. | [Time and transport](work/semigroup-stein.md) |
| Exact discrete derivative operator, negative original killing on a critical local pattern, and finite positive Doob repair | Proved for the actual marked Ising environment. The repair has a global Poisson weight whose susceptibility-weighted mean diverges in critical free boxes. | [Configuration potential](work/configuration-potential.md) |
| Inverse covariance is not nearest-neighbor on the induced free cube, for every positive coupling | Exact negative entries at distances two and three. This is not a counterexample to an inverse-M sign property. | [Cube precision](work/configuration-potential.md) |
| Strictly positive source-coset polynomial stable/Lorentzian iff forest; homogeneous FK polynomial Lorentzian iff forest for \(q\ge2\) | Complete finite simple-graph classifications. They exclude direct Hodge/stability transfer on these exact polynomials at the physical \(q=2\), not a different auxiliary construction. | [Code structure](work/code-structure.md) |
| Exact monopole dictionary with finite boundary and homology sectors; flat multiplicity cancellation; curvature nonassociation on the induced cube | Finite identities and counterexample proved. Fixed strings pass to the prescribed free state; growing strings require a new estimate. | [Dual gauge surface](work/dual-surface.md) |

The semigroup/Stein and Doob mechanisms have standard antecedents, explicitly credited in the proofs. The contribution here is their exact Ising implementation, normalization, rigorous original-state passage, and scoped failure mechanisms. No literature-wide novelty claim is made.

## Concrete next estimate

For every real \(N\ge1\), define
\[
w_N(x)=e^{-|x|^2/(2N^2)},\quad
V_N=E\Big(\sum_xw_N(x)\sigma_x\Big)^2,\quad
Y_N=\sum_x\frac{w_N(x)}{\sqrt{V_N}}\sigma_x.
\]
Let \(T_N\) be the nonnegative heat-bath response in the [proof](work/semigroup-stein.md), with \(ET_N=1\). Then
\[
3-EY_N^4
=-3\operatorname{Cov}(T_N,Y_N^2)
+O\!\left((N^3\chi_{\lfloor N\rfloor})^{-1}\right).
\]
A proof of
\[
\limsup_{N\to\infty}\operatorname{Cov}(T_N,Y_N^2)<0
\]
would provide a persistent fourth deficit. This remains unproved. The variance normalization here is not the fixed \(c\,a^{3-\Delta}\) normalization required in the full problem.

Batch 003 makes the time range more precise. On its susceptibility record scales, for every \(t_k=o(N_k^2)\),
\[
3-EY_{N_k}^4
=-3E_{\mathbb Q_{N_k}}\big[(Y_{N_k}^2-1)
                  \mathbf1_{\{\mathcal T>t_k\}}\big]+o(1).
\]
The early-time **absolute** covariance integral tends to zero. The needed step is a strictly negative, scale-uniform late-time expectation for these actual configuration-dependent gradients, and eventually control on the full real mesh. Their positivity and long times alone do not give that gap. A local even-observable self-averaging theorem cannot be applied directly to this nonlocal response.

The earlier quadratic-source formulation remains equivalent at the fourth-deficit level: prove a uniform bound on \(E e^{Y_N^2/2}\) for this original positive source. Batch 001 supplies sharp comparison inequalities, not the needed bound.

## Retained batch 001 results

| Result | Scope | Complete proof |
| --- | --- | --- |
| \(E e^{Y^2/2}\) bounded by sharp multiples of \(D^{-1/4}\), with finite-source crossover | Actual symmetric Lee–Yang laws, including original nonnegative Ising sources. The order and lower constant are inherited; the upper envelope and sharp upper constant are refined. | [Zero spectrum and quadratic source](work/zero-spectrum.md) |
| Positive fractional Poisson decoder, energy \((1-\Delta)R^{-2\Delta}\), strict finite-rank Gaussian boundary hierarchy | Covariance/realization theorem. Uniform transfer from the microscopic Ising plane algebra is unproved; the variational direction is retained. | [Boundary prediction and rank](output/plane-rank.md) |
| Fisher information \(G(2Re_1)\), Shannon information asymptotic to \(G(2Re_1)/2\) with explicit relative error | The specified critical state, using the inherited whole-plane factorization and established critical continuity. No decay exponent is obtained. | [Local-source information](work/information-flow.md) |

## Proof review and records

Every batch-003 main proof has an independent review:

- [Response-scales review](msg/response-scales-review.md), by modular_geometry.
- [Mean-field input review](msg/mean-field-cancellation-review.md), by zero_spectrum.
- [Cluster/Stein review](msg/cluster-stein-review.md), by root.
- [Time-response review](msg/time-response-review.md), by root.
- [Quantum-response review](msg/quantum-response-review.md), by information_flow.

The [batch-003 synthesis review](msg/batch-003-review.md), by information_flow, separately checks the final report and source ledger against these approved manuscripts without repeating their proofs.

The retained batch-002 reviews are:

- [Semigroup review](msg/semigroup-stein-review.md), by information_flow.
- [Configuration-potential review](msg/configuration-potential-review.md), by modular_geometry.
- [Code-structure review](msg/code-structure-review.md), by root.
- [Dual-surface review](msg/dual-surface-review.md), by zero_spectrum.

Current sources and identities are recorded in [source-003](input/source-003.json) and [manifest-003](output/manifest-003.json). Earlier records remain in [source-002](input/source-002.json), [manifest-002](output/manifest-002.json), [source-001](input/source-001.json), [manifest-001](output/manifest-001.json), and their batch reports. Earlier manifests record the corresponding historical versions of this index.

The reproducible finite checks and saved outputs are paired below:

| Check | Saved result |
| --- | --- |
| [Time covariance and cone certificates](check/time_response.py) | [JSON](check/time_response.json) |
| [Ordinary-FK and cluster zero bias](check/cluster_stein.py) | [JSON](check/cluster_stein.json) |
| [Gap mode and pendant attenuation](check/quantum_response.py) | [JSON](check/quantum_response.json) |
| [Semigroup/Stein identities](check/semigroup_stein.py) | [JSON](check/semigroup_stein.json) |
| [Marked potential and cube precision](check/configuration_potential.py) | [JSON](check/configuration_potential.json) |
| [Code support and FK Hessian](check/code_structure.py) | [JSON](check/code_structure.json) |
| [Gauge boundary and curvature](check/dual_surface.py) | [JSON](check/dual_surface.json) |
| [Prior plane calculation](check/plane_rank.py) | [JSON](check/plane_rank.json) |
| [Prior quadratic-source calculation](check/quadratic_tilt.py) | [JSON](check/quadratic_tilt.json) |

The calculations audit finite identities and numerical examples. Infinite-state statements rely on the written proofs and their explicit assumptions. Test parameter values are not estimates of a critical exponent or critical coupling.

All unit-owned concurrent work is retained. Other research units and shared repository files remain read-only. Publication uses the latest remote tree and a non-force expected-parent update; this local directory is a connector-backed isolated snapshot, not a complete Git checkout.

