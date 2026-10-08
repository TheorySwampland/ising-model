# Research status

Opened 2026-10-08 at repository revision `220b5e1a1840366cc043966e098aa6dd82dd1632`. The complete [entry](../ENTRY.md) and [input](../input/README.md), including every quantifier in [the problem](../input/problem.md), were read before research. Main committed stages are the foundation `9a788db`, first vector spectrum `1067d59`, critical rate and planar area `8c40632`, shifted-segment control `85ca60d`, and spatial folding `4cb6612`. The full bulk problem is **unresolved**; no rigorous negation has been obtained.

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
F_N\le2\beta_cN^2m_c(r)+8\beta_cNr,
\qquad F_N/N^2\longrightarrow0.
\]

The proof pairs opposite coupling parameters through a half-space gauge change and controls the remaining error by distance from the physical line; the displayed constant includes the later even-boundary refinement. It also covers planar families whose bounded-depth boundary layer has vanishing area fraction. The [planar allocation theorem](../work/planar-free-energy-fold.md) further proves submodularity of the finite-patch cost, finite-interface complement symmetry, and concavity and monotonicity in rectangular side lengths.

The stronger [finite-prism theorem](../work/planar-prism-bound.md) now proves, for every finite planar patch with area \(A\) and edge perimeter \(P\),

\[
\boxed{F(S)\le\beta_cK_{\rm IR}P
\left[3+\log\left(1+\frac{2A}{P}\right)\right].}
\]

Thus \(F(S_N)=O(N\log N)\) for squares. Cutting a finite prism in both folded layers makes the insertion exactly gauge-trivial; restoring the cut edges costs at most a sum of full-space propagators across their reflected endpoints. The key normalized comparison is \(L_+-L_h\le M_+\), with the coupled positive reference retained. This avoids the false uncoupled-half comparison. The sharper bound before using the infrared estimate is

\[
F(S)\le2\beta_c\left[
P\sum_{r=0}^RG_c(2r+1,1,0)+A G_c(2R+2,0,0)\right].
\]

The positive long-strip cost \(\tau(M)\) consequently obeys \(\tau(M)\le2\beta_cK_{\rm IR}[3+\log(1+M)]\). A strict perimeter bound would follow from summability of the displayed one-dimensional propagator restriction, which remains unproved. Neither a specific perimeter counterterm nor a renormalized continuum line limit is identified.

The [signed FK comparison](../work/fk-domination.md), an established method rederived here, gives

\[
\frac{Z_\eta}{Z_+}=\phi_+(\text{no occupied cycle has negative holonomy}),
\qquad
|\langle\sigma_S\rangle_\eta|\le\langle\sigma_S\rangle_+.
\]

The second inequality concerns normalized free-boundary spin moments. It has no inverse defect-ratio loss, even when the bare insertion is exponentially small. It is not a comparison of connected energy correlations.

The [general signed energy product theorem](../work/signed-energy-product.md) now proves, for arbitrary probe pairs and finite \(J\ge|\kappa|\),

\[
|\operatorname{Cov}_\kappa(\sigma_x\sigma_y,\sigma_u\sigma_v)|
\le G_J(x,u)G_J(y,v)+G_J(x,v)G_J(y,u)
\]

on every finite free zero-field Ising graph, including repeated endpoints and probe pairs that are not interaction edges. Two identical Ising replicas form an exact four-state clock model. A doubled-angle covering by eight-state parity cosets proves the needed sum-of-squares positivity, and expansion with coefficients \(J_e\pm\kappa_e\ge0\) retains the mixed partition normalization. Two clock characters express the covariance as their difference and the reference crossing products as their sum, giving coefficient one. Two disjoint dimers show sharpness. The local free-volume passage proves the same bound for every canonical cubic field \(|\kappa_e|\le\beta_c\), uniformly in signs and softened magnitudes.

The same proof gives \(|U_4^\kappa|\le-U_4^J\), including ferromagnetic monotonicity of the fourth deficit and the normalized connected-current disorder-phase comparison. No general-order Ursell-monotonicity premise is used. A separate [primary-source qualification](../msg/cjn-source-qualification.md) exhibits a counterexample to a restricted-coloring intermediate assertion in one general-order monotonicity argument; it does not negate that paper's main theorem, and the present fourth-order proof is independent of it. The earlier [finite-class proofs](../msg/energy-positive-class-review.md), exact certificates, and trace criteria remain valid independent derivations. Comparisons with signed-model propagators or an uncoupled halfgraph remain different claims.

The earlier [hidden-terminal criterion](../msg/hidden-terminal-interface.md) gives a separate proof when each hidden connected component attaches to at most three probe terminals and is gauge-equivalent to a ferromagnet. Component traces produce dominated pair couplings on the four terminals, even when their boundary gauges are incompatible. For a general trace, the induced quartic term must be retained. Its cavity energy interaction \(K_E\) satisfies

\[
\cosh^{-2}(12\beta_c)\tanh|K_E|
\le |\operatorname{Cov}_\kappa(\sigma_e,\sigma_f)|
\le\tanh|K_E|
\]

in the dominated cubic class. The general product theorem therefore bounds \(\tanh|K_E|\) by the critical crossing-product sum times \(\cosh^2(12\beta_c)\). Direct domination of \(|K_E|\) by the positive reference energy interaction still fails at arbitrarily weak cubic couplings; it is unnecessary for the proved result. The [four-replica formulation](../msg/energy-four-replica-interface.md) and [augmented-current example](../msg/current-phase-conditioning.md) preserve the earlier interfaces and failed shortcuts. Their normalized current-phase target is now resolved by the clock representation.

For any two finite shape changes at endpoint separation \(D\), the [admissible coupling interpolation](../work/critical-modulus.md) now gives \(|\mathcal M_\eta(D_1,D_2)|\le8K_{\rm IR}^2\mathcal K_1\mathcal K_2/D^2\), uniformly in the critical signed background. Here \(\mathcal K_i\) is the sum of the changed bond magnitudes. This includes full-strength finite changes and retains the actual normalized connected free energy.

The [connected clock-response theorem](../work/clock-response-comparison.md) extends this control to fixed local derivatives. For four fixed nonnegative legs and \(Q=-\kappa(M_1,M_2,M_3,M_4)\),

\[
|\partial_eQ_\kappa|
\le\partial_eQ_J+4G_J(e)Q_J
\le2[\coth J_e+G_J(e)]Q_J,
\qquad J_e>0.
\]

The positive logarithmic derivative is at most \(2[\coth J_e-G_J(e)]\); this and the corresponding connected-current mean bound \(\mathbb E(n_{1,e}+n_{2,e})\le2J_e\coth J_e\) are sharp on a two-hub tree. Every fixed-order local derivative of \(Q_\kappa\) retains \(Q_J\) as its envelope, with explicit order and local-coupling constants. Higher connected energy cumulants likewise retain the original two crossing propagator products. The constants give no spatial decay in the extra insertion positions and no summability over a growing response region.

The [spatial three-energy theorem](../work/spatial-energy-response.md) adds a sharper estimate at every **nonnegative** background:

\[
|\operatorname{cum}_J(E_1,E_2,E_3)|
\le\sum_{\text{eight connected endpoint matchings}}G_JG_JG_J.
\]

The coefficient one is sharp, including absent or repeated probe edges. Positive clock monotonicity bounds the derivative of the character difference by the derivative of its sum; the energy covariance theorem then produces the eight terms. On a straight transverse row the majorant is \(8B^3/[(1+|i-j|)(1+|j-k|)(1+|k-i|)]\), whose double sum is \(8B^3(\pi^2+1)\). Thus the positive-background row covariance operator is Lipschitz in the sup norm of the couplings. A [signed unicyclic theorem](../msg/signed-cycle-three-energy.md) proves the same cycle envelope for actual edge probes, but the general signed multicyclic extension remains open. An exact positive cycle rules out a graph-uniform product of two energy-covariance envelopes; a frustrated triangle separately rules out differentiating the normalized comparison into the stronger derivative comparison.

The [signed row theorem](../work/signed-spatial-third-response.md) now proves the needed double summability without assuming the pointwise Gaussian triangle. For \(T(i,j,k)=\operatorname{cum}_\kappa(E_i,E_j,E_k)\), uniformly in all critically dominated signed backgrounds, including saturated couplings,

\[
\|(T(i,j,k))_k\|_2\le C(1+|i-j|)^{-8/5},
\qquad
\sum_{\max(|j-i|,|k-i|)>R}|T(i,j,k)|\le CR^{-1/10}.
\]

A positive reference on a finite graph retains its inverse-distance row propagator after a small \(\ell^2\) coupling increase. The resulting real variance bound keeps the complex partition denominator nonzero on a fixed disk. Real spatial decay, a centered differentiation formula, and cumulant symmetry give the displayed bounds. Only derivatives at the original critically dominated fields pass to infinite volume. The same variance input supplies uniform exponential and every finite score-moment bound, already at finite transverse width. Separate exact [parallel-path](../msg/signed-two-hub-three-energy.md) and [two-parameter cube](../msg/cube-rung-three-energy.md) theorems further verify the stronger pointwise triangle on those multicyclic families; they do not prove it in general.

The [logarithmic refinement](../work/logarithmic-third-response.md) improves those spatial bounds to

\[
\|(T(i,j,k))_k\|_2
\le C\frac{1+\log(1+|i-j|)}{(1+|i-j|)^2},
\qquad
\sum_{\max(|j-i|,|k-i|)>R}|T(i,j,k)|
\le C\frac{1+\log R}{\sqrt R}.
\]

A Taylor polynomial retains the derivative exactly while approximating the bounded analytic covariance on half its real interval. The center Bernstein inequality then gives a derivative bound with one logarithm. The constants remain uniform in critically dominated signed backgrounds and finite widths. For the physical finite-segment tilt, this yields a finite-strip plane Fisher derivative \(O(\sqrt N(1+\log N))\). Canonically it controls the derivative of the finite-covariance certificate \(J_N\); equality with complete-plane Fisher information is not inferred from \(I_N\le J_N\).

The connected clock-response theorem also proves the exact normalized deletion/flip decomposition, including

\[
Q_J-Q_{J^{e,0}}
\ge\frac{\operatorname{sech}^2J_e}{4}
\sum_{\{ij,kl\}}\Delta_e^-C_{ij}\,\Delta_e^-C_{kl}.
\]

Successive deletion bounds the accumulated products by \(4\cosh^2\beta_c\,Q_J\), with each response measured in its current depleted background. Replacing those responses by original-background values is not justified.

The [disorder-composition theorem](../work/disorder-composition.md) supplies a second normalization-preserving comparison. On every finite free graph, write \(R_\eta=Z_\eta/Z_+\) and \(F_\eta=-\log R_\eta\). Then

\[
R_{\eta\theta}\ge R_\eta R_\theta,
\qquad F_{\eta\theta}\le F_\eta+F_\theta,
\qquad |F_\eta-F_\theta|\le F_{\eta\theta}.
\]

The high-temperature cycle coordinates represent \(R_\eta\) as a spin monomial in a positive multispin model, to which the classical Kelly–Sherman inequality applies. The proof retains the exact normalization and covers zero couplings by continuity. It does not assert GKS for a signed spin background.

For every deterministic critical signed coupling field \(|\kappa_e|\le\beta_c\), any finite flip mask \(D\) consequently satisfies

\[
\boxed{\left|\log\mu_\kappa
\left(e^{-2\sum_{e\in D}\kappa_e\sigma_e}\right)\right|
\le F_{\rm hom}(\mathcal L(D)).}
\]

Here \(\mathcal L(D)\) is the flux boundary of the finite change, and the right side is its cost in the homogeneous unfrustrated critical model. It is independent of the original, possibly infinite background. A pure gauge change has ratio one; this does not make the two spin laws identical or give an affinity bound.

Composition also extends the geometric estimate beyond planarity. The [dyadic rectangular filling](../work/nonplanar-loop-bound.md) of any finite closed dual \(\mathbb Z_2\) chain of total length \(\ell>0\) proves, with \(m=\lceil\log_2\ell\rceil\),

\[
\boxed{F(\mathcal L)\le4\beta_cK_{\rm IR}\ell
\left[3m+\frac{\log2}{2}m(m+1)\right]
=O(\ell\log^2(2+\ell)).}
\]

The estimate permits intersections and disconnected components, without a separation cost between components. At each dyadic level, three coordinate-block commutations produce rectangles of total perimeter at most four times the original walk length. Gauge equivalence and finite-graph composition are passed through a common containing box before the planar bounds are used. This upper bound and the existing linear lower bound apply to every finite closed lattice twist. The same bound controls finite deformation free-energy increments in arbitrary critical signed backgrounds. It does not identify a renormalization counterterm or a continuum loop law.

The [structured-geometry theorem](../work/structured-loop-bound.md) removes one logarithm for every fine-grid cycle on an integer dilation of a fixed finite coordinate cubical \(2\)-complex \(K\). If \(E\) is its number of macroscopic edges, then

\[
F(\gamma)\le\beta_cK_{\rm IR}\ell
(3+8\lceil\log_2E\rceil)[3+\log(1+\ell/2)].
\]

The constant is independent of dilation, microscopic turns, and face crossings; no first-homology assumption is needed. Closing face excursions leaves a cycle on complete macroscopic edges, so the remaining dyadic depth depends only on \(K\). Cube-surface loops have the sharper coefficient \(9\). Three coordinate planes through a point and a connector plane with arbitrarily many parallel perpendicular leaves have smaller universal constants. These classes contain regular nonplanar smooth curves. Controlled \(O(\ell)\) plaquette changes preserve the bound in the reference length. Generic oblique smooth curves remain outside this improvement, and the result still does not identify a counterterm.

The [diagonal site-reflection theorem](../work/diagonal-loop-bound.md) adds genuine oblique staircase sheets. For an index patch with \(P=P_k+P_z\), the actual flux length is \(\ell=P_k+2P_z\), and

\[
F(\gamma)\le\beta_cK_{\rm IR}\ell[5+2\log(1+\ell/8)].
\]

Hard boundary constraints unfold to the cubic model; layer exchange allows all missing fixed-plane bonds to be restored without increasing this upper estimate. The [polygon consequence](../work/reflection-polygon-bound.md) covers fixed embedded rational polygons whose side directions have two coordinates equal in absolute value, even when the polygon is nonplanar. The [ordered digitization theorem](../work/digitization-transport.md) gives \(|\Delta F|\le2\beta_cD(N_x+N_y)\) for synchronized walks within distance \(D\), where the step counts retain multiplicity. This controls fixed periodic conventions at additive linear cost. Directions such as \((1,2,3)\) still lack an absolute one-logarithm theorem.

The [generic-direction obstruction](../work/patch-composition-obstruction.md) proves a sharp limit of this patch method. For the loop \([(XY^2Z^3)^N,Z^N]\), every decomposition into the currently controlled coordinate and diagonal patches has total index perimeter \(\Omega(N\log N)\) and total price \(\sum_iP_i[1+\log(1+A_i/P_i)]=\Omega(N\log^2N)\). The dyadic construction gives matching upper orders. Fixed periodic-word changes and ordered bounded-distance digitizations alter that price by only \(O(N)\). This excludes rearrangement of the existing patch bounds as a route to a generic one-logarithm theorem; it does not prove an actual free-energy lower bound of that order.

The [periodic packet theorem](../work/periodic-shape-cost.md) uses actual mixed shape interactions before adding separate patch costs. For a fixed admissible bond packet repeated along any lattice vector in a periodic background, it proves a pressure \(p\) and the exact remainder \(|\Phi_N-Np|\le\sum_{r\ge1}\min(N,r)A(r)=O(\log N)\), where \(A(r)\) is the full positive crossing-product kernel between packets. A finite translation-orbit reduction extends this to every fixed ribbon cell. In particular, for fixed \(M\), the genuine generic-direction ribbon \([(XY^2Z^3)^N,Z^M]\) satisfies \(F_N=N\tau_M+O_M(\log N)\). Disorder composition and the earlier global bounds give \(\kappa(\beta_c)/2\le\tau_M\le C\log^2(2+M)\). The remainder constant depends on width; the theorem does not permit substituting \(M=N\) with a uniform logarithmic error.

The [growing-ribbon response theorem](../work/growing-ribbon-response.md) now treats arbitrary fixed nearest-neighbor words \(P,Q\) with linearly independent displacements and \(F_{N,M}=F([P^N,Q^M])\). Two actual opposite-row flips, interpolated only when their masks are disjoint, give

\[
|\Delta_M^2F_{N,M}|
\le C\min\{N/(M+1),N^2/(M+1)^2\}.
\]

The finitely many small widths use finite energy directly. A discrete Taylor estimate and the known nonnegative global cost imply \(|\Delta_MF_{N,M}|\le C_{\rm aspect}\sqrt N\log(N+2)\) at bounded aspect ratio and \(|\tau_{M+1}-\tau_M|\le C\log(M+2)/\sqrt{M+1}\to0\). These are full-strength width deformations of generic loops. The latter bound is not summable and does not prove convergence of \(\tau_M\); the absolute \(O(\ell\log^2\ell)\) loop bound is unchanged.

The [rational-line pressure theorem](../msg/ribbon-mixed-response.md) adds two geometric conclusions. A full-strength translation of \(N\) periods of any rational periodic line has zero pressure and \(|\log H_N^{P,w}|\le C\log(N+1)+C'\); the generic-direction proof gives no inequality \(H_N\le1\) or spectral representation. For words \(P,P'\) with the same displacement, their wide-ribbon tensions satisfy

\[
\left|\tau_M^{P'}(w)-\tau_M^P(w)-s(P,P')\right|
\le C_1m_c(cM-O(1))+C_2/M\longrightarrow0.
\]

The constant is twice an isolated-line insertion pressure, with the free-energy sign retained. It is independent of the transverse direction \(w\) and obeys a cocycle law under successive word changes. Gauge equivalence identifies the two half-sheet limits; the signed covariance bound controls their remaining interaction. This is a microscopic line counterterm, not rotational continuum isotropy. The [adjacent-response identity](../msg/ribbon-adjacent-response.md) separately retains overlapping-mask contact and a missing corner cell. An explicit [scalar Hessian example](../msg/ribbon-hessian-obstruction.md) proves that the current curvature inequalities alone still permit \(\tau_M\asymp\log^2M\).

The [uniform transverse theorem](../msg/ribbon-width-comparison.md) now defines the pressure \(T_P(d)\) for every integer displacement, with exact invariance under \(d\mapsto d+kv\), symmetry, and subadditivity. Write \(\delta_v(d)=\operatorname{dist}_\infty(d,\mathbb Rv)\). Actual flips of both boundaries give

\[
|T_P(d+z-u)-T_P(d-u)-T_P(d+z)+T_P(d)|
\le C_P\frac{|u|_1|z|_1}{1+\delta_v(d)}
\]

when \(\delta_v(d)\ge c_P+2(|u|_1+|z|_1)\). Source sizes and a phase-uniform line sum retain explicit control when both offsets grow. The intrinsic bound \(T_P(d)\le C_P\log^2(2+\delta_v(d))\), followed by discrete interpolation, gives

\[
|T_P(d+a)-T_P(d)|
\le C_P|a|_1\frac{\log(2+\delta_v(d))}{\sqrt{1+\delta_v(d)}},
\qquad |a|_1\le\delta_v(d)/2,
\]

for sufficiently large transverse distance. A balanced connector also gives a direction-independent comparison through the critical boundary modulus. Nonprimitive longitudinal phase differences are \(O(1/\delta_v(d))\). These are estimates of the limiting pressure at each displacement, not uniform finite-length remainder estimates. They prove mesoscopic flatness, while an absolute one-logarithm width bound and summable force remain open.

The [neutral-array theorem](../msg/ribbon-neutral-array.md) supplies a separate many-defect limit. Fix one longitudinal word \(P\) and a locally finite array of its neutral pairs whose complete tracks satisfy \(\delta_{ij}\ge2(R_i+R_j)+2\). Let \(t_i\) be their individual tensions, \(\mathcal T(I)\) the pressure of a finite group, and \(K_{ij}\le Cb_ib_j/(1+\delta_{ij})\) their exact nonnegative crossing-product kernel. Under \(\sum_{i<j}K_{ij}<\infty\),

\[
\mathcal B(I):=\sum_{i\in I}t_i-\mathcal T(I)
\uparrow\mathcal B_\infty<\infty,
\qquad
0\le\mathcal B_\infty-\mathcal B(I)
\le\sum_{\{i,j\}\not\subset I}K_{ij}.
\]

The finite-length renormalized binding has the same tail after division by length, uniformly in that length. Its longitudinal and array limits therefore commute, including simultaneous exhaustion. This finite-length assertion uses translation-normalized cells; raw cells satisfy it under the stated stronger raw-face summability condition. Fixed-group insertion costs also agree with pressures in the canonical infinite signed background, with the cross-kernel tail controlling omitted external pairs. Identical pairs at transverse positions \(L2^jw\) have tail \(O((n+1)2^{-n}/L)\). This constructs a finite interaction counterterm, without assigning an absolute pressure to the entire infinite array or improving the single-pair width bound.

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

For a line of disjoint transverse bonds, the [coupling-equivalence theorem](../work/line-coupling-equivalence.md) gives a complete-state classification. If two canonical critical fields differ only on that row and \(S=\sum_j(\kappa^1_{e_j}-\kappa^0_{e_j})^2\), then \(S<\infty\) is equivalent to mutual absolute continuity; \(S=\infty\) implies mutual singularity. In the finite case, each relative entropy and negative logarithmic affinity are bounded above and below by positive model constants times \(S\). The upper estimate uses summable energy covariance along the admissible path; the lower estimate conditions on independent endpoint spins and uses finite energy. Truncated densities converge in total variation, so no infinite product insertion is assumed. Uniformly over such changes, complete-state total variation tends to zero exactly when \(S\to0\), and tends to one exactly when \(S\to\infty\). Infinitely many full-strength rung flips therefore give globally singular laws even in the sparse examples whose physical-slab marginals remain absolutely continuous.

