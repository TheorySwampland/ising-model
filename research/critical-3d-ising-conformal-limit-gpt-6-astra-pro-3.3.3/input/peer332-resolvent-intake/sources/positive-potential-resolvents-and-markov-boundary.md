# Positive-potential resolvents and the Markov locality boundary

Research date: 2026-10-08 UTC. Unit Ising 3.3.2. Authors/contributors: batch71_recovery, the coordinating investigator root, and markov_fractional_sources. Root proposed the initial positive-source diagonal-resolvent test, the finite h-transform and the site-Schur residual interface. Batch71_recovery developed the positive-initial-potential criterion, the exact finite Ising and block-compression diagnostics, and this integration. Markov_fractional_sources checked and clarified the finite criterion with zero source coordinates and absorption rates, and supplied the fractional-process/Feynman–Kac construction and its primary-source checks. These are author-side contributions, not independent reviews of this manuscript. A separate complete nonauthor review is required. The canonical links the [complete nonauthor review](review-positive-potential-resolvents-and-markov-boundary.md), which found no required mathematical, normalization or scope correction and requested 1 precisely stated source-provenance wording correction, incorporated below. Statements above about a pending review describe the author freeze; the completed review and subsequent immutable-object preservation are separate later acts.

This note gives a finite, self-contained criterion and records its application boundary. For a genuine coordinate-diagonal resolvent with strictly positive initial potential, joint complete monotonicity is equivalent to a symmetric M-matrix precision and a nonnegative effective source. Neither this matrix structure nor a compatible positive occupation measure forces spatial locality. No priority claim is made for the general CM/M-matrix mechanism. No theorem below identifies a critical Ising scaling-limit operator or resolves the original non-Gaussian conformal-limit problem.

## 1. The finite criterion with a positive initial potential

All matrices in Sections 1–5 are finite and real. Positive definiteness is separate from entrywise positivity. Let A be symmetric strictly positive definite, G=A^{-1}, and u be a real vector. For d in [0,infinity)^n set
\[
 R_d=(A+\operatorname{diag}d)^{-1},\qquad
 F(d)=u^{\mathsf T}R_du,\qquad h(d)=R_du.
 \tag{CMG1}
\]
Joint complete monotonicity (CM) means (-1)^{|eta|}partial^eta F(d)>=0 for every multi-index eta and every interior d, with the continuous boundary values supplied here by the matrix formula. The matrix formula is analytic near each point of the closed orthant.

**Finite criterion.** Assume h(0)=Gu is strictly positive in every coordinate. Then the following are equivalent: (i) partial_i partial_j F(t 1)>=0 for all i!=j and every finite t>=0; (ii) A_ij<=0 for all i!=j and u>=0; (iii) F is jointly CM. The nonnegative source in (ii) is allowed to have zero coordinates.

Differentiating the inverse, without any sign assumption on u or G, gives
\[
 \partial_iF(d)=-h_i(d)^2,\qquad
 \partial_i\partial_jF(d)=2h_i(d)h_j(d)(R_d)_{ij}.
 \tag{CMG2}
\]
In particular the second derivative with i=j is automatically nonnegative, since (R_d)_ii>0. Assume (i), write h(t)=(A+tI)^{-1}u and g_i(t)=h_i(t)^2, and apply the chain rule:
\[
 g_i'(t)=-\sum_{j=1}^n\partial_i\partial_jF(t\mathbf1)\le0.
 \tag{CMG3}
\]
Each g_i is nonnegative and nonincreasing. If h_i vanished at a finite t_0, g_i would be zero for every t>=t_0. But h_i(t) is the quotient of the polynomial [adj(A+tI)u]_i by det(A+tI), whose denominator never vanishes on this ray. The numerator would vanish identically, contradicting h_i(0)>0. Thus h_i(t)>0 for every finite t>=0.

CMG2 now implies (A+tI)^{-1}_{ij}>=0. The expansion
\[
 (A+tI)^{-1}=t^{-1}I-t^{-2}A+O(t^{-3}),\qquad
 u_i=\lim_{t\to\infty}t\,h_i(t)\ge0
 \tag{CMG4}
\]
proves A_ij<=0 for i!=j and u>=0. This proves (i)=>(ii). Section 2 proves (ii)=>(iii); (iii)=>(i) is immediate.

