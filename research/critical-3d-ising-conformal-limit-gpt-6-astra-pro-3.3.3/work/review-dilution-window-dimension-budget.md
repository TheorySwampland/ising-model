# Independent review of the dilution-window dimensional ceiling

Publication note: the complete frozen review below is reproduced with two TeX-format repairs only: CR followed by m in the finite-plane and finite-lattice subscripts is restored to literal backslash-rm. The frozen object has 12,052 bytes / 111 lines, SHA-256 `b33e9bed3d9ced10cd7650e92df1727b62d2698d9fc0d815d3cfd0f7762a84fa`, Git blob `f8458b3fec7c0a487ada54c8e65a99bfd6522498`. Its mathematical content and concurrent-source audit are unchanged. The adopted [DC proof](dilution-window-dimension-budget.md) corrects the source label and credit, and explicitly records the CA1 consequence already checked in RDC6.

2026-10-07, Ising 3.3.3. Non-author, scratch-only review by `audit_old_unit`. The full author file `audit-mixing/entropy-probe/dilution-window-dimension-budget.md` was read and DC1–DC11 independently recomputed. Its frozen identity is **7,809 bytes / 181 lines**, SHA-256 **`6ec9fd45cd03b6e87bef454473b37db58216ee40ccac7ee3ecc355cfb44fc4eb`**, Git blob **`fddddca3f76900fb29d9112141b864e085db56f7`**. The author file is unchanged.

**Mathematical verdict: approved within the stated two-point upper premise and variance condition, with no mandatory mathematical repair.** The bound concerns the optimized finite dilution certificate, not the actual fourth cumulant. Its uniformity over every finite plane window is valid and important. The source-label correction inherited from WD must still be made at adoption: `smooth-bulk-response.md` belongs to the separate defect unit, not the directory for Ising 3.3.4. A newly checked antecedent also contains the nonuniform dilution entry inequality; its exact attribution is recorded in RDC6 without changing either frozen manuscript.

## RDC1. Definitions, source hypotheses and optimized witness

The actual spin state is the prescribed infinite critical free nearest-neighbor model on Z³. The additional hypothesis is an upper bound
\[
G(x,y)\le C_P(1+|x-y|_\infty)^{-p},\qquad 1<p<2.
\]
It is a premise, not an unconditional exponent theorem. Fix four bounded compactly supported nonnegative profiles with pairwise disjoint supports and the prescribed normalization b_a=c a^(3−p/2). The profiles remain fixed as the real mesh a tends to zero; constants may depend on them, p, c and C_P.

The coefficients a_e,b_ef,r_e and Ψ are exactly the finite WD coefficients in this same original law. Their finite inequality and thermodynamic passage were independently reviewed completely in `review-weighted-dilution-local-budget.md`, bound to author SHA `506c7f46099cc6b20e0426a1472b385dc735b7638ffd875cc845601425675f88`. That proof was rechecked directly against the defect source and primary LPS pointwise formulas; its acceptance is not inferred from a status label.

For every finite window E, the objective 2a·q−2qᵀbq is continuous on [0,1]^E, so the maximum W_a(E) exists. The value at q=0 is zero. The deterministic local choices from WD satisfy objective≥ΣΨ(a_e,r_e)=L_a(E), so
\[
0\le L_a(E)\le W_a(E)\le D_a.
\]
The same notation p for the two-point exponent and q_e for the reviewer’s dilution probabilities separates the two roles; no relation between them is required. Nonnegativity of b_ef yields the elementary upper bound
\[
W_a(E)\le2\sum_{e\in E}a_e.
\]
Thus a more precise quadratic optimization cannot exceed the linear-response budget. This is not an upper bound on D_a, which lies on the opposite side of W_a.

## RDC2. Full-space covariance profile, including the diagonal

Choose L≥1 with every profile support inside [−L,L]³. For |az|∞≤2L+2, all source lattice sites lie in a ball of radius C/a about z. Three-dimensional shell counting gives
\[
\sum_{|x-z|_\infty\le C/a}(1+|x-z|_\infty)^{-p}
\le C\sum_{j\le C/a}(1+j)^{2-p}
\le Ca^{p-3}.
\]
The j=0 shell is included, so no singular continuum estimate is used at x=z. Multiplication by b_a gives Ca^(p/2). On this bounded macroscopic region the proposed additional factor (1+|az|∞)⁻ᵖ is bounded below by a fixed positive constant, which can be absorbed into C.

