# GFR: a paid Gaussian field-removal gain at the original magnetic amplitude

**Unit:** Ising 3.3.2. **Author:** /root/batch93_magnetic. **Substantive author-side contributor:** /root. **Date:** 2026-10-09 UTC. **Read-only remote checkpoint:** bc175f5bff3d515466877fba44e8a886c1953bf3. **Status at author freeze:** complete analytic candidate; independent whole-manuscript review pending. Later review, adoption and publication are separate acts and do not change this status-at-freeze statement. The original three-dimensional critical Ising non-Gaussian conformal-limit problem remains OPEN.

## 1. Result and original-law definitions

Keep the nearest-neighbor ferromagnetic Ising model on \(\mathbb Z^3\) at its original \(\beta_c\). Let \(\mu_0\) be its translation-invariant zero-field free state and let \(m(h)\), for \(h>0\), be the magnetization of its homogeneous plus state. The field convention is \(h\sum_x\sigma_x\) in the Gibbs exponent. A finite free graph with site fields between zero and \(h\) has every site magnetization between zero and \(m(h)\), by ordinary finite GKS comparison, free-volume enlargement and the plus-state envelope.

At every real \(R\ge1\), retain the full Gaussian source:
\[
 \begin{split}
 w_R(x)&=\exp[-|x|_2^2/(2R^2)],&
 X_R&=\sum_x w_R(x)\sigma_x,\\
 W_R&=\sum_x w_R(x),&
 S_R&=\sum_x w_R(x)^2,\\
 G(z)&=E_{\mu_0}\sigma_0\sigma_z,&
 C_R&=E_{\mu_0}X_R^2.
 \end{split}
 \tag{GFR1}
\]
The positive weights are summable, \(0<w_R\le1\), and \(C_R\ge S_R>0\). Define the actual response to this summable source and the distinct homogeneous upper comparator by
\[
 \begin{split}
 M_R(h)&=\frac{E_{\mu_0}[X_Re^{hX_R}]}{E_{\mu_0}e^{hX_R}},\\
 \mathcal L_R(u)&=\frac{M_R(u/\sqrt{C_R})}{u\sqrt{C_R}},&
 E_R(u)&=\frac{W_Rm(u/\sqrt{C_R})}{u\sqrt{C_R}},\\
 \delta_R&=\frac{3C_R^2-E_{\mu_0}X_R^4}{2C_R^2}.
 \end{split}
 \tag{GFR2}
\]
Thus \(\mathcal L_R(u)\) is a normalized response under the inhomogeneous field \(h w_R(x)\), whereas \(E_R(u)\) uses the actual homogeneous field \(h=u/\sqrt{C_R}\). Neither is a field derivative of an infinite-volume covariance.

The new result is a uniform, strictly positive subtraction between these two responses, paid by the original Gaussian shape and the existing all-ratio susceptibility bound. There is a model constant \(c_*>0\) such that for every fixed \(u\ge2\), \(M\ge1\), and every sufficiently large real \(R\),
\[
 \boxed{\quad
 E_R(u)\le M
 \quad\Longrightarrow\quad
 0<\mathcal L_R(u)
 \le E_R(u)-\frac{c_*}{(uM)^4}.
 \quad}
 \tag{GFR3}
\]
The threshold in \(R\) is deterministic and depends only on \(u,M\) and the fixed model. It is not chosen on a favorable subsequence.

Consequently, for every fixed \(u\ge2\), the concrete number
\[
 \varepsilon(u)=\frac{c_*}{32u^4}>0
 \tag{GFR4}
\]
has the following property: the still-unproved original-model estimate
\[
 E_R(u)\le1+\varepsilon(u)
 \quad\hbox{for all sufficiently large real }R
 \tag{GFR5}
\]
would imply
\[
 \boxed{\qquad
 \delta_R\ge
 \frac{3\varepsilon(u)}{u^2[1-\varepsilon(u)]}>0
 \quad\hbox{for all sufficiently large real }R.
 \qquad}
 \tag{GFR6}
\]
This relaxes the formerly sufficient homogeneous response premise \(E_R(u)<1\) to a threshold strictly above one. In particular, an original-model bound \(\limsup_{R\to\infty}E_R(u)\le1\), on all real scales, would now suffice. No such upper bound is proved here.

