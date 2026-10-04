# Two-terminal covariance control of four-phase Lee--Yang response

Research date: 2026-10-05. Read-only starting main: `4e9fbd51d73bb7cb7abcf54c21f84221c5ef0dac`. Original obligations investigated: O1/O2, through the predecessor's finite-source Lee--Yang normalization route. The concurrent Schur-pinning batch and the predecessor are unchanged. No original obligation is completed.

This bounded investigation obtains a universal finite-support comparison, valid also in the specified infinite critical free state: if at most two nonzero phases occur outside a tested terminal pair x,y, the response ratio at every real characteristic-function zero lies between G_xy and its reciprocal. In particular it covers all response ratios within any four-site nonnegative source, at every ordered zero, on arbitrary ferromagnetic graphs with arbitrary hidden vertices. It does not prove the inverse-covariance cone or the comparison for an arbitrarily large source.

The proof is a two-terminal Schur complement of the already used DSS fourth-cumulant slice, followed by an exact nonnegative decomposition. It gives a stronger all-phase inequality on the indicated support and a useful interpretation by opposite versus aligned terminal pins. The unrestricted version reduces to a precise characteristic-modulus comparison that is NOT established here. The many-site scale-normalization success criterion is therefore still unmet; more finite tests or a constant improvement must not be substituted for that criterion.

## 1. Hypotheses and source boundary

Start with a finite connected zero-field Ising graph with finite nonnegative pair couplings, with its positive-coupling edges connected. Write

\[
 G_{ij}=E\sigma_i\sigma_j,\qquad
 F(\theta)=E\exp(i\sum_j\theta_j\sigma_j),\qquad
 U(x,y,i,j)=\kappa_4(\sigma_x,\sigma_y,\sigma_i,\sigma_j).
 \tag{1}
\]

All phases are real. Spin flip makes F and all its phase derivatives real. Take distinct terminals x,y and put g=G_xy. Finite energy and positive connectivity give 0<g<1. No covariance matrix inverse of the whole graph is used.

The external inputs are finite GKS, ordinary multivariate Lee--Yang, and Ding--Song--Sun (DSS), arXiv:2107.09243v3, Corollary 1.3 (1.4). DSS bounds each connected spin covariance at every real, possibly mixed-sign field by its value at zero field. This was already recorded and used in [field curvature](field-curvature-and-pinning-budget.md). The present proof reconstructs its required consequence. No disputed CJN coupling monotonicity, continuum rotation theorem, covariance convergence or critical exponent is imported. Primary locators and exact version scopes are in [the source record](../input/sources/two-terminal-four-phase-response.json).

## 2. A two-terminal Schur remainder

For this fixed pair the full matrix T_ij=-U(x,y,i,j) is positive semidefinite. Indeed the analytic scalar function h -> Cov_h(sigma_x,sigma_y) has a maximum at h=0 by DSS, and its Hessian at zero is [U(x,y,i,j)]. This argument tests arbitrary signed directions; mere entrywise cumulant signs would not suffice.

On any remaining index set I disjoint from x,y put p_i=G_xi, q_i=G_yi. Repeated-label cumulants give exactly

\[
 T_{\{x,y\},\{x,y\}}=2g\begin{pmatrix}1&g\\g&1\end{pmatrix},
 \qquad T_{I,x}=2g p,\quad T_{I,y}=2g q.
\]

The terminal block is positive definite. Its Schur complement is consequently

\[
 \boxed{S^{xy}_I=T_{I,I}-\frac{2g}{1-g^2}
 [pp^{\mathsf T}+qq^{\mathsf T}-g(pq^{\mathsf T}+qp^{\mathsf T})]
 \succeq0.}                                               \tag{2}
\]

This is a principal-matrix statement about finitely many correlations and not a precision-matrix sign assertion.

There is an exact probabilistic interpretation. Let C^{++}, C^{+-} denote the CENTRAL covariance matrices on I conditional on (sigma_x,sigma_y)=(+,+) and (+,-), respectively, in the same original model. The probabilities of these pin patterns are (1+g)/4 and (1-g)/4. Spin flip gives

\[
 m_i^{++}=\frac{p_i+q_i}{1+g},\quad m_i^{+-}=\frac{p_i-q_i}{1-g},
\]
\[
 E[\sigma_i\sigma_j\mid++]
   =\frac{G_{ij}+E\sigma_x\sigma_y\sigma_i\sigma_j}{1+g},\quad
 E[\sigma_i\sigma_j\mid+-]
   =\frac{G_{ij}-E\sigma_x\sigma_y\sigma_i\sigma_j}{1-g}.
\]

