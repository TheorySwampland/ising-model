# Independent review: all-degree highest-layer Schur coercivity

Publication note: this complete 123-line frozen review is reproduced unchanged below, with this provenance note added. Frozen identity: 12,864 bytes; SHA256 cc7f9c26bd2e4b4e46af460aac48646977b9a52125ade86e84993aad12d54884; Git blob 4c3307dba9167190054e435c05ddcfae5a578347. The adopted [author proof](all-degree-top-schur.md) changes only opening status and final provenance.

2026-10-07. Ising 3.3.3, audit_old_unit. Scratch non-author review. **Verdict: DS1–DS15 pass, with no required mathematical or source correction.** The full frozen 219-line author was read, all calculations and limit statements were reconstructed, and the inherited 371-line TC author was reread in full. No author, unit or index was edited.

Author: audit-native/raw-degree-tail-probe/all-degree-top-schur.md, 11,405 bytes, SHA256 f5398c45eea1f6d8f7669d1740f8c6f1a83ca3ab24c0bfa31d1f484ef87d4b0e, Git blob 7401b9a60b0c5752251e0273a97fe477082bd493. These bytes were independently rehashed.

Mechanism source: audit-mixing/sparse-cubic-probe/top-degree-coercivity.md, 14,703 bytes, 371 lines, SHA256 946460d967d38fef26a5f2d2a1cb8bf0a7c2caf9bc9761a77ec48b1109dddf8e, Git blob 0d4faac4f9abaabb042ddbfd07ad4f5507d2b107. The core dependency is TC5–TC10; the remaining sections confirm its cubic scope, Schur interpretation and explicit denial of full cross-degree raw Gram coercivity. No primary-literature theorem, numerical calibration or review status is needed for the finite DS proof.

## 1. Exact scope and conditional density

The graph is finite, simple, of original degree at most D, with finite pair couplings in [0,J_*] and originally zero field. Arbitrary fixed spins P0 may be pinned with arbitrary signs. The observation set B lies outside P0. Marginalization over unobserved spins need not preserve a sparse pair Hamiltonian on B; the proof never assumes that it does.

For any auxiliary I⊂B, condition on every unpinned spin outside I as well as the original pins. Distinct induced components C_j of I then have independent conditional laws. Hidden vertices have been conditioned, rather than integrated out at this step; a hidden path cannot generate an interaction between these conditional components.

For a component C the nonconstant conditional Hamiltonian contains its internal edges and edges to fixed exterior spins. Their number, with degree counted on C, is at most D|C|. Thus its absolute value is at most DJ_*|C|, uniformly in every external configuration and every pin sign. Normalizing \(e^{H_C}\) against the uniform cube measure gives the pointwise lower density
\[
 r_C\ge e^{-2DJ_*|C|}=:\gamma_C.
 \tag{RDS1}
\]
This is DS4. No GKS statement with mixed external fields is needed. An additional uniformly bounded field h_* would add |C|h_* to the same estimate, as the author notes.

The exponential-in-d constant is consequently
\[
 c=\theta(1-\theta)^D e^{-2DJ_*}\in(0,1),\qquad0<\theta<1.
 \tag{RDS2}
\]
It is independent of |B|, its geometry, the graph volume, all pins, coefficient sizes and the chosen degree. This does not mean c^d is bounded below independently of d.

## 2. DS5–DS8: the complete conditional allocation argument

Full support identifies the ordinary function spaces spanned by raw monomials with the usual cube spaces. For each block degree r≥1, project the degree-r monomials onto \(V_{C,r}\ominus V_{C,r-1}\). For a whole coefficient vector t, the squared projected norm equals the distance of Σ t_Aσ_A to *all* lower-degree polynomials.

The pointwise density comparison RDS1 may be placed inside that infimum. Under the uniform law, different raw monomials are orthonormal and all lower-degree terms are orthogonal to the degree-r combination. This proves the matrix lower bound γ_C I, not just a bound for each individual monomial. The constant layer r=0 has exactly norm one and incurs no γ_C factor.

After exterior conditioning, every original monomial with at least one variable outside I has inside degree below d. Every original lower-degree term does also. Such terms project to zero in a conditional tensor allocation with total degree d, even though their coefficients may now depend on the conditioned exterior.

