# Separated sources and complete microscopic plane prediction

Research date: 2026-10-08 UTC. Unit Ising 3.3.2. Authors/contributors: root, batch71_recovery, and batch71_recovery/hpc_author_sanity. Root proposed and developed the reflection-energy approximation from smooth bulk sources to separated points. The parent checked the actual scaling and the correct continuum functional interpretation. The narrow author-side branch supplied the extension to weakly convergent signed measures with bounded total variation. These are author roles; a complete nonauthor review is required. The canonical links the [complete nonauthor review](review-separated-source-plane-prediction.md), which found no required mathematical, normalization, source-attribution or scope correction. Statements above about a pending review describe the author freeze; the completed review and subsequent immutable-object preservation are separate later acts.

This note extends the exact fixed-Schwartz conclusion HPC40 to point sources and finite signed measures that remain a positive macroscopic distance from the original coordinate plane. The projection is still onto the complete closed linear span of all microscopic plane spins. The proof uses the reflected covariance to bound an approximation error whose ordinary bulk variance may diverge. It assigns no finite variance to a continuum point field.

The linear convergence is unconditional on each actual NKO/SQ kernel subsequence. A separate consequence combines it with the already proved actual critical plane conditional-product theorem to identify the nonlinear residual's second-moment limit. Only if a Riesz covariance is additionally assumed does the explicit decoder of unit 3.3.7 evaluate that limit as a strictly positive constant. The new bound pays the previously missing upper direction for microscopic linear energy. It does not prove the Riesz hypothesis or continuity of the full nonlinear boundary conditional expectation.

## 1. Exact lattice and continuum quantities

Keep the critical free zero-field nearest-neighbor Ising state on \(\mathbb Z^3\), its two-point function \(G\), and NKO's Gaussian normalization \(\lambda_R\). Write
\[
 \alpha_R=\frac{R^3}{\lambda_R},\qquad
 P_{\rm lat}=\{0\}\times\mathbb Z^2,\qquad
 \theta(x_1,x_\perp)=(-x_1,x_\perp),\qquad H_+=\{x_1>0\}.
 \tag{HPS1}
\]
Let \(\mathcal L_P\) be the closed real linear span of the plane spins in the original probability \(L^2\), and let \(\Pi_P\) be its orthogonal projection. The reflection also acts on spin observables by permuting their lattice sites.

Choose any one of NKO's actual kernel subsequences within the prescribed SQ list. On it,
\[
 \kappa_R(u/R)=\alpha_R G(u),\quad u\in\mathbb Z^3,
 \qquad \kappa_R\longrightarrow\kappa
 \quad\hbox{locally uniformly away from }0 .
 \tag{HPS2}
\]
The interpolated kernels and the genuine plane restriction \(\kappa_P(z)=\kappa((0,z))\) are the same objects as NKO/PFI. We use NKO's \(d=2\) near-diagonal budget, including the zero lattice site, and its envelope \(C\max(1,|z|^{-3/2})\). Nothing here fills gaps between the SQ radii.

Fix a compact \(D\subset H_+\), at distance at least \(d_*>0\) from the plane. Let \(\mu_R\) be deterministic real signed measures on the rescaled lattice with support in \(D\), and assume
\[
 \mu_R\ \rightharpoonup\ \mu,\qquad
 \sup_R\|\mu_R\|_{\rm TV}<\infty,\qquad
 \operatorname{supp}\mu\subset D .
 \tag{HPS3}
\]
Weak convergence here is against continuous functions on the common compact set. Each \(\mu_R\) has finite support since it is on \(R^{-1}\mathbb Z^3\cap D\). Define the original spin observable
\[
 A_R(\mu_R)=\sqrt{\alpha_R}
       \sum_{u\in\mathbb Z^3}\mu_R(\{u/R\})\sigma_u,\qquad
 J_R(\mu_R)=\|\Pi_P A_R(\mu_R)\|_2^2 .
 \tag{HPS4}
\]
These are genuine finite lattice sums at each \(R\); their ordinary variances need not remain bounded. In particular \(\mu_R=\delta_{u_R/R}\), with \(u_R/R\to a\in H_+\), gives \(\alpha_R\|\Pi_P\sigma_{u_R}\|_2^2\).

