# B13 complete nonauthor review: positive source charge on every finite cactus

Unit: Ising 3.3.6. Reviewer: posterior contributor. Date: 2026-10-09 UTC.

**Verdict: PASS for the complete frozen CQ1–CQ25 manuscript and all seven sections, with no correction requested.** The reviewed result is the finite cactus precision sign, the exact nonnegative source-charge decomposition, and its consequence for every full-source observation window. The constant 32 belongs only to the separately proved unicyclic budget. This review establishes no uniform budget for an unrestricted many-cycle cactus and no critical cubic conclusion.

Reviewed manuscript: [batch13-cycle-positive-charge.md](../work/batch13-cycle-positive-charge.md), 23,517 bytes, SHA256

`9687cbca1ecfeb94950f7ca9310142e03aaa285d9a0e4d661144d3a17dd8489e`.

The reviewed bytes were checked against the coordinator's announced freeze and have not been edited. The reviewer did not participate in the sign mechanism, the cycle calculation, the source-charge identity, the new cactus assembly, or the new optimization conclusion. The reviewer was developing the separate positive-time posterior manuscript when CQ was formed; the complete CQ assignment arrived after its freeze. Receiving the frozen theorem and its requested review priorities supplied no development contribution to CQ.

## 1. Complete reading and source boundary

The complete CQ manuscript was read, including all component and window conventions, the discussion of the unresolved contrast budget, and the execution and provenance record. The following actual dependencies were read in full together with their complete existing independent reviews. Their mathematical interfaces were checked in the new use below; the existing reviews retain their own judgments and do not acquire new votes from this reading.

| Input | Main SHA256 | Existing complete review SHA256 | Use checked |
| --- | --- | --- | --- |
| [VO positive optimization](../work/batch11-positive-linear-optimization.md) | fb3a172b9bb4442633a90827d2aceb3453db63c3ab8be39ce745699e925d7373 | ca9fe2468c3bc75336bd32474ff0b5229f8cdce2dc6a8f8af570bdc093fc9be5 | Exact finite obstacle/diagonal/positive-linear equivalence, the full operator optimizer, and general finite-ferromagnet logistic bounds |
| [UC unicyclic budget](../work/batch12-linear-unicyclic-budget.md) | 39c6a7c5241220fefe7a78fd5077d1fd41f9b95214368ea569cae6dc8b7d34d5 | a118b2d94a2586a4a41dba0093e102ebb95d8e53a0181527ac2204f5e88c7d01 | The original nonnegative-source budget 32, only for components containing at most one cycle |
| [AO articulation obstruction](../work/batch12-linear-articulation-obstruction.md) | 7bdc4aa81ff59431ab80a430fb168da7325311b5997d66d708e1d8e7b12745f0 | 055653f7c92cdc94967c988862d13dc3c96e440b9e37b8c9dbf3d10ac58c0baa | Exact one-articulation precision identity and the scope of the earlier anchored-budget failure |

The peer 3.3.4 CT main and its entire original review were read from the complete bodies in [the fixed peer archive](../input/batch13-cycle-peer-intake.json), at repository ref `ed22ecdeca7b5bc0ad36ad5cde4c2b12efe612e0`:

| Peer source, under research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/ | Bytes | Git blob | SHA256 |
| --- | ---: | --- | --- |
| work/cactus-linear-source-budget-batch25.md | 21,487 | 8fc34f1b84cbc09f872e705f877611a3e28d4d90 | 0c5fed8bbe45428b93bb50a33cd1f5ecef2cd2e3e2fd9412583cebd3d98d2d93 |
| work/review-cactus-linear-source-budget-batch25.md | 16,439 | 6efccc0fe92c6f2b2fee877c9b0c9f0d4fc44eae | 88f0d4ffb33a2bb6d455061752a89a3fa3931b6e7dccd7616f472809f4936485 |

Both archived bodies reproduce their recorded UTF-8 byte counts, Git object hashes and SHA256 values. CT6 contains exactly the credited window Schur argument. CT's constant 2 applies to triangle cacti and to its specified source-and-observer reduction with at most three retained ports per active cycle; it is not a general cactus deficit theorem. Its exact forest representation is not a premise of the new CQ sign proof.

The relevant initial-cycle sections of the [B12 development record](../msg/batch12-linear-development-note.md), SHA256 `ceda9031fe16f27e9ee6ab6a8ce5c25bce1762720775728a6c88ef174d76a187`, were read for the saved periodic and rank-one inverse formulas. They explicitly leave the charge sign unresolved. Those formulas are independently reconstructed in the present review, so an unreviewed prior development claim is not used as a theorem.

