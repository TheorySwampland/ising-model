# Hard-plane linear prediction along the original SQ scales

Research date: 2026-10-08 UTC. Unit Ising 3.3.2. Authors: batch71_recovery and root. Root posed the microscopic inverse-energy question after NKO/PFI and contributed the compactness argument for a fixed qualitative SQ floor and checks on the truncated denominator. This writer developed the original lattice Fourier fibers, rescaled spectral compactness, source-tail control, truncated-fiber upper bound and independent plane-marginal lower bound. The branch markov_fractional_sources located and checked the exact Fourier monotonicity source, supplied the critical free-state passage and checked the rectangle argument. These are author/contributor roles, not independent review. A later narrow author-side sanity check is recorded in the source ledger. The canonical links the [complete nonauthor review](review-hard-plane-linear-energy-continuity.md), which found no required mathematical, normalization, source-attribution or scope correction. Statements above about a pending review describe the author freeze; the completed review and subsequent immutable-object preservation are separate later acts.

For the actual critical free zero-field nearest-neighbor Ising model, this note proves continuity of the complete microscopic plane's optimal **linear** prediction energy for the original Gaussian source, along each selected NKO kernel subsequence. The limit is PFI's continuum fiber formula. The microscopic linear residual consequently has a qualitative positive floor along the entire prescribed SQ list, and also stays uniformly below one there. No defect-collapse assumption is used.

The additional input beyond generic operator convergence is the actual structure factor's coordinate momentum monotonicity. This is an old Fourier theorem, not a new real-space MMS assumption. The proof controls the original source outside compact spectral bands and, inside them, replaces the full normal-fiber denominator by a smaller truncated one to obtain the missing upper bound. No lower bound on microscopic eigenvalues or fiber denominators is assumed.

This is a separate new manuscript. NKO, PFI and ICM retain their frozen statements and chronology. PFI is used as the explicitly identified actual author-raw lemma; subsequent canonical binding does not retrospectively change the identity of the source read here. The original non-Gaussian conformal-limit problem remains open after this note.

## 1. Original observable and the precise result

Let \(G(x)=\langle\sigma_0\sigma_x\rangle_{\beta_c}^{\mathrm f}\) on \(\mathbb Z^3\), and retain
\[
 w_R(x)=e^{-|x|^2/(2R^2)},\qquad
 X_R=\sum_xw_R(x)\sigma_x,\qquad
 \lambda_R=\sum_xw_R(x)G(x),\qquad
 V_R=\mathbb E X_R^2,\qquad
 v_R=\frac{V_R}{R^3\lambda_R}.
 \tag{HPC1}
\]
All these definitions make sense for every real \(R>0\). The source is the entire original Gaussian, centered on the original coordinate plane \(P_{\rm lat}=\{0\}\times\mathbb Z^2\). Let \(\mathcal L_P\) be the closed real linear span of all plane spins in the original probability \(L^2\), and let \(\Pi_P\) be its orthogonal projection. Define
\[
 E_R=\frac{\|\Pi_PX_R\|_2^2}{V_R},\qquad
 H_R^\infty=1-E_R
       =\frac{\|X_R-\Pi_PX_R\|_2^2}{V_R}.
 \tag{HPC2}
\]
This is linear prediction from the complete plane, not conditional expectation on its full sigma-field.

NKO's unconditional compactness theorem applies to any sequence of the prescribed SQ radii, after passing to a kernel subsequence. On it, the sampled kernels \(\kappa_R(x/R)=R^3G(x)/\lambda_R\) converge locally uniformly away from zero to \(\kappa\). Their near-origin shell budgets in dimensions three and two are respectively \(C(\varepsilon+R^{-1})^{3/2}\) and \(C(\varepsilon+R^{-1})^{1/2}\), for the normalized sums on \(|x|\le\varepsilon R\). Their global envelope is \(C\max(1,|x/R|^{-3/2})\), with the usual lattice regularization at zero. Also \(v_R\to v>0\), the common-space natural-plane operator converges in norm to \(K\), and its original source converges strongly to \(h\).

PFI identifies the full and true plane spectra:
\[
 \begin{gathered}
 \kappa(x)=\int_{\mathbb R^3}e^{ik\cdot x}F(k)\,dk,\qquad
 F\ge0,\quad F\text{ locally integrable and continuous off }0,\\
 W(q,p)=(2\pi)^{3/2}e^{-(q^2+|p|^2)/2},\qquad
 m(p)=\int F(q,p)\,dq,\\
 \ell(p)=\int W(q,p)F(q,p)\,dq,\qquad
 e(p)=\int W(q,p)^2F(q,p)\,dq,\qquad v=\int e(p)\,dp .
 \end{gathered}
 \tag{HPC3}
\]
The full spectral measure has no additional singular part. The true plane marginal \(m\) is locally integrable and finite almost everywhere. Quotients at \(m=0\) are zero. PFI further proves
\[
 J:=\int\frac{\ell(p)^2}{m(p)}\,dp
       =v\|K^{-1/2}h\|^2,\qquad
 p_0(\kappa):=1-\frac Jv\in(0,1).
 \tag{HPC4}
\]
Strictness comes from a positive spectral box and the nonconstant normal Gaussian profile. No pure-power candidate or uniform spectral-box constant is an extra premise.

