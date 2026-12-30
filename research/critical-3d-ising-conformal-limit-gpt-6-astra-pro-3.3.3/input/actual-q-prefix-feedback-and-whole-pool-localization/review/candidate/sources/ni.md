# Actual non-Gaussian information and source-history variance loss

Unit **Ising 3.3.8**, batch 14. Author: **audit_scale**.
Date: 2026-10-12 UTC. Status: complete author manuscript, pending a
complete nonauthor review. Root assigned the information question and
accepted the reported direction; the derivation below was formed by
audit_scale.

This note proves new finite-scale estimates for the genuine joint Ising
measure. At every fixed positive Gaussian noise covariance, the forward
and reverse relative entropies against the Gaussian with the same
covariance are bounded by the square of an actual positive-envelope
fourth defect. Both have the same explicit fourth-Hermite leading term.
The corresponding nonlinear posterior regression energy and the spatial
relative Fisher information obey the same bound. Their exact signed
pairing gives the physical-scale entropy derivative.

For the original variance-normalized positive Gaussian field probe, the
adopted genuine two-source exploration identity of unit 3.3.10 then
identifies this information, up to its displayed source-hit and collision
errors, with the square of the actual deleted-graph variance loss.
No hypothesis that this loss tends to zero or stays positive is inserted.

These are actual information and response estimates, not a payment of
the original cross-scale Cauchy input. A fixed product-Ising calibration
below has constant covariance and exactly constant relative entropy but
no limiting joint law. It is explicitly outside the original critical
cubic-lattice model. The fixed-power, all-real-mesh, non-Gaussian
OS/Möbius conjunction remains OPEN.

## 1. Exact measures, normalization and statements

Expectation \(E\) initially means the same fixed zero-field Ising state
as in [JI12](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/joint-dilation-information-batch-12.md): in the intended
application it is the prescribed critical free, unit-coupling,
nearest-neighbor state on \(\mathbb Z^3\). The argument also applies to
finite free ferromagnets and their indicated zero-field limits.
The measure does not vary with the physical source parameter.

Let \(m\) be fixed and let
\[
 X_i=\sum_x c_i(x)\sigma_x,\qquad
 Y_h=\sum_x r(x)\sigma_x,\qquad
 |c_i(x)|\le r(x),\quad r\ge0,\quad r\in\ell^1.
 \tag{NI1}
\]
Put
\[
 H=EY_h^2\le H_0,\qquad H_0\ge1,\qquad
 \Delta_h=3H^2-EY_h^4=-\kappa_4(Y_h),\qquad
 d=\min(1,\Delta_h).
 \tag{NI2}
\]
Thus \(0\le\Delta_h\le2H^2\). This is the **absolute** cumulant
defect. It is not divided by \(H^2\). For a variance-one positive
source the frequently used normalized defect is
\(\delta=(3-EX^4)/2\), so \(\Delta_h=2\delta\) when \(Y_h=X\).
An envelope is used only for the proof; the observed field is still
the actual vector \(X\).

Fix a symmetric noise covariance \(D\) with
\[
 0<d_-I\le D\le d_+I,\qquad
 C=E[XX^{\mathsf T}],\qquad
 \Sigma=C+D,\qquad U=X+G_D.
 \tag{NI3}
\]
The independent \(G_D\) is centered Gaussian. Write \(p\) for the
actual density of \(U\), and \(\gamma=\gamma_\Sigma\) for the centered
Gaussian density of covariance \(\Sigma\). In particular
\(0\le C\le mH_0I\) and \(\Sigma\ge d_-I\).
No positive lower eigenvalue of \(C\) is assumed. All constants below
may depend on \(m,H_0,d_-,d_+\); they are uniform over the displayed
noise interval, and need not be uniform as \(d_-\downarrow0\).

Define the two actual relative entropies by
\[
 {\cal E}^+_D(X)=\int p\log(p/\gamma),\qquad
 {\cal E}^-_D(X)=\int\gamma\log(\gamma/p).
 \tag{NI4}
\]
All integrals are over \(\mathbb R^m\) with Lebesgue measure.

**Theorem NI-A: information and its quartic leading term.**
Both integrals in NI4 are finite, and
\[
 0\le {\cal E}^\pm_D(X)\le Kd^2.
 \tag{NI5}
\]
Let \(K^{(4)}_{ijkl}=\operatorname{cum}(X_i,X_j,X_k,X_l)\),
let \(A=\Sigma^{-1}\), and put
\[
 Q_4(C,K^{(4)})
 =\frac1{48}
   \big\|(\Sigma^{-1/2})^{\otimes4}K^{(4)}\big\|_{\rm F}^2.
 \tag{NI6}
\]
For some \(\Delta_0>0\), uniformly when \(0<\Delta_h\le\Delta_0\),
\[
 \big|{\cal E}^\pm_D(X)-Q_4(C,K^{(4)})\big|
       \le K\Delta_h^{5/2}.
 \tag{NI7}
\]
This is an asymptotic in the absolute envelope defect at fixed
dimension, variance bound and positive noise bounds. No small-defect
premise is needed for NI5. The zero-defect formulas have their
continuous interpretation.

For a second fixed finite vector \(W=(W_1,\ldots,W_k)\) of genuine
Ising linear sources dominated by the **same** \(r\), put
\[
 T=E[WX^{\mathsf T}],\quad B=T\Sigma^{-1},\quad
 {\cal P}_D(W\mid X)
 =E\big|E[W\mid U]-BU\big|^2,\quad
 I_D(X)=E\big|\nabla\log(p/\gamma)(U)\big|^2.
 \tag{NI8}
\]
The dimension \(k\) is fixed; constants for \({\cal P}\) may also
depend on it.

