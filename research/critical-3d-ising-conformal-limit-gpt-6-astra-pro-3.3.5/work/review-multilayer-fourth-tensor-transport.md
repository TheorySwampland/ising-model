# Independent review of the frozen multilayer transport candidate

Reviewer: `/root/survey_geometric`.

Author of the reviewed manuscript: `/root/survey_response`.

Review date: 2026-10-12 UTC. Final pre-report body verification: 04:32:37 UTC.

## 1. Inspected version and verdict

I read the complete frozen body, every displayed equation MT1–MT21, every intervening argument, the infinite-volume passage, and the source/checking ledger. I also read its freeze companion. The inspected body is

`/workspace/scratch/d781838df207/survey_response/multilayer-fourth-tensor-transport.md`

with SHA-256

`4e492bacbab180f1de52b67533ce031530cca14e4f37f42333ddf28383c8c695`.

The byte and LF counts are 15,033 and 292. Independent hashes at the beginning and end of the review matched the freeze. I did not edit the body, the freeze, any repository unit, or any other author's file.

**Verdict:** the finite-graph inequality MT6 (and its bilayer specialization MT7), its stated fixed-physical-scale passage to the original full Gaussian source, and the exact bilayer/component identities MT19–MT21 pass this mathematical review under the explicitly identified zero-field signed-Ursell and original root-component premises. I found no mandatory mathematical repair to MT1–MT21. The manuscript correctly does not identify its annealed multilayer measure with the actual posterior and does not claim the missing posterior upper bound.

This is a complete nonauthor review of this candidate's proof, not an independent reproof of all inherited random-current identities or the primary signed-Ursell theorem.

## 2. Independence and prior mathematical background

Before receiving this frozen manuscript, I had separately surveyed other repository units and worked on zero-field sixth-tensor norms and the initial second derivative of the actual posterior fourth-tensor energy. That separate work uses the same elementary coupling/field differentiation identity now appearing as MT9 and the standard zero-field fourth/sixth Ursell signs; it additionally uses the published fourth-cumulant coupling-derivative monotonicity theorem. I had also read own335's original root-pair and posterior filtering formulas.

That prior background is relevant, and it is disclosed rather than presented as fresh review evidence. I did not write, supply, or review any part of the author's multilayer covariance comparison, four-leg transport, time-ordered transpose source estimate, or bilayer partition bridge before this freeze. The frozen manuscript was first supplied to me by the present review request. No conclusion below relies on my separate sixth-tensor candidate or its constants.

The proof in this manuscript needs only the standard zero-field signs at orders four and six. It does not need the stronger coupling-derivative monotonicity premise used in my separate work. I checked the signs at the finite multilayer model, which remains a zero-field pair ferromagnet at every nonnegative time in question.

No mathematical program, symbolic calculation, finite-spin enumeration, or simulation was used in this review. File reading and hash/size verification were the only computational checks.

## 3. Source scope actually checked

The official primary statement at <https://arxiv.org/html/2207.12247v2>, equation (6), explicitly includes arbitrary repeated physical labels in the finite zero-field pair model. I had personally read the model, equation (6), and Theorem 1 at rendered lines 41–70 in this turn before this review. I use that exact fourth/sixth sign scope here. I have not independently reaudited the complete combinatorial proof or a positive-field extension. The candidate does not use the inaccurate unqualified zero-coupling-vanishing sentence in Remark 1.

For the partition bridge I freshly fetched and read in full

`research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/root-pair-posterior-budget.md`

at repository snapshot `66db65ab170ca7b90a0975f4200100c215edb10d`; the connector returned blob SHA `016dbf0d0bddadbda6910aa0f24852657732f497`, matching the candidate's ledger. Its source-plus-vacuum complete union component, fixed zero-field normalization, repeated-root channel, polarized covariance identity, and original Gram law agree with the quantities used here. I checked the reduction from that covariance identity to MT20 directly below. I have not rederived its earlier NW/NL current decomposition from scratch in this review.

