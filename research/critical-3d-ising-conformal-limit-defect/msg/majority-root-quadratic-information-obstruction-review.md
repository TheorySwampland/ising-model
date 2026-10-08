# Independent root-information obstruction review

Review date: 2026-10-08. **Pass:** the complete frozen [root-information obstruction source](majority-root-quadratic-information-obstruction.md), equations (1)–(27) and all intervening prose, is correct within its stated scope. No correction was required. The counterexample disproves the proposed general inference from squared pair increments, finite energy, and the listed partition/FKG properties. It does not settle the actual critical pair-Ising plane problem or contradict either accepted physical transport theorem.

## Independence and audited source

Lacia first encountered this new proof as a fresh nonparticipating reviewer after the source was saved and frozen. The majority-information subagent and coordinating lattice-response author developed the result; the research lead's scope discussion is also development participation, not independent review. Lacia did not contribute to those discussions, formulas, examples, or proofs. The prior weighted-plane review is a separate task and is not used as validation of this new argument.

The complete actual source was read at SHA-256:

    06269d67a8a7b229f88481852b3a928c89e3d36248f9d9207647c16cc4ad5ba8

The accepted interfaces used were the [physical color-transport theorem](../work/homogeneous-physical-color-transport.md), specifically its independent conditional color laws, fair-root construction, and factor-two convention for physical mismatches; the [weighted whole-plane theorem](../work/weighted-whole-plane-transport.md), specifically its weights and explicit exclusion of an absolute-continuity or unweighted-entropy consequence; and the accepted [ferromagnetic fourth-cumulant sign](../work/signed-energy-product.md#fourth-cumulant-and-current-phase). These interfaces were checked at the scope needed here. The finite probability identities, counterexample, singularity proof, and full-graph interpolation were reconstructed directly from the new source.

Only this new review file was written. No source, old proof, canonical theorem, navigation, peer, or other-unit file was edited. No commit, numerical experiment, old proof execution, or verifier rerun was performed.

## Root likelihood and posterior information

**(1)–(3) pass.** A partition with \(k\) blocks has exactly \(2^k\) block-constant sign assignments, so \(q_\pi\) is normalized. When \(\pi\preceq\rho\), the support of \(q_\rho\) is contained in that of \(q_\pi\), and the ratio on the upper support is \(2^{k(\pi)-k(\rho)}\). There are \(2^{k(\rho)}\) such assignments, giving \(q_\pi(C_\rho)=2^{-m}\). Thus the joint Radon–Nikodym derivative and its quenched normalizer are exact, with joint absolute continuity in the stated direction.

**(4)–(5) pass.** Marginalizing that joint derivative requires conditioning on the observed sign vector under the lower joint law. The posterior of a random lower partition is weighted by \(q_\pi(x)\); replacing it by the unconditional partition-pair law would generally change the likelihood. Under the upper joint law, the log derivative equals \(m\log2\), while the partition-pair marginal remains \(\Gamma\). The relative-entropy chain rule therefore gives exactly the displayed marginal entropy plus the upper-average posterior entropy. All quantities are finite in this finite setting, and the posterior term has the subtracted sign. The upper bound is on \(D(Q\Vert P)\). For a deterministic nontrivial merger, the reverse direction charges forbidden upper configurations and is infinite, as the prose states.

**(6) passes.** For each sign vector, Cauchy–Schwarz gives

\[
\sqrt{\mathbb E_\Gamma q_\pi(x)\,\mathbb E_\Gamma q_\rho(x)}
\ge\mathbb E_\Gamma\sqrt{q_\pi(x)q_\rho(x)}.
\]

Summing gives the affinity inequality in the stated direction. The fixed-partition affinity is \(2^{k(\rho)}2^{-[k(\pi)+k(\rho)]/2}=2^{-m/2}\).

**(7) passes.** When the lower partition is fixed, its \(n\) root signs are independent of the random upper partition. The overlap event is exactly the constant-sign event for the join \(\rho\vee\rho'\), whose lower probability is \(2^{-m(\rho\vee\rho')}\). Expanding the square of the annealed likelihood yields the displayed exponent and then subtracts one. This calculation depends on an overlap of equality constraints, not solely on their individual pair marginals. The source does not apply the unconditional averaging formula to a random lower partition.

