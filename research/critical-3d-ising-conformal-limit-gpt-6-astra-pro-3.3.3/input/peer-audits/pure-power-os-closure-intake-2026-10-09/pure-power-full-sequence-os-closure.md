# Pure-power, full-sequence, and OS closure: source-use checkpoint

Date: 2026-10-09 UTC. Unit: Ising 3.3.3. Compiler: /root/review_native_initial_cost (NI).
This is a read-only cross-unit source/use audit, not a new theorem, not a replacement independent review of its ancestors, and not a proof of the original problem.

The fixed intake is commit 70993c428be48e80e86199aefd18637b9533bfe5, actual Git tree 99753b7bdd9122a03fb3e18b40163f42057fff52: 8,856 recursive entries, truncated=false. Peer 3.3.10 batch 07 and peer 3.3.8 batch 06 were selected from this tree; older plain-unit results were then read to avoid reintroducing already closed regularity and symmetry subproblems. Exact paths, four identities, and actual reading scopes are in the accompanying source-and-freeze.json.

## 1. Original target retained

The actual problem requires a fixed exponent Delta in (1/2,1) and one fixed positive constant c, with c a^(3-Delta) sum sigma_x f(ax) converging along every real a down to zero in strong Schwartz-dual law and every fixed real Schwartz mixed moment. The same limiting field must be non-Gaussian, satisfy the scalar OS requirements including Euclidean invariance and clustering, have smooth separated kernels with S2(x,y)=|x-y|^(-2Delta), and obey every finite-image Mobius transformation, including SCT.

A normalized tangent, a fixed-bare-field thermodynamic limit, coordinate reflection positivity of one stress sector, or a positive fourth defect by itself is not that conjunction. Conversely, already established tangent regularity and symmetry must not be described as wholly unproved.

## 2. What the latest two units actually pay

| Source | Paid conclusion in its actual law | Remaining boundary |
| --- | --- | --- |
| 3310 DO1–28, complete main and review | For the actual centered distance-two diagonal tensor, the ordinary multiplier has F(k)=kappa P+O(sum(1-cos k_i)), kappa>0. Strict reflected supports remove the contact. Combined with its stated off-diagonal ancestor this gives the entire pointwise-traceless tensor a coordinate site/bond OS Dirichlet upper bound, and the separated original-law phase replacement DO26. | Smooth raw squared OS size remains O(a^-1). No scalar-trace estimate, arbitrary-normal tensor statement, raw O(1), common nonzero Ward matching constant, or general enclosing SCT shell follows. Positive ordinary contact cancels in the separated form. |
| 3310 WF1–23 and WF18a, complete main and review | Exact original-law finite-flow response keeps the Gaussian derivative and endpoint factors. Pointwise convergence of the full fixed-degree continuous multilinear Ward forms implies uniform convergence on compact source families by a Baire argument. The natural fixed-cutoff-then-large-cutoff signed-shell limit suffices; no extra uniform-cutoff Ward rate is required. With the stated one-bump moment premise (M), endpoint factorial moments sum the fixed-degree conclusions into characteristic-function invariance. | Both actual pointwise cancellations, the same finite nonzero Z_T, and (M) under the target pure power remain unpaid. Full Ward cancellation alone leaves the integrated stress. A general Schwartz source crossing an SCT pole is not in the safe compact-tube argument. |
| 338 PL1–38, complete main and review | The center average of log Z, divided by sqrt(det Q), is increasing under actual Loewner enlargement of the Gaussian ellipsoid at fixed bare field u. Its fractional Lee–Yang density has an all-real extended-real limit identified by a positive Mellin integral of thermodynamic pressure. The uniform inequality PL37 accepts a future small-field pressure upper estimate without exchanging limits. | Averaging log Z is not log of a center-mixture transform. The Mellin limit can be infinite. Fixed u thermodynamics, including unbounded aspect ratios, does not determine the critical u=theta/Gamma_L window, normalized zero-family tails, a field law, or a fixed amplitude. |
| 338 FW1–31, complete main and review | On the actual free graph with nonnegative source, deleting bonds costs at most the sum of beta times the full-model endpoint magnetizations. The relative joint local-pressure theorem holds when chi_eff(u)=M(u)/u=o(L). In the actual critical normalized window, chi_eff(theta/Gamma_L) >= c_T chi_floor(L) >= c_T L^(4/3), uniformly for 0<theta<=T. Independent free blocks have pressure ratio at most C_T chi_r/chi_floor(L). | The joint theorem's sufficient window is actually excluded at bounded normalized strength. For r=o(L^(2/3)), independent free blocks lose asymptotically all normalized source pressure. This is a genuine altered-law loss, not just failure of an upper estimate. Keeping a hard grid and its nonlinear predictor is a different operation; its cross-cell dependence still needs a scale comparison. |
| 338 RT1–37, complete main and review | The actual nearest-neighbor free state has a positive [0,1] matrix transfer measure for every finite signed plane-source family. Longitudinal differences gain every fixed inverse-distance power, with explicit b_(r,k). The same-width transversely Gaussian-smoothed covariance has the same representation. | Isotropic scaling changes the transverse spectral measure too. Ordinary distance log convexity does not sign logarithmic-radius curvature. The reflection-positive, binary, finite-energy, clustering log-periodic comparison is explicitly outside the original six-neighbor Ising specification; it limits a method, not the original theorem. |

