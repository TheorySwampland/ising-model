# Susceptibility-controlled transport of the complete Gaussian observation law

Research date: 2026-10-05. Remote baseline: `a4c37a67507c47c07168f750051d51ad120e9670`. This batch follows the locally prepared [cubic-excess proof](cubic-nonlinear-excess.md); publication status is recorded in the conversation package, not inferred from a local commit. Original obligation investigated: O3. The predecessor is read-only and all original obligations remain open.

A finite, coordinatewise Gaussian observation of a pair-ferromagnetic Ising law admits a heat-flow transport from standard Gaussian measure whose Lipschitz constant is controlled by the observed covariance operator, rather than the number of observed spins. Consequently the *complete continuous output law* has a log-Sobolev inequality at every finite signal strength. At inverse-susceptibility strength this is uniform at all critical lattice scales, without a Gaussian-branch or Hilbert--Schmidt premise. It supplies a whole-output upper criterion for nonlinear prediction in terms of a posterior covariance error. It does not provide the independent positive critical response needed to close O3.

The heat-flow construction and transfer of functional inequalities are established methods of Kim--Milman and Mikulincer--Shenfeld, not new methods claimed here. Combining DSS with functional inequalities also predates this project: see Bauerschmidt--Dagallier's Ising log-Sobolev theorem. The specialization below keeps the actual independent-coordinate observation model, reconstructs the flow and all constants, and distinguishes its diffusion from the original Ising Glauber dynamics. Sources and the read scope are in [the source record](../input/sources/gaussian-observation-transport.json).

## 1. The actual likelihood and a uniform log-Hessian bound

Let mu be the zero-field Ising measure on a finite graph with finite nonnegative pair couplings. Let I be a finite observed set of size n; unobserved graph vertices are not deleted. Write G=(E sigma_i sigma_j)_(i,j in I), and let A=diag(a_i), a_i>=0, S=A^2. Observe

\[
 Y=A\sigma_I+Z,\qquad Z\sim\mathcal N(0,I_n),
 \qquad \kappa=\|AGA\|_{\rm op}.                         \tag{1}
\]

Noise coordinates are independent of the spins and of one another. Zero a_i are allowed and correspond to pure-noise coordinates. The reference measure gamma_n is standard Gaussian on the OUTPUT coordinates, not a Gaussian replacement of the Ising input. The output density relative to gamma_n is exactly

\[
 f_A(y)=\exp[-\tfrac12\operatorname{tr}S]\,
          E_\mu\exp[(Ay)\cdot\sigma_I],\qquad E_{\gamma_n} f_A=1.
 \tag{2}
\]

The fixed length identity sigma_i^2=1 and DIAGONAL S are important: the noise likelihood changes the spin model only by real one-site fields h=Ay. A general dense linear readout introduces the additional interaction -sigma^T A^T A sigma/2, so this pure-field argument must not be used for it.

Let P_t be the Ornstein--Uhlenbeck semigroup with generator Delta-y.grad, and put rho=e^(-t). Mehler's formula and (2) give

\[
 P_t f_A=f_{\rho A}.
 \tag{3}
\]

Indeed Gaussian integration contributes (1-rho^2) tr(S)/2, leaving precisely -rho^2 tr(S)/2. If m_h and C_h are the mean and CENTRAL covariance of the original Ising spins under fields h on I, differentiation gives

\[
 \nabla\log P_t f_A(y)=\rho A m_{\rho Ay},\qquad
 \nabla^2\log P_t f_A(y)=\rho^2 A C_{\rho Ay}A.             \tag{4}
\]

DSS Corollary 1.3 (1.4) gives (C_h)_ij<=G_ij for every signed field h, while ferromagnetic association gives (C_h)_ij>=0. For every real vector v,

\[
 0\le v^TAC_hAv\le |v|^TAGA|v|\le\kappa\|v\|^2.
\]

Thus

\[
 \boxed{0\preceq\nabla^2\log P_t f_A(y)
               \preceq e^{-2t}\kappa I_n\quad\hbox{for all }y,t\ge0.}
 \tag{5}
\]

This is a scalar OPERATOR-NORM majorant, not the generally false assertion C_h<=G in Loewner order at arbitrary signed h. Hidden vertices are retained in DSS, and principal covariance restrictions give exactly the matrix used here. Also |grad log P_t f_A|<=rho sqrt(tr S), uniformly in y, at each fixed finite observation set.

## 2. A bi-Lipschitz heat-flow map, without a small-strength restriction

