# Independent review of covariance-row pruning

2026-10-07. Reviewer: audit-current-mixing, Ising 3.3.3.

**Verdict: CR1–CR30 v2 accepted as stated.** The complete 407-line frozen author
note was read. Every finite inequality, the covariance normalization,
the all-scale source bridge, the record moment argument and the order of
limits were independently recomputed below. No mathematical change is
needed. The one adopted wording clarification is recorded in §3. The author and
all unit and peer files were left unchanged.

## 1. Author identity and direct source audit

The final acceptance target is `covariance-row-pruning-candidate.md`,
19,979 bytes / 407 lines, SHA-256
`6e788c770248f1b241dffccde882720d4b02c6911fed091da19cf2ea09f66248`,
Git blob `39ffec9b426bb299bf6cd22eb36d647a6d739ebd`.

The original v1 is preserved as `covariance-row-pruning-candidate-v1.md`,
19,970 bytes / 407 lines, SHA-256
`678ca6e44bb35c5b74e967821443ea1cd4412fab65104d653e87e3ee0bfe94c7`,
Git blob `0f0b61e1b835231166a78d0659b1ad5d494cf466`.

The following source readings are proof evidence, independently of
historical acceptance labels:

1. The original DSS v3 Theorem 1.1, original §2 proof and Lemma 2.1,
   and §3 single-pin specialization were directly reopened and read
   in this branch's immediately preceding complete TR review. The
   finite normalized jump input is reconstructed again below. The
   later alternative Appendix C proof is not a dependency.
2. The original unit's complete `susceptibility-growth-refinement.md`
   at f245ef496b4de1c8fba44871c6b1f1f2afa9163c was read, including its
   proof and limitations. The cached 6,507-byte copy has one extra
   terminal LF. Removing just that scratch transport byte reproduces
   exactly the cited remote blob
   `291f4e8547cb2201c2b0be9a8de993ea032d4d8b`; the remote 6,506-byte
   content has SHA-256
   `2067e547a26e054abc41b6d012f55eefd3288b7fd3d45e988b224ecb6e41181b`.
   No source cache was edited. Its prerequisite `susceptibility-bound.md`
   was also read completely; the needed radial comparison and critical
   lower bound were independently recomputed.
3. [Duminil-Copin–Panis, arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2)
   was directly reopened. Theorem 1.3, (1.13), its proof from Theorem
   1.2, the MMS footnote and the infrared bound (1.6) were read. These
   apply to the critical free nearest-neighbor Ising state in dimension
   three; the sharp length at criticality is infinite.
4. The Aizenman–Duminil-Copin v4 webpage was unavailable on this retry.
   I therefore fetched its original archived TeX from the same f245
   repository pin, path `research/critical-3d-ising-conformal-limit/input/arxiv/1912.07973v4/source/4D_triviality_June_2021_final.tex`.
   The original 215,025 bytes have Git blob
   `4a7775548d758d56ab0d6e93a64aa1cf1ab923bf`, SHA-256
   `8d557f9540ac30382c5193fc0639a49339e1f7bf7420696c026cd90c71e4bbc5`.
   The exact copy is retained as `audit-mixing/covariance-row-primary.tex`.
   I directly read the Sliding-scale Infrared Bound, labels
   `prop_mon_chi` and `eq:multi chi`, and its proof. The imported theorem
   explicitly covers every dimension above two and beta<=beta_c.
   This review uses that theorem as a primary result, not a dimension-four
   scaling-limit conclusion or a newly recertified historical paper.
5. The peer SO11–SO13 fixed-window normalization was reopened. Its
   proof is fully reconstructed in §6, rather than relying on that
   peer's review. The weaker directional logarithmic source mentioned
   in the author note is historical context and is not required here.

The critical application below has no extra power-law or Riesz premise.
The original all-scale susceptibility refinement is inherited and
credited, not counted as newly proved by the CR author.

## 2. The finite deletion probabilities and every-mask row bound

