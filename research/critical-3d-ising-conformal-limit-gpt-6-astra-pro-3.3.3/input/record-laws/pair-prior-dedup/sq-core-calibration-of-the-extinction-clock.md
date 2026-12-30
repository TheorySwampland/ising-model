# SQ core calibration of the original source-extinction clock

> 第87批采用（2026-10-08 UTC）：CIC1–CIC18 已通过 review_native_initial_cost 的[完整独立非作者审稿](../../../work/review-sq-core-calibration-of-the-extinction-clock.md)。冻结正文逐字保留；CIC19? 的后期有限高度质量仍未证明。原 SQ、原全 Gaussian 与源对概率的边界见[来源审计](../../sq-core-height-source-audit.md)。

Ising 3.3.3; new author continuation, 2026-10-08 UTC. Author: current_six_degree_continuation. Root requested the original-law amplitude investigation and the distinction between initial and late normalization. This draft is separate from the frozen RHC cycle note and from the completed XC independent review. A new nonauthor review is pending.

On the already selected SQ radii, the original first-color extinction clock has a positive mass with its four physical marks in four prescribed mutually separated macroscopic boxes, an unmatched actual remaining-graph bridge, and a query origin in one fixed macroscopic cube. On this entire source sector the initial response height is uniformly bounded. The original source-pair frequency is also bounded below. The result removes an initial remote-source explanation for this part of the clock mass. It does not bound the response height at the distinguished later query, truncate the total response uniformly in scale, or prove a positive original-record capture probability.

## 1. The unchanged critical experiment and adopted inputs

Use the critical free nearest-neighbor Ising state on \(\mathbb Z^3\), with the exact fixed coupling \(\beta_c>0\), and put \(t=\tanh\beta_c\). For each real \(R>0\),
\[
 w_i=\exp[-|i|_2^2/(2R^2)],\quad
 X=\sum_iw_i\sigma_i,\quad
 G_{ij}=E\sigma_i\sigma_j,\quad
 F_i=\sum_jw_jG_{ij},\quad
 \lambda=F_0,\quad V=EX^2=\sum_iw_iF_i,\quad
 \delta=\frac{3V^2-EX^4}{2V^2}.
 \tag{CIC1}
\]
All are the full infinite-state quantities. In particular, the source is not restricted to the boxes introduced below.

The original SP/SE/KS law \(\mu_R\) selects ordered physical marks with
\[
 \pi_R(a,b)=\frac{w_aw_bG_{ab}}V,
 \tag{CIC2}
\]
then independent full integer currents of sources \(a\triangle b,\varnothing\). Their synchronous NS parity exploration uses its fixed vertex and incident-edge orders. At each query it reveals both colors on the same chosen edge, and stops when both original residual source sets are empty. Let \(H_k=\mathbb Z^3\setminus F_k\) be the actual graph with the queried edges removed, \(S_{j,k}\) the actual original residual sources, and \(u_k\) the charged query origin. No current or remaining graph is resampled. Every full integer-current and repeated physical-mark channel is retained.

For feasible histories write \(g_H(A)=E_H\sigma_A\), where the spin product cancels repeated physical labels modulo two. Define, before query \(k<\tau\),
\[
 r_k^{xy}=\frac{g_{H_k}(S_{1,k}\triangle x\triangle y)}
                  {g_{H_k}(S_{1,k})},\quad
 d_k^{xy}=r_k^{xy}-E(r_{k+1}^{xy}\mid\mathcal F_k)\ge0,\quad
 z_k=\frac1V\sum_{x,y}w_xw_y r_k^{xy}.
 \tag{CIC3}
\]
The states and responses are frozen after \(\tau\). These are the existing SE/KS responses. Their nonnegative drift includes the shifted numerator of an originally infeasible branch; such a numerator is not canceled against a zero original normalizer. Infinite partition functions are not used. Every denominator on an actual history is positive.

