# Local conditional odds and radial return without an outer-volume cost

Unit: **Ising 3.3.9**, batch **10**. Date: **2026-10-09 UTC**. Author: **root**. Status: complete proof draft for designated nonauthor review.

The original non-Gaussian conformal-limit problem remains open. This note compares the actual radial sign marginal with the actual finite Ising law using a real small-field modulus. The cost depends on the source and that modulus, not on the volume of the containing graph. It also supplies the real exponential moments left conditional in RS17, including for arbitrary sufficiently large real pinning strengths.

The positive fields below tilt the sign observable when attached to P_T. A physical field coupled to the continuous coordinate is treated separately through the conditional-radius error. No GHS or Lee–Yang theorem for the radial or sign law is assumed.

## 1. Exact finite model and inherited bounds

Let H be finite, J symmetric with zero diagonal, and
\[
 \sup_x\sum_y |J_{xy}|\le B,\qquad |d_x|\le D,\qquad
 T\ge2(B+D+1),\qquad s=T-D-B.
 \tag{RLC1}
\]
The actual continuous law is
\[
 d\nu_T(\phi)\propto
 \prod_x|\phi_x|^T
 \exp\left[-\frac12\sum_x(T+d_x)\phi_x^2+
                    \sum_{x<y}J_{xy}\phi_x\phi_y\right]d\phi .
\]
Set S=sign(phi), r=|phi|, and let P_T be the actual marginal law of S. The finite zero-field Ising law with the same J is denoted by mu_J.

Use the constants of the previously proved and independently reviewed [RS](radial-source.md):
\[
 m_2=\frac{T+1}{s},\qquad
 \epsilon_T=\frac{1+D+B m_2}{T-D}+\frac1s,\qquad
 \delta_T=2\epsilon_T+\epsilon_T^2+\frac1s .
 \tag{RLC2}
\]
They depend only on B,D,T, with epsilon_T and delta_T bounded by C_{B,D}/T.

For every real symmetric K with absolute row sums at most B, the positive-orthant radial law
\[
 I(K)^{-1}\prod_x r_x^T
 \exp\left[-\frac12\sum_x(T+d_x)r_x^2+
                     \sum_{x<y}K_{xy}r_xr_y\right]dr
\]
has
\[
 |E_Kr_x-1|\le\epsilon_T,\qquad
 \operatorname{Var}_{K,\ell}(c\cdot r)\le\|c\|_2^2/s
\]
where the mean estimate is for the untilted radial law; only the variance estimate holds under every real linear tilt ell. In particular,
\[
 |E_K(r_xr_y)-1|\le\delta_T\quad(x\ne y).
 \tag{RLC3}
\]
The covariance estimate in RLC3 follows by Cauchy–Schwarz from the two coordinate variance bounds. These are RS3 and RS6 and the calculation preceding RS18. Their proofs allow signed K, which matters for the interpolation below.

Only this local, uniform estimate is reused. The old global bound on the oscillation of the full sign Hamiltonian is not needed.

## 2. A single sign flip changes the remainder locally

For a sign configuration sigma write K_sigma,xy=J_xy sigma_x sigma_y and define
\[
 R(\sigma)=\log I(K_\sigma)-\sum_{x<y}J_{xy}\sigma_x\sigma_y-\log I(0).
\]
Then
\[
 P_T(\sigma)=
 \frac{\exp R(\sigma)}{E_{\mu_J}\exp R}\,\mu_J(\sigma).
\]
For sigma^x obtained by flipping only the spin at x,
\[
 \boxed{\quad
 |R(\sigma^x)-R(\sigma)|
 \le2\delta_T\sum_y|J_{xy}|
 \le2B\delta_T .
 \quad}
 \tag{RLC4}
\]

**Proof.** Interpolate linearly between K_sigma and K_sigma^x. Only the incident entries change; their derivatives are -2J_xy sigma_x sigma_y. Every intermediate matrix still has absolute row sums at most B. Differentiating the finite integral gives
\[
 R(\sigma^x)-R(\sigma)
 =\int_0^1\sum_{y\ne x}
   [-2J_{xy}\sigma_x\sigma_y]
   [E_{K_\lambda}(r_xr_y)-1]\,d\lambda .
\]
All finite derivatives are justified by the same uniformly positive quadratic form as in RS. RLC3 proves RLC4. An intermediate K_lambda need not arise from a single sign configuration; the signed-matrix version of RLC3 is exactly what makes this path legal.

