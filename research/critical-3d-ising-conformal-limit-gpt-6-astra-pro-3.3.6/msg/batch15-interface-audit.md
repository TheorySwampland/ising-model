# B15 source, experiment and proof interface audit

Unit: Ising 3.3.6. Date: 2026-10-09 UTC. Integrator: root / Lacia.

The five complete new manuscripts have complete nonparticipant PASS reviews. This audit records their exact compatible uses. It is an integration record, not a sixth proof or another independent review of their ancestors. The [batch report](../output/batch-15.md) gives the main conclusions; the [direction record](batch15-direction-and-intake.md) gives intake and future allocation. The entire original [problem](../input/problem.md) remains unresolved.

## 1. Exact original quantities

Throughout the original-model composition,
\[
 w_R(x)=e^{-|x|^2/(2R^2)},\quad
 X_R=\sum_xw_R(x)\sigma_x,\quad
 W_R=\sum_xw_R(x),\quad C_R=EX_R^2,
\]
\[
 F_R(x)=E(X_R\sigma_x),\quad
 s_{*,R}=\sup_xF_R(x)^2/C_R,\quad
 \delta_R=(3C_R^2-EX_R^4)/(2C_R^2).
\]
The law is the actual nearest-neighbor critical free Ising state on the full cubic lattice. The replicas are independent copies of that same law. The Gaussian profile is a deterministic spin smearing, not a Gaussian approximation to the spin law.

A finite domain \(S\) has its own ordinary free Ising state, restricted source \(X_{S,R}\), actual variance \(C_{S,R}\), response \(F_{S,R}\), maximum \(s_{*,S,R}\) and normalized deficit \(\delta_{S,R}\). Its retained fraction is \(r_{S,R}=C_{S,R}/C_R\). No finite-domain normalized cumulant uses an averaged conditional variance. The physical field modulus
\[
 m_R=m_c(W_R/C_R)
\]
is defined before \(S\) is selected, from the original full-source quantities. Here \(m_c(h)\) is the homogeneous critical plus-state magnetization when \(h\) is the coefficient of the spin in the Gibbs exponent. Critical magnetic continuity and susceptibility divergence have different roles: the latter makes \(W_R/C_R\to0\), and the former makes \(m_R\to0\). No quantitative equation of state is used.

The source envelope retained from WS is
\[
 \lambda_R=F_R(0),\quad
 a_R=C_R/(\lambda_RW_R),\quad
 \vartheta_R=W_{R/\sqrt2}/W_R,\qquad
 0<\vartheta_0\le\vartheta_R\le a_R\le1.
\]
It gives the exact full-source identity
\(C_R/W_R^2=a_R^2s_{*,R}\).
On a finite free domain it gives only the required upper bound
\(s_{*,S,R}\le\lambda_R^2/C_{S,R}\).
The argument uses positive-definite Gaussian sampling, the covariance spectral measure and positive-source GKS comparison, not an assumed radial monotonicity or general Loewner order.

## 2. Magnetic response and the actual random domain

[MR](../work/batch15-spatial-magnetic-response.md) proves the positive-real-source finite Lee–Yang product and its exact all-amplitude response. Its field \(uX_{S,R}/\sqrt{C_R}\) is normalized by the original full variance, even when its law is the finite free law. The result is
\[
 r_{S,R}^2\delta_{S,R}\ge
 \frac3{u^2}\left[
 r_{S,R}
 -\frac{W_Rm_c(u/\sqrt{C_R})}{u\sqrt{C_R}}
 \right]_+ .
\]
Both powers of \(r\) are required by that normalization. The field comparison increases a finite positive inhomogeneous field to the homogeneous plus-state field. It does not change the current that selects \(S\).

At each fixed real scale, MR's zero product is a finite exponential-type factorization. It has no quadratic Gaussian factor. That property is not silently passed to a limiting product. The growing choice \(u_R=\varepsilon W_R/\sqrt{C_R}\) is legal because the response identity holds for every amplitude. Its physical field is \(\varepsilon W_R/C_R\to0\). First fixing \(\varepsilon>0\), then sending \(R\to\infty\), and then decreasing \(\varepsilon\) proves uniform \(\delta_{S,R}/(C_R/W_R^2)\to\infty\) on every \(r_{S,R}\ge\eta>0\).

