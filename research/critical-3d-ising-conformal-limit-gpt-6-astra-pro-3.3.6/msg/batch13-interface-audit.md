# B13 cross-line interface audit

Unit: Ising 3.3.6. Contributor: posterior. Date: 2026-10-09 UTC.

This is a compact statement-and-scope audit for the batch report and next research allocation. It is **not** another complete independent review of any manuscript. The contributor authored PS and supplied the separate complete nonauthor CQ review; those roles are not counted again here. No proof replay, mathematical program, scan or checker was run, and no mathematical manuscript was modified.

## 1. Read and adoption status

The actual CQ and PS freezes were already read completely in their development/review tasks. For this audit, SD, TP and CB were read in full, together with the existing complete SD and TP reviews, to check their stated interfaces. RF1–RF5 and its retained-input scope were also checked for the SD continuation. Underlying primary proofs were not newly re-audited.

| Object | Binding and final review status | Usable statement and restriction |
| --- | --- | --- |
| [CQ](../work/batch13-cycle-positive-charge.md) | Freeze `9687cbca1ecfeb94950f7ca9310142e03aaa285d9a0e4d661144d3a17dd8489e`; [complete review](batch13-cycle-positive-charge-review.md): PASS | CQ3–6, CQ20–25: finite cactus precision and full-source window charge; no unrestricted cactus deficit constant |
| [SD](../work/batch13-spatial-current-domain.md) | Freeze `3aff986c0398e6912a85508c92e3994ed63aee57425d315be9773381a18fa7b1`; [complete review](batch13-spatial-current-domain-review.md): PASS | SD5–10, SD24–30: actual critical reflected-domain retention; SD33–34 remain unproved premises |
| [TP](../work/batch13-two-terminal-source.md) | Freeze `22b5fe857aa35153d000355507bd58bf3945f6fbe0bdbc0f9dc368a71aa7873b`; [complete review](batch13-two-terminal-source-review.md): PASS | TP12–25: exact finite projection plus an energy insertion, unchanged observation operator, character comparison; no general positive-time square comparison |
| [PS](../work/batch13-posterior-marked-source-budget.md) | Current freeze `d2cfd00d715da054ee27cd81f1b1266719998d9f2ebaefac08862844fc450f6e`; [complete root review](batch13-posterior-marked-source-budget-review.md): PASS | PS6, PS21–24: complete actual posterior with the specified spin-kernel costs and time range |
| [CB](../work/batch13-posterior-cost-boundary.md) | Freeze `ce8e783ebd0ba32bf6a71120b262fa3f07ab59c5a8a492702cf6707d3d60db3e`; [complete cycle-contributor review](batch13-posterior-cost-boundary-review.md): PASS | CB3, CB13–16: all-profile cost obstruction and a ceiling on the particular PS24 certificate |

The final status includes the subsequently completed PS and CB reviews, both PASS. Their respective review SHA256 values are `7af89c614fe2caf145ccd93e076f2d50e7e432b4134faa62cac126c243adf7d8` and `7203da47ec480613ab0ab6f9353c1cadc812bcccb8e035ab32c009c907361bf1`. Their opening verdicts and manuscript bindings were checked for this metadata update; no additional full-review reading or vote is claimed. PS's preserved first freeze and formatting-only diff are linked in [its amendment record](batch13-posterior-formatting-amendment.md).

## 2. The quantities that must remain distinct

Fix one actual source and law. Write \(F_i=E(X\sigma_{x_i})\), \(s_i=F_i^2/C\), and \(G_{ij}=E(\sigma_{x_i}\sigma_{x_j})\). Observation copies can repeat a physical site where the theorem permits them.

| Quantity | Exact form | Role |
| --- | --- | --- |
| Original source coefficient | \(A=\sum_i u_i^2s_i^2\) | The coefficient in the GA observation target |
| Overlap covariance and operator | \(c=G^{\circ2}\), \(M=D_ucD_u\) | The ordinary constraint \(M\preceq I\) |
| Overlap trace cost | \(\operatorname{Tr}(M^2)=\sum_{ij}u_i^2u_j^2G_{ij}^4\) | The earlier overlap Hilbert–Schmidt quantity |
| PS spin operator | \(K_0=D_uGD_u\), \(\rho=\|K_0\|\) | Independent operator information in PS23 |
| PS spin trace cost | \(\Xi=\operatorname{Tr}(K_0^2)=\sum_{ij}u_i^2u_j^2G_{ij}^2\) | The determinant cost paid by PS; also \(E(\sum_i u_i^2q_{x_i})^2\) |
| Strong-reference PS quantities | \(K=D_{\sqrt e}GD_{\sqrt e}\), \(J=\operatorname{Tr}(K^2)\), \(A_e=\sum_i e_i s_i^2\) | PS6 uses \(\|K\|<1\) and the explicit J cost |
| Spatial bubble | \(B(r)=\sum_{x\in\Lambda_r}G(0,x)^2\) | Rooted physical mass in SD/RF, without a supplied observation profile |