There is also the simpler positive-source version, without assuming Gu>0 beforehand: if u_i>0 for all i, F is jointly CM if and only if A is a symmetric strictly positive definite Z-matrix, equivalently a symmetric nonsingular M-matrix. Indeed for i!=j,
\[
 \partial_i\partial_jF(t\mathbf1)
 =-2u_i u_j A_{ij}t^{-4}+O(t^{-5}).
 \tag{CMG5}
\]
Nonnegative mixed second derivatives for all sufficiently large t force the signs of A. Conversely an SPD Z-matrix has nonnegative inverse, and G_ii>0 then makes Gu>0, so Section 2 applies. For completeness, choose s>=lambda_max(A); B=sI-A is entrywise nonnegative and has spectral radius s-lambda_min(A)<s. The Neumann series A^{-1}=s^{-1}sum_{k>=0}(B/s)^k proves the inverse positivity used here.

The initial-potential hypothesis in the first criterion is substantive. For example, with a block-diagonal A=diag(1,A_bad) and u=(1,0,...,0), F(d)=1/(1+d_1) is jointly CM regardless of the off-diagonal signs of the SPD block A_bad. The unobserved coordinates then have h_i(0)=0. This example does not have a strictly positive entrywise G and is not a critical Ising example.

## 2. The exact killed-chain representation and zero atoms

Assume (ii) and h=Gu>0. Put H=diag(h), F_0=u^T h>0, and
\[
 B=H^{-1}AH,\qquad Q=-B,\qquad
 k=H^{-1}u,\qquad \pi_i=\frac{u_i h_i}{F_0}.
 \tag{CMG6}
\]
Then Q_ij>=0 for i!=j, Q1=-k<=0 and pi is a probability. Q is the sub-Markov generator of a finite continuous-time chain, killed at rates k_i. Some rates and some initial probabilities may be zero. Nevertheless Q is similar to -A, so every eigenvalue has strictly negative real part and exp(tQ)1 tends to zero. Finite rates exclude explosion. From every initial state the absorption time zeta is finite almost surely and is strictly positive almost surely.

For its complete occupation vector L_i=int_0^zeta 1_{X_s=i}ds, the absorption-density integral, or the finite first-step equations, gives
\[
 \mathbb E_\pi e^{-\sum_i d_iL_i}
 =\pi^{\mathsf T}(B+\operatorname{diag}d)^{-1}k
 =\frac{u^{\mathsf T}(A+\operatorname{diag}d)^{-1}u}{F_0}.
 \tag{CMG7}
\]
The last equality uses that H commutes with diag d. This positive probability representation proves every CM inequality. The finite transient chain has an exponentially decaying lifetime tail, so all occupation moments are finite. As an explicit zero-rate case, A=((2,-1),(-1,2)), u=(1,0)^T gives h=(2/3,1/3)^T, Q=((-2,1/2),(2,-2)), k=(3/2,0)^T and pi=(1,0)^T; eventual killing is still certain.

This is a Markov representation after a positive diagonal transform, not an assertion that -A itself has nonpositive row sums. For example A=((1,-2),(-2,5)) is SPD and a Z-matrix but A1=(-1,3)^T. The transformed chain is reversible for m_i=h_i^2, with conductances c_ij=-A_ij h_i h_j and killing measure h_i u_i. Its Dirichlet form is
\[
 \mathcal E^h(f,f)
 =\sum_{i<j}(-A_{ij})h_i h_j(f_i-f_j)^2
   +\sum_i h_i u_i f_i^2.
 \tag{CMG8}
\]
Its occupation Green matrix is B^{-1}=H^{-1}GH; its Green density with respect to m is G_ij/(h_i h_j). The geometry and range of the positive conductances remain unrestricted.

The complete vector L has no atom at the origin because sum_i L_i=zeta>0. A single coordinate or a proper subset can be zero when it is never visited. If c_0>=0 is added to F, then
\[
 \frac{c_0+F(d)}{c_0+F_0}
 =\mathcal L\left(
 \frac{c_0}{c_0+F_0}\delta_0+
 \frac{F_0}{c_0+F_0}\operatorname{Law}(L)\right)(d),
 \tag{CMG9}
\]
where mathcal L denotes the multivariate Laplace transform. The complete-vector atom at zero is exactly c_0/(c_0+F_0), also obtained by sending d=t1 to infinity. Constant terms do not affect the derivative criterion.

## 3. The finite site-Schur residual and effective-source sign

