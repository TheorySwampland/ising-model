# WC independent review handoff

Unit **Ising 3.3.7**, batch **014**. Reviewer **/root/pin_frame014**. Date **2026-10-12 UTC**. Review version **1**, frozen. **PASS for the exact WC author v3 main and handoff below, after one genuine scope/quantifier repair.** The complete original Ising target, H2, and the missing nonlinear recovery estimate remain **OPEN**.

## 1. Exact frozen independent review

The full review is work/review-weak-channel.md. It was read back completely after writing, through LF1--240 and LF241--385.

| Object | Bytes | LF | CR | SHA256 | Ordinary blob SHA1 |
| --- | ---: | ---: | ---: | --- | --- |
| work/review-weak-channel.md | 34019 | 385 | 0 | 1f09721b2031c81adce90300df8e61c7f75547959bdfdf8c54908381ece6ddd0 | 685135f5e01575c532c188c88c1a7a75e59e2a3d |

This handoff's exact identity is sent separately after its final readback; it is not made self-referential inside the file.

## 2. Exact author objects approved

| Final WC v3 object | Bytes | LF | CR | SHA256 | Ordinary blob SHA1 |
| --- | ---: | ---: | ---: | --- | --- |
| work/weak-channel.md | 38221 | 593 | 0 | 05d464a9cac61b3d0a8a08f5d9da76ca26aed58c1aae4ccc618f31917062eb30 | d180a5478cda0df5ca1f3f59d9f7151a3be67430 |
| msg/weak-channel.md | 15150 | 140 | 0 | dd805216886f0b1adf1f02b3141f741575b081f8458d9bdd57aa1dadfb4638a6 | 2254517bdea0396cf1fc55226797d681576c6974 |

The review started from these frozen v2 objects, which were fully read:

| WC v2 predecessor | Bytes / LF / CR | SHA256 | Ordinary blob SHA1 |
| --- | --- | --- | --- |
| work/weak-channel.md | 38054 / 593 / 0 | 7c2306346f1792ba0f98663388ac62ae1eebcdc34fc4844c659f3ea792f8726c | bce58dd2339a4c5c52d72133f40040b86fad52e1 |
| msg/weak-channel.md | 13084 / 125 / 0 | 03d263ced60e35e8e1a362e9facf234e2f0a6ef5503bc6f5f8e95a7a6be67952 | 88352a1b6ca72009eb78828afb4b3b7776efbd44 |

I retained the v2 texts before the author correction. Exact comparison found only main LF3 and LF542 changed: version/history and the scope repair after WC49. All other main bytes and all 54 formulas are unchanged. The handoff has corresponding title/status/identity/summary changes and the appended 15-line v2/repair history. All changed text was read. No unchanged proof was replaced by an unreviewed variant.

## 3. Principal mathematical conclusions checked

The core finite-source estimate is
\[
 \operatorname{Var}_{P_{K,t}^{q}}E_{\mu^q}[U\mid Y]
 =\mathcal I_{K,t}(q)
 \le t\sum_{z\in K}
       \left(\sum_x|u_x|G(x,z)\right)^2.
\]
It holds for the actual original state, every real source parameter, every finite observation strength, finite deterministic \(K\), and absolutely summable real source coefficients. The signed-field input is DSS Corollary 1.3, imported through the finite free-box ratio and fixed-source truncation. The posterior contains both \(Z(q)\) and the actual interacting output denominator. The finite filtering calculation centers at \(E_{\mu^q}U\), not at zero.

Square-root-density integration gives the TV bound with the displayed factor \(1/2\). The same signed-field comparison gives uniformity along finite-family parameter segments. Countable observations are handled by conditional-expectation martingale convergence and a TV restriction identity at each fixed mesh. No unnormalized infinite random-field product or exchanged mesh/exhaustion limit is used.

Under WC5, with
\[
 u_{a,x}=c\,a^{3-\Delta}f(ax),\qquad
 \lambda_a=\frac{t_a}{c^2a^{2-2\Delta}},
\]
the complete Schwartz lattice calculation gives
\[
 \sum_{z\in P}b_z(U_a(f))^2\le C_fa^{2\Delta-2},
 \qquad
 \sum_{x,y}|u_{a,x}u_{a,y}|G(x,y)\le C_f.
\]
The exact diagonal, sources crossing the plane, every real \(0<a\le1\), and full Schwartz/plane tails are included. Thus \(\lambda_a\to0\) collapses the full observation experiment for fixed finite families of source profiles on fixed compact parameter sets. This is not comparison with a pure-noise reference.

For WC54, I reconstructed the H2-only BS16/BS3 import, including displacement-measure convergence, coordinate/diagonal MMS squeezing, all-real-mesh envelope extraction, and plane contact/tail rows. For nonzero nonnegative fixed \(f,h\), the covariance limits \(d,v\) are finite and strictly positive. The mesh threshold controlling these limits is independent of the observation strength. The exact compression and projection therefore yield, for every strength at every sufficiently small mesh,
\[
 \frac{d^2}{8\max\{\|h\|_2^2,v\}}\,
 \frac{\lambda_a}{1+\lambda_a}
 \le E[E(U_a(f)\mid Y_{K_a})^2]
 \le C_f\min\{1,\lambda_a\}.
\]
The observation set must contain the lattice support of \(h\). The original source weights and full-real-mesh quantifiers remain intact. This is an ordinary linear source-information lower bound and does not require G or a bulk-law limit. It supplies neither positive nonlinear excess nor complete recovery at large strength.

