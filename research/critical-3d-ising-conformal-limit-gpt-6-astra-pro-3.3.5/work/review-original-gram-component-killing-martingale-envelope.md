# Independent review of CKG: component killing and the original Gram envelope

**Unit:** Ising 3.3.5. **Natural batch:** 67.
**Reviewer:** /root/resume_slp_reception.
**Decision: PASS the complete frozen finite CK1–21 and all unnumbered statements.**
Required mathematical changes: **0**. Required source changes: **0**.
Blockers: **0**. This is **one new complete nonauthor CKG mathematical vote**.
Author votes and old transferred votes are **zero**.
The original critical three-dimensional non-Gaussian conformal scaling-limit
problem remains **OPEN**. Actual CKG author acceptance and publication are pending.

## 1. Qualification and exact reading scope

The CKG mathematical authors are /root and /root/batch59_adoption_resume.
I did not propose its componentwise killing rule, Gram-factorization argument,
martingale envelope, maximal-tail argument or proof, and did not read its
formation files before receiving this frozen-review assignment.
My first CKG reading followed my completed batch65 publication handoff.
I neither edited nor helped form the frozen CKG manuscript.

This is a **nonauthor, nonblind review within the same collaboration**.
I am a mathematical author of the adopted MCS predecessor and of STPL,
previously reviewed RSC2, and checked CEA's publication scope without a new
mathematical vote. MCS supplies an accepted premise; its authorship is disclosed
and does not make this review a new independent review of MCS.
No blindness, topic independence or transfer of old votes is claimed.
Root is a CKG author; root's author checks remain zero independent votes.

The exact frozen objects read in full are:

| Object | Bytes / LF | SHA-256 |
|---|---:|---|
| CKG main | 16445 / 397 | bd0bf84a2ee17927a637f28ae1d72d8f9669ced978bef6bc0899f0131f1068f1 |
| CKG source | 11843 / 262 | e4f1dfe06f6812d915f501bb21d44e292bcaa0dec6d566276fd2f34901bcf1d5 |
| CKG author freeze | 4926 / 108 | f06045a9a445638bc91af50a969736ec98d22e0da058009e03c0f60ec143fff2 |
| Formation external handoff | 6385 / 162 | 720c0f158cc689ba21aac616e0ee9b0dcef6c54eaf0ef99be030c0f8e678165c |

I actually read the main in ranges 1–210 and 211–397, and each other object
without truncation. I also newly read the complete MCS main, 462 LF,
in ranges 1–230 and 231–462, including its original laws, exact power
drift, first-positive-return proof, finite-alphabet limit and deterministic
output-density identity. Its PT application section was read but is not a
new CKG premise. Actual reading chunks and byte bindings are in the companion
evidence. No JSON parse or hash check is labelled semantic FULL.

## 2. CK1–4: original laws and finite component reduction

The observation uses all positive-rate coordinates and the original finite
zero-field prior. Every signal atom has the same squared norm, so the
posterior mean is the stated time-independent function of the current
output. The innovation is Brownian in the usual original observation
filtration. An independent finite initial record may be adjoined or
conditioned on without changing that observation law.

The deletion ratio and score are precisely the accepted MCS objects.
The symmetric zero-field deletion matrix is entrywise nonnegative;
positive semidefiniteness is not assumed. Its diagonal entry at any marked
root in the component is q_k. Thus on every active-root pair,
both component masses are positive and
g(C,D) is at least q_k squared. The expression for T0 is finite and positive.
Expanding the squared Q-means proves that the displayed once-Gram
coefficients sum to one.

The complete integer-current law can have infinitely many occupation
records. Its component subsets are drawn from the finite subsets of a
fixed finite vertex set. All functions in CKG depend only on the component,
root and path, not on the retained occupation counts. Summing the original
conditional count law first therefore produces the finite probability
weights Q_k(C) without a new tilt or interchange of stochastic integrals.
The finite union of relevant components over active roots is adequate.
Every such component contains some positive-rate active root.

