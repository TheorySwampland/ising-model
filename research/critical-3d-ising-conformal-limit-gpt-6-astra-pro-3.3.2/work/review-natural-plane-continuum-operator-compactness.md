# Independent complete review: natural-plane continuum operator compactness

## 1. Reviewed object, independence, and decision

This is the sole complete nonauthor mathematical review by capacity_boundary_research of the frozen NKO manuscript “Natural-plane operator limits with the original Gaussian source.” Its authors/contributors are batch71_recovery, root, and markov_fractional_sources. I did not contribute to its mathematics or source preparation before the author freeze. My earlier authorship of PB and my independent review of CMG are separate activities. Neither an author’s source audit nor an author’s final identity check counts as this review.

The reviewed object is the actual immutable Git blob **289a30a9b01987abd15db3f4216cf16065d5cbc7**, in TheorySwampland/ising-model: **34,687 UTF-8 bytes, 373 literal LF, zero CR, terminal LF**, SHA-256 **bcb636849fb395d3489efc8fc4e0c82a453946c44a49a322d6b4799a6bb2dfac**. I freshly fetched its complete body and recomputed both hashes and its byte/line counts at **2026-10-08 19:44:34 UTC**. I then read all lines 1–373 through three consecutive complete ranges, finishing that reading at 19:44:39 UTC. I checked all 27 complete displayed blocks, their unique ordered tags NKO1–NKO27, all unnumbered arguments, and the scope/source statements. The final display inventory was checked again at 19:50:34 UTC.

**Decision: PASS for the exact assertions and scope of this immutable raw. Required mathematical corrections: 0. Required source-text corrections: 0.** Sections 1–5 prove the stated operator/source subsequence result using the already established original-model SQ/SB packet and the old additive gradient. Section 6 identifies the actual occupation law only upon adding defect collapse along that same selected subsequence. Sections 7–8 correctly preserve the square-root range, form-domain, and strong-versus-norm boundaries. This does not solve the original non-Gaussian conformal-limit problem.

The manuscript’s final line reports its own memory-only status at its earlier author freeze, 19:35:55 UTC. That is an explicitly dated historical statement. The later raw creation/readback times 19:40:01/19:40:08 were supplied by the parent; my independent evidence begins with the actual full raw fetch above. This review does not silently rewrite that historical line or certify any canonical pathname, tree, commit, ref, or Forum publication. It freezes a review of the raw object. A later canonical binding, if requested, is a separate exact comparison and does not create an additional independent reviewer.

## 2. Complete display and argument coverage

The following map identifies all 27 displays by their tag lines in the actual 373-LF raw. “Pass” includes the intervening and surrounding unnumbered proof, assumptions, and limits, not merely the displayed identity.

| Raw tag line | Display | Principal check | Result |
|---:|---|---|---|
| 16 | NKO1 | Original free critical nearest-neighbor state, Gaussian source, variance and Binder-defect normalization | Pass |
| 29 | NKO2 | Exact paid SQ-scale packet, including on-site envelope and source calibration | Pass |
| 37 | NKO3 | Old additive gradient, positive quadratic spectral input, diagonal reflections and critical endpoint | Pass |
| 46 | NKO4 | Full-space normalization and genuine multilinear interpolation | Pass |
| 56 | NKO5 | Punctured local compactness and trace of the same limiting kernel | Pass |
| 66 | NKO6 | Lattice near-origin sums in dimensions 2 and 3, including the zero term | Pass |
| 80 | NKO7 | Original Gaussian convolution, local source convergence and scalar variance normalization | Pass |
| 91 | NKO8 | Natural-plane norm calibration and actual Gaussian site weights | Pass |
| 104 | NKO9 | Isometric cell realization and all factors of R | Pass |
| 116 | NKO10 | Near-diagonal one-half-power Schur budget and Gaussian tails | Pass |
| 133 | NKO11 | Cutoff Hilbert–Schmidt convergence, full norm convergence, positive nonzero normalization | Pass |
| 151 | NKO12 | Exact source-vector formula and strong L² convergence | Pass |
| 163 | NKO13 | Original-spin rank-one covariance domination and its actual range implication | Pass |
| 174 | NKO14 | Sampled C_b multiplication converges strongly, without an unjustified uniform-norm claim | Pass |
| 184 | NKO15 | Genuine site-diagonal bulk-to-plane map and preserved source vector | Pass |
| 197 | NKO16 | Bounded Schur/push-through identity for the actual observation experiment | Pass |
| 211 | NKO17 | Compact sandwiches turn the relevant strong multiplier limits into norm limits | Pass |
| 221 | NKO18 | Fixed-profile resolvent/source convergence on one selected kernel subsequence | Pass |
| 234 | NKO19 | Updated covariance norm limit without applying K inverse to h | Pass |
| 247 | NKO20 | Actual original-law occupation measure and the explicit defect-collapse premise | Pass |
| 258 | NKO21 | Square-root range, minimal preimage and zero-atom coefficient | Pass |
| 271 | NKO22 | Correct order of fixed-noise and strong-noise limits, exponential mixture and moments | Pass |
| 281 | NKO23 | Polarized first/second moment kernels and absence of a diagonal contact term | Pass |
| 293 | NKO24 | Dense closed inverse form on the support subspace only | Pass |
| 302 | NKO25 | Well-defined variational formula and minimizer within that form domain | Pass |
| 323 | NKO26 | Analytical positive-kernel strong-but-not-norm oscillation comparison | Pass |
| 331 | NKO27 | Limited strong-convergence statement using exact plane convolution and moving tests | Pass |

All 27 tags occur once and in the stated order. No unnumbered assumption is promoted to a proved conclusion below. I treat the repository units equally: the relevant issues are each result’s model, hypotheses, proof and actual source, not its unit number or prior review label.

## 3. Original model and the paid additive gradient: NKO1–NKO3

The model remains the zero-field infinite-volume free nearest-neighbor critical Ising state on Z³. The source remains w_R(x)=exp(−|x|²/(2R²)); F_R=G*w_R, lambda_R=F_R(0), and V_R=E X_R² are computed with that actual source and state. Nothing in the proof replaces the full Gaussian by a compact source, imposes a new boundary condition, changes to a deleted-domain covariance, or resets a signed conditional field to free. Although the source is defined for real R, the uniform assertions use the established integer SQ radii R_j=floor(n_j/16) and can discard an initial finite tail. They do not fill the gaps of a sparse sequence or prove all-real-mesh convergence.