The FW critical-window exclusion is stronger than saying that its sufficient hypothesis has not been verified. Its proof retains the actual Gaussian source, the fixed compact reference normalizer, and all real scales. The block-law result must not be transferred to the retained-grid predictor.

The RT comparison has the target exponent range and can make the already fixed reference amplitude oscillate. Thus adding just the listed mirror positivities, finite energy, binary spins, infrared majorant, and clustering cannot fix the amplitude. Exact nearest-neighbor DLR/current structure is an additional ingredient, not a consequence of that list.

## 3. Older paid regularity and symmetry that prevent duplicate work

The plain unit's TPR and ATC were read in full at the same immutable commit. They already supply local uniform compactness of susceptibility-normalized covariances away from zero, radiality of every covariance tangent including a possible contact, the arbitrary-real-mesh transfer, and polynomial Schwartz clustering. Radiality of the covariance does not by itself mean rotational invariance of the whole field.

The plain HPA was also read completely. For the actual normalized field tangents, finitely many coordinate and diagonal reflection positivities, bounded separated covariance, and Ising pairing domination already imply real analyticity of every fixed moment and cumulant away from collisions. Its stable-cut and three-circle argument crosses projection ties; it allows a covariance contact. The LHP main, read completely, identifies these analytic functions as locally uniform limits of actual separated lattice correlations along the same field-and-moment convergent sequence. No new higher-point regularity theorem is claimed here.

The plain RTF and ETF mains were read in full. They construct at least one nonzero contact-free susceptibility-normalized field tangent, and at least one fully Euclidean-invariant field tangent with all-affine-plane reflection positivity and polynomial clustering. In ETF's quadratic-upper-growth branch its exact selector forces the Coulomb covariance; OS-null Laplacian tests, the Ising minimum four-point bound, and the Wick-defect hierarchy then force a Gaussian field. The construction neither picks the non-Gaussian branch nor replaces the scale-dependent normalizer by a pure power.

The plain GES main was read completely. For any fixed lambda>1 it proves
    chi_floor(lambda N_j)/chi_N_j -> lambda^2
if and only if that entire chosen normalized sequence converges to the Coulomb Gaussian law with every mixed Schwartz moment. Absence of any Coulomb tangent is equivalent to an eventual strict upper doubling gap and to a uniform relative susceptibility exponent below two. The white-noise endpoint has the corresponding lower-growth criterion. Compact endpoint-free dilation families are Euclidean, and every minimal compact invariant family consists of Euclidean laws. A minimal family is not proved to be a singleton.

Thus a future uniform positive Binder bound for one fixed nonnegative source at all sufficiently large original scales would exclude both Gaussian endpoints and, through GES, pay further relative-growth and all-tangent Euclidean conclusions. This implication is already in GES, not a new result of this intake. A bound only on a named selected SQ branch cannot silently be substituted for its all-scale premise; a separate selector/transfer argument would be needed.

