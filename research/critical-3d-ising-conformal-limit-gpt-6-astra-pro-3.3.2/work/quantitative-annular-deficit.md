# Quantitative exterior source response and the complete odd annular deficit

Research date: 2026-10-06 UTC. Independent unit 3.3.2, batch 16, interaction branch. This is a supplement to the frozen quantitative-current-mixing review. It checks the precise interface to the previous batch's actual exterior-current modulus and uses the new original-current outer cut to quantify the previously retained source tail in the peer quadratic comparison. Every source normalizer and the original complete-odd weighting remain in place. No repository or previously frozen file was changed.

The resulting exterior modulus is at most \(C_\nu/\log S\) for near roots in a window of radius \(S^\nu\), for every fixed \(0\le\nu<1/10\). This gives an inverse-logarithmic bound on the actual complete-odd far-source annular deficit. The bound does not establish absolute integrability in logarithmic scale or the signed source-position primitive in RP20.

## 1. The exact record and quantifiers

All currents below are the specified critical nearest-neighbor free currents on \(\mathbb Z^3\). Write \(\mu_{ab}\) for the single current with source set \(\{a\}\triangle\{b\}\), normalized by \(G(a,b)=\langle\sigma_a\sigma_b\rangle\). Let
\[
 \mathcal E_S=\mathbb E\setminus E(\Lambda_S),\qquad
 \mathfrak m_h(S)=
 \sup_{\substack{x,x'\in\Lambda_h\\p\notin\Lambda_S}}
 \big\|\mu_{xp}|_{\mathcal E_S}-\mu_{x'p}|_{\mathcal E_S}\big\|_{\rm TV}.
 \tag{QA1}
\]
The total-variation convention is \(\sup_{0\le F\le1}|\mu(F)-\nu(F)|\). The record contains every integer edge count, including edges crossing the boundary of \(\Lambda_S\). The far endpoint \(p\) is fixed when comparing the two laws; the supremum is then over all its permitted positions. This is exactly OA17, after translating the common near-root window. It is also the modulus denoted by the two-radius notation in RA16 and the peer quadratic theorem. It is not a parity projection, an endpoint-conditioned current, or a law selected by a surplus weight.

The IP8 supplement to the frozen PM review first gives an independent direct interface. PM's exterior record \(O_N\) contains every edge with both endpoints outside \(\Lambda_N\). For an integer \(S\ge2\), nearest-neighbor geometry gives
\[
 \mathcal E_S\subseteq O_{S-1}.
 \tag{QA2}
\]
Indeed an edge not internal to \(\Lambda_S\) has one endpoint of maximum norm at least \(S+1\); its other endpoint has norm at least \(S\). Both lie outside \(\Lambda_{S-1}\). Also \(p\notin\Lambda_S\) implies \(p\notin\Lambda_{S-1}\). Applying IP8 with its outer radius \(N=S-1\), one original sourced color, and no additional original color, then projecting onto \(\mathcal E_S\), gives
\[
 \mathfrak m_h(S)
 \le 2e(h,m,M,S-1)+C h/m,
 \quad
 e=C\left[K^{-1/2}+\frac{(1+h)^2}{m}+\frac{M^3}{S-1}\right],
 \tag{QA3}
\]
under the actual PM20 hierarchy and its \(K\) separated regular radii. All source and window suprema in (QA1) are allowed by that result. In particular
\[
 h\le(S-1)^{1/600}
 \quad\Longrightarrow\quad
 \mathfrak m_h(S)\le C/\sqrt{\log(S-1)}
 \tag{QA4}
\]
on a sufficiently large tail. Here the normalized intermediate-source weights lose their \(G(x,p)^{-1}\) factor exactly, and the remaining relative change is \(O(h/m)\). No comparison of a macroscopic sequence of near-root moves is taken. Equations (QA2)–(QA4) verify the record and quantifier interface directly; the next step improves the rate by a different already proved quadratic comparison.

## 2. The original sourced component tail, with its denominator retained

The quadratic theorem uses
\[
 g_*(H)=\min_{\substack{a,b\in\Lambda_H\\a\ne b}}G(a,b),\qquad
 \rho_H(S)=\max_{\substack{a,b\in\Lambda_H\\a\ne b}}
 \mu_{ab}(C_a\not\subset\Lambda_S).
 \tag{QA5}
\]
Here \(C_a\) is the component of the original single \(ab\)-current. In particular, it is a sourced component whose connection from \(a\) to \(b\) is forced; it is not treated as a vacuum component.

Suppose \(S\ge C_0H\), with \(C_0\) larger than the constant required in PM13. Since both sources lie inside \(\Lambda_H\subset\Lambda_{2H}\), a path from \(a\) out of \(\Lambda_S\) contains a crossing of \(\operatorname{Ann}(2H,S)\). PM13 applies to the actual \(ab\)-current with inner radius \(2H\), uniformly in both source positions. Thus, for integer \(H\ge1\),
\[
 \boxed{\rho_H(S)\le C H^3/S.}
 \tag{QA6}
\]
For completeness, the PM input retains the pair partition throughout. A crossing has a witness \(v\in\partial\Lambda_{2H}\). Reflection through an outer face and the arbitrary-source folded switch give, after summing the six faces,
\[
 \mu_{ab}(\operatorname{Ann}(2H,S)\text{ crossed})
 \le\frac C S\left[
 H^2+\frac{\sum_{v\in\partial\Lambda_{2H}}(G(a,v)+G(b,v))}{G(a,b)}
 \right].
 \tag{QA7}
\]
The surface sum is \(O(H)\), uniformly for both centers in \(\Lambda_H\), by the critical bound \(G(z)\le C(1+|z|)^{-1}\). The critical lower bound \(G(a,b)\ge c(1+|a-b|)^{-2}\ge c'H^{-2}\) then gives (QA6). These are exactly the actual-model bounds used in PM4 and PM12–13. There is one pair-source denominator in (QA7); it has been bounded, not canceled.

Consequently
\[
 \boxed{\frac{\rho_H(S)}{g_*(H)}\le C H^5/S.}
 \tag{QA8}
\]
The additional \(g_*^{-1}\) is the coefficient of the quadratic exterior comparison. It is retained in (QA8). This replaces the older FK or squared-susceptibility upper budgets in RA17–19; no FK-current equality or reversal of an infrared or Hardy bound is used.

Both the rooted first exit at fixed \(S\) and its witnessing annular crossing can be checked in a fixed finite set of edge coordinates. PM's reflection proof uses a separately symmetric finite exhaustion for each face and then the common prescribed critical law. We apply (QA6) in that law. There is no assertion of a domain-uniform arm bound on an arbitrary finite graph and no simultaneous symmetry about all separated face planes.

## 3. The quadratic theorem really allows growing near windows

The full peer author proof of the quadratic comparison was read independently in this continuation. Its record convention is already \(\mathcal E_S\), so no radius correction is needed for its theorem. For
\[
 m\ge6h,\qquad H\ge2m,\qquad S\ge C_1H,
 \tag{QA9}
\]
and \(L_q\) regular radii between \(m\) and \(H/2\), separated by the fixed factor needed for regularity, it proves
\[
 \mathfrak m_h(S)
 \le C\left[\frac{h}{m}+\frac1{L_q}+\frac{\rho_H(S)}{g_*(H)}\right].
 \tag{QA10}
\]
The symbol \(L_q\) distinguishes this internal comparison scale count from the later annuli in the odd-source estimator.

The relevant proof mechanisms and their precise costs were reconstructed as follows. Condition on the retained first current and on a component record avoiding its root. Adding a pair to the other current changes that record by \(G_{xz}^{\Gamma\setminus T}/G_{xz}^{\Gamma}\le1\); records containing only one new source have zero augmented weight and contribute their full nonnegative loss. This gives a nonnegative insertion gain for every bounded retained-color test. The complete two-stage exterior strand switch transfers that test between colors and retains both source partitions. For the mean-one annular variable \(U\), the signed correction \(2U-U^2\) has replacement error bounded by \(E(U-1)^2\), giving \(C/L_q\). The same-annulus term, including repeated markers, is bounded using the two-hit diagram and \(\chi_{4R}\); the ordered gain is summed using decay in the selected-scale rank. In the normalized ordered-chain weights the factor \(G(x',p)/G(x,p)\) is common to every index and cancels upon normalization. The first switching error still has the factor \(\max_k|\mathcal A_k|/A_x(k)\le C/g_*(H)\), which accounts for the retained denominator in (QA10).

All these switch and moment identities are finite-graph statements. The critical proof keeps the infinite-volume marker sets fixed, uses each finite graph's own positive source partitions, bounds its moments by finite spin diagrams, and passes those coefficients and fixed-window single-current tails. It first tests finitely many exterior counts and then exhausts the exterior sigma-algebra. It does not infer a finite-volume exterior-TV limsup from local convergence. This is the proof scope used here, rather than the status label of the older review.

For each fixed regularity parameter \(\gamma>2\), the critical three-dimensional abundance result gives
\[
 H/2\ge m^\gamma
 \quad\Longrightarrow\quad
 L_q\ge c_\gamma\log(H/m)
 \tag{QA11}
\]
on a tail, after fixed-factor thinning. This is the Panis regular-scale theorem whose critical proof and primary hypotheses were reconstructed in PM §3. In particular it is available in \(d=3\), at exactly \(\beta_c\), with constants independent of the near and far source positions.

Combining (QA8), (QA10), and (QA11) yields the quantitative intermediate-scale bound
\[
 \boxed{\mathfrak m_h(S)
 \le C_\gamma\left[
 \frac{h}{m}+\frac1{\log(H/m)}+\frac{H^5}{S}\right].}
 \tag{QA12}
\]
This proves the direct substitution proposed by the root investigator, including the original source tail and every regular-scale restriction.

Fix \(0\le\nu<1/10\). Choose constants
\[
 \nu<b<a/2<1/10,\qquad 2<\gamma<a/b,
 \quad m=\lceil S^b\rceil,\quad H=\lfloor S^a\rfloor.
 \tag{QA13}
\]
For all sufficiently large \(S\), depending on these fixed exponents, (QA9) and (QA11) hold for every integer \(1\le h\le S^\nu\). The three terms in (QA12) are at most a constant times
\[
 S^{\nu-b}+\frac1{\log S}+S^{5a-1}.
\]
The two power terms are eventually bounded by \(C_\nu/\log S\). Therefore
\[
 \boxed{\text{For every fixed }0\le\nu<1/10,\quad
 \mathfrak m_h(S)\le \frac{C_\nu}{\log S}
 \quad(1\le h\le S^\nu,\ S\ge S_\nu).}
 \tag{QA14}
\]
The constants \(C_\nu,S_\nu\) may depend on the chosen exponent gap and the critical model. No uniformity as \(\nu\uparrow1/10\) or endpoint \(\nu=1/10\) is asserted. Fixed larger near windows are included by choosing any positive \(\nu<1/10\) and then taking a sufficiently large \(S\).

## 4. Substitution into the complete odd source-order law

The following objects are exactly those in OA15–24. The Gaussian test \(f_N\ge0\) has variance one. For \(0<z\le Z\), the original complete-odd probability is
\[
 q_{N,u}^z(r,P)
 =\frac{z^r}{r!H_{N,u}(z)}
   \prod_{i=1}^r f_N(p_i)\,
   g_{\{u\}\triangle A(P)},\qquad
 H_{N,u}(z)=\langle\sigma_u\sinh(zf_N\cdot\sigma)\rangle,
 \tag{QA15}
\]
where \(r\ge1\) is odd and \(A(P)\) is the occurrence-parity set of the ordered list \(P\). Repeated source positions are included. Restrict to the event that all ports lie outside \(u+\Lambda_D\), without renormalizing by that event's probability. The original denominator remains \(H_{N,u}(z)\). The comparison observation radius \(S\) used above is separate from the Gaussian source scale \(N\) in this formula.

For the deterministic annuli \(\mathcal A_j=u+(\Lambda_{2R_j}\setminus\Lambda_{R_j})\), write
\[
 w_j=\frac{2(L-j)}{L^2},\qquad 1\le j<L,\qquad
 R_{j+1}\ge C_{\rm sep}R_j,\qquad R_L\le M/2.
\]
The actual deficit \(\overline{\mathcal D}_{N,u}^z(D)\) is the \(q_{N,u}^z\)-average, on that far event, of the weighted positive parts
\(\sum_{j<L}w_j(d_j(P)-1)_+\), where \(d_j(P)\) is the reciprocal of the annular average of the original odd-source spin ratio, as in OA18–23. The positive part is taken before the source average. No reciprocal-of-an-average replacement is made.

OA24, valid with the original \(H\) and all odd orders, says that for \(2R_j<s_j\le D/2\), fixed \(0<\kappa<1/3\), and the stated small gradient error,
\[
 \overline{\mathcal D}_{N,u}^z(D)
 \le C_{Z,\kappa}\sum_{j<L}w_j
 \left[\mathfrak m_{2R_j}(s_j)+\eta_j
 +(1+s_j)^2(D-s_j)^{-\kappa}\right],
 \quad \eta_j\le C_\kappa R_jD^{-\kappa}.
 \tag{QA16}
\]
Its source-degree majorant is justified by the exact pairing bounds for the complete law: its required third moment is uniformly finite. Thus (QA16) has no finite source-order truncation, no Binder denominator, and no conditioning on a particular component partition.

Apply (QA14) whenever
\[
 2R_j\le s_j^\nu,\qquad s_j\ge S_\nu,
 \quad 0<\nu<1/10.
 \tag{QA17}
\]
The result is the fully quantitative retained estimate
\[
 \boxed{\overline{\mathcal D}_{N,u}^z(D)
 \le C_{Z,\kappa,\nu}\sum_{j<L}w_j
 \left[\frac1{\log s_j}+R_jD^{-\kappa}
 +(1+s_j)^2(D-s_j)^{-\kappa}\right].}
 \tag{QA18}
\]
Every modulus here concerns exactly the original moved pair current used in the odd-source mixture. The unchanged independent many-source spectator can be added by a Markov kernel; total variation contracts under that addition. No forced sourced-root arm is estimated by a vacuum arm. The finite-source/current limits underlying OA24 have already been taken in the order stated in that theorem before its full Taylor majorant; (QA18) is then a bound in the actual infinite-volume laws.

With a single common buffer radius \(s_j=s\), \(2R_L\le s^\nu\), and \(s\le D/2\), (QA18) becomes
\[
 \boxed{\overline{\mathcal D}_{N,u}^z(D)
 \le C_{Z,\kappa,\nu}\left[
 \frac1{\log s}+\frac{M D^{-\kappa}}{L^2}
 +(1+s)^2(D-s)^{-\kappa}\right].}
 \tag{QA19}
\]
Here \(\sum_{j<L}w_j=(L-1)/L\le1\), and geometric separation gives \(\sum_{j<L}w_jR_j\le CM/L^2\). The buffer-area term pays the common area with order-one total weight; it has no \(L^{-2}\) factor. This distinction is essential when replacing the old proportional buffers by larger ones.

## 5. A nondegenerate simultaneous choice and its precise limit

Take the fixed exponents suggested by the root investigator:
\[
 \kappa=\frac14,\qquad \nu=\frac1{12},\qquad
 s=\lceil D^{1/16}\rceil,\qquad
 R_L\le D^{1/256},\qquad M=2D^{1/256}.
 \tag{QA20}
\]
The strict exponent inequality \(1/256<1/192=(1/16)(1/12)\) ensures \(2R_L\le s^\nu\) for all sufficiently large \(D\). Also \(s\le D/2\), all buffers avoid the far sources, and the gradient smallness condition holds. Integer and dyadic rounding changes only fixed constants.

These choices permit many genuine annuli. For example, use regular radii in 
\([D^{1/1024},D^{1/256}]\), thinned by the required fixed multiplicative factor. The regularity parameter \(\gamma=3>2\) is allowed because \(D^{1/256}/(D^{1/1024})^3\to\infty\). Hence \(L\asymp\log D\) is possible. This meets the additional regular-annulus hypotheses if (QA19) is inserted into the native annular estimator; it does not rely on taking a vacuous single-annulus deficit.

Equation (QA19) yields, uniformly in the original Gaussian scale \(N\), center \(u\), and \(0<z\le Z\),
\[
 \boxed{\overline{\mathcal D}_{N,u}^z(D)
 \le C_Z\left[
 \frac1{\log D}+D^{-1/8}+
 \frac{D^{-63/256}}{L^2}\right]
 =O_Z((\log D)^{-1}).}
 \tag{QA21}
\]
This is a quantitative bound for the original far-event contribution with every odd source order summed. It does not include the complementary near-source event, whose cost is still to be treated by the original decomposition in any application.

The displayed majorant is not integrable against \(dD/D\): its inverse-logarithmic term gives \(\int^\infty dD/(D\log D)=\infty\). A useful source-distance choice \(D=N^\delta\), with any fixed positive \(\delta\), transfers that same issue to \(dN/N\). Merely changing the comparison powers does not remove it. The available number \(L_q\) of separated dyadic comparison scales is at most \(C\log s_j\le C\log D\), and its positive \(C/L_q\) contribution remains in (QA10). For a nontrivial family \(L\ge2\), the annular weights have total mass at least \(1/2\). Thus these estimates do not furnish an absolutely integrable quantitative budget by optimizing the displayed radii.

This is a limitation of the established upper bounds. It is not a lower bound on the true deficit and does not exclude a convergent signed primitive, extra cancellation, or a sharper argument. In particular no conclusion about the sign or integrability of the original macroscopic source-position covariance follows. The fixed pure-power amplitude, all-real-mesh limit, and complete non-Gaussian conformal-field target remain open.

## 6. Sources, complete reading, and collaboration

The source identities are recorded in the companion JSON ledger. The following complete documents were read, not merely searched for their conclusion:

| Source | Adopted scope |
|---|---|
| Own `work/complete-odd-annular-bound.md`, 329 lines | Complete OA1–25 proof, occurrence multiplicities, source-order majorants, far-event normalization, crossing-edge modulus, gradient/buffer costs, and finite-source passage. |
| Own `work/review-annular-annealed-input.md`, 341 lines | Complete review, including RA16's exact tail and denominator, actual exterior convention, all buffer hierarchy restrictions, and declared underlying source scopes. |
| Peer `work/quadratic-annular-source-comparison.md`, 522 lines, blob `69250e88477e475c0659aa22615b92fb5910a8e0` | Complete author proof reconstructed independently, §§1–8 and all 44 displayed equations; especially retained-color gain, the two switches, diagonal moment, selected-rank decay, chain normalization, denominator, regular hierarchy, and fixed-parameter limiting proof. |
| Frozen PM, 413 lines, SHA256 `16f5264942b8601483867e43b642baf0a625faf605345ffb7b29898eda179c6b` | Previously completed full independent read/reconstruction; PM4 and PM7–14's original-current arm proof and PM §3's actual critical regular-scale abundance are the additional inputs used here. |
| Frozen PM+NI review, 262 lines, SHA256 `308b8f61144880261a9c47bd7d98925979400aa2b54e44cbde70a1ee4f02ab8b` | IP8 is the already proved full exterior near-source response; its exact record interface is checked in §1. NI adds no premise to this supplement. |

The underlying primary scopes previously checked for PM and its review are [Panis, arXiv:2406.15243v1, §5](https://arxiv.org/html/2406.15243v1#S5), and [Aizenman–Duminil-Copin, arXiv:1912.07973v4, Proposition 6.6 and Appendix A.1–A.2](https://arxiv.org/html/1912.07973v4). Their exact full read ranges and actual finite-diagram hypotheses are retained in the frozen PM+NI review ledger. No new primary paper or whole-paper reading claim is made in this supplement. The adaptive bridge and all-odd source bookkeeping are the existing OA inputs, with their prior source scope preserved; no independent full reread of every historically referenced bridge source is claimed here.

The root investigator suggested the quantitative \(H^5/S\) substitution, requested the comparison to OA17 and the retained annular deficit, and proposed the exponents in (QA20). This author independently reread the original quadratic proof, checked its hierarchy and denominators, and obtained (QA14) and (QA18)–(QA21). These discussions are part of the provenance. All other units and frozen drafts were treated as read-only, equal-status sources. No mathematical program, enumeration, simulation, or numerical extrapolation was run; byte hashes only identify the sources and this supplement.
