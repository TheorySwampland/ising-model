# Complete independent review: occupation Laplace transforms and a Dirichlet factor

## 1. Exact object, independence, and decision

Reviewer: **capacity_boundary_research**, Unit **Ising 3.3.2**. The ICM authors/contributors are **batch71_recovery, root, and markov_fractional_sources**. I supplied no part of its mathematics or source preparation before its freeze. My earlier complete independent reviews of NKO, CMG and PFI are distinct review tasks, not authorship of this manuscript. The current review is the sole complete independent nonauthor review of the exact ICM raw identified here.

The actual immutable raw is **3090afa8ba2f47a8a63de578e5bce2103ac4bec3**, in TheorySwampland/ising-model, with **34,258 UTF-8 B /371 literal LF**, zero CR and terminal LF. Its SHA-256 is **a5383858519dacdfb28fd46ec8cd3739bf9cd56b13e36b617eec48187d58ba1c**. I freshly fetched its complete body and recomputed the two hashes and counts at **2026-10-08 20:14:47 UTC**. I read all 371 lines in consecutive complete ranges 1–125, 126–251 and 252–371, completing the raw reading at **20:14:53 UTC**. All 34 complete displays, every intervening proof, assumptions, scope statements and source attributions were reviewed. The full-block/tag inventory was checked again at 20:21:30 UTC.

**Verdict: PASS for the exact theorem and scope stated. Required mathematical corrections: 0. Required source-text corrections: 0.** The proof pays the extension from continuous to bounded measurable potentials; a common almost-everywhere analytic positive version of the constant-potential source; positivity of the genuine resolvents; a conditional-expectation factor; the closed inverse form and all normal contractions; and the positive source functional in the energy dual. Its original-Ising application remains conditional on NKO’s same-sequence defect-collapse occupation law.

The abstract theorem permits a nullspace, does not assume compactness or an integral kernel, and does not use spectral faithfulness from PFI. PFI was completely reviewed separately before this ICM review began. That chronological fact is not a premise of the ICM theorem. I do not replace the general factor proof by the special injective case or insert any later PFI conclusion into the frozen ICM raw.

The author freeze at 20:02:29 UTC and its then-memory-only state are explicitly historical. The parent supplied later author readback at 20:04:06 and root’s full read completion at 20:07:05. Those are attributed earlier acts; my independently observed actual body is the complete new fetch above. This review does not certify a canonical, map, path installation, tree, commit, ref or Forum publication.

## 2. Full display and proof coverage

Tag-line numbers refer to the actual raw. A pass includes the surrounding unnumbered reasoning and its range/limit conditions, not just a displayed formula.

| Raw tag line | Display | Principal independent check | Result |
|---:|---|---|---|
| 14 | ICM1 | Abstract real nonnegative operator contraction and strictly positive L² source | Pass |
| 23 | ICM2 | Actual finite-measure law with genuine continuous multiplication potentials | Pass |
| 31 | ICM3 | Finite energy, mean measure and exact zero atom | Pass |
| 39 | ICM4 | Positive unital orthogonal projection is the specified conditional expectation | Pass |
| 47 | ICM5 | Correct transported inverse-form domain on the factor | Pass |
| 56 | ICM6 | Exact original NKO covariance/source and additional defect-collapse requirement | Pass |
| 69 | ICM7 | General spectral-measure argument, including exclusion of source mass in ker K | Pass |
| 81 | ICM8 | Strong resolvent passage without compactness | Pass |
| 88 | ICM9 | Actual-measure control for Borel approximation | Pass |
| 101 | ICM10 | Bounded noncommuting inverses and self-adjoint updated covariance | Pass |
| 110 | ICM11 | Operator derivatives in bounded multiplier directions | Pass |
| 116 | ICM12 | Correct first and genuinely mixed second derivatives | Pass |
| 125 | ICM13 | Tilted mean measure and two-direction positivity without extra moments | Pass |
| 132 | ICM14 | Almost-everywhere square monotonicity from tilted measures | Pass |
| 146 | ICM15 | Summable Taylor coefficients and actual pointwise analytic construction | Pass |
| 161 | ICM16 | One common full-measure positive version for every finite constant strength | Pass |
| 169 | ICM17 | Borel cone-density argument after the measurable extension | Pass |
| 179 | ICM18 | Source transform and sub-Markov bound on the constant function | Pass |
| 188 | ICM19 | Strong support projection limit, without assuming the ambient identity | Pass |
| 199 | ICM20 | Closed lattice, relatively complete sub-sigma-algebra and conditional expectation | Pass |
| 208 | ICM21 | Genuine multiplier compression through the identified factor | Pass |
| 220 | ICM22 | Closed form, self-adjoint inverse and properly normalized resolvent on its range | Pass |
| 230 | ICM23 | Positive symmetric partition coefficients and retained killing | Pass |
| 236 | ICM24 | Exact finite-partition contraction decomposition | Pass |
| 245 | ICM25 | Monotone spectral limit of approximating forms | Pass |
| 252 | ICM26 | Every real normal contraction, including domain stability | Pass |
| 262 | ICM27 | Strongly continuous sub-Markov semigroup on the stated factor only | Pass |
| 274 | ICM28 | Positive source in the energy dual using minimal square-root representatives | Pass |
| 288 | ICM29 | Positive nonconstant-potential series and strict source positivity | Pass |
| 296 | ICM30 | Perturbed form inverse and actual conditional-expectation multiplier | Pass |
| 310 | ICM31 | Closed-form variational law and equality under g to Pg | Pass |
| 319 | ICM32 | Law-level fixed-test factor identity with justified tilted differentiation | Pass |
| 328 | ICM33 | Actual rank-one probability-law example showing a proper factor is possible | Pass |
| 340 | ICM34 | Correct upper bound for prelimit infinite-strength residual and lower semicontinuity of energy | Pass |