Thus, if eta is the configuration away from x,
\[
 \frac12\log
 \frac{P_T(S_x=+1\mid\eta)}{P_T(S_x=-1\mid\eta)}
 =\sum_y J_{xy}\eta_y+a_x(\eta),\qquad
 |a_x(\eta)|\le\varepsilon,\quad
 \varepsilon=B\delta_T .
 \tag{RLC5}
\]
The finer site-dependent bound delta_T sum_y |J_xy| is also valid. There is no boundary-size or total-volume factor in this conditional statement.

RLC4–RLC5 hold for signed J as well. From now on assume **J_xy>=0**; the order comparison uses this additional hypothesis.

## 3. Actual small-field Ising brackets

For a real vector zeta, define the actual sign tilt
\[
 P_{T,\zeta}(d\sigma)
 =\frac{e^{\sum_x\zeta_x\sigma_x}}{E_{P_T}e^{\sum_x\zeta_xS_x}}P_T(d\sigma),
\]
and let mu_{J,zeta} be the corresponding finite Ising law. Then
\[
 \boxed{\qquad
 \mu_{J,\zeta-\varepsilon{\bf1}}
 \preceq P_{T,\zeta}
 \preceq \mu_{J,\zeta+\varepsilon{\bf1}} .
 \qquad}
 \tag{RLC6}
\]
The symbol means ordinary stochastic order for all increasing functions on the finite sign space. Zeta may have either sign. This is a statement about normalized probability laws.

Here is a finite coupling proof, including a simultaneous coupling needed later. The probability of +1 for a spin in local field b is
\[
 p(b)=\frac{1+\tanh b}{2}.
\]
It is increasing in b. If lower configurations are coordinatewise below the P configuration, RLC5 and J>=0 imply that their Ising heat-bath probabilities at field zeta-epsilon are no larger than the P probability. The analogous assertion holds above P at field zeta+epsilon.

Update the same uniformly chosen site in all processes, using the same independent uniform random number for their heat-bath decisions. These orders are preserved. The state space is finite; a Cesaro average of the joint chain has a stationary limit. Each marginal chain is irreducible and has its stated, strictly positive Gibbs probability as its unique stationary law. This proves RLC6.

No monotonicity of the unknown correction a_x as a function of eta, and no attractive specification for P_T itself, is required. The two bounding Ising chains are attractive, which is sufficient for the preserved inequalities.

At zeta=0 one can run **four** processes at once:
\[
 \sigma^-\le S\le\sigma^+,\qquad
 \sigma^-\le\sigma^0\le\sigma^+,
 \tag{RLC7}
\]
with marginals mu_{J,-epsilon}, P_T, mu_J, and mu_{J,+epsilon}. Start inside this set of inequalities and use the same update rule. The set is preserved for the same reason, so a stationary joint law exists.

The simultaneous construction is important: two separate stochastic-order couplings would not on their own provide a coupling between S and sigma^0.

## 4. A weighted coupling bound in the actual source scale

Take a nonnegative source w on H and any reference V>0. Put
\[
 W=\sum_x w_x,\quad Q=\sum_x w_x^2,\quad
 X=\frac{M_S}{\sqrt V},\quad
 Y=\frac{M_{\sigma^0}}{\sqrt V},\qquad
 v=\frac{\operatorname{Var}_{\mu_J}(M_w)}V,
\]
\[
 \alpha=\frac{E_{\mu_{J,\varepsilon{\bf1}}}M_w}{\sqrt V}\ge0 .
 \tag{RLC8}
\]
Global sign reversal identifies the negative-field magnetizations with the negatives of the positive-field ones. From RLC7,
\[
 |M_S-M_{\sigma^0}|
 \le\sum_x w_x(\sigma_x^+-\sigma_x^-).
\]
Consequently the actual four-process coupling satisfies
\[
 \boxed{\quad E|X-Y|\le2\alpha .\quad}
 \tag{RLC9}
\]
For a signed source b the same proof uses |b| on the right.

This bound involves the weighted magnetization in a finite Ising law at an explicitly specified real field. It is not a presumed total-variation or density-ratio estimate. For example, the full measures may remain far apart in total variation when H is large.

## 5. Uniform real exponential moments without a radial GHS assertion

