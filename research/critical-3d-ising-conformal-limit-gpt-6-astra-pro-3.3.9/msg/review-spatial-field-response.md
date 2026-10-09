# SFR designated nonauthor review

**Unit Ising 3.3.9; batch 12; reviewer root / Lacia; 2026-10-09 UTC.**

## 1. Verdict, exact object and independence

**PASS at the stated scope.** This is a complete mathematical review of SFR1–SFR30 and all intervening proofs, with no requested author revision. It does not certify an original positive fourth amplitude or the full conformal-limit problem.

| Reviewed object | Bytes / LF | SHA256 | Git blob |
|---|---:|---|---|
| [main](../work/spatial-field-response.md) | 25,922 / 372 | 99e9398587e47b69c1c776364c547d3fee42af1823e280ab8c2f3b6e4d1274af | fbbf83d0c3a8588b92fc46051f74888a8629f34d |
| [author handoff](spatial-field-response.md) | 18,059 / 215 | 97e8f2ceb3ac6aa8055809b2ca26759b9adf938cc44c9d66ada746aa3305110c | 651089420d18a35444abd686fed3e010053adec4 |

Root actually read the complete main in successive LF1–195 and LF196–end displays, then the complete 215-LF handoff. The identities above were independently recomputed from the actual local bytes. This review binds those complete objects, not a message excerpt.

patch_response is the SFR author. Root is not its coauthor. Root independently authored this batch's one-current odd-source-gas manuscript; coordination disclosed the shared elementary conditional-parity mechanism and reserved SFR's double-current spatial covariance construction for patch_response. The present review reconstructs SFR directly from finite switching and its actual factorial weights, without using an OSG theorem. It is not an additional review vote for OSG or for every classical ancestor.

The complete AGENTS.md, own ENTRY.md, input/problem.md and input/README.md were reread at batch intake. The target is still the prescribed infinite critical nearest-neighbor free state with one fixed pure power, all real meshes, all real Schwartz mixed moments, at least one real Schwartz non-Gaussian scalar witness, full OS including clustering, smooth separated kernels with the specified exact two-point function, and full finite-image Möbius covariance. A positive source is the present response route, not an added condition on the target witness.

## 2. Actual finite-field normalization and switching

The finite system has exponent \(\sum_eJ_e\sigma_i\sigma_j+\sum_i b_i\sigma_i\), with \(J_e,b_i\ge0\). Every physical site has one canonical ghost edge of strength \(b_i\); multiple contributions to a physical field must be combined before any parity classification. The finite spin partition function is \(2^{|V|}Z_b(\varnothing)\). This factor follows by summing physical spins with the ghost fixed plus, rather than summing a second freely fluctuating ghost spin.

For the physical two-point insertion use \(B_{xy}=\{x\}\triangle\{y\}\). It equals the empty set on the diagonal. The ratios for \(G_b(x,y)\) and \(m_b(x)\) in SFR5 have the same augmented sourceless normalizer.

To reconstruct SFR6, fix a total augmented current and label its parallel edges. Recoloring a selected path changes the two source sets while preserving the total current and the product weight after summing colorings. Applied to the products with boundaries \(\{x,g\},\{y,g\}\), this is the part of the \(\varnothing,B_{xy}\) product in which the relevant source connection reaches the ghost. Subtracting from \(Z_b(\varnothing)Z_b(B_{xy})\) gives
\[
 \Gamma_b(x,y)=G_b(x,y)
 P_b^{\varnothing,B_{xy}}(x\not\leftrightarrow g).
\]
For \(x=y\), the same switching is
\(Z_b(\{x,g\})^2=Z_b(\varnothing)^2P_b^{\varnothing,\varnothing}(x\leftrightarrow g)\), so the formula gives \(1-m_b(x)^2\). There is no requirement that two distinct sources exist on the diagonal.

If \(G_b(x,y)=0\), GKS gives \(m_b(x)m_b(y)\le G_b(x,y)\), hence \(\Gamma_b(x,y)=0\). Defining the new kernels there to be zero avoids normalizing a zero-weight source current. All later divisions explicitly require a positive kernel.

The FK identity in SFR3 contains both the non-ghost connection term and the covariance of the two ghost-connection indicators. Its second term is nonnegative. Deleting it cannot give the upper covariance estimate sought here. The finite switching derivation keeps the whole covariance and avoids that direction error.

## 3. Physical current marginal and the two ghost copies

Fix one physical integer current \(n\) in a current with even physical source \(B\). The ghost parity at a site is forced to be
\[
 A_B(n)=\partial_E n\triangle B.
\]
This set is even because the physical current boundary and \(B\) are even. Consequently the ghost vertex's source constraint imposes no extra relation among the individual ghost counts.

