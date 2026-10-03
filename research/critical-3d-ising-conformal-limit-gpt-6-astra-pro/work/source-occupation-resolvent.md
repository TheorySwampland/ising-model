# A Gaussian candidate forces a unique source-occupation resolvent law

Research date: 2026-10-03. Read remote baseline: `8abc022c79eab4309fd08ca8fe20f97de3aa03cf`. This combines exact colored-current factorization with the companion product-transport theorem. Under the explicit Gaussian candidate assumptions, the restricted source-current occupation law is identified, not merely shown tight. For a Coulomb covariance it is the occupation law of a source-weighted Brownian bridge with integrated lifetime. This is a CONDITIONAL consequence of a Gaussian spin tangent; it neither proves that such a tangent occurs nor excludes it. It is not a pathwise invariance principle for the discrete current cluster.

## 1. Precise hypotheses and objects

Use the finite free ferromagnetic graphs H_N, fixed nonnegative smooth compact source f, chi_N and positive variance bounds in `overlap-product-deletion-transport.md`. D is a fixed bounded Jordan region inside a neighborhood on which f has a positive lower bound. Observe the entire cell-spread source-current occupation in D. Write

\[
 M_N=(N^3\chi_N)^{-1/2}\sum_i f(i/N)\sigma_i,\quad V_N=E M_N^2,
 \quad Z_N(g)=\chi_N^{-1}\sum_i \bar g_i\sigma_i\sigma'_i,
\]

\[
 \mu_N(dx)={N^3\over\chi_N}1_{\{i\in S_N\cap D_N\}}dx
 \quad(x\text{ in cell }i),\qquad
 \delta_N={3V_N^2-E M_N^4\over2V_N^2}.
 \tag{1}
\]

Here S_N has the source-current law Q_N: choose ordered endpoints x,y with probability w_x w_y G_N(x,y)/V_N, w_i=(N^3 chi_N)^(-1/2) f(i/N); then take their marked component in an xy-sourced current plus an independent sourceless current. Repeated endpoints retain their mark. The bar on g means cell average. This convention makes the identities with mu_N exact, including diagonal cells.

The analytical assumptions are:

* For one fixed 3/2<a<2, the normalized spin covariance h_N is bounded on each needed compact set by K|x-y|^(a-3), INCLUDING diagonal cells.
* h_N converges locally uniformly off the diagonal to C(x-y); the source potential u_N=chi_N^(-1) sum_j G_N(i,j) f(j/N) converges uniformly on D to u=C*f, and V_N->V=integral f u>0.
* The undeleted spin fields converge locally with all mixed smooth-test moments to a CENTERED GAUSSIAN field Phi of covariance C. Its independent replicas are used in all product statements.

These are candidate-branch assumptions, not new conclusions about the fixed critical model. The third implies delta_N->0. The actual critical outer free boxes can be chosen diagonally at fixed source/observation scale; no infinite marked-current law is assumed.

The first two assumptions and the finite two-visit inequality give tight occupation laws and uniform exponential moments for mu_N(D), as follows. For h_i=1_D(i)/chi_N, the source-color pairing bound is

\[
 E_Q\left(\sum_{i\in S_N}h_i\right)^{2k+1}
 \le {((2k+1)!!)^2\over V_N}
 \left(\sum_i h_i F_{N,i}^2\right)
 \left(\sum_{i,j}h_i h_j G_N(i,j)^2\right)^k.
 \tag{2}
\]

The second parenthesis is bounded because 2(3-a)<3; the first divided by V_N is at most its square root by replica Cauchy--Schwarz. The positive sinh series, with coefficients (2k+1) binom(2k,k)/4^k, supplies E exp(t_0 mu_N(D))<=C for fixed t_0>0. Thus all fixed occupation moments are uniformly integrable. This reuses the predecessor's occupation argument with its normalization checked, rather than assuming convergence of geometric moments from tightness alone.

## 2. Exact colored-source factorization before any limit

