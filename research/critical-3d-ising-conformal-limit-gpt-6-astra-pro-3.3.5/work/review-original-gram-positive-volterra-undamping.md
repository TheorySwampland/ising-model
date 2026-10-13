# Independent review of PVU: positive Volterra undamping

**Unit:** Ising 3.3.5. **Natural batch:** 70.
**Reviewer:** `/root/resume_cdf_reception`.
**Decision:** **PASS for the complete frozen finite scope**, VU1–26 and all
unnumbered arguments. **Required mathematical changes: 0. Required source
changes: 0.** This review supplies **one new nonauthor mathematical vote**.
The original critical three-dimensional non-Gaussian conformal limit is **OPEN**.

## 1. Qualification, exact object and reading depth

The PVU mathematical authors are `/root` and `/root/batch59_adoption_resume`.
I did not participate in this manuscript's formation and first opened it after
the final frozen assignment. This is a nonblind same-team review. I am a CPD69
coauthor, and was CEA65's independent reviewer, not its author. I therefore
adopt the accepted CPD premise with that authorship disclosed; this is not an
independent re-certification of my own CPD manuscript. My old CEA review and
the CPD review remain attached to their respective manuscripts. Neither is
transferred into the one new PVU vote. PVU authors contribute zero independent
votes. No future author reception or publication is pre-signed here.

The frozen main has 17,698 bytes and 365 LF, SHA-256
`192dd658b8fb9aa09f9dd3a10850eaf9b5dbc2f30d125b80738e3babb326e895`.
Its source has 21,708 bytes/328 LF, SHA-256
`f1c92cad117a5fcc5af159ad033e3874e58d59acc0c662a6e3019fdef9c3016f`;
its author freeze has 4,104 bytes/103 LF, SHA-256
`64b0cabd4d5d18cfe650fed90b44af84f1cdb3cd3466f6b49885255ed9802daa`.
All three were actually read in full. The final formation handoff and root's
actual author-reading record were also actually read. Root's own depth is
FULL prior 362 plus the complete final diff to 365, not a fabricated new FULL
365. My own latest main reading was 1–200 and 201–365; source was 1–180 and
181–328; exact output references and identities are in the evidence.

Necessary CPD definitions and its exact power drift were freshly read through
line 185, in addition to my actual prior author FULL 377 and completed actual
acceptance. CEA was freshly read FULL 357 during this review, and its
deterministic amplification proof was read again through lines 185–305.
CEA's actual acceptance FULL 101 and author gate FULL 205 were read. Other
direct predecessor objects have byte/JSON-node verification where needed;
this review does not claim a fresh FULL read of every ancestor or evidence.

## 2. VU1–4: the original probability law and drift

The experiment has a finite zero-field spin alphabet and fixed signal
\(s_i=\sqrt{q_i}\sigma_i\). Its squared norm is constant, so the actual
posterior state is a time-homogeneous function of the output. The induced
complement signal has constant squared norm \(q_\Sigma-M_C\), with zeros on
the deleted sites. The raw noise and observation innovation are distinct.
The original finite physical record law is fixed before observing the output.
Aggregating the unbounded integer-current labels into physical subsets does
not discard their probability mass. Same-root Gram positivity gives
\(g(C,D)\ge q_k^2\), and active records satisfy \(m\ge2q_k>0\).
Without an active root the normalized process is not formed; the raw zero
case is explicitly retained.

From CP8, squaring each ratio and retaining the common-output quadratic
variation gives
\[
dK/K=(-m+y_C+y_D+4d_C\cdot d_D)dt-2(d_C+d_D)\cdot dW.
\]
Also \(\nabla\log R_C=-d_C\), hence \(\nabla\log K=\nu\).
Differentiating the finite normalized partition functions gives the same
pointwise identity \(\mathscr LK/K=V\), including finite restart states
other than zero. No likelihood normalization for K is used or implied.

## 3. VU5–10: conjugation, change of measure and paid insertion

For fixed finite parameters the posterior means and their covariance
derivatives are bounded. Thus \(\mu,\mu_C,\nu\) are globally Lipschitz;
\(y_C\), V and B are bounded, and B remains globally Lipschitz after taking
the positive part. These facts give existence and nonexplosion. They also
give the finite-horizon exponential integrability required for the stochastic
exponential in VU6 to be a true martingale. These finite-model bounds are
legality statements, not uniform estimates in q-sum or graph size.

Girsanov changes the drift to
\(\widehat\mu=2\mu_C+2\mu_D-3\mu\). This auxiliary diffusion represents
the precise original K-weighted expectations. It is not asserted to be a
ferromagnetic posterior. The conjugated generator follows by the product
rule for \(Kf\), and the additional finite-variation weight subtracts B.
The same identities prove the semigroup property; at an actual restart the
damping increment is \(A_{s+t}-A_s\), not a reset of the old process.

