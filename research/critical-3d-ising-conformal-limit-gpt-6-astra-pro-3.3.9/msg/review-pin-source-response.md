# Independent review of the complete-source pin comparison

Unit: **Ising 3.3.9**, batch **11**. Date: **2026-10-09 UTC**. Designated reviewer: **root**. Author of the reviewed manuscript: **multi_terminal**.

## Verdict and exact object

**PASS.** The complete frozen [main manuscript](../work/pin-source-response.md), all PSR1–PSR32 displays and every unnumbered argument, and the complete [author handoff](pin-source-response.md) were read. The proofs were independently reconstructed in the scope described below. No author revision was requested or made for this review.

| Object | Bytes / LF | SHA256 | Git blob |
|---|---:|---|---|
| work/pin-source-response.md | 33,617 / 530 | 3d1d79cb0d4c9da7d38c18252e6c128f73c47dca279b984d5cddf00f9823eaae | 64b0a19ab1fd3c25c80c35b2c14d9157e1c4f56b |
| msg/pin-source-response.md | 12,747 / 234 | a16c1ad5e7a3f8cdb4a27c3867c295b5fb0781f3a39e4548d3ab077b773b735d | 770f9b58ceaac614e82ae2f8b4005185e400c368 |

The exact new result compares a fixed complete nonnegative source in one finite ferromagnetic pair model with its **actual** law under any nonnegative field vector or finite set of simultaneous positive pins. The means, centered cumulants, entire transforms and positive-axis derivatives retain their correct physical laws and normalizers. The original-scale conclusions apply through fixed-source free exhaustion, on all sufficiently large real source scales. They require no one-port allocation or bound on the number of internal cycles.

This is a perturbation theorem controlled by the first-order source response. It does not supply an independent positive lower bound for the original fourth amplitude. The explicit mixture and star example correctly prevent that overextension.

## 1. Actual field and the independent response cost

The field in PSR1 is its coefficient in the Gibbs exponent. The finite conditional law obtained by sending a set of these coefficients to positive infinity is the ordinary positive-pin law. A pinned source term remains a deterministic constant; it is not deleted from the mean of the complete source.

For a nonnegative source, GHS at nonnegative fields gives decreasing centered variance and a nonpositive third cumulant. GKS applied to the raw second moment gives its increase. Thus, with the author's notation,

\[
V-m^2\le v\le V.
\]

The contraction of the GKS covariance between one spin and a two-spin product is

\[
E_hM^3-mE_hM^2\ge0.
\]

Inserting it in the actual third-cumulant formula gives

\[
0\le b=3mE_hM^2-E_hM^3-2m^3\le2mv.
\]

Repeated labels and constant products do not create an exception. These are legitimate finite-field GKS/GHS contractions, not a sign assertion for an arbitrary higher cumulant.

To verify PSR3, root reconstructed the coordinate-by-coordinate field interpolation. Every mixed derivative of the source mean with respect to two nonnegative field coordinates is a contracted GHS third cumulant. Adding the other coordinates can therefore only reduce the increase from a given coordinate. In isolation, spin-flip symmetry makes its density exactly \(1+\tanh(h_i)\sigma_i\), so that increase is \(\tanh(h_i)F_i\). Summing proves

\[
m\le\sum_i\tanh(h_i)F_i.
\]

Hard pins are limits with coefficient one, one term per distinct physical site. This calculation preserves all interactions between the pins. Its right side uses only the original two-point source potential and the actual fields.

## 2. The auxiliary-spin fourth-order argument

The new auxiliary spin has zero source weight and pair coefficient \(h_i\) to site \(i\). Its two conditional partitions are equal by physical spin flip. The augmented partition is exactly twice the positive-field partition; its conditional physical law given the auxiliary spin plus is precisely PSR1. Its unconditional physical source law is the symmetric average of that law and its reflection.

Consequently the augmented zero-field second moment is \(V+s=v+m^2\), with \(0\le s\le m^2\), and its even raw moments are the positive-field raw even moments. Increasing only the auxiliary edges from zero is a genuine zero-field ferromagnetic comparison. The already reviewed FT theorem therefore applies to the augmented fourth deficit and gives PSR5.

Root directly expanded the centered physical fourth cumulant. With \(E_hM^3=3mE_hM^2-2m^3-b\), the exact correction is

\[
D_h=\widetilde D-4mb-2m^4.
\]

The two corrections have the displayed signs and cannot be omitted. Combining the FT interval with \(0\le b\le2mv\le2mV\) yields

\[
-8Vm^2-2m^4\le D_h-D_0\le6Vm^2+m^4.
\]

The positive-field fourth deficit is not assumed nonnegative. For one spin, direct differentiation gives \(D_h=2-8m^2+6m^4\); hence the leading negative-side coefficient eight is correctly sharp in the finite class.

