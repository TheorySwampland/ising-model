# Cubic prediction needs integrable spatial control, not a Hilbert--Schmidt covariance

Research date: 2026-10-05. Starting remote main: `99f1af9d199676235019c07b37dfe2d013545fe9`. Original obligation investigated: O3. Only the existing pro unit is writable; the predecessor remains read-only. No complete original obligation is discharged.

This note changes the spatial threshold for the **entire degree-at-most-three prediction sector**, not for the complete posterior. Under the native all-inner-scale condition with any exponent a>0, a small fourth defect for one fixed positive test quantitatively forces every cubic Gaussian-observation predictor of every unchanged fixed smooth source to have small advantage over the best linear predictor. All spatial coefficient tensors, including scale-dependent and concentrating tensors, are included. The bound is uniform on bounded observation-strength intervals. Such scales exist unconditionally in the critical model for every fixed a<3/2; the earlier full-posterior theorem needed the unproved strict upper-growth condition rho>3/2.

The mechanism is special to four-point functions. After smearing one leg, the three equivalent current pairings bound the remaining tensor by a singularity in the diameter of THREE points. Its squared short-distance integral has six relative dimensions and is integrable for a>0. The covariance itself has only three relative dimensions and needs a>3/2 to be square integrable. A Gaussian-noise Gram lower bound converts the tensor estimate into a bound on all cubic predictors. No independent positive critical cubic response is obtained. The full-posterior theorem and the original normalization/conformal gaps retain their previous scope. The [source record](../input/sources/cubic-spatial-threshold.json) distinguishes imported inputs from new deductions.

## 1. An exact finite lemma for the unchanged source

Let sigma be the spins in a finite observed set I of a zero-field pair-ferromagnetic Ising model, with arbitrary unobserved spins retained in its marginal law. Write G=E[sigma sigma^T]. Take a real source u supported in I and observe

\[
 Y=\sqrt{s}\,\sigma+Z,\qquad Z\sim N(0,I),\quad s\ge0,
 \qquad R=I+sG,\quad v=R^{-1}u.
 \tag{1}
\]

The target is **M_u=u^T sigma**, without covariance modification. Its best linear predictor is ell=sqrt(s)(R^{-1}Gu)^T Y. Let P_1 and P_3 be the L2 orthogonal projections of this target onto respectively the linear functions of Y and all real polynomials in Y of total degree at most three. Define

\[
 \Gamma_3(u;s)=\|P_3M_u-P_1M_u\|_2^2.
 \tag{2}
\]

The output has a strictly positive smooth density, so the finite polynomial Gram matrices are nondegenerate. Global inversion makes even degrees orthogonal to the target. Thus (2) is the complete cubic improvement, including all repeated-index cubic monomials, over the optimal linear rule. It is at most the complete nonlinear posterior advantage, but generally strictly smaller.

For every ordered triple i,j,k, including repetitions, covariance orthogonality cancels the Gaussian pair terms and gives

\[
 \boxed{E[(M_u-\ell)Y_iY_jY_k]
     =s^{3/2}\kappa_4(M_v,\sigma_i,\sigma_j,\sigma_k).}
 \tag{3}
\]

Indeed kappa4(M_u,Y_i,Y_j,Y_k)=s^(3/2) kappa4(M_u,sigma_i,sigma_j,sigma_k), while kappa4(Y_l,Y_i,Y_j,Y_k)=s^2 kappa4(sigma_l,sigma_i,sigma_j,sigma_k). Subtracting ell replaces u by u-sR^{-1}Gu=R^{-1}u. The Gaussian noise has no fourth cumulant even at repeated labels. Equation (3) does not assert that the target was changed to M_v: v occurs only in the formula for its cubic correlations.

If A is a symmetric three-index coefficient tensor, the cubic polynomial sum A_ijk Y_iY_jY_k has third Hermite chaos in the independent noise Z equal to sum A_ijk :Z_iZ_jZ_k:. Conditional on sigma, its squared norm is 3! sum A_ijk^2. Lower-degree noise chaoses, centering, and subtraction of any linear Y predictor cannot cancel that component. Consequently

