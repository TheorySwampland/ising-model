# Independent review of the Appell–Schur finite-layer budget

Publication note, Ising 3.3.3 batch 41 (2026-10-08 UTC): adopted after the [complete coordinating proof review](review-appell-quintic-and-degree-response.md), with the [exact source audit](../input/quintic-chain-source-audit.md). Changes are limited to this banner and the explicitly recorded character repair, if any; scratch no-write statements and earlier research status describe the original frozen checkpoint.

2026-10-07 UTC. Ising 3.3.3. Reviewer: old-unit/source auditor. This is a separate scratch review; no author, peer, repository or index file was modified.

The reviewed author is audit-native/mixed-block-probe/appell-schur-layer-budget.md, exactly 16,619 bytes / 234 lines, SHA256 cca8ca5cf62fe7dcd3b137b1dc1219fc8bd193819e0c746779ae4ffb8f4db3fe, Git blob 87ed0b5dad372aec60bc1516036bcd9955f3ad96. I read all AP1–AP19 and the scope/source sections, independently recomputed every inequality, and checked the bound sources below. No numerical experiment is a premise.

**Verdict:** no mandatory mathematical correction. AP9 and AP11 give a dimension-independent factorial upper bound for a representative and the true top-coefficient Schur Gram. AP15–AP18 give genuine drop-frame and mixed-block bounds uniform under the stated Ising pins. Their growth is insufficient for the raw-degree tail criterion. The argument neither makes Appell polynomials orthogonal nor supplies a degree-dependent heat-bath gap. The original conditional-posterior sufficiency, positive critical fourth amplitude, fixed-power full limit and special conformal issues remain open.

Independence disclosure: I did not author AP. I am the author of the cited RY reduction and previously reviewed DS; this review therefore does not pretend that its recheck of RY is a new nonparticipating review of that source. The new AP construction, Poincaré induction, coefficient-metric projection and all-pins application were independently reconstructed here.

## RAP1. Exact source identities and reading boundary

All paths below are relative to /workspace/scratch/321656ef29d0. The five source files and author were independently rehashed; exact identities and manifest matches are also in source-identities.json beside this review.

| Source | Exact identity | Reading and adopted role |
|---|---|---|
| DS, own work/all-degree-top-schur.md | Commit 124453281b0ab0f722675717893e5a2ae3d5ed6f; blob e22e910d7f158c69dfa4bef3f0b7822006c440e9; 12,242 bytes / 226 lines; SHA256 99cf107f00ed37c00b406a1d0ad5c31f60ebd1d6461809271d5636a1a8e66d05 | Complete adopted proof read immediately before this review during SB work; prior independent DS audit retained. Its top-coefficient lower bound is rederived at the required interface in RAP5. |
| CR, own work/covariance-row-pruning.md | Commit 73ca70965e348c913d0c0a171b408850c8f5e9bb; blob a72b5e51e9a30c9aa5f7f75e45c3d9eae2aad433; 22,312 bytes / 418 lines; SHA256 d7559e5395eacc54fd324898d7e75862651641f3d7f9b5a55e5adfccbf284a07 | Fresh lines 1–185, covering CR1–CR13 and proofs. Only CR5–CR8 supply the normalized pin influence and retained-class constants. No new full primary DSS proof audit is claimed. |
| RA, audit-native/raw-degree-tail-probe/single-coordinate-raising-certificate.md | Blob 69a97935846aab190f7358c29a066ba088aaea87; 9,130 bytes / 165 lines; SHA256 5d40a050e9ba2a2f43e8a859df82ed129f42d2aa68b7ba14a9fbe033af09953c | Complete fresh read. Range, contraction and involution identities are the only needed facts; they are rechecked in RAP8. |
| RY, audit-old/raw-degree-tail-probe/raising-reordering-reduction.md | Blob af4189eb18131f8afc080ee3d5d43c4a230fc33a; 16,266 bytes / 287 lines; SHA256 b8e5d58fd52b6b596574d7261494824346bdf5ab4bfdbc67216a9fbf0011d5e7 | Previously authored and fully read, with separate native review; fresh lines 1–212 cover the exact mixed algebra, full-form reciprocal criterion and first-layer interface. No new dependence on the later reciprocal-law argument. |
| HF, audit-native/raw-degree-tail-probe/schur-field-hessian.md | Blob a6cbd7654161569aa0bba18468a1538de6cf9610; 8,361 bytes / 119 lines; SHA256 c4bed2d0cf1207b16ce042489adea2ff5a023648af9f38b2517e2e6ac299b9cb | Complete fresh read. Scope warning only; not a mathematical premise for AP9, AP15 or AP18. |