For NKO2 I freshly checked SQ through line 168 and SB through line 130 against the exact immutable identities listed later. The packet used here consists of lambda_R at least a fixed multiple of R^(3/2), V_R comparable to R³ lambda_R, lambda_R w_R(x) ≤ F_R(x) ≤ lambda_R, and the global two-point envelope including G(0). These are properties of the restored translation-invariant original state on the chosen SQ scales. Their use does not assert the same packet uniformly on punctured or arbitrary finite domains. The later SQ contact theorem and SB cubic proof are not extra ingredients of the operator compactness argument. The already published ancestry of the SQ theorem is an adopted explicitly identified theorem, not a fresh complete external proof audit by this reviewer.

I independently reconstructed the gradient argument from the fully read R0 proof and checked its operative reflection/spectral statements against the selected official ADC v4 primary sections. This reconstruction is an audit of the manuscript’s old-source input, not a new lemma contributed to its frozen text. Choose a dominant coordinate and, after coordinate reflections/permutations, write x=(n,b), n=|x|_infinity≥2. Let q(j)=G(j e_1), v_j=G(j,b), and w_j=q(j)+v_j. The positive spectral sequence is w_j: it is the transverse quadratic form associated with (delta_0+delta_b)/sqrt(2). The proof does not assign a positive spectral measure to v_j alone. If b=0, the vector is sqrt(2) delta_0 and w_j=2q(j), so the colliding-point normalization is still correct.

The primary spectral statement is initially below beta_c. The required fixed-point free-state inequalities pass to beta_c because the suprema over beta<beta_c and finite free volumes commute. For every fixed finite volume its spin correlation is continuous up to beta_c, and the relevant ferromagnetic correlations are monotone in beta and volume. Thus the endpoint is the critical free correlation. This does not require critical uniqueness, a critical mass gap, or convergence of an entire family of spectral measures. For the finite collection of points in each inequality, taking the monotone limit is enough.

For j≥1 and m=floor(j/2), the elementary bound
e^(−js)(1−e^(−s)) ≤ (2/j)e^(−ms)
follows from 1−e^(−s)≤s and the maximum of s e^(−(j−m)s). Positivity of the quadratic spectral measure therefore bounds w_j−w_(j+1) by (2/j)w_m. Coordinate monotonicity makes both q and v nonincreasing for nonnegative axial coordinate, so
0 ≤ v_j−v_(j+1) ≤ w_j−w_(j+1) ≤ (4/j)q(floor(j/2)),
using v_m≤q(m). The mass used here is the actual positive quadratic mass; no unrelated general-transverse mass estimate is imported from an unread appendix.

It remains necessary to pay transverse neighbors, not merely an axial derivative. If the i-th transverse coordinate is k in [−n,n], the lattice reflection plane y_1+y_i=n+k maps x−e_1 to x+e_i; the plane y_1−y_i=n−k maps x+e_i to x+e_1. Their offsets are nonnegative, and the origin is on the appropriate reflection side. The resulting reflection inequalities sandwich G(x+e_i) between G(x−e_1) and G(x+e_1). The analogous planes handle x−e_i. Zero offsets are equality cases by the corresponding symmetry. This verifies both signs, tied dominant coordinates, negative transverse coordinates, and boundary offsets rather than presuming a radial monotonicity statement.

Adding the axial estimates at j=n−1 and n and comparing their floors yields exactly the manuscript’s old constant:
8/(n−1) q(floor((n−1)/2)) ≤ 16/n q(floor(n/4)).
This also covers n=2; the floor can be zero and q(0)=1. The resulting additive estimate is NKO3. Neither the printed relative quotient in ADC (5.45) nor the accompanying logarithmic remark is used. No multiplicative log-Lipschitz property, differentiation of a logarithm, or fresh pointwise power law is obtained from this audit.

## 4. Full-space kernel and the actual Gaussian potential: NKO4–NKO7

The scaling kappa_R(z/R)=R³ G(z)/lambda_R and multilinear extension retain the actual on-site value. On a compact set separated from zero, NKO2 bounds the values uniformly. NKO3 combined with the same axial envelope bounds a normalized one-edge increment by C_epsilon/R. The derivative of a multilinear interpolant is R times a convex combination of such increments, which pays equi-Lipschitz bounds on each slightly enlarged punctured compact set. For sufficiently large R all its lattice vertices have n≥2. A finite initial tail can be removed. Arzela–Ascoli on a countable punctured exhaustion produces one subsequence with locally uniform convergence on R³ minus {0}.

The resulting kappa is even, nonnegative and locally Lipschitz away from zero, with envelope C max(1,|x|_infinity^(−3/2)). The plane kernel kappa_P(y)=kappa(0,y) is the restriction of this very same off-origin continuous function. It is not assigned by restricting a merely weak three-dimensional distribution. No global uniqueness of kappa, rotational invariance, dilation homogeneity, or prescribed critical exponent is concluded.

For the near-origin budget in dimension d=2 or 3, lattice shells at radius m have O((m+1)^(d−1)) sites. Within a small physical ball the normalized summand is bounded by C R^(3/2)(m+1)^(−3/2). Summing shells and multiplying by R^(−d) gives C(epsilon+R^(−1))^(d−3/2), as in NKO6. The m=0 shell is included. It contributes at most O(R^(−3/2)) in dimension 3 and O(R^(−1/2)) on the plane. These terms are why a discarded diagonal cannot silently reappear as a contact mass. Bounds for a cell enlargement change only constants and the additive R^(−1).

At lattice output points, the normalized potential is the exact Riemann convolution
b_R(x)=R^(−3) sum_y kappa_R(y/R) w(x−y/R).
For x in a fixed compact set, split into a small neighborhood of zero, a fixed annulus, and a distant tail. The first part is uniformly small by the d=3 budget. On the annulus, locally uniform kernel convergence and ordinary Riemann sums apply uniformly in the compact output variable. In the tail kappa_R is uniformly bounded and the shifted full Gaussian has a uniformly summable tail. This proves local uniform convergence to b(x)=integral kappa(y)w(x−y)dy and keeps the whole original source.

The exact source inequalities pass to w≤b≤1 and b(0)=1. In particular b is positive and kappa is not the zero kernel. Summing w_R F_R in the same scaled form, with the Gaussian tail controlled by b_R≤1, gives v_R=V_R/(R³ lambda_R)→v=integral w b, with 0<v<infinity. The lower source estimate can be checked from the evenness/cosh identity in SB; its upper estimate uses the positive-definite convolution and the positive Gaussian Fourier series. No stronger radial order of the two-point function is implicitly required. These scalar/source limits use the one kappa subsequence already selected.

## 5. Natural-plane operator norm: NKO8–NKO11

