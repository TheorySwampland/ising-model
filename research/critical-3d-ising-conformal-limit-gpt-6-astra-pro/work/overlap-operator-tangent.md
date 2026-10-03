# An overlap covariance operator tangent and a positive limiting source ratio

Research date: 2026-10-03. Read baseline: `a14d131f7cc5692bd24357bd6f047c1e80862481`. This note identifies the ACTUAL overlap operator and its source profiles along a covariance-tangent sequence with a summable squared ultraviolet envelope. It does not assume a pure-power normalization, and it does not identify a finite free box with an infinite-state marginal. The preceding `selected-bubble-source-scales.md` proves the needed scale comparability and source nondegeneracy directly on selected super-marginal scales, without using this tangent input.

## 1. Precisely stated tangent input

Use the same infinite critical free-state G, susceptibility chi_N, observation set D_N={-N,...,N-1}^3, and m_N=chi_N^2/N^3 as in the preceding note. Put D=[-1,1)^3. Assume, along the selected integer sequence, the bounds (2) of that note with 3/2<a<2, together with fixed-radius outer comparisons chi_(RN)<=K_R chi_N whenever an R is needed below. The selector in that note supplies all such comparisons.

Assume in addition that the normalized two-point functions have a continuous limit away from zero:

\[
 H_N(x)=\frac{N^3}{\chi_N}G(\lfloor Nx\rfloor)
 \longrightarrow C(x)
 \quad\text{locally uniformly on }\mathbb R^3\setminus\{0\}.
 \tag{1}
\]

The floor is coordinatewise. Only the specified covariance convergence is an input: no uniqueness of a field law, no higher-point convergence and no conformal covariance are inferred from it. On every fixed bounded displacement region the MMS/selected-scale argument of the preceding note gives

\[
 0\le\frac{N^3}{\chi_N}G(z)
 \le K_R\left(\frac{1+|z|_\infty}{N}\right)^{a-3}.
 \tag{2}
\]

Changing between grid points and their cells only changes the fixed constant. Set p=6-2a, so 2<p<3. The limiting squared kernel is locally integrable, precisely because a>3/2.

In the predecessor's proposed quadratic-growth branch, the asserted covariance limit is C(x)=c/|x|_2 with c>0, and its selection allows every fixed a<2. Applications to that branch in Section 5 are CONDITIONAL on those explicitly stated covariance facts; the predecessor's long field-construction dependency chain is not independently re-certified here.

## 2. Norm convergence of the complete overlap operator

Map a vector v in l2(D_N) isometrically to the step function J_N v=N^(3/2)v_z on the cell Q_(N,z)=z/N+[0,1/N)^3. Define on L2(D)

\[
 T_N=J_N(C_N/m_N)J_N^*,\qquad C_N=(G(z-w)^2)_{z,w\in D_N}.
 \tag{3}
\]

Its kernel, for x in Q_(N,z) and y in Q_(N,w), is EXACTLY

\[
 k_N(x,y)=\left[\frac{N^3}{\chi_N}G(z-w)\right]^2.
 \tag{4}
\]

Indeed J_N^* integrates a cell and multiplies by N^(3/2); N^3 C_N/m_N is the displayed kernel. T_N acts as zero on the orthogonal complement of the step-function subspace. No site factor has been dropped.

**Theorem 3.** Under (1)--(2), the operator

\[
 (T\varphi)(x)=\int_D C(x-y)^2\varphi(y)\,dy
 \tag{5}
\]

is positive, compact and nonzero, and

\[
 \boxed{\|T_N-T\|_{2\to2}\longrightarrow0,\qquad
 \frac{B_N}{m_N}\longrightarrow b_D:=\|T\|_{2\to2}>0.}
 \tag{6}
\]

Every fixed ordered eigenvalue of C_N/m_N converges to the corresponding eigenvalue of T (with trailing zeroes). This is a statement about the entire observation operator, not the covariance matrix of a fixed list of probes.

**Proof.** For every x,y in D, (2) and elementary cell geometry give

\[
 k_N(x,y)\le K(|x-y|_\infty+N^{-1})^{-p}
 \le K|x-y|_\infty^{-p}\quad(x\ne y).
 \tag{7}
\]