The own work paths in the table are under ising-model/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/. These source roles do not import an unproved all-layer comparison, a higher-order spectral theorem or the withdrawn auxiliary-field shortcut.

## RAP2. Same-law Poincaré input and actual pin class

For each full-support finite law, conditioning on all spins except \(v\) writes \(f=a+\sigma_v b\), with \(b=\partial_v f\). Therefore
\[
E\operatorname{Var}(f\mid\sigma_{-v})
=E[(1-m_v^2)(\partial_vf)^2].
\]
The direction \(1-m_v^2\le1\) gives AP3 from the stated rate-one-per-site spectral gap. There is no missing factor of two: \(\partial_v\) is the half difference, and the heat-bath form has one conditional variance per coordinate.

For the actual application, first fix the independent retained mask \(T\). The original symmetric off-diagonal majorant \(K\) has both row and column sums at most \(q<1\). CR5 gives a normalized half-jump bound after arbitrary previous pins. Applying it after fixing all remaining observed spins except the updated site and one changed site shows that the actual one-site TV influences of every further pinned marginal are bounded by the corresponding submatrix of \(K\).

The direction of the Dobrushin indices matters. For a coupled disagreement vector \(d\), a rate-one update at site \(i\) produces disagreement with probability at most \(\sum_j c_{ij}d_j\). Thus
\[
\frac{d}{dt}E\sum_i d_i
\le-E\sum_i d_i+\sum_j\left(\sum_i c_{ij}\right)Ed_j
\le-(1-q)E\sum_i d_i.
\]
This uses the column bound; symmetry of the majorant supplies it even if the actual influence matrix is not symmetric.

The coupled semigroup contracts the Hamming-Lipschitz seminorm by \(e^{-(1-q)t}\). Every nonconstant eigenfunction on this finite full-support cube has positive seminorm. Applying the contraction to an eigenfunction with eigenvalue \(\lambda>0\) gives \(\lambda\ge1-q\). Finite reversibility and spectral decomposition then give \(g_0=1-q\), uniformly in every allowed pin pattern.

The allowed patterns fix coordinates within the original retained \(T\). The original whole-\(T\) row, including already pinned sites, is the bound used for complete conditional means. One cannot replace it by only the smaller remaining row when estimating an absolute mean, nor add arbitrary hidden pins while retaining the CR constant without new verification. DS permits more pins than CR; the application uses their common class.

## RAP3. Formal squarefree extraction is exact

The denominator \(Z(z)\) in AP5 has constant coefficient one, so it has a formal inverse without any analytic assumption. Every squarefree coefficient uses only finitely many coefficients of this inverse. Terms involving a repeated formal coordinate cannot contribute.

The numerator's top spin term contributing to \([z_S]\) is \(\sigma_S\), with coefficient one. Every other contributing numerator monomial is a strict subset of \(S\); the inverse coefficients are fixed moments of the same law. Hence \(A_S-\sigma_S\in V_{|S|-1}\), and \(A_S\) depends on no spin outside \(S\).

