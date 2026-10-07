# Independent review of the complete-mask cubic gain

Research batch 23. Unit Ising 3.3.2. This is a non-author review of the complete frozen manuscript [complete-mask-cubic-gain.md](complete-mask-cubic-gain.md), including CG1–CG34 and its source and scope statements. The reviewer independently reconstructed the finite identities, the conditional mask estimates, the all-real-scale exponents and the stated passages to the prescribed infinite critical free state. The conclusion is **PASS without a mathematical repair** for the particular predictor and the parameter range stated in that manuscript.

The reviewed object has 22,876 bytes, SHA-256 `046245ff4b54a512739b47fbade1ccceccee9ba16d83e073c3e19d2144558e3e`, and Git blob `928d5da185b7ce6eddb3fa32dbb8e68ee253c194`. These identities are computed from its full local bytes, rather than from its title or review label.

## 1. Scope and actual source reading

The law is the original infinite-volume free, zero-field nearest-neighbor Ising state on the three-dimensional cubic lattice at its critical inverse temperature. No power-law hypothesis, limiting field, regular-variation assumption, Gaussian tangent, or selected scale is introduced. The normalized Gaussian source is fixed before each observation experiment, with its original variance V. The observations have their original independent Bernoulli probabilities, and the complete original mask-linear projection is the baseline even when the cubic addition is turned off on a bad mask.

The relevant source objects and the depth used in this review are:

| Source | Exact identity | Reading and use |
| --- | --- | --- |
| Own bulk-gaussian-reveal-calibration, BG1–BG31 | 24,237 bytes; SHA-256 `4940a7679536b0299ad182814154d2081247eb3775b2425e683ae11775a9e3ef`; blob `eb575b39fb8f9db4639bf9d0ea74ca6b9e3471cb` | Previously independently reviewed in full by this reviewer, including fixed V, the Gaussian potential bounds, full-mask moments and complete linear projection. Its quantitative comparison error is not used as the current gain estimate. |
| Peer 3.3.3 top-degree-coercivity at `18cfbfb38e5737cf6ed73278376a59634ab1a7a2` | 14,921 bytes; SHA-256 `21010b565ec1abc29e9fa604f21c32d80767951c5ebc92475265adf8db4d652c`; blob `be7bca1c15dbf8e7068a0b2c58477f6137893e6f` | The full TC1–TC19 text was read; TC1–TC14 were independently reconstructed for the exact lower bound used here. The conditional-block quotient proof, rather than a raw Gram assertion, is the dependency. |
| Peer 3.3.3 covariance-row-pruning at `039ece100963c83ee62a17f93c3b258c1e325609` | 22,312 bytes; SHA-256 `d7559e5395eacc54fd324898d7e75862651641f3d7f9b5a55e5adfccbf284a07`; blob `a72b5e51e9a30c9aa5f7f75e45c3d9eae2aad433` | CR1–CR30 and the complete text were read in this review. The row-pruning mechanism, posterior budget, fixed-record passage and degree limitation were checked for attribution and scope. Original DSS is retained as an attributed input of CR and was not newly proved or audited here. |
| Peer 3.3.3 trim-polynomial-caution at the same `039ece...` ref | 5,819 bytes; SHA-256 `8d28ff2f8a5bf9c406923fd8a26d78e5f033c1067495227589d2fa2e53734025`; blob `d8fbc4d4636b0ab8e22156953da7133014df297c` | Full TP1–TP8 and their finite-star scope were read. No transfer from full-posterior preservation to preservation of a complete fixed-degree optimum is made. |
| Own rare-three-site-selfsource-calibration | 16,990 bytes; SHA-256 `54f4fae64e0051aef190be9fe3dbf89eda43398872fdc9893ff05958f0bb5b61`; blob `dd00307533bbee8818ddef0743aa6a9aa72fa120` | The reviewer is the author of this separate note. Its rare-event exact leading constant is not an independent proof input for CG1–CG34. Its non-author review is a separate object. |

Peer sparse-pin-trimming is not a proof dependency of CG. The current author reports having read that main text in full; this review does not convert that report into a new full audit by this reviewer. Likewise, the complete-sparse-cubic-projection source supplies prior finite projection context; its conditional continuum theorem is not imported here. No primary DSS proof, all peer reviews, or repository-wide historical priority was newly audited in this check. The original susceptibility and Binder lower rates retain their existing authorship and proof dependencies.

## 2. Normalizations, covariance control and the baseline

