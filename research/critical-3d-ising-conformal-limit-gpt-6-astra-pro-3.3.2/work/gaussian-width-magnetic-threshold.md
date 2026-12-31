# GWT: a fixed Gaussian-width threshold for the original magnetic response

**Unit:** Ising 3.3.2. **Authors and construction contributors:** /root/batch85_energy_bridge and /root in the present session. **Date:** 2026-10-09 UTC. **Fixed source checkpoint:** 943d419ec70e758dc5f242df1253c98b0af39d6c. **Status of this author version:** complete analytic candidate, before independent whole-manuscript review. Later review, adoption and publication are separate acts. The original three-dimensional critical Ising non-Gaussian conformal-limit problem remains OPEN. The canonical links the [complete nonauthor review](review-gaussian-width-magnetic-threshold.md), which found no required mathematical, normalization, source-attribution or scope correction. Statements above about a pending review describe the author freeze; the completed review and subsequent immutable-object preservation are separate later acts.

## 1. Original model and the quantitative result

Keep the nearest-neighbor ferromagnetic Ising model on \(\mathbb Z^3\) at its original \(\beta_c\). Let \(\mu_0\) be its translation-invariant zero-field free state, and let \(m(h)=\langle\sigma_0\rangle^+_{\beta_c,h}\), \(h>0\), be the homogeneous plus-state magnetization. The field is dimensionless: its Gibbs-exponent term is \(h\sum_x\sigma_x\). Every finite free subgraph with fields in \([0,h]\) has each site magnetization at most \(m(h)\), by the finite GKS and plus-state comparisons recalled in Section 2.

For every real \(R\ge1\), use the complete original Gaussian source, without a hard cutoff:
\[
 \begin{aligned}
 w_R(x)&=\exp[-|x|_2^2/(2R^2)],&
 X_R&=\sum_xw_R(x)\sigma_x,&
 W_R&=\sum_xw_R(x),\\
 S_R&=\sum_xw_R(x)^2,&
 G(z)&=E_{\mu_0}\sigma_0\sigma_z,&
 C_R&=E_{\mu_0}X_R^2,\\
 \delta_R&=\frac{3C_R^2-E_{\mu_0}X_R^4}{2C_R^2},&
 E_R(u)&=\frac{W_Rm(u/\sqrt{C_R})}{u\sqrt{C_R}}\quad(u>0).
 \end{aligned}
 \tag{GWT1}
\]
All these source sums are finite; \(C_R\ge S_R>0\). The diagnostic is the original **half-Binder convention** \(\delta_R=-\kappa_4(X_R)/(2C_R^2)\), for which \(0\le\delta_R\le1\). In particular, a single symmetric Ising spin has \(\delta=1\). The field denominator in \(E_R(u)\) is always the original \(\sqrt{C_R}\).

For a fixed real width multiplier \(a>1\), define
\[
 \begin{aligned}
 \kappa(a)&=\left(\frac{2a^2}{1+a^2}\right)^{3/2},&
 \theta(a)&=\frac{3}{4a^2-1},&
 L_a&=(2a)^{12(1-\theta(a))},\\
 \eta_R&=\sum_{n\in\mathbb Z^3\setminus\{0\}}
                   e^{-\pi^2R^2|n|_2^2},&
 q_R&=\frac{[1-\eta_R]_+}{1+\eta_R}.
 \end{aligned}
 \tag{GWT2}
\]
Here \(0<\theta(a)<1\), \(0\le q_R\le1\), and \(q_R\to1\) through all real \(R\to\infty\). Moreover \(\kappa(a)\) increases from \(1\) to \(2^{3/2}\).