The initial C,D draws are independent under Q_k times Q_k before Gram
weighting; their law under Pi0 need not be independent. The manuscript
correctly uses the exact Pi0 weights. It retains all ordered entries,
physical coincidences and diagonals, and only one factor g.
No complete-observation spectral cap is needed by the new argument;
finite q_Sigma is used solely for finite-horizon martingale legality.

## 3. CK5–8: component stopping, strict positivity and finiteness

Fix one deterministic real p>1. Each score d_C is smooth and vanishes at
zero by flip symmetry. Path continuity implies its squared norm tends to
zero at time zero, hence J_C(t)=o(t) almost surely. The component mass is
strictly positive, so H_C(t)/t tends to a strictly negative number.
There is a positive path-dependent interval of strict negativity.
This proves that the infimum over positive times is separated from zero.
It is essential that the definition is not the ordinary time-zero hit.

For each n, the infimum of the closed-level hit on times at least 1/n is a
stopping time: at t at least 1/n its occurrence is equivalent to the
nonnegative maximum of the continuous adapted H_C on that compact interval.
These stopping times decrease to the infimum over all positive times.
The equality includes the empty hit set. Right continuity of the usual
filtration makes this decreasing limit a stopping time, by first expressing
the event that the limit is less than t and then intersecting t+1/j.

Finiteness uses the actual finite signal alphabet. Raw Brownian noise divided
by time tends to zero, so O_t/t tends to the true observed signal s.
For every wrong observed atom a, the posterior log-likelihood ratio divided
by time tends to (a-s) dot s, namely minus twice the sum of positive rates
on differing coordinates. This is strictly negative.
Finite couplings ensure that every atom has strictly positive prior weight,
so the original posterior mean tends to s.

The same finite-ratio argument on the complement coordinates works with
the complement's own full-support prior. It does not require that prior to
be the actual outside marginal. If the complement has no observed sites,
its zero-extended mean is identically zero. Consequently
d_C(O_t) tends to s restricted to C, and the time-averaged squared score
tends to M_C. The limiting slope of H_C is
M_C times (1 minus 1/(4p-1)), strictly positive.
An initially negative continuous path that is eventually positive has a
finite first positive return and value zero at that return.
All conclusions hold simultaneously because there are finitely many C.

The component rule depends only on C, p and the original path. It does not
depend on which active root generated C or on its partner.
At the minimum of two component return times, each component budget is
nonpositive; summing and multiplying by c_p gives CK8.
Before that minimum both budgets are strictly negative, so the old pair
budget cannot have returned yet. The new pair window is therefore no
later than the old MCS pair window. Neither a deterministic common lower
window nor a uniform moment of the killing time is proved.

## 4. CK9–13: exact same-path drift and legal stopped envelope

Starting from dR_C/R_C=-M_C dt/2-d_C dot dW, the logarithm of
R_C squared times R_D squared has drift
minus (M_C+M_D) minus the sum of the two squared scores, and stochastic
coefficient -2(d_C+d_D). Exponentiating p times this logarithm adds
half p squared times that coefficient's squared norm to its drift.
This gives exactly

\[
a_{CD,p}=-p(M_C+M_D)+p(2p-1)Y_{CD}+4p^2h_{CD}.
\]

The elementary inequality twice h_CD at most Y_CD yields
a_CD,p at most -p(M_C+M_D)+p(4p-1)Y_CD.
No sign for h_CD and no independence of the two scores is required.
The stochastic exponential in CK11 has the correct negative half
quadratic-variation term, namely -2p squared times the integral of
the squared summed score.

Each score coordinate is bounded by twice the square root of its rate.
The squared stochastic coefficient is therefore at most
64p squared times q_Sigma. Novikov on a fixed finite horizon is bounded
by exp(32p squared q_Sigma T), a finite deterministic quantity.
Thus the exponential is a positive continuous true martingale on every
finite horizon of this fixed model. This establishes conditional
optional-sampling legality without putting that model-dependent
exponential into the claimed uniform bound.

The exact solution is the Doléans exponential times exp(integral a).
At t minimum tau_CD, CK8 bounds that latter exponent by zero.
This proves the pathwise first part of CK12; bounded optional sampling
gives its expectation at most one.
Conditional on any supported independent initial U the same proof holds.
On alive paths the stopped value equals the current value. On killed
paths the left side of CK13 is zero and the stopped exponential remains
positive. This proves the simultaneous pathwise bound.