The ordinary Ising GHS inequality, applied along the nonnegative field path
epsilon*1+t w, gives, for t>=0,
\[
 \operatorname{Var}_{\mu_{J,\varepsilon{\bf1}+t w}}(M_w)
 \le\operatorname{Var}_{\mu_J}(M_w).
\]
Integrating this actual second derivative proves
\[
 E_{\mu_{J,\varepsilon{\bf1}}}
   e^{rM_w/\sqrt V}
 \le \exp(\alpha r+v r^2/2),\qquad r\ge0.
\]
Now use the upper stochastic bracket for the increasing exponential. P_T and mu_J are both globally sign symmetric, so for every real r,
\[
 \boxed{
 L_X(r)\le e^{\alpha|r|+v r^2/2},\qquad
 L_Y(r)\le e^{v r^2/2}.}
 \tag{RLC10}
\]
The lower bound L_X(r),L_Y(r)>=1 follows from zero mean and Jensen. The term alpha|r| is a bound, not a claim of a cusp in either finite pressure.

In particular, bounded alpha and v provide all fixed exponential moments uniformly in H. A bound on the variance alone for P_T has not been substituted for this step.

## 6. A quantitative complex-transform comparison

For R>=0 and every |z|<=R,
\[
 \boxed{
 |L_X(z)-L_Y(z)|
 \le2R\sqrt{\alpha}\,
 \exp\left\{\frac{\alpha(2R+1)}2+
                   v(2R+1)^2\right\}.}
 \tag{RLC11}
\]
All transforms are actual entire functions. The assertion does not locate their zeros.

To prove it on the coupling from RLC7, let D_0=|X-Y| and U=|X|+|Y|. Then
\[
 |e^{zX}-e^{zY}|\le R D_0e^{RU}.
\]
Cauchy–Schwarz with the nonnegative weight D_0 and RLC9 give
\[
 E D_0e^{RU}
 \le (2\alpha)^{1/2}
      (E D_0e^{2RU})^{1/2}
 \le (2\alpha)^{1/2}
      (E e^{(2R+1)U})^{1/2},
\]
because D_0<=U and U<=e^U. For q>=0, ordinary Cauchy–Schwarz and RLC10 imply
\[
 E e^{qU}
 \le
 (E e^{2q|X|}E e^{2q|Y|})^{1/2}
 \le2e^{\alpha q+2v q^2}.
\]
Substitute q=2R+1. This also covers alpha=0: RLC9 then makes X=Y on the coupling.

Thus alpha_N->0 with bounded v_N transports the normalized sign and original Ising transforms locally uniformly on the full complex plane. Every fixed moment difference tends to zero. This can be seen either from Cauchy's integral formula or directly by uniform exponential integrability on the coupling.

## 7. Return the continuous source and pay only its source-norm error

On the original radial probability space define
\[
 X_\phi=\frac{\sum_x w_x\phi_x}{\sqrt V},\qquad
 a=\frac{\epsilon_T W}{\sqrt V},\qquad
 b=\frac{Q}{sV}.
 \tag{RLC12}
\]
The four-process coupling can include this continuous variable: conditionally on its S coordinate, sample the exact positive-orthant radius law and set phi=S r. The resulting phi marginal is precisely nu_T. This construction preserves all three Ising marginals and the sign coupling.

The actual conditional mean g=E(M_phi|S) obeys
\[
 |g-M_S|\le\epsilon_T W,\qquad
 E(e^{h(M_\phi-g)}\mid S)\le e^{h^2 Q/(2s)}.
\]
Hence RLC10 supplies the previously conditional RS17 input:
\[
 \boxed{\quad
 L_{X_\phi}(r)\le
 e^{(a+\alpha)|r|+(b+v)r^2/2},\qquad r\in\mathbb R .
 \quad}
 \tag{RLC13}
\]
It holds for every real T in RLC1, without an even-integer restriction. The argument assigns no Lee–Yang property to the continuous measure.

For completeness, applying the proved RS14 complex remainder with this normalization yields
\[
 \begin{split}
 \sup_{|z|\le R}|L_{X_\phi}(z)-L_Y(z)|
 \le{}&
 e^{(a+\alpha)R+(b+v)R^2/2}
       \left(2R^2 b\,e^{R^2b}+R a\,e^{Ra}\right)\\
 &+2R\sqrt\alpha\,
    e^{\alpha(2R+1)/2+v(2R+1)^2}.
 \end{split}
 \tag{RLC14}
\]
The first line compares nu_T with its own sign marginal; the second line compares that sign marginal with mu_J. This is a comparison of the same continuous and discrete sources in the same reference normalization.

