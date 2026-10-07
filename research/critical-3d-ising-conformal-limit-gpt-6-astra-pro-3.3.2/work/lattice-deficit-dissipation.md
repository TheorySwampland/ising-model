# Raw log-MGF convexity, lattice dissipation, and the original Gaussian path

Research batch 19, 2026-10-07. Independent derivation for Ising 3.3.2, following published batch 18 at `91c43611e02727505384054bbc1d41f7e1c51496`. The complete independent [proof review](review-lattice-deficit-dissipation.md) and [root reconstruction](review-nineteenth-batch-root.md) record the exact reading and source scope. Other units remain read-only. The base law throughout is the actual translation-invariant, spin-flip-symmetric critical free Ising state on \(\mathbb Z^3\). The arguments in Sections 1–4 also apply to any stationary symmetric Ising ferromagnet for which the retained positive-field covariance comparison holds.

## 1. Scope and comparison with the retained work

The following are **already proved** in this unit and are dependencies, not new claims here.

* `work/fourth-cumulant-matrix-and-field-comparison.md`, Sections 1–3 and 7: the signed-test positive-field Loewner covariance comparison; convexity of the raw **fourth** defect on the positive source cone; its fourth-root Minkowski inequality and contraction under mixtures of integer translations, including lattice heat convolution.
* `work/positive-tilt-radial-response.md`, (PR20)–(PR22): the exact normalized Gaussian scalar log-MGF scale response. Writing that response with the new finite-tilt endpoint operator does not produce a new scalar evolution equation.
* `work/gaussian-law-flow-gradient-energy.md`, Section 4, (4.1)–(4.5), and `work/gaussian-law-flow-signed-energy.md`, Sections 5–7, especially (6.7): the actual continuous-center Gaussian law flow already contains a nonnegative real-tilt dissipation and the opposite normalization compensation, with an absolute exponentially small lattice-center remainder. The latter file also proves eventual strict decrease of the raw mass-normalized fourth defect and exact center-averaged raw fourth contraction, with the phase-mixture variance correction retained.
* `work/uniform-real-tilt-cumulant-control.md`, (UC11)–(UC13): the positive-envelope covariance-loss bound and native broadened-Gaussian fourth-defect comparison.
* `work/finite-tilt-endpoint-response.md`, Sections 1–6: the finite-tilt positive operator \(A_{f,z}\), its row identity and its scalar mass. Its centered domain is the stated \(L^2(\nu_f)\) completion.

A full-text search of this unit's `work/**/*.md` for raw/log-MGF/deficit convexity, source Hessians, Bregman divergences, positive-cone convexity, source convolution and lattice heat contraction found the dependencies above. In particular, the fourth-order source contraction and the continuous-center all-order Gaussian balance are retained prior results. The additions recorded here are the complete raw log-MGF functional's positive-cone convexity and exact integer-translation Bregman dissipation, together with an explicit source-space passage from that lattice generator to the **original** normalized Gaussian path. The last passage has a remainder integrable relative to \(|z|^4B_N\), without using a positive lower limiting Binder defect or any rate for it. No claim of external priority is made.

## 2. Full raw functional and positive-cone convexity

For real \(h\in\ell^1(\mathbb Z^3)\), write

\[
M_h=\sum_u h_u\sigma_u,\qquad
\mathcal Z(h)=\mathbb E_0e^{M_h},\qquad
\langle r,Gs\rangle=\operatorname{Cov}_0(M_r,M_s),
\]

and define the raw Gaussian log-MGF deficit

\[
\mathcal F(h)=\frac12\langle h,Gh\rangle-\log\mathcal Z(h).
\tag{RD1}
\]

The quadratic form uses the source's **actual** variance. No normalization to variance one enters (RD1). Bounded spins give \(|M_h|\le\|h\|_1\), so \(\mathcal F\) is a smooth real functional on \(\ell^1\), with differentiation locally uniform on bounded \(\ell^1\) sets. For signed \(r,s\in\ell^1\),

\[
\begin{aligned}
D\mathcal F(h)[r]
 &=\langle h,Gr\rangle-\mathbb E_hM_r,\\
D^2\mathcal F(h)[r,s]
 &=\operatorname{Cov}_0(M_r,M_s)-\operatorname{Cov}_h(M_r,M_s).
\end{aligned}
\tag{RD2}
\]

