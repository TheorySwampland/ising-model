# QMS042 author handoff: quantitative mixed Stein dilation

Unit **Ising 3.3.7**; batch **042**; 2026-10-13 UTC. Mathematical authors: **root + audit033**. This is an author handoff for a complete new independent noncontributor review, not an acceptance or publication record. Original goal status: **OPEN**.

## 1. Frozen author object and exact review scope

The candidate is [work/quantitative-mixed-stein-dilation.md](../work/quantitative-mixed-stein-dilation.md), v1, **eight sections, QMS1–39 and every unnumbered proof and limitation**.

Its final author identity is **25,269 bytes / 408 LF / 0 CR / final LF**, Git blob **4c52db4d0328a0b4608342136e6eb64f93589ae4**, SHA-256 **d535533e26b2d097f18832bea4ae5dd7533027e71a724961a7a9379e1fabb76e**.

Audit033 actually read the entire saved final main object after the last substantive addition, then checked its complete byte/hash metadata. The independent clock obtained after that read and metadata was **2026-10-13 02:46:04 UTC**. The last addition was the exact bounded-primitive/convergence-equivalence consequence in §6; it is part of the frozen whole object.

The reviewer must read the whole main and this whole pre-handoff, verify the mathematical chain and needed primary or predecessor proofs by actual reading, and report a real complete-object decision. No capsule, inherited source reading or old ancestor vote substitutes for this new review. The author main remains frozen pending that review. A mandatory correction, if found, requires a new whole-object author read and whole-object review, not a fabricated extra vote.

## 2. Exact model and result offered

The model is the original critical, zero-field, nearest-neighbor free state on the full cubic lattice, with physical exponent coefficient \(\beta_c\) on each unordered edge. There is no H2, covariance scaling exponent, Gaussian tangent or density premise. The Gaussian probe is \(w_N(x)=e^{-|x|^2/(2N^2)}\), normalized by its actual variance \(V_N\), for **every real \(N\ge1\)**.

The actual dilation variable is \(R_N=\partial_{\log N}Y_N\), not a surrogate spectral energy. The rate-one single-site heat-bath force is \(T_N=\sum_xa_xD_x/d_N\), with the exact \(d_N=\nu\sum_xa_x^2=\nu A_N/V_N>0\). Finite coupling gives the explicit \(\nu\ge\operatorname{sech}^2(6\beta_c)>0\); no uniform lower bound for \(d_N\) is assumed.

The main new estimate is \(|\kappa_4(T_N,R_N,Y_N,Y_N)|\le C/N\), yielding \(|\dot B_N-4F_N|\le C/N\), where \(B_N=3-\mathbb EY_N^4\) and \(F_N=\mathbb E[(T_N-Y_N)R_N(Y_N^2-1)]\). It is equivalent to use the **joint** conditional force \(\mathbb E[T_N-Y_N\mid Y_N,R_N]\).

The exact mixed identity is
\[
\mathbb E[T_N R_N Y_N^2]
=\mathbb E[\Gamma_{r,N}Y_N^2]
 +2\mathbb E[\Gamma_{1,N}R_NY_N]
 -2\,\frac{\sum_xa_x^3r_x}{S_N}.
\]
Here \(\Gamma_{1,N}=\sum_xa_x^2b_x/d_N\), \(\Gamma_{r,N}=\sum_xa_xr_xb_x/d_N\), \(b_x=1-\sigma_xm_x\), and \(S_N=\sum_xa_x^2\). The exact contact is \(\mathbb E[T_NR_N]=h_N=\sum_xa_xr_x/S_N\). It is removed by the subtraction of \(1\) in \(Y_N^2-1\).

For all real \(M\ge N\ge1\), \(|B_M-B_N-4\int_N^M F_s\,ds/s|\le C(1/N-1/M)\). Since the exact remainder is absolutely integrable against \(dN/N\), the signed force primitive from a fixed \(N_0\) converges if and only if \(B_N\) converges. It is bounded; convergence and absolute integrability of that primitive's integrand are not proved.

## 3. Proof dependencies, with no hidden H2