On real plane tests \(g\in\mathcal S(\mathbb R^2)\) put
\[
 Q_P(g_1,g_2)=
  \iint g_1(y)\kappa_P(y-z)g_2(z)\,dy\,dz .
 \tag{HPS5}
\]
The integral is absolutely finite for Schwartz tests: the near singularity is locally integrable in dimension two, and the remaining kernel is bounded. It is nonnegative on the diagonal by the actual lattice covariance and the NKO contact budget. Let \(\mathcal H_P\) be the Hilbert completion after quotienting any zero-norm tests. This definition needs no Gaussian field and no claim about a bulk point random variable. Compact smooth plane tests are dense in this space. Indeed physical smooth cutoffs converge to any Schwartz test in its Schwartz topology; the locally integrable near kernel and bounded far kernel make \(Q_P\) continuous in that topology.

For a separated signed measure \(\mu\), initially on compact smooth plane tests, define
\[
 L_\mu(g)=\int_D\!\mu(dx)\int_{\mathbb R^2}
                  \kappa\bigl(x-(0,y)\bigr)g(y)\,dy ,
 \qquad
 \mathcal R_\kappa(\mu,\nu)=
       \iint\kappa(x-\theta y)\,\mu(dx)\nu(dy).
 \tag{HPS6}
\]
The kernel in the second integral is continuous on any two common compact sets a positive distance inside \(H_+\). The result below proves \(L_\mu\) continuous in \(Q_P\), so it has a unique Riesz representer \(\xi_\mu\in\mathcal H_P\). Write \(J_\kappa(\mu)=\|\xi_\mu\|_{\mathcal H_P}^2\).

**Theorem.** Under HPS1–HPS3, on the same chosen kernel subsequence,
\[
 \boxed{\ J_R(\mu_R)\longrightarrow J_\kappa(\mu),\qquad
    0\le J_\kappa(\mu)\le\mathcal R_\kappa(\mu,\mu)<\infty .\ }
 \tag{HPS7}
\]
The convergence also holds for the prediction Gram matrix of any specified finite family of such sources. Positivity of \(\mu_R\) or \(\mu\) is unnecessary. The fixed compact support, distance and total-variation conditions are real hypotheses.

## 2. Site reflection positivity bounds the projection error

For any real finite linear observable \(X\) whose sites lie on or above the lattice plane, site reflection positivity gives
\[
 \mathbb E[X\,\theta X]\ge0,\qquad
 |\mathbb E[X\,\theta Y]|^2
     \le \mathbb E[X\,\theta X]\,\mathbb E[Y\,\theta Y].
 \tag{HPS8}
\]
For clarity, the needed assertion has a direct finite-volume proof. In a finite reflection-symmetric free box, condition on its plane spins. No nearest-neighbor edge joins the two strict open sides; their conditional laws are independent and reflection images. Thus \(\mathbb E[X\theta X]\) is the expectation of the square of the conditional mean of \(X\). The reflected bilinear form is positive semidefinite, and applying its quadratic polynomial to \(X+tY\) proves Cauchy–Schwarz. Let symmetric boxes exhaust the lattice. Only finitely many two-point correlations enter the present linear forms, and their critical free limits are the specified \(G\). This proves HPS8 in that actual infinite-volume state.

A finite plane-linear \(Y\) satisfies \(\theta Y=Y\). Consequently HPS8 and the variational characterization of projection imply
\[
 \|\Pi_P X\|_2^2
  =\sup_{\substack{Y\ {\rm finite\ plane\ linear}\\ \mathbb EY^2>0}}
       \frac{|\mathbb E XY|^2}{\mathbb EY^2}
  \le \mathbb E[X\theta X].
 \tag{HPS9}
\]
If the plane span is zero the supremum is zero. Finite linear tests are dense by its definition, so the supremum is over the whole microscopic plane, not a macroscopic subset. No conditional expectation on the infinite plane sigma-field has been passed through a limit in this proof.