For an even ghost count the factorial weights sum to \(\cosh b_i\); for an odd count they sum to \(\sinh b_i\). Conditional on the physical current, counts on different ghost edges are independent with precisely these conditional distributions. A site with \(b_i=0\) can only have count zero; impossible odd parities carry zero weight. Dividing out \(c(b)=\prod_i\cosh b_i\) gives
\[
 R_b^B(n)=
 \frac{w_J(n)\prod_{i\in\partial_E n\triangle B}\tanh b_i}{Q_B(b)},
 \qquad Q_B(b)=Z_b(B)/c(b).
\]
This is the actual field-dependent physical marginal. Its sources need not be the originally specified \(B\). Replacing it by a zero-field current law would invalidate the argument.

Now sample the independent physical marginals with \(B=\varnothing,B_{xy}\). In their physical union component \(C_x\), every crossing physical edge is absent from both currents. Therefore the number of sources of either physical current in \(C_x\) is even. On the event \(\mathcal A_{xy}\) that \(C_x\) avoids both forced odd ghost sets, this says \(|B_{xy}\cap C_x|\) is even. If \(x\ne y\), it forces \(y\in C_x\). The diagonal case needs no extra argument.

If \(\mathcal A_{xy}\) fails, an odd ghost edge already connects the component to the ghost. If it holds, every ghost count on \(C_x\) in each copy is even, and the augmented component avoids the ghost exactly when every such count is zero. Each copy at site \(z\) contributes \(1/\cosh b_z\). Conditional independence gives
\[
 P(x\not\leftrightarrow g\mid n^1,n^2)
 =1_{\mathcal A_{xy}}\prod_{z\in C_x}\operatorname{sech}^2 b_z.
\]
This proves SFR10 with its factor 2, while retaining both physical currents and their full normalizers. Ghost edges outside \(C_x\) cannot change the event once all ghost edges on \(C_x\) are zero.

## 4. Relative estimates, support coupling and signed observations

Let
\[
 D(b)=2\sum_i\log\cosh b_i,\qquad
 \Gamma_b^{\rm odd}(x,y)=G_b(x,y)R_b^{\varnothing,B_{xy}}(\mathcal A_{xy}).
\]
The component exponent lies between zero and \(D(b)\). Since
\(2\log\cosh u\le u^2\), integration gives
\[
 e^{-D(b)}\Gamma_b^{\rm odd}\le\Gamma_b\le\Gamma_b^{\rm odd},
 \qquad
 0\le\Gamma_b^{\rm odd}-\Gamma_b
       \le(e^{D(b)}-1)\Gamma_b,
 \qquad D(b)\le\sum_i b_i^2.
\]
These are relative, entrywise inequalities. They remain meaningful at arbitrarily small physical covariance. They neither identify the odd kernel with a spin covariance nor establish positive semidefiniteness.

For SFR14, keep the actual physical currents and erase precisely the positive even ghost edges in each copy. Conditional on the physical currents, the probability of no erasure is the product of \(\operatorname{sech} b_i\) over those sites whose ghost parity is even, in the relevant copy. There are at most two factors per site, so this probability is at least \(e^{-D(b)}\). Thus the pair of augmented supports agrees with its odd-only pair except with probability at most \(1-e^{-D(b)}\). This proof applies to arbitrary two admissible even physical source sets. It is a coupling of support records within the actual field ensemble, not a coupling to a zero-field spin state.

For signed \(u,v\), the entrywise positive difference first gives
\[
 |u^{\mathsf T}(\Gamma_b^{\rm odd}-\Gamma_b)v|
 \le(e^{D(b)}-1)|u|^{\mathsf T}\Gamma_b|v|.
\]
The last expression is a covariance of the two absolute-source spin observables in the actual field law. Ordinary covariance Cauchy–Schwarz and same-graph GHS bound it by
\[
 (e^{D(b)}-1)
 \sqrt{\operatorname{Var}_0M_{|u|}
       \operatorname{Var}_0M_{|v|}}.
\]
No Loewner comparison has been inferred from entrywise order. There is no assumed comparison between signed-source variance and absolute-source variance.

If \(\Gamma_b^{\rm odd}>0\), division by it is exactly conditioning the physical product law on \(\mathcal A_{xy}\). This proves SFR17's local component-cost expectation. Jensen's lower bound has the correct direction because the exponential of minus the cost is convex. The loss bound follows from \(1-e^{-r}\le\min(r,1)\). If this conditioned event has probability zero, the divided statement is simply not made.

