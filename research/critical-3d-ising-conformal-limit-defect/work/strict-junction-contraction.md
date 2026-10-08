# Strict junction contraction

Research date: 2026-10-08. The two transfer matrices obtained by flipping one transverse bond have a uniformly contracting mean after each is divided by its own Perron eigenvalue. The result allows arbitrary critically dominated signed transverse backgrounds and free cross-sections. Its local input is a positive lower bound on the physical bond covariance across one vertical step.

## Theorem

Put \(\beta=\beta_c>0\), \(t=\tanh\beta\), and define

\[
c_1=\frac{t^2\operatorname{sech}^4(6\beta)}{(1+t)^2},
\qquad a=\sqrt{1+2c_1}>1,\qquad
\kappa_*=\operatorname{artanh}(t^2)<\beta,
\]

\[
q_*=
\frac{\sinh(a(\beta+\kappa_*))}{\sinh(\beta+\kappa_*)}
\frac{\sinh(2\beta)}{\sinh(2a\beta)}<1.
\tag{1}
\]

Let \(W\subset\mathbb Z^2\) be finite with free boundary, containing a nearest-neighbor edge \(e\). Its spin product is \(X(s)=\sigma_e(s)\). Give every other transverse edge a fixed coupling in \([-\beta,\beta]\), and give \(e\) coupling \(k\in[-\beta,\beta]\). All vertical couplings equal \(+\beta\). With

\[
\begin{gathered}
D_k(s)=D_0(s)e^{kX(s)},\qquad
B(s,u)=\exp\!\left(\beta\sum_{x\in W}s_xu_x\right),\\
T_k=D_k^{1/2}BD_k^{1/2},\qquad
S_k=B^{1/2}D_kB^{1/2},
\end{gathered}
\tag{2}
\]

write \(\Lambda_W(k)\) for the common Perron eigenvalue of \(T_k,S_k\). Here \(D_0\) has zero coupling on \(e\). Then, in quadratic-form order,

\[
\boxed{\quad
0\le\frac12\left(
\frac{S_{-\beta}}{\Lambda_W(-\beta)}
+
\frac{S_{+\beta}}{\Lambda_W(+\beta)}
\right)\le q_*I.
\quad}
\tag{3}
\]

Neither equal endpoint pressures nor reflection symmetry is required. The constant depends only on \(\beta\), not on the transverse width or sign field. The matrices in (2) are the exact finite-cylinder transfer conventions; no infinite-width operator is asserted.

## Physical one-step covariance

First allow any transverse weight \(D\) with signed couplings in \([-\beta,\beta]\). Let \(T=D^{1/2}BD^{1/2}\) have unit positive Perron vector \(\psi\) and eigenvalue \(\Lambda\). For a nonempty spin monomial \(X=\sigma_A\), \(A\subset W\), put \(m=\langle\psi,X\psi\rangle\).

The actual vertical kernel has the expansion

\[
B(s,u)=(\cosh\beta)^{|W|}
\sum_{S\subset W}t^{|S|}\sigma_S(s)\sigma_S(u).
\]

For \(h=D^{1/2}\psi\), define

\[
M(S)=\sum_s h(s)\sigma_S(s),\qquad
z_S=t^{|S|/2}M(S),\qquad
Z=\|z\|_2^2=\frac{\Lambda}{(\cosh\beta)^{|W|}}.
\tag{4}
\]

Multiplication of \(h\) by \(X\) acts on its feature vector through

\[
(L_Az)_S=t^{(|S|-|S\triangle A|)/2}z_{S\triangle A},
\qquad
L_A^2=I,\qquad
\|L_A\|=t^{-|A|/2}.
\tag{5}
\]

These are exact weighted-permutation identities. The physical transfer formulas
\(\mathbb EX_0=\Lambda^{-1}\langle X\psi,T\psi\rangle\) and
\(\mathbb E(X_0X_1)=\Lambda^{-1}\langle X\psi,TX\psi\rangle\)
therefore give

\[
m=\frac{\langle L_Az,z\rangle}{Z},
\qquad
C_X(1):=\operatorname{Cov}(X_0,X_1)
=\frac{\|(L_A-mI)z\|_2^2}{Z}.
\tag{6}
\]

Full support gives \(|m|<1\). Although \(L_A\) need not be self-adjoint, its exact inverse identity

\[
(L_A-mI)^{-1}=\frac{L_A+mI}{1-m^2}
\]

implies