**Theorem.** Along every such actual NKO kernel subsequence,
\[
 E_R\longrightarrow J/v,\qquad H_R^\infty\longrightarrow p_0(\kappa).
 \tag{HPC5}
\]
Consequently there are \(c\in(0,1/2)\) and \(R_0<\infty\), for this fixed model and prescribed SQ list, such that
\[
 c\le H_R^\infty\le1-c
 \quad\text{at each prescribed SQ radius }R\ge R_0 .
 \tag{HPC6}
\]
The constants are qualitative. Section 7 also proves uniform soft-to-hard approximation for the linear profiles, and Section 8 proves a fixed Schwartz source extension with the same \(\lambda_R\). None of these is a nonlinear conditional-residual floor, a Binder/defect bound, or a full all-real-mesh limit.

## 2. Actual critical Fourier density and momentum monotonicity

Use \(\mathbb T^3=[-\pi,\pi]^3\) with normalized Haar measure \(d\bar k=(2\pi)^{-3}dk\), ignoring its identified boundary of Haar measure zero. Positive definiteness and \(G(0)=1\) give a Herglotz probability measure. It has the full absolutely continuous representation
\[
 G(x)=\int_{\mathbb T^3}e^{ik\cdot x}S_c(k)\,d\bar k,\qquad
 0\le S_c(k)\le C/\mathfrak e(k),\qquad
 \mathfrak e(k)=2\sum_{j=1}^3(1-\cos k_j).
 \tag{HPC7}
\]
The function \(1/\mathfrak e\) is integrable in dimension three; its value at zero is immaterial.

Here is the critical passage. For \(\beta<\beta_c\), Aizenman–Duminil-Copin (ADC), Section 5.2, (5.8)–(5.14) and Proposition 5.2 give a nonnegative density \(S_\beta\), its infrared bound \(S_\beta\le(2J\beta\mathfrak e)^{-1}\), and the unique subcritical infinite-volume state. On \(\beta\in[\beta_0,\beta_c)\), for fixed \(\beta_0>0\), there is one integrable majorant. For each fixed displacement, finite-free GKS monotonicity and finite-volume continuity imply
\[
 \lim_{\beta\uparrow\beta_c}G_\beta^{\mathrm f}(x)
 =\sup_{\beta<\beta_c}\sup_\Lambda G_{\Lambda,\beta}^{\mathrm f}(x)
 =\sup_\Lambda G_{\Lambda,\beta_c}^{\mathrm f}(x)
 =G(x).
 \tag{HPC8}
\]
The spectral measures therefore converge weakly on the torus: first on characters, then on continuous tests by trigonometric approximation. Integrating a nonnegative continuous test against the common majorant passes domination to the limit, proving HPC7. This excludes all singular components, including a zero-momentum atom. No critical plus/free uniqueness, magnetization continuity, or absolutely convergent critical Fourier series is used.

The distinct old Fourier statement is ADC Proposition 5.4(1): \(S_\beta\) decreases in each \(|k_j|\in[0,\pi]\). Its proof uses the positive transfer representation (5.18), with normal denominator \(\mathfrak e_1(k_j)\) plus a nonnegative parameter. The positivity is that of transverse quadratic tests and their actual mass in (5.16). It is not positivity of an individual off-axis real-space spectral measure.

The monotonicity passes to \(S_c\). On the positive octant, the distributional inequalities \(\langle\partial_jS_\beta,\phi\rangle\le0\) for nonnegative compact smooth \(\phi\) pass by weak spectral convergence. Local positive convolution makes the limiting density smooth and decreasing in every coordinate on slightly smaller boxes. Let the convolution radius tend to zero in local \(L^1\). This gives a coordinate-decreasing almost-everywhere version, equivalently the one-sided rectangle inequalities used below. Reflections treat all octants. We require neither density values on coordinate planes nor an everywhere fixed-transverse-momentum critical transfer theorem.

## 3. Exact whole-plane Fourier fibers

For the entire Gaussian source,
\[
 \widehat w_R(k)=\sum_xw_R(x)e^{-ik\cdot x},\qquad
 V_R=\int|\widehat w_R|^2S_c\,d\bar k,\qquad
 \lambda_R=\int\widehat w_RS_c\,d\bar k .
 \tag{HPC9}
\]
Absolute summability of the source coefficients justifies these formulas. Poisson summation gives the exact identity
\[
 \widehat w_R(k)=(2\pi)^{3/2}R^3
       \sum_{z\in\mathbb Z^3}e^{-R^2|k+2\pi z|^2/2}>0.
 \tag{HPC10}
\]

Complexifying the spin linear span sends \(\sigma_x\) isometrically to \(e^{-ik\cdot x}\) in \(L^2(S_c\,d\bar k)\). This sign is consistent with the Fourier convention for later nonsymmetric real sources; symmetry of \(G\) gives the isometry. Plane spins become functions of transverse momentum \(p=(k_2,k_3)\) alone. Trigonometric polynomials are dense in the \(L^2\) space of the finite transverse marginal, so the closed plane span is exactly that subspace. Its projection is normal-frequency conditional averaging for this deterministic spectral measure. This is not nonlinear conditional expectation of the Ising field.

