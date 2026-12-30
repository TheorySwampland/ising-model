# Action and field counterterm for the radial Ising approximation

Unit: **Ising 3.3.9**, batch **11**. Date: **2026-10-09 UTC**. Author: **root**. Status: complete proof draft for designated nonauthor review.

The original non-Gaussian conformal-limit problem remains open. This note constructs an actual finite auxiliary continuous field whose sign specification and conditional source mean both agree with the prescribed finite Ising model to order T⁻². The resulting source-scale return is uniform in the containing volume. It does not identify a critical surface of the auxiliary model or supply a non-Gaussian amplitude.

The first effective range-two interaction and its volume-uniform remainder are **existing results of Ising 3.3.7, RE2–RE18**. The nearest-neighbor-only obstruction is likewise its RE25–RE26. The new step here is to cancel the action correction in an actual signed finite-range model and cancel the field correction by an explicit linear observable, then prove its growing-source and thermodynamic return using this unit's RLC comparison.

## 1. Finite target and actual auxiliary law

Let H be finite. The target is the zero-field finite Ising law \(\mu_J\) with symmetric nonnegative couplings, zero diagonal, and
\[
 \|J\|_{\rm row}:=\sup_x\sum_{y\ne x}|J_{xy}|\le B,
 \qquad |d_x|\le D.
 \tag{RCA1}
\]
The bounded diagonal d belongs to the auxiliary construction, not to the spin Hamiltonian. It can depend on H. Uniform constants below depend only on B,D; T is any sufficiently large real number.

For any symmetric zero-diagonal A define a zero-diagonal symmetric pair array
\[
 \mathcal F_d(A)_{xy}
 =\frac12\left[(1-d_x-d_y)A_{xy}+(A^2)_{xy}\right],
 \quad x\ne y,\qquad
 \mathcal F_d(A)_{xx}=0.
 \tag{RCA2}
\]
Set
\[
 \widehat J_T=J-\frac1T\mathcal F_d(J),
 \qquad
 C_d(J)=\frac14I-\frac12\operatorname{diag}(d)+\frac12J,
 \qquad
 \Theta_T=I-\frac1T C_d(J).
 \tag{RCA3}
\]
The actual auxiliary probability is
\[
 d\widehat\nu_{T,H}(\phi)
 \propto
 \prod_{x\in H}|\phi_x|^T
 \exp\left[
  -\frac12\sum_x(T+d_x)\phi_x^2
  +\sum_{x<y}(\widehat J_T)_{xy}\phi_x\phi_y
 \right]d\phi.
 \tag{RCA4}
\]
Write S=sign(phi), \(\widehat P_{T,H}\) for its actual sign marginal, and
\[
 \Psi=\Theta_T\phi.
 \tag{RCA5}
\]

The interactions \(\widehat J_T\) may be negative on generated distance-two pairs. RCA4 is nevertheless an ordinary positive probability density. Indeed,
\[
 \|\mathcal F_d(A)\|_{\rm row}
 \le\frac12\left[(1+2D)\|A\|_{\rm row}
                       +\|A\|_{\rm row}^2\right].
\]
Thus \(\|\widehat J_T\|_{\rm row}\le B_*\), with a fixed B_* depending only on B,D for T≥1, and
\[
 \operatorname{diag}(T+d)-\widehat J_T
 \ge (T-D-B_*)I=:s_T I.
 \tag{RCA6}
\]
For large T, \(s_T\ge T/2\). This proves existence and every finite exponential moment. There is no sign atom at zero. Neither ferromagnetism of RCA4 nor a Lee–Yang or GHS property for it is asserted.

If J has finite range R, \(\widehat J_T\) has range at most 2R and \(\Theta_T\) range at most R. No infinite-range interaction is introduced.

## 2. The precise inherited radial input