\[
\boxed{\quad
C_X(1)\ge
\frac{(1-m^2)^2}{(t^{-|A|/2}+|m|)^2}.
\quad}
\tag{7}
\]

For the bond probe, \(|A|=2\). Conditioning one endpoint spin on all other spins bounds its field by \(6\beta\), hence \(|m|\le\tanh(6\beta)\). Equation (7) then yields the uniform physical lower bound

\[
\boxed{\quad C_X(1)\ge c_1.\quad}
\tag{8}
\]

## Susceptibility and eigenvalue comparison

For the family (2), let \(f(k)=\log\Lambda_W(k)\), \(m(k)=\mathbb E_{k,W}X_0\), and \(C_k(n)=\operatorname{Cov}_{k,W}(X_0,X_n)\). Differentiation is with respect to the actual bond coupling \(k\). The physical transfer is positive definite: the one-spin factors of \(B\) have eigenvalues \(2\cosh\beta\) and \(2\sinh\beta\). Its centered spectral expansion consequently gives \(C_k(n)\ge0\) for all \(n\ge0\).

Perron differentiation and the stationary susceptibility identity give

\[
f'(k)=m(k),\qquad
m'(k)=C_k(0)+2\sum_{n\ge1}C_k(n)
\ge1-m(k)^2+2c_1=a^2-m(k)^2.
\tag{9}
\]

The series converges at each fixed width by the strict Perron gap. This is the physical susceptibility identity used in [softened-pressure-regularity.md, equations (9)–(12)](softened-pressure-regularity.md), with its parameter changed from \(t_{\rm seam}\) to \(k=\beta(2t_{\rm seam}-1)\).

Set \(u(k)=\Lambda_W(k)\), \(u_\pm=u(\pm\beta)\), and \(p=\log(u_+/u_-)\). Equation (9) implies

