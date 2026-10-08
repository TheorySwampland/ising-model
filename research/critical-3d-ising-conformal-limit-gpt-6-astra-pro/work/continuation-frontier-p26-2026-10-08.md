# P26 frontier and route reassessment

Ising 3.3.1, coordinated and integrated by root with p26_native, p26_allocation and p26_review. The writable unit remains `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro`. All other units are equal-status and read-only.

The initial remote snapshot for this batch is `3a3508a4335e81173eb42b3517cce6b2e4fddad2` (commit time 2026-10-08T22:22:29Z), tree `6eac18262bf57f0fddcd11dc8c8d52ff0ca294d4`. Relative to the actual P25 receipt `8d28306791611d3bb327ae53512d990663e1110c`, 638 blobs changed or appeared, all outside this unit. All 1,157 existing own files were compared byte-for-byte by Git blob with that remote baseline; none differed. The own subtree remains `45b2c1bab078761374a16a11c8c3271db1061c53`. No unpublished work from the retired session is presumed or restored.

A separate later read-only refresh at `cc0e236eb3384b932223e6f150f04412ed4da9d5` (commit time 22:45:32Z), tree `b0c1a34c2b3a8b6902bb58635cb55ddb87ab38c2`, found 19 further changed/new blobs, all in Ising 3.3.3, no deletion and no own change. Four new mathematical bodies and their continuation were read in full for that bounded update. This refresh is distinct from the frozen source versions of the five P26 proofs.

The tree inventory covers all thirteen existing units. Proof reading is deliberately bounded: the native branch fully read eleven relevant peer bodies; the allocation branch fully read six; the independent reviewer first fully read six different .2/.4 bodies and subsequently the exact sources required by all five new manuscripts. Root read the full .7/.8/.9 READMEs and .10 ENTRY for navigation only. The unchanged legacy units retain the earlier P25 read scope. Neither this inventory nor a peer status label is a fresh complete proof audit of every unit or every ancestor.

The [whole nonauthor review](review-p26-source-capacity-information.md) binds the five complete new manuscripts. This frontier is a contributed source-intake and route-decision document, not a sixth independent mathematical review. Its final publication lease and readbacks belong to the [batch handoff](../output/ns-prefix-capacity-continuation-2026-10-08.md).

## 1. Original goal and five open obligations

The target is the specified actual infinite-volume free, zero-field, nearest-neighbor critical Ising model on the cubic lattice. It requires a fixed exponent \(1/2<\Delta_\sigma<1\) and fixed positive amplitude \(c\), such that

\[
\Phi_a(f)=c\,a^{3-\Delta_\sigma}
  \sum_{x\in\mathbb Z^3}\sigma_xf(ax)
\]

has a nonzero real distribution-valued limit along **all real meshes** \(a\downarrow0\), without selecting subsequences, together with all Schwartz mixed moments, non-Gaussianity, the full scalar OS/clustering conjunction, smooth separated-point correlations, normalized \(S_2(x,y)=|x-y|^{-2\Delta_\sigma}\), and every required Möbius covariance including special conformal maps.

| Obligation | Current status | Precise missing part |
|---|---|---|
| O1: fixed pure power and amplitude | OPEN | One fixed exponent and normalization valid throughout all sufficiently fine meshes. Variance normalization, selected regular scales, and conditional exponent restrictions do not supply it. |
| O2: full limit and moments | OPEN | A unique full-real-mesh field under that fixed normalization. Existing fixed-source limits, tangent fields, compactness, and conditional moment bridges retain their narrower hypotheses. |
| O3: non-Gaussianity | OPEN | A fixed positive original normalized fourth-defect amplitude, or another valid non-Gaussian witness carried to the prescribed final field. The quantitative capacities below may vanish. |
| O4: full OS and clustering | OPEN | The complete required conjunction on the same final field. Previously established individual or conditional statements remain valid without becoming a proof of the full original assertion. |
| O5: full Möbius hierarchy | OPEN | The actual smooth normalized correlation hierarchy with special-conformal covariance. None of the new capacity, initial tensor, or history-information statements supplies the lattice-to-SCT step. |

A selected-scale positive witness would be valuable for O3 but would still need its exact full-field and all-mesh transfer. None of the present results is marked as solving an original obligation.

## 2. The active original-law obstruction

