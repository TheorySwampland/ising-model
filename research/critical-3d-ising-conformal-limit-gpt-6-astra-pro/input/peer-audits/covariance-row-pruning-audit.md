# Read-only audit: actual covariance-row pruning

Remote source checkpoint: a3514b234d3ada80f3469226d35216fef4c38659.
Unit read: Ising 3.3.3. Reader: Ising 3.3.1 geometry investigator.
Only this scratch note was written; no repository or peer file was changed.

**Finding:** CR1–CR30 is a valid actual-law, all-real-scale pruning result
at sufficiently small fixed covariance-adapted observation intensity.
It preserves the full spin-linear target posterior in annealed L2 and
every fixed finite list of the stated record moments. It does not close
our polynomial-degree, positive physical/nonlinear gain or bulk count-entropy
gap. In particular it does not supply a growing-intensity pruning theorem.

## 1. Exact objects and audit scope

The coordinator materialized the following exact remote objects under
research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/.
I read both files in full and recomputed their Git blobs from their bytes.

| File | Bytes / lines | Git blob | SHA256 |
|---|---|---|---|
| covariance-row-pruning.md | 22312 / 418 | a72b5e51e9a30c9aa5f7f75e45c3d9eae2aad433 | d7559e5395eacc54fd324898d7e75862651641f3d7f9b5a55e5adfccbf284a07 |
| review-covariance-row-pruning.md | 22495 / 515 | 2420339c109cc56f196d09370cd386552609124d | 167b164d466f20b0927fa26b493000bc29ad61cf2f3ea647b06323f67979526e |

The published author includes the reviewed v2 object and a publication
appendix. Its stated v2 SHA256 is
6e788c770248f1b241dffccde882720d4b02c6911fed091da19cf2ea09f66248;
the different published hash is explained, not a mathematical version mismatch.
The review records the sole v1-to-v2 clarification: the conditional-probability
interval applies after extra pins **within the retained set T**.

I independently reconstructed the numbered finite inequalities, the plane
covariance normalization, the fixed-moment estimates and the limit order.
I also checked the review's reconstruction of the inherited strict
susceptibility implication. This is not a new direct reopening of the original
DSS, DCP, ADC papers or the full historical source chain. The finite DSS
normalized pin bound, infrared bound, and already adopted exact-model
susceptibility refinement remain attributed inputs. The peer review's pass
label was not used as a mathematical premise. The separate new TR/TP caution
files were not read in this intake; no claim from them is needed below.

## 2. The exact finite mechanism passes

An original spin-independent Bernoulli mask B has probabilities pi_i.
A deterministic symmetric entrywise majorant K>=G, K_ii=1 defines

\[
 Y_i=\sum_{j\ne i}\xi_jK_{ij},\qquad
 T=\{i\in B:Y_i\le q\},\quad D=B\setminus T,\quad
 m_i=EY_i,\quad v_i=\operatorname{Var}Y_i,\quad \delta=q-\max m_i>0.
\]

Y_i excludes xi_i, so the crucial deletion bound is exactly

\[
 P(i\in D)\le\pi_i\,v_i/(q-m_i)^2.
\]

The retained indicators can be dependent. No union bound over all sites is
used. For any mask, the row of K restricted to T is at most q.
DSS bounds the binary half-jump after arbitrary previous signed pins by the
original zero-field G_ij. It therefore bounds the genuine integrated-out
marginal's conditional influence c_ij by K_ij. Symmetry of K gives both
row and column sums at most q, even though c need not be symmetric.

The conditional-probability interval is also correct: spin flip in the
original zero-field marginal gives m_i(-eta)=-m_i(eta); flipping the pinned
coordinates of T one at a time gives |m_i(eta)|<=q. Thus the complete
within-T conditional probabilities lie in [(1-q)/2,(1+q)/2]. Partial pins
within T are averages of these patterns. External hidden pins need not
preserve this interval or spin-flip argument, although DSS influence bounds
still apply.

For a real spin-linear X, write F_i^abs=E[X_abs sigma_i].
The exact squared martingale reveal increment is the conditional spin
variance times the square of the half-jump, at most (F_i^abs)^2.
Orthogonal increments prove CR10–CR12. There is no division by a small
conditional variance. Since the original mask is independent of spins,
retaining the whole mask supplies no extra spin information once T,sigma_T
are given.