For |az|∞>2L+2, any source point satisfies |x−z|∞≥|z|∞/2. There are at most Ca⁻³ source sites. Hence
\[
F_{a,i}(z)
\le Ca^{3-p/2}a^{-3}|z|_\infty^{-p}
=Ca^{p/2}|az|_\infty^{-p}.
\]
Combining the regions proves exactly DC4, uniformly over all z and all real 0<a≤1:
\[
F_{a,i}(z)\le Ca^{p/2}(1+|az|_\infty)^{-p}.
\]
No Riemann-sum regularity of the bounded profiles, lower two-point bound, or point-kernel limit is needed for this upper estimate. The global tail, rather than only a bound on the fixed source region, is necessary for the subsequent arbitrarily large windows.

## RDC3. Local energy response and the planar/bulk sums

For a nearest-neighbor edge e={u,v}, the labelled four-point/Lebowitz bound gives
\[
0\le\operatorname{Cov}(M_{a,3}M_{a,4},\sigma_u\sigma_v)
\le F_{a,3}(u)F_{a,4}(v)+F_{a,3}(v)F_{a,4}(u).
\]
Repeated endpoint/source coincidences are allowed; positive contraction preserves the inequality. If |u−v|∞=1 and a≤1, then 1+|au|∞ and 1+|av|∞ differ by at most a and have ratios at most two. Substituting the four covariance profiles in the WD leading coefficient therefore yields
\[
0\le a_e\le Ca^{2p}(1+|au|_\infty)^{-4p},
\]
with either endpoint as u. The coupling β_c contributes only a fixed constant. The exponent is 4·(p/2)=2p; the spatial decay has four powers of the covariance profile.

For any finite window, nonnegative costs and Ψ≤2a now give
\[
0\le L_a(E)\le W_a(E)
\le Ca^{2p}\sum_{e\in E}(1+|au_e|_\infty)^{-4p}.
\]
For edges crossing one coordinate plane, discard the normal coordinate in this weight, increasing each summand. The tangential endpoint multiplicity is bounded independently of the offset of that plane. Since 4p>2,
\[
\sum_{z\in\mathbb Z^2}(1+a|z|_\infty)^{-4p}\le Ca^{-2}.
\]
This bound follows by splitting at |z|≈a⁻¹ and summing the two-dimensional tail; it is uniform in every real a≤1. A fixed number of neighboring planes or a fixed lattice-width slab of tangential edges changes only the multiplicity constant. Hence the supremum over all finite windows in that edge family satisfies
\[
\sup_{E\ {\rm finite\ planar}}W_a(E)\le Ca^{2p-2}\longrightarrow0
\quad(p>1).
\]
The plane’s offset may depend on a, and its finite tangential window may grow arbitrarily fast. The full infinite-plane upper sum already includes every such choice. No infinite independent dilution experiment or infinite current construction is being optimized.

For all nearest-neighbor lattice edges, use bounded endpoint multiplicity and 4p>3 to sum over Z³, obtaining
\[
\sup_{E\subset E(\mathbb Z^3),\ E\ {\rm finite}}W_a(E)
\le Ca^{2p-3}.
\]
Thus p>3/2 would force vanishing of this entire bulk certificate; p=3/2 gives only a bounded ceiling, and 1<p<3/2 does not force vanishing. This is a conditional dimensional threshold, not a claim that the actual model admits each of those power-bound premises. The cardinality estimate Ca^(2p)|E| and its stated a⁻ᵈ consequence are also immediate. Source-dependent optimization of deterministic probabilities cannot change these pointwise ceilings.

## RDC4. Variance normalization and same-sequence restriction

For a fixed nonzero nonnegative dominating profile f≥Σ_i f_i, the inherited fourth-tensor positivity gives the original Binder witnesses 12W_a/V_a² and 12L_a/V_a². DC1 alone does not prove V_a stays away from zero. The additional condition liminf V_a>0 is explicitly necessary for the stated deduction from the unnormalized ceilings.