Keep one active original NS route. At the full original Gaussian scale \(R\), write \(\mu_R\) for the original ordered-pair sourced-plus-vacuum query law, \(V_R\) for its unchanged original source variance, and

\[
H_\beta=\mathbb Z^3\setminus F_\beta,\qquad
D_\beta=\{z:\deg_{H_\beta}(z)>0\}
       \cap[A_\beta\cup V(F_\beta)].
\]

The actual nonnegative-cone capture and query loss are

\[
q_\beta=
\sup_{\substack{h\ge0,\ h\ne0\\\operatorname{supp}h\subset D_\beta}}
\frac{C_{H_\beta}(w_R,h)^2}
     {V_R V_{H_\beta}(h)},\qquad
\ell_\beta=1-\frac{V_{H_\beta}(w_R)}{V_R}.
\]

The original SP identity retains query loss, actual residual prediction and its nonnegative HP slack. In particular

\[
\delta_R\ge E_{\mu_R}\ell_\beta
+p_J E_{\mu_R}q_\beta,\qquad
p_J=\tanh(\beta_c)^2>0.
\]

This is a sufficient positive-capture certificate and not an equivalence between \(q_\beta\) and the original fourth defect. The actual deleted graph, target weights and original denominator are part of the quantity to be estimated.

The complementary source-normalized budget also remains exact:

\[
E_{\mu_R}\frac{\mathcal X_1}{V_R}
=2-2\delta_R+E_{\mu_R}\ell_\beta .
\]

Therefore an original \(\delta_R\to0\) branch would retain response mass approaching two. The unresolved step is a **source-specific later-prefix response or energy estimate** that pays this mass into a nonvanishing original capture/loss quantity, with whatever additional argument is needed to isolate capture. A large first-color response expectation is not itself a positive original event probability.

P23/P24's actual marked-source and clock statements retain their original measures. In particular a response-selected query prefix and an ordinary completed query lifetime are different random variables under different weights. An upper horizon for the selected prefix does not control the completed lifetime under the response tilt. An ordinary small-probability estimate does not control its selected response mass unless the required density cost is paid.

## 3. What P25 has removed and what it has left

P25's IM theorem bounds every fixed finite moment of the **initial** Gaussian source response on the same declared H/SQ envelope family. It removes rare initial endpoint events as a place to hide a fixed amount of response there. It does not provide moments of a later residual response, an optional-time \(L^p\) theorem, or an upper bound for a response-selected completion's likelihood.

P25's all-real finite-terminal localization gives

\[
E_{\mu_R}\rho_R(S_{\rm fin})
\le C\min\{1,\sqrt{\lambda_R}/R\}.
\]

It controls the finite terminal pieces in their actual ordinary law without invoking an unproved first moment of the completed lifetime. If the extra condition \(\lambda_R/R^2\to0\) holds on the sequence being studied, the finite contribution vanishes and the remaining positive-capture question is on the unique infinite terminal component. The condition itself has not been proved here. Without it, the displayed error must remain.

The P25 terminal-information and changed-source containment obstructions remain valid in their precise scopes. They reject a graph-uniform information lift from a different coloring experiment and a false complete-component containment inference. They do not disprove an original critical geometric estimate with the correct probability weights.

## 4. P26 native advance: all-real original S, with the loss visible

Let \(S\subset T\subset C\) be the original first-current odd component, its first-current positive component, and the full sourced-plus-vacuum component. Set

\[
\mathfrak b_R=\sum_z e^{-|z|^2/(2R^2)}G(z)^2 .
\]

AN5 proves, for all sufficiently large real \(R\), a fixed-probability event on which

\[
T\subset Q_{MR},\qquad
|S|\ge c\lambda_R/\mathfrak b_R,\qquad
\operatorname{Cap}_R^F(S)
\ge c\lambda_R^2/(R^3\mathfrak b_R^3).
\]

The complete original Gaussian source and ordered physical marks are retained. The lower capacity is measured by the original \(G,F_R,V_R\).

The exact new combination uses the positive-definite identity
\(\sup_x(w_R*G^2)(x)=\mathfrak b_R\)
with the old ND/SMC conditional-decoration bound and the original augmented first/second moments. CT's actual whole-component containment and SMC's allowed actual-capacity trial then give the native quantile.