## Rare coherent merger

**(8)–(9) pass.** The merged law is \(P_b\) conditioned on the all-equal event \(C\), whose probability is \(a=2^{1-b}\). Mixing it with \(P_b\) gives the two likelihood values \(1-p+p/a\) and \(1-p\), and upper event probability \(q=a+(1-a)p\). Computing the two relative entropies on these two events gives the first two lines of (9). Their sum is

\[
(q-a)\log\frac{1-p+p/a}{1-p}
=p(1-a)\log\frac{1-p+p/a}{1-p},
\]

and the centered likelihood is \(p(\mathbf1_C/a-1)\), giving \(\chi^2=p^2(a^{-1}-1)\). The condition \(p<1\) keeps both likelihood values positive. For \(b=2\), the likelihood is \(1+px_1x_2\); both directional entropies have leading term \(p^2/2\) and remainder \(O(p^4)\), while the lost-root upper bound is \(p\log2\).

**(10) passes.** Expanding \(\prod_{i=2}^b(1+x_1x_i)\) produces each even subset of the \(b\) labels exactly once. The product vanishes off \(C\) and equals \(2^{b-1}\) on \(C\). Thus every nonconstant even Fourier coefficient of the likelihood is \(p\), and orthogonality yields the same chi-square formula. The number of such coefficients is \(2^{b-1}-1\), whereas the pair coefficients account for only \(\binom b2\) of them. This supplies the claimed distinction between pair information and coherent higher-order constraints.

## Normalized dyadic model

**(11)–(13) pass.** There are \(2^{k-1}\) independent blocks of \(k+1\) labels, and \(p_k=2^{-k}\) equals each lower all-equal probability. Substitution into (8) gives the normalized likelihood \(1-p_k+\mathbf1_C\); its expectation under the lower block law is one. The countable product construction defines the complete laws without asserting an infinite likelihood ratio between them.

Every individual mean vanishes. A distinct pair in one block has correlation increment \(p_k\), and independence with zero means gives zero response across blocks. Therefore

\[
\sum_{\{u,v\}}(\Delta G_{uv})^2
=\frac14\sum_{k\ge1}k(k+1)2^{-k}
=\frac14(6+2)=2.
\]

The sum is over unordered distinct pairs; diagonal correlations are unchanged. The block covariance matrix is \((1-p_k)I+p_k\mathbf1\mathbf1^{\mathsf T}\), with eigenvalues \(1-p_k\) and \(1+kp_k\). Since \(p_k\le1/2\) and \(kp_k\le1/2\), the claimed interval \([1/2,3/2]\) is correct. The countable direct sum is bounded and invertible, and the squared Hilbert–Schmidt norm of its difference from the independent covariance is \(2\cdot2=4\). These are covariance properties; they do not identify the laws as Gaussian.

**(14) passes.** A spin flip either leaves the all-equal status unchanged or switches between the two likelihood levels. The maximum ratio is \((2-p_k)/(1-p_k)\le3\), with reciprocal lower bound. Other independent block factors cancel. The conditional one-spin odds bound therefore holds given all other spins, and summing paired positive probabilities preserves the same bound after marginalization.

**(15) passes, including the hyperedge opening probability.** The displayed exponential factor has the two correct likelihood values. Its coupling satisfies \(J_k\in[\log2,\log3]\). The indicator of the bottom and top Boolean configurations is supermodular: if neither input is extremal its right side is zero, and if either is extremal the inputs are comparable and the lattice inequality is an equality. Positive multiples and sums preserve this property, proving the finite-product FKG lattice condition.