Put \(Q=(q,p)\) and define
\[
 \begin{gathered}
 B_R=[-\pi R,\pi R]^3,\qquad
 \nu_R=\frac{R^3}{\lambda_R}(k\mapsto Rk)_*(S_c\,d\bar k),\\
 f_R(Q)=\frac{S_c(Q/R)}{(2\pi)^3\lambda_R}1_{B_R}(Q),
 \qquad d\nu_R=f_R\,dQ,\qquad
 \mathcal W_R(Q)=R^{-3}\widehat w_R(Q/R)\quad(Q\in B_R),\\
 m_R(p)=\int f_R(q,p)\,dq,\qquad
 \ell_R(p)=\int\mathcal W_R(q,p)f_R(q,p)\,dq,\qquad
 e_R(p)=\int\mathcal W_R(q,p)^2f_R(q,p)\,dq .
 \end{gathered}
 \tag{HPC11}
\]
The source is extended by zero off \(B_R\). The exact scaled fiber identities are
\[
 \int e_R=v_R,\qquad
 J_R:=\int\frac{\ell_R(p)^2}{m_R(p)}\,dp
 =\|\Pi_R\mathcal W_R\|_{L^2(\nu_R)}^2
 =\frac{\|\Pi_PX_R\|_2^2}{R^3\lambda_R}=v_RE_R .
 \tag{HPC12}
\]
Here \(\Pi_R\) projects onto functions of \(p\), and \(0/0=0\). Cauchy–Schwarz gives \(\ell_R^2/m_R\le e_R\). These identities include every microscopic plane coefficient, not merely a selected smooth decoder class. For a real source, the spectral involution \(a(Q)\mapsto\overline{a(-Q)}\) fixes the source and commutes with the projection. Complexification therefore does not enlarge the real prediction energy.

## 4. Full and plane spectral convergence; a rectangle lemma

First, \(\nu_R\) converges vaguely to \(F(Q)\,dQ\). For \(\phi\in C_c^\infty(\mathbb R^3)\), put \(\psi(u)=(2\pi)^{-3}\int e^{-iQ\cdot u}\phi(Q)\,dQ\). For sufficiently large \(R\), periodizing \(\phi(Rk)\) adds no noncentral image on its support inside the central torus. Its Fourier coefficients are \(R^{-3}\psi(x/R)\). Pairing with HPC7 gives
\[
 \int\phi\,d\nu_R
 =\lambda_R^{-1}\sum_xG(x)\psi(x/R)
 =R^{-3}\sum_x\kappa_R(x/R)\psi(x/R)
 \longrightarrow\int\kappa(u)\psi(u)\,du
 =\int\phi(Q)F(Q)\,dQ .
 \tag{HPC13}
\]
The Fourier series is absolutely convergent for each \(R\), since \(\psi\) is Schwartz and \(G\) bounded. NKO's three-dimensional shell budget bounds the part \(|x|\le\varepsilon R\) by \(C(\varepsilon+R^{-1})^{3/2}\), including the origin. On a compact annulus the convergence is an ordinary Riemann sum. Outside a large physical box the bounded part of NKO's envelope and Schwartz decay make the sum uniformly small. Thus no contact term is inserted at the origin. Positivity, compact smooth cutoffs and uniform approximation extend this convergence to the usual vague topology.

The true plane marginal needs a separate argument: one cannot project vague convergence through an unbounded normal direction. For \(\phi\in C_c^\infty(\mathbb R^2)\), set \(\psi(y)=(2\pi)^{-2}\int e^{-ip\cdot y}\phi(p)\,dp\). For sufficiently large \(R\) (with the fixed compact support inside the central transverse cell), two-dimensional torus periodization instead gives
\[
 \int\phi(p)m_R(p)\,dp
 =R^{-2}\sum_{i\in\mathbb Z^2}\kappa_R(0,i/R)\psi(i/R)
 \longrightarrow\int\kappa_P(y)\psi(y)\,dy
 =\int\phi(p)m(p)\,dp .
 \tag{HPC14}
\]
The coefficient is exactly \(R^{-2}\): the unscaled marginal retains \(R^3/\lambda_R\), while two-dimensional periodization contributes \(R^{-2}\). NKO's plane shell budget \(C(\varepsilon+R^{-1})^{1/2}\) handles the singularity and the lattice diagonal. Off-origin convergence and Schwartz tails handle the rest. PFI identifies the full plane spectral measure as \(m(p)\,dp\). Positive cutoffs again extend this to vague convergence of the actual plane marginals.

We use an elementary lemma. Suppose nonnegative densities \(a_n\) decrease in every coordinate, almost everywhere on an open positive rectangle, and \(a_n\,dx\) converge vaguely to \(a(x)\,dx\) with \(a\) continuous. Then
\[
 \operatorname*{ess\,sup}_{x\in K}|a_n(x)-a(x)|\longrightarrow0
 \quad\text{for each compact subrectangle }K .
 \tag{HPC15}
\]
For a grid cell \([z,z+\eta]^d\), the average of \(a_n\) on \([z-\eta,z]^d\) bounds \(a_n(x)\) above for almost every point of that cell, and the average on \([z+\eta,z+2\eta]^d\) bounds it below. First prove these inequalities for positive convolutions, then pass by local \(L^1\) convergence and differentiation at Lebesgue points. Choose a finite fine grid with all comparison boxes in a slightly larger compact set. Their boundaries have zero limiting measure, so vague convergence gives convergence of all their averages. Uniform continuity of \(a\) bounds the difference of each limiting average from \(a(x)\) by its modulus of continuity at \(3\sqrt d\,\eta\). Let \(n\to\infty\), then \(\eta\downarrow0\).