**Theorem NI-B: nonlinear prediction and signed scale response.**
Under the preceding common-envelope assumptions,
\[
 {\cal P}_D(W\mid X)\le Kd^2,\qquad I_D(X)\le Kd^2.
 \tag{NI9}
\]
Now suppose \(c_{i,t}\) is locally \(C^1\) into \(\ell^1\), write
\(V_i=\partial_tX_i\), and choose \(r_t\) to dominate both \(X_i\)
and \(V_i\) with the same uniform \(H_0\). No derivative of \(r_t\)
or of \(\Delta_{h,t}\) is assumed. With \(D\) fixed in \(t\),
\[
 \dot C=E[VX^{\mathsf T}+XV^{\mathsf T}],\qquad
 \dot{\cal E}^+_D(X_t)
 =E\!\left[
   \{E[V\mid U]-E[VX^{\mathsf T}]\Sigma^{-1}U\}
        \cdot\nabla\log(p/\gamma)(U)\right],
 \tag{NI10}
\]
and therefore
\[
 |\dot{\cal E}^+_D(X_t)|
 \le \sqrt{{\cal P}_D(V\mid X_t) I_D(X_t)}
 \le Kd_t^2.
 \tag{NI11}
\]
In the small-defect range there is also the pointwise expansion
\[
 \big|\dot{\cal E}^+_D(X_t)-\dot Q_4(C_t,K^{(4)}_t)\big|
       \le K\Delta_{h,t}^{5/2}.
 \tag{NI12}
\]
The derivative of NI6 explicitly retains the actual covariance drift:
\[
 \begin{split}
 \dot Q_4
  ={}&\frac1{24}
       \dot K^{(4)}:A^{\otimes4}:K^{(4)}\\
    &-\frac1{12}
       K^{(4)}:(A\dot C A)\otimes A^{\otimes3}:K^{(4)}.
 \end{split}
 \tag{NI13}
\]
Here each colon denotes contraction over the four matched pairs of
tensor indices. Symmetry of \(K^{(4)}\) makes the four terms obtained
by differentiating one inverse covariance equal. In particular the
second line has not been dropped by calling the result non-Gaussian.

## 2. Paid mixed cumulants, with their order constants

This section recalls the operative part of JI5–JI12 and refines its
remainder by removing the quartic term. For a nonnegative bounded
Ising source \(Y\), weighted Lee–Yang and paired factorization give
\[
 Ee^{zY}=\prod_j(1+\lambda_jz^2),\qquad
 \sum_j\lambda_j=\frac{EY^2}{2},\qquad
 \sum_j\lambda_j^2=\frac{-\kappa_4(Y)}{12},
 \tag{NI14}
\]
and, for \(n\ge2\),
\[
 |\kappa_{2n}(Y)|
 \le\frac{(2n)!}{n}
       \left(\frac{-\kappa_4(Y)}{12}\right)^{n/2}.
 \tag{NI15}
\]
The fixed summable source is bounded. Finite-source and finite-free-box
approximations, followed by deterministic \(\ell^1\) tails, are the
same limiting argument already paid in JI5. No Lee–Yang assertion is
made for a signed source.

For clarity, the signed conversion keeps the full growth budget.
Write a real source \(F\), dominated by \(r\), as \(F_+-F_-\).
For even \(s\), the polynomial
\(\kappa_s(F_++uF_-)\) has degree at most \(s\). On \(0\le u\le1\)
its nonnegative source is dominated by \(r\), so its fourth defect
is at most \(\Delta_h\), by entrywise \(-U_4\ge0\), including
coincident labels. Lagrange interpolation at \(j/s\), evaluated at
\(-1\), costs at most
\[
 \sum_{j=0}^s |L_j(-1)|
 \le \frac{4^s s^s}{s!}\le12^s.
 \tag{NI16}
\]
For \(s\) real sources \(F_1,\ldots,F_s\), each dominated by \(r\),
the polarization identity is
\[
 \operatorname{cum}(F_1,\ldots,F_s)
 =\frac1{2^s s!}
   \sum_{\varepsilon\in\{-1,1\}^s}
       \left(\prod_j\varepsilon_j\right)
       \kappa_s\!\left(\sum_j\varepsilon_jF_j\right).
 \tag{NI17}
\]
The diagonal source here is dominated by \(sr\); its envelope defect
is \(s^4\Delta_h\). Thus the extra factor after \(s!\) is at most
\(s^s/s!\le3^s\). Splitting each complex argument into real and
imaginary parts costs another \(2^s\). With coefficient envelopes
\(|F_j(x)|\le a_jr(x)\), the final bound is
\[
 |\operatorname{cum}(F_1,\ldots,F_{2n})|
 \le 72^{2n}\frac{(2n)!}{n}
       \left(\frac{\Delta_h}{12}\right)^{n/2}
       \prod_j a_j,\qquad n\ge2.
 \tag{NI18}
\]
Every odd cumulant vanishes by spin-flip symmetry. These are
exponential order constants after division by \((2n)!\), not
unspecified fixed-order constants. Also the direct four-point
domination gives \(|K^{(4)}_{ijkl}|\le\Delta_h\).

For \(z\in\mathbb C^m\), put
\[
 b(z)=\sum_i|z_i|,\quad M(z)=Ee^{z\cdot X},\quad
 L_4(z)=\frac1{24}K^{(4)}[z,z,z,z],\quad
 \xi=72^2 b(z)^2\sqrt{\Delta_h/12}.
 \tag{NI19}
\]
On \(\xi<1\), the actual analytic transform has the convergent logarithm
\[
 \log M(z)=\tfrac12z^{\mathsf T}Cz+L_4(z)+R_6(z),
 \qquad
 |R_6(z)|\le \frac{\xi^3}{3(1-\xi)}.
 \tag{NI20}
\]
Indeed NI18 bounds its degree \(2n\) term by \(\xi^n/n\).
The power series agrees with the analytic logarithm near zero.
Its exponential and the entire \(M\) then agree throughout this
connected domain by analytic continuation; no signed zero theorem
has been presumed.

On \(\xi\le1/2\), summing the exponential remainder gives
\[
 \left|M(z)-e^{z^{\mathsf T}Cz/2}(1+L_4(z))\right|
 \le K e^{\operatorname{Re}(z^{\mathsf T}Cz)/2}
       \{\Delta_h^{3/2}b(z)^6+\Delta_h^2b(z)^8\}.
 \tag{NI21}
\]
In detail the full nonquadratic logarithm has modulus at most
\(\xi^2/[2(1-\xi)]\le1/4\), while the quadratic error of its
exponential is bounded by a constant times \(\xi^4\).

