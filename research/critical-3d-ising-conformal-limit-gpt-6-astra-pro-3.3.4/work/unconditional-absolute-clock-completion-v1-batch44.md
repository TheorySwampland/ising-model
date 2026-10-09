# Unconditional absolute Gaussian clocks for the original completed loss

2026-10-09 UTC. Ising 3.3.4. Author: audit_native. This is a short application and scope extension of peer 3.3.3's already reviewed SSW theorem, the already reviewed SFC translated-block bound, and the deterministic nominal-query localization used in the earlier EC checkpoint. It is not a new mixing theorem, root-moment bound, or solution of the conformal-limit problem. Root requested checking the new source scope and the mark-tail issue but supplied no new formula in this derivation. Root and native's older SFC formation roles remain credited to that input. This author candidate requires its own nonauthor review; all older objects remain unchanged.

## 1. The actual measure and the input that has already been paid

Work in the original translation-invariant critical free nearest-neighbor zero-field Ising state on the full cubic lattice. At every real R≥1 retain
\[
 w_R(z)=e^{-|z|_2^2/(2R^2)},\quad X_R=\sum_z w_R(z)\sigma_z,
 \quad V_R=E X_R^2,\quad
 \pi_R(a,b)=w_R(a)w_R(b)G(a,b)/V_R.
 \tag{AC1}
\]
The original probability P takes the four ordered physical marks from \(\pi_R\otimes\pi_R\) and two actual currents with sources \((a\triangle b,\varnothing)\). It uses the original deterministic nominal two-color policy initialized with those same sources. Let T be its ordinary extinction or pre-target-separating stop, and let ν≤T be the original CR refinement, with its actual retained crossing answer. At a given R the original admissible deterministic cap/guard schedule is unchanged.

Put
\[
 \xi_R(a,b,x,y)=\frac{g(abxy)}{G(a,b)G(x,y)},\qquad
 \Gamma_R=\xi_R(\pi_R\otimes\pi_R),\qquad
 \Gamma_R(1)=c_R=E X_R^4/V_R^2\le3.
 \tag{AC2}
\]
This Γ is a finite initial mark measure, not the normalized proper four-source prior Γ/c. No proper-Q probability is substituted for P below. Physical repetitions remain in all sums and only source boundaries use symmetric difference. The Gaussian is strictly positive and finite-source correlations in the full lattice are positive; no unsupported conditional ratio is used.

For the original initial mark event A, let L be the actual decreasing common-alive density, starting at \(L_0=1_A\xi_R\) and frozen after ν. Write
\[
 d_k=1_{\{k<\nu\}}(L_k-L_{k+1})\ge0,\qquad
 \sum_kd_k\le1_A\xi_R.
 \tag{AC3}
\]
If q and p denote the supported changed/original one-step answer kernels, the predictable compensator is \(E_P[d_k\mid\mathcal F_k]=1_{k<\nu}L_k\operatorname{TV}(p_k,q_k)\). This is used only after discarding nonpredictable scores. No all-k unstopped likelihood bound is asserted. In particular, any padded bound inherited from FD or EC uses the stopped index \(k\wedge\nu\).

The fully read SSW main and complete review, pinned at 8992315c4f013d11b1b8b8f0b286209922e191b9, establish
\[
 \mathfrak D_{\rm all}^R\{k<m\}
 :=E_P\sum_{k<m}d_k\big|_{A={\rm all}}\longrightarrow0
 \quad\text{for each fixed integer }m\ge1
 \tag{AC4}
\]
along all real R→∞. Their SSW14–17 identify this as the full original common-loss measure, not a special χ-only estimate. The same bound dominates A-restricted losses and any original answered-completion score between zero and one, even if it reads the future. It is uniform in the permitted deterministic cap/guard schedules. SSW also provides one deterministic integer \(m_R\to\infty\), eventually \(m_R\le\sqrt R\), such that
\[
 \mathfrak D_{\rm all}^R\{k<m_R\}\le1/m_R.
 \tag{AC5}
\]
No growth rate for this horizon is part of the input. SSW's local current theorem, its original Γ collision bound and its critical susceptibility premise retain their own source and review scope; they are not independently re-audited here. No H/IP-H, deficit collapse or positive-capture assumption enters AC4–5.

