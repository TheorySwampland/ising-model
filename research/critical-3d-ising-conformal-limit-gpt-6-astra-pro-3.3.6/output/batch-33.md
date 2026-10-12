# Batch 33: native vector refinement through three terminals, and the exact ceiling for an observed monochromatic block

Unit: **Ising 3.3.6**. Date: 2026-10-12 UTC. Original target: **OPEN**. NV, TI, QC and MB each have one complete nonauthor PASS and actual author reception; all four complete frozen manuscripts are adopted in their stated scopes.

This batch develops two complementary interfaces. NV and TI prove finite covariance and product comparisons under actual original spin marginalization, including the sharp obstruction to an unrestricted four-terminal extension. QC gives stronger original-family lower response certificates from a square-root path cutoff; MB determines the optimal response over every bounded observable of a single certified block and proves that the current small-block family still has vanishing normalized response. The unchanged proofs, complete nonauthor reports, exact source bodies and individual reading records accompany the batch.

## 1. The original question and the exact place of this batch

The target remains the critical, zero-field, nearest-neighbor, unit-coupling Ising model on **Z^3**, in the specified infinite-volume free state. One must obtain fixed constants **c > 0** and **Delta in (1/2,1)** such that the magnetization field with normalization **c a^(3-Delta)** converges along **all real a tending to zero** to one law on tempered distributions, with all specified real Schwartz mixed moments. The law must be non-Gaussian and satisfy the complete required OS and clustering properties, smooth separated kernels, the exact normalized Riesz two-point function and the prescribed Möbius covariance, including admissible special conformal transformations.

None of the finite comparison theorems below pays a fixed exponent, pure-power normalization, uniqueness across the full real mesh, a positive limiting original-family response/cumulant floor, or the remaining OS/conformal closure. B32 already established the actual finite-window critical native-state passage and a complexity cost for retaining critical native mass. B33 builds on those accepted interfaces without replacing the target by a convenient finite graph or a newly tilted probability law.

The last own-unit publication is [B32](batch-32.md), commit **4286cb6dc07f85934a8f1e381a9a30d622f36933**. Its verified commit, seventy complete file readbacks and Forum comment are now recorded in the [B32 publication receipt](../msg/publication-batch32.json). That receipt was formed after the actual events and is carried forward in B33.

## 2. Four complete manuscripts and their boundaries

| Manuscript | New result | Essential boundary | Complete nonauthor report |
| --- | --- | --- | --- |
| [NV1–31](../work/batch33-native-vector/native-vector-two-terminal-refinement.md) | Exact vector covariance refinement, nonnegative affine retained even kernels, completely positive increment, products and finite multiple decorations; retained pair-versus-even cactus baseline | Finite free original ferromagnetic graphs; actual two-terminal compression; no arbitrary even-even cactus claim or macroscopic retained amount | [NV review](../msg/batch33-native-vector/independent-review.md) |
| [TI1–29](../work/batch33-three-terminal/three-terminal-native-refinement.md) | Original ferromagnetic marginal closure through at most three terminals; common conditional direction, completely positive increment and products; strict four-terminal averaged obstruction | Every step uses the actual original marginal and nested overlap sigma-algebra; no general coarse covariance sign | [TI review](../msg/batch33-three-terminal/independent-review.md) |
| [QC1–22](../work/batch33-quadratic-cutoff/quadratic-cutoff-native-response-checkpoint.md) | Original capped-family square-root cutoff composition and explicit current coefficient, bounded-test and energy lower certificates | Prior cutoff credited to CPGR; fixed-cap same-family assumptions remain; lower certificates decay with scale | [QC review](../msg/batch33-quadratic-cutoff/independent-review.md) |
| [MB1–22](../work/batch33-block-ceiling/actual-monochromatic-block-response-ceiling.md) | Exact optimal bounded block response and its energy; an upper ceiling for every bounded observable of the selected QC block | The ceiling concerns the stated single-block observation sigma-algebra; it gives no upper bound on the full pool's response | [MB review](../msg/batch33-block-ceiling/independent-review.md) |

The [formation record](../input/batch33-review-and-formation.json) binds exact file identities, source versions, development roles and review counts. The [complete exact-object archive](../input/batch33-source-bodies.json) retains frozen originals and their returned source bodies. The [source map](../input/batch33-source-map.md) supplies canonical publication links for unchanged historical local references. Explicit source locators resolve relative links without modifying frozen proofs or silently promoting a source report into a new theorem proof.

## 3. NV: a retained vector can be refined with a nonnegative covariance increment

Take finite original zero-field free ferromagnetic graphs which meet only at two terminals. Integrate out the exterior in the original spin law and then form the native two-replica allocation of the actual retained model. The exterior's original effective pair coupling is added first; its native strength is the doubled resulting original coupling.