Apply this to \(f_R\), using the actual momentum monotonicity from Section 2. Each fixed compact positive rectangle eventually lies in the central Brillouin octant. Reflect to treat all eight octants. Consequently
\[
 \operatorname*{ess\,sup}_{Q\in K}|f_R(Q)-F(Q)|\longrightarrow0
 \quad\text{on compact unions of rectangles away from all coordinate planes}.
 \tag{HPC16}
\]
Only the continuity and absolute continuity in HPC3 are used. No value on an axis or lower bound on \(F\) is presumed.

## 5. Original source tails and a uniform spectral mass budget

Poisson's formula gives, uniformly for \(s\ge1\) and \(k\in[-\pi,\pi]^3\),
\[
 c s^3e^{-s^2|k|^2/2}
 \le\widehat w_s(k)\le C s^3e^{-s^2|k|^2/2}.
 \tag{HPC17}
\]
Indeed, in one coordinate \((k+2\pi j)^2-k^2\ge4\pi^2|j|(|j|-1)\). Summing these Gaussian image bounds, and taking their product over coordinates, proves the upper bound with a uniform constant even at Brillouin faces. The central image proves the lower bound.

For \(1\le L\le R\), put \(s=R/L\). On \(|k|\le L/R\), HPC17 gives \(\widehat w_s\ge c s^3\). Since \(G\ge0\), \(\lambda_s\le\lambda_R\) whenever \(s\le R\). Thus
\[
 \nu_R(\{|Q|\le L\})
 \le C L^3\frac{\lambda_{R/L}}{\lambda_R}\le CL^3
 \quad(1\le L\le R),\qquad
 \nu_R(\mathbb R^3)=R^3/\lambda_R\le R^3 .
 \tag{HPC18}
\]
The last inequality uses \(\lambda_R\ge G(0)w_R(0)=1\). For \(L>R\), it gives the same \(CL^3\) ball bound. Hence \(\nu_R(\{|Q|\le L\})\le C(1+L)^3\) uniformly for \(R\ge1\). This auxiliary smaller Gaussian is only an estimate for the unchanged \(\lambda_R\); no off-SQ calibration or replacement source is assumed.

On \(B_R\), the source satisfies
\[
 \mathcal W_R(Q)=(2\pi)^{3/2}\sum_{z\in\mathbb Z^3}
       e^{-|Q+2\pi Rz|^2/2}\longrightarrow W(Q)
       \quad\text{locally uniformly},\qquad
 0\le\mathcal W_R(Q)\le Ce^{-|Q|^2/2}.
 \tag{HPC19}
\]
Summing the polynomial mass bound over annuli gives
\[
 \sup_{R\ge1}\int_{|Q|>L}
       \bigl(\mathcal W_R+\mathcal W_R^2\bigr)\,d\nu_R
       \le Ce^{-cL^2}\qquad(L\ge1).
 \tag{HPC20}
\]
This controls both the full source cross-pairing and variance, including high normal and transverse momenta. By HPC13, HPC19 and HPC20, the finite measures
\[
 \eta_R:=\mathcal W_R^2\nu_R
 \ \Longrightarrow\ \eta:=W^2F\,dQ,\qquad
 \eta_R(\mathbb R^3)=v_R\longrightarrow v .
 \tag{HPC21}
\]
Local convergence follows by compact tests; the uniform tail bound gives weak convergence of finite measures and their total masses, consistent with NKO's variance calibration.

For integers \(n\ge2\), use both signs:
\[
 A_n=[-n,-1/n]\cup[1/n,n],\qquad
 B_n=A_n^2,\qquad \Omega_n=A_n^3,\qquad
 d_{R,n}^2:=\int_{\Omega_n^c}\mathcal W_R^2\,d\nu_R .
 \tag{HPC22}
\]
The boundaries of these sets have zero limiting measure. Their union misses only coordinate planes, which have zero measure because the spectrum is fully absolutely continuous. Therefore
\[
 d_{R,n}^2\longrightarrow
 d_n^2:=\int_{\Omega_n^c}W^2F\,dQ,\qquad d_n\longrightarrow0.
 \tag{HPC23}
\]
This pays possible concentration near axes as well as the large-frequency tail; it is not inferred from unweighted vague convergence alone.

## 6. Truncated fibers supply the missing upper bound

