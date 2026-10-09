# Spin drift branch handoff

**Unit:** Ising 3.3.10, batch 09.  
**Author:** /root/spin_drift.  
**Baseline:** 96ba7624f113684ccb593facf70e3261f019304d.  
**Main proof:** [spin-drift-response.md](../work/spin-drift-response.md).  
**Status:** complete SD1–SD37 passed root's full non-author review;
the author read that record in full and applied the requested
deterministic/rational-time clarification. No estimate changed;
no commit or navigation edit was made.

## Proved result

- SD7 classifies every nonnegative single-site rate with the same
  **sitewise** initial score as SS25:
  \(c_x=(1-\sigma_xt_x)(k_x-\sigma_xq_x)/2\), with flip-invariant
  \(k_x\ge|q_x|\). It does not classify cross-site cancellations
  of density divergences.
- SD11 pays the original-law weak reversible drift against fixed
  \(C_b^1\) field cylinders by \(O(b_a^2a^{-4})\), without (M).
  General records retain explicit flip variation.
- SD15 proves a new whole-path bound for the pure reversible
  compensation, started from \(\mu\), including deterministic
  time-dependent rate protocols:
  \[
  E\sup_{s\le T}|\Phi_a(f;X_s)-\Phi_a(f;X_0)|^2
  \le40b_a^2\int_0^T\sum_x\|k_{a,s,x}\|_\infty f(ax)^2\,ds.
  \]
  Its proof is an exact forward/reversed finite-chain martingale
  cancellation, with no spectral gap or critical moment input.
  A uniform initial \(L^p(\mu)\) density gives SD19's probability bound.
- SD20–SD24 identify the exact changed-law information:
  \[
  \mathcal I_k(\nu\mid\mu)
  =\sum_xE_\nu[k_x\{E_\nu(\sigma_x\mid\sigma_{\ne x})-t_x\}^2].
  \]
  Under \(\sum_x\|k_x\|_\infty\le Ca^{-4}\), a sufficient condition
  for its time-integrated weak cylinder contribution to vanish is
  \[
  b_a^2a^{-4}\int_0^T\mathcal I_k(\nu_{a,s}\mid\mu)\,ds\to0
  \quad\hbox{for every fixed }T.
  \]
  SD26 proves equivalence, with constants depending only on \(\beta\),
  to the reversible Dirichlet form of the square-root density.
  This condition is unproved for the full positive process.
- SD29 gives an actual-model obstruction to a small microscopic path
  KL transfer: at fixed \(\lambda\), fixed nonzero \(v\), and the
  minimal rates,
  \(H(\mathbf P^c_{[0,\theta a]}\mid\mathbf P^r_{[0,\theta a]})
  \ge c_{v,\theta}a^{-3}\).
  The proof uses \(c/r\in\{0,2\}\), the unique straight two-step
  coefficient \((KB)_{x,x+2e_i}=\beta M_{x,x+e_i}\), DLR finite energy,
  and no dominating Poisson clock in the radius-two dependency ball.
  No conclusion that normalized field paths differ is drawn.
- SD37 is a two-state conditional-fiber witness that equal initial
  score does not determine finite evolution.

## Remaining estimate

The changed law is not assumed to retain original DLR conditionals.
SD24 controls one-time weak cylinders integrated over deterministic
time; it does not control the random reversible drift under the
nonreversible path law or arbitrary past-dependent multipliers.
The signed drift \(b_a\mathscr P_K\), the first Gaussian sector,
the common nonzero stress amplitude and signed SCT shell remain open.

## Read and review scope

ENTRY, the complete problem, input README, repository AGENTS, the full SS
main proof and its full non-author review were read. AGENTS2 was not read.
No new peer theorem, external critical input, numerical run or old
checker is used.

Root supplied the general signed/reversible and changed-law direction.
This branch independently derived and communicated the precise path and
information estimates and the actual entropy bound before drafting.
Concurrent mesh-dependent-\(\lambda\) candidates are not inputs; the
entropy lower constants here may depend on fixed \(\lambda\).

The [completed review](../work/review-spin-drift-response.md) checked
the factors in SD21 and SD27, stationarity used only in Section 3,
rate-zero path absolute continuity in Section 5, and the collar and
time scale in SD36. Its sole time-version clarification was applied:
SD17 holds at each deterministic time, hence all rational times
simultaneously, and the path supremum follows by right continuity.
This branch subsequently received a separate allocation to review
the AP manuscript; its full review is recorded in
[review-auxiliary-parameter-response.md](../work/review-auxiliary-parameter-response.md).
No other file was edited.
