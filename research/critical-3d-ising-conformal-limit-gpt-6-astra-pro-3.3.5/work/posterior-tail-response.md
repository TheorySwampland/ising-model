# Complete posterior tail from the original Ising Wick bound

2026-10-08 UTC. Unit Ising 3.3.5, batch 14. Author: coordinating investigator.
The [nonauthor review](posterior-tail-review.md) records its own reading scope and frozen author object.
Source identity and adoption boundaries are in [posterior-tail-source.json](../input/posterior-tail-source.json).

This contribution controls an unbounded Hermite tail and the actual posterior denominator together. It produces a genuine cubic polynomial of the full Gaussian observation, not a truncated numerator divided by an untruncated likelihood. With the original SQ/SB spatial input it bounds the complete above-linear prediction energy for both the Gaussian record and the original rational erasure mask. A dense weak-observation window is included. The underlying critical spin law is never replaced.

The construction does not prove that the Binder defect tends to zero on the SQ sequence, that it stays uniformly positive, or that this sequence intersects an independently chosen small-defect sequence. It also does not identify the hard native current record with either product experiment. The original all-real-mesh, fixed-power, non-Gaussian conformal-field problem remains open.

## 1. Finite experiment and the new tail theorem

Start with a finite zero-field ferromagnetic pair Ising model. All observations and the target use its original spin law. Let

\[
\mathcal X=\sum_x a_x\sigma_x,\qquad a_x\ge0,\qquad E\mathcal X^2=1,
\qquad d_i=E[\mathcal X\sigma_i].
\]

For a finite observation set \(I\), independent standard normal noises \(Z_i\), and precisions \(s_i\ge0\), put

\[
\begin{gathered}
Y_i=\sqrt{s_i}\sigma_i+Z_i,\quad
G_{ij}=E[\sigma_i\sigma_j],\quad S=\operatorname{diag}(s_i),\\
K=\sqrt S\,G_I\sqrt S,\quad
\kappa=\|K\|_{\mathrm{op}},\quad T=\operatorname{Tr}K^2,\quad
v=\sqrt S\,d,\quad Q=\|v\|_2^2 .
\end{gathered}
\tag{PT1}
\]

Zero-precision coordinates may be omitted. Write \(\gamma_I\) for the product noise law, \(p\) for the actual law of \(Y\), and

\[
\begin{gathered}
A=\sqrt S\,\sigma_I,\qquad
\ell(y)=E e^{A\cdot y-|A|^2/2},\qquad
n(y)=E[\mathcal X e^{A\cdot y-|A|^2/2}],\\
dp=\ell\,d\gamma_I,\qquad M(y)=E[\mathcal X\mid Y=y]=n(y)/\ell(y).
\end{gathered}
\tag{PT2}
\]

Here \(|A|^2=\sum_i s_i\) is deterministic for the Ising signal. Its sum may be large. The small parameter used below is \(T\), not this trace or the number of observations.

Let \(\ell_k,n_k\) denote homogeneous Hermite-chaos components in \(L^2(\gamma_I)\). Spin-flip symmetry gives \(\ell_{2r+1}=n_{2r}=0\), \(\ell_0=1\), and

\[
n_1=v\cdot y,\qquad
\ell_2=\tfrac12(y^{\mathsf T}Ky-\operatorname{Tr}K),\qquad
P_3=n_1+n_3-n_1\ell_2 .
\tag{PT3}
\]

**Finite tail theorem.** There is a numerical constant \(C\), independent of the graph, target support, observation dimension and precision array, such that

\[
\boxed{\quad T\le 10^{-2}\quad\Longrightarrow\quad
E_p|M-P_3|^2\le CQT^2.\quad}
\tag{PT4}
\]

In particular, if \(q_{3,G}\) is the squared norm of the actual projection of \(\mathcal X\) onto all polynomials of degree at most three in \(Y\), and \(P_G=E M^2\), then
\(0\le P_G-q_{3,G}\le CQT^2\).
All norms and projections in this conclusion use the original joint Ising/noise law.

## 2. A coefficientwise bound for every Hermite degree

Use the ordered symmetric tensor convention

\[
n_k(y)=\frac1{k!}\sum_{i_1,\ldots,i_k}
E[\mathcal X A_{i_1}\cdots A_{i_k}]\,H_{i_1\ldots i_k}(y),
\qquad
\|n_k\|_{2,\gamma}^2=\frac1{k!}\sum_{i_1,\ldots,i_k}
E[\mathcal X A_{i_1}\cdots A_{i_k}]^2 .
\tag{PT5}
\]

