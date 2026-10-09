# Full strain, Weyl contact, and the same-tensor conformal response

Unit **Ising 3.3.10**, batch 06. Author: /root/trace_conformal.
Read-only repository checkpoint: b30254c00b4bf9e5e6e52951ba0e11b69f0fa8d9.
Date: 2026-10-09, Asia/Shanghai.

**Status:** complete CW1–CW33 passed the [nonauthor review](review-trace-conformal-response.md)
by root / Lacia; the author read that review in full and no mathematical
correction was required. The actual full
strain can now be generated and compared to the continuum strain, with
an unconditional O(sqrt(a)) error. An actual auxiliary dilation score
has the original-spin Weyl contact as its characteristic response.
Together these give a complete, explicitly normalized *interface* for
longitudinal and conformal response of the same Q^0. Vanishing of that
response and a common nonzero Ward amplitude are not proved. Neither
the field limit nor special-conformal covariance is assumed.

## 0. Model, input, and what is new

The spin marginal is exactly the critical free NN state in the full
problem. Put beta=beta_c, b_a=c a^(3-Delta), 1/2<Delta<1 when a rate is
specialized, and use
\[
 \Phi_a(f)=b_a\sum_x\sigma_x f(ax).
\]
No moment premise (M) is used for any characteristic comparison below.
The polynomial statement explicitly retains (M): all fixed normalized
spin moments are uniformly bounded by continuous Schwartz seminorms.

The tensor is precisely [loop-action-response.md, L17](loop-action-response.md):
\[
\begin{split}
 Q^0_{ii}(x)&=\frac{\beta}{2}
       (1-\sigma_{x-e_i}\sigma_{x+e_i}),\\
 Q^0_{ij}(x+(e_i+e_j)/2)&=\frac{\beta}{2}
       (\sigma_{x+e_i}\sigma_{x+e_j}
                    -\sigma_x\sigma_{x+e_i+e_j}),\quad i<j.
\end{split}
\tag{CW1}
\]
The contraction T_a^0 uses the actual vertex/plaquette centers and counts
each off-diagonal symmetric entry twice. There is no extra a^3.

The two established quantitative inputs used are:

* [diagonal-shear-variance.md, D11](diagonal-shear-variance.md):
  for every finite tensor array E whose diagonal trace is zero at
  **each vertex**,
  \(\|T^0(E)\|_2^2\le C\sum |E|^2\).
  Its ordinary covariance proof and [nonauthor review](review-diagonal-shear-variance.md)
  were read in full.
* The original signed-source estimate in
  [gaussian-loop-bridge.md, G9--G14](gaussian-loop-bridge.md):
  a uniformly Schwartz sampled source g_a satisfies
  \(\|\Phi_a(g_a)\|_p\le C_p|b_a|a^{-5/2}\).
  In particular an a^2 source error costs
  \(C_p|b_a|a^{-1/2}\). The full manuscript and
  [review](review-gaussian-loop-bridge.md) were read.

The old loop has an exactly zero row sum and gives only divergence-free
transport. The new matrix has the correct nonzero row sum for a
compressible vector field. A local fourth-order correction pays the
otherwise uncontrolled scalar part of the strain error. In addition,
the actual trace of CW1 has a squared-difference matrix representation,
so its auxiliary Gaussian contacts also carry a^2, despite the absence
of a scalar raw-variance bound. These are the new analytic estimates.

## 1. A finite NN matrix for an arbitrary compact vector field

Fix a real v in C_c^\infty(R^3;R^3). Define the corrected edge field
\[
 u_{a,i}(z)=v_i(z)-\frac{a^2}{24}\partial_i^2v_i(z),\qquad
 m_i(x)=\frac{u_{a,i}(a(x+e_i/2))}{2a}.
\tag{CW2}
\]
Let M=M_a(v) have entries M_{x,x+e_i}=m_i(x),
M_{x+e_i,x}=-m_i(x), and zero otherwise. It is real skew and has finitely
many active rows and columns at fixed a. No row-sum-zero assertion is
made. Set B=lambda I+beta N, C=B^{-1}, with fixed lambda>6beta, and
\[
 H=[M,B]=MB-BM.
\tag{CW3}
\]
H is symmetric and finite, lambda cancels, and
\[
 H_{xx}=2\beta(M1)_x.
\tag{CW4}
\]
Thus diagonal matrix entries cannot be dropped merely because M is
skew. Their total trace vanishes, but their local values usually do not.