For the fair-root representation, write \(v=e^{J_k}-1=1/(1-p_k)\). The open hyperedge contributes \(vP(C)=vp_k\) relative to the closed contribution one, so its normalized opening probability is

\[
\frac{vp_k}{1+vp_k}=p_k.
\]

This checks the random-partition normalization directly. The interaction is an equality hyperedge of unbounded order, not a nearest-neighbor or pair-Ising interaction.

## Entropy growth and direct singularity

**(16)–(18) pass.** Setting \(a=p\) gives upper all-equal probability \(p(2-p)\), with complementary probability \((1-p)^2\), and produces all four formulas in (16). Taylor expansion at zero gives the four coefficients in (17): \(2\log2-1\), \(1-\log2\), \(\log2\), and \(3/2-\sqrt2\). They are positive. The remainders are \(O(p^2)\) on the dyadic range. Since every scale has total merger probability \(2^{k-1}p_k=1/2\), while \(\sum_k2^{k-1}p_k^2<\infty\), additivity gives the three linear entropy asymptotics with bounded total error. Consequently the finite-observation entropies diverge while their squared pair budgets remain bounded by two; the finite odds bound cannot furnish the proposed universal quadratic entropy bound.

**(19)–(21) pass.** The identity \(1-\mathbb E_P\sqrt L=\frac12\mathbb E_P(\sqrt L-1)^2\) uses the exact normalization \(\mathbb E_PL=1\). On the all-equal event, \(2-p\ge3/2\), yielding the stated positive constant \(c_*\) and the lower affinity defect \(c_*p\). Product affinity and \(1-u\le e^{-u}\) then give \(A_K\le e^{-c_*K/2}\), which is summable.

For \(E_K=\{L_K\ge1\}\), the inequalities \(1\le\sqrt{L_K}\) on \(E_K\) and \(L_K\le\sqrt{L_K}\) on its complement give exactly \(P(E_K)\le A_K\) and \(Q(E_K^c)\le A_K\). These are finite-cylinder likelihood calculations. Applying the first Borel–Cantelli lemma separately under the two complete product laws yields a measurable event of eventual occurrence with \(P\)-probability zero and \(Q\)-probability one. The claimed mutual singularity is therefore proved directly, without assuming a global density or invoking an infinite-product equivalence theorem.

**(22) and its surrounding claims pass.** Keeping the lower all-equal probability \(p_k\) fixed and reducing only the merger probability to \(\theta p_k\) gives likelihood \(1-\theta p_k+\theta\mathbf1_C\). Pair responses scale by \(\theta\), so the squared budget becomes \(2\theta^2\). The flip ratio increases with \(p_k\) and reaches \((2+\theta)/(2-\theta)\) at \(p_k=1/2\). The affinity expansion has coefficient \(1+\theta/2-\sqrt{1+\theta}>0\) for each fixed \(\theta>0\). Its higher-order contributions sum to a bounded error over scales, so affinity still decays exponentially in the scale cutoff and the same singularity proof applies. No uniform limit as \(\theta\downarrow0\) is needed for that assertion.

## Exact majority cost

**(23) passes.** The accepted physical convention charges two spin mismatches per changed common color sign, giving \(c_b=b-\mathbb E|S_b|\). Exchangeability gives \(\mathbb E|S_b|=b\,\mathbb E[\varepsilon_1\operatorname{sgn}(S_b)]\). Conditional on the other \(b-1\) signs, the latter expectation is one if their sum is zero, one half if their sum is \(1\) or \(-1\), and zero otherwise. The relevant central binomial probability in either parity is precisely \(2^{1-b}\binom{b-1}{\lfloor(b-1)/2\rfloor}\). The tie convention is compatible with the independent fair tie root because a tied sum contributes zero to the cost identity. Single-sign Hamming cost is half the displayed physical cost.

