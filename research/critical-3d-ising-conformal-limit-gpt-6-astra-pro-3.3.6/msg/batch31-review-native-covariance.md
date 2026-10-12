# Independent mathematical review of the frozen native-kernel continuation

**Unit:** Ising 3.3.6. **Reviewer:** /root/two_terminal_review. **Date:** 2026-10-12 UTC. **Verdict:** **PASS for the complete stated finite theorem scope, with zero blockers, zero required corrections and zero author-proof repairs.**

The object reviewed is [native-kernel-shared-root-separator-response.md](sandbox:/workspace/scratch/99a2c69f634e/native-kernel-covariance-continuation/native-kernel-shared-root-separator-response.md), frozen at **15:17:18 UTC**. Its identity is **29417 bytes / 407 LF / CR0**, SHA256 `6b05894258e734b02d9276b2ec3244b495845a9795937494a54ac61318a8dcca`, Git blob `2931c1ed0f8293da8b9bbaef24fa05f3456e5fb0`.

I personally read and analytically reconstructed **NQ1–32, all four theorems, their complete proofs and the unnumbered extensions and limitations**. The original finite two-replica normalization, native strengths, membership conditioning and fixed-observable distinctions are correct. The one-half ceiling is a matrix statement valid for arbitrary real coefficient vectors; its entrywise residual sign is separately justified by GKS. The lower bounds and stochastic comparison retain their necessary positive-order or separator hypotheses.

This is **one complete independent nonauthor review**. A disclosed supplemental agent checked NQ11–22 after reading the full main; its assistance does not add a second whole-manuscript vote. Root and the continuation developer are authors of the combined argument and supply no current nonauthor vote. I supplied no repair, new missing hypothesis or replacement proof to make the candidate pass.

The general nonseparating disjoint-pair native covariance sign, unrestricted exterior-law comparison, positive macroscopic retained Gaussian mass, non-Gaussian amplitude, and the original full non-Gaussian conformal scaling-limit goal remain **OPEN**.

## 1. Binding, independence and reading scope

The four current author objects were read completely and bound as follows. All counts refer to exact bytes; no newline, carriage-return, typography or whitespace normalization was applied.

| Current object in native-kernel-covariance-continuation/ | Bytes / LF / CR | SHA256 | Git blob |
|---|---:|---|---|
| native-kernel-shared-root-separator-response.md | 29417 / 407 / 0 | 6b05894258e734b02d9276b2ec3244b495845a9795937494a54ac61318a8dcca | 2931c1ed0f8293da8b9bbaef24fa05f3456e5fb0 |
| source-ledger.md | 10736 / 67 / 0 | 23013532159e3785f6ab3aefb2879fe6b53fefc367a20212703c2a10ed2ffebf | 363b457be297d5c5f2d9dfa0b657d7eed9fd80cb |
| source-manifest.json | 5523 / 120 / 0 | 5577da2f58fab8c168ab2436465881e2cbe016b3ae6e3e015b97125cec4b9eb0 | b9aafd1e0eec09ea077eba121e11eca7ca6225c6 |
| author-freeze.json | 5903 / 162 / 0 | 11de464fe26be884bff5c9f43bedc91d1f61bb3839d29bf63ffe77e9c42a74ef | bf930ae8b46b9faa80cc57c5d99d3d867546fde6 |

The initial metadata audit checks 27 supplied declarations against 16 distinct files and verifies all five retained-copy/origin relations. The supplementary audit checks all six metadata declarations in the two operative checkpoint receipts; it also verifies the older receipt's different historical WB path. All declarations and equality relations match. These checks establish which text was reviewed; they do not prove its mathematics. The final receipt separately records unchanged-input checks and the identities of this report and its companion records.

The five complete retained source bodies are WB, its paired WBR report, the prior NK checkpoint, its receipt, and root's separator note: **775 LF / 66876 bytes** in total. Both continuation history records were also read completely. The complete WB and WBR UTF-8 bodies were freshly fetched read-only at immutable commit `9d1170af23bfab7dde9eedc45d29d91cbf337d49`; the fetched bytes, local canonical bytes and frozen copies agree, and their computed blobs match the separately returned tool blobs. The full fetched proof and paired report were read. An earlier truncated combined display of the current main and ledger was replaced by separate full untruncated readings before any complete-reading claim.

