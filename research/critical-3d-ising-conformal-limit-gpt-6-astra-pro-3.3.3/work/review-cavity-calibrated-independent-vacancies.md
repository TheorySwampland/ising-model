# Complete independent review of CA: cavity calibration and independent-mask fluctuations

Adopted in Ising 3.3.3, batch 65. Root is the sole CA author and has read the complete 348-LF author, 320-LF independent review and all four ledgers/freezes; this readback is not another independent vote. Historical no-publication statements retain their frozen-stage meaning. [Exact frozen objects](../input/cavity-calibration-intake/frozen-manuscripts.json).

2026-10-08 UTC. Ising 3.3.3. Reviewer: review_native_initial_cost. **PASS, with no required mathematical revision.** This review covers the complete frozen root-author v1, CA1–CA20, its fixed-scale constructions, normalization, uniformity statements, signed-source reduction, fourth-moment consequence and stated open problems.

The reviewed author is root-cavity-calibration/cavity-calibrated-independent-vacancies.md: **20,583 bytes / 348 LF**, SHA-256 **2783d0f3c30b19734970dc1cd1363049a64bb600a3458c1cbb6d34c2087195fa**, Git blob **b41732eb62eb39ef8615d5ba4b2cbd078887f460**. The author freeze is dated 2026-10-08 09:35:19.751688 UTC. Its 16 listed artifacts and all 13 original/copy source pairs were independently rehashed and match. The separate top-level freeze also matches its communicated identity. No author, source, peer, repository or older frozen file was changed.

## 1. Independence, antecedent review and source depth

Root is the sole author of the new CA derivation. The present reviewer supplied no mathematical feedback, text, correction or proof step before its freeze. The reviewer received a candidate overview and expressly paused further local-ratio discussion until root froze the complete manuscript. The present reconstruction began from that frozen text.

The reviewer authored the AV antecedent. Consequently this document is **not an independent review of AV**. The separate complete nonauthor AV review by current_six_degree_continuation was frozen at 2026-10-08 09:36:53 UTC and was then read in full here, together with its 476-LF ledger and 274-LF freeze. Its 148-LF body passes AV1–AV23? and binds precisely the AV author-v1 bytes used by CA. This later antecedent-review binding preserves CA's historical statement that the AV review was pending during CA development.

The substantive read scopes are as follows. Exact identities, copied originals and metadata scopes are recorded in the accompanying source ledger.

| Object | This reviewer's actual reading | Use in this review |
| --- | --- | --- |
| CA author, ledger, freeze | Fresh complete 348 / 215 / 132 LF. A combined output elided part of the author end; LF332–348 was separately read in full. | The full object under review and its exact provenance |
| AV author, ledger, freeze | Retained complete author self-reading of the same 284 / 366 / 162 LF objects immediately before CA; fresh identities checked | Explicit antecedent, with the authorship restriction above |
| AV independent review, ledger, freeze | Fresh complete 148 / 476 / 274 LF | Separate nonauthor certification of the exact AV antecedent |
| CLK and CLKR | Retained complete 303 / 163 LF reading and finite comparison reconstruction from the preceding AV work; exact identities rechecked | Fourth-order comparison, including physical coincidences and arbitrary finite nonnegative pair couplings |
| PD author | Retained complete 234 LF from PS; fresh LF150–234 | Actual deletion screen, plane calibration and DSS one-site bound |
| PD independent review | Fresh complete 285 LF | Full stated scope and reconstruction of the required PD interface |
| LQ author and independent review | Retained complete 265 / 357 LF; fresh LQ LF180–235 | Only the full positive-source potential bound in LQ22 and its existing source context |
| QT | Previously read LF1–158 and 230–374; fresh LF145–238 fills the missing interval | Cumulative full body read; the calibration inputs are reconstructed, while the complete upstream spectral/gradient chain is not newly audited |
| QT independent review | Fresh complete 300 LF | SQ normalization, two-distance bounds, plane Rayleigh comparison and their actual upstream qualifications |
| DSS primary | Retains this reviewer's earlier actual rendered LF35–81 and 115–267 at v3, including the full finite Theorem 1.1/Lemma 2.1 proof and first Corollary 1.3 proof | Finite arbitrary-field covariance domination on the same deleted graph |

