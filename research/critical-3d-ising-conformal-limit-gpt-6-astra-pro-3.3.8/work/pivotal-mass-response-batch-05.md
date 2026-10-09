# Pivotal interface energy and the precision cost of forgetting FK geometry

Unit **Ising 3.3.8**, batch 05. Research date: 2026-10-09 UTC.
Author: geometry05. Root contributed the original-two-point resolvent corollary in Section 6; that contribution is not represented as a nonauthor review. A complete separate review is required for this frozen manuscript.

The repository AGENTS.md, this unit's ENTRY.md, input/problem.md and input/README.md were read completely. The original fixed-power, full-sequence, non-Gaussian conformal problem remains open. The read-only fresh peer pin is b30254c00b4bf9e5e6e52951ba0e11b69f0fa8d9.

**Result.** The bond-coin portion of the boundary geometry variance is paid by both the internal-cluster color variance and the geometry variance. This produces a native matrix inequality, a quantitative internal-edge interface budget, and a positive boundary contribution to the difference of inverse covariance matrices. Every conditional law is the actual spin-grid law; the annealed matrices are separately constructed before taking inverses. The resulting resolvent comparison uses the original two-point function. It is an upper bound on internal-cluster covariance, not the missing critical lower bound for the contact mass.

The earlier [contact-mass-batch-03.md](contact-mass-batch-03.md) and
[contact-localization-batch-04.md](contact-localization-batch-04.md) stay frozen. Their respective final SHA-256 values are
0c6aa74384fb7859c5e53fc02f4a771c80dc4df603cf9395a10853ac4522683e and
b5a6eb0bf4ec7a0a7de7395bf0834b54f5129db01fcda5e60756bb923bf4c0cf.
Both complete texts and the complete [batch-04 review](../msg/review-contact-localization-batch-04.md) were read; the new proofs below do not follow merely from the previously known PSD decomposition.

## 1. The two conditional observations

Work first in the actual conditional Ising law of a finite cell C, given its nearest-neighbor external boundary spins tau. For the application,

\[
 C=C_r=\{1,\ldots,r-1\}^3,\qquad
 \mathcal F_r=\sigma(\sigma|_{\Sigma_r}),\qquad
 p=1-e^{-2\beta_c}\in(0,1).
 \tag{PM1}
\]

Only the finite external boundary of C matters for its conditional spin law. It can have arbitrary mixed signs. Let E_C contain the edges with at least one endpoint in C. Given all spins, its agreeing edges have independent Bernoulli p coins, while disagreeing edges are closed. The argument also permits different p_e in (0,1) on these finitely many edges. The original cubic application sets every p_e=p.

Write omega for the finite edge configuration. A component is observed if it reaches the fixed external boundary, and hidden otherwise. Define vectors indexed by x in C,

\[
 b_x=\sigma_x{\bf1}_{\{x\leftrightarrow\partial C\}},\qquad
 \beta_x(\sigma)=E[b_x\mid\sigma],\qquad
 m_x^\tau=E[\sigma_x\mid\tau].
 \tag{PM2}
\]

Thus b is the conditional mean of the spin vector after additionally revealing the geometry; beta averages that mean with all spins fixed. These are two different conditioning operations. Both b and beta have mean m^tau under the actual boundary law.

The matrices from batch 04 are

\[
\begin{aligned}
 Q^\tau&=\operatorname{Cov}(\sigma_C\mid\tau),\\
 K^\tau(x,y)&=P(x\leftrightarrow y,\ K_\omega(x)\cap\partial C=\varnothing\mid\tau),\\
 J^\tau&=\operatorname{Cov}(b\mid\tau),\\
 B^\tau&=E[\operatorname{Cov}(b\mid\sigma)\mid\tau],\\
 H^\tau&=\operatorname{Cov}(\beta\mid\tau).
\end{aligned}
\qquad
 Q^\tau=K^\tau+J^\tau,\quad J^\tau=B^\tau+H^\tau.
 \tag{PM3}
\]

