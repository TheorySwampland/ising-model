# Strict contraction between the two line positions

Research date: 2026-10-08. A local bond retains a uniformly positive covariance across one longitudinal step in every critically dominated signed cylinder with the usual positive vertical interactions. This makes the mean of the two full-flip transfer matrices a strict contraction after each is normalized by its own Perron eigenvalue, uniformly in transverse width and without a symmetry assumption. In the actual compatible straight-line shift geometry, the stronger symmetric pressure bound gives a sharper constant.

## Statement

Put \(\beta=\beta_c>0\), \(t=\tanh\beta\), and define

\[
c_1=
\frac{t^2\operatorname{sech}^4(6\beta)}{(1+t)^2}>0,
\qquad
a=\sqrt{1+2c_1}>1,
\qquad
q=\frac{\cosh\beta}{\cosh(a\beta)}<1.
\tag{1}
\]

Also define

\[
\kappa_*=\operatorname{artanh}(t^2)<\beta,
\qquad
q_*=
\frac{\sinh(a(\beta+\kappa_*))}{\sinh(\beta+\kappa_*)}
\frac{\sinh(2\beta)}{\sinh(2a\beta)}
<1.
\tag{1a}
\]

Let \(W\) be any finite free transverse set containing a nearest-neighbor edge \(e\), and put \(X(s)=\sigma_e(s)\). Give every other transverse edge an arbitrary fixed signed coupling of magnitude at most \(\beta\). The coupling on \(e\) is \(k\in[-\beta,\beta]\). Write

\[
\begin{gathered}
D_k(s)=D_{\rm mid}(s)e^{kX(s)},\qquad
B(s,u)=\exp\!\left(\beta\sum_{x\in W}s_xu_x\right),\\
T_k=D_k^{1/2}BD_k^{1/2},\qquad
S_k=B^{1/2}D_kB^{1/2},
\end{gathered}
\tag{2}
\]

and let \(\Lambda_W(k)\) be their common Perron eigenvalue. Then, with no symmetry or equal-pressure assumption,

\[
\boxed{\quad
0\le
\frac12\left(
\frac{S_{-\beta}}{\Lambda_W(-\beta)}
+
\frac{S_{+\beta}}{\Lambda_W(+\beta)}
\right)
\le q_* I.
\quad}
\tag{2a}
\]

For the actual unit straight-line shift, use the compatible sets and signed fields from [line-shift.md, equations (7)–(9)](../work/line-shift.md). Its two physical line positions are \(k=-\beta\) and \(k=+\beta\); \(k=0\) is the explicit softened midpoint. In this symmetric case there is the stronger pressure estimate

\[
\boxed{\quad
\log\frac{\Lambda_W(k)}{\Lambda_W(0)}
\ge\log\cosh(ak),
\qquad 0\le k\le\beta.
\quad}
\tag{3}
\]

The endpoint eigenvalues then agree; denote them by \(\Lambda_W\). Their normalized bond-centered matrices satisfy the sharper estimate

\[
\boxed{\quad
0\le
\frac12\left(\frac{S_{-\beta}}{\Lambda_W}
+\frac{S_{+\beta}}{\Lambda_W}\right)
\le qI,
\qquad q<1.
\quad}
\tag{4}
\]

The orders in (2a) and (4) are the quadratic-form order on the finite slice Hilbert space. Both constants are independent of \(W\). No infinite-width transfer operator is asserted.

## One-step covariance from the vertical kernel

The local input does not require the line-shift symmetry. Let \(W\) be any finite free transverse set. Let \(D>0\) be a transverse Ising weight with arbitrary signed couplings of magnitude at most \(\beta\), retain the common positive vertical kernel \(B\) from (2), and let

\[
T=D^{1/2}BD^{1/2},\qquad
T\psi=\Lambda\psi,\qquad
\psi>0,\qquad \|\psi\|_2=1.
\tag{5}
\]

For a monomial \(X(s)=\sigma_A(s)\) on a nonempty vertex set \(A\subset W\), put

\[
m=\langle\psi,X\psi\rangle,
\qquad
C_X(1)=\operatorname{Cov}(X(\sigma_0),X(\sigma_1))
\tag{6}
\]

in the stationary physical cylinder state. The following bound holds directly:

\[
\boxed{\quad
C_X(1)\ge
\frac{(1-m^2)^2}{\bigl(t^{-|A|/2}+|m|\bigr)^2}.
\quad}
\tag{7}
\]

**Proof.** The expansion of the actual positive vertical kernel is

\[
B(s,u)
=(\cosh\beta)^{|W|}
\sum_{S\subset W}t^{|S|}\sigma_S(s)\sigma_S(u).
\tag{8}
\]

Set \(h=D^{1/2}\psi\), and introduce the real feature vector

