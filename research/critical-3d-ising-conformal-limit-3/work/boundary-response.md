# Actual exterior response and the block certificate

Date: 2026-10-12. Continuation baseline: \(\texttt{b0ef8932}\). The [entry](../ENTRY.md) was reread in full. This note continues [the block boundary route](current-route.md); it does not alter the target or claim its resolution.

The actual random exterior admits a centered block comparison with no worst-case plus boundary. Its remainder is a nonlinear conditional mean, whose second moment cannot supply the missing contraction. A construction inside the specified critical lattice shows that replacing the deterministic plus response by the averaged absolute conditional mean gives a false source-uniform certificate. Two further inequalities identify the precise limitation of positive tapering and large buffered Hölder allocations.

## Actual exterior comparison

Work first in a finite zero-field free graph \(H\), retaining its ferromagnetic couplings. Let \(D_1,\ldots,D_k\) be disjoint vertex sets with no edges between distinct sets. Let \(S=H\setminus\bigcup_iD_i\), and allow \(S\) to carry part of a fixed nonnegative source

\[
 M=\sum_xw_x\sigma_x,\qquad
 V=\mathbb EM^2,\qquad
 X=M/\sqrt V,\qquad
 \delta=(3-\mathbb EX^4)/2.
 \tag{1}
\]

Write \(M_i=\sum_{x\in D_i}w_x\sigma_x\) and \(M_S=\sum_{x\in S}w_x\sigma_x\). With \(\mathcal F_S=\sigma(\sigma_x:x\in S)\), define the actual conditional mean and deterministic free variance budget

\[
 Y=\mathbb E[X\mid\mathcal F_S],\qquad
 B=\frac1V\sum_i\langle M_i^2\rangle_{D_i}^{\mathrm f}.
 \tag{2}
\]

The source contribution \(M_S\) is retained in \(Y\); no seam spins or their covariance are discarded. Conditional on \(\mathcal F_S\), the interiors are independent Ising models with the actual signed fields induced by the observed spins.

For every real \(t\),

\[
 \boxed{\quad
 \mathbb E[e^{t(X-Y)}\mid\mathcal F_S]\le e^{Bt^2/2},
 \qquad
 \log\mathbb Ee^{tX}\le \log\mathbb Ee^{tY}+\frac B2t^2.
 \quad}
 \tag{3}
\]