The [source-reading-scope.md](sandbox:/workspace/scratch/99a2c69f634e/native-kernel-covariance-review/source-reading-scope.md) records every complete source read, the operative depth and the boundaries on ancestor adoption. In particular, an earlier source PASS is not used as a substitute for checking the current argument. WB14–17 are rederived below; WB's blue-edge and infinite-cylinder results are not current theorem inputs.

I previously completed the separate TT nonauthor review. Its bound reading record expressly says that NK was not opened or used there. I had no prior NK author, developer or live-formula role. The prior TT task included my own complete reading of the returned Lebowitz renderer; that remains a prior personal classical-source reading, with its renderer limitations disclosed. No TT theorem is imported into this argument.

## 2. Exact finite law and native kernels: NQ1–5

The setup is one finite undirected graph, distinct endpoints on each edge, finite nonnegative original strengths, free boundary and zero external field. Normalized counting partitions in NQ1 are appropriate, including the empty graph. Products of repeated spin labels cancel by symmetric difference, and an empty marked set gives the constant one. Finite global spin flip kills odd moments. The classical finite GKS inequalities apply to the stated nonnegative interactions and give both moment nonnegativity and covariance nonnegativity for spin monomials.

For fixed overlap eta, the transformation from the pair `(sigma,sigma')` to `(sigma,eta)` is a bijection. Substituting `sigma'=eta sigma` gives exactly the coefficient `J_e(1+eta_u eta_v)` in NQ2. The interaction is `2J_e` within either eta sector and zero across the sectors. There is no boundary field left on either sector, and the conditional law is the product of the two free native Ising measures.

For one fixed allocation, the original pair has counting factor `2^(-2|V|)`. Summing its compatible sigma assignments contributes

\[
2^{|V|}Z_A(2J)Z_{A^c}(2J).
\]

After division by the original squared partition function, this gives precisely the `2^(-|V|)` factor in NQ3. The conditional moment factors into the two sector moments, and the tower property gives `E_rho K_S=g_S`. Every original pattern and every compatible pair has positive mass at finite strengths, so every overlap allocation has strictly positive mass.

For a pair, opposite eta signs place one mark in each free sector, making both one-point factors vanish. Equal signs put the two marks in one sector and give NQ4. If their positive-strength sector graph is disconnected between them, independent component spin flips make the correlation zero. The diagonal convention is compatible with cancellation of repeated marks.

Each sector is a finite zero-field ferromagnet. Its even moments are nonnegative, its odd moments vanish, and every spin product has absolute value one. Thus `0<=K_S<=1`. Reversing every eta sign exchanges the sector factors without changing their product, proving the global invariance in NQ5. If `eta_S=-1`, the minus sector contains an odd number of S marks and its factor vanishes; consequently `eta_S K_S=K_S`. The allocation weight has the same reversal symmetry, so each single-root sign pin has probability exactly one half.

**Disposition:** NQ1–5 and the support, normalization, disconnected-sector and symmetry statements are correct under the actual original law. No endpoint reweighting, source-current law, auxiliary FK marginal or externally changed original law occurs.

## 3. Partition interpolation, membership FKG and association: NQ6–10

The partition inequality uses fixed nonnegative strengths on induced finite graphs. For `M=B intersection C`, `X=B minus C` and `Y=C minus B`, the interpolation in NQ7 scales the M–Y interactions in both relevant graphs and the X–Y interactions only in the larger graph. At zero interpolation parameter, Y is detached from the rest in both partition functions that contain it. Its unnormalized partition factor cancels, leaving `L_0(0)=0` exactly, including empty pieces.

Differentiation of the finite sums gives NQ8. In each M–Y difference, start from the smaller M–Y graph, add X as independent vertices, and turn on all its nonnegative interactions. The marked edge correlation cannot decrease by GKS. Each X–Y correlation in the remaining sum is nonnegative. Therefore the derivative is nonnegative throughout the interpolation and NQ6 follows. The normalized partition factors produce the same inequality because the vertex cardinalities obey the stated union/intersection identity.