For a surviving S⊂I, |S|=d, let s_j=|S∩C_j|. The projection onto allocation r vanishes if any r_j>s_j. Since both total degrees are d, nonvanishing is possible only when r=s componentwise. Its coefficient remains precisely b_S. Different allocations are orthogonal. Within one allocation, the quotient Gram is the tensor product of the occupied block Grams, so its lower bound is
\[
 \prod_{j:r_j>0}\gamma_{C_j}
 =\exp[-2DJ_*\sum_{j:r_j>0}|C_j|].
 \tag{RDS3}
\]
This bound acts on all b_S with that allocation simultaneously. Therefore summing allocations is a valid positive quadratic-form estimate, and DS8 correctly retains the actual total occupied-block size for each S. No cross term has been discarded by a coefficient sign argument.

If I is empty, or has fewer than d sites, the relevant sum is empty and the estimate is trivial. The same calculation covers disconnected S, adjacent S and mixed allocations.

## 3. DS9–DS12: isolation has cost linear in d

Select A⊂B by independent θ-Bernoulli variables, independent of all spins, and retain in I the selected components of size at most d. The selected components refer to original graph edges induced on A. Removing the larger components cannot create interactions between the retained ones after all exterior spins are given.

For any fixed |S|=d, the event
\[
 E_S=\{S\subset A,\quad A\cap(N_B(S)\setminus S)=\varnothing\}
 \tag{RDS4}
\]
has exact probability \(\theta^d(1-\theta)^{|N_B(S)\setminus S|}\), at least \(\theta^d(1-\theta)^{Dd}\). The sets selected and excluded in this formula are disjoint. Original neighbors outside B were never eligible for selection; they carry no additional Bernoulli cost.

On E_S, an A-path cannot leave S at its first step. Every selected component meeting S is consequently contained in S, is of size at most d, and is retained in I. Every vertex of S was selected. Hence the union of all these occupied components is exactly S, and their total size is d. This verifies the equality in DS10, which is stronger than merely counting the number of components.

Integrating DS8 over exterior spins and then averaging A leaves EμF² unchanged on the left. The finite right-hand sum is nonnegative. For each S retain only its own E_S contribution, where its weight equals e^{-2DJ_*d}. Thus
\[
 E_\mu F^2\ge
 e^{-2DJ_*d}\theta^d(1-\theta)^{Dd}\sum_{|S|=d}b_S^2
 =c^d\sum_{|S|=d}b_S^2.
 \tag{RDS5}
\]
The E_S events need not be disjoint, independent, or simultaneous. Linearity of expectation of the already-summed nonnegative terms is sufficient. This is the exact point at which retaining the block-size weights avoids the older worst-case d² loss.

## 4. Independent dual-block verification

The reviewer also reconstructed the result by a separate finite Bessel calculation. It agrees with DS3 and provides a check on the allocation bookkeeping; it is not an additional prerequisite.

For each conditional component C put \(\psi_C=\sigma_C/r_C\), where r_C is its density relative to uniform. Then
\[
 E_{\mu_C}\psi_C=0,\qquad
 \|\psi_C\|_{\mu_C}^2=E_{u_C}(1/r_C)\le e^{2DJ_*|C|}.
 \tag{RDS6}
\]
Moreover \(\psi_C\) is orthogonal to every monomial omitting any vertex of C, because its inner product becomes the uniform average of that monomial times σ_C.

At fixed auxiliary A and exterior, consider only sets S of size d satisfying E_S. Each is a union of entire retained components. The products \(\psi_S=\prod_{C\subset S}\psi_C\) are pairwise orthogonal for distinct S: some whole component occurs in exactly one product and has zero mean. Their squared norms are at most e^{2DJ_*d}. A degree≤d polynomial can have nonzero inner product with ψ_S only from a term containing every vertex of S; that term is necessarily exactly b_Sσ_S. Therefore \(\langle F,\psi_S\rangle=b_S\).

Bessel's inequality gives \(E[F^2\mid\mathrm{outside}]\ge e^{-2DJ_*d}\sum_{S:E_S}b_S^2\). Auxiliary averaging yields RDS5. This independently verifies the same constant without treating different b_S as orthogonal raw monomials under the dependent law.

## 5. DS13–DS14: all lower degrees and the exact response vector

On fixed finite B, distinct raw monomials are linearly independent as functions and μ_B has full support. The full Gram and its lower-degree principal block are therefore positive definite, including the constant feature even after nonsymmetric pins.

