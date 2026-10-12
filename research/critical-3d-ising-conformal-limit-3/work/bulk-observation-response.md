# A common white-noise likelihood and the random bulk posterior

Date: 2026-10-12, from batch baseline 464bf526. For the actual critical state, the full classical field theorem permits a direct \(L^2\) identification of a complete weak Gaussian bulk record at every fixed strength below an explicit spectral threshold. The record contains every microscopic observation in a bounded volume. Its density is placed on one common white-noise probability space, with the diverging trace removed by the exact regularized determinant normalizer.

The source version gives convergence of the **random posterior law**, not only its mean or averaged covariance. For every fixed finite family of original classical spin sources, the posterior converges in expected Wasserstein distance to the Gaussian posterior with the resolvent covariance. This holds uniformly over compact real magnetic tilt sets. The strength is fixed before the lattice limit.

## Provenance and scope

Complete bulk-record Gaussianization is not new here. The predecessor [bulk Hessian theorem](../../critical-3d-ising-conformal-limit-2/msg/bulk-hessian-control.md) proves likelihood convergence relative to the complete covariance-matched Gaussian, source prediction in \(L^2\), and averaged conditional covariance on its hypothetical strict-power Gaussian branch. The [thermal noisy-record theorem](../../critical-3d-ising-conformal-limit-2/msg/thermal-noisy-record.md) applies it to bare-energy invisibility. The independent-replica product limit and its diagonal control are already in [replica overlap](../../critical-3d-ising-conformal-limit/work/replica-overlap-channel.md).

The additions below are the actual full-real-scale classical endpoint, a common white-reference \(L^2\) proof with the complete determinant normalizer, all fixed real source tilts, and convergence of random posterior covariance and posterior law. The argument is self-contained after the adopted [classical field theorem](classical-field-limit.md), the native infrared bound, and the ordinary repeated-label Ising Wick bound. It does not identify the free-boundary correction, reconstruct microscopic spins, or allow observation strength to diverge with scale.

## Native record on one probability space

Let \(D\subset\mathbb R^3\) be a fixed bounded open box. For every real \(N\to\infty\), retain the lattice cells

\[
Q_{N,x}=N^{-1}(x+[0,1)^3)\subset D,\qquad
D_N=\{x\in\mathbb Z^3:Q_{N,x}\subset D\}.
\tag{1}
\]

Put \(\mathcal H=L^2(D)\), and let \((\Omega,\gamma)\) carry an isonormal white noise \(W\) on \(\mathcal H\). The functions

\[
e_{N,x}=N^{3/2}\mathbf1_{Q_{N,x}},\qquad x\in D_N,
\tag{2}
\]

are orthonormal. Write \(P_N\) for their span projection. The actual observed finite vector is

\[
Y_{N,x}=\frac{\sqrt\theta}{N}\sigma_x+\xi_x,
\qquad x\in D_N,
\tag{3}
\]

where the spins have the prescribed critical law \(\mu_c\), the noises are independent standard Gaussians, and the whole vector is retained. Its site precision is \(\theta/N^2\).

The random cell field

\[
\varphi_N(u)=N^{1/2}\sigma_x\quad(u\in Q_{N,x}),\qquad
\varphi_N=0\quad\text{on the remaining part of }D
\tag{4}
\]

belongs to \(\mathcal H\) at each fixed \(N\), with
\(\|\varphi_N\|_{\mathcal H}^2=|D_N|/N^2\).
The likelihood kernel on the common white space is exactly

\[
\mathcal K_N(W,\sigma)
=\exp\left\{\sqrt\theta\,W(\varphi_N)
-\frac\theta2\|\varphi_N\|_{\mathcal H}^2\right\}
=\exp\left\{
\frac{\sqrt\theta}{N}\sum_{x\in D_N}W(e_{N,x})\sigma_x
-\frac{\theta|D_N|}{2N^2}
\right\}.
\tag{5}
\]

Under its mixture law, the coordinates \(W(e_{N,x})\) have precisely the law (3). Coordinates in \(P_N^\perp\) are independent parameter-free white noise. Appending them and then discarding them are exact statistical randomizations, so this common-space experiment is equivalent to the complete native vector.

