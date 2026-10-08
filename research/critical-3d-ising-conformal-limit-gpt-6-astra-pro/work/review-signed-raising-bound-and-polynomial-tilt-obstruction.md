# Independent review of the signed first-layer raising theorem

Ising 3.3.1, 2026-10-08. Reviewer: survey_geometry, not the SR author. This is a complete mathematical review of SR1–SR19 and their stated dependency/limit boundaries. Only this scratch review and its adjacent JSON are written.

**Verdict: PASS, with no requested author correction.** The signed first-layer estimate is valid for an observed marginal with hidden vertices. The reciprocal extension is valid under the stronger fully observed pair-model hypothesis. Both polynomial-square examples correctly obstruct a proposed intermediate comparison; neither contradicts the actual raising estimate or gives a lower bound on the fifth-correction cost.

## 1. Exact author and reading scope

The reviewed author is [signed-raising-bound-and-polynomial-tilt-obstruction.md](signed-raising-bound-and-polynomial-tilt-obstruction.md), 13,608 bytes, 345 lines, SHA256 3ba6c05c751f1c7feed2f5e8c61d03f97b7632aac5110788df8382341f2d7626, Git blob c2a2dcf82d1a8f1eaec92fb1e22a44562fa063b2. I fully read its adjacent manifest, SHA256 0c65120a82c55381eddcce94053c5122a9051b947b1edf7441cab4f3e23db04c, and checked all seven listed source identities.

I fully read the three 8d3a8337624aac39e876634ecfea377698860c4a source authors listed below. Their relevant finite algebra and the composition used by SR are reconstructed in this review.

| Source, under unit 3.3.3 work/ | Git blob | Actual scope |
|---|---|---|
| raising-reordering-reduction.md | a1bc567d2985c6c7d1fcb83247b009c10d523c68 | Full author read; raw block algebra, RY21 and RY26–28 reconstructed |
| schur-field-hessian.md | fb612c357fadf012b524e7431c26ff51a820d71b | Full author read; lower-coefficient derivative, HF6 and normalized HF10 reconstructed |
| paired-defect-contraction.md | 78faee3e63f61f4980f6e46d02acffaf2da3bc57 | Full author read; finite principal-block contraction and repeated-label boundary reconstructed with its credited DSS/current input |

The defect-unit clock author and its complete review at 96a3713d1d218cd7ff91208f6275fdaed3a4d859 were fully read and the self-contained normalized clock proof reconstructed in my immediately preceding FC review. I read back the author theorem and fourth-order consequence for this composition. Its author blob is 4b31d0e121b4678328a042b8ca4518afc62bb4b0; the review blob is ea7d2b39e8d9b95ac7eef359b0dc595babf773ef. The proof permits repeated physical labels and does not rely on CJN coupling monotonicity.

The clock source's recorded 304 text lines count its preserved embedded CR as a line break; it has 303 LF bytes. Its byte count, SHA256 and Git blob all match. I preserved these source bytes and distinguish that line-count convention from an identity mismatch.

I read back FS1–FS12, including the complete linear and cubic projections, cross-Gram grammar and empty-space convention, in the frozen FS author b62514f71c2db74982970636fdd9c6e978971597. I had previously completed its non-author review; this task does not rerun the rest of FS. I read back CJ1–CJ8 and the finite correction statement in the frozen CJ author cf09a348523be5f8371c11b4b3c5d6b805b2256a. I am the CJ author, so this is an identity/scope check against CJ, not an independent certification of that manuscript. Root's separate CJ review is not replaced.

The original DSS arbitrary-field proof, old current-endpoint deletion proof, and the earlier RA/DU primary chain are not newly audited in full here. The PSD contraction is a credited established input whose finite use is checked. No numerical calibration, checker or repository assembly was run.

## 2. Raw algebra and first-layer identification

