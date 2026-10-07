# Research status

Opened 2026-10-08 at repository revision `220b5e1a1840366cc043966e098aa6dd82dd1632`. The complete [entry](../ENTRY.md) and [input](../input/README.md), including every quantifier in [the problem](../input/problem.md), were read before research. The foundational batch is committed at `9a788db`, the first vector/spectral construction at `1067d59`, and the critical rate and planar-area estimates at `8c40632`. The full bulk problem is **unresolved**; no rigorous negation has been obtained.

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

The subsequent [planar cancellation theorem](../work/planar-area-bound.md) supplies an upper estimate at the actual critical coupling. For the boundary of an \(N\times N\) planar sheet and \(0\le r<N/2\),

\[
F_N\le4\beta_cN^2m_c(r)+8\beta_cNr,
\qquad F_N/N^2\longrightarrow0.
\]

The proof pairs opposite coupling parameters through a half-space gauge change and controls the remaining error by distance from the physical line. It also covers planar families whose bounded-depth boundary layer has vanishing area fraction. This excludes a positive area-density term for those loops, but does not close the gap between the perimeter lower bound and a perimeter upper bound.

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

Two subsequent estimates improve this control without assuming a power for \(m_c\). The [even-response theorem](../work/even-response-bound.md) conditions on the exterior of two separated neighborhoods and uses the spin-flip quotient of the boundary-cluster construction. For bond observables at distance at least \(2r+2\), it gives \(|\operatorname{Cov}_\kappa(\sigma_e,\sigma_f)|\le m_c(r)^2\), and hence \(|\mathcal M_\eta(A,B)|\le4\kappa_A\kappa_Bm_c(r)^2\). The contact event at either individual end is comparable to a single boundary connection, so it must not be relabelled as two independent arms.

The [critical-rate theorem](../work/critical-modulus.md) instead uses Newman's fixed-probe covariance comparison and the homogeneous spatial infrared/MMS bound. For finite free volumes or the unique infinite state it proves

\[
|\mathcal M_\eta(A,B)|\le\frac{16K_{\rm IR}\kappa_A\kappa_B}{R},
\]

where \(R\) is the sup-norm separation of the endpoint sets. A corresponding weighted Walsh-coefficient estimate controls every pair of fixed local probes. This is a genuine power upper bound. Its dependence on both supports prevents using it to quantify arbitrary prescribed-boundary influence. The checked primary literature still leaves a polynomial upper bound for the three-dimensional critical wired one-arm probability open.

### Straight-line vector

The [vector probe](../work/vector-response.md) is the difference of opposite elementary bulge insertions, divided by their common mean. Compensating gauge transformations implement the transverse square symmetries exactly, removing the scalar component. Its two-point matrix is \(\delta_{ij}C(n)\), and its relation to a signed sum of four genuine shape ratios is exact. A corresponding sum of logarithms would be a different observable.

The [longitudinal transfer argument](../work/line-spectral.md) proves reflection positivity for planes perpendicular to the straight line and

\[
C(n)=\int_{[0,1]}\lambda^n\,d\rho(\lambda),
\qquad \rho\ge0,\quad \rho([0,1])>0,\quad \rho(\{1\})=0.
\]

Consequently the kernel is nonnegative, completely monotone in lattice separation, log-convex, and tends to zero. Positive transfer comes from the unfrustrated longitudinal couplings; arbitrary signed geometries do not inherit it. The subsequent [local energy theorem](../work/vector-energy-bound.md) proves the exact contact value \(C(0)=s^2/(2q^2)\), where \(s=\sinh(2\beta_c)\), and an inverse-transfer bound \(\int\lambda^{-1}d\rho\le K_4C(0)\). Thus \(\rho(\{0\})=0\) and \(C(n)\ge C(0)K_4^{-n}>0\). A conditional-variance argument gives a positive local Dirichlet form as well. These bounds do not prove spectral weight arbitrarily close to \(1\), a mass gap, a power law, or a continuum Ward identity.

For this exact probe, the new rate theorem gives, with \(s=\sinh(2\beta_c)\),

\[
C(n)\le\frac{4K_{\rm IR}(s/q)^2}{n},
\qquad \rho([1-\varepsilon,1])\le32K_{\rm IR}(s/q)^2\varepsilon.
\]

It also proves \(\int(1-\lambda)^{-\alpha}\,d\rho<\infty\) for every \(0<\alpha<1\), finite-difference bounds, and an \(O((1+\log N)/N)\) upper variance for line averages. The squared boundary estimate supplies the additional bound \(C(n)\le(s/q)^2m_c(\lfloor(n-2)/2\rfloor)^2\), \(n\ge2\). Neither bound controls the proposed \(n^{-4}\) normalization or proves a positive low-energy amplitude.

### Shifted segment

The [discrete translation theorem](../work/line-shift.md) studies \(H_N\), the partition ratio for moving a straight segment of length \(N\) by one transverse lattice step. A symmetric transverse strip has exactly equal original and translated transfer maxima. The width comparison then proves

\[
0<H_N\le1,\qquad -\log H_N=o(N),\qquad
\mathcal E_N=\log\frac{H_{N+2}H_N}{H_{N+1}^2}>0,
\qquad \sum_{N=0}^\infty\mathcal E_N=-\log q<\infty.
\]

