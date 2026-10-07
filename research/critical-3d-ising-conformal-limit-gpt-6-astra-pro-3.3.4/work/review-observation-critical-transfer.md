# Independent review of the actual critical observation transfer

2026-10-07 UTC, batch 11. Reviewer: entropy11; author of the reviewed manuscript: observation11.

**Verdict: PASS for the finite operator, complete Gaussian cubic, retained-mask Gram, and obstruction statements, with the source and limit boundaries below.** Four textual scope defects found during review have been corrected and read back. This review does not establish the original non-Gaussian conformal scaling limit.

## 1. Reviewed object and independence

The reviewed object is [observation-critical-transfer.md](observation-critical-transfer.md), OC1–OC36, read completely. The final reviewed mathematical version has **34,718 bytes**, SHA256 **d741f5c62b88db8ea26808c3307829f89f7e99184b901fa018196c7f675d6067**, Git blob **6279eff8d6cbe2a07497fbffde17270511c9b711**. This identity is taken before any publication-status-only edit.

The reviewer independently reconstructed the weighted Schur estimates, the finite matching argument behind the sixth-cumulant estimate, the complete Gaussian Gram and Schur calculation, the highest-degree coercivity application, and the independent-star counterexample. The author supplied neither this review's calculations nor its verdict. The review also read the complete [checker](../check/observation_critical_transfer.py) and independently reran a scratch copy using the prescribed Python runtime.

The checker reviewed here has 10,976 bytes, SHA256 **347b19aed3e2d3ef850f2badfc5b4b5d22539632345a96478dbad09d7794c9f5**, blob **2c444f3b0a8524032f5b3c8183df745c8df4cde0**. Its [result](../check/observation-critical-transfer-result.json) has 4,006 bytes, SHA256 **1a185109a73f003cb9196930da74d7e8e476010761450df5a5bdf6f10d350bf1**, blob **0e5d3e5bf04c9bc02412a11e5189dfce88c19200**. The independently regenerated result is byte-identical. No manuscript or repository result was written by the rerun.

Peer sources are fixed at commit **047b2744f581ba861fe41424c559588792a20d72**, tree **bc88bef97e666436be5d298f290f406115721d8a**. For the finite source dependencies, this reviewer directly read NK's finite derivation through NK17, including the complete NK2–NK12 argument, and the complete TC1–TC19 manuscript:

| Source in unit 3.3.3 | Bytes | Git blob | Review depth here |
| --- | ---: | --- | --- |
| work/normal-ordered-kernel-notes.md | 21,442 | e4a9eca0aedf192fd9c89cd0ad86eaf42a26c2dd | The finite recursion, matching, repeated-label and operator inputs used here; no new audit of its later continuum programme |
| work/top-degree-coercivity.md | 14,921 | be7bca1c15dbf8e7068a0b2c58477f6137893e6f | Complete main text and independent reconstruction of the degree-three quotient argument |

Their SHA256 values are respectively **97d7b2febbdd6d31fa9669060573a44573bd4aa1bf7dcc559b03f9d814cd29d2** and **21010b565ec1abc29e9fa604f21c32d80767951c5ebc92475265adf8db4d652c**. Exact source copies and the review rerun record are retained in scratch for batch integration.

The OC1–OC6 susceptibility and AL statements remain attributed imports with the exact interfaces printed in OC. This review recomputed their displayed deductions and strength powers; it does not claim a new full-paper audit of Duminil-Copin–Panis, Aizenman–Duminil-Copin, AL, or the CR posterior theorem. Similarly the Gaussian normal-ordering formulas were reconstructed directly, rather than treating the peer CG review status as evidence. The older own SO/WT results retain their existing audit boundaries.

## 2. Corrections required before this verdict

The first complete reading was of the 33,669-byte version with SHA256 **d8e5a49517184c34f911cc2491f3bbe293a9f3d3c07982a569824db22eb00890**. The following corrections affect stated applicability, even though none changes the displayed operator or gain formulas.