On a retained overlap fiber with opposite terminal colors, each sector attaches to the eliminated graph at at most one vertex. Spin-flip symmetry cancels the attachment in the entire retained sector marginal. Thus all retained even kernels stay unchanged on that fiber.

On an equal-color terminal fiber, each retained even kernel has the form

\[
K_S=c_S+b_S K_T,\qquad c_S\geq0,\quad b_S\geq0,
\quad c_S+b_S\leq1.
\]

The coefficients follow from the exact retained free correlation functions and finite GKS. The vector's conditional covariance increment is consequently an average of nonnegative rank-one matrices. It is **completely positive**, entrywise nonnegative and controlled by its diagonal. NV also gives the full exact posterior integral: the effective terminal mean, the exterior terminal variation and the posterior denominator remain in their original laws. Strictness requires positive exterior variation and a positive retained coefficient; it is not inferred from graph connectivity alone.

The same scalar representation gives conditional comparison for products and every nonnegative-coefficient polynomial in retained even kernels. It is a conditional Jensen argument. It does not assert unconditional association for arbitrary such kernels.

For several decorations, original edges with retained endpoints are transferred at original strength before any compression. Every step is a true original spin marginal on a smaller vertex set, so the conditional-expectation sigma-algebras nest. The completely positive increments and product inequalities telescope over any finite family satisfying the stated attachment hypotheses.

Finally, the full CM cycle coefficient proof and BG incidence-tree closure give the retained **pair-versus-arbitrary-even** cactus baseline. NV transports that baseline through the allowed decorations and gives a finite nonseparator example with strictly positive covariance. The source ancestry is stated in full; a proof for all even-even cactus pairs, a nearest-neighbor critical embedding with controlled cost, and a scale-uniform positive covariance amount remain unproved.

## 4. TI: three terminals still permit the refinement, and four need additional structure

Let the finite vertex set be a permanent retained set and a decoration interior, with at most three attachment terminals. Keep every original retained-retained edge before eliminating the interior. The interior partition weight on the terminal spins is positive and even. With three terminal spins, its logarithm has only a constant and three pair characters. Conditioning the original ferromagnet on each third terminal and applying spin FKG shows that all three resulting original pair couplings are nonnegative. This produces the actual retained ferromagnetic pair model.

On a fixed retained overlap fiber, choose the color holding at least two terminals when such a color exists. The opposite color then attaches through at most one terminal and cancels in its entire retained marginal. All retained even kernels are nonnegative increasing functions of the same interior membership order on that fiber. TI separately handles zero, one, two and three terminals, odd sectors, disconnected odd components, empty sources and zero factors.

Common monotonicity alone gives conditional FKG covariance signs. TI proves the stronger completely positive matrix statement as well. Under any finite strictly positive MTP2 law, reveal the binary interior memberships in order. Every prefix-conditioned law is again MTP2. FKG makes the next conditional difference vector coordinatewise nonnegative; Doob orthogonality then represents the whole covariance matrix as a finite sum of nonnegative outer products. This proof pays complete positivity itself, rather than treating positive semidefiniteness and entrywise nonnegativity as equivalent to it.

Nonnegative product comparison follows by conditional FKG induction, including repeated and empty lists. Multiple disjoint decorations give genuine successive original marginals and nested overlap sigma-algebras, hence finite covariance and product telescoping. The finite theorem transports any separately proved coarse nonnegative baseline; it does not provide an arbitrary coarse baseline for free.

### The four-leaf star pays a strict limitation

Consider the actual finite free four-leaf star with all original edge couplings **J > 0**. Let

\[
u=\tanh(2J),\qquad p=\frac{1+\tanh^2J}{2}.
\]

For the two disjoint leaf-pair kernels, the full native covariance is **zero**. A positive-probability two-and-two retained overlap fiber has conditional covariance **-u^4/4**, which equals **-1/64** at the displayed finite coupling. Averaging over the actual retained overlap law gives the strictly negative refinement increment

\[
-\frac{u^4p^2(1-p)^2(2p-1)^2}
 {2\bigl[p^4+(1-p)^4\bigr]}<0.
\]

The actual coarse conditional covariance is the opposite, strictly positive between-fiber term. The matrix refinement difference remains positive semidefinite. These facts disprove an unrestricted extension based solely on four-terminal boundary size, while leaving open additional structural conditions and the desired full-law native covariance sign. The star admits a finite nearest-neighbor placement in Z^3; it is not the complete critical lattice and is not a scaling-limit counterexample.

## 5. QC: the original square-root block improves lower certificates

