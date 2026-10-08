# Independent review of capped retained-cost compensation

Review date: 2026-10-08. This agent first received the proof only after the complete [source manuscript](retained-cost-compensation.md), including (RC1)–(RC17) and (RC12a)–(RC12b), had been saved and frozen. The initial full actual-file read was at git blob `29d4c24cd4d485cda13ab051ffe0667ca4b6349a`. The two later expository qualifications were read back in the final frozen source, git blob `a2c0a891ead69a7677b2bb39d8f053aea395c57e`; no mathematical formula changed. The reviewer did not participate in development and received no earlier proof summary or developmental feedback. The source author, thermodynamic-limit author, joint-source contributor, and research lead are credited as developers, not as this independent review.

The proof was reconstructed against the necessary accepted scalar stopping identities, refined prediction and distance observers, local plaquette floor, and full-window query comparison. Separate nonparticipating scoped reads checked the observer-infimum and actual-entropy saving, and the bridge specialization and its finite-to-critical passage. No old proof, simulation, or verifier was rerun.

**Final verdict: all mathematical claims pass within the stated scope.** The result bounds a signed compensated difference, clips baseline losses in an upper certificate, and saves a fixed part of the former correction. It does not bound the remaining cost by a useful fraction of the actual entropy term or determine the compensated bracket's sign.

## Actual scalar and monotonicity

The means in (RC1)–(RC2) are the accepted local-spin scalar limits for a fixed finite deletion set and a finite cooling window. Their definition requires no infinite vacuum-flow measure. Queried edges have zero deleted mean at every parameter, and at the homogeneous baseline their full mean is exactly \(v_c\). This verifies the exact queried/retained split, including queried zero residues.

For a retained edge with tangent \(t\), the cavity relation gives

\[
\frac{2t}{1-t^2}\left[\frac{t+g}{1+tg}-t\right]
=\frac{2tg}{1+tg}.
\]

Both partial derivatives with respect to \(t\) and \(g\) are nonnegative. GKS controls the cavity correlation as the other nonnegative couplings increase. Thus individual vacuum means are monotone under both cooling and deletion, proving (RC4) and nonnegativity of the deletion losses. No monotonicity of an energy covariance or of the deletion loss itself is needed.

For the edge \(e\in W\) used in the homogeneous comparison, the edge coupling agrees in the finite-window and homogeneous cooled models, while the other finite-window couplings are larger. The comparison is made between finite free-box correlations first, and both limits are taken afterward. It therefore gives the actual inequality \(\nu_e(u)\ge v_{\rm hom}(u)\) without incorrectly placing an infinite homogeneous lower bound under a finite-box mean. The final manuscript explicitly includes the required \(e\in W\) qualification.

Consequently \(0\le m_e(u)\le m(u)\le v_c\), and the averaged moduli satisfy the bounds in (RC5). The quoted \(\epsilon_c(\tau)\to0\) and small-\(\tau\) square-root upper bound are used only for the homogeneous comparison, not for a family of perforated graphs.

## Signed cap and exact entropy identity

The edge identity is

\[
\ell_e(F)-\ell_e(u,F)
=m_e(u)-[\nu_e^F(0)-\nu_e^F(u)].
\]

The bracket is nonnegative, so the left side is at most \(m_e(u)\). Independently, \(\ell_e(u,F)\ge0\) bounds it by \(\ell_e(F)\). This proves (RC6), with no claim that the left side is nonnegative. Integrating at a fixed record and summing the finite window proves the first inequality of (RC7). Concavity of \(m\mapsto\min\{z,m\}\) gives

\[
\frac1\tau\int_0^\tau\min\{z,m_e(u)\}\,du
\le\min\{z,\epsilon_e\},
\]

with the stated direction. The remaining bounds follow from \(\epsilon_e\le\epsilon\). At a queried edge, \(\ell_e(F)=v_c\) and all deleted means vanish, so its averaged signed difference and edge-dependent cap both equal \(\epsilon_e\) exactly.

The accepted stopping identities are

\[
\delta_0=\mathbb ET_{F,W}-\mathbb E\mathcal M_W(0,F),
\qquad
S(\tau)=\mathbb ET_{F,W}
-\frac1\tau\int_0^\tau\mathbb E\mathcal M_W(u,F)\,du.
\]

Subtracting gives exactly (RC8), with every expectation under \(\zeta_0\). Since \(\delta_0\ge0\), a nonnegative upper certificate for the compensated cost can be inserted and the positive part taken. No change to the cooled record law or policy is hidden in that step.

For the full-vacuum local scalar, \(\partial_u\log\Phi_W(u)=-\sum_{e\in W}\nu_e(u)\). Hence

\[
\sum_{e\in W}\epsilon_e
=v_c|W|+\frac{\log\Phi_W(\tau)}\tau
=\frac{B_0^W(\tau)}\tau,
\]