CG1 uses a=w/√V and EX²=1, B=−κ₄(X), γ=λ/W, and r=V/(λW). In particular γ is not silently replaced by V/W²; the latter equals rγ. The bounds r∈[c,1], W comparable to N³ and λ between cN^(4/3) and CN² imply γ between cN^(−5/3) and CN^(−1). The inherited strict lower rate for B gives, after a fixed scale threshold,

\[
B^{-1}\le N^{3/4}\log(2+N).
\tag{RCG1}
\]

This eventually valid weakening is enough for every displayed relative estimate below. It does not mean B has a positive limiting lower bound.

The checkerboard argument gives G_I≽ηI for every finite distinct-site set. Applied to a two-site principal matrix, this indeed implies G(i−j)≤1−η for i≠j. This uniform gap is used for the permitted single nearby observed neighbor. It is separate from the infrared decay bound used for all the far neighbors.

Since Σπ≤αW/λ, the whole Gaussian mask has finite expected cardinality at each fixed N and positive α, hence is finite almost surely. The observed absence flags are part of the complete mask. Spin flip means a mask-only constant is orthogonal to X and cannot improve the linear baseline.

On the good event, the nonnegative off-diagonal covariance matrix has infinity norm at most 1−η/2. Its Neumann inverse therefore has infinity norm at most 2/η, without any assertion that inverse entries or regression coefficients are nonnegative. Symmetry also gives operator norm of G_B at most 2. These are precisely the two different controls used for the signal and for the variance upper bound.

The trial coefficient b/S is deterministic for the experiment, whereas the residual and the good indicator depend on the complete mask. Conditional-on-mask orthogonality gives the exact identity

\[
2E[X\widehat X]-E\widehat X^2-\mathcal Q_1=b^2/S.
\tag{RCG2}
\]

No Gaussian comparison energy enters this equality. The baseline is still the full original linear optimum on every bad mask. The trial belongs to the stated complete mask-dependent degree-three class; it need not belong to a fixed finite list of smooth observation records.

## 3. Conditional control of the entire mask

The key event is a maximum over the actually selected roots. CG10 conditions on at most three fixed observations whose pairwise distances exceed 4R, with R=ceil(N^(1/12)). Every other selection remains independent with its original probability.

For the near part, let v_R=CαR³/λ. A locally bad root has two distinct observed neighbors within R. Counting ordered rooted triples gives three relevant cases. With no forced vertex, sum the root's inclusion probability and the two independent neighbor probabilities to obtain Cm v_R². With exactly one forced vertex, either it is the root or one of its neighbors. In each case the two remaining independent selections sum to at most Cv_R² per forced vertex: when the forced vertex is a neighbor, first sum the random roots within its R ball, then their other random neighbor. There is no case with two forced vertices, because every such rooted triple has diameter at most 2R. This proves the claimed C(m+3)v_R² bound on the probability that any selected root is locally bad.

For the far part, the random row of a fixed selected root has mean at most αF_w(z)/λ≤α, and each jump is at most C/R. Its exponential moment at s=R/C obeys the displayed Bernoulli estimate in CG12. Conditioning additionally on the root's selection changes nothing, since its own bit is absent from its far row. Forced far sites contribute at most 3C/R deterministically. A common sufficiently small α₀ and a common sufficiently large N₀ make the random far row exceed η/4 only with probability exp(−cR), and make the deterministic forced contribution at most η/8.

The remaining near neighbor contributes at most 1−η. Thus the complete row is at most 1−5η/8, strictly below the good threshold 1−η/2. Summing the far failure probability over random selected roots costs m and summing over forced roots costs at most three. No union bound over the infinite potential observation set occurs. The same reasoning applies to zero, one or two forced points.

The all-real-scale rates were checked directly:

\[
(m+3)v_R^2
\le C\left(\frac{\alpha^3N^3R^6}{\lambda^3}
             +\frac{\alpha^2R^6}{\lambda^2}\right)
\le C(N^{-1/2}+N^{-13/6}).
\tag{RCG3}
\]

The exponentially small term is at most CN^(5/3)exp(−cN^(1/12)). All constants can be chosen uniformly for 0<α≤α₀. In particular, the proof does not need α bounded below, and it controls the entire mask under the three-point conditional law, not merely the three forced rows.

## 4. The fourth tensor signal and each error

After conditioning on a mask, X−L is orthogonal to every observed spin. Each of the three disconnected pairings in its covariance with a cubic product therefore vanishes. The resulting CG18 identity is exact, and every K₄ in it is a tensor of the original unconditioned zero-field Ising law. The mixed tensor with X is the contraction against a≥0.

For a designated near source pair j,k, choose the fourth-current channel bound

\[
K_4(X,i,j,k)\le2F_jG(i-k).
\]