The reviewer's earlier primary-source scope record was reread completely. Root's separate 73-LF source-scope record was also read; its claim to both Corollary 1.3 proofs remains root's reading claim. Root's tool-returned capture is bound by byte identity only here. No new whole-paper or raw original HTML/PDF identity is claimed. There was no new remote retrieval. The standard finite GKS and canonical free-exhaustion inputs retain their established scope. Critical-continuity, the full SQ Hardy/bubble argument and every upstream MMS/spectral proof are not represented as newly reviewed complete primary proofs.

## 2. CA1–CA3: the actual insertion quotient and graph comparison

On a finite graph \(H\ni i\), write the Hamiltonian as the interaction on \(H\setminus\{i\}\) plus \(\sigma_iH_i\). Summing the fair reference spin at \(i\) gives
\[
\frac{\bar Z_H}{\bar Z_{H\setminus\{i\}}}
=E^{\mathrm f}_{H\setminus\{i\}}\cosh H_i.
\tag{CAR1}
\]
The normalization \(2^{-|H|}\) is essential: the factor two from the spin sum cancels the extra \(1/2\). The expectation on the right is in the graph with \(i\) already removed.

Fix a common finite candidate neighbor set, setting missing couplings to zero. The expansion is
\[
E\cosh H_i
=\prod_{j\sim i}\cosh J_{ij}
\sum_{\substack{S\subset N(i)\\ |S|\text{ even}}}
\left(\prod_{j\in S}\tanh J_{ij}\right)E\sigma_S.
\tag{CAR2}
\]
Every \(E\sigma_S\) is nonnegative, and the empty-set term equals one. Increasing an incident coupling changes only nonnegative scalar factors: the measure on \(H\setminus\{i\}\) contains none of those incident edges. Increasing a nonincident coupling increases every \(E\sigma_S\) by GKS. Thus the insertion quotient increases under all nonnegative edge increases, including restoration of a previously missing neighbor. Embedding removed vertices as independent zero-coupling spins handles varying vertex sets.

For \(L\ge1\), all six original neighbors of the origin are in \(Q_L\). In the graph with the origin removed, the local expectations in CAR1 increase along free boxes and converge to the prescribed free-hole expectation. Taking reciprocals proves
\[
\rho_L\downarrow\rho,\qquad
\epsilon_L=\rho_L-\rho\downarrow0,\qquad
\operatorname{sech}(6\beta_c)\le\rho\le1.
\tag{CAR3}
\]
The lower positive bound follows pointwise from \(\cosh(\beta_c\sum_{y\sim0}\sigma_y)\le\cosh(6\beta_c)\). The upper bound follows from \(\cosh\ge1\). No critical boundary rate or infinite partition function has been introduced.

For a finite other-vacancy set \(A\subset P\setminus\{i\}\), the graph in the definition of \(\rho_i(A)\) is exactly \(\mathbb Z^3\setminus(A\cup\{i\})\). Restoring \(A\) can only increase the insertion quotient, and so gives \(\rho_i(A)\ge\rho\). If \(A\cap(i+Q_L)=\varnothing\), the translated finite box with only \(i\) removed is a subgraph of that actual graph. Its insertion quotient is smaller, so \(\rho_i(A)\le\rho_L\). This verifies both comparison directions in CA3. The incident-degree check in CAR2 is what makes the comparison valid even when \(A\) is adjacent to \(i\).

The integer translates use translation invariance of the same canonical free state and the same finite local interaction. Each comparison can first be made in finite boxes containing \(i+Q_L\), then passed to their local free limits. No comparison of signed pin states is part of this argument.

For precision about the radius notation, \(n_L=(2L+1)^2-1\) is the exact number of other plane sites when \(L\) is an integer. If \(L\) is read as an arbitrary real radius, it is still an upper bound for that number, so all subsequent inequalities remain valid. The final \(L_R\) is explicitly integer-valued. This is not a mathematical obstruction or a required change to the frozen statement.