For a physical derivative as in NI10, differentiation of an actual
degree \(2n\) cumulant inserts \(V\) in its \(2n\) slots. Hence
\[
 |\partial_t R_6(z)|\le\frac{2\xi^3}{1-\xi},\qquad
 |\dot K^{(4)}_{ijkl}|\le4\Delta_h.
 \tag{NI22}
\]
The second bound follows from direct mixed four-point domination.
Locally bounded source and velocity \(\ell^1\) norms justify
differentiating the cumulants. The original transform derivative is
\(E[(z\cdot V)e^{z\cdot X}]\); its analytic series is the displayed
one, as in JI12. No derivative of the envelope defect is used.
Since \(|\dot C_{ij}|\le2H_0\), differentiating the difference in NI21
and retaining its exact quadratic derivative yields the bound
\[
 \begin{split}
 &\left|\dot M-
   e^{z^{\mathsf T}Cz/2}
   \{\tfrac12z^{\mathsf T}\dot C z(1+L_4)+\dot L_4\}\right|\\
 &\hspace{12mm}\le
 K e^{\operatorname{Re}(z^{\mathsf T}Cz)/2}
  \left\{\Delta_h^{3/2}(b^6+b^8)
                +\Delta_h^2(b^8+b^{10})\right\}.
 \end{split}
 \tag{NI23}
\]
This follows by the product rule, NI21, and
\(|\partial_t(\log M-\tfrac12z^{\mathsf T}Cz)|\le
2\xi^2/(1-\xi)\). These derivative estimates are needed for NI12,
not for the fixed-scale entropy theorem.

## 3. Global tails and an arbitrary fixed logarithmic window

The global estimates come before integrating any local expansion.
Positive-source Wick domination and coefficient envelopes give
\[
 Ee^{\theta\cdot X}\le
 \exp\!\left\{\tfrac{H_0}{2}
                   \Big(\sum_i|\theta_i|\Big)^2\right\},
 \qquad \theta\in\mathbb R^m.
 \tag{NI24}
\]
The same statement holds for the combined source / target or
source / velocity vector, with its fixed dimension. All of its
fixed moments are uniformly bounded. With
\(S=m(H_0+d_+)\), coordinate tails imply
\[
 P(|U|>R),\ P_\gamma(|U|>R)
       \le 2m e^{-R^2/(2S)}.
 \tag{NI25}
\]
Consequently every fixed polynomial moment on that tail is at most
a constant times \(e^{-R^2/(4S)}\), by Cauchy–Schwarz and the
uniform moments. Mixed moments involving \(W,V,G_D\) have the same
tail payment when the event is \(\{|U|>R\}\).

The actual density is globally bounded above by
\((2\pi)^{-m/2}(\det D)^{-1/2}\). Since \(EX=0\), Jensen also gives
\[
 \begin{split}
 p(y)
 &=\gamma_D(y)
   E\exp\{y^{\mathsf T}D^{-1}X-\tfrac12X^{\mathsf T}D^{-1}X\}\\
 &\ge \gamma_D(y)\exp\{-\tfrac12\operatorname{tr}(D^{-1}C)\}.
 \end{split}
 \tag{NI26}
\]
Together with the upper and lower eigenvalue bounds on \(\Sigma\),
these two density bounds prove the uniform global inequality
\[
 |\log(p(y)/\gamma(y))|\le K(1+|y|^2).
 \tag{NI27}
\]
This is a bound on the logarithm, not on the density ratio.

Use the pointwise nonnegative divergence integrands
\[
 F_+=p\log(p/\gamma)-p+\gamma,\qquad
 F_-=\gamma\log(\gamma/p)-\gamma+p.
 \tag{NI28}
\]
Both are at most \(K(p+\gamma)(1+|y|^2)\) by NI27.
Therefore they are integrable, their integrals equal NI4, and
\[
 \int_{|y|>R}(F_++F_-)\,dy\le K e^{-R^2/(4S)}.
 \tag{NI29}
\]
This is the required global weighted tail control. An ordinary
sub-Gaussian tail by itself would not justify this conclusion without
the logarithmic bound NI27.

For the central expansion fix **any** finite constant \(K_0>0\) and set,
when \(0<\Delta_h<1\),
\[
 R_\Delta^2=K_0\log(e/\Delta_h),\qquad
 U_\Delta=\Delta_h^{-1/8}.
 \tag{NI30}
\]
The following bounds hold on \(|y|\le R_\Delta\), for sufficiently
small \(\Delta_h\) depending on \(K_0\):
\[
 \frac{p(y)}{\gamma(y)}
       =1+P_4(y)+e_\Delta(y),\qquad
 P_4(y)=\frac1{24\gamma(y)}
        \sum_{i,j,k,l}K^{(4)}_{ijkl}
                     \partial_i\partial_j\partial_k\partial_l\gamma(y),
 \tag{NI31}
\]
\[
 |P_4(y)|\le K\Delta_h(1+|y|^4),\qquad
 |e_\Delta(y)|\le K\Delta_h^{3/2}(1+|y|^8),\qquad
 \tfrac12\le p(y)/\gamma(y)\le\tfrac32.
 \tag{NI32}
\]
The constants may depend on \(K_0\), but do not depend on the scale
or on a time interval.

Here is the complete inversion argument for NI31–NI32. Shift the
inverse Laplace contour to \(z=\eta+iu\), where
\(\eta=\Sigma^{-1}y\). The exact formula is
\[
 p(y)=(2\pi)^{-m}e^{-\eta\cdot y}
       \int_{\mathbb R^m} e^{-iu\cdot y}
            e^{z^{\mathsf T}Dz/2}M(z)\,du.
 \tag{NI33}
\]
Indeed \(M\) is entire at every fixed summable source, and
\(|M(\eta+iu)|\le \exp(mH_0|\eta|^2/2)\) by NI24.
The fixed noise supplies \(e^{-d_-|u|^2/2}\).
Shifting one coordinate at a time in rectangles is legitimate:
on their side faces the real parts range over a fixed compact
rectangle and this Gaussian imaginary decay removes the boundary
integrals. The same argument works for a numerator with one \(W\)
insertion, and for the derivative with one \(z\cdot V\) insertion,
using Cauchy–Schwarz and NI24; their respective bounds are
\(K e^{mH_0|\eta|^2}\) and
\(K|z|e^{mH_0|\eta|^2}\).