\[
 \operatorname{Var}\left(\sum_{ijk}A_{ijk}Y_iY_jY_k-\hbox{any linear function of }Y\right)
 \ge6\sum_{ijk}A_{ijk}^2.
 \tag{4}
\]

No Gaussianity of sigma is assumed. Orthogonality is in the independent Gaussian noise, then averaged over sigma. Every odd cubic polynomial has this form plus a linear part. The variational characterization of projection, (3), (4), and tensor Cauchy--Schwarz prove

\[
 \boxed{0\le\Gamma_3(u;s)\le
  \frac{s^3}{6}\sum_{i,j,k\in I}
       |\kappa_4(M_{R^{-1}u},\sigma_i,\sigma_j,\sigma_k)|^2.}
 \tag{5}
\]

This finite lemma actually holds for any centered, globally inversion-symmetric sign prior. Ferromagnetism enters the spatial estimates below. No inverse of an infinite covariance operator is used.

The coefficient 6 refers to the sum over **ordered** triples. For an unordered cubic monomial with multiplicities m_i summing to three, the diagonal noise Gram value is product m_i!, and the equivalent contribution on the right of (5) is h_m^2/(product m_i!). This convention covers local cubics as well as three distinct sites.

## 2. A source-smoothed four-point kernel and the three-pair minimum

For finite ferromagnetic Ising models at zero field the current switching identity gives

\[
 0\le-U_4(x,i,j,k)
 \le2\min\{G_{xi}G_{jk},G_{xj}G_{ik},G_{xk}G_{ij}\}.
 \tag{6}
\]

The external input is Aizenman, arXiv:2112.04248v3, Theorem 5.4, equation (5.13), used in each pairing. Coincident labels can also be checked from sigma_x^2=1 and GKS; they are retained. Neither a tree-diagram LOWER bound nor a disputed bond-monotonicity theorem is used. For an arbitrary signed source b put F_i=(G|b|)_i. Summing (6) gives

\[
 |\kappa_4(M_b,\sigma_i,\sigma_j,\sigma_k)|
 \le2\min\{F_iG_{jk},F_jG_{ik},F_kG_{ij}\}.
 \tag{7}
\]

All finite-source identities and inequalities pass through free-box exhaustion at fixed observed set and fixed source. Thus the following analysis uses the specified critical infinite-volume FREE state, not an Ising box whose boundary is the observation cube.

Fix a cube D=[-R,R)^3 with integer R>=1 and take I_N=ND intersect Z^3. Fix a nonzero nonnegative f_0 in C_c^infinity(R^3). Let chi_N=sum_(|z|_infinity<=N) G(0,z) and delta_N(f_0) be the usual fourth defect divided by twice the original variance squared. On an unbounded collection of scales assume, for some **0<a<2** and fixed K_0,

\[
 \boxed{\chi_r/\chi_N\le K_0(r/N)^a
             \quad(1\le r\le N,\ r\hbox{ integer}).}
 \tag{8}
\]

This is an all-inner-scale condition. It is not implied just by a terminal lower bound chi_N>=cN^a. The observation cube and every source shape remain fixed as N varies.

For any source shapes b_N on I_N satisfying sup_N ||b_N||_infinity<=B, define the step tensor on D^3 by

\[
 T_N(x,y,z)=\frac{N^3}{\chi_N^2}
 \kappa_4\left(M_{b_N},\sigma_{\lfloor Nx\rfloor},
                       \sigma_{\lfloor Ny\rfloor},\sigma_{\lfloor Nz\rfloor}\right).
 \tag{9}
\]

The normalizer is exact: it corresponds to one source divided by sqrt(N^3 chi_N) and three point-cell fields multiplied by sqrt(N^3/chi_N).

### The L1 mass is controlled by a single fixed test

Choose a fixed smooth positive envelope f_1>=1 on the observation cube. The fourth-defect norm and bounded translation-cover proof in Sections 1--2 of [the preceding note](defect-norm-spatial-converse.md) imply D(f_1(./N))<=C D(f_0(./N)). Those arguments are used as a mathematical dependency; their Cauchy--Schwarz/Hölder derivation and covering quantifiers have been checked here. In particular the norm is D(|b|)^(1/4), not D(b)^(1/4) for signed b.