Attribution is part of the conclusion: SMC already proved the corresponding original-\(S\) event on its pre-existing SQ list; SPC already gave an all-real mean positive-\(T\) bound in Gaussian-bubble form. AN5 makes the positive-probability statement for \(S\) itself all-real. Its SQ specialization reproduces the already published SMC/IB numerical rate \(R^{-2/5}[\log(2+R)]^{-7/5}\); that rate is not claimed anew.

The bound can vanish because the triple bubble loss is still present. It is an actual lower estimate on every prescribed real sequence, but not a fixed positive native capacity or Binder amplitude.

### Why it cannot be inserted pointwise into actual stopped capture

AN17 supplies an explicit original critical cylinder with a macroscopic odd Hamiltonian circuit and one nearest-neighbor odd source edge. On this same original current sample,

\[
\operatorname{Cap}_R^F(S)\ge c>0,\qquad
\tau_\beta\le6,\qquad
q_\beta+\ell_\beta\le C\lambda_R/R^3\le C'/R.
\]

All source normalizations and graph couplings are unchanged. The original NS rule can stop immediately after pairing the two charges, without exploring the large remaining odd circuit. This rejects the pointwise complete-record bridge

\[
\operatorname{Cap}_R^F(S)
\le K(q_\beta+\ell_\beta)
\]

for any fixed model/order-dependent \(K\).

Its limitation is equally explicit. The original cylinder probability is \(V_R^{-1}e^{-\Theta(R^3)}\), up to fixed constants. Its initial marks are nearest neighbors, and the existing SE/KS conditional initial budget already makes their selected first-color response mass at most \(CR^{-3}\). Thus it is not a failure theorem for macroscopically separated source marks or for any averaged transport. It must not be presented as the mechanism of the remaining late response.

The useful surviving candidate is an averaged original-law support/covariance comparison, or a quantitative joint-event version, that pays both the random native trial's transfer to \(D_\beta\) and its use of the actual \(H_\beta\) covariance. No such estimate is proved by AN5. Even a comparison involving \(E(q+\ell)\) would yield only the possibly vanishing AN5 lower bound until an independent positive-amplitude input is obtained.

## 5. Endpoint reweighting and the necessary conditional-prefix cost

The newly read PR/PRW results strengthen P25's initial density control in a precise way. On the same declared H/SQ family, the original ordered pair prior and the product of its original marginals have reverse weak-\(L^2\) density and a square-root reverse bounded-mean comparison. The forward all-finite-\(p\) bounds remain P25's input. Fixed products of pairs retain the stated logarithmic loss.

These comparisons apply to any **identical conditional current/query kernel**, including complete histories. They do not compare differently paired current kernels, supply a late response density bound, or make an original source-selected history equivalent to an ordinary one.

The independently reviewed [IP manuscript](ns-conditional-prefix-information.md) now proves the following statement. Use the ordinary completed NS law with its original generating pair, append an independent target pair from the same original physical prior, and call the resulting reference P. The normalized original first-color response Q has the exact density

\[
 \frac{dQ}{dP}=\frac{\mathbf1_E r_s^{xy}}{mG_{xy}},\qquad
 m=2-2\delta_R+E\ell,\qquad P(E)\le\delta_R,\quad Q(E)=1,
\]

where E is first separation by an actual queried-edge deletion. The likelihood is already measurable on the original prefix immediately before that query, with all four marks retained. It uses neither the separating answer nor a post-kill changed-source graph.

SL's selected four-mark density bound and P25's forward moments give, for every fixed 1<p<2, a uniform Lp bound relative to the original product physical-pair prior. The initial mark entropy is therefore bounded. Subtracting it from the exact full-prefix entropy yields

\[
 E_{Q_U}D(Q^{\mathrm{prefix}\mid U}\Vert
              P^{\mathrm{prefix}\mid U})
 \ge\log(1/\delta_R)-C_{H,p}.
\]

With initial marks equalized, the total-variation distance of these two prefix laws is at least 1-C delta_R^(1-1/p). The conclusion persists after conditioning on any initial mark sector of response mass at least a fixed positive number. In the fixed macroscopic separated sector supplied by SL, the bounded pointwise initial factors improve that lower bound to 1-C delta_R.