Define v_t=-grad log P_t f_A. The measure mu_t=(P_t f_A) gamma_n satisfies the continuity equation partial_t mu_t+div(mu_t v_t)=0. To check the sign, Gaussian integration by parts gives integral g partial_t(P_t f_A) dgamma=-integral grad(g).grad(P_t f_A) dgamma. Hence the flow

\[
 \dot\Phi_t(y)=v_t(\Phi_t(y)),\qquad \Phi_0(y)=y             \tag{6}
\]

pushes mu_0=law(Y) to mu_t. Its velocity is smooth, globally Lipschitz at finite t, and bounded by e^(-t) sqrt(tr S), so global solutions and smooth inverse maps exist. Uniqueness for the continuity equation follows here from the globally Lipschitz flow; all densities are finite Gaussian mixtures.

For two trajectories, (5) bounds the derivative of their squared distance from above by zero and from below by -2 kappa e^(-2t) times that distance. Consequently

\[
 e^{-\kappa(1-e^{-2t})/2}|x-y|
 \le|\Phi_t(x)-\Phi_t(y)|\le|x-y|.                       \tag{7}
\]

The uniform velocity bound proves uniform convergence of Phi_t as t tends to infinity, for fixed n and A. Its inverse Psi_t is also Cauchy: the tail displacement of the forward flow is at most e^(-t) sqrt(tr S), and Lip(Psi_t)<=exp(kappa/2). The two limits Phi and Psi are inverse bi-Lipschitz maps. The limiting input of Psi_t is gamma_n, since mu_t is the law of rho A sigma+Z and converges to gamma_n. Thus

\[
 \boxed{\Psi_*\gamma_n=\mu_0,\qquad
        \operatorname{Lip}(\Psi)\le e^{\kappa/2},\qquad
        \operatorname{Lip}(\Psi^{-1})\le1.}              \tag{8}
\]

Equivalently |z-z'|<=|Psi(z)-Psi(z')|<=exp(kappa/2)|z-z'|. Zero-field spin flip makes f_A even, the velocity odd, and both maps odd. These are heat-flow maps; they are not asserted to be optimal quadratic-cost transport maps or local functions of the observation coordinates. Products of their Jacobians need not commute or remain symmetric.

Let Ent_mu(F^2)=E_mu[F^2 log F^2]-E_muF^2 log E_muF^2. Pulling the Gaussian Poincare and log-Sobolev inequalities through (8) proves, for smooth F and then by Sobolev closure,

\[
 \boxed{\operatorname{Var}_{\mu_0}F
       \le e^\kappa E_{\mu_0}|\nabla F|^2,\qquad
       \operatorname{Ent}_{\mu_0}(F^2)
       \le2e^\kappa E_{\mu_0}|\nabla F|^2.}              \tag{9}
\]

For even F there is the additional bound

\[
 \boxed{\operatorname{Var}_{\mu_0}F
             \le\tfrac12e^\kappa E_{\mu_0}|\nabla F|^2.} \tag{10}
\]

Indeed F composed with the odd map Psi is even. Its Gaussian Hermite expansion has no degree-one term, so the Gaussian Poincare constant is 1/2 on this subspace. Equations (8)--(10) have no condition kappa<1, no likelihood L2 assumption, and no observation-count prefactor. The elementary one-step curvature bound for mu_0 itself is only Hess(-log density)>=(1-kappa)I; the integrated flow, not positive curvature at time zero, is why all strengths are covered.

The earlier [common-posterior Bochner note](common-posterior-bochner.md) treats a binary-output generator and obtains a positive bound only inside its stated posterior-norm window. The present all-strength statement concerns the complete continuous Gaussian-output law, a different operator and argument. Neither is a bound for critical Ising Glauber dynamics.

The diameter-only Gaussian-mixture estimate would use diam(supp(A sigma))^2=4 tr S, which can diverge with n. Equation (5) instead integrates the susceptibility-controlled norm kappa. The input-specific improvement, not the general transport method, is the useful specialization.

## 3. An upper criterion for the *entire* nonlinear predictor

Take a fixed real source u on I and M=u^T sigma. Its coefficients may have either sign. Define

\[
 R=I_n+AGA,\qquad B=G-GAR^{-1}AG,
 \qquad \ell(Y)=(R^{-1}AGu)^T Y.                         \tag{11}
\]

R is positive definite and B is the Gaussian conditional-covariance comparator. This expression needs no inverse of an infinite covariance operator. At finite positive spin probabilities G is invertible as well, but it is not necessary to use that inverse. Woodbury, or direct multiplication, gives R^{-1}AG=AB. Hence ell is the best linear predictor, since Cov(Y,M)=AGu. With p_u(y)=E[M|Y=y] and r=p_u-ell, total covariance and projection give