For any two finite upper-half linear observables,
\[
 \big|\|\Pi_P X\|_2-\|\Pi_P Z\|_2\big|
 \le\|\Pi_P(X-Z)\|_2
 \le\bigl(\mathbb E[(X-Z)\theta(X-Z)]\bigr)^{1/2}.
 \tag{HPS10}
\]
This is the relevant contraction. The right-hand side can tend to zero even when the unreflected variance of \(X-Z\) does not.

## 3. Reflected-energy convergence for signed measures

For two families \(\mu_R,\nu_R\) with common compact support inside \(H_+\), uniformly bounded total variations and weak limits \(\mu,\nu\), one has the exact identity and its limit
\[
 \begin{split}
 \mathbb E[A_R(\mu_R)\,\theta A_R(\nu_R)]
 &=\iint\kappa_R(x-\theta y)\,\mu_R(dx)\nu_R(dy)\\
 &\longrightarrow\mathcal R_\kappa(\mu,\nu).
 \end{split}
 \tag{HPS11}
\]
The first equality evaluates \(\kappa_R\) only at actual difference-grid points; \(\theta\) is the exact lattice reflection. All arguments \(x-\theta y\) stay in one compact set with first coordinate at least \(2d_*\). Uniform convergence in HPS2 therefore removes the kernel error, bounded by its sup norm times the two total variations.

For the remaining fixed continuous kernel, products of two weakly convergent signed measures converge on the product compact set when their total variations are uniformly bounded. One direct justification is to approximate the continuous kernel uniformly by finite sums of products of continuous functions on the two factors, and use weak convergence on each product. Such finite sums are uniformly dense; a finite rectangular partition with continuous partitions of unity also gives this approximation directly. The uniform total-variation bound pays the approximation error. This proves HPS11 for arbitrary signed sources, without an unproved domination by their ordinary bulk variances.

Taking equal sources proves \(\mathcal R_\kappa(\mu,\mu)\ge0\). The same argument applies to any fixed finite signed linear combination. There is no contact term because the reflected supports remain separated from each other.

## 4. Continuum plane functionals and the fixed smooth-source input

For a compact smooth plane test define its actual lattice version by
\[
 B_R(g)=\sqrt{\alpha_R}R^{-2}
                  \sum_{i\in\mathbb Z^2}g(i/R)\sigma_{(0,i)} .
 \tag{HPS12}
\]
Its variance converges to \(Q_P(g,g)\). To see the diagonal control explicitly, split the double sum into \(|i-j|\le\varepsilon R\) and its complement. Taking absolute values in the near part, the bounded compact test and NKO's \(R^{-2}\) plane-shell sum give \(C_g(\varepsilon+R^{-1})^{1/2}\). The continuum near part is at most \(C_g\varepsilon^{1/2}\). The remaining compact part is an ordinary Riemann sum by HPS2. There is no unaccounted diagonal covariance.

For a separated \(\mu_R\), the covariance of HPS4 with HPS12 converges to \(L_\mu(g)\). Here every mixed separation from the plane stays positive. The plane Riemann sum converges uniformly in the source point on its compact support, using HPS2 and uniform continuity off zero. Weak convergence of \(\mu_R\), together with its bounded total variation, finishes the passage. Combining HPS9, HPS11 and the converging boundary variance yields
\[
 |L_\mu(g)|^2
       \le\mathcal R_\kappa(\mu,\mu)\,Q_P(g,g),\qquad
 \|\xi_\mu-\xi_\nu\|_{\mathcal H_P}^2
       \le\mathcal R_\kappa(\mu-\nu,\mu-\nu).
 \tag{HPS13}
\]
The first inequality extends \(L_\mu\) uniquely to \(\mathcal H_P\) and gives its Riesz representer. The second follows by linearity and the first applied to the difference. The construction also applies to every deterministic finite signed measure on a compact subset of \(H_+\): round its points to the nearby rescaled lattice in a slightly enlarged compact set, preserving a positive distance from the plane and a uniform total-variation bound. The resulting pushforwards converge weakly. The formula HPS6, rather than the choice of discretization, fixes the representer.

