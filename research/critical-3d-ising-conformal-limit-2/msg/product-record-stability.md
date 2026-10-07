# Stability of a source law under added site records

Date: 2026-10-07. The [product-record comparison](product-record-source-independence.md) also controls increments of conditional prediction after an arbitrary complete site-observation record. Together with the native signed-field comparison, it gives mesh-uniform approximation of the full natural Gaussian or erasure plane record by records on finite patches, for every fixed finite source vector in integrated Wasserstein distance. The approximation is uniform on compact strength intervals and remains valid in the presence of another native record.

This removes a spatial tail issue at fixed strength. It does not identify the full record inside a patch with finitely many smooth trace observations, and does not prove microscopic boundary saturation as strength increases after the mesh limit.

Status: complete proof; all equations and limiting passages passed an [independent review](product-record-stability-review.md).

## Increment after a native baseline

Start with a finite Ising law with nonnegative pair couplings. A baseline record \(Y\) is complete and sitewise: given the spins, its site outputs are independent, with an arbitrary channel at each site. Output spaces are standard Borel. Let \(Z\) be another such complete record, whose channel noises are independent of those of \(Y\) given the spins. Both records can include exact reveals or unobserved sites. Write

\[
\mathcal F=\sigma(Y),\qquad \mathcal H=\sigma(Y,Z),
\qquad m_{\mathcal A}(F)=\mathbb E[F\mid\mathcal A].
\]

If \(M=\sum_xw_x\sigma_x\), \(w_x\ge0\), and \(M+F,M-F\) are increasing spin observables, then

\[
\boxed{\quad
\mathbb E|m_{\mathcal H}(F)-m_{\mathcal F}(F)|^2
\le
\mathbb E|m_{\mathcal H}(M)-m_{\mathcal F}(M)|^2
=:\rho_M.
\quad}
\tag{1}
\]

In fact the comparison holds after conditioning on \(Y\). Its posterior is a ferromagnetic Ising law with the actual signed likelihood fields and compatible pins. Conditional on each baseline value, apply the finite product-record comparison to the added channel \(Z\). Its left side is the variance, over \(Z\) at that fixed baseline, of \(m_{\mathcal H}(F)\). Its mean is \(m_{\mathcal F}(F)\). Averaging proves (1). The arbitrary-field scope of the finite comparison is essential here.

For signed linear sources \(U_j=\sum_xb_{j,x}\sigma_x\), choose one positive envelope

\[
w_x\ge\sum_{j=1}^k|b_{j,x}|.
\tag{2}
\]

If \(\varphi\) has coordinate Lipschitz constants at most \(L\), then \(LM\pm\varphi(U)\) are increasing. Therefore

\[
\mathbb E|m_{\mathcal H}(\varphi(U))-m_{\mathcal F}(\varphi(U))|^2
\le L^2\rho_M.
\tag{3}
\]

With distinct coordinate constants \(L_j\), the sharper envelope is \(\sum_x(\sum_jL_j|b_{j,x}|)\sigma_x\). No assumption about independence of the sources is made.

## Gaussian precision increment

For this section the original prior is zero field, and \(G(x,i)\) denotes its two-point function. The baseline remains arbitrary. Add independent Gaussian site records

\[
Z_i=\sqrt{t_i}\sigma_i+N_i,\qquad t_i\ge0,
\qquad
F_i=\sum_xw_xG(x,i).
\tag{4}
\]

Run the additional Brownian experiment \(R_i(u)=u\sqrt{t_i}\sigma_i+W_i(u)\), \(0\le u\le1\), after observing \(Y\). The finite filtering identity gives exactly

\[
\rho_M
=\sum_i t_i\int_0^1
\mathbb E\operatorname{Cov}(M,\sigma_i\mid Y,R[0,u])^2\,du.
\tag{5}
\]

Every intermediate posterior retains the original ferromagnetic couplings and has only added signed fields and pins. The established arbitrary-field covariance comparison bounds
\(0\le\operatorname{Cov}(\sigma_x,\sigma_i\mid Y,R[0,u])\le G(x,i)\).
It follows that

\[
\boxed{\qquad
\rho_M\le D(t):=\sum_i t_iF_i^2.
\qquad}
\tag{6}
\]

This estimate also holds conditionally on every compatible baseline output. Its proof is the same finite Brownian identity and DSS comparison used in [boundary-information](boundary-information.md), equations (6)–(7), now started after a native baseline. No conditional zero-field or conditional GHS assertion is involved. Pins are handled by field limits; deleting pinned sites only decreases the zero-field comparison covariance.