## 2. A uniform original-mark tail from the existing Gaussian block bound

Let \(C_j=j+[-1/2,1/2)^3\), \(f(u)=e^{-|u|_2^2/2}\), and for integer M≥1 set
\[
 a_j=\sup_{u\in C_j}f(u),\qquad
 \tau_M=e^{3/2}\sum_{|j|_\infty\ge M}a_j\downarrow0.
 \tag{AC6}
\]
The sum is finite by Gaussian decay. The already proved SFC5–9 applies to the upper spin marginal alone and gives, with \(Y_{R,M}=\sum_{|z|_\infty>MR}w_R(z)\sigma_z\),
\[
 \|Y_{R,M}\|_2/\sqrt{V_R}\le\tau_M\qquad(R\ge1).
 \tag{AC7}
\]
For clarity, a direct reconstruction of just this marginal step is short. Choose an integer q nearest to Rj. Every z/R∈C_j has \(|z-q|_2\le\sqrt3R\), hence its block indicator is at most \(e^{3/2}w_R(z-q)\). Entrywise covariance positivity and full-lattice translation invariance bound the L² norm of the block by \(e^{3/2}a_j\sqrt{V_R}\). A block meeting \(|z|_\infty>MR\) has \(|j|_\infty\ge M\); restriction within such a block only decreases its nonnegative-coefficient second moment. Minkowski and the summable block norms prove AC7. Integer q, rather than Rj itself, makes the translation identity exact for every real R. Finite block sums converge in L² and at each fixed R the absolute spin sum is summable. No fresh-spin deletion kernel, Q averaging, covariance decay rate or H envelope is required here.

The actual π endpoint tail is therefore
\[
 \pi_R\{|a|_\infty>MR\}
 =\frac{E[Y_{R,M}X_R]}{V_R}\le\tau_M.
 \tag{AC8}
\]
Cauchy–Schwarz proves the inequality and nonnegative correlations give the nonnegative left side. The second endpoint has the same marginal. The full four-spin pairing inequality, including all repeated physical labels, bounds Γ by the sum of the three independent-pair mark probabilities. In each pairing the marginal of either named generating label a or b is the same π endpoint marginal. Consequently
\[
 \boxed{\Gamma_R\{\max(|a|_\infty,|b|_\infty)>MR\}\le6\tau_M.}
 \tag{AC9}
\]
The target labels need no macroscopic compact restriction in this argument. AC9 uses a positive domination, not equality of Γ with the pairing laws or independence of its four endpoints. It is uniform in all real R≥1 and all values of the original deficit.

## 3. Transfer from query number to the actual pre-query Gaussian clock

Let z_j be the actual query origin and define the original pre-query clock
\[
 \mathcal A_k=\sum_{j<k,\,j<T}w_R(z_j).
 \tag{AC10}
\]
For any measurable completed-record scores \(0\le b_k\le1\), including future-dependent scores and the original retained tests, put
\[
 I_R(h;b)=E_P\sum_kd_kb_k1_{\{\mathcal A_k\le h\}},\qquad h\ge0.
 \tag{AC11}
\]
All completions remain under the original P conditional law. In particular the original GN/CE score χ is an admissible special case without changing its auxiliary-current law or removing its source normalizers.

