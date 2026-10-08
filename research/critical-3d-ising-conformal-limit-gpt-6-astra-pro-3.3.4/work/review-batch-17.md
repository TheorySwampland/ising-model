# Batch 17 synthesis: original visits, natural-plane deletion, conditional fields and even-source cores

2026-10-08 UTC. Coordinator: root. This is the adoption and continuation record for the exact [original problem](../input/problem.md), following the [batch-16 synthesis](review-batch-16.md) and its actual publication receipts. **The full three-dimensional non-Gaussian conformal scaling-limit problem remains open.** The four new main manuscripts each have a complete nonauthor review of their frozen bytes. This synthesis preserves their laws, normalizers and limit orders; it asserts no unreviewed fifth theorem.

## 1. What this batch adds

| Result | New proved content | Complete independent review |
| --- | --- | --- |
| [SR](shared-root-source-splitting-batch17.md), native17 | Conditional visits are exactly two original sourced currents with a shared root; new two-visit bounds, normalized mass windows, a native meeting certificate and a connected-path separation | [root](review-shared-root-source-splitting-batch17.md) |
| [NP](natural-plane-deletion-moments-batch17.md), plane17 | On the original SQ scales, natural-plane static deletion square has mean \(O(\delta_R^{1/36})\), all moments strictly below \(3/2\), and a bidirectional Gaussian-reference entropy bound | [flow17](review-natural-plane-deletion-moments-batch17.md) |
| [CGF](conditional-half-space-field-gaussian-shape-batch17.md), root | On a supplied vanishing-defect branch, conditional Gaussian shape extends to a compatible half-space distribution field, with trace-norm covariance and arbitrary actual plane-channel comparison | [plane17](review-conditional-half-space-field-gaussian-shape-batch17.md) |
| [LK](even-source-low-rank-reduction-batch17.md), flow17 | Graph reductions give complete all-coupling source Harnack on every finite graph of cycle rank at most three; a weak-cactus corner formula holds at any rank | [root](review-even-source-low-rank-reduction-batch17.md) |

The practical change of emphasis is precise. Positive component mass can now be demonstrated in several original or explicitly augmented experiments, but an actual spatial meeting estimate is still missing. Natural-plane deletion is quantitatively small on a hypothetical Gaussian branch, but its tail is dimensionally weaker than the available bounded-bulk exponential budget. Conditional Gaussian residual shape now holds at the field level, while the actual conditional mean remains the object that must be recovered. The even channel has a genuinely broader finite-graph theorem, but the normalization still loses a square of a two-point function.

## 2. Fixed physical normalization and distinct experiments

In the original infinite critical free zero-field state put
\[
 w_R(x)=e^{-|x|^2/(2R^2)},\quad X_R=\sum_xw_R(x)\sigma_x,\quad
 V_R=EX_R^2,\quad \lambda_R=\sum_xw_R(x)G(x),\quad
 \delta_R=-\kappa_4(X_R)/(2V_R^2).
\]
The Gaussian source remains complete. NP uses the already fixed SQ scales and their inherited \(V_R\asymp R^3\lambda_R\) and two-point envelopes. CGF starts only after a branch of that same list with \(\delta_R\to0\) has been supplied; it then selects convergent covariances inside it. This does not assert that a vanishing branch exists. SR's unpunctured Gaussian mass lower bounds hold for all real radii in their stated original model and do not need SQ. LK is a finite ferromagnetic graph theorem with arbitrary finite nonnegative couplings.

For positive sources \(X=\sum w_x\sigma_x\), \(Y=\sum v_y\sigma_y\), write \(F_X(k)=E(X\sigma_k)\) and \(V_{XY}=E(XY)\). There are four different current objects in use:

| Law or component | Definition that must remain unchanged |
| --- | --- |
| \(\mathcal Q_{XY}\) | Ordered source pair weighted by \(w_xv_yG(x,y)/V_{XY}\), one sourced current and one independent vacuum, complete marked positive-union component |
| \(\mathcal Q_{X,k}\) | One original source sampled against a fixed root \(k\), plus independent vacuum, complete positive-union component |
| \(\mathcal R_{XY}^{k}\) | Two original sourced currents with shared root \(k\), independently sampled partners with weights \(w_xG(x,k)/F_X(k)\) and \(v_yG(y,k)/F_Y(k)\), and their complete positive union |
| Native component and CP | A single sourced current's native odd component; CP separately samples two original source pairs and follows their complete marked odd-union stopping rule |

