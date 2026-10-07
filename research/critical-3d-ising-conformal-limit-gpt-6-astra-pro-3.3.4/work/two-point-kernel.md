# Two-point regularity and the contact budget

> 第六批接续（2026-10-07）：[contact-removal.md](contact-removal.md) 已独立证明去掉 \(c_P\delta_0\) 后的正则协方差仍普通正定，并识别全阶配对接触；不宣称完整概率律可独立去白噪声。[rotation-audit.md](rotation-audit.md) 又核准径向性和全部分离点解析。本文的接触轨道与白噪声端点继续有效，实际 \(c_P=0\) 仍未无条件证明。

**Batch 5 continuation, 2026-10-07.** The earlier proof below is retained with its original scope. [tangent-constraint.md](tangent-constraint.md), independently checked in [review-tangent-constraint.md](review-tangent-constraint.md), now proves \(k_P\in C^\infty\) away from zero and the strict-positive-kernel / white-noise dichotomy. [schwinger-measure.md](schwinger-measure.md) identifies a globally absolutely continuous fourth defect even if \(c_P>0\). Unconditional removal of every covariance contact and strict critical fourth amplitude remain open.

Date: 2026-10-07. This note concerns every actual-block-variance field limit in the prescribed critical free nearest-neighbor Ising model on \(\mathbb Z^3\). It proves a locally Lipschitz two-point kernel away from the diagonal, retains a possible covariance contact term, and bounds the limiting fourth deficit by the noncontact part of the covariance. It also identifies the contact transformation along the scale orbit. It does not prove smoothness, remove contact unconditionally, or establish a non-Gaussian limit. The complete [independent review](review-two-point-kernel.md) includes the scale-orbit consequences.