No proof step depends on unit rank, prior review labels, source title, or a finite block criterion. In particular the two-direction mixed derivative and the genuine Borel multiplication algebra are necessary parts of the argument.

## 3. Abstract hypotheses and the actual Ising interface

ICM1 uses operator order in the Hilbert-space sense: 0≤K≤I means a bounded real self-adjoint nonnegative contraction, not pointwise positivity preservation. The proof establishes the latter later. The source h is in L² and strictly positive almost everywhere; it need not be bounded below or belong to Dom K inverse. Compactness, a pointwise kernel, a Markov process and a dense initial covariance range are not assumed.

The actual finite positive random Radon measure in ICM2 is a joint law on the plane. Its Laplace functional is prescribed for every fixed nonnegative continuous bounded potential. This is stronger than independently assigning scalar exponential mixtures to different profiles and is exactly what the later mixed-direction and measurable-potential arguments use. The initial law is not replaced by a collection of separately coupled random variables or finitely many block Gram coordinates.

ICM6 agrees with NKO’s actual selected covariance and source: K has the Gaussian-weighted true plane kernel, h is the same normalized full Gaussian bulk-source cross potential, and a≤b(0,.)≤1. NKO pays norm convergence of the common-space covariance and strong convergence of the source on the prescribed SQ scales. Only when delta_R→0 along that same selected subsequence does its actual complete-component occupation law supply ICM2. Thus the abstract theorem gives a necessary conditional structure for those branches; it does not prove a defect-zero branch exists or infer one from an assumed Gaussian field.

No continuous physical profile is changed to a moving microscopic coordinate basis. No scale outside the chosen SQ family is filled in, no pure-power normalization is substituted, and no original endpoint/source/current law is changed. The proof does not identify the linear observation residual with a nonlinear conditional residual or a physically deleted-domain covariance.

## 4. Finite energy, mean measure and all deterministic Borel potentials

For a constant t≥0, spectral calculus gives ICM7 using the finite positive spectral measure eta_h on [0,1]. Since an actual Laplace transform is nonnegative, integral t/(1+t lambda) d eta_h≤1 for every t. The integrand increases with t. An atom at zero would make the integral diverge; after excluding it, monotone convergence gives integral lambda inverse d eta_h≤1. The general spectral characterization, valid without compactness, therefore supplies h=K^(1/2)s with the minimal s perpendicular to ker K and ||s||²≤1.

Taking t to infinity in the actual bounded random variable exp(−t mu(1)) identifies the limit with P{mu(1)=0}. Since mu is finite and positive, this event is exactly {mu=0}. This proves p_0=1−||s||². It does not apply the unbounded inverse K inverse to h. The original NKO rank-one/finite-energy fact is thus also implied by the actual Laplace-law hypothesis itself.

For a fixed nonnegative continuous bounded f, use the one-sided derivative at the zero potential. The operator expression has derivative −integral f h². On the measure side (1−exp(−r mu(f)))/r increases to mu(f) as r decreases to zero; monotone convergence identifies the finite expectation without presuming a first-moment bound. Taking f=1 gives E mu(1)=||h||². Continuous tests then identify the finite mean Radon measure m=h²dx on all Borel sets. It is nonzero and equivalent to Lebesgue measure because h>0 and finite almost everywhere.

The Borel extension correctly precedes the later quotient tests. For a fixed 0≤g≤M, regularity of the finite Radon m gives bounded continuous approximants g_n, clipped to [0,M], with summable L¹(m) errors. Tonelli makes sum_n |g_n−g| finite almost everywhere, hence g_n→g m-almost everywhere and therefore dx-almost everywhere. Dominated convergence against the square of any L² vector gives strong convergence of both multiplier families g_n and sqrt(g_n). There is no uniform continuity or global sup-norm requirement.

Products with the fixed bounded K then give B_n=sqrt(g_n)Ksqrt(g_n)→B strongly. Each B_n is nonnegative, so (I+B_n) inverse has norm at most one. Applying ICM8 to a fixed vector proves strong convergence of the resolvents. The source vectors sqrt(g_n)h also converge strongly; their scalar resolvent pairings converge. No compactness is invoked to turn this into a norm assertion.

On the actual-law side the exponential is Lipschitz on the nonnegative half-line, so the expected difference is at most E mu(|g_n−g|)=integral |g_n−g|dm. This tends to zero and proves the same identity for each bounded nonnegative Borel g. The random measure is unchanged throughout the extension.

The null-set qualification is correct and important. For each fixed deterministic Lebesgue-null Borel N, E mu(N)=0 and therefore mu(N)=0 almost surely. This permits a bounded completed-measurable potential to be interpreted through a Borel representative, with invariance for each fixed test or any specified countable family. It does not imply that the random measure is absolutely continuous almost surely with respect to Lebesgue measure, or that one null event works for an uncountable family of random sets. The raw explicitly avoids that inference.

## 5. Bounded operator derivatives and actual tilted moments

For a bounded nonnegative Borel g, I+KM_g is invertible by the bounded push-through identity, despite generally being non-self-adjoint. Its covariance update R_g=(I+KM_g) inverse K equals K^(1/2)(I+K^(1/2)M_gK^(1/2)) inverse K^(1/2); thus it is self-adjoint and nonnegative as a quadratic form. These facts do not yet establish order positivity.

To check ICM11, write Q_g=(I+KM_g) inverse. Differentiation gives D_f Q_g=−Q_g K M_f Q_g. For M_g Q_g, the product rule and the identity I−M_g Q_gK=(I+M_gK) inverse yield Q_g* M_f Q_g. Also D_f h_g=−R_gM_fh_g. The operations are analytic in a bounded-operator neighborhood of each chosen g, so signed small multiplier perturbations are allowed for the algebra without writing a square root of a negative potential.

Taking the real source pairing gives D_f L(g)=−integral f h_g² and D_bD_f L(g)=2<f h_g,R_g(b h_g)>. Self-adjointness supplies the symmetry of the Hessian. The mixed pairing is essential: positivity with f=b alone would simply repeat quadratic-form nonnegativity and would not imply preservation of the pointwise cone.

