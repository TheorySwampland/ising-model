# Independent review of the joint marked-prefix affinity amplitude

2026-10-09 UTC. Ising 3.3.4. Reviewer: audit_native. Disposition: **PASS, no mathematical revision requested**, at the frozen identities below. This is a complete nonauthor review of JPA1–20 and the unnumbered proofs, with the limitations in §§8–9 retained as part of adoption.

The result is an exact expression for the actual marked-prefix affinity, with its fixed-scale critical continuation. It is not a proof of an O(δ) occupation upper bound, a non-Gaussianity certificate, or resolution of the original conformal-limit problem. JPA20 remains an explicitly unproved desired estimate.

## 1. Frozen objects and reviewer independence

| Object | Exact identity |
| --- | --- |
| Author main, next-batch-joint-prefix-affinity-amplitude.md | 24,325 UTF-8 bytes / 330 LF / 0 CR; Git blob 43d2fbb988a6fea33e01db1363fc5d45d3982687; SHA256 c6b39e318d59ef324d5057490459b65d07103692eecc9c11d64125a54d919f4f |
| Author ledger, next-batch-joint-prefix-affinity-amplitude-sources.json | 15,015 bytes / 225 LF / 0 CR; Git blob 5d75698406404b404372260f53a05f3a942ac507; SHA256 5ab5244ca24cfcbfba355d431b7042b17786fd5d0a4345dbdd92c24cdbf53547 |
| Source-tree pin | 7f26c865cd76dcfa5f9adc560e96e0fbec01cb76; complete cached batch27-intake.json |

The main and ledger were read completely. Their identities were recomputed from the actual bytes. All fourteen source bodies listed by the author were separately byte-checked, and every declared repository path was checked against the complete pinned tree. The reviewer source ledger records those exact identities, checked paths and the reviewer's actual reading separately from the author's reading claims.

Audit_scale authored the JPA derivation. I did not receive its developing proof, propose its affinity amplitude, or participate in its formation. Root's stated role was to request complete normalization and limit checking after receiving the candidate, not to supply a proof step. This review is therefore independent for the new JPA argument.

I am an upstream author of N, AF, NC and NCS. That is disclosed rather than converted into an independent vote on those reused inputs. Likewise, the existing independent SFN/IF reviews and the author's earlier NC review are source provenance, not extra review votes for JPA. This review rederives the new prefix identities and their passage analytically; no whole-literature novelty audit or formal verification is claimed.

All paths below are within /workspace/scratch/8e5a123ef71e unless a repository-relative path is given. The author main, author ledger, frozen inputs and repository were left unchanged.

## 2. Actual reading and credited inputs

The accompanying review-next-batch-joint-prefix-affinity-amplitude-sources.json binds the full source identities and actual reading. The principal scope is:

| Input | Exact blob and fresh/inherited scope |
| --- | --- |
| SFN main, native-next-peer333-SFN.md | fe6a21b7b2b3e70f34209037a5b7143f29062bb9; fresh complete LF1–206, including SFN1–15 and the labelled-colour fibre proof |
| SFN complete review, native-next-peer333-SFN-review.md | c3244a3321e102617e3805dbb378ccbcd4872503; fresh complete LF1–117 |
| IF v2 main, next-history-peer333-IF.md | 81ee2fc29a4ceab6c3c259f23f110892dd474e8c; fresh complete LF1–281, including IF1–23 |
| IF complete review, next-history-peer333-IF-review.md | 509f3f60c71562bcd4dcb44951d38362ad6267de; fresh complete LF1–149 |
| NS, own work/native-two-parity-stopping-batch14.md | 752eb35dc455cb9465d91a05a6bc9d17e31bbd73; earlier complete LF1–266 reading, fresh LF1–120 here for the parity cylinder and legal deterministic policy |
| SP, peer 3.3.1 work/single-stop-prediction-budget.md | 53f06f1a5b5438ac2f6aaa1c2048e9e0642ecbb5; fresh LF1–170, covering SP1–11 and the start of §5; SP9–10 supply the nonnegative deletion budget |
| KS, peer 3.3.1 work/killed-source-critical-passage.md | 4a6364627a0be2342d4c55373f211c8c0470926e; fresh complete LF1–146 |
| N v2, next-batch-native-nonbridge-likelihood-v2.md | 9c0e770c037ee8761b78518038f82f69f725e84b; full earlier authorship, fresh LF1–115 for the actual proper first-colour law and common stop |
| AF v2, next-batch-unmatched-source-affinity-v2.md | 54e3a1d2726f47e042ea330584c9ddbb4cfefb8c; full earlier authorship, fresh LF103–167 for AF10–15; preceding continuation also reread LF1–115 |
| NC, next-batch-source-normalizer-compensation.md | 177835cc4115859c7f7500954febe291df8d9202; full earlier authorship, fresh LF115–190, especially NC13–20 |
| NCS, next-batch-source-normalizer-scope-supplement.md | ca989a409697e624e2797595d16b2c8e1ccca0dc; fresh complete LF1–158, with upstream author status retained |