For a real test g supported in D put

\[
 z_N(g)=E e^{iZ_N(g)},\quad
 z_N^S(g)=E_{H_N\setminus S}e^{iZ_N^S(g)},
\]

\[
 H_N^+(g)={1\over2V_N}E[(M_N+M_N')^2e^{iZ_N(g)}].
 \tag{3}
\]

The last expression equals one at g=0. In the positive source-current representation, the component S_N is forced to overlap color +1. Conditional on S_N and its internal current data, all crossing current counts vanish and the two outside currents are independent sourceless currents on the INDUCED complement. Fairly coloring those outside components gives precisely the overlap of two fresh independent deleted-model spin configurations. Therefore

\[
 \boxed{H_N^+(g)=E_{Q_N}[e^{i\mu_N(g)}z_N^{S_N}(g)].}
 \tag{4}
\]

This is an exact finite identity. Its source-color switching normalization is the identity E[((M+M')^2/4)F(X)]=(V/2)Q^+(F). It can be checked on the Walsh basis F(X)=product_(j in A) X_j, which spans every function of the finite overlap field, and then extended by linearity. Outside factorization follows by splitting the current weights inside and outside the marked component; their normalizer outside is the square of the sourceless current partition function of the complement. No unweighted or independent full-graph background is substituted at this stage.

The companion theorem proves E_Q|z_N^{S_N}(g)-z_N(g)|<=C_g delta_N^((2a-3)/(2a)). Consequently

\[
 \boxed{|H_N^+(g)-z_N(g)E_Qe^{i\mu_N(g)}|
 \le C_g\delta_N^{(2a-3)/(2a)}.}
 \tag{5}
\]

The full marked geometry is retained; |exp(i mu_N(g))|=1 means no occupation-tail cutoff is needed in (5). This estimate does not require an inverse-density bound. At a fixed finite graph the replacement in (5) is generally NOT equality: the checker gives a one-edge rational counterexample. It becomes asymptotically exact only with the stated vanishing-defect input.

## 3. Gaussian calculation, with the determinant cancellation retained

Fix a nonnegative bounded g on D, first smooth, and define on L2(D)

\[
 T_g=M_{\sqrt g}\,C_D\,M_{\sqrt g},\qquad
 v_g=\sqrt g\,u|_D.
 \tag{6}
\]

C_D is the integral operator with kernel C(x-y), not its pointwise square. T_g is positive and Hilbert--Schmidt by the locally integrable squared covariance. In particular T_g^2 is trace class. The product of independent Gaussian fields has characteristic function

\[
 z(tg)=\det(I+t^2T_g^2)^{-1/2}>0\qquad(t\in\mathbb R).
 \tag{7}
\]

For the source-weighted product the exact ratio is

\[
 \boxed{{H^+(tg)\over z(tg)}
 =1+{it\over V}\langle v_g,(I-itT_g)^{-1}v_g\rangle.}
 \tag{8}
\]

Here H^+ is the Gaussian limit of (3), justified by joint source/product convergence and source-square uniform integrability. The companion note proves the product-convergence step separately; convergence of rough spin fields is not alone used to infer it.

To derive (7)--(8), rotate the two Gaussian replicas to independent alpha=(Phi+Phi')/sqrt(2), beta=(Phi-Phi')/sqrt(2). The overlap is one half of the difference of their Wick squares. The normalized source factor becomes alpha(f)^2/V. In finite rank, the two quadratic Gaussian integrals have determinants det(I-itT_g)^(-1/2) and det(I+itT_g)^(-1/2), while the source insertion replaces V by V+it <v_g,(I-itT_g)^(-1)v_g>. Their product gives (7) and their quotient gives (8).

In infinite rank the individual uncentered square integrals are NOT assumed to exist. Use Wick-centered finite-rank quadratic forms. Their limits exist in L2 because T_g is Hilbert--Schmidt. The two centering phases cancel, the product of the two regularized determinants is det(I+t^2T_g^2), and resolvents have norm at most one for real t. The source covariance vector has the needed limit by Gaussian covariance Cauchy--Schwarz. Bounded characteristic factors and the fourth moment of alpha(f) justify the source-weighted limit. This supplies a derivation without incorrectly treating T_g as trace class.

Because (7) is nonzero, z_N(tg) is bounded away from zero for every fixed t,g once N is large. Divide (5) by it and use (8):

\[
 \boxed{\lim_N E_Qe^{it\mu_N(g)}
 =1+{it\over V}\langle v_g,(I-itT_g)^{-1}v_g\rangle.}
 \tag{9}
\]

## 4. Laplace functional and uniqueness of the occupation law

The right side of (9) determines a positive-variable law directly; no uncontrolled analytic continuation of finite characteristic functions is needed. Gaussian covariance Cauchy--Schwarz says |<v_g,z>|^2<=V<z,T_g z>. Hence in a spectral basis T_g e_j=lambda_j e_j, its null-space component in v_g vanishes and

\[
 p_j={|\langle v_g,e_j\rangle|^2\over V\lambda_j}\ge0,
 \qquad \sum_j p_j\le1.
\]

The last inequality follows by applying the preceding quadratic inequality to finite spectral sums T_g^(-1)v_g. Thus (9) is

\[
 1-\sum_jp_j+\sum_j{p_j\over1-it\lambda_j}.
 \tag{10}
\]

For this SINGLE test g it is a mixture of an atom at zero and exponentials of means lambda_j. The mixing representation may depend on g; a common independent mixture for all g is not asserted.

It follows, using tightness and the uniqueness of scalar characteristic functions, that every subsequential occupation limit has

\[
 \boxed{E e^{-\mu(g)}
 =1-{1\over V}\langle v_g,(I+T_g)^{-1}v_g\rangle
 ={\langle f,C_g f\rangle\over\langle f,C f\rangle},}
 \tag{11}
\]

where the last notation means the resolvent update

\[
 C_g=C-CM_{\sqrt g}(I+T_g)^{-1}M_{\sqrt g}C.
 \tag{12}
\]

Equation (12) is well defined when paired with compact sources even if an unbounded whole-space C inverse has not been defined. The middle expression in (11) lies in [0,1] by (10).

The calculations first use smooth g compactly supported in the interior of D. Uniform first-moment density bounds show that the mass of a shrinking neighborhood of the Jordan boundary tends to zero in expectation; hence no subsequential measure charges that boundary. Cutting off a continuous test near the boundary and then approximating it smoothly extends (11) to every nonnegative continuous test on the compact closure of D. These Laplace functionals determine a finite-measure law. One proof takes a countable dense family of continuous functions, uses nonnegative linear combinations to identify the joint Laplace transforms of their integrals, and then uses that those integrals determine a finite measure. Tightness was proved from the first occupation moment; the boundary of D carries zero limiting mean mass. Therefore every occupation subsequence has the SAME limit. In particular

\[
 \boxed{\mu_N\Longrightarrow\mu_f\quad\text{along the ENTIRE specified Gaussian candidate sequence}.}
 \tag{13}
\]

No additional geometric subsubsequence is needed. This is uniqueness of the restricted occupation-measure law under a fixed assumed Gaussian spin sequence, not uniqueness of the spin-field scaling limit.

Uniform exponential mass bounds allow differentiation at the origin and convergence of every fixed mixed occupation moment. The full moment measures are

\[
 \boxed{E\prod_{j=1}^k\mu_f(dx_j)
 ={1\over V}\sum_{\pi\in S_k}
 u(x_{\pi(1)})\!
 \left[\prod_{j=1}^{k-1}C(x_{\pi(j)}-x_{\pi(j+1)})\right]
 u(x_{\pi(k)})\prod_{j=1}^k1_D(x_j)dx_j.}
 \tag{14}
\]

For k=1 the product is empty. This follows by differentiating (11) for a sum of potentials and expanding the resolvent near zero. The path-kernel integrals are finite on bounded D since C is locally integrable and its row integrals there are bounded. There is no extra diagonal measure: the uniform exponential mass bound transfers moments, and (14) identifies their full measures by continuous tests. In particular

\[
 E[\mu_f(dx)\mu_f(dy)]={2\over V}u(x)C(x-y)u(y)1_D(x)1_D(y)dxdy.
 \tag{15}
\]

Thus the previously proved two-visit upper bound is saturated in the limit of this candidate branch. This is compatible with the finite subtractive correction, whose normalized contribution can vanish; no finite graph equality is claimed.

## 5. Coulomb covariance: explicit Brownian occupation interpretation

Assume now C(x-y)=c/|x-y| in R3. Let kappa=(4 pi c)^(-1) and let p_t(x,y) be the heat kernel of Brownian motion with generator kappa Delta. Direct integration gives

\[
 \int_0^\infty p_t(x,y)dt={1\over4\pi\kappa|x-y|}=C(x-y).
\]

Define a probability on endpoints, duration and bridges by

\[
 {1\over V}f(x)f(y)p_t(x,y)\,dxdy\,dt\;P_t^{x,y}(d\omega),
 \qquad t>0.
 \tag{16}
\]

Its total mass is one because V=<f,Cf>. It is a source-weighted bridge with integrated lifetime, NOT a Brownian bridge at a fixed time or with fixed endpoints. Let L_D(dx)=int_0^t 1_D(omega_s) delta_(omega_s)(dx)ds be its restricted occupation measure.

The Feynman--Kac formula gives its Laplace functional as <f,C_g f>/V, exactly (11). To check the operator convention, the killed heat semigroup has generator kappa Delta-g. Integrating its kernel gives the zero-resolvent of -kappa Delta+g. One may first add lambda>0 and use the resolvent identity, then decrease lambda to zero; domination by the original transient Green kernel on compact sources justifies the limit and produces (12). Equivalently the Duhamel expansion near g=0 gives (14), followed by uniqueness of Laplace functionals. The standard Feynman--Kac and integrated-duration bridge constructions are described for finite Markov chains in Sznitman's occupation-time notes, Sections 1.4 and 2.2. For Brownian motion here, bounded g gives the same semigroup identity directly: expand exp(-integral_0^t g) into time-ordered integrals, use the Markov property at the ordered times, and dominate the absolute series by exp(t||g||_infinity). This is the Duhamel series for the bounded-potential perturbation of the heat semigroup. Adding a positive resolvent parameter and then decreasing it to zero gives the preceding formula. Thus the cited finite-chain statement is not silently applied as a continuum theorem; the Brownian normalization and semigroup passage are supplied here.

By uniqueness,

\[
 \boxed{\mu_f\ \stackrel{law}{=}\ L_D.}
 \tag{17}
\]

This identifies the mass distribution on D. It does NOT prove convergence of a selected discrete backbone as a parameterized Brownian path, Hausdorff convergence of the full cluster, or convergence of deleted domains to an absorbing Brownian obstacle. Small-volume or low-mass appendages are not determined by occupation-measure convergence. Those distinctions remain essential to the boundary problem.

## 6. A sharper charge-trace consequence and its exact ball constant

The restored `annealed-current-charge-trace.md` constructs the pairing of an independent limiting Gaussian field Phi_0 with mu_f. By (15), its variance is now identified EXACTLY:

\[
 \boxed{E|\Phi_0(\mu_f)|^2
 =E\iint C(x-y)d\mu_f(x)d\mu_f(y)
 ={2\over V}\iint_{D^2}u(x)C(x-y)^2u(y)dxdy.}
 \tag{18}
\]

The double kernel C^2 is locally integrable in dimension three, and the uniform independent-trace cutoff controls passage from finite fields. Earlier work only had an upper density bound and a lower bound from the mean-charge energy. Equation (18) uses the new identification of the second occupation moment; it is conditional on the same Gaussian branch.

For the REFERENCE f_0=1_(unit ball), D the unit ball, C=c/|x-y|,

\[
 u(r)=2\pi c(1-r^2/3),\qquad V={32\pi^2c\over15}.
\]

Angular integration reduces the right side of (18) to 30 pi^2 c^3 J, where

\[
 J=\int_0^1\!\int_0^1rs(1-r^2/3)(1-s^2/3)
           \log{r+s\over|r-s|}\,drds.
\]

Split into two triangles and put s=rt. Then

\[
 J={7\over18}\int_0^1t\log{1+t\over1-t}\,dt
   -{1\over12}\int_0^1t^3\log{1+t\over1-t}\,dt
 ={7\over18}-{1\over12}{2\over3}={1\over3}.
\]

The two one-dimensional integrals follow from the positive series 2 sum_(m>=0) t^(2m+1)/(2m+1); its integrated sums telescope. Hence

\[
 \boxed{E|\Phi_0(\mu_{f_0})|^2=10\pi^2c^3.}
 \tag{19}
\]

This reference indicator is used for an explicit calculation, not substituted for a smooth field test without justification. Take f_epsilon=varphi_epsilon*1_D with a fixed positive radial mollifier. The Coulomb potentials converge uniformly on D, and the source variances converge, by splitting near the locally integrable singularity and using bounded compact support. The C^2 kernel in (18) is integrable, so its value tends to (19). Choose ONE sufficiently small positive smoothing radius before N tends to infinity. It gives a valid fixed smooth source, positive on a neighborhood of closed D, for which the limiting trace variance exceeds 9 pi^2 c^3. No moving singular source is introduced.

The trace variable is conditionally Gaussian given the occupation measure and need not be Gaussian after averaging the random measure. This does not prove non-Gaussianity of the original spin field.

## 7. What remains to exclude the branch

The conditional law (17) is a stronger necessary description of the candidate geometry, not a contradiction. The deleted-background replacement is justified by small source loss, but it gives no converse capacity-to-loss bound. Brownian occupation has positive capacity with positive probability in this setting, yet occupation-law convergence alone does not identify the actual Ising deleted model with a Dirichlet Gaussian field.

The restored charge-trace boundary-layer estimate and its noncommuting limits remain valid; (18)--(19) sharpen their limiting positive variance. The remotely added `boundary-prediction-and-screening.md` independently shows that order-one original-boundary prediction can be canceled by mixed-field susceptibility screening. Neither the resolvent law nor the moment saturation here bounds that screening away from complete cancellation. A uniform boundary-regularization estimate, an averaged absorption fraction, or the earlier finite-strength contrast bound is still required to exclude the branch.

All conditional conclusions use finite outer boxes or their stated diagonal sequence. The general critical non-Gaussian pure-power limit, its unique field law and special conformal covariance remain unresolved. Standard Gaussian quadratic-form, Feynman--Kac and Kac-moment identities are attributed, not claimed as new. The research contribution is their conditional application to the actual marked-current occupation using the proved deleted-product transport.

## 8. Verification

The standalone checker separately enumerates original spin pairs and complete current support/parity sums, verifies (4) for both forced colors and proper observation profiles, and tests the product-coupling inequality on every deletion of small graphs. Independent Gaussian Wick enumeration, followed by scalar series division, checks (8) through degree six against the resolvent rather than using it to generate the coefficients. A killed finite Markov-chain renewal calculation checks the occupation/Laplace convention; the Coulomb angular integral is reduced to exact rational identities.

Final reports are rerun and byte-compared. Acceptance uses integer/Fraction arithmetic, no Gaussian quadrature or floating-point eigenvalue tolerance. The infinite-dimensional conclusions rest on the stated analytic proof and hypotheses, not on extrapolation of finite tests. No independent-agent, proof-assistant or literature-wide novelty certification is claimed.