Now take a fixed real \(\varphi\in C_c^\infty(H_+)\), and let
\[
 \nu_{R,\varphi}=R^{-3}\sum_{u\in\mathbb Z^3}
                          \varphi(u/R)\delta_{u/R}.
 \quad\text{Then}\quad
 A_R(\nu_{R,\varphi})
       =\frac{\sum_u\varphi(u/R)\sigma_u}{\sqrt{R^3\lambda_R}} .
 \tag{HPS14}
\]
This checks the source normalization exactly. HPC40 therefore proves
\[
 \|\Pi_P A_R(\nu_{R,\varphi})\|_2^2
          \longrightarrow J_\varphi
          =\|\xi_{\varphi\,dx}\|_{\mathcal H_P}^2 .
 \tag{HPS15}
\]
The last identification is worth making explicit. In PFI/HPC's Fourier convention, \(Q_P(g,g)=\int|\widehat g(p)|^2m(p)\,dp\) and
\[
 L_{\varphi\,dx}(g)
       =\operatorname{Re}\int\overline{\widehat g(p)}
                            \ell_\varphi(p)\,dp,\qquad
 \|\xi_{\varphi\,dx}\|_{\mathcal H_P}^2
       =\int\frac{|\ell_\varphi(p)|^2}{m(p)}\,dp .
 \tag{HPS16}
\]
The mixed formula follows from the full covariance pairing of fixed Schwartz sources, or directly from the tempered Fourier identity with the already paid plane trace. The source is real, so the spectral functions have the involution \(a(-p)=\overline{a(p)}\). The same symmetrization and dense \(L^2(m\,dp)\) variational argument as HPC32 gives the second formula. In particular the inverse Fourier transforms of compact smooth momentum tests are Schwartz plane tests, so this completion contains the full dense decoder class used there. The quotient at \(m=0\) is zero and Cauchy–Schwarz makes the resulting energy finite. No division by \(v_\varphi\), or positive lower bound for it, is used.

HPC's stated fixed-Schwartz result is the new substantive smooth-source input in this note. The present reflection argument does not reprove its Fourier upper bound. The complete microscopic plane is retained in both HPS15 and HPS9.

## 5. Mollification proves the separated-source limit

Choose a real nonnegative unit-mass \(\eta\in C_c^\infty(\mathbb R^3)\), supported in the unit ball, and let
\[
 \eta_\varepsilon(x)=\varepsilon^{-3}\eta(x/\varepsilon),
 \qquad \varphi_\varepsilon=\eta_\varepsilon*\mu,
 \qquad \nu_\varepsilon=\varphi_\varepsilon\,dx .
 \tag{HPS17}
\]
For sufficiently small \(\varepsilon>0\), all these smooth sources are supported in one enlarged compact subset of \(H_+\), at distance at least \(d_*/2\) from the plane. They converge weakly to \(\mu\) and satisfy \(\|\nu_\varepsilon\|_{\rm TV}\le\|\mu\|_{\rm TV}\). Since the reflected kernel is continuous on that common compact product,
\[
 d_\varepsilon^2:=
 \mathcal R_\kappa(\mu-\nu_\varepsilon,\mu-\nu_\varepsilon)
        \longrightarrow0,\qquad
 \|\xi_\mu-\xi_{\nu_\varepsilon}\|_{\mathcal H_P}
        \le d_\varepsilon .
 \tag{HPS18}
\]
Nonnegativity of the reflected form justifies the nonnegative square root. Weak convergence plus bounded total variation suffices for the limit, by the product argument in Section 3.

At each fixed \(\varepsilon\), use the lattice Riemann measure
\(\nu_{R,\varepsilon}=R^{-3}\sum_u\varphi_\varepsilon(u/R)\delta_{u/R}\).
It converges weakly to \(\nu_\varepsilon\), and its total variation is bounded as \(R\to\infty\). The latter follows from the compact smooth Riemann sum for \(|\varphi_\varepsilon|\); the bound may depend on this fixed \(\varepsilon\). Both source families lie in the same enlarged separated compact set. HPS10–HPS11 give
\[
 \limsup_R
 \left|\sqrt{J_R(\mu_R)}
       -\|\Pi_P A_R(\nu_{R,\varepsilon})\|_2\right|
       \le d_\varepsilon .
 \tag{HPS19}
\]
HPS15 gives the limit of the second norm for this fixed smooth source. Then HPS18 and the triangle inequality imply
\[
 \limsup_R
  \left|\sqrt{J_R(\mu_R)}
           -\sqrt{J_\kappa(\mu)}\right|
       \le 2d_\varepsilon .
 \tag{HPS20}
\]
Let \(\varepsilon\downarrow0\). This proves the full limit in HPS7 on the chosen kernel subsequence. HPS13 already proves its finite upper bound. The order is \(R\to\infty\) at each fixed smooth source, followed by \(\varepsilon\downarrow0\). No moving-source version of HPC40 has been assumed.

