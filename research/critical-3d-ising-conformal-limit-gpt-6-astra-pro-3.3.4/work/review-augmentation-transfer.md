# Independent review of the vacuum-interaction transfer

Date: 2026-10-07, batch 9. Reviewer: plane_bridge, who did not author the main note. **Verdict: PASS for the finite identities, interaction bounds, finite-energy bridge statement, and their stated conditional critical use.** No uniform macroscopic interaction or bridge probability is established.

## 1. Reviewed snapshot and read boundary

The complete [augmentation-transfer.md](augmentation-transfer.md), including AT1–AT28 and every scope paragraph, was read and reconstructed. The reviewed pre-status-update snapshot has 26,990 bytes, SHA-256 6952c91110aca2ec731e02f480de3f743c574b15ae70864f23d81fdf2eec80ca, and Git blob 341d12597955e797ec69f0aa8796e3f8acba5f38.

The reviewer independently fetched and read the following two peer main texts completely through the GitHub plugin at [52d694c8b02206c991d8d7483f129b8eeddcbb41](https://github.com/TheorySwampland/ising-model/tree/52d694c8b02206c991d8d7483f129b8eeddcbb41):

| Source | Blob | Scope |
| --- | --- | --- |
| [augmented-iic-infinite-overlap.md](https://github.com/TheorySwampland/ising-model/blob/52d694c8b02206c991d8d7483f129b8eeddcbb41/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/augmented-iic-infinite-overlap.md) | 220a6e7cd39fa3f1ea5c415f09727e11613ce8e4 | AO1–AO18 and the fixed-root versus moving-scale and dimension-four qualifications |
| [physical-iic-deficit-interface.md](https://github.com/TheorySwampland/ising-model/blob/52d694c8b02206c991d8d7483f129b8eeddcbb41/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/physical-iic-deficit-interface.md) | 4d2714ab3fabe34025249f972edcc2debc9e6768 | PI1–PI27, with PI12–PI17 separately rederived from complete-component weights |

The author read the companion peer reviews and the primary ADC source. This review did not substitute that author's reading for a new primary-paper audit: its own external reading is the two complete peer main texts just specified. The elementary finite switching identity, GKS and Lebowitz remain credited standard inputs. The new normalization, partition cancellation, bond interpolation and short-bridge calculations are reproduced below.

The entire own [even-port-transfer.md](even-port-transfer.md), including its original weights and localized linear certificate, had been read during the same batch. The review also independently used the intrinsic complete-component activity from the fully read unit-2 annealed-defect-deletion source, blob be85bd3cfddb178eba4159f32a548f4b1445fdb7 at the same fixed commit. This provides a separate check on AT15–AT18; the fact that a parallel plane note uses that accepted exchange is not the proof of the present identities.

## 2. Complete component and squared partition factor

For a root \(x\), partner \(a\), and complete augmented component \(L\), the raw internal source/vacuum activity is independent of the exterior graph. Every edge crossing \(L\) has count zero in both currents. The exterior weight is consequently \(Z_0(H\setminus L)^2\), with no boundary partition left over.

Multiplying the pair-current probability by the original partner weight \(w_aG_H(x,a)/F_x^H\) cancels \(Z_{x\triangle a}(H)\) and leaves \(w_a/(F_x^HZ_0(H)^2)\). Summing the retained partner labels gives AT3. A repeated partner \(a=x\) has empty parity but still requires the marked vertex \(x\) to lie in \(L\); the singleton activity is one. Vanishing endpoint weights are discarded before a normalized source law is used.

For \(D=H\setminus K\) and \(L\subset D\), direct division of these raw formulas gives
\[
 \frac{Q_{w,D}^y(L)}{Q_{w,H}^y(L)}
 =\frac{F_y^H}{F_y^D}
   \left[
    \frac{Z_0(H)Z_0(H\setminus(K\cup L))}
         {Z_0(H\setminus K)Z_0(H\setminus L)}
   \right]^2 .
\]
This proves AT5 on its nonzero channels. The same calculation with \(V_D,V_H\) gives AT6. The expression in brackets has exponent two because the entire exterior contains two currents. A deleted root or extinct source gives zero accepted mass on both sides, rather than an undefined probability times zero. These points are correct in the main note.

The physical nonconnection formula was checked separately. In a two-current configuration with source pairs \(xa\) and \(yb\), nonconnection places \(x,a\) in its first complete component \(K\) and both \(y,b\) outside. The ratio between the sourced exterior and its vacuum exterior is exactly \(G_{H\setminus K}(y,b)/G_H(y,b)\). Averaging with the original \(\pi_H^y(b)\) cancels the denominator and gives \(F_y^{H\setminus K}/F_y^H\). This reproduces PI14 and the displayed identity before AT7, without identifying physical union connection with intersection of the two individual unaugmented components.

Summing AT5 in \(L\) gives AT7. Mixing the two roots with the original \(\nu_H\) cancels \(F_x^HF_y^H\) and gives AT8. The two independent augmented components on the right are a four-current object before reweighting. At \(x=y\) their disjoint event is empty, agreeing with \(R(x,x)=1\). No lost diagonal or root-normalizer term remains.

## 3. Bond interpolation and interaction criterion

The normalization \(Z_0=2^{-|H|}Z_{\rm spin}\) ensures an isolated vertex contributes one. At zero cross couplings the three internal blocks factor exactly, so no hidden factor of two enters the rectangular difference in AT10.

Writing \(U=H\setminus(K\cup L)\), the mixed integral is
\[
 \log\mathcal Z(1,1,0)-\log\mathcal Z(1,0,0)
 -\log\mathcal Z(0,1,0)+\log\mathcal Z(0,0,0).
\]
Adding \(\log\mathcal Z(1,1,1)-\log\mathcal Z(1,1,0)\) cancels the intermediate term and leaves \(\log W_H(K,L)\). Differentiation introduces one factor \(k_e\) per varied coupling and the covariance of the two actual bond spins in the mixed derivative. Thus both integrals and every coefficient in AT10 are correct.

GKS makes each integrand nonnegative in the same finite ferromagnetic interpolated graph. This proves \(W_H\ge1\). There is no assertion of positive association for current supports. The finite Lebowitz bound on bond covariance, followed by ordinary coupling monotonicity for each two-point factor, proves AT12 and AT13. Shared endpoint labels still obey the indexed cumulant formula.

For sets at nearest-neighbor separation at least \(r\ge3\), a \(KU\) edge and an \(LU\) edge give pair distances at least \(r-2\); replacing \((r-2)^{-2}\) by a constant times \((r-1)^{-2}\) is legitimate on this range. Thus AT14 follows under its stated spatial infrared input and retains both boundary-size factors. It neither supplies a uniform random-component bound nor implies that the true interaction attains the bound.

Subtracting the unweighted disjoint probability from AT7 gives the exact correction AT9 on disjoint configurations. AT20 is its positive root average. Substitution of the exponential certificate from AT13 and nonnegativity of physical \(R\) justify the positive part in AT21. The pointwise exponential bound proves AT22. Hölder gives AT23 with exponents \(p\) and \(p/(p-1)\), including the factor \((1-h_\rho)^{1-1/p}\). Knowing only \(E[\mathbf1_{\rm disjoint}W^2]\le1\) does not supply the higher moment, and the main note correctly leaves that gap.

The original localized heat root law AT24 has normalization \(V_Nb_{N,\chi}(t)\), and its partners still use the original \(F\)-weighted probabilities. Multiplying the inherited localized linear estimate by the averaged \(R\) gives AT25 with its stated \(t^{3/2}\) factor. The criterion needs one fixed physical time and a positive bound in the same law. The all-scale and subsequence alternatives are correctly distinguished.

## 4. Actual deletion versus accepted exchange

In AT15 the acceptance factor is \(V_{H\setminus K}/V_H\). The raw accepted mass is
\[
 \frac{c_w(K)c_w(L)Z_0(H\setminus(K\cup L))^2}
      {V_H^2Z_0(H)^2},
\]
which is symmetric. Its total mass \(1-\delta_w\) follows independently from the ordinary one-deletion expected remaining variance, consistently with AT8. The unweighted sequential law has no such symmetry.

For \(m\) surviving nonempty disjoint components, the product of transition denominators is
\(V_H\prod_{j=1}^{m-1}V_{D_j}\). Multiplying by the \(m-1\) displayed factors \(V_{D_j}/V_H\) leaves \(V_H^m\). The exterior partitions telescope to \(Z_0(D_m)^2/Z_0(H)^2\). This is exactly AT18 and proves AT17 after division by \(m\) independent original component masses.

There is no extra terminal factor \(V_{D_m}/V_H\), and none is missing from the stated formula. At \(m=1\) the product is empty and \(W_H^{(1)}=1\), as it should be. At a source extinction requiring another nonempty component, the accepted mass is zero. Formula AT19 follows by telescoping the successive two-set partition ratios with the earlier union as the first set; positivity AT11 applies to that possibly disconnected union as well.

These checks agree with the separately reconstructed intrinsic-activity exchange in [plane-clearing-bridge.md, PB6](plane-clearing-bridge.md). The latter's vacuum-clearing comparison retains a different acceptance step. Neither note identifies the independent double-vacuum clearing law with \(Q_w\).

## 5. Short bridge and conditional independence

For one current with a fixed source boundary, condition on its entire parity vector. That vector already satisfies the source constraint. The remaining multiplicities factor over edges into even- or odd-conditioned Poisson weights; there is no residual vertex constraint on their even increments. Therefore a parity-odd edge is open, and a parity-even edge is open with probability \(1-\operatorname{sech}k_e\), proving AT26.

For the deterministic edge-disjoint family, condition on this parity vector, all of the second current, and the first-current counts outside the **entire** candidate edge set \(S\). The external certification, formed after removing \(S\) from both physical currents, is measurable with respect to that conditioning. It is thus fixed before any of the required first-current multiplicities are resampled.

Filling a certified path joins the two original roots. Its conditional probability is at least \(q_*^L\). The filling events are independent across paths because their edge sets are disjoint, even if their vertices are not. Taking the complement product proves the first AT27 inequality, and the event \(m_{\rm ext}\ge m\) proves the second. A parity-preserving resampling introduces no source mismatch.

An independent vacuum may choose a finite candidate family, provided it remains independent of the physical current samples after conditioning on their deterministic root and partner labels. Conditioning on this choice before the parity argument preserves the proof. A family selected from unrevealed physical counts would require another argument. The statement keeps this restriction explicit.

For AT28, the event that opening every edge of a deterministic \(S_0\) creates a connection is measurable after conditioning on the same outside information. Filling \(S_0\) in the first current has probability at least \(q_*^{|S_0|}\), and proves the inequality. A finite independently chosen list allows the stated union-bound selection cost; it does not authorize a first-success selection using unrevealed counts at zero cost.

The fixed-radius version of AT27 is a cylinder witness only when its candidate and certifying paths lie in that radius. The main note states this restriction. Infinite augmented overlap supplies no present bounded-length externally certified witness. These distinctions make the finite-energy lemma valid while leaving the physical-scale probability input open.

## 6. Source limit and independent finite rerun

The fixed-root augmented theorem in the fully read AO source has probability \(1/2048\), obtained after the observation scale dominates the fixed-shift \(L_h\) cost. Its derivation and scope agree with the orientation in augmentation-transfer §1. The main note does not convert it into a statement at a root separation proportional to \(N\).

The finite partition formulas require complete components with zero crossing counts. Intersecting them with a fixed box would lose this condition. The combined weighted expectations in AT7–AT8 have limits because they equal converging spin quantities, but this does not define an infinite quotient of partition functions or pass an unbounded \(W^2\) through a local current limit. The main note retains all these boundaries, as well as outer-box-before-source-scale order.

The full [exact checker code](../check/augmentation_transfer.py) was read and independently rerun with uv run. It analytically sums the zero, positive-even and odd current edge classes with rational \(e^{k_e}\), and expands the spin fourth moment from the separately accumulated current partitions. The rerun returned PASS for the reported 523 accepted measure identities, 523 partition positivity checks, 219 two-step exchanges, 166 three-step identities and 48 root-pair checks. All three fixtures had a nonzero residual after replacing \(W^2\) by \(W\). The existing result file was not modified.

This finite rerun guards source normalizers, the square and the empty-source conventions. The independent derivations above establish the finite claims. They provide no new macroscopic probability estimate, Gaussian exclusion, power normalization, uniqueness or conformal covariance. With that scope, the complete main note passes review.