The old component-moment, deletion-fee, and forest-likelihood manuscripts appear as background in the candidate's ledger. MT6 and MT19 do not use their quantitative fees, do not require their full adoption, and do not extend a forest result to a cyclic graph. The identity `T_0=6V_RJ_3(R)` and the Gaussian-source convolution maximum are inherited original-source conventions, rather than newly derived three-dimensional asymptotics.

## 4. MT1–MT7: setup, rates, norm and asserted bound

The assumptions retain one full nonnegative source in a fixed layer. Strict positivity of the finite source weights makes the Schur test vector legal on every active coordinate. Inactive source weights are retained in `F=Gw`; replacing the active sum by the full source gives the correct direction of the first inequality in MT2.

For active indices `I`, with `x_i=w_i/sqrt(q_i)`, the calculation is

\[
 (Ax)_i=\sqrt{q_i}\sum_{j\in I}G_{ij}w_j
 \le\sqrt{q_i}F_i\le x_i.
\]

The symmetric nonnegative matrix Schur bound therefore gives `rho<=1`; positive semidefiniteness comes separately from covariance. No inverse of a zero rate is formed.

The three observer indices in MT3 and MT5 are ordered occurrences. The zero-field fourth sign and nonnegative source/rate coefficients make both tensors entrywise nonnegative. This is needed later for entrywise comparison followed by an ordinary Euclidean norm bound.

The layer matrix may have negative eigenvalues even though its entries are nonnegative. The proof does not silently assume it is positive semidefinite. Its symmetry and maximum row sum give `||B||op<=d` and spectral radius at most `d`. Thus `(I-tB)^-1` is an entrywise nonnegative Neumann series for the claimed interval. If `d=0`, the nonnegative layer matrix is zero and the model does not change; MT6 is the identity bound. If the active observer set is empty, every tensor in question is zero and the source/covariance arguments can simply omit that block.

For the bilayer matrix, `(I-tB)^-1 e_1=(1,t)^T/(1-t^2)`. Its squared norm is exactly the prefactor in MT7. The further bound by `(1-dt)^-2` uses the operator norm of this resolvent and is valid without any layer-count factor.

## 5. MT8–MT10: the exact derivative and the favorable sixth sign

MT8 follows by two field derivatives of

\[
 \partial_{J_{xy}}\log Z
 =\partial_x\partial_y\log Z+
 (\partial_x\log Z)(\partial_y\log Z).
\]

For MT9, four independently labelled field derivatives leave the fourth derivative of the first term, namely the sixth cumulant. In the product term, zero-field odd cumulants vanish. Exactly the four `1+3` allocations and the four `3+1` allocations survive. This counts occurrences, so coincidences amongst the four pins, or with an endpoint, change values but do not remove terms.

Every added vertical edge joins distinct multilayer vertices even when it joins copies of the same original physical site. The derivative therefore concerns an ordinary nonloop coupling. A repeated observer is fully covered by the preceding occurrence calculation.

Summing over the unordered edges in MT4 gives

\[
 \sum_{x<y}H_{xy}
 (G_{vx}P_{y,\ldots}+G_{vy}P_{x,\ldots})
 =\sum_{x,y}G_{vx}H_{xy}P_{y,\ldots}.
\]

This is one multiplication by `G H`, not twice that multiplication. The covariance equation has the analogous two orientations. On passing to `P=-kappa_4`, the sixth contribution is negative, so dropping it gives the upper inequality in MT10. This step requires only `kappa_6>=0`; it does not assert that `P'_t` itself is nonnegative. Likewise the covariance upper uses only `kappa_4<=0`.

Thus MT10 is an entrywise differential inequality at every time in the finite zero-field multilayer model. It is not an assertion about cumulants at a mixed real posterior field.

## 6. MT11–MT15: Riccati comparison and observer transport

### Covariance comparison

The right side of the Riccati equation `M'=M H M` is cooperative on entrywise nonnegative matrices: each coordinate is a sum of nonnegative products. The actual covariance is nonnegative by zero-field ferromagnetic correlation inequalities. Standard finite-dimensional differential comparison therefore applies to the first inequality in MT10 up to the explicit supersolution's existence time.

