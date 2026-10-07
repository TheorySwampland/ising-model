# Research status

Opened 2026-10-08 at repository revision `220b5e1a1840366cc043966e098aa6dd82dd1632`. The complete [entry](../ENTRY.md) and [input](../input/README.md), including every quantifier in [the problem](../input/problem.md), were read before research. The foundational batch is committed at `9a788db`. The full bulk problem is **unresolved**; no rigorous negation has been obtained.

## Original obligation

| Requirement | Evidence required for completion | Present result |
| --- | --- | --- |
| Specified model | Critical nearest-neighbor, zero-field, free-box Gibbs limit on \(\mathbb Z^3\) | Retained exactly as the bulk reference. Auxiliary signed and Gaussian laws are explicitly distinguished. |
| Normalization | Existential \(c>0\), \(\Delta_\sigma\in(1/2,1)\), and the stated pure-power field normalization | Not proved. |
| Full law limit | Convergence in \(\mathcal S'(\mathbb R^3)\) along every mesh tending to zero | Not proved. Fixed-lattice thermodynamic uniqueness is a different limit. |
| Every moment | All mixed real Schwartz moments converge to finite limiting moments | Not proved. Defect moment domination transfers existing estimates but supplies no required bulk scaling estimate. |
| OS property | Regularity, Euclidean invariance, symmetry, reflection positivity, clustering of the actual limiting field | Not proved as a package. Longitudinal reflection positivity and local clustering are established for a particular lattice defect state. |
| Non-Gaussianity | Some real Schwartz smear has a non-Gaussian limiting law | Not proved. Two explicit Gaussian-limit obstructions rule out shortcuts. |
| Smooth normalized correlation | Smooth separated \(S_n\), with \(S_2(x,y)=|x-y|^{-2\Delta_\sigma}\) | Not proved. |
| Full conformal covariance | The stated rule for every admissible Möbius map, including special conformal maps and all allowed tuples | Not proved. No defect-CFT assumption is imported as an Ising theorem. |
| Alternative resolution | A rigorous negation for this exact model and existential quantifiers | Not obtained. Auxiliary counterexamples do not negate the bulk target. |

This table is a completion audit against the original scope. Initialization, finite certificates, reviewed conditional implications, and a useful defect theorem do not complete that scope.

## Established control

### Finite lattice

The [lattice response derivation](../work/lattice-response.md) proves the surface-gauge theorem with charged insertions and cycle holonomy. In a contractible cubic box, equal complete plaquette fluxes determine the gauge class. A bond flip adds the boundary of a dual plaquette to the physical line and is distinguished from changing only the sheet representative.

For disjoint local flip sets \(A,B\), let

\[
\mathcal M_\eta(A,B)=
\log\frac{Z_{\eta^{A\cup B}}Z_\eta}{Z_{\eta^A}Z_{\eta^B}}.
\]

It is an integral of a signed-background bond-energy covariance. It exactly cancels additive geometric counterterms whose individual neighborhoods meet at most one deformation. This is a precise local subtraction class, not a claim to cancel arbitrary finite renormalizations.

The [cycle theorem](../work/graphical-estimate.md) and a four-color packing of frustrated plaquettes give, for a closed interior dual line,

\[
-\log\frac{Z_\eta}{Z_+}
\ge\left\lceil\frac{|L|}{4}\right\rceil
\log\frac{1+\tanh^4\beta}{1-\tanh^4\beta},\qquad \beta>0.
\]

Thus a macroscopic bare line insertion cannot acquire a nonzero expectation using only a power normalization: a multiplier with at least exponential growth in lattice length is necessary. The coefficient of the complete local divergence, sufficiency of a perimeter subtraction, and a universal remainder remain unproved. Historical novelty of this self-contained estimate is not asserted.

The [signed FK comparison](../work/fk-domination.md), an established method rederived here, gives

\[
\frac{Z_\eta}{Z_+}=\phi_+(\text{no occupied cycle has negative holonomy}),
\qquad
|\langle\sigma_S\rangle_\eta|\le\langle\sigma_S\rangle_+.
\]

The second inequality concerns normalized free-boundary spin moments. It has no inverse defect-ratio loss, even when the bare insertion is exponentially small. It is not a comparison of connected energy correlations.

### Critical thermodynamic limit

The [thermodynamic note](../work/thermodynamic-limit.md) combines Newman's signed FK comparison with the Aizenman–Duminil-Copin–Sidoravicius critical magnetization theorem. It establishes a unique Gibbs state for every deterministic dimensionless coupling field \(|\kappa_e|\le\beta_c\), including an infinite sheet. This is a corollary of known results with the normalization and transfer steps made explicit.

It also proves uniform boundary sensitivity, gauge covariance, continuity under locally stabilizing signs, and exact finite-deformation reweighting. For bounded separated local observables,

\[
|\operatorname{Cov}_\kappa(F,G)|
\le2\|F\|_\infty\|G\|_\infty |\operatorname{supp}F|\,
m_c(r),\qquad m_c(r)\longrightarrow0.
\]

Here \(G\) is outside the radius-\(r\) neighborhood of \(\operatorname{supp}F\), and \(m_c(r)\) is the critical ferromagnetic plus-boundary magnetization at the center of that ball. The finite-volume version requires the neighborhood and its exterior nearest neighbors inside the box.

Applied bondwise throughout the real-coupling interpolation, this gives

\[
|\mathcal M_\eta(A,B)|\le16\kappa_A\kappa_Bm_c(r)\to0,
\qquad \kappa_A=\sum_{e\in A}|\kappa_e|,
\]

for fixed-size separated moves. This is actual spatial control uniform in the twist background. It has no decay exponent and cannot yet control a growing number of bonds or a continuum displacement normalization.

### Straight-line vector

The [vector probe](../work/vector-response.md) is the difference of opposite elementary bulge insertions, divided by their common mean. Compensating gauge transformations implement the transverse square symmetries exactly, removing the scalar component. Its two-point matrix is \(\delta_{ij}C(n)\), and its relation to a signed sum of four genuine shape ratios is exact. A corresponding sum of logarithms would be a different observable.

The [longitudinal transfer argument](../work/line-spectral.md) proves reflection positivity for planes perpendicular to the straight line and

\[
C(n)=\int_{[0,1]}\lambda^n\,d\rho(\lambda),
\qquad \rho\ge0,\quad \rho([0,1])>0,\quad \rho(\{1\})=0.
\]

Consequently the kernel is nonnegative, completely monotone in lattice separation, log-convex, and tends to zero. Positive transfer comes from the unfrustrated longitudinal couplings; arbitrary signed geometries do not inherit it. The result retains the possibility of a contact atom at \(\lambda=0\) and does not prove spectral weight arbitrarily close to \(1\), a mass gap, a power law, or a continuum Ward identity.

## Excluded shortcut

* **Importing GKS into a twist.** An exact free \(2\times3\times3\) box with a closed interior elementary twist loop has negative covariance between two disjoint positive bond energies at the exact three-dimensional critical coupling. The [integer-polynomial certificate](../script/closed_loop_certificate.py) proves this on a rational interval containing that coupling, without a numerical estimate of \(\beta_c\).
* **Nonzero shape response implies bulk interaction.** A finite Gaussian connection-Laplacian model has two disjoint literal twist flips with connected ratio \(49/45>1\), while all bulk linear-field cumulants above order two vanish. See [the bridge calculation](../work/bulk-bridge.md).
* **A summed microscopic Wick-subtracted response suffices.** Independent Ising dimers have a summed response equal to \(-2t\) while their normalized total spin converges to a Gaussian with every fixed moment. The same note proves this exact ultraviolet obstruction. Two fused microscopic legs need controlled conversion into smooth bulk legs.

The finite deformation formula in the bridge note does recover a true lattice \(U_4\). It is a useful measurement identity, not a new lower bound on the critical-scale fourth cumulant.

## Verification

| Claim group | Evidence and review |
| --- | --- |
| Gauge, deformation, sharp finite range bound, subtraction | Full derivation plus independent algebra review recorded in [lattice response report](../msg/lattice-response.md) |
| Cycle bound, four-color packing, critical closed-loop counterexample | Independent cycle/geometry review and exact certificate, recorded in [graphical report](../msg/graphical-estimate.md) |
| FK domination | [Independent proof audit](../msg/finite-audit.md), including the corrected free-limit scope |
| Thermodynamic uniqueness and uniform clustering | Primary-source interface and stopped-exploration [review](../msg/thermodynamic-boundary-review.md) |
| Gaussian and dimer obstruction | Independent exact-algebra review recorded in [bridge report](../msg/bulk-bridge.md) |
| Straight-line spectrum | Independent written-proof review recorded in [spectral report](../msg/line-spectral.md) |
| Vector geometry, normalization, variance | [Independent vector review](../msg/vector-response-review.md), including the finite-volume centering clarification |

The [exact enumeration](../script/exact_check.py) and its [result](../work/exact-check.json) check 32,768 full moment-comparison chains and 128 FK partition identities across all 32 gauge classes of the cube at four rational values of \(\tanh K\). They also check the frustrated-square formulas. Arithmetic is exact; displayed decimal temperatures are not asserted to equal \(\beta_c\). The closed-loop certificate separately verifies its integer polynomial identities and rational sign bounds. These computations verify finite algebra, not the continuum or thermodynamic theorem. Already passed checks were not rerun without a new concern.

## Next estimate

The leading concrete question is the low-energy spectral weight of the exact vector probe. A conformal displacement identification would suggest \(C(n)\sim c_Vn^{-4}\), but neither this exponent nor nonzero \(c_V\) is assumed. A bound such as \(\rho([1-\varepsilon,1])\lesssim\varepsilon^4\), with matching lower control and operator identification, would be a real advance beyond the current \(o(1)\) estimate. Positivity now makes this a question about a specific nonnegative measure in the actual critical twisted state.

In parallel, a bulk bridge must compare a Gaussian-subtracted response to a fourth cumulant with four fixed smooth bulk test functions. It must control fused-leg and ultraviolet errors and give a nonvanishing lower bound. The current response identities and Gaussian calibrations delineate that task without assuming its answer.

No neighboring unit's theorem was adopted in this batch. Related records were consulted read-only; external inputs used in proofs are identified in the individual notes. The [coordination record](../msg/research-direction.md) preserves assignments, decisions, and the next research step. The active research goal remains open.