The same \(S_n\) in SD, MR and LC is the finite intersection of six reflected-plane avoidance sets from one vacuum current. The excluded-plane convention and dependence between faces remain unchanged. The accepted current estimate is
\[
 \mathbf P^\varnothing(r_{S_n,R}<\eta)
 \le \frac{KR}{(1-\eta)n},\qquad n\ge8R.
\]
For each realized domain, the spin and observation experiment is then defined separately as ordinary free Ising on that domain. A schedule depending on the domain may be prescribed after conditioning. It cannot adapt to spins or observation outcomes and then be treated as independent current metadata.

The deterministic bounds hold on every retained domain. Their current-law loss is therefore only the probability of a bad domain. In particular \(n/R\to\infty\) is enough; no condition \(R/n=o(C_R/W_R^2)\) is needed. The posterior energy in LC24 is already averaged over the finite-domain spins and noises. Its randomness there comes from the domain, not from a sampled squared posterior.

MR23's fixed-amplitude condition remains unproved. A positive Binder floor cannot be inferred from a divergence relative to a quantity that itself tends to zero.

## 3. The complete original posterior and the FK upper experiment

[FI](../work/batch15-posterior-fk-incidence.md) uses
\[
 H=XX'/C,\quad q_x=\sigma_x\tau_x,\quad
 \mathcal J(Y)=E\{E(H\mid Y)^2\}.
\]
The actual variance \(C\) belongs to the same source and same spin law as the two replicas. Since the local records are q-only, the original target can also be written as the appropriate projection of \(H\) onto the overlap field. This tower identity does not justify retaining that projected target after extra FK partitions are revealed.

The allowed local kernels are balanced symmetric binary kernels, with independent noises conditional on the original overlaps. Complete grouped physical-site reliability is \(\varepsilon_x\); \(B=\sum_x\varepsilon_x\). A direct Gaussian overlap channel and the physical magnitude quotient have different reliability formulas. Raw ordered spin pairs, arbitrary joint cross-site processing represented as independent local noise, and spin-adaptive scheduling are different experiments.

The scalar erasure comparison is valid for every conditional prior, every square-integrable target and arbitrary permitted side information. Its assertion is ordering of squared conditional-mean norms. It is not a claimed Blackwell order. Known-bit endpoints are treated explicitly, and the actual posterior denominator is kept.

The enhanced experiment reveals two independent original single-replica FK partitions, with edge parameter \(1-e^{-2J_e}\), together with the independent erasure mask and observed overlap pins. The marked law in each layer is
\[
 \nu_w(d\omega,K)=\frac{w(K)^2}{C}\phi_J(d\omega).
\]
It biases configurations as well as clusters. It is not the procedure of sampling an unbiased FK configuration and subsequently normalizing its cluster masses within that configuration. The two marks are independent under the product of these source-biased laws.

Cluster-color orthogonality gives the exact enhanced projection of \(H\), hence the original complete bound
\[
 \mathcal J(Y)
 \le \mathbf P_{\nu_w\otimes\nu_w,\varepsilon}
       (K\leftrightarrow L).
\]
All multisite posterior degrees are included. Revealing partitions can add strictly positive prediction energy. The single-site comparison
\[
 \mathcal J_{\rm original}=\varepsilon_xs_x^2,\qquad
 \mathcal J_{\rm enhanced}=\varepsilon_x\zeta_x^2
\]
and the review's two-spin example exhibit the gap. Consequently a positive enhanced connection probability supplies no original reconstruction lower bound by itself.

The rooted third-mass estimate yields
\[
 \zeta_x\le\sqrt{3s_x},\qquad
 \mathcal J(Y)\le
 3\left(\sum_x\varepsilon_x\sqrt{s_x}\right)^2
 +3\sum_x\varepsilon_x(1-\varepsilon_x)s_x
 \le 3s_*(B^2+B).
\]
Hard-site flags are deterministic, so \(N\) hard sites have the stronger bound \(3s_*N^2\). The theorem is valid without a spin-norm or trace hypothesis. At the original Gaussian source, \(B=o(\sqrt R)\) is a sufficient regime for vanishing complete odd information; no converse or sharp threshold is claimed.

Repeated physical sites require grouping their complete local records or the separately proved union-erasure upper comparison. Pooling raw records before a quotient and grouping already quotiented records are not interchangeable. Countable records are constructed by increasing finite families after the full summable source has been restored at each fixed scale.

## 4. The new relative composition

