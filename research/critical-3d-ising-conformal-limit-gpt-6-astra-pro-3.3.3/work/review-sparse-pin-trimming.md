# Independent review of sparse pin trimming

2026-10-07. Reviewer: audit-current-mixing, Ising 3.3.3.

**Verdict: accepted as stated.** All 444 lines of the frozen author note,
TR1–TR29 including the explicitly unproved TR27 question, have been read.
The proof was independently recomputed below. No mathematical or scope
repair is required. The author file and all unit and peer files were
left unchanged.

The accepted theorem removes close observed pairs at vanishing target
posterior cost and obtains a small conditional-influence matrix for
the retained actual marginal. It does not identify the full posterior
with a continuum record or with its polynomial subspaces.

## 1. Frozen identity and proof inputs

Author: `audit-native/sparse-superposition-probe/sparse-pin-trimming.md`.

- 24,219 bytes / 444 lines.
- SHA-256: `17bcb925de009fdec8d42203f2e5a1196990dc201784110a198efd6dc82cbe5b`.
- Git blob: `21baddce4f0f620eb4f27846fa2a6cbf25c699dc`.

The primary input is Ding–Song–Sun,
[A New Correlation Inequality for Ising Models with External Fields,
arXiv:2107.09243v3](https://arxiv.org/pdf/2107.09243v3), Theorem 1.1,
equation (1.3). I directly reopened the original PDF and HTML, read the
theorem, its original §2 induction and Lemma 2.1, and the explicit
single-pin specialization in §3, equations (3.1)–(3.2). The theorem
allows arbitrary signed background fields and nonnegative perturbations,
including permitted infinite fields. The original proof suffices; no
later replacement proof or Appendix C argument is used here. The PDF
itself identifies v3 as 28 March 2022.

The published own `work/sparse-row-norm.md` was reread through its full
row proof, SR1–SR8; its rest and the complete old-unit review were also
read. Its published identity is SHA-256
`a9f1cf590c49dbba07489c0f8557275e0ac9954f429db622865a238b70a77e83`,
Git blob `c9e9e7eb50a441dd914eb8ece2d5d3829bce50ae`. The proof supplies the
fixed-strength all-moment bound used only for deleted records. That
consequence is independently derived in §7 below, not accepted merely
from the old review's verdict.

The own SL and SM notes fix the sparse normalization; their relevant
interfaces were previously fully audited in this branch. The TR note
contains their needed definitions, so neither continuum linear
projection theorem is required for TR1–TR26. The finite zero-field
absolute Wick bound is the usual actual-Ising even-moment bound, with
signed coefficients handled by absolute values.

The peer sparse/Gaussian comparisons and Unit 2 reveal-stage supplement
are contextual. I reopened their stated scope and the relevant
finite-stage passage; they are not assumptions in the trimming proof.
This review does not recertify their entire historical proofs or treat
a full-record Gaussian calibration as an actual-Ising posterior law.

## 2. Normalized influence after arbitrary pins

Fix a finite ferromagnetic graph and its original zero-field law.
In the DSS theorem take the perturbation infinite at the newly revealed
site j and zero elsewhere. Put every previously fixed spin into the
arbitrary background field with its specified sign; leave the background
at j finite. The theorem's condition on simultaneous infinities is
satisfied. At the pinned sites the perturbation is zero, and at j the
background is finite.

Its zero-background right side is exactly twice G(x,j), by spin flip
and the probability one-half of each value of sigma_j. FKG supplies the
nonnegative sign. Thus

\[
0\le d_{xj}(\eta):=
\frac{E[\sigma_x\mid\eta,\sigma_j=+1]
      -E[\sigma_x\mid\eta,\sigma_j=-1]}2
\le G(x,j).
\tag{RT1}
\]

Finite extra fields can be included in the background. A site already
pinned has zero jump; at x=j the jump is one. These limiting cases agree
with the author's conventions. The reference G remains the correlation
of the original graph with all fields zero, not the covariance of a
conditioned marginal.

For a real linear source X, linearity and the triangle inequality yield

\[
|d_{Xj}(\eta)|\le\sum_x|w_x|G(x,j)=F_j^{\rm abs}.
\tag{RT2}
\]

Nonnegative weights additionally give a nonnegative jump and identify
this deterministic budget with E[X sigma_j]. The signed-source finite
statement does not use that identification.

For any binary conditional law with mean m, write the two values of
the conditional source mean as a_+ and a_-. Direct two-point algebra gives

\[
E[X\mid\eta,\sigma_j]-E[X\mid\eta]
=\frac{a_+-a_-}2(\sigma_j-m),
\qquad
E[|\text{increment}|^2\mid\eta]
=(1-m^2)d_{Xj}(\eta)^2.
\tag{RT3}
\]

Combining RT2 and RT3 proves TR3 with coefficient one. In particular,
there is no division by a small conditional variance. A bound merely
on the unnormalized conditional covariance would not justify this step;
the directly used DSS specialization does.

## 3. The full posterior loss and the random-set sigma fields

For deterministic T subset S, reveal S minus T one site at a time,
starting with all spins of T. Consecutive conditional expectations are
an L2 martingale. Distinct increments are orthogonal. Hence

\[
\|E[X\mid\sigma_S]-E[X\mid\sigma_T]\|_2^2
=\|E[X\mid\sigma_S]\|_2^2-
 \|E[X\mid\sigma_T]\|_2^2
\le\sum_{j\in S\setminus T}(F_j^{\rm abs})^2.
\tag{RT4}
\]

The exact equality is valid without centering X. Every intermediate
conditioning pattern is permitted by RT1, including mixtures of signs.

If S is independent of the spin configuration and T=T(S) is any
set-valued function of S, then T is also independent of the spins. For
every realized mask s and its t=T(s), conditioning additionally on s does
not change the conditional spin law given sigma_t. Therefore, as actual
conditional expectations on the joint mask/spin space,

\[
E[X\mid S,T,\sigma_T]=E[X\mid T,\sigma_T]=M_T.
\tag{RT5}
\]

Since T is determined by S, it can be suppressed on the left. This
proves the author's random-set sigma-field assertion, not just an
identity after averaging. Mask flags cannot supply discarded spin values.
No independence among retained indicators is needed.

Average RT4 over S. Tonelli for the finite nonnegative sum gives TR5.
For the isolated-site rule, a deleted j requires xi_j=1 and some neighbor
k with xi_k=1. Independence is used at this original-mask stage only:

\[
P(j\in S\setminus S^\circ)
\le\sum_{k\sim j}P(\xi_j=\xi_k=1)
=\pi_j\sum_{k\sim j}\pi_k.
\tag{RT6}
\]

This yields TR6 for arbitrary dependent geometric decisions produced by
the prescribed trimming. It does not replace that decision with a new
independent thinning experiment.

## 4. Actual marginal influences and the heat-bath form

For the marginal on a deterministic set T, conditioning on its other
spins is exactly conditioning the full original Ising model on those
spins while integrating all hidden spins. Thus RT1 applies directly to
every pattern in the definition of its Dobrushin coefficients. The TV
distance between two Bernoulli laws on plus/minus one is half their
magnetization difference. Consequently

\[
c^T_{ij}\le G(i,j)\quad(i\ne j),\qquad c^T_{ii}=0.
\tag{RT7}
\]

An effective pair Hamiltonian for the marginal is neither asserted nor
needed. Individual coefficients need not be symmetric, but their G
majorant is symmetric. Row and column bounds both follow when the
majorant has a row bound.

For m_T(eta)=E[X given sigma_T=eta], its half-oscillation in coordinate i
is bounded by F_i^{abs}. The rate-one-per-site heat-bath summands are
conditional orthogonal projections minus identity. Thus their exact
Dirichlet form is

\[
-E[m_TL_Tm_T]
=\sum_i E\operatorname{Var}(m_T\mid\sigma_{T\setminus i})
\le\sum_i(F_i^{\rm abs})^2.
\tag{RT8}
\]

The conditional variance in each summand is at most the squared
half-oscillation, since the variable has only two possible values.
There is no extra factor two and no normalization by the number of
retained sites. No spectral-gap theorem is being used to prove TR9.

## 5. Plane normalization, deletion rate, and explicit constants

The actual-model premise is (P), with 1<p<2, not a proved critical
power exponent. The positive source f is smooth, compactly supported,
and a positive normal distance d from the plane. At each real mesh
0<a<=1/2 the relevant supports are finite. With the author's constants,

\[
|\Lambda_a|\le K_Ea^{-2},\qquad
\pi_z\le\alpha C_\pi a^{2-p},\qquad
F_{a,N,z}\le C_Fa^{p/2}.
\tag{RT9}
\]

The first bound follows from (2R/a+1)^2 <= (2R+1)^2 a^-2. The last uses
G_N<=G_infinity, the distance d/a, and the bounded Riemann sums
of f: the source factor a^{3-p/2}, the a^-3 source count, and the a^p
correlation factor leave a^{p/2}. Positivity permits GKS comparison of
the source sum. All constants are independent of N and a.

For r_a=ceil(a^-gamma), 0<gamma<(2-p)/2, the number of distinct lattice
neighbors in the infinity ball is 4r_a(r_a+1)<=8r_a^2. The author's
16r_a^2 choice is safely weaker. Inserting RT9 into RT6 gives the exact
power budget

\[
K_Ea^{-2}\,C_F^2a^p\,
 (\alpha C_\pi a^{2-p})^2\,16r_a^2
=16K_EC_F^2C_\pi^2\alpha^2a^{2-p}r_a^2.
\tag{RT10}
\]

Since r_a<=2a^-gamma, this tends to zero with exponent
2-p-2gamma>0. This is the squared error of the full target posterior,
uniformly over outer boxes; it is not a count-only or linear-prediction
approximation.

The retained sites are mutually farther than r_a. Define all potential
rows from the original mask with the infinite-volume correlation, as
in TR16. Pathwise, every retained off-diagonal row of every G_N is
bounded by that potential row. Hence there is one mask event for all N,
not an event that changes after the outer-box limit. The proof never
conditions on a site being retained when applying independence.

The infinity-norm shell count is 8k. With the diagonal excluded,

\[
EV_{a,z}\le\alpha A_0,\qquad
b_a^{\rm row}\le A_1r_a^{-p},\qquad
\operatorname{Var}V_{a,z}
\le\alpha A_2a^{2-p}r_a^{2-2p}.
\tag{RT11}
\]

The stated A_0,A_1,A_2 follow by integrating k^{1-p} up to D/a and
k^{1-2p} above the integer r_a. The former needs p<2; the latter needs
p>1. If the radius already exceeds the window diameter, the far sum is
empty and the same estimates hold.

## 6. Bernstein tail, small strengths, and the volume order

For a centered weighted Bernoulli variable X_j with weight w_j<=b,
E|X_j|^k <= w_j^{k-2}E X_j^2 for k>=2. Expanding its exponential,
using log(1+u)<=u and 1/k!<=1/(2*3^{k-2}), and summing independent terms
proves the displayed mgf bound in the author note. Substituting
s=epsilon/(v+b epsilon/3) into the exponential Markov bound yields

\[
P(Y>\varepsilon)
\le\exp\{-\varepsilon^2/[2v+(2/3)b\varepsilon]\}.
\tag{RT12}
\]

This choice supplies the bound whether or not it is the exact optimum.
For v=0 the centered sum is zero, so the result is trivial and no
endpoint mgf issue is needed. A union bound over all potential rows,
of cardinality at most K_Ea^-2, proves TR19 with its displayed constants.

The variance-to-linear-term ratio is a constant times
alpha*(a r_a)^{2-p}/epsilon. Since gamma<1, a r_a tends to zero. Thus,
for any fixed epsilon>0 and bounded range of strengths, it is eventually
at most one uniformly. The denominator in RT12 is then at most
(4/3)A_1r_a^-p epsilon, giving exactly TR20.

For nonzero rho take alpha_0=(4A_0)^-1 and epsilon=1/4. On the author's
single event, each retained row of G_N off the diagonal is at most
A_0 alpha+1/4<=1/2. Symmetry of the G_N majorant gives the column bound
for c as well. The failure probability is

\[
P(\mathcal G_a^c)
\le K_Ea^{-2}\exp[-3r_a^p/(16C_G)].
\tag{RT13}
\]

It tends to zero faster than any fixed mesh power. The event, and the
sufficiently-small-mesh threshold for alpha in (0,alpha_0], are common
to all outer boxes. Empty retained sets satisfy the convention. For
rho identically zero the conclusions are trivial without defining
alpha_0 by division by zero.

The target Dirichlet form is at most C_F^2a^p|B_a|. Averaging gives the
claimed O(alpha) budget. With m=K_E C_pi alpha a^-p,
E exp(t|B|)<=exp((exp(t)-1)m). At t=log 2 this gives the exact bound
P(|B|>2m)<=exp(-(2log2-1)m). This proves TR23. Its vanishing assertion
uses a fixed positive alpha, as the author specifies.

At fixed a there are finitely many source and observation spins and
finitely many masks. Free-box convergence of finite spin moments implies
convergence of all their joint probabilities. Finite energy at finite
beta_c gives positive limiting probability to every finite pattern, so
the conditional means and conditional probabilities are ratios with
nonzero limits. For each fixed mask the influence coefficient is a
maximum over finitely many patterns and also converges. Posterior norms
are finite sums of these convergent quantities. This verifies the
N-first passage for TR15, TR21 and TR22 without constructing an
infinite-plane conditional law or interchanging N with a mesh-uniform
conditional supremum. The mesh can then approach zero through arbitrary
real values.

## 7. Deleted records: all finite moments and dependence retained

Put b=a^{p/2}/c, Z_D=b^2|D|, Z_B=b^2|B|. The original deletion estimate
without its target F^2 factor gives

\[
EZ_D\le C\alpha^2a^{2-p-2\gamma}\longrightarrow0,
\qquad 0\le Z_D\le Z_B.
\tag{RT14}
\]

Every fixed positive moment of Z_B is uniformly bounded at fixed alpha.
For example its exponential moment is bounded using
exp(s b^2)-1<=C_s b^2 on the bounded interval 0<a<=1/2, together with
b^2 sum pi_z<=C alpha. This includes noninteger moments by comparison.

For completeness, SR8 gives
P(g>M_0+R)<=min(1,C a^{theta R-2}) with its constants independent of R.
For R>=2/theta and a<=1/2,

\[
P(g>M_0+R)\le4C\exp[-\theta(\log2)R].
\tag{RT15}
\]

Tail integration gives every fixed positive moment of g uniformly.
The same calculation works with the infinite-state row majorant and
thus simultaneously dominates all the outer boxes. Strength is fixed
in these constants.

For any fixed bounded h and each fixed mask, zero field and covariance
positivity give

\[
E_N\left|b\sum_{z\in D}h(az)\sigma_z\right|^2
\le\|h\|_\infty^2 g_{B,N}Z_D.
\tag{RT16}
\]

Cauchy–Schwarz applied to sqrt(Z_D) and g sqrt(Z_D) now gives

\[
E[gZ_D]\le(EZ_D)^{1/2}(Eg^2Z_D)^{1/2}
\le C_\alpha(EZ_D)^{1/2}\longrightarrow0.
\tag{RT17}
\]

The final uniform constant follows from Z_D<=Z_B, the fourth moment
of g and the second moment of Z_B. Their independence is not assumed.
This checks TR25's precise two-factor application.

For the 2m-th moment, expand the spin sum, replace coefficients by
absolute values, and use the actual zero-field Wick upper bound. Every
pairing contributes the m-th power of the same positive quadratic sum,
so

\[
E_BE_N|R(h)|^{2m}
\le(2m-1)!!\|h\|_\infty^{2m}E_B(gZ_D)^m\le C_{m,\alpha,h}.
\tag{RT18}
\]

RT15 and the Z_B moments bound the last expression by Hölder. Taking
a fixed 2m>q and interpolating with RT17 proves convergence to zero in
Lq for every finite q>2. For 0<q<=2, Jensen or the elementary Lq/L2
comparison suffices. Thus the all-finite-Lq claim includes both small
and large q and is uniform in N.

For products of a fixed number of records, telescope the full-minus-
trimmed difference. Each term has one deleted record tending to zero
in the required finite Lq and finitely many other records with bounded
higher moments. Hölder completes the argument. The same works with
fixed bulk variables whose requisite moments are uniformly bounded.
The full and retained records therefore have identical fixed-test joint
limits and mixed moments whenever those limits exist. The factor 1/alpha
in the alternative record convention is harmless because alpha is fixed.
Neither the number of tests nor their degree or coefficients is allowed
to grow silently with a.

## 8. Finite-degree caution, four-arm example, and reveal stages

The author correctly separates the loss of the full conditional mean
from the loss of a best degree-bounded approximation. The sigma fields
are nested, but the corresponding polynomial subspaces need not capture
the same retained information. RT4 does not give an upper bound for the
difference of the complete degree-at-most-three explained variances.
TR27 is explicitly a question and not part of the accepted theorem.

The four coordinate arms form a genuine induced nearest-neighbor tree:
vertices from distinct arms away from the center have lattice L1
distance at least two and do not acquire extra edges. Summing a chain
of L edges gives t=(tanh K_0)^L, where K_0 may equal beta_c. Conditional
on the central spin, endpoint spins are independent with conditional
means t times that spin. Consequently the endpoint pair correlations
are exactly t^2 and the marginal influence row sums are at most 3t^2.

For three fixed other endpoints, the central-spin posterior mean is
tanh(k*(sigma_2+sigma_3+sigma_4)). Its contribution to sigma_1 is
multiplied by t. Solving the two scalar equations at sums 3 and 1 gives

\[
A=\frac{t^2(1+t^2)}{1+3t^2},\qquad
B=-\frac{2t^4}{1+3t^2},
\tag{RT19}
\]

since tanh(3k)=(3t+t^3)/(1+3t^2). Thus TR28 is exact. In the heat-bath
generator only the sigma_1 update acts nontrivially on the function
sigma_1, proving TR29. All endpoint configurations have positive
probability. Hence its cubic monomial is not a linear function merely
up to marginal null sets. B is nonzero for every finite L and K_0>0.
Degree one fails to be invariant even when the Dobrushin bound is
arbitrarily small and endpoints are far apart.

This example establishes only non-invariance. It is not a counterexample
to TR27, is not a full critical cubic box, and does not refute the original
scaling-limit target. The author states each of these boundaries.

For independent stages with exponential reveal probabilities, the
probability of no reveal is the product of the stage no-reveal
probabilities. Their union therefore has the same exponential form
with the sum of strengths. Conditional on the union mask, the stage
flags remain independent of the spin configuration; observing a site
repeatedly returns the same spin. Consequently

\[
E[X\mid\text{all stage flags and revealed spins}]
=E[X\mid\text{union mask and its spins}].
\tag{RT20}
\]

Subdivision of a fixed total strength supplies no further information.
This elementary identity is compatible with the explicitly cited prior
Unit 2 baseline increment result and is not presented as a new lower
bound. Increasing total strength changes the expected row budget
A_0 alpha; no reset of that budget under signed baseline conditioning is
justified here.

## 9. Accepted scope and completion record

The theorem is conditional on the actual upper bound (P), 1<p<2. It
requires neither (R) nor a field law or Gaussian assumption. It gives
vanishing squared posterior loss, high-probability uniform row and
column influence bounds for the actual retained marginal at small fixed
strength, a target Dirichlet budget, and preservation of fixed smooth
record limits and all fixed moments. All finite graph statements precede
outer-volume exhaustion; the mesh statements cover all sufficiently
small real meshes. Strength limits or growing trial degrees are absent.

The Gaussian discussion is conditional: Gaussian joint body/trace data
have a linear conditional mean, but transferring a whole microscopic
polynomial optimum is a separate theorem, and neither statement identifies
the complete microscopic posterior. Poincare or heat-bath spectral
information alone is not identified with raw polynomial degree. No
full-plane sufficiency, actual non-Gaussian lower bound, conformal
invariance, or full-grid scaling limit is proved.

This review records a complete read and independent recalculation of
TR1–TR29 and their limit and scope statements. It uses no numerical
checker as a substitute for proof and makes no mutation to the reviewed
artifact. The frozen author identity above is the acceptance target.


## Publication adoption record

The root read all 444 author lines and all 477 lines of this review. Every preceding review byte is preserved. The [published author note](sparse-pin-trimming.md) changes only its opening status and adds a publication/scope note; no mathematical repair was needed. The original DSS proof, rather than the withdrawn later alternative proof, is the correlation input reviewed here. The two finite cautions do not resolve the explicit quantitative approximation question TR27.