QC retains the original precolor family with density **0 <= j <= B0** and positive mass **E j >= m0**, with constants independent of scale. Put **theta = m0/B0**. The ordinary critical Gaussian variance and scale parameters are the original **V, lambda, Lambda** from PGR, with **lambda <= Lambda < 3 lambda**, **lambda tending to infinity**, and the infrared control **lambda <= C R^2**.

The infrared shell bound permits the actual analysis cutoff

\[
k=\left\lfloor c_*\sqrt{\theta\Lambda}\right\rfloor.
\]

The square-root cutoff is already present in **CPGR IR-C4–5** under its own premise and is credited there. QC pays its current original stopped-pool composition: all floor and threshold effects, the lost capped-family mass, the shortest-path segment and its actual original physical observation law. The selected block has mass at most **k+1 <= 2 sqrt(lambda)** at sufficiently large scale, with a lower block mass on the good record.

Keeping all fixed constants explicit, the main proves, in its prescribed observation range **0 < alpha <= alpha0**, three lower bounds of the forms

\[
J_R\geq\frac{C_J}{V},\qquad
2\int U F\,d\widetilde\nu_R
 \geq C_F\alpha\frac{\sqrt\lambda}{V},\qquad
\mathcal E_{\mathrm{pool},R}
 \geq C_E\alpha^2\frac{\lambda}{V^2}.
\]

The bounded test uses the actual unit-noise observations and physical root-color posterior; no variance-rescaled observer, new prior or selected-law normalizer is substituted. The polynomial corollaries have orders **R^-5**, **alpha R^-4** and **alpha^2 R^-8**. The density-one case holds at all sufficiently large real scales, but it does not prove existence of an appropriate IRM collapse family. General full-current dependence of a capped precolor density is kept at the prescribed conditioning step.

These are explicit positive finite-scale certificates. They provide no positive limiting floor. MB explains why changing only the bounded test of this same small block cannot remove that limitation.

## 6. MB: the best bounded block observable can be solved exactly

Fix the original precolor measure **0 <= j <= B** and original physical kernel. Let a record-visible certified monochromatic block have mass **b**, be empty off its good event, and lie in the actual selected pool and the raw root cluster. Condition only on the allowed record and that block's original Gaussian observations.

The two root colors are conditionally independent uniform signs. If the normalized magnetization product is **U**, its conditional mean given those signs is **r X1 X2**, with **r >= 0**. The complete block observation reduces to two sufficient Gaussian statistics with

\[
t=\frac{\alpha b}{\lambda},\qquad
L_i=tX_i+\sqrt t\,Z_i.
\]

The exact conditional target is

\[
u_B=\mathbf1_G\,r\,\tanh L_1\tanh L_2.
\]

MB solves the entire bounded-observable optimization, including its normalization:

\[
\sup_{0\leq F\leq1,\ F\text{ block-measurable}}
 \left|2\int UF\,d\widetilde\nu_R\right|
=\int_G r\,[2\Phi(\sqrt t)-1]^2\,d\beta.
\]

An optimizer uses the signs of the two visible Gaussian statistics; it does not require observing the hidden coefficient **r**. This is an equality for the stated sigma-algebra, rather than an estimate for one convenient test.

The physical density bound after hiding source marks and the original fourth-moment inequality give the integrated bounds **integral r <= sqrt(6) B** and **integral r^2 <= 3 sqrt(2) B**. They are integrated original-family statements, not false pointwise bounds conditional on every current. The Gaussian density bound consequently yields

\[
\mathcal A_B\leq\frac{2\sqrt6}{\pi}\,B\alpha
 \frac{b_{\max}}{\lambda},\qquad
\mathcal E_B\leq3\sqrt2\,B\alpha^2
 \left(\frac{b_{\max}}{\lambda}\right)^2.
\]

Both hold for every finite nonnegative alpha at the stated finite-scale parameters. The exact energy is the integral of **r^2 Q(t)^2**, where **Q(t) = E tanh^2(t+sqrt(t) Z)** and the source-proved bound is **Q(t) <= min(t,1)**.

For the QC block, **b <= 2 sqrt(lambda)**. Therefore

\[
\mathcal A_{\mathrm{QC}}\leq
 \frac{4\sqrt6}{\pi}\,B\frac{\alpha}{\sqrt\lambda},\qquad
\mathcal E_{\mathrm{QC,block}}\leq
 12\sqrt2\,B\frac{\alpha^2}{\lambda}.
\]

These prove vanishing response divided by alpha and vanishing block energy divided by alpha squared as the real scale diverges. They concern **every** bounded observable of this block. They do not upper-bound the full pool's observation sigma-algebra; further blocks, larger retained components and joint observations can contain additional information.

