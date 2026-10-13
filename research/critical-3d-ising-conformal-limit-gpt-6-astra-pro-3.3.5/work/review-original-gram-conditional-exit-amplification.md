# Independent review of CEA: conditional original-Gram exit amplification

**Unit:** Ising 3.3.5. **Natural batch:** 65. **Reviewer:** `/root/resume_cdf_reception`.
**Decision:** **PASS the complete frozen finite scope**, CEA1–18 and the unnumbered
definitions, support, continuity, quantifiers, dependency and boundary statements.
**Required mathematical changes: 0. Required source changes: 0. Blockers: 0.**
This is **one new complete nonauthor CEA review vote**. Author votes and all
votes transferred from MCS, STPL, CDF, RSC2 or THC are **zero**.
The original three-dimensional critical non-Gaussian conformal scaling-limit
problem remains **OPEN**. Actual CEA author acceptance and publication are pending.

## 1. Qualification, exact objects and actual reading

The CEA mathematical authors are `/root` and `/root/batch59_adoption_resume`.
I did not form their finite connected-tree construction, supply any CEA proof,
edit their manuscript, or open its formation files before the independent-review
assignment was frozen. My first CEA manuscript reading began after my separate
THC66 author formation had been frozen and externally handed off.

This is a nonblind review within the same research collaboration. I previously
reviewed MCS and STPL and authored RSC2 and THC. I also investigated the general
exit-payment problem before CEA was formed; that work did not supply the CEA
star-block amplification, its positive physical label or its proof. The separate
THC authorship does not count as a CEA vote. A CEA author may separately review THC;
that reciprocal assignment is disclosed and does not change either manuscript's
author-versus-reviewer accounting. No independence from the research topic or
blindness is claimed.

The exact frozen inputs read here are:

| Object | Bytes / LF | SHA-256 |
|---|---:|---|
| CEA main | 17044 / 357 | `7ebfb41e96c636b08ebc146cda4e338a8b6dba896ad9644d51866be08c453b3c` |
| CEA source | 14672 / 379 | `9ee18dd1551babb1c423a3f9b06ae101ba8c45a0c8aa4a25cb0d04001f28282d` |
| CEA author freeze | 3169 / 93 | `5d5830560a7367c4b3a2cbee8c0530af35a27e32f3bf3d90f9591d0405e97897` |
| Formation external handoff | 3910 / 127 | `809f90d23d94a0854629446c9e3bd4051e8761b2b21b0addcac6bcaa92352c3b` |

All four were actually read FULL, without truncation: main 1–210 and 211–357;
source 1–200 and 201–379; freeze 1–93; formation gate 1–127. I newly read the
necessary mathematical predecessor text MCS 1–385 and STPL 1–495. Those include
the actual-output law, original current and once-Gram normalization, stopped
likelihood proof, positive finite return, physical two-port estimates, stopped
loss proof and original ordered-label expansion.

My earlier complete reads of MCS and STPL and their review/acceptance records are
reported separately in the evidence. I do not relabel all predecessor JSON files
as newly FULL read: the present source and gate replay checks direct declared
identities and selected original fields. Their byte matches certify which
proofs were used; they do not prove those mathematical statements.

## 2. CEA1–4: quantifiers and unchanged experiment

The theorem has the order

\[
\text{for every fixed }t>0\text{ and finite }L\ge0,
\quad\text{there exists one final finite model and supported }U.
\]

The two exit expectations exceed the same prescribed L in the same example.
No single finite model is claimed to work for every L, and no uniform limit as
t approaches zero is used. The chosen rates are fixed throughout that final
experiment. The auxiliary parameter limits only help choose the final model.

CEA1 is exactly MCS's p=2 first positive return of
\(J(v)-\mathfrak m v/7\), not the time-zero hitting rule. CEA uses the original
output \(O_t=t s+B_t^{\rm raw}\), the same output in both likelihood factors,
and \(K_t=R_C(O_t)^2R_D(O_t)^2\). The conditional record is selected independently
at time zero from the original once-Gram law and its original label extension.
Thus conditioning on it does not change the spin/output prior or generator.

The fixed upper caps in CEA2 and CEA9 will be verified below on every final
model. CEA4 is an application of the predecessor stopped bounds under their
actual finite hypotheses. It asserts no common deterministic interval on which
all stopping rules survive. Both deterministic-time exit observables in CEA3
retain K at time t, including on paths that have exited earlier.

## 3. CEA5–6: tree construction and complete covariance cap