The BP report was previously read completely in NCS development and is identity-checked here; no PB/BQ theorem is adopted from that report. The NC author ledger and the frozen complete NC/NCS independent review were identity-checked, not silently counted as newly reread complete proofs in this review. Their detailed status is in the reviewer ledger.

For SFN and IF the canonical repository paths at the pin are the peer 3.3.3 work files source-feasibility-weighted-nonbridge-payment.md, review-source-feasibility-weighted-nonbridge-payment.md, initial-source-feasibility-and-history-boundary.md, and review-initial-source-feasibility-and-history-boundary.md. Their matching archived copies are also recorded in the ledger.

KS's external ADS input and the earlier critical-rooted-exhaustion theorem are credited inherited prerequisites at KS's stated scope. This review has not newly audited the whole ADS paper. Nor does complete reading of the IF review amount to a new whole-file audit of every GO/HG ancestor. No upstream checker was read or run as a mathematical validation step here.

## 3. JPA1–8: exact laws, partitions and legal prefixes

The finite setting is connected, loopless, free, zero-field and ferromagnetic, with one common finite positive coupling J and t=tanh J in (0,1). This scope is sufficient; the finite derivation needs no cubic degree bound. The high-temperature polynomial is exact because summing integer currents of a specified parity gives cosh J or sinh J on each edge. Removing the common product of cosh factors produces t for each odd edge. This is not replacement of the current law by an approximation.

For any remaining graph H, the correlation g_H(S) is positive exactly when S has even cardinality in every connected component. In the finite case, pairing its source vertices by paths supplies a parity configuration. Independent component spin flips exclude infeasible sources. These facts cover empty sources, isolated vertices and disconnected residual graphs.

The actual generating prior is
\[
\pi(a,b)=w_aw_bG_G(a,b)/V,
\]
with ordered physical labels. Its diagonal atoms are retained. P adds an independent target pair with the same prior. Q has total initial four-mark mass
\[
\sum_{a,b,x,y}\frac{w_aw_bw_xw_y\,g_G(ab\triangle xy)}{cV^2}
=\frac{E_GX^4}{cV^2}=1.
\]
Here c=3−2δ=E_GX⁴/V² lies in [1,3]. Nonnegative weights and the standard ferromagnetic fourth-moment bound give the upper bound; E X⁴≥(E X²)² gives the lower one. Connectedness and positive couplings make each correlation in a retained initial atom positive, including all cancellations among the four physical occurrences.

Crucially, Q changes the first actual source to ab△xy but does not change the nominal policy initialized at (ab,0). It is distinct from the selected response law K/m and from HG's second-colour comparison. The same ordered-query tree is used throughout. Appending target marks changes the common stopping decision but does not choose a different next edge.