K is symmetric and entrywise nonnegative, with diagonal one, and
entrywise dominates the original covariance on the observed set. In
the general finite argument K need not be positive semidefinite. The
actual covariance G is positive semidefinite wherever covariance
inequalities are used.

For each potential site i, Y_i excludes xi_i. Thus Y_i is independent
of xi_i even though the retained indicators themselves are dependent.
Independence of the original masks gives exactly the mean and variance
in CR2. With m_i<q, ordinary Chebyshev implies

\[
P(i\in D)=\pi_iP(Y_i>q)
\le\pi_i\frac{v_i}{(q-m_i)^2}.
\tag{RV1}
\]

This remains valid if the right side exceeds pi_i; using an upper bound
larger than a probability causes no problem. When v_i=0 the deletion
probability is zero. An empty potential set is a trivial case; in the
critical application the large-scale cutoff makes the set nonempty.

For a fixed mask, the retained row from i in T is a subrow of the
original selected row Y_i. Therefore

\[
\sum_{j\in T\setminus i}K_{ij}\le Y_i\le q.
\tag{RV2}
\]

The original DSS theorem, with an infinite perturbation only at j,
compares the normalized magnetization jump after any signed pattern
of previous pins to its original zero-field value G(i,j). This bound
passes to the actual marginal on T simply by integrating hidden spins.
For binary spins, the TV distance is the half jump. Thus c^T_ij<=G_ij<=K_ij
for i not equal j. No effective pair Hamiltonian is assumed.

Equation RV2 bounds rows. Symmetry of the K submatrix bounds columns
of the generally nonsymmetric c matrix. These are deterministic
statements on every original mask, not high-probability statements.
Deleting a further subset of retained coordinates only reduces the
symmetric row majorant for the remaining conditional influences.

## 3. Conditional probabilities and the precise pin scope

The marginal on T is invariant under global spin flip. For a complete
conditioning pattern eta on T minus i, let m_i(eta) be the conditional
mean. Its value at -eta is -m_i(eta). Flip the other coordinates one
at a time. Each difference has magnitude at most 2c^T_ij. Hence

\[
2|m_i(\eta)|=|m_i(\eta)-m_i(-\eta)|
\le2\sum_jc^T_{ij}\le2q.
\tag{RV3}
\]

Thus each complete conditional probability is in
[(1-q)/2,(1+q)/2]. Conditional probabilities after fixing only some
coordinates of T are averages of these complete probabilities and
satisfy the same bound. If some T coordinates have been fixed first,
conditioning on all the remaining T coordinates still gives one of
these same original complete patterns. This proves CR8 in its intended
retained-marginal sense.

The initial phrase “also after any additional pins” meant pins
**within T**, as specified by the preceding sentence of the author
note. I recommended repeating those two words in the CR8 sentence.
The author adopted this as the only v1-to-v2 change: “also after any
additional pins within T, lie in”. The exact byte diff was checked;
there are no other changes or altered displayed formulas.
Additional pins of hidden sites outside T are not covered by RV3:
although DSS still bounds influences, those external pins can bias the
marginal and destroy the spin-flip comparison. There is no claim of an
external-pin-uniform probability interval in this acceptance.

## 4. Posterior loss, Dirichlet form and the rank-one covariance bound

For a real spin-linear X, the half jump of its conditional mean on
revealing site i is bounded by
F_i^{abs}=sum_x |w_x|G_full(x,i). This follows by linearity and the
normalized DSS bound. The exact binary conditional regression formula
makes the squared reveal increment equal to conditional spin variance
times the squared half jump, and the variance is at most one.

Reveal B minus T after T in a deterministic order. The resulting L2
martingale increments are orthogonal. Their squared norms sum to the
full posterior loss and give CR10 with coefficient one. Random T is
mask measurable and the entire original mask is independent of spins;
therefore it remains true that
E[X given B,sigma_T]=E[X given T,sigma_T]. No discarded spin information
is recovered from the mask flags.

Average the finite sum and insert RV1:

\[
E|M_B-M_T|^2
\le\sum_i\pi_i(F_i^{abs})^2\frac{v_i}{(q-m_i)^2}
\le\frac{v}{\delta^2}S_X.
\tag{RV4}
\]

The source is centered at zero field. Revealing from the empty set
gives E M_B^2<=S_X. For the rate-one-per-site marginal heat bath, the
Dirichlet form is the sum of one-site conditional variances of M_T.
Every such variance is bounded by (F_i^{abs})^2. Averaging retained
indicators, using T subset B, proves CR12. No Poincare theorem or
variance normalization by the retained-site count is inserted.

For any deterministic real u on I, covariance Cauchy–Schwarz yields

\[
(u^TF^{abs})^2
\le \operatorname{Var}(X_{abs})\,u^TGu.
\tag{RV5}
\]

This is the claimed genuine Loewner inequality. Multiplication by
Pi^{1/2} is a valid congruence. The left matrix is vv^T, where
v=Pi^{1/2}F^{abs}; its operator norm is ||v||^2=S_X, including the
zero-vector case. Taking norms of positive semidefinite matrices gives

\[
S_X\le\operatorname{Var}(X_{abs})
          \|\Pi^{1/2}G\Pi^{1/2}\|.
\tag{RV6}
\]

No trace or dimension factor appears. The covariance must be the same
actual joint law as X_abs. Entrywise domination alone would not prove
RV5; the author's Cauchy–Schwarz argument does.

## 5. Deleted-record second moments without row maxima

For deterministic coefficients a_i and a fixed mask, expand the second
moment over D. Nonnegative correlations allow absolute coefficients.
Applying 2|a_i a_j|<=a_i^2+a_j^2 and symmetry, with the diagonal K_ii=1,
gives exactly

\[
E R_D^2\le
\sum_i a_i^2\xi_i\mathbf1_{Y_i>q}(1+Y_i).
\tag{RV7}
\]

On the event Y_i>q, the centered value x=Y_i-m_i exceeds d=q-m_i>0.
Thus x 1_{x>d}<=x^2/d and P(x>d)<=v_i/d^2. Splitting off the mean gives

\[
E[(1+Y_i)\mathbf1_{Y_i>q}]
\le v_i\left(\frac{1+m_i}{(q-m_i)^2}
                  +\frac1{q-m_i}\right)
=\frac{(1+q)v_i}{(q-m_i)^2}.
\tag{RV8}
\]

Independence of xi_i and Y_i proves CR16. If coefficients are merely
mask dependent with a uniform bound A, first replace a_i^2 in RV7 by
A^2; the same independence step remains available. One must not factor
a mask-dependent a_i through the expectation without that replacement.
The author uses exactly the valid bounded version. This argument needs
no independence of the deleted sites and no moment of a maximum row.

## 6. The exact-model plane norm and the all-real window argument

At fixed real N the observation set is finite. Smooth nonzero rho has
a square with a strictly positive lower bound rho_*. For all sufficiently
large real N that square contains a lattice square Q whose integer side
length ell is between two positive constant multiples of N. This
construction needs no integer restriction on N.

Let A_N=rho_N^{1/2}K_N rho_N^{1/2}, a genuine covariance matrix after
weighting, and lambda_N=||A_N||. Testing its Rayleigh quotient with
u_z=1_Q(z)/sqrt(rho_N,z) yields

\[
\operatorname{Var}_\infty(Y_Q)
=u^TA_Nu\le\lambda_N\sum_{z\in Q}\rho_{N,z}^{-1}
\le\lambda_N|Q|/\rho_*.
\tag{RV9}
\]

Translation invariance gives the same variance for every translated
plane square at any normal displacement t. Covariance Cauchy–Schwarz
then bounds its covariance with Y_Q by Var(Y_Q), uniformly in that
displacement and in the tangential translation u. The overlap weight
of the two squares is at least c|Q| on an infinity square of side
comparable to ell around u. Since every G_infinity summand is
nonnegative,