The natural plane weight is a(y)=exp(−|y|²/2), sampled as a_R(i)=a(i/R), and lambda_(G,R) is the operator norm of sqrt(a_R) G_P sqrt(a_R). Its calibration lambda_(G,R) comparable to lambda_R/R is paid on the SQ radii. The upper bound follows from the Gaussian Schur packet. For the lower bound, take a normalized constant vector on a square with side cR on the plane. It has order R² points, its Gaussian weights are bounded below, and pair separations are within a fixed fraction of the SQ radius n_j. The original correlation comparison supplies G(i−j) at least a fixed multiple of q(n_j), while the SQ scale relation calibrates lambda_R to R³q(n_j). The Rayleigh quotient is therefore at least c lambda_R/R. This argument supplies the positive lower normalization independently of any unproved assertion that an arbitrary full-space nonzero kernel has nonzero trace on the plane.

The cell C_(R,i)=i/R+[−1/(2R),1/(2R))² has area R^(−2), and J_R xi=R xi_i on that cell is an isometry from l²(Z²). Its image is the cell-constant subspace; all embedded lattice operators are zero on its orthogonal complement. An embedded matrix A has cell kernel R² A_ij. Applying this to (R/lambda_R)sqrt(a_R)G_Psqrt(a_R) gives precisely the kernel in NKO9, with kappa_R evaluated at (0,(i−j)/R). Thus T_R=J_R[(R/lambda_R)sqrt(a_R)G_Psqrt(a_R)]J_R*, theta_R=||T_R||=R lambda_(G,R)/lambda_R, and the normalized embedded K_R equals T_R/theta_R. All scaling factors agree.

The near-diagonal cutoff is an operator-norm, rather than pointwise, issue. Row and column sums of the kernel over |x−y|≤epsilon are bounded by the plane version of NKO6, allowing the diameter of one or two cells. Symmetric Schur then gives O((epsilon+R^(−1))^(1/2)). The raw on-site term obeys that same bound. The singular limiting plane kernel has the parallel O(epsilon^(1/2)) bound. This is the dimension-2 integrability margin: 2−3/2=1/2.

For completeness I also checked the tail Schur estimate rather than inferring it from a picture of a Gaussian. Uniformly in the center i, the scaled sum of exp(−|j/R|²/8) times kappa_R(0,(i−j)/R) is bounded. For separations up to unit physical radius, the plane shell budget pays the possible singularity; outside that ball the kernel envelope is bounded and the Gaussian sum is uniformly finite. If either output/input lies outside a large fixed box, a fixed portion of the corresponding square-root Gaussian supplies exp(−cL²), leaving a wider Gaussian for this uniform convolution estimate. The row and column bounds both survive. Cell centers differ from physical points by O(R^(−1)), which changes constants. Hence ||T_R−1_box T_R 1_box||≤C exp(−cL²), with the same limit estimate.

After removing an epsilon-neighborhood of the diagonal and restricting both variables to a box, the kernels are bounded on a finite-measure set and converge uniformly, by the off-origin local uniform convergence already paid in three dimensions. This implies Hilbert–Schmidt convergence of the cutoffs. Taking R to infinity at fixed cutoffs, then epsilon to zero and L to infinity, proves T_R→T in operator norm. The operator with kernel sqrt(a(x)) kappa_P(x−y) sqrt(a(y)) is precisely that limit. It is compact as a norm limit of cutoff Hilbert–Schmidt operators, positive and self-adjoint as a norm limit of the original covariance operators.

Norm convergence implies theta_R→theta=||T||, and the independent calibration above places theta strictly between zero and infinity. Division is therefore legitimate, giving K_R→K=T/theta in norm and ||K||=1. Positivity here means the operator quadratic form as well as the stated nonnegative kernel, both correctly inherited. The proof never asserts that the uncut plane kernel is Hilbert–Schmidt: the square of the available |x−y|^(−3/2) envelope is not locally integrable on a two-dimensional diagonal.

## 6. Preserved source vector and the square-root range: NKO12–NKO13

The discrete vector h_R^P(i)=sqrt(q_(G,R)(i))F_R(0,i)/sqrt(V_R) is the covariance of the original normalized target with the actual weighted plane spin. Its common-space image has the exact coefficient
R lambda_R/sqrt(lambda_(G,R)V_R)=(theta_R v_R)^(−1/2).
Indeed theta_R v_R=lambda_(G,R)V_R/(R² lambda_R²). This verifies the powers in NKO12 and rules out an accidental extra plane-cell factor. Local source convergence, convergence of theta_R and v_R, and the uniform Gaussian L² tail prove strong convergence to h=sqrt(a)b(0,.)/sqrt(theta v). Its pointwise bounds a^(3/2)/sqrt(theta v)≤h≤sqrt(a)/sqrt(theta v) follow from the original lower/upper source bounds. Thus h is continuous and strictly positive everywhere.

For finite plane coefficients xi, spin Cauchy–Schwarz gives |<h_R^P,xi>|²≤<xi,K_R^P xi>. The bounded discrete operator extends this inequality by density. For any common-space f, apply it to J_R*f; the embedding is zero on the orthogonal cell complement. Strong convergence of the source and norm convergence of the covariance then give |<h,f>|²≤<f,Kf>. In particular ||h||≤1; likewise each embedded prelimit source has norm at most one because ||K_R||=1.

Strict positivity of the function h does not by itself prove injectivity of K. The rank-one operator inequality h tensor h≤K implies h is perpendicular to ker K and belongs to Ran K^(1/2), with a norm bound on its minimal square-root preimage. It does not imply h belongs to Ran K, permit K^(−1)h, or identify the support subspace with the whole L² plane. The frozen manuscript retains this distinction through its spectral, form and variational arguments. No proposed later faithfulness argument is an input here.

## 7. Actual multiplication channels and their limits: NKO14–NKO19

For each fixed nonnegative g in C_b(R²), the sampled g_R is pointwise convergent to g because its cell center tends to the output point. The uniform bound ||g_R||_infinity≤||g||_infinity permits dominated convergence against the square of any L² vector. This proves strong convergence of both M_(g_R) and M_(sqrt(g_R)). It does not require or imply ||g_R−g||_infinity→0 on the unbounded plane: continuity need not be uniform. Multiplication by g_R also commutes with the cell projection because it is constant on each cell. These facts correctly connect the common-space operator formula to the original discrete sampled diagonal.

I checked NKO15 against NPM’s actual original bulk representation. With q_b=w_R/lambda_R and K_b=sqrt(q_b)Gsqrt(q_b), its unit vector is v_NPM=K_b^(1/2)u/sqrt(V_R), where u_i=sqrt(lambda_R w_R(i)). Consequently K_b^(1/2)v_NPM=sqrt(q_b)F_R/sqrt(V_R). The restriction map P is a bounded coordinate restriction between the two discrete l² spaces. On the plane q_(G,R)/q_b=lambda_R/lambda_(G,R), a finite constant at each R, comparable to R. Therefore U_R=diag_P sqrt(q_(G,R)/q_b) P K_b^(1/2) is bounded at each fixed R, and direct multiplication gives
U_R U_R*=K_R^P, U_R v_NPM=h_R^P, and A_NPM(g)=U_R* diag(g(i/R)) U_R.
No uniform bound on the displayed diagonal ratio alone is needed to prove these identities, and the covariance identity itself bounds ||U_R||.

