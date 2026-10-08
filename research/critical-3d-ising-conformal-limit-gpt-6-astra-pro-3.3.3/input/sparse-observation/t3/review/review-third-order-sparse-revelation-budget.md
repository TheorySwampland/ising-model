# Complete nonauthor review of the third sparse-revelation coefficient

Reviewer: root, Ising 3.3.3. Date: 2026-10-08 UTC.

**Verdict: PASS for TR1–TR22 and the explicitly delimited actual-model passage, with zero required mathematical or source corrections.** This is one complete nonauthor review of the frozen T3 candidate. It is not a proof of a uniform positive-strength erasure or weak-channel estimate.

The reviewed manuscript is third-order-sparse-revelation-budget.md, exactly **18091 bytes / 317 LF / 0 CR**, SHA256 **34e8e4b1f4dcbf0dc901c739518a482a6d9e37c03df0133f72f1eb4df7754e1d**, Git blob **e63297645d20f6888ce2dadcbccf06fc7d636651**. The author freeze has SHA256 **a7365b7c1ac3f73ab78d15b9717ab29cc089e4a9f22f807117df859226a80320** and binds the manuscript, its scope ledger and eleven exact source bodies. All thirteen bound identities were independently recomputed and matched; this byte check is not a mathematical experiment.

## 1. Independence and actual reading

transport_review authored the new q-even third-coefficient derivation. Root had requested progress on the actual averaged budget, received the author's formulas and proof outline before the final freeze, and supplied the older peer332 TP source pointer after that derivation. Root supplied no mathematical step, correction or proof seed for TR12–TR20. Before receiving the final frozen body, root had already begun independently reconstructing the announced algebra. This is disclosed pre-freeze exposure, not first contact at the final freeze. The complete frozen manuscript was then read, including every formula, source attribution, actual-model limiting step and limitation.

Root also fully read the current 211-LF source ledger and 146-LF freeze. An initial combined display truncated ledger material; a separate complete read of both objects recovered it. The displayed T3 manuscript itself was complete. Earlier in this same continuation root had fully read the exact 202-LF ER note, its 59-LF postfreeze attribution, the 210-LF WS and 377-LF WA source bodies, and the 298-LF TP body at the identities bound by the author packet. Those prior full reads are retained context, not new reads counted a second time. TP's separate review was not read. No fresh complete reading of QB, the EG/LG source bodies and their reviews, or external GKS/Lebowitz literature is claimed by this review. The inherited EG/LG mechanism is reported at its separately documented source scope.

The mathematical review below reconstructs the whole theorem directly from the stated original spin identities, finite energy, covariance Cauchy–Schwarz, the complete even character basis on at most three bits, and the actual finite-mask polynomial. It does not infer correctness from a unit label or from an earlier review verdict. No author changes were requested or made.

## 2. The actual law and source normalization

The target is the actual two-replica allocation q_i=σ_iτ_i under the original free zero-field pair-Ising law. Both replicas use the same unchanged nonnegative source w, with X=Σw_iσ_i, Y=Σw_iτ_i and C=V=EX². Replica interchange gives

\[
 m=E[(X^2+Y^2)/(2V)\mid q]=E[X^2/V\mid q],\qquad Em=1.
\]

Thus q is centered with covariance c_ij=G_ij² and unit diagonal. The hypothesis M=D_ucD_u≤Id is an operator inequality; it immediately implies 0≤u_i²≤1. With a_i=u_i², the original Bernoulli mask J has independent reveal probabilities t a_i, independently of the spins. Its absence flags are retained. Conditional on any mask J=S, the mean of m_S is one, so the total variance is exactly E_J Var(m_J). No source-biased or conveniently resampled allocation prior has entered.

The cross-moment calculation can be made without conditioning on the infinite allocation:

\[
 E[(m-1)q_iq_j]
 =V^{-1}G_{ij}\{E[X^2\sigma_i\sigma_j]-VG_{ij}\}.
\]

GKS makes this nonnegative for nonnegative source weights. The repeated-index Lebowitz inequality, summed with those same weights, bounds the bracket by 2F_iF_j. This proves

\[
 0\le\ell_{ij}\le2G_{ij}\sqrt{s_i s_j},\qquad s_i=F_i^2/V .
\]

These are the earlier WA/QB source coefficients, explicitly retained as such. In particular there is no sign claim for an arbitrary signed source.

## 3. The two budgets and finite-energy denominators

For v_i=u_i s_i, direct expansion gives

\[
 L_0\le4\sum_{i<j}a_i a_j c_{ij}s_i s_j
 =2\left(v^TMv-\sum_i a_i^2s_i^2\right)
 \le2\|v\|_2^2=2A .
\]

The subtraction is the true diagonal term. It is nonnegative and may be discarded for the upper bound. This reconstructs WA14 without a trace estimate.