The covariance budget is genuinely Loewner:

\[
 F^{abs}(F^{abs})^{\mathsf T}
 \preceq\operatorname{Var}(X_{abs})G,\qquad
 S_X=\sum_i\pi_i(F_i^{abs})^2
 \le\operatorname{Var}(X_{abs})\|\Pi^{1/2}G\Pi^{1/2}\|.
\]

The second step uses the rank-one operator norm, not a trace.
Consequently the full posterior loss is at most v S_X/delta^2.

For a deleted linear record, expansion at a fixed mask gives
E R_D^2 <= sum_i a_i^2 xi_i 1_{Y_i>q}(1+Y_i).
On the bad-row event, x=Y_i-m_i>d=q-m_i, and x1_{x>d}<=x^2/d.
Thus

\[
 E[(1+Y_i)1_{Y_i>q}]\le(1+q)v_i/(q-m_i)^2,
\]

which verifies the coefficient in CR16. The bounded mask-dependent extension
first replaces a_i^2 by its deterministic bound; it does not factor a random
coefficient out using independence.

## 3. Actual critical assumptions and all-scale conclusion

The model is the prescribed free critical nearest-neighbor Ising law on Z^3.
There is no P power law, R Riesz limit, field-law limit or Gaussian-law premise.
For a fixed nonzero nonnegative compact smooth planar profile rho,

\[
 \lambda_N=\|\sqrt{\rho_N}\,G_\infty|_{I_N}\sqrt{\rho_N}\|,
 \qquad \epsilon_N=\log(2+N)/\lambda_N.
\]

The positive square/Rayleigh argument and covariance Cauchy comparison of
translated windows give

\[
 c_\rho\chi_{\lfloor N\rfloor}/N
 \le\lambda_N\le C_\rho N.
\]

The already proved actual refinement chi_R/R^(4/3)->infinity therefore implies
lambda_N/N^(1/3)->infinity and epsilon_N->0 on **all sufficiently large real
scales**, not only selected radii. The normalization is actual covariance
dependent; it is not the original problem's fixed pure-power normalization.

For masks pi_i<=alpha rho_i/lambda_N, the row mean and variance satisfy

\[
 m\le C_\rho\alpha,\qquad v\le C_\rho\alpha\epsilon_N,
 \qquad \|\Pi^{1/2}G_H\Pi^{1/2}\|\le\alpha .
\]

The last comparison is a valid operator-norm comparison via nonnegative
entries and absolute vectors, not entrywise-to-Loewner monotonicity.
Taking q=1/2 and alpha<=alpha_0 with C_rho alpha_0<=1/4 gives, uniformly
in finite free outer boxes,

\[
 E|M_B-M_T|^2
 \le C_\rho\alpha^2\epsilon_N\operatorname{Var}_H(X_{abs}),\quad
 E M_B^2\le\alpha\operatorname{Var}_H(X_{abs}),\quad
 E\mathcal E_{\nu_T}(M_T,M_T)\le\alpha\operatorname{Var}_H(X_{abs}).
\]

For a nonnegative source normalized by its original infinite-state variance,
Var_H(X_abs)<=1. For a signed source one must retain Var(X_abs);
the manuscript correctly does so. No source/plane separation is required.

At each fixed N the observed set and masks are finite. Free-box convergence
and finite energy pass the conditional means; only then does N tend to
infinity. An absolutely summable source is handled at fixed N by coefficient
truncation and conditional-expectation contraction. No increasing intensity,
infinite observed plane or growing-degree limit is inserted into that passage.

## 4. What record preservation does and does not say

For deterministic coefficients |a_i|<=A sqrt(lambda_N)/N, CR16 gives
E|R_B-R_T|^2<=C alpha^2 epsilon_N. Conditional on spins, R_B separates
into a spin-linear mean and independent centered mask noise.
The mean's absolute positive-source variance is O(alpha^2); the mask noise
has variance O(alpha) and maximum summand O(N^-1/2). The set-partition
moment expansion therefore bounds every fixed even moment. Positive even
spin moments and D subset B give the same bounds for R_D.
Interpolation and Holder prove preservation in every fixed finite Lr
and of each fixed finite product. The scaling in CR30 is exact for both
pi=s/(1+s) and pi=1-exp(-s), with their distinct original inclusion weights.

