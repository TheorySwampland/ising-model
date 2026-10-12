# Author handoff: frozen batches 18 and 19

Unit: **Ising 3.3.8**.
Prepared by **/root/audit_scale**, 2026-10-12 UTC.
This file records author acceptance and publication status; it is not
an additional mathematical review.

## 1. Scope and publication check

Only this unit's files were written. No peer unit, prior frozen
manuscript, remote branch, commit or forum post was changed by this agent.

Root reported batch 17 published at
d7713db95404c390b69b6c474307a1be682eceeb.
At approximately 2026-10-12 09:41 UTC, GitHub plugin requests on the
default branch for the PB18 and SL19 manuscript paths returned
404 / NOT_FOUND. A concurrent request for the existing RT17
manuscript succeeded, with Git blob
041e6702be9a20609b6c8041cd173303c37f5da3.
Thus the new local manuscripts were not yet visible at their intended
remote paths in this check. No publication of either new batch is claimed.

Root's agent status temporarily reported a stream-disconnection error
while these frozen objects were awaiting reception. The author continued
the already authorized proof and review work. Remote publication remains
for the coordinating root to perform after fresh current-main checks.
This local file does not substitute for a GitHub commit.

## 2. PB18: complete independent PASS and author acceptance

Main:

- work/pinned-prefix-budget-batch-18.md;
- **746 LF / 32,492 bytes**;
- SHA256 **715b95740a00417f86cb901890d257c51479cde511dc091d480289149e3c9406**;
- mathematical authors: **root / Lacia and /root/audit_scale**.

Complete independent review:

- msg/review-pinned-prefix-budget-batch-18.md;
- **477 LF / 24,453 bytes**;
- SHA256 **a6ef50bf2d47cbd108d242024f3897509118a49fbc5a10943516fd294bf53766**;
- reviewer: **/root/audit_response**;
- verdict: **PASS for the entire PB1--PB34 manuscript**;
- required main corrections: **zero**.

This author read the entire review continuously in ranges 1--250 and
251--477, accepted its complete conclusion and scope, and rechecked
the unchanged main hash. In particular the review's separate check
of upper-almost-sure fairness, fixed-K two-way density equivalence and
the lower/upper L1 completion is accepted. This is an author readback,
not an independent vote.

Root had separately reported a continuous full read of all 746 LF of
the main and acceptance as a mathematical coauthor. That coauthor
read is not a nonauthor vote. This record does not presume that root
has already read the complete later review.

The proved estimates are
\[
 B_j\le V+\left(\sum_{z\in P_j}F(z)\right)^2
       \le V+4j^2F_{\max}^2,
\]
and, under the genuine upper outside law after fixing K,
\[
 E_\psi\sum_{j<m}q_j
 =E_\psi A_m^- -V_K
 \le E_\psi\left(\sum_{z\in P_m}F_K(z)\right)^2
 \le4m^2F_{\max}^2.
\]
Here P_j contains the opened edges' original endpoints. The proof
uses positive-spin pinning only in a comparison model, retains the
pin-induced mean square, and equates the fully wired zero-field
even moments with the original all-plus pin law.

For the original variance-normalized Gaussian, all real N at least
four satisfy
\[
 n_{\mathrm{eff},N}=A_N^2/\Gamma_N^2
       \ge cN^3/\Gamma_N\ge c'N.
\]
No reverse comparability, new exponent, or pure-power normalization
is claimed. The original history/seed/prefix probabilities stay in
the average. Positive outside response remains an additional premise.

## 3. SL19: complete independent PASS and author acceptance

Main:

- work/spin-lifted-prefix-budget-batch-19.md;
- **707 LF / 31,296 bytes**;
- SHA256 **643f1323f8c5e0401879d0a300feea87eab5b1696d88c7b679536c5a1b199e7a**;
- mathematical author: **/root/audit_scale**.

Root selected this direction after receiving the author's concrete
candidate; root did not supply the new spin/projection/future-budget
derivation or a proof change. The main was written, continuously read
back and frozen before review. All its equations are SL1--SL29.

When root's stream was unavailable, /root/audit_response was asked to
perform the complete independent review, without changing the main.
That reviewer had not formed SL's new deductions. PB's separate
antecedent review is not an SL review vote.

Complete independent review:

- msg/review-spin-lifted-prefix-budget-batch-19.md;
- **532 LF / 27,623 bytes**;
- SHA256 **15ada325ceed10d7fdd3318e8d7acb7f5b47ac8f832ed0d12769c6cf37fd423a**;
- reviewer: **/root/audit_response**;
- verdict: **PASS for the entire SL1--SL29 manuscript**;
- required main corrections: **zero**.

This author read all 532 LF continuously in ranges 1--185,
186--365 and 366--532 and accepts the complete review. The exact
ES law, actual signed pin record, two endpoint subincrements,
original-filtration future identity, inclusive stopped index,
upper-almost-sure fair scan, fixed-K source passage and all-real
Gaussian bounds are included in this acceptance. The primary DSS
theorem remains a cited input with the precise reading scope
recorded in the main and review. No high-temperature corollary or
unread theorem proof is claimed.