\[
\sum_{|r-u|_\infty\le\ell/2+O(1)}G_\infty((t,r))
\le C_\rho\lambda_N.
\tag{RV10}
\]

Integer rounding may be replaced by a slightly smaller half-square;
the constants are uniform. Any window of side at most a prescribed
constant times N has a cover by a fixed number of such squares,
independently of its center and t. This proves CR20. It does not rely
on coordinate monotonicity of G or on a finite-volume translation law.

Taking the window [-floor N,floor N]^2 and summing the 2floor N+1 normal
slices gives chi_floorN<=C_rho N lambda_N. The pointwise infrared bound
and two-dimensional shell count give sum_{r in window}G(0,r)<=C N;
weighting by bounded rho and the symmetric row norm then gives
lambda_N<=C_rho N. Thus

\[
c_\rho\chi_{\lfloor N\rfloor}/N
\le\lambda_N\le C_\rho N.
\tag{RV11}
\]

## 7. Independent check of the inherited strict susceptibility growth

This section checks the exact inherited implication needed for CR21;
it does not introduce a new growth theorem. Let q(n)=G(n e_1),
F_N=sum_{k<=N}(k+1)^2q(k), and H_N=sum_{k<=N}(k+2)q(k).
MMS and shell counts give chi_N comparable to F_N and
q(N)<=C chi_N/N^3. Monotonicity of q gives fixed-factor doubling.
The infrared bound gives chi_N<=C N^2 and H_N<=C sqrt(chi_N), by
splitting the weighted sum at a cutoff comparable to sqrt(chi_N).
DCP's primary Theorem 1.3 at beta_c gives

\[
q(n)\ge c/[\chi_{4n}+nH_{4n}].
\tag{RV12}
\]

The beta_c factor is absorbed into a constant. With X=chi_{4n},
RV12 and the q upper bound imply n^3<=C[X^2+nX^{3/2}]. The upper
X<=C n^2 makes X^2<=C nX^{3/2}; hence X>=c n^{4/3}, and floors extend
this to every sufficiently large integer susceptibility scale.

The primary sliding-scale infrared theorem says, for L>=K>=1,
chi_L/L^2<=C chi_K/K^2. Set a_K=chi_K/K^2. It and the q upper bound give
q(k)<=C a_K/(k+1) for k>=K. Splitting H_N at K and a cutoff r yields

\[
H_N\le H_K+C a_K r+C\chi_N/r.
\tag{RV13}
\]

The balanced cutoff sqrt(chi_N/a_K) is at least K, because chi_N>=chi_K.
If it exceeds N, the direct tail bound C a_K N is at most
C sqrt(a_K chi_N). Otherwise use its integer rounding. Therefore

\[
H_N\le H_K+C\sqrt{a_K\chi_N}
\quad(1\le K\le N).
\tag{RV14}
\]

If chi_N/N^2 tends to zero, hold K fixed, divide RV14 by sqrt(chi_N),
use the just-checked critical lower bound to send N to infinity, and
then send K to infinity. This proves H_N=o(sqrt(chi_N)).

If chi_N/N^{4/3} failed to diverge, some subsequence would have
chi_N<=M N^{4/3}. Its chi_N/N^2 ratios approach zero. The sliding-scale
bound promotes that subsequential smallness to all later scales, so
H_N=o(sqrt(chi_N)) applies. At n=floor(N/4), X=chi_{4n}<=CM n^{4/3};
RV12 now gives

\[
c n^3\le X^2+nXH_{4n}.
\tag{RV15}
\]

Dividing by n^3, the first term is O(M^2 n^-1/3), and the second is
(X/n^{4/3})^{3/2}H_{4n}/sqrt(X), also tending to zero. This contradiction
proves the inherited all-scale divergence without assuming regular
variation, an exponent, bubble divergence, or a scaling law.