1. **Zero weights in weighted Schur.** For nonnegative weights \(p,q\), the inequalities \(Lq\le Ap\), \(L^*p\le Bq\) do not constrain a block on which both weights vanish. For example \(p=q=0\) and \(L\ne0\) satisfy those inequalities. The manuscript now separately requires zero-weight rows and columns of \(L\) to vanish, and proves this in OC8 and each OC9 application. Root independently reported the same issue.
2. **Scope of the pruning target.** OC32 uses a spin-linear target and the positive absolute-coefficient envelope \(X_{\rm abs}\); it is not a statement for every odd \(L^2\) target admitted in the preceding Gaussian calculation. The final text states this distinction.
3. **Scope of the pruning limit.** The arrow to zero in OC32 holds for the original positive source OC15, whose absolute-source variance is uniformly bounded. A general signed source family needs the additional condition \(\varepsilon_N\operatorname{Var}(X_{\rm abs})\to0\). A bound on \(\operatorname{Var}(X)\) alone does not imply this.
4. **Positive cone in the mixed fourth inequality.** OC36 now explicitly requires the original positive spin-linear magnetic source and a nonnegative profile \(h\). The displayed fourth-root comparison is not being asserted for arbitrary signed observed linear forms.

Corrections 1, 2 and 4 were read back in the 34,491-byte intermediate version, SHA256 **ae40e7800055565b5e29171b9569df366285bcb2eeeb6ccf01a463407baec921**. Correction 3 was added afterward and separately read back in the final version identified above. The checker and its mathematical formulas were unchanged.

## 3. Susceptibility and actual normalization: checked deductions, credited inputs

OC1 concerns
\[
\chi_R=\sum_{|x|_\infty\le R}E_{\mu_{\beta_c}^{\rm f}}\sigma_0\sigma_x
\]
in the prescribed infinite free state. It is not a finite free-box susceptibility estimate. This boundary is necessary later when the actual observation normalization is compared with finite-volume covariances.

Given the printed primary interfaces
\[
q(n)\ge\frac{c}{\chi_{4n}+nH_{4n}},\qquad
H_N=\sum_{k\le N}(k+2)q(k),\qquad
\frac{\chi_L}{L^2}\le C\frac{\chi_K}{K^2}\quad(L\ge K),
\]
and the stated MMS/infrared consequences, the deductions in OC1–OC3 are valid. In particular shell counting gives \(q(n)\le C\chi_{4n}/n^3\), while splitting \(H_N\) at order \(\sqrt{\chi_N}\) yields \(H_N\le C\sqrt{\chi_N}\). The case where the split exceeds \(N\) is harmless because the infrared estimate directly gives \(H_N\le CN\le C\sqrt{\chi_N}\). Writing \(X=\chi_{4n}\) gives
\[
n^3\le C(X^2+nX^{3/2}),\qquad X\le Cn^2,
\]
and therefore \(X\ge cn^{4/3}\).

For the strict refinement let \(a_K=\chi_K/K^2\). The splitting estimate
\[
H_N\le H_K+C\sqrt{a_K\chi_N}
\]
uses \(K\) fixed before \(N\) tends to infinity. If \(r=(\chi_N/a_K)^{1/2}>N\), the direct tail bound \(Ca_KN\le C\sqrt{a_K\chi_N}\) supplies that case. A bounded subsequence of \(\chi_N/N^{4/3}\), combined with sliding infrared, forces \(a_K\to0\) on the full tail. First sending \(N\to\infty\), then \(K\to\infty\), gives \(H_N=o(\sqrt{\chi_N})\). At \(n=\lfloor N/4\rfloor\) on the alleged bounded subsequence, both \(X^2\) and \(nXH_{4n}\) are \(o(n^3)\), contradicting the lower inequality. No quantitative divergence rate follows.

The stated SO conversion \(\lambda_N\ge c_\rho\chi_{\lfloor N\rfloor}/N\) then gives \(\lambda_N/N^{1/3}\to\infty\). The actual finite covariance norm bound uses its positive quadratic-form structure together with an absolute coefficient envelope under \(G_H\le G_\infty\). It does not infer Loewner ordering from entrywise ordering of arbitrary matrices.

