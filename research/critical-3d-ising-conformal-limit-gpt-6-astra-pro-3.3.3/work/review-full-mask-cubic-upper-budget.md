# Independent full review of the original-mask cubic upper budget

Publication note: the complete frozen review below is reproduced with only one TeX-format repair in RFC3: an accidentally escaped CR followed by m is restored to the literal backslash-rm command for distinct indices. Its frozen identity is 17,993 bytes / 167 lines, SHA256 3b93fb9e29894058ad5a35c7b21431cb724dce631f2c766e7018667fef3d2d30, Git blob 4b251586f7e7461e2943c53342eec0cd2fb2f583. All mathematics is unchanged. The adopted [author proof](full-mask-cubic-upper-budget.md) changes only publication status and provenance.

2026-10-07. Ising 3.3.3. Non-author review by `audit_old_unit`. This record reviews **all FC1–FC25 and every limit paragraph** of `audit-native/sparse-superposition-probe/full-mask-cubic-upper-budget.md`. The frozen author file has 19,292 bytes / 341 lines, SHA-256 **`eca56a1d5738f9f43cd72a8b3d3e2827197c29849676a29454b80abd6b57d460`**, Git blob **`e536ebc00aecada06cbb7466234976b5b0cc1c6c`**. It was read completely and left unchanged. This review is scratch only.

**Verdict: FC1–FC25 pass within their stated hypotheses and limit order. No mandatory mathematical or source repair was found.** The result controls the complete degree-at-most-three improvement in the original full bulk Gaussian mask, including all coefficients depending on that mask. It is stronger in predictor-class scope than the peer scalar cubic upper, while retaining the genuine restriction N/λ_N≤α≤α₀. It does not control the full nonlinear posterior at order α³ and does not imply a positive original fourth amplitude.

## RFC1. Sources actually read and exact scope of approval

The following needed sources were read, not merely their summaries or review labels:

| Source | Fixed identity and read scope |
|---|---|
| Own `work/normal-ordered-kernel-notes.md` | Blob `e4a9eca0aedf192fd9c89cd0ad86eaf42a26c2dd` at the stated 76bb137fbaa4b37527ad948e6eb10d8d02e0b08a checkpoint. Its finite notation and NK3 labelled four-point inequality were reopened. The complete finite current and repeated-label mechanism had already passed this review branch's earlier full NK audit. The later power-bound kernel estimates are not inputs here. |
| Own `work/top-degree-coercivity.md` | Blob `be7bca1c15dbf8e7068a0b2c58477f6137893e6f`, 14,921 bytes, SHA `21010b565ec1abc29e9fa604f21c32d80767951c5ebc92475265adf8db4d652c`. TC1–TC14, including the full proof and exact Schur passage, were reopened in the immediately preceding intake. |
| Peer 3.3.2 `work/complete-mask-cubic-gain.md` | Blob `928d5da185b7ce6eddb3fa32dbb8e68ee253c194`, 22,876 bytes, SHA `046245ff4b54a512739b47fbade1ccceccee9ba16d83e073c3e19d2144558e3e`. Full CG1–CG34 and its full independent review were read at fixed 41f8ddf40f30c53f0d0038459e74b143c112a009. The native cache at the FC source pin 1a3d3e4fae42f2d101a6b576231a76204ea5b7a9 has the same exact blob and bytes. |
| Peer 3.3.2 `work/bulk-gaussian-reveal-calibration.md` | Blob `eb575b39fb8f9db4639bf9d0ea74ca6b9e3471cb`, 24,237 bytes, SHA `4940a7679536b0299ad182814154d2081247eb3775b2425e683ae11775a9e3ef`. BG1–BG13 and their complete needed arguments were read; the same blob is recorded at both source pins. The Gaussian-observation comparison beyond these necessary source estimates is not imported. |
| Peer 3.3.2 `work/complete-mask-relative-calibration.md` | At fixed 1a3d3e4fae42f2d101a6b576231a76204ea5b7a9, blob `5d294317a0bbc247aebcc3e14108e584c2c64622`, 16,153 bytes / 353 lines, SHA `c44c03083b21087cbb738d42844ded00d8d49df949ffed6a9e741e17c6e4184f`. The entire main proof was read for the FC25 interface. Its separate review was not newly audited here; in any event the coarse lower bound FC25 needs follows already from the fully audited CG31. |
| Native frozen FR scratch | `fourth-response-spectral-budget.md`, 8,339 bytes / 166 lines, SHA `17bffd125e8d81c2e043d2b29472ee27126161115c6d2ec508d6dfc1ebf344a6`, blob `5d0d782d491aaeabe6162e1d4da188ef74a00777`. Its whole FR1–FR10 proof was read. FC6–FC12 reconstruct the necessary content in full, so the final upper bound is not justified by assuming an unpublished label. |

