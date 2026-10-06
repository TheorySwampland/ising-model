# Independent review of the full Taylor vacuum response

Research date: 2026-10-06. Reviewer: the independent amplitude branch of the Ising 3.3.2 unit. This review concerns every displayed formula TA1–TA44 and the complete limiting argument in `batch12-source-full-taylor-vacuum-response.md`. The reviewed text has SHA256 `b7441204678109c89e16fb3fc1eefd6718aa21417e8e435c4597ecddc318102c`. No author file or other research unit was modified.

## Verdict

**Pass, with the stated mathematical scope.** The finite component comparison, exact vacuum parity covariance, full odd Taylor normalization, individual full-mixture rooted covariance, signed radial estimate, and even Palm identity are correct. The critical free-state passage is justified by the retained fixed-finite-source current input together with count and spatial uniform integrability. No mathematical correction to TA1–TA44 was identified. The three exact finite fixtures were independently rerun without rewriting the author's report and all results agreed.

The principal restriction is already stated correctly in the author text: the positive measure controlled here is the local vacuum response of the surplus location measure. It is not the surplus measure itself, and it is not the signed radial surplus moment in the native scale equation. An absolute error divided by the Binder scale requires another estimate. The microscopic connection estimate cannot simply be summed over order N edges to obtain macroscopic control.

## Input and reading depth

The repository guide and this unit's entry were read in full. The entire TA draft was read twice. The following retained proofs were read completely, with their normalizations, repeated-label conventions, and limiting arguments checked:

| Input | SHA256 | Relevant imported result |
| --- | --- | --- |
| `work/positive-tilt-source-multiplicity.md` | `a3cca94383093eebf8fc0308091cedce42eeac18183f5f65251fa8bc97e9c6e9` | Marked odd ensemble, exact root expectation, two selected-label switching bound, count control |
| `work/positive-tilt-radial-response.md` | `7f5a2ce0adb48f494f54029041d953a6543ada18e83450c858d74adcce36832c` | Real-field profile estimate and exact native radial equation |
| `work/even-taylor-surplus-radial-flow.md` | `cefcb17213ebd8083e97e9e5b95faa2f900c25fbb083cbbd4021d4314481c1b9` | Even ordered-list ensemble, surplus measure, count and selected-pair budgets |
| `work/gaussian-variance-spectral-coercivity.md` | `db85feb96916ba75e8ed983c94f9773faa3cdcd54129d8922a4ca80f12f4abf9` | Native Gaussian variance and susceptibility comparison; spectral bound on k |

The first three were freshly reread for this review. The fourth was read completely during the immediately preceding amplitude investigation. The peer's fixed-list window result was independently reconstructed from the TA component factorization, so the verdict does not depend on treating a peer review label as authority. The source author's separate audit may document the peer file itself; this reviewer makes no additional full-read claim for that remote file.