The exact radius/sign quotient was checked for arbitrary finite spin priors. Magnitudes are independent of the entire sample, but their reliability values remain observed. The likelihood \(D_q\), source ratio \(D_q/D_0\), and replica denominator \(D_q^{r-1}\) remain. The Walsh chi-square expansion uses raw moments of distinct-site subsets, not connected cumulants and not AF16.

WC38's nonlinear upper bound requires nonnegative source coefficients; its \(O(\lambda_a^2)\) consequence uses a compact macroscopic window. The pure-noise detector and the auxiliary Gaussian product calculation are correct within their stated scopes and do not imply original non-Gaussianity.

## 4. The one required repair and its disposition

The v2 sentence following WC49 claimed divergence whenever \(kt^2\to\infty\), without restricting \(t\). Fix two neighbouring observed sites of the actual original plane and send \(t\to\infty\). Then \(kt^2\to\infty\), while the exact identity gives
\[
 \chi^2(P_{K,t}^0\|Q_{K,t})
 =G(0,e)^2v(t)^2\le G(0,e)^2.
\]
For any fixed finite \(k\), the more general bound is \(2^k-1\). This is a counterexample to the literal side sentence; it does not concern the intended growing-window weak-observation geometry or refute the original target.

I reported the issue to root and the author. Root preserved v2 and authorized the focused author edit. The corrected sufficient condition is \(k\,v(t)^2\to\infty\), with its equivalence to \(kt^2\to\infty\) explicitly under \(t\downarrow0\), using WC45. V3 makes precisely this repair, and the exact limited delta was verified independently. No other mathematical gap was found.

This is **one genuine mathematical scope/quantifier repair**, separate from any typography repairs in PF or CC. V2 was not granted an unrestricted PASS. The final PASS names only the exact corrected v3 objects.

## 5. Reading and source evidence

The full review records the exact four ancestor identities. AF main and review, 562/352 LF, were fully read earlier in this agent session and their unchanged bytes verified for WC. Actual main ranges were LF1--280 and LF281--562; the review's initial truncated output was completed by a separate full read and LF154--205 supplement. BS main, 359 LF, was freshly read through LF1--200 and LF201--359, and its full 107-line review was separately read. No ancestor PASS is reissued.

WC v2 main was fully read through LF1--300 and LF301--593. A truncated combined handoff display was followed by a separate complete 125-line read. The entire exact v3 delta was subsequently read. Local AGENTS.md, own ENTRY.md, input/problem.md and input/README.md were fully read before research; AGENTS.md was reread during review. AGENTS2 was not read.

Primary [DSS arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3): actual HTML renderer LF48--81 covers the model/field convention and statements; LF115--286 covers the entire Section 2 induction and Lemma 2.1 proof plus both Corollary 1.3 proofs. The 369-line HTML rendering differs from the author's PDF line numbering. No full-paper or PDF-image reading is claimed. Available primary source references include turn498view0--turn498view4 and turn499view0, together with preceding overlapping returns. Root must open independently before citing web references to the user.

Primary [ADC arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4): Section 5.1, actual renderer LF651--679, was freshly checked for coordinate and diagonal reflection scope; reference turn501view0 includes that range. No complete historical MMS proof or four-dimensional theorem is newly imported. Full local BS proof reconstruction pays the conditional H2 interface. PF and LS supply no WC theorem; PK and HG are not adopted in this review.

## 6. Formation, execution, and outstanding original work

I am the noncontributor reviewer for WC. My earlier PF formation was a separate task. Root's three WC formation contributions remain explicitly recorded in the author packet, and root is not counted as WC's independent reviewer. Review feedback and its concrete counterexample are retained; the author made the repair and issued no self-PASS.

**New mathematical programs: 0. Simulations: 0. Old checker reruns: 0.** This WC review used five prescribed-runtime Python invocations solely for byte/LF/CR/hash identification and text capture for exact administrative comparison: initial author/ancestor identities, retained v2 capture, frozen v3 capture, review-main identity with author recheck, and final handoff/target/frozen-PF verification. The exact line comparison was administrative JavaScript. No mathematical computation is being presented as a proof test. The earlier PF task's separate metadata invocations are not included in this review count.

Only the two new files work/review-weak-channel.md and msg/review-weak-channel.md were written by this reviewer. Author WC files and existing PF files were not edited. No Git, Forum, other unit, shared synthesis, historical file, or guide mutation occurred.

The unproved envelope/H2, full original law and Schwartz moment limits, non-Gaussian lower bound, OS/clustering, smooth separated kernels, and full finite-image Möbius/SCT covariance remain unpaid. Positive ordinary source information and exact ancillary normalization do not supply the source-weighted separated three-pin AF16 liminf. The full-plane nonlinear projection and compression-discarded information remain distinct unresolved quantities.

**Final review disposition: PASS, exact WC v3 only, after the recorded scope repair. Full target and nonlinear recovery OPEN.**