## 2. Finite positive-field interpolation

Let \(H\) be a nonempty finite free subgraph of the original lattice, with all its original internal nearest-neighbor couplings at \(\beta_c\). Set \(X_{R,H}=\sum_{x\in H}w_R(x)\sigma_x\), \(W_{R,H}=\sum_{x\in H}w_R(x)\), and
\[
 G_H(x,y)=E_{H,0}\sigma_x\sigma_y,\qquad
 M_{R,H}(h)=E_{H,hw_R}X_{R,H}.
\]
The source is the restriction of the original Gaussian, with no periodization or change of amplitude.

For fixed \(R,h\), decrease the uniform field to the Gaussian field along
\[
 b_s(y)=h[1-s+s w_R(y)],\qquad 0\le s\le1.
 \tag{GFR7}
\]
All fields stay nonnegative, all couplings stay fixed, and \(b_s(y)\le h\). For every \(x,y\in H\), finite GKS and the homogeneous plus envelope give
\[
 \begin{split}
 E_{H,b_s}\sigma_x\sigma_y&\ge G_H(x,y),\\
 0\le E_{H,b_s}\sigma_x&\le m(h),\\
 \tau_{H,b_s}(x,y)
 :=\operatorname{Cov}_{H,b_s}(\sigma_x,\sigma_y)
 &\ge [G_H(x,y)-m(h)^2]_+ .
 \end{split}
 \tag{GFR8}
\]
For the last line, subtract the bounded nonnegative product of site means and also use nonnegativity of the covariance. The diagonal \(x=y\) is included: its raw pair is one and its covariance is \(1-(E\sigma_x)^2\).

The exact finite derivative is
\[
 \frac{d}{ds}E_{H,b_s}X_{R,H}
 =-h\sum_{x,y\in H}
       w_R(x)[1-w_R(y)]\,\tau_{H,b_s}(x,y).
 \tag{GFR9}
\]
All coefficients multiplying the covariance are nonnegative. Integrating (GFR9), using (GFR8), and bounding the initial homogeneous weighted mean by \(W_{R,H}m(h)\), gives
\[
 \begin{split}
 M_{R,H}(h)&\le W_{R,H}m(h)-h D_{R,H}(m(h)),\\
 D_{R,H}(a)&=
 \sum_{x,y\in H}w_R(x)[1-w_R(y)]
               [G_H(x,y)-a^2]_+ .
 \end{split}
 \tag{GFR10}
\]
In particular, \(M_{R,H}(h)\ge0\) implies
\[
 0\le D_{R,H}(m(h))\le W_{R,H}m(h)/h.
 \tag{GFR11}
\]

This argument compares means only to bound their product in an exact covariance identity. It does not differentiate an order between magnetizations into an order between covariances. The raw pair lower bound and the ordinary nonnegative covariance bound are applied separately in the same finite law.

## 3. Fixed-\(R,h\) thermodynamic passage

Exhaust \(\mathbb Z^3\) by increasing finite free boxes \(H\). At fixed \(R\), the deterministic bound
\[
 |X_R-X_{R,H}|\le\sum_{x\notin H}w_R(x)\longrightarrow0
\]
permits passage of all source moments and of the tilted numerator and denominator after a fixed finite inner-source approximation. The uniform bound \(|X_{R,H}|\le W_R\) controls the exponential at each fixed \(h\). Local free-state convergence therefore gives
\[
 M_{R,H}(h)\longrightarrow M_R(h),\qquad
 W_{R,H}\longrightarrow W_R.
\]
No large-\(R\) assertion is used in this passage.