All the identities can be chosen to hold for all times on one event of
probability one: finitely many pairs and countably many finite horizons
suffice, with continuous stochastic-exponential versions.
There is no comparison of the original K_t with K at the exit time
on paths that have already exited.

## 5. CK14–16: exactly which Gram square is restored

Fix a complete observation path and one time. The product of the two
component factors is
R_C squared times R_D squared times I_C I_D.
Expanding the Hilbert–Schmidt square of the Q_k mean therefore gives
the same double component sum and the single coefficient
inner product of B_C and B_D. Multiplication by 4f_k squared/T0 and
summing roots yields CK15 exactly.

This calculation is algebra on one shared path. It does not replace the
outputs by independent copies or introduce a second Gram factor.
It also does not assert that the killed Q-mean is an endpoint-only
function. The survival indicator remembers the path.

The indicator of t strictly before a stopping time is adapted and càdlàg.
Multiplication by the continuous positive R_C squared preserves this
property. A finite sum is continuous between the finite collection of
death times. At a simultaneous death, the jump subtracts the sum of
nonnegative-entry matrices with positive coefficients.
Every matrix entry before and after the jump is nonnegative, and its
value decreases. Squaring and summing entries proves the nonpositive
Hilbert–Schmidt-square jump and hence CK16.

This uses entrywise nonnegativity, not a Loewner-order statement for B_C.
It proves only the jump sign. It gives no drift sign between deaths and
does not imply that the killed average is a supermartingale.

## 6. CK17–18: continuous true martingale under the original weights

For a fixed pair, stopping its continuous true exponential at tau_CD
gives a true martingale on every finite horizon: both stopped arguments
in a conditional-expectation test are bounded by that horizon.
The weights Pi0 in CK17 are finite, deterministic, nonnegative and sum
to one. Their weighted sum is consequently a positive continuous true
martingale with initial and expected value one.
Shared noise does not prevent linearity of conditional expectation.
No independence among the summands is needed.

For each path, apply Jensen to the nonnegative finite family
X_CD=K_CD,t I_C I_D under the unchanged probability Pi0.
Since the indicator is zero or one, its pth power equals itself.
This proves

\[
\mathcal G_t^p
\le E_{\Pi_0}(K_{CD,t}^p I_C I_D)
\le E_{\Pi_0}\mathcal E_{CD,t\wedge\tau_{CD}}^{(p)}
=\mathcal M_t.
\]

Taking actual-output expectation gives the fixed-time pth moment bound,
and then the first moment bound. The original average is taken before
the output expectation throughout. No unproved conditional component
independence or common stopped component square is inserted.

## 7. CK19–20: finite and infinite maximal assertions

On a finite horizon, continuity and nonnegativity of M allow stopping at
its first crossing of u to the power p, capped at T.
Bounded optional sampling gives expected stopped M equal to one.
On the crossing event its value is at least u to the power p, and its
other values are nonnegative. This proves the tail bound u to the
power minus p, supplemented by the trivial bound one.
If the initial value already exceeds the level, the stopping time is
zero and the same conclusion remains valid.

The pathwise envelope implies that the supremum of G to the power p
is at most the supremum of continuous M.
It is immaterial if a killed càdlàg path approaches its supremum only
from the left and jumps down at death; the continuous envelope reaches
at least that limiting value on the compact horizon.
This checks the use of the weak threshold event in CK19.

The all-time supremum is measurable: right continuity allows a countable
dense time set, together with time zero. Increasing integer horizons
first handles strict threshold events. Approaching any positive
threshold from below gives the stated weak threshold bound, even if
the all-time supremum is never attained.
No infinite-time optional-sampling equality or uniform integrability
of M at infinity is used.

