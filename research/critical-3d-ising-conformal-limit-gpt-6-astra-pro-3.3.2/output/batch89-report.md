# Batch 89 — actual boundary events and the remaining spatial estimates

Unit **Ising 3.3.2**. The original critical 3D Ising non-Gaussian conformal scaling-limit problem is **OPEN**. This batch preserves an independently formed boundary-parity representation, adds its exact distinct-edge current-cut formulas and gives two precise nonimplication results. The subsequently discovered published BPC representation overlaps its parity core and is counted once. They narrow the estimates that must still be proved in the fixed physical model.

The formation checkpoint is the verified batch87 handoff **1b13e762a9e22e6ad3301324844fcd07a5fa73c1**. The [resumption](../input/batch89-resumption.md), [source index](../input/batch89-source-index.json) and [late read-only intake](../input/batch89-frontier-intake.md) distinguish source identities, actual reading scopes, author history and independent review. Every other unit remains read-only and equal-status.

**Publication numbering and actual-state reconciliation.** STA, ABP and MGB were formed under local draft batch88 at the verified batch87 handoff 1b13e762a9e22e6ad3301324844fcd07a5fa73c1. Before any tree, commit or ref attempt, the full guard found different remote88 results BPC/ACT/RFM, published in e986cfaaea2af71e4f13440396b9ea06f1bef436 and handed off in f78c4535020741b8d9647b2ab10411fc533cd250. Publication89 therefore begins from actual main f3c718c0ae26d8282fe3049ae5a03b7ff0a7ce92, tree e8b4b8d88b81b727c635f408c44276a97141d626, with 1,061 own leaves. The accepted main/review bytes and their older formation labels remain unchanged. All remote88 files are preserved.

See the [complete late own88 comparison](../input/batch89-late-own88-intake.md) for BPC/ABP deduplication, ACT's newly paid completion transfer and RFM's actual critical radial comparison. The [unpublished local88 index](../input/batch89-unpublished-local88-source-index.json) retains complete earlier object/review histories. Publication89 preserves all existing remote88 work.

## 1. Main outcomes and exact scope

| Object | Proved conclusion | Remaining original-model estimate |
| --- | --- | --- |
| [STA](../work/weak-source-current-information-obstruction.md), [review](../work/review-weak-source-current-information-obstruction.md) | A genuine finite-deletion critical cubic family has arbitrarily weak post-answer source correlations and arbitrarily small full-source variance loss, while the conditional parity discrepancy stays positive; the inherited source-square power is pointwise sharp. | Correct original marked-history occupation, entire likelihood-band survival, and the paid macroscopic/low-correlation sector. |
| [ABP](../work/actual-boundary-parity-completion.md), [review](../work/review-actual-boundary-parity-completion.md) | The actual FK completion remainder is minus the log of an explicit vacuum-current boundary-parity probability. Its off-diagonal edge responses are exact double-vacuum two-edge-cut probabilities. | A uniform odd-boundary obstruction estimate on a positive sector of the original root-mass law. |
| [MGB](../work/scalar-magnetic-envelope-with-uniform-response.md), [review](../work/review-scalar-magnetic-envelope-with-uniform-response.md) | Finite pair-ferromagnets can satisfy one all-field magnetic envelope, exact flat site responses, the LC-type lower modulus and diverging row bubble, while the standardized total source tends to Gaussian. | Additional information from the same fixed spatial Gibbs field sufficient to bound the actual magnetic amplitude. |

These statements are compared by their hypotheses and proofs. Neither a conditional theorem nor an auxiliary-model counterexample settles the original lattice-field proposition.

## 2. STA: why small local source values do not force small conditional information