To prove this, keep a boundary configuration fixed. The arbitrary-field comparison of [Ding–Song–Sun, Corollary 1.3](https://arxiv.org/html/2107.09243v3) bounds each truncated covariance in \(D_i\) by its zero-field free two-point function. This remains true after adding any real field \(s w_x\). Because all coefficients of \(M_i\) are nonnegative, summing this entrywise bound gives

\[
 \frac{d^2}{ds^2}\log
       \mathbb E[e^{sM_i}\mid\mathcal F_S]
 \le\langle M_i^2\rangle_{D_i}^{\mathrm f}.
 \tag{4}
\]

Integrating the centered log MGF and multiplying the independent conditional factors proves (3). This use of entrywise covariance comparison does not assert Loewner domination for arbitrary signed sources.

For the critical infinite free state, fix the source, the interiors and their nearest-neighbor shells, and exhaust genuine outer free boxes. Conditional interior laws depend on only those finite shells; all MGFs and moments involved converge at this fixed scale. The same comparison therefore applies to the original state, with \(S\) interpreted as the complement of the finite interiors. It requires no polynomial plus-boundary estimate.

Combine (3) with the Lee–Yang lower bound from the preceding route:

\[
 \log\mathbb Ee^{tX}\ge\frac{t^2}{2}-\frac{\delta t^4}{12}.
 \tag{5}
\]

This gives the finite-field certificate

\[
 \boxed{\displaystyle
 \delta\ge\frac{12}{t^4}
 \left[\frac{1-B}{2}t^2-\log\mathbb Ee^{tY}\right]
 \qquad(t>0).}
 \tag{6}
\]

Thus an actual-exterior replacement of the plus-boundary argument must bound the entire exponential response of \(Y\), not just an average magnitude.

## Second-moment obstruction

The variance decomposition and the conditional bound (4) give

\[
 \operatorname{Var}(Y)
 =1-\mathbb E\operatorname{Var}(X\mid\mathcal F_S)
 \ge1-B,\qquad
 \operatorname{Var}(Y)\le1.
 \tag{7}
\]

Moreover \(Y\) is centered and spin-flip odd. Jensen and ordinary Ising Gaussian domination imply

\[
 \mathbb E|Y|\le1,\qquad
 \mathbb Ee^{tY}\le\mathbb Ee^{tX}\le e^{t^2/2}.
 \tag{8}
\]

The first bound is automatic for every such separator. It contains no non-Gaussianity information.

Put \(C_Y(t)=2t^{-2}\log\mathbb Ee^{tY}\). The exact requirement in (6) is \(C_Y(t)<1-B\) for at least one nonzero \(t\), with a quantitative gap at a controlled \(t\). But

\[
 \lim_{t\to0}C_Y(t)=\operatorname{Var}(Y)\ge1-B.
 \tag{9}
\]

Consequently a second-moment estimate alone cannot make (6) positive. The needed input is a finite-field suppression of the nonlinear exterior response beyond its variance scale. Even replacing \(B\) by the actual averaged conditional variance would only make (9) an equality; it would not create a strict gap.

This is a structural limitation of the proposed annealed comparison, not a proof that (6) can never help the fixed diffuse critical source. A Gaussian exterior response of variance at least \(1-B\) saturates or defeats this particular criterion.

## Counterexample in the actual critical state

There is a sequence of finite nonnegative sources in the exact critical nearest-neighbor \(\mathbb Z^3\) state for which

\[
 \delta_n\longrightarrow0,\qquad
 B_n\longrightarrow b<1,\qquad
 \mathbb E|Y_n|\le1.
 \tag{10}
\]

Therefore the deterministic block bound

\[
 \delta\ge \frac29(1-B)^3/A^2
 \tag{11}
\]

cannot remain valid if \(A\) is replaced by \(\mathbb E|Y|\), even when every interior consists of a single original lattice spin. The example uses sparse sources, so it does not negate the target's fixed smooth macroscopic-source statement.

### Pair packet

Fix two sites \(u=-e_1\) and \(v=e_1\). They are not adjacent and have the same lattice parity. Put

\[
 Z=\sigma_u+\sigma_v,\qquad
 g=G(2e_1),\qquad
 v_0=\mathbb EZ^2=2(1+g).
 \tag{12}
\]

The actual critical coupling is positive and finite. GKS on the length-two path gives \(g>0\), and finite energy gives \(g<1\). Spin algebra gives

\[
 \mathbb EZ^4=8(1+g),\qquad
 \kappa_4(Z)=-4(1+g)(1+3g).
 \tag{13}
\]

Given all other spins, these two spins are independent, because no edge joins them. Their conditional source mean is the finite local function

\[
 T=\tanh\!\left(\beta_c\sum_{y\sim u}\sigma_y\right)
   +\tanh\!\left(\beta_c\sum_{y\sim v}\sigma_y\right).
 \tag{14}
\]

Thus \(T=\mathbb E[Z\mid\sigma_{\{u,v\}^c}]\). Its variance \(\tau^2\) satisfies

\[
 2g\le\tau^2<v_0.
 \tag{15}
\]

For the lower bound, the two conditional spin variances have sum at most two, so total variance gives \(\tau^2\ge v_0-2=2g\). For strictness of the upper bound, each conditional spin variance is at least \(\operatorname{sech}^2(6\beta_c)>0\). Both \(Z\) and \(T\) are centered.

### Widely separated placement

For each \(n\), choose \(n\) translates of the finite packet consisting of \(u,v\) and their nearest neighbors. Their centers can all have even parity and can be spaced sufficiently far apart that their joint spin law differs in total variation from the product of \(n\) copies of the actual one-packet law by at most \(n^{-8}\).

Here is why this placement is available in the prescribed state. Put disjoint large cubes of radius \(R\) around the packets. Conditional on all spins outside one such cube, the packet law lies between its plus and minus boundary laws. The standard monotone coupling gives total-variation distance at most \(C m_{R-2}\) between any such conditional packet law and its unconditional critical law, where \(m_r\) is central plus magnetization. The constant depends only on the fixed packet size. The same bound holds when conditioning on earlier packets, by averaging over the unobserved exterior. A telescoping product comparison gives total error at most \(Cn m_{R-2}\).

Critical continuity supplies \(m_r\to0\). Choose \(R=R_n\) so large that \(Cn m_{R_n-2}\le n^{-8}\), and choose centers, for example, along an even multiple of \(R_n e_2\), far enough apart that the cubes are disjoint. No rate for \(m_r\) is used. The coupling argument is the fixed-finite-packet consequence of critical continuity, not a scale-uniform mixing assumption.

Let \(Z_j,T_j\) denote the translated packet functions and define

\[
 M_n=\sum_{j=1}^n Z_j,\qquad V_n=\mathbb EM_n^2.
 \tag{16}
\]

All \(2n\) source sites have the same lattice parity. Condition on their complement \(S_n\), so every interior is a singleton. The exact conditional mean is

\[
 Y_n=\frac{\sum_jT_j}{\sqrt{V_n}},\qquad
 B_n=\frac{2n}{V_n}.
 \tag{17}
\]

The total-variation error is small enough to compare second and fourth moments: \(|M_n|\le2n\), so their errors are \(O(n^{-6})\) and \(O(n^{-4})\). Under the comparison product law, cumulants add. Hence

\[
 V_n=n v_0+o(1),\qquad
 \delta_n=\frac{1+3g}{2n(1+g)}+o(n^{-1}),\qquad
 B_n\longrightarrow\frac1{1+g}<1.
 \tag{18}
\]

Equations (7)–(8) give \(\mathbb E|Y_n|\le1\) exactly at every \(n\). Applying the false replacement in (11) would therefore give a fixed positive lower bound for \(\delta_n\), contradicting (18).

The example also identifies the missing exponential response. The ordinary iid central limit theorem for the bounded packet vector \((Z,T)\), followed by the total-variation comparison, gives

\[
 (M_n/\sqrt{V_n},Y_n)\ \Longrightarrow\ (Z_\infty,T_\infty),
 \tag{19}
\]

where the pair is centered Gaussian, \(\operatorname{Var}(Z_\infty)=1\), and

\[
 \operatorname{Var}(T_\infty)=q:=\tau^2/v_0
 \ge\frac{g}{1+g}=1-b,\qquad b=\frac1{1+g}.
 \tag{20}
\]

Jensen and Ising Gaussian domination give uniform exponential integrability at every fixed real strength, so \(\log\mathbb Ee^{tY_n}\to qt^2/2\). The limiting bracket in (6) is \((1-b-q)t^2/2\le0\). The actual exterior can therefore retain a Gaussian source-scale fluctuation even while the free interior variance budget is a strict fraction of the full variance.

The source spacing grows with \(n\); these sources have vanishing density in their containing cubes. The statement rules out a source-uniform annealed shortcut. It supplies neither a Gaussian diffuse scaling limit nor a counterexample to the research target.

## Positive tapering at bounded diameter

Let the original diffuse source satisfy the hypotheses of the preceding route:

\[
 \operatorname{supp}w_N\subseteq\Lambda_N,\qquad
 0\le w_{N,x}\le a_0,\qquad
 W_N\ge\kappa N^3.
 \tag{21}
\]

Consider any finite positive allocation \(w_N=\sum_iw_{N,i}\), with \(\operatorname{supp}w_{N,i}\subseteq Q_{N,i}\). The sets may overlap for the following lower bound. Put

\[
 A_N=\frac{\sum_i\langle M_{N,i}\rangle_{Q_{N,i}}^+}{\sqrt{V_N}},
 \qquad
 F_N(L)=\frac1{W_N}
 \sum_{\operatorname{diam}_\infty Q_{N,i}\le LN}\sum_xw_{N,i}(x).
 \tag{22}
\]

For fixed \(L\ge2\), let \(R=\lceil LN\rceil\), and retain the original boundary ratio \(H_R=R^3m_R^2/\chi_R\). Then

\[
 \boxed{\displaystyle
 A_N^2\ge
 \frac{\kappa}{a_0(L+1)^3}\,F_N(L)^2H_R.}
 \tag{23}
\]

For every source site \(x\) assigned to a domain of diameter at most \(LN\), that domain is contained in \(x+\Lambda_R\). Plus-domain comparison therefore gives \(\langle\sigma_x\rangle_{Q_i}^+\ge m_R\). After summing the allocated source mass,

\[
 A_N\ge\frac{F_N(L)W_Nm_R}{\sqrt{V_N}}.
 \tag{24}
\]

The original-source bound \(V_N\le a_0W_N\chi_{2N}\), together with \(W_N\ge\kappa N^3\), \(\chi_R\ge\chi_{2N}\) and \(R\le(L+1)N\), proves (23).

Consequently, bounded \(A_N\) and \(\liminf_NF_N(L)>0\) at any fixed \(L\) force \(H_*<\infty\). The radii \(\lceil LN\rceil\) have bounded gaps; monotonicity of \(m_r,\chi_r\) extends this boundedness to all large integer radii. This conclusion requires no assumption on \(B_N\).

Thus moving positive weight to block interiors or smoothly tapering it cannot remove the wired estimate when a positive source fraction remains in domains of diameter \(O(N)\). If \(H_R\) is merely unbounded, (23) forces \(F_N(L)\to0\) only along subsequences where \(H_R\to\infty\); it does not force vanishing at every scale.

This extends the domain comparison in the predecessor's [fixed-dilation boundary obstruction](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/fixed-dilation-boundary-obstruction.md) to positive allocations and a retained source-mass fraction. It does not treat arbitrary long irregular domains as though their diameter were \(O(N)\).

## Large-buffer Hölder tradeoff

Allow overlapping positive source pieces \(w=\sum_iw_i\), and let \(q_i>0\), \(\sum_iq_i=1\). Hölder in the original infinite state, followed by plus-boundary comparison and GHS in each finite \(Q_i\), proves

\[
 \begin{aligned}
 \log\mathbb Ee^{tM/\sqrt V}
 &\le\sum_iq_i\log
       \mathbb Ee^{tM_i/(q_i\sqrt V)}\\
 &\le A t+\frac{B_{\rm Hol}}2t^2,\\
 A&=\frac{\sum_i\langle M_i\rangle_{Q_i}^+}{\sqrt V},
 \qquad
 B_{\rm Hol}=\frac1V\sum_i
                  \frac{\langle M_i^2\rangle_{Q_i}^{\mathrm f}}{q_i}.
 \end{aligned}
 \tag{25}
\]

This is a valid extension of the MGF certificate to overlapping allocations, but it incurs the displayed Hölder cost. It must not be replaced by the smaller unweighted sum of block variances.

Suppose each \(w_i\) is supported in some translate of \(\Lambda_{r_i}\), and \(Q_i\) contains the matching translate of \(\Lambda_{Lr_i}\), with the same \(L\ge2\) for every piece. Let \(V_i=\mathbb E_\infty M_i^2\). The inherited [uniform free-box variance capture](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/native-component-finite-volume-localization.md#deterministic-free-box-variance-capture-is-unconditional) gives, uniformly over positive sources and radii,

\[
 \langle M_i^2\rangle_{Q_i}^{\mathrm f}
 \ge(1-\rho_L)V_i,\qquad
 \rho_L=\min\{1,C/(L-1)\}.
 \tag{26}
\]

This is a proved free-boundary estimate at the original critical coupling. It uses no plus-boundary decay rate. The covariance Hilbert-space Cauchy–Schwarz inequality gives

\[
 V=\left\|\sum_iM_i\right\|_2^2
 \le\sum_i\frac{\|M_i\|_2^2}{q_i}.
 \tag{27}
\]

Combining (25)–(27) yields

\[
 \boxed{\displaystyle B_{\rm Hol}\ge1-\rho_L.}
 \tag{28}
\]

The conclusion remains true after optimizing the Hölder weights: the optimal variance sum is \((\sum_i\sqrt{\langle M_i^2\rangle_{Q_i}^{\mathrm f}})^2\), and the covariance triangle inequality gives the same lower bound.

Therefore taking buffer dilation \(L\to\infty\) to suppress the plus response destroys a fixed quadratic contraction in this comparison. A certificate with \(B_{\rm Hol}\le1-\varepsilon\) can only occur while \(\rho_L\ge\varepsilon\). This is a quantitative obstruction for the buffered Hölder mechanism, not an assertion about every possible nonlinear overlapping-block argument.

## Remaining route

The actual exterior removes worst-case plus fields at the cost of the exact response \(\log\mathbb Ee^{tY}\). The desired finite-field upper bound in (6) remains unproved for a fixed diffuse critical source. Equations (7)–(9) show why a bound on averaged boundary magnitude or covariance cannot replace it, while the actual-state example shows this distinction can persist at a Gaussian scale.

Positive tapering inside macroscopic domains retains the old wired difficulty by (23). Sending all buffers to infinity has the different and unconditional cost (28). A promising advance would therefore have to exploit the distribution of the physical exterior at nonzero source strength, or introduce an overlapping allocation estimate with less than the Hölder quadratic cost. Neither estimate is established here.

All results retain the original critical state and coupling. The sparse counterexample concerns only an auxiliary source-uniform assertion. No full diffuse limit, positive diffuse defect, or conformal identity is concluded. The new identities and constructions are analytic derivations; no simulation or independent review was used.
