# Selected moments on a Binder-collapse branch and their full Gaussian response

Ising 3.3.3; 2026-10-11 UTC. ACM-v1, current analytic candidate. Authors: root and selected_spin_route. Root supplies the completed-density anti-concentration mechanism and its original-corridor application; selected_spin_route supplies the Fourier small-ball strengthening and points out the uniform weak-intensity consequence. The explicit Fourier constant and shifted-interval extension below were checked jointly in subsequent author correspondence. No independent review of this manuscript is yet claimed. The original non-Gaussian full-mesh conformal-limit problem is **OPEN**.

## 1. Exact scope and original measures

Keep the actual zero-field critical free nearest-neighbor Ising state on \(\mathbb Z^3\), its nonnegative original Gaussian source, and its original normalization:
\[
 w_R(z)=e^{-|z|^2/(2R^2)},\quad W_R=\sum_z w_R(z),\quad
 M_R=\sum_z w_R(z)\sigma_z,\quad V_R=E_\mu M_R^2>0,
 \quad Z_R=M_R/\sqrt{V_R},\quad
 \delta_R=(3-E_\mu Z_R^4)/2.
 \tag{ACM1}
\]
At every fixed real \(R>0\), \(W_R<\infty\), and the sums are bounded spin functionals. Let \(\eta_R=\mu\otimes\mu\) be the two independent original-spin reference replicas, and \(U_R=Z_R^{(1)}Z_R^{(2)}=M_R^{(1)}M_R^{(2)}/V_R\).

The actual original experiment first draws the generating ordered pair \((a,b)\) with \(\pi_R(a,b)=w_R(a)w_R(b)G(a,b)/V_R\), the two currents with sources \((a\triangle b,\varnothing)\), and its nominal NS record with ordinary future. The independent ordered target \((x,y)\) has the same original \(\pi_R\). Append the original full-graph CFK/NFK physical kernel to the actual total integer current, including its queried positive counts. This is the natural source-biased spin law, not \(\eta_R\).

Use the exact natural density from CFK/NFK and SSG3–4:
\[
 h_R=E_{\mathcal B_R}[\rho_R\mid\sigma^{(1)},\sigma^{(2)}],\qquad
 \rho_R=V_R^{-1}\sum_{D\in\mathcal C(\Omega)}W_D^2,\qquad
 E_{\eta_R}h_R=1,\qquad E_{\eta_R}h_R^2\le c_{4,R}\le3.
 \tag{ACM2}
\]
Here \(\mathcal B_R\) is the same unweighted colored-FK extension of the original product spin law, and \(W_D=\sum_{z\in D}w_R(z)\). The existence and critical complete-component passage of this kernel are the old CFK/NFK contracts; this paper does not infer complete components from bare cylinder convergence.

Let \(\mathfrak F_R\) be an actual finite completed submeasure before the physical colors and Gaussian observation noises are appended. Its projection onto the original marked/current experiment is \(j_R\,dP_R\), with an actually known bound \(0\le j_R\le B_R<\infty\). For a normalized LH auxiliary lift or its hit restriction, integrating the auxiliary probability kernel supplies this same \(j_R\); all ordinary future and both original priors remain. Conditional expectation in the natural joint gives
\[
 d\mathfrak F_R^{\rm spin}=f_R\,d\eta_R,\qquad
 f_R=h_R E_{\rm natural}[j_R\mid\sigma^{(1)},\sigma^{(2)}],
 \quad 0\le f_R\le B_Rh_R,\quad m_R=\mathfrak F_R(1)\le B_R.
 \tag{ACM3}
\]
The conditional expectation includes all original marks and current data. Define the unnormalized moment \(u_{2,R}=\int U_R^2\,d\mathfrak F_R\). A pointwise conditional-record bound is not assumed, and selected spins are not replaced by fresh spins on the final deleted graph.

The general lemmas below need only the displayed spin-density domination. The Gaussian-response application additionally uses the actual current-only selection and its unchanged physical kernel. This distinction matters if an unrelated density depends on spin signs or if selection is allowed to inspect the Gaussian noises.

## 2. A finite-measure anti-concentration lemma