## 3. CA4–CA7: complete other-flags atoms and the sequential coupling

At a fixed scale and finite \(\alpha\), \(\sum_iq_i<\infty\) implies
\[
\sum_i\frac{\alpha q_i}{1+\alpha q_i}<\infty,
\qquad
\Pi_\alpha(\varnothing)=\prod_i(1+\alpha q_i)^{-1}>0.
\tag{CAR4}
\]
Thus the original product mask is a finite set almost surely. For \(\alpha>0\), every finite set supported on positive-\(q_i\) sites has a positive atom, including all its absence flags; for \(\alpha=0\), only the empty set is in the support. AV's \(R(B)>0\), \(R(B)\le1\) and positive annealed denominator give the same support for the annealed mask.

For a realizable finite \(A=B\setminus\{i\}\), conditioning on all other flags leaves exactly the two possibilities \(A\) and \(A\cup\{i\}\). Their annealed weight ratio is
\[
\frac{\widehat\Pi_\alpha(A\cup\{i\})}
     {\widehat\Pi_\alpha(A)}
=\alpha q_i\frac{R(A\cup\{i\})}{R(A)}
=\alpha q_i\,\rho_i(A).
\tag{CAR5}
\]
The second equality follows first by finite partition cancellation and then by the fixed-scale free limits. Both limits are strictly positive, so this passage is valid. It uses the actual graph with \(A\cup\{i\}\) removed. Taking odds to probabilities gives exactly CA4. For \(q_i=0\), the flag is absent identically; no division by its activity is needed.

The same formula and \(\rho\le\rho_i(A)\le1\) imply full conditional probability bounds
\[
p_i^0=\frac{\rho\alpha q_i}{1+\rho\alpha q_i}
\le p_i(A)\le
p_i^1=\frac{\alpha q_i}{1+\alpha q_i}.
\tag{CAR6}
\]
Taking expectations yields \(\widehat\Pi_\alpha(j\in B)\le\alpha q_j\). Therefore
\[
\widehat\Pi_\alpha\bigl((B\setminus\{i\})\cap(i+Q_L)\ne\varnothing\bigr)
\le\alpha n_Lq^*.
\]
Independence of the annealed flags has not been used.

On the complementary event, \(0\le\rho_i-\rho\le\epsilon_L\); everywhere it is at most \(1-\rho\le1\). Consequently
\[
E_{\widehat\Pi_\alpha}(\rho_i(B\setminus\{i\})-\rho)
\le\epsilon_L+\alpha n_Lq^*.
\]
The exact difference of the two rational probabilities is
\[
p_i(A)-p_i^0
=\frac{\alpha q_i(\rho_i(A)-\rho)}
{(1+\alpha q_i\rho_i(A))(1+\alpha q_i\rho)}
\le\alpha q_i(\rho_i(A)-\rho).
\]
Taking the full annealed expectation proves CA5, with its sign, dose and factor \(q_i\).

For the countable coupling, enumerate \(P\) and let \(\mathcal H_{k-1}\) contain the earlier annealed flags. This sigma-field is contained in the sigma-field of all flags except the current one. The tower property gives
\[
\widehat\Pi_\alpha(i_k\in B\mid\mathcal H_{k-1})
=E_{\widehat\Pi_\alpha}
\bigl[p_{i_k}(B\setminus\{i_k\})\mid\mathcal H_{k-1}\bigr].
\tag{CAR7}
\]
It therefore lies between the deterministic thresholds \(p_{i_k}^0,p_{i_k}^1\). Independent uniforms generate the actual sequential annealed flags and the two endpoint product flags. Their finite-dimensional annealed laws are correct by the chain rule; the countable construction yields the full annealed law. Coordinatewise,
\[
B^0\subset B^a\subset B^1,\qquad
B^0\sim\Pi_{\rho\alpha},\quad
B^a\sim\widehat\Pi_\alpha,\quad
B^1\sim\Pi_\alpha.
\tag{CAR8}
\]
The endpoint masks are individually product laws because their thresholds are deterministic. The containment shows all three sets are finite almost surely. Conditional values on null prefixes may be selected within the same bounds without altering any law.