Subtracting the respective mean products proves

\[
 \boxed{C^{+-}-C^{++}=\frac{2}{1-g^2}S^{xy}_I\succeq0.}   \tag{3}
\]

Thus opposite pins at TWO specified terminals leave at least as much variance as aligned pins for every signed linear probe on the remaining sites. This is not a theorem ordering arbitrary many-site pin patterns. Nor is it obtained by applying nonnegative-field matrix GHS along a path of mixed-sign fields. Both pin patterns are actual conditional laws, not zero-field vertex deletion.

## 3. The four-phase inequality and its complete positive decomposition

Define the terminal functional

\[
 \mathcal J_{xy}(\theta)
 =(1+g^2)(F_xF_y-FF_{xy})
       -g(F^2+F_x^2+F_y^2+F_{xy}^2).                     \tag{4}
\]

**Theorem.** If the support of theta outside {x,y} contains at most two sites, then

\[
 \boxed{\mathcal J_{xy}(\theta)\ge0.}                     \tag{5}
\]

There is no restriction on the real values or signs of the four possible phases, and no restriction on the number of unphased hidden graph vertices.

First the functional is invariant under changing theta_x or theta_y. Form the real matrix A=[[F,F_x],[F_y,F_xy]]. Changing theta_x right-multiplies A by a real planar rotation; changing theta_y left-multiplies it by a real planar rotation (possibly transposed according to convention). This uses partial_x^2 F=partial_y^2 F=-F. Both det A and its squared Frobenius norm are preserved, and J=-(1+g^2)det A-g||A||_F^2. Set these two terminal phases to zero for the computation.

Suppose the remaining phased sites are a,b, distinct from the terminals and one another. Use p=(G_xa,G_xb), q=(G_ya,G_yb), r=G_ab, and d=E sigma_x sigma_y sigma_a sigma_b. Put c_a=cos(theta_a), s_a=sin(theta_a), and similarly for b. Direct spin expansion gives

\[
 F=c_ac_b-rs_as_b,\quad
 F_x=-p_as_ac_b-p_bc_as_b,\quad
 F_y=-q_as_ac_b-q_bc_as_b,\quad
 F_{xy}=-gc_ac_b+ds_as_b.                                 \tag{6}
\]

Writing z=(s_ac_b,c_as_b)^T, expansion of (4) gives the EXACT identity

\[
 \boxed{\mathcal J_{xy}(\theta)
 =\frac{1-g^2}{2}\,z^{\mathsf T}S^{xy}_{\{a,b\}}z
       +(d-gr)(r-gd)s_a^2s_b^2.}                         \tag{7}
\]

The first term is nonnegative by (2). GKS applied to sigma_x sigma_y and sigma_a sigma_b gives d>=gr. GKS applied instead to sigma_x sigma_y and sigma_x sigma_y sigma_a sigma_b gives r>=gd. Hence the second term is nonnegative as well. This proves (5), including cosine-zero phases directly, without tangent denominators. With only site a phased the formula reduces to the corresponding diagonal quadratic term; with no other site phased it is zero. Graphs with two or three vertices are therefore included without inventing extra sites.

For clarity, in tangent variables t_a,t_b the quadratic coefficients are

\[
 (p_a-gq_a)(q_a-gp_a),\quad
 (1-g^2)S^{xy}_{ab},\quad
 (p_b-gq_b)(q_b-gp_b).
\]

The middle expression is the coefficient of t_a t_b, not half that coefficient. The final coefficient is (d-gr)(r-gd). The checker verifies (7) both as a formal rational-polynomial identity and from independent spin sums and pin covariances.

## 4. Zero-response consequence, including later zeros

At a real zero F(theta)=0, equation (5) is

\[
 \boxed{(F_x-gF_y)(F_y-gF_x)\ge gF_{xy}^2.}              \tag{8}
\]

If F_y is nonzero it forces

\[
 \boxed{g\le F_x/F_y\le g^{-1}.}                         \tag{9}
\]

Both derivatives are in fact nonzero and have a common sign for a finite-support real zero in the connected model. Here is the required nondegeneracy argument, rather than assuming a generic zero. Ordinary multivariate Lee--Yang gives the trigonometric Rayleigh inequality H_u H_v-H H_uv>=0 for every zero-field edge-deleted model. It follows by using the real multiaffine polynomial E prod(1+i t_j sigma_j), its upper-half-plane nonvanishing, and its bivariate specialization; substituting t_j=tan theta_j and then continuity covers every real phase.