The diagonal grid entries are covered because chi_N>=cN^a; their integrated row mass is N^3/chi_N^2=1/m_N and tends to zero. They are not removed before establishing the estimate.

Schur's test bounds the operator with kernel k_N 1_(|x-y|<delta) by K' delta^(3-p), uniformly in N. The same holds for the limiting kernel. Away from the diagonal, (1) and the uniform continuity of C on compact annuli give uniform convergence of (4) to C(x-y)^2. The associated truncated operators converge even in Hilbert--Schmidt norm. Consequently

\[
 \|T_N-T\|\le |D|\sup_{|x-y|\ge\delta}|k_N(x,y)-C(x-y)^2|
                    +K''\delta^{2a-3}.
 \tag{8}
\]

First let N tend to infinity with fixed delta, then let delta decrease to zero. This proves norm convergence. The limit is a norm limit of compact truncated-kernel operators, hence compact. Positivity follows from the PSD finite matrices and norm convergence. The lower bound B_N/m_N>=1/216 proved without a tangent in the preceding note shows b_D>=1/216. Compact self-adjoint min--max proves the eigenvalue assertion. QED.

If C(x-y)^2 is strictly positive for almost every pair, as it is for a Coulomb kernel, the top eigenvalue is simple and its eigenfunction can be chosen positive. A short proof is that replacing a sign-changing top eigenfunction by its absolute value strictly increases its Rayleigh quotient. Two independent top eigenfunctions would permit one orthogonal to a positive one, a contradiction. Compactness of T and (6) then give L2 convergence of the normalized positive leading eigenvectors embedded by J_N. This is optional spectral information; source selection below does not need that eigenvector.

Operator-norm convergence must not be replaced by an unjustified Hilbert--Schmidt argument for the FULL squared kernel. For C(x)=c/|x| in dimension three, C^4 is not locally integrable. On the lattice, diagonal entries alone give

\[
 \operatorname{tr}(C_N^2)/m_N^2\ge8N^3/m_N^2.
\]

The critical infrared bound chi_N<=K N^2 implies m_N<=K^2 N, so this lower bound grows at least linearly in N. The near-diagonal Schur cutoff, not full Hilbert--Schmidt convergence, is essential to (6).

## 3. Full fourth-cycle convergence, with its stronger threshold

If the same hypotheses hold with a>15/8, then p<9/4. In that case there is a stronger statement:

\[
 \boxed{\|T_N-T\|_{\mathcal S_4}\longrightarrow0,\qquad
 \frac{\operatorname{tr}(C_N^4)}{B_N^4}
 \longrightarrow\frac{\operatorname{tr}(T^4)}{b_D^4}<\infty.}
 \tag{9}
\]

Here S_4 is the Schatten fourth-power norm, defined for compact operators by the l4 norm of their singular values. This does not assert trace-class or Hilbert--Schmidt convergence.

For a complete proof of the extra ultraviolet step, let b_delta(z)=|z|_infty^(-p) 1_(|z|_infty<delta), with its value at zero irrelevant to Lebesgue integration. For a symmetric kernel bounded by K b_delta(x-y), the square of its operator has kernel bounded by K^2(b_delta*b_delta)(x-y). Thus its S_4 norm to the fourth power is at most

\[
 K^4 |D|\|b_\delta*b_\delta\|_{L^2(\mathbb R^3)}^2.
 \tag{10}
\]

The convolution of the full power kernels is bounded by a constant times |z|^(3-2p) when 3/2<p<3: split into neighborhoods of 0 and z and the remaining region; local integrability uses p<3 and the distant tail uses 2p>3. The cutoff convolution is supported in |z|<2delta. It is square integrable at zero when 4p<9. Rescaling therefore gives

\[
 \|b_\delta*b_\delta\|_2^2
 =\delta^{9-4p}\|b_1*b_1\|_2^2,
 \quad 9-4p=8a-15>0.
 \tag{11}
\]

For an unbounded limiting kernel, first truncate its values, use the nonnegative convolution bound, and pass to the compact-operator limit. Equivalently its operator square is Hilbert--Schmidt by (10), so the compact self-adjoint operator is in S_4. This justifies (10) without assuming the original kernel is Hilbert--Schmidt.

