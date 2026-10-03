# Complete binary information: a square-free source bound and its collective obstruction

Research date: 2026-10-03. Read baseline: `a857fadd7da2842f2d19d68fb885481ae9a92f68`. The [binary inverse form](binary-ising-source-reduction.md) controls the complete posterior rather than a fixed-degree projection. This note gives a finite, source-connected upper bound on that form. Independent spectator components cancel exactly. Nevertheless, an explicit star family proves that summing this upper bound cannot supply the desired volume-uniform estimate, even after every repeated local index has been removed. The original critical-lattice target is unchanged.

## 1. A complete finite inequality, with no repeated coordinates

Let X be any random sign vector indexed by a finite set D, let H be square-integrable with E H=0, and observe U_i=X_i eta_i, with independent signs eta_i, independent of (X,H), of means theta_i in [0,1). Write q_i=theta_i^2, and use a product subscript for coordinate products. Define

\[
 m_S=\mathbb E X_S,\qquad d_S=\mathbb E[H X_S],\qquad
 \gamma_S=\kappa(H,(X_i)_{i\in S}),\qquad \gamma_\varnothing=0.
 \tag{1}
\]

All indices in S are distinct. Equivalently these mixed cumulants are the unique solution of the triangular equations

\[
 d_S=\sum_{T\subseteq S}\gamma_T m_{S\setminus T}.
 \tag{2}
\]

Equation (2) follows by differentiating the moment-generating ratio E[H exp(z dot X)]/E exp(z dot X) once in each coordinate of S. It uses only the germ at zero. It can also be read in the commutative algebra with z_i^2=0; it is not a convergence assumption on an infinite Taylor series.

**Theorem 1.** The complete prediction information satisfies

\[
 \boxed{
 \operatorname{Var}\mathbb E[H\mid U]
 \le \mathcal S_H(q):=
 \sum_{\varnothing\ne S\subseteq D}
 \gamma_S^2\prod_{i\in S}\frac{q_i}{1-q_i}.
 }
 \tag{3}
\]

The sum is finite. It controls every measurable function of U, not just a prescribed degree. No Ising, symmetry, sign, dimension or smallness hypothesis is needed beyond the assumptions above. Coordinates with q_i=0 give zero contributions wherever they occur. The endpoint q_i=1 is excluded, and no finite bound there follows from (3).

If X and its conditional target mean are invariant under global sign reversal, all odd-cardinality gamma_S vanish. In the Ising application H=M^2-E M^2 this gives a sum over nonempty even subsets. In particular, with at most three observed coordinates the only terms have size two.

### Proof by the complete conditional-noise Gram matrix

Every function of U has a unique multilinear representative

\[
 P(U)=\sum_{A\subseteq D}a_A U_A.
\]

Put zeta_i=U_i-theta_i X_i. Conditional on X, the zeta_i are independent, centered, and have variances 1-q_i. Expanding the multilinear representative exactly gives

\[
 P(U)=\sum_{T\subseteq D}\zeta_T
    \sum_{A\supseteq T}a_A\theta_{A\setminus T}X_{A\setminus T}.
 \tag{4}
\]

Distinct nonempty noise products are conditionally orthogonal. Total variance followed by Jensen therefore implies

\[
 \operatorname{Var}P(U)\ge
 \sum_{T\ne\varnothing}(1-q)_T L_T(P)^2,
 \quad
 L_T(P)=\sum_{A\supseteq T}a_A\theta_{A\setminus T}m_{A\setminus T}.
 \tag{5}
\]

Independence of the channel noise and (2) yield the exact identity

\[
 \operatorname{Cov}(H,P(U))
 =\sum_Aa_A\theta_A d_A
 =\sum_{T\ne\varnothing}\theta_T\gamma_T L_T(P).
 \tag{6}
\]

Cauchy--Schwarz between the finite vectors in (5)--(6) bounds the squared covariance by S_H(q) Var P(U). Every output has positive probability because all theta_i<1. Taking the supremum over the complete finite function space proves (3). No replacement of a signed quadratic form by an entrywise inequality occurs. QED.

