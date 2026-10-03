# Macroscopic refresh of sequential source occupations and a persistent microscopic contact discrepancy

Research date: 2026-10-03. Baseline: `96b36c1e3e4794149fd4059c4cee060f1b97f700`. This uses the exact reversible packing law in `sequential-source-packing.md`, not an assumption that independent current clusters avoid each other. Under the same EXPLICIT Gaussian-candidate hypotheses as the occupation-resolvent theorem, the accepted disjoint pair and the stationary pair have independent occupation-measure limits. Yet their microscopic laws stay separated from independent sampling. A positive regularized contact identity locates that discrepancy without equating occupation convergence to a boundary-condition limit.

## 1. Scales, fields and the three pair laws

Retain finite free H_N, chi_N>0, a fixed nonnegative f in C_c^infinity, normalized source weights w_i=(N^3 chi_N)^(-1/2)f(i/N), and 0<v_-<=V_N<=v_+. The compact Jordan observation region D is inside a neighborhood where f>=m>0. Step kernels on the required compact regions satisfy

\[
 h_N(x,y)={N^3\over\chi_N}G_N(i,j)\le K|x-y|^{a-3},
 \quad3/2<a<2,
 \quad\beta={2a-3\over a}>0.
 \tag{1}
\]

The envelope includes diagonal cells. Write q_N for the original marked source-current law, nu_N for its symmetric subprobability of two successive deletions, Pi_N=nu_N/(1-delta_N) for acceptance conditioning, and mathfrak J_N for the stationary law with holding. They were defined in (4), (7), (8) of the companion. Removed graphs keep the original weights on surviving vertices. No new source plateau is assumed at deleted sites.

For a set S, let mu_(N,S) have density rho_(N,S)=N^3/chi_N on its occupied observation cells and zero elsewhere. Let