Apply (10)--(11) to the near-diagonal pieces of both T_N and T; (7) makes their S_4 norms uniformly small as delta decreases. Their off-diagonal difference converges in S_2, hence also in S_4. The triangle inequality proves the first limit in (9). Positivity of T_N,T makes their fourth traces the fourth powers of their S_4 norms; combine with (6) for the second limit. At a=15/8 this argument has no small power, so the endpoint is not included.

In particular the earlier pure-overlap fourth-cycle theorem can now be used at the ACTUAL inverse-bubble strength on this tangent sequence:

\[
 \limsup_N\|\kappa_4(Y_{\alpha/B_N})\|_F^2
 \le36\alpha^4\frac{\operatorname{tr}(T^4)}{b_D^4}.
 \tag{12}
\]

That finite theorem is a separately proved input if (12) is used; it concerns the pure overlap tensor, not a mixed source tensor or the entire information curve. Neither (9) nor (12) says the output law becomes Gaussian at fixed alpha.

## 4. The smooth source profile converges as well

Use the fixed smooth plateau f of the preceding note. Define on each grid cell

\[
 u_N(x)=\frac1{\chi_N}\sum_zG(z_x-z)f(z/N),
 \quad z_x=\lfloor Nx\rfloor,
 \qquad u_f(x)=\int_{\mathbb R^3}C(x-y)f(y)\,dy.
 \tag{13}
\]

The same near/far splitting, now with the less singular exponent 3-a, proves u_N -> u_f uniformly on every fixed compact set. The discrete source has bounded support, f(z/N) converges uniformly to f on its cells, and the local row error is at most a constant times delta^a. These facts justify uniform convergence, not merely convergence of finitely many sampled potentials.

The EXACT normalizations are

\[
 F_{N,i}=\sqrt{\chi_N/N^3}\,u_N(i/N),\qquad
 \frac{A_N}{m_N}=N^{-3}\sum_{i\in D_N}u_N(i/N)^4,
\]

\[
 V_N= N^{-3}\sum_z f(z/N)u_N(z/N).
 \tag{14}
\]

Riemann sums and uniform potential convergence give

\[
 v_f=\lim_N V_N=\int f(x)C(x-y)f(y)\,dx\,dy,
 \qquad a_f=\lim_N A_N/m_N=\int_D u_f(x)^4\,dx.
\]

The direct bounds of the preceding note ensure v_f>=8 and a_f>=8 for the chosen plateau. Combining with (6),

\[
 \boxed{r_N\longrightarrow r(f,D):=\frac{a_f}{b_D v_f^2}\in(0,1].}
 \tag{15}
\]

The upper bound follows from the finite covariance inequality r_N<=1; alternatively it is a Gaussian covariance Cauchy--Schwarz inequality for the product of two independent fields with covariance C. The proof above uses only second-moment convergence and the squared-kernel envelope, not higher Ising moment convergence.

## 5. Coulomb application and the remaining logical boundary

If the inherited covariance-tangent input is C(x)=c/|x|_2, all constants in (15) are definite integrals/operator norms:

\[
 u_f(x)=c\int\frac{f(y)}{|x-y|_2}\,dy,\qquad
 T(x,y)=\frac{c^2}{|x-y|_2^2} \quad(x,y\in D).
\]

The amplitude c cancels from both r(f,D) and tr(T^4)/b_D^4. Thus the positive source ratio depends only on this continuum geometry and f; it does not require knowing chi_N/N^2. The actual normalization is

\[
 \boxed{B_N\sim b_D\chi_N^2/N^3,}
 \tag{16}
\]

which may contain slowly varying factors. It must not be rewritten B_N~constant*N without another theorem.

The predecessor's hypothetical rho=2 construction supplies the asserted Coulomb limit and inner exponents approaching two as conditional inputs. With those inputs, Sections 2--4 remove BOTH the formerly separate positive-source-ratio premise and the normalized fourth-cycle scale premise on that branch. The direct ratio result also holds whenever rho>3/2 after the explicit scale selection of the preceding note, even without identifying its covariance limit. The strict inequality rho>3/2 is not newly established for the model.

No positive contrast area, finite-strength quadratic minorant, full critical posterior gap, or non-Gaussian limit has been proved by these operator limits. The key information estimate remains. Pure-power normalization, uniqueness of the full field law, and special conformal covariance are likewise not consequences of (6), (9), or (15).


