# A monotone envelope for the actual magnetic deletion row

Unit Ising 3.3.2. Formation author: /root/lnr_route. Date: 2026-10-12 UTC.
The complete M1--M21 manuscript was independently reviewed by
`magnetic_envelope_review` and accepted at its stated scope. Root read the
complete proof and review and adopts it here. The formation author is not
attributed a later acceptance. The [complete review](review-monotone-magnetic-loss-envelope.md)
records the frozen and canonical identities.
The original non-Gaussian conformal scaling-limit problem remains open.

## 1. What the current sources establish

The most recent selectively checked main is
a76c365c7d09a7741ee649b47d452f832ab7057f
(2026-10-12T07:22:41Z).
The source check does not establish
\[
(\beta_c-\beta)\chi_\beta\longrightarrow\infty
\]
without the Coulomb-amplitude hypothesis \(A_c>0\).
EFNT proves that statement on precisely that branch.

The current .3 IT manuscript, blob
e33003d6d30c0b9f1f5fecb4ef77848730c7d397,
still concerns two independent sourced-plus-vacuum IIC experiments.
Its almost-sure intersections involve four currents. It expressly does not
give intersection of two bare sourced IICs. The latter law is the one in
the susceptibility derivative. Panis, arXiv:2406.15243v2, supplies the
\(d\ge3\) local IIC construction, but its susceptibility asymptotics use
the \(d>4\) remote-connection lemma. The bounded earlier audit in
[the bounded susceptibility audit](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/subcritical-susceptibility-current-audit.md)
therefore remains applicable.

In particular, no unconditional retirement of the uniform-\(\mathcal J\)
route follows from this source check. The new result below instead
improves the actual magnetic upper certificate for every fixed parameter
triple. It retains a residual term explicitly.

## 2. Unchanged original law and normalization

Retain every definition of LNR:
\[
w_R(x)=e^{-|x|^2/(2R^2)},\quad
W_R=\sum_xw_R(x),\quad C_R=E_cX_R^2,\quad
\lambda_R=C_R/W_R,\quad
\beta_R=\beta_c-\frac{s}{6\lambda_R}.
\]
Take \(s>0\), real \(R\ge1\), and \(\beta_R>0\).
All component and hole quantities below are at this actual subcritical
\(\beta_R\). Write
\[
\epsilon=\frac{K_{\beta_R,R}}{2C_R^2},\qquad
r(C)=\frac{\Delta_{\beta_R,C}(w_R)}{C_R},\qquad
D=\frac{\chi_{\beta_R}}{\lambda_R},
\]
and let \(\mathcal J\) be the original inverse-half-loss row in LNR6.

For each endpoint \(y\), the current law is exactly
\(P_{\beta_R}^{\varnothing,\{0\}\triangle\{y\}}\).
The component \(C=C_0^{12}\) is its complete positive-support union
component. Positive even counts and the root when \(y=0\) remain.
The actual row measure, of total mass \(D\), is
\[
\nu_R^s(F)=\frac1{\lambda_R}\sum_y G_{\beta_R}(0,y)
 E_{\beta_R}^{\varnothing,\{0\}\triangle\{y\}}F(C).
\tag{M1}
\]
Thus \(\mathcal J=\nu_R^s(r^{-1/2})\).
This is a finite measure rather than a newly normalized probability law.
LNR7 gives \(C_R^{-1}\le r\le1\).

Put
\[
q_R(s,u)=\frac{m_{\beta_R}(u/\sqrt{C_R})}
                  {(u/\sqrt{C_R})\lambda_R},\qquad u>0.
\]

## 3. Freeze the comparison amplitude when its bound stops improving

On the finite graph used in LNR's exhaustion, LNR3 states that for every
nonnegative field \(b\ge t w_R\),
\[
{\cal R}_{H,b}(C)^2
 \le \min\{1,\exp[-t^2\Delta_{H,C}+t^4K_H/12]\}.
\tag{M2}
\]
At the actual homogeneous field \(b=(v/\sqrt{C_R})\mathbf1\), every
comparison amplitude \(0\le a\le v\) is legal:
\(b\ge(a/\sqrt{C_R})w_R\), because \(0<w_R\le1\).
For a fixed realized complete component, minimize M2 over those
comparison amplitudes. This changes no physical field or current law.