**Theorem 1.** For every real \(R\ge1\), every \(u>0\), and every fixed real \(a>1\),
\[
 \boxed{\begin{aligned}
 E_R(u)&\ge \kappa(a)q_R-\frac{u^2}{3}L_a\delta_R^{\theta(a)},\\
 \delta_R&\ge
 \left(\frac{3[\kappa(a)q_R-E_R(u)]_+}{u^2L_a}\right)^{1/\theta(a)}.
 \end{aligned}}
 \tag{GWT3}
\]
The second line is a consequence of the first and nonnegativity of \(\delta_R\). Neither statement assumes a power law, a susceptibility exponent, or an upper bound on \(E_R(u)\).

**Corollary 2, collapse consequence.** For any sequence of real \(R_j\to\infty\) satisfying \(\delta_{R_j}\to0\), and any fixed \(u>0\),
\[
 \liminf_{j\to\infty}E_{R_j}(u)\ \ge\ 2^{3/2}.
 \tag{GWT4}
\]
The width \(a\) is held fixed before the scale limit. Taking the supremum over fixed \(a>1\) only afterward proves this statement.

**Corollary 3, a sufficient original-model budget.** Fix \(u\ge2\) and \(1\le M<2^{3/2}\). Select one finite \(a>1\) with \(\kappa(a)>M\). If \(E_R(u)\le M\) for every sufficiently large real \(R\), then, for every sufficiently large real \(R\),
\[
 \boxed{\quad
 \delta_R\ge D(u,M,a):=
 \left(\frac{3(\kappa(a)-M)}{2u^2L_a}\right)^{1/\theta(a)}>0.
 \quad}
 \tag{GWT5}
\]
This enlarges the sufficient magnetic range accessible from the previously paid GFR threshold near \(1\). It does not establish the hypothesis \(E_R(u)\le M\) at the original critical point. The explicit floor here need not numerically dominate GFR's floor when both apply.

The proof uses a wider Gaussian only as a response test in the same original spin law. A positive fourth-cumulant measure transfers its error back to \(\delta_R\), and exact Gaussian Fourier and convolution identities preserve the original normalization.

## 2. Finite GHS transfers the wider-source response deficit

The finite correlation input is GHS in its site-dependent form. For a finite ferromagnetic pair-interaction graph and every nonnegative vector of site fields \(b\), it states
\[
 \kappa_{3;b}(\sigma_i,\sigma_j,\sigma_k)\le0
 \qquad\text{for all physical vertices }i,j,k,
 \tag{GWT6}
\]
including repeated physical positions. This is the general finite statement in Camia–Garban–Newman, Theorem 3.6, identified in Section 8. No planar field or scaling theorem from that paper is used.

Let \(H\) be a nonempty finite free induced subgraph of the original lattice, with the original couplings. Take real weights \(0\le f_x\le v_x\le1\), with every \(v_x>0\). Write \(X_f=\sum_Hf_x\sigma_x\), \(X_v=\sum_Hv_x\sigma_x\), \(W_f=\sum_Hf_x\), \(C_v=E_{H,0}X_v^2>0\), and \(C_{fv}=E_{H,0}X_fX_v\). All following derivatives are derivatives of finite partition functions.

Along the field \(sv\), GHS gives
\(\frac{d}{ds}\operatorname{Cov}_{H,sv}(\sigma_x,\sigma_y)
=\sum_zv_z\kappa_{3;H,sv}(\sigma_x,\sigma_y,\sigma_z)\le0\).
The finite zero-field state is spin-flip symmetric. Integrating the derivative of a site mean therefore gives nonnegative site deficits
\[
 d_x(h):=h\sum_{y\in H}v_yG_H(x,y)-E_{H,hv}\sigma_x\ge0,
 \qquad h>0,
 \quad G_H(x,y)=E_{H,0}\sigma_x\sigma_y.
 \tag{GWT7}
\]
Let \(M_v(h)=E_{H,hv}X_v\). Since \(f\le v\), summing the same deficits first with \(f\), then with \(v\), gives
\[
 \begin{aligned}
 hC_{fv}-E_{H,hv}X_f
 &=\sum_xf_xd_x(h)
 \le\sum_xv_xd_x(h)=hC_v-M_v(h),\\
 W_fm(h)&\ge E_{H,hv}X_f
 \ge hC_{fv}-[hC_v-M_v(h)].
 \end{aligned}
 \tag{GWT8}
\]
For the first inequality of the second line, raise \(hv_x\) to \(h\) on \(H\), enlarge to finite boxes by adding nonnegative fields and couplings, compare with plus boundary, and take the homogeneous plus-state limit. These are comparisons of site means. No monotonicity of positive-field covariances under adding couplings or changing domains is asserted.