## 6. A Coulomb ball gives an explicit macroscopic ratio greater than one half

The operator and potential arguments extend from a cube to any fixed bounded Jordan domain D with nonempty interior. Embed every step operator in one larger fixed box; its kernel is multiplied by the indicators of the union of cells selected by z/N in D. Those indicators converge almost everywhere to 1_D and in measure. The near-diagonal Schur/S_4 bounds are unchanged, while the far-diagonal difference converges in L2 by boundedness and dominated convergence. The source potential proof also works for any fixed bounded compactly supported nonnegative source f, and in particular every smooth such f; its positivity follows if f is nonzero and the Coulomb kernel is positive. Thus (6), (9), and the ratio formula (15) hold for a ball as well. The numerical cube lower bounds 1/216 and 8 from the earlier plateau choice are not reused for a different domain or source; positivity of the limiting ball operator follows directly from the Coulomb kernel.

Now assume C(x)=c/|x|_2 and choose D={|x|_2<1}. First take the nonsmooth reference source f_0=1_D solely to compute the limiting ratio. Newton's elementary shell integration gives, for r=|x|<=1,

\[
 u_{f_0}(x)=2\pi c(1-r^2/3),\qquad
 v_{f_0}=\int_Du_{f_0}(x)dx=\frac{32\pi^2c}{15}.
 \tag{17}
\]

For completeness the angular integral at shell radius s is 4 pi/max(r,s), so integration against s^2 ds from zero to one gives (17). The overlap operator has kernel c^2/|x-y|^2. Its maximal row integral on the ball is at most 4 pi c^2. This follows without a spectral approximation: layer-cake writes the row integral as an integral of volumes of intersections of two balls, each at most the smaller ball volume. The centered row attains every one of these bounds, and its integral is exactly 4 pi c^2. Therefore Schur's test gives b_D<=4 pi c^2.

An elementary polynomial integral is

\[
 \int_0^1 r^2(1-r^2/3)^4dr=\frac{13712}{93555}.
\]

Substituting this, (17), and the row bound into (15) proves

\[
 \boxed{r(f_0,D)\ge
 \frac{64\pi^5 c^4(13712/93555)}{(4\pi c^2)(32\pi^2c/15)^2}
 =\frac{4285}{8316}=\frac12+\frac{127}{8316}>\frac12.}
 \tag{18}
\]

The right side is a rigorous lower bound, not a numerical estimate of b_D or an assertion of equality.

To obtain a fixed SMOOTH source, choose a nonnegative smooth mollifier psi of mass one supported in the unit ball and put f_epsilon=1_D * psi_epsilon. It satisfies 0<=f_epsilon<=1 and has support in the ball of radius 1+epsilon. Its L1 difference from f_0 tends to zero. Uniformly in x in any fixed bounded region, the difference of Coulomb potentials is bounded by K delta^2+delta^(-1)||f_epsilon-f_0||_1: split the integral at distance delta and use the L-infinity bound two inside. This proves uniform convergence of potentials, followed by v_(f_epsilon)->v_(f_0) and a_(f_epsilon)->a_(f_0). The observation operator and b_D do not depend on the source. Hence r(f_epsilon,D)->r(f_0,D), and (18) yields

\[
 \boxed{\text{some fixed }f\in C_c^\infty,\ f\ge0,
 \quad r_N\longrightarrow r(f,D)>1/2}
 \tag{19}
\]

along the same Coulomb-tangent scales. The mollifier is fixed before taking N to infinity; no singular source or simultaneous epsilon_N limit is used in (19). This quantifies the branch-specific source premise without knowing the anomalous exponent or the amplitude chi_N/N^2. It still presupposes the stated Coulomb covariance-tangent input and proves no positive channel contrast by itself.

## Evidence

The accompanying exact checker verifies the discrete embeddings, source normalizations, finite fourth-trace identities and cutoff bookkeeping. It does not numerically certify an infinite-dimensional spectrum or the actual critical covariance-tangent input. The operator limits follow from the complete cutoff arguments above. The self-review distinguishes the 3/2 and 15/8 thresholds, the infinite-state and finite-free-box models, and conditional inherited field results from the new self-contained estimates. No independent-agent, proof-assistant or literature-wide novelty claim is made.