Here \(q=H_1<1\) has an explicit uniform strict upper bound. Each \(\mathcal E_N\) is a genuine mixed response of the two endpoint extensions in the already shifted background. The tail has a proved estimate in terms of transverse width and \(m_c\). The full sum includes contact contributions, whereas sufficiently distant terms cancel the specified local geometric subtractions.

The probability spectral measure for \(H_N\) has support reaching 1; it is distinct from the centered vector measure \(\rho\). No width-uniform positive endpoint overlap or inequality transferring its low-energy behavior to \(\rho\) is proved.

The same note treats the softened real-coupling path between the original and translated seams. Its line pressure exists, is continuously differentiable and convex, has zero endpoint values and strictly negative interior values. The bond susceptibility integrated over the interpolation parameter is finite. The proof does not establish susceptibility finiteness at either original endpoint, and the nonzero intermediate line cost prevents interpreting this path as cost-free geometric translation.

## Excluded shortcut

* **Importing GKS into a twist.** An exact free \(2\times3\times3\) box with a closed interior elementary twist loop has negative covariance between two disjoint positive bond energies at the exact three-dimensional critical coupling. The [integer-polynomial certificate](../script/closed_loop_certificate.py) proves this on a rational interval containing that coupling, without a numerical estimate of \(\beta_c\).
* **Nonzero shape response implies bulk interaction.** A finite Gaussian connection-Laplacian model has two disjoint literal twist flips with connected ratio \(49/45>1\), while all bulk linear-field cumulants above order two vanish. See [the bridge calculation](../work/bulk-bridge.md).
* **A summed microscopic Wick-subtracted response suffices.** Independent Ising dimers have a summed response equal to \(-2t\) while their normalized total spin converges to a Gaussian with every fixed moment. The same note proves this exact ultraviolet obstruction. Two fused microscopic legs need controlled conversion into smooth bulk legs.
* **The current spectral controls imply summability.** The [local energy note](../work/vector-energy-bound.md) constructs an auxiliary local vector from five independent critical planar Ising copies, with the same four-axis algebra, positive transfer, finite conditional randomness, and \(C(n)\asymp1/n\). Its susceptibility diverges logarithmically. Its geometry and symmetry are explicitly different from the cubic twist, so it excludes an inference from those ingredients alone, not a summability theorem for the actual vector.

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
| Critical inverse-distance response and spectral tail | [Independent source and algebra review](../msg/spectral-rate-check.md), with the primary-source scope recorded in [critical modulus](../work/critical-modulus.md) |
| Planar subarea free energy | [Independent written-proof review](../msg/planar-area-review.md), including the patch-depth and limit order |
| Product boundary bound and even quotient | Independent structural review recorded in [even-response report](../msg/even-response-bound.md) |
| Shifted segment and softened seam | Independent transfer review recorded in [line-shift report](../msg/line-shift.md), with a separate [softened-seam review](../msg/softened-seam-review.md) |
| Exact vector variance and inverse-transfer control | Independent written-proof review recorded in [local energy report](../msg/vector-energy-bound.md) |
| Signed replica formula and normalization loss | Independent exact-algebra review recorded in [replica report](../msg/signed-replica-response.md), including the overlap lattice-condition obstruction |

The [exact enumeration](../script/exact_check.py) and its [result](../work/exact-check.json) check 32,768 full moment-comparison chains and 128 FK partition identities across all 32 gauge classes of the cube at four rational values of \(\tanh K\). They also check the frustrated-square formulas. Arithmetic is exact; displayed decimal temperatures are not asserted to equal \(\beta_c\). The closed-loop certificate separately verifies its integer polynomial identities and rational sign bounds. These computations verify finite algebra, not the continuum or thermodynamic theorem. Already passed checks were not rerun without a new concern.

## Next estimate

The leading concrete question is now the gap between the proved vector bound \(C(n)=O(n^{-1})\), equivalently its available \(O(\varepsilon)\) cumulative spectral control, and a possible displacement bound of order \(n^{-4}\). A conformal displacement identification would suggest a nonzero limit \(n^4C(n)\to c_V\), but neither the exponent nor the positive amplitude is assumed. Stronger cancellation or an estimate with two propagators is needed before even a summable vector susceptibility is available. The shifted-segment sum rule and the interpolation-averaged susceptibility are actual controls in different channels; transferring them to the original vector is an unresolved mathematical step.

The [signed-replica investigation](../work/signed-replica-response.md) makes one candidate precise. Conditional on the agreement set of two replicas, the two relevant propagators live in complementary random domains at doubled couplings. A product comparison is proved with the factor \((Z_{|\kappa|}/Z_\kappa)^2\), giving an inverse-square bound for a fixed finite sign perturbation but losing uniformity exponentially as a defect grows. The exact agreement-set lattice condition needed by a ferromagnetic FKG proof fails already on a weakened cubic frustrated square. That failure does not refute a uniform product-propagator inequality; controlling the signed random-domain average without the partition-ratio loss remains the next concrete mechanism to test.

In parallel, a bulk bridge must compare a Gaussian-subtracted response to a fourth cumulant with four fixed smooth bulk test functions. It must control fused-leg and ultraviolet errors and give a nonvanishing lower bound. The current response identities and Gaussian calibrations delineate that task without assuming its answer.

No neighboring unit's theorem was adopted in this batch. Related records were consulted read-only; external inputs used in proofs are identified in the individual notes. The [coordination record](../msg/research-direction.md) preserves assignments, decisions, and the next research step. The active research goal remains open.