For fixed \(f_1,\ldots,f_k\in C_c^\infty(\mathbb R^3)\), with support allowed to overlap or extend outside \(D\), keep the original source vector

\[
U_{N,i}=N^{-5/2}\sum_{x\in\mathbb Z^3}f_i(x/N)\sigma_x,
\qquad
Z_N(t)=E_{\mu_c}e^{t\cdot U_N},
\qquad
d\mu_{N,t}=\frac{e^{t\cdot U_N}}{Z_N(t)}\,d\mu_c,
\quad t\in\mathbb R^k.
\tag{6}
\]

Define the normalized record density and its unnormalized source numerator by

\[
L_N^t(W)=
\frac{E_{\mu_c}[e^{t\cdot U_N}\mathcal K_N(W,\sigma)]}{Z_N(t)},
\qquad
A_N(t,W)=Z_N(t)L_N^t(W).
\tag{7}
\]

Thus \(P_{N,t}=L_N^t\gamma\) is the actual output law under the displayed magnetic tilt. Neither the spin normalizer nor the Gaussian kernel normalizer has been replaced.

## Continuum operator and strength

On the branch \(A_c>0\), let \(\Phi\) be the established full-space classical Gaussian field, with covariance

\[
\mathcal C(f,g)
=A_c\iint\frac{f(x)g(y)}{|x-y|}\,dx\,dy.
\tag{8}
\]

Its restriction to \(D\) has a positive bounded Hilbert–Schmidt covariance operator \(C\) on \(\mathcal H\), with kernel \(A_c/|x-y|\). It is not trace class. Let

\[
V_{ij}=\mathcal C(f_i,f_j),\qquad
u_i(x)=A_c\int_{\mathbb R^3}\frac{f_i(y)}{|x-y|}\,dy
\quad(x\in D).
\tag{9}
\]

Each \(u_i\) belongs to \(\mathcal H\). The theorem below assumes

\[
\boxed{0\le\theta<\|C\|^{-1}.}
\tag{10}
\]

All limits are at this fixed strength. A compact source-parameter set does not change the threshold.

The covariance \(C_N\) of \(\varphi_N\), as an operator on \(\mathcal H\), has cell kernel \(N G_c(x-y)\). The full pointwise asymptotic and infrared bound imply

\[
\boxed{\|C_N-C\|_{\mathrm{HS}}\longrightarrow0.}
\tag{11}
\]

Indeed the kernels converge off the diagonal, while the square of the envelope \(C/(|u-v|+N^{-1})\) has uniformly vanishing mass on a diagonal strip. Its limiting singularity \(|u-v|^{-2}\) is integrable in dimension three. The omitted boundary cells have vanishing volume. In particular \(C_N\to C\) in operator norm and their Hilbert–Schmidt norms are uniformly bounded.

## The complete normalized limit density

Write

\[
B=I+\theta C,\qquad
K=\theta C(I+\theta C)^{-1},\qquad
\mathsf U t=\sum_{i=1}^k t_i u_i.
\tag{12}
\]

For a Hilbert–Schmidt self-adjoint \(K\), define its white Wick quadratic by

\[
:WKW:
=\sum_j k_j\bigl(W(e_j)^2-1\bigr),
\tag{13}
\]

in an eigenbasis of \(K\). The series converges in \(L^2(\gamma)\) and almost surely. The unperturbed output density is

\[
\boxed{
L^0(W)=\det\nolimits_2(I-K)^{1/2}
\exp\{\tfrac12:WKW:\}.
}
\tag{14}
\]

Here \(\det_2(I+T)=\prod_j(1+t_j)e^{-t_j}\) is the regularized determinant. An equivalent formula retaining \(I+\theta C\) is

\[
L^0(W)=
\det\nolimits_2(I+\theta C)^{-1/2}
\exp\left\{
\tfrac12:WKW:
-\tfrac12\operatorname{Tr}
[\theta^2 C^2(I+\theta C)^{-1}]
\right\}.
\tag{15}
\]

The negative trace term in (15) is essential. It cannot be dropped merely because the ordinary trace of \(C\) diverges.

Define the linear posterior mean and covariance by

\[
m_i(W)=\sqrt\theta\,W(B^{-1}u_i),\qquad
(V_\theta)_{ij}
=V_{ij}-\theta\langle u_i,B^{-1}u_j\rangle.
\tag{16}
\]