Expectation is a coefficientwise finite operation, so \(E\mathcal A=Z/Z=1\) gives centering for nonempty \(S\). The denominator is independent of the spin argument. For \(v\in S\),
\[
\partial_v\mathcal A
=\frac{z_v\prod_{u\ne v}(1+z_u\sigma_u)}{Z(z)}.
\]
To extract \([z_S]\), the explicit \(z_v\) forces all remaining factors to use exponent zero in that coordinate. Setting \(z_v=0\) leaves precisely the coefficient \(A_{S\setminus v}\) defined using the same law's remaining moments. This proves AP6; it is not a conditional-law identity.

For a biased two-spin law, for example,
\[
A_{\{1,2\}}=\sigma_1\sigma_2-m_1\sigma_2-m_2\sigma_1
+2m_1m_2-G_{12},
\qquad \partial_1 A_{\{1,2\}}=\sigma_2-m_2.
\]
This check displays the moment terms that would be lost by treating the denominator as changing with the spin.

## RAP4. The factorial recursion uses no hidden orthogonality

Suppose the order-\((d-1)\) Appell combinations satisfy the coefficient bound with \(u_{d-1}\). For each fixed \(v\), \(\partial_vp_b\) is such a combination in the same law, with coefficients \(b_{R\cup v}\) on subsets \(R\) not containing \(v\), and zero on the other subsets. Centering of \(p_b\), AP3 and the induction hypothesis give
\[
\|p_b\|_\nu^2
\le g^{-1}u_{d-1}\sum_v\sum_{S\ni v}b_S^2
=d g^{-1}u_{d-1}\|b\|_2^2.
\]
The base case \(d=0\) is the norm of a constant, \(u_0=1\). At \(d=1\) its derivatives are constants, as required; they need not be centered. Thus \(u_d=d!g^{-d}\) is correct, with no dimension factor.

The argument never asserts pairwise orthogonality of the \(A_S\), orthogonality across degrees, or a gap \(d g\) on their span. Reusing the same ordinary gap at each stage is legitimate and is exactly the source of the factorial loss.

## RAP5. True Schur complement and the imported lower bound

Full support makes all raw monomials linearly independent as functions. Consequently \(Q_d\) in AP10 is a bijection from the top coefficient space onto \(E_d=V_d\ominus V_{d-1}\), and
\[
b^{\mathsf T}\mathbb S_db
=\inf_{L\in V_{d-1}}\|\sigma_b+L\|_\nu^2,\qquad
\sigma_b=\sum_{|S|=d}b_S\sigma_S.
\]
Since \(p_b\) is one admissible representative of this top coefficient class, taking it in this infimum proves AP11. This is why Appell nonorthogonality is harmless for the upper bound.

DS provides the other direction only for its specified bounded-degree Ising setting (or when that lower bound is separately assumed). Its auxiliary allocation is on the original graph, not an alleged pair graph of the observed marginal. For each prescribed top subset \(S\), selecting its \(d\) vertices and excluding at most \(Dd\) neighboring observed vertices has probability at least \(\theta^d(1-\theta)^{Dd}\). On that event its occupied blocks have total size exactly \(d\). After conditioning on every hidden vertex and all other blocks, comparison with uniform spins costs at most \(e^{2DJ_*d}\). Distinct top allocations retain orthogonal top monomials in that comparison; all lower raw degrees are eliminated by the infimum.

Averaging the allocation gives
\[
\mathbb S_d\succeq
\{\theta(1-\theta)^D e^{-2DJ_*}\}^d I.
\]
With \(\theta=1/2\), this is precisely the \(c^d\) in AP12. Original spin pins do not raise the degree or coupling bound, and the conditioning argument includes hidden-spin marginalization. For the actual nearest-neighbor critical graph, \(D=6\) gives \(c=2^{-7}e^{-12\beta_c}\).

An arbitrary full-support law with a gap alone has AP9 and AP11, but need not have this particular DS lower constant. AP's general finite statements are correctly conditional on both displayed inputs when the latter is used.

