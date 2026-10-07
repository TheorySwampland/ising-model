# Independent review of the refreshed physical-gap audit

Research date: 2026-10-08. Unit: Ising 3.3.1.
Reviewer: geometry/source-law investigator, independently of the author.

**Decision:** the inspected continuation statements and the new F5 combination
pass within the source-specific scope below. F6 and the PS/BL qualifications
are correct. No mathematical repair is requested. This review supplies no
positive critical amplitude or closure of an original O1–O5 obligation.

## 1. Bound author object and actual reading scope

The entire 281-line [author manuscript](current-main-physical-gap-audit.md)
was read, including F1–F7, current-source qualifications and the research
decision. This review binds exactly:

- 14,235 bytes;
- SHA256: 6c1700f97831838ab0f6f1ea4acb2f20c2d6dca602c25dabdb8c585bc518e868;
- Git blob: e1e081c79286c8c9cf5cc3b5d1e98f5e48270b05.

The new mathematical interface independently reconstructed here is F5,
including both limiting prediction spaces. F6 was separately recomputed.
The elementary source-law density calculation F3 and the trial/optimizer
directions in Section 2 were also checked.

Source intake is deliberately bounded:

| Input | Exact Git blob | Reading/reconstruction relevant here |
|---|---|---|
| 3.3.2 complete-mask-cubic-gain.md at 41f8ddf4 | 928d5da185b7ce6eddb3fa32dbb8e68ee253c194 | CG1–CG9 source/mask/baseline; CG15–CG17 trial and exact score; CG24–CG34, variance conclusion, uniform theorem and full-support passage. The omitted three-forced-site and tensor-retention proof paragraphs were not newly reaudited here. |
| 3.3.2 bulk-gaussian-reveal-calibration.md at a351 | eb575b39fb8f9db4639bf9d0ea74ca6b9e3471cb | BG1–BG9, original source and weighted covariance contraction; complete Section 6 full-mask, source and Gaussian-linear projection passage. Not a new full BG audit. |
| 3.3.3 spectral-posterior-corollary.md at 13d0 | 29f9828ea94edb05a3bc69d2be0b2a3d9fcd03c2 | Entire PS1–PS15 author and complete review previously read in this reviewer's immediate intake; finite score algebra independently reconstructed. |
| 3.3.3 review-spectral-posterior-corollary.md | 60e3b37627df513768ac30128141a955e44233cd | Complete review read; its verdict is not a proof premise. |
| 3.3.3 bounded-lipschitz-posterior-pruning.md at 13d0 | 62bc3cac670f491badd8eb0ee1c277a9f7852b0b | Entire BL1–BL16 and outer passage independently checked in the same intake. |
| 3.3.3 review-bounded-lipschitz-posterior-pruning.md | fe216bb64ba445492694cb114f9f9c9a7727727a | Complete review read. |

The CG/BG local materializations were independently rehashed to the listed
blobs. The PS/BL objects were previously fetched through the GitHub plugin
at fixed 13d0dd206b88245b66a407fcfb481aabb251136d and byte-verified.

CG's lower-gain theorem F1 is retained with its separate complete independent
intake; this review checks its exact interface and consequences, rather than
claiming another audit of every CG/TC/Binder dependency. RT, MS, unit-2 signed
conditioning and the defect-unit fold sections were read here as the author's
bounded reports, not newly certified from their entire primary proof chains.
Their separate source audits remain necessary. Pending archive/source links
are provenance work, not mathematical premises substituted for those proofs.

## 2. F5 uses one source, one mask and the bulk norm

At each fixed N, all quantities are in the prescribed original free critical
state. Both sides use

\[
 w_x=e^{-|x|^2/(2N^2)},\quad
 V_g=E\left(\sum_xw_x\sigma_x\right)^2,\quad
 X=V_g^{-1/2}\sum_xw_x\sigma_x,\quad EX^2=1,
\]
\[
 \lambda=F_w(0),\qquad
 t_x=\alpha w_x/\lambda,\qquad
 \pi_x=t_x/(1+t_x).
\]

This is the FULL BULK source and mask. Neither lambda nor the observing set
is replaced by a compact-plane normalization. The fourth quantity is
B_N=-kappa_4(X), with no additional factor two.

The Gaussian potential upper bound F_w(x)<=lambda proves weighted Schur
contraction of lambda^(-1) sqrt(w) G sqrt(w). Restricting to a finite
observation window I and using pi_x<=alpha w_x/lambda therefore gives

\[
 \kappa_I=\|\Pi_I^{1/2}G_I\Pi_I^{1/2}\|\le\alpha.
\]

In a finite free outer box the same comparison follows first from
nonnegative entries and domination by the infinite free covariance.
This is an operator norm argument, not an entrywise-to-Loewner inference.
The source is positive, so the PS relative sandwich is applicable; no
signed-source envelope substitution is required.

For the finite observation window, let P_I be the complete posterior energy,
Q_I the complete mask-dependent linear energy, and q_I the deterministic
coefficient optimum. The rational inclusion probabilities give the exact
matching Gaussian precision pi_x/(1-pi_x)=t_x. Thus q_I is precisely the
linear score for the BG Gaussian-noise experiment. PS yields

