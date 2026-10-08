# Ising 3.3.7

## Current state

The complete target in [input/problem.md](input/problem.md) remains open. This unit follows [ENTRY.md](ENTRY.md) and retains the full requirements: fixed pure-power normalization, convergence on the complete real mesh in tempered distributions and all Schwartz mixed moments, non-Gaussianity, full OS properties, off-diagonal regularity, and full Möbius covariance.

**Current batch:** [Batch 004 — scale density, cluster concentration and finite magnetic response](output/batch-004.md).  
**Prior batches:** [Batch 003 — response scales and Gaussian cluster cancellation](output/batch-003.md); [Batch 002 — positive dynamic source law and transfer boundaries](output/batch-002.md); [Batch 001 — quadratic sources and boundary information](output/batch-001.md).

Batch 004 starts from remote main 3a3508a4335e81173eb42b3517cce6b2e4fddad2. It proves an all-real-scale ordinary-FK short-pair variance bound, a positive-logarithmic-density set of real scales with heat-bath time/mark localization, and a fixed-field pulse certificate for the fourth deficit. A separate full-cubic force theorem rules out strong raw-source generator eigenfunction approximation while retaining the scalar nonlinear projection as the relevant unresolved observable. The positive non-Gaussian gap and complete conformal limit remain open.

## Batch 004 result

| Result | Status and scope | Complete proof |
| --- | --- | --- |
| \(\Xi(2N)\le8\Xi(N)\), and a real-scale set \(\mathcal E_\eta\) of lower logarithmic density at least \((1-\eta)/(3-\eta)\) | Proved in the original critical state by Gaussian covariance positivity and Pliss-type record counting. No bounded gaps, regular variation or full-mesh conclusion. | [Scale density](work/scale-density.md) |
| Slow heat-bath response and separated marks on \(\mathcal E_\eta\), with a joint signed localization error | Proved for the same positive joint law. The already reviewed unit-2 local correction is explicitly inherited. The remaining late endpoint expectation has no proved negative gap. | [Joint localization](work/scale-density.md) |
| \(\operatorname{Var}_\phi U_{N,r}\le C(r/N)^3\) for ordinary-FK short-pair mass | Proved for every real \(N,r\ge1\), without a critical exponent or susceptibility ratio. Concentration does not imply its mean vanishes. Centered variance fluctuations come from long pairs. | [Cluster flow](work/cluster-flow.md) |
| Small-cluster fourth mass and variance compensation can both be removed with an explicit error | Proved when \(q_{N,r}^2=EU_{N,r}^2\) is small; the scale-density set gives \(q_{N,r}=O((r/N)^\eta)\). The ordinary-FK law remains separate from the heat-bath endpoint law. | [Cluster truncation](work/cluster-flow.md) |
| \(D/9-2\sqrt p\le\rho(t)-m(1,t)\le D/6+2\sqrt p\), with no fixed Taylor remainder | Proved for actual positive variance-one sources, including fixed \(\ell^1\) sources in the critical state. Initial field \(a_x\), then original zero-field dynamics. The exact pulse time law tilts the zero-bias chord, not the endpoint. | [Finite pulse](work/mixed-response.md) |
| Strict microscopic force coefficient and failure of strong relative raw-source eigenfunction approximation | Proved on the full cubic lattice at every real source scale. It does not exclude Gaussian static/process limits or corrected observables. The weak scalar Stein identity has a vanishing error with no rate. | [Spectral bridge](work/spectral-bridge.md) |
| Finite tree violates \(D\ge ES_4\); actual two-time path law violates the FKG lattice condition | Exact scoped obstructions. Neither is a counterexample to the full critical cubic model or to the remaining actual response-covariance sign. | [Tree](work/cluster-flow.md), [two-time law](work/mixed-response.md) |

The four proofs have independent reviews. The batch report explains the remaining quantitative comparison; no variance-normalized source interface is substituted for the fixed-power field problem.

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

For every real \(N\ge1\), use
\[
 w_N(x)=e^{-|x|^2/(2N^2)},\quad
 V_N=E\Big(\sum_xw_N(x)\sigma_x\Big)^2,\quad
 Y_N=\sum_x\frac{w_N(x)}{\sqrt{V_N}}\sigma_x,\quad
 D_N=3-EY_N^4.
\]
Let \(\rho_N(t)=\langle Y_N,P_tY_N\rangle\), and prepare the actual initial source field by \(d\mu_{N,h}/d\mu=e^{hY_N}/Ee^{hY_N}\). Its post-pulse mean is \(m_N(h,t)=E_{\mu_{N,h}}P_tY_N\). Batch 004 proves
\[
 D_N/9-2\sqrt{1-\rho_N(t)}
 \le \rho_N(t)-m_N(1,t)
 \le D_N/6+2\sqrt{1-\rho_N(t)}.
\]
On the proved positive-logarithmic-density set \(\mathcal E_\eta\), the error tends to zero at \(t_N=N^2/\log N\). A positive uniform lower bound on the finite-pulse gap there would therefore give a fourth-deficit gap there. Neither lower bound is presently proved. Extending to the full mesh and obtaining the specified fixed normalization would still require new arguments.