For a full-support law, multiplication by a spin is a self-adjoint involution and has raw-flag bandwidth one. Under global spin flip each \(E_i\) has parity \((-1)^i\), so the preservation blocks vanish. The degree-zero block of the commuting multiplication operators therefore gives \(K_{uv}=K_{vu}=K_{uv}^*\). This uses spin-flip symmetry, not ferromagnetism. A zero-field signed pair model and any observed marginal inherit that symmetry.

For \(h,k\in E_1\), write \(h=a\cdot\sigma\). Multiplication gives
\[
C_vh=\sigma_vh-E(\sigma_vh),\qquad
C_u^*h=E(\sigma_uh)\,1.
\]
The first expression is the \(E_2\) component because the product has even parity and raw degree at most two. Consequently
\[
\begin{aligned}
\langle h,K_{uv}k\rangle
={}&E(\sigma_u\sigma_vhk)
-E(\sigma_uh)E(\sigma_vk)
-E(\sigma_vh)E(\sigma_uk)\\
={}&G_{uv}\langle h,k\rangle+
\kappa_4(h,k,\sigma_u,\sigma_v).
\end{aligned}
\]
This independently verifies SR9/RY21 for the actual signed marginal, including coincidences between \(u,v\) and labels in \(h,k\). No pairwise representation of the marginal itself is required for this identity.

Full support makes \(G^\kappa\) positive definite and identifies all of \(E_1\) with coefficient vectors \(a\). The norm is the actual signed-law norm \(a^{\mathsf T}G^\kappa a\), not a reference norm.

## 3. Clock comparison, paired PSD input and SR6–SR11

The clock consequence at 96 gives entrywise
\[
|H^\kappa_{uv}(i,j)|\le D^J_{uv}(i,j),
\quad H^\kappa_{uv}(i,j)=\kappa_{4,\kappa}(i,j,u,v).
\]
With three equal labels the fourth cumulant is \(-2G^\kappa_{ij}\), including \(i=j\). Thus
\[
|G^\kappa_{ij}|\le G^J_{ij}.
\]
This inference uses precisely the repeated-label part of the proved theorem, so no separate signed two-point comparison is being silently imported.

For \(G^J_{uv}>0\), the inherited finite paired theorem writes
\[
\frac{D^J_{uv}}{2G^J_{uv}}
=G^J-E^{\varnothing,\{u,v\}}G^J_{V\setminus C_u}.
\]
The lower PSD order comes from the negative Hessian at zero of the fixed-pair covariance, using the credited arbitrary-signed-field DSS maximum. The upper PSD order follows because the averaged extended free covariance is PSD. The full identity includes repeated target labels and the zero deleted-source rows. Restriction to observed principal blocks proves exactly SR4. This is an averaged current identity, not a Loewner order for individual deleted covariances. At \(G^J_{uv}=0\), positive-component factorization makes the whole cumulant slice zero; equivalently one can pass continuously from positive couplings.

If only the observed comparison row satisfies SR5, the diagonal entries are one and the absolute signed off-diagonal row is at most \(q\). The elementary symmetric-matrix row bound gives
\[
\lambda_{\min}(G^\kappa)\ge1-q,\qquad
\|G^J\|_{\rm op}\le1+q.
\]
There is no constraint on the unobserved row sums and no claimed Loewner inequality \(G^\kappa\preceq G^J\).

For every real coefficient vector,
\[
\begin{aligned}
|a^{\mathsf T}H^\kappa_{uv}a|
&\le |a|^{\mathsf T}D^J_{uv}|a|\\
&\le2G^J_{uv}|a|^{\mathsf T}G^J|a|\\
&\le2G^J_{uv}\frac{1+q}{1-q}
             a^{\mathsf T}G^\kappa a.
\end{aligned}
\]
The first step uses entrywise nonnegativity of the reference slice. The second applies its PSD inequality to the real vector \(|a|\). No PSD assertion for the signed slice is made. Combining this estimate with the exact first-layer identity, \(|G^\kappa_{uv}|\le G^J_{uv}\), and self-adjointness proves
\[
\|K_{uv}|_{E_1}\|
\le\left(1+\frac{2(1+q)}{1-q}\right)G^J_{uv}
=\frac{3+q}{1-q}G^J_{uv}.
\]
The zero-correlation boundary gives zero on both parts and requires no division by \(G^J_{uv}\).

