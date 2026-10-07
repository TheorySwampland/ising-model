# Two-sided Schur estimate for the native endpoint corrector

Date: 2026-10-07. This note strengthens the static corrector estimate in the peer [endpoint resolvent](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/endpoint-resolvent-interface.md), using its actual source and endpoint probabilities. The added input is the elementary lower bound \(W\ge\Pi\). Together with the inherited upper bound \(W\le K+2\Pi\), it gives sharper forcing and corrector energy bounds, an exact variational scalar, and a comparison between positive-source fourth defects in the actual spin covariance metric. The scalar derivative is justified for the original critical Gaussian source, but retains two signed terms. No scale-Cauchy conclusion is proved.

## Native operator

Work first in a finite zero-field ferromagnetic Ising model, or in the prescribed infinite-volume critical free state with a nonnegative \(\ell^1\) source \(f\). Normalize by the actual variance:
\[
X=M_f,\qquad \mathbb E X^2=1,\qquad
\ell_u=(Gf)_u,\qquad
\pi(u,v)=f_uf_vG_{uv},\qquad
\nu(u)=f_u\ell_u.
\tag{1}
\]
Restrict to \(f_u>0\). The original partner operator and squared-field operator are
\[
(Kr)(u)=\sum_v\frac{f_vG_{uv}}{\ell_u}r(v),
\qquad
\langle r,Ws\rangle_\nu=\mathbb E[X^2Y_rY_s],
\qquad Y_r=M_{fr}.
\tag{2}
\]
The completed \(L^2(\nu)\) construction in the endpoint resolvent defines \(Y_r\) by finite truncation. It gives \(0\le K\le I\), reversibility of \(K\), and
\[
0\le W\le K+2\Pi,\qquad
\Pi r=\langle1,r\rangle_\nu\,1.
\tag{3}
\]
The upper inequality is the inherited DSS fixed-source fourth-cumulant slice inequality; it is not an entrywise-to-operator inference. The present proof adds
\[
\langle r,Wr\rangle_\nu
=\mathbb E[(XY_r)^2]
\ge(\mathbb E XY_r)^2
=\langle1,r\rangle_\nu^2,
\qquad\boxed{W\ge\Pi.}
\tag{4}
\]
Cauchy–Schwarz proves (4) on the same completed domain.

Retain the existing definitions
\[
\delta=\frac{3-\mathbb E X^4}{2},\qquad
m(u)=\frac{3-(W1)(u)}2,\qquad
h=m-\delta,\qquad
v=(I+W_0)^{-1}h,
\tag{5}
\]
where \(W_0\) is the compression to \(L_0^2(\nu)=1^\perp\). Then \(0\le\delta\le1\), \(\mathbb E_\nu m=\delta\), \(h,v\in L_0^2(\nu)\), and \(0\le W_0\le K_0\le I\). The lower bound on \(\delta\) is the ordinary ferromagnetic fourth-cumulant inequality; its upper bound follows from \(\mathbb E X^4\ge1\).

## Positive block

In \(\operatorname{span}\{1\}\oplus L_0^2(\nu)\), (3)–(4) give
\[
W-\Pi=
\begin{pmatrix}
2(1-\delta)&-2h^*\\
-2h&W_0
\end{pmatrix}\ge0,
\qquad
K+2\Pi-W=
\begin{pmatrix}
2\delta&2h^*\\
2h&K_0-W_0
\end{pmatrix}\ge0.
\tag{6}
\]
For \(0<\delta<1\), their restrictions to \(\operatorname{span}\{1,r\}\), with centered \(r\), imply
\[
2|\langle h,r\rangle_\nu|^2
\le(1-\delta)\langle r,Wr\rangle_\nu,
\qquad
2|\langle h,r\rangle_\nu|^2
\le\delta\langle r,(K-W)r\rangle_\nu.
\tag{7}
\]
Adding after division by \(1-\delta\) and \(\delta\) proves the stronger covariance-metric estimate
\[
\boxed{
|\langle h,r\rangle_\nu|^2
\le\frac{\delta(1-\delta)}2\langle r,Kr\rangle_\nu.
}
\qquad
\boxed{\|h\|_\nu^2\le\frac{\delta(1-\delta)}2.}
\tag{8}
\]
At \(\delta=0\) or \(1\), the zero scalar diagonal in one of (6) forces \(h=0\), so (8) remains valid.