For \(\epsilon>0,r>0\), define
\[
b_\epsilon(r)=\sqrt{\frac{3r}{\epsilon}},
\qquad a_\epsilon(v,r)=\min\{v,b_\epsilon(r)\},
\]
\[
H_\epsilon(v,r)=
\exp\!\left[-r\,a_\epsilon(v,r)^2
       +\frac{\epsilon}{6}a_\epsilon(v,r)^4\right].
\tag{M3}
\]
When \(\epsilon=0\), define
\(b_0(r)=+\infty\) and \(H_0(v,r)=e^{-rv^2}\).
The quadratic polynomial in \(a^2\) has its unique minimum at
\(a^2=3r/\epsilon\). Consequently M3 is its exact minimum over
\(0\le a\le v\), and
\[
0<H_\epsilon(v,r)\le
\min\{1,e^{-rv^2+\epsilon v^4/6}\},
\tag{M4}
\]
\[
H_\epsilon(v,r)\le
\exp\!\left[-\frac r2
          \min\left\{v^2,\frac{3r}{\epsilon}\right\}\right].
\tag{M5}
\]
For \(v\le b_\epsilon(r)\), the quartic term is at most \(rv^2/2\).
For \(v\ge b_\epsilon(r)\), the exact frozen value is
\[
H_\epsilon(v,r)=\exp[-3r^2/(2\epsilon)].
\tag{M6}
\]
The function in M3 is nonincreasing in \(v\). This prevents the upper
bound from returning to one at large comparison field.

Set
\[
\Psi_\epsilon^{\rm mon}(u,r)
 =\frac1u\int_0^uH_\epsilon(v,r)\,dv,\qquad
{\cal B}_R^{\rm mon}(s,u)
 =\nu_R^s(\Psi_\epsilon^{\rm mon}(u,r)).
\tag{M7}
\]

**Theorem.** For every fixed admissible \(R,s\) and every finite \(u>0\),
\[
\boxed{\quad
q_R(s,u)\le{\cal B}_R^{\rm mon}(s,u)
\le {\cal B}_R^{\log}(s,u)\le D .
\quad}
\tag{M8}
\]
No restriction on \(\epsilon u^4\) is imposed. The comparison with the
old LNR8 certificate uses precisely its same source, fourth error, and
complete component loss.

**Proof.**
For each finite containing graph, choose M3 separately in the
pointwise inequality M2 for each deterministic \(C\).
The actual field remains the common homogeneous field \(v/\sqrt{C_R}\).
Insert this pointwise upper bound into EFNR14, sum the actual
zero-field \(y\) row, and integrate the homogeneous field from zero to
\(u/\sqrt{C_R}\). The substitution \(v=t\sqrt{C_R}\) gives exactly
M7, with no endpoint-law reweighting.

The infinite-volume passage is the one already paid in LNR:
first fix \(\beta_R,R,u\); the source moments through degree four
converge, and the complete subcritical component has the fixed-source
total-variation limit EFNR20. At each fixed finite \(C\), the genuine
induced-hole loss converges. On \(r\ge C_R^{-1}\), M3--M7 are continuous
in the needed parameters, including their limit at \(\epsilon=0\), and
are bounded by one. Restrict to finitely many component sets, pass
there, and then control the component tail. The outer endpoint sum is
dominated by \(G_{\beta_R}(0,y)\), which is summable. These passages
give M8 at fixed parameters. Only subsequently may \(R,s,u\) vary.
The middle inequality is pointwise M4. QED.

## 4. An inverse-loss term and the explicit saturated remainder

Define
\[
{\cal T}_R(s)=
\begin{cases}
\nu_R^s\!\left(e^{-3r^2/(2\epsilon)}\right),&\epsilon>0,\\
0,&\epsilon=0 .
\end{cases}
\tag{M9}
\]
This is evaluated in exactly the original finite measure M1.
For each \(r>0\), splitting the integral at \(b_\epsilon(r)\)
and extending only its decreasing part to infinity gives
\[
\begin{split}
\Psi_\epsilon^{\rm mon}(u,r)
&\le \frac1u\int_0^{\min(u,b_\epsilon(r))}
           e^{-rv^2/2}\,dv
  +\frac{(u-b_\epsilon(r))_+}{u}
           e^{-3r^2/(2\epsilon)}\\
&\le \frac{\sqrt{\pi/2}}{u\sqrt r}
      +e^{-3r^2/(2\epsilon)}.
\end{split}
\tag{M10}
\]
At \(\epsilon=0\), the sharper first coefficient
\(\sqrt\pi/2\) is available and the second term is zero.

