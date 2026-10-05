# Covariance-matched observation reference: a quartic budget and a sharp ultraviolet calibration

Research date: 2026-10-05. Read remote main: `4cffd84ce257e7b52c2e602d66e2faf26842be87`. Original obligation investigated: O3. The predecessor is read-only. No original obligation is completed.

The direct same-source current comparison A <= 2 delta was attempted again, without a proof or a certified counterexample. Source optimization on 256 small graph instances, and separate one-edge interpolation experiments, were exploratory floating computations only. Their failure to find a counterexample is not registered as a mathematical result. In particular no positive critical response is extracted from them.

After the preceding cubic and quintic estimates, this note tests a genuinely different obstruction in the observation route: the choice of a *white-noise* reference. It instead uses the Gaussian law with the exact finite output covariance. The finite replica integral and entropy identity below are exact. The first non-Gaussian coefficient is controlled on the already available selected critical scales. An independent-spin calibration proves that covariance Hilbert--Schmidt boundedness is not necessary for Gaussian approximation of the complete record. The missing step is a uniform finite-strength remainder for the correlated critical model; it is not supplied here.

## 1. Exact reference and finite replica formula

Let sigma in {-1,1}^m have a globally inversion-symmetric law. It can be the actual marginal of a finite zero-field pair ferromagnet with arbitrarily many hidden vertices. Set G=E[sigma sigma^T], so G_ii=1, and observe

\[
 Y_s=\sqrt{s}\,\sigma+Z,\quad Z\sim N(0,I_m),\qquad
 R_s=I_m+sG,\quad Q_s=N(0,R_s),\quad P_s=\mathcal L(Y_s).
 \tag{1}
\]

The noises are independent of the input. Put L_s=dP_s/dQ_s and use the conventions

\[
 \mathcal E(s)=H(P_s\mid Q_s),\qquad
 \mathcal X(s)=\chi^2(P_s\mid Q_s)=E_{Q_s}(L_s-1)^2.
 \tag{2}
\]

All quantities are finite at each finite m and s>=0. This is an exact covariance match, not an approximate limiting covariance and not a change of the input spin measure. For two independent copies sigma,tau of the ORIGINAL marginal law, define H_s=G(I+2sG)^(-1). Then

\[
 \boxed{1+\mathcal X(s)=
 \frac{\det(I+sG)}{\sqrt{\det(I+2sG)}}
 E_{\sigma,\tau}\exp\!\left\{
 s\sigma^T\tau-\frac{s^2}{2}(\sigma+\tau)^T H_s(\sigma+\tau)
 \right\}.}
 \tag{3}
\]

Proof: p_s(y)=phi(y) exp(-sm/2) E exp(sqrt(s)y^T sigma). In the integral p_s(y)^2/q_s(y), the quadratic precision is 2I-R_s^(-1), which is positive definite. Completing the Gaussian square gives prefactor det(R_s)/sqrt(det(2R_s-I)) and exponent

`-sm + (s/2)(sigma+tau)^T R_s(2R_s-I)^(-1)(sigma+tau)`.

Use R_s(2R_s-I)^(-1)=I-sG(I+2sG)^(-1) and ||sigma||^2=||tau||^2=m to obtain (3). No term, normalization or diagonal self-energy is discarded. This derivation needs neither ferromagnetism nor an asymptotic expansion.

In particular, the potentially large quadratic Gaussian determinant and its replica counterpart must be kept together. Bounding only one of them before cancellation reintroduces the earlier quadratic ultraviolet cost.

## 2. What the matched relative entropy measures

Let m_s(Y)=E[sigma|Y_s=Y] and C_s(Y)=Cov(sigma|Y_s=Y). The Gaussian residual covariance is B_s=G(I+sG)^(-1), and the optimal full-vector linear predictor is sqrt(s)G R_s^(-1)Y. The standard vector I-MMSE identity gives