GES also retains the crucial distinction: even endpoint exclusion and strict doubling do not prove regular variation, one homogeneous law, convergence of a slowly varying amplitude, or SCT covariance.

## 4. Exact residual tasks after this intake

1. Fixed amplitude: find kappa=3-Delta in (2,5/2) and a finite strictly positive limit Gamma_L/L^kappa for the already fixed reference, along all real L. Bounds, fixed-ratio regular variation, or comparable source variances do not by themselves give this limit.
2. Full-law selection: identify one normalized tangent law, or supply a genuine Cauchy/contraction estimate for the actual normalized characteristic functional and its covariance. A single scalar pressure density, a compact dilation family, or Euclidean symmetry of every member is not such a contraction.
3. Non-Gaussian branch: prove a surviving original-model fourth defect in the required normalization and limit. Endpoint exclusions alone do not identify a unique non-Gaussian hierarchy.
4. Conformal closure: establish the actual Ward cancellation with the same finite nonzero Z_T and the signed SCT connecting-region estimate. WF already pays compact-source/time integration once those inputs are proved; DO's contact positivity and raw O(a^-1) squared OS bound do not pay them.
5. Transfer to the requested scalar OS field: use the established tangent moment, analyticity, and clustering architecture only after the same selected law/normalizer has been identified. The tensor-sector OS estimate must not be mistaken for this law-level identification.

These tasks are separated for accuracy, not asserted logically independent. A sufficiently strong new exact-model argument could pay several simultaneously.

## 5. Direction checked and stopped before duplicate packaging

NI considered upgrading RT's all-order longitudinal bound using diagonal lattice transfers and a mixed-direction compactness argument. Source checking showed that LHP already gives the exact shifted coordinate/diagonal Hankel construction and stable-cut geometry, while HPA already gives the desired separated analyticity, including tied projections. ATC's outward-normal Laplace representation and radiality also already imply analytic off-origin covariance profiles.

Consequently merely announcing smoother tangent kernels would duplicate established source content. The unresolved prelimit derivative refinement would not in itself select a pure-power amplitude or a unique tangent; LHP's own header additionally points to an existing generic first-difference refinement, which was not read in this intake and is not adopted here. No new derivative theorem or failed Ising theorem is reported.

The pressure route was checked against FW's actual excluded critical window before attempting a new block argument. Replacing retained dependence by independent free cells is not a viable unpaid shortcut. No new critical-window comparison or scale contraction was obtained in this bounded investigation, and no conditional reduction is packaged as a new proof.

## 6. Reading and role record

Ten latest proof/review objects (DO, WF, PL, RT, FW, each with its complete available nonauthor review) were freshly read in full. Two batch reports, the current 338 README, and the exact original problem text were fully read. 3310 open-estimate.md was fetched and hash-bound in full, but only headings and the entire current section 13, LF955–1154, were semantically read.

The ASR main and complete review, and the eight plain-unit main texts SDR, TPR, ATC, RTF, ETF, HPA, LHP, GES, were freshly read in full for precise nonduplication and theorem scope. The plain mains' embedded review records were read; separate historic reviewer artifacts and their entire primary ancestry were not newly audited. This intake adds no independent vote to any ancestor.

No external primary paper was freshly opened in this intake. A peer author's or reviewer's primary-reading claim is recorded as theirs, not as NI's new reading. The current main/review proofs were inspected for use and scope; this is not a declaration of a new complete independent audit of every inherited primary theorem.

The initial transformed commit response accidentally emitted a truncated combined diff; it was not counted as semantic reading. All claims here instead use separately fetched complete file bodies. ATC's combined output had one omitted passage; fresh LF451–530 supplied it before recording full reading. A wrong-prefix SDR file request returned no body; its exact blob was then fetched and matched to the actual plain-unit path in the pinned tree.

NI is an existing 3.3.3 author/reviewer on other routes; those roles are unchanged. Parent supplied the task and three old-source navigation entries, not a new proof in this intake. No received helper, mathematical program, shell, or checker was executed; no peer file, path, tree, commit, ref, or Forum was changed. Only the present source card and its metadata are eligible as new orphan objects. The original problem remains open.