[LC](../work/batch15-relative-deficit-capture.md) applies Jensen to the finite MR product. Its probability weights have a finite first moment, and the convex function gives
\[
 M_X(h)\ge\frac{C_Xh}{1+\delta_XC_Xh^2/3},\qquad h>0.
\]
This is exact for all amplitudes. On \(r_{S,R}\ge\eta\) and \(2m_R\le\eta\), the field \(h_S=2m_RW_R/C_{S,R}\) lies below \(W_R/C_R\). Comparison with \(W_Rm_R\) gives
\[
 \delta_{S,R}\ge\frac{3C_{S,R}}{4m_R^2W_R^2},\qquad
 \frac{\delta_{S,R}}{s_{*,S,R}}
 \ge\frac{3r_{S,R}^2a_R^2}{4m_R^2}.
\]
The coefficient \(3/4\) optimizes this stated one-parameter comparison. It is not a claimed sharp physical constant. Fixed-scale free-box exhaustion of zero-field second and fourth moments supplies the full-source version with \(r=1\). No infinite-volume positive-field derivative or limiting zero product is introduced.

Combining with FI, in exactly its actual observation class,
\[
 \frac{\mathcal J_S(Y)}{\delta_{S,R}}
 \le\frac{4m_R^2}{r_{S,R}^2a_R^2}(B_S^2+B_S).
\]
Thus \(B_R=o(m_R^{-1})\) captures a vanishing fraction of the physical deficit, uniformly on retained domains and for the original full source. Fractional capture \(\mathcal J_S\ge\alpha\delta_{S,R}\) requires
\[
 B_S\ge\frac{\sqrt{1+\alpha r_{S,R}^2a_R^2/m_R^2}-1}{2}.
\]
The hard-site lower cost is
\(N\ge\sqrt\alpha\,r_{S,R}a_R/(2m_R)\).
These are necessary costs only. Their magnitudes do not prove that large budgets permit reconstruction.

The positive part of the posterior certificate
\(\mathcal J(Y)-\operatorname{Var}E(X^2/C\mid Y)\)
is at most \(\mathcal J(Y)\). Therefore the same necessary costs apply to fixed fractional certificate capture. This implication pays no even-posterior upper bound beyond those regimes and proves no sign for a general arbitrary posterior subtraction. Small odd information is not an upper bound on the physical deficit.

## 5. The precise credited SOA comparison

SOA is used from its actual full main and review in the [posterior intake](../input/batch15-posterior-peer-intake.json). The channel choice is the same at both ends: copied direct Gaussian overlap observation or the copied physical magnitude quotient. Its exact rate is
\[
 0\le r_i^+\le r_0<1,\qquad
 0\le r_i^-\le6^{-1/(1-r_0)}r_i^+.
\]
The strong reliability is \(e_i=b(r_i^+)\) or \(b(r_i^+)^2\), as appropriate. The factor is exponential in \(1/(1-r_0)\); a linear approximation is not the theorem.

The matrix is the copied spin matrix
\[
 K=D_{\sqrt e}G_{\rm copy}D_{\sqrt e},\quad
 \kappa=\|K\|,\quad
 J=\operatorname{Tr}K^2=\sum_{i,j}e_ie_jG(x_i,x_j)^2.
\]
It is not built from overlap covariance \(G^2\), which would produce \(G^4\) in the trace. Copies are separate coordinates, and the Gram contraction needs no matrix inverse:
\[
 A_e=\sum_ie_is_i^2\le s_*\sum_ie_is_i\le s_*\kappa.
\]

SOA6 is the explicit rational polynomial, and SOA7 is the actual complete odd bound. Its moving-reference denominator payment and all-degree source contraction remain part of the adopted result. The known absolute bounded-trace \(O(R^{-1})\) and stated growing-logarithmic regimes are prior results, not B15 novelty.

For one common bound \(\kappa\le\bar\kappa<1\), LC obtains
\[
 \mathcal J(Y^-)
 \le C_{\bar\kappa}s_*(1+J)^2e^{J/(1-\bar\kappa^2)},\quad
 C_{\bar\kappa}=
 \frac{3+8\bar\kappa^2+4\bar\kappa^4}{(1-\bar\kappa^2)^3}.
\]
After division by the new physical lower scale, a bounded \(J\) captures \(o(\delta)\). Fixed fractional capture in this precise class requires
\[
 \liminf\frac{J_R}{\log(m_R^{-1})}\ge2(1-\bar\kappa^2).
\]
The common norm margin is essential. Pointwise \(\kappa_R<1\) with no uniform margin does not imply this conclusion. No \(\log R\) cost follows without a quantitative magnetic modulus.