## 5. Path estimate, endpoints and exact calibration

On \(\mathcal A_{xy}\), the physical component contains a simple positive-coupling path from \(x\) to \(y\), or the singleton \(x\) on the diagonal. The sum of nonnegative vertex costs over the component is at least the minimum over such paths. Hence
\[
 \Gamma_b(x,y)\le
 G_b(x,y)\exp\!\left[-2\min_{P:x\leadsto y}
                         \sum_{z\in P}\log\cosh b_z\right].
\]
A connected path of graph distance \(d_H(x,y)\) has at least \(d_H(x,y)+1\) vertices. This proves the homogeneous \(\operatorname{sech}^{2(d_H+1)}q\) bound with both endpoints. If there is no physical path, the spin law factors across the distinct physical components even though the same fixed ghost encodes their fields; the connected covariance is zero.

The two-spin calibration is exact. For an edge \(uv\) of strength \(J>0\), field \(q\) at \(u\) and zero at \(v\), conditional summation of the leaf gives
\[
 G_b(u,v)=\tanh J,\quad m_b(u)=\tanh q,\quad
 m_b(v)=\tanh J\tanh q.
\]
Thus \(\Gamma_b(u,v)=\tanh J\,\operatorname{sech}^2q\). Only one site can carry a nonzero ghost count. Even physical source sets force each ghost parity set to be even, hence empty. The odd kernel equals \(G_b(u,v)\), and the lower relative bound and path estimate attain equality. This directly checks the two-copy factor and the leading quadratic cost; no numerical scan is involved.

At a fixed homogeneous \(q>0\), actual finite free-box spin correlations converge to the positive-field infinite-volume state. Passing the finite estimate proves the original-lattice bound. This uses only the fixed-field limit and does not require convergence of infinite-current connectivity events. The total positive-field \(G_q\) stays in the prefactor. GKS orders total moments, and does not justify substituting \(G_0\) in this upper estimate.

## 6. Original Schwartz source and all-real scale window

I newly read frozen MW LF258–345, including the complete MW24–MW27 source proof. Its actual identity is: work/magnetic-window.md, 21,184 B / 404 LF, SHA256 d12469fbcacb2ee06791d25ab853e24eee982b415fa15d949b07e6a2ff45d9f2, blob e5f3a966d5af1991c197106e07fd68a62fdf6951.

The block autocorrelation in MW24 is a covariance between a box spin sum and its translate. Translation invariance and Cauchy–Schwarz bound every translate by the zero-translate value. Its overlap lower bound yields the uniform row estimate for a box. Covering larger boxes pays the polynomial susceptibility comparison, and dyadic Schwartz annuli then pay the full source row tail. A fixed positive plateau gives the variance lower bound; positivity and the row estimate give the upper bound. These arguments work for every sufficiently large real \(N\). Replacing floor by ceiling changes only fixed numerical comparisons.

Consequently, for any fixed nonzero nonnegative Schwartz \(f\),
\[
 S_N=\sum_x f(x/N)^2\asymp_f N^3,\qquad
 V_N\asymp_f N^3\chi_{\lceil N\rceil},\qquad \chi_n\to\infty.
\]
The divergence of critical susceptibility is an inherited original-model input, not a new proof in SFR or in this review.

For an arbitrary actual finite original free subgraph, retained couplings \(0\le J_e\le\beta_c\), and source \(0\le w^H\le w_N\), keep the original denominator:
\[
 b_x=t w^H(x)/\sqrt{V_N}.
\]
Then \(D(b)\le t^2S_N/V_N\le C_f t^2/\chi_n\), independently of the outer volume. GKS at zero field and same-graph GHS give
\(0\le v_{H,b}(w^H)\le v_{H,0}(w^H)\le V_N\). Integrating the entrywise relative bound against this positive source proves SFR25. The resulting error tends to zero uniformly on \(0\le t\le T_N\) whenever \(T_N^2=o(\chi_n)\).

Changing the denominator to the patch's own variance requires the stated positive retained fraction \(v_{H,0}\ge\eta V_N\). Applying a constant field across an entire finite patch costs \(A_N^2t^2|H|/V_N\); the improved \(O(t^2/\chi_n)\) form then requires \(|H|\le C N^3\). The same sum is infinite for a genuinely homogeneous field on the whole infinite lattice. None of these denominator or volume hypotheses is implicit.

For the localized field, the component's even-ghost cost is deterministically bounded by the whole \(\ell^2\) field budget. Therefore even-ghost killing alone gives a vanishing relative covariance loss in the stated window. A fixed physical response loss would have to persist in the odd graphical kernel. This is a mechanism boundary, not a statement that the actual field variance stays close to its zero-field value.