The [line-response continuity theorem](../work/line-response-continuity.md), sharpened by signed third-response summability, quantifies this equivalence class. For arbitrary signed admissible row profiles \(k,k'\), their energy covariance operators satisfy

\[
\|\mathsf C(k')-\mathsf C(k)\|_{\ell^2\to\ell^2}
\le\omega(\|k'-k\|_\infty),
\qquad \omega(\delta)=C\delta.
\]

The earlier diameter-square argument gave a logarithmic modulus; absolute double summability now gives the Lipschitz bound directly by Schur's estimate. For every admissible \(d\in\ell^2\), the actual density is \(d\mu_{k+d}/d\mu_k=\exp(X_d-\Psi_k(d))\), where \(X_d\) is the centered row-energy sum, now controlled in every finite \(L^p\). Both entropies differ from \(\langle d,\mathsf C(k)d\rangle/2\) by at most \(\|d\|_2^2\omega(\|d\|_\infty)/2\); negative log affinity has the analogous coefficient \(1/8\).

For varying signed baselines and admissible increments with bounded square norm, vanishing sup norm, and \(\langle d_N,\mathsf C(k_N)d_N\rangle\to v\), the log likelihood under the initial law converges to \(\mathcal N(-v/2,v)\). Total variation tends to \(2\Phi(\sqrt v/2)-1\), affinity to \(e^{-v/8}\), and both entropies to \(v/2\). The original proof uses an admissible one-sided Laplace interval and the established density convergence. The score-moment theorem supplies all polynomial moments under both laws.

The [weighted line theorem](../work/weighted-line-response.md) now gives the stronger exponential control. With \(a_i=|d_i|\), let \(P(d)\) be the critical endpoint propagator conjugated by \(\sqrt a\), and put \(H=\|P(d)\|_{\rm HS}\), \(r=\|P(d)\|_{\rm op}\). A finite positive-reference matrix comparison yields

\[
\log\mu_k(e^{\lambda X_d})
\le\frac{H^2\lambda^2}{4(1-|\lambda|r)},
\qquad |\lambda|r<1,
\qquad
r\le C\|d\|_\infty\left[1+\log\frac{\|d\|_2}{\|d\|_\infty}\right].
\]

The zero vector is interpreted separately. Every fixed square-summable score has all real exponential moments by a finite-head and small-tail decomposition. The refined scalar comparison, with \(a(d)=\sup_i\sum_j|d_j|/(1+|i-j|)\), gives a quadratic logarithmic-moment error at most \(C|\lambda|^3\|d\|_\infty\|d\|_2^2\) when \(4Ba(d)|\lambda|\le1/2\). Thus every diffuse bounded-square-mass direction with convergent variance has a Gaussian score limit with locally uniform entire moment generating functions, even if that direction points outside the admissible coupling interval. All outward Gibbs references remain finite-volume auxiliary laws.

For admissible alternatives, the actual likelihood \(L_N\) has, uniformly on compact real exponent sets,

\[
\log\mathbb E_{\mu_{k_N}}L_N^u\to\tfrac12u(u-1)v,
\qquad
D_\alpha(\mu_{k_N+d_N}\Vert\mu_{k_N}),\;
D_\alpha(\mu_{k_N}\Vert\mu_{k_N+d_N})\to\tfrac12\alpha v
\]

for every finite \(\alpha>0\), including one. Every real likelihood power is integrable for each fixed admissible square-summable change. If \(v>0\), \(b_N\to\infty\), and \(b_Na(d_N)\to0\), the score divided by \(b_N\) has moderate deviations with speed \(b_N^2\) and rate \(x^2/(2v)\). These are complete-state energy-insertion statements; they do not identify the bulk spin law or a projected physical overlap.

### Spatial coupling information

The [spatial information theorem](../work/bulk-coupling-information.md) treats arbitrary nearest-neighbor coupling fields with both endpoints in \([-\beta_c,\beta_c]\). For their difference \(d\), put

\[
\mathcal S(d)=\sum_e d_e^2,\qquad
\mathcal Q(d)=\mathcal S(d)+2K^2\sum_{e\ne f}
\frac{|d_ed_f|}{(1+\operatorname{dist}_\infty(e,f))^2},
\]

where the second sum is ordered and distance means minimum endpoint distance. Each directed complete-law relative entropy is at most \(\mathcal Q(d)/2\), and affinity is at least \(e^{-\mathcal Q(d)/8}\). Finite-budget truncations converge in total variation to the canonical law, giving mutual absolute continuity when \(\mathcal Q(d)<\infty\). Conditioning disjoint endpoint pairs in 81 induced matchings gives a universal lower square-sum cost, and \(\mathcal S(d)=\infty\) gives mutual singularity. The region \(\mathcal S(d)<\infty=\mathcal Q(d)\) remains unclassified.

For nonnegative physical decreases \(r_e\le\beta_c\) from the homogeneous critical ferromagnet, the localized energy comparison improves the Jeffreys divergence to

\[
J(\mu_c,\mu_{\beta_c-r})
\le\min\{\mathcal Q(r),C\sum_e r_e^{3/2}\}.
\]

This passes to infinite \(\ell^{3/2}\) decreases through finite observed marginals and gives equivalence of the complete laws. For a diameter-\(R\), volume-\(O(R^3)\) window cooled uniformly by \(s\), the upper budget is \(C\min\{s^2R^4,s^{3/2}R^3\}\). These bounds do not identify a thermal exponent or the cancellation in the original fourth-deficit response.

The [spatial score theorem](../work/spatial-score-concentration.md) strengthens this information result. For a real finite edge field \(d\), retain both endpoint labels even when edges share a vertex, and set

\[
P(d)_{e\alpha,f\gamma}=\sqrt{|d_ed_f|}\,G_c(x_e^\alpha,x_f^\gamma),
\qquad H^2=\operatorname{Tr}P(d)^2,\qquad r=\|P(d)\|_{\rm op}.
\]

At every critically dominated signed baseline, the centered energy score satisfies

\[
\log\mu_\kappa e^{\lambda X_d}
\le-\tfrac12\log\det_2(I-|\lambda|P(d))
\le\frac{H^2\lambda^2}{4(1-r|\lambda|)},\qquad |\lambda|r<1.
\]

A finite positive resolvent comparison proves the determinant bound, and discrete potential estimates give \(H,r\le C\|d\|_{\ell^{3/2}(E)}\). This is a concentration upper bound, not a thermal exponent or Gaussian limit. For infinite \(\mathcal Q(d)<\infty\), the centered score has every real exponential moment; under an admissible endpoint change its normalized exponential is the actual complete-law density, with both Rényi orientations finite at every finite positive order.

For finite-support scores built from either the sum or product of \(k\) replica bond variables, a law of relative entropy \(h\) to the independent vacuum has centered mean of absolute value at most \(\sqrt{k}H\sqrt h+rh\). The product proof is an adapted telescoping sum with bounded random signed coefficients. This supplies the concentration input for the complete parity-response bound below without assuming association of the parity law.

### Straight-line vector

The [vector probe](../work/vector-response.md) is the difference of opposite elementary bulge insertions, divided by their common mean. Compensating gauge transformations implement the transverse square symmetries exactly, removing the scalar component. Its two-point matrix is \(\delta_{ij}C(n)\), and its relation to a signed sum of four genuine shape ratios is exact. A corresponding sum of logarithms would be a different observable.

The [longitudinal transfer argument](../work/line-spectral.md) proves reflection positivity for planes perpendicular to the straight line and

\[
C(n)=\int_{[0,1]}\lambda^n\,d\rho(\lambda),
\qquad \rho\ge0,\quad \rho([0,1])>0,\quad \rho(\{1\})=0.
\]

Consequently the kernel is nonnegative, completely monotone in lattice separation, log-convex, and tends to zero. Positive transfer comes from the unfrustrated longitudinal couplings; arbitrary signed geometries do not inherit it. The subsequent [local energy theorem](../work/vector-energy-bound.md) proves the exact contact value \(C(0)=s^2/(2q^2)\), where \(s=\sinh(2\beta_c)\), and an inverse-transfer bound \(\int\lambda^{-1}d\rho\le K_4C(0)\). Thus \(\rho(\{0\})=0\) and \(C(n)\ge C(0)K_4^{-n}>0\). A conditional-variance argument gives a positive local Dirichlet form as well. These bounds do not prove spectral weight arbitrarily close to \(1\), a mass gap, a power law, or a continuum Ward identity.

The [spatial-folding theorem](../work/replica-localization.md) now improves the original vector estimate to a product of bulk propagators. After gauging the right spatial half, the two halves are identical ferromagnetic layers with signed on-site couplings between them. Those signs become a modular field of the allocation law, which preserves FKG. This gives, with \(v=\sinh(2\beta_c)/q\),

\[
0\le C(n)\le v^2[G_c(0,0,n)^2+G_c(0,1,n)^2]
\le\frac{2K_{\rm IR}^2v^2}{n^2}.
\]

There is no growing partition-ratio factor. Hence the actual two-sided susceptibility \(\chi_V=\sum_{n\in\mathbb Z}C(|n|)\) is finite and positive, with

\[
\chi_V\le v^2\left(\frac12+\frac{2\pi^2K_{\rm IR}^2}{3}\right),
\qquad \rho([1-\varepsilon,1])\le32K_{\rm IR}^2v^2\varepsilon^2.
\]

All inverse-gap moments of order \(0<\alpha<2\) are finite. The endpoint \(\alpha=2\), the desired \(n^{-4}\) response, its nonzero amplitude, and shape Ward matching remain unproved. The earlier \(m_c^2\) and inverse-distance bounds remain valid in their broader signed-background scope.

The same two-layer theorem covers an arbitrary planar branch patch placed in a reflection plane. Its reflection-odd difference of opposite normal bulge insertions has a nonnegative correlation bounded uniformly by the same two cross products of bulk propagators. This applies to planar closed twist configurations and does not require line translation symmetry. It does not assign a stationary spectral measure to a curved line or cover arbitrary nonplanar geometry.

### Contact limit

One scalar vector component is an increasing function of the allocation field: \(V_y(k)=v[\mathbf1_A(p_k)+\mathbf1_A(q_k)-1]\). Its stationary process is associated. The [associated-line theorem](../work/line-average-limit.md) and finite susceptibility prove that, for either fixed component separately,

\[
Y_a(f)=\sqrt a\sum_kf(ak)V_i(k)
\]

converges for every finite family of real Schwartz tests to Gaussian contact fluctuations with covariance \(\chi_V\int fg\). The [all-order folded-moment bound](../work/line-moment-bound.md) supplies a uniform small exponential moment and upgrades this to convergence of every mixed Schwartz moment for that fixed component. The [Hermite-space proof](../work/line-distribution-limit.md) establishes full scalar convergence in \(\mathcal S'(\mathbb R)\), with all-order Hilbert norm bounds, joint two-component tightness, and mixed-moment uniform integrability. The subsequent joint theorem below identifies the pair without the still-unproved infinite-slice Markov interface of an earlier attempted proof.

The [finite-bundle theorem](../work/finite-bundle-response.md) extends the weighted propagator and analytic third-response argument to finitely many distinct bond-translation orbits. Endpoint copies may coincide, as they do for the four sides of the vector plaquette. Every diffuse bounded-\(\ell^2\) real coefficient array with convergent variance has a Gaussian score limit, all mixed moments, and locally uniform complex Laplace convergence. The coefficients need not point inward in the admissible coupling cube. The [joint vector application](../work/vector-joint-contact.md) therefore proves

\[
\mathsf Z_a=\sqrt a\sum_k V(k)\delta_{ak}
\ \Longrightarrow\ (W_x,W_y),
\qquad
\mathbb E[W_i(f)W_j(g)]=\delta_{ij}\chi_V\int fg,
\]

through the full mesh family in a fixed product Hermite Hilbert space and in the strong \(\mathcal S'^2\) topology. The two white noises are independent. Every mixed Schwartz moment, every finite positive Hilbert-norm moment, and every joint complex Laplace transform on compact parameter sets converges. The original insertion normalization stays fixed.

For real vector Schwartz profiles, the source functional obeys

\[
\Psi_a(\lambda f)
=\log\mu_\eta e^{\lambda\mathsf Z_a(f)}
=\tfrac12\chi_V\lambda^2\|f\|_2^2+O_{f,\Lambda}(\sqrt a),
\qquad \lambda\in[-\Lambda,\Lambda].
\]

At each fixed mesh, the induced four-row coupling perturbation is absolutely summable. Its bounded Hamiltonian defines a unique actual Gibbs state by density \(e^{\mathsf Z_a(f)-\Psi_a(f)}\), even if some couplings exceed the critically dominated interval. The inverse bounded tilt proves uniqueness, and free-box states converge to this law. Under it, the joint field tends to \(W+\chi_Vf\), with the same moment and transform conclusions. This argument is specific to the absolutely summable fixed-mesh perturbation; it does not establish an arbitrary \(\ell^2\) outward Gibbs state.

For two real profiles \(f,g\), put \(v=\chi_V\|f-g\|_2^2\). Their complete-law log likelihood tends to \(N(-v/2,v)\) under the \(g\)-law. Total variation tends to \(2\Phi(\sqrt v/2)-1\), affinity to \(e^{-v/8}\), and both directional Rényi divergences of each finite positive order \(\alpha\) tend to \(\alpha v/2\), including relative entropy at \(\alpha=1\). These are actual complete Gibbs laws at contact normalization, not displacement fields or projected slab laws.

The [contact subtraction](../work/vector-contact-response.md) identifies the local quadratic term explicitly. With \(h_a(k)=h(ak)\),

\[
\mathcal Q(h_a)=\chi_V\sum_kh_a(k)^2
-\operatorname{Var}\sum_kh_a(k)V_i(k)
=\sum_{n\ge1}C(n)\sum_k[h_a(k+n)-h_a(k)]^2\ge0.
\]

It is uniformly bounded for each smooth macroscopic source, with an explicit \(L^2/H^1\) bound and a Fourier multiplier bounded by a constant times \(|\theta|\). This subtracts the leading contact covariance, not all higher source terms.

At the proposed elementary displacement normalization, \(a^{-1}\sum h(ak)V_i(k)=a^{-3/2}Y_a(h)\), the scalar CLT proves non-tightness even after arbitrary deterministic centering for every nonzero test. Its variance has leading term \(\chi_Va^{-3}\|h\|_2^2\).

The stronger [finite-energy obstruction](../work/local-noise-obstruction.md) covers every nonconstant fixed observable \(F_k\) supported on finitely many transverse spins in one longitudinal slice, including nonlinear and transverse mixing. In any Gibbs state with uniformly bounded nearest-neighbor couplings,

\[
\sup_c\mathbb P\left(\left|a^{1-\Delta}\sum_kh(ak)F_k-c\right|\le M\right)
\le C\big(\sqrt a+Ma^{\Delta-1/2}\big).
\]

For \(\Delta>1/2\), and in particular displacement dimension \(2\), this proves non-tightness under any deterministic centering. The proof conditions on finitely many separated slice regions and extracts independent fair coins; it requires no CLT or global Markov property. A separate [filter theorem](../work/longitudinal-filter-obstruction.md) covers fixed finite longitudinal linear filters, including mixing both vector components. If their first nonzero coefficient moment has order \(m\), displacement-normalized smears are non-tight for \(m\le1\) and vanish in every finite \(L^p\) for \(m\ge2\).

The subsequent [finite-word theorem](../work/local-coboundary-obstruction.md) closes the exception for arbitrary fixed multiple-slice local observables. It classifies a local function by exact longitudinal differences \(\delta H=H\circ T-H\). If \(F\) is not a difference up to a constant, or is one difference of such a function, its displacement-normalized smears are non-tight under any deterministic centering. If \(F-\mu F=\delta^2H\), their variance is \(O(a\log(2/a))\) and they tend to zero in every finite \(L^p\). The finite-state word graph proves that these cases exhaust all fixed local functions, including arbitrary nonlinear and transverse mixing.

More generally, if the intrinsic difference order is \(m\), a nondegenerate pure-power line-field limit is possible only at \(\Delta=m+1/2\). Above that value there is anti-concentration; below it the fixed-test variance tends to zero. No existence or Gaussianity claim is made at the half-integer endpoint.

These results constrain ordinary random-field constructions. They leave contact-renormalized Schwinger functionals, mesh-dependent observables or support, nonlocal dressing, and a properly specified shape Ward limit open. The original bulk field is smeared in three dimensions with exponent below its independent local-noise threshold, so these obstructions do not negate that target.

For the scalar energy row, the [inhomogeneous distribution theorem](../msg/inhomogeneous-row-limit.md) now permits arbitrary deterministic signed backgrounds depending on the scale, without longitudinal stationarity. Set

\[
\mathsf Z_N=N^{-1/2}\sum_i(E_i-\mu_NE_i)\delta_{i/N},
\qquad
\rho_N=N^{-1}\sum_i\left[\sum_j\operatorname{Cov}_{\mu_N}(E_i,E_j)\right]\delta_{i/N}.
\]

The susceptibility measures may be signed. Their vague limits nevertheless have densities \(a(x)\) bounded above and below by positive model constants, by the row covariance coercivity and an \(O(N^{-1})\) localization error. The full sequence of energy-field laws converges in \(\mathcal S'\) exactly when \(\rho_N\) converges vaguely. Every resulting limit is Gaussian white noise with covariance \(\int a(x)f(x)g(x)\,dx\). Convergence holds in a fixed Hermite Hilbert space, in every mixed Schwartz moment, and for every joint complex Laplace transform on compact parameter sets. This scalar classification does not realize every possible intensity or prove Gaussianity of the three-dimensional bulk spin field. The joint vector identification uses the separate finite-bundle theorem above.

The [functional moderate-deviation theorem](../work/vector-moderate-deviation.md) controls the full two-component field beyond its fixed-amplitude Gaussian limit. If

\[
v_a\to\infty,\qquad av_a\log^2(e/a)\to0,
\]

then \(\mathsf Z_a/\sqrt{v_a}\) satisfies a full large-deviation principle with speed \(v_a\) in \(\mathcal H_{-3}^2\), and by continuous inclusion in the strong Schwartz dual. Its good rate is \(\|u\|_{L^2(\mathbb R;\mathbb R^2)}^2/(2\chi_V)\) on \(L^2\), and infinity otherwise. A uniform Hermite-mode concentration estimate supplies exponential tightness in this space. This is stronger than a finite-coordinate source calculation.

The actual source with microscopic amplitude \(\sqrt{av_a}\,f\) is an absolutely summable fixed-mesh coupling change. Under its unique Gibbs law the rate becomes \(\|u-\chi_Vf\|_2^2/(2\chi_V)\). For two such profiles, writing \(d=\chi_V\|f-g\|_2^2\), both directional Rényi divergences divided by \(v_a\) tend to \(\alpha d/2\) at every finite positive order \(\alpha\); the affinity and complete-law overlap \(1-\operatorname{TV}\) have logarithmic decay rate \(d/8\). These describe moderate contact fluctuations, not the noncontact field or a fixed microscopic source.

### Noncontact response

The [symmetric bundle estimate](../msg/symmetric-bundle-response.md) sharpens the source Taylor control. A common finite outward reference gives an anchored absolute third-tensor modulus \(C\delta^{1/3}\log(e/\delta)^{2/3}\). Contracting that modulus and using the exact half-turn \(V\mapsto-V\), which kills every odd baseline source cumulant, improves the real contact-source quadratic error to \(O(a^{2/3}[1+\log(1/a)]^{2/3})\), uniformly on fixed real parameter intervals. No fourth absolute row sum or infinite enhanced comparison state is assumed.

For the raw vector source \(Y_a(f)=\sum_kf(ak)\cdot V(k)\), define its exact quadratic contact defect

\[
\mathcal Q_a(f)=\chi_V\sum_k|f(ak)|^2-\operatorname{Var}Y_a(f).
\]

The [noncontact theorem](../msg/vector-noncontact-response.md) proves that every mesh sequence has a common subsequence, for all Schwartz profiles, with

\[
\mathcal Q_a(f)\longrightarrow
\mathcal E_k(f)=\int_0^\infty k(r)\|f(\cdot+r)-f\|_2^2\,dr,
\qquad
k(r)=\int e^{-rE}\,d\nu_*(E),\quad0\le k(r)\le A/r^2.
\]

The rescaled actual spectral kernels converge in \(C^\infty_{\rm loc}((0,\infty))\); uniform small- and large-distance tails exclude an extra hidden contact term. Disjoint compact sources have limiting raw cross covariance \(\int f(x)\cdot g(y)k(|x-y|)\,dx\,dy\), and separated reflected tests retain longitudinal reflection positivity.

Full-mesh convergence of \(\mathcal Q_a(f)\) for every profile is equivalent to existence of \(\kappa=\lim_n n^2C(n)\). If it holds, scaling forces \(k(r)=\kappa/r^2\) and the quadratic form is

\[
\pi\kappa\int_{\mathbb R}|\xi|\,|\widehat f(\xi)|^2\frac{d\xi}{2\pi}.
\]

Vanishing of \(\mathcal Q_a(f)\) for any one nonzero profile is equivalent to \(n^2C(n)\to0\). A finite vector second inverse-gap moment implies this zero case; an explicit abstract completely monotone calibration shows that the converse does not follow from the available spectral assumptions. Neither the actual tail limit nor a nonzero \(\kappa\) is proved.

For real \(t_a\to0\), \(t_a\ne0\), satisfying \(|t_a|^{4/3}[1+\log(1/|t_a|)]^{2/3}=o(a)\), the actual fixed-mesh source law realizes the same subsequential form:

\[
\frac{\log\mu_\eta e^{t_aY_a(f)}
-\tfrac12t_a^2\chi_V\sum_k|f(ak)|^2}{t_a^2}
\longrightarrow-\tfrac12\mathcal E_k(f).
\]

If \(\mathcal E_k\) is nonzero, its real limiting exponential is below one for some profile and has zero linear term, so it is not a moment generating functional of a centered random field. This sign constraint belongs to the specified contact subtraction, not to every possible renormalized Schwinger construction. A displacement-scale \(n^{-4}\) covariance gives the zero case at this normalization.

The separate [nonoverlapping-source comparison](../msg/separated-vector-source-response.md) works in the larger regime \(\varepsilon_a\log(e/a)\to0\). For real vector Schwartz profiles with \((|f_x|+|f_y|)(|g_x|+|g_y|)=0\), including touching zero boundaries, the actual mixed logarithm obeys

\[
|\Psi_a(sf+tg)-\Psi_a(sf)-\Psi_a(tg)|
\le C_{f,g}\varepsilon_a^2|st|,
\qquad
\Psi_a(f)=\log\mu_\eta e^{\varepsilon_aY_a(f)}.
\]

The two first source derivatives have the corresponding bounds. Thus the interaction is \(O(a)\) at contact strength and remains controlled even when \(\varepsilon_a\gg\sqrt a\). After division by \(\varepsilon_a^2\), these real-parameter interactions are locally precompact, with bounded mixed distributional derivative. Throughout that larger window, a unique or bilinear limit, a definite sign, or a nonzero coefficient is not identified.

The [Hessian identification](../msg/nonoverlap-hessian-response.md) proves a sharper conclusion in the window \(\varepsilon_a\log(e/a)=o(\sqrt a)\). Let \(J_a\) denote the divided mixed logarithm and \(\mathcal B_a(f,g)=\operatorname{Cov}(Y_a(f),Y_a(g))\). On each fixed real rectangle,

\[
\|J_a-st\,\mathcal B_a(f,g)\|_{C^2}
\le C_{f,g,S,T}\frac{\varepsilon_a\log(e/a)}{\sqrt a}.
\]

The logarithmic third-cumulant fiber bound and a weighted cross-difference identity retain the separated pair throughout the interpolation. Along each spectral subsequence, \(J_a\) consequently tends in \(C^2_{\rm loc}\) to \(st\int f(x)\cdot g(y)k(|x-y|)\,dx\,dy\). The integral is absolutely convergent even for touching supports. Vanishing of one nonzero nonnegative same-component pair's interaction, at fixed nonzero source parameters, is equivalent to \(n^2C(n)\to0\); convergence for every nonoverlapping pair is equivalent to existence of that tail limit. Neither criterion is proved to hold in the actual model. This reaches every amplitude \(a^p\), \(p>1/2\), but does not identify the contact-strength order-\(a\) coefficient or enlarge the one-source subtraction window.

### Fused replica response

The [fused response theorem](../work/fused-vector-response.md) starts from the pointwise identity \(|V(k)|^2=v^2\), with \(v=2b\). Since the actual vector covariance is \(C(n)I_2\),

\[
-\sum_{\alpha,\beta}\operatorname{cum}
(V_\alpha(i),V_\alpha(i),V_\beta(j),V_\beta(j))
=4C(|i-j|)^2.
\]

Two independent copies realize half this trace as the covariance of the bounded local observable \(W(k)=V^{(1)}(k)\cdot V^{(2)}(k)\): \(\Gamma(n)=2C(n)^2=O(n^{-4})\). Its positive spectral measure is twice the product pushforward of the native measure and has finite inverse-gap moments of every order below four. Thus \(\chi_W=\Gamma(0)+2\sum_{n\ge1}\Gamma(n)\) and \(M_2=\sum_{n\ge1}n^2\Gamma(n)\) are finite.

For a real scalar Schwartz test \(f\), put \(f_a(k)=f(ak)\), \(Y_a(f)=\sum_kf_a(k)W(k)\), and \(\Delta_1f_a(k)=f_a(k+1)-f_a(k)\). The exact two-subtraction form is

\[
\mathcal R_a(f)=a^{-2}
\left[\operatorname{Var}Y_a(f)-\chi_W\|f_a\|_{\ell^2}^2
+M_2\|\Delta_1f_a\|_{\ell^2}^2\right]\ge0.
\]

Along every common native spectral subsequence, it converges for all Schwartz tests to

\[
\mathcal R_k(f)=2\int_0^\infty k(r)^2
\left[r^2\|f'\|_2^2-\|f(\cdot+r)-f\|_2^2\right]\,dr.
\]

Uniform short- and long-distance tails justify both subtractions. The separated covariance kernel is \(2k(|x-y|)^2\); reflected self-pairings are nonnegative. Full convergence for all tests is equivalent to existence of the native \(\kappa=\lim_n n^2C(n)\), and vanishing for one nonzero test is equivalent to \(\kappa=0\) in the sense \(n^2C(n)\to0\). If the full limit exists, its Fourier multiplier is \((\pi\kappa^2/3)|\xi|^3\). These criteria are not proved to hold. This is a renormalized covariance of an actual replica observable, not a law limit for its unmodified displacement field or a conclusion about four separately smeared bulk legs.

### Shifted segment

The [discrete translation theorem](../work/line-shift.md) studies \(H_N\), the partition ratio for moving a straight segment of length \(N\) by one transverse lattice step. A symmetric transverse strip has exactly equal original and translated transfer maxima. The width comparison then proves

\[
0<H_N\le1,\qquad -\log H_N=o(N),\qquad
\mathcal E_N=\log\frac{H_{N+2}H_N}{H_{N+1}^2}>0,
\qquad \sum_{N=0}^\infty\mathcal E_N=-\log q<\infty.
\]

Here \(q=H_1<1\) has an explicit uniform strict upper bound. Each \(\mathcal E_N\) is a genuine mixed response of the two endpoint extensions in the already shifted background. The tail has a proved estimate in terms of transverse width and \(m_c\). The full sum includes contact contributions, whereas sufficiently distant terms cancel the specified local geometric subtractions.

The [periodic shape theorem](../work/periodic-shape-cost.md) now improves the actual unit-strength bounds to

\[
0<\mathcal E_N\le\frac{b}{(N+1)^2},\qquad
0\le-\log H_N\le b\left(\sum_{r=1}^N\frac1r+1\right),
\qquad b=8\beta_c^2K_{\rm IR}^2.
\]

Thus \(H_N\ge e^{-2b}N^{-b}\), and \(-\log(H_{N+1}/H_N)\le b/N\) for \(N\ge1\). One proof keeps the exact packet interaction remainder and the old zero pressure; an independent proof sums the actual two-endpoint mixed responses. These are finite geometric deformations with full physical coupling changes.

The probability spectral measure for \(H_N\) has support reaching 1; it is distinct from the centered vector measure \(\rho\). No width-uniform positive endpoint overlap or inequality transferring its low-energy behavior to \(\rho\) is proved.

The [segment endpoint theorem](../work/segment-spectral-endpoint.md) strengthens support contact to a lower mass estimate for this actual infinite-width measure:

\[
\nu_{\rm shift}([1-\varepsilon,1])
\ge\frac{e^{-2b}}{2(2b+1)^b}\,\varepsilon^b,
\qquad b=8\beta_c^2K_{\rm IR}^2,\quad0<\varepsilon\le1.
\]

Tilting the measure by \(\lambda^N/H_N\) and using its exact mean gap \(1-H_{N+1}/H_N\le b/N\) proves the bound without a width-limit interchange. Its inverse-gap and transfer-energy inverse moments diverge for every order \(\alpha\ge b\), including equality. This proves neither an atom at one nor a fixed inverse-moment conclusion for the native vector measure. The separate line-changing kernel has spectral weight \((1-\lambda)^2\nu_{\rm shift}\), so its finite second inverse-gap moment is consistent with this result.

The [free-cylinder theorem](../msg/cylinder-perron-affinity.md) now bounds the entire physical slice overlap at each compatible finite free transverse width. If \(A=|W|\) and \(L=\lceil2K_{\rm IR}A\rceil\), the vertex Simon inequality and the residual infrared prefactor give \(g_W(n)\le(K_{\rm IR}/L)2^{1-\lfloor n/L\rfloor}\) for \(n\ge L\), hence \(\sum_{n\ge1}ng_W(n)^2=O(\log A)\). The exact endpoint-response sum then yields

\[
\langle\psi_{0,W},\psi_{1,W}\rangle
=\frac{\langle\chi_{0,W},\chi_{1,W}\rangle}{\cosh\beta_c}
\ge cA^{-4\beta_c^2K_{\rm IR}^2}.
\]

The same cutoff gives scalar seam fidelity susceptibility \(\sup_t\|\partial_t\psi_{t,W}\|^2=O(\log A)\). The overlap is the affinity of the two stationary physical slice laws in the finite free cylinder. Those laws are not growing restrictions of the canonical infinite-width slice, and the bound may vanish as width grows. This polynomial affinity bound alone gives neither positive infinite-width fidelity nor a relative-entropy upper bound; the buffered observation comparison below supplies a different entropy estimate.

The [cylinder kink theorem](../work/cylinder-kink-response.md) removes the equal-pressure restriction for local critically dominated transverse changes with a common positive critical vertical matrix. For \(V=\sum_e\delta_e\sigma_e\), \(b_*=\sum_e|\delta_e|\), and \(p=\log(\Lambda_1/\Lambda_0)\), it proves bond-centered overlap at least \(e^{-b_*^2M_W}\), with \(M_W=O(\log A)\), and the exact bridge

\[
\langle\chi_0,\chi_1\rangle\cosh(p/2)
=\langle\psi_0,\cosh(V/2)\psi_1\rangle.
\]

Every non-Perron eigenvalue of a longitudinally constant critically dominated signed physical transfer satisfies \(|\lambda|/\Lambda\le2^{-1/L}\), \(L=\lceil2K_{\rm IR}A\rceil\). This full-space gap follows by applying the cylinder covariance bound to an eigen-observable and taking long-distance roots; no Walsh support factor remains. The gap permits signed vertical couplings. Actual sharp kink products use the narrower common positive vertical matrix and bond-centered transfers.

With Perron exterior vectors, adjacent overlaps at least \(a_*>0\), and dwell errors \(\varepsilon_i=2^{-N_i/L}\le a_*^2/8\), the pressure-subtracted product logarithm differs from the sum of interface costs by at most \(3a_*^{-2}\sum_i\varepsilon_i\). For local unit moves, dwell lengths \(O(A\log(A+1))\) control the error per block. This also bounds ordinary periodic excess pressure. At fixed width, summable dwell errors give a finite sparse-kink interaction remainder with a matching right Perron endpoint, after subtracting exact plateau pressures and interface costs. Actual sign fields must close where claimed; returning only to the same transverse line position is insufficient. No dense-kink or infinite-width limit is inferred.

The [growing-observation theorem](../work/cylinder-observation-transfer.md) compares locally agreeing specifications through Hamming transport. If a finite spin set \(D\) has a critical buffer of radius \(r\), then

\[
D(P_D\Vert Q_D)+D(Q_D\Vert P_D)
\le24\beta_c W_{1,D}(P_D,Q_D)
\le24\beta_c|D|m_c(r).
\]

Marginal finite energy makes the log density ratio \(24\beta_c\)-Lipschitz; the common boundary coupling controls expected Hamming disagreement. For the homogeneous infinite softened line, a cylinder interpolation and the triangle inequality for transport give

\[
J(\mu_s^D,\mu_t^D)
\le24\beta_c|D|[2m_c(r)+|t-s|\sqrt{\mathcal F_W}],
\qquad\mathcal F_W=O(\log|W|),
\]

where \(J\) is the sum of the two relative entropies. A compatible outer rectangle \(W_{4n}\), buffer \(n\), and interior radius \(r_n=\lfloor\min\{n^\gamma,m_c(n)^{-1/4}\}\rfloor\), \(0<\gamma<1/2\), give growing observations \(D_n\) and, uniformly for \(|t-s|\le1/n\),

\[
J(\mu_s^{D_n},\mu_t^{D_n})
\le C[\sqrt{m_c(n)}+n^{2\gamma-1}\sqrt{\log(2n)}]\longrightarrow0.
\]

The cylinder approximation on these same observations has both entropies vanishing uniformly in the baseline. No rate for \(m_c\) is assumed. The buffer and shrinking amplitude difference are essential; this is not a complete-plane or fixed unit-strength theorem, and no entropy triangle inequality is used.

The [quadratic transfer theorem](../work/quadratic-cylinder-transfer.md) improves the amplitude dependence while preserving the boundary order:

\[
J(\mu_s^D,\mu_t^D)
\le192\beta_c|D|m_c(r)
+(24\beta_c|D|+4)|t-s|^2\mathcal F_W.
\]

Its finite metric bridge transports both \(\log(P/Q)\) and its square, then applies a Hellinger estimate to the cylinder laws. This permits the same magnetization cutoff with any geometric radius cap \(n^\gamma\), \(0<\gamma<1\), or the concrete cap \(n/\log(en)\). At \(|t-s|\le1/n\), the latter choice gives \(J\le C[\sqrt{m_c(n)}+1/\log(en)]\to0\). The actual growing radius remains the smaller of that cap and \(m_c(n)^{-1/4}\); no polynomial lower rate for the observation size is asserted.

The [endpoint bridge](../work/segment-vector-bridge.md) gives the additional exact kernel \(G_N=H_N-2H_{N+1}+H_{N+2}\), with an explicit line-changing insertion and \(\sum_{N\ge0}(N+1)G_N=1-\nu_{\rm shift}(\{1\})\le1\). Its finite second inverse-gap moment comes from a translated ground-state factor. That factor cannot simply be dropped to identify \(G_N\) with the original vector. The [transfer calculation](../work/vector-coboundary.md) quantifies a nonvanishing finite-step correction and identifies the unresolved vector endpoint with an \(L^2\) Poisson or ground-state fidelity bound. A pathwise longitudinal coboundary is separately ruled out by the positive linear growth of the vector's partial-sum variance.

The [softened-pressure theorem](../work/softened-pressure-regularity.md) now proves \(p\in C^2([0,1])\), with continuous one-sided derivatives at the two geometric endpoints. For the homogeneous softened state at amplitude \(t\), its energy susceptibility satisfies

\[
p''(t)=4\beta_c^2\chi(t),\qquad
\operatorname{sech}^2(6\beta_c)\le\chi(t)
\le1+\frac{2\pi^2}{3}K_{\rm IR}^2,\qquad
\int_0^1\chi(t)\,dt=\frac{a_\beta}{\beta_c}.
\]

Both finite-width pressures and actual finite-segment pressures converge in \(C^2\). The all-background inverse-square energy estimate supplies a uniform summable tail; locally convergent couplings and uniqueness control the remaining finite-distance terms. The energy CLT, every moment, and compact real Laplace transforms also converge uniformly over \(t\in[0,1]\). At the endpoints an additional stochastic-order and determinant argument controls the outward Laplace tail. These are scalar energy fluctuations, not a vector displacement limit.

The [signed third-response theorem](../work/signed-spatial-third-response.md) now improves both approximation limits to \(C^3([0,1])\), with

\[
p'''(t)=8\beta_c^3\sum_{j,k\in\mathbb Z}
\operatorname{cum}_{\mu_t}(X_0,X_j,X_k).
\]

The series has a uniform absolute double tail. Finite-row interpolation justifies differentiating the susceptibility, while local uniqueness and an interior Cesàro argument retain the actual finite-segment law. The [Hölder addendum](../msg/signed-third-response-holder.md) first gave exponent \(1/11\). The [logarithmic refinement](../work/logarithmic-third-response.md) now balances the local profile cost \(O(\delta R)\) against the sharper tail \(O(R^{-1/2}(1+\log R))\). It gives the common third-derivative modulus \(O(\delta^{1/3}\log(e/\delta)^{2/3})\), uniform \(C^{3,\gamma}\) bounds, and convergence of both pressure approximations in that norm for every \(0<\gamma<1/3\). Their third-order Taylor remainders are uniformly \(O(|h|^{10/3}\log(e/|h|)^{2/3})\), including one-sided endpoint increments. The endpoint \(C^{3,1/3}\) claim without logarithmic loss, a fourth derivative, and analyticity remain unproved.

The pressure remains strictly negative in the interior and zero at both endpoints. Full finite-source entropy rates are its Bregman gaps, and affinity exponents are its midpoint gaps. In particular both full-state unit-shift entropy rates equal \(2\beta_c a_\beta\), and its full-state affinity exponent is \(-p(1/2)>0\). Those global laws become distinguishable despite the zero unit-shift partition pressure. Neither the pressure curvature nor these rates bound the second inverse-gap moment needed for physical Perron fidelity.

The [boundary-step theorem](../work/boundary-step-response.md) now sums the allocation response over a complete plane of probe positions. If \(\alpha=2\mathbf1_A-1\), \(u\) softens the one-row step, and \(g_r=G_c(2r+1,0,0)\), then

\[
\int_0^1\sum_{y,z}
\operatorname{Cov}_{\nu_u}(\alpha_{r,y,0},\alpha_{0,1,z})\,du
\le g_r/\beta_c.
\]

The profile's total transverse variation is exactly \(2g_r\). A monotone coupling of the original and one-step-translated allocations has optimal expected disagreement cost \(\sum_{r\le R}g_r=O(\log R)\) per longitudinal slice through depth \(R\). Bounded local odds turn this into symmetrized relative entropy at most \(24\beta_c\sum_{r\le R}g_r\) and affinity at least \(\exp[-6\beta_c\sum_{r\le R}g_r]\), a polynomial lower bound uniform across the entire remaining transverse direction. These statements concern allocation variables. Coarse-graining gives no lower bound on the full-spin or translated Perron overlap, and the integrated susceptibility does not settle the vector's original spectral endpoint.

The [physical-slice response theorem](../work/physical-slice-response.md) retains the missing orientation information and proves a separate full-spin estimate. At either geometric endpoint, the centered covariance \(A(n)\) of one plaquette bond energy satisfies

\[
\frac{C_V(n)}{v^2}\le A(n)\le\frac{2C_V(n)}{v^2}
\le\frac{4K_{\rm IR}^2}{n^2},\qquad n\ge1.
\]

Thus its susceptibility is finite, and its second inverse-gap finiteness is equivalent to that of the vector. This is a comparison of moments and nonnegative weighted sums; no reverse ordering of the spectral measures is inferred. The twice-differentiable pressure above requires the additional uniform parameter control. Width-independent or infinite-width endpoint fidelity remains unresolved; the finite-free-cylinder theorem above gives a polynomial bound at each compatible width.

For the finite segment source \(\mathcal B_N=2\beta_c\sum_{k=-N}^N\alpha_{q_k}\), the Fisher information of the **complete physical spin slice** at zero tilt obeys

\[
\mathcal I_N\le4\beta_c^2
\left[1+\frac{8\pi^2}{3}K_{\rm IR}^2
+16K_{\rm IR}^2\log(2N)\right].
\]

The proof uses positive transfer on finite symmetric strips, then passes through finite observed spin sets before exhausting the physical plane. It requires no unproved infinite-slice Markov property. This controls the quadratic entropy and affinity response; its Taylor remainder depends on \(N\). An exact entropy decomposition retains a nonnegative conditional-orientation residual, shown nonzero in a literal cube.

The [tilted-plane theorem](../work/tilted-plane-response.md) now observes the complete central physical plane at every amplitude \(\theta\in[0,1]\). With \(L_N=\beta_c^2[1+4\pi^2K_{\rm IR}^2/3+8K_{\rm IR}^2\log(2N)]\),

\[
I_N(\theta)\le4L_N,\qquad
\mathcal A(P_s,P_t)\ge e^{-L_N(t-s)^2/2},\qquad
\operatorname{TV}(P_s,P_t)\le\sqrt{1-e^{-L_N(t-s)^2}}.
\]

A mixed partition ratio pairs one longitudinal half from each amplitude; its central rung has the admissible midpoint coupling. Its exact identity is used only at finite transverse width, then its inequality passes through finite observed sets. For a literal unit-strength segment through the plane, affinity is at least a positive model constant times \((2N)^{-4\beta_c^2K_{\rm IR}^2}\). This is an \(O(\log N)\) Rényi-divergence bound of order one half, not a logarithmic relative-entropy bound or a positive entire-line overlap. The complete-slab Fisher and unrestricted affinity extensions are now proved below.

The subsequent [growing-segment amplitude theorem](../work/finite-segment-amplitude.md) controls that remainder in an explicit shrinking amplitude window. Allocation association puts a centered one-row energy sum below the corresponding two-row vector sum in convex order, so the vector's all-order moment bounds transfer to the segment score. With an explicit \(L_N\asymp\sqrt N\), and \(|\theta|L_N\le1/4\), the complete physical slice laws satisfy

\[
J(P_{\theta,N},P_0)
\le6\theta^2\mathcal I_N+15\theta^4L_N^4.
\]

Both entropy directions and affinity have explicit bounds. At \(\theta_N=t/L_N\), \(|t|\le1/4\), this gives \(\limsup J\le15t^4\) and \(\liminf\mathcal A\ge(1+4t^4)^{-1/2}>0\). For \(\theta_N=N^{-3/4}\), symmetric entropy is \(O(N^{-1})\) and total variation is \(O(N^{-1/2})\). These bounds observe the full physical plane, not an allocation projection. The window does not include a unit-strength change on an arbitrarily long segment and does not settle the entire-line overlap or second inverse-gap endpoint.

The [conditional reflection-positive theorem](../work/segment-slice-decoupling.md) improves the fixed-normalized-amplitude remainder to zero. For a positive half-space insertion \(F\), reflection positivity on the shared physical plane gives

\[
\mathbb E[F(F\circ\vartheta)\mid\mathscr P]
\ge \mathbb E[F\mid\mathscr P]^2,
\qquad
\mathcal A(Q_F,P_0)
\ge\frac{\mathbb EF}{\sqrt{\mathbb E[F(F\circ\vartheta)]}}.
\]

Here \(Q_F\) is the plane marginal of the normalized paired insertion. This inequality retains the complete physical orientations and assumes no conditional independence of the infinite half-spaces. Allocation association makes the two half-segment scores' Hoeffding covariance kernel nonnegative. Hölder interpolation in that kernel transfers their covariance \(O(\log N/N)\) to an exponential-covariance estimate, proving that plane total variation and both entropy directions vanish at every fixed sufficiently small \(t=\theta L_N\).

The subsequent [Gaussian-determinant estimate](../work/segment-moderate-amplitude.md) extends this result to every fixed \(t\) and to a growing interval. Put \(\overline r_N=\log(2N)/[16(\pi^2/3-1)(2N+1)]\). For every \(c<1/2\), uniformly over

\[
|t_N|\le c\sqrt{\log(1/\overline r_N)},
\qquad \theta_N=t_N/L_N,
\]

the complete physical-plane total variation and symmetric entropy tend to zero, and affinity tends to one. Thus the allowed lattice amplitude reaches a specified interval of order \(\sqrt{\log N/N}\). The determinant keeps a finite matrix's operator norm, which is \(O(\log N/\sqrt N)\), instead of imposing the earlier trace-based exponential radius. No Gaussian assumption about the Ising state is used.

The full Gibbs configuration retains a different response. The associated energy-row central limit theorem gives variance \(\sigma_A^2=\chi_A/b_E^2>0\) for \(B_N/L_N\). At fixed \(t\), full-state total variation tends to \(2\Phi(|t|\sigma_A/2)-1\), and affinity to \(e^{-t^2\sigma_A^2/8}\). If \(|t_N|\to\infty\) inside the displayed interval, full-state total variation tends to one and affinity to zero, while the complete midpoint plane still converges back in both entropy directions. These are finite-source perturbation statements with a vanishing lattice coupling change. The unit-strength case has the separate polynomial plane-affinity bound above; a positive entire-line overlap and the vector's second inverse-gap endpoint remain open.

The [growing-slab theorem](../work/slab-shape-response.md) now observes all physical spins in \(|z|\le h_N\). With its \(\overline r_N\asymp\log N/N\), \(R_N=\log(1/\overline r_N)\), and \(\rho_N=(2h_N+1)/(2N+1)\), it proves, uniformly for \(|t|\le c\sqrt{R_N}\), \(c<1/\sqrt2\),

\[
\operatorname{TV}\le C(\sqrt{\rho_NR_N}+\overline r_N^\gamma),\qquad
1-\mathcal A\le C(\rho_NR_N+\overline r_N^{2\gamma}),\qquad
J\le C(\rho_NR_N+\overline r_N^\gamma)
\]

for every \(0<\gamma<(1-\sqrt2c)/2\), when \(h_N=o(N/\log N)\). At compact normalized amplitude, \(h_N=o(N)\) suffices. The proof projects exterior sources onto the two boundaries of a finite-width slab before taking local and full-slab limits. A connected-partition estimate handles its central source at variance scale; entropy interpolation gives both entropy directions without an additional logarithmic loss on the slab window.

The [admissible-path amplitude theorem](../work/finite-amplitude-slab-response.md) now uses the general energy comparison throughout \(0\le\theta\le1\), retaining the actual critical coupling range. It proves

\[
1-\mathcal A\le\theta^2V_{N,h},\qquad
\operatorname{TV}\le\theta\sqrt{2V_{N,h}},\qquad
V_{N,h}\asymp h+\log(2N).
\]

Both relative entropies vanish under \(N\theta_N^4[h_N+\log(2N)]\to0\), while total variation only needs \(\theta_N^2[h_N+\log(2N)]\to0\). At a single physical plane, these conditions allow \(\theta_N=o((N\log N)^{-1/4})\) for both entropies and \(\theta_N=o((\log N)^{-1/2})\) for total variation. The proof controls central energy variance uniformly along the admissible path, then bounds the upper and lower likelihood tails separately. This improvement concerns positive geometric softening; the earlier two-sign determinant window retains its own scope. No fixed nonzero amplitude through the observed slab is covered by these vanishing conditions.

The [tilted complete-slab theorem](../work/tilted-slab-response.md) now proves

\[
I_{N,h}(\theta)\le W_{N,h}\le C[h+\log(2N)],
\qquad 0\le\theta\le1,
\]

and, for arbitrary admissible \(s,t\),

\[
1-\mathcal A(P_s,P_t)\le W_{N,h}|t-s|^2/8,
\qquad \operatorname{TV}(P_s,P_t)\le\sqrt{W_{N,h}}|t-s|/2.
\]

At each boundary, a shorter reflection-symmetric softened segment has the same conditional exterior score function. Adding the missing remote source changes its boundary density by a controlled chi-square amount; a fourth moment transfers the score variance at additive cost \(O(h)\). The new signed-row moment theorem supplies that fourth moment already uniformly in transverse width, so the Fisher estimate now holds on finite strips as well as canonically. Choosing an admissible orientation for the doubled source and using the likelihood-tail lemma also makes both entropies vanish under \(N|t-s|^4[h+\log(2N)]\to0\), uniformly in the baselines. The entropy length factor remains.

The [finite-amplitude slab-affinity theorem](../work/slab-affinity-response.md) supplies the additional finite-strength control:

\[
-\log\mathcal A(P_{N,h,s},P_{N,h,t})
\le C(t-s)^2[h+\log(2N)],
\qquad s,t\in[0,1].
\]

A positive transfer test compares to a physical model with a common central amplitude. Its linear central-source term cancels against the convex finite-width pressure. An admissible central second moment transfers the resulting affinity back to the actual pair; the Fisher bound only handles the small-distance case and a bounded remainder. The estimate is uniform in transverse width and passes to the canonical complete slab. The exact finite-strip factorization also gives the same order for distinguishing the two exterior amplitude orientations; its canonical conclusion is an inequality, not an asserted factorization. At unit strength and fixed slab thickness, affinity has a polynomial lower bound in \(N\). This does not give positive overlap of entire translated lines or improve the relative-entropy window.

The [mixed-slab entropy theorem](../work/mixed-slab-entropy.md) supplies an additional actual physical comparison. For \(n=N-h\ge1\), \(m=(s+t)/2\), let \(Q_{s,t}\) use amplitude \(s\) on the negative exterior, \(t\) on the positive exterior, and \(m\) on the entire central slab. Then, uniformly in finite width and canonically,

\[
D_2(Q_{s,t}\Vert P_s),\quad D_2(Q_{s,t}\Vert P_t)
\le16\beta_c\max(s,t)h+L_n(t-s)^2.
\]

This also controls every Rényi order from one through two in the same outgoing direction. Squaring the mixed density and dividing by an endpoint density leaves an admissible central transfer kernel; self-adjointness moves it onto the boundary vector where the inverse weight cancels. A slab-measurable central tilt gives

\[
D(Q_{s,t}^{\,r}\Vert P_s),\quad D(Q_{s,t}^{\,r}\Vert P_t)
\le C_E(2h+1)(r-m)^2+16\beta_c\max(s,t)h+L_n(t-s)^2
\]

for \(r\in[0,1]\). This includes literal one-sided unit-strength changes with cost \(O(h+\log N)\). Both exterior-orientation entropies are also bounded on that scale. The thickness term is not claimed quadratic in \(t-s\). Exact finite-strip identities leave reverse divergences from the uniform endpoints to the mixed state, while canonical Taylor identities leave conditional susceptibilities transported to a different observed law. Neither term is bounded on the desired projected scale; the endpoint entropy window's factor \(N\) remains.

For two unit-strength finite rung blocks of length \(L\), one on either side at distance at least \(D\) from the slab, the [unit-strength theorem](../work/unit-shift-localization.md) removes the previous exponential separation cost. Put \(\eta=2\beta_c^2K_{\rm IR}^2L^2/D^2\) and \(\delta=e^\eta-1\). Uniformly in slab thickness,

\[
\operatorname{TV}\le\sqrt{2\delta},\qquad
1-\mathcal A\le\delta,\qquad
J\le16\beta_cL\coth(2\beta_cL)\delta.
\]

Thus total variation is \(O(L/D)\), affinity deficit is \(O(L^2/D^2)\), and symmetric entropy is \(O(L^3/D^2)\) when \(D\) is at least a fixed multiple of \(L\). The corresponding sufficient vanishing regimes are \(D/L\to\infty\) for total variation and \(D/L^{3/2}\to\infty\) for both entropies. With only one exterior block, forward entropy is at most \(\eta\). The [physical transfer calculation](../msg/unit-transfer-localization.md) gives an exact intertwiner and a normalized cumulative endpoint tail \(O(L^2\varepsilon^2)\), with the source mean retained. The [separated-profile theorem](../msg/separated-profile-response.md) also controls the exact connected logarithm for unequal nonnegative profiles and either coupling sign. These remote estimates require the sources to stay outside the slab. The tilted-plane theorem above supplies a different finite-strength bound through the central plane, while a positive entire-line overlap remains unresolved.

The [infinite sparse-profile theorem](../work/sparse-shape-localization.md) goes beyond finite changes. For rung amplitudes \(0\le w_j^\pm\le1\) at offsets \(j\) on either side of any physical slab, define

\[
\mathcal H(w,v)=\sum_{i,j\ge1}\frac{w_iv_j}{(i+j)^2},\qquad
A_\pm=8\beta_c^2K_{\rm IR}^2\mathcal H(w^\pm,w^\pm).
\]

If both \(A_\pm\) are finite, the canonical modified slab law is absolutely continuous with respect to its original law, with total variation at most \(\sqrt{e^{A_+}+e^{A_-}-2}\). A mixed-profile increment estimate makes finite-truncation densities Cauchy, so this is an actual density theorem rather than a weak-limit inference. A one-sided change has an \(L^2\) density and forward entropy at most \(A_+\). Infinitely many unit flips at offsets \(D2^k\) have \(\mathcal H\le11/(9D^2)\), giving total variation \(O(D^{-1})\). The exact quadratic-form criterion also permits offsets \(D\lceil k(1+\log k)^p\rceil\) for \(p>1/2\). This is a sufficiency threshold for the method; no converse singularity or two-sided infinite-profile entropy theorem follows from this reflected quadratic-form criterion alone.

The [boundary-score theorem](../work/slab-boundary-score-entropy.md) gives a different, complete-slab result. For arbitrary signed critically dominated backgrounds differing by actual row increments \(d_j\), set

\[
\Omega_h(d)=2\sum_j|d_j|w_h(j),\qquad
w_h(j)=
\begin{cases}
1,&|j|\le h,\\
m_c(|j|-h-1),&|j|>h.
\end{cases}
\]

If this sum is finite, the canonical slab laws have bounded mutual densities. Their log likelihood \(f\) has essential oscillation and absolute value at most \(\Omega_h(d)\), both directed entropies are at most \(\min(\Omega_h,\Omega_h^2/8)\), and Jeffreys divergence is at most \(\min(\Omega_h,\Omega_h^2/4)\). Finite-region even-boundary disintegration controls each conditional score; truncating an infinite admissible profile makes the observed log densities Cauchy in \(L^\infty\). No global density between the complete Gibbs laws is required.

For a finite segment, write \(p=2h+1\), \(n=N-h\), and \(M_n=\sum_{j=0}^{n-1}m_c(j)\). The endpoint-to-endpoint budget is \(4\beta_c|t-s|(p+2M_n)\); each endpoint-to-midpoint-mixed budget is \(|t-s|(2\beta_cp+4\beta_cM_n)\). Thus the reverse mixed and direct endpoint entropies are \(o(N)\), uniformly in admissible amplitudes whenever \(h=o(N)\), including unit strength. This subextensive bound does not remove the missing logarithmic reverse estimate or improve the previously stated vanishing window on its own.

Sparse full-strength flips can have \(\Omega_h\) arbitrarily small while their squared coupling differences have infinite sum. Their complete Gibbs laws are then singular, while their complete slab laws have bounded mutual densities and both entropies arbitrarily small. The weighted condition is distinct from the earlier reflected quadratic-form criterion; no implication between those two sufficient conditions is claimed.

### Complete-observation susceptibility

The [plane fluctuation theorem](../work/plane-susceptibility-fluctuation.md) controls the actual conditional susceptibility of the physical source \(B_N=2\beta_c\sum_{i=-N}^NX_i\). Write \(P_u\) for its amplitude-\(u\) complete-plane marginal, \(U_{N,u}=\operatorname{Var}_{\mu_{N,u}}(B_N\mid\mathscr P)\), and \(\mathcal V_{N,u}=\operatorname{Var}_{\mu_{N,u}}B_N\). Uniformly in admissible \(u\),

\[
\|U_{N,u}-\mathcal V_{N,u}\|_{L^2(P_u)}
\le C\sqrt N[1+\log(2N)]^{3/2},\qquad \mathcal V_{N,u}\ge cN.
\]

The estimate has no observation-cardinality factor and also holds for any finite subset of the plane. A small real cross-half covariance, a complex zero-free estimate, and polynomial approximation control the cross-half fourth cumulant by \(CN\log^3(2N)\). Finite-box conditional independence and an observation martingale then give the actual infinite-plane result; no infinite-halfspace factorization is assumed.

The [slab extension](../work/slab-susceptibility-fluctuation.md) gives the same order for fixed half-thickness \(h\), and \(N^{1/2+o(1)}\) when \(h=o(\log N)\). Its explicit thickness cost includes \(e^{4\beta_ch}\). Let \(Q_{s,t}\) be the actual mixed source with exterior amplitudes \(s,t\) and central amplitude \((s+t)/2\). The known outgoing order-two Rényi bound transfers the normalized susceptibility of either endpoint \(u\in\{s,t\}\) to this same mixed observation law. For fixed \(\gamma\ge0\), \(\varepsilon>0\), and integers \(0\le h<N\),

\[
h\le\gamma\log N,\qquad
8\beta_c^2K^2|t-s|^2+24\beta_c\gamma\le1-\varepsilon
\quad\Longrightarrow\quad
\left|\frac{Q_{s,t}(U_{N,h,u})}{\mathcal V_{N,u}}-1\right|
\le C N^{-\varepsilon/2}[1+\log(2N)]^{3/2}.
\]

This removes the leading extensive term under the actual mixed law in the stated regime. The proved absolute-error bound does not reach logarithmic control, and the endpoint entropy identity instead contains \(P_t(U_{N,h,s})\). No new uniform-endpoint entropy window follows. A separate [finite-energy half-source construction](../msg/finite-energy-half-source-obstruction.md) has global flip symmetry, bounded linear half-sources, observed one-spin conditionals in \([1/4,3/4]\), bounded projected Fisher information and outgoing \(D_2\), but divergent reverse entropy along vanishing amplitudes. It excludes an implication from those abstract inputs alone; it is not a nearest-neighbor cubic-Ising counterexample.

The [higher-moment theorem](../work/plane-susceptibility-higher-moment.md) sharpens the actual plane fluctuation to

\[
\|U_{N,u}-\mathcal V_{N,u}\|_{L^p(P_u)}
\le C p^2N^{1-1/p}[1+\log(2N)]^{3/p},\qquad 2\le p<\infty,
\]

with a model constant independent of \(p\) and observation cardinality. A positive conditional exponential moment has variance \(O(\log N/N)\); its upper tail and the existing cross-half fourth cumulant give this bound. In the actual mixed law \(Q_{s,t}\), \(U_{N,u}/\mathcal V_{N,u}\to1\) for either \(u\in\{s,t\}\) in every fixed finite \(L^r\) whenever \(8\beta_c^2K^2|t-s|^2<1\), with a uniform conclusion under a fixed strict margin.

The separate [actual endpoint theorem](../work/endpoint-susceptibility-transfer.md) now controls the previously distinct expectation under \(P_t\), retaining the conditional variance defined in the \(s\)-law. On the complete plane it proves

\[
P_t\left|\frac{U_{N,s}}{\mathcal V_{N,s}}-1\right|
\le C\log(2N+1)D(P_t\Vert P_s)
+C\frac{[1+\log(2N)]^{3/2}}{\sqrt N}.
\]

The logarithmic entropy coefficient becomes a fixed constant when the defining amplitude \(s\) stays in \([\delta,1-\delta]\), \(\delta>0\). The proof bounds the exponential square of the bounded physical row score, passes it to conditional variance by Jensen, and combines it with the matching-law \(L^2\) error. It uses the actual directed endpoint entropy, not a mixed-source substitute.

Writing \(m=2N+1\) and \(d=|t-s|\), both transported absolute errors tend to zero if \(md^4(\log m)^2\to0\), uniformly including saturated amplitudes. If both defining amplitudes stay in a fixed interior interval, \(md^4\log m\to0\) suffices. These statements also hold on complete slabs with integer \(0\le h<N\), \(h\le\gamma\log m\), for fixed \(0\le\gamma<1/(8\beta_c)\). They add susceptibility transport to known entropy bounds; they do not enlarge the entropy-continuity window itself.

A finite-source density calculation gives the complementary complete-plane conclusion in every fixed \(L^r(P_t)\) under \(md^2\le\gamma\log m\), \(0\le\gamma<2/C_E\), with \(C_E=4\beta_c^2[1+2\pi^2K^2/3]\). The density proof uses finite-volume outward comparisons and actual bounded-source moments at saturated endpoints; it constructs no homogeneous infinite-line density. This all-moment window is narrower than the preceding first-moment window. Fixed-strength endpoint transport and an absolute logarithmic susceptibility remainder remain unresolved.

The [concentrated reflected-source example](../msg/concentrated-half-source-obstruction.md) retains extensive variance, a uniform global Gaussian source bound, every matching susceptibility moment with a uniform \(p^2\) factor, the conditional-exponential variance estimate, and the reflected information identities. Nevertheless its opposite fixed-endpoint expectation of normalized susceptibility diverges, and its reverse entropy is at least \(cM/(\log M)^5\). This is a positive finite abstract model, with observed-spin finite energy; its hidden activity coefficients grow, and it lacks the cubic spatial comparison for arbitrary physical profiles. Thus those enlarged scalar and matching-law inputs alone do not prove the remaining endpoint target.

The separate [six-spin ladder](../msg/cubic-ladder-susceptibility-sign.md) is a critically dominated cubic model with omitted couplings zero and the actual complete-plane observation. It has \(U_s(z)=8\beta_c^2\operatorname{sech}^2(-\beta_c+2\beta_cs+zJ)\), \(J=\operatorname{artanh}(\tanh^2\beta_c)\). The transported correction changes sign at \(s=1/2\). For \(1/2<s<t\le1\), all retained couplings are ferromagnetic and \(D(P_t\Vert P_s)>\int_s^t(u-s)I_u\,du\), with a nonzero cubic discrepancy at arbitrarily small gaps. This excludes deleting the correction by a universal sign rule, without contradicting the full critical model's logarithmic target.

### Symmetric sparse physical profile

The [symmetric sparse likelihood theorem](../work/symmetric-sparse-plane-likelihood.md) gives a fixed-strength result using actual spatial structure. Begin with any reflection-symmetric critically dominated signed cubic background and change the two horizontal rungs at heights \(\pm a_j\) by the same admissible increment \(\delta_j\), \(|\delta_j|\le2\beta_c\). Observe all physical spins in the central plane. For its original and infinite-profile laws \(P,Q\), the sufficient condition

\[
\sum_{j\ge1}e^{8\beta_c(1-1/p)(j-1)}a_j^{-2/p}<\infty,
\qquad p\ge2,
\]

gives both \(dQ/dP-1\in L^p(P)\) and \(dP/dQ-1\in L^p(Q)\), with a quantitative norm bound by that sum. In a symmetric finite free box, a reflected pair has observed density \(u^2/\mathbb Eu^2\); its chi-square cost \(O(a_j^{-2})\) and bounded density range pass to the actual complete-plane law. The density telescope uses the actual preceding profile at each step; a second telescope starts in the final canonical background and restores the pairs, supplying the inverse density. Local stability identifies both limiting measures but is not used alone to infer absolute continuity.

At heights \(a_j=D\lceil e^{j^2}\rceil\), every fixed \(p\ge2\) has both centered density moments bounded by \(B_pD^{-2}\), and both directions of every finite Rényi order above one have cost \(O_p(D^{-2})\). Geometric heights \(a_j=Dq^j\) suffice at order \(p\) when \(\log q>4\beta_c(p-1)\). Infinitely many unit-strength flips are permitted; the complete Gibbs laws can be mutually singular while these plane restrictions are equivalent.

For each fixed profile, define \(U_N\) and \(V_N\) from its own finite row source as above. The opposite sparse-profile law obeys, for every fixed \(r\ge1\),

\[
\mathbb E_{\rm opposite}\left|U_N/V_N-1\right|^r
\le C_r(1+B_2/D^2)^{1/2}
N^{-1/2}[1+\log(2N)]^{3/2}.
\]

This is the absolute \(r\)-th moment; its norm rate has exponent \(-1/(2r)\). The two backgrounds can remain fixed with full-strength increments as \(N\) grows, and the reverse direction uses the susceptibility defined in the reverse baseline. Only the density's second moment is needed, so geometric \(q>e^{4\beta_c}\) already suffices for every fixed transported susceptibility moment. The uniform row, dense mask, nonsymmetric profiles, and fixed-strength homogeneous endpoint remain outside this theorem.

The [polynomial sparse transport theorem](../work/polynomial-sparse-plane-transport.md) obtains weaker likelihood integrability at substantially denser spacing. For the same reflected physical changes, set

\[
q_n=2K_{\rm IR}^2\sum_{i,j>n}
\frac{|\delta_i\delta_j|}{(a_i+a_j)^2}.
\]

Finite \(q_0\) gives mutual absolute continuity of the actual complete-plane laws, with squared Hellinger tail at most \(q_n\) in both finite-prefix constructions. A finite-box reflected affinity identity controls a whole block of changes; square-root densities are Cauchy in each actual baseline, and canonical local stability identifies their limits. Finite-prefix density bounds give the event modulus
\(Q(A)\le2e^{8\beta_cn}P(A)+2q_n\), with its reverse version. If \(\sum_nq_n<\infty\), both relative entropies are at most
\((9+4\log4)q_0+32\beta_c\sum_nq_n\).

For \(a_j=D\lceil j^s\rceil\), \(s>1\), the tail is \(q_n\le C_sD^{-2}(n+1)^{2-2s}\). Thus both entropies are \(O(D^{-2})\) for \(s>3/2\). Combining the event modulus with the matching-law susceptibility tail gives, for each fixed \(r\ge1\) and \(s>r+1\),

\[
\mathbb E_{\rm opposite}|U_N/V_N-1|^r
\le C_{\beta_c,K_{\rm IR},s,r}\left[\varepsilon_N^{1/4}
+D^{-2}\{\log(1/\varepsilon_N)\}^{2r+2-2s}\right]\longrightarrow0,
\qquad \varepsilon_N=\frac{[1+\log(2N)]^3}{N}.
\]

Both directions keep the susceptibility defined in its own baseline and the profiles fixed as \(N\) grows. Heights \(D\lceil j(1+\log j)^\gamma\rceil\), \(\gamma>1/2\), already give equivalence and transport in probability. The single subexponential profile \(D[j+\lceil e^{(\log(j+1))^2}\rceil]\) supports both entropies, every fixed positive-part log-likelihood moment, and every fixed susceptibility moment. No likelihood power moment above one follows from this proof. The near-linear example has no entropy or unbounded-moment claim; the homogeneous endpoint remains outside the finite-budget condition.

### Homogeneous finite observation

The [pinned-pattern theorem](../work/pinned-pattern-line-transfer.md) directly observes the homogeneous softened-line family \(\mu_\theta\), \(0\le\theta\le1\), on any \(k\) physical spins in one fixed plane perpendicular to the line. Their transverse position and diameter are unrestricted. If \(P_\theta^D=\mu_\theta|_D\), then

\[
I_D(\theta)\le\mathcal I_k=O(\log(k+1)),\qquad
-\log\mathcal A(P_s^D,P_t^D)\le\tfrac14\mathcal I_k|t-s|^2,
\]
\[
J(P_s^D,P_t^D)\le(1+3\beta_c k)\mathcal I_k|t-s|^2.
\]

An auxiliary ghost represents arbitrary signed pins, but GHS is applied only to the positive reference. The general-graph signed energy comparison and finite energy then bound the conditional energy shift on row \(j\ne0\) by \(Ck^3/j^2\). This gives a uniform log-density truncation error \(Ck^3|t-s|/N\) and an absolutely convergent actual homogeneous score series. Combining that tail with the finite-segment plane Fisher bound at \(N=O(k^3)\) proves the logarithmic result without a free-cylinder boundary error.

At unit strength the explicit affinity lower bound is \(c_{\beta,K}k^{-12\beta_c^2K_{\rm IR}^2}\). For a square observation of radius \(\lfloor n/\log(en)\rfloor\), both entropy directions vanish at rate \(O(1/\log(en))\), uniformly for \(|t-s|\le1/n\). This removes the former magnetization cutoff in this finite-plane scope. It proves neither positive complete-plane overlap nor logarithmic reverse entropy on a complete slab.

The [finite-pinning contrast theorem](../work/pinned-susceptibility-contrast.md) additionally controls the actual conditional covariance in every critically dominated signed background. Here \(X_i=\sigma_{(0,0,i)}\sigma_{(1,0,i)}\) is the raw row bond product. If \(D\) consists of \(k\) physical spins in the plane \(z=0\), then, uniformly in its pattern and transverse position,

\[
\sum_{i,j\in\mathbb Z}
\left|\operatorname{Cov}(X_i,X_j\mid\sigma_D)
-\operatorname{Cov}(X_i,X_j)\right|
\le\mathcal C_k=O(k^{18/5}).
\]

An explicit absolute tail makes this stable under finite-source exhaustion. With \(M_k=(2\beta_c)^2\mathcal C_k\), the conditional variance of \(B_N=2\beta_c\sum_{i=-N}^NX_i\) differs from its unconditional variance by at most \(M_k\), independently of \(N\). Its transport between observation laws costs at most \(2M_k\) times their total variation. Homogeneous pattern probabilities are \(C^2\); for \(d=|t-s|\), their Jeffreys divergence satisfies

\[
J(P_s^D,P_t^D)\le\mathcal I_kd^2
+\tfrac13M_k\sqrt{\mathcal I_k}\,d^3,\qquad
\mathcal I_k=O(\log(k+1)).
\]

The cubic term controls the actual transported conditional susceptibility, but its polynomial cardinality cost gives no fixed-strength logarithmic dense-plane or complete-slab entropy theorem.

The [sparse-observation theorem](../work/sparse-observation-line-transfer.md) retains the spatial magnetization factor in ghost pinning. Its deterministic sequential budgets \(\Gamma_j\) bound each conditional log-probability derivative for every preceding spin pattern. Conditional Bernoulli likelihoods give

\[
D_\alpha(P_t\Vert P_s),\ D_\alpha(P_s\Vert P_t)
\le\tfrac{\alpha}{2}|t-s|^2\sum_j\Gamma_j^2,\qquad\alpha\ge1.
\]

For the actual infinite ray \(a_j=(\lceil Rj^2\rceil,0,0)\), \(R\ge2\), the sum is at most \(C/R^2\). The complete observed laws are mutually absolutely continuous, with all finite likelihood and inverse-likelihood moments, even at unit source strength. For \(a_j=(\lceil Rj^p\rceil,0,0)\), \(p>2\), the stronger sum \(\sum_j\Gamma_j=O_p(R^{-1})\) bounds the logarithmic density uniformly. Lower positive Rényi orders follow by monotonicity. This is sparse observation of a homogeneous source change, distinct from sparse source changes or a dense plane. The complete homogeneous Gibbs laws remain singular when the amplitudes differ.

The [dense-block theorem](../work/dense-block-observation-transfer.md) extends fixed-strength information control to every physical spin in

\[
\mathcal O_R=\bigcup_{j\ge1}
\bigl[(\lceil Rj^8\rceil,0,0)+\{-j,\ldots,j\}^3\bigr],\qquad R\ge8.
\]

For its homogeneous observed laws, both directed Rényi divergences satisfy \(D_\alpha(P_t^R\Vert P_s^R)\le C\alpha|t-s|^2/R^2\), including the reversed direction, for every \(\alpha>1\); both relative entropies have the corresponding bound. The laws are mutually absolutely continuous. At each finite collection, a common DLR interior kernel reduces information exactly to the block boundaries, and a reverse reveal order makes their squared score budgets summable. The cubes grow and are fully observed, but their infinite collection is spatially sparse. No dense-plane conclusion is inferred.

### Canonical junction

The [junction and relocation theorem](../work/junction-relocation.md) identifies the normalized physical Perron product with an actual midpoint junction:

\[
\nu_W(s)=\frac{\psi_{0,W}(s)\psi_{1,W}(s)}
{\langle\psi_{0,W},\psi_{1,W}\rangle}.
\]

For two critically dominated transverse plateau fields differing on a fixed finite set, with the same positive vertical couplings \(\beta_c\), this is the row-zero law with their average coupling at row zero and the respective plateau fields below and above it. Hence it has a canonical infinite-width local limit even if the unnormalized overlaps vanish. Sharp physical junction rows are its tilts by \(e^{-V/2}\) and \(e^{V/2}\). Their local expectations identify the actual line-pressure difference

\[
p_J=\log\frac{\nu(e^{V/2})}{\nu(e^{-V/2})},
\qquad
\lim_W\frac{a_{\chi,W}}{a_{\psi,W}}
=\sqrt{\nu(e^{V/2})\nu(e^{-V/2})}.
\]

The original-spin window insertion retains the exact sharp transfer order. Fixed local expectations converge with boundary error \(O(|A|m_c(r))\) when the observed set's radius-\(r\) buffer and all adjacent interactions are retained, without dividing that error by an affinity. For the oriented straight axis-line unit shift, \(p_J=0\), the midpoint bond mean is zero, and the adjacent sharp-row bond means are \(-\tanh\beta_c\) and \(+\tanh\beta_c\).

For a fixed finite palette of critically dominated transverse fields agreeing outside one fixed finite edge set and sharing the positive vertical coupling \(\beta_c\), retain a fixed word of actual sign fields and move kink \(j\) by \(h_j\) rows. Put \(b_j=\|\kappa^j-\kappa^{j-1}\|_1\), \(B_*=\max_{a,b}\|\kappa^a-\kappa^b\|_1\), and let \(g_i\) be the smaller initial and final neighboring gap, with infinite exterior gaps. In every free cylinder and canonically,

\[
\left|\log\mathcal R-\sum_jh_j(\pi_{j-1}-\pi_j)\right|
\le2K_{\rm IR}^2B_*
\sum_j b_j|h_j|(g_{j-1}^{-1}+g_j^{-1}),
\]

using the corresponding finite-cylinder pressures before taking width to infinity. The isolated interface factors cancel exactly; remote response is summable. In particular, alternate the actual straight axis line and its unit translate across \(2R\) full-strength kinks at gaps \(R^2\). Moving each kink by at most one row gives an uncorrected full-space ratio tending to one with logarithmic error at most \(32\beta_c^2K_{\rm IR}^2R/(R^2-2)\). For arbitrary simultaneous free-width exhaustion, the finite pressure mismatch is at most \(C m_c(r_W)\sum_j|h_j|\); \(Rm_c(r_W)\to0\) suffices in this example. Reflection-compatible cylinders for that straight unit-shift pair have equal pressures exactly.

Rigidly translating a compact excursion instead has isolated ratio exactly one irrespective of plateau pressures. If \(D=I\triangle(I+h)\) and the remote set of rows satisfies \(J\cap(I\cup(I+h))=\varnothing\), its actual relative logarithm is at most

\[
2K_{\rm IR}^2b^2\sum_{p\in D,q\in J}|p-q|^{-2}.
\]

The bound applies to an infinite remote array, with an explicit summable exhaustion tail, and includes a positive-density periodic array of bounded excursions. It does not give an absolute infinite insertion product, a force bound for an unbounded ribbon, or a positive infinite-width individual overlap.

The [exact junction response](../work/junction-ward-response.md) adds a connected hierarchy. For the sharp straight unit junction, put \(s=\sinh(2\beta_c)\), \(q=\mu_0e^{2\beta_cX_0}<1\), and \(a=(\cosh(2\beta_c)-q)/s\). Its finite relocation density gives

\[
s\operatorname{Cov}_J(X_1,F)=\mu_J(F)-\mu_J(\mathsf t_-F).
\]

The physical energy-column law is associated. With \(K_j=\operatorname{Cov}_J(X_1,X_{1+j})\), its mean profile is monotone between \(-a\) and \(a\), and

\[
K_j\ge0,\qquad K_0=\operatorname{sech}^2\beta_c,\qquad
\sum_jK_j=\frac{2a}{s},\qquad
\sum_{j\ge1}K_j=\frac{1-q}{s^2}.
\]

The optimal extended Hamming transport cost between entire energy columns at junction positions separated by \(h\) rows is exactly \(a|h|\). The connected translation identity retains a quadratic correction:

\[
C_J(n,m)-C_J(n-1,m-1)
=s\kappa_J(X_1,X_n,X_m)+s^2K_{n-1}K_{m-1}.
\]

The anchored third tensor is absolutely summable. Its full diagonal sum equals \(-s\sum_jK_jK_{j+k}\), and the total third susceptibility is \(-4a^2/s\). For \(k\ge0\), the actual stationary energy covariance is

\[
C_X(k)=K_k+s\sum_{r\ge2}\kappa_J(X_1,X_r,X_{r+k})
+s^2\sum_{j\ge1}K_jK_{j+k}.
\]

Both series converge absolutely. The half-diagonal third term has no proved sign or little-o inverse-square bound, so this formula does not establish the native vector's spectral tail.

The [conditional continuation](../work/junction-conditional-response.md) combines that term and its covariance product. Put \(b=\tanh\beta_c\), \(v=\operatorname{sech}^2\beta_c\), and
\(\Delta(n,m)=\operatorname{Cov}_J(X_n,X_m\mid X_1=+1)-\operatorname{Cov}_J(X_n,X_m\mid X_1=-1)\). Then

\[
\kappa_J(X_1,X_n,X_m)+sK_{n-1}K_{m-1}
=\tfrac v2\Delta(n,m),\qquad
C_X(k)=K_k+b\sum_{r\ge2}\Delta(r,r+k).
\]

The double sum of \(|\Delta|\) is finite. The actual one-row midpoint law is the equal mixture of the two conditional laws, and \(\Delta\) is twice its anchored third cumulant. Conditional reflection sends \(\Delta(n,m)\) to \(-\Delta(2-n,2-m)\); it cancels full diagonals and the central strip, while pairing the two unknown outer tails.

In each compatible finite free cylinder, vary the selected rung between \(-h\) and \(+h\), keeping the other transverse couplings and the positive vertical coupling at their original values. For the physical Perron overlap \(O_W(h)\) and its actual junction kernel,

\[
-\partial_h\log O_W(h)
=\tanh h+2\sinh(2h)\sum_{k\ge1}kK_{W,h}(k),
\qquad0<h\le\beta_c.
\]

The polynomial affinity bound controls its nonnegative integral, without giving a width-uniform endpoint derivative. Two finite obstructions preserve distinct scopes: a cube with critical face couplings violates general allocation GHS and covariance ordering, while a compatible cylinder with all coupling magnitudes \(\operatorname{artanh}(1/10)<\beta_c\) has a negative polynomial-square junction moment. Its exact integer-interval certificate excludes a positive longitudinal moment measure and complete monotonicity in that weakened model. Neither example determines the critical half-diagonal correction, the all-critical cylinder spectrum, or the native vector tail.

The [junction information theorem](../work/junction-information-limit.md) instead translates the actual sharp junction by \(h\) rows. For the complete laws \(P,Q_h\), the exact log likelihood ratio is \(-2\beta_c S_h\), where \(S_h=\sum_{j=1}^hX_j\). The scalar statistic is sufficient for all the information quantities in this theorem. Both directed entropies equal \(2\beta_c a h+O(\log h)\). The exact affinity obeys

\[
A_h=e^{-\tau h+O(\log h)},\qquad
\tau=-p(1/2)>0.
\]

Their actual Hellinger midpoint has a zero-coupling seam on the block. Signed third-row summability gives its central limit, and conditional finite energy gives uniform Fourier damping. The resulting span-two local limit yields

\[
1-\operatorname{TV}(P,Q_h)
=A_h\frac{2B_{\beta_c}(h)}
{\sqrt{2\pi\chi_{\rm mid}h}}\,(1+o(1)),\qquad
B_\beta(h)=
\begin{cases}\coth\beta,&h\text{ even},\\
\operatorname{csch}\beta,&h\text{ odd}.
\end{cases}
\]

Here \(\chi_{\rm mid}\) is the stationary midpoint energy susceptibility. The complete-law discrimination rate is \(\tau\), and fractional Rényi rates for \(0<\alpha<1\) are \(p(1-\alpha)/(\alpha-1)\). The prefactor is relative to the exact \(A_h\); an unknown polynomial boundary factor remains after subtracting only the pressure. This is no individual-corner normalization or native noncontact limit.

The [strict contraction theorem](../work/strict-junction-contraction.md) applies more generally to any critically dominated signed transverse background with common positive vertical coupling \(\beta_c\). A feature expansion of that vertical kernel gives a width-independent lower bound \(c_1>0\) for one-step physical bond covariance. Susceptibility implies \(u''\ge(1+2c_1)u\) for the seam Perron eigenvalue. An endpoint comparison yields

\[
0\le\tfrac12(S_-/\Lambda_-+S_+/\Lambda_+)\le q_*I,\qquad q_*<1,
\]

retaining unequal plateau pressures. These are finite-width operators with uniform constants. The [dense-kink consequence](../work/dense-kink-pressure.md) controls exact noncommuting products, giving for \(r\) maximal shifted runs on a finite row set \(I\),

\[
c r\le-\log H_I+p|I|\le(2\beta_c+p)|I|,\qquad c=-\log q_*>0.
\]

Every positive gap is allowed, including one row. For a nonconstant cyclic period-\(T\) binary word with \(M\) shifted rows and \(r\) shifted runs, the corresponding per-period pressure satisfies \(cr\le Mp-p_T\). Canonically the actual straight unit shift has \(p=0\). Its alternating unit bulges approach a straight segment in Hausdorff distance as the mesh vanishes, yet their bare ratio is at most \(e^{-cL/(2a)+o(a^{-1})}\). Their extra physical connector length does not vanish; the result identifies a bare-continuity obstruction and leaves counterterms open.

For a general closed periodic palette word with \(k\) kinks and minimum cyclic gap \(d\ge2\), let \(F_i\) be the actual per-period pressure increment from moving only kink \(i\) one row rightward, using this same direction for every kink. Put \(b_{\max}=\max_i\|\kappa^{i-1}-\kappa^i\|_1\). Full translation has exactly zero pressure, and the finite two-source bound gives

\[
\left|\sum_iF_i\right|
\le 2\zeta(2)K_{\rm IR}^2b_{\max}^2 k/d^2.
\]

This controls the signed sum, not the sum of absolute individual forces. In the balanced straight-line word with \(d\) rows at each position, field exchange makes the two increments equal. The actual duty-cycle move \((d,d)\to(d+1,d-1)\), at fixed period \(2d\), therefore costs at most \(\pi^2\beta_c^2K_{\rm IR}^2/d^2\) in absolute pressure. Its finite-width form requires the reflection-compatible cylinders. It gives no comparison between different balanced periods or a generic ribbon force.

The [dilute normalization theorem](../work/dilute-kink-normalization.md) compares different two-block periods. Take two admissible transverse plateaus agreeing outside a fixed finite transverse edge set and sharing positive vertical coupling \(\beta_c\). Write \(V_z\) for their coupling-potential difference on row \(z\), and \(p\) for the pressure difference. Let \(H_n^{(0)}=\mu_0\exp(\sum_{z=1}^nV_z)\), \(c_n^{(0)}=-\log H_n^{(0)}+np\), and \(C(n,m)=np-P(n,m)\) be the excess cost of an \(n\)-row excursion with an \(m\)-row gap. The reverse self-cost is \(c_m^{(1)}=-\log H_m^{(1)}-mp\), where \(H_m^{(1)}=\mu_1\exp(-\sum_{z=1}^mV_z)\). It proves

\[
0\le C(n,m)\le\min\{c_n^{(0)},c_m^{(1)}\}
\le2b_*^2K_{\rm IR}^2(H_{\min(n,m)}^{\rm harm}+1),
\]
\[
0\le c_n^{(0)}-C(n,m)
\le2b_*^2K_{\rm IR}^2\zeta(2)\frac{n^2}{m(2n+m)},
\]

where \(b_*\) is the total absolute transverse coupling change. Positive transfer congruences make \(C\) nondecreasing in both lengths, and the dilution bound extracts each specified-length self-cost. At fixed \(n\), gap and width may exhaust without a relation; growing \(n\) additionally needs control of its finite-width self-cost. The common extended limit of the two self-cost sequences may still be infinite.

For \(r\) excursions in a closed period, subtracting their actual isolated self-costs leaves an explicit interaction budget at most \(2\zeta(2)b_*^2K_{\rm IR}^2r(n_*/g_*)^2\), with maximum run length \(n_*\) and minimum gap \(g_*\). An actual \(N\)-period insertion divided by those isolated insertion factors has logarithm bounded by \(N\) times this budget. Thus \(R\) runs of lengths in \([R,2R]\), gaps in \([R^2,2R^2]\), and \(N=\lfloor\sqrt R\rfloor\) give a canonical renormalized finite ratio tending to one. This controls a specified-length excursion subtraction, without establishing a finite individual-corner counterterm or a dense continuum theory.

The [depth-plane theorem](../work/junction-plane-response.md) folds the actual sharp junction into allocation coordinates \(\alpha_{r,x,z}\), with anchor \(X_1\), and proves

\[
R_r(x,z)=\operatorname{Cov}_J(X_1,\alpha_{r,x,z})\ge0,\qquad
\sum_{x,z}R_r(x,z)=\frac{2G_c(0,2r+1,0)}{\sinh(2\beta_c)}.
\]

The entire transverse–longitudinal plane is summed at a fixed junction. The transverse tail is at most \(8m_c(M)/\sinh(2\beta_c)\), uniformly in depth, with no power law assumed for \(m_c\). Ordered allocation transport by \(h\) rows has exact weighted cost \(|h|\sum_rw_rG_c(0,2r+1,0)\). The theorem gives no longitudinal-tail rate or connected geometry of the disagreement set.

The [two-source theorem](../work/junction-two-source-response.md) independently changes the two half-lines, leaving the anchor coupling fixed. The logarithmic ratio \(Q_N\) of their source normalizations under \(X_1=+1\) and \(-1\) converges to

\[
Q_\infty(t,u)=-(t+u)+
\log\frac{\sinh((\delta+\pi)/2)}{\sinh((\delta-\pi)/2)},\qquad
\delta=2\beta_c+t-u,\quad
\pi=P(\beta_c+t)-P(-\beta_c+u),
\]

for \((t,u)\in[-2\beta_c,0]\times[0,2\beta_c]\), with its nonsingular extension at \(\delta=0\). Here \(P\) is the homogeneous raw-coupling pressure. The value error is \(O(N^{-1})\), and convergence is in \(C^2\) at rate \(O(N^{-1/5}[1+\log N]^{4/5})\). The Hessian equals the absolutely summed actual conditional-covariance difference over the corresponding whole quadrants. These integrated identities leave the fixed-lag half-diagonal and native tail unresolved.

The [longitudinal localization theorem](../work/junction-longitudinal-localization.md) adds an absolute half-diagonal estimate at the actual junction:

\[
\sum_{r\ge L}|\Delta(r,r+k)|
\le\frac4{v_0}\sum_{j\ge L+k-1}K_j
=O((L+k)^{-1}),\qquad L\ge2,\ k\ge0.
\]

Its exact bridge truncation error is at most \(2[a-m_{L+k-1}]\). A binary-field covariance lemma under the allocation lattice condition gives \(|\Delta(a,c)|\le4\min(R(a),R(c))/v_0\); no GHS sign is used. Combining the existing transverse modulus with the pointwise energy bound gives a depth-uniform full-plane longitudinal tail

\[
\sup_r\sum_{x,\,|z-1|>N}R_r(x,z)
\le\inf_{M\ge0}
\left\{\frac{8m_c(M)}s+\frac{4K^2(2M+1)}N\right\}\longrightarrow0,
\]

where the infimum is over integers. The conditional covariance-difference kernel between depth planes \(r,q\) is Hilbert–Schmidt with norm at most \(4\sqrt{g_rg_q}/b\), where \(g_r=G_c(0,2r+1,0)\). Only that difference form extends to arbitrary \(\ell^2\) profiles. Compactness, the longitudinal modulus, and the absolute tail do not control the retained growing junction covariance at inverse-square scale or the native second inverse-gap endpoint.

The [dense-mask theorem](../work/dense-mask-normalization.md) concerns annealed averages of actual full-strength masks on \(n\) rows. Let \(A_n\) be the uniform average over all masks and \(A_{n,m}\) the average restricted to \(2|I|-n=m\). With \(t_c=\tanh\beta_c\), \(\chi_{\rm mid}\) the stationary zero-seam susceptibility, and \(v=1-t_c^2+t_c^2\chi_{\rm mid}\ge1+2t_c^4>1\),

\[
\frac{A_{n,m}}{A_n}
=v^{-1/2}\exp\!\left[\frac{m^2}{2n}(1-v^{-1})\right]+o(1)
\]

uniformly on matching-parity \(|m|\le C\sqrt n\). The exact spin marginal is a zero-seam block between two minus plateaus; its mean is \(O(\log n)\), with no exact centering asserted. A span-two local limit and conditional mask independence give the displayed normalization and a positive kink density under the partition-weighted mask law even after central occupancy conditioning. The all-mask average has \(\log A_n=-\rho n+O(\log n)\), \(\rho>0\); its boundary factor and the extreme-occupancy isolated interval cost remain unresolved.

The [extreme-mask theorem](../work/extreme-mask-boundary.md) reaches the full-interval endpoint through the actual hole sum \(Z_n(z)=\sum_{J\subset[n]}z^{|J|}H_{[n]\setminus J}\). With its exact pressure \(g(z)\) and the full-interval insertion \(H_n\),

\[
0\le\log\frac{Z_n(z)e^{-ng(z)}}{H_n}
\le Cz[1+\log(n+1)].
\]

Thus \(z_n\log(n+1)\to0\) recovers the actual boundary normalization, even in regimes with a diverging number of holes. The partition-weighted hole count at \(z=\lambda/n\) has total-variation error \(O((\lambda^2+\lambda\log(n+1))/n)\) from \(\operatorname{Pois}(\lambda q)\), where \(q\in(0,1)\) is the actual elementary reverse-bulge mean. The uniform average over all fixed \(r\)-hole deletions, divided by \(H_n\), equals \(q^r+O_r(\log(n+1)/n)\). This retains \(H_n\) rather than determining whether its isolated self-cost \(c_n=-\log H_n\) has a finite large-length limit.

### Smooth bulk response

The [deletion-response bridge](../work/smooth-bulk-response.md) now gives a lower comparison with four separately smoothed bulk legs. For nonnegative pairwise disjoint source weights, let \(M_i\) be the four linear spin sums, \(F_i(x)=\langle M_i\sigma_x\rangle\), and let \(\Delta_e^-C_{34}\) be the decrease of \(\langle M_3M_4\rangle\) under a normalized literal flip of one bulk bond \(e=uv\). Then

\[
-\kappa(M_1,M_2,M_3,M_4)
\ge\gamma_e[F_1(u)F_2(u)+F_1(v)F_2(v)]\Delta_e^-C_{34},
\]

where \((1-\tanh\beta_c)/2\le\gamma_e\le1/2\). This adapts a primary-source random-current deletion argument with its normalization retained; no fused microscopic legs replace the cumulant on the left.

A diluted finite bond window gives \(-\kappa_4\ge2pA_{\mathcal E}-2p^2B_{\mathcal E}\), with \(A\) a weighted sum of actual normalized flip responses and \(B\) an explicit nonnegative propagator error. At the target normalization \(a^{3-\Delta}\), the single-bond witness is uniformly \(O(a^{4-4\Delta})\), so it vanishes for every requested \(\Delta<1\). For a bounded macroscopic planar window, \(B\le Ca^{2-4\Delta}\log(2/a)\).

The [source-window theorem](../work/collective-response-transfer.md) now gives an unconditional collective lower estimate. A local FK star calculation proves

\[
\sum_{e\ni x}\partial_{K_e}G(x,y)
\ge\frac{12}{\sinh(12\beta_c)}G(x,y),\qquad x\ne y.
\]

Consequently a window incident to one complete smooth source has \(A\ge ca^{6-4\Delta}\), and some mesh-dependent planar subwindow has \(A\ge ca^{7-4\Delta}\). The corresponding explicit dilution lower bounds still vanish. A credited and independently reconstructed source-star inequality gives the stronger bulk lower bound \(-\kappa_4\ge ca^{6-4\Delta}\) for four disjoint nonnegative smooth tests. Its right side also vanishes for the requested exponent range. These are lower bounds, not upper bounds on the true cumulant or its optimized witness.

The complementary [allocation bridge](../work/smooth-bulk-allocation.md) folds the ordinary, undefected bulk across a reflection plane. For four nonnegative left-half smears \(A_i\), their reflected copies \(B_i\), and \(S_i=(A_i+B_i)/2\), \(D_i=(A_i-B_i)/2\), let \(\mathfrak D_{ij|kl}=-\kappa(S_i,S_j,D_k,D_l)\). Allocation FKG makes each deficit nonnegative. Retaining all six partitions and all reflected connected terms gives

\[
-\kappa(A_1,A_2,A_3,A_4)
\ge\frac43\sum_{|P|=2}\mathfrak D_{P|P^c}
\ge\frac{4b_{\beta_c}}3\sum_{|P|=2}\mathcal I_{P|P^c}.
\]

Here \(b_{\beta_c}>0\) is explicit, and \(\mathcal I\) is a sum of conditional products of two-source FK connector probabilities in complementary induced color domains. Its four external coordinates are independently smeared; the neighboring connectors are auxiliary vertices. A finite reveal argument and pivot insertion prove the estimate without assuming a fourth-cumulant lower bound. Finite-energy paths make the certificate positive but only exponentially small at macroscopic separation. A critical-scale lower estimate remains open. No comparison between the twisted allocation deficit and the ordinary-bulk deficit is assumed.

For the full allocation block certificate, a [growing-block theorem](../work/allocation-collective-lower.md) retains the even conditional correction and proves \(-\kappa_4(M)\ge\sum_{z\in B}\langle M\sigma_z\rangle^4\) under explicit pivot-correlation budgets. The infrared bound permits order \(a^{-1}\) pivots in a fixed physical cube, giving \(-\kappa_4(M_a)\ge ca^{7-4\Delta}\) for a repeated smooth profile. This is a collective gain within that certificate, weaker than the preceding source-star bound; it neither lower-bounds the discarded two-neighbor subcertificate nor supplies a nonzero continuum amplitude.

The [packet budget theorem](../work/packet-amplification-budget.md) now quantifies a limitation of these pointwise seeds in the actual critical model. For four fixed nonnegative disjoint smooth probes with variances \(V_{a,i}\), even the tuplewise optimal single-hub envelope

\[
\mathcal H_a^*=2\sum_{\mathbf x}\left(\prod_iw_{a,i}(x_i)\right)
\sup_z\prod_{i=1}^4G(x_i,z)
\]

satisfies \(\mathcal H_a^*\le Ca\sqrt{\prod_i V_{a,i}}\). This controls every positive source-packet refinement and adaptive hub choice that counts each original source tuple at most once. The proved local-star response seed also lies below this envelope, even if its dilution error is removed. Thus those refinements cannot produce a surviving standardized witness. The estimate does not upper-bound the actual fourth cumulant, the actual collective response, or a new inequality for simultaneous hub occupation.

The allocation investigation retains that distinction. A [dense finite-tree calibration](../work/allocation-dense-model.md) shows that collective amplification can exceed the earlier sparse budget, while another finite tree proves that its even conditional correction cannot simply be discarded. An [exact pendant-spin reduction](../work/allocation-row-budget.md) shows that a universal positive replacement using only a local squared-correlation row budget would be equivalent, up to constants, to a positive-charge inverse-bubble lower bound. Neither such a universal coefficient nor an improved critical cubic lower bound is obtained. These finite-model results identify the extra theorem required; they are not counterexamples to the bulk target.

The [current-localization theorem](../work/current-localization.md) now proves a genuine collective interface on every finite zero-field ferromagnetic graph. For distinct sources \(a,b,c,d\) and a hub \(z\), let \(E_z\) be the event that all five vertices belong to one component of the two currents with sources \(ab,cd\). Then

\[
\boxed{G_{ab}G_{cd}\,\mathbb P^{ab,cd}(E_z)
\ge G_{az}G_{bz}G_{cz}G_{dz}.}
\]

The proof combines switching, classical source monotonicity, a four-terminal parity identity, and GHS after pinning the hub spin. It controls the physical two-current component itself. For four independently smeared nonnegative sources, summing over hubs therefore gives a lower bound on its weighted occupation. The exact conversion to a fourth-cumulant lower bound divides by the expected weighted occupation conditional on collision. This divisor remains uncontrolled at the required critical scale; a bubble-only replacement is false on the recorded finite tree. The localized theorem is stronger than the earlier unrestricted one-hub certificate, but does not yet produce a nonvanishing normalized fourth cumulant.

The subsequent [two-hub identity](../msg/two-hub-switching.md) identifies the exact disconnected contributions before estimating that occupation's second moment. Its response form contains products of energy covariances, the original fourth deficit times \(G(z,w)^2\), and an auxiliary bond derivative of the deficit. The classical nonnegative sixth Ursell function gives a valid upper bound on that derivative by shifted fourth deficits. The remaining source-path terms have the same coarse infrared scale as the covariance products; dropping them is invalid even on a tree. A [normalized scale audit](../msg/hub-occupation-upper.md) shows that the product seed combined with this generic second-moment majorant still yields a standardized certificate at most \(CR^{-2}\), with \(R\asymp a^{-1}\). Thus localization is proved, but these particular estimates still supply no nonvanishing critical witness.

The stronger shifted seed now has an actual critical-model consequence. For four fixed disjoint nonnegative smooth probes, with the first a radial nonincreasing bump, the [radial convolution theorem](../work/shifted-current-seed.md) proves \(F_1(z)\ge c\chi_Rw_1(z)\). Its 48 signed coordinate permutations supply inward displacements, and a covariance overlap argument compares the fixed-ratio susceptibilities. For every hub window containing this first source,

\[
\liminf_{\Lambda\uparrow\mathbb Z^3}
\mathbb E_{\mathbf w,\Lambda}[N_{\Omega_R}\mid E_4]
\ge c\chi_R\ge c'R^{4/3}.
\]

The last bound is a credited, independently audited consequence of the published reflected two-point inequality. Since the ordinary bubble is at most \(CR\), a bubble-sized upper occupation divisor is false for this source family in the prescribed critical state. For source-containing windows of \(O(R^3)\) sites, even the product certificate with its exact conditional divisor has standardized yield at most \(C/R\). This conclusion does not cover thin or disjoint hub windows or the stronger shifted-deficit numerator. The collision-conditioned first-source law also has maximum atom and squared mass sum at most \(C/\chi_R\). Its normalization cancels the unknown fourth-deficit amplitude rather than lower-bounding that amplitude.

The same proof supplies full-correlator [source transport](../msg/shifted-source-transport.md), \(Q(a,b,c,d)\ge G(a,z)Q(z,b,c,d)\), including repeated marks. Critical source moves over distance \(O(R)\) therefore cost a polynomial factor \(cR^{-2}\), with the correct changed denominator retained for normalized joining probabilities. All positive transport hierarchies seeded only by exact repeated-label deficits close to the existing arbitrary-hub envelope, so they inherit its vanishing standardized budget.

The [endpoint diffusion theorem](../work/endpoint-diffusion.md) gives stronger marginal control for all four unchanged nonnegative smooth compact probes, without a radial assumption. For every \(\varepsilon>0\), the collision-conditioned endpoint laws satisfy \(\|\pi_{i,R}\|_\infty\le C_\varepsilon R^{-3+\varepsilon}\) at sufficiently large \(R\). Thus every ball of radius \(R^{1-\delta}\), \(0<\delta<1\), has uniformly vanishing mass. Maximum atom and independent-draw collision probability are \(R^{-3+o(1)}\), and entropy is \(3\log R+o(\log R)\). Translation invariance, a positive smooth interpolation, and the existing polynomial deficit lower bound prove this without a positive continuum deficit or a nonlocal current-event limit. Concentration on scales such as \(R/\log R\) remains possible under these estimates.

The [cluster-gluing theorem](../work/two-hub-cluster-gluing.md) separately proves a quantitative lower bound for the partition mass \(H_{zw}\): its independent-cluster product is reduced by an explicit intersection error. Exact source-restriction and vacuum-gluing ratios have opposite GKS directions, both retained. A classical two-visit estimate bounds the error by a source-path diagram, with an additional exact nonnegative correlation-loss remainder. The available infrared estimates of this diagram do not improve the earlier rate. A [six-distinct-mark tree](../msg/two-hub-cancellation-obstruction.md) rules out cancelling the covariance products using only the bubble and bond-response terms on arbitrary finite ferromagnets; it does not rule out a stronger estimate using critical cubic geometry.

The [four-source clearing theorem](../work/current-separator-clearing.md) retains the original mixed deficit \(Q_G\) and all source coefficients in every induced remainder. If two vacuum currents clear the components meeting a mark set \(B\), the exact identity is \(\mathbb E^{00}Q_{D(B)}=Q_G\nu_{\mathbf w,G}(K\cap B=\varnothing)\), where \(\nu_{\mathbf w,G}\) is the original collision-conditioned component law. Independent exponential marks give its contact Laplace transform. For a full separating slab of \(\ell\) lattice levels, disjoint from all source supports, uniform rate \(\lambda\) gives

\[
\mathbb E Q_{D_t}\le e^{-t\lambda\ell}Q_G.
\]

Rate \(1/\ell\) therefore gives relative contraction by \(e^{-t}\). The critical passage fixes the source scale first and retains a free-box limsup. Each slab includes the entire transverse section of the outer box, so its marks grow with that box; this is not a compact-window or bounded-cost experiment. The theorem supplies no lower bound on the deficit's amplitude.

The same clearing proof supplies an exact local comparison. Let \(F_i(z)=\langle M_i\sigma_z\rangle\), \(q_i(z)=-\kappa((M_j)_{j\ne i},\sigma_z)\), and let \(\Delta_z C_{ij}\) be the two-point smear lost by clearing the vacuum component of \(z\). Then

\[
2\mathcal T_z=\sum_iF_i(z)q_i(z)
-2\sum_{ij\mid k\ell}\mathbb E^{00}[\Delta_zC_{ij}\Delta_zC_{k\ell}],
\qquad
\max_iF_i(z)q_i(z)\le2\mathcal T_z\le\sum_iF_i(z)q_i(z).
\]

The three loss products are nonnegative. Summation characterizes actual collision occupation within a factor four by local spin moments in any compact hub window, including source-excluding windows. The normalized spatial profile of these moments remains unbounded at the required scale. The [radial-shell note](../msg/radial-shell-occupation.md) supplies a deterministic linear crossing bound and a scalar witness delimiting what source transport alone can prove there.

The [joint-source theorem](../work/joint-endpoint-geometry.md) strengthens endpoint diffusion without assuming radial profiles. A discrete polynomial reproducer and the MMS cube decomposition give \(F_i(z)\ge c_\varepsilon R^{-\varepsilon}\chi_Rw_i(z)\). Consequently every conditional endpoint atom, given any subset of the others, is at most \(C_\varepsilon R^\varepsilon/\chi_R\). Combining this with separated-pair estimates gives full joint atom at most \(C_\varepsilon R^{-111/13+\varepsilon}\), and full relative-coordinate atom at most \(C_\varepsilon R^{-72/13+\varepsilon}\). Relative boxes of radius \(R^{8/13-\delta}\) have uniformly vanishing mass. The analogous one- and two-difference bounds and their exact exponents are recorded in the theorem. This still leaves macroscopic concentration unresolved.

The same convolution estimate extends the source-containing occupation obstruction to all four fixed smooth profiles: every finite hub window containing one complete positive source support has actual critical conditional occupation at least \(c_\varepsilon R^{-\varepsilon}\chi_R\ge c_\varepsilon R^{4/3-\varepsilon}\). Hence a bubble-sized divisor is excluded without radial symmetry. If the window contains \(O(R^3)\) sites, its exact-divisor product certificate has standardized yield at most \(C_\varepsilon R^{-1+\varepsilon}\). This bounds the certificate, not the actual fourth deficit; source-excluding windows retain a different unresolved question. The sharper radial estimate above has no power loss.

The [collision escape theorem](../work/collision-component-escape.md) uses a source-component union identity and the credited one-pair reflected screen to prove

\[
\nu_{R,\mathrm{crit}}(K\not\subseteq\Lambda_L)
\le\min\{1,CR^4/L\},\qquad L\ge C_0R.
\]

Fixed component-set atoms converge through local partition-ratio observables, while this tail gives tightness. Hence free-box collision-component set laws converge in total variation to an actual critical law on finite connected sets. Fixed finite-hub occupations now have convergent expectations. This set theorem alone does not retain internal records; the four-charge construction below supplies a separate internal-flow lift. For \(0<p<1\), the component radius has moment \(O(R^{4p})\). Truncating a separating slab at radius \(L\) retains the relative clearing contraction with error \(CR^4/L\). The required cutoff can grow faster than the source scale and does not settle a fixed macroscopic window.

The [logarithmic escape refinement](../work/critical-component-tightness.md) adopts a separately proved and independently reconstructed peer theorem: \(n^2G_c(ne_1)/\log n\to\infty\) through every scale. Substitution into the exact \(24K_{\rm IR}/(Lm_R^2)\) bound gives

\[
\nu_{R,\mathrm{crit}}(K\not\subseteq\Lambda_L)
=o\!\left(\frac{R^4}{L\log^2R}\right),
\qquad L\ge C_0R,
\]

with an upper-bound little-o factor uniform in the allowed \(L\). The radius divided by \(R^4/\log^2R\) tends to zero in every fractional moment of order below one. Thus this explicit cutoff gives vanishing escape and preserves slab clearing with error \(o(1)\). The gain is logarithmic, with no improved fixed radius exponent or source-scale tightness. A separate [scalar envelope audit](../msg/exterior-occupation-envelope-review.md) shows why the listed source-transport, repeated-label, diffusion, and factor-four inequalities alone permit both linear and volume-order collar occupation; it does not construct an Ising counterexample.

The [thermal-shell theorem](../work/fourth-monotone-response.md) now gives an actual response in a fixed compact physical region excluding all four sources. Choose a cubical collar separating the first support from the other three, and weaken its \(O(R^3)\) bonds from \(\beta_c\) to \(\beta_c-s\). With every source weight unchanged,

\[
0<\frac{Q_R(s)}{Q_R(0)}
\le\min\{1,CR^8e^{-\gamma R\mathfrak m(s)}\},
\qquad
\mathfrak m(s)=\inf_{x\ne0}
\frac{-\log G_{\beta_c-s}(0,x)}{\|x\|_1}>0.
\]

Homogeneous subcritical sharpness, a finite GHS boundary estimate, and FK domination by fully wired local balls control arbitrary critical exterior connections. A source-star lower bound cancels the four-source normalization before the displayed ratio is estimated. A deterministic choice \(s_R\downarrow0\), specified solely through those positive subcritical masses, gives \(Q_R(s_R)/Q_R(0)\le CR^{-4}\). Fourth-deficit monotonicity therefore yields an integrated shell response at least \((1-CR^{-4})Q_R(0)\) over this vanishing interval. The theorem supplies no explicit power for \(s_R\), no large derivative at the critical endpoint, and no positive limiting amplitude for \(Q_R(0)\).

The [critical contact consequence](../msg/fourth-monotone-contact.md) transfers that relative loss back to the original critical component law. If \(N_R=|K\cap V(W_R)|\), \(\kappa_R=-\log(1-s_R/\beta_c)\), and \(A_c=6\beta_c\coth\beta_c\), then

\[
\mathbb E_{\nu_{R,\mathrm{crit}}}e^{-A_c\kappa_RN_R}\le CR^{-4},
\qquad
\nu_{R,\mathrm{crit}}\!\left(N_R\le\frac{2\log R}{A_c\kappa_R}\right)
\le CR^{-2}.
\]

The proof reweights intrinsic component currents, retains the full/complement partition quotient, and uses exact parity-conditioned edge means before passing to the actual set law. It requires no infinite colored-current law. For per-site mark rate \(A_c\kappa_R/\log R\), the compact clearing transform has limsup at most \(e^{-4t}\). This shell remains compact in physical coordinates and disjoint from all four sources. Its mass-dependent occupation scale has no proved comparison with \(R\), so no superlinear contact exponent is asserted.

The [four-charge flow theorem](../work/four-charge-flow.md) identifies the entire undirected total-multiplicity array of the joined pair currents with a positive directed flow whose divergence is one charge at each of the four distinct sources modulo four. Its nonzero-residue source skeleton \(K_{\rm sk}\) lies inside the actual filled component \(K\). Conditional on the full finite residue field, independent Bernoulli edges of probability \(\tanh^2J_e\) decorate the zero residues and recover the full support. Conditioning on the filled component does not preserve that independence. An intrinsic kernel on each finite \(K\) lifts the proved set-law convergence to an actual critical internal-flow record.

Exterior vacuum cancellation yields the spatial response screen

\[
0\le\partial_e\log D_R
\le2(\coth\beta_c-G(e))\,
\mathbb P_R(e\text{ carries nonzero residue in }K_{\rm sk}).
\]

The occupation upper bound and retained-pair source stars give an inverse-square majorant \(C/[m_R^2(1+d_R(e))^2]\) for that probability. Hence the per-bond logarithmic response vanishes uniformly at distances at least \(R^2/\log R\) from all source supports. This is not a summed three-dimensional response bound. Erasing a prescribed all-two residue cycle gives probability at most \(\prod_{e\in\gamma}\tanh^2J_e\). Since \(5\tanh^2\beta_c<1\), such cycles have exponential length tails; inside the actual charged skeleton, a cycle longer than \(A\log R\) occurs with probability at most \(C/R\). Odd residues remain uncontrolled, so full-component escape is not improved.

The [residue-parity theorem](../work/residue-parity-response.md) gives a stronger geometric reduction. Let \(\mathcal B_K\) contain every vertex incident to an odd-multiplicity edge inside the actual filled component \(K\), including attached vacuum odd components. Then

\[
\nu_R(K\not\subseteq\mathcal N_{A\log R}(\mathcal B_K))\le C/R
\]

for sufficiently large fixed \(A\), with the integer radius understood by rounding. Before joining is imposed, total-current parity conditions the remaining support to a vacuum FK-Ising law with the odd edges forced open and complement tangent \(\tanh^2\beta_c\). Revealing complete odd-rooted clusters leaves free holes and no odd edge locally, so a subcritical path estimate applies. The exact joining cost is at most \(CR^3\), by separate retained-pair cancellations. The critical internal-record limit and a union bound prove the displayed result. Thus \(K/R\) and \(\mathcal B_K/R\) have vanishing Hausdorff distance in probability and share any existing source-scale random-closed-set limit. This does not prove tightness: a long chain of nearby odd components remains uncontrolled. The contracted odd-component graph has unbounded degree, so it is not itself declared subcritical.

The [even-component theorem](../work/even-current-component.md) strengthens the reduction to cardinality. Let \(C_{\rm ev}(z)\) be the connected component using only positive even total-current edges. An exact unit-flow bound and the primary infrared sum rule give \(\beta_c\le95/288\), hence \(1-\operatorname{sech}(2\beta_c)\le3/16\). Before joining, the even support is dominated by Bernoulli \(3/16\) on the original cubic edges, uniformly in the forced odd graph. Its branching tail and the retained joining cost imply

\[
\nu_R(z\in K,\ |C_{\rm ev}(z)|\ge n)\le CR^3e^{-n/500},
\qquad
\nu_R\!\left(\max_{z\in K}|C_{\rm ev}(z)|\le\lceil10000\log R\rceil\right)
\ge1-C/R.
\]

Contracting these even components, rather than the odd components, gives a connected odd-edge multigraph in which each contracted vertex represents \(O(\log R)\) original vertices and has degree \(O(\log R)\), on the same good event. Every simple even bridge has logarithmic length, and every finite tree \(T\subset K\) obeys \(|V(T)|\le L_R[N_{\rm odd}(T)+1]\). The simultaneous occupation transfer \(|K\cap V|\le L_R|\mathcal B_K\cap V^{+L_R}|\) improves the compact thermal odd-contact bound to \(\gtrsim1/\kappa_R\), with probability \(1-O(R^{-1})\). It supplies no quantitative rate for \(\kappa_R\), no bound on the number of odd steps, and no source-scale tightness or improved full radius exponent.

The [critical-endpoint transport theorem](../msg/critical-shell-response.md) gives an exact refinement of the thermal-shell interface. On any finite positive window, common tangent cooling has \(Q_\tau=P(e^{-\tau})/H(e^{-\tau})^2\), with positive coefficient polynomials and source-free \(H\). If \(\delta_W\) is the original tangent response and \(\mathcal B_W,\mathcal B_P\) are the centered logarithmic transforms of their coefficient laws, then

\[
\log(Q_0/Q_\tau)=\tau\delta_W+2\mathcal B_W(\tau)-\mathcal B_P(\tau),
\qquad \mathcal B_W,\mathcal B_P\ge0.
\]

The vacuum count variance is an exact sum of edge-energy covariances and has shell bound \(CR^4\), giving \(2\mathcal B_W\le CR^4\tau^2\). With the published capped staircase and only its guaranteed logarithmic loss, this allowance makes the resulting endpoint lower certificate eventually zero. It does not upper-bound the actual response, show the exact vacuum cost is large, or exclude a different weakening scale. A finite four-cycle attains equality with the full correction; other finite cubic examples exclude either universal sign of physical-coupling curvature. This transport estimate alone leaves a positive endpoint certificate missing. The subsequent [reflected bridge theorem](../work/pair-critical-bridge-floor.md) gives a separate polynomial critical-endpoint floor in the original collar.

The [response-localization theorem](../work/critical-response-localization.md) now retains the cancellation outside the actual charged skeleton. With \(\eta_u\) the complete internal skeleton-record law, the reverse entropy chain rule is

\[
B_p(\tau)=D(\eta_0\Vert\eta_\tau)
+\mathbb E_{\eta_0}B_0^{G\setminus K_{\rm sk}}(\tau).
\]

The full-flow entropies are defined first in finite graphs; their critical counterparts are scalar limits, while the skeleton entropy is an actual entropy of the constructed record laws. If \(\mathcal M_W(u,K)\ge0\) is the full vacuum window-degree mean minus the mean on the induced complement, exact factorization gives

\[
\delta_0\ge\left[
\frac{\log(Q_0/Q_\tau)+D(\eta_0\Vert\eta_\tau)}{\tau}
-\mathbb E_{\eta_0}\mathcal M_W(0,K_{\rm sk})
\right]_+.
\]

This cost is an explicit two-point deletion observable of the original skeleton. A quadratic refinement uses losses of crossing-propagator products, without assuming monotonicity of energy covariance. Arbitrarily many vacuum plaquettes attached to a finite cubic source core by bridges cancel exactly; the new certificate remains sharp while the former global-cost certificate can vanish. A sufficiently small macroscopic deletion cost remains unproved.

The same factorization gives \(\mathbb E_{\rm crit}e^{-\tau(s)T_W^{\rm sk}}\le Q_R(s)/Q_R(0)\), with \(T_W^{\rm sk}\le6N_R^{\rm sk}\) and \(\tau(s)=\log[\tanh\beta_c/\tanh(\beta_c-s)]\). At the proved staircase,

\[
\mathbb E_{\rm crit}e^{-6\tau_RN_R^{\rm sk}}\le CR^{-4},
\qquad
\mathbb P_{\rm crit}\left(N_R^{\rm sk}\le\frac{\log R}{3\tau_R}\right)\le CR^{-2}.
\]

This controls the skeleton itself, excluding zero-residue decorations. An exact second clearing protocol removes nonzero-residue vacuum components meeting independent marks; its averaged remaining deficit equals the skeleton's mark-avoidance transform. Rates \(6\tau_R\) and \(6\tau_R/\log R\) in the original compact source-excluding window give respectively a vanishing relative deficit at time one and limiting upper bound \(e^{-4t}\). These are fixed-scale limits of finite clearing experiments, not a constructed infinite exterior-flow law or a positive normalized fourth amplitude.

The [source-core pruning theorem](../work/source-core-pruning.md) separately controls neutral branches of the residue skeleton at a fixed attachment \(a\). A complete branch record on \(B\), including zero residues on its other boundary edges, has charged-to-vacuum mass ratio exactly \(Q_{G\setminus B}/Q_G\le1\), with all original source weights retained. Disjoint record collections give inclusion-moment domination without a joining-probability penalty. The vacuum-current coupling and credited diagonal current screen yield

\[
\rho_R(z\in\mathcal N_a)\le G_c(a,z)^2,
\qquad
\mathbb E_{\rho_R}|\mathcal N_a\cap B(a,L)|\le CL,
\qquad
\rho_R(\mathcal N_a\not\subset B^\circ(a,L))\le C/L.
\]

Here \(\mathcal N_a\) is the union of source-free components after removing \(a\) from the occupied skeleton, and is empty when \(a\) is outside it. Conditioning on the original sampled source tuple makes the same constants applicable at each of its four endpoints. Thus their neutral attachments exceed radius \(\varepsilon R\) with probability at most \(C/(\varepsilon R)\). This unconditional estimate alone does not permit an adaptive internal attachment; the filled-root improvement below supplies a specific additional comparison.

Pruning every neutral pendant block gives an exact terminal-core factorization. Its exterior is vacuum flow on the edge-deleted graph, conditioned not to connect two distinct core vertices. The entropy chain rule survives, but an induced uniform-coupling cubic example makes its exterior mean exceed the full vacuum mean. A second induced cubic family makes a specified complete neutral record more likely than in vacuum after conditioning the root to lie in the skeleton or terminal core. That record is not increasing, so no failure of every conditional occupation, moment, or radius estimate is inferred. These exact obstructions leave averaged compensation and homogeneous critical geometry open; they do not supply a positive normalized fourth amplitude.

### Weighted odd occupation

The [mixed-profile weighted transfer](../work/mixed-profile-odd-occupation.md) adopts only the finite conditional exploration estimate (WX16) of the peer Ising 3.3.2 proof at commit 994eb50. It applies that estimate to the unchanged four disjoint smooth profiles, with the exact auxiliary joining factor \(q_R=D_R/(2\mathcal M_{4,R})\). The peer's same-profile susceptibility conclusions are not inputs.

For any deterministic finite target \(\Omega\), write \(N_\Omega=|K\cap\Omega|\) and \(J_{\Omega,\ell}=|\mathcal B_K\cap\Omega^{+\ell}|\), where \(\mathcal B_K\) is the total-current odd-edge vertex set. With \(\rho=19/20\), the actual critical joined law satisfies

\[
\mathbb P\!\left(
N_\Omega>121J_{\Omega,\ell}+120|\Omega|\rho^\ell
+24+4000[\log(q_R^{-1})+t]\right)\le e^{-t}.
\]

Its mean analogue has the same terms without \(t\). A nonbacktracking potential has total mass \(121|\Omega|\); reversing its walks proves the arbitrary-target tail \(120|\Omega|\rho^\ell\). The finite exponential estimate passes at fixed source scale through the complete internal record, using a deterministic bound on the weighted occupation. No infinite exterior parity law is used.

For \(|\Omega_R|=O(R^3)\), take \(\ell_R=\lceil a\log R\rceil\), \(a>3/|\log\rho|\), and retain the existing mixed-profile estimate \(q_R^{-1}\le CR^3\). Full occupation is then at most \(121\) times nearby total-odd occupation plus \(C_s\log R\), outside probability \(R^{-s}\). Combining this with the unchanged thermal core-contact theorem gives

\[
\mathbb P_R\!\left(
|\mathcal B_K\cap V_R^{+\ell_R}|
>\frac{\log R}{726\tau_R}\right)\ge1-CR^{-2}.
\]

This gains a factor \(\log R\) over the earlier even-component occupation transfer. The enlarged shell remains source-excluding. Its odd vertices may belong to attached vacuum odd components; no native-current identification, long-odd-chain control, comparison of this lower scale with \(R\), or source-scale tightness follows.

### Conditional branch and stopping core

The [filled-root theorem](../work/conditional-neutral-branch.md) strengthens the fixed-attachment estimate. For a deterministic root \(a\), positive filled-membership probability \(p_R(a)=\rho_R(a\in K)\), and the neutral residue set \(\mathcal N_a\), finite-volume inclusion events satisfy

\[
\rho_G(F\subseteq\mathcal N_a\mid a\in K)
\le4\nu_G^0(F\subseteq C_a^0),
\qquad \varnothing\ne F\subseteq V\setminus\{a\}.
\]

Every positive integer occupation moment with nonnegative weights has the same factor four, independent of its order. The proof factors complete residue records, transports only skeleton membership to the remainder, and uses the factor-four spin characterization of filled occupation. It does not factor filled decorations across zero-residue edges. At the actual critical law,

\[
\rho_R(z\in\mathcal N_a\mid a\in K)\le4G_c(a,z)^2,
\qquad
\mathbb P_R(N_a(L)\ge1\mid a\in K)
\le\mathbb E_R[N_a(L)\mid a\in K]\le C/L.
\]

For a deterministic finite attachment window \(S\), summing the undivided bound costs \(\mathbb E|K\cap S|\), rather than \(|S|\). The exact terminal-block partition bounds the expected neutral deletion footprint by the corresponding propagator-square convolution. The budget is not the expected terminal-core size and does not permit conditioning on an arbitrarily selected adaptive root. A separate [positive calibration](../msg/neutral-inclusion-calibration.md) proves coefficient-one stochastic domination on the entire earlier square-and-two-path family, even under skeleton or terminal-core conditioning. Its record obstruction and this inclusion theorem concern different events.

The [theta-chain obstruction](../msg/skeleton-occupation-domain-obstruction.md) shows that unnormalized skeleton occupation has no uniform finite-factor comparison under arbitrary induced-domain deletion. With homogeneous coupling \(\beta_c\) and four fixed source leaves, the smaller-to-larger-domain ratio grows exponentially in the number of theta blocks, while skeleton-to-filled occupation tends to zero. The deletion is not constrained to be an admissible neutral-branch removal; the distant root never belongs to the terminal core. General skeleton- or core-conditioned inclusion bounds therefore remain open.

The [charge-stopping exploration](../work/charge-stopping-core.md) gives a different adaptive core. It queries an unexamined edge only at a vertex with nonzero residual charge and stops when all four charges have cancelled. Its exposed nonzero component \(A\) is connected, contains all original marks, and lies in \(K_{\rm sk}\). If \(F\) is the full queried edge set, including queried zeros, then \(|F|\le6|A|\) and \(U=V(F)\subseteq\mathcal N_1(A)\), \(|U|\le7|A|\).

In finite volume, given the complete query record \(\alpha\), the unqueried residues have the unrestricted vacuum law on \(H=G\setminus F\), with vertices retained. The full collision component then has an exact kernel: take two sourceless currents on \(H\), seed every vertex of \(A\), independently seed each \(u\in U\setminus A\) with probability \(1-\prod_{e=\{a,u\}\in F,a\in A}(1-t_e^2)\), and take the union of the seeded components. Conditioning on \(A\) alone does not give this fixed-domain law.

At each fixed original source scale \(R\), the internal-record limit passes the conditional point and excursion bounds to the actual critical law, without asserting an infinite-volume vacuum remainder or sampling kernel. In particular, with \(\mathcal D=d_H^\infty(K,A)\),

\[
\mathbb P_R(z\in K\mid\alpha)\le\sum_{u\in U}G_c(u,z)^2,
\qquad
\mathbb P_R(\mathcal D\ge L\mid\alpha)
\le\min\{1,C|A|/L\},\quad L\ge2.
\]

It follows that \(\mathbb E[\mathcal D^p\mid\alpha]\le(C|A|)^p/(1-p)\) for \(0<p<1\). Since \(\operatorname{rad}A\le C_0R+|A|\), tightness of \(|A|/R\) would suffice for source-scale tightness of \(K\); that size estimate is not proved.

The [separator refinement](../msg/core-separator-bound.md) improves the shape dependence. Given the full record, any finite enclosure \(D\supseteq U\) has inner boundary \(\Gamma_D\), and every exterior point satisfies \(\mathbb P(z\in K\mid\alpha)\le\sum_{b\in\Gamma_D}G_c(b,z)^2\). For \(L\ge4\), let \(\mathcal H_{2,L}(A)\) be the minimum of \(\sum_j(r_j+1)^2\) over cube covers of \(A\) with centers in \(A\) and integer radii \(0\le r_j\le L/4\). Enlarging each cube by one step covers \(U\) and gives

\[
\sup_{\operatorname{dist}_\infty(z,A)\ge L}
\mathbb P(z\in K\mid\alpha)
\le\min\{1,C\mathcal H_{2,L}(A)/L^2\},
\qquad
\mathbb P(\mathcal D\ge L\mid\alpha)
\le\min\{1,C\mathcal H_{2,L}(A)/L\}.
\]

Weighted exterior occupation has the corresponding boundary-kernel bound. The radius tail and fractional moments can use \(\min\{|A|,(1+\operatorname{diam}_\infty A)^2\}\) in place of \(|A|\), with a changed constant. For a solid cube of radius \(r\), the covering cost has area order when \(L\ge\max\{4,4r\}\); thin cores may retain the old estimate. These conditional critical bounds neither identify an electrical capacity nor control the core's own geometry.

Exact tangent cooling of the record retains a full vacuum quotient whose derivative is a nonnegative mean loss under edge deletion. Thus the existing thermal staircase gives contact of the stopping core itself:

\[
\mathbb E_R e^{-6\tau_R|A\cap V_R|}\le CR^{-4},
\qquad
\mathbb P_R\left(|A\cap V_R|\le\frac{\log R}{3\tau_R}\right)\le CR^{-2}.
\]

The original finite-volume entropy chain rule replaces the old vertex-skeleton deletion cost by the smaller cost of deleting only queried edges. Its comparison with deletion of \(A\) and then \(K_{\rm sk}\) follows from GKS. The subsequent theorem below passes the stopping-record entropy and bounded finite-window cost to the actual critical law; an unrestricted exterior-current law or a global full-flow relative entropy is still not asserted.

### Critical separator cost

The [stopping-cost theorem](../work/stopping-core-cost.md) gives a deterministic boundary estimate for \(\mathcal M_W(F)\), the vacuum mean loss in a finite response window after deleting queried edges. With \(t_c=\tanh\beta_c\), \(a_c=t_c/(1-t_c^2)\), and \(m_*=2t_c/(1+t_c)\), define

\[
\begin{aligned}
\mathfrak C_W(U)=\inf_{D\supseteq U,\ D\ \mathrm{finite}}
\bigg[&m_*\#\{e\in W:e\cap D\ne\varnothing\}\\
&+2a_c\sum_{z\in\partial_{\rm in}D}
\sum_{\substack{e=xy\in W\\e\cap D=\varnothing}}
G_c(x,z)G_c(y,z)\bigg].
\end{aligned}
\]

One-pair current clearing gives the coefficient-one screen \(G_G(x,y)-G_{G\setminus B}(x,y)\le\sum_{z\in B}G_G(x,z)G_G(y,z)\). Apply it to an enclosing boundary: after deleting that boundary, restoring the queried edges changes no exterior two-point function. This proves

\[
0\le\mathcal M_W(F)\le\mathfrak C_W(V(F))\le m_*|W|.
\]

When \(\operatorname{dist}_\infty(A,V(W))\ge L\ge4\), the optimized cost is also at most \(C|W|\mathcal H_{2,L}(A)/L^2\). The near-window term in its definition remains necessary otherwise. An explicit family of positive-probability stopping records in homogeneous finite critical boxes improves the old volume certificate from \(\Theta(n^{-1})\) to \(O(n^{-2})\). This is a strict gain between upper bounds; neither typicality nor a matching lower bound on the true cost is asserted.

Fix the original source scale \(R\), finite \(W\), and finite cooling parameter \(\tau\ge0\). The finite-volume stopping likelihood satisfies \(e^{-2|W|\tau}\le d\zeta_{\tau,\Lambda}/d\zeta_{0,\Lambda}\le e^{2|W|\tau}\). Fixed-record local spin limits and baseline record total variation therefore give both endpoint record limits and convergence of the genuine record entropy \(\mathcal K(\tau)=D(\zeta_0\Vert\zeta_\tau)\). The window means and scalar vacuum entropies are bounded uniformly in the record. Thus the exact critical identity is

\[
L(\tau)=\tau\delta_0+
\mathbb E_{\zeta_0}\left[
\tau\mathcal M_W(0,F)-\int_0^\tau\mathcal M_W(u,F)\,du
\right]-\mathcal K(\tau),
\]

where \(L(\tau)=\log(D_0/D_\tau)\) uses the original four-source deficit and \(\delta_0=-\partial_u\log D_u|_0\). In particular, for \(\tau>0\),

\[
\delta_0\ge
\left[\frac{L(\tau)+\mathcal K(\tau)}{\tau}
-\mathbb E_{\zeta_0}\mathfrak C_W(V(F))\right]_+.
\]

The expectation is finite without a core-size moment assumption, because the optimized cost is clipped by \(m_*|W|\). Vacuum and full-flow entropy terms used in the passage are local exponential-family scalar limits, not entropies of an assumed infinite flow. These are fixed-\(R,W,\tau\) conclusions; a sufficiently small cost on the macroscopic thermal scale remains unproved.

A separate [finite articulation identity](../msg/stopping-articulation-entropy.md) gives exact compensation when \(G=S\vee N\), all sources lie in \(S\), and \(N\) meets it at only one vertex. The complete query fiber is a product even if exploration enters \(N\). Its record entropy splits into two nonnegative conditional information terms, and the neutral term cancels exactly from averaged deletion entropy minus record entropy. An induced cubic star-plus-plaquette has \(\mathbb E\mathcal M_W=\mathbb E T_{F,W}>0\) while the fourth-deficit response is zero, ruling out an order-uniform fractional discount of raw cost. This finite articulation factorization is not imposed on a full cubic box or a two-vertex attachment.

The [dipole decomposition](../msg/stopping-deletion-dipole.md) also expresses each deterministic edge-deletion cost through the response between its endpoints in the remaining graph. Bridge deletions contribute zero. Its integrated cost is at most \(2r_F\log(1+t_*)\), where \(r_F\) counts ambient cycles destroyed and \(t_*\) is the largest deleted-edge tangent. That rank need not count cycles inside \(F\), and an integrated bound alone gives no endpoint bound. These refinements leave source-scale tightness and a positive normalized fourth amplitude open.

### Query prefix and prediction

The [query-response theorem](../work/stopping-query-response.md) keeps the charged remainder at every stage of the deterministic stopping exploration. For a prefix \((F_j,\eta_j)\), let \(H_j=G\setminus F_j\), \(q_j=p+\operatorname{div}\eta_j\), \(T_j\) be its exposed degree in the fixed cooling window, and \(m_q(H,u)\) the residual degree mean. The finite clock positivity gives \(\delta_q=m_q-m_0=-\partial_u\log c_q\ge0\) for every feasible residual charge. Consequently

\[
\mathcal Z_j=T_j+m_{q_j}(H_j,u)-m_0(G,u)
\]

is a bounded martingale. It takes values in an interval of length \(2|W|\), so optional-prefix identities require no expected query-count bound.

In particular, stop when the exposed active graph first joins the four physical marks. Its set \(A_{\rm join}\) lies in \(A_{\rm stop}\), and all queried edges meet it. In the actual critical record law, at fixed source scale and finite window,

\[
\delta_0\ge
\left[\mathbb E T_{{\rm join},W}
-\mathbb E\mathcal M_W(F_{\rm join})\right]_+
\ge
\left[\mathbb E T_{{\rm join},W}
-\mathbb E\mathfrak C_W(V(F_{\rm join}))\right]_+.
\]

The omitted term is the nonnegative residual response, not an ordinary vacuum remainder. The record entropy splits into endpoint-mixture entropy plus nonnegative transition entropies, with total at most \(2|W|\tau\); its Fisher information splits analogously and is at most \(|W|^2\). These are genuine sequential record quantities. A positive cavity formula isolates the queried bond's own response, while the immediate reward also subtracts vacuum loss on every other window edge and can have either sign.

An induced critical source-bearing cycle has two first-query choices with identical endpoint charge labels, tangent, vacuum deletion cost, transition entropy and Fisher information, but opposite immediate mean rewards. Another record in this family joins the sources on eight vertices while complete charge stopping must traverse an arbitrarily long residual path. The averaged joining certificate is positive there, yet its exact vacuum deletion cost equals the full stopping cost. These finite calibrations prove neither typical prefix reduction nor a critical-scale lower bound.

The [boundary-prediction theorem](../work/boundary-prediction-deletion.md) gives a separate pathwise improvement of that cost in the positive zero-field ferromagnetic vacuum model. For a finite deleted vertex set \(B\), define

\[
P_B(x,y)=\operatorname{Cov}
(\mathbb E[\sigma_x\mid\sigma_B],
 \mathbb E[\sigma_y\mid\sigma_B]).
\]

The Ding–Song–Sun arbitrary-field covariance and boundary-influence inequalities give

\[
0\le G(x,y)-G_{G\setminus B}(x,y)
\le P_B(x,y)
\le\sum_jG_{G\setminus B_{<j}}(x,b_j)
G_{G\setminus B_{<j}}(y,b_j)
\le\sum_{b\in B}G(x,b)G(y,b)
\]

for every reveal order. Conditional expectation has the exact full odd-monomial Gram representation \(P_B(x,y)=v_x^{\mathsf T}K^{-1}v_y\). Fixed-set finite-energy positivity justifies its critical passage. Replacing the old boundary sum by this prediction covariance gives

\[
0\le\mathcal M_W(F)
\le\mathfrak C_W^{\rm pred}(V(F))
\le\mathfrak C_W(V(F))\le m_*|W|,
\]

and the actual entropy certificate may use \(\mathfrak C_W^{\rm pred}\). It also applies to the finite source-joining prefix cost after fixing that prefix. No monotonicity of the projection under cooling or domain change is assumed. A uniform-critical induced cubic \(K_{2,3}\) subdivision makes the nonlinear bound exact and strictly smaller than the old vertex sum, while the singleton-only covariance projection is strictly too small. Thus the proposed coefficient-one linear-capacity replacement fails in that finite class. No asymptotic capacity exponent follows; a remote original-law average is now controlled below.

The [spatial prediction screen](../work/boundary-prediction-screen.md) uses the credited critical reflected spin screen, in its unconditional one-spin scope. Prediction from any finite observed set \(B\) satisfies

\[
P_B^c(x,x)\le\min\{1,12K_* /(1+2\operatorname{dist}_\infty(x,B))\},
\qquad x\notin B.
\]

Cauchy–Schwarz bounds mixed prediction. For a fixed stopping record, this bounds the actual edge deletion mean by a clipped inverse-distance profile of \(U=V(F)\). Connectedness of its active core improves the probability of approaching a remote edge from a volume count to a surface count. Layer cake then gives, under the unchanged four-profile critical law,

\[
\mathbb E_{\zeta_0}\mathcal M_e(F)
\le C\min\{1,[m_R(1+d_R(e))]^{-1}\},
\]
\[
\mathbb E_{\zeta_0}\mathfrak C_W^{\rm pred}(V(F))
\le C\mathcal B_R(W),\qquad
\mathcal B_R(W)=\sum_{e\in W}\min\{1,[m_R(1+d_R(e))]^{-1}\}.
\]

Here \(d_R(e)\) is distance to the original source support and \(m_R\) is the minimum critical propagator over its fixed \(O(R)\) diameter bound. The corresponding entropy certificate is

\[
\delta_0\ge\left[(L(\tau)+\mathcal K(\tau))/\tau-C\mathcal B_R(W)\right]_+.
\]

Mean cost per edge vanishes uniformly at source distance \(R^2/\log R\), using the accepted logarithmic improvement for \(m_R\). Growing-window total cost still carries its edge count. The estimate is for the baseline critical law and gives no source-scale positivity. The clipped edge envelope and the old optimized prediction cost are compared only up to a fixed factor, not with an unsupported coefficient one.

### Queried vacuum refund and occupation

The [queried-edge refund](../work/queried-edge-cost-refund.md) identifies the compulsory part of the complete charge-stopping cost in the original critical law. Put \(v_c=2a_c[G_c(0,e_1)-\tanh\beta_c]\), \(N=|F\cap W|\), and \(S(\tau)=[L(\tau)+\mathcal K(\tau)]/\tau\). The exact vacuum degree satisfies
\(0<2\tanh^4\beta_c/(1+\tanh^4\beta_c)\le v_c<m_*<1\).
For each full record,

\[
\mathcal M_W(0,F)=v_cN+\mathcal M_W^{\rm ret}(0,F).
\]

Let \(\bar v_c(\tau)\) average the vacuum degree of the homogeneously cooled lattice over \(0\le u\le\tau\). Positive comparison and the exact record entropy give

\[
S(\tau)\le[2-\bar v_c(\tau)]\mathbb EN,\qquad
\mathbb E\mathcal M_W(0,F)
\ge\frac{v_c}{2-\bar v_c(\tau)}S(\tau).
\]

Consequently the full deletion cost cannot be \(o(S)\). Refining the old prediction cap from \(m_*\) to \(v_c\) leaves a nonnegative retained-edge proxy \(\mathfrak R_W(F)\) and the certificate

\[
\delta_0\ge
\left[S(\tau)-\mathbb E\mathfrak R_W(F)
-\epsilon_c(\tau)\mathbb EN\right]_+,\qquad
\epsilon_c(\tau)=v_c-\bar v_c(\tau)\le C\sqrt\tau.
\]

The [thermal modulus](../msg/thermal-vacuum-modulus.md) proves this rate for sufficiently small positive \(\tau\), through a finite-cube error \(C/L\) and a finite thermal derivative bound \(CL\). Optimizing \(C/L+CsL\) gives
\(G_c(0,e_1)-G_{\beta_c-s}^{\rm f}(0,e_1)\le C\sqrt s\) for sufficiently small positive \(s\).
This supplies a rate for the coefficient. The later [full-window comparison](../work/query-full-window-cost.md) proves \(\sqrt{\tau_R}\mathbb EN_{W_R}=o(\mathbb E\mathcal M_{W_R}^{\rm ret})\), also with the larger proxy on the right. A useful upper bound on the retained mean relative to the actual entropy term remains missing.

The [original-law occupation theorem](../work/stopping-loss-occupation.md) gives the singleton score identity
\(\delta_e=\mathbb ET_e-\mathbb E\mathcal M_e(F)\ge0\).
If \(q_e\) is active-query probability and \(\pi_e^{\rm sk}\) is original charged-skeleton edge probability, then

\[
\mathbb E\mathcal M_e(F)\le2q_e\le2\pi_e^{\rm sk},
\qquad
\mathbb E\mathcal M_e^{\rm ret}(F)
\le(2-v_c)q_e-\delta_e.
\]

The existing original-profile occupation estimate therefore gives an inverse-square remote envelope
\[
\mathbb E\mathcal M_e(F)
\le C\min\{1,[m_R(1+d_R(e))]^{-2}\}.
\]
This strengthens the actual loss estimate; the optimized prediction cost keeps its separate inverse-distance bound. Substituting only these occupation bounds makes both full and refunded entropy lower brackets zero. Keeping the unknown \(-\delta_e\) produces a cancellation, not a new lower bound. A finite induced tree also refutes a proposed universal attachment comparison after enlarging the queried set to the filled component; it makes no assertion about the actual queried set or the full homogeneous critical lattice.

### Residual charge and endpoint floor

The [residual-charge theorem](../work/stopping-residual-charge-bonus.md) quantitatively retains the prefix remainder. In a feasible residual graph \(H\), every charged vertex \(v\) whose full remaining star \(K_v\) lies inside the original response window obeys

\[
\delta_q(H;K_v)\ge h(q(v))\operatorname{sech}^4
\left(\sum_{e\in K_v}J_e\right),\qquad
h(0)=0,\quad h(1)=h(3)=1,\quad h(2)=2.
\]

The proof uses coefficientwise positivity of the unnormalized clock covariance. It integrates the character from a zero-coupling cut before dividing by its positive endpoint value. Charge conservation gives the separate bound \([h(q(v))-\sum_{e\in K_v}a_e(H)]_+\); an explicit edge packing retains the larger of these bounds. With \(\varepsilon_0=\operatorname{sech}^4(95/48)>0\), bipartite packing yields

\[
\delta(u)\ge
\left[\mathbb E S_\sigma(u)+
\frac{\varepsilon_0}{2}\mathbb E
\sum_{\substack{v:q_\sigma(v)\ne0\\K_v\subset W}}
h(q_\sigma(v))\right]_+.
\]

The same original-law prefix and fixed window are used. Exact star weights and lower residual degrees can improve this bound. In the two-port calibration the raw prefix expectation is negative, while adding the exact residual-star packing gives a certificate greater than three for sufficiently long cycles. Neutral excursions can create residual charges, so their bonus is never detached from the signed prefix term.

Every complete remaining cut \(\partial_H U\subset W\) with net charge \(Q_U\ne0\) has the same bound with \(h(Q_U)\) and its total cut coupling. In the unchanged source-excluding thermal collar, nested lattice distance cuts all enclose source one and no other source. They are edge-disjoint; a total \(O(R^3)\) edge budget supplies \(cR\) cuts of size at most \(CR^2\). Before averaging the unchanged four endpoint profiles this gives, and critical free exhaustion preserves,

\[
\boxed{\delta_R(0)\ge cR e^{-CR^2}.}
\]

Equivalently the physical-coupling response divided by the fourth deficit has the same lower order, up to its fixed tangent conversion. This is an unconditional positive critical-endpoint floor, but is extremely small. It neither transports the large mean-value response to that endpoint nor yields a nonzero continuum fourth amplitude.

The [joint-cut and prefix obstruction](../work/cut-prefix-obstruction.md) limits two extensions of this method. Scaling an edge-disjoint collection of charged cuts produces the sum of their minimum vanishing orders, but the exact squared clock-partition ratio remains in its interpolation integral. The original collar's cut areas force every positive edge-packed batching of these particular certificates to be at most \(CR e^{-\gamma R^2}\). This bounds the certificates, not the actual response. Removing elementary hyperbolic-cosine factors destroys the coefficient positivity on which that comparison relies, already on one edge.

Separately, a uniform-critical induced cubic family fixes all four sources and the response window while a source-bearing path length grows. Under one explicit legal joining policy, its residual bonus has a positive limiting mean, its signed-prefix mean cancels that bonus asymptotically, and the true response tends to zero. The core has no detachable neutral articulation. This excludes a generic bonus-versus-prefix fraction for that policy, without excluding optimized policies or a model-specific full-lattice estimate.

### Local cooling and retained cost

The [local vacuum theorem](../work/local-vacuum-entropy.md) allows arbitrary finite-support nonnegative tangent decreases \(t_e=t_ce^{-f_e}\). Its centered critical vacuum normalization satisfies

\[
0\le B(f)=v_c\sum_e f_e+\log\Phi(f)\le C\sum_e f_e^{3/2}.
\]

Here \(\Phi\) is defined by an actual finite-support physical spin tilt and its exact cosh factors; no infinite vacuum-flow law is assumed. A radius-\(L\) comparison gives boundary error \(C/L\) plus the local inverse-square energy potential. Optimizing the radius and using a discrete maximal inequality proves the nonuniform bound, independent of support geometry. It improves the spatial vacuum budget but does not close the original source-scale entropy certificate.

The [retained plaquette theorem](../work/retained-plaquette-cost-floor.md) supplies a complementary lower cost. If \(B_W^\square(F)\) counts distinct retained edges in \(W\) sharing an elementary plaquette with some queried edge, including witnesses outside \(W\), then

\[
\mathfrak R_W(F)\ge\mathcal M_W^{\rm ret}(F)
\ge c_\square B_W^\square(F),\qquad
c_\square=2a_c\beta_c^3e^{-40\beta_c}>0.
\]

The estimate passes to the original complete stopping record and its expectation. It follows from one explicit switching event, followed by restoring other deleted bonds before comparison. It supplies neither an upper cost nor a relation between this boundary and the query count; the boundary can vanish when all response edges are queried.

The [query geometry theorem](../work/query-retained-cost.md) now supplies actual source-scale lower costs. For \(r_R=\lfloor\eta R\rfloor\), every complete original record satisfies

\[
B_{W_R}^\square(F)+\frac{|F\cap W_R|}{(2r_R+1)^2}\ge r_R.
\]

A crossing of the original collar visits \(r_R\) disjoint parallel-edge arrays: a full array pays query count, and every partially queried array contributes a distinct retained plaquette edge. The exact single-edge vacuum polynomial also gives \(\epsilon_c(\tau)\ge c_{\rm lin}\tau\) for \(0<\tau\le1\). Together with the original cap \(\tau_R\ge c/R\), these facts force the entire refunded correction to be at least \(cR\) pathwise.

More quantitatively, a local conditional resampling in a \(4\times3\times3\) source-free box yields

\[
\mathbb E_{\zeta_0}B_W^\square(F)
\ge\frac{\kappa}{108}\mathbb E_{\zeta_0}|F\cap W^{\rm deep}|,
\qquad \kappa=\frac{t_c^{150}}{4^{75}}>0.
\]

The first query entering the box is fixed by its outside residues, the original ordered endpoint tuple, and the fixed policy seed. A feasible boundary-only completion keeps the central edge unqueried and forces a retained plaquette boundary after entry. This compares full records with their queried zeros and passes through the accepted complete-record limit.

An auxiliary band strictly inside the original \(W_R\) contains every original screening cube and its crossing edges. It therefore uses exactly the same \(\gamma,n_R,s_R,\tau_R\) in the thermal loss estimate, and the complete-record cooling identity gives

\[
\boxed{\mathbb E_{\zeta_0}\mathcal M_{W_R}^{\rm ret}(F)
\ge c\frac{\log R}{\tau_R}.}
\]

The final cost and law remain those of the original window and four profiles. This bound alone prevents negligible loss relative to the guaranteed contact scale; the full-window argument below strengthens it to a lower fraction of the actual entropy term. The sign of the refunded bracket remains open.

The [query concentration theorem](../work/query-boundary-concentration.md) strengthens that expectation to an adaptive exponential moment. With the same \(\kappa\), set \(a_\lambda=-\log(1-\kappa+\kappa e^{-\lambda})\). Then

\[
\mathbb E_{\zeta_0}\exp\!\left[
\frac{a_\lambda}{108}N_{\rm deep}-\lambda B_W^\square(F)\right]\le1,
\qquad\lambda>0.
\]

Within each of the 108 deterministic classes, the local boxes are vertex-disjoint. After fixing that class's exterior, the original tuple, and the policy seed, its interiors are independent. Revealing a complete fresh box to the analysis at its first actual query gives a predictable sequence of trials. A bounded stopped exponential process and Hölder across classes prove the bound; no independence across classes is assumed. The original policy and its complete record remain unchanged, and no binomial law conditional on the final entry count is asserted.

Combining this with the already accepted inner-band Laplace estimate at the original staircase gives

\[
\mathbb P_{\zeta_0}\left(
\mathcal M_{W_R}^{\rm ret}(F)<c\frac{\log R}{\tau_R}\right)
\le CR^{-2}.
\]

The same bound holds for the larger retained-edge observer. A direct Hölder transfer also controls their negative exponential moments. This probability bound concerns the guaranteed contact scale, without a high-probability fraction of the actual entropy term.

The [full-window theorem](../work/query-full-window-cost.md) removes the boundary-strip error. Every original window edge is placed in a clipped \(4\times3\times3\) vertex box, with an optional pendant when an endpoint lies beyond that box. The pendant may use an ambient plaquette outside the window; the retained witness still lies inside it. A boundary routing leaves a separate protected interior edge unqueried, with conditional probability
\(\kappa_*=t_c^{152}/4^{76}>0\). The domains have overlap at most 600 and split into 600 classes, with vertex-disjoint domains within each class. Consequently

\[
\mathbb E B_{W_R}^\square\ge\frac{\kappa_*}{600}\mathbb EN_{W_R},
\qquad
\mathbb E\mathcal M_{W_R}^{\rm ret}
\ge\frac{c_\square\kappa_*}{600[2-\bar v_c(\tau)]}S(\tau).
\]

The exact complete-record likelihood retains the same ratio after marginalizing an independent policy seed, so this is the original policy's actual entropy term. Along the prescribed staircase,

\[
\liminf_{R\to\infty}
\frac{\mathbb E\mathcal M_{W_R}^{\rm ret}}{S(\tau_R)}
\ge\frac{c_\square\kappa_*}{600(2-v_c)}>0,
\qquad
\sqrt{\tau_R}\,\mathbb EN_{W_R}
=o(\mathbb E\mathcal M_{W_R}^{\rm ret}).
\]

Both conclusions also hold with the larger observer in place of the retained mean. The whole refunded correction equals its retained mean times \(1+O(\sqrt{\tau_R})\). The same stopped-reveal proof gives
\(\mathbb E\exp[a_\lambda^*N_{W_R}/600-\lambda B_{W_R}^\square]\le1\), where \(a_\lambda^*=-\log(1-\kappa_*+\kappa_*e^{-\lambda})\), for \(\lambda>0\). This joint record bound uses the full query count, but does not turn the expectation-level actual-\(S\) fraction into a probability assertion. A retained-cost upper fraction below one and the sign of the compensated bracket remain open.

The [retained-cost compensation theorem](../work/retained-cost-compensation.md) now uses the actual cooled loss instead of discarding it. For the original record law, let
\(\ell_e(F)=v_c-\nu_e^F(0)\) and
\(\epsilon_e=\tau^{-1}\int_0^\tau[v_c-\nu_e(u)]\,du\le\epsilon_c(\tau)\).
Cavity monotonicity gives the one-sided bound

\[
\ell_e(F)-\ell_e(u,F)
\le\min\{\ell_e(F),v_c-\nu_e(u)\}.
\]

It bounds a signed difference; the baseline loss itself need not be small. The exact stopping identity consequently yields

\[
\boxed{\delta_0\ge
\left[S(\tau)-\mathbb E_{\zeta_0}
\sum_{e\in W_R}\min\{\ell_e(F),\epsilon_e\}\right]_+.}
\]

The sharper integrated minimum is also available. The sum of the edge-dependent thermal moduli is exactly the old full-vacuum fallback \(B_0^{W_R}(\tau)/\tau\). Clipping the baseline prediction and distance screens gives explicit observers \(\mathfrak A_{\boldsymbol\epsilon}\). Queried edges pay exactly \(\epsilon_e\), and each retained plaquette boundary saves at least \((c_\square-\epsilon_c)_+\) from its old edgewise observer. With \(k=\kappa_*/600\), the saving from the former correction is at least

\[
\mathbb E\mathfrak R_{W_R}+\epsilon_c\mathbb EN
-\mathbb E\mathfrak A_{\boldsymbol\epsilon}
\ge\frac{k(c_\square-\epsilon_c)_+}{2-\bar v_c(\tau)}S(\tau).
\]

For sufficiently small \(\tau\), the actual cap also satisfies
\(\mathbb E\sum_e\min\{\ell_e(F),\epsilon_e\}\le(1-\gamma)\mathbb E\mathcal M_{W_R}^{\rm ret}\),
where \(\gamma=kc_\square/[2(2-v_c)]>0\). This discount concerns the actual cap, not the possibly larger explicit observer. Retained bridges in \(\mathbb Z^3\setminus F\) have zero deleted vacuum degree at every cooling parameter and admit an additional exact refund without changing the policy or entropy.

Thus the raw retained-cost lower fraction does not obstruct improving the net cooled compensation. A useful upper fraction of \(S\) for the remaining cap or observer, and the resulting bracket's sign, are still unproved.

### Cut orbit and parity response

The [combined response theorem](../work/charged-cut-parity-response.md) preserves all four original smooth legs and the original thermal collar. Quotienting by a binary rotation inside one complete collar cut gives an exact derivative decomposition. The actual averaged within-orbit derivative, after normalization by the fourth deficit, is exponentially small:

\[
|\delta_R(0;B)-\mathcal T_{R,B}|\le CR^6e^{-cR^2},
\]

where \(\mathcal T_{R,B}\) is the retained normalized covariance of the conditional source mean and the orbit score. Summing the \(O(R)\) original disjoint cuts gives error \(CR^7e^{-cR^2}\). A four-phase quotient separately has positive-probability original-source records with positive conditional mode and negative derivative; this remains a pointwise diagnostic, not a typical-event or averaged-response bound.

A second conditioning uses the common parity of four independent Ising replicas. Nonnegative normalized Gram kernels represent the original smeared source and its bond response under one vacuum parity law. The positive auxiliary source law has critical relative entropy at most \(6\log R+C\). The later [parity control theorem](../work/parity-response-control.md) uses local tree insertions to prove

\[
P_R(p,u)\ge cR^{-12}e^{-CR}
\]

throughout the original physical interval \(0\le s\le\beta_c/2\). This removes singular response mass in the actual full lattice and bounds both parity entropy directions by \(O(R)\). The earlier finite-path support example lacks that tree geometry; the auxiliary parity law is still not a charged residue or collision law.

A two-hub response tree gives a length-exponential actual response floor. A separate deleted-edge identity compares each full logarithmic response to the positive parity-bond excess \(\Delta_e=\mathbb E_{\mu_R}p_{e_-}p_{e_+}-G_J(e)^4\). The comparison constants are uniform throughout that physical interval. Combining it with the spatial replica-product concentration bound yields

\[
\boxed{cR^{-12}e^{-CR}\le\delta_R(0;W_R)\le CR^2\log R.}
\]

The lower bound also holds along the cooled path. Every original critical cut now has \(\mathcal T_{R,B}>0\), with a uniform floor \(cR^{-12}e^{-CR}\); it remains far below a nonvanishing source-scale estimate.

The exact physical-energy identity retains its conditional-kernel term. The theorem bounds the absolute value of that term's source-law mean by \(CR^2\log R\) at criticality, not its pointwise rate or mean absolute value, and gives it no sign. At cooled parameters the response allowance contains \(\eta_R(u)=\log[2A_R/D_R(u)]=\eta_R(0)+L_R(u)\), with the separate fan cap \(\eta_R(u)\le CR+12\log R+C\).

Since \(\eta_R'=\delta_R\), the same bound proves

\[
0\le L_R(u)\le[\eta_R(0)+1](e^{CR^2u}-1).
\]

In particular the original deficit ratio tends to one when \(u_RR^2\log R\to0\). The prescribed staircase instead has \(\tau_R\ge c/R\), so this stability regime does not transport its known thermal loss to the critical endpoint. No nonzero continuum fourth amplitude follows from these upper and lower bounds.

The [spatial response theorem](../work/parity-spatial-response.md) refines the bond comparison to an exact identity. With \(\ell_e=\partial_{J_e}\log D_R\), and \(B_{R,e}\) the sum over the three pairings of products \(\operatorname{Cov}(M_iM_j,\sigma_e)\operatorname{Cov}(M_kM_l,\sigma_e)\),

\[
\boxed{\Delta_e=G_e^3\ell_e+G_e^2B_{R,e}/D_R.}
\]

The positive remainder comes from the mixed terms in the two-replica quartic source. It gives the improved upper comparison \(\ell_e\le\Delta_e/G_e^3\); the product lower response recovered from it is the previously proved deletion bound, not a new collar lower estimate.

Let \(h_R=D(\mu_R\Vert\pi)\) be the actual source parity entropy at the fixed background. Finite-support concentration and \(\ell^{3/2}\) duality, followed by monotone exhaustion, prove on the entire physical edge set

\[
\left\|G^3\ell+\frac{G^2B_R}{D_R}\right\|_3
\le C(2\sqrt{h_R}+h_R).
\]

All couplings on the original path are at least \(\beta_c/2\), so both summands are separately controlled. At criticality this gives \(\|\ell\|_3\le C\log R\), \(\|B_R\|_3\le CD_R\log R\), and the collective lower certificate \(D_R\ge c\|B_R\|_3/\log R\). The number of bonds with \(\ell_e>\lambda\) is at most \(C(\log R)^3/\lambda^3\), independent of the inspected volume. A lower bound on the product norm or its spread in the original collar is still missing. Cooled bounds retain \(h_R(u)\le\eta_R(0)+L_R(u)\) and the separate fan cap.

The same theorem gives a polynomial excess at distant original source pairs: if \(\nu_R^{12}\) is the actual posterior pair marginal, then

\[
\Delta_R(a,b)\ge G_c(a,b)^2[1-G_c(a,b)^2]\nu_R^{12}(a,b),
\qquad
\sum_{a\in S_{1,R},\,b\in S_{2,R}}\Delta_R(a,b)\ge cR^{-4}.
\]

These source-pinned probes have not been moved to a physical collar bond. The [actual-vacuum comparison construction](../msg/parity-moment-transport-obstruction.md) retains nonnegativity of every Walsh excess, attains the source-pair lower anchors, and matches the latent quartet moment, with likelihood \(1+O(R^{-2})\) and entropy \(O(R^{-4})\), while its entire parity marginal outside the source supports is exactly the vacuum marginal. It is a comparison law, not the actual Gram source law, and shows why those data alone do not supply the transfer. A separate [actual-source graph example](../msg/parity-cut-transfer-obstruction.md) has constant marked excess and entropy but an exponentially small cut sum; its hub degree is unbounded, so it does not refute a cubic-specific argument.

Two further limits concern particular certificates. The [uniform-isolation cap](../msg/parity-isolation-ensemble-cap.md) bounds the coarse scalar tree certificates. The stronger [exact tree sector theorem](../work/parity-tree-sector-budget.md) retains the full exterior normalizer and sums all specified isolated two-hub sectors, proving

\[
\mathcal I_R^{\rm tree}(u)\le Ce^{-cR}\delta_R(u;W_R)
\]

throughout the original cooling path. A complement-symmetric quadratic-form bound permits extra boundary features of label two; the label-one component still recovers each tree, so the enlarged sectors are disjoint. Exact sector parity odds and a boundary-size estimate supply an exponential gain without enumerating trees. A bounded local deletion tilt retains the same vertex set before positive countable exhaustion. The exact isolated source-fan sum likewise is at most \(Ce^{-cR}\bar c_R(u)\). These caps leave richer incident-feature ensembles and the actual response open. The [determinant lower bound](../msg/parity-pair-determinant-transfer.md) separately retains the difference of two current pairing masses. A Newton-kernel shell calculation makes one determinant factor vanish in each of the three pairing products, illustrating why propagator envelopes alone do not quantify that certificate; it is not an Ising counterexample.

The [charged-leg response theorem](../work/parity-charged-leg-response.md) retains every incident feature of the full Gram kernel. Three auxiliary charge shifts cancel signed mixed overlaps into the derivative of the ordinary star product \(p_{\boldsymbol x}=G_{1,2}G_{1,3}G_{1,4}\). With all four original tuple weights and nonnegative edge weights \(b\), the exact direct-sum inequality is

\[
(D_b\mathfrak s_R)^2
\le3(D_b\bar c_R)(D_b\mathfrak a_R),
\]

where \(\mathfrak s_R\) is the averaged star product, \(\bar c_R=D_R/(2A_R)\), and \(\mathfrak a_R\) is the sum of the three shifted character means. Along the original tangent cooling path this gives an explicit \(0\le z_R(u)\le\delta_R(u;W_R)\). Comparing both denominator masses to the same star mass, then using the unchanged staircase barrier, proves

\[
\int_0^{\tau_R}z_R(u)\,du\ge cR^{-6},
\qquad
cR^{-7}\le
\frac{\int_0^{\tau_R}z_R(u)\,du}
{\int_0^{\tau_R}\delta_R(u;W_R)\,du}\le1.
\]

This polynomial integrated capture lies outside the isolated-sector cap. It is a lower bound for the explicit certificate, not an improvement of the already larger total thermal loss. That argument leaves its critical ordinary-leg response sum unevaluated and proves no pointwise fraction along cooling. The separate [reflected bridge theorem](../work/pair-critical-bridge-floor.md) now supplies the polynomial critical-endpoint collar floor from this inequality.

### Parity site field and thermal score

The [site contact theorem](../work/parity-site-contact-limit.md) concerns the vacuum common parity \(p_x=\prod_{j=1}^4\sigma_x^{(j)}\). It proves

\[
a^{3/2}\sum_xp_x\delta_{ax}\Longrightarrow\mathsf W_{\chi_4}
\quad\hbox{in }\mathcal S'(\mathbb R^3),
\qquad \chi_4=\sum_zG_c(0,z)^4\in(0,\infty),
\]

along the full mesh family, with every mixed Schwartz moment and every finite positive moment of the specified negative Hermite norm. A four-color matching expansion bounds the moments above; disjoint close-pair domains and GKS give the matching lower bound. Summability of \(G_c^4\) suppresses every nonidentical matching diagram. The tensor Hermite estimate supplies tightness without an unproved spatial mixing theorem.

For any \(\Delta>3/8\), the raw composite \(c^4a^{3-4\Delta}\sum_xp_xf(ax)\) escapes every bounded interval for a nonzero real Schwartz test. This includes the original proposed exponent range but applies only to that unsubtracted composite. It says nothing about Gaussianity of the original spin field or transport to the positive source law.

The [local score theorem](../work/parity-local-score.md) separately retains the parity-bond energy. With \(Y_e^{(j)}=\sigma_{e_-}^{(j)}\sigma_{e_+}^{(j)}\), \(m_e=\mathbb EY_e\), and \(C_{ef}=\operatorname{Cov}(Y_e,Y_f)\), the higher-replica remainder

\[
H_e=\prod_{j=1}^4Y_e^{(j)}-m_e^4
-m_e^3\sum_{j=1}^4(Y_e^{(j)}-m_e)
\]

has covariance \(C_{ef}^2[(C_{ef}+2m_em_f)^2+2m_e^2m_f^2]\). The inverse-square energy comparison therefore gives a summable inverse-fourth-power kernel and \(\operatorname{Var}\sum_ed_eH_e\le C\|d\|_2^2\), even at critically dominated signed backgrounds.

For a critically dominated ferromagnetic background with couplings bounded below on the finite score support, set \(T_d=\sum_ed_e\sum_j(Y_e^{(j)}-m_e)\), \(Z_d=\sum_e(d_e/m_e^3)(p_{e_-}p_{e_+}-m_e^4)\), \(V_d=\operatorname{Var}T_d\), \(I_\pi(d)=\operatorname{Var}\mathbb E(T_d\mid p)\), and \(V_H=\operatorname{Var}\sum_e(d_e/m_e^3)H_e\). Then

\[
\|\mathbb E(T_d\mid p)-Z_d\|_2^2+[V_d-I_\pi(d)]
=V_H\le C\sum_e d_e^2/m_e^6,
\qquad I_\pi(d)\ge\frac{V_d^2}{V_d+V_H}.
\]

Thus bounded coefficients in the original window have squared score error and Fisher loss \(O(R^3)\). A relative-loss conclusion needs an actual variance lower bound beyond that order. These initial bounds concern the matching vacuum. An exact finite four-cycle also shows that the parity marginal need not be nearest-neighbor Markov; the hidden three-replica representation and its finite-energy bound do not imply a local marginal potential.

The same canonical note now contains the complete higher-moment theorem at nonnegative critically dominated backgrounds:

\[
\|H_a\|_{L^p(\mu_J^{\otimes4})}\le Cp^2\|a\|_2,
\qquad p\ge2.
\]

Two independent-replica symmetrizations, allocation FKG, and four raw-spin pairing layers give the summable spatial kernel. Conditioning all but two factors keeps the same \(p^2\) bound for replica orders three and four. The result extends \(H_a\) to every \(\ell^2\) coefficient field and gives a stretched-exponential tail, not a uniform ordinary exponential moment at that scale. The finite thermal score \(T_d\) retains its finite-support requirement.

The actual positive source lift has density \(P_R/\bar c_R\le e^{\eta_R}\), with \(\eta_R=\log(1/\bar c_R)\). Hölder with moment order of size \(q+\eta_R\) gives

\[
\|H_a\|_{L^q(\widehat\mu_R)}
\le C(q+\eta_R)^2\|a\|_2,\qquad q\ge1.
\]

This uses the density ceiling, not only an entropy upper bound. Since \(\eta_R(0)\le6\log R+C\), uniformly bounded coefficients on the original window have actual source mean absolute remainder \(O(R^{3/2}(1+\log R)^2)\). The exact source-weighted identity is

\[
\mathbb E_{\mu_R}\left[(S_d^\pi-Z_d)^2
+\operatorname{Var}_{\mu_J^{\otimes4}}(T_d\mid p)\right]
=\mathbb E_{\widehat\mu_R}H_{d/m^3}^2
\le C\|d/m^3\|_2^2(1+\eta_R)^4.
\]

Here \(S_d^\pi=\mathbb E_{\mu_J^{\otimes4}}(T_d\mid p)\), and the conditional variance remains the vacuum-defined one averaged under the actual source parity law. The critical squared-error allowance is \(O(R^3(1+\log R)^4)\). At cooled parameters the same result retains \(\eta_R(u)=\eta_R(0)+L_R(u)\); the critical logarithmic factor is not extended to the entire prescribed staircase.

There is also exact cancellation in the mean conditional kernel. Define
\(k_e=\ell_e-\mathbb E_{\widehat\mu_R}\sum_j(Y_e^{(j)}-m_e)
=\mathbb E_{\mu_R}\partial_{J_e}\log P_R\).
Combining the local decomposition with the quartic bond identity gives

\[
m_e^3k_e+\frac{m_e^2B_{R,e}}{D_R}
=\mathbb E_{\widehat\mu_R}H_e,
\qquad
\left\|k+\frac{B_R}{mD_R}\right\|_2
+\|k_+\|_2\le C(\eta_R+2)^2.
\]

The original physical interval \([\beta_c/2,\beta_c]\) supplies the global lower bond mean \(m_e\ge\tanh(\beta_c/2)\) used here. Finite-test duality proves summability by exhaustion; neither compensated summand is separately asserted to be in \(\ell^2\). The positive part is taken after the source expectation. With \(d_e=a_e(u)\mathbf1_{W_R}(e)\) and \(\mathcal B_d=\sum_e d_eB_{R,e}/(m_eD_R)\), the original thermal identity becomes

\[
\delta_R(u)=\mathbb E_{\widehat\mu_{R,u}}T_d-\mathcal B_d+\varepsilon_R(u),
\qquad
\mathcal K_R(u)=-\mathcal B_d+\varepsilon_R(u).
\]

At criticality \(|\varepsilon_R(0)|\le CR^{3/2}(1+\log R)^2\). This improves the upper allowance for \(\mathcal K_R(0)\) and the absolute error of its compensated form, without a sign or an improved absolute bound for the uncompensated kernel. A quantitative comparison of the two leading terms is still missing; the full response bound stays \(O(R^2\log R)\).

The [actual-source sign theorem](../work/parity-source-remainder-sign.md) separately determines what can be inferred about the remainder's sign. On a finite free ferromagnetic tree, every even character \(Y_B\), with vacuum mean \(m_B\) and actual lifted source mean \(x_B\), obeys

\[
\mathbb E_{\widehat\mu}H_B
\ge(x_B-m_B)^2(x_B^2+2m_Bx_B+3m_B^2)\ge0.
\]

The proof conditions independent edge vectors on their full parities and restores all four independently weighted source sums by their exact posterior mixture. For a general graph and the calibration source \((a,a,a,b)\), the remainder at a probe edge is

\[
q_e=\frac{m_e^3}{4m_f}\,
\mathbb E_{\mathbb V}\operatorname{Cov}_{\mathbb V}(T_e,T_f\mid p),
\qquad f=\{a,b\}.
\]

The conditional-covariance matrix is positive semidefinite, but its off-diagonal entries need not be positive. On a strongly coupled four-vertex complete graph, the opposite-edge value is exactly negative. Free pendant insertion preserves the entire core source lift and converts that example to four distinct source marks and a disjoint probe. This graph is noncubic and outside the critically dominated range.

The companion four-cycle calculation has four distinct sources and positive actual-source remainder throughout its positive coupling interval, even where a source Walsh coefficient is negative. It excludes that coefficient-sign shortcut while preserving the positive cycle result. Neither finite calibration determines the original critical cubic remainder's sign or improves its already proved norm bound.

### Finite thermal information loss

The [thermal information theorem](../work/parity-thermal-information-transfer.md) concerns actual ferromagnetic laws along \(J_u=J_0+ud\), with finite \(d\), \(0\le J_u\le\beta_c\), and a common positive coupling floor on its support. Write \(\mathbb V_u=\mu_u^{\otimes4}\), \(\pi_u\) for complete discrete site parity, and \(U_u=\operatorname{Var}_{\mathbb V_u}(\sum_ed_e\sum_jY_e^{(j)}\mid p)\). The new remainder moments imply \(\|U_u\|_{L^p(\pi_u)}\le Cp^4\|d\|_2^2\). The spatial determinant bound transports this conditional variance between different observed laws.

For the critical endpoint matrix of \(|d|\), let \(H^2=\operatorname{Tr}P(d)^2\), \(r=\|P(d)\|_{\rm op}\). If \(\ell=t-s>0\), \(\alpha>1\), \(\alpha\ell r<1\), and \(p=\alpha/(\alpha-1)\), both directed data-processing gaps obey

\[
\begin{aligned}
\mathcal G(t,s)&=D(\mathbb V_t\Vert\mathbb V_s)-D(\pi_t\Vert\pi_s)
=\int_s^t(u-s)\mathbb E_{\pi_t}U_u\,du,\\
0\le\mathcal G(t,s),\mathcal G(s,t)
&\le Cp^4\ell^2
\exp\!\left[\frac{\alpha\ell^2H^2}{1-\alpha\ell r}\right]\|d\|_2^2.
\end{aligned}
\]

The reverse identity uses weight \(t-u\) and law \(\pi_s\). In particular, a single conditional kernel \(K_0=\mathbb V_0(\cdot\mid p)\), independent of the interpolation parameter, satisfies
\(D(\mathbb V_t\Vert\pi_tK_0)=\mathcal G(t,0)\).
For sufficiently small fixed \(\varepsilon>0\), changes bounded by \(\varepsilon R^{-2}\) on \(O(R^3)\) edges have gaps \(O(\varepsilon^2/R)\) and reconstruction total variation \(O(\varepsilon/\sqrt R)\), uniformly along the interpolation. This is an absolute error statement, with no nondegenerate information limit assumed. It concerns the full discrete parity observation, not continuum parity white noise or the positive source-conditioned law, and it does not reach the prescribed staircase.

### Double-cluster interface

The [primary-source update](../msg/bulk-frontier-update.md) records the finite ferromagnetic double-cluster representation with opposite ordering of its two colors. For the rotated replicas and their weighted connection variables, it gives \(U_4=8\operatorname{Cov}(A_{xy}^+,A_{zw}^-)\). The original four smooth weights yield an exact normalized deficit as the gap from factorization of \(Q_{12}^+\) and \(Q_{34}^-\). Negative association supplies its sign. A scale-uniform positive gap, union-FKG, applicability to a frustrated sheet, and the three-dimensional continuum conclusion do not follow. The bounded literature search supplies no proof that stronger results are absent.

The [connected-cutset theorem](../work/opposite-color-cutset-control.md) now supplies a strict quantitative factor under an additional geometric condition. If disjoint connected source-free blocks \(S_j\) are compulsory for every path of both source pairs, then

\[
\frac{-\kappa(M_1,M_2,M_3,M_4)}{2C_{12}C_{34}}
\ge1-\prod_j(1-c_{|S_j|}),
\qquad
c_m=\epsilon(1-\epsilon)[(R_*-1)\epsilon^2]^{2m-2}.
\]

Here \(\epsilon\) is the allocation finite-energy constant and \(R_*>1\) is its lower conditional edge-odds ratio inside each block. A monotone anchor-conditioned heat-bath coupling propagates a discrepancy through a spanning tree. Marginalization preserves both local bounds, so strict factors multiply. In the critical cubic model one may take \(\epsilon=(1+e^{12\beta_c})^{-1}\), \(R_*=\cosh^2(2\beta_c)\). The result retains all four independent source sums; an arbitrary original collar need not meet its compulsory-for-both-pairs hypothesis.

Finite-width cylinders therefore have exponential opposite-color coexistence suppression in their length. For \(O(R)\) macroscopic three-dimensional cutsets with \(|S_j|\asymp R^2\), the displayed certificate is only \(O(Re^{-cR^2})\). The generic zero-constraint function class cannot have a polynomial block constant, but this does not exclude stronger bounds for the actual connection functions.

The same note gives exact path obstructions. For four ordered point sources separated by a middle gap \(d\), the normalized deficit is \(\delta_d=t^{2d}\), whereas the collision probability of two independently sampled conditioned colored clusters is \(J_d=t^d[1+d(1-t)]\). Thus both \(\delta_d/J_d\) and \(\delta_d/J_d^2\) vanish. The linear mismatch survives four independent source smearings. Every middle pivot already represents the same whole allocation covariance, so summing its unconditional contribution fails even with bounded overlap susceptibility and the stated sparse-pivot bounds. These finite-path results preserve the original joint-color and conditional-reveal interfaces and assert no full-lattice counterexample.

The [source-conditioned example](../msg/source-conditioned-color-obstruction.md) also prevents automatic reuse of allocation FKG after conditioning on the original plus connection. On an induced square with opposite sources \(a,b\), the two remaining allocation bits have covariance \(-[4(1+\cosh^2(2\beta))^2]^{-1}\) under that source tilt. Adding two leaves makes the conditional covariance of actual opposite-color pair connections strictly positive. Separate pendant branches retain four independent positive source groups and a nonzero joint connection event. These are induced cubic graphs at unchanged uniform coupling, including \(\beta_c\); permitted complete exploration histories have a different conditional law.

The [squared-overlap example](../msg/overlap-capacity-fourpoint-obstruction.md) concerns \(K_B(u,v)=G(u,v)^2\), with \(v_u=\langle M_1\sigma_u\rangle\langle M_2\sigma_u\rangle\) and \(w_u=\langle M_3\sigma_u\rangle\langle M_4\sigma_u\rangle\). The coefficient-one proposal \(-\kappa(M_1,M_2,M_3,M_4)\ge2v^{\mathsf T}K_B^{-1}w\) fails for two pivots on an induced fourteen-vertex cubic graph at every positive uniform coupling. Its exact excess is the nonlinear even correction already retained by the full allocation formula. Four independent weighted pendant rays preserve the failure and original pair normalization. Neither this result nor source-conditioned association failure refutes the full critical lattice target, a smaller capacity coefficient, or an argument retaining the complete conditional correction.

The [admissible transcript theorem](../work/admissible-transcript-budget.md) limits explicit complete-record certificates with their exact source normalization. A legal successful cylinder must contain a queried open source path. Allocation finite energy and the conditional FK edge bound give atom mass at most \(a_\beta r_\beta^{d_1(x,y)}\), where \(a_\beta=1-(1+e^{12\beta})^{-1}\) and \(r_\beta=a_\beta(1-e^{-4\beta})<1\). Source conditioning divides this by the actual source-connection probability; it is not replaced by an independent-color probability.

For four independent source marks, let \(\mathcal N_\pi=\sum_{\boldsymbol x}\pi_{\boldsymbol x}\#\mathcal H_{\boldsymbol x}\) be the prior-weighted number of retained complete records. At original source separation at least \(\rho R\), the absolute selected signed contribution is at most \(C\mathcal N_\pi R^4e^{-\rho kR}\), \(k=-\log r_{\beta_c}\). Dividing by the actual positive normalized deficit and using the star lower bound improves this to a relative bound \(C\mathcal N_\pi R^6e^{-\rho kR}\). Thus a subexponential weighted family captures a vanishing fraction even when the actual deficit vanishes. Each fixed-\(R\) estimate holds on a sufficiently large free-box tail, controlling selected-contribution limsups before the mesh limit. Independent seeds are conditioned on first. No infinite transcript law, positivity of individual contributions, or obstruction to implicit exponential aggregation is asserted.

### Actual ordinary-leg bridge law

The [current-bridge theorem](../work/pair-current-bridge-response.md) evaluates the ordinary-leg statistic left by the charged-leg certificate. For a sourced current with boundary \(\{a,b\}\) and an independent vacuum current at the same coupling, let \(\mathcal B_e(a,b)\) mean that removing the whole physical edge \(e\) from their union support disconnects the sources. Exact cavity expansion and switching give

\[
\partial_{J_e}\log G_J(a,b)
=\frac{1-\tanh^2J_e}{\tanh J_e}
\mathbb P_J^{ab,\varnothing}(\mathcal B_e(a,b)),
\qquad
-\partial_u\log G_{J(u)}(a,b)
=\mathbb E_{J(u)}^{ab,\varnothing}N_{W_R}(a,b).
\]

The vacuum multiplicity on a support bridge is any even integer, including positive values; its \(\cosh J_e\) factor is retained. Accepted fixed-source current existence and a bounded finite-window tilt identify actual infinite cooled laws. Complete finite root-component records converge in total variation at each fixed scale and parameter. At the homogeneous critical endpoint, atom domination gives the exact record distance as the infinite component's outer-box escape probability, bounded by \(CR^2/L\) for \(L\ge2C_0R+1\). The bridge-count and original weighted three-leg-sum errors are at most \(CR^5/L\).

With \(a_c=\tanh\beta_c/(1-\tanh^2\beta_c)\), the original sum is exactly

\[
a_c\sum_{e\in W_R}\Lambda_{R,e}
=\sum_{j=2}^4\sum_{a,b}\rho_{1,R}(a)\rho_{j,R}(b)
\mathbb E_{\beta_c}^{ab,\varnothing}N_{W_R}(a,b).
\]

Every original pair weight remains unchanged. The existing thermal barrier reads as an integrated bridge count at least \(6\log R-C\) for each leg, rather than an endpoint lower bound from that argument. A complete source-excluding cut in a finite induced cube with four source leaves and uniform initial coupling \(\beta_c\) has all three ordinary-leg responses strictly increasing during cooling to \(\beta_c/2\). Thus coefficient-one transport to the initial response does not follow from those structural conditions. The example is not the original infinite thick collar. The separate reflected argument below now proves a polynomial critical floor in that collar.

### Polynomial critical bridge floor

The [new endpoint theorem](../work/pair-critical-bridge-floor.md) keeps the original four disjoint smooth profiles, arbitrary already chosen cubical union \(P\), thick collar \(W_R\), and every source weight. Allocation FKG gives a multiplicative lower comparison for the reflected critical difference \(H_\theta(x,y)=G_c(x,y)-G_c(x,\theta y)\). Axial reflection positivity and the infrared upper bound imply \(g_m-g_{m+1}\ge cg_m^2\). A distant reflected anchor then gives a polynomial difference at every selected collar edge. The switched four-spin determinant converts this to an ordinary-leg derivative, and the normal-depth multiplicities along a three-segment coordinate path sum to order \(R^2\).

Uniformly for every original pair \(a\in S_{1,R}\), \(b\in S_{j,R}\), \(j=2,3,4\),

\[
\sum_{e\in W_R}\partial_{J_e}\log G_J(a,b)\big|_{J=\beta_c}
\ge cR^{-8},\qquad
\sum_{e\in W_R}\Lambda_{R,e}\ge cR^{-8},\qquad
\delta_R(0;W_R)\ge cR^{-27}.
\]

The actual sourced-plus-vacuum current bridge expectation has the same \(R^{-8}\) floor by the exact identity above. The last inequality uses the accepted charged-leg bound \(cR^{-11}(\sum_e\Lambda_{R,e})^2\), with its original tangent coordinate. Auxiliary reflected points only estimate homogeneous correlations; they change no source, cooled edge, or staircase. This closes the polynomial endpoint question, while leaving a nonvanishing continuum fourth amplitude unproved.

### Actual-source parity reconstruction

The [source-information theorem](../work/parity-source-information-transfer.md) retains the original positive parity kernel \(P_u\), normalization \(c_u=D_R(J_u)/(2A_R)\), observed source law \(\mu_u^{\rm src}=(P_u/c_u)\pi_u\), and full lift \(\nu_u=\mu_u^{\rm src}K_u\). Here \(K_u\) is the matching vacuum conditional law given complete discrete parity. For signed finite perturbations with every changed coupling in \([\beta_c/2,\beta_c]\), a positive Gram comparison proves common source support. The exact Fisher loss is \(\mathbb E_{\mu_u^{\rm src}}U_u\), with \(U_u\) the matching conditional thermal variance.

The accepted \(L^p\) bound \(\|U_u\|_p\le Cp^4\|d\|_2^2\) and vacuum likelihood estimate combine by two Hölder steps. Optimizing \(p\) turns the endpoint source ceiling \(\eta_v=\log(1/c_v)\) and vacuum density cost \(\Lambda\) into a fourth power \(C(1+\eta_v+\Lambda)^4\|d\|_2^2\). The two directed source data-processing gaps use their respective endpoint source laws. Both reconstruction divergences for \(\nu_t\) and \(\widetilde\nu_t=\mu_t^{\rm src}K_0\) instead average under the same endpoint law \(\mu_t^{\rm src}\).

For sufficiently small fixed \(\varepsilon>0\), the initial physical-cooling interval \(0\le s\le\varepsilon R^{-2}\) in the unchanged window has \(\sup_s\eta_R(s)=O_\varepsilon(1+\log R)\) by the accepted Gronwall bound. Uniformly on that interval,

\[
D(\nu_s\Vert\widetilde\nu_s),\ D(\widetilde\nu_s\Vert\nu_s)
\le C_\varepsilon\varepsilon^2R^{-1}(1+\log R)^4,
\qquad
\|\nu_s-\widetilde\nu_s\|_{\rm TV}
\le C_\varepsilon\varepsilon R^{-1/2}(1+\log R)^2.
\]

The source entropy gaps obey the same KL order. One critical vacuum kernel \(K_0\) serves every scale and profile. This does not claim deficit-ratio convergence on that interval. The small Fisher estimate uses the normalized interpolation parameter; in physical cooling coordinates its bound is \(O_\varepsilon(R^3(1+\log R)^4)\). Complete discrete parity is retained, and the prescribed staircase is not covered.

### Conditional parity information floor

The [conditional floor theorem](../work/parity-conditional-information-floor.md) applies to four independent Ising replicas with \(|J_e|\le\beta_c\), complete parity \(p_x=\prod_{i=1}^4\sigma_x^i\), and any finitely supported real coupling direction \(d\). For \(B_d=\sum_ed_e\sum_{i=1}^4\sigma_{e_-}^i\sigma_{e_+}^i\),

\[
\operatorname{Var}(B_d\mid p)\ge c_*\|d\|_2^2
\quad\text{almost surely},\qquad c_*=e^{-88\beta_c}/18.
\]

An induced matching captures at least \(1/72\) of the squared coefficients. Conditioning all other raw spins leaves independent two-site blocks on each parity fiber. Four mixed Walsh characters give variance at least \(4d_e^2\) under its uniform law, and finite energy transfers that floor to the actual conditional law. No nearest-neighbor Markov property of the parity marginal is assumed.

The pointwise floor survives the original source weighting. For a finite path \(J_u=J_0+ud\) within the original source theorem's positive changed-coupling range, both directed source entropy gaps and both directed reconstruction divergences through the mismatched physical kernel are at least \(c_*(t-s)^2\|d\|_2^2/2\). Conditional affinity is at most \(\exp[-c_*(t-s)^2\|d\|_2^2/8]\). Thus reconstruction of \(\nu_t\) through \(\mu_t^{\rm src}K_s\) has total variation at least one minus that exponential.

On the unchanged prescribed staircase, \(s_R\ge\beta_c/(2R)\) and \(|W_R|\ge cR^3\). With normalized path \(J_\theta=\beta_c-\theta s_R\mathbf1_{W_R}\), the actual endpoint lift and its fixed-critical-kernel reconstruction therefore satisfy

\[
\|\nu_1-\mu_1^{\rm src}K_0\|_{\rm TV}\ge1-e^{-\kappa R}\longrightarrow1,
\qquad
D(\nu_1\Vert\mu_1^{\rm src}K_0),\ D(\mu_1^{\rm src}K_0\Vert\nu_1)\ge cR.
\]

The normalized Fisher loss is at least \(cR\), while physical-cooling Fisher loss is at least \(cR^3\). Vanishing reconstruction error through these physical baseline kernels requires the actual coupling difference to vanish in \(\ell^2\). The result excludes extending the fixed-kernel weak reconstruction theorem to this endpoint; it does not exclude other adaptive kernels or settle a thermal-response sign.

### Physical energy record

The [energy-record theorem](../work/parity-energy-record-reconstruction.md) augments complete parity by the unchanged collar energy \(E=\sum_{e\in W_R}\sum_{j=1}^4\sigma_{e_-}^j\sigma_{e_+}^j\). Given \((p,E)\), the physical cooling tilt is constant, so one critical vacuum conditional kernel reconstructs the original positive source lift exactly for every \(0\le u\le s_R\). Its additional conditional entropy is at most \(\log(2|W_R|+1)=3\log R+O(1)\). Quantization with energy width \(4\varepsilon/s_R\) gives uniform total variation at most \(\varepsilon\), both reconstruction divergences at most \(2\varepsilon^2\), and normalized-coordinate Fisher loss at most \(4\varepsilon^2\).

Separated conditional blocks also give \(K_u(E\in I\mid p)\le C_\beta(|I|+1)/\sqrt{|W_R|}\). A likelihood-band argument then proves that any deterministic additional record whose critical conditional decoder has vanishing endpoint error retains at least \((1/2-o(1))\log R-O(1)\) nats given parity. Thus the necessary and attainable information order in this decoder class is \(\Theta(\log R)\).

Acquiring that record has a different cost. For deterministic adaptive queries supported on at most a fixed number of physical vertices, an expected \(o(|W_R|)\) queries leaves reconstruction error tending to one, even after arbitrary deterministic compression. Vanishing compressed error requires all but \(o_{\mathbb P}(R^2)\) collar edges to meet the queried vertex set. Reading three replica bond products per edge computes the exact energy in \(3|W_R|\) queries; single-vertex raw-spin queries give at most \(6|W_R|\). The matching acquisition order is \(\Theta(R^3)\). These statements do not cover arbitrary reconstruction kernels or discarded policy randomness. The parity-measurable observed source score remains, so exact augmented reconstruction does not settle the leading thermal cancellation.

### Critical neutral-root comparison

The [neutral-root theorem](../work/neutral-root-deletion.md) factors the original charged collision component from every disjoint vacuum root union. If \(B\) is a fixed finite root set, \(\mu_{c,B}\) is the actual uncolored two-vacuum-current root-component law, and \(F\) is the original complete record's finite queried edge set, it constructs the common submeasure

\[
\varrho_{c,B}(dC)=\frac{D_{c,\setminus C}}{D_c}\mu_{c,B}(dC)
\le\mu_{c,B},\ \mathbb E_{\zeta_0}\mu_{c,F,B},
\qquad
\varrho_{c,B}(\mathrm{all})=1-\nu_{R,\mathrm{crit}}(K\cap B\ne\varnothing).
\]

Consequently the total-variation distance of the two displayed probability laws is at most that original collision occupation probability. The result holds for the uncolored vertex union and its undirected support. The actual deleted critical vacuum pair is the critical pair conditioned to have both current counts zero on \(F\); its normalizer is \(a_F^2\), where \(a_F=\mathbb E_c e^{-\beta_c\sum_{e\in F}\sigma_{e^-}\sigma_{e^+}}\ge e^{-\beta_c|F|}>0\). Finite-edge convergence, finite components, and countable complete-root records give total-variation convergence for each fixed \(F\). Mixing over the countable queried-set marginal requires no moment of \(|F|\).

In particular, with \(p_x=\nu_{R,\mathrm{crit}}(x\in K)\),

\[
0\le G_c(x,y)^2-\mathbb E_{\zeta_0}G_{c,F}(x,y)^2
\le\min\{p_x,p_y\}.
\]

This comparison remains uncolored and uses the matching critical baseline. It does not replace the right side by joint two-root occupation, construct an infinite charged exterior, or transport the baseline record law to a positively cooled vacuum. The auxiliary shifted-charge expansion contains an additional split sector, which prevents that proposed two-root inference.

### Cavity compensation refinement

The [cavity theorem](../work/cavity-retained-compensation.md) computes exact single-edge tangent cooling as

\[
b_u(v)=\frac{ve^{-u}}{1-v/2+(v/2)e^{-u}},
\qquad s_u(v)=v-b_u(v).
\]

For the actual baseline loss \(\ell_e\), full-vacuum decrease \(m_e(u)=v_c-\nu_e(u)\), and \(\epsilon_e=\tau^{-1}\int_0^\tau m_e(u)\,du\), its increasing nonnegative envelope on \(0\le z\le v_c\) is

\[
\widehat\psi_e(z)=\frac1\tau\int_0^\tau
\min\{z,m_e(u)-s_u(v_c-z)\}\,du
\le\varphi_e(z):=\alpha_\tau z+\min\{(1-\alpha_\tau)z,\rho_e\}
\le\min\{z,\epsilon_e\},
\]

where \(d_c=\tau^{-1}\int_0^\tau s_u(v_c)\,du\), \(\alpha_\tau=d_c/v_c\le\tau/2\), and \(\rho_e=\epsilon_e-d_c\ge0\). Both refinements keep the queried cost exactly \(\epsilon_e\), sharpen the baseline prediction and distance observers, and retain the original entropy identity. With \(N=|F\cap W_R|\),

\[
\mathbb E_{\zeta_0}\mathcal C_\tau
\le\tau\mathbb E_{\zeta_0}N
+\mathbb E_{\zeta_0}\sum_{e\in W_R}\min\{\ell_e(F),\rho_e\}.
\]

Only the linear part receives the \(\tau\mathbb EN\) bound. The remaining sum is still to be controlled relative to actual entropy. The accepted clock comparison bounds off-edge covariance differences by a two-propagator deletion difference, yielding an integrating-factor and positive matrix upper interface. Its coarse evolution \(\exp(CuR^2)\) and allowance \(C\tau R\mathbb EN\) do not close the prescribed staircase. These are limitations of upper estimates, not lower bounds on the actual error; the compensated bracket remains unproved positive.

### Complete colored-cluster geometry

The [domain theorem](../work/colored-cluster-domain-control.md) conditions on an entire first plus cluster \(S\). Its exterior is a two-layer ferromagnet with positive rungs after flipping one layer. For a partner pair, the conditional deficit score is exactly one half of \(\Delta_S-\mathcal R_S\), where \(\Delta_S\ge0\) is domain-deletion loss and \(\mathcal R_S\ge0\) is the rung response. The latter cannot be dropped. The fixed-\(S\) exterior allocation remains FKG and its opposite-color pair covariances are nonpositive; neither property is passed to a mixture over \(S\) or source-only conditioning.

The exact cluster weight retains the boundary penalty \(\prod_{e\in\partial S}\operatorname{sech}^2\beta\). Paired-step induced-path counting gives a strict exponential gap at every positive finite uniform coupling. The [sparse-defect extension](../work/sparse-defect-cluster-sum.md) sums all complete connected ambient induced domains with

\[
b(S)+c(S)\le\gamma(|S|-1),\qquad
\gamma=1/4096,
\]

where \(b\) counts induced degree at least three and \(c=|E(S)|-|S|+1\). Canonical marked-tree encoding includes every compatible internal configuration and history; its root-uniform size tail is at most \(2^{15}\theta^L/(1-\theta)\), \(\theta=99/100\). This includes small positive defect densities and is not a count of selected exploration transcripts.

The [nonpercolation theorem](../work/colored-cluster-nonpercolation.md) proves uniform two-sided finite energy for a single bond-color marginal by a finite modification that integrates the constrained allocation and opposite color. Stationarity, the credited Burton–Keane bond uniqueness result, and critical spin-correlation decay then exclude infinite clusters of either color. Joint complete-cluster laws for any fixed finite collection of typed roots converge in total variation, followed by the original four-mark source conditioning. Their bounded signed deficit measures converge too. No global-configuration total-variation claim or growing-scale rate is made.

The outer-boundary sector therefore disappears at each fixed source scale. In the actual critical source law, for original first-pair separation \(\rho R\) and support-union diameter \(O(R)\), the whole cluster \(\mathcal C\) obeys

\[
\mathbb P_c^{12,+}\!\left(
\frac{b(\mathcal C)+c(\mathcal C)}{|\mathcal C|-1}>\frac1{4096}
\right)\ge1-CR^2\theta^{\rho R}.
\]

The original estimate bounds the complementary low-defect sector's absolute signed deficit contribution by \(CR^4\theta^{\rho R}\) and its relative contribution by \(CR^6\theta^{\rho R}\). The rung estimate below sharpens the absolute bound and, with second-pair separation, its relative bound. Both original pair normalizers and all four independent mark weights are retained. There is no leftover infinite-cluster or volume-escape mass, but a positive macroscopic deficit remains unproved.

### Normalized cluster rung compensation

The [rung theorem](../work/cluster-rung-compensation.md) retains the exact boundary normalization \(\Xi_S\) in the full-cluster weight \(c_S\Xi_S\). With exterior \(D\), rung strengths \(B_v\), and \(p_v=(1-e^{-2B_v})/2\), its positive duplex response obeys

\[
0\le\Xi_S\mathcal R_S(z,w)
\le\min\left\{(1-\Xi_S)G_D(z,w),
\sum_{v\in D}p_vG_D(z,v)G_D(w,v)\right\}.
\]

The first bound follows from monotonicity of the unnormalized numerator; allocation FKG gives the second. Their original four-source average is a finite deletion-minus-compensation lower comparison, whose right side need not be positive. No unrestricted infinite sum of the counterfactual weights \(c_S\) is asserted.

For a complete-cluster sector independent of the last two realized marks, the same boundary envelope bounds its comparison mass before multiplication by \(\Xi_S\). This yields

\[
|D_{\mathcal A}|\le F/q_{12}.
\]

For the actual whole critical sparse sector, the already proved envelope is \(F_\gamma(L)=2^{15}\theta^L/(1-\theta)\), and fixed-source signed-law convergence gives

\[
|D_{\gamma,c}|\le CR^2\theta^{\rho R},\qquad
\frac{|D_{\gamma,c}|}{\delta_c}
\le\frac{4q_{34,c}F_\gamma(L)}{\bar c_c}.
\]

If the original second pair also has separation at least \(\rho_{34}R\), then \(q_{34,c}\le C/R\), improving the relative bound to \(CR^5\theta^{\rho R}\). That extra hypothesis is not needed for the absolute bound. Exhaustion precedes the large-source-scale limit.

### Positive source-cluster drift

The [exploration theorem](../work/source-cluster-exploration-drift.md) uses the actual marked joint-color law, conditioned on the first plus-pair connection \(A\). Legal histories query allocation endpoints before a plus bond and retain every answer. The primary conditional-association theorem applies to those histories; it is not an FKG assertion under source-only conditioning. At query \(t\), let \(\alpha_t\ge0\) be the increase of the answer-one probability under source conditioning and \(d_t\ge0\) the drop in the original-law partner posterior between answers. Completing the source cluster gives

\[
\mathcal D_T=\sum_{t<T}\alpha_td_t\ge0,\qquad
\mathbb E^A\mathcal D_T=q_{34}\delta,\qquad
\mathcal H_T=1-e^{-\mathcal D_T},\qquad
\frac\delta2\le\frac{\mathbb E^A\mathcal H_T}{q_{34}}\le\delta.
\]

The exact conditional-covariance recursion retains the deletion-minus-rung compensation. For \(s\ge0\), a predictable-crossing inequality gives \(\mathbb E^A(\mathcal D_T-s)_+\le\mathbb P^A(\mathcal D_T>s)\), hence \(\mathbb E^A\mathcal D_T^k\le k!q_{34}\delta\) and the one-half bounded-certificate comparison. Critical nonpercolation permits the infinite stopping passage without an expected exploration-length assumption.

The high induced-defect sector satisfies

\[
\frac{\mathbb E^A[\mathbf1_{\mathcal A_\gamma^c}\mathcal H_T]}{q_{34}}
\ge\tfrac12(1-CR^6\theta^{\rho R})\delta.
\]

This positive selected certificate differs from the signed coarse-cluster contribution controlled above. Its squared query-bias budget \(\mathcal J=\mathbb E^A\sum_t\alpha_t^2\) is of order \(\log R\) for the original separated sources. With query-time law \(\Pi\) weighted by \(\alpha_t^2/\mathcal J\), the identity \(\delta=(\mathcal J/q_{34})\mathbb E_\Pi(d_t/\alpha_t)\) isolates the remaining target: a lower bound of order \(q_{34}/\log R\) for that average. No such bound is proved, and all drift vanishes after source certification.

### Legal-query arm response

The [conditional arm theorem](../work/legal-query-arm-response.md) splits allocation-query response into nonnegative allocation transport, FK marginal change, and connection through an inserted star. Its full-star contact kernel \(\mathcal K_t\) gives \(d_t\ge a_\beta^6\mathcal K_t\), where \(a_\beta=(1+e^{-4\beta})/2\). At an eligible plus-edge query, the exact original closed-child likelihood is \((1+k)/(1+\bar k)\), so \(d_t=-\operatorname{Cov}(g,k)/(1+\bar k)\).

One history-selected unobserved pivot and four distinct neighboring connectors give an actual isolated-minus four-arm event. Writing \(\theta_t\) for its original closed-child probability conditional on no alternate plus route, the source-bias comparison yields

\[
\alpha_td_t\ge \frac{c_\beta\alpha_t^2}{1-p_t}\theta_t,\qquad
c_\beta=\frac14\left(\frac{\tanh^2(2\beta)}{1+\tanh^2(2\beta)}\right)^2.
\]

Consequently the original deficit is at least \((\mathcal J/q_{34})\min\{a_\beta^6,c_\beta\}\mathbb E_\Pi Z_t\), where \(Z_t\) uses the allocation contact kernel or chosen edge-arm probability. All marks, both pair normalizers, and the actual squared-bias law \(\Pi\) remain. A finite maximum over pivot choices is allowed; an unweighted sum is not proved. The missing estimate is a lower arm average of order \(q_{34}/\log R\).

### Spatial source-query information

The [spatial theorem](../work/source-query-spatial-spread.md) fixes one radial legal policy that exposes every allocation and internal plus edge in each ball before finishing the phase. Strong ordering of full legal histories compares its posterior with the all-plus/all-open history. That history has the ordinary original-coupling pinned magnetization; a current-pairing pinning bound and the critical infrared estimate give \(a_{N_r}\le Cr^2/R\).

For the original support geometry with first-pair \(\ell^1\) separation at least \(\rho R\) and union diameter \(O(R)\), restarting the source-information identity after that complete phase gives, for \(1\le r\le\rho R/6\) and the same actual query measure at every radius,

\[
\Pi_R(\operatorname{rad}>r)
\ge\frac{\varkappa_c[\log(R/(Cr^2))]_+}{\log R+C'},
\qquad
\liminf_{R\to\infty}\Pi_R(\operatorname{rad}>\lfloor R^a\rfloor)
\ge\varkappa_c(1-2a),\quad 0<a<\tfrac12.
\]

The radius of a bond is the maximum of its endpoint distances from the first mark. No finite mean exploration time is needed. This is a statement for one policy under the original first-pair source law; it supplies neither partner response nor a positive fraction at radius proportional to \(R\).

### Two-source exploration entropy

The [coexistence theorem](../work/two-source-exploration-entropy.md) proves association under legal histories containing both colors, coded in the order \((\eta,\omega^+,1-\omega^-)\). At a common history let \(\alpha_t^A=p_t^A-p_t\ge0\), \(\alpha_t^B=p_t-p_t^B\ge0\), and
\(z_t=1-\alpha_t^A\alpha_t^B/[p_t(1-p_t)]\). The normalized product predictor uses the two source predictions divided by the original prediction and by \(z_t\). Its explicit initial mark law is the product of the two original pair-source mark marginals.

For the actual coexistence transcript law \(\mathbb P^\cap\), the shared prediction law \(\mathbb Q\), and the original \(\delta=1-q_\cap/(q_{12}q_{34})<1\), the following density formula holds on ordinary completed coexistence transcripts. Its derivative is zero on the cemetery and nonterminating outcomes. The total-variation bound is on the full transcript space.

\[
\frac{d\mathbb P^\cap}{d\mathbb Q}
=\frac{\prod_{t<T}z_t}{1-\delta},\qquad
\operatorname{TV}(\mathbb P^\cap,\mathbb Q)\le\delta,
\]
\[
-\log(1-\delta)
=D(\mathbb P^\cap\Vert\mathbb Q)
+\mathbb E^\cap\sum_{t<T}[-\log z_t]
\ge4\mathbb E^\cap\sum_{t<T}\alpha_t^A\alpha_t^B.
\]

The comparison retains cemetery and nontermination mass and is explicitly on complete transcripts. It does not replace the colors by independent clusters. The exact mark/query entropy decomposition and a variational bound show \(J_A,J_B\asymp\log R\) under coexistence whenever \(\delta\le\delta_*<1\). Thus their normalized mutual response is at most \(C[-\log(1-\delta)]/\log R\).

Under the same fixed bound \(\delta\le\delta_*<1\), with both original source pairs separated on scale \(R\), one observed fair choice of color-first radial order gives both exterior self-bias fractions at least \(\varkappa_c(1-2a)/12\) in the lower limit beyond \(R^a\), for each \(0<a<1/2\). At \(r_R=\lfloor\rho R/6\rfloor\), each unnormalized exterior budget is at least \(\frac12\varkappa_c[\log(1/m_c(r_R-1))+\log(1-\delta)]_+\to\infty\), using only critical plus-boundary magnetization \(m_c(r)\downarrow0\). No decay rate or positive normalized macroscopic fraction follows. A positive lower bound on simultaneous response at the same queries remains missing.

### Homogeneous physical-spin strip

The [physical-color theorem](../work/homogeneous-physical-color-transport.md) lifts ordered allocations to the complete physical spins. A majority choice for each enlarged color cluster's sign preserves both exact spin marginals; its cost is paid by mergers of old observed components. In a finite folded model, if \(M_i(a,b)=\mathbb E_i\sigma_a\tau_b\) and \(D\) observes both spins, the resulting expected Hamming cost is at most \(\tfrac12\sum_{a,b\in D}(M_1-M_0)(a,b)\). Finite energy gives Jeffreys divergence at most \(12\beta_c\sum_{a,b\in D}(M_1-M_0)(a,b)\).

For the canonical homogeneous unit line shift, a two-point transverse telescope sums the increment to \(2G_c(d,r+r'+1,0)\). Consequently the actual physical strip \(D_{R,L}=\{(r,x,0):0\le r\le R,|x|\le L\}\) satisfies

\[
J(P_0^{D_{R,L}},P_1^{D_{R,L}})
\le24\beta_c\sum_{r,r'=0}^R\sum_{|d|\le2L}G_c(d,r+r'+1,0)
\le24\beta_cK_{\rm IR}(R+1)^2[1+2H_{2L}].
\]

The same upper bound holds for every admissible deterministic row profile between those homogeneous endpoints, uniformly in finite segment length and strength. Thus fixed-strength homogeneous physical-spin transport has logarithmic entropy cost in transverse width at fixed depth. Neither an entire infinite strip nor a complete plane has a uniform entropy bound here; conditioning successive observed columns does not preserve the fair-root argument.

The separate [full-plane import audit](../msg/full-plane-hilbert-endpoint-interface.md) credits the peer homogeneous reflection and weighted-target estimates in their actual scopes. For a positive half-space insertion, the one-half density is \(u/a\) and the paired plane density is \(u^2/b\), giving \(D_2(\text{one half}\Vert P)=D_{1/2}(\text{paired}\Vert P)=\log(b/a^2)\). This does not supply paired KL or chi-square control, nor remove the signed twist's frustrated holonomy. Dense bounded-bond scores have linear minimal increasing-envelope cost; finite energy gives exponential cost for normalized nonzero fixed-strength exponential scores. The peer vacancy estimate has a separate weighted-mask law and small influence condition. None of these imports supplies the missing complete-plane absolute-continuity or unweighted entropy theorem.

### Weighted whole-plane transport

The [weighted physical-spin theorem](../work/weighted-whole-plane-transport.md) extends majority-root coupling to real nonnegative weights. Compactness of complete-plane couplings and a monotone cost limit retain every physical spin. For

\[
v_{\zeta,p}(r,x)=\frac{e^{-\zeta r}}{[1+\log(1+|x|)]^p},
\qquad \zeta>0,\quad p>1,
\]

the total weight is infinite, but the exact transverse correlation telescope gives finite expected weighted disagreement between the baseline and every admissible row profile, including the homogeneous unit shift. One coupling simultaneously satisfies \(\mathcal N_R(L)=o((\log L)^p)\) almost surely and in mean for every fixed depth \(R\).

If \(\mathbf t^{(N)}\) truncates an arbitrary admissible profile to \(|z|\le N\), then the actual complete-plane laws obey

\[
\mathcal W_{v_{\zeta,p}}(P_{\mathbf t^{(N)}},P_{\mathbf t})
\le C_{\zeta,p,\eta}[\log(2+N)]^{-\eta},\qquad 0<\eta<p-1,
\]

uniformly over those profiles. Signed nonedge energy comparison supplies a uniform \(O(N^{-1})\) correlation increment; splitting the weighted sum by a stronger weight's level sets gives the logarithmic rate. The theorem uses the actual normalized physical laws without a noise channel or allocation quotient. It does not prove a finite unweighted disagreement count, absolute continuity, complete-plane likelihood bounds, or unweighted relative entropy.

### Root information and pair response

The [root-information theorem](../work/majority-root-quadratic-information-obstruction.md) identifies the exact likelihood for nested fair-root partitions, its annealed posterior correction, and its entropy bound by lost roots. A normalized rare-merger construction has squared unordered-pair response budget two, uniform one-spin odds, FKG, and mutually singular complete laws. A physical embedding admits one equal-allocation coupling of finite cost for every logarithmic weight used above. Its interactions are artificial equality hyperedges; its conditional colors are not the actual independent free pair-Ising laws, and its positive fourth cumulant violates the pair-Ising sign.

For actual finite zero-field ferromagnetic pair-Ising laws with ordered couplings and incident-coupling sum at most \(B\), the separate positive result is

\[
D(P\Vert Q)+D(Q\Vert P)
\le\cosh^2B\sum_{\text{changed interaction edges }e}(\Delta G_e)^2.
\]

This is a full-graph estimate. Marginalization does not replace its edge sum by responses only among remote observed-plane labels. The counterexample rules out an inference from the listed weaker properties alone; complete-plane entropy and absolute continuity in the target model remain open.

### All-order even correlation increment

The [Wick-increment theorem](../work/wick-increment-comparison.md) proves that the pairing remainder \(D_J(A)=W_J(A)-G_J(A)\) is nonnegative and coupling-monotone for every even labeled list \(A\) in a zero-field ferromagnetic pair-Ising model. Here \(G_J\) is the actual spin moment and \(W_J\) its Gaussian pairing polynomial. For two ordered coupling fields,

\[
0\le\Delta G(A)\le\Delta W(A)
\le\sum_{\{i,j\}\subset A}\Delta g(i,j)\,
W_{J^1}(A\setminus\{i,j\}).
\]

A residue-class filter sums normalized two-replica clock characters over sign masks of cardinality \(m-2\) modulo four, where \(|A|=2m\). Its exact coefficient \(2^{m-1}-1\) and a labeled-matching count express \(D_J(A)\) as a positive combination of those monotone characters and lower-order remainders. This proves the induction with coefficient one, including repeated physical labels. It is not a higher-Ursell sign theorem.

The bound applies to finite observed marginals and finite nested free color domains. For ordered fields \(0\le J^0\le J^1\le\beta_c\), it passes to the actual canonical states at each fixed observed list. Averaging random-domain versions still retains conditional products; the theorem does not insert annealed physical propagators into them or apply ordered ferromagnetic comparison directly to signed endpoints.

Walsh expansion gives a finite total-variation estimate, but the actual relative likelihood retains its correlated reference density. In an explicit sequence of \(n\) independent ferromagnetic pairs with correlations \(t\) and \(t+1/n\), the squared pair increment budget is \(1/n\) and the actual Jeffreys divergence tends to zero, while the exact density-difference norm relative to independent fair spins grows exponentially. The theorem closes the higher-correlation increment step; controlling the correctly normalized plane likelihood remains open.

### AS component and relative-strength boundary

The [AS transfer boundary](../work/as-source-law-transfer-boundary.md) keeps the peer's actual pair-plus-vacuum law \(\mathcal Q_R\), Gaussian weights \(w\), operator \(K_R\), and mass \(M_R=q(C)\). Its Laplace transform is \(L_R\), and \(H_R\) is the corresponding linear-prediction resolvent. With \(A_i=\sup_x h_{i,R}(x)/w_x\), the conditioning cost \(\mathfrak B_R=2A_1A_2VC_{34}/D_h\) validly controls an augmented first-pair component and a deficit-loss-tilted pair component. Neither is the original collision component \(K\).

Induced four-arm tree atoms \(T_R\) in the unchanged critical lattice, with tips in any four original positive profile patches, satisfy

\[
\frac{\rho_h(K=T_R)}
{\mathfrak B_R\mathcal Q_R(C=T_R)}
\ge cR^{-8}(\coth\beta_c)^{cR}\longrightarrow\infty.
\]

The same positive finite-hole partition factor cancels from both actual component probabilities. Thus even a fixed multiple of that cost fails as blanket law domination; a particular observable comparison is not excluded.

At every fixed scale the mass has a finite inverse first moment, while sublattice conditional variance proves \(\ker K_R=\{0\}\). With the peer's calibration \(r_R=V/(\lambda W)\), this gives

\[
\lim_{t\to\infty}t[H_R(t)-L_R(t)]
=\sup_{t>0}t[H_R(t)-L_R(t)]
=1/r_R\ge1.
\]

The peer's exact identity \(H_R-L_R=\Delta_R+\mathcal E_R\) transfers this to its actual nonnegative prediction gap. It is consistent with the peer's Binder-zero conditional, uniform absolute all-strength theorem, and excludes an unrestricted vanishing \(t\)-relative strengthening. It neither lowers either summand separately nor supplies the original thermal stopping-entropy upper bound.

## Excluded shortcut

* **Importing GKS into a twist.** An exact free \(2\times3\times3\) box with a closed interior elementary twist loop has negative covariance between two disjoint positive bond energies at the exact three-dimensional critical coupling. The [integer-polynomial certificate](../script/closed_loop_certificate.py) proves this on a rational interval containing that coupling, without a numerical estimate of \(\beta_c\).
* **Nonzero shape response implies bulk interaction.** A finite Gaussian connection-Laplacian model has two disjoint literal twist flips with connected ratio \(49/45>1\), while all bulk linear-field cumulants above order two vanish. See [the bridge calculation](../work/bulk-bridge.md).
* **A summed microscopic Wick-subtracted response suffices.** Independent Ising dimers have a summed response equal to \(-2t\) while their normalized total spin converges to a Gaussian with every fixed moment. The same note proves this exact ultraviolet obstruction. Two fused microscopic legs need controlled conversion into smooth bulk legs.
* **Positive transfer and the earlier inverse-distance bound imply summability.** The [local energy note](../work/vector-energy-bound.md) constructs an auxiliary local vector with those properties and logarithmically divergent susceptibility. The actual cubic vector's summability is now proved by the additional spatial-folding structure, which that calibration does not reproduce.
* **Transverse reflection supplies a positive gradient estimate.** In the actual critical state, a centered spin-even half-space observable has compensated transverse reflection form \(-a_\beta^2<0\). The [transverse audit](../work/transverse-cancellation.md) also disproves two coefficient-preserving dipole comparisons in their stated strip/cube settings. These facts do not affect longitudinal reflection positivity or allocation FKG; the folding proof uses the latter.
* **Finite-shift identities automatically control the original vector's second inverse-gap moment.** The [endpoint bridge](../work/segment-vector-bridge.md) and [transfer analysis](../work/vector-coboundary.md) retain the translated Perron-amplitude factor. They identify exact useful sum rules and explicit obstructions to deleting that factor, rather than claiming equality of the two spectral measures.
* **The folded layers can be replaced by uncoupled free layers.** An [exact tube certificate](../msg/halfspace-tube-certificate.md) disproves every fixed finite-domain comparison constant for the same-layer spin propagator, including at \(\beta_c\). A separate [cactus construction](../msg/overlap-cactus-obstruction.md) rules out the analogous squared-half-graph bound for overlap covariance in the weakened cubic class. Neither example disproves a special estimate in the full homogeneous infinite half-space or the established bound using full bulk \(G_c\).
* **Allocation association bounds its covariance by the same signed model's spin products.** The [four-cycle and diamond-chain calculation](../msg/allocation-covariance-obstruction.md) disproves the coefficient-one \(L^2+M^2\) bound and every fixed prefactor in either \(L^2\) or \(L^2+M^2\), with all intralayer couplings exactly \(\beta_c\) and rung magnitudes at most \(\beta_c\). This is a comparison to the signed model's own spin correlations. It does not refute the full positive-reference bound or an estimate specific to the actual softened straight defect.
* **Terminal-block pruning preserves ordinary-domain vacuum cancellation.** The [terminal-core calculation](../work/source-core-pruning.md) retains a separation-conditioned exterior, and an induced uniform-coupling cubic example makes its mean degree larger than the full vacuum mean. A second induced cubic family rules out coefficient-one vacuum domination of selected complete records after conditioning the root on skeleton or terminal-core membership. Those records include zero-edge conditions; this does not exclude the proved factor-four filled-root comparison, other conditional moment or radius estimates, or homogeneous critical averaged compensation. The separate charge-stopping construction retains an unrestricted finite-volume vacuum remainder given its full query record.
* **Filled occupation can be replaced by skeleton occupation at a universal cost.** The [theta-chain example](../msg/skeleton-occupation-domain-obstruction.md) has a vanishing skeleton-to-filled occupation ratio and an unbounded skeleton occupation ratio under induced-domain deletion. Its scope does not include arbitrary terminal-core conditioning or the actual homogeneous infinite critical geometry.
* **Raw stopping cost is uniformly a strict fraction of exposed degree.** The [neutral plaquette calibration](../msg/stopping-articulation-entropy.md) has equality of those positive means for an allowed query order and zero fourth-deficit response. The full compensated entropy cancels its contribution exactly; discarding that compensation loses the signal. This is a finite critical-coupling example, not a typical-core or infinite-lattice assertion.
* **An unbalanced query has nonnegative compensated drift.** The [source-bearing two-port cycle](../msg/stopping-two-port-calibration.md) gives opposite first-query drifts with identical local charge labels, tangent, vacuum cost, transition entropy and Fisher information. Positive residual response is a state quantity; the query also changes vacuum response elsewhere in the fixed window. The example leaves the bounded martingale and its optional-prefix certificate intact.
* **The boundary covariance inverse supplies a coefficient-one deletion capacity.** The [induced cubic obstruction](../msg/linear-capacity-obstruction.md) has positive equilibrium weights but a singleton-projection cost smaller than the true deletion loss. Its missing cubic boundary component is retained by the valid nonlinear prediction theorem. A larger prefactor or additional full-lattice hypothesis is not excluded.
* **Hausdorff convergence makes the bare defect ratio continuous.** The [dense zigzag](../work/dense-kink-pressure.md#bare-zigzag-obstruction) stays within one mesh of the straight segment while its bare ratio tends to zero exponentially. Its connector length remains macroscopic and its kink count diverges; this excludes that bare inference, not a renormalized limit or a smooth tangent approximation.
* **The fused replica's finite spectral endpoint transfers to the native vector.** Its measure is a product pushforward, with no lower comparison near one. The [fused theorem](../work/fused-vector-response.md) retains the same unproved native-tail criterion for its finite part, and repeated microscopic cumulant legs do not replace four separately smeared bulk legs.

The finite deformation formula in the bridge note does recover a true lattice \(U_4\). It is a useful measurement identity, not a new lower bound on the critical-scale fourth cumulant.

## Verification

| Claim group | Evidence and review |
| --- | --- |
| Gauge, deformation, sharp finite range bound, subtraction | Full derivation plus independent algebra review recorded in [lattice response report](../msg/lattice-response.md) |
| Cycle bound, four-color packing, critical closed-loop counterexample | Independent cycle/geometry review and exact certificate, recorded in [graphical report](../msg/graphical-estimate.md) |
| FK domination | [Independent proof audit](../msg/finite-audit.md), including the corrected free-limit scope |
| General signed energy product and fourth-Ursell comparison | Independent [clock positivity audit](../msg/clock-comparison-review.md), [complete theorem review](../msg/signed-energy-product-review.md), and research-lead reconstruction; all include mixed normalization and the critical free-volume passage |
| Local fourth-deficit derivative, higher energy cumulant, and deletion budget | Independent [derivative review](../msg/clock-derivative-bound-review.md), [deletion review](../msg/four-leg-bond-response-review.md), and [complete higher-response synthesis audit](../msg/clock-response-comparison-review.md) |
| Positive spatial three-energy bound and row summability | Independent [canonical spatial audit](../msg/spatial-energy-response-review.md), [signed unicyclic audit](../msg/signed-cycle-three-energy-review.md), and research-lead reconstruction of the sharpness and obstruction calculations |
| Signed third-response double summability, score moments, and actual \(C^3\) pressure | Independent [finite outward-reference and analytic review](../msg/signed-spatial-third-response-review.md), [pressure and approximation review](../msg/signed-row-pressure-review.md), and research-lead reconstruction |
| Hölder third response and pressure approximation | Independent [source and canonical addendum review](../msg/signed-third-response-holder-review.md), including \(C^{3,1/11}\) regularity, weaker Hölder-norm convergence, and research-lead reconstruction |
| Logarithmic third response, sharper pressure modulus, and plane sensitivity | Independent [analytic and full written review](../msg/analytic-row-derivative-review.md), [source author's full canonical review](../msg/reverse-slab-score.md#final-canonical-review), and research-lead reconstruction of the Bernstein argument, cutoff, and Fisher scope |
| Finite energy bundle, joint vector contact law, and actual Schwartz-source Gibbs state | Independent [bundle review](../msg/finite-bundle-response-review.md), [vector application review](../msg/vector-energy-bundle-interface-review.md), [complete source-shift and information review](../msg/vector-joint-contact-review.md), and research-lead reconstruction |
| Free-cylinder physical affinity and scalar fidelity susceptibility | Independent [complete cylinder and transfer review](../msg/cylinder-perron-affinity-review.md), research-lead reconstruction, and direct primary-source check of the general-graph separator statement |
| Infinite neutral-array binding and canonical insertion cost | Independent [full array review](../msg/ribbon-neutral-array-review.md), including normalized simultaneous limits, raw-cell condition, and research-lead reconstruction |
| Filled-root neutral branch and skeleton occupation obstruction | Independent [complete proof and separated obstruction review](../msg/conditional-neutral-branch-review.md), additional calibration/geometry checks, and research-lead reconstruction |
| Charge-stopping core, conditional excursion, contact, and finite entropy | [Full actual-file review](../msg/charge-stopping-core-review.md), with developmental contributions disclosed, research-lead reconstruction, and direct primary-source check of localized restoration |
| Symmetric source Taylor control and noncontact vector limit | Independent [common-reference and contraction review](../msg/symmetric-bundle-response-review.md), [spectral/form/source review](../msg/vector-noncontact-response-review.md), and research-lead reconstruction |
| Nonoverlapping nonlinear source interaction at stronger amplitude | Independent [complete source review](../msg/separated-vector-source-response-review.md), including touching boundaries, actual Gibbs passage, and real compactness, plus research-lead reconstruction |
| Shape-dependent conditional stopping excursion | [Complete separator review](../msg/core-separator-bound-review.md), with its development contribution disclosed, and independent research-lead reconstruction |
| Critical separator cost, actual record entropy, articulation cancellation, and dipole refinement | Independent [canonical and three-source review](../msg/stopping-core-cost-review.md), focused [critical entropy review](../msg/stopping-core-critical-entropy-review.md), separate geometry check, and research-lead reconstruction |
| Growing canonical observations and both entropy bounds | Independent [complete source and canonical review](../msg/cylinder-observation-transfer-review.md), simultaneous coupling interface check, and research-lead reconstruction |
| Actual segment spectral endpoint mass and high inverse moments | Independent [canonical and source review](../msg/segment-spectral-endpoint-review.md), including the equality endpoint and measure distinction, plus research-lead reconstruction |
| Full signed cylinder gap and actual finite, periodic, sparse kink response | Independent [canonical synthesis review](../msg/cylinder-kink-response-review.md), separate [local affinity](../msg/cylinder-local-affinity-review.md) and [gap/gluing](../msg/cylinder-signed-gap-gluing-review.md) reviews, and research-lead reconstruction |
| Weighted propagation, complete Laplace and Rényi limits, moderate deviation | Independent [full canonical and probability review](../msg/weighted-line-response-review.md), separate [analytic source review](../msg/weighted-row-analytic-response-review.md), and research-lead reconstruction |
| Signed triangle on parallel-path and specified cube families | Research-lead reconstruction of the [two-hub proof](../msg/signed-two-hub-three-energy.md); independent [cube formula and exact-certificate review](../msg/cube-rung-three-energy-review.md), with saved execution provenance and metadata-only script-hash confirmation |
| Signed energy product bound on finite graph classes | Independent [analytic and certificate review](../msg/energy-positive-class-review.md), with exact [K4 coefficient metadata](../work/k4-energy-certificate.json) |
| Hidden-terminal trace and earlier comparison interface | Independent [trace and exact-family review](../msg/hidden-terminal-interface-review.md), with execution provenance, and [four-replica algebra review](../msg/energy-four-replica-interface-review.md); the clock theorem resolves their normalized target |
| Arbitrary-rung same-model product obstruction | Exact [four-cycle and diamond derivation](../msg/allocation-covariance-obstruction.md), with independently checked transfer factors and the retained [symbolic checker](../work/allocation-covariance-check.py) |
| Disorder composition and background-independent cost comparison | Exact cycle-coordinate, multispin positivity, zero-coupling, and infinite-limit audit in [composition report](../msg/disorder-composition.md) |
| General nonplanar loop upper bound | Independent rectangular-chain and gauge/limit reviews in [nonplanar report](../msg/nonplanar-loop-bound.md) |
| One logarithm on fixed coordinate surface complexes | Independent chain closure, macroscopic skeleton, constant, and perturbation audits in [structured geometry report](../msg/structured-loop-bound.md) |
| Oblique reflection, rational polygon, and ordered digitization | Independent fold, restoration, chain, constant, and scope audits in [oblique geometry report](../msg/oblique-loop-bound.md) |
| Sharp generic-direction patch-method obstruction | Independent slicing proof and separate projection/area-formula audit recorded in [generic oblique report](../msg/generic-oblique-obstruction.md) |
| Periodic packet pressure, logarithmic kink cost, and rational ribbon | Independent pressure review and complete research-lead reconstruction recorded in [periodic shape report](../msg/oblique-interaction-response.md), including the finite-width constants and orbit reduction |
| Growing rational ribbon curvature and width force | Independent [complete geometry and discrete-response review](../msg/growing-ribbon-response-review.md) and research-lead reconstruction |
| Generic rational-line translation and microscopic word counterterm | Independent [pressure, gauge, and word review](../msg/ribbon-word-response-review.md), [adjacent-response and scalar-obstruction review](../msg/ribbon-geometric-response-review.md), and research-lead reconstruction |
| Uniform transverse ribbon geometry, mixed curvature, and mesoscopic flatness | Independent [balanced-connector and pressure review](../msg/ribbon-transverse-comparison-review.md), [growing-offset and force review](../msg/ribbon-transverse-curvature-review.md), and research-lead reconstruction |
| Thermodynamic uniqueness and uniform clustering | Primary-source interface and stopped-exploration [review](../msg/thermodynamic-boundary-review.md) |
| Exact line-coupling equivalence and singularity criterion | Independent [quadratic response, finite conditional disintegration, and infinite-density review](../msg/line-coupling-equivalence-review.md) |
| Signed line continuity, infinite exponential insertion, and Gaussian likelihood | Independent [operator, density, entropy, likelihood, and pressure audit](../msg/line-response-continuity-review.md), including the one-sided Laplace uniqueness step |
| Gaussian and dimer obstruction | Independent exact-algebra review recorded in [bridge report](../msg/bulk-bridge.md) |
| Straight-line spectrum | Independent written-proof review recorded in [spectral report](../msg/line-spectral.md) |
| Vector geometry, normalization, variance | [Independent vector review](../msg/vector-response-review.md), including the finite-volume centering clarification |
| Critical inverse-distance response and spectral tail | [Independent source and algebra review](../msg/spectral-rate-check.md), with the primary-source scope recorded in [critical modulus](../work/critical-modulus.md) |
| Planar subarea free energy | [Independent written-proof review](../msg/planar-area-review.md), including the patch-depth and limit order |
| Planar submodularity, strip cost, and half-graph obstruction | [Planar follow-up](../msg/planar-free-energy-fold.md), with independently checked [cactus certificate](../msg/overlap-cactus-obstruction.md) |
| Planar perimeter-times-logarithm bound | Two independent proof audits and a research-lead reconstruction recorded in [prism report](../msg/planar-prism-bound.md) |
| Product boundary bound and even quotient | Independent structural review recorded in [even-response report](../msg/even-response-bound.md) |
| Shifted segment and softened seam | Independent transfer review recorded in [line-shift report](../msg/line-shift.md), with a separate [softened-seam review](../msg/softened-seam-review.md) |
| Actual softened pressure in \(C^2\) and uniform energy fluctuations | Independent [pressure and final-canonical review](../msg/softened-pressure-regularity-review.md), including both derivative limits and the separately detailed [uniform fluctuation proof and audit](../msg/softened-energy-fluctuation.md) |
| Exact vector variance and inverse-transfer control | Independent written-proof review recorded in [local energy report](../msg/vector-energy-bound.md) |
| Signed replica formula and normalization loss | Independent exact-algebra review recorded in [replica report](../msg/signed-replica-response.md), including the overlap lattice-condition obstruction |
| Spatial folding, product bound, planar normal response | Independent finite-geometry and allocation-FKG review recorded in [folding report](../msg/replica-localization.md) |
| Scalar contact law, all mixed moments, and distribution-space convergence | Source and block-limit audit in [line-limit report](../msg/line-average-limit.md); separate all-order audit in [moment report](../msg/line-moment-bound.md); Hermite tightness and topology review in [joint-limit interface](../msg/vector-joint-limit.md) |
| Nonstationary signed energy-row distribution classification | Independent [localization, susceptibility-measure, Hilbert-space, and moment review](../msg/inhomogeneous-row-limit-review.md), a second full-file audit, and research-lead reconstruction |
| Quadratic contact subtraction and normalization obstruction | [Independent contact review](../msg/vector-contact-review.md), including the non-tightness addendum |
| General fixed local noise and longitudinal mixing obstruction | Independent [finite-energy proof review](../msg/local-noise-review.md), [adversarial scope review](../msg/local-noise-skeptic.md), and [scalar/matrix filter audit](../msg/longitudinal-filter-review.md) |
| Arbitrary fixed finite-range observable and intrinsic difference order | Independent [finite-word algebra audit](../msg/local-coboundary-algebra-review.md) and [block-noise and general-exponent audit](../msg/local-coboundary-noise-review.md) |
| Endpoint measure and transfer fidelity interface | Independent algebra review in [endpoint report](../msg/segment-vector-bridge.md) and [coboundary report](../msg/vector-coboundary.md) |
| Boundary-step plane response, transport, and entropy | [Independent written review](../msg/boundary-step-response.md), including the entropy and affinity addendum |
| Endpoint energy and full physical-slice Fisher response | Independent transfer, conditional-expectation, and orientation audit in [physical-slice report](../msg/physical-slice-response.md) |
| Physical-plane response at every admissible amplitude | Independent [tilted Fisher and mixed-partition review](../msg/tilted-plane-fisher-review.md), including the polynomial unit-strength affinity and canonical inequality-only passage |
| Complete-slab response at every admissible amplitude | Independent [full canonical audit](../msg/tilted-slab-gluing.md#final-canonical-review), separate [variance audit](../msg/tilted-slab-variance-review.md) and [arbitrary-baseline entropy review](../msg/tilted-slab-entropy-review.md), plus research-lead reconstruction |
| Unrestricted slab affinity and exterior-orientation affinity | Independent [full canonical and uniform-width interface review](../msg/slab-affinity-reference.md), [written extension review](../msg/slab-affinity-extension-review.md), and [pressure-cancellation derivation](../msg/slab-affinity-pressure-review.md), plus research-lead reconstruction |
| Outgoing mixed-slab Rényi and unit-strength entropy | Independent [source derivation and final canonical review](../msg/slab-entropy-score.md#final-canonical-review), second [complete written review](../msg/mixed-slab-entropy-review.md), and research-lead reconstruction |
| Controlled amplitude on a growing segment | Convex-order, exponential remainder, and two-direction entropy audit in [amplitude report](../msg/finite-segment-amplitude.md) |
| Complete physical-plane decoupling | Independent [covariance and conditional-RP audit](../msg/segment-rp-covariance-review.md) and [written-theorem review](../msg/segment-slice-decoupling-review.md) |
| Growing normalized amplitude and full-state response | Independent [determinant, uniform-rate, entropy, and likelihood review](../msg/segment-moderate-amplitude-review.md) |
| Growing physical slab and separated source response | Independent [slab derivation](../msg/slab-projection-review.md), [written theorem and entropy review](../msg/slab-shape-response-review.md), and [signed profile review](../msg/separated-profile-review.md) |
| Enlarged admissible amplitude and both likelihood tails | Independent [coupling-path review](../msg/admissible-slab-path-review.md), [entropy review](../msg/finite-strength-entropy-review.md), and research-lead derivation of the tail estimate |
| Unit-strength physical localization and transfer | Independent [normalized covariance review](../msg/unit-normalized-covariance-review.md), including the second-moment obstruction, and operator audit recorded in [transfer report](../msg/unit-transfer-localization.md) |
| Infinite sparse-profile absolute continuity | Independent [quadratic-form, Cauchy, and canonical-limit review](../msg/sparse-shape-localization-review.md) |
| Four-smooth-leg deletion and dilution response | Primary-source and one-bond audit in [literature report](../msg/bulk-nongaussian-literature.md); separate [window proof review](../msg/smooth-bulk-response-review.md) |
| Four-smooth-leg allocation certificate | Independent six-partition, conditional reveal, pivot, and FK audit in [allocation bridge report](../msg/smooth-bulk-allocation.md) |
| Source-window lower bound and growing allocation block | [Local-star review](../msg/star-response-lower.md), [window and scaling review](../msg/collective-response-transfer-review.md), and [block audit](../msg/allocation-collective-lower.md) |
| Optimized positive packet ceiling | [Source-root budget audit](../msg/packet-star-budget.md), [hub proof review](../msg/hub-packet-review.md), and separately scoped [thermal budget](../msg/thermal-response-budget.md) |
| Dense allocation and universal row-budget interface | [Finite-tree review](../msg/allocation-dense-model-review.md) and [pendant reduction review](../msg/allocation-row-budget.md) |
| Physical two-current localization and occupation identity | Independent switching, source-monotonicity, parity, and GHS [proof audit](../msg/current-localization-proof-review.md); separately scoped exact [test](../msg/current-localization-test.md) and [computation audit](../msg/current-localization-audit.md); exact [two-hub partition and scale audit](../msg/two-hub-switching.md) |
| Actual source-region occupation and transport | [Radial operator review](../msg/shifted-seed-operator-review.md), [source-transport review](../msg/shifted-source-transport-review.md), and credited [susceptibility audit](../msg/susceptibility-growth-audit.md) |
| Diffuse collision-conditioned endpoint law | Independent [interpolation, sampling, and ball-mass review](../msg/endpoint-ballmass-review.md), including the canonical proof and entropy scope |
| Joint relative source geometry and general smooth-source occupation | Independent [convolution, conditional law, exponent, and occupation review](../msg/joint-source-geometry-review.md) |
| Critical collision-component law, escape, and compact slab truncation | Independent [screen, atom-limit, tightness, and moment review](../msg/collision-component-escape-review.md), including the exact source normalization |
| Logarithmic escape gain | Independent [peer-input and exact transfer review](../msg/critical-component-tightness-review.md), plus research-lead reconstruction of the credited axial theorem and its primary inputs |
| Vanishing thermal shell and original critical contact | Independent [thermal-path review](../msg/fourth-monotone-response-review.md) and [component reweighting and contact review](../msg/fourth-monotone-contact-review.md), with primary-source and research-lead checks |
| Critical-endpoint transport and its vacuum correction | Independent [cavity, exact-cost, variance, and curvature audit](../msg/critical-shell-response-review.md), including the zero-certificate scope, and research-lead reconstruction |
| Four-charge current identity, spatial response, and residue-two cycle | Independent [flow-screen audit](../msg/clock-flow-screening-review.md), source-geometry reconstruction, and complete [research-lead synthesis review](../msg/four-charge-flow-review.md) with primary-source verification |
| Logarithmic proximity of the actual component to its odd graph | Independent [parity, FK exploration, joining-normalization, and final-canonical review](../msg/residue-parity-response-review.md), plus research-lead reconstruction |
| Logarithmic even-component cardinality and improved odd occupation | Independent [complete flow, infrared normalization, percolation, and geometric review](../msg/even-current-component-review.md), plus research-lead reconstruction and primary-source check |
| Skeleton contact, residue clearing, and localized endpoint cost | Independent [complete factorization, entropy, critical-limit, and finite-cubic audit](../msg/critical-response-localization-review.md), plus research-lead reconstruction; the review identifies its final metadata-only change |
| Fixed-attachment neutral branches and exact pruned-core obstruction | Independent [complete four-manuscript review](../msg/source-core-pruning-review.md), including both induced cubic examples, plus research-lead reconstruction and credited diagonal-screen interface check |
| Two-hub cluster gluing and cancellation boundary | Independent [gluing review](../msg/two-hub-gluing-review.md), [symbolic obstruction review](../msg/two-hub-cancellation-review.md), and the separately scoped [exact tree result](../work/two-hub-cancellation-check.json) |
| Four-source clearing, occupation comparison, and separator contraction | Independent [component, covariance-loss, and clearing review](../msg/collision-clearing-review.md), including repeated marks and the full-slab limit; separately scoped [shell review](../msg/radial-shell-occupation-review.md) |
| Transverse positivity and dipole obstruction | [Actual-state check](../msg/transverse-rp-check.md) and [comparison check](../msg/gradient-comparison-check.md) |
| Functional vector moderate deviation and source discrimination | [Complete functional, mode-tail, source-shift and overlap review](../msg/vector-moderate-deviation-review.md), plus research-lead proof and final-text check |
| Nonoverlap Hessian in the enlarged weak-source window | [Complete derivative, touching-support and spectral-criterion review](../msg/nonoverlap-hessian-response-review.md), with developmental contribution disclosed, plus research-lead reconstruction |
| Quadratic canonical observation entropy | [Mixed transport–Hellinger and growing-radius review](../msg/quadratic-cylinder-transfer-review.md), including both source and canonical versions |
| Bounded mutual complete-slab density and reverse entropy | [Full conditioning, uniform-density and canonical-promotion review](../msg/slab-boundary-score-entropy-review.md), plus research-lead reconstruction |
| Canonical junction and growing kink relocation | [Physical junction review](../msg/canonical-junction-bridge-review.md), [relocation and infinite-array review](../msg/kink-reposition-response-review.md), and [canonical integration review](../msg/junction-relocation-review.md) |
| Critical query martingale and source-joining prefix | [Complete source, calibration and canonical review](../msg/stopping-query-entropy-review.md), including endpoint-mixture information, positive completion, and fixed-window scope |
| Nonlinear boundary prediction and linear-capacity obstruction | [Prediction and critical entropy review](../msg/boundary-prediction-deletion-review.md), [exact cubic obstruction review](../msg/linear-capacity-obstruction-review.md), and direct primary-theorem interface checks |
| Original mixed-profile odd occupation without multiplicative logarithmic loss | [Finite peer interface, exact normalization and thermal-transfer review](../msg/mixed-profile-odd-occupation-review.md), plus complete research-lead and bulk-branch reconstruction |
| Homogeneous finite-plane Fisher, affinity, and entropy without a magnetization cutoff | [Complete source and canonical review](../msg/pinned-pattern-line-transfer-review.md), research-lead reconstruction, and direct positive-field GHS interface check |
| Fused fourth-response trace and two-replica quadratic finite part | [Complete source and canonical review](../msg/fused-vector-response-review.md), including both exact subtractions, reflected self-pairing, and full-limit quantifiers |
| Exact junction susceptibility, energy-column transport, and connected stationary bridge | [Full response and canonical-promotion review](../msg/junction-ward-response-review.md), plus research-lead reconstruction of the retained third-response correction |
| Strict transfer contraction, dense kink cost, and balanced periodic force | [Strict contraction review](../msg/strict-junction-contraction-review.md), [dense product review](../msg/dense-kink-pressure-review.md), [periodic cancellation review](../msg/periodic-kink-ward-review.md), and complete canonical audits |
| Original-law spatial prediction and deletion budget | [Screen, clipping, connected-core, and canonical review](../msg/boundary-prediction-screen-review.md), with development provenance disclosed and research-lead reconstruction of the credited spin-screen interface |
| Packed residual response and unchanged-collar critical endpoint floor | [Complete star, cut, collar, calibration, and canonical review](../msg/stopping-residual-charge-bonus-review.md), plus research-lead reconstruction |
| Monotone dilute self-cost extraction and normalized growing excursions | [Complete source and canonical review](../msg/dilute-kink-normalization-review.md), including joint fixed-length exhaustion and the finite-insertion budget |
| Infinite sparse physical observation under homogeneous line changes | [Spatial and canonical review](../msg/sparse-observation-line-transfer-review.md) and [conditional Bernoulli review](../msg/conditional-bernoulli-renyi-transfer-review.md), plus research-lead reconstruction |
| Actual conditional susceptibility and finite-observation entropy transport | [Complete source and canonical review](../msg/pinned-susceptibility-contrast-review.md), including the inherited third-response interface and polynomial cardinality cost |
| Junction midpoint local limit and complete-law information exponent | [Full source and canonical review](../msg/junction-information-limit-review.md), including Fourier damping, span-two inversion, and the exact-affinity prefactor |
| Conditional junction bridge, overlap derivative, and two finite obstructions | [Conditional source and canonical review](../msg/junction-conditional-response-review.md) and [exact physical-cylinder certificate review](../msg/junction-kernel-spectral-obstruction-review.md), plus research-lead reconstruction |
| Joint-cut certificate ceiling and source-bearing prefix cancellation | [Full two-source and canonical review](../msg/cut-prefix-obstruction-review.md), including the original collar, all sixteen residue cases, and method-only scope |
| Compulsory vacuum cost and quantitative queried-edge refund | [Refund and canonical review](../msg/queried-edge-cost-refund-review.md) and [thermal modulus review](../msg/thermal-vacuum-modulus-review.md), with development provenance and source-scale limitation retained |
| Original-law stopping loss and occupation-only obstruction | [Complete source and canonical review](../msg/stopping-loss-occupation-review.md), including the bounded critical record passage and the finite enlarged-core warning |
| Exact junction depth-plane mass and allocation transport | [Complete source and canonical review](../msg/junction-plane-response-review.md), including the depth-uniform transverse tail and unchanged longitudinal limitation |
| Nonlinear two-source junction response and whole-quadrant sum | [Complete source and canonical review](../msg/junction-two-source-response-review.md), plus research-lead reconstruction of the anchor correction, admissible rectangle, and quantitative derivative passage |
| Nonuniform local cooling and critical vacuum entropy | [Complete source and canonical review](../msg/local-vacuum-entropy-review.md), including the local screen, maximal inequality, and finite-support vacuum normalization |
| Retained plaquette cost under the original stopping record | [Switching, critical-record, and canonical review](../msg/retained-plaquette-cost-floor-review.md), including distinct-edge counting and the source-scale limitation |
| Spatial complete-law information and finite-energy separation | [Full information and canonical review](../msg/bulk-coupling-information-review.md), including the induced matchings, infinite-law passages, and homogeneous-only nonlinear bound |
| Annealed dense-mask normalization and central occupancy | [Complete source review](../msg/dense-mask-normalization-review.md) and [canonical review](../msg/dense-mask-normalization-canonical-review.md), with the exact denominator, parity, boundary factor, and isolated interval limitation retained |
| Infinite separated dense-block observation | [Full source and canonical review](../msg/dense-block-observation-transfer-review.md), including the common DLR kernel, reverse finite reveal order, and both information directions |
| Complete-plane conditional susceptibility fluctuation | [Complete source and canonical review](../msg/plane-susceptibility-fluctuation-review.md), including the analytic derivative estimate, actual observation passage, and mixed-law direction |
| Complete-slab fluctuation and logarithmic thickness | [Complete source, canonical, and addendum review](../msg/slab-susceptibility-fluctuation-review.md), including the thickness cost and normalized mixed-law error |
| Abstract half-source information obstruction | [Independent complete review](../msg/finite-energy-half-source-obstruction-review.md), retaining its scope outside the nearest-neighbor cubic model |
| Actual cut-orbit covariance and positive parity source law | [Complete source and canonical review](../msg/charged-cut-parity-review.md), including original-source normalization, singular response support, cooled entropy loss, and the retained kernel derivative |
| Longitudinal junction localization and compact conditional difference | [Independent source reconstruction and canonical comparison](../msg/junction-longitudinal-localization-review.md), including the binary-field lemma, lag-dependent absolute tail, profile error, and allocation-only observation scope |
| Extreme-mask boundary and rare-hole normalization | [Independent complete source and canonical promotion review](../msg/extreme-mask-boundary-review.md), retaining the exact full-interval denominator and uniform fixed-hole averaging |
| Original-law query geometry and retained-loss floor | [Morphology review](../msg/query-morphology-cost-review.md) and [resampling and canonical review](../msg/query-boundary-resampling-review.md), plus research-lead reconstruction of the unchanged screening and cooling interfaces |
| Spatial determinant concentration and replica entropy transport | [Complete source, product-addendum, and canonical review](../msg/spatial-score-concentration-review.md), including shared endpoints, the real-parameter radius, infinite single-score moments, and finite-support replica scope |
| Higher actual conditional-susceptibility moments | [Complete source, endpoint-addendum, and canonical review](../msg/plane-susceptibility-higher-moment-review.md), including uniform real-moment constants and distinct mixed-law and endpoint windows |
| Opposite-endpoint entropy and density transport | [Canonical and pointer audit](../msg/endpoint-susceptibility-transfer-review.md), [density review](../msg/endpoint-density-susceptibility-transfer-review.md), and both independent entropy-source reviews, plus research-lead reconstruction and source-to-canonical proof comparison |
| Original parity support, two-sided bond response, and full thermal bound | [Four-source and canonical review](../msg/parity-fan-response-review.md), including every original cut, source normalization, critical mean-remainder scope, and the unchanged staircase |
| Double-cluster four-point interface | [Primary proposition and independent algebra checks](../msg/bulk-frontier-update.md), with the finite ferromagnetic domain and absence of a quantitative macroscopic gap retained |
| Full parity site white noise and raw-composite non-tightness | [Two independent source reconstructions and canonical audit](../msg/parity-site-contact-limit-review.md), including the matching-diagram squeeze, all Schwartz moments, tensor Hilbert tightness, and vacuum-only scope |
| Local parity score and Fisher-information loss | [Independent complete source and canonical review](../msg/parity-local-score-review.md), including signed-background remainder summability, the local-statistic projection, and finite-cycle failure of nearest-neighbor Markov locality |
| Original-staircase retained-loss concentration | [Complete source and canonical review](../msg/query-boundary-concentration-review.md), including the analytical reveal filtration, all 108 classes, conditional critical passage, and direct Laplace transfer |
| Source-pair excess, exact quartic identity, and global spatial response budget | [Combined source and transport review](../msg/parity-source-transport-review.md), [global budget review](../msg/parity-spatial-response-budget-review.md), and [isolation-cap review](../msg/parity-isolation-ensemble-review.md), plus research-lead full-file reconstruction |
| Actual-source obstruction to graph-uniform cut transfer | [Independent complete review](../msg/parity-cut-transfer-obstruction-review.md), retaining its unbounded-degree graph, cut-only conclusion, and distinction from the original cubic geometry |
| Connected compulsory-block contraction and independent-collision limitation | [Positive theorem and canonical review](../msg/connected-cutset-contraction-review.md) and [path obstruction and canonical review](../msg/colored-fk-collision-obstruction-review.md), including all independent source sums and the additional cutset hypothesis |
| Enlarged scalar-input obstruction and cubic susceptibility sign | [Concentrated-source review and pointer audit](../msg/concentrated-half-source-obstruction-review.md) and [cubic-ladder review](../msg/cubic-ladder-susceptibility-sign-review.md), keeping expectation divergence distinct from a probabilistic limit and both examples distinct from the target model |
| Higher-replica source transport and mean-kernel compensation | [Nonparticipating moment review](../msg/replica-remainder-moment-review.md), [kernel review](../msg/parity-kernel-cancellation-review.md), and [disclosed-provenance consolidation audit](../msg/parity-remainder-integration-review.md), including finite thermal support and the one-sided uncompensated bound |
| Finite thermal entropy loss and one-kernel reconstruction | [Independent source, canonical, and pointer review](../msg/parity-thermal-information-transfer-review.md), retaining both endpoint laws, the endpoint-kernel radius, complete discrete parity, and the weak diffuse regime |
| Full-window retained fraction and relative query remainder | [Independent full-source review](../msg/full-window-retained-cost-independent-review.md) and [contributor's canonical integration audit](../msg/full-window-retained-cost-review.md#canonical-integration-addendum), including pendant geometry, the seed likelihood, and actual-entropy scope |
| Exact isolated tree and source-fan sector cap | [Full source and transfer review](../msg/parity-exact-tree-sector-review.md), including the separate research-lead audit, exact same-vertex-set normalization, and the distinction from richer ensembles |
| Mutual sparse-profile plane likelihood and fixed-strength transport | [Nonparticipating source and canonical review](../msg/symmetric-sparse-plane-renyi-review.md) and [second technical review](../msg/symmetric-sparse-plane-renyi-second-review.md), retaining the reverse actual background, inverse-density measure, and homogeneous-endpoint exclusion |
| Source-conditioned color and squared-overlap capacity obstruction | [Color review](../msg/source-conditioned-color-obstruction-review.md) and [capacity review](../msg/overlap-capacity-fourpoint-obstruction-review.md), including the scoped canonical pointers, uniform-coupling cubic realizations, and four independent source groups |
| Full-kernel charged-leg response and polynomial integrated capture | [Independent complete proof review](../msg/parity-charged-leg-certificate-review.md) and [canonical correspondence audit](../msg/parity-charged-leg-integration-review.md), retaining all original weights and the endpoint inequality used by the later bridge floor |
| Polynomial sparse-plane equivalence, entropy, and susceptibility transport | [Nonparticipating proof and canonical audit](../msg/polynomial-sparse-plane-transport-review.md) and [development-participating technical review](../msg/polynomial-sparse-plane-transport-second-review.md), with both actual directions and distinct spacing thresholds |
| Source-normalized complete transcript budget | [Independent proof and transfer review](../msg/admissible-transcript-mass-review.md), preserving the weighted record count, signed contribution, fixed-scale box tail, and unrestricted implicit aggregation |
| Actual-source tree positivity, cycle positivity, and negative graph calibration | [Independent structural review](../msg/parity-source-remainder-sign-review.md) and [separate independent cycle review](../msg/parity-cycle-remainder-sign-review.md), including exact full-lift source separation and the original-model scope restriction |
| Capped retained-cost compensation and bridge refund | [Nonparticipating proof review](../msg/retained-cost-compensation-review.md), including the signed difference, observer saving against actual entropy, actual-cap discount, and open remaining bracket |
| Actual current bridge law, critical outer-box rate, and cubic cooling test | [Nonparticipating current review](../msg/pair-current-bridge-response-review.md), [separate cubic review](../msg/pair-cut-response-nonmonotonicity-review.md), and [disclosed-contributor full transfer audit](../msg/pair-current-bridge-integration-review.md) |
| Actual-source Fisher loss, entropy gap, and common-kernel reconstruction | [Nonparticipating full proof and canonical audit](../msg/parity-source-information-transfer-review.md), preserving the distinct endpoint laws, logarithmic ceiling, and weak original-path scope |
| Actual critical neutral-root common submeasure | [Nonparticipating source and critical-upgrade audit](../msg/neutral-root-deletion-review.md), including hard-zero normalization, countable kernel mixture, and uncolored matching-law scope |
| Exact cavity compensation and off-edge upper interface | [Nonparticipating proof and canonical audit](../msg/cavity-retained-compensation-review.md), including the separate remaining clip, queried cost, and actual-entropy limitation |
| Whole colored-domain sum and actual critical source-cluster geometry | [Domain review](../msg/colored-cluster-domain-control-review.md), [sparse-defect review](../msg/sparse-defect-cluster-sum-review.md), and [nonpercolation review](../msg/colored-cluster-nonpercolation-review.md), including primary-source scope and fixed-root total variation |
| Homogeneous physical-spin strip transport | [Primary nonparticipating proof and canonical audit](../msg/homogeneous-physical-color-transport-review.md) and [second independent review](../msg/homogeneous-physical-color-transport-second-review.md), retaining fair color marginals and the full-plane limitation |
| Full-plane peer-interface scope and actual source-envelope cost | [Nonparticipating complete interface review](../msg/full-plane-hilbert-endpoint-interface-review.md), distinguishing half and paired densities, signed geometry, and weighted-mask laws |
| Polynomial original-collar bridge and tangent floor | [Nonparticipating full proof and canonical review](../msg/pair-critical-bridge-floor-review.md), retaining every original pair, cubical collar, current law, tangent coordinate, and the vanishing-amplitude limitation |
| Pointwise conditional parity variance and original-staircase separation | [Nonparticipating proof and canonical review](../msg/parity-conditional-information-floor-review.md), including all parity fibers, both entropy directions, affinity, and the physical-kernel scope |
| Normalization-paid rung response and improved signed-sector bound | [Nonparticipating proof and canonical review](../msg/cluster-rung-compensation-review.md), preserving partner-independent selection, both normalizers, and the extra geometry for the relative power-five bound |
| Positive source-cluster drift and bounded half-deficit capture | [Nonparticipating proof and canonical review](../msg/source-cluster-exploration-drift-review.md), including primary legal-history scope, predictable crossing, logarithmic query budget, and the open partner-response lower bound |
| Weighted complete-plane coupling and uniform finite-source rate | [Nonparticipating proof and canonical review](../msg/weighted-whole-plane-transport-review.md), including exact physical marginals, infinite total weight, measurable observables, and the absence of an unweighted entropy conclusion |
| Physical energy record, information order, and local acquisition | [Nonparticipating complete proof and canonical review](../msg/parity-energy-record-reconstruction-review.md), including anti-concentration, adaptive compression, untouched-edge coverage, and the specified decoder class |
| Legal-query contact and four-arm response | [Nonparticipating complete proof and canonical review](../msg/legal-query-arm-response-review.md), including original child laws, source-bias cancellation, one-pivot scope, and actual query weighting |
| Spatial source-query bias | [Nonparticipating complete proof and canonical review](../msg/source-query-spatial-spread-review.md), including the stronger primary history comparison, one radial policy, exact query indices, and fixed-exponent scope |
| Two-source prediction and coexistence information | [Nonparticipating complete proof and canonical review](../msg/two-source-exploration-entropy-review.md), retaining original marks, shared histories, transcript comparison, and distinct self-budget and overlap conclusions |
| Root-information obstruction and pair-Ising boundary | [Nonparticipating complete proof and canonical review](../msg/majority-root-quadratic-information-obstruction-review.md), including the artificial hyperedge scope and positive ordered full-graph comparison |
| All-order actual even correlation increments | [Nonparticipating complete proof and canonical review](../msg/wick-increment-comparison-review.md), including arbitrary clock charges, residue coefficients, repeated labels, fixed-list limits, and the correlated-reference denominator |
| Actual critical AS law-transfer and relative-strength boundary | [Nonparticipating complete proof and canonical review](../msg/as-source-law-transfer-boundary-review.md), including both actual component normalizers, arbitrary profile patches, and the fixed-scale relative supremum |

The [exact enumeration](../script/exact_check.py) and its [result](../work/exact-check.json) check 32,768 full moment-comparison chains and 128 FK partition identities across all 32 gauge classes of the cube at four rational values of \(\tanh K\). They also check the frustrated-square formulas. Arithmetic is exact; displayed decimal temperatures are not asserted to equal \(\beta_c\). The closed-loop certificate separately verifies its integer polynomial identities and rational sign bounds. These computations verify finite algebra, not the continuum or thermodynamic theorem. Already passed checks were not rerun without a new concern.

A separate [product-comparison investigation](../msg/covariance-product-check.md) performed 234,504 new exact comparisons and 45 long-ladder tests for the previously unresolved connected-response inequality, with nine independent transfer-calibration identities. All passed within the recorded scope. The same note proves the same-graph coefficient-one inequality for cactus graphs and records a reinforcing-subtraction witness. Passing overlapping-cycle samples is numerical evidence only; the general signed-graph theorem now has the independent analytic clock proof above and does not rely on those samples.

## Next estimate

The leading bulk question remains a lower bound for the four fixed smooth legs that stays positive at critical normalization. The raw retained deletion loss exceeds \(c\log R/\tau_R\) with probability \(1-O(R^{-2})\) and has a positive expectation-level fraction of the actual entropy term. The compensated identity and its cavity refinement subtract exact single-edge cooling and bound the linear compensation by \(\tau\mathbb EN\). The remaining task is a useful upper fraction of actual entropy for the residual clipped interaction term. The actual critical neutral-root law now gives an annealed uncolored comparison and a one-point squared-loss bound; applying it at positive cooling time while keeping \(\zeta_0\) still requires transport. The old raw-loss floor does not exclude a compensated improvement; the bracket's sign remains unknown.

The positive parity representation has full source support, an exact decomposition of every bond excess, and a global \(\ell^3\) bound for the complete thermal response. The resulting covariance-product norm gives a collective lower certificate, but that norm has no adequate lower estimate. The new reflected-difference argument now transfers a polynomial ordinary-leg response to the original collar, giving the critical tangent floor \(cR^{-27}\); the stronger lower estimate needed at continuum normalization remains missing. The actual-vacuum comparison law shows that the listed moment and entropy consequences, even with every exterior parity marginal retained, do not supply that transfer. The actual-source cut example excludes only a graph-uniform argument without the cubic geometry.

The exact isolated tree ensemble retains its exponential cap, but the full-kernel charged-leg certificate captures a polynomial amount and fraction of the integrated response on the original staircase. Its critical spatial sum is now exactly an actual sourced-current support-bridge expectation, with a quantitative outer-box approximation. A source path need not retain a bridge in the union support, and a finite critical-coupling cubic cut excludes coefficient-one cooling transport from those structural assumptions alone. The separate reflected theorem now gives an original critical bridge lower bound \(cR^{-8}\) and tangent response \(cR^{-27}\). Improving this vanishing floor to control a continuum amplitude remains open. Connected compulsory blocks still have an exponentially weak certificate. Initial-cooling deficit-ratio stability still requires \(u_RR^2\log R\to0\), while the prescribed \(\tau_R\ge c/R\) remains outside that regime; cooled entropy retains its \(O(R)\) fan cap.

Implicit cluster aggregation now goes beyond the explicit transcript budget: all complete induced domains of branch-plus-cycle density at most \(1/4096\) contribute an exponentially vanishing fraction of the actual deficit. Critical nonpercolation identifies the full source-cluster law and removes outer-boundary escape. The actual cluster has density above that threshold with exponentially high probability. The normalization-paid rung estimate controls the sparse signed sector more sharply. The legal exploration gives a bounded positive certificate on the high-defect sector that captures at least one half of the actual deficit up to an exponentially small relative error. The new arm comparison specifies a sufficient contact-frequency target under the actual squared-bias law. The shared prediction process gives a second target through mutual source response under actual coexistence. Spatial self-bias is now spread over power scales and has unnormalized macroscopic exterior divergence, but neither statement bounds the required arm frequency or same-query overlap from below. Source-only conditioning and inverse squared-overlap replacement retain their separate finite-graph obstructions.

The higher-replica remainder has every moment and actual positive-source transport of order \(R^{3/2}\log^2R\) on the critical window. Its exact compensation identifies the mean kernel with a negative pair-covariance term up to that smaller error. Tree positivity and the positive four-cycle calibration do not extend to all graphs: an off-diagonal conditional covariance is negative in the strongly coupled noncubic example even after separating all four marks. The original critical cubic sign remains open. The quantitative comparison between the leading full-source energy shift and pair-covariance term is still missing. Parity-only recovery through the critical kernel succeeds on the weak initial interval and fails at the original staircase endpoint. Adding the physical energy record now gives exact recovery throughout that staircase, with optimal logarithmic retained information and volume-order deterministic local acquisition in the specified decoder class. The observed source score survives this reconstruction, so the leading thermal cancellation remains open. The vacuum site's Gaussian contact limit does not determine the original spin-field limit.

The exact contact subtraction has a compact family of noncontact kernels. A full limit remains equivalent to the unproved existence of \(\lim_n n^2C(n)\), and that limit can be zero. The fused replica finite part retains the same criterion. The junction half-diagonal now has an absolute truncation bound \(O((L+k)^{-1})\), and the corresponding finite covariance approximates the native covariance within a distant profile deficit. Reaching little-o inverse-square error by this bound still requires \(L/k^2\to\infty\), leaving a growing junction covariance to control. The complete-plane longitudinal modulus and compact covariance-difference form supply no missing spectral sign or endpoint moment. Junction discrimination retains the exact affinity and its unknown boundary factor.

Signed row response gives \(C^{3,\gamma}\) pressure regularity for every \(0<\gamma<1/3\). The joint contact field also has a functional moderate-deviation principle and actual stronger-source information exponents. For nonoverlapping profiles, the nonlinear divided interaction is identified in \(C^2\) with its baseline Hessian when \(\varepsilon_a\log(e/a)=o(\sqrt a)\). The wider bounded-interaction regime, including contact strength, has not received that identification. Spatial determinant concentration and complete-law exponential moments do not prove Gaussian scaling or extensive summation of higher connected response. The stronger pointwise signed triangle, fourth pressure differentiability, and pressure analyticity remain open.

Relative geometric costs have canonical limits without positive individual overlaps. The dilute theorem extracts the specified-length excursion self-cost monotonically and controls growing separated excursions. The extreme-mask theorem now approaches the full interval through a vanishing hole fugacity and identifies fixed-hole averages, retaining that actual isolated cost as its denominator. It does not determine the cost's large-length finiteness or divergence. A finite individual-corner normalization, a renormalized dense-kink continuum theory, more general sparse-product limits, and a generic one-logarithm ribbon tension remain open.

The weighted exploration transfer removes the multiplicative logarithmic loss from the original mixed-profile odd contact estimate. In the unchanged source-excluding thermal shell enlarged by \(O(\log R)\), total-odd occupation exceeds \(c\log R/\tau_R\) with probability \(1-O(R^{-2})\). It can include attached vacuum odd components. The even-component cardinality estimate still controls every even bridge at logarithmic scale, but neither result controls the number or macroscopic organization of long odd chains, compares the new contact scale with \(R\), or proves source-scale tightness. Positive-packet ceilings retain their particular mechanism scope.

For physical shape response, fixed-strength transport reaches reflected near-linear profiles in probability and polynomial profiles in each fixed moment under the stated thresholds, with both actual plane laws and entropy directions retained. A single subexponential profile supports every fixed moment, without a likelihood power-moment conclusion. The stronger earlier Rényi theorem retains its stronger spacing condition. The separate physical-color coupling gives homogeneous fixed-strength entropy \(O_R(\log(L+1))\) for full observed spin strips, uniformly also for finite source profiles. A weighted coupling covers the complete physical plane with positive weights of infinite total mass, and finite-source laws converge at a uniform logarithmic weighted-transport rate. The root-information counterexample shows why squared pair increments and finite weighted coupling costs alone do not settle information; it explicitly lacks the actual pair-Ising color structure. Complete-plane absolute continuity, logarithmic unweighted reverse entropy, and positive complete-plane overlap still require further control.

The peer weighted-exploration input retains its finite arbitrary-target conditional scope; no same-profile susceptibility theorem was transferred. The AS audit credits the peer's actual component law and absolute all-strength conclusion, while excluding the proposed blanket collision-law transfer and unrestricted vanishing relative gap. It leaves a comparison for the specific original cost or a specified finite strength window open. The spatial prediction, thermal modulus, and local cooling estimate use the separately credited reflected spin screen in its unconditional critical one-spin scope. Accepted fixed-source current reconstruction is credited in the actual current and neutral-root upgrades. The full-plane interface audit keeps homogeneous reflection, paired observation, signed twists, and weighted vacancy laws distinct. Signed pinning uses GHS only in a positive reference. All original profiles, windows, and staircases remain unchanged. Individual notes distinguish nonparticipating proof reviews from contributor correspondence checks. The [query-information integration review](../msg/query-information-integration-review.md) audits this continuation's navigation and unchanged completion scope; the [endpoint and positive exploration review](../msg/endpoint-positive-exploration-integration-review.md) and earlier reviews retain their historical batch scope.

Full-mesh bulk convergence, every Schwartz moment, the existential pure-power normalization, a positive non-Gaussian amplitude, and full Möbius covariance remain unchanged completion requirements. The full research goal remains unresolved. On 2026-10-09, Owner requested a pause after this batch is committed and all subagents have stopped.