This is a genuine site-diagonal precision model. The exact linear observations are Y_i=sqrt(q_(G,R)(i)g(i/R)) sigma_i+N_i with independent standard Gaussian noises. The bounded identity
(I+U*DU)^(−1)=I−U*sqrt(D)(I+sqrt(D)UU*sqrt(D))^(−1)sqrt(D)U
gives NKO16 and preserves the original target. It is also the normalized optimal residual after projection onto the closed linear span of those observations. For the countable family one first completes finite coefficient sums; its covariance I+sqrt(D)K_R^P sqrt(D) is bounded and at least I. The Gaussian noise realization need not itself lie in l². The manuscript correctly avoids equating this linear residual with a nonlinear conditional residual, a physically deleted-domain covariance, or an arbitrary block compression of bulk linear fields.

The compact-sandwich step is essential. If L_n→L strongly, sup ||L_n||<infinity, and C is compact, approximate C in norm by a finite-rank operator to obtain ||(L_n−L)C||→0. For C(L_n−L), use the corresponding strong convergence of adjoints. Here all sampled and limiting multipliers are self-adjoint, so both sides are available. Apply this to K, and separate the already norm-small K_R−K term, to prove convergence of sqrt(g_R)K_R sqrt(g_R). For the second pencil, norm convergence of positive K_R implies norm convergence of their square roots by continuous functional calculus, including on a possible nullspace; K^(1/2) is compact. The same sandwich argument pays K_R^(1/2)g_R K_R^(1/2)→K^(1/2)gK^(1/2) in norm. No simultaneous diagonalization for different spatial profiles is invoked.

The source factors sqrt(g_R) h_R converge strongly by the multiplier result and h_R→h. The positive operators B_R(g) and B(g) have contraction resolvents (I+B)^(−1), and the exact resolvent subtraction identity bounds their difference in norm by ||B_R−B||. Together these facts prove NKO18. The subsequence was already fixed by kappa and works for every fixed nonnegative continuous bounded profile, and hence every fixed finite nonnegative combination of fixed profiles. This is a universal fixed-test conclusion on that subsequence, without a test-dependent selector; it is not uniform convergence for arbitrarily moving R-dependent profiles.

Multiplication of the norm-convergent factors proves the updated covariance limit NKO19. Its two expressions agree by the same bounded push-through identity. The expression K^(1/2)(I+K^(1/2)M_gK^(1/2))^(−1)K^(1/2) is defined on the whole ambient Hilbert space and vanishes on ker K. The equivalent K−Ksqrt(g)(I+sqrt(g)Ksqrt(g))^(−1)sqrt(g)K uses no unbounded inverse. Thus the passage remains valid if K is noninjective or K^(−1)h does not exist.

## 8. Actual occupation law, defect collapse and the zero atom: NKO20–NKO23

NKO20 uses NPM’s original ordered endpoint law proportional to w_R(a)w_R(b)G(a−b)/V_R, one current with those sources, and an independent vacuum current. The marked set is the complete component of their union. The measure sums a_R(i)/lambda_(G,R) on its actual plane intersection. It is not the component of only one color, a newly chosen law of endpoints, or a source conditioned to be away from a geometric set. NPM provides unconditional tightness in the narrow space of finite positive measures. Its approximation of the actual fixed-profile Laplace transform by the linear residual H_R(g) additionally assumes delta_R→0 on the same SQ branch, using its stated VW cubic endpoint. The present review adopts that identified published NPM result; it does not treat the two displayed claims as unconditional together.

Sections 1–5 do not assume defect collapse. For Section 6, if the already selected kappa subsequence also has delta_R→0, tightness yields measure subsubsequences, and NKO18–NKO20 give each the same Laplace functional H_kappa on fixed nonnegative C_b tests. Nonnegative finite combinations of a countable determining compact continuous family identify the joint Laplace transforms and hence the measure law. NPM’s total-mass and spatial-tail control supplies tightness as finite measures, not merely vague compactness. Every subsequential law therefore agrees, and the standard subsequence contradiction proves convergence along the entire selected kappa subsequence. This conclusion does not select kappa uniquely, compare different SQ branches, identify the spin field, or turn this conditional law into a contradiction.

Here is the full spectral check underlying NKO21. The rank-one inequality first gives <h,f>=0 for f in ker K. On H_0=(ker K) perpendicular, compact positive K has an orthonormal eigenbasis with positive eigenvalues lambda_j≤1. Let h_j=<h,e_j> and take f_N=sum_(j≤N)h_j/lambda_j e_j. The inequality gives S_N²≤S_N, where S_N=sum_(j≤N)|h_j|²/lambda_j. Thus S_N≤1. The coefficients s_j=h_j/sqrt(lambda_j) define s in H_0, with ||s||²≤1 and h=K^(1/2)s. This is the unique minimal square-root preimage, since adding a nullspace vector can only increase its norm. It proves exactly the stated finite-energy meaning of K^(−1/2)h, not membership in the domain of K^(−1).

For constant potential t, substitute the spectral decomposition into the bounded NKO18 identity. The result is
H_kappa(t)=1−sum_j |s_j|² t lambda_j/(1+t lambda_j)
=p_0+sum_j |s_j|²/(1+t lambda_j),
where p_0=1−||s||². The weights sum to one after adding p_0. For every fixed t the scale limit has already been taken. Letting t tend to infinity afterward gives P{mu_kappa(1)=0}=p_0, by bounded convergence of exp(−t mu_kappa(1)) and of the summable spectral series. Since a finite positive measure has zero total mass exactly when it is the zero measure, this is the asserted atom at the zero measure.

This also identifies the total mass as an atom at zero mixed with exponential laws of means lambda_j in (0,1]. Hence its k-th moment is k! sum_j |s_j|² lambda_j^k≤k! for k≥1. This establishes all moments of the limiting total mass. It does not assert convergence of all actual prelimit moments: the adopted NPM passage pays mixed moments only through degree three. Nor does norm convergence of K_R and strong convergence of h_R automatically imply convergence of ||K_R^(−1/2)h_R||². The manuscript deliberately does not take t to infinity before the scale limit or interchange these operations.