Put \(Z_{R,n}=\mathcal W_R1_{\Omega_n}\). Projection is a contraction in the exact spectral space, so
\[
 \sqrt{J_R}\le\|\Pi_R Z_{R,n}\|_{L^2(\nu_R)}+d_{R,n}.
 \tag{HPC24}
\]
For \(p\in B_n\), define \(m_{R,n}(p)=\int_{A_n}f_R(q,p)\,dq\) and \(\ell_{R,n}(p)=\int_{A_n}\mathcal W_R(q,p)f_R(q,p)\,dq\). The exact fiber formula gives
\[
 \|\Pi_R Z_{R,n}\|^2
 =\int_{B_n}\frac{|\ell_{R,n}(p)|^2}{m_R(p)}\,dp
 \le\int_{B_n}\frac{|\ell_{R,n}(p)|^2}{m_{R,n}(p)}\,dp
 =:J^{\rm tr}_{R,n}.
 \tag{HPC25}
\]
Every zero denominator has a zero numerator and quotient zero. The inequality has the required direction because \(m_R\ge m_{R,n}\): removing normal-frequency mass makes the denominator smaller and the upper bound larger. Thus microscopic mass on discarded normal frequencies cannot spoil this upper bound. No untruncated inverse covariance is identified by weak convergence.

At each fixed \(n\), HPC16 and HPC19 give essential-uniform convergence on \(B_n\) of \(m_{R,n},\ell_{R,n}\) to
\[
 m_n(p)=\int_{A_n}F(q,p)\,dq,\qquad
 \ell_n(p)=\int_{A_n}W(q,p)F(q,p)\,dq .
 \tag{HPC26}
\]
There is no lower-bound requirement on \(m_n\). The sources on this fixed compact band have a common bound \(M_n\); therefore
\(\lvert\ell_{R,n}\rvert\le M_n m_{R,n}\) and
\(\lvert\ell_n\rvert\le M_n m_n\).
On the cone \(b\ge0,\ |a|\le M_n b\), the map \(|a|^2/b\), extended as zero at its tip, is Lipschitz:
\[
 \left|\frac{|a|^2}{b}-\frac{|c|^2}{d}\right|
 \le 2M_n|a-c|+M_n^2|b-d|.
 \tag{HPC27}
\]
Join the two points by a segment in this convex cone. At positive denominator the gradient in the real and imaginary parts of \(a\) has Euclidean norm at most \(2M_n\), and the absolute derivative in \(b\) is at most \(M_n^2\). Continuity at the tip completes the proof. This also covers the complex numerators in Section 8.

Since \(B_n\) has finite Lebesgue measure,
\[
 J^{\rm tr}_{R,n}\longrightarrow
 J_n:=\int_{B_n}\frac{|\ell_n(p)|^2}{m_n(p)}\,dp .
 \tag{HPC28}
\]
Almost everywhere, \(m_n\uparrow m<\infty\) and \(\ell_n\to\ell\); the deleted normal point \(q=0\) has zero fiber mass for almost every \(p\). With the zero-denominator convention and the indicators of \(B_n\), the quotients converge almost everywhere and satisfy
\[
 0\le1_{B_n}\frac{|\ell_n|^2}{m_n}
 \le \int_{A_n}W(q,p)^2F(q,p)\,dq\le e(p).
 \tag{HPC29}
\]
Dominated convergence gives \(J_n\to J\). The quotients themselves are not asserted to be monotone as the normal band expands. Combining HPC23–HPC25 and HPC28 first at fixed \(n\) gives
\[
 \limsup_R\sqrt{J_R}\le\sqrt{J_n}+d_n .
 \tag{HPC30}
\]
Let \(n\to\infty\). This proves \(\limsup_RJ_R\le J\) along the selected kernel subsequence.

## 7. Lower bound, hard-plane continuity and a uniform SQ floor

For each fixed \(a\in C_c^\infty(\mathbb R^2;\mathbb C)\), the projection variational formula gives
\[
 J_R\ge
 2\operatorname{Re}\int\overline{a(p)}\ell_R(p)\,dp
       -\int|a(p)|^2m_R(p)\,dp .
 \tag{HPC31}
\]
The quadratic term converges by the independent plane-marginal statement HPC14. The first term equals \(\int\overline{a(p)}\mathcal W_R(q,p)\,d\nu_R\); its compact part converges by HPC13 and HPC19, while HPC20 controls the remaining absolute source pairing. Therefore
\[
 \liminf_RJ_R\ge
 \sup_{a\in C_c^\infty}
 \left\{2\operatorname{Re}\int\overline a\,\ell-\int|a|^2m\right\}
 =\int\frac{|\ell|^2}{m}=J .
 \tag{HPC32}
\]
Here \(C_c^\infty\) is dense in \(L^2(m\,dp)\): first truncate the function and its support in \(L^2\), use regularity of the locally finite measure to approximate by compact continuous functions, and smooth those uniformly on a slightly larger compact set. Also \(\ell/m\in L^2(m\,dp)\) by Cauchy–Schwarz, with value zero at \(m=0\). Completing the square proves the last equality. The real spectral subspace consists of functions satisfying \(a(-p)=\overline{a(p)}\), not of pointwise real-valued functions. Symmetrizing any test by \([a(p)+\overline{a(-p)}]/2\) preserves the dense variational supremum for a real source, because the measure is even and the source pairing has this symmetry. This matches the real spin projection in HPC2.

The two bounds give \(J_R\to J\). Since \(v_R\to v>0\), HPC12 proves HPC5 for the original entire Gaussian. This is the microscopic inverse-energy continuity not supplied by norm operator convergence and strong source convergence alone.