Containment, not a mixing estimate, gives
\[
P(i\in B^a\setminus B^0)
=\widehat\Pi_\alpha(i\in B)-p_i^0.
\]
Multiplying CA5 by deterministic \(\ell_i\ge0\) and applying Tonelli proves CA7. There is no sum of conditional-influence coefficients to invert, no heatbath stationary-state argument in the final proof, and no total-variation approximation of the two complete masks.

## 4. CA8–CA10: the original DSS bound includes deleted source labels

First work on a finite zero-field free graph \(H\). For \(x,y\ne i\), global spin flip gives the exact identities
\[
E_H(\sigma_x\mid\sigma_i)=G_H(x,i)\sigma_i,\qquad
E_H(\sigma_x\sigma_y\mid\sigma_i)=G_H(x,y).
\]
The conditional covariance is therefore
\[
G_H(x,y)-G_H(x,i)G_H(y,i).
\tag{CAR9}
\]
Conditional on \(\sigma_i=t\), the remaining spin law is on the induced graph \(H\setminus\{i\}\), with finite fields \(h_j=tJ_{ij}\). The original DSS finite covariance domination applies to this very graph and these actual fields. It bounds CAR9 above by \(G^{\mathrm f}_{H\setminus\{i\}}(x,y)\). GKS independently gives the nonnegative direction, so
\[
0\le G_H(x,y)-G^{\mathrm f}_{H\setminus\{i\}}(x,y)
\le G_H(x,i)G_H(y,i).
\tag{CAR10}
\]
This explicitly checks the direction: DSS supplies an upper bound on the deletion loss after rearrangement, which is the direction needed to pay for discrepancies.

Zero extension at the removed site covers every coincidence. If \(x=i\) or \(y=i\), the right inequality is equality because \(G_H(i,i)=1\); this includes \(x=y=i\). If \(x=y\ne i\), the left difference is \(1-1=0\). Thus a source on the plane contributes correctly even when its own site is deleted. No physical repeated-label case is discarded.

For \(c,d\ge0\), multiply CAR10 by \(c_xd_y\) and sum. At a later deletion step the actual endpoint potential is bounded by \(F_c(i)\), respectively \(F_d(i)\), in the original full graph: both the surviving correlations and the set of nonnegative source summands are bounded by their original counterparts. Deleting the finitely many sites of \(B^a\setminus B^0\) in any order proves
\[
0\le C_{B^0}(c,d)-C_{B^a}(c,d)
\le\sum_{i\in B^a\setminus B^0}F_c(i)F_d(i).
\tag{CAR11}
\]
The telescope uses exactly those induced free graphs. It does not insert a Gaussian deletion formula or replace a deleted-domain propagator by an equality in the full graph.

For a finite deterministic deletion set, first pass finite sources through the free-box limit. Then remove the source cutoff: summability gives a uniform configuration bound on each source tail, so covariance convergence is uniform in the deleted set at that fixed scale. The sampled sets in CAR8 are finite, making CAR11 pointwise valid almost surely. Tonelli with
\(\sum_iq_iF_c(i)F_d(i)<\infty\) then proves CA10. The budget is finite already from \(F_c(i)\le\sum c_x\), \(F_d(i)\le\sum d_y\) and \(\sum q_i<\infty\).

The mean comparison therefore has the correct precise calibration and sign:
\[
0\le\mathcal D_{\rho\alpha}(c,d)-\mathcal A_\alpha(c,d)
\le\alpha(\epsilon_L+\alpha n_Lq^*)\mathcal B_q(c,d).
\tag{CAR12}
\]
This is valid at all finite activities before the separate AV small-single-site condition is used.

## 5. CA11–CA15: the same SQ profile pays for the coupling

