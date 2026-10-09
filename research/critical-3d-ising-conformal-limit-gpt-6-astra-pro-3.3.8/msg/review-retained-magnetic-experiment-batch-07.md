# Independent review of the retained magnetic experiment, batch 07

Unit **Ising 3.3.8**. Reviewer: **interface07**, 2026-10-09 UTC.
Authors of the new argument: **retained07**, with **root** contributing
Section 10's concentration transfer.

**Verdict: pass after one explicit measurable-record clarification.**
The two-source relative-entropy loss, full Fisher loss, nonlinear
compression, common reconstruction kernel, fixed-ratio physical-source
comparison, true entropy derivative, exact-sufficiency obstruction, and
joint-Laplace linear-statistic theorem are valid as stated. The
harmonic-grid application is accepted with its separately reviewed
antecedent. These results preserve a magnetic experiment on the original
spin law; they do not identify its scaling limit.

The accepted object is the complete final
[retained-magnetic-experiment-batch-07.md](../work/retained-magnetic-experiment-batch-07.md):
**39,595 bytes / 957 LF**, SHA256
`37af5c24abbc5ee1f556bdd8b2fa4d78b582ded9e8e569ff6e369694ebfa08d8`,
Git blob `13ce35617ba1ed6691a960b6913815c464c7ad8a`.

The previous complete freeze, **39,228 bytes / 951 LF**, SHA256
`1669b000f472e7253ffb1ddc9130e319fd3d5419923ea89fe9ba9dbb9e31f6d2`,
was read in full. The two subsequently revised passages were then read
directly. They specify a standard Borel value space for the general
record in Section 10.1 and preserve the companion HG proof's actual
read-version chain. No inequality or proof calculation changed between
these freezes. The 957-LF identity is the final reviewed object.

## 1. Independence, correction, and the HG dependency gate

This reviewer did not author RE1--RE46 or contribute Section 10's
concentration argument before this review. The original
[root concentration contribution](root-linear-experiment-contribution-batch-07.md)
was also read completely: **8,620 bytes / 222 LF**, SHA256
`5e2ee0743426db2e7c98cd6cdd4ac77672fc3727da57dc842a08baf9dd86f747`.
The independent reconstructions of its proof appear below. The author's
own check of root's incorporated contribution is a coauthor check; this
report supplies the separate nonauthor check of that new argument.

The reviewer **is a coauthor of HG07** and the author of SP07. Accordingly
this report does not count the HG antecedent as a newly independent
proof. It checks the interface to HG and uses magnetic07's complete
[nonauthor HG review](review-harmonic-grid-response-batch-07.md), which
was read completely here: **22,007 bytes / 445 LF**, SHA256
`c7c2903d8e8d23fda06909868b07a65f2adf64c0b125b5da06c056854cc6111f`.
That review passes the final HG proof, **29,574 bytes / 757 LF**, SHA256
`59300521032efda1724b86deb014a53e0814d13968abc3a29ba15ed34766bb61`.
Thus the independent predecessor gate for RE46 is closed, with the
roles kept separate. SP07 is not a premise of RE.

The only requested mathematical-scope clarification in RE was to make
the general observation \(U\) take values in a **standard Borel record
space**. This supplies the regular conditional kernel required by RE45.
The concrete grid, finite-vector, and continuous-path records already
have this property. The author added it explicitly in Section 10.1.
The HG version-chain addition is a provenance clarification. No further
mandatory correction remained after reading all displayed arguments.

## 2. Original-state conditional covariance and source scope

The base measure throughout is the specified infinite critical free
state. For \(h\in\ell^1\), \(S_h=\sum_xh_x\sigma_x\) is bounded,
and \(\mu_h\propto e^{S_h}\mu_0\) is its genuine magnetic tilt.
The conditioning record is made of actual grid spins. Removing these
vertices separates the remaining graph into finite cells, so the DLR
conditional law is a product of finite cell measures with the
conditioned boundary values and source \(h\). This is conditional
factorization of the original experiment, not replacement by independent
free cells.