Here \(\mathbb E_h\) is the tilt by \(e^{M_h}/\mathcal Z(h)\), and **its actual means are subtracted** in every tilted covariance.

For \(h\ge0\), the retained positive-field Loewner theorem gives

\[
D^2\mathcal F(h)[r,r]\ge0
\qquad(r\text{ signed}).
\tag{RD3}
\]

Every segment between two nonnegative sources remains in the nonnegative cone. Thus \(\mathcal F\) is convex on that cone. Also \(\mathcal F(0)=0\), \(D\mathcal F(0)=0\), so

\[
\mathcal F(h)\ge0\qquad(h\ge0).
\tag{RD4}
\]

These statements pass from finite free boxes and finite source cutoffs while retaining the chosen infinite-state coefficients. All source sums and their exponential derivatives have deterministic bounds at each fixed source. The limiting finite-box source variance need not equal its infinite-state value before the limit. Alternatively, (RD2) is proved directly in the boundedly tilted infinite state after passing the covariance comparison.

Let \((\tau_xh)(u)=h(u-x)\). Stationarity gives \(\mathcal F(\tau_xh)=\mathcal F(h)\). For any probability mass function \(p\) on integer translations, Jensen therefore yields

\[
\boxed{\mathcal F(p*h)\le\mathcal F(h)\qquad(h\ge0).}
\tag{RD5}
\]

For a countable mixture, put the omitted tail mass at translation zero, apply finite Jensen, then use \(\ell^1\) convergence and continuity of \(\mathcal F\). This is a convolution of deterministic sources in the same original spin law. It is not a mixture of spin laws or a phase-averaged law.

For fixed \(h\),

\[
\mathcal F(th)=-\frac{t^4}{24}\kappa_4(M_h)+O_h(t^6).
\]

Thus (RD5) contains the retained raw fourth-defect contraction as its first nonzero Taylor coefficient. No sign of each higher mixed cumulant is asserted or needed.

## 3. Exact lattice heat dissipation, with the translation factor checked

Use the lattice generator

\[
\Delta_d=\sum_{i=1}^3(\tau_{e_i}+\tau_{-e_i}-2I),
\qquad \delta_i=\tau_{e_i}-I.
\tag{RD6}
\]

This is the continuous-time nearest-neighbor random-walk generator with rate one for each of the six neighbors. It is bounded on \(\ell^1\), and \(e^{s\Delta_d}\) is positive, mass-preserving convolution.

For two nonnegative sources, let

\[
\mathsf B(k,h)=\mathcal F(k)-\mathcal F(h)-D\mathcal F(h)[k-h]\ge0.
\tag{RD7}
\]

Translation invariance gives

\[
\mathsf B(\tau_{-e_i}h,h)=\mathsf B(h,\tau_{e_i}h).
\]

The sum of the two opposite translation Bregman divergences is consequently

\[
\begin{aligned}
&\mathsf B(\tau_{e_i}h,h)+\mathsf B(\tau_{-e_i}h,h)\\
&\quad=\mathsf B(\tau_{e_i}h,h)+\mathsf B(h,\tau_{e_i}h)\\
&\quad=\int_0^1D^2\mathcal F((1-t)h+t\tau_{e_i}h)
                       [\delta_i h,\delta_i h]\,dt.
\end{aligned}
\tag{RD8}
\]

In the last equality one integrates the gradient difference along the source segment. There is **no extra factor two** and no residual \((1-t)\) weight after the opposite directions have been paired.

Define the complete lattice dissipation

\[
\boxed{
\mathscr D(h)=\sum_{i=1}^3\int_0^1
\left\{\operatorname{Var}_0(M_{\delta_i h})-
\operatorname{Var}_{(1-t)h+t\tau_{e_i}h}(M_{\delta_i h})\right\}dt
\ge0.
}
\tag{RD9}
\]

All interpolating fields are nonnegative. Their variances are not set to one. Since each translated value of \(\mathcal F\) equals \(\mathcal F(h)\), (RD7)–(RD8) give

\[
D\mathcal F(h)[\Delta_dh]=-\mathscr D(h).
\tag{RD10}
\]

In particular, for \(h_s=e^{s\Delta_d}h_0\), \(h_0\ge0\) in \(\ell^1\),

\[
\boxed{\frac d{ds}\mathcal F(h_s)=-\mathscr D(h_s).}
\tag{RD11}
\]

