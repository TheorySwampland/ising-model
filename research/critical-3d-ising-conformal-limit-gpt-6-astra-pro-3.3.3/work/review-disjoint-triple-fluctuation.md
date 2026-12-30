# Independent review: Bernoulli triple fluctuations and lattice sixth-kernel means

2026-10-07. Reviewer: root investigator, Ising 3.3.3. Author: current-mixing investigator. This is a complete non-author review of the frozen BF manuscript. The finite sparse-cubic research direction was discussed within the team; this is not a blind review. Discussion did not replace the complete reading and reconstruction recorded here.

## 1. Frozen object, reading and verdict

| Item | Identity |
| --- | --- |
| Author manuscript | audit-mixing/sparse-cubic-probe/disjoint-triple-fluctuation.md |
| Bytes / lines | 13,936 / 356 |
| SHA256 | 768d94b5c2ebd0f3d1cabb51e2f2d708cfc30cbdd37dfe3bd56826972a28ec36 |
| Git blob | 3aa7e880c9148fdfe112f9d7b8dc88e742b7a7e8 |
| Direct reading | All six sections, BF1–BF24, every source and limitation paragraph |

**Accepted within the stated finite, fixed-strength and conditional-power scope. No mathematical repair is required.** All mathematical expressions and proof steps can remain unchanged.

The conclusion is an actual masked matrix-action estimate against a deterministic lattice-kernel mean. It neither postulates nor identifies a continuum sixth cumulant. The coefficients in the variance theorem are deterministic; the more permissive mask-dependent coefficient premise in CO does not transfer to BF3.

## 2. Directly checked dependencies

The root read all the following mathematical inputs, rather than using their review status as proof.

| Source | Fixed identity | Actual use and scope |
| --- | --- | --- |
| NK author manuscript | 21,197 bytes / 524 lines; SHA256 772ae11f613ce91a855d49d1270bfa41aed8278474df0a5c53b322752753aa51; blob 93dc5cace74b63ef73d407937f148d9cff052f6f | Entire author manuscript and complete 405-line independent review read. The finite six-cycle bound and all-real-mesh L²/small-diagonal statements NK12–22 are the inputs used here. |
| Adopted NK | Commit c64b99d9bf778c90171b1febc2ddc0c763fab6b7; work/normal-ordered-kernel-notes.md; blob e4a9eca0aedf192fd9c89cd0ad86eaf42a26c2dd | Mathematical statements unchanged from the frozen author; status and source-location changes recorded by its review. Its p<3/2 sparse inverse theorem is not needed by BF. |
| CO author manuscript | 19,413 bytes / 421 lines; SHA256 0233f3b2eb44f0760610ebca2b9d39232266be4a75285d3c09654d1800b93736; blob 16dc631134eac31cc13eee0718def10d004d6ba5 | Entire text and complete 296-line non-author review read. Root independently checked labelled cumulant multiplicities, the positive common-point majorant, all 5/4/3-site powers and the mean-square estimate CO8. |
| SR author manuscript | 7,422 bytes / 201 lines; SHA256 9d0953e2f6fe03123191a96d50dba31d52eaf14329c60e244cd9ebae3237df67; blob 62edd493f4c00dc80d825b5365f7bf39086c29e1 | Entire author manuscript and 234-line non-author review read. The exact row tail and moment/bad-event deductions justify CO's use of random operator norms. |
| SL normalization | work/sparse-plane-linear-observation.md at 4ed9ab75e9af1c18a3b1684746be01d52e81bcf6; blob 7fc53abfeee95250f5fd8c4670724ccffe7121cc; SHA256 5c0eccff5905fd707015010bde3cd6d4954a27d657caabc9f58e1d3a51138c19 | Previously complete author and review reading; the exact fixed-strength probabilities are also displayed and independently checked in BF14. No limiting record theorem is used by BF. |