For a nonnegative predictable test \(f\), use exactly XC's finite positive clock measure
\[
 \mathcal K_R(f)=
 \frac1V E_{\mu_R}\sum_{k<\tau}\sum_{x,y}w_xw_y d_k^{xy}
 f(a,b,x,y,\mathcal F_k,e_k).
 \tag{CIC4}
\]
Let \(\Lambda_R\) be its four-mark marginal, and let \(\ell=1-V_{H_\tau}(w)/V\). The complete critical passage in KS and the P23 ME coefficientwise identity give
\[
 \begin{gathered}
 \Xi_R(a,b,x,y)=\pi_R(a,x)\pi_R(b,y)+\pi_R(a,y)\pi_R(b,x),\\
 0\le\Xi_R-\Lambda_R,\qquad
 (\Xi_R-\Lambda_R)(1)=2\delta-E_{\mu_R}\ell\le2\delta,\qquad
 0\le E_{\mu_R}\ell\le\delta .
 \end{gathered}
 \tag{CIC5}
\]
This is the established comparison of a four-mark marginal. There is no domination asserted on the joint colored-history law.

A bridge means a bridge of \(H_k\), not of the sampled current union. When removing \(e_k=u_kv_k\) separates its component into \(U\ni u_k\) and \(W\ni v_k\), set \(r_j=|S_{j,k}\cap U|\bmod2\). The anchored source sets on \(U,W\) are
\((S_{j,k}\cap U)\triangle r_j\{u_k\}\) and
\((S_{j,k}\cap W)\triangle r_j\{v_k\}\).
The bridge is matched if the two colors' anchored sets agree on both sides, and unmatched otherwise. This is a predictable property. Nonbridges have zero loss. The adopted XC20 and XC24 estimates are
\[
 \mathcal K_R(u_k\notin Q_{MR})\le 6C_{\rm CT}/M+\delta,\qquad
 \mathcal K_R(\mathrm{matched})\le t^{-2}\delta,
 \quad Q_s=[-s,s]^3\cap\mathbb Z^3,
 \tag{CIC6}
\]
for the stated fixed-model thresholds \(R\ge R_{\rm CT}\), \(M\ge M_{\rm CT}\). The complete-component spatial estimate is already paid in XC; no new component theorem is claimed here.

## 2. The same SQ calibrates the full Gaussian normalizer

Write \(g(r)=G(0,re_1)\). The adopted SQ9--SQ12 select integers \(n_j\to\infty\), one finite \(C_{\rm rec}\), and \(\eta_{\rm SQ}>0\), with
\[
 R_j=\lfloor n_j/16\rfloor,\quad h_j=g(n_j),\quad
 g(r)\le C_{\rm rec}h_j
       \left(\frac{n_j+1}{r+1}\right)^{3/2}
       \ (0\le r\le n_j),\quad
 h_j\ge\eta_{\rm SQ}(n_j+1)^{-3/2}.
 \tag{CIC7}
\]
Zero and repeated radii have already been removed. The bounded-amplitude alternative uses quasirecords, so no additional sequence of strict new records is imposed. The two MMS directions used in SQ are
\(g(|z|_1)\le G(0,z)\le g(|z|_\infty)\), with decreasing \(g\). They apply to the original infinite state, not to \(H_k\).