This is exact on the original lattice. The \(\ell^1\) chain rule justifies the derivative on each finite time interval. A direct differential consequence of raw-source convexity is therefore available at every spectator order at once.

## 4. Normalizing the heat path adds an opposite term

Let \(g_s=e^{s\Delta_d}g_0\) for nonnegative nonzero \(g_0\in\ell^1\), and set

\[
v_s=\langle g_s,Gg_s\rangle>0,\qquad
f_s=\frac{g_s}{\sqrt{v_s}},\qquad X_s=M_{f_s}.
\tag{RD12}
\]

The strict positivity follows, for example, from nonnegative zero-field two-point functions and the positive diagonal. Translation invariance and symmetry of \(G\) imply the exact summation-by-parts relation

\[
\langle g,G\Delta_dg\rangle
=-\sum_i\operatorname{Var}_0(M_{\delta_i g}).
\tag{RD13}
\]

Consequently

\[
\lambda_s:=\sum_i\operatorname{Var}_0(M_{\delta_i f_s})
=-\frac12\partial_s\log v_s\ge0,
\qquad
\partial_sf_s=\Delta_df_s+\lambda_sf_s.
\tag{RD14}
\]

For \(L_s(z)=\log\mathbb E_0e^{zX_s}\), write

\[
H_s(z)=\frac{z^2}{2}-L_s(z)=\mathcal F(zf_s),\qquad
D_s(z)=z^2-z\partial_zL_s(z).
\tag{RD15}
\]

For real \(z\ge0\), (RD10) and (RD14) give

\[
\boxed{\partial_sH_s(z)=\lambda_sD_s(z)-\mathscr D(zf_s).}
\tag{RD16}
\]

Spin flip extends this to negative real \(z\) by replacing the argument of \(\mathscr D\) with \(|z|f_s\). Both \(\lambda_sD_s(z)\) and \(\mathscr D(|z|f_s)\) are nonnegative; the first is the variance-normalization compensation. In particular (RD16) supplies no sign for the total derivative. Dividing (RD5) by a changing variance would discard precisely this term. The previously retained `native-gaussian-convolution-obstruction.md` already rules out a general normalized-source contraction inference; no such inference is made here.

## 5. The original Gaussian source and its centered residual

Return to the prescribed Gaussian family, with its original actual-state normalization:

\[
w_N(u)=e^{-|u|^2/(2N^2)},\quad
V_N=\langle w_N,Gw_N\rangle,\quad b_N=V_N^{-1/2},\quad
f_N=b_Nw_N,\quad X_N=M_{f_N},\quad \tau=\log N.
\tag{RD17}
\]

Let \(\Delta_c\) mean the ordinary Euclidean Laplacian of the smooth Gaussian, evaluated on lattice points, and set

\[
k_N=\frac12\partial_\tau\log V_N,\qquad c_N=3-k_N.
\]

Direct differentiation gives the old exact source identity

\[
\partial_\tau f_N=N^2\Delta_cf_N+c_Nf_N.
\tag{RD18}
\]

Introduce the explicit source error and the actual discrete Dirichlet coefficient

\[
E_N=N^2(\Delta_c-\Delta_d)f_N,\qquad
\lambda_N=N^2\sum_i\operatorname{Var}_0(M_{\delta_i f_N})\ge0.
\tag{RD19}
\]

Differentiating \(\langle f_N,Gf_N\rangle=1\) and using (RD13) yields

\[
\lambda_N=c_N+\langle f_N,GE_N\rangle.
\tag{RD20}
\]

Subtract this scalar part from the error:

\[
r_N=E_N-\langle f_N,GE_N\rangle f_N.
\tag{RD21}
\]

Then the original Gaussian source obeys

\[
\boxed{
\partial_\tau f_N=N^2\Delta_df_N+\lambda_Nf_N+r_N,
\qquad \operatorname{Cov}_0(X_N,M_{r_N})=0.
}
\tag{RD22}
\]

In particular the changing variance is retained exactly. The coefficient in (RD22) is \(\lambda_N\), not an assumed continuum value of \(c_N\).

### 5.1 A Gaussian envelope narrower than \(\sqrt2N\)

For any fixed \(1<\alpha<\sqrt2\), there is \(C_\alpha<\infty\), uniform over \(N\ge1\), such that

\[
|E_N(u)|+|r_N(u)|\le C_\alpha N^{-2}b_Nw_{\alpha N}(u).
\tag{RD23}
\]