The schedule in OC6 is consistent:
\[
\alpha_N=N^{-1/6}\sqrt{\log(2+N)},\quad
\frac{\varepsilon_N}{\alpha_N}
=o\!\left(N^{-1/6}\sqrt{\log(2+N)}\right),
\]
and, since \(\lambda_N\le C N\),
\[
\frac{\lambda_N/N^2}{\alpha_N^2}
=O(N^{-2/3}/\log(2+N)).
\]
This checks the claimed \(O(N^{-1/6}\sqrt{\log(2+N)})\) error for the specifically credited AL three-test comparison. It provides no comparison of the complete sparse cubic optimum. The Gaussian standard-deviation and \(\Gamma_{\lfloor N\rfloor}\) denominators are compared by bounded ratios, not identified.

## 4. Weighted Schur: all crossing types and the zero-support issue

Let \(k\ge0\) be symmetric on the finite positive measure space and let its row integrals be bounded by \(R\). Symmetry gives the same column bound, so its integral operator has norm at most \(R\), without positive semidefiniteness.

For a nonnegative kernel \(L\) and positive-on-support weights \(p,q\), Cauchy–Schwarz applied to
\[
L(x,y)|f(y)|
=\sqrt{L(x,y)q(y)}
 \sqrt{L(x,y)/q(y)}\,|f(y)|
\]
followed by integration against the second Schur inequality proves \(\|L\|\le\sqrt{AB}\). The added zero-row/column premise permits restriction to this support. Its necessity is recorded in §2 above.

### 4.1 The one-to-three four-point majorant

For the minimum \(M\) of the three pairing products in OC8, let \(q(\mathbf y)\) be the minimum of the three internal covariances. Integrating \(x\) and selecting the product corresponding to this minimum gives
\[
\int M(x;\mathbf y)\,d\mu(x)\le Rq(\mathbf y).
\]
The other weighted integral is bounded by the path
\[
\int k(x,y_1)k(y_1,y_2)k(y_2,y_3)\,d\mu^3\le R^3.
\]
If \(q(\mathbf y)=0\), one pairing product is identically zero in \(x\), so the entire column of \(M\) vanishes. Thus the corrected support condition applies, giving \(\|M\|_{1\leftarrow3}\le R^2\). This is an operator bound and applies to signed test tensors by absolute-value domination.

### 4.2 The three-to-three six-cycle majorants

A cycle on six labelled positions split into two triples has two, four, or six crossing edges. Permutation within each triple is unitary. None of these types may be omitted.

For six crossings, every integration variable has exactly two square-root covariance factors. Cauchy–Schwarz bounds its integral by \(R\); row and column bounds are \(R^3\).

For four crossings, the representative
\[
x_1x_2y_1x_3y_2y_3x_1
\]
uses \(p=\sqrt{k(x_1,x_2)}\), \(q=\sqrt{k(y_2,y_3)}\). Integrating \(y_1\) costs at most \(R\); the remaining expression is
\[
\left\langle\sqrt{k(x_3,\cdot)},
K\sqrt{k(x_1,\cdot)}\right\rangle\le R^2.
\]
Both vectors have norm at most \(\sqrt R\). The resulting weighted row is bounded by \(R^3p\). Interchanging the two triples, or doing the corresponding two integrations explicitly, gives \(R^3q\) for the column.

For two crossings, the representative
\[
x_1x_2x_3y_1y_2y_3x_1
\]
uses the square roots of the two internal paths for \(p,q\). The weighted row divided by \(p\) is
\[
\left\langle\sqrt{k(x_3,\cdot)},
K^2\sqrt{k(x_1,\cdot)}\right\rangle\le R^3.
\]
The column calculation is identical after exchanging the triples. In both cases every factor causing a Schur weight to vanish is also a factor of the cycle kernel, so the required row or column does vanish.