A sufficient condition for local uniform entire-transform transport is
\[
 a_N\to0,\qquad b_N\to0,\qquad \alpha_N\to0,\qquad
 \sup_N v_N<\infty .
 \tag{RLC15}
\]
The source-radius L^2 and fixed L^p bounds themselves remain those of RS9–RS10. Together with RLC9 and uniform exponential moments, they provide couplings giving convergence in every fixed L^p after normalization. For the sign/Ising portion one may interpolate the L^1 convergence with any uniformly bounded higher moment; this statement does not assert an unproved L^2 rate from RLC9 alone.

## 8. Entire windows and actual real-field responses

Suppose, for simplicity, v<=1 and a,b,alpha<=1. Put
\[
 e_N=a_N+b_N+\sqrt{\alpha_N}.
\]
RLC14 gives the convenient bound
\[
 \sup_{|z|\le R}|L_{X_\phi}(z)-L_Y(z)|
 \le C(1+R^2)e_N e^{4R^2+5R+2}.
 \tag{RLC16}
\]
The same bound covers X in place of X_phi. Therefore, if e_N->0, a sufficient growing disk is
\[
 R_N^2=o\!\left(\log\frac1{e_N}\right).
 \tag{RLC17}
\]
Bounded v with a different constant only changes the fixed coefficient of R^2. This is not an assertion of an optimal window.

