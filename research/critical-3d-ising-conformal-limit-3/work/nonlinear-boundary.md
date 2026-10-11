# Microscopic strictness in the nonlinear boundary response

Date: 2026-10-12. Continuation baseline: \(\texttt{6b374e4b}\). The [entry](../ENTRY.md) and [target](../input/problem.md) were reread in full. This note pursues finite-strength improvement of the actual-exterior comparison in [boundary response](boundary-response.md).

The strict covariance bound obtained by retuning one spin yields an explicit nonlinear correction to the conditional free-variance budget. The main result here is that this entire correction vanishes uniformly at every fixed magnetic strength for growing cubic interiors in the actual critical model. Combining with the preceding unconditional defect amplification extends its vanishing to the full strength window of order \(\delta_N^{-1/2}\), in curvature units. Thus this particular microscopic strictness cannot produce a nonvanishing improvement at fixed strength. The theorem does not assert that the full conditional susceptibility loss vanishes.

## Exact strictness

Let \(D\) be a finite ferromagnetic Ising graph, with arbitrary finite signed fields \(h\). Denote its zero-field free two-point function by \(G_D\), and write \(m_x=\langle\sigma_x\rangle_h\), \(v_x=1-m_x^2\). Then

\[
 0\le\operatorname{Cov}_h(\sigma_x,\sigma_y)
 \le G_D(x,y)\min\{v_x,v_y\}.
 \tag{1}
\]

Here is the short retuning proof, with the field law retained. The binary regression slope

\[
 b_y=\tfrac12\bigl(
       \langle\sigma_y\mid\sigma_x=1\rangle_h
       -\langle\sigma_y\mid\sigma_x=-1\rangle_h\bigr)
 \tag{2}
\]