**(24) passes.** Expected root loss per merged scale-\(k\) block is \(k\), and the total merger factor per scale is \(1/2\). Summing gives \(K(K+1)/4\). The majority cost is \(\frac12\sum_{k\le K}c_{k+1}\), with leading contribution \(K(K+3)/4\) and subtraction at most \(\frac12\sum_{k\le K}\sqrt{k+1}=O(K^{3/2})\). The stated \(K^2/4+O(K^{3/2})\) follows. The unordered merger-pair sum is \(\frac12\sum_{k\le K}\binom{k+1}{2}=K(K+1)(K+2)/12\). Thus the cubic, quadratic, and linear growth comparisons are consistent and refer to different quantities; none asserts finite complete-observation entropy.

## Sparse physical embedding

The scale intervals at \(x_k=\lceil e^{4k^2}\rceil\) are disjoint and have sufficient room for their \(2^{k-1}(k+1)\) labels. All selected sites lie at depth zero. The blockwise majority coupling preserves the independent fair lower signs and the exact upper mixture: on a merger its upper sign is fair by sign reversal with fair ties, and different blocks use independent randomness. All unselected \(\sigma\) coordinates are identically coupled.

The common independent fair \(\alpha\) variables give \(\tau^i=\alpha\sigma^i\). Conditional on each full endpoint \(\sigma\) configuration, its \(\tau\) field is a product of fair signs, so each physical marginal is its stated \(\sigma\) law times an independent fair \(\tau\) law. Its finite odds bound and FKG property are therefore preserved. The allocations equal the same \(\alpha\) everywhere. Any differing \(\sigma\) also changes its corresponding \(\tau\), giving expected physical cost \(p_kc_{k+1}\) per block. The singularity event survives unchanged as a measurable event of the selected \(\sigma\) coordinates.

**(25) passes.** Every scale-\(k\) site has \(1+\log(1+|x|)\ge1+4k^2\). Multiplying the maximum weight on that block by its expected unweighted cost, then summing independent blocks, gives the first bound. Using \(2^{k-1}p_k=1/2\) and \(c_{k+1}\le k+1\) gives the second. Its tail is \(O(k^{1-2p})\), summable for every \(p>1\); the depth exponent is immaterial since all disagreements are at depth zero. The construction of this coupling is independent of both weight parameters.

Every cross-layer two-point function vanishes because of the independent mean-zero \(\alpha_b\), and the \(\tau\) variables have independent fair marginals. Thus only the selected within-block \(\sigma\) pair correlations change, retaining the squared budget of two. Equal allocations and finite costs for all the accepted weights nevertheless coexist with singularity.

The source expressly identifies the missing actual-model hypothesis: after conditioning on the allocation, the artificial \(\sigma\)-hyperedges can involve both allocation colors. The conditional color channels need not be independent, and their interactions are not free pair-Ising interactions. Their vanishing cross-layer response therefore does not contradict the accepted physical response representation. The spatial placement is an embedding of an artificial model, not a claimed realization of the critical twist Gibbs law.

## Actual pair-Ising boundary

The application statement for deterministic color domains is correct: their observed FK trace partitions are ordered, and the normalized root identities apply to those observed roots. For random allocations, a changed observed allocation forces opposite values of the physical product \(\sigma_a\tau_a\); the two quenched physical supports are then disjoint. Ignoring that mismatch would invalidate a root-only likelihood formula for the full physical joint laws. The source restricts its use to the appropriate common-domain color comparison.

**(26) passes.** For four distinct labels in one block, the four-spin moment is \(p_k\) and every pair moment is \(p_k\). The truncated four-point function is therefore \(p_k-3p_k^2>0\) for \(k\ge3\). The accepted zero-field ferromagnetic pair-Ising fourth-cumulant inequality requires a nonpositive value. This rules out identifying the block color law with an actual free ferromagnetic pair-Ising law, despite its fair-root and FKG properties.

