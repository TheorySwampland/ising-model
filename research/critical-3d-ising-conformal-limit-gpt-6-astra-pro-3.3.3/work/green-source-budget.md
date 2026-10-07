# Poisson smoothing, an actual susceptibility refinement, and the Dirichlet coefficient barrier

2026-10-07，Ising 3.3.3。GP1–GP31 已通过[完整非作者复核](review-green-source-budget.md)，接续已发布的[实际偶扇区证书](even-sector-spectral-certificate.md)。冻结候选的精确身份及采用时的非数学文字调整见审查记录；正文使用实际临界 free state，其他 unit 仅作只读来源。

There are two outcomes. First, replacing the infrared endpoint cost in the already established DF/B6 mechanisms with the actual MMS susceptibility bound gives a uniform intrinsic refinement of the mixed and full-bond point bounds. Second, positive half-space Poisson smoothing does produce a well-defined actual even primitive with finite-source approximants, but it cannot reduce the required coefficient cost **through the existing Dirichlet majorant**. A deterministic Fourier inequality proves that this failure is shared by every finite trace-free symmetric-bond profile using that majorant, including signed profiles. It is not a lower bound on the actual Ising OS error, and therefore does not disprove ES30.

## 1. Fixed actual inputs

The state, \(q=(K_1-K_2)(1,0,0)\), native time OS space, positive transfer \(T\), tangential unitaries \(U_z\), and contact-subtracted Dirichlet estimate are precisely those in the frozen ES source manifest. For clarity, the actual proof inputs used below are:

- 3.3.4 `work/bond-source-limit.md` at commit `52d694c8b02206c991d8d7483f129b8eeddcbb41`, blob `b8e7e4b9bc294fa1e0ec56ccbea4bb8d33601277`: B1–B6, the complete B6 proof B7–B11, and B23a.
- 3.3.5 `work/dirichlet-fusion-transfer.md` at `ebb004c0d9f62e2e27cd89c79249941493201241`, blob `a51e8ffcc5823000693a74635c7f653fd8845463`: DF7, DF13, the Fourier point test DF22, and DF24–DF28. Its HQ premise is discharged by the fixed actual HQ audit, not assumed anew.
- Unit 2 `research/critical-3d-ising-conformal-limit-2/msg/anisotropic-contact-covariance.md` at `db4d44703309c9d88a38273b44e4dd55c9b21060`, blob `577686c156996263c9573fa4ab720585d3c9f46c`: (61), (64), and especially the actual MMS consequence (65). This unit is distinct from the directory ending in `gpt-6-astra-pro-3.3.2`; the adopted ES source table has corrected this display label without changing its already correct path or content pin.

Write
\[
\chi_R=\sum_{|z|_\infty\le R}G(z),\qquad
\delta_R=\chi_R/R^3,\qquad r_R=\chi_R/R^2.
\tag{GP1}
\]
For every fixed \(c>0\), the imported MMS consequence is
\[
\sup_{|z|_\infty\ge cR}G(z)\le C_c\delta_R.
\tag{GP2}
\]
All assertions below are in the prescribed actual critical free state. No scalar scaling law or anomalous exponent is assumed. Constants can depend on the model, a fixed derivative list and fixed separation geometry, but never on the scale or the locations within that geometry.

## 2. Intrinsic actual mixed and full-bond bounds

For \(R=|x-y|_\infty\) sufficiently large, and any fixed finite lists of lattice differences with total order \(m=|\alpha|+|\beta|\), one has
\[
\left|\nabla_x^\alpha\nabla_y^\beta
\operatorname{Cov}(\bar B_i(x),\bar B_j(y))\right|
\le C_{\alpha,\beta}\chi_R^2 R^{-6-m},
\tag{GP3}
\]
\[
\left|\nabla_x^\alpha\nabla_y^\beta
\operatorname{Cov}(Q_i(x),\bar B_j(y))\right|
\le C_{\alpha,\beta}\chi_R R^{-11/2-m}.
\tag{GP4}
\]
Equivalently these are the old B6 and B5 powers multiplied respectively by \(r_R^2\) and \(r_R\). Since the infrared bound gives \(r_R\le C\), they recover the prior estimates. They give smaller numerical scale bounds when the actual susceptibility ratio is smaller; no unconditional assertion \(r_R\to0\) is added.

### 2.1 Proof of GP3