The previous proof establishes that K^tau, B^tau and H^tau are both PSD and entrywise nonnegative. The calculations below need the conditional-expectation identities, beyond those separate signs.

There is no singularity in the full finite-site matrices Q^tau and K^tau. For each x, closing all its incident edges makes it a hidden singleton and has conditional probability at least

\[
 \kappa_x=\prod_{e\ni x}(1-p_e)>0.
\]

The hidden-cluster block matrix dominates the diagonal matrix of hidden-singleton indicators. Therefore

\[
 K^\tau\succeq\operatorname{diag}(\kappa_x),\qquad
 Q^\tau\succeq K^\tau.
 \tag{PM4}
\]

In the cubic case one may take the common lower bound (1-p)^6 I. This proof conditions on spins first and is valid for every mixed tau. It does not require a lower bound on a free-cell susceptibility.

All assertions up to this point are finite-cell Edwards--Sokal identities under the DLR conditional law. The new argument does not require a new infinite-cluster theorem. In the prescribed infinite model, a hidden local component is exactly an original FK cluster entirely contained in C.

## 2. The color--coin compensation matrix

For this section hold tau fixed and suppress its superscript. Center

\[
 X=\sigma_C-m,\qquad U=b-m,\qquad V=\beta-m.
\]

The key cross covariance is

\[
 \boxed{\quad E[XV^{\mathsf T}]=E[XU^{\mathsf T}]
 =E[UU^{\mathsf T}]=J.\quad}
 \tag{PM5}
\]

Indeed V=E[U|sigma], so the first equality uses that X is a spin function. For the second, condition on the boundary and full local geometry: E[X|tau,omega]=U. The matrix is J in both orders, hence is symmetric. Consequently

\[
 \boxed{
 \operatorname{Cov}(X-V)=K-B,\qquad
 \operatorname{Cov}(X-2V)=Q-4B.
 }
 \tag{PM6}
\]

In particular,

\[
 0\preceq B\preceq K,\qquad 0\preceq B\preceq Q/4.
 \tag{PM7}
\]

No entrywise sign for K-B is inferred from PM6.

The stronger inequality comes from the regression residual V-JQ^{-1}X:

\[
 H-JQ^{-1}J
 =\operatorname{Cov}(V-JQ^{-1}X)\succeq0.
\]

Using J=Q-K and B=J-H gives

\[
 \boxed{\quad
 0\preceq B\preceq K-KQ^{-1}K.
 \quad}
 \tag{PM8}
\]

The expansion is valid without commutativity of K and Q:
(Q-K)Q^{-1}(Q-K)=Q-2K+KQ^{-1}K.

The same conclusion holds for any finite vector of real source sums, including linearly dependent sources. For that compressed vector Q can be singular. Every vector in ker Q annihilates X almost surely and hence, by conditional expectation, annihilates U and V. All of K,J,H,B have range contained in ran Q. Restrict to that range and apply the preceding proof, or write

\[
 B\preceq K-KQ^\dagger K,
 \tag{PM9}
\]

where Q^dagger is the Moore--Penrose inverse and the displayed range condition is essential. Precision formulas involving K^{-1} below are stated for the full finite-site matrices, where PM4 pays invertibility.

For one deterministic source a, put q_a=a^TQa, k_a=a^TKa, j_a=a^TJa and b_a=a^TBa. If q_a>0, the scalar regression inequality gives

\[
 \boxed{\quad
 b_a\le j_a-\frac{j_a^2}{q_a}
       =\frac{k_a j_a}{k_a+j_a}.
 \quad}
 \tag{PM10}
\]

For a zero source all four quantities vanish. Formula PM10 is generally weaker than pairing the matrix bound PM8, but retains a useful scalar interpretation: coin noise cannot be large while either the hidden-color variance or the geometry variance is small.

One may interpret PM5 through one bond draw followed by a cluster-color update with the boundary held fixed. No spectral-gap estimate for that auxiliary update, and no identification of its time with physical dilation, is used.

## 3. All-edge original FK interface vectors