The scalar remainder in (GWT8) is already controlled by the finite Lee–Yang result of MR. With \(\delta_v=(3C_v^2-E_{H,0}X_v^4)/(2C_v^2)\), MR Lemma 2.1 and the identities recorded in LC6 give
\[
 E_{H,0}e^{hX_v}=\prod_j(1+h^2\lambda_j),\qquad
 \lambda_j>0,\qquad
 \sum_j\lambda_j=C_v/2,\qquad
 \sum_j\lambda_j^2=\delta_v C_v^2/6.
 \tag{GWT9}
\]
Multiplicities are included. This is the finite bounded-spin, positive-real-weight product with no Gaussian exponential factor; the full finite proof in MR was read. Its locally convergent logarithmic derivative gives, at every \(h>0\),
\[
 0\le hC_v-M_v(h)
 =2h^3\sum_j\frac{\lambda_j^2}{1+h^2\lambda_j}
 \le\frac{h^3}{3}\delta_v C_v^2.
 \tag{GWT10}
\]
This is the upper half of the credited MR response-deficit estimate, not a Taylor approximation. LC7's Jensen form supplies a stronger denominator if desired, but none is needed here.

Combining (GWT8) and (GWT10), for exactly the same finite graph, weights and field,
\[
 W_fm(h)\ge hC_{fv}-\frac{h^3}{3}\delta_v C_v^2.
 \tag{GWT11}
\]
The mixed observation \(X_f\) and the tilted source \(X_v\) have not been identified with each other.

## 3. Outer boxes first, with fixed complete Gaussian sources

Fix real \(R\ge1\), \(a>1\), and \(h>0\). In (GWT11), take free boxes \(H_n\uparrow\mathbb Z^3\), \(f=w_R|_{H_n}\), and \(v=w_{aR}|_{H_n}\). Then \(f\le v\le1\), and all \(v_x\) are strictly positive.

Here is the limit justification. For each fixed width \(s\), the deterministic source tail \(\sum_{x\notin H_k}w_s(x)\) tends to zero. For \(n\ge k\), the contribution to \(X_{s,H_n}\) outside \(H_k\) has absolute value at most this tail, while \(|X_{s,H_n}|\le W_s\). Local convergence of the zero-field finite free states to \(\mu_0\), followed by this uniform tail bound, yields convergence of all moments used here, including mixed second moments and the fourth moments at widths \(R\) and \(aR\).

The same argument applies to the finite tilted numerator and denominator: at fixed \(h\), the functions \(e^{hX_v}\) and \(X_fe^{hX_v}\) are bounded and uniformly approximated by their finite-window versions. Every denominator \(E_{H_n,0}e^{hX_{v,H_n}}\) is at least one by symmetry. Thus
\[
 \lim_{n\to\infty}E_{H_n,hv}X_{f,H_n}
 =\frac{E_{\mu_0}[X_Re^{hX_{aR}}]}
        {E_{\mu_0}e^{hX_{aR}}},
 \qquad
 C_{R,aR}:=E_{\mu_0}X_RX_{aR}.
 \tag{GWT12}
\]
The scalar response for \(v\) converges by the same reasoning. In particular, (GWT11) passes to these actual complete-source quantities. We pass already proved finite inequalities, rather than differentiating an infinite homogeneous state or assuming an infinite Lee–Yang product has no Gaussian factor.

