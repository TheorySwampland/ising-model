# Complete independent review of FPO020

Unit **Ising 3.3.7**; batch **020**; 2026-10-12 UTC.
Reviewer: **/root/audit_020**. Mathematical contributors to the reviewed candidate: **root / Lacia** and **audit_response**; author: **audit_response**.

**Decision: PASS for the exact frozen manuscript identified below. No required mathematical or source-scope changes were found. The complete original conformal-limit problem remains OPEN.**

## 1. Exact objects and the meaning of this decision

The review covers the complete six-section [author manuscript](folded-product-domination-obstruction.md), including FPO1–20 and every unnumbered argument, and the complete five-section [author handoff](../msg/folded-product-domination-obstruction.md). Their actual local bytes were read and their identities computed before mathematical review:

| Object | Bytes | LF count | Git blob | SHA-256 |
| --- | ---: | ---: | --- | --- |
| work/folded-product-domination-obstruction.md | 17,466 | 241 | 8ec41c4143ed843ff67edec48c243e3d3f9c810a | 2f175b762e4b5f1dca744be744180b64f51037dbf2267cf86afbc8c8c48571c7 |
| msg/folded-product-domination-obstruction.md | 5,729 | 50 | b8c4306d3142e24f401141866a8b05da9301f4ce | ded36eaa8e5b554a76edd7b5496be275f014511751e377a39d9cb319d4bbe966 |

The inspected identities match the formal freeze and the handoff's manuscript identity. This vote certifies the stated failure of the **constant-one covariance domination for all real signed bilinear coefficient matrices**, inside the prescribed original critical state. It also covers the supporting positive-coefficient inequality, the qualitative physical-cylinder separation proof, the finite-energy argument, the complete two-site covariance calculation and the passage to actual finite integer heights.

The vote does not certify a scaling limit, non-Gaussianity of that limit, a normalized macroscopic lower bound, a failed larger-constant inequality, or failure for a special collision-kernel family. No older review of FE, DS, PO or another manuscript is extended to FPO020. Any subsequent mathematical change requires a review of the changed object; this identity is not a standing vote for later versions.

## 2. Independence and actual reading record

This reviewer did not form the candidate, propose its matrix, supply its clustering proof, or advise the author on a new proof before the freeze. Before formal assignment, the permitted preparation consisted of the root AGENTS.md and the unit's problem, DS and FE texts. The two then-unfrozen candidates were not opened. The FPO manuscript and handoff were first opened after receipt of the exact formal identities in Section 1. Verification of their existing arguments below is a noncontributor review.

The following source record distinguishes actual source reading from the author's report of reading. All five repository comparison sources were independently bound through the GitHub plugin to commit **a9c725e882d4169d5a8ce5bb30f21ed11b1a9d43**, with the returned blobs matching the manuscript's table.