When \(|u|\le U_\Delta\) and \(|y|\le R_\Delta\), NI19 gives
\(\xi\le K\sqrt{\Delta_h}(|\eta|+U_\Delta)^2\to0\), uniformly.
Thus NI21 applies. The matched quadratic exponents combine exactly:
\[
 -z\cdot y+\tfrac12z^{\mathsf T}\Sigma z
       =-\tfrac12y^{\mathsf T}\Sigma^{-1}y
          -\tfrac12u^{\mathsf T}\Sigma u.
 \tag{NI34}
\]
The constant and quartic terms inverted over all \(u\) are precisely
\(\gamma\) and \(\gamma P_4\). The fourth derivative has positive
sign; each inverse \(z_i\) gives \(-\partial_i\).
Integrating NI21 against the right-side Gaussian in NI34, and
dividing by \(\gamma\), gives
\(K\Delta_h^{3/2}(1+|\eta|^8)\) for \(\Delta_h\le1\).

The discarded region \(|u|>U_\Delta\), for the true transform and
the two Gaussian-polynomial comparison terms, divided by \(\gamma\),
is at most a polynomial in \(|\eta|,U_\Delta\) times
\[
 K\exp\{K|\eta|^2-cU_\Delta^2\}.
 \tag{NI35}
\]
On NI30 this is smaller than every prescribed power of \(\Delta_h\).
This remains true for arbitrarily large **fixed** \(K_0\), because
\(U_\Delta^2=\Delta_h^{-1/4}\) dominates \(\log(e/\Delta_h)\).
It pays the omitted high-frequency error without a small-noise
assumption. Since \(|\eta|\le d_-^{-1}|y|\), NI31–NI32 follow.
The bounds on \(P_4\) and \(e_\Delta\) tend uniformly to zero on this
window, which proves the last assertion of NI32.

For NI12 there are two additional central bounds:
\[
 |\dot P_4(y)|\le K\Delta_h(1+|y|^6),\qquad
 |\partial_t e_\Delta(y)|
       \le K\Delta_h^{3/2}(1+|y|^{12}).
 \tag{NI36}
\]
These mean derivatives of the exact functions in NI31 at the
considered time, not derivatives of the right-side bounds.
For the first use NI22 and the explicit Gaussian derivative with
\(\dot C\). For the second invert NI23 as above. During this
differentiation keep the chosen contour shift \(\eta\) fixed at its
value at the time being estimated; NI33 is valid at that fixed
shift for all nearby times. This gives
\[
 |\dot p-\partial_t\{\gamma(1+P_4)\}|
       \le K\gamma\Delta_h^{3/2}(1+|y|^{10}).
 \]
Dividing by \(\gamma\) and subtracting
\((\dot\gamma/\gamma)e_\Delta\) proves NI36 with the displayed
harmless larger polynomial degree. No moving cutoff, \(R_\Delta\),
or envelope defect was differentiated.

## 4. Integrating the expansion and paying the exact coefficient

Choose \(K_0\ge128S\) once in NI30. All bounds just proved remain
valid for this fixed choice. In particular NI29 makes the outside
divergence integrals \(O(\Delta_h^{32})\). If
\(r=p/\gamma-1=P_4+e_\Delta\), then on the central window
\[
 F_+/\gamma=(1+r)\log(1+r)-r
               =\tfrac12r^2+O(|r|^3),\qquad
 F_-/\gamma=-\log(1+r)+r
               =\tfrac12r^2+O(|r|^3).
 \tag{NI37}
\]
The constants are uniform on \(|r|\le1/2\). NI32 and Gaussian
polynomial moments show that the integrated difference between
either expression and \(\tfrac12 P_4^2\) is at most
\[
 K\{\Delta_h^{5/2}+\Delta_h^3\}.
 \]
The first power is the cross term \(P_4e_\Delta\); the square
remainder and the cubic Taylor term are smaller. Extending
\(\int\gamma P_4^2\) to all space changes it by
\(O(\Delta_h^2 e^{-R_\Delta^2/(4S)})\), again by the uniform
Gaussian polynomial moments.