Zero-field free-volume GKS gives increasing \(G_H(x,y)\to G(x-y)\). Every term in \(D_{R,H}(a)\) is nonnegative and increases with the box for fixed \(a\). Monotone convergence defines
\[
 D_R(a)=\sum_{x,y\in\mathbb Z^3}
      w_R(x)[1-w_R(y)]\,[G(x-y)-a^2]_+
 \quad\hbox{in }[0,\infty].
 \tag{GFR12}
\]
At the actual \(a=m(h)\), (GFR11) proves finiteness of this sum. Passing (GFR10) gives the unconditional original-law comparison
\[
 \boxed{\quad
 M_R(h)\le W_Rm(h)-hD_R(m(h)),
 \qquad R\ge1,\ h>0.
 \quad}
 \tag{GFR13}
\]
The fixed-\(R,h\) source and volume limits are complete before setting \(h=u/\sqrt{C_R}\). No infinite-volume field differentiation or field/volume derivative interchange occurs.

## 4. Existing two-point input and its all-real-scale use

For real \(r\ge1\), write
\[
 B_r=\{z\in\mathbb Z^3:\|z\|_\infty\le\lfloor r\rfloor\},
 \qquad
 \chi_r=\sum_{z\in B_r}G(z).
\]
The retained all-ratio susceptibility estimate supplies one \(C_{\mathrm{sl}}\ge1\) such that
\[
 \chi_R\le C_{\mathrm{sl}}(R/r)^2\chi_r,
 \qquad R\ge r\ge1\ \hbox{real}.
 \tag{GFR14}
\]
Its primary source is Aizenman--Duminil-Copin, arXiv:1912.07973v4, Theorem 5.6, (5.24), for the nearest-neighbor model in \(d>2\) and \(\beta\le\beta_c\). The factor \(1/\beta\) there is a fixed constant at the original \(\beta_c\). The fully read own-unit VE7 and its complete review Section 3 retain the original model and supply the repaired Fourier proof discussed below.

For clarity, integer-to-real passage only changes the one constant. With \(L=\lfloor R\rfloor\), \(\ell=\lfloor r\rfloor\), one has \(L\ge\ell\ge1\), \(L\le R\), and \(\ell\ge r/2\). Apply the integer theorem once, then absorb the factor four. Thus (GFR14) is valid for every ratio with the same constant; it is not a repeated fixed-ratio estimate whose constants accumulate.

The printed primary proof has a prefactor problem in its later display (5.35). This manuscript imports the corrected all-ratio result already checked in the complete VE review, and does not use that printed prefactor. The reviewed argument first localizes the nonnegative monotone Fourier integral to a fixed small cube, uses \(q=(L/\ell)p\) within the permitted small-momentum domain, and obtains the factor \((L/\ell)^{2-d}\) for the unnormalized integral. Restoring its \(L^d\) volume factor yields exactly the exponent two in (GFR14). The onsite contribution absorbs the fixed additive term, and finite-box correlation continuity gives the critical endpoint. No variance-occupation conclusion from VE is imported.

We next derive the Gaussian comparison needed here. Define the full overlap
\[
 A_R(z)=\sum_xw_R(x)w_R(x+z),\qquad
 C_R=\sum_z A_R(z)G(z).
 \tag{GFR15}
\]
Cauchy--Schwarz gives \(A_R(z)\le S_R\). It also gives the useful decaying estimate
\[
 A_R(z)\le W_R\exp[-|z|_2^2/(8R^2)].
 \tag{GFR16}
\]
Indeed, \(|x|_2^2+|x+z|_2^2\ge|z|_2^2/2\). Split its Gaussian exponent into two equal parts, bound one by \(\exp[-|z|_2^2/(8R^2)]\), and apply Cauchy--Schwarz to the sum of the other part; the resulting square sums equal \(W_R\).

Decompose into \(B_R\) and \(B_{2^kR}\setminus B_{2^{k-1}R}\), \(k\ge1\). Equations (GFR14)--(GFR16) give
\[
 C_R\le K W_R\chi_R,\qquad
 K=1+C_{\mathrm{sl}}\sum_{k=1}^{\infty}
               4^k\exp[-4^{k-1}/8]<\infty .
 \tag{GFR17}
\]
This convergent positive series specifies a fixed finite constant; no numerical evaluation is needed.