This proves OC9 for all sixty labelled cycles, including the two-crossing case. No factorization into three cross covariances, Hilbert–Schmidt bound, or diagonal-volume estimate enters.

### 4.3 Measurable extension

On a bounded window with its stated measure, or more generally a sigma-finite measure space, the extension can be made explicit. Exhaust by finite-measure sets and truncate \(k\) by bounded nonnegative symmetric kernels increasing to \(k\). Every truncated kernel has row bound at most \(R\). The integral proofs above and the zero-support checks apply unchanged. For nonnegative \(L^2\) test functions, monotone convergence passes the uniform bilinear estimates to the limit. Decomposing signed functions and using the resulting bounded bilinear form constructs the corresponding \(L^2\) operator. This requires neither square integrability of the kernel on the product space nor a trace-class covariance.

The conditional continuous statement in OC is therefore sound: already identified same-law cumulant densities dominated by these kernels yield bounded split cumulant operators. A covariance envelope \(|x-y|^{-p}\), \(0<p<2\), on a bounded two-dimensional window has finite row integral. This observation does not identify an actual limiting trace, prove the density assumptions, or pass microscopic lattice kernels strongly to those operators.

## 5. Finite Ising input, matching combinatorics, and repeated labels

The finite four-point estimate is the ordinary zero-field ferromagnetic current inequality. The repeated-label extension is legitimate: replace each formal label by its own leaf, condition on the original spins, and give every leaf the same positive edge coupling \(L\). Every term homogeneous in the formal labels is multiplied by \((\tanh L)^m\). Division gives the repeated-label statement, including coincident original sites. One must keep the labels distinct during the finite combinatorial argument.

For six labels, the NK recursion gives the rearrangement printed in OC:
\[
U_6=D-A_1-A_2-C+2W^{\neg12}.
\]
Here \(0\le D\le A_1\), and \(A_1,A_2,C\) each lie in \([0,W^{\neg12}]\). Consequently the expression lies between \(-W^{\neg12}\) and \(2W^{\neg12}\), which implies the safe symmetric bound used in OC. The three sums are bounded by the same twelve matching products because each matching avoiding \(12\) has a unique edge incident to \(1\), a unique edge incident to \(2\), and a unique edge entirely within the remaining four labels. This also checks their multiplicities.

For arbitrary nonnegative weights on the fifteen perfect matchings, the threshold
\[
t=\min_e\max_{M:e\notin M}w_M
\]
has the required property: the family of matchings with weight at least \(t\) has no common edge. A pairwise edge-intersecting family of matchings on six labels does have a common edge. Indeed two different members sharing \(12\) leave the complementary pairings \(34,56\) and \(35,46\), up to relabelling; a third matching avoiding \(12\) cannot meet both, since each candidate chosen edge from the first pair intersects every candidate from the second pair. Thus the threshold family contains two edge-disjoint matchings. Their union is a six-cycle, with product weight at least \(t^2\). This proves the stated factor \(576=4\cdot12^2\), including the trivial \(t=0\) case.

There are \((6-1)!/2=60\) unoriented cycles. Taking square roots, replacing the square root of a sum by the sum of square roots, and using OC9 yields
\[
\|U_{3,3}\|\le24\cdot60\,R^3=1440R^3.
\]
For the \(2+2\) split, \(2\min\) is bounded by the sum of the two cross-pair kernels, giving \(2\|K\|^2\). The \(1+3\) split uses OC8. Positive density scaling \(s_i\sigma_i\) preserves every labelled homogeneous inequality.

Thus OC10–OC12, including diagonal and repeated labels, follow from the displayed finite source mechanism. The withdrawn higher-cumulant spectator estimate is not used.

## 6. Actual plane weights and the complete Gaussian Gram