For a finite family \(\mu_R^1,\ldots,\mu_R^k\), the union of their compact supports and the minimum of their positive distances give the same hypotheses for every fixed sum and difference. Polarization yields
\[
 \big\langle\Pi_P A_R(\mu_R^i),\Pi_P A_R(\mu_R^j)\big\rangle
       \longrightarrow
       \langle\xi_{\mu^i},\xi_{\mu^j}\rangle_{\mathcal H_P}.
 \tag{HPS21}
\]
This is convergence of the prediction Gram matrix, not convergence of the predictors as random variables on one common probability space.

## 6. Point targets, reflection folding and the domain boundary

For \(u_R/R\to a=(d,z_0)\in H_+\), HPS7 gives the exact point-source statement
\[
 \boxed{\ 
   \frac{R^3}{\lambda_R}\|\Pi_P\sigma_{u_R}\|_2^2
       \longrightarrow J_\kappa(\delta_a),\qquad
   0\le J_\kappa(\delta_a)\le\kappa((2d,0)).
 \ }
 \tag{HPS22}
\]
Every such sequence eventually lies in a common compact subset of \(H_+\). Tangential translations and rounding are included through the actual \(u_R/R\to a\) condition. The upper covariance is finite because \(d>0\). It is an upper bound for plane prediction energy, not the variance of a continuum point field.

One may also handle deterministic signed sources supported on both sides while remaining a positive distance from the plane. For every lattice site \(u\), reflection invariance and \(\theta Y=Y\) for plane-linear \(Y\) imply
\[
 \Pi_P\sigma_u=\Pi_P\sigma_{\theta u}.
 \tag{HPS23}
\]
Thus fold the source through the continuous map \(r(x)=(|x_1|,x_\perp)\) and apply the theorem to \(r_*\mu_R\). The signed total variation cannot increase, weak convergence survives this pushforward, and the folded supports stay inside a common separated upper compact set. The relevant reflected energy is that of the folded measure. A reflected integral for an unfurled two-sided source is not substituted; it could encounter the diagonal.

A source approaching the plane, unbounded total variation, loss of compact support without additional tail control, or randomness in the source coefficients is outside HPS3. In particular a touching-plane measure requires a separate uniform-integrability estimate at the reflected diagonal. The proof does not infer such an estimate from off-origin kernel convergence. No all-real-mesh or kernel-uniqueness claim follows from HPS22.

## 7. The actual nonlinear residual as a separate imported consequence

For this section only, use the already proved original critical plane conditional-product identity. It is stated as P22–P23 in unit 3.3.7's plane-rank manuscript and reconstructed, with its uniform finite-field/critical-continuity passage, in that unit's information-flow Proposition 1. This is an imported actual-model theorem. Section 2's finite-box argument alone did not justify conditioning on the infinite plane.

Let \(\mathcal F_P=\sigma(\sigma_i:i\in P_{\rm lat})\), and put
\(M_R=\mathbb E[A_R(\mu_R)\mid\mathcal F_P]\).
The imported identity applies to every finite upper-half source here, and gives
\[
 \|M_R\|_2^2
       =\mathbb E[A_R(\mu_R)\theta A_R(\mu_R)],\qquad
 \|M_R-\Pi_PA_R(\mu_R)\|_2^2
       =\mathbb E[A_R(\mu_R)\theta A_R(\mu_R)]-J_R(\mu_R).
 \tag{HPS24}
\]
The second equality is nested orthogonal projection because
\(\mathcal L_P\subset L^2(\mathcal F_P)\).
Each identity holds in the fixed original infinite-volume state before any scaling. A convergence rate in the outer finite-box approximation is not needed to use an identity already proved for every finite target.