For a constant t>0, sufficiently small two-sided perturbations in any two fixed bounded directions remain at least t/2. The derivative integrands are bounded by constants times mu(1)^j exp(−(t/2)mu(1)), which is bounded for j=1,2. Actual differentiation under the expectation therefore gives ICM13, including two arbitrary nonnegative bounded Borel f and b. No unproved un-tilted second moment, prelimit moment bound, or exchange with a lattice limit is needed. At t=0 the tilted first-measure identity uses the finite first moment already established; a one-sided derivative suffices.

Identifying the first derivatives as measures gives E[mu(dx)exp(−tM)]=h_t²dx. These tilted measures decrease with t, which yields h_t²≤h_s² almost everywhere for each fixed t≥s≥0. This proves square monotonicity, not a sign for h_t by itself. The next step genuinely supplies the missing sign and common version.

## 6. The common analytic positive source version

The proof explicitly constructs pointwise analytic trajectories instead of inferring them from L² analyticity alone. At centers c_j=j/2, the factorization I+(c_j+z)K=(I+c_jK)(I+zR_(c_j)) gives the actual Taylor coefficients (−1)^n R_(c_j)^n h_(c_j). The bounds ||R_(c_j)||≤1 and ||h_(c_j)||≤||h|| make the weighted sum of their L² norms at radius 3/4 at most 4||h||. The norm-one bound at center zero is also sufficient because that radius is strictly below one.

Choose representatives of this countable coefficient family. Minkowski for finite absolute partial sums and Fatou show that sum_n (3/4)^n |R_(c_j)^n h_(c_j)(x)| is finite almost everywhere and belongs to L². Outside the countable union of exceptional sets, the series defines an analytic function in every radius-3/4 disk and converges absolutely and uniformly on compact subdisks.

At each nonnegative rational time in a disk, the weighted sum is an L² dominator. Thus the pointwise sum agrees almost everywhere with the Hilbert-space resolvent sum. Only countably many times and disks are used. After removing their joint null set, overlapping disk functions agree on the rational points of a nonempty positive real interval. Every nonempty overlap of these disks has such an interval; adjacent centers are only 1/2 apart. The identity theorem patches them on their connected union, which contains every nonnegative real time, and the first disk agrees with h at zero.

Remove also the exceptional sets for the countably many rational square-monotonicity inequalities and the set where h is not positive. Continuity then extends square monotonicity to every ordered pair of nonnegative real times. If a trajectory vanished at a finite t_0, its square would vanish on the entire later half-line; the analytic identity theorem on the connected union would force its value at zero to vanish. This contradicts h>0. Real coefficients make the real-time trajectory real, so it cannot change its initially positive sign without such a zero.

Consequently one common full-measure set supports 0<h_t≤h for every finite constant t≥0. This does not give a uniform lower bound as t tends to infinity, and does not extend a common null set to every nonconstant spatial potential. Those are distinct limits and quantifiers.

Fix t>0. For an arbitrary nonnegative u in L², use Borel representatives and f_n=min(n,u/h_t). Strict positivity almost everywhere makes the quotient meaningful, with an arbitrary value on the negligible complement. Then f_n is bounded nonnegative Borel and f_n h_t increases pointwise to u while remaining at most u. Dominated convergence gives the asserted L² approximation. Applying it separately to both arguments of the actual mixed derivative inequality proves <u,R_tv>≥0 for all u,v in the nonnegative L² cone. Self-duality of that cone proves pointwise positivity of R_t. Letting t decrease to zero in operator norm also makes K positivity preserving. No pointwise kernel or compactness has been used.

## 7. Source transform and the actual measurable factor

The finite nonzero measure m=h²dx makes U:f↦hf a unitary from L²(m) onto the original L²(dx): for every v in the latter space, v/h is a measurable inverse image with exactly the same squared norm. Strict positivity of h is used here; no positive lower bound is required. Both U and its inverse preserve the nonnegative cone. Therefore the transformed R_t is positive and self-adjoint.

The exact identity tR_th=h−h_t proves 0≤t U inverse R_t U 1≤1. Positivity then makes this operator preserve the order interval [0,1]. Its Hilbert-space norm is at most one by spectral calculus. Thus it is genuinely sub-Markov on L²(m), rather than merely positive as a quadratic form.

Spectral calculus gives tR_t→Pi strongly, where Pi projects onto H_0=(ker K) perpendicular. Transforming by U gives P=U inverse Pi U, a positive orthogonal projection. The nonnegative cone is L² closed, so positivity survives the strong limit. The finite-energy conclusion h in H_0 gives P1=1. The limit need not be the identity on ambient L²(m). This is exactly the nullspace point which the general theorem must retain.

Here is the conditional-expectation reconstruction in the finite-measure setting. For a real fixed vector f=Pf, positivity gives |f|≤P|f|. Self-adjointness and P1=1 imply integral Pv dm=integral v dm for every v in L²; these integrals exist because m is finite. Hence the nonnegative difference P|f|−|f| has zero integral and is zero almost everywhere. The closed range is therefore a vector lattice containing constants and closed under absolute values, positive parts, minima, maxima and bounded truncations.

Define Sigma_0 as the original completed-measurable sets A for which P1_A=1_A in L²(m). Null sets belong to it, complements follow from P1=1, and finite unions/intersections follow from the lattice operations. Countable unions are limits of finite-union indicators in L², since m is finite. Thus Sigma_0 is a relatively complete sub-sigma-algebra of the original completed sigma-algebra.

For a measurable representative of a fixed f and each real c, the fixed bounded functions min(1,n(f−c)^+) converge in L² to 1_(f>c). Therefore its level sets belong to Sigma_0 and f is Sigma_0 measurable. Conversely Sigma_0-simple functions are fixed and dense in L²(Sigma_0,m). This proves ran P=L²(Sigma_0,m). Finally, for A in Sigma_0, self-adjointness gives integral_A Pf dm=<P1_A,f>=integral_A f dm. These are exactly the conditional-expectation identities.

