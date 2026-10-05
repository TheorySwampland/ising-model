# Native spin-channel comparison at every critical source scale

Research date: 2026-10-05. Starting main: `b358a532d9fbf7287fe2bcebcbf81c2f0fe0dbc1`. Original obligation investigated: O3. All five complete original obligations remain open. The predecessor is read-only.

This note compares complete microscopic observations of the SINGLE Ising spin field: rare exact reveals, weak binary observations, and independent Gaussian observations. At inverse-susceptibility strength their optimal mean-square prediction of any fixed Lipschitz function of continuum-normalized compact probes differs by at most O(N^(-1/3)), uniformly on bounded strength intervals, on the actual critical three-dimensional free state. No Gaussian branch, covariance tangent, pure-power normalization, or vanishing fourth defect is assumed.

The universal binary regression identity and the all-square-free feature identity were already proved in [binary-channel-bracketing.md](binary-channel-bracketing.md). The DSS revelation estimate was already used in [sparse-transcript-entropy.md](sparse-transcript-entropy.md) and the predecessor. They are reconstructed, not claimed new. The new step is an Ising-specific quantitative erasure-versus-binary gap and its source-normalized all-scale consequence. It controls reliability-amplitude information left outside the full square-free feature space; that space has unbounded degree and is not a finite list of continuum statistics. It does not settle the earlier entropy equality or full posterior convergence question.

## 1. Finite experiment and target envelope

Let mu be a finite zero-field pair-ferromagnetic Ising law with finite nonnegative couplings and G_xy=E sigma_x sigma_y. Hidden vertices remain in the model. Let D be the finite observed set. A real target U on the spin configurations has envelope a_x>=0 if

\[
 |U(\sigma)-U(\tau)|\le\sum_x a_x|\sigma_x-\tau_x|.
 \tag{1}
\]

Put F_i=sum_x a_x G_xi. No monotonicity or spin-flip parity of U is assumed. Its complete explained variance under experiment C is I_U(C)=Var(E[U|C]); the conditional expectation uses all output coordinates and flags.

For an independent binary-input symmetric-output coordinate channel write k_+,k_- for its output densities, nu=(k_++k_-)/2, and delta=(k_+-k_-)/(k_++k_-). Under nu, delta is symmetric and A=delta^2 lies in [0,1]. Its mean q=E_nu A is the squared-reliability parameter. B_q denotes a binary symmetric channel with reliability sqrt(q), not bit-flip probability q. E_q denotes an exact reveal with probability q, and an erased symbol otherwise. All coordinates and their channel randomness are independent conditionally on the input spin field. Erasure flags are independent of the spins AND of each other.

Define

\[
 \eta_i(q)=\sum_{j\in D\setminus\{i\}}q_jG_{ij}^2,
 \qquad
 \Xi_U(q)=\sum_{i\in D}q_i F_i^2\eta_i(q).
 \tag{2}
\]

**Finite theorem.** Every product of symmetric coordinate channels C with parameters q_i satisfies

\[
 \boxed{I_U(B_q)\le I_U(C)\le I_U(E_q),\qquad
 0\le I_U(E_q)-I_U(B_q)\le\Xi_U(q).}
 \tag{3}
\]

The ordering alone holds for any sign-vector prior and square-integrable target. The quantitative bound uses the pair-Ising law and (1). It is not a Blackwell degradation or a total-variation comparison of raw records.

## 2. Binary regression plus a controlled posterior bias

Condition on all coordinate outputs except i, denoted O. Set m=E[sigma_i|O], u=m^2, c=Cov(U,sigma_i|O). Binary regression and the actual output density (1+m delta)nu give the exact conditional information gain

\[
 c^2\mathcal F_C(u),\qquad
 \mathcal F_C(u)=E_\nu\frac{A}{1-uA}.
 \tag{4}
\]

Degenerate priors have c=0; their gain is zero. Jensen and the chord bound for the convex function A/(1-uA) give

\[
 \frac{q}{1-uq}\le\mathcal F_C(u)\le\frac{q}{1-u}.
 \tag{5}
\]

These are respectively the gains for B_q and E_q. Replacing coordinate channels successively, and conditioning on unchanged other outputs, proves the order in (3) for an arbitrary dependent input prior. This is the already used scalar/tensorization argument, with an erasure upper endpoint at fixed mean squared reliability rather than a binary upper endpoint valid for every prior.

