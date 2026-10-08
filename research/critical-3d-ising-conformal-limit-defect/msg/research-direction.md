# Research direction

Date: 2026-10-08. Starting repository revision: `220b5e1`. The unit's `ENTRY.md`, `input/README.md`, and complete `input/problem.md` have been read. The full bulk proposition remains the target; starting the unit is not a substitute for solving that proposition.

This record preserves successive research decisions. Statements of what remained open at an earlier stage are superseded by the later continuation sections and the current [status](../output/status.md). The latest continuation adds exact source reconstruction with a physical energy record, optimal information and deterministic local-acquisition orders within its decoder class, actual query-arm and spatial bounds, a shared two-source prediction law with exact entropy control, and all-order moment-increment comparison for ordered ferromagnetic pair-Ising laws. The root-information and AS boundary results identify limits of the proposed information and component-law transfers. A nonvanishing normalized bulk amplitude, the required arm-frequency or mutual-response lower bound, the thermal compensation estimate, complete-plane absolute continuity and unweighted entropy, and the full original proposition remain unresolved.

## First question

For a finite free box, let `eta` be the bond-sign field obtained by crossing a dual surface with closed boundary line. Can the normalized signed Gibbs law be controlled uniformly as the bare line partition-function ratio becomes small? In parallel, can a separated shape response remove contributions that are additive and local along the line?

The initial measurable quantities are the defect free energy `-log(Z_eta/Z_+)`, normalized bulk spin moments in the defect background, and the four-partition-function mixed deformation ratio. A complete finite-volume statement is required before proposing its continuum limit.

## Assignment

* `lattice_response`: surface gauge covariance, actual deformation, exact separated response, and counterterm scope. Owns `work/lattice-response.md` and `msg/lattice-response.md`.
* `graphical_estimate`: independent high-temperature/current route to a quantitative defect free-energy estimate. Owns `work/graphical-estimate.md` and `msg/graphical-estimate.md`.
* `bulk_bridge`: Gaussian calibration and an interaction-sensitive bulk bridge or a rigorous obstruction. Owns `work/bulk-bridge.md` and `msg/bulk-bridge.md`.
* `thermodynamic_limit`: fixed-lattice uniqueness and boundary sensitivity using signed FK comparison and critical magnetization continuity. Owns `work/thermodynamic-limit.md` and `msg/thermodynamic-limit.md`.
* Lacia: FK conditioning, moment domination without inverse defect-normalization loss, finite exact enumeration, synthesis, and scoped commits.

Each agent must retain assumptions and prove the claimed transferred steps. Existing inequalities and source corollaries will be labelled as such. New research conclusions receive independent review proportional to their consequence. No agent may write in another unit or read `AGENTS2.md`.

## Decision criterion

The central missing input is a scale-sensitive estimate that survives removal of local line terms. Uniform boundedness of an unscaled finite difference, a bare perimeter lower bound, and existence of a fixed-lattice defect Gibbs state are useful but do not supply that estimate. A nonzero defect response also needs Gaussian calibration before it can be used to infer bulk interactions.

Detailed findings and review live in `msg/`; canonical conclusions will be indexed from `output/status.md`. Finite enumeration checks algebra and counterexamples, not scaling or thermodynamic theorems. Parent commits only the unit's named files, preserving concurrent work elsewhere.

## First batch decision

The foundational result is committed at `9a788db`: mandatory exponential bare-line suppression, normalized FK moment control, unique critical signed states, uniform decay of separated finite deformation responses, and two exact obstructions to an automatic bulk non-Gaussianity inference. The full derivations and review are indexed in [status](../output/status.md).

The useful response channel is narrower than generic signed bond covariance. Lacia constructed the exact opposite-bulge vector around an infinite straight line in [vector-response](../work/vector-response.md). The `bulk_bridge` worker then established its longitudinal transfer/spectral control in [line-spectral](../work/line-spectral.md). Independent vector and spectral reviews passed; the finite-volume correlation statement was clarified to retain centering for asymmetric approximants. Transverse scalar contamination is removed by an explicit symmetry, while same-representation operator mixing remains unresolved.

The next concrete estimate concerns the measure `rho` in `C(n)=integral lambda^n d rho(lambda)`: quantify its weight near `lambda=1`. The present proof gives positive total mass and no atom at 1, but no endpoint tail, power, or gap. A scale-sensitive response estimate must improve this precise missing input. A finite microscopic response, another positivity identity, or another Gaussian-null definition without a lower bound would not close the gap.

The separate bulk bridge keeps four smooth legs. The independent-dimer calculation shows why summing an energy response with two fused legs is insufficient even after Wick subtraction. No claim from the ongoing neighboring unit has been incorporated without adoption review, and its concurrent files remain outside this unit's commits.

## Quantitative continuation

The next research pass produced actual estimates beyond the initial qualitative spectral construction. The rate and planar-area batch is committed at `8c40632`.

* [Critical modulus](../work/critical-modulus.md): Newman's fixed-probe covariance inequality and the homogeneous infrared/MMS estimate give an inverse-distance bound in every deterministic background with \(|\kappa_e|\le\beta_c\). For the vector this yields \(C(n)=O(n^{-1})\), cumulative endpoint mass \(O(\varepsilon)\), and finite fractional inverse-gap moments below order one. The checked primary literature still leaves a polynomial upper bound for the three-dimensional wired one-arm probability open; it was not assumed to obtain the fixed-probe rate.
* [Even response](../work/even-response-bound.md): a spin-flip quotient and two separated conditional regions give the additional squared boundary modulus. The two-contact event at one bond is comparable to one boundary connection and cannot be counted as two independent arms.
* [Planar area](../work/planar-area-bound.md): pairing opposite interpolation parameters by a half-space gauge change gives \(F_N\le4\beta_cN^2m_c(r)+8\beta_cNr\), hence \(F_N=o(N^2)\). The perimeter lower bound remains; no perimeter upper bound follows.
* [Local energy](../work/vector-energy-bound.md): exact four-axis algebra fixes \(C(0)=\sinh^2(2\beta_c)/(2q^2)\). A local inverse-transfer estimate excludes a zero-eigenvalue contact atom and makes every \(C(n)\) strictly positive, with a uniform exponential lower envelope. A separate local Ising calibration shows that the available \(1/n\) upper control still permits logarithmic susceptibility divergence.
* [Line shift](../work/line-shift.md): translating a segment by one lattice step has zero exponential cost per length, and its endpoint extensions satisfy \(\sum_N\mathcal E_N=-\log q\). This positive summable sequence belongs to a changed background, not the original vector kernel. The real-coupling seam interpolation has a finite parameter-integrated susceptibility and a strictly negative pressure bounded by \(-2\beta_c^2\operatorname{sech}^2(6\beta_c)t(1-t)\). It is therefore not a cost-free family of geometric translations.

The finite proofs, literature interfaces, and new limit passages received targeted independent reviews. No old enumeration was rerun. The status document links the relevant review for each claim.

## Replica comparison stage

The remaining vector target is sharper than \(1/n\): first obtain a summable kernel, then investigate the displacement-scale \(n^{-4}\) behavior and operator matching. The [signed replica note](../work/signed-replica-response.md) gives an exact formula with two propagators on complementary agreement domains at doubled couplings. The proved comparison loses \((Z_{|\kappa|}/Z_\kappa)^2\); this factor grows exponentially for long defects. Removing it, while retaining the actual signed agreement law, is a concrete next estimate.

The ferromagnetic agreement-set FKG lattice condition fails on an explicitly embedded frustrated square, even within \(|\kappa|\le\beta_c\). That excludes one proof step, not the desired uniform two-propagator inequality. Useful further work must address the averaged random-domain law or retain its cancellations; dropping the domain restriction leaves a model at twice the critical coupling and cannot yield the required decay.

A distinct possible bridge is the relation between the shifted-segment endpoint measure and the centered vector measure. Their equality, low-energy domination, and width-uniform endpoint overlap are not proved. Neither the endpoint sum rule nor the softened-seam susceptibility may be substituted for a bound on the original vector. The bulk target still additionally needs four smooth legs and a nonvanishing interaction witness.

## Spatial folding decision

The growing partition-ratio loss is now bypassed for the actual straight vector. The proof committed at `4cb6612` folds the two spatial halves of the twist, gauges the right half, and obtains two identical ferromagnetic layers with arbitrary signed on-site couplings. The signs become a modular allocation field and preserve FKG. The [result](../work/replica-localization.md) is

\[
C(n)\le v^2[G_c(0,0,n)^2+G_c(0,1,n)^2]
\le2v^2K_{\rm IR}^2n^{-2}.
\]

Thus vector susceptibility is finite and its cumulative low-energy mass is \(O(\varepsilon^2)\), with all inverse-gap moments below order two finite. The same fold controls reflection-odd normal responses for arbitrary planar closed twist configurations. It neither proves the corresponding statement for every signed background nor restores transverse reflection positivity.

The competing investigations supplied useful restrictions. The [actual-state transverse witness](../work/transverse-cancellation.md) proves a negative reflection form even for a centered spin-even observable. The [transfer analysis](../work/vector-coboundary.md) proves that a finite translation has a nonvanishing correction and distinguishes a pathwise difference from a transfer Poisson equation. The [endpoint bridge](../work/segment-vector-bridge.md) retains a genuine line-changing kernel with a finite second inverse-gap moment; the original vector still needs control of its translated Perron-amplitude factor to inherit that endpoint.

The new finite-graph [product scan](covariance-product-check.md) tested the broader unresolved comparison, without rerunning the earlier raw-moment certification. No sampled violation was found, and an independent exact proof covers cactus graphs. These are side evidence for the broader graph question; the actual straight-line theorem is proved analytically by folding and does not depend on passing samples.

## Current mechanism

The next spectral endpoint is order two, equivalently \(\sum_n(n+1)C(n)<\infty\), followed by displacement-scale \(n^{-4}\) control and a shape Ward normalization. The correct folded probability law is now available. Useful further work should quantify its mixed-color correlations or allocation covariance, or control the dressing in the endpoint bridge, rather than return to the global partition-ratio estimate as if it were still necessary for the straight line.

The fold also gives a genuine fluctuation theorem. One scalar component is an increasing allocation observable and hence associated; [Newman's block theorem](../work/line-average-limit.md) gives its contact-normalized Gaussian law for every finite family of real Schwartz smears. The [all-order folded bound](../work/line-moment-bound.md) provides uniform exponential moments and all mixed moment convergence for that one component, separately for either axis. The subsequent [Hermite-space proof](../work/line-distribution-limit.md) establishes each scalar full \(\mathcal S'\) law and joint two-component tightness. A joint Gaussian law was not established at this stage; the later finite-bundle continuation below closes that question.

The [contact analysis](../work/vector-contact-response.md) identifies the exact local quadratic term and a bounded source remainder. The [local-noise theorem](../work/local-noise-obstruction.md) proves non-tightness for fixed single-slice probes, and the [longitudinal-filter theorem](../work/longitudinal-filter-obstruction.md) treats fixed linear improvements across slices. The later finite-word result below now classifies every fixed finite-range local observable. Renormalized Schwinger functionals, mesh-dependent constructions, and nonlocal dressing retain their own scope.

The Gaussian contact field is auxiliary and does not resolve the three-dimensional bulk target. A nonvanishing interaction witness and the original full convergence and conformal requirements remain outstanding.

## Response and transport continuation

The [smooth bulk-response bridge](../work/smooth-bulk-response.md) now retains four independent smooth external legs throughout a normalized lower comparison. A single flipped bulk bond measures a covariance decrease that bounds the negative fourth cumulant from below after multiplication by two propagator-smeared legs. Its full witness is nevertheless uniformly \(O(a^{4-4\Delta})\) and vanishes throughout the requested exponent interval. A diluted finite window has an explicit positive response term and a quadratic propagator error. The next bulk question is quantitative: lower-bound the collective term against that error, rather than infer non-Gaussianity from a bare or fused response.

The [allocation bridge](../work/smooth-bulk-allocation.md) supplies a second actual four-smooth-leg lower certificate in the ordinary bulk. Summing all six even/odd reflection partitions cancels the one-reflected connected terms. Allocation Doob increments, a pivot insertion, and FK association then bound the negative fourth cumulant below by conditional products of complementary two-source connector probabilities. The reveal past must be retained, and the right side contains no assumed bulk cumulant. A path witness proves only exponentially small positivity; the next estimate is collective critical connectivity at macroscopic separation. The twisted and ordinary-bulk modular fields are not compared by an unproved deficit monotonicity.

The [boundary-step theorem](../work/boundary-step-response.md) gives the full transverse profile variation \(2G_c(2r+1)\), a plane-summed susceptibility integrated along the actual step-softening path, and optimal allocation disagreement cost \(\sum_{r\le R}G_c(2r+1)=O(\log R)\). A uniform local-odds argument converts this to logarithmic relative entropy and polynomial affinity for the allocation slice marginals. This is new control of the translated geometry; its coarse-grained affinity cannot replace the physical-spin or Perron affinity in the earlier endpoint bridge.

The [planar follow-up](../work/planar-free-energy-fold.md) proves submodularity, rectangle concavity, and a positive strip pressure with zero limiting area density. It does not improve the growth order to perimeter or perimeter times logarithm. Exact tube and cactus examples now rule out replacing the folded spin or overlap correlations by those of an uncoupled half-graph uniformly over finite domains. The successful bulk-product estimate remains valid. A local endpoint FKG refinement supplies a strict constant but no extra power; the [allocation-deficit report](allocation-deficit.md) explains why the geometry between endpoints must enter any such improvement.

The completed contact and local-noise batch is committed at `0b2f289`. All new adopted inequalities have independent written reviews; earlier passed enumerations were not rerun. The full bulk target remains active.

## Prism continuation

The [finite-prism bound](../work/planar-prism-bound.md) resolves the earlier perimeter-times-logarithm question for planar patches. The key change is a valid normalized comparison to the **coupled** positive reference: allocation monotonicity gives \(S_h,T_h\ge T_+\), hence \(L_+-L_h\le M_+\). Cutting both identical layers along a finite prism makes the signed rungs gauge-trivial; restoring the cut edges is then bounded by the ordinary propagator across reflected endpoints. For area \(A\) and perimeter \(P\),

\[
F(S)\le\beta_cK_{\rm IR}P[3+\log(1+2A/P)].
\]

This proves \(O(N\log N)\) for square loops and logarithmic width control of the strip pressure. The exact pre-infrared bound keeps \(\sum_{r\le R}G_c(2r+1,1,0)\); its summability would give a strict perimeter upper bound. No such summability, counterterm identification, or continuum defect limit is assumed. The theorem received two independent written audits and a separate reconstruction by the research lead. The preceding half-graph counterexamples remain valid and explain why the coupled reference matters.

## Local and physical response

The [finite-word classification](../work/local-coboundary-obstruction.md) removes the remaining exception for arbitrary fixed multiple-slice operators. A local observable is either not an exact longitudinal difference up to a constant, one difference of such an observable, or at least two differences. Finite-energy word replacements give anti-concentration in the first two cases. In the third, the existing critical local-probe comparison gives displacement-smear variance \(O(a\log(2/a))\) and convergence to zero in every finite \(L^p\). More generally its intrinsic difference order \(m\) permits a nondegenerate pure-power line-field limit only at \(\Delta=m+1/2\), without asserting a limit there. Therefore an ordinary displacement field cannot arise from any fixed finite-range local function with only multiplicative normalization and deterministic additions.

The [physical-slice estimate](../work/physical-slice-response.md) meanwhile proves a new bound that keeps the spin orientations. Endpoint bond-energy covariance is comparable to the native vector covariance, so energy susceptibility is finite and the second inverse-gap question is equivalent in the two channels. A finite geometric source of length \(2N+1\) has full physical-slice Fisher information \(O(\log N)\). Finite-strip transfer, finite observed-set limits, and conditional-expectation exhaustion prove this without the still-unproved infinite-slice Markov property. Its Taylor remainder is not uniform in \(N\), so finite-amplitude or entire-line overlap remains open. The exact orientation-entropy decomposition prevents replacing that missing quantity by allocation affinity.

## Collective lower estimate

The [source-window theorem](../work/collective-response-transfer.md) proves an unconditional incident-star response lower bound, then contracts it with all four independent smooth legs. The collective term \(A\) has a polynomial lower estimate for a window touching one source and for some selected planar subwindow. After the explicit interaction error is accounted for, the guaranteed fourth-cumulant lower bound still vanishes. A stronger source-star lower bound was adopted from a neighboring unit with credit and an independent current proof; it also vanishes at the target normalization.

The [allocation block theorem](../work/allocation-collective-lower.md) gives a separate growing-block gain while retaining the even conditional correction. Its correlation budgets allow order \(a^{-1}\) pivots and yield a polynomial full-certificate lower bound for a repeated smooth profile. This does not imply a lower bound for the smaller two-neighbor connector certificate or improve the best source-star order. The next quantitative requirement is a nonvanishing critical-normalized lower bound, not merely finite or polynomial positivity.

The planar prism theorem is committed at `de05268`. The full original bulk target remains active and unresolved.

## Disorder composition and general geometry

The [composition theorem](../work/disorder-composition.md) applies classical positive multispin correlation inequalities to exact high-temperature cycle coordinates. It proves \(R_{\eta\theta}\ge R_\eta R_\theta\), subadditivity of \(F=-\log R\), reverse triangle bounds, and monotonicity in the unsigned coupling magnitudes. Consequently the cost of any finite change in any canonical \(|\kappa|\le\beta_c\) background is bounded in absolute value by the homogeneous critical cost of the changed flux. No inverse normalization of the original background appears.

The [nonplanar construction](../work/nonplanar-loop-bound.md) decomposes each Euler loop dyadically into coordinate-plane rectangles. Three coordinate-block swaps suffice at each node, and total perimeter at each level is at most four times the original length. Composition plus the planar prism estimate gives \(F(\mathcal L)=O(\ell\log^2\ell)\) for every finite closed lattice twist, including intersections and disconnected components. The geometry and finite-box gauge passage received independent reviews.

These results make finite geometric changes quantitatively comparable without restricting the background to a plane or straight line. They do not imply signed-background GKS, identify physical-state fidelity with a partition ratio, or determine the continuum line counterterm. Removing logarithms or controlling a renormalized shape limit remains separate work.

## Amplitude and collective information

The [growing-segment estimate](../work/finite-segment-amplitude.md) controls a finite amplitude beyond the earlier Fisher tangent. Allocation association gives convex order from a centered one-row energy sum to the two-row vector sum. The established all-order moments then yield an explicit conditional exponential remainder on the complete physical plane. For \(L_N\asymp\sqrt N\) and \(|\theta|L_N\le1/4\), symmetric entropy is at most \(6\theta^2I_N+15\theta^4L_N^4\). At \(\theta=t/L_N\), the limiting bound is \(15t^4\), with a positive affinity lower bound. The amplitude shrinks with segment length; unit-strength displacement and entire-line overlap remain unproved.

The [positive-packet theorem](../work/packet-amplification-budget.md) changes the bulk strategy more decisively. Even selecting the best auxiliary hub separately for every four-source tuple, every mass-conserving positive refinement of the pointwise hub seeds has standardized yield at most \(Ca\). The currently proved local-star response seed lies in this class even if the dilution error is set to zero. Improving that error or splitting the same source mass more finely cannot produce the missing positive limit. A new collective identity or stronger actual response input is necessary.

The allocation study clarifies what such an input would require. The odd conditional projection admits a dense Gram lower estimate, but its even correction can exceed the proposed gain in an exact finite tree. Another finite tree achieves substantial dense capture when that correction vanishes, so the earlier global sparse budget is not an algebraic necessity. A universal theorem using only a local squared-correlation row budget is equivalent, through literal pendant spins, to a positive-charge inverse-bubble inequality. These [finite-model results](../work/allocation-row-budget.md) do not prove a critical cubic lower bound. The subsequent localized-current theorem below resolves the physical two-current comparison; controlling its conditional occupation remains separate.

The disorder and nonplanar geometry batch is committed at `e4c3ca8`. The complete bulk objective remains active and unresolved.

## Localized current continuation

The [localized theorem](../work/current-localization.md) proves

\[
G_{ab}G_{cd}\,\mathbb P^{ab,cd}
(a,b,c,d,z\text{ in one component})
\ge\prod_{i\in\{a,b,c,d\}}G_{iz}.
\]

Switching changes the source sets to \(az,bcdz\). Adding \(az\) increases each connection from \(b,c,d\) to \(\{a,z\}\) by the classical source-monotonicity lemma. In both ensembles, the component of \(z\) contains one or three of the other three terminals. This parity identity converts the three marginal comparisons into the needed all-terminal comparison; pinned-spin GHS supplies the product lower bound. Independent proof audits and a primary-source check establish the theorem. The finite exact checks remain separately scoped evidence, rather than its proof.

For four nonnegative independent smooth legs, the new inequality sums over physical collision occupation. The fourth deficit equals twice the source-pair normalizer times the collision probability, so its resulting lower certificate has an explicit conditional-occupation divisor. This genuinely changes the identity available for collective amplification. It does not justify dropping that divisor, replacing it by an unconditioned bubble, or declaring a critical normalized lower bound. The source-weighted conditional occupation and its two-hub correlation are now concrete quantities to estimate.

The [two-hub follow-up](two-hub-switching.md) resolves their exact terminal-partition algebra. Subtracting a six-spin moment removes some disconnected contributions, leaving the physical all-connected mass plus two explicitly nonnegative partition masses. Rewriting the same identity through energy covariances and an auxiliary bond derivative retains the necessary source-path term. Sylvester's independently established sixth-Ursell sign bounds that derivative without assuming cumulant monotonicity. The proved infrared budget still loses the collective gain. A useful refinement must quantify the remaining partition cancellation or conditional occupation, rather than replace a negatively signed six-spin moment by its Wick upper bound.

The [variance-normalized occupation audit](hub-occupation-upper.md) makes that loss quantitative: using only the localized product seed and the established generic second-moment majorant produces a certificate at most \(CR^{-2}\) times the product of source standard deviations. This restriction concerns that chosen seed and majorant, not the actual fourth deficit or the stronger shifted-cumulant seed in the localization theorem.

The amplitude, packet-budget, and dense-allocation batch is committed at `f374f14`. Full-mesh convergence, all moments, non-Gaussianity, and conformal covariance of the prescribed bulk field remain unproved.

## Structured geometry continuation

The [fixed-surface theorem](../work/structured-loop-bound.md) proves \(F(\gamma)=O_K(\ell\log\ell)\) for every fine-grid cycle contained in an integer dilation of a fixed finite coordinate cubical \(2\)-complex. Face excursions are closed along their own square boundaries with total perimeter at most \(3\ell\). The residual consists of complete macroscopic edges and has length at most \(2\ell\); its dyadic depth is bounded by the fixed number of those edges. This removes the second logarithm without a homology assumption and uniformly over microscopic turns or repeated face crossings.

The three-plane and connector-plane subclasses have universal constants; a cube surface has coefficient \(9\). The geometry includes regular nonplanar smooth examples and survives a controlled number of plaquette changes. It does not cover a generic oblique space curve, and Hausdorff closeness alone is not a controlled filling. Independent geometry audits passed. The remaining unrestricted logarithm and the continuum line counterterm remain separate questions.

## Shifted source continuation

The [stronger localized seed](../work/shifted-current-seed.md) now proves a model-specific occupation theorem with all four probes fixed. For a radial nonincreasing first bump, cubic symmetry gives \(F_1\ge c\chi_Rw_1\), including the support edge. The exact shifted-deficit identity then forces conditional joining-component occupation at least \(c\chi_R\ge cR^{4/3}\) in every window containing that source. The ordinary bubble is at most \(CR\), so a bubble-sized divisor is unavailable in this actual critical geometry. In a source-containing window of \(O(R^3)\) sites, even the product certificate using the exact divisor has standardized size at most \(C/R\). The conditioned first endpoint has maximal atom and squared mass sum at most \(C/\chi_R\), without a premise about the deficit's limiting amplitude.