| Source actually read | Identity and precise reading scope | Role in this review |
| --- | --- | --- |
| Root AGENTS.md; own input/problem.md | Both complete. The problem file has 18 LF and SHA-256 331b5e45222299eabc7162dc4603c882bae5ebcbda9097b5e1d1ba71caa91634. | Governing instructions and exact original target. AGENTS2.md was not read. |
| [CC](conditional-cumulant.md) | Blob 0f31bc91afb452a16bf23c863f7caef3dbb7d0ac; local content hash checked. Lines 1–160 and 465–475 were read: all of Sections 1–4, the next section's heading, and the complete source/execution section. In particular CC5–CC9 and the entire domain-partition and domain-monotonicity proofs were read. | Direct finite physical fold and FKG proof behind FPO6–7. The remote path's first line and full blob identity were independently checked at the fixed commit. |
| [FE](folded-boundary-exhaustion.md) | Blob 472d046e9bea742c81ca75decdf775766e6328f4; 381 LF, 29,642 bytes; SHA-256 458cc6fae23cef8abe55f2e8b5390586b4c4e6ea866f09ae365980610d8f1d88. The entire text was read in this reviewer's preparation, and the exact bytes and pinned remote identity were checked during formal review. | Only FE4's physical critical plus-magnetization input is needed by FPO-A. That input was also checked directly against ADS; no FE review vote substitutes for the FPO proof. |
| [PO](plane-response-order.md) | Blob 33db0e6c1e14daf113b321f090b9346ea5a8e2f7; local content hash checked. Lines 1–164 were read, including all of Sections 1–4 and the Section 5 heading. | Actual source-index versus plane-index distinction and the finite example PO15–16. PO's DSS theorem is not an additional premise for FPO-A, and its more distant sources were not newly reviewed. |
| Base unit [replica-overlap-channel.md](../../critical-3d-ising-conformal-limit/work/replica-overlap-channel.md) | Blob 4331b39bcadfe518bbada51e61d73064946ab0dc, retrieved at the fixed commit. Lines 1–147 were read without truncation: opening scope, complete Setting, and the product-field argument (1)–(11), ending immediately before Moment and Schwartz control. | Source comparison for actual replica independence, the selected Coulomb sequence, ultraviolet estimate (6), and exact signed error-variance calculation (10). This is not a new audit of the selector, MMS or the remaining channel results. |
| Base unit [ginibre-cluster-deletion.md](../../critical-3d-ising-conformal-limit/work/ginibre-cluster-deletion.md) | Blob 2574a8efa2b436e03170db8c77f6f404bdc45112, retrieved at the fixed commit. All returned 269 lines were read in complete consecutive ranges, including all eighteen equations and the compensation and square sections. | Bounded comparison of the actual objects. Reading its complete body does not supply a new independent vote on all its theorems or import any of its estimates into FPO-A. |
| Aizenman–Duminil-Copin–Sidoravicius, [original PDF, arXiv:1311.1937v3](https://arxiv.org/pdf/1311.1937v3) | The original 33-page PDF was opened. Its returned text lines 0–459, covering the first nine PDF pages, was actually read: notation, finite free/plus states and their limits, Theorem 1.2, and Corollaries 1.4–1.5. | Direct check of the original critical input. The remaining random-current proof and appendices were not newly reviewed. |
| J. L. Lebowitz, [GHS and other Inequalities, original author PDF](https://sites.math.rutgers.edu/~lebowitz/PUBLIST/jll.pub_101.pdf), Commun. Math. Phys. 35 (1974), 87–92 | All returned PDF text lines 0–201 were read. The text identifies GKS/FKG, the duplicate variables, opposite domain monotonicity and the partition lemma. Some displayed mathematics is missing or garbled in extraction. | Direct source/attribution check alongside CC's fully readable, self-contained finite calculation. No garbled normalization formula is used to replace CC6–CC7. |

The earlier preparation also read all 451 lines of DS, with SHA-256 7f08824a7159af3051fb2f49c86104397283f3f62d64915b22c46113799df630. DS is background here: neither its all-exterior specification nor an old DS vote is a logical premise of FPO-A.

The web screenshot requests for ADS returned text image placeholders without inspectable image content. They are not counted as visual page reading. This review makes no claim to have independently verified every external-paper proof, the author's historical reading activity, or repository-wide priority.

## 3. FPO1–5: physical law, centering and matrix orientation

The manuscript keeps one physical configuration in the original zero-field nearest-neighbor critical free state. At each upper site the definitions give
\[
 q_xr_x=\frac{\sigma_x^2-\sigma_{\theta x}^2}{4}=0.
\]
There is no replacement by two unconditional independent replicas. The different roles of physical dependence and an independent covariance reference remain explicit.

Reflection sends every q coordinate to its negative and every r coordinate to itself. Consequently each mixed bilinear mean in FPO3 vanishes. Global spin flip centers the individual sectors. These symmetries hold for the original symmetric free-box limit; Section 3 also derives uniqueness and all needed spatial symmetries from the stated critical input. No unproved scaling symmetry is involved.

The paired-index convention in FPO4 is correct. Expanding the trace gives
\[
 \operatorname{tr}(H^{\mathsf T}K^qHK^r)
 =\sum_{i,j,k,l}H_{ij}H_{kl}K^q_{ik}K^r_{lj},
\]
which is the displayed sum because \(K^r\) is symmetric. Both matrices are actual covariance matrices. The reference is nonnegative and is exactly the variance for independent centered vectors with those covariances. Mentioning Gaussian vectors as one realization makes no Gaussian premise about the physical spins.

Thus a single strict FPO5 counterexample really disproves the stated Loewner order in the paired indices. The theorem's restriction to a universal unit constant and arbitrary real matrices is mathematically precise.

## 4. FPO6–7: the positive-coefficient bound and repeated labels

The CC source calculation was checked in its actual physical geometry. The folding is a bijection after fixing the disagreement set. The disagreement sector has doubled upper couplings and no plane vertex. The agreement sector has doubled upper and upper-to-plane couplings, with plane edges counted once. The two sign laws are conditionally independent in each finite free physical box, and their raw partition factors give the exact membership law.

CC's domain log-supermodularity proof retains the isolated-spin factors. Removing cross edges between the two domain differences can only decrease the union partition function. The remaining two insertion functions have nonnegative monomial expansions, so GKS gives the claimed partition inequality. Applying it to the two fixed ambient graphs, including complementation in the agreement factor, gives the FKG lattice condition. This does not require identical coupling systems in the two sectors.

For the functions in FPO7, q-domain enlargement increases the nonnegative even correlation, while the complementary r-domain shrinks. The activity convention handles the diagonal cases correctly:
\[
 F_{xx}(D)=\mathbf1_{\{x\in D\}},\qquad
 J_{yy}(D)=\mathbf1_{\{y\notin D\}}.
\]
When labels occur in both sectors, the necessary activities can be incompatible; the conditional product then vanishes, which is consistent with the inequality. No diagonal correlation is incorrectly replaced by one on an absent vertex.

Conditional sign independence gives the product of these functions; FKG applied to the increasing first function and decreasing second function gives the upper inequality. Their nonnegativity gives the lower inequality. Passing to the original infinite free state uses fixed finite spin cylinders throughout. In particular, this proof needs no infinite-domain conditional-free assertion and no conditional-tail interchange.

Multiplication and summation therefore prove the bound for entrywise nonnegative H and for H with all entries nonpositive. For genuinely mixed signs, the coefficient products need not be nonnegative. The manuscript correctly separates this logical limitation from its subsequent actual counterexample.

## 5. FPO8–12: the original-state qualitative clustering step

### 5.1. The imported critical input

The directly inspected ADS statements apply to the three-dimensional nearest-neighbor ferromagnet. Together with the paper's finite-plus-volume convention and monotone infinite-volume limit, they support FPO8 at each fixed physical site. The imported fact is vanishing critical plus magnetization. No decay exponent, correlation-length estimate or uniform power law is imported.

The manuscript's uniqueness deduction is valid: the infinite plus and minus states admit a monotone coupling, and their discrepancy probability at each site is the limiting plus magnetization. Countably many zero-probability discrepancy events imply equality of the coupled configurations. Every physical Gibbs state is sandwiched between the two extremal states by finite-set DLR and ferromagnetic boundary comparison. Hence the prescribed free state is the unique physical state. Spatial and spin-flip transformations preserving its specification preserve that state.

This is an ordinary physical-coupling argument. It does not apply the original-coupling result directly to an arbitrary induced graph at doubled coupling.

### 5.2. The finite-cube estimate, including its constants

For any two exterior conditions, the finite common-update coupling can place both corresponding laws between the finite plus and minus laws. The middle boundary conditions need not be comparable. At a site z the extreme discrepancy probability is
\[
 \frac{m_V^+(z)-m_V^-(z)}2=m_V^+(z),
\]
using zero-field spin flip. The coordinate oscillations in FPO9 therefore carry precisely the stated coefficient. A telescoping sequence of spin changes bounds the difference for an arbitrary real local F; monotonicity of F is not required.

For FPO10, the DLR conditional expectation and its unconditional mean belong to the same interval of boundary-kernel expectations. Their difference is at most that interval's length. The covariance equals the expectation of that difference times G. Thus the factor \(\|G\|_\infty\) in FPO10 is valid without an extra factor two. The argument only requires G to be measurable outside the finite cube and bounded.

### 5.3. Moving two-site cylinders and the limit order

For integer \(R\ge4\), both \(a_R\) and \(b_R\) lie in \(V_R\), while both reflected sites lie outside it. Translation converts the two magnetization costs exactly to the centered-cube costs at 0 and \(e_2\). They vanish as R increases; the local functions have the same finite number of spin coordinates and fixed oscillation bounds.

Applying the estimate to indicator functions of pair configurations proves factorization of the limiting joint pair distribution. Applying it to single-spin functions yields every entry of \(X_R\to0\). Applying it to the two edge products yields \(c_R\to g^2\), because their two marginal means are both g. The first pair and reflected pair are fixed in size even though their locations move.

All quantities in this deduction are already defined in the original infinite state for each R. No free-box volume is increased simultaneously with R, and no quantitative critical mixing estimate is smuggled into the conclusion.

## 6. FPO13: strict bounds on the nearest-neighbor correlation

The isolated physical edge at coupling \(\beta_c\) has correlation \(\tanh\beta_c\). Zero-field GKS domain/edge enlargement in finite boxes, followed by the free-box limit, gives the stated positive lower bound on g.

For the upper bound, a one-site DLR kernel has exponent \(\beta_c\sigma_0\sum_{z\sim0}\sigma_z\). There are six neighbors, so the probability of either sign, under every exterior spin configuration, is at least
\[
 \varepsilon_{\rm phys}=(1+e^{12\beta_c})^{-1}.
\]
The neighbor at \(e_2\) is among the conditioned spins. Conditional probability at least \(\varepsilon_{\rm phys}\) is therefore assigned to a sign at 0 opposite to that neighbor. Since \(g=1-2P(\sigma_0\ne\sigma_{e_2})\), the displayed strict upper bound follows.

The only requirements are the actual finite positive critical coupling and the physical nearest-neighbor degree. No numerical value of \(\beta_c\), Gaussian argument or asymptotic normalization is needed. In particular both factors \(g^2\) and \(1-g^2\) in the final gap are strictly positive.

## 7. FPO14–17: the complete covariance forms

The within-upper-pair covariance is A by translation invariance, and the reflected within-pair covariance is the same A. Reflection makes \(X_R\) symmetric. Expansion of the sum and difference variables then gives exactly
\[
 K_R^q=\frac{A-X_R}{2},\qquad
 K_R^r=\frac{A+X_R}{2}.
\]
The factors one half and the opposite signs are correct.

For the actual bilinear covariance, the diagonal products vanish pointwise. The product of the two off-diagonal observables also vanishes pointwise, because it contains both \(q_{a_R}r_{a_R}\) and \(q_{b_R}r_{b_R}\). The remaining square equals
\[
 \frac14 E[(1-\sigma_{a_R}\sigma_{\theta a_R})
              (1+\sigma_{b_R}\sigma_{\theta b_R})].
\]
Tangential translation equates the two single reflection-pair expectations, so their contributions cancel. The surviving value is \((1-c_R)/4\). The other off-diagonal square has the same value. Since all bilinear means vanish, these second moments are the covariance entries. This verifies FPO15 for every real two-by-two H and verifies its entire ordered four-by-four diagonal covariance matrix, including the zero rows.

Substitution of the exact K matrices into the correctly oriented trace gives FPO16. Entrywise \(X_R\to0\) is sufficient for the fixed finite matrix expression to converge. Expansion of the limiting trace gives all four squares and precisely the cross terms in FPO17. In particular the terms involving the diagonal coefficients survive in the reference even though those coefficients do not affect the actual random variable. Discarding them would change the proposed comparison.

## 8. FPO18–20: strict failure at finite integer heights

The chosen \(H_*=-gI+S\) is a single fixed real signed matrix. Its g is the original nearest-neighbor correlation, independent of R. Direct multiplication of the displayed two-by-two matrices gives
\[
 H_*A=AH_*=(1-g^2)S,\qquad S^2=I.
\]
Both the sign and the scalar factor are correct.

The pointwise identity FPO19 follows from expansion of the two off-diagonal products. The reference and actual variance therefore have the respective limits
\[
 \frac{(1-g^2)^2}{2},\qquad \frac{1-g^2}{2}.
\]
The actual variance minus the reference has limiting difference
\[
 \delta=\frac{g^2(1-g^2)}2>0.
\]
This verifies the numerical factors as well as the strict sign in FPO20.

Convergence along the integer sequence implies that the difference exceeds \(\delta/2=g^2(1-g^2)/4\) for every integer R beyond some finite \(R_0\ge4\). Consequently the proof produces genuine finite-observable counterexamples in the specified critical law. The limiting independent pair law is only used to evaluate a limit with a strict gap; the claimed counterexample is not confined to that auxiliary limiting law.

No effective value of \(R_0\) follows from the qualitative magnetic input, and none is claimed. Failure of the exact finite-observable inequality follows fully without such a value.

## 9. Sections 5–6, source comparisons and the handoff

The collision discussion retains its conditional status. Under covariance singularities of the indicated power, the local radial integrability test is \(4\Delta<3\). This observation alone does not prove convergence of lattice composite observables or exchange smoothing and mesh limits. The manuscript does not use this motivated product threshold as a hypothesis in FPO-A.

The original overlap-channel source explicitly takes independent physical replicas and retains a selected Coulomb sequence with its ultraviolet estimate. Its product-error formula (10) is an exact calculation using that independence. FPO correctly identifies why vanishing linear q–r cross covariances cannot substitute for physical sector independence. A signed difference of observables can have mixed coefficient signs even when the separate observables have nonnegative coefficients.

The two other comparisons are also accurately bounded:

- PO15–16 concern a response matrix in the plane labels for a fixed upper linear source. Their zero-diagonal warning and finite reflection-graph example concern a different matrix from the paired covariance of \(q\otimes r\).
- The Ginibre source conditions a complete replica cluster and compares the resulting exterior connectivity with a deleted-graph correlation. Its square example uses the illustrative coupling \(\log2\). It is not the present critical-state bilinear covariance statement.

The manuscript credits the inherited Percus–Lebowitz/GKS/FKG mechanism rather than claiming a new general correlation method. No examined source is silently promoted from a bounded source comparison into a newly certified theorem, and no exhaustive external or repository priority claim is made.

The handoff's mathematical summary, matrix, limiting gap, finite-integer conclusion, contributor identification and restrictions agree with the frozen manuscript. The author reading and execution descriptions remain author records; this review does not pretend to have independently observed that historical activity. The handoff correctly leaves later author acceptance pending. There is no acceptance by the author recorded in this review.

## 10. Final scope and execution record

The positive-coefficient inequality and the signed counterexample coexist consistently. The counterexample permits negative diagonal matrix coefficients, as the claimed all-real-matrix domination itself permits them. The pointwise vanishing of the physical diagonal products does not authorize deleting their contributions to the covariance reference.

The result rules out exactly the universal **constant-one** signed product-covariance order described by FPO4–5. It leaves open a larger constant, another norm, restricted coefficients or collision kernels, and other methods of proving a valid product passage. It proves neither that a Gaussian scaling premise is inconsistent nor that \(\Delta<3/4\) is established or excluded. It provides no positive normalized macroscopic plane response.

The original requirement of one fixed \(c>0\), one \(\Delta\in(1/2,1)\), the full real-mesh tempered-distribution limit, all real Schwartz mixed moments, non-Gaussianity, OS axioms and clustering, smooth separated kernels, normalized Riesz two-point function, and full Möbius/SCT covariance remains untouched as an open complete proposition.

**Final verdict: PASS. Required changes: none for the exact two frozen objects in Section 1.**

Only this new review file was written by this reviewer. The author manuscript, author handoff, other work, other units and root/shared files were not modified. There was no mathematical program, simulation, numerical enumeration, CAS calculation or old-checker rerun. Python was used only through uv run for byte counts and content hashes; those operations are identity inspection, not mathematical evidence. No Git or Forum publication was performed. The review is to be read back in full and its final byte/hash identity reported separately, avoiding a self-referential content hash.