As a reviewer-only check of this last boundary, the failure is possible even with positive finite-dimensional kernels and strictly positive source coordinates. This is an abstract diagnostic, not a counterexample in the original Ising model and not a premise or repair of NKO. On R² let e=(1,1)/sqrt(2), f=(1,−1)/sqrt(2), K_n=e tensor e+epsilon_n f tensor f with epsilon_n decreasing to zero, and h_n=sqrt(a)e+sqrt(b epsilon_n)f, where a,b>0 and a+b≤1. For sufficiently small epsilon_n, K_n has positive entries and h_n has positive coordinates; K=e tensor e and h=sqrt(a)e also have positive entries/coordinates. The rank-one domination follows from the exact prelimit inverse energy a+b≤1. Nevertheless the prelimit energy is a+b and the limiting square-root energy is a. The corresponding bounded residual is
H_n(t)=1−a t/(1+t)−b t epsilon_n/(1+t epsilon_n).
Thus lim_n lim_(t→infinity) H_n(t)=1−a−b, while lim_(t→infinity) lim_n H_n(t)=1−a. This analytical calculation verifies why the raw’s limit-order restriction is substantive. No computation or Ising enumeration was performed for it.

For NKO23, the norm-convergent Neumann series near zero in a finite cone of bounded nonnegative tests gives a first term −<h,M_g h> and second term <h,M_g K M_g h>. One can cancel paired square roots in the products before polarization, so the square-root notation at zero creates no false analyticity assumption. The total-mass moment bound just proved justifies differentiating the actual limiting Laplace transform. Symmetry of K yields the factor 2 in the mixed second moment kernel. The first and second full moment measures are therefore h(x)² dx and 2h(x)K(x,y)h(y) dx dy.

Both kernels have finite pairings with bounded tests. At the diagonal, the plane |x−y|^(−3/2) singularity is integrable by the dimension-2 budget, and the actual zero-shell mass vanishes. At infinity the source and operator Gaussian factors control the integrals. There is no additional diagonal atom. The raw correctly invokes the already paid NPM low-degree moment passage when comparing these first/second moments with the actual prelimit moments, rather than inferring prelimit uniform integrability from weak convergence alone.

## 9. Inverse form and variational expression: NKO24–NKO25

On H_0=(ker K) perpendicular, D(a)=Ran K^(1/2) consists exactly of f with sum_j |f_j|²/lambda_j<infinity. Finite spectral sums are dense in H_0. The weighted spectral norm proves that a(f)=sum_j |f_j|²/lambda_j is closed, and a(f)≥||f||² because lambda_j≤1. In particular h lies in this form domain and a(h)=1−p_0. If H_0 is a proper subspace, this is a densely defined form there, not a claim of density in all ambient L².

For bounded g≥0, adding integral g|f|² is a bounded nonnegative perturbation on H_0. Multiplication by g need not preserve H_0; the form restriction handles that point. Its inverse on H_0, extended by zero on ker K, is exactly R(g)=K^(1/2)(I+K^(1/2)M_gK^(1/2))^(−1)K^(1/2). This can be verified directly in the square-root parametrization, or by the associated coercive closed form. There is no need to define a full-space densely defined inverse when K has a kernel.

The minimization in NKO25 is therefore well-posed. Its form is coercive, and the linear functional induced by M_g h is bounded. The unique minimizer is R(g)M_g h, with the preceding zero extension automatically taking the correct H_0 component. Completing the form gives the infimum
<h,M_g h>−<M_g h,R(g)M_g h>.
The bounded push-through identity identifies it with <sqrt(g)h,(I+sqrt(g)Ksqrt(g))^(−1)sqrt(g)h>, proving exactly H_kappa(g)=1−inf. Choosing f=h is legitimate because h is in the form domain, and gives the consistency bound inf≤a(h)≤1. At no point is K^(−1)h evaluated.

The raw states the remaining issue accurately. The form is closed and positive; it is not yet proved to be a Dirichlet form, to have a positivity-preserving semigroup, or to be local. Under defect collapse, joint complete monotonicity of the scalar functional on finite cones of continuous nonnegative potentials is supplied by its actual measure-law representation. An infinite-dimensional converse requires a separate proof including nullspace, source and domain matters. A finite SPD matrix criterion cannot be applied to arbitrary spatial block Gram coordinates as if they were the genuine site/continuous multiplication potentials used here. A Markov conclusion would in any event leave locality separate.

## 10. Oscillation and the limited convolution result: NKO26–NKO27

I checked NKO26 as an analytical comparison with precisely its stated scope. For s(x)=exp(−|x|²/4), put c_n=s cos(n x_1) and d_n=s sin(n x_1). The cosine addition identity gives T_n−T_0=alpha(c_n tensor c_n+d_n tensor d_n). By parity c_n and d_n are orthogonal, and their squared norms both tend to ||s||²/2 by the Riemann–Lebesgue lemma. Thus the norm of the difference tends to alpha||s||²/2>0. For every fixed L² test, its product with s is L¹, so c_n and d_n are weakly zero; boundedness of their norms then gives strong operator convergence of each rank-one term to zero.

The kernel 1+alpha cos(n(x_1−y_1)) is nonnegative for 0<alpha≤1 and positive definite, and Gaussian weighting preserves positivity. Bounded kernels obey uniform small near-diagonal Schur estimates and the Gaussian tails have uniform Schur control. These facts are insufficient for norm convergence, as the exact norm computation shows. The oscillations violate the uniform physical derivative bound used in NKO3–NKO5. The raw does not represent this as an Ising construction, a counterexample to its paid norm theorem, or a proof of failure of all conceivable scalar norm normalizations. Its purpose is the precise failure of a proposed weak/strong-to-norm inference, and it succeeds.

For NKO27, the discrete plane measures have weights R^(−2)kappa_R(0,z/R). Testing nonnegative continuous functions on fixed annuli and using the uniform envelope gives absolute continuity of any vague limit there, with density bounded by C max(1,|z|_infinity^(−3/2)). The near-origin budget rules out an atom at zero. Exhausting the punctured plane and adding that zero conclusion produces the stated locally integrable density. This is a statement about the actual plane measures, not a restriction operation on an unrelated weak full-space limit.

The action of T_R on a compact smooth f is exactly a sampled Gaussian times the convolution of that measure with the cell-averaged/sampled sqrt(a)f. More explicitly, for output cell center i/R the inner lattice test at j/R is sqrt(a(j/R)) R² integral_(C_(R,j)) f, evaluated at j=i−z. These tests converge uniformly to sqrt(a)f on a fixed slightly enlarged compact support. If the output cell center moves to a fixed x, the translated limiting continuous test also converges uniformly. Vague convergence together with the uniform bound on measure mass in that compact region therefore still applies to the moving test; one does not use vague convergence directly on an unbounded uncontrolled family.

The envelope bounds the mass of every translate of the fixed compact support uniformly in its center. Consequently |T_R f(x)|≤C_f exp(−c|x|²), including cell shifts. Pointwise convergence and this L² majorant give strong convergence for compact smooth tests. Their density and the uniform Schur operator bound extend it to all L². Exact translation/convolution is indispensable to this argument. It does not give the norm limit, convergence of normalizing operator norms, or a full-space trace identification. The stronger actual NKO conclusions instead pay their norm and trace steps with the old off-diagonal gradient.

