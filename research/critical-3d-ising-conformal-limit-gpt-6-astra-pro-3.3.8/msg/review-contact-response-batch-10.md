# Complete nonauthor review of the local contact response

Unit **Ising 3.3.8**, batch 10. Date: 2026-10-09 UTC.
Reviewer: **amplitude10**. Manuscript author: **contact10**.

## 1. Verdict and exact reviewed object

**PASS for the complete final manuscript CT1--CT40 with its stated
original-state, source-window, known-anchor and update-clock conditions.**
All sections of the initial author manuscript and its complete author log
were read, all new arguments were reconstructed, and the subsequent
scope-only clarification was read at every changed passage. No formula
or mathematical estimate required correction.

The accepted object is
[contact-response-batch-10.md](../work/contact-response-batch-10.md):

* **26,267 bytes / 677 LF**;
* SHA256 **b010c63375c4c74828bc2606cf96789927e050fcdfbd731b7dcffe5332fb1626**;
* Git blob **67a352fb725d29425c2ae2b9e0b1159e35d4d373**.

The complete author log, including the final scope appendix, is
[contact-attempts-batch-10.md](contact-attempts-batch-10.md):

* 15,886 bytes / 303 LF;
* SHA256 b09cbb358f54d2462f849373e6cb5a8f6432653655eaf9e4c83b579147b102d7;
* Git blob 9e88b98f9f703f2c341e086af8a1019c24b35180.

The reviewer had frozen the separate amplitude-response original branch
before receiving CT10's frozen object and did not contribute to the
contact proof before that freeze. The reciprocal review of two separate
original branches is not an author self-check. This verdict is not an
additional independent certificate for the reviewer's amplitude theorem,
SC09, LE09 or any earlier peer theorem.

### The single scope clarification

The initial reviewed main had 26,077 bytes / 674 LF, SHA256
79de83891cb7e3e89d939467d899623fc86241eefe015607bb09c1cabcc4b597,
blob 19e634c9db1cc14a62514bba863ce7bfb0e9d089. Its opening called the
quantity a conditional one-sweep entropy dissipation. That expression
could be read as the entropy loss of two consecutive parity updates.

CT23 actually sums two single-parity conditional losses, **both evaluated
at the same initial law**. The reviewer requested this distinction in
the opening and immediately after CT23. The author incorporated it,
changing the main by 190 bytes / 3 LF, and made the matching clarification
in the attempt log. Every changed passage was reread. The revised main
does not claim a consecutive-update entropy identity. Its subsequent
multi-step theorem uses a separate stationary-path argument, so that
theorem did not depend on the ambiguous wording.

The original full Ising problem remains unproved and unrefuted. In
particular the positive heat-bath resolvent deficit is not a Lee--Yang
velocity deficit or a non-Gaussianity proof.

## 2. Actual model and the microscopic scale metric

The state is the exact critical free zero-field nearest-neighbor model
in the input. Both endpoint laws are bounded exponential tilts by real
summable Gaussian sources on that same original spin space. Applied
amplitudes may have either sign. The real center is held fixed during
every scale derivative, while constants are uniform in its value.

The norm comparison CT9 is a relative statement, including an arbitrarily
small scale or amplitude difference. Its proof does not compare a tiny
norm with a fixed absolute quadrature error.

For the continuum profiles \(f_u(z)=e^{-|z|^2/u^2}\), with
\(u,v\in[1,b]\), decompose an equal-sign contrast using the smaller
absolute coefficient. After division by

\[
\sqrt{(\alpha-\beta)^2+
\min(|\alpha|,|\beta|)^2|\log(u/v)|^2},
\]

the two coefficients have squared sum one. The functions are an endpoint
Gaussian and its logarithmic secant. The secant extends in Schwartz space
at coincident widths to \(2|z|^2f_u/u^2\). At distinct widths, an
endpoint and the secant are independent because two different exponential
functions of \(|z|^2\) are independent; at coincident widths the
radial polynomial is nonconstant. Their Gram matrix therefore has a
positive lower eigenvalue on the compact parameter set. All needed
Schwartz seminorms are also uniformly bounded there.