Let sigma be any centered finite random vector with covariance G_full, and X=f^T sigma with V=Var(X)>0. We allow the intended original nonnegative f. Let S be a finite set of actual coordinates, with K=(G_full)_SS SPD and c=Cov(sigma_S,X)>0 coordinatewise. Nonnegative f and a strictly positive entrywise G_full are one sufficient way to obtain c>0. Define
\[
 u=K^{-1}c,\qquad
 p_0=1-\frac{c^{\mathsf T}K^{-1}c}{V}\ge0.
 \tag{CMG10}
\]
The inequality is the nonnegative variance of X-u^T sigma_S divided by V. Neither Gaussianity of sigma nor prior positivity of u is needed for this calculation.

For the actual independent-noise site channel Y=D^{1/2}sigma_S+N, with standard independent Gaussian N and diagonal D>=0, the complete optimal linear residual divided by V is
\[
 \begin{split}
 H_S(D)
 &=1-\frac{c^{\mathsf T}D(I+KD)^{-1}c}{V}\\
 &=p_0+\frac{u^{\mathsf T}(K^{-1}+D)^{-1}u}{V}.
 \end{split}
 \tag{CMG11}
\]
To verify the first line, optimize the linear prediction quadratic form with output covariance I+D^{1/2}KD^{1/2} and cross vector D^{1/2}c. The push-through identity identifies D^{1/2}(I+D^{1/2}KD^{1/2})^{-1}D^{1/2}=D(I+KD)^{-1}. For the second line multiply to check
(K^{-1}+D)^{-1}=K-KD(I+KD)^{-1}K, then substitute c=Ku. All inverses exist even if D has zero coordinates, since I+KD is similar to I+K^{1/2}DK^{1/2}>0. This is the finite linear-residual mechanism already present in OP5–OP6, not a new Gaussian-noise comparison theorem.

By Section 1, since Ku=c>0, H_S is jointly CM in the individual site precisions if and only if K^{-1} is an SPD Z/M-matrix and u=K^{-1}c>=0. In this case CMG7–CMG9 represent H_S by a killed-chain occupation law plus an atom of mass p_0 at the complete zero vector. Thus a signed effective source is not silently assumed positive: CM itself forces its nonnegative sign under the stated strict cross-potential hypothesis.

This equivalence concerns the complete linear residual as a deterministic covariance function. It does not assert that H_S is the original Ising occupation Laplace transform, the complete nonlinear residual, or a genuinely deleted Ising covariance. Those identifications need their own hypotheses. Positive test-function averages are also not automatically interchangeable with the original coordinate-diagonal channel; Section 4 gives an exact warning.

## 4. An exact zero-field path diagnostic for positive block compression

Take the zero-field ferromagnetic Ising path 1--2--3--4 with tanh J=1/2 on its three edges. An exact construction is to take sigma_1 uniform on {-1,1}, independent edge variables eta_i with P(eta_i=1)=3/4, and sigma_{i+1}=sigma_i eta_i. Thus
\[
 G_{ij}=2^{-|i-j|},\qquad
 G^{-1}=\frac13
 \begin{pmatrix}
 4&-2&0&0\\-2&5&-2&0\\0&-2&5&-2\\0&0&-2&4
 \end{pmatrix}.
 \tag{CMG12}
\]
The full site covariance is an inverse M-matrix. Now form the disjoint nonnegative block observations Z=(sigma_1,sigma_4,sigma_2+sigma_3). Their exact covariance and inverse are
\[
 C=\begin{pmatrix}
 1&1/8&3/4\\1/8&1&3/4\\3/4&3/4&3
 \end{pmatrix},\qquad
 C^{-1}=\begin{pmatrix}
 26/21&2/21&-1/3\\
 2/21&26/21&-1/3\\
 -1/3&-1/3&1/2
 \end{pmatrix}.
 \tag{CMG13}
\]
These matrices multiply to the identity. In particular det C=63/32 and the (1,2) cofactor is 3/16, giving (C^{-1})_12=2/21>0. For X=sum_{i=1}^4 sigma_i=sum_{j=1}^3 Z_j, V=33/4, c=(15/8,15/8,9/2)^T, effective u=(1,1,1)^T and p_0=0. Therefore the three-block noise channel's normalized linear-resolvent function fails joint CM by CMG5.

