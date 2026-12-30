# Complete natural plane observations decouple from small microscopic spin sets

2026-10-08 UTC, batch 16. Author: plane16. **Author v2 candidate; complete nonauthor review is required.** The v1 was saved before receiving the late DV source; v2 adds its credited application in §7 and leaves MD1–MD21 unchanged. This is a theorem in the prescribed three-dimensional nearest-neighbor critical free state, on the already fixed SQ list. No old manuscript or other unit is changed.

The new result is a quantitative information bound for a deterministic finite collection of actual microscopic spins observed through the complete naturally calibrated Gaussian or rational-erasure plane. The bound is uniform in the locations, admits growing target sets and growing strengths in its stated window, and is also uniform after any fixed finite hard-pin background. In particular the single-spin obstruction in PC30 strengthens from a positive residual-risk lower bound to residual risk tending to one. This does not prove recovery of a fixed macroscopic field observable from the limiting trace.

The spatial and half-jump inputs are the adopted [QT1–QT37](sq-plane-trace-and-profile-height.md) and its [complete review](review-sq-plane-trace-and-profile-height.md); the actual natural profiles are [PC1–PC6](plane-channel-trace-recovery-batch15.md), with [complete review](review-plane-channel-trace-recovery-batch15.md). All four complete texts were freshly read for this continuation. The present proof does not require Binder vanishing, an assumed critical exponent, a change of source law, or the new peer deletion-screen rate.

## 1. Fixed original experiment

Let \(P=\{0\}\times\mathbb Z^2\), and retain the original covariance \(G(x)=E_\mu\sigma_0\sigma_x\), the original SQ radii, and
\[
w_R(x)=e^{-|x|^2/(2R^2)},\quad
\lambda_R=\sum_xw_R(x)G(x),\quad
V_R=E_\mu\Big(\sum_xw_R(x)\sigma_x\Big)^2.
\tag{MD1}
\]
Thus \(cR^{3/2}\le\lambda_R\le CR^2\) and \(V_R\asymp R^3\lambda_R\). Choose either a fixed nonzero nonnegative smooth compact plane profile \(\zeta\), or \(\zeta(u)=e^{-|u|^2/2}\). With \(I_R=\{(0,z):\zeta(z/R)>0\}\), set
\[
\lambda_R^\zeta=
\left\|\big(\sqrt{\zeta(z/R)}G((0,z-w))
                       \sqrt{\zeta(w/R)}\big)_{z,w}\right\|,
\qquad
q_{R,(0,z)}=\frac{\zeta(z/R)}{\lambda_R^\zeta}.
\tag{MD2}
\]
The rates are zero outside \(I_R\). PC6 gives
\[
\lambda_R^\zeta\asymp_\zeta\lambda_R/R,\qquad
q_R^*\le C_\zeta R^{-1/2},\qquad
\sum_iq_{R,i}\asymp_\zeta R^3/\lambda_R<\infty.
\tag{MD3}
\]
For every finite \(\alpha\ge0\), the two original complete records are
\[
Y^G_{R,\alpha}=(\sqrt{\alpha q_{R,i}}\sigma_i+N_i)_{i\in I_R},
\quad
Y^E_{R,\alpha}=(B_i,B_i\sigma_i)_{i\in I_R},
\quad
P(B_i=1)=\frac{\alpha q_{R,i}}{1+\alpha q_{R,i}} .
\tag{MD4}
\]
All noises and flags are independent of the spins and of one another, and every failure flag remains in the erasure record. A compact profile observes its actual patch; only the Gaussian profile observes the complete plane. No added smoothing appears in MD4.

Total variation is \(\sup_A|P(A)-Q(A)|\); relative entropy and mutual information use natural logarithms. Put
\[
b_R(x)=\sum_{i\in P}q_{R,i}G(x-i)^2,
\qquad
\nu=\operatorname{sech}^2(6\beta_c)>0 .
\tag{MD5}
\]

## 2. A square-potential row is small, although the entire squared trace need not be