If a same-sequence nonzero Riesz two-point limit is available with the same b_a, its positive covariance kernel gives a strictly positive limiting variance for this f. The local singularity |x−y|⁻ᵖ is integrable in three dimensions for the stated p<2, and the DC1 upper envelope controls the diagonal in the variance passage. The coefficient c² and the positive Riesz normalization must be retained. If that Riesz limit is known only along a subsequence, the positive variance and normalized conclusion are restricted to the identical subsequence.

Under the explicit positive-variance condition, the planar witnesses vanish for p>1. The full bulk witnesses vanish for p>3/2. These statements neither bound the actual Binder ratio above nor prove Gaussianity. Their meaning is that this particular family of lower witnesses cannot certify a positive limiting amplitude in those regimes.

## RDC5. Free-box passage and supremum order

For each fixed a and finite E, the magnetic sources have finite support. In free boxes containing them and the window, G_H≤G∞ controls all covariance profiles and the same Lebowitz response upper bound. The finite WD certificate passes to the original state first, using convergence of its finite spin moments and continuity of Ψ at zero rows. The supremum in DC9/DC10 is subsequently a deterministic supremum of already valid finite-window bounds. Since each member is dominated by the same entire-plane or entire-lattice positive sum, no scale/outer-volume exchange or infinite susceptibility derivative is required.

No estimate here assumes that L_a(E) is monotone as E grows; its row costs can change. The argument only uses the individual pointwise bound for every finite E. W_a(E) may also be viewed as an optimization over progressively enlarged finite sets, but no such limit identification is needed.

## RDC6. Concurrent antecedent and precise attribution update

During this review root supplied a newer fixed source. I directly fetched `research/critical-3d-ising-conformal-limit-defect/msg/collective-route-audit.md` at **f374f14f1588dfbe447269fb54a6a61a99896505**, and verified blob **`0eb2e1f6bbcadf72f2684dada547b680290fa3f1`**, 15,773 bytes / 273 lines, SHA **`f654d8f6f0665fbda2a71e017433ce2c9eceffff715922f4b37eeb7e446f721d`**. The exact local copy is `collective-route-audit-at-f374.md` in this review directory. The older mixing cache has one additional terminal LF; this is only a local record difference and that cache was not changed.

I read its opening/source record and the complete “Dilution refinement” proof, CA1–CA2 and the following rounding/source-site discussion. The later mixed-component and law-transfer sections are not newly approved by this review. CA1 already proves deterministic nonuniform edge probabilities, independent weakening amplitudes in [0,K_e], and an endpoint maximum in the leading response, with the same ordered pair kernel. Therefore **WD3's nonuniform entry inequality is reuse of this stronger antecedent**, not a new finite current mechanism. WD’s explicit row-Ψ optimization and its native two-sourced-current avoidance interpretation remain separate deductions to be attributed at their actual scope. Neither frozen WD nor the older WD review is altered by this source update; adoption should record it explicitly.

The DC ceiling does not depend on whether the entry inequality was obtained through uniform or nonuniform thinning. It also covers the stronger CA1 optimization up to a fixed factor: its leading coefficient is at most K_e·max{F₁(u)F₂(u),F₁(v)F₂(v)}·R₃₄(e), which is at most **2a_e** in WD notation. Its quadratic cost remains nonnegative, and weakening amplitudes cannot exceed K_e. Thus discarding that cost gives the same planar and bulk exponents, with at most an additional factor two. This last observation is an independently checked interface to the concurrent source, not an amendment of the frozen DC author text.

For scope comparison only, I read the opening/result/method class of the same packet's `work/packet-amplification-budget.md` and its explicit caution at the response-seed comparison. Its blob is `26ec1d30f2ff4909b7597374ba3ad48a12b0ace0`; the full proof is being separately audited by the mixing agent, not adopted here. That stated upper bound concerns positive source-star/hub seeds with conserved source mass, and explicitly does not upper-bound an actual response coefficient A_E obtained from a stronger response estimate. DC instead conditionally bounds the optimized dilution witness using the actual leading coefficients over arbitrary finite plane windows. The two method classes and premises must not be conflated. This bounded comparison supports no repository-wide novelty claim.

**Final verdict:** DC1–DC11 and their scope/limit statements pass. The only required adoption edits are the inherited defect-unit source label and accurate credit for the already published nonuniform dilution entry. The actual fourth amplitude and conformal-limit problem remain open; all author and peer files stayed unchanged.