For completeness, the ordinary Lee--Yang input can be reduced from uniform to arbitrary positive edge couplings without using a stronger strict theorem. Choose a uniform coupling J tending to zero and put kappa=atanh(tanh(J)^2). Replace each original edge e by m_e internally disjoint two-edge paths of coupling J, with m_e*kappa tending to K_e. Summing their unphased middle spins induces exactly coupling m_e*kappa on e. The uniform multivariate theorem, specialization of middle-spin fugacities to one by Hurwitz, and then coefficient convergence on the fixed original vertex set give the ordinary nonvanishing statement for K_e. Positive partition coefficients exclude an identically zero limit. The strict nondegeneracy below is proved by the walk argument, not assumed to pass through this approximation.

Restoring a positive edge of coupling K transforms H into F by the hyperbolic edge identity. Substitution yields

\[
 F^2+F_u^2+F_v^2+F_{uv}^2
 \le 2\coth(2K)(F_uF_v-FF_{uv}).                         \tag{10}
\]

Positive normalization constants cancel. With R_u=(F^2+F_u^2)^(1/2), the singular-value bound of [[F,F_u],[F_v,F_uv]] in (10) gives
`R_v(theta+delta e_u)<=coth(K)R_u(theta)` for every real delta, while erasing the phase at u leaves R_u unchanged. Follow a finite positive-edge walk starting at a specified vertex and visiting the entire phase support, erasing each phase on departure. At the end every phase is zero and R=1. Thus the initial R is at least the positive product of tanh(K) along that walk. At F=0 every F_u is nonzero. Equation (10) gives F_uF_v>0 on every edge, so the sign is common. This is the predecessor's local-response argument, reconstructed only for the needed nondegeneracy; its exponentially small walk constant is not used in (9).

For a nonnegative source w with finite support S and any positive zero rho_j of F(rw), define the usual response a_(j,x)=F_x(rho_j w)/(sum_i w_iF_i(rho_j w)). The radial zero is simple by the same-sign assertion. Formula (9) implies:

* If |S|<=4, all terminal pairs x,y IN S satisfy G_xy<=a_(j,x)/a_(j,y)<=G_xy^(-1).
* If |S|<=3, the same holds for any y IN S and any graph vertex x, including hidden vertices.
* If |S|<=2, any pair of graph vertices is covered.

All root indices j are permitted. These statements do not assert positivity of G^(-1)a_j. The predecessor's three-site path at a later zero has a positive response vector outside that inverse cone, while still satisfying the pairwise ratio bounds. The cone and pairwise comparison must remain distinct.

## 5. Exact critical-state passage and the normalization limitation

For the infinite critical free state, hold the finitely many phases, terminals and tested covariance entries fixed and exhaust by finite free boxes. The required expectations are bounded local observables. The matrices in (2)--(3) and all terms in (4)--(8) therefore converge. For distinct fixed terminals 0<g<1 holds by the positive path correlation and finite energy, so the rational denominators cause no problem. The finite walk in the nondegeneracy argument can also be fixed before exhaustion. Thus (5) and (9) hold DIRECTLY at any real zero of the infinite-state finite-support characteristic function; tracking zeros of finite boxes is unnecessary for this passage.

This is a full-lattice statement with arbitrary hidden spins, not a free four-site cell or the assertion that such a cell equals an infinite-state marginal. Classical source ordering or zero velocity may now use the full G_xy comparison for the support sizes stated in Section 4. No fixed coupling, lattice direction or special cube enumeration is required.

For the actual normalization source w_x(t)=psi(e^(-t)x), however, the support grows without bound. The hypotheses of (5) are not uniform replacements for that growing support: two nonzero phases outside a terminal pair is a cardinality condition, not a small-angle condition or four macroscopic smeared regions. Replacing each phase spin by a block magnetization destroys the binary derivative identity used in (6). This batch obtains neither a lattice covariance contraction nor a summable centered Lee--Yang zero flux.

## 6. The unrestricted question in an exact form

For arbitrary remaining phases, let

\[
 \varphi_{++}(\theta)=E[e^{i\sum_{j\ne x,y}\theta_j\sigma_j}\mid++],
 \quad
 \varphi_{+-}(\theta)=E[e^{i\sum_{j\ne x,y}\theta_j\sigma_j}\mid+-].
\]