For a signed symmetric array K with zero diagonal and a uniform absolute row bound, the positive-orthant law
\[
 d\pi_{T,K,d}(r)\propto
 \prod_xr_x^T
 \exp\left[-\frac12\sum_x(T+d_x)r_x^2
                 +\sum_{x<y}K_{xy}r_xr_y\right]dr
\]
has, uniformly in every finite H and all such K,
\[
 E_Kr_x
 =1+\frac{1-2d_x+2\sum_yK_{xy}}{4T}+O(T^{-2}),
 \tag{RCA7}
\]
\[
 E_K(r_xr_y)
 =1+\frac{1-d_x-d_y+\sum_zK_{xz}+\sum_zK_{yz}}{2T}
       +O(T^{-2}),\qquad x\ne y.
 \tag{RCA8}
\]
These are RE2–RE3. The signed domain is explicit in RE1–RE12 and is essential here.

Define
\[
 \mathcal A(K,d)
 =\frac14\sum_x\left[
       \left(\sum_yK_{xy}\right)^2
       +(1-2d_x)\sum_yK_{xy}\right].
\]
The derivative of \(\mathcal A\) in an unordered edge xy is exactly the coefficient of T⁻¹ in RCA8. Consequently RE12 gives
\[
 \left|
 \log\frac{Z(K')}{Z(K)}
 -\sum_{x<y}(K'_{xy}-K_{xy})
 -\frac{\mathcal A(K',d)-\mathcal A(K,d)}T
 \right|
 \le \frac C{T^2}\sum_{x<y}|K'_{xy}-K_{xy}|.
 \tag{RCA9}
\]
The row bound is preserved along the straight interpolation; d,T remain fixed. This pays only the changed edges.

Root read the complete actual RE manuscript and its full designated review at the immutable source listed in §11. Its proof of RCA7–RCA9 uses one-site integration by parts, moment bounds and a conditional-mean estimate. Its original-state response and GC/PT ancestry are not additional premises here.

The other input is this unit's already proved signed orthant bound RS3–RS5:
\[
 \operatorname{Var}_{K,\ell}(b\cdot r)
 \le\|b\|_2^2/s_T
 \tag{RCA10}
\]
under every real linear tilt \(\ell\). The resulting centered conditional moment generating function is bounded by \(\exp(h^2\|b\|_2^2/(2s_T))\). This statement holds for the signed arrays used in RCA4.

## 3. The action counterterm cancels the local specification error

For a complete sign configuration sigma put
\(K^\sigma_{xy}=(\widehat J_T)_{xy}\sigma_x\sigma_y\).
Orthant integration gives the exact sign weights \(Z(K^\sigma)\). The algebraic identity
\[
 \mathcal A(K^\sigma,d)
 =c(\widehat J_T)
   +\sum_{x<y}\mathcal F_d(\widehat J_T)_{xy}\sigma_x\sigma_y
 \tag{RCA11}
\]
holds for signed \(\widehat J_T\); the constant is
\(c(A)=\frac14\sum_{x,y}A_{xy}^2\).

Thus the effective pair array is
\[
 J_T^{\rm eff}
 =\widehat J_T+\frac1T\mathcal F_d(\widehat J_T).
\]
For signed A,B in a fixed row-norm ball,
\[
 \|\mathcal F_d(A)-\mathcal F_d(B)\|_{\rm row}
 \le\frac{1+2D+\|A\|_{\rm row}+\|B\|_{\rm row}}2
                  \|A-B\|_{\rm row}.
\]
Here \(A^2-B^2=A(A-B)+(A-B)B\), and taking off-diagonal parts cannot increase this norm. RCA3 therefore gives
\[
 J_T^{\rm eff}-J
 =\frac{\mathcal F_d(\widehat J_T)-\mathcal F_d(J)}T,
 \qquad
 \|J_T^{\rm eff}-J\|_{\rm row}\le C/T^2.
 \tag{RCA12}
\]

A single sign flip at x changes absolute edge weight in K by at most 2B_*. Apply RCA9 on precisely this interpolation. Combining it with RCA11–RCA12 proves that
\[
 \widehat P_{T,H}(\sigma)
 =\frac{e^{R_T(\sigma)}}{E_{\mu_J}e^{R_T}}\,\mu_J(\sigma),
 \qquad
 |R_T(\sigma^x)-R_T(\sigma)|\le 2\varepsilon_T,
 \qquad \varepsilon_T=C/T^2.
 \tag{RCA13}
\]
Every constant is uniform in the containing graph and the complete conditioning signs. No assertion that \(\sup_\sigma|R_T(\sigma)|=O(T^{-2})\) independently of volume has been made.

In particular the actual conditional half log-odds are
\[
 \frac12\log
 \frac{\widehat P_{T,H}(S_x=+\mid\eta)}
      {\widehat P_{T,H}(S_x=-\mid\eta)}
 =\sum_yJ_{xy}\eta_y+a_{T,x}(\eta),
 \qquad |a_{T,x}(\eta)|\le\varepsilon_T.
 \tag{RCA14}
\]
The target J in this formula is the original nonnegative array. The signed auxiliary coupling is not substituted as the attractive comparison system.

## 4. The field counterterm removes the first conditional drift

Applying RCA7 to \(K^\sigma\) gives the vector statement
\[
 E_{\widehat\nu}(\phi\mid S=\sigma)
 =\left[I+\frac1T C_d(\widehat J_T)\right]\sigma+e_T(\sigma),
 \qquad \|e_T(\sigma)\|_\infty\le C/T^2.
\]
Since
\[
 C_d(\widehat J_T)-C_d(J)=\frac12(\widehat J_T-J)=O_{\rm row}(T^{-1}),
\]
multiplication by \(\Theta_T\) yields
\[
 \boxed{
 \left\|E_{\widehat\nu}(\Psi\mid S=\sigma)-\sigma\right\|_\infty
 \le C/T^2.}
 \tag{RCA15}
\]
The multiplication is volume-uniform because \(\|\Theta_T\|_{\rm row}\) is bounded. This cancels an actual conditional mean; it is not the replacement of a nonlinear random radius by its deterministic mode.

For a real source w let
\[
 M_\Psi=w\cdot\Psi,\quad M_S=w\cdot S,\quad
 W=\sum_x|w_x|,\quad Q=\sum_xw_x^2,\quad
 g(S)=E(M_\Psi\mid S).
\]
RCA10 and RCA15 give
\[
 |g-M_S|\le CW/T^2,\qquad
 E(e^{h(M_\Psi-g)}\mid S)
 \le\exp\left(\frac{h^2\|\Theta_Tw\|_2^2}{2s_T}\right).
 \tag{RCA16}
\]
The matrix is symmetric, and
\(\|\Theta_T\|_{2\to2}\le1+C/T\), by its absolute row norm. Therefore the conditional noise proxy is at most \(CQ/T\).

In any reference normalization V>0 put
\[
 a=\frac{CW}{T^2\sqrt V},\qquad
 b=\frac{\|\Theta_Tw\|_2^2}{s_TV}\le\frac{CQ}{TV}.
 \tag{RCA17}
\]
On the actual conditional coupling,
\[
 E\left[\frac{M_\Psi-M_S}{\sqrt V}\right]^2\le a^2+b.
 \tag{RCA18}
\]
For every fixed p≥1, the corresponding Lᵖ norm is bounded by \(a+C_p\sqrt b\). The conditional centered noise has not been removed by the counterterm; it remains of variance order T⁻¹.

## 5. Actual Ising bracket and complete complex-source return

For any real sign-field vector zeta, RCA14 and the same four-process heat-bath construction proved in RLC6–RLC7 give
\[
 \mu_{J,\zeta-\varepsilon_T{\bf1}}
 \preceq\widehat P_{T,H,\zeta}
 \preceq\mu_{J,\zeta+\varepsilon_T{\bf1}}.
 \tag{RCA19}
\]
Only the bounding Ising specifications need be attractive. Monotonicity of the unknown \(a_{T,x}\), or attractiveness of \(\widehat P_{T,H}\), is not required.

Take w≥0 for the rest of this section and let
\[
 Y=M_{\sigma^0}/\sqrt V,\quad
 X=M_S/\sqrt V,\quad X_\Psi=M_\Psi/\sqrt V,\quad
 v=\operatorname{Var}_{\mu_J}(M_w)/V,\quad
 \alpha=\frac{E_{\mu_{J,\varepsilon_T{\bf1}}}M_w}{\sqrt V}.
\]
The simultaneous coupling has \(E|X-Y|\le2\alpha\). Exact sign symmetry and ordinary Ising GHS in the bounding positive field give
\[
 L_X(r)\le e^{\alpha|r|+vr^2/2},\qquad
 L_Y(r)\le e^{vr^2/2},\qquad
 L_{X_\Psi}(r)\le e^{(a+\alpha)|r|+(b+v)r^2/2},
 \quad r\in\mathbb R.
 \tag{RCA20}
\]
These are bounds on actual moment generating functions; the last one uses RCA16, not a radial GHS assertion.

For every complex disk |z|≤R the RLC11/RS14 argument, applied to these actual variables, gives the explicit bound
\[
\begin{split}
 \sup_{|z|\le R}|L_{X_\Psi}(z)-L_Y(z)|
 \le{}&
 e^{(a+\alpha)R+(b+v)R^2/2}
       \left(2R^2b\,e^{R^2b}+Ra\,e^{Ra}\right)\\
 &+2R\sqrt\alpha\,
       e^{\alpha(2R+1)/2+v(2R+1)^2}.
\end{split}
 \tag{RCA21}
\]
Conditionally sample the exact radii on the S coordinate of the four-process coupling to obtain the correct joint law. The conditional mean of the centered source error is zero, so the complex Taylor remainder starts at second order. This justifies the \(2R^2b\) term.

In particular, \(a_N,b_N,\alpha_N\to0\) with bounded v_N transports every fixed moment and the entire transforms locally uniformly. For a finite list of real sources, use a common nonnegative envelope \(\sum_i|w^{(i)}|\le w\), RCA16 and the RLC §9 Hölder argument. This gives the joint entire-transform and all fixed mixed-moment comparison in the stated common normalization. It does not construct the full Schwartz field limit.

When v≤1 and a,b,alpha≤1, the convenient bound is
\[
 \sup_{|z|\le R}|L_{X_\Psi}(z)-L_Y(z)|
 \le C(1+R^2)(a+b+\sqrt\alpha)e^{4R^2+5R+2}.
\]
Thus \(R_N^2=o(\log(1/e_N))\), with \(e_N=a_N+b_N+\sqrt{\alpha_N}\to0\), is a sufficient growing disk. Actual real pressure, magnetization, susceptibility and magnetic entropy comparisons follow from Cauchy's formula and \(L(t)\ge1\), as in RLC §8. No ordered pressure inequality is differentiated.

## 6. The original all-real source scale

Now let H be an induced finite subset of Z³, take the original retained nearest-neighbor coupling
\[
 J_{xy}=\beta_c\mathbf1_{\{x,y\}\subset H,\ x\sim y},
 \qquad d_x=6\beta_c,
 \tag{RCA22}
\]
and use RCA3–RCA5 as defined on that finite H. In particular the matrix square in the counterterm uses paths whose intermediate vertex is in H. The construction does not silently replace it by a full-lattice square at a boundary.

For a fixed nonzero \(f\ge0\) in \(C_c^\infty(\mathbb R^3)\), let \(w_N(x)=f(x/N)\), include its complete support in H, and let V_N be the variance of this original probe in the prescribed infinite critical free state. For all sufficiently large real N, n=ceil(N), the inherited original-source bounds are
\[
 W_N\asymp_f N^3,\qquad Q_N\asymp_f N^3,\qquad
 V_N\asymp_f N^3\chi_n,\qquad
 \chi_n\to\infty,\qquad 1\le\chi_n\le Cn^2.
\]
Write \(\mathcal R_N=\sqrt{N^3/\chi_n}\). The target finite Ising variance has v_N≤1. Adding missing nonnegative target edges and vertices at a positive field gives, with the actual exponent field convention,
\[
 \alpha_N\le\frac{W_N}{\sqrt{V_N}}m_c(\varepsilon_{T_N}).
\]
Therefore all three errors in RCA21 have the uniform original-scale bounds
\[
 \boxed{
 a_N\le \frac{C_f\mathcal R_N}{T_N^2},\qquad
 b_N\le \frac{C_f}{T_N\chi_n},\qquad
 \alpha_N\le C_f\mathcal R_N\,m_c(C_{\beta_c}/T_N^2).
 }
 \tag{RCA23}
\]
The powers T⁻² in the drift and in the actual comparison field are the new cancellation. No term proportional to |H| occurs.

Qualitative critical continuity is sufficient to choose the pinning strength. For example, choose increasing T_n≥n⁴, above the fixed threshold, so that
\[
 m_c(C_{\beta_c}/T_n^2)\le n^{-8},
\]
and set T_N=T_ceil(N). Then RCA23 tends to zero for all real N. This is an existence choice using the actual modulus; it is not a polynomial upper bound on T_n.

There is also a precise comparison with the old sufficient RLC pinning scale. Suppose a sequence S_N→∞ pays
\[
 \mathcal R_N/S_N\to0,\qquad
 \mathcal R_Nm_c(C_0/S_N)\to0.
\]
For a large enough fixed c, choose \(T_N=c\sqrt{S_N}\). Then the first and third errors in RCA23 vanish; its second tends to zero because \(\chi_n\ge1\). Thus, after constants, an old admissible pinning strength may be replaced by its square root in this different, explicitly counterterm-adjusted auxiliary family. No gain for the unmodified radial action is claimed.

## 7. A scalar field normalization suffices for smooth original probes

The linear field counterterm has a simple retained-diagonal expression in RCA22. If \(L_H=6I-A_H\), then
\[
 C_d(J)=\frac14I-\frac{\beta_c}{2}L_H,\qquad
 \Psi=\left(1-\frac1{4T}\right)\phi
             +\frac{\beta_c}{2T}L_H\phi.
 \tag{RCA24}
\]
The second term is local. Its disappearance against a fixed smooth macroscopic probe can be paid directly; no critical operator irrelevance assertion is needed.

Let \(c_T=1-1/(4T)>0\) and \(M_{\rm sc}=c_Tw_N\cdot\phi\). From the same conditional-mean expansion used in §4,
\[
 \left|E(M_{\rm sc}\mid S)-M_S\right|
 \le CW_N/T^2+\frac{\beta_c}{2T}\|L_Hw_N\|_1.
\]
The discrete second-difference identity and compact support of f give
\[
 \|L_{\rm lat}w_N\|_1\le C_fN,\qquad N\ge1.
\]
Indeed, each coordinate second difference is bounded by \(C_fN^{-2}\), and the support enlarged by one lattice step has at most C_fN³ sites. Since the entire source lies in H, \(L_Hw_N\) is the restriction of the full-lattice difference of that source.

Consequently RCA21 also applies to \(M_{\rm sc}/\sqrt{V_N}\), with
\[
 a_N^{\rm sc}\le
 C_f\left[
     \frac{\mathcal R_N}{T_N^2}
     +\frac1{T_N\sqrt{N\chi_n}}
 \right],
 \qquad
 b_N^{\rm sc}\le C_f/(T_N\chi_n),
 \tag{RCA25}
\]
and the same alpha_N. The extra term tends to zero for any pinning sequence above the fixed threshold. Every sufficient original-scale choice from §6 therefore works for this scalar normalization as well.

Because \(c_{T_N}\to1\), its uniform exponential moments imply that the raw actual continuous probe \(w_N\cdot\phi/\sqrt{V_N}\) has the same limiting entire transform whenever that of the target exists. On fixed disks this follows either by a first-derivative bound or by replacing z with z/c_T. For a growing-disk version, include T_N⁻¹ in the sufficient error \(e_N\); Cauchy bounds then pay the change of argument. The microscopic original Ising source has never been altered.

The auxiliary normalization tending to one is separate from the fixed pure-power normalization required for the original field in the problem. No exponent, slowly varying correction, or N-dependent normalization for the original Ising field is inferred.

## 8. Thermodynamic limit before pinning

For each fixed sufficiently large T, the finite interaction \(\widehat J_{T,H}\) in RCA22–RCA3 stabilizes locally under an exhausting sequence H. Its bulk limit is the explicit signed range-two array
\[
 \widehat J_{T,\infty}
 =J_\infty-T^{-1}\mathcal F_{6\beta_c}(J_\infty)
\]
with the diagonal removed as prescribed in RCA2. The finite arrays are not asserted to be exact principal restrictions of this array at every boundary: missing two-step paths are accounted for by their finite definition.

The actual joint law of phi, S and the three target Ising comparison spins is locally tight. To see this without using an inverse field filter, use RS6 and RCA10 on the unfiltered phi conditional on S, and RCA20 on coordinate sign envelopes. This supplies every fixed coordinate exponential moment uniformly in H.

The one-site conditional continuous density is
\[
 |z|^T\exp[-(T+6\beta_c)z^2/2+\ell_xz]
\]
up to normalization, with \(\ell_x=\sum_y(\widehat J_{T,H})_{xy}\phi_y\). Its sign of \(\ell_x\) is unrestricted. The bounded row sum and uniform second moments give \(E|\ell_x|^2\le C_T\). On \(|\ell_x|\le L\), the small-ball probability is bounded by \(C_{T,L}\eta^{T+1}\), while the complement costs \(C_T/L^2\). First eta↓0 and then L↑∞ show that every local limit has no zero atom. Thus S remains the actual sign of phi in the limit.

For a fixed finite region, all interactions touching it eventually stabilize to the displayed range-two array. Its finite-set conditional integrals are continuous in the finitely many exterior coordinates and admit uniform Gaussian domination on compact exterior sets by RCA6. Hence the finite DLR identity passes against bounded continuous exterior cylinders and then by a monotone-class argument. Every resulting radial limit is a Gibbs measure for this explicit auxiliary interaction.

The \(\sigma^0\) marginal converges to the prescribed original critical free state. Uniform exponential moments permit the source and entire-transform bounds to pass for every fixed finite source. In this order, v=1 for its original reference variance. Taking T=T_N afterward therefore gives RCA23/RCA25 with the thermodynamic limit already performed.

This proves the stated comparison for limits of these actual finite constructions. It does not establish uniqueness of the auxiliary Gibbs state, identify its phase boundary, or claim the comparison for every Gibbs measure of the signed interaction.

## 9. Why the signed range-two counterterm is necessary in this construction

For the cubic nearest-neighbor J, the generated pair at axial separation two has
\[
 \mathcal F_d(J)_{xz}=\beta_c^2/2
\]
when its intermediate site is present. RCA3 inserts its negative compensation \(-\beta_c^2/(2T)\). A face-diagonal pair receives the sum over its two possible common neighbors.

The existing RE25–RE26 theorem already proves that bounded diagonal tuning and order-T⁻¹ changes of nearest-neighbor couplings cannot remove the order-T⁻¹ conditional dependence on these distance-two spins. That obstruction is attributed to RE, not reproved or counted as new here.

RCA4 leaves that nearest-neighbor-only auxiliary class. Its positive density is paid by diagonal coercivity, and its endpoint/source comparison is paid by RCA13–RCA25. Neither argument restores ferromagnetic signs to the auxiliary interaction. Therefore the even-pinning matching Lee–Yang theorem used optionally in old RS, radial GHS, reflection positivity of the auxiliary family, and its critical Gaussian-start route are not imported. Any later use needing one of these properties must supply a new proof for this actual signed model.

## 10. Contribution to the original question and remaining input

The constructed family has:
- the exact target Ising specification through a local O(T⁻²) error;
- an actual linear continuous field with conditional mean equal to the target sign field through O(T⁻²);
- source drift \(O(\mathcal R_N/T_N^2)\), source noise \(O(1/(T_N\chi_n))\), and a true Ising field error \(O(\mathcal R_Nm_c(C/T_N^2))\);
- full complex-transform and fixed mixed-moment transport when these explicit errors are paid;
- a thermodynamic-first passage for the stated finite-volume construction.

The only uniform radial expansion used to obtain these facts is the existing, actually read RE theorem. The new action and field are concrete; this is not a statement that merely assumes an unknown effective interaction has been tuned.

The estimates provide no bounded original normalized Lee–Yang zero, positive normalized fourth amplitude, or quantitative magnetic crossover at a fixed normalized field. A Gaussian limit remains compatible with them. The full original all-real field limit, fixed pure power, OS/clustering, separated smoothness and Möbius covariance remain open. A zero-transfer application still needs an actual contour and a paid minimum-modulus margin in RCA21.

## 11. Source and review boundary

**RE, adopted finite input.** Ising 3.3.7, [radial-endpoint.md](https://github.com/TheorySwampland/ising-model/blob/3f4424e14234e47fa5fc8c49252d5959a7e515cd/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/radial-endpoint.md), blob 727d7cbc22b3635d3433705f96e640991fea43c5, 28,091 bytes, 461 LF. Root read its entire body and the complete [designated review](https://github.com/TheorySwampland/ising-model/blob/3f4424e14234e47fa5fc8c49252d5959a7e515cd/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/msg/radial-endpoint-review.md), blob 6ead6526c7ee892e5f198c7cdd93d27742be382f, 22,766 bytes, 232 LF. The adopted finite proof is RE1–RE12. RE25–RE26 supplies the attributed class obstruction. Its PT/GC/IF ancestors, actual response RE31–RE33 and old checker are not additional premises or fresh review votes here. Root did not execute its checker.

**RS.** This unit's [radial-source.md](radial-source.md), especially the complete signed orthant argument RS1–RS10, supplies the uniform real-tilt variance and centered moment bound. Root reread the relevant proof. Its existing designated review remains the historical review.

**RLC.** This unit's [radial-local-comparison.md](radial-local-comparison.md), with [designated review](../msg/review-radial-local-comparison.md), supplies the actual four-process bracket, exponential/complex-transform calculation, signed source envelope and thermodynamic proof pattern. Root read the complete main proof in preparing this continuation. The new comparison uses the target J≥0 and explicitly permits signed auxiliary couplings; its applicability is proved in §§3–5.

**Original scale and continuity.** The already audited RS23–RS24, CCR7 and MT29/positive-platform count supply the source estimates used in §6. ADCS critical continuity and its exponent-field convention are inherited exactly through RLC18–RLC20. No new primary-paper re-verification, field rate or magnetic exponent is claimed here.

No numerical computation is needed or was run for this note. The designated nonauthor review must check the finite signed model, unordered-pair factors, row-norm inverse correction, the field filter, the actual target bracket, the scalar smooth-source estimate and the locally stabilizing boundary construction. It must not count the inherited RE expansion or obstruction as a new theorem.