This does not imply approximation of the complete posterior by a bounded
spin-polynomial degree. The retained marginal integrates out the rest of the
lattice and need not be a pair-interaction Ising law. A heat-bath generator's
conditional expectation of a spin or monomial can contain higher spin degrees;
the influence/energy estimates do not make that polynomial subspace invariant.
Spectral cutoff and polynomial cutoff are different objects.

Likewise, a small full-posterior loss controls distance between M_B and M_T,
not a projection-intertwining map between the complete degree-d spaces of B
and T. Conditioning a polynomial using deleted coordinates on T can produce
a higher-degree function of sigma_T. CR26–CR30 concern fixed prescribed
record lists and moment orders, not arbitrary optimized arrays or unbounded
degree. These distinctions are explicit in the author and review.

## 5. Direct relevance to the current Ising 3.3.1 route

This is usable actual-model progress: a small fixed-intensity observation can
be replaced, at vanishing target-posterior cost, by an observation whose every
retained marginal has contracting influences. It removes a bad-mask obstacle
without P/R hypotheses. It supplies neither a nonzero nonlinear residual over
the full Gaussian linear benchmark nor a positive original fourth amplitude.

It also does not reach our growing clearing horizon by substituting parameters.
On our selected radii and a fixed enlarged patch, the plane covariance norm
is comparable (with fixed-patch constants) to R^2 h, while

\[
 a_R=(R+1)/\chi_R\asymp(R^2h)^{-1}.
\]

The lower norm bound follows from V_p/|Pi| and the upper from the selected
row-sum envelope. Thus lambda_R a_R is bounded above and below by positive
fixed-patch constants. For the uniform time-t mask pi=1-exp(-t a_R), its
CR-scale intensity is of order t when t a_R is small.
At our T_R=delta_R^(-1/336), the inherited
delta_R>=c R^(-3/2) and a_R<=C R^(-1/2) imply
T_R a_R<=C R^(-111/224)->0. Hence on a delta_R->0 branch,

\[
 \alpha_{\rm effective}\asymp_L T_R\longrightarrow\infty.
\]

This lies outside the small-alpha row-mean premise. CR does not assert the
needed pruning loss estimate there. Splitting the clock into many intervals
would require an additional adaptive/accumulated-error theorem and a
polynomial-degree argument; those are not supplied by CR.

Finally, no estimate in CR compares Q_uv's plane-count submeasure to the
original Q_p count law, or bounds its dense-support likelihood entropy.
The current physical gain, fixed-degree and count-entropy obligations remain
open. The refreshed handoff may credit this unconditional fixed-small-intensity
posterior reduction, while retaining those exact limitations.

## 6. Bounded read of the later archived failed amplitude attempt

After completing the CR audit I inspected the headings, opening outcome,
Section 4 (LCN10–LCN15), Sections 6–7 (LCN25–LCN32), and the continuation/
publication ending of critical-fourth-lower-bound-attempt.md, materialized
from the later archive-only c1e30477 update. Its computed Git blob is
93cab85a1f115e4af4f5e263c8646bd757e7d915. This was not a full reading of
its 657 lines or a new audit of its forest proof in Section 5.

The inspected exact obstruction is consistent with our current interface:
delta_w=A_w-C_w retains the nonnegative induced-partition compensation,
and no bound preventing C_w=A_w-o(1) is obtained. In particular a two-site
positive-source example has deletion loss 2 epsilon t+epsilon^2 but
one-site linear regression energy (t+epsilon)^2. Their ratio tends to zero;
there is no graph-uniform lower comparison by this capacity argument.
The generally valid displayed conditional-variance comparison has the
opposite direction, deletion loss <= complete prediction energy. It gives
no lower physical gain from CR's posterior preservation.

The inspected fixed-cubic collision estimate LCN31–LCN32 separately assumes
the two-point power upper bound P with 1<p<2. Its repeated/close plane-label
contribution is O(a^2) / O((epsilon+a)^2) for fixed probes. It is an upper
budget ruling out that microscopic source of a macroscopic cubic gain,
not an unconditional positive actual amplitude. No conclusion in this
archived failed-route record upgrades CR's bounded-intensity reduction to
the missing physical gain or polynomial-degree approximation. The CR
mathematical source snapshot remains a351, unchanged by this archive update.