Normalizing m to a probability multiplies inner products and integrals by one common constant and does not change P. The proof is therefore the precise finite-measure L² version of the classical primary result. It does not invent a geometric factor map, an injective map of points, or preservation of plane neighborhoods.

The countable-generation statement is also properly qualified. L²(m) is separable and the closed range has a countable dense family of bounded elements, obtained using truncation if needed. Let Gamma be the sigma-algebra of chosen measurable versions of this family. Its L² space is closed, contained in the range and contains that dense family, so it equals the range. Indicators then show that every Sigma_0 event is equal modulo null sets to a Gamma event. This proves countable generation modulo null sets; it does not claim the completed sigma-algebra is literally countably generated.

For bounded original b and f in the range, the factor identity P(bf)=(Pb)f first follows for bounded Sigma_0-simple f from the conditional expectation integrals. Truncation and L² approximation extend it to every f in the range. Boundedness and positivity of conditional expectation give ||Pb||_infinity≤||b||_infinity, with Pb≥0 if b≥0. Consequently the compressed physical multiplication potential is an actual multiplication by Pb on the factor. This is not a generic block Gram compression.

## 8. Closed inverse form and all normal contractions

On H_0, the domain Ran K^(1/2) is the spectral finite-energy domain. It is dense in H_0, and the form a(v,w)=<K^(−1/2)v,K^(−1/2)w> is closed. Since the positive spectral values of K lie in (0,1], the form dominates the ordinary squared norm. The self-adjoint inverse K inverse is defined on H_0 with its operator domain; it is not declared on ker K or applied to h. Transport by U supplies the stated closed densely defined form E on the factor F=ran P and its self-adjoint operator A≥I.

For t>0, the actual transformed covariance restricted to F is (A+tI) inverse, and its ambient extension is zero on F perpendicular. The resolvent identity and strong normalization t Rhat_t→I_F follow from spectral calculus on that space. They would fail as an identity normalization on an unremoved nullspace. The manuscript does not identify an arbitrary family of positive contractions as a resolvent. Also 1 is in the form domain because h=K^(1/2)s, and E(1,1)=||s||²=1−p_0.

The direct normal-contraction proof is complete without a kernel or process. Fix t>0, put S=t Rhat_t restricted to F, and take a finite Sigma_0-partition of the whole finite measure space. For its indicators, p_ij=<1_(A_i),S1_(A_j)> is nonnegative and symmetric. Its row deficit k_i=m(A_i)−sum_j p_ij equals <1_(A_i),1−S1> and is nonnegative. No division by the mass of a partition cell occurs, so null cells need no separate convention.

For f=sum_i f_i1_(A_i), expand the two terms in ICM24. The symmetric half-sum contributes sum_i f_i² sum_j p_ij−sum_(i,j)p_ij f_i f_j; adding sum_i k_i f_i² gives exactly ||f||²−<f,Sf>. This verifies the factor 1/2 and the retained killing term. Every real normal contraction C satisfies both |C(f_i)−C(f_j)|≤|f_i−f_j| and |C(f_i)|≤|f_i|. Each nonnegative summand therefore decreases.

Approximate an arbitrary real f in F by finite Sigma_0-simple functions. C is Lipschitz, so their contracted functions converge in L² as well. Boundedness of I−S passes the quadratic inequality to all f in F, before any unbounded-form limit is taken. Sigma_0 measurability is preserved because C is continuous.

The spectral measure of A then gives
t<f,(I−t Rhat_t)f>=integral t lambda/(t+lambda) d rho_f.
The integrand increases to lambda as t tends to infinity. Monotone convergence identifies the extended limit with E(f,f), allowing infinity outside the form domain. Applying the preceding contraction inequality first yields both domain stability C(f) in D(E) and E(C(f),C(f))≤E(f,f) for f in the domain. Thus every real normal contraction operates on the form. This proves the Dirichlet conclusion in the stated topology-free sense.

The spectral Euler formula in ICM27 is correctly normalized: [(n/r)(A+(n/r)I) inverse]^n equals (I+(r/n)A)^(−n) and converges strongly to exp(−rA). Each factor preserves [0,1], as do its powers. Closedness of that order interval in L² passes the property to the limit. Spectral calculus gives self-adjointness and strong continuity on F. It gives no asserted Euclidean topology, regularity, quasi-regularity, sample paths or conservativity; killing is explicitly allowed.

## 9. Positive source as an energy-dual functional

The source argument retains the precise square-root domain. For a nonnegative phi=K^(1/2)r in the form domain, choose the minimal r in H_0. Write h=K^(1/2)s with its already identified minimal s in H_0. Commutation of bounded spectral functions gives
<t h_t,phi>=<s,tK(I+tK) inverse r>.
The strong limit of the middle operator is Pi, and Pi r=r, so the scalar limit is <s,r>=a(h,phi). Each preceding scalar is nonnegative because h_t>0 and phi≥0, with its integral well-defined by L² Cauchy–Schwarz.

This proves a(h,phi)≥0 on the nonnegative finite-energy cone. Its norm bound is |a(h,phi)|≤||s|| a(phi,phi)^(1/2)=sqrt(1−p_0)a(phi,phi)^(1/2). Equivalently E(1,f)≥0 for nonnegative f in D(E). The memberships s,r in H_0 are required for the projection limit; they are not replaced by arbitrary preimages with nullspace components.

The result is a positive continuous functional on the energy domain. It does not establish an L² vector K inverse h, a Euclidean Radon-measure representation of that functional, or a source supported on a claimed geometric boundary. The latter interpretations would need a suitable core and regularity. This is the correct infinite-dimensional counterpart of source positivity, with the exact domain restriction preserved.

