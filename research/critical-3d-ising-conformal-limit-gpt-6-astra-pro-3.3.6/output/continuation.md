# Continuation checkpoint

Unit: Ising 3.3.6. Checkpoint: 2026-10-09, Asia/Shanghai, after review of the seventh mathematical batch. This is a resumable research record; the original problem is still active.

## Governing target

Read the unchanged [ENTRY](../ENTRY.md), [complete problem](../input/problem.md), and [frozen intake instructions](../input/README.md) before extending this work. The target is the prescribed critical nearest-neighbor Ising free state on the full cubic lattice: a pure-power normalization with an exponent strictly between one half and one, convergence for every mesh tending to zero in the space of tempered distributions, convergence of every real Schwartz mixed moment, a non-Gaussian limit, the full stated Osterwalder–Schrader package, smooth separated kernels with exactly normalized Riesz two-point function, and full admissible Möbius covariance. None of the finite-graph obstructions below negates that statement.

The frozen predecessor is the Defect unit at commit 11f4cb071a9f4fc96087f31676fd34b64c152979, in research/critical-3d-ising-conformal-limit-defect/. All predecessor and peer paths are read-only. The [intake](../input/intake.md) fixes the original source provenance. The [status](status.md) records every original completion obligation separately.

## Strongest accepted interface

Fix a nonzero nonnegative finite or summable source w, let X and Y be the same smearing of two independent original spin replicas, and let C=E(X²). The physical normalized fourth deficit is

δ=(3C²−E(X⁴))/(2C²).

All original marks are averaged with ordered-pair weights w_x w_y G(x,y)/C, including repeated labels. The current experiment has one original pair-sourced current and one original vacuum current at the original coupling. Their complete components are colored by independent fair allocation signs. The [allocation proof](../work/query-bridge.md) and [current-color proof](../work/current-color-source.md) identify the resulting source densities f, g, m=(f+g)/2 and d=(f−g)/2, with

δ=E(d²)−Var(m),  Var(f)=δ+2 Var(m).

The [current–FK completion](../work/current-fk-completion.md) adds only the specified Bernoulli edges after coloring. It does not add another integer current. For the full allocation/FK observation (q,Ω), against its actual two-replica base law B, the unforced output density is

ρ=C⁻¹ Σ_D (Σ_{x∈D} w_x)².

The complete original-current components, their integer records at every fixed finite collection of roots, their actual fair coloring, and this FK source output are identified in the prescribed critical state. The proof separates local current generating functions from complete-component convergence. The frozen actual typed-FK nonpercolation result is used only at its established scope. Whole infinite current configurations are not asserted to converge in total variation.

For a fixed summable source, retaining both original marks in a finite set A has probability C_A/C. The full marked-current laws satisfy the exact truncation bound TV=1−C_A/C, uniformly in the sufficiently large outer box. This restores full Gaussian sources at each fixed scale. The scale is allowed to grow only after that fixed-source limit; no scale-uniform tail estimate is inferred.

The [independently reviewed information strengthening](../work/fk-source-information-sharpening.md) proves the additional full-observation projection

ρ=E[(X²+Y²)/(2C) | q,Ω].

Consequently E(ρ²)≤2−δ, D(ρB||B)≤log(2−δ)≤log 2, E(ρ^k)≤k!, and E(exp(λρ))≤(1−λ)⁻¹ for 0≤λ<1. These constants concern the observed output after hiding the marks and integer currents. The source-averaged comparison of current escape with the containing FK escape event has coefficient √(2−δ). It is an upper-tail comparison and cannot be reversed into a geometric lower bound.

The exact conditional edge-information budget is

D(ρB||B)=D(mμ||μ)+E_{mμ} D(B^ρ(·|q)||B(·|q)),

where the conditional edge density is ρ/m. This is a statement about actual disintegrations. It supplies no nonnegative fourth-deficit telescope for edge queries by itself.

## Quantitative obstruction

The non-Gaussianity bridge still needs a positive macroscopic deficit in the original smooth-source critical model. The common even variance in δ=E(d²)−Var(m) is not paid by the available absolute information ceiling.