The proposed supersolution has the nonnegative expansion

\[
 \overline{\mathsf G}_t
 =\mathsf G_0+t\mathsf G_0H\mathsf G_0+
 t^2\mathsf G_0H\mathsf G_0H\mathsf G_0+\cdots.
\]

It satisfies the equality equation and is symmetric, even though `H G_0` need not be symmetric. On active indices `H G_0` is similar to `B tensor A`; inactive rows are zero and its inactive block adds only zero eigenvalues. This justifies the Neumann interval and the treatment of zero rates in MT11.

Weighting on both sides gives MT12. Diagonalizing the commuting symmetric layer and spatial factors, the eigenvalues of its right side are

\[
 \frac{\lambda}{1-t\mu\lambda},
 \qquad 0\le\lambda\le\rho,quad -d\le\mu\le d.
\]

They are nonnegative and bounded by `rho/(1-rho*d*t)`. In particular no erroneous positive-semidefinite assumption on `B` is hidden in the spectral estimate.

Passing from entrywise covariance domination to the operator bound is valid: apply the bilinear comparison to absolute values of test vectors and use the operator norm of the nonnegative symmetric supersolution. This is not a conversion of entrywise order to Loewner order. The product norm estimate in MT13 then follows by submultiplicativity; `K_t` need not commute with the layer matrix.

### Nonautonomous observer transport

For `U'_t=L_t U_t`, the coefficients have nonnegative entries, and every transition propagator is nonnegative. Tensorizing this same propagator on four separate legs produces the evolution generated by the sum of the four leg actions. Consequently the linear comparison yielding MT14 remains valid when the matrices `L_t` at different times do not commute. There is no replacement of `U_t` by an unjustified ordinary exponential of its integrated generator.

Ordering active and inactive coordinates, the generator and propagator have block forms

\[
 L_t=\begin{pmatrix}L_{aa}&0\\L_{ia}&0\end{pmatrix},
 \qquad
 U_t=\begin{pmatrix}U_{aa}&0\\U_{ia}&I\end{pmatrix}.
\]

These are direct consequences of the zero inactive columns of `H`. Thus an active observer row never receives an inactive initial column. The weighted active propagator in MT15 is a valid similarity transform of the active block only; no `D^-1` on zero-rate coordinates is needed. Its generator is exactly

\[
 D\mathsf G_tH D^{-1}=K_t(B\otimes I).
\]

The bound in MT13 integrates to `-log(1-rho*d*t)`, giving the stated operator Gronwall factor. This is an operator norm estimate for the potentially nonsymmetric transport, not an entrywise resolvent comparison for it.

## 7. MT16–MT17: the original source leg and the transpose ordering

The original source condition is `QG w<=w`. Positivity gives `(QG)^n w<=w` for every nonnegative integer `n`. Since

\[
 H\overline{\mathsf G}_t
 =\sum_{n\ge0}t^n(H\mathsf G_0)^{n+1},
\]

the `n`th term applied to `W` has layer factor `B^(n+1)` and spatial factor `(QG)^(n+1)w`. Replacing only the latter by `w` is legitimate and proves MT16. The source in the assertion has not been replaced: this is an estimate for an auxiliary transported source vector.

The time ordering in the next step is especially important and is correct. Differentiation gives

\[
 \frac d{dt}(U_t^T W)=U_t^T L_t^T W,
\]

not `L_t^T U_t^T W`. Multiplying MT16 by the entrywise nonnegative `U_t^T` produces a right-multiplication differential inequality for the matrix `V_t=U_t^T W`:

\[
 V'_t\le V_t M_t,\qquad M_t=B(I-tB)^{-1}.
\]

The matrices `M_t` commute because they are functions of the same fixed `B`, and they are entrywise nonnegative. The equality solution is `W(I-tB)^-1`, since the derivative of that resolvent is its product with `M_t` on the right. Positive comparison therefore gives exactly MT17. This argument accounts for inactive source coordinates through the full matrix `W`; it does not discard them when restricting the observer block.