Spin flip and the two terminal probabilities give, without a support restriction,

\[
 \boxed{\mathcal J_{xy}(\theta)
 =\frac{(1-g^2)^2}{4}
    (|\varphi_{++}(\theta)|^2-|\varphi_{+-}(\theta)|^2).}   \tag{11}
\]

Indeed write the two unnormalized conditional characteristic sums as R_++, R_+-, set A=e^{i(theta_x+theta_y)}R_++ and B=e^{i(theta_x-theta_y)}R_+-, and use spin flip for the other two signs. Then F=2Re(A+B), F_x=-2Im(A+B), F_y=-2Im(A-B), F_xy=-2Re(A-B). Their Rayleigh expression is 4(|A|^2-|B|^2) and their squared-norm sum is 8(|A|^2+|B|^2), proving (11).

Thus the unrestricted extension of (5) is exactly a normalized pinned-characteristic MODULUS order. Equation (3) proves its second-order expansion at the origin, and (7) proves it with two remaining phases. A covariance Loewner order alone does not generally order characteristic-function moduli. No proof of (11)'s nonnegative sign for arbitrarily many remaining phases was obtained here; exploratory numerical searches are not used as a substitute. Even proving that unrestricted comparison would not by itself bound the centered dispersion of all zero velocities on an unbounded geometric scale interval.

An equivalent algebraic formulation uses the positive probability measure

\[
 d\nu_{xy}=\frac{1-g\sigma_x\sigma_y}{1-g^2}\,d\mu,
 \qquad H(\theta)=\frac{F(\theta)+gF_{xy}(\theta)}{1-g^2}.
 \tag{12}
\]

Then E_nu sigma_x sigma_y=0 and

\[
 H_xH_y-HH_{xy}=\mathcal J_{xy}/(1-g^2)^2.                 \tag{13}
\]

Equations (12)--(13) do not say that nu is a pair ferromagnet or that it retains multivariate Lee--Yang. The multiplier subtracts a coupling atanh(g) on the terminal pair, which may create an antiferromagnetic effective edge. Those preservation claims remain unproved. They must not be used to make the reduction circular.

## 7. A Lee--Yang-only countercheck

The ferromagnetic input cannot simply be omitted. On three spins x,y,z take the strictly positive spin-flip-symmetric law

\[
 \mu(s)=\frac18[1+(2/5)s_xs_y+(1/100)s_xs_z+(2/5)s_ys_z].  \tag{14}
\]

Its covariance entries are nonnegative and its multiaffine phase polynomial is P=1-a t_x t_y-b t_x t_z-c t_y t_z, with a=c=2/5, b=1/100. This P is real stable: for t_y=u and t_z=v in the upper half-plane, the only root in t_x is (1-cuv)/(au+bv), and

`Im((1-cuv) conjugate(au+bv))=-(a Im u+b Im v)-c[a|u|^2 Im v+b|v|^2 Im u]<0`.

The usual Mobius relation with fugacities therefore gives multivariate Lee--Yang nonvanishing for (14). At the first zero of the one-site source sigma_z, theta_z=pi/2, however,

\[
 F_x/F_y=b/c=1/40<2/5=g,\qquad
 \mathcal J_{xy}=(b-ac)(c-ab)=-297/5000<0.                 \tag{15}
\]

The missing Ising structure is explicit: G_xz<G_xy G_yz violates GKS. This is NOT a counterexample on a ferromagnetic graph, not a refutation of the unrestricted question there, and not a counterexample to the critical CFT target. It checks that an attempted proof from Lee--Yang location and nonnegative correlations alone would be invalid.

## 8. Verification and route verdict

The checker evaluates exact finite spin moments, both two-terminal conditional laws, rational Schur complements, (7) and (11), and exact zeros engineered on a three-site phase support. Hidden vertices, overlapping cycles, inhomogeneous couplings, repeated derivative labels and cosine-zero phases are included. It separately certifies the formal identity and the Lee--Yang-only countercheck. No floating sign or root solver is used in the published verification.

This is a finite-support advance toward one named normalization input. It does not meet the original many-site convergence criterion. The previously prepared bulk-posterior evidence is restored in a separate publication batch; its Gaussian-branch hypotheses stay explicit, and it is not applied to the rare all-plus records in the concurrent Schur-pinning result. No independent-agent, proof-assistant, or literature-priority certification is claimed. Further work must address the unrestricted normalized modulus order or, preferably, a direct native centered-flux estimate; repeating finite matrix tests alone is not a success condition.