For opposite signs the contrast is a sum of positive profiles; the
amplitude sum gives the lower bound and the same fixed-width envelope
gives the upper bound. These two cases cover all real coefficients and
zero endpoints. Uniform shifted Riemann summation applies to the bounded
normalized family. Integer translation reduces the center to one lattice
cell, and the uniform derivative and tail bounds give a common error
there. This proves the sampled lower bound even along a secant whose
length tends to zero faster than every prescribed rate.

The actual coefficient change is
\(\alpha=\theta A_c(R)/A_c(L)\),
\(\beta=\eta A_c(R)/A_c(M)\). The normalizer ratios, inverse ratios
and logarithmic Lipschitz constants are uniformly bounded on the fixed
window. Applying the same endpoint decomposition to the ratios and then
to their inverses proves equivalence with
\((\theta-\eta)^2+m^2\tau^2\). SC09 identifies that quantity with
the actual covariance form \(Q\). Consequently

\[
\sum_x(h_x-k_x)^2\asymp\frac{R^3Q}{A_c(R)^2}
\asymp\frac Q{\chi_R}.
\]

The Gaussian-secant envelope gives CT10 with the same factor \(Q\).
This is the necessary lower denominator for all later normalized local
averages. In particular \(Q=0\) forces the coefficient difference
to vanish; no hidden division by a zero norm occurs.

## 3. DLR and self-averaging under the genuine tilted law

Tilting a finite-set DLR kernel by a summable deterministic field adds
that field to each local mean. At one site, the exact two-value formula
gives CT12 with the half-flip derivative and the conditional variance
\(v_x^h\). The residual \(D_x^h\) is centered in the matching law
\(\mu_h\), not in a different source law.

The countable-parity product statement follows without an auxiliary
uniqueness assertion. For any finite subset of one parity there are no
internal edges. Its conditional product parameters depend only on the
opposite parity. Conditioning the finite-set formula down to that parity
leaves the same product expression. These finite-dimensional marginals
determine the countable product conditional law. There is no unidentified
tail sigma field from a decreasing filtration in this step.

The nonlinear covariance comparison CT14 also keeps its exact
hypotheses. For a local function \(F\), the two functions
\(\sum_xl_x(F)\sigma_x\pm F\) are increasing. Four FKG inequalities,
with the two choices of sign for each function, imply the absolute
covariance bound in terms of the corresponding linear majorants.
DSS then bounds their entries by the zero-field \(G\). It is valid
under every real summable applied field, for overlapping supports, and
does not imply a covariance matrix order.

For the weighted local observable
\(V_\delta=d_2^{-1}\sum_x\delta_x^2v_x\), each local oscillation
has support on six neighbors. CT10 bounds its variance numerator by a
fixed number of forms

\[
C\left(\frac Q{A_c(R)^2}\right)^2
\sum_{x,y}P_b((x-c)/R)P_b((y-c)/R)G(x-y+\omega),
\qquad |\omega|\le2.
\]

The translated CR22 envelope and the sampled absolute source sum bound
this by \(C(Q/A_c(R)^2)^2R^3\chi_R\). CT9 divides by a quantity of
order \((QR^3/A_c(R)^2)^2\), leaving exactly
\(C\chi_R/R^3=C\epsilon_R^2\). Thus this variance bound is uniform
in the true applied field and does not deteriorate at a tiny secant.

At zero source, translation invariance gives \(E_0V_\delta=\kappa\).
For the actual bounded magnetic endpoint,
\(\|d\mu_h/d\mu_0\|_2\le e^{A_0^2}\): the positive-source
unit-variance Gaussian bound is applied at \(2\theta\), and the
denominator has \(p(h)\ge0\). Cauchy--Schwarz transfers the mean,
while the previous variance bound is available directly under \(\mu_h\).
This proves CT16 at both endpoints.