\[
 0\le P_I-Q_I\le P_I-q_I
       \le\frac{\alpha^2}{1+\alpha}\operatorname{Var}(X).
\]

No Gaussian SIGNAL or equality of nonlinear posterior laws is used.

## 3. Fixed-window, full-mask and outer passage

At fixed N and alpha,

\[
 \sum_x\pi_x\le\alpha W/\lambda<\infty,
 \qquad \sum_xw_x/\sqrt{V_g}<\infty .
\]

First fix I and take free outer exhaustion, retaining V_g, lambda and the
original pi throughout. Finite observed atom probabilities stay positive;
the target's deterministic coefficient tail tends to zero at this fixed N.
Thus the complete posterior and all finite-window covariance/projection
scores pass to the original infinite-state experiment.

Next enlarge I on one common spin/mask probability space:

- P_I converges to the full posterior energy P_N by the increasing-sigma-field
  L2 martingale theorem. The union records the entire original mask and all
  revealed spins. Absent-site flags are spin independent.
- For each realized full mask B, its support is finite almost surely and
  eventually B intersect I=B. Its finite-mask linear projection energy is
  at most EX^2=1. Dominated convergence, or nested projection convergence,
  gives Q_I -> Q_N.
- The deterministic coefficient linear spaces generated by B_i sigma_i,
  i in I, are nested. Their scores increase to the score of their closed
  full span. Finite-window matching gives the same limit for the Gaussian
  coordinate spans, which is BG's complete Gaussian linear score q_G,N.
  This identifies the needed q limit without postulating an inverse of an
  infinite mask matrix.

Accordingly the PS upper bound passes to the exact full-bulk experiment.
Almost-sure finiteness alone is not used to pass arbitrary cubic moments:
CG has its separate exponential count moments and projection bounds for
those scores. The PS passage above needs only the stated L2 and projection
control. No uniform outer speed or simultaneous source-scale/volume limit
is assumed.

## 4. Trial versus optimum: the F5 directions are correct

CG's predictor is

\[
 \widehat X=L_B+(b/S)1_{\mathsf G}U_B .
\]

The complete mask-linear baseline L_B is retained even on bad masks.
The event is a mask-measurable coefficient of the cubic addition, not
conditioning or replacing the original mask law. Its exact score satisfies

\[
 2E[X\widehat X]-E\widehat X^2-Q_N=b^2/S.
\]

For every square-integrable predictor Y in the FULL original record,

\[
 2E[XY]-EY^2
 =P_N-E|E[X\mid B,\sigma_B]-Y|^2\le P_N.
\]

Apply this to the stated trial only after defining the same full experiment.
CG31 then gives

\[
 c\alpha^3B_N^2
 \le b^2/S
 \le P_N-Q_N
 \le P_N-q_{G,N}
 \le\frac{\alpha^2}{1+\alpha}.
\]

This is exactly F5, with CG's fixed N_0 and strength interval, uniform down
to every positive alpha<=alpha_0. It does not transfer CG's trial UPPER bound
to the complete degree-three or posterior optimum. Conversely a lower gain
of some other predictor need not lower-bound this calibrated trial.
The manuscript states both distinctions correctly.

The bounds are compatible with B_N tending to zero. An alpha^2 upper budget
does not exclude an alpha^3 B_N^2 signal and supplies no positive B_N lower
bound. The newer CG mechanism genuinely removes the older additive
Gaussian/reveal comparison error from this particular relative calibration.

## 5. F6 and current posterior scope

For the original selected plane window, the positive Rayleigh lower bound
V_p/|Pi| and the selected row-sum upper envelope give

\[
 \lambda_R^{plane}\asymp_L R^2h_R,\qquad
 a_R\asymp(R^2h_R)^{-1}.
\]

This is distinct from the bulk lambda used above. The inherited inequalities
delta_R>=cR^(-3/2) and a_R<=CR^(-1/2), together with
T_R=delta_R^(-1/336), yield

\[
 T_Ra_R\le C R^{1/224-1/2}
         =C R^{-111/224}\longrightarrow0 .
\]

Thus the time-T_R exponential mask has inclusion probabilities comparable
to T_R a_R, and its covariance intensity is comparable, at fixed L, to T_R.
On a delta_R->0 branch it diverges. F6 is correct.

BL preserves declared target conditional laws in its fixed weak metrics at
small fixed intensity. It does not give observed-spin degree control,
microscopic total variation, or accumulated conditional pruning at this
growing horizon. PS remains a valid energy inequality there, but its upper
error is not o(1). The author's CG/BL/PS distinctions preserve these scopes.

As a separate elementary check, F3 follows directly from
K_4=2G_12G_34 R and B_N=2 delta_bar_N: the normalized fourth endpoint density
is R/delta_bar_N, bounded by 1/delta_bar_N. Integrating its log proves the
stated KL upper bound. It does not turn normalized endpoint spread into
absolute amplitude or create a channel to Q_uv/Q_p count entropy.

## 6. Acceptance and research boundary

The author accurately retains the remaining dense count-entropy premise,
the reflection-matched condition for linear cross recovery, and the need
for an independent original physical/nonlinear or fourth amplitude.
The new F5 is a sound combination of compatible actual experiments and
requires no repair. All original O1–O5 remain open.

Only this new review was written. No author, source registry, peer file or
existing audit was modified.