The source comparison \(Q(a,b,c,d)\ge G(a,z)Q(z,b,c,d)\) also supplies polynomial transport at criticality. Its normalized version retains a second correlation factor. Positive hierarchies starting only from repeated-label identities reproduce exactly the previously bounded hub envelope. These facts redirect the occupation route toward source-excluding windows or stronger genuinely separated seeds; they do not supply a nonzero normalized fourth cumulant.

## Endpoint diffusion continuation

The [endpoint theorem](../work/endpoint-diffusion.md) proves \(\|\pi_{i,R}\|_\infty\le C_\varepsilon R^{-3+\varepsilon}\) for each collision-conditioned source marginal, with all four smooth probes unchanged and no radial assumption. For each fixed \(0<\delta<1\), every ball of radius \(R^{1-\delta}\) has uniformly vanishing mass; maximum atom and collision probability have logarithmic exponent \(-3\). A positive interpolation, exact lattice sampling, and high-order smoothing turn the existing polynomial deficit lower bound into this actual marginal estimate. The [written review](endpoint-ballmass-review.md) passed its normalization and ordered limits. It does not exclude \(R/\log R\) concentration or supply a nonzero normalized deficit.

## Separator clearing continuation

The [mixed four-source clearing identity](../work/current-separator-clearing.md) expresses the expected deficit after vacuum-component removal as the original deficit times collision-component avoidance, with every source coefficient unchanged. Exponential mark clocks give an exact contact transform. For a full separating slab of \(\ell\) levels, disjoint from all sources, the remaining expected deficit is at most \(e^{-t\lambda\ell}\) times the original; rate \(1/\ell\) gives \(e^{-t}\). The [independent review](collision-clearing-review.md) passed the component normalization and separator argument. Its full transverse mark set grows during outer-box exhaustion, so compact source-excluding control and a positive critical deficit amplitude remain open.

The clearing identity also proves \(2\mathcal T_z=\sum_iF_iq_i-2\sum_{ij\mid k\ell}\mathbb E[\Delta_zC_{ij}\Delta_zC_{k\ell}]\), with nonnegative two-point loss products. Combined with the existing lower seed, the unnormalized local occupation mass \(2\mathcal T_z\) lies between \(\max_iF_iq_i\) and \(\sum_iF_iq_i\). This gives a factor-four characterization even in compact source-excluding windows; it does not bound that profile relative to the original deficit at growing scale. The remaining target can therefore be stated entirely through these shifted local spin cumulants.

The endpoint and clearing batch, including the separately scoped shell-transport limitation, is committed at `e9de6d2`.

## Cluster gluing continuation

The [gluing theorem](../work/two-hub-cluster-gluing.md) quantifies the remaining partition mass \(H\). Independent source clusters glue with a vacuum partition ratio at least one, while source restriction to a complement has a different ratio at most one. Their exact formulas yield a lower bound by the independent-cluster product minus the intersection probability. A source-path kernel and its nonnegative correlation-loss remainder make that error explicit. Its present infrared majorant does not improve the previous critical scale.

A six-distinct-mark tree has \(H=D=0\) with a positive covariance-product term. It excludes universal cancellation leaving only the bubble and bond response, even when source vertices are replaced by leaves. The actual critical cubic question still requires extra geometry. All these new statements received independent reviews; the finite exact tree check supplements the analytic identities.

## Signed energy comparison

The [finite comparison batch](energy-positive-class-review.md) proves coefficient-one energy covariance domination by the full positive-reference cross products for \(K_4\), all its subdivisions, and all graphs without a \(K_4\) minor, with articulation gluing. The proofs retain arbitrary inhomogeneous signed couplings. Cofacial Pfaffian reduction handles the minor-free class; a separate two-observable odds-ratio argument handles \(K_4\). Its exact polynomial certificate covers the continuous coupling domain, and an independent direct-spin reconstruction matched every coefficient hash. Subdivision uses conditional path regression and the full reference propagators, rather than an uncoupled substitution.

The forest-duplex overlap law reduces exactly to a ferromagnetic Ising model with \(\tanh K_e=\tanh^2J_e\), giving an arbitrary-rung-field bound by the uncoupled forest square. Cyclic halfgraphs need additional terms. An actual critical-coupling diamond chain rules out every uniform comparison to the same signed model's \(L^2+M^2\); it does not disprove the full positive-reference comparison. At this stage the homogeneous critical lattice and the entire softened-step path remained outside the positive finite classes; the clock continuation below resolves the full-reference comparison there.

## Physical slice decoupling

The [new slice theorem](../work/segment-slice-decoupling.md) closes the previous nonzero remainder at \(\theta=t/L_N\). Site reflection positivity localizes to every event of the complete physical plane and gives \(\mathbb E[F\vartheta F\mid\mathscr P]\ge\mathbb E[F\mid\mathscr P]^2\). This produces a direct lower affinity bound by the ratio of a half-source mean to its reflected second moment. The two normalized half-energy sums are associated and have covariance \(O(\log N/N)\); Hölder interpolation in their positive Hoeffding covariance measure controls their exponentials. The resulting plane law converges back in total variation and both entropies, with all physical orientations retained and no infinite-plane Markov premise.

The [determinant extension](../work/segment-moderate-amplitude.md) keeps the finite Gaussian comparison matrix's norm \(O(\log N/\sqrt N)\). It proves the same complete-plane convergence uniformly for \(|t_N|\le c\sqrt{\log(1/\overline r_N)}\), \(c<1/2\), where \(\overline r_N\asymp\log N/N\). The actual lattice amplitude therefore reaches order \(\sqrt{\log N/N}\). Both the fixed-amplitude theorem and this extension received independent written audits, including the determinant normalization and both entropy directions.

The entire Gibbs configuration has a nontrivial normal likelihood limit at fixed \(t\ne0\); if \(|t_N|\to\infty\) within the allowed interval, its total variation from the original state tends to one while the plane's tends to zero. This corollary follows from the associated energy-row CLT and a direct overlap estimate. It clarifies what the observed plane can detect and does not imply a Gaussian bulk spin field. Unit-strength displacement and the second inverse-gap endpoint remain unresolved.

The structured geometry and critical occupation batches are committed at `fcb9dd0` and `709cb13`; the signed-energy finite-class batch is committed at `1043946`. The original full bulk target remains active.

## Oblique reflection continuation

The [diagonal site fold](../work/diagonal-loop-bound.md) proves a one-logarithm upper bound for genuine oblique staircase sheets. Its hard-rung limit reproduces the positive cubic reference; a common layer-exchange involution permits the missing fixed-plane bonds to be restored at no upper-bound cost. The [rational polygon reduction](../work/reflection-polygon-bound.md) covers fixed embedded polygons with signed coordinate permutations of \((p,p,q)\) as side directions, without a common plane. [Ordered digitization transport](../work/digitization-transport.md) supplies a linear cost between fixed periodic conventions in arbitrary directions. The remaining absolute geometric question includes \((1,2,3)\)-type directions and generic smooth oblique curves. The proofs and their independent audits are committed at `b90514b`.

## Growing slab continuation

The [physical-slab theorem](../work/slab-shape-response.md) proves vanishing total variation, both entropies, and affinity deficit for thickness \(h_N=o(N/\log N)\) and the stated source interval of order \(\sqrt{\log N/N}\). At compact normalized amplitude, any \(h_N=o(N)\) is allowed. Its finite-strip two-boundary projection retains physical orientations and avoids an infinite-plane Markov assumption. A direct determinant estimate on the combined nonnegative profile improves the sufficient normalized constant to \(c<1/\sqrt2\); entropy interpolation preserves the natural slab window.

The [separated-profile result](separated-profile-response.md) controls the exact signed connected logarithm for unequal profiles. Increasing separation permits larger amplitudes, reaching literal unit-strength finite flips when the distance is exponential in their length. The slab theorem likewise controls observation of two such remote blocks uniformly in slab thickness. These are quantified remote finite-source results; a unit-strength deformation through the observed slab and the translated entire-line overlap remain unproved. The response batch is committed at `a72b2c9`.

## Hidden-terminal continuation

The [trace criterion](hidden-terminal-interface.md) proves the full-reference energy inequality when each hidden component is balanced and attaches to at most three probe terminals. General elimination produces a quartic term whose cancellation with the pair interaction must be retained. The cavity energy contraction \(\tanh|K_E|\) is comparable to the actual covariance, with a volume-independent cubic constant; its required spatial decay was open at this stage. Weak cubic examples disprove inherited odds domination, while an exact six-polynomial certificate excludes one symmetric hidden-hub family as a counterexample source.

The [four-replica interface](energy-four-replica-interface.md) makes two further routes concrete: grouped FK coefficient positivity for the coefficient-one bound, or a normalized connected-current phase bound giving coefficient two. Neither was established in that batch. A local Hadamard covariance calculation excludes an unrestricted monomial Ginibre argument without producing a counterexample to the Ising target. This audited batch is committed at `14dcbab`. The subsequent clock theorem resolves the normalized phase target and the coefficient-one inequality directly; the stronger grouped-coefficient positivity remains unproved and is no longer needed for this result.

## General clock comparison

The [signed energy product theorem](../work/signed-energy-product.md) proves on every finite free zero-field Ising graph, for arbitrary finite couplings with \(J_e\ge|\kappa_e|\),

\[
|\operatorname{Cov}_\kappa(\sigma_x\sigma_y,\sigma_u\sigma_v)|
\le G_J(x,u)G_J(y,v)+G_J(x,v)G_J(y,u).
\]

Probe vertices may repeat and probe pairs need not be interaction edges. The coefficient one is sharp. Two identical Ising replicas are exactly a four-state clock model. On a doubled eight-state covering, each parity sector turns products of character sums and differences into a square, with odd terms vanishing. Expanding the mixed \(J,\kappa\) interaction with coefficients \(J_e\pm\kappa_e\ge0\) gives normalized character domination. The two required clock characters reconstruct the energy covariance and the positive-reference crossing products with their exact factors.

The same comparison proves \(|U_4^\kappa|\le-U_4^J\), ferromagnetic monotonicity of the fourth deficit, and the normalized connected-current disorder-phase inequality. It passes to every canonical cubic field \(|\kappa_e|\le\beta_c\) through finite free boxes. The [clock review](clock-comparison-review.md), [complete theorem audit](signed-energy-product-review.md), and research-lead reconstruction all passed. No numerical premise enters. This batch, including the earlier interfaces and their scope corrections, is committed at `964120e`.

Two alternatives supplied useful boundary information. The [augmented-current calculation](current-phase-conditioning.md) shows why conditioning a current connectivity event does not preserve the tempting parity average. The [primary-source qualification](cjn-source-qualification.md) gives a seven-edge counterexample to a restricted-coloring intermediate assertion in a general-order Ursell-monotonicity proof. It does not negate that work's main theorem. The present fourth-order comparison is self-contained and does not depend on that assertion. The same-model propagator and uncoupled-halfgraph obstructions remain valid; neither is the full positive-reference theorem just proved.

The energy estimate now gives inverse-square separated shape interaction in every critical signed background, including full-strength changes. It also bounds the cavity contraction \(\tanh|K_E|\) through its established comparison with covariance. It is an upper comparison and does not itself give a positive critical-normalized bulk fourth cumulant.

## Unit and sparse shape continuation

The [unit-strength theorem](../work/unit-shift-localization.md) uses the general comparison along two disjoint reflected coupling paths, each staying in \([-\beta_c,\beta_c]\). The normalized connected logarithm is at most \(2\beta_c^2K_{\rm IR}^2L^2/D^2\). The physical two-boundary projection consequently gives complete-slab total variation \(O(L/D)\), affinity deficit \(O(L^2/D^2)\), and both entropies bounded by \(O(L^3/D^2)\). These estimates replace the earlier exponential separation requirement. A one-sided change has forward entropy \(O(L^2/D^2)\). Slab thickness is unrestricted; the source blocks must remain outside it.

The [transfer calculation](unit-transfer-localization.md) keeps the correct physical intertwiner and the source partition mean. Its normalized source spectral tail is \(O(L^2\varepsilon^2)\). A separate lower bound shows that squaring the same unit source would incur an exponential second-moment cost, so the admissible reflected interpolation is essential to the improvement. The [written covariance audit](unit-normalized-covariance-review.md) and operator review passed.

The [sparse-profile theorem](../work/sparse-shape-localization.md) also treats infinitely many unit-strength changes. For amplitudes \(0\le w_j^\pm\le1\) outside the slab, finiteness of

\[
\mathcal H(w^\pm,w^\pm)
=\sum_{i,j\ge1}\frac{w_i^\pm w_j^\pm}{(i+j)^2}
\]

implies absolute continuity of the canonical modified slab law. The proof gives an actual Cauchy bound on finite-source densities, rather than assuming an infinite product or inferring a density from weak convergence. For a one-sided change, the density is in \(L^2\) and its forward entropy is bounded by \(8\beta_c^2K_{\rm IR}^2\mathcal H\). Offsets \(D2^k\) give total variation \(O(D^{-1})\), even with infinitely many literal flips. Offsets \(D\lceil k(1+\log k)^p\rceil\), \(p>1/2\), also satisfy the criterion. The [independent Cauchy and limit audit](sparse-shape-localization-review.md) passed. No reverse-entropy or converse singularity assertion is made for infinite profiles. This response batch is committed at `0aabe08`.

## Admissible amplitude continuation

The [finite-amplitude slab theorem](../work/finite-amplitude-slab-response.md) applies the uniform energy comparison along the entire positive softening path. A central block has variance proportional to its length in every intermediate signed background; reflected exterior blocks contribute only a logarithmic connected ratio. Hellinger comparison gives

\[
\operatorname{TV}(P_{N,h,\theta},P_{0,h})
\le C\theta\sqrt{h+\log(2N)},\qquad 0\le\theta\le1.
\]

The upper and lower likelihood tails admit different bounds. Combining their explicit estimates gives vanishing of both relative entropies whenever \(N\theta_N^4[h_N+\log(2N)]\to0\). Thus at a single physical plane, total variation vanishes for \(\theta_N=o((\log N)^{-1/2})\), and both entropies vanish for \(\theta_N=o((N\log N)^{-1/4})\). The earlier two-sign determinant window remains valid separately; this enlarged window concerns admissible positive softening. The [path audit](admissible-slab-path-review.md) and [entropy audit](finite-strength-entropy-review.md) passed, including centering in the correct intermediate state. The batch is committed at `86c9348`.

At that stage, fixed nonzero-amplitude changes through the observed slab and entire-line translated Perron overlap remained open. The subsequent pressure and tilted-plane continuation below proves the second pressure derivative and a polynomial unit-strength plane affinity, while leaving a positive entire-line overlap unresolved.

## Relative source and component continuation

The [joint-source theorem](../work/joint-endpoint-geometry.md) proves the smooth convolution lower bound \(F_i\ge c_\varepsilon R^{-\varepsilon}\chi_Rw_i\), with all four original profiles retained. A positive polynomial reproducer handles support edges before the MMS comparison. Conditional endpoint bounds combine with separated-pair estimates to give full joint atom \(O(R^{-111/13+\varepsilon})\) and full relative-coordinate atom \(O(R^{-72/13+\varepsilon})\). Relative boxes of radius \(R^{8/13-\delta}\) have vanishing mass. The theorem also extends the source-containing occupation obstruction to every fixed smooth profile: occupation is at least \(c_\varepsilon R^{4/3-\varepsilon}\), and the standardized exact-divisor product certificate is at most \(C_\varepsilon R^{-1+\varepsilon}\). Its [independent review](joint-source-geometry-review.md) passed all exponents and the occupation addendum.

The [collision escape theorem](../work/collision-component-escape.md) combines vacuum clearing, a free-graph screening inequality, and the original source-star lower bound to prove

\[
\nu_{R,\mathrm{crit}}(K\not\subseteq\Lambda_L)
\le\min\{1,CR^4/L\}.
\]

Local partition observables give limits of fixed component-set atoms; the tail proves tightness and hence total-variation convergence to an actual critical law on finite connected sets. Fixed finite-hub occupations therefore converge as expectations. Fractional radius moments of order \(p<1\) are \(O(R^{4p})\), and truncating the clearing slab costs at most \(CR^4/L\). The [independent screen and limit audit](collision-component-escape-review.md) passed. These results do not prove tightness at radius proportional to \(R\), an infinite colored-current law, or a positive normalized fourth deficit. The current batch is committed at `0f157e1`.

## Generic patch obstruction

The [patch-composition theorem](../work/patch-composition-obstruction.md) settles a limitation of the current geometric method. For \([(XY^2Z^3)^N,Z^N]\), every decomposition into the controlled coordinate and diagonal patches has total perimeter \(\Omega(N\log N)\) and accumulated perimeter-logarithm price \(\Omega(N\log^2N)\). The existing dyadic upper construction matches these orders. Slice counting proves the estimate; a separate projection and area-formula argument confirms it. Fixed periodic digitization changes cost only \(O(N)\) and cannot remove the obstruction. The [review record](generic-oblique-obstruction.md) distinguishes this method price from actual free energy. The geometry batch is committed at `e84d0b0`.

## Current frontier

The next bulk input remains normalized control of the shifted fourth-deficit profile in a compact source-excluding window, or another actual response lower bound beyond the positive-packet budget. The clock theorem permits fourth-order monotonicity to be used independently of the qualified general-order source, but does not supply that scale estimate. The actual collision-component law now permits occupation and escape questions to be stated without an unproved event limit. Its present \(R^4/L\) tail is too weak for a window of radius proportional to \(R\).

At that stage, the second inverse-gap endpoint, a nonzero separated response amplitude, a properly renormalized shape Ward relation, and fixed-strength observed response remained open. The new continuation below strengthens several finite-strength estimates without settling the infinite-line overlap or Ward limit. Generic oblique one-logarithm free-energy control still needs an estimate beyond recombining the present patch library. Full-mesh bulk convergence, every Schwartz moment, the prescribed pure-power normalization, non-Gaussianity, and full Möbius covariance remain the original unresolved requirements.

## Line coupling continuation

The [line-equivalence theorem](../work/line-coupling-equivalence.md) now classifies complete Gibbs laws for arbitrary critically dominated backgrounds that differ only on one row of disjoint transverse bonds. Writing \(S=\sum_jd_j^2\) for the squared coupling difference, the laws are mutually absolutely continuous exactly when \(S<\infty\), and mutually singular otherwise. Each directional entropy and the negative logarithm of affinity are comparable to \(S\), with uniform model constants. The row-energy Fisher quadratic form is likewise equivalent to the \(\ell^2\) norm.

The upper estimate integrates the uniform inverse-square energy covariance along an admissible path. Its tail estimate makes finite-truncation densities Cauchy in \(L^1\); DLR uniqueness identifies the limit and reverse entropy gives mutual absolute continuity. For the converse, condition on a finite set of row endpoints of one parity. Their conditional Bernoulli fields differ by exactly the corresponding rung increments, and finite energy gives a uniform convexity lower bound. Affinity disintegration remains valid when the complementary marginals differ. The [independent review](line-coupling-equivalence-review.md), including a second conditional-measure check, passed the complete proof.

The complete-configuration detection scale for a length-\(N\) constant-amplitude segment is therefore exactly \(N^{-1/2}\), without a CLT. Infinitely many full-strength sparse flips give globally singular laws, while their complete physical-slab marginals can remain absolutely continuous and arbitrarily close by the previously proved sparse theorem. This distinction matters for any proposed defect-state overlap. The batch is committed at `4cb7417`.

## Pressure and plane continuation

The [softened-pressure theorem](../work/softened-pressure-regularity.md) proves \(p\in C^2([0,1])\), with one-sided endpoint derivatives, \(p''(t)=4\beta_c^2\chi(t)\), and continuous uniformly bounded positive susceptibility. Both the finite-width transfer pressures and the actual finite-segment pressures converge in \(C^2\). A uniform summable covariance tail prevents susceptibility from concentrating in the coupling parameter or escaping to large longitudinal separations; local uniqueness handles the joint coupling and domain limit. The former integrated bound is now the exact sum rule \(\int_0^1\chi(t)dt=a_\beta/\beta_c\).

The scalar energy CLT, every moment, and compact real Laplace transforms also converge uniformly over the whole softened interval. The [fluctuation proof](softened-energy-fluctuation.md) gives an explicit uniform block comparison and closes the outward endpoint Laplace interval by stochastic order and the already proved endpoint determinant bound. The [pressure and canonical review](softened-pressure-regularity-review.md) passed both derivative limits and the fluctuation interface. Full finite-source entropy and affinity rates are explicit gaps of \(p\); they concern the entire configuration, not a single physical slice.

The separate [tilted-plane theorem](../work/tilted-plane-response.md) gives \(I_N(\theta)\le4L_N\) at every \(\theta\in[0,1]\), where \(L_N=\beta_c^2[1+4\pi^2K_{\rm IR}^2/3+8K_{\rm IR}^2\log(2N)]\). A mixed partition function places amplitude \(s\) on one open half, \(t\) on the other, and \((s+t)/2\) at the center. Its normalized ratio equals finite-width plane affinity and gives the canonical bound

\[
\mathcal A(P_s,P_t)\ge e^{-L_N(t-s)^2/2},
\qquad
\operatorname{TV}(P_s,P_t)\le\sqrt{1-e^{-L_N(t-s)^2}}.
\]

At unit strength, complete-plane affinity is bounded below by a model constant times \(N^{-4\beta_c^2K_{\rm IR}^2}\). The [independent actual-file review](tilted-plane-fisher-review.md) passed the central-rung factor, all-amplitude admissibility, and inequality-only canonical passage. At that stage, a positive infinite-line overlap, a tilted growing-slab Fisher estimate, and a logarithmic relative-entropy bound remained separate questions. The later complete-slab continuation resolves the Fisher question. Neither projected Fisher control nor pressure curvature supplies the vector's second inverse-gap moment. The response batch and historical scope corrections are committed at `4b4ce64`.

## Periodic interaction continuation

The [periodic shape theorem](../work/periodic-shape-cost.md) uses the general comparison before replacing a shape by a sum of positive patch costs. For a finite admissible packet repeated along any lattice vector in a periodic background, its connected interaction with a disjoint packet set is bounded by the sum of exact crossing-product kernels \(A(r)\). Since \(A(r)=O(r^{-2})\), approximate additivity gives

\[
|\Phi_N-Np|\le Q_N,
\qquad Q_N=\sum_{r\ge1}\min(N,r)A(r)=O(\log N).
\]

For a straight unit-strength segment shift, the earlier zero pressure yields \(-\log H_N\le b(\sum_{r=1}^N1/r+1)\), \(b=8\beta_c^2K_{\rm IR}^2\). An independent endpoint calculation gives \(0<\mathcal E_N\le b/(N+1)^2\) and reproduces the logarithmic cost by summation. Thus the bare kink-pair ratio has a polynomial lower bound, without an infinitesimal displacement premise.

A finite Laurent-polynomial orbit reduction handles every fixed ribbon cell and leaves only a bounded endpoint correction. It gives \(F_N=N\tau+O(\log N)\) for fixed-width rational ribbons, including \([(XY^2Z^3)^N,Z^M]\) with fixed \(M\). The constants depend on width; the existing bound on its tension is still only \(\tau_M\le C\log^2(2+M)\). The [review record](oblique-interaction-response.md) includes the independent pressure check and the research-lead reconstruction of the entire packet, endpoint, and geometric argument. The batch is committed at `302253f`.

## Connected response continuation

The [clock-response theorem](../work/clock-response-comparison.md) supplies further normalized finite estimates. Its positive cavity numerator is a quadratic in \(\tanh J_e\), with nonnegative coefficients and the exact common denominator retained. This proves the sharp positive logarithmic derivative bound \(0\le\partial_e\log Q_J\le2[\coth J_e-G_J(e)]\), the signed response bound \(|\partial_eQ_\kappa|\le2[\coth J_e+G_J(e)]Q_J\), and the source-connected current mean bound \(\mathbb E(n_{1,e}+n_{2,e})\le2J_e\coth J_e\).