Two deterministic Gaussian facts complete the input:
\[
 W_R\ge c_W R^3,\qquad c_W=e^{-3/2},\qquad R\ge1;
 \qquad
 \frac{S_R}{W_R}\longrightarrow2^{-3/2}<\frac12.
 \tag{GFR18}
\]
The first follows by restricting to \(B_R\), on which \(w_R\ge e^{-3/2}\) and \(|B_R|\ge R^3\). For the second, the ordinary full Gaussian Riemann sums give \(R^{-3}W_R\to(2\pi)^{3/2}\) and \(R^{-3}S_R\to\pi^{3/2}\), on all real \(R\). Fix once and for all a finite \(R_*\ge1\) such that \(W_R-S_R\ge W_R/2\) for every real \(R\ge R_*\).

## 5. Paying the spatial subtraction

Grouping (GFR12) by \(z=y-x\) is legitimate by nonnegative Tonelli summation. The exact overlap identity gives
\[
 \begin{split}
 D_R(a)
 &=\sum_z[W_R-A_R(z)]\,[G(z)-a^2]_+,\\
 W_R-A_R(z)&\ge W_R-S_R.
 \end{split}
 \tag{GFR19}
\]
Consequently, for any real \(r\ge1\),
\[
 D_R(a)\ge (W_R-S_R)
              [\,\chi_r-|B_r|a^2\,]_+ .
 \tag{GFR20}
\]
This estimate keeps all translates of the source. A bound on just its support, or on a single source point, would lose the positive mass \(W_R-S_R\).

Fix \(u\ge2\), \(M\ge1\), set \(h=u/\sqrt{C_R}\), and suppose \(E_R(u)\le M\). Directly from this hypothesis and (GFR17)--(GFR18),
\[
 m(h)^2
 \le \frac{u^2M^2 C_R}{W_R^2}
 \le \frac{K(uM)^2}{c_W}\frac{\chi_R}{R^3}.
 \tag{GFR21}
\]
Choose the fixed dimensionless radius fraction
\[
 \alpha=\alpha(u,M)
  =\frac{c_W}{54C_{\mathrm{sl}}K(uM)^2}\in(0,1),
 \qquad r=\alpha R,
 \tag{GFR22}
\]
and restrict to
\[
 R\ge R(u,M):=\max\{R_*,1/\alpha(u,M)\}.
\]
Then \(r\ge1\), \(|B_r|\le27r^3\), and (GFR14) gives
\[
 \begin{split}
 \chi_r&\ge \frac{\alpha^2}{C_{\mathrm{sl}}}\chi_R,\\
 |B_r|m(h)^2
 &\le\frac{27K}{c_W}(uM)^2\alpha^3\chi_R
   =\frac{\alpha^2}{2C_{\mathrm{sl}}}\chi_R .
 \end{split}
 \tag{GFR23}
\]
The covariance floor therefore retains half the certified small-radius susceptibility. Combining (GFR17), (GFR18), (GFR20), and (GFR23) yields
\[
 \begin{split}
 \frac{D_R(m(h))}{C_R}
 &\ge \frac{\alpha^2}{4C_{\mathrm{sl}}K}
       =\frac{c_*}{(uM)^4},\\
 c_*&=\frac{c_W^2}
      {4\cdot54^2(C_{\mathrm{sl}}K)^3}
      =\frac{e^{-3}}
      {11664(C_{\mathrm{sl}}K)^3}>0.
 \end{split}
 \tag{GFR24}
\]
This is an actually estimated spatial sum, uniform in every real \(R\ge R(u,M)\) whenever its stated original-response hypothesis holds. No susceptibility exponent is assumed. The radius is selected by balancing the paid exponent-two lower bound for \(\chi_{\alpha R}\) against the exponent-three volume loss, rather than by assuming pointwise decay at that radius.