The same convention without \(\mathcal X\) defines \(\ell_k\).
Indices range over every ordered tuple, including every repeated physical site. Hermite tensors are defined by the generating function
\(\exp(t\cdot y-|t|^2/2)\); hence PT5 includes the correct multiplicity for repeated indices.

The ordinary zero-field Ising Wick upper bound, including coincident labels, says that each even spin moment is nonnegative and bounded by the sum over covariance pairings. Positive summation in the target coefficients therefore bounds each coefficient in PT5 by the corresponding moment of a jointly centered Gaussian pair \((\mathcal X_g,A_g)\) with covariance

\[
\operatorname{Cov}(\mathcal X_g,A_g)=
\begin{pmatrix}1&v^{\mathsf T}\\v&K\end{pmatrix}.
\tag{PT6}
\]

This positive semidefinite matrix is the actual covariance of \((\mathcal X,A)\); singular matrices cause no difficulty by approximation. The auxiliary Gaussian pair is used only to sum a coefficient envelope. It is not the prior in PT2.

For two independent copies of this Gaussian pair, the replica integral gives

\[
\begin{aligned}
E e^{z A_g\cdot A_g'}&=\det(I-z^2K^2)^{-1/2},\\
E[\mathcal X_g\mathcal X_g'e^{z A_g\cdot A_g'}]
&=z\,v^{\mathsf T}(I-z^2K^2)^{-1}v\,
\det(I-z^2K^2)^{-1/2}.
\end{aligned}
\tag{PT7}
\]