By (6), |b_N|<=B f_1(./N), and positivity of the fourth-cumulant kernel,

\[
 \|T_N\|_1\le\frac{B D(f_1(./N))}{N^6\chi_N^2}
             \le C_{D,B,f_0}\delta_N(f_0).
 \tag{10}
\]

The last step uses the source variance upper bound V_N(f_0)<=C N^3 chi_N. It follows by counting displacements, G>=0, and the d>2 sliding-scale susceptibility bound (ADC, arXiv:1912.07973v4, Theorem 5.6, equation (5.24)). No lower bound on delta is substituted into an upper error estimate.

### The singularity is controlled by the largest pair distance

MMS implies q(r)=G(r e_1) is decreasing and G(z)<=q(|z|_infinity). Averaging the lower MMS inequality on a cube of radius comparable to r gives q(r)<=C chi_r/r^3. Condition (8), chi_1>=1, and fixed-radius outer comparison therefore give, including diagonal cells,

\[
 k_N(x,y):=\frac{N^3}{\chi_N}G(\lfloor Nx\rfloor-\lfloor Ny\rfloor)
 \le C_{D,a,K_0}(|x-y|_\infty+N^{-1})^{a-3}.
 \tag{11}
\]

For displacements between N and 2RN, fixed-factor susceptibility comparison supplies the same bound after changing its fixed constant. For cell points whose lattice displacement is zero, the bound follows from chi_N>=N^a/K_0 and G(0)=1. Cell geometry only changes constants.

Also (G|b_N|)_i<=C B chi_N, uniformly for i in I_N. Equations (7), (9), (11) yield, with d(x,y,z)=max(|x-y|_infinity,|x-z|_infinity,|y-z|_infinity),

\[
 \boxed{|T_N(x,y,z)|\le C_{D,B,a,K_0}
                   (d(x,y,z)+N^{-1})^{a-3}.}
 \tag{12}
\]

In particular a collision of only TWO points, with the third separated, does not produce this upper-bound singularity: use a pairing involving the separated point. This is the gain lost by squaring only one fixed pairing in (6).

For fixed x, the set d(x,y,z)<=r has six-dimensional volume O(r^6). Dyadic shells and (12) prove

\[
 \int_{D^3\cap\{d\le\varepsilon\}}|T_N|^2
          \le C\varepsilon^{2a},\qquad a>0,
 \tag{13}
\]

uniformly in N, including every repeated-label cell. For the complement, use one factor of (12) and the L1 mass (10):

\[
 \int_{\{d>\varepsilon\}}|T_N|^2
       \le C\varepsilon^{a-3}\delta_N(f_0).
 \tag{14}
\]

Since 0<=delta_N(f_0)<=1, balance (13) and (14) at epsilon=delta_N(f_0)^(1/(a+3)), reducing the fixed maximum epsilon if necessary. If delta=0, (10) gives T_N=0 directly. Thus

\[
 \boxed{\|T_N\|_2^2
        \le C_{D,B,f_0,a,K_0}\delta_N(f_0)^{\,2a/(a+3)}.}
 \tag{15}
\]

This quantitative tensor bound needs **a>0**, not a>3/2. It does not prove a Hilbert--Schmidt bound on k_N itself. At a=3/2 a covariance of the form |x-y|^(-3/2) has a logarithmically divergent squared diagonal integral; the bound (12) instead has an integrable squared triple-diameter singularity with exponent 2a=3 in (13). This is an integrability comparison, not an assertion that this covariance is the actual Ising limit.

## 3. Uniform boundedness of the source appearing in the finite lemma

To apply (15) to the ORIGINAL fixed target f, rather than a source modified by its covariance, take s=alpha/chi_N, 0<=alpha<=T, and let

\[
 b_{N,\alpha}=[I+(\alpha/\chi_N)G_{I_N}]^{-1}f(./N).
 \tag{16}
\]

The inverse need not be entrywise positive, so |b| cannot be bounded by f by an order argument. Instead there is a uniform bound