The freshly reopened primary locations are [Panis, arXiv:2406.15243v1, Section 2.1](https://arxiv.org/html/2406.15243v1#S2.SS1), including definitions, Lemma 2.3, and the finite-even-source weak-limit paragraph, and [Aizenman–Duminil-Copin, arXiv:1912.07973v4, Sections 3.1–3.2](https://arxiv.org/html/1912.07973v4#S3.SS1), including the complete finite switching statement, equations (3.7)–(3.11), and footnote 3. These locations support the fixed-source current normalization and critical passage. The proof of the underlying ADCS critical continuity theorem was not freshly reread in this subreview; it remains an explicitly retained input. No quantitative mixing theorem or increasing-source convergence theorem is used here.

## Finite component comparison

Let Q=μ₀⊗μ_T and Q⁺=μ_B⊗μ_T, where B={u,v} and T is an arbitrary even source set. The graph is finite and connected with positive finite edge couplings. The distinction between a current partition function Z_T and the physical spin partition function is consistent: the common factor 2 to the number of vertices has already canceled in g_T=Z_T/Z₀.

Fix an exact component record C_{p_j}=S disjoint from B. All crossing counts in both colors vanish. The vacuum-to-B change affects only the first color on the outside graph; the second color has the same inside sources T∩S and outside sources T∖S under both measures. The normalized outside ratio is therefore G_{uv}(G∖S)/g, proving TA3. Feasibility forces the relevant inside source set to be even. A zero partition factor is handled before division, so neither overlap of T with B nor a zero-probability record creates an exception.

Under Q⁺ the B-current connects u to v. Thus a marked label hits B precisely when it lies in C_v. Under Q the B-hit count is L_v+M_u. Taking complements of the records that avoid both roots proves

\[
\alpha^a=E_QM_u^a+\sum_j a_j\Gamma_j,
\qquad \Gamma_j\ge0.
\]

This confirms TA4–TA5 for every real mark vector by linearity. A label at v is constant in the root count, a label at u is represented by M_u, and each repeated occurrence contributes separately. The parity set alone does not determine the observable and is not substituted for the list.

For a deterministic W containing u and v, wiring W after deleting its internal edges preserves the first-hit event. A label inside W has a path of length zero and is included. Consequently the wired hit count equals the root count plus the labels in all non-v components meeting W. Among those components, the ones containing u contribute M_u; the ones avoiding both roots contribute the part of the Γ-sum meeting W. Their label sets are disjoint. Bounding the latter brackets by 1 gives the coefficient **one** in

\[
|\alpha^a-V_W^a|\le E_QM_W^{|a|}.
\]

There is no second copy of M_u. A record avoiding W leaves the induced graph on W intact, so GKS bounds its bracket by b_W. This proves both inequalities in TA7, including the missing-label factor m−K̂_W in the unweighted case. Merely using m would lose the useful order-z² improvement.

The exterior minorization TA12 is also normalized correctly. For a fixed exterior atom, the inside completion ratio compares Z_{B△T_m}(W) with Z_{T_m}(W). Spin GKS gives

\[
Z_{B\triangle T_m}(W)Z_0(W)
\ge Z_B(W)Z_{T_m}(W).
\]

After the whole-graph source normalization is divided out, the minorizing constant is G_{uv}(W)/g=1−b_W. Overlapping source sets are permitted by the spin identity σ_Aσ_B=σ_{A△B}.

## Exact parity kernel and sign

The score Ψ=t when the old vacuum count is even and Ψ=t⁻¹ when it is odd. Conditional on all other edge counts, the vacuum parity at the selected edge is fixed. Multiplication by Ψ changes its cosh or sinh normalizer to the opposite one. Resampling the entire count from the opposite parity sector after tilting by Ψ/g therefore gives exactly μ_B in the first color. The score mean is g, independently of T and independently of the marked list.

The support argument is essential. If the old vacuum count is odd, the selected edge belongs to a finite graph all of whose degrees are even, namely the graph of odd vacuum edges. An alternative odd path joins its endpoints, so changing the selected count to an even count, including zero, does not alter any connected component. If the old count is a positive even number, an odd replacement remains positive. A component change can therefore occur only by adding the edge when its old vacuum count is zero. If the endpoints were already connected in the total support, even that addition changes no component. Otherwise both old colors vanish on this edge, the old score is t, and the added edge joins exactly C_u and C_v. The increment of the root-v marked count is M_u^a.

Under the tilted old law this increment has mean (t/g)E_QM_u^a. Comparing the tilted old expectation with the actual augmented expectation gives

\[
\operatorname{Cov}_Q(\Psi,L_v^a)
=g\alpha^a-tE_QM_u^a
=(g-t)E_QM_u^a+g\sum_j a_j\Gamma_j.
\]

This verifies the coefficient and sign in TA9. Since g≥t, every coefficient of an individual nonnegative marked label is nonnegative. TA10 follows. Taking the absolute mark in this positive linear kernel proves TA11. The selected edge must have the observed root as an endpoint. The argument gives no sign for a root count covaried with the event u↔v, and gives no general association theorem for the two-current measure.

Two elementary degeneracies support the formula. A label at v is constant, and both terms vanish. If the selected edge is a bridge whose deletion separates u and v, then g=t; the vacuum edge is necessarily even, its score is constant, and the formula gives zero covariance. These checks agree with the direct definitions.

## Full odd ensemble and weighted count

The normalizer in TA14 is H_v, not M and not the pointwise coefficient of one source set. For each ordered list the vacuum current is independent and its score mean is exactly g. Thus

\[
\operatorname{Cov}_{\mathcal Q_v^z}(\Psi,K_v)
=E_{\text{list}}\operatorname{Cov}(\Psi,K_v\mid\text{list}),
\]

because the covariance of the two conditional means is zero. This is a special consequence of the list-independent vacuum mean. It is not a general permission to replace a joint covariance by averaged conditional covariances.

The root component contains an odd positive label count K_v. In particular K_v≥1, and at list length one its sole label is connected to the root. Since W contains the root, K̂_W≥1 and m−K̂_W≤m−1. The pairing estimate yields

\[
E(m-1)\le\sum_{n\ge0}\frac{2n}{n!}
\left(\frac{z^2}{2}\right)^n
=z^2e^{z^2/2}.
\]

The prefactor zℓ_v/H_v is at most one. The m=1 contribution vanishes exactly, even when its label occurs inside W or at a root. This proves the factorial budget in TA16 and the compensation term in TA17–TA18.

For TA19, the retained fixed-list proof selects two distinct *indices*, not distinct lattice sites. A selected label in a nonroot component forces a second selected occurrence by current source parity. The first switch isolates one selected connection; the source-current component still containing that selected occurrence contains another label. The second switch supplies the second two-point factor. A selected weighted occurrence contributes G(|a|f), while the other occurrence contributes Gf. Summing the two selected indices cancels m(m−1) against m!, leaving the **exact** root-v odd Taylor series H_v at order m−2. It cancels the denominator before any estimate of a rare root magnetization is used. This gives the displayed z² bound. Internal labels give the separate length-zero term |a(x)|f_xℓ_x. The boundary sum is a union bound over first entry locations and does not assume that those events are disjoint.

For TA20, pair the two distinguished variables σ_v and A=(|a|f)·σ with 2n copies of Y. Pairing σ_v directly with A leaves (2n−1)!! pairings. Pairing each distinguished variable with a Y gives

\[
(2n)(2n-1)(2n-3)!!=2n(2n-1)!!
\]

choices. The remaining Y-pairs each have variance one. These are exactly the terms L_a and 2nℓ_vC_a. Summing the selected-label expansion over m=2n+1≥3 gives

\[
\frac{L_a(v)}{\ell_v}(e^{z^2/2}-1)
+z^2 C_a e^{z^2/2}.
\]

This proves TA21. Signed marks enter TA22 only after absolute values have been taken in the positive component kernel. Nothing here orders the radial locations of the original source labels.

## Gaussian geometry and profile input

The native variance normalization in TA23 gives μ_N(1)=1 and μ_N(q_N)=k_N. The retained spectral estimate gives 0≤k_N≤3. This k is also one half the logarithmic derivative of the raw Gaussian variance; the q here is the source endpoint radius, not the pair displacement radius used in the independent GM draft.

The complete Gaussian covariance comparison V_N≈N³χ_N and convolution bounds in TA24 apply to the complete critical lattice. A broader positive Gaussian dominates both (1+q_N)f_N and |q_N−k_N|f_N. Gaussian doubling and the susceptibility comparison bound its convolution and covariance by the same scales. This verifies TA25, including the need for |v|≤AN only when a lower bound on ℓ_v is used.

In TA19, a boundary has order R² vertices and the product of two convolution bounds is of order b_N²χ_N². Since b_N²≈(N³χ_N)⁻¹, its contribution is R²χ_N/N³. The inside term has order R³ vertices, an |a|f supremum of order b_N, and a convolution supremum of order b_Nχ_N, giving R³/N³. Both are uniform in the root location, including the marked local error. The whole-list marked budget uses ℓ_v in the denominator and retains its macroscopic root window. TA26–TA30 preserve this distinction correctly.

The retained profile proof was checked in full. Its real-field input is the entrywise inequality 0≤G−C_h≤m mᵀ for a nonnegative external field, not a positive-semidefinite ordering. The interpolation between f and a translated source retains variance at most one. Differentiating the normalized response includes the term +(1−ρ)ℓ′/ℓ. The source displacement has a broader-Gaussian envelope with factor |u−v|/N. Combined with the local lower bound on ℓ and the odd Taylor estimates, this proves the stated order z²/N for adjacent roots. No unproved covariance matrix sign is required. TA34 therefore applies with exactly its displayed macroscopic window and bounded z interval.

## Individual joint covariance

At fixed list P, the total-current switch gives

\[
Q^{0,\{u\}\triangle\operatorname{par}P}(I_{uv})
=g\,\frac{g_{\{v\}\triangle\operatorname{par}P}}
{g_{\{u\}\triangle\operatorname{par}P}}.
\]

Multiplying by the full root-u list weight cancels its source coefficient. The complete sum is gH_v/H_u, so TA32 has the correct whole-mixture normalization. GKS applied to each coefficient gives H_v≥gH_u, hence the lower bound g²; the upper bound is the probability bound. Interchanging u and v proves the exact product identity.

Conditional on I_{uv}, the list distribution changes to the root-v distribution. Conditional switching gives first sources B and second sources {v}△par P. The resulting total support connects u and v, so their label counts agree. Therefore

\[
\frac{\bar\delta_u}{\bar q_u}
=E(K_u\mid I_{uv})-E K_u
=\Omega_v-\Omega_u+\bar\alpha_{u\leftarrow v}.
\]

The subtraction of one in the definition of the covariance does not change this identity. This confirms TA33. Averaging fixed-list normalized connection covariances with unchanged list weights would in general be wrong; that shortcut is absent. The local augmentation estimate and the separately verified profile difference yield TA35. Adding the reversed identities cancels the two profile terms and proves TA36. Individual connection covariances need not be positive.

With 0<α<1/2 and R≈N^α, the local error tends to zero under χ_N≤CN², while b_R→0 follows from the definition of the critical free state and increasing free-box exhaustion. The quantitative powers are integrable in logarithmic N. The bare statement b_R→0 does not imply its logarithmic integrability. This is the precise scope of the unconditional TA conclusion; the root's separate boundary-deficit proof is not required for this verdict.

## Even Palm response

The even ensemble uses the normalizer M and includes list length zero. Every total-current component contains an even label count. A component containing a selected occurrence consequently has c_C≥2, so each summand c_C−2 in the surplus is nonnegative. The expectation in TA39 agrees with the retained selected-pair identity and the correct one-label intensity zf_xm_x.

Remove one distinguished occurrence at x from an even ordered list. The remaining odd list with an added root x has precisely the old current boundary, including when several original occurrences were at x. The remaining root component count is K_x=c_C−1. Selecting the removed index gives m/m!=1/(m−1)!, and the ratio of the even and root-x normalizers is

\[
\pi_x=zf_xH_x/M=zf_xm_x.
\]

The independent vacuum color and its selected edge are unchanged by this Palm map. Both ensemble score means equal the same g. Thus subtracting the product of means, rather than merely comparing the uncentered products, gives

\[
\operatorname{Cov}_{\mathcal E}(\Psi_{e_x},\mathscr S_x)
=\pi_x\operatorname{Cov}_{\mathcal Q_x}(\Psi_{e_x},K_x-1)
=\pi_x\operatorname{Cov}_{\mathcal Q_x}(\Psi_{e_x},K_x).
\]

This verifies TA40–TA41 and its sign. The root x is an endpoint of e_x, so the finite sign theorem applies with the edge orientation relabeled. The edge varies with x. Summing this measure is not the covariance of the total surplus with one fixed score.

The root-uniform unweighted vacuum estimate gives an upper bound g z²A_N for the odd covariance. Since π_x≤z²μ_N(x), TA42 follows with exactly z⁴. Its full weighted sum is at most

\[
g z^4 A_N\,\mu_N(1+q_N)
=g z^4 A_N(1+k_N)\le4g z^4 A_N.
\]

This proves TA43–TA44. The inequality |q_N−k_N|≤3(1+q_N) permits the centered radial weight as well. The estimate is absolute. Division by the retained surplus mass comparable to z⁴B_N introduces A_N/B_N; its decay is an additional question.

## Critical limit and uniform integrability

The order of limits in Section 7 is appropriate. At a fixed finite list, the primary current input gives weak convergence and almost sure absence of infinite marked double-current paths in the prescribed critical free state. A finite marked component can be localized to a finite box with arbitrarily high probability; its exact finite record is a cylinder event. This passes component identities and their positive sums. Deleted-domain spin correlations pass by monotone free exhaustion. For the augmented total law, conditioning a vacuum/sourced pair on I_{uv}, with probability at least g², is an available alternative. No claim about a union of three currents is needed.

For a finitely supported f and a finite Taylor cutoff, only finitely many lists occur. After the fixed-list critical passage, the odd pairing budget gives a uniformly bounded second count moment on bounded z intervals. The explicit bound e^{z²/2}(1+4z²+z⁴) is correct. This is sufficient for uniform integrability of all unweighted counts bounded by m, and of fixed finite-support weighted counts. A bound on the first count moment alone would not have been enough; the proof retains the stronger moment estimate.

The spatial cutoff is then removed at fixed N in the fixed infinite-volume state. Keeping the full normalization b_N and truncating the source only lowers its variance, which remains at most one. Its weighted ℓ¹ convergence gives uniform convergence of the spin sums and convergence of the positive H and M normalizers. Pointwise convergence of the ordered-list masses to a probability law yields total variation convergence on the countable list space. Conditional currents for a fixed list are unchanged by this source truncation.

The following explicit tail bounds make the weighted passage transparent. Let a_D=|a| times the indicator outside a finite set D. Summing the distinguished-label pairing estimate over all odd orders, including order one, gives

\[
E_{\mathcal Q_v^z}\sum_j a_D(p_j)
\le e^{z^2/2}\frac{(G(a_Df))_v}{\ell_v}
+z^2e^{z^2/2}f^TG(a_Df).
\]

Both terms tend to zero as D exhausts the lattice, uniformly over sufficiently large spatial source cutoffs at fixed N and bounded z. The denominator ℓ_v has a positive lower bound once a fixed nonzero source cutoff has been included. Inside D the mark is bounded and the second count moment handles the Taylor tail. Equivalently, restricting the factorial series itself to large orders gives the same vanishing tail. This proves uniform integrability of the absolute marked counts; it does not mistake a bare first-moment bound for uniform integrability.

For the even ensemble, the total surplus is at most m², and a fourth count moment gives its uniform integrability. A location tail can also be checked directly. Put A_D=(a_Df)·σ and C_D=f^TG(a_Df). The marked pairing bound E[A_DY^{2n−1}]≤(2n−1)!! C_D yields

\[
E_{\mathcal E}\left[m\sum_j a_D(p_j)\right]
\le z^2(2+z^2)e^{z^2/2}C_D,
\]

using M≥1. This tends to zero with the spatial tail and dominates the weighted surplus. The bounded score does not change uniform integrability. Alternatively the exact Palm formula first passes at a fixed location, and the nonnegative summable estimate TA42 passes the weighted response by Tonelli and truncation. Repeated occurrences and the selected Palm occurrence are preserved in both approaches.

These arguments justify all critical and source-cutoff passages before N is varied. They make no uniform-in-growing-source claim about the current weak limit. Continuation to all real N uses the complete Gaussian sums and their established differentiability, not an unproved interpolation between integer widths.

## Exact finite check

The checker `batch12-source-vacuum-parity-check.py` was read completely. Its SHA256 is `9a2a6fce4672058acca69647fc6c63e03bd2b6e965077af46ab03fab48103f7b`; the original report has SHA256 `25f56fbf9d44aa506a52fdc3e3e358bacc11d2bfb2f691fdf2bb95a4101052b3`. The reviewer imported the script with `uv run python`, independently called all three exact fixture functions, and compared their complete returned records with the report. Every assertion and the full record comparison passed.

The integration is exact for integer currents. A fixed parity sector has weight proportional to the product of tanh J over its odd edges. If neither color is odd at an edge, the probability that at least one of the two even counts is positive equals 1−cosh(J)⁻²=tanh²J. Thus the checker retains positive even counts without a current cutoff. Its rational enumeration verifies TA5 and TA9 for the fixtures. In the heterogeneous five-cycle example, the vacuum covariance is 2303/641601>0 while the rooted total-connection covariance is −95150/5774409<0. Adding two root occurrences leaves the source parity unchanged and shifts the marked count as required. The uniform five-cycle gives another positive vacuum example.

These fixtures check normalization and the important distinction between the two covariance signs. They do not certify a theorem about the infinite critical lattice; that conclusion rests on the finite proof and the specified limiting argument.

## Remaining implication

The review accepts the new actual-model local response theorem, including its full odd-mixture and even Palm forms. The unchanged native scale equation is

\[
\partial_{\log N}\log M_N(z)
=-\nu_{N,z}(q_N-k_N).
\]

The measure ζ controlled by TA43 is the covariance of a location-dependent vacuum score with the surplus. No identity in TA1–TA44 equates ζ with ν, or represents the displayed signed radial integral as a sum of these local vacuum responses. A signed cancellation mechanism or a relative Binder-scale bound remains necessary for a full law limit. The separate fixed pure-power amplitude primitive also remains unresolved. This review does not promote either open implication to a conclusion.
