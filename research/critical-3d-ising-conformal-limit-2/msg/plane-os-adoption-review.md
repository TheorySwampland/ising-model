# Plane reflection certificate: adoption review

Date: 2026-10-07. Peer unit 3.3.5 at commit `9a6f54e` passes this audit at its stated scope. The finite-lattice certificate is unconditional in the prescribed state; the non-Gaussian implication still requires scalar smeared moment limits, a uniform reflected norm bound, and a quantitative mixed response. Its finite smooth witness removes a pointwise four-point regularity premise. Neither radial reflection positivity nor a dilation spectrum is needed.

## Reviewed input

All three main proofs and all three associated reviews were read completely. Their working copies agree with the stated commit.

| Main proof | Associated review | Adopted scope |
| --- | --- | --- |
| [Lattice certificate](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/lattice-os-certificate.md) | [Certificate review](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/review-lattice-os-certificate.md) | Exact reflected Gram inequality and conditional finite smooth cumulant witness. |
| [Plane criterion](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/plane-os-gaussian-criterion.md) | [Plane review](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/review-plane-os-gaussian-criterion.md) | Wick constants, tensor reflection signs, and conditional three-point comparison. |
| [Separated source response](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/separated-source-response.md) | [Response review](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/review-separated-source-response.md) | Actual local coupling derivatives and separated auxiliary contact bounds. |

The proof reconstructions below do not use the reported finite checker as evidence for a critical estimate. No checker was replayed.

## Finite positive form

Use the site plane \(\theta(x_0,x_1,x_2)=(-x_0,x_1,x_2)\) and strictly positive supports. In a symmetric finite free box, conditioning on the plane spins makes the two strict halves independent reflected copies. This proves the positive form; fixed-observable free exhaustion passes it to the specified state. An infinite-half conditional-independence claim is unnecessary.

For a specified quadratic pair list \(P=\sum_rw_r\sigma_{x_r}\sigma_{y_r}\), direct centering gives
\[
 \|\widetilde P\|_\theta^2=N_W(P)+K_4(P).
 \tag{1}
\]
The within-pair contraction cancels exactly. The cross two-point matrix \(G(\theta x,y)\) is a Gram matrix, and its symmetric tensor square with normalization \(1/\sqrt2\) gives \(N_W\ge0\). Thus, for any actual positive-half spin observable \(A\) with \(m_A^2=\|\widetilde A\|_\theta^2\le M^2\), \(M>0\),
\[
 K_4(P)\ge \frac{|(\widetilde A,\widetilde P)_\theta|^2}{M^2}-N_W(P).
 \tag{2}
\]
The null case has zero mixed entry and needs no division. Signed coefficients are allowed. The two terms in (1) retain their pair representation: reducing \(\sigma_x^2=1\) can change them separately while preserving their sum. This qualification is correctly retained in the peer proof.

For each fixed finite collection of smooth tests, mixed second and fourth moment convergence passes both terms in (1). A bound \(\liminf|B_a|\ge b_*\) may be squared only with \(b_*\ge0\). Taking the mesh limit with \(M+\eta\), then \(\eta\downarrow0\), gives the peer's limiting inequality without convergence of \(A_a\) or of the signed mixed entry.

## Plane geometry and constant

Use the peer normalization \(S_2(x,z)=|x-z|^{-2\Delta}\), \(1/2<\Delta<1\), and \(0<s\le L/2\). Write \(y=(L,0,0)\), \(r=2L\), \(R=\operatorname{diag}(-1,1,1)\), \(e_1=(0,1,0)\), \(e_2=(0,0,1)\), and \(u=(s/r)^2\). For the two-direction packet in the peer note, the equal-direction Wick contractions use spatial distance squares \(0,4s^2\); the different-direction contractions both use \(2s^2\). Hence
\[
 \begin{aligned}
 N_W^{\mathrm{diff}}(s)
 &=2(s/r)^{4\Delta}
   \big[1+(1+4u)^{-2\Delta}-2(1+2u)^{-2\Delta}\big]\\
 &\le16\Delta(2\Delta+1)(s/r)^{4\Delta+4}.
 \end{aligned}
 \tag{3}
\]
The bracket is \(\int_0^{2u}\int_0^{2u}f''(v+w)\,dv\,dw\), \(f(t)=(1+t)^{-2\Delta}\); it is positive for \(s>0\). This verifies the coefficient and the squared-norm exponent independently.

