# Independent review of the source-ratio budget

Ising 3.3.4, continuation batch 20, 2026-10-08 UTC. Reviewer: Lacia / `audit_response`. **The frozen source-ratio manuscript passes this review within its stated finite-graph and fixed-source critical scope.** Its positive coefficient theorem, normalized source reduction, first-separation accounts, and three-terminal obstruction have been reconstructed below. No positive critical fourth amplitude or completion of the original scaling/conformal problem follows from these statements.

The reviewer did not derive or write the source-ratio manuscript or its diagnostic. The reviewer's contribution to this batch concerns the separate marked-sign recovery route; that authorship is not an independent review of those other files. Reading and discussion of the earlier endpoint-response manuscript are disclosed background. This review binds the source-ratio candidate received after its author froze it, and does not certify every result in batch 20 or every ancestor of the adopted current identities.

## 1. Frozen object and actual reading

The complete manuscript, all 399 lines of its diagnostic, and its execution record were read. The reviewer freshly executed an unchanged copy of the diagnostic in a separate temporary directory, preserving the author's recorded output. The reviewed objects are:

| Object | Git blob | SHA-256 |
|---|---|---|
| [Source-ratio manuscript](source-ratio-budget-batch20.md), SRB1–22 and every scope/provenance section, 29,229 bytes | `be0db6d13c9b29e838c6ff83a3b2705187bcb5b6` | `10b176a4038dd0bd489ce5354674aa338b29e440bf2b864a51200257d5f77523` |
| [Author diagnostic](../check/source_ratio_budget_batch20.py) | `172bd6eb0a56b4139e250303cd621e621f6137ac` | `1d761f27074a94c49c6bdc6ad904147fc3a4006b4688161246225dc3903cc02d` |
| [Author execution record](../check/source_ratio_budget_batch20_result.json), reproduced byte for byte | `d82d1e800e91fed2b4d58131f86e398a3fe21bf1` | `35bef3f71a10e429c8378b9b1f7f2e2d3d7957681e29932302f05a42ce530243` |

All six direct repository sources in the following table were read completely during this review session. Their local bytes were recomputed with the Git blob convention and matched the remote tree at the fixed commit `af963525edfaa99e6a50b92c84ebebe627a43117`. The initial FB read covered its setup and first-separation section; its intervening fragment section was subsequently read too. These are full reads of the named files, not a claim to have freshly read their entire ancestry.

| Direct source, fixed path, and particular use | Git blob | Read scope |
|---|---|---|
| [3.3.4 ER, terminal-response-batch19.md](https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/terminal-response-batch19.md): ER4 local reweighting and ER9–12 source-free compression | `a363480c6e6c62ad31aa9d6beea3bedc4d41527f` | All 194 lines |
| [3.3.4 EH, even-source-harnack-audit-batch14.md](https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/even-source-harnack-audit-batch14.md): especially EH14's positive-field sign warning | `62d57b1221323e203d8cbed5e3d0a2cca2154426` | All 258 lines |
| [3.3.1 SE, ns-two-color-source-extinction.md](https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/ns-two-color-source-extinction.md): forbidden branch drift, connected initial graph, two-colour budget, bridge factor and nonbridge balance | `856a4607086825f041d1aa055ded9d78caf8a3f5` | All 475 lines |
| [3.3.1 SP, single-stop-prediction-budget.md](https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/single-stop-prediction-budget.md): the original physical marks and the nonnegative query-loss term in SP9 | `53f06f1a5b5438ac2f6aaa1c2048e9e0642ecbb5` | All 278 lines |
| [3.3.1 KS, killed-source-critical-passage.md](https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/killed-source-critical-passage.md): bounded local perturbations, finite killed lifetime, exact response-tail cancellation and KS11 | `4a6364627a0be2342d4c55373f211c8c0470926e` | All 146 lines |
| [3.3.1 FB, ns-terminal-fragment-budget.md](https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/ns-terminal-fragment-budget.md): FB21 original-correlation cut sum and FB23–24 first-separation identity | `da92054148c9065e5cd74b0fa9d2248794f2ebdc` | All 310 lines |

The review uses the current deletion identity adopted in SP and the critical localization input stated and attributed in KS. It does not newly audit the entire primary ADS paper, the entire original NS construction, or the full ancestry of SP's complete-component mixed-deletion formula. No new primary-paper result, numerical value of the critical coupling, or result from the other batch-20 routes is needed for SRB1–22.

## 2. Two-terminal coefficients and legitimate normalization

The decisive finite sign argument is elementary but uses both directions of GKS. If an even source has ordinary moments

\[
a=g_H(S),\qquad b=g_H(S\triangle x\triangle y),\qquad g=G_H(x,y),
\]

then GKS applied to the monomials \(\sigma_{xy},\sigma_S\) gives \(b-ga\ge0\). Applied to \(\sigma_{xy},\sigma_{S\triangle xy}\), it gives \(a-gb\ge0\). Both applications remain valid when labels cancel. The conditional source function on the two-spin cube is even under a simultaneous flip, hence has exactly the form