The block observation is a different experiment. It couples one noisy coordinate to sigma_2+sigma_3; it is not two independent original site observations with diagonal rates. Equivalently, replacing a spatial multiplication operator by the Gram matrix of three averaged modes is an additional projection which need not preserve the resolvent family. The example does not show that the full path's genuine site-diagonal resolvent fails CM—it satisfies it—and does not establish either outcome for NPM's finite original pencil. Even pairwise disjoint nonnegative blocks do not justify that replacement.

## 5. General MTP2 Ising covariance is not automatically inverse M

The Gaussian MTP2 criterion concerns inverse covariance; for an Ising density, MTP2 instead means nonnegative pair interactions, with arbitrary single-site fields. These distinctions are stated in the primary papers [TP] and [EF]. In the Ising log density, single-site fields cancel from every two-coordinate cross difference and the pair term contributes 4J_ij, which also checks its MTP2 sign directly. Here is a direct finite counterexample, independent of any unverified general claim in an older preprint.

On four spins take edges E={13,14,23,24}, all J=atanh(1/2), and fields h_1=J, h_2=-J, h_3=h_4=0. All pair interactions are ferromagnetic, so the strictly positive distribution is MTP2. Its exact integer weights and normalization are
\[
 W(\sigma)=(2+\sigma_1)(2-\sigma_2)
             \prod_{ij\in E}(2+\sigma_i\sigma_j),\qquad
 \sum_{\sigma\in\{-1,1\}^4}W(\sigma)=960.
 \tag{CMG14}
\]
To reproduce this sum analytically, put y=sigma_3,z=sigma_4. Summation over sigma_1 gives 16+4yz+4(y+z), and over sigma_2 gives 16+4yz-4(y+z). Their product is 240+96yz: weight 336 for each equal pair and 144 for each unequal pair. Consequently E y=E z=0 and E yz=2/5. The two conditional means are
\[
 E[\sigma_1\mid y,z]=\frac5{14}+\frac5{14}(y+z)-\frac17yz,\qquad
 E[\sigma_2\mid y,z]=-\frac5{14}+\frac5{14}(y+z)+\frac17yz.
 \tag{CMG15}
\]
These formulas give E sigma=(3/10,-3/10,0,0), E sigma_1 sigma_2=1/4 and all four edge moments 1/2. The centered covariance and its exact inverse are
\[
 C_{\rm mix}=
 \begin{pmatrix}
 91/100&17/50&1/2&1/2\\
 17/50&91/100&1/2&1/2\\
 1/2&1/2&1&2/5\\1/2&1/2&2/5&1
 \end{pmatrix},\qquad
 C_{\rm mix}^{-1}=
 \begin{pmatrix}
 172/95&16/285&-2/3&-2/3\\
 16/285&172/95&-2/3&-2/3\\
 -2/3&-2/3&5/3&0\\-2/3&-2/3&0&5/3
 \end{pmatrix}.
 \tag{CMG16}
\]
Positive probability on every configuration makes the centered covariance SPD. The displayed product is exactly I. The nonedge precision is +16/285, despite entrywise positive covariance. Another check uses conditional independence of sigma_1,sigma_2 given y,z: yz-2/5 is orthogonal to 1,y,z, and CMG15 gives linear partial covariance -(1/49)Var(yz)=-3/175<0.

This is a mixed-external-field, finite-graph diagnostic. It disproves the unqualified assertion that every ferromagnetic/MTP2 Ising covariance has inverse M precision. It is not a counterexample to the original zero-field critical nearest-neighbor model, nor a resolution of the general zero-field finite-graph question. The path example in Section 4 addresses block compression, not that different question. No sign failure is inferred for a critical covariance from a finite noncritical example.

## 6. What the existing occupation architecture actually transfers

OP already defines actual whole-space occupation measures, proves tightness without defect collapse and, on a hypothetical same-SQ defect-zero branch, identifies every actual measure subsequence's joint Laplace functional through a noncommuting profile pencil. NPM supplies the separately calibrated natural-plane extension. Their exact declarations OP24–OP25 and NPM12–NPM14 are the adopted architecture; they do not declare the finite-R functional to be a joint occupation Laplace transform. Scalar spectral exponentials for different profiles cannot simply be sampled independently.