For any probability \(\eta\), nonnegative \(h\) with \(E_\eta h^2\le C^2\), finite measure \(dF=f\,d\eta\) with \(0\le f\le Bh\), and measurable real \(U\), one has, for every \(\varepsilon>0\),
\[
 F\{|U|\le\varepsilon\}\le BC\,\eta\{|U|\le\varepsilon\}^{1/2},
 \quad
 \int U^2\,dF\ge\varepsilon^2
       [F(1)-BC\,\eta\{|U|\le\varepsilon\}^{1/2}]_+ .
 \tag{ACM4}
\]
Indeed, apply Cauchy–Schwarz to \(\int h1_{\{|U|\le\varepsilon\}}d\eta\); on the complementary event \(U^2>\varepsilon^2\). The positive part is legitimate since the left side is nonnegative. No normalization by \(F(1)\), independence of selection and \(U\), or moment transfer from an unselected lower bound occurs.

For the two reference replicas in ACM1, with \(p_R(a)=P_\mu(|Z_R|\le a)\), the deterministic inclusion
\[
 \{|Z_R^{(1)}Z_R^{(2)}|\le a^2\}
 \subset\{|Z_R^{(1)}|\le a\}\cup\{|Z_R^{(2)}|\le a\}
\]
and ACM2–4 imply
\[
 \boxed{u_{2,R}\ge
 a^4[m_R-B_R\sqrt{6p_R(a)}]_+,\qquad a>0.}
 \tag{ACM5}
\]
The union bound uses only the identical reference marginals; no selected-replica independence is required. The reference remains precisely the original \(\eta_R\).

## 3. The scalar Lee–Yang criterion at the same source