which verifies (RC9), including its sign and factor of \(\tau\). It uses the exact background scalar from the accepted finite local tilt.

## Capped prediction and distance observer

For any finite enclosure \(D\supseteq V(F)\), the accepted baseline edgewise comparison bounds a near-edge loss by \(v_c\) and a far-edge loss by \(2a_cP_{\Sigma_D}^c(x,y)\). The distance screen bounds it by \(24a_cK_* /(1+2d_e(V(F)))\), in addition to the full-mean cap. Monotonicity of clipping therefore makes each expression in (RC10) dominate \(\sum_e\min\{\ell_e(F),q_e\}\). This remains true after the enclosure infimum and the final minimum.

Every queried edge meets every enclosure and has distance zero. The distance prefactor at zero is at least \(v_c\), so its new contribution is exactly \(q_e\). Its old contribution was exactly \(v_c\). Thus the subtraction \(\sum_{F\cap W}(v_c-q_e)\) is independent of the enclosure and survives both optimization operations. The old prediction observer has an uncapped far term; adding the new far clipping only decreases it. No equality between the old observer and a newly clipped version is presumed.

These facts prove the first line of (RC11). An enclosure containing \(V(F)\cup V(W)\) has new cost \(\sum_eq_e\); alternatively every distance summand is at most \(q_e\). Taking \(q_e=\epsilon_e\) and applying (RC9) proves the second line. All kernels remain those of the baseline critical state, so no unproved comparison of prediction kernels across temperatures is used. Equations (RC7), (RC8), and these observer bounds then prove (RC12).

The infimum is over the countable collection of finite vertex sets and the window is finite. The observers are bounded by \(v_c|W|\), so their measurability and integrability require no moment assumption on the total random record size. The separate zero-record convention agrees with zero actual losses.

## Saving against the actual entropy term

The accepted plaquette floor is edgewise, with \(c_\square=2a_c\beta_c^3e^{-40\beta_c}\). Every old prediction cost for such a retained edge, and its old clipped distance cost, is at least its actual loss and therefore at least \(c_\square\). Its new contribution is at most \(\epsilon\). If \(\epsilon<c_\square\), this saves at least \(c_\square-\epsilon\); otherwise monotonicity still gives the zero saving asserted by the positive part.

The retained plaquette-boundary count consists of distinct edges and is disjoint from the queried set. Its saving can therefore be added to the queried-edge subtraction with no double counting. Both lower savings are independent of the enclosure. This proves (RC12a) through the infimum and minimum, including the ordering between edge-dependent and homogeneous caps.

With \(k=\kappa_*/600\), the accepted original-window comparison gives \(\mathbb EB_W^\square\ge k\mathbb EN\). The actual record entropy identity gives \(S(\tau)\le[2-\bar v_c(\tau)]\mathbb EN\), whose denominator is positive. Averaging (RC12a) and combining these inequalities yields precisely

\[
\mathbb E\mathfrak R_W+\epsilon\mathbb EN
-\mathbb E\mathfrak A_{\boldsymbol\epsilon}
\ge\frac{k(c_\square-\epsilon)_+}{2-\bar v_c(\tau)}S(\tau).
\]

Thus (RC12b) concerns the actual original-policy entropy term, including its record relative entropy. The independent seed is retained or marginalized exactly as in the accepted full-window identity. Along the unchanged staircase, its coefficient tends to \(kc_\square/(2-v_c)>0\). This is a lower bound on the saving from the old correction, not an upper bound on the remaining observer relative to \(S\).

## Strict discount relative to retained mean

The score identity and \(0\le T_{F,W}\le2N\) give

\[
0\le\delta_0=\mathbb ET_{F,W}-v_cn-r,
\qquad r\le(2-v_c)n,
\]

proving (RC13). The queried contribution to the uniform cap is exactly \(\epsilon N\), and for a retained edge \(\min\{\ell,\epsilon\}=\ell-(\ell-\epsilon)_+\). Summing the plaquette-floor contributions gives (RC14).

For \(d_0=kc_\square\) and \(\epsilon\le d_0/[2(1+k)]\), one has \(\epsilon<c_\square\), and the uniform mean cap is at most

\[
r+\epsilon n-k(c_\square-\epsilon)n
=r-[d_0-(1+k)\epsilon]n
\le r-\frac{d_0}2n
\le\left(1-\frac{d_0}{2(2-v_c)}\right)r.
\]

The last inequality uses the lower bound on \(n\) obtained from (RC13), with the correct direction after subtraction. This proves the displayed \(\gamma\) in (RC15). The accepted lower bound \(d_0n\le r\), together with \(n>0\) for the original crossing records, gives \(0<\gamma\le1/2\). Only \(\tau_R\to0\) is needed for the fixed smallness threshold on \(\epsilon\) eventually to hold.