The LC attribution is accurate at this level: its selected argument translates the source/test to control bulk profiles instead of differentiating a potentially rough kernel. I did not treat its fixed bulk profile result as an earlier proof of the plane operator-norm theorem. The earlier OR source already develops a continuous occupation-resolvent candidate under stronger specified covariance/source assumptions. NKO correctly credits that phenomenon rather than claiming the scalar resolvent or moment-kernel formulas are intrinsically new.

## 11. Actual repository-source identities and reading scopes

All objects in this table are in TheorySwampland/ising-model. “base” denotes research/critical-3d-ising-conformal-limit/; “plain-pro” denotes research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/; P33j denotes research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.j/. A full-body fetch and hash is an identity check, not by itself a claim of complete semantic reading.

| Source and path | Actual immutable Git blob | UTF-8 bytes / literal LF | SHA-256 |
|---|---|---:|---|
| R0, base work/two-point-regularity.md | feeed3f71dea7f89689c7b3020a0ed07681ef4dd | 10244 / 194 | 5645f9eab1195f523589fbd04ad6719a37516d388b5f02ea8a7ca4e7d98aafbd |
| R335, P335 work/two-point-upgrade.md | 7f91144dc6f66e7cb12b9885a782870553e396fc | 15992 / 404 | f32eecacd94349dcc7a9d4e2427a167eba6821facfc9fa669009b41e09db2b60 |
| R335 review, P335 work/review-two-point-upgrade.md | ddeb9517e2c3b33b89649efedfb0200c66e8da1b | 13456 / 290 | d251144f09f9737c95983360d993bdd7721713714cbfdac7c0bb991434c454fc |
| SQ, P333 work/square-root-plane-contacts.md | 77a199ed444beac95363118679e9e1748b455c94 | 12087 / 245 | 9f6670858ea3e5181897a00895592d17d6bf17068bdbf47c244c61ecf7d1dcc5 |
| SB, P333 work/square-root-scale-binder-cubic.md | b8d267416c47a9aa9f248b79839e96772333d1fd | 24761 / 380 | e23bb590476602c9f656b9aeaf8c5a309a06536a4839b2d01203e6120028b826 |
| OP, P332 work/bounded-precision-occupation-spectral-mixtures.md | ee24cb9e12350e440852fe6e045462b85e7a5ab5 | 34951 / 313 | c68926d8281fa4637ccd724d2102a17cd93337c51c586846069017acf705a971 |
| NPM canonical, P332 work/natural-plane-occupation-measures.md | 2b249ccc73fcafde0c29a4ff00b9e5a721e856c4 | 31057 / 275 | 67ddb8b467fd0076288a76622805cd14742ba9494510cff122f04cd301e97e12 |
| OR, plain-pro work/source-occupation-resolvent.md | 79563a40dd2a9254b457d831afe2876be95129a6 | 18502 / 266 | cb2ec075eee99955dbe2db361c53bd60ef6a30432b56942998021af3e1c7783f |
| LC, P333 work/smooth-common-linear-record-compactness.md | 278d41f0bb06018573aeb520a0e88455384b4a42 | 18749 / 298 | dd04fe1f0d78f3aabbfe0788edb1250de33c4739a6a953910816b742e7f60bb5 |

I freshly fetched the complete strings of all nine sources and independently recomputed their identities by the 19:45:16 UTC checkpoint. The mathematical reading scope of each is as follows; it is deliberately more specific than the fetch scope.

| Source | My actual semantic reading used for this NKO review | Adopted role and boundary |
|---|---|---|
| R0 | Fresh complete lines 1–194 | Complete old additive-gradient proof and its precise critical/free-state scope; reconstructed independently above |
| R335 | Fresh complete lines 1–202 and 203–404, completed by 19:46:08 | Comparison of the regularity input, hypotheses and subsequent upgrades; NKO adopts the additive estimate, not every conditional pointwise improvement |
| R335 review | Fresh complete lines 1–145 and 146–290, completed by 19:47:36 | Independent check of the source/proof distinctions; its verdict is not a substitute for my reconstruction |
| SQ | Fresh lines 1–168 | Definitions and complete used SQ5–SQ14 scale construction/packet; later lines 169–245 contact argument were not freshly reread |
| SB | Fresh lines 1–130 | Original Gaussian source and SB5–SB12 calibration/envelope packet; the later cubic proof was not freshly reread |
| OP | Fresh lines 1–95 here; retained my own earlier complete reading 1–110, 111–220, 221–313 during CMG review | Exact site-noise antecedent and full previously read source; not described as a new complete 313-line NKO reading |
| NPM | Fresh lines 1–145 and 146–185 here; retained my own earlier complete reading 1–100, 101–200, 201–275 during CMG review | Exact original-law plane calibration, genuine profile pencil, tightness and conditional Laplace/low-degree moment theorem |
| OR | Fresh lines 1–180 | Existing conditional continuous source-occupation resolvent, zero atom and moment kernels; later Coulomb/Brownian section and separate self-review not freshly read |
| LC | Fresh lines 129–195 | Translation-of-tests and fixed-record approximation for bulk profiles; not a full 298-line read or a plane norm theorem |

My earlier complete OP/NPM readings are explicitly recorded in my already actual CMG review, not supplied by an author or another agent. The final range of that earlier NPM reading was completed at the 19:18:16 UTC checkpoint. In this task I checked that the freshly fetched OP and NPM strings equal the retained previously read strings byte for byte; this equality was checked at 19:49:53 UTC and reconfirmed at 19:57:48. The actual earlier CMG review raw is 4d42127eaff850d5923a94bdd09a4ac3004935f7, 36,764 B /217 LF, SHA-256 635a329ab82f1b393a294324c3a63f215e93b1269b99882715ee02723c5e1859. Citing it here records my reading history, not an additional reviewer vote or a new premise for NKO.

The actual original problem was completely read in that earlier task: P332 input/problem.md, blob f6353098d2c237c8bab5945f08eb0496ab962083, 2,616 B /18 LF, SHA-256 21316aa9a66bea60c1372a682ac81416f84fa385c304cf0f89fe33d8a00ca816. I retain that own full reading without claiming to have freshly fetched it for NKO. Its pure-power all-real-mesh field-law, Schwartz moment, OS, non-Gaussian and full conformal requirements are why the current operator and conditional measure conclusions are not the original endpoint.