For an edge e={u,v} and x in C define the nonnegative configuration vector

\[
\begin{aligned}
 Z_e(x;\omega)=&
 {\bf1}_{\{x\in K_\omega(u),\
            K_\omega(u)\cap\partial C=\varnothing,\
            K_\omega(v)\cap\partial C\ne\varnothing\}}\\
 &+{\bf1}_{\{x\in K_\omega(v),\
            K_\omega(v)\cap\partial C=\varnothing,\
            K_\omega(u)\cap\partial C\ne\varnothing\}}.
\end{aligned}
 \tag{PM11}
\]

At most one term is nonzero. The event forces e to be closed. It records the hidden component adjacent across e to an observed component. Both components and the first boundary hit are determined within the finite graph. Set

\[
 z_e^\tau=E[Z_e(\omega)\mid\tau],\qquad
 \pi_e^\tau=P(\sigma_u=\sigma_v\mid\tau)\in(0,1).
 \tag{PM12}
\]

For a boundary endpoint its spin is the fixed value tau_v. Inhomogeneous finite couplings do not change this definition.

On agreeing spins, deleting the e coin and then opening it changes b by

\[
 \Delta_e b=\sigma_u M_e,
\]

where M_e is the indicator vector of the newly observed hidden component. It is zero if both endpoint components are observed, both are hidden, or they already coincide. Let

\[
 i_e(\sigma)=E_{\omega_{\ne e}\mid\sigma}M_e
\]

on agreeing spins, and set it to zero otherwise. The vector form of the batch-04 first-coin projection gives

\[
 B^\tau\succeq
 \sum_{e\in E_C}p_e(1-p_e)
 E[{\bf1}_{\{\sigma_u=\sigma_v\}}\,i_e i_e^{\mathsf T}\mid\tau].
 \tag{PM13}
\]

For completeness, condition on sigma and project the vector b onto the mutually orthonormal scalar coordinates
(omega_e-p_e)/sqrt(p_e(1-p_e)) for active edges. The e coefficient is
sqrt(p_e(1-p_e)) sigma_u i_e. The common sign disappears from its outer product. Bessel's inequality yields PM13. This is a lower bound, not the Efron--Stein upper bound with its direction reversed.

There is now an exact internal-edge identity extending the old boundary-row identity:

\[
 \boxed{\quad
 (1-p_e)E[{\bf1}_{\{\sigma_u=\sigma_v\}}\,i_e\mid\tau]
   =\tfrac12 z_e^\tau .
 \quad}
 \tag{PM14}
\]

To prove it, on the left require the actual e coin to be closed, which contributes 1-p_e with spins fixed. On the resulting pivotal event its hidden endpoint component is an actual hidden cluster, whereas the other endpoint belongs to an observed cluster. After conditioning on the geometry and tau, the hidden cluster sign is fair and independent of the observed sign. Their probability of agreement is exactly 1/2. Multiplication by the indicator vector of the hidden component and averaging proves PM14. This works for interior edges as well as boundary edges. It never replaces the original FK law by an isolated free cell.

Weighted vector Cauchy--Schwarz says

\[
 E[{\bf1}_{\rm agree} i_e i_e^{\mathsf T}\mid\tau]
 \succeq
 \frac{E[{\bf1}_{\rm agree}i_e\mid\tau]\,
       E[{\bf1}_{\rm agree}i_e\mid\tau]^{\mathsf T}}
      {\pi_e^\tau}.
\]

Pairing against an arbitrary real vector proves this matrix statement directly. Combining with PM13--PM14 gives the new all-edge Gram budget

\[
 \boxed{\quad
 \mathcal P^\tau:=
 \sum_{e\in E_C}\lambda_e^\tau z_e^\tau(z_e^\tau)^{\mathsf T}
 \preceq B^\tau
 \preceq K^\tau-K^\tau(Q^\tau)^{-1}K^\tau,
 \qquad
 \lambda_e^\tau=\frac{p_e}{4(1-p_e)\pi_e^\tau}.
 \quad}
 \tag{PM15}
\]