**(27) passes as a full-graph result.** Along the ordered interpolation, the incident-coupling bound remains at most \(B\). Conditioning one endpoint of a distinct-vertex interaction edge on all other spins gives \(|G_e|\le\tanh B\), hence \(\operatorname{Var}(\sigma_u\sigma_v)\ge\operatorname{sech}^2B\). Normalized differentiation gives

\[
\frac{d}{ds}G_e(s)
=\sum_f\Delta J_f\operatorname{Cov}_s(\sigma_e,\sigma_f)
\ge\Delta J_e\operatorname{Var}_s(\sigma_e),
\]

by GKS and the nonnegative increments. Integration proves the first inequality. In the full Gibbs likelihood, the two partition-function terms cancel in the Jeffreys sum, yielding exactly \(\sum_e\Delta J_e\Delta G_e\). Since \(\Delta J_e\le\cosh^2B\,\Delta G_e\) and \(\Delta G_e\ge0\), the displayed quadratic upper bound follows with the stated constant and changed-edge index set.

Extending an enlarged induced domain by isolated vertices places both color laws on one finite graph; the changed edges then include the added interaction bonds. Data processing can bound marginal entropy by this full-graph entropy, but does not replace its right side by squared responses only among a remote observed plane's labels. The source retains that distinction and does not claim that the artificial hyperedge example refutes (27).

## Scope and conclusion

All twenty-seven equations and the complete accompanying argument pass. The new obstruction is valid under its explicitly listed general assumptions, including normalized independent fair roots, monotone partition coarsening, FKG, uniform finite energy, and a finite squared pair-connectivity budget. It establishes that those assumptions alone do not control the complete spin entropy or imply absolute continuity.

The result supplies neither a counterexample to the actual critical cubic FK/color construction nor a conclusion about its homogeneous plane entropy, absolute continuity, or transverse telescope. Its positive full-graph pair-Ising bound remains compatible with that open application boundary. No accepted theorem or original physical law was changed. This review covers the frozen source hash above; any later source or canonical revision requires a separate scoped correspondence check.

## Canonical correspondence addendum

Addendum date: 2026-10-08. **Pass:** the complete canonical proof, source provenance and backlink, and exact predecessor pointer correspond to the independently audited manuscript. Lacia remained a nonparticipant in the promotion and read the saved packet only after the author completed and froze it. No mathematical or scope correction was required. Only this addendum was appended, preserving the original 123 review lines.

The actual files read and hashes verified were:

| File | SHA-256 |
| --- | --- |
| [Canonical root-information proof](../work/majority-root-quadratic-information-obstruction.md) | 7bfc141e1592ea6884002d7eb66cc39923709a6fac5058efdc7b23fddd54221b |
| [Source with canonical backlink](majority-root-quadratic-information-obstruction.md) | 33b33235e2529160d08d57b50a6eac298ef3b879508dbf5e250c9a921be5b033 |
| [Weighted-plane predecessor](../work/weighted-whole-plane-transport.md) | 15ff4b3b85a3c4392872f4242b653c0b9541719d2ef72d207aebe68dad8960ca |

The entire canonical file was read, including its twenty-seven equations, every intervening proof, application boundary, and final provenance. Its full body before the provenance heading is byte-identical to the source after exactly two work-directory links are made relative to the canonical destination. Every tag (1)–(27) occurs once and in the same order.

Reverting only the source's final provenance paragraph in memory reconstructs SHA-256 06269d67a8a7b229f88481852b3a928c89e3d36248f9d9207647c16cc4ad5ba8 exactly. This is the independently audited source recorded above. Its promotion diff adds the completed source-review status and canonical backlink, records the pending correspondence check, and updates the description of files changed. It changes no proof text, equation, coefficient, hypothesis, or mathematical scope.