Taking complements interchanges union and intersection. Multiplying NQ6 for A and its complementary factor therefore proves log-supermodularity of the exact positive allocation weight NQ9. Fixing some vertices into each sector restricts this weight to the Boolean interval `P subset A subset V minus M`; the interval is a lattice and the positive finite FKG lattice theorem applies to arbitrary increasing real functions on it. This is membership-pinned allocation association. It does not require, or assert, a blue-edge marginal lattice condition.

The separate domain-monotonicity statement follows from the same finite GKS operation: embed the smaller graph by adding isolated vertices and turn on the missing nonnegative strengths while retaining the marked set. This is valid for each fixed even moment. It remains valid when the prescribed strengths for a kernel differ from those defining the actual allocation law.

For Theorem 1, every coordinate of a native common-root row is globally eta-reversal invariant. The whole vector therefore has identical laws in the two single-root sign strata, so its unconditional law equals its law under the plus root pin. On that pinned lattice, the j coordinate is zero before j enters A and is a nonnegative free two-point moment afterwards. Entry of j cannot decrease it, and GKS controls subsequent enlargements. Composing the coordinates with any increasing real function preserves monotonicity; pinned FKG proves association of the entire vector. The proof handles arbitrary finite cycles without a tree hypothesis.

Exactly the same reasoning applies to NQ10. The prescribed graph is finite and fixed, its vertices lie in V, and its ferromagnetic strengths and marked endpoints are fixed. Intersecting its vertex set with the growing root sector gives nested induced graphs. Its kernel is globally invariant and increases under the plus root pin, regardless of whether its graph or strengths match the actual original model. The extension is a theorem about fixed functions of eta; it does not turn those functions into the actual law's conditional spin means.

For the several-anchor statement, the equal-anchor event is the disjoint union of its all-plus and all-minus anchor strata. Reversal preserves the whole kernel vector and exchanges the strata. Its conditional vector law is therefore the all-plus pinned vector law. Every listed pair has an anchor endpoint in the plus allocation and is increasing, so the same proof applies. With more than one anchor, the equal-anchor event is still conditioned on. Its removal is neither needed nor asserted.

**Disposition:** NQ6–10, Theorem 1, the prescribed-kernel extension and the conditional several-anchor extension pass. The classical finite FKG lattice theorem and finite GKS remain explicit named inputs; the finite partition and domain arguments are fully reconstructed.

## 4. The one-half covariance ceiling and signed coefficients: NQ11–14

Take the exact replica average `Y_S=(sigma_S+sigma'_S)/2`. The independent original replicas give

\[
\operatorname{Cov}(Y_S,Y_T)
=\tfrac12\operatorname{Cov}_{\mu}(\sigma_S,\sigma_T).
\]

Conditional on eta, `Y_S=1_{eta_S=+1} sigma_S`. Because NQ5 makes `K_S` vanish when that indicator vanishes, its conditional mean is exactly `K_S`. For fixed eta, the two indicators are constants. Thus their product multiplies the native covariance `U_{S,T}` and gives NQ13. Total covariance then yields the exact matrix identity NQ14 with no lost factor.

The residual matrix R is the expectation of the conditional covariance matrix of the entire Y vector. For any real coefficient vector a, its quadratic form is

\[
a^{\mathsf T}Ra
=E_{\rho}\!\left[\operatorname{Var}\!\left(
\sum_S a_S Y_S\,\middle|\,\eta\right)\right]\ge0.
\]

This proves the upper matrix order for **arbitrary signed real coefficients**. The lower matrix order follows because the native matrix is itself a covariance matrix. Empty sets, duplicated coordinates and cancellation among signed coefficients do not affect either argument.

The entrywise residual claim uses additional information. The conditional native model is still a finite ferromagnet on V with zero strengths across the two sectors. GKS gives `U_{S,T}>=0`, and the two indicators are nonnegative. Hence every entry of R is nonnegative and the entrywise ceiling NQ12 follows. Positive semidefiniteness alone would not give that entrywise conclusion; the proof correctly separates them.

Equivalently, for a fixed signed source `X=sum_S a_S sigma_S`, with its corresponding native conditional source, the variance ceiling is valid for every real a. It does **not** establish entrywise positivity of the native covariance matrix. It also supplies no positive lower bound on a signed quadratic form beyond zero. Later entrywise lower bounds cannot simply be summed against mixed-sign products `a_S a_T` without an additional argument.

