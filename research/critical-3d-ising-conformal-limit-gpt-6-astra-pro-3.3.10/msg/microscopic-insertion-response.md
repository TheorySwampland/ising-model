# Microscopic insertion handoff

Unit **Ising 3.3.10**, batch 11, 2026-10-09.  
Author **/root/micro_insertion**.  
Baseline **3f4424e14234e47fa5fc8c49252d5959a7e515cd**.

## Freeze

[Full proof](../work/microscopic-insertion-response.md), MI1--MI37,
initial review freeze Git blob
**8e1a1b3d2e26ff08acb59f3f2774b0b30c66a7f4**,
29,965 bytes, 796 lines. The
[full nonauthor review](../work/microscopic-insertion-response-review.md)
by /root/sct_kernel passed without mathematical revision.
The author read back its complete 321 lines, Git blob
**3e1877f0634c9813115523e762b9c6461e9ddf49**.
The final main manuscript after status/provenance-only changes is
**1048c58f1054d35ca7fa11f53f16f655eb085ba7**,
30,377 bytes, 804 lines.
No navigation, shared rule, other unit, or published commit was changed.

## Result

Keep the original mesh set and M0/WM2 bump premise, the same
\(b_a\ne0\), and the exact downward free state \(0\le K\le\beta_c\)
with finite perturbation at each mesh. Put \(q_a=a^3/|b_a|\).

1. **Conditional entire field.** For any finite set of actual
   spins \(S_a\), any pattern, any nonnegative normalized local
   density, or any hard event on that record, there is a
   whole-field \(W_1(\mathbb H^*)\) comparison to its actual
   unconditioned base state with cost
   \(2|S_a|\mathfrak M\mathcal W(\rho_{\mathbb H})q_a\).
   More precisely MI5 retains the overlap-aware attachment cost.
   The coupling of the record and field to the product of their
   actual marginals leaves the record coordinate identical.

2. **Centered even response.** For any fixed-size spin-even local
   record h and every fixed even n,
   \[
   \operatorname{Cov}_{\mu_K}
       \left(h,\prod_{j=1}^n\Phi_a(f_j)\right)
     =O_{h,n,\mathbf f,\mathfrak M}(q_a^2).
   \]
   Odd n vanish. A general odd record against odd n has O(q_a).
   Constants may be made explicit through its Walsh coefficients.
   Every actual external collision and repeated label is included.

3. **Shear and diagonal companion.** The true CF shear D and
   diagonal \(D_{ij},R_{ij}\) are covered. With
   \(z=t^2\mathfrak M\mathcal W(|f|)^2/2\), their centered
   characteristic insertions obey respectively
   \(8\mathfrak Mq_a^2ze^z\) and
   \(\mathfrak Mq_a^2(32z^2+56z)e^z\).
   R is not replaced by a scalar multiple of D.

4. **Changed law.** MI32 keeps
   \[
   [\mu_Kh-\mu_Lh]\mu_LF
       +\mu_Kh[\mu_KF-\mu_LF]
   \]
   and gives an O(q_a^2) residual. DS can pay the second
   bracket; the first is a real microscopic mean change.
   Centering with each law's own mean gives an O(q_a^2)
   insertion comparison without a dose factor.

5. **Strong finite local reweighting.** For fixed support,
   any spin-even local potential or nonempty even event has
   all fixed mixed moments differing from the base by O(q_a^2),
   uniformly in potential strength. The base is ferromagnetic;
   the new local density need not preserve that property.
   It is treated as its actual finite density, not as a new
   law with assumed correlation domination.

## Proof mechanism

The positive all-plus pinning polynomial and M12 give
\[
m_K^{S,+}(x)\le\sum_{z\in S}G_K(x,z)
\]
with coefficient one. Its sub-denominator is bounded by the
full positive denominator. Finite monotone heat-bath coupling
brackets every pinning pattern between plus and minus, giving
the conditional field cost. No inverse pattern probability
enters that cost.

The second theorem uses the full finite source-allocation
identity, rederived by equal-size fibers of the boundary map on
labeled current copies. Its failure event removes the vacuum
product and forces an A--B connection. Two-source switching
extracts the first attachment; the residual pairing has odd
local and odd external label counts, and so must contain a
second cross pair. M0 then pays those two attachments.
No unproved high-cumulant domination is used.

## Limit

For the target power these rates are O(a^Delta) and
O(a^(2 Delta)), conditional on M0 and the proposed exponent.
A growing record with \(|S_a|a^\Delta\to0\) is covered by the
first theorem; its fixed-polynomial constants are not claimed
uniform in growing Walsh degree.

The raw volume sum only has \(a^{-3}q_a^2=a^{2\Delta-3}\);
the signed angular Ward cancellation and SCT shell are unpaid.
Current-selected conditional laws are not automatically the
local densities required here.

An actual graph witness prevents dropping the mean term:
delete the six NN edges incident to plaquette corner 0.
Then \(\mu_K(\sigma_0\sigma_3)=0\) and
\(\mu_K(\sigma_1\sigma_2)\ge\tanh^2\beta\), while original
reflection symmetry gives \(\mu D=0\).
This is a microscopic-mean statement, not a field-limit
counterexample.

## Provenance

Required AGENTS, owned ENTRY, input/problem and input/README
were read fully; AGENTS2 was not read.
DS, CF and moment-transfer were read fully.
WM Section 1 (WM2--WM8) was read fully.
Metric-field opening, Section 1 through MF5, and Section 6
were read for scope only.
The own-unit filename/text screen of related local/retained
source files is not represented as a full audit.

The primary Aizenman--Duminil-Copin author PDF dated 18 June
2020 was opened directly and its cover and Sections 2.1--2.2
read fully. Only finite switching (2.6) and allocation (2.7)
are used for provenance; no four-dimensional bound or
infinite-volume current-event continuity is imported.
The full proof gives the exact source blob and read-scope table.

Root received progress messages before the draft. The completed
review is therefore nonauthor reconstruction, not described as blind.
No old or new numerical checker was run.