Consequently HPS7 and HPS11 supply
\[
 \boxed{\ 
 \|M_R-\Pi_PA_R(\mu_R)\|_2^2
       \longrightarrow
 D_\kappa(\mu):=
       \mathcal R_\kappa(\mu,\mu)-J_\kappa(\mu)\ge0 .
 \ }
 \tag{HPS25}
\]
For each finite collection of targets the corresponding nonlinear-residual Gram matrix converges as well, by the same sum/difference polarization. This is an actual second-moment statement about the part of the full conditional prediction outside its closed linear span. It does not identify a joint distributional limit of those conditional predictors or identify them as functions of a declared continuum trace.

HPS25 is nonnegative, but is not claimed to be strictly positive for every possible \(\kappa\). The Riesz specialization below has an additional hypothesis, kept explicit. No use of the original fourth-cumulant defect is made in deriving HPS24–HPS25.

## 8. Riesz specialization and the exact previously missing direction

Assume, in addition to the actual selected-kernel hypotheses, that
\[
 \kappa(x)=A|x|^{-2\Delta},\qquad
 A>0,\quad \tfrac12<\Delta<1 .
 \tag{HPS26}
\]
This pure-power assertion is not proved by NKO, HPC or this note. For
\(a=(d,z_0)\), \(d>0\), unit 3.3.7's checked continuum plane calculation gives the coefficient representer
\[
 p_{d,z_0}(y)=\frac{1-\Delta}{\pi}
       \frac{d^{\,2-2\Delta}}
            {(d^2+|y-z_0|^2)^{\,2-\Delta}},\qquad
 \int_{\mathbb R^2}p_{d,z_0}(y)\,dy=1 .
 \tag{HPS27}
\]
Its plane convolution is
\(\kappa_P*p_{d,z_0}(y)=A(d^2+|y-z_0|^2)^{-\Delta}\).
The Fourier identity and finite covariance norm are P4–P6 of that source; its P4a–P4b also give the direct integral
\[
 J_\kappa(\delta_a)
   =A\int p_{d,z_0}(y)(d^2+|y-z_0|^2)^{-\Delta}\,dy
   =A(1-\Delta)d^{-2\Delta}.
 \tag{HPS28}
\]
Indeed the two exponents in the product sum to \(2\), and
\(\int_{\mathbb R^2}(d^2+|y|^2)^{-2}dy=\pi/d^2\).
The amplitude \(A\) scales the covariance and the projection energy once; it does not change the coefficient \(p_{d,z_0}\). No numerical Bessel calculation is used here.

Combining HPS22 with this exact representer gives equality for the **optimal microscopic** plane energy, not merely the energy of one macroscopic trial decoder. Using the separately imported plane conditional product then gives
\[
 \begin{split}
 \frac{R^3}{\lambda_R}\|\Pi_P\sigma_{u_R}\|_2^2
     &\longrightarrow A(1-\Delta)d^{-2\Delta},\\
 \frac{R^3}{\lambda_R}
 \big\|\mathbb E[\sigma_{u_R}\mid\mathcal F_P]
                          -\Pi_P\sigma_{u_R}\big\|_2^2
     &\longrightarrow
 A\big[2^{-2\Delta}-(1-\Delta)\big]d^{-2\Delta}>0 .
 \end{split}
 \tag{HPS29}
\]
For strictness, \(2^{2\Delta}(1-\Delta)\) equals \(1\) at \(\Delta=1/2\), and its logarithmic derivative is \(2\log2-(1-\Delta)^{-1}<0\) on the open interval. Hence the displayed bracket is positive. This is the same already evaluated constant from P337, now reached by the full microscopic projection under the explicit actual-kernel/Riesz assumptions. There is no claim of priority for the Riesz decoder or its constant.

P337's P25 previously obtained only a liminf for the microscopic linear energy and thus only a limsup for this nonlinear residual from an explicit decoder. HPS22 supplies the missing opposite direction on the actual prescribed SQ kernel subsequences. It does not supply P337's stronger continuum-boundary sufficiency assumption, and it does not extend the result to arbitrary meshes or prove HPS26.