Only after this fixed-\(R,a,h\) passage, put \(h=u/\sqrt{C_R}\). Dividing the limiting inequality by \(hC_R>0\) gives
\[
 E_R(u)\ge
 \frac{C_{R,aR}}{C_R}
 -\frac{u^2}{3}\,
       \delta_{aR}\left(\frac{C_{aR}}{C_R}\right)^2 .
 \tag{GWT13}
\]
The wider source has not changed the original denominator. It remains to bound its fourth-order error and the mixed covariance using quantities at the original width.

## 4. Nonnegative fourth-cumulant weights and width interpolation

The required pointwise sign follows from the same finite GHS input. On a finite zero-field free graph, fix four physical labels \(i,j,k,l\), with repetitions allowed. Define \(F(t)=\kappa_{3;t e_l}(\sigma_i,\sigma_j,\sigma_k)\) for \(t\ge0\). GHS says \(F(t)\le0\), while spin-flip symmetry gives \(F(0)=0\). Finite analyticity and differentiation of the cumulant-generating function imply
\[
 U_{4;H}(i,j,k,l)
 =F'(0+)\le0,\qquad
 U_{4;H}(i,j,k,l)
 =E_{H,0}(\sigma_i\sigma_j\sigma_k\sigma_l)
  -G_H(i,j)G_H(k,l)-G_H(i,k)G_H(j,l)-G_H(i,l)G_H(j,k).
 \tag{GWT14}
\]
A repeated label means repeated differentiation of the same field coordinate, so the argument includes the diagonal cases. Passing fixed local moments to \(\mu_0\) proves the corresponding infinite-state sign.

Let \(\Gamma(\boldsymbol x)=-U_4(x_1,x_2,x_3,x_4)\ge0\) on ordered four-tuples in \((\mathbb Z^3)^4\). Bounded spins give \(|U_4|\le4\), so the complete-source cumulant sums converge absolutely. For every fixed \(s>0\),
\[
 \Delta_s:=-\kappa_4(X_s)
  =\sum_{\boldsymbol x}\Gamma(\boldsymbol x)
                         \prod_{j=1}^4w_s(x_j)
  =2\delta_s C_s^2\ge0.
 \tag{GWT15}
\]
Also \(E_{\mu_0}X_s^4\ge C_s^2\) by Cauchy–Schwarz, giving \(\delta_s\le1\). This proves the normalization bounds used above.

For \(a>1\), the value \(\theta=\theta(a)\) in (GWT2) is chosen so that
\[
 \frac1{a^2}=\theta+\frac{1-\theta}{4a^2},
 \qquad
 w_{aR}(x)=w_R(x)^\theta w_{2aR}(x)^{1-\theta}.
 \tag{GWT16}
\]
Hölder's inequality on the nonnegative countable measure with masses \(\Gamma(\boldsymbol x)\) yields
\[
 \begin{aligned}
 \Delta_{aR}&\le\Delta_R^\theta\Delta_{2aR}^{1-\theta},\\
 \delta_{aR}\frac{C_{aR}^2}{C_R^2}
 &\le
 \delta_R^\theta\delta_{2aR}^{1-\theta}
       \left(\frac{C_{2aR}}{C_R}\right)^{2(1-\theta)}
 \le
 \delta_R^\theta
       \left(\frac{C_{2aR}}{C_R}\right)^{2(1-\theta)} .
 \end{aligned}
 \tag{GWT17}
\]
One can first apply Hölder to finite sets of tuples and then use monotone convergence; the weighted totals are finite. If one of the totals is zero, the same inequality follows directly. The half-Binder factors cancel exactly: \(2^\theta2^{1-\theta}/2=1\). There is no missing factor \(2^{1-\theta}\); that factor would belong to a different convention using \(-\kappa_4/C^2\), whose universal upper bound is \(2\).

## 5. Exact Gaussian variance dilation, including every lattice alias