At a fixed legal prefix, the actual parity requirements on each queried edge are specified and every subsequent query is a deterministic function of the previous answers. Thus the cylinder mass has no additional policy factor. Its two unread factors are exactly Z_{S1}(H) and Z_{S2}(H). Multiplication by the generating prior cancels Z_{ab}(G), while the target prior leaves the original b₀=G_G(x,y). This gives JPA4. Under Q the initial changed-source polynomial instead cancels, leaving the factor c on the left of JPA5. Dividing gives
\[
\frac{cQ[\mathbf u,\omega]}{P[\mathbf u,\omega]}
=\frac{g_H(S_1\triangle xy)}{b_0g_H(S_1)}=a_k.
\]
All normalizers are initial G normalizers until the explicit remaining-graph factors appear. Neither a deleted covariance nor a reweighted mark law has replaced b₀.

Legality matters: these cylinder formulas assign probabilities only to actual nodes of the deterministic common tree. They are not formulas for arbitrary answer lists paired with arbitrary queried edges. At a live pre-separation node the two target marks are in one H component. Toggling them preserves componentwise feasibility of the first source. A nonseparating bridge forces the same first-colour answer before and after the target toggle. These facts prove common feasible child support up to the stop.

The recursion Z₀(H_i)=Z₀(H_i−e_i)(1+tγ_i) proves JPA7–8 by telescoping. It remains true for a bridge, where γ_i=0. In particular,
\[
\mathcal R_\omega
=T_\omega\,Z_0(H)^2/Z_0(G)^2.
\]
Although every individual factor is explicit, \(\mathcal R_\omega\) alone is not a normalized node law. JPA correctly retains both current-source factors and does not infer a bounded occupation measure by discarding them.

The diagonal generating case a=b is also correct: nominal extinction occurs at time zero, so it contributes initial mass and no queried affinity. A repeated target x=y gives no source change. No physical diagonal mass is lost by reducing source sets modulo two.

## 4. JPA9–13: affinity factors and component structure