\[
 \boxed{\mathcal E(s)=\frac12\log\det(I+sG)-I(\sigma;Y_s)
 =\frac12\int_0^s
 E\|m_t(Y_t)-\sqrt{t}G(I+tG)^{-1}Y_t\|_2^2\,dt.}
 \tag{4}
\]

For completeness, Gaussian covariance matching implies H(P_s|Q_s)=h(Q_s)-h(P_s). Also h(P_s)-h(Z)=I(sigma;Y_s). Differentiating the first expression in (4) gives one half of tr(B_s-E C_s), by I-MMSE. Conditional expectation is the orthogonal projection onto all outputs; the linear rule is its projection onto the linear span of those outputs. Their squared difference therefore has covariance B_s-E C_s. Integrate from zero. This is the established I-MMSE relation and elementary projection algebra, not a new information-estimation principle.

The integrand is a TRACE over all observed input coordinates. It is not a fixed macroscopic source. Thus a positive value of (4) alone is not a converse certificate for macroscopic non-Gaussianity. The earlier connected tree-chain obstruction remains relevant. Nor does marginal relative entropy convergence by itself prove a marked-source posterior theorem; joint/marked information still needs control.

## 3. The first non-Gaussian coefficient and a Schatten-four bound

Write U_ijkl=kappa4(sigma_i,sigma_j,sigma_k,sigma_l), with ordered indices and repeated labels included, and ||U||_F^2=sum U_ijkl^2. At EACH FIXED finite input law,

\[
 \boxed{\mathcal X(s)=\frac{s^4}{24}\|U\|_F^2+O_{\mu,m}(s^5),
 \qquad
 \mathcal E(s)=\frac{s^4}{48}\|U\|_F^2+O_{\mu,m}(s^5).}
 \tag{5}
\]

The constants and the neighborhood in this statement are allowed to depend on the finite input. They are NOT claimed uniform over increasing lattice volumes.

Here is a density-level derivation. Express L_s at y=R_s^(1/2)z with z standard Gaussian. Directly,

\[
 L_s(R_s^{1/2}z)=\det(R_s)^{1/2}
 e^{-s z^TGz/2-sm/2}E e^{\sqrt{s}\,\sigma^TR_s^{1/2}z}.
 \tag{6}
\]

Global inversion cancels odd powers of sqrt(s). Expanding through s^2, using R_s^(1/2)=I+sG/2+O(s^2), cancels the s term and gives

\[
 L_s(R_s^{1/2}z)=1+\frac{s^2}{24}\,U:H_4(z)+O_{L^p(\gamma),\mu,m}(s^3),
 \tag{7}
\]

for each fixed finite p. Here H_4 is the standard symmetric fourth Gaussian Hermite tensor. An explicit form of its contraction, useful for repetitions, is

\[
 U:H_4(z)=\kappa_4(z^T\sigma)+12z^TG^2z-6\operatorname{tr}(G^2).
 \tag{8}
\]

Indeed sum_k U_ijkk=-2(G^2)_ij and sum_ij U_iijj=-2tr(G^2), by sigma_k^2=1. The Hermite isometry says E(U:H_4)^2=4!||U||_F^2. Equations (7)--(8) imply the first formula of (5), and the entropy formula follows by expanding L log L and using E L=1.

For the analytic justification, at fixed m the finite exponential sum in (6) and all its required derivatives have bounds by a polynomial in z times exp(C sqrt(s)|z|+C s|z|^2). Inversion symmetry also gives E exp(sqrt(s) sigma^T R_s^(1/2)z)>=1 for real s>=0, furnishing an exponential-quadratic lower bound on L. Choose a sufficiently small s interval depending on m, the input and p. Derivatives of (6), L log L and sqrt(L) are then dominated by integrable Gaussian-exponential functions. Taylor expansion under the integral, including the one-sided value at s=0, is legitimate to any fixed order. This proves the Lp and entropy remainders in (5), but provides no growing-volume uniformity.

For a zero-field pair ferromagnet, ordinary switching/Lebowitz gives

