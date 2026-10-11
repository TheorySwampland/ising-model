# A local Gibbs response for the angular Fisher score

Written 2026-10-12. This note applies the inherited projected Ward-score method to [the angular information route](conformal-rigidity.md), expressing its score through one explicit finite sum of local energy defects in the prescribed infinite-volume critical Ising state. It does not bound the remaining posterior response uniformly in the number of spherical modes.

Source correction, recorded during the next batch: the earlier [projected Ward score](../../critical-3d-ising-conformal-limit/work/projected-ward-score.md), equations (1)–(11), already proves the Gaussian posterior bridge and a strong \(L^2\) limit, with an \(O(a^{3-2\Delta})\) ultraviolet remainder. Its [finite spin score](../../critical-3d-ising-conformal-limit/work/lattice-ward-route.md#finite-spin-identity) equals (7) below when its matrix is \(-Q_a^V+\operatorname{diag}(m)\). Thus the local score and posterior comparison are rederived here, not new general results. The present application connects that inherited method, with an explicit spherical cutoff, to the new global rigidity criterion. The displayed proofs remain valid, but their original novelty description was too broad.

The source transport stencil, scalar conformal correction, and exact Radon–Nikodym method also have later predecessors in [finite conformal transport](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/finite-conformal-transport.md), [geometric deformation](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/geometric-deformation.md), and [retained Ward response](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/retained-ward-response.md). They are not claimed as new. The binary-spin derivation below gives the same local response directly from finite Gibbs transformations. It never changes the target Gibbs state or treats source transport as a symmetry of that state.

## Actual field record and posterior

Let \(\mu\) be the critical free state in the problem. Write \(b_a=ca^{3-\Delta}\), and choose a fixed finite vector of real smooth Euclidean sources \(f=(f_1,\ldots,f_d)^T\). They may be compactly supported or the decaying stereographic sources from [the spherical construction](spherical-ward.md). Put

\[
q_x=b_af(ax),\qquad X_a=\sum_xq_x\sigma_x\in\mathbb R^d,
\qquad Z_a=X_a+\varepsilon\xi,\quad \xi\sim N(0,I_d),
\tag{1}
\]

with \(\varepsilon>0\) fixed and the Gaussian independent. The decaying sources are absolutely summable at every mesh, so (1) is an actual spin observable. For a vector insertion \(Y_a\), its noisy density response is

\[
s_{Y_a}(Z_a)=\varepsilon^{-2}
\mathbb E[(Z_a-X_a)\cdot Y_a\mid Z_a].
\tag{2}
\]

For the whitened complete spherical harmonic record, \(Y_a=B_LX_a\) gives exactly the angular score in the preceding note. Conditional expectation throughout this manuscript is under the original spin state and the independent observation noise.

## Exact local change of variables

For the single-site flip \(F_x\), define its genuine Gibbs density

\[
r_x(\sigma)=\exp\left\{-2\beta_c\sigma_x\sum_{y\sim x}\sigma_y\right\}.
\tag{3}
\]

More generally, if \(T\) is any bijection changing only finitely many spins, write

\[
r_T(\sigma)=\exp\{S(T^{-1}\sigma)-S(\sigma)\},
\qquad
\mathbb E[F(T\sigma)]=\mathbb E[r_TF(\sigma)].
\tag{4}
\]

Only interaction terms incident to the changed sites are included in the difference of the positive-exponent Ising action \(S\). Formula (4) follows from the finite conditional Gibbs distribution given the outside spins, and therefore holds directly in the specified infinite-volume state. In particular \(\mathbb E[r_T\mid\sigma_{\operatorname{supp}(T)^c}]=1\). No infinite-volume action, Poisson inverse, or outer-box mixing estimate is used.

For \(\delta_T=X_a(T\sigma)-X_a(\sigma)\), divide the Gaussian-convolved version of (4) by the strictly positive observation density. The exact posterior identity is

\[
\mathbb E[r_T\mid Z_a]
=\mathbb E\left[
\exp\left\{\frac{\xi\cdot\delta_T}{\varepsilon}
-\frac{|\delta_T|^2}{2\varepsilon^2}\right\}\,
\middle|\,Z_a\right].
\tag{5}
\]

The Gaussian \(\xi\) on the right is still the original independent noise before conditioning. The finite transform need not preserve \(\mu\).

For an oriented edge \(e=(x,y)=(x,x+e_i)\), let

\[
R_e(\sigma_x,\sigma_y)=(-\sigma_y,\sigma_x).
\]

There is a useful exact binary identity:

\[
\boxed{\quad
r_{R_e}-r_{R_e^{-1}}
=\sigma_x\sigma_y(r_y-r_x).
\quad}
\tag{6}
\]

If \(\sigma_x=\sigma_y\), the inverse quarter-turn is the flip at \(y\) and the forward quarter-turn is the flip at \(x\); if the spins are opposite, these roles reverse. This proves (6) pointwise, including the relevant local action differences.

Fix a smooth compactly supported vector field \(V\) and a smooth compactly supported scalar function \(m\). Define a finite, source-independent local response

\[
\boxed{
\mathcal A_a(V,m)=
\sum_{x,i}\frac{V_i(a(x+e_i/2))}{4a}
\sigma_x\sigma_{x+e_i}(r_{x+e_i}-r_x)
-\frac12\sum_xm(ax)(r_x-1).
}
\tag{7}
\]

All sums in (7) are finite. This random variable depends on the selected vector field and scalar weight, but not on the observed source family, its dimension, or the Gaussian noise level. Each summand is centered by (4) and (6). It is a bounded local spin-even function times a deterministic coefficient; the unnormalized total response is not uniformly bounded as the mesh vanishes.

The signed first-order signal change induced by the same transforms is exactly

\[
Y_a(V,m)=b_a\sum_x\sigma_x
\bigl(Q_a^Vf+m f\bigr)(ax),
\tag{8}
\]

where componentwise

\[
(Q_a^Vf)(z)=\sum_i
\frac{V_i(z+ae_i/2)f(z+ae_i)
-V_i(z-ae_i/2)f(z-ae_i)}{2a}.
\tag{9}
\]

Indeed, the difference of the two quarter-turn increments is
\(2(\sigma_xq_y-\sigma_yq_x)\), and the coefficient \(-m/2\) times the flip increment \(-2\sigma_xq_x\) supplies \(m\sigma_xq_x\). Taylor expansion is performed only on the deterministic smooth sources and coefficients:

\[
Q_a^V f=V\cdot\nabla f+\tfrac12(\nabla\cdot V)f+O(a^2).
\tag{10}
\]

The error is supported in a fixed compact collar. Bounded spins then give the deterministic estimate

\[
\left|Y_a(V,m)
-\Phi_a\bigl(V\cdot\nabla f+(\tfrac12\nabla\cdot V+m)f\bigr)\right|
\le C_{f,V,m}|b_a|a^{-1}.
\tag{11}
\]

## Neighboring-site cancellation in the Gaussian remainder

For a single-site flip, put

\[
\delta_x=-2\sigma_xq_x,
\qquad L_x=\exp\left\{\frac{\xi\cdot\delta_x}{\varepsilon}
-\frac{|\delta_x|^2}{2\varepsilon^2}\right\}.
\]

Because \(\sigma_x\sigma_y\) changes sign under either endpoint flip, applying (4) with this multiplier gives

\[
\mathbb E[\sigma_x\sigma_y(r_y-r_x)\mid Z_a]
=\mathbb E[\sigma_x\sigma_y(L_x-L_y)\mid Z_a].
\tag{12}
\]

The order \(x-y\) on the right is essential. The linear Gaussian term is the insertion (8).

For a symmetric matrix \(M\), write
\(H_M(\xi)=\xi^TM\xi-\operatorname{tr}M\). Its exact Gaussian norm is
\(\mathbb E H_M^2=2\|M\|_{\mathrm{HS}}^2\). Expanding (12) through second order gives the matrix contact

\[
K_a(\sigma)=2\sum_{x,i}\frac{V_i(a(x+e_i/2))}{4a}
\sigma_x\sigma_{x+e_i}
\bigl(q_xq_x^T-q_{x+e_i}q_{x+e_i}^T\bigr)
-\sum_xm(ax)q_xq_x^T.
\tag{13}
\]

Thus

\[
\mathbb E[\mathcal A_a(V,m)\mid Z_a]
=s_{Y_a(V,m)}(Z_a)
+\varepsilon^{-2}\mathbb E[H_{K_a}(\xi)\mid Z_a]
+\mathcal E_{a,3}.
\tag{14}
\]

This keeps the actual quadratic contact rather than bounding the two edge transforms separately. Smoothness gives

\[
\|q_xq_x^T-q_{x+e_i}q_{x+e_i}^T\|_{\mathrm{HS}}
\le C_f a b_a^2
\tag{15}
\]

on the fixed active region. The factor \(a\) cancels the transport coefficient \(a^{-1}\), so

\[
\|K_a\|_{\mathrm{HS}}\le C_{f,V,m}b_a^2a^{-3}.
\tag{16}
\]

For the remaining Gaussian terms, orthogonality of the Hermite expansion gives, for every deterministic vector \(h\),

\[
\mathbb E\left[
e^{h\cdot\xi-|h|^2/2}
-1-h\cdot\xi-\tfrac12((h\cdot\xi)^2-|h|^2)
\right]^2
=e^{|h|^2}-1-|h|^2-\tfrac12|h|^4.
\tag{17}
\]

Its square root is at most \(|h|^3e^{|h|^2/2}/\sqrt6\). Apply this conditionally on the spins and use \(|\delta_x|\le C_f|b_a|\). Summing the absolute values of the deterministic coefficients costs \(O(a^{-4})\) for edges and \(O(a^{-3})\) for flips. Conditional expectation is an \(L^2\) contraction. Hence, for sufficiently small mesh,

\[
\|\mathcal E_{a,3}\|_2\le C_{f,V,m,\varepsilon}|b_a|^3a^{-4}.
\tag{18}
\]

Combining (11), (14), and (16)–(18), with Gaussian independence to bound the insertion error in (2), proves

\[
\boxed{
\begin{aligned}
&\left\|\mathbb E[\mathcal A_a(V,m)\mid Z_a]
-s_{\Phi_a(V\cdot\nabla f+(\frac12\nabla\cdot V+m)f)}(Z_a)
\right\|_2\\
&\hspace{12mm}\le C_{f,V,m,\varepsilon}
\left(b_a^2a^{-3}+|b_a|^3a^{-4}+|b_a|a^{-1}\right)\\
&\hspace{12mm}=C_{f,V,m,\varepsilon}
\left(a^{3-2\Delta}+a^{5-3\Delta}+a^{2-\Delta}\right).
\end{aligned}}
\tag{19}
\]

The Gaussian estimates are dimension-free in the Euclidean source-vector and Hilbert–Schmidt matrix norms; the smooth-source constants may still grow with the harmonic cutoff. Every exponent in (19) is positive for \(0<\Delta<3/2\). A separate absolute Taylor estimate for the two quarter-turns would instead give \(a^{2-2\Delta}\). Equation (15) is the additional spatial cancellation that improves that estimate.

## Compact local response for the complete spherical insertion

Use the actual full whitened harmonic vector \(X_{a,L}\) and the rotation matrix \(B_L\) from [the information note](conformal-rigidity.md#native-finite-record-affinity). Its source vector \(f_L\) consists of fixed linear combinations of the stereographic tests. For the chosen sphere generator,

\[
v(x)=\frac{|x|^2-1}{2}e_1-x_1x,
\qquad \nabla\cdot v=-3x_1,
\qquad
D_vf=v\cdot\nabla f+(1-\Delta/3)(\nabla\cdot v)f,
\tag{20}
\]

and \(D_vf_h=f_{Jh}\). Thus \(\Phi_a(D_vf_L)=B_LX_{a,L}\) exactly. Keep the full signal and the fixed Riesz-matched observation noise; neither is cut off here.

Let \(\chi_R\) be the physical cutoff from the spherical construction. Choose compact coefficients

\[
V_R=\chi_Rv,\qquad
m_R=(1-\Delta/3)\chi_R\nabla\cdot v
-\tfrac12\nabla\cdot(\chi_Rv).
\tag{21}
\]

The cutoff derivative is retained, and cancels exactly in the test generator:

\[
V_R\cdot\nabla f+\bigl(\tfrac12\nabla\cdot V_R+m_R\bigr)f
=\chi_R D_v f.
\tag{22}
\]

Define the single microscopic response
\(\mathcal A_{a,R}=\mathcal A_a(V_R,m_R)\). It is independent of \(L\) and \(\varepsilon\). The spherical covariance envelope gives, for every fixed \(L\),

\[
\|\Phi_a((1-\chi_R)D_v f_L)\|_2
\le C_L R^{-3+\Delta}.
\tag{23}
\]

Apply (19) and the \(\varepsilon^{-1}L^2\) insertion bound from (2). For the actual angular score \(s_{a,L}\),

\[
\boxed{
\left\|s_{a,L}(Z_{a,L})
-\mathbb E[\mathcal A_{a,R}\mid Z_{a,L}]\right\|_2
\le C_{L,\varepsilon}R^{-3+\Delta}
+C_{L,R,\varepsilon}
\left(a^{3-2\Delta}+a^{5-3\Delta}+a^{2-\Delta}\right).
}
\tag{24}
\]

The limits are ordered: first the mesh at fixed \(L,R\), then \(R\to\infty\) at fixed \(L\). No uniform estimate on the displayed smooth-source constants as \(L,R\to\infty\) is claimed or needed for this fixed-record comparison. There is no unresolved boundary insertion hidden in (24).

Equation (24) identifies the native object for the current global criterion: the posterior projection of the explicit local response (7), with (21). A bound for these projections that remains finite after the stated limits and uniformly in \(L\) would imply the preceding angular Fisher criterion. This is a spherical application of the inherited bridge, with the cutoff passage written explicitly; it does not establish that bound.

## What local stationarity does and does not remove

Normalization in (4) gives \(\mathbb E\mathcal A_{a,R}=0\). It does not give
\(\mathbb E[\mathcal A_{a,R}\mid Z_{a,L}]=0\): the observed field depends on the spins changed by each transformation. Equation (5) records exactly this dependence.

There is an elementary raw-variance bound. Each local density defect has conditional mean zero given all spins outside its transformed site or edge. Its covariance with another defect therefore vanishes if that second defect depends on none of the transformed spins. Since the interaction and transformations have fixed range, each defect has nonzero covariance with only a uniformly bounded number of other defects. The local densities are uniformly bounded at fixed \(\beta_c\). Consequently

\[
\|\mathcal A_a(V,m)\|_2^2
\le C_{\beta_c}\left[
\sum_{x,i}\frac{|V_i(a(x+e_i/2))|^2}{a^2}
+\sum_x|m(ax)|^2\right]
\le C_{V,m}a^{-5}.
\tag{25}
\]

This uses no critical correlation estimate, but it still diverges. Conditional contraction alone therefore gives only \(O(a^{-5/2})\) for the posterior norm, far above what (24) requires. A new estimate must exploit how that local response projects onto the macroscopic field record, with the signed edge difference intact. Its centering or ordinary raw variance is insufficient.

An attempt to replace the projection by a local heatbath stationarity argument has a distinct obstruction. In a finite free box, let

\[
\mathcal L F=\sum_xc_x(\sigma)(F(\sigma^x)-F(\sigma)),
\qquad c_x=\tfrac12\left(1-\sigma_x\tanh H_x\right),
\quad H_x=\beta_c\sum_{y\sim x}\sigma_y.
\]

For \(F=\sum_xd_x\sigma_x\),

\[
\mathcal E(F,F)
=\sum_xd_x^2\,\mathbb E\operatorname{sech}^2H_x
\le\sum_xd_x^2.
\tag{26}
\]

For a fixed normalized smooth source, the latter sum is \(O(a^{3-2\Delta})\), while its variance has a positive limit under the field hypotheses. Spectral Cauchy–Schwarz on this finite reversible chain gives

\[
\langle F,(-\mathcal L)^{-1}F\rangle
\ge\frac{\operatorname{Var}(F)^2}{\mathcal E(F,F)}
\gtrsim a^{-(3-2\Delta)}.
\tag{27}
\]

Thus reconstructing the field from its local heatbath residual costs a divergent inverse even before addressing angular cancellation. The infinite-volume inverse may fail to exist for a fixed source; (27) asserts no infinite-volume inverse or spectral-gap bound. The direct finite-transform proof of (24) avoids this additional dynamical assumption altogether.

## A static tensor identity and its limitation

There is also a static representation of the angular numerator that confirms why a full Gaussian Stein-defect estimate would be unnecessarily strong. In a finite free box, the [Edwards–Sokal representation](https://doi.org/10.1103/PhysRevD.38.2009) gives independent fair cluster signs conditional on the FK bonds:

\[
X=\sum_C\eta_Cw_C,\qquad w_C=\sum_{x\in C}q_x,
\qquad R_C=\sum_{D\ne C}\eta_Dw_D.
\tag{28}
\]

The fundamental theorem of calculus for the two possible signs proves, for smooth \(F\),

\[
\mathbb E[X_iF(X)]
=\mathbb E\sum_C(w_C)_i
\frac{F(R_C+w_C)-F(R_C-w_C)}2
=\int\partial_jF(y)M_{ij}(dy),
\tag{29}
\]

where the symmetric positive matrix measure is

\[
M(dy)=\mathbb E\sum_Cw_Cw_C^T
\int_{-1}^1\frac{dt}{2}\,\delta_{R_C+tw_C}(dy).
\tag{30}
\]

After convolution with the observation Gaussian, write \(M_\varepsilon=M*\varphi_{\varepsilon^2I}\). If \(p\) is the density of \(X+\varepsilon\xi\), then

\[
\operatorname{div}M_\varepsilon=-p\,\mathbb E[X\mid Z=z],
\qquad
\dot p=\tfrac12\operatorname{div}\operatorname{div}[B,M_\varepsilon]
\tag{31}
\]

for any skew angular generator \(B\). Scalar matrix components cancel exactly. No ordinary differential Stein kernel supported on the discrete spin field has been assumed; the line-segment measure (30) is essential.

This identity has not produced a usable uniform estimate. Its segments have length \(2|w_C|\), a whole cluster contribution, so the single-site small displacement used in (17) is absent. Large cluster contributions cannot simply be discarded in a non-Gaussian limit. Moreover, a matrix commutator norm need not vanish for a rotation-invariant interacting law; its double divergence in (31) is the actual score. The local response comparison (24) is therefore the more concrete progress of this batch.

The original scaling limit, its exponent, non-Gaussianity, and the uniform angular response bound remain unresolved. No transformed law is set equal to the original law, and no positive fourth envelope is suppressed. The source correction at the beginning applies to the manuscript's contribution claim, not to the validity of the rederived finite identities.