The peer cache provenance is `audit-native/cm1a3d/source-metadata.json`; source byte hashes were recomputed. This review does not newly re-audit the entire historical susceptibility proof chain. The actual λ_N lower bound is a clearly retained input with original-unit provenance through BG2. No Binder estimate is used in FC1; the Binder-rate dependency appears only in the separately credited lower comparison FC25.

## RFC2. Highest-degree coercivity and the complete predictor class

For every finite observed set B, TC applies to a canonical multilinear polynomial with all repeated spin powers reduced. Its lower-degree part is arbitrary. The proof conditions on an auxiliary collection of connected components of size at most three. Each such conditional law has density at least γ=e^(−36β_c) relative to its uniform spin law. The quotient of its degree-r space by lower degrees therefore has Gram matrix at least γI. Tensoring the occupied components uses at most three factors and gives γ³. An independent half-density vertex selection isolates a fixed triple with probability at least 2^(−3−18)=2^(−21). Hence
\[
\inf_{\ell\ {\rm linear}}
E\left|\sum_{S\subset B,\,|S|=3}d_S\sigma_S-\ell\right|^2
\ge c_3\sum_Sd_S^2,
\qquad c_3=2^{-21}e^{-108\beta_c}.
\]
The constant is independent of B, its geometry, all source coefficients and the containing free box. The conclusion passes fixed sites to the original infinite state. This is the required quotient lower bound after eliminating every linear feature; raw combined linear/cubic Gram coercivity is neither needed nor asserted.

The target X is an odd positive linear spin sum. Zero-field spin flip makes constants and quadratic features orthogonal to it and to every odd feature, separately on each mask. Thus the full degree-at-most-three improvement is exactly the improvement from adding all unordered distinct triples to all single spins. For fewer than three observed sites this increment is zero. Actual finite marginals have full support, by finite-energy conditioning; all finite monomial Gram matrices and the linear principal matrix are nonsingular. In particular the limiting finite-site projections exist without a new scaling-law assumption.

For a deterministic mask, orthogonal projection gives 0≤Δ_B(X)≤V_X. For random independent masks, absence flags carry no spin information. The annealed class allowing arbitrary measurable mask-dependent coefficients is the Hilbert direct sum of these finite-dimensional spaces. Its optimum is therefore the expectation of the maskwise projection energies. This is the complete stated class, not a selected finite list of smooth tests or a single scalar cubic trial. The projected random variable has joint L² norm at most √V_X, independently of how large its individual coefficients are.

## RFC3. Signed regression envelope and the sharper good-mask estimate

Fix B with nonnegative off-diagonal covariance matrix C_B=G_B−I and row sums at most q<1. Since it is symmetric, its operator norm is at most q, though it is not assumed PSD. Its resolvent R_B=(I−C_B)⁻¹ is entrywise nonnegative. For b=G_B⁻¹F_B the identity b=F_B−C_Bb gives |b|≤F_B+C_B|b|. Iteration, with the remainder tending to zero by q<1, yields |b|≤R_BF_B. This uses F_B≥0 and does not assert that b is nonnegative.

