# Endpoint confinement and a growing upper bound for the original inverse loss

Unit Ising 3.3.2. Formation author: /root/inverse_loss_frontier,
2026-10-12 UTC. This complete independently reviewed author-v2 uses the exact CP
scalar theorem after its separate complete independent review and actual
author acceptance. Its own [complete report and actual author acceptance](review-endpoint-confinement-and-original-inverse-loss-bound.md) are preserved.
No root adoption or remote publication is presumed.

The result returns to the original Gaussian loss and susceptibility
endpoint measure. A source-weighted inverse-half estimate is first proved
with its true different endpoint weights. A deterministic path estimate
then bounds those weights on the original small-loss event, giving a
genuine small-loss upper bound and a growing upper bound for the original
inverse row. The growth and the remaining critical gap are explicit.

## 1. A source-weighted row has an exact magnetic integral

Fix \(0<\beta<\beta_c\) in the nearest-neighbor cubic model, its zero-field
free state, and its finite susceptibility
\[
G_\beta(x,y)=E_\beta\sigma_x\sigma_y,\qquad
\chi_\beta=\sum_yG_\beta(0,y)<\infty.
\tag{EG1}
\]
Let \(f\ge0\) be a fixed summable source with \(f_0>0\), and put
\[
X_f=\sum_xf_x\sigma_x,\quad
F_0(f)=\sum_yf_yG_\beta(0,y),\quad
M_f(t)=E_{\beta,tf}^{\rm f}\sigma_0\quad(t\ge0).
\]
The field state is the actual bounded tilt of the zero-field free state.
No homogeneous nonsummable source is used in this section.

At endpoint \(y\), take independent original zero-field currents of
sources \(\varnothing,\{0\}\triangle\{y\}\), with their actual source
normalizers. Let \(C=C_0^{12}\) be their complete positive-support union
component. Positive even edge counts remain present. At \(y=0\), the
parity source is empty but the physical root and its component remain.
Define a finite measure on this endpoint/component space by
\[
\mu_{\beta,f}(A)
=\sum_yf_yG_\beta(0,y)
 E_\beta^{\varnothing,\{0\}\triangle\{y\}}
       \mathbf1_A(y,C),
\qquad
\mu_{\beta,f}(1)=F_0(f).
\tag{EG2}
\]
Zero coefficients simply omit their endpoint sectors; the measure is
not a probability. Its density differs from the susceptibility row.

For a deterministic hole use its actual induced free complement and
write
\[
\Delta_{\beta,C}(f)
=E_\beta X_f^2-
 E_{\beta,\mathbb Z^3\setminus C}
        \left(\sum_{x\notin C}f_x\sigma_x\right)^2,\qquad
R_{tf}(C)=\frac{L_{\mathbb Z^3\setminus C}(tf)}
                     {L_{\mathbb Z^3}(tf)}.
\tag{EG3}
\]
Both \(L\)'s are their own zero-field-normalized transforms, with the
same full source restricted only in the numerator. CP's fixed
summable-source theorem gives, for each fixed hole and finite \(t\),
\[
e^{-t^2\Delta_{\beta,C}(f)}
\le R_{tf}(C)^2\le1.
\tag{EG4}
\]
The complete current component is finite almost surely at this fixed
subcritical coupling by EFNR's component theorem.

The finite EFNR covariance identity and its actual component passage give
\[
\mu_{\beta,f}(R_{tf}^2)
=\sum_yf_y\operatorname{Cov}_{\beta,tf}(\sigma_0,\sigma_y)
=M_f'(t).
\tag{EG5}
\]
Here the derivative really has the coefficient \(f_y\); it is not the
unweighted endpoint row. To justify every infinite step, pass the
finite full and hole transforms at fixed \(f,t,C\) by their bounded
summable-source tails. At fixed \(y\), combine these limits with
EFNR's total variation convergence of the complete component sets and
the common bound \(0\le R^2\le1\). Then sum endpoints using the
summable majorant \(f_yG_\beta(0,y)\). The field spin law converges by
the same bounded tilt. Finally \(|X_f|\le\|f\|_1\) permits direct
differentiation of that actual infinite-state bounded tilt and
absolute expansion of its covariance into the displayed weighted sum.
These operations occur at fixed parameters.