To prove the first term, Taylor's theorem gives for each coordinate

\[
\begin{aligned}
&(\tau_{e_i}+\tau_{-e_i}-2)f_N(u)-\partial_i^2f_N(u)\\
&\quad=\frac16\int_0^1(1-s)^3
\{\partial_i^4f_N(u+se_i)+\partial_i^4f_N(u-se_i)\}\,ds.
\end{aligned}
\tag{RD24}
\]

Here \(\partial_i^4f_N(x)=b_NN^{-4}H_4(x_i/N)w_N(x)\), where \(H_4(t)=t^4-6t^2+3\). A polynomial times a Gaussian at a bounded shift is uniformly bounded by a Gaussian with any fixed larger width: since \(N\ge1\) and \(|s|\le1\), the strict width increase absorbs the linear shift and quartic polynomial. Multiplying (RD24) by \(N^2\) proves the \(E_N\) bound.

The retained native variance comparison

\[
V_{\beta N}/V_N\le\beta^6\qquad(\beta\ge1)
\tag{RD25}
\]

follows from the full positive Fourier representation of the sampled Gaussian (including aliases), as retained in `work/vacuum-cycle-localization.md`, Section 7, the proof immediately after (VC23). Indeed \(\widehat w_N(k)=(\sqrt{2\pi}N)^3\sum_{j\in\mathbb Z^3}e^{-N^2|k+2\pi j|^2/2}\) is positive and \(\widehat w_{\beta N}\le\beta^3\widehat w_N\) term by term. Integrating the square against the positive covariance spectral measure proves (RD25). Only its fixed-\(\beta\) uniform consequence is needed here. Covariance Cauchy–Schwarz and nonnegative entries of \(G\) now give

\[
\|M_{E_N}\|_{L^2(\mu_0)}\le CN^{-2},\qquad
|\langle f_N,GE_N\rangle|\le CN^{-2}.
\tag{RD26}
\]

Equation (RD21) and \(w_N\le w_{\alpha N}\) finish (RD23). In particular \(|\lambda_N-c_N|\le CN^{-2}\).

### 5.2 The actual endpoint \(L^2\) domain

Set

\[
\nu_N(u)=f_N(u)(Gf_N)(u),\qquad a_N^{\mathrm{res}}(u)=r_N(u)/f_N(u).
\]

Then \(\nu_N\) is a probability mass function. Equation (RD22) says \(\nu_N(a_N^{\mathrm{res}})=0\). Moreover

\[
\boxed{\|a_N^{\mathrm{res}}\|_{L^2(\nu_N)}\le CN^{-2}.}
\tag{RD27}
\]

Indeed choose \(\beta^2=\alpha^2/(2-\alpha^2)\), so

\[
\frac{w_{\alpha N}(u)^2}{w_N(u)}=w_{\beta N}(u).
\]

Using (RD23), followed by covariance Cauchy–Schwarz and (RD25),

\[
\begin{aligned}
\sum_u\frac{r_N(u)^2}{f_N(u)}(Gf_N)(u)
&\le CN^{-4}b_N\sum_uw_{\beta N}(u)(Gf_N)(u)\\
&=CN^{-4}b_N^2\langle w_{\beta N},Gw_N\rangle\\
&\le CN^{-4}\sqrt{V_{\beta N}/V_N}\le CN^{-4}.
\end{aligned}
\tag{RD28}
\]

For example, \(\alpha=5/4\) gives \(\beta=5/\sqrt7\). A bound only at width \(\sqrt2N\) would lose Gaussian decay in \(r_N^2/f_N\), and would not justify this domain at criticality. Also \(r_N\in\ell^1\) at every fixed \(N\). Thus both the scalar source derivative and the endpoint Hilbert-space pairing below have their required domains.

## 6. Full original-Gaussian balance and Binder-relative integrable error

Use the finite-tilt endpoint operator \(A_{N,z}=A_{f_N,z}\), defined for \(z>0\) through

\[
\langle a,A_{N,z}b\rangle_{\nu_N}
=\frac1z\int_0^z\{
\operatorname{Cov}_0(M_{f_Na},M_{f_Nb})-
\operatorname{Cov}_{tf_N}(M_{f_Na},M_{f_Nb})\}\,dt.
\tag{RD29}
\]

The retained finite-tilt theorem extends this nonnegative form to the specified endpoint completion. Its row is

