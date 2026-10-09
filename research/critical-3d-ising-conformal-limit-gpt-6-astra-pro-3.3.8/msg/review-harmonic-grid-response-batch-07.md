# Independent review of the harmonic grid reconstruction, batch 07

Unit **Ising 3.3.8**. Reviewer: **magnetic07**, 2026-10-09 UTC.
Authors of the reviewed manuscript: **interface07 and root**.

**Verdict: pass after two explicit reference/scope corrections.**
The original-state Laplace estimate, the full nonlinear prediction upper
budget, the nested-grid identities, the strong-distribution comparison,
the sharper covariance/normalizer estimate, and the separately annealed
FK consequence are valid with the stated hypotheses. None establishes
the fixed-power non-Gaussian conformal scaling limit in the problem.

This review binds the complete final file
[harmonic-grid-response-batch-07.md](../work/harmonic-grid-response-batch-07.md):
**29,574 bytes / 757 LF**, SHA256
`59300521032efda1724b86deb014a53e0814d13968abc3a29ba15ed34766bb61`,
Git blob `dc4589d740a29d690e15d93b975dca2b4bbf3b13`.

The earlier 28,790-byte / 744-LF freeze, SHA256
`7e13f9de9d5c812839d3dd5d00f2bb674391c76193a29b2e370cddbd619085e8`,
was read completely. The two intervening changes and the final affected
proof passages were then read. The intermediate HG28-only correction was
29,068 bytes / 748 LF, SHA256
`fb509b89096b806b29435bb545a328ff3fc5567afd62b7df37f01e8a23ba9e86`.
The final hash above, not either earlier hash, is the accepted object.

The reviewer was not an author of HG07 and did not contribute its
construction before the review freeze. Coauthorship with root on the
separate MR07 manuscript does not constitute an independent review of
MR07; MR07 is not a premise of HG07. The small HG corrections below were
requested in the course of this nonauthor audit.

## 1. Corrections and exact acceptance boundary

1. HG28 integrates the variance of the **actual** error
   \(S(a)-S(R_ra)\). Its original cross-reference to HG13 instead pointed
   to the optimal linear prediction residual. HG12 already supplies the
   required actual-error bound. The author changed the reference to HG12
   and retained the correction record. No displayed estimate changed.
2. HG33 originally described a normalizer cocycle without spelling out
   the logarithm. A difference between unlogged ratios would require an
   extra size factor. The final version displays the difference between
   the two **logarithmic** ratios, assumes \(L,bL\ge2\), and imposes the
   relative-error condition at both endpoints. That is the estimate
   accepted here.

No other mandatory correction remained after the complete mathematical
read. In particular, the following distinctions are substantive and are
correctly maintained: harmonic reconstruction versus conditional mean;
finite boundary linear span versus full-grid linear span; Dirichlet
orthogonality versus stochastic orthogonality; FK geometry covariance
versus nonlinear spin-prediction covariance; and law transfer versus
existence or uniqueness of a scaling limit.

## 2. Gaussian domination and the required original state