\[
 \mathcal N_A(u):=E r^2=u^T[B-E C_{AY}]u\ge0,
 \quad \nabla r(y)=A(C_{Ay}-B)u.                        \tag{12}
\]

Apply (9) to r, whose mean is zero. Cutoffs justify the application to its linearly growing tail. This proves

\[
 \boxed{\mathcal N_A(u)\le
 e^\kappa E\|A(C_{AY}-B)u\|^2.}                          \tag{13}
\]

The left side uses the complete output sigma-field, with no degree truncation and no covariance correction of the target source. The random matrix on the right is the actual posterior connected covariance at the same output. Its mean cannot replace it inside the square. In particular this is not an upper estimate in terms of the original fourth defect alone: new control of this random covariance error is still required.

For scalar intensity A=sqrt(s) I, write B_s=G(I+sG)^(-1), C_s=C_(sqrt(s)Y), and N_s=B_s-E C_s. There is also an exact positive evolution identity,

\[
 \boxed{(I+sG)N_s(I+sG)
       =\int_0^s (I+tG)E[(C_t-B_t)^2]\,(I+tG)\,dt.}       \tag{14}
\]

All matrix squares here are ordinary symmetric-matrix products, not entrywise squares. A direct derivation avoids any commutativity premise for C_t. Use the Brownian observation Z_t=t sigma+W_t, whose sufficient statistic at time t is Z_t and whose normalized version has law sqrt(t) sigma+N. The finite Bayesian weights are proportional to exp(Z_t.sigma-t n/2). The normalized exponential quotient, by Ito's rule, gives dE[a(sigma)|Z_[0,t]]=Cov(a,sigma|Z_[0,t]).dI_t, where I_t=Z_t-integral_0^t E[sigma|Z_[0,r]]dr is the innovation Brownian motion. This can equivalently be checked by the martingale and quadratic-variation identities of the Gaussian increments.

Applying the quotient formula to sigma_i, sigma_i sigma_j, and then the product of the two posterior means, gives dC_t=(third-cumulant noise)-C_t^2 dt. All coefficients are bounded at fixed n, so differentiation of expectations is justified. Thus (E C_t)'=-E C_t^2. Since B_t'=-B_t^2 and N_0=0,

\[
 N_t'=E[(C_t-B_t)^2]-B_tN_t-N_tB_t.
\]

Multiplication by I+tG on both sides and differentiation gives (14); G commutes with B_t, not with C_t. For any fixed u this becomes

\[
 \mathcal N_s(u)=\int_0^s E\|(C_t-B_t)(I+tG)(I+sG)^{-1}u\|^2\,dt.
 \tag{15}
\]

These Bayesian/innovation identities are general finite Gaussian-channel identities, reconstructed for normalization; no literature-priority claim is made. A positive original critical excess would follow from a scale-normalized lower bound for this integral. Neither (13) nor (15) supplies that missing estimate by itself.

## 4. What can and cannot be truncated

For a linear source put F=G|u|. Entrywise DSS and association imply |C_h u|<=F. If p_u is pulled back to standard Gaussian coordinates by the FULL map Psi, then (8) gives

\[
 E_{\gamma_n}|\nabla(p_u\circ\Psi)|^2
       \le e^\kappa\sum_i s_i F_i^2.
\]

Let Pi_<=m be the usual total-degree Gaussian Hermite projection. Its exact Dirichlet identity gives

\[
 \boxed{\|p_u\circ\Psi-\Pi_{\le m}(p_u\circ\Psi)\|_2^2
       \le\frac{e^\kappa}{m+1}\sum_i s_iF_i^2.}           \tag{16}
\]

The projection is in the NONLINEAR, model-dependent transport coordinates. It is not a polynomial of the original readout Y, and it need not depend on finitely many continuum spatial modes. Its number of coordinates still grows with n. A dimension-free degree bound must not be relabeled as microscopic-to-continuum information sufficiency. This quantifier distinction also separates (16) from the earlier square-free native feature identity.

## 5. All-scale application in the specified critical free state

Hold I, A and the finite source fixed, then exhaust Z^3 by free boxes at beta_c. Finite-spin probabilities and the marginal G converge. The local-tilt DSS bounds pass pointwise at every real field by bounded finite sums. Therefore the construction above can be performed DIRECTLY with the limiting finite marginal. All functional inequalities and posterior formulas apply to its actual Gaussian observation law. No finite free graph on I is substituted for that marginal. Only subsequently let I=I_N grow.

Take I_N inside a fixed cube dilated by N, and let chi_N=sum_(|z|_infinity<=N)G(0,z). Positive correlations and the established d>2 sliding-scale susceptibility bound imply