The smaller edge-dependent cap and integrated minimum inherit the same discount. Inserting it into (RC8) proves (RC16). The discount applies to the actual cap relative to the baseline retained mean. The proof correctly makes no corresponding multiplicative claim for the possibly larger prediction observer and no useful upper fraction of \(S\).

## Exact bridge credit

A bridge of \(\mathbb Z^3\setminus F\) must share an elementary plaquette with a deleted edge: any intact plaquette containing it would provide an alternative path. Since \(F\) is finite, all such bridges lie in a finite plaquette neighborhood. Each remains a bridge in every free subgraph containing it, because an alternative finite-box path would also be an alternative full-graph path.

The even-subgraph polynomial in a finite free graph contains no bridge edge. Its vacuum mean degree is zero, and the spin correlation across that edge is its tangent. The polynomial and its cooling ratios therefore remain unchanged after simultaneously deleting the finite collection of full-graph bridges. Passing these identities through the accepted fixed-record local-spin limits is valid and constructs no global infinite vacuum law.

For queried edges and retained bridges alike, the deleted mean is zero at every cooling parameter, so the signed averaged cost is exactly \(\epsilon_e\). The baseline retained loss includes \(v_cb_W\), hence subtracting this common quantity from the accepted inequality \(\mathcal M_W^{\rm ret}\le\mathfrak R_W\) gives \(0\le\mathcal M_W^{\rm cyc}\le\mathfrak R_W^{\rm cyc}\). The remaining retained edges contribute at most their baseline losses, giving

\[
\mathcal C_\tau(F)
\le\mathcal M_W^{\rm cyc}(F)+\epsilon(N+b_W)
\le\mathfrak R_W^{\rm cyc}(F)+\epsilon(N+b_W).
\]

This proves (RC17). The new interior bracket exceeds the former one by \((v_c-\epsilon)\mathbb Eb_W=\bar v_c(\tau)\mathbb Eb_W\), exactly as stated. No additional query, altered record law, or new entropy term is introduced.

A retained nonbridge has a finite alternate path between its endpoints. Every remaining tangent is positive at finite cooling parameter, so GKS comparison with that path gives strictly positive cavity correlation and then strictly positive mean through (RC3). The stated endpoint of the zero-degree deletion argument is therefore correct.

## Passage and corrected wording

Every new window quantity is bounded at fixed \(R,W,\tau\). Mean monotonicity and the homogeneous comparison are established in finite free graphs before taking fixed-deletion local limits. Original-record averaging and finite-parameter integration then use the accepted bounded passage. Observer optimization is performed on the resulting actual baseline kernels; it does not require interchanging an unbounded optimization with finite-volume convergence.

The final source incorporates two appropriate wording qualifications. The same-coupling homogeneous comparison now explicitly concerns \(e\in W\). The opening now says that the cap bounds the signed baseline-minus-averaged-cooled difference, rather than claiming that baseline losses themselves are bounded by a vanishing thermal modulus. Both final passages and the final git blob were read back. No correction to an equation or constant was needed.

The completed proof gives no \(o(\mathbb EN)\) bound on the signed compensated cost, no useful upper fraction of the actual entropy term for the remaining cost, no sign of the positive-part bracket, and no required-scale fourth-deficit lower bound. These limitations are explicitly preserved. Only this new review file was written; no source, canonical, navigation, peer file, or commit was changed by the reviewer.

## Canonical correspondence addendum

The complete current [canonical theorem](../work/retained-cost-compensation.md) and [source manuscript](retained-cost-compensation.md) were read after promotion and directly compared. **Canonical correspondence verdict: pass.** Every equation (RC1)–(RC17), including (RC12a)–(RC12b), and every proof paragraph, constant, hypothesis, and mathematical scope qualification is preserved. The body differences are only the destination-relative links to the nine input statements; they still point to the same accepted theorem sections. The final paragraphs identify the source, canonical version, development contributors, and genuinely nonparticipating review without changing the mathematics. The source's canonical backlink resolves correctly.

The exact current diffs of [queried-edge-cost-refund.md](../work/queried-edge-cost-refund.md) and [query-full-window-cost.md](../work/query-full-window-cost.md) were also read. Each adds exactly one opening paragraph and changes no existing equation or proof. **Pointer verdict: pass.** Both pointers distinguish the baseline retained-loss floor from the signed baseline-minus-averaged-cooled cost, correctly describe the fixed actual-\(S\) saving from the former observer correction, and leave control of the remaining aggregate cap relative to \(S\) and the bracket's sign open. Neither pointer suggests that the baseline retained loss itself becomes small or that the raw lower floor prevents net compensated improvement.

This was a nonparticipating correspondence and pointer audit, not further proof development. Only this review addendum was written; no source, canonical, pointer, shared-navigation, or peer file was edited and no commit was made. The canonical footer may now replace its pending correspondence sentence with a link to this completed addendum.