**Lemma MD-A.** Uniformly on the original SQ tail and for every \(x=(x_1,x_\parallel)\in\mathbb Z^3\),
\[
b_R(x)\le C_\zeta R^{-1/2}.
\tag{MD6}
\]
More precisely, with \(d=|x_1|\),
\[
b_R(x)\le C_\zeta
\begin{cases}
[R(1+d)]^{-1/2},&0\le d\le R,\\
R(1+d)^{-2},&d\ge R.
\end{cases}
\tag{MD7}
\]

Here is the complete spatial argument. First QT10 itself implies an all-distance bound
\[
G(u)\le C_0(1+|u|_\infty)^{-1}.
\tag{MD8}
\]
Indeed fix just one sufficiently large radius \(R_0\) of the existing SQ list and use QT10's far bound for \(|u|_\infty\ge R_0\). Its coefficient \(C\lambda_{R_0}/R_0^2\) is now a fixed number. For the remaining finitely many distances use \(G\le1\), enlarging \(C_0\). There is no new choice of a scale depending on \(u\), nor a newly assumed pointwise infrared theorem.

Multiply MD8 by QT10 at the current \(R\). With \(r=|u|_\infty\),
\[
G(u)^2\le C
\begin{cases}
\lambda_R R^{-3/2}(1+r)^{-5/2},&r\le R,\\
\lambda_R R^{-2}(1+r)^{-2},&r\ge R .
\end{cases}
\tag{MD9}
\]
This product of two valid upper bounds is legitimate because \(G\ge0\). For a plane sum and any horizontal center,
\[
\sum_{z\in\mathbb Z^2}
 [1+\max\{d,|z-x_\parallel|_\infty\}]^{-5/2}
\le C(1+d)^{-1/2}.
\tag{MD10}
\]
For \(d\ge1\), the disk \(|z-x_\parallel|_\infty\le d\) has \(O(d^2)\) points and contributes \(O(d^{-1/2})\); the remaining two-dimensional shells give the same bound. The case \(d=0\) is a convergent shell sum. In particular the whole disk at the initial three-dimensional distance \(r=d\) is retained, not incorrectly counted as a single two-dimensional shell.

For \(d\le R\), the near part of MD5 is therefore at most
\[
\frac{C_\zeta}{\lambda_R^\zeta}
 \lambda_R R^{-3/2}(1+d)^{-1/2}
\le C_\zeta [R(1+d)]^{-1/2}.
\]
In the far part \(r\ge R\), use \((1+r)^{-2}\le R^{-2}\) and
\(\sum_z\zeta(z/R)\le C_\zeta R^2\). Its contribution is at most
\(C_\zeta\lambda_R R^{-2}/\lambda_R^\zeta\le C_\zeta/R\), absorbed by the displayed near bound. If \(d\ge R\), every term lies in the far region; instead use \((1+r)^{-2}\le(1+d)^{-2}\). This gives
\(C_\zeta\lambda_R(1+d)^{-2}/\lambda_R^\zeta\le C_\zeta R(1+d)^{-2}\).
This proves MD7 and MD6 for either admitted profile, uniformly in the horizontal position.

This is a bound on each response row. Summing it against every rate would introduce \(\sum_iq_{R,i}\), which grows with the scale. It is not a proof that
\(\sum_{i,j}q_{R,i}q_{R,j}G(i-j)^2\) tends to zero. The distinction matters for full-output likelihood-square budgets.

## 3. Finite conditional prediction: the actual half-jump survives every hybrid

The following finite argument fixes its own pin and channel laws before taking any limit. Start with a finite induced subgraph of the cubic lattice, or with some of its couplings decreased while retaining \(0\le J_e\le\beta_c\). Its free covariance is bounded entrywise by the prescribed infinite \(G\), by zero-field GKS. Let \(S\) be any finite hard-pin set with a specified pattern, and let \(x\notin S\).