\[
 0\le -U_{ijkl}\le2\min\{G_{ij}G_{kl},G_{ik}G_{jl},G_{il}G_{jk}\}.
\]

Taking the geometric mean of the first two bounds, and summing the resulting four-cycle, yields

\[
 \boxed{\|U\|_F^2\le4\sum_{ijkl}G_{ij}G_{jl}G_{lk}G_{ki}
 =4\operatorname{tr}(G^4).}                              \tag{9}
\]

Thus the leading coefficient in matched entropy is at most tr(G^4)/12. The constant is sharp for independent fair spins: only U_iiii=-2 survive. Equation (9) is a finite tensor bound, not the assertion E(s)<=s^4 tr(G^4)/12 at nonzero s.

## 4. An actual critical-lattice bound on that coefficient

All finite marginal identities above hold directly for the finite observed marginals of the prescribed infinite-volume critical FREE Ising state. Equivalently they follow by free-box exhaustion at fixed observed set. No finite free observation box is substituted for that marginal.

Let I_N=ND intersect Z^3 for a fixed cube D, chi_N=sum_(|x|_infinity<=N)G(0,x), and let U_N be the restricted four-cumulant tensor. Along scales satisfying

\[
 \chi_r/\chi_N\le K_0(r/N)^a\quad(1\le r\le N),
 \qquad 3/4<a<3/2,                                    \tag{10}
\]

define the four-point step kernel on D^4

\[
 \mathcal U_N(x_1,x_2,x_3,x_4)
 =\frac{N^6}{\chi_N^2}
 U_N(\lfloor Nx_1\rfloor,\ldots,\lfloor Nx_4\rfloor).
 \tag{11}
\]

Every cell, including repeated-label cells, is kept. For any fixed nonzero nonnegative compact smooth test f0, its ordinary normalized defect delta_N(f0) satisfies

\[
 \boxed{\|\mathcal U_N\|_2^2=\chi_N^{-4}\|U_N\|_F^2
 \le C\delta_N(f_0)^{(4a-3)/(2a+3)}.}                  \tag{12}
\]

Dependencies and proof: MMS, (10) and fixed-factor susceptibility comparison give k_N(x,y)=N^3 G(floor(Nx)-floor(Ny))/chi_N <= C(|x-y|_infinity+N^-1)^(a-3). This is the envelope reconstructed in the cubic note. Put beta=3-a. On four positions let l1<=l2<=l3 be the ordered edge lengths of a minimum spanning tree. There is a perfect matching with product of pair distances at least l2*l3: remove the longest MST edge, use two cross edges for a 2+2 split, or the largest remaining triple edge and a cross edge for a 1+3 split. The MST cut property supplies the distance bounds. The three current pairings therefore give |mathcal U_N|<=C(l2*l3)^(-beta) almost everywhere. Continuum coincidences have measure zero; their full lattice cells remain in this upper bound.

Choose a fixed positive smooth envelope f1>=1 on D. Positivity of -U4 and the previously proved fourth-defect source norm and translation covers give

`||mathcal U_N||_1 <= D(f1(./N))/(N^6 chi_N^2) <= C delta_N(f0)`.

Only Sections 1--2 of the source-norm proof are needed; its stronger a>3/2 full-posterior theorem is not used. The source variance upper estimate V_N(f0)<=C N^3 chi_N is the usual displacement count and fixed-factor susceptibility comparison.

Cover configurations by finitely many labelled MSTs and edge orderings. Fix the root position and use the three tree displacement vectors as coordinates, a determinant-one linear change. On l2<=epsilon the integral of the squared envelope is at most

\[
 C\int_0^\varepsilon r_2^{5-2\beta}
            \int_{r_2}^{C_D}r_3^{2-2\beta}\,dr_3\,dr_2
 \le C'\varepsilon^{4a-3}.                              \tag{13}
\]

On l2>epsilon bound one factor by C epsilon^(2a-6) and the other by its L1 mass. Thus ||mathcal U_N||_2^2<=C[epsilon^(4a-3)+epsilon^(2a-6)delta_N(f0)]. Balancing at epsilon=delta_N(f0)^(1/(2a+3)), with a fixed upper cap if needed, proves (12). Zero delta is handled directly by the L1 bound.

