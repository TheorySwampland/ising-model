# Full-target linear squares in quantitative finite source windows

Publication navigation: [FWQ batch report](../../../../../../output/continuation-full-predictor-window-moments-2026-10-09.md) · [complete nonauthor review](../../../../../../work/review-full-target-linear-square-in-logarithmic-windows.md) · [four exact frozen originals](../../../../../full-predictor-window-intake/frozen-manuscripts.json). Only this navigation was added; frozen author/reviewer text and historical status remain unchanged.

Ising 3.3.3. FWQ-v1, 2026-10-09 UTC. Sole new-proof author: review_native_initial_cost (NI). The coordinating root requested a bounded investigation of the full-target predictor's missing fourth-moment payment and later requested a precise finite-window manuscript; root supplied no new proof step or repair. This is an author candidate pending complete independent nonauthor review. No old manuscript, review, path or reference has been changed.

NQ6 already approximates the full raw-even posterior by the centered square of the actual optimal linear predictor of the window-supported source. NQ26 explicitly leaves the corresponding square of the full-target optimal predictor open for general near-complete windows. This note pays that particular difference for deterministic finite spatial windows whose original source tail decreases sufficiently fast. The payment uses a fixed-coupling covariance lower bound, the correct absolute-coefficient subGaussian proxy, and a variance-sensitive fourth-moment estimate. It does not assume a sign for regression coefficients or for an inverse covariance matrix.

## 1. One original experiment, and the precise upgrade

Use the original zero-field critical nearest-neighbor free Ising state on the cubic lattice, with the fixed finite coupling \(\beta_c\), and put
\[
 w_x=e^{-|x|^2/(2R^2)},\quad
 X=\sum_xw_x\sigma_x,\quad V=EX^2,\quad
 \lambda=(G*w)_0,\quad q_x=w_x/\lambda,\quad
 S_x=\sqrt{q_x}\sigma_x,\quad u_x=\sqrt{\lambda w_x},\quad
 K=\operatorname{Cov}(S).
 \tag{FWQ1}
\]
Here \(G_{xy}=E\sigma_x\sigma_y\), \(R\ge1\) may be real, and the source, variance and precision calibration never change with the observer. The inherited WS/NQ calibration is
\[
 0\preceq K\preceq\mathrm{Id},\qquad
 1\le\ell_R:=\lambda\sum_xw_x/V\le\ell_*<\infty,\qquad
 G*w\le\lambda,\qquad V\ge c\lambda R^3 .
 \tag{FWQ2}
\]
The fixed critical infrared estimate is \(G_{xy}\le C_{\rm IR}/(1+|x-y|_\infty)\), with one constant independent of \(R\). Its role below is only a finite spatial row-sum bound. It is the same adopted input recorded in UT1; no new infrared theorem is asserted.

Let \(I\) be a deterministic finite set. At each finite \(t\ge0\), observe the actual physical coordinates
\[
 Z_i=\sqrt t\,S_i+N_i\quad(i\in I),\qquad
 \mathcal O_{t,I}=\sigma(Z_i:i\in I),
 \quad X_I=\sum_{i\in I}w_i\sigma_i,\quad
 X_o=X-X_I,\quad r_I=EX_o^2/V .
 \tag{FWQ3}
\]
The \(N_i\)'s are independent standard Gaussians independent of the spins. Define \(Q_{t,I}=E[X^2-V\mid\mathcal O_{t,I}]\). Let \(\mathcal L^{\rm in}_{t,I}\) and \(\mathcal L^{\rm full}_{t,I}\) be the orthogonal projections of \(X_I\) and \(X\), respectively, onto the same deterministic linear span of these outputs. Their actual normal equations are
\[
 \begin{split}
 b^{\rm in}&=(\mathrm{Id}+tK_I)^{-1}K_Iu_I,&
 \mathcal L^{\rm in}&=\sqrt t\,b^{\rm in}\cdot Z_I,\\
 b^{\rm full}&=(\mathrm{Id}+tK_I)^{-1}\Pi_I Ku,&
 \mathcal L^{\rm full}&=\sqrt t\,b^{\rm full}\cdot Z_I,\qquad
 p^{\rm in/full}=E(\mathcal L^{\rm in/full})^2 .
 \end{split}\tag{FWQ4}
\]
No Gaussian replacement of the spin prior is involved. The inverses are coercive even if a compressed covariance is singular. All expectations and projections use the original free critical spin/noise law.