Notation follows [variance-field.md](variance-field.md) and [clustering.md](clustering.md):
\[
G(z)=\mathbb E\sigma_0\sigma_z,\quad
\chi_R=\sum_{\|z\|_\infty\le R}G(z),\quad
\Gamma_L^2=\mathbb E\Big(\sum_{x\in Q_L}\sigma_x\Big)^2,\quad
\Psi_L(f)=\Gamma_L^{-1}\sum_x\sigma_x f(x/L).
\tag{0.1}
\]
The sources are the dimension-independent spectral and MMS statements in [ADC, arXiv:1912.07973v4, §5](https://arxiv.org/html/1912.07973v4), the actual \(d>2\) sliding-scale bound, and the finite current inequality already audited in [contact-normalization.md](contact-normalization.md). All new limiting deductions are given below.

## 1. An absolute gradient estimate

The useful estimate here differs from a relative Harnack bound. There are fixed constants \(C,r_0\) such that
\[
\boxed{\quad
|G(z\pm e_i)-G(z)|
\le C\frac{\chi_r}{r^4},\qquad
r=\|z\|_\infty\ge r_0,\quad i=1,2,3.
\quad}
\tag{1.1}
\]
The denominator is not \(G(z)\). Thus (1.1) does not give comparability between all scales.

Here is a direct derivation that avoids a relative logarithmic loss. Work first at \(\beta<\beta_c\), where ADC Proposition 5.3 gives the positive transfer spectral representation. For a fixed transverse displacement \(y\in\mathbb Z^2\), put
\[
u_n=G_\beta(ne_1),\quad
v_n=G_\beta((n,y)),\quad w_n=u_n+v_n.
\]
Both \(u_n\) and \(w_n\) are Laplace transforms of finite positive measures on \([0,\infty)\). For \(w\), apply the quadratic spectral representation to \(\delta_0+\delta_y\). Its quadratic correlation is exactly \(2u_n+G_\beta((n,y))+G_\beta((n,-y))=2(u_n+v_n)\), so divide the positive measure by two. If \(y=0\), the observable is \(2\delta_0\) and the same factor gives \(4u_n=2w_n\). The finite mass \(w_0\le2\) is enough; no additional universal \(\ell^2\) mass bound is used.

If \(b_n=\int e^{-na}\,d\rho(a)\) for \(\rho\ge0\), and \(k=\lfloor n/2\rfloor\), then
\[
0\le b_n-b_{n+1}
=\int e^{-na}(1-e^{-a})\,d\rho(a)
\le\frac{2}{en}\,b_k.
\tag{1.2}
\]
Indeed \(1-e^{-a}\le a\) and
\(\sup_{a\ge0}a e^{-(n-k)a}=1/[e(n-k)]\le2/(en)\).
MMS gives \(0\le v_k\le u_k\). Hence
\[
|v_{n+1}-v_n|
\le(w_n-w_{n+1})+(u_n-u_{n+1})
\le \frac Cn u_{\lfloor n/2\rfloor}.
\tag{1.3}
\]
This holds for every fixed transverse displacement, without a regular-scale assumption.

Choose a largest coordinate of \(z\), reflect its sign and permute coordinates, so \(z=(r,y)\). Formula (1.3) handles the step in that coordinate. For a transverse step, the twice-applied MMS comparison used in ADC's proof of Proposition 5.9, equation (5.50), gives
\[
|G_\beta(z\pm e_i)-G_\beta(z)|
\le G_\beta(z-3e_1)-G_\beta(z+3e_1).
\tag{1.4}
\]
Telescope the six axial steps and use (1.3). Once \(r\ge r_0\), this is at most
\(Cr^{-1}u_{\lfloor r/4\rfloor}\).
Finally MMS, summed over a cube of radius a fixed fraction of \(r\), implies
\[
u_{\lfloor r/4\rfloor}\le C\chi_r(\beta)/r^3.
\tag{1.5}
\]
For example take all transverse and axial coordinates of absolute value at most \(\lfloor\lfloor r/4\rfloor/3\rfloor\); MMS (5.4) compares every such covariance from below with \(u_{\lfloor r/4\rfloor}\). The number of sites is a fixed positive multiple of \(r^3\). This proves (1.1) for \(\beta<\beta_c\) with constants independent of \(\beta\).

The critical passage uses only the free-volume construction. For a fixed displacement \(z\), GKS monotonicity under adding vertices and nonnegative edges gives \(G_\beta^f(z)=\sup_\Lambda G_{\beta,\Lambda}^f(z)\). Each finite free-volume correlation is continuous and increasing in \(\beta\). Consequently
\[
\begin{aligned}
G_{\beta_c}^f(z)
&=\sup_\Lambda\sup_{\beta<\beta_c}G_{\beta,\Lambda}^f(z)\\
&=\sup_{\beta<\beta_c}\sup_\Lambda G_{\beta,\Lambda}^f(z)
=\lim_{\beta\uparrow\beta_c}G_\beta^f(z).
\end{aligned}
\tag{1.5a}
\]
This is an exchange of two suprema. At fixed \(r\), \(\chi_r\) is a finite sum, so (1.1) passes directly to the prescribed critical free state. No extra critical Gibbs-state uniqueness assumption is needed for this passage.

The simpler bound
\[
G(z)\le C\chi_r/r^3,\qquad r=\|z\|_\infty\ge r_0,
\tag{1.6}
\]
also follows by this MMS averaging. No nonlinear field equation is claimed.

## 2. Local uniform limits away from zero

Define lattice values
\[
K_L(z/L)=\frac{L^6}{\Gamma_L^2}G(z),
\tag{2.1}
\]
and let \(\widehat K_L\) be their multilinear interpolation on the cubic mesh. Fix a compact annulus
\(A_{\epsilon,M}=\{x:\epsilon\le\|x\|_\infty\le M\}\), with \(0<\epsilon<M<\infty\).
For all sufficiently large \(L\), (1.1), (1.6),
\[
2^{-6}L^3\chi_L\le\Gamma_L^2\le L^3\chi_L
\tag{2.2}
\]
and the sliding-scale estimate
\[
\chi_R/R^2\le C\chi_L/L^2,\qquad R\ge L,
\tag{2.3}
\]
give a common supremum and Lipschitz bound for \(\widehat K_L\) on this annulus. If \(r\le L\), use \(\chi_r\le\chi_L\); if \(r\ge L\), use (2.3). A lattice edge has physical length \(1/L\), so the gradient bound is multiplied by \(L\). For example
\[
L\frac{L^6}{\Gamma_L^2}\frac{C\chi_r}{r^4}
\le C_{\epsilon,M}
\tag{2.4}
\]
when \(r\) is comparable to the physical annulus radius times \(L\).
Each partial derivative of the multilinear interpolation is a convex combination of these edge differences divided by the mesh size. A slight enlargement of the annulus covers its boundary cells.

It follows that every sequence has a further subsequence on which these interpolations converge locally uniformly on \(\mathbb R^3\setminus\{0\}\) to a nonnegative, locally Lipschitz function \(k\). This is an Arzelà–Ascoli statement for the covariance only. Section 3 identifies the limit along an already selected field-law subsequence, so that no extra covariance choice is left on that subsequence.

The same estimates give the optional bounds
\[
k(x)\le
\begin{cases}
C\|x\|_\infty^{-3},&0<\|x\|_\infty\le1,\\
C\|x\|_\infty^{-1},&\|x\|_\infty\ge1,
\end{cases}
\tag{2.5}
\]
and local Lipschitz constants of order \(Cr^{-4}\) on annuli of radius \(r\le1\), and \(Cr^{-2}\) for \(r\ge1\). The first bound in (2.5) is deliberately coarse; local integrability at zero will follow from positive measure compactness, not from that borderline pointwise bound.

## 3. The covariance measure and its possible contact

Introduce the positive measures on displacement space
\[
\mu_L=\frac{L^3}{\Gamma_L^2}
          \sum_{z\in\mathbb Z^3}G(z)\delta_{z/L}.
\tag{3.1}
\]
By (2.2)–(2.3),
\[
\mu_L(\{z:\|z\|_\infty\le R\})
\le C\max\{1,R^2\},\qquad R>0,\ L\ge1,
\tag{3.2}
\]
with a harmless fixed constant for radii comparable to one mesh step. For \(R\le1\) use \(\chi_{\lfloor RL\rfloor}\le\chi_L\), and for \(R\ge1\) use (2.3). Thus these are locally uniformly bounded positive Radon measures with a common polynomial growth bound. Subsequence compactness against compactly supported continuous functions follows by the usual diagonal argument on increasing compact sets.

On a subsequence where the interpolations from §2 converge, Riemann sums identify the vague limit away from zero as \(k(z)\,dz\). Any remaining mass is supported on the singleton zero. Therefore
\[
\boxed{\qquad
\mu=c_{\rm ct}\delta_0+k(z)\,dz,\qquad
c_{\rm ct}\ge0,\quad k\ge0,\quad
k\in C_{\rm loc}^{0,1}(\mathbb R^3\setminus\{0\}).
\qquad}
\tag{3.3}
\]
Here \(k\) is locally integrable across zero because \(\mu\) is locally finite. No derivative of a delta function can occur in a positive measure.

Suppose now that \(\Psi_{L_j}\Rightarrow\Psi\) along one of the field subsequences. For compact smooth \(f,g\), set
\[
H_{f,g}(z)=\int_{\mathbb R^3}f(y+z)g(y)\,dy.
\]
Exactly,
\[
\mathbb E[\Psi_L(f)\Psi_L(g)]
=\int H_{f,g,L}(z)\,d\mu_L(z),\qquad
H_{f,g,L}(z)=L^{-3}\sum_y f(y/L+z)g(y/L).
\tag{3.4}
\]
On the relevant compact displacement set, \(H_{f,g,L}\to H_{f,g}\) uniformly, with error \(O_{f,g}(1/L)\), by the elementary smooth Riemann-sum bound, uniformly in the displacement. The mass bound (3.2) controls that error. Moment convergence consequently gives
\[
\mathbb E[\Psi(f)\Psi(g)]
=\int H_{f,g}(z)\,d\mu(z)
=c_{\rm ct}\int f(x)g(x)\,dx
+\iint f(x)g(y)k(x-y)\,dx\,dy.
\tag{3.5}
\]
The common polynomial growth bound and Schwartz approximation extend (3.5) to all real Schwartz \(f,g\).

The covariance of the fixed field law uniquely determines \(\mu\). If two tempered displacement distributions give the same (3.5) on compact smooth \(f,g\), approximate a delta function by one of the tests to recover every compact smooth test of their difference; then use tempered continuity. Hence every further covariance subsequence has the same limit. Compactness and this uniqueness prove that \(\mu_{L_j}\) converges vaguely along the entire chosen field subsequence, and that \(\widehat K_{L_j}\to k\) locally uniformly away from zero along that same subsequence. This does not compare different field-law subsequences.

There is an exact retained normalization. Put
\[
\theta(z)=\prod_{i=1}^3(1-|z_i|)_+.
\]
Counting overlap of \(Q_L\) with \(Q_L-z\) shows
\[
\int\theta\,d\mu_L=1.
\]
As \(\theta\) is continuous and compactly supported, the limit gives
\[
\boxed{\quad
c_{\rm ct}+\int\theta(z)k(z)\,dz=1,\qquad
0\le c_{\rm ct}\le1.
\quad}
\tag{3.6}
\]

The contact term is retained, not asserted to be nonzero. These estimates do not prove uniform suppression of \(\chi_{\epsilon L}/\chi_L\) as \(\epsilon\downarrow0\). Such suppression would remove the contact. Also, (3.3) is a covariance decomposition, not a claim that the random field splits into independent Gaussian and non-Gaussian components; subtracting a contact covariance need not preserve positivity of every signed-test quadratic form.

## 4. Noncontact covariance limits the fourth deficit

For \(f\in\mathcal S\), \(f\ge0\), \(f\not\equiv0\), define
\[
V(f)=\mathbb E\Psi(f)^2,\qquad
V_{\rm reg}(f)=\iint f(x)f(y)k(x-y)\,dx\,dy
=V(f)-c_{\rm ct}\|f\|_2^2.
\tag{4.1}
\]
The latter is nonnegative for these nonnegative probes. No positivity assertion for the remainder quadratic form on arbitrary signed tests is needed.

**Theorem 4 (contact budget).**
\[
\boxed{\quad
0\le-\kappa_4(\Psi(f))\le2V_{\rm reg}(f)^2,
\qquad
0\le\frac{-\kappa_4(\Psi(f))}{2V(f)^2}
\le\left(1-\frac{c_{\rm ct}\|f\|_2^2}{V(f)}\right)^2.
\quad}
\tag{4.2}
\]
The positive denominator follows from the nondegeneracy theorem for every nonzero nonnegative probe in [variance-field.md, (3.2a)](variance-field.md).

**Proof.** Start with compact smooth \(f\ge0\) and set \(w_x=f(x/L)\). Write \(Q(x_1,x_2,x_3,x_4)=-U_4(x_1,x_2,x_3,x_4)\). The current identity in [contact-normalization.md, (2)](contact-normalization.md), or [scale-transfer.md, (1.3)](scale-transfer.md), gives
\[
0\le Q(x_1,x_2,x_3,x_4)\le2G_{12}G_{34},
\tag{4.3}
\]
including repeated marks. On the sector where all six lattice separations exceed \(\epsilon L\), drop all restrictions except those on pairs 12 and 34. The nonnegative weighted sum is then bounded by
\[
2 V_{L,\epsilon}(f)^2,\qquad
V_{L,\epsilon}(f)=
\Gamma_L^{-2}\sum_{x,y}w_xw_yG(x-y)
 \mathbf1_{\{\|x-y\|_\infty>\epsilon L\}}.
\tag{4.4}
\]

For the complementary sector, [contact-normalization.md, §4](contact-normalization.md) gives an endpoint atom bound \(C_fL^{-3}\), and hence a fourth-defect contribution at most \(C_f(\epsilon+1/L)^3\). Multiplying by \(2[\operatorname{Var}\Psi_L(f)]^2\), which is uniformly bounded, yields
\[
0\le-\kappa_4(\Psi_L(f))
\le C_f'(\epsilon+1/L)^3+2V_{L,\epsilon}(f)^2.
\tag{4.5}
\]
This is an upper bound on the entire actual near-contact contribution, not merely on a chosen lower estimate.

At fixed \(\epsilon>0\), the displacement representation (3.4) and vague convergence of \(\mu_L\) give, along the field subsequence,
\[
V_{L,\epsilon}(f)\longrightarrow
\int_{\|z\|_\infty>\epsilon}H_{f,f}(z)k(z)\,dz.
\tag{4.6}
\]
The cut boundary has zero limiting measure: it lies away from zero, where the measure has a density. Compact support and the uniform Riemann-sum error justify the cutoff limit. Moment convergence passes the left side of (4.5). Letting \(\epsilon\downarrow0\), monotone convergence and the positivity of \(H_{f,f}k\) give the first bound of (4.2). Equation (4.1) gives its normalized form.

For a general nonnegative Schwartz \(f\), use smooth compact cutoffs \(f_R=\zeta_Rf\), \(0\le\zeta_R\uparrow1\). They converge in Schwartz space. The common moment bounds imply \(\Psi(f_R)\to\Psi(f)\) in \(L^4\), so the fourth cumulants converge. Equation (3.5), or monotone convergence of the positive noncontact integrals, gives \(V_{\rm reg}(f_R)\to V_{\rm reg}(f)\). This proves (4.2) for all the stated tests. \(\square\)

In particular a persistent negative fourth cumulant requires positive noncontact covariance mass on that probe. A large covariance contact term cannot itself provide the limiting negative fourth amplitude. The theorem is an upper constraint; it supplies no positive fourth lower bound.

## 5. A purely contact covariance would force Gaussian white noise

For this Ising-limit class one can say more when \(k\equiv0\).

**Proposition 5.** If a limiting covariance is \(c_{\rm ct}\delta_0\), the field is Gaussian white noise with that covariance. With the present box normalization \(c_{\rm ct}=1\).

**Proof.** The covariance is \(c_{\rm ct}\langle f,g\rangle_{L^2}\). Thus \(f\mapsto\Psi(f)\) extends by \(L^2\) completion to an isometry, up to the factor \(\sqrt{c_{\rm ct}}\), from real \(L^2(\mathbb R^3)\) into random variables in \(L^2\).

First take two finite families of smooth tests with disjoint compact supporting regions at positive distance. In the finite FKG comparison [clustering.md, (3.3)](clustering.md), dominate the absolute values of each family's linear combination by a nonnegative compact smooth function supported in a small neighborhood of its supporting region. The two neighborhoods can be chosen disjoint. The limiting cross covariance of these positive envelopes is zero under the contact covariance. Consequently the characteristic functions factor exactly. The same argument for a finite number of disjoint regions proves independence of their evaluation families.

For bounded disjoint boxes, approximate their indicators in \(L^2\) by nonnegative smooth functions supported in their interiors. The approximants for different boxes have separated compact supports. Their evaluation vectors converge in \(L^2\), so their limiting indicator evaluations are independent. Shared box boundaries have zero Lebesgue measure and are immaterial. Also,
\[
\mathbb E\Psi(\mathbf1_A)^2=c_{\rm ct}|A|,\qquad
\mathbb E\Psi(\mathbf1_A)^4\le3c_{\rm ct}^2|A|^2.
\tag{5.1}
\]
For the fourth bound, the finite Ising Lebowitz inequality passes first to smooth nonnegative tests. Use \(L^2\) convergence of the indicator approximation and lower semicontinuity of the fourth moment to obtain (5.1).

Now fix a real compact smooth \(f\). Approximate it in \(L^2\) by step functions on cubes of side \(1/N\). Their evaluations are sums of independent centered cube evaluations. The sum of their variances tends to \(c_{\rm ct}\|f\|_2^2\). Equation (5.1) gives a sum of fourth moments of order
\[
O(N^3\cdot N^{-6})=O(N^{-3})\longrightarrow0,
\]
because the step coefficients are uniformly bounded and their support lies in a fixed compact box. The Lyapunov, or the elementary Lindeberg, central limit theorem therefore makes this sum converge to a centered Gaussian. By the \(L^2\) isometry it also converges to \(\Psi(f)\), so this evaluation is Gaussian. The case of zero variance is immediate. Arbitrary real Schwartz tests follow by \(L^2\) approximation, and their finite linear combinations give joint Gaussianity. Finally (3.6) forces \(c_{\rm ct}=1\) when \(k=0\). \(\square\)

This proposition uses the Ising-limit correlation bounds and independence deduced from FKG, not covariance alone. A generic non-Gaussian random distribution need not become Gaussian merely because its covariance is supported at the diagonal.

## 6. Contact along the exact scale orbit

Use the compact set \(\mathcal K\) of all field-limit laws and the continuous action from [scale-orbit.md](scale-orbit.md):
\[
\mathcal R_tP=\operatorname{Law}\bigl[r_P(t)^{-1}D_tX\bigr],
\qquad
D_tX(f)=X(f(\,\cdot\,/t)),\qquad X\sim P.
\]
Write \(c_P,k_P,\mu_P\) for the covariance data in (3.3). The sharp-box \(L^2\) extension in that note is consistent with the positive displacement measure. Since the overlap function of \([0,t)^3\) is \(t^3\theta(z/t)\),
\[
\boxed{\quad
r_P(t)^2=t^3\left[c_P+\int\theta(z/t)k_P(z)\,dz\right].
\quad}
\tag{6.1}
\]
This identity can also be obtained by smooth approximations of the box: the boundary-layer \(L^2\) error tends to zero, and positivity and local finiteness pass its overlap integrals.

For Schwartz tests, a change of variables gives
\[
H_{f(\cdot/t),g(\cdot/t)}(z)=t^3H_{f,g}(z/t).
\]
The uniqueness of the displacement measure in §3 then gives
\[
\mu_{\mathcal R_tP}
=\frac{t^3}{r_P(t)^2}(z\mapsto z/t)_*\mu_P,
\]
or explicitly
\[
\boxed{\quad
c_{\mathcal R_tP}=\frac{t^3}{r_P(t)^2}c_P,\qquad
k_{\mathcal R_tP}(x)=\frac{t^6}{r_P(t)^2}k_P(tx).
\quad}
\tag{6.2}
\]

Two consequences make the remaining contact question more precise.

**A covariance fixed point with exponent above \(3/2\) has no contact.**
If the covariance is invariant under \(\mathcal R_t\), the orbit cocycle gives \(r_P(t)=t^h\). When \(h>3/2\), (6.2) and invariance force \(c_P=0\). In particular, if all field subsequences were later proved to have the same covariance, [scale-orbit.md, §5.2](scale-orbit.md) would give \(h\in[2,5/2]\), so contact would be excluded. Covariance uniqueness is still unproved; an individual covariance fixed point has only the currently proved range \(h\in[3/2,5/2]\).

**Positive contact forces white noise at the small end of that orbit.**
Suppose \(c_P>0\). Local integrability of \(k_P\) and (6.1) give
\[
r_P(t)^2/t^3\longrightarrow c_P\qquad(t\downarrow0).
\]
Thus \(c_{\mathcal R_tP}\to1\). On each fixed displacement cube \(B_R\), the regular part has mass at most
\[
\frac{t^3}{r_P(t)^2}\int_{\|z\|_\infty\le Rt}k_P(z)\,dz
\longrightarrow0.
\tag{6.3}
\]
The covariance measures therefore converge vaguely to \(\delta_0\). Every \(\mathcal R_tP\) lies in the same compact family \(\mathcal K\), with its common polynomial covariance growth and Schwartz exponential-moment bounds. Any field-law accumulation point as \(t\downarrow0\) consequently has covariance \(\delta_0\); Proposition 5 makes it unit Gaussian white noise. Uniqueness of this possible accumulation point proves
\[
\mathcal R_tP\ \Longrightarrow\ \text{unit Gaussian white noise}
\qquad(t\downarrow0),
\tag{6.4}
\]
and the common moment bounds give convergence of every fixed real Schwartz mixed moment.

This is a result about the scale orbit of an existing tangent. It does not assert \(c_P>0\), and it does not exclude such tangents in the actual model. Contact mass need not be continuous under general convergence of field laws: (6.3) proves the required full-measure limit directly, rather than passing individual atoms through a weak limit.

## 7. What is and is not gained

The two-point distribution of each existing field subsequence now has the explicit form (3.5), with a locally Lipschitz nonnegative function at separated points and a possible positive contact. This is less than the original requirement of smooth separated \(n\)-point kernels for all \(n\). The estimate controls a first spatial difference, not an arbitrary hierarchy of derivatives.

The coefficient \(c_{\rm ct}\) and function \(k\) may depend on the field subsequence. The box normalization (3.6) does not identify a pure power or a unique covariance. The scalar inequality \(\chi_L\gtrsim L\), or even a stronger absolute lower power, is not by itself a uniform small-scale ratio bound for \(\chi_{\epsilon L}/\chi_L\). Such a ratio must be proved before excluding contact at every tangent. The scale-selection and counterexample scope in [block-correlation.md](block-correlation.md) should be read with that distinction.

Equation (4.2) is compatible with a non-Gaussian critical limit, a Gaussian field with a noncontact kernel, or pure white-noise tangents. None is selected by this note. Section 6 connects the contact question to covariance uniqueness and identifies the small-scale endpoint of any orbit with positive contact. The ongoing even-channel problem remains a positive lower bound for the actual macroscopic fourth deficit.

## Source and verification

- ADC v4, [§5.3 Proposition 5.3](https://arxiv.org/html/1912.07973v4#S5.SS3): the positive quadratic transfer representation at \(\beta<\beta_c\). Section 1 derives the needed absolute estimate and proves the free-state critical passage by commuting the two monotone suprema.
- ADC v4, §5.1 Proposition 5.1, especially (5.3)–(5.4), and §5.5 proof of Proposition 5.9, especially (5.50): axial ordering and the transverse comparison. The logarithmic relative-gradient formula is not used as an unqualified uniform Harnack estimate.
- ADC v4, §3.2 (3.8)–(3.11): \(0\le-U_4\le2G_{12}G_{34}\), with marked repetitions handled as in this unit's reviewed [scale-transfer.md](scale-transfer.md).
- [contact-normalization.md](contact-normalization.md) and its [independent review](review-contact-normalization.md): the exponent-free near-pair contribution bound, including compact smooth weights.
- [variance-field.md](variance-field.md), [moment-transfer.md](moment-transfer.md), [regularity-transfer.md](regularity-transfer.md), and [clustering.md](clustering.md): field compactness, convergence of moments, the common continuity needed for cutoffs, and the finite FKG nonlinear comparison.
- [scale-orbit.md](scale-orbit.md) and its [independent review](review-scale-orbit.md): the exact dilation action and its cocycle. The two-point [independent review](review-two-point-kernel.md), §8, separately derives (6.1)–(6.4).
- No numerical experiment substitutes for the missing critical lower estimate. The important verification here is an independent audit of the spectral factor, transverse geometry, displacement-measure normalization, cutoff order, and the pure-contact Gaussian implication.