The cited finite covariance theorem was checked in the primary
[Ding--Song--Sun version 3 PDF](https://arxiv.org/pdf/2107.09243v3):
model (1.1), Corollary 1.3, the paragraph interpreting fixed boundaries
as fields, Remark 1.4, and the Section 3 deduction of the corollary.
Its fields are arbitrary real fields and its couplings are nonnegative.
The finite cell field \(h_x+\beta_c\sum_{y\in\partial C,,y\sim x}
\tau_y\) is therefore covered, including mixed boundary signs.
FKG gives the lower covariance sign, while the theorem gives

\[
 0\le C_C^{\tau,h}(x,y)
       \le G_C^{\mathrm{free}}(x,y)
       \le G_{\mu_0}(x-y).
\]

The last comparison is zero-field domain monotonicity. Its row sum
over one cell is at most the stated native \(\chi_r\). For a signed
source one first takes absolute coefficients and then uses the symmetric
Schur row-sum bound. This yields

\[
 \operatorname{Var}_{\mu_h}(S_v\mid\mathcal F_r)
       \le B_r(v),\qquad
 B_r(v)=\chi_r\sum_{x\notin\Sigma_r}v_x^2.
\]

Applying this scalar inequality to every real linear combination gives
the matrix bound in RE9--RE10. Entrywise covariance domination alone is
not being treated as a positive-semidefinite matrix inequality. The
covariance Cauchy--Schwarz inequality pays each mixed direction.

Finite unions of cells prove the finite-source statements. For an
\(\ell^1\) source, source sums and their required directional derivatives
converge uniformly in the spin and boundary records. The finite-dimensional
parameter versions may be chosen first on a countable dense set and
then extended by continuity. Integrating the conditional Hessian gives
exactly RE6,

\[
 0\le K_r(h)-P_rS_h\le \tfrac12 B_r(h).
\]

No monotonicity of covariance along a mixed-sign field path is needed.
Indeed the primary source explicitly warns against that stronger claim.
Its high-temperature mixing statements are not used at criticality.

## 3. Pairwise KL, Fisher information, and the nonlinear mixture term

For \(d=h-k\), the conditional relative entropy is a Bregman remainder
of the conditional log partition function. With the orientation in RE7,

\[
 D(\mu_h(\cdot\mid U)\Vert\mu_k(\cdot\mid U))
 =\int_0^1 t\,
   \operatorname{Var}_{\mu_{k+td}}(S_d\mid U)\,dt.
\]

The weight is \(t\), not \(1-t\), for this orientation. In the chain
rule the outer averaging law is the \(h\)-marginal. The intermediate
conditional covariance is taken at \(k+td\). The uniform grid bound
controls them without identifying the two laws. This proves RE8 in
both orientations and preserves the squared source difference.

For a finite source vector \(X\), the score of the observed experiment
is the true tilted conditional mean of the full score. Conditional
total covariance therefore proves the Fisher identity RE10, including
its positive-semidefinite order and singular directions.

For the compressed statistic \(T=P_rX\), the essential extra step is
RE13. If \(A\) is the source Gram matrix in RE9, then under the
conditional exponential family,

\[
 m_\theta=T+b_\theta,
 \quad b_\theta=\int_0^1C_{t\theta}\theta\,dt,
 \quad |v^{\mathsf T}b_\theta|^2
       \le(v^{\mathsf T}Av)(\theta^{\mathsf T}A\theta).
\]

Conditioning further on \(T\) mixes many different actual grid records.
Their conditional means need not coincide after tilting. Total covariance
has both terms

\[
 E_{\mu_\theta}[C_\theta\mid T]
       +\operatorname{Cov}_{\mu_\theta}(b_\theta\mid T).
\]

The first is bounded by \(A\); the second is bounded direction by
direction by \((\theta^{\mathsf T}A\theta)A\). This proves the
**pathwise** RE12 without discarding the mixture contribution. The
same argument proves RE15 for a fixed record containing the required
zero-field conditional source means. Convexity of the quadratic form
along the source segment then gives RE14, with the larger endpoint
quadratic norm. No inverse of \(A\) and no positive definiteness are
required.

## 4. The same zero-field reconstruction kernel for all parameters

The kernels in RE16 are regular conditional laws of \(\mu_0\). They
are independent of the unknown magnetic parameter. Applied to the true
tilted record marginal, they preserve that marginal exactly and fill in
the conditional spins from the zero-field conditional law. The entropy
chain rule therefore gives RE17 exactly.

The constants in the zero-anchor refinement were independently checked.
For a likelihood potential with oscillation at most \(d\), interpolation
and \(\operatorname{Var}(V)\le d^2/4\) give KL at most \(d^2/8\)
in either orientation. Given \(T\), the full-grid likelihood remainder
\(R_r(h)\) lies in \([0,b/2]\), where \(b=B_r(h)\). The further
grid-to-\(T\) entropy cost is consequently at most \(b^2/32\).
Adding the full-spin-to-grid cost gives

\[
 D(\mu_h\Vert R_0^T\pi_h^T)\le b/2+b^2/32.
\]

For the reverse orientation, conditional centering at the base state
gives \(E_0[S_h\mid T]=P_rS_h\), and the tower property yields
\(0\le K_T(h)-P_rS_h\le b/2\). Its expectation under the true
tilted record marginal is precisely the reverse conditional entropy.
Thus

\[
 D(R_0^T\pi_h^T\Vert\mu_h)\le b/2,
 \qquad
 \|R_0^T\pi_h^T-\mu_h\|_{\rm TV}\le\tfrac12\sqrt b.
\]

The total variation convention is supremum over events. The coefficient
follows from Pinsker applied to the reverse KL. This is one common kernel
over the permitted source family, not a parameter-specific sampler.

The canonical law tilting \(P_rS_h\) directly is a different measure.
RE20 correctly distinguishes it from the reconstruction of the **true**
tilted \(T\)-marginal. Its pressure and entropy formulas follow by
conditioning on the grid and the same bounded-remainder estimate. No
identification of their record marginals is used.

## 5. Critical normalization and nonzero surviving magnetic information

The proof uses the fixed reference normalizer, the inherited all-real-scale
comparison \(\Gamma_L^2\asymp L^3\chi_{\lfloor L\rfloor}\), and the
Schwartz source envelope. Consequently the finite-family matrix has
\(A\preceq C_f q_{L,r}I\), where
\(q_{L,r}=\chi_r/\chi_{\lfloor L\rfloor}\). The KL/Fisher errors are
\(O(q_{L,r})\) on each bounded parameter set, and the reconstruction
TV error is \(O(\sqrt{q_{L,r}})\). The adopted bounds
\(c n^{4/3}\le\chi_n\le Cn^2\) imply the displayed sufficient range
\(r=o(L^{2/3})\). No equality or critical exponent is inferred.

The positive Gaussian probe in RE24 has normalized variance
\(v\in[v_*,v^*]\). Its positivity matters: the arbitrary-field
pointwise covariance bound can be summed with these nonnegative
coefficients to bound its scalar Hessian by the zero-field variance.
Spin flip and integration give \(F(\theta)\le e^{v\theta^2/2}\).
For independent base copies \(X,X'\), simultaneous spin flip gives

\[
 p''(\theta)
 =\frac{E[(X-X')^2\cosh(\theta(X+X'))]}{2F(\theta)^2}
 \ge v e^{-v\theta^2}.
\]

Integrating the oriented entropy formula gives
\(D(\mu_\theta\Vert\mu_0)\ge
\tfrac12(1-e^{-v\theta^2})\). Subtracting RE19's forward loss gives
the retained KL lower bound in RE25. Subtracting RE14's Fisher loss
gives its Fisher lower bound. On a fixed bounded parameter interval,
these are uniform strictly positive multiples of \(\theta^2\) and
of one, respectively, once \(q_{L,r}\to0\). At \(\theta=0\) the
KL statement has its correct zero value.

This proves that the retained experiment is nontrivial. It does not
distinguish a Gaussian limiting source law from a non-Gaussian one.
Nor does a positive KL lower bound by itself supply a total variation
lower bound; no such inference is used in RE.

## 6. Fixed physical paths and the true entropy derivative

On \(L_t=Re^t\), \(t\in[0,\log b_0]\), the grid is fixed. The
continuous record of conditional source means is a random element of
\(C([0,\log b_0],\mathbb R^m)\), hence standard Borel. Uniform source
summability gives its actual continuous version; evaluations on a
countable dense set generate the needed record. Source derivatives are
limits of difference quotients and are measurable in the path record.

Writing \(D f(y)=-y\cdot\nabla f(y)\), the derivative of the
normalized lattice source is

\[
 \partial_t w_{i,t}(x)
 =\Gamma_{L_t}^{-1}
   [D f_i(x/L_t)-k_{L_t}f_i(x/L_t)],
 \quad k_L=\partial_{\log L}\log\Gamma_L.
\]

Differentiating the **actual fixed-reference variance** and using its
zero-field covariance envelope bounds \(k_L\) uniformly. This does not
differentiate the step function \(\chi_{\lfloor L\rfloor}\) or posit a
scaling exponent. The resulting source and derivative \(\ell^2\) norms
give RE28--RE29 uniformly on a fixed ratio interval.

There are two endpoint decompositions of
\(h_{t,\theta}-h_{s,\eta}\). Choosing the smaller endpoint parameter
norm for the time increment gives exactly the
\(\min(|\theta|,|\eta|)|t-s|\) term in RE29. Its square enters RE31;
the path compression does not replace it by separate endpoint errors.
The same directional computation gives the full source-jet Fisher
bound RE32. Constants may depend on the fixed ratio \(b_0\).

For the entropy derivative, differentiating a bound on entropy loss
would be insufficient. The manuscript instead computes the exact
identity. With \(J_U=E_{\mu_h}[S_h\mid U]-K_U(h)\), the conditional
relative entropy, the difference is

\[
 H'-H_U'
 =E_{\pi_h^U}\operatorname{Cov}_{\mu_h}
       (S_h,S_{\dot h}\mid U)
   +\operatorname{Cov}_{\pi_h^U}
       (J_U,E_{\mu_h}[S_{\dot h}\mid U]).
\]

The second covariance is necessary because the averaging record law
changes with the source. For the grid, \(0\le J_U\le a/2\),
\(a=B_r(h)\); its range gives covariance at most
\((a/4)\sqrt V\), where \(V=\operatorname{Var}_{\mu_h}(S_{\dot h})\).
The first term is bounded by \(\sqrt{ad}\), \(d=B_r(\dot h)\).
For the compressed record, integration of RE15 gives
\(0\le J_U\le a/2+a^2/4\). The two resulting coefficients are
\((1+a)\sqrt{ad}\) and \((a/4+a^2/8)\sqrt V\), precisely RE35.

The full-volume arbitrary-field covariance theorem and the signed
source envelope control \(V\) on the physical parameter window.
Thus the derivative error is \(O_A(q\theta^2)\), including the
additional conditional entropy covariance. Geometric physical intervals
with the stated subcritical spacing schedule have summable errors.
Changing integer grids is handled by endpoint comparisons, not by a
derivative of the grid index. This transfers an integrable retained
drift **if one is proved**; it does not prove such a drift.

## 7. Nested observations, arbitrary grids, and exact insufficiency

For a divisibility hierarchy of actual grid sigma-fields, the data
processing losses are nonnegative and telescope to the terminal
observation loss. RE37 therefore has no multiplicative number-of-levels
cost. Fisher loss telescopes in positive-semidefinite order through
conditional score projections under the same tilted law.

For unrelated grid radii, sample the original zero-field full-spin
conditional law given the first grid, and then retain the second grid.
This is a parameter-independent Markov kernel. Applying data processing
to the two orientations of the reconstruction KL proves RE38. It
compares two observations of the **same** magnetic source. It is not a
physical dilation of that source or a free telescoping theorem for
unrelated multi-step procedures.

The finite original-model counterexample RE39 was checked directly.
At two separated spacing-two hidden centers, the six-neighbor stars
can have sums \((2,-4)\) or \((-2,4)\). Both cylinder events have
positive probability by finite energy. Put
\(m_1=\tanh(2\beta_c)\), \(m_2=\tanh(4\beta_c)\), and
\(X=m_2\sigma_x+m_1\sigma_z\). Their zero-field conditional source
means are both zero, while their conditional source laws are reflections
of one another. Conditional independence of the centers gives, on the
first event,

\[
 \kappa_3(X\mid\mathcal F_2)
       =-2m_1m_2(m_2^2-m_1^2)\ne0.
\]

Their conditional moment generating functions therefore differ for all
sufficiently small nonzero parameters. The grid likelihood is not a
function of \(T=P_2X\), even though these two events lie in the positive
probability atom \(T=0\). This verifies exact insufficiency inside the
original model. It does not conflict with the quantitative asymptotic
sufficiency when the source is scaled and its budget tends to zero.

## 8. The new joint-Laplace concentration theorem, RE40--RE45

The abstract theorem assumes centered \(X,Z\), a standard Borel
observation making \(Z\) measurable, and two **joint** base-state
sub-Gaussian bounds with positive-semidefinite proxies \(V,E\).
It does not assume a conditional sub-Gaussian bound. Define
\(M=E_0[X\mid U]\), \(R=X-Z\), and
\(\rho=X-M=R-E_0[R\mid U]\). Conditional Jensen and
Cauchy--Schwarz give

\[
 E_0e^{v\cdot M}\le e^{v^{\mathsf T}Vv/2},
 \qquad E_0e^{v\cdot\rho}\le e^{2v^{\mathsf T}Ev}.
\]

Thus the residual \(\rho\) has proxy \(4E\). This assertion is
unconditional; it is not silently promoted to a pathwise conditional
bound. For \(a_s(U)=E_0[e^{s\cdot\rho}\mid U]\), Jensen gives
\(a_s\ge1\). For any direction \(v\), conditional variance under
\(\mu_s\) is at most the conditional second moment around \(M\):

\[
 \operatorname{Var}_{\mu_s}(v\cdot X\mid U)
 \le E_0[(v\cdot\rho)^2 e^{s\cdot\rho}\mid U].
\]

The true outer record density at parameter \(\theta\) is
\(e^{\theta\cdot M}a_\theta/Z_\theta\), with \(Z_\theta\ge1\).
Hölder with three factors, followed by conditional Jensen, bounds the
annealed variance by

\[
 (E e^{3\theta\cdot M})^{1/3}
 (E e^{3\theta\cdot\rho})^{1/3}
 (E (v\cdot\rho)^6e^{3s\cdot\rho})^{1/3}.
\]

For a scalar centered sub-Gaussian variable with variance proxy \(b\),
Chernoff integration gives
\(E|W|^{12}\le2(2b)^6\Gamma(7)=92160b^6\).
Cauchy--Schwarz in the third factor and the proxy \(4E\) give its
coefficient \(4(92160)^{1/6}(v^{\mathsf T}Ev)\) and exponential
factor \(e^{12s^{\mathsf T}Es}\). The first two factors contribute
\(e^{(3/2)\theta^{\mathsf T}V\theta}\) and
\(e^{6\theta^{\mathsf T}E\theta}\). Thus the independently
recomputed bound is exactly RE43,

\[
 E_{\pi_\theta^U}
   \operatorname{Cov}_{\mu_s}(X\mid U)
 \preceq C_0
  e^{\frac32\theta^{\mathsf T}V\theta
       +6\theta^{\mathsf T}E\theta+12s^{\mathsf T}Es}E,
 \qquad C_0=4(92160)^{1/6}.
\]

In particular, this estimate allows the **outer law and inner parameter
to differ**. That is exactly what the pairwise KL integral requires.
Putting \(s=\theta\) proves its Fisher version. For a segment from
\(\eta\) to \(\theta\), convexity bounds \(s^{\mathsf T}Es\) by
the larger endpoint value, and integration supplies the factor one half
in RE44. For reconstruction at parameter \(\theta\), both conditional
KL orientations use outer law \(\pi_\theta^U\) and inner parameters
on the segment from zero to \(\theta\); this proves both bounds in
RE45 with the exponent \((3/2)\theta^{\mathsf T}V\theta+
18\theta^{\mathsf T}E\theta\).

All exponential moments needed for differentiation exist under RE40;
conditional versions on compact finite-dimensional parameter boxes
follow from countable choices and exponential-moment domination. If
\(v^{\mathsf T}Ev=0\), then \(v\cdot\rho=0\) almost surely and the
directional loss is zero. The proof never inverts a possibly singular
matrix. This closes the new concentration argument without a hidden
conditional concentration assumption or an independence assumption.

## 9. Applying the concentration theorem to the actual harmonic grid

For RE46, the source map is the actual HG Dirichlet harmonic map on the
same spin sample. The difference is exactly
\(S(\mathscr Lu)\), including all flux coefficients on the original
grid. Applying HG's original-state Laplace inequality to every real
combination of source potentials gives the full joint residual matrix

\[
 E_{ij}=\beta_c^{-1}
        \langle (a_i)_I,\mathscr L_r^{-1}(a_j)_I\rangle.
\]

The direct sum of cell Dirichlet inverses has diagonal-six convention
at all boundary-adjacent interior vertices. Its Poincaré bound gives
\(E\preceq C_f r^2\chi_{\lfloor L\rfloor}^{-1}I\). The original
signed-source Laplace envelope gives \(V\preceq C_fI\), so RE44--RE45
preserve the entire bounded magnetic experiment from a finite-dimensional
linear statistic whenever \(r^2/\chi_{\lfloor L\rfloor}\to0\).

The nonlinear statistic has the potentially sharper native
\(\chi_r/\chi_L\) budget and a different all-parameter dependence.
The manuscript correctly keeps those two results separate. Neither
requires replacing the original grid law by a different Gibbs measure.
For a fixed physical path, one observes all linear endpoint source
statistics on the same grid; applying the residual quadratic form to the
source difference retains the \(|t-s|^2\) factor. The larger path
record is allowed by RE40, including its measurable derivative limits.

Only HG4, its harmonic source identity and summability, and the Dirichlet
source budget are premises here. HG's nonlinear lower bound, spectral
normalizer refinement, FK inverse inequality, and SP's sparse-point
construction are not premises of RE46. The HG acceptance used here is
the separate magnetic07 review identified in Section 1, not this
reviewer's coauthor recollection.

## 10. Read scope, inherited inputs, and remaining work

The root AGENTS.md and this unit's ENTRY.md, input/problem.md, and
input/README.md were read completely in this branch. AGENTS2.md was
not read. The reviewer writes only within this unit and has not staged
or committed any file. The complete new RE proof, its root Section 10
contribution, the two final RE revisions, and the complete final HG
nonauthor review were read as recorded above.

For the local background, this branch read the complete IG06 proof and
review, complete PM05 proof and review, complete CM03 proof, and complete
critical-state source addendum while developing HG. For the present RE
audit the source normalization, signed envelope, and DLR statements in
the relevant portions of amplitude-mechanism.md were checked directly;
the already established \(4/3\) susceptibility derivation in Section 5
of block-mechanism.md was also read. The reviewer does not claim a new
complete audit of every earlier amplitude or physical-drift manuscript.
The derivative and statistical arguments used here were independently
reconstructed above from the displayed source family and cited finite
covariance theorem. The full earlier ancestor chain of the susceptibility
bound remains an inherited reviewed input, not a new exponent proof.

Primary Gaussian domination and critical uniqueness were inspected in
the HG author work and are separately covered by magnetic07's review.
That activity is not counted again as nonauthor evidence here. The
primary DSS reading was the explicit finite-model, boundary, corollary,
and corollary-deduction scope stated in Section 2; its full two-parameter
induction was not independently reproved. No new high-temperature,
positive-field matrix-order, or quantitative arm theorem was adopted.

The separate 162-LF free-block testing contribution, SHA256
`222dc67a68d7a0802f0865399e9284b97180c2bc42793471a85b1c5c18896679`,
was read completely and discussed during handoff. It is not a premise of
RE1--RE46 and is assigned a separate formal nonauthor review by root;
the present verdict is not counted as that additional review.

**New mathematical programs executed: zero. Old checker reruns: zero.**
Only analytic derivations, source reads, and file/hash metadata inspection
were used. No numerical simulation or low-order finite-system check is
evidence for the accepted conclusions.

The preserved result is a quantitative comparison of full and retained
magnetic experiments, with the same original critical law, actual tilted
marginals, and a single base-state reconstruction kernel. It identifies
where information survives after the small discarded-source error and
shows why exact finite-scale sufficiency would be too strong.

The remaining original-model task is an estimate on the physical
evolution of that retained correlated law strong enough to select its
normalization and a unique limit. The pairwise and derivative bounds
transfer such control with explicit native errors; they do not provide
it. Fixed pure-power normalization, full-sequence uniqueness, a
non-Gaussian limiting field, the complete OS package, separated smooth
kernels, and the full finite-image Möbius covariance target remain open.