Define a staggered symmetric strain:
\[
\begin{split}
 e^a_{ii}(ax)&=2[m_i(x)-m_i(x-e_i)],\\
 e^a_{ij}(a(x+(e_i+e_j)/2))
 &=m_j(x+e_i)-m_j(x)+m_i(x+e_j)-m_i(x).
\end{split}
\tag{CW5}
\]
Its vertex trace is exactly \(2M1\). Put
\(\omega_{a,x}=\frac13\sum_i e^a_{ii}(ax)\). The finite edge sum gives
\[
 \sum_x\omega_{a,x}=0.
\tag{CW6}
\]
The sampled coefficients have a smooth compact extension
\[
 \omega_a(z)=\frac1{3a}\sum_i
   [u_{a,i}(z+ae_i/2)-u_{a,i}(z-ae_i/2)].
\]

### Exact energy identity, without incompressibility

For every spin configuration,
\[
 \boxed{\quad S_a(v):=\tfrac12\sigma^{\mathsf T}H\sigma
                    =T_a^0(e^a[v]).\quad}
\tag{CW7}
\]
Indeed the x,x+2e_i entry of [M,N] is
\(m_i(x)-m_i(x+e_i)\). The x,x+e_i+e_j entry is the negative of
the second line of CW5, whereas the other diagonal of that plaquette
has its positive value. The quadratic form counts the two matrix
orientations once after its factor 1/2. Its diagonal contribution is
\(\beta\sum_x(M1)_x\); the constant part of CW1 contributes exactly
\((\beta/2)\sum_x\operatorname{tr}e^a=\beta\sum_x(M1)_x\).
This proves every coefficient, including the constants. No reflection
or Gibbs estimate is involved.

CW7 is a finite algebraic Ising action tangent. On previously absent
range-two edges its signed coefficients need not define a two-sided
ferromagnetic path. The auxiliary change of variables in Section 5 is
a genuine positive probability deformation; it is not an invariance
assertion for the original graph.

### Source operator and the half-density coefficient

The same physical-shift formula defines M on smooth functions. Pairing
opposite shifts proves uniform continuity from a fixed higher Schwartz
seminorm to each required lower one. Taylor expansion gives
\[
 M_af_a=(A_vf)_a+a^2(g_a)_a,\qquad
 A_vf=v\cdot\nabla f+\tfrac12(\operatorname{div}v)f,
\tag{CW8}
\]
where g_a is uniformly Schwartz and supported in a fixed collar of
supp v. The multiplication term follows already by applying M to the
constant function: \(M1=(3/2)\omega_a\). It is not removable by
orienting the same exchange in two ways.

## 2. Paying the scalar error in the full strain

Let \(e(v)_{ij}=(\partial_iv_j+\partial_jv_i)/2\) and
\(\omega=(\operatorname{div}v)/3\). At its actual component centers,
CW5 gives
\[
 e^a_{ii}-\partial_iv_i=O_{\mathcal S}(a^4),\quad
 e^a_{ij}-e(v)_{ij}=O_{\mathcal S}(a^2),\quad
 \omega_a-\omega=O_{\mathcal S}(a^4).
\tag{CW9}
\]
For the diagonal formula the centered half-step derivative is
\[
 \frac{u(z+ae_i/2)-u(z-ae_i/2)}a
 =\partial_i u+\frac{a^2}{24}\partial_i^3u+O_{\mathcal S}(a^4).
\]
Substituting CW2 cancels its a^2 term. The off-diagonal entries use
centered half-step derivatives of the two appropriate edge components;
the same expansion gives O(a^2). Every fixed derivative has the same
bounds and the support stays in a fixed compact collar.