The source, variance and plane precision in CA11 are the original ones. PD16 defines the full Gaussian plane operator, and PD17 gives
\[
\lambda_R^{\mathrm{pl,G}}\asymp\lambda_R/R,\qquad
q_R^*\le CR^{-1/2},\qquad
\sum_{i\in P}q_{R,i}\le CR^3/\lambda_R.
\]
The needed plane-norm upper bound uses the two QT distance regimes and two-dimensional Schur rows; the far row keeps the Gaussian factor and is at most
\(\lambda_RR^{-2}\cdot CR=C\lambda_R/R\).
The lower bound uses a fixed positive patch and its Rayleigh quotient. The overlap lower bound gives \(c\chi^{\mathrm{pl}}_{bR}\); the stated MMS/axial sum comparison gives \(\chi^{\mathrm{pl}}_{bR}\ge c_b\chi_R/R\), and the same SQ input is \(\chi_R\asymp\lambda_R\). The full Gaussian operator and the compact patch used to test it remain distinct. No plane subsequence is reselected.

The original \(V_R\asymp R^3\lambda_R\) and full-source potential bound \(\sup_iF_{w_R}(i)\le C\lambda_R\) then give
\[
\mathcal B_{q_R}(b_R,b_R)
\le \frac{C\lambda_R^2}{V_R}\sum_iq_{R,i}
\le
\frac{C\lambda_R^2}{R^3\lambda_R}
\frac{R^3}{\lambda_R}
\le C_0.
\tag{CAR13}
\]
The potential bound is also consistent with LQ22 for the complete Gaussian source and \(\chi_R\asymp\lambda_R\). Only this deterministic original-state bound is used from LQ; no current-law quantile enters CA.

For \(0\le c_R\le C_cb_R\) and \(0\le d_R\le C_db_R\), positivity makes the same budget at most \(C_cC_dC_0\). All source summability statements hold at each fixed real \(R\). Fixed compact macroscopic tests have such an envelope; the manuscript correctly excludes automatic Gaussian domination of every Schwartz function.

Since \(q_R^*>0\) for the full Gaussian profile and \(q_R^*\to0\), the proposed integer choice
\[
L_R=\max\{1,\lfloor(q_R^*)^{-1/4}\rfloor\}
\]
tends to infinity. Also \(n_{L_R}=O((q_R^*)^{-1/2})\), so \(n_{L_R}q_R^*\to0\). It follows from CAR3 that \(\epsilon_{L_R}\to0\). No relation between a critical boundary error rate and the scale \(R\) is needed.

For each fixed \(A<\infty\),
\[
\eta_R(A)=C_0A\{\epsilon_{L_R}+An_{L_R}q_R^*\}\to0.
\tag{CAR14}
\]
The same \(L_R\) works for all \(\alpha\in[0,A]\). CAR12–CAR14 prove CA15 uniformly on this interval. This is an error tending to zero without an asserted power rate, because no power rate for \(\epsilon_L\) has been supplied.

## 6. CA16–CA18: the \(L^2\) transfer and both constants

For \(v_B=C_B(b_R,b_R)\), GKS and normalization give \(0\le v_B\le1\). In the coupling CAR8, let \(\Delta=v_{B^0}-v_{B^a}\). The sign and range are \(0\le\Delta\le1\), and CAR12–CAR14 give \(E\Delta\le\eta_R(A)\). Hence
\[
E\Delta^2\le E\Delta\le\eta_R(A).
\tag{CAR15}
\]
This verifies the second-moment statement in CA16 through a bounded difference. It is not an additional estimate for a current mass or an exploration cost.

The elementary standard-deviation inequality used next is valid without equal means:
\[
\inf_t\|X-t\|_2
\le\|X-EY\|_2
\le\|X-Y\|_2+\|Y-EY\|_2.
\tag{CAR16}
\]
With \(X=v_{B^0}\), \(Y=v_{B^a}\), AV19 gives the second term at most \(\sqrt{2\delta_R/3}\) when \(\alpha q_R^*\le1\). Relabel \(s=\rho\alpha\). Since \(\rho>0\) is fixed, all \(0\le s\le M\) correspond to \(0\le\alpha\le M/\rho\). The same sufficiently large SQ tail satisfies \((M/\rho)q_R^*\le1\). Thus
\[
\sup_{0\le s\le M}
\sqrt{\operatorname{Var}_{\Pi_{s,R}}(v_B)}
\le\sqrt{2\delta_R/3}+\sqrt{\eta_R(M/\rho)}.
\tag{CAR17}
\]
Both terms use the original \(V_R\), with \(\delta_R=D_\varnothing(w_R)/(2V_R^2)\). This proves CA17, including the constant \(2/3\), the dose rescaling and the actual independent rational law.