\[
M(S)=\sum_s h(s)\sigma_S(s),\qquad
z_S=t^{|S|/2}M(S),\qquad
Z=\|z\|_2^2.
\tag{9}
\]

Then

\[
\Lambda=h^{\mathsf T}Bh=(\cosh\beta)^{|W|}Z.
\tag{10}
\]

Multiplying \(h\) by \(X=\sigma_A\) sends its feature vector to \(L_Az\), where

\[
(L_Az)_S=
t^{(|S|-|S\triangle A|)/2}z_{S\triangle A}.
\tag{11}
\]

This is a weighted permutation. Its weights multiply to one in each two-cycle, and their largest absolute value is \(t^{-|A|/2}\). Consequently

\[
L_A^2=I,\qquad \|L_A\|_{2\to2}=t^{-|A|/2}.
\tag{12}
\]

The Perron equation and the ordinary physical transfer identity give

\[
m=\frac{\langle L_Az,z\rangle}{Z},
\qquad
\mathbb E[X(\sigma_0)X(\sigma_1)]
=\frac{\|L_Az\|_2^2}{Z}.
\tag{13}
\]

For the first equality, use
\(m=\Lambda^{-1}\langle X\psi,T\psi\rangle\).
For the second, use
\(\mathbb E[X(\sigma_0)X(\sigma_1)]
=\Lambda^{-1}\langle X\psi,TX\psi\rangle\).
Both then follow from (8).

In particular,

\[
C_X(1)=\frac{\|(L_A-mI)z\|_2^2}{Z}.
\tag{14}
\]

The physical state has full support, so \(|m|<1\). Equation (12) yields the exact inverse

\[
(L_A-mI)^{-1}=\frac{L_A+mI}{1-m^2}.
\]

Therefore

\[
\|(L_A-mI)z\|_2
\ge
\frac{1-m^2}{t^{-|A|/2}+|m|}\,\|z\|_2.
\tag{15}
\]

Substitution in (14) proves (7). The argument does not require the weighted permutation \(L_A\) to be self-adjoint. \(\square\)

For the two-spin bond probe, \(|A|=2\). Conditioning one endpoint spin on every other spin gives a local field of magnitude at most \(6\beta\), so

\[
|m|\le\tanh(6\beta),\qquad
1-m^2\ge\operatorname{sech}^2(6\beta).
\tag{16}
\]

Combining (7) and (16) gives

\[
\boxed{\quad C_X(1)\ge c_1.\quad}
\tag{17}
\]

This lower bound is uniform over the transverse shape, its cardinality, all allowed signed transverse couplings, and the seam coupling \(k\in[-\beta,\beta]\). In particular, the exponentially large dimension of the full slice space has not entered the constant.

## Susceptibility in the actual shift family

Return to (2). The compatible involution \(U\) obeys

\[
UBU=B,\qquad UD_{\rm mid}U=D_{\rm mid},
\qquad UXU=-X.
\tag{18}
\]

These are immediate forms of the already established full-strength line-shift identities: \(UD_{-\beta}U=D_{+\beta}\) and \(D_{+\beta}=D_{-\beta}e^{2\beta X}\). It follows that \(UT_kU=T_{-k}\), so \(\Lambda_W(k)\) is even.

Define

\[
f_W(k)=\log\Lambda_W(k),\qquad
m_W(k)=\mathbb E_{k,W}X(\sigma_0),
\qquad
C_{k,W}(n)=\operatorname{Cov}_{k,W}
(X(\sigma_0),X(\sigma_n)).
\tag{19}
\]

Finite-width Perron differentiation gives

\[
f_W'(k)=m_W(k),\qquad m_W(0)=0,
\tag{20}
\]

and the stationary susceptibility identity is

\[
m_W'(k)
=C_{k,W}(0)+2\sum_{n\ge1}C_{k,W}(n).
\tag{21}
\]

All terms are nonnegative. Indeed the one-spin vertical factors in \(B\) have eigenvalues \(2\cosh\beta\) and \(2\sinh\beta\), both positive; hence \(T_k\) is positive definite. Expanding the centered physical observable in its orthonormal eigenbasis writes each \(C_{k,W}(n)\) as a sum of nonnegative squared coefficients times nonnegative powers of normalized transfer eigenvalues. The sum in (21) converges at every fixed width by the strict finite-width Perron gap. This is also the previously established finite-strip susceptibility identity, now parametrized by the actual bond coupling \(k\), rather than by \(t_{\rm seam}=(k+\beta)/(2\beta)\).

Since \(X^2=1\), equations (17) and (21) give

\[
\boxed{\quad
m_W'(k)\ge1-m_W(k)^2+2c_1
=a^2-m_W(k)^2.
\quad}
\tag{22}
\]