Set \(c_\beta=\tfrac12\operatorname{sech}^2(6\beta_c)\). For nonempty \(I\), define
\[
 H_I=\max_{i\in I}\sum_{j\in I}G_{ij},\qquad
 \Theta_I=\max\{1,H_I/c_\beta\},\qquad
 \eta_I=16\Theta_I\log(e\Theta_I)r_I^2 .
 \tag{FWQ5}
\]
For empty \(I\), set \(H_I=0,\Theta_I=1\); the predictor difference is zero. These are deterministic quantities. The principal all-real estimate, without a Binder-defect hypothesis, is
\[
 \boxed{\quad
 \sup_{0\le t<\infty}
 \frac{E|\mathcal L^{\rm full}_{t,I}-\mathcal L^{\rm in}_{t,I}|^4}{V^2}
 \le\eta_I.
 \quad}\tag{FWQ6}
\]
It implies, for every finite \(t\),
\[
 \boxed{\quad
 \frac{E\big|[(\mathcal L^{\rm full})^2-p^{\rm full}]
                 -[(\mathcal L^{\rm in})^2-p^{\rm in}]\big|^2}{V^2}
 \le32\ell_*\sqrt{\eta_I}+2\eta_I .
 \quad}\tag{FWQ7}
\]

For the asymptotic conclusion, retain exactly NQ's old UT/PAT/NC SQ list, with its stipulated branch \(\delta_R=-\kappa_4(X)/(2V^2)\to0\). This note neither establishes existence of that branch nor enlarges it to arbitrary radii. NQ6/NQ18 already gives, for every prescribed deterministic \(\epsilon_R\to0\),
\[
 a_R(\epsilon_R):=
 \sup_{\substack{I\ {\rm deterministic}\\r_I\le\epsilon_R\\0\le t<\infty}}
 \frac{E|Q_{t,I}-[(\mathcal L^{\rm in}_{t,I})^2-p^{\rm in}_{t,I}]|^2}{V^2}
 \longrightarrow0 .
 \tag{FWQ8}
\]
The inherited supremum even permits countable \(I\); the new upgrade here uses only its finite-set subclass. With \(\Lambda_L=[-L,L]^3\cap\mathbb Z^3\), there is \(C_\beta<\infty\), depending only on the fixed critical model and \(C_{\rm IR}\), such that
\[
 \eta_I\le C_\beta\,r_I^2(1+L^2)\log(2+L)
 \qquad (I\subset\Lambda_L).
 \tag{FWQ9}
\]
Consequently if \(\epsilon_R\to0\) and
\[
 \zeta_R:=C_\beta\epsilon_R^2(1+L_R^2)\log(2+L_R)\longrightarrow0,
 \tag{FWQ10}
\]
then, on that same SQ branch,
\[
 \boxed{\quad
 \sup_{\substack{I\subset\Lambda_{L_R}\ {\rm deterministic}\\
                  r_I\le\epsilon_R,\ 0\le t<\infty}}
 \frac{E|Q_{t,I}-[(\mathcal L^{\rm full}_{t,I})^2-p^{\rm full}_{t,I}]|^2}{V^2}
 \le 2a_R(\epsilon_R)+64\ell_*\sqrt{\zeta_R}+4\zeta_R
 \longrightarrow0 .
 \quad}\tag{FWQ11}
\]
As usual an empty class has supremum zero. The strength supremum is over deterministic expectations at all finite strengths, including strengths varying arbitrarily with \(R\). It is not a pathwise supremum, an adaptive observer, or a newly defined observation at \(t=\infty\).

## 2. A fixed-coupling covariance floor and the correct exponential proxy

First work in a genuine finite free cubic box, with any finitely supported real coefficients \(a\). Split its vertices into the two parity classes. Condition on all odd spins. The even spins are conditionally independent, each has conditional variance at least \(\nu_\beta=\operatorname{sech}^2(6\beta_c)\), and the odd contribution to \(a\cdot\sigma\) is constant. Thus total variance gives
\[
 \operatorname{Var}(a\cdot\sigma)\ge\nu_\beta\sum_{i\ {\rm even}}a_i^2 .
\]
Conditioning instead on the even spins gives the corresponding odd bound. The larger of the two right sides is at least half their sum. Passing the finite collection of spin covariances through free-box exhaustion proves, in the original critical state,
\[
 \operatorname{Var}(a\cdot\sigma)=a^{\mathsf T}G_Ia
 \ge c_\beta\|a\|_2^2 .
 \tag{FWQ12}
\]
There is no infinite-volume conditional-independence assertion needed in this passage. The bound is for the original zero-field covariance and fixed finite \(\beta_c\). It is not a uniform Gibbs spectral gap or an assertion about signs of \(G_I^{-1}\).