Its connection to NKO's real multiplication potentials is exact. For the constant potential \(g=t\), use the common-space plane operator \(\mathcal K_R\) and source \(\mathcal h_R\):
\[
 H_R(t)=1-t\langle\mathcal h_R,
           (I+t\mathcal K_R)^{-1}\mathcal h_R\rangle,
 \qquad
 \lim_{t\to\infty}H_R(t)=H_R^\infty .
 \tag{HPC33}
\]
The second equality does not assume that \(\mathcal K_R^{-1}\mathcal h_R\) exists. Every original plane site has strictly positive NKO weight \(q_{G,R}(i)\). Thus each finitely supported noiseless plane predictor can be expressed using those weighted sites, with its added independent channel noise tending to zero as \(t\to\infty\). Finite predictors are dense in \(\mathcal L_P\), so their residuals approximate the hard-plane residual. Conversely independent noise cannot improve on the full noiseless linear span. These two bounds prove the equality. Equivalently the increasing spectral energy in HPC33 tends to \(E_R\) by the finite-energy variational formula.

On a chosen kernel subsequence, NKO gives \(H_R(T)\to H_\kappa(T)\) for each fixed \(T\), and PFI gives \(H_\kappa(T)\downarrow p_0(\kappa)\). For any \(t_R\to\infty\),
\[
 H_R^\infty\le H_R(t_R)\le H_R(T)\quad(t_R\ge T)
 \quad\Longrightarrow\quad H_R(t_R)\longrightarrow p_0(\kappa).
 \tag{HPC34}
\]
Take the scale limit first at fixed \(T\), then \(T\to\infty\). The lower limit is HPC5. This linear result needs no rate for \(t_R\).

One obtains a qualitative uniform statement on the full prescribed SQ list:
\[
 \lim_{T\to\infty}
 \limsup_{\substack{R\to\infty\\R\ {\rm in\ the\ prescribed\ SQ\ list}}}
       \bigl[H_R(T)-H_R^\infty\bigr]=0 .
 \tag{HPC35}
\]
Otherwise choose \(T_n\to\infty\) and SQ radii \(R_n\to\infty\) with difference at least \(\varepsilon>0\). Extract an NKO kernel subsequence. For each fixed \(T\), monotonicity bounds its limiting difference above by \(H_\kappa(T)-p_0(\kappa)\), which tends to zero as \(T\to\infty\), a contradiction. This concerns the true site's linear-noise proxy; it does not extend NPM's actual occupation-Laplace error estimate to growing strengths or identify the prelimit occupation zero-measure atom.

If the lower bound in HPC6 failed, choose SQ radii with \(H_R^\infty\to0\), extract an NKO kernel subsequence, and use HPC5 and PFI's \(p_0(\kappa)>0\) to contradict that limit. If the upper bound failed, do the same with residual tending to one and use \(p_0(\kappa)<1\). Taking the smaller positive bound gives one \(c\in(0,1/2)\). This is a compactness proof of a qualitative floor, not a computation of a uniform positive spectral box over all kernels.

## 8. A proved extension for each fixed Schwartz source

The original Gaussian remains the main theorem. Let \(\varphi\in\mathcal S(\mathbb R^3;\mathbb R)\) be fixed and use exactly the same \(\lambda_R\):
\[
 \begin{gathered}
 X_{R,\varphi}=\sum_x\varphi(x/R)\sigma_x,\qquad
 \widehat\varphi(Q)=\int e^{-iQ\cdot u}\varphi(u)\,du,\\
 \Phi_{R,\varphi}(Q)
 =R^{-3}\sum_x\varphi(x/R)e^{-iQ\cdot x/R}
 =\sum_{z\in\mathbb Z^3}\widehat\varphi(Q+2\pi Rz),
 \qquad Q\in B_R .
 \end{gathered}
 \tag{HPC36}
\]
Poisson summation for a Schwartz function gives the identity. Moreover, for every \(N\),
\[
 \sup_{R\ge1}\sup_{Q\in B_R}
 (1+|Q|)^N|\Phi_{R,\varphi}(Q)|<\infty,\qquad
 \Phi_{R,\varphi}\longrightarrow\widehat\varphi
       \quad\text{locally uniformly}.
 \tag{HPC37}
\]
For \(z\ne0\), choose a coordinate realizing \(|z|_\infty\). Then
\(|Q+2\pi Rz|\ge\pi R|z|_\infty\), whereas \(|Q|\le\sqrt3\pi R\).
For \(R\ge1\), this bounds \(1+|Q+2\pi Rz|\) below by a constant times \((1+|Q|)(1+|z|)\). A Schwartz estimate of order greater than \(N+3\), summed over the images, proves the uniform bound even at central-box faces. The central image has the same bound. On a fixed compact set the other images tend uniformly to zero.

By HPC18, annular summation now gives, for every desired power \(M\),
\[
 \sup_{R\ge1}\int_{|Q|>L}
 \bigl(|\Phi_{R,\varphi}|+|\Phi_{R,\varphi}|^2\bigr)\,d\nu_R
 \le C_{\varphi,M}(1+L)^{-M}.
 \tag{HPC38}
\]
Extend the source by zero off \(B_R\). Choose the order in HPC37 larger than \(M+3\). This proves both the full variance tail and the source cross-pairing tail without assuming positivity of \(\varphi\), or replacing its normalization by its own variance.