For every fixed number of extra local energy insertions, a character coefficient comparison and the cumulant partition formula preserve the two-propagator envelope of the energy covariance. Derivatives of \(Q_\kappa\) similarly retain \(Q_J\) as their envelope. Repeated edges have an improved local factor. These estimates keep all normalizations, but give no decay in the additional insertion positions and therefore no extensive-source summation or infinite-line analyticity conclusion.

The exact one-bond coordinate also gives

\[
Q_J-Q_{J^{e,0}}
\ge\frac{\operatorname{sech}^2J_e}{4}
\sum_{\{ij,kl\}}\Delta_e^-C_{ij}\,\Delta_e^-C_{kl}.
\]

Successive deletion produces a positive budget bounded by \(4\cosh^2\beta_c Q_J\), with every response evaluated in its depleted background. The [final synthesis audit](clock-response-comparison-review.md), separate derivative and deletion reviews, and research-lead reconstruction passed. No finite scan or broader Ursell premise was used. The batch is committed at `28274d3`.

## Logarithmic component continuation

The [component refinement](../work/critical-component-tightness.md) adopts and independently reconstructs the peer theorem \(n^2G_c(ne_1)/\log n\to\infty\). Its scalar proof uses the actual positive axial spectrum, the all-scale critical Duminil-Copin–Panis inequality, and the sliding infrared bound. The imported theorem and its exact critical scope were checked directly, with explicit attribution.

Substituting into the existing exact escape coefficient proves \(\nu_R(K\not\subseteq\Lambda_L)=o(R^4/[L\log^2R])\), uniformly in the allowed \(L\). The radius divided by \(R^4/\log^2R\) tends to zero in every fractional moment below one. Thus that explicit cutoff now suffices for vanishing escape and compact slab truncation error. It remains far larger than the source scale. The [review](critical-component-tightness-review.md) passed the input transfer, constants, and moments.

The accompanying [scalar envelope audit](exterior-occupation-envelope-review.md) records why the current transport and diffusion inequalities alone do not determine compact occupation: scale-independent examples satisfy all listed scalar constraints yet have linear and volume-order collar contact. They are not realized Ising or current laws. The research lead reconstructed this calculation and clarified the real-translation enlargement in its geometric upper bound. These records and the updated escape backlink are committed at `f93be4b`.

## Compact thermal continuation

The [thermal-shell theorem](../work/fourth-monotone-response.md) gives an actual relative four-point response outside all four source supports. A fixed physical cubical collar has \(O(R^3)\) edges, weakened from \(\beta_c\) to \(\beta_c-s\). Homogeneous subcritical sharpness and GHS control fully wired softened balls; conditioning the exterior FK graph handles arbitrary critical wiring. Keeping one source-pair covariance in the star lower bound cancels the normalization and gives

\[
0<\frac{Q_R(s)}{Q_R(0)}
\le\min\{1,CR^8e^{-\gamma R\mathfrak m(s)}\}.
\]

The positive homogeneous subcritical masses define a deterministic \(s_R\downarrow0\) for which this ratio is at most \(CR^{-4}\). The nonnegative shell response therefore integrates to at least \((1-CR^{-4})Q_R(0)\) over a vanishing interval. This avoids the prior source-window Hölder mechanism and its budget obstruction. The [independent written review](fourth-monotone-response-review.md) and research-lead primary-source check passed. No explicit power for \(s_R\), critical-endpoint derivative lower bound, or positive normalized fourth amplitude is claimed.

The [critical contact theorem](fourth-monotone-contact.md) then reweights intrinsic component activities and compares their complement partition ratios by GKS. Conditional on union support and edge parities, each active edge has mean total current multiplicity at most \(2\beta_c\coth\beta_c\). Jensen and the degree bound give, for the original critical component's collar occupation \(N_R\),

\[
\mathbb E_{\nu_{R,\mathrm{crit}}}e^{-A_c\kappa_RN_R}\le CR^{-4},
\quad
\nu_{R,\mathrm{crit}}\!\left(N_R\le\frac{2\log R}{A_c\kappa_R}\right)\le CR^{-2},
\quad A_c=6\beta_c\coth\beta_c.
\]

Here \(\kappa_R=-\log(1-s_R/\beta_c)\to0\). Finite-component multiplicities are removed before passing to the actual critical set law. A mark rate \(A_c\kappa_R/\log R\) consequently gives compact clearing limsup at most \(e^{-4t}\), with all original source coefficients unchanged. The [contact review](fourth-monotone-contact-review.md) and research-lead reconstruction passed the normalization and limits. This mass-dependent scale has no proved comparison with the deterministic linear scale \(R\). The thermal and contact batch is committed at `2e6a0e2`.

## Frontier after thermal continuation

The new finite and thermodynamic results remove several normalization and parameter-limit obstacles, while the original bulk fourth-amplitude lower bound remains missing. The compact thermal path now gives an actual near-critical relative loss; useful next work must quantify its weakening scale, move a large response to the critical endpoint, control the shifted-deficit profile beyond scalar transport, or prevent depletion from screening an extensive response. Fixed higher local derivative bounds alone do not provide that input.

For the defect, polynomial kink and physical-plane affinity bounds left a positive entire-line overlap and the second inverse-gap endpoint unresolved. A tilted growing-slab estimate, sharper projected entropy, and a renormalized shape Ward relation were the next directions. The continuation below resolves the first and adds growing-width response control. The full bulk law, every Schwartz moment, pure-power normalization, non-Gaussianity, and Möbius covariance remain the unchanged completion requirements. The preceding six batches are progress toward those requirements; they do not complete the research goal.

## Signed line continuity continuation

The [line-response theorem](../work/line-response-continuity.md) turns the fixed-order signed response bound into an operator modulus. Symmetry of the third cumulant permits the most separated two row indices to serve as probes; summing its diameter-square majorant over the third position gives an inverse-distance derivative bound. Intersecting this with the original inverse-square covariance tail gives

\[
\|\mathsf C(k')-\mathsf C(k)\|\le\omega(\|k'-k\|_\infty),
\qquad \omega(\delta)=O(\delta\log(e/\delta)).
\]

Finite-support interpolation, uniqueness, and the common summable envelope justify the infinite-profile passage. On the square-summable equivalence class, this proves the actual centered density \(\exp(X_d-\Psi_k(d))\), differentiable mean response, and uniform quadratic entropy and affinity errors. Vanishing sup norm, bounded square norm, and convergent Fisher variance give Gaussian score and likelihood limits even at varying nonstationary signed baselines. The one-sided admissible Laplace interval suffices by an interior exponential tilt; negative extrapolation is unnecessary. The resulting total-variation limit is \(2\Phi(\sqrt v/2)-1\).

For the homogeneous softened line, \(p''\) has the same logarithmic modulus and the second-order Taylor remainder is \(O(|h|^3\log(e/|h|))\). No third derivative or general all-score-moment statement is inferred. The [independent review](line-response-continuity-review.md) passed every operator, density, probability, and pressure interface. The batch, including earlier theorem pointers, is committed at `a4092e8`.

## Spatial energy continuation

The [positive three-energy theorem](../work/spatial-energy-response.md) retains all six endpoint slots and proves the coefficient-one sum of eight connected Gaussian matchings. Its proof differentiates the exact two-character identity at a nonnegative background, uses positive character monotonicity, and then applies the energy covariance envelope. The resulting three-propagator cycle is absolutely summable over two transverse-row indices, with exact scalar sum \(\pi^2+1\). This gives a Lipschitz covariance-operator bound for nonnegative row profiles.

An exact positive cycle shows why two energy-covariance factors would decay too fast, and establishes sharpness of the coefficient one. The [signed unicyclic proof](signed-cycle-three-energy.md) controls the frustrated denominator by routing and a scalar convexity inequality. Repeated probes also satisfy the same bound on every signed graph. The general signed multicyclic theorem remains open: a frustrated triangle disproves the stronger derivative-comparison shortcut, although it does not disprove the final cycle envelope. The [spatial review](spatial-energy-response-review.md), [signed-cycle review](signed-cycle-three-energy-review.md), reciprocal analytic checks, and research-lead reconstruction passed. This batch is committed at `6764e1f`.

## Complete slab continuation

The [tilted slab theorem](../work/tilted-slab-response.md) resolves the actual complete-slab Fisher question:

\[
I_{N,h}(\theta)\le C[h+\log(2N)],
\qquad 0\le\theta\le1.
\]

At the right boundary, shorten the source to the segment centered there. Its conditional right-source mean is the same function as in the actual law. The missing far-left source has a small projected chi-square density cost, obtained by reflecting it outside the short segment. Allocation stochastic order, the homogeneous fourth moment, and an inward-tilt endpoint patch give the required finite-source fourth moment. Cauchy–Schwarz transfers the reference logarithmic variance at additive cost \(O(h)\). The finite-observation passage uses this moment only after transverse exhaustion and preserves all physical spin orientations.

