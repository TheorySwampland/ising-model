# Ising 3.3.7

## Current state

The complete target in [input/problem.md](input/problem.md) remains open. This unit follows [ENTRY.md](ENTRY.md) and retains the full requirements: fixed pure-power normalization, convergence on the complete real mesh in tempered distributions and all Schwartz mixed moments, non-Gaussianity, full OS properties, off-diagonal regularity, and full Möbius covariance.

**Current batch:** [Batch 005 — spatial signs, conditional Gaussian noise and exact memory](output/batch-005.md).  
**Prior batches:** [Batch 004 — scale density, cluster concentration and finite magnetic response](output/batch-004.md); [Batch 003 — response scales and Gaussian cluster cancellation](output/batch-003.md); [Batch 002 — positive dynamic source law and transfer boundaries](output/batch-002.md); [Batch 001 — quadratic sources and boundary information](output/batch-001.md).

Batch 005 starts from remote main 6ac696c7e1ecafc6ddc04e4adf7816524c38bdde. It proves spatial restrictions on ordinary-FK Gaussian compensation, a quantitative local-average rate, a conditional-force white-noise limit and positive dynamical memory, and exact translation contacts with a finite-local-current obstruction. A separately reviewed Hodge supplement constructs the minimum-norm nonlocal contact current and its Gaussian limit. Every assertion concerns the stated original model or an explicitly identified finite calibration. The positive non-Gaussian gap and complete conformal limit remain open.

## Batch 005 results

Here \(r_{m,N}=E[S_2-\sum_{j\le m}W_{(j)}^2]\) is the expected ordinary-FK variance outside the \(m\) largest source-weighted clusters, and \(D_N=3-EY_N^4\) for the Gaussian source defined below.