For Gaussian coordinate observations the [upper binary comparator](binary-channel-bracketing.md) transfers (3) to the complete experiment by replacing q_i with q_+(s_i). A square-free projection of the original continuous likelihood statistics only gives the lower comparator and must not be substituted for the complete Gaussian posterior.

## 2. Exact cancellation of independent spectators

Suppose (X_A,H) is independent of X_B and D=A disjoint union B. The mixed generating ratio factors as

\[
 \frac{\mathbb E[H e^{z_A\cdot X_A+z_B\cdot X_B}]}{\mathbb E e^{z_A\cdot X_A+z_B\cdot X_B}}
 =\frac{\mathbb E[H e^{z_A\cdot X_A}]}{\mathbb E e^{z_A\cdot X_A}}.
 \tag{7}
\]

Thus gamma_S=0 for every S meeting B, and S_H(q) is unchanged by adding these spectator coordinates. The true information is also unchanged, because the independent spectator outputs convey no target information. This eliminates the specific exponentially ill-conditioned spectator inverse from the previous note without bounding its operator norm.

There is a corresponding source-square statement for a disconnected zero-field Ising graph. Write M=sum_j M_j over its connected components. Conditional on all overlap-channel outputs, E[M_j|U_j]=0: flipping both replicas within component j leaves its output unchanged and reverses M_j. Independence between components therefore removes every cross term M_j M_k from the source-square posterior. Consequently

\[
 \mathbb E[M^2\mid U]-\mathbb EM^2
 =\sum_j\bigl(\mathbb E[M_j^2\mid U_j]-\mathbb EM_j^2\bigr),
\]

and both the complete information and the square-free majorant are additive over components. This is a property of a source square under overlap observations, not an additivity claim for an arbitrary product target under independent observations.

For m independent edges with tanh coupling t, a source M=sigma_1+sigma_2 on one edge, c=t^2, d=2t(1-t^2), and homogeneous q, (3) gives

\[
 \mathcal S_H(q)=\frac{d^2q^2}{(1-q)^2},\qquad
 I_H(q)=\frac{d^2q^2}{1-c^2q^2},
 \tag{8}
\]

independent of m, although the raw even-feature inverse norm is (1-cq)^(-m).

## 3. A collective obstruction survives removal of every repeated index

Take a star with m leaves and center 0, every edge having the same finite tanh coupling t in (0,1). Observe all leaves, not the center. Choose the nonnegative source M=sigma_0+sigma_1 and center H=M^2-E M^2. Write

\[
 b=t^2,\qquad d=2t(1-t^2),\qquad
 B_m=1+(m-1)b^2.
 \tag{9}
\]

The edge signs eta_i=sigma_0 sigma_i are independent with mean t. Their replica products Z_i=eta_i eta_i' have mean b, and X_i=R Z_i for an independent fair central overlap R. For every even subset S of distinct leaves, E X_S=b^{|S|}. At odd cardinality the moment is zero.

A tilt by exp(uH) changes the mean of Z_1 at derivative d and changes no other independent edge law. The distinct-coordinate joint cumulant of X_S is kappa_|S|(R) product_{i in S} b_i. Differentiating it in u proves the exact formula

\[
 \boxed{
 \gamma_S=\begin{cases}
 d\,b^{|S|-1}\kappa_{|S|}(R),&1\in S,\\
 0,&1\notin S.
 \end{cases}}
 \tag{10}
\]

Odd Rademacher cumulants vanish. This proof also shows that the source-only first edge has not been projected away.

The product for cosh, NIST DLMF equation 4.36.2, gives for even k>=2

\[
 |\kappa_k(R)|
 =2(k-1)!\left(\frac2\pi\right)^k
   \sum_{j\ge1}(2j-1)^{-k}
 \ge2(k-1)!\left(\frac2\pi\right)^k.
 \tag{11}
\]

Indeed, expand log of the convergent product near zero and differentiate there. The checked primary formula is recorded in `input/sources/squarefree-cosh-product.json`.

Fix any alpha in (0,1), and set q_m=alpha/B_m. Along even m, the single full-set term of (3) satisfies

\[
 \left(\frac{q_m}{1-q_m}\right)^m\gamma_D^2
 \ge\frac{4d^2}{b^2}[(m-1)!]^2
       \left(\frac{4\alpha b^2}{\pi^2m}\right)^m
 \longrightarrow\infty.
 \tag{12}
\]