The normalization in PSR8 was checked separately. If \(a=m/\sqrt V<1\), its numerator is

\[
(8a^2+2a^4)+2\{1-(1-a^2)^2\}=12a^2,
\]

with common denominator \((1-a^2)^2\). The use of \(0\le D_0/V^2\le2\) is solely at zero field. No claim of normalized fourth-order monotonicity is introduced.

## 3. The entire comparison keeps the odd part

The augmented-spin identity gives the exact even/odd decomposition PSR9. The even component is the augmented **zero-field** source. The existing source-specific scalar FK coloring applies between that graph and the original graph with an isolated auxiliary spin; its squared martingale gap is precisely \(d=s/V\). Root checked the finite coloring and the complex line-integral estimate again. The two exponential proxies are 1 and \(1+d\), giving PSR10 with the actual real part of the complex parameter.

For the odd component, root reconstructed the repeated-mark pairing argument. If the distinguished root repeats, an equal-label pairing already supplies the whole left side. Otherwise reduce the other repetitions modulo two. In a sourced-plus-vacuum current pair the root component contains another surviving mark; the union bound and the established switching identity give PSR11. If the source partition vanishes, the undivided nonnegative inequality applies. Contracting the root against each physical source mark gives

\[
E\tau M^{2k+1}\le(2k+1)!!\,m(V+s)^k.
\]

The absolutely convergent odd series therefore has the bound in PSR13. Adding the even estimate yields

\[
|L_h(z)-L_0(z)|\le2a|z|e^{(1+a^2)|z|^2}.
\]

On the imaginary axis, conditional fair FK colors give the exact sine factor for the auxiliary cluster and the cosine product for every other cluster. Its source mass has expectation \(m\). The product is retained, and its modulus is at most one; the odd contribution is at most \(a|t|\). The even martingale cancels its first-order term and contributes at most \(dt^2/2\). Both constants in PSR14 are correct.

The Cauchy moment bound and the centered-transform bound follow directly. These are one-positive-source statements. The manuscript does not promote the scalar coloring to a simultaneous coupling for every signed Schwartz probe.

## 4. Positive real fields and the susceptibility account

The two actual field vectors are \(h+tw/\sqrt V\) and \(tw/\sqrt V\). For \(t\ge0\), FKG orders their means and GHS orders their covariances. Thus \(a_t\ge0\), \(a_t'\le0\), and \(a_t\le a\). The zero-background mean obeys \(p_0'(t)\le t\). GKS orders their raw second moments, giving

\[
0\le p_0''-p_h''\le(p_h')^2-(p_0')^2
\le a(a+2t).
\]

Integrating the already established mean bound proves the pressure interval. The proof does not differentiate a pressure order to assert a derivative order.