## 9. What remains before a non-Gaussian continuum conclusion

A microscopic conditional mean is a function of all plane spins. Even when its linear projection energy and its nonlinear residual energy have identified limits, there is no automatic continuity of conditional expectation under weak convergence of finitely many rescaled observations. Extra information can remain in microscopic functions of the boundary that are absent from a chosen continuum trace.

The earlier [CP criterion](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/conditional-boundary-projection-continuity.md), CP6 and CP14, asks for the upper-semicontinuity of the full conditional-projection energy for bounded continuous bulk tests, or equivalently an appropriate approximation by fixed finite noisy continuum boundary coordinates. HPC/HPS prove an upper bound for the optimized **linear** class using special covariance structure. HPS25 calculates the leftover nonlinear energy; it does not prove that this leftover has the required continuum measurability or that it vanishes.

Accordingly HPS29 is a conditional positive nonlinear-response formula, not an unconditional original Binder/defect floor and not a proof of non-Gaussianity of a scaling-limit field. An ordinary Gaussian free-field covariance at the endpoint \(\Delta=1/2\) has zero value of this particular reflection-minus-plane projection gap. No theorem here excludes that covariance as a possible SQ kernel. Other original requirements—one fixed pure-power normalization, all-real-mesh field convergence without subsequences, every Schwartz mixed moment, scalar OS/clustering, smooth normalized separated n-point functions and full Mobius/SCT covariance—remain open.

## 10. Sources, author roles and verification scope

The direct smooth-source input is [HPC](hard-plane-linear-energy-continuity.md), actual frozen author raw **a778737dc93a2e851f0cbe3b457d71b97fde5006**, 35,358 B /422 literal LF, SHA-256 **834a1460be185d912b8f5c64f85b97223abeb6348f3a5ed492acdb667dc1342d**. It was frozen at 20:50:10 UTC, uniquely created at 20:51:46 and wholly actual-read at 20:51:47. Root freshly fetched this exact body at 20:52:24 and read every line and all 40 displays, completing at 20:53:58. The current theorem uses its proved fixed-source statement HPC40 and exact whole-plane class, with the normalization independently checked in HPS14. HPC is undergoing its own separate complete nonauthor review; that review is not presumed completed by this source identity. The proposed HPS increment is not inserted into HPC's frozen text.

The kernel input is [NKO](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/natural-plane-continuum-operator-compactness.md), canonical actual **d8fa13ca3019913f8e2e4cbc9495f4cec8d6099a**, 35,669 B /373 LF, SHA-256 **f695b7119384ff80a4d8c26b7c78c89049501e505727fdca5feb251adc354829**, published in batch 74 research **0a72f50ad37bedd6c4fb33da3384abfddc186b18**. Root fetched the complete canonical at 20:52:24 and freshly read lines 1–122 for its exact model, selected kernel convergence, genuine plane restriction, contact budget and plane normalization. Root's earlier full author-raw reading and the separate complete nonauthor review are retained in batch 74. This selected rereading is not a new complete review of every NKO ancestor.