Zero-field spin flip gives \(M_f(0)=0\). Finite positive-field GKS,
followed by the fixed-source limit, compares the magnetization to the
independent spin at the root:
\(\tanh(tf_0)\le M_f(t)\le1\). Thus \(M_f(t)\to1\) as \(t\to\infty\).
Integrate EG5 first on a finite interval and then increase its endpoint.
All integrands are nonnegative. The result is
\[
\int_0^\infty\mu_{\beta,f}(R_{tf}^2)\,dt=1.
\tag{EG6}
\]
Every sampled hole contains the positive-source root, so
\(\Delta_{\beta,C}(f)\ge f_0^2>0\). Applying EG4 and positive Tonelli
therefore proves
\[
\boxed{\quad
\mu_{\beta,f}\big(\Delta_{\beta,C}(f)^{-1/2}\big)
\le\frac2{\sqrt\pi}.
\quad}
\tag{EG7}
\]
The coefficient is the elementary positive-half-line Gaussian integral:
\(\int_0^\infty e^{-t^2d}\,dt=\sqrt\pi/(2\sqrt d)\).
No optimality of this numerical coefficient is asserted.

## 2. Original parameters and the exact different weights

Fix real \(R\ge1\) and \(s>0\) with the original admissible coupling
\[
w_R(x)=e^{-|x|^2/(2R^2)},\quad W_R=\sum_xw_R(x),\quad
C_R=E_{\beta_c}^{\rm f}X_{w_R}^2,\quad
\lambda_R=C_R/W_R,\quad
\beta=\beta_R(s)=\beta_c-\frac{s}{6\lambda_R}\in(0,\beta_c).
\tag{EG8}
\]
All following losses, currents and covariances use this same actual
\(\beta\). The variance normalization \(C_R\) remains critical. Write
\[
F_x=\sum_zw_R(z)G_\beta(x,z),\quad
V=E_\beta X_{w_R}^2,\quad
\rho=V/C_R\in(0,1],\quad
r(C)=\Delta_{\beta,C}(w_R)/C_R.
\]
Use the full joint lift of the original measure
\[
\begin{split}
\nu(A)&=\lambda_R^{-1}\sum_yG_\beta(0,y)
 E_\beta^{\varnothing,\{0\}\triangle\{y\}}\mathbf1_A(y,C),\\
D_\chi&=\nu(1)=\chi_\beta/\lambda_R,\qquad
\mathcal J_R(s)=\nu(r^{-1/2}),\\
\nu_w(A)&=\nu(w_R(y)\mathbf1_A(y,C))
         =\lambda_R^{-1}\mu_{\beta,w_R}(A).
\end{split}
\tag{EG9}
\]
For functions of \(C\) alone, \(\nu\) is precisely the original LNR
measure; the endpoint lift changes nothing. In contrast, \(\nu_w\)
has mass \(F_0/\lambda_R\), not \(D_\chi\). No equality of those two
measures is assumed.

EG7 gives the exact weighted estimate
\[
\boxed{\quad
\nu_w(r^{-1/2})
\le\frac2{\sqrt\pi}\frac{\sqrt{C_R}}{\lambda_R}.
\quad}
\tag{EG10}
\]
Since the density \(1/w_R(y)\) is unbounded, EG10 alone does not bound
\(\mathcal J_R(s)\).

There is also a finite-amplitude form. For \(T>0,\eta>0\), put
\[
I(T,\eta)=\int_0^T e^{-u^2\eta}\,du
=\frac{\sqrt\pi}{2\sqrt\eta}\operatorname{erf}(T\sqrt\eta)>0.
\]
On \(r\le\eta\), integration of EG4 with \(t=u/\sqrt{C_R}\) gives
\[
\nu_w(r\le\eta)
\le\frac{\sqrt{C_R}}{\lambda_R}
       \frac{M_{w_R}(T/\sqrt{C_R})}{I(T,\eta)}
\quad(T>0),\qquad
\nu_w(r\le\eta)
\le\frac2{\sqrt\pi}
          \frac{\sqrt{\eta C_R}}{\lambda_R}.
\tag{EG11}
\]
For the first inequality use EG5 integrated only up to
\(T/\sqrt{C_R}\). For the second increase \(T\) to infinity in the
first, using \(M_{w_R}\to1\). This is an additional valid bound,
not an ordering of the finite-\(T\) quotient and its limit.