LF's forest budget and its original review remain accepted ancestors of UC and CT; their main and review identities were checked, respectively `109a26e0f3912989f2551167100f9eae3453a712ba91c834b52401774d028fd3` and `067ea99afee7c7930be34da912999d3b887a02ad5a2815390edae5a195b75844`. Their complete proofs were not newly replayed for this review. CQ4 has no LF premise. FC appears only in the author's route-selection record and is not used in any reviewed inference. The peer B26/B27 routing outputs and the cited literature search are also not theorem inputs here. No new primary-ancestor or literature-priority certification is claimed.

## 2. CQ1–CQ2: the actual finite model and its zero cases

Combining parallel finite pair interactions and removing zero couplings preserve the original spin law. The retained positive graph has edge and simple-cycle blocks, with isolated vertices allowed. Strictly finite couplings give positive probability to every full spin configuration. The product replica law consequently gives positive probability to every overlap sign vector on any finite window.

Zero field makes each spin mean zero, and replica independence gives

\[
Eq_i=0,\qquad E(q_iq_j)=G_{ij}^{2}.
\]

Thus c is the actual covariance, including its unit diagonal. A linear form with zero second moment would vanish on every overlap sign configuration; changing one coordinate forces its coefficient to be zero. This proves strict positive definiteness of every nonempty finite covariance used in CQ, without requiring a uniform lower eigenvalue.

For a nonzero nonnegative source, \(C=EX^2>0\). On any connected positive-edge component, the high-temperature expansion has a strictly positive path contribution to every pair correlation, so every denominator \(G_{ix}\) in CQ4 is positive. Across disconnected components the spin correlations vanish by independence and zero field. Hence the componentwise convention is necessary and sufficient: no cross-component ratio is taken, and \(F_i\) uses exactly the source in its own component. A source-free component has \(F=p=Qp=0\). For an isolated vertex, \(G=c=Q=(1)\) and \((Qp)_i=w_i^2=w_iF_i\).

All divisions in the observation statements use the original full-source C. The physical \(m,d,K,\delta\) are retained original-replica quantities, not quantities from a cut tree or a hidden representation.

## 3. CQ7–CQ14: the heterogeneous cycle inverse and its strict sign

For a positive cycle, the even high-temperature subgraphs are the empty set and the full cycle. With \(P=\prod_i t_i\), the two source paths between distinct vertices give exactly

\[
G_{ij}=\frac{A_{ij}+B_{ij}}{1+P},\qquad A_{ij}B_{ij}=P.
\]

At a coincident pair the empty/full arc convention gives \(G_{ii}=1\). The formula is valid for arbitrary unequal positive finite couplings and every \(n\ge3\).

Expanding the quadratic form CQ9 yields the stated diagonal and neighboring entries in CQ10. Its nullspace is trivial because the edge recurrences around the cycle imply \(z_0=(\prod_i r_i)z_0\) and \(0<\prod_i r_i<1\). For \(n=3\), each unordered neighboring pair is one distinct edge; there is no duplicated edge contribution or missing factor of two in its symmetric quadratic form.

The inverse candidate in CQ11 has the correct denominator \(1-R\). Fixing the column j, the two complementary arc products satisfy the three-term homogeneous equation at every row other than j. At j, multiplication gives the numerator

\[
(1+R)\left(1+\frac{r_{j-1}^2}{1-r_{j-1}^2}
                   +\frac{r_j^2}{1-r_j^2}\right)
-\frac{r_{j-1}^2+R}{1-r_{j-1}^2}
-\frac{r_j^2+R}{1-r_j^2}=1-R.
\]

The resulting matrix product is the identity. This also checks the diagonal \((1+R)/(1-R)\); it has not been replaced by a unit diagonal in the periodic auxiliary covariance.

Taking \(r_i=t_i^2\), so \(R=P^2\), gives

\[
\kappa\frac{A_{ij}^2+B_{ij}^2}{1-P^2}
=\frac{A_{ij}^2+B_{ij}^2}{(1+P)^2}.
\]

Adding \(\beta=2P/(1+P)^2\) proves CQ12 entry by entry, including the physical unit diagonal. Every \(\kappa\), \(\beta\) and denominator is strictly positive.

The row sum of the auxiliary precision is