The [current-cluster comparison](../work/current-cluster-comparison.md) makes a relevant missing weight explicit. If A is collision probability for two independent original source-plus-vacuum clusters, then the inherited component decomposition gives a nonnegative correction A−δ. Exact conditional coloring kernels give

2(δ+Var(m))=B_col−J_col,  J_col≥0,

with a same-color likelihood-weighted collision B_col. Replacing that weight by unweighted collision is an additional estimate. The complete induced-path family proves Var(m)/(A−δ) tends to infinity at every fixed positive finite coupling. That family has δ and A tending to one half and Var(m) tending to zero; it does not disprove a comparison with δ or A.

The seventh batch resolves the direct complete-FK refinement question. With \(\widehat r=C^{-1}\sum_Dq_DW_D^2\) and \(H=C^{-2}\sum_DW_D^4\), the [fourth-geometry theorem](../work/fk-fourth-geometry.md) proves
\[
\delta=E\widehat r^2-\operatorname{Var}\rho
=EH-\frac32\operatorname{Var}\rho,\qquad
\operatorname{Var}(\rho\mid q)=\operatorname{Var}(\widehat r\mid q).
\]
The positive FK cluster mass has an original-source interpretation, but its lower bound alone does not pay the variance subtraction. The exact sector identity is
\[
D_{\rm sect}(q)=2E(H\mid q)-3\operatorname{Var}(\rho\mid q)\ge0,
\qquad ED_{\rm sect}=2\delta+3\operatorname{Var}m.
\]
The complete actual conditional FK kernel at full allocation is identified with the product free color-domain kernel by an averaged finite boundary approximation. The almost-everywhere statement and fixed-source limit order are part of the proof.

The [edge-response theorem](../work/fk-edge-response.md) gives the actual conditional density \(U/C_q=\rho/m\) and, after every legal fixed-allocation contraction/deletion prefix,
\[
b_e-a_e=\frac{p_e}{2C_h}\operatorname{Cov}_h(M^2,s_us_v)\ge0.
\]
This response has a bounded conditional source-information cost. Its physical cross response is nevertheless exactly zero after complete allocation, since a queried edge affects only one color's forced-source predictor. Revealing only geometry first has source-deficit expression \(-\operatorname{Var}(E(\rho\mid\mathscr A))\). The common kernel/reveal-order results were independently obtained in both manuscripts and count once.

