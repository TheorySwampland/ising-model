# Auxiliary boundary experiment on the positive Coulomb branch

Date: 2026-10-12. Assume the positive-amplitude branch \(A_c>0\) of this unit's [classical field-limit theorem](classical-field-limit.md). This note proves compression of complete spin and auxiliary records in any strip of width \(o(N)\) to finitely many smooth plane observations, uniformly for magnetic parameters in compact sets. The reconstruction errors vanish in both directions of chi-squared divergence, and hence in both relative entropies and total variation. In particular the additional auxiliary boundary channel has vanishing actual finite-strength information on this branch, even though the earlier bulk majorant for its free-boundary budget did not vanish.

The reflection-saturation mechanism and nonlinear conditional Dirichlet limit are inherited from [Coulomb boundary saturation](../../critical-3d-ising-conformal-limit/work/coulomb-boundary-saturation.md) and [Coulomb plane trace](../../critical-3d-ising-conformal-limit/work/coulomb-plane-trace.md). They are not new claims here. The additions are the full classical scale family, arbitrary growing strips of vanishing macroscopic width, the auxiliary and joint records, and the parameter-uniform likelihood and bidirectional information estimates. No conclusion establishes or excludes \(A_c>0\).

## Branch, source, and observed strip

Use the prescribed critical free spin state and its unchanged classical normalization

\[
X_N(f)=N^{-5/2}\sum_x f(x/N)\sigma_x,
\qquad X_N\Longrightarrow\mathsf G,
\qquad E[\mathsf G(f)\mathsf G(g)]
=A_c\iint\frac{f(x)g(y)}{|x-y|}\,dx\,dy.
\tag{1}
\]

The convergence is along all real \(N\to\infty\), with every mixed Schwartz moment. Fix real \(f_1,\ldots,f_d\in C_c^\infty(H_+)\), where \(H_+=\{x_1>0\}\), and set

\[
U_N=(X_N(f_1),\ldots,X_N(f_d)),\qquad
Z_N(t)=E e^{t\cdot U_N},\qquad
\frac{dP_{N,t}}{dP}=e^{t\cdot U_N}/Z_N(t),
\quad t\in\mathbb R^d.
\tag{2}
\]

Here \(P\) is the exact joint lift

\[
\phi=B\sigma+\xi,\qquad B=\lambda I+\beta_c\mathsf A,
\qquad \lambda>6\beta_c\text{ fixed},
\qquad \xi\sim N(0,B)\text{ independently of }\sigma.
\tag{3}
\]

Only the spin variable is magnetically tilted in (2). Thus its marginal is precisely the actual magnetic perturbation of the original state, and the conditional Gaussian kernel in (3) is unchanged. The normalization \(Z_N(t)\) is always the original source normalizer.

Let \(k_N\ge0\) be any deterministic integer sequence with \(k_N/N\to0\). Define the complete strip

\[
S_N=\{x\in\mathbb Z^3:|x_1|\le k_N\}
\tag{4}
\]

and the three observation sigma-fields

\[
\mathscr S_N=\sigma(\sigma_x:x\in S_N),\qquad
\mathscr H_N=\sigma(\phi_x:x\in S_N),\qquad
\mathscr J_N=\mathscr S_N\vee\mathscr H_N.
\tag{5}
\]

Each includes the entire tangential plane. These are countably generated records, so their regular conditional kernels can be taken on the corresponding product spaces. Every fixed smooth plane test used below, in contrast, observes finitely many sites at each \(N\).

## The trace input and its auxiliary version

Write \(\alpha=\lambda+6\beta_c\). For \(h\in C_c^\infty(\mathbb R^2)\), define

\[
T_N(h)=N^{-3/2}\sum_z h(z/N)\sigma_{(0,z)},\qquad
H_N(h)=\alpha^{-1}N^{-3/2}\sum_z h(z/N)\phi_{(0,z)}.
\tag{6}
\]

The physical plane trace converges jointly with the bulk field to the Gaussian trace \(T\), with

\[
E[T(h)T(g)]
=A_c\iint\frac{h(z)g(w)}{|z-w|}\,dz,dw.
\tag{7}
\]