For arbitrary baseline amplitudes, total variation vanishes when \(d_N^2[h_N+\log(2N)]\to0\). Orienting nearby endpoints so that the doubled source is admissible and applying the existing likelihood-tail lemma gives vanishing of both entropies under \(Nd_N^4[h_N+\log(2N)]\to0\). This retains the entropy length factor. The exact [swap-factor identity](tilted-slab-swap-factor.md) still isolates an unresolved exterior-orientation affinity for unrestricted finite amplitude; Fisher integration alone does not control its negative logarithm. The [full canonical review](tilted-slab-gluing.md#final-canonical-review), [variance review](tilted-slab-variance-review.md), [entropy review](tilted-slab-entropy-review.md), and research-lead reconstruction passed. The batch and historical scope corrections are committed at `4dd392c`.

## Growing ribbon continuation

The [growing-ribbon theorem](../work/growing-ribbon-response.md) uses the actual bottom and top row changes of a commutator sheet. Linear independence of its two rational displacement vectors gives a uniform separation bound. After the row masks are disjoint, the full-strength signed interpolation stays admissible and its mixed covariance sum yields

\[
|\Delta_M^2F_{N,M}|
\le C\min\{N/(M+1),N^2/(M+1)^2\}.
\]

Small widths are handled directly by finite energy. The nonnegative global free-energy bound and a discrete Taylor estimate then give \(|\Delta_MF_{N,M}|=O(\sqrt N\log N)\) at bounded aspect ratio and \(|\Delta\tau_M|=O(\log M/\sqrt M)\to0\). These statements include the generic direction \((1,2,3)\), allow microscopic overlap of the filling, and assume neither width concavity nor rotated reflection. The force bound is not summable; the absolute loop bound and current tension upper bound are unchanged. The [independent complete review](growing-ribbon-response-review.md) and research-lead reconstruction passed. The batch is committed at `dff96c7`.

## Four-charge flow continuation

The [four-charge theorem](../work/four-charge-flow.md) identifies the entire joined two-current total-count array with a positive mod-four directed flow. The equality is coefficientwise at each labeled edge-copy multigraph and retains the original independent disjoint source weights and rare-event normalizer. Its nonzero-residue source component is a skeleton inside the actual filled component. Independent Bernoulli decoration on zero residues recovers the full finite support, including attached vacuum components; conditioning on the final filled set changes that independence. The existing total-variation limit of finite component sets lifts through their intrinsic kernel to a critical internal-flow law.

The [source-flow screen](clock-flow-screening.md) subtracts the exact full vacuum degree before bounding the interior contribution. It multiplies the sharp positive logarithmic derivative coefficient by the active source-edge probability. Combining this event with the occupation comparison and retained-pair stars gives inverse-square remote response and uniform per-bond vanishing beyond \(R^2/\log R\). It does not give a sum over an unrestricted three-dimensional region.

Erasing a prescribed all-two residue cycle preserves the charge constraint and costs \(\prod_e\tanh^2J_e\), uniformly under source conditioning. The exact square-lattice threshold, verified in the primary source, and plane comparison make its cubic cycle-count factor strictly below one. Consequently such cycles inside the actual charged skeleton have global length \(O(\log R)\) outside an event of probability \(O(R^{-1})\). Odd-residue excursions remain. A reflected two-arm calibration shows why absence of source-free skeleton bridges does not supply a universal square-root screen. The separate [flow audit](clock-flow-screening-review.md) and [research-lead full synthesis audit](four-charge-flow-review.md) passed; the latter explicitly records its authorship and the uncompleted earlier child-review request. This batch is committed at `41bfecb`.

## Critical endpoint continuation

The [endpoint transport](critical-shell-response.md) expresses a finite-window fourth deficit as \(P(z)/H(z)^2\) under common tangent scaling, with nonnegative polynomial coefficients and source-free \(H\). The coefficient laws give the exact identity

\[
\log(Q_0/Q_\tau)
=\tau\delta_W+2\mathcal B_W(\tau)-\mathcal B_P(\tau),
\qquad \mathcal B_W,\mathcal B_P\ge0.
\]

Here \(\delta_W\) is the original endpoint tangent response. The correction is an exactly defined vacuum fluctuation quantity. Its variance is a sum of actual energy covariances, with shell envelope \(CR^4\). The published mass staircase is capped so that \(s_R\ge c/R\); inserting only its guaranteed logarithmic loss and this quadratic allowance makes the explicit lower certificate eventually zero. That statement gives no upper bound on the true response or exact cost and does not exclude another weakening scale.

A finite four-cycle attains equality with the full factor-two correction. Other finite cubic examples exhibit both signs of physical-coupling curvature, so a universal curvature shortcut cannot remove the correction. The [independent actual-file review](critical-shell-response-review.md) and research-lead reconstruction passed all identities, constants, limits, and scope qualifications. This batch is committed at `49f81c7`.

## Frontier after the first spatial continuation

The bulk frontier is a scale estimate that turns relative thermal loss into a positive critically normalized fourth amplitude. The exact endpoint identity narrows one route to its vacuum correction or compensating numerator gap; the current \(CR^4\) allowance does not do this. The actual flow law permits response and excursion questions to be asked on the correct charged geometry, but odd-residue cycles, extensive response summation, source-scale tightness, and the shifted-deficit profile in a compact source-excluding window remain uncontrolled.

For the defect, the signed cycle bound beyond the unicyclic case, unrestricted thick-slab logarithmic affinity, sharper projected entropy, positive entire-line overlap, and the second inverse-gap endpoint remain distinct next estimates. The vanishing ribbon force is useful shape information but is not a continuum Ward identity or a one-logarithm absolute bound for generic loops. The six new batches prove the stated finite and thermodynamic advances; full-mesh bulk convergence, every Schwartz moment, the prescribed pure-power normalization, non-Gaussianity, and full Möbius covariance remain open.

## Signed multicyclic calibration

The [two-hub theorem](signed-two-hub-three-energy.md) proves the pointwise Gaussian triangle for arbitrary signed internally disjoint paths between two hubs. Conditioning on the hub product separates the three probe allocations; a single routing controls the two-on-one-path case, and the all-on-one-path case reduces exactly to the previous signed cycle theorem. The research lead reconstructed the complete argument independently.

The [cube-family theorem](cube-rung-three-energy.md) treats two positive square layers and rung tangents \((h,h,h,-h)\), with independent common layer and rung magnitudes. Layer tracing gives all three distinct-rung cumulant classes and the exact positive triangle. One positive-orthant substitution reduces the full continuous parameter domain to 79 nonnegative integer coefficients. The retained checker was executed once by its author, with its exact output and execution hashes preserved. The [independent review](cube-rung-three-energy-review.md) and research-lead reconstruction checked the formulas, transform, coefficient table, and metadata without rerunning the calculation. These are positive family theorems, not counterexamples or a general signed triangle proof. The batch is committed at `43b6cf2`.

## Signed summability and third pressure derivative

The main [signed row theorem](../work/signed-spatial-third-response.md) closes double summability through a different route. For a finite positive reference, a small \(\ell^2\) outward row perturbation preserves the inverse-distance propagator: the elementary kernel inequality makes its finite maximum satisfy a scalar Riccati bound. The signed energy comparison then gives a uniform real score variance, including at saturated signed baselines. Centering its characteristic function produces a complex disk with a nonzero partition denominator.

The real-axis covariance still decays as inverse square. A fourth-order centered differentiation formula and Cauchy's estimate therefore give

\[
\|(T(i,j,k))_k\|_2\le C(1+|i-j|)^{-8/5},
\qquad
\sum_{\max(|j-i|,|k-i|)>R}|T(i,j,k)|\le CR^{-1/10}.
\]

The second estimate uses symmetry on dyadic annuli. It implies a Lipschitz row covariance operator in every admissible signed background, with no interior-coupling restriction. Finite-row interpolation identifies the susceptibility derivative, and the uniform tail justifies both transverse and actual finite-segment passages. Thus \(p'''(t)=8\beta_c^3\sum_{j,k}T_t(0,j,k)\), continuously through one-sided endpoints, and both natural pressure approximations converge in \(C^3\).

The same real variance bound gives a fixed exponential neighborhood for every centered finite row score and every \(L^p\) bound for square-summable scores. In particular, centered block fourth moments are bounded by a constant times length squared uniformly before any transverse limit. The previous Gaussian score and log-likelihood limits consequently hold in every polynomial moment under both admissible laws. This does not prove every power of the likelihood ratio, an enhanced infinite-line Gibbs state, a fourth pressure derivative, or analyticity. The [core and moment review](signed-spatial-third-response-review.md), [pressure interface review](signed-row-pressure-review.md), and research-lead reconstruction passed. The batch and earlier theorem pointers are committed at `fb5034f`.

## Unrestricted slab affinity

The [slab-affinity theorem](../work/slab-affinity-response.md) proves

\[
-\log\mathcal A(P_{N,h,s},P_{N,h,t})
\le C(t-s)^2[h+\log(2N)]
\]

throughout the admissible parameter square. Positive transfer compares the actual slab with a physical mixed model having the same central amplitude as an anchor law. Contiguous-source length increments converge to the finite-width pressure with inverse-length error. Its convexity cancels the otherwise linear central-source cost. An admissible central second moment and two Cauchy–Schwarz inequalities transfer affinity back to the actual target. The prior Fisher estimate is used only for small distances and to absorb a bounded remainder.

The new signed-row fourth moment then makes the entire Fisher and affinity argument uniform already at finite transverse width, with an explicitly replaced moment constant. The exact finite-strip factorization consequently bounds the affinity for exchanging the two exterior amplitudes by the same quadratic scale. Only its inequality passes to the canonical slab; no infinite-boundary factorization is asserted. At unit strength and fixed thickness, physical affinity has a polynomial lower bound in segment length. The entropy length factor and positive entire-line overlap remain unresolved. The [canonical and interface audit](slab-affinity-reference.md), [written extension review](slab-affinity-extension-review.md), and research-lead reconstruction passed all original and added equations. The batch and historical scope updates are committed at `492e2ad`.

## Rational line counterterm

The [rational-line theorem](ribbon-mixed-response.md) identifies periodic finite-source pressure with the integral of its actual local mean along the fully periodic softening path. This relates the ribbon width increment to an isolated-line insertion. Local canonical continuity and the uniform packet remainder pass to a single half-sheet; sublinear strip tension then forces the generic translation pressure to zero. Finite translation ratios have two-sided polynomial bounds, without importing the axial reflection sign or spectrum.

Replacing a microscopic longitudinal word by another with the same displacement changes both ribbon boundaries. Their interaction per period is \(O(M^{-1})\), while the two isolated limits are gauge-equivalent. Hence the tension difference converges to a line constant independent of the transverse direction, with error \(O(m_c(cM-O(1))+M^{-1})\). Successive replacements obey a cocycle law. This supplies an actual lattice counterterm without proving rotational continuum invariance.

The [adjacent-response note](ribbon-adjacent-response.md) separately gives an admissible multiplicative interpolation for overlapping full-flip masks, retaining its contact term and the physical missing corner. The [scalar Hessian example](ribbon-hessian-obstruction.md) shows that the existing pure and mixed curvature bounds, even with stronger scalar concavity and endpoint remainders, permit \(\tau_M\asymp\log^2M\). The [word review](ribbon-word-response-review.md), [geometric review](ribbon-geometric-response-review.md), and research-lead reconstruction passed. This batch is committed at `bcd2c82`.

## Odd-current spatial reduction

The [parity theorem](../work/residue-parity-response.md) writes the residue as \(r=b+2a\). Contracting the odd graph gives an exact Ising high-temperature law at tangent \(t_e^2\), with zero or two quotient sources. That quotient can have unbounded degree, so its small edge weights alone give no uniform subcriticality claim.

Instead, before joining is imposed, the sourced-plus-vacuum total-current support conditional on \(b\) is a vacuum FK-Ising law with odd edges forced open and complement tangent \(t_e^2\). Reveal the complete clusters of nearby odd-edge vertices. On the event that the target component stays far from its own odd graph, it avoids those revealed clusters; the remaining local domain has free holes and no odd edge. A subcritical wired-boundary path estimate applies in the original cubic geometry. Dividing by the exact joining probability costs at most \(CR^3\), through separate retained-pair source-star cancellations.

After the critical internal-record passage and a union bound,

\[
\nu_R(K\not\subseteq\mathcal N_{A\log R}(\mathcal B_K))\le C/R.
\]

Here \(\mathcal B_K\) contains all odd-edge vertices in \(K\), including attached vacuum odd components. Their source-scale Hausdorff distance tends to zero in probability, so either set shares any existing subsequential random-closed-set limit of the other. A long chain of nearby odd components remains possible; tightness, even-path arclength control, and a smaller full radius exponent do not follow. The [full parity and canonical review](residue-parity-response-review.md) and research-lead reconstruction passed. This batch is committed at `5abfb28`.

## Skeleton cancellation and clearing

The [localized response theorem](../work/critical-response-localization.md) conditions the charged residue law on its complete source-skeleton record. Its exterior is exactly a vacuum flow on the induced complement. The entropy chain rule cancels that exterior contribution from the endpoint transport and leaves the vacuum deletion entropy minus the nonnegative skeleton entropy. An explicit upper bound for the deletion cost is its original mean residue-degree loss; a quadratic alternative uses losses of two-point crossing products. No monotonicity of energy covariance is assumed.

This is a concrete improvement: arbitrarily many bridge-attached vacuum plaquettes contribute to the previous global cost but cancel from the localized one. On the retained finite induced cubic example, the old certificate vanishes while the localized certificate gives the exact response. In the homogeneous critical model, a useful macroscopic bound for the remaining skeleton deletion cost is still missing.

The same factorization gives \(\mathbb E_{\rm crit}e^{-\tau T_W^{\rm sk}}\le Q_\tau/Q_0\), with \(T_W^{\rm sk}\le6|K_{\rm sk}\cap V(W)|\). The thermal staircase therefore forces compact contact of the charged skeleton itself, excluding zero-residue decorations. There is also an exact residue-vacuum clearing protocol whose averaged remaining Ising deficit equals this skeleton's mark-avoidance transform. Per-site rates \(6\tau_R\) and \(6\tau_R/\log R\) give respectively a vanishing relative deficit and the upper limit \(e^{-4t}\), with the original four smooth profiles retained. These are fixed-scale free-box limits; no infinite exterior-flow record is constructed. The [non-author full review](critical-response-localization-review.md) and research-lead reconstruction passed, with its final unused-symbol removal recorded by exact hash comparison. This batch is committed at `c138764`.

## Frontier after the third-response continuation

The bulk question is now a quantitative bound on the original charged-skeleton deletion cost, further source-entropy compensation, or another lower estimate that survives critical field normalization. The logarithmic parity reduction isolates long chains of odd components as the remaining spatial problem. Compact skeleton contact is an actual relative response, but its mass-dependent scale and the unknown fourth amplitude still prevent a non-Gaussian limit theorem.

For the defect, the stronger pointwise signed Gaussian triangle, fourth and higher pressure regularity, sharper projected relative entropy, positive entire-line overlap, and the second inverse-gap endpoint remain separate questions. The generic line counterterm identifies microscopic word dependence without proving rotational isotropy, a sharper absolute ribbon bound, or a displacement Ward identity. Full-mesh bulk convergence, all Schwartz moments, pure-power normalization, non-Gaussianity, and full Möbius covariance remain the unchanged completion requirements.

## Weighted response and Hölder continuation

The [weighted line theorem](../work/weighted-line-response.md) replaces a norm-only outward reference by one sensitive to the coefficient distribution. On doubled row endpoints, set \(P=\sqrt{|d|}G_c\sqrt{|d|}\) and let \(S\) swap the endpoints of each bond. The finite positive reference satisfies \(P_s'\le P_sSP_s\) entrywise. Cooperative comparison with \(P_0(I-sSP_0)^{-1}\) controls its Hilbert–Schmidt norm; no semidefinite ordering is inferred. The resulting centered score obeys

\[
\log\mathbb E e^{\lambda X_d}
\le\frac{\|P\|_{\rm HS}^2\lambda^2}{4(1-|\lambda|\|P\|_{\rm op})},
\qquad |\lambda|\|P\|_{\rm op}<1.
\]

The operator norm is at most \(C\|d\|_\infty[1+\log(\|d\|_2/\|d\|_\infty)]\), and hence vanishes for diffuse bounded-square-mass arrays. A finite-head and small-tail decomposition gives all real exponential moments for each fixed square-summable score.

The companion [analytic derivation](weighted-row-analytic-response.md) uses the weighted scalar potential \(a(d)=\sup_i\sum_j|d_j|/(1+|i-j|)\). The earlier third-response proof inherits any finite positive reference with the same row propagator bound. It therefore gives the uniform quadratic log-moment error \(C|\lambda|^3\|d\|_\infty\|d\|_2^2\) over an interval growing like \(1/a(d)\). For diffuse bounded-square-mass directions whose variance converges to \(v\), this removes the inward-direction restriction from the Gaussian theorem and gives locally uniform entire moment generating functions. When \(v>0\), it also proves moderate deviations for \(b_N\to\infty\) with \(b_Na(d_N)\to0\). For admissible alternatives it identifies every real likelihood power and both finite positive-order Rényi limits \(\alpha v/2\). No infinite enhanced-line Gibbs state is used.

The [Hölder addendum](signed-third-response-holder.md) gives another response gain. The local fourth-cumulant diameter bound, summed over one position, controls a fixed third cumulant's profile change by \(C\delta/(1+\operatorname{diam})\). Balancing the \(O(\delta R)\) partial sum with the established \(R^{-1/10}\) tail gives exponent \(1/11\). Thus \(p\in C^{3,1/11}\), both approximations have the same modulus, and they converge in \(C^{3,\gamma}\) for every \(\gamma<1/11\). No fourth derivative, endpoint Hölder-norm convergence, or pressure analyticity is asserted. The [canonical probability review](weighted-line-response-review.md), [analytic review](weighted-row-analytic-response-review.md), [Hölder source and canonical review](signed-third-response-holder-review.md), and full research-lead reconstructions passed. This batch is committed at `6bff99e`.

## Nonstationary energy-field continuation

The [inhomogeneous row theorem](inhomogeneous-row-limit.md) treats deterministic signed backgrounds that may vary at every scale, including off-row couplings. Define the centered field \(\mathsf Z_N=N^{-1/2}\sum_i(E_i-\mu_NE_i)\delta_{i/N}\) and the signed susceptibility measure \(\rho_N=N^{-1}\sum_i(\sum_jC_N(i,j))\delta_{i/N}\). Symmetric covariance localization has error \(O(N^{-1})\) for every pair of Schwartz tests. Vague limits of \(\rho_N\) have a density bounded above and below by positive constants; positivity comes from quadratic-form coercivity, not positivity of the finite row sums.

The fields are tight in a fixed Hermite Hilbert space. Every vague susceptibility limit \(a(x)dx\) gives the white-noise law with covariance \(\int a fg\), and the full field sequence converges if and only if its susceptibility measures do. Weighted score estimates pass every mixed Schwartz moment, every joint complex Laplace transform on compact sets, and every finite Hilbert-norm moment. The theorem does not realize all candidate intensities, identify the two-component vector process, or describe the three-dimensional bulk spin law. Two full-file reviews and the research-lead reconstruction passed; the [written audit](inhomogeneous-row-limit-review.md) records them. This batch is committed at `ae24a11`.

## Even-component cardinality continuation

The [even-current theorem](../work/even-current-component.md) improves geometric proximity to actual component size. Conditional on total parity before joining, every occupied even edge has full conditional opening probability at most \(1-\operatorname{sech}(2\beta_c)\). An exact orthant-averaged Pólya unit flow, combined with the primary infrared sum rule in its checked single-count Hamiltonian normalization, gives \(\beta_c\le95/288\). Therefore the even support is dominated by Bernoulli \(3/16\) on the original cubic lattice. Contracted odd-graph degrees play no role in this domination.

A root-six, later-five branching exploration gives tail \(2e^{-n/500}\). Dividing by the exact four-source joining probability retains its \(CR^3\) cost. The critical internal-record passage and the existing radius screen then show

\[
\nu_R\!\left(\max_{z\in K}|C_{\rm ev}(z)|\le\lceil10000\log R\rceil\right)
\ge1-C/R.
\]

After these even components are contracted, each vertex of the remaining odd-edge multigraph represents \(O(\log R)\) original vertices and has degree \(O(\log R)\) on the same event, including loops and parallel edges. Actual even bridges and simple-path overhead are logarithmic. Assigning each even component to one of its odd vertices loses only one logarithm in occupation, improving compact odd contact to \(c/\kappa_R\). The total number of contracted vertices and the number and geometry of odd steps remain uncontrolled; no source-scale tightness follows. The [full review](even-current-component-review.md), research-lead reconstruction, and separate primary-source check passed. This batch is committed at `7be1f4f`.

## Neutral branch and terminal-core continuation

The [pruning theorem](../work/source-core-pruning.md) keeps the exact source normalization while removing a neutral branch at a deterministic attachment. Its complete-record probability divided by the matching vacuum probability is \(Q_{G\setminus B}/Q_G\le1\). Revealing the branches containing prescribed vertices gives disjoint records, hence inclusion-moment domination without a four-point rarity cost. The zero-charge flow/current coupling and the credited diagonal free-graph screen yield \(G_c(a,z)^2\) occupation and an inverse-linear radius tail. Averaging the uniform estimate over the original sampled source tuple shows that neutral branches at its four endpoints disappear at source scale.

Pruning all neutral pendant blocks has a different exterior: vacuum residue flow on the edge-deleted graph conditioned not to connect distinct retained core vertices. Its exact entropy chain rule is valid, but an induced 44-vertex uniform-coupling cubic graph makes this exterior's mean degree exceed the full vacuum mean. A second induced cubic family fixes the four sources and places an admissible neutral cycle at a root; a complete record becomes more likely than in vacuum after conditioning that root to belong to the source skeleton or terminal core. The record includes zero-edge conditions, so the example does not refute every conditional inclusion, moment, radius, or constant-factor estimate.

These results rule out two specified pointwise substitutions while leaving useful averaged compensation and homogeneous critical geometry open. They do not give a positive normalized fourth amplitude. The [complete four-manuscript review](source-core-pruning-review.md), a separate factorization/counterexample check, and research-lead reconstruction passed. The diagonal current screen was also read at its full free-graph and reflected interfaces. This batch is committed at `6da6a94`.

## Mixed-slab entropy continuation

The [physical mixed-slab theorem](../work/mixed-slab-entropy.md) gives a genuine finite-strength entropy result, with its direction retained. If the left and right exterior amplitudes are \(s,t\) and the entire central amplitude is \((s+t)/2\), its slab law \(Q_{s,t}\) satisfies

\[
D_2(Q_{s,t}\Vert P_s),\quad D_2(Q_{s,t}\Vert P_t)
\le16\beta_c\max(s,t)h+L_{N-h}(t-s)^2.
\]

The boundary half-weights are essential. Squaring the mixed density and dividing by a uniform endpoint leaves the admissible central kernel \(T_t\), rather than an extrapolated amplitude. Self-adjointness moves its power onto the controlled boundary vector and cancels the remaining inverse factor. The estimate holds at finite width and passes by finite observations to the canonical slab, for every \(h<N\).

A central slab-measurable tilt and the variational inequality \(D(R\Vert P)\le2D(R\Vert Q)+D_2(Q\Vert P)\) extend the outgoing entropy estimate to any admissible central amplitude. This includes literal one-sided unit-strength sources. Both exterior-swap entropies are also bounded. The thickness cost is not claimed quadratic in \(t-s\), and no endpoint-to-endpoint entropy estimate follows from an entropy triangle inequality.

The [conditional-susceptibility identity](slab-entropy-transfer.md) retains the hidden variance transported to a different observed law. An exact finite-strip identity equivalently leaves the reverse divergences from the endpoints to the mixed state. Those are still missing, so the old endpoint entropy window's factor \(N\) is unchanged. The [independent source and canonical review](slab-entropy-score.md#final-canonical-review), second [written review](mixed-slab-entropy-review.md), and research-lead reconstruction passed. This batch is committed at `5ed1562`.

## Uniform transverse continuation

The [ribbon comparison](ribbon-width-comparison.md) treats the full transverse lattice quotient for a fixed longitudinal word. A balanced digital connector stays within a fixed tube of its straight segment; the swept sheet therefore has separation controlled by \(\delta_v(d)\), uniformly even when the longitudinal component is large. This gives a direct band-to-half-sheet pressure comparison through the critical boundary modulus. Isolated translation pressure is zero for every integer shift, including nonprimitive torsion phases.

Actual changes of the two opposite boundaries also give a mixed pressure bound \(C_P|u|_1|z|_1/(1+\delta_v(d))\) with an explicit separation threshold. The source size is at most \(|P||u|_1\), and the inverse-square propagator sum is uniform in longitudinal phase. Discrete interpolation with the existing absolute logarithm-squared bound yields pressure variation \(C_P|a|_1\log(2+\delta)/\sqrt{1+\delta}\) for \(|a|_1\le\delta/2\). In particular every offset of size \(\delta^{1/2-\varepsilon}\) changes the pressure by \(o(1)\), uniformly in direction. Longitudinal torsion-phase differences have the sharper \(O(1/\delta)\) bound.

The pressure limit is taken first for each fixed displacement and offset; the surviving constants make the resulting inequalities uniform. No finite-length remainder is declared uniform for growing widths. Converting a growing repeated word into long coordinate blocks still has uncontrolled filling and counterterm costs, so the absolute one-logarithm question remains open. The [geometric comparison review](ribbon-transverse-comparison-review.md), [curvature and growing-offset review](ribbon-transverse-curvature-review.md), and research-lead reconstruction passed. This batch is committed at `8da8f51`.

## Joint vector and source continuation

The [finite-bundle theorem](../work/finite-bundle-response.md) extends the weighted score construction to finitely many distinct physical bond orbits, allowing shared endpoint copies. Its positive-reference matrix comparison and inherited third-response estimate give Gaussian limits for arbitrary diffuse bounded-square-mass real arrays with convergent variance. The finite outward reference is used only to control the score; no infinite enhanced-line state is assumed. The [independent bundle review](finite-bundle-response-review.md) passed the complete argument.

The elementary vector is an exact fixed linear combination of four plaquette energies. Its two vertical coefficients have the same sign on oppositely saturated couplings, so the arbitrary-direction extension is essential. The [joint theorem](../work/vector-joint-contact.md) applies it to every mixed test combination. The exact diagonal covariance then identifies independent white noises with common intensity \(\chi_V\), throughout the full mesh family, in a product Hermite Hilbert space and strong \(\mathcal S'^2\). All mixed moments, Hilbert-norm moments, and compact joint complex Laplace transforms converge. The original observable normalization remains fixed.

At each mesh, a real Schwartz source changes four coupling rows by an absolutely summable array. Its bounded Hamiltonian and inverse tilt give a unique actual Gibbs state, even for outward coupling changes, and free-box convergence. The field under that state tends to the Gaussian shift \(W+\chi_Vf\). The source functional has error \(O(\sqrt a)\), and the complete laws for two profiles have the Gaussian log-likelihood, total-variation, affinity, and all finite positive-order Rényi limits with variance parameter \(\chi_V\|f-g\|_2^2\). This fixed-mesh \(\ell^1\) construction is not an arbitrary outward \(\ell^2\) Gibbs theorem. The [application audit](vector-energy-bundle-interface-review.md), [full source and information review](vector-joint-contact-review.md), and research-lead reconstruction passed. Historical joint-law pointers were corrected. The batch is committed at `42e70e6`.

## Charge-stopping continuation

The [charge-stopping core](../work/charge-stopping-core.md) queries edges at vertices carrying uncancelled charge. At termination its exposed nonzero set \(A\) is connected and contains all four original marks. Every queried edge meets \(A\), so \(|F|\le6|A|\) and \(|V(F)|\le7|A|\). In finite volume, conditional on the complete query record, the unqueried residues are unrestricted vacuum flow on the edge-deleted graph. This avoids the separation constraint of the terminal block core, at the price of retaining cycles encountered before charge cancellation.

In finite volume there is an exact double-vacuum-current seed kernel for the filled component. Localized restoration of queried edges and the credited diagonal current screen give the actual critical conditional excursion bound \(\mathbb P(d_H^\infty(K,A)\ge L\mid\alpha)\le\min(1,C|A|/L)\) and all fractional moments below one. The unrestricted remainder and kernel remain finite-volume statements; at each fixed original source scale \(R\), the point and radius bounds pass through the critical internal record. Tightness of \(|A|/R\) would imply source-scale tightness of \(K\), but no such upper bound is obtained.

The exact cooling transform places the established thermal contact in \(A\) itself. Its finite-volume entropy identity reduces the vacuum cost from vertex deletion of the entire skeleton to deletion of queried edges. Thus the useful new target is the size or averaged deletion cost of this stopping core. The [complete review](charge-stopping-core-review.md), research-lead reconstruction, and direct primary-source check of the localized-restoration lemma passed; the review discloses contributions during development. The batch is committed at `4669094`.

## Filled-root continuation

The [conditional branch theorem](../work/conditional-neutral-branch.md) combines exact neutral residue records with the factor-four monotone characterization of filled occupation. It gives conditional inclusion and every positive integer occupation moment with nonnegative weights and factor four given a fixed root in the filled collision component. At cubic criticality, the conditional branch radius has tail \(C/L\), without an inverse fourth-deficit factor. Deterministic attachment windows cost expected filled occupation, and the terminal partition yields a finite neutral deletion-footprint convolution for finite attachment and edge windows.

The conditioning remains on filled membership, not skeleton or terminal-core membership. The earlier square-and-two-path family actually obeys coefficient-one stochastic domination under either of those smaller root events, by [exact inclusion enumeration](neutral-inclusion-calibration.md). A different [theta-chain example](skeleton-occupation-domain-obstruction.md) proves that arbitrary induced-domain comparison of skeleton occupation has no uniform finite factor, and that skeleton occupation can be an arbitrarily small fraction of filled occupation. Its distant root is outside the terminal core and its deletion is not required to be an admissible neutral record, so it leaves the general conditional inclusion question open. The [full positive and separate obstruction review](conditional-neutral-branch-review.md) and research-lead reconstruction passed. The batch is committed at `e8c5d57`.

## Cylinder and array continuation

The [free-cylinder spin estimate](free-cylinder-spin-bound.md) iterates the vertex Simon inequality across a transverse separator of \(|W|\) vertices. Stopping the iteration before its last block retains the inverse-distance prefactor. This gives exponential decay after scale \(O(|W|)\) and \(\sum_n n g_W(n)^2=O(\log|W|)\). The primary general-graph statement and its Ising normalization were checked directly; the source also supplies a self-contained switching proof.

The [Perron affinity theorem](cylinder-perron-affinity.md) inserts that cylinder bound into the exact weighted endpoint-response sum. It gives physical slice affinity at least \(c|W|^{-4\beta_c^2K_{\rm IR}^2}\), with the exact binary-shift bridge \(\langle\chi_0,\chi_1\rangle=\cosh\beta_c\langle\psi_0,\psi_1\rangle\). The scalar seam fidelity susceptibility is \(O(\log|W|)\). These are the stationary slice laws of compatible finite free cylinders, not entire cylinder configurations or growing restrictions of the infinite-width laws. The [complete review](cylinder-perron-affinity-review.md) and research-lead reconstruction passed.

The [neutral-array theorem](ribbon-neutral-array.md) uses the joint response before adding positive costs. Fix one longitudinal word \(P\) and a locally finite array of its neutral pairs whose complete tracks satisfy \(\delta_{ij}\ge2(R_i+R_j)+2\). If their pair kernel is summable, total pressure minus individual tensions has a finite, exhaustion-independent limit. Uniform finite-length renormalized tails give commuting longitudinal and array limits, with the separate raw-cell summability condition retained. Fixed-group insertion costs agree with those in the canonical infinite signed background. Geometrically spaced full-strength pairs have explicit \(O((n+1)2^{-n})\) binding tails. This controls distant many-defect interactions while leaving the absolute one-pair tension and its force unresolved. The [full array review](ribbon-neutral-array-review.md) and research-lead reconstruction passed. Both geometry results and their historical backlinks are committed at `0cd67dd`.

## Logarithmic third-response continuation

The [sharper analytic theorem](../work/logarithmic-third-response.md) approximates the bounded complex covariance by a Taylor polynomial on a smaller real interval, then uses the center Bernstein inequality. Its derivative retains one logarithm instead of a fractional-power loss. Consequently the third-cumulant fiber is \(O(r^{-2}(1+\log r))\) in \(\ell^2\), and its absolute double tail is \(O(R^{-1/2}(1+\log R))\).

Balancing that tail with the established local fourth-response variation gives modulus \(O(\delta^{1/3}\log(e/\delta)^{2/3})\). The actual pressure and both approximations are uniformly \(C^{3,\gamma}\) for every \(0<\gamma<1/3\), and the approximations converge in that norm. No endpoint \(C^{3,1/3}\) or fourth derivative is claimed. The same tail bounds finite-strip plane Fisher sensitivity by \(O(\sqrt N(1+\log N))\); canonically it bounds only the finite-covariance certificate's derivative. It does not control the hidden susceptibility under a different observed law, so the sharper endpoint entropy window remains open. The [independent analytic and actual-file review](analytic-row-derivative-review.md), [source author's canonical review](reverse-slab-score.md#final-canonical-review), and research-lead reconstruction passed. The batch is committed at `9a8de77`.

## Noncontact source continuation

The [symmetric bundle estimate](symmetric-bundle-response.md) combines the logarithmic spatial tail with the local fourth-response bound under one finite positive reference. It proves an anchored sum of absolute third-tensor differences, so arbitrary signed coefficient contraction is legitimate. The exact vector half-turn kills the baseline cubic term. Its real Gaussian source error improves to \(O(a^{2/3}[1+\log(1/a)]^{2/3})\), with no fourth absolute row sum or infinite enhanced reference.

The [noncontact theorem](vector-noncontact-response.md) uses the actual positive vector spectrum to extract smooth separated kernels \(k(r)=\int e^{-rE}d\nu_*(E)\le A/r^2\). Their quadratic difference forms are the limits of the exact raw contact defect. Small- and large-distance tails exclude a hidden diagonal remainder. Full-mesh convergence of every form is equivalent to \(n^2C(n)\to\kappa\), necessarily giving the Fourier multiplier \(\pi\kappa|\xi|\); neither this limit nor positivity is proved. One nonzero test has vanishing defect exactly when \(n^2C(n)\to0\), a condition weaker than the still-open second inverse-gap moment.

For real \(t_a\to0\), \(t_a\ne0\), actual weak sources realize the same subsequential quadratic forms when \(|t_a|^{4/3}[1+\log(1/|t_a|)]^{2/3}=o(a)\). The limiting real logarithm is \(-\mathcal E_k/2\); if nonzero, its exponential cannot be the moment generating functional of a centered random field. This distinguishes a renormalized response from an ordinary displacement field.

The separate [nonoverlapping-source theorem](separated-vector-source-response.md) controls the actual connected logarithm by \(C\varepsilon_a^2|st|\) whenever \(\varepsilon_a\log(e/a)\to0\). Its absolute source envelopes may have touching zero boundaries. A cross-difference identity removes the contact contribution without assuming a positive support gap or bounded coefficient square mass. At \(\varepsilon_a=\sqrt a\) the interaction is \(O(a)\); larger amplitudes are also allowed. Divided interactions are locally precompact on real parameter rectangles; no unique or bilinear limit, definite sign, or nonzero coefficient is identified. That larger window is not the proved quadratic window above.

The [common-reference review](symmetric-bundle-response-review.md), [spectral and source review](vector-noncontact-response-review.md), [nonoverlap review](separated-vector-source-response-review.md), and research-lead reconstructions passed. Historical contact and bundle notes carry the new links. The batch is committed at `ea7e4c9`.

## Core separator continuation

The [conditional separator theorem](core-separator-bound.md) first restores queried edges inside their endpoint set, then screens an enclosing boundary instead of every exposed vertex. It gives a Green-square exterior point estimate and its weighted occupation form. Cube covers with radii at most \(L/4\) yield conditional point and excursion bounds of orders \(\mathcal H_{2,L}(A)/L^2\) and \(\mathcal H_{2,L}(A)/L\). The cover may overlap and is optimized only after the complete record is known.

The resulting fractional-moment coefficient can be \(\min\{|A|,(1+\operatorname{diam}_\infty A)^2\}\). A coordinate projection proves area-order covering cost for a solid cube of radius \(r\) when \(L\ge\max\{4,4r\}\), while thin paths need not improve. This is an actual conditional critical bound with an explicit covering functional, not an electrical capacity or a bound on the core itself. The [complete review](core-separator-bound-review.md), with its development contribution disclosed, and independent research-lead reconstruction passed. The batch is committed at `70c1d2d`.

## Critical stopping-cost continuation

The [critical stopping-cost theorem](../work/stopping-core-cost.md) proves a coefficient-one vertex-deletion screen through one-pair current clearing. Enclosing the query endpoints then bounds exterior edge responses by Green products over the boundary; response edges touching the enclosure retain a local degree term. Its optimized cost \(\mathfrak C_W(V(F))\) is bounded by \(m_*|W|\), so its original-law expectation exists without a core-size moment. For a distant window it is at most \(C|W|\mathcal H_{2,L}(A)/L^2\). Explicit positive-probability Hamiltonian stopping records improve the old volume upper certificate from \(\Theta(n^{-1})\) to \(O(n^{-2})\), without asserting typicality or a lower bound on the true cost.

The actual record entropy now has a critical passage at fixed original \(R\), finite \(W\), and finite \(\tau\ge0\). The exposed and remaining degrees split the same finite window, giving likelihoods between \(e^{-2|W|\tau}\) and \(e^{2|W|\tau}\). Fixed-hole spin tilts and baseline record total variation therefore pass both endpoint laws and their genuine KL. Bounded local means pass the deletion integral and, for \(\tau>0\), yield

\[
\delta_0\ge\left[
\frac{\log(D_0/D_\tau)+D_{\rm KL}(\zeta_0\Vert\zeta_\tau)}{\tau}
-\mathbb E_{\zeta_0}\mathfrak C_W(V(F))\right]_+.
\]

This supersedes the earlier finite-volume-only stopping-entropy conclusion in precisely that fixed-window scope. The full exterior vacuum sampling kernel remains finite-volume, and full-flow entropy terms remain local scalar limits; no global infinite-flow KL is adopted. No useful macroscopic bound on the averaged separator cost is obtained.

A finite [articulation identity](stopping-articulation-entropy.md) also shows why retaining the full compensated entropy matters. Complete stopping transcripts have rectangular completion fibers across a neutral one-vertex appendage. Two nonnegative conditional information terms then split record KL and cancel from averaged deletion entropy minus record entropy. A critical-coupling star-plus-plaquette has equality of positive raw deletion mean and exposed degree, excluding a uniform fractional discount of raw cost over query orders. The [dipole expansion](stopping-deletion-dipole.md) gives a separate deterministic edgewise identity and an integrated ambient-cycle-rank cap; it does not bound the endpoint mean by that rank alone.

The [full canonical and three-source review](stopping-core-cost-review.md), [focused critical-limit review](stopping-core-critical-entropy-review.md), independent geometry checks, and research-lead reconstructions passed. The batch is committed at `f113aa9`.

## Growing observation continuation

The [cylinder observation theorem](../work/cylinder-observation-transfer.md) retains the joint common-boundary coupling. Expected Hamming disagreement on a finite set is at most the sum of its comparison magnetizations. Marginal finite energy makes the log likelihood ratio \(24\beta_c\)-Lipschitz, yielding a Jeffreys-divergence bound with no exponential penalty in the number of observed spins.

The logarithmic physical cylinder susceptibility then controls parameter change inside the cylinder. Gluing couplings in Hamming transport, rather than using an entropy triangle inequality, gives actual canonical \(J(\mu_s^D,\mu_t^D)\le24\beta_c|D|[2m_c(b)+|t-s|\sqrt{\mathcal F_W}]\). With outer width \(4n\), buffer \(n\), and observed radius \(\lfloor\min(n^\gamma,m_c(n)^{-1/4})\rfloor\), \(0<\gamma<1/2\), both entropies vanish uniformly for \(|t-s|\le1/n\). The observation grows without assuming a power for \(m_c\). The buffer and shrinking amplitude distinguish this result from an entire-plane or fixed-unit-shift claim. The [source/canonical review](cylinder-observation-transfer-review.md) and research-lead reconstruction passed. The batch is committed at `908fc26`.

## Segment endpoint continuation

The [actual segment spectrum theorem](../work/segment-spectral-endpoint.md) uses its existing moment and ratio bounds directly. The tilted measure \(\lambda^N\nu/H_N\) has mean gap at most \(b/N\); choosing \(N=\lceil2b/\varepsilon\rceil\) puts half its mass within \(\varepsilon\) of one. Undoing the tilt gives \(\nu([1-\varepsilon,1])\ge c_b\varepsilon^b\) for \(0<\varepsilon\le1\), with \(b=8\beta_c^2K_{\rm IR}^2\), without a logarithmic loss or width interchange.

Both inverse-gap and transfer-energy inverse moments diverge for every \(\alpha\ge b\). This is the uncentered segment measure, not the vector spectrum or the line-changing kernel weighted by \((1-\lambda)^2\). It establishes no top atom, positive long-segment limit, or sharp exponent. The [complete review](segment-spectral-endpoint-review.md) and research-lead reconstruction passed. The batch is committed at `78b8824`.

## Cylinder kink continuation

The [cylinder kink theorem](../work/cylinder-kink-response.md) first extends polynomial local Perron affinity to arbitrary critically dominated signed transverse fields with unequal pressures in a fixed free cylinder and a common positive critical vertical matrix. The physical bridge retains the exact factor \(\cosh(\tfrac12\log(\Lambda_1/\Lambda_0))\). A separate eigen-observable argument turns the cylinder propagator cutoff into a lower bound of order \(|W|^{-1}\) for the full physical transfer gap, for longitudinally constant critically dominated signed couplings, including signed vertical couplings.

Actual sharp kink products use a common positive vertical matrix and bond-centered transfers. A residual-vector recursion controls the ordered product with error \(3a_*^{-2}\sum_i2^{-N_i/L}\), when adjacent overlaps are at least \(a_*\) and each dwell error is at most \(a_*^2/8\). For local one-bond moves, dwell scale \(O(|W|\log(|W|+1))\) therefore suffices for bounded error per block. Arbitrary positive boundary vectors have a separate longer entrywise settling scale.

The same control gives ordinary periodic excess pressure and, at fixed width, a finite sparse interaction remainder with a matching right Perron endpoint when the dwell errors are summable. Plateau pressures and exact interface costs are subtracted explicitly, and closing conditions refer to actual sign fields. Dense kink sequences, an infinite-width limit of the sparse remainder, and a generic one-logarithm ribbon tension remain open. The [nonauthor canonical review](cylinder-kink-response-review.md), both full source reviews, and research-lead reconstructions passed. The batch is committed at `d4cdb47`.

## Frontier after the noncontact continuation

For the bulk, the next useful estimate must bound the optimized separator cost under the original stopping law at the thermal scale, or retain further exact entropy compensation. Conditional excursions, an actual critical record-KL identity, and deterministic area bounds are now available. They do not control typical charged or odd chains, the near-window term forced by crossing, or the averaged macroscopic cost. The terminal block core remains a different reduction with a separation-conditioned exterior; neither the finite articulation theorem nor a capacity interpretation is automatically available in the full cubic state.

For the defect, a compact class of noncontact source forms and stronger nonoverlap interactions is established, but the actual full spectral tail limit and a nonzero separated amplitude remain unknown. The original vector's infinite-width second inverse-gap moment, positive entire-line physical overlap, reverse mixed-state divergences, and sharper finite-segment entropy window remain open. Buffered growing-observation continuity and finite-width kink gluing have their explicit amplitude, boundary, and dwell restrictions. Fourth pressure differentiability, extensive spatial response, a generic one-logarithm ribbon tension, and a shape Ward object still need new input. Full-mesh bulk convergence, every Schwartz moment, the existential pure-power normalization, non-Gaussianity, and full Möbius covariance remain the unchanged completion requirements.

The prior [response and geometry](response-geometry-integration-review.md) and [charge and vector](charge-vector-integration-review.md) reviews retain their batch scopes. The current [noncontact and stopping-cost integration review](noncontact-core-integration-review.md) checks the new source, core, cylinder, and spectral statements and their frontier. All six scientific batches retain complete proof reviews; no earlier numerical calculation or completed proof was rerun.

## Functional deviation continuation

The [vector moderate-deviation theorem](../work/vector-moderate-deviation.md) applies the bundle logarithmic estimate directly at growing square mass. For \(v_a\to\infty\) with \(av_a\log^2(e/a)\to0\), the field \(\mathsf Z_a/\sqrt{v_a}\) has a full good-rate principle in the same product Hermite Hilbert space, with rate \(\|u\|_2^2/(2\chi)\) on \(L^2\). The new uniform Hermite-mode radius bound supplies exponential tightness; a fixed-argument CLT alone would not suffice.

The actual stronger Schwartz source shifts this rate by \(\chi f\). Source-pair Rényi costs grow at the predicted quadratic speed, and both affinity and \(1-\operatorname{TV}\) have exponent \(\chi\|f-g\|_2^2/8\). These are contact-field statements, not an identification of the noncontact spectral tail. The [complete independent review](vector-moderate-deviation-review.md) and a separate mode-tail check passed; the author read the saved review and final corollary. The batch is committed at e480a78.

## Nonoverlap Hessian continuation

The [Hessian identification](nonoverlap-hessian-response.md) keeps the two separated profiles in the spatial third-cumulant fiber bound. A logarithmic cross-difference estimate permits touching supports and gives
\[
\|J_a-st\,\operatorname{Cov}(Y_a(f),Y_a(g))\|_{C^2}
\le C\varepsilon_a a^{-1/2}\log(e/a)
\]
on every fixed real source rectangle. Thus \(\varepsilon_a\log(e/a)=o(\sqrt a)\) identifies the actual nonlinear interaction with its baseline Hessian, reaching every power \(a^p\), \(p>1/2\).

Along each spectral subsequence the limit is its bilinear noncontact kernel pairing. One positive pair detects the zero-tail case, and convergence for every nonoverlapping pair is equivalent to the actual tail limit, but neither criterion is proved to hold. Contact strength and the wider bounded-interaction window remain outside this identification. The [complete written audit](nonoverlap-hessian-response-review.md) discloses the reviewer's developmental log-lemma contribution; the research lead independently reconstructed every equation. The batch is committed at 0b4e783.

## Quadratic observation continuation

The [mixed transport–Hellinger estimate](../work/quadratic-cylinder-transfer.md) transports the observed log density and its square. It replaces the linear amplitude term by a quadratic one while preserving the linear boundary error:
\[
J(\mu_s^D,\mu_t^D)
\le192\beta|D|m_c(b)+(24\beta|D|+4)|t-s|^2\mathcal F_W.
\]
The finite-cylinder susceptibility remains \(O(\log|W|)\). At amplitude difference at most \(1/n\), buffered observations may now use any geometric cap \(n^\gamma\), \(0<\gamma<1\), or \(n/\log(en)\), with the unchanged \(m_c(n)^{-1/4}\) cutoff.

This is an improved allowed cap, not a polynomial lower growth rate for the observation radius or a fixed-unit complete-plane result. Both source and canonical files passed the [independent review](quadratic-cylinder-transfer-review.md) and the research-lead reconstruction. The batch is committed at b973574.

## Complete slab likelihood continuation

The [boundary-score theorem](../work/slab-boundary-score-entropy.md) applies finite-region even-boundary disintegration before conditioning on a complete slab. For actual admissible row increments \(d_j\), its weighted budget is
\[
\Omega_h(d)=2\sum_j|d_j|
\bigl[\mathbf1_{\{|j|\le h\}}
+\mathbf1_{\{|j|>h\}}m_c(|j|-h-1)\bigr].
\]
If finite, the slab log density has oscillation and absolute value at most \(\Omega_h\). Both entropy directions are bounded by \(\min(\Omega_h,\Omega_h^2/8)\), and the observed log densities converge in \(L^\infty\) under finite truncation.

For finite mixed sources this yields reverse and direct endpoint entropy \(o(N)\) when \(h=o(N)\), uniformly up to unit amplitude. Sparse full-strength changes can have arbitrarily small slab budget while their complete Gibbs states are singular. The theorem uses a different sufficient condition from the earlier reflected quadratic form. The logarithmic reverse-entropy target and homogeneous-line fixed-strength overlap remain open. The [complete source and canonical review](slab-boundary-score-entropy-review.md) and research-lead derivation passed. The batch is committed at 6141e63.

## Canonical junction continuation

The [junction theorem](../work/junction-relocation.md) identifies the normalized physical Perron product as the row law of an actual midpoint junction. The neighboring sharp rows are explicit opposite local tilts. This gives canonical local limits for normalized physical insertions and a local formula for the line-pressure difference, without requiring a positive limiting individual overlap.

Preserving the local kink transitions cancels their isolated interface factors. The pressure-subtracted relative logarithm is bounded uniformly in free width by displacement divided by neighboring gap. In full space, alternate the actual straight axis line and its unit translate across \(2R\) full-strength kinks with gaps \(R^2\). Moving each by at most one row gives an uncorrected ratio tending to one. The simultaneous arbitrary-width version retains its explicit pressure mismatch; \(Rm_c(r_W)\to0\) removes it. Reflection-compatible cylinders for that straight unit-shift pair have exact pressure cancellation.

Moving a whole bounded excursion has isolated cost zero and inverse-square interaction with a remote array, including an actual infinite positive-density periodic array. This does not construct individual continuum kink normalization or a generic one-logarithm ribbon tension. Both full source reviews and the [separate canonical audit](junction-relocation-review.md) passed, as did the research-lead reconstruction. The batch is committed at 0e0e68d.

## Query prefix continuation

The [query-response theorem](../work/stopping-query-response.md) retains the normalized clock character of each residual charge. Its nonnegative response completes the exposure-minus-vacuum term to a bounded martingale. Every adapted prefix therefore gives a valid lower certificate; first joining of the four physical marks can occur strictly before charge cancellation.

The remainder at that earlier time is charged and its response remains in the exact identity. The record's entropy and Fisher information decompose into initial endpoint-mixture information and nonnegative transition terms, with finite fixed-window budgets independent of the expected query length. A positive cavity expression separates the queried bond's source response from signed vacuum spillover on the other window edges.

The induced two-port cycle has opposite first-query drifts with identical local charge labels and information, and an eight-vertex joining record followed by arbitrarily long forced residual transport. Its averaged joining certificate is positive, but its true vacuum deletion cost equals the completed core's cost. The [complete nonauthor audit](stopping-query-entropy-review.md) passed both sources and the canonical theorem, including the positive-completion argument at criticality; final proof hashes were checked. The batch is committed at ed8b8b8.

## Boundary prediction continuation

The [prediction theorem](../work/boundary-prediction-deletion.md) uses the directly checked Ding–Song–Sun arbitrary-field covariance and boundary-influence inequalities. The conditional-spin covariance \(P_B(x,y)\) upper-bounds deletion loss and is bounded by every sequential deleted-domain Green-product sum, hence by the old unweighted sum. Its exact finite formula uses the complete odd-monomial Gram matrix.

Replacing the enclosing boundary sum by \(P_{\partial_{\rm in}D}^c\) gives a no-larger bounded critical deletion cost and improves the same actual record-entropy certificate. The thermodynamic limit is taken for each finite record and separator before the infimum. No projection monotonicity under cooling is asserted.

The companion induced cubic \(K_{2,3}\) subdivision has positive linear equilibrium weights, but the singleton projection underestimates the deletion loss. The full nonlinear projection is exact there and strictly improves the old sum. This refutes a coefficient-one linear replacement in that finite class, without providing an asymptotic capacity exponent. Both [source](boundary-prediction-deletion-review.md) and [obstruction](linear-capacity-obstruction-review.md) reviews, canonical consistency, and research-lead reconstruction passed. The batch is committed at 0e7dff8.

## Weighted odd-contact continuation

The [mixed-profile occupation theorem](../work/mixed-profile-odd-occupation.md) adopts the peer Ising 3.3.2 finite conditional exploration lemma WX16 at revision 994eb50. Its conditioning on an arbitrary fixed tuple and total parity removes all profile coefficients. The peer's later same-profile susceptibility mean is not imported.

For a deterministic finite target, the exact auxiliary joining probability \(q_R=D_R/(2\mathcal M_{4,R})\) remains in the exponential bound. Full occupation is bounded by \(121\) times total-odd occupation in an enlarged target, plus the deterministic tail \(120|\Omega|\rho^\ell\) and \(24+4000[\log(q_R^{-1})+t]\), outside probability \(e^{-t}\). Reversed nonbacktracking walks give that tail for arbitrary target geometry. The bounded record observable passes first to the actual critical law.

Since the original mixed-profile cost is at most \(CR^3\), a logarithmic enlargement leaves an additive \(C\log R\) penalty. The unchanged thermal core-contact input then gives
\[
\mathbb P_R\!\left(
|\mathcal B_K\cap V_R^{+\ell_R}|
>\frac{\log R}{726\tau_R}\right)\ge1-CR^{-2}.
\]
This removes the previous multiplicative logarithmic loss. The odd set can include vacuum odd components, and its large-scale organization is not controlled. The [complete transfer and canonical review](mixed-profile-odd-occupation-review.md), research-lead peer-interface reconstruction, and independent bulk-branch read all passed. The batch is committed at ce80518.

## Frontier after the query continuation

For the bulk, the next useful estimate must control the original-law average of the improved nonlinear prediction cost, or exploit the earlier source-joining prefix without discarding its residual charge. The stronger total-odd thermal contact does not yet control long chains, the local cost near a crossing shell, or a source-scale upper size. No same-profile susceptibility lower input or native-current interpretation has been substituted for the four fixed smooth legs.

For the defect, actual source Hessians and canonical relative kink ratios now have sharper control, but the spectral tail limit, nonzero separated amplitude, vector second inverse-gap endpoint and shape Ward identification remain unresolved. The new complete-slab reverse bound is subextensive; the desired logarithmic scale and positive entire-line overlap still need new input. Fourth pressure differentiability, extensive spatial response, individual kink normalization and a generic one-logarithm ribbon tension are also open.

The [query, junction, and occupation integration review](query-junction-integration-review.md) checks this batch's navigation and unchanged completion scope. Full-mesh bulk convergence, every Schwartz moment, the existential pure-power normalization, non-Gaussianity and full Möbius covariance remain the original obligations. The research goal remains active.

## Homogeneous observation continuation

The [pinned-pattern theorem](../work/pinned-pattern-line-transfer.md) bounds the response of any \(k\) physical spins in one fixed plane perpendicular to the line in the actual homogeneous softened-line family. Signed ghost pins reduce the needed conditional-energy comparison to the existing arbitrary-graph energy theorem; positive-reference GHS and finite energy give the uniform row tail \(Ck^3/j^2\). Its sum is the actual homogeneous score, verified by difference quotients against finite source truncations.

Combining the tail with the finite-segment plane Fisher estimate at length \(O(k^3)\) proves \(I_D=O(\log(k+1))\), \(-\log\mathcal A=O(|t-s|^2\log(k+1))\), and \(J=O(k|t-s|^2\log(k+1))\). Unit-strength affinity has an explicit polynomial lower bound. Radius \(\lfloor n/\log(en)\rfloor\) therefore gives entropy \(O(1/\log(en))\) at amplitude difference at most \(1/n\), without a magnetization cutoff. Complete-plane overlap and logarithmic complete-slab reverse entropy remain open. The [complete source/canonical audit](pinned-pattern-line-transfer-review.md), primary GHS interface check, and research-lead reconstruction passed. The batch is committed at bcfe1a1.

## Fused replica continuation

The [fused theorem](../work/fused-vector-response.md) uses \(|V|^2=v^2\) to identify the negative component-traced fourth cumulant at two coincident pairs as \(4C(n)^2\). The actual observable \(W=V^{(1)}\cdot V^{(2)}\) on two independent copies has covariance \(2C(n)^2\) and finite inverse-gap moments below order four.

Its displacement-normalized covariance has a nonnegative finite part after subtracting the exact sampled contact and adding the exact discrete-gradient counterterm. Every common native spectral subsequence gives the kernel \(2k^2\) and the quadratic form

\[
2\int_0^\infty k(r)^2
[r^2\|f'\|_2^2-\|f(\cdot+r)-f\|_2^2]\,dr.
\]

Short- and long-distance estimates make the passage uniform; reflected self-pairings are nonnegative. Full convergence remains equivalent to the native \(n^2C(n)\) limit, and one nonzero test detects its zero case. The homogeneous multiplier would be \((\pi\kappa^2/3)|\xi|^3\). This changes the observable and does not give a raw random-field limit, the native spectral endpoint, or four separately smeared bulk legs. The [full source/canonical review](fused-vector-response-review.md) passed, with two wording clarifications incorporated. The batch is committed at f739620.

## Physical junction response continuation

The [junction response theorem](../work/junction-ward-response.md) turns the actual unit relocation density into \(s\operatorname{Cov}_J(X_1,F)=\mu_JF-\mu_J(\mathsf t_-F)\). Allocation association then gives a monotone physical energy profile, exact total and off-contact susceptibilities, and an optimal energy-column Hamming transport cost \(a|h|\) for a relocation by \(h\) rows.

The connected hierarchy retains its quadratic covariance correction. The full diagonal third-response sum factorizes nonpositively, and the total anchored third susceptibility is \(-4a^2/s\). Summing only a half diagonal gives an absolutely convergent expression for the original stationary energy covariance. Its retained third-response term has no sign or little-o inverse-square estimate, so the native-vector tail is still not identified. The [source and canonical reviews](junction-ward-response-review.md) and research-lead reconstruction passed. The scientific batch is committed at c113cd4; its relocation pointer is included with the following geometric batch.

## Dense kink and periodic continuation

The [strict contraction theorem](../work/strict-junction-contraction.md) expands the actual positive vertical kernel and uses a weighted-permutation inverse to bound a physical bond's one-step covariance uniformly from below. The corresponding susceptibility inequality gives a hyperbolic endpoint comparison for the Perron eigenvalue. It proves a strictly contracting mean of the two separately normalized full-flip transfers, without assuming equal plateau pressures.

The [dense-kink theorem](../work/dense-kink-pressure.md) applies that bound to exact noncommuting products. Every maximal shifted run contributes a fixed positive cost after the actual plateau pressure is removed, even at one-row spacing. In the canonical straight unit-shift geometry that pressure is zero. Alternating microscopic bulges then have an exponentially vanishing bare ratio despite Hausdorff convergence to a straight segment; their extra connector length is macroscopic, leaving perimeter or corner counterterms possible.

A separate full-strength rectangle comparison periodizes the inverse-square response. Moving all cuts one row rightward translates the field and gives zero total pressure, so the signed sum of these individual unit motions is \(O(k/d^2)\). In the balanced period-\(2d\) straight-line word, field exchange identifies its two increments and gives the individual fixed-period duty-cycle bound \(\pi^2\beta_c^2K_{\rm IR}^2/d^2\). This does not compare different balanced periods or improve every individual force. The [strict source](strict-junction-contraction-review.md), [dense source](dense-kink-pressure-review.md), [periodic source](periodic-kink-ward-review.md), and both [strict canonical](strict-junction-contraction-canonical-review.md) and [dense canonical](dense-kink-pressure-canonical-review.md) reviews passed, as did the research-lead reconstruction. The batch is committed at 607381d.

## Spatial prediction continuation

The [spatial screen](../work/boundary-prediction-screen.md) contracts prediction from a finite distant spin set to prediction from a whole cube exterior, then uses the credited reflected spin screen in its unconditional critical one-spin scope. The predictor variance is \(O(1/d)\), independent of the observer's cardinality. This gives a clipped inverse-distance bound on the actual fixed-record vacuum deletion mean.

The connected charged core must cross a cube surface when it approaches a remote response edge. Combining that surface count with the original four-profile point-occupation bound, and then integrating the distance tail, gives

\[
\mathbb E_{\zeta_0}\mathcal M_e(F)
\le C\min\{1,[m_R(1+d_R(e))]^{-1}\}.
\]

The old optimized prediction cost has the same summed bound, with a fixed-factor comparison to the separately clipped envelope. The actual critical entropy certificate therefore has an explicit deterministic spatial budget. Mean cost per edge vanishes at source distance \(R^2/\log R\), while source-scale cost and total cost for arbitrary growing windows remain open. The [complete source/canonical audit](boundary-prediction-screen-review.md) records development provenance and a second-reader clipping check; the research lead reconstructed the proof and credited interface. The batch is committed at 8206709.

## Residual charge and endpoint continuation

The [charged-cut theorem](../work/stopping-residual-charge-bonus.md) uses coefficientwise positivity of the unnormalized clock covariance. Scaling a complete cut to zero makes its nonzero net character vanish. Pairing an Ising configuration with the configuration flipped inside that cut controls the normalizer; integrating before division gives

\[
\delta_q(H;\partial_HU)\ge
h(Q_U)\operatorname{sech}^4\left(\sum_{e\in\partial_HU}J_e\right).
\]

For a residual star fully inside the original window, this is a uniform positive all-degree floor. Charge conservation and a sharper vacuum cap improve specified low-degree classes. An explicit packing prevents double counting, and the bounded query martingale then retains a positive residual bonus at any adapted prefix. The bonus is always added to the signed exposed-degree-minus-vacuum term, including for charges generated by neutral excursions. The existing two-port calibration has a negative raw prefix certificate but an exact packed certificate greater than three for sufficiently long cycles.

In the unchanged thermal collar, integer distance layers around the existing source-1 region give edge-disjoint complete cuts, each enclosing precisely that original source. A volume bound and averaging supply \(cR\) cuts of size \(O(R^2)\), giving the unconditional critical endpoint floor \(\delta_R(0)\ge cR e^{-CR^2}\). The original endpoint weights are summed before critical free exhaustion and division. This is a positive but very small logarithmic response, not the large mean-value response or a positive continuum fourth amplitude. The [complete source and canonical review](stopping-residual-charge-bonus-review.md) and research-lead reconstruction pass the coefficient argument, packing, collar geometry, normalization, and calibration. The batch is committed at fce3632.

## Sparse observation and conditional susceptibility

The [sparse-observation theorem](../work/sparse-observation-line-transfer.md) retains the spatial magnetization factor in the positive ghost comparison and bounds every conditional Bernoulli log-probability derivative by a deterministic \(\Gamma_j\). Square summability of that budget gives both directed Rényi bounds, uniformly in observation count, and mutual absolute continuity on the full countable observation set. For the quadratic transverse ray at distance scale \(R\), the information budget is \(O(|t-s|^2/R^2)\), including unit-strength homogeneous changes. Rays with exponent greater than two have bounded mutual densities. Sparse observation is essential to this conclusion; the complete homogeneous Gibbs laws remain singular for different amplitudes.

The separate [conditional-susceptibility theorem](../work/pinned-susceptibility-contrast.md) bounds the absolute double sum of the covariance change from \(k\) planar pins by \(O(k^{18/5})\), uniformly in the background and row-source length. Sequential ghost pinning and the inherited third-response bound supply an explicit summable tail. This identifies the actual \(C^2\) homogeneous pattern law and bounds the transported conditional variance, giving a cubic finite-observation entropy remainder. The polynomial cardinality cost leaves logarithmic dense-plane and complete-slab reverse entropy open. Both source/canonical audits and the research-lead reconstructions passed. The two batches are committed at 9e3a03b and 53c9b83.

## Junction information and conditional response

The [information theorem](../work/junction-information-limit.md) uses the exact log likelihood ratio \(-2\beta_c\sum_{j=1}^hX_j\) for translating the actual sharp junction. Its Hellinger midpoint is the physical zero-seam block between the two plateaus. The accepted covariance and third-response estimates give the midpoint central limit; conditional finite energy supplies Fourier damping and a uniform span-two local limit. Hence the common mass equals the exact affinity times
\(2B_{\beta_c}(h)/\sqrt{2\pi\chi_{\rm mid}h}\,(1+o(1))\),
with the explicit even/odd hyperbolic factor. Both directed entropies have rate \(2\beta_ca\), while the affinity and common mass have rate \(-p(1/2)>0\). The unknown logarithmic affinity correction prevents replacing this by a constant prefactor after pressure subtraction alone. The complete source and canonical review passed. The batch is committed at 30dded2.

The [conditional junction theorem](../work/junction-conditional-response.md) absorbs the quadratic term of the stationary-energy bridge into the difference between two actual conditional covariances. Its midpoint mixture and reflection identify exact cancellations of full diagonals and central strips, leaving the outer half-diagonal uncontrolled. At finite compatible width,
\[
-\partial_h\log O_W(h)
=\tanh h+2\sinh(2h)\sum_{k\ge1}kK_{W,h}(k).
\]
The polynomial overlap lower bound controls the integral of this identity, without supplying its width-uniform endpoint derivative.

A critical-face cube disproves general allocation GHS and covariance ordering. A separately specified weakened cylinder has a negative polynomial-square test for its actual junction kernel. Its rational witness and integer-interval verifier certify the physical numerator below zero and exclude a positive longitudinal moment measure and complete monotonicity for that cylinder. The coupling is strictly below \(\beta_c\); this is no all-critical-cylinder or infinite-critical-junction counterexample. Full source, certificate, canonical, and pointer reviews passed, with research-lead reconstruction. The batch is committed at 5c9ff22.

## Dilute excursion normalization

The [dilute theorem](../work/dilute-kink-normalization.md) uses positive transfer congruences to compare different two-block periods. The pressure-subtracted cost is nondecreasing in each block length and bounded by either isolated excursion self-cost. An explicit sine-product bound gives an \(O(n^2/m^2)\) gap-to-isolation error when an \(n\)-row excursion has gap \(m\). It permits simultaneous arbitrary free-width and gap exhaustion at fixed \(n\); growing \(n\) retains its own width-control requirement.

Subtracting the actual isolated self-cost of every excursion leaves a periodized inverse-square interaction budget. For \(R\) runs of lengths in \([R,2R]\) and gaps in \([R^2,2R^2]\), the per-period remainder is \(O(R^{-1})\). Repeating \(\lfloor\sqrt R\rfloor\) periods gives an actual finite renormalized insertion ratio tending to one in the canonical full-space state. This is a regulated pair-of-corners subtraction at specified length. Its common large-length limit may be infinite, and a dense continuum counterterm remains unidentified. Full source, canonical, and pointer reviews passed. The batch is committed at 6619db1.

## Vacuum refund and original-law occupation

The [refund theorem](../work/queried-edge-cost-refund.md) changes the useful cost target. The full critical deletion loss contains exactly \(v_c|F\cap W|\), with \(v_c>0\) the homogeneous one-edge vacuum degree. Positive comparison along the cooled integral gives
\[
\mathbb E\mathcal M_W(0,F)
\ge \frac{v_c}{2-\bar v_c(\tau)}
\frac{L(\tau)+\mathcal K(\tau)}{\tau}.
\]
Thus seeking a negligible full cost cannot close this entropy argument. Replacing the old \(m_*\) cap by \(v_c\) and retaining the cooled integral refunds the compulsory queried contribution. The residual certificate subtracts the retained-edge proxy and \(\epsilon_c(\tau)\mathbb E|F\cap W|\).

The [thermal modulus proof](thermal-vacuum-modulus.md) bounds the critical nearest-neighbor energy's left thermal variation by \(C\sqrt s\): a finite shell gives error \(C/L\), and the finite-cube energy derivative is at most \(CL\). This proves \(\epsilon_c(\tau)\le C\sqrt\tau\). The growing count and the retained-edge proxy still require source-scale control. Both complete reviews, the quantitative addendum, canonical review, and research-lead reconstruction passed. The batch is committed at 04333d8.

The [occupation theorem](../work/stopping-loss-occupation.md) identifies the actual singleton score and bounds mean vacuum deletion loss by twice the active-query probability, hence twice original skeleton-edge occupation. Its remote source-distance envelope is inverse square. The optimized prediction cost retains the separately proved inverse-distance estimate. Substituting occupation alone makes both full and refunded entropy lower brackets zero; retaining the unknown response in the refined bound cancels that same unknown. A finite tree excludes only a proposed universal attachment comparison after replacing the queried set by the filled component. No full-lattice or actual-query-set counterexample is claimed. The source/canonical review and research-lead reconstruction passed. The batch is committed at 964175d.

## Joint-cut and prefix limitation

The [two-obstruction theorem](../work/cut-prefix-obstruction.md) first adds the minimum vanishing orders of disjoint charged cuts. The resulting joint interpolation certificate retains an exact partition-function integral. In the unchanged collar, every positive edge-packed batching of these primitives has ceiling \(CR e^{-\gamma R^2}\). Stripping the elementary hyperbolic factors invalidates the coefficient comparison even on one edge. This obstructs this certificate family, not a stronger normalized response or the actual endpoint response.

The second construction fixes the four source positions and response window in a uniform-critical induced cubic family with an increasingly long source-bearing path. One explicit legal joining policy leaves a positive residual bonus almost entirely cancelled by its signed prefix term. There is no removable neutral articulation. This excludes a policy-independent bonus fraction based only on those quantities, while leaving optimized policies and the full homogeneous critical model open. Both sources, all residue cases, the canonical theorem, and its pointer passed independent review and research-lead reconstruction. The batch is committed at bc7a60c.

## Spatial response continuation

The [junction depth-plane theorem](../work/junction-plane-response.md) sums the positive anchored response over every transverse–longitudinal allocation plane. Its exact mass is \(2G_c(0,2r+1,0)/\sinh(2\beta_c)\). It also gives optimal weighted allocation transport and a transverse-tail bound uniform in depth. No longitudinal spread rate follows. The [two-source theorem](../work/junction-two-source-response.md) separately determines the actual conditional half-line source ratio from the homogeneous raw-coupling pressure, including reversed and equal plateaus. Its finite-source values converge at inverse length, and the finite-source ratios converge in \(C^2\) at rate \(O(N^{-1/5}[1+\log N]^{4/5})\). Whole-quadrant conditional covariance sums are thereby identified; the fixed-lag half-diagonal remains open. Both complete source/canonical reviews and research-lead reconstruction passed. The batches are committed at 21587a0 and 30b7521.

The [local cooling theorem](../work/local-vacuum-entropy.md) replaces the uniform-amplitude vacuum allowance by \(B(f)\le C\sum_e f_e^{3/2}\) for arbitrary nonnegative finite tangent cooling. A finite-cube boundary error and the inverse-square energy kernel give a local maximal-function estimate; its strong summation bound keeps the actual spatial distribution. The [plaquette floor](../work/retained-plaquette-cost-floor.md) identifies an unavoidable retained-edge cost, one positive constant for each distinct retained response edge sharing a plaquette with any queried edge. Neither statement bounds its source-scale mean or the growing query count. Their source/canonical reviews and research-lead reconstruction passed. The batch is committed at d7367df.

The [spatial information theorem](../work/bulk-coupling-information.md) treats the actual complete Gibbs laws on arbitrary lattice edge supports. A finite inverse-square quadratic budget implies mutual absolute continuity; divergent squared coupling difference implies singularity, by finite-energy conditioning on induced matchings. These criteria leave a gap in three dimensions. Nonnegative cooling from the homogeneous critical ferromagnet additionally has Jeffreys cost \(C\sum_e r_e^{3/2}\), including infinite summable decreases. This concerns physical spin laws and retains its homogeneous positive starting point. The full independent review and research-lead reconstruction passed. The batch is committed at d63411b.

The [dense-mask theorem](../work/dense-mask-normalization.md) identifies the uniform average of actual full-strength finite masks with a physical zero-seam block between two minus plateaus. The block mean is \(O(\log n)\), and its fluctuation yields a uniform span-two local limit for the mask occupancy. Relative to the exact all-mask average, averaging over masks with exactly \(n/2\) shifted rows along even \(n\) gives asymptotic factor \(v^{-1/2}<1\), where \(v=1-\tanh^2\beta_c+\tanh^2\beta_c\,\chi_{\rm mid}>1\). Central occupancies have the corresponding Gaussian factor, and their partition-weighted mask law retains linearly many kinks. The exact denominator retains a possible \(O(\log n)\) boundary correction. Extreme occupancy, hence the isolated large interval self-cost, is not covered. The complete source and canonical reviews passed. The batch is committed at 18fddff.

The [dense-block observation theorem](../work/dense-block-observation-transfer.md) observes every spin in cubes of radius \(j\) centered at distance \(\lceil Rj^8\rceil\), for all \(j\ge1\), \(R\ge8\). Their common DLR interior kernels cancel from the observed likelihood. Revealing each finite collection from farthest to nearest keeps the boundary score's squared budget summable and yields both directed Rényi bounds \(O_\alpha(|t-s|^2/R^2)\), uniformly in observed volume. This is an infinite collection of dense blocks, still spatially sparse. The full source/canonical audit and research-lead reconstruction passed. The batch is committed at ac3dcb0.

The [complete-plane susceptibility theorem](../work/plane-susceptibility-fluctuation.md) now removes observation-cardinality cost in an averaged norm:

\[
\|\operatorname{Var}(B_N\mid\mathscr P)-\operatorname{Var}(B_N)\|_2
\le C\sqrt N[1+\log(2N)]^{3/2}.
\]

The norm uses the same physical law as the conditional variance. Real cross-half covariance and a complex zero-free disk give a fourth-cumulant bound; finite-box conditional independence and finite-observation passage establish the actual complete-plane statement. The [slab extension](../work/slab-susceptibility-fluctuation.md) controls the same conditional function through a shorter reflected segment, retaining the thickness factor. For fixed \(\gamma\ge0\), \(\varepsilon>0\), and integers \(0\le h<N\) with \(h\le\gamma\log N\), the actual mixed-source observation law transports either endpoint's normalized susceptibility with error \(O(N^{-\varepsilon/2}\log^{3/2}(2N))\) when

\[
8\beta_c^2K^2|t-s|^2+24\beta_c\gamma\le1-\varepsilon.
\]

This cancels the leading extensive term, while the proved remainder bound does not reach logarithmic control or change the comparison law to the opposite uniform endpoint. The separately proved [half-source information obstruction](finite-energy-half-source-obstruction.md) has bounded projected Fisher and outgoing order-two divergence but divergent reverse entropy, despite global flip symmetry, finite energy, and bounded linear sources. Its scope is abstract, not a cubic-Ising counterexample. Full source/canonical audits, the logarithmic-thickness addendum, and research-lead reconstruction passed. The batch is committed at e34f4d0.

The [cut-orbit and parity theorem](../work/charged-cut-parity-response.md) gives two exact interfaces for the original four-profile response. A binary cut rotation makes the normalized within-orbit derivative at most \(CR^6e^{-cR^2}\); the actual cut response therefore equals the between-orbit covariance up to that error. A four-phase quotient separately has original-source cylinder events with a positive conditional mode and negative derivative. This is a pointwise obstruction only.

The second interface uses the parity of four independent Ising replicas. Positive Gram kernels define one auxiliary source law with critical relative entropy at most \(6\log R+C\) and bounded mutual densities under finite-window cooling. The cooled entropy bound still contains the full loss \(L_R(u)\), and the thermal derivative retains a conditional-kernel remainder beside the lifted energy difference. Source and response parity supports can be disjoint in a finite four-mark example. Neither the remainder nor singular response mass is discarded, and this law is not identified with the charged-current law. The complete source, canonical, pointer, and research-lead reviews passed. The batch is committed at 970758d.

## Longitudinal junction and extreme mask

The [longitudinal junction theorem](../work/junction-longitudinal-localization.md) proves a depth-uniform longitudinal plane modulus and the absolute half-diagonal bound

\[
\sum_{r\ge L}|\Delta(r,r+k)|\le\frac4{v_0}
\sum_{j\ge L+k-1}K_j=O((L+k)^{-1}).
\]

A binary-field covariance lemma under the allocation lattice condition supplies the minimum-of-two-responses bound, without a conditional GHS sign. The exact native bridge has error at most the distant profile deficit \(2[a-m_{L+k-1}]\). The difference between the two conditional plane covariance kernels is Hilbert–Schmidt and extends to square-summable profiles; the individual covariance forms need not. Making this bridge-error bound little-o of \(k^{-2}\) by the available estimate still requires \(L/k^2\to\infty\), leaving a growing junction covariance uncontrolled. The [source reconstruction and canonical review](junction-longitudinal-localization-review.md) passed. The batch is committed at 7d945c5.

The [extreme-mask theorem](../work/extreme-mask-boundary.md) retains the actual full-interval insertion \(H_n\) as denominator. Its exact hole-fugacity pressure obeys

\[
0\le\log[Z_n(z)e^{-ng(z)}/H_n]
\le Cz[1+\log(n+1)].
\]

Thus the pressure-subtracted average recovers that boundary normalization when \(z\log n\to0\), including some regimes with diverging hole and kink counts. At \(z=\lambda/n\), the actual hole law is within \(O((\lambda^2+\lambda\log(n+1))/n)\) of \(\operatorname{Pois}(q\lambda)\). The uniform average over all fixed \(r\)-hole deletions, divided by \(H_n\), is \(q^r+O_r(\log(n+1)/n)\). This is an average over positions and leaves the large-length isolated cost unresolved. The [complete source and canonical review](extreme-mask-boundary-review.md) passed. The batch is committed at bb97a20.

## Retained query cost

The [retained-cost theorem](../work/query-retained-cost.md) proves a pathwise tradeoff between the original query count and retained plaquette boundary. Together with the positive linear vacuum correction and the original lower cap \(\tau_R\ge c/R\), it gives a \(cR\) floor for the whole refunded correction. A separate local boundary-only resampling proves that expected retained boundary dominates expected deep queries by a fixed positive factor.

An auxiliary inner band contains the same original screening cubes. Cooling that band uses the unchanged screening constant, profile weights, law, and prescribed staircase; the complete-record identity and Jensen give enough deep queries to imply

\[
\mathbb E_{\zeta_0}\mathcal M_{W_R}^{\rm ret}(F)
\ge c\frac{\log R}{\tau_R}.
\]

The retained correction therefore cannot be negligible relative to this guaranteed thermal signal. Its fraction of the actual positive term \((L+\mathcal K)/\tau_R\), and the sign of the refunded entropy bracket, remain open. The [morphology review](query-morphology-cost-review.md), [resampling and canonical review](query-boundary-resampling-review.md), and research-lead reconstruction passed. The batch is committed at 156e6ec.

## Spatial score and endpoint transport

The [spatial concentration theorem](../work/spatial-score-concentration.md) gives a regularized-determinant bound for arbitrary critically dominated spatial energy scores. Its positive endpoint kernel retains duplicate labels at shared physical vertices. A positive resolvent comparison yields the kernel scales \(H^2=\operatorname{Tr}P^2\), \(r=\|P\|_{\rm op}\); discrete potential estimates give \(H,r\le C\|d\|_{\ell^{3/2}}\). Infinite finite-quadratic-budget single scores have every real exponential moment, and admissible complete-law changes have every finite-order Rényi divergence in both directions.

For finite-support sums or products of \(k\) independent-replica bond variables, relative entropy \(h\) controls the absolute centered mean by \(\sqrt{k}H\sqrt h+rh\). The product bound follows from adapted telescoping with random coefficients dominated by the original field. It does not give a Gaussian bulk limit. The [complete source, product-addendum, and canonical review](spatial-score-concentration-review.md) passed. The batch is committed at bf94e37.

The [higher-moment susceptibility theorem](../work/plane-susceptibility-higher-moment.md) proves, for every real \(p\ge2\),

\[
\|U_{N,u}-\mathcal V_{N,u}\|_{L^p(P_u)}
\le Cp^2N^{1-1/p}[1+\log(2N)]^{3/p},
\]

with a constant independent of \(p\) and observation cardinality. The conditional exponential moment has a small variance, which controls its upper tail; the existing fourth-cumulant estimate handles bounded values. Under the actual mixed-source plane law, the normalized error vanishes in every fixed finite moment at fixed sufficiently small amplitude difference.

The [actual endpoint theorem](../work/endpoint-susceptibility-transfer.md) separately transports the conditional variance defined under \(P_s\) to its absolute normalized error under \(P_t\). Exponential-square concentration and the existing matching-law error give

\[
P_t|U_{N,s}/\mathcal V_{N,s}-1|
\le C\log(2N+1)D(P_t\Vert P_s)
+C N^{-1/2}[1+\log(2N)]^{3/2}.
\]

The entropy coefficient is constant when the defining amplitude stays in a fixed interior interval. With \(m=2N+1\), \(d=|t-s|\), both transported absolute errors vanish when \(md^4(\log m)^2\to0\), including saturated amplitudes; if both amplitudes stay in the interior, \(md^4\log m\to0\) suffices. Complete slabs of thickness \(h\le\gamma\log m\), \(\gamma<1/(8\beta_c)\), have the same conclusion. Every finite endpoint moment on the plane has a separate density window \(md^2\le\gamma\log m\), \(\gamma<2/C_E\), with the model constant defined in the theorem. Fixed-strength endpoint transport, a logarithmic absolute remainder, and a wider entropy-continuity window remain open. Both canonical proofs, their source reviews, the [final canonical and pointer audit](endpoint-susceptibility-transfer-review.md), and research-lead reconstruction passed. The batch is committed at 73ce4c3.

## Positive parity control

The [parity control theorem](../work/parity-response-control.md) uses a local tree feature to prove \(P_R(p,u)\ge cR^{-12}e^{-CR}\) throughout the original physical cooling interval. This removes singular response mass in the actual full lattice and bounds both directions of source–vacuum parity entropy by \(O(R)\). The earlier finite-path support obstruction remains valid outside this geometry. A two-hub tree separately gives a positive length-exponential response floor.

A deleted-edge identity compares the full physical bond response, in both directions, to the positive parity-bond excess. Applying the finite-support replica-product bound to that excess controls the full critical response:

\[
cR^{-12}e^{-CR}\le\delta_R(0;W_R)\le CR^2\log R.
\]

Every original collar cut consequently has a positive retained orbit covariance with a length-exponential floor. The exact thermal identity still contains its conditional-kernel term; the absolute value of that term's mean, rather than its mean absolute value or pointwise rate, is at most \(CR^2\log R\). No sign is assigned to it.

Writing \(\eta_R(u)=\log[2A_R/D_R(u)]=\eta_R(0)+L_R(u)\), the cooled bound and \(\eta_R'=\delta_R\) yield

\[
0\le L_R(u)\le[\eta_R(0)+1](e^{CR^2u}-1).
\]

The relative deficit is therefore stable when \(u_RR^2\log R\to0\). The prescribed staircase has \(\tau_R\ge c/R\) and lies outside that regime; its cooled source entropy has only the separate \(O(R)\) fan cap. Neither this upper control nor the exponential lower floor proves a nonzero continuum fourth amplitude. All four sources, the canonical synthesis, three historical pointers, and original-cut geometry passed the [independent review](parity-fan-response-review.md) and research-lead reconstruction. The batch is committed at fab0013.

The [primary-source update](bulk-frontier-update.md) records a second exact interface through opposite-color double-cluster negative association. For the rotated two-replica variables it gives \(U_4=8\operatorname{Cov}(A_{xy}^+,A_{zw}^-)\), and the original smooth weights give an exact deficit as a gap from factorization. The finite ferromagnetic representation supplies the sign, without a scale-uniform positive gap, union-FKG, or a signed-sheet conclusion. Primary propositions and the algebra were independently checked; the bounded search establishes no absence theorem. The batch is committed at d51d34b.

## Parity contact and local information

The [parity site theorem](../work/parity-site-contact-limit.md) proves a full-mesh distributional limit in the actual critical vacuum:

\[
a^{3/2}\sum_x\left(\prod_{j=1}^4\sigma_x^{(j)}\right)\delta_{ax}
\Longrightarrow\mathsf W_{\chi_4},
\qquad \chi_4=\sum_zG_c(0,z)^4\in(0,\infty).
\]

Every mixed Schwartz moment and every finite positive moment of the specified negative Hermite norm converges. The proof expands the ferromagnetic pairing upper bound into four colored matchings. Nonidentical diagrams disappear by short-cluster counting and a long-edge Hölder bound. GKS on disjoint uniquely paired configurations gives the matching Gaussian lower moments. A tensor Hermite estimate supplies tightness in a separable Hilbert space embedded in the strong distribution dual.

For any proposed original exponent \(\Delta\in(1/2,1)\), the raw four-replica composite \(c^4a^{3-4\Delta}\sum_xp_xf(ax)\) escapes every bounded interval for a nonzero real Schwartz test. This diagnoses its contact part; it neither identifies the original spin limit nor prohibits a separately renormalized composite. Two independent complete source reconstructions and the [canonical audit](parity-site-contact-limit-review.md) passed. The batch is committed at b048f1d.

The separate [local parity score theorem](../work/parity-local-score.md) shows that the parity observation still retains thermal information. Subtracting the mean and first-order replica terms from a product of four bond energies leaves a centered remainder \(H_e\) with exact covariance

\[
\operatorname{Cov}(H_e,H_f)
=C_{ef}^2[(C_{ef}+2m_em_f)^2+2m_e^2m_f^2],
\]

where \(C_{ef}\) is the original energy covariance. Its inverse-fourth-power envelope is summable in three dimensions, including critically dominated signed backgrounds. At critically dominated ferromagnetic backgrounds bounded below on the score support, the actual matching-vacuum parity score \(S_d^\pi\) has a local approximation \(Z_d=\sum_e(d_e/m_e^3)(p_e-m_e^4)\). Let \(V_d\) be the full four-replica score variance, \(I_\pi(d)\) its observed Fisher information, and \(V_H=\operatorname{Var}\sum_e(d_e/m_e^3)H_e\). Then

\[
\|S_d^\pi-Z_d\|_2^2+[V_d-I_\pi(d)]
=V_H\le C\sum_e d_e^2/m_e^6,
\qquad I_\pi(d)\ge\frac{V_d^2}{V_d+V_H}.
\]

Thus bounded window coefficients have squared error and Fisher loss \(O(R^3)\). No relative loss is inferred without a variance lower bound, and no stronger source-law concentration follows from summable covariance alone. The parity marginal has a uniform finite-energy bound; its exact hidden-replica representation does not make it nearest-neighbor Markov, as the four-cycle shows. The research lead's [independent source and canonical review](parity-local-score-review.md) passed, with contributor roles disclosed. The batch is committed at f6bbe23.

## Concentrated retained loss

The [query concentration theorem](../work/query-boundary-concentration.md) upgrades the local mean comparison to

\[
\mathbb E_{\zeta_0}\exp\!\left[
\frac{a_\lambda}{108}N_{\rm deep}-\lambda B_W^\square(F)\right]\le1,
\qquad a_\lambda=-\log(1-\kappa+\kappa e^{-\lambda}),\quad\lambda>0.
\]

Conditioning the exterior, original tuple, and policy seed gives independent interiors within each of 108 disjoint-box classes. The analytical filtration reveals a whole box only at its first actual query, so the next fresh block is predictable and its inactive-interior probability retains the uniform lower bound. A stopped exponential process and Hölder combine the classes without assuming a binomial law at the final adaptive count.

The accepted inner-band Laplace estimate uses the unchanged original staircase. Combining it with this new moment gives a retained-loss floor \(c\log R/\tau_R\) with probability \(1-O(R^{-2})\), for both the actual loss and its larger observer. A direct two-factor Hölder transfer also controls their negative exponential moments. This sharpens typical behavior at the guaranteed thermal signal, without determining the fraction of the actual positive entropy term or the sign of the refunded bracket. The [complete source and canonical review](query-boundary-concentration-review.md) and research-lead reconstruction passed. The batch is committed at 236ad61.

## Source parity and spatial response

The [spatial response theorem](../work/parity-spatial-response.md) identifies the exact additional term in the parity-bond comparison:

\[
\Delta_e=G_e^3\partial_{J_e}\log D_R+G_e^2B_{R,e}/D_R,
\]

where \(B_{R,e}\) is the three-pairing sum of products of the original smeared pair-energy covariances. It is nonnegative by GKS, so the full physical response is at most \(\Delta_e/G_e^3\). The lower product response recovered from the same identity is the earlier deletion comparison and is not counted again as new.

Finite-support replica-product concentration and \(\ell^{3/2}\) duality give the global spatial estimate

\[
\left\|G^3\nabla_J\log D_R+G^2B_R/D_R\right\|_{\ell^3(E)}
\le C(2\sqrt{h_R}+h_R),
\qquad h_R=D(\mu_R\Vert\pi).
\]

Uniform finite-test bounds prove summability by monotone exhaustion. At criticality, the entire response field has norm at most \(C\log R\), and \(D_R\ge c\|B_R\|_3/\log R\) is an actual collective lower certificate. Neither the norm's required lower size nor its spread in the collar is known. The true entropy remains in the exact optimizing denominator; cooled bounds retain the actual loss and fan cap.

At distant original source pairs the theorem separately proves
\(\Delta_R(a,b)\ge G_c(a,b)^2[1-G_c(a,b)^2]\nu_R^{12}(a,b)\),
where \(\nu_R^{12}\) is the unchanged source posterior marginal. The total excess is at least \(cR^{-4}\), and its inverse-propagator weighted sum has a positive scale-independent lower bound. These are source-pinned observables; applying the positive-edge comparison to an absent long bond would be invalid.

The [comparison-law construction](parity-moment-transport-obstruction.md) explains why those anchors alone do not close the transfer. Over the actual critical parity vacuum it retains nonnegativity of every Walsh excess, attains the source-pair lower anchors, and matches the latent quartet moment, with likelihood \(1+O(R^{-2})\) and entropy \(O(R^{-4})\). Yet every physical bond excess is zero, and the entire parity marginal outside the source supports equals the vacuum marginal. It is explicitly not the actual Gram source law. A source-law argument must use further structure of the exact kernel or response identity.

The [isolation cap](parity-isolation-ensemble-cap.md) sums every current scalar source-fan and two-hub-tree certificate after the coarse outside-normalizer estimate. Their nonbacktracking count cannot overcome the uniform factor \(5(\sinh(2\beta)/2)e^{-6\beta}\le5/16\); the normalized critical sum remains exponentially small. Exact retained Gram sectors and ensembles with a better common normalizer are outside this cap. The [determinant note](parity-pair-determinant-transfer.md) gives a genuine current lower bound and its original independent smearing, but a separate Newton-kernel shell calculation shows how one determinant factor in each pairing product can vanish. That calculation is not an Ising counterexample. All six sources passed their complete independent reviews and research-lead reconstruction; the [canonical correspondence audit](parity-spatial-response-integration-review.md) also passed. The batch is committed at ddc3326.

The complementary [actual-source cut example](parity-cut-transfer-obstruction.md) has \(m\) parallel two-edge hub paths and four distinct pendant marks. Its marked excess and source entropy stay positive, while the separating-cut excess is \(\Theta(me^{-cm})\), even though a connecting source tree has six edges. Its degrees grow with \(m\). It excludes a graph-uniform polynomial transfer to that cut, without excluding a cubic-specific estimate or a sum over all source-tree bonds. The [nonauthor audit](parity-cut-transfer-obstruction-review.md) and research-lead reconstruction passed. This supporting batch is committed at 172fc17.

## Opposite-color block contraction

The [connected-cutset theorem](../work/opposite-color-cutset-control.md) supplies a strict negative-association factor without choosing the site where a connection crosses a block. A strictly positive allocation law satisfying the lattice condition, with all full one-site conditional probabilities in \([\epsilon,1-\epsilon]\) and conditional edge odds ratios at least \(R_*>1\), has factor
\(c_m=\epsilon(1-\epsilon)[(R_*-1)\epsilon^2]^{2m-2}\)
for a connected block of size \(m\). An anchor-conditioned monotone coupling propagates its disagreement through a spanning tree. The local bounds survive marginalization, so disjoint compulsory blocks multiply their factors.

If every path for each of the two original source pairs must meet each source-free block, the theorem gives

\[
\frac{-\kappa(M_1,M_2,M_3,M_4)}{2C_{12}C_{34}}
\ge1-\prod_j(1-c_{|S_j|}),
\]

with all four independent source sums retained. This gives finite-width coexistence suppression. For \(O(R)\) macroscopic three-dimensional blocks of size \(\asymp R^2\), the explicit certificate is only \(O(Re^{-cR^2})\). A separate test pair of monotone functions shows that a polynomial universal block coefficient cannot follow from the two zero constraints alone; stronger connection-specific estimates remain possible.

The same canonical note retains the [independent-collision obstruction](colored-fk-collision-obstruction.md). On an ordered path, the deficit \(t^{2d}\) is smaller than both the independent conditioned-color collision probability \(t^d[1+d(1-t)]\) and its square by ratios tending to zero. The linear discrepancy survives four independent smearings. Each middle pivot already accounts for the entire covariance, so unconditional addition fails even under the stated bounded-susceptibility and sparse-pivot conditions. These results leave the actual joint-color and conditional-reveal identities intact. Separate nonauthor source and canonical audits of both proofs, and research-lead reconstruction, passed. The batch is committed at 9a9f2b5.

## Endpoint information limitation

The [concentrated reflected-source example](concentrated-half-source-obstruction.md) retains extensive source variance, global Gaussian source concentration, every matching susceptibility moment with the uniform \(p^2\) dependence, conditional-exponential variance, finite observed-spin energy, and the actual two-half information identities. Nevertheless the opposite fixed-endpoint expectation of normalized susceptibility diverges and reverse entropy is at least \(cM/(\log M)^5\). Independent fair sources supply the extensive scalar variance while leaving the observed laws unchanged. This is a noncubic model and lacks arbitrary-profile physical spatial comparison; it excludes an argument using only the enlarged scalar and matching package.

The [six-spin cubic ladder](cubic-ladder-susceptibility-sign.md) is a separate admissible physical calibration, with omitted couplings zero. Its opposite-endpoint expectation difference \(P_t(U_s)-P_s(U_s)\) changes sign as the defining amplitude \(s\) crosses \(1/2\), for \(s<t\). In a wholly ferromagnetic interval, dropping the corresponding entropy correction strictly underestimates the true endpoint entropy; the discrepancy already has a nonzero cubic coefficient at small amplitude gaps. Neither example refutes the full critical target. Both complete nonauthor source reviews, the saved [endpoint-pointer audit](concentrated-half-source-obstruction-review.md#endpoint-theorem-pointer-audit), and research-lead reconstruction passed. The batch is committed at 807ea71.

## Higher-replica source transport

The [local-score consolidation](../work/parity-local-score.md) now proves

\[
\|H_a\|_{L^p(\mu_J^{\otimes4})}\le Cp^2\|a\|_2,
\qquad p\ge2,
\]

for nonnegative critically dominated physical couplings. Two auxiliary-replica symmetrizations and allocation FKG reduce the centered bond products to four raw-spin pairing layers. Their spatial Hölder bound contains a summable fourth-power propagator kernel. Conditioning all but two replica factors preserves the same moment-order dependence for every term of the remainder. This gives \(\ell^2\) completion and a stretched-exponential tail; neither a signed-background extension nor ordinary exponential concentration is asserted.

The actual source lift satisfies \(d\widehat\mu_R/d\mu_J^{\otimes4}=P_R/\bar c_R\le e^{\eta_R}\). Its density ceiling and the moment theorem give \(\|H_a\|_{L^q(\widehat\mu_R)}\le C(q+\eta_R)^2\|a\|_2\). At criticality, uniformly bounded coefficients on the original window therefore have mean absolute remainder \(O(R^{3/2}(1+\log R)^2)\). The exact source-weighted squared score error plus vacuum conditional variance is \(\mathbb E_{\widehat\mu_R}H_{d/m^3}^2\), with bound \(C\|d/m^3\|_2^2(1+\eta_R)^4\). The thermal field \(d\) remains finitely supported, and cooled bounds retain the actual \(\eta_R(u)=\eta_R(0)+L_R(u)\).

For the deterministic source-mean kernel field \(k_e=\mathbb E_{\mu_R}\partial_{J_e}\log P_R\), the exact quartic identity yields

\[
m_e^3k_e+\frac{m_e^2B_{R,e}}{D_R}
=\mathbb E_{\widehat\mu_R}H_e,
\qquad
\left\|k+\frac{B_R}{mD_R}\right\|_2+\|k_+\|_2
\le C(\eta_R+2)^2.
\]

The original physical path has a global positive bond-mean floor. Finite-test duality proves the displayed summability without claiming it for either summand separately. On the original cooling window,
\(\delta_R=\mathbb E_{\widehat\mu_R}T_d-\mathcal B_d+\varepsilon_R\), with
\(\mathcal B_d=\sum_e d_eB_{R,e}/(m_eD_R)\ge0\) and critical error \(|\varepsilon_R|\le CR^{3/2}(1+\log R)^2\). The kernel term is \(-\mathcal B_d+\varepsilon_R\), so the improved uncompensated estimate is one-sided. The two leading terms still lack the comparison needed for a new full-response lower bound. Both nonparticipating source reviews, the disclosed-provenance [consolidation audit](parity-remainder-integration-review.md), and research-lead reconstruction passed. The batch is committed at `4b4fbc3`.

## Thermal information under finite change

The [thermal information theorem](../work/parity-thermal-information-transfer.md) upgrades the matching-law Fisher bound to both directed entropy losses under a finite physical perturbation. Let \(J_u=J_0+ud\) stay ferromagnetic and critically dominated, with a common positive coupling floor on the finite support of \(d\). Write \(\mathbb V_u=\mu_u^{\otimes4}\), \(\pi_u\) for its complete site-parity observation, and \(U_u\) for its conditional variance of the finite summed four-copy energy. The new remainder theorem gives \(\|U_u\|_{L^p(\pi_u)}\le Cp^4\|d\|_2^2\).

For \(s<t\), the exact data-processing gap is

\[
D(\mathbb V_t\Vert\mathbb V_s)-D(\pi_t\Vert\pi_s)
=\int_s^t(u-s)\mathbb E_{\pi_t}U_u\,du.
\]

The reverse gap uses \(t-u\) and \(\pi_s\). The spatial determinant bound transports the conditional variance under these actual endpoint laws. With its endpoint-matrix norms \(H,r\), the allowance is
\(Cp^4(t-s)^2\exp[\alpha(t-s)^2H^2/(1-\alpha(t-s)r)]\|d\|_2^2\), where \(\alpha>1\), \(p=\alpha/(\alpha-1)\), and \(\alpha(t-s)r<1\).

One baseline conditional kernel \(K_0\), independent of the unknown interpolation parameter, reconstructs \(\mathbb V_t\) from \(\pi_t\) with relative entropy equal to its forward gap. For sufficiently weak \(\varepsilon R^{-2}\) changes on \(O(R^3)\) edges, both gaps are \(O(\varepsilon^2/R)\) and reconstruction total variation is \(O(\varepsilon/\sqrt R)\), uniformly in the parameter. The observation is complete discrete parity, not its continuum white noise or the positive source-conditioned law. The original staircase is outside the proved sufficient regime. The [independent source, canonical, and pointer audit](parity-thermal-information-transfer-review.md) passed. The batch is committed at `5373d2e`.

## Full-window entropy fraction

The [full-window retained-cost theorem](../work/query-full-window-cost.md) replaces the centered resampling boxes by clipped rectangles with an optional pendant edge. A separate protected interior edge supplies the retained witness even for a target edge at the midpoint-defined boundary. The relevant ambient plaquette can extend outside the window; the retained edge cannot. With \(\kappa_*=t_c^{152}/4^{76}\), the overlap bound is 600 and

\[
\mathbb E B_{W_R}^\square\ge\frac{\kappa_*}{600}\mathbb EN_{W_R},
\qquad
\mathbb E\mathcal M_{W_R}^{\rm ret}
\ge\frac{c_\square\kappa_*}{600[2-\bar v_c(\tau)]}S(\tau).
\]

The independent seed can be marginalized without changing the complete-record likelihood ratio or relative entropy. Thus this is a fraction of the original policy's actual entropy term. At the original staircase its lower limiting coefficient is \(c_\square\kappa_*/[600(2-v_c)]>0\), and
\(\sqrt{\tau_R}\mathbb EN_{W_R}=o(\mathbb E\mathcal M_{W_R}^{\rm ret})\).
Both statements also hold for the larger observer. The full correction is its retained mean times \(1+O(\sqrt{\tau_R})\).

The same 600 disjoint-domain classes give a full-count exponential moment and a same-record joint tail. They do not give a high-probability fraction of the deterministic actual entropy term. A useful retained-cost upper fraction below one and the sign of the compensated bracket remain open. The research lead's [nonparticipating source review](full-window-retained-cost-independent-review.md), the separately disclosed contributor's canonical audit, and the exact pointer checks passed. The batch is committed at `f751dd2`.

## Exact isolated tree budget

The [exact sector theorem](../work/parity-tree-sector-budget.md) sums every specified isolated two-hub tree sector while retaining the complete exterior partition ratio. Adding label-two features on its boundary gives an exponential Gram gain through a complement-symmetric positive-matrix inequality. The component of label-one edges containing the probe still identifies the tree, so the enlarged families remain disjoint. Exact conditional sector parity odds and a diameter-based boundary count make this gain uniform even for densely folded trees.

Each averaged exact sector has a positive bounded local four-replica deletion representation on the same vertex set. A fixed finite collection passes to the actual critical or cooled state before positive exhaustion of all trees. Thus, with every original source weight and normalization retained,

\[
\mathcal I_R^{\rm tree}(u)\le Ce^{-cR}\delta_R(u;W_R)
\]

throughout the original cooling path. The exact isolated source-fan ensemble similarly contributes at most \(Ce^{-cR}\bar c_R(u)\). No tree counting or coarse exterior-ratio replacement remains in this bound. Richer sectors that already include further incident features, a different connected geometry, or another nonlocal construction remain available. The full actual response is not exponentially upper-bounded. The [complete review and transfer audit](parity-exact-tree-sector-review.md) distinguishes its matrix-development contributor from the separate research-lead independent manuscript audit. All passed; the batch is committed at `8d46858`.

## Source conditioning and overlap capacity

The [source-conditioned color example](source-conditioned-color-obstruction.md) shows that the actual plus-connection tilt can destroy allocation FKG on an induced square. Two pendant probes then have strictly positive opposite-color connection covariance under that tilt. Four independent positive source groups preserve the obstruction, exact original normalizers, and a nonzero joint opposite-color event. This does not invalidate the primary admissible-history theorem: conditioning on the union of alternate routes forgets information retained by a legal complete exploration transcript.

The [squared-overlap capacity example](overlap-capacity-fourpoint-obstruction.md) disproves the coefficient-one replacement \(-\kappa\ge2v^{\mathsf T}K_B^{-1}w\), with \(K_B=(G(u,v)^2)_{u,v\in B}\) and a two-site pivot set, on an induced fourteen-vertex cubic graph at unchanged uniform coupling. The omitted even conditional mode gives exactly its strict excess. The complete nonlinear correction was already known; the new scope is four distinct source groups, independent positive smearing, and the uniform-coupling induced cubic realization. Both examples hold at bond strength \(\beta_c\), without claiming a counterexample in the full critical lattice. Both [color](source-conditioned-color-obstruction-review.md) and [capacity](overlap-capacity-fourpoint-obstruction-review.md) nonauthor reviews and their scoped pointer audits passed. The batch is committed at `c7f7ed2`.

## Fixed-strength sparse plane transport

The [symmetric sparse likelihood theorem](../work/symmetric-sparse-plane-likelihood.md) uses physical spatial comparison beyond the scalar matching package. In any reflected critically dominated signed background, a single reflected pair of admissible rung changes at heights \(\pm a\) has complete-plane chi-square cost \(O(a^{-2})\) and a fixed bounded density range. Iterating at the actual preceding profiles, then separately restoring pairs from the final canonical background, gives both density directions under the sufficient moment condition

\[
\sum_{j\ge1}e^{8\beta_c(1-1/p)(j-1)}a_j^{-2/p}<\infty,
\qquad p\ge2.
\]

At \(a_j=D\lceil e^{j^2}\rceil\), both centered likelihood moments of each fixed order \(p\ge2\) are \(O_p(D^{-2})\), and both directions of every finite Rényi order above one are \(O_p(D^{-2})\). The inverse density is integrated under the final plane law. Geometric heights \(Dq^j\) suffice at order \(p\) if \(\log q>4\beta_c(p-1)\). Infinite unit-strength changes are allowed, even when the complete Gibbs laws are singular.

The matching-law susceptibility theorem and either actual density's second moment give

\[
\mathbb E_{\rm opposite}|U_N/V_N-1|^r
\le C_r(1+B_2/D^2)^{1/2}N^{-1/2}[1+\log(2N)]^{3/2},
\qquad r\ge1.
\]

The susceptibility remains defined in its own baseline, the profiles may stay fixed as \(N\) grows, and the conclusion holds in both directions. This is an \(r\)-th moment rate, so the norm has exponent \(-1/(2r)\). Geometric \(q>e^{4\beta_c}\) already suffices for all these transported fixed moments. Dense or nonsymmetric profiles and the homogeneous fixed-strength endpoint remain outside the result. The [nonparticipating source and canonical audit](symmetric-sparse-plane-renyi-review.md), [second technical review](symmetric-sparse-plane-renyi-second-review.md), and research-lead reconstruction passed. The batch is committed at `c9ebd8c`.

## Full-kernel charged-leg continuation

The [charged-leg theorem](../work/parity-charged-leg-response.md) supplies a certificate outside the isolated-tree obstruction. In the complete averaged Gram form, three auxiliary charge shifts cancel their signed overlaps into the derivative of the ordinary star product. All incident features, the vacuum parity normalizer, and the four original independent source weights remain. The direct-sum Cauchy--Schwarz bound gives a normalized certificate \(0\le z_R\le\delta_R\).

Both denominator masses can be compared to the same averaged star mass. The unchanged staircase suppresses one ordinary leg while the other two retain their critical upper bounds. This yields

\[
\int_0^{\tau_R}z_R(u)\,du\ge cR^{-6},
\qquad
\frac{\int_0^{\tau_R}z_R(u)\,du}
{\int_0^{\tau_R}\delta_R(u;W_R)\,du}\ge cR^{-7}.
\]

These statements concern capture by the new certificate; the total logarithmic loss already has a larger lower bound. Its separate critical-endpoint inequality still contains the ordinary-leg response sum. No polynomial endpoint collar floor or pointwise fraction along cooling is proved. The [nonparticipating proof review](parity-charged-leg-certificate-review.md) and [disclosed-contributor transfer audit](parity-charged-leg-integration-review.md) passed. The batch is committed at 4b310b1.

## Polynomial sparse transport continuation

The [new physical-plane theorem](../work/polynomial-sparse-plane-transport.md) uses whole-profile reflected affinity and the tail budget

\[
q_n=2K_{\rm IR}^2\sum_{i,j>n}
\frac{|\delta_i\delta_j|}{(a_i+a_j)^2}.
\]

Finite \(q_0\) constructs both actual square-root density limits, identifies the canonical laws, and gives mutual absolute continuity and probability transport of the matching finite-source susceptibility. Summable \(q_n\) bounds both relative entropies. Polynomial heights \(D\lceil j^s\rceil\) give entropy \(O(D^{-2})\) for \(s>3/2\) and every prescribed susceptibility moment of order \(r\ge1\) for \(s>r+1\). The latter follows from squared Hellinger event tails and the optimized matching-law stretched-exponential tail.

Near-linear heights \(D\lceil j(1+\log j)^\gamma\rceil\), \(\gamma>1/2\), already give equivalence and probability transport. The single subexponential profile \(D[j+\lceil e^{(\log(j+1))^2}\rceil]\) supports both entropies and all fixed susceptibility and positive-part log-likelihood moments. Neither example receives a likelihood power-moment assertion from this proof; the earlier stronger Rényi theorem retains its own spacing condition. The homogeneous row endpoint remains outside the finite quadratic budget. The [nonparticipating proof and canonical review](polynomial-sparse-plane-transport-review.md) and [development-participating technical review](polynomial-sparse-plane-transport-second-review.md) passed. The batch is committed at cea3ad1.

## Certified transcript continuation

The [admissible record theorem](../work/admissible-transcript-budget.md) retains the actual joint-color law and exact source-connection normalizer. Every complete successful cylinder contains a queried open source path, so allocation finite energy and the conditional FK bound give an exponential atom cap. Marking all four original endpoints retains the weighted enumeration budget \(\mathcal N_\pi\), rather than a cardinality under a substituted endpoint law.

At source separation at least \(\rho R\), the selected signed contribution is at most \(C\mathcal N_\pi R^4e^{-\rho kR}\). The original star lower bound cancels the pair normalizers in its ratio to the actual deficit and gives \(C\mathcal N_\pi R^6e^{-\rho kR}\). Thus subexponential weighted families capture a vanishing fraction of the actual deficit. This does not restrict implicit aggregation over exponentially many histories, assume positivity of each summand, or construct an infinite-volume transcript law. The fixed-scale large-box tail is taken before the mesh limit; independent policy seeds are conditioned on first. The [independent complete proof and transfer review](admissible-transcript-mass-review.md) passed. The batch is committed at e14b4c4.

## Actual-source sign continuation

The [combined sign theorem](../work/parity-source-remainder-sign.md) retains the positive projected source lift. On every finite tree, exact edge-vector conditioning and the four independent weighted source sums give

\[
\mathbb E_{\widehat\mu}H_B
\ge(x_B-m_B)^2(x_B^2+2m_Bx_B+3m_B^2)\ge0
\]

for every even character. On a general graph, a fused source instead identifies the bond remainder with \(m_e^3/(4m_f)\) times the conditional covariance discarded by the full parity observation. That positive semidefinite covariance matrix can have negative off-diagonal entries. A strongly coupled complete-graph calibration gives an exact negative value; an exact pendant construction preserves the entire physical core lift while separating all four source marks and leaving the probe disjoint.

The companion four-cycle calculation remains positive throughout its coupling interval, even where its source Walsh coefficient changes sign. The negative example is noncubic and outside critical domination; neither calibration decides the original critical cubic sign. The [nonparticipating structural review](parity-source-remainder-sign-review.md) and [separate nonparticipating cycle review](parity-cycle-remainder-sign-review.md) passed, with development contributions distinguished.

## Compensated retained-cost continuation

The [new compensation theorem](../work/retained-cost-compensation.md) retains the cooled deleted mean in the original entropy identity. Cavity monotonicity makes its contribution helpful in the one-sided difference, without a uniform thermal modulus for perforated graphs. With the original record law and \(\epsilon_e=\tau^{-1}\int_0^\tau[v_c-\nu_e(u)]\,du\),

\[
\delta_0\ge
\left[S(\tau)-\mathbb E\sum_{e\in W_R}
\min\{\ell_e(F),\epsilon_e\}\right]_+.
\]

The sharper integrated minimum and explicit clipped prediction and distance observers are retained. Their full-vacuum fallback is exactly \(B_0^{W_R}(\tau)/\tau\). Each queried edge has the exact thermal cost \(\epsilon_e\). The original plaquette witnesses then save a fixed positive fraction of actual \(S\) from the old correction; the actual cap also discounts the baseline retained mean by a fixed fraction for small \(\tau\). Retained bridges admit an exact additional refund, with the original policy and entropy unchanged.

The old raw retained-loss lower floor remains true but does not obstruct this net compensated improvement. The remaining aggregate cap's useful upper fraction of \(S\), and the bracket's sign, are still missing. The [genuinely nonparticipating proof and canonical review](retained-cost-compensation-review.md) passed all formulas and both narrow old-result pointers. The batch is committed at 149c875.

## Ordinary-leg current continuation

The [current-bridge theorem](../work/pair-current-bridge-response.md) gives a concrete interpretation of the charged-leg endpoint sum. Under the actual pair of sourced and vacuum currents, removing a physical support bridge separates the two source marks, and

\[
-\partial_u\log G_{J(u)}(a,b)
=\mathbb E_{J(u)}^{ab,\varnothing}N_{W_R}(a,b).
\]

The complete even vacuum multiplicity is essential to the switching normalization. A credited critical current-law input and bounded finite-window tilt give actual cooled laws; complete root records converge in total variation. At criticality their outer-box distance is exactly the component escape probability, bounded by \(CR^2/L\), and the original weighted bridge statistic has error \(CR^5/L\). The four source profiles and their original pair weights remain unchanged.

The previous thermal barrier gives at least \(6\log R-C\) integrated bridges on each leg. This is an interpretation of the existing mass loss, not a new endpoint estimate. The companion finite induced cube with four source leaves has all three leg responses increasing during cooling from uniform \(\beta_c\) to \(\beta_c/2\), although its three-edge cooling cut is complete and source-excluding. Thus a coefficient-one endpoint transfer needs more than those structural properties. The original thick critical collar still requires an averaged support-bridge lower bound. The independent current and cube reviews and the disclosed-contributor transfer audit passed; this batch is committed at `57c6618`.

## Actual-source information continuation

The [source parity theorem](../work/parity-source-information-transfer.md) uses the actual positive lift \(\nu_u=\mu_u^{\rm src}K_u\). The conditional kernel is the matching vacuum kernel because the source density is parity-measurable. A positive Gram comparison supplies common support, and the source Fisher loss is exactly \(\mathbb E_{\mu_u^{\rm src}}U_u\). Optimized moment and vacuum-density transport gives a fourth power of the logarithmic source ceiling, rather than its exponential.

The unchanged physical cooling up to \(\varepsilon R^{-2}\), for sufficiently small fixed \(\varepsilon>0\), has ceiling \(O_\varepsilon(1+\log R)\). One critical vacuum kernel reconstructs every endpoint source lift with both reconstruction KL divergences \(O_\varepsilon(\varepsilon^2R^{-1}(1+\log R)^4)\) and total variation \(O_\varepsilon(\varepsilon R^{-1/2}(1+\log R)^2)\). The two source entropy gaps use their different endpoint source laws; both reconstruction directions use the same endpoint source parity law. The small Fisher estimate uses the normalized parameter, and no deficit-ratio limit or prescribed-staircase conclusion is inferred. The [nonparticipating complete proof and promotion audit](parity-source-information-transfer-review.md) passed; this batch is committed at `e11eeff`.

## Critical neutral-root continuation

The [neutral-root comparison](../work/neutral-root-deletion.md) constructs the same uncolored submeasure in the critical vacuum root law and its deletion mixture under the original complete record. For any fixed finite root set \(B\),

\[
\left\|\mu_{c,B}-\mathbb E_{\zeta_0}\mu_{c,F,B}\right\|_{\rm TV}
\le\nu_{R,\mathrm{crit}}(K\cap B\ne\varnothing).
\]

The deleted kernel is the actual critical vacuum pair conditioned on zero counts on \(F\), with positive normalizer \(a_F^2\ge e^{-2\beta_c|F|}\). Countable complete-root records give total variation, and the countable queried-set mixture removes any need for a uniform normalizer or a query-count moment. The comparison concerns uncolored vertex unions and supports, although exact colored vacuum records establish their convergence.

Switching yields squared-correlation loss at most \(\min\{p_x,p_y\}\). The shifted-charge calculation retains an additional split sector, so it does not improve this to two-root occupation. The new critical-law audit supersedes the earlier finite-law-only scope; it does not allow a positive-time background with the baseline record law without an additional transport argument. The [nonparticipating review and critical upgrade audit](neutral-root-deletion-review.md) passed.

## Cavity compensation continuation

The [cavity refinement](../work/cavity-retained-compensation.md) subtracts the exact response caused by cooling each edge alone. On \(0\le z\le v_c\), its increasing integrated envelope is bounded by the affine cap

\[
\varphi_e(z)=\alpha_\tau z+\min\{(1-\alpha_\tau)z,\rho_e\}
\le\min\{z,\epsilon_e\},
\qquad \alpha_\tau\le\tau/2.
\]

The original-law score bounds the mean linear part by \(\tau\mathbb E N\); the remaining clip records cooling induced by other edges. The exact queried contribution and original entropy term are unchanged. The accepted clock comparison additionally controls off-edge covariance differences by deletion differences of two-propagator products, giving an integrating-factor and matrix interface. Its coarse \(\exp(CuR^2)\) envelope does not close the original staircase. That limitation is not a lower bound on the actual compensation. The useful upper fraction of actual entropy remains missing. The [nonparticipating proof and canonical audit](cavity-retained-compensation-review.md) passed; this batch is committed at `cd20a3f`.

## Whole colored-cluster continuation

The [complete-domain identity](../work/colored-cluster-domain-control.md) sums internal configurations before estimating geometry. At a fixed complete first plus cluster \(S\), its exterior is a ferromagnetic duplex after flipping one layer. The partner deficit is exactly \((\Delta_S-\mathcal R_S)/2\), with positive domain-deletion loss and positive rung response. Fixed-\(S\) exterior allocation FKG and opposite-color pair negative covariance survive, but do not pass to source-only conditioning or a mixture over \(S\).

The retained boundary factor \(\prod_{\partial S}\operatorname{sech}^2\beta\) gives an exponential sum for all induced paths. A [marked-tree extension](../work/sparse-defect-cluster-sum.md) includes every complete induced domain with \(b(S)+c(S)\le(|S|-1)/4096\), all internal FK configurations, and every compatible history. Its size tail is \(2^{15}(99/100)^L/(1-99/100)\). This is implicit aggregation beyond the earlier explicit transcript-count budget.

The [critical nonpercolation proof](../work/colored-cluster-nonpercolation.md) first proves finite energy of the integrated plus-bond marginal. Stationarity, the credited Burton–Keane bond theorem, and the critical propagator upper bound then exclude infinite clusters of either color without assuming a connection/correlation equality in advance. Joint complete-cluster laws for fixed finite typed roots converge in total variation, as do the actual four-mark conditioned law and its bounded signed deficit measure. The resulting exact infinite connection identity and the disappearance of the moving outer boundary are consequences of this passage.

For the unchanged sources at separation \(\rho R\), the actual full source cluster therefore has induced branch-plus-cycle density above \(1/4096\) with probability at least \(1-CR^2(99/100)^{\rho R}\). The complementary sector contributes at most \(CR^6(99/100)^{\rho R}\) of the actual positive deficit, with no uncounted infinite or escaping sector. The high-defect sector's deletion-minus-rung balance remains to be estimated; no positive macroscopic amplitude follows. The separate [domain](colored-cluster-domain-control-review.md), [sparse](sparse-defect-cluster-sum-review.md), and [nonpercolation](colored-cluster-nonpercolation-review.md) nonparticipant audits passed.

## Homogeneous physical-color continuation

The [physical-spin coupling](../work/homogeneous-physical-color-transport.md) uses monotone color bonds and a majority root sign in each enlarged cluster. Both physical marginals are exact. The orientation cost is bounded by mergers of old observed components, giving a double sum of actual cross-layer correlation increments. A new two-point transverse telescope makes that sum explicit for the homogeneous unit line shift.

On the full observed strip at depths \(0\le r\le R\) and transverse coordinates \(|x|\le L\), the Jeffreys divergence is at most

\[
24\beta_cK_{\rm IR}(R+1)^2[1+2H_{2L}].
\]

This controls fixed-strength homogeneous endpoints and every intermediate deterministic row profile, uniformly in finite segment length. It does not bound the entire infinite strip or plane. Sequential conditioning would destroy the fair-cluster-root step and cannot be inserted without a new argument. Both [primary](homogeneous-physical-color-transport-review.md) and [second](homogeneous-physical-color-transport-second-review.md) independent reviews passed; the batch is committed at `7d045d0`.

The separate [full-plane interface note](full-plane-hilbert-endpoint-interface.md), committed at `6a2e0c9`, credits the peer homogeneous reflected construction and weighted vacancy estimate. The one-half density \(u/a\) and paired density \(u^2/b\) have different entropy orders; a signed twist retains its frustrated holonomy. Minimal increasing envelopes of dense linear scores grow linearly, and normalized nonzero fixed-strength exponential scores have exponentially growing envelope cost by actual finite energy. These checks prevent an unsupported endpoint import while leaving a theorem using additional spatial structure open. The [nonparticipating interface review](full-plane-hilbert-endpoint-interface-review.md) passed.

## Critical bridge floor continuation

The [reflected endpoint theorem](../work/pair-critical-bridge-floor.md) resolves the previously missing polynomial floor in the unchanged original thick collar. Allocation FKG gives a multiplicative inequality for reflected spin differences; axial reflection positivity and the critical envelopes give a decrement bound \(g_m-g_{m+1}\ge cg_m^2\). A minimal distant anchor and the switched four-spin determinant transfer it to each original source pair. Summing the normal-depth factor along a three-segment coordinate path yields

\[
\mathcal L_R(a,b)\ge cR^{-8},\qquad
\sum_{e\in W_R}\Lambda_{R,e}\ge cR^{-8},\qquad
\delta_R(0;W_R)\ge cR^{-27}.
\]

The actual current bridge expectation has the same power-eight lower bound. All original profiles, the already chosen arbitrary cubical union, the thermal collar, tangent coordinate, and prescribed staircase remain. This does not locate the large integrated response at criticality or give a nonzero continuum fourth amplitude. The [fresh proof and transfer review](pair-critical-bridge-floor-review.md) passed; the batch is committed at `668c45c`.

## Conditional information floor continuation

The [pointwise parity theorem](../work/parity-conditional-information-floor.md) uses separated two-site blocks on complete four-copy parity fibers. Four mixed Walsh characters and finite energy prove \(\operatorname{Var}(B_d\mid p)\ge(e^{-88\beta_c}/18)\|d\|_2^2\) almost surely for finite real \(d\) and \(|J_e|\le\beta_c\). The lower bound survives averaging under the original source law. Conditional convexity gives both directed source entropy gaps, both reconstruction KL floors, and a conditional affinity upper bound without a source-ceiling cost.

At the original cooling endpoint, \(s_R^2|W_R|\ge cR\). Reconstruction through the fixed critical vacuum kernel therefore has total-variation error at least \(1-e^{-\kappa R}\to1\), and both reconstruction KL divergences are at least \(cR\). The weak initial reconstruction theorem remains valid, but its fixed-kernel mechanism cannot extend to the prescribed staircase. Necessary smallness of the actual coupling difference in \(\ell^2\) concerns these physical baseline kernels; other adaptive kernels are not excluded. The [nonparticipating proof and transfer review](parity-conditional-information-floor-review.md) passed; the batch is committed at `2ab80db`.

## Normalized rung continuation

The [rung estimate](../work/cluster-rung-compensation.md) bounds the positive exterior response after multiplication by its exact boundary normalization. The two controls are the normalization loss times the deleted-domain propagator, and an ordinary-temperature boundary Green kernel with coefficient \((1-e^{-2B_v})/2\). Their original-source average keeps the full finite deletion-minus-compensation comparison, with no guaranteed positive sign and no unrestricted infinite counterfactual sum.

For sectors independent of the last two realized marks, the already paid boundary envelope gives \(|D_{\mathcal A}|\le F/q_{12}\). The actual whole critical sparse sector consequently has absolute signed contribution at most \(CR^2\theta^{\rho R}\), \(\theta=99/100\). Its relative bound is \(4q_{34}F_\gamma/\bar c\), improving to \(CR^5\theta^{\rho R}\) if the original second pair also has source-scale separation. Fixed-source exhaustion and both physical normalizers remain. The [nonparticipating proof and transfer review](cluster-rung-compensation-review.md) passed; the batch is committed at `5c48765`.

## Positive exploration continuation

The [source-cluster drift theorem](../work/source-cluster-exploration-drift.md) retains the actual four-mark source law and legal endpoint-before-edge histories. Conditional association in the original history law makes the source-query bias \(\alpha_t\) and partner-posterior drop \(d_t\) nonnegative. Completing the first source cluster gives \(\mathbb E^A\sum_t\alpha_td_t=q_{34}\delta\), with the original deletion-minus-rung correction included. Its bounded transform \(\mathcal H=1-\exp(-\sum_t\alpha_td_t)\) satisfies

\[
\frac\delta2\le\frac{\mathbb E^A\mathcal H}{q_{34}}\le\delta,
\qquad
\frac{\mathbb E^A[\mathbf1_{\mathcal A_\gamma^c}\mathcal H]}{q_{34}}
\ge\tfrac12(1-CR^6\theta^{\rho R})\delta.
\]

Predictable crossing gives all factorial moment bounds and the one-half comparison. Critical nonpercolation supplies an almost-surely finite exploration, without an expected-length hypothesis. These positive selected certificates are different from signed coarse-cluster sectors. Source-only FKG is still not used.

The actual squared query-bias budget \(\mathcal J=\mathbb E^A\sum_t\alpha_t^2\) is of order \(\log R\). For the query-time law weighted by \(\alpha_t^2/\mathcal J\), the remaining target is \(\mathbb E_\Pi(d_t/\alpha_t)\ge cq_{34}/\log R\). The exact identity would then give a positive normalized deficit. No such lower bound is known; complex cluster geometry after source certification contributes no drift. The [fresh proof and transfer review](source-cluster-exploration-drift-review.md) passed; the batch is committed at `d82edb7`.

## Weighted plane continuation

The [complete-plane theorem](../work/weighted-whole-plane-transport.md) extends the exact physical-color majority coupling to real weights. With \(v(r,x)=e^{-\zeta r}[1+\log(1+|x|)]^{-p}\), \(\zeta>0\), \(p>1\), the total observation weight is infinite while the transverse telescope bounds its expected disagreement cost. One coupling has \(o((\log L)^p)\) physical discrepancies in width \(L\) at every fixed depth, almost surely and in mean.

Truncating any admissible row profile to \(|z|\le N\), including the homogeneous unit-strength profile, gives weighted transport error at most \(C[\log(2+N)]^{-\eta}\) for every \(0<\eta<p-1\), uniformly in the profile. All physical spins and their exact normalized laws remain. This does not establish absolute continuity, a finite unweighted disagreement count, or complete-plane unweighted entropy. The [nonparticipating proof and transfer review](weighted-whole-plane-transport-review.md) passed after adding measurability to the test-function corollary; the batch is committed at `7bbb5bc`.

## Physical energy record continuation

The [energy-record theorem](../work/parity-energy-record-reconstruction.md), committed at 2041fbb, repairs reconstruction of the original source lift throughout its prescribed cooling interval. Given complete parity and total four-copy collar energy, the cooling tilt is constant on each fiber, so one critical conditional kernel is exact. Quantization gives uniform KL, total-variation, and normalized-coordinate Fisher bounds.

Conditional energy anti-concentration proves that vanishing-error deterministic records require at least \((1/2-o(1))\log R-O(1)\) additional nats. Exact energy uses at most \(3\log R+O(1)\). Acquiring a sufficient record by deterministic adaptive queries with bounded physical support has order \(R^3\), even after compression; expected subvolume acquisition leaves error tending to one. The observed source score remains and the leading thermal cancellation is still unestimated. The [fresh complete and canonical review](parity-energy-record-reconstruction-review.md) includes the single-vertex acquisition clarification.

## Query response and spatial continuation

The [arm-response theorem](../work/legal-query-arm-response.md) and [spatial theorem](../work/source-query-spatial-spread.md), committed together at b13b82d, retain the actual squared-bias source law. An allocation-star kernel or one history-selected four-arm event lower-bounds partner response. At eligible edge queries, the no-alternate-route factor also bounds source bias and cancels to give \(\alpha_td_t\ge c_\beta\alpha_t^2\theta_t/(1-p_t)\). The required arm-frequency lower bound is not yet proved.

For one radial policy, the maximal legal interior history reduces to ordinary pinned magnetization at the original coupling. The posterior bound \(a_{N_r}\le Cr^2/R\) and restarted entropy imply a positive limiting fraction of the same query measure beyond \(R^a\), for every fixed \(0<a<1/2\). This does not identify an arbitrary first exit with the final interior query or supply partner response. The separate [arm](legal-query-arm-response-review.md) and [spatial](source-query-spatial-spread-review.md) nonparticipant reviews passed the full proofs and exact canonical pointers.

## Coexistence information continuation

The [two-source theorem](../work/two-source-exploration-entropy.md) proves the necessary two-color legal-history association and constructs a shared product predictor from the original source posteriors. Its explicitly normalized transcript law \(\mathbb Q\) obeys

\[
\operatorname{TV}(\mathbb P^\cap,\mathbb Q)\le\delta,\qquad
-\log(1-\delta)
=D(\mathbb P^\cap\Vert\mathbb Q)
+\mathbb E^\cap\sum_t[-\log z_t]
\ge4\mathbb E^\cap\sum_t\alpha_t^A\alpha_t^B.
\]

The initial mark law, cemetery outcome, and possible nontermination are retained. The prediction uses one shared history, not independently sampled source clusters. Both squared self-bias budgets remain of order \(\log R\) when \(\delta\le\delta_*<1\). A stopped variational bound transfers the pointwise spatial cap to coexistence: one observed fair color-order policy gives positive exterior fractions on every fixed power scale below \(R^{1/2}\). Critical boundary magnetization also gives divergence of both unnormalized budgets outside balls of radius proportional to \(R\), without a rate or positive normalized fraction there.

The remaining geometric input is a lower bound for the simultaneous opposite-source response at the same queries. Two separate large budgets do not supply it. The [complete independent review](two-source-exploration-entropy-review.md) records the exact transcript and conditioning scope.

## Root-information continuation

The [root-information theorem](../work/majority-root-quadratic-information-obstruction.md), committed at b7bfc28, derives the exact quenched and annealed fair-root likelihoods. A rare coherent-merger example has finite squared pair increments, FKG, uniform finite energy, and finite costs for all the accepted logarithmic weights, yet singular complete laws. Its equality hyperedges lack the actual independent pair-Ising color structure and violate the ferromagnetic fourth-cumulant sign.

For finite ordered ferromagnetic pair-Ising laws, the same note proves the full-graph quadratic entropy bound \(\operatorname{Jeffreys}\le\cosh^2B\sum_{\mathrm{changed}\ e}(\Delta G_e)^2\). The sum cannot be replaced by remote observed-plane pairs merely by marginalization. The [independent proof and canonical review](majority-root-quadratic-information-obstruction-review.md) retains this distinction; actual complete-plane entropy and absolute continuity remain open.

## Even correlation increment continuation

The [all-order Wick-increment theorem](../work/wick-increment-comparison.md) resolves the higher-correlation step for actual ordered ferromagnetic pair-Ising laws:

\[
0\le\Delta G(A)\le\Delta W(A)
\le\sum_{\{i,j\}\subset A}\Delta g(i,j)W_1(A\setminus\{i,j\}).
\]

The normalized clock character filter and labeled-matching identity give a positive monotone recursion for \(W_J(A)-G_J(A)\), with exact coefficient \(2^{m-1}-1\). Repeated physical labels, finite observed marginals, finite nested free color domains, and fixed-list critically dominated limits are covered. No general higher-Ursell theorem is assumed.

The remaining likelihood step retains the actual correlated reference density. Even for independent ferromagnetic pairs, its omission can turn vanishing true relative entropy into an exponentially growing uniform-reference norm. Conditional random-domain averages also retain their conditional propagator products. The [complete independent review](wick-increment-comparison-review.md) keeps these limits separate from the proved moment comparison.

## AS transfer continuation

The [source-law boundary](../work/as-source-law-transfer-boundary.md) credits the peer's all-strength theorem with its actual pair-plus-vacuum law and exact normalization. The valid conditioning cost \(\mathfrak B_R\) covers an augmented first-pair component and a deficit-loss tilt. It fails as blanket domination of the original collision component: actual critical induced-tree atoms in the four original profile patches give a ratio at least \(cR^{-8}(\coth\beta_c)^{cR}\).

At every fixed \(R\), finite inverse mass and injectivity of the weighted covariance operator give \(\lim_{t\to\infty}t(H_R-L_R)=\sup_{t>0}t(H_R-L_R)=1/r_R\ge1\). This excludes an unrestricted vanishing relative strengthening of the peer's conditional absolute result. Specific-observable transfers and declared finite strength windows remain possible; no original stopping-entropy upper fraction follows. The [independent review](as-source-law-transfer-boundary-review.md) records the actual critical atom, normalizer, and spectral scopes.

## Next research input

For the bulk, the polynomial bridge floor still vanishes at large scale. The new arm and shared-prediction certificates specify two geometric targets: a sufficient arm frequency under the actual squared-bias law, or a positive mutual-response budget before certification. Spatial self-information now extends to power scales and has unnormalized macroscopic divergence, but does not supply that overlap. Separately, the cavity refinement leaves a clipped interaction term needing a useful upper fraction of actual entropy. The AS boundary excludes the proposed blanket component-law and unrestricted relative-strength transfers while retaining more specific possible estimates. No profile, critical law, or prescribed staircase has been replaced.

The parity route retains its global \(\ell^3\) response budget and actual-source \(\ell^2\) compensated-kernel budget. The leading energy shift and pair-covariance term still need quantitative comparison. Tree and cycle positivity do not settle the original critical source's remainder sign. Parity alone fails for the fixed critical decoder at the prescribed staircase; the additional physical energy record now gives exact recovery there with optimal logarithmic retained information and volume-order local acquisition. That reconstruction does not estimate the observed source score or extract the original spin fourth amplitude.

For the defect, fixed-strength susceptibility transport reaches near-linear reflected profiles in probability and polynomial profiles in each fixed moment under their respective hypotheses. A single subexponential profile supports every fixed order. The new weighted physical-spin coupling covers the complete plane and quantifies finite-source convergence; absolute continuity and unweighted entropy need additional control. Longitudinal localization retains a growing junction covariance before the native inverse-square tail can be identified. Extreme hole fugacity recovers interval normalization without deciding its large-length cost. The native second inverse-gap endpoint, logarithmic complete-plane endpoint entropy and ribbon tension, shape Ward identification, fourth pressure differentiability, and a renormalized dense continuum theory remain open.

The [query-information integration review](query-information-integration-review.md) audits this continuation's navigation and scope. Earlier integration reviews, including the [endpoint and positive exploration review](endpoint-positive-exploration-integration-review.md) and [critical cluster and source review](critical-cluster-source-integration-review.md), retain their historical batch scope. Promotion and navigation did not rerun old calculations or completed proofs. Full-mesh bulk convergence, every Schwartz moment, the existential pure-power normalization, non-Gaussianity, and full Möbius covariance remain the unchanged completion requirements. The complete research goal remains unresolved. On 2026-10-09, Owner requested that this batch be committed, all subagents stopped, and the goal then paused.