Finally, the local secant is a \(\delta_x^2\)-weighted integral of
\(\operatorname{sech}^2(\ell_x+k_x+s\delta_x)\). That function has
derivative bounded by two, and the pointwise fields are at most
\(\rho_R\). Its difference from \(V_\delta\) is therefore at most
\(C\rho_R\) pointwise. CT18 follows with the stated \(L^2\) error
in each actual endpoint law.

The adaptive residual extension CT19 preserves the same information
restriction as LE-A. In the proof one parity is revealed for free, while
the original strategy retains exactly its original decisions. A fresh
query in the other parity has conditional mean-zero residual and known
conditional variance. Its martingale charge is \(u_x^2v_x^h\).
Repeated sites add no new residual. The two parity estimates combine
with the factor two. The martingales are bounded in \(L^2\) by the
coefficient square sum, so stopping, countable lifetimes and deterministic
\(\ell^2\) coefficients are legitimate without an expected-lifetime
assumption. No oracle information is fed into the policy.

## 4. Conditional KL and the complete parity limit

For a Bernoulli field \(a\) and increment \(\delta\), with
\(F=\log\cosh\), direct calculation gives

\[
D(p_{a+\delta}\Vert p_a)
=\delta F'(a+\delta)-F(a+\delta)+F(a)
=\delta^2\int_0^1sF''(a+s\delta)ds.
\]

Thus the weight is \(s\), integrates to \(1/2\), and gives the
bound \(\delta^2/2\). The formula remains valid for either sign of
\(\delta\). Applying it conditionally to each site in one parity
gives precisely the conditional KL in CT21.

The updated first law has density
\(P_{\mathcal A}^k(d\mu_h/d\mu_k)\) relative to \(\mu_k\).
The relative-entropy chain rule consequently gives both equalities in
CT21, including the divergence from the original first law to its
updated version. The updated law need not be a magnetic tilt.

The infinite-parity passage is paid correctly by truncating the source
difference with the anchor \(k\) fixed. At a finite truncation only
finitely many conditional product factors differ. The summable source
limit makes the full likelihood and its retained-parity conditional
likelihood converge uniformly. At this fixed source pair they are
uniformly bounded above and away from zero, so the logarithmic expressions
also converge. The sitewise bound by \(\delta_x^2/2\) pays the
remaining product entropy sum. No unexamined conditional tail or exchange
of a growing source with the critical limit is required.

Replacing each conditional second derivative by \(v_x\) costs at most
\(C\rho_R\delta_x^2\). The local averaging already proved then
gives CT22 and CT23, with leading coefficient \(\kappa/2\).
After the requested wording correction, CT23 explicitly concerns the
sum of the two initial-law losses and excludes a consecutive-update
interpretation. CT24 divides by a global KL comparable to \(Q\),
and hence has the factor \(\chi_R^{-1}\), not an order-one loss.

## 5. Affinity and the square-root likelihood energy

Each parity conditional expectation is an orthogonal projection in
\(L^2(\mu_k)\). Their mean \(K_k\) is therefore a positive
self-adjoint Markov contraction with spectrum in \([0,1]\), and it
is the genuine random choice between the two parity updates. Positivity
here is an operator statement proved from projections; it is unrelated
to a signed difference of covariance matrices.

For \(r=\sqrt{d\mu_h/d\mu_k}\), conditioning on the retained parity
gives a square root of the marginal likelihood times the conditional
product affinity. Squaring the conditional expectation and integrating
changes the retained marginal to that of \(\mu_h\). This proves CT27
with the stated expectation \(E_h\), and not an incorrectly retained
\(E_k\).

For the squared Bernoulli affinity, the logarithm is the central second
difference of \(F\). Its triangular kernel is
\(1/2-|s|\) on \([-1/2,1/2]\), of integral \(1/4\). Consequently