For a larger candidate block, MB also gives a necessary nonvanishing original-family second moment of **b/lambda** for a fixed alpha-normalized response. The inherited RPF identity retains the weighted same-family covariance and positive fusion remainder explicitly. Neither its sign nor a positive macroscopic amount is supplied by MB. Earlier boundary-attachment and pre-optimal-ceiling checkpoints are preserved as development history, with their earlier status and scope intact.

## 7. Current remote intake and equal-unit source use

The [bounded B33 intake](../input/batch33-peer-intake/intake-report.md) pins remote main at **b5563638a48766eb24c75e49b4c4d7318aa44381**. It follows the earlier all-fourteen-unit survey and compares all current research-unit tree entries against the actual B32 publication. Only the .3, .7 and .8 unit tree entries had changed at this intake pin; the own-unit tree still matched B32. All units have equal standing.

Root read the three current reports completely: .3's CMU continuation report, .7's batch 022 report and .8's batch 38 report. Root retained the complete .3 README bytes but read only its first 55 lines for navigation. These are report-level intakes with **zero new full-proof adoption votes**. Their exact canonical bodies and the partial-reading boundary are retained.

* **.3 CMU:** reports fixed-corridor root/pool moments, the strict less-than-two moment range for the four-point likelihood ratio, fixed truncations that retain the same family's response coefficient, and an uncapped full-pool coefficient upper bound along a supplied collapse family. It neither creates that family nor proves its positive response floor. The subsequent whole-pool developer has begun a separate complete main/review reading; that later work is not retroactively a premise of the four current manuscripts.
* **.7 batch 022:** conditional marked-measure consequences and a gap between an independent pair of singly marked laws and the actual double-marked law keep their extra H2/envelope assumptions and their distinct marginals. They do not prove a Gaussian-field contradiction or a plane-compensation lower floor.
* **.8 batch 38:** the matching construction pays a conditional certificate and identifies the same-law probability window needed for a positive averaged lower bound. It does not prove that window. Vanishing of a particular lower certificate does not upper-bound the actual whole response.

One .3 recursive tree probe supplied no usable parsed result; a nonrecursive unit tree and its output tree were then obtained successfully. No content was inferred from the missing result. No cache-clearing capability was exposed, and no cache operation is claimed. Fresh actual-parent and own-tree checks are repeated for publication, so this bounded research intake is not used as a stale write lease.

## 8. Review, author reception and persistence

NV and TI each have one complete independent review from `/root/noncollision_response_review`; QC and MB each have one from `/root/two_terminal_review`. Development actors, historical source reviewers and root contribute zero additional votes. The individual author and reviewer ledgers distinguish complete current reads, exact reused prior reads, metadata inspection, selected operative excerpts and unread deeper ancestors.

The [root NV/QC reception](../msg/batch33-root-integration/root-reception-nv-qc.md) records its actual complete main/report readings and its narrower metadata-array and source-reading boundary. The [actual TI author reception](../work/batch33-three-terminal/author-reception-ti-independent-review.md) follows the frozen complete review and final receipt. The [actual MB author acceptance](../work/batch33-block-ceiling/author-review-acceptance.md) and separate [root MB reception](../msg/batch33-root-integration/root-reception-mb.md) follow the final complete report and receipt, preserving each actor's actual reading and byte-check scope.

The publication carries the original lead-author receptions, complete independent review packets, raw returned source strings and root checks. The large exact-object archive is a byte-preservation device; it does not imply that any one actor semantically reread every archived ancestor. The three current navigation changes are exactly reversible to the B32 baselines. Other units, root/shared paths and unselected own-unit files remain untouched.

All mathematical derivations were by hand. Python was used only through **uv run --no-project** for text, JSON, file and source custody, byte counts, hashes and link metadata. No mathematical enumeration, symbolic or numerical program, parameter scan, simulation, received helper execution or Actions run was used. **AGENTS2.md contents were not read.**

## 9. The next substantive target

The current results separate finite positivity, actual retained information and the amount needed in a scaling limit. A three-terminal decomposition can transfer a proven finite covariance baseline. Critical mass retention nevertheless requires growing structural complexity, and four-terminal fibers can have negative increments. A positive small-block response is likewise insufficient: MB proves that optimizing the test on the currently chosen block still gives a vanishing normalized amount.

The next research therefore addresses the **same original family's full selected pool and several observed raw blocks**, while tracking the complete physical kernel, likelihood cap, root weights and response normalization. In parallel it seeks a true **full-law native covariance compensation** beyond the three-terminal refinement regime. Any positive lower statement must survive the original critical measure and the all-real-scale limit; a new prior, a fixed tiny component or a conditional-sign assertion will not pay that amount. Fixed exponent, pure normalization, full-mesh uniqueness and complete OS/Möbius closure remain explicit later obligations.