For the reflected positive target in CA18, \(0\le C_B\le C^2\) follows from coefficient positivity, zero-field domination and \(C_B(b_R,b_R)\le1\). Its ordered coupled difference has first moment at most \(C^2\eta_R(A)\). Its second moment is at most \(C^2\) times the first, hence at most \(C^4\eta_R(A)\). The separate AV21 bound gives annealed standard deviation at most \(C^2\sqrt{3\delta_R/2}\). Applying CAR16 and the same rescaling yields
\[
\sup_{0\le s\le M}
\sqrt{\operatorname{Var}_{\Pi_{s,R}}(C_B)}
\le C^2\{\sqrt{3\delta_R/2}+\sqrt{\eta_R(M/\rho)}\}.
\tag{CAR18}
\]
No factor is lost at the transfer. The reflection constant \(3/2\) comes from the already separately reviewed AV strict-half-space decomposition.

These are suprema of individual, dose-specific standard deviations. The proof does not place every dose on one process and then bound a pathwise supremum. At \(s=0\), the mask is empty and both variances are zero. Zero source envelopes likewise give zero quantities. The convergence conclusions require the declared hypothetical \(\delta_R\to0\) branch and do not prove that such a branch exists.

## 7. CA19: fixed finite real covariance matrices

For a nonnegative source \(f_R\le Kb_R\), the original nonnegative fourth kernel gives
\[
D_\varnothing(f_R)\le K^4D_\varnothing(w_R)/V_R^2
=2K^4\delta_R.
\]
AV15 therefore bounds the annealed variance of \(V_B(f_R)\) by \(2K^4\delta_R/3\). The coupled difference is between zero and \(K^2\), has first moment at most \(K^2\eta_R(A)\), and hence has \(L^2\) norm at most \(K^2\sqrt{\eta_R(A)}\). This verifies the source-dependent extension of CAR17 with the factor \(K^2\).

For nonnegative \(c,d\), the exact polarization identity is
\[
C_B(c,d)=\frac12\{V_B(c+d)-V_B(c)-V_B(d)\}.
\tag{CAR19}
\]
Each right-hand source has a fixed Gaussian-envelope constant. Apply the centered \(L^2\) triangle inequality to obtain vanishing standard deviation of \(C_B(c,d)\), uniformly on bounded dose intervals. For real arrays, expand
\[
C_B(c,d)=C_B(c^+,d^+)-C_B(c^+,d^-)
-C_B(c^-,d^+)+C_B(c^-,d^-).
\]
Every term is already covered. The finite sum and another centered triangle inequality prove CA19. At no point is a signed covariance asserted to be monotone under deletion or a signed-source fourth deficit used as a norm.

A fixed finite number of source arrays is sufficient: there are only finitely many entries and a fixed finite collection of envelope constants. The result is entrywise concentration around the actual mean covariance matrix at that dose and scale. Convergence of the deterministic mean matrix, absence of further extraction, and a continuum random-field limit do not follow from this calculation.

## 8. CA20: the actual independent-mask/free-spin mixture

The mixture \(\mathbb M_{s,R}\) is well defined by first choosing the original independent finite vacancy set and then the canonical zero-field free state on its complement, with zero-extended sources. All these conditional source means vanish by spin flip. This is the specific law used in CA20; a spin state conditioned on observed spin values would be a different law.