\[
b_i=1-\frac{r_{i-1}}{1+r_{i-1}}-\frac{r_i}{1+r_i}
=\frac{1-r_{i-1}r_i}{(1+r_{i-1})(1+r_i)}>0.
\]

The rank-one inverse formula therefore has precisely coefficient
\(\beta/(\kappa+\beta D)\) inside the outer factor \(\kappa^{-1}\). Off the diagonal, its first matrix has nonpositive entries, and the subtracted rank-one matrix has strictly positive entries. Hence every off-diagonal entry of the cycle's overlap precision is strictly negative. In particular, nonneighboring vertices on a longer cycle have nonzero negative precision entries. The proof gives a dense block and does not incorrectly apply the sparse forest formula to that block.

The single-edge inverse is separately \(-t^2/(1-t^4)\) off the diagonal; isolated vertices give precision one. The argument never takes an infinite-coupling or zero-denominator limit. These observations verify all the block inputs required later.

## 4. CQ15–CQ17: exact articulation assembly

Suppose two finite zero-field graphs meet only at v. With \(\sigma_v\) fixed, summing either side gives a factor independent of the chosen sign by global flip on that side. Each side consequently has its original free zero-field marginal in the union. Conditional independence of the two sides given \(\sigma_v\), together with
\(E(\sigma_i\mid\sigma_v)=G_{iv}\sigma_v\), proves

\[
G^H_{ij}=G^L_{iv}G^R_{vj},\qquad
c^H_{ij}=c^L_{iv}c^R_{vj}.
\]

For a cactus block, each external attached component meets it at only one vertex. Repeatedly summing those components proves that its actual block marginal is the isolated block law used in Section 3. No ambient cycle correlation has been substituted for an isolated correlation without this justification.

With v ordered first, the cross covariance of the two remaining vertex sets is \(ur^T\), and the pivot variance is one. Its Schur complement is the direct sum of \(A-uu^T\) and \(B-rr^T\). The precision energy is therefore exactly the displayed sum of two residual quadratic forms plus \(z_v^2\). Equivalently,

\[
z^TQ_Hz=z_L^TQ_Lz_L+z_R^TQ_Rz_R-z_v^2.
\]

This rechecks the AO9 interface without a source normalization or a separate minimization over incompatible articulation values. If a side contains only v, the corresponding residual term is zero.

The block-incidence graph of a connected cactus is a tree. Attaching its blocks successively subtracts the common pivot energy once per attachment. A vertex in \(d_{\mathcal B}(v)\) blocks consequently receives exactly \(d_{\mathcal B}(v)-1\) diagonal subtractions, giving CQ17. Distinct blocks meet in at most one vertex, so an off-diagonal pair belongs to at most one block. Every subtraction is diagonal. The full precision therefore has nonpositive off-diagonal entries and is supported off the diagonal on the union of the block cliques, proving CQ3.

This reasoning requires no sign for \(Q_H\mathbf1\). Positive row sums of each auxiliary cycle precision cannot be silently transferred across articulation corrections, and the manuscript does not do so. Multiple cycle blocks, arbitrary block degrees, disconnected components and isolated vertices are all covered by the stated assembly conventions.

## 5. CQ4, CQ6 and CQ18–CQ19: the exact general source charge

The square-kernel lemma needs only a strictly positive symmetric G with unit diagonal, SPD \(c=G^{\circ2}\), and nonpositive off-diagonal entries of \(Q=c^{-1}\). It does not require an inverse of G or a further Ising representation.

Fix i and write \(a_{ij}=-Q_{ij}\ge0\) for \(j\ne i\). The x-th column of \(Qc=I\) gives

\[
Q_{ii}G_{ix}^2-\sum_{j\ne i}a_{ij}G_{jx}^2
=\mathbf1_{\{x=i\}}.
\]

Dividing by the positive \(G_{ix}\), multiplying by \(w_xF_i\), and summing gives CQ18. To identify the sign without ambiguity, rearrange it explicitly as

\[
(Qp)_i-w_iF_i
=\sum_{j\ne i}a_{ij}
\left(F_i\sum_xw_x\frac{G_{jx}^2}{G_{ix}}-F_j^2\right).
\]

For each j, put \(\mu_x=w_xG_{ix}\) and \(r_x=G_{jx}/G_{ix}\). Their total mass and first moment are \(F_i\) and \(F_j\). The elementary exact identity