The positive source envelope X⁺=X+Σ|b_i|σ_i has covariance vector
\[
F^+=F_B+G_B|b|\le F_B+(I+C_B)R_BF_B=2R_BF_B.
\]
It controls the absolute coefficients of the signed residual Y=X−Σb_iσ_i even when original target sites coincide with observed sites. Four-cumulant multilinearity and the fixed sign of each labelled defect therefore imply
\(|\kappa_4(Y,S)|\le-\kappa_4(X^+,S)\).

For any positive source Z, the labelled four-point bound gives
\[
|\kappa_4(Z,i,j,k)|\le2\min\{F_i^ZG_{jk},F_j^ZG_{ik},F_k^ZG_{ij}\}.
\]
Squaring by multiplying its first two channels and summing over ordered distinct labels gives a coefficient 4/6=2/3 for unordered triples. Only after this valid inequality may repeated indices be added to the upper sum. Thus
\[
\sum_{|S|=3}|\kappa_4(Z,S)|^2
\le\frac23\sum_{i,j,k\ {\rm distinct}}F_i^ZF_j^ZC_{ik}C_{jk}
\le\frac23\|C_BF^Z\|^2.
\]
All terms in the enlarged sum are nonnegative. The actual feature labels remain distinct; their probabilities have not been altered.

The residual Y is orthogonal to every observed spin, so its raw cubic correlation equals its normal-ordered correlation and its fourth cumulant. Combining the positive envelope with the preceding inequality gives
\[
\sum_Sr_S^2\le\frac83\|C_BR_BF_B\|^2
\le\frac8{3(1-q)^2}\|C_BF_B\|^2.
\]
For the last step C_B commutes with its own resolvent, and \(\|R_B\|\le(1-q)^{-1}\). This is a valid signed-vector operator bound. The retained \(\|C_BF_B\|\), rather than the coarser q||F_B||, is decisive for the later averaging.

Raw and normal-ordered cubic vectors differ only by linear terms; both have the same Schur complement S_B and the same residual response r after all linear variables are removed. Consequently
\[
\Delta_B=r^{\mathsf T}S_B^{-1}r
\le\frac8{3c_3(1-q)^2}\|C_BF_B\|^2.
\]
This proves FC6–FC12 for every good deterministic mask and every positive target in the same spin law. The proof does not use a target-dependent favorable event or a sign assumption on inverse covariance entries.

## RFC4. Exact independent-mask average and its diagonal correction

For a finite observation universe I, let K=Π^(1/2)G_IΠ^(1/2), κ=||K||, C=G_I−I, and v=Π^(1/2)F. The joint covariance of (X,σ_I) is PSD, so FFᵀ≤V_XG_I. Multiplying by Π^(1/2) on both sides gives vvᵀ≤V_XK. Comparing operator norms, rather than traces of the full covariance, gives
\[
S_F=\|v\|^2\le\kappa V_X.
\]
If V_X=0, every relevant projection is zero and the conclusion is trivial; no division by V_X is needed. The symmetric weighted C matrix is entrywise nonnegative and bounded by K. For every real u,
\(|u^{\mathsf T}\Pi^{1/2}C\Pi^{1/2}u|\le|u|^{\mathsf T}K|u|\le\kappa\|u\|^2\),
which proves its norm bound. Entrywise comparison was not mistaken for Loewner order.

The row indexed k has squared contribution
\(\xi_k(\sum_i\xi_iC_{ki}F_i)^2\).
Since C_kk=0, ξ_k is independent of the inner sum. Its exact second moment is
\[
E\|C_BF_B\|^2
=\sum_k\pi_k\Big(\sum_i\pi_iC_{ki}F_i\Big)^2
+\sum_{k,i}\pi_k\pi_i(1-\pi_i)C_{ki}^2F_i^2.
\]
The first sum is at most κ²S_F. Writing
\(\beta_{\rm row}=\sup_i\sum_{k\ne i}\pi_kG_{ki}^2\), the second sum is at most β_row S_F. Hence
\[
E\|C_BF_B\|^2\le(\kappa^2+\beta_{\rm row})S_F
\le(\kappa^3+\beta_{\rm row}\kappa)V_X.
\]
The coefficient π_i(1−π_i) is the genuine Bernoulli repeated-index variance. Its occurrence is consistent with all cubic feature labels being distinct: the repetition arose only in the enlarged norm upper bound. Omitting this term would falsely yield an all-strength conclusion.

