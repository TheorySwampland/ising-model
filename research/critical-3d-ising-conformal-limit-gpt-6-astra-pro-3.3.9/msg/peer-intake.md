# Peer intake at the concurrent main revision

Reviewer: `real_response`. Date: 2026-10-09, Asia/Shanghai. Repository: `TheorySwampland/ising-model`. All three complete files were read through GitHub at the fixed commit **`3af321246c5c24f3961748deda8c5d8b2675df69`**. No peer file was modified and no numerical calibration was repeated.

## Pinned source

Paths below are relative to `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/`.

| Path | Actual Git blob SHA |
| --- | --- |
| `work/soft-source-information-boundary.md` | `0514a8b553a61b32b3723e718901708e0bb1d594` |
| `work/physical-even-mode-calibration.md` | `3648dd4bd5ceda04dff07c1b4140681960e088a6` |
| `work/query-bridge.md` | `a80f73033dfcb39047a21e33364d5980e2d33ef0` |

## Intake decision

**None of these results supplies Ising 3.3.9's missing uniform real-field upper response, ordinary plus-boundary magnetization amplitude, or matching scaled-pressure upper amplitude.** They provide a useful successor interface and precise obstructions to shortcuts in that interface. They do not close a hypothesis of the present mesoscopic saturation theorem.

The source and boundary distinction is essential. The physical densities in unit 3.3.6 are

\[
f=\frac2C E(P^2\mid\eta),\qquad
g=\frac2C E(Q^2\mid\eta),\qquad
P=(X+Y)/2,\quad Q=(X-Y)/2,
\]

for two original replicas and their overlap allocation. In a finite free graph, the conditional color systems have coupling \(2\beta\) and free boundaries on their random induced color domains. This “plus color” is not the ordinary plus-spin boundary condition defining this unit's \(b_R\) at coupling \(\beta_c\). Nor is the likelihood density f the exponential magnetic tilt \(e^{hM}/E e^{hM}\). No comparison identifying these different responses is proved in the inspected work.

## Abstract soft-source obstruction

The first note constructs independent fair coordinate blocks, \(n=2^k\), with f counting all-plus blocks and g counting all-minus blocks. Direct independence gives

\[
Ef=Eg=1,\quad
\delta=1-E(fg)=1/n,\quad
\operatorname{Var}f=1-1/n.
\]

The complete proof was checked: factorial moments of \(\operatorname{Bin}(n,1/n)\) are bounded by one, the set-partition-to-matching injection bounds every moment by \((2m-1)!!\), and the entropy lower bound follows from the event \(f=0\), whose baseline mass is at least \(1/4\). The Bernoulli entropy series gives the stated constant self-bias bounds. Conditional association is preserved because every legal history leaves the unqueried product coordinates independent.

This is an actual obstruction to deriving a positive mutual-response budget from symmetry, conditional association, all the displayed moment upper bounds, and bounded positive self-information alone. The density f is an indicator count, not a conditional Ising quadratic source. It therefore does not refute an additional inequality using the physical pair-Ising structure. It supplies a failure record, not an upper field-response estimate.

## Physical free-chain calibration

The second note is a genuine zero-field pair-Ising calculation on a **free finite path**, with fixed \(t=\tanh J\in(0,1)\). Its proof was independently reconstructed without running the checker.

For the actual replica overlap, \(I_i=\mathbf1_{\{q_iq_{i+1}=+1\}}\) are independent with \(p=(1+t^2)/2\), while the conditional within-run coupling has \(a=\tanh(2J)=2t/(1+t^2)\), so \(pa=t\). The stated run expansion of \(C_Nm_N\) follows directly by summing the two conditional color variances. The recursion \(B_i=aI_i(1+B_{i+1})\) gives

\[
\operatorname{Var}(B_i)=\frac{t^2}{(1-t)^2},\qquad
\operatorname{Cov}(B_i,B_{i+h})=t^h\operatorname{Var}(B_i).
\]

The deterministic endpoint truncation contributes only \(o_t(N)\) to the variance asymptotic, as the manuscript correctly states. It does not justify a uniform \(O_t(1)\) variance error. The free transfer matrix independently gives the required original fourth cumulant. Consequently

\[
\frac{\operatorname{Var}(f_N)}{\delta_N}
\longrightarrow
\frac{1+4t+9t^2}{1+4t+t^2},
\qquad
\delta_N=\frac{3C_N^2-E X_N^4}{2C_N^2}.
\]

The exact physical identity used here is \(\operatorname{Var}f=\delta+2\operatorname{Var}((f+g)/2)\). It follows from color symmetry, orthogonality of its even and odd parts, and \(E(fg)=1-\delta\), with the original normalization preserved.

Thus a constant valid in \(\operatorname{Var}f\le K\delta\) for **every** finite free ferromagnet and nonnegative source must satisfy \(K\ge7/3\); K equal to two is false in that class. The order is \(N\to\infty\) at fixed t, followed by \(t\uparrow1\). Both the even-mode variance and \(\delta_N\) still vanish like \(1/N\). The graph omits the surrounding cubic edges and the sharp-constant argument varies J. This is not a counterexample in the full critical three-dimensional state and yields no positive critical amplitude.

## Query bridge and remaining interface

The query note was read in full, including its finite normalization, entropy proof, even-mode subtraction, one/two-query identities, and claimed infinite-state extension. The finite physical identities relevant to the chain calibration were rederived directly:

\[
E(P^2Q^2)=\frac{E X^4-C^2}{8},\qquad
E(fg)=1-\delta,
\]

\[
\delta=E\left(\frac{f-g}{2}\right)^2
-\operatorname{Var}\left(\frac{f+g}{2}\right).
\]

Conditional Jensen and ordinary even-moment domination indeed give information **ceilings**, including \(D(f\mu\Vert\mu)\le\log3\). They do not lower-bound the simultaneous query response. The displayed one- and two-query lower certificates retain their original variance denominator, and the two-query expression contains the explicit common even-mode subtraction. There is no valid permission to sum their empty-history values over many sites.

The full infinite-allocation factorization in the note additionally uses the frozen Defect unit's colored-cluster nonpercolation result, after a finite FK boundary coupling and the correct order of local limits. This intake read that dependency and the complete proposed extension; it did not independently reopen the frozen nonpercolation proof, and does not adopt that entire extension as a newly independently sourced theorem. The finite calibration and the absence of an amplitude estimate already suffice for the present intake decision.

The useful successor question is a quantitative estimate on the physical common even fluctuation, or a same-query overlap lower bound, in the actual critical law. Neither a uniform upper estimate of \(b_R\), nor a bound on this unit's finite positive-boundary response \(U(h)\), is among the proved statements. Keep the peer work as an information-route interface and a checked constraint on proposed universal constants; do not substitute it for the still-visible boundary or pressure input of Ising 3.3.9.