For completeness the tensor normalization can be checked without
any convention about unordered indices. In whitened coordinates
\(w=\Sigma^{-1/2}y\), let
\(\widetilde K=(\Sigma^{-1/2})^{\otimes4}K^{(4)}\).
The Gaussian generating function
\(\exp(z\cdot w-|z|^2/2)\) defines the ordinary multivariate
Hermite tensors. Orthogonality of different orders and the \(4!\)
pairings within order four give, for every symmetric tensor
\(\widetilde K\),
\[
 \int\gamma P_4^2
    =\frac{4!}{(4!)^2}\|\widetilde K\|_{\rm F}^2
    =\frac1{24}\|\widetilde K\|_{\rm F}^2.
 \tag{NI38}
\]
One can obtain this directly by integrating the product of two
generating functions, which yields \(e^{z\cdot z'}\), and
differentiating four times in each vector. The contraction sums
over all ordered indices in NI31, so there is no missing diagonal
or multiplicity factor. The factor \(1/2\) in NI37 proves NI7.

The same estimates give NI5 when the defect is sufficiently small.
For the remaining compact range \(\Delta_h\ge\Delta_0\), NI27,
NI28 and uniform second moments give a constant bound on both
entropies; increasing \(K\) pays \(d^2\).
At zero defect the mixed bounds NI18 annihilate every higher
cumulant and give the Gaussian convolution identity, equivalently
the continuous zero-defect interpretation. This completes NI-A.

Nothing in this proof asserts
\(\int(p/\gamma-1)^2\gamma<\infty\) globally for arbitrary signed
joint sources at small noise. The central density expansion and
the global logarithmic tail estimate have distinct functions.

## 5. Nonlinear posterior regression is also paid in the true law

For one target \(W_j\), set
\[
 n_j(y)=E[W_j\gamma_D(y-X)],\qquad T_j=E[W_jX^{\mathsf T}].
 \]
The logarithmic derivative of the actual joint transform in the
\(W_j\) direction is, in the same region \(\xi<1\),
\[
 \frac{E[W_j e^{z\cdot X}]}{M(z)}
   =T_jz+
      \sum_{n\ge2}
       \frac{\operatorname{cum}(W_j,z\cdot X,\ldots,z\cdot X)}
            {(2n-1)!}.
 \tag{NI39}
\]
There are \(2n-1\) copies of \(z\cdot X\).
NI18 bounds the displayed sum by
\(2\xi^2/[b(z)(1-\xi)]\), interpreted as zero at \(z=0\).
It is at most \(K\Delta_h b(z)^3\) on \(\xi\le1/2\).
Combining this with NI20 and \(|T_jz|\le Kb(z)\) gives
\[
 |E[W_j e^{z\cdot X}]-T_jz e^{z^{\mathsf T}Cz/2}|
 \le K e^{\operatorname{Re}(z^{\mathsf T}Cz)/2}
          \Delta_h(b(z)^3+b(z)^5).
 \tag{NI40}
\]
The series and its identity follow either by the actual analytic
logarithm of the combined \((X,W_j)\) transform near zero and
continuation, or by differentiating that locally convergent series.
Only the mixed cumulant estimate is used for the signed insertion.

Inverting NI40 on the same contour proves, on NI30,
\[
 |n_j(y)-(T_j\Sigma^{-1}y)\gamma(y)|
       \le K\Delta_h(1+|y|^5)\gamma(y).
 \tag{NI41}
\]
Indeed the inverse of \(T_jz\) is \(-T_j\nabla\gamma
 =(T_j\Sigma^{-1}y)\gamma\). The numerator's global
Cauchy–Schwarz bound stated after NI33 pays the same
superpolynomial Fourier tail NI35. Combining NI41 with NI32,
and writing \(B=T\Sigma^{-1}\), gives
\[
 |n(y)-By\,p(y)|\le
        K\Delta_h(1+|y|^9)\gamma(y)
 \quad (|y|\le R_\Delta).
 \tag{NI42}
\]
Therefore the central integral of
\(|n-Byp|^2/p\) is at most \(K\Delta_h^2\).

The outside integral uses the actual posterior and its common
denominator \(p\), with no replacement by \(\gamma\). Jensen gives
\[
 \begin{split}
 &E\!\left[|E[W\mid U]-BU|^2;\ |U|>R\right]\\
 &\quad\le
 2E[|W|^2;\ |U|>R]+2\|B\|_{\rm op}^2
                                      E[|U|^2;\ |U|>R]\\
 &\quad\le K e^{-R^2/(4S)}.
 \end{split}
 \tag{NI43}
\]
Here \(\|B\|\) is bounded using the source covariance and \(D>0\);
no inverse of \(C\) occurs. The mixed fourth moment needed in
the first term follows from NI24. Choose the same \(K_0\) as
in section 4. This proves \({\cal P}_D(W\mid X)\le K\Delta_h^2\)
for small defect. Without smallness,
\({\cal P}\le K\) follows from the same Jensen inequality without
the tail event, so the remaining \(d^2\) range is covered.

The exact spatial relative score is
\[
 \nabla\log(p/\gamma)(U)
    =D^{-1}\{E[X\mid U]-C\Sigma^{-1}U\}.
 \tag{NI44}
\]
This follows by differentiating the Gaussian kernel and using
\(D^{-1}C\Sigma^{-1}=D^{-1}-\Sigma^{-1}\).
It remains valid when \(C\) is singular or does not commute with
\(D\). Apply the result just proved with \(W=X\), then multiply
by the fixed \(D^{-1}\), to obtain NI9 in full.

The regression term subtracted here is specifically the Gaussian
linear conditional mean. For a jointly Gaussian \((X,W)\) it is
exact, even when \(C\) is singular, because the noisy covariance
\(\Sigma\) is invertible. Ordinary prediction energy generally
does not vanish in that case. No converse about Gaussianity is
claimed for an arbitrary single target \(W\).

## 6. Physical derivative, covariance cancellation and its leading term

Let \(\ell=\log(p/\gamma)\),
\(a=\partial_t\log p\), and \(g=\partial_t\log\gamma\).
Kernel differentiation gives
\[
 a(U)=E[V^{\mathsf T}D^{-1}(U-X)\mid U],\qquad
 g(y)=\tfrac12y^{\mathsf T}A\dot C A y
                       -\tfrac12\operatorname{tr}(A\dot C).
 \tag{NI45}
\]
The dot-\(C\) term is the complete moving-Gaussian covariance score.
The actual first and second moments match those of \(\gamma\),
and consequently \(E_p g=0\). Since \(\int\dot p=0\),
\[
 \dot{\cal E}^+=\int \dot p\,\ell.
 \tag{NI46}
\]
This cancellation uses moment matching. It is not a premise that
the covariance is constant.

All differentiations under the integral are justified locally:
the coefficient maps are \(C^1\) into \(\ell^1\), so \(X,V\)
are uniformly bounded over configurations on each compact
parameter interval. Gaussian kernel derivatives then have an
integrable local envelope. For the uniform bounds used here,
NI27 and Cauchy–Schwarz give
\[
 \int_{|y|>R}p|a||\ell|\,dy
 \le K E[|V|\,|G_D|(1+|U|^2);\ |U|>R]
 \le K e^{-R^2/(4S)}.
 \tag{NI47}
\]
The first constant absorbs \(D^{-1}\). All higher moments needed
in this Cauchy–Schwarz estimate are provided by NI24 and the
independent noise. Thus the later uniform error estimates do not
depend on the configurationwise \(\ell^1\) bound.

Writing \(n_V(y)=E[V\gamma_D(y-X)]\), the exact continuity identity
is \(\dot p=-\nabla\cdot n_V\). Integrating it against \(\ell\)
in NI46 gives \(E[E[V\mid U]\cdot\nabla\ell(U)]\).
To justify integration by parts first use a smooth radius-\(R\)
cutoff. The boundary term tends to zero by NI27, moments of
\(V\), and NI25; the other term is integrable by NI9 or the
kernel score formula. Finally
\[
 E[U_i\,\partial_j\ell(U)]
   =\int y_i\partial_jp(y)\,dy
        +E[U_i(AU)_j]
   =-\delta_{ij}+\delta_{ij}=0.
 \tag{NI48}
\]
Therefore any fixed linear vector \(BU\), in particular the one
in NI10, pairs to zero with \(\nabla\ell\). This proves NI10.
Cauchy–Schwarz and NI9 prove NI11. No sign of this derivative
or physical-scale monotonicity is asserted.

It remains to justify differentiating the sharp leading term.
At the fixed time under consideration split the derivative integrand
using the spatial set in NI30 chosen at that time. This is an
estimate of a derivative already justified by NI46, not a
differentiation of that set. On the central region write
\(r=P_4+e_\Delta\) and
\(f(r)=(1+r)\log(1+r)-r\). Then
\[
 \partial_tF_+=
   \gamma\{g f(r)+f'(r)\dot r\}
   =\gamma\{\tfrac12gP_4^2+P_4\dot P_4\}
            +\gamma\,O(\Delta_h^{5/2}(1+|y|^M))
 \tag{NI49}
\]
for a fixed finite integer \(M\). The first equality is exact.
The second follows from NI32, NI36,
\(f(r)=r^2/2+O(r^3)\) and \(f'(r)=r+O(r^2)\).
Gaussian polynomial moments bound the integrated error by
\(K\Delta_h^{5/2}\).

Globally, direct differentiation of NI28 gives
\[
 \partial_tF_+=p a\ell+(\gamma-p)g.
 \tag{NI50}
\]
NI47 and the quadratic bound on \(g\) pay its outside integral
by \(K e^{-R_\Delta^2/(4S)}\).
The outside part of
\(\gamma(gP_4^2/2+P_4\dot P_4)\) is bounded in the same way
with an additional \(\Delta_h^2\).
Thus integrating NI49 and using NI38 proves
\(\dot{\cal E}^+=\partial_t(\tfrac12\int\gamma P_4^2)
 +O(\Delta_h^{5/2})=\dot Q_4+O(\Delta_h^{5/2})\).
Since \(\dot A=-A\dot C A\), differentiating NI6 gives NI13.
This proves NI12, completing NI-B. A corresponding reverse-entropy
derivative is not asserted by this argument; NI7 for its value
does not on its own justify differentiating a uniform remainder.

## 7. A positive observed source gives a quantitative converse

Let an observed coordinate be a genuinely nonnegative source \(Y\),
of variance \(H_Y>0\) and absolute defect
\(\Delta_Y=3H_Y^2-EY^4\). Let its marginal added-noise variance
be \(v>0\). Set \(Z=Y/\sqrt{H_Y}\),
\(\delta_Y=\Delta_Y/(2H_Y^2)\in[0,1]\), and
\(s=(1+v/H_Y)^{-1/2}\le1\).
In the product NI14 for \(Z\), every paired coefficient is at most
\(1/2\), and \(\sum_j\lambda_j^2=\delta_Y/6\).
Thus all factors \(1-\lambda_js^2\) are positive and
\[
 Ee^{isZ}
 =e^{-s^2/2}
  \exp\!\left\{\sum_j
       [\log(1-\lambda_js^2)+\lambda_js^2]\right\}
 \le e^{-s^2/2}e^{-\delta_Ys^4/12}.
 \tag{NI51}
\]
The identity also has the same form if written with an explicit
nonnegative Gaussian factor in a limiting Lee–Yang product; it
cancels in this ratio. Only the positive scalar \(Y\) is used.

For the standardized noisy variable
\(\widehat U=(Y+G_v)/\sqrt{H_Y+v}\), comparison with a standard
Gaussian \(G\) consequently gives
\[
 E\cos G-E\cos\widehat U
 \ge e^{-1/2}
        \{1-e^{-\Delta_Y/[24(H_Y+v)^2]}\}
 \ge \frac{e^{-1/2}\Delta_Y}{48(H_Y+v)^2}.
 \tag{NI52}
\]
The last step uses \(\Delta_Y\le2H_Y^2\) and
\(1-e^{-x}\ge x/2\) for \(0\le x\le1/12\).
For total variation defined as half the \(L^1\) distance, the
bounded cosine gap is at most twice total variation. Pinsker,
in either direction of KL, then gives
\[
 D_{\rm KL}(p_{Y,v}\Vert\gamma_{H_Y+v}),\
 D_{\rm KL}(\gamma_{H_Y+v}\Vert p_{Y,v})
 \ \ge\ \frac{e^{-1}\Delta_Y^2}{4608(H_Y+v)^4}.
 \tag{NI53}
\]
The zero-variance case is trivial. No lower bound on \(H_Y\)
is required for this absolute-defect statement.
Projection of the joint observation onto this coordinate and
the usual KL data processing inequality give the same lower
bound for either joint entropy in NI4. If \(Y=Y_h\) is itself
an observed coordinate, NI5 and NI53 show that both entropies
are comparable to \(\Delta_h^2\), with the allowed fixed
constants. If the positive envelope is unobserved, NI53
does not replace its defect by that of some smaller probe.

For the variance-one scalar case, NI7 and NI53 become
\[
 \begin{split}
 &c_v\delta^2\le {\cal E}^\pm_v(X)\le C_v\delta^2,\qquad
   c_v=\frac{e^{-1}}{1152(1+v)^4},\\
 &{\cal E}^\pm_v(X)
     =\frac{\delta^2}{12(1+v)^4}+O_v(\delta^{5/2})
       \quad(\delta\downarrow0).
 \end{split}
 \tag{NI54}
\]
This lower bound is not obtained by assuming a density expansion
in the tails.

## 8. Genuine source-history loss in the original Gaussian normalization

This consequence combines NI54 with a separately attributed
original-model theorem; it is not a new construction of a source
exploration. Fix every real \(N\ge4\), let \(a=N^{-1}\), and set
\[
 \phi(u)=e^{-|u|^2},\qquad
 A_N^2=E\!\left(\sum_x\phi(x/N)\sigma_x\right)^2,\qquad
 X_N=A_N^{-1}\sum_x\phi(x/N)\sigma_x,\qquad
 b_a=A_N^{-1},\quad q_a=\frac{a^3}{b_a}=\frac{A_N}{N^3}.
 \tag{NI55}
\]
These are the same critical state and Gaussian variance normalization
as in this unit's preceding batches. In particular \(EX_N^2=1\).
For the positive bump hypothesis M0 in SP, take
\(\rho=e^{12}\phi\). It is at least one on \([-2,2]^3\), and
its variance in NI55 is exactly \(e^{24}\) on every such mesh.
Thus that M0 hypothesis is paid in this normalization.
It does not assert M0 for an unproved fixed anomalous power.

The existing [batch-13 HC8–HC11](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/homogeneous-cooling-window-batch-13.md)
gives \(A_N^2\asymp N^3\chi_{\lfloor N\rfloor}\). Its inherited
infrared bound also gives \(\chi_{\lfloor N\rfloor}\le CN^2\);
equivalently one may insert HC8 directly into
\(g_c(k)\le C|k|^{-2}\) to obtain \(A_N^2\le CN^5\).
Consequently
\[
 q_a^2\le C N^{-1},\qquad a^3=N^{-3}.
 \tag{NI56}
\]
Only this upper bound is needed below; no susceptibility power
asymptotic or derivative of its integer cutoff is used.

We adopt SP21 of unit 3.3.10 at the fixed commit
63a39a234d604e289221b6c7de66893e6e23f8b2, with its exact SP1–SP20
construction and fixed-source free completion. Let
\(\pi_{x\to y}\) be its rooted genuine two-source terminal
high-temperature history law, with a fixed neighbor order.
The diagonal pair has empty history. The positive probability
measure used here is exactly
\[
 \nu_N(x,y,h)
  = A_N^{-2}\phi(x/N)\phi(y/N)G_c(x-y)\,
                                      \pi_{x\to y}(h).
 \tag{NI57}
\]
Its mass is one by NI55. The queried set \(K_h\) contains every
zero query as well as the odd trail; it is finite almost surely
under each fixed-source law and hence under this fixed-\(N\)
countable mixture. Let
\[
 C_{N,K}=E_{\mu_c^{K}}X_N^2,\qquad
 L_N=E_{\nu_N}[1-C_{N,K_h}].
 \tag{NI58}
\]
Here \(\mu_c^K\) is the actual zero-field free Ising state with
precisely the bonds in \(K\) deleted and the other couplings
unchanged. Positive-source pair monotonicity gives
\(0\le C_{N,K}\le1\), hence \(0\le L_N\le1\).
This law is not an original-spin posterior. The smoothed density
to be compared remains the original \(X_N+\sqrt vG\) law,
not a mixture of the deleted spin laws.

SP21, including the collision convention, yields
\[
 3-EX_N^4=3L_N+\epsilon_N,\qquad
 0\le\epsilon_N\le C(q_a^2+a^3).
 \tag{NI59}
\]
The two error terms have distinct origins: the integrated
wrong-first-hit / source-visit correction costs \(q_a^2\);
repeated physical source labels cost \(a^3\).
Their sign and every queried-edge deletion are retained.
SP's fixed-source completion is first used before the absolutely
summable source mixture at each fixed mesh. No moving-source
uniform lifetime or finite mean lifetime is assumed here.

Combining NI54 and NI59 proves the actual information comparison
\[
 \boxed{\quad
 c_v L_N^2
 \le {\cal E}^\pm_v(X_N)
 \le C_v(L_N+q_a^2+a^3)^2
 \le C_v L_N^2+C_vN^{-2}.
 \quad}
 \tag{NI60}
\]
The constants depend on the fixed Gaussian source and noise,
but not on real \(N\ge4\). The first two inequalities preserve
the SP remainder before the last own-normalization specialization.
When \(3L_N+\epsilon_N\) is small, the sharper version is
\[
 {\cal E}^\pm_v(X_N)
  =\frac{(3L_N+\epsilon_N)^2}{48(1+v)^4}
     +O_v\big((3L_N+\epsilon_N)^{5/2}\big).
 \tag{NI61}
\]
This is a quantitative identification of genuine non-Gaussian
information with genuine source-history variance loss, conditional
only on the explicitly adopted proved SP identity and the
normalization hypotheses paid above. It neither proves a positive
liminf nor convergence of \(L_N\), and does not differentiate
the terminal history law in physical scale. Large query counts
alone would not give a lower variance loss.

## 9. Complete finite Schwartz vectors and the remaining scale gap

For any fixed finite real Schwartz list \(f_1,\ldots,f_m\), the
original normalized physical fields and their velocities are
\[
 X_{i,t}=A_N^{-1}\sum_x f_i(x/N)\sigma_x,\qquad
 V_{i,t}=A_N^{-1}\sum_x
       [-u\cdot\nabla f_i(u)-k_t f_i(u)]_{u=x/N}\sigma_x,
 \quad N=e^t\ge2,\quad k_t=\partial_t\log A_N.
 \tag{NI62}
\]
The already proved JI30–JI31 tile estimate gives
\[
 A_N^{-1}\left\|\sum_x h(x/N)\sigma_x\right\|_2
 \le C_s\sup_u(1+|u|)^s|h(u)|,\quad s>3,\qquad |k_t|\le C.
 \tag{NI63}
\]
Choose once a sufficiently large
\(h(u)=M(1+|u|^2)^{-p/2}\), \(p>s>3\), dominating every
profile in NI62. Then \(r_t(x)=h(x/N)/A_N\) meets NI1–NI2,
including the velocity domination, with one finite \(H_0\).
All coefficients are locally \(C^1\) into \(\ell^1\).
Thus NI5–NI13 apply to these true finite Schwartz joint laws
along **every real** \(t\ge\log2\), with their full actual covariance.
The number and profiles of the probes and \(D\) stay fixed.
No cutoff is differentiated and no source is replaced by
the envelope field in the conclusion.

What is paid is an upper bound on an actual signed scalar entropy
response, an actual nonlinear posterior energy, and an actual
spatial relative Fisher information. When \(\Delta_{h,t}\) stays
of order one, NI11 does not supply integrable physical variation.
Even an integrable derivative of this scalar entropy would not
determine the whole joint law. The following exact calibration
isolates that latter obstruction.

Take the zero-coupling \(J=0\) product Ising state on
\(\mathbb Z^3\), and use two independent spins:
\[
 X_t=O_{\theta(t)}(\sigma_0,\sigma_{e_1})^{\mathsf T},\qquad
 \theta(t)=\log(t+e),\quad t\ge0,\qquad D=vI_2,
 \tag{NI64}
\]
where \(O_\theta\) is the ordinary two-dimensional rotation.
All source and velocity coefficients are dominated by
\(r(0)=r(e_1)=1\), with \(H=2\) and \(\Delta_h=4\).
One has \(C_t=I_2\) exactly. The smoothed law is a rotation of
the same Gaussian mixture, while
\(\gamma_{C_t+D}=\gamma_{(1+v)I_2}\) is rotation invariant.
Change of variables therefore proves
\[
 {\cal E}^\pm_v(X_t)={\cal E}^\pm_v(X_0),\qquad
 \dot{\cal E}^+_v(X_t)=0
 \quad\hbox{for all }t.
 \tag{NI65}
\]
Both entropies are finite and positive: the mixture is not
Gaussian, as its nonzero fourth cumulant already shows.
Nevertheless
\[
 E[X_{1,t}^4]=1+\sin^2(2\theta(t))
 \tag{NI66}
\]
has distinct subsequential values one and two. The sources are
bounded, so convergence in law would force convergence of this
fourth moment. The joint laws consequently have no limit.
Their physical Fisher information is even bounded by
\(E|V_t|^2/v=2/[v(t+e)^2]\), whose integral is finite,
by the exact noisy score and conditional Jensen.

This is a method-range certificate in a genuine fixed Ising
product law. It is not a counterexample to the original critical
unit-coupling cubic lattice or to its natural dilation path.
It shows why constant covariance and scalar information,
or finite information energy, cannot replace a joint Cauchy
mechanism. The original native / signed response input, the
fixed pure-power normalization, a persistent non-Gaussian
witness and full conformal covariance remain separate.

## 10. Source scope, formation and review boundary

The read-only intake is
[read-only-audit-scale-batch-14.md](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/msg/read-only-audit-scale-batch-14.md).
The proof record and eventual author acceptance are in
[information-attempt-batch-14.md](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/msg/information-attempt-batch-14.md).
The following are operative sources, not a ranking of units.

| Source | Fixed identity and actual scope |
| --- | --- |
| Root guide AGENTS.md | Git blob 0f0b092d419aeb62b1cccce22a8c66929b38e05a, read completely at the fixed batch main; AGENTS2 not read |
| Owned JI12, [joint-dilation-information-batch-12.md](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/joint-dilation-information-batch-12.md) | SHA256 bd1beb460264f2902426ffe22c7b46d151efd37c017c20e7248f8fa8efb7cc2c; complete main authored / read in batch 12, its designated review read and accepted then; complete main reread in batch 14. Reuse JI5–JI12 and JI30–JI31, not a new ancestor vote |
| Owned HC13, [homogeneous-cooling-window-batch-13.md](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/homogeneous-cooling-window-batch-13.md) | SHA256 aeabe18965a2e31c78027d09955258f01142e27af860d53f67d7945e14ced9df; this author supplied its complete independent batch-13 review. HC8–HC12 freshly reread here; only the original Gaussian variance / infrared upper bound is needed for NI56, not the adopted higher-Wick increment |
| Peer SP, [source-pair-response.md](https://github.com/TheorySwampland/ising-model/blob/63a39a234d604e289221b6c7de66893e6e23f8b2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/source-pair-response.md) | Current Git blob eb56daf5ed8006712e83bbf71421c4c724e27535; complete 677-LF current main freshly read. Adopt SP21 with its actual SP1–SP20 first-hit / all-query construction, M0 and fixed-source completion scope |
| Peer complete SP review, [source-pair-response-review.md](https://github.com/TheorySwampland/ising-model/blob/63a39a234d604e289221b6c7de66893e6e23f8b2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/source-pair-response-review.md) | Git blob e2d647a73b325e4c644873a479074b35169c437a; complete 652-LF review freshly read. Its reviewed mathematical v2 blob is 31115b646c277af373b0a21b8661fbba18bab369; current main records subsequent status metadata. This reading is adoption / integration, not a new independent SP or ancestor vote |
| SP ancestor boundary | Its EX finite parity experiment, HC fixed-source completion, HS visited-set switching and DS/WM positive envelope bounds are explicitly adopted through the complete SP main and designated review. No fresh full reading of those separate ancestor manuscripts or their primary papers is claimed in this batch |
| Other latest peer mains | Complete QAC, ACM, FFB, TPG in 3.3.3 and PV, GT in 3.3.10 were freshly read for the bottleneck audit. Their response, projection and derivative theorems are not mathematical premises of NI1–NI66 |

The new proof contributions are the two actual KL estimates with
global tail payment, their sharp joint fourth-Hermite asymptotic,
the nonlinear posterior regression estimate, the signed entropy
response and its covariance-retaining leading derivative, and
the original-normalization information / source-history comparison.
The selected-moment repair in peer QAC is acknowledged as paid in
its stated conditional family; no old missing-input claim is used
to manufacture novelty here.

No numerical program, simulation or old checker was run. The proof
uses analytic estimates and exact source identities. No other unit
was changed. The complete nonauthor review must be recorded
separately; the author readback does not supply an independent vote.