\[
A+B\sigma_x\sigma_y,qquad
A=\frac{a-gb}{1-g^2},\quad B=\frac{b-ga}{1-g^2}.
\]

Finite full support gives \(g<1\). Therefore \(A,B\ge0\); evaluation at \((+,+)\) gives \(A+B\le1\). The odd internal-source case uses the same two equations after toggling one terminal in each moment. This reconstructs SRB2–4 and SRB9, including zero couplings, disconnected terminals, sources on retained terminals, and the no-terminal case. It does not require the conditional function itself to be nonnegative at every boundary configuration.

The source-aware gluing formula also passes. The zero-source branch partition weight is a constant times a ferromagnetic pair factor, so the retained law is an actual zero-field pair model. The marked conditional means multiply before averaging in that retained law. Their character labels combine by symmetric difference; a source already on a retained terminal must be multiplied through afterward. This yields SRB5–6 for arbitrary retained observables, including signed observables.

The zero-denominator step in SRB7–8 was checked separately. For every positive branch coefficient, flipping an individual positive-edge branch component enforces its own source parity. A branch which joins two terminals by a positive path has strictly positive effective coupling between them. A disconnected branch produces no such coupling. Consequently the components of the effective positive graph are the original positive components intersected with the retained set. If the original source is feasible, every positive coefficient term has an even retained source in each of these components. Its retained source correlation is strictly positive. Components with no retained vertices have even source parity by the same original feasibility assumption. Thus there is no omitted positive-coefficient term carrying an undefined ratio.

The mixture weight must be

\[
\rho_S(Q)=\frac{c_Qg_T(S_T\triangle Q)}{g_H(S)}.
\]

The factor \(g_T(S_T\triangle Q)\) cannot be dropped. When \(g_H(S)=0\), the undivided formula remains true but no normalized mixture is asserted. Even for feasible \(S\), the mixture is an algebraic positive combination of correlation ratios; the generally signed function \(\sigma_S/g_H(S)\) has not become a spin probability density. The manuscript consistently maintains this distinction.

For the two-target ratio, \(\theta=Bg/a\in[0,1]\) gives

\[
\frac ba=(1-\theta)g+\frac{\theta}{g}.
\]

The endpoints \(S=\varnothing\) and \(S=x\triangle y\) verify sharpness. If \(g=0\), feasible \(S\) implies \(b=0\) by component parity; if \(x=y\), the ratio is one and no separation occurs. The exact local pair reweighting gives \(a'=(a+tb)/(1+tg)\) and \(b'=(b+ta)/(1+tg)\), hence SRB11's \(r'=(r+t)/(1+tr)\). This independently checks the normalization and explains why the two conditional coefficients remain unchanged when only the direct pair interaction changes.

## 3. Original first separation and both cut accounts

The full original mark law, both current colours, the actual synchronous query policy, and the empty-trace repeated-mark branch are retained in SRB12–16. In particular, the initially vacuum colour is allowed to acquire residual sources. The remaining graph is the original graph with queried edges removed; it is not the sampled support graph.

FB23–24's pair identity follows directly from the forbidden-branch recurrence read in SE. At a nonbridge query both original parity branches are feasible, so the source-response drift is zero. At the first bridge separating a target pair, exactly the forbidden original branch can support the pair-toggled source. Its entire pre-query source ratio is lost. After separation the target-toggled source is infeasible and never becomes feasible again under subsequent deletion. Summing gives SRB13, with each ordered target pair charged once and no diagonal charge.

At a zero-field remaining-graph bridge, deleting the edge preserves all ordinary correlations within either side and annihilates the cross-side correlations. Therefore the sum of \(w_xw_y g_s^{xy}\) over first-separated pairs equals the ordinary loss at bridge queries. Subtracting this term from SRB13 and inserting the bounded coefficient \(\theta\) gives exactly SRB14's nonnegative \(Y_j\). The two expected identities in SRB16 then follow from the adopted SE/KS budgets and ordinary telescoping. The manuscript correctly labels the initially vacuum-colour excess/nonbridge identity as inherited; \(Y_1-Y_2\) is not claimed nonnegative record by record.

The full-original-correlation refinement is valid and stronger than the residual-only cutoff. Each pair which lies in different final components has a unique first separation because the initial graph is connected and deletion cannot reconnect it. Hence

\[
C_G=\sum_{s(x,y)<\infty}w_xw_yG_G(x,y)
=V-\sum_CV_G(w\mathbf1_C).
\]

Inside each final component, deletion monotonicity gives \(V_{H_\tau}(w\mathbf1_C)\le V_G(w\mathbf1_C)\). Therefore \(C_G\le V\ell\), in the direction required by SRB19. This argument also explains why a nested fragment must not be charged a second time.

For the measure \(\mathcal K_j\), if \(r/b\le A\) then the response mass is at most \(A\) times this original cut account. If \(gb\ge\varepsilon\), the exact ratio bound \(r\le1/g\) gives \(r\le b/\varepsilon\). These two pointwise implications establish SRB20 and its constants. The earlier \(g\ge\eta\) cutoff follows since \(b\ge g\). There is no reversal of deletion monotonicity and no replacement of a random residual correlation by a full-lattice lower bound.