\[
\left(\sum_x\mu_x\right)\left(\sum_x\mu_xr_x^2\right)
-\left(\sum_x\mu_xr_x\right)^2
=\frac12\sum_{x,y}\mu_x\mu_y(r_x-r_y)^2
\]

gives exactly CQ4, including the factor one half and the positive lower term \(w_iF_i\). It holds when some source weights vanish and when the entire component source vanishes; the proof divides by G, never by a source weight or F. Multiplication by \(p_i=F_i^2\) and summation produces the diagonal term \(\sum_iw_iF_i^3\) and exactly \(\mathcal D_H(w)\) in CQ6. Every term in that contrast contribution is nonnegative.

The alternative sign proof CQ19 is also valid. Weighted Cauchy–Schwarz bounds the off-diagonal weighted geometric mean. The two squared factors are
\(Q_{ii}c_{ix}-\mathbf1_{\{x=i\}}\) and
\(Q_{ii}c_{iy}-\mathbf1_{\{y=i\}}\); both are nonnegative because they equal the corresponding sums with weights \(a_{ij}\). Dropping the nonnegative Kronecker subtractions and using \(Q_{ii}>0\) proves \(Q(G_{\cdot x}G_{\cdot y})\ge0\). Nonnegative smearing then gives \(Qp\ge0\).

The exact identity is stronger than the alternative sign calculation. Neither statement asserts that Q maps every nonnegative vector to a nonnegative vector: p must have the special form \((Gw)^{\circ2}\), with \(w\ge0\). This restriction is central and is maintained.

## 6. CQ5 and CQ20–CQ23: full-source windows and all four optima

For nonempty eliminated set J, \(Q_{JJ}\) is SPD with nonpositive off-diagonal entries. Choosing \(\lambda\ge\lambda_{\max}(Q_{JJ})>0\) makes \(\lambda I-Q_{JJ}\) entrywise nonnegative: the spectral bound also dominates each diagonal entry. Its eigenvalues lie in \([0,\lambda-\lambda_{\min}(Q_{JJ})]\), strictly below \(\lambda\), so the stated Neumann series converges and proves \(Q_{JJ}^{-1}\ge0\) entrywise.

Eliminating \(p_J\) from \(Qp=b\) gives

\[
(Q_{II}-Q_{IJ}Q_{JJ}^{-1}Q_{JI})p_I
=b_I-Q_{IJ}Q_{JJ}^{-1}b_J.
\]

The parenthesized matrix is \(c_I^{-1}\). Since \(b\ge0\), \(Q_{IJ}\le0\), and \(Q_{JJ}^{-1}\ge0\), the right side is nonnegative. This is exactly the credited CT6 calculation with hypotheses now proved on the actual cactus. The same Schur formula subtracts an entrywise nonnegative matrix from \(Q_{II}\), so its off-diagonal entries remain nonpositive. The original source outside I stays present through \(p_J\) and \(b_J\); no restricted source is introduced. Empty I and empty J are separately legitimate as stated.

Dividing by the unchanged C gives \(\widehat b=c_I^{-1}s_I\ge0\). If \(h\ge0\), the energy increase at \(s_I+h\) is

\[
2h^T\widehat b+h^Tc_I^{-1}h.
\]

This is nonnegative and is strictly positive for every nonzero h, by SPD of \(c_I^{-1}\). Thus the unique obstacle minimizer is exactly \(z_*=s_I\), even if some charge coordinates are zero. There is no hidden freedom to reduce the optimum by raising a single articulation coordinate.

For \(L_I=s_I^Tc_I^{-1}s_I>0\), SPD Cauchy–Schwarz gives the signed linear maximum L_I, and the maximizing direction \(a_*=\widehat b/\sqrt{L_I}\) is nonnegative. Hence signed and nonnegative maxima coincide. VO then supplies the diagonal maximum as the same value. The explicit diagonal construction in CQ22 can also be checked directly: set \(u_i^2=\widehat b_i/s_i\) when \(s_i>0\), zero otherwise. If \(s_i=0\), the identity \(s_I=c_I\widehat b\), nonnegative entries and unit diagonal force \(\widehat b_i=0\).

On the active set where u is positive, \(x_i=u_is_i>0\) and

\[
(D_uc_ID_u)x=D_uc_I\widehat b=D_us=x.
\]

The weighted square inequality for this positive vector proves
\(z^TD_uc_ID_uz\le\sum_i z_i^2\) on the active set; outside it all rows and columns vanish. Thus the full operator inequality holds, without assuming irreducibility or only testing the source direction. The attained coefficient is
\(\sum_i u_i^2s_i^2=\widehat b^Ts_I=L_I\), with aligned direction a_*. This reconstructs the relevant VO optimizer interface and every zero-coordinate convention. If \(L_I=0\), SPD gives \(s_I=0\), and all observation objectives vanish.