The density and cell measure in OC13 are consistent:
\[
\mu_i=N^{-2}\rho_i,\qquad s_i=N/\sqrt{\lambda_N},\qquad
\sum_i\mu_i g_i s_i\sigma_i
=\frac1{N\sqrt{\lambda_N}}\sum_i\rho_i g_i\sigma_i.
\]
They produce exactly the kernels in OC14. The actual row bound gives \(R_\rho\), while the covariance operator is positive with norm at most one. These are distinct facts; the latter improves the \(U_{2,2}\) bound to \(2\).

The review expanded the Gaussian feature using its full covariance \(V_\alpha\). With the ordered symmetric tensor norm and the feature factor \(1/6\), its Gram has:

| Block | Direct expansion |
| --- | --- |
| Linear | \(V_\alpha=\alpha I+\alpha^2C\) |
| Cross | \(\alpha^4U_{1,3}/6\) |
| Cubic pair terms | Six fully crossing pairings, giving \(V_\alpha^{\otimes3}/6\) |
| Cubic fourth-cumulant terms | Nine crossing \(V_\alpha\kappa_4\) terms, giving \(\alpha^4\mathsf S_3(V_\alpha\otimes U_{2,2})\mathsf S_3/4\) |
| Cubic sixth cumulant | \(\alpha^6U_{3,3}/36\) |

Internal contractions are removed by normal ordering. The block formulas hold for arbitrary microscopic coordinate repetitions; an observed Gaussian coordinate cannot be reduced using the underlying spin identity \(\sigma_i^2=1\).

Conditioning on the independent noise is a useful separate check. Terms linear in noise and quadratic in spins have conditional mean proportional to \(C W\), canceled by the \(C\) part of the complete normal-ordering subtraction. Odd spin moments vanish. Therefore the conditional feature is precisely
\[
\sqrt\alpha W(g)+\frac{\alpha^{3/2}}6 I_3(h).
\]
Orthogonality of the first and third Gaussian chaoses, with \(E I_3(h)^2=6\|h\|^2\), gives \(\Gamma_\alpha\succeq M_\alpha\). This is positivity of the complete Gram, not positivity of its cumulant summands.

In the \(M_\alpha\) metric the cross block is \(\alpha^2U_{1,3}/\sqrt6\); the cubic block is
\[
B_\alpha^{\otimes3}
+\frac{3\alpha^2}{2}\mathsf S_3(B_\alpha\otimes U_{2,2})\mathsf S_3
+\frac{\alpha^3}{6}U_{3,3}.
\]
All deviations from the identity are \(O_\rho(\alpha)\), uniformly in the observation dimension, because the three split cumulant operators have uniform norms. This verifies OC18–OC20.

The source formula \((\alpha v,\alpha^3d/6)\) holds for every centered odd square-integrable target independent of the added noise. The target need not be independent of spins. At \(\alpha=1\), the cubic Gram norm bound in the manuscript equals
\[
8/6+1+40R_\rho^3=7/3+40R_\rho^3.
\]
Its adjoint applied to \(X\) is \(d/6\), so the claimed dimension-free source-tensor bound follows by Cauchy–Schwarz. No pointwise bound on \(d\), or Hilbert–Schmidt estimate for the cumulant kernel, was inserted.

## 7. Schur residual, weak-strength estimate, and order of limits

Taking the Schur complement of the linear block gives
\[
S_\alpha=D_\alpha-K_\alpha^*V_\alpha^{-1}K_\alpha.
\]
Its normalized lower bound \(\widehat S_\alpha=6\alpha^{-3}S_\alpha\succeq I\) follows by minimizing the complete inequality \(\Gamma_\alpha\succeq M_\alpha\) over the linear coefficient. It does not follow by dropping terms of unspecified sign.

