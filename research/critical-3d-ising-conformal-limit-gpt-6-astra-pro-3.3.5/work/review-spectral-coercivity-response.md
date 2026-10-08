# Independent review: finite-block innovation and boundary prediction

Date: 2026-10-08, batch 12. Reviewer: root, distinct from the manuscript author spectral_coercivity.

The complete 701-line, 30,266-byte [author manuscript](spectral-coercivity-response.md) was read and its new arguments independently reconstructed. Frozen Git blob: bb9a969f7225d8d63fb2bc47241bcf7f7071764a. SHA256: 4cecc8d3e264b182a7a56a3f5070c679c863966a27d02c540c8954f8499ca3b0.

**Disposition: SB1–SB50 pass within the stated original-model scope, conditional on the explicitly inherited, previously reviewed HQ/DR/EL/SS interfaces.** In particular, the density limit formerly left as SS60 now exists and equals the actual zero spectral mass. This does not prove that the mass vanishes.

No correction to the mathematical manuscript was required in this review. A source identity error was found and repaired before approval: the local 998-byte root guidance cache had one additional terminal LF and must not be assigned the remote repository blob. The author directly reread the 997-byte remote AGENTS.md at c371505fb782c56d8dc9994101c4b30b297c3179, blob a25aef365903faa0f4faed1f8b6255385620b25d. The source record now separates that authority from the local cache. The protected root file was not edited.

## 1. Inputs and the extent of this review

The mathematical inputs are:

- the full bilinear static HQ bound for the original trace-free centered bond density;
- the original rate-one heat-bath Dirichlet form and its fixed-time fluctuation spectral measure from DR;
- fixed-support even-local covariance decay from EL;
- the positive spectral moment construction, polynomial-score approximation and maximality SS44 from SS.