Write
\[
\mathcal E=\langle h,v\rangle_\nu
=\|v\|_\nu^2+\langle v,Wv\rangle_\nu.
\tag{9}
\]
Set \(n=\|v\|_\nu^2\), \(w=\langle v,Wv\rangle_\nu\), and \(k=\langle v,Kv\rangle_\nu\le n\). Equations (7) and (9) give
\[
4\mathcal E^2\le2(1-\delta)w,\qquad
4\mathcal E^2\le2\delta(k-w)
\le2\delta(\mathcal E-2w).
\tag{10}
\]
If \(\mathcal E>0\), substitute \(w\ge2\mathcal E^2/(1-\delta)\) into the second inequality and divide by \(\mathcal E\):
\[
\mathcal E\left(\frac2\delta+\frac4{1-\delta}\right)\le1.
\]
The zero-energy and endpoint cases are immediate. Therefore
\[
\boxed{
\mathcal E\le
\frac{\delta(1-\delta)}{2(1+\delta)}.
}
\tag{11}
\]
This improves the inherited bound \(\mathcal E\le\delta(1-\delta)\); no optimality among actual Ising models is asserted.

If all source pairs have \(G_{uv}>0\), then
\[
\|r\|_\nu^2-\langle r,Kr\rangle_\nu
=\frac12\sum_{u,v}\pi(u,v)(r(u)-r(v))^2>0
\tag{12}
\]
for every nonzero centered \(r\). Thus the norm bound in (8) and the energy bound (11) are strict whenever \(h\ne0\); if \(h=0\), their left sides vanish. This applies to a connected finite positive-coupling model on its source support and to every fixed native critical Gaussian width. It gives no uniform improvement of the constants as the width grows.

## Variational scalar

Put \(A=I+W\). Since \(W1=3-2\delta-2h\), the centered normal equation in (5) has the full-space form
\[
Av=h-2\mathcal E\,1.
\]
Consequently
\[
\rho=1+2v,\qquad
A\rho=\mathcal T\,1,\qquad
\mathcal T=4-2\delta-4\mathcal E,\qquad
\mathbb E_\nu\rho=1.
\tag{13}
\]
The symbol \(\mathcal T\) denotes a scalar, distinct from the peer's compressed pair operator \(T\). No positivity of the function \(\rho\) is needed or claimed.

Because \(A\ge I\), (13) identifies a unique constrained minimizer:
\[
\boxed{
\mathcal T
=\min_{\mathbb E_\nu r=1}
\left\{\|r\|_\nu^2+\mathbb E[X^2Y_r^2]\right\}
=\frac1{\langle1,(I+W)^{-1}1\rangle_\nu}.
}
\tag{14}
\]
Indeed, write \(r=\rho+s\), \(\mathbb E_\nu s=0\); the objective is \(\mathcal T+\langle s,As\rangle_\nu\).

Let \(Z=Y_\rho\). Both \(\mathbb E_\nu\rho\) and \(\mathbb E XZ\) equal one. Hence
\[
\boxed{
\mathcal T-2
=\operatorname{Var}_\nu(\rho)+\operatorname{Var}(XZ).
}
\tag{15}
\]
Combining (11) and (13) yields
\[
\boxed{
\frac4{1+\delta}\le\mathcal T\le4-2\delta,
\qquad
\delta\le\widehat\delta:=\frac{4-\mathcal T}{2}
=\delta+2\mathcal E\le\frac{2\delta}{1+\delta}.
}
\tag{16}
\]
Thus the compensated defect vanishes exactly when the original fourth defect vanishes along a sequence. This equivalence supplies no scale-variation estimate.

## Actual Gaussian derivative