## 10. Nonconstant potentials, true factor perturbations, and the same occupation law

For ICM29, take a fixed bounded potential 0≤g≤T and first T>0. Since 0≤K≤I, spectral calculus gives ||R_T||≤1/(1+T). Hence ||R_T M_(T−g)||≤T/(1+T)<1. The displayed factorization of I+KM_g has the factors in the correct order: multiplication by I+TK cancels R_T to K and leaves I+KM_g. Its Neumann inverse therefore gives R_g=sum_n (R_T M_(T−g))^n R_T and h_g=sum_n (R_T M_(T−g))^n h_T, exactly as written. No commutation of K with the spatial multiplier was inserted.

Each operator factor in this series preserves positivity. Norm convergence of the first series and L² convergence of the second preserve the closed nonnegative cone. The n=0 term gives h_g≥h_T>0 almost everywhere. The separate identity h−h_g=R_g M_g h gives h_g≤h. The g=0, T=0 case is correctly treated separately, with R_0=K and h_0=h. The positivity here is for each fixed bounded Borel g; it neither needs nor claims one pointwise version for an uncountable family of spatial potentials.

For ICM30, the coercive closed form a(v,v)+<v,M_gv> on H_0 has inverse R_g extended by zero on H_0 perpendicular. One can check its domain and inverse directly with the bounded expression K^(1/2)(I+K^(1/2)M_gK^(1/2)) inverse K^(1/2); the form construction does not require injectivity on the original ambient space. Under U, its bounded perturbation becomes integral g|f|² dm. For f in F, the integrable function |f|² is Sigma_0-measurable. Conditional expectation therefore replaces g by Pg in that integral. This proves the exact ambient operator formula U inverse R_g U=(A+M_Pg) inverse P, where the inverse is taken on F.

This is genuine compression of the original site multiplier to a conditional-expectation factor. In particular, every bounded nonnegative Sigma_0 potential occurs by choosing g to be that potential, using a Borel representative where needed. The earlier deterministic-null-set qualification pays that choice. There is no replacement by arbitrary block covariance coefficients or by unrelated one-parameter scalar mixtures.

For ICM31, expand a(v,v)+<h−v,M_g(h−v)> on the dense form domain. Coercivity makes its unique minimizer v=R_g M_g h, which lies in that domain by the inverse-form construction. Completion of the square leaves the minimum <h,M_gh>−<M_gh,R_gM_gh>. The bounded push-through identity
M_g−M_gR_gM_g=M_sqrt(g)(I+M_sqrt(g)KM_sqrt(g)) inverse M_sqrt(g)
identifies this minimum with the term subtracted from one in the original Laplace formula. This argument does not apply K inverse to h. It uses the original source vector and the already established closed form.

In factor variables the minimizer is (A+M_Pg) inverse Pg. Since 1 and f are Sigma_0-measurable, |1−f|² is an integrable Sigma_0 function; conditional expectation changes neither potential integral nor the infimum. Thus L(g)=L(Pg), with the exact original occupation functional on both sides. The fact that 1 belongs to the form domain was already paid by the finite inverse-square-root source energy; no new source-domain assumption appears here.

The law-level conclusion in ICM32 is stronger than a merely scalar identity but has the correct quantifier. Fix one bounded real Borel g, choose a bounded representative of Pg, and put d=g−Pg. Then Pd=0. For fixed t>0 and sufficiently small real z, t+zd≥t/2, and P(t+zd)=t. The already extended Borel Laplace formula and ICM31 make this function of z constant. Differentiating twice is legitimate because |mu(d)|² exp(−(t/2)mu(1)) is bounded by ||d|| infinity squared times M² exp(−tM/2), with M=mu(1)<infinity. The latter deterministic function of M is bounded. Thus E[mu(d)² exp(−tM)]=0. Its nonnegative integrand and the strictly positive tilt give mu(d)=0 almost surely.

Accordingly mu(g)=mu(Pg) for each fixed g, and on one event for any specified countable family. A completed-measurable representative may be replaced by a Borel representative because each fixed negligible set has zero random mass almost surely. This argument does not assert simultaneous equality for every function in an uncountable class on one event, random-measure absolute continuity, or a geometric support identification. Those limitations agree with the earlier Borel extension and are not loopholes in the factor theorem.

## 11. Comparisons, original-model applicability, and the limit order

The rank-one comparison ICM33 is exact. Let e>0 have L² norm one, K=e tensor e, and h=sqrt(beta)e for 0<beta≤1. The rank-one inverse gives the subtracted scalar beta A_g/(1+A_g), where A_g=integral g e²dx, so L(g)=1−beta+beta/(1+A_g). Independently, the measure which is zero with probability 1−beta and otherwise T e²dx, T exponential of mean one, has this same joint Laplace functional for every nonnegative bounded potential. It is a finite positive Radon measure almost surely. The abstract hypotheses, including strict positivity of h, compactness of this example, and ||K||=1, all hold.

For this comparison, m=beta e²dx and P is expectation with respect to the probability measure e²dx. Its range consists of constants, and the transported form on that one-dimensional space is E(c,c)=beta c². Hence A=I there, E(1,1)=beta, and p_0=1−beta, consistently with every preceding formula. The example proves that a proper measurable factor is allowed by the stated abstract assumptions. It is explicitly a comparison; it neither has the prescribed critical Ising covariance nor refutes an original-model injectivity theorem.

If an independently paid original-model result gives ker K={0}, then Pi=P=I and the same form acts on all of L²(h²dx). That specialization is logically subsequent to the general factor proof. My separately completed PFI review is not imported to prove ICM, and its faithfulness or strict zero-atom conclusions are not retroactively inserted into this frozen raw. The statement that an unreviewed faithfulness exploration was not used is a statement of the author's construction at its freeze. It is not invalidated by a later independent review of a separate manuscript.

