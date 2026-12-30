# Nonparticipant review of the directional allocation Laplace theorem

Unit: Ising 3.3.6. Reviewer: energy contributor. Author: research coordinator. Verdict: **PASS** for the complete DL1–DL18 manuscript, its signed-direction and repeated-label statements, and its actual critical fixed-source and fixed summable-source scopes. No mathematical amendment is requested.

Reviewed [allocation-directional-laplace.md](../../../../near-complete-posterior-continuation/own109-intake/sources/peer336/work/allocation-directional-laplace.md), submitted mathematical SHA-256 `95485aea9c07a76fdf077ee9ae97f2824f657d7d09aefde955b276472ead07a2`. The complete file was read and the current-pairing inequalities, connected Gaussian comparison, matrix factors, all constants, convergence domains, deterministic tilt and limits were independently reconstructed. No numerical computation or new graph check was needed.

The reviewer did not develop this proof. The reviewer separately developed the preceding Gaussian-observation flow; that shared source framework does not constitute participation in the new directional comparison. The BSC all-order coefficient hierarchy is disclosed parallel development, and was not used as a substitute for independently proving the coefficient inequalities in this review. This is one full nonparticipant review.

## 1. Retained original-source inputs

The original source definitions were checked against the separately reviewed [query-bridge.md](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/query-bridge.md), SHA-256 `a9f3af045f852f2c87d4365bc8604020bc201e51a20cce74cce7cc3c7be43bca`, and current-color-source.md, SHA-256 `24da9c6e407f2de5de428c34322a5eda527beb3ccbc50b7560e47d560530b5fa`. Their relevant source definitions and actual critical source passage were reread. Their previously audited graphical-coupling ancestry is retained, not counted as a new full primary-source review here.