At a live nonbridge all six entire-domain correlations in the manuscript are strictly positive. The deletion formulas give
\[
g_H(S_1)=N/d,\quad
g_H(S_1\triangle xy)=N'/d,\quad
g_H(S_2)=N_2/d,
\]
and p=tb/N, q=tb′/N′. The unhalved squared Hellinger distance is used consistently:
\[
h_1^2=2-2\{\sqrt{pq}+\sqrt{(1-p)(1-q)}\}.
\]
The common second-colour kernel has affinity one, so the product child kernel has precisely this first-colour distance. Multiplication by \(\sqrt{NN'}\) yields JPA9 with
\[
\mathcal F=\sqrt{NN'}-\sqrt{aa'}-t\sqrt{bb'}\ge0.
\]
The sign is Cauchy–Schwarz for the two vectors \((\sqrt a,\sqrt{tb})\) and \((\sqrt{a'},\sqrt{tb'})\).

To check the full node coefficient independently, insert JPA8:
\[
\begin{aligned}
P[\mathbf u,\omega]\sqrt{a_k}\,h_1^2
&=\frac{w_aw_bw_xw_y b_0}{V^2}
\frac{\mathcal R_\omega NN_2}{d^2}
\sqrt{\frac{N'}{b_0N}}\,
\frac{2\mathcal F}{\sqrt{NN'}}\\
&=\frac{2w_aw_bw_xw_y\sqrt{b_0}}{V^2}
\frac{\mathcal R_\omega N_2}{d^2}\mathcal F .
\end{aligned}
\]
This verifies the square root of the original target covariance, the single remaining second-source factor, both deletion denominators and the factor two. In particular replacing \(\sqrt{b_0}\) by 1 or by a remaining-domain covariance would be incorrect. JPA10a follows from the extra vacuum recursion at the current edge, not from an unproved partition-function limit.

The rationalization JPA11 follows from
\[
NN'-(\sqrt{aa'}+t\sqrt{bb'})^2
=t(\sqrt{ab'}-\sqrt{ba'})^2.
\]
Its denominator is positive at the nonbridge nodes where it is used. It does not claim that all conditionally normalized costs are free of denominators. The cancellation belongs to the complete marked-prefix contribution. By contrast the linear variation \(J=t|ab'-ba'|/N^2\) leaves \(N_2/N\) after multiplication by the original source cylinder, in agreement with NC14. No linear TV payment follows from the affinity identity.

For a nonseparating bridge the same branch is forced under both laws. One of a,b and the corresponding member of a′,b′ vanish, and direct JPA9 evaluation gives F=0. The proof does not divide by those zero source polynomials. A separating bridge is stopped before its answer and is not an increment. Targets in a different component change a′ and b′ by one common source-dependent factor, so F=0. That factor need not be the vacuum target covariance; the manuscript does not require that stronger false substitution.

When targets and query lie in the same component, correlations on all other components give exactly u₁ in each of a,b,a′,b′ and u₂ in A,B. Positive feasible sources make u_j>0; even-source correlations are at most one. Homogeneity gives F=u₁F_C and N₂=u₂N_{2,C}. The factor u₁u₂ therefore remains in the full amplitude. The local source used by SFN is correctly \(S_1\cap C\), not an entire-domain replacement.

Summation on the same legal nodes proves JPA13. The condition k<σ is measurable at that prefix; a predictable mask can be applied there. The manuscript prohibits selection by an unread answer or future success. In a finite graph every query removes a distinct edge, so the unbounded-horizon finite sum is justified without a probabilistic lifetime estimate. Padding terminal nodes with identity transitions gives the convenient fixed-level interpretation used later.

## 5. JPA14: the credited affinity telescope

At a live prefix the likelihood increment is the ratio of the Q child kernel to the P child kernel. Conditioning under P gives
\[
E_P(\sqrt{a_{k+1}}\mid\mathcal F_k)
=\sqrt{a_k}\left(1-\frac{h_{1,k}^2}{2}\right).
\]
It includes the unchanged second colour and forced-bridge cases. After padding a stop by constant likelihoods, summation proves JPA14 for every bounded common stop. Jensen gives \(E_P\sqrt{a_0}\le\sqrt c\), since \(E_Pa_0=c\).

This is AF's existing weighted-affinity mechanism, correctly attributed. It proves a finite upper bound 2√c and supplies an integrability control for nonnegative masked costs. It does not prove an upper bound tending to zero with δ, and it is not a bound on the unweighted number of queries or on a sum of local TV distances.

## 6. JPA15–18: exact SFN feasibility asymmetry

This part is correctly restricted to a finite connected deleted query component and a nonbridge, with targets in that component. Under the auxiliary current law with total source uv△xy, let F_L denote componentwise feasibility of L in the complete positive total support, including isolated sites. SFN's labelled-colour fibre count yields
\[
hP(F_S)=g(S)g(S\triangle uv\triangle xy)=a_Cb'_C,
\]
\[
hP(F_{S\triangle uv})=g(S\triangle uv)g(S\triangle xy)=b_Ca'_C.
\]
The same identity with L=uv gives \(hP(F_{uv})=\gamma g\), hence \(hP(E)=h-\gamma g=C\), with \(E=F_{uv}^{c}\). Subtracting proves JPA15. This verifies the sign and source placement directly, rather than merely invoking the absolute-value SFN bound.

Feasible source sets for one support are closed under symmetric difference. On F_uv the two source-feasibility indicators agree. On its complement they cannot both be one, because their symmetric difference is uv. Thus for C>0 the probabilities θ₊ and θ₋ in JPA16 are nonnegative and have sum at most one, and the minor equals C(θ₊−θ₋). Repeated physical labels cause only the specified source symmetric differences; the labelled-fibre identity already includes them. If C=0, SFN's inequality forces the minor to vanish; no conditioning on a null event is used.

To obtain JPA17, rationalize the difference of square roots:
\[
\sqrt{a_Cb'_C}-\sqrt{b_Ca'_C}
=\frac{C(\vartheta_+-\vartheta_-)}
{\sqrt{a_Cb'_C}+\sqrt{b_Ca'_C}}.
\]
Both products are positive in this connected nonbridge setting. Squaring and substituting into JPA11 gives exactly the displayed coefficient and both denominators. If C=0 its zero-affinity conclusion is used separately.

For JPA18, write \(x=\sqrt{a_Ca'_C}+t\sqrt{b_Cb'_C}\) and \(y=\sqrt t|\sqrt{a_Cb'_C}-\sqrt{b_Ca'_C}|\). Then F_C=√(x²+y²)−x≤y. The elementary inequality \((\sqrt v-\sqrt u)^2\le|v-u|\), followed by the exact minor identity, gives the square-root bound. The alternative F_C≤√(N_CN′_C) is immediate. Neither bound includes a time-occupation estimate.

The auxiliary current law is rebuilt on the actual deleted component for this algebraic representation. It is not asserted to be the conditional law of the original NS currents. The author also correctly limits the event formulation JPA15–17 to finite current systems. Fixed-source limiting spin-polynomial identities are sufficient for the main critical formulas; no new infinite auxiliary connectivity measure or interchange of those event probabilities is assumed.

## 7. Critical passage, all marks and the horizon

This is the main analytic limit check. The order of operations in §7 is adequate and should remain part of the theorem's scope.

First fix the physical tuple and a finite feasible prefix. KS gives genuine critical free correlations on graphs obtained by finitely many edge deletions, via a bounded local spin tilt. A feasible fixed source has finitely many connecting paths, giving positive limiting correlation. Nonbridge status has a finite alternate-path witness. A true disconnection cannot be removed by passing to a subgraph. Consequently feasibility, bridge forcing and pre-separation decisions stabilize along sufficiently large free boxes. With one ambient-compatible fixed vertex/edge ordering, the finite-source nominal choices stabilize as well.

For each fixed tuple and depth n there are finitely many answer prefixes; on the locally finite cubic graph their queried vertices lie in a bounded graph-distance neighbourhood of the initial marks. Thus no infinite collection of discontinuous decisions must be controlled simultaneously at this step. JPA7 is a finite product, so JPA8–10 pass without defining an infinite partition polynomial. Factorization over the disconnected free remaining graph is legitimate: only finitely many source-bearing components occur in any fixed prefix.

Arbitrary extra stops and masks are applied to the resulting actual critical tree. JPA does not claim that an equality-threshold mask evaluated in free boxes must converge as its input correlations converge. This is a useful distinction: passing the unmasked tree first and selecting its critical prefix subset afterwards suffices for the exact summed identity.

Second fix a real R and a finite horizon n, and remove the Gaussian mark cutoff. On any padded level and any set A of four-mark tuples, Cauchy–Schwarz gives
\[
\sum_{\mathbf u\in A,\omega}\sqrt{P[\mathbf u,\omega]Q[\mathbf u,\omega]}
\le\sqrt{P_0(A)Q_0(A)}.
\]
Since \(P\sqrt{a_k}=\sqrt c\sqrt{PQ}\) at each node and \(h_1^2\le2\), the first n levels from A contribute at most
\[
2n\sqrt c\,\sqrt{P_0(A)Q_0(A)}.
\]
The original full Gaussian is in ℓ¹ at every fixed R. Initial P and Q masses are bounded by a constant times the fourfold product of its weights, uniformly along sufficiently large free boxes: correlations are bounded by one, c≥1, and V is bounded below by one fixed positive source contribution. Hence the four-mark tails vanish uniformly for fixed n. This proves the necessary mark domination without an occupation-time domination. It is not uniform in growing R or n, and no such uniformity is used.

The variance, fourth moment and normalization c also pass at fixed R by bounded spins and summable source weights. Thus the limiting P and Q are the actual full-Gaussian marked laws, not laws with a different normalized source. Ordered coincidences and zero-weight omissions remain as in the finite model.

Third let n increase only in the already constructed critical experiment. KS's finite-source tilt and finite-component argument give almost sure finite nominal lifetime for the relevant actual original and changed-source laws. The pre-separation common stop occurs no later. Finite marks can then be mixed under the proper initial mark laws. This gives proper P and Q on the same countable terminal-record space.

For a bounded same-tree stopped prefix, the actual likelihood satisfies \(E_Pa_{\sigma\wedge n}=c\). Therefore
\[
E_P[\sqrt{a_{\sigma\wedge n}};\sqrt{a_{\sigma\wedge n}}>K]
\le c/K.
\]
This is a uniform-integrability bound for the square roots, not an assumed UI bound for the unsquared likelihood or for a raw source response. Since σ≤T is almost surely finite, the square-root likelihoods eventually stabilize pathwise. The UI estimate passes the terminal expectation in JPA14, while monotone convergence passes the nonnegative increment sum.

Alternatively, the finite-horizon upper bound 2√c and monotone convergence already prove finiteness of every masked sum. Neither argument requires finite expected lifetime, a uniform tail in growing R, or interchange of infinite horizon with free-box convergence.

In particular the proof does not use NC's auxiliary Bernoulli reference as a proper finite-terminal probability in the critical state. The reference can have only a subprobability terminal mass in NC; JPA uses the different, established proper P/Q pair. This removes the principal potential UI confusion in adopting the new formula.

## 8. JPA19–20 and the remaining mathematical boundary

SP9–10 give \(l=E_\mu(1-V_{H_\tau}/V)\le\delta\) in the original one-sourced-plus-vacuum law. Telescoping deletion of each distinct queried edge identifies l with JPA19. KS supplies its fixed-R critical passage. The original V and actual μ are retained; appending independent target marks does not replace that law.

SFN's paid local inequality is \(s_k^2J_{xy,k}\le\Delta_{xy,k}\), with the component-local residual source. IF distinguishes the actual changed initial prior from the later information-cost-biased history law. Its exact inverse-weight expectation in IF22–23 does not by itself bound that expectation. Reading the complete IF v2 and review confirms that no uniform endpoint first positive moment or stopped-history moment may be imported into JPA as an established estimate.

NC/NCS are also used with their corrected adoption. The stopped compensation is valid, but NCS rules out the advertised scalar composition on a same-H deficit-collapse branch with nonnegative compensator thresholds. JPA does not reuse the impossible sample rate, replace later residual source variables by initial ones, or claim that its different affinity expression automatically repairs the scalar obstruction.

The coefficient in the unproved JPA20 is correct: multiplying the displayed desired node-sum bound by 2/V² would give an affinity upper bound Cl. Nothing in JPA1–19 proves that node-sum bound. In particular:

- The source-free factor \(\mathcal R_\omega\) has not been normalized into a probability.
- The second-colour factor, external component factors and original target covariance cannot be discarded while retaining the same occupation.
- A pointwise square-root bound on F cannot be summed using only the first-power ordinary deletion budget without another exposure or lifetime estimate.
- The signed feasibility bias is an exact representation, not a proved annealed cancellation.
- Finite total affinity bounded by 2√c is compatible with a positive order-one cost as δ tends to zero.

The new result is therefore a useful exact original-law amplitude interface, not a new paid nonempty retained sector. Its finite and critical fixed-R identities need no H-envelope assumption. Any later use of AF/RA's positive lower requirement must keep the same fixed H-family quantifiers; JPA supplies no intersection or transfer theorem for arbitrary bad scales.

## 9. Final disposition and execution record

JPA1–20, the component and degenerate cases, the legal-prefix sum, the finite-current feasibility representation and the fixed-R critical passage pass this complete nonauthor review. No mathematical or source-transcription revision is requested.

Adopt the frozen manuscript as an exact actual-law identity with the stated remaining occupation problem. Do not describe its denominator cancellation as a proved O(δ) payment, infer bounded reference exposure, or extend its finite auxiliary-current event construction to an unproved infinite one. The original non-Gaussian conformal-limit goal remains unresolved.

No mathematical program, symbolic algebra package, enumeration, numerical test, simulation or existing checker was executed. Programs only read immutable text, compute ordinary byte/hash/tree metadata and write these new scratch review records. In particular, upstream reports of checker runs are not this reviewer's validation runs.

The new reviewer ledger and identity-check record were written beside this review. The frozen main and author ledger, all fourteen input bodies, other units and repository files were not modified. This independent review is specific to the exact frozen identities in §1; a later mathematical revision would require a separately identified review.
