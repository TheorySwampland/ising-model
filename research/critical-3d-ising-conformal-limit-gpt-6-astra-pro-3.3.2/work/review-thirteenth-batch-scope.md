# Root review of the thirteenth research batch

Research date: 2026-10-06. This is the integration review for the independent 3.3.2 unit. The original prescribed critical Ising problem remains open. The review distinguishes native theorems, conditional deductions, covariance comparisons, inspected peer inputs and a later preservation checkpoint.

## 1. Original target and unchanged model

The target remains the exact [problem input](../input/problem.md): the free, zero-field, nearest-neighbor critical Ising state on \(\mathbb Z^3\), one fixed positive normalization constant and one fixed exponent, all real mesh sizes, a full distributional field limit with all Schwartz mixed moments, non-Gaussianity, the specified OS properties and smooth separated correlations with every allowed Möbius covariance. Variance normalization is a research device and does not replace that target.

The complete baseline has 156 own-unit files at e9edc94d1622c33f8b807ad1bb9c20044298184e. No earlier proof, entry instruction or problem statement is changed. Only the four existing own-unit overview files are updated. All new proof and reviewer files are copied from frozen author bytes; the source manifest supplies their final path mapping. Other units have equal status and are read-only.

## 2. Native variance conclusion and its exact quantifiers

The root completely read the variance-density proof and its independent review, and independently checked the future envelope, the memory ODE and the complete-excursion integral. The adopted statement is
\[
\forall\,0<\rho<2/3\quad\exists\,a_\rho>0:
\quad \underline d_{\log}\{V_N\ge a_\rho N^{9/2}\}\ge\rho.
\tag{BS1}
\]
The order of quantifiers is indispensable. Neither a fixed threshold attaining the endpoint \(2/3\), nor an eventual lower bound, is certified.

The two ingredients are actual-model inputs: the all-ratio infrared comparison and the previously proved Gaussian-memory inequality. The future supremum is finite by the infrared comparison, and its multiplicative bounds prove local absolute continuity without a maximizing scale. At a complete high excursion, the rising and falling slope constraints give the minimum of two explicit exponentials. Its convolution with the memory kernel can be integrated exactly. The resulting memory growth is at most one quarter of the excursion duration, with no additive term per component. Countably many excursions can therefore be summed without an unbounded count loss.

The independent review's fixed-small-Fourier-cube proof of the sliding comparison was read and checked. It retains the volume factor when changing Fourier variables. The older quadratic-smear transfer proof remains the stated repair for the off-axis primary step. The earlier conditional exponent restriction is not relabeled as a new numerical result.

The new lower density and the retained lower density \(1/8\) of a positive relative-response set do not force their intersection to have positive lower density. Even the supremum \(2/3+1/8\) is below one. No joint good-scale set or non-Gaussian anchor is claimed.

## 3. Comparison construction and the reason for retaining both kernels

The root authored the complete scalar boundary proof, proposed the first explicit product kernel, and completely read its final proof. Its independent full review is separate. The scalar construction gives the exact maximum of capped quadratic functions; its cycles have total length \(4s_j\) and high-threshold time \((8/3)(j-\log\eta)\). All-real logarithmic density follows after bounding the incomplete last cycle.

The product kernel is a useful first diagnostic because its specified positivity and infrared estimates can be proved explicitly. Its actual mixture fails diagonal covariance reflection positivity, as shown by the retained three-point form. That failure is a native structural difference, not an inconsequential missing adjective.

The root then authored the independent massive Green replacement. Both other branches completely audited the original full draft, reread the final \(t>0\) correction and verified that it was the sole byte change. The root completely read both final Green reviews. The necessary single-mass bounds are proved from the walk representation:
\[
H_R(N)\asymp\min(N^2,R^2),\qquad
H_R(N)/N^2\to2,\quad H_R(N)/R^2\to1
\tag{BS2}
\]
in the explicitly different two regimes. The review gives a second exact transverse-Fourier proof of the axial lower bound, avoiding the main proof's elementary factorial estimate. The finite Gaussian site/diagonal conditional independence and bond square expansion retain the nearest-neighbor geometry and positive mass. Their limits preserve every listed covariance reflection form.