The exact H envelope and its same-scale restriction remain in force. This is a necessary history-information cost in the actual critical model under a hypothetical small-deficit branch. It is not a construction of such a branch or its exclusion. In particular the entropy lower bound needs a separately proved actual-model upper estimate before it can yield a positive deficit floor. No lower information bound is asserted after hiding the four marks or replacing the pre-query prefix by a terminal graph.

## 6. QL pays an initial allocation input; SG/RG constrain its use

The companion QL composition pays the isolated initial fourth monotonicity input of the new peer 3.3.6 thermal-source decomposition by the independent finite fourth-clock theorem. It uses the explicitly reconstructed non-strict sixth Ursell sign, with repeated formal positions retained; it does not adopt the disputed general CJN argument.

For the actual two-replica allocation \(q_i=\sigma_i\tau_i\), unchanged source \(m=E[X^2/C\mid q]\), nonnegative finite strengths \(u\), and baseline overlap covariance \(0\preceq M=D_u(G\circ G)D_u\preceq I\), put
\(A=\sum_i u_i^2(F_i^2/C)^2\).
The complete initial source tensor and derivative bounds are

\[
\|L\|_{\rm HS}^2\le2304A,\qquad
V_m''''(0)\le2496A.
\]

They pass to fixed summable critical sources and finite observation sets at each fixed scale. Tensor decomposition, chain budget and derivative identities retain peer 3.3.6 attribution; the independent clock premise retains defect-unit attribution. The inequalities control the initial derivative, not a uniform positive-time remainder or an actual positive spatial signal.

SG and its connected RG addendum identify a concrete obstruction to one positive-time proof attempt. The valid signed-clock estimate replaces each random observation rung by its absolute value before taking the positive comparison. On RG's connected finite path family with nonconstant couplings,

\[
nA_n\to1,\qquad n\delta_n\to1,\qquad
\sup_{t\ge0}V_m(t)/A_n\to0,
\]

but its explicit majorant satisfies

\[
\frac{E\sum_iB_i(r(t))^2}{A_n}\to4,\qquad
\frac{\int_0^tE\sum_iB_i(r(s))^2ds}{A_n}\to4t
\quad(t>0).
\]

Thus the desired \(KtA\) clock bound cannot be obtained from that particular absolute-rung majorant by adding connectedness, \(\delta\to0\), or \(A\to0\). The actual even posterior in the example is smaller, not larger; it does not refute its sought quadratic-time estimate. The family has scale-dependent strong and weak path couplings and is not the homogeneous critical cubic model.

This result is a filter on the attempted estimate. It does not turn allocation into a second active route or into the retained challenger. Further initial derivatives or variants of the same absolute-rung bound are not currently a substitute for the original NS late-prefix estimate.

## 7. Reassessment after two auxiliary batches

P25 and P26 have improved control of the original initial law, quantified actual native capacity, localized a terminal part, and isolated failures of proposed bridges. They have not paid a fixed amount of the original response into actual retained energy. The named obstruction remains:

> Under the original full Gaussian source and the actual source-selected later-prefix law, obtain a quantitative physical estimate that transfers the surviving response to the true stopped active pool and its own residual covariance, or independently obtain a fixed positive original fourth amplitude.

This is the point at which the active allocation of effort should change. The next substantial batch should target a specific later conditional-history or actual-residual trial estimate, with its original probability weights and normalizer explicit. A new lemma on initial marks, an unrestricted current-color entropy ceiling, another fixed-shape record example, or an initial tensor bound does not by itself address that estimate.

The evidence currently supports retaining the original NS route rather than declaring it failed: neither AN's exponentially rare nearest-neighbor circuit, P25's examples, nor SG/RG is an averaged counterexample in the actual critical model with macroscopically separated physical sources. Conversely the route cannot claim near-completion: AN5 may vanish, complete-record costs are unbounded without the missing model estimate, and no positive captured mean has appeared.

A useful next result must specify at least its actual selected prefix, retained support, original source mixture, and energy or conditional-likelihood payment. It must not substitute a terminal graph, legal replay, complete component, auxiliary independent prior, or coloring output without proving the particular change of law that is being used.

## 8. The unchanged independent challenger

Keep the original-plane high-branch-density count-entropy challenger, with its original growing horizon. For each **fixed** enlarged patch \(L\), on the same specified \(\delta_R\to0\) branch, the unproved target is

\[
H_{\rm dense}(R,L)
=\sum_{k\ge1}\mu_{\rm dense,R,L}(k)
  \log_+\!\frac{\mu_{\rm dense,R,L}(k)}
                 {q_{R,L}(k)}
=o(\log(1/\delta_R)).
\]

Here \(q_{R,L}\) remains the **original unconditioned plane count law**. The numerator is the original positive-contact bulk submeasure restricted to the high branch-density supports in C/LB, without renormalizing that submeasure or conditioning the reference to a surviving set. Low branch-density contributions were already reduced and controlled by the existing C/LB argument; the actual dense entropy rate remains unproved.

The limiting order remains outer volume, then \(R\), then \(L\). No \(L=L(R)\) choice, changed reference law, accepted-history entropy, allocation entropy, or source-conditioned plane law replaces this target.

Even the entropy premise would supply its proved clearing/reflected linear-recovery consequence, not automatically the independently needed physical/nonlinear or reflected positive gap. That additional implication must remain visible. QL/SG/RG do not change the challenger or solve its entropy rate.

The ordinary-fold Gamma interface, global augmentation comparison, and other inherited approaches remain available background with their existing assumptions; they are not promoted to additional active routes by this report.

## 9. Equal-status current-unit map and bounded intake

The rows distinguish a source's current advertised frontier from a newly reconstructed premise. All thirteen directories were inventoried; the exact reader and byte scopes are in the [source ledger](../input/sources/frontier-p26-readonly-intake.json) and its contributor records. No new proof below depends on a navigation-only row.

| Existing unit | Read scope in this batch | Relevant state and remaining original gap |
|---|---|---|
| Legacy `critical-3d-ising-conformal-limit` | Tree change comparison; unchanged, previous P25 scope retained | Original specification and conditional field/regularity foundations remain evidence with their original hypotheses. No fixed pure-power full conformal limit is supplied. |
| Legacy `critical-3d-ising-conformal-limit-2` | Tree change comparison; unchanged, previous P25 scope retained | Existing conditional geometry/scale interfaces retain their scope; no new all-real normalization or full-field theorem is inferred. |
| `critical-3d-ising-conformal-limit-defect` | Complete immutable signed-energy/clock proof reconstructed by allocation author and nonauthor reviewer, root targeted reconstruction; other bodies retain P25 scope | Independent fourth raw comparison is valid and supplies QL's M4. General CJN higher-order assertion still has a proof gap; the refuted auxiliary inequality is not reused. |
| Ising 3.3.1 | Entire remote own baseline verified, original problem and live plan read; five complete new manuscripts and independent review | AN all-real native quantile; original NS pointwise bridge obstruction; IP conditional prefix information; QL initial tensor; SG/RG method obstruction. Positive original capture/amplitude and O1–O5 remain open. |
| Ising 3.3.2 | Complete PFI, TDC and SMR proofs by the nonauthor intake branch; newer HPC/HPS navigation retained without fresh adoption | Actual SQ plane-form faithfulness, unconditional Dirichlet/occupation compatibility and spectral-mass rigidity improve the Gaussian-tangent interface. Complete nonlinear hard-plane continuity and exclusion of the compatible one-mass scenarios remain missing. |
| Ising 3.3.3 | Eleven complete native/source bodies across .3/.5, plus complete PR for IP; later four new .3 proofs and continuation at cc0e236 | Original native mass/capacity and two-sided initial source comparisons are stronger than older navigation suggested. The late quotient/total-natural-dose results concern their explicitly defined physical outputs. They do not pay the late NS response or original count entropy. |
| Ising 3.3.4 | Complete SL, AR, LO proofs; SL rechecked directly by root and the independent reviewer | SL localizes original selected response in separated macroscopic marks but leaves later amplification. AR retains a nonnegative normalizer remainder; LO supplies a linear optimizer interface without the needed nonlinear positive gap. |
| Ising 3.3.5 | Complete SPC all-real positive-component capacity proof by native author and reviewer | All-real mean T capacity in Gaussian-bubble form is already established; AN credits it. The threshold can vanish and no original positive amplitude follows. |
| Ising 3.3.6 | Complete TD, MA, RN, CH and SI proof bodies by allocation author and reviewer, with root reconstruction of the used algebra | Initial tensor decomposition and Gaussian derivative identities can use the independent fourth clock. The non-strict sixth sign is separately reconstructed. A uniform positive-time posterior remainder remains open. |
| Ising 3.3.7 | Complete current README only; linked proofs not newly adopted | Navigation reports actual heat-bath response-scale and late-covariance reductions, plus a finite Curie–Weiss/FK cluster-versus-Gaussian compensation example. Required negative late covariance or actual source-tilt amplitude remains missing. |
| Ising 3.3.8 | Complete current README only; linked proofs not newly adopted | Navigation reports arbitrarily long divisible observation-grid comparisons and full-field pressure/entropy interfaces with explicit premises. Grid spacing is not a physical scale-flow proof; retained physical amplitude and uniqueness remain missing. |
| Ising 3.3.9 | Complete current README only; linked proofs not newly adopted | Navigation reports all-real finite-box boundary loss and FK coupling estimates for fixed compact sources, with explicit growing-box error. A finite-volume or growing-volume original Binder floor remains missing. |
| Ising 3.3.10 | Complete current ENTRY only; linked proofs not newly adopted | Navigation reports actual plaquette strain, reflection and discrete-to-continuous insertion comparisons. Raw stress variance still grows, and uniformly controlled mixed insertions, a nonzero Ward amplitude and the trace/SCT step remain missing. |

The late .3 batch is specifically relevant to preventing an invalid shortcut. Its complete C physical-output comparison can preserve ordinary original pair-source marks and handle a slowly growing number of fixed-strength planes under its explicit spatial and total-natural-dose costs. It does not estimate undamped chi-square or relative entropy, transfer a random complete-component trial to the actual stopped D_beta,H_beta, or preserve a small output-TV error after an uncontrolled late NS source-response tilt. Its physical allocation quotient and fixed-degree Lp comparison are different from a full-posterior or original unconditioned plane-count entropy theorem. The new IP lower bound makes the missing history-density payment explicit.

## 10. Source correction, primary reading and review boundary

There is no new defect in this unit's repaired fourth raw weakening/deletion input. The fresh complete clock reconstruction checks the matched-parity cover, its sum of squares, mixed partition normalizers and repeated labels. QL adopts the .6 tensor algebra with that valid input; it does not change or repair the peer's file. The fourth comparison remains separate from general CJN7, from normalized Binder monotonicity and from positive-time magnetic posterior signs.

Root's fresh external primary reading for source qualification was bounded. The Borgnia–Chung–Shapiro v1 Appendix A.1–A.3 was checked against the CJN auxiliary warning; the main monotonicity theorem was not thereby refuted. Sylvester's 1975 full-text OCR on the publication page was read through the complete Theorem 3.1 proof, while the exact finite sixth-sign argument was independently reconstructed from SI. The primary PDF was not acquired, the whole paper was not audited, and a broken OCR sign was not used as mathematical evidence. Previously checked ADC scalar axial transfer/positivity and critical construction inputs retain their existing scoped source records. No proof in this batch invokes a new general higher-order theorem from an unread primary source.

The frozen mathematical files are [AN](all-real-native-capacity-and-ns-stop.md), [IP](ns-conditional-prefix-information.md), [QL](initial-allocation-source-tensor.md), [SG](absolute-rung-clock-majorant.md), and [RG](gaussianizing-rung-majorant-obstruction.md). Their complete [independent review](review-p26-source-capacity-information.md) is by p26_review, who did not develop those proofs. Root coauthored part of AN and authored IP; p26_native authored AN; p26_allocation authored QL/SG/RG. Intake contributions do not create additional independent review votes.

All five complete manuscripts received PASS with their hypotheses, open criteria and limits retained. No new mathematical numerical, symbolic, current/spin enumeration or simulation program was run; the proofs are analytic. Source hashes, dependency checks and immutable readbacks verify identity and assembly only. The whole nonauthor review does not certify subsequent navigation or publication; any additional assembly review is separately recorded.

This report updates current decisions after two auxiliary batches. It preserves the underlying proof bodies, dated source records, failed attempts and historical receipts. Repetitive historical summaries are removed from the live entry and coverage field in favor of their existing records and Git history. The one active original NS route and the unchanged-reference plane-count entropy challenger remain. All original O1–O5 remain OPEN.