Fix this same \(R=R_j\ge8\), \(n=n_j\), \(h=h_j\). Then
\[
 \boxed{\quad c hR^3\le\lambda_R\le C hR^3.\quad}
 \tag{CIC8}
\]
For the lower bound, every \(z\in Q_R\) satisfies \(|z|_1\le3R\le n\), so \(G(0,z)\ge h\), and \(w_z\ge e^{-3/2}\). For the upper bound, shell \(r\) has at most \(26(r+1)^2\) points and \(w_z\le e^{-r^2/(2R^2)}\). On \(r\le n\), CIC7 gives
\[
 \sum_{|z|_\infty\le n}w_zG(0,z)
 \le C h(n+1)^{3/2}\sum_{r=0}^{n}
               (r+1)^{1/2}e^{-r^2/(2R^2)}
 \le C hR^3.
\]
Here \(n+1\le16(R+1)\) and the last sum is at most \(CR^{3/2}\). On \(r>n\), upper MMS and axial monotonicity give \(G(0,z)\le g(r)\le h\); the remaining Gaussian sum is at most \(CR^3\). Thus no past-record bound is used beyond its endpoint, and no unproved forward power law is needed. The onsite shell is included.

The usual full Gaussian comparisons, recorded explicitly in RC5, are
\[
 0<F_i\le\lambda,\qquad F_i\ge\lambda w_i,\qquad
 c\lambda R^3\le V\le C\lambda R^3 .
 \tag{CIC9}
\]
For completeness, the upper row bound follows from the nonnegative discrete Gaussian Fourier transform and the positive spectral measure of the translation-invariant spin covariance. Evenness gives the lower bound directly:
\[
 F_i=w_i\sum_zG(0,z)w_z\cosh(i\cdot z/R^2)\ge w_i\lambda .
\]
Then \(\lambda\sum_iw_i^2\le V\le\lambda\sum_iw_i\), and both Gaussian sums have order \(R^3\). CIC9 holds for every sufficiently large real \(R\); the use of \(h\) in CIC8 is restricted to the selected SQ radii.

For every pair \(u,v\in Q_R\), including \(u=v\), lower MMS now gives
\[
 G_{uv}\ge g(n)=h\ge c\,\lambda/R^3,
 \qquad |u-v|_1\le6R\le n.
 \tag{CIC10}
\]
For pairs in that cube with \(|u-v|_\infty\ge R/4\), upper MMS and CIC7 additionally give \(G_{uv}\le C h\). Therefore
\[
 cR^{-6}\le\pi_R(u,v)\le CR^{-6}
 \quad
 (u,v\in Q_R,\ |u-v|_\infty\ge R/4).
 \tag{CIC11}
\]
Every constant in CIC8--CIC11 is independent of \(j,u,v,\delta_R\), but may depend on the already fixed model and \(C_{\rm rec}\).

## 3. Four prescribed boxes retain positive original clock mass

Use the following subsets of the lattice; the displayed interval endpoints need not be integers:
\[
 \begin{aligned}
 D_a&=[-7R/8,-5R/8]\times[-R/8,R/8]^2\cap\mathbb Z^3,\\
 D_x&=[-3R/8,-R/8]\times[-R/8,R/8]^2\cap\mathbb Z^3,\\
 D_y&=[R/8,3R/8]\times[-R/8,R/8]^2\cap\mathbb Z^3,\\
 D_b&=[5R/8,7R/8]\times[-R/8,R/8]^2\cap\mathbb Z^3.
 \end{aligned}
 \tag{CIC12}
\]
All four boxes lie in \(Q_R\), each contains at least \((R/8)^3\) sites for \(R\ge8\), and every two points from different boxes are at sup-norm distance at least \(R/4\). In particular, all six physical pair distances are macroscopically separated. Integer rounding does not reduce that real-coordinate gap.

By CIC11 there is a fixed \(p_*>0\) such that
\(\pi_R(D_i,D_j)\ge p_*\) for every two distinct boxes in CIC12. Let
\(E_R=\{a\in D_a,b\in D_b,x\in D_x,y\in D_y\}\) and
\(\beta_*=2p_*^2>0\). The exact pairing formula, with its original \(V\) throughout, gives
\[
 \Xi_R(E_R)
 =\pi_R(D_a,D_x)\pi_R(D_b,D_y)
  +\pi_R(D_a,D_y)\pi_R(D_b,D_x)
 \ge\beta_*.
 \tag{CIC13}
\]
This uses products in the explicit reference measure only; it assumes no independence of the four marks or queries under \(\mathcal K_R\).

