# A susceptibility-scale window for the actual thermal response

**Unit:** Ising 3.3.9. **Batch:** 05. **Status:** analytic derivation; review status is recorded in [the handoff](../msg/thermal-scale.md). The complete target remains [the prescribed critical conformal limit](../input/problem.md).

This note varies the actual nearest-neighbor coupling from \(\beta_c\) to \(\beta\le\beta_c\). Its thermal parameter is the coefficient of the original edge energy, not a source-square tilt. It proves a quantitative window in which the original critical field, its signed Schwartz moments, and its actual localized magnetic responses are stable. It supplies no positive fourth amplitude or critical exponent.

## 1. Main scalar budget and the original temperature window

Fix a nonzero \(f\in C_c^\infty(\mathbb R^3)\), \(f\ge0\). For every sufficiently large **real** \(N\), let
\[
 w_N(x)=f(x/N),\qquad M_N=\sum_xw_N(x)\sigma_x,
 \qquad n=\lceil N\rceil.
\]
Every \(\chi_n\) in this note is the truncated susceptibility of the **original critical zero-field infinite free state**:
\[
 G_c(x)=\langle\sigma_0\sigma_x\rangle_{\beta_c}^{\mathrm f},
 \qquad \chi_n=\sum_{|x|_\infty\le n}G_c(x).
 \tag{TS1}
\]
Set
\[
 V_N=\langle M_N^2\rangle_{\beta_c}^{\mathrm f},\qquad
 v_{N,R}(\beta)=\langle M_N^2\rangle_{\Lambda_R,\beta}^{\mathrm f},
 \qquad s_N(\beta)=(\beta_c-\beta)\chi_n.
 \tag{TS2}
\]
The finite variance uses the same source and the genuine free restriction of the original nearest-neighbor graph, with every retained edge coupling equal to \(\beta\). The field coefficient, when present, is \(h w_N(x)\), without an extra factor of \(\beta\).

There are constants \(C_f,L_f,N_f<\infty\), independent of \(N,R,\beta\), such that for every real \(N\ge N_f\), every integer \(R\ge L_fN\), and every \(0\le\beta\le\beta_c\),
\[
 \boxed{
 0\le d_{N,R}(\beta):=1-\frac{v_{N,R}(\beta)}{V_N}
 \le \min\!\left\{1,
 C_f\left[\frac NR+s_N(\beta)\frac RN\right]\right\}.
 }
 \tag{TS3}
\]
The two terms have distinct origins: the already controlled critical outer boundary, and the accumulated response to the actual change of edge coupling. In particular, the constant in the second term grows **linearly** in \(R/N\), rather than quadratically or with the number of vertices.

Let \(V_N(\beta)=\langle M_N^2\rangle_{\beta}^{\mathrm f}\) in the infinite free state at \(\beta\). Monotone free-volume convergence and optimization of the auxiliary radius give
\[
 \boxed{
 0\le\delta_N(\beta):=1-\frac{V_N(\beta)}{V_N}
 \le\min\{1,C_f\sqrt{s_N(\beta)}\}.
 }
 \tag{TS4}
\]
Thus every temperature schedule satisfying
\[
 (\beta_c-\beta(N))\chi_{\lceil N\rceil}\longrightarrow0
 \quad\text{as real }N\longrightarrow\infty
 \tag{TS5}
\]
preserves the critical source variance to relative error tending to zero. No correlation-length exponent, magnetization upper amplitude, or Binder bound is assumed. This is a sufficient window, not a claim that it has the optimal thermal scaling.

## 2. A finite response lemma retaining the actual magnetic law