One immediate, derivative-free consequence is useful. If L(g)=E exp[-mu(g)] is an actual limit functional, then for any fixed finite list of bounded nonnegative continuous tests g_0,g_1,...,g_m,
\[
 \sum_{J\subseteq[m]}(-1)^{|J|}
 L\left(g_0+\sum_{j\in J}g_j\right)
 =E\left[e^{-\mu(g_0)}
          \prod_{j=1}^m(1-e^{-\mu(g_j)})\right]\ge0.
 \tag{CMG17}
\]
Thus the same finite sum of limiting source resolvents is nonnegative. Each term is one fixed test; no differentiation of prelimit current moments or common diagonalization is required. A uniformly negative limiting finite difference for an admissible fixed family would obstruct that defect-zero branch. This note supplies no such critical-family violation.

Applying Sections 1–3 to a field limit requires more than these scalar identities. One must identify a fixed physical covariance operator or closed quadratic form and its domain, control the relevant resolvents in a topology strong enough for the asserted source pairings, retain a strictly positive cross-potential in the intended coordinates or a proved infinite-dimensional replacement, and show that the observed potentials are the actual multiplication potentials in that representation. A singular point field cannot be replaced without proof by a finite pointwise covariance. Coordinate restriction, an arbitrary positive block Gram compression, and a noncommuting operator pencil are distinct operations.

OP's uniformly bounded bulk multipliers and NPM's fixed continuous plane profiles have their stated separate calibrations. NPM does not supply a limit for every microscopic diagonal coordinate, arbitrary moving block basis, or the inverse of a candidate continuum covariance. It does not remove a zero plane-mass outcome. The finite criterion does not fill these gaps, imply a genuinely absorbing deleted domain, or furnish a native information/capacity lower bound.

## 7. Fractional Markov Green kernels pass CM but remain nonlocal

There is a continuum family covering the original target's entire two-point exponent interval which defeats the inference from CM to locality. Take 0<alpha<min(2,d), A=(-Delta)^{alpha/2}, and the symmetric stable process with characteristic function E_0 exp(i xi.X_t)=exp(-t|xi|^alpha). Its transient Green kernel is
\[
 G_\alpha(x,y)=c_{d,\alpha}|x-y|^{\alpha-d},\quad c_{d,\alpha}>0;
 \qquad d=3,\quad \alpha=3-2\Delta\in(1,2).
 \tag{CMG18}
\]
The Gaussian generalized field with this covariance is FGF_s with s=alpha/2. Its precision is nonlocal. The parameter and Green statements are verified in [FGF] and the stable-process source [FK]; this is a comparison model, not a claimed Ising limit.

To check full profile compatibility directly, choose u(x)=exp(-|x|^2)>0. Its Green quadratic form F_0=int |u_hat(xi)|^2|xi|^{-alpha}d xi is finite because d>alpha. For a nonnegative bounded Borel potential V put F(V)=int_0^infinity <u,exp[-t(A+V)]u>dt; this defines a Green quadratic form, not a bounded L2 inverse at zero energy. The bounded-potential Feynman–Kac formula [FK] gives a single positive probability measure on starting point, duration and path,
\[
 d\mathsf Q(x,t,\omega)
 =F_0^{-1}u(x)u(X_t(\omega))\,dx\,dt\,d\mathbb P_x(\omega),
 \qquad t>0,\qquad
 \ell(B)=\int_0^t1_{\{X_s\in B\}}\,ds.
 \tag{CMG19}
\]
Its mass is one by the definition of F_0. Its path occupation ell is a finite positive measure, of total mass t>0. For every finite family of nonnegative bounded Borel g_j,
\[
 \frac{F(\sum_j z_jg_j)}{F_0}
 =E_{\mathsf Q}\exp\left[-\sum_j z_j\ell(g_j)\right],
 \qquad z_j\ge0.
 \tag{CMG20}
\]
This proves joint CM and consistency from one actual positive measure, while retaining possible zero observations on proper supports. Interior derivatives are finite by exponential damping in each differentiated coordinate; boundary moments need not all be finite. Replacing ell by a spatially weighted occupation gives the same identity with potentials a g_j for any fixed bounded a>=0. No identification with NPM's normalization or full theorem package is asserted.

The stable Dirichlet form on its fractional Sobolev domain is
\[
 \mathcal E(f,g)=\frac{\kappa_{d,\alpha}}2
 \iint\frac{(f(x)-f(y))(g(x)-g(y))}
 {|x-y|^{d+\alpha}}\,dx\,dy,\qquad \kappa_{d,\alpha}>0.
 \tag{CMG21}
\]
This is the constant-coefficient whole-space case of [FK, Section 4.1]. For nonzero nonnegative smooth f,g with separated compact supports, expansion gives
mathcal E(f,g)=-kappa_{d,alpha}int int f(x)g(y)|x-y|^{-d-alpha}dxdy<0. A local Dirichlet form would give zero. Thus even locality, not only strong locality, fails.