does not depend on the field at \(x\), and \(\operatorname{Cov}_h(\sigma_x,\sigma_y)=v_xb_y\). Retune only that field so that \(\langle\sigma_x\rangle=0\). Its variance then equals one, and the retuned covariance equals \(b_y\). [Ding–Song–Sun, Corollary 1.3](https://arxiv.org/html/2107.09243v3) gives \(b_y\le G_D(x,y)\). Interchange \(x,y\), and use FKG for the lower bound. Diagonal pairs satisfy (1) as well. This retuning argument is also used in the predecessor's conditional linear-mask comparison; no claim of novelty is made for (1).

Now use the actual separator setting of [the magnetic information theorem](separator-information.md). A finite positive source is normalized by its original-state variance,

\[
 M=\sum_xw_x\sigma_x,\qquad
 V=\mathbb EM^2,\qquad X=M/\sqrt V.
 \tag{3}
\]

The disjoint interiors \(D_i\) have no edges between them. The observed set contains their neighboring shells and every source vertex outside their union. For exterior value \(\eta\), write \(m_{i,x}^{\eta}(s)\) for the conditional mean with its actual signed boundary fields and added field \(s w_x/\sqrt V\). Put

\[
 F_i(x)=\sum_{y\in D_i}w_yG_{D_i}(x,y),\qquad
 B=\frac1V\sum_i\langle M_i^2\rangle_{D_i}^{\mathrm f},
 \qquad
 K_\eta(s)=\log\mathbb E[e^{sX}\mid\eta].
 \tag{4}
\]

Contracting (1), with \(w_xw_y\ge0\), gives the sharpened bound

\[
 \begin{aligned}
 K_\eta''(s)&\le B-D_\eta^{\max}(s),\\
 D_\eta^{\max}(s)
 &=\frac1V\sum_i\sum_{x,y\in D_i}
 w_xw_yG_{D_i}(x,y)
 \max\{m_{i,x}^{\eta}(s)^2,m_{i,y}^{\eta}(s)^2\}.
 \end{aligned}
 \tag{5}
\]

The simpler one-endpoint sum

\[
 D_\eta(s)=\frac1V\sum_i\sum_{x\in D_i}
                  w_xF_i(x)m_{i,x}^{\eta}(s)^2
 \tag{6}
\]

satisfies \(D_\eta\le D_\eta^{\max}\le2D_\eta\). Thus both endpoint versions have the same asymptotic question.

For \(t\ge0\), integrating (5) gives

\[
 K_\eta(t)\le
 tY(\eta)+\frac B2t^2
 -\int_0^t(t-s)D_\eta^{\max}(s)\,ds,
 \qquad Y=\mathbb E[X\mid\eta].
 \tag{7}
\]

This is an actual signed-boundary statement. It does not replace the conditional law by a zero-field law; the latter appears only in the deterministic comparison kernels \(G_{D_i}\).

## Uniform disappearance in growing cubes

Return to the specified critical infinite free state on \(\mathbb Z^3\). Let the unchanged diffuse positive source obey

\[
 \operatorname{supp}w_N\subseteq\Lambda_N,\qquad
 0\le w_{N,x}\le a_0,\qquad W_N\ge\kappa N^3.
 \tag{8}
\]

Let every interior be a translate of \(\Lambda_r\), with

\[
 1\le r\le N,\qquad \sum_i|D_i|\le C_0N^3.
 \tag{9}
\]

The source on the separator remains observed exactly. Write \(m_\ell=\langle\sigma_0\rangle_{\Lambda_\ell}^{+}\), and use the original infinite-state susceptibilities \(\chi_r=\sum_{x\in\Lambda_r}G(x)\). All constants below depend only on \(a_0,\kappa,C_0\) and the fixed model.

For \(1\le\ell\le r\) and \(T\ge0\), the following uniform bound holds:

\[
 \boxed{\displaystyle
 \sup_{\eta,\ |s|\le T}D_\eta^{\max}(s)
 \le C\left[
 \frac{\ell+1}{r+1}+m_\ell^2+
 \frac{T^2\chi_N}{N^3}\right].}
 \tag{10}
\]

In particular, with \(\ell=\lfloor\sqrt r\rfloor\), \(r=r_N\to\infty\), and fixed \(T\),

\[
 \boxed{\displaystyle
 \sup_{\eta,\ |s|\le T}D_\eta^{\max}(s)
 \le C\left[r_N^{-1/2}
       +m_{\lfloor\sqrt{r_N}\rfloor}^2+\frac{T^2}{N}\right]
 \longrightarrow0.}
 \tag{11}
\]

No power envelope, exponent existence, or bounded boundary-to-bulk ratio is assumed.

**Proof.** In each interior, the actual signed boundary fields lie between those from all-minus and all-plus exterior spins. Field monotonicity and spin flip therefore give

\[
 |m_{i,x}^{\eta}(s)|\le m_{i,x}^{+}(|s|).
 \tag{12}
\]

The right side includes both the plus boundary and nonnegative source field \(|s|w/\sqrt{V_N}\). GHS along this positive field and the free covariance upper comparison imply

\[
 m_{i,x}^{+}(|s|)
 \le m_{i,x}^{+}(0)+\frac{|s|F_i(x)}{\sqrt{V_N}},
 \qquad F_i(x)\le a_0\chi_{2r}.
 \tag{13}
\]

If \(x\) is farther than \(\ell\) from the complement of \(D_i\), then \(x+\Lambda_\ell\subset D_i\), so plus-domain monotonicity gives \(m_{i,x}^{+}(0)\le m_\ell\). The union of the remaining boundary layers has at most \(CN^3(\ell+1)/(r+1)\) sites. On those layers use the trivial bound \(|m|\le1\); elsewhere use (13). Equations (6), (8) and (9) then give

\[
 \sup_{\eta,\ |s|\le T}D_\eta(s)
 \le C\frac{N^3\chi_{2r}}{V_N}
 \left[
 \frac{\ell+1}{r+1}+m_\ell^2+
 \frac{T^2\chi_{2r}^2}{V_N}\right].
 \tag{14}
\]

The original source comparison \(V_N\asymp N^3\chi_N\), the sliding infrared bound \(\chi_{2r}\le C\chi_N\) for \(r\le N\), and \(D_\eta^{\max}\le2D_\eta\) prove (10). The infrared bound also gives \(\chi_N\le CN^2\). Critical continuity gives \(m_\ell\to0\), proving (11). The source comparison and primary-source scope of these inputs are recorded in [the original block scale proof](current-route.md#critical-block-scale). QED.

The estimate holds uniformly over all signed exterior configurations, including values rare under the original or magnetically tilted law. Therefore averaging under a changed physical exterior law cannot make the displayed correction nonvanishing.

For fixed \(T\), (11) also gives

\[
 \sup_{\eta,\ 0\le t\le T}
 \int_0^t(t-s)D_\eta^{\max}(s)\,ds=o(1).
 \tag{15}
\]

The geometry can be realized in every finite outer free box containing the source, the interiors and their neighboring shells. At fixed \(N,r\), the conditional interior Gibbs kernels and the bounds above are independent of the outer boundary. Exhaust that outer box before taking \(N\to\infty\); there is no joint outer-volume/mesh limit assumption.

## Full defect strength window

The sharper form (10) applies to growing strengths whenever \(T_N^2\chi_N/N^3\to0\). In particular it applies throughout the natural Lee–Yang window determined by the original physical defect.

The preceding [unconditional amplification](current-route.md#unconditional-amplification) proves

\[
 \frac{\delta_NW_N^2}{V_N}\longrightarrow\infty.
 \tag{16}
\]

Since \(W_N\asymp N^3\) and \(V_N\asymp N^3\chi_N\), this implies

\[
 \frac{\chi_N}{N^3\delta_N}\longrightarrow0.
 \tag{17}
\]

Thus for every fixed \(c>0\), every \(r_N\to\infty\) with \(r_N\le N\), and \(T_N=c/\sqrt{\delta_N}\), equation (10) yields

\[
 \boxed{\displaystyle
 \sup_{\eta,\ |s|\le c/\sqrt{\delta_N}}
                   D_\eta^{\max}(s)\longrightarrow0.}
 \tag{18}
\]

On a vanishing-defect branch this strength window diverges. Uniformly for its positive strengths,

\[
 \int_0^t(t-s)D_\eta^{\max}(s)\,ds=o(t^2).
 \tag{19}
\]

For growing \(t\), (19) is a relative quadratic-scale statement. The integral need not converge to zero in absolute value. At each fixed \(t\), (15) supplies that stronger conclusion.

This combination shows that retaining both endpoint magnetizations in (1), or weighting them with the actual tilted exterior, cannot change the leading quadratic information bounds on this entire window through the displayed strictness term alone.

## Actual tilted response and its direction

There is a complementary lower bound on the same correction under the physical magnetic experiment \(P_t=e^{tX-K(t)}P\). Write \(F(x)=\sum_yw_yG(x,y)\) for the full-state source potential and

\[
 \Lambda=\frac1{V^2}
       \sum_i\sum_{x\in D_i}w_xF_i(x)F(x)^2.
 \tag{20}
\]

For \(0\le s\le t\), monotonicity of the magnetic field gives \(P_t^S\succeq P_s^S\). The conditional mean \(m_{i,x}^{\eta}(s)\) is increasing in \(\eta\). Hence its average under \(P_t^S\) is at least the nonnegative full-state magnetization under \(P_s\); Jensen then bounds its squared average.

The positive-source expansion, GKS and Gaussian MGF domination give the elementary full-state bound

\[
 \langle\sigma_x\rangle_{P_s}
 =\frac{\mathbb E[\sigma_xe^{sX}]}{\mathbb Ee^{sX}}
 \ge s e^{-s^2/2}\frac{F(x)}{\sqrt V}.
 \tag{21}
\]

Indeed all odd-source coefficients in the numerator are nonnegative, and its first one is \(sF(x)/\sqrt V\). Combining these observations proves

\[
 \mathbb E_{P_t^S}D_\eta(s)\ge s^2e^{-s^2}\Lambda.
 \tag{22}
\]

Integrating (5) with the forward conditional entropy weight \(s\) yields

\[
 \mathbb E_{P_t^S}
 D(P_t(\,\cdot\mid S)\Vert P(\,\cdot\mid S))
 \le \frac B2t^2-\Lambda\int_0^t s^3e^{-s^2}\,ds.
 \tag{23}
\]

The entropy chain rule therefore strengthens a lower bound on the information carried by the actual exterior. It supplies no upper bound on \(\log\mathbb Ee^{tY}\). This sign is essential: reducing conditional uncertainty makes the boundary more informative.

For the diffuse cubic setup, \(F(x)\le C\chi_N\), \(F_i(x)\le C\chi_{2r}\), and \(V_N\asymp N^3\chi_N\), so

\[
 0\le\Lambda_N\le C\frac{\chi_{2r}}{N^3}
 \le C\frac{\chi_N}{N^3}\longrightarrow0.
 \tag{24}
\]

Thus even this explicit positive averaged correction is microscopic at fixed strength. Equations (18)–(19) address the whole endpoint correction, not just this lower bound.

## Remaining collective quantity

The true conditional susceptibility can be substantially smaller than its free comparison. Equation (5) only identifies one nonnegative part of that loss. Define the remaining collective deficit

\[
 R_\eta(s)=B-K_\eta''(s)-D_\eta^{\max}(s)\ge0.
 \tag{25}
\]

The vanishing theorem does not bound \(R_\eta(s)\) from above, and does not show that the conditional law is approximately Gaussian. It proves that microscopic endpoint means provide an asymptotically negligible part of any order-one loss in this setup.

A useful finite-strength suppression estimate must therefore control collective conditional correlations or the nonlinear exterior MGF itself. The pointwise strict DSS bound, even averaged under the exact physical tilt and integrated over the full defect strength window, does not provide that estimate. No positive diffuse defect or conformal scaling limit is proved here.

The finite retuning inequality was reused with its original arbitrary-field scope. The uniform cubic estimate and its combination with unconditional defect amplification are the substantive deductions of this batch. Their proof is analytic; no simulation, extra independent review, or source-uniform sparse counterexample is used.