Split the coefficient error as
\[
 e^a-e(v)=E_a+\tfrac13\delta\,r_a,\qquad
 r_a=\operatorname{tr}(e^a-e(v)).
\]
E_a is pointwise tracefree, of size O(a^2), and has O(a^{-3}) terms.
D11 gives \(\|T^0(E_a)\|_2\le C\sqrt a\).
For the scalar part no susceptibility is needed:
\[
 \left|T_a^0(\delta r_a/3)\right|
 \le C_\beta\sum_x|r_a(ax)|\le C_v a.
\]
The last inequality is deterministic, using the O(a^4) coefficient and
the bounded local trace of CW1. Consequently
\[
 \boxed{\quad
 \|S_a(v)-T_a^0(e(v))\|_2\le C_v\sqrt a .
 \quad}
\tag{CW10}
\]
This extends the previously proved loop estimate to arbitrary compact v
with the same tensor. It does not establish a bound for a general
order-one scalar trace source.

There is also the directly useful conformal form. Write
\[
 E^a[v]=e^a[v]-\delta\omega_a,\qquad
 {\cal C}(v)=e(v)-\delta\omega.
\]
Both traces vanish pointwise, so
\[
 \boxed{\quad
 \|T_a^0(E^a[v])-T_a^0({\cal C}(v))\|_2
 \le C_v\sqrt a .
 \quad}
\tag{CW11}
\]
CW11 by itself would not require the correction in CW2. The correction
is what additionally supplies the full-strain estimate CW10 and
fourth-order volume calibration CW9.

## 3. The actual trace has a small auxiliary source leg

Use the established exact joint law
\[
 \phi=B\sigma+\zeta,\quad \zeta\sim N(0,B)\text{ independent of }\sigma,
 \qquad \psi=C\phi=\sigma+\eta,\quad \eta\sim N(0,C).
\tag{CW12}
\]
Given the entire phi field, different spins have conditional means
tanh(phi_x); this is the original Ising lift, not an independently chosen
continuous Gibbs state. The exponential kernel of C makes all fixed-mesh
Schwartz sums legitimate.

For a fixed smooth compact scalar family w_a, uniform in Schwartz
seminorms, set
\[
 \Theta_a(w)=T_a^0(w\delta)
 =\frac{\beta}{4}\sum_{x,i}w_a(ax)
               (\sigma_{x+e_i}-\sigma_{x-e_i})^2.
\tag{CW13}
\]
Let \(D_i^\ell f(x)=f(x+e_i)-f(x-e_i)\), without a factor of a, and define
\[
 H_w=\frac{\beta}{2}\sum_i(D_i^\ell)^{\mathsf T}
                   \operatorname{diag}(w_a(ax))D_i^\ell .
\tag{CW14}
\]
Then \(\frac12\sigma^{\mathsf T}H_w\sigma=\Theta_a(w)\) exactly. Signed w
is allowed. This representation keeps the constant spin-square term;
it is not the uncentered distance-two pair matrix alone.

Both H from CW3 and H_w have the property
\[
 HC f_a=a^2(g_a)_a,\qquad H_wC f_a=a^2(\widetilde g_a)_a,
\tag{CW15}
\]
with uniformly Schwartz g_a and \(\widetilde g_a\). For H, use
\(B_a=\alpha I+\beta a^2\Delta_a\), \(\alpha=\lambda+6\beta\), hence
\([M,B_a]=\beta a^2[M,\Delta_a]\), and the uniform smooth-operator
bounds. This does not need M1=0. For H_w, the first D_i^\ell gives
a times a smooth function; the second difference, applied to its
product with w_a, gives another a. Applying C again preserves this
bound. Only smooth deterministic sources have been expanded.

For any such finite symmetric matrix L, write
\[
 {\cal Q}_L=\tfrac12\{\psi^{\mathsf T}L\psi-\operatorname{tr}(CL)\},
 \quad S_L=\tfrac12\sigma^{\mathsf T}L\sigma,\quad
 Y_a(f)=b_af_a^{\mathsf T}\psi,\quad q_a^G=b_a^2f_a^{\mathsf T}Cf_a.
\]
Gaussian integration conditional on sigma gives exactly
\[
\begin{split}
 e^{q_a^G/2}E[{\cal Q}_Le^{iY_a(f)}]
 =\mu\!\left[
 \left(S_L+i b_a\sigma^{\mathsf T}LCf_a
       -\tfrac12b_a^2 f_a^{\mathsf T}CLC f_a\right)
 e^{i\Phi_a(f)}\right].
\end{split}
\tag{CW16}
\]
CW15 and the original signed-source bound therefore imply, for L=H or H_w,
\[
 \left|e^{q_a^G/2}E[{\cal Q}_Le^{iY_a(f)}]
       -\mu[S_Le^{i\Phi_a(f)}]\right|
 \le C\bigl(|b_a|a^{-1/2}+b_a^2a^{-1}\bigr).
\tag{CW17}
\]
This is unconditional on (M), including for the scalar trace. It does
not say that the raw scalar response is bounded. The exact deterministic
factor stays in the formula.