To compare two ordered precision profiles \(s_i\le t_i\), use common Brownian channels \(B_i(v)=v\sigma_i+W_i(v)\). Observing their paths up to \(s_i\) and \(t_i\) gives nested records. Each path has its endpoint as a sufficient statistic, and the later increment is an independent Gaussian site channel of precision \(t_i-s_i\), conditionally on the spins. Thus (6) holds with \(D=\sum_i(t_i-s_i)F_i^2\). This specifies the coupling of the two posterior laws; independently generated terminal records would not give the same comparison.

For profiles not ordered coordinatewise, compare both with the common profile \(\min(s_i,t_i)\), using the same Brownian paths. Two applications of the estimates below and the Wasserstein triangle inequality give stability whenever \(\sum_i|s_i-t_i|F_i^2\to0\).

## Erasure increment

Keep the same zero-field reference \(G\) and arbitrary native baseline. Instead add independent reveals of site \(i\), with probability \(p_i\), retaining both the mask and the revealed spins. Sequentially reveal the sites. At any current native posterior let \(v_i=\operatorname{Var}(\sigma_i)\). When \(v_i>0\), put

\[
d_i=\frac12\left(\mathbb E[M\mid\sigma_i=+1]
                -\mathbb E[M\mid\sigma_i=-1]\right).
\]

DSS finite-change comparison, with an infinite field pinning this site, gives \(0\le d_i\le F_i\), uniformly in the other signed fields and compatible pins. The exact gain from perfectly revealing a binary site is \(v_i d_i^2\). An independent reveal flag therefore gives a gain at most \(p_iF_i^2\), and summing the orthogonal sequential increments yields

\[
\boxed{\qquad \rho_M\le D_{\rm erasure}(p):=\sum_i p_iF_i^2.\qquad}
\tag{6a}
\]

A site already pinned has \(v_i=0\); assign \(d_i=0\), and its gain is zero. Thus no division by its variance or conditioning on its impossible sign is needed. This proof uses the same DSS finite-change statement reconstructed in [boundary-saturation](boundary-saturation.md), equations (6)–(7), with the field change tending to infinity; it does not require a lower finite-energy variance after an arbitrary baseline.

For ordered reveal probabilities \(p_i\le p'_i\), couple masks by shared independent uniforms, and keep the earlier mask flags in the larger observation sigma-field. Conditional on an old nonreveal, the added reveal probability is \((p'_i-p_i)/(1-p_i)\). Averaging its bound over that old event gives