The Gram matrix has nonnegative entries. Its difference from B is only asserted PSD. The weights retain the actual edge agreement probabilities; replacing them by the zero-field bulk value before annealing is generally wrong.

For a nonnegative source a, the scalar a^Tz_e is the expected a-mass of the hidden FK component adjacent across e to an observed component. Thus PM15 includes internal interface mass, not only the old inner-boundary susceptibility row.

## 4. Boundary precision and its resolvent form

For a boundary-crossing edge e={u,v}, u in C and v in the observed boundary, the observed component is already present at v. Therefore

\[
 z_e^\tau(x)=K^\tau(u,x).
 \tag{PM16}
\]

Let D^tau be the diagonal matrix on C with

\[
 D^\tau(u,u)=
 \sum_{\substack{e=\{u,v\}\\v\in\partial C}}\lambda_e^\tau.
 \tag{PM17}
\]

Every crossing edge is retained: an inner edge or corner vertex can contribute more than once. Keep only these terms in PM15 to obtain

\[
 K^\tau D^\tau K^\tau
 \preceq B^\tau
 \preceq K^\tau-K^\tau(Q^\tau)^{-1}K^\tau.
\]

Congruence by (K^tau)^{-1}, justified by PM4, proves

\[
 \boxed{\quad
 (K^\tau)^{-1}-(Q^\tau)^{-1}\succeq D^\tau.
 \quad}
 \tag{PM18}
\]

More generally the full interface Gram gives
(K^tau)^{-1}-(Q^tau)^{-1}
succeq (K^tau)^{-1}mathcal P^tau(K^tau)^{-1}.
No sign is assumed for individual off-diagonal entries of either precision matrix.

The inverse reverses the PSD order, so the equivalent useful form is

\[
 \boxed{\quad
 K^\tau\preceq((Q^\tau)^{-1}+D^\tau)^{-1},\qquad
 J^\tau\succeq
 Q^\tau-((Q^\tau)^{-1}+D^\tau)^{-1}.
 \quad}
 \tag{PM19}
\]

The right side of the second inequality is an explicit positive covariance built from the actual conditional two-point matrix. If I is the inner boundary, all entries of D_I^tau are strictly positive, and the usual finite block calculation gives

\[
 Q^\tau-((Q^\tau)^{-1}+D^\tau)^{-1}
 =
 Q^\tau_{C,I}
 \bigl((D_I^\tau)^{-1}+Q^\tau_{I,I}\bigr)^{-1}
 Q^\tau_{I,C}.
 \tag{PM20}
\]

This identity follows by multiplying both sides by (Q^tau)^{-1}+D^tau; no inverse of the zero interior entries of D^tau is taken.

For any real source a, put v=Q^tau_{I,C}a. Positive definiteness and scalar Cauchy--Schwarz imply, for every vector w on I,

\[
 a^{\mathsf T}J^\tau a\ge
 \frac{(w^{\mathsf T}v)^2}
 {w^{\mathsf T}((D_I^\tau)^{-1}+Q^\tau_{I,I})w}.
 \tag{PM21}
\]

The zero numerator/zero vector case is interpreted as zero. For a positive source and w=1, the numerator is the square of the actual conditional source response summed over the inner boundary. This is a geometry lower bound expressed using Q rather than an unknown internal-cluster row. It does not yet lower-bound that boundary response at critical scale.

The uniform conditional coefficient lambda_e^tau >= p_e/[4(1-p_e)] permits a boundary diagonal independent of tau if desired. Keeping the actual pi_e^tau is sharper.

## 5. Annealing in the original state and the scalar contact budget

A bar now means expectation over the original zero-field grid spins. Define bar Q, bar K, bar J, bar B and bar H by averaging the matrices in PM3. To get the corresponding nonlinear bounds, do not average inverse matrices.

Instead use on the full original probability space

\[
 X=\sigma_C-E[\sigma_C\mid\mathcal F_r],\quad
 U=b-E[\sigma_C\mid\mathcal F_r],\quad
 V=\beta-E[\sigma_C\mid\mathcal F_r].
\]