Translation invariance and positivity of covariance give a finite nonnegative spectral measure \(\rho\) on \(\mathbb T^3=[-\pi,\pi]^3\), with total mass \(G(0)=1\), such that
\[
 G(z)=\int_{\mathbb T^3}e^{ip\cdot z}\rho(dp),
 \qquad
 C_s=\int_{\mathbb T^3}|\widehat w_s(p)|^2\rho(dp),
 \qquad
 \widehat w_s(p)=\sum_xw_s(x)e^{ip\cdot x}.
 \tag{GWT18}
\]
Positive definiteness follows directly from \(E_{\mu_0}|\sum_xc_x\sigma_x|^2\ge0\); the spectral representation is the standard covariance representation for a stationary lattice field. No spectral density is assumed. The source sums are absolutely convergent, justifying the displayed integral interchange.

Poisson summation for the Gaussian gives an everywhere positive Fourier transform with all aliases retained. Therefore, for every real \(b\ge1\) and \(R>0\),
\[
 \begin{aligned}
 \widehat w_R(p)&=(\sqrt{2\pi}R)^3
      \sum_{n\in\mathbb Z^3}e^{-R^2|p+2\pi n|_2^2/2}>0,\\
 0<\widehat w_{bR}(p)&\le b^3\widehat w_R(p),
 \qquad C_{bR}\le b^6C_R .
 \end{aligned}
 \tag{GWT19}
\]
The Fourier comparison is termwise in the alias sum, and the variance comparison follows by squaring and integrating against the same nonnegative \(\rho\). It does not discard high frequencies or require a critical covariance power law.

Using \(b=2a\) in (GWT17) gives the original-width error estimate
\[
 \delta_{aR}\left(\frac{C_{aR}}{C_R}\right)^2
 \le (2a)^{12(1-\theta(a))}\delta_R^{\theta(a)}
 =L_a\delta_R^{\theta(a)}.
 \tag{GWT20}
\]
This is a fixed-width estimate in the original infinite free state, not a comparison of positive-field covariances across domains.

## 6. Mixed Gaussian convolution with a uniform phase error

Define \(A_{R,aR}(z)=\sum_xw_R(x)w_{aR}(x+z)\) and \(A_R(z)=A_{R,R}(z)\). Completing the square, with no restriction on the displacement \(z\), gives
\[
 \begin{aligned}
 A_{R,aR}(z)
 &=\exp\!\left[-\frac{|z|_2^2}{2(1+a^2)R^2}\right]
   \sum_x\exp\!\left[-\frac{1+a^{-2}}{2R^2}
               \left|x+\frac{z}{1+a^2}\right|_2^2\right],\\
 A_R(z)
 &=\exp[-|z|_2^2/(4R^2)]
   \sum_x\exp[-|x+z/2|_2^2/R^2].
 \end{aligned}
 \tag{GWT21}
\]
For any real shift \(\tau\), Poisson summation for a shifted Gaussian shows
\[
 \begin{aligned}
 \sum_xe^{-|x+\tau|_2^2/R^2}
   &=\pi^{3/2}R^3[1+\varepsilon_R(\tau)],
        &|\varepsilon_R(\tau)|&\le\eta_R,\\
 \sum_xe^{-(1+a^{-2})|x+\tau|_2^2/(2R^2)}
   &=\pi^{3/2}R^3\kappa(a)[1+\varepsilon_{R,a}(\tau)],
        &|\varepsilon_{R,a}(\tau)|&\le\eta_R .
 \end{aligned}
 \tag{GWT22}
\]
In the first line the nonzero dual terms have moduli \(e^{-\pi^2R^2|n|^2}\). In the second they have moduli \(e^{-2\pi^2a^2R^2|n|^2/(1+a^2)}\), bounded by the first ones because \(a>1\). All shift phases have modulus one; no special sublattice of \(z\) is selected.