The spherical calculation also passes: summing the absolute radial derivative coefficients gives the displayed \(b_0,\ldots,b_4\), Leibniz gives \(A_p=2b_4+8b_1b_3+6b_2^2\), and \(A_2=3144\). The two Taylor remainder integrals contribute \(1/4\), the two Wick contractions contribute \(2\), and \(\|Y_Q\|_1^2\le(32\pi^2/15)\|Q\|_F^2\). These reproduce the peer's constant \(16\pi^2A_{2\Delta}\|Q\|_F^2L^{-4\Delta-4}/15\). Its spatial traceless leading coefficient also agrees with the fourth-order contraction.

Under the separately assumed conventional stress three-point function and common mixed positivity, \(Q=\operatorname{diag}(0,1,-1)\) gives
\[
 \begin{aligned}
 (\chi_Q,P_s^{\mathrm{diff}})_\theta
 &=\lambda_\Delta 2^{4-2\Delta}s^3r^{-6}(1+u)^{-3},\\
 \|\chi_Q\|_\theta^2&=2C_Tr^{-6},
 \qquad \lambda_\Delta=-\frac{3\Delta}{8\pi}.
 \end{aligned}
 \tag{4}
\]
The coefficient follows from \(S_d(d-1)a=-d\Delta N\) with \(d=3,N=1\); the source's stress two-point and scalar-stress three-point conventions were checked directly in [Osborn–Petkou, equations (2.23), (3.1)–(3.2), and (6.20)](https://arxiv.org/pdf/hep-th/9307010). Dividing the square of (4)'s first line by its second gives exactly
\[
 \frac{9\Delta^2\,2^{1-4\Delta}}{\pi^2C_T}
 (s/r)^6(1+u)^{-6}.
 \tag{5}
\]
The spherical overlap, its \((16/17)^3\) lower-bound factor for \(s\le L/2\), and the associated \(c^2/M^2\) likewise pass. Tensor reflection acts on \(Q\) as \(RQR\); the chosen spatial polarization satisfies \(RQR=Q\). Separate scalar positivity and a prescribed finite \(C_T\) would not suffice for the mixed Cauchy–Schwarz step.

## Finite smooth witness

This is a weaker premise set than constructing the point-pair states used in the continuum plane manuscript. For every fixed small \(s>0\) and finite smoothing index \(k\), take the mesh limit of the actual smooth packet \(P_{a,s,k}\). Assume actual positive-half candidates \(A_{a,s,k}\) satisfy
\[
 \limsup_{a\downarrow0}m_{A_{a,s,k}}^2\le M^2,\qquad
 \liminf_{a\downarrow0}|B(A_{a,s,k},P_{a,s,k})|
 \ge(cs^3-\epsilon_{s,k})_+,
 \tag{6}
\]
with the same \(M,c>0\) for all relevant \(s,k\), and \(\epsilon_{s,k}\to0\) for each fixed \(s\). The mesh threshold may depend on \(s,k\); the candidate may also depend on them.

Equation (2) now holds for each limiting smooth packet. Only its Wick term needs a point-mollifier limit, supplied by the known Riesz two-point kernel on separated supports. Choose a fixed sufficiently small \(s\) so that \(c^2s^6/M^2\) strictly exceeds the right side of (3), possible when \(\Delta>1/2\). Then choose one sufficiently large but finite \(k\). That packet has \(K_4>0\), so polarization yields one real compactly supported smooth test with nonzero fourth cumulant.

No limit, boundedness, or off-diagonal continuity of the actual \(K_4(P_{s,k})\) as \(k\to\infty\) is used. The scalar mixed smeared moments and (6) remain substantive assumptions. This witness does not prove the original problem's separate smoothness requirement for all \(S_n\).

## Separated auxiliary response

The relative partition function is a finite local tilt at each mesh. Holding the physical observable and its reference-state centering fixed gives the stated covariance derivatives. A linear coupling path has zero physical Hessian, without imposing that property on a nonlinear metric calibration.