The second budget holds even for an original vertex i not in I. Put h_j=u_j c_ij. Then the covariance of q_i with Σ_j h_j u_j q_j is exactly ||h||². Covariance Cauchy–Schwarz and M≤Id give ||h||⁴≤h^TMh≤||h||². The zero-norm case requires no division; otherwise division proves

\[
 \sum_{j\in I}a_j c_{ij}^2\le1 .
\]

The exponent is c²=G⁴. Confusing it with c=G² would invalidate the later positive remainder bound.

The incident coupling bound B implies both spin values have conditional probability at least η=(1−tanh B)/2. For i≠j, the conditional mean of σ_i is bounded in magnitude by tanh B, giving 0≤G_ij≤tanh B and hence 1−c_ij²≥d_*=1−tanh⁴B. This is a fixed-model, strictly positive pair denominator.

For q, conditioning on all σ and on τ_{−i} gives the same lower probability η for either sign of q_i. Averaging down to q_{−i}, or any subset of those coordinates, preserves the inequality. Sequential conditioning therefore gives every q_S atom mass at least η^{|S|}. This argument is valid for the original replica law and does not pretend that q is itself a pair-Ising model. For triples it yields precisely the atom bound used below. The older TP finite-energy Gram argument remains credited.

## 4. Exact pair and triple regression

Flipping the entire second replica changes q to −q and leaves X² invariant. Thus the conditional target on each finite S has an even version. Empty and singleton observations have zero variance.

For a pair, the even function space is spanned by 1 and ψ_ij=q_iq_j. The actual conditional expectation is consequently

\[
 m_{ij}-1=\frac{\ell_{ij}}{1-c_{ij}^2}(\psi_{ij}-c_{ij}),\qquad
 V_{ij}=\frac{\ell_{ij}^2}{1-c_{ij}^2}.
\]

The denominator is the actual marginal variance, not the uniform-sign variance. The pair bound follows as L_er≤L_0/d_*≤2A/d_*.

For three sites the complete even space has basis 1, ψ_ij, ψ_ik, ψ_jk; there is no missing cubic character. Let B_S be the actual covariance of the last three characters, D its diagonal and H=B_S−D. The off-diagonal entry joining the two edges ij and ik is c_jk−c_ij c_ik. Original-spin GKS for σ_iσ_j and σ_iσ_k gives G_jk≥G_ijG_ik, so the entry lies in [0,c_jk].

For any coefficient vector z, the lower bound on every one of the eight allocation atoms gives

\[
 z^TB_Sz\ge\eta^3
   \sum_{q\in\{-1,1\}^3}\{z\cdot(\psi(q)-c)\}^2
 \ge8\eta^3\|z\|_2^2 .
\]

Under the uniform law the three distinct even characters are centered and orthonormal; subtracting the actual mean adds the nonnegative constant square 8(z·c)². This proves the stated inverse norm bound without dropping the true atom weights. Actual normal equations then give V_S=ℓ^TB_S^{-1}ℓ. The sum of its three pair variances is ℓ^TD^{-1}ℓ.

The bound concerns a fixed three-character Gram matrix. It does not imply a dimension-independent inverse for a large revealed set.

## 5. Resolvent and the exact constants

For B=D+H, multiplying the usual two resolvent identities gives exactly

\[
 B^{-1}-D^{-1}
 =-D^{-1}HD^{-1}+D^{-1}HB^{-1}HD^{-1}.
\]

Its quadratic form is −P_S+Q_S. The sign of P_S follows from ℓ≥0 and entrywise H≥0; the sign of Q_S follows from the positive matrix B^{-1}. H itself need not be positive semidefinite. No Loewner conclusion is drawn from its entrywise bounds.

For the negative contribution, each triple has three choices of common endpoint and each off-diagonal quadratic term occurs twice. With z_j^(i)=u_jℓ_ij for j≠i and z_i^(i)=0, the ordered j,k sum is bounded by the full quadratic form (z^(i))^TMz^(i); adding its nonnegative diagonal is legitimate. Consequently

\[
 \sum_{\{i,j,k\}}a_i a_j a_kP_{\{i,j,k\}}
 \le d_*^{-2}\sum_i a_i\|z^{(i)}\|^2
 =2L_0/d_*^2\le4A/d_*^2 .
\]

This checks both the factor two and the position of all three a weights.

For the positive contribution, every row of H has two entries. The inequality (x+y)²≤2x²+2y², ||B^{-1}||≤(8η³)^{-1}, and D≥d_*Id give

\[
 Q_{\{i,j,k\}}\le\frac{2}{8\eta^3d_*^2}
 \left[
 \ell_{ij}^2(c_{ik}^2+c_{jk}^2)
 +\ell_{ik}^2(c_{ij}^2+c_{jk}^2)
 +\ell_{jk}^2(c_{ij}^2+c_{ik}^2)\right].
\]

Each pair is then counted once, with its third coordinate summed over I minus the pair. The covariance budget bounds the inner sum of a_k(c_ik²+c_jk²) by two. Hence