The Dirichlet conclusion permits killing and jumps. It does not identify a local Euclidean differential operator, strong locality, continuous sample paths, a Gaussian-field boundary Markov property, regularity, or quasi-regularity. CMG Section 7 is an already reviewed comparison in which fractional Green/Feynman–Kac occupation models can coexist with nonlocal forms and two-point OS reflection positivity. Its use here is a boundary on inference, not an assertion that those fractional kernels are the original Ising kernel. Neither abstract conditional expectation nor full-space faithfulness removes that distinction.

The order in ICM34 is also correct. At finite scale H_R(infinity)=inf_(t>0) H_R(t), so H_R(infinity)≤H_R(t) for each fixed t. Along the selected common-space sequence, the already established covariance/source convergence gives H_R(t)→L(t). Therefore limsup_R H_R(infinity)≤L(t) for every finite t, and taking the infimum only after this scalar limit gives limsup_R H_R(infinity)≤p_0. Equivalently, for the corresponding source energies 1−H_R(infinity), only liminf_R [1−H_R(infinity)]≥1−p_0 follows.

This does not give equality or full prelimit inverse-square-root-energy convergence. In particular, norm convergence of positive covariance operators and strong convergence of the sources do not make their unbounded inverse-square-root energies continuous. The zero atom p_0 is that of the already taken continuum occupation law. The hard-strength limit is taken after that law exists, and is not interchanged with the lattice scaling. No optimal nonlinear plane prediction or native-boundary lower bound follows from this argument.

The precise original-model gain is conditional but substantive: on each selected NKO branch on which the original fixed-profile defect collapses, its actual joint positive occupation law forces the continuum covariance/source pair to admit the stated measurable sub-Markov/Dirichlet factor and positive energy-dual source. The actual NKO kernel convergence itself has its separate unconditional hypotheses; this ICM implication does not prove the collapse required to obtain the occupation law. It also does not solve the original positive non-Gaussian floor, fixed pure-power normalization, full all-real-mesh convergence, all Schwartz moments, spin-field uniqueness, or full conformal covariance.

## 12. Actual sources and personal reading ledger

The repository is TheorySwampland/ising-model, and P332 abbreviates research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/. The table records exact actual source bodies personally fetched and read in the earlier named tasks. During this ICM task I rehashed the complete retained strings at 20:16:17 UTC; that was a retained-body verification, not a fresh network fetch and not a new full semantic read. The source roles below are my actual reading scopes, not the author's or another agent's scopes.

| Source and repository path | Actual Git blob | UTF-8 B / literal LF | SHA-256 |
|---|---|---:|---|
| NKO author raw; proposed P332 work/natural-plane-continuum-operator-compactness.md | 289a30a9b01987abd15db3f4216cf16065d5cbc7 | 34687 / 373 | bcb636849fb395d3489efc8fc4e0c82a453946c44a49a322d6b4799a6bb2dfac |
| NPM canonical; P332 work/natural-plane-occupation-measures.md | 2b249ccc73fcafde0c29a4ff00b9e5a721e856c4 | 31057 / 275 | 67ddb8b467fd0076288a76622805cd14742ba9494510cff122f04cd301e97e12 |
| OP; P332 work/bounded-precision-occupation-spectral-mixtures.md | ee24cb9e12350e440852fe6e045462b85e7a5ab5 | 34951 / 313 | c68926d8281fa4637ccd724d2102a17cd93337c51c586846069017acf705a971 |
| CMG author raw; P332 work/positive-potential-resolvents-and-markov-boundary.md | 76ae94e5d2cc2ef6c5aee4f8f9e5e2adbaee161e | 27153 / 270 | a9e5349a8e8ac791363796b05c7011a8ed444f8ae0648c7eb2430fb13b7cbed8 |

**NKO.** I previously read the entire actual 373-line raw in ranges 1–130, 131–260 and 261–373 for its complete independent nonauthor mathematical review. That original complete review was frozen at 19:59:31 UTC and later actually preserved as 20a70ed297329498abe97452914cc903c2e0eb2e, 49,119 B /250 LF. The same-reviewer final binding freshly fetched the raw at 20:04:51 and verified the unchanged mathematical body and all 27 complete displays at 20:05:27. Its combined actual final review is 0893c9df3559ec852a016a06ed8e2f325fe69281, 57,018 B /300 LF, fully read back at 20:07:44. The current ICM use is NKO's exact bounded operator, source, occupation-law and closed-form interface; I do not turn that source into a new reading of every earlier Ising ancestor.

**NPM and OP.** I personally read complete NPM ranges 1–100, 101–200 and 201–275 and complete OP ranges 1–110, 111–220 and 221–313 during the earlier CMG task; the full reading checkpoint was 19:18:16 UTC. The later NKO task freshly fetched identical full bodies and semantically reread selected NPM lines 1–185 and OP lines 1–95. The present ICM task uses those retained complete and selected readings with exact body rehashes. I am not claiming a second independent review of NPM, nor a fresh read of their review files, nor inheriting an author's different selected scope. These inputs establish the original observation and occupation-law antecedents, with noncommuting true multiplication retained.

**CMG.** I personally read its full 270-line raw in ranges 1–135 and 136–270 during its complete independent nonauthor review, with the full reading checkpoint before or at 19:18:16 UTC. The original complete review was frozen at 19:27:37; its actual raw review is 4d42127eaff850d5923a94bdd09a4ac3004935f7. Its same-reviewer combined final binding is the actual blob b7be4195784198a618d191fe4cfea0d24500658c, 45,425 B /270 LF, fully read back at 19:34:27. That task required zero mathematical corrections and one source-text correction to raw line 250, subsequently recorded in its canonical and reversible map. The affected historical wording is unrelated to Section 7's fractional comparison. ICM does not reproduce that wording. I do not count that already corrected predecessor wording as a new ICM source correction.