For the spectra already fixed by \(\kappa\), put
\[
 \begin{gathered}
 \ell_\varphi(p)=\int\widehat\varphi(q,p)F(q,p)\,dq,\qquad
 e_\varphi(p)=\int|\widehat\varphi(q,p)|^2F(q,p)\,dq,\\
 v_\varphi=\int e_\varphi(p)\,dp,\qquad
 J_\varphi=\int\frac{|\ell_\varphi(p)|^2}{m(p)}\,dp .
 \end{gathered}
 \tag{HPC39}
\]
All are finite, with \(0\le J_\varphi\le v_\varphi\). Indeed the polynomial mass bound passes to \(F\,dQ\) by compact cutoffs, so the squared Schwartz source is integrable. For almost every fiber, \(\int|\widehat\varphi|F\le\sqrt{m e_\varphi}<\infty\). Quotients at \(m=0\) are again zero.

**Fixed-source corollary.** Along the same actual kernel subsequence,
\[
 \begin{split}
 \frac{\mathbb E X_{R,\varphi}^2}{R^3\lambda_R}
       &\longrightarrow v_\varphi,\\
 \frac{\|\Pi_PX_{R,\varphi}\|_2^2}{R^3\lambda_R}
       &\longrightarrow J_\varphi,\\
 \frac{\|X_{R,\varphi}-\Pi_PX_{R,\varphi}\|_2^2}{R^3\lambda_R}
       &\longrightarrow v_\varphi-J_\varphi .
 \end{split}
 \tag{HPC40}
\]
To verify every passage, first use the exact spectral isometry and whole-plane fibers of Section 3, with absolute squares for the complex numerator. HPC13, HPC37 and HPC38 give weak convergence of the finite variance measures \(|\Phi_{R,\varphi}|^2\nu_R\) to \(|\widehat\varphi|^2F\,dQ\). Their missing masses outside each \(\Omega_n\) therefore converge, and their limiting missing masses tend to zero. Section 6's projection contraction and smaller-denominator bound are unchanged. At fixed band the sources and densities converge essential-uniformly, and \(|\ell_{R,n,\varphi}|\le M_{\varphi,n}m_{R,n}\), so the complex inequality HPC27 passes the quotient even at a zero denominator. As \(n\to\infty\), the numerator converges absolutely on almost every fiber and its quotient is bounded by \(e_\varphi\). Dominated convergence proves the upper bound. For the lower bound use HPC31 with a fixed compact smooth decoder: HPC14 treats the quadratic term and HPC38 treats the source cross-pairing tail. The same dense \(L^2(m\,dp)\) supremum gives the matching bound. Variance convergence and subtraction give all three lines of HPC40.

Only when \(v_\varphi>0\) is asserted does this give the normalized residual \(1-J_\varphi/v_\varphi\). No uniform lower variance or positive recovered part is claimed for every Schwartz function: an odd normal source, for example, has \(\ell_\varphi=0\) by normal reflection symmetry. The result is for each fixed source, hence also a chosen finite family by applying it to their fixed linear combinations. It is not uniform over moving source classes and contains no point-target or delta-function limit.

Fixed compact smooth sources supported strictly in the upper half-space, and their reflected profiles, are included. HPC40 pays their microscopic-to-continuum linear-energy passage. It does not show that conditional expectation on the entire spin-plane sigma-field is approximable by such linear decoders or by a continuum trace. In particular it does not establish the bounded-test/full-posterior-energy requirements of the earlier CP6/CP14 interface.

## 9. Source ledger, recovery record and remaining scope

The following are exact source objects actually read, with byte identities. A blob identity is an immutable object identity, not an assertion that it was already published at the proposed manuscript path.

| Input | Actual object and integrity | Actual use and read scope |
| --- | --- | --- |
| NKO author raw, natural plane continuum operator compactness | Git blob 289a30a9b01987abd15db3f4216cf16065d5cbc7; 34,687 B; 373 literal LF; SHA-256 bcb636849fb395d3489efc8fc4e0c82a453946c44a49a322d6b4799a6bb2dfac | This writer was a coauthor and previously read all 373 lines. Used here: the original SQ packet, physical shell budgets and kernel extraction, plane operator/source limits, true multiplication-potential linear residual and fixed-strength convergence. Fresh whole actual refetch completed at 2026-10-08 20:44:16 UTC after temporary-memory loss, with full hash/bytes/LF verification at 20:46:27 UTC; no claim of a new independent review. Root separately published NKO in batch 74. |
| PFI author raw, natural plane faithfulness and bulk projection | Git blob f6a5303a38dec13fedaa13ddea55e4480bb61629; 22,221 B; 215 literal LF; SHA-256 9ef81be00c5bd00cd6bc591504717f6046a3e55473fd98dec53f33a0345e7b46 | Whole actual fetch/hash at 20:14:43 UTC; semantic read 1–110 then 111–215 completed by 20:19:15 UTC. Used here: full density F, true plane trace m, original Gaussian fiber formulas and 0<p0<1. Fresh whole refetch completed at 20:44:16 UTC, with full hash/bytes/LF verification at 20:46:27 UTC. Root subsequently reported canonical 609b2d05283e7a91a0f70700c103a51204b84f0a and final independent binding 2a1744f0d489cf3bd0db81d3e44179759c8daac1; this author's source read remains the raw object just identified, not a claimed reread of those later objects. |
| Unit 3.3.7 plane-rank, comparison only | Git blob 4d54bc88620c9ebbe0c6eba40e25a2620169cbd4; 20,427 B; 325 literal LF; SHA-256 48bf05200fb51311067e759b4953869d9a6ee22776731c4eb2e6cb0ad345ec44 | Actual full fetch at 20:19:15 UTC; semantic read 1–165 then 166–325 completed at 20:26:56 UTC. Fresh whole refetch completed at 20:44:16 UTC, with full hash/bytes/LF verification at 20:46:27 UTC. Its final interface distinguishes smooth decoder liminf bounds from full microscopic plane-energy upper bounds and from nonlinear conditional-information convergence. We do not use its pure-power decoder as a premise, claim its point-source theorem from HPC, or claim to have rerun its checker. |