The all-real-scale variance control is self-contained: the exact positive Poisson expansion implies \(\widehat w_{cN}\le c^3\widehat w_N\), hence \(V_{cN}\le c^6V_N\). Its differentiated form and real-space \(G\ge0\) give \(0\le k_N\le3\). Every alias term is retained. Thus \(|r_x|\le Cw_{\sqrt2N}(x)/\sqrt{V_N}\) and \(V_{\sqrt2N}/V_N\le8\) control the variance of the actual \(R_N\) and of its positive-coefficient majorant.

Finite GKS and the finite Lebowitz/current inequality, including reduced repeated labels, give \(\mathbb E Y_N^4\le3\) and \(\mathbb E[R_N^2Y_N^2]\le C\). All these bounds pass only finite physical spin moments through free-box exhaustion, and then pass absolutely summable source coefficients by deterministic tails. No signed-source Lee–Yang moment assertion or stronger DSS matrix theorem is required.

The only original-model infrared input is \(G(z)\le C(1+|z|)^{-1}\), ADC v4 (5.36)–(5.37). The H2-independent finite-current part of own LES033 gives two cross-pair factors for covariances of even monomials. Signed finite Walsh expansion and a finite overlapping-displacement bound therefore give \(|\operatorname{Cov}(b_x,b_y)|\le C(1+|x-y|)^{-2}\).

For a signed weight \(p\), split that kernel at real radius \(N\): the bound is \(C[N\|p\|_2^2+N^{-2}\|p\|_1^2]\). The actual normalized coefficient families are \(\alpha_x=e^{-q_x}/A_N\) and \(\eta_x=(q_x-k_N)e^{-q_x}/A_N\). Their \(\ell^1\) norms are uniformly bounded and squared \(\ell^2\) norms are \(O(N^{-3})\). This gives \(\|\Gamma_{1,N}-1\|_2+\|\Gamma_{r,N}-h_N\|_2\le C/N\).

In those identities **\(V_N\) cancels exactly against \(d_N\)**. The proof never replaces \(d_N\) by a constant, discards its smallness, or infers a relative variance bound from an infrared upper bound.

The exact two-point conditional evaluation of \(R_NY_N^2\) supplies the jump coefficient \(2\). Its residual size is \(O(V_N^{-1})\le O(N^{-3})\), using \(V_N\ge A_N\ge cN^3\). All limiting steps are at a fixed \(N\), with fixed positive \(\nu,V_N,d_N\); no uniform-in-\(N\) truncation or current-event limit is claimed.

## 4. Priorities and the narrow addition

All .3.2 source objects below are fixed at public commit **7ae1b559dda523210d29d6ce7c0ca5764bd082ad**. Their authority comes from their stated hypotheses and proofs, with every unit having equal standing.

The existing .3.2 [gaussian-law-flow-entropy-and-score.md](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/gaussian-law-flow-entropy-and-score.md), blob **543f20d59f014c964fbc96ef9c2c4fbc8fdf90af**, already pays the \(N^{-1}\) even-local averaging, scalar cubic DLR estimate, scalar projected-score control, and a fixed-noise entropy formula with a logarithmic-scale integrable error. Its canonical full object is **19,668 B / 420 LF / 0 CR / final LF**, SHA-256 **34f23c1a8e2a190c2031664fe823b49af0acd100be3ec6b614793c651691a16a**.

In particular, its (7.5) is \(\partial_t h_\varepsilon=j-k-\mathbb E\operatorname{Cov}(T,R\mid Y+\varepsilon G_0)+\rho_\varepsilon\), with \(\rho_\varepsilon\in L^1(dt)\). QMS7 concerns the **unsmoothed Binder derivative** and the **joint \((Y,R)\) force** tested against \(R(Y^2-1)\). It is a mixed extension of that earlier DLR method, not the first integrable-error or normalized-law-flow result.

The already existing exact Gaussian spectral/Laplace method and actual-dilation variance/contact analysis are in [gaussian-variance-spectral-coercivity.md](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/gaussian-variance-spectral-coercivity.md), blob **ce6428a42e71719f82be04bd3fba0740b01685df**. The short exact comparison in QMS10–15 is given in full here, with that methodological priority.