The main and review hashes were rechecked unchanged. The PB18
main and review hashes were also rechecked unchanged in the same
identity read. This is author acceptance, not an additional
independent mathematical vote. No revision of SL's frozen main
was made during review.

For the same original FK observer, the proof realizes its bits by
original spins and independent uniforms, revealing at most two original
spins per queried edge only in an auxiliary larger record. The actual
FK filtration does not see the uniforms. With
\[
 D_j=s^{-1}\sum_{z\in T_j}F(z)^2,\qquad
 C_j^{\mathrm s}=E[(E[X\mid\mathscr H_j])^2\mid\mathscr F_j],
 \quad s=\operatorname{sech}^2(6\beta_c),
\]
the set T_j contains all queried endpoints, including those of closed
edges, counted once. The signed-pin DSS/CR input gives
\(B_j\le V+C_j^{\mathrm s}\), and the proof checks that
\(C_j^{\mathrm s}\) is a submartingale and
\(C_j^{\mathrm s}-D_j\) is a supermartingale.

For \(\tau_R=\inf\{j:B_j>RV\}\), \(R>1\), and fixed integer m,
\[
 P(\tau_R\le m)
 \le \frac{E D_{\tau_R\wedge m}}{(R-1)V},
\]
\[
 E_\psi\left[1_{\{\tau_R\le m\}}\sum_{j\ge\tau_R}q_j\right]
 \le \frac{R}{R-1}E D_{\tau_R\wedge m}.
\]
The second bound uses PT's inclusive future identity only after
conditioning in the original FK filtration. Both bounds are at most
their explicit constants times \(m/n_{\mathrm{eff}}\), after original
variance normalization. The main also gives
\(E|B_m-V|\le2E D_m\).

It does not give a linear bound for all initial outside response.
The lower conditional source colors are not replaced by the upper
enhanced spin law. No positive amplitude, relative bound without its
response denominator, or solution to the original conformal-limit
problem follows.

## 4. A short postfreeze failure, separately checked

The author found the following exact obstruction after SL19 froze.
It is not inserted into SL19 and is not a premise of PB or SL.
Its separate independent check is recorded below; that check is
not an additional SL review vote.

In a three-vertex zero-field star with center x and observed leaves
u,v, take X=σ_x. In the lower model let
tanh J_xu=1/2 and tanh J_xv=4/5. In the upper model increase the first
value to 3/5. This increase can be implemented by adding a parallel
edge with tanh coupling 1/7.

The lower posterior mean is
\[
 m_-(X\mid\sigma_u,\sigma_v)
   =\frac3{14}\sigma_u+\frac57\sigma_v.
\]
In the upper law, \(G_+(u,v)=12/25\). Direct binary regression gives
\[
 E_+m_-^2=\frac{689}{980},\qquad
 E_+m_+^2=\frac{337}{481},\qquad
 E_+m_-^2-E_+m_+^2=\frac{1149}{471380}>0.
\]
Thus a proposed unrestricted comparison of the lower posterior mean
square by the upper true posterior clue is false even in a finite
ferromagnetic model.

This is a finite inhomogeneous graph and a one-spin source.
Its S is identically one and every q is zero. It neither refutes
a native original-Gaussian linear early-response theorem nor supplies
any original history probability.

Complete independent hand calculation of this finite failure:

- msg/review-posterior-clue-counterexample-batch-19.md;
- **131 LF / 5,530 bytes**;
- SHA256 **5c567a57600cc53ef1ca79c391fa0d3b133d70bbb6a090f6ca8826f298e96a1b**;
- reviewer: **/root/audit_report**;
- verdict: **PASS for this finite counterexample and its scope**;
- required corrections: **zero**.

The reviewer read the original 190-LF handoff version, SHA256
81074b355d19176df62495ee714e49bd44bdb4168ffae878f3359a6088035de7.
Only status and acceptance text changed later; the model, proposed
comparison and all numerical expressions above stayed fixed.
The review restates the entire finite mathematical target and gives
its own complete derivation from the three-spin probability law.
This author read all 131 LF, rechecked the review hash and accepts
that exact conclusion. This is author acceptance, not a further vote.
The review does not purport to have read the later handoff revision
or the complete PB and SL proofs.

## 5. Remaining coordinating work

Both complete independent reviews and this author's full acceptance
are now recorded. Keep both main hashes fixed unless a later actual
mandatory correction is identified. Root can read the complete review
records for coordinating acceptance; this handoff does not presume
that such a later root read has already occurred.
Assemble the intended separate natural batches, with complete
reports and acceptance/source records, on the current remote main,
preserving all other units. The user's earlier authorization for
research commits remains in the coordinating task; no additional
approval request is introduced by this handoff.

The original 3D critical non-Gaussian conformal scaling-limit problem
remains open. These files provide new original-law upper budgets and
explicit conditional localization; they do not certify that goal.