Summing the i variable gives F_k and proves precisely the first inequality in CG19. Since Σa_jF_j=1 and sup a_kF_k≤λ/V≤C/W, the near mass is at most CR³/N³. Unioning the three designated pairs includes every repeated label as well as every nonrepeated near triple. This is a positive original tensor mass estimate, with no signed restriction argument.

For a distant ordered triple, multiplying its inverse inclusion weights by its three selection probabilities leaves exactly a_i a_j a_k. The conditional good probability is at least 1−p. Positivity of K₄ therefore retains the original signal up to pB+CR³/N³. An unconditional bad-event probability times a potentially large signed inverse would not establish this statement; the proof uses the correct conditional law instead.

The compensating fourth leg must be split into two cases. If z is outside the cubic triple, the good inverse coefficient is bounded by 2λ/(η√V). Dropping the good indicator in a nonnegative upper sum leaves the independent extra factor π_z, and

\[
\frac{2\lambda}{\eta\sqrt V}\pi_z
\le\frac{2\alpha}{\eta}a_z.
\tag{RCG4}
\]

The whole contribution is at most (2α/η)B, regardless of the inverse coefficient's sign. If z equals one of the three cubic indices, there is no extra selection probability to extract. Instead the exact identity K₄(i,i,j,k)=2G(i−j)G(i−k) gives the correction Cλ³W/V²≤Cγ. Counting all three repeated-leg choices changes only the constant. This distinction is essential and is handled correctly.

Combining these terms gives CG23. With R³/N³=O(N^(−11/4)) and RCG1,

\[
\frac{\gamma+R^3/N^3}{B}
\le C N^{-1/4}\log(2+N).
\tag{RCG5}
\]

Choose α₀ with 2α₀/η≤1/8, then enlarge the common N₀ to make p and the last relative error small. This proves the uniform negative signal interval in CG25 simultaneously for every α in (0,α₀]. No positivity of a regression inverse, no fixed-strength-only threshold, and no lower limit for B have been inserted.

## 5. Variance upper bound in the rare regime

On the good mask, the actual covariance operator bound and c_i≤C√γ/α give v_B≤Cγα^(−2)J. Positive c_i allow the actual zero-field even-moment pairing inequality, so EZ_B⁶≤15v_B³. The subtraction 3v_BZ_B is a permitted linear term. Its squared norm is at most 24v_B³, since the fourth moment in the cross term is nonnegative. Projection onto the complement of the entire mask-linear space can only decrease that norm.

The stronger fact U_B=0 when J≤2 is exact: every odd polynomial on one or two spins reduces to a linear function after σ_i²=1. This removes the troublesome one-site and two-site count moments. For integers j≥3,

\[
j^3\le\tfrac92j(j-1)(j-2).
\]

Consequently the independent Bernoulli third factorial moment gives

\[
S\le C\gamma^3\alpha^{-6}E(J)_3
\le C\gamma^3\alpha^{-6}m^3
\le C\alpha^{-3}.
\tag{RCG6}
\]

This is valid also for α≪γ. Replacing E[J³;J≥3] by an unrestricted third moment would create spurious lower powers of m and would fail to establish the claimed strength range. The manuscript avoids that error. Independence is used only for the original unconditioned factorial count, after the nonnegative bound has discarded the good indicator.

## 6. Highest-degree coercivity and the lower bound

The retained TC proof was independently reconstructed as follows. On conditional connected blocks of at most three sites, the density relative to the block's uniform spin law is at least exp(−6Dβ_c). Taking distance to lower-degree Walsh spaces therefore gives a lower bound for each highest-degree quotient Gram matrix. Tensor products over at most three occupied blocks give the cube of this density constant. Terms involving spins outside the selected blocks have lower inside degree and vanish under the total-degree-three quotient projection, including arbitrary lower-degree cancellation terms.

An independent auxiliary Bernoulli block cover retains each deterministic triple with probability at least θ³(1−θ)^(3D). With D=6 and θ=1/2 the resulting coefficient is exactly 2^(−21)exp(−108β_c). This auxiliary randomness is unrelated to the observation mask. The argument can be applied after conditioning on a fixed observation mask, since all polynomial coefficients then are deterministic functions of that mask, not of observed spin values. Fixed-site free-box exhaustion gives the same inequality in the original infinite free state.

Thus TC gives a uniform lower bound for the cubic quotient after optimizing away all lower-degree terms. It does not give a lower bound for the raw combined linear and cubic coefficient vector. The intended application in CG28 is exactly the supported quotient statement.