Divide (GFR13) by \(hC_R\) and use (GFR24) to prove (GFR3). Positivity of \(M_R(h)\) follows from spin-flip symmetry:
\(E[X_Re^{hX_R}]=E[X_R\sinh(hX_R)]>0\), since \(h>0\) and \(C_R>0\).

## 6. Lee--Yang response conversion and the relaxed margin

The finite positive-real-source Lee--Yang product and its exact all-amplitude response are already proved in P336 MR, and the Jensen strengthening below is P336 LC7. Their complete manuscripts and paired complete reviews were freshly read. This use retains the ordinary finite free Ising law and arbitrary strictly positive real Gaussian coefficients.

For completeness, the conversion after that finite product is short. For a nonempty finite free graph and \(X=\sum_x b_x\sigma_x\), \(b_x>0\), write its even normalized Laplace transform as
\[
 E e^{hX}=\prod_j(1+h^2a_j),\qquad a_j>0,\quad\sum_j a_j<\infty .
\]
The finite exponential-type function has no quadratic Gaussian factor; multiplicities of zeros are retained. With \(C=EX^2\) and \(\delta=(3C^2-EX^4)/(2C^2)\), its coefficients and exact logarithmic derivative give
\[
 C=2\sum_j a_j,\qquad
 \delta=\frac{6\sum_j a_j^2}{C^2},\qquad
 \frac{E[Xe^{hX}]}{hC\,Ee^{hX}}
   =\sum_j\frac{2a_j/C}{1+h^2a_j}
   \ge\frac{1}{1+\delta Ch^2/3}.
 \tag{GFR25}
\]
The last step is Jensen's inequality for \(a\mapsto(1+h^2a)^{-1}\) with probability weights \(2a_j/C\). This is not a Taylor truncation.

Apply (GFR25) on free boxes with \(b_x=w_R(x)\). The same fixed-\(R,h\) summable-source passage used in Section 3 sends the response, variance and fourth moment to their full-source values. Thus for every fixed \(R\ge1\), \(u>0\),
\[
 \mathcal L_R(u)\ge
 \frac{1}{1+\delta_Ru^2/3}.
 \tag{GFR26}
\]
This limit does not assert that an infinite-volume limiting entire function lacks a Gaussian factor, and does not differentiate an infinite-volume product.

Take \(M=2\) in (GFR3), and write
\(d(u,2)=c_*/(2u)^4=2\varepsilon(u)\).
The explicit constants ensure \(0<\varepsilon(u)<1\). Under (GFR5), one has \(E_R(u)\le2\) for every sufficiently large real \(R\). Hence
\[
 \mathcal L_R(u)
 \le 1+\varepsilon(u)-2\varepsilon(u)
 =1-\varepsilon(u).
\]
Combine with (GFR26), invert positive quantities, and obtain (GFR6).

If (GFR5) is weakened to
\(\limsup_{R\to\infty}E_R(u)\le1+\varepsilon(u)\)
over all real scales, the same argument yields the displayed positive constant in (GFR6) as a lower bound on \(\liminf_{R\to\infty}\delta_R\). It does not assert the exact pointwise floor for every large \(R\) under that weaker limsup hypothesis.

There is also a useful necessary statement about a hypothetical collapsing sequence. If \(R_j\to\infty\), \(\delta_{R_j}\to0\), and \(E_{R_j}(u)\le M\) along it for fixed \(u\ge2,M\ge1\), then (GFR3) and (GFR26) imply
\[
 \liminf_{j\to\infty}E_{R_j}(u)
 \ge1+\frac{c_*}{(uM)^4}.
 \tag{GFR27}
\]
Thus a collapsing sequence with bounded homogeneous response must maintain a definite response excess. A mere finite bound \(E_R(u)\le M\) is not excluded: no estimate here forces its upper bound below the excess in (GFR27).

## 7. Novelty, limits and exact source roles

HVB already uses the raw-pair lower bound \(G-m(h)^2\) inside a covariance identity. It obtains a necessary homogeneous-field variance budget and lower magnetic-response information. The new step here is to integrate a finite spatial field-removal path with nonnegative coefficients, obtain an upper bound on the actual Gaussian-source response with a subtraction, and pay that subtraction by exact Gaussian overlap and the exponent-two all-ratio susceptibility theorem.