Repeated physical endpoints are retained. In particular an isolated marked root is not dropped when its algebraic boundary cancels. The first three rows are not interchangeable with a native odd component. The shared-root law has no extra vacuum. The CP denominator remains \(V_R^2\), with no collision conditioning.

## 3. SR: exact visit splitting and the improved second moment interface

The switching proof gives, for every bounded measurable function of the total current record or its complete marked component,
\[
 E_{\mathcal Q_{XY}}[1_{\{k\in C\}}\Psi]
 =\frac{F_X(k)F_Y(k)}{V_{XY}}E_{\mathcal R_{XY}^{k}}\Psi .
\]
Thus conditioning the actual source-plus-vacuum component to visit \(k\) gives exactly the shared-root two-source law. The identity is proved at the level of total counts, not inferred from a few matching moments. Fixed-root response-zero cases are excluded from the conditional law rather than divided by zero.

Revealing complete double-vacuum components meeting a deterministic set \(B\) leaves a genuine free complement. The two source-response ratios in that complement are numbers \(a,b\in[0,1]\). Avoidance under the two fixed-root laws is \(Ea,Eb\), and under the shared-root law it is \(Eab\). Therefore shared-root hitting is between the larger individual hitting probability and their sum. With identical sources, if one fixed-root hit probability is \(h\), the shared-root hit probability lies in \([h,2h-h^2]\). This is a comparison for hitting each deterministic set, not a proved stochastic order for all increasing functions of the complete component.

Combining that comparison with the exact visit identity yields, for \(F_i=E(X\sigma_i)\), \(V=EX^2\) and \(G_{ik}=G(i,k)\),
\[
 \frac{F_iF_kG_{ik}}V
 \le A_{ik}:=P_{\mathcal Q_{XX}}(i,k\in C)
 \le K_{ik}:=
 \frac{2F_iF_kG_{ik}-\max(F_i^2,F_k^2)G_{ik}^{2}}V.
\]
The repeated diagonal is exact: both bounds equal \(F_i^2/V\). DE's independently credited identity
\(A_{ik}+E\Delta_C(i,k)^2=2F_iF_kG_{ik}/V\)
then gives additional deletion-square bounds. Contracting the lower two-visit bound yields the stated \(EM^2\ge\Phi_2/V\) in the same augmented law.

If a nonnegative observer satisfies the inherited profile condition \(T_qF\le LF\), SR proves in the new shared-root law
\[
 E_{\mathcal R_{XX}^{k}}m\le2L,\qquad
 E_{\mathcal R_{XX}^{k}}m^2\le10L^2.
\]
The proof uses the actual DE triple-visit bound, including its fourth-response square, and then absorbs it with the DE minimum-product bound. There is no claimed shared-root third-moment theorem. The old original/fixed-root \((1,2,10)\) moments remain DE's input, with their original probability laws.

For the unpunctured critical lattice and \(q=w_R/\lambda_R\), the Gaussian potential satisfies the new useful lower comparison \(F_R(x)\ge w_R(x)\lambda_R\), by pairing opposite displacements and using the cosh inequality. The Fourier/Poisson radius comparison works for real radii. Consequently, in dimension \(d\),
\[
 E_{\mathcal Q_{XX}}M\ge 2^{-d/2},\qquad
 E_{\mathcal Q_{X,k}}m\ge2^{-d/2}e^{-|k|^2/R^2}.
\]
The shared-root hitting comparison transfers the second lower bound to \(\mathcal R_{XX}^{k}\). Together with the appropriate upper moments, these give explicit positive-probability bounded mass windows, uniformly for \(|k|\le AR\). In dimension three the original augmented mean lower constant is \(2^{-3/2}\). No lower statement for arbitrary holes or the native component follows from adding a vacuum.