During a reveal of the original independent local channels, remove all already pinned vertices. The remaining conditional spin model has the original nonnegative couplings and real fields from the actual pins and Gaussian coordinates. If a new site is \(i\), write the target half-jump
\[
a_{x,i}=\frac12\left[
 E(\sigma_x\mid\mathcal A,\sigma_i=1)
 -E(\sigma_x\mid\mathcal A,\sigma_i=-1)\right] .
\tag{MD11}
\]
If the target has already been revealed, it is constant and the new gain is zero. Otherwise the inherited DSS single-pin comparison gives \(0\le a_{x,i}\le G(x-i)\), including \(a_{i,i}=1\).

For precision about the input, apply DSS Theorem 1.1 on the actual remaining graph with its entire real background field, with the positive perturbation \(M\mathbf1_{\{i\}}\), and then let \(M\to\infty\). The zero-background magnetization difference tends to twice that graph's zero-field two-point function; the latter is at most \(G(x-i)\). Previously fixed spins create the same common field in the two compared measures. No covariance Loewner order, signed-field monotonicity under deletion, or division by a small conditional variance is used.

Binary regression in this very background is
\[
E(\sigma_x\mid\mathcal A,\sigma_i)
 =E(\sigma_x\mid\mathcal A)+a_{x,i}(\sigma_i-m_i).
\]
The energy increment from a fresh erasure coordinate is
\(\pi_i a_{x,i}^2(1-m_i^2)\le s_iG(x-i)^2\), where \(s_i=\alpha q_i\).
For a fresh Gaussian coordinate, it is \(a_{x,i}^2 M(s_i,m_i)\le s_iG(x-i)^2\).
The last scalar bound is the same elementary posterior-martingale bound used in QT36: for \(M(s)=\operatorname{Var}(E[\sigma_i\mid\text{its precision-}s\text{ channel},\mathcal A])\), one has
\(M'(s)=E(1-m_s^2)^2\le1\), \(M(0)=0\).
Both inequalities hold for every finite \(s_i\), not only a small-precision interval.

Summing orthogonal reveal increments from the empty channel record gives, for either channel,
\[
\operatorname{Var}\!\left(E[\sigma_x\mid Y^C,S=\eta]\mid S=\eta\right)
\le\alpha\sum_{i\in I}q_iG(x-i)^2,
\qquad C\in\{G,E\}.
\tag{MD12}
\]
Known-spin channel coordinates in \(S\) only reveal independent randomization and can be discarded. The bound is uniform in the finite pin set, its pattern, the observation restriction and the outer box. The initial pin set is specified before this experiment; it is not an adaptively chosen subset of successful erasures.

## 4. Chain the actual binary entropies

Before adding channels, finite energy gives
\[
\left|E(\sigma_x\mid \sigma_S=\eta)\right|
\le\tanh(6\beta_c),\qquad
1-E(\sigma_x\mid \sigma_S=\eta)^2\ge\nu .
\tag{MD13}
\]
To see this even when most neighbors remain unobserved, first condition on all other spins and use the exact single-site Gibbs mean, then average over the remaining spins. The same estimate holds in the allowed finite subgraphs.

For a binary variable with prior mean \(m\in(-1,1)\) and posterior mean \(m(Y)\), the bound of relative entropy by the second density moment gives
\[
I(\sigma;Y)
 =E_Y D\!\left(\operatorname{Bern}\frac{1+m(Y)}2
                   \,\middle\Vert\,\operatorname{Bern}\frac{1+m}2\right)
\le \frac{E[m(Y)-m]^2}{1-m^2}.
\tag{MD14}
\]
For completeness the elementary inequality is \(D(p\Vert q)\le\sum(p-q)^2/q\), obtained from \(\log u\le u-1\); summing the two binary atoms evaluates its right side to the displayed quotient. It applies to every prior atom of every previously fixed pin pattern.

Order a deterministic finite set \(K=\{x_1,\ldots,x_k\}\) disjoint from \(S\). Apply MD14, MD13 and MD12 successively with the enlarged *hard* prefix \(S\cup\{x_1,\ldots,x_{a-1}\}\), retaining the same original channel law conditional on that prefix. The mutual-information chain rule gives
\[
\boxed{\quad
I(\sigma_K;Y^C\mid\sigma_S=\eta)
\le \frac{\alpha}{\nu}
      \sum_{x\in K}\sum_{i\in I}q_iG(x-i)^2,
\qquad C\in\{G,E\}.
\quad}
\tag{MD15}
\]
In particular the cardinality cost is linear in \(|K|\), not the square obtained from one crude envelope for an arbitrary function of the whole configuration. The hard prefixes used in the chain are mathematical conditioning steps, not extra observations secretly provided in the original final record.

## 5. The prescribed infinite state, complete records, and varying scales

At each fixed \(R,\alpha\), first keep \(K,S,I\) finite and take free outer boxes to infinity. Finite joint spin atoms converge, and every specified finite pin atom has positive probability by finite energy. The finite Gaussian/erasure channel kernels are unchanged. Thus the corresponding finite input/output experiments converge in total variation. For a finite input alphabet the conditional entropy is continuous under that convergence: this follows either by truncating output likelihood ratios and using boundedness of entropy, or by the standard finite-alphabet coupling estimate. Hence MD15 passes to the original infinite state conditional on its actual finite pins.

Now exhaust \(I_R\) on the same noises or flags. Each of the finitely many posterior atom probabilities of \(\sigma_K\) is a bounded martingale. Conditional entropies therefore converge by bounded convergence; mutual information increases to that of the complete countable record. The nonnegative right sides increase to MD5. In the Gaussian-profile erasure case \(\sum_i\pi_i\le\alpha\sum_iq_i<\infty\), so the success set is finite almost surely, while all absence flags still belong to the record. Gaussian noise remains a countable product; it need not lie in \(\ell^2\).

**Theorem MD-B.** In the actual critical free state, for every deterministic finite \(K_R\), every finite \(\alpha\ge0\), and either complete original record,
\[
\boxed{\quad
I_\mu(\sigma_{K_R};Y^C_{R,\alpha})
\le \frac{\alpha}{\nu}\sum_{x\in K_R}b_R(x)
\le C_\zeta\alpha |K_R| R^{-1/2}.
\quad}
\tag{MD16}
\]
The stronger depth-dependent sum from MD7 is available. The same bound holds conditional on every specified finite hard-pin background disjoint from \(K_R\), with its actual conditional spin marginal. No constant depends on the number or arrangement of those prior pins.

Consequently, whenever \(\alpha_R|K_R|=o(R^{1/2})\),
\[
d_{\rm TV}\!\left(
 \mathcal L_\mu(\sigma_{K_R},Y^C_{R,\alpha_R}),
 \mathcal L_\mu(\sigma_{K_R})\otimes\mathcal L_\mu(Y^C_{R,\alpha_R})
 \right)\longrightarrow0 .
\tag{MD17}
\]
Indeed the relative entropy of these two laws is MD16, and Pinsker gives the quantitative bound \(\sqrt{I/2}\). If every point of \(K_R\) has normal distance at least \(\epsilon R\), MD7 instead makes \(\alpha_R|K_R|=o(R)\) sufficient. These are sufficient windows, not sharp thresholds.

The cardinalities, locations and strengths may vary deterministically with \(R\); the finite-scale theorem is applied first, and its uniform bound then supplies the scale limit. The theorem does not cover a target set selected from the observed success flags or noise. For example, a selected successful erasure site already has its spin perfectly revealed.

## 6. Exact microscopic residual, and what small local posterior changes do not imply

For one spin in the original zero-field state, MD12 directly gives
\[
E_\mu E[\sigma_x\mid Y^C_{R,\alpha}]^2
\le\alpha b_R(x),\qquad
E_\mu\operatorname{Var}(\sigma_x\mid Y^C_{R,\alpha})
\ge1-\alpha b_R(x).
\tag{MD18}
\]
For \(x\in I_R\), its corresponding hard record has energy one. In the full Gaussian-plane profile take \(x=0\). Since the gap is at most one, MD6 proves for every fixed finite \(\alpha\)
\[
\Delta_C(R,\alpha;\sigma_0)\longrightarrow1,
\qquad
\lim_{M\to\infty}\lim_{R\to\infty}\Delta_C(R,M;\sigma_0)=1,
\qquad
\lim_{R\to\infty}\lim_{\alpha\to\infty}\Delta_C(R,\alpha;\sigma_0)=0.
\tag{MD19}
\]
The final identity is the already valid fixed-\(R\) recovery from the origin's own coordinate. Thus PC30's lower constant \(\nu\) can be sharpened to the exact scale-first value one for this microscopic target, without changing the model.

More generally \(H(\sigma_{K_R}\mid Y)=H(\sigma_{K_R})-o(1)\) in the window MD17. For any bounded function \(A_R(\sigma_{K_R})\), conditional Pinsker also gives
\[
E|E[A_R\mid Y]-EA_R|^2
\le 2\|A_R\|_\infty^2 I(\sigma_{K_R};Y).
\tag{MD20}
\]
If \(L(Y)\ge0\), \(EL=1\), and \(EL^2<\infty\), then the posterior local law averaged under that output weight obeys
\[
d_{\rm TV}\!\left(
 E_Y[L(Y)\,\mu(\sigma_{K_R}\in\cdot\mid Y)],
 \mu(\sigma_{K_R}\in\cdot)\right)
\le \|L\|_2\sqrt{\tfrac12 I(\sigma_{K_R};Y)} .
\tag{MD21}
\]
This is Cauchy–Schwarz applied to the conditional total variation and conditional Pinsker. The \(L^2\) norm is a real hypothesis. For the peer EH likelihood-square escort, this norm would involve an additional actual fourth likelihood moment and is not supplied by MD16.

A fixed smooth plane test uses \(\Theta(R^2)\) microscopic coefficients; a bulk smear uses \(\Theta(R^3)\). They are outside MD17's cardinality window. Their collective information can stay nonzero even though any fixed microscopic configuration decouples from the complete output. Small changes of every fixed local conditional law likewise do not control a growing weighted sum of nonlocal covariances. Therefore MD16–MD21 do not imply PC28, \(\mathfrak X=0\), the random-deletion screen PD19?, the local lower-response budget PS9?, or a positive Binder amplitude.

## 7. Late DV input: remove the logarithmic loss in its adopted vacancy bounds

After MD1–MD21 had been written, the coordinator reported the newly published 3.3.3 DV result. Its exact [main](https://github.com/TheorySwampland/ising-model/blob/d7ce0b949db860c7a5d6458c148b97fc6431edb0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/vacancy-influence-and-covariance-concentration.md) and [complete review](https://github.com/TheorySwampland/ising-model/blob/d7ce0b949db860c7a5d6458c148b97fc6431edb0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-vacancy-influence-and-covariance-concentration.md) were then fetched by their exact blobs and read in full. DV7–DV20 prove the receiving-activity square influence and its annealed gap and calibrated mean consequences. Those results, including the construction of the actual annealed mask, are credited inputs here, not claims of this manuscript.

DV23 already gives \(K_{q_R}\le C R^{-1/2}\log(2+R)\) on the same SQ list. Its earlier square-shell antecedent is also explicitly credited in DV. The improvement here is the log-free MD6 obtained by multiplying QT's stronger SQ near envelope by MD8; it is not a claim to have first identified a small squared plane row. The exact pre-intake v1 is preserved separately.

For the full Gaussian profile, DV's \(K_{q_R}=\sup_{x\in P}b_R(x)\) is therefore at most \(C R^{-1/2}\). Retain DV's exact original independent rational vacancy law \(\Pi_{\alpha,R}\), actual normalized partition-ratio reweighting \(\widehat\Pi_{\alpha,R}\), and no-other-hole constant
\(\rho=[E_{\mathbb Z^3\setminus\{0\}}^{\rm f}\cosh(\beta_c\sum_{j\sim0}\sigma_j)]^{-1}\).
For real source arrays with \(|c_{R,x}|\le C_cw_R(x)/\sqrt{V_R}\) and \(|d_{R,x}|\le C_dw_R(x)/\sqrt{V_R}\), put
\[
\mathscr C_B(c_R,d_R)=
 \sum_{x,y\notin B}c_{R,x}d_{R,y}
              G_{\mathbb Z^3\setminus B}^{\rm f}(x,y),
\quad
\mathcal D_{\alpha,R}=E_{\Pi_{\alpha,R}}\mathscr C_B,
\quad
\mathcal A_{\alpha,R}=E_{\widehat\Pi_{\alpha,R}}\mathscr C_B .
\tag{MD22}
\]
These masks are not observation-conditioned spin laws. Their definition is the actual fixed-scale construction of DV2; no infinite partition function is used.

**Corollary MD-C, using DV15, DV20 and DV24.** There are fixed positive constants \(C_1,C_2\), depending only on the stated model, profile and source envelopes, such that
\[
\operatorname{Var}_{\widehat\Pi_{\alpha,R}}\mathscr C_B
\le \frac{C_1\alpha\,\lambda_R/R^3}
             {1-C_2\alpha R^{-1/2}}
\quad(C_2\alpha R^{-1/2}<1),\qquad
\operatorname{Var}_{\Pi_{\alpha,R}}\mathscr C_B
\le C_1\alpha\,\lambda_R/R^3 ,
\tag{MD23}
\]
and, at every finite dose,
\[
|\mathcal D_{\rho\alpha,R}-\mathcal A_{\alpha,R}|
\le C_1\alpha^2R^{-1/2}.
\tag{MD24}
\]
For nonnegative sources the difference in MD24 is nonnegative. To prove these statements, use MD6 in DV's precise denominator \(1-C_\beta\alpha K_q\) and its precise mean error \(C_\beta\alpha^2K_q\mathcal B_q\); DV24 supplies \(\mathcal B_q\le C\) and \(\sum_iq_i\ell_i^2\le C\lambda_R/R^3\). All original laws, arrays and denominator factors remain those of DV. This is a direct application with an improved square-row bound, not a new proof of its mask comparison.

Consequently any deterministic \(A_R=o(R^{1/4})\) gives a calibrated mean error tending to zero uniformly for \(0\le\alpha\le A_R\), and both dose-specific variances tend to zero uniformly there. More generally the annealed variance denominator remains uniformly positive for \(0\le\alpha\le c\sqrt R\) with sufficiently small fixed \(c>0\), and MD23 then bounds these variances by \(C\alpha/R\). These are suprema of separate variances, not expectations of a pathwise supremum.

Neither variance concentration nor calibrated closeness makes the common mean vanish. In particular MD24 at a growing dose does not justify exchanging the fixed-scale recovery limit with the scale limit, and the mean screen DV27?/PD19? remains open. The all-real-scale logarithmic shell bound recorded by DV is not changed; the stronger MD6 and all corollaries in this section explicitly use the original SQ envelope.

## Source and verification boundary

QT, PC and both complete reviews were read in full; their already adopted SQ, DSS and finite-channel mechanisms are the stated inputs. The new square-row estimate, binary chain, original complete-record passage and all their consequences above were independently derived here. The peer PD/PS mains and complete reviews, CL main and complete review, and EH main and complete review were also read in full to check actual-law and limit-order restrictions. Their open quantitative budgets are not premises of this theorem. NT main was read as a thermal-route screen; its companion review was not read for this proof, and none of its new conclusions is used.

All exact fixed-main blob identities, raw UTF-8 hashes and actual reading scopes are retained in the batch-16 plane source ledger. DV and its complete review were additionally read in full at the late pin displayed in §7; their mathematical interfaces were reconstructed, without claiming a fresh audit of every AV/CA ancestor. The author did not freshly re-audit the entire DSS induction, critical-continuity theorem or QT spectral ancestry. This is an analytic proof; no finite-spin simulation could replace its uniform estimates, and no numerical experiment was used. Only this new own-unit file and scratch provenance were written. The original non-Gaussian conformal-limit problem remains open.