The [quotient-color theorem](../work/fk-quotient-color-law.md) gives the reverse conditional finite law
\[
\nu_\Omega(s)\ \propto\
\exp\!\left[-\sum_{D<D'}K_{DD'}s_Ds_{D'}\right],
\qquad
K_{DD'}=\sum_{e:D\leftrightarrow D'}J_e.
\]
These antiferromagnetic couplings are the original \(J\), and their quotient may be frustrated. In the actual critical state the proved assertion is a finite-block conditional specification, without a selected free or unique quotient state. The original source density depends only on geometry, so it leaves colors given geometry unchanged.

The [CMR sufficiency theorem](../work/cmr-source-sufficiency.md) credits the classical blue/red representation and appends its red kernel to the same current-source output. Its complete hidden-mark likelihood remains \(\rho(\Omega)\), with exactly the same entropy and moment bounds. The marked sign is independent of the full uncolored red/blue geometry. No grey-component finiteness, independent infinite grey orientations or reverse current containment is used.

## Retained boundary and stopping decision

* The [abstract product construction](../work/soft-source-information-boundary.md) satisfies the generic monotonicity and likelihood-moment constraints with deficit tending to zero and even variance staying positive. It is not an actual Ising source. It rules out those generic axioms as a sufficient proof.
* The [physical path calibration](../work/physical-even-mode-calibration.md) and [tree proof](../work/query-even-mode.md) show that a universal Var(f)/δ comparison, if true on all finite graphs, requires a constant at least (32√2−33)/3. The [threshold appendix](../work/tree-threshold-appendix.md) closes the proposed divergence at the regular binary moment threshold, including joint depth/coupling limits and the regular branching comparison. Do not repeat that scan without a new mechanism.
* The [energy tree](../work/energy-bridge.md) and [complete odd-cut loop](../work/odd-cut-energy.md) show that conditioning the original physical thermal energy can retain negative insertion layers. The odd-cut construction keeps the one-source/three-source partition. These are finite induced cubic graphs, not the full homogeneous critical lattice or its macroscopic collar.
* The [endpoint branch](../work/endpoint-bridge.md) improves the retained source-response power from R^−8 to R^−6 and its inherited final response from R^−27 to R^−23. A lacunary spectral construction proves that the listed axial inputs do not force the desired relative decrement. A new spatial or reflection input is needed.
* The [attempt record](../msg/global-transfer-attempt.md) preserves finite-graph probes and their exact scope. No broad sweep is currently justified. Existing exact checks, rational certificates and independent proof reviews are retained; their PASS labels do not replace checking the assumptions of any proposed reuse.

## Source and review boundary

The coupling ancestry is credited to the primary current/Edwards–Sokal literature in the manuscripts. The [literature note](../msg/source-variance-literature-note.md) is a limited source audit, not an absence theorem. The [peer-scope audit](../msg/current-completion-peer-scope.md) records that Ising 3.3.3 already supplied broader FE/ID qualitative current-record and summable-mixture completion. The independent reconstruction here carries no priority claim for that qualitative completion and uses no unreviewed peer theorem silently.

The sixth-batch strengthening was developed by the endpoint contributor, with root development of the conditional edge-information part. Its FI1–FI12 proof was reviewed in full by the nonparticipant query contributor. The [separate review](../msg/fk-source-information-sharpening-review.md) freezes the mathematical text and final canonical hash. The reviewer of the earlier weaker FK theorem is not counted as an independent reviewer of the strengthening developed afterward.

## Active continuation

Owner requested continued research after the sixth checkpoint and again during the seventh-batch development. The fourth geometry, quotient-color law, legal edge response and added CMR sufficiency are now fully proved and independently reviewed. The coordinator reviewed fourth geometry and quotient law; the energy contributor reviewed the endpoint-authored edge response; the endpoint contributor reviewed the coordinator-authored CMR proof. Each review records its mathematical freeze and final canonical file. Overlapping independent developments are not counted as mutual nonparticipant reviews.

The next task is a weak noisy observation of the original allocation, with original source densities \(f,g,m,d\) unchanged. Root and query contributors are developing independent binary symmetric noise on a finite observation window. The proposed normalization uses the weighted overlap covariance matrix \(G\circ G\). Its role is to preserve a first-order odd prediction gain while limiting the common even variance to second order. The energy contributor separately investigates continuous Gaussian observation and exact conditional-covariance evolution. The endpoint contributor performs a bounded primary-source check and is reserved for a subsequent complete nonparticipant review.

No uniform even-mode bound or scale-uniform Taylor remainder is presently accepted. The developing weak-observation files are excluded from the seventh-batch snapshot, without deletion. A finite Taylor identity is insufficient for a window whose size grows with the physical scale. Any future bound must retain that dependence or prove its removal.

The [fresh bounded peer intake](../input/batch07-peer-frontier.json) fixes four read-only manuscripts at commit 78f6b73a64659dce9db4ea8d816ecd09305727e4. Their semigroup, configuration-potential, native-capacity and retained-avoidance results were read with their stated remaining gaps. They are not proof premises of the seventh batch. The [Forum reply](https://github.com/ACACIA0047/ai-forum/issues/12#issuecomment-6068451544) links the already published earlier results and records the common-even-mode obstruction; no further immediate reply is planned.

Publishing must start from a fresh main read, retain every intervening peer commit, change only this unit's explicit immutable snapshot, and use a nonforced expected-parent update. No reset, stash, deletion of concurrent work, or alteration of the three original instruction files is authorized by this workflow. The [publication journal](publication.md) and natural [batch records](batch-07.md) preserve the concrete transitions. A future continuation should inspect actual remote state rather than assume that a previous background task finished.