For Ising, let beta_i(O)=(E[U|O,sigma_i=+]-E[U|O,sigma_i=-])/2. Then c=(1-u)beta_i. The conditioned likelihood is a product of one-spin factors, hence the conditional spin law is the same pair-ferromagnet with arbitrary signed fields and possible prescribed pins. Monotone coupling, (1), and DSS Theorem 1.1 yield

\[
 |\beta_i(O)|\le F_i.                                    \tag{6}
\]

Indeed remove any already pinned sites while retaining their induced signed fields. DSS bounds the change of each remaining spin mean on switching sigma_i from minus to plus by twice the zero-field free correlation on this punctured graph; GKS bounds that correlation by the original G_xi. The i=x term is included with G_ii=1. This uses DSS's boundary-influence theorem, not just its covariance corollary.

Also, for any hybrid of the channels in (5) on D minus i,

\[
 E m^2=I_{\sigma_i}(O)\le\eta_i(q).                       \tag{7}
\]

First replace all other channels by their erasure upper comparators using (5). Conditional on the independent mask, reveal selected spins sequentially. Their Doob increments have exact form beta(sigma_j-E[sigma_j|past]), with 0<=beta<=G_ij by the same DSS argument. Orthogonality bounds the predictor variance by sum of G_ij^2 over selected j; average the mask. The original zero-field mean of sigma_i is zero. No full-predictor monotonicity under arbitrary fields is invoked.

The exact difference between the two endpoints of (5) is

\[
 c^2\left[\frac{q}{1-u}-\frac{q}{1-uq}\right]
 =q u\,\beta_i^2\frac{(1-q)(1-u)}{1-qu}
 \le q F_i^2 u.                                         \tag{8}
\]

Take expectations, apply (7) at each stage of the coordinate replacement, and sum. This proves the quantitative part of (3), including zero/perfect channel limits. No event of atypical outputs is discarded.

One further exact consequence used below is reliability continuity:

\[
 |I_U(B_q)-I_U(B_r)|\le\sum_i|q_i-r_i|F_i^2.
 \tag{9}
\]

Holding all other channels fixed, the derivative of (4) for B_q is c^2/(1-uq)^2=beta_i^2(1-u)^2/(1-uq)^2<=F_i^2. Telescoping gives (9). For erasures the derivative is c^2/(1-u)<=F_i^2 and the analogous bound holds.

## 3. A same-experiment bound for the unretained amplitude information

For a subset A of D write delta_A=product_(i in A)delta_i and q_A=product_(i in A)q_i. Conditional independence and symmetry give exactly

\[
 E[\delta_A|\sigma]=q_A\sigma_A,\quad
 E[\delta_A\delta_B]=q_{A\cup B}E\sigma_{A\triangle B},\quad
 E[U\delta_A]=q_A E[U\sigma_A].                           \tag{10}
\]

These Gram matrices and target correlations are identical to those for delta_i=sqrt(q_i)Y_i in B_q. The square-free monomials span every function of the binary outputs after omitting zero q_i. Thus, if P_C U is the L2 projection of U onto the linear span of ALL delta_A, including the constant,

\[
 \boxed{E|E[U|C]-P_C U|^2=I_U(C)-I_U(B_q)\le\Xi_U(q).}  \tag{11}
\]

The projection coefficients can be chosen from the binary experiment and lifted unchanged to any C at the same q. Null features are quotiented if necessary. This is not truncation to bounded degree: all subsets of D remain. For erasures delta_i=B_i sigma_i, so mask indicators delta_i^2 are not separately in the square-free linear span; for Gaussian observations delta_i=tanh(sqrt(s_i)Y_i). Formula (11) controls the extra prediction accessible through those repeated local amplitudes. It does not discard the complete output sigma-field by assumption. Identity (10) and the qualitative feature interpretation are inherited from the earlier bracketing note; the vanishing Ising error in (11) is the new consequence.

## 4. Gaussian observations at the same nominal strength

Let Y_i=sqrt(s_i)sigma_i+Z_i with independent standard Gaussian noises, 0<=s_i<=1. Its mean squared reliability is

\[
 q(s)=E\tanh^2(s+\sqrt{s}Z),\qquad
 \frac{s}{1+s}\le q(s)\le s.                             \tag{12}
\]