The finite repeated-label current formula and the already exact normalized Binder connection response are in [signed-cumulant-current-response.md](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/signed-cumulant-current-response.md), blob **fafd932a14bc0fdf3802e24edbad2d1cff3b8357**. Its Gaussian endpoint-spread obstruction is not resolved here.

The DSS signed-gradient and raw-defect contraction results are in [gaussian-law-flow-signed-energy.md](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/gaussian-law-flow-signed-energy.md), blob **166a24202325d6580486eb31d829461282b40e5d**. Those signs do not determine the normalized force in QMS39.

The older even-local rate also appears in [dlr-score-white-noise.md](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/dlr-score-white-noise.md), blob **3e7e16f890a3baf396425cba0a9539c63efc4f1d**. Earlier scalar/smoothing estimates are in [dlr-score-smoothed-projection.md](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/dlr-score-smoothed-projection.md), blob **6b1f10341aab768dc1a23f2adf4c945b11691f6e**. Their broader theorems are not premises.

Own [spectral-bridge.md](../work/spectral-bridge.md), blob **ffd6daaa22b018719a9f019021d060aeddb9902b**, supplies the previously paid instantaneous density and scalar jump identity. Own [local-even-spin-scale.md](../work/local-even-spin-scale.md), blob **eec59c26803bfac753bd80a2234a8b045ae8d83c**, supplies only its assumption-free LES13–18 finite-current/Walsh part; its H2 scaling claims are not used.

The external original-model infrared source is [ADC, arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), §5.3 (5.36)–(5.37), in its \(d>2,\beta\le\beta_c\) nearest-neighbor scope. No four-dimensional triviality conclusion is imported into three dimensions.

## 5. Actual author source scope, separated by actor

Audit033 actually read the **whole fixed entropy/score object**, ranges 1–220 and 221–420; the **whole fixed signed-current object**, ranges 1–220, 221–500 and 501–EOF; and the **whole fixed signed-energy object**, ranges 1–190 and 191–EOF. These reads preceded formation of this handoff and were not summaries of someone else's reads.

Audit033 had already actually read the full fixed variance/coercivity object and own spectral-bridge object during the preceding bounded screen. Its fresh QMS source reads were variance 1–190 and 280–EOF, SB 1–200 and 240–EOF, and own LES 1–221. The adopted finite-current/Walsh portions are all within those actually read ranges.

Audit033's white-noise and smoothed-projection priority checks were **only 1–180 of each**, and its score-structure check was **only 1–220**. These are not full-object audits. The old full entropy object independently contains the rates and scalar/entropy statements credited here. A local-DLR-amputation 1–180 check was exploratory and is not a QMS proof premise.

For ADC v4, the new targeted official HTML read included the actual (5.36)–(5.37) text at tool lines 874–879; the earlier actual official-source screen included 809–889. Prior current-source reading and the complete fixed current proof provide the finite physical convention. No fresh PDF pixels are claimed. The stronger DSS matrix theorem was inspected during the screen but is not needed for the conservative QMS18 proof.

Root separately reported an actual complete read of the fixed entropy/score object in ranges 1–200 and 201–420, then its canonical metadata and independent clock **2026-10-13 02:34:53 UTC**. This is root's own completed read. It does not make every ancestor, historical review, or author-acceptance session listed in that old manuscript's §9 a root read.

Root contributed the exact positive-Poisson all-real variance comparison and the bounded-primitive consequence; audit033 contributed the mixed DLR normalization/contact calculation and prepared the complete manuscript. Neither author's formation or full-object read is an independent review vote. No other actor's prospective 042 reading or acceptance is recorded here.

## 6. Questions the full independent review must resolve

Review QMS1–39 and all unnumbered proofs as one object: original physical coefficients and fixed free state; exact \(\nu>0\) and tiny \(d_N\); all-real positive-Poisson comparison and derivative interchange; fourth moments via finite physical spin inequalities; finite-source and infinite \(\ell^1\) passages; signed Walsh and overlapping contacts; genuine \(\ell^1\) control of \(\eta\); precise jump coefficient and \(h_N\) subtraction; mixed cumulant normalization; joint versus scalar projection; and the sharp integrated error.