Here B_m<=m, and factorial growth proves the limit, for example by Stirling's formula. Thus the *finite* sum (3), evaluated on a growing star, diverges at fixed arbitrarily small q_m B_m=alpha. This is not an infinite sum at one fixed volume.

The normalization of the intended source bound stays bounded and nonzero. Its exact profiles are F_1=1+t and F_i=t(1+t) for i>1, so

\[
 A_m=(1+t)^4B_m,\qquad
 q_m^2B_m A_m=\alpha^2(1+t)^4,\qquad
 \frac{A_m}{B_m(\mathbb EM^2)^2}=\frac{(1+t)^2}{4}.
 \tag{13}
\]

Therefore no estimate S_H(q)<=K q^2 B A uniform over stars can hold on any fixed positive small-qB window. This does not disprove the desired inequality for *actual* information: the original star theorem already controls that quantity.

### The true star information is small, with an exact resummation

With binary leaf reliability theta=sqrt(q), the other leaf outputs are independent binary channels for R with reliability theta b. Let

\[
 m_-=\mathbb E[R\mid U_2,\ldots,U_m]
 =\tanh\left[\operatorname{atanh}(\theta b)\sum_{i=2}^mU_i\right].
\]

The first leaf's centered target mass conditional on R is d theta R U_1/2. Binary regression, then averaging U_1, gives

\[
 \mathbb E[H\mid U]
 =\frac{d\theta U_1m_-}{1+\theta bU_1m_-},\qquad
 I_H(q)=d^2q\,\mathbb E\frac{m_-^2}{1-qb^2m_-^2}.
 \tag{14}
\]

Each additional root channel of reliability theta b increases the expected squared root posterior mean by at most qb^2. This follows directly from the binary gain q b^2 (1-z^2)^2/(1-qb^2z^2)<=qb^2 for the current root mean z. Starting from zero gives E m_-^2<=(m-1)qb^2. Therefore

\[
 \boxed{I_H(q)\le\frac{d^2q^2(m-1)b^2}{1-qb^2}.}
 \tag{15}
\]

At q=alpha/B_m this is O(1/m). The source information tends to zero while the unmodified square-free cumulant majorant diverges. Equation (14) keeps the collective hidden sign intact instead of expanding its high-order cumulants.

An exact finite certificate uses t=1/2, m=241, theta=1/8, so qB=1/4. A size-240 subset containing leaf 1 contributes more than 10^50 to (3), whereas (15) gives

\[
 I_H\le\frac{45}{21824}<\frac1{400}.
 \tag{16}
\]

Independent aggregation by the number of positive outputs among leaves 2,...,241 places actual information strictly between 1701/10^6 and 1702/10^6. That interval is an exact rational comparison, not a floating-point acceptance criterion.

## 4. Consequence for the ongoing route

The complete square-free theorem resolves two representational issues: it has finitely many terms and exactly cancels independent spectator factors. It does not give the critical-volume source estimate. The star obstruction proves that local repetition was not the sole source of factorial loss; one collective latent mode can generate factorial *distinct-site* cumulants as well. This star has unbounded degree and is not a counterexample to a critical cubic-model-specific estimate, or to the original continuum conjecture. Its role is to reject an unmodified all-graph majorant.

The next approach must preserve the collective normalization, for example through the exact binary posterior or a Dirichlet form, rather than bounding each connected coefficient independently. Neither the CFT target nor a volume-uniform full information estimate is claimed here.

## Verification

`checks/check_squarefree_source_bound.py` is standalone and uses exact Fraction arithmetic. It checks the triangular cumulants against direct partition cumulants, complete conditional-noise Gram inequalities, and complete inverse/regression information against original channel tables. It includes biased non-Ising inputs with signed non-even targets, zero reliabilities, sources outside the observed set, cycles, disconnected spectators, original two-replica stars, and separately aggregated large stars. The report records all counts and its source hash. The all-size statements follow from the written proofs, not the finite checks. Evidence is self-review plus independent computational formulations, not independent-agent or proof-assistant certification; literature-wide novelty is not asserted.