At zero coupling between layers, a mixed cumulant vanishes unless all four of its arguments lie in the same independent layer. After contracting the source leg with the majorant in MT17, the resulting three-observer tensor is therefore a direct sum of `c_b a`, supported on the disjoint observer blocks `(b,b,b)`. Its squared norm is exactly

\[
 \sum_b c_b^2 T_0.
\]

There is no cross term to bound and no factor `m` to insert. The three remaining active observer legs are transported by the weighted `U_t`; its tensor cube has operator norm `||U_tilde||^3`. Entrywise positivity first permits the tensor norm comparison, and then squaring gives the sixth power in MT6. This completes the finite proof.

## 8. Fixed-scale original Gaussian-source passage

The passage is valid at each fixed `R` and each fixed finite number of layers. The original `lambda_R` is held fixed; no finite-box recalibration is required or performed. Restricting the original positive Gaussian weights to a free box gives a legal sequence of strictly positive finite sources. Domain monotonicity and summation of nonnegative correlations imply `F_i^(box)<=F_i`, preserving the original rate adaptation.

This simple box exhaustion already suffices; if additional source and rate cutoffs are used, they must be chosen compatibly with adaptation. The manuscript does not need a claim that arbitrary independently chosen cutoffs preserve its assumptions.

For the infinite perturbation, the exponent is bounded in absolute value by the displayed finite constant involving `sum_i q_i`. Finite perturbations converge uniformly in spin configurations after their summable tails are removed. Finite-dimensional convergence of the free state, followed by this uniform tail bound, establishes convergence of the tilted expectations and normalizing constants. It is not necessary to put the different finite-box measures on a common space and invoke dominated convergence without justification.

The source tail is uniformly bounded by `sum_{i outside box}w_i`. For a fourth cumulant with one source and three weighted observer slots, the finite cumulant expansion gives an absolute bound

\[
 C\Big(\sum_i w_i\Big)\sqrt{q_iq_jq_k},
\]

uniformly over boxes and the stated tilted finite models. Squaring gives a summable majorant because `sum_i q_i<infinity`; the finite layer count contributes only a fixed multiplicity to this convergence argument, not to the theorem's transport constant. Thus the complete observer Hilbert–Schmidt sums and initial `T_0` converge as asserted.

The infinite weighted covariance operator is bounded by the same Schur estimate. Finite zero-extended covariance matrices are entrywise dominated by the original matrix, hence their operator norms are at most the original `rho`. The finite inequality may therefore use that common `rho` before taking the limit. Alternatively its uniform `rho<=1` version passes immediately. These observations make the claimed norm factor in the full-source statement precise.

This passage constructs only the auxiliary annealed perturbation. It does not justify any exchange of an actual posterior observation limit with a time derivative or any identification of the two laws.

## 9. MT18–MT21: exact exterior partition bridge

### Reduction to an entire identity

The source normalization in the fetched root-pair manuscript gives

\[
 \operatorname{Cov}_h(X,\sigma_k)
 =F_k E_{\mathbb Q_k}
 \left(\frac{z_{\Lambda\setminus C}(h)}{z_\Lambda(h)}\right)^2.
\]

Multiplication by `z_Lambda(h)^2` gives exactly MT20. Both sides are entire finite sums after this multiplication, so substituting imaginary fields is justified by analytic identity, without assigning a probability law to a complex field. The current component is the original full union source-plus-vacuum component, including its repeated-root channel; it is not a single current's odd component or an updated posterior component law.

### Gaussian integration and the sign

Before Gaussian integration the left side is the two-replica spin sum with insertion

\[
 X_1(\sigma_k^1-\sigma_k^2)
 \exp\{h\cdot(\sigma^1+\sigma^2)\}.
\]

The imaginary Gaussian average gives

\[
 e^{-t\sum_iq_i}\exp\{-t\sum_iq_i\sigma_i^1\sigma_i^2\}.
\]

