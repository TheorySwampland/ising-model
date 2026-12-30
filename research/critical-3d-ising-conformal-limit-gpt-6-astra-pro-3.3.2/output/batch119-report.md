# Batch 119 — homogeneous inverse loss and a growing bound for the original Gaussian row

**Ising 3.3.2. 2026-10-12 UTC. Original non-Gaussian conformal scaling-limit target: OPEN.**

This batch records two separately reviewed deductions from the accepted CP scalar comparison. [HU](../work/homogeneous-deletion-loss-inverse-half-row.md) bounds the inverse of a larger homogeneous deletion loss in the original susceptibility measure. [EG](../work/endpoint-confinement-and-original-inverse-loss-bound.md) returns to the original Gaussian loss and obtains a genuine upper bound with explicit growth costs. The [HU complete review and actual acceptance](../work/review-homogeneous-deletion-loss-inverse-half-row.md) and [EG complete review and actual acceptance](../work/review-endpoint-confinement-and-original-inverse-loss-bound.md) are independent complete-object records for their respective manuscripts; neither verdict is inherited from the other.

## 1. A finite homogeneous loss without subtracting infinite variances

Fix the nearest-neighbor cubic zero-field free state at 0<beta<beta_c, with finite susceptibility chi_beta. For a fixed finite hole C, extend its true induced-complement covariance by zero on removed vertices. HU proves the difference kernel is nonnegative and absolutely summable:

\[
\Delta_{\beta,C}^{\rm hom}
=\sum_{i,j}\left[G_\beta(i,j)
-1_{\{i,j\notin C\}}G_{\beta,\mathbb Z^3\setminus C}(i,j)\right],
\qquad
|C|\le\Delta_{\beta,C}^{\rm hom}
\le |C|+2\beta|E_C|\chi_\beta^2
\le(1+12\beta\chi_\beta^2)|C|.
\]

Every original unordered edge incident to C is restored once, including internal edges. The isolated-spin diagonal gives |C|. Ordinary fourth-order Lebowitz and GKS bound each restored derivative by two crossing products of the original full covariance. Summing the resulting majorant over the ordered marks gives the displayed finite total. The full and hole correlations converge separately; their difference need not be monotone in volume. Dominated convergence passes the finite variance difference itself.

The homogeneous source is not summable. HU therefore expresses the true homogeneous-field normalizer ratio through bounded cylinder expectations of exp(-U_C-h S_C), with an explicit unnormalized finite partition convention and a strictly positive zero-field denominator. Finite-volume factors 2^{|C|} cancel in the normalized ratio. At fixed finite C and fixed finite h>=0, the local free-state passage gives an actual ratio R_h(C), rather than a quotient of infinite partition sums. The finite CP theorem then yields

\[
0\le\log\frac1{R_h(C)}\le\frac{h^2}{2}\Delta_{\beta,C}^{\rm hom},
\qquad R_h(C)^2\ge e^{-h^2\Delta_{\beta,C}^{\rm hom}}.
\]

The full positive union component of the actual vacuum and sourced currents is almost surely finite at each fixed subcritical endpoint. Combining its total variation passage with the fixed-hole ratio limit and the summable G_beta(0,y) row identifies the homogeneous susceptibility response. Its amplitude integral is exactly the root magnetization increase from zero to one. Positive Tonelli and the half-line Gaussian integral give

\[
\mu_\beta\!\left[(\Delta_{\beta,\mathcal C}^{\rm hom})^{-1/2}\right]
\le\frac2{\sqrt\pi},\qquad
\mu_\beta(F)=\sum_yG_\beta(0,y)
E_\beta^{\varnothing,\{0\}\triangle\{y\}}F(\mathcal C),
\quad\mu_\beta(1)=\chi_\beta.
\]

The constant holds separately at every strictly subcritical beta, although the convergence proof uses its own finite chi_beta. No critical homogeneous-source passage or homogeneous infinite-hole theorem is supplied.

## 2. The original normalization and the difference between the measures

For every real R>=1 and admissible s>0, retain

\[
w_R(x)=e^{-|x|^2/(2R^2)},\quad W_R=\sum_xw_R(x),\quad
C_R=E_{\beta_c}^{\rm f}X_{w_R}^2,\quad
\lambda_R=C_R/W_R,\quad
\beta=\beta_c-\frac{s}{6\lambda_R}\in(0,\beta_c).
\]

The original full Gaussian loss is Delta=Delta_(beta,C)(w_R), r=Delta/C_R. Put F_0=sum_y w_R(y)G_beta(0,y), V=E_beta X_(w_R)^2 and rho=V/C_R in (0,1]. All current and field quantities remain at the actual subcritical beta; only the prescribed variance normalization C_R is critical.

