# Root review of batch 03

Ising 3.3.9. Date: 2026-10-09, Asia/Shanghai. The original ENTRY, full problem, and input README were read in full for this batch. They are unchanged. This note records mathematical review and source reconstruction; it is not a formal proof-assistant certificate.

**Outcome:** the batch supplies unconditional physical-radius control of the actual free-state boundary variance, quantitative scalar and full-field transfer, and exact magnetic-response identities. It does not supply a scale-uniform positive non-Gaussian amplitude or solve the complete scaling-limit problem.

## 1. Division of authorship and independent review

The boundary-scale branch authored the scalar theorem. The magnetic-intake branch independently reviewed the complete final scalar manuscript, including the later martingale and stop-loss additions, in [review-boundary-scale.md](review-boundary-scale.md). Root separately read the original reflected-image argument, reconstructed its valid event upper bound and finite-volume passage, and derived the stop-loss refinement before its incorporation.

Root authored [joint-boundary-response.md](../work/joint-boundary-response.md). The boundary-scale branch independently reconstructed and reviewed its complete common-coupling, Fourier, tail, topology, mixed-source, and actual-tilt arguments in [review-joint-boundary-response.md](review-joint-boundary-response.md). Root read that review in full. The final manuscript differs from the reviewed mathematical version only by the infrared-reconstruction link and review-status/provenance text; JB1--JB24 were not changed after the full review.

The ghost-response branch authored [ghost-response.md](../work/ghost-response.md) and its exact checker. Root independently checked the complete argument, including the late original-pair two-point reference comparison, and read the full checker and exact output. The separate record [review-ghost-response.md](review-ghost-response.md) fixes its reviewed hashes.

The magnetic-intake branch authored [magnetic-cluster.md](../work/magnetic-cluster.md). The ghost-response branch reviewed the whole manuscript and the primary finite-graph field coupling in [review-magnetic-cluster.md](review-magnetic-cluster.md). Root also read the manuscript and review and independently checked the finite tilt, response, entropy, and moment algebra.

The magnetic-intake branch wrote [infrared-source-reconstruction.md](infrared-source-reconstruction.md) after its targeted primary-source check. Root independently derived the same correction during the discussion, then read the complete final written IR1--IR12. That directed final check passed. The frozen reconstruction supplies the needed Ising version of the source input with no extra assumption.

The boundary-scale branch also read the complete batch report against the frozen proofs and exact-check output. Its targeted summary review passed the scale quantifiers, explicit constants, normalizers, same-box zero condition, and open-problem status. Root incorporated its two notation clarifications: the first sourced current has source set \(x\triangle y\), and the small-field deletion coefficient is stated with its variance normalization. This final review did not rerun the mathematics or existing checks without a new risk.

## 2. Reflected comparison: the actual event and finite limit