The heat-bath formulation locates the deficit in a late endpoint-square expectation with separated source marks. The ordinary-FK formulation is
\[
 D_N=2E_\phi S_4-3\operatorname{Var}_\phi S_2.
\]
The new full-scale variance bound removes the fluctuating short-pair contribution; on \(\mathcal E_\eta\), small-diameter clusters can be removed from both terms with an explicit error. The still necessary estimate compares the surviving large-cluster fourth mass with its variance compensation. These FK and heat-bath configurations cannot be identified from their shared source-pair marginal.

The earlier negative-response covariance and quadratic-source formulations remain in the retained proofs. In particular, batch 001 compares \(Ee^{Y_N^2/2}\) to \(D_N^{-1/4}\). It gives comparison inequalities, not the required uniform quadratic-source bound.

## Retained batch 001 results

| Result | Scope | Complete proof |
| --- | --- | --- |
| \(E e^{Y^2/2}\) bounded by sharp multiples of \(D^{-1/4}\), with finite-source crossover | Actual symmetric Lee–Yang laws, including original nonnegative Ising sources. The order and lower constant are inherited; the upper envelope and sharp upper constant are refined. | [Zero spectrum and quadratic source](work/zero-spectrum.md) |
| Positive fractional Poisson decoder, energy \((1-\Delta)R^{-2\Delta}\), strict finite-rank Gaussian boundary hierarchy | Covariance/realization theorem. Uniform transfer from the microscopic Ising plane algebra is unproved; the variational direction is retained. | [Boundary prediction and rank](output/plane-rank.md) |
| Fisher information \(G(2Re_1)\), Shannon information asymptotic to \(G(2Re_1)/2\) with explicit relative error | The specified critical state, using the inherited whole-plane factorization and established critical continuity. No decay exponent is obtained. | [Local-source information](work/information-flow.md) |

## Proof review and records

Every batch-004 main proof has an independent review:

- [Scale-density review](msg/scale-density-review.md), by cluster_flow.
- [Cluster-flow review](msg/cluster-flow-review.md), by spectral_bridge.
- [Finite-pulse review](msg/mixed-response-review.md), by root.
- [Spectral-bridge review](msg/spectral-bridge-review.md), by root.

The [batch-004 synthesis review](msg/batch-004-review.md), by spectral_bridge, checks the report, ledger and current index against the approved scopes without repeating the proofs.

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

Current sources and identities are recorded in [source-004](input/source-004.json) and [manifest-004](output/manifest-004.json). Earlier records remain in [source-003](input/source-003.json), [manifest-003](output/manifest-003.json), [source-002](input/source-002.json), [manifest-002](output/manifest-002.json), [source-001](input/source-001.json), [manifest-001](output/manifest-001.json), and their batch reports. Earlier manifests record the corresponding historical versions of this index.

The reproducible finite checks and saved outputs are paired below:

| Check | Saved result |
| --- | --- |
| [Short-pair concentration, bridge and tree](check/cluster_flow.py) | [JSON](check/cluster_flow.json) |
| [Local force and conditional orthogonality](check/spectral_bridge.py) | [JSON](check/spectral_bridge.json) |
| [Pulse chord and finite-time lattice condition](check/mixed_response.py) | [JSON](check/mixed_response.json) |
| [Time covariance and cone certificates](check/time_response.py) | [JSON](check/time_response.json) |
| [Ordinary-FK and cluster zero bias](check/cluster_stein.py) | [JSON](check/cluster_stein.json) |
| [Gap mode and pendant attenuation](check/quantum_response.py) | [JSON](check/quantum_response.json) |
| [Semigroup/Stein identities](check/semigroup_stein.py) | [JSON](check/semigroup_stein.json) |
| [Marked potential and cube precision](check/configuration_potential.py) | [JSON](check/configuration_potential.json) |
| [Code support and FK Hessian](check/code_structure.py) | [JSON](check/code_structure.json) |
| [Gauge boundary and curvature](check/dual_surface.py) | [JSON](check/dual_surface.json) |
| [Prior plane calculation](check/plane_rank.py) | [JSON](check/plane_rank.json) |
| [Prior quadratic-source calculation](check/quadratic_tilt.py) | [JSON](check/quadratic_tilt.json) |

The three stopped batch-004 exploratory scans are preserved as explicitly optional scripts with an [archive and provenance record](check/mixed_response_probe.json). They are not run by the default checker and supply no general sign theorem.

The calculations audit finite identities and numerical examples. Infinite-state statements rely on the written proofs and their explicit assumptions. Test parameter values are not estimates of a critical exponent or critical coupling.

All unit-owned concurrent work is retained. Other research units and shared repository files remain read-only. Publication uses the latest remote tree and a non-force expected-parent update; this local directory is a connector-backed isolated snapshot, not a complete Git checkout.