The continuum Riesz calculation and its original lattice interface are in P337 [plane-rank](https://github.com/TheorySwampland/ising-model/blob/a7897c09f25c49ec0ee5219444ec911324a9464e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/output/plane-rank.md), actual **4d54bc88620c9ebbe0c6eba40e25a2620169cbd4**, 20,427 B /325 LF, SHA-256 **48bf05200fb51311067e759b4953869d9a6ee22776731c4eb2e6cb0ad345ec44**. Root had completely read all 325 lines at 19:57:24 for PFI; that record is preserved in PFI's actual canonical map. The complete body was fetched again at 20:52:24, and the complete selected ranges 1–158 and 281–325 were freshly read for this note, registered by 20:56:16. These cover the explicit representer, its norm, the conditional diagnostic and the precise P25 direction. The finite-rank middle section and the peer numerical checker were not rerun or newly reread. The Riesz constant is credited to that source; no priority claim is made for it.

For the actual conditional-product import, root completely read P337 [information-flow](https://github.com/TheorySwampland/ising-model/blob/a7897c09f25c49ec0ee5219444ec911324a9464e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/information-flow.md), actual **aa38b75deb4bfb22ef40f08631ab311bac009acb**, 12,473 B /159 LF, SHA-256 **6297624f8f8a45a6cef0ebcf642ee2eb132f8da2e3ed48fae54f75de584361ae**. Its whole body was recovered by actual fetch/hash at 20:42:24 and all 159 lines were newly semantically read for HPS, registered at 21:00:46. Proposition 1's proof pays the signed pin-field comparison uniformly in the plane pattern, removes the remote outer field for each fixed finite target using critical continuity, and only then averages outer configurations and passes the DLR product. This is the actual infinite-plane theorem used in HPS24, not an inference from a finite-volume Markov identity or a status heading. The source itself credits the earlier IHR22–23a result. This task does not claim to have freshly read the complete IHR manuscript or all its primary ancestors.

Root also directly checked the primary premises of this imported theorem. In [Ding–Song–Sun, arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3), the complete selected HTML range 48–66 contains the finite-model setup and Theorem 1.1, with arbitrary signed background and nonnegative comparison field. In the [Aizenman–Duminil-Copin–Sidoravicius author PDF](https://www.unige.ch/~duminil/publi/Ising3d.pdf), the complete selected rendered range 354–446 contains the reflection-positive application, integrability criterion, Corollaries 1.4–1.5 and the explicit nearest-neighbor example in dimension greater than two. These selected readings were complete by **2026-10-08 21:03:47 UTC**. They check those theorem statements and their model applicability; they are not a new full-paper, full-proof or appendix audit.

The full older own CP body, actual **6502f046c222f34dda3718408c8605705b318bc5**, 17,943 B /264 LF, SHA-256 **6dcc76c4f087674251768dcb9741a857ebd8a70391d3442b89b1113e4e63871b**, was personally read in the preceding continuation, registered at 20:31:50 and preserved in batch 75's source index. Its actual body was recovered and verified at 20:42:24. CP6/CP14 are referenced only to identify the still stronger full nonlinear projection-continuity requirement. The message file named information-flow in P337 is not represented here as an independent review of that theorem.

Root wrote and checked the complete HPS proof. Batch71_recovery checked the separated-point scaling and Riesz-functional interpretation; hpc_author_sanity checked the site-reflection estimate, normalization and signed compact-measure extension, and identified the total-variation/separation hypotheses and folding variant. These contributions are author-side. No author/contributor is counted as an independent reviewer. A complete nonauthor review of this exact HPS manuscript remains a distinct required act.

There was no new simulation, enumeration, numerical integral, spectral experiment, or mathematical program execution for HPS. The proof, Riemann estimates, covariance Hilbert-space argument and the short Riesz energy evaluation are analytic. Digest, literal-LF, full-display and later object checks concern artifact identity only. All other units are read-only; no source file or frozen predecessor was modified. Primary-source reading records preserve their actual selected scopes; no complete historical priority survey is claimed.

Author freeze: 2026-10-08 21:04:24 UTC. The complete HPS author manuscript is frozen in memory only. Proposed path: work/separated-source-plane-prediction.md; proposed separate review: work/review-separated-source-plane-prediction.md. No HPS immutable blob, repository path, tree, commit, ref or Forum publication is claimed at this freeze. Exact preservation, complete nonauthor review, canonical binding and publication are distinct later acts. The original non-Gaussian conformal scaling-limit goal remains OPEN. This final paragraph records the original author freeze and its then-current source/execution scope. The exact raw was subsequently saved as c605a6f9af2f5cd077c91a10c971b7f9daf5b21e and fully read back at 2026-10-08 21:04:41 UTC. Its separately actual complete raw-review prefix is 7f3558b3ab6f70b060d483cdec0233eac14a1e40, 40183 B /253 literal LF, SHA-256 698dc6ce96ce94405a01f3a13e9df071be5675b348d456062bf7003fdfcd7ade, read back at 2026-10-08 21:30:01 UTC. Canonical binding and repository path/tree/commit/ref publication are distinct later operations. No later theorem is inserted as a premise of the frozen proof.