Let \(t=\tanh\beta_c\). At a feasible nonbridge query, the four ordinary source kernels on the deleted core are \(a,b,a',b'\). With
\[
 p=\frac{tb}{a+tb},\quad
 q=\frac{tb'}{a'+tb'},\quad
 r=\frac{a'+tb'}{a+tb},
\]
the exact Bernoulli triangular discrimination is
\[
 {\mathfrak T}=
 \frac{2t(ab'-ba')^2}
 {(ab'+a'b+2tbb')\,[2aa'+t(ab'+a'b)]}.
\]
The existing CED comparison pays \(r\Psi^2{\mathfrak T}\) by ordinary target deletion loss. The square cannot be discarded just because both absolute source correlations are small.

Take the boundary cycle of an even-by-two rectangle in the cubic lattice, with four distinct physical marks and \(n\) odd. One valid query has
\[
 (a,b,a',b')=(t^{n+1},t^n,t^n,t^{n+1}),\quad
 \Psi=t^n,\quad r=\frac{1+t^2}{2t},
\]
\[
 {\mathfrak T}
 =\frac{2(1-t^2)^2}{(1+3t^2)(3+t^2)}>0,\qquad
 \Delta=\frac{t^{2n+1}(1-t^2)}{1+t^{2n+2}}.
\]
Every possible next nominal edge is checked, including the alternative answer orientation. Every permitted frozen core has the same relevant kernels. The source-minor inequality is an equality in this family, and
\[
 r{\mathfrak T}\Psi^\alpha/\Delta\longrightarrow\infty
 \qquad(\alpha<2).
\]

The cycle is isolated by finitely many deletions of actual lattice edges. At any fixed real \(R\), place it beyond a box already retaining more than \(1-\eta\) of the original full Gaussian variance. The source and variance denominator stay unchanged. Sending its length to infinity and \(\eta\) to zero preserves the displayed positive information while making \(\Psi\) and the whole-source variance loss small.

The initial and displayed next-answer tests pass for
\(0<\rho<t\), \(0<\epsilon<t^3\), \(\Lambda>t^{-3}\).
However, an arbitrary residual graph is not an actual un-stopped NS history. The entire earlier density band and its probability remain unproved. Moreover the available original initial four-mark mass is bounded by
\[
 V_R^{-2}\Big(\sum_{z\notin\Lambda_K}w_R(z)\Big)^4\longrightarrow0
 \quad(K\to\infty,\ R\text{ fixed}).
\]
This is why the construction does not contradict HLE/ARV's positive weighted occupation. Its fixed-distance generating and target pairs also do not realize every macroscopic or low-initial-correlation sector.

## 3. ABP: keeping the actual boundary cost and its cancellation

Let \(A=B_T\), \(K\subset A\), \(S=A\setminus K\), and \(D=H\setminus A\). Draw independent sourceless currents on \(H\) and \(S\), and let \(M\) be their sum. Define \(\mathcal E_{A,K}\) by two requirements: no current copy directly joins K to D, and each component of \(M[S]\), including isolated vertices, has even total multiplicity toward D.

For each fixed labeled multigraph, the possible colorings of its copies form an affine binary-incidence fiber. Feasibility is exactly the event above; a feasible affine fiber and its homogeneous fiber have equal size. Thus
\[
 \mathbf P^{H,S}(\mathcal E_{A,K})
 =\frac{Z_AZ_{H\setminus K}}{Z_HZ_S}.
\]
Combining with FBR's actual density gives
\[
 L_T(K)=\beta_cN_T(K)-\log p_T(K),\qquad
 {\cal C}_T(K)=-\log p_T(K).
\]
The direct exponential is retained. For fixed \(T,K\), the event is a finite-coordinate event, so its critical outer-box limit follows from current generating functions, count tightness and total variation. No infinite partition quotient is asserted.

There is also a separate, exact same-domain formula for distinct edges:
\[
 j_ej_f\operatorname{Cov}(\sigma_{\partial e},\sigma_{\partial f})
 =\frac12\mathbf P^{\varnothing,\varnothing}(\mathcal P_{ef}).
\]
Here \(\mathcal P_{ef}\) says that the two physical edges have exactly one copy each in the total vacuum multigraph, and removing those copies separates the specified endpoints. Insertion into one color, Eulerian cut parity and exchange of the two colors prove the coefficient \(1/2\). Shared endpoints are allowed; the diagonal variance is handled separately.

Substitution into NBB's exact weakened-law interpolation preserves the fourth-cumulant cancellation. The off-diagonal coefficients are \(1/(2tu)\) and \(1/(2tu^2)\), in their distinct cases. The apparent axis singularities are paid by \(\mathbf P(\mathcal P_{ef})\le2j_ej_f\), rather than by a divergent probability-one bound.

### A concrete sufficient condition under the original root law

The root law \(\nu_{R,T}\) is the actual free FK root cluster in \(B_T\), biased by \(|K\cap B_R|\) with the original susceptibility denominator. Given K, the current experiment is sampled in its stated domains. Let \(I_{\rm dir}\) indicate a nonzero direct K–D count, and let \(O_{\rm odd}\) count the odd exterior-incidence components of \(M[S]\). Put
\[
 B_{\rm obs}=I_{\rm dir}+(1-I_{\rm dir})O_{\rm odd}/2.
\]
The number \(O_{\rm odd}\) is even on the no-direct-count event, giving
\(1_{\mathcal E^c}\le B_{\rm obs}\).

If a sector \(\Gamma_R\) satisfies, uniformly on the required real scales,
\[
 \nu_{R,T}(\Gamma_R)\ge p_0>0,\quad
 N_T(K)\le n_0\text{ on }\Gamma_R,\quad
 E[B_{\rm obs}\mid\Gamma_R]\le1-\epsilon,
\]
then
\[
 E_{\nu_{R,T}}e^{-L_T(K)}
 \ge p_0e^{-\beta_cn_0}\epsilon,
\]
and a cost at most \(\beta_cn_0+\log(2/\epsilon)\) has probability at least
\(p_0\epsilon/(2-\epsilon)\). With FBR's fixed admissible outer ratio, the corresponding infinite-root mass confinement is at least half the first bound.

These sector conditions are not yet established for the physical model. The exact checks explain why further geometry is necessary: separated tree regions have zero remainder; one cycle has remainder below \(\log2\); an induced cubic cactus with m squares and no direct edge has remainder
\(m\log(1+\tanh^4\beta_c)\).
The latter is an irregular finite comparison shape, not the original full-box mass-biased experiment.

## 4. MGB: the missing magnetic input is spatial

For the original Gaussian source define
\(b_R=W_R^2/C_R\), \(\delta_R=(3C_R^2-EX_R^4)/(2C_R^2)\).
MR/LC supply the precise route
\[
 \frac{W_Rm_c(u_0/\sqrt{C_R})}{u_0\sqrt{C_R}}\le\theta<1
 \quad\Longrightarrow\quad
 \delta_R\ge\frac3{u_0^2}(\theta^{-1}-1),
\]
for one fixed \(u_0\ge2\) and all sufficiently large real R. The needed strict upper bound is not already contained in continuity of \(m_c\), concavity, or LC's positive scale-dependent modulus.

MGB constructs genuine finite ferromagnetic Ising blocks with unit source weights and coupling \(\gamma_k/k\), \(\gamma_k=1+k^{-2/5}\). Its exact Hubbard representation is analyzed with both tails and a lower bound on the actual normalizer. The resulting block law satisfies
\[
 S_k/k^{4/5}\Longrightarrow
 \tfrac12\delta_{\sqrt3}+\tfrac12\delta_{-\sqrt3}
\]
with all fixed moments. Replicate \(n_R\sim R^{1/2}\) such blocks of size \(k_R\sim R^{5/2}\). Then
\[
 \widetilde W_R\sim R^3,\quad
 \widetilde C_R\sim3R^{9/2},\quad
 \widetilde\delta_R\sim R^{-1/2},\quad
 \widetilde b_R\sim R^{3/2}/3.
\]
Every physical site's source response equals \(\widetilde\lambda_R\), so
\(\widetilde C_R=\widetilde\lambda_R\widetilde W_R\) exactly. The row bubble is asymptotic to \(9R^{1/2}\).

One fixed scaled dyadic tanh mixture \(\mathfrak m\) dominates the actual response of every block at every positive field and obeys \(\mathfrak m(h)\asymp h^{1/4}\) near zero. It is continuous, increasing, concave and analytic for positive h, with a positive Stieltjes representation for \(\mathfrak m(h)/h\). The resulting LC-type product tends to infinity as \(R^{1/4}\), and the same induced-domain lower bound is available with inherited couplings.

Despite all of those properties,
\[
 \widetilde X_R/\sqrt{\widetilde C_R}\Longrightarrow N(0,1)
\]
with every fixed moment, and
\[
 \frac{\widetilde W_R\mathfrak m(u/\sqrt{\widetilde C_R})}
 {u\sqrt{\widetilde C_R}}\asymp u^{-3/4}R^{3/16}\to\infty
\]
for each fixed \(u>0\). The actual normalized source response tends to one, so it also has no fixed strict gap.

The finite-volume graph and coupling family changes with R and has no common cubic spatial covariance or full Gaussian profile. This is a rigorous boundary on the listed scalar implication. It supplies no Gaussian counterexample for the original three-dimensional critical state. Known Curie--Weiss, Hubbard, Lee--Yang and Jensen mechanisms retain their credited sources.

### Bounded primary-source check

The [primary magnetic intake](../input/batch89-magnetic-source-intake.md) checks named candidate theorems at their actual hypotheses. It finds no applicable unconditional positive-power upper bound for the fixed critical cubic model in those sources; this bounded search is not a nonexistence theorem. AF86's upper estimate needs an extra bubble bound, Hutchcroft's quantitative theorem has a different graph hypothesis, and the inspected recent planar work states the higher-dimensional magnetic input conditionally.

Its source algebra also keeps the variance amplitude explicit. For \(Q_\alpha(R)=W_RC_R^{-(1+\alpha)/2}\), the original bounds \(W_R\asymp R^3\) and \(C_R\lesssim R^5\) give
\[
 Q_\alpha(R)\gtrsim R^{(1-5\alpha)/2}.
\]
Thus \(\alpha<1/5\) cannot meet the bounded-\(Q_\alpha\) part of the particular MR power-law sufficient condition. At \(\alpha=1/5\), that condition additionally needs \(C_R\gtrsim R^5\). This algebra does not disprove the fixed-amplitude target MGB2, and the intake is not an added premise of the frozen MGB proof.

## 5. What is still required for the original problem

The immediate routes now have sharply different unpaid quantities: an actual weighted source-history estimate; a positive-sector boundary-parity or suitable separation estimate; or a genuinely spatial bound on the original fixed-amplitude magnetic response. New parallel exploratory calculations are not adopted as completed proofs by this report.

A positive Binder floor, if obtained, must still be joined to the fixed pure-power normalization, full-real-mesh uniqueness of the field, the required smooth separated kernels and the complete finite-image Möbius/OS conclusions. The already proved moment-transfer mechanism remains available after the appropriate field-law limit; its conditional success is retained.

The preceding [batch87 report](batch87-report.md) remains in force: complete q-only observation bounds, the calibrated relative spin-sampling threshold and the fixed balanced-source Gaussian-endpoint classification each have their original experimental and limit scopes. None is silently identified with the current-law objects in this batch.

## 6. Review, provenance and completed-event discipline

All three authorship and nonauthor-review roles are disclosed in the complete source index. Root is a coauthor and supplies no independent review vote. Full raw and review-prefix bodies, exact pre-save histories, reversible canonical maps and same-reviewer final bindings are preserved separately. The MGB weaker draft is retained as superseded unreviewed author history, not as another adopted theorem.

Five later reports from four other units were read in full at an explicitly later checkpoint; their 940 LF are not full reviews of every linked proof. No other unit is modified. All new mathematics is analytic; there is no simulation or numerical proof claim. The [artifact report](../checks/batch89-artifact-report.json) checks identities and links, not the truth of mathematics.

The prior focused Forum contribution was already published and verified in batch87; it is not duplicated here. Actual research publication and all changed-body readbacks precede the separate two-file handoff receipt. This report leaves the original problem OPEN.