The centers form a chain, and each center has exactly two pendant leaves. Adding
the n−1 chain edges to n disjoint three-vertex trees gives a connected tree.
For finite n, J and the final positive delta are finite strictly positive edge
couplings. The final epsilon is strictly positive, so every vertex is observed.

With a=1/12, center c1 has q=a and all other centers have epsilon at most
a/(n−1). The leaves have q=a. Consequently every q is at most a,
\(a\le M_C\le2a\), and \(2a\le\mathfrak m=2M_C\le4a=1/3\).
In particular, the mass required for MCS is strictly positive uniformly away
from zero in this construction, although no such lower bound is needed in the
theorem's statement.

The stated tree correlation formula follows by choosing a root spin and the
edge products as coordinates. The map to spin configurations is bijective,
and its Gibbs weight factors, so each edge product has mean tanh of its coupling.
The path between blocks r and s crosses exactly |r−s| center-chain edges;
remaining edge means lie in [0,1]. Hence \(G_{xy}\le b^{|r-s|}\) for
\(b=\tanh\delta\le1/2\), including the within-block bound one.

Each block contains three vertices. Extending the finite geometric row sum to
both infinite directions gives \(F_x\le3(1+b)/(1-b)\le9\). Therefore
\(q_xF_x\le9a=3/4\le1=w_x\) for every physical vertex, without deleting any
source or observation coordinate.

The full covariance is \(A_{xy}=\sqrt{q_xq_y}G_{xy}\). Its absolute row sum is at
most a times the corresponding G row sum, hence at most 3/4. Symmetry bounds
its operator norm by this row bound. Positivity of A's diagonal entry a at c1
gives rho>0. This is a cap on the entire observation vector; there is no
uncontrolled source-free observed block hidden from the estimate.

## 4. Original integer-current and once-Gram support; CEA7

For the x=k source summand, both parity source sets are empty. Occupancy exactly
two on every center-chain edge in the first current, zero on all leaf edges,
and an identically zero second current is therefore an admissible current pair.
Every chain edge contributes a strictly positive delta-squared-over-two weight.
The complete positive-support component of the physical root c1 is exactly all
centers. The root remains a physical mark when x=k; it is not erased by parity.

The complement partition factor is positive and Fk is positive. This proves
\(Q_k(C)>0\). It proves support, not a useful lower bound on its probability.
The two component draws may both equal C with positive original product weight.
Since \(B_C(k,k)=q_k=a\), the Gram factor \(g(C,C)=\|B_C\|_{HS}^2\ge a^2\).
Also \(f_k=\sqrt a F_k>0\), and the original complete T0 is finite and positive.
The displayed original once-Gram formula thus gives strictly positive
\(\Pi_0(k,C,C)\); no new component tilt has been introduced.

For the physical ordered ports i=u1 and j=v1, their unique path has two edges
of coupling J. Thus \(G_{ij}=r=\tanh^2J\), independent of the chain parameters.
Deleting the centers leaves isolated leaves, whose off-diagonal covariance is
zero. The weighted deletion entry is \(B_C(i,j)=ar>0\). Its squared value divided
by the same g is the positive original ordered-label probability. There is no
factor of two or second Gram weight. The labels are distinct, and no diagonal
terms are removed from T0 or from the original normalization.

## 5. CEA8–9: the genuine physical two-port loss

The region V minus the two selected leaves is an admissible physical two-port
region: every edge crossing its boundary ends at one of those leaves. There is
no direct edge between the selected ports. This holds in the original graph,
not just on the current support.

After integrating all internal spins except c1, the remainder is attached to
c1 only. Its two strictly positive pinned weights have the form a common
positive factor times \(e^{\lambda(z)\sigma_{c1}}\). All internal observations
remain in that effective field. Summing the c1 spin gives the four cosh weights
with \(H=h_{c1}+\lambda(z)\) and port contribution \(J(\epsilon_i+\epsilon_j)\).

The cross ratio cancels common factors and the endpoint linear fields. The
identity \(\cosh(H+2J)\cosh(H-2J)=\cosh^2H+\sinh^2(2J)\) proves CEA8 directly.
Zero-field flip symmetry gives H(0)=0. Thus
\(\kappa_0=\frac12\log\cosh(2J)=\operatorname{arctanh}(\tanh^2J)\).
Because J>0, the formula is strictly maximal at H=0 and lies between zero and
kappa0. Consequently the actual loss lies in [0,kappa0] and is strictly positive
whenever H is nonzero. The same J and hence the same finite kappa0 can be fixed
throughout the entire family.