On the good event use the preceding Schur bound and then drop its indicator in this nonnegative squared norm; on its complement use Δ_B≤V_X. This proves FC15 with no loss of independence and no comparison between retained and original polynomial spaces.

## RFC5. Bulk geometry, no-forcing probability, and the strength interval

All mask parameters are fixed from the original infinite critical state:
\[
\pi_x=\frac{\alpha w_x/\lambda_N}{1+\alpha w_x/\lambda_N},
\quad w_x=e^{-|x|^2/(2N^2)},
\quad\lambda_N=(G*w)(0).
\]
The actual estimates W≈N³, cN^(4/3)≤λ_N≤CN², (G*w)(z)≤λ_N and sup_zΣ_xw_xG(z−x)²≤CN were independently reconstructed in the preceding BG/CG intake. The first potential bound uses positive definiteness and the lattice Gaussian Fourier transform; the weighted bubble uses the infrared square inside radius N and its uniform CN⁻² bound outside. These are unconditional actual-model estimates and do not use (P), a Riesz limit, or Binder positivity at scale.

The weighted Schur test with weight √w bounds ||√wG√w|| by λ_N. Together with π≤αw/λ_N, positive domination gives κ≤α, β_row≤CαN/λ_N and m=Σπ≤αW/λ_N. The same domination works in finite free boxes and restricted observation windows, with original λ_N and π unchanged.

For R=ceil(N^(1/12)), a selected root with two other selected neighbors within R is counted by an ordered triple of distinct selected sites. Summing their probabilities gives at most Cm v_R², where v_R≤CαR³/λ_N. There are no forced sites, so **every root retains its factor π_z**. The prefactor is m, not m+3.

For a potential root z the far sum Z_z uses only sites farther than R, so it is independent of ξ_z. Its mean is at most α and its individual jumps at most C/R. At s=R/C₀, sG≤1, hence
\(\log Ee^{sZ_z}\le(e-1)s\alpha\).
Choose a single α₀≤η/[16(e−1)]. Markov's inequality gives P(Z_z>η/4|ξ_z=1)≤e⁻ᶜᴿ, uniformly in the root and in 0<α≤α₀. With at most one near selected neighbor, that neighbor contributes at most 1−η; adding η/4 gives 1−3η/4<q₀=1−η/2. A union bound weighted by π_z yields the exact required form
\[
P(\mathsf G_{q_0}^c)
\le Cm[(\alpha R^3/\lambda_N)^2+e^{-cR}]
\le C\left[\frac{\alpha^3WR^6}{\lambda_N^3}
+\frac{\alpha W}{\lambda_N}e^{-cR}\right].
\]
Countable sums are legitimate since m<∞. The exponential moment for the infinite far sum follows by increasing finite sums; the displayed bounded exponent controls the limit. This proof also works for each observation restriction.