For arbitrary real finite fields \(h\), the adopted [DSS v3, Corollary 1.3](https://arxiv.org/pdf/2107.09243v3) and FKG give the finite-graph entrywise inequality \(0\le\operatorname{Cov}_h(\sigma_i,\sigma_j)\le G_{ij}\), where the right side is the zero-field covariance on the same finite graph. Therefore, for signed \(a\), the logarithmic moment generating function \(f(s)=\log E e^{s a\cdot\sigma}\) satisfies
\[
 f''(s)=\operatorname{Var}_{sa}(a\cdot\sigma)
 \le |a|^{\mathsf T}G_I|a|,\quad f(0)=f'(0)=0,
 \qquad
 E e^{s a\cdot\sigma}\le
 \exp\!\left\{\tfrac12s^2|a|^{\mathsf T}G_I|a|\right\}.
 \tag{FWQ13}
\]
Integrate for either sign of \(s\), then pass finite free boxes for the fixed support. This proves the displayed critical-state bound. Its proxy has absolute coefficients; replacing it by \(a^{\mathsf T}G_Ia\) is neither used nor justified.

The nonnegative symmetric matrix \(G_I\) has Euclidean operator norm at most its largest row sum. Combining this with FWQ12 gives
\[
 |a|^{\mathsf T}G_I|a|
 \le H_I\|a\|_2^2
 \le (H_I/c_\beta)\operatorname{Var}(a\cdot\sigma).
 \tag{FWQ14}
\]
For example the first inequality follows directly from
\(2|a_i a_j|\le a_i^2+a_j^2\), summed against \(G_{ij}\).
Every \(i\in I\subset\Lambda_L\) has \(I-i\subset\Lambda_{2L}\); the infrared bound and cubic shells give
\[
 H_I\le C_{\rm IR}\sum_{z\in\Lambda_{2L}}(1+|z|_\infty)^{-1}
 \le C(1+L^2),\qquad
 16\Theta_I\log(e\Theta_I)\le
 C_\beta(1+L^2)\log(2+L).
 \tag{FWQ15}
\]
This is where finite spatial containment is paid. No scale-independent row bound is asserted for a general unbounded observer.

## 3. Variance and a subGaussian tail jointly pay the fourth moment

Here is the elementary moment lemma with its constant. Suppose \(D\) is centered, \(ED^2=v\), and \(Ee^{sD}\le e^{Bs^2/2}\), with \(B=\Theta v\), \(\Theta\ge1\). If \(v=0\), \(D=0\) almost surely. Otherwise, set \(A^2=2B\log(2\Theta)\). Chernoff and the pointwise inequality \(x^4\le A^2x^2+(x^4-A^4)_+\) give
\[
 \begin{split}
 ED^4
 &\le A^2v+4\int_A^\infty x^3P(|D|>x)\,dx\\
 &\le A^2v+8B(A^2+2B)e^{-A^2/(2B)}\\
 &=5A^2v+8Bv\\
 &\le16\,\Theta\log(e\Theta)v^2 .
 \end{split}\tag{FWQ16}
\]
The Gaussian tail integral is explicit; the final scalar estimate is
\(10\log(2\Theta)+8\le16\log(e\Theta)\) for \(\Theta\ge1\).
The actual variance in the first term is essential: integrating only the exponential proxy would cost \(16B^2\), which is weaker here.

Apply this to
\[
 D=\mathcal L^{\rm full}-\mathcal L^{\rm in}
   =P_{\mathrm{lin}(\mathcal O_{t,I})}X_o,\qquad
 v=ED^2\le EX_o^2=r_IV.
 \tag{FWQ17}
\]
This identity is linearity of the same actual orthogonal projection, not equality of the two source vectors in FWQ4. If \(d=b^{\rm full}-b^{\rm in}\), then exactly
\[
 D=a\cdot\sigma_I+c\cdot N_I,\qquad
 a_i=t\sqrt{q_i}\,d_i,\quad c_i=\sqrt t\,d_i,\qquad
 v=\operatorname{Var}(a\cdot\sigma_I)+\|c\|_2^2 .
 \tag{FWQ18}
\]
The coefficients are deterministic and the two summands independent. FWQ13--14 and \(\Theta_I\ge1\) imply
\[
 Ee^{sD}\le
 \exp\!\left\{\tfrac12s^2
       (|a|^{\mathsf T}G_I|a|+\|c\|_2^2)\right\}
 \le\exp\{\tfrac12s^2\Theta_I v\}.
 \tag{FWQ19}
\]
FWQ16 and FWQ17 prove FWQ6. Zero strength, empty \(I\), or zero omitted variance are covered by \(D=0\), without division by a vanishing quantity.

For completeness, the supported predictor's old moment payment can be rederived briefly. FWQ13 and \(K_I\preceq\mathrm{Id}\), applied to the physical coefficients \(\sqrt q\,b\), give the signed signal proxy \(\|b\|_2^2\). Signal/noise independence and the first line of FWQ4 give its proxy at most
\[
 t(t+1)\|b^{\rm in}\|_2^2
 =\int_{[0,1]}\frac{t(t+1)k^2}{(1+tk)^2}\,
           d\langle u_I,E_k u_I\rangle
 \le\|u_I\|_2^2\le\ell_*V .
 \tag{FWQ20}
\]
Here \((1+tk)^2-t(t+1)k^2=1+tk(2-k)\ge1\).
This is precisely the existing NQ13/AE supported-source mechanism, not a new claim for the full source vector. Integrating its tail gives \(E(\mathcal L^{\rm in})^4\le16\ell_*^2V^2\).

The difference of the centered squares is the centered version of \(2\mathcal L^{\rm in}D+D^2\). Centering contracts \(L^2\), and Hölder now uses the actually paid fourth moments:
\[
 \begin{split}
 \operatorname{Var}(2\mathcal L^{\rm in}D+D^2)/V^2
 &\le8E[(\mathcal L^{\rm in})^2D^2]/V^2+2ED^4/V^2\\
 &\le32\ell_*\sqrt{\eta_I}+2\eta_I .
 \end{split}\tag{FWQ21}
\]
This proves FWQ7. FWQ15 proves FWQ9. Finally apply \((A+B)^2\le2A^2+2B^2\) to FWQ8 and FWQ7 to obtain FWQ11. No unproved fourth-moment contraction of an orthogonal projection has entered the argument.

## 4. Explicit logarithmically enlarged cubes

The criterion is nonempty for the actual full Gaussian source. For any real \(L\ge1\), write \(m=\lfloor L\rfloor\). A decreasing Gaussian and its elementary Mills bound give
\[
 \sum_{|n|>L}e^{-n^2/(2R^2)}
 \le2\int_m^\infty e^{-x^2/(2R^2)}\,dx
 \le\frac{2R^2}{m}e^{-m^2/(2R^2)},\qquad
 \sum_{n\in\mathbb Z}e^{-n^2/(2R^2)}\le1+\sqrt{2\pi}R .
 \tag{FWQ22}
\]
A union over the three offending coordinates, followed by FWQ2, yields for \(I=\Lambda_L\)
\[
 \sum_{x\notin I}w_x\le C\frac{R^4}{m}e^{-m^2/(2R^2)},\qquad
 r_I\le\frac{\lambda\sum_{x\notin I}w_x}{V}
 \le C\frac Rm e^{-m^2/(2R^2)} .
 \tag{FWQ23}
\]
The middle inequality uses positivity and
\(EX_o^2=\sum_{x\notin I}w_x\sum_{y\notin I}w_yG_{xy}
 \le\sum_{x\notin I}w_x(G*w)_x\).
It is the old WTC15 source-tail interface, here with a sharper elementary Gaussian sum than the sufficient split-tail estimate in WTC17.

Fix any \(\zeta>0\). For real \(R\ge2\), choose
\[
 L_R=R\sqrt{(2+\zeta)\log R},\qquad I_R=\Lambda_{L_R}.
\]
Then \(m/R=\sqrt{(2+\zeta)\log R}+O(R^{-1})\). The floor changes the exponential by a bounded factor, since \(\sqrt{\log R}/R\) is bounded; for all sufficiently large \(R\), \(m/R\) is bounded below by half the displayed square root. Hence
\[
 r_{I_R}\le
 \frac{C_\zeta R^{-1-\zeta/2}}{\sqrt{\log R}},
 \qquad
 16\Theta_{I_R}\log(e\Theta_{I_R})r_{I_R}^2
 \le C_{\beta,\zeta}R^{-\zeta}\log R\longrightarrow0 .
 \tag{FWQ24}
\]
These are all-real-radius estimates. On the unchanged SQ branch with \(\delta_R\to0\), FWQ11 therefore approximates the full raw-even posterior by the centered square of the full-target optimal linear predictor on these cubes, uniformly over all finite strengths. Take the right side of the first bound in FWQ24 as \(\epsilon_R\), enlarging its fixed constant if needed. No comparison between the rate of \(\delta_R\to0\) and the rate of window growth is required. The numerical threshold \(2+\zeta\) is a sufficient choice for this proof, not a sharp threshold or a converse.

## 5. Critical completion, credit and the remaining scope

Every new finite-energy and signed-field step is first made in a genuine free outer box. The bound \(6\beta_c\) and its covariance floor are uniform in that box. For each fixed finite coefficient support, the free-state finite-dimensional spin laws converge, giving FWQ12--13 with the original limiting \(G\). Thus no conditional specification of an infinite random field is assumed.

At each fixed \(R,I,t\), the full source is restored by its deterministic \(\ell^1\) tail: \(X\) and every source truncation differ uniformly over spins by at most the omitted sum of \(w\). All its finite moments and the relevant covariance source vectors therefore converge. The finite observation covariance is always \(\mathrm{Id}+tK_I\), with inverse norm at most one. Its actual normal equations and the two predictor moments pass through the finite-box/source limits. One can equivalently establish FWQ17 directly in the already defined infinite critical spin state, since \(I\) is finite and \(X\) is bounded at fixed \(R\). Conditional expectations of the fixed target are \(L^2\) contractions; NQ6/NQ18 already supplies the completed raw-even approximation used here. None of \(q,\lambda,V\) is recalibrated during a source cutoff or changed for the supported target.

After these fixed-radius constructions, the estimates are uniform over every finite \(I\subset\Lambda_{L_R}\) and every finite \(t\). The scale limit is then the original NQ SQ limit, not a simultaneous unspecified outer-volume limit. Repeated occurrences of a physical spin in moment expansions cause no difficulty: FWQ12--21 are inequalities for the actual random variables and covariance matrices, with diagonal \(G_{ii}=1\) retained. There is no distinct-mark or current-source restriction. No countably infinite spatial observer is claimed for the new fourth-moment bound unless a separate finite row-sum passage is proved; spatially bounded lattice windows here are finite.

The direct antecedent is NQ6/NQ13/NQ26 and its complete review: they already give the supported-source square and identify exactly the fourth-moment payment still needed for the full-target square. NC, AE, UT, WTC and SWQ are credited for the existing posterior/linear and source-tail statements; their all-window or all-strength results are not recast as new. CS1--3 already uses the same single-site finite-energy constant in a different channel comparison. The additional argument here is the two-color covariance floor combined with the finite spatial row sum, the variance-sensitive tail lemma, and their application to the actual projection difference. The elementary covariance floor and tail lemma carry no claim of general bibliographic priority. A bounded overlap check found the annular-current manuscript to concern a different observable and law; it is not a premise.

NI previously authored IFP and independently reviewed UT, WTC, SWQ and CS. Those historical roles remain separate, and this new author self-check supplies no independent review vote for FWQ or its ancestors. The concurrent NQ/NC manuscripts and complete reviews were actually read before this proof was developed; their earlier freeze times and separate author roles remain credited. Root requested the problem and scope, received progress, and explicitly refrained from supplying a new proof or repair. Exploratory inverse-covariance searches produced no adopted sign theorem, and no numerical, symbolic, mathematical-checker or received-helper program was run.

The result is restricted to the quantitative source-tail/finite-spatial-window class in FWQ10. For general deterministic observers with merely \(r_I\to0\), the NQ26 fourth-moment/UI question remains open here. This note does not prove a native odd-information floor, a hard-plane or adaptive-record theorem, existence of a Binder-vanishing branch, a nonzero pure-power normalization, all-mesh uniqueness, or the original non-Gaussian conformal scaling limit.