P339 MW treats an explicit clipping comparison: its pointwise field modification and residual covariance upper bounds yield a specified optimization class and a corresponding lack of gain in part of its small window. GFR instead removes field from the full homogeneous comparator and uses a covariance lower bound. It is outside that stated clipping class. The complete MW manuscript and review are credited context, not a premise of (GFR7)--(GFR24).

P337 B009 RS and its complete review were read for the current spatial magnetic frontier. Their radial Schur-complement comparison and thermal compensation control a different law and do not supply the original magnetic upper estimate in (GFR5), a fourth-amplitude floor, or a premise of GFR. No radial GHS theorem, radial Lee--Yang property, or radial-to-original covariance order is imported.

The two direct inherited mathematical ingredients beyond standard finite GKS are the original-model all-ratio susceptibility theorem and the finite positive-real-source Lee--Yang response conversion. Their exact manuscript and review objects, freshly read primary scopes, and navigation-only reads are identified in the accompanying source/actor ledger. The primary sources used here are:

1. M. Aizenman and H. Duminil-Copin, [arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), Section 5.3, especially Theorem 5.6 and (5.24). The full Section 5.3 was freshly read; the corrected proof passage is the already retained [VE review](review-variance-density-envelope.md), Section 3. The [VE main](variance-density-envelope.md) and its entire review were freshly read.
2. The existing [HVB main](homogeneous-field-variance-budget.md) and [complete review](review-homogeneous-field-variance-budget.md), both fully read, supply credited original-law covariance-floor context and source normalization.
3. P336 [MR at the pinned main](https://github.com/TheorySwampland/ising-model/blob/bc175f5bff3d515466877fba44e8a886c1953bf3/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch15-spatial-magnetic-response.md) and its paired complete review: the finite arbitrary-positive-real-source product, original homogeneous plus comparator, and previously unpaid \(E_R(u)<1\) sufficient margin. Both complete objects were freshly read.
4. P336 [LC at the pinned main](https://github.com/TheorySwampland/ising-model/blob/bc175f5bff3d515466877fba44e8a886c1953bf3/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch15-relative-deficit-capture.md) and its paired complete review: the exact Jensen response lower bound LC7. Both complete objects were freshly read; no selected-zero concentration or original-source lower capture is assumed.
5. J. L. Lebowitz, [GHS and other Inequalities](https://sites.math.rutgers.edu/~lebowitz/PUBLIST/jll.pub_101.pdf), Section 1, for the classical finite nonnegative-field GKS/FKG scope. Only the stated introductory scope was freshly read; no new audit of the complete paper proof is claimed.

The branch author developed and checked the finite field-removal route, the limits and explicit constants. Root supplied substantive author-side feedback identifying the all-translate overlap \(W_R-A_R(z)\), its \(W_R-S_R\) credit, and the small-radius susceptibility balance leading to a uniform gain. Root is therefore a contributor to this proof and cannot count as its independent reviewer. The separate nonauthor whole review must read this exact frozen body and its direct sources before deciding adoption.

The still-unpaid step is a quantitative upper control of the actual original \(E_R(u)\) at one fixed normalized amplitude, strong enough for (GFR5), or another original-law estimate forcing a fixed fourth-amplitude floor. The sliding estimate has the direction (GFR14); it does not assert lower growth of \(\chi_{KR}\) as \(K\) increases. No bounded-response-only non-Gaussian theorem is inferred by reversing it.

Nothing here establishes the fixed margin hypothesis, pure-power normalization, a unique full scaling limit on all real meshes, a non-Gaussian continuum field, OS/clustering, separated-point regularity or full Möbius covariance. Those parts of the original problem remain open. This batch's paid advance is the uniform positive spatial response loss (GFR24), its actual response inequality (GFR3), and the resulting strictly relaxed sufficient magnetic threshold (GFR5)--(GFR6). No mathematical program, simulation, numerical probe or old checker was run.