Let \({\cal Q}_M={\cal Q}_H\),
\({\cal Q}_\Theta={\cal Q}_{H_{\omega_a}}\), and
\({\cal Q}_{\rm tf}={\cal Q}_M-{\cal Q}_\Theta\).
Their conditional spin representatives are S_a, Theta_a(omega_a),
and \(T_a^0(E^a[v])\), respectively.

## 4. An auxiliary dilation is the original Weyl contact

Let D=diag(omega_{a,x}) and retain the trace constant in
\[
 {\cal Q}_D=\tfrac12\psi^{\mathsf T}(DB+BD)\psi-\operatorname{tr}D,
 \qquad
 {\cal V}_D=\sum_x\omega_{a,x}\phi_x\tanh\phi_x,\qquad
 {\cal A}_D={\cal Q}_D-{\cal V}_D .
\tag{CW18}
\]
In the present divergence construction Tr D=0 by CW6. Keeping it makes
the statement valid also for an arbitrary finite scalar profile and
prevents a spurious vacuum term.

First replace tanh(phi_x) by sigma_x inside the expectation of a
phi-measurable observable; only then condition on sigma. Writing
\({\cal E}_D=\sigma^{\mathsf T}DB\sigma\), this gives
\[
 e^{q_a^G/2}E[{\cal V}_De^{iY_a(f)}]
 =\mu[({\cal E}_D+i\Phi_a(Df))e^{i\Phi_a(f)}].
\tag{CW19}
\]
Here
\[
 {\cal E}_D=\lambda\sum_x\omega_{a,x}
  +\beta\sum_{\{x,y\}\ {\rm NN}}(\omega_{a,x}+\omega_{a,y})\sigma_x\sigma_y.
\]
It is an NN thermal response plus an identity, whereas Theta in CW13
uses distance-two pairs. No equality between these scalar operators
is asserted.

Subtract CW19 from the conditional quadratic formula for CW18:
\[
 \boxed{\quad
 e^{q_a^G/2}E[{\cal A}_De^{iY_a(f)}]
 =\mu[(i\Phi_a(BDCf)-b_a^2 f_a^{\mathsf T}DCf_a)
                      e^{i\Phi_a(f)}].
 \quad}
\tag{CW20}
\]
The two quadratic source contractions coincide as real scalars. In
particular the last term has coefficient one, not one half.

Since
\[
 BDCf-Df=[B,D]Cf=a^2(g_a)_a,
\tag{CW21}
\]
the new first-leg difference costs \(C|b_a|a^{-1/2}\).
To see CW21 directly, pair the opposite NN terms
\(\beta(\omega(y)-\omega(x))(Cf)(y)\). Their first-order terms cancel;
the result is a^2 times a uniformly smooth function. Equivalently use
\([B_a,D]=\beta a^2[\Delta_a,D]\).
The deterministic contact in CW20 is bounded by \(Cb_a^2a^{-3}\).