For each component, \(M+(ay-M)_+=\max(M,ay)\ge ay\). Since
\(4h\le2Y\), summing gives
\[
\kappa=B+m-Y-4h\ge B+m-3Y\ge\gamma(m+B).
\]
Consequently T is positive sub-Markov, \(T_t1\le e^{-\gamma mt}\), and
the undamped conjugate has the finite-model bound
\(S_t1\le e^{\|V_+\|_\infty t}\), uniformly in its restart state.
Under the auxiliary diffusion, differentiation of the pathwise survival
factor gives \(\int_0^t e^{-\int_0^s\kappa}\kappa_sds
=1-e^{-\int_0^t\kappa}\). Taking expectation and applying the displayed
domination proves VU10, first on a finite interval and then by monotone
convergence on the full half-line. No q-sum factor enters its uniform fee.

## 4. VU11–14: exact positive Volterra equation and convergence

Multiply \(1=e^{-A_t}+\int_0^t e^{-A_s}B_sds\) by
\(K(O_t)/K(z)\), and condition the future observation on its state at s.
The future factor is exactly \(S_{t-s}1(O_s)\). The factor up to s is T.
This proves \(u=v+\mathcal Ru\) without deleting or bounding \(K_t/K_s\).

Iterating leaves the nonnegative remainder \(\mathcal R^{N+1}u\).
Sub-Markovness of T, bounded B and the ordered time simplex give
\(q_n\le(B_*t)^n/n!\). Applying the same estimate to the bounded u
gives exactly VU13. Thus the remainder vanishes uniformly in t up to any
fixed horizon and in the restart state, for each fixed finite model.
Its constants depend on that model and cannot be used as a uniform budget.

Successive Markov conditioning concatenates all intervals on the same path:
K ratios telescope and the damping factors multiply to \(e^{-A_t}\).
The scalar insertion product integrates to \(A_t^n/n!\), proving VU14.
Coincident insertion times lie on a Lebesgue-null boundary; neither an
independent output replica nor a new current law is introduced. Positivity
also permits direct summation of the exponential series and Tonelli.

## 5. VU15–18: random coefficients and the retained Gram structure

The quantities \(g_n(t)\) are random functions of the one actual path;
\(\Theta_n(t)=Eg_n(t)\) are ordinary expectations. The pathwise identity
\(\mathcal U=\sum_n g_n\) and annealed identity
\(E\mathcal U=\sum_n\Theta_n\) are separate and correct. Their n=0
terms are respectively CPD's process and its expectation.

Expanding \((D_C+D_D)^n/n!\) gives the exact convolution of the two
component coefficients. Expanding the two finite Q sums then proves VU17
with precisely one original g and the factor \(4f_k^2/T_0\). Every inner
product is nonnegative by the original same-root g, even though no deletion
matrix is assumed positive semidefinite. Summing with a scalar parameter
\(z\in[0,1]\) gives the norm square VU18 with damping \((1-z)D_C\).
Physical records are finite and every D is finite at finite time, so the
pathwise generating series converges. All source, current and observation
weights are unchanged. Scalar z is explicitly distinguished from the vector
restart-state notation used earlier.

## 6. VU19–24: the controlled interval and its endpoint

Fix the same p throughout and set \(\lambda=1-z\),
\(r_z=(1+a\lambda)/4\). For \(0\le z\le\gamma\), this exponent is in
\([1,p]\). Ito gives the exact common-output power drift in VU19.
The bound \(h\le Y/2\) is valid because the power is positive. The scalar
inequality VU20 is checked in both branches: below \(ay=M\) its minimum
is at the endpoint; above that endpoint its value is exactly zM.
The resulting nonnegative local supermartingale
\(e^{r_z zmt}X_z^{r_z}\) is a true supermartingale by localization and
conditional Fatou. This proves VU21 with the stated deterministic times.

Conditional Minkowski is applied to finite deterministic original Pi weights:
\[
\|E_{\Pi_0}X_z(t)\|_{L^{r_z}(\cdot\mid\mathscr F_s)}
\le E_{\Pi_0}\|X_z(t)\|_{L^{r_z}(\cdot\mid\mathscr F_s)}
\le E_{\Pi_0}X_z(s).
\]
It therefore proves a true supermartingale for the averaged power, not a
reversed Jensen claim. At \(r_z=1\) the argument is simply conditional
linearity and still applies. The inherited usual filtration and continuity
permit bounded optional sampling; no unbounded optional-sampling assertion
without its own hypotheses is needed.