All three recovered whole source strings were rechecked against the listed Git blob hashes, SHA-256 values, UTF-8 byte counts and literal LF counts. They have zero CR and a terminal LF. These integrity checks recover earlier actual sources, not missing unpublished mathematics.

The external primary source is Michael Aizenman and Hugo Duminil-Copin, *Marginal triviality of the scaling limits of critical 4D Ising and phi4_4 models*, [arXiv:1912.07973v4](https://arxiv.org/pdf/1912.07973v4). This writer actually read the complete selected extracted range 1582–1839: Section 5.2, Proposition 5.3 and Proposition 5.4(1),(2), including the corresponding proof, with the source-read record completed at 20:19:15 UTC. The adopted statements are the subcritical nonnegative structure factor and integrable infrared majorant, the positive transverse-quadratic transfer representation (5.16)–(5.18), and the coordinate momentum monotonicity in Proposition 5.4(1). The critical free-state passage is proved in Section 2 of this note. No absolute convergence of the critical Fourier series is asserted.

The earlier branch markov_fractional_sources independently located those exact primary passages as an author-side contribution, including its selected Appendix A.3 reading. This note does not rely on an arbitrary transverse l2 mass bound from that appendix. The contributor's then-unpublished separate trace/Dirichlet exploration is not assumed saved and is not a premise here. The replacement narrow branch hpc_author_sanity checked the Gaussian Fourier factor, the two-dimensional periodization normalization, the real spectral involution, the source tails and the inequality direction after the interruption. It found no substantive correction to the proposed argument and recommended the explicit real-structure and compact-support qualifications now included. This is a limited author-side check, not the required complete independent review of this manuscript.

NKO and PFI already credit their base spectral and earlier SQ/MMS sources. This writer does not relabel those older files as freshly fully audited here. OP/NPM supplied the earlier exact linear-regression/occupation architecture that NKO translates to the plane operator; HPC uses NKO's identified original-channel formulas. The comparison with the earlier CP interface respects the distinction recorded in unit 3.3.7's plane-rank: a full conditional plane sigma-field can carry information beyond its closed linear span. This note contains no new full audit of CP, IHR, OP, the unit 3.3.7 information-flow file, or their independent reviews.

At 20:43:04 UTC an actual check found this writer's temporary functions store empty, including the unfrozen HPC draft and helper cache. No HPC immutable object had been created, and no version had yet been frozen. The full proof and preceding source read records remained in the visible conversation/tool transcript. The present author text was reconstructed from that evidence, while the three exact source objects and the previously saved pure digest helper were freshly fetched. It is a newly frozen version of the recovered work, not a claim that the earlier unfrozen 31,704-byte draft had been saved remotely or reproduced byte-for-byte. No prior completed immutable save was repeated. No repository path, tree, commit, ref, other unit or Forum was written for this draft.

The mathematical advance is a restriction on actual second moments and optimal linear prediction: the possible small-eigenvalue loss left open by generic operator convergence is excluded here using original-model Fourier monotonicity, source tails and the independent plane marginal. The entire Gaussian, prescribed normalization and SQ radii are retained. Conditional defect collapse is unnecessary for HPC1–HPC40. If that extra collapse is later used to identify NKO's actual occupation law, its large-strength error and nonlinear conditioning still require their own arguments; HPC35 only concerns the linear proxy.

No uniqueness of the SQ tangent kernel, extension to an arbitrary all-real mesh, full-field Gaussianity or non-Gaussianity theorem, nonlinear CP6/CP14 closure, or conformal covariance is proved here. The uniform floor HPC6 must not be restated as a defect lower bound. Fixed half-space point-source approximation through a reflection norm is a separate proposed next task and is not included among this manuscript's proved claims. This final paragraph preserves the exact scope of the frozen author draft. The separate author-freeze record is 2026-10-08 20:50:10 UTC; that timestamp was recorded as metadata and was not present in this raw paragraph. The exact raw was subsequently saved as a778737dc93a2e851f0cbe3b457d71b97fde5006 and fully read back at 2026-10-08 20:51:47 UTC. Its separately actual complete raw-review prefix is 876a318c8a5ba8f8e2c018d6922cc255f1216c18, 45103 B /264 literal LF, SHA-256 a222873c8c1227a3029778d290f3df695aaa17c9539fa319d149da899de52c81, read back at 2026-10-08 21:11:35 UTC. Canonical binding and repository path/tree/commit/ref publication are distinct later operations. No later theorem is inserted as a premise of the frozen proof.