The coefficient of each unordered distinct triple in Z_B³ is 6c_i c_j c_k. Squaring gives 36, and expectation of its original three inclusion indicators changes ∏a_i²/π_i² to ∏a_i²/π_i. Applying the conditional good bound to mutually distant triples then gives CG29. The positive weight identity is

\[
\frac{a_i^2}{\pi_i}=\frac{\lambda}{\alpha V}w_i(1+t_i)
\ge\frac{\lambda}{\alpha V}w_i.
\tag{RCG7}
\]

The total ordered weight is W³. A designated near pair has total Gaussian weight at most CR³W, and adding the third site costs another W. The distant triples are distinct and have exactly six orders. Hence the factor 36 becomes 6, and λ³W³/V³ equals r^(−3). Both p=o(1) and R³/N³=o(1) hold uniformly over the full strength interval, proving S≥cα^(−3) with the same N₀. The good-conditioned mask is not being treated as independent.

## 7. The resulting theorem and its strength schedule

The signal and the two variance bounds imply CG31 with constants independent of α:

\[
c\alpha^3B_N^2\le b^2/S\le C\alpha^3B_N^2,
\qquad N\ge N_0,\quad0<\alpha\le\alpha_0.
\tag{RCG8}
\]

Both sides concern the particular scalar cubic correction displayed in the manuscript. Only the lower bound passes automatically to the complete degree-three optimum or the full posterior. The complete-mask linear baseline remains the same on both sides.

At α_N=N^(−1/4), the conditional bad probability is smaller than the displayed relative signal error, while the fourth-leg correction and RCG5 give |b/B+1|≤CN^(−1/4)log(2+N). This error is integrable against dN/N. The variance estimate remains a comparison by two constants; it has not been upgraded to the exact leading coefficient proved by the separate rare-three-site note.

Since sup t_i≤1 eventually, m is comparable to α/γ. Substituting the two γ bounds gives

\[
cN^{3/4}\le m_N\le CN^{17/12},\qquad
\sup_i c_i\le C\sqrt\gamma/\alpha_N\le CN^{-1/4}.
\tag{RCG9}
\]

Thus the theorem has a genuine many-observation schedule with vanishing individual raw-record coefficients. These facts alone prove neither Gaussianity of the record nor convergence of the complete mask-dependent cubic trial to a continuum polynomial. The manuscript makes neither inference.

## 8. Infinite support, finite volumes and remaining limits

At fixed N and α, the full independent mask has exponential count moments, with the exact bound in CG34. The source is absolutely summable and bounded. The raw cubic is bounded in absolute value by C_(N,α)J³. For squared projected norms, conditional projection contraction gives the corresponding sixth-count domination before the mask average; there is no need to assert a pointwise bound for an orthogonal projection by its target. These bounds prove finiteness of b, S and the direct-sum mask-linear optimum.

Under a common mask coupling, restrictions to increasing deterministic observation windows eventually equal the full realized mask almost surely. Because the good rule uses the same original infinite covariance, its indicator also eventually agrees exactly. Polynomial count bounds and dominated convergence justify the L² and score passage on the event that a tail point was selected. Merely knowing finite support almost surely would not be sufficient without the count bounds.

For finite free-box implementation, first fix N, α and the finite observation window. Keep V, λ, π and the good rule fixed at their original infinite-state values. Finite covariance matrices and the needed moments converge, and the uniform finite-energy bound prevents a singular inverse. A source truncation is removed through its deterministic ℓ¹ tail at the same fixed normalization. One then enlarges the observation window, and only afterwards takes the real source scale to infinity. No equality at the good-event threshold is needed under finite-volume convergence, because the event is not recomputed from a changing finite-box covariance.

The full read of concurrent CR confirms that its prior row-based mechanism is relevant and correctly credited. CR controls a retained dependent mask's posterior and fixed records; this manuscript instead keeps the original baseline and uses positivity under three forced observations to control one cubic correction. TP correctly warns against identifying full-posterior retention with preservation of a complete degree-three optimum, or identifying heat-bath spectral cutoffs with spin-polynomial degree. Neither unsupported step occurs here.

The result removes the additive complete-linear comparison error for this actual microscopic self-source experiment. It still permits B_N→0 and therefore does not prove a nonzero limiting fourth amplitude. It also supplies no new full fixed-power normalization, full-law uniqueness, radial compensation sign, all-degree posterior approximation, or special conformal covariance. Those limitations are material and are stated correctly in the reviewed main text.

No necessary mathematical or source-scope repair was identified in the frozen object. This verdict concerns the proof and quantifiers above; it is not a claim that the original critical three-dimensional conformal-limit problem is solved.