For the complete Gaussian record at s=alpha/chi_N, let E_N(alpha) be its entropy relative to N(0,I+alpha G_(I_N)/chi_N). The first three right derivatives vanish, and (5), (12) give the exact fourth derivative and its bound:

\[
 \boxed{E_N^{(4)}(0)=\frac{\|U_N\|_F^2}{2\chi_N^4}
 \le C\delta_N(f_0)^{(4a-3)/(2a+3)}.}                  \tag{14}
\]

At a=7/5 the defect exponent is 13/29. Such scales exist unconditionally by the already established two-power selector: critical bubble divergence and MMS imply rho=limsup log chi_n/log n>=3/2; maximize chi_n/(n^a+T_j^(a-b)n^b) for fixed b>2 and suitable T_j to obtain (10) with K0=1. This is a selected-sequence statement, not all-scale regular variation. The earlier selector is credited, not reproved as a new theorem here.

An independent check on the threshold is uniform Schatten-four boundedness of the covariance budget: k_N is dominated by convolution with g(x)=C|x|^(a-3) on a bounded set. For a>3/4, g belongs to L^(4/3), hence g*g belongs to L2. Thus tr[(G_(I_N)/chi_N)^4]=||K_N^2||_HS^2 is uniformly bounded. No Hilbert--Schmidt bound on K_N itself is inferred.

The essential warning is the order of limits. At each N,

`E_N(alpha) = alpha^4 ||U_N||_F^2/(48 chi_N^4) + O_N(alpha^5)`.

Equation (14) controls the coefficient, NOT the displayed remainder uniformly in N. It does not prove that E_N(alpha)->0 at a fixed alpha, nor a new complete posterior theorem.

## 5. A sharp full-record calibration without a bounded covariance HS norm

Now take m independent fair spins; this is a calibration family, NOT the target critical lattice. One output has law p_s=(N(sqrt(s),1)+N(-sqrt(s),1))/2 and matched Gaussian q_s=N(0,1+s). Formula (3) reduces exactly to

\[
 J(s):=\int p_s^2/q_s
 =\frac{1+s}{\sqrt{1+2s}}
 e^{-s^2/(1+2s)}\cosh\!\left(\frac{s(1+s)}{1+2s}\right).
 \tag{15}
\]

Consequently for the COMPLETE m-coordinate record,

\[
 1+\chi^2(P_s^{\otimes m}\mid Q_s^{\otimes m})=J(s)^m,
 \quad \log J(s)=s^4/6-2s^5/3+O(s^6).                  \tag{16}
\]

The single-coordinate Hellinger affinity satisfies

\[
 a(s):=\int\sqrt{p_s q_s}=1-s^4/48+O(s^5).            \tag{17}
\]

To verify (17), whiten q_s as in (6). Its likelihood is 1-s^2 H4(z)/12+O_Lp(s^3). Expand sqrt(L), using E L=1 and E H4^2=24. The same dominated-derivative argument following (8) justifies the integral expansion; no pointwise uniform-small-likelihood assumption is made in the tails.

Equations (16)--(17), the exact product affinity, and TV<=sqrt(chi2)/2 and TV>=1-affinity prove a sharp dichotomy for s_m->0:

\[
 \boxed{m s_m^4\to0\ \Longrightarrow\
       \|P_{s_m}^{\otimes m}-Q_{s_m}^{\otimes m}\|_{TV}\to0,}
\]
\[
 \boxed{m s_m^4\to\infty\ \Longrightarrow\
       \|P_{s_m}^{\otimes m}-Q_{s_m}^{\otimes m}\|_{TV}\to1.} \tag{18}
\]

The convention is TV=(1/2)||P-Q||_1. If m s_m^4->lambda in (0,infinity), affinity tends to exp(-lambda/48), so the distance is bounded away from both zero and one by the usual affinity inequalities. No exact critical-window TV formula is asserted.