Without the row assumption, the same argument gives SR10 with \(2\|G^J\|_{\rm op}/\lambda_{\min}(G^\kappa)\). This is a finite condition-number estimate only. Its denominator need not stay uniformly positive as an observed set grows.

For the block form in SR11, the pairwise operator bound and
\[
\sum_{u\ne v}G^J_{uv}\|h_u\|\|h_v\|
\le q\sum_u\|h_u\|^2
\]
give \(L_1\le c_qq\). On \(E_0\), \(K_{uv}=G^\kappa_{uv}\), so \(L_0\le q\). These constants are correctly distinguished from the sharper \(L_1\le q\) available in the original ferromagnetic marginal via its own signed-quadratic contraction.

## 4. Fixed observed-set passage

For one fixed finite \(B\), the first-layer quadratic form uses only two- and four-spin moments. A common reference observed row \(q<1\) gives the uniform lower Gram bound \(1-q\), so the inverse change of basis to the actual \(E_1\) norm is continuous along a local weak subsequence. Hence the operator inequality passes in precisely the stated order.

In the cubic critical application, finite positive free-reference correlations are bounded by the infinite critical propagator, and finite energy for bounded nearest-neighbour couplings preserves full support of each fixed observed marginal. The fixed-set argument does not need a signed-state uniqueness theorem. It does not assert uniformity when \(B\) grows with the outer box or give a pair realization of a reciprocal observed marginal. The author has kept these distinctions.

## 5. Reciprocal transfer, SR12–SR13

For a full-support cube law, the reciprocal-map unitary is
\[
(Uf)(\sigma)=\sqrt{Z^\dagger}\,
 \sigma_{[n]}\nu(\sigma)f(\sigma),
\quad \nu^\dagger=(Z^\dagger\nu)^{-1}.
\]
Direct summation verifies its norm and commutation with every multiplication \(M_v\). If \(f\in E_i(\nu)\), the counting-measure Fourier coefficients of \(\nu f\) below degree \(i\) vanish. Complementing their supports gives \(Uf\in V_{n-i}\). Orthogonality to \(V_{n-i-1}\) follows from the counting-measure Fourier degree of \(f\). Dimensions then give \(UE_i=E_{n-i}^\dagger\).

Thus \(UC_vU^{-1}=(C_v^\dagger)^*\) and
\[
UK_{uv}U^{-1}=-K^\dagger_{vu}.
\]
If all \(n\) vertices of the pair model are observed, taking the reciprocal reverses its couplings exactly: \(\nu_\kappa^\dagger=\nu_{-\kappa}\). The same \(J\) dominates their magnitudes. Applying the proved first-layer norm estimate to \(-\kappa\), and then this unitary, proves SR13 on \(E_{n-1}(\nu_\kappa)\). Its row hypothesis is now on the full comparison covariance, as the author states. The block estimate follows again by absolute pairwise norms.

For \(n=4\), \(n-1=3\), and \(q\le1/2\) gives \(c_q\le7\). This is a genuine finite third-layer special case, but there is no fifth distinct-site feature in that system. For a proper observation marginal, the reciprocal generally has many-body interactions, so the signed pair theorem cannot be applied without a separate realization and reference-Gram estimate. The manuscript supplies neither and does not claim otherwise.

## 6. Exact polynomial-square examples and the field boundary

In SR14 the original law is uniform and the two triple monomials are orthonormal. Their product is \(\sigma_3\sigma_4\), giving
\[
Ep^2=1+a^2,\quad
\frac{p^2}{Ep^2}=1+\frac{2a}{1+a^2}\sigma_3\sigma_4.
\]
For \(0<a<1\) the new coupling \(\operatorname{arctanh}(2a/(1+a^2))\) is finite and strictly positive. The original comparison \(J=0\) does not dominate it. The exact lower-coefficient response is
\[
C_3^*p=\sigma_1\sigma_2,\quad
C_4^*p=a\sigma_1\sigma_2,\quad
E(p^2\sigma_3\sigma_4)=2a.
\]
HF6 therefore subtracts \(2a\) and gives zero. The cancellation has not been dropped or treated as a new positive physical response.