Let \(y(k)=a\tanh(ak)\). Then \(y(0)=0\) and \(y'=a^2-y^2\). For \(w=m_W-y\), (22) implies

\[
w'(k)+(m_W(k)+y(k))w(k)\ge0,\qquad w(0)=0.
\]

Multiplication by the positive integrating factor proves \(m_W(k)\ge a\tanh(ak)\) for \(k\ge0\). Integrating (20) on \([0,k]\) proves (3). Thus the strict improvement over \(\log\cosh k\) is supplied by the positive correlation across one actual vertical step, rather than by a width-dependent spectral estimate.

## Exact mean and strict contraction

The binary bond identity \(X^2=1\) gives

\[
D_{-\beta}+D_{+\beta}
=2\cosh\beta\,D_{\rm mid}.
\]

Using the same vertical square-root factors on both sides yields the exact sharp-transfer relation

\[
S_{-\beta}+S_{+\beta}
=2\cosh\beta\,S_0.
\tag{23}
\]

Since \(S_0\) is positive definite, its operator norm is \(\Lambda_W(0)\). The common endpoint eigenvalue is \(\Lambda_W=\Lambda_W(\beta)=\Lambda_W(-\beta)\). Consequently

\[
\left\|
\frac{S_{-\beta}+S_{+\beta}}{2\Lambda_W}
\right\|
=\cosh\beta\,\frac{\Lambda_W(0)}{\Lambda_W(\beta)}
\le\frac{\cosh\beta}{\cosh(a\beta)}=q<1.
\tag{24}
\]

The mean is positive semidefinite, so this norm estimate is equivalent to the order statement (4). More generally, for every \(0<k\le\beta\),

\[
0\le
\frac{S_{-k}+S_{+k}}{2\Lambda_W(k)}
\le
\frac{\cosh k}{\cosh(ak)}\,I<I.
\tag{25}
\]

The intermediate-\(k\) matrices describe the stated softened physical models; only \(k=\pm\beta\) are the two literal geometric line positions.

## Unequal-pressure contraction

The differentiation identity \(f_W'=m_W\), the susceptibility formula (21), and the lower bound (22) hold for every family (2), without requiring the symmetry or the condition \(m_W(0)=0\). Set

\[
u(k)=\Lambda_W(k),\qquad
u_-=u(-\beta),\qquad u_+=u(\beta),\qquad
p=\log(u_+/u_-).
\]

Since \(u'/u=m_W\), equation (22) implies

\[
u''(k)
=u(k)\bigl[m_W'(k)+m_W(k)^2\bigr]
\ge a^2u(k).
\tag{25a}
\]

For \(\alpha>0\), let

\[
v_\alpha(k)
=u_-\frac{\sinh(\alpha(\beta-k))}{\sinh(2\alpha\beta)}
+u_+\frac{\sinh(\alpha(\beta+k))}{\sinh(2\alpha\beta)}.
\tag{25b}
\]

It solves \(v_\alpha''=\alpha^2v_\alpha\) with endpoint values \(u_\pm\). The function \(u-v_a\) vanishes at both endpoints and satisfies
\((u-v_a)''-a^2(u-v_a)\ge0\). A positive interior maximum would contradict that inequality. Thus

\[
u(k)\le v_a(k),\qquad -\beta\le k\le\beta.
\tag{25c}
\]

The elementary bound \(|m_W(k)|\le1\) gives \(|p|\le2\beta\). Define

\[
k_*=-\operatorname{artanh}
\bigl(\tanh\beta\,\tanh(p/2)\bigr),
\qquad
C=\sqrt{\cosh^2\beta+\sinh^2(p/2)}.
\tag{25d}
\]

Then \(|k_*|\le\kappa_*<\beta\), so the intermediate model remains admissible. The binary identity \(X^2=1\) gives, pointwise,

\[
\frac12\left(\frac{e^{-\beta X}}{u_-}
+\frac{e^{+\beta X}}{u_+}\right)
=\frac{\cosh(\beta X-p/2)}{\sqrt{u_-u_+}}
=\frac{C\,e^{k_*X}}{\sqrt{u_-u_+}}.
\]

After multiplying by the common diagonal midpoint weight and the two vertical factors, this becomes

\[
\frac12\left(\frac{S_{-\beta}}{u_-}
+\frac{S_{+\beta}}{u_+}\right)
=\frac{C}{\sqrt{u_-u_+}}S_{k_*}.
\tag{25e}
\]

Direct expansion of the two hyperbolic interpolation coefficients gives the exact normalization

\[
\frac{C\,v_1(k_*)}{\sqrt{u_-u_+}}=1.
\tag{25f}
\]

For clarity, \(v_1(k)/\sqrt{u_-u_+}\) equals
\(\cosh(p/2)\cosh k/\cosh\beta+
\sinh(p/2)\sinh k/\sinh\beta\).
The defining relations
\(C\cosh k_*=\cosh\beta\cosh(p/2)\) and
\(C\sinh k_*=-\sinh\beta\sinh(p/2)\)
then reduce (25f) to \(\cosh^2(p/2)-\sinh^2(p/2)=1\).

For \(a>1\), the function \(R_a(x)=\sinh(ax)/\sinh x\) is strictly increasing on \(x>0\). Indeed its logarithmic derivative is
\([ax\coth(ax)-x\coth x]/x>0\), since \(y\coth y\) is strictly increasing. The ratio of either positive coefficient in \(v_a(k_*)\) to the corresponding coefficient in \(v_1(k_*)\) is

\[
\frac{R_a(\beta\pm k_*)}{R_a(2\beta)}
\le
\frac{R_a(\beta+\kappa_*)}{R_a(2\beta)}
=q_*<1.
\tag{25g}
\]

The strict inequality follows from \(\beta+\kappa_*<2\beta\). Since the endpoint weights \(u_\pm\) are positive, (25g) gives \(v_a(k_*)\le q_*v_1(k_*)\). Combining (25c), (25e), and (25f) proves

\[
\left\|
\frac12\left(\frac{S_{-\beta}}{u_-}
+\frac{S_{+\beta}}{u_+}\right)
\right\|
=\frac{C\,u(k_*)}{\sqrt{u_-u_+}}
\le q_*,
\tag{25h}
\]

which is (2a). This argument keeps both actual endpoint pressures. The equal-pressure case has \(k_*=0\) and admits the sharper value \(q\) from (24).

## Canonical passage

The covariance lower bound has a direct full-space meaning. Exhaust \(\mathbb Z^2\) by finite free transverse sets while retaining any fixed critically dominated longitudinally constant transverse coupling field. Signed uniqueness and local convergence apply to the physical one-row and two-row observables. Thus (7), (16), and (17) pass to the canonical state, including

\[
\operatorname{Cov}_{k}(X(\sigma_0),X(\sigma_1))\ge c_1.
\tag{26}
\]

For the actual softened straight-line family, the [canonical susceptibility theorem](../work/softened-pressure-regularity.md), equations (9)–(12), already establishes parameter differentiation and uniform width passage. Its signed comparison bound
\(0\le C_{k,W}(n)\le2K_{\rm IR}^2/n^2\), \(n\ge1\), provides the summable majorant. Under the change of parameter \(k=\beta(2t_{\rm seam}-1)\), that theorem gives

\[
\frac{dm(k)}{dk}
=1-m(k)^2+2\sum_{n\ge1}C_k(n),
\qquad m(0)=0.
\tag{27}
\]

Therefore the canonical version of (22) holds as well. Equivalently, let

\[
F(k)=\lim_{W\uparrow\mathbb Z^2}
\left[\log\Lambda_W(k)-\log\Lambda_W(0)\right]
\]

be the actual canonical pressure difference per row, whose existence and agreement with finite-segment pressure are established by that theorem and the periodic-packet estimate. Then

\[
\boxed{\quad F(k)\ge\log\cosh(ak),\qquad 0\le k\le\beta.\quad}
\tag{28}
\]

In the original line-relative pressure notation \(p(t_{\rm seam})\), with \(p(0)=p(1)=0\), this says

\[
-p(1/2)\ge\log\cosh(a\beta)>\log\cosh\beta.
\tag{29}
\]

The operator inequalities (2a), (4), (24), and (25) remain finite-width statements. Their width-independent constants can be used in exact sharp \(S\)-products, retaining the separate plateau eigenvalue factors when they differ, before passing bounded finite physical insertions to the canonical state. This passage does not construct an infinite-width transfer operator or take a limit of full Perron vectors.

## Scope

The local one-step covariance theorem requires positive common vertical couplings and critically dominated signed transverse couplings. It does not assert the same lower bound when the vertical couplings are signed. The general contraction (2a) allows arbitrary free transverse sets and unequal endpoint pressures. The sharper symmetric constant \(q\) additionally uses the actual compatible unit-shift involution to obtain equal endpoint eigenvalues and \(m_W(0)=0\).

All comparisons concern the original physical row-energy observable. The feature vector in (9) is an algebraic expansion of the actual vertical kernel, not an auxiliary Ising measure. No lower bound on an infinite-width overlap is used.

## Review and consequence

The complete proof, including the unequal-pressure normalization and hyperbolic comparison (25a)–(25h), passed the [independent actual-file review](strict-junction-contraction-review.md) and the research lead's reconstruction. No mathematical correction was required. The [dense kink pressure theorem](dense-kink-pressure.md) applies (2a) to exact noncommuting sharp products and obtains a positive cost per maximal shifted run after retaining the actual plateau pressures.