\[
A_{N,z}1(u)=1-\frac{\mathbb E_{zf_N}\sigma_u}{z(Gf_N)(u)},\qquad
q_N(z):=\langle1,A_{N,z}1\rangle_{\nu_N}
=\frac{D_N(z)}{z^2}.
\tag{RD30}
\]

Let \(B_N=-\kappa_4(X_N)=3-\mathbb E_0X_N^4\). The scalar Lee–Yang representation already retained in this unit gives

\[
0\le q_N(z)\le z^2B_N/6.
\tag{RD31}
\]

Apply the raw-functional chain rule (RD10) to the exact decomposition (RD22). For every real \(z\), with even extension at negative \(z\),

\[
\boxed{
\partial_\tau H_N(z)
=\lambda_ND_N(z)-N^2\mathscr D(|z|f_N)+\epsilon_N(z),
}
\tag{RD32}
\]

where the remainder is the actual centered source response

\[
\begin{aligned}
\epsilon_N(z)
&=D\mathcal F(zf_N)[zr_N]\\
&=-z\mathbb E_{zf_N}M_{r_N}\\
&=z^2\langle a_N^{\mathrm{res}},A_{N,|z|}1\rangle_{\nu_N}.
\end{aligned}
\tag{RD33}
\]

Its sign is not asserted. The covariance term in the first derivative vanishes by the exact orthogonality in (RD22), including for negative \(z\) by spin flip.

The sharper useful bound is

\[
\boxed{|\epsilon_N(z)|\le C N^{-2}|z|^4 B_N
\qquad(N\ge1,\ z\in\mathbb R).}
\tag{RD34}
\]

Here is a proof with the source envelope and normalization explicit. The fixed Gaussian envelope

\[
u_N=C_0b_Nw_{\sqrt2N}
\]

can be chosen to dominate both \(f_N\) and \(N^2|r_N|\), by (RD23). The old fourth-root convolution estimate (UC13) gives \(\mathfrak q(u_N)^4\le C B_N\), including the factor \(C_0^4\). Applying (UC11) to the positive tilt source \(f_N\) and the signed test source \(N^2r_N\) yields

\[
0\le\operatorname{Var}_0(M_{r_N})-
\operatorname{Var}_{tf_N}(M_{r_N})
\le C N^{-4}t^2B_N.
\tag{RD35}
\]

Integrating in \(t\) as in (RD29),

\[
\langle a_N^{\mathrm{res}},A_{N,z}a_N^{\mathrm{res}}\rangle_{\nu_N}
\le CN^{-4}z^2B_N.
\tag{RD36}
\]

The positive-semidefinite Cauchy–Schwarz inequality, (RD31) and (RD33) give

\[
\begin{aligned}
|\epsilon_N(z)|^2
&\le z^4\langle a_N^{\mathrm{res}},A_{N,|z|}a_N^{\mathrm{res}}\rangle
                 \langle1,A_{N,|z|}1\rangle\\
&\le CN^{-4}|z|^8B_N^2,
\end{aligned}
\]

which proves (RD34). No coefficientwise sign for all higher mixed cumulants has entered this resummation. The estimate holds for every real \(z\); positivity of the interpolating fields is all that is required for the dissipation.

For a nonzero positive summable source the retained diagonal fourth-point bound gives \(B_N\ge2\sum_uf_N(u)^4>0\) at each finite scale. Hence for every \(Z>0\) and \(N_0\ge1\),

\[
\boxed{
\int_{\log N_0}^{\infty}
\sup_{0<|z|\le Z}
\frac{|\epsilon_{e^\tau}(z)|}{|z|^4B_{e^\tau}}\,d\tau
\le\frac{C}{2N_0^2}.
}
\tag{RD37}
\]

This needs neither \(\inf_NB_N>0\) nor a lower power-law rate for \(B_N\). All assertions concern every real \(N\ge1\), using its own original Gaussian normalization.

## 7. Relation to the prior continuous-center balance and remaining gap

The old identity, using its old gradient-energy transform \(Q_N(z)\), is

\[
\partial_\tau H_N(z)
=c_ND_N(z)-z^2[Q_N(0)-Q_N(z)]
-\widetilde R_N(z)/M_N(z),
\qquad
|\widetilde R_N(z)|\le C_Z|z|^4e^{-cN}.
\tag{RD38}
\]

