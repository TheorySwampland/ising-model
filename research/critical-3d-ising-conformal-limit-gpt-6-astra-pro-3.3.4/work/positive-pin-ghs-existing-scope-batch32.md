# The already-paid GHS sign in the positive-pin interface

Ising 3.3.4. Prepared by audit_response, 2026-10-09 UTC. Root proposed this follow-up after PN was frozen: check whether actual positive pinning permits removal of the conditional positive part. This is an adoption/scope record and an explicit contraction of existing inequalities, not a new GHS theorem, a new mathematical review vote, or an amendment of PN. PN, its ledger/freeze and its separate review remain unchanged.

The answer is yes in the stated nonnegative-source setting, and the sign was already available twice in this repository. The pin card itself explicitly describes GHS as an optional refinement. More strongly, our earlier source-star inequality directly supplies the same sign without adding an external premise. The macro-amplitude gap does not close.

## 1. Existing sources and new primary reading

The existing `work/even-source-harnack-audit-batch14.md` begins with the actual zero-field conditioning σ_x=+1, identifies nonnegative fields J_xi on the unpinned graph, and uses κ_3^+≤0. Its complete existing independent review confirms this scope. The present reader freshly read main LF1–126 and the complete 104-LF review; it did not re-review that manuscript's later Harnack claims or run its checker.

The older `work/block-amplitude.md` and `work/moment-transfer.md` already adopt finite-graph GHS with nonuniform nonnegative fields for nonnegative linear sources, including repeated indices. The present selected reads are LF15–112 and LF15–55 respectively. The pin source/use card, already fully read in PN preparation, explicitly says after PI7 that GHS removes the positive part, while declining to make its then-unread primary proof a premise. This follow-up preserves that accurate historical reading boundary.