\[
\rho_M\le\sum_i(p'_i-p_i)F_i^2.
\tag{6b}
\]

When \(p_i=1\), its increment is zero. The earlier flags are ancillary once the larger mask and its spins are known, so their retention does not change the larger terminal posterior law. For natural probabilities \(p_i(\alpha)=\min(1,\alpha q_i)\), the dose in (6b) is at most \((\beta-\alpha)\sum_iq_iF_i^2\) for \(\beta\ge\alpha\). This gives the erasure counterpart of the Brownian strength coupling.

## Integrated conditional-law estimate

Assume the zero-field source envelope in (2) satisfies \(\mathbb E M^2\le C<\infty\), with fixed source dimension \(k\). The unconditional signed sources have

\[
\mathbb E e^{vU_j}\le e^{Cv^2/2}.
\tag{7}
\]

This follows by comparison of each even moment with the positive envelope and the zero-field GHS bound. It is not a moment bound under an individual signed-field posterior.

Let \(\nu_{\mathcal A}=\mathcal L(U\mid\mathcal A)\), and let \(W_r\) be Wasserstein distance with Euclidean cost on \(\mathbb R^k\), \(1\le r<\infty\). There is a common modulus

\[
\Omega_{k,r,C}(d)\longrightarrow0\quad(d\downarrow0)
\]

such that, for every baseline and added record satisfying (1),

\[
\boxed{\qquad
\mathbb E W_r(\nu_{\mathcal H},\nu_{\mathcal F})^r
\le \Omega_{k,r,C}(\rho_M).
\qquad}
\tag{8}
\]

In particular, one may replace \(\rho_M\) by the Gaussian bound in (6) or the erasure bound in (6a). The estimate is averaged over the original experiment, uniformly over the choice of baseline; it is not asserted uniformly after conditioning on a baseline value.

Here is a precise modulus. Let \(T_K\) clip coordinates to \([-K,K]\), \(K\ge1\), and let \(N(k,K,\eta)\) be the size of a finite uniform \(\eta\)-net of the Euclidean one-Lipschitz functions on this cube which vanish at the origin, with all net members in that class. Define

\[
T_r(K)=\mathbb E|U-T_KU|^r
\le C_{k,r,C}e^{-K^2/(4C)}
\tag{9}
\]

when \(C>0\). The compact-net argument from the preceding product-record proof now applies to the difference of two conditional expectations. Formula (3) bounds each net member in squared \(L^2\) by \(\rho_M\), so

\[
\mathbb E W_1((T_K)_\#\nu_{\mathcal H},
              (T_K)_\#\nu_{\mathcal F})
\le2\eta+\sqrt{N(k,K,\eta)\rho_M}.
\tag{10}
\]

Both posterior tail terms average to the same prior tail by the tower property. The diameter bound on the cube and the Wasserstein triangle inequality therefore give

\[
\mathbb E W_r(\nu_{\mathcal H},\nu_{\mathcal F})^r
\le3^{r-1}\left[
2T_r(K)+(2K\sqrt{k})^{r-1}
\left(2\eta+\sqrt{N(k,K,\eta)\rho_M}\right)
\right].
\tag{11}
\]

The infimum of the right side with the uniform upper bound (9) defines a nondecreasing modulus \(\Omega\). To see that it tends to zero, first fix \(K,\eta\), send \(d\to0\), then send \(\eta\to0\) and \(K\to\infty\). If \(C=0\), the source vector vanishes. If \(\rho_M=0\), (11) proves exact equality of the two source conditional laws almost surely.

Every fixed degree-\(d\ge1\) polynomial also satisfies

\[
\mathbb E|m_{\mathcal H}(P(U))-m_{\mathcal F}(P(U))|^2
\le C_{P,k,C}\,\omega_d(\rho_M),
\tag{12}
\]

where \(\omega_d(u)=u[\log(e/u)]^{d-1}\) for \(0<u\le1\), \(\omega_d(0)=0\), and \(\omega_d(u)=1\) for \(u>1\). To check this extension, \(P\circ T_K\) has coordinate constants bounded by \(K^{d-1}\sum_\nu|p_\nu|\nu_j\), while its \(L^2\) tail is \(O(e^{-K^2/(8C)})\). The operator \(m_{\mathcal H}-m_{\mathcal F}\) is an orthogonal projection because \(\mathcal F\subset\mathcal H\), hence an \(L^2\) contraction. Choosing \(K\) of order \(\sqrt{\log(1/\rho_M)}\) proves (12). Higher prior moments and interpolation give convergence of these increments in every finite \(L^q\).

No limiting marginal law of the source vector is required for (8) or (12).

## Full natural plane record

Now take the actual nearest-neighbor critical free state, with the existing power-envelope premise

\[
G(x,y)\le C_0(1+|x-y|)^{-2\Delta},
\qquad \frac12<\Delta<1.
\tag{13}
\]

Let \(U_{j,a}=c a^{3-\Delta}\sum_x f_j(ax)\sigma_x\), with fixed compactly supported tests separated from the plane. Choose a compact nonnegative \(h\ge\sum_j|f_j|\), also separated from the plane, and use \(M_a=c a^{3-\Delta}\sum_xh(ax)\sigma_x\), \(c>0\). Its variance is uniformly bounded. For \(i=(0,z)\), the established separated-source estimate is

\[
F_{a,i}\le C_h a^\Delta(1+|az|)^{-2\Delta}.
\tag{14}
\]

At natural precision \(s_{a,i}=\lambda_i c^2a^{2-2\Delta}\), allow any deterministic profile \(0\le\lambda_i\le A<\infty\). Keep any other complete native baseline \(\mathcal R_a\), independent of the added plane noises given the spins. Let \(\mathcal F_{a,R}\) contain this baseline and the plane record on \(|az|\le R\); let \(\mathcal F_{a,\infty}\) contain the baseline and the full countable plane record. These are nested restrictions of the same realization.

The additional plane tail has

\[
\begin{aligned}
D_{a,R}
&=\sum_{|az|>R}s_{a,(0,z)}F_{a,(0,z)}^2\\
&\le C_h A a^2\sum_{|az|>R}(1+|az|)^{-4\Delta}\\
&\le C_h A(1+R)^{2-4\Delta},
\qquad 0<a\le1,\ R\ge1.
\end{aligned}
\tag{15}
\]

The last exponent is strictly negative because \(\Delta>1/2\). Thus

\[
\boxed{\quad
\sup_{\substack{0<a\le1,\ 0\le\lambda_i\le A\\
                  \text{native baselines }\mathcal R_a}}
\mathbb E W_r\!\left(
\mathcal L(U_a\mid\mathcal F_{a,\infty}),
\mathcal L(U_a\mid\mathcal F_{a,R})
\right)^r
\le \Omega_{k,r,C}\!\left(C_h A(1+R)^{2-4\Delta}\right)
\longrightarrow0.
\quad}
\tag{16}
\]

All source tests, \(k,r,A\), and the source-variance bound are fixed before this limit. Independent erasures with probabilities \(p_{a,i}=\min(1,\lambda_i c^2a^{2-2\Delta})\) satisfy the same conclusion because (6a) has \(p_{a,i}\le\lambda_i c^2a^{2-2\Delta}\).

For uniform strengths \(\alpha,\beta\in[0,A]\), let \(\nu_{a,\alpha}\) and \(\nu_{a,\beta}\) be the full-plane posterior laws with the same baseline. The common Brownian coupling and (14) give

\[
D_a(\alpha,\beta)
\le C_h|\alpha-\beta|,
\qquad
\mathbb E W_r(\nu_{a,\alpha},\nu_{a,\beta})^r
\le\Omega_{k,r,C}(C_h|\alpha-\beta|).
\tag{17}
\]

The same statement holds for erasures under the shared-mask coupling in (6b). The baseline can remain arbitrary and unchanged in this comparison. For bounded nonuniform profiles, the corresponding ordered-profile dose is bounded by

\[
C_h a^2\sum_z|\lambda_z-\lambda'_z|
(1+|az|)^{-4\Delta};
\tag{18}
\]

for unordered profiles use their common minimum as described after (6). Equations (12), (15), and (17) also supply the polynomial prediction-increment bounds. In particular the patch approximation is uniform over compact strength intervals, and strength changes have a modulus uniform in mesh and patch size.

## Slab and exhaustion

The same result applies to a fixed slab \(|ai_1|<\epsilon\le\epsilon_0\) when the sources are separated from the larger slab \(|x_1|<\epsilon_0\). Use the distinct natural volume precision \(s_{a,i}=\lambda_i c^2a^{3-2\Delta}\), or independent erasures with probabilities \(\min(1,\lambda_i c^2a^{3-2\Delta})\), and truncate only the transverse coordinate. The source bound (14) is uniform over its normal layers. Counting these layers gives

\[
D^{\mathrm{slab}}_{a,R}
\le C_h A(\epsilon+a)(1+R)^{2-4\Delta}.
\tag{19}
\]

The \(+a\) is retained when all meshes are included; for \(a\le\epsilon\) it can be absorbed into \(2\epsilon\). Thus full native slab records have the same transverse-patch approximation and compact-strength continuity. Plane and slab precisions are not identified with one another.

Every proof starts with finite free boxes and finite records. At fixed mesh and finite source and record sets, free-volume convergence of finite spin marginals passes the prediction inequalities by the bounded squared-loss variational formula. A fixed channel contracts total-variation distance. Clipping and the unconditional moment bound handle the quantitative source observables.

For the full countable plane or slab, increase finite record restrictions at fixed mesh. Conditional expectations converge in \(L^2\); (15) or (19) bounds every finite tail extension uniformly. Applying (10) to the limiting conditional expectations and using the same unconditional tails proves (16) for the countable record. Countable native baselines can be treated first by their finite restrictions and the same martingale argument. No infinite-product likelihood density, relative to white noise or otherwise, is required.

## Relation to coarse screening

The peer [plane-trace theorem](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/plane-trace.md), read together with its complete [review](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/review-plane-trace.md) at commit \(\texttt{d61b33e}\), supplies a measurable actual trace under (13), without a Gaussian premise. Its new uniform normal modulus and same-subsequence joint moment convergence strengthen the earlier trace construction used under the Gaussian branch. They do not identify the microscopic plane sigma-field with the limiting trace sigma-field.

For completeness, (1) identifies exactly what would be sufficient for a source-law saturation upgrade. Let \(B\) be the full microscopic separator, and let \(Y\) be generated from \(B\) by a complete site channel. Then \(m_{Y,B}(F)=m_B(F)\). Taking \(Z=B\) in (1) gives

\[
\mathbb E|m_B(F)-m_Y(F)|^2
\le\mathbb E|m_B(M)-m_Y(M)|^2.
\tag{20}
\]

Thus a vanishing positive-envelope saturation error automatically lifts, by (11), to the full fixed finite source law. Equation (20) is an implication, not a newly obtained estimate making its right side small for informative records.

The spatial tail (16) controls an additional distant part of the same native record. It does not remove fine information from a retained patch. Conditioning first on an arbitrary coarse linear combination is not covered by the arbitrary-baseline clause: its likelihood need not factor by site, and its quadratic Gaussian penalty can alter pair couplings with negative signs. Likewise, (17) is uniform on fixed compact strength intervals, not as strength tends to infinity after the mesh limit. A microscopic saturation estimate remains necessary for fixed bulk sources at positive normal distance.

The nearest inherited [fixed-strength plane source theorem](source-filtering-anchor.md) proves convergence to the full linear predictor under the hypothetical Gaussian branch, in its stated exponent range. The [bulk source theorem](bulk-hessian-control.md) supplies the corresponding fixed-volume result. Their continuum projection limits do not state the mesh-uniform, arbitrary-baseline conditional-law estimate (16). The tail bound here uses the existing DSS filtering mechanism; the addition is its conditional incremental formulation and the uniform full-source-law consequence. The result needs no Gaussian premise or source-law subsequence. The power envelope remains conditional; no new exponent, strict four-point deficit, or microscopic screening conclusion is proved.
