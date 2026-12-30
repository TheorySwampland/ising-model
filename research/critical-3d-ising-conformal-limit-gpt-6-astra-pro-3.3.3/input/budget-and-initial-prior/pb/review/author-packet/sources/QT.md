# A microscopic plane trace on the original SQ scales

2026-10-08 UTC, batch 14. Author: root. **Candidate for complete nonauthor review.** The prescribed three-dimensional nearest-neighbor, zero-field critical free state is used throughout.

This note proves a plane-trace theorem with the existing SQ variance normalization, without an assumed all-scale two-point power law. It also identifies the exact order of the plane observation calibration and a direct information budget for thin observation profiles. These are lattice results on the already chosen SQ list. They neither make that list cofinal in all real scales nor establish conditional independence given the limiting trace.

The normal-mollifier and joint-field argument is credited to the previously published [3.3.5 plane-trace theorem](https://github.com/TheorySwampland/ising-model/blob/6e7c48b5a02105e248f7ca77c085e90682216006/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/plane-trace.md), proved there under a fixed pure-power bound (P). Its [review](https://github.com/TheorySwampland/ising-model/blob/6e7c48b5a02105e248f7ca77c085e90682216006/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/review-plane-trace.md) correctly warns that a sparse variance bound alone cannot replace (P). The new input here is a complete spatial two-point and difference envelope at each original SQ radius, including the large-distance tail; the proof below performs that replacement.

## 1. One state, one existing scale list, and actual normalization

Write \(G(x)=E\sigma_0\sigma_x\), \(\chi_n=\sum_{|x|_\infty\le n}G(x)\), and, at an original SQ integer radius \(R\),
\[
w_R(x)=e^{-|x|_2^2/(2R^2)},\qquad W_R=\sum_xw_R(x),\qquad
\lambda_R=\sum_xw_R(x)G(x),\qquad
V_R=E\left(\sum_xw_R(x)\sigma_x\right)^2.
\tag{QT1}
\]
The exact list is the previously used SQ list \(R=\lfloor n/16\rfloor\), with its existing choice of \(n\). No intersection with another selected plane list is taken. The accepted SQ and Gaussian-convolution inputs are
\[
W_R\asymp R^3,\quad cR^{3/2}\le\lambda_R\le CR^2,\quad
cW_R\lambda_R\le V_R\le W_R\lambda_R,\quad
0\le (G*w_R)(x)\le\lambda_R,
\tag{QT2}
\]
\[
G(x)\le C\frac{\lambda_R}{R^3}
\max\left\{1,\left(\frac{R}{1+|x|_\infty}\right)^{3/2}\right\}.
\tag{QT3}
\]
They are stated with the same source and scales in [GLM §5](https://github.com/TheorySwampland/ising-model/blob/6e7c48b5a02105e248f7ca77c085e90682216006/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/gaussian-likelihood-moment-budget.md), with the earlier SQ/SB construction explicitly credited there.

Two further established, all-scale inputs in the actual state are
\[
\chi_n/n^2\le C\chi_m/m^2\quad(n\ge m\ge1),\qquad
|G(x+e_i)-G(x)|\le C\frac{\chi_{|x|_\infty}}{|x|_\infty^4}
\quad(|x|_\infty\ge r_0).
\tag{QT4}
\]
The second is the absolute difference estimate proved in [two-point-kernel §1](../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/two-point-kernel.md); it is valid also when the differentiated coordinate is not a largest coordinate. Finite distances are handled separately below. Its spectral/MMS derivation and critical free-volume passage are retained. This note does not replace it by an unproved relative Harnack inequality.

We will use \(\lambda_R\asymp\chi_R\). The lower comparison follows because \(w_R\ge e^{-3/2}\) on the radius-\(R\) cube. For the upper comparison, split the Gaussian sum into that cube and dyadic outer annuli; QT4 bounds \(\chi_{2^{j+1}R}\) by \(C2^{2j}\chi_R\), while the Gaussian weight is at most \(e^{-4^j/2}\). The resulting series converges. In particular \(V_R\asymp R^3\chi_R\), and this normalization is uniformly comparable to the actual block variance used in [variance-field](../../../../../near-complete-posterior-continuation/mf-source-synthesis/sources/variance-field.md).

Define the actual bulk and parallel-plane fields
\[
\Phi_R(f)=V_R^{-1/2}\sum_{x\in\mathbb Z^3}f(x/R)\sigma_x,\qquad
T_R^m(g)=\frac R{\sqrt{V_R}}\sum_{z\in\mathbb Z^2}
g(z/R)\sigma_{(m,z)}.
\tag{QT5}
\]
Here \(f\in\mathcal S(\mathbb R^3)\), \(g\in\mathcal S(\mathbb R^2)\), and \(m\in\mathbb Z\). Every sum is absolutely convergent at fixed \(R\). Set \(p_3(g)=\sup_z(1+|z|_2)^3|g(z)|\).

**Theorem QT.** Uniformly on the original SQ tail,
\[
E|T_R^m(g)|^2\le Cp_3(g)^2,\qquad
E|T_R^m(g)-T_R^0(g)|^2
\le Cp_3(g)^2\left(\frac{|m|}{R}\right)^{1/2}.
\tag{QT6}
\]
The second expression is zero for \(m=0\). If \(\rho\ge0\) is smooth, supported in \((-1,1)\), and has integral one, then
\[
\limsup_{\substack{R\to\infty\\R\in{\rm SQ}}}
E|T_R^0(g)-\Phi_R(\rho_\epsilon\otimes g)|^2
\le Cp_3(g)^2\epsilon^{1/2},\qquad
\rho_\epsilon(t)=\epsilon^{-1}\rho(t/\epsilon).
\tag{QT7}
\]
Along every already chosen bulk-field law subsequence \(\Phi_{R_j}\Rightarrow\Phi\), the plane field converges jointly, with no further plane subsequence:
\[
(\Phi_{R_j},T_{R_j}^0)\ \Rightarrow\ (\Phi,T)
\quad\hbox{in }\mathcal S'(\mathbb R^3)\times\mathcal S'(\mathbb R^2),
\qquad
T(g)=L^2\!-\!\lim_{\epsilon\downarrow0}
\Phi(\rho_\epsilon\otimes g).
\tag{QT8}
\]
The strong distribution topologies can be used. All fixed mixed bulk-plane Schwartz moments converge. The trace is measurable from \(\Phi\) and independent of the stated mollifier choice. Every fixed nonzero nonnegative smooth plane test has strictly positive limiting variance. These conclusions do not assume that \(\Phi\) is Gaussian.

## 2. The SQ envelope must retain its far tail

Summing QT3 in a radius-\(n\) cube gives, for \(1\le n\le R\),
\[
\chi_n\le C\lambda_R(n/R)^{3/2}.
\tag{QT9}
\]
This includes the innermost atom, since \(\lambda_R/R^{3/2}\ge c\). For \(n\ge R\), QT4 and \(\chi_R\asymp\lambda_R\) give \(\chi_n\le C\lambda_R(n/R)^2\).

The standard MMS averaging bound \(G(x)\le C\chi_r/r^3\), \(r=|x|_\infty\ge r_0\), together with these estimates and QT3 proves the following piecewise bounds. With \(r=|x|_\infty\),
\[
G(x)\le C
\begin{cases}
\lambda_RR^{-3/2}(1+r)^{-3/2},&r\le R,\\
\lambda_RR^{-2}(1+r)^{-1},&r\ge R,
\end{cases}
\tag{QT10}
\]
\[
|G(x+e_i)-G(x)|\le C
\begin{cases}
\lambda_RR^{-3/2}(1+r)^{-5/2},&r\le R,\\
\lambda_RR^{-2}(1+r)^{-2},&r\ge R.
\end{cases}
\tag{QT11}
\]
At the interface \(r\asymp R\) the two expressions are comparable. At bounded distances use \(|G(x+e_i)-G(x)|\le2\) and the lower bound for \(\lambda_R/R^{3/2}\), enlarging the constant. QT11 is therefore uniform in every direction and at every lattice point, after that harmless enlargement.

Unlike the prior (P) theorem, QT10 has only \(1/r\) decay beyond the reference scale. Its unweighted two-dimensional normal-difference sum need not be summable. The Schwartz overlap must be retained.

For \(u\in\mathbb Z^2\), elementary convolution of two weights of decay three gives
\[
C_{R,g}(u):=\sum_z|g(z/R)g((z+u)/R)|
\le Cp_3(g)^2 R^2(1+|u|_\infty/R)^{-3}.
\tag{QT12}
\]
Indeed at least one of \(|z|_2,|z+u|_2\) is at least \(|u|_2/2\); bound its weight by the corresponding decay in \(u\), and sum the other weight, whose lattice sum is \(O(R^2)\). The same inequality without the final decay follows immediately from the sup norm and the lattice \(L^1\) sum.

Using QT10, the two-dimensional shell count \(8n\), and QT12,
\[
\begin{split}
\sum_u(1+|u|_\infty/R)^{-3}G((0,u))
&\le C\lambda_RR^{-3/2}
\sum_{n\le R}(n+1)^{-1/2}\\
&\quad+C\lambda_RR^{-2}
\sum_{n>R}(1+n/R)^{-3}\\
&\le C\lambda_R/R.
\end{split}
\tag{QT13}
\]
Since \(R^4/V_R\asymp R/\lambda_R\), QT12–13 prove the first assertion of QT6. They also prove the same variance bound for the positive absolute-coefficient envelope on any single parallel plane.

## 3. Normal increments, including the atom and all distant pairs

Suppose \(1\le m\le R\), and write \(r=|u|_\infty\). The exact covariance identity is
\[
E|T_R^m(g)-T_R^0(g)|^2
=\frac{2R^2}{V_R}\sum_{z,w}g(z/R)g(w/R)
\bigl[G((0,z-w))-G((m,z-w))\bigr].
\tag{QT14}
\]
It uses translation and coordinate-reflection invariance. To upper bound it, take absolute values of both the coefficient product and the bracket; no sign assumption about a general signed test is made.

For \(r\le R\), the pointwise estimate and a telescoping sum of the \(m\) normal differences in QT11 give
\[
|G((0,u))-G((m,u))|
\le C\lambda_RR^{-3/2}
\min\{(1+r)^{-3/2},\,m(1+r)^{-5/2}\}.
\tag{QT15}
\]
All intermediate points have distance at least \(r\) and at most \(R\), so the decreasing bound in QT11 applies. For \(r>R\), their distance is \(r\), and
\[
|G((0,u))-G((m,u))|
\le Cm\lambda_RR^{-2}(1+r)^{-2}.
\tag{QT16}
\]
For the near part, shell summation, split at \(r=m\), gives
\[
\sum_{r\le R}(r+1)\min\{(1+r)^{-3/2},m(1+r)^{-5/2}\}
\le C\sqrt m.
\tag{QT17}
\]
The \(r=0\) term is present. For the far part, retaining QT12 gives
\[
\sum_{r>R}(r+1)(1+r/R)^{-3}(1+r)^{-2}\le C.
\tag{QT18}
\]
Insert QT15–18 and QT12 into QT14:
\[
E|T_R^m(g)-T_R^0(g)|^2
\le Cp_3(g)^2\frac R{\lambda_R}
\left[\lambda_RR^{-3/2}\sqrt m
+m\lambda_RR^{-2}\right]
\le Cp_3(g)^2\sqrt{m/R}.
\tag{QT19}
\]
Reflection handles negative \(m\); if \(|m|\ge R\), the first part of QT6 and the triangle inequality give the result after increasing \(C\). This proves QT6 for all integers \(m\). The same increment estimate holds between any two parallel lattice planes by translation.

There is no use of a GHS estimate with the small true variance of the signed difference. That shortcut can fail even for two strongly correlated spins. Only its second moment is small here; higher-moment convergence below uses a positive envelope and interpolation.

## 4. The actual joint trace and all moments

The exact thin-layer identity is
\[
\Phi_R(\rho_\epsilon\otimes g)
=\frac1R\sum_m\rho_\epsilon(m/R)T_R^m(g).
\tag{QT20}
\]
Its discrete total mass \(L_{R,\epsilon}=R^{-1}\sum_m\rho_\epsilon(m/R)\) tends to one at each fixed \(\epsilon>0\), and is bounded uniformly when \(R\epsilon\ge1\). Minkowski and QT6 give
\[
\|T_R^0(g)-\Phi_R(\rho_\epsilon\otimes g)\|_2
\le Cp_3(g)\bigl[
|1-L_{R,\epsilon}|+L_{R,\epsilon}\epsilon^{1/4}\bigr].
\tag{QT21}
\]
This retains the discrete mass error and proves QT7 in the declared order.

For completeness, the compactness and law-identification steps can be carried out on the same probability space as each chosen bulk limit. The block-variance comparison after QT4 and the existing [variance-field theorem](../../../../../near-complete-posterior-continuation/mf-source-synthesis/sources/variance-field.md) give tightness of \(\Phi_R\) in a separable negative Hermite space, uniform bounds for all Schwartz mixed moments, and nonzero limits; in this normalization \(E\Phi_R(w)^2=1\).

For the plane use the two-dimensional Hermite operator \(H=-\Delta+|z|_2^2+1\), its real product eigenfunctions \(h_\eta\) and eigenvalues \(\Lambda_\eta=2|\eta|+3\). Define
\(\|u\|_{-q}^2=\sum_\eta\Lambda_\eta^{-2q}|u(h_\eta)|^2\).
The usual ladder formulas and two-dimensional \(H^2\) Sobolev bound give \(p_3(h_\eta)\le C\Lambda_\eta^{5/2}\): there are at most three coordinate factors and two derivatives. Therefore QT6 gives
\[
\sup_{R,m}E\|T_R^m\|_{-4}^2
\le C\sum_\eta\Lambda_\eta^{-8+5}<\infty.
\tag{QT22}
\]
The sum converges because the multiplicity grows linearly. Hermite expansion identifies this Hilbert-valued version with the actual atomic tempered distribution. Balls in this \(H^{-4}\) are compact in \(H^{-5}\), which embeds continuously in the strong \(\mathcal S'\) topology.

At a fixed bulk law subsequence, use mixed moment convergence at every pair of fixed widths in QT21:
\[
\|\Phi(\rho_\epsilon\otimes g)-\Phi(\rho_{\epsilon'}\otimes g)\|_2
\le Cp_3(g)(\epsilon^{1/4}+\epsilon'^{1/4}).
\tag{QT23}
\]
Thus the trace in QT8 exists. The same summable Hermite bound proves Cauchy convergence in \(L^2(\Omega;H^{-4}(\mathbb R^2))\). A countable almost-sure subsequence of these measurable bulk smearings supplies a measurable Hilbert-valued version. Comparing two different mollifiers through the same actual lattice plane in QT21 proves independence of the mollifier.

Joint tightness follows from the two Hilbert bounds. In any joint limit, QT21 and lower semicontinuity (or uniform integrability of squares) identify the plane evaluation with the just-constructed trace as \(\epsilon\downarrow0\). Do this simultaneously on a countable dense Schwartz family and use distributional continuity. Every joint subsequential law is then the same prescribed bulk law together with its measurable trace. This proves the no-further-subsequence assertion in QT8.

Ordinary ferromagnetic Wick bounds, with absolute coefficients on the plane, give
\[
E|T_R^m(g)|^{2k}\le(2k-1)!![Cp_3(g)^2]^k
\tag{QT24}
\]
for every fixed \(k\). The same type of bound holds for a positive sum of two such plane envelopes, by the \(L^2\) triangle inequality followed by Wick. Thin layers inherit it from their bounded positive total weight in QT20. Interpolation between QT21 and those higher bounds gives the thin-layer convergence in every fixed finite \(L^p\); Hölder supplies uniform integrability of every fixed mixed bulk-plane polynomial. Consequently all the moments claimed in QT8 converge.

For any fixed finite set of physical heights \(t\), replace \(m\) by a nearest integer to \(tR\) and translate the mollifier to \(t\). QT6 controls the rounding error. This gives the same joint statement for finitely many parallel traces of the one bulk field. It makes no assertion of samplewise Hölder continuity in the height parameter.

## 5. Covariance on the plane, without a contact ambiguity

Let
\[
K_R(x/R)=R^6V_R^{-1}G(x).
\tag{QT25}
\]
QT10–11 give local uniform boundedness and equicontinuity of its interpolation away from zero. Along the specified bulk-field law subsequence, separated bulk test covariances identify the unique locally uniform limit \(K\), exactly as in the proof of [two-point-kernel §2–3](../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/two-point-kernel.md). In the present SQ case the diagonal mass is uniformly negligible: the bulk covariance measure in a radius-\(\epsilon\) ball is at most \(C(\epsilon+R^{-1})^{3/2}\), by QT9 and \(V_R\asymp R^3\lambda_R\). Thus no covariance contact remains on this selected family.

The limiting bound is
\[
0\le K(x)\le C
\begin{cases}
|x|_\infty^{-3/2},&0<|x|_\infty\le1,\\
|x|_\infty^{-1},&|x|_\infty\ge1.
\end{cases}
\tag{QT26}
\]
In two dimensions the near-origin exponent \(3/2\) is integrable. More explicitly, in a fixed plane box the actual covariance diagonal neighborhood, including coincident lattice sites, is bounded by
\[
\frac{R^2}{V_R}
\sum_{\substack{z/R,w/R\in[-A,A]^2\\|z-w|_\infty\le\epsilon R}}
G((0,z-w))
\le C_A(\epsilon+R^{-1})^{1/2}.
\tag{QT27}
\]
Indeed there are \(O_A(R^2)\) possible \(z\), and the inner shell sum is at most \(C\lambda_RR^{-3/2}(1+\epsilon R)^{1/2}\). Multiplication by \(R^2/V_R\) gives the displayed bound.

Cut out that neighborhood, use the locally uniform convergence of QT25 and the Riemann sums on the remaining compact set, and finally let \(\epsilon\downarrow0\). Schwartz truncation is uniform by QT12–13. Hence
\[
E[T(g)T(h)]
=\iint_{\mathbb R^2\times\mathbb R^2}
g(z)h(w)K((0,z-w))\,dz\,dw.
\tag{QT28}
\]
The continuous representative away from zero is being restricted; this is not an arbitrary restriction of an almost-everywhere three-dimensional representative. Mixed bulk-plane covariances follow from QT8. If the bulk law is Gaussian, its linear mean-square trace is jointly Gaussian with it. No Gaussianity premise was used to construct that trace.

## 6. The plane spectral normalization is \(\lambda_R/R\) on this same list

Fix \(0\not\equiv\zeta\in C_c^\infty(\mathbb R^2)\), \(\zeta\ge0\), and define the actual positive covariance norm
\[
\lambda_R^{\rm pl}
=\left\|\left(\sqrt{\zeta(z/R)}G((0,z-w))
\sqrt{\zeta(w/R)}\right)_{z,w:\zeta(\cdot/R)>0}\right\|.
\tag{QT29}
\]
Then, on the original SQ list,
\[
\boxed{\qquad c_\zeta\,\frac{\lambda_R}{R}
\le\lambda_R^{\rm pl}\le
C_\zeta\,\frac{\lambda_R}{R}.\qquad}
\tag{QT30}
\]
For the upper bound, the rescaled support has bounded diameter. Each Schur row is bounded by a constant times the plane sum in a radius-\(C_\zeta R\) disk. QT10 and two-dimensional shells bound that sum by \(C_\zeta\lambda_R/R\), also when the support diameter exceeds one.

The lower bound uses an already established all-scale comparison in [plane-susceptibility-lower-bound §2–3](../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/plane-susceptibility-lower-bound.md). Here is its short proof in the needed form. Let \(q(k)=G(ke_1)\) and \(H_n=\sum_{k=0}^n(k+2)q(k)\). MMS gives
\[
\chi_R\le CRH_R,\qquad
\chi_n^{\rm pl}:=\sum_{|z|_\infty\le n}G((0,z))\ge cH_n.
\tag{QT31}
\]
Also \(q\) is decreasing and \(H_n\ge cn^2q(n)\); consequently \(H_R\le C_b H_n\) whenever \(bR\le n\le R\), for a fixed \(b>0\). For a positive square patch of \(\zeta\) with side of order \(R\), the Rayleigh vector \(u_z=\mathbf1_{\rm patch}(z)/\sqrt{\zeta(z/R)}\) gives
\(\lambda_R^{\rm pl}\ge c_\zeta\chi_n^{\rm pl}\) with \(n\asymp_\zeta R\), by the overlap count of a square and its translates. QT31 and the fixed-factor comparison imply
\(\lambda_R^{\rm pl}\ge c_\zeta\chi_R/R\asymp_\zeta\lambda_R/R\).
If the patch is larger than needed, take a smaller fixed patch. This proves QT30.

The same overlap argument with any fixed nonzero nonnegative smooth plane test \(g\) gives
\[
E|T_R^0(g)|^2\ge c_g>0
\tag{QT32}
\]
on a scale tail. QT24 passes the lower bound to the trace. This proves the nondegeneracy claim in Theorem QT.

For the original plane precision \(s_{(0,z)}=\alpha\zeta(z/R)/\lambda_R^{\rm pl}\), its expression in bulk units \(s_i=\alpha w_R(i)r_R(i)/\lambda_R\) requires
\[
r_R(0,z)=\frac{\lambda_R}{\lambda_R^{\rm pl}}\,
\frac{\zeta(z/R)}{w_R(0,z)},\qquad r_R=0\ \hbox{off the plane}.
\tag{QT33}
\]
On a fixed positive patch \(r_R\asymp_\zeta R\), and globally \(\|r_R\|_\infty\asymp_\zeta R\). Its weighted mass \(\sum_i w_R(i)r_R(i)/W_R\) is of order one. Thus the original SQ hypothesis sharpens the lower estimate \(c\sqrt R\) in the bounded-profile manuscript's RP45 to the two-sided order \(R\). It does not extend that manuscript's bounded-profile theorem to a microscopic plane.

## 7. A direct information budget for a shrinking profile

This assertion uses the original Gaussian source but does not require Binder vanishing or any spatial regularity of the observation profile. At fixed \(R\), let \(r_R(i)\ge0\) be any deterministic array of finite weighted mass
\[
m_R=\frac1{W_R}\sum_iw_R(i)r_R(i)<\infty,\qquad
s_i=\alpha w_R(i)r_R(i)/\lambda_R,\qquad
\pi_i=s_i/(1+s_i).
\tag{QT34}
\]
Observe all corresponding Gaussian coordinates, or the complete original erasure mask and selected spins. Let
\[
A_R^a=V_R^{-1/2}\sum_xv_x^a\sigma_x,\quad
|v_x^a|\le C_aw_R(x),\quad
F:\mathbb R^d\to\mathbb R\ \hbox{globally }L_F\hbox{-Lipschitz},\quad
B^2=L_F^2\sum_a C_a^2.
\]
The centered complete posterior energies satisfy, for every finite \(\alpha>0\),
\[
\boxed{\quad
0\le E\left|E[F(A_R)-EF(A_R)\mid Y^\bullet]\right|^2
\le \frac{W_R\lambda_R}{V_R}\,B^2\alpha m_R
\le CB^2\alpha m_R,\qquad\bullet\in\{G,E\}.
\quad}
\tag{QT35}
\]
There is no small-\(s_i\) assumption in this single-channel energy bound.

To prove it, the weighted spin-Lipschitz envelope is
\(b_x=L_FV_R^{-1/2}(\sum_a(v_x^a)^2)^{1/2}\le Bw_R(x)/\sqrt{V_R}\).
For any previously revealed local Gaussian fields or signed pins, the normalized target half jump at \(i\) is bounded by
\[
a_i^b:=\sum_xb_xG(x,i)\le B\lambda_R/\sqrt{V_R}.
\tag{QT36}
\]
This is the ordered-coupling plus original Ding–Song–Sun mechanism proved for these targets in [LG2–LG3](https://github.com/TheorySwampland/ising-model/blob/6e7c48b5a02105e248f7ca77c085e90682216006/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/lipschitz-target-complete-channel-comparison.md); its scalar and signed-vector antecedents are explicitly credited there.

For an erasure at \(i\), binary regression gives energy increment at most \(\pi_i(a_i^b)^2\). For a Gaussian coordinate of precision \(s_i\), the same binary regression and scalar posterior martingale give at most \(s_i(a_i^b)^2\). In the latter statement the scalar posterior variance gain obeys \(M(s,m)\le s(1-m^2)\le s\), at every \(s\ge0\). Sum the orthogonal martingale increments from the empty record. In either experiment their sum is at most
\[
\sum_i s_i(a_i^b)^2
\le B^2\lambda_R^2V_R^{-1}\,\alpha\lambda_R^{-1}
\sum_iw_R(i)r_R(i),
\]
which is QT35. Constants in \(F\) cancel. The target and its envelope remain deterministic.

The finite proof is taken first in finite free outer boxes with finite source and observation sets, keeping the infinite-state normalization and covariance majorant. Free-volume limits pass by finite spin atoms and finite Gaussian mixtures. Remove the summable target cutoff next, then increase the observation windows on the original common noise or flag family. Conditional expectations converge in \(L^2\). At fixed \(R\), \(\sum_i\pi_i\le\alpha W_Rm_R/\lambda_R<\infty\); all absence flags remain part of the complete erasure record. These ordered limits prove QT35 for the stated full experiments.

For example, if \(r_R\le L_R\) and is supported in a strip of at most \(2h_R+1\) coordinate layers, its Gaussian mass gives
\[
m_R\le CL_R\min\{1,(h_R+1)/R\}.
\tag{QT37}
\]
Consequently \(\alpha_RL_R(h_R+1)/R\to0\) forces the complete energies in QT35 to vanish, uniformly over any fixed displayed target envelope. This is an actual information loss for this underweighted thin experiment. At the naturally calibrated plane in QT33, the profile mass instead stays of order one, so that conclusion is unavailable.

## 8. What is closed and what is still required

The new conclusions are QT6–QT8 on the original SQ list without (P), the same-list plane calibration QT30–QT33, and the direct profile-mass budget QT35. QT9–QT28 supply the spatial and joint-law steps that a selected variance statement by itself would not supply. The trace mechanism, Hermite realization, and normal-mollifier identification retain the prior 3.3.5 contribution. The observation half-jump mechanism retains LG/DSS and its disclosed antecedents. No priority claim over all literature is made.

The recently published [RP retained-profile theorem](https://github.com/TheorySwampland/ising-model/blob/6e7c48b5a02105e248f7ca77c085e90682216006/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/bounded-profile-retained-smooth-sufficiency.md) supplies finite smooth sufficiency for each fixed bounded macroscopic profile under the same-SQ hypothesis \(\delta_R\to0\). Its original one-pass retained rule has the additional positive-row-margin range \(\alpha L\le1/4\). Its full author and review were read for this continuation, but the entire upstream FA/LP/SA proof chain was not freshly independently audited here. RP is used to identify the remaining interface, not as an input to the trace proof.

QT8 constructs the actual trace. It does not show that the conditional mean of an interior observable given every microscopic separating spin is approximable by functions of this trace, or by a fixed-strength sparse record. Weak convergence and moment convergence do not pass conditional expectations without such an information estimate. QT33 and QT37 quantify why a bounded-height strip cannot simply be shrunk and renamed as the calibrated plane channel.

No positive Binder amplitude, no sequence with vanishing Binder defect, no fixed pure-power normalization, and no unique all-real-mesh field are constructed. The existing scalar OS and Euclidean properties of the variance-normalized bulk subsequential fields remain in their previously proved ranges. The full non-Gaussian Möbius-covariant limit in the original question remains open.

## Sources and review scope

All newly fetched repository sources in this note are fixed at commit \(6e7c48b5a02105e248f7ca77c085e90682216006\). Only the present unit and scratch caches were written. The adjacent batch-14 source record gives exact source and draft bytes, Git blob identities, actual reading ranges, and review roles. The prior 3.3.5 plane author and its review, RP author and its review, LG author, and the relevant own absolute-gradient and normalization proofs were actually read; the full RP upstream chain and the full primary spectral/DSS papers are not represented as freshly audited.

The proof is analytic. No finite lattice simulation would verify its scale-uniform or conditional-law assertions, and none is used as a substitute.