| Measure | Definition on endpoint/component functions | Actual total mass |
| --- | --- | --- |
| Homogeneous susceptibility measure mu_beta | sum_y G_beta(0,y) E_(vacuum,sourced) | chi_beta |
| Source-weighted measure mu_(beta,f) | sum_y f_y G_beta(0,y) E_(vacuum,sourced) | F_0(f)=sum_y f_y G_beta(0,y) |
| Original normalized measure nu | mu_beta/lambda_R | D_chi=chi_beta/lambda_R |
| Gaussian-weighted measure nu_w | w_R(y) nu=mu_(beta,w_R)/lambda_R | F_0/lambda_R |

Only division by the listed total mass gives the corresponding probability law. The component keeps every positive current count, including positive even counts, and keeps the physical root when y=0. Source normalizers and the full-field denominator are unchanged.

Since 0<w_R<=1 and the full deletion kernel is entrywise nonnegative,

\[
\Delta_{\beta,C}(w_R)\le\Delta_{\beta,C}^{\rm hom},
\qquad
\nu\!\left[(\Delta_{\beta,\mathcal C}^{\rm hom}/C_R)^{-1/2}\right]
\le\frac2{\sqrt\pi}\frac{W_R}{\sqrt{C_R}}.
\]

The quantity bounded here is no larger than the target J_R(s)=nu(r^{-1/2}). HU thus does not upper-bound J. EG proves its own original-target estimate below without using HU as a premise or reversing this inequality.

## 3. The weighted derivative supplies an exact inverse estimate

For any fixed nonnegative summable f with f_0>0 and t>=0, EG uses the actual bounded tilt

\[
M_f(t)=\frac{E_\beta[\sigma_0 e^{tX_f}]}{E_\beta e^{tX_f}},
\qquad
M_f'(t)=\sum_y f_y\operatorname{Cov}_{\beta,tf}(\sigma_0,\sigma_y)
=\mu_{\beta,f}(R_{tf}^2).
\]

The factor f_y arises from differentiation and cannot be dropped. Fixed-source tail bounds pass full and hole transforms; complete-component total variation passes each fixed endpoint; the summable f_y G_beta(0,y) majorant then passes the weighted row. The root magnetization satisfies tanh(t f_0)<=M_f(t)<=1. Integrating on finite amplitude intervals and then increasing their endpoint gives

\[
\int_0^\infty\mu_{\beta,f}(R_{tf}^2)\,dt=1,
\qquad
\mu_{\beta,f}(\Delta_{\beta,\mathcal C}(f)^{-1/2})\le\frac2{\sqrt\pi}.
\]

The second inequality uses CP's exact lower ratio R^2>=exp(-t^2 Delta) and positive Tonelli; the physical root ensures Delta>=f_0^2. It follows for the Gaussian that

\[
\nu_w(r^{-1/2})\le\frac2{\sqrt\pi}\frac{\sqrt{C_R}}{\lambda_R}.
\]

The reciprocal density 1/w_R(y) is unbounded on the whole lattice. This weighted estimate alone does not control the original measure.

## 4. A path bounds the endpoint weight on a strict event

The elementary full source-touch decomposition gives Delta_(beta,C)(f)>=sum_(x in C) f_x (G_beta f)_x. For the Gaussian, reflection of the displacement variable gives the exact cosh formula and (G_beta w_R)_x>=w_R(x)F_0. Therefore

\[
\Delta_{\beta,C}(w_R)\ge F_0\sum_{x\in C}w_R(x)^2.
\]

Set B_m={x:|x|_infty<=m}, q_m=3m^2/(2R^2), and

\[
\theta_m=\frac{(m+1)e^{-2q_m}F_0}{C_R}>0,
\qquad m=0,1,\ldots.
\]

If the endpoint y lies outside B_m, its path from the physical root in the actual component contains at least m+1 distinct vertices inside B_m. Each has w_R(x)^2>=exp(-2q_m), so r>=theta_m. Consequently r<theta_m implies y in B_m and w_R(y)>=exp(-q_m). For every nonnegative function H supported on that strict event,

\[
\nu(H)\le e^{q_m}\nu_w(H).
\]

No global bounded density is asserted. For 0<eta<theta_m the resulting original small-loss bound is

\[
\nu(r\le\eta)\le e^{q_m}\frac{\sqrt{C_R}}{\lambda_R}
\frac{M_{w_R}(T/\sqrt{C_R})}{I(T,\eta)}
\quad(T>0),\qquad
I(T,\eta)=\int_0^T e^{-u^2\eta}\,du,
\]

\[
\nu(r\le\eta)\le\frac2{\sqrt\pi}e^{q_m}
\frac{\sqrt{\eta C_R}}{\lambda_R}.
\]

The equality atom at theta_m is deliberately excluded from this endpoint comparison. The finite-amplitude quotient is not asserted to improve or be ordered against its infinite-amplitude limit. A probability bound divides both sides by D_chi.

## 5. An upper bound on the actual original J, with its costs retained