Therefore the actual original response obeys
\[
\boxed{\quad
q_R(s,u)\le
\min\left\{D,\
 \frac{\sqrt{\pi/2}}u{\cal J}_R(s)+{\cal T}_R(s)\right\}
\quad (u>0).
\quad}
\tag{M11}
\]
This is a stronger certificate than merely extending LNR9 outside
its error budget: the new residual is present and is essential.

For \(0<\eta\le1\),
\[
{\cal T}_R(s)\le
\nu_R^s(r<\eta)+D\exp[-3\eta^2/(2\epsilon)].
\tag{M12}
\]
This split is a consequence of M9, not a paid lower-tail estimate.
In particular, a large full row mass \(D\) need not by itself make
M9 large when most actual deletion losses exceed \(\sqrt\epsilon\).

There is also a direct comparison to the already named \(\mathcal J\):
maximizing \(r^{1/2}e^{-3r^2/(2\epsilon)}\) for \(r>0\) gives
\[
{\cal T}_R(s)\le
\left(\frac{\epsilon}{6e}\right)^{1/4}{\cal J}_R(s).
\tag{M13}
\]
Thus M11 implies the unconditional finite-parameter estimate
\[
q_R(s,u)\le
\left[\frac{\sqrt{\pi/2}}u+
\left(\frac{\epsilon}{6e}\right)^{1/4}\right]{\cal J}_R(s).
\tag{M14}
\]
Using only \(\mathcal J\), the error exponent remains \(1/4\).
The gain of M11 is its retention of the smaller actual remainder
M9 and the freedom to use any finite field amplitude.

## 5. The credited fourth-order comparison pays epsilon <= delta

The unchanged Defect manuscript
work/signed-energy-product.md, blob
4b31d0e121b4678328a042b8ca4518afc62bb4b0,
proves in its equation (16), for finite ordered ferromagnetic graphs,
\[
-U_{J^0}(x_1,x_2,x_3,x_4)
 \le -U_{J^1}(x_1,x_2,x_3,x_4).
\]
It includes repeated labels. This fourth-order theorem is used
directly; its claims about higher Ursell functions are not needed.

Multiply by four nonnegative source coefficients and sum. On the same
finite graph, \(K_{\beta_R,H}(w_R)\le K_{\beta_c,H}(w_R)\).
The finite-domain upper comparison with the infinite critical law follows
by adding the missing nonnegative couplings before free exhaustion.
At every fixed \(R\), the full Gaussian source is summable, so its
fourth moments and cumulants pass by the deterministic source tail
and bounded spins. Hence
\[
K_{\beta_R,R}\le K_{c,R},\qquad
\boxed{\quad \epsilon_R(s)\le\delta_R,\quad
\delta_R=\frac{K_{c,R}}{2C_R^2}. \quad}
\tag{M15}
\]
No monotonicity of separately variance-standardized deficits is asserted.

In particular, when \(0<\delta_R\le1/4\), choose the finite amplitude
\(u=\delta_R^{-1/2}\ge2\).
LNR12's already paid actual magnetic lower response is
\[
q_R(s,\delta_R^{-1/2})\ge\frac1{s+4/3}.
\]
M11 therefore gives the actual compatibility relation
\[
\boxed{\quad
\frac1{s+4/3}\le
 \sqrt{\frac\pi2}\,\sqrt{\delta_R}\,{\cal J}_R(s)
 +{\cal T}_R(s).
\quad}
\tag{M16}
\]
This goes beyond LNR9's admissible \(u\) interval when
\(\epsilon_R(s)\) is comparable to \(\delta_R\).
Neither term on the right has been proved small.
If M13 is used to eliminate \(\mathcal T\), the resulting divergence
requirement is still of order \(\delta_R^{-1/4}\), consistent with LNR.
There is no new Binder floor in M16.

## 6. Optional exact Lee--Yang envelope

The scalar Jensen estimate already behind GFR25--26 gives a sharper
version of M2. For a finite positive source, write the credited product
\(L(t)=\prod_j(1+a_jt^2)\), with
\(V=2\sum_j a_j\), \(K=12\sum_j a_j^2\).
The function
\[
\phi_z(a)=\frac{\log(1+az)}a
         =\int_0^z\frac{ds}{1+as}
\]
is convex in \(a\ge0\). Jensen with weights
\(a_j/\sum_i a_i\) proves
\[
\log L(t)\ge\frac{3V^2}{K}
       \log\left(1+\frac{Kt^2}{6V}\right).
\tag{M17}
\]
This is a credited scalar consequence, not a new Lee--Yang theorem.