Let \(\mathcal G_{R,M}\) require \(E_R\), an unmatched actual remaining-graph bridge, and \(u_k\in Q_{MR}\). It is predictable. Combining CIC5, CIC6 and CIC13 proves
\[
 \boxed{\quad
 \mathcal K_R(\mathcal G_{R,M})
 \ge\beta_*-(3+t^{-2})\delta_R-6C_{\rm CT}/M .
 \quad}
 \tag{CIC14}
\]
There is no Gaussian mark-tail term here: the four boxes are fixed inside \(Q_R\).

Choose once and for all
\[
 M_*\ge\max(M_{\rm CT},1,24C_{\rm CT}/\beta_*),\qquad
 \delta_*=\frac{\beta_*}{4(3+t^{-2})},\qquad b_*=\beta_*/2 .
\]
For every sufficiently large radius on this same SQ with \(\delta_R\le\delta_*\),
\[
 B_R=\frac1V\sum_{k<\tau}\sum_{x,y}w_xw_y d_k^{xy}
                     \mathbf1_{\mathcal G_{R,M_*}},
 \qquad E_{\mu_R}B_R\ge b_*>0 .
 \tag{CIC15}
\]
Thus the conclusion applies eventually along any vanishing-deficit subsequence of the existing SQ. It does not put an arbitrary hypothetical bad-scale sequence into this SQ.

## 4. Initial height and source frequency, with the later gap retained

For every original source pair \(a,b\in Q_R\), the initial response is
\[
 z_0(a,b)=\frac{\sum_{x,y}w_xw_y
                     E(\sigma_a\sigma_b\sigma_x\sigma_y)}
                    {VG_{ab}} .
\]
The all-label Lebowitz four-point bound, summed with the positive full source, and CIC9--CIC10 imply
\[
 1\le z_0(a,b)
 \le1+\frac{2F_aF_b}{VG_{ab}}
 \le H_*<\infty .
 \tag{CIC16}
\]
The lower bound is ordinary GKS. The upper bound uses
\(F_aF_b\le\lambda^2\),
\(V\ge c\lambda R^3\), and \(G_{ab}\ge c\lambda/R^3\).
For example, \(H_*=1+2/(c_Vc_G)\) works when \(V\ge c_V\lambda R^3\) and \(G_{ab}\ge c_G\lambda/R^3\) denote these two lower bounds. The height bound is uniform in every actual source pair in \(Q_R\), not just an average over them. If \(a=b\), \(z_0=1\) and the original clock stops at zero. Such channels remain in all defining identities, although the positive rectangle \(E_R\) deliberately selects four distinct marks.

The sector in CIC15 also has genuine original source frequency:
\(\pi_R(D_a,D_b)\ge p_*\).
More precisely, put \(m_R(a,b)=E_{\mu_R}(B_R\mid a,b)\). It vanishes outside \(D_a\times D_b\). The existing ME16 bound, or the nonnegative SE/KS compensated response, gives
\[
 0\le m_R(a,b)\le H_*,\qquad
 E_{\pi_R}m_R\ge b_*,
 \qquad
 \pi_R\{m_R(a,b)\ge b_*/2\}\ge b_*/(2H_*).
 \tag{CIC17}
\]
For the last inequality, the contribution where \(m_R<b_*/2\) is at most \(b_*/2\), and on its complement \(m_R\le H_*\). This is a positive original probability for a set of source pairs with positive conditional mean response. It is not a positive original probability for a realized current record with \(B_R\) bounded below.

Indeed, \(z_k\) is a nonnegative supermartingale under each original source-pair law. CIC16 and the finite-horizon maximal inequality give only
\[
 P_{\mu_R}\!\left(\sup_{k\ge0}z_k>H\,\middle|\,a,b\right)
 \le H_*/H \qquad(a,b\in Q_R).
 \tag{CIC18}
\]
Pass to the countable supremum by increasing the deterministic query horizon. This ordinary-probability upper bound does not control the mass of the extinction clock on those rare high-response prefixes.