## 7. Finite-volume order and the exact nature of the approximation

For fixed \(N\) and finite \(T\), the full Schwartz source is in \(\ell^1(\mathbb Z^3)\). The omitted source norm after spatial truncation tends to zero deterministically. At this fixed source, exponential weights and their first two source derivatives are bounded on \(0\le t\le T\). Finite-cylinder convergence of the zero-field free states therefore gives convergence of the tilted moments; a finite \(t\)-net and the same bounded derivatives make it uniform. Symmetry bounds the normalizing denominator below by one.

One may now choose, at every real \(N\), a sufficiently deep actual free box so that the normalized physical variance error is at most an arbitrary prescribed \(\varepsilon_N\), uniformly over the finite interval \([0,T_N]\). Combining this with the already volume-independent odd-kernel comparison proves SFR30. No quantitative bound on this chosen outer depth was obtained. No independent infinite-volume odd graphical kernel is asserted: SFR30 is an approximation by actual finite graphical kernels. The signed-observer extension uses the absolute-source bound of SFR16 with this same fixed-source limit.

This ordering avoids assuming an infinite current disintegration or uniform control of connectivity merely from weak spin convergence. It also avoids taking a homogeneous infinite field through a finite total \(\ell^2\) cost.

## 8. Actual primary reading, prior scopes and execution record

The primary source newly acquired by root for this review is Sébastien Ott, *Sharp Asymptotics for the Truncated Two-Point Function of the Ising Model with a Positive Field*, [arXiv:1810.06869v2](https://arxiv.org/pdf/1810.06869v2), 26 June 2019. The actual fetched PDF is 30 pages. The cached original is 726,094 bytes, SHA256 a8d7f97a3d798c34f57b75fa44bec6df431022bf31a9b6379c4559fb697e78aa; root independently recomputed that identity.

Root actually read §1.1's exponent-field convention, finite-range model and fixed-positive-field uniqueness statement through the successful web PDF retrieval; in the local text, root read complete §§2.2–2.4 through the covariance formula (LF200–330), the complete Lemma 3.2 proof (LF450–475), and Appendix A.1's complete statement and proof (LF1363–1383). The surrounding text in those displays is not claimed as a full-paper reading.

Root also actually viewed the existing rendered page images for printed pp.6, 10 and 26. The p.6 display assigns \(\cosh J_e\) to the class of strictly positive even current counts, although its own definition excludes zero. The sum of those factorial weights is \(\cosh J_e-1\). The p.26 insertion-tolerance formula uses the correct \((\cosh J_e-1)/\cosh J_e\). This is a directly inspected local display discrepancy. SFR's derivation starts from factorial weights and uses the correct zero/even/odd distinction; the discrepancy does not invalidate that derivation. Root does not enlarge this observation into a claim about the paper's full asymptotic proof.

Ott's Lemma 3.2 uses a one-copy insertion-tolerance bound after conditioning on a component. SFR's two-copy physical conditioning provides its explicitly written stronger finite estimate. The classical current and switching ingredients retain their attribution. No priority survey or claim that no equivalent estimate exists elsewhere has been made.

Neither the full Ornstein–Zernike argument, the older source cited for Lemma 3.1, nor Appendix A.2/A.3 is a new adopted proof. Fixed \(q>0\) is not replaced by an unproved uniform asymptotic at \(q=q_N\downarrow0\). The author reports full readings of 3.3.2's HVB main/review; root read that report but did not thereby acquire its own whole-source reading. HVB is not an SFR premise.

Root had separately fully read 3.3.8's fixed-summable-field path-obstruction main/review this batch. Its \(\ell^1\) lower comparison to \(G_0\) is neither used nor strengthened here. SFR's \(\ell^2\) comparison is to its actual-field odd kernel, a different object. The established finite GKS/GHS and free-state source limits are used at their already declared scope; this review does not claim new complete readings of their historical originals.

Mathematical program executions: **zero**. Old diagnostic reruns: **zero**. The finite calibration is analytic. PDF retrieval, text/page inspection, UTF-8/file identity checks and writing this review are source or metadata operations. Root did not edit the reviewed author files, another unit, or any frozen earlier-batch file.

The useful continuation is the actual law \(R_b^B\), its avoid-odd event, and its conditional component field mass. The independent \(\ell^2\) error is now controlled. A positive original non-Gaussian amplitude, fixed exponent, full field/moment convergence and all OS/conformal requirements remain unpaid.