\[
 \boxed{\sup_{N,\,0\le\alpha\le T}\|b_{N,\alpha}\|_\infty
                   \le C_{D,a,K_0,T,f}.}
 \tag{17}
\]

Here is an elementary resolvent bootstrap that works even below the covariance square-integrability threshold. Identify lattice vectors with their step functions on D and let K_N have kernel k_N. It acts on step functions as G_(I_N)/chi_N, is self-adjoint and PSD, and has uniformly bounded L-infinity row norm by (11). Hence its resolvent has L2 norm at most one.

Extend functions by zero. The kernel in (11) is dominated on D-D by g(z)=C|z|_infinity^(a-3)1_(|z|<=4R). Choose an integer m with ma>3/2 and p=2m/(2m-1). Then p(3-a)<3, so g is in L^p. Iterated Young convolution gives ||g^{*m}||_2<=||g||_p^m. Since K_N is pointwise dominated by convolution with g,

\[
 \|K_N^m\|_{2\to\infty}\le\|g^{*m}\|_2\le C_{D,a,K_0,m}.
 \tag{18}
\]

The exact identity

\[
 (I+\alpha K_N)^{-1}f_N
 =\sum_{j=0}^{m-1}(-\alpha K_N)^j f_N
   +(-\alpha)^m K_N^m(I+\alpha K_N)^{-1}f_N
 \tag{19}
\]

now proves (17): bound the finite sum in L-infinity using the row norm and bound the remainder using (18) and the L2 resolvent bound. No convergent Neumann series, small alpha, covariance inverse cone or Hilbert--Schmidt covariance premise is used. Constants may grow with T and as a tends to zero.

## 4. The all-cubic-sector theorem on the actual lattice

For fixed real f in C_c^infinity(D), keep the unchanged normalized target

\[
 X_N(f)=\frac{M_{f(./N)}}{\sqrt{N^3\chi_N}}.
\]

Let Gamma_(3,N)(f,alpha) be (2) for this target and all Gaussian observations on I_N at s=alpha/chi_N. The polynomial coefficients may depend on the model, N, alpha and every spatial index. No bound on their size, smoothness, rank or concentration is imposed. They are coefficients of actual degree-at-most-three polynomials, not arbitrary output-dependent coefficients disguised as cubics.

The step-cell normalization in (9) gives exactly

\[
 \frac{s^3}{6}\sum_{i,j,k}
 \left|\kappa_4\left(\frac{M_{b_{N,\alpha}}}{\sqrt{N^3\chi_N}},
                          \sigma_i,\sigma_j,\sigma_k\right)\right|^2
 =\frac{\alpha^3}{6}\|T_{N,\alpha}\|_2^2.
 \tag{20}
\]

Combining (5), (15), and (17) proves the main result:

\[
 \boxed{\Gamma_{3,N}(f,\alpha)
       \le C_{D,f,f_0,a,K_0,T}\,\alpha^3
                    \delta_N(f_0)^{\,2a/(a+3)},
           \qquad 0\le\alpha\le T.}
 \tag{21}
\]

All sufficiently large scales satisfying (8) are covered. The estimate does not assume a covariance limit, a Gaussian field branch, a fixed power normalization, or delta_N tending to zero. It implies a quantitative cubic converse on this class: for fixed positive alpha and budgets, Gamma_(3,N)>=epsilon forces delta_N(f_0)>=(epsilon/(C alpha^3))^((a+3)/(2a)). A positive liminf cubic response therefore forces a positive liminf original defect. No positive lower bound for Gamma_(3,N) is proved here.

Crucially Gamma_3 is BELOW the complete nonlinear advantage. An upper bound on Gamma_3 does NOT bound arbitrary posterior functions. The earlier full-posterior converse in [defect-norm-spatial-converse.md](defect-norm-spatial-converse.md) still needs its a>3/2 spatial premise. The present result includes every spatial cubic tensor, and so addresses the mesoscopically concentrating degree-three witness in the tree-chain calibration; it does not discard the remaining higher-degree information.

## 5. These spatially controlled scales exist without a strict 3/2 growth assumption