All traces above mean the trace of the matrix square, not the square of its trace. Since \(0\le G_{ij}\le1\), the overlap trace is at most \(\Xi\); this comparison supplies no upper bound on \(\Xi\) from the overlap trace or operator. A rooted bubble and a weighted double sum are not interchangeable without an actual profile/geometry estimate.

For the direct channel, PS22 gives \(A_e\le36tA\), \(\|K\|\le36t\rho\), and \(J\le(36t)^2\Xi\). Replacing the last \(\Xi\) by \(\operatorname{Tr}(M^2)\) is invalid. For the physical quotient, \(e_i=b(r_i^+)^2\); for the direct channel, \(e_i=b(r_i^+)\). A squared-strength coefficient is not thereby the linear GA A.

CQ's ordinary inverse \(c_I^{-1}\) uses a set of distinct physical observation sites. A covariance indexed by repeated copies can be singular. A copied observation cannot be inserted into CQ's inverse formula without first identifying its distinct physical window and the corresponding linear statistic. PS, TP and CB explicitly keep their allowed copies in their noninverse formulas.

## 3. Law and source compatibility

**CQ:** The original finite graph must be a cactus. Arbitrary cycle lengths, heterogeneous couplings, and full source outside the observer window are allowed. The charge is that of \(p=(Gw)^2\), not that of an arbitrary nonnegative vector. No critical infinite-volume precision sign is supplied.

**TP:** Every removed component must have at most two retained terminals. The resulting retained law is an exact effective pair ferromagnet, with the added pair couplings in TP5; it is not generally the original induced-subgraph law. TP13 preserves the retained G and F, while \(C_*\le C\), \(s=\alpha s_*\), and \(A=\alpha^2A_*\), with \(\alpha=C_*/C\) when \(C_*>0\). TP's direct zero-response convention handles \(C_*=0\) without starred normalization. The full even source also contains \(\mathcal E\). A critical cubic exterior has not been shown to satisfy the terminal hypothesis.

**PS:** The main estimate applies to actual Gaussian allocation or the specified physical quotient, with the complete source and true output denominator. Its critical and countable statements require the fixed-source order and uniform finite-restriction costs in Section 6. Neither arbitrary-time control nor a bound under the overlap constraint alone has been proved.

**SD:** The ambient law is already the prescribed critical law on \(\mathbb Z^3\), but \(K_n\) and \(C_{n,R}\) are ordinary free-spin quantities on a separate random induced graph \(S_n\). SD10 compares \(E C_{n,R}\) with the complete original \(C_R\); it does not identify the restricted spin law, a posterior source, or a conditional full-source moment. The six removals use one current and remain dependent. The internal double currents in SD25 are sampled conditionally on \(S_n\).

**CB:** The source is exactly the original full Gaussian on the critical lattice, and the finite or countable finite-cost profile may be placed anywhere and may repeat sites. Its result uses that original G and \(C_R\). It does not concern a newly normalized source on \(S_n\).

Thus a pathwise application of PS to the finite free graph \(S_n\) describes an auxiliary finite-domain experiment. SD's two-point and variance retention alone does not transfer its complete posterior denominator or all source coefficients to the original critical observation. Likewise, zero current counts on domain-crossing edges do not remove the corresponding original Ising couplings or establish TP's terminal assumption. Additional joint-law/source-response control is required.

## 4. Legitimate compositions and their stopping points

### CQ with TP and with the older unicyclic budget

If a TP reduction is available **and its effective retained graph is separately proved to be a cactus**, CQ applies to its nonnegative effective source. TP13 and TP22 then transfer the window charge by
\(c_I^{-1}s_I=\alpha c_I^{-1}s_{*,I}\ge0\), and transfer the equality of the four window optima with their exact \(\alpha^2\) scaling. This is a statement about the actual original retained observations. It requires no identification of the full even source with \(\alpha(m_*-1)\).

It does not transfer a bound involving the effective \(\delta_*\) to the original \(\delta\): the energy and cross terms in TP23 remain. Separately, for an original graph in the [UC](../work/batch12-linear-unicyclic-budget.md) class, CQ24 validly identifies UC's already bounded obstacle with the signed linear optimum, giving constant 32. Neither step supplies constant 32 on an unrestricted many-cycle cactus.

