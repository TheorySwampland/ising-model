# P17: all-unit intake and the remaining original lower bound

Ising 3.3.1. 2026-10-08 UTC. This continuation first inspected all eight existing research units read-only at `82493f8bc3a68db1e1cbff2ad6d7195f9ac1cb04`, then began authoring only in `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/`. All units have equal evidentiary standing. A later document, a review label, or a unit number is not proof authority.

This is a targeted frontier survey, not a claim to have reread every historical file in a repository of several thousand files. The full own unit and every declared dependency needed by its existing consistency checker were materialized at the inspected snapshot. Peer entries, exact problem statements and current proof maps were inspected; proof bodies essential to the chosen continuation were read in full. The [early-unit survey](../input/peer-audits/p17-early-survey.md.txt), [3.3.2/3.3.3 survey](../input/peer-audits/p17-332-333-survey.md.txt), and [3.3.4/3.3.5 survey](../input/peer-audits/p17-334-335-survey.md.txt) retain the actual reading scopes and limits. Their development-time statements are frozen history, not the final status of the subsequently proved GP theorem.

## 1. The original target has not changed

The authoritative [problem](../input/problem.md) fixes the infinite-volume **free**, zero-field, unit nearest-neighbor critical Ising state on \(\mathbb Z^3\). It asks for one \(c>0\) and one \(\Delta_\sigma\in(1/2,1)\) such that
\[
 \Phi_a(f)=c\,a^{3-\Delta_\sigma}
               \sum_{x\in\mathbb Z^3}\sigma_x f(ax)
\]
converges in law in \(\mathcal S'(\mathbb R^3)\) as all real \(a\downarrow0\), without selecting a subsequence, with every real Schwartz mixed moment converging. Its nonzero limiting real field must be non-Gaussian, satisfy the complete scalar OS requirements including Euclidean symmetry, reflection positivity and clustering, have smooth separated moment functions, obey \(S_2(x,y)=|x-y|^{-2\Delta_\sigma}\), and transform with the prescribed scalar weights under every allowed Möbius map, including special conformal transformations on their stated domains.

The five obligations remain distinct:

| Obligation | What is available | What remains open |
|---|---|---|
| O1: fixed pure power | Necessary restrictions and several genuine regular-scale selections | Existence of the exponent, removal of slowly varying factors, and one fixed amplitude |
| O2: full field and all moments | Nonzero variance-normalized tangents, tightness and along-subsequence Schwartz moment convergence | A unique full limit at the required fixed power |
| O3: non-Gaussianity | Exact fourth-defect identities, finite lower certificates, vanishing quantitative floors and strong complete-observation upper bounds | An independent positive original normalized fourth amplitude, or another actual non-Gaussian witness |
| O4: full final OS conjunction | Euclidean symmetry and all-plane reflection positivity for the appropriately normalized tangents, with the established regularity and clustering package | The conjunction for the specified fixed-power full limiting field |
| O5: conformal hierarchy | Separated representatives and conditional reductions | Special conformal covariance and the full normalized Möbius hierarchy |

The sharper necessary interval \(1/2<\Delta_\sigma<3/4\) is already established in the accumulated work **if the target exists**. It is not an existence theorem. An older status page retaining a weak endpoint bound does not supersede the later endpoint exclusion.

## 2. The eight units, assessed by hypotheses and proofs

| Existing directory under `research/` | Results relevant to the original target | Remaining boundary |
|---|---|---|
| `critical-3d-ising-conformal-limit` | Nonzero susceptibility-normalized tangents; moment, reflection and Euclidean structure; exact HP signed-field/source-hit and vacuum-clearing identities | Its older status is incomplete chronologically. No fixed-power unique non-Gaussian conformal field is constructed. HP has a one-sided prediction comparison, not a general inverse theorem. |
| `critical-3d-ising-conformal-limit-2` | Original native/augmented intersection comparisons; actual deleted-domain boundary capacity; plane covariance flow and contact tails; annealed component exchange | Native mean and boundary lower bounds remain below a scale-independent fourth amplitude. Plane or mixed source laws cannot be substituted for opposite-bulk laws. |
| `critical-3d-ising-conformal-limit-defect` | Independent sharp fourth signed-clock domination; original four-source localization and thermal contact; ordinary spatial-fold allocation interface | General CJN coupling monotonicity is not repaired. The thermal response lower witness is still too small. No ordinary-fold collective positive amplitude is proved. |
| `critical-3d-ising-conformal-limit-gpt-6-astra-pro` (**3.3.1**) | P16 already has common H/SQ geometry, all-strength complete fifth Binder control, and exact native mean/bubble and adaptive-cover interfaces; the ordinary-fold and dense-count routes are retained | Those completed upper/conditional results provide no positive native or common-allocation response. P17 returns to a genuinely original-law lower criterion. |
| `critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2` | Infinitesimal three-pin energy with its actual signed regression; exact two-terminal elimination and qualified cactus variance tools | Positive three-pin energy is equivalent to a still-missing Binder floor in the same experiment. Cell/cactus hypotheses do not hold for arbitrary cubic residual graphs. |
| `critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3` | Complete matched-reference posterior control; all-real collision-conditioned mass quantiles; optional-seed fluctuation bounds | The quantile is conditioned on collision, retaining its amplitude factor. Complete upper bounds do not establish positive gain or conformal covariance. |
| `critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4` | Exact synchronous two-parity NS law; first-hit FH costs and all upper moments; complete erasure control at every small positive strength; common regular-scale block correlations | Positive residual-port energy is missing. Tree/cell inverse comparisons and undeleted block geometry cannot be transferred to arbitrary random residual graphs. |
| `critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5` | Native recovery/reserve identities and shallow-contact budgets; exact relative-prediction deletion obstruction | Deep contacts and complete local even messages remain uncontrolled. Deleting observations can lose a leading linear term and does not preserve relative nonlinear gain. |

No row is treated as a supervisor or an independently certified repository. The accompanying source records bind exact inspected proof bytes and distinguish fresh derivation checks from retained primary inputs.

## 3. A stale full-posterior gap is narrowed precisely

The generic notices in older 3.3.1 handoffs saying that a complete posterior tail is still missing are historical. Two newer peer results close that gap for particular original experiments. They do not prove every possible source, scale selector or raw-spin approximation theorem.

Retain the original Gaussian source
\[
 w_R(x)=e^{-|x|^2/(2R^2)},\quad X_R=\sum_xw_R(x)\sigma_x,
 \quad\lambda_R=\langle X_R\sigma_0\rangle,
 \quad V_R=\langle X_R^2\rangle,
 \quad\delta_R=-\kappa_4(X_R)/(2V_R^2).
\]
The source width belongs to the already specified SQ list. The Gaussian channel has precision \(s_x=\alpha w_R(x)/\lambda_R\); the rational erasure mask has \(\pi_x=s_x/(1+s_x)\).

### MP: complete matched posterior at fixed positive strength

The complete MP1–26, MG1–26, FO1–31, EG1–16 and SQ1–19 proofs were read by the 3.3.2/3.3.3 survey worker, with the complete MP review. For each fixed integer \(m\ge2\), MP proves
\[
 \frac{P_G-q}{\alpha^3V_R}
   \le C_m\delta_R^{1/(m+1)}
          +C\alpha^{-2}(2/3)^{2m}.
 \tag{F1}
\]
The erasure version adds \(C\sqrt{1+\log R}/(\alpha R)\). Here \(q\) is the deterministic-coefficient matched Gaussian linear score; it is not the mask-adaptive complete erasure linear optimum.

The proof controls relative Fisher information by a same-SQ triangle, obtains positive and inverse likelihood moments, retains the gradient correction in the stronger-to-weaker Gaussian numerator, and uses hypercontractivity before changing the weighting measure. Its low-degree coefficients use finite source-fold Binder interpolation. These points explain why F1 is a complete posterior theorem, rather than a bound on a few Hermite coefficients.

For each fixed small \(\alpha>0\), first send \(R\to\infty\) on a same-SQ subsequence with \(\delta_R\to0\), then send \(m\to\infty\). The normalized excess vanishes. MP alone does not justify an arbitrary shrinking \(\alpha_R\), because F1 has \(\alpha^{-2}\) and lacks a sufficient degree-growth budget.

### EC/EL: complete erasure, including arbitrary small positive schedules

The 3.3.4/3.3.5 survey worker read all EC1–32 and EL1–22 and reconstructed their finite combinations and strength quantifiers. EC treats the very small strength range directly in the original erasure likelihood, subtracting the entire actual mask-linear projection before summing the remaining moment tail. It then joins the previously controlled strength range. EL reconstructs the existing cubic lower mechanism with its signed full linear correction and pays the repeated-leg error on the same SQ sequence.

With \(Q_{1,E}\) the full mask-adaptive linear energy and
\(A_E=(P_E-Q_{1,E})/(\alpha^3V_R)\), their combination gives, for every fixed \(m\ge2\),
\[
 c\delta_R^2\le A_E(R,\alpha)
   \le C_m\delta_R^{1/(m+1)}+C(2/3)^m,
 \qquad0<\alpha\le\alpha_1,
 \tag{F2}
\]
on one sufficiently large same-SQ tail independent of \(\alpha\). The tail may depend on \(m\). Thus, along that same sequence, Binder vanishing is equivalent to uniform vanishing over all those strengths, and to vanishing along any predeclared positive small-strength schedule. A rapidly decreasing or oscillating schedule is allowed by F2. This stronger quantifier comes from EC, not from silently strengthening F1.

The conclusion still has no independent positive gain. F2 is not a general raw-spin Jackson inequality, an H/compact extension, an all-real-scale result, or a statement about ordinary-fold allocation records. Earlier own conditional full-channel results retain their actual Hilbert–Schmidt and source hypotheses; nothing in this survey erases them.

### Three pins and native observation do not automatically supply the lower side

TP's exact three-pin statistic \(K_3\) satisfies, with \(Q=\sum w_R/\lambda_R\),
\[
 -\alpha Q^4/6\le A_E-K_3\le\alpha Q^4/24,
 \qquad
 c(\delta_R-C/R)_+^2\le K_3\le C(\delta_R^{2/3}+R^{-1}).
 \tag{F3}
\]
The lower signal includes the full signed regression correction. Neither F3 nor a positive collision-conditioned mass proves an independent positive \(K_3\).

OP's exact three-leaf star shows that nonlinear gain relative to the linear span of the **same** observation set is not monotone under deletion. In the actual critical native restriction, the complete erasure linear loss is at least \(c\alpha/(1+\alpha)^2-(2\delta_R-\delta_R^2)\). When \(\delta_R=o(\alpha)\), this is an \(\alpha\) term; it cannot be discarded as an \(o(\alpha^3)\) error. Orthogonalizing against a larger observation span can also destroy native measurability.

## 4. Which current law carries the mass?

The current results must retain their probability spaces:

| Object | Actual law and normalization | What is missing for an original positive amplitude |
|---|---|---|
| Native odd component | One original sourced current with its ordered \(G\)-weighted endpoint pair | Susceptibility-scale lower energy or sufficiently strong real deleted-boundary capacity |
| Augmented marked component | One sourced plus one independent vacuum current | A valid transfer to the needed native or two-pair record; adding the vacuum changes the law |
| Collision component | The two-pair law conditioned on four physical marks joining | Its original mass is \(\delta_R\): \(Q(E_4\cap B)=\delta_R\widehat Q(B)\) |
| NS exposed cores and ports | Original two-pair law, synchronous queries of both parities, common actual edge-deleted remainder | Positive average covariance/prediction between its actual two port sets |
| Ordinary-fold connectors | Actual common allocation past and deterministic source-compatible reveal order | Positive normalized collective connector response; Binder lower bounds do not reverse the available inequality |

LQ's collision-conditioned Laplace/quantile estimate genuinely removes an older second-moment premise, but does not remove the displayed \(\delta_R\). SV pays fluctuations added by optional seeds; the initial record's mean-square or residual covariance budget remains separate. NR pays shallow direct reserve contacts at a cost \(O(D+1)\), with deep contacts and all local even messages still in its remainder.

For the native route, the completely inspected boundary theorem has the original-law form
\[
 \delta\ge E\ell(S)+\frac{\tanh^2\beta}{2V}
 E\sup_{c\ge0}
 \frac{(c\cdot F_{H\setminus S})^2}
      {c^{\mathsf T}G_{H\setminus S}c},
 \tag{F4}
\]
with \(c\) supported on the actual exterior boundary. Its stronger nonlinear crossing-count version is retained. Replacing the numerator covariance by the full graph is not a lower-bound operation. The published power-calibrated native bounds and 3.3.1's path-capacity bound still tend to zero; their combination was already recorded before P17 and is not counted as a new result here.

## 5. P17's new lower interface and research decision

The [GP proof](stopped-source-hit-comparison.md) begins with the credited finite HP and FH identities and supplies new lower information. For disjoint sets \(A,B\) in any actual finite free zero-field ferromagnetic graph, let \(h=P^{00}(A\leftrightarrow B)\), and let \(L\) be FH's expected first-hit prediction cost. For nonnegative coefficient vectors on the two sets and \(r=\operatorname{Corr}(M_a,M_b)^2\),
\[
 L\ge r(1-h)^2,\qquad
 h\ge\frac{2r}{1+2r+\sqrt{1+4r}}.
 \tag{F5}
\]
A group comparison also gives, for nonnegative \(b\),
\[
 e_b(A)\le\mathcal H_b(A)\le V_b(L+h)\le2V_bh.
 \tag{F6}
\]
The proof deletes the successful component before telescoping, and bounds the remaining full-clearance loss only in conditional expectation. It uses neither a general reverse root-prediction theorem nor a current-support association hypothesis. For real linear coefficients on \(A\), F6 implies
\[
 h\ge\frac{F_{b,A}^{\mathsf T}G(A,A)^{-1}F_{b,A}}{2V_b}.
 \tag{F7}
\]

Taking a bounded optimum over nonnegative target coefficients and the two orientations defines \(\eta_{\rm lin}\in[0,1]\). NS's exact original law then yields, at every fixed real Gaussian source scale after the specified outer-volume and source-cutoff limits,
\[
 \delta_R\ge\frac12E_{Q_{w_R}}
       \eta_{\rm lin}(H_R;T_-,T_+).
 \tag{F8}
\]
No collision conditioning or extra random seed-volume denominator is present. The missing positive average is explicit.

The same finite result and the already proved common-scale block covariance theorem yield a genuine prescribed-lattice consequence: the full-lattice double vacuum connects two fixed separated positive-profile supports with probability bounded below on one unbounded common regular dyadic scale set. Paths may leave every fixed macro box. This is not F8's randomly edge-deleted graph or its random port geometry.

The companion [RC proof](ns-residual-covariance-budget.md) pays an actual NS bulk loss, using the credited complete B2/B4 component exchange. If \(K\) is one augmented marked component, \(s_2=E_{Q^{\rm aug}}(1-V_w(G\setminus K)/V)^2\), and \(K^{\rm phys}\) is the union of all components bearing the original two pairs of physical marks, then
\[
 E_{\rm phys}\left[1-\frac{V_w(G\setminus K^{\rm phys})}{V}\right]
       =2\delta-s_2,
 \qquad
 E_{\rm NS}\left[1-\frac{V_w(H)}{V}\right]
       \le2\delta-s_2\le2\delta-\delta^2.
 \tag{F9}
\]
The first formula retains the original physical two-pair law. The second uses the fact that every actually queried NS edge touches the exposed marked core. For fixed probes \(|f|\le c_fw,|g|\le c_gw\), the same bound gives
\[
 E_{\rm NS}|C_G(f,g)-C_H(f,g)|
       \le c_fc_gV(2\delta-s_2).
 \tag{F10}
\]
The Gaussian normalizer and the deterministic positive block covariance are aligned on the same regular source-width set in RC15a–b. Thus, if the original defect vanishes there, those fixed bulk directions retain positive correlation with high probability in the actual NS remainder. This does not substitute the fixed bulk supports for the random ports.

RC17 records the additional estimate that would make that substitution valid: for the same fixed nonnegative bulk probes, with positive-cone projection errors \(d_A^+(f),d_B^+(g)\) on the actual ports,
\[
 r_+(H;A,B)\ge
 \bigl(\operatorname{Corr}_H(M_f,M_g)
       -\sqrt{d_A^+(f)}-\sqrt{d_B^+(g)}\bigr)_+^2.
 \tag{F11}
\]
Those capture errors are not controlled by F9–F10. An exact family of actual NS experiments with uniform source \(w=1\) on \(N\) disjoint identical ferromagnetic dimers has vanishing bulk loss, uniformly positive bulk correlation and full conditional prediction energy, and bulk vacuum connection probability tending to one, while
\(E\eta_{\rm lin}=E\eta_{\rm pred}=Er_+=\delta=O(N^{-1})\).
This refutes a graph-uniform inference from those bulk properties alone to a positive port mean; it is not a counterexample on connected critical \(\mathbb Z^3\). The RC proof includes fixed-source exhaustion and a uniform summable-source functional tail, and attributes the activity exchange without claiming historical priority for the reconstructed physical-union identity.

The active route is therefore the original residual-port lower mean in F8. The ordinary-fold \(\Gamma\) theorem is preserved as an available route but is no longer a second simultaneous active task; both its common-past loss and retained-connector lower bound remain open. The genuinely different challenger remains the dense contact-count entropy estimate against the unchanged original plane count law. It still needs its entropy rate and an additional physical/nonlinear or reflected gap.

The exact finite checker is a proof calibration, not a proof of F8's positive mean. It sums complete integer-current support weights and independent spin partitions on twelve specified fixtures. Broader finite searches found no violation of a stronger coefficient-one conjecture; that conjecture is explicitly left open, and its entrywise version has a three-vertex counterexample. Continuing optional topology enumeration is not the selected route.

## 6. Publication and source discipline

The mathematical source checkpoint remains the fixed inspected commit. Concurrent peer-only updates are preserved by building any publication on the current main parent and using a non-forced ref update with an expected-head check. A changed historical dependency is retained as exact own archival bytes rather than silently repinned to an unread replacement. Complete current author/review hashes, validation results and actual publication readbacks are recorded in the [P17 handoff](../output/stopped-source-hit-continuation-2026-10-08.md).

The original question remains open. This batch supplies proof-level progress and a sharper next estimate, not a completion label for O1–O5.