Consider two finite zero-field pair ferromagnets on the same vertex set, with edge coefficients \(0\le J_e^-\le J_e^+<\infty\), free boundary, and the same \(w\ge0\). Write
\[
 F_u^+=\langle M\sigma_u\rangle_{J^+,0},\quad
 v_\pm=\langle M^2\rangle_{J^\pm,0},\quad
 L_\pm(h)=\langle e^{hM}\rangle_{J^\pm,0},\quad
 m_\pm(h)=\partial_h\log L_\pm(h).
\]
Then, for all \(h\ge0\),
\[
 \begin{aligned}
 0\le v_+-v_-&\le
       2\sum_{e=uv}(J_e^+-J_e^-)F_u^+F_v^+,\\
 0\le m_+(h)-m_-(h)&\le
       2h\sum_{e=uv}(J_e^+-J_e^-)F_u^+F_v^+,\\
 0\le\log L_+(h)-\log L_-(h)&\le
       h^2\sum_{e=uv}(J_e^+-J_e^-)F_u^+F_v^+.
 \end{aligned}
 \tag{TS6}
\]
The sum is over physical unordered edges once. It also permits a zero original coefficient and hence edge addition.

### Proof

Interpolate \(J_e(t)=J_e^-+t(J_e^+-J_e^-)\). At zero field,
\[
 \partial_{J_{uv}}\langle M^2\rangle
 =\operatorname{Cov}(M^2,\sigma_u\sigma_v)
 =2F_uF_v+\kappa_4(M,M,\sigma_u,\sigma_v).
 \tag{TS7}
\]
GKS makes the derivative nonnegative. The fourth-Ursell sign for nonnegative smearing makes it at most \(2F_uF_v\). Each \(F_u\) is nondecreasing in every nonnegative coupling by GKS, so it is bounded above by \(F_u^+\) along the interpolation. This proves the first line of TS6. It is the nonlocal edge-weighted version of the exact derivative already used in [magnetic-amplitude.md](magnetic-amplitude.md), MA3; the stronger microscopic insertion constant in that note is not needed here.

At the actual field \(h w\), let \(m_u=\langle\sigma_u\rangle_h\) and \(C_{Mu}=\operatorname{Cov}_h(M,\sigma_u)\). The product-cumulant identity gives
\[
 \partial_{J_{uv}}m_w(h)
 =\kappa_3(M,\sigma_u,\sigma_v)_h
      +m_u C_{Mv}+m_v C_{Mu}.
 \tag{TS8}
\]
GKS makes the left side nonnegative; GHS makes the first term on the right nonpositive. The same GHS inequality, integrated along the positive source ray, gives
\[
 0\le C_{Mu}\le F_u,\qquad 0\le m_u\le hF_u.
\]
Thus TS8 is at most \(2hF_uF_v\). Integrating the edge interpolation proves the second line of TS6; integrating in \(h\), with \(L_\pm(0)=1\), proves the third. All derivatives hold the field coefficient \(h\) fixed. The proof never replaces the tilted FK measure by its zero-field law, and it never uses a matrix covariance order on a graph with cycles.

## 3. The source convolution costs one power of the outer radius