Conditional replica interchange preserves the allocation and equates the two conditional source-square expectations. Therefore the previously normalized common density is exactly
\(m=E(X^2\mid q)/C\), while the odd source function is \(d=E(XX'\mid q)/C\). Global second-replica flip proves the even/odd symmetries and the means in DL1. Every later expectation remains under the original two-replica allocation law. Gaussian variables occur only on the upper-bound side of a coefficientwise comparison.

The finite matrix \(G\) is positive semidefinite as a spin covariance matrix. Its entries and the entries \(F_i=E(X\sigma_i)\) are nonnegative by ferromagnetism and nonnegative source weights. Repeated labels satisfy \(G_{ii}=1\). Thus \(c=G\circ G\) is the actual allocation covariance, and the operator hypothesis implies \(u_i^2\leq1\). Zero strengths, disconnected components, singular covariance matrices and \(A=0\) cause no difficulty. The source-aligned assertion is expressly restricted to \(A>0\).

## 2. First-root recursion and the centered physical coefficient

For distinct formal sources with positive source partition function, use an original sourced current and an independent original vacuum current. The union component of the first source meets the source set in an even number of vertices, hence contains another source. Its sum of connection indicators to the other source labels is at least one. For a chosen other label, the switching identity moves precisely that pair between the two currents; the current carrying the chosen pair then connects it automatically. After division by the same vacuum partition functions, this gives the pair product in DL7. If the original source partition function is zero, the left side is zero and the inequality is immediate, without assigning an undefined conditioned current law.

For a repeated occurrence of the first label, its mutual-pair term has factor \(G_{xx}=1\) and equals the original correlation after parity cancellation. The other terms are nonnegative. Repeating the argument recursively covers arbitrary formal lists while retaining all positions in subsequent Gaussian pairing sums. This verifies DL7 including repeated labels.

The key centered step can be written before smearing as

\[
\begin{aligned}
G_{xyS}-G_{xy}G_S
&\leq\sum_{a\in S}G_{xi_a}\,G_{y,S\setminus a}\\
&\leq\sum_{a\in S}\sum_{b\in S\setminus a}
G_{xi_a}G_{yi_b}\,G_{S\setminus\{a,b\}}.
\end{aligned}
\]

The first line applies DL7 with root \(x\) and isolates its mutual pairing with \(y\). Subtracting that very term is legitimate; it is not subtraction of unrelated upper bounds. The second line applies the same root recursion to the remaining label \(y\). Summing \(w_xw_y\) turns the ordered pairs \((a,b)\) into twice the unordered pairs, giving exactly DL8. GKS gives its nonnegative lower side. The argument applies to formal positions even when physical observation labels or source labels coincide.

For the odd list, the first-root recursion with the one extra source label gives DL9 directly. Nonnegative source weights are required in both contractions and are assumed in the manuscript.

For the two independent original replicas, multiplication by a product of allocation bits yields the three identities in DL10. In particular

\[
E[(m-1)q_S]
=\frac{G_S}{C}\big(E[X^2\sigma_S]-CG_S\big),
\qquad
E[dq_S]=\frac{(E[X\sigma_S])^2}{C}.
\]

Thus the first two coefficients survive only at even list length and the third only at odd list length. Their surviving coefficients are nonnegative; the centered even coefficient at length zero vanishes. This also checks that the centered subtraction and both original replica normalizers are retained.

## 3. Coefficientwise Gaussian comparison, including signs and convergence

Take independent centered Gaussian vectors \(\phi,\psi\) of covariance \(G\). Wick pairings give the comparison for the base correlation. For the centered source coefficient, Gaussian integration by pairings gives the exact identity

\[
\operatorname{Cov}\big((w\cdot\phi)^2,\phi_{i_1}\cdots\phi_{i_{2k}}\big)
=2\sum_{a<b}F_{i_a}F_{i_b}
E\!\prod_{j\ne a,b}\phi_{i_j}.
\]

The terms pairing the two source factors to each other have canceled exactly. This is the paired upper expression obtained from DL8. Multiplication by the nonnegative bound for the other replica's correlation gives the centered middle Gaussian comparator in DL11. No potentially negative covariance difference has been upper-bounded by separately subtracting estimates of its terms.

Likewise the one-source Gaussian moment is the fully paired version of DL9. Squaring that nonnegative bound gives the odd two-replica comparator. The normalization of \(Z_\phi,Z_\psi\) is correct because \(E(w\cdot\phi)^2=w^TGw=C\), the original source variance.

With nonnegative probe coefficients, every surviving power-series coefficient is therefore bounded by its indicated Gaussian coefficient. For a signed \(v\), taking absolute values in each expanded formal-position sum bounds it by the same expression with \(|v|\). The even/odd parities permit replacement of \(\theta\) by \(|\theta|\). The base even moment itself is nonnegative, so this also supplies the signed version of DL5.

The finite Ising series is entire. In the stated Gaussian domain, both signs of the bilinear exponential have finite expectation. Moreover the precision matrices of the two tilted Gaussian laws are positive definite, so their polynomial second moments are finite. Therefore the absolute series needed for the base and source comparators are integrable there; for instance \(e^{|\theta||L|}\leq e^{\theta L}+e^{-\theta L}\), and the same bound times the requisite quadratic polynomial is integrable. The coefficientwise inequalities can consequently be summed. This is an actual all-order bound, not a formal Taylor series or an unproved uniform remainder.

## 4. Independent reconstruction of the source-sensitive matrix factors

With \(B=\Gamma^{1/2}D_{u|v|}\Gamma^{1/2}\) and \(e=\Gamma^{1/2}w/\sqrt C\), one has \(B\succeq0\), \(\|e\|=1\), and the claimed Gaussian representation. Singular \(\Gamma\) still has its positive semidefinite square root and causes no inverse of \(\Gamma\) to appear.

Direct expansion gives

\[
\operatorname{Tr}B^2
=\sum_{ij}u_iu_j|v_iv_j|G_{ij}^2
=|v|^TM|v|\leq\kappa^2.
\]

Since \(B\succeq0\), \(\|B\|_{op}^2\leq\operatorname{Tr}B^2\). The first source factor is
\(e^TBe=\sum_i u_i|v_i|s_i\leq\sqrt A\,\kappa\).

The second source factor expands as

\[
e^TB^2e=\sum_{ij}u_iu_j|v_iv_j|\sqrt{s_is_j}\,G_{ij}.
\]

Here \(F_i/\sqrt C=\sqrt{s_i}\) uses the nonnegative original \(F_i\), so no sign has been lost. Set \(T=D_uD_{\sqrt s}G_ID_{\sqrt s}D_u\). Then \(T\succeq0\) and

\[
\|T\|_{HS}^2
=\sum_{ij}u_i^2u_j^2s_is_jG_{ij}^2
=(us)^TM(us)\leq\|us\|^2=A.
\]

It follows that \(e^TB^2e=|v|^TT|v|\leq\sqrt A\,\kappa^2\). This verifies DL13–DL14, including the square root of \(A\) and both powers of \(\kappa\). No replacement of \(\sqrt A\) by \(A\) is justified or made.

Diagonalizing \(B\), the joint tilted standard-Gaussian precision is

\[
\begin{pmatrix}I&-\theta B\\-\theta B&I\end{pmatrix}.
\]

For \(|\theta|\kappa<1\) it is positive definite. Its determinant and inverse give respectively DL15 and the two covariance blocks used in DL17. The square-eigenvalue sum is at most \(\kappa^2\); the elementary finite product inequality \(\prod_j(1-x_j)\geq1-\sum_jx_j\) proves DL16.

For the centered source insertion, subtracting one from the tilted \(e^Tg\) variance uses \(\|e\|=1\) and gives exactly

\[
Z_G\,\theta^2e^TB^2(I-\theta^2B^2)^{-1}e.
\]

The cross insertion is \(Z_G\,\theta e^TB(I-\theta^2B^2)^{-1}e\). Because these matrix functions commute, the resolvent is bounded by \((1-\theta^2\kappa^2)^{-1}\) on each eigenspace. Inserting both source factors and the determinant bound yields the two exponents \(3/2\), with numerators \(\theta^2\sqrt A\,\kappa^2\) and \(|\theta|\sqrt A\,\kappa\), precisely as stated in DL4. The base lower bound follows from the original global-flip symmetry.

For DL5, conditional on the first standard Gaussian vector the bilinear form is normal with variance \(g^TB^2g\). If \(a_j\) are the squared eigenvalues, convexity gives

\[
E\Big(\sum_j a_jg_j^2\Big)^k
\leq\Big(\sum_j a_j\Big)^k(2k-1)!!.
\]

The zero-sum case is trivial. Multiplication by the conditional Gaussian moment factor gives the second double factorial. Thus the product-Gaussian envelope and all its constants are independently verified.

## 5. Deterministic aligned tilt and the explicit source distinction

For \(A>0\), \(v=us/\sqrt A\) is nonnegative and has norm one. Direct original-spin contraction gives \(E(dT_v)=\sqrt A\). The nonnegative odd coefficients then imply \(E[d e^{\theta T_v}]\geq\theta\sqrt A\) for \(\theta\geq0\). Dividing by the actual partition function, bounded above by \((1-\theta^2)^{-1/2}\), proves the first part of DL6.

The centered even numerator has nonnegative coefficients in this same direction. Dividing its DL4 bound by a partition function at least one proves the second part of DL6. These denominator choices have the correct directions and refer to the identical actual tilt.

At \(\theta=1/4\), the odd lower coefficient is \(\sqrt{15}/16\), and the even upper coefficient is \(4/(15\sqrt{15})\). Their difference is

\[
\frac{\sqrt{15}}{16}-\frac4{15\sqrt{15}}
=\frac{161}{240\sqrt{15}}.
\]

Using \(f=m+d\), \(g=m-d\) therefore gives exactly DL18. No covariance or fourth-deficit inequality is obtained merely by multiplying these deterministic tilted means. The manuscript does not make that inference.

## 6. Actual critical and fixed summable-source passage

At finite source support and finite \(I\), the expectations in DL10 and the three exponential numerators can be expressed as bounded local two-replica spin expectations. In particular the centered numerator equals
\(E[(X^2/C-1)e^{\theta T_v}]\), and the odd numerator equals \(E[(XX'/C)e^{\theta T_v}]\). Thus their critical passage is an ordinary local free-state limit. The inherited complete-allocation source construction identifies these moments with the intended original densities; there is no new passage of a full quenched conditional law.

Every finite-label correlation inequality DL7–DL9 passes through that local limit. One can then repeat the finite-dimensional Gaussian covariance comparison directly with the actual limiting correlation matrix. This also verifies the theorem under its displayed limiting matrix hypothesis without assuming convergence of an infinite Gaussian system. Alternatively, entrywise free-boundary monotonicity and the nonnegative overlap matrices retain the limiting operator bound in inner boxes.

For fixed summable nonnegative \(w\), truncating its support gives uniform convergence of the spin sums, their squares and normalized products, with a positive eventual variance denominator. Conditional expectation preserves uniform convergence. The finitely many \(F_i,s_i,A\) converge, while fixed \(u\) leaves \(M\) exactly unchanged because \(M\) is source-free. The exponential probe is fixed for a prescribed \(v\).

For the aligned consequence, one may first establish DL4 for the final deterministic aligned vector, then repeat its one-line coefficient lower bound with the limiting source. Equivalently, when final \(A>0\), the truncated aligned vectors converge in the finite-dimensional observation space and all their exponential probes converge uniformly. Either route proves DL6 and DL18 for the summable source without changing the operator hypothesis. No uniform source-scale convergence rate is required for the stated exact inequalities.

The constants in the final estimates are dimension-independent under their explicit operator and directional-radius conditions. This is compatible with the earlier need to perform fixed-source thermodynamic and truncation limits: it is not a claim of convergence uniform over a changing physical scale.

## 7. Boundaries of the conclusion and final status

The theorem controls a deterministic one-direction Laplace transform, including its full convergent series. A full noisy observation produces a random vector field. Its Euclidean norm need not stay in the directional convergence domain as the observation dimension increases. The theorem therefore does not uniformly bound the random posterior normalizer or the averaged third-kernel square in the Gaussian-flow problem.

Likewise a scalar Gaussian measurement of \(T_v\) has posterior likelihood containing \(-tT_v^2/2\). This term is not constant for a general linear statistic. Thus the bit-coordinate Gaussian posterior's external-field/FKG argument cannot be reused unchanged. Conditioning on an increasing statistic's level set alone also does not imply preservation of the lattice condition. These limitations are correctly stated and prevent an invalid promotion of the deterministic source distinction to the desired physical deficit theorem.

**Final decision: PASS for DL1–DL18 in their complete written scopes.** The proof establishes a genuine uniform all-order directional estimate with the original source normalizers and with the specified \(\sqrt A\) factors. It does not establish the multidimensional noisy even-mode estimate or the three-dimensional critical conformal limit. No mathematical edits or numerical tests are needed.

The author's later header and closing review-status edits were read and checked as metadata only. The final canonical manuscript SHA-256 is `8e8690fa3dfc5496ce5eb97654b798e385b3c59b439d2e2f49170484f985ef36`. The submitted mathematical freeze `95485aea9c07a76fdf077ee9ae97f2824f657d7d09aefde955b276472ead07a2` remains unchanged; no further mathematical recheck or test was performed for that metadata update.