For direct primary verification, this reader newly opened J. L. Lebowitz, *GHS and other inequalities*, Commun. Math. Phys. 35 (1974), 87–92, at the [author archive](https://cmsr.rutgers.edu/images/people/lebowitz_joel/publications-archived/jll.pub_101.pdf). The complete six-page extracted text was read. Its missing OCR formulas were checked by freshly rendering and actually viewing printed pages 87–91 from the retained exact PDF: finite pair model (1.1), cumulants (1.2)/(1.4), GHS (1.8), and the proof via (2.3), (2.5a), (2.6)–(2.17). Page92 was read as extracted references, not visually. Web screenshot requests produced only placeholders and are not counted as visual reads.

The only primary theorem adopted is the finite pair-ferromagnet inequality κ_3(σ_i,σ_j,σ_k)≤0 at componentwise nonnegative fields. Its proof writes the third cumulant as a replica covariance and applies the partition-set FKG inequality. No new primary theorem or coefficient is inferred from imperfect OCR. The exact theorem is also directly confirmed in [Camia–Garban–Newman v5, Theorem3.6](https://arxiv.org/html/1205.6610v5); Corollary3.7 explicitly allows prescribed plus spins. Only those finite-graph statements and the displayed neighboring exponential-moment argument were read for this check. No two-dimensional scaling theorem, exponent, or full-paper review is adopted.

## 2. Finite positive pins, arbitrary nonnegative weights, repeated labels

Let ρ be the actual finite free zero-field ferromagnetic pair Ising law, J_ij≥0. Condition on σ_x=+1. Deleting the fixed site gives a pair Ising law on V\{x}, with the original nonnegative couplings between remaining sites and fields
\[
 h_i=J_{xi}\ge0.
 \tag{PG1}
\]
For a nonnegative source M=Σ_iw_iσ_i, the fixed term w_x is constant and has no third cumulant. Contraction of GHS in the remaining nonnegative weights therefore gives
\[
 \kappa_{3,x}^+(M)
 =\sum_{i,j,k\ne x}w_iw_jw_k\,
   \kappa_{3,x}^+(\sigma_i,\sigma_j,\sigma_k)\le0.
 \tag{PG2}
\]
There is no requirement that each weight or induced field be strictly positive. Disconnected graphs and isolated pins are allowed. To make the repetition boundary explicit, at nonnegative fields m_i≥0 and Cov(σ_i,σ_j)≥0. Thus
\[
 \kappa_3(\sigma_i,\sigma_i,\sigma_j)
 =-2m_i\operatorname{Cov}(\sigma_i,\sigma_j)\le0,
 \qquad
 \kappa_3(\sigma_i,\sigma_i,\sigma_i)
 =-2m_i(1-m_i^2)\le0.
\]
Together with the distinct-label GHS statement this checks every term in PG2, without silently turning a set-valued replica formula into a multiset formula. Any cumulant containing the constant pinned spin is zero.

An equivalent implementation keeps the original graph and adds the field H≥0 only at x. Spin flip in the zero-field law gives the exact mixture
\[
 \rho_H
 =\frac{e^H}{2\cosh H}\rho(\,\cdot\mid\sigma_x=+1)
 +\frac{e^{-H}}{2\cosh H}\rho(\,\cdot\mid\sigma_x=-1).
\]
GHS contracted in w applies for each finite H. As H→+∞, bounded finite-spin moments through order three converge to the positive-pin moments, giving PG2 again. This is a finite limit; no infinite-volume partition function or divergent external-field derivative is used. Either construction is the actual positive pin, not an allocation pin, an arbitrary signed boundary, or a history-conditioned current law.

## 3. Exact root average and the stronger prior attribution

Use the original pin notation v=⟨M²⟩, F_x=⟨σ_xM⟩, D_x=3vF_x−⟨σ_xM³⟩, K=(3v²−⟨M⁴⟩)/v²=2δ, and π_x=w_xF_x/v. Sites with w_x=0 are omitted; for every used root F_x≥w_x>0. The already-proved spin-flip identity gives −κ_{3,x}^+(M)=D_x−2F_x³. By PG2,
\[
 Y_x=\frac{-\kappa_{3,x}^+(M)}{vF_x}
 =\frac{D_x}{vF_x}-\frac{2F_x^2}{v}\ge0,
\]
\[
 \boxed{\quad
 E_\pi Y_x
 =K-\frac{2}{v^2}\sum_xw_xF_x^3
 =K-2E_\pi(F_x^2/v).\quad}
 \tag{PG3}
\]
The positive part in PI6 or PN12 is therefore redundant after the conditional expectation in this specific model/source class. The bounded range 0≤Y_x≤2 remains unchanged. The error in PI7 becomes exactly 2E_π(F_x²/v), rather than merely lying below it.

This positivity is already an immediate consequence of an older original-current theorem in this unit. The complete source-star section of `work/scale-transfer.md`, equations(3.1)–(3.4), gives for all repeated physical labels
\[
 -\kappa_4(\sigma_x,\sigma_a,\sigma_b,\sigma_c)
 \ge2G_{xa}G_{xb}G_{xc}.
 \tag{PG4}
\]
Summing over a,b,c against nonnegative w proves D_x≥2F_x³, hence PG2/PG3, without any new GHS adoption. The present reader read LF138–209 of the main, including that full section, and LF1–106 of its existing review, including the review's complete source-star verification. The current-deletion primary cited there was not freshly re-read in this follow-up. Its exact finite/current scope and repetitions are retained as the existing reviewed input.

The subsequent Jensen consequence
\[
 \delta\ge\frac{\sum_xw_xF_x^3}{v^2}\ge\frac{v}{W^2},
 \qquad W=\sum_xw_x,
 \tag{PG5}
\]
is also already displayed in that old section and in the batch27 source-normalizer scope supplement. It is not a new output of this check. The supplement's LF1–55 were read solely to confirm this attribution and its stated fixed-Gaussian limit, not to re-review its entire cutoff obstruction.

## 4. Actual critical free state and fixed summable-source limits

Fix the critical cubic free state, a site x and a finite source support A containing any nonzero coefficient at x. On every finite free box containing x and A, PG2 holds. For every local observable O, zero-field spin flip gives
\[
 E_{\Lambda,x}^+O=E_\Lambda[O(1+\sigma_x)],
\]
since P_Λ(σ_x=+1)=1/2 exactly. Thus all pin moments through order three converge under the prescribed free-box limit. Their cumulant converges and remains nonpositive. This route does not require an uncontrolled convergence of arbitrary conditional kernels; it conditions on one fixed positive-probability event and uses its explicit density. The limiting pin state is precisely the original critical free state conditioned on σ_x=+1.

Now hold fixed a nonnegative nonzero w∈ℓ¹, including a whole Gaussian profile at one fixed real R. Truncate to w^A and then increase A. The deterministic bound |M_w−M_{w^A}|≤Σ_{z∉A}w_z tends to zero uniformly on every spin configuration, also under each fixed pin. Therefore the first three pin moments and the cumulant converge, proving PG2 for the actual full source. The unconditioned second and fourth moments converge similarly. F_x^A→F_x≥w_x for every root of positive mass; v_A→v>0.

The root average can either be passed from PG3 or defined directly. Every Y_x is in [0,2]; the root probabilities π_x=w_xF_x/v sum to one. Also Σ_xw_xF_x³≤W⁴, so every deterministic sum in PG3 is absolutely convergent. Multilinearity gives Σ_xw_xD_x=−κ_4(M) directly, justifying PG3 without dividing an unbounded root sum by vanishing F_x. The finite-source priors converge in total variation, or equivalently their densities converge by these nonnegative source tails.

The order is fixed source/truncation, then free outer boxes, then restoration of that fixed summable profile; only afterward may R vary. The alternative H→∞ implementation above is not interchanged with either R or an infinite-volume derivative. There is no SQ, δ_R→0, or exponent hypothesis for these signs and identities. No uniform decay rate or positive-amplitude conclusion follows from taking these limits.

## 5. What this resolves and what it does not

This check resolves an adoption choice, not the macro-amplitude gap. In PN12 the conditional mean E_{Q_x}Z_x is nonnegative by this existing sign, so Y_x=E_{Q_x}Z_x. Individual Z_x(Ω) can still be negative: the frozen PN19 actual single-edge example has a negative open-edge value, and its strict Jensen gap remains valid. GHS does not allow replacement by E_{Q_x}(Z_x)_+ in a lower-bound argument or deletion of the adverse susceptibility-bias term.

PG3 says that the desired positive root mean is the fourth deficit minus the explicit source-star contribution. Both terms were already controlled only in the scopes recorded above. The old seed PG5 can decay with source scale. The pin card's fixed-patch correction bound remains a vanishing error; it does not create positive K or a positive difference. Even finite strict positivity is not automatic for all nonzero sources: if M is supported only on its pinned site then its conditional cumulant is zero. No local strictness or single-root effect is promoted to a uniform root average.

The genuine unresolved quantity remains a scale-uniform positive E_{π_R}Y_{R,x}, or a justified original-history mechanism that produces it. PN's exact density and conditional response remain unchanged, as do its independent-review question and all prior author roles. The original three-dimensional non-Gaussian conformal-limit problem is still open.

The present direction was explicitly proposed by root. audit_response performed the fresh source/primary check, the repeated-label clarification and the limit bookkeeping here. The general inequality, the positive-pin nonnegative-field reduction, the optional removal noted in PI, and the stronger source-star seed all have the prior attributions above. No new independent theorem or review vote is claimed. No mathematical program, enumeration, simulation or prior checker was run. PDF extraction/rendering and exact file identities are reading/metadata operations only. All written objects are new scratch records; no repository or earlier frozen file was changed.