The conditional residual identity also shows why neither a positive residual entry nor a PSD native matrix resolves the nonseparating disjoint-pair sign. The manuscript explicitly retains this distinction.

**Disposition:** NQ11–14 and all stated matrix, entrywise and signed-coefficient implications are correct. The half constant is justified analytically in Section 7 below.

## 5. Pinning the endpoints of the same pair: NQ15–18

Let T contain two distinct vertices. The original product `sigma_T` takes both signs with positive probability, while GKS gives its nonnegative mean r. Thus `0<=r<1`; in particular, the denominators in NQ16–18 are positive.

For `W=eta_T`, independence gives `E W=r^2`. Since W is measurable with respect to eta, the tower property and cancellation of repeated labels give

\[
E(K_SW)=E(\sigma_S\eta_T)
=E(\sigma_{S\triangle T}\sigma'_T)=rh.
\]

The two binary-stratum conditional means are consequently `(s±rh)/(1±r^2)`, with stratum probabilities `(1±r^2)/2`. In the special case `S=T`, h is one and s is r. This yields the plus mean `2r/(1+r^2)` and a zero minus mean; the stronger pointwise zero minus statement already follows from the native pair support.

Subtracting the two S means gives `2r(h-rs)/(1-r^4)`, precisely NQ17. The within-minus covariance with `K_T` is zero because that coordinate is identically zero there. The product of the two mean differences and `p(1-p)` reduces to

\[
\frac{r^2}{1+r^2}(h-rs).
\]

Together with the plus-stratum covariance, this is NQ18. The derivation applies to every even S and requires no separator. In particular, it does not itself establish a sign for the remaining plus-stratum covariance.

The event here pins the **two endpoints of T** to have equal overlap signs. This is different from NQ27–28, which pin one endpoint from each of two disjoint pairs. Keeping that distinction is essential to the later monotonicity argument, and the manuscript does so explicitly.

**Disposition:** NQ15–18 are exact, including the zero-correlation endpoint and the general even-set statement.

## 6. The separating-pair theorem: NQ19 and its extensions

Under `W=+1`, global eta reversal preserves both kernels and equates their conditional joint law with the law under the two plus membership pins on T. The native pair kernel of T increases on that lattice by the common-root domain argument.

Now suppose an S mark lies in the minus sector. Its connected component in the induced positive-strength minus graph cannot contain either plus-pinned vertex of T. It lies inside an ambient component of `G_+ minus T`. The separator hypothesis places at most one S mark in that ambient component. The chosen native component contains one, so it contains exactly one. Flipping every spin in that free connected component preserves the native weight and reverses the S product. Its conditional factor is zero, hence `K_S=0` for this allocation.

This argument applies whenever any S mark is missing from A. If all S marks are in A, NQ3 gives the nonnegative free even moment `G_A,2J(S)`, which increases by GKS as A grows. An increase that first includes the last missing S mark moves the value from zero to a nonnegative value. Thus K_S is increasing everywhere on the two-pin lattice, and pinned FKG gives `c_T^+(S)>=0`.

Inserting that sign into NQ18 gives the lower coefficient in NQ19. The universal entrywise ceiling supplies the upper coefficient. The proof does not discard a negative conditional contribution; it proves that the remaining conditional contribution is nonnegative for the stated component class.

For another pair S, intersection with T leaves at most one mark outside the removed pair, so the hypothesis is automatic. For disjoint S, the hypothesis says exactly that the two S marks lie in distinct components after removing T. When the reversed separation also holds, applying the theorem with S and T exchanged yields the other coefficient and taking their maximum is justified by the original GKS sign.

For larger even S, merely meeting T is not enough. Each component after removal must obey the stated mark count. The manuscript states this explicitly. Zero-strength edges are excluded from `G_+`; retaining them as connectivity would give the wrong hypothesis. Arbitrarily dense components and overlapping cycles cause no problem because the proof uses free component spin flip, not a tree factorization.

**Disposition:** Theorem 3, NQ19, its general even-set extension, pair characterization and reversed-separation improvement all pass exactly as stated.

## 7. Common-root quantitative bounds and finite sharpness: NQ20–22

For `T={i,j}` and `S={i,k}`, symmetric difference gives `g_{S triangle T}=g_jk`, including the case `k=j` where it becomes one. NQ18 therefore gives NQ20. Under the equivalent pins `eta_i=eta_j=+1`, both kernels are increasing in A, so its remaining conditional covariance is nonnegative.

Exchanging j and k gives a second lower bound. GKS makes `g_jk-g_ij g_ik` nonnegative, so the larger of the two coefficients is valid. Combining with NQ12 gives NQ21. The covariance is therefore nonnegative for every common-root pair on an arbitrary finite graph, and the whole-row association already proves the corresponding qualitative statement for increasing functions.

When `k=j`, the same identity is a total-variance decomposition, with the between-stratum contribution

\[
\frac{b^2(1-b^2)}{1+b^2},\qquad b=g_{ij}.
\]

This gives NQ22 and its universal lower bound. On a single edge, the exact two-spin correlation is `b=tanh J`; doubling the strength gives `2b/(1+b^2)`. The native kernel takes this one value on the plus overlap-product stratum and zero on the minus stratum, so the plus conditional variance is exactly zero. NQ22 therefore attains its lower bound.

The original pair variance is `1-b^2>0` at every finite strength. Dividing yields `b^2/(1+b^2)`, which tends to one half as the strength tends to infinity **through finite values**. A smaller universal matrix-ceiling constant would in particular fail for this one-coordinate family. This proves optimality without asserting any identity at an infinite-strength state or dividing by its zero variance.

At zero strength b is zero, the native kernel and its variance are zero, and the original pair variance is one. The lower coefficients in NQ21 may vanish in other regimes as the original correlations vanish. No uniform positive macroscopic variance fraction is proved.

**Disposition:** NQ20–22, the variance equality case, the diagonal convention and the sharp uniform half constant are correct.

## 8. General disjoint pairs and the retained obstruction: NQ23–28

For four distinct marks, conditional expectation gives

\[
E_{\rho}[\eta_k\eta_l H]
=E[\eta_k\eta_l\sigma_i\sigma_j\sigma_k\sigma_l]
=E[\sigma_i\sigma_j\sigma'_k\sigma'_l]
=g_{ij}g_{kl}.
\]

This is NQ23 under the original independent replicas. It does not use a changed source or allocation law.

A free native sector with odd marked parity makes H vanish. In a two-and-two marked allocation, the sector independence makes H the product of the two native pair correlations for that pairing. In the all-equal marked allocation, native GKS gives `U_ij;kl=H-K_ij K_kl>=0`. The multiplier in NQ23 is plus on the all-equal and ij|kl cases, and minus on the two crossing pairings. The product `K_ij K_kl` is supported only on the first two cases. Subtracting NQ23 from `E(K_ij K_kl)` cancels the matching two-and-two term and leaves the two positive crossing terms minus the all-equal native connected term. This is NQ24, with every expectation under the same rho.

Since `E H=g_ijkl`, subtracting NQ23 from this identity shows that the sum of the two crossing terms is exactly half the original covariance of the two pair monomials. Hence NQ25 follows. It also matches NQ13 directly: under the indicator that both eta-pair products are plus, the ij|kl native covariance is zero because the two pair monomials belong to independent sectors; the residual is therefore precisely the all-equal contribution.

The unknown general sign is the comparison of that nonnegative residual against half the original covariance. GKS supplies its lower sign, not the required upper estimate. For the proved separator class, subtracting the NQ19 lower bound from NQ25 gives

\[
E[\mathbf1_{\Omega_0}U_{ij;kl}]
\le \frac{1-g_T^2}{2(1+g_T^2)}D_{S,T},
\]

which is NQ26. Its coefficient and scope are correct. It is not established for a general nonseparating disjoint pair.

For the alternative pins, set `W'=eta_i eta_k` and `a=g_ik`. The same binary-stratum calculation uses `E(K_ij W')=a g_jk` and `E(K_kl W')=a g_il`, giving NQ27. Global reversal makes the plus-stratum joint law equivalent to the pins i and k both plus. Both kernels then increase, so `d_plus>=0`.

For the minus stratum, use the equivalent pins i plus and k minus. `K_ij` increases in A. `K_kl` decreases: its root sector is the complement, which shrinks as A grows, and moving l out of that sector sets the kernel to zero. Applying FKG to the increasing pair `K_ij,-K_kl` gives `d_minus<=0`. The proof keeps this contribution with its actual nonpositive sign.

The two mean differences are exactly those stated before NQ28. Multiplication by the two stratum probabilities yields its between-stratum term. The factors `g_jk-a g_ij` and `g_il-a g_kl` are original monomial covariances and are nonnegative by GKS. Since i and k are distinct and strengths finite, `a<1`; the denominator `1-a^4` is positive. Thus the last term is nonnegative while the magnitude of the opposite-pin covariance remains unresolved.

**Disposition:** NQ23–28, their signs, normalizers, pin choices and the statement of the remaining general obstruction all pass. Neither the mixed-order blue theorem nor the matrix ceiling is used to erase the negative conditional remainder.

## 9. Fixed-observable differential and finite response: NQ29–30

In NQ29, F is explicitly fixed as a function of eta while the original strengths change. If the changed pair's endpoints have opposite eta signs, its strength enters neither native sector partition. If they have equal signs, differentiating that sector partition with respect to the original strength contributes twice its native pair correlation. Differentiating the squared original partition denominator contributes `-2g_T`. This gives the exact score `2(K_T^J-g_T^J)`.

The score has zero expectation by `E_rho K_T^J=g_T^J`, which checks compatibility with probability normalization. Differentiating the finite expectation of any fixed real F then gives the stated covariance formula. For an absent edge included at zero strength, the allowed physical derivative is the right derivative along nonnegative strengths. The current superscript on the score kernel is necessary: an old fixed observable is not silently relabelled as a later model's conditional expectation.

For NQ30, the two original replicas are each multiplied by `1+t sigma_T`, with `0<=t<1`; both weights are positive and the single-replica normalizer is `1+t g_T`. Keep the base native `K_S` fixed. Expansion of the pair multiplier has two linear terms and one quadratic term. Conditional means of both `sigma_T` and `sigma'_T` equal the base `K_T`, because `eta_T K_T=K_T`. The two linear terms are consequently `E K_S K_T`. The quadratic term is `E K_S eta_T=g_T g_{S triangle T}` by the exact original identity already checked in NQ16.

Subtract the old mean times the squared pair normalizer. The linear difference is twice the base native covariance and the quadratic difference is `g_T` times the original monomial covariance. This yields NQ30 with denominator `(1+t g_T)^2`. No derivative of K_S is included or needed.

For a finite nonnegative strength increase delta, the two-value exponential identity gives `t=tanh delta`; the common cosh factors cancel. On the separator class, both covariance terms on the right are nonnegative, giving the claimed nonnegative single increment. At delta zero, t is zero and the increment vanishes. An infinite increase is not included in this finite identity's stated use.

The identity itself can be linearly combined with signed coefficients because expectation is linear. Its sign consequence cannot be extended to a mixed-sign source merely by summing the individual nonnegative terms. Nor can this base-kernel calculation be iterated by pretending that the same old kernel is each successive law's native conditional mean. Theorem 4 supplies the separate argument for the class that does iterate.

**Disposition:** NQ29–30, original-law normalizers, zero-edge derivative and finite multiplier interpretation all pass, including the restriction that the old kernel stays fixed.

## 10. Arbitrary finite star strengthening: NQ31–32

Consider one current strength on the root edge ij and increase it by a finite delta. Under the plus root pin, i belongs to A. If j is absent, the changed edge crosses the eta sectors and neither unnormalized native partition changes. The ratio of allocation weights is one. If j is present, only the plus partition changes; its ratio is the native expectation of `exp(2 delta sigma_i sigma_j)`. The exact two-value exponential identity gives the second branch of NQ32.

This positive ratio increases with A. Within the j-present region, GKS gives the domain monotonicity and the sinh coefficient is nonnegative. At a transition where j first appears, the new branch is at least one because the native pair correlation is nonnegative, cosh is at least one and sinh is nonnegative. At delta zero, both branches equal one. Thus the whole ratio, rather than only one branch, is increasing on the pinned lattice.

The old pinned allocation law is FKG. For the theorem's fixed increasing real F, its covariance with the ratio is nonnegative. Dividing by the positive mean ratio gives the new pinned expectation at least the old pinned expectation. Global eta reversal preserves each model and F, so each pinned expectation equals its own unconditioned expectation. This proves a single step of NQ31 with the correct normalization.

A finite graph has finitely many changed root edges. Each intermediate strength vector remains finite and nonnegative, hence its pinned law has the same FKG property. The **same fixed F** remains globally invariant and increasing throughout the sequence. Applying the one-step argument successively therefore proves the complete comparison.

For an increasing function of an old common-root native vector, or of the predetermined vector in NQ10, the composed F has exactly those two properties. This proves stochastic comparison of the whole fixed vector in the coordinatewise increasing order. Real F may take negative values; finite association and the ratio argument apply to real increasing functions and do not require a nonnegative range. A mixed-sign linear combination of row coordinates need not be increasing, so no corresponding sign comparison follows merely from the row result.

If neither endpoint of the changed edge is the designated root, its native contribution can lie in either sector. The proof then has no common-root monotonicity for its whole ratio. The manuscript explicitly leaves general nonstar external-law changes outside the theorem.

**Disposition:** Theorem 4 and NQ31–32 pass for the complete stated finite star class, including zero initial star strengths, overlapping cycles and predetermined old kernels. No old/current-kernel substitution is used.

## 11. Endpoint, support and scope audit

| Case | Verified behavior and limitation |
|---|---|
| Empty marked set | Its original and native moments are one; its covariance row is zero. All matrix and pair-pinning identities remain valid. |
| Repeated marks and diagonal pair | Symmetric-difference cancellation gives the constant diagonal kernel and NQ22 when the two pair indices coincide. |
| Zero strengths | Full finite allocation support remains. The separator graph deletes zero-strength edges; zero initial star strengths are permitted. |
| Disconnected native sectors | An odd marked component has zero moment by its independent free spin flip. This includes disconnected pair endpoints. |
| A pair with original correlation zero | Its native kernel is nonnegative and has zero mean under a full-support rho, so it vanishes pointwise. NQ16–18 remain defined and exact. |
| Original covariance zero in a proved positive class | Its nonnegative lower bound and zero one-half upper bound force zero native covariance. This does not assert that every unproved disjoint entry is nonnegative. |
| Finite positive strengths | Distinct original endpoint products take both signs, so `r<1` and `a<1`; all binary-stratum denominators remain positive. |
| Zero finite update | The differential is interpreted within the nonnegative parameter domain; the finite multiplier and star ratio yield zero change at delta zero. |
| Arbitrarily large finite strengths | The proofs remain finite. The single-edge ratio approaches one half; no infinite-state conditional denominator is evaluated. |
| Signed source coefficients | The PSD ceiling applies to arbitrary real coefficients. Association and stochastic order apply to increasing tests; a mixed-sign row combination requires its own monotonicity check. |
| Infinite volume or infinite allocations | No conditional native state, uniqueness assertion, or nonlocal-kernel convergence follows here. Cylinder convergence alone is not used to replace finite native expectations. |

The paper makes no critical-parameter, exponent, conformal-invariance, continuum-uniqueness or positive-amplitude inference from these finite statements. The lower coefficients can vanish as original correlations vanish. The half ceiling is an upper comparison and supplies no positive macroscopic Gaussian component by itself. These limits on the conclusion are mathematically appropriate, not unresolved defects in the finite theorems.

## 12. Operative sources and exact development roles

WB's full proof and WBR's full paired review were personally read, including their source and role statements. The operative WB input is the finite partition/domain and membership-pinned allocation argument in WB14–17. It has been independently reconstructed in Section 3 above. The native two-replica law was also reconstructed directly. WB's open-blue-edge theorem, its infinite cylinder passage and its GS/SF/PIMS ancestry are not silently adopted as current premises. No new whole-ancestor review vote is issued.

The complete prior NK checkpoint and receipt were read as development, with their equations rederived in the current proof: common-root association, the two disjoint-pair remainders and the external multiplier. Their explicit author is /root/peer_survey_recent under root's direction; the multiplier's /root/peer_survey_early origin remains credited. A historical checkpoint labelled unreviewed is not converted into a prior acceptance by citation.

Root's complete 82-LF separator note was read as new author-side development. Its own-pair identity, pair separation argument, even-set extension proposal and general ceiling discussion are checked in the actual finished main. In particular, the finished even-set proof supplies and correctly uses the marked minus-component argument; the earlier note's pending status is not used as proof. The continuation agent's ceiling, quantitative interval, prescribed-kernel and star comparison developments remain credited as author work. Both continuation history records were read as formation records, with their declared bindings checked separately.

This reviewer's prior TT source reading is disclosed and bound. It does not make this reviewer an NK developer, and no TT theorem is used here. The prior personal Lebowitz renderer reading supplies classical context only; no new NK primary PDF byte identity, full original GKS/FKG proof reconstruction or successful page-image audit is claimed. Finite GKS and the positive finite FKG lattice theorem remain the named classical inputs. The authored finite arguments that use them have all been checked rather than accepted from source verdict labels.

The supplemental checker, /root/two_terminal_review/nk_adversarial_check, personally read the full main and supplied an adversarial examination of NQ11–22 and associated endpoints. Its complete substantive scope and reasoning are preserved in [supplemental-adversarial-check.md](sandbox:/workspace/scratch/99a2c69f634e/native-kernel-covariance-review/supplemental-adversarial-check.md). It did not undertake a complete source-chain audit. I independently checked the same mathematics as well as the rest of the main and every operative retained body. The combined review counts once.

## 13. Claim coverage and final disposition

| Claim range or unnumbered result | Review disposition |
|---|---|
| NQ1–5: actual law, normalization, native support and reversal | PASS; Section 2 |
| NQ6–9: partition interpolation and pinned allocation FKG | PASS; Section 3 |
| Theorem 1, NQ10, prescribed kernels and several anchors | PASS with the stated anchor conditioning; Section 3 |
| Theorem 2, NQ11–14: matrix ceiling and entrywise residual | PASS, including arbitrary signed matrix coefficients; Section 4 |
| NQ15–18: own-pair conditional means and exact covariance | PASS without a separator assumption; Section 5 |
| Theorem 3 and NQ19: pair/even-set separator class | PASS with the exact component mark hypothesis; Section 6 |
| NQ20–22: quantitative common root, variance and sharpness | PASS through finite-strength identities; Section 7 |
| NQ23–26: four-mark native remainder and separator estimate | PASS; general nonseparating comparison remains open; Section 8 |
| NQ27–28: different-pin means and signed remainder | PASS with the nonpositive opposite-pin term retained; Section 8 |
| NQ29–30: fixed-function score and base-kernel multiplier | PASS; no unjustified iteration; Section 9 |
| Theorem 4, NQ31–32: whole fixed row under star changes | PASS with F fixed at every step; Section 10 |
| Empty/zero/disconnected/finite-large endpoints and scope | PASS with no infinite native-law or scaling inference; Section 11 |

**Required corrections: 0. Blocking defects: 0. Unresolved claims inside the manuscript's stated proved finite scope: 0. Candidate proof repairs supplied by this reviewer or the supplemental checker: 0. Current complete nonauthor votes supplied by this combined review: 1.**

The exact formation audits, canonical source fetch record, source reading record and review receipt are evidence of text identity and review scope. The mathematical verdict rests on the analytic reconstruction recorded above. The report and companion records are read back before formation of the final binding receipt; the receipt separately records the final unchanged-input check.

Only `native-kernel-covariance-review/` was written in this NK task. No frozen candidate, source, former checkpoint, prior review, repository, other unit, peer or Forum item was modified. `AGENTS2.md` was not read; the permitted AGENTS.md and own ENTRY.md had been read under the review instructions. No mathematical, numerical or symbolic program, configuration enumeration, parameter scan, simulation, fit, received helper, old checker or Actions run was used. Python was used only as `uv run --no-project` for text/file/JSON and byte metadata.

The complete finite manuscript passes this independent review. The original full non-Gaussian conformal scaling-limit objective remains **OPEN**.