Their unconditional covariance and cross-covariance matrices are exactly the barred matrices in PM3 and PM5. Repeating the regression proof gives

\[
 \bar B\preceq\bar K-\bar K\bar Q^{-1}\bar K.
 \tag{PM22}
\]

Similarly apply the weighted vector Cauchy--Schwarz step to the full original spin law. With z_e=E_phi Z_e and pi_e=P_mu(sigma_u=sigma_v),

\[
 \mathcal P=
 \sum_e\frac{p_e}{4(1-p_e)\pi_e}z_e z_e^{\mathsf T}
 \preceq\bar B.
 \tag{PM23}
\]

The probability phi is now precisely the ordinary original FK law. In the homogeneous critical cubic state pi_e=pi_c=(1+G(e_1))/2 for every edge. Write

\[
 \lambda_c=\frac{p}{4(1-p)\pi_c},\qquad
 d_\partial(u)=|\{v\in\partial C_r:v\sim u\}|,\qquad
 D_r=\lambda_c\operatorname{diag}(d_\partial(u)).
\]

Using z_e(x)=bar K(u,x) for boundary edges gives the separately proved annealed precision comparison

\[
 \boxed{\quad
 \bar K^{-1}-\bar Q^{-1}\succeq D_r,\qquad
 \bar K\preceq(\bar Q^{-1}+D_r)^{-1}.
 \quad}
 \tag{PM24}
\]

One cannot obtain PM24 by exchanging expectation and inversion in PM18. Nor can one replace a shifted-cell average of K D K by the product of the three separately averaged matrices. Neither exchange is used here.

For the constant source define, with the period-volume convention of CM,

\[
 m_r=r^{-3}{\bf1}^{\mathsf T}\bar Q{\bf1},\quad
 \mathfrak m_r=r^{-3}{\bf1}^{\mathsf T}\bar K{\bf1},\quad
 g_r=r^{-3}{\bf1}^{\mathsf T}\bar J{\bf1},\quad
 b_r=r^{-3}{\bf1}^{\mathsf T}\bar B{\bf1}.
\]

Thus m_r=mathfrak m_r+g_r. For every edge meeting C_r put

\[
 F_r(e)=E_\phi\!\left[
 |K(u)|\,{\bf1}_{\{K(u)\subset C_r,\ K(v)\cap\Sigma_r\ne\varnothing\}}
 +|K(v)|\,{\bf1}_{\{K(v)\subset C_r,\ K(u)\cap\Sigma_r\ne\varnothing\}}
 \right],
\]

where for a boundary endpoint the impossible confined term is zero. Set

\[
 \mathcal E_r^{\rm piv}
 =\lambda_c r^{-3}\sum_{e\in E_{C_r}}F_r(e)^2.
\]

PM10 and PM23 imply the native quantitative inequality

\[
 \boxed{\quad
 0\le\mathcal E_r^{\rm piv}
 \le b_r
 \le \frac{\mathfrak m_r g_r}{\mathfrak m_r+g_r}
 \le\frac{m_r}{4}.
 \quad}
 \tag{PM25}
\]

All scalar quantities are finite. The nontrivial constant source has mathfrak m_r>0, and the boundary finite-energy term makes mathcal E_r^piv>0. In particular mathcal E_r^piv<mathfrak m_r, and rearrangement yields

\[
 g_r\ge
 \frac{\mathcal E_r^{\rm piv}\mathfrak m_r}
      {\mathfrak m_r-\mathcal E_r^{\rm piv}},
 \qquad
 \frac{g_r}{m_r}\ge
 \frac{\mathcal E_r^{\rm piv}}{\mathfrak m_r}.
 \tag{PM26}
\]

These are unconditional inequalities in the original state. They retain every interior edge in the interface energy. The earlier boundary-trace bound is recovered by restricting the sum in PM25 to crossing edges, for which F_r(e)=A_r(u).