\[
 Z_N(g)={1\over\chi_N}\sum_i\bar g_i\sigma_i\sigma'_i,\quad
 z_N(g)=E e^{iZ_N(g)},\quad
 H_N^+(g)={1\over2V_N}E[(M_N+M_N')^2 e^{iZ_N(g)}],
\]

\[
 \phi_N(g)=E_{q_N}e^{i\mu_{N,S}(g)}.
 \tag{2}
\]

All replicas in these expressions are fresh replicas of the indicated graph. Conditional on a selected component S, write z_N^S,H_N^{+,S},phi_N^S for the freshly DELETED graph, with the same chi_N and tests. H_N^{+,S} is normalized by V_N^S; when it vanishes its product with a_N(S)=V_N^S/V_N is assigned zero.

The product transport estimate, whose finite proof uses two independent copies of the positive-source FK coupling, is

\[
 E|Z_N(g)-Z_N^U(g)|^2\le C_g\ell_N(U)^\beta
 \quad\text{for every deterministic }U.
 \tag{3}
\]

Its proof bounds the difference by 4 integral |g(x)g(y)| d_U(x,y)h_N(x,y), with 0<=d_U<=2h_N and integral d_U<=C ell_N(U), and balances near/far cutoffs. Thus it applies to a union U=S union T without needing locally uniform covariance convergence on arbitrary deleted domains.

## 2. Finite conditional factorization estimate

The exact colored-component identity holds in each graph:

\[
 H_N^+(g)=E_{q_N}[e^{i\mu_{N,S}(g)}z_N^S(g)],\qquad
 H_N^{+,S}(g)=E_{q_{N,H\setminus S}}
                  [e^{i\mu_{N,T}(g)}z_N^{S\cup T}(g)].
 \tag{4}
\]

This is the actual induced-complement background, not an independent full-graph background. Equation (3) gives

\[
 |H_N^+(g)-z_N(g)\phi_N(g)|\le C_g\delta_N^{\beta/2}.
 \tag{5}
\]

A source-weighted comparison with normalization held at the ORIGINAL V_N is also available:

\[
 \boxed{|a_N(S)H_N^{+,S}(g)-H_N^+(g)|
       \le C_g\ell_N(S)^{\beta/2}.}
 \tag{6}
\]

To prove it, couple two replicas of the original and deleted graphs by the source martingale. Set A=M+M' and B=M^S+(M')^S. Then E(A-B)^2=2V_N ell, ||A+B||_2<=2sqrt(2V_N), and E A^4<=12V_N^2. In the difference of A^2 exp(iZ) and B^2 exp(iZ^S), the change in source square divided by 2V_N is at most 2sqrt(ell); the change in the characteristic factor is at most sqrt(3)(E|Z-Z^S|^2)^(1/2). Use (3) and 0<beta<1. This proves (6) even if V_N^S is very small. It does not divide by that variance.

For any F(S) with |F|<=1, multiplying the second identity (4) by q_N(S)a_N(S)F(S) gives the exact relation

\[
\begin{split}
 &z_N(g)\int\nu_N(dS,dT)F(S)e^{i\mu_{N,T}(g)}
       -H_N^+(g)E_{q_N}F(S)\\
 &=E_{q_N}\{F(S)[a_N(S)H_N^{+,S}(g)-H_N^+(g)]\}\\
 &\quad+\int\nu_N(dS,dT)F(S)e^{i\mu_{N,T}(g)}
                         [z_N(g)-z_N^{S\cup T}(g)].
\end{split}
 \tag{7}
\]

By (6), the first term is at most C_g delta_N^(beta/2). By (3), the nested-loss estimate (17) in the companion, and Holder for a subprobability, the second is at most C_g b(delta_N)^(beta/2), where b(delta)=2delta+2sqrt(15)sqrt(delta). Inserting (5), and writing

\[
 \widehat\nu_N(g_1,g_2)=\int\nu_N e^{i\mu_{N,S}(g_1)+i\mu_{N,T}(g_2)},
\]

yields the finite bound

\[
 \boxed{|z_N(g_2)|\,
 |\widehat\nu_N(g_1,g_2)-\phi_N(g_1)\phi_N(g_2)|
 \le C_{g_2}\,[2\delta_N^{\beta/2}+b(\delta_N)^{\beta/2}].}
 \tag{8}
\]

The error is O(delta_N^(beta/4)) for delta_N tending to zero. No Gaussianity was used in (3)--(8); spatial assumptions and the original defect are the inputs. The estimate is for FIXED bounded tests, with test-dependent constants. It is not total-variation convergence of the two cluster laws or a uniform bound over a singularity-dependent family of tests.

Passing from nu_N to Pi_N contributes at most delta_N/(1-delta_N) to a bounded transform, in addition to dividing the displayed error by 1-delta_N. Passing from Pi_N to mathfrak J_N costs at most 2delta_N in a bounded expectation. The unweighted sequential experiment also has the same limit: it is a mixture of the accepted law and its rejection law with weights 1-delta_N and delta_N, after assigning an empty second component on a zero-variance remainder.

## 3. Conditional independent occupation limits

NOW add the hypotheses in `source-occupation-resolvent.md`: locally uniform separated covariance convergence to C, uniform source-potential convergence to u=C*f, and Gaussian field convergence with all smooth moments. They imply delta_N->0. The existing, rechecked theorem identifies q_N occupations with the unique law mu_f having Laplace functional

\[
 E e^{-\mu_f(g)}={\langle f,C_gf\rangle\over V},\qquad
 C_g=C-C\sqrt g(I+\sqrt g C\sqrt g)^{-1}\sqrt g C.
 \tag{9}
\]

The Gaussian product limit makes the denominator in (8) nonzero. For a real, possibly signed g, use the self-adjoint Hilbert--Schmidt operator C_D^(1/2) M_g C_D^(1/2); its squared operator is trace class and the independent Gaussian product characteristic function is det(I+T^2)^(-1/2)>0. This follows by finite-rank bilinear Gaussian integration and Hilbert--Schmidt convergence. It is the signed-test version of the determinant cancellation already proved in the resolvent note.

Marginals of Pi_N are dominated by q_N/(1-delta_N), so their occupation masses retain uniform exponential moments and their measure laws are tight. Using (8), every subsequential pair has the product characteristic functional of two independent mu_f laws. Continuous nonnegative tests and their finite linear combinations determine finite measures. It follows that

\[
 \boxed{(\mu_{N,S},\mu_{N,T})
 \Longrightarrow(\mu_f^{(1)},\mu_f^{(2)}),
 \qquad\mu_f^{(1)},\mu_f^{(2)}\text{ independent},}
 \tag{10}
\]

under Pi_N, mathfrak J_N, and the unweighted sequential law. No geometric subsubsequence is needed along the SPECIFIED Gaussian candidate sequence. Mixed occupation moments converge by the inherited exponential mass bound (use Holder for joint moments). This does not assert a Gaussian spin tangent exists or that the original spin limit is unique.

For C=c/|x|, each limiting measure is the restricted occupation of the source-weighted integrated-lifetime Brownian bridge with generator (4pi c)^(-1)Delta, exactly as identified in the resolvent note. Thus the candidate would produce independent Brownian occupation laws from successive, microscopically avoiding current components. This is NOT a contradiction: exact microscopic intersection is not continuous under weak convergence of measures.

In fact the discrepancy is quantitative. Under the candidate smooth ball source R_N->R_*>1/2, (15) of the companion implies

\[
 \liminf\|\operatorname{Law}_{\Pi_N}(\mu_{N,S},\mu_{N,T})
              -\operatorname{Law}_{q_N\otimes q_N}(\mu_{N,S},\mu_{N,T})\|_{TV}
 \ge R_*/4>1/8.
 \tag{11}
\]

Both sides of this distance have the SAME weak product limit. The stationary joint law has the same lower limiting distance since delta_N tends to zero. The microscopic distinguishing event is that the two occupied cell sets intersect. No contradiction with weak convergence or with (8) follows.

## 4. An exact positive comparison for smoothed contact

This comparison does not require Gaussianity. For a symmetric nonnegative unit mollifier phi_epsilon, define

\[
 J_{N,\varepsilon}(S,T)
  =\iint\phi_\varepsilon(x-y)\,d\mu_{N,S}(x)d\mu_{N,T}(y).
\]

Write u_N^S(j/N)=chi_N^(-1)sum_k G_N^S(j,k)f(k/N), padded by zero. The single-visit identity in the freshly deleted graph, WITH its changed normalization, says

\[
 a_N(S)E_{q_{H_N\setminus S}}\rho_{N,T}(x)
 ={u_N^S(x)^2\over V_N}.
 \tag{12}
\]

Under the original law E rho_(N,S)(x)=u_N(x)^2/V_N. Consequently

\[
\boxed{
\begin{split}
 0\le E_{q_N\otimes q_N}J_{N,\varepsilon}-\int\nu_N J_{N,\varepsilon}
 ={1\over V_N}E_{q_N}\iint\rho_{N,S}(y)\phi_\varepsilon(x-y)
           [u_N(x)^2-u_N^S(x)^2]dxdy .
\end{split}}
 \tag{13}
\]

Integrals in x,y are restricted to observation cells, with densities zero outside. Positivity follows from GKS with the original nonnegative source. Let u_N<=U on D, as follows from the assumed selected envelope and source bounds. The plateau gives integral_D(u_N-u_N^S)<=V_N ell_N(S)/m; hence

\[
 \text{right side of (13)}
 \le{2U\over m}\|\phi_\varepsilon\|_\infty
                   E_{q_N}[\mu_{N,S}(D)\ell_N(S)].
\]

There is a sharper spatial bound than using only the total mass. Fix ANY d with 0<d<a (d here is a mass-growth exponent, not the ambient dimension). There are random A_(N,d) with a uniform exponential moment such that

\[
 \boxed{\mu_{N,S}(B(x,r))\le A_{N,d}r^d\quad(0<r\le1),
 \qquad E e^{t_d A_{N,d}}\le K_d.}
 \tag{14a}
\]

The supremum covers every center in a fixed compact enlargement, and every spatial scale INCLUDING below the mesh. Here is a proof retaining that detail. For any ball B of radius r, use site weights h_i=N^3 vol(B intersection cell_i)/chi_N in the positive odd occupation-moment identity. Finite pairing gives, for odd n,

\[
 E\mu_N(B)^n\le{(n!!)^2\over V_N}
       (\textstyle\sum_i h_i F_{N,i}^2)
       (\textstyle\sum_{ij}h_i h_j G_{N,ij}^2)^{(n-1)/2}
 \le C^n n! r^{an+3-a}.
\]

The first sum equals integral_B u_N^2 and is at most C r^3; the second equals integral_(B squared) h_N(x,y)^2 and is at most C r^(2a). Both are EXACT cell integrals, also below one mesh spacing. The first inequality follows by forcing the marked component to positive color, expanding the odd color sum (remaining colors are fair), and applying Wick pairing to E[M product sigma_i]. Squaring its n!! nonnegative pairing terms gives the displayed estimate. This is the predecessor's odd occupation argument with cell weights, not a new general current-visitation theorem.

Take the supremum of mu_N(Q)/side(Q)^d over dyadic cubes in a fixed compact enlargement. At level j there are O(2^(3j)) cubes. Its nth moment is bounded by C^n n! times sum_j 2^(-j[(a-d)n-a]), finite and uniformly bounded whenever odd n>=n_d with (a-d)n_d>a. Adjacent dyadic cubes cover every ball with comparable radius; large-scale mass is included. Interpolation between these odd moments gives exponential integrability of this supremum. This proves (14a) without a mesh cutoff or a logarithmic volume loss.

In particular ||phi_epsilon*mu_N||_infinity<=C A_(N,d) epsilon^(d-3). For any 0<=ell<=1 with E ell=delta, Jensen under density ell/delta gives the elementary weighted estimate

\[
 E[A_{N,d}\ell]\le{\delta\over t_d}\log(K_d/\delta).
\]

At delta=0 use value zero. This proves the explicit cutoff bound

\[
 \boxed{0\le E_{q_N\otimes q_N}J_{N,\varepsilon}
                    -\int\nu_N J_{N,\varepsilon}
       \le C_d\varepsilon^{-(3-d)}\delta_N\log(K_d/\delta_N).}
 \tag{14}
\]

In applying the sharper estimate, bound the convolution of the random charge first in (13), then use integral_D(u_N^2-(u_N^S)^2)<=C ell_N. This replaces the preceding cruder bound based on total mass. The exponent 3-d can be ANY number greater than 3-a. This is a POSITIVE CONTACT identity, distinct from a signed field-error estimate, and it retains the actual deleted source potential. If the original potentials converge and delta_N->0, every epsilon_N->0 satisfying epsilon_N^(-(3-d))delta_N log(K_d/delta_N)->0 has

\[
 E_{\Pi_N}J_{N,\varepsilon_N}
 \longrightarrow {1\over V^2}\int_D u(x)^4dx>0.
 \tag{15}
\]

The independent expectation converges at ANY vanishing epsilon_N by L2 convergence of its bounded mean density u_N^2/V_N. Dividing nu_N by 1-delta_N does not change the limit. The exact unsmoothed cell contact under Pi_N is instead zero. Thus (15) gives a quantitative necessary contact boundary layer, not its exclusion.

The same mass-growth estimate also sharpens the restored charge/FK trace error. Let T_N^epsilon pair a separately original field with phi_epsilon*mu_N and W_N^epsilon use the fresh deleted field under its source coupling. The dominated-test estimate gives a conditional error at most C A_(N,d)^2 epsilon^(-2(3-d)) ell_N. Exponential tails, split at a constant times log(K_d/delta_N), give E[A_(N,d)^2 ell_N]<=C delta_N log^2(K_d/delta_N). Therefore

\[
 \boxed{E|T_N^\varepsilon-W_N^\varepsilon|^2
       \le C_d\varepsilon^{-2(3-d)}\delta_N
                         \log^2(K_d/\delta_N).}
 \tag{15a}
\]

The earlier general total-mass proof had exponent six. On the specified Coulomb selector a can be chosen below and arbitrarily close to two; d<a can also approach two, so the exponent in (15a) can be any fixed value greater than two. Its limiting value two is NOT asserted without another argument. The source must be positive on the support of the smoothed test; a fixed buffer around D supplies this for small epsilon. This improves accessible spatial resolutions but still supplies no uniform actual-deleted boundary regularity at every vanishing resolution.

## 5. Independent mutual intersection local time, including the lattice diagonal

Under the Gaussian-candidate hypotheses, put m(x)=u(x)^2/V on D and

\[
 k(x,y)={2\over V}u(x)C(x-y)u(y)\mathbf1_D(x)\mathbf1_D(y).
\]

The two-visit saturation from (9) makes k the EXACT second-moment density of mu_f. It belongs to L2(D squared) by 2(3-a)<3. For two independent limiting occupations define J_epsilon by the same mollified contact as above. Independence gives

\[
 E[J_\varepsilon J_\eta]
 =\langle k,(\phi_\varepsilon\otimes\phi_\eta)*k\rangle.
\]

Translation continuity in L2 therefore defines a nonnegative L2 limit J, the mutual intersection local time, with

\[
 \boxed{EJ={1\over V^2}\int_Du^4,
 \qquad EJ^2={4\over V^2}\iint_{D^2}u(x)^2C(x-y)^2u(y)^2dxdy.}
 \tag{16}
\]

Nonnegativity follows by an almost-sure subsequence of the nonnegative J_epsilon. A positive J requires intersection of the two compact supports: disjoint compact supports have positive distance, making all sufficiently small contacts zero. The second-moment inequality gives

\[
 P(J>0)\ge {R_*\over4},\qquad
 R_*={\int_Du^4\over V^2\|C_D\circ C_D\|_{op}}.
 \tag{17}
\]

The square in this norm is the POINTWISE kernel square. The actual sharper lower bound is (EJ)^2/EJ^2.

This independent contact is also the limit of the unsmoothed lattice intersection. Let k_N=E_q[rho_N tensor rho_N]. The two-visit inequality gives 0<=k_N<=b_N:=2u_N h_N u_N/V_N, with the limit of b_N equal to k. Uniform exponential mass and occupation convergence imply integral k_N->integral k. Thus integral(b_N-k_N)->0. Off the diagonal b_N is uniformly bounded, and on a diagonal tube the squares are uniformly integrable by r^(2a-3). This proves k_N->k in L2, not just weak convergence of moment measures. The same independence calculation now shows, for any deterministic epsilon_N->0,

\[
 E_{q_N\otimes q_N}|J_{N,0}-J_{N,\varepsilon_N}|^2\to0,
 \quad J_{N,0}={N^3\over\chi_N^2}|S\cap T\cap D_N|.
 \tag{18}
\]

Here J_(N,0) means the exact product of the two cell densities. Joint convergence with the occupations follows by fixed smoothing then this error bound. All same-cell terms remain included.

For Pi_N the two occupations are NOT independent at finite N, so the factorization through k_N in (18) is unavailable. Its microscopic J_(N,0) is identically zero, whereas its fixed-smoothed contacts converge by (10) and uniform moments to those of the independent limit. Therefore the two iterated contact limits differ. Proving an analogue of the uniform independent smoothing in (18) for the actual accepted pair would exclude the Gaussian candidate with R_*>0; it is NOT proved here. The exact distance identity identifies the persistent fine-scale dependence which such an estimate must confront.

## 6. Scope and evidence

The checker independently verifies current partition ratios, reversible marginals, exact defect meeting, full complex-phase factorization, two-deletion error algebra, the positive contact identity and independent smoothing algebra. Rational unit complex phases avoid trigonometric rounding. Its finite graphs are not used as evidence for a critical scaling exponent or a Brownian path invariance principle.

All selected-envelope, Gaussian-tangent and moment hypotheses have been retained. Ordinary source clusters, accepted disjoint clusters, stationary resampling pairs, and independent pairs are different laws. The source-occupation resolvent identifies a continuum measure law, not absorbing boundaries of the actual deleted Ising graph. The new positive contact estimate does not furnish a microscopic contact lower bound under Pi or a positive average absorption fraction. The fixed non-Gaussian, pure-power, unique conformal field limit remains unresolved. Evidence is complete derivation, self-review and exact local regression, not independent-agent or proof-assistant certification.