Flipping the entire second copy preserves its zero-field prior. It changes the overlap coupling to the positive one and changes the insertion to `X_1(sigma_k^1+sigma_k^2)`. This verifies the plus sign in MT19.

For the complement, the analogous scalar factor is `exp(-t sum_{i outside C}q_i)`. Cancelling the full-graph factor consequently gives `exp(t M_C)`, with the positive exponent and no factor one-half. The overlap partition on the complement remains present. Normalizing the full overlap spin sum gives the factor `L_Lambda(t)` and the bilayer expectation in MT19. Thus both MT19 and MT21 have the correct source, partition normalization, and exponent.

As a hand check, for one independent spin the identity becomes

\[
 w e^{tq}=\cosh(tq)\,w(1+\tanh(tq)),
\]

which is exact and checks the otherwise easy-to-miss sign and factor. This check is supplementary; the finite spin-sum argument already proves the identity.

### Exterior comparison and unresolved direction

The expansion of the overlap partition into products of `cosh(tq_i)`, `tanh(tq_i)`, and squares of even zero-field correlations has only nonnegative terms. GKS domain comparison reduces each retained even correlation when vertices and positive couplings are deleted. It follows that

\[
 1\le\mathcal L_{\Lambda\setminus C}(t)
 \le\mathcal L_\Lambda(t),\qquad t\ge0.
\]

The exterior ratio is therefore positive and at most one. An upper bound on its weighted exponential average gives a lower quantity than the bare mass moment, so removing it would reverse the useful direction. The manuscript correctly keeps it. It also correctly distinguishes the original Gram pair law from the unweighted single-root component law.

## 10. Mandatory findings, proof gaps, and scope

### Mandatory corrections to the reviewed assertions

**None found.** Under the precise external sign and original current-identity premises recorded above, the finite theorem, full fixed-scale Gaussian-source passage, and exact bridge are supported by their written arguments. No algebraic coefficient, transpose order, source normalization, rate-zero case, norm conversion, or partition factor requires repair.

The minor explanations supplied in this review about compatible cutoffs and use of the original infinite `rho` make the stated limit argument explicit; they do not require a change of theorem or a new estimate.

### Unresolved estimates, already excluded by the manuscript

The candidate has not proved any of the following:

- A bound that removes or pays the exterior partition ratio in MT21 while controlling the original Gram weighting.
- A replacement of the annealed multilayer expectation by the actual shared-output posterior expectation.
- A payment for the shared likelihood denominator and the moving posterior Hessian in the original RP5 kernel.
- The original fixed-positive-time relative posterior upper or PM22 cumulative criterion.
- The fixed anomalous normalization, positive non-Gaussian amplitude, uniqueness, or conformal covariance needed for the original three-dimensional limit problem.

These are missing downstream results, not hidden gaps in the finite auxiliary statement. No conclusion in this review promotes MT6 or MT19 to a posterior closure theorem.

## 11. Separately communicated corollary, outside the frozen body

After the first review read, the author sent the following immediate corollary and explicitly marked it outside the frozen manuscript. I independently checked it; it does not change the reviewed body or hash.

In the bilayer case, for `0<=t<1`, the covariance majorant of MT11 and `(QG)^n w<=w` give

\[
 E_t^{\rm bil}[X_1(\sigma_k^1+\sigma_k^2)]
 \le\frac{F_k}{1-t}.
\]

Indeed the symmetric layer vector `(1,1)` is an eigenvector of the bilayer matrix with eigenvalue one. Applying the Neumann covariance expansion to `w_1+w_2` gives the spatial terms `G(QG)^n w<=Gw=F`, which sum to `F/(1-t)`. Layer exchange and covariance symmetry identify the resulting coordinate with the displayed expectation. Combining with the exact MT21 yields

\[
 E_{\mathbb Q_k}\!\left[
 e^{tM_C}\frac{\mathcal L_{\Lambda\setminus C}(t)}{\mathcal L_\Lambda(t)}
 \right]\le\frac1{1-t}.
\]

The exterior factor is still present. This separately checked corollary supplies neither a bare component exponential bound nor an original Gram or posterior closure.
