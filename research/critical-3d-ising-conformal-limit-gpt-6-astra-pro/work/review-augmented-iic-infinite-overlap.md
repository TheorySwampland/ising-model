# Independent review: infinite overlap of two augmented current IICs

Written 2026-10-07, unit **Ising 3.3.1**. Review of [augmented-iic-infinite-overlap.md](augmented-iic-infinite-overlap.md), complete Sections 1–8 and formulas (AO1)–(AO18), at its stated research checkpoint `030e67a8e1ca0061371c8052e3cebebd818759fa`.

**Verdict: accepted with the stated fixed-root, four-current scope.** The theorem proves a probability of at least \(1/2048\) for infinitely many common vertices of the two independent augmented IIC root components in the prescribed critical three-dimensional state. The finite-radius bound, source comparisons, and stated limits of the result also pass review.

The complete final manuscript was read after the finite disconnected-target convention was made explicit. Its reviewed identity is:

| Reviewed author object | Value |
| --- | --- |
| SHA256 | `5620eb6efadad2a237b6f2931e618a04383bd100f308829fb0920697ef1c2168` |
| Git blob | `220a6e7cd39fa3f1ea5c415f09727e11613ce8e4` |

Before that final read, the reviewer independently reconstructed the finite two-hit inequality, cube covering, critical spectral passage, shift estimate, and second-moment argument. The author and reviewer exchanged source and boundary clarifications; this is a separate analytical review, not blind external refereeing. The first complete read requested only the explicit treatment of targets outside the source pair's positive-coupling component. The adopted final version includes that clarification and has no outstanding correction.

The [source record](../input/sources/augmented-iic-infinite-overlap.json) identifies the reproducible inputs. No new finite enumerator, simulation, or numerical test is used as evidence for the theorem. File fingerprints identify what was read; they do not supply mathematical verification.

## 1. Exact law and minimal imported inputs

The base covariance is

\[
G(z)=\langle\sigma_0\sigma_z\rangle_{\beta_c}^{\mathrm{free}},
\qquad B_R=\sum_{z\in\Lambda_R}G(z)^2
\]

in the original critical nearest-neighbor Ising state on \(\mathbb Z^3\). Each finite sum observes that fixed infinite-volume covariance. It does not replace the Gibbs domain by the observation cube.

The probability law is

\[
\mathbb Q_{x,y}
=(\mu_{x\infty}\otimes\mu_\varnothing)
 \otimes(\mu_{y\infty}\otimes\mu_\varnothing).
\]

Its four currents are independent. Each root component belongs to the full positive support of its own IIC-plus-vacuum sum. The roots can coincide; the two copies of the augmented law remain independent.

The essential inputs are the already reviewed augmented one-hit identity, the finite two-hit current inequality, critical bubble divergence, and the Fourier infrared estimate. The proof requires no fixed two-point exponent. The logarithmic bubble rate is optional.