The adopted ST8 bounds apply to this genuine region and to the full original
generator. Their proof in STPL uses physical separation, finite ferromagnetic
pinned-mean comparisons, the full covariance cap and the signed four-Hessian
identity. In particular, the conditional mean is a mixture of the four pinned
means under the actual external outputs. No changed Girsanov law is treated as
a fresh Ising posterior. I checked the application and the reproduced necessary
proof; this review does not claim a new proof of the external DSS theorem.

## 6. CEA10–13: exact likelihood direction and strict amplification

The auxiliary delta=epsilon=0 calculation is made for a fixed finite n. At that
limit, the prescribed subset of all centers need not be a supported connected
current component. This causes no gap: here it defines a finite positive
partition-ratio function whose endpoint expectation is continuous. Original
record support is required and proved only for the final positive parameters.

The blocks and their original outputs are independent at this auxiliary limit.
For each block after the first, only its leaves have nonzero rates. Their prior
has correlation r, while the deletion prior consists of independent leaves.
Both signal laws have squared norm 2a. Their common deterministic-time Gaussian
factor therefore cancels, so the partition ratio is exactly the deleted-output
density divided by the actual-output density:

\[
R_0=(1+r\tanh h_u\tanh h_v)^{-1},\qquad E_{actual}R_0=1.
\]

Since 0<r<1, the ratio is bounded above and below by the stated finite constants.
For t>0 the two densities are different: the actual cross moment is
\(t^2ar>0\), while the independent deleted output has zero cross moment.
Their density ratio is therefore not almost surely constant under the strictly
positive actual density. Strict Jensen for the fourth power proves
\(1<b_t=E_{actual}R_0^4<\infty\). The direction of the ratio is essential here
and is correct in CEA10.

The first block has all three positive rates a. There the deletion removes an
observed center, so I do not infer that its bare partition ratio R1 has mean one.
CEA does not make that inference. It only needs its fourth moment dt to be
finite and positive. In that block H is exactly the observed center field,
which has a continuous strictly positive Gaussian-mixture density at t>0.
It is nonzero almost surely, so the physical loss e1 is strictly positive almost
surely and \(\alpha_t=E[R_1^4 e_1]>0\). The deterministic bound in CEA14 supplies
finiteness of both constants as well.

Partition ratios factor across the independent blocks. Their fourth powers
continue to use one common actual output in each block; C=D has not been
replaced by independent copies. The loss uses the first block alone at this
limit. Independence across different blocks then gives exactly
\(E K_t=d_t b_t^{n-1}\) and \(E K_t e=\alpha_t b_t^{n-1}\).
Both grow without bound with n for each previously fixed t>0.

## 7. CEA14–16: finite continuity restores all positive parameters

This step requires continuity only of deterministic-time endpoint expectations,
not of the stopping time or its exit event. For each already chosen finite n,
retain one raw Brownian coordinate at every vertex. Expectations can be written
as a finite sum of continuously varying spin weights followed by integration
against a parameter-independent Gaussian vector. Fields depend continuously on
delta and square-root epsilon, and every partition and pinned weight is finite,
strictly positive and continuous. At a zero rate the pure-noise coordinate
simply cancels from the partition ratios.

If \(S_J=2nJ+(n-1)\delta\), the energy lies in [−SJ,SJ]. The normalized prior's
density relative to uniform spins is therefore at least exp(−2SJ). This gives
\(\zeta_V(h)\ge e^{-2S_J}\prod_x\cosh h_x\). The complement consists of
isolated leaves, so its normalized partition is exactly the corresponding leaf
product. Hence \(0<R_C(h)\le e^{2S_J}\prod_c\operatorname{sech}h_c\le e^{2S_J}\),
and, since C=D, \(K_t=R_C^4\le e^{8S_J}\).

For fixed n and delta in a bounded interval this is a finite uniform dominating
constant, independent of the Gaussian output and epsilon. Together with
\(0\le e\le\kappa_0\), it proves continuity of both endpoint expectations.
No bound uniform in n is claimed or needed.

First choose n large enough for the two strict inequalities CEA15. The constants
dt, alpha_t and bt are independent of n. Then choose positive delta and epsilon
small enough to retain the strict margins in CEA16, simultaneously imposing
the open-near-zero restrictions in CEA5. This order of choices is valid for
every finite L, including L=0, and every fixed t>0. The final graph is connected,
all rates and edge couplings are strictly positive, and the record is now
supported by the earlier explicit current event.