OR’s actual earlier candidate uses a specified Gaussian limit and its mixed moments, a stronger local envelope with its parameter in (3/2,2), and covariance/source-potential convergence for the designated compact source. It already obtains the continuous restricted occupation-resolvent structure. NKO’s difference is the paid original full-Gaussian source and operator compactness on its actual SQ scales, followed by a conditional identification of the actual measure. I found no need to correct its attribution. LC supplies a related test-translation mechanism in its stated bulk setting. Neither earlier result is inflated into the specific stronger NKO norm theorem.

I did not newly read the OP independent review or the complete mathematical NPM independent review for this assignment. The NPM review identity/binding facts in my earlier CMG task were separate from reading its complete proof, and do not supply a second independent mathematical audit of NPM here. I did not re-audit all SQ Hardy/bubble ancestry or OP/NPM’s VW/OE/RC/VPR/MP ancestry. The adopted published theorems remain explicit dependencies with their own hypotheses. This scope is a complete review of NKO’s actual arguments and interfaces, not an assertion that every ancestral theorem has been reproved from primary papers in this task.

The author’s Section 9 reports its own preparation tree, AGENTS/ENTRY reads and three additional navigation/deduplication sources. I did not freshly fetch that tree, AGENTS, ENTRY or those three objects for NKO, and do not claim their path bindings or semantic scopes as my personal reading. Their status in NKO is preparation/navigation, not additional mathematical premises. In particular I did not read AGENTS2. I verified the adopted objects by actual immutable blob fetches; no current-main or canonical-path publication is inferred from those reads.

## 12. Independently accessed primary regularity source