If \(\eta_R<1\), dividing the lower mixed estimate by the upper same-width estimate in (GWT21)–(GWT22) yields
\[
 \frac{A_{R,aR}(z)}{A_R(z)}
 \ge \kappa(a)\frac{1-\eta_R}{1+\eta_R}
       \exp\!\left[\frac{(a^2-1)|z|_2^2}
                         {4(1+a^2)R^2}\right]
 \ge \kappa(a)q_R .
 \tag{GWT23}
\]
If \(\eta_R\ge1\), the last inequality follows instead from \(q_R=0\) and positivity of both convolutions. This proves the last bound for every real \(R\ge1\). The series defining \(\eta_R\) converges, and domination by its summable \(R=1\) terms proves \(\eta_R\to0\) through all real scales.

Since the original zero-field correlations satisfy \(G(z)\ge0\), absolute summability and (GWT23) give
\[
 C_{R,aR}=\sum_zG(z)A_{R,aR}(z)
 \ge \kappa(a)q_R\sum_zG(z)A_R(z)
 =\kappa(a)q_R C_R.
 \tag{GWT24}
\]
This lower mixed-covariance estimate and the upper variance-dilation estimate (GWT19) are different uses of positivity. Neither requires replacing the lattice covariance by a continuum kernel.

## 7. Consequences, endpoint calibration, and the remaining original cost

Substitution of (GWT20) and (GWT24) in (GWT13) proves (GWT3). For any collapse sequence and fixed \(u>0\), fix \(a>1\) in that inequality, take the scale liminf, and obtain \(\liminf E_{R_j}(u)\ge\kappa(a)\). Taking the supremum over fixed \(a\) proves (GWT4). No uniformity in a growing \(a=a_R\) is asserted or required.

For (GWT5), choose \(a\) once with \(\kappa=\kappa(a)>M\). Since \(\eta_R\to0\), for every sufficiently large real \(R\),
\[
 \eta_R\le\frac{\kappa-M}{3\kappa+M}
 \quad\Longrightarrow\quad
 \kappa q_R\ge\frac{\kappa+M}{2}.
 \tag{GWT25}
\]
The displayed upper bound on \(\eta_R\) is strictly below one. Inserting the eventual \(E_R(u)\le M\) hypothesis into (GWT3) now proves (GWT5). For a hypothesis \(\limsup_{R\to\infty}E_R(u)<2^{3/2}\), choose an intermediate fixed \(M<2^{3/2}\) above that limsup to obtain the same positive-floor conclusion. The quantifiers concern every sufficiently large real \(R\), not only integer or dyadic scales.

One fully explicit choice is \(M=2\) and \(a=2\):
\[
 \kappa(2)=(8/5)^{3/2}>2,\qquad
 \theta(2)=1/5,\qquad L_2=4^{48/5},\qquad
 D(u,2,2)=
 \left(\frac{3((8/5)^{3/2}-2)}
              {2u^2\,4^{48/5}}\right)^5>0.
 \tag{GWT26}
\]
The inequality \((8/5)^{3/2}>2\) is equivalent to \(512>500\). This is an explicit, possibly small, original Binder floor conditional on the original eventual magnetic bound \(E_R(u)\le2\). It is not a proof of that magnetic bound.

There is a simple calibration of the universal method, outside the target model. For independent zero-field symmetric spins at \(\beta=0\), one has
\[
 C_R=S_R,\qquad
 \delta_R=\frac{\sum_xw_R(x)^4}{S_R^2}\longrightarrow0,\qquad
 E_R(u)=\frac{W_R}{S_R}\,
        \frac{\tanh(u/\sqrt{S_R})}{u/\sqrt{S_R}}
       \longrightarrow2^{3/2}
 \quad\text{at every fixed }u>0.
 \tag{GWT27}
\]
Gaussian Poisson summation gives \(W_R\sim(2\pi)^{3/2}R^3\), \(S_R\sim\pi^{3/2}R^3\), and \(\sum w_R^4=O(R^3)\). Moreover \(W_R/S_R\le2^{3/2}\) exactly by the same termwise dilation comparison at \(p=0\), and \(\tanh h/h<1\) for \(h>0\). Thus even the eventual bound \(E_R(u)\le2^{3/2}\) is compatible with collapse in the broad stationary ferromagnetic class used by this proof. The constant is an endpoint limitation of that broad input class; no optimal threshold for the original critical model is claimed. The independent-spin example is not a counterexample at the original \(\beta_c\).