For comparison use the original score
\[
 W_x=(1-e^{-2\beta\sigma_x\sum_{y\sim x}\sigma_y})/2,\qquad
 {\cal W}_a(w)=\sum_xw(ax)W_x.
\]
Its exact flip identity from [weyl-contact.md](weyl-contact.md) gives
\[
 \mu[{\cal W}_a(w)e^{i\Phi_a(f)}]
 =i\mu[\Phi_a(wf)e^{i\Phi_a(f)}]+O(b_a^2a^{-3}).
\tag{CW22}
\]
Indeed \((1-e^{-2ib_af(ax)\sigma_x})/2
=ib_af(ax)\sigma_x+O(b_a^2f(ax)^2)\), and the compact weighted sum has
O(a^{-3}) terms. No higher field moments or separated supports enter.
Combining CW20--CW22 proves
\[
 \boxed{\quad
 \left|e^{q_a^G/2}E[{\cal A}_De^{iY_a(f)}]
        -\mu[{\cal W}_a(\omega_a)e^{i\Phi_a(f)}]\right|
 \le C(|b_a|a^{-1/2}+b_a^2a^{-3}).
 \quad}
\tag{CW23}
\]
Thus the actual continuous dilation score has the needed Ising Weyl
contact, with the correct sign. This does not identify the metric trace
with W, or tune away the thermal operator in CW19.

## 5. The full conformal score of the actual auxiliary deformation

Put
\[
 \kappa=\tfrac32-\Delta,\quad
 K=M-\kappa D,\quad
 {\cal V}_M=\sum_x(M\phi)_x\tanh\phi_x,\quad
 {\cal A}_K={\cal Q}_M-{\cal V}_M-\kappa{\cal A}_D.
\tag{CW24}
\]
K has finite support. Its trace is zero by CW6; no conservation of the
auxiliary Gibbs law is claimed. The exact score is
\[
 {\cal A}_K=(C\phi-\tanh\phi)^{\mathsf T}K\phi-\operatorname{tr}K.
\]
For a finite set I containing all active rows and columns, use the
actual conditional action
\[
 S_I(z)=\tfrac12z^{\mathsf T}C_{II}z
         +(c^{\rm out})^{\mathsf T}z-\sum_{x\in I}\log(2\cosh z_x),
 \qquad c_x^{\rm out}=\sum_{y\notin I}C_{xy}\phi_y .
\]
This is [auxiliary-chain-response.md, AC20](auxiliary-chain-response.md),
whose full disintegration proof was read. It uses the restriction of
the infinite inverse C, and keeps the outside term. The finite linear
change z->exp(sK)z fixes the outside and defines a positive density
ratio. Its derivative at s=0 is exactly A_K. Quadratic confinement
justifies conditional integration by parts. Thus A_K is an actual
probability score, not an assumed spatial symmetry.

The already proved finite Gaussian conditioning, now using only
M^T=-M rather than a zero row sum, gives
\[
 e^{q_a^G/2}E[{\cal V}_Me^{iY_a(f)}]
   =\mu[(S_a+i\Phi_a(Mf))e^{i\Phi_a(f)}].
\tag{CW25}
\]
The half-density coefficient in CW8 and the positive Weyl coefficient
in CW23 combine as
\[
 A_v+\kappa\omega=L_v^\Delta,\qquad
 L_v^\Delta f=v\cdot\nabla f+(3-\Delta)\omega f.
\tag{CW26}
\]
The coefficient is fixed by this calculation, not fitted to an unknown
stress amplitude.

For a fixed finite real Z define the explicit auxiliary insertion
\[
 {\cal J}_a^{Z,\Delta}(v)
   =Z{\cal Q}_{\rm tf}-{\cal A}_K
   ={\cal V}_M+(Z-1){\cal Q}_M
                      -Z{\cal Q}_\Theta+\kappa{\cal A}_D.
\tag{CW27}
\]
This uses the same raw Q^0 in all tensor terms. Combining CW11,
CW17, CW20, CW25, and CW26 gives
\[
\boxed{
\begin{split}
&e^{q_a^G/2}E[{\cal J}_a^{Z,\Delta}(v)e^{iY_a(f)}]\\
&\quad=
 \mu\!\left[
   \{Z T_a^0({\cal C}(v))+i\Phi_a(L_v^\Delta f)\}
                       e^{i\Phi_a(f)}\right]
 +O_{v,f,Z,\Delta}\!\left(
       \sqrt a+|b_a|a^{-1/2}+b_a^2a^{-3}\right).
\end{split}}
\tag{CW28}
\]
In this estimate b_a^2a^{-1} was absorbed by b_a^2a^{-3}, for a<=1.
The continuous scalar weight can replace omega_a by CW9. The full error
vanishes in the entire required Delta interval. All smooth coefficients
have a common compact collar. An arbitrary bounded spin or retained
multiplier is **not** attached to the score identity.