The preceding estimates give all four terms of FC22, for every 0<α≤α₀ on one real-N tail:
\[
E\Delta_B\le CV_X\left[\alpha^3+\alpha^2N/\lambda_N
+\alpha^3WR^6/\lambda_N^3
+\alpha W\lambda_N^{-1}e^{-cR}\right].
\]
In the explicitly stated interval α≥N/λ_N, the second term is at most α³. Also
\[
WR^6/\lambda_N^3\le CN^{-1/2},
\qquad
\frac{W}{\lambda_N\alpha^2}e^{-cR}
\le\frac{W\lambda_N}{N^2}e^{-cR}
\le CN^3e^{-cN^{1/12}}.
\]
The constants and the lower scale threshold are independent of α throughout this interval. Since N/λ_N≤CN⁻¹ᐟ³, the interval is nonempty for all large real N, and α_N=N⁻¹ᐟ⁴ lies in it eventually. Thus FC1 and FC24 hold as stated. The strict susceptibility improvement λ_N/N^(4/3)→∞ is unnecessary here; its weaker uniform lower power suffices. Below N/λ_N the displayed Bernoulli correction genuinely fails the stated α³ absorption, so the author's all-strength caution is essential.

## RFC6. Finite volume, source tail, and annealed optimum

First fix N,α, a finite observation window and a finite target support. Work in genuine free boxes containing both. Define the good rule using **original infinite-state G**, not the changing finite covariance. Since G_H≤G entrywise, that event still gives the requisite row bound for G_H−I. The probability estimate is therefore independent of the outer box; no threshold continuity is invoked. The weighted spectral and bubble upper estimates follow by the same positive domination. TC and the current bound are finite-volume uniform.

For fixed sites, all finite spin moments converge in the prescribed free state. Finite-energy support bounds persist, so each limiting Gram matrix is positive definite and its inverse/projection is continuous. There are finitely many masks at this step. Source variance converges and is bounded by its original value. This proves the fixed-window assertion in the original state.

Next let a positive ℓ¹ target source be approximated by finite-support truncations at fixed N,α. The omitted spin sum is bounded pointwise by its deterministic coefficient tail, and therefore converges in L². For any maskwise projection P,
\[
\big|\|PX_n\|^2-\|PX\|^2\big|
\le\|X_n-X\|\,(\|X_n\|+\|X\|),
\]
uniformly in the mask. This passes both linear and cubic energies and their difference without any optimizer coefficient bounds. The original source variance is retained.

Finally couple increasing observation windows to the full independent mask. Because Σπ<∞, its realized selected set is finite a.s. and eventually equals its restriction. At that stage the full polynomial spaces and original good rule agree exactly. For each mask the energies are bounded by V_X, so dominated convergence passes each energy and the increment. This domination depends on the target norm, not on inverse-matrix coefficient moments. The countably many finite masks form a Hilbert direct sum; each maskwise projection is an admissible finite joint-L² predictor. Thus this limiting construction attains precisely the complete class stated in FC1.

Only after all these fixed-scale steps does N or α vary. The proof requires no uniform outer-volume rate and asserts no simultaneous source/box/scale limit. Positive targets may depend on N, since the constants do not depend on their coefficients and their fixed-scale ℓ¹ tail suffices.

## RFC7. FC25 and the remaining original questions

CG31 already supplies a particular predictor in this same original bulk-mask cubic class with gain comparable to α³B_N², for all sufficiently small positive α and all sufficiently large real N. The later CM26 sharpens its relative coefficient; its complete proof was read, and it retains that same class and baseline. Taking the intersection of their fixed α₀,N₀ thresholds with FC1 therefore proves the entire FC25 chain, with the lower result retaining peer authorship and its Binder-rate input.

The resulting upper bound for the complete class is Cα³, not Cα³B_N². It remains meaningful for arbitrary positive target sources, whereas the lower calibration uses the prescribed normalized Gaussian self-source. Neither side produces a positive limiting B_N. The new full-mask upper uses TC, fourth-response domination, the exact independent-mask row-square identity and the no-forcing good-event bound; it is not a consequence of removing spins and then comparing complete polynomial optima.

No degree higher than three is controlled by FC1. In particular the full posterior's known order-α² upper is not upgraded here, and a small degree-three increment does not establish a polynomial-degree tail or identify a boundary sigma-field with a continuum trace. The original amplitude, full fixed-power law and special conformal covariance questions remain unresolved. Subject to exactly these scope boundaries, the full frozen FC manuscript is approved without revision.