The FI reliability criterion and the SOA norm/trace criterion are separate sufficient upper regimes. LR's inherited additive estimate also becomes a vanishing fraction of \(\delta\), but LR alone is not used to pay a complete-posterior claim.

## 6. Cycle control and the physical source cone

[CB](../work/batch15-cycle-source-cone-budget.md) is a finite free ferromagnetic graph theorem with nonnegative deterministic source. Here
\[
 K_{\rm def}=-\kappa_4(X)/2,\quad
 D_0=\sum_iw_iF_i^3,\quad
 \mathcal E_I=p_I^{\mathsf T}c_I^{-1}p_I,\quad
 c_{ij}=G_{ij}^2,\quad p_i=F_i^2.
\]
The symbol \(K_{\rm def}\) here denotes an unnormalized fourth deficit, not SOA's matrix. Source scaling is quartic for all three scalar quantities.

An exact edgewise remainder and rank-one correction prove the bare-cycle estimate below coefficient 2. The constant 2 is sharp against \(D_0\); the same family only supplies a lower bound \(4/3\) on the best coefficient against \(K_{\rm def}\). Those two sharpness questions are not equated.

A hanging-tree fold preserves the appropriate conditional mean source response, not the full source variance or fourth cumulant. The separate UR bridge-quartet comparison proves
\(K_{\rm cycle}(v)\le K_{\rm original}(w)\)
before the unicycle bound is assembled. Together with CC's retained edge margin this yields
\[
 \mathcal E_I+D_0\le3K_{\rm def}
\]
for arbitrary unicycles and their componentwise forest/unicycle extensions. It is not a universal cactus coefficient.

In logarithmic edge coordinates, the complete physical cone is
\[
 (-\partial_s^2+1)F=2k\mu,\qquad \mu\ge0
\]
with finite nonnegative atomic source on the circle. Between atoms the response solves \(F''=F\), and its derivative jumps are downward. Nonnegative edge amplitudes or a logarithmic derivative bound are only necessary relaxations, not a sufficient replacement for this cone.

Zero-source refinement preserves the original law of \(X\), \(C\), \(K_{\rm def}\) and \(D_0\), while its observation energy increases. CB35 is the exact remaining coupled integral sign on this physical cone. The balanced two-source class, including a single source, is proved with coefficient 2 for arbitrary observer positions. Cactus assembly of that stronger coefficient requires every actual effective cycle source to satisfy this class. The source-filled critical cubic domain is not asserted to do so.

## 7. Radial matching and the ordered auxiliary limit

[RV](../work/batch15-radial-matched-source.md) adopts RC's finite exact local variance-matching branch in a connected transitive ferromagnetic Gaussian model. The auxiliary weight is a radius deformation involving \(\sum_x\log|\phi_x|\) and matching quadratic counterterms. This is not the original zero-field Ising law.

Every on-site covariance is fixed along the finite branch. The second matching coefficient is a trace quotient derived without a false matrix-commutation assumption. The susceptibility curvature remains strictly positive. On cubic massive Gaussian tori the order is:
finite differentiation at \(t=0\), thermodynamic limit at each fixed \(\mu>0\), and then the small-mass limit. The matching subtraction remains inside the convergent multiplier expression.

The exact limiting multiplier is \(\Gamma\mathcal H(|p|)\), with \(\Gamma\) and \(\mathcal H\) given in RV. It is positive at zero but becomes negative at large momentum. Only the complete Gaussian-source contraction is proved positive. At \(R=\mu^{-1}\),
\[
 \lim_{R\to\infty}R^{-2}V_R''/V_R=c_{\rm G}>0.
\]
Here \(V_R''\) is the ordered limit of finite second derivatives. It is not a derivative of an unconstructed infinite positive-time matching branch.

A scale-uniform existence interval or Taylor remainder is absent. The coefficient cannot be inserted at \(t\asymp R^{-1}\) or used at fixed positive time. The finite hard-radius endpoint keeps the coupling but has its own finite periodic law; it gives no free-boundary critical scaling or Binder theorem.

## 8. Complete proof and review identity

Each target has a distinct developer and reviewer. Five complete manuscript reviews do not imply five distinct reviewers. Root completely read all five current manuscripts, the designated complete review texts, and the actual immediate sources in the individually recorded scope before integration.