## 3. Complete component geometry pays the endpoint weight

The deterministic source-touch estimate has a direct proof. For a
nonnegative summable \(f\), let \(f_C=f\mathbf1_C\) and \(f_D=f-f_C\).
With every variance on the full graph unless its complement is
indicated, define \(A_C=\sum_{x\in C}f_x(G_\beta f)_x\).
Entrywise positivity gives \(V(f_C)\le A_C\), and GKS domain comparison
gives \(V(f_D)\ge V_D(f_D)\). Therefore
\[
\begin{split}
\Delta_{\beta,C}(f)
&=V(f)-V(f_D)+V(f_D)-V_D(f_D)\\
&\ge 2A_C-V(f_C)\ge A_C.
\end{split}
\tag{EG12}
\]
This can first be written on a finite graph and then passed by
summability, including a fixed infinite hole. No prediction lower
bound or positive-semidefinite deletion matrix is invoked. No novelty
is claimed for this elementary source-touch mechanism.

The Gaussian has an exact translation estimate. Translation invariance,
\(G_\beta(0,z)=G_\beta(0,-z)\), and absolute convergence give
\[
\begin{split}
F_x
&=w_R(x)\sum_zG_\beta(0,z)w_R(z)
                  \cosh(x\cdot z/R^2)\\
&\ge w_R(x)F_0.
\end{split}
\tag{EG13}
\]
For an integer \(m\ge0\), let
\[
B_m=\{x:\|x\|_\infty\le m\},\qquad
q_m=\frac{3m^2}{2R^2},\qquad
\theta_m=\frac{(m+1)e^{-2q_m}F_0}{C_R}>0.
\tag{EG14}
\]
Every sampled component contains both \(0\) and \(y\). For distinct
source marks, summing source parity over a component forces them into
the same positive component of the sourced current. This also holds in
the actual limiting process: its component is finite almost surely
and has no positive count across its cut. The complete union contains
it. Repeated \(y=0\) is automatic.

If \(y\notin B_m\), a simple nearest-neighbor path in \(C\) from \(0\)
to \(y\) contains at least \(m+1\) distinct vertices inside \(B_m\),
one at each attained supremum distance \(0,\ldots,m\). For each of
those vertices, \(w_R(x)^2\ge e^{-3m^2/R^2}=e^{-2q_m}\).
EG12–EG13 thus give
\[
y\notin B_m\quad\Longrightarrow\quad
\Delta_{\beta,C}(w_R)\ge(m+1)e^{-2q_m}F_0,\qquad
r(C)\ge\theta_m.
\tag{EG15}
\]
In particular \(r<\theta_m\) forces \(y\in B_m\), where
\(w_R(y)\ge e^{-q_m}\). Hence for every nonnegative function \(H(y,C)\)
supported on \(r<\theta_m\),
\[
\boxed{\qquad \nu(H)\le e^{q_m}\nu_w(H).\qquad}
\tag{EG16}
\]
This is an event-specific payment of the endpoint density. It is not
a uniform change of measure, an event-filtered matrix order or a
substitution of the weighted prior for the original one.

## 4. The original small-loss and inverse-moment upper bounds

For every integer \(m\ge0\) and \(0<\eta<\theta_m\), EG11 and EG16 give
\[
\boxed{\quad
\nu(r\le\eta)
\le e^{q_m}\frac{\sqrt{C_R}}{\lambda_R}
       \frac{M_{w_R}(T/\sqrt{C_R})}{I(T,\eta)}
\quad(T>0),\qquad
\nu(r\le\eta)
\le\frac2{\sqrt\pi}e^{q_m}
             \frac{\sqrt{\eta C_R}}{\lambda_R}.
\quad}
\tag{EG17}
\]
The strict \(\eta<\theta_m\) retains any equality atom at the path
threshold. The event and measure are the original full-Gaussian loss
event and original susceptibility row, of mass \(D_\chi\).
For the probability version, divide both sides by \(D_\chi\).