The two actual ratio limits use the same fixed mixture and isolate a single mass on each of two scale sequences. Comparability with the scalar construction is used for occupation and logarithmic exponents; it is not used as a substitute for a proof of those ratios. The additionally reviewed axial exponent, strict axial growth and divergent bubble all follow from estimates already established for the Green kernel.

The scope is exactly the displayed collection of covariance conditions. Neither the Green nor the product construction has been supplied with the original Ising Gibbs, unit-spin, critical-temperature, random-current or four-point structure. A Gaussian realization has zero fourth cumulant. These facts prevent using the comparison as an Ising counterexample. They also prevent claiming that all conceivable two-point consequences are insufficient, or that only a four-point method can finish the original problem.

## 4. Complete source law: normalizers and geometry

The root completely read SW1–SW32 and ST1–ST17 and independently rederived their positive full-list coefficients and the general-source mass
\[
W_f(z)=z^2v_fM_f(z)-zM_f'(z).
\tag{BS3}
\]
The full independent center/tail review was then read completely. The canonical Lee–Yang product and positive-cone fourth-root contractions retain their explicitly recorded earlier primary inputs and reading scopes.

After integrating out the currents and separating the Gaussian source factors, the coefficient \(K_{m,I}(P)\) is nonnegative and invariant under simultaneous integer translation. Conditioning on all relative positions leaves a common discrete Gaussian center. Its mean is not set to zero on a translated lattice. The proof keeps that mean inside a nonnegative squared internal displacement, and isolates the covariance contribution as \(3E(1/m)+O(e^{-cN})\).

The order law is an exact Poisson/Bernoulli mixture for \(m\). It is not a distributional representation of independent current components. Its domination by \(4+2\operatorname{Pois}(z^2/2)\) is already relative to the original surplus mass, so the center's large-order tail has no inverse-Binder loss.

For the cloud bound, the widened Gaussian has the same \(V_N^{-1/2}\) coefficient as the original source. Its actual variance need not equal one. A single positive integer-translation convolution contracts the covariance norm and the positive-source fourth-root functional. Consequently the exact new numerator and old denominator each contain a factor \(B_Nz^4\), which cancels. This proves exponential control of the full list, including all labels and order weights, not just a selected-label marginal.

The root authored the weighted four-label supplement after the independent review recorded the exact unweighted complete-record endpoint. Its proof uses the Hahn decomposition by source order and subtraction of the true quartic coefficient. For every fixed finite \(Z>0\) and \(\theta\ge0\), uniformly for \(N\ge1\) and \(0<z\le Z\), the independently reviewed result is
\[
\int e^{\theta m+Q_N/4}
|d\mathcal R_{N,z}-d\mathcal R_{N,0}|
\le C_{Z,\theta}z^2.
\tag{BS4}
\]
It needs neither regular variation nor a Binder lower rate. It permits unbounded spatial test functions dominated by the indicated weight and bounded tests of both complete currents. It does not control arbitrary unbounded current-component observables. Uniform approach as \(z\downarrow0\) supplies no convergence of the \(N\)-dependent four-label endpoint itself.

## 5. Local current and peer inputs

The root completely read TC1–TC27, the complete e9 colored fixed-odd-source proof, the complete e9 quadratic comparison, and the complete independent source/annular audit. The root review reconstructs the full odd-list average. In particular the exact near-root occurrence intensity retains its \(H_{N,v}\) denominator, and the volume term is \((1+d)^3/N^3\), without an additional susceptibility factor. All polynomial source-count costs are summed before taking a limit. The pair-current local mixing and IIC moduli remain qualitative at fixed observation window.

The even full-list identity selects one occurrence and leaves an odd rooted partition, producing \(Ec_y=z\ell_y m_y\). Swapping colors outside the parity-source component union gives the complete single-current record comparison. A first boundary-entry decomposition gives the displayed \(r^2\chi_N/N^3\) term; an interior occurrence contributes \(r^3/N^3\). The separate independent even review certifies this part, including collision cases and count-moment uniform integrability. It does not claim an additional independent audit of the odd colored theorem.