\[
u''=u(m'+m^2)\ge a^2u,\qquad |p|\le2\beta.
\tag{10}
\]

For \(\alpha>0\), define the positive endpoint interpolant

\[
v_\alpha(k)=
u_-\frac{\sinh(\alpha(\beta-k))}{\sinh(2\alpha\beta)}
+
u_+\frac{\sinh(\alpha(\beta+k))}{\sinh(2\alpha\beta)}.
\tag{11}
\]

It solves \(v_\alpha''=\alpha^2v_\alpha\), with the same endpoint values as \(u\). The function \(u-v_a\) vanishes at both endpoints and satisfies \(w''-a^2w\ge0\), which forbids a positive interior maximum. Thus \(u\le v_a\).

## Unequal-pressure normalization

Put

\[
k_*=-\operatorname{artanh}\bigl(\tanh\beta\,\tanh(p/2)\bigr),
\qquad
C=\sqrt{\cosh^2\beta+\sinh^2(p/2)}.
\tag{12}
\]

Since \(|p|\le2\beta\), one has \(|k_*|\le\kappa_*<\beta\). The binary identity \(X^2=1\) gives exactly

\[
\begin{aligned}
\frac12\left(\frac{e^{-\beta X}}{u_-}
+\frac{e^{\beta X}}{u_+}\right)
&=\frac{\cosh(\beta X-p/2)}{\sqrt{u_-u_+}}
=\frac{Ce^{k_*X}}{\sqrt{u_-u_+}},\\
\frac12\left(\frac{S_{-\beta}}{u_-}
+\frac{S_{+\beta}}{u_+}\right)
&=\frac{C}{\sqrt{u_-u_+}}S_{k_*}.
\end{aligned}
\tag{13}
\]

The same algebra fixes its endpoint normalization:

\[
\begin{gathered}
C\cosh k_*=\cosh\beta\cosh(p/2),\qquad
C\sinh k_*=-\sinh\beta\sinh(p/2),\\
\frac{v_1(k_*)}{\sqrt{u_-u_+}}
=\frac{\cosh(p/2)\cosh k_*}{\cosh\beta}
+\frac{\sinh(p/2)\sinh k_*}{\sinh\beta}
=\frac1C.
\end{gathered}
\tag{14}
\]

For \(a>1\), \(R_a(x)=\sinh(ax)/\sinh x\) is strictly increasing on \(x>0\): its logarithmic derivative is
\([ax\coth(ax)-x\coth x]/x>0\).
The ratios of the two positive coefficients in \(v_a(k_*)\) to their counterparts in \(v_1(k_*)\) are therefore bounded by

\[
\frac{R_a(\beta\pm k_*)}{R_a(2\beta)}
\le\frac{R_a(\beta+\kappa_*)}{R_a(2\beta)}
=q_*<1.
\tag{15}
\]

The endpoint weights \(u_\pm\) are positive, so \(u(k_*)\le v_a(k_*)\le q_*v_1(k_*)\). Taking the norm in (13) and using (14) proves

\[
\left\|\frac12\left(
\frac{S_{-\beta}}{u_-}+\frac{S_{+\beta}}{u_+}
\right)\right\|
=\frac{Cu(k_*)}{\sqrt{u_-u_+}}\le q_*.
\]

The mean is positive semidefinite, which proves (3). Both actual endpoint eigenvalues have been retained throughout.

## Compatible straight-line corollary

For the actual unit shift in the compatible strips of [line-shift.md, equations (7)–(9)](line-shift.md), the established involution obeys
\(UBU=B\), \(UD_0U=D_0\), and \(UXU=-X\).
Hence \(\Lambda_W(k)\) is even and \(m(0)=0\).
The differential inequality (9), compared with \(y(k)=a\tanh(ak)\), gives \(m(k)\ge y(k)\) for \(k\ge0\): their difference satisfies \(w'+(m+y)w\ge0\), \(w(0)=0\). Integration yields

\[
\boxed{\quad
\log\frac{\Lambda_W(k)}{\Lambda_W(0)}
\ge\log\cosh(ak),\qquad 0\le k\le\beta.
\quad}
\tag{16}
\]

The exact sharp-transfer identity is
\(S_{-k}+S_{+k}=2\cosh k\,S_0\).
With the common endpoint eigenvalue \(\Lambda_W=\Lambda_W(\beta)=\Lambda_W(-\beta)\), (16) therefore gives the sharper constant

\[
\boxed{\quad
0\le\frac{S_{-\beta}+S_{+\beta}}{2\Lambda_W}
\le q_{\rm sym}I,\qquad
q_{\rm sym}=\frac{\cosh\beta}{\cosh(a\beta)}<1.
\quad}
\tag{17}
\]

At intermediate \(k>0\), the same argument gives \((S_{-k}+S_{+k})/[2\Lambda_W(k)]\le[\cosh k/\cosh(ak)]I\). Those intermediate matrices describe softened couplings; the two literal geometric line positions are \(k=\pm\beta\).

## Canonical passage and scope

For any fixed longitudinally constant critically dominated transverse field, [signed uniqueness and free-volume convergence](thermodynamic-limit.md#uniqueness-and-exhaustion) pass (7)–(8) to canonical one-row and two-row observables. In particular the physical covariance at one vertical step remains at least \(c_1\).

For the actual softened straight line, [softened-pressure-regularity.md, equations (9)–(12)](softened-pressure-regularity.md) supplies canonical differentiation and the uniform summable majorant \(0\le C_{k,W}(n)\le2K_{\rm IR}^2/n^2\), \(n\ge1\). Thus (9) also holds canonically. Its pressure differences agree with finite-strip differences and finite-segment pressures by that theorem and [periodic-shape-cost.md, equation (13)](periodic-shape-cost.md). Consequently

\[
F(k):=\lim_W\left[\log\Lambda_W(k)-\log\Lambda_W(0)\right]
\ge\log\cosh(ak),\qquad 0\le k\le\beta.
\tag{18}
\]

Equivalently, in the original line-relative notation \(p(0)=p(1)=0\),
\(-p(1/2)\ge\log\cosh(a\beta)>\log\cosh\beta\).

The operator bounds remain finite-width statements. Their uniform constants can be used in exact sharp \(S\)-products before passing bounded finite physical insertions to the canonical state, as in [dense-kink-pressure.md](dense-kink-pressure.md). Separate plateau pressures must be retained when unequal. The proof requires common positive vertical couplings \(+\beta\); it does not extend the covariance lower bound to signed vertical interactions or construct an infinite-width transfer operator.

## Source and review

The full development is [strict-junction-contraction.md](../msg/strict-junction-contraction.md): its feature estimate is (7), the uniform bond constant is (17), and the unequal-pressure comparison is (25a)–(25h). The [completed independent source audit](../msg/strict-junction-contraction-review.md) and the research lead's reconstruction passed all constants, physical normalizations, and limit scopes. This canonical note retains those results and proofs without an additional claim.

The complete canonical file, equations (1)–(18), also passed the [independent actual canonical review](../msg/strict-junction-contraction-canonical-review.md) and the research lead's full read, with no mathematical correction.