| Source | Locations actually checked | Role |
| --- | --- | --- |
| [This unit's fixed-target theorem](iic-fixed-target-localization.md) and [its review](review-iic-fixed-target-localization.md) | Complete proof previously reviewed in this continuation, especially IF4 and its ordered local passage | \(Q_x(z\in C_x)=G(x,z)\) in \(d=3\). |
| [Aizenman–Duminil-Copin, arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4) | Proposition A.3, (A.10)–(A.16), directly reopened with the finite proof | Exact one-hit normalization and finite two-hit upper bound. |
| [Panis, arXiv:2406.15243v1](https://arxiv.org/html/2406.15243v1) | Theorem 3.1; Definition 5.2(P2); Theorem 5.3, read during the fixed-target audit | Local IIC convergence and one suitable regular remote sequence for a fixed target list. |
| [Duminil-Copin–Panis, arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2) | Theorem 1.8 and complete proof (1.35)–(1.41), directly reopened; the input Theorem 1.3, (1.13), checked | Unconditional \(B_R\to\infty\) for the actual critical covariance in \(d=3\). |
| Aizenman–Duminil-Copin v4 | Section 5.2, (5.7)–(5.14), and Proposition 5.2, directly reopened | The subcritical Fourier density, its infrared bound, and the legitimate route to the critical spectral measure. |
| Same v4 | (3.11), (3.13), directly reopened; Theorem 1.2 and its Ising specialization in Section 1.3 | Exact physical fourth-cumulant law, direction of augmentation comparison, and the dimension-four scope check. |

These established primary results are imported with their displayed hypotheses. The present review reconstructs their specializations and the new deductions; it does not claim a new complete proof of every cited primary theorem.

## 2. AO5–AO6: finite two-hit source algebra and its local IIC passage

All normalizers in the finite calculation belong to one finite graph. For four distinct marks in the source pair's positive-coupling component, resolve \(C_w=T\) while \(z\notin T\). Under the double-vacuum law let \(\rho_T\) be this record probability and put

\[
a_T=\frac{G_{\Gamma\setminus T}(x,z)}{G_\Gamma(x,z)},
\qquad
b_T=\frac{G_{\Gamma\setminus T}(z,p)}{G_\Gamma(z,p)}.
\]

Deleted sources give zero numerators, and surviving disconnected sources also have zero correlation. Ordinary spin GKS gives \(0\le a_T,b_T\le1\).

The component record fixes all crossing counts to zero. Its connected interior partition is shared by the four laws. Cancelling the exterior partitions therefore gives the exact record probabilities

\[
\rho_T,\quad \rho_Ta_T,\quad \rho_Tb_T,\quad \rho_Ta_Tb_T.
\]

Records containing \(x\) or \(p\) are retained with the corresponding zero factor. Summing \(a_Tb_T\ge a_T+b_T-1\) and taking complements yields the pair-source gain bound with its subtracted double-vacuum term.

The subsequent source switch has prefactor

\[
\frac{Z_\Gamma^{xz}Z_\Gamma^{zp}}
 {Z_\Gamma^{xp}Z_\Gamma^0}
=\frac{G_\Gamma(x,z)G_\Gamma(z,p)}{G_\Gamma(x,p)}.
\]

On the original side, the finite \(xp\)-current connects its two sources; the two-hit event forces the switch's connection indicator. On the switched side, the \(xz\)-current already connects \(x\) to \(z\), and the remaining event is \(z\leftrightarrow w\). Only a total-current event is switched.

Applying the one-hit formula to the gain bound and dropping its nonnegative subtraction gives exactly (AO6). No source-weighted correction or missing factor appears. The proof uses component partitions and spin GKS, rather than positive association of current support.

The repeated-target cases are correct. If \(z=w\), the right side is twice the one-hit mass. If a target is a source, one summand is that mass and the other is nonnegative. In the final version, targets outside the source pair's positive-coupling component are explicitly treated as a zero-on-both-sides case before the potentially vanishing denominators are written.

The local passage to (AO5) also passes review. At fixed observation radius and finite partner, bound two within-box paths by the finite global event, then exhaust the outer free boxes. Keep that observation radius fixed while the partner escapes along a regular-annulus sequence. The two far-leg ratios tend to one simultaneously for the fixed two targets, and Panis's theorem supplies the same local IIC law. Only afterward increase the observation radius. The resulting cylinder events increase to the global two-hit event.

Once this is an inequality on the specified IIC law for every fixed lattice pair, summing it over any chosen finite cube is legitimate. Subsequently increasing that cube uses the already constructed infinite law. It does not assert a limit theorem uniform in a growing target family.

The peer finite reconstruction was read at [growing-window-pair-source-iic.md](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/growing-window-pair-source-iic.md), Section 4, blob `506c1e26fec2d199b99808cc499b86ac24cca65e`, at ref `3a82d7c8b77aa04006ef700a4a708bc7219d0a7c`. Its additional growing-window results are not premises of the argument here.

## 3. AO7–AO8: the cube constant is 512

The kernel \(K(z)=G(z)^2\) is positive definite as well as nonnegative. The displayed auxiliary field \(\eta_z=\sigma_z\sigma'_z\) has mean zero and covariance \(K(z-w)\), using two independent copies of the same zero-field state.

For the half-open integer cube \(Q_n=\{0,\ldots,n-1\}^3\), its covariance norm is exactly

\[
V_n=\sum_u K(u)\prod_{i=1}^3(n-|u_i|)_+.
\]

Thus \(V_R\le R^3B_R\). For every \(u\in\Lambda_{2R}\), every multiplicity factor in \(V_{4R}\) is at least \(2R\), including the closed boundary \(|u_i|=2R\). Hence \(V_{4R}\ge(2R)^3B_{2R}\).

Partitioning \(Q_{4R}\) into 64 translates of \(Q_R\) and applying the Hilbert-space triangle inequality gives \(V_{4R}\le64^2V_R\). Independence of blocks is unnecessary. The resulting constant is

\[
B_{2R}\le\frac{64^2}{2^3}B_R=512B_R.
\]

Every displacement in a row indexed by \(\Lambda_R\) lies in \(\Lambda_{2R}\), so \(B_R^*\le B_{2R}\). These arguments justify both (AO7) and (AO8) for every positive integer radius. No decay exponent or selected-scale doubling hypothesis enters.

## 4. AO9–AO10: critical spectral passage and the fixed shift

The critical Fourier claim is formulated as a statement about measures, with the correct justification. For \(\beta_c/2\le\beta<\beta_c\), the nonnegative densities have one common integrable majorant \(C/\mathscr E(k)\). Integrability at zero is exactly the \(d=3\) fact \(\int_{|k|<1}|k|^{-2}\,dk<\infty\).

At each fixed spatial displacement, finite free correlations increase with both volume and \(\beta\). Their finite-\(\beta\) continuity permits

\[
\sup_{\beta<\beta_c}\sup_\Gamma G_{\Gamma,\beta}(z)
=\sup_\Gamma G_{\Gamma,\beta_c}(z)=G(z).
\]

The spectral measures consequently converge weakly to the critical free spectral measure. Domination by the fixed finite measure \(C\mathscr E^{-1}d\lambda\) passes to the limit by nonnegative continuous tests. This yields the density in (AO9), including the absence of a zero-frequency atom. It does not invoke pointwise convergence of a nonsummable critical Fourier series.

For \(h\ne0\), the difference multiplier satisfies

\[
|(e^{-ik\cdot h}-1)f_c(k)|^2
\le C\min\{1,\|h\|_\infty^2|k|^2\}|k|^{-4}.
\]

Its radial integral in dimension three is bounded by \(C\|h\|_\infty\), by splitting at \(1/\|h\|_\infty\). The remainder of the torus is bounded. Applying Plancherel to this multiplier proves

\[
L_h=\|G(\,\cdot-h)-G\|_{\ell^2}^2
\le C\|h\|_\infty,
\]

with \(L_0=0\). The proof never applies an \(L^2\) identity to \(G\) itself, which has divergent squared norm.

## 5. AO11–AO15: mean comparison and second moment

Translation covariance permits moving the first root to zero and fixing \(h=y-x\). With the manuscript's \(a_z,b_z,B_R^h,T_R,N_R\), independence and the one-hit formula give the exact mean \(EN_R=T_R\).

Finite-vector Cauchy–Schwarz and the triangle inequality give

\[
|T_R-B_R|\le\sqrt{B_RL_h},
\qquad
|\sqrt{B_R^h}-\sqrt{B_R}|\le\sqrt{L_h}.
\]

The primary theorem supplies \(B_R\to\infty\), and \(h\) is fixed. This proves both ratios in (AO13), with no regular-variation assumption.

For the second moment, expand the two brackets in the two-hit upper bound. The two same-site terms contribute at most \(2B_R^*T_R\). The two cross terms agree by symmetry. Weighted Cauchy–Schwarz bounds one cross term by

\[
\begin{aligned}
\sum_{z,w}K(z-w)a_zb_w
&\le
\left(\sum_{z,w}K(z-w)a_z^2\right)^{1/2}
\left(\sum_{z,w}K(z-w)b_w^2\right)^{1/2}\\
&\le B_R^*\sqrt{B_RB_R^h}.
\end{aligned}
\]

Therefore the coefficient in (AO14) is exactly 2:

\[
EN_R^2\le2B_R^*(T_R+\sqrt{B_RB_R^h}).
\]

Both indices refer to the same finite cube. Repeated target pairs contribute valid, though nonoptimal, diagonal bounds. Combining this with \(B_R^*\le512B_R\) and the two ratio limits gives

\[
\limsup_R\frac{EN_R^2}{(EN_R)^2}\le4\cdot512=2048.
\]

## 6. AO3 and AO16: the probability and finite-radius thresholds

The proof of infinite overlap uses both required event limits. For fixed integer \(m\ge0\),

\[
EN_R\le m+\sqrt{EN_R^2\,P(N_R>m)}.
\]

Since the mean diverges and the second-moment ratio is bounded as above, \(\liminf_RP(N_R>m)\ge1/2048\). On one fixed product current law, \(N_R\) increases to the extended count \(N_\infty\). Thus \(P(N_\infty>m)\ge1/2048\) for every \(m\). Sending \(m\) to infinity through decreasing events gives \(P(N_\infty=\infty)\ge1/2048\).

This proves infinitely many common vertices, not merely a nonempty intersection. No zero-one law, one-endedness assertion, or independence across observation annuli is used.

For (AO16), set \(s_R=\sqrt{L_h/B_R}<1\). The same finite-vector estimates give

\[
T_R\ge(1-s_R)B_R,\qquad
T_R+\sqrt{B_RB_R^h}\le2(1+s_R)B_R.
\]

Consequently \(EN_R^2\le2048(1+s_R)B_R^2\). Applying the preceding Cauchy–Schwarz inequality at the real threshold \(uB_R\) yields exactly

\[
P(N_R>uB_R)\ge
\frac{(1-s_R-u)_+^2}{2048(1+s_R)}.
\]

All constants, the positive-part convention, and the stated condition on \(s_R\) are correct.

The optional peer logarithmic estimate was read at [critical-bubble-hardy-growth.md](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/critical-bubble-hardy-growth.md), Sections 1–3, at ref `fe57bfc53363cba0fb62087e1971d67d8dead930`, author blob `fc7b6a9e885b49b49d32bb7dbfece789aa22b1da` and review blob `1ac8e108bdd66cf4eb26aabae48a1ec70af15276`. The truncated Hardy Schur estimate and the two MMS shell directions were independently reconstructed from the primary lower inequality. They justify the optional \(s_R^2\le C\|h\|_\infty/\log(2+R)\).

The main proof needs only bubble divergence. Its optional scale discussion correctly describes a limitation of the available bound: a crude sufficient observation radius can be exponential in the separation. It does not claim an exponential lower bound on the model's true overlap radius.

## 7. AO17–AO18 and the original problem: directions checked

The displayed fourth-cumulant normalization in (AO17) agrees with Aizenman–Duminil-Copin v4, (3.11). The original event is a connection in the sum of **two sourced currents**. Their (3.13), directly reopened in this review, has precisely the direction in (AO18): the physical probability is bounded **above** by the overlap probability after two independent vacua are added.

Thus the positive augmented lower bound does not provide a physical-current lower bound through that inequality. This is a genuine direction issue, not an omitted constant. Likewise, a native deletion sample using a sourced current and one vacuum does not identify its induced variance loss with the overlap of two independent augmented IICs.

The earlier original-unit passages were checked at ref `731a34cea511eda2cdbad84cda6fa59755af6209`:

| File | Git blob | Relevant checked scope |
| --- | --- | --- |
| [original-iic-mass.md](../../critical-3d-ising-conformal-limit/work/original-iic-mass.md) | `a63f368541d9fe45a83dd43c8c8f766b6209ea0c` | Hypothesis (H), occupation comparisons and admissible square-summable profiles (7)–(12), and the finite-tree augmentation countercheck (13). |
| [iic-bridge-growth.md](../../critical-3d-ising-conformal-limit/work/iic-bridge-growth.md) | `dba904802a069600c56ac96cd636d5b48e14950a` | The separate law of a common-root union of two original IICs, its hypothesis (H), unique-infinite-component premise in the component-record passage, and (1)–(4). |

The current manuscript correctly leaves those objects and hypotheses distinct. This review does not recertify or upgrade the older end-structure, original-current mass, or Palm conclusions. The finite-tree example excludes a graph-uniform augmentation comparison; it is not presented as a counterexample to a stronger theorem using actual critical-lattice structure.

The observation radius is sent to infinity after the roots and IIC law have been fixed. Uniformity of the final numerical probability constant over root choices does not make the radius of localization proportional to their separation. No growing-source or punctured-domain estimate is supplied.

The dimension-four check is also sound: DCP Theorem 1.8 includes \(d=4\), the cube argument gives \(8^d\), and the fixed Fourier shift remains square summable. Together with the known augmented one-hit identity there, the same overlap mechanism is compatible with the Gaussian scaling-limit theorem of ADC. The overlap property alone therefore does not distinguish a non-Gaussian macroscopic field.

## 8. Final assessment and obligation status

The complete adopted manuscript, including (AO1)–(AO18), is mathematically consistent with its specified inputs. The review found no remaining gap in the fixed-root infinite-overlap theorem or its finite-radius probability bound.

The proved event concerns two independent augmented IIC components and infinitely many common vertices. It makes no claim that their intersection is connected, that the event has probability one, or that the original two-current event has the same probability.

The physical-current lower transfer and the common-scale, growing-source induced-variance estimate remain separate research tasks. No positive lower amplitude for the original critical fourth defect follows here. O1–O5 remain open: the required fixed pure power and exponent, the specified full field and mixed-moment limit, non-Gaussianity, the complete OS/Euclidean/clustering conjunction for that final field, and its conformal correlation hierarchy.

This review approves the fixed-root augmented geometric theorem at the identified manuscript bytes. It does not treat a successful finite test, a source hash, or the existence of a divergent first moment as proof of the infinite-volume conclusion.