Let H_d denote the top feature Gram and K its cross block with every degree<d monomial. Completing the square over all lower coefficients gives
\[
 \inf_a E(a^\mathsf TL_B+b^\mathsf TT_B)^2
 =b^\mathsf T(H_d-K^\mathsf TG_{<d}^{-1}K)b.
 \tag{RDS7}
\]
RDS5 is exactly the stated Schur bound \(\mathsf S_d\succeq c^dI\). No uniform norm bound on \(G_{<d}^{-1}\) is assumed, and the proof does not replace full elimination by a few pair-contraction subtractions.

For arbitrary X∈L²(μ), residualize first against the complete lower-degree space. The response to the top features is then
\(r_S=E[(X-\Pi_{<d}X)\sigma_S]\).
Residualized top features have Gram \(\mathsf S_d\), so the exact increase in projection energy is \(r^\mathsf T\mathsf S_d^{-1}r\). Its upper bound \(c^{-d}\sum_S|r_S|^2\) is DS14. X need not have zero mean because constants were included in the eliminated space.

This is a bound for a *single layer's gain*. It provides no estimate on the response norm as d increases and no summation of the gains over higher layers. The ordinary spin-feature Schur matrix here must not be confused with the Schur complement of the heat-bath Dirichlet form discussed in the separate RJ investigation.

## 6. Constants, pins and exhaustion

With D=6, θ=1/2 and J_*=β_c, RDS2 becomes \(c=2^{-7}e^{-12\beta_c}\), hence the degree-three coefficient is \(2^{-21}e^{-36\beta_c}\). The original TC choice was \(2^{-21}e^{-108\beta_c}\). The stronger bound results from the improved bookkeeping just checked; it does not invalidate any earlier use of the weaker TC bound.

At d=1, eliminating constants gives the ordinary covariance matrix. The older nearest-neighbor finite-energy bound \(\eta=\tfrac12\operatorname{sech}^2(6\beta_c)\) is indeed at least \(\tfrac12e^{-12\beta_c}\), and hence exceeds c. DS therefore neither conflicts with nor improves that stronger linear constant.

For each fixed finite B, d, coefficient family and fixed finite pin pattern, free-box exhaustion passes only finitely many spin moments. A fixed finite pin event has a positive lower bound from finite energy, uniform in containing volumes; its limiting probability is positive. Conditional moments therefore pass as well. Alternatively the limiting conditional law on B retains complete support from the same finite-energy argument. DS3 passes coefficientwise, which is enough to obtain its full finite-dimensional Schur statement in the limit. One need not assume uniform integrability of an optimizer or exchange infinitely many minimizing coefficients.

The direct DLR version is also valid: condition on the complement of the finite auxiliary I in an infinite bounded-degree, bounded-coupling Gibbs state. Its finite conditional components factor exactly and obey RDS1. Arbitrary fixed finite pins merely enter the exterior data. This extension does not need critical uniqueness.

If B is an independent geometric mask, condition on that complete mask before applying the estimate. Coefficients may depend on the mask, including a retained-mask rule based on deterministic covariance rows; they may not depend on the spins whose polynomial is being evaluated. Auxiliary A remains separately independent. This covers CR's retained construction without asserting that the retained indicators are mutually independent.

A later d=d_N is permitted only with the displayed c^{d_N} cost retained. Infinite observed sets or infinite coefficient series require additional L² closure hypotheses; the candidate correctly does not assert them for free. Its fixed finite B exhaustions do not require a volume rate uniform in a growing degree or scale.

## 7. Attribution and remaining gap

The conditional-block, quotient-Gram and Bernoulli cover mechanism belongs to the earlier TC proof and is explicitly credited. DS adds arbitrary d, arbitrary original pins and the improved exponential-in-d budget obtained by keeping actual occupied sizes until the isolation event. The bounded degree used is the *original graph degree*, not the generally dense observed marginal's dependency degree.

The new finite theorem supplies all-degree highest-layer invertibility, with a concrete coefficient cost. It is not a full cross-degree Gram lower bound; TC's path example still rules out the latter. It is not a Jackson inequality, a bound on the posterior's complete degree tail, or the finite-noisy-test sufficiency condition CP17. None of the original positive fourth amplitude, fixed-power full scaling or special conformal goals is claimed closed.

No mandatory repair was found. The frozen author and all source files remain byte-for-byte unchanged.