The NK source is available at this [fixed publication](https://github.com/TheorySwampland/ising-model/blob/c64b99d9bf778c90171b1febc2ddc0c763fab6b7/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/normal-ordered-kernel-notes.md). CO and SR are same-session frozen sources pending their own adoption. Their statements, not a future publication status, supply the displayed finite estimates.

## 3. The exact Bernoulli covariance and finite constant

For subsets T,T' of distinct sites,

\[
E[\xi_T\xi_{T'}]=\pi_{T\cup T'},\qquad
\pi_T\pi_{T'}=\pi_{T\cup T'}\pi_{T\cap T'}.
\]

Consequently

\[
\operatorname{Cov}(\xi_T,\xi_{T'})
=\pi_{T\cup T'}(1-\pi_{T\cap T'})\ge0.
\tag{RBF1}
\]

This identity does not divide by a probability and remains valid at probabilities zero or one. For disjoint T,T' it is zero. If the observed row S is disjoint from both input triples, ξ_S is independent of all variables in the centered row sum, so its expectation is exactly π_S times the ordinary covariance expansion. The proof does not condition on a null row event.

The two-index covariance weight is symmetric and nonnegative. Taking absolute values of the bounded deterministic trials and using 2|xy|≤|x|²+|y|² reduces the row variance to a single squared-kernel sum times the row sum of RBF1. For a fixed T and |T∩T'|=r, there are binomial(3,r) choices of the shared sites. The remaining unordered 3−r sites have elementary-symmetric probability sum bounded by λ^(3−r)/(3−r)!. Since

\[
\operatorname{Cov}(\xi_T,\xi_{T'})
\le\pi_T\pi_{T'\setminus T},
\]

their three contributions are respectively 3λ²/2, 3λ and 1. For r=3, T'=T is counted exactly once. Thus

\[
E\sum_S\xi_S|R_S|^2
\le L^2(1+3\lambda+3\lambda^2/2)
\sum_{S\cap T=\varnothing}\pi_S\pi_T|K_{S,T}|^2.
\tag{RBF2}
\]

This verifies BF3, including its stated constant and unordered convention. Neither symmetry nor positivity of K is needed. Determinism of the trial coefficients is needed when expanding the covariance; their mere uniform bound would not suffice for that expansion if they depended on the mask.

## 4. Actual sixth-cumulant action and the exponent range

On a fixed planar window, the number of possible sites is O(a⁻²), π_z≤Ca^(2−p), and therefore λ_a≤Ca⁻p. For d_T=b_a³h(aT), b_a=a^(p/2)/c and fixed bounded h, L²≤Ca^(3p). The prefactor in RBF2 is at most Ca^p.

For the actual six-point array, S∩T=∅ means six distinct sites. The mask weight is exactly π_Sπ_T. NK's six-variable volume estimate gives

\[
Q_{a,N}\le Ca^{12-6p}\sum U_{6,N}^2\le C
\qquad (p<5/3).
\tag{RBF3}
\]

Enlarging the unordered sum to all formal tuples is an upper bound and introduces no wrong probability factor. In particular, it does not identify this Q with the full overlapping matrix's Hilbert–Schmidt norm.

The disjoint action differs from its deterministic conditional mean q_{a,N}(S) in annealed squared norm by at most Ca^p. CO8 gives the same bound for the complete overlap action on this particular trial. Its assumptions require 1<p<2 and the uniform pointwise coefficient budget already satisfied here. Intersecting the two ranges gives 1<p<5/3. The inequality ||x+y||²≤2||x||²+2||y||² proves BF13, with harmless constants.

No bound on the optimizer is used. The fact that CO permits mask-dependent bounded trials does not weaken BF's deterministic-trial condition. Likewise, the stricter p<3/2 needed for NK's full inverse result is not needed for this isolated sixth-cumulant action.

## 5. Exact input and output factors

Set δ_a=αc²a^(2−p) and ρ_a=π_z/δ_a on each plane cell. For an unordered input triple,

\[
\pi_TU_{6,N}(S,T)
=\alpha^3a^6\prod_{j\in T}\rho_a(aj)\,
u_{6,a,N}(aS,aT).
\tag{RBF4}
\]

Indeed π_T contributes α³c⁶a^(6−3p), while U₆ contributes c⁻⁶a^(3p)u₆. Both the c powers and the extra p powers cancel. Six ordered input cells represent one unordered T, so q(S)/b_a³ equals precisely the BF17 integral with factor α³/6 and the six-cell-distinct indicator. Repeated output labels do not correspond to an observed feature.

For the output norm one instead uses

\[
\pi_Sb_a^6=\alpha^3a^6\prod_{i\in S}\rho_a(ai).
\tag{RBF5}
\]

Again the ordered output integral counts each row six times. These two separate identities verify both appearances of 1/6 in BF18 and BF23; they are not interchangeable guesses based on continuum notation.

The profile is smooth and compactly supported with a fixed margin inside the rectangular observation region. At all sufficiently small real meshes the union of cells covers the needed supports within a fixed bounded set. The vanishing profile outside this margin makes extension by zero harmless. All identities are finite sums of actual same-box moments.

## 6. Cell collisions, profile errors and the deterministic mean

The six-variable cell exclusion is supported where some continuous pair is at distance O(a). NK's common squared envelope therefore gives, uniformly in the outer box,

\[
\|u_{6,a,N}\|_2^2\le C,\qquad
\|\mathbf1_{E_a^c}u_{6,a,N}\|_2^2\le Ca^\eta,
\quad 0<\eta<2-6p/5.
\tag{RBF6}
\]

This is the appropriate use of a volume estimate: it compares two deterministic integrals after the actual overlapping mask terms have already been treated by CO. It never assigns six probability factors to an actual five-site mask configuration.

The exponential remainder satisfies

\[
0\le r-\frac{1-e^{-\delta_a r}}{\delta_a}
\le\frac{\delta_a r^2}{2}\qquad(r\ge0).
\]

Together with smooth cell sampling this proves ||ρ_a−ρ||∞≤C(a+a^(2−p))≤Ca^(2−p). The product of three bounded profiles and a fixed smooth h obeys the same L² error on the bounded input region.

Apply Cauchy–Schwarz in the input variables and then integrate in the output variables. The collision error has squared norm O(a^η), and the input/profile replacement has squared norm O(a^(4−2p)). In the required range,

\[
0<\eta<2-6p/5<4-2p,\qquad \eta<p.
\tag{RBF7}
\]

This gives BF22, and RBF5 converts it to BF23 without a loss of a mesh power. Combining it with BF13 proves the complete BF24 estimate.

The right side of BF24 uses the original deterministic lattice kernel u_{6,a,N}. Its being constant on an output cell makes evaluation at aS well defined. No representative of an abstract L² class is evaluated on lattice points.

## 7. Limit order and remaining obligations

At fixed a there are finitely many potential sites and masks. Each cumulant and deterministic integral is a finite combination of spin moments with fixed coefficients. Free-box exhaustion therefore passes the estimates to the prescribed infinite free state at that mesh. The constants are uniform in the finite outer box, and all cell counts and estimates apply to all real meshes in the stated range. No interchange of an infinite-dimensional inverse and a limit occurs.

Using BF24 in a continuum normal equation still requires the intended same-law strong action limit of u_{6,a}; that result is outside BF. A separately established local uniform off-diagonal kernel theorem plus NK's integrable squared envelope would be sufficient. Mere weak convergence of moments would not be sufficient. Other Gram blocks, trial-score integrability on exceptional masks, and approximation of the complete finite optimizer also remain separate proof steps.

The complete BF1–BF24 chain is accepted. The root has not interpreted it as a proof of the full cubic prediction limit, nonlinear boundary sufficiency, a nonzero fourth cumulant, or the original non-Gaussian conformal scaling limit.


## 8. Adoption record

The root read back the complete review and adopted [BF](disjoint-triple-fluctuation.md) with BF1–BF24 and all mathematical text unchanged. Only the initial publication status and final source-location note differ from the frozen author. [CO](overlapping-sixth-cumulants.md) and [SR](sparse-row-norm.md), together with their complete independent reviews, are adopted in this same natural batch. The original frozen source identities above remain the exact objects used during this review.