Split the full original inverse moment at this threshold. By EG16 and
EG10, the part \(r<\theta_m\) is at most
\(e^{q_m}(2/\sqrt\pi)\sqrt{C_R}/\lambda_R\). On its complement,
\(r^{-1/2}\le\theta_m^{-1/2}\). The full original row mass gives
\[
\boxed{\quad
\mathcal J_R(s)
\le e^{q_m}\left[
\frac2{\sqrt\pi}\frac{\sqrt{C_R}}{\lambda_R}
+D_\chi\sqrt{\frac{C_R}{(m+1)F_0}}
\right]\qquad(m=0,1,\ldots).
\quad}
\tag{EG18}
\]
This upper-bounds the actual target, not an inverse of a mean or a
homogeneous loss. It also holds if the threshold lies outside the
attainable loss interval: the corresponding split remains valid.

The root term in EG12 separately gives \(r\ge F_0/C_R\), hence
\[
\mathcal J_R(s)\le D_\chi\sqrt{C_R/F_0}.
\tag{EG19}
\]
One can take the minimum of EG19 and the infimum of the right side of
EG18 over integers \(m\). EG19 is the elementary old direct-source
deletion bound, included to keep the comparison honest.

## 5. Explicit scale cost without an assumed susceptibility exponent

Here is a complete Gaussian comparison used only to display the growth.
Fourier transforms are on the torus with normalized Lebesgue measure.
Because \(G_\beta\) is summable and is a covariance,
\(\widehat G_\beta(k)\ge0\). Indeed, covariance quadratic forms of the
complex coefficients \(e^{ik\cdot x}\) on growing cubes, divided by
their volume, are nonnegative; the overlap fraction at each fixed
displacement tends to one, so summable domination gives
\(\widehat G_\beta(k)\) as their limit.

Gaussian periodization gives
\[
\widehat w_R(k)
=(\sqrt{2\pi}R)^3
 \sum_{n\in\mathbb Z^3}e^{-R^2|k+2\pi n|^2/2}>0,\qquad
\widehat w_R(k)\le W_R.
\]
For the identity, the periodized Gaussian has the elementary Gaussian
Fourier integrals as coefficients, and both series converge absolutely.
The upper bound follows by the triangle inequality for the original
absolutely convergent source series. Fourier inversion now yields
\[
V=\int\widehat G_\beta\,\widehat w_R^{\,2}
\le W_R\int\widehat G_\beta\,\widehat w_R
=W_RF_0,\qquad F_0\ge\rho\lambda_R.
\tag{EG20}
\]
Only positivity of the original spin covariance is used, not
positivity of a deletion kernel.

Choose \(m=\lfloor R\rfloor\). Then \(q_m\le3/2\), \(m+1>R\), and
EG18–EG20 prove, for every original admissible real scale,
\[
\boxed{\quad
\mathcal J_R(s)
\le e^{3/2}\left[
\frac2{\sqrt\pi}\frac{W_R}{\sqrt{C_R}}
+D_\chi\sqrt{\frac{W_R}{R\rho}}
\right].
\quad}
\tag{EG21}
\]
The decreasing Gaussian sum-integral comparison gives
\(\sum_{n\in\mathbb Z}e^{-n^2/(2R^2)}\le1+\sqrt{2\pi}R\).
For \(R\ge1\) this implies
\[
\sqrt{\frac{W_R}{R\rho}}
\le(1+\sqrt{2\pi})^{3/2}\frac{R}{\sqrt\rho}.
\tag{EG22}
\]
Thus the second cost is at most linear in \(R\), with the actual
\(D_\chi/\sqrt\rho\) retained. The first cost \(W_R/\sqrt{C_R}\)
is also retained and is not declared bounded.
The periodization formula at \(k=0\) also gives
\(W_R\ge(\sqrt{2\pi}R)^3\), so the two elementary bounds place
\(W_R/R^3\) between explicit positive constants.