Let \(\rho=V_{\beta_R,R}/C_R\), so \(0<r\le\rho\le1\).
Combining M17 on the original graph with GHS on the induced complement
gives the exponent
\[
F_{\rho,\epsilon,r}(z)
  =z(\rho-r)-\frac{3\rho^2}{\epsilon}
      \log\left(1+\frac{\epsilon z}{3\rho}\right).
\tag{M18}
\]
At actual field \(v/\sqrt{C_R}\), choose any \(0\le z\le v^2\).
The optimal value is at
\[
z_*=\frac{3\rho r}{\epsilon(\rho-r)}
\quad\hbox{if }0<r<\rho ,
\]
and at the largest permitted \(z\) when \(r=\rho\).
Thus a further valid kernel is
\[
H_{\rho,\epsilon}^{\rm LY}(v,r)
 =\exp F_{\rho,\epsilon,r}(\min\{v^2,z_*\}).
\tag{M19}
\]
For \(r=\rho\), put \(z_*=+\infty\).
For \(\epsilon=0\), the continuous limiting kernel is \(e^{-rv^2}\).

Since \(\log(1+x)\ge x-x^2/2\), M18 is no larger than the
quartic exponent used in M3 for every fixed \(z\ge0\).
Its minimum on the same interval is therefore no larger:
\[
H_{\rho,\epsilon}^{\rm LY}(v,r)
 \le H_\epsilon(v,r).
\tag{M20}
\]
The same finite pointwise proof and fixed-subcritical passage yield
a valid original response upper certificate after integrating M19.

For \(r<\rho\), the limiting plateau is
\[
\exp\left[
-\frac{3\rho^2}{\epsilon}
 \left(-\frac r\rho-\log\left(1-\frac r\rho\right)\right)
\right].
\tag{M21}
\]
It is at most \(e^{-3r^2/(2\epsilon)}\).
When \(r=\rho\), M19 instead decreases to zero.
These refinements keep the actual \(\rho,\epsilon,r\) and do not
supply a bound on their original-law distribution.

## 7. Research status and discarded shortcuts

The inequality proved here allows the valid profile comparison to stop
when its bound stops improving, while the actual homogeneous field keeps
increasing. That removes an artificial large-field deterioration from
the existing upper certificate. It does not remove the row's true loss
tail or show unconditional divergence of the susceptibility amplitude.

A different attempted inequality,
\[
\log[L_H(tf)/L_D(tf_D)]\le t^2\Delta_C(f)/2,
\tag{M?}
\]
has no proof in this work. Direct finite spin probes found no violation,
but the available ordered Wick-increment theorem controls raw moment
differences and leaves the normalized ratio denominator. M? is not an
input anywhere above. The stronger coefficientwise covariance recursion
which would imply it also remains unproved. The exploratory files
ratio-gap-probe.py and relative-wick-probe.py are scratch searches;
their nonviolations are not mathematical evidence of adoption.

The analytic core M2--M16 uses only LNR/EFNR's full proofs and the
explicit fourth-order comparison. All new inequalities are derived
above. The complete independent review and root's reception are linked
at the beginning. No other research unit is modified by this work, and no
numerical search or GitHub Actions computation is used as a proof.


## Pinned mathematical inputs

* [LNR, original full-loss magnetic row](https://github.com/TheorySwampland/ising-model/blob/43b2ffad1475c090ffcb5bae8252c2fbd3900af4/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/log-normalizer-inverse-deletion-loss.md), especially LNR3, LNR6--12.
* [EFNR, full normalizer and fixed-subcritical passage](https://github.com/TheorySwampland/ising-model/blob/e4236609a078861347aefa98b074bdb254950c81/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/exterior-field-normalizer-loss-and-subcritical-response.md), especially EFNR14 and EFNR18--20.
* [Defect, signed energy product](https://github.com/TheorySwampland/ising-model/blob/070dcdf05c3784093e896738009e50a0c6670f56/research/critical-3d-ising-conformal-limit-defect/work/signed-energy-product.md), its finite fourth-order comparison (16), including repeated labels.
* The complete independent review identifies the directly read GFR25--26 and MCF7--14 inputs, their fixed commits and exact blobs. Their earlier proof ancestry retains the stated adopted scope.

The separately authored [small-loss and vertex refinement](magnetic-small-loss-and-vertex-envelope.md)
uses this kernel as an input and has its own complete independent review.