The source and priority claims in §8 of the main are part of the review object. In particular, determine whether the old entropy (7.5) and QMS7 have been distinguished correctly, with every old \(N^{-1}\) rate and integral-error principle attributed rather than repackaged as new.

The exact Gaussian proof has no alias remainder. The older exponentially small heat-flow center-alias correction is explicitly not used as a premise. A review should not add it to the new error or silently replace the lattice Gaussian by its continuum leading term.

## 7. Unpaid claims and protocol boundary

Nothing here gives a sign, vanishing estimate, or absolute-integrability estimate for \(F_N\). Boundedness of its signed primitive does not prove convergence or bound total variation. The scalar force projection cannot replace the joint one without an additional argument. The microscopic force is not asserted to have uniformly bounded \(L^2\) norm.

This batch does not prove H2, positive non-Gaussian defect, all-mesh two-point shape or law uniqueness, pure-power normalization-amplitude stabilization, OS reconstruction or full Möbius covariance. The centered normalization drift and the macroscopic current/gradient comparisons remain unproved. It is a narrow quantitative side interface within the original model, not a drift-control breakthrough.

All mathematics was done by hand. No mathematical program, enumeration, simulation, CAS, numerical test or formal-proof checker was used. Text/byte/hash checks do not count as mathematical verification.

The complete independent review, author response to that review, report, commit and publication are **pending**. This pre-handoff does not assert any of them. If a later real author acceptance is appended, this original pre-handoff must remain an exact prefix and the added record must describe completed actions only.

## 8. Completed independent review and audit033 author acceptance

Peer032 delivered the sole new complete noncontributor review, [review-quantitative-mixed-stein-dilation.md](../work/review-quantitative-mixed-stein-dilation.md), covering the entire main's eight sections, QMS1–39 and every unnumbered proof, together with the original pre-handoff. Its verdict is **complete scoped PASS**, with no mandatory mathematical or source correction and no R1.

The frozen review is **21,952 B /186 LF /0 CR /final LF**, blob **e7cdc7408578accaab7d8cb32d6d5e2bf5b691d1**, SHA-256 **cb90efe01f3bb0cb20fb1a8e6a490d973ee56aaded96b33432a1af89298eef3a**. The reviewer reported actual saved-review reading in ranges 1–95 and 96–186, subsequent main/pre/review metadata verification, and independent clock **2026-10-13 03:04:28 UTC**. Its precise direct-source reading belongs to the reviewer and is recorded in the review's §2; it is not inherited by an author.

Audit033 then actually read that entire saved review in ranges **1–95 and 96–186**, covering all thirteen sections. After verifying all three frozen identities, audit033 obtained the separate clock **2026-10-13 03:05:15 UTC** and, as a mathematical author, **ACCEPTED the entire scoped PASS and every limitation without reservation**. There is no mathematical or source revision and no second independent vote.

In particular, the accepted result retains the original law, all-real-scale/full-alias proof, tiny positive denominator, finite physical current conventions, signed-weight cost, exact coefficient-two jump and \(h_N\) contact, unsmoothed joint projection, sharp integrated error and signed-primitive equivalence. Force sign, absolute integrability, Binder convergence/positivity, H2, full-mesh uniqueness and the original conformal-limit goal remain unpaid.

This append preserves the original **98 LF /13,744 B** pre-handoff exactly, with blob **2dbadfc534f6e3b905d21f0d45aaa1e3c304fa6b** and SHA-256 **a16946db30cf2fd11e904892760653a87fe8ac14bcbea49804adfb33c50ddc23**. Main and review remain unchanged. The other author's future review acceptance, this append's future readback, a report and publication are not pre-recorded here.

Root subsequently reported its own completed full review reading in ranges **1–100 and 101–186**, followed by exact main/pre/review metadata and independent clock **2026-10-13 03:05:31 UTC**. Root, as the other mathematical author, **ACCEPTED the entire scoped PASS without reservation**, with no mathematical/source R1 and no additional independent review vote. This records the now-completed author action; it does not claim that root has read the present append or any future report.