When \(\delta\to0\), the total first-colour response measure approaches two, whereas its mass in each fixed bounded-amplification or non-small-correlation region tends to zero. This is a necessary concentration property of the original unnormalized response measure. It supplies neither a lower probability of such a region under the original record law nor a contradiction. The manuscript explicitly leaves the large reciprocal-correlation region unpaid, and does not add these overlapping cut estimates as separate fourth-defect budgets.

## 4. The three-terminal obstruction and its exact boundary

For the three-leaf star, conditioning the centre gives \(\tanh[J(s_1+s_2+s_3)]\). Evaluating boundary sums three and one yields

\[
a_t=\frac{t(1+t^2)}{1+3t^2},\qquad
b_t=-\frac{2t^3}{1+3t^2}.
\]

Multiplication by the conditional mean \(s\,s_1\) of the added interior leaf gives SRB22. The three positive even coefficients equal \(s a_t\), and the coefficient on \(s_2s_3\) equals \(s b_t<0\). At \(s=t=1/2\), these are \(5/28\) and \(-1/14\). Uniqueness of the character expansion makes the obstruction exact. The listed five positions form precisely the stated induced cubic subgraph; no unwanted nearest-neighbour edge occurs among them.

The odd-source obstruction already uses a connected single-site three-terminal interior. The displayed even-source example has the allowed disconnected interior union \(U=\{z,q\}\); its full source is even and wholly interior. It refutes the blanket positive-routing extension under the manuscript's permitted interior convention, including the proposal that every eliminated component having at most three terminals is sufficient. The five-site example by itself is not a connected-interior even-source counterexample. This distinction was checked with the author and requires no change to the frozen manuscript's stated hypotheses.

The unmarked retained marginal is still pair-ferromagnetic. That fact controls its denominator and cannot change the unique marked numerator coefficients. Neither the example nor its symbolic specialization to \(J=\beta_c\) is a counterexample to the desired full critical-lattice lower bound or to source Harnack.

## 5. Fixed-source critical passage and diagnostic evidence

The fixed-source passage has the right order. For finite local interiors, conditional integration stays a finite exact calculation. The two-target coefficient identities require only bounded spin moments, GKS, and two-spin conditioning, so they pass through the prescribed free exhaustion. A finitely deleted critical graph has the actual bounded local density tilt described in KS. Positive paths give \(g>0\) before first separation, and finite local energy gives \(g<1\) at distinct sites.

The cumulative NS equalities are not passed by bounded cylinder convergence alone. The manuscript instead adopts KS's killed changed-source tail cancellation, which identifies the expectation of the full original response at each fixed summable source. With an almost surely finite completed trace, source ratios at each feasible prefix are finite; the first-separated target sums are nonnegative and integrable by that identified budget. Tonelli therefore supports the infinite-target accounts. This retains the full Gaussian source at each fixed real scale before any scale limit. No expected query-count bound, uniform tail rate in the source scale, or imposed outer-box/window relation is silently used.

The reviewer read the entire Python diagnostic and then ran an unchanged, SHA-bound copy with `uv run --offline python` in a temporary directory. That run reproduced the author's JSON byte for byte. It passed:

| Exact check | Count |
|---|---:|
| Standalone boundary/source expansions | 24 |
| Exterior source-ratio identities | 1,440 |
| Two-target coefficient identities | 2,928 |
| Original NS mark/parity atoms | 356 |
| Original query prefixes | 1,096 |
| Bridge/colour source identities | 1,312 |
| First-pair checks | 3,188 |
| Infeasible source sectors retained as zero cases | 16 |

The diagnostic evaluates physical moments by complete rational spin sums and evaluates extinction by complete parity partition sums, including the forbidden branch. The original physical pair factor cancels exactly into \(w_aw_b\,\mathrm{wt}_1\mathrm{wt}_2/(VZ_0^2)\); both physical orientations and repeated marks remain. Full integer-current magnitudes are represented by their exact parity weights, so there is no magnitude cutoff. The newly included full-original-correlation cut and product-correlation cutoff are tested against their own cut account.

This was a fresh reviewer execution of the author's diagnostic, not a second implementation or an independent primary-current proof. The general conclusions are supported by the analytic reconstruction above; finite examples alone would not prove them. The output contains no numerical estimate of the critical coupling and no critical extrapolation.

## 6. Disposition

No mathematical correction or further test is required for the frozen SRB candidate at the stated scope. The review preserves its attribution to ER, SE, SP, KS, and FB and the explicit distinction between an algebraic normalized source mixture and a physical probability law. It also preserves the disconnected-interior qualification of the even-source obstruction.

The new input is an exact source-aware reduction where the terminal hypothesis holds, a bounded representation of the source-ratio excess, and a stronger original-correlation first-cut budget. None controls the remaining large source amplification with a scale-uniform positive ordinary capture. The required non-Gaussian fourth amplitude, pure-power normalization, full scaling convergence with all moments, clustering, and complete Möbius covariance remain open. This review does not upgrade a necessary condition into a solution of the original problem.