Fix integers M,m≥1 and a real R≥m. On the generating-mark event in AC9's complement, every origin among the first m answered queries has infinity norm at most MR+m≤(M+1)R. Indeed every initial nominal charge is at a or b; after j answers each later charge lies within graph distance j of one of those vertices, since new charges can arise only at endpoints of actually queried edges. This induction keeps both nominal source sets and applies also when earlier answers are even. It uses no observation of unqueried integer currents or alternate ordering. Thus those origins have weights at least
\[
 \alpha_M=e^{-3(M+1)^2/2}.
 \tag{AC12}
\]
If an index k≥m contributes to AC11, then k<ν≤T, so its first m queries were in fact answered. Consequently \(\mathcal A_k\ge m\alpha_M\). For \(m\alpha_M>h\), no such term exists on the good generating-mark event. Dropping the bounded score before any conditional expectation, and using the pathwise total AC3 on the complementary initial mark event, gives
\[
 \boxed{I_R(h;b)\le
 \mathfrak D_{\rm all}^R\{k<m\}+6\tau_M,
 \qquad R\ge m,\quad m\alpha_M>h.}
 \tag{AC13}
\]
This bound is simultaneous for all the stated scores and permitted initial events/stops. It is an inequality in the original probability P; no future score is inserted into a predictable compensator.

For each fixed h<∞, first fix M and choose an integer m>h/α_M. AC4 and AC13 yield \(\limsup_{R\to\infty}I_R(h;b)\le6\tau_M\). Then M→∞ gives
\[
 \boxed{I_R(h;b)\longrightarrow0\quad\text{along all real }R\to\infty.}
 \tag{AC14}
\]
There is no H-family or deficit-collapse qualification in AC14.

A modest moving-clock consequence also follows without claiming a mixing rate. Take the already provided horizon m_R in AC5. If a deterministic nonnegative h_R satisfies \(h_R/m_R\to0\), choose integers \(M_R\to\infty\) slowly enough that \(m_R\alpha_{M_R}>h_R\). Such a choice exists because \(m_R/(h_R+1)\to\infty\). For example, eventually set \(M_R=\lfloor\sqrt{\log[m_R/(h_R+1)]/3}\rfloor-1\); then M_R≥1 and \(m_R\alpha_{M_R}\ge\sqrt{m_R(h_R+1)}>h_R\). Since R≥m_R eventually, AC13 gives
\[
 \boxed{I_R(h_R;b)\le1/m_R+6\tau_{M_R}\longrightarrow0.}
 \tag{AC15}
\]
Any finite initial scales on which m_R=0 or this displayed choice is not positive are simply outside this eventual assertion. There is no division by m_R there. The horizon is the original all-real deterministic SSW selection, not a new choice of a favorable physical-scale subsequence.

## 4. Scope, precedence and the surviving early-cost problem

The measure in AC4–5 and its no-H improvement belong to SSW. The block constants and marginal-tail mechanism in AC6–8 belong to SFC; AC9 is their direct original-source consequence. The query localization and fixed-absolute-clock reduction were already used in EC under its older FW input. The present bounded addition is their exact combination to remove those old H/IP-H/collapse qualifications for absolute-clock completed costs, with the full original source and future-score scope retained. It is not claimed as a wholly new theorem of local current mixing or a second independent review of any ancestor.

AC14–15 do not pay a prescribed \(h_R=L\lambda_R\), \(\lambda_R=V_R/\sum_z w_R(z)\), nor provide a rate for m_R. In particular they do not bound the growing-index floor left in EC, give a uniform source inverse moment, erase the actual remaining second source, identify a current-generated spin law with a fresh field, or prove that a bad-deficit sequence intersects an H family. The broad all-real conclusion for a fixed absolute clock does not make the whole completed response small. Positive response established on an already stipulated family may lie after this early window.

Every estimate is made in the already constructed fixed-R critical state with the full summable Gaussian. Fixed finite-source and critical passages are the actual adopted SSW input; no growing deleted-graph limit is added. Source truncations used merely to write positive mark sums are restored at fixed R by Tonelli, and the spin tail is identified by its summable coefficient/L² limits. Repeated marks are retained by AC2 and the pairing bound; a=b has no nominal trace, while x=y gives identical source kernels and zero common loss. The mathematical argument uses no numerical enumeration or program. New writes are scratch only; Python is used solely through uv for metadata. The original fixed-power non-Gaussian conformal-limit problem remains OPEN.