This full-scale use of the inherited plane theorem requires no new selector. Indeed the native momentum theorem gives \(\chi_N/N^2\to A_c I_Q>0\), where \(I_Q=\int_{[-1,1]^3}|x|^{-1}dx\), while the infrared estimate gives \(\chi_m\le Cm^2\). Consequently, for any fixed \(1<a<2\),

\[
\chi_m/\chi_N\le C(m/N)^2\le C(m/N)^a,
\qquad 1\le m\le N,
\tag{8}
\]

along all sufficiently large scales. These are the small-scale bounds required by the cited [plane trace proof](../../critical-3d-ising-conformal-limit/work/coulomb-plane-trace.md#trace-passage). Its normalization differs from (6) by the deterministic factor \(\sqrt{\chi_N}/N\to\sqrt{A_cI_Q}\). It therefore supplies (7), joint convergence, and all mixed moments at the present normalization.

There is also the exact auxiliary comparison

\[
\boxed{\|H_N(h)-T_N(h)\|_2\longrightarrow0.}
\tag{9}
\]

To prove it, expand \(B\sigma\) in (3). Its two normal-neighbor terms are the same plane averages on heights \(\pm1\); their differences from height zero tend to zero in \(L^2\). For this last assertion, the covariance Riemann sums on any two fixed-offset planes have the same limit (7): the native limit \(|x|G(x)\to A_c\) treats separated points and the bound \(G(x)\le C/(1+|x|)\) gives a uniform integrable two-dimensional diagonal budget. The tangential neighbors shift \(h\) by \(\pm e_i/N\), whose error tends to zero by smoothness and the same covariance bound. The coefficients sum to \(\alpha\). Finally the Gaussian noise term has variance at most

\[
C_\lambda N^{-3}\sum_z h(z/N)^2=O_h(N^{-1}).
\tag{10}
\]

All these observations have uniform exponential moments for every fixed real parameter. For the spin terms this follows from the Ising pairing bound applied to the positive absolute-coefficient envelope, whose variance is uniformly bounded. The additional Gaussian term is independent and has the displayed bounded variance. Thus (9), uniform higher moments, and the joint trace theorem imply joint bulk/physical-trace/auxiliary-trace convergence, all mixed moments, and locally uniform moment-generating-function convergence. In particular replacing a physical trace vector by its auxiliary version inside any fixed finite-dimensional exponential decoder is legitimate in \(L^2\), uniformly on compact real parameter sets.

## A reflection bound with a moving strip

Let \(\theta_j\) be reflection in the lattice plane \(x_1=j\). For any real function \(F(U_N)\) with finite second moment, and any of the records \(\mathscr A_N\) in (5),

\[
\boxed{
\|E[F(U_N)\mid\mathscr A_N]\|_2^2
\le E[F(U_N)F(\theta_{k_N+1}U_N)]
}
\tag{11}
\]

for all sufficiently large \(N\). For the spin record alone, \(k_N\) instead of \(k_N+1\) also works. The compact supports of the sources are a positive distance inside \(H_+\), so they lie strictly above both planes eventually.

Here is the conditional-law justification. In a finite free box symmetric about a plane \(x_1=j\), the strict upper and lower halves are conditionally independent given that plane. Reflection identifies the two conditional distributions. For any lower-closed-half observable \(Q\), conditional Cauchy–Schwarz gives

\[
|E[F(U_N)Q]|^2
\le E[F(U_N)F(\theta_jU_N)]\,EQ^2.
\tag{12}
\]

First keep the source and \(Q\)'s finite spin support fixed and exhaust symmetric free boxes. Then take the supremum over finite lower-half observables, which are dense in the complete lower-half \(L^2\) space. This proves the same bound for its full conditional projection in the actual infinite state. No infinite-half-space factorization is assumed.

The auxiliary strip, including its joint record with the spin strip, is a parameter-independent randomization of the enlarged spin strip \(|x_1|\le k_N+1\): its auxiliary means read only these spins, and its Gaussian noise is independent of every spin. Conditional projection through this randomization cannot increase prediction energy. Apply (12) at \(j=k_N+1\) to obtain (11). This argument has no factor depending on the number of recorded sites or on the strip width.

The reflected test in (11) differs from its reflection at zero by a translation of size \(2(k_N+1)/N\). Every relevant Schwartz seminorm of that difference tends to zero. Positive-envelope moment bounds pay this moving-test error, including in joint exponentials uniformly on compact parameter sets. Thus the reflected source pair in (11) has the same limit as reflection in the fixed continuum plane.

## Gaussian trace decoder

Let \(U=(\mathsf G(f_i))_{i\le d}\), let \(\theta\) reflect in \(x_1=0\), and put

\[
C_{ij}=E[U_iU_j],\qquad
R_{ij}=E[U_i\mathsf G(f_j\circ\theta)]
=A_c\iint\frac{f_i(x)f_j(y)}{|x-\theta y|}\,dx\,dy.
\tag{13}
\]

The Coulomb Markov decomposition identifies \(R\) as the covariance of the trace predictor of \(U\), and \(C-R\) as its independent Dirichlet residual covariance. The exact normalization and the identity between reflected moments and conditional trace norms are verified in the inherited [Coulomb saturation proof](../../critical-3d-ising-conformal-limit/work/coulomb-boundary-saturation.md#continuum-identity). In tangential momentum this is the factorization of \(2\pi A_c e^{-|k||t-s|}/|k|\) at normal time zero.

Choose real compact smooth plane tests \(h_1,h_2,\ldots\) with dense span in the trace covariance space, discarding linear dependencies. For \(T^m=(T(h_1),\ldots,T(h_m))\), define

\[
K_m=\operatorname{Cov}(T^m),\qquad
B_m=\operatorname{Cov}(U,T^m)K_m^{-1},\qquad
R_m=B_mK_mB_m^{\mathsf T}.
\tag{14}
\]

The matrices \(K_m\) are positive definite since the plane spectral density is \(2\pi A_c/|k|\). Density and the Gaussian Markov decomposition give

\[
0\preceq R_m\preceq R_{m+1}\preceq R,
\qquad R_m\longrightarrow R.
\tag{15}
\]

For \(\mathscr A_N=\mathscr S_N\) or \(\mathscr J_N\), let \(V_N^m=(T_N(h_j))_{j\le m}\). For \(\mathscr A_N=\mathscr H_N\), use \(V_N^m=(H_N(h_j))_{j\le m}\). Each is a function of the record it is intended to compress. Define the fixed continuum decoder

\[
\ell_{m,t}(v)=
\exp\{t^{\mathsf T}B_mv-\tfrac12t^{\mathsf T}R_mt\}.
\tag{16}
\]

Its coefficients depend on the limiting covariance and the chosen fixed tests, not on a microscopic regression fitted separately at each scale.

## Uniform magnetic likelihood control

The actual likelihood of the observed record is

\[
L_{N,t}^{\mathscr A}
=E[e^{t\cdot U_N}\mid\mathscr A_N]/Z_N(t).
\tag{17}
\]

For every compact \(K\subset\mathbb R^d\), put

\[
\varepsilon_m(K)=\sup_{t\in K}
\left[e^{t^{\mathsf T}Rt}-e^{t^{\mathsf T}R_mt}\right].
\tag{18}
\]

Then \(\varepsilon_m(K)\to0\), and all three records obey

\[
\boxed{
\limsup_{N\to\infty}\sup_{t\in K}
E\left|L_{N,t}^{\mathscr A}-\ell_{m,t}(V_N^m)\right|^2
\le\varepsilon_m(K).}
\tag{19}
\]

To prove this, take \(F=e^{t\cdot U_N}\) in (11) and retain the exact denominator \(Z_N(t)^2\). Joint Gaussian convergence and the exponential bounds give, uniformly on \(K\),

\[
\limsup_N\|L_{N,t}^{\mathscr A}\|_2^2
\le e^{t^{\mathsf T}Rt}.
\tag{20}
\]

At every fixed \(m\), the two other terms in the squared error satisfy

\[
E[L_{N,t}^{\mathscr A}\ell_{m,t}(V_N^m)]
\longrightarrow e^{t^{\mathsf T}R_mt},
\qquad
E[\ell_{m,t}(V_N^m)^2]
\longrightarrow e^{t^{\mathsf T}R_mt},
\tag{21}
\]

uniformly on \(K\). The first equality uses the conditional-projection identity before taking the joint source/trace limit. Equations (20)–(21) prove (19). These passages follow from native joint moment-generating-function convergence, not merely convergence of fourth moments. Variational projection also gives the matching lower bound as \(m\to\infty\); consequently

\[
\sup_{t\in K}
\left|\|L_{N,t}^{\mathscr A}\|_2^2-e^{t^{\mathsf T}Rt}\right|
\longrightarrow0.
\tag{22}
\]

## Fixed-kernel reconstruction in both information directions

Let \(\mathsf Q_{N,m}^{\mathscr A}\) be the zero-field conditional kernel giving the complete record \(\mathscr A_N\) from its finite trace vector \(V_N^m\). Under the original record law, the density of the reconstructed tilted record

\[
\widehat P_{N,t,m}^{\mathscr A}
=P_{N,t}^{V_N^m}\mathsf Q_{N,m}^{\mathscr A}
\tag{23}
\]

is \(\widehat L_{N,t,m}=E[L_{N,t}^{\mathscr A}\mid V_N^m]\). The kernel is independent of \(t\). Orthogonal projection and (19) give

\[
\limsup_N\sup_{t\in K}
E|L_{N,t}^{\mathscr A}-\widehat L_{N,t,m}|^2
\le\varepsilon_m(K),
\tag{24}
\]

and hence total-variation error at most \(\frac12\sqrt{\varepsilon_m(K)}\) in this limiting order.

There is a stronger finite-strength conclusion. For every observation sigma-field \(\mathscr F\), every fixed \(q\ge1\), and \(t\in K\), its likelihood

\[
L^{\mathscr F}=E[e^{t\cdot U_N}\mid\mathscr F]/Z_N(t)
\]

satisfies

\[
\boxed{\sup_{N\ge N_0,\ t\in K,\ \mathscr F}E[(L^{\mathscr F})^q+(L^{\mathscr F})^{-q}]<\infty.}
\tag{25}
\]

For positive powers, apply conditional Jensen and the uniform exponential bound for \(U_N\). For inverse powers, conditional Jensen first gives

\[
(L^{\mathscr F})^{-q}
\le Z_N(t)^q e^{-q\,t\cdot E[U_N\mid\mathscr F]}
\le Z_N(t)^qE[e^{-q\,t\cdot U_N}\mid\mathscr F].
\tag{26}
\]

The resulting expectation is uniformly bounded on \(K\). These estimates use the original source normalizer, and are uniform in the dimension and complexity of the observed record.

For two such densities \(r,s\) on the same original record space, Hölder and interpolation give

\[
\chi^2(rP\Vert sP)
=E\frac{(r-s)^2}{s}
\le(E|r-s|^4)^{1/2}(Es^{-2})^{1/2}
\le C_K\bigl(E|r-s|^2\bigr)^{1/3}.
\tag{27}
\]

The last step uses the uniform eighth moments from (25) and \(\|r-s\|_4\le\|r-s\|_2^{1/3}\|r-s\|_8^{2/3}\). The reversed chi-squared divergence has the same bound. Apply this with \(r=L_{N,t}^{\mathscr A}\), \(s=\widehat L_{N,t,m}\). Since relative entropy is at most the corresponding chi-squared divergence,

\[
\boxed{
\begin{aligned}
\lim_{m\to\infty}\limsup_{N\to\infty}\sup_{t\in K}
\bigl[\chi^2(P_{N,t}^{\mathscr A}\Vert\widehat P_{N,t,m}^{\mathscr A})
+\chi^2(\widehat P_{N,t,m}^{\mathscr A}\Vert P_{N,t}^{\mathscr A})\bigr]
=0.
\end{aligned}}
\tag{28}
\]

Both relative entropies and total variation vanish as well. More explicitly, the limsup of the sum in (28) is at most \(C_K\varepsilon_m(K)^{1/3}\). This argument does not substitute an infinitesimal Fisher expansion for finite-strength entropy. Each finite record is chosen before the scale limit; no rate for a growing decoder dimension or unbounded magnetic-parameter window is asserted.

## The actual auxiliary channel adds asymptotically no information

The records \(\mathscr S_N\subset\mathscr J_N\) are nested. Therefore

\[
E|L_{N,t}^{\mathscr J}-L_{N,t}^{\mathscr S}|^2
=\|L_{N,t}^{\mathscr J}\|_2^2-\|L_{N,t}^{\mathscr S}\|_2^2
\longrightarrow0
\tag{29}
\]

uniformly for \(t\in K\), by (22). Let \(\mathsf R_{0,N}\) be the original conditional kernel generating \(\phi_{S_N}\) from \(\sigma_{S_N}\), retaining the input spin record. The reconstructed joint-record law \(P_{N,t}^{\mathscr S}\mathsf R_{0,N}\) has density \(L_{N,t}^{\mathscr S}\) relative to the original joint-record law. Equations (25)–(27) now prove

\[
\boxed{
\sup_{t\in K}\bigl[
D(P_{N,t}^{\mathscr J}\Vert P_{N,t}^{\mathscr S}\mathsf R_{0,N})
+D(P_{N,t}^{\mathscr S}\mathsf R_{0,N}\Vert P_{N,t}^{\mathscr J})
\bigr]\longrightarrow0,}
\tag{30}
\]

and the same holds for the two chi-squared divergences and total variation. The forward entropy in (30) is exactly the average, under the actual tilted spin-strip law, of

\[
D\bigl(P_{N,t}(\phi_{S_N}\mid\sigma_{S_N})
\Vert P(\phi_{S_N}\mid\sigma_{S_N})\bigr).
\tag{31}
\]

Thus the additional boundary channel is paid at its actual finite strengths, with the moving conditional marginal retained. It is not bounded by replacing the free-half-space response by a bulk covariance. The opposite randomization, from auxiliary strip to spin strip, is in fact exact for these sources once their supports lie outside the strip: its original product Bernoulli conditional kernel is then independent of \(t\), as in the preceding [finite separator theorem](auxiliary-collective-locality.md).

At the level of the linear source, the same reflection and trace squeeze gives

\[
E\left|
E[U_N\mid\mathscr J_N]-E[U_N\mid\mathscr S_N]
\right|^2\longrightarrow0.
\tag{32}
\]

The norm is Euclidean for the finite source vector. This is the vanishing actual zero-field prediction gain; it does not assert that the deterministic upper budget \(\mathcal B_I\) from the finite separator theorem tends to zero.

## What remains at a free boundary

The inherited conditional Dirichlet conclusion extends to these strips by the same reflection bound and trace approximations: after subtracting each record's own conditional mean, every fixed finite positive-half-space source vector has the Gaussian Dirichlet conditional limit. The new likelihood statements strengthen the magnetic observation experiment, rather than identifying a different spin law.

In particular neither (28) nor (30) reconstructs the full magnetically tilted bulk law from the boundary alone. Its independent Dirichlet component has covariance \(C-R\) and retains source response. More importantly, conditioning the original critical state on a typical microscopic record is different from deleting the crossing bonds to create a zero-field free half-space. The established image comparison has the direction

\[
G_{H_+}^{\mathrm f}(x,y)
\ge G(x-y)-G(x-\theta y).
\tag{33}
\]

It supplies a Dirichlet lower bound on the Coulomb branch, not the reverse bound needed to identify the free-half-space scaling law or to control its boundary potential square. The present averaged likelihood estimates are not uniform over imposed boundary configurations and do not cover the free-boundary deletion event by a change of normalization.

Thus the hidden information in the actual auxiliary boundary channel is removed on the \(A_c>0\) branch at a fixed macroscopic plane, including every strip of vanishing rescaled thickness. The missing free-boundary comparison and the unresolved sign of \(A_c\) remain unchanged. No strict fixed-model negation or complete non-Gaussian conformal limit is claimed.

The predecessor comparison covered the complete Coulomb saturation and plane-trace proofs, and the stated projection scopes of [separated-source plane prediction](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/separated-source-plane-prediction.md), [hard-plane linear energy continuity](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/hard-plane-linear-energy-continuity.md), [natural plane faithfulness](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/natural-plane-faithfulness-and-bulk-projection.md), and [Dirichlet compatibility](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/unconditional-plane-dirichlet-compatibility.md). Their linear and conditional endpoint results are credited rather than relabeled. The strip, auxiliary-channel, and likelihood extensions were developed with the delegated Coulomb-plane exploration. No independent review or numerical evidence is claimed.