Use the same three unimodular native normals and low-box cutoff as B7–B11. For every low anchor in that enlarged box, reflect the low bond to the positive side of a plane in the separating gap and shift the high bond inward by \(n_vv\), with \(n_v\asymp R\). Both resulting bonds have all primitive spin endpoints at distance at least \(cR\) from the reflection plane. Every spin correlation in the two Lebowitz products consequently has separation at least \(c'R\). GP2 gives, on each of the two sides,
\[
\|F\|_\theta\le C\delta_R,
\qquad \|H\|_\theta\le C\delta_R.
\tag{GP5}
\]
There is no assumption that the two spins inside an individual bond are separated. Centering removes the internal pairing, as in B4.

The positive-transfer estimate now reads, for each fixed order \(s\ge0\),
\[
\left|\nabla_{-v}^{s}
\operatorname{Cov}(\bar B_i(a),\bar B_j(y))\right|
\le C_s\delta_R^2 R^{-s}.
\tag{GP6}
\]
The scale \(\delta_R\) here is fixed throughout the entire low box. No derivative of \(\chi_R\) or moving pointwise bound is taken.

For the cutoff kernel \(f\) of B9, the discrete product rule and the \(O(R^3)\) sites give
\[
\|A_{R,s}^{1/2}f\|_2
\le C_s R^{3/2}\delta_R^2.
\tag{GP7}
\]
The point test in B11 has norm at most \(C R^{-3/2-m}\) when \(2s>3+2m\). Pairing it with GP7 proves \(C\delta_R^2R^{-m}\), which is GP3. All transfers are used separately in their own native spaces before the ordinary Fourier point test. Moving a fixed second-endpoint difference to the first endpoint uses translation invariance; the finitely shifted separations are comparable to \(R\), and the same GP2 geometry holds once the fixed derivative list is chosen.

### 2.2 Proof of GP4

In the mixed DF24 geometry, the external centered pair has all its shifted primitive endpoints at distance at least \(cR\) on the positive side. Replace the last inequality of DF24 by
\[
\|X_{u',z'}\|_\theta^2\le C\delta_R^2.
\tag{GP8}
\]
The low-side \(Q\) source keeps exactly its actual HQ Dirichlet cost. Thus the replacement for DF25 is
\[
\left|\sum_a\overline{h(a)}^{\mathsf T}
\nabla_{-v,a}^{s}\operatorname{Cov}(Q(a),X_{u,z})\right|
\le C_s\delta_R R^{-s}\,\mathcal E(h)^{1/2}.
\tag{GP9}
\]
The compact-cutoff test \(\psi B_R^{-1/2}h\) is still a finite source. The DF13 estimate and ordinary \(\ell^2\) duality therefore give the replacements
\[
\|\nabla_v^s u_R\|_2\le C_s\delta_R R^{-s},
\qquad
\|A_{R,s}^{1/2}u_R\|_2\le C_s\delta_R.
\tag{GP10}
\]
The Dirichlet point test retains its norm \(CR^{-5/2-m}\), with the same strict condition \(2s>2m+5\). Consequently
\[
|\nabla^m\operatorname{Cov}(Q_i(x),X_{u,z})|
\le C_m\delta_R R^{-5/2-m}.
\tag{GP11}
\]
The adjacent endpoints \(u=y,z=y+e_j\) satisfy the required common separation geometry, giving GP4. GP11 is also valid for the other external centered pairs in the explicitly stated DF24 geometry; it is not being extended to two arbitrarily placed external points without a common separating gap.

### 2.3 Consequence for the already constructed normal primitive

For \(S\ge R\) large, GP2 with \(c=1\) implies
\[
\chi_S\le C(S/R)^3\chi_R.
\tag{GP12}
\]
Indeed the contribution of \(\Lambda_R\) is \(\chi_R\), and every remaining site has correlation at most \(C\chi_R/R^3\), with at most \(CS^3\) such sites. This bound is uniform in the possibly unbounded ratio \(S/R\); it is not an unspecified fixed-factor constant.

Let \(a=(I-T)^{-2}q\) be the frozen ES14 vector, and let \(b_e\) be a centered nearest-neighbor bond with primitive endpoints in \(t\ge1\). Apply GP4 at the actual anchor separation \(D\ge R+n+1\). Combining it with GP12 yields
\[
|\langle T^nq,T^Rb_e\rangle_\theta|
\le C\chi_R R^{-3}(R+n+1)^{-5/2}.
\]
The absolutely convergent ES14 series therefore gives
\[
|\langle a,T^Rb_e\rangle_\theta|
\le C\chi_R R^{-7/2}
=Cr_R R^{-3/2}.
\tag{GP13}
\]
This constant is uniform in the location of the positive-half bond. A finite real bond source has the same bound multiplied by its actual coefficient mass \(\sum_e|c_e|\). GP13 does not control the norm obtained by testing against an uncontrolled family of growing sources.

## 3. A genuine positive half-space Poisson smoothing

This section constructs an auxiliary spatial averaging kernel; it does not change the Ising law. Let \(\Pi(z)\) be the distribution of the tangential location at which the simple nearest-neighbor walk on \(\mathbb Z^3\), started at \((1,0,0)\), first hits the plane \(t=0\). Its time coordinate is a recurrent lazy symmetric walk on \(\mathbb Z\), so this hitting distribution has total mass one. It is symmetric, and the successive descents through integer levels show that starting at height \(n\) produces \(\Pi^{*n}\).

Write
\[
w_\parallel(p)=4\sin^2(p_1/2)+4\sin^2(p_2/2),
\qquad
\cosh\omega(p)=1+\tfrac12w_\parallel(p),
\qquad \alpha(p)=e^{-\omega(p)}.
\tag{GP14}
\]
To verify its Fourier transform without importing a random-walk asymptotic, the bounded functions
\(u_n(p)=\mathbb E_{(n,0)}e^{ip\cdot Z_\tau}\) satisfy
\[
u_{n+1}+u_{n-1}=(2+w_\parallel(p))u_n,
\qquad u_0=1.
\tag{GP15}
\]
For \(p\ne0\) the two roots are \(\alpha\) and \(\alpha^{-1}\); boundedness eliminates the latter. At \(p=0\), almost-sure hitting gives \(u_n=1\). Hence \(\widehat\Pi(p)=\alpha(p)\).

The operator
\[
A=\sum_z\Pi(z)U_z
\tag{GP16}
\]
exists in operator norm, satisfies \(0\le A\le I\), and commutes with \(T\). Positivity follows from the explicit nonnegative Fourier multiplier \(\alpha\), in addition to the fact that \(\Pi\) is a probability kernel. Thus \(S=TA\) is a positive contraction in the same actual OS space. Set
\[
a_P=(I-S)^{-2}q
=\sum_{n\ge0}(n+1)T^nA^nq.
\tag{GP17}
\]
Since \(\|T^nA^nq\|\le\|T^nq\|\le C(n+1)^{-5/2}\), this series converges absolutely in the actual OS norm. At each fixed \(n\), \(A^nq\) is an ordinary \(L^2\) limit of finite real bond sources, by \(\sum_z\Pi^{*n}(z)=1\) and boundedness of the seed. All primitive spins stay at positive time. The complete series is only asserted to converge in OS norm.

This is a different vector from the normal ES14 primitive. Its inverse multiplier \(1-e^{-E}\alpha(p)\) is comparable to \(\max(E,|p|)\) near the origin. Thus its low-frequency second-power target is equivalent to the same joint sixth-power target as ES12; it is not a proof of that target.

For \(0<\varepsilon\le1/2\), use the Abel approximation
\[
a_{P,\varepsilon}=(I-(1-\varepsilon)S)^{-2}q
=\sum_{n\ge0,z}(n+1)(1-\varepsilon)^n
\Pi^{*n}(z)T^nU_zq.
\tag{GP18}
\]
The coefficient sum is finite, so this is also a bounded actual spin observable, obtained as an ordinary \(L^2\) limit of finite positive-half sources. The coefficients of each orientation have one sign. On collecting the actual centered-edge coefficients, their total absolute mass is **exactly**
\[
\mathsf B(a_{P,\varepsilon})
=2\sum_{n\ge0}(n+1)(1-\varepsilon)^n
=2\varepsilon^{-2}.
\tag{GP19}
\]
Tangential averaging does not alter this equality. Each orientation contributes the scalar profile's total mass, and the two orientations correspond to different physical edges.

Let \(\eta=1-e^{-E}\alpha(p)\). The actual joint fifth-power bound gives \(\mu_q\{\eta\le t\}\le Ct^5\). On \(\eta\le\varepsilon\) the difference of the two inverse-square multipliers in GP17–GP18 is at most \(\eta^{-2}\); on \(\eta>\varepsilon\) it is at most \(C\varepsilon\eta^{-3}\). Integrating its square gives
\[
\begin{aligned}
\|a_P-a_{P,\varepsilon}\|_\theta^2
&\le \int_{\eta\le\varepsilon}\eta^{-4}\,d\mu_q
+C\varepsilon^2\int_{\eta>\varepsilon}\eta^{-6}\,d\mu_q\\
&\le C\varepsilon.
\end{aligned}
\tag{GP20}
\]
The first integral is the same Stieltjes integration as ES9. For the second, integration by parts against \(Ct^5\) bounds it by \(C/\varepsilon\); frequencies bounded away from zero only add a finite constant. Consequently the available estimate certifies error \(O(R^{-1})\) by taking \(\varepsilon\asymp R^{-2}\), with edge coefficient mass \(O(R^4)\). Choosing a larger \(\varepsilon\) in order to satisfy the ES susceptibility budget does not come with the required error estimate.

The improved mixed estimate GP13 also holds with \(a_P\) in place of \(a\). The normal gap is still at least \(R+n+1\) after every tangential shift, and the nonnegative averaging weights have sum one. This extra modulus does not reduce GP19.

## 4. A sharp obstruction to using the Dirichlet majorant for this approximation

The obstruction below is deterministic and uses no comparison probability model. It explains why changing the smooth cutoff or permitting signed trace-free profiles does not fix the source budget while using only the present HQ majorant.

Put the scalar profile
\[
h(t,z)=t\Pi^{*(t-1)}(z)\,1_{t\ge1},
\qquad v=(0,1,-1).
\tag{GP21}
\]
The variable \((t,z)\) is the actual spin anchor. The profile \(vh\) represents GP17 in the OS limit, not as an absolutely summable ordinary source.

For the ordinary three-dimensional Fourier variable \(k=(k_0,p)\), let
\[
W(k)=4\sin^2(k_0/2)+w_\parallel(p).
\]
The Abel limit of its Fourier transform is
\[
\widehat h(k)=\frac{e^{ik_0}}{(1-\alpha(p)e^{ik_0})^2}.
\tag{GP22}
\]
The sign of \(k_0\) depends on Fourier convention and is immaterial to the estimates. The numerator retains the actual seed's time-1 anchor. The exact root identity \(\alpha+\alpha^{-1}=2+w_\parallel\) gives
\[
|1-\alpha e^{ik_0}|^2=\alpha W(k),
\qquad
|\widehat h(k)|=\frac1{\alpha W(k)}.
\tag{GP23}
\]
The multiplier \(\alpha\) lies between \(5-\sqrt{24}>0\) and 1 on the entire tangential torus. Thus \(\widehat h\) is locally integrable and
\[
\mathcal E(h)
=\int_{\mathbb T^3}W(k)|\widehat h(k)|^2\,\frac{dk}{(2\pi)^3}
<\infty,
\tag{GP24}
\]
because the integrand is comparable to \(|k|^{-2}\) near zero in three dimensions. This specifies the homogeneous Dirichlet profile by its explicit locally integrable multiplier, with no unspecified zero-mode addition.

For \(h_\varepsilon(t,z)=(1-\varepsilon)^{t-1}h(t,z)\), elementary denominator estimates give
\[
|\widehat h-\widehat h_\varepsilon|
\le \frac{C\varepsilon}{W(k)(\sqrt{W(k)}+\varepsilon)}.
\tag{GP25}
\]
Indeed \(|1-(1-\varepsilon)\alpha e^{ik_0}|\asymp\sqrt{W(k)}+\varepsilon\), and subtracting the inverse squares supplies a numerator bounded by \(C\varepsilon(\sqrt W+\varepsilon)\). Integrating GP25 on small radial shells, and bounding the remaining torus, gives
\[
\mathcal E(h-h_\varepsilon)
\le C\varepsilon^2\int_0^1\frac{ds}{(s+\varepsilon)^2}
+C\varepsilon^2
\le C\varepsilon.
\tag{GP26}
\]
In particular the Abel profiles converge in homogeneous Dirichlet norm. Each \(h_\varepsilon\) is in \(\ell^1\); truncating its tangential and normal support converges in \(\ell^2\) and hence in Dirichlet norm. All those truncations remain finite positive-half sources. The actual HQ bound can therefore be passed through these limits to give, for every finite trace-free vector profile \(g\) with positive primitive support,
\[
\|a_P-Q(g)\|_\theta^2
\le C_H\mathcal E(vh-g).
\tag{GP27}
\]
This is a valid **upper** certificate, with the source-to-observable passages explicitly retained.

### 4.1 Lower bound on the cost of that upper certificate

For any finite real trace-free vector profile \(g\), collect its actual symmetric-bond edge coefficients:
\[
c_i(x)=\tfrac12\{g_i(x)+g_i(x+e_i)\},
\qquad
\mathsf B(g)=\sum_{i,x}|c_i(x)|.
\tag{GP28}
\]
No sign condition on \(g\) or on these coefficients is imposed. There is a fixed constant \(c>0\) such that
\[
\boxed{\quad
\mathcal E(vh-g)\ge c\,(1+\mathsf B(g))^{-1/2}.
\quad}
\tag{GP29}
\]
The same statement holds for absolutely summable profiles for which GP28 is finite.

**Proof.** On a fixed small ball around \(k=0\), the averaging multipliers satisfy \(|(1+e^{ik_i})/2|\ge1/2\). Therefore
\[
|\widehat g(k)|_{\mathbb C^3}
\le 2\sum_i|\widehat c_i(k)|
\le 2\mathsf B(g).
\tag{GP30}
\]
By GP23 and \(|v|=\sqrt2\), \(|v\widehat h(k)|\ge c_0|k|^{-2}\) on that ball. Choose a sufficiently small fixed \(c_1>0\). On
\[
|k|\le c_1(1+\mathsf B(g))^{-1/2}
\]
the target magnitude is at least twice the bound in GP30. Hence
\[
|v\widehat h(k)-\widehat g(k)|\ge c_2|k|^{-2}.
\]
Since \(W(k)\ge c_3|k|^2\), integrating the Dirichlet energy over this ball gives
\[
\mathcal E(vh-g)
\ge c_4\int_0^{c_1(1+\mathsf B(g))^{-1/2}}ds
=c_5(1+\mathsf B(g))^{-1/2}.
\]
This proves GP29. High-frequency cancellations among the two neighboring coefficients in GP28 cannot evade GP30, which uses only a ball where those averaging multipliers are bounded away from zero. \(\square\)

For the positive Abel family, GP19, GP26 and GP29 show that its squared Dirichlet error is of exact order \(\varepsilon\). Its cost-error exponent is therefore optimal within this Dirichlet-majorant approach, even against arbitrary signed finite trace-free vector profiles.

In particular, to certify OS error \(O(R^{-1})\) by making the right side of GP27 \(O(R^{-2})\), GP29 requires
\[
\mathsf B(g_R)\ge cR^4-1.
\tag{GP31}
\]
The intended coefficient budget \(CR^2/\chi_R\) is at most \(CR^2\), since \(\chi_R\ge G(0)=1\). For all sufficiently large \(R\), no finite trace-free profile can meet both this budget and that Dirichlet error bound. This is a uniform statement about the entire specified approximation method, not just one failed truncation.

The conclusion must not be reversed: HQ supplies only GP27, not a lower bound on the actual OS norm. The actual Ising error could be much smaller than its Dirichlet majorant. Nor does GP29 cover every unrestricted centered-bond source permitted in ES30, since a general bond source need not arise from a trace-free symmetric profile. Thus neither ES30 nor the joint sixth-power estimate has been disproved.

## 5. Effect on the original research question

GP3–GP4 and GP13 are actual Ising improvements of scale-dependent upper bounds. Their full proofs retain the real source identity, the common primitive-spin separation, fixed derivative orders and the same native transfer spaces. They give an explicit \(r_R\) modulus wherever the old mixed endpoint used only its uniform infrared bound.

They do not improve the \(Q\)-\(Q\) fifth-power bound: the other endpoint in the two-Dirichlet DF argument was already controlled by the sharper \(Q\) cost, and replacing it by a full-bond bound does not provide the missing derivative power. No assertion that \(r_R\to0\), no actual sixth-power spectral estimate, and no positive separated response has been proved here.

The Green calculation resolves a concrete proposed way to obtain that missing input. Positive half-space smoothing does preserve genuine even Ising sources and avoids crossing the reflection plane, but its low-frequency potential has the \(|k|^{-2}\) singularity responsible for GP29. A successful low-mass approximation must use a further actual cancellation in the reflection form, a source outside the trace-free Dirichlet class with separately controlled norm, or another genuine spectral estimate. Simply changing the cutoff or invoking an unquantified Green-kernel approximation cannot supply it.

The frozen ES manuscript, the original SCT response requirement, F, and SG4b are unaffected. This continuation supplies an intrinsic actual mixed estimate and a quantified limitation of the suggested approximation method; it does not claim closure of the non-Gaussian conformal-limit problem.