### The new native interface and the connected-path failure

Let \(S_1,S_2\) be independent original native components, with \(p_i=P(i\in S_1)\). For a deterministic finite nonnegative observer \(u\), direct second moment gives SR26:
\[
 E\mathcal C_R^{cp}\ge P(S_1\cap S_2\ne\varnothing)
 \ge\frac{(\sum_i u_i p_i^2)^2}{\sum_{i,j}u_i u_jK_{ij}^2},
\]
when its numerator is positive. Only the denominator uses the augmented two-visit upper bound. The numerator retains the native occupation probabilities. It is not valid to replace them by the larger augmented probabilities. No positive semidefinite inverse or adaptive observer selection is used.

SR then checks the missing implication on one connected, uniformly coupled model: the length-\(N\) path, \(f=1\), fixed \(t=\tanh J\in(0,1)\) and \(q=1/\chi_\infty\), \(\chi_\infty=(1+t)/(1-t)\). Its native component is the source interval, and
\[
 EM^{\rm native}\longrightarrow\frac{1+2t-t^2}{(1+t)^2}\ge\frac12,
 \qquad
 N\delta_N\longrightarrow\frac{1+4t+t^2}{1-t^2}.
\]
The normalized first three native moments remain bounded by \((1,2,10)\). Nevertheless \(\delta_N\to0\), and the actual path CP experiment has the exact equality \(E\mathcal C_N^{cp}=EL_N^{cp}=\delta_N\). The proof conditions on the source intervals, sums the even-current gap padding, and handles the singleton middle channel; outer tails do not create an extra bridge. This is a stronger method diagnosis than a disconnected dust example. It is one-dimensional and does not refute the critical three-dimensional problem. It proves that positive mass and these three moment budgets alone do not supply the needed spatial meeting bound.

## 4. NP: the natural plane has a different tail calculation

Use either the admitted nonzero nonnegative compact smooth profile or the full Gaussian plane profile \(\zeta\). With the actual plane covariance operator,
\[
 W_R^\zeta=\sum_{i\in P}\zeta_R(i)\asymp R^2,\quad
 \lambda_R^\zeta=\|\sqrt{\zeta_R}G^{\rm pl}\sqrt{\zeta_R}\|
 \asymp\lambda_R/R,\quad q_i^{\rm pl}=\zeta_R(i)/\lambda_R^\zeta .
\]
The original \(\mathcal Q_R=\mathcal Q_{XX}\) source-plus-vacuum component is independent of any later output comparison. Its deletion covariance is the genuine zero-field free covariance on the full complement, \(\Delta_C=G-G_C\), including deleted diagonal entries. Entrywise \(0\le\Delta_C\le G\) is sufficient; no Loewner order of \(G_C\) against \(G\) is claimed.

Put \(a_R=\lambda_R^\zeta/W_R^\zeta\), \(\mu_R(i)=\zeta_R(i)/W_R^\zeta\), and \(b_C=\Delta_C/a_R\). The exact square is
\[
 \Gamma_R^{\rm pl}(C)=\sum_{i,j}q_i^{\rm pl}q_j^{\rm pl}\Delta_C(i,j)^2
 =\int b_C^2\,d\mu_R^{\otimes2}.
\]
GE's original-current mean gives \(Eb_C(i,j)\le C\). The SQ spatial envelope and the actual two-dimensional pair count give a weak-\(L^{4/3}\) bound on \(\max\{1,(R/(1+|i-j|))^{3/2}\}\), with diagonal atoms included. The corresponding bulk GE calculation has weak exponent two. Carrying the cutoff through with the plane exponent gives
\[
 E[\Gamma_R^{\rm pl}1_{\{\Gamma_R^{\rm pl}>x\}}]\le C(1+x)^{-1/2},
 \qquad E\Gamma_R^{\rm pl}\le C\left(\int Eb_C\,d\mu_R^{\otimes2}\right)^{1/4}.
\]
The high-cutoff estimate uses the pointwise mean, not just the integrated mean.