For SR15 the monomial product is instead \(\sigma_2\sigma_3\sigma_4\sigma_5\). Its density is \(1+c\sigma_2\sigma_3\sigma_4\sigma_5\), \(c=2a/(1+a^2)\in(0,1)\). All distinct-site two-point correlations vanish, while the pair-product covariance in SR15 equals \(c\). Its log-density has a nonzero four-body Fourier coefficient \(\operatorname{arctanh}c\). Uniqueness of the finite-cube Fourier expansion excludes a pair Hamiltonian on the same five variables, even though the density has full support and global spin flip. The signed energy theorem with the original zero reference would give a false zero upper bound; the hypothesis failure is exact.

Neither example refutes the original operators. In an independent-spin raw flag, creation and annihilation add and remove a site from a square-free monomial. For different coordinates these operations commute in the mixed combination, so \(K_{uv}=0\) on every layer. The cubic/fifth cross correction also vanishes: the distinct monomials of degrees three and five are orthogonal and have no nontrivial Appell counterterms under the uniform law. In the four-site example the fifth feature space is empty. Hence neither example is evidence that the CJ factor \(M^2\) is necessary.

I also reconstructed the field-Hessian correction. Differentiating orthogonality of the minimizing representative gives \(\partial_{h_v}p_h=-C_v^*p_h\); differentiating its norm twice produces HF6. Normalizing by the partition function adds precisely the means and covariance terms in SR16/HF10. At nonzero fields the preservation blocks need not vanish. The single-spin identity
\[
-\kappa_4(\sigma)=2(1-m^2)(1-3m^2)
\]
is correct and can be negative under a field induced by one positive pin. Thus the zero-field comparison cannot simply be reused after arbitrary pinning.

A ghost representation preserves physical correlations through \(\sigma_i=\tau_0\tau_i\), but maps \(\sigma_S\) to \(\tau_0^{|S|}\tau_S\). In particular a physical odd triple has raw degree four in the enlarged variables. It also changes the positive comparison graph. This does not preserve the raw flag or the layer to which SR6 applies.

## 7. Fifth correction and original-target scope

For the complete cubic Gram, \(S_3=E[\psi\psi^{\mathsf T}]\), the cubic projection of the odd target has squared norm
\[
\|P_{E_3}X\|^2=r_3^{\mathsf T}S_3^{-1}r_3.
\]
Therefore
\[
\|H_{35}^{\mathsf T}S_3^{-1}r_3\|^2
\le\|S_3^{-1/2}H_{35}\|_{\rm op}^2
      \|P_{E_3}X\|^2,
\]
exactly SR18. This is an upper norm bound with the cross operator retained; it is not obtained from a Schur lower bound. Its definitions agree with the complete linear regression and FS8 correction \(K_{35}-L_3^{\mathsf T}G_B^{-1}L_5\). The eight-label partition types listed in the author are indeed the ones in the full Appell cross Gram.

SR19 transcribes the frozen CJ finite coefficient
\[
\frac{63}{4}(1+q)^5+25(1+q)^3q
\]
with the same actual mask \(B\), \(M=|B|\), and complete cubic gain \(\Delta_B\). No independent averaging of its two mask-dependent factors is introduced. The present signed \(E_1\) and special near-top bound do not uniformly estimate this cross matrix on general observed sets, do not control all pins, and do not remove or prove necessity of \(M^2\).

The new result is consequently a finite first-layer/special-dual-layer theorem and two precise intermediate-law obstructions. It establishes no general \(E_3\) bound, all-degree frame estimate, posterior degree tail, positive critical amplitude or original O1–O5 obligation. I found no mathematical correction needed in SR1–SR19 within these explicit dependencies.