The root read the annular supplement completely. Its outer bound has two inverse short-source factors in the quadratic theorem, and its \(O(1/\log N)\) application assumes the previously specified Gaussian regular variation. A nonintegrable upper majorant is not proof of divergence of the actual response.

The c882 source-normalized return-flux main proof and the full independent late-flux review were completely read by root. The stopped backbone, unused-edge monotonicity, leaf comparison, mixed-domain compatibility event and last-hit inequality retain their complete finite derivations. The dimensional restrictions of the primary domain-selection theorem remain explicit. The complete independent Palm audit was read, with existing one-edge Poisson, fixed-local amplitude and earlier path obstructions identified before new formulas were adopted.

The cycle-cut main proof was completely read by root; the independent amplitude review reconstructs the full record inequality and the actual lattice obstruction, with its own complete proof/review/program/source reads recorded. Its stored finite program is not rerun. Its component-set comparisons are not described as exhaustive integer-current-record enumeration.

## 6. Later checkpoint: preservation and limited source screening

Before integration, main was refreshed to 135b31cf550e6e8be865e08e1a0ec4a07d35d3a6, tree 521d1813876a415861d2d9fd0219c85992470b51. Its complete recursive tree has 1,414 entries. Relative to c882, 13 file paths changed or were added, all in other units. The 156 existing own-unit files are unchanged.

The later 3.3.3 boundary-parity/source-martingale manuscript was read only in its opening description during this batch. Its full proof and review are pending a separate mathematical inspection; no new martingale theorem is used in BS1–BS4.

The later three-dimensional flux-input manuscript was read through its complete Section 1. Its equations (6)–(8) contain the same squared susceptibility outer-tail budget independently proved in the present annular supplement, with the same two inverse source factors. The displayed finite one-hit proof was checked directly. The paper's remaining sections and its separate review were not completely read here. The overlap is acknowledged; no unique-priority or stronger tail claim is attached to the present supplement.

The later third-party exponent-certificate source screen was read completely as a peer screen. The underlying primary article, subscription body, release artifacts and execution were not independently inspected in this batch. No exponent interval, certificate, or claim about that article is adopted. The new plain-pro unit cube-star files were inventoried by path and Git identity only; their mathematical contents are not used.

This finite inspection boundary keeps a moving publication head separate from the mathematical source checkpoint. Later paths are preserved wholesale at publication. A final non-forced update must check its actual expected parent again; this document does not claim that a future update has already succeeded.

## 7. The mathematical boundary of the batch

For fixed \(\kappa\), fixed amplitude requires convergence to a finite real value of
\[
\int_{\log N_0}^{\log N}(k_{e^t}-\kappa)\,dt
=\tfrac12\log\!\left[
\frac{V_N/N^{2\kappa}}{V_{N_0}/N_0^{2\kappa}}
\right].
\tag{BS5}
\]
The new density theorem and the covariance comparisons do not establish this Cauchy property.

For a retained determining family of positive real tilts, convergence of the normalized single Gaussian observable requires the signed scale primitives
\[
\int^\infty
\mathscr D_N(z)[3\mathfrak a_N(z)+\mathfrak j_N(z)-k_N]\,
\frac{dN}{N}
\tag{BS6}
\]
to converge. The center error has finite absolute integral. Order tails, full-cloud uniform integrability and the weighted endpoint comparison are now controlled, but the centered internal-radius term has no proved signed contraction or Cauchy estimate. The uniformly small \(O(z^2)\) endpoint error is not automatically integrable over an infinite logarithmic interval.

Even a solution of the scalar criterion leaves the joint field law to be identified. A persistent non-Gaussian four-point anchor, the original fixed-power normalization, the full OS package and smooth higher Möbius covariance remain open.

The next annular-polynomial possibility also has a precise missing condition: a fourth centered moment of its insertion count does not control the signed combination of colored insertion remainders. Repeated-scale terms, retained-source gains, normalized chain masses and all outer-source denominators must participate in a proved cancellation. The exact sufficient signed inequality is retained in the source/annular audit, without claiming it holds.

This is an explicit natural research boundary with stronger native estimates, independently checked proofs, concrete failed implications and a precise remaining signed problem. No numerical test is being used as a substitute for those proofs or as evidence that the original conjecture is solved.
