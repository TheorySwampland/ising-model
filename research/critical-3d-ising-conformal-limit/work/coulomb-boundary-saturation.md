# Coulomb boundary saturation

Written 2026-10-02. A hypothetical Coulomb tangent has no additional macroscopic predictor hidden in the entire microscopic opposite half-space. Exact lattice reflection bounds its conditional-prediction norm from above, while the continuum Coulomb Markov property attains that bound using smooth opposite-half-space smears. This squeeze proves the boundary approximation at this particular Gaussian endpoint, without a plane trace theorem or a selected-scale envelope. After subtracting the actual microscopic conditional mean, every fixed finite collection of positive-half-space smears has a conditional Dirichlet Gaussian limit, even when tested against a varying bounded observable of all exterior spins. This necessary endpoint behavior does not exclude the endpoint.

The model is the exact critical free nearest-neighbor state in [the problem](../input/problem.md). The argument uses the proved [half-space prediction inequality](white-tangent-domain-transfer.md#prediction-from-a-closed-half-space) and [Coulomb tangent identification](gaussian-endpoint-scale-flow.md#one-scalar-saturation-determines-the-field-limit). It is distinct from a generic implication from Gaussian moments to microscopic boundary regression, which the [finite-cell counterexample](boundary-regression-obstruction.md) disproves.

## Setting

Write

\[
\chi_N=\sum_{|x|_\infty\le N}G(x),\qquad
X_N(f)=\frac1{\sqrt{N^3\chi_N}}\sum_x f(x/N)\sigma_x.
\tag{1}
\]

Assume along an arbitrary sequence of integers \(N\to\infty\) that \(X_N\) converges in law and every mixed Schwartz moment to the centered Gaussian field \(\Phi\) with

\[
C(x)=\frac1{I_Q|x|},\qquad I_Q=\int_{[-1,1]^3}|x|^{-1}\,dx.
\tag{2}
\]

For example, the upper-ratio saturation \(\chi_{2N}/\chi_N\to4\) is sufficient by the linked endpoint theorem. No rate of convergence, pure-power amplitude, or selector estimate is assumed.

Put \(H_+=\{x_1>0\}\), \(H_-=\{x_1<0\}\), and \(\theta(x_1,x_2,x_3)=(-x_1,x_2,x_3)\). Let \(f_1,\ldots,f_r\in C_c^\infty(H_+)\) be real and set

\[
U_N=(X_N(f_1),\ldots,X_N(f_r)),\qquad
\mathcal B_N=\sigma(\sigma_x:x_1\le0),\qquad
m_N=\mathbb E[U_N\mid\mathcal B_N].
\tag{3}
\]

The notation \(\mathcal B_N\) emphasizes the observation scale; as an abstract spin sigma-field it is the same complete closed half-space for every \(N\). In the continuum let

\[
\mathcal A_-=\sigma\{\Phi(g):g\in C_c^\infty(H_-)\},\qquad
U=(\Phi(f_1),\ldots,\Phi(f_r)),\qquad
M=\mathbb E[U\mid\mathcal A_-].
\tag{4}
\]

All closures and conditional expectations below use the completed probability spaces. Countable determining collections of compact smooth tests suffice.

## Continuum identity

Define

\[
\begin{aligned}
R_{ij}&=\iint f_i(x)f_j(y)C(x-\theta y)\,dx\,dy,\\
D_{ij}&=\iint f_i(x)f_j(y)
\bigl[C(x-y)-C(x-\theta y)\bigr]\,dx\,dy.
\end{aligned}
\tag{5}
\]

Then \(M\) is centered Gaussian with covariance \(R\), and \(U-M\) is independent of \(\mathcal A_-\), centered Gaussian with covariance \(D\). The reflected vector \(\theta U=(\Phi(f_1\circ\theta),\ldots,\Phi(f_r\circ\theta))\) has the same conditional mean as \(U\) given the plane trace, and the two vectors are conditionally independent given that trace. Consequently, for every real \(F\) that is square-integrable for the Gaussian vector \(U\),

\[
\boxed{
\mathbb E[F(U)F(\theta U)]
=\mathbb E\left|\mathbb E[F(U)\mid\mathcal A_-]\right|^2.
}
\tag{6}
\]

Here \(F\) is the same function on the two reflected vectors; no reflection is applied to its values.

For a direct verification, write \(x=(t,z)\), with \(z\in\mathbb R^2\), and use the tangential Fourier transform. For \(k\ne0\),

\[
\widehat C(t,k)=\frac{2\pi}{I_Q|k|}e^{-|k||t|}.
\tag{7}
\]

Its time covariance is the stationary Ornstein–Uhlenbeck covariance. The plane trace has spectral density \(2\pi/(I_Q|k|)\), which is locally integrable in two dimensions. Its harmonic extension to height \(t>0\) multiplies by \(e^{-|k|t}\); subtracting that extension leaves the positive-half-space covariance

\[
\frac{2\pi}{I_Q|k|}
\left[e^{-|k||t-s|}-e^{-|k|(t+s)}\right].
\tag{8}
\]

This residual has zero covariance with every negative-half-space smear. Gaussian orthogonality gives independence. The plane trace belongs to the completed Gaussian space of negative-half-space smears, by approaching the plane from negative time after tangential and normal smoothing. Conversely the residual is independent of that whole space. Thus conditioning on \(\mathcal A_-\) gives exactly the harmonic extension. The negative residual has an independent copy of (8), giving (6). The point \(k=0\) has measure zero and the \(|k|^{-1}\) singularity is locally integrable; no spatial zero mode is added. This is the half-space form of the standard GFF Markov decomposition discussed in [Sheffield, Section 2.6](https://arxiv.org/pdf/math/0312099), with its normalization verified in (7)–(8).

Only this continuum trace is used. No convergence of the lattice spin plane is required.

## Exact lattice upper bound

For every real square-integrable function \(F(U_N)\),

\[
\mathbb E\left|\mathbb E[F(U_N)\mid\mathcal B_N]\right|^2
\le\mathbb E[F(U_N)F(\theta U_N)].
\tag{9}
\]

At each fixed \(N\), the vector uses finitely many spins, so every finite-valued \(F(U_N)\) is bounded. To prove (9), first use a finite free box symmetric about \(x_1=0\). Given all plane spins, its two open halves are independent reflected copies. The squared norm of the plane predictor is therefore exactly the right side. Projection onto a finite subset of the opposite closed half-space has no larger norm. At fixed finite observation subset, finite-spin free-box convergence passes this inequality to the prescribed infinite state. Increasing the observation subset to the whole closed half-space and using martingale convergence proves (9). This proof needs no assertion of infinite-half-space conditional independence.

Now put

\[
q_N^F=\mathbb E[F(U_N)\mid\mathcal B_N],\qquad
q^F=\mathbb E[F(U)\mid\mathcal A_-].
\]

Choose negative-half-space tests \(g_1,\ldots,g_k\in C_c^\infty(H_-)\) and write \(V_N=(X_N(g_1),\ldots,X_N(g_k))\), \(V=(\Phi(g_1),\ldots,\Phi(g_k))\). For a real bounded continuous \(H\), the conditional-projection identity, (9), moment convergence, and (6) give

\[
\begin{aligned}
\limsup_{N\to\infty}\mathbb E|q_N^F-H(V_N)|^2
&\le\mathbb E[F(U)F(\theta U)]
-2\mathbb E[F(U)H(V)]+\mathbb EH(V)^2\\
&=\mathbb E|q^F-H(V)|^2.
\end{aligned}
\tag{10}
\]

This holds when \(F\) is real bounded continuous or a real polynomial. For a polynomial, higher Ising moment bounds give uniform integrability of the product terms. It also holds when \(H\) is a polynomial, by the same argument.

Bounded continuous cylinder functions of negative-half-space smears are dense in \(L^2(\mathcal A_-)\). Indeed, take a countable generating collection of smears, first project onto its initial finite sigma-fields, and then approximate in the finite Gaussian law by bounded continuous functions. Therefore (10) proves

\[
\boxed{
\inf_{k,g_1,\ldots,g_k,H}
\limsup_{N\to\infty}
\mathbb E|q_N^F-H(V_N)|^2=0,
}
\tag{11}
\]

where \(H\) may be restricted to real bounded continuous functions. The order of limits is essential: a finite list of fixed continuum tests is chosen before \(N\to\infty\). The lower bound implicit in these same finite-dimensional projections also yields

\[
\mathbb E|q_N^F|^2\longrightarrow\mathbb E|q^F|^2.
\tag{12}
\]

For linear \(F\), the continuum predictor belongs to the first Gaussian chaos of \(\mathcal A_-\). Consequently \(H(V)=\Phi(g)\) with one real \(g\in C_c^\infty(H_-)\), or a finite linear combination absorbed into that test, suffices for (11). In particular,

\[
\boxed{
\inf_{g\in C_c^\infty(H_-)}
\limsup_{N\to\infty}
\mathbb E|m_{N,i}-X_N(g)|^2=0,\qquad
\mathbb E[m_{N,i}m_{N,j}]\longrightarrow R_{ij}.
}
\tag{13}
\]

Approximating the finite vector of predictors in this way shows that \((m_N,U_N)\), jointly with any fixed finite collection of bulk smears, converges to the corresponding vector \((M,U)\). Jensen's inequality bounds every predictor moment by a spin-field moment, so this joint convergence includes all mixed moments. Nothing here asserts uniformity over all positive-half-space tests at once.

## Conditional Dirichlet law

For every fixed \(t\in\mathbb R^r\),

\[
\boxed{
\mathbb E\left|
\mathbb E\left[e^{it\cdot(U_N-m_N)}\mid\mathcal B_N\right]
-e^{-t^{\mathsf T}Dt/2}\right|^2\longrightarrow0.
}
\tag{14}
\]

There is a direct norm proof. Put \(p_N=\mathbb E[e^{it\cdot U_N}\mid\mathcal B_N]\) and \(c=e^{-t^{\mathsf T}Dt/2}\). Apply (9) to cosine and sine and add. Since \(U-\theta U\) has covariance \(2D\),

\[
\limsup_N\mathbb E|p_N|^2
\le\lim_N\mathbb E\cos\bigl(t\cdot(U_N-\theta U_N)\bigr)=c^2.
\]

The joint convergence in (13) gives \(\mathbb E e^{it\cdot(U_N-m_N)}\to c\). Therefore

\[
\limsup_N\mathbb E|p_N-ce^{it\cdot m_N}|^2
\le c^2+c^2-2c^2=0.
\]

Multiplication by the \(\mathcal B_N\)-measurable unit-modulus variable \(e^{-it\cdot m_N}\) proves (14).

Conditional polynomial moments converge as well: for each real polynomial \(P\) on \(\mathbb R^r\),

\[
\mathbb E\left|
\mathbb E[P(U_N-m_N)\mid\mathcal B_N]
-\mathbb E P(Z_D)\right|^2\longrightarrow0,
\qquad Z_D\sim N(0,D).
\tag{15}
\]

For detail, apply (10) to each monomial \(U^\alpha\); its continuum conditional moment is the Gaussian moment polynomial \(Q_\alpha(M;D)\), where \(Q_\alpha(m;D)=\mathbb E[(m+Z_D)^\alpha]\). Approximate \(M\) linearly as above. Polynomial continuity and uniform higher moments upgrade the \(L^2\) linear approximation to convergence of each needed polynomial in every fixed finite \(L^p\). The uniformity here uses the order of limits: choose continuum Gaussian approximants with bounded variances; for each fixed approximant its lattice higher moments converge to Gaussian values, bounded independently of the approximant after taking \(\limsup_N\). Jensen bounds the actual predictors' higher moments. Interpolation with a larger fixed moment then turns the small \(L^2\) error into a small \(L^p\) error. Thus the conditional monomial in \(U_N\) differs in \(L^p\) from \(Q_\alpha(m_N;D)\). Expand \(P(U_N-m_N)\), condition, and use Hölder's inequality with these bounds. The Gaussian polynomial identities cancel every remaining power of \(m_N\), leaving \(\mathbb E P(Z_D)\). This argument uses arbitrarily high but fixed moment bounds, all available for the normalized Ising fields.

The conditional covariance has the concrete consequence

\[
\mathbb E\left|
\operatorname{Cov}(U_{N,i},U_{N,j}\mid\mathcal B_N)-D_{ij}
\right|^2\longrightarrow0.
\tag{16}
\]

Moreover the centered residual is asymptotically independent of every uniformly bounded observable of the full microscopic exterior. In characteristic-function form,

\[
\sup_{\substack{A_N\ \mathcal B_N\text{-measurable}\\|A_N|\le1}}
\left|
\mathbb E\left[A_N e^{it\cdot(U_N-m_N)}\right]
-\mathbb EA_N\,e^{-t^{\mathsf T}Dt/2}
\right|\longrightarrow0.
\tag{17}
\]

This follows by conditioning and bounding by the \(L^1\) error in (14). Equation (15) gives its polynomial version. These are finite-probe conditional statements; no conditional strong-\(\mathcal S'\) topology is asserted.

## Exclusion attempt and exact gap

An additional microscopic boundary observable can exclude the Coulomb alternative only if it carries predictive information beyond the smooth negative-half-space field. The necessary deficit can be stated without invoking an OPE, plane trace, or arbitrary imposed boundary condition. Fix one positive-half-space test \(f\), and a countable family \(g_1,g_2,\ldots\in C_c^\infty(H_-)\) whose continuum span is dense in the negative-half-space first Gaussian chaos. At finite \(N\), let \(P_{N,k}\) project onto the linear span of \(X_N(g_1),\ldots,X_N(g_k)\), and set

\[
\mathcal R_{N,k}(f)=
\mathbb E\left|\mathbb E[X_N(f)\mid\mathcal B_N]
-P_{N,k}X_N(f)\right|^2.
\tag{18}
\]

The projection of the predictor equals the projection of \(X_N(f)\), since every approximating variable is \(\mathcal B_N\)-measurable. Under the Coulomb hypothesis, (13) proves

\[
\lim_{k\to\infty}\limsup_{N\to\infty}\mathcal R_{N,k}(f)=0.
\tag{19}
\]

A lower bound of the opposite kind,

\[
\exists f,\epsilon>0\quad
\liminf_{N\to\infty}\mathcal R_{N,k}(f)\ge\epsilon
\quad\text{for every fixed }k,
\tag{20}
\]

would exclude a Coulomb tangent along the sequence on which it holds. An eventual exact-model bound (20) along all sufficiently large scales would exclude every such tangent. It is not established here.

There is also a criterion that removes the choice of coarse test family. Let \(P_N^-\) project onto the closed \(L^2\) linear span of all individual spins \(\sigma_x\), \(x_1\le0\), and define the nonlinear half-space regression residual

\[
\mathcal N_N(f)=
\mathbb E\left|\mathbb E[X_N(f)\mid\mathcal B_N]-P_N^-X_N(f)\right|^2.
\tag{21}
\]

Every finite smooth negative-half-space smear belongs to this span, so \(0\le\mathcal N_N(f)\le\mathcal R_{N,k}(f)\). Consequently every Coulomb tangent forces \(\mathcal N_N(f)\to0\). A positive eventual lower bound for one fixed \(f\) would exclude all Coulomb tangents. This criterion is stronger as a proposed extra assumption than (20), because the projection includes every microscopic linear mode. It does not concern projection onto plane spins alone.

The [collapsed-cumulant bound](boundary-regression-bound.md#exact-collapsed-cumulant-lower-bound) does not supply (20). It measures a microscopic cubic before removal of its spin projection. The [local odd projection theorem](local-odd-projection.md) identifies a nonzero linear spin component in that cubic, which can be absorbed into the predictors already present in (18). Equally, the finite-cell counterexample gives a positive hidden component for a different graph and covariance; it fails the continuum equality (6) for a Coulomb field on genuine three-dimensional half-spaces. The proof above explains precisely why that counterexample cannot be transplanted to this endpoint after the Coulomb covariance has been identified.

The conditional law in (14) also does not identify a free-half-space scaling limit. Actual exterior conditioning and removing the crossing bonds are different operations. The [pointwise image inequality](white-tangent-domain-transfer.md#a-pointwise-image-inequality), proved by finite-volume conditioning and the arbitrary-field covariance comparison, gives

\[
G_{H_+}^{\mathrm f}(x,y)\ge G(x-y)-G(x-\theta y),\qquad x_1,y_1>0.
\tag{22}
\]

After nonnegative compact smearing along the Coulomb sequence, this gives a Dirichlet covariance lower bound for the free half-space. It supplies no reverse bound and no identification of its field limit. Thus neither (14) nor the [local thermal stability theorem](coulomb-thermal-constraint.md) converts the conditional Dirichlet law into a contradiction with criticality.

The white endpoint has the analogous saturation with zero predictor, already proved in the [white-domain note](white-tangent-domain-transfer.md#prediction-from-a-closed-half-space). At both endpoints, the exact reflection norm leaves no unexplained predictor mass. A nonzero lower bound such as (20), or a direct current-connection lower bound, remains an additional model estimate. The full non-Gaussian conformal-limit objective is unresolved.

## Verification

The continuum Fourier decomposition and finite-volume projection argument were derived independently by the drafting agent and a reviewer. The reviewer then read the full written proof through (21), including the asymptotic order of approximation, every conditional moment passage, the cosine–sine norm proof, the limsup higher-moment bounds, and the microscopic linear-span criterion. The review requested replacing an unneeded infinite-half-space conditional covariance comparison by the established pointwise image inequality; (22) makes that correction. The reviewer reread and passed the corrected proof, including its nonnegative-smear scope and first-chaos density. The raw conditional polynomial was explicitly named \(Q_\alpha(m;D)=\mathbb E[(m+Z_D)^\alpha]\) to avoid confusion with Wick subtraction.