The transferred proof retains the lower-posterior likelihood, lost-root relative-entropy identity and direction, and fixed-lower-partition join formula. The normalized rare-merger and hyperedge construction, squared unordered-pair budget two, covariance spectrum and squared Hilbert–Schmidt norm four, finite odds bound, FKG condition, entropy constants, direct singularity proof, small-probability variant, and exact majority cost are all unchanged. The sparse embedding still uses one coupling with equal allocations and finite cost for every logarithmic \(v_{\zeta,p}\), and still states that its conditional hyperedges can join both allocation colors.

The essential actual-model scope markers are preserved: the artificial cross-layer response vanishes; its conditional colors are not independent free pair-Ising laws; its four-point cumulant in (26) is positive; and it is not identified with the critical nearest-neighbor twist model or its FK law. Equation (27) remains a positive result for finite zero-field ferromagnetic pair-Ising laws with ordered couplings and incident-coupling bound \(B\), with coefficient \(\cosh^2B\) and a sum over changed interaction edges of the full graph. The warning that marginalization does not replace that sum by squared responses only on a remote observed plane is retained.

The actual Git diff of the weighted-plane predecessor contains exactly one added paragraph. Removing that paragraph reproduces its previous tracked file byte for byte; all twenty-four equations, the measurability qualification, scope, and earlier provenance remain unchanged. Its new relative link resolves to the submitted canonical root-information proof.

The pointer correctly describes exact fair-root likelihood identities, singular artificial hyperedge laws with a finite squared pair-response budget, and one coupling with finite cost for every logarithmic weight \(v_{\zeta,p}\) from that predecessor. It does not extend the cost assertion to arbitrary weights. It explicitly identifies the absence of the actual independent pair-Ising color laws and correctly calls the positive full-graph result ferromagnetic and ordered in its couplings. The paragraph claims neither a counterexample to the actual critical model nor failure of the predecessor's finite-source convergence rate. It supplies no unweighted entropy or absolute-continuity conclusion for that model.

All four relative links in the source and all four in the canonical proof resolve to the intended accepted theorem, actual source, or review. The source backlink and canonical source link are reciprocal. The development attribution remains separate from the independent review, and the assertion that the source passed all twenty-seven equations without correction agrees with the saved review. The pending correspondence wording is accurate for the submitted packet before this addendum.

Only this review addendum was written. No source, canonical proof, predecessor pointer, old review, shared-navigation, peer, or other-unit file was edited by this reviewer. No commit, numerical experiment, old proof execution, or verifier rerun was performed. The read-only hash, text, tag, link, and exact-diff checks establish correspondence for the three hashes above; any later status amendment requires only its own scoped check.

## Final status receipt

Receipt date: 2026-10-08. **Pass:** Lacia read the final provenance paragraph in both the source and canonical proof. Each changes only “Canonical correspondence and the scoped predecessor pointer await review.” to “Canonical correspondence and the scoped predecessor pointer also passed that independent review.” Reversing this single sentence reproduces the exact source and canonical hashes passed in the preceding addendum. The completed-status statement agrees with that audit; no mathematical text, scope, link, or other provenance changed.

The final verified hashes are:

| File | SHA-256 |
| --- | --- |
| [Final source](majority-root-quadratic-information-obstruction.md) | be895fe2929f27b230770a6b9f23edf13fa5aac3a595ca0ef050643318f12455 |
| [Final canonical proof](../work/majority-root-quadratic-information-obstruction.md) | a6c02fc10e352b15ff4de5e4bef199397077d656c4070ecd4abdac4719a23986 |
| [Unchanged predecessor](../work/weighted-whole-plane-transport.md) | 15ff4b3b85a3c4392872f4242b653c0b9541719d2ef72d207aebe68dad8960ca |

Only this receipt was appended. The entire preceding review, SHA-256 6603f616e6bc94cb37bb6d692315460aba0b435cc00a7a8466e6c6438809ff35, is preserved byte for byte. No other file was edited, and no mathematical proof, verifier, or numerical check was rerun. This completes the narrow final-status check.