For each fixed finite source, both physical laws assign positive probability to all positive-source spins being plus, including after additional positive pins. Their tilted means therefore both tend to \(W/\sqrt V\). Hence \(a_t\to0\), and integrating \(-a_t'\) gives the exact total susceptibility loss \(a\), as in PSR17. Centering subtracts only the linear term \(at\). Negative real fields can produce mixed signs, so the separate complex estimate, rather than this GHS order, is used there.

## 5. Original-scale and finite-volume quantifiers

Root reread the convolution-square proof of the **all-space** potential bound in MT30. It controls arbitrary pin locations, not merely locations in a fixed multiple of the source support. Together with the inherited original source variance and susceptibility bounds, it gives

\[
a_N\le\Theta_N\le C_fQ_N\sqrt{\chi_{\lceil N\rceil}/N^3}.
\]

PSR20–PSR22 then follow from the finite formulas with the original variance in the denominator. In particular \(Q_N=o(\sqrt{N^3/\chi_n})\), and the simpler sufficient condition \(Q_N=o(\sqrt N)\), force the indicated changes to vanish. The reverse count is a necessary cost for an order-one **change**, not a sufficient condition for producing a positive original deficit.

For the original scalar tilt \(h_i=tw_i/\sqrt{V_N}\), the bound on \(x-\tanh x\) gives the displayed error at most \(t^3\|w\|_\infty^2/(3V_N)\). Its cost tends to the fixed \(t\); the actual normalized magnetic-response mechanism is not excluded.

The fixed-source exhaustion is valid because every source, finite field and finite pin indicator is bounded at the stage where the outer volume tends to infinity, and the limiting pin normalizer is positive by finite energy. Only afterward do all real source scales and the selected fields vary. The positive-axis saturation also applies to this fixed finite source in the original state.

The uniform retained-subgraph extension correctly uses

\[
(V_{H,0}-\operatorname{Var}_{H,h}M)/V_N
\]

for its variance loss. It never replaces the graph's own zero-field variance by \(V_N\). Its zero-field exponential proxy is at most one in the common original normalization, which is enough for the claimed transform and real-response bounds. No fixed retained variance fraction is silently inserted.

## 6. Root reuse, mixture information, and the star example

The source-weighted pin identity PSR23 follows algebraically from PC2 and is correctly credited to the existing PG interface recorded in PC §7. It is not new positive-amplitude input. The single-pin fourth identity PSR24 follows from PSR6 because all its even moments are unchanged. Its upper loss is \(8VF_u^2-6F_u^4\), hence at most \(8VF_u^2\).

Root independently reconstructed the actual experiment that first chooses \(u\) with probability \(w_u/W\) and then samples its plus-pin law. Forgetting the root gives density \(1+M/W\). This is nonnegative and normalized. The chi-square distance is exactly \(V/W^2\); the stated total variation and forward entropy bounds are correct, including the possibility of zero density.

The mixture's first three moments give

\[
-\kappa_{3,\bar\mu}(X)=a_*K-2a_*^3.
\]

The amplification factor \(1/a_*\) therefore remains necessary. Averaging individual pin cumulants is a different operation; the exact extra term is twice the Jensen gap for \(a_u^3\). Keeping the root gives joint density \(1+\sigma_u\) and entropy \(\log2\), whereas its root marginal remains the prior. The mutual-information identity follows from the entropy chain rule. The small root-forgotten distance does not apply to that whole record or to a native marked-current law.

For the star example, root counted the fourth moment by the partitions of four leaf labels: all equal, three-plus-one, two pairs, one pair plus two singletons, and four distinct. The resulting coefficients agree with PSR29. With transmission \(n^{-1/4}\), \(V\sim n^{3/2}\), \(D_0/V^2\to2\), and every source-root response ratio is \(\sim n^{-1/4}\). PSR23 gives the amplified ratio tending to 2. Conditional leaf fluctuations have variance \(o(V)\), and the two exact conditional transforms converge uniformly on complex compacts to \(e^z\) and \(e^{-z}\). This is a genuine finite pair model. Its increasing degree and changing couplings are explicitly outside the original cubic model.

## 7. Separated tensor and source boundary

Expanding the actual positive-pin third cumulant, including labels equal to the pin, gives

\[
T_{u;abc}=-U_4(u,a,b,c)-2G_{ua}G_{ub}G_{uc}\ge0.
\]

The inequality is GHS in the actual pinned law; a pinned-coordinate cumulant vanishes. The difference on any retained four-mark set is bounded by the total source-star sum. Root reread the **complete** old real-response §5, equations (21)–(24). The six-pair exclusion there uses \(\delta=D/(2V^2)\), so its contribution to \(K=D/V^2\) has the extra factor two absorbed in \(C_f\). Combining it with the star bound proves PSR32. The near-diagonal estimate keeps its old 3.3.1 attribution and is not a new theorem of this batch.

Actual prerequisite reading for this review was:

- FT §1–2 through the scalar source-order extension: the finite clock proof, its fourth-Ursell identity, FT1–FT7 and the exact variance budget.
- BS complete finite coloring and fixed-source passage in §2, the moment/complex argument BS20–BS23, and the complete scalar martingale refinement BS23a–BS23c.
- PC §1–2, its original-scale interface PC12–PC14, and its existing PG attribution; MT complete §7, including the all-space convolution-square proof.
- CR8 and its complete sourced-current pairing proof; old real-response complete §5.

Root authored the earlier FT manuscript. Reading and reconstructing that inherited proof here is not counted as a new independent FT review. GKS/GHS, the original infrared/source-scale interface and their classical primary sources retain their previously audited status; this review does not claim a fresh full primary-paper audit.

The two new peer manuscripts listed in the PSR author source table were read by **multi_terminal**, as its handoff records. Root read that complete table and scope account, but did not newly read those two peer proofs for this review. Neither is a premise of PSR1–PSR32. Their unread current/Gram ancestors and their review statuses are not upgraded by this PASS.

No mathematical program, old diagnostic, numerical experiment, symbolic enumeration or source checker was run for this review. The star and one-spin checks are exact analytic reconstructions. File-identity verification is separate publication bookkeeping.

## Conclusion within the complete task

The complete-source field and pin perturbation theorem is valid in its stated domain, with a genuine two-point source cost and a stronger positive-real window than the fixed-complex-compact argument alone supplies. The amplified root response remains an explicitly unpaid route; it has not been made zero by this comparison.

The original fixed pure-power normalization, full real-mesh field limit, all real Schwartz mixed moments, an independent non-Gaussian amplitude, OS completion and clustering, smooth separated kernels with exact two-point normalization, and full Möbius covariance remain open. This PASS certifies PSR in its delimited scope, not the original problem.
