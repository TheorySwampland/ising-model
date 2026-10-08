# Thermal-scale handoff

**Unit:** Ising 3.3.9. **Batch:** 05. **Author branch:** `thermal_scale`. **Read-only remote checkpoint:** `205d2deda8d003773817f2ba3f8a9941df5731fd`. The preceding own batch is `b017a91fb55bade5895bf707860e6ab020514851`.

The repository AGENTS and this unit's ENTRY, complete problem, and input README were read in full before research. AGENTS2 was not read. Other units remained read-only. This branch wrote only the new [thermal-scale manuscript](../work/thermal-scale.md), this handoff, and the subsequently assigned [conditional-zero review](review-zero-order-transfer.md). No old manuscript, checker, or remote branch was modified by this branch.

## Frozen result

The thermal manuscript is 25,959 bytes, SHA256 `192712da8707ab577a0678b07de2483dfd115b14bc0348a69c87216efd6e9c8a`, Git blob `34210a4a7908e7e5dfad04798e509d73ba1dbd36`.

Its actual original-model outputs are:

- For every fixed positive smooth compact source, every sufficiently large real \(N\), integer \(R\ge L_fN\), and \(0\le\beta\le\beta_c\), the same finite subcritical source variance satisfies
  \[
  1-v_{N,R}(\beta)/V_N(\beta_c)
  \le C_f\{N/R+(\beta_c-\beta)\chi_{\lceil N\rceil}R/N\}.
  \]
  The susceptibility in this formula is always the original critical zero-field quantity.
- Optimizing the auxiliary radius gives original infinite-state variance stability
  \(1-V_N(\beta)/V_N(\beta_c)\le C_f\sqrt{(\beta_c-\beta)\chi_{\lceil N\rceil}}\).
- The same thermal cost controls a common coupling of the full fields, with the original reference normalization \(\Gamma_N\), in the specified weighted negative Sobolev space. Its squared transport cost is \(O(\sqrt{s_N})\), where \(s_N=(\beta_c-\beta)\chi_{\lceil N\rceil}\). All fixed signed Schwartz mixed moments, joint entire MGFs, and actual fixed localized tilted responses transfer at rate \(O(s_N^{1/4})\).
- For one fixed positive source, the companion stop-loss modulus and explicit variance-rescaling correction improve compact entire stability to \(O_{f,T,\eta}(s_N^{1/2-\eta})\) for every fixed \(T\) and \(0<\eta<1/2\). The imaginary-field error remains the sharper exact \(t^2d\), and the fourth error is the previous \(\Psi(d)\).
- At the same positive field in the same finite box, the actual magnetic response difference is at most \(C_ft s_NR/N\), and the actual log-MGF difference at most \(C_ft^2s_NR/N\), with the original critical variance held fixed. These finite bounds hold for every \(t\ge0\).

The scalar temperature window immediately includes the simpler sufficient schedule \((\beta_c-\beta(N))N^2\to0\), using the already adopted infrared upper bound \(\chi_n\le Cn^2\). This is only a sufficient window; the manuscript neither identifies a thermal exponent nor establishes a relation to the correlation-length crossover scale.

## Development and bounded failure record

The initial estimate used the covariance operator norm in \(\Lambda_R\), giving a thermal cost of order \(s_N(R/N)^2\). Combined with the outer-boundary cost, that would give a \(s_N^{1/3}\) variance modulus. The direct convolution estimate improved this before the manuscript was frozen:
\[
 F_N(u)\le C_f\chi_n(1+|u|_\infty/N)^{-1},
 \qquad\sum_{u\in\Lambda_R}F_N(u)^2\le C_fN^2R\chi_n^2.
\]
It uses the previously proved pointwise sliding bound, divides near and far source regions explicitly, and gains one power of the outer radius. The resulting variance modulus is \(\sqrt{s_N}\).

The full-field extension required a separate check because its integrable envelope has a support increasing with \(R\). The proof uses the full envelope \(\rho(x/N)\), partitions its convolution into a region near the original source, a region near the evaluation point, and a remote tail, and obtains the same square-sum bound with constants independent of \(R/N\). It then applies the already proved maximal-envelope coloring simultaneously to every Fourier source. The scalar size-biased coloring is a different construction and is not presented as a simultaneous coupling for all probes.

The previous microscopic edge contraction, joint concavity on forests, and infinite-tree intercept calculation were read in [magnetic-amplitude.md](../work/magnetic-amplitude.md). The real-response and magnetic-scale notes were also read. No attempt was made to turn an unproved cycle-graph Loewner order, a local edge contraction, or the supercritical regular-tree response into a macroscopic cubic amplitude.

No finite nonlinear certificate was produced inside the new temperature window. In particular, a many-correlation-length subcritical CLT cannot be used here without proving its scale assumptions compatible with \(s_N\to0\). The window alone does not close non-Gaussianity.

## Peer intake

Both following peer files were fetched and read completely at the stated remote checkpoint:

| Peer file in Ising 3.3.6 | Git blob | Checked scope and use |
| --- | --- | --- |
| `work/batch10-positive-thermal-response.md` | `9af2d51fcf03324db18a28ecdb36c0e1baaeecbf` | PT1–PT26 were read. The derivative in PT3 is under the rank-one source-square tilt \(e^{\lambda X^2}\). The trace term and connected spectator obstruction concern that tensor upper bound, not the bulk \(\beta\) derivative proved here. No PT theorem is a premise of TS1–TS33. This was a complete read with a scope check, not a new complete review of all its inherited six-point inputs. |
| `work/batch10-logistic-source-covariance.md` | `0edc05aa54b570630add700f08c48fe1f7fea372` | LC1–LC25 were read, including the original-source dominance proof, run-reward argument, and distinction from the weak linear logistic channel. No LC estimate is adopted as a diffuse-source amplitude. The failure of LC4 and LC9 for the present smooth \(w_N\) is checked directly from \(\max w_N^2=O_f(1)\), \(\sum w_N^2\ge c_fN^3\), and the doubled-coupling variance's nonnegative diagonal lower bound. |

The pre-existing critical MMS/sliding, reflection, and positive-source moment bounds are adopted from this unit's already reviewed boundary and whole-field notes with their exact model and endpoint hypotheses. The complete whole-field note was read. The thermal proof does not assume the known dimension-dependent magnetic upper theorem of Aizenman–Fernández outside its proved range. No new full primary-source review of that old theorem was performed in this branch.

## Stop-loss source and cooperative check

The complete companion [complement-response.md](../work/complement-response.md) was read at SHA256 `eae1d95f529de71a19ff4b379f0ea54897ba52d3d41b2d5132c553b9f6cbdd5f`. The adopted part for this branch is its Section 5, CR23–CR28. The current-deletion and Aizenman–Fernández component result in its other sections are not assumptions of the thermal proof.

The thermal and complement branches independently reached the same call-function approach before exchanging formulas. The thermal branch initially used a different cutoff and subsequently sent the explicit own-variance Taylor correction. Root assigned the general proof to the complement manuscript. The following is therefore a complete reconstruction and **cooperative constant check**, not an additional uninvolved review vote:

1. The ordered finite FK graphs and source-mass-biased colors preserve both original Ising laws and give \(E[U\mid Z]=Z\). Under the common \(S\ge v_+\), both the squared coupling cost and the variance difference are \(d=(v_+-v_-)/S\).
2. Conditional Jensen gives nonnegative call difference \(c\). Centered spin symmetry makes it even, its total integral is \(d/2\), and the stronger law's Gaussian exponential proxy yields \(c(x)\le x^{-1}e^{-x^2/2}\) for \(x>0\).
3. The distributional identity \(c''=\mathcal L(U)-\mathcal L(Z)\) has no boundary terms for the bounded finite laws. It gives \(\Delta L(z)=z^2\int e^{zx}c(x)dx\), including \(z=0\).
4. With \(s=|\operatorname{Re}z|\), \(R=\sqrt{2\log(2/d)}\), and \(A=s+R\), the central integral is at most \(d e^{s^2+sR}/2\). The tail is at most \(d e^{s^2/2}/[R(s+R)]\). Since \(R^2\ge2\log2>1\), constant two in CR26 is valid. At \(d=0\), the martingale has zero squared increment; on the imaginary axis the exact constant is \(t^2d/2\).
5. Under separate normalization, positive-source Wick domination and \(1-q^k\le k(1-q)\) give CR27's \(d|z|^2e^{|z|^2/2}/2\). Adding it to CR26 yields CR28's disk constant \(5/2\), exactly the formula used in TS29.
6. For the fixed compact source, finite outer-volume mgfs and variances converge before any source scale changes. The common critical normalization dominates the finite stronger variance. Thus the formula passes to the original infinite-source marginal used in TS27; the source itself still has finite lattice support at each fixed \(N\).

The expression \(d\exp[T\sqrt{2\log(2/d)}]\) need not be increasing over the entire interval \((0,1]\). Neither TS29 nor TS32 replaces its actual \(d\) by an arbitrary larger budget. The asymptotic substitution after TS4 uses, for each \(\varepsilon>0\),
\[
 d\exp[T\sqrt{2\log(2/d)}]
 \le C_{T,\varepsilon}d^{1-\varepsilon}.
\]
Taking \(\varepsilon=2\eta\) and \(d\le C_f\sqrt{s_N}\) proves the stated \(s_N^{1/2-\eta}\) rate. This resolves the nonmonotonicity issue without an implicit all-interval substitution.

## Review and verification

Root read the complete 25,965-byte development freeze, SHA256 `c11a5782fd3d3aa96c0acfd2d437419106b3ae5a68ade31443ca25c2d34e71b7`, independently as a nonauthor of the thermal proof. The scalar scale budget, real-field interpolation, whole-field extension, normalization correction, and final scope passed its mathematical check. The requested correction was only to simplify the two squared-norm superscripts in TS17 to `^2`; the final manuscript above differs from that freeze by those two typography changes. The companion's common-scale stop-loss formula was then checked in full as recorded above. Root's final batch review should record its actual complete adoption scope.

The branch additionally reviewed root's conditional first-zero manuscript. [review-zero-order-transfer.md](review-zero-order-transfer.md) gives the independent PASS for ZO3–ZO6, fixed-source exhaustion, and the direct CJN weighted-source/dependency check. It does not adopt raw first-zero coupling order or repeat the existing primary auxiliary counterexample.

No numerical test, graph scan, or Monte Carlo calculation was used. Existing tests were not rerun. The `uv run` commands in this branch computed only file hashes and byte counts for the handoff; they are not presented as mathematical evidence.