### TP character comparison with the PS denominator bridge

The safe common object is the nonnegative reference coefficient sum. Under TP24 and a common PS product reference, coefficient orthogonality gives
\(\mathcal S_{\rm orig}\le4\alpha^2\mathcal S_*\), while the base density D and its reference norm \(\mathcal B\) agree. PS10 can then bound the original posterior by \(4\alpha^2\mathcal S_*\mathcal B\), in its specified strong-to-weak regime. Any further PS marked bound uses \(A_{e,\rm orig}=\alpha^2A_{e,*}\) and the unchanged observed G.

This composition does **not** give \(V_{m,\rm orig}\le4\alpha^2V_{m,*}\): PS10 supplies an upper bound on each reciprocal-density functional, not an ordering by the starred actual variance. It also gives no Hessian-square ordering. Since PS already applies directly to the original finite model, this compatibility calculation alone is not a stronger A estimate. The energy insertion remains the potential object for a genuinely sharper transfer.

### SD retention with RF growth

SD24 proves \(E\mathcal B_n\asymp B(n)\) and a high-probability retained bubble. The established comparison is
\(E\Phi_n\le6\beta_c\mathcal F_n\).
To obtain \(\mathcal F_n\gtrsim B(n)\), SD33 would pay the boundary response in mean; alternatively SD34 would pay it on an event of uniformly positive probability. **Neither payment is proved.** If one is established, the exact [RF1–RF5 interface](../work/batch12-spatial-reflected-flux.md) yields uniform relative susceptibility growth with exponent strictly above \(3/2\), for all pairs of real scales.

The sharpness lower bound on \(\Phi_n\) is only of constant order. Multiplying it by a retained bubble is not an allowed inference. Reversing the displayed expected-boundary upper bound is also invalid. SD35 instead characterizes a possible degeneration: small normalized flux would coexist with large retained internal mass and small boundary response per unit mass. SD closes the lost-bubble explanation, not the boundary-payment problem.

### CB with PS: preserve the operator and time information

With its complete independent review now PASS, CB13–14 exclude a positive scale-uniform A together with bounded \(\Xi\) for the original critical Gaussian source. CB16 additionally bounds
\[
\mathcal L_R(u)=\frac{A_R(u)}{40000\sqrt{\Xi_R(u)}}
\le\frac{s_*(R)}{40000}=O(R^{-1}).
\]
This is the PS24 **certificate**, not the actual deficit. It does not imply \(\delta_R\to0\).

PS23 is a fuller statement. Writing \(x=(36t\rho)^2\) and \(y=(36t)^2\Xi\), it retains a factor proportional to
\(t^2A\rho\,e^{y/(1-x)}\) times its explicit rational polynomial, alongside the actual odd lower projection \(tA/(1+t\|M\|)\). CB does not force \(\rho\) to be comparable to \(\sqrt\Xi\), and does not eliminate a different time choice or a regime with small \(\rho/\sqrt\Xi\). Nor does it exclude a replacement of the detached loop cost by a source-sensitive one. A useful improvement from these possibilities remains unproved. The bounded-\(\Xi\) positive-A critical family and optimization of PS24 alone are excluded; the entirety of PS23 is not.

## 5. Next-batch obligations supported by these interfaces

The positive-time line should retain the actual source-marked sum and denominator, then seek either a better source-sensitive loop payment, a proved useful joint regime for \(A,\rho,\Xi,t\), or a quantitative energy-insertion bound after a justified TP reduction. The current evidence does not support substituting the overlap trace for \(\Xi\), paying only \(s_*\sum e_i s_i\), or replaying the already accepted initial M4 comparison.

The spatial line now has a specific retained random domain and source variance. Its next missing observable is boundary response relative to its own retained bubble, as in SD33 or SD34. More bubble-retention checks without new evidence will not pay that missing term.

The cactus line has settled the proposed upward-obstacle escape. Its remaining budget must control the exact nonnegative contrast \(\mathcal D_H(w)\) in CQ6/CQ25, or otherwise compare the resulting optimum with the original fourth deficit. A transfer to cubic blocks would additionally need a genuine extension beyond cactus geometry; ordinary GKS or association does not supply the required inverse sign.

None of these interfaces yields the fixed pure-power normalization, full real-mesh distribution and moment limit, non-Gaussian limit law, full OS package, smooth normalized separated kernels, or admissible Möbius/SCT covariance. The original problem remains the target of the next batch, with the three missing payments above kept distinct.