CW28 does not prove either side tends to zero. It says exactly which
actual auxiliary response has to be estimated for the same Z.
Z must be finite, nonzero and independent of v and all probes in the
desired Ward theorem; no such coefficient has been constructed.

### Fixed polynomial hierarchy

Let H_a(f_1,...,f_n) be the Gaussian normal product
\[
 \left.\partial_{t_1}\cdots\partial_{t_n}
 \exp\{\sum_rt_rY_a(f_r)
          -\tfrac12\sum_{r,s}t_rt_s q_a^G(f_r,f_s)\}\right|_{t=0}.
\]
Its conditional Gaussian expectation is exactly the ordinary physical
product. Under (M), CW28 has the corresponding all-fixed-order form
\[
\begin{split}
 E[{\cal J}_a^{Z,\Delta}H_a(\mathbf f)]
  ={}&Z\mu[T_a^0({\cal C}(v))\prod_r\Phi_a(f_r)]\\
    &+\sum_r\mu[\Phi_a(L_v^\Delta f_r)
                          \prod_{s\ne r}\Phi_a(f_s)]\\
    &+O_{v,\mathbf f,Z,\Delta,M}
                 (\sqrt a+a^2+b_a^2a^{-3}).
\end{split}
\tag{CW29}
\]
Here the dilation score has the exact normal-product expansion
\[
 E[{\cal A}_D H_a(\mathbf f)]
 =\sum_r\mu[\Phi_a(BDCf_r)\prod_{s\ne r}\Phi_a(f_s)]
 +\sum_{r<s}b_a^2(f_r)_a^{\mathsf T}(CD+DC)(f_s)_a
                         \mu\!\prod_{u\notin\{r,s\}}\Phi_a(f_u).
\]
This follows by differentiating CW19 and the general quadratic formula:
the linear K term cancels, leaving BDC, and the symmetric quadratic
coefficient supplies one term for each unordered pair. The pair term
costs b_a^2a^{-3}; the first-leg replacement uses (M) and CW21 and costs
a^2. The same reasoning for H and H_omega uses CW15 and costs
a^2+b_a^2a^{-1}. CW11 costs sqrt(a) times the actual product L2 norm,
bounded only under (M). This proves CW29 without discarding contractions
multiplying unknown lower raw tensor responses. Ordinary auxiliary
products do retain those contractions.

## 6. Transfer to the unchanged retained action

This paragraph is a consequence of the already reviewed original
retained-field bounds, not a new conditional law. Let
Pi=E[.|O], nu=mu|O, Psi_a=Pi Phi_a,
\(\widehat T_a^0=\Pi T_a^0\), and
\[
 \bar q_a(f,f)=b_a^2\sum_{x\in E}\mu(1-m_x^2)f(ax)^2 .
\]
As in the cited retained theorem, assume |b_a|<=1 and
b_a^2 a^{-3}<=C_0 for its uniform comparison. These hold automatically
for sufficiently small target meshes throughout the specified interval.
The exact action remains the sum of log(2cosh(beta times the six retained
neighbors)). It is neither a new pair-Ising law nor a tilted RP state.

For any fixed uniformly Schwartz g, the proof of
[retained-ward-response.md, RW13 and RW24](retained-ward-response.md) gives
\[
 \left|e^{\bar q_a/2}\mu[i\Phi_a(g)e^{i\Phi_a(f)}]
       -\nu[i\Psi_a(g)e^{i\Psi_a(f)}]\right|\le C\gamma_a ,
\]
where
\[
\begin{split}
 \epsilon_a&=|b_a|a^{-3/2}\sqrt{\log(2/a)}+b_a^2a^{-3},\\
 \delta_a&=b_a^2a^{-7/2}+|b_a|^3a^{-9/2},\\
 \gamma_a&=b_a^2a^{-3}+|b_a|^3a^{-9/2}+b_a^4a^{-11/2}.
\end{split}
\]
For completeness the pointwise conditional source defect is at most
\(b_a^2\sum_{E}|gf|\). Its remaining phase defect has L2 norm
\(C(b_a^2a^{-2}+|b_a|^3a^{-3})\), while
\(\|\Psi_a(g)\|_2\le C|b_a|a^{-5/2}\). Their product yields exactly gamma.
No loop or divergence-free condition is used at this source step.