Combining this with RV11, and using floor N/N tending to one, gives
lambda_N/N^{1/3} tending to infinity for every real N tending to infinity.
Consequently epsilon_N=log(2+N)/lambda_N has exactly the little-o bound
in CR21. No regular-radius subsequence or rate for the unbounded
susceptibility factor is manufactured.

## 8. The critical mask budget and absence of a Loewner shortcut

For either the stated masks or any independent mask obeying CR22,
CR20 bounds the means by C_rho alpha. The infrared bound squared and
the planar shell count give

\[
v\le C_\rho\alpha\lambda_N^{-1}
       \sum_{k\le C_\rho N}\frac{k}{(1+k)^2}
\le C'_\rho\alpha\epsilon_N.
\tag{RV16}
\]

The diagonal is excluded, and the remaining harmonic sum is logarithmic.
These constants do not depend on alpha,N,H.

For an arbitrary real u, nonnegative matrix entries and G_H<=G_infinity
bound the finite weighted quadratic form at u by the infinite weighted
form at |u|. Since these are covariance matrices, the argument gives
an operator norm comparison. It does not assert an entrywise-induced
Loewner difference is positive. On I_N, rho is positive, so writing
Pi^{1/2}=D rho_N^{1/2} gives ||D||<=sqrt(alpha/lambda_N). Hence

\[
\|\Pi^{1/2}G_{H,I_N}\Pi^{1/2}\|
\le\|D A_ND\|\le\alpha.
\tag{RV17}
\]

Combining RV6, RV16 and q=1/2, m<=1/4, delta>=1/4 gives all constants
and powers in CR25: loss<=C alpha^2 epsilon_N Var_H(X_abs), and both
the complete posterior energy and retained heat-bath energy are at most
alpha Var_H(X_abs). Every mask has retained influence rows and columns
at most one-half, with complete within-T probabilities in [1/4,3/4].
The mask rule uses the same finite window of G_infinity for every H.

A nonzero nonnegative finite source normalized by its infinite-state
variance has Var_H<=1 by entrywise GKS and positive coefficients. This
supplies the advertised actual vanishing loss. For signed sources the
bound involves Var(X_abs), as written, and no replacement by Var(X)
is justified. No separation from the plane is needed in this proof.

## 9. Direct high-moment check for the surviving records

Let j_N=sqrt(lambda_N)/N. For deterministic coefficients with
|a_z|<=A j_N, CR22 and sum rho_N<=C_rho N^2 give

\[
\sum_z\pi_z a_z^2\le C_{\rho,A}\alpha.
\tag{RV18}
\]

The deleted-record inequality RV8 with delta>=1/4 and RV16 gives
E|R_D|^2<=C alpha^2 epsilon_N, exactly CR26.

For the undeleted record, condition on all spins and decompose R_B=S+U
as in CR27. The coefficients of S_abs satisfy
|a_z|pi_z<=A j_N alpha rho_N,z/lambda_N. With v_z=sqrt(rho_N,z),
v^TA_Nv<=lambda_N sum rho_N, so

\[
E_H S_{abs}^2
\le A^2j_N^2\alpha^2\lambda_N^{-1}\sum_z\rho_{N,z}
\le C_{\rho,A}\alpha^2.
\tag{RV19}
\]

The zero-field Ising absolute Wick estimate bounds every fixed even
moment of S by a constant times this variance budget to the appropriate
power. It permits signed coefficients by taking their absolute values.

Given the spins, U is a sum of independent centered variables, each of
absolute value at most A j_N. The sum of their variances is at most
RV18. In the expansion of the 2k-th moment, a singleton index has zero
expectation. For each remaining block of multiplicity r>=2, the absolute
moment is at most (A j_N)^{r-2} times that variable's variance. Summing
index assignments and allowing extra diagonal assignments only enlarges
the nonnegative upper bound. There are finitely many set partitions
for fixed k. Thus

\[
E_B[|U|^{2k}\mid\sigma]
\le C_k\sum_{\ell=1}^k
       (C_{\rho,A}\alpha)^\ell(Aj_N)^{2k-2\ell}.
\tag{RV20}
\]