## RAP6. Projection energy and coordinate multiplicity

Let \(I_v\) index the degree-\(d\) subsets containing \(v\), and let \(J_v\) denote their coordinate inclusion. Multiplication by \(\sigma_v\) raises the degree of a term not containing \(v\) and lowers that of a term containing \(v\). It follows that
\[
Q_d\operatorname{range}J_v
=(V_{d-1}+M_vV_{d-1})\cap E_d=D_{v,d}.
\]
The subspace on the right already includes the lower-degree space before intersection; hence its projection onto \(E_d\) agrees with that intersection. No change of the drop space is being made.

For \(f=Q_dx\), the least-square normal equations for its projection \(Q_dJ_vz\) are
\[
(J_v^*\mathbb S_dJ_v)z=J_v^*\mathbb S_dx.
\]
Their exact projected energy is AP14. The principal block is bounded below by \(c^d I\), so its inverse is bounded above by \(c^{-d}I\). Summing gives
\[
\begin{aligned}
\sum_v\|P_{D_{v,d}}f\|_\nu^2
&\le c^{-d}\sum_v\|(\mathbb S_dx)_{I_v}\|_2^2\\
&=d c^{-d}\|\mathbb S_dx\|_2^2
\le d c^{-d}u_d\,x^{\mathsf T}\mathbb S_dx.
\end{aligned}
\]
The equality uses exactly \(d\) occurrences of each degree-\(d\) coefficient. The last step is the spectral inequality \(\mathbb S_d^2\preceq u_d\mathbb S_d\), valid because \(\mathbb S_d\) is positive definite. This proves the genuine Hilbert-space frame bound, not a Euclidean-coordinate projection substitute. The trivial bound by \(nI\) is also valid. AP15–AP16 have the stated constants.

## RAP7. The actual covariance refinement

After any allowed pins, ferromagnetism gives nonnegative covariances and the normalized DSS bound gives
\[
\operatorname{Cov}_\nu(\sigma_i,\sigma_j)
=\operatorname{Var}_\nu(\sigma_j)
\frac{E_\nu[\sigma_i\mid\sigma_j=1]-E_\nu[\sigma_i\mid\sigma_j=-1]}{2}
\le K_{ij}.
\]
The diagonal is at most one. For a signed coefficient vector, applying the nonnegative scalar majorant to its coordinatewise absolute value and the symmetric row bound gives covariance operator norm at most \(1+q\).

Therefore the order-one Appell bound is \(u_1\le1+q\). Applying the same recursion for orders two and above gives \(\widetilde u_d=d!g_0^{-(d-1)}(1+q)\), exactly AP17. This is no greater than \(d!g_0^{-d}\), since \((1+q)g_0=1-q^2\le1\). It is uniform after the same pins, but it remains factorial in degree.

## RAP8. Mixed-block bound, including preservation after pins

Raw-degree multiplication is tridiagonal for every full-support law: if \(f\in E_i\), then \(M_vf\in V_{i+1}\), and its pairing with \(V_{i-2}\) vanishes because \(M_vV_{i-2}\subset V_{i-1}\). Thus \(M_v=C_v+C_v^*+B_v\).

The range of \(C_v:E_{i-1}\to E_i\) is \(D_{v,i}\), and its operator norm is at most one. Hence \(C_vC_v^*\preceq P_{D_{v,i}}\), giving \(N_i=\sum_vC_vC_v^*\preceq a_i I\). Only this upper comparison is needed; the single-coordinate lower conditional-variance bound is not being mistaken for a sum bound.