Now use precisely the original critical state and
\[
w_N(u)=e^{-|u|^2/(2N^2)},\quad
f_N=w_N/\sqrt{\mathbb E M_{w_N}^2},\quad
\tau=\log N,\quad
a_N(u)=|u|^2/N^2-\tfrac12\partial_\tau\log\mathbb E M_{w_N}^2.
\tag{17}
\]
Primes below mean \(\partial_\tau\). The inherited exact score identities are
\[
f_N'=a_Nf_N,\quad X_N'=Y_{a_N},\quad
\mathbb E_{\nu_N}a_N=0,\quad
\nu_N'=\nu_N b_N,\quad b_N=a_N+K_Na_N.
\tag{18}
\]
For finite probes, direct differentiation of (2) gives
\[
W_N'=W_N\mathsf M_{a_N}
-\mathsf M_{K_Na_N}W_N+2C_N,
\qquad
\langle r,C_Ns\rangle_{\nu_N}
=\mathbb E[X_NX_N'Y_rY_s].
\tag{19}
\]
This is the inherited kernel-entry identity, with the original polarized response retained.

Here the scalar minimizer may also be differentiated at each fixed infinite-volume Gaussian width. To justify this, conjugate to fixed counting-measure \(\ell^2\) by \(U_Nr=\sqrt{\nu_N}\,r\). The resulting kernel is
\[
\widetilde W_N(u,v)
=\sqrt{\frac{f_N(u)f_N(v)}{\ell_N(u)\ell_N(v)}}
\mathbb E[\sigma_u\sigma_vX_N^2].
\tag{20}
\]
On every compact interval of positive widths, all Gaussian source derivatives are summable. The elementary path bound \(G(0,u)\ge(\tanh\beta_c)^{|u|_1}\) gives \(\ell_N(u)\ge f_N(0)G(0,u)\). Thus (20), its derivatives of every fixed order, and \(\eta_N=\sqrt{\nu_N}\) have summable Gaussian envelopes, allowing exponential factors in \(|u|+|v|\). In particular \(\widetilde W_N\) is locally smooth in Hilbert–Schmidt norm and \(\eta_N\) in \(\ell^2\).

Since \((I+\widetilde W_N)^{-1}\) has norm at most one, (14) and \(U_N\rho_N=\mathcal T_N(I+\widetilde W_N)^{-1}\eta_N\) are locally smooth. The equation \(U_N\rho_N=\mathcal T_N\eta_N-\widetilde W_NU_N\rho_N\) also gives Gaussian tails for \(U_N\rho_N\) and its fixed-order derivatives. In this Gaussian case, \(f_N\rho_N=\sqrt{f_N/\ell_N}\,U_N\rho_N\) and its local derivatives are absolutely summable. These bounds justify score multiplication, the sums below, and the corresponding spin products at fixed width. They are local smoothness statements, not bounds integrable over all logarithmic scales.

Differentiate \(\mathcal T_N=\langle\rho_N,(I+W_N)\rho_N\rangle_{\nu_N}\), using \(\mathbb E_{\nu_N}\rho_N=1\) and its derivative. The \(\rho_N'\) terms cancel:
\[
\mathcal T_N'
=\langle\rho_N,W_N'\rho_N\rangle_{\nu_N}
-\mathcal T_N\langle b_N,\rho_N\rangle_{\nu_N}.
\]
Substitution of (19) and the normal equation yields the exact identity
\[
\boxed{
\mathcal T_N'
=\langle K_Na_N-a_N,\rho_N^2\rangle_{\nu_N}
+2\mathbb E[X_NX_N'Z_N^2]
-2\mathcal T_N\langle K_Na_N,\rho_N\rangle_{\nu_N},
\quad Z_N=Y_{\rho_N}.
}
\tag{21}
\]
Using reversibility and \(\langle K_Na_N,\rho_N\rangle_{\nu_N}=\mathbb E[X_N'Z_N]\), this is equivalently
\[
\boxed{
\begin{aligned}
\mathcal T_N'
={}&-\frac1{2N^2}\mathbb E_{\pi_N}\!
\left[(|U|^2-|V|^2)(\rho_N(U)^2-\rho_N(V)^2)\right]\\
&+2\mathbb E\!\left[X_N'Z_N(X_NZ_N-\mathcal T_N)\right].
\end{aligned}}
\tag{22}
\]
The first term is a reversible cross-Dirichlet form, not a square. The second retains the polarized squared-field response. Neither has a justified sign or an integrable bound here. Differentiating the positive identity (15) reproduces (21); it supplies no additional dissipative term. Gaussian spatial integration by parts would also differentiate the spatially varying corrector, for which no heat-transport equation or coercive spatial estimate has been proved.

## Positive-source angle

There is a direct shape-comparison consequence of the covariance-metric bound (8). Along a path of nonnegative sources that is \(C^1\) in \(\ell^1\) and satisfies \(\mathbb E X_t^2=1\), write \(f_t'=r_tf_t\) where this score is defined. Differentiating the fourth cumulant gives \(\delta_t'=4\langle h_t,r_t\rangle_{\nu_t}\), with a positive sign. Therefore
\[
\boxed{
|\delta_t'|^2
\le8\delta_t(1-\delta_t)\,\mathbb E[(X_t')^2].
}
\tag{23}
\]
This remains valid when the score itself is not in \(L^2(\nu_t)\): truncate \(f_t'\) on finite subsets of the positive support, subtract its covariance with \(X_t\) times \(f_t\), and apply (8). The corresponding spin sums and fourth-cumulant contractions converge by \(\ell^1\) approximation. At an interior time, a zero source coordinate has zero derivative by nonnegativity.

For two normalized nonnegative sources \(f,g\), put \(X=M_f\), \(Y=M_g\), \(c=\mathbb E XY\in[0,1]\), and \(\theta=\arccos c\). If \(\theta>0\), the source
\[
f_t=\frac{\sin((1-t)\theta)f+\sin(t\theta)g}{\sin\theta},
\qquad 0\le t\le1,
\]
is nonnegative, has unit spin variance, and satisfies \(\|X_t'\|_2=\theta\). Equation (23) and integration along this path give
\[
\boxed{
\left|\arcsin\sqrt{\delta_f}-\arcsin\sqrt{\delta_g}\right|
\le\sqrt2\,\arccos(\mathbb E XY).
}
\tag{24}
\]
To include \(\delta=0,1\), use primitives with derivative
\([2\sqrt{(s+\epsilon)(1-s+\epsilon)}]^{-1}\), apply (23), and let \(\epsilon\downarrow0\). If \(\theta=0\), then \(X=Y\) in spin \(L^2\), and their fourth defects agree. Source-support endpoints follow by continuity.

In particular, \(\sqrt{\delta_g}\le\sqrt{\delta_f}+\sqrt2\,\theta\) and \(\theta^2\le(\pi^2/4)(1-c)\) imply
\[
\boxed{\delta_g\le2\delta_f+\pi^2(1-\mathbb E XY).}
\tag{25}
\]
This transfers a small fourth defect between nearby positive sources in the actual spin covariance metric. It does not show that the Gaussian-radius path has finite tail length in that metric.

## Scope and verification

Equations (8), (11), and (14)–(16) are new static refinements of the imported endpoint framework. Equations (23)–(25) give their positive-source shape-comparison consequence. The only new inequality input is Cauchy–Schwarz in (4). Equations (21)–(22) give the exact compensated scalar derivative, with a fixed-width infinite-Gaussian justification. They do not establish a convergent scale primitive, pure-power normalization, a positive limiting defect, or the full field limit.

The block argument, corrector derivative, and Gaussian smoothness mechanism were independently reconstructed within this branch. Root independently checked the complete proof and proposed the positive-source angle corollary, which was then independently derived. The [separate full review](endpoint-schur-corrector-review.md) passes equations (1)–(25), including the infinite Gaussian derivative and source-support endpoint arguments. No numerical computation is used as evidence for this proof.