The critical inputs already reconstructed and reviewed in [boundary-scale.md](boundary-scale.md), BS16–BS19, are
\[
 G_c(z)\le C\frac{\chi_n}{n^2|z|_\infty}
       \quad(|z|_\infty\ge6n),\qquad
 \chi_m\le C(m/n)^2\chi_n\quad(m\ge n\ge1),
 \tag{TS9}
\]
and
\[
 c_fN^3\chi_n\le V_N\le C_fN^3\chi_n,\qquad
 \sum_xw_N(x)\le C_fN^3,\qquad
 0\le V_N-v_{N,R}(\beta_c)\le C_fV_N\frac NR.
 \tag{TS10}
\]
The primary input behind TS9 is the nearest-neighbor MMS comparison and sliding infrared bound of Aizenman–Duminil-Copin, [arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), Proposition 5.1 and Theorem 5.6. Their applicable statements cover \(d>2\) and the critical endpoint; no four-dimensional triviality assertion is imported. The finite reflection input in TS10 is the previously audited Camia–Jiang–Newman covariance comparison, [arXiv:2011.02814v2](https://arxiv.org/pdf/2011.02814v2), equation (58). This batch reuses those proved inputs and does not claim a new reconstruction of their complete proofs.

For the original source put
\[
 F_N(u)=\sum_xw_N(x)G_c(u-x).
\]
There is a constant depending only on \(f\) such that
\[
 \boxed{
 F_N(u)\le C_f\chi_n\left(1+\frac{|u|_\infty}{N}\right)^{-1},
 \qquad
 \sum_{u\in\Lambda_R}F_N(u)^2
       \le C_fN^2R\chi_n^2\quad(R\ge N).
 }
 \tag{TS11}
\]

To verify the first estimate with all real scales, fix \(a\ge1\) with \(\operatorname{supp}f\subset\Lambda_a\), and take a fixed \(A\ge\max\{2a,24\}\). Since \(N\le n\le2N\) for \(N\ge1\), if \(|u|_\infty\ge AN\) and \(w_N(x)>0\), then
\[
 |u-x|_\infty\ge |u|_\infty/2\ge6n.
\]
TS9 and the source-mass bound give \(F_N(u)\le C_fN\chi_n/|u|_\infty\). If \(|u|_\infty<AN\), then
\[
 F_N(u)\le\|f\|_\infty\chi_{\lceil(A+a)N\rceil}
       \le C_f\chi_n
\]
by the fixed-ratio case of TS9. Enlarging \(C_f\) on the fixed inner region proves the pointwise form in TS11. The integer shell \(|u|_\infty=k\) has at most \(C(k+1)^2\) vertices. Shells with \(k\le N\) contribute at most \(CN^3\chi_n^2\); every shell with \(N<k\le R\) contributes at most \(CN^2\chi_n^2\). This proves the second estimate. Neither an annular lower bound nor existence of a critical power is used.

Apply the first line of TS6 in \(\Lambda_R\), with \(J^+=\beta_c\), \(J^-=\beta\). GKS gives \(F_{N,R}^{\beta_c}(u)\le F_N(u)\). The maximum degree is six, so
\[
 \begin{aligned}
 0\le v_{N,R}(\beta_c)-v_{N,R}(\beta)
 &\le2(\beta_c-\beta)\sum_{e=uv\subset\Lambda_R}F_N(u)F_N(v)\\
 &\le6(\beta_c-\beta)\sum_{u\in\Lambda_R}F_N(u)^2\\
 &\le C_f(\beta_c-\beta)N^2R\chi_n^2.
 \end{aligned}
 \tag{TS12}
\]
After division by the lower bound on \(V_N\) in TS10, this is \(C_fs_N(\beta)R/N\). Add the critical boundary loss in TS10 to prove TS3.

For every fixed \(N,\beta,R\), free-volume monotonicity gives \(V_N(\beta)\ge v_{N,R}(\beta)\). Thus TS3 bounds \(\delta_N(\beta)\) for every admissible auxiliary \(R\); it is not necessary to differentiate an infinite-volume expectation. If \(0<s_N(\beta)\le L_f^{-2}\), choose
\[
 R=\left\lceil\frac{N}{\sqrt{s_N(\beta)}}\right\rceil.
 \tag{TS13}
\]
Then \(R\ge L_fN\), \(N/R\le\sqrt{s_N}\), and
\(s_NR/N\le\sqrt{s_N}+s_N/N\le2\sqrt{s_N}\).
The remaining range is covered by \(\delta_N\le1\) after enlarging the constant. If \(s_N=0\), the two infinite-state laws coincide. This proves TS4 with the stated real-scale quantifier.

The two magnetic lines of TS6 give, at the **same** field \(h=t/\sqrt{V_N}\),
\[
 \boxed{
 \begin{aligned}
 0\le\frac{m_{N,R}^{\beta_c}(t/\sqrt{V_N})
                -m_{N,R}^{\beta}(t/\sqrt{V_N})}{\sqrt{V_N}}
       &\le C_f t\,s_N(\beta)\frac RN,\\
 0\le\log L_{N,R}^{\beta_c}(t/\sqrt{V_N})
                -\log L_{N,R}^{\beta}(t/\sqrt{V_N})
       &\le C_f t^2\,s_N(\beta)\frac RN.
 \end{aligned}}
 \quad t\ge0.
 \tag{TS14}
\]
These are finite-free actual response bounds for every positive field, with the original critical variance kept fixed. They do not assert a temperature monotonicity of a separately variance-normalized susceptibility or cumulant.

## 4. The window controls a common coupling of the whole field

Fix the same type of nonnegative reference \(\psi\in C_c^\infty\) as in [joint-boundary-response.md](joint-boundary-response.md), at least one on a cube, and define
\[
 \Gamma_N^2=\left\langle\left(\sum_x\psi(x/N)\sigma_x\right)^2
                    \right\rangle_{\beta_c}^{\mathrm f},\qquad
 X_N^\beta=\Gamma_N^{-1}\sum_{x\in\mathbb Z^3}\sigma_x^\beta\delta_{x/N},
 \tag{TS15}
\]
where \(\sigma^\beta\) has its actual infinite free law. Every temperature uses this **same original** \(\Gamma_N\). Also set
\[
 Y_{N,R}^\beta=\Gamma_N^{-1}
           \sum_{x\in\Lambda_R}\sigma_x^{\beta,R,\mathrm f}\delta_{x/N}.
\]
Write
\[
 \rho(u)=(1+|u|_2^2)^{-2},\qquad
 \|T\|_{\mathcal H_q}=\|\rho T\|_{H^{-q}(\mathbb R^3)},\qquad q>3/2.
 \tag{TS16}
\]
There are constants depending on \(q,\psi\) such that, for \(R\ge4N\), couplings exist with
\[
 \boxed{
 \begin{aligned}
 E\|X_N^{\beta_c}-Y_{N,R}^\beta\|_{\mathcal H_q}^2
 &\le C_q\left[\frac NR+s_N(\beta)\frac RN\right],\\
 E\|X_N^{\beta_c}-X_N^\beta\|_{\mathcal H_q}^2
 &\le C_q\left[\frac NR+s_N(\beta)\frac RN\right].
 \end{aligned}}
 \tag{TS17}
\]
In each line the coupling is a single coupling of the field marginals, valid simultaneously for all signed Schwartz probes. In particular,
\[
 \boxed{
 W_{2,\mathcal H_q}(\mathcal L(X_N^{\beta_c}),\mathcal L(X_N^\beta))^2
 \le C_q\min\{1,\sqrt{s_N(\beta)}\}.
 }
 \tag{TS18}
\]

### Uniform convolution bound for the noncompact envelope

The extra point requiring proof beyond the compact-source calculation is that its constant remains independent of the inner support radius. Let
\[
 a_N(x)=\rho(x/N),\qquad
 F_N^\rho(u)=\sum_xa_N(x)G_c(u-x).
\]
The sum converges since \(a_N\in\ell^1\). The following bounds have constants independent of \(R\):
\[
 \sum_xa_N(x)\le CN^3,\qquad
 F_N^\rho(u)\le C\chi_n\left(1+\frac{|u|_\infty}{N}\right)^{-1},
 \qquad
 \sum_{u\in\Lambda_R}(F_N^\rho(u))^2\le CN^2R\chi_n^2.
 \tag{TS19}
\]
Here \(a_N(x)\le C(1+|x|_\infty/N)^{-4}\). Sampled dyadic shells prove its mass bound.

For \(r=|u|_\infty\ge24N\), split the convolution into three disjoint parts. On \(|x|_\infty\le r/2\), TS9 and the mass bound give \(CN\chi_n/r\). On \(|x|_\infty>r/2\) and \(|x-u|_\infty\le2r\), the weight is at most \(C(N/r)^4\), and the correlation sum is at most
\(\chi_{\lceil2r\rceil}\le C(r/N)^2\chi_n\); this part is at most \(C\chi_n(N/r)^2\). On the remaining region, put \(z=x-u\). Then \(|z|_\infty>2r\) and \(|x|_\infty\ge|z|_\infty/2\), so TS9 bounds the summand by
\(C\chi_nN^2|z|_\infty^{-5}\). Summing integer shells gives another \(C\chi_n(N/r)^2\). Since \(r\ge N\), these three bounds prove the desired far estimate.

For \(|u|_\infty<24N\), the portion \(|x|_\infty\le60N\) is at most \(\chi_{\lceil84N\rceil}\le C\chi_n\). Beyond that cube, \(|u-x|_\infty\ge|x|_\infty/2\ge6n\), and the same \(|x|^{-5}\) sum is at most \(C\chi_n\). This proves the near estimate. The square-sum statement in TS19 follows from the same integer-shell count as TS11.

### The simultaneous coloring and its variance budget

On a finite outer free graph \(H\supset\Lambda_R\), take the stronger law at \(\beta_c\). For the weaker law use either coupling \(\beta\) on the induced \(\Lambda_R\) and zero elsewhere, or coupling \(\beta\) on all of \(H\). Use the deterministic envelope
\[
 a_{N,R}(x)=\rho(x/N)\mathbf1_{\{|x|_\infty\le\lfloor R/2\rfloor\}}.
 \tag{TS20}
\]
The monotone FK coupling and the maximal-envelope-color construction in JB8–JB9 of [joint-boundary-response.md](joint-boundary-response.md) apply to both pairs of ordered coupling vectors. To make the simultaneous claim explicit: if the small clusters inside a large cluster have envelope masses \(a_i\), choose a maximal one, with mass \(a_k\), and give the large cluster its sign. For every deterministic complex source \(b\) with \(|b_x|\le a_{N,R}(x)\), its cluster difference has conditional second absolute moment at most
\[
 (A-a_k)^2+\sum_{i\ne k}a_i^2
 \le A^2-\sum_i a_i^2,\qquad A=\sum_i a_i.
\]
All such sources use this same choice of signs. Averaging yields the variance-difference bound for every \(b\) simultaneously; no entrywise covariance comparison is being promoted to a matrix inequality.

For either weaker model that variance difference is bounded above by
\[
 \begin{aligned}
 V_c^\infty(a_{N,R})-v_{\beta,R}(a_{N,R})
 &=\big[V_c^\infty(a_{N,R})-v_{c,R}(a_{N,R})\big]
   +\big[v_{c,R}(a_{N,R})-v_{\beta,R}(a_{N,R})\big]\\
 &\le C\Gamma_N^2\frac NR
       +C(\beta_c-\beta)N^2R\chi_n^2\\
 &\le C\Gamma_N^2\left[\frac NR+s_N(\beta)\frac RN\right].
 \end{aligned}
 \tag{TS21}
\]
The first term is exactly the integrable-envelope reflection estimate JB11, whose constant is independent of \(R/N\). The second follows from TS6 and TS19, since the truncated envelope convolution is no larger than \(F_N^\rho\). The reference comparison \(\Gamma_N^2\asymp N^3\chi_n\) is the fixed-probe variance comparison; the use of \(\lceil N\rceil\) instead of \(\lfloor N\rfloor\) changes only its constant.

Set \(b_x=a_{N,R}(x)e^{-i\xi\cdot x/N}\). TS21 controls the second moment of the Fourier transform of the weighted inner field difference, uniformly in \(\xi\), in one coupling. Tonelli and
\((2\pi)^{-3}\int(1+|\xi|^2)^{-q}d\xi<\infty\)
give the corresponding \(\mathcal H_q\) bound.

For completeness, tails also remain uniform in temperature. Every finite or infinite free covariance at \(\beta\le\beta_c\) is bounded by \(G_c\). On the dyadic shell of radius \(2^jN\), TS9 and \(\Gamma_N^2\asymp N^3\chi_n\) imply that an envelope bounded by \(C2^{-4j}\) has normalized \(L^2\) source norm at most \(C2^{-3j/2}\). Minkowski therefore gives
\[
 \left\|\Gamma_N^{-1}
  \sum_{|x|_\infty>R/2}\rho(x/N)e^{-i\xi\cdot x/N}\sigma_x
 \right\|_2\le C(R/N)^{-3/2},
 \tag{TS22}
\]
uniformly in \(\xi\) and in all the stated marginals; masked finite-box tails obey the same bound. Fourier integration and the triangle inequality in \(L^2(\Omega;H^{-q})\) add a squared cost \(C(N/R)^3\), absorbed in \(CN/R\) for \(R\ge4N\). This proves TS17 in finite outer volume uniformly in that volume.

Now fix \(N,\beta,R\) before exhausting \(H\). Extend its finite spin configurations by independent spins outside \(H\). Product-space compactness gives a subsequential limit of the coupled configurations with the two prescribed free marginals. At this fixed \(N\), the map to the \(\rho\)-weighted distribution is continuous into \(H^{-q}\): its deterministic norm tail is bounded by a constant times \(\Gamma_N^{-1}\sum_{x\notin H}\rho(x/N)\), which tends to zero. Thus TS17 passes to the required field laws. This argument neither constructs an infinite FK coloring rule nor differentiates an infinite bulk expectation.

Optimize \(R\) as in TS13 for sufficiently small positive \(s_N\). If \(s_N=0\), use the identical coupling of the two infinite laws. If \(s_N\) is bounded below, use the uniformly bounded marginal \(\mathcal H_q\) second moments (the same shell estimate from the innermost shell onwards). These observations prove TS18.

## 5. Signed moments and actual localized response in the window

Fix real Schwartz probes \(f_1,\ldots,f_k\). For a fixed decay index \(p>5/2\), write
\[
 p_p(f)=\sup_u(1+|u|_\infty)^p|f(u)|,
 \qquad Q(f)=p_p(f)+\|f/\rho\|_{H^q}.
\]
GKS expansion followed by the positive-source Lee–Yang coefficient estimate gives uniformly in \(\beta\le\beta_c\), including every finite free comparator,
\[
 E|X_N^\beta(f)|^{2k}
 \le(2k-1)!![C_p p_p(f)^2]^k,
 \tag{TS23}
\]
Equivalently one may replace the bracket by \(C_pQ(f)^2\). The latter is the form used below. This is the unchanged proof of JB18–JB19: absolute source weights are used before applying the positive-source estimate, so no Taylor-coefficient implication from an arbitrary ordered MGF is assumed.

Telescoping a product in the common coupling from TS18 and applying Cauchy–Schwarz and the marginal moment bounds yields
\[
 \boxed{
 \left|E\prod_{i=1}^kX_N^{\beta_c}(f_i)
             -E\prod_{i=1}^kX_N^\beta(f_i)\right|
 \le C_{k,p,q}\min\{1,s_N(\beta)^{1/4}\}
          \prod_{i=1}^kQ(f_i).
 }
 \tag{TS24}
\]
For the finite comparator in TS17, replace the rate by
\([N/R+s_NR/N]^{1/2}\).

The integral identity for an exponential difference, followed by Cauchy–Schwarz, proves the same rate locally uniformly for the joint entire MGFs
\(E\exp(\sum_i z_iX_N^\beta(f_i))\), with constants depending on the fixed probes and the compact set of complex arguments. The bound is precisely the argument of JB21 with its \(L^2\) coupling cost replaced by TS17 or TS18. Cauchy's integral formula gives the same statement for every fixed derivative.

In particular, for a fixed real \(g\in\mathcal S\), use the actual localized tilt
\[
 d\mu_{N,\beta}^{g}
 =\frac{e^{X_N^\beta(g)}}{E e^{X_N^\beta(g)}}\,d\mu_\beta^{\mathrm f}.
 \tag{TS25}
\]
The source is absolutely summable for each fixed \(N\). Its field coefficient is \(g(x/N)/\Gamma_N\), and its normalizer is at least one. Include \(g\) among the probes in the joint MGF comparison, differentiate at its real tilt, and divide by the controlled normalizers. All fixed signed response moments, including magnetization and connected susceptibility, then have the rate in TS24. A bounded Lipschitz field functional obeys the same rate with a constant times \(\operatorname{Lip}F+\|F\|_\infty\), by the coupling argument of JB23. The physical FK law is tilted in each marginal; it is not held fixed at zero field. Spatially constant fields over growing physical regions are outside this fixed-Schwartz-source assertion.

Consequently TS5 gives the same field limit points, the same full-family convergence whenever either family converges, and the same fixed signed mixed-moment limits in the stated common normalization. These are transfer statements. They do not prove that either family has a unique limit or that \(\Gamma_N\) is asymptotic to a fixed pure power.

## 6. A sharper scalar entire comparison

For the fixed positive compact probe of Section 1, scalar normalization can be handled more sharply than the simultaneous field coupling. Let \(U\) have the stronger source law divided by \(\sqrt{V_N}\), and \(Z\) the weaker source law with this **same** denominator. The weaker law may be the finite \((\beta,R)\) law or the infinite \(\beta\) free law. Put
\[
 EU^2=1,\qquad EZ^2=q_0=1-d>0,\qquad Y=Z/\sqrt{q_0},
 \tag{TS26}
\]
where \(d\) is respectively \(d_{N,R}(\beta)\) or \(\delta_N(\beta)\).

The size-biased scalar cluster coloring of BS23a–BS23c in [boundary-scale.md](boundary-scale.md) works for these ordered edge coefficients and yields \(E[U\mid Z]=Z\). For clarity, inside a large cluster with nonnegative small masses \(a_i\), choose its inherited sign from small cluster \(i\) with probability \(a_i/\sum a_j\), independently of colors. The conditional expected large source equals the sum of the small signed source masses. Large clusters still have independent fair marginal signs. At fixed \(N\), compactness of the finite joint source laws passes this martingale relation through free-volume exhaustion. This coloring is source-specific; the simultaneous field result above used a different, maximal-envelope coloring.

The general stop-loss bound proved in the companion [complement-response.md](complement-response.md) is, for \(d>0\),
\[
 |E e^{zU}-E e^{zZ}|
 \le2|z|^2d\exp\!\left[
       (\operatorname{Re}z)^2+|\operatorname{Re}z|
                         \sqrt{2\log(2/d)}\right].
 \tag{TS27}
\]
That note owns the complete call-function proof. Its inputs are \(E[U\mid Z]=Z\), symmetry, and the variance-one Gaussian exponential proxy for the stronger law. The two branches arrived at the stop-loss approach independently; this manuscript uses the companion's stated common-scale constant and does not present a second independent proof or review of that result.

The normalization correction is explicit. The original positive source satisfies \(EY^{2j}\le(2j-1)!!\). Its symmetry and entire Taylor series give
\[
 \begin{aligned}
 |E e^{zY}-E e^{zZ}|
 &\le\sum_{j\ge1}(1-q_0^j)
                \frac{|z|^{2j}EY^{2j}}{(2j)!}\\
 &\le\frac{d|z|^2}{2}e^{|z|^2/2},
 \end{aligned}
 \tag{TS28}
\]
using \(1-q_0^j\le jd\). Thus, with the continuous value zero assigned at \(d=0\),
\[
 \boxed{
 \sup_{|z|\le T}|E e^{zU}-E e^{zY}|
 \le\mathcal E_T(d):=
 \frac52T^2d\exp\!\left[T^2+T\sqrt{2\log(2/d)}\right].
 }
 \tag{TS29}
\]
At fixed \(T\), this is \(d^{1-o(1)}\) as \(d\downarrow0\). On the imaginary axis, the previous exact martingale and scaling argument is sharper:
\[
 |E e^{itU}-E e^{itY}|\le t^2d.
 \tag{TS30}
\]
The already proved fourth stop-loss bound likewise gives
\[
 |K_U-K_Y|\le\min\{2,\Psi(d)\},\qquad
 \Psi(d)=12d[1+\log(2/d)],\quad\Psi(0)=0.
 \tag{TS31}
\]
There is no cumulant monotonicity assumption in TS28–TS31.

For the original infinite \(\beta\) source, TS4 and TS29 give locally uniform entire stability at rate \(s_N^{1/2-o(1)}\) as \(s_N\downarrow0\). This notation states a modulus: for each fixed \(T\) and each \(0<\eta<1/2\), the error is \(O_{f,T,\eta}(s_N^{1/2-\eta})\). It does not assert a new critical power law. The same rate controls each fixed variance-normalized actual scalar magnetic response. Indeed for real \(t\ge0\), \(L_U,L_Y\ge1\) and \(0\le L_Y'/L_Y\le t\). Cauchy's formula on the circle of radius one centered at \(t\), contained in \(|z|\le t+1\), yields
\[
 \left|\frac{L_U'(t)}{L_U(t)}-
              \frac{L_Y'(t)}{L_Y(t)}\right|
 \le(1+t)\mathcal E_{t+1}(d).
 \tag{TS32}
\]
For every fixed higher response order, first compare the corresponding derivatives of \(L\) by Cauchy's formula, then use the finite rational expression for derivatives of \(\log L\) at the real point. Its denominators are powers of \(L(t)\ge1\), and its numerator moments are uniformly bounded at fixed \(t\). No zero-free complex neighborhood of a changing size is assumed.

## 7. What this advances and what it leaves unpaid

The independent new scale input is the actual edge-coupling budget TS3, including its linear outer-radius cost, and its simultaneous field extension TS17–TS18. It can be combined with any genuinely established finite **subcritical** certificate that uses the same source and satisfies the displayed radius/temperature budget. For example, the existing fourth transfer implies
\[
 K_N^{\mathrm{critical}}
 \ge\left[\frac{12}{T^4}-\Psi(d_{N,R}(\beta))\right]_+
 \quad\text{if }y_{1,N,R}^{\beta}\le T.
 \tag{TS33}
\]
Here the finite first Lee–Yang zero is normalized by \(v_{N,R}(\beta)\), and the premise must hold in the **same** finite box and at that actual \(\beta\). Formula TS33 is a consequence of the previous zero/fourth certificate, not a proved finite zero bound. This note does not use an unverified monotonicity theorem for weighted first zeros.

The narrow window TS5 also does not place the source in a many-correlation-length central-limit regime. No estimate of \(N/\xi(\beta(N))\) is proved here. A subcritical Gaussian theorem with its own scale hypotheses cannot be imported without checking those hypotheses against TS5. Similarly, a fixed positive response loss or a fixed bounded first zero within this window remains an independent missing amplitude input.

The peer B10 notes of Ising 3.3.6 were read at remote commit `205d2deda8d003773817f2ba3f8a9941df5731fd`, with exact intake scopes in [the handoff](../msg/thermal-scale.md). Their positive thermal tensor is differentiated under \(e^{\lambda X^2}\), not under the original edge-energy parameter used here. Their dominant-source covariance theorem is a valid different source class. For the present diffuse \(w_N\), its deterministic dominance condition eventually fails; even its doubled-coupling deletion criterion fails because that deleted graph's variance is at least \(\sum_{x\ne o}w_N(x)^2\ge c_fN^3-C_f\), uniformly in the chosen site, while \(w_N(o)^2\le\|f\|_\infty^2\). Neither peer result is being used as a hidden diffuse-source amplitude or bulk-temperature theorem.

The full problem still requires a fixed pure-power normalization, a unique all-real-mesh distributional limit with all Schwartz mixed moments, a positive non-Gaussian amplitude, OS regularity and clustering, smooth separated kernels, and full Möbius covariance. This batch proves a quantitative stability neighborhood for those original observables and a route for transferring a future finite nonlinear certificate; it establishes none of the remaining existence or conformal assertions by itself.