The same fractional covariance is compatible with two-point OS reflection positivity. For beta=alpha/2 in (0,1), direct substitution gives
\[
 q^{-\beta}
 =a_\beta\int_0^\infty\frac{\lambda^{-\beta}}{q+\lambda}\,d\lambda,
 \qquad
 a_\beta^{-1}=\int_0^\infty\frac{r^{-\beta}}{1+r}\,dr\in(0,\infty).
 \tag{CMG22}
\]
Each multiplier (|xi|^2+lambda)^{-1} is a massive Euclidean Green kernel. After spatial Fourier transform its reflected-time quadratic form is the integral of
(2 omega)^{-1}|int_0^infinity exp(-omega t)f_hat(t,p)dt|^2, where omega=sqrt(|p|^2+lambda), hence is nonnegative. Integrating with the positive weight in CMG22 retains that sign; Schwartz tests supported strictly on the positive time side make the expressions well defined, and d>alpha controls the zero-momentum singularity. This checks two-point reflection positivity only, without claiming that this Gaussian comparison solves the non-Gaussian target.

Markov potential and Gaussian spatial Markov locality must therefore remain distinct. [FGF, Section 4.2, footnote 6 and Section 5] explains that the fractional conditional decomposition uses the whole exterior; its boundary terminology does not mean only a boundary germ. This note neither denies that exterior-conditioned decomposition nor derives a local boundary screen from an occupation Green representation.

## 8. Antecedents, actual reading scope and author freeze

Sokal's 1982 paper [S], Section 5, page 374, explicitly lists the off-diagonal sign of finite inverse two-point matrices as an issue to prove or disprove, and reports spectral information in Euclidean-invariant OS-positive field theories. This is historical evidence that the structural direction is old, not a claim that the same finite zero-field problem remains open in 2026. We have not checked a complete present-day resolution of that question. Our finite proofs and explicit diagnostics do not rely on the historical open-problem label.

The earlier 2019 version of [EF], found in an author-uploaded copy, contains a cycle-specific palindromic Ising result and a general-negative sentence without a counterexample at that passage. The accessed latest arXiv v3 omits that cycle-specific passage and proposition. We use neither the deleted sentence as a current theorem nor the absence of a search result as evidence of an open problem. Section 5's counterexample is established by its own displayed integer sums and rational inverse.

The following actual repository bodies were freshly fetched and hashed. Object identity, semantic reading and current-main path verification are distinct; this note claims no fresh publication-path/tree audit. P332 is research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/. Repository provenance does not rank units; adopted claims are judged in their stated hypotheses.

| Input | Actual Git blob | UTF-8 bytes / LF | SHA-256 |
|---|---|---:|---|
| OP, P332 work/bounded-precision-occupation-spectral-mixtures.md | ee24cb9e12350e440852fe6e045462b85e7a5ab5 | 34951 /313 | c68926d8281fa4637ccd724d2102a17cd93337c51c586846069017acf705a971 |
| NPM canonical, P332 work/natural-plane-occupation-measures.md | 2b249ccc73fcafde0c29a4ff00b9e5a721e856c4 | 31057 /275 | 67ddb8b467fd0076288a76622805cd14742ba9494510cff122f04cd301e97e12 |
| NPM original complete nonauthor raw review | c9ccc169ec89a62ef6e030ae8cb9630cc8ffb10b | 37441 /152 | c55b5592b37a4969de6d0c14f8743cd3fe670875670c55db50ad97aace7149bc |

Batch71_recovery freshly read OP lines 1–110 and 228–281 only; the whole 313-line string was hashed, not claimed as freshly semantically read. These ranges include the exact linear channel/resolvent and complete spatial architecture and boundary. No new full OP review or ancestry audit is claimed. NPM's complete 275-line raw and its actual two canonical replacement paragraphs were read during the separate binding task, as was occupied_proof_review's entire actual 152-line prefix. The original raw is 8f47cef38cd8040a9eef4babc174332741aa3171, 30112 B /275 LF, SHA-256 e01108cc255dc23b3bb9f9299c4aa7e2fc406860b10a5e01e0fee39971538f63. Full reversible replay showed only raw lines 3 and 275 changed and all 21 displays identical. That was a binding check, not batch71_recovery's independent mathematical review of NPM. Its final combined review 3e6cc0067204856283be5e39b8b79bd2dcb78910 preserves occupied's entire verdict and separately signs the binding appendix. NPM is an unchanged antecedent, not retrospectively enlarged by the present note.