**Remaining cost.** An actual original-model upper estimate below \(2^{3/2}\), at one fixed \(u\ge2\) and at every sufficiently large real \(R\), remains to be proved. Arbitrary boundedness of \(E_R(u)\) does not meet this requirement. The result supplies neither a critical magnetic upper exponent with its spatial amplitude, nor the full non-Gaussian conformal scaling limit. A positive Binder floor alone would still leave the original pure-power normalization, full-mesh uniqueness, distributional convergence, OS properties and conformal/Möbius covariance to be established by their own applicable proofs.

## 8. Exact sources, bounded overlap, and author-role boundary

The principal inherited finite inputs are MR's arbitrary-positive-real-source Lee–Yang product and its response estimate, LC's normalization and Jensen sharpening, and the standard finite GHS statement. Their use is separated from the new mixed-width transfer, the fourth-cumulant Hölder step, and the explicit original-response threshold.

All repository objects below were fetched from TheorySwampland/ising-model and their complete bodies were hashed. The indicated read scopes are actual semantic reads; they are not independent review votes for this manuscript. P336 and P339 mean the equal-status units Ising 3.3.6 and Ising 3.3.9.

| Source object | Actual Git blob | Complete body identity and actual read scope |
| --- | --- | --- |
| P336 work/batch15-spatial-magnetic-response.md (MR) | 656b67288e43c8fc86d6941276f735e669c8e25b | 24,531 B / 398 LF; SHA256 0325b79f5b61f358f6d1fdab30d575b72dff853bc34b4a6fc194c36474a3cb16; all 398 LF, especially the full finite product proof and MR9–MR13. |
| P336 work/batch15-relative-deficit-capture.md (LC) | 6ab7dd5a4b84df8275e6c5e7d1bee2a661c3b7f6 | 24,714 B / 398 LF; SHA256 fdb09bd0a7a06ede11d68f9fa9bda056f25f0064c1fc0b350b9ad4c7521c87b1; all 398 LF, including the complete LC6–LC7 proof and its half-Binder convention. |
| Own work/gaussian-field-removal.md (GFR) | 3d1a322c706a5cc1312ffdc0bdc0dca8a5178f29 | 20,041 B / 335 LF; SHA256 3cb5898efe66c824141187767d349f700ce7db27c0bac79a09b651f74b2ec0d9; all 335 LF and all GFR1–GFR27. |
| Own work/review-gaussian-field-removal.md | 16a33db78b4eb6ed6d0670304b010d61c0cae0e1 | 24,472 B / 220 LF; SHA256 cc2bda5064c9da1f3052209d375feb5effa1ec69ea1ce058401de3ad23d54f83; all 220 LF, including the distinct source-ledger correction history. |
| P339 work/magnetic-window.md (MW) | e5f3a966d5af1991c197106e07fd68a62fdf6951 | 21,184 B / 404 LF; SHA256 d12469fbcacb2ee06791d25ab853e24eee982b415fa15d949b07e6a2ff45d9f2; all 404 LF and MW1–MW36. |
| P339 complete paired MW review, identified by this immutable blob | b076b286896df7b567fbd59ed1a68f71de073630 | 17,551 B / 212 LF; SHA256 f8a5bca8dfcec314585024040361deebc9c36767cfe96aa5e59c114f4c78491a; all 212 LF. |
| P337 output/batch-010.md | 7ae220d2cd48799bd8cddf788c590c31017fc409 | 22,083 B / 288 LF; SHA256 9073e1d8ce43e44c2c5fc44c10a6bfe987e85cec104c4901d7d26c46c98ca9d2; the complete 288-LF report only. |