Split J at r<theta_m and r>=theta_m. Apply the weighted inverse estimate to the first sector and use its actual full row mass D_chi in the second, including equality. EG18 yields

\[
\boxed{\quad
\mathcal J_R(s)\le e^{q_m}\left[
\frac2{\sqrt\pi}\frac{\sqrt{C_R}}{\lambda_R}
+D_\chi\sqrt{\frac{C_R}{(m+1)F_0}}\right].\quad}
\]

The separate root source-touch bound is J<=D_chi sqrt(C_R/F_0). It can be minimized with the displayed family and its infimum over integer m; the new sum need not improve the root bound at every parameter.

The full covariance is positive semidefinite and summable, so its Fourier transform is nonnegative. The exact positive periodization of the Gaussian gives 0<w_hat_R<=W_R at every real R>0. With normalized torus measure these facts give V<=W_R F_0, hence F_0>=rho lambda_R. Choosing m=floor(R), with q_m<=3/2 and m+1>R, gives

\[
\boxed{\quad
\mathcal J_R(s)\le e^{3/2}\left[
\frac2{\sqrt\pi}\frac{W_R}{\sqrt{C_R}}
+D_\chi\sqrt{\frac{W_R}{R\rho}}\right].\quad}
\]

For all real R>=1,

\[
(\sqrt{2\pi}R)^3\le W_R\le(1+\sqrt{2\pi}R)^3,
\qquad
\sqrt{\frac{W_R}{R\rho}}
\le(1+\sqrt{2\pi})^{3/2}\frac{R}{\sqrt\rho},
\qquad
\theta_{\lfloor R\rfloor}\ge e^{-3}\frac{R\rho}{W_R}.
\]

The guaranteed strict-event range is thus of order rho R^(-2), with the actual rho retained. There is no scale-uniform positive lower bound on rho, no bound on D_chi or W_R/sqrt(C_R), and no claim that the whole right side is a universal multiple of R. The proof concerns the ordinary covariance's Fourier positivity; it introduces no positive-semidefinite deletion or event-filtered kernel.

## 6. Exact review history and the next unresolved estimate

Both manuscripts were formed by inverse_loss_frontier and separately reviewed in full by same_width_independent_review, which had no formation role in either. HU's two completed corrections fix its partition convention and supply the missing complete homogeneous-field row passage. EG's single main-word correction fixes diff terminology; its subsequent revision-record correction preserves the distinction between a whole published ND reading and a formation-object byte/diff comparison. [The archive](../input/profile-inverse-formation/README.md) preserves all historical v1 and revision objects unchanged. The final 275-LF HU report and 345-LF EG report each give PASS with zero remaining required corrections. Actual complete author receptions occurred at 15:07:40 UTC and 15:39:55 UTC respectively, and both complete acceptance records are preserved in their own wrappers.

The direct sources remain those recorded in the complete reports: the finite CP comparison, EFNR's actual normalizers and complete-component passage, ordinary GKS and the [exact Defect fourth-order bound](https://github.com/TheorySwampland/ising-model/blob/070dcdf05c3784093e896738009e50a0c6670f56/research/critical-3d-ising-conformal-limit-defect/work/signed-energy-product.md), and the unchanged LNR target. M, D and HF enter the stated bounded comparisons. ND's complete published body was read for EG's endpoint-density comparison, but its mean laws and four-source localization are not EG premises. All units are judged equally by hypotheses, proofs and exact sources. The wrappers retain each author's and reviewer's actual reading scope without turning copies, diffs or previous reviews into new whole-source readings or additional votes.

The [published batch118](https://github.com/TheorySwampland/ising-model/commit/7edd8b1ecb3760067093e6484b29196999666fca) records the separate accepted CP scalar theorem. Root reported its actual publication, parent 7d3df475116897a20783ffd56bc66ad8f9196a53, own-unit tree 889103b4235fc18d72bbcde630d6a188eb630867, and exact readback of all 3 new files and 3 navigation files completed at 2026-10-12 16:15:55 UTC. This is root's actual receipt, not an independent remote fetch by this preparer. The CP vote remains separate from each whole HU/EG review.

EG closes the step from a differently weighted inverse bound to an actual original-row upper bound, while retaining a nontrivial remaining-sector cost. It does not prove sqrt(delta_R) J_R(s)->0 on a hypothetical small-deficit family, pay D's joint component-cardinality/full-loss remainder, or close the original magnetic contradiction. A sufficiently strong original-law estimate on the sector above the path threshold, or a stronger use of the already controlled sector, remains necessary. No critical Binder floor, fixed anomalous exponent, unique full-mesh non-Gaussian field, or conformal/OS/clustering package follows.

This canonical preparation used file-byte identity and reversible text comparisons only. It ran no mathematical program, numerical graph scan, test, enumeration, simulation or symbolic computation. Root's own complete report/reception reading, adoption and remote readback are separately recorded acts. The original research problem remains open.