For each fixed \(B\), the conditional fourth moment is its conditional mixed fourth cumulant plus its three pair-covariance products. Averaging and then subtracting products of the unconditional covariances gives exactly
\[
\kappa_4^{\mathbb M}(X_1,X_2,X_3,X_4)
=E_\Pi\kappa_{4,B}(X_1,X_2,X_3,X_4)
+\sum_{\{ij\}\{kl\}}\operatorname{Cov}_\Pi(C_B(c_i,c_j),C_B(c_k,c_l)).
\tag{CAR20}
\]
The sum has the three pairings \(12|34,13|24,14|23\). The signs and coefficient one of the three covariance terms are correct. For four identical sources this reduces to the usual \(+3\operatorname{Var}_\Pi(V_B)\) contribution to the mixed law's fourth cumulant, consistent with AV's negative-cumulant convention.

The conditional cumulant bound is valid for real sources. On each deleted graph its fourth kernel is nonpositive by the finite all-label CLK16 comparison and its fixed-scale limit. Taking coefficient absolute values, comparing each surviving four-label deficit to the original graph, and adding omitted nonnegative original terms yields
\[
\left|\kappa_{4,B}(X_{c_1},X_{c_2},X_{c_3},X_{c_4})\right|
\le
\frac{\prod_j C_j}{V_R^2}
D_\varnothing(w_R)
=2\left(\prod_jC_j\right)\delta_R.
\tag{CAR21}
\]
Coincident physical labels and repeated source arrays are included by CLK16. Deleted source labels are zero-extended before the comparison, so no isolated-spin fourth term is accidentally retained.

At each fixed \(R\), summable absolute coefficients bound all source powers and justify the conditional expansion, interchange with the mask expectation and removal of cutoffs. The bound CAR21 is deterministic in \(B\) and dose. Each covariance term in CAR20 is bounded by the product of two standard deviations from CA19, by Cauchy–Schwarz. Their bounds tend to zero uniformly for \(s\in[0,M]\) on the hypothesized same-SQ small-Binder branch. Thus every stated mixed fourth cumulant of this mixture vanishes in exactly that range.

The argument supplies a fourth-order conclusion. It does not establish all-order Gaussianity, arbitrary Schwartz estimates outside the given envelope, or a law limit without control of the mean covariances.

## 9. Quantifiers, remaining gap and final disposition

| Author range | Independent finding |
| --- | --- |
| CA1–CA3 | Correct finite normalized cavity algebra, coupling monotonicity including incident edges, deterministic single-hole limit and true no-nearby-hole comparison |
| CA4–CA7 | Correct complete other-flags probabilities, local union bound, countable sequential ordered coupling and weighted discrepancy |
| CA8–CA10 | Original same-deleted-graph DSS application, all repeated/source-deleted labels, actual finite deletion telescope and exact dose calibration |
| CA11–CA15 | Original Gaussian plane/SQ normalizers, uniformly bounded weighted budget, integer local scale and compact-dose error tending to zero |
| CA16–CA18 | Bounded coupled difference gives \(L^2\); original independent-mask variance transfer with \(2/3\) and \(3/2\) constants and dose \(s=\rho\alpha\) |
| CA19–CA20 | Real finite matrices by positive-part polarization; exact three-pairing cumulant identity and uniform mixed-fourth collapse for the stated mixture |

The complete-mask coupling is constructed at fixed real \(R\) using the original deterministic weights. Finite graph algebra and the canonical free/source limits precede the countable sampling argument. The SQ tail is then taken with dose bounded; only separate statements about large dose may subsequently be considered. The AV restriction is verified on that tail and is never extended to all doses at a fixed \(R\).

CA15 identifies the two screen means asymptotically after the exact constant rescaling. It supplies no estimate making either mean small. The centered bounds permit a positive deterministic residual covariance, and the open mean-tail question in PD19?/AV23? remains open. Neither a full-mask total-variation approximation nor an unweighted small-disagreement assertion is needed or proved. There is also no new native-current law, lower deletion response, uniform large-dose contraction, positive Binder floor, pure-power normalization or original conformal scaling-limit solution.

All mathematical checks were analytic; no parameter scan, finite-graph search or numerical test was used as evidence. **Final disposition: complete independent PASS for the frozen CA1–CA20 at the stated input scope and limit order, with no required mathematical revision.** The sole author remains root. AV remains a separately reviewed antecedent authored by this reviewer, and its independent-review credit belongs to current_six_degree_continuation.