The exact source residual is
\[
\frac{\alpha^3}{6}
\left(d-\alpha U_{1,3}^*B_\alpha^{-1}v\right).
\]
The normalized Schur subtraction is \(\alpha^4U_{1,3}^*B_\alpha^{-1}U_{1,3}/6\). These two powers independently match OC24. Hence
\[
Q_3^G-Q_1^G
=\frac{\alpha^3}{6}
\langle e_\alpha,\widehat S_\alpha^{-1}e_\alpha\rangle.
\]
Using \(\|\widehat S_\alpha^{-1}\|\le1\), \(\|\widehat S_\alpha-I\|=O(\alpha)\), \(\|e_\alpha-d\|=O(\sqrt{V_*}\alpha)\), and \(\|d\|=O(\sqrt{V_*})\) gives OC25 with error \(C_\rho V_*\alpha\). The constants are independent of \(N,H\) and their observation dimensions.

For the original source, taking the outer free volume first at fixed real \(N\) is legitimate. The observation set is then finite and the magnetic coefficients are absolutely summable. Moment convergence passes all finite Gram and source entries; the strict noise lower bound controls inversion. The subsequent estimate with an arbitrary deterministic \(\alpha_N\to0\) is uniform, so OC26 follows through all real \(N\). This argument does not take an inverse limit in a growing tensor space, prove a limit of \(\|d_N\|^2\), or establish a continuum record law.

OC27 is an integrated original-coupling posterior identity. The full posterior contains the cubic feature space, so its improvement over the optimal linear predictor dominates the cubic gain. The integrand is a difference of two response terms and need not be nonnegative pointwise. The text preserves this distinction.

## 8. The retained-mask Gram and its imported coercivity theorem

The pruning rule bounds each retained off-diagonal covariance row by \(q<1\). For a real vector \(a\),
\[
\left|\sum_{i\ne j}G_T(i,j)a_i a_j\right|
\le q\sum_i a_i^2,
\]
which proves the two-sided linear covariance estimate. This applies to the original Ising marginal on the retained sites without identifying that marginal with any pair-only Hamiltonian.

For the complete cubic block, an unordered coefficient \(b_S\) becomes the ordered symmetric array \(h_{ijk}=b_{\{i,j,k\}}/6\). Its squared tensor norm is \(\sum_Sb_S^2/6\). This verifies that the loose constants in OC29 safely account for all multiplicities. Repeated sites between the two distinct-label triples remain present in the covariance calculation.

The TC coercivity input was independently reconstructed. On the original graph, independently mark observed vertices with probability \(1/2\), keeping components of marked sites of size at most three. Conditional on the exterior, these components are independent Ising blocks with at most three spins and boundary fields bounded by the original degree and coupling. Their densities relative to independent fair spins are uniformly bounded below by \(\gamma=e^{-36\beta_c}\). The quotient norm of a highest-degree polynomial modulo lower degrees is therefore at least \(\gamma\) times its squared Walsh coefficient norm.

Tensor products over occupied conditional blocks make distinct degree allocations orthogonal. A degree-three coefficient can occupy at most three blocks, so \(\gamma^3\) is a safe lower factor. Any fixed observed triple survives the independent marking event when its three vertices are marked and their exterior neighbors are unmarked. Its probability is at least \(2^{-21}\), using degree at most six. Averaging gives the uniform coefficient lower bound
\[
c_3=2^{-21}e^{-108\beta_c}.
\]
Terms involving exterior sites cannot create new degree-three coefficients on the retained block variables; they have lower internal degree and are removed by the quotient projection. This is the reason the statement applies to arbitrary observed subsets despite their generally non-pair marginals.

Infimizing over the complete linear space gives the cubic Schur lower bound. Subtracting covariance contractions from cubic generators only adds linear terms, so it preserves that Schur complement. Finally the exact block inverse, the cross-block upper bound and \(G_T^{-1}\preceq(1-q)^{-1}I\) give a uniform inverse for the complete normal-ordered Gram. Thus OC30–OC31 are valid, including empty coordinate spaces.

This result says nothing comparable about the conditioning of the raw cubic coordinates: the triangular normal-ordering change can have growing norm. Nor does the CR loss of the full posterior prove a loss bound for a complete fixed-degree optimum. OC32, in its corrected source scope, remains a full-posterior statement; every microscopic normal-equation residual would still need separate control for a cubic sparse/Gaussian transfer.