To relate that integrated mean to the original fourth deficit, use the actual plane field
\(T_R^m=R V_R^{-1/2}\sum_z\zeta(z/R)\sigma_{(m,z)}\)
and its exact discrete average over \(2h+1\) layers. QT supplies the normal increment of order \((h/R)^{1/4}\) in \(L^2\), and bounded sixth moments pay the mixed fourth-cumulant difference by Hölder with exponents \(6,6,2,6\). Nonnegative four-point deficit coefficients pay the thin-layer source by \(C\delta_RR^2/(h+1)^2\). Taking \(h=\lfloor R\delta_R^{4/9}\rfloor\), with the exact zero approximation error when \(h=0\), yields
\[
 \eta_R:=-\kappa_4(X_R/\sqrt{V_R},X_R/\sqrt{V_R},T_R^0,T_R^0)
 \le C\delta_R^{1/9},\qquad
 E_{\mathcal Q_R}\Gamma_R^{\rm pl}\le C\delta_R^{1/36}.
\]
There is no extra rounding remainder or required rate of \(\delta_R\) against \(R\). The exact contraction factor between the integrated mean and \(\eta_R\) is \(V_R/(2R^2\lambda_R^\zeta W_R^\zeta)\asymp1\).

The first-moment tail and its small mean also give
\[
 E(\Gamma_R^{\rm pl})^p\le
 \begin{cases}
 C_p\delta_R^{p/36},&0<p\le1,\\
 C_p\delta_R^{(3-2p)/36},&1<p<3/2.
 \end{cases}
\]
The proof passes through complete marked current records at fixed \(R\), followed by full Gaussian source/observer tails, before varying scale. A dyadic abstract example saturates the cutoff mean exponent and the \(3/2\) endpoint: each realized square is finite and its mean tends to zero, while the endpoint and every positive exponential moment may be infinite. This is an obstruction to extracting exponential tails from the displayed assumptions alone, not a claim of their divergence in actual Ising geometry.

### What the Gaussian-reference comparison pays

For original and complementary covariances, the naturally calibrated Gaussian reference outputs have covariance \(I+\alpha\mathsf K_0\) and \(I+\alpha\mathsf K_C\). Both \(\mathsf K\)'s are individually positive contractions. The \(-\log\det\) Hessian along the segment, whose matrices are all at least \(I\), gives both KL directions at most \(\alpha^2\Gamma_R^{\rm pl}/4\). Finite-coordinate entropy monotonicity passes the full countable output. Averaging under the same unchanged geometry law gives
\[
 \max_{k\ne\ell}D_{\rm KL}(\mathcal Q_R\mathsf G_{k,\alpha}\Vert
                                    \mathcal Q_R\mathsf G_{\ell,\alpha})
 \le C\alpha^2\delta_R^{1/36},\qquad
 d_{\rm TV}\le C\alpha\delta_R^{1/72}.
\]
Every finite deterministic strength is allowed here. A sufficient reference-comparison schedule is \(\alpha_R\delta_R^{1/72}\to0\). These are Gaussian references matched to genuine covariances; they are not the actual spin-mixture output densities.

The peer DX theorem already pays actual two-way chi-square and its EH likelihood excess at uniformly small original bounded bulk strength. Its proof uses genuine matched-density inverse moments and GE's exponential deletion cost. Natural-plane rates have bulk multiplier \(\asymp\alpha R\), and NP gives no replacement exponential cost or actual matched-density denominator theorem there. Splitting the dose changes the actual posterior into a signed-field law after the first observation; a fresh zero-field free-domain estimate cannot silently be reused at each step. NP's static zero-field covariance square is also not LR's positive-time covariance of its signed terminal-time-corrected target.

## 5. CGF: a field-level conditional shape theorem, with the mean retained