The relevant primary text is Camia--Jiang--Newman, [arXiv:2011.02814v2](https://arxiv.org/pdf/2011.02814), Propositions 1--2 through equations (38)--(59). The accessible generic PDF identifies itself as v2. Root read this complete portion directly. The six-image estimate is equation (58), preceding the high-dimensional power-law assumption and substitution in (59); the latter is not a premise of this batch.

The main logical risk is the event in the backbone reduction. Absence of a connection using the restricted union of the sourced current and the inner free vacuum implies that the selected first-current backbone reaches the inner vertex boundary. A backbone reaching that boundary does not imply absence of every other internal current connection. The correct use is therefore an upper event, not the literal equality in the source's intermediate display.

Root checked the repaired first-hit factorization as follows. A retained prefix reaches its first inner boundary vertex and has not visited the target. All edges canceled before that hit are internal, since every examined departure vertex was strictly interior. There are finitely many such prefixes at each fixed inner box. The residual two-point function after the prefix can be bounded by its reflected counterpart; dropping the remaining avoidance restriction only increases the expression. Recombination is first made in a finite outer graph, so there is no unproved assertion about the mass of an infinite backbone expansion.

The reflection inequality with one-sided deleted bonds was reconstructed using paired variables

\[
s_x=(\sigma_x+\sigma_{rx})/2,
\qquad t_x=(\sigma_x-\sigma_{rx})/2.
\]

Off the reflection plane the reference measure is supported on \((\pm1,0),(0,\pm1)\); on the plane it is supported on \((\pm1,0)\). Every reference monomial moment is nonnegative. With the undeleted-side convention, every coefficient in the transformed ferromagnetic interaction is nonnegative. Expanding its finite exponential therefore proves the required mixed moment has the needed sign. This verifies the reflection direction without invoking an unproved GKS theorem for the paired constrained variables.

For the outer limit, the retained finite prefix weight has a finite local partition-ratio representation. The ratio is the expectation of a bounded local exponential, so convergence of the zero-field free spin marginal suffices. Residual finite-graph correlations converge cofinally by GKS. At a boundary endpoint the relevant image term equals the unrestricted correlation and gives the estimate directly. These checks remove the potential infinite-path, endpoint, and event-equivalence gaps.

## 3. Directed reconstruction of the infrared source input

Root read Aizenman--Duminil-Copin [arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), the relevant spectral representation, Propositions 5.3--5.4, Corollary 5.5, and Theorem 5.6 with its displayed proof. The theorem's needed susceptibility conclusion is retained, but its literal Fourier displays are not all used as written. In particular the Gaussian coefficient, the low-frequency cutoff, the factors when returning to spatial susceptibility, and the additive Gaussian integral need to be tracked explicitly.

The reconstruction works at \(\beta\in[\beta_c/2,\beta_c)\), where

\[
H_\beta(p)=\sum_xG_\beta(x)e^{ipx}
\]

is defined by summable correlations. The adopted spectral input gives nonnegativity, coordinate symmetry and coordinate monotonicity, the axial comparison that \(r^2H_\beta(re_1)\) is nondecreasing, and the small-frequency inequality from Corollary 5.5. The note uses only the safe region \(\|q\|_1\le\pi/4\).

For \(\widetilde\chi_L=\sum_xe^{-|x|^2/L^2}G_\beta(x)\), MMS gives \(\widetilde\chi_L\asymp\chi_L\) uniformly. The exact Poisson identity has the Gaussian \(e^{-L^2|p+2\pi k|^2/4}\) and prefactor proportional to \(L^3\). On the Brillouin zone, the periodized kernel is comparable to its central term uniformly for \(L\ge1\). Thus

\[
\widetilde\chi_L\asymp L^3 I_L,
\qquad
I_L=\int_{[-\pi,\pi]^3}e^{-L^2|p|^2/4}H_\beta(p)\,dp.
\]

Put \(\alpha=L/\ell\ge1\), \(a=\pi/12\), and restrict to

\[
|p_i|\le a/\alpha,
\qquad q=\alpha p.
\]

Coordinate monotonicity and a one-dimensional Gaussian inside-mass bound show that this restriction retains a fixed fraction of \(I_L\). It guarantees \(\|q\|_1\le\pi/4\). If \(r=\|p\|_\infty\) and \(s=\|q\|_1\), then \(s/r\le3\alpha\), so the spectral comparisons give

\[
H_\beta(p)\le9\alpha^2[H_\beta(q)+C/\beta].
\]

The Jacobian is \(\alpha^{-3}\), and the additive Gaussian integral is \(O(\ell^{-3})\). Consequently

\[
I_L\le C\alpha^{-1}
\left(I_\ell+\frac{C}{\beta\ell^3}\right),
\qquad
\widetilde\chi_L
\le C\alpha^2(\widetilde\chi_\ell+C/\beta).
\]

Since \(G_\beta(0)=1\), the lower bound \(\widetilde\chi_\ell\ge1\) absorbs the additive term uniformly on the fixed subcritical interval. The correct power after returning to the spatial quantity is therefore \(\alpha^2\).

Finally, finite-volume continuity in \(\beta\) and free GKS monotonicity yield, for each fixed pair of sites,

\[
G_{\beta_c}^{\mathrm f}
=\sup_H\sup_{\beta<\beta_c}G_{H,\beta}^{\mathrm f}
=\sup_{\beta<\beta_c}\sup_HG_{H,\beta}^{\mathrm f}.
\]

Fixed finite susceptibility sums can therefore be passed to \(\beta_c\). No critical Fourier summability or quantitative critical magnetization continuity is needed. Root checked every step in the final IR1--IR12 manuscript. This reconstruction concerns precisely the required nearest-neighbor critical free Ising input, not every field class covered by the source's broader theorem.

## 4. Scalar coloring, stop-loss, and zero constants

Root checked the finite monotone FK construction with edge parameter \(1-e^{-2J_e}\). For each large cluster, assigning the color of the largest small positive-source cluster preserves independent fair large-cluster colors. Its conditional cross moment is \(A\max_i a_i\ge\sum_i a_i^2\), which is enough for the actual variance-loss and normalized \(L^2\) bounds.

Assigning instead a small-cluster color with probabilities \(a_i/A\) gives a distinct valid coupling and exactly the scalar conditional mean. Taking an outer limit only after the finite source is fixed preserves this identity; the finite-valued source indicators suffice to test it. This is not a universal signed-source martingale.

Root derived the stop-loss improvement and the non-author reviewer reconstructed it independently. The positive-part integrals are

\[
\int c=\delta/2,
\qquad \Delta_4=12\int x^2c(x)\,dx.
\]

Splitting at \(A\) gives \(\Delta_4\le6A^2\delta+24e^{-A^2/2}\). The optimizing convenient choice \(A^2=2\log(2/\delta)\) gives \(\Psi(\delta)=12\delta[1+\log(2/\delta)]\). The subsequent normalization term is nonnegative and at most \(6\delta\), so the directed interval and the final absolute bound are correct. The substitution \(\Psi(C_f/L)\) is restricted to \(L\ge\max\{L_f,C_f\}\), where the stated monotonicity applies.

The imaginary-field improvement has two contributions of \(t^2\delta/2\): the conditional Taylor remainder at common normalization and the symmetric rescaling of the finite variable. A strictly negative finite characteristic value transfers only when its margin exceeds their sum. Existence of an even-multiplicity zero alone does not imply a negative characteristic value.

The normalized Lee--Yang product has \(\sum y_j^{-2}=1/2\). Boundedness means order at most one and finite exponential type, not type numerically at most one. Passing to the even variable gives a genus-zero product. Root checked the finite list of candidate contour radii, the zero count including multiplicities, the common point where all factor minima occur, the far-zero logarithmic bound, and the half-margin Rouché threshold. The radius upper input and enclosing-box depth must concern the same growing family. Their compatibility is retained as a condition rather than inferred from qualitative fixed-source convergence.

## 5. Whole-field scope and normalizer

The full-field proof requires one coloring to work at every Fourier frequency. Its fixed positive envelope provides this. For a complex source dominated by that envelope, the conditional squared difference on a large cluster is bounded by its positive envelope variance increment. Independent sign contributions from distinct large clusters add. Fourier integration is then legitimate under the common coupling.

The dyadic tail estimate uses \(N^3\chi_N\) reference normalization and the sliding susceptibility power two. A shell envelope of order \(2^{-mj}\) has normalized \(L^2\) norm \(O(2^{(5/2-m)j})\). The actual weight has \(m=4\), giving summable tails. These are marginal tail bounds and require no favorable cross-correlation of the two field tails.

The outer-volume passage uses compactness of the spin product and continuity of the weighted field map at fixed \(N\), established by deterministic absolute summability. The weighted Hilbert inclusion in \(\mathcal S'\) is continuous, while compactness is asserted only after increasing both spatial decay and the negative Sobolev order. Root reconstructed this compact embedding from the specifically credited Ising 3.3.8 note. No separate Gaussianization theorem is imported into the coupling estimate.

Signed moments use even-monomial GKS positivity and positive-source coefficient bounds. Actual tilted responses use the same original variance \(\Gamma_N\) and fixed Schwartz field on both sides; the finite source is simply restricted to its box. The tilted normalizers are at least one, and the exponential uniform-integrability bounds control all fixed derivatives. Neither the constant field on expanding physical support nor the pure-power asymptotic of \(\Gamma_N\) is obtained.

## 6. Magnetic identities, counterfamilies, and calibration scope

The complete independent ghost review is in [review-ghost-response.md](review-ghost-response.md). Its central checks are the single exterior partition factor for the first-current complete component, the precise \(\pi_0\) and \(\pi_h\) normalizers, the subtraction of raw second-moment growth, and the extra two-current alternating event. The stronger squared-ratio deletion identity is explicitly credited to Ising 3.3.4 and rederived, not relabeled as new.

Root checked the Curie--Weiss calibration through its Gaussian integral with a locally uniform complex majorant at \(0<\beta<1\), the resulting moment convergence, and the diagonal/off-diagonal exchangeability factors. This is why it can refute bare original-pair attachment as a universal amplitude condition even though the independent-dimer version alone cannot. Neither calibration claims to be the critical nearest-neighbor cubic model.

The two-point reference comparison pays the full-to-single alternating error on the lower side only. The auxiliary inequalities use \(0\le C_h(x,y)\le G_0(x,y)\), \(m_xm_y\le h^2(G_0w)_x(G_0w)_y\), and \(G_h\ge G_0\), with zero original-pair weights omitted. Keeping these directions avoids paying the covariance error twice and yields the displayed \(K(t^2/2+t^4/3)\) bound.

The physical FK manuscript uses the arbitrary finite-graph appendix of Camia--Jiang--Newman [arXiv:1709.00582v2](https://arxiv.org/html/1709.00582v2). Its planar exponent and continuum theorems are not imported. The actual physical law is tilted by a cosh product. Its covariance/entropy correction has the adverse sign for obtaining an upper magnetization comparison; the finite one-edge example fixes that direction exactly. The fourth-mass identity is independently derived on the original physical graph, with the related colored-current variance obstruction in Ising 3.3.6 credited and its different FK parameter kept separate.

The new exact checker passed 152 rational assertions once. Root read the whole program and its output, without rerunning it. Integer current multiplicities are summed exactly by the zero/positive-even/odd edge weights. The independent direct-spin enumeration, diagonal and cross-component marked cases, and induced-complement calculations make these meaningful checks of the finite identities. They do not test critical-scale decay, first-zero localization, or conformal covariance. Older passed checks were not repeated.

## 7. Frozen proof and check snapshots

The final proof and source-reconstruction SHA-256 values are:

| File | SHA-256 |
| --- | --- |
| `work/boundary-scale.md` | `2e50f8ef469f33b51668371cb58ffefc7f7cba204d653a30421462b9d62fab12` |
| `work/joint-boundary-response.md` | `23ded2635a774a9e3013e83c30469dc90b13dbfec2a773f2613b4c8d0fe23b89` |
| `work/ghost-response.md` | `43747f9532d599c6f26212b2ddc0a9131d84f968851d0fee68e8e873927ae391` |
| `work/magnetic-cluster.md` | `ea9b4768d93453ca9e121a3185ab8d6b971b9fc9bdc65ffde1ed86f3bab7c702` |
| `msg/infrared-source-reconstruction.md` | `e9f4b0cb0af2ae5f489d5f1ab383aef46960e107ee4f9c1b3d872fb217a2ccad` |
| `check/ghost_response.py` | `2c8c3d9f2525da65458601f5f0f61b6515f7fe7a0aed1eacac49b100b4ca66be` |
| `output/ghost-response-check.json` | `c71a53b7d9979d98c19de16d8c430dd7bdc7fabbd5292a24b8fdd695fdfdc940` |

The machine-readable [source-03.json](../input/source-03.json) also records exact Git blob hashes, bytes, peer read scope, and the review snapshots. Hashes identify the examined bytes; they do not elevate mathematical review to formal verification.

## 8. What remains open

The main new scale estimate concerns actual free-boundary variance loss. It does not prove the stronger plus-boundary budget \(B_A^2/v_A\), a boundary one-arm amplitude, or a non-Gaussian lower bound. The finite fourth-deficit, negative characteristic-function, and bounded normalized-zero routes each retain a specific unproved input on a growing family with compatible enclosing radius.

The original pure-power normalization, all-real-mesh distributional and all Schwartz mixed-moment convergence, OS/clustering, separated smooth kernels, nonzero two-point normalization, and complete Möbius covariance remain the target. The report and README preserve these quantifiers. A bounded normalized variance field and a quantitative finite-domain comparison do not on their own prove this target.