VO's finite-ferromagnet source-tail inequality applies because the actual a_* is nonnegative and has variance one. At strength one third it gives a lower source response \(2\sqrt{L_I}/9\) and upper response \(\sqrt{L_I}/3\); squaring proves CQ23. The nonlinear logistic maximum itself is not claimed to have this exact optimizing direction, and the tail theorem is not applied to arbitrary signed directions.

For the actual normalized odd bit, global overlap reversal leaves m and fg even and d odd. Both outputs have probability one half, their conditional means of m are one, and their conditional means of d are \(yb\). The retained original source identity \(E(fg)=1-\delta\) therefore gives, output by output,
\(\operatorname{Cov}(f,g\mid Y=y)=b^2-\delta\). Equality of linear optima alone does not determine its sign. The manuscript correctly leaves the comparison with the physical deficit as an additional task.

## 7. CQ24–CQ25: signed budget scope and the unresolved many-cycle term

The previously reviewed UC theorem bounds the nonnegative obstacle by \(32\delta\) for a finite graph whose positive-edge connected components are trees or contain exactly one cycle. Its proof retains the original nonnegative weights on the cut comparison trees, compares unnormalized fourth deficits, and divides only by the actual original C squared at the end. In particular the inherited theorem is uniform in unequal finite couplings, cycle length, attached trees, arbitrary source and observation positions, and number of disconnected components. It does not permit two cycles in the same connected component.

CQ5 now identifies that already bounded obstacle with the signed linear optimum. Thus CQ24 is a valid stronger formulation of UC in precisely its stated graph class. Every signed vector on such a window satisfies the linear covariance budget, because its optimum is the same nonnegative one. This does not turn the old comparison proof into an entrywise comparison valid with signed probe weights, and it does not extend the logistic tail argument to arbitrary signed directions.

Peer CT's constant 2 remains available on triangle cacti and its specifically defined at-most-three-retained-port reductions, with the marked set including the entire source support and all observers. The new all-cactus charge sign removes that port restriction only for the equality of optima. It supplies no new constant for arbitrary cycle blocks with unrestricted ports and arbitrarily many cycles in one component. The manuscript's explicit distinction is correct.

On the full vertex set, CQ6 and \(s=p/C\) give

\[
\mathcal O(c,p/C)=\frac{p^TQp}{C^2}
=\frac{\sum_iw_iF_i^3+\mathcal D_H(w)}{C^2}.
\]

The second term is the exact nonnegative response contrast derived above. Its sign gives no upper estimate in terms of \(K=-\kappa_4(X)/2\). Consequently CQ25 leaves a concrete missing budget rather than claiming to resolve it. The unique-obstacle conclusion rules out lowering this precision energy through an upward obstacle displacement anywhere in the cactus class; it does not rule out another valid blockwise or global deficit proof.

Overlapping cycles in the full critical cubic graph need not be cactus blocks. CQ proves no precision sign for those blocks, for a critical infinite-volume inverse, or for an infinite observer set. Neither ordinary ferromagnetic association nor entrywise positivity of G is enough to substitute for the needed precision hypothesis. Signed source weights, nonzero magnetic fields, infinite couplings and Gaussian posterior estimates are outside the new result. The original fixed-power non-Gaussian conformal scaling-limit proposition remains open.

## 8. Review conclusion and execution record

**PASS without revision.** The cycle inverse, its strict off-diagonal sign, the exact articulation assembly, the general square-kernel source identity, every-window inheritance, unique physical obstacle, and the legal observation consequences are correct in the stated finite class. CQ1–CQ25 and all seven author sections have been covered. The general cactus sign is a new theorem in this unit; the signed constant-32 conclusion is a consequence of that sign combined with the older UC budget, retaining the older budget's graph restriction.

This is one complete nonparticipant review of the unchanged CQ manuscript. It does not count as another vote on VO, UC, AO, LF or CT. No mathematical program, numerical graph scan, symbolic checker, simulated posterior or old test was run for this review. File discovery, complete-source reads and the recorded byte/hash computations were provenance operations only. One attempted read used an incorrect VO review filename and returned no file; the actual named review was subsequently located and read in full. No missing read or truncated output is treated as a completed proof check.