RW16 applies to the pointwise tracefree C(v). Hence
\[
\boxed{
\begin{split}
&e^{\bar q_a/2}
 \mu[\{Z T_a^0({\cal C}(v))+i\Phi_a(L_v^\Delta f)\}e^{i\Phi_a(f)}]\\
&\quad=
 \nu[\{Z\widehat T_a^0({\cal C}(v))
            +i\Psi_a(L_v^\Delta f)\}e^{i\Psi_a(f)}]
 +O\bigl(\gamma_a+|Z|(\epsilon_a+\delta_a)\bigr).
\end{split}}
\tag{CW30}
\]
Every error vanishes at the target powers. Keeping both deterministic
factors, CW28 followed by CW30 connects the actual auxiliary insertion
to a full compressible response in the original retained action.
The previous divergence-free condition is its restriction to
div v=0. It is not already a proof of CW30's right-hand vanishing.

The Gaussian q_a^G and the Bernoulli average bar q_a are different
quantities. No cancellation between them is asserted. Both are bounded
and vanish for the target normalization, so vanishing of the complete
response families is equivalent with the factors retained, even if
individual raw response terms have unknown size.

## 7. Exact SCT geometry and the remaining signed shell

For \(K_b(z)=2(b\cdot z)z-|z|^2b\),
\[
 e(K_b)=2(b\cdot z)\delta,\qquad
 \omega_{K_b}=2b\cdot z.
\]
If v equals K_b in an open set U, every full stencil lying in U obeys
\[
 \boxed{\quad E^a[v]=0\quad\hbox{exactly}.\quad}
\tag{CW31}
\]
Indeed K_b is quadratic, centered differences differentiate it exactly,
and the correction in CW2 is the constant vector \(-a^2b/12\), which has
zero strain. This checks the actual staggered centers; it is not only a
continuum conformal-Killing identity.

Let fixed compact probe support lie in U with positive distance to its
complement. For small a the complete supports of Q^0, of the edge
stencils, and of all contact stars leave a positive gap before the
gluing region. Then the tensor term \(T_a^0(E^a[v])\), and its continuous
version modulo CW11, is genuinely separated from the probes. It need
not have a small expectation.

One can make a local tensor representative with the required trace
contact:
\[
 {\mathbb T}_a^{Z,\Delta}(k)
   =Z T_a^0(k-\tfrac13\delta\,\operatorname{tr}k)
      -\frac{\Delta}{3}{\cal W}_a(\operatorname{tr}k).
\tag{CW32}
\]
This is a definition on the true component grids. Its trace is exactly
\(-\Delta W\). The old Weyl collision theorem gives the primary trace
contact in smeared products under (M), and CW22 gives its characteristic
version without (M). Its divergence is not proved canonical. The
remaining compact-vector Ward test for this very representative is
precisely the response on the right of CW28, up to the already paid
collision error. Subtracting the original scalar trace in CW32 changes
the longitudinal equation; it does not solve that equation.

If the actual local Ward limit, canonical contacts and translation
invariance were subsequently established, the first-batch
[special-conformal-flux.md, Sections 2 and 7](special-conformal-flux.md)
would reduce SCT to the same three signed normal-stress dipoles
\[
 2\sum_x\eta_R(|ax|)|ax|^2(b\cdot n_x)
   (n_i n_j-\delta_{ij}/3)\,
                \mu[Q^0_{ij}(x)F_a],
\tag{CW33}
\]
with the component centers understood as in CW1 and the corresponding
smooth staggered sampling. CW11 pays the conformal-strain kernel
produced by the compact v; it does not assert a general relocation
estimate for the dipole kernel. The original first-batch formula with
a common vertex grid is a continuum-insertion convention. For the
present actual tensor each component keeps its own grid, and an
eventual mixed-insertion limit must use precisely that sampling. No
uncontrolled common-vertex shift is used here.