If one seeks a regime with negligible geometry fraction g_r/m_r, PM26 imposes a new necessary condition: the original all-edge interface energy must be negligible relative to internal color mass. Conversely a positive lower bound on that energy ratio forces a positive geometry fraction. No such asymptotic lower bound is claimed here. Finite energy alone still does not give a growing critical contact mass.

## 6. A comparison with the original two-point matrix

Root contributed the following observation, which is included as coauthored work. Let

\[
 G_C=(G(x-y))_{x,y\in C}.
\]

Conditional total covariance gives bar Q preceq G_C in the actual zero-field state. All these finite matrices are positive definite. PM24 and the inverse-order reversal give

\[
 \boxed{\quad
 \bar K^{-1}-G_C^{-1}\succeq D_r,\qquad
 \bar K\preceq(G_C^{-1}+D_r)^{-1}.
 \quad}
 \tag{PM27}
\]

The author added a useful refinement retaining the finite outer boundary spin vector. Let O=partial C, let G on C union O denote its original finite covariance matrix, and put

\[
 T_C=G_{C,C}-G_{C,O}G_{O,O}^{-1}G_{O,C}.
 \tag{PM28}
\]

The full finite spin covariance has no zero direction, since the finite-energy spin marginal assigns positive probability to every configuration. Thus its principal matrices and the Schur complement T_C are positive definite.

The original conditional predictor E[sigma_C|sigma_O] is the best squared-error predictor. It includes the linear predictor G_{C,O}G_{O,O}^{-1}sigma_O, so

\[
 \bar Q\preceq T_C\preceq G_C.
\]

The Markov property identifies conditioning on sigma_O with conditioning on the full grid for spins in C. Repeating the inverse-order step therefore proves

\[
 \boxed{\quad
 \bar K\preceq(T_C^{-1}+D_r)^{-1}
 \preceq(G_C^{-1}+D_r)^{-1}.
 \quad}
 \tag{PM29}
\]

This is a finite original-law matrix comparison. Neither matrix G_C nor T_C is the free isolated-cell covariance. No entrywise sign for an inverse matrix is needed.

For a real source a, the original unconditioned source variance carried by FK clusters hitting the grid is
a^T(G_C-bar K)a. PM27 thus supplies

\[
 a^{\mathsf T}(G_C-\bar K)a
 \ge
 a^{\mathsf T}\{G_C-(G_C^{-1}+D_r)^{-1}\}a.
 \tag{PM30}
\]

This concerns escaping-cluster variance, which includes both the actual grid predictor variance and the geometry remainder. It is not a lower bound for g_r by itself. Formula PM19, or its separately proved annealed version, is the appropriate bound for that remainder.

The resolvent comparisons are upper bounds on internal-cluster covariance and are compatible with the still unpaid confinement problem. Reversing their direction to claim m_r comparable to chi_r would be invalid.

## 7. What these estimates do not close

The new comparison uses the native relation among spins, cluster colors, and the conditional edge coins. A positive-semidefinite decomposition Q=K+B+H with nonnegative entries does not alone imply PM5 or PM8; those use two actual conditional expectations.

There are nevertheless three concrete limits.

1. **No critical growth from a finite-energy interface.** The boundary part of the pivotal energy has the previous lower bound of order r^{-1}. Interior interface terms are now specified under the original law, but their sum has not been shown to grow. An inner confined row still cannot be replaced by a free-cell susceptibility.
2. **No scale derivative from the coin projection.** Varying a coin while the spins are fixed is an auxiliary experiment. Changing the original coupling also changes the spin law; changing physical observation scale changes source profiles. No one of those derivatives has been substituted for another. PM25 compares masses at one native grid spacing and does not assert a dilation contraction.
3. **No averaging of precision matrices.** Every inverse in PM24, PM27 and PM29 is taken after constructing its explicitly stated finite covariance. A phase average over shifted grids would introduce correlated products of the phase-dependent kernels and boundary weights. The diagonal boundary term cannot simply be spread uniformly over the volume inside an inverse.