Here \(M_N(z)=e^{L_N(z)}\); the old proof first cancels the exact quadratic coefficient. The sign \(Q_N(0)-Q_N(z)\ge0\) and the competing normalization term were already proved. Equation (RD32) is an integer-translation source representation of the same original path, with \(\lambda_N\) its exact discrete Dirichlet coefficient and the explicit centered source residual (RD21). It is not a new proof that a Gaussian normalization term exists. Its error is polynomially small but **relative to the full fourth defect** by (RD34), whereas the quoted continuous-center error is initially absolute and exponentially small. The old retained native Binder lower bounds already make that previous error relatively integrable too; (RD37) achieves this property by source-envelope control without invoking those lower bounds.

There is a concise all-order ratio form. In the retained scalar Lee–Yang representation write \(M_N(z)=e^{g_Nz^2/2}\prod_j(1+a_{N,j}z^2)\), with \(g_N+2\sum_ja_{N,j}=1\), and put \(x_j=a_{N,j}z^2\ge0\). The Gaussian factor cancels from both deficits:

\[
H_N(z)=\sum_j[x_j-\log(1+x_j)],\qquad
D_N(z)=2\sum_j\frac{x_j^2}{1+x_j}.
\]

For each \(x\ge0\), \(2[x-\log(1+x)]\le2x^2/(1+x)\le4[x-\log(1+x)]\). The first difference is \(2[\log(1+x)-x/(1+x)]\ge0\). The derivative of the second difference \(4[x-\log(1+x)]-2x^2/(1+x)\) is \(2x^2/(1+x)^2\ge0\), and it vanishes at zero. Summing proves

\[
\boxed{2H_N(z)\le D_N(z)\le4H_N(z).}
\tag{RD39}
\]

Also \(x-\log(1+x)=\int_0^x t/(1+t)\,dt\ge x^2/[2(1+x)]\), while \(\sum_ja_{N,j}^2=B_N/12\) and \(\sup_ja_{N,j}\le\sqrt{B_N/12}\). Hence

\[
\boxed{
H_N(z)\ge\frac{B_Nz^4}{24[1+z^2\sqrt{B_N/12}]}.
}
\tag{RD40}
\]

All sums converge at fixed real \(z\); no coefficientwise higher-cumulant sign is used. Since \(B_N\le2\) by \(\mathbb EX_N^4\ge(\mathbb EX_N^2)^2=1\), (RD34) and (RD40) yield, for \(0<|z|\le Z\),

\[
\boxed{
\partial_\tau\log H_N(z)
=\lambda_N\frac{D_N(z)}{H_N(z)}
-N^2\frac{\mathscr D(|z|f_N)}{H_N(z)}+\eta_N(z),
\qquad |\eta_N(z)|\le C_ZN^{-2}.
}
\tag{RD41}
\]

Here \(\eta_N=\epsilon_N/H_N\), and \(H_N(z)>0\) at every finite scale when \(z\ne0\), by (RD40) and the diagonal Binder lower bound. The normalization multiplier \(D_N/H_N\) lies in \([2,4]\). Equation (RD41) is a precise ratio interface, with a logarithmically integrable error; it provides no new convergence evidence until the difference of its two principal terms is controlled.

Neither representation controls the difference between normalization compensation and dissipation at macroscopic scales. In particular, (RD32) does not establish the sign, absolute integrability, or convergence of

\[
\lambda_ND_N(z)-N^2\mathscr D(|z|f_N).
\]

The error's integrability does not supply that missing estimate. The raw functional's convexity is a complete finite-tilt structural theorem, but by itself does not prove a positive limiting non-Gaussian defect, one fixed pure-power field normalization, uniqueness of the full-sequence limit, or special conformal covariance. The original Ising conformal-limit objective remains open.

## 8. Derivation and source-domain record

All calculations here are analytic derivations with the actual Ising covariance. No spin enumerator, numerical checker, sampling experiment, or mathematical executable was used. Read-only reference paths are all within Ising 3.3.2 except for the independent other-unit audit recorded separately. Sections 1–4 require only nonnegative summable source paths and the existing Loewner theorem; neither translation invariance nor stationarity is assumed for finite boxes during the covariance passage. Translation invariance is used only after passing to the actual infinite law. Sections 5–6 use sampled Gaussian envelopes, the retained alias-complete variance comparison, (UC11)–(UC13), and the new finite-tilt form's already justified \(L^2(\nu_N)\) domain. No inverse infinite covariance matrix or norm differentiability across changing endpoint spaces is used.