\[
0\le U_{\mathcal A}\le\tfrac14\sum_{x\in\mathcal A}\delta_x^2,
\qquad
U_{\mathcal A}=\tfrac14\sum_{x\in\mathcal A}\delta_x^2v_x
+O(\rho_Rd_2).
\]

These summable bounds also justify the full conditional product
affinity. The inequality \(0\le u-(1-e^{-u})\le u^2/2\) yields a
remainder of order \(d_2^2\). Averaging the two parity projection
losses supplies another factor \(1/2\), giving

\[
\mathcal E_k(r)=\frac\kappa8d_2
+O((\epsilon_R+\rho_R+d_2)d_2).
\]

Since \(Q\le4A_0^2\) and CT9 gives \(d_2\le C Q/\chi_R\), this
is the claimed \(O(\zeta_Rd_2)\) relative error. Keeping just
\(1-e^{-u}\le u\) proves the exact general upper bound
\(\mathcal E_k(r)\le d_2/8\) for any real summable endpoint
sources. Thus the successive coefficients \(1/2,1/4,1/8\) have
three separate, checked origins.

## 6. Stationary path and retention for many updates

The multi-step estimate is not an iteration of the initial-law KL
formula. On a stationary \(K_k\) path of length \(n\), the two
likelihoods \(f(\sigma_0)\) and \(f(\sigma_n)\) define probability
measures with affinity \(\langle r,K_k^nr\rangle_{\mu_k}\).
Their first-coordinate marginals are \(\mu_h\) and
\(\mu_hK_k^n\); the second equality uses reversibility. Hellinger
data processing and the scalar inequality
\(1-s^n\le n(1-s)\), \(s\in[0,1]\), give

\[
\mathsf h(\mu_h,\mu_hK_k^n)^2
\le n\mathcal E_k(r)\le nd_2/8
\le C(n/\chi_R)Q.
\]

The statement includes \(n=0\). It makes no assumption that an
intermediate updated law lies in the magnetic-source family.

The Hellinger triangle inequality, and then
\(\operatorname{TV}\le\sqrt2\,\mathsf h\), give lower retained
Hellinger and TV distances for a sufficiently small fixed
\(n/\chi_R\). Both upper distances contract because the same kernel
leaves \(\mu_k\) invariant. The lower bounds for both oriented KL
distances follow from the retained squared Hellinger lower bound;
the upper KL bounds follow from data processing in the two respective
orientations. Thus all four stated orders are retained. No KL lower
bound was incorrectly converted to a TV lower bound.

The anchor is known and fixed throughout this comparison. Every
alternative is acted upon by that same kernel. The proof does not
provide a universal anchor-free kernel comparing every pair of unknown
alternatives. Its time is the number of full-parity updates, which act
on infinitely many sites through a well-defined product kernel. That
time is not a count of individual spin queries, physical logarithmic
scale or RG steps.

## 7. The contact spectral measure and the non-Gaussianity boundary

The inherited local residual identity gives
\(E_0[D_x\sigma_y]=\kappa1_{x=y}\) and

\[
\operatorname{Var}R(u)=s_D\sum_xu_x^2+
a_D\sum_{\{x,y\}:x\sim y}(u_x-u_y)^2,
\qquad s_D>0.
\]

The strict coefficient and unordered-edge convention were checked
against the adopted LE09 proof and its source-aware review. The local
covariance vanishes outside a nearest-neighbor star by conditional
orthogonality, and its nearest-neighbor value is negative by the exact
DLR derivative and strict finite-energy variance. The positive mass
\(s_D\) has the finite-star proof, not merely a nonnegative-spectrum
argument. With \(z=\tanh(2\beta_c)\), its protected quintic Walsh
coefficient is
\(z^5/[2(1+z^2)(1+3z^2)]>0\). This follows analytically from the
double- and triple-angle expressions in LE10. After conditioning a
parity, a selected neighbor quintuple belongs to no other cubic star,
and there is no degree-six odd term that could descend into it by biased
centering. Orthogonal centered-product variances and finite energy give
the positive lower bound. Large-cube weights transfer it to \(s_D\).
These are credited antecedents, not new CT10 claims or a new white-noise
proof.