Those interfaces were approved in earlier batches. Their exact baseline identities are recorded in the manuscript source and in [this review's source record](../input/spectral-coercivity-review-source.json). The new use of SS38–SS44 was checked directly again, including the positive-power closure in the cyclic spectral space and the finite local-score upper bound. This is not a new claim to have reaudited every earlier transfer-spectrum or peer construction.

The present proof is independent of the batch-12 dominated-coupling, accepted-domain and nonlinear-prediction results. No contemporaneous unreviewed peer result is needed to establish SB23, SB32, SB34 or SB41.

The root reviewer directly opened the complete finite-graph statement of [Ding–Song–Sun, Theorem 1.1, arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3), including arbitrary mixed fields, the nonnegative perturbation and the condition preventing overlapping infinite background/perturbation at a site. This source is used only to audit the failed estimate in SB48. The root review does not claim to have reread the paper's entire proof, and does not import its strictly high-temperature strong mixing conclusion.

## 2. Original geometry, shell and normalization

With \(|u|=1\) and \(\sum_i u_i=0\), the centered directional density is
\[
q(x)=\frac12\sum_i u_i
 \bigl(\sigma_x\sigma_{x+e_i}+\sigma_x\sigma_{x-e_i}\bigr).
\]
Each internal unoriented edge is counted twice with coefficient \(u_i/2\) in \(Q_R\). Each crossing edge is counted only once. The all-touching-edge observable \(A_R\) therefore satisfies exactly
\[
A_R-Q_R=\frac12\sum_{\text{crossing }e}u_{\operatorname{dir}(e)}\sigma_e.
\]
Each direction has \(R^2(R+1)\) touching edges and \(2R^2\) crossing edges. Cubic symmetry makes the expectations of \(A_R,Q_R\), and their difference vanish.

The shell difference is not a pointwise trace-free source, so it cannot directly inherit the sharp HQ remainder. The manuscript correctly uses the single-bond \(r^{-2}\) covariance bound instead. A distance shell of width one meets each of the six boundary faces in at most \(C(n+1)\) anchors, including faces that do not contain the first anchor. Summing the resulting harmonic series includes cross-face correlations and gives
\[
\operatorname{Var}(A_R-Q_R)\le CR^2\log(2+R).
\]
No independence of different faces is assumed.

For the actual trace-free source \(1_{B_R}u\), \(D(1_{B_R})=6R^2\) with the manuscript's forward-edge convention. HQ gives
\[
\operatorname{Var}Q_R=\kappa R^3+O(R^2).
\]
Cauchy–Schwarz then gives the stated \(O(\sqrt{\log R/R})\) error after division of \(\operatorname{Var}A_R\) by \(R^3\). The weaker error is sufficient; a cancellation of this cross term is not claimed.

The all-touching-edge definition is also essential later: for every active site inside the block, its flip sees all six incident edges. This is precisely why the score cross term has no boundary correction in SB29.

## 3. Fixed-block conditional Poincaré and the correct order of limits

For a fixed \(R\) and boundary \(\eta\), the density of the finite conditional law relative to independent uniform spins lies between \(e^{-2\beta_cM_R}\) and \(e^{2\beta_cM_R}\), where \(M_R=3R^2(R+1)\). The product-measure variance inequality uses \(\frac14\sum_xE|\delta_xF|^2\), while the actual Dirichlet form uses \(\frac12\sum_xE[r_x|\delta_xF|^2]\). Thus the displayed sufficient constant
\[
\mathfrak c_R=\frac{e^{4\beta_cM_R}}{2r_*}
\]
is correct. It may be very large and is used only at fixed \(R\).

The period \(R+1\) leaves a grid layer between successive blocks. Different block interiors have no nearest-neighbor interactions. For a finite family of blocks, DLR conditional on its entire complement gives a product law depending only on the retained grid neighbors. Taking a conditional expectation onto the grid preserves this product for that finite family. Cylinder consistency then identifies the infinite conditional product. No tail triviality or extremality is needed.

Conditional tensorization consequently gives
\[
\|F-E[F\mid\mathcal G_R]\|_2^2
\le\mathfrak c_R\mathcal E(F,F).
\]
For \(P_TF_N\), the inherited fixed-time propagation/cylinder-core estimates justify extending the finite-cylinder inequality in the form norm. The assertion is not being applied to an unspecified operator domain.

At fixed \(R\), freezing the symmetrized physical edge coefficient in each block produces an error of order \(N^{-5/2}\) per edge. Conditional centering is crucial: distinct block errors are conditionally independent and centered. Their squared norms add, giving total \(O_R(N^{-2})\), rather than the much larger bound from adding absolute block errors. Consequently
\[
\|J_{N,R}\|_2^2\longrightarrow
\eta_R=\frac{v_R}{(R+1)^3}.
\]
The factor is the period volume, not \(R^3\).

The exact orthogonality
\(\langle F_N,J_{N,R}\rangle=\|J_{N,R}\|_2^2\)
and the form inequality yield, after \(N\to\infty\),
\[
\eta_R\le\sqrt{d_T\eta_R}
 +\sqrt{\mathfrak c_Rb(T)\eta_R/2}.
\]
Only now is \(T\to\infty\) taken, still at fixed \(R\). Since
\[
d_T=\int(1-e^{-T\lambda})^2\nu(d\lambda)
\longrightarrow\nu((0,\infty))=\tau_\infty
\]
and \(b(T)\to0\), the estimate
\[
\frac{v_R}{(R+1)^3}\le\tau_\infty
\]
follows. There is no simultaneous use of a growing \(R\) and its uncontrolled \(\mathfrak c_R\).

## 4. Explicit fast-mass lower bound

Conditioning on one bipartite color makes the other color independent, even with arbitrary fixed boundary spins. Every conditional spin variance is at least
\(s_*=\operatorname{sech}^2(6\beta_c)\).

The first conditioning step bounds \(\operatorname{Var}_{R,\eta}A_R\) below by \(s_*\sum_{y\in O}E S_y^2\). For each \(S_y\), a second conditioning on the other color gives
\[
E S_y^2\ge
s_*\sum_{\substack{x\in E\cap B_R\\x\sim y}}u_{\operatorname{dir}(xy)}^2.
\]
The second application is a lower bound on the expectation of each squared coefficient. It does not assert simultaneous independence of the coefficients \(S_y\).

Every internal edge is now counted exactly once. The total squared coefficient is
\[
\sum_i R^2(R-1)u_i^2=R^2(R-1).
\]
Thus the boundary-uniform estimate SB25 is correct, and the fixed-block spectral inequality gives
\[
\tau_\infty\ge s_*^2=\operatorname{sech}^4(6\beta_c).
\]
Crossing edges were properly omitted from this last lower bound. Their fixed boundary contributions can cancel, so adding their individual squares would not be justified.

The finite-energy mechanism was already present in SC36. This manuscript correctly credits it and claims only the new coverage of the full fast spectral mass, without asserting numerical superiority over every existing certificate.

## 5. Exhaustion of block innovation by actual local scores

Take a fixed even local potential \(\psi\), supported on \(S_\psi\), and sum only its translates whose original support is contained in \(B_R\). The generator may expand the score's dependence to exterior neighbors, but the potential's active flip sites remain inside. Conditional DLR integration by parts therefore gives
\[
E[H U_R^\psi\mid\mathcal O_R]=0.
\]
Requiring the expanded score support itself to remain inside would be unnecessary and would obscure the exact cross term.

For \(x\in B_R\), \(\delta_xA_R=a_q\circ\tau_x\) with the manuscript's translation convention. Summing the finite Dirichlet identity for each translated potential gives exactly
\[
E[A_RH U_R^\psi]
=n_R^\psi\,\mathfrak b(\psi,q).
\]
The count is \(n_R^\psi\), not a count of bulk flip sites with an unrecorded shell.

The covariance of two score translates is finite range: in
\(\langle H\psi,H\tau_z\psi\rangle
=\mathcal E(\psi,H\tau_z\psi)\),
there are no common active dependencies once \(z\) is beyond a fixed range. Summing this finite-range covariance over the inset rectangle gives
\[
\operatorname{Var}(H U_R^\psi)
=n_R^\psi\mathfrak g(\psi,\psi)+O_\psi(R^2).
\]
The exact zero conditional mean and Cauchy–Schwarz now provide a lower bound for \(v_R\). Taking \(R\to\infty\) for a fixed \(\psi\), and only afterwards the SS44 supremum over fixed local potentials, gives
\[
\liminf_R v_R/R^3\ge\tau_\infty.
\]
The opposite inequality is already supplied by the fixed-grid argument. Therefore
\[
v_R/R^3\longrightarrow\tau_\infty,\qquad
q_\infty=\inf_{R\ge1}\left(\kappa-\frac{v_R}{(R+1)^3}\right).
\]
No monotonicity in \(R\) is needed or proved. Running maxima of finite lower certificates are legitimate; adding different fast budgets is not.

## 6. Boundary prediction density

The finite Gibbs Markov property makes
\(m_R=E[A_R\mid\mathcal O_R]\)
a function of exactly the \(6R^2\) exterior nearest neighbors. Its distribution is the original critical marginal. It is not replaced by free, plus, or worst-case boundary data.

The orthogonal variance decomposition and the shell estimate give
\[
\frac{\operatorname{Var}m_R}{R^3}
=\frac{\operatorname{Var}A_R-v_R}{R^3}
\longrightarrow\kappa-\tau_\infty=q_\infty.
\]
Projection contraction transfers the identity to \(E[Q_R\mid\mathcal O_R]\), with a difference in normalized variances of at most \(C\sqrt{\log R/R}\). The finite upper bound SB36 follows by keeping the period factor \((R+1)^3\); its \(O(R^{-1})\) correction is absorbed in the shell error.

The response interpretation is exact: differentiation of the finite conditional partition function at zero gives \(m_R\), and its second derivative gives the conditional variance. Only this finite sum is differentiated. No differentiability of the infinite-volume anisotropic pressure is assumed.

Thus the new statement is an identification of a limit and of its value. The potentially extensive nonlinear boundary prediction has not been estimated away.

## 7. Conditional Gaussian limit for one growing block

For a fixed potential \(\psi\), all active flip sites of \(\widehat U_R^\psi\) are internal. Multiplying the integration-by-parts formula by an arbitrary bounded exterior-measurable \(Z_R\) introduces no flip of that factor. Cylinder approximation extends this to the complete exterior sigma algebra.

The sign and factor in SB37 agree with
\[
\langle H U,Ze^{itS}\rangle
=\tfrac12\sum_xE[r_x\delta_xU\,Z\,\delta_xe^{itS}],
\qquad S=HU.
\]
The first exponential increment produces \(it\,\Gamma_R^\psi\). After multiplication by \(i\) to differentiate the characteristic function, the differential equation has the required negative sign \(-tg\).

The interior carré-du-champ sum is an average of one fixed even local function. Its \(r^{-2}\) covariance gives variance \(O(R^{-2})\). A fixed-width shell contains \(O_\psi(R^2)\) terms of size \(O_\psi(R^{-3})\), giving the deterministic \(O_\psi(R^{-1})\) bias. The maximum score jump is \(O_\psi(R^{-3/2})\), while the sum of absolute flip products is bounded. A nonnegative pointwise carré du champ is not needed.

These estimates give the characteristic-function ODE uniformly over \(|Z_R|\le1\). Conditional \(L^1\) duality yields SB39. The real-exponential version also gives a fixed-potential moment bound: its derivative is bounded by a constant times \(|t|e^{C|t|R^{-3/2}}\) times the moment generating function. Integrating this differential inequality proves the asserted uniform exponential moments for each fixed potential and each fixed \(t\).

For the SS optimal potentials, \(\mathfrak b=\mathfrak g=\tau_d\). The exact cross term and the newly identified innovation variance give
\[
\lim_R\|I_R/R^{3/2}-\widehat S_R^{\psi_d}\|_2^2
=\tau_\infty-\tau_d.
\]
The characteristic-function difference is Lipschitz in this \(L^2\) error. Taking \(R\to\infty\) first and \(d\to\infty\) afterwards proves the actual conditional Gaussian limit SB41.

The limiting second moment equals \(\tau_\infty\), so weak convergence plus convergence of second moments supplies square uniform integrability. Higher moments of the true innovation do not follow from an \(L^2\) approximation, and the manuscript correctly does not claim them.

Uniformity over all bounded exterior factors gives joint asymptotic independence from every exterior variable with an existing weak limit in a fixed Polish space. Tightness of \(m_R/R^{3/2}\) follows from its second-moment budget, but its limit variance could lose mass without square UI. The distinction is retained.

The shell error passes the same conclusion to the innovation of \(Q_R\). For the directional vector, covariance and the cyclic spectral measure are invariant under coordinate permutations; on the two-dimensional trace-free subspace this symmetric bilinear form is scalar. Applying the scalar argument to every fixed linear combination gives covariance \(\tau_\infty P\). This uses cubic symmetry, not an assumed continuum rotation theorem.

Taking \(\lfloor N\rfloor\) for this auxiliary block size covers all real \(N\). It does not establish the original Schwartz-field law or its full moments.

## 8. Exact remaining boundary estimate and the failed shortcut

For a binary reveal with conditional probability \(\pi\) and conditional jump \(d\),
\[
\operatorname{Cov}(A,\sigma\mid\mathcal F)=2\pi(1-\pi)d,\qquad
\operatorname{Var}(\sigma\mid\mathcal F)=4\pi(1-\pi).
\]
Their squared covariance divided by spin variance is exactly \(\pi(1-\pi)d^2\). Doob orthogonality therefore proves SB45–SB47 with the stated constants.

Finite energy survives conditioning onto any smaller record by the tower property. The conditional spin variance lies in \([s_*,1]\), so the covariance-square budget and the exact jump-variance budget are equivalent up to fixed model constants. A subvolume bound for either is sufficient, and in fact equivalent here to \(p_R=o(R^3)\).

The attempted DSS estimate retains the correct graph: previously pinned vertices are removed and become finite mixed external fields on their neighbors; the newly revealed spin remains a vertex with a perturbation \(h_z=+\infty\) and a finite background. This meets Theorem 1.1's hypothesis. For
\(c_x=\operatorname{osc}_x(A_R)/2\),
the two functions \(\sum_xc_x\sigma_x\pm A_R\) are increasing. Monotone coupling and DSS give
\[
|d_j|\le2\sum_xc_xG^0_D(x,z_j).
\]
The possible direct dependence on \(z_j\) is included by \(G^0_D(z_j,z_j)=1\).

Replacing the deleted-domain kernel by the original critical kernel and using only \(G(x)\le C/(1+|x|)\) gives \(O(R^2)\) per jump, hence only an \(O(R^6)\) sum. This is weaker than the already known volume variance. The failure is correctly recorded; mixed pinning does not retain the zero-field even/odd cancellation needed to improve it.

Neither six individual face projections nor a fixed-local covariance estimate for the growing boundary predictor fills this gap. The meaningful next target remains the original conditional-response square sum in SB49.

## 9. Calibration, limits and disposition

At \(\beta=0\), distinct edge products are orthogonal. Internal and crossing edge counts independently reproduce
\[
\operatorname{Var}A_R=v_R=R^2(R+1),\quad
p_R=0,\quad
\operatorname{Var}Q_R=R^3-\tfrac12R^2,\quad
\eta_R=\frac{R^2}{(R+1)^2}.
\]
The rate-one heat bath gives \(Hq=2q\), hence \(\nu=\delta_2\), \(\kappa=\tau_\infty=1\), in agreement with the explicit lower bound. This is an analytic coefficient calibration in a different parameter regime, not a critical computation.

The manuscript also correctly distinguishes corner boxes from a centered exhaustion of the whole lattice. Translation invariance permits transferring the boundary density between translated boxes, but a fixed-function tail limit cannot be exchanged with the growing observable \(A_R/R^{3/2}\).

The result leaves open \(q_\infty=0\), boundary-predictor law and square UI, all high moments of the actual block innovation, same-source finite tilts, the stress-scale OS estimate, and the original non-Gaussian conformal scaling-limit target. Approval is for the explicit statements above, not for any of those extensions.