For \(h=(h_v)\in\bigoplus_vE_r\), define the creation synthesis map \(\mathcal A h=\sum_v C_vh_v\). Since \(\mathcal A\mathcal A^*=N_{r+1}\),
\[
\sum_{u,v}\langle h_u,C_u^*C_vh_v\rangle
\le a_{r+1}\sum_v\|h_v\|^2.
\]
For the reordered form, without assuming positivity,
\[
\begin{aligned}
\left|\sum_{u,v}\langle h_u,C_vC_u^*h_v\rangle\right|
&=\left|\sum_{u,v}\langle C_v^*h_u,C_u^*h_v\rangle\right|\\
&\le\frac12\sum_{u,v}
(\|C_v^*h_u\|^2+\|C_u^*h_v\|^2)\\
&=\sum_u\langle h_u,N_rh_u\rangle
\le a_r\sum_u\|h_u\|^2.
\end{aligned}
\]
Compressing \(M_v^2=I\) to \(E_r\) gives
\[
C_v^*C_v+C_vC_v^*+B_v^2=I.
\]
The first two positive terms therefore have sum at most \(I\), and their difference \(K_{vv}\) has norm at most one. Subtracting its diagonal from the full commutator form proves AP18 with \(a_{r+1}+a_r+1\).

This proof remains valid when pins make \(B_v\ne0\); it neither deletes \(B_v\) nor sums its norm at a cost hidden in the constant. Also \(K_{uv}^*=K_{vu}\), so the full block quadratic form is real even when an individual off-diagonal block is not self-adjoint. The alternative \(2(n-1)\) follows from \(\|K_{uv}\|\le2\) and \(2xy\le x^2+y^2\). For \(r=0\), the block entries are the pinned covariances, whose off-diagonal majorant gives \(L_0\le q\).

## RAP9. Exhaustion and the exact stopping boundary

For a fixed finite observed set and pins, finite energy keeps each pin event's probability positive uniformly in the outer volume. Joint moments and conditioned moments converge in the prescribed Gibbs exhaustion. Formal Appell coefficients involve only finitely many moments; fixed raw Grams remain positive definite, and their inverses and projections are continuous in these entries. Thus the finite inequalities pass with the same \(c,g_0\). This is not a simultaneous convergence assertion for growing optimal coefficients, degree or observation sets.

For a random independent mask, one first conditions on its realized finite set. The deterministic estimates then hold on each allowed realization with uniform constants. Their use requires no moment control of optimal coefficients. Fixed pin patterns may be averaged after applying their uniform estimate. An adaptive selection event that reveals additional information is not automatically the same pinned law; no such extension is used.

The dimension-independent frame bound supplied here is
\[
d_i=\frac{i\,i!}{(cg_0)^i}.
\]
Its reciprocal series \(\sum_i(cg_0)^i/(i\,i!)\) converges. Replacing it by the AP17 refinement changes only a fixed factor. Consequently the RY harmonic degree weights remain bounded; the product weights also remain bounded because their logarithmic increments are comparable to \(1/d_i\). The cap by \(n\) supplies no uniform divergent weight as \(n\) grows. This is a limitation of this proved bound, not a counterexample to a stronger possible actual frame estimate.

Finally the exact three-leaf Ising star check is valid. With \(t=\tanh J\), the observed pair correlations are \(t^2\), so the formal construction gives
\[
A_{123}=\sigma_1\sigma_2\sigma_3-t^2(\sigma_1+\sigma_2+\sigma_3),
\qquad
E[A_{123}\sigma_1]=t^2-t^2(1+2t^2)=-2t^4.
\]
Taking \(2t^2<1/2\) places this actual finite nearest-neighbor marginal in the weak-row regime while preserving nonorthogonality. It rules out identifying these representatives with \(E_3\), but does not rule out a stronger true-Schur or Jackson theorem. HF's polynomial-squared optimizing tilt is likewise not an ordinary linear-field Ising tilt, and AP does not apply DSS to it.

The accepted new scope is the finite-layer Appell/Schur/frame budget and its all-pins actual application, with its explicit factorial limitation. No new critical non-Gaussian lower bound or completion of the original scaling problem follows from this review.