The sufficient large-shell order remains
\(\lim_{R\to\infty}\limsup_{a\to0}|\text{CW33}|=0\), or the corresponding
one-fixed-shell vanishing after the local Ward equations. CW31 does
not supply it. A contact improvement such as CW32 cannot change a
tracefree separated shell pairing. The newly proved cubic spectral
bound and smooth-body OS budget for the shear components in
[shear-transverse-response.md](shear-transverse-response.md) supply no
vanishing mesh factor for these raw signed shell responses. No new
shell estimate is claimed here.

## 8. Failure record and provenance boundary

1. **Uncorrected full strain.** Without CW2, the full coefficient error
   has a scalar part O(a^2). D11 does not apply to it. Its deterministic
   sum bound is O(a^{-1}), and the old scalar bilinear covariance
   estimate only gives an order-one centered bound. CW2 makes the
   scalar coefficient O(a^4), whose entire raw sum is O(a).
   This repairs that specific failure; it is not evidence that the
   uncorrected response actually diverges.
2. **Conservative permutation alone.** A row-zero M kills constants;
   a compressible half-density operator does not. The present M is
   realized through an actual auxiliary deformation, not falsely
   represented as a sum of fixed-spin-number loop transports.
3. **Wrong trace representative.** Dropping the spin-square diagonal
   of H_w loses CW13 and can lose the a^2 source cancellation.
   Dropping Tr D loses the correct vacuum score for a general scalar
   profile. Both constants have been retained.
4. **Thermal is not Weyl.** E_D in CW19, Theta in CW13, and W in CW22
   are distinct actual local functions. CW23 compares their complete
   score responses; it does not identify an NN metric derivative
   with W or set a thermal scaling field to zero.
5. **Auxiliary score is not invariance.** Normalization of its density
   ratio proves only its expectation against 1 is zero. CW28 requires
   mixed responses. Neither that mixed vanishing nor a universal
   nonzero Z follows from the exact change of variables.
6. **SCT cutoff is not smallness.** Exact zero strain in the interior
   leaves the entire unknown signed gluing response. The old
   canonical-contact countermodel and r^{-4} dipole obstruction
   continue to apply.

The root repository guide, owned ENTRY, full problem and input README
were read completely. No AGENTS2 or other-unit file was modified.
The owned loop, Weyl, special-conformal, diagonal-variance and Gaussian
bridge manuscripts were read completely; the diagonal and Gaussian
reviews were also read completely. The latest open-estimate Section 11
was read completely. The retained source steps used here were read with
their proofs and hypotheses at RW1--RW16 and RW22--RW26; their moment premise and
conditional covariance source remain exactly those recorded there.
The finite conditional action uses the complete AC20 disintegration
paragraph, not a formal infinite density.

The proposed peer 3.3.9 contact-response
(blob 8add85cbd4e4e02822290c9968a331b2e09fa3ec), vacuum-remainder
(blob 312368442b5a17f28a5d4bffe5090e8d60bc96e9), and peer 3.3.7
lattice-ward (blob 62aacd9de11f3d3b6297ae90f6bf02cbc30ad3c1) were screened
at the checkpoint above. Only their initial displayed sections were
read in this branch; none supplies an adopted dependency here.

All new matrix, source and contact estimates are proved above.
The [new finite check](../check/trace_conformal_response.py) and its
[result](../check/trace_conformal_response.json) passed once: 76 exact
spin-polynomial coefficients for two non-row-zero NN matrices, 17 trace
squared-difference coefficients, 48 corrected scalar/half-density
polynomial tests, 720 actual-center conformal-stencil entries, and 768
Gaussian score normal-product identities through four external labels.
The Gaussian cases deliberately include a nonzero-trace D and retain
its trace subtraction. They evaluate the potential only after the
analytically justified conditional-spin replacement; they do not prove
the HS conditional law by choosing a Gaussian mixture. These checks
address new finite coefficient risks, not uniform limiting estimates.
The [review](review-trace-conformal-response.md) reconstructs the full
proof and records the shared-stencil, nonblind review boundary. No
numerical critical data or simulation enters a proof.
The full pure-power normalization, full real-mesh limit and moments,
non-Gaussianity, OS reconstruction, local stress Ward theorem and
finite-admissible Möbius covariance remain open.