| Result | Status and scope | Complete proof |
| --- | --- | --- |
| \(6KD_N^{1/4}+2\sqrt2K\sqrt{r_{1,N}}\ge\sqrt{2/\pi}(2-\sqrt3)\) | Original critical free state, every sufficiently large real scale. Spatially weakly correlated positive probes cannot be exhausted by one common cluster color if the spin deficit is small. | [Spatial cluster compensation](work/cluster-compensation.md) |
| \(ES_4\le3-\delta\), \(\operatorname{Var}S_2\le2-\delta\), and \(D_N+r_{m,N}\ge c_m\) for every fixed \(m\) | Excludes the earlier single-cluster Curie–Weiss compensation mechanism in the original spatial model. No uniformity in \(m\), no \(D_N>c\), and no \(ES_4\to0\) conclusion. Fixed higher cluster moments also have strict absolute ceilings. | [Finite-sign constraint](work/cluster-compensation.md) |
| \(N^{-1/2}\) \(L^2\) concentration for any bounded local observation under the stated signed, decaying weights | All real scales; classical signed infrared bound plus an explicit four-FKG covariance comparison. Gives a quantitative common \(L^2(\mathbb R^3)\) cylinder noise metric. No drift, semigroup or Mosco convergence. | [Local noise](work/local-noise.md) |
| \(a^{3/2}\sum_x\varphi(ax)(\sigma_x-m_x)\Rightarrow\sqrt\kappa\,\mathscr W\) | Full real-mesh strong-\(\mathcal S'\) convergence and all Schwartz mixed moments. Leading Gaussian force separates from fixed-scale real \(\ell^1\) slow linear spin sources with vanishing coefficient square sum; spin moment conclusions retain their own UI hypothesis. | [Gaussian force](work/effective-memory.md) |
| Positive exact orthogonal memory and a fixed Laplace gap at the bare energy clock | Closed-form construction on the original infinite Hilbert space. Excludes covariance \(e^{-\tau}\), and hence unit-rate stationary scalar OU, at time \(\tau/d_N\). Other clocks, rates and Gaussian processes with memory remain possible. | [Exact memory](work/effective-memory.md) |
| Correct translation contact with \(O(a^{2-2\Delta})\) error at every target \(\Delta<1\) | No scaling-law assumption. Every nonzero finite affine score multiplier fails to be a pointwise finite local divergence. The unrenormalized contact insertion has a non-tight Gaussian sector. This is not a no-stress-tensor theorem. | [Ward contact](work/lattice-ward.md) |
| Unique minimum-\(L^2\) nonlocal current with exact divergence \(\rho_j\) and unavoidable longitudinal \(|k|^{-2}\) spectrum | Original probability space. Finite Schwartz families converge, with all mixed moments, to \(-\partial_i(-\Delta)^{-1}\) applied to contact white noise. The scalar inverse itself is not \(L^2\); no local stress or original spin limit is constructed. | [Contact Hodge representative](work/contact-hodge.md) |

All four main manuscripts and the Hodge supplement have complete nonauthor reviews. Collaboration on the generic conditional-centering method and root's parity/Hoeffding contribution is disclosed. Exact status-only changes are linked to the reviewed mathematical bytes in [status-005](msg/status-005.md).

## Batch 004 result

Batch 004 starts from remote main 3a3508a4335e81173eb42b3517cce6b2e4fddad2. It proves an all-real-scale ordinary-FK short-pair variance bound, a positive-logarithmic-density set of real scales with heat-bath time/mark localization, and a fixed-field pulse certificate for the fourth deficit. A separate full-cubic force theorem rules out strong raw-source generator eigenfunction approximation while retaining the scalar nonlinear projection as the relevant unresolved observable.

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
The batch-004 full-scale variance bound removes the fluctuating short-pair contribution; on \(\mathcal E_\eta\), small-diameter clusters can be removed from both terms with an explicit error. The still unproved estimate compares the surviving large-cluster fourth mass with its variance compensation. These FK and heat-bath configurations cannot be identified from their shared source-pair marginal.

The earlier negative-response covariance and quadratic-source formulations remain in the retained proofs. In particular, batch 001 compares \(Ee^{Y_N^2/2}\) to \(D_N^{-1/4}\). It gives comparison inequalities, not the required uniform quadratic-source bound.

Batch 005 adds two constraints to this continuation. The original ordinary-FK law has strict absolute compensation ceilings and satisfies \(D_N+r_{m,N}\ge c_m\) for every fixed \(m\); any Gaussian branch must leave positive expected variance beyond every fixed cluster rank. This does not control the complete compensation. On the force side, if \(\widehat R_N\) is the normalized orthogonal force and \(\alpha_N=d_N/\|HY_N-d_NY_N\|_2\asymp\sqrt{d_N}\), the exact inherited cubic identity now gives
\[
\frac{E[\widehat R_N(Y_N^3-3Y_N)]}{\alpha_N}
=D_N+O(N^{-1/2}).
\]
Leading Gaussian independence does not determine this smaller-order signed correlation. A persistent spatial compensation gap, this residual cubic amplitude, or the retained pulse gap remains an unproved route to a positive fourth deficit. The Ward/Hodge branch separately supplies correct translation contacts and an exact nonlocal current, while a suitable local continuum stress tensor remains unconstructed.

## Retained batch 001 results

| Result | Scope | Complete proof |
| --- | --- | --- |
| \(E e^{Y^2/2}\) bounded by sharp multiples of \(D^{-1/4}\), with finite-source crossover | Actual symmetric Lee–Yang laws, including original nonnegative Ising sources. The order and lower constant are inherited; the upper envelope and sharp upper constant are refined. | [Zero spectrum and quadratic source](work/zero-spectrum.md) |
| Positive fractional Poisson decoder, energy \((1-\Delta)R^{-2\Delta}\), strict finite-rank Gaussian boundary hierarchy | Covariance/realization theorem. Uniform transfer from the microscopic Ising plane algebra is unproved; the variational direction is retained. | [Boundary prediction and rank](output/plane-rank.md) |
| Fisher information \(G(2Re_1)\), Shannon information asymptotic to \(G(2Re_1)/2\) with explicit relative error | The specified critical state, using the inherited whole-plane factorization and established critical continuity. No decay exponent is obtained. | [Local-source information](work/information-flow.md) |

## Proof review and records

Every batch-005 main proof and its Hodge supplement have nonauthor reviews:

- [Spatial compensation review](msg/cluster-compensation-review.md), by root.
- [Local-noise review](msg/local-noise-review.md), by lattice_ward.
- [Effective-memory review](msg/effective-memory-review.md), by cluster_compensation, including the bare-clock corollary and closure of the quantitative local-average input.
- [Ward review](msg/lattice-ward-review.md), by effective_memory, with the method-discussion boundary disclosed.
- [Hodge review](msg/contact-hodge-review.md), by root.

The [batch-005 synthesis review](msg/batch-005-review.md) checks the report, source ledger and current index against those approved scopes. The [status transport record](msg/status-005.md) preserves the exact reviewed hashes after the final status/link-only edits.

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

Current sources and identities are recorded in [source-005](input/source-005.json) and [manifest-005](output/manifest-005.json). Earlier records remain in [source-004](input/source-004.json), [manifest-004](output/manifest-004.json), [source-003](input/source-003.json), [manifest-003](output/manifest-003.json), [source-002](input/source-002.json), [manifest-002](output/manifest-002.json), [source-001](input/source-001.json), [manifest-001](output/manifest-001.json), and their batch reports. Earlier manifests record the corresponding historical versions of this index.

The reproducible finite checks and saved outputs are paired below:

| Check | Saved result |
| --- | --- |
| [Spatial signs and ordinary-FK compensation](check/cluster_compensation.py) | [JSON](check/cluster_compensation.json) |
| [Conditional force and exact memory](check/effective_memory.py) | [JSON](check/effective_memory.json) |
| [Corrected Ward score and finite translation orbits](check/lattice_ward.py) | [JSON](check/lattice_ward.json) |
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