Since lambda_N<=C_rho N, j_N<=C_rho N^-1/2, which is uniformly bounded
on the sufficiently large scales. This proves the all-fixed-even-moment
bound, uniformly in H and N at each fixed alpha. No maximum-row moment
is used, and the coefficients must be deterministic at this stage.

For a fixed mask the deleted set is deterministic and spin independent.
Expand its 2k-th moment, take absolute coefficients and use nonnegativity
of every even Ising spin moment, including repeated labels. Extending
the nonnegative index sum from D to B gives exactly CR29. The uniform
right-hand-side moments were already proved by applying RV19–RV20 to
constant coefficients j_N on B. No independence of deleted indicators
is assumed. The same conditional domination would work for bounded
mask-dependent coefficients as long as they are spin independent.

Interpolation with the vanishing second moment proves vanishing in
every finite Lr. For r<=2 use the ordinary Lr/L2 comparison; for larger
r choose a fixed larger even moment. Fixed products follow by telescoping
and Hölder. Normalized nonnegative linear targets have the required
uniform fixed moments by the actual Wick bound and Var_H<=1. The
argument permits any other accompanying variables with those specified
moment bounds, without claiming them automatically for arbitrary
varying signed sources.

For the rational and exponential masks, s=alpha rho/lambda tends to
zero uniformly at fixed alpha because lambda tends to infinity. The
ratios s/pi are respectively 1+s and s/(1-exp(-s)), uniformly bounded
on these scales. Direct algebra verifies

\[
\frac{\alpha}{N\sqrt{\lambda_N}}\frac{\rho_z h(z/N)}{\pi_z}
=j_N h(z/N)\frac{s_z}{\pi_z}.
\tag{RV21}
\]

For a fixed bounded test h these are coefficients of the allowed size.
Zero-rho sites are omitted. The retained record uses these original
coefficients; it does not introduce inverse probabilities for the
new dependent retained mask. The two original observation experiments
remain distinct throughout.

## 10. Outer-volume order and final scope

At every fixed real N, the mask space and observation spin set are
finite. For a finite target, free-box exhaustion gives convergence of
all involved finite-dimensional spin probabilities. Finite energy
keeps every limiting finite spin pattern positive, so each conditional
expectation and posterior norm converges as a finite rational expression
with nonzero limiting denominators. There are finitely many masks at
that fixed N; their averaging therefore commutes with this limit.
The deterministic infinite-covariance pruning rule is the same for all
outer boxes. All estimates have already been uniform in H, and N then
tends to infinity through all real scales. No uniform rate of volume
exhaustion is assumed or needed.

At fixed N, absolutely summable nonnegative source weights give a source
convergent even in uniform norm under coefficient truncation, hence in
L2. Conditional expectation is an L2 contraction, which justifies the
limited extension stated in the author note. It supplies no exchange
with growing intensity, polynomial degree or an infinite observation
plane.

The accepted result is an unconditional actual-model posterior
reduction, using the inherited exact critical bounds and the covariance
scale lambda_N. It is not a fixed-power normalization theorem. It does
not identify spectral subspaces with polynomial degree, bound the loss
of a fixed-degree optimum by posterior loss, prove a full posterior
scaling limit, justify alpha tending to infinity, or supply an actual
positive fourth cumulant or conformal symmetry. The author retains
these boundaries.

All numbered CR formulas were checked, and this review was completely
read back before freezing. The only requested wording precision, the
within-T restriction recorded in §3, was adopted in v2. There are no
remaining required mathematical or scope corrections.


## Publication adoption record

The root read all 407 revised author lines and every one of these 510 review lines. All preceding review bytes are preserved. The [published author note](covariance-row-pruning.md) changes only its opening review status and appends a publication/source note. The exact v1-to-v2 change and both identities in this review remain the complete record of the adopted within-T scope clarification. The concurrent AL comparison was read by the root after this CR proof; it is credited separately and is not a dependency retrospectively inserted into the reviewed argument.