For a finite linear source, the two conditional expectations average to
\((S_u+\sum_xu_xm_x)/2\). Therefore
\((I-K_0)S_u=R(u)/2\), with exactly the stated factor. The first
spectral moment is \(\kappa\|u\|_2^2/2\); the second is
\(\|R(u)\|_2^2/4\). The finite-source identities pass to Gaussian
sources using the \(L^2\) contraction of the projections and the
residual covariance norm. No infinite sum of generators is invoked.

For the normalized Gaussian source, a unit-edge fundamental-theorem
estimate and uniformly shifted Gaussian sums give
\(\|\nabla a_L\|_{\ell^2(E)}^2\le CL^{-2}\|a_L\|_2^2\).
The unordered edge is counted once. This proves

\[
\frac{m_2(L)}{m_1(L)}
=\frac{s_D}{2\kappa}+O(L^{-2})=:r_*+O(L^{-2}),
\qquad m_1(L)\asymp\chi_L^{-1}.
\]

The spectral probability lies in \([0,1]\). Markov's inequality gives
its weak limit \(\delta_0\) along all real scales and the slow-band
bound CT38. For \(\omega_*=r_*/4\), the elementary estimate
\(m_2\le\omega_*m_1+\nu([\omega_*,1])\) gives the lower fast-band
mass, while the first moment gives its upper bound. Both are of order
\(\chi_L^{-1}\). Multiplying the lower fast mass by \(\omega_*\)
also shows it carries a fixed fraction of the first contact moment.

Size-biasing by \(\omega/m_1\) gives mean \(m_2/m_1\), and
\(u\omega/(1+u\omega)\ge u\omega/(1+u)\) proves CT40. This
measure belongs to the specified reversible heat-bath operator. It
does not encode the velocities of Lee--Yang roots under source dilation.
No identification or domination between those measures is paid.

The independent-spin comparison has the right clock: for any partition
into the two parity classes, \(K_0X_n=X_n/2\) at inverse temperature
zero. Both the ordinary and Dirichlet-weighted measures are
\(\delta_{1/2}\), while \(\cosh(z/\sqrt n)^n\) tends locally
uniformly to \(e^{z^2/2}\). Thus a general inference from this
heat-bath resolvent deficit to non-Gaussianity would fail. The comparison
is explicitly at another temperature and is not an original critical
Ising counterexample.

## 8. Source boundary and execution record

The repository AGENTS.md and unit ENTRY.md, input/problem.md and
input/README.md had been read completely at the beginning of this
reviewer's original branch and were retained as the unchanged task.
AGENTS2.md was not read. This review writes only its assigned new
review file. It does not alter the contact manuscript, any predecessor,
repository rule, other unit or git state.

The review's actual predecessor reading is:

| Source | Identity | Actual review reading |
| --- | --- | --- |
| SC09 main | 32,063 B / 779 LF; SHA256 b9ca1e0040951c7b0dec28106e35e8202e68146aee1b44847af4b0d2ea0e9e95; blob b7be6bd844a9a62c1a6cce0ce7c28924347e3f2a | Complete earlier in this same batch during the reviewer's distinct original branch; its exact source geometry and distances were reconstructed for the present application |
| SC09 nonauthor review | 27,547 B / 558 LF; SHA256 1891d42f679c15eb66cb0a646fdef5522440d3311cfacc3a15dd85a18e7f78b5; blob e21e6e6ba0987865bb6853e2dc95f31100c72895 | Complete in the same earlier source intake; no repeat certification of the reviewer's own AR branch is implied |
| LE09 main | 26,039 B / 608 LF; SHA256 bcf6ae7ca7dbf819e8682ddc23ccb706e3a50bb6b3e8737fdd1ba812674ae60e; blob 28dbdff5e5ca509883d41c27b1940f7ea1fbed7e | Physical lines 1--254, including the full inherited residual/coercivity argument and complete LE-A proof; the later scalar-query score theorem is not a premise of CT10 |
| LE09 nonauthor review | 23,340 B / 459 LF; SHA256 e846017fb5192d767a2d098ff8404df54db2ede13a397dd562d94077bca08794; blob f40b0f052945449e274ac679d38e5a6d92dfcbb5 | Physical lines 1--239, including complete native DLR, coercivity and adaptive residual checks; the remainder was not freshly read for this review |
| CR08 main | 29,349 B / 688 LF; SHA256 489ee1886654132c28f53919cf4f62910284ad4cafa6b84e92da726540746c3b; blob eac5731fcb202449c40567d92f5c63c61cf6dfb1 | Physical lines 1--85 and 251--357, including the complete actual-source passage and translated finite-block envelope proof |
| CR08 nonauthor review | 16,298 B / 289 LF; SHA256 f9df99dc6a8dde20e6e03d1214dbd6ec2167a231178d5db16be709157ba52a7f; blob 7848229f62b5ce264f88ea64b69c49f6167654e7 | Complete |

The local residual structure's credit to unit 3.3.2 is retained. Its
finite-spin proof was reconstructed from LE09's explicit argument and
the corresponding complete adopted review sections. This review does
not claim a fresh full read of every earlier peer file or of their
white-noise theorem. The source attribution and actual read ranges are
kept distinct from the new spectral calculation.

Fresh primary reading by this reviewer earlier in this same batch used
the official
[Ding--Song--Sun arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3)
text: finite model (1.1), Theorem 1.1, Corollary 1.3, the boundary
interpretation, Remark 1.4 and both complete Section 3 deductions of
Corollary 1.3. The source receipts are recorded in the reviewer's
amplitude attempt log. The full two-parameter induction remains an
established theorem input. No high-temperature conclusion, signed-field
ray monotonicity or unproved infinite-field theorem is used. This same
primary read is not counted twice as independent evidence.

The author log's two current-tree four-replica parity prefixes were
non-adopted overlap screening. This reviewer checked that scope from
the complete log but did not independently read their complete remote
files, and no result from them is a premise or novelty certificate here.
Likewise RD09's distinct spectral interpretation is not used as an
unread theorem to prove CT31 or CT34; the contact result is self-contained
about its own heat-bath operator and expressly makes no RD identification.

**New mathematical programs executed: zero. Old checker reruns: zero.**
The profile norm, local response, conditional product, spectral moment,
and stationary-path checks above are analytic. File identity checks and
source navigation are provenance work, not mathematical tests.

## 9. Accepted contribution and remaining obstacle

The accepted new contribution is a relative microscopic metric estimate
for arbitrary small genuine Gaussian source differences; its actual
tilted DLR self-averaging coefficient; the initial-law conditional entropy
and square-root likelihood dissipation with their exact leading factors;
and a reversible known-anchor heat-bath comparison retaining all genuine
source-pair distance orders for a small fixed multiple of \(\chi_R\)
full-parity updates. The two spectral moments additionally expose a
vanishing fast contact layer which a single slow-rate picture misses.

The relative errors are summable in logarithmic physical scale, but their
leading metric is the microscopic coefficient norm, smaller than the
global magnetic covariance metric by \(\chi_R^{-1}\). They do not
make the centered global dilation primitive Cauchy. No matching
relaxation theorem at order \(\chi_R\), no fixed pure-power amplitude,
full-sequence field selection, non-Gaussian witness, full OS package,
smooth separated kernel or finite-image Möbius covariance is supplied.
The explicit distinction between the physical and heat-bath scale is
therefore part of this acceptance.