For the stronger first-power estimate, subtracting the right-hand side of
VU22 from the left gives
\((3/a)[M+(ay-M)_+]-3y\ge0\). The finite pair sum therefore has drift
at most minus the displayed nonnegative mass and rate integrand. Adding that
integral produces a nonnegative local supermartingale and hence a true one.
This proves VU23, including its conditional bounded-stopping-time version.
At \(z=\gamma\) the coefficient of the rate fee is **zero**. The mass
coefficient stays \(\gamma>0\); no positive rate fee is smuggled through
this endpoint.

Tonelli then proves \(\sum_n\gamma^n\Theta_n\le1\). It does not sum
the unweighted coefficients, since \(\gamma<1\). Letting p increase
changes B, A, each random coefficient and its expectation. The manuscript
correctly disallows taking p to infinity while treating these as one fixed
sequence. The interval result is valid but is not undamped closure.

## 7. VU25–26: conditional amplification and the precise obstruction

The necessary CEA construction uses independent auxiliary blocks only before
returning to a connected strictly positive finite model. A nonconstant
bounded correctly directed density ratio has mean one and strictly larger
fourth moment. Tensorizing finitely many blocks gives the amplification,
then finite-dimensional dominated convergence restores small positive edges
and rates. The original even-current support event keeps the selected record
positive. The accepted caps \(w=1\), \(qF\le w\), \(\rho\le3/4\),
root rate 1/12 and \(0<m\le1/3\) remain in force. In particular CEA16
supplies \(EK_t>L+1\) at every previously fixed positive t. This invocation
does not require a stopping density, nor any two-port loss estimate.

For any one fixed PVU p, \(EZ_t\le1\). The exact pathwise difference is
\[
K_t-Z_t=\int_0^t Z_vB_v(K_t/K_v)\,dv.
\]
All factors are nonnegative and K is positive, so Tonelli is legitimate.
CEA therefore makes this expected insertion exceed any prescribed L, while
VU10 bounds the insertion without its future ratio by \(\gamma^{-1}\).
At p=2 this is 7/4. Conditioning on the independently preselected record
does not replace the original observation measure.

On bounded measurable functions over \([0,T]\) and the state space,
positivity implies \(\|\mathcal R\|=\|\mathcal R1\|_\infty\): the
upper bound uses \(|F|\le1\), and F=1 attains the operator supremum.
VU10 bounds this norm by \(\gamma^{-1}\). Suppose a common \(\eta<1\)
bounded it over the CEA-capped class. For each finite model u has finite
uniform norm by VU9, so its exact Volterra equation implies
\(\|u\|\le1+\eta\|u\|\), hence \(u(T,0)\le(1-\eta)^{-1}\).
The arbitrarily large CEA terminal expectation contradicts that bound.
Thus the class supremum lies between 1 and \(\gamma^{-1}\). This is not
a statement that every model has norm at least one, nor a sharp value for
the class supremum.

## 8. Source replay and final boundaries

The reviewer-owned administrative replay opens the original carriers and
resolves all 15 declared JSON pointers against actual target bytes. All 19
direct objects match. It also checks both actual dependency acceptance field
maps and the exact embedded root reading record. The source's 19-object
manifest, freeze's 21-object manifest and formation gate's 22-object manifest
all reproduce. A generic descriptor traversal checks 24 source, 4 freeze and
7 formation-gate descriptor occurrences, including duplicates; these counts
are not confused with the 15 original carrier nodes. Adding the formation
gate gives 23 protected inputs. No recursive ancestry was claimed or needed.
The exact result and manifest are bound in the review evidence.

Historical pending self-read and acceptance fields in formation records stay
historical. Their later external gates establish actual completion; frozen
objects are not silently rewritten. Formation-era absolute/scratch paths
identify original carriers and do not assert that every relative path will
automatically resolve in a later publication copy. Publication navigation is
the parent's separate workflow. Hash equality protects provenance but does
not replace any mathematical gate above.

The accepted result consists of the exact finite positive Volterra expansion,
its retained common-path Gram coefficients, the controlled generating interval
and the conditional-record/class-sup contraction obstruction. A selected CEA
record may be arbitrarily rare under the original Pi law. No lower bound on
its original weight is supplied, so no original-Pi average divergence follows.
The geometric bound on unweighted averaged coefficients mentioned at the end
of the manuscript is only a sufficient remaining target, not a proved theorem.
Original undamped costs, moving-Hessian and nonlinear terms, and the full
critical 3D conformal scaling-limit problem remain **OPEN**.

This review used hand mathematics only. Administrative Python ran only through
uv for bytes, text, JSON, paths, hashes and timestamps. No mathematical
program, simulation, enumeration, CAS, received or old checker, AGENTS2 read,
other-unit edit or remote action was used. The final review/evidence FULL
readback and fresh input gate are recorded in the separate outgoing handoff;
this sentence does not preclaim a future read or the authors' reception.