All fixed derivatives of the entire transforms also converge on the corresponding real windows: use Cauchy's formula on circles of radius one, applying RLC16 at R_N+1. For an actual real pressure p=log L, define m=p', s_2=p'', and H=tm-p. Since each zero-field probe is symmetric, L(t)>=1 for every real t. The identities
\[
 p'=\frac{L'}L,\qquad
 p''=\frac{L''}L-\left(\frac{L'}L\right)^2
\]
and RLC10/RLC13 bound the remaining factors by exp(C(R_N+1)^2). The difference bounds are still a polynomial times e_N exp(C'(R_N+1)^2), which vanishes under RLC17. Thus actual p,m,s_2,H differences vanish uniformly on these real windows as well.

This uses entire-transform derivatives and positive real denominators. It does not differentiate a pressure inequality, and it does not assume a zero-free complex disk for log L.

## 9. Finite lists of real sources

The positive-source restriction in Sections 4–8 is sufficient for a non-Gaussian probe. A finite-list extension is useful for the original mixed-moment interface.

Let b^(1),...,b^(k) be real sources on the same finite H and choose a nonnegative envelope w with sum_i |b^(i)_x|<=w_x. Apply RLC15 to w and its specified reference V. The four-process coupling is common to all these sources, and each normalized sign/Ising source difference has L^1 norm at most 2alpha(w).

For a real source b, write b=b_+-b_-. Cauchy–Schwarz and the positive-source version of RLC10 show
\[
 E_{P_T}e^{t M_b/\sqrt V}
 \le
 \exp\left\{\frac{E_{\mu_{J,\varepsilon}}M_{|b|}}{\sqrt V}|t|
 +\frac{V_{\mu_J}(b_+)+V_{\mu_J}(b_-)}V t^2\right\}.
\]
The two variances in the numerator sum to at most V_muJ(w), by nonnegative zero-field two-point functions. Thus these signed sources have a uniform exponential bound with variance proxy 2v(w). Their conditional radial errors are bounded by the envelope's a and b.

For bounded sets of k complex parameters, the exponential of the absolute sum is controlled by Hölder from these marginal exponential bounds. Telescope the difference of the two multivariate exponentials, and apply the weighted Cauchy–Schwarz argument of Section 6 to each source difference. This proves local uniform convergence of the joint transforms; multidimensional Cauchy formulas give every fixed mixed moment.

This finite-list statement has an explicit source envelope and RLC15. It does not, by itself, construct a random tempered distribution or prove the full Schwartz quantifiers of the problem.

## 10. The original critical free state supplies a volume-independent modulus

Now take H a finite subgraph of the original cubic lattice, 0<=J_e<=beta_c on nearest-neighbor edges, and a nonnegative finite source w. Define
\[
 m_c(h)=\langle\sigma_0\rangle_{\mathbb Z^3,\beta_c,h},\quad h>0,
 \qquad m_c(0)=0,
 \tag{RLC18}
\]
where h is the coefficient of sum_x sigma_x in the exponent. In the Hamiltonian field convention of ADCS, this is the field h/beta_c.

The standard critical continuity theorem gives m_c(h)->0 as h decreases to zero. Its actual original-model hypotheses hold here: nearest-neighbor ferromagnetism, translation invariance and reflection positivity in dimension three. ADCS equations (1.1)–(1.4) identify the positive-field limit with the plus state, and Corollaries 1.4–1.5 give zero critical spontaneous magnetization. No rate or critical exponent for m_c is imported.

Adding missing vertices and nonnegative edges at positive field increases every site magnetization by GKS. Exhaustion therefore gives
\[
 E_{\mu_{J,\varepsilon{\bf1}}}\sigma_x\le m_c(\varepsilon),
 \qquad
 \alpha\le\frac{W}{\sqrt V}m_c(B\delta_T).
 \tag{RLC19}
\]
This is uniform in H, including its depth beyond the source. If V is the original infinite free-state variance of M_w, the same coupling monotonicity at zero field gives v<=1.

For w_N(x)=f(x/N), with fixed nonzero f>=0 in C_c^infinity, use all sufficiently large real N, n=ceil N and the already proved original-source estimates
\[
 W_N\asymp_f N^3,\quad Q_N\asymp_f N^3,\quad
 V_N\asymp_f N^3\chi_n .
\]
For the unmodified radial model retain d_x=6beta_c at boundary sites, J_e=beta_c on retained edges. Then
\[
 a_N\le\frac{C_f}{T_N}\sqrt{\frac{N^3}{\chi_n}},\qquad
 b_N\le\frac{C_f}{T_N\chi_n},\qquad
 \alpha_N\le
 C_f\sqrt{\frac{N^3}{\chi_n}}\,
             m_c(C_{\beta_c}/T_N).
 \tag{RLC20}
\]
These are actual sufficient errors for RLC14, uniform in every finite containing H. The bound contains no |H|/T_N.

Since m_c(h)->0, choices T_N depending on the source scale alone make all three errors vanish. For example, choose an increasing T_n>=n^8 large enough that m_c(C_beta/T_n)<=n^-8, and set T_N=T_ceil(N). The lower bound chi_n>=1 and RLC20 suffice. This is an existence choice based on the actual modulus; it does not assert a polynomial bound on T_n or assume an equation of state.

The same uniform finite bound passes to any local weak limit of the zero-exterior radial approximants, for each fixed T. Here are the needed limit details, for the unmodified nearest-neighbor interaction and retained diagonal. RLC13 applied to coordinate envelopes gives uniform local exponential moments. Consequently the joint (phi,S,sigma^0,sigma^-,sigma^+) laws are locally tight and admit subsequential limits along an exhaustion, with all fixed source moments uniformly integrable.

There is no atom at zero in any limiting continuous coordinate. Given all other continuous coordinates, the one-site density at x is proportional to |z|^T exp[-(T+d_x)z^2/2+b_x z], where b_x=sum_y J_xy phi_y. For |b_x|<=L and 0<eta<=1, its probability of |z|<eta is at most C_{T,B,D,L} eta^(T+1). Indeed its denominator is bounded below uniformly by the positive zero-tilt integral (by evenness), while its numerator has this explicit bound. The uniform coordinate second moments already proved imply E|b_x|^2<=C_T B^2. Thus the unconditional small-ball probability is bounded by C_{T,B,D,L} eta^(T+1)+C_T B^2/L^2, uniformly in the containing set. First let eta decrease to zero and then L increase to infinity. Portmanteau applied to the open small intervals proves the no-atom claim. The sign map is therefore almost surely continuous at the limit, and the limiting S is the actual sign of phi.

These continuous limits satisfy the original finite-set DLR kernels: the kernel of a bounded continuous function depends continuously on the finitely many neighboring exterior coordinates. On compact sets of those coordinates, RLC1 supplies a common integrable Gaussian bound for its numerator and denominator; the denominator is positive. The finite-volume identities thus pass under local weak convergence against bounded continuous exterior cylinders, and then extend by a monotone-class argument. No uniqueness at fixed T is asserted. The Ising sigma^0 marginal converges to the prescribed critical free state by the ordinary finite free exhaustion. Uniform exponential moments justify passage of the source comparisons and transform bounds in the joint limits.

Thus the hard-pinning return can be performed after the thermodynamic limit and still control growing finite sources under RLC20. No uniqueness of an auxiliary radial Gibbs state at finite T, and no adoption of a radial critical phase boundary, is needed. The assertion is about limits of these finite zero-exterior laws, not an unproved comparison for every possible radial Gibbs state.

## 11. Source-scale consequences and limitations

Under RLC15 the continuous, sign and original finite Ising probes have the same limiting entire transform whenever any one of those limits has independently been established. With v_N->1, their variances tend to one, so using each probe's own standard deviation changes no fixed compact-transform limit.

Zeros are transported by the ordinary Rouche criterion on a specified contour: the RLC14 error must be smaller than the original transform's minimum modulus on that contour. A shared limiting transform is nonzero at the origin. These facts do not prove that a normalized zero stays in a bounded region; a Gaussian limiting transform is compatible with all the estimates.

The new control pays the original sign-law error by a genuine small-field Ising magnetization. It closes RS17 without the old total-volume density cost when RLC20 is paid. It supplies neither a lower bound for the normalized fourth defect nor a quantitative critical equation of state.

In particular, none of the following is inferred:
- a general GHS or Lee–Yang property for the radial family at noninteger T;
- equality of its magnetic boundary with beta_c, or continuity at that auxiliary boundary;
- a fixed original scaling exponent, a full real-mesh field limit or all Schwartz moment limits;
- the OS/clustering package or special conformal covariance.

## 12. Sources, attribution and checks

**RS.** This unit's [radial-source.md](radial-source.md), frozen in publication 98a59e3897681b1ced19ed2774e80101885e71e9, blob c6ef89e45d61e6128df3100fa21e0e5cd4a1a0c7, with [designated review](../msg/review-radial-source.md). The reused parts are the signed conditional variance/mean bounds, the positive-orthant extension already proved there, and RS9–RS14. The global RS18–RS22 volume bound is retained as a valid older result but is not the new proof's input.

**Original source scale.** The existing RS23–RS24, [CCR7](collective-clock-response.md) and [MT29](multi-terminal.md) supply the displayed original-source estimates in their finite/free-state scopes. The two-sided bounds W,Q asymp_f N^3 also follow directly by counting lattice sites in a positive platform of f and its compact support. Those input estimates are not a newly claimed exponent or scaling limit.

**ADCS.** M. Aizenman, H. Duminil-Copin, V. Sidoravicius, Random Currents and Continuity of Ising Model's Spontaneous Magnetization, arXiv:1311.1937v3 (29 June 2014), later Communications in Mathematical Physics 334 (2015), 719–742. Primary: https://arxiv.org/pdf/1311.1937v3. Fresh reading: definitions (1.1)–(1.4), C1–C4, Theorem 1.2, Corollaries 1.4–1.5 and the nearest-neighbor applicability discussion. Critical continuity is an inherited standard input; the historical infinite-current proof was not newly reread in full and no quantitative modulus is claimed from it.

**Peer comparison, not a premise.** Root completely read Ising 3.3.7 [radial-phase.md](https://github.com/TheorySwampland/ising-model/blob/1b13e762a9e22e6ad3301324844fcd07a5fa73c1/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/radial-phase.md), blob f32b8eb45ab8e253c9229f15a6eac0782b6c4221. RP41/RP43 return fixed cylinders by an observed-box cost and boundary magnetization; RP45 remains a missing phase-stability estimate. Its global phase results and historical GC/RE/FSS/Wells ancestry, and its designated review, are not adopted as premises here. The present proof derives its own uniform finite sign comparison.

Root proposed and developed RLC4–RLC20. The finite four-process coupling, actual sign/continuous distinction, signed-source extension and entire real-response arguments are supplied above so the proof can be reviewed without relying on a slogan about stochastic domination.

No new numerical test or old checker was run for this note. The necessary verification is a nonauthor proof audit of the conditional odds, simultaneous coupling, field convention, exponential moments and thermodynamic/source limit order. Its verdict and any corrections are recorded separately.