For 0<r<p, the layer-cake identity for S to the power r gives at most one
from levels below one, and the integral
r times the integral from one to infinity of u to the power r-p-1.
That integral equals r/(p-r), so the bound is p/(p-r).
The proof legitimately omits r=p. Constants are uniform over the stated
finite class, since q_Sigma entered only finite-horizon legality.
Changing p changes the stopping rules and therefore the process being
bounded; a simultaneous p-independent killed process is not asserted.

For a fixed finite model, the maximum of finitely many almost-surely finite
component death times is finite almost surely. After it all killed terms
are zero. Since S to the power r is integrable for 0<r<p, dominated
convergence gives E(G_t to the power r) tending to zero.
For r<1 this is convergence of that rth absolute moment; no norm
inequality is needed. There is no uniform killing time.

## 8. CK21, endpoint conditioning and degeneracies

Expanding the un-killed component mean gives the original full Gram
average under exactly the same weights.
Subtracting the killed average leaves the original K_t times
one minus I_C I_D, exactly the event that the minimum death time
is at most t. Its positivity follows directly.
Alternatively the entrywise nonnegative difference of the component
means gives the displayed cross term plus squared norm.
Neither expression is bounded by the maximal bound for killed G.

The deterministic-time density identity is the accepted MCS identity
with the original p_t cubed denominator and the original exponential
mass factor. Killing adds the conditional path survival probability
given O_t=z. Although indicators factor on a full path, conditional
expectation of their product need not factor, because they share that
path. No stopped endpoint density or endpoint-only square follows.

At time zero all component indicators equal one almost surely and both
G_0 and M_0 equal one in the active case.
Coincident C=D, simultaneous deaths, zero-rate sites, zero couplings,
empty observed complements and inactive roots cause no division by zero.
If there is no active root, T0 is zero and the raw expression is zero;
the normalized formulas are correctly not formed.
The finite positive mass proof applies precisely to supported active
components and does not extend a normalized law to zero-weight channels.

## 9. Exact source replay and final scope

I independently wrote and ran only a new administrative byte/JSON checker.
All 10 direct objects were compared with their actual declared local bytes,
and their sorted eight-field digest agrees with the frozen source.
The exact CKG triple agrees with both freeze and formation gate.
Every local descriptor, including partial descriptors that declare a path
and hash without a byte count, was checked against actual bytes:
source 12 nodes, freeze 4 nodes and formation gate 6 nodes.
The original accepted MCS gate's seven actual file nodes and its selected
fields were checked at their original paths.

The protected set contains 16 distinct actual paths: the 10 direct objects,
CKG frozen triple, formation gate, root author-reading control and writer
source-reading control. Its compact sorted-key, one-LF-per-row identity
digest is 6a92a2b17459bc1c57c4695272f1846e2f2580434ca659bcb75988934bb065b7.
These checks bind premises and chronology; they are not mathematical proof
and do not claim a recursive audit of MCS's older ancestor manifests.
The source's earlier root-read pending statement is historical and is
closed by the actual later freeze and external handoff, without editing it.
Instruction cache identities are checked as actual cache bytes; no false
identity with canonical remote files is asserted.

**Final mathematical decision: PASS complete frozen finite CK1–21 and
all unnumbered definitions, proofs, hypotheses, quantifiers, source and
boundary statements. Zero required mathematical or source changes.
One new nonauthor CKG vote; zero author and transferred votes.**

The original K_t-weighted exit difference remains unpaid. The killed
quantity's eventual disappearance is not a positive-time bound for the
un-killed quantity. The full signed moving remainder, original relative
fourth budget and complete critical three-dimensional non-Gaussian
conformal scaling limit remain OPEN.

## 10. Methods and actual finalization convention

All mathematics above was checked by hand, using the exact frozen text
and the accepted MCS premise. No mathematical program, enumeration,
simulation, symbolic algebra, CAS or old received checker was executed.
Python through uv was used only for administrative bytes, JSON, paths,
hashes and timestamps. No frozen input, other-unit file, repository
navigation or remote was modified; AGENTS2 was not read.

This review and its companion evidence will be actually read in full
after saving. Their actual completion and a fresh post-read protection
gate are recorded only in a separate later external handoff.
This creation-time statement does not pre-sign its own final reading,
actual author acceptance or publication.