## 9. Independent-star obstruction and positive macroscopic probes

For one three-leaf star, write the center \(s\) as a fair spin and the leaves as \(t_j=s\eta_j\), where the \(\eta_j\) are independent with mean \(r=\tanh J\). This gives
\[
E st_i=r,\qquad E t_it_j=r^2,\qquad E st_1t_2t_3=r^3,
\]
so the distinct-label mixed cumulant is \(r^3-3r^3=-2r^3\).

For \(n\) independent stars, \(X_n=n^{-1/2}\sum_as_a\) has variance one, fourth deficit \(2/n\), and Gaussian convergence of every fixed scalar moment. The leaf covariance normalized by \(L=1+2r^2\) has row sum and operator norm one, independently of \(n\). There are \(6n\) nonzero ordered distinct triples in the mixed source, each of size \(2r^3/(\sqrt nL^{3/2})\). Consequently
\[
\|d_n^{\rm distinct}\|^2=24r^6/L^3
\]
is independent of \(n\). This checks OC33–OC35 directly.

The persistence of the exact cubic gain can also be checked without a small-strength expansion. A normally ordered cubic using two coordinates from one star and one from another is a centered quadratic in the first star times a centered linear in the second. A cubic using three stars is a product of centered linear variables. Such features are orthogonal to the target and to all single-star odd linear/cubic spaces. Therefore the complete optimal predictor is the normalized sum of the identical single-star optimizers, with exactly the same improvement as one star. The full posterior has the same product decomposition.

This is a finite ferromagnetic family of bounded-degree nearest-neighbor embeddable graphs, and its distinct-label mass cannot be dismissed as only repeated-coordinate noise. It is not the full critical cubic-lattice state. In the equivalent probability-measure observation coordinates, uniformly bounded profiles have mixed rank-one amplitudes \(O(n^{-1})\): three observed coefficient factors contribute \(n^{-3/2}\), the magnetic target contributes \(n^{-1/2}\), and the \(n\) stars are summed. The full tensor uses coefficients concentrating on same-star triples and escaping this bounded-profile class.

OC36 therefore has the correct role and, after correction, the correct positive-cone scope. A fixed positive macroscopic mixed amplitude for the original positive source controls its magnetic fourth deficit. The uniform complete tensor or complete posterior improvement need not supply such an amplitude. The star example separates those two certificates while leaving every original critical-lattice target requirement open.

## 10. Independent finite calibration and final scope

The checker was read in full and copied into an independent scratch directory before execution. It uses exact rational arithmetic, direct spin summation, and exact Gaussian moments. The run passed **2,177 exact assertions**, comprising four weighted kernels, nine complete Gaussian Gram records and four independent-star sizes. The weighted kernels include zeros and a non-positive-semidefinite example; the Gram records include repeated coordinates. Exact feature expansion is compared with every block and source coefficient, and the complete projection is independently compared with its Schur expression. The regenerated result is byte-identical to the recorded result.

The review separately checked the proofs because a finite enumeration cannot establish dimension-free estimates, an infinite-volume limit, or the stated conditional measurable-kernel extension. No critical nonvanishing amplitude is measured by this checker. The author's recorded correction from an integer empty-product seed to an explicit rational identity is consistent with the present exact code.

The reviewed advance is a uniform complete Gaussian cubic variational theorem at the actual spectral observation normalization, together with an every-retained-mask normal-ordered Gram bound and a real finite-model obstruction to interpreting the full tensor as a macroscopic non-Gaussian certificate. AL's all-real selected-test improvement, CR's pruning budgets, NK's finite six-cycle estimate, CG's noise-chaos mechanism, and TC's highest-degree coercivity remain separately credited.

No step proves a positive original-source fourth amplitude, a pure-power normalization with a fixed exponent, uniqueness of the field law through all real meshes, identification of a limiting trace, the full strong Schwartz-moment limit, or special conformal covariance. A new geometric argument excluding microscopic concentration, or extracting a fixed bounded positive probe, remains necessary for the original goal.