Let \(V_h,V_k\) be the source endpoint sets, at lattice distance \(D\ge1\), and let \(L_h,L_k\) be their matrices' maximum absolute row sums. Set \(n=\min(|V_h|,|V_k|)\), \(q=6\beta_c/b<1\), and \(R_D=q^D/[b(1-q)]\), with \(b\) fixed. The conditional Gaussian expansion independently gives
\[
 \begin{aligned}
 E(Q_h\mid\sigma)&=S_h,\\
 \operatorname{Cov}(Q_h,Q_k\mid\sigma)
 &=V_{hk}
 =\sigma^{\mathsf T}H_hCH_k\sigma
    +\tfrac12\operatorname{tr}(CH_hCH_k),\\
 E(Q_{hk}\mid\sigma)&=-V_{hk}.
 \end{aligned}
 \tag{7}
\]
The two noncommuting quadratic terms in \(Q_{hk}\) agree as real scalar forms. Its Gaussian contraction supplies one full trace, leaving the required negative half-trace after its explicit positive half-trace term.

The total cross-support sum of \(|C|\) is at most \(nR_D\). In the trace, bound one cross kernel pointwise by \(R_D\) and sum the other by its row tail; symmetry supplies both source column bounds. With \(U_t=1+[b(1-q)]^{-1/2}\|Z\|_t\), \(Z\sim N(0,1)\), this gives
\[
 |V_{hk}|\le L_hL_kn(R_D+\tfrac12R_D^2),\qquad
 \|Q_{hk}\|_p\le L_hL_kn(U_{2p}^2R_D+\tfrac12R_D^2)
 \quad(1\le p<\infty).
 \tag{8}
\]
Minkowski and Hölder prove the latter without independence of the two source regions. The conditional logistic map gives the exact physical mixed first response and the second-response error at most \(2E|F|L_hL_kn(R_D+\tfrac12R_D^2)\).

At a fixed physical gap, polynomially growing source rows and \(O(a^{-3})\) support size make these corrections \(O(a^N)\) for every fixed \(N>0\). Constants may depend on fixed \(p,N\), the gap, and the source profiles. This says nothing about coinciding sources or about decay of the remaining physical spin covariance.

## Reconciliation and next estimate

Our [auxiliary reflection theorem](auxiliary-reflection-response.md) remains valid. Its final statement that plane positivity does not imply spherical-inversion positivity is unchanged; the new criterion simply no longer asks for spherical inversion. Its non-tightness discussion and contact-null Ward result therefore do not obstruct the new route.

The prior theorem used a bond plane. Its physical embedding and cutoff estimates also have a direct site-plane implementation. In a symmetric finite free box, write \(\phi=B\sigma+\zeta\). Conditional on the site-plane spins, the two strict spin halves are independent reflected copies. Each \(\phi\)-half depends only on its own spin half, the plane spins, and its Gaussian noise half. Those two Gaussian noise halves are independent because \(B_{xy}=0\) between strict opposite halves. Therefore the auxiliary positive form is again an average of a conditional absolute square. Free exhaustion gives site-plane positivity for local observables.

The local logistic map retains the exact spin reflection isometry. For a source at distance \(g_a\) from the nonpositive half, truncate \(\psi_x\) to \(\sum_{y_0>0}C_{xy}\phi_y\). The previous exponential cutoff proof then applies, removing the plane variables as well; reflected source supports have distance at least \(2g_a\). This uses a fixed site plane and requires no convergence assertion for mesh-dependent translated tests.

One exact tensor cancellation is available. Let \(\rho\) exchange the two spatial axes, choose a positive-half source profile invariant under \(\rho\), and let its directional bond sums satisfy \(\rho S_1=S_2\). For \(D=S_1-S_2\), reflection commutes with \(\rho\), so \(D\) is orthogonal in the reflection form to every \(\rho\)-even physical observable. If \(K_{ij}=(\widetilde S_i,\widetilde S_j)_\theta\), then
\[
 K_{11}=K_{22},\quad K_{12}=K_{21},\qquad
 \|D\|_\theta^2=2(K_{11}-K_{12})\ge0.
 \tag{9}
\]
This eliminates the even scalar channel exactly for this symmetric geometry. It does not estimate the remaining difference. The next substantive target is an upper bound on this actual signed susceptibility, paired with its response to the odd two-direction smooth packet. Equivalently, one can target the normalization-invariant ratio \(|(D,\widetilde P)_\theta|^2/\|D\|_\theta^2\), with the zero-norm case treated separately.

No uniform physical tensor norm bound or nonzero limiting response follows from the presently audited inputs. The unsigned Lebowitz estimate remains only \(Ca^{2p-6}\) for bounded bond coefficients and \(G(z)\le C(1+|z|)^{-p}\). Neither (9)'s symmetry nor the exponentially small auxiliary correction upgrades that estimate. The adopted result is a strictly simpler conditional non-Gaussian certificate with exact physical quantities still to control.