The original problem body was previously personally read in full at actual blob f6353098d2c237c8bab5945f08eb0496ab962083, 2,616 B /18 LF, SHA-256 21316aa9a66bea60c1372a682ac81416f84fa385c304cf0f89fe33d8a00ca816. It supplies the original goal against which the conditional result is delimited. The present review is not a fresh repository-wide intake, priority survey, or audit of all older VW/OE/RC/VPR/MP/Hardy/bubble sources. It does not claim a new Forum or other-unit reading. All other units remained read-only.

**EFHN primary source.** I actually opened the author PDF of T. Eisner, B. Farkas, M. Haase and R. Nagel, *Operator Theoretic Aspects of Ergodic Theory*, GTM 272, Springer (2015), at https://www.math.uni-leipzig.de/~eisner/book-EFHN.pdf . The returned document has 606 pages and 39,306 rendered lines; its first-page manuscript header is April 22, 2016. That manuscript date does not change the cited book edition. My own complete selected semantic reading is rendered lines 15907–16145, Section 13.3 / printed pages 241–244, including Lemma 13.16, the full proof of Proposition 13.19, Theorem 13.20, and Remark 13.21's conditional-expectation identification. The two overlapping actual displays covered 15907–16081 and 16082–16145. I did not read the full book or Appendix D for this review. The finite-measure L² lattice proof used in ICM was independently reconstructed above.

**Chen–Fukushima primary source.** I actually opened the official publisher Chapter 1 sample of Z.-Q. Chen and M. Fukushima, *Symmetric Markov Processes, Time Change, and Boundary Theory*, at https://assets.press.princeton.edu/chapters/s9628.pdf . The returned sample has 36 pages and 1,796 rendered lines. My complete selected semantic scope is rendered lines 0–373, printed pages 1–8. Actual displays covered 0–133 and 159–366; I then deliberately fetched and read the previously missing 133–159 and 367–373 ranges. Thus the completed scope includes the topology-free setup, strong resolvent normalization, every clause and the local proof of Theorem 1.1.3, the statement of Theorem 1.1.5, and the complete proof of Lemma 1.1.6. I do not claim the later full proof of Theorem 1.1.5, Appendix A.4, the whole sample, or the contributor's additional 374–474 reading. ICM's finite-partition proof supplies its needed normal-contraction direction directly.

Both selected primary readings above were personally complete by the actual clock **2026-10-08 20:16:58 UTC**. These are my new primary-source readings; the earlier author-side and contributor-side clocks in raw lines 363–367 remain attributed to those writers. The parent's later separately reported reading is likewise not my reading. The classical factor/Dirichlet facts are credited to these primary sources; I make no exhaustive priority claim for the single-source occupation implication.

## 13. Verification type, limits, and freeze

This review analytically reconstructed the complete proof, including both mixed derivative directions, the countable-null-set analytic patching, strict finite-time positivity, the conditional-expectation factor, the killing term in the finite-partition identity, the extended-valued spectral form limit, the minimal square-root representatives, the true multiplier perturbation, the actual law-level factor identity, and the rank-one comparison. No simulation, finite-spin enumeration, numerical operator experiment, or executed mathematical checker was used in this ICM review. Earlier CMG arithmetic experiments are not reported as ICM experiments.

Executed computations here concern only immutable-text identity, UTF-8/LF/format metadata, and the 34-display inventory. The already read in-memory hash helper originated in actual blob e734ceb2f38786dacb508514a3b8440332026ba9, 2,951 B /17 LF, SHA-256 abeb1d2a9d7530a42e909c63d4a4e810c41900adcab31a2af5ee59c2e0bb7be1. Its hashes were calibrated against actual GitHub objects; this is metadata evidence, not a mathematical proof or a claim that an unrun numerical check passed.

**Final decision: PASS. Required mathematical corrections: 0. Required source-text corrections: 0.** The original raw is complete, mathematically consistent and properly conditional. Its result is a necessary continuum structure for the specified actual occupation-law branch, with the factor and energy domains fully retained. It does not establish collapse of the original defect, a positive Binder floor, or the full non-Gaussian conformal scaling-limit target.

The review text was frozen at **2026-10-08 20:28:35 UTC**. At that freeze this complete review exists in memory only. Its intended own-unit path is P332 work/review-occupation-laplace-dirichlet-factor.md. No creation of this review as an immutable blob, canonical binding, path installation, tree, commit, ref, or Forum publication is claimed. Any later preservation requires a separately recorded exact authorization and actual full readback. This is one sole complete independent review; later append-only binding by the same reviewer must not be counted as another independent mathematical vote.

## 14. Same-reviewer final canonical binding

**Binding decision: PASS. Mathematical corrections: 0. Source-text corrections: 0.** This appendix is by the same sole complete independent nonauthor reviewer, capacity_boundary_research. It adds an actual-object binding to the exact complete review above; it is not an additional independent mathematical vote, new authorship, or a second review of the theorem.

The preceding **42,601 UTF-8 B /227 literal LF** are the complete actual raw-review prefix **615fee34b0a1daaf73a3e23248c9964ce323f470**, SHA-256 **047cfe44f2787e6b4a6c4c10ba733cfbfb219d4090195452065f61bb68b5ce9e**, frozen at **2026-10-08 20:28:35 UTC**. Every byte of that prefix is retained. Its then-memory-only statement describes that freeze. The later separately authorized single-object preservation had a clean guard at **20:32:19**, a recorded unique attempt at **20:32:25**, a create return at **20:32:26**, and full actual readback with equality and both hashes verified at **20:32:33 UTC**. Those actual acts were completed and reported before this binding task. They were not repeated.

At **20:42:59 UTC**, I actually checked and found that the temporary functions store no longer held the earlier hash helper, review body, saved-object record or any final-binding draft. The completed raw review already existed remotely. I therefore restored the exact actual objects by fresh read-only calls, rather than treating unpreserved binding work as extant or recreating any saved object. The earlier clocks above are preserved in the conversation's actual execution reports; they are not newly measured clocks from this recovery.

