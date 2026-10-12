# Weak-channel v3 author handoff

Unit **Ising 3.3.7**, batch **014**. Author **/root/weak_channel014**. Date **2026-10-12 UTC**. Status: **author candidate v3, awaiting completion of non-contributor review; no self-PASS**. Version 2 was the focused scope enhancement of author v1; version 3 makes the independent reviewer's required quantifier correction after WC49, recorded in Section 9. Complete original zero-field unit-nearest-neighbour critical free \(\mathbb Z^3\) Ising target remains **OPEN**.

## 1. Exact frozen work object

Path relative to this unit:

| Object | Bytes | LF | CR | SHA256 | Ordinary blob SHA1 |
| --- | ---: | ---: | ---: | --- | --- |
| work/weak-channel.md | 38221 | 593 | 0 | 05d464a9cac61b3d0a8a08f5d9da76ca26aed58c1aae4ccc618f31917062eb30 | d180a5478cda0df5ca1f3f59d9f7151a3be67430 |

The blob SHA1 is calculated from the bytes with the ordinary blob header; no Git object was written. This handoff does not attempt to include its own self-referential hash.

## 2. Principal proof to review

For \(U=\sum_xu_x\sigma_x\), \(\sum|u_x|<\infty\), and original covariance \(G\), define \(b_z=\sum_x|u_x|G(x,z)\). Observe \(Y_z=\sqrt t\,\tau_z+Z_z\), initially at finitely many predetermined sites \(K\). For the actual source family \(\mu^q\propto e^{qU}\mu\), the proposed theorem is
\[
 \mathcal I_{K,t}(q)
 =\operatorname{Var}_{P_{K,t}^q}E_{\mu^q}(U\mid Y_K)
 \le t\sum_{z\in K}b_z^2,
 \qquad
 \|P_{K,t}^q-P_{K,t}^{q'}\|_{\rm TV}
 \le\frac{|q-q'|}{2}\sqrt{t\sum_{z\in K}b_z^2}.
\]

The complete proof is WC8--WC22:

1. The finite posterior is a real signed magnetic-field tilt of the original state, with its actual \(p_t^q(y)\) denominator.
2. Ding--Song--Sun Corollary 1.3 gives \(0\le\operatorname{Cov}_{h}(\sigma_x,\sigma_z)\le G(x,z)\) for every finite signed field after the explicit tilted-free-box passage WC13.
3. The finite Brownian observation filter, with prior \(\mu^q\), gives the exact integral of squared posterior covariances WC19. This is valid for biased source priors and is not a flip-symmetric cumulant expansion.
4. The actual source score is \(E_q(U\mid Y)-E_qU\). The \(L^2\) derivative of the square-root density and the stated Hellinger convention give the factor \(1/2\) in TV.
5. Absolutely summable source truncations converge uniformly at fixed \(a\), and hence their bounded tilted laws converge in TV. Finite-plane exhaustion uses conditional expectation convergence and the elementary total-variation restriction identity WC22. No full-plane random-field exponential is formally normalized.

For \(U_a(f)=ca^{3-\Delta}\sum_xf(ax)\sigma_x\) with **every fixed real Schwartz \(f\)**, including sources crossing the plane, the explicit envelope WC5 yields
\[
 b_{a,z}\le C_fa^\Delta(1+|az|)^{-2\Delta},
 \quad
 \sum_{z\in P}b_{a,z}^2\le C_fa^{2\Delta-2}.
\]
WC23--WC27 give the complete uniform lattice proof, including the \(x=z\) term. The local three-dimensional summability condition is \(2\Delta<3\); the complete-plane squared-tail condition is \(4\Delta>2\). Both follow from the stated target range.

Thus \(t_a=o(a^{2-2\Delta})\) collapses the whole original noisy-plane experiment for every fixed compact parameter family of finitely many original Schwartz sources. The observation set may be the complete plane. The input WC5 remains conditional/unproved for the target model; no G assumption is used.

## 3. Controlled scale interface and side results

For \(t_a=c^2\lambda_a a^{2-2\Delta}\), fixed compact smooth \(h\) gives exactly
\[
 a\sum_zh(az)Y_z=\sqrt{\lambda_a}\,T_a(h)+W_a(h),
 \quad
 T_a(h)=ca^{2-\Delta}\sum_zh(az)\tau_z,
 \quad
 \operatorname{Cov}(W_a(h),W_a(\widetilde h))\to\int h\widetilde h.
\]
This is an original-channel linear compression, not an assumed full microscopic Gaussian plane. WC34 gives the covariance/variance lower bound for ordinary linear source prediction. After fully reading BS and its full review, v2 closes the covariance inputs WC35 using **BS16 and Theorem BS3, BS18--BS19, under H2 alone**. The additional bulk-law assumption of BS4 is not used. For fixed nonzero nonnegative real Schwartz \(f\), fixed nonzero nonnegative compact smooth \(h\), and any observation set containing the lattice support of \(h\), WC54 proves
\[
 c_{f,h}\frac{\lambda_a}{1+\lambda_a}
 \le E[E(U_a(f)\mid Y_{K_a})^2]\le C_f\min\{1,\lambda_a\}
\]
for every sufficiently small mesh and **every** \(t_a\ge0\), with a small-mesh threshold independent of \(t_a\). It includes the complete observed plane, does not assume G or a bulk law limit, and does not assert a positive nonlinear excess or full source recovery. H2 itself is still unproved.

For nonnegative-coefficient sources, subtracting the exact best linear noisy predictor from the DSS upper bound gives WC38, a dimension-uniform \(O(\lambda_a^2)\) upper bound in a compact plane window. It is not the AF cubic asymptotic and does not assert a positive nonlinear energy.

The exact ancillary quotient WC39--WC45 proves that \(R_i=|Y_i|\) are independent of the entire Ising sample and all source parameters. Conditional signs form independent binary symmetric channels with reliability \(\alpha_i=\tanh(\sqrt t R_i)\). The genuine marginal denominator is
\[
 D_q(\varepsilon,\alpha)=E_{\mu^q}\prod_i(1+\varepsilon_i\alpha_i\tau_i),
\]
and remains in all posterior and source-likelihood formulas. The resulting finite Walsh second-moment identity sums distinct-site raw moments, with \(v(t)=E\alpha_i^2\sim t\). It does not replace them by connected cumulants.

The ancillary test WC47 separates observations from pure Gaussian noise whenever \(kt^2\to\infty\). This may coexist with source collapse: for \(k_a\asymp a^{-2}\), choose \(t_a=a^\gamma\) with \(2-2\Delta<\gamma<1\). The independent-input-reference chi-square lower bound WC49 diverges from ordinary neighbouring two-spin correlations when \(k\,v(t)^2\to\infty\); only with \(t\downarrow0\) is this equivalent to \(kt^2\to\infty\). No TV or nonlinear conclusion is drawn from that divergence. WC50--WC51 are a self-contained auxiliary Gaussian diagonal calculation, explicitly not an Ising spectral theorem or an adopted general Feldman--Hájek result.

## 4. Exact adopted local objects and reading scope

| Adopted AF object, fully read | Bytes | LF | CR | SHA256 | Ordinary blob SHA1 |
| --- | ---: | ---: | ---: | --- | --- |
| work/aperture-four-source.md | 33454 | 562 | 0 | 3e1be65dc6acc609bc10bf390eb23d3f30021eff47010ab1b9e4cfcd94ce16d2 | 68b3d2b25ca79d05ca621799108ea1ebcde2562a |
| work/review-aperture-four-source.md | 29901 | 352 | 0 | a3f9e55c682605d23f50614de0357170d2c3e6962529f3fe8869886fbb0467c2 | 686cda4f3811d3c9ab79c10855bbc93c0e49050a |

An initial combined display truncated, then the missing AF second half and review first half were separately read in full. No truncated display is counted as complete reading. Adopted finite filtering, posterior denominator, linear prediction and contact warnings retain AF's exact scope. The source-prior extension, DSS comparison, lattice estimate and source-experiment bound are proved in this new manuscript.

Local AGENTS.md, own ENTRY.md, input/problem.md and input/README.md were fully read first. AGENTS2 was not read. HG main/review were only searched for DSS locations; their full packages are not adopted. PK was not read/adopted in this author branch.

The following BS objects were read in full after v1, to close the v2 covariance import. No historical MMS proof is claimed as freshly audited and no old PASS is reissued.

| Adopted BS object, fully read | Bytes | LF | CR | SHA256 | Ordinary blob SHA1 |
| --- | ---: | ---: | ---: | --- | --- |
| work/boundary-screening.md | 28267 | 359 | 0 | 2b75d5d9168e4a0e15c7cfbe31fa00be44566e3c9f2ba0de9699c2fdc3b849e2 | 3add37a3caf73287c6cd0a1f293e3382412204d6 |
| work/review-boundary-screening.md | 9796 | 107 | 0 | 1187d324829da4922f114a13f3980483a10e531b59a3fdbaa8d9e9621c581aff | ab372cbba364da1d1064ab5fc91ca874175e9196 |

## 5. Primary sources actually read

**DSS:** Jian Ding, Jian Song, Rongfeng Sun, *A New Correlation Inequality for Ising Models with External Fields*, immutable [arXiv:2107.09243v3](https://arxiv.org/pdf/2107.09243v3), version label 28 March 2022. Browser returned the complete relevant union LF0--941: model/field normalization, Theorem 1.1, Corollary 1.3, Remarks 1.2/1.4, full Section 2 double induction and Lemma 2.1 through the final algebra, and both proofs of Corollary 1.3. Further text through LF1106 appeared; no claim of full thirteen-page/reference reading or page-image inspection. Source refs available to root: turn481view0, turn485view0, turn486view0. Root must open independently before citing those web refs to the user.

**ADC:** [arXiv:1912.07973v4](https://arxiv.org/pdf/1912.07973v4) was opened and finite switching/Wick locations searched while exploring an alternative determinant estimate. That alternative was superseded by DSS. No four-dimensional estimate or unexamined whole proof is adopted. Refs: turn479view0, turn480view1.

An attempted Springer Gaussian-equivalence article open returned an internal error. It is not a proof source. The Gaussian benchmark was derived explicitly.

## 6. Formation and independence

The author initially proposed smooth-output scaling, ancillary magnitude detection and covariance-reference issues. Root's explicit sign/radius quotient suggestion arrived while the author was independently deriving the same factorization. This manuscript therefore records **root's contribution to prioritizing and developing the quotient as a source-experiment interface**.

The author identified the DSS signed-field covariance theorem as the posterior input and formed the source filtering/Fisher/TV bound. **Root proposed the extension from separated compact bulk sources to all real Schwartz sources**, and the author verified/adopted it by WC23--WC27 and fixed-\(a\) uniform source truncation. Both root contributions are explicitly retained in the main manuscript.

The finite projection lower bound with explicit covariance-limit inputs was already written in v1 when root subsequently supplied the H2-only trace identification and an optional fixed-parameter TV-separation seed. **Root then requested the full BS3/review reading and proposed the uniform all-strength \(c\lambda/(1+\lambda)\) versus \(C\min(1,\lambda)\) comparison.** The author fully read that package, checked the positive Riesz covariance limits, constants, and strength-uniform quantifiers, and adopted the result as v2 WC52--WC54. This is explicitly the third root formation contribution. The optional fixed-parameter TV-separation seed has not been adopted.

The prospective reviewer should be a non-contributor to these WC proofs. No author claim that these results have passed review is made.

## 7. Execution and unfinished original work

**New mathematical programs: 0. Old checker reruns: 0. Simulations: 0.** Prescribed-runtime Python invocations computed the work, handoff, and adopted-object byte/line/hash identities and checked that the 54 equation tags are present without duplication. These were administrative/format verification, not mathematical experiments. Mathematical results are analytical. The first v2 patch attempt failed exact-context verification because a heading prefix was omitted from the proposed context; inspection confirmed the work file remained v1, and a corrected patch succeeded. No failed mathematical calculation is hidden by this editing failure.

Repository writes are exactly the new work/weak-channel.md and this msg/weak-channel.md. No Git/Forum publication, no guide/shared/root synthesis writes, no other-unit mutation and no historical-file modification.

The original exponent/envelope H2, complete scaling law, all mixed moments, non-Gaussian positive lower bound, OS/clustering, smooth separated kernels, and full Möbius/SCT covariance remain unpaid. At the natural observation scale, a uniform bound on information discarded by fixed smooth compression is still absent. Neither ancillary separation, chi-square divergence, ordinary Fisher information nor a fixed finite noisy Gaussian limit supplies that missing nonlinear mechanism.

## 8. Preserved v1 history and exact v2 scope

The initial author v1 had not received any independent vote. Its identities were:

| v1 object | Bytes | LF | CR | SHA256 | Ordinary blob SHA1 |
| --- | ---: | ---: | ---: | --- | --- |
| work/weak-channel.md | 34096 | 550 | 0 | f2c8ecee5843d6f5b3717ce4b3955b1bb7d8655b84855b259c6639c25968ba0c | 395d0131fe62969964e6975e6a8bba5e19545d13 |
| msg/weak-channel.md | 10170 | 102 | 0 | e01dbaaa2b0b6b37e3ab8cd0e044c424d782abe1ba32cfd242748baa178582c1 | ba0002e7260bba53f900a38539214a0209b3b231 |

The focused v2 change replaces the previously explicit but unimported two-point limits by the fully read H2-only BS3 interface, proves the uniform all-strength comparison WC54, and updates the opening, conclusion, reading and formation scopes accordingly. Existing WC1--WC51 formulas and the main Fisher/TV, source-truncation, complete-plane, Schwartz-sum and ancillary proofs are unchanged. New formulas are WC52--WC54. No full bulk-law or Gaussian hypothesis is introduced, and no new positive nonlinear lower bound is asserted.

## 9. Preserved v2 and the required v3 quantifier correction

The exact author v2 reviewed by noncontributor pin_frame014 was:

| Object | Bytes / LF / CR | SHA256 | Ordinary blob SHA1 |
| --- | --- | --- | --- |
| work/weak-channel.md | 38054 / 593 / 0 | 7c2306346f1792ba0f98663388ac62ae1eebcdc34fc4844c659f3ea792f8726c | bce58dd2339a4c5c52d72133f40040b86fad52e1 |
| msg/weak-channel.md | 13084 / 125 / 0 | 03d263ced60e35e8e1a362e9facf234e2f0a6ef5503bc6f5f8e95a7a6be67952 | 88352a1b6ca72009eb78828afb4b3b7776efbd44 |

The reviewer correctly found that the sentence after WC49 omitted the weak-observation quantifier. For a fixed finite window and \(t\to\infty\), one has \(kt^2\to\infty\), whereas the exact WC44 sum is bounded by \(2^k-1\). Thus the v2 sentence was false in its literal unrestricted strength range; this is a genuine local scope repair, not a typography-only change.

Version 3 states the exact sufficient condition \(k\,v(t)^2\to\infty\), and then uses WC45 to specialize it to \(kt^2\to\infty\) when \(t\downarrow0\). The work file changes only that sentence and its version/history header. The handoff mirrors the corrected scope and preserves both earlier frozen objects. All 54 displayed formulas and every other mathematical argument are unchanged. No mathematical program or checker was run to make this analytic correction. One attempted handoff patch failed at JavaScript parsing before any tool mutation; the corrected patch then succeeded.

Root preserved the v2 bytes and authorized this brief return to the two WC author files during the author's separate independent CC review. The source-reading statements above describe WC formation and adoption: PK was later fully read for that separate CC review, and no PK theorem is adopted into WC v3. Review feedback and root's write authorization are recorded; the author does not issue a PASS for this corrected version.