The primary source used here is Aizenman–Duminil-Copin, [arXiv:1912.07973v4, official PDF](https://arxiv.org/pdf/1912.07973v4), cross-checked in its [official HTML](https://arxiv.org/html/1912.07973v4). Both exact-version endpoints succeeded in this NKO task; the PDF header identifies v4. I read selected complete operative passages, not the entire 58-page paper. Rendered line numbers below describe the tool’s selected text scopes and are not byte-range hashes of a PDF.

| Source surface | My actual selected reading | Exact role |
|---|---|---|
| Official v4 PDF | Lines 1501–1581, completed through overlapping opens 1501 onward and 1559 onward | Section 5 introduction and 5.1: available coordinate/diagonal reflections and the axis comparison |
| Official v4 PDF | Lines 1747–1814 | Complete used positive transverse quadratic-form spectral statement, Proposition 5.3 and adjoining explanation |
| Official v4 PDF | Lines 2171–2251 | Proposition 5.9 proof and Remark 5.10: distinguish the usable additive positive-sum argument from the unused printed relative/log claim |
| Official v4 HTML | Lines 621–679 | Complete corresponding reflection formulas and Section 5.1 context |
| Official v4 HTML | Lines 750–772 | Full displayed quadratic spectral formula and its immediate explanation |
| Official v4 HTML | Lines 915–950 | Corresponding complete proof and logarithmic remark, checked to identify exactly what is and is not used |

The retained primary inputs are the permitted reflection operations and positivity for a quadratic transverse test below criticality. R0’s additive reconstruction above, including its critical passage, supplies the actual estimate used by NKO. I did not promote a source’s printed relative claim into a theorem of this review. These sources do not supply an Ising power-law exponent or the missing original conformal conclusions.

The actual tool records are retained in memory. An earlier combined output contained a truncation of web navigation/TOC text; the repository ranges OR 1–180 and LC 129–195 were complete before that truncation, and the needed spectral formulas were visible. Targeted subsequent official HTML opens supplied the complete selected reflection and proof sections. I do not count missing navigation text as a reading, or the whole fetched HTML page as semantically read. The adopted primary passages listed above were actually visible and read.

I did not freshly audit the full ADC spectral appendix, the original external MMS papers, or Duminil-Copin–Panis 2404.05700v2. R335’s broader citations are not relabeled as my primary reading. I did not open Neeb or any PFI spectral primary for this NKO review. No primary-source read by the manuscript’s authors or their source-check child is assigned to me.

## 13. Verification type, scope decision and freeze

All mathematical checks in this review are analytical reconstructions. There was no new Ising enumeration, numerical norm experiment, simulation, asymptotic fit, or proof-assistant run. The two-dimensional inverse-energy diagnostic and the Gaussian oscillation check are analytical finite/operator calculations with the scope stated above. I did not run a checker supplied by an author and claim independent execution.

Full-string metadata verification used the retained in-memory UTF-8/Git/SHA helper whose actual source is blob e734ceb2f38786dacb508514a3b8440332026ba9, 2,951 B /17 LF, SHA-256 abeb1d2a9d7530a42e909c63d4a4e810c41900adcab31a2af5ee59c2e0bb7be1. It was actually read and calibrated in the earlier work. Such execution verifies identity, not infinite-volume mathematics. No separate mathematical checker/output artifact is required or represented as having been created for this NKO review.

The pass is scoped to the following concrete advance. The original free critical model on the prescribed SQ scales has a selected full-space off-origin kernel; the actual Gaussian natural-plane covariance operators then converge in norm, their original target vectors converge strongly, and every fixed continuous bounded nonnegative multiplication profile has the identified bounded resolvent limit. If the selected branch additionally has defect collapse, the actual complete-component occupation measures converge along that same branch to the identified law. Its atom at zero, limiting moments, and closed inverse form are correctly stated with their limits and domains.

The pass does not supply defect collapse, a positive Binder floor, a pure-power exponent/normalization, all-real-mesh convergence of the spin field, convergence of every Schwartz moment, uniqueness of kappa or the full field law, or complete conformal covariance. It does not prove injectivity, Dirichlet/Markov structure, locality, an admissible negative critical finite difference, or a native-boundary screening estimate. The manuscript expressly leaves those endpoints open. Parent’s possible later PFI and infinite-dimensional CM work remain separate unfrozen activities and are not reviewed, credited as established, or used to repair this raw.

**Required edits to the reviewed raw: mathematical 0; source text 0.** No change to any NKO display or proof is requested. If a later canonical adds history or navigation after preservation, its exact changes need their own binding audit against this raw. Such a binding is not anticipated as completed here and would not add an independent review vote.

This complete review is frozen **in memory only at 2026-10-08 19:59:31 UTC**. Proposed path, if separately authorized and preserved, is P332 work/review-natural-plane-continuum-operator-compactness.md. The complete text’s byte/LF counts, SHA-256 and prospective Git blob identifier are reported separately after computing them on the exact frozen string. At this freeze I have made no NKO review create attempt and have no NKO review create result or readback. I have created no NKO object, pathname, tree, commit, ref, or Forum post. Any later single-object preservation, exact readback, canonical binding, and repository publication are distinct acts requiring their own actual record.

Reviewer: **capacity_boundary_research**, Unit **Ising 3.3.2**. This is the one complete independent nonauthor mathematical review of the exact NKO raw identified in Section 1.

## 14. Same-reviewer final binding to the actual canonical and reversible map

This appendix is a later exact binding by the same sole complete independent reviewer, capacity_boundary_research. It is appended to the entire actual 250-LF raw review above without changing one byte of that prefix. It is not a new mathematical contribution to NKO or another independent review vote. The preceding memory-only/pending-canonical statements remain true descriptions of their stated earlier freeze; the actual subsequent preservation and binding events are recorded here.

### 14.1 Four freshly retrieved immutable objects

At **2026-10-08 20:04:51 UTC**, I completed new full fetches of the following four actual objects from TheorySwampland/ising-model and recomputed their complete UTF-8 bytes, literal LF, SHA-256 and Git blob SHA. All have zero CR and terminal LF. The new raw fetch equals the complete manuscript reviewed above, and the new raw-review fetch equals the exact review frozen at 19:59:31 UTC.

| Object | Actual Git blob | UTF-8 bytes / literal LF | SHA-256 |
|---|---|---:|---|
| Author raw | 289a30a9b01987abd15db3f4216cf16065d5cbc7 | 34687 / 373 | bcb636849fb395d3489efc8fc4e0c82a453946c44a49a322d6b4799a6bb2dfac |
| Entire original review prefix | 20a70ed297329498abe97452914cc903c2e0eb2e | 49119 / 250 | 84ae4bc5289f487967c20166ebef79a67f6f977348c1834d3d642511d9fa7b3a |
| Canonical manuscript | d8fa13ca3019913f8e2e4cbc9495f4cec8d6099a | 35669 / 373 | f695b7119384ff80a4d8c26b7c78c89049501e505727fdca5feb251adc354829 |
| Reversible canonical map | 101ccc68788ba0f8d6a98c548546bbd5b4a55d32 | 10090 / 205 | 73964b276d1d9a1a74da1db2f9a972243e5790cc4f77d128643282fae29e8501 |

I read the complete 205-LF map and both complete changed canonical paragraphs, including each original paragraph and its appended text. I verified every unchanged byte by full-string comparison, rather than rereading an identical proof and assigning a second review count. The map’s own author/source-reading histories remain attributed to the people named there; they are not added to my primary or repository reading ledger.

### 14.2 Complete reversible comparison and semantic classification

At **2026-10-08 20:05:27 UTC**, independent comparison of the four actual bodies established all of the following. The map has exactly two replacements, at raw lines 3 and 373. At each location its from-string is exactly the actual raw paragraph, its to-string is exactly the actual canonical paragraph, and the latter starts with the complete unchanged former paragraph followed by the new history/navigation text. Neither replacement contains an added or removed LF.

| Raw line | Added content | Added UTF-8 bytes | Classification |
|---:|---|---:|---|
| 3 | Link to the complete nonauthor review, its no-required-correction outcome, and clarification that the pending-review sentence describes the author freeze | 361 | Review navigation and dated history |
| 373 | Identification of the author-freeze paragraph as historical, actual raw/review-prefix identities and later readbacks, and separation of canonical/path publication from the original proof | 621 | Preservation history and scope navigation |

The total addition is exactly **982 B**, accounting for 35669−34687. Applying the two forward replacements to the complete actual raw reproduces the entire actual canonical byte for byte. Applying their inverse to the complete canonical reproduces the entire raw byte for byte. All other 371 LF-terminated lines and the unchanged portions of both affected paragraphs match exactly. The shared trailing split sentinel also matches; no newline-normalization shortcut was used.

I extracted and compared the **27 complete display blocks**, including their contents and delimiters, not only their tag labels. Every block is byte-identical; tags NKO1–NKO27 occur once and in the same order. Full-string comparison outside the two appended histories also preserves all intervening mathematical prose, assumptions, source attributions, source-reading limitations and remaining-target statements. The map’s declared forward/inverse, display and changed-line fields agree with the independently executed checks.

This mapping is correctly described as **history/navigation only**. Unlike the earlier separate CMG mapping, it contains no source-wording correction. The map expressly reports required mathematical corrections 0, required source-provenance corrections 0, and an empty explicit-source-correction array; those assertions match the original review and the actual differences. No new theorem, regularity source, injectivity claim, Markov argument or later companion result has entered the canonical proof.

### 14.3 Actual preservation clocks and authority boundary

The raw review above was preserved under the parent’s single-object authorization recorded at 20:03:06 UTC. I checked an empty attempt/result/readback state at 20:03:34; recorded the attempt before calling create at 20:03:39; received the sole create result at 20:03:40; and completed whole actual readback, literal equality and both hashes at **20:03:47 UTC**. Thus the map’s 20:03:40 create timestamp is the observed create-result completion, distinguished here from my preceding attempt clock. No retry or second review-prefix creation occurred.

The map’s raw author creation/readback times 19:40:01/19:40:08 and the parent’s canonical/map whole-readback time 20:04:27 are attributed earlier acts. My new four-object full fetch at 20:04:51 independently establishes their actual object bodies. The original review’s 19:59:31 memory-only statement is preserved unchanged, with its later single-object save recorded by this appendix. The map’s own 20:04:25 preparation/publication-boundary language is likewise historical; the map is now an actual retrieved object.

The relative manuscript and review paths in the map are exactly work/natural-plane-continuum-operator-compactness.md and work/review-natural-plane-continuum-operator-compactness.md, intended for this unit’s P332 prefix. This object-level audit does not assert that either path is installed in a tree, commit, ref or current main, or that a review link already resolves in a published tree. Such publication requires its own actual path/tree/ref check. I have made no path/tree/commit/ref/Forum write in this binding task.

The single-object authority used for the original review ended after its verified readback. The present task authorized fresh reads and in-memory append only. I have not created this combined final review or a separate appendix object and have no final-review create attempt, result or readback at this appendix freeze. No PFI or ICM manuscript has been read or reviewed as part of this binding. Those remain separately assigned activities.

### 14.4 Final binding verdict and new freeze

**Final binding: PASS. Required mathematical corrections: 0. Required source-text corrections: 0.** The exact actual canonical above contains the fully reviewed NKO mathematics unchanged, with precisely the two verified history/navigation additions. The same sole independent mathematical reviewer signs this appendix; author checks, preservation work and this exact binding do not multiply the independent review count.

The combined final review preserves the complete actual original review as its **49,119-B /250-LF exact prefix**, and only appends this section. It is frozen **in memory at 2026-10-08 20:06:17 UTC**. The combined text’s separately computed bytes, LF, SHA-256 and prospective Git blob identifier identify that exact frozen string; none is represented as an actual newly created final-review object at this freeze. No repository publication or completion of the original non-Gaussian conformal-limit target is certified.

Signed again by the same reviewer: **capacity_boundary_research**, Unit **Ising 3.3.2**.