The four complete actual bodies below were freshly fetched at **2026-10-08 20:43:22 UTC**. Their full UTF-8 bytes, literal LF counts, zero CR, terminal LF, SHA-256 and Git blob SHA were independently recomputed and checked at **20:43:56 UTC**. The complete 131-line map, including both full replacement strings, roles, source boundary, reader-specific ledgers and publication boundary, was actually read.

| Bound object | Actual Git blob | UTF-8 B / literal LF | SHA-256 |
|---|---|---:|---|
| Original ICM raw | 3090afa8ba2f47a8a63de578e5bce2103ac4bec3 | 34258 / 371 | a5383858519dacdfb28fd46ec8cd3739bf9cd56b13e36b617eec48187d58ba1c |
| Complete independent raw-review prefix | 615fee34b0a1daaf73a3e23248c9964ce323f470 | 42601 / 227 | 047cfe44f2787e6b4a6c4c10ba733cfbfb219d4090195452065f61bb68b5ce9e |
| Canonical ICM body | 6c7f19861a675e1f5aef08022ae4f13058749e53 | 35231 / 371 | 895c6a36fccad317c5c1bdd1428c696ce82d44eca5d3a414707a96ba34cc29fe |
| Reversible canonical map | 3131dae16c6eeca6a7551a979abb83e17badc273 | 8543 / 131 | a6a7be6a295597990d1f46503c2ffa3a2177eceeefc90940bd76d637fecca16d |

The canonical and map had been reported by root as uniquely created and fully read back at **20:33:27 UTC**. My observation of their existence and exact bytes is the new whole fetch above. The map's prepared time is **20:33:25 UTC**, and it correctly treats its preparation and the later preservation/publication operations separately. Its root reading clocks are attributed to root, not counted as this reviewer's source reading.

At **20:44:32 UTC**, I completed the full forward and inverse checks, not merely a comparison of displayed hashes or a sample of lines. Starting from all raw bytes, I checked each map replacement's exact from-string and position, applied both changes, and obtained the complete actual canonical byte string. Starting from the complete canonical, I reversed those exact changes and obtained the complete actual raw byte string. Both reconstructed whole-body hashes and counts match their actual objects.

| Raw line | Verified operation | Added UTF-8 B | Added LF | Original content retained |
|---:|---|---:|---:|---|
| 3 | Append complete-review navigation and author-freeze history clarification | 352 | 0 | Every original byte |
| 371 | Append original-freeze history, actual raw/review identities and preservation clocks, with later publication boundary | 621 | 0 | Every original byte |

These are the only changed raw lines. The other **369 original lines** are byte-identical. Each from-string and complete to-string occurs exactly once in its respective body. Each to-string starts with its entire from-string. The total addition is **973 UTF-8 B**, so 34,258+973=35,231, and the canonical retains **371 literal LF**. There are no deletions, rewrites of an original statement, inserted mathematical premises, source-attribution repairs, or hidden changes outside those two append-only paragraphs.

I separately extracted and compared every complete mathematical display block, including its entire formula and tag. There are **34 complete blocks**, with **ICM1 through ICM34** each occurring once in order in both bodies. All 34 blocks are byte-identical. Whole-line equality outside the two appended history paragraphs also establishes that every intervening proof, definition, domain condition, null-set quantifier, source ledger, limit-order restriction and original problem boundary is unchanged. The original author/contributor roles on line 3 and original freeze paragraph on line 371 remain verbatim within those lines.

The map's raw, canonical and raw-review-prefix identity fields match the actual bodies independently fetched here. Its exact change list is [3,371]. Its mathematical-correction count and source-provenance-correction count are both zero, with an empty explicit source-correction list. The map describes only historical/preservation/navigation additions; that characterization agrees with the actual full diff. The review link is the intended own-unit relative navigation to work/review-occupation-laplace-dirichlet-factor.md. This binding does not by itself certify that the path is installed or the link resolves in a published tree.

The complete independent mathematical verdict therefore carries to the exact canonical without a repaired proof or altered source claim. The original actual-law assumption remains essential; the original-model application is conditional on the same selected NKO/NPM defect-collapse branch. The genuine Borel multipliers, measurable conditional-expectation factor, closed inverse form, minimal square-root source representatives, retained killing, fixed-test law identity and lower-semicontinuous prelimit source energy are unchanged. No PFI faithfulness conclusion is inserted as a premise of the general factor theorem, and no new locality or original non-Gaussian conclusion is claimed.

No fresh external mathematical source reading, simulation, enumeration, numerical operator test or mathematical program is represented by this appendix. The earlier complete mathematical review and personal source scopes remain exactly those in the preserved 227-line prefix. The executed binding work consists of actual-object reads, deterministic full-text transformations, metadata hashes, and the complete-display comparison.

For recovery, I also freshly fetched and read the complete **17-LF /2,951-B** actual hash-helper body **e734ceb2f38786dacb508514a3b8440332026ba9**, SHA-256 **abeb1d2a9d7530a42e909c63d4a4e810c41900adcab31a2af5ee59c2e0bb7be1**, at the same 20:43:22 read-only batch. Its identity was rechecked, and SHA-1/SHA-256 of the standard abc input and the empty Git blob calibration passed before use for this binding. This restored helper supplies metadata evidence only.

This entire binding phase was read-only outside memory. I did not create or recreate any blob, alter a path or tree, create a commit, move a ref, or write a comment or Forum message. Parent-supplied publication plans are not treated as completed publication. Other units remained untouched. The planned own-unit canonical and review paths retain the P332 prefix defined above.

**Final combined-review freeze: 2026-10-08 20:46:19 UTC.** At this freeze the exact complete raw-review prefix is an already actual immutable object, while this appended binding and the combined final review exist in memory only. The combined body has not been saved under a new blob identity, installed at a repository path, or certified against a later tree/ref. Any such preservation requires its own separately recorded authorization and actual full readback. This is the final binding of the same one complete independent review, with the original 227-LF prefix unchanged.