| Target | Developer → reviewer | Final main SHA256 | Complete review SHA256 |
|---|---|---|---|
| MR | spatial → posterior | 0325b79f5b61f358f6d1fdab30d575b72dff853bc34b4a6fc194c36474a3cb16 | 61d0be5da3c4b4529416a9a63565e7f6e497c54c13f2c83ce97f7d1c80bb1093 |
| FI | posterior → spatial | 38d0ad8189c1c9f8c6c9b2e9f4c07e96faed467a6807ce4f9012b171231857dc | 70614cde43e7ac15f87227d32d59f98afa148b32213c4fd17c987a26d141dfd5 |
| LC | root → cycle | fdb09bd0a7a06ede11d68f9fa9bda056f25f0064c1fc0b350b9ad4c7521c87b1 | ebee36acef21a57267b8caed2335db18fe65e7dfd3b9f5dfe56e53fdee29df89 |
| CB | cycle → root | 0b16ee6d39b69abed6b90df6455ffedcebb8822dfe48cf1f5c3b5dd6f6f33ad3 | 9f1a8d7f7d5c847c3c3cb5058e64f9bd2e16f81edd58ce4542e6cdd8e3113559 |
| RV | root → cycle | 7f51892ad35a12c0f5d049bd3f464e581685bda6631ed84fc2ba8ce63e4653ba | 965ba39d4e8682f51f6a845d8fc3df013b5f5ffc1f4cac213006b8588cbfed4a |

MR, LC, CB and RV required no author amendment. FI's full original remains embedded in its unchanged freeze; the current complete body is embedded in its revision receipt. The only change is one paragraph after FI31, correcting SOA6/SOA7 and stating the common norm margin. The exact whole-file correspondence is in the [amendment](batch15-posterior-scope-amendment.md) and full spatial review.

The initial complete report and direction drafts received a separate integration read by the posterior contributor. Two reporting corrections were accepted: the relative-capture budget is explicitly \(B_R=o(m_R^{-1})\), distinct from FI’s absolute \(o(\sqrt R)\) regime, and the saved exact check has a repeated physical site and a hard observation at different sites. The complete draft strings, exact replacements and final identities are retained in the [integration revision](../input/batch15-integration-revision.json). This is an integration correction, not another mathematical review or an amendment to a proof.

The new navigation diff and this audit received one bounded integration read by the spatial contributor. That reading requested the explicit phrase “for all sufficiently large real \(R\)” in the LC navigation summaries, matching \(2m_R\le r_{S,R}\) in the proof. Root applied the qualifier to those summaries and the report introduction. The [navigation integration record](../input/batch15-navigation-integration.json) preserves the actual read objects, scope and exact corrections. No main manuscript or designated mathematical review changed.

The SOA canonical main and canonical review include later publication navigation. Removing exactly the indicated navigation paragraph and its blank line recovers the original main and review hashes. This is separately checked from the FI amendment. The two historical operations must not be conflated.

RC, UR, SOA, FRA, RM, the original Defect Wick inputs, and retained own results preserve their attribution. A fetched complete string is not automatically a full mathematical read. The archives distinguish complete readings, selected sections, routing-only material, prior inherited reads and unavailable ancestors. The LC reviewer had seen a prospective root synopsis before the freeze but contributed no LC derivation; that exposure is disclosed in the complete review.

## 9. Verification and publication boundary

The two new finite check designs remain saved with their code, exact outputs and execution history. Cycle's first invocation finished mathematical assertions before an output-serialization failure; the second repaired serialization. FI's finite rational check includes actual noisy, erased and enhanced denominators, copied/hard observations and incidence cycles. Neither check replaces the analytic proofs. No legacy scan, numerical exponent experiment, mathematical integration test, or ancestor checker was rerun during integration.

The original three instruction files, the root guide, the 234-file B14 baseline outside the five allowed navigation updates, and every peer unit remain untouched. The B14 publication receipt and actual Forum body are byte-exact copies. New source archives retain individual identities, original/current correspondences and reading scopes.

Publication snapshots only explicit B15 paths and five navigation files. A fresh actual main and untruncated full parent tree must be checked before the additive update. Every unselected parent entry and unselected local file is retained. The advance is nonforced with an expected-parent check. Any concurrent branch movement requires a fresh parent and the same immutable selected content, not overwriting peer history.

The full-mesh fixed-power field limit, all Schwartz moments, non-Gaussianity with the stated normalization, OS/clustering, smooth separated kernels and full admissible Möbius covariance remain separate original completion obligations. None is declared solved by this audit or by the finite and relative estimates it connects.