The source theorem was checked in the primary
[Fröhlich--Israel--Lieb--Simon paper](https://math.caltech.edu/SimonPapers/93.pdf),
especially Theorems 4.1, 4.2 and 4.6 and the Gaussian-domination discussion.
Theorem 4.6 has the required even rectangular torus and common one-site
measure hypotheses. The nearest-neighbor interaction is reflection
positive across coordinate bond planes: each crossing factor has the
positive expansion of \(e^{\beta\sigma_x\sigma_{\theta x}}\), while the
interactions within either half are reflected copies. Thus its chessboard
premise applies to the two-point Ising one-site measure.

The factor of \(\beta\) was recomputed directly rather than imported from
a convention-dependent Fourier Green function. With unordered edges once,

\[
 \mathcal D(u,v)=\langle u,\mathscr L v\rangle,
 \qquad \mathscr L=6I-\mathrm{Adj},
\]

and

\[
 -\frac\beta2\sum_{\{x,y\}}(\sigma_x-\sigma_y)^2
 =-\beta|E|+\beta\sum_{\{x,y\}}\sigma_x\sigma_y.
\]

For \(v=tu/\beta\), the shifted exponent differs from the unshifted one by
\(tS(\mathscr Lu)-t^2\mathcal D(u,u)/(2\beta)\). Therefore the partition
function maximum at zero gives exactly

\[
 E_{\rm tor}e^{tS(\mathscr Lu)}
 \le e^{t^2\mathcal D(u,u)/(2\beta)}.
\]

The variance coefficient is \(\beta^{-1}\), with no missing factor two.
This uses the full Laplace theorem, not only its second derivative.

For the passage to \(\mu_{\beta_c}^{\rm f}\), the primary
[Aizenman--Duminil-Copin--Sidoravicius paper](https://arxiv.org/pdf/1311.1937)
was checked at C1--C4, Theorem 1.2, the nearest-neighbor example and
Corollaries 1.4--1.5, and the complete Proposition B.1 proof. Unit positive
nearest-neighbor couplings on \(\mathbb Z^3\) satisfy those conditions;
the associated walk is transient. The published result gives zero
spontaneous magnetization and uniqueness at criticality. Proposition B.1
explains the boundary-state conclusion through FKG bracketing.

For a fixed finitely supported \(u\), any local subsequential limit of
the torus measures satisfies the same nearest-neighbor Gibbs
specification. Uniqueness identifies it with the required free state.
The exponential above is a bounded cylinder function; its energy is
unchanged once its support and neighbor set embed without wrapping.
This proves the original-state HG4 with its precise normalization.
No claim at arbitrary nonuniform positive field or mixed finite boundary
condition is obtained in this passage.

The full published infinite-current theorem was not reproved here. Its
application and boundary implication were checked, consistently with the
unit's already adopted critical-uniqueness input. No quantitative arm
estimate is used.

## 3. Harmonic weights, summability, and the actual reconstruction error

For a cell \(C_r=\{1,\ldots,r-1\}^3\), the Dirichlet operator has diagonal
six even at the boundary. Its inverse is positive and equals

\[
 \mathscr L_{C_r}^{-1}=rac16\sum_{n\ge0}P_{C_r}^n,
\]

where \(P_{C_r}\) is killed simple random walk. If
\(u=\mathscr L_{r,\tau}^{-1}a_I\), extended as zero to the grid, then
\(R_ra=a-\mathscr Lu\) vanishes off the grid. On the grid it is
\(a_y+\sum_{x\sim y,\,x\in I}u_x\). These coefficients equal the
first-hit harmonic weights. They are nonnegative for nonnegative source,
sum to the original mass, and yield
\(\|R_ra\|_1\le\|a\|_1\) for signed sources. Idempotence follows because
the operator fixes sources already on the grid.

The lowest cell eigenvalue is
\(12\sin^2(\pi/(2r))\); hence
\(\kappa_r\le r^2/12\), with \(\kappa_2=1/6\). Consequently

\[
 E_r(a)=\mathcal D(u,u)
       =\langle a_I,\mathscr L_{r,\tau}^{-1}a_I\rangle
       \le\kappa_r\|a_I\|_2^2,
 \qquad \|u\|_2\le\kappa_r\|a_I\|_2.
\]

The claimed \(\ell^1\) bound also holds uniformly over all cells. On a
cell the barrier \(x_1(r-x_1)/2\), extended by zero, has Dirichlet
Laplacian at least one: the other-coordinate faces add nonnegative terms.
The maximum principle bounds every row sum of the positive Green matrix
by \(r^2/8\); symmetry gives the column bound. Thus
\(\|u\|_1\le(r^2/8)\|a_I\|_1\). Truncation of an \(\ell^1\) source
therefore converges uniformly in the bounded spin variables. It also
converges in energy, since \(\mathscr L\) is bounded on \(\ell^2\).

The actual error is \(D_r(a)=S(\mathscr Lu)\), so HG4 gives its Laplace
bound and every fixed \(L^q\) bound. Chernoff integration gives
\(\|D_r(a)\|_q\le C_q\sqrt{E_r(a)/\beta_c}\). The zero-energy case is
zero. The argument covers every real signed \(\ell^1\) source; it has no
nonnegative-source restriction and does not require a signed-direction
GHS inequality.

## 4. The full nonlinear budget and its microscopic lower bound

Write \(P_r\) for conditional expectation onto all grid spins and
\(\Pi_r\) for the orthogonal projection onto their full closed linear
span. Since \(\Pi_rP_r=\Pi_r\), Pythagoras gives

\[
 Q_r(a)+N_r(a)=T_r(a),
 \qquad T_r(a)\le\|S(a)-S(R_ra)\|_2^2
                  \le\beta_c^{-1}E_r(a).
\]

The middle inequality is an admissible-predictor comparison. It does
not infer a bound on \(T_r\) from one on \(Q_r\). This is why HG13
bounds the entire nonlinear excess.

For a single finite cell the same harmonic predictor uses only its finite
outer boundary. Finite covariance matrices are positive definite by
finite energy, so the Schur complement gives HG14. The finite-boundary
linear predictor can differ from the projection onto the entire grid;
the DLR equality of the corresponding conditional means does not identify
those linear spans. The manuscript keeps them separate.

At spacing two the cells are singleton odd sites. Given the grid their
spins are independent, so
\(Q_2(a)=q_{\beta_c}\sum_{x\in H}a_x^2\). The IG06 lower bound is
against the same **full** grid linear span. Its proof was reconstructed
from the completely read manuscript and review, not accepted from the
headline alone. Here is the relevant local check.

The six neighbor spins of a center have local mean function
\(f_\beta(s)=\tanh(\beta\sum_{i=1}^6s_i)\). Its uniform cubic Walsh
coefficient is

\[
 b_\beta=\frac{\tanh(6\beta)-3\tanh(2\beta)}{32}<0
 \quad(\beta>0).
\]

There are twenty cubic coefficients. Conditional finite energy bounds
every six-spin atom below by \(\epsilon_\beta^6\); comparison to the
uniform measure pays the strict affine-distance lower bound with
constant \(1280\epsilon_\beta^6b_\beta^2>0\). Distinct center stars have
at most one common site. After affine projection under the relevant
product law, each local residual has zero conditional expectation given
one site, so these residuals remain orthogonal even for the one-site
overlap. This yields a sum of squared real coefficients rather than a
possibly cancelling sum. Closure in \(L^2\) pays the infinite-grid span.

Combining this lower bound with HG13 yields exactly HG15, including the
upper coefficient \(1/(6\beta_c)-q_{\beta_c}\). Its strict positivity
follows from the lower bound; no numerical \(\beta_c\) is needed. A
nonzero fixed Schwartz function has a strictly positive limiting squared
Riemann sum on the odd sublattice. Thus HG16 gives matching order
\(L^3/\Gamma_L^2\) for the complete microscopic nonlinear excess.
That order vanishes after the stated critical normalization.

## 5. Exact cross-grid identities and the energy budget

For nested grids with common phase and \(r\mid s\), first-hit harmonic
measure and the strong Markov property give \(R_sR_r=R_s\). Conversely
\(R_rR_s=R_s\), since a source on the coarser grid is already on the
finer grid. Thus both composition assertions in HG17 hold.

Let \(u_r,u_s\) be the associated potentials. A function vanishing on
the finer grid also vanishes on the coarser grid, and for every such test
\(v\),

\[
 \mathcal D(u_s,v)=\langle a,v\rangle
                 =\mathcal D(u_r,v).
\]

Hence \(u_r\) is the Dirichlet-energy projection of \(u_s\) onto the
finer zero-grid subspace and
\(E_s(a)-E_r(a)=\mathcal D(u_s-u_r,u_s-u_r)\). Finite truncation and the
already paid summability extend the identity to \(\ell^1\) sources.

Along a divisibility hierarchy, the potential increments \(w_j\) are
Dirichlet-orthogonal. Applying HG4 once to \(\sum_jt_jw_j\) gives the
joint Gaussian Laplace majorant in HG21, with diagonal energy entries
\(e_j=\mathcal D(w_j,w_j)\). Differentiating it at zero gives covariance
order and the trace bound HG22. The actual random increments may have
nonzero cross-covariances; their individual variances do not telescope.

HG22a is also valid. The operator \(A_j=P_j-\Pi_j\) is an orthogonal
projection because the two projection ranges are nested. It kills the
coarser harmonic predictor, and therefore
\(A_jS(R_{r_{j-1}}a)=A_jY_j\), where \(Y_j\) is the actual error
increment. Contraction of \(A_j\), then HG22, gives the stated sum bound.
The varying source \(R_{r_{j-1}}a\) is essential: this does not sum
\(N_{r_j}(a)\) for one unchanged original source.

## 6. All real scales, moments, and the strong dual topology

The inherited original-source comparison is
\(\Gamma_L^2\asymp L^3\chi_{\lfloor L\rfloor}\). For every sufficiently
large Schwartz seminorm \(p_s\),
\(\sum_x|f(x/L)|^2\le C L^3p_s(f)^2\), uniformly for real \(L\ge2\).
Thus HG12 gives HG25 with
\(\varepsilon_{L,r}=r^2/\chi_{\lfloor L\rfloor}\), uniformly over
the grid phase. No mesh integrality, phase continuity, or divisibility is
needed for this estimate. The same upper bound controls the entire
\(N_r\). Hence \(r=o(\sqrt{\chi_L})\) forces its normalized vanishing.
Using the adopted lower bound \(\chi_L\ge cL^{4/3}\), the sufficient
explicit regime is \(r=o(L^{2/3})\). A positive liminf of the normalized
excess requires a positive liminf of \(\varepsilon\); no converse is
proved.

For mixed moments, telescope the product, use Hölder, the original
uniform fixed-moment bounds, and the HG25 error. The harmonic factors
have bounded fixed moments by the triangle inequality whenever
\(\varepsilon\le1\). This proves the square-root error in HG27. The
argument uses the joint original spin law and needs no independence or
\(L^q\) boundedness of \(\Pi_r\). The inherited original moment bounds
are consistent with the nonnegative-source Lee--Yang/Gaussian moment
bound and, for signed sources, the GKS positive-correlation envelope.

For HG28, the corrected reference is HG12. Both fields are actual
tempered distributions: the harmonic one can be written as the original
lattice measure whose coefficients are the harmonic extensions of the
bounded grid spins. With
\(\rho(x)=(1+|x|^2)^{-m}\), \(m>3/2\), multiplication by \(\rho\)
makes each sampled measure finite. For the Fourier probe
\(a_x=\Gamma_L^{-1}\rho(x/L)e^{-ik\cdot x/L}\), the squared absolute
envelope is independent of \(k\). The real/imaginary extensions of the
actual-error variance estimate and Tonelli give

\[
 E\|\rho(X_L-Z_L)\|_{H^{-h}}^2\le C\varepsilon_{L,r},
 \qquad h>3/2.
\]

The Fourier weight is integrable because \(2h>3\). Multiplication by
\(\rho^{-1}\) is a continuous map from \(H^{-h}\) into the strong dual
of Schwartz space: for every bounded Schwartz set \(B\),
\(\sup_{f\in B}\|f/\rho\|_{H^h}<\infty\). This remains true for
noninteger \(m\), since the multiplier is smooth and its derivatives
have polynomial growth. Finite measure approximations give measurable
Hilbert-valued variables. Markov's inequality followed by this continuous
map proves convergence of the difference to zero in probability in the
strong dual. The consequence is transfer of any existing law and moment
limits; it does not create one.

## 7. Spectral cancellation and logarithmic normalization

Let \(\nu\) be the positive covariance spectral measure and
\(\omega=2\sum_i(1-\cos k_i)\). HG4 gives
\(\omega^2\nu\le\beta_c^{-1}\omega m\) as measures: squared
trigonometric polynomials approximate every nonnegative continuous test.
Real sources extend to complex coefficients by the Hermitian covariance
form (or by real and imaginary parts). Off zero this implies
\(\nu=g m\), \(0\le\omega g\le\beta_c^{-1}\). Any atom at zero is
annihilated by \(\omega\), so it causes no missing term below.

For \(a,u\in\ell^1\cap\ell^2\), finite approximation and Cauchy--Schwarz
on normalized Haar measure give

\[
 |\operatorname{Cov}(S(a),S(\mathscr Lu))|
 =\left|\int\widehat a\,\overline{\widehat u}\,\omega g\,dm\right|
 \le\beta_c^{-1}\|a\|_2\|u\|_2.
\]

Expanding the covariance after \(a\mapsto a-\mathscr Lu\) produces two
cross terms bounded by \(\kappa_r/\beta_c\), and one actual-error
covariance bounded by the same coefficient. This proves the coefficient
\(3\kappa_r/\beta_c\) in HG31. For distinct grids the three terms give
\((\kappa_r+\kappa_s+\sqrt{\kappa_r\kappa_s})/\beta_c\), as stated.
The extra cancellation improves a generic square-root comparison to
\(O(\varepsilon)\) for covariance.

Applied to the fixed reference test, it gives
\(|(\Gamma_L^{\rm H})^2/\Gamma_L^2-1|\le C_\psi\varepsilon_{L,r}\).
If the right side is at most \(1/2\), elementary logarithm bounds give
\(|\log\Gamma_L^{\rm H}-\log\Gamma_L|\le C'_\psi\varepsilon_{L,r}\).
Applying this separately at \(L\) and \(bL\) proves precisely the final
HG33. The sign of the variance difference is not fixed, because the
harmonic predictor is not an orthogonal projection in the Ising law.

For the dyadic example, \(\chi_{2^j}\ge c2^{4j/3}\) gives
\(\varepsilon_j\le C(1+j)^{-2p}\) eventually. Summability therefore
requires \(p>1/2\) for covariance/logarithmic-normalizer errors and
\(p>1\) for the square-root norm/moment errors. The independently chosen
grid spacings need not divide one another; only the separate exact
hierarchy identities require that hypothesis. A summable comparison
error leaves any slowly varying factor of the original normalizer in
place.

## 8. The FK matrix consequence and its annealing order

The complete PM05 manuscript and nonauthor review were read, including
the proof of its inverse covariance inequality. The adopted statement is
for separately annealed positive definite matrices:

\[
 Q_C=K_C+J_C,
 \qquad K_C^{-1}-Q_C^{-1}\succeq D_C.
\]

The route to that statement was checked. The conditional centered spin,
geometry-mean, and final coin-mean variables give a block covariance
inequality \(B\preceq K-KQ^{-1}K\). A coin Bessel inequality gives
\(K D K\preceq B\), retaining every crossing-edge multiplicity and the
factor \(p/[4(1-p)\pi_c]\). This argument must be repeated after the
stated annealing; it does not average a random inverse. Hidden singleton
clusters provide positivity, including the lower bound
\(K\succeq(1-p)^6I\) in the applicable cell setting. Original clusters
wholly confined to the cell are exactly those avoiding its outer
boundary in the finite Edwards--Sokal representation.

HG14 gives \(T_C=Q_C+N_C\preceq\beta_c^{-1}\mathscr L_C^{-1}\), and
therefore \(Q_C^{-1}\succeq\beta_c\mathscr L_C\). Adding the PM precision
cost and inverting proves

\[
 K_C+J_C+N_C\preceq\beta_c^{-1}\mathscr L_C^{-1},
 \qquad K_C\preceq(\beta_c\mathscr L_C+D_C)^{-1}.
\]

The inequality is an elliptic **upper** bound. It neither compares the
cell covariance from below to a free-cell susceptibility nor proves a
growing contact mass. The spin nonlinear excess \(N_C\) remains distinct
from the FK geometry term \(J_C\).

## 9. Source ledger, limits, and reusable result

The root AGENTS.md and this unit's ENTRY.md, input/problem.md and
input/README.md were read completely during this batch. AGENTS2.md was
not read. Only the assigned unit is writable; this reviewer did not
stage, commit, or alter another unit.

The following local antecedents were read completely for this review or
earlier in this same batch, with the stated proof portions reconstructed
above. Reading an older review does not certify execution of its checker.

| Read object | SHA256 |
| --- | --- |
| [IG06 proof](../work/interface-gain-batch-06.md), 636 LF / 25,108 bytes | `fc6872993a8a3c61f32a3a49e8407623418e4f32824ea1097efe5adff9c2e14d` |
| [IG06 review](review-interface-gain-batch-06.md), 320 LF / 16,754 bytes | `a7203ce5ec2baf9ebd440e84b484c812c57db16d13b9cadcb8aed4c0db64e56f` |
| [PM05 proof](../work/pivotal-mass-response-batch-05.md), 517 LF / 24,993 bytes | `c0dc4794d8c35ecfec486be63de5a403d401c1aa95454fe177ca104e507a1e04` |
| [PM05 review](review-pivotal-mass-response-batch-05.md), 351 LF / 14,962 bytes | `ac40cc30df28535cc3ad8a29119cd8eaced2d7ca65971a9461ff60d38b70a79a` |
| [FW06 proof](../work/field-weighted-cut-batch-06.md), 26,679 bytes | `ea4f0546bb27894e20a0d8bab52c0ba035bdf11cecd892d09412582b497dcb02` |
| [FW06 review](review-field-weighted-cut-batch-06.md), 18,744 bytes | `2b3d46fba12bde9847a16c4dafe01a927e5eb8ba6af79fd6659d54efc66a6e41` |
| [Critical-state source addendum](curvature-source-addendum.md), 39 LF / 3,404 bytes | `f7e0e20e6258f6962601e6a22e03d55646da3c492ba6172ea0eb4957863de210` |

The older full CM03 proof was not newly read by this reviewer. Its
placement formula is only background to the author's abandoned initial
route, not a premise of the accepted HG bounds. No lower contact-mass
claim from that abandoned route was adopted. The adopted
\(\chi_L\ge cL^{4/3}\) is inherited source input, not a new exponent
derivation here.

The primary-source work was a targeted read of the explicitly named
Gaussian-domination and critical-boundary-state passages. It was not an
audit of FILS's long-range/quantum extensions or a fresh proof of the full
ADCS infinite-current theorem. A typographical semicontinuity-direction
sentence in the extracted Appendix B text was not used independently;
the FKG uniqueness implication and the monotone finite-volume bounds
give the boundary conclusion needed here directly. The current review
uses no positive-field covariance matrix conjecture.

**New mathematical programs executed: zero. Old checker reruns: zero.**
Only source reads and file/hash metadata inspection were performed.
The local Walsh and matrix implications were checked analytically. No
finite-graph computation or numerical critical exponent is evidence for
the accepted results.

What can be reused is the original zero-field sub-Gaussian harmonic
error, the complete nonlinear upper budget, the exact deterministic
cross-grid structure and energy budget, the all-real-scale strong-law
and moment comparison, and the relative/logarithmic normalization error.
The surviving grid spins retain their original interacting joint law.
Their retained record can still carry non-Gaussian fluctuations even
when the discarded error is small.

The full unit target remains open: no fixed pure-power normalization,
all-sequence uniqueness, non-Gaussian limiting law, complete OS package,
separated smooth kernels, or finite-image Möbius covariance is obtained.
The manuscript does rigorously rule out a macroscopic nonlinear
prediction gain below the stated grid scale, and supplies a reusable
original-model comparison at and beyond the microscopic spacing-two
case. Its next unresolved task is control of the retained correlated
grid record or a different quantity that survives this reconstruction.