The source-tilted record density is

\[
\boxed{
L^t(W)=L^0(W)
\exp\left\{
t\cdot m(W)-\tfrac12t^{\mathsf T}(V-V_\theta)t
\right\}.
}
\tag{17}
\]

Under \(\gamma\), \(W\) is white. Under \(P_t=L^t\gamma\), the same coordinate is the observed Gaussian field with covariance \(B\) and mean \(\sqrt\theta\,\mathsf U t\). In particular \(m\) is a function of the observed record, not an additional independent white noise.

Finite eigenprojections give the ordinary Gaussian density product. Rewriting each factor as a centered quadratic yields (14), since

\[
\log\det\nolimits_2(I-K)
=\sum_j\left[-\log(1+\theta c_j)
+\frac{\theta c_j}{1+\theta c_j}\right].
\tag{18}
\]

Their exact second moments are

\[
\boxed{
\|L^t\|_{L^2(\gamma)}^2
=\det(I-\theta^2C^2)^{-1/2}
\exp\left\{
\theta\langle\mathsf U t,(I-\theta C)^{-1}\mathsf U t\rangle
\right\}.
}
\tag{19}
\]

The determinant in (19) is an ordinary Fredholm determinant because \(C^2\) is trace class. Below (10), the finite-dimensional density martingale has bounded second moments and converges in \(L^2\), proving both the normalized infinite-dimensional density and (19). Its second moment diverges at or above the threshold when \(C\ne0\); the small-strength restriction is therefore intrinsic to this white-reference \(L^2\) statement.

## Native likelihood convergence

For every compact \(T\subset\mathbb R^k\),

\[
\boxed{
\sup_{t\in T}\|L_N^t-L^t\|_{L^2(\gamma)}
\longrightarrow0.
}
\tag{20}
\]

The proof uses the original replica overlap mechanism, with the common-space norm retained. Let \(\sigma,\tau\) be independent original critical configurations and set

\[
O_N=\langle\varphi_N^\sigma,\varphi_N^\tau\rangle_{\mathcal H}
=N^{-2}\sum_{x\in D_N}\sigma_x\tau_x.
\tag{21}
\]

The Gaussian kernel identity gives exactly

\[
\langle L_N^t,L_N^s\rangle_{L^2(\gamma)}
=\frac{
E_{\mu_c^{\otimes2}}
\exp\{t\cdot U_N^\sigma+s\cdot U_N^\tau+\theta O_N\}}
{Z_N(t)Z_N(s)}.
\tag{22}
\]

The overlap has a joint limit with every fixed source vector. For a finite-rank orthogonal projection \(P\) with smooth basis, replace it by
\(O_N^P=\langle P\varphi_N^\sigma,P\varphi_N^\tau\rangle\).
Independence of the replicas gives the exact approximation cost

\[
E|O_N-O_N^P|^2
=\operatorname{Tr}
\left[((I-P)C_N(I-P))^2\right].
\tag{23}
\]

Use (11), then let \(P\uparrow I\). The right side vanishes in that order. Fixed-projection convergence follows from the full Gaussian spin-field theorem. Thus

\[
(U_N^\sigma,U_N^\tau,O_N)
\Longrightarrow
(\Phi^\sigma(f),\Phi^\tau(f),O),
\qquad
O=\sum_j c_j \xi_j\eta_j,
\tag{24}
\]

jointly with every fixed source component. The two Gaussian fields are independent, and \(O\) is the \(L^2\) independent-replica product on \(D\). This is the overlap passage already established in the predecessor; (23) records its operator form.

There is also uniform exponential integrability at the required strength. Expanding the even moments, applying the ordinary repeated-label Wick bound in each replica, and retaining the nonnegative coefficients gives

\[
E e^{aO_N}
\le\det(I-a^2C_N^2)^{-1/2}
\qquad\bigl(|a|\,\|C_N\|<1\bigr).
\tag{25}
\]

The right side is the moment generating function of the corresponding independent Gaussian bilinear form. Its determinant is uniformly bounded on every strict subinterval of the displayed spectral range, by the uniform Hilbert–Schmidt bound.