The primary analytic input is Newman, *Inequalities for Ising Models and Field Theories which Obey the Lee-Yang Theorem*, Commun. Math. Phys. 41 (1975), 1–9, Theorem 1 and Proposition 2, printed pp.1–2, with the cumulant consequences on pp.2–3: [primary paper](https://fig.if.usp.br/~marchett/rg/inequalities-ising-models-field-theories-which-obey-lee-yang-theorem_newman.pdf), DOI 10.1007/BF01608542. Only the nonnegative-source Lee–Yang class and its product representation are imported here; the inequalities used below are derived explicitly. This is also compatible with the fixed old peer334 scalar repair, but no old reader's primary-source access or review vote is inherited.

For a centered, variance-one variable \(Z\) in that class, the even entire moment generating function has
\[
 E e^{zZ}=e^{b z^2}\prod_\ell(1+\gamma_\ell z^2),\quad
 b\ge0,\quad\gamma_\ell>0,\quad
 b+\sum_\ell\gamma_\ell=\tfrac12,\quad
 \delta=(3-EZ^4)/2=6\sum_\ell\gamma_\ell^2 .
 \tag{ACM6}
\]
The sequence may be empty; the sums converge. The last two identities follow by the quadratic and quartic coefficients of its logarithm.

For the actual fixed-\(R\) full Gaussian source, first take finite nonnegative source cutoffs in containing free boxes. The finite Ising Lee–Yang theorem applies. At fixed cutoff the free-state passage gives convergence of its bounded exponential spin functional, uniformly for complex arguments on compact sets. Removing the source cutoff at fixed \(R\) is likewise uniform on compact sets because the omitted absolute spin sum is bounded by its summable weight tail. Its variance converges to \(V_R>0\). The normalized generating functions are entire, even, bounded by \(\exp(C_R|z|)\), and have value one at zero. Hurwitz on each open half-plane preserves the absence of zeros away from the imaginary axis. Thus ACM6 applies to this very \(Z_R\); no field limit, pure-power exponent or free-volume/growing-\(R\) interchange is assumed.

For real \(r\), \(\log(1+x)\) lies between \(x-x^2/2\) and \(x\) when \(x\ge0\). Substitution in ACM6 gives
\[
 e^{r^2/2-\delta r^4/12}\le Ee^{rZ}\le e^{r^2/2}.
 \tag{ACM7}
\]
If \(\delta_n\to0\), this already gives convergence of the scalar generating functions to the standard Gaussian one. For a direct characteristic-function verification, \(\max_\ell\gamma_\ell\le\sqrt{\delta/6}\). For each fixed \(t\), eventually all \(t^2\gamma_\ell\le1/2\). Using \(-x-x^2\le\log(1-x)\le-x\) on that interval gives
\[
 e^{-t^2/2-\delta t^4/6}\le E e^{itZ}\le e^{-t^2/2}
 \quad\hbox{for those }t,
 \tag{ACM8}
\]
so the characteristic functions converge and \(Z_n\Rightarrow N(0,1)\). If \(\delta=0\), the product is empty and \(Z\) is exactly standard Gaussian. This is a scalar criterion for the variance-normalized original positive source, not a construction of the original conformal field.

## 4. Quantitative small intervals from a Fourier kernel

Set \(d_\delta=(\delta/6)^{1/4}\), with \(d_0=0\), and \(T_\delta=1/d_\delta\), with \(T_0=\infty\). In the full band \(|t|\le T_\delta\), every factor \(1-\gamma_\ell t^2\) is nonnegative, and its product is bounded by the exponential of the sum of its logarithmic upper bounds. Consequently
\[
 0\le\phi_Z(t)\le e^{-t^2/2}
 \qquad(|t|\le T_\delta).
 \tag{ACM9}
\]
The endpoints follow by continuity if a factor vanishes; no lower logarithmic estimate is needed at them.

For \(T>0\), use the nonnegative elementary Fourier kernel
\[
 K_T(x)=\left(\frac{\sin(Tx/2)}{Tx/2}\right)^2
       =\frac1T\int_{-T}^{T}(1-|t|/T)e^{itx}\,dt,
 \quad K_T(0)=1.
 \tag{ACM10}
\]
The equality follows by integrating the even triangular function, including its value at zero. The finite Fourier interval justifies Fubini against any probability law. If \(T\le T_\delta\), then for every real center \(v\),
\[
 E K_T(Z-v)=\frac1T\int_{-T}^{T}(1-|t|/T)
              \cos(tv)\phi_Z(t)\,dt
 \le\frac{\sqrt{2\pi}}T.
 \tag{ACM11}
\]
Here symmetry makes \(\phi_Z\) real, and ACM9 permits the estimate \(\cos(tv)\phi_Z(t)\le\phi_Z(t)\). This is why no unknown large-frequency characteristic function enters.

Put
\[
 \kappa_0=\left(\frac{\sin(1/2)}{1/2}\right)^2>0,\qquad
 C_0=\frac{\sqrt{2\pi}}{\kappa_0}.
 \tag{ACM12}
\]
For \(T=\min(a^{-1},T_\delta)\) and \(|x|\le a\), \(K_T(x)\ge\kappa_0\): the sinc function is even and decreasing on \([0,1/2]\), since the derivative numerator \(y\cos y-\sin y\) has derivative \(-y\sin y\le0\). Markov's inequality applied to the nonnegative kernel in ACM11 now proves
\[
 \boxed{\sup_{v\in\mathbb R}P(|Z-v|\le a)
       \le C_0\max\{a,d_\delta\},\qquad a>0.}
 \tag{ACM13}
\]
The bound can exceed one, which is harmless. It covers the Gaussian \(\delta=0\) case directly with \(T=1/a\).

Applying ACM13 at center zero in ACM5 yields the same-measure quantitative conclusion
\[
 \boxed{u_{2,R}\ge a^4
 [m_R-B_R\sqrt{6C_0\max\{a,(\delta_R/6)^{1/4}\}}]_+.}
 \tag{ACM14}
\]
In particular, when \(m_R>0\), \(B_R>0\), and
\[
 a_R=\frac{m_R^2}{96C_0B_R^2},\qquad
 (\delta_R/6)^{1/4}\le a_R,
 \tag{ACM15}
\]
the subtracted mass is at most \(m_R/4\), so
\[
 \boxed{u_{2,R}\ge\frac{3m_R}{4}
       \left(\frac{m_R^2}{96C_0B_R^2}\right)^4.}
 \tag{ACM16}
\]
This is a quantitative finite-measure bound. It does not claim the ninth/eighth powers are optimal. A growing \(B_R\) must satisfy the displayed quantitative condition and retains its explicit \(B_R^{-8}\) cost; qualitative scalar convergence alone never provides a uniform growing-density conclusion.

## 5. Positive selected moment on a stipulated collapse family

Consider any sequence of original radii with \(\delta_R\to0\), \(j_R\le B\) for one fixed finite \(B\), and \(\liminf m_R\ge b>0\). Necessarily \(0<b\le B\). For all sufficiently late radii \(m_R\ge b/2\). Choose the fixed
\[
 a_*=\frac{b^2}{384C_0B^2},\qquad
 c_*=\frac b4\,a_*^4>0 .
 \tag{ACM17}
\]
Eventually \(d_{\delta_R}\le a_*\), and ACM14 subtracts at most \(b/8\). Therefore \(u_{2,R}\ge(3b/8)a_*^4\ge c_*\). The exact finite-\(R\) inequality ACM14, rather than just an asymptotic label, controls the dependence on \(b,B,\delta_R\).

The elementary qualitative argument is consistent: ACM8 gives \(p_R(a)\to P(|N(0,1)|\le a)\), which tends to zero as \(a\downarrow0\); first select a fixed small \(a\), then let the original family advance in ACM5. The new payment is the small-ball control plus bounded density. It is not an inference from an unselected positive second moment and a positive mass alone.

Apply this result to exactly MSB24's and IRM's stipulated original input \(u\), image \(s(u)\), fixed SQ corridor, original sector \(A_s\), original retained test and existing SSW horizon. Pathwise original answered decrements give \(j_u\le1_{A_s}\xi\le K\). The cap remains the original \(\Lambda_u=\delta_u^{-\vartheta}\); its growth does not change the fixed initial-sector bound \(K\). Along a stipulated collapse sequence in that same corridor, MSB24 gives \(\liminf m_u^{\rm hit}\ge b_\infty=A_D^{-12}b_*>0\). Thus ACM17 applies with \(B=K\) and \(b=b_\infty\).

The same statement holds after the joint restriction in MSB25 to \(h_k(W)<\delta_u^\gamma\) and \(\ell_\tau+q_\tau^{\rm full}<\delta_u^\theta\), for its allowed \(0<\gamma<1/2\), \(0<\theta<1\). The discarded mass tends to zero, and the restricted measure still projects with density at most \(K\). This event is selected before physical colors and Gaussian noises are appended. The positive selected physical moment can therefore coexist, in precisely that restricted measure, with weak auxiliary hit correlation and small fresh terminal prediction.

No collapse family, corridor coverage or intersection of distinct scale families is proved here. At \(\delta_u=0\), MSB already gives zero lift mass, so that case is not normalized or inserted into the positive-mass application.

## 6. A legal full Gaussian observation and uniform weak-intensity response

For this response section take \(R\ge1\), exactly the range of SSG's uniform Gaussian-source convolution comparison. Keep the original infinite critical state's channel, for arbitrary prescribed \(0<\alpha_R\le\alpha_0<\infty\):
\[
 \lambda_R=\sum_z w_R(z)G(0,z),\quad
 s_R(z)=\alpha_R w_R(z)/\lambda_R,\quad
 Y_z^{(i)}=\sqrt{s_R(z)}\sigma_z^{(i)}+\zeta_z^{(i)},\quad
 T_i=\sum_z\sqrt{w_R(z)/W_R}\,Y_z^{(i)}.
 \tag{ACM18}
\]
All \(\zeta\)'s are independent standard normal noises, appended after the actual selected spins. The deterministic coefficients have squared sum one. The finite-coordinate statistics converge in \(L^2\), with mean \(M_R^{(i)}/\sqrt{\mathcal A_R}\), \(\mathcal A_R=\lambda_RW_R/\alpha_R\). No selected mark receives a new fixed dose, and no record, FK partition or latent color is supplied as observation side information.

For \(\psi=\tanh\), or separately \(\psi=\operatorname{sign}\), set
\[
 F_\psi(Y)=\tfrac12[1+\psi(T_1)\psi(T_2)],\qquad
 \mathfrak r_{\psi,R}=2\int U_RF_\psi(Y)\,d\mathfrak F_R.
 \tag{ACM19}
\]
The tanh choice is a bounded finite-coordinate Lipschitz limit. Under the actual current-only selection, either physical replica may be globally flipped in the original kernel while preserving the record weight; hence \(\int U_R\,d\mathfrak F_R=0\). Conditional Gaussian integration gives the response to the odd product test used in SSG26–32.

The exact SSG32 estimate, its elementary Gaussian-source convolution comparison and its Wick moment ceilings state
\[
 \mathfrak r_{\psi,R}\ge
 \frac{c_\psi^2 u_{2,R}^2}
 {u_{2,R}/(c_G\alpha_R)+3\sqrt{105}B},
 \quad u_{2,R}\le C_2:=3\sqrt3B,
 \quad C_6:=3\sqrt{105}B,
 \tag{ACM20}
\]
where \(c_{\rm sign}=\sqrt{2/\pi}e^{-1/2}\), \(c_{\tanh}=P(|N(0,1)|\le1)\operatorname{sech}^2(2)>0\), and
\[
 c_G=e^{-3/4}\left(\frac{\sqrt\pi-1}{1+\sqrt{2\pi}}\right)^3>0.
\]
These are invoked as the exact full-current, original-source SSG bounds; the complete SSG source and its current independent review status must accompany adoption of this application. No unweighted-prior Gaussian comparison theorem replaces them.

Combining ACM17 and ACM20 gives the explicit constant
\[
 d_\psi=\frac{c_\psi^2c_*^2}{C_2/c_G+\alpha_0C_6}>0,\qquad
 \boxed{\mathfrak r_{\psi,R}\ge d_\psi\alpha_R}
 \tag{ACM21}
\]
for all sufficiently late members of the stipulated family. This holds even when \(\alpha_R\downarrow0\); it uses the same deterministic observation profile at its original prescribed intensity. With the normalized actual completed law \(\overline{\mathfrak F}_R=\mathfrak F_R/m_R\), SSG's Cauchy–Schwarz prediction bound and \(m_R\le B\) further give
\[
 \boxed{m_R E_{\overline{\mathfrak F}_R}
   [E_{\overline{\mathfrak F}_R}(U_R\mid Y)^2]
   \ge\mathfrak r_{\psi,R}^2/m_R
   \ge(d_\psi^2/B)\alpha_R^2 .}
 \tag{ACM22}
\]
No Gaussian normalization of \(\mathfrak F_R\), root-color identity or native surplus is inferred. If \(m_R=0\), all unnormalized moments and responses are zero and no divided expression is formed.

## 7. What the positive response does and does not compare

NPF bounds prediction of a fresh remaining-graph magnetization from its terminal spin pool. ACM19–22 concern the actual selected physical pair and the full original Gaussian channel. These are distinct random variables and observation sigma-fields. To make an actual late-cost upper bound, an additional theorem must compare the same original selected observable under the required native reference and preserve the likelihood, conditioning and auxiliary-source factors. Nothing in ACM4–22 supplies that comparison.

A simple Gaussian calibration makes this logical boundary explicit. Let \(X_1,X_2\) be independent standard normals, \(U=X_1X_2\), and \(Y_i=\sqrt\alpha X_i+N_i\). The empty observation pool predicts each \(X_i\) with zero energy, while
\[
 E(U\mid Y)=\frac{\alpha}{(1+\alpha)^2}Y_1Y_2,\qquad
 E[E(U\mid Y)^2]=\frac{\alpha^2}{(1+\alpha)^2}>0.
 \tag{ACM23}
\]
This follows from the two independent scalar Gaussian conditional means. It is not a realization of the NS or IRM lift, nor a counterexample to their theorems. It demonstrates that a positive full-Gaussian prediction energy, by itself, cannot certify non-Gaussianity.

The separate CMS squared-current-component inequality gives a different lower certificate for \(u_2\). ACM17 does not prove that CMS's geometric certificate is bounded below: a lower bound on \(u_2\) cannot be reversed into a lower bound on a quantity lying below it. Conversely CMS is not a premise of the anti-concentration proof.

## 8. Attribution, reading, limits and adoption gate

Root's initial current derivation was ACM3–5 plus the qualitative same-source scalar criterion, the fixed-\(K\) MSB/IRM application and the SSG response composition. selected_spin_route subsequently proposed the band-limited sinc-square proof, independently read the primary printed pp.1–3 through its parsed text, and supplied a separate complete quantitative companion. Root independently checked the normalization in ACM10, explicit \(\kappa_0,C_0\), the shifted-center inequality, and the mass constants. Both are current authors; neither supplies an independent review vote.

Root actually read SSG-v1 in full (421 LF), MSB-v1 in full (528 LF), its current complete review (276 LF), and CMS-v1 in full (233 LF), with requests and contribution records. CMS was received after root's basic anti-concentration derivation; it is context only. Root opened the primary Newman PDF and read the relevant printed pp.1–3 through the tool's parsed text, including Proposition 2 and its proof. A screenshot request returned no image block; no root visual inspection or entire-paper reading is claimed. Primary PDF bytes are not copied into this repository.

All constructions at fixed \(R\) use the actual critical state, complete current kernels, original summable weights and original pair priors before the large-radius family is advanced. Probability Fourier integrals are finite-band and require no moment/lifetime interchange. Gaussian statistic tails are \(L^2\) limits with their original coefficients. The final moment lower bound depends on the genuine bounded completed density and original deficit; it is not a change of mesh normalization. The infinite-volume kernel contracts and SSG response bound must be used with their precise stated hypotheses.

The original target retains fixed \(c,\Delta\), all positive real meshes, a unique \(\mathcal S'\) limit, all Schwartz mixed moments, OS/clustering, non-Gaussianity, normalized separated smooth kernels and full Möbius/SCT covariance. This paper supplies a conditional selected-moment and observation payment inside that research program. A complete current independent nonauthor review must cover every formula ACM1–23, every unnumbered argument, source contract, exceptional case and limit before adoption. No mathematical program, enumeration, simulation or received helper has been executed for this proof.