For a concrete separation, set s_m=m^(-1/3). The signal covariance is K_m=s_m I, so

`||K_m||_HS^2=m s_m^2=m^(1/3) -> infinity`,

while m s_m^4=m^(-1/3)->0. The complete record is nevertheless close in TV to its covariance-matched Gaussian.

It is simultaneously FAR from the original white-noise reference gamma_m=N(0,I). The statistic sum_i Y_i^2 has mean m(1+s_m) and variance m(2+4s_m) under P, versus mean m and variance 2m under gamma_m. The test threshold m(1+s_m/2) and Chebyshev give errors tending to zero when m s_m^2->infinity. Therefore TV(P,gamma_m)->1. This demonstrates that a divergent quadratic white-noise budget can consist of a covariance change, rather than a surviving non-Gaussian record. The experiment is not at inverse susceptibility of this independent spin system; no critical Ising hypothesis is verified by it.

## 6. Why the exact replica formula does not permit a free DSS shortcut

The right side of (3) is an identity under two original independent spin replicas. Treating its exponential as an auxiliary Gibbs weight creates couplings between and WITHIN the replicas. They need not be ferromagnetic, even though the original model is.

An exact example is a three-spin path with tanh K=1/2 on its two edges and s=1/4. Its covariance and matrix H_s are

\[
 G=\begin{pmatrix}1&1/2&1/4\\1/2&1&1/2\\1/4&1/2&1\end{pmatrix},\qquad
 H_s=\begin{pmatrix}254/407&8/37&32/407\\8/37&22/37&8/37\\32/407&8/37&254/407\end{pmatrix}.
\]

The same-replica coupling newly induced between the two nonadjacent endpoints is

\[
 \boxed{-s^2(H_s)_{13}=-2/407<0.}                       \tag{19}
\]

The two path couplings remain positive: each is K-1/74>0. Thus the induced triangle is frustrated, not even a sign-gauge transform of a ferromagnet. DSS permits arbitrary SIGNS OF EXTERNAL FIELDS while requiring nonnegative pair couplings. It does not apply to this auxiliary replica measure. The ordinary one-replica posterior of coordinatewise Gaussian observations is still a ferromagnet in signed fields; that earlier valid use is not withdrawn.

A bound on the cancelled integral in (3), uniform over critical scales and not destroying its negative quadratic terms, is a substantive missing input. Absolute-value replacement or dropping those terms can restore a large quadratic divergence. The exact reference change is not a proof of the desired fixed-strength bound.

## 7. Research verdict and verification

The useful additions are: an exactly normalized covariance-matched replica expression; an entropy interpretation using the complete nonlinear MMSE; the fourth-order tensor/Schatten-four coefficient bound and its selected critical spatial estimate; and a sharp full-record product calibration showing that HS covariance boundedness is not a necessary approximation criterion. None supplies a scale-uniform positive physical fourth defect, an all-graph factor-two current inequality, or a full critical conformal limit.

The next potentially decisive observation estimate would bound the *finite-strength remainder* after this exact covariance subtraction, and then control marked sources rather than only the marginal record. That is a different problem from computing another fixed polynomial degree. It is not assumed solved here. The direct current route remains the primary original-target obstruction; the failed factor-two searches are not promoted to evidence for a theorem.

The standalone checker uses rational spin probabilities, independent finite replica-series expansion, exact Hermite polynomial norms, rational MST/matching geometry, the product formula, and the explicit negative coupling (19). The fixed-volume asymptotics, the uniform product-family threshold and the actual lattice coefficient estimate rely on the written proofs with their stated quantifiers. Exploratory floating graph searches are stored separately from the exact report. No independent-agent review, proof-assistant certification, full-history certification or literature-priority claim is made. The predecessor and all previous proof bodies remain unchanged.

Primary locators, reused project lemmas and exact scope exclusions are recorded in [the source record](../input/sources/covariance-matched-observation-reference.json).