A prospective use of PM25 is to estimate actual interface energy or rule out a proposed negligible-geometry regime. A prospective use of PM29 is to constrain how much original covariance can survive after the geometry reveals every boundary-hitting cluster. Neither currently controls the weighted physical-scale curvature needed for a fixed pure-power amplitude, nor the positive-deficit drift needed for full-sequence uniqueness.

## 8. Read-only peer intake and source boundaries

The following two complete texts were read at the fresh pin b30254c00b4bf9e5e6e52951ba0e11b69f0fa8d9.

| Peer text | Actual Git blob | Scope checked and present use |
| --- | --- | --- |
| Ising 3.3.2, work/fk-root-mass-boundary-remainder.md | b2aac4ce2837e5819dd7662f3d374d09bf049031 | Its exact-root-set completion ratio separates free-box covariance loss from a positive original root-mass escape remainder. The finite FK polynomial normalization, uncancelled crossing-edge exponential, induced pendant diagnostic, fixed-domain passage, and unpaid mass-biased completion cost were read. No bound on that cost is imported here, and its all-scale reflected-image input is not a premise of PM1--PM30. |
| Ising 3.3.7, work/cluster-compensation.md | 533f069123e2a9672cab88ee6a677559beac9a84 | Its positive spatial probes, finite sign-entropy obstruction, rank-tail inequalities, and source-limit argument were read. Its compensation is the unconditional fourth-moment balance between cluster-color cumulants and random conditional variance. That is distinct from the present two-stage, boundary-conditioned second-moment compensation. No small-deficit, cluster-exhaustion, infrared, or uniform Swendsen--Wang spectral-gap input is used here. |

These are scope comparisons, not mathematical premises of the new inequalities. Their cited ancestor and primary-source proofs were not re-audited because none is adopted as an additional hypothesis.

The new argument uses the finite agreeing-edge and independent hidden-color dictionary of Edwards--Sokal, whose original reference is
[Edwards--Sokal, Physical Review D 38 (1988), 2009--2012](https://doi.org/10.1103/PhysRevD.38.2009),
already audited in the earlier contact work. Every new application and conditioning order is written out above. The additional tools are finite conditional expectation, Bessel's inequality, weighted Cauchy--Schwarz, and matrix regression/inverse order, all proved or directly reduced to finite covariance matrices here. No new external theorem about a three-dimensional critical exponent is imported.

## 9. Exact validation and handoff

The new [check_pivotal_precision.py](../check/check_pivotal_precision.py) was run once with uv run python. Its [saved result](../check/pivotal-precision-result.json) records **2,234 exact rational assertions passed**. The four cases are a homogeneous five-site path, an inhomogeneous five-site path, an inhomogeneous square, and an inhomogeneous two-by-three ladder. Couplings are represented by rational p_e; the inhomogeneous cases retain their actual different edge agreement probabilities. All boundary sign patterns are included.

The checker targets new risks: PM5--PM6 cross covariances, the internal-edge factor in PM14, all-edge Gram lower bounds, the noncommuting Schur upper bound, boundary multiplicities, conditional precision, and a separately constructed annealed precision matrix. It checks every principal minor needed for these finite PSD comparisons and verifies the scalar harmonic and quarter budgets. In all 18 conditional or annealed records, keeping interior edges strictly strengthens the boundary-only energy. No old test suite is imported or rerun, and no finite graph is extrapolated to a critical exponent.

The script's SHA-256 is
a2cc0687081fbb3f64023727e3dd33e50b82ccd63f755da4af43d89c5daa56e6.
The code does not separately test the elementary optimal-linear-predictor corollary PM27--PM30; those finite regression and inverse-order steps are carried by the analytic proof and the requested full manuscript review.

The reusable output is PM15, PM18--PM26 and PM29: an original-law interface Gram budget, a precision cost for forgetting FK geometry, a resolvent comparison, and a nonlinear contact-mass tradeoff. The open estimate remains quantitative control of the actual interface or boundary response at growing physical scales. The complete original Ising problem has not been solved by this batch.