For [TP], batch71_recovery read the MTP2 definition/closure and Gaussian inverse-M criterion in the accessed arXiv body; for [EF] v3, the exponential-family/Ising positivity criterion and palindromic definitions. Neither entire paper was newly audited. The complete older cycle proof was read in the author-uploaded v1 but is not a premise here. [S] was read at the relevant Section 5 passage, not across its full 83-page PDF. For [FGF], markov_fractional_sources read Section 1.3, Proposition 2.2, Theorem 3.3(i), Section 4.2 footnote 6 and Section 5's conditional/locality discussion; batch71_recovery independently read Section 1.3, the theorem statement and that footnote. For [FK], the contributor read the opening Hunt/Feynman–Kac definition and Section 4.1; batch71_recovery independently read those definition/form passages. The contributor also checked the stable generator in Chen–Kim–Song's 2010 JEMS paper. These are selected primary-source readings, not full-paper independent reviews or borrowed ancestral reading credits.

[TP] Fallat, Lauritzen, Sadeghi, Uhler, Wermuth and Zwiernik, Total positivity in Markov structures, accessed arXiv:1510.01290v2: https://arxiv.org/pdf/1510.01290 . [EF] Lauritzen, Uhler and Zwiernik, Total positivity in exponential families with application to binary variables, accessed arXiv:1905.00516v3, Proposition 3.6: https://arxiv.org/pdf/1905.00516 . The version-specific 2019 author upload is https://www.researchgate.net/publication/332832393_Total_positivity_in_structured_binary_distributions .

[S] A. D. Sokal, Ann. Inst. H. Poincare A 37 (1982), 317–398, Section 5, p.374: https://www.numdam.org/article/AIHPA_1982__37_4_317_0.pdf . [FGF] Lodhia, Sheffield, Sun and Watson, Fractional Gaussian fields: a survey, accessed arXiv:1407.5598v2: https://arxiv.org/pdf/1407.5598 . [FK] Chen, Kim and Song, Stability of Dirichlet heat kernel estimates for non-local operators under Feynman–Kac perturbation, Trans. AMS 367 (2015), 5237–5270: https://rsong.web.illinois.edu/pages/phkds.pdf . The additional stable-generator check is Chen–Kim–Song, Heat kernel estimates for the Dirichlet fractional Laplacian, JEMS 12 (2010), 1307–1329: https://ems.press/content/serial-article-files/31744 .

The finite diagnostics were checked by exact integer spin sums and rational matrix algebra in memory; their sufficient reproducible formulas are displayed in Sections 4–5. Preliminary unsuccessful zero-field graph searches are not evidence of a general theorem and are not proof inputs. No simulation or approximate numerical sign is used in a conclusion. The new finite criterion, finite Schur application and nonlocal comparison are self-contained within their explicit adopted semigroup/Dirichlet-form background. They do not provide a critical fixed-profile CM violation, a continuum operator identification, local mean screening, positive Binder amplitude, pure-power all-real-mesh convergence, full Schwartz moments or conformal covariance.

Author freeze: 2026-10-08 19:08:29 UTC. The proposed path is P332 work/positive-potential-resolvents-and-markov-boundary.md, with review-positive-potential-resolvents-and-markov-boundary.md for its later complete nonauthor review. At this freeze the new manuscript exists in memory only. No new immutable object, repository path, tree, commit, ref or Forum post is claimed. Any later preservation or publication requires a separately recorded actual act. The original problem remains open. This final paragraph records the original author freeze and its then-current source/execution scope. The exact raw was subsequently saved as 76ae94e5d2cc2ef6c5aee4f8f9e5e2adbaee161e and fully read back at 2026-10-08 19:11:44 UTC. Its separately actual complete raw-review prefix is 4d42127eaff850d5923a94bdd09a4ac3004935f7, 36764 B /217 literal LF, SHA-256 635a329ab82f1b393a294324c3a63f215e93b1269b99882715ee02723c5e1859, read back at 2026-10-08 19:31:05 UTC. Canonical binding and repository path/tree/commit/ref publication are distinct later operations. No later theorem is inserted as a premise of the frozen proof.