For example, diagonalize \(K\), use the two-copy Gaussian quadratic integral, and differentiate in linear sources for \(\mathcal X_g,\mathcal X_g'\). Equivalently expand the integral coefficientwise and use Wick pairings. The analytic identities hold for \(z\ge0\), \(z\kappa<1\), and all their displayed power coefficients are nonnegative. The Hermite coefficients of a Gaussian-signal likelihood would contain the random term \(-|A_g|^2/2\); it must not be replaced by the Ising constant. PT7 uses the replica integral, which is valid with that Gaussian term.

Writing \(\preceq_{\rm coef}\) for coefficientwise comparison of nonnegative series, PT5–PT7 yield

\[
\begin{aligned}
\sum_k z^k\|\ell_k\|_2^2
&\preceq_{\rm coef}\det(I-z^2K^2)^{-1/2}
\preceq_{\rm coef}(1-z^2T)^{-1/2},\\
\sum_k z^k\|n_k\|_2^2
&\preceq_{\rm coef}zQ(1-z^2T)^{-3/2}.
\end{aligned}
\tag{PT8}
\]

To verify the second comparison, \(K\) is positive semidefinite,
\(\operatorname{Tr}K^{2r}\le T^r\), and \(v^{\mathsf T}K^{2r}v\le QT^r\).
Expand the logarithm of the determinant as
\(\frac12\sum_{r\ge1}z^{2r}\operatorname{Tr}K^{2r}/r\), exponentiate its nonnegative coefficients, and multiply by the resolvent series. In particular,

\[
\boxed{\quad
\|\ell_{2r}\|_2^2\le\frac{(1/2)_r}{r!}T^r,\qquad
\|n_{2r+1}\|_2^2\le Q\frac{(3/2)_r}{r!}T^r .
\quad}
\tag{PT9}
\]

Thus the entire numerator tail is summed, with explicit dependence on the covariance-square budget. No finite-degree cutoff is assumed in this estimate.

## 3. Hypercontractivity and the inverse likelihood

For completeness the Gaussian inequality used here is

\[
\left\|\sum_k f_k\right\|_{p,\gamma}^2
\le\sum_k(p-1)^k\|f_k\|_{2,\gamma}^2,\qquad p\ge2,
\tag{PT10}
\]

whenever the right side is finite. For finite polynomials this follows by applying the Ornstein–Uhlenbeck \(L^2\)-to-\(L^p\) contraction at \(e^{2t}=p-1\) to \(\sum_k e^{kt}f_k\); its \(L^2\) norm is the right side. Finite chaos truncations then converge in \(L^p\), proving PT10 for infinite sums.

The contraction, with generator \(\Delta-y\cdot\nabla\), has the dimension-free normalization
\(\|P_t f\|_{1+e^{2t}(p_0-1)}\le\|f\|_{p_0}\).
It can be obtained from the Gaussian entropy identity
\[
\operatorname{Ent}_{\gamma}(g^2)
=\int_0^\infty E_\gamma
\frac{|\nabla P_t(g^2)|^2}{P_t(g^2)}\,dt
\le4\int_0^\infty e^{-2t}E_\gamma|\nabla g|^2\,dt
=2E_\gamma|\nabla g|^2
\]
and differentiation of the evolving \(L^{p(t)}\) norm. Smooth positive approximation justifies the entropy calculation. The primary statement and convention were checked directly in Hariya, arXiv:1707.03163v2, Introduction (1.1)–(1.2); this paragraph also fixes the normalization independently.

PT9–PT10, with \(49T\le0.49\), give numerical constants in

\[
\begin{gathered}
\|\ell-1\|_8\le C\sqrt T,\qquad
\|\ell-1-\ell_2\|_8\le CT,\qquad
\|n-n_1-n_3\|_4\le C\sqrt Q\,T,\\
\|n_1\|_{16}\le C\sqrt Q,\qquad
\|n_3\|_8\le C\sqrt{QT},\qquad
\|\ell_2\|_{16}\le C\sqrt T .
\end{gathered}
\tag{PT11}
\]

The last two fixed-degree estimates do not require a positive-moment bound on the full likelihood at exponent sixteen.

The inverse-likelihood estimate is the peer GLM5 theorem. The following reconstruction records exactly its finite input. Set \(f=\log\ell\). The original Ding–Song–Sun arbitrary-field correlation inequality and FKG give

\[
B(y):=\nabla^2f(y)=\sqrt S\,\operatorname{Cov}_{\sqrt S y}(\sigma_I)\sqrt S,
\quad B(y)\succeq0,\quad
0\le B_{ij}(y)\le K_{ij},\quad
\|B(y)\|_{\rm op}\le\kappa,\quad
\|B(y)\|_{\rm HS}^2\le T .
\tag{PT12}
\]

The operator estimate uses \(|u|^{\mathsf T}K|u|\). An entrywise covariance envelope is not asserted to be a Loewner comparison with \(K\).

Let \(\phi(t)=\log E_\gamma e^{tf}\). The potential of its tilted measure has Hessian at least \(c_tI\), where \(c_t=1-\kappa\max(t,0)\) on \(c_t>0\).
The Poincaré constant is at most \(1/c_t\): the Langevin derivative flow contracts by \(e^{-c_tu}\), and the invariant variance identity integrates \(2e^{-2c_tu}\).
Evenness of \(f\) and of the tilted density makes every \(\partial_i f\) mean zero. Applying Poincaré first to these derivatives and then to \(f\) gives
\(0\le\phi''(t)\le T/c_t^2\).
All differentiations are legitimate for this finite spin mixture, whose logarithm has a linear-growth envelope.
Since \(\phi(0)=\phi(1)=0\),

\[
\begin{gathered}
J(\kappa)=\int_0^1\frac{1-u}{(1-\kappa u)^2}\,du
=\frac{-\log(1-\kappa)-\kappa}{\kappa^2},\quad J(0)=\tfrac12,\\
E_\gamma\ell^{-r}\le
\exp\{T[rJ(\kappa)+r^2/2]\},\quad r\ge0,\quad\kappa<1.
\end{gathered}
\tag{PT13}
\]

Indeed \(-TJ(\kappa)\le\phi'(0)\le0\); integrating \(\phi''\le T\) on \([-r,0]\) gives PT13. There is no condition \(r\kappa<1\) for this inverse moment. Since \(\kappa\le\sqrt T\le0.1\), the \(r=2\) bound needed below is a numerical constant.

## 4. The denominator cancellation and an optional higher-degree form

The polynomial in PT3 satisfies the exact identity

\[
\ell P_3-n
=n_1(\ell-1-\ell_2)
+(\ell-1)(n_3-n_1\ell_2)
-(n-n_1-n_3).
\tag{PT14}
\]

Hölder and PT11 bound its \(L^4(\gamma)\) norm by \(C\sqrt Q\,T\).
For the product \(n_1\ell_2\), use its \(L^8\) bound from the two \(L^{16}\) estimates. Then

\[
E_p|M-P_3|^2
=E_\gamma\frac{|n-\ell P_3|^2}{\ell}
\le\|n-\ell P_3\|_4^2\,(E_\gamma\ell^{-2})^{1/2}
\le CQT^2,
\tag{PT15}
\]

proving PT4. This is the step that converts control of a reference-noise numerator into approximation of the actual complete posterior by an actual cubic polynomial.

There is also a fixed-order extension. For an integer \(m\ge1\), define

\[
Q_0=n_1,\qquad
Q_r=n_{2r+1}-\sum_{j=1}^r\ell_{2j}Q_{r-j},\qquad
P_{2m-1}=\sum_{r=0}^{m-1}Q_r .
\tag{PT16}
\]

Here \(Q_r\) is an ordinary odd polynomial of degree at most \(2r+1\), not necessarily homogeneous Hermite chaos. For each fixed \(p,r\), its finite composition expansion and PT9–PT10 imply
\(\|Q_r\|_p\le C_{p,r}\sqrt Q\,T^{r/2}\).
The exact cancellation is
\[
\ell P_{2m-1}-n
=\sum_{r=0}^{m-1}Q_r
\left(\ell-\sum_{j=0}^{m-1-r}\ell_{2j}\right)
-\sum_{r\ge m}n_{2r+1}.
\]
Use \(L^8\) for each product factor and \(L^4\) for the numerator tail, then PT13. It follows that

\[
E_p|M-P_{2m-1}|^2\le C_mQT^m,\qquad 0\le T\le10^{-2}.
\tag{PT17}
\]

The constants may grow with \(m\); no uniform growing-degree conclusion is made from PT17 alone. The cubic statement uses one fixed \(m=2\) throughout.

## 5. Cubic Gaussian gain and the original fourth tensor

Let \(q_{1,G}=\|P_{1,G}\mathcal X\|_2^2\) for the complete linear Gaussian observation space. In finite dimension,

\[
a=(I+K)^{-1}v,\qquad
P_{1,G}\mathcal X=a\cdot Y,\qquad
q_{1,G}=v^{\mathsf T}(I+K)^{-1}v .
\tag{PT18}
\]

Put \(R_1=\mathcal X-a\cdot Y\), \(C_Y=I+K\), and
\(\widetilde{\mathcal X}=\mathcal X-\sum_i a_i\sqrt{s_i}\sigma_i\).
For the ordered covariance-normal-ordered cubic tensor
\[
H^{C_Y}_{ijk}(Y)=Y_iY_jY_k-(C_Y)_{ij}Y_k-(C_Y)_{ik}Y_j-(C_Y)_{jk}Y_i
\]
the residual correlation is exactly

\[
r_{ijk}:=E[R_1 H^{C_Y}_{ijk}(Y)]
=\sqrt{s_is_js_k}\,
\kappa_4(\widetilde{\mathcal X},\sigma_i,\sigma_j,\sigma_k).
\tag{PT19}
\]

All pair terms vanish because \(E[R_1Y_i]=0\). The independent Gaussian noise has no fourth cumulant, including with repeated coordinates. No orthogonality of \(H^{C_Y}\) itself to linear \(Y\) is presumed.

For any symmetric coefficient tensor \(c\), let
\(p_c=(1/3!)\sum_{ijk}c_{ijk}H^{C_Y}_{ijk}(Y)\).
Conditional on the spins, the highest Gaussian-noise chaos of \(p_c\) is
\((1/3!)\sum c_{ijk}H^{I}_{ijk}(Z)\).
No linear polynomial in \(Y\) can cancel it. Orthogonality of noise chaoses therefore gives

\[
\inf_b E|p_c-b\cdot Y|^2\ge\frac1{3!}\sum_{ijk}c_{ijk}^2,\qquad
q_{3,G}-q_{1,G}\le\frac1{3!}\sum_{ijk}r_{ijk}^2 .
\tag{PT20}
\]

For the second inequality use the projection variational formula:
the correlation with \(R_1\) is \((1/3!)\sum c_{ijk}r_{ijk}\), and optimize the resulting quadratic upper bound in \(c\). This supplies coercivity after eliminating the entire linear observation space, directly under the original Ising/noise law.

## 6. The precise SQ spatial application

Now take the prescribed infinite-volume critical free state on \(\mathbb Z^3\), at one of the original SQ radii. The construction and its boundaries are retained:
\(R_j=\lfloor n_j/16\rfloor\), with fixed quasirecord constant for
\((r+1)^{3/2}G(re_1)\), and repetitions and a finite initial part removed.
The SQ/SB proof supplies

\[
\begin{gathered}
w_x=e^{-|x|_2^2/(2R^2)},\quad W=\sum_xw_x,\quad X=\sum_xw_x\sigma_x,\quad
F_i=E[X\sigma_i],\quad\lambda=F_0,\quad V=EX^2,\\
\mathcal X=X/\sqrt V,\quad
\delta_R=-\kappa_4(X)/(2V^2)\in(0,1],\quad L_R=1+\log R,\\
W\asymp R^3,\quad cR^{3/2}\le\lambda\le CR^2,\quad
0\le F_i\le\lambda,\quad V\asymp W\lambda,\\
G(i-j)\le C\frac{\lambda}{W}
\max\{1,(R/(1+|i-j|_\infty))^{3/2}\},\quad
\sup_i\sum_jw_jG(i-j)^2\le CR .
\end{gathered}
\tag{PT21}
\]

These are statements for this deterministic selected sequence. The Gaussian convolution inequalities \(F_i\le\lambda\) and \(V\asymp W\lambda\) hold at all widths; the normalized spatial envelope in PT21 is the selected-scale input.

Define the complete Gaussian channel and the independent complete erasure mask by

\[
s_i=\alpha w_i/\lambda,\qquad \pi_i=\frac{s_i}{1+s_i},\qquad
\mathcal E=(B,\sigma_B),\quad B=\{i:\xi_i=1\},\quad \xi_i\sim{\rm Bernoulli}(\pi_i).
\tag{PT22}
\]

All Gaussian coordinates and all mask absence flags are kept. At fixed \(R,\alpha\), \(\sum_i s_i<\infty\), and \(B\) is finite almost surely.
Weighted Schur using \(\sqrt{s_i}\) and PT21 gives
\[
\kappa\le\alpha,\qquad Q=\sum_i s_iF_i^2/V\le\alpha.
\]
On a dyadic ball of radius \(u\le R\), the probability mass \(w_j/W\) is at most \(C(u/R)^3\), uniformly in the center. Squaring the normalized envelope of PT21 costs \(C(R/u)^3\); summing all dyadic shells retains a logarithm. The diagonal and exterior tail are included. Consequently

\[
T\le C\alpha^2L_R,\qquad
\beta_*:=\sup_i\sum_{j\ne i}s_jG(i-j)^2
\le C\alpha\min\{R/\lambda,\lambda L_R/W\}
\le C\alpha\sqrt{L_R}/R .
\tag{PT23}
\]

The last inequality uses the geometric mean of the two bounds, together with \(W\asymp R^3\). The first part reproduces GLM9–GLM10; no logarithm is dropped.

The fourth input can be stated and reconstructed without the higher FO degree theorem. Set
\(U(x,i,j,k)=-\kappa_4(\sigma_x,\sigma_i,\sigma_j,\sigma_k)\ge0\) and
\(U_X(i,j,k)=\sum_xw_xU(x,i,j,k)\).
The original fourth current inequality gives
\[
U_X(i,j,k)\le2\min\{F_iG(j-k),F_jG(i-k),F_kG(i-j)\}.
\]
With \(\mu_i=w_i/W\) and \(u(i,j,k)=WU_X(i,j,k)/\lambda^2\), it follows that
\[
u\le C\max\{1,(R/(1+\operatorname{diam}_\infty\{i,j,k\}))^{3/2}\},
\quad
\int u\,d\mu^3=2\delta_R(V/(W\lambda))^2\le2\delta_R .
\]
For \(t\) above a fixed constant, \(u>t\) forces both other points into a ball of radius \(CRt^{-2/3}\) around the first. Thus \(\mu^3(u>t)\le Ct^{-4}\); when the radius is below one the event is empty. The all-coincident atom is included. Splitting \(\int u^2\) at \(H=C_0\delta_R^{-1/3}\) gives a low part at most \(2H\delta_R\) and a high part at most \(CH^{-2}\). This is exactly the peer SB14–SB16 proof, yielding

\[
\sum_{i,j,k}w_iw_jw_k U_X(i,j,k)^2
\le CW\lambda^4\delta_R^{2/3}.
\tag{PT24}
\]

The improved exponent \(2/3\) is credited to SB; it is stronger here than the general FO22 \(m=2\) exponent \(1/3\).

For \(0<\alpha<1\), the positive Neumann envelope in PT18 gives
\[
|a_i|\le\frac{\lambda}{\sqrt V(1-\alpha)}\sqrt{s_i},\qquad
|a_i|\sqrt{s_i}\le\frac{\alpha}{1-\alpha}\frac{w_i}{\sqrt V}.
\]
Thus the spin coefficient of \(\widetilde{\mathcal X}\) is bounded in absolute value by \(w_i/(\sqrt V(1-\alpha))\), also at unobserved sites. Positivity of the fourth defect tensor and PT24 bound PT19–PT20 by
\[
q_{3,G}-q_{1,G}\le C\alpha^3(1-\alpha)^{-2}\delta_R^{2/3}.
\]
Combining with PT4 and PT23 proves, whenever \(0<\alpha\le\alpha_0<1\) and the actual \(T\le10^{-2}\),

\[
\boxed{\quad
0\le\frac{P_G-q_{1,G}}{\alpha^3}
\le C\bigl(\delta_R^{2/3}+\alpha^2L_R^2\bigr).
\quad}
\tag{PT25}
\]

A sufficient smallness condition is \(C_{\rm SQ}\alpha^2L_R\le10^{-2}\).
The constants and threshold do not depend on the observation window.

## 7. A covariance-only order for the two complete linear benchmarks

For any centered joint target/spin covariance with \(G_{ii}=1\), let \(q_{1,E}\) be the mask-averaged squared norm of the best spin-linear predictor on each realized erasure mask; its coefficients may depend arbitrarily on that mask. Let \(q_{1,G}\) be the best linear predictor energy in the full matched Gaussian channel. Then

\[
\boxed{\quad q_{1,E}\ge q_{1,G}.\quad}
\tag{PT26}
\]

Here is a proof which makes no Gaussian-prior assertion about either actual nonlinear experiment. Introduce an auxiliary jointly Gaussian target and coordinate vector with the same covariance. Its conditional means for noisy Gaussian observations and for any fixed exact pin set are linear, so the auxiliary complete energies equal precisely the two actual linear benchmarks being compared.

Swap the auxiliary coordinate channels one at a time, keeping the same mixed background of other exact erasure pins and other Gaussian observations. Conditional on its mask, let \(c\in[0,1]\) be the unobserved coordinate's conditional variance and \(b\) its conditional covariance with the target. Gaussian conditional covariance does not depend on observed values. The extra erasure energy is \(\pi_i b^2/c\); the extra Gaussian energy is \(s_i b^2/(1+s_ic)\). Their difference is

\[
\frac{\pi_i b^2(1-c)}{c(1+s_ic)}\ge0,\qquad
\pi_i=\frac{s_i}{1+s_i}.
\tag{PT27}
\]

If \(c=0\), positive semidefiniteness forces \(b=0\) and both gains are zero. The common background has the same marginal law in both swaps. Average over its mask and telescope all coordinates, proving PT26. This proof permits signed targets. Neither the actual nonlinear erasure posterior nor the actual nonlinear Gaussian posterior has been replaced in any later inequality.

## 8. Complete erasure gain and a dense weak-observation window

Write \(P_E=E|E[\mathcal X\mid\mathcal E]|^2\).
The original complete-posterior comparison EG/GLM gives, with this normalized positive target,

\[
|P_E-P_G|\le C Q(s_*+\beta_*)
\le C\alpha^2\sqrt{L_R}/R ,
\qquad s_*=\max_i s_i .
\tag{PT28}
\]

For clarity this finite comparison can be reconstructed directly. In a mixed background of other Gaussian coordinates and signed erasure pins, let \(q=E[\sigma_i\mid\text{background}]\) and let \(b_i\) be half the difference of the two conditional target means. DSS with all common fields and pins retained gives \(|b_i|\le d_i\). The erasure increment is \(b_i^2\pi_i(1-q^2)\). For the binary Gaussian filter \(dm_t=(1-m_t^2)dW_t\), the Gaussian increment is \(b_i^2\int_0^{s_i}E[(1-m_t^2)^2]dt\). Itô's formula bounds the latter integral's difference from \(s_i(1-q^2)^2\) by \(Cs_i^2\). For \(s_i\le1\) the one-site discrepancy is at most \(Cd_i^2s_i(q^2+s_i)\).

The background's own prediction energy for \(\sigma_i\) is at most \(\sum_{j\ne i}s_jG_{ij}^2\): reveal its channels successively, use the same normalized DSS half-jump for target \(\sigma_i\), and sum their conditional energy increments. Average and telescope the target discrepancies. This proves the first inequality of PT28. The second follows from PT23, \(Q\le\alpha\), \(s_*\le\alpha/\lambda\), and \(\lambda\ge cR^{3/2}\). This is the GLM11 rate with the original complete records and denominator.

Using PT26 and PT28 in PT25 gives

\[
\boxed{\quad
0\le\frac{P_E-q_{1,E}}{\alpha^3}
\le C\left(\delta_R^{2/3}+\alpha^2L_R^2+
\frac{\sqrt{L_R}}{\alpha R}\right).
\quad}
\tag{PT29}
\]

In particular one admissible deterministic strength schedule is

\[
\alpha_R=L_R^{-2},\qquad
\frac{P_G-q_{1,G}}{\alpha_R^3}
\le C(\delta_R^{2/3}+L_R^{-2}),\qquad
\frac{P_E-q_{1,E}}{\alpha_R^3}
\le C(\delta_R^{2/3}+L_R^{-2}+L_R^{5/2}/R).
\tag{PT30}
\]

All statements hold on a fixed tail of the same SQ sequence. More generally, \(\alpha_RL_R\to0\) and \(\alpha_RR/\sqrt{L_R}\to\infty\) make the two extra terms in PT29 vanish. The Gaussian statement alone does not need the second condition.

If a subsequence of these SQ radii additionally satisfies \(\delta_R\to0\), both complete above-linear gains divided by \(\alpha_R^3\) tend to zero there. This is a conditional implication; no existence of such a subsequence is inferred. The expected mask size is nevertheless macroscopic in the sense
\[
E|B|\asymp\alpha_R W/\lambda\ge c\alpha_R R\longrightarrow\infty .
\]
Therefore PT30 does not reduce the complete mask to a bounded-cardinality event.
For a potential lower-prediction argument, a bound \(P_E-q_{1,E}\ge c\alpha_R^3\) along this exact schedule would, by PT30, force a positive lower Binder bound along that same sequence. Such a lower bound has not been proved.

## 9. Fixed-width passage and the complete observation space

The finite theorem and all comparison steps are established first with finite source, finite observation set and finite outer free graph. Fixed observation precision and target coefficients remain deterministic.
Take the free outer exhaustion before any scale limit. Fixed spin atom probabilities converge; their covariances are bounded entrywise by the prescribed infinite free covariance. The finite Wick and DSS bounds pass with this envelope. Finite-dimensional Gaussian mixture densities converge, and fixed polynomial energies converge by their finite spin/noise moment formulas. Fatou passes PT13 and PT15. No infinite random-field Gibbs-state limit is postulated.

At each fixed width, remove the positive source cutoff next. The target tail is deterministically bounded by the omitted summable coefficients, hence converges in every fixed \(L^p\). Use the full deterministic \(V\) for all cutoffs; their variances are at most one. The proof of PT4 only uses the positive moment comparison and remains valid with target variance at most one. All full-source \(F,\lambda,V,\delta_R\) and the spatial budgets are used after this passage.

For the complete countable Gaussian record, the finite-window likelihoods are consistent mean-one martingales under product noise. Their \(L^2\) norms are uniformly bounded by PT8 when \(T<1\); hence they converge in \(L^2\) to a mean-one likelihood. The uniform inverse bound PT13 and Fatou imply that the limiting likelihood is strictly positive almost surely. It represents the original full output measure through its finite marginals.
The numerator martingales are uniformly \(L^2\)-bounded by PT8 and converge likewise. Under the actual output measure, \(E[\mathcal X\mid Y_I]\) is the usual \(L^2\) conditional-expectation martingale, whose limit equals \(n/\ell\). Product Gaussian sample points need not belong to \(\ell^2\).

The finite Hermite tensors, viewed on this one countable product space, are restrictions of consistent tensors. Their coefficient-square bounds in PT9 and PT10 give convergence of every polynomial and tail used in PT11 in the stated \(L^p(\gamma)\) norms. In particular \(P_{3,I}\) converges in \(L^4(\gamma)\). Since \(\ell\in L^2(\gamma)\), this implies convergence in \(L^2(p)\). The limit belongs to the closed span of finite-cylinder polynomials of degree at most three. PT15 passes to it. Increasing-window linear and cubic projections converge to their respective closed-space projections; orthogonal decomposition gives
\(P_G-q_{1,G}=(P_G-q_{3,G})+(q_{3,G}-q_{1,G})\).

For erasure, couple all finite windows to the same independent full mask. It is finite almost surely and eventually agrees with its restriction. Maskwise posterior and linear projection energies are bounded by the target variance, so dominated convergence identifies both \(P_E\) and \(q_{1,E}\). The auxiliary covariance comparison PT26 passes by the same bounded convergence and monotone convergence of Gaussian linear spaces. PT28 passes by conditional-expectation contraction or the same finite-window telescope.

Only after these passages are complete are \(R\) and \(\alpha_R\) sent to their selected-scale limit. No subsequential field construction, scaling dimension or pointwise two-point asymptotic enters the proof.

## 10. Calibration and retained failure

For one unbiased spin, target \(\mathcal X=\sigma\), and precision \(s\),
\[
\ell=e^{-s/2}\cosh(\sqrt s\,y),\quad n=e^{-s/2}\sinh(\sqrt s\,y),
\quad M=\tanh(\sqrt s\,y),\quad
P_3=\sqrt s\,y-\tfrac13s^{3/2}y^3 .
\]
Here \(Q=s\), \(T=s^2\). The leading error is
\(M-P_3=(2/15)s^{5/2}y^5+O(s^{7/2}y^7)\), so
\[
\lim_{s\downarrow0}\frac{E_p|M-P_3|^2}{QT^2}
=\frac4{225}E_\gamma Z^{10}=\frac{84}{5}.
\tag{PT31}
\]
A global fifth-order Taylor bound, splitting \(|\sqrt s\,y|\le1\) and its complement, supplies an integrable polynomial dominator under \(Y=Z+\sqrt s\,\sigma\); hence this limit is justified without numerical quadrature. It checks the scale and the repeated-index factorial in PT4. The [exact finite calibration](../check/posterior_tail_check.py) and its [result](../check/posterior_tail_check.json) also check 11 Hermite coefficient levels, six cubic Schur cases and 72 two-spin linear-order cases, including signed targets for PT26. All arithmetic is rational and its first execution passed. These calculations test finite formulas, not the critical-scale theorem.

The following limitations are kept explicitly.

1. A fixed strength, or the earlier GLM schedule \(\alpha=b/\sqrt{L_R}\), does not make the present cubic remainder \(CQT^2\) negligible on the \(\alpha^3\) scale. PT30 uses the weaker interval \(\alpha L_R\to0\). No fixed-strength closure is claimed.
2. Inverse likelihood moments alone do not sum a numerator tail. PT8–PT11 supply the missing all-degree estimate, and PT14 cancels the denominator at the polynomial level. Retaining the complete denominator after merely truncating \(n\) would not prove PT4.
3. The positive source assumption is essential to the ordinary Wick coefficient envelope. The signed residual in PT19 is handled only after this tail theorem, by the nonnegative fourth tensor and its explicit positive coefficient envelope.
4. The Gaussian auxiliary prior in PT26 compares only linear covariance benchmarks. It supplies no assertion that a nonlinear Ising posterior equals its Gaussian analogue.
5. A restriction to hard native current observations changes both the record and its own optimal linear benchmark. Above-linear gain is not monotone under arbitrary coordinate deletion; the companion odd-prediction investigation records an exact ferromagnetic counterexample. PT29 makes no such deletion.
6. A positive original native prediction witness, a compatible Binder lower bound, the fixed-power all-real-mesh field law, full moment convergence, a renormalized conserved traceless stress tensor and Möbius covariance remain to be proved.

## 11. Source and attribution

All peer files are read-only and pinned to commit 3e02da8521761cc4eb9cde1e75f6026c16565fb2 in the adjacent source ledger.

- Unit 3.3.3, Gaussian likelihood moment budget, GLM1–GLM12, and its nonauthor review: the covariance-square inverse likelihood theorem and the complete-channel comparison rate; PT12–PT13 and PT28 explicitly reconstruct the adopted steps.
- Unit 3.3.3, square-root plane contacts, SQ5–SQ14, and square-root scale Binder cubic, SB1–SB16: the exact selected sequence, full positive Gaussian source, all-site spatial envelope and the same-source fourth square budget. PT24 reproduces SB's exponent \(2/3\). Later plane-current and mask cubic coercivity arguments are not premises of PT25.
- Unit 3.3.3, fixed odd degree Binder budget, read as route comparison: its all-label cumulant tensor and degree-dependent bounds motivated the search, but no higher-degree FO result is needed for PT25–PT30.
- Own reviewed even-moment, nonlinear-prediction and posterior-information investigations: the ordinary Ising Wick upper bound with repeated marks, full-record convention, source normalization and all-real Gaussian convolution calculation.
- Ding, Song and Sun, [arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3), finite setup, Theorem 1.1 and Corollary 1.3: arbitrary real background fields, common signed pins, normalized binary half-jump and the Hessian covariance envelope. This is theorem-level adoption, not a new review of their entire induction.
- Hariya, [arXiv:1707.03163v2](https://arxiv.org/html/1707.03163v2), Introduction (1.1)–(1.2): the primary dimension-free Ornstein–Uhlenbeck convention used in PT10; the needed entropy normalization is also derived above.

The new contribution is the all-degree Wick replica envelope, the actual posterior polynomial approximation, the direct Gaussian-noise cubic Schur estimate, the covariance-only ordering of complete linear benchmarks, and their combination into PT25 and PT29 on the stated dense weak-observation schedule.