\[
 \sum_{\{i,j,k\}}a_i a_j a_kQ_{\{i,j,k\}}
 \le\frac{4L_0}{8\eta^3d_*^2}
 \le\frac{A}{\eta^3d_*^2}.
\]

Combining the nonnegative P and Q sums proves

\[
 -4A/d_*^2\le T_3\le A/(\eta^3d_*^2).
\]

Since 0<η≤1/2, η^{-3}≥8≥4 and the stated absolute bound also follows. No factor |I| or Σa_i occurs. If A=0 or fewer than three effective coordinates are present, the same calculations remain valid without division by A. Zero coupling and zero individual weights cause no singular case.

## 6. The coefficient really belongs to the original mask average

For finite I the exact polynomial is

\[
 \mathcal E(t)=\sum_{S\subset I}
 t^{|S|}\prod_{i\in S}a_i\prod_{i\notin S}(1-ta_i)V_S .
\]

Empty and singleton variances vanish. At degree two only pairs contribute. At degree three, each triple contributes its own variance and its three pairs contribute the negative terms from their absence probabilities. Thus the connected coefficient is exactly

\[
 T_3=\sum_{i<j<k}a_i a_j a_k
 (V_{ijk}-V_{ij}-V_{ik}-V_{jk}).
\]

There is no hidden factorial. All denominators already reside in the actual V_S. This establishes the claimed expansion independently of a formal likelihood expansion.

The remainder is only a remainder of one finite-experiment polynomial. Neither the dimension of the higher even space nor its inverse Gram norm has been bounded uniformly. The theorem therefore gives no fixed t>0 estimate as I and R vary. In particular coefficient control cannot justify choosing t before a window-independent remainder is paid.

The inherited conditional channel comparison says the genuine BSC/Gaussian even posterior variances are bounded by this stronger erasure target at the stated squared strengths/SNR. Its mechanism belongs to EG/LG, with the BSC algebra in WA and its actual-allocation application in ER. This review neither creates a new comparison mechanism nor interprets failure of an erasure bound as failure of a weak-channel bound.

## 7. Actual critical cubic model and limiting order

For nearest-neighbor critical cubic Ising, every finite free box has B=6β_c. Thus d_* and η stay positive with constants independent of source radius and outer volume; no numerical estimate of β_c is used.

Fix real R, finite I and final admissible u. For a finite nonnegative source cutoff, finite-free exhaustion gives convergence of the required original finite spin moments. The uniform finite-atom lower bound prevents singular pair/triple conditional denominators. If u was chosen from the limiting c, entrywise GKS comparison c_H≤c implies, for every real z,

\[
 z^TD_uc_HD_uz
 \le|z|^TD_ucD_u|z|\le\|z\|^2 .
\]

This verifies finite-box admissibility with the final u held fixed. It uses nonnegative entries and an absolute vector, rather than a false general implication from entrywise ordering to Loewner ordering.

At this fixed R, full Gaussian weights are summable. The cutoff source converges uniformly on spin configurations; its square does too. Retaining one nonzero source part gives a strictly positive lower variance bound. In the fixed infinite free state this passes normalized quadratic observables and all finite q_S conditional expectations uniformly. F_i, s_i, A and ℓ_ij converge for finite I. Defining m_S directly from X²/V and q_S avoids an unjustified interchange with conditioning on the entire infinite allocation; the tower property gives the latter identification afterward.

Only then may R and I vary. The coefficient constants are uniform in those variables, but the remainder is not. The source-adapted u_i²=s_i/(cs)_i is admissible by WA19–20 and is held at its final value throughout the two passages. No H-scale, SQ-scale or pure-power premise has been inserted into this coefficient theorem.

## 8. Attribution, adoption and remaining target

WA/QB retain the physical coefficient, GKS/Lebowitz contraction and source normalization. ER retains its actual sparse-mask setup and pair denominator, with ER11a's finite-energy pair refinement attributed to foundation_audit. EG/LG retain the old conditional binary and hybrid mechanisms. TP retains the finite-energy finite-bit Gram mechanism. The new adopted content is the original q-even connected third coefficient and its two source-normalized summations. This is a bounded comparison with the exact sources read, not a whole-literature priority claim.

The existing TP target is an odd original spin source after complete mask-linear subtraction under a rational mask. Its all-strength remainder has a different normalization. It does not already assert the present T3 result; equally, the present result does not subsume TP's Binder criterion. No historical source file or pending-review statement is rewritten by this review.

Adopt the frozen manuscript unchanged, with this complete review and exact source packet. The theorem advances control of the actual reveal expansion from its quadratic term through its cubic term. A uniform higher-order budget, the original fixed positive non-Gaussian defect, and the complete all-real-scale non-Gaussian conformal limit remain open.

Evidence counts: **one** complete nonauthor T3 mathematical review; **zero** required corrections; **zero** mathematical program runs; **zero** checker replays. Thirteen payload identity matches and one freeze identity authenticate files only. Earlier reviews, earlier semantic reads and source attributions are not counted as additional review votes.