## 8. CEA17–18: subtract the actual survivor cost

All MCS hypotheses now hold on the final supported extended record U. In
particular, mass is positive, the signal alphabet is finite with full support,
and the observation law and right-continuous filtration are unchanged. The
separately defined first positive return is a stopping time with
\(0<\sigma<\infty\) almost surely for this fixed model.

For p=2 the exact power drift has upper bound \(-2\mathfrak m+14Y\). Before
the compensated return, \(14J(\theta)-2\mathfrak m\theta\le0\). The finite-model
Novikov bound and bounded optional sampling therefore give
\(E[K_\theta^2\mid U]\le1\), and Cauchy–Schwarz gives \(E[K_\theta\mid U]\le1\).
The finite total observation mass is used to justify the martingale, not as a
uniform final estimate. The positive-return proof supplies no uniform window.

On {t<sigma}, theta=t. Positivity implies
\(E[K_t1_{t<\sigma}\mid U]\le E[K_\theta\mid U]\le1\).
Subtracting this from the full deterministic-time endpoint expectation in
CEA16 gives the first strict exit lower bound. The event {sigma=t} belongs to
the exit term; no continuity assumption about its probability is required.

For the loss, the original stopped Ito argument in STPL gives
\(E[e(O_\theta)^2\mid U]\le\eta(\eta+\rho)t^2/4\).
It uses \(e(0)=0\), nonnegativity, \(\mathscr L e\le\eta/2\), and
\(\|\nabla e\|^2\le\rho e\). Applying conditional Cauchy–Schwarz on the same
path with the stopped likelihood yields ST18. Since eta is at most 2rho and rho
at most 3/4, the stopped loss is at most \(3\sqrt6\,t/8\).

The alive deterministic-time loss is pointwise bounded by that nonnegative
stopped loss. Subtracting it from CEA16 proves the second strict lower bound in
the same example. Both exit terms retain Kt, rather than Ksigma. Neither proof
uses a stopped-output density, replaces the original output law, or alters the
once-Gram record distribution.

## 9. Source replay, historical status and final boundary

The direct source has 14 actual predecessor objects. I compared every declared
identity with current bytes. I also replayed the seven original MCS acceptance
gate entries and the two STPL review-pair entries, and compared both selected
original field sets exactly. The CEA source contains 17 local identity nodes,
its freeze contains two, and its formation gate contains three: 22 local nodes
in addition to the nine selected original gate nodes. This does not claim a
recursive audit of the predecessors' large ancestor manifests.

The 14 predecessors, CEA frozen three and formation external gate give 18
protected objects. Their current eight-field manifest digest is
`c0e50e6fca941335995aecc5a079105aa8d8800a0b86211632e985176b8f2e3b`.
The evidence and external reviewer gate record the final replay and actual
readback. All original frozen inputs remain unchanged.

MCS's source snapshot has an actual accepted nonauthor review. STPL's snapshot
has an actual complete review with author acceptance pending at that snapshot.
These are historical source states; this CEA review neither edits them nor
pre-signs later acceptance. Prior votes establish their own manuscript status
and are not added to CEA's new vote count. Scratch-relative or absolute source
paths identify the actual formation objects; their availability in a future
published copy is a publication/navigation matter, not silently assumed here.

The proved obstruction is to a uniform conditional bound for every supported
record based solely on the listed finite caps and stopped estimates. It does
not estimate the selected record's original probability or its label weight.
Those may be very small. Consequently the proof does not establish divergence
of the original once-Gram average and does not rule out an average argument
that pays for record rarity. It also does not establish a counterexample for
the fixed original Gaussian source schedule or for critical three-dimensional
lattice geometry. No moving signed-Hessian remainder has been paid.

**Final decision: PASS complete finite CEA1–18; 0 required fixes; 1 new CEA
nonauthor mathematical vote; 0 author or transferred votes.** Actual author
acceptance and publication remain pending. The original full problem is OPEN.

## 10. Methods and final readback convention

All mathematical checks above are analytic hand reasoning. No mathematical
program, simulation, enumeration, CAS or old checker was run. Python was used
only through uv for administrative text/JSON/path/byte/LF/hash operations.
AGENTS was actually read earlier in this same session; AGENTS2 was never read.
No other-unit file, predecessor, repository navigation or remote was modified.

At initial save, this review and its evidence still require their own actual
final FULL readback. Completion is recorded only after it happens in the
separate external handoff, followed by a fresh frozen-input byte gate. This
paragraph does not claim completion in advance and is not a self hash.