The event range satisfies the exact lower estimate
\[
\theta_{\lfloor R\rfloor}
\ge e^{-3}\frac{R\rho}{W_R}.
\tag{EG23}
\]
This displays an explicit guaranteed range of geometric order
\(\rho R^{-2}\), rather than importing a uniform lower bound on
\(\rho\). It does not assert that this is the largest possible range.
The theorem does not control the entire loss distribution at fixed
macroscopic normalized thresholds.

## 6. Direct sources, bounded comparison and the remaining gap

The exact CP input is the complete 21,296-byte / 522-LF main
[clock-positive-integral-scalar-deletion-bound.md](clock-positive-integral-scalar-deletion-bound.md),
Git blob d672225695cf09bb814de8f6e96ecfd10dbc0a0b,
SHA-256 348d1db2ce2f2d7b89e2bc8a03998af8d8b78c45cc0f703500d27983943c6d62.
Its full independent report and actual author reception are bound in
[the CP report and actual acceptance](review-clock-positive-integral-scalar-deletion-bound.md).
The present author formed CP; its independent vote comes from the
separate reviewer. This successor is not another CP review.

The complete EFNR body was actually read and retained at immutable
commit 388e0d5856a451fe6857237ffcade012a7a1a895,
work/exterior-field-normalizer-loss-and-subcritical-response.md,
actual blob 33db3c7b16e49cdc48149081f70bf2f6e1fd7d93,
25,009 bytes / 333 LF. Its finite true-normalizer covariance identity
and fixed-subcritical complete-component total variation are adopted.
The weighted endpoint summation, actual bounded-tilt derivative and
infinite amplitude integral are explicitly proved here. EFNR's
upstream source and sharpness boundaries are retained, not newly
audited through that citation.

The complete LNR body, blob cb700ef91476b08e23c8a2c00dae50aa509c39f6,
12,659 bytes / 197 LF at commit
070dcdf05c3784093e896738009e50a0c6670f56, was actually read.
It supplies the unchanged original \(\beta_R(s),C_R,\lambda_R,\nu,r\)
and inverse target. The complete M, D and HF sources retained in
sources/ were read for the preceding comparison. Their magnetic
upper certificates, vertex factors and raw source increments do not
contain EG7 or the endpoint-confined original inverse estimate EG18.

For bounded comparison, the whole ND formation body was newly read,
all 533 LF, actual local blob ebda5724830f2ff9a7a9cf5c6de972756d302b4c.
Its published 533-LF body was then freshly retrieved at
388e0d5856a451fe6857237ffcade012a7a1a895,
work/source-averaged-component-deletion-loss.md, actual blob
027d0788db1f93ab6521018840646a2b10378eaa,
39,886 bytes, SHA-256
98ecd2d95a9d11cb1bd0be0e3d171823d95c68dfd9deeee0037f0ba8a53c0c67.
The entire byte comparison has only three status/source-link replacements,
each actually read; all mathematics and remaining-gap text is identical
to the just-wholly-read body. Its exact snapshot is
sources/nd-for-endpoint-confinement.md. This history is not labeled
an additional fresh whole canonical display.

ND30–35 already expose the unbounded inverse endpoint weight and a
Hölder lower requirement. EG16 pays that weight only on the event whose
component geometry confines the endpoint; EG18 pays the remaining
sector separately. No ND mean comparison or critical four-source
localization is a proof input. The elementary source-touch/path
mechanism and Gaussian Fourier facts are not claimed as new standalone
theorems. The new deduction combines them with CP's true scalar lower
ratio and the exact weighted magnetic integral at the original law.

The separately formed HU theorem bounds a larger homogeneous loss in
the unchanged row. It is not a premise here and is not substituted for
\(r\). No small-loss-event kernel is declared positive semidefinite.
No numerical graph search, simulation or symbolic mathematical program
was used. Only this author's authorized intake scope was written.

The costs in EG21 are not scale-uniform. This proof does not show
\(\sqrt{\delta_R}\mathcal J_R(s)\to0\) on a hypothetical small-deficit
family, does not control D's joint cardinality/loss remainder and
does not close the original magnetic contradiction. No positive
critical Binder floor, fixed anomalous exponent, unique full-mesh
non-Gaussian continuum field or conformal/OS/clustering package follows.
The original problem remains open; a stronger actual-law estimate
above the path threshold, or a better use of the paid sector, is needed.