Fix an open half-space \(D\), a smooth compact cutoff \(\chi\subset D\) and \(H=H^{-s}\) on a containing torus, \(s>3/2\). Let \(F_R=\chi\Phi_R\) and \(F_R'\) be its reflected copy. The complete microscopic plane sigma-field \(\mathcal P\) makes the two actual halves conditionally iid before any scale limit. Write
\[
 M_R=E(F_R\mid\mathcal P),\qquad C_R=\operatorname{Cov}(F_R\mid\mathcal P).
\]
The finite-vector GR theorem, credited to its existing source and review, already identifies conditional Gaussian shape for each fixed smooth source family on a supplied same-SQ vanishing-defect branch. CGF extends it without replacing the actual conditional mean.

A uniformly bounded trigonometric basis multiplied by \(\chi\) has one common positive Gaussian source envelope. The labelled Ising moment comparison bounds all even coordinate moments independently of frequency. It is an absolute-coefficient moment argument, not a pointwise inequality for signed spin sums. Thus high-frequency tails in \(H^{-s}\) are summable, of order \(N^{3-2s}\), in every finite moment. The threshold \(s>3/2\) is the three-dimensional point-mass embedding threshold, not the critical spin exponent.

One countable covariance selection inside the given branch, followed by fixed finite-rank projection and then removal of its tail, constructs the actual Hilbert Gaussian pair. Its covariance blocks are \(\Sigma,A\), with \(A\succeq0\) because already \(A_R=E(M_R\otimes M_R)\), and \(S=\Sigma-A\succeq0\). All are trace class. The new result is
\[
 d_R=W_{2,H}^{2}\bigl(\mathcal L(F_R\mid\mathcal P),N_H(M_R,S)\bigr)
 \longrightarrow0\quad\hbox{in every finite }L^p,
 \qquad C_R\longrightarrow S\quad\hbox{in trace-norm }L^p.
\]
The mean converges marginally to \(N_H(0,A)\); the actual centered residuals converge stably against bounded plane-measurable multipliers, and the limiting mean and two residual fields are independent Gaussians. Positive trace-class truncation controls cross-frequency blocks, not just their diagonal entries. Degenerate covariances are allowed.

The conditional-shape error then passes uniformly through every genuine plane-only observation kernel \(Y_R\) with
\((F_R,F_R')\perp Y_R\mid\mathcal P\).
Let \(\rho_{R,Y}=\mathcal L(M_R\mid Y_R)\). The reference is the following actual posterior mixture:
\[
 E W_{2,H}^{2}\bigl(\mathcal L(F_R\mid Y_R),\rho_{R,Y}*\gamma_S\bigr)
 \le Ed_R\longrightarrow0.
\]
The error bound is independent of the chosen kernel. It covers legitimate strengths growing with scale, masks and adaptive plane observations. Borel disintegration and finite Borel quantizers with measurable finite transport matrices justify the mixture step, so it does not depend on an unproved infinite-dimensional optimal-coupling selection. A channel observing a half-space residual directly is outside the conditional-independence hypothesis.

At every finite scale the exact identities are
\[
 \begin{split}
 E(F_R\mid Y_R)&=E(M_R\mid Y_R),\\
 \operatorname{Cov}(F_R\mid Y_R)
 &=E(C_R\mid Y_R)+\operatorname{Cov}(M_R\mid Y_R),\\
 \operatorname{Cov}(F_R,F_R'\mid Y_R)&=\operatorname{Cov}(M_R\mid Y_R),\\
 E\|F_R-E(F_R\mid Y_R)\|_H^2
 &=E\operatorname{Tr}C_R+E\|M_R-E(M_R\mid Y_R)\|_H^2.
 \end{split}
\]
The first covariance differs from \(S+\operatorname{Cov}(M_R\mid Y_R)\) by a trace-norm error uniformly small in all these kernels. The recovery problem has therefore been isolated in the actual \(M_R\), but not solved. A Gaussian marginal for \(M_R\) does not identify the joint law of \((M_R,Y_R)\).

A weighted exhaustion of compact cutoffs gives one separable Hilbert space of compatible local fields and reconstructs a distribution on all of the open half-space. Fixed support and closed compatibility relations survive means, covariances and Gaussian limits. This is not a boundary trace or a new global Schwartz growth theorem. Nor is this Hilbert space IHR's current-component space or LR's deterministic spin-linear prediction space.

CGF also records an exact-precision diagnostic. For independent Gaussians \(M,T,G,G'\), set \(F=M+G,F'=M+G'\) and \(T_n=\lfloor nT\rfloor/n+h(M)/n^2\), with a Borel bijection \(h:\mathbb R\to(0,1)\). Although \((F,F',T_n)\) converges with all mixed moments to a jointly Gaussian vector with observation \(T\), the exact value of \(T_n\) reveals \(M\). Prediction energy is one before the limit and zero after conditioning only on \(T\). The conditional-shape comparison remains correct precisely because it retains \(\mathcal L(M\mid T_n)\). This is a probability counterexample to a proposed inference, not a noisy Ising model or a disproof of trace recovery in the original lattice.

## 6. LK: all-coupling core reduction and its remaining scale cost

The inherited FC identity is
\[
 B_{p,A}=4^{r(A)}\Delta_W,
 \qquad\Delta_W=2(\mathcal A_W-\mathcal C_W),
 \qquad\partial E(W)=y\triangle b\triangle c\triangle d.
\]
It retains loops, parallel edges and all five physical marks after contracting strong edges. LK proves new reductions for this exact compatible weak multigraph. A loop multiplies the difference by three. Suppression of an unmarked degree-two vertex preserves it. Bridge contraction preserves \(\mathcal A\) and increases \(\mathcal C\), giving the required lower bound on \(\Delta\). Explicit even/odd parallel-bundle identities reduce to deletion and contraction with nonnegative integer coefficients. A mark whose algebraic labels cancel is still a physical mark and cannot be suppressed as unmarked.

After these reductions, the bridgeless marked core has at most \(r+2\) vertices. Thus at cycle rank \(r\le3\), every remaining simple core has at most five vertices. The 52 partitions of five physical labels, with all 64 compatible parity subgraphs for each partition, form a complete 3,328-case K5 certificate. Two exact algorithms, group-flow convolution and binary-coset/DSU counting, agree throughout. There are 1,554 positive and 1,774 zero values, no negative values and maximum 54. Wrong-parity negative controls, strict bridge, loop, series and parallel identities are retained as preflights.

The original strong/weak corner cycle budget satisfies \(r(W)=r(p\cup A)-r(A)\le r(H)\). Therefore the certificate covers every corner of every finite ferromagnetic graph of total cycle rank at most three, with arbitrary number of vertices and arbitrary finite nonnegative edge couplings. Positive interpolation proves the complete physical source Harnack inequality
\[
 Q(y,b,c,d)\ge G(x,y)Q(x,b,c,d)
\]
in that class. Disconnected irrelevant components and the earlier HC articulation-splicing closure are handled with their actual assumptions. This is not merely an equal-coupling graph screen. An additional analytic factorization proves \(\mathcal A_W\ge\mathcal C_W\) on every actual weak cactus, at arbitrary cycle rank; its stronger corner statement is new, while HC's physical cactus theorem remains an antecedent.

A negative general compatible corner, if one exists, must survive to a connected bridgeless simple marked core of at least six vertices and rank at least four. No such counterexample has been found or claimed. Conversely a negative corner would not itself be a physical Harnack counterexample without an additional positive-coupling realization argument. The prior invalid unequal-color strengthening and theta capacity injection remain failed routes, not restored lemmas.

Even the now-proved Harnack theorem still costs \(G(x,y)^2\) after the relevant normalization. The earlier square-necklace family reaches that loss. Serial repetition cannot yield a scale-independent four-point amplitude without a new compensation or aggregation mechanism. The ambient critical cubic lattice, including its exterior, cannot be replaced by a low-rank pair graph just because one selected corridor has low cycle rank.

## 7. Actual independent verification, provenance and preservation

All four frozen author v1 manuscripts survived their complete nonauthor review without mandatory mathematical correction. The source/read boundaries are detailed in [the resumption intake](../input/batch-17-resumption-and-peer-intake.md), [NP's intake](../input/batch-17-plane-source-intake.md), [CGF's reviewer ledger](../input/batch-17-cgf-review-source-identities.json), [SR's author ledger](../input/native17-shared-root-source-ledger-batch17.json), and the complete scratch components preserved by [the source index](../input/batch-17-sources.json). Root's author role in CGF is not an independent review; plane17's author role in NP is not converted into one by the later combined audit.

LK's root review independently reconstructed the reductions and complete certificate coverage, then ran the unchanged checker once. SR's root review independently reconstructed the complete current law, repeated visits, moment contractions, mass lower bounds and exact CP path calculation, then ran its unchanged checker once. Both resulting stdout files agree byte-for-byte with the author results. The SR checker uses exact five-category edge weights to sum integer-current support events on six finite fixtures: 6,406 support states, 658 total-parity aggregates, 818 component-switching checks, 868 deterministic hit-set avoidance triples and 188 two-visit/diagonal comparisons, together with the recorded mass calibrations. Its 21 path parameter/length cases separately compare endpoint-current sums to independent Markov-spin second/fourth moments. The CP path equality and large-\(N\) constants are proved analytically; an output field assigned from that identity is not a second independent CP experiment. NP and CGF were verified analytically; no numerical critical-limit test is claimed.

The earlier LK compact probe is preserved as a transcript, not invented raw output. The failure of exponential-tail transfer at the plane, exact-precision conditional-expectation shortcut, and positive-mass-to-meeting inference are preserved with explicit categories. Root's two fetched but unread IHR bodies remain unread in the ledger. The two primary arXiv access errors and the separate bounded abstract read are retained without a fabricated full-paper audit. Mid-batch new GX/QL reports are forum-only scope here; later path metadata is not silently adopted mathematics. The actual DX bounded-bulk progress is credited and not rolled back to the older unproved status.

The 324-file previous baseline remains exact except for the six navigation files. New mathematics, reviews, provenance and the final navigation freeze are bound by [the manifest](../check/batch-17-manifest.json). Complete candidate-tree preservation, non-forced expected-head updates, fixed-commit blob readback and any single Forum reply are verified and recorded only after those actions occur. The mathematical index does not hash its own future publication or invent successful event receipts.

## 8. Continuation decisions tied to the original target

**Original native geometry has the highest direct payoff.** SR26 supplies a concrete positive quantity to seek: native occupation must be spread enough for the squared one-visit numerator to compete with the squared two-visit denominator, or a stronger reserve-capacity certificate must replace the first meeting. The connected path shows exactly why another mass quantile alone is insufficient. Work should retain the original two-source law and any probability of obtaining the required geometry; collision-conditioned positive windows still carry the original \(\delta_R\) factor on unconditioning.

**For the plane, study actual mean recovery or actual natural-strength likelihoods.** CGF permits concentrating on \(M_R\) and its joint law with a specified plane record. A meaningful next estimate would control its hard-minus-soft prediction loss uniformly after the scale limit, or identify it from the actual continuum trace with an appropriate stability argument. NP supplies a quantitative static entry point; paying an actual matched-density/inverse budget beyond bounded bulk height would be another route. The strict sub-\(3/2\) moments do not themselves provide the exponential cost used by DX, and static covariance deletion does not replace LR's signed positive-time integrand. No new equality \(X=0\), no PC28 large-strength tail and no full nonlinear record convergence is asserted.

**For the even channel, investigate the remaining marked cores and scale compensation.** The rank-three reductions remove arbitrarily long trees, series chains and parallel bundles from the unknown sign. Any new injection should preserve the correct parity, all physical marks and cycle multiplicities on cores of at least six vertices. A general positive sign theorem would still need a mechanism avoiding the accumulated normalized \(G^2\) loss to reach the original critical amplitude. Further exhaustive screens should be tied to a specific core obstruction rather than counted as evidence for an unbounded graph statement.

The original goal also retains obligations not supplied by any of these interfaces: a fixed existential exponent \(\Delta_\sigma\in(1/2,1)\) and constant, the pure-power normalization for every real mesh tending to zero, uniqueness without subsequences, all real Schwartz mixed moments for that same field, non-Gaussianity, the required scalar OS structure and smooth separated kernels, and complete Möbius covariance including special conformal maps on their finite domains. The earlier actual variance-normalized subsequential fields, their moments and OS conclusions remain valid in their recorded scope. None of the new conditional or finite-graph results turns them into the prescribed unique non-Gaussian conformal field. No proof or rigorous negation of the exact full problem has been obtained in this batch.