\[
 \|G_{I_N}\|\le\max_i\sum_{j\in I_N}G(i,j)
             \le C_I\chi_N.                            \tag{17}
\]

Only fixed-factor comparisons enter. If 0<=s_(N,i)<=T/chi_N for any fixed finite T, then kappa_N<=C_I T. Thus the entire native Gaussian record satisfies

\[
 \boxed{\operatorname{Ent}_{\mu_N}(F^2)
 \le2e^{C_I T}E_{\mu_N}|\nabla F|^2}                    \tag{18}
\]

at EVERY scale, with the Poincare and even versions from (9)--(10). No pure-power exponent, covariance tangent, strong L2 kernel convergence, or small fourth cumulant is assumed. Equation (18) is a functional inequality for a continuous OBSERVATION-LAW diffusion; it is NOT a volume-uniform log-Sobolev inequality for the original critical Ising Glauber dynamics.

For a fixed real compact smooth probe f, set u_(N,i)=f(i/N)/sqrt(N^3 chi_N), with support inside I_N. The same source-counting argument gives max_i(G|u_N|)_i<=C_f sqrt(chi_N/N^3) and sum_i(G|u_N|)_i^2<=C_f chi_N. Therefore (16) has a uniform right side C_(f,I,T)/(m+1). Again no finite spatial-mode assertion follows.

For homogeneous s=alpha/chi_N and 0<=alpha<=T, (13) gives the particularly relevant criterion

\[
 \boxed{\mathcal N_N(alpha;f)\le
 e^{C_I T}\,\frac{alpha}{\chi_N}
 E\|(C_{N,alpha}-G_{I_N}(I+alpha G_{I_N}/\chi_N)^{-1})u_N\|^2.}
 \tag{19}
\]

If its right side tends to zero, the complete nonlinear posterior mean approaches the best linear prediction for the ORIGINAL fixed smear f at this intensity. No such vanishing, or independent positive lower bound, is established here. The preceding cubic witness lower bound remains valid with its explicitly different corrected source.

## 6. Exact guards and research verdict

For one fair Ising spin and scalar s>0, Y=sqrt(s) sigma+Z has variance 1+s and fourth cumulant -2s^2. It is non-Gaussian although (9) holds with constant e^s. Its log-density Hessian at y=0 is s-1, positive for s>1: the theorem genuinely extends beyond log-concavity of the output. Its posterior variance C_s(y)=sech^2(sqrt(s)y) exceeds B_s=1/(1+s) at y=0 and is nonconstant. Thus neither pointwise C_s<=B_s nor removal of the expectation-of-square in (13)--(15) is valid.

On one ferromagnetic edge with tanh K=1/2 and tanh h=(1/2,-1/2), the actual covariance is [[45,18],[18,45]]/49. The variance of sigma_0-sigma_1 is 54/49>1, its zero-field value. This rejects the false Loewner replacement C_h<=G while preserving the valid norm majorant (5).

For two initially independent spins and ONE dense readout Y=a(sigma_1+sigma_2)+Z, conditioning on y=0 induces coupling -a^2, not zero-field independent spins. At a^2=atanh(1/2), the posterior correlation is -1/2. This is a countercheck to the pure-field likelihood reduction for dense readouts, not a claim that no other transport theorem can cover them.

An exactly Gaussian comparison input of variance v gives the transport multiplier sqrt(1+s v), not its reciprocal. Its forward-flow logarithmic contraction is (1/2)log(1+s v). This checks the direction and the exponent factor in (7)--(9); the Ising proof does not assume a Gaussian input.

The attempted unrestricted deterministic-phase argument and finite numerical searches in this session produced neither a proof nor a certified counterexample; no general phase inequality is registered. The useful new specialization is an all-strength full-observation functional inequality and the posterior-covariance upper criterion. It does not improve the magnitude of the original critical fourth-defect certificate. Independent control of (15) or (19), or a native-current meeting bound, remains necessary. Further transport-constant improvements or larger finite tests should not be substituted for that task.

## 7. Verification boundary

The checker uses exact rational Ising weights and covariance matrices at signed fields, verifies the finite log-Hessian identities and norm bounds, and checks the Bayesian covariance drift and noncommutative algebra in (14). It also checks the Gaussian moment and negative controls above. Symbolic Gaussian integrals are used only for explicitly Gaussian calibrations. Finite tests do not certify the global transport or log-Sobolev inequality; those conclusions follow from the written ODE proof, DSS, and the stated Gaussian inequalities. No independent-agent, proof-assistant, or literature-wide novelty certification is asserted.