For the actual critical free state let rho=limsup_n log chi_n/log n. Infrared gives rho<=2. Critical bubble divergence and MMS give rho>=3/2: if rho<3/2, then chi_n<=n^(3/2-epsilon) eventually for some epsilon>0; q(n)<=C chi_n/n^3 and G(z)<=q(|z|_infinity) would make sum_z G(z)^2 finite, contradicting Duminil-Copin--Panis, arXiv:2404.05700v2, Theorem 1.8. This reproduces the already used nonstrict conclusion; it does not upgrade it to rho>3/2.

Fix ANY a in (0,3/2) and b>2. Then sup_n chi_n/n^a=infinity. The previous two-power selector, reconstructed here, yields an unbounded sequence satisfying (8) with K_0=1. For each integer j choose a reference T_j with chi_(T_j)/T_j^a greater than 4[j+max_(n<=j)chi_n/n^a]. Maximize over ALL positive integers n

\[
 \frac{\chi_n}{n^a+T_j^{a-b}n^b}.
 \tag{22}
\]

The infrared upper bound makes this tend to zero at infinity, so a maximum exists. Its value at T_j exceeds 2[j+max_(n<=j)chi_n/n^a], whereas its value for n<=j is at most that maximum; hence any maximizing N_j is greater than j. If z=(N_j/T_j)^(b-a), maximality gives

\[
 \frac{\chi_r}{\chi_{N_j}}
 \le\frac{(r/N_j)^a+z(r/N_j)^b}{1+z}
 \le(r/N_j)^a\quad(r\le N_j).
 \tag{23}
\]

Thus (21) holds on an **unconditionally existing selected sequence** for any fixed a<3/2, including when rho=3/2. The estimate exponent 2a/(a+3) can be chosen arbitrarily close to 2/3 from below. A simple fixed choice a=1 gives an exponent 1/2. The constants and selected sequence depend on a; no uniform a-up-to-3/2 limit or all-scale assertion is made.

This closes the threshold obstruction for CUBIC prediction on a selectable native spatial class. It neither supplies a positive cubic response on those scales nor removes the strict threshold for complete posterior sufficiency. The selected susceptibility ratios and the proof's normalizer are actual infinite-state quantities; no fitted critical exponent or numerical evaluation of beta_c is used.

## 6. Scope guards and verification

The noise in (4) is essential. Without it, a single Ising sign has Y^3=Y and the cubic residual Gram matrix is zero. With nonzero Gaussian noise the same one-spin model has posterior mean tanh(sqrt(s)Y), which is not cubic; its nonzero fifth Taylor coefficient prevents identifying the full posterior advantage with Gamma_3.

The three-pair minimum is special to U4 and must not be extended to all cumulants without proof. For two correlated signs A,B with E AB=t, exact cumulant expansion gives

\[
 \kappa_6(A,A,A,B,B,B)=4t+12t^3.
 \tag{24}
\]

The all-cross pairing product is t^3, so there is no universal constant multiplying the minimum of all three-pair products that controls (24) as t decreases to zero. This prevents upgrading (21) to degree five by a verbatim replacement of four-point by six-point functions. At t=1/4, (24)=19/16, exceeding even 16t^3=1/4. The example is a genuine two-spin ferromagnet; it does not refute the target critical model or a different higher-order argument.

The [standalone checker](../checks/check_cubic_spatial_threshold.py) uses exact finite spin sums and independent Gaussian moment expansions. It verifies the unchanged-source residual, all repeated-label tensor factors, signed smeared minimum bounds, the whole cubic Gram lower bound and its risk consequence. Cube configurations test the full repeated-label contraction algebra without a large polynomial inverse. The single-spin and sixth-order guards, six-dimensional shell count, resolvent Young exponents, and two-power selector algebra are also checked. Infinite-scale conclusions rest on the written proof and named primary inputs, not on these finite tests.

Exploratory searches of deterministic phase-modulus inequalities were made before this route was selected; they supplied neither a certified counterexample nor a proof and are not a dependency or a registered mathematical claim. No independent-agent, proof-assistant, full-history or literature-priority certification is asserted. The next O3 advance must provide a positive native spatial cubic response, a direct physical current-meeting lower bound, or new control of the genuinely higher-degree sector. Optimizing the constant in (21) is not an original-target solution.