The remaining condition for this sector is a positive finite-height clock mass, for example the existence of constants \(H<\infty\), \(b>0\), independent of the selected radii, with
\[
 \mathcal K_R\!\left(\mathcal G_{R,M_*}\mathbf1_{\{z_k\le H\}}\right)
 \ge b .
 \tag{CIC19?}
\]
Nothing above proves CIC19?. Its \(z_k\) is evaluated in the actual graph \(H_k\) at the distinguished query, not in the original lattice. Applying original-lattice MMS to \(H_k\), replacing its residual source by the initial pair, or reading CIC18 as a clock-weighted tail estimate would each be an unjustified step. The separate frozen RHC finite-cycle obstruction concerns precisely the insufficiency of initial-height and geometric-tail controls in a broader graph class; it is not a counterexample to CIC19? in the present critical, full Gaussian, macroscopically separated, small-deficit setting.

## 5. Limits, provenance, and scope

All NS and response identities are first established in finite connected free graphs with the original physical labels, then passed through true free outer boxes at a fixed \(R\). KS supplies almost surely finite complete critical source components and the shifted-source killed-tail passage at fixed labels; summability of the unchanged Gaussian source restores the physical source and observer sums at that fixed \(R\). XC's spatial clock estimate uses the corresponding fixed-\(R,M\) passage. Only after the actual infinite law and its full source/target sums are restored are translation invariance, MMS, the Gaussian Fourier comparison, and the selected SQ envelope used. A finite outer boundary is never made part of the remaining-graph cut, and no outer box is fixed to a multiple of a growing \(R\).

The boxes in CIC12 restrict a nonnegative test of the original marked clock. They do not truncate \(w\) in \(V,\lambda,F,z_k\), reset a current source, or resample the NS law. Arbitrarily repeated source and target labels are present in the imported identities and finite-to-infinite passage. The separated sector is selected afterwards. No moment or current convergence uniform in \(R\), no whole-current total-variation convergence, and no fixed-\(R\) killed-tail estimate upgraded to uniform integrability is used.

The original SQ construction and MMS envelope belong to [SQ](../../../work/square-root-plane-contacts.md) and its [complete review](../../../work/review-square-root-plane-contacts.md). The Gaussian bounds and use of the same SQ in the original complete-current geometry were explicitly checked in 3.3.5 [RC](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/original-component-riesz-capacity.md) and its complete review. The exact original NS law, recurrence and critical passage belong to 3.3.1 SP/SE/KS; the sharper coefficientwise mark comparison used in CIC5 belongs to 3.3.1 [P23 ME](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/ns-marked-extinction-localization.md), with its complete P23 review. The predictable spatial and unmatched budgets remain [XC](../../original-q-space-root-moments/pcc-amplitude-source-preparation/sources/localized-source-extinction-clock.md), including its complete independent review. Their immutable paths, byte identities, actual reading scope and canonical-to-frozen binding are recorded separately.

This note's application is the joint calibration of prescribed separated core boxes, positive original clock mass, uniformly bounded initial response and positive source frequency. The scalar shell sums, ordinary GKS/Lebowitz inequalities, cross-pairing formula and existing NS mechanisms are not claimed as new. No whole-repository or literature priority claim is made. The author was the earlier independent reviewer of XC; that historical review is an input and is not a new independent vote for this continuation. No checker, simulation or numerical approximation of \(\beta_c\) was used. All prior frozen objects remain unchanged.

The late response-height budget, scale-uniform amplitude truncation, positive retained-potential or stopped-capacity mean, a uniform non-Gaussian Binder floor, and the original unique non-Gaussian conformal scaling-limit target remain open.