Choose \(p>1\) with \(p\theta\|C\|<1\). The same inequality then holds with a strict margin for all sufficiently large \(N\); one can also choose \(\rho>1\) with \(\rho p\theta\|C_N\|<1\) eventually. Hölder's inequality, (25), and the Ising exponential-moment bounds for every fixed signed source envelope give uniform integrability of

\[
\exp\{t\cdot U_N^\sigma+s\cdot U_N^\tau+\theta O_N\}
\]

on compact \(t,s\) sets, including a moment strictly above one. Consequently (24) identifies the limit of (22), and in particular

\[
\|L_N^t\|_2^2\longrightarrow\|L^t\|_2^2.
\tag{26}
\]

The magnetic normalizers satisfy \(Z_N(t)\to\exp(t^{\mathsf T}Vt/2)\), locally uniformly in real \(t\), by the same original-field convergence and exponential bounds.

For completeness, weak \(L^2(\gamma)\) convergence is also paid. For smooth \(h\in\mathcal H\),

\[
E_\gamma[L_N^t e^{iW(h)}]
=e^{-\|h\|^2/2}
\frac{E_{\mu_c}
[e^{t\cdot U_N}e^{i\sqrt\theta\langle\varphi_N,h\rangle}]}
{Z_N(t)}.
\tag{27}
\]

The right side converges to the characteristic functional of the tilted Gaussian record in (17). Cell averaging changes the smooth spin test by \(o(1)\) in \(L^2\), using the covariance operator bound. Cylinder exponentials are total in white \(L^2\), and (22)–(25) bound the likelihood norms. Thus \(L_N^t\rightharpoonup L^t\) in \(L^2\). Together with (26), this proves strong convergence for each \(t\).

To obtain compact uniformity, first use the unnormalized numerator \(A_N\). The mean-value bound for the two source exponentials in its replica norm, followed by the same Hölder estimate, gives

\[
\|A_N(t)-A_N(s)\|_2\le C_T|t-s|
\qquad(t,s\in T).
\tag{28}
\]

The normalizers are likewise locally Lipschitz and bounded below by one, by spin-flip symmetry and Jensen. Finite parameter nets now prove (20). No limit of individual nonsmoothed spin coordinates is used.

## Random posterior law

Let \(\Pi_{N,t}(W)\) be the conditional law of the unchanged vector \(U_N\), under \(\mu_{N,t}\), given the complete record (3). The appended white coordinates do not change this conditional law. For every \(1\le p<\infty\) and compact \(T\subset\mathbb R^k\),

\[
\boxed{
\sup_{t\in T}
E_{P_{N,t}}\,
W_p^p\!\left(
\Pi_{N,t}(W),
N(m(W)+V_\theta t,V_\theta)
\right)
\longrightarrow0.
}
\tag{29}
\]

The covariance \(V_\theta\) may be singular. The usual Gaussian law on its supporting subspace is meant. In particular, for every finite \(p\), uniformly on such tilt sets,

\[
\begin{aligned}
E_{\mu_{N,t}}[U_N\mid Y_N]
&\longrightarrow m(W)+V_\theta t
&&\text{in }L^p(P_{N,t}),\\
\operatorname{Cov}_{\mu_{N,t}}(U_N\mid Y_N)
&\longrightarrow V_\theta
&&\text{in }L^p(P_{N,t}).
\end{aligned}
\tag{30}
\]

The second line concerns the random conditional covariance, rather than only its expectation. When all sources are supported inside \(D\), its bilinear form is the resolvent

\[
(V_\theta)_{ij}
=\langle f_i,C(I+\theta C)^{-1}f_j\rangle.
\tag{31}
\]

For sources outside \(D\), the general Schur formula (16) applies.

Here is a proof which never divides by a small likelihood in an unweighted norm. Exact Bayes gives

\[
\Pi_{N,t}(e^{s\cdot u})(W)
=\frac{A_N(t+s,W)}{A_N(t,W)}.
\tag{32}
\]

The limiting ratio is

\[
M_t(s,W)=
\exp\left\{
s\cdot(m(W)+V_\theta t)
+\tfrac12s^{\mathsf T}V_\theta s
\right\}.
\tag{33}
\]

Using \(P_{N,t}=A_N(t)\gamma/Z_N(t)\), the denominator cancels in the error:

\[
\begin{aligned}
E_{P_{N,t}}\bigl|
\Pi_{N,t}(e^{s\cdot u})-M_t(s)
\bigr|
&\le Z_N(t)^{-1}
\left[
\|A_N(t+s)-A(t+s)\|_2
\right.\\[-1mm]
&\hspace{18mm}\left.
+\|M_t(s)\|_2\,\|A_N(t)-A(t)\|_2
\right],
\end{aligned}
\tag{34}
\]

where \(A(t)=e^{t^{\mathsf T}Vt/2}L^t\). Gaussian \(M_t(s)\) has every finite white-reference moment, uniformly for bounded \(s,t\). The right side vanishes by (20).

Conditional Jensen and the original source exponential bound give every higher moment of the first term inside the absolute value, uniformly on compact \(s,t\) sets. For \(M_t(s)\), Cauchy–Schwarz and the uniform white \(L^2\) density bound give the corresponding moments under \(P_{N,t}\). Interpolation therefore strengthens (34) to every finite \(L^p(P_{N,t})\). Finite differences of these exponential moments, with uniform exponential-tail control, prove convergence of every posterior polynomial moment. This yields (30).

One can pass from moments to the complete finite-vector posterior as follows. From any subsequence and any convergent bounded sequence of tilts \(t_N\to t\), take a further subsequence on which the source numerators converge \(\gamma\)-almost surely at a countable dense collection of real source parameters. This follows from their \(L^2\) convergence. Since \(L^t>0\) almost surely, (32) gives posterior MGF convergence at those parameters. A finite set of nearby sign vectors supplies a pointwise uniform posterior exponential moment, so the MGFs determine the Gaussian limit and all posterior moments converge. Hence the posterior laws converge in \(W_p\) almost surely along this further subsequence.

The densities are uniformly \(L^2(\gamma)\), so this is also convergence in probability under their changing actual output laws. Finally,

\[
W_p^p(\Pi_{N,t},N(m+V_\theta t,V_\theta))
\le C_p\left[
\Pi_{N,t}(|u|^p)
+|m+V_\theta t|^p
+\operatorname{Tr}(V_\theta)^{p/2}
\right]
\tag{35}
\]

has a uniformly bounded moment strictly above one under \(P_{N,t}\), again by conditional Jensen and the Gaussian moment bound. This proves expected convergence. The convergent-tilt subsequence argument proves the compact uniformity asserted in (29).

Centering by the actual posterior mean in (30) also gives a stable Gaussian residual statement. For every bounded Lipschitz \(\psi\), its conditional expectation evaluated on
\(U_N-E_{\mu_{N,t}}[U_N\mid Y_N]\)
converges in \(L^1(P_{N,t})\) to its expectation under \(N(0,V_\theta)\). It may therefore be multiplied by any bounded, scale-dependent statistic of the complete record without changing the limiting factorization.

The normalized source likelihood in that same complete record is retained explicitly:

\[
\frac{dP_{N,t}}{dP_{N,0}}
=\frac{L_N^t}{L_N^0}
\longrightarrow
\exp\left\{
t\cdot m(W)-\tfrac12t^{\mathsf T}(V-V_\theta)t
\right\}
\quad\text{in every finite }L^p(P_{N,0}),
\tag{36}
\]

uniformly on compact \(t\) sets. This follows from (34) at base tilt zero and the original \(Z_N(t)\) in (6).

## Limit retained

Every lattice limit above is the full real \(N\to\infty\) limit of the prescribed critical state on \(A_c>0\), using the already established classical endpoint. The observation strength remains fixed and strictly below (10). No conclusion covers \(\theta=\theta_N\to\infty\), and the common-white \(L^2\) norm itself ceases to be finite at the limiting spectral threshold.

On \(A_c=0\), the same proof has \(C=0\), \(V=0\), and \(u_i=0\). For every fixed finite \(\theta\), (11) and (25) then give \(L_N^t\to1\) in white \(L^2\), and the classical posterior source vector collapses to zero. Thus the construction is compatible with both established alternatives; it does not exclude either.

The theorem pays a complete observation experiment and its random posterior. It does not identify the observation with the entire microscopic spin sigma-field, does not transfer a rare boundary deletion weight, and does not remove the independent free-boundary bulk correction in [boundary response](boundary-bulk-response.md).