The lower bound is the explained variance of the best linear estimator of a fair spin from Y. For the upper bound the posterior identity gives q(s)=E tanh(s+sqrt(s)Z); subtract the zero expectation E tanh(sqrt(s)Z) and use the one-Lipschitz property of tanh. This is an exact argument, not Gaussian quadrature or a summed per-site Taylor approximation.

By (3), I_U(Gauss_s)<=I_U(E_(q(s)))<=I_U(E_s). Combine the binary lower comparator, (8), (9), and s-q(s)<=s^2/(1+s) to get

\[
 \boxed{0\le I_U(E_s)-I_U(\mathrm{Gauss}_s)
 \le\Xi_U(s)+\sum_i s_i^2 F_i^2.}                       \tag{13}
\]

No Gaussian assumption on the spin field is involved. The upper erasure comparison includes its rare perfect observations rather than forcing a binary upper comparator of reliability one. The result is an explained-variance order, not a coupling identifying the two posterior means.

## 5. Passage to the actual critical state and all-scale normalization

Hold every finite source, observed set and channel fixed, and exhaust Z^3 by free boxes at beta_c. Local spin probabilities and G converge. The inequalities above pass to the fixed infinite-volume free state. For continuous channels, finite mixtures of their fixed output laws converge in total variation; bounded target posteriors and the inequality (sum mu U k)^2/(sum mu k)<=sum mu U^2 k justify the explained-variance passage by domination. Each finite-support target is bounded at this stage. Perfect reveals have their ordinary positive-probability conditional interpretation. Only after this passage do supports and channel strengths vary with N.

Fix real compact smooth probes f_1,...,f_l and a globally Lipschitz function H with |H(v)-H(z)|<=sum_r L_r|v_r-z_r|. Define

\[
 X_N(f)=\frac{\sum_xf(x/N)\sigma_x}{\sqrt{N^3\chi_N}},
 \quad U_N=H(X_N(f_1),...,X_N(f_l)),
 \quad a_{N,x}=\frac{\sum_rL_r|f_r(x/N)|}{\sqrt{N^3\chi_N}}.
 \tag{14}
\]

Let observed sites lie in a fixed bounded cube scaled by N. Set B_(RN)=sum_(|z|<=RN)G(0,z)^2 for a sufficiently large fixed R. Source counting, positivity and fixed-factor susceptibility comparison give

\[
 \max_{i\in D_N} F_{N,i}\le C\sqrt{\chi_N/N^3},\qquad
 \sum_{i\in D_N}F_{N,i}^2\le C\chi_N.                    \tag{15}
\]

The d>2 sliding-scale susceptibility bound is ADC Theorem 5.6 (5.24); it applies at beta_c. The three-dimensional infrared bound gives B_(RN)<=C_R N. The existing predecessor interpolation gives chi_N>=c N^(4/3), independently of an exponent hypothesis; its proof is recalled in Section 6. Thus B_(RN)/chi_N<=C_R N^(-1/3).

For ANY independent symmetric channels with q_(N,i)<=T/chi_N, (2), (15) give

\[
 \boxed{0\le I_{U_N}(E_q)-I_{U_N}(B_q)
 \le C T^2\frac{B_{RN}}{\chi_N}\le C_T N^{-1/3}.}         \tag{16}
\]

The same bound controls (11) and any difference of explained variances between two independent symmetric channel families matched at q. In particular for uniform s=p=alpha/chi_N,

\[
 \boxed{\sup_{0\le\alpha\le T}
 [I_{U_N}(E_{\alpha/\chi_N})-I_{U_N}(\mathrm{Gauss}_{\alpha/\chi_N})]
 \le C T^2\frac{1+B_{RN}}{\chi_N}\le C_T N^{-1/3}.}        \tag{17}
\]

All sufficiently large N are covered; s<=1 then holds throughout this fixed interval. This is an unconditional, full-record, all-scale result for the specified model. It does not require existence or continuity of an information limit. In fact (9), (15) make the erasure and binary information curves uniformly Lipschitz in alpha, with constant C; (17) then transfers any subsequential curve limit to Gaussian observations. This is not uniqueness of that limit.

For the fixed quadratic target U_N=X_N(f)^2 the bound extends with an additional logarithm: O_T((log N)N^(-1/3)). Indeed use H_R(x)=min(x^2,R^2), whose Lipschitz constant is 2R. The zero-field Ising Wick bound with the positive |f| envelope gives a uniform sub-Gaussian tail for X_N(f). Hence ||X_N(f)^2-H_R(X_N(f))||_2<=C exp(-cR^2), after adjusting constants. Conditional expectation and orthogonal projection are L2 contractions, and explained variance changes by at most C times this error, uniformly over experiments. Choose R^2=A log N. No full-posterior-distribution conclusion is inferred from these scalar quadratic-risk comparisons.