The fixed-checkpoint path fetches of GFR main and its review were separately verified to equal the listed blobs. MR, LC, MW and the MW review were freshly fetched and fully read for this continuation. MR and LC's paired review bodies were not freshly fetched in this task; no additional review credit is inferred. The P337 report was read completely, but the TG/TW/BS/LS/DP main manuscripts and their reviews were not adopted as direct proof premises.

**Primary finite GHS source.** Camia, Garban and Newman, *Planar Ising magnetization field I. Uniqueness of the critical scaling limit*, official [arXiv:1205.6610v5 PDF](https://arxiv.org/pdf/1205.6610v5), 6 March 2015, Theorem 3.6 on printed page 27 of the electronic reprint (PDF page index 26). The PDF-text version/header and the complete general finite statement, renderer lines 1815–1822, were read directly; adjoining Corollary 3.7 was read for context. The theorem is explicitly for an arbitrary finite ferromagnetic graph and arbitrary nonnegative site fields. This is a direct read of its stated finite input, not a claim to have re-proved the original GHS paper or read the complete planar paper. An earlier cross-check read Theorem 1.5 of the same authors' *The Ising magnetization exponent on Z² is 1/15*, official [arXiv:1205.6612v4 PDF](https://arxiv.org/pdf/1205.6612v4), 17 June 2013, printed page 3 (PDF index 2), and the dimensionless-field definition. No two-dimensional exponent, RSW result or field-amplitude theorem is imported. These were PDF-text reads; no screenshot pixels or visual proof check is claimed.

**Bounded overlap.** GFR already pays a strict full-Gaussian field-removal gain under its actual \(E_R(u)\le M\) hypothesis, and a near-one sufficient threshold. MW already analyzes a specified class of actual sitewise clipping upper estimates and its same-field covariance-loss limitation. The present argument supplies a different, explicitly derived sufficient range by transferring a wider source's scalar deficit to the original observation. The P337 batch-010 report concerns energy tilts, growing-box transfer, conditional bulk-scaling hypotheses and deletion/Schur interfaces; it does not state the present fixed-width magnetic threshold. This bounded comparison is not a claim to have searched every earlier unit file or proved absence of every historical variant.

During the preceding GFR intake, the entire VE main and review were also read: main e4d63ad019252def59647351b0bc8caa105bda5d, 15,612 B / 397 LF, SHA256 88e2966606bba80dcbcc6ce57a9d3f562bc8d10ce2abacdeb2b1287d1fb09e75; review 6b4be6a806115ad2a5baec4053527144ee73ea52, 16,371 B / 253 LF, SHA256 e34422b6d49b1fb63927f22433711346ecc5d5f480f60e8412413c4507d0498b. The all-ratio susceptibility input reviewed there is not needed by this proof: (GWT19) is an exact fixed-source Fourier comparison. No unreviewed implication from another route is substituted for the remaining magnetic upper bound.

Both present authors contributed to the construction and its normalization/limit checks; neither is counted as an independent reviewer. The source-session author/contributor identities recorded in GFR and other earlier manuscripts remain their own histories and are not assigned to the present root merely by matching the name /root. The mixed-width route was constructed before this manuscript's author performed the later whole-HRB author acceptance; HRB supplies no additional proof premise or independent vote here. No mathematical checker, simulation, enumeration or other-unit edit was used. At completion of this author version, the original problem and the explicit magnetic upper-budget requirement above remain OPEN. This final paragraph records the original author freeze and its then-current source/execution scope. The exact raw was subsequently saved as 05ffae8efc704aa7370eca342a5a1e0f73ff1a46 and fully read back at 2026-10-09 14:12:15 UTC. Its separately actual complete raw-review prefix is 14e82a0ad6e03ddbdea86a18428efdbbd4039392, 30764 B /216 literal LF, SHA-256 cffda175d4c9a87661ebac8031e5fda621abe83763079c2dcbc902bfffefac0d, read back at 2026-10-09 14:36:58 UTC. Canonical binding and repository path/tree/commit/ref publication are distinct later operations. No later theorem is inserted as a premise of the frozen proof.