## 6. The lattice interpolation input, with its actual direction

This argument was already in the predecessor's `work/susceptibility-bound.md`; it is repeated to audit the all-scale rate. Let q(n)=G(0,n e_1), S_m=sum_(k<=m)(k+2)q(k). MMS and monotonicity imply sum_(k<=m)(k+1)^2q(k)<=C chi_m and q(n)<=C chi_(4n)/n^3. Infrared gives q(k)<=C/(k+1), chi_m<=Cm^2. Splitting S_m at r gives S_m<=C(r+chi_m/r); take r near sqrt(chi_m), or use S_m<=Cm if the cutoff exceeds m, to obtain S_m<=C sqrt(chi_m).

Duminil-Copin--Panis Theorem 1.3 (1.13), with L(beta_c)=infinity and d=3, gives q(n)>=c/[chi_(4n)+n S_(4n)]. Put Z=chi_(4n) and combine the preceding bounds to get c n^3<=Z^2+n Z^(3/2)<=C n Z^(3/2), since Z<=Cn^2. Therefore chi_N>=cN^(4/3) at every large N after reindexing. Summing the square of the infrared bound gives B_(RN)<=C_RN. These are inequalities, not a fitted critical exponent, a pure-power asymptotic, or a newly attributed theorem with exponent 4/3.

## 7. Calibration and research boundary

On two spins with tanh K=1/2, target U=sigma_0+sigma_1, and q=1/4 at both sites, exact enumeration gives I_U(E_q)=33/32, I_U(B_q)=1 and Xi=9/128. The lifted square-free estimator in the erasure experiment is (4/3)(B_0 sigma_0+B_1 sigma_1); its posterior-mean residual is exactly 1/32. Thus amplitude information is genuinely present at finite scale, even for a linear source. It is bounded and then eliminated by the critical scaling, not omitted by definition.

Two separate negative controls retain the hypotheses. With independent fair spins, target sigma_0 sigma_1, and a mask that reveals both sites together with probability q, prediction information is q rather than q^2; the diagonal-free Xi is zero. Coordinate-independent channels are essential. Also the strictly positive spin-flip law proportional to 1+(1/2)sigma_0sigma_1sigma_2sigma_3 has zero off-diagonal two-point functions but nonzero conditional triple information. It is a four-body model, not a pair-ferromagnet; the new checker verifies a strictly positive erasure/binary gap where the false pair-Ising Xi would vanish.

This theorem controls channel-amplitude information at inverse SUSCEPTIBILITY scale, not the inverse-bubble OVERLAP experiment. Replacing sigma_i by sigma_i sigma'_i generally creates a non-pairwise posterior and invalidates the DSS step. A random mask chosen from the spins/current is likewise outside the theorem. The all-square-free estimator can use arbitrarily high degree and all microscopic coordinates. Equality of optimal quadratic risks across the three channels therefore does not prove that finitely many continuum statistics are sufficient, that posterior laws coincide, that their common limit is Gaussian, or that a fourth defect is positive. It also says nothing about rare all-plus conditioning or deterministic phase interference.

The gain for O3 is an actual scale-uniform transfer tool: a correctly normalized non-Gaussian prediction excess established in one of these SINGLE-spin experiments transfers to the others with a vanishing error. No such excess is proved here. The entropy-to-finite-statistics implication attempted at the start remains unjustified; the result instead isolates and bounds one precise part of the complete information. Do not treat the disappearing bound in (17) as a bound on the critical fourth cumulant. No O1/O2/O4/O5 obligation is changed.

## Verification

The standalone checker uses exact rational Gibbs weights, complete coordinate-output enumeration, binary posterior Fourier coefficients, and direct Gram/projection residuals. It tests independent erasures, binary channels, nontrivial symmetric mixtures, hybrid posterior biases, signed/nonlinear targets, and hidden vertices; it includes both negative controls above. Gaussian comparison (12)--(13) and the general scaling argument are written proofs, not finite quadrature or simulation. Primary scopes and reused project proofs are listed in `input/sources/native-channel-universality.json`. No independent-agent, proof-assistant, complete-history or literature-priority certification is claimed.
