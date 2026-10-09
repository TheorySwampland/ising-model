# Gaussian-observation terminal tails and the remaining native obligation

Ising 3.3.3 — dated source/use and obligation card, 2026-10-09 UTC.
Compiler: /root/review_native_initial_cost (NI). Status: bounded source intake and direct consequence accounting, not a new theorem manuscript, not an independent ancestor review, and not a claim that the original problem is solved.
Snapshot actually retrieved: commit 399c3ff0ed6749a2be6c0d6bb8cd93b88fb415fa, tree 283ff39e8690c0d61ec0455054208c90baa3a49b, 11940 entries, not truncated. Exact files and this round's actual read scopes are in the companion metadata.

The question was whether the remaining arbitrary-strength fourth-moment estimate for a full-target partial-record linear predictor is necessary for a useful Gaussian-observation interface. The precise answer is conditional on which interface is used. The genuine raw-even posterior energy and its nonnegative innovation-energy integral have an already paid terminal tail on deterministic near-complete windows. The unrestricted random square of the full-target optimal linear predictor remains a different, unpaid estimate. Neither statement supplies the positive native prediction energy required by NP1/NP14.

## 1. Original variables and actual records

Use the original critical zero-field free nearest-neighbor Ising law on Z^3. At each fixed real R>=1 retain
\[
 w_x=e^{-|x|^2/(2R^2)},\quad W=\sum_xw_x,\quad X=\sum_xw_x\sigma_x,\quad
 V=EX^2,\quad \lambda=(G*w)_0,\quad q_x=w_x/\lambda,\quad
 \delta_R=-\kappa_4(X)/(2V^2).
\]
These are the full-source quantities, not values recomputed in a window or deleted graph. SWQ1--2 restate the all-real calibration
\[
 1\le \ell_R:=\lambda W/V\le\ell_*<\infty .
\]
For a deterministic finite or countable I, put
\[
 X_I=\sum_{i\in I}w_i\sigma_i,\qquad r_I=\operatorname{Var}(X-X_I)/V.
\]
Positivity of the original correlations and source gives 0<=r_I<=1. The source, observer and strength choices below are deterministic; they may depend on R. A random native set is introduced separately only in Section 5.

On the same original spin sample take independent Brownian motions B_i and observe
\[
 Y_i(t)=t\sqrt{q_i}\sigma_i+B_i(t),\quad i\in I,\qquad
 {\cal F}_t=\sigma(Y_i(s):i\in I,\ 0\le s\le t).
\]
For deterministic t>0 its spin posterior equals that given by the endpoint record Z_i(t)=Y_i(t)/sqrt(t). This has exactly the actual channel law Z_i(t)=sqrt(tq_i)sigma_i+N_i. The Brownian construction is a coupling across times, not a change in the one-time law or in the posterior denominator. Let
\[
 A=X^2-V,\qquad Q_t=E[A\mid{\cal F}_t].
\]
No current record is included in this conditioning.

## 2. The already paid terminal bound

SWQ28--29 uses the actual scalar observable
\[
 Y^{\rm sc}_{t,I}=\sum_{i\in I}\frac{w_i}{\sqrt{tq_i}}Z_i(t)
 =X_I+N_v,\qquad
 n_I(t):=v/V=\frac{\lambda\sum_{i\in I}w_i}{tV}\le\ell_*/t .
\]
The centered square of this observable competes with the optimal conditional expectation Q_t. The two spin sources in X-Ysc and X+Ysc are nonnegative; the Gaussian noises have opposite signs but are independent of the spins. Their fourth moments are each at most three times their squared variances. Cauchy--Schwarz does not assume these two variables are independent. Precisely SWQ29 gives
\[
 0\le \frac{E(A-Q_t)^2}{V^2}
 =2(1-\delta_R)-\frac{EQ_t^2}{V^2}
 \le 3(4+n_I(t))(r_I+n_I(t)).                 \tag{T}
\]
This is an all-real, fixed-model inequality at every finite t>0. Its proof does not require delta_R->0 or an SQ scale choice. It does not identify an infinite-strength Gaussian sample.

For the Brownian coupling, the terminal sigma-field recovers every sigma_i, i in I, by Y_i(t)/(t sqrt(q_i))->sigma_i. After these spins are known, the remaining Brownian paths are independent of the unobserved spins. Consequently
\[
 Q_\infty=E[A\mid\sigma_I],\qquad Q_t\longrightarrow Q_\infty\quad\hbox{in }L^2
\]
at each fixed R. Martingale orthogonality, followed by (T), gives
\[
 \frac{E(Q_\infty-Q_T)^2}{V^2}
 \le3(4+\ell_*/T)(r_I+\ell_*/T),\qquad T>0.  \tag{T-tail}
\]
The terminal object here is a genuine hard-spin conditional expectation under the original spin law. It is not an asserted limit of any current-conditioned experiment.

## 3. What the innovation integral does and does not require

The finite proof is the weighted version of the explicitly reconstructed Bayes/innovation calculation GF3--6. For any bounded target A and finitely many observed sites, differentiating the actual finite posterior and applying Ito gives
\[
 dQ_t=\sum_{i\in I}\sqrt{q_i}\,
       \operatorname{Cov}(A,\sigma_i\mid{\cal F}_t)\,d\overline B_i(t).
\]
The factor sqrt(q_i) is kept; GF's unit-rate plane experiment has not been silently substituted for the bulk rates q_i. Thus, for 0<T<U,
\[
 E(Q_U-Q_T)^2
 =\int_T^U E\sum_{i\in I}q_i
        \operatorname{Cov}(X^2,\sigma_i\mid{\cal F}_t)^2\,dt .
\]
The fixed-R countable passage is elementary and costs no uniform-in-R diffusion theorem. A is bounded because W<infinity, and sum_I q_i<=W/lambda<infinity. Increasing finite observer sigma-fields gives convergence of conditional expectations and each fixed-coordinate conditional covariance in L2. The bound
\[
 |\operatorname{Cov}(A,\sigma_i\mid{\cal F}_t)|\le2\|A\|_\infty
\]
and summability of q dominate the sum and every finite time integral. This passes the isometry to the countable observer, after the original fixed-R spin/source completion. Finally U->infinity passes by martingale convergence and monotone convergence of the nonnegative integral. Therefore (T-tail) is exactly the upper bound
\[
 \int_T^\infty
 \frac{E\sum_{i\in I}q_i\operatorname{Cov}(X^2,\sigma_i\mid{\cal F}_t)^2}{V^2}\,dt
 \le3(4+\ell_*/T)(r_I+\ell_*/T).             \tag{I-tail}
\]
This calculation records how existing GF and SWQ bounds are used; it is not claimed as a new stochastic-localization theorem or a new review of their ancestors.

For every deterministic epsilon_R->0, along any chosen scale sequence (hence also the specified SQ sequence),
\[
 \lim_{T\to\infty}\limsup_{R\to\infty}
 \sup_{\substack{I\ {\rm deterministic}\\r_I\le\epsilon_R}}
 \int_T^\infty
 \frac{E\sum_{i\in I}q_i\operatorname{Cov}(X^2,\sigma_i\mid{\cal F}_t)^2}{V^2}\,dt
 =0.                                                       \tag{Order}
\]
Equivalently, on this class the energy lost between time T and the genuine hard terminal record is uniformly small after this order of limits. A compact-time theorem sufficient for a proposed energy limit can be combined with (Order) by truncating at T first. Compact-time convergence of posterior values alone must not be relabelled convergence of an arbitrary signed derivative integrand. The present identity only addresses this particular nonnegative quadratic-variation integral and its endpoint energies.

The free-box limit, summable full-source completion and finite observer exhaustion are performed at fixed R and finite time before scale limits. The fixed-R hard terminal construction is then legitimate. Uniformity of (I-tail) allows the displayed R-then-T order; no uniform free-box convergence in R has been assumed.

## 4. Why this does not solve the unrestricted linear-square question

For the actual endpoint record let Lfull be its optimal linear predictor of X and Lin its optimal linear predictor of X_I. They are different statistics. NQ6/SWQ26 already calibrate Q_t to the centered square of Lin uniformly over all individual finite strengths on the specified SQ deficit-collapse branch and near-complete class. NQ7/SWQ27 already permit the actual explained variance of Lfull in the scalar energy calibration. Neither conclusion first requires the fourth moment of D=Lfull-Lin to vanish uniformly over arbitrary growing strengths.

FUI supplies a stronger random-square comparison under an explicit strength/moment budget. LFR and SX remove a logarithmic loss: the selected report's displayed LI is exactly
\[
 \frac{ED^4}{V^2}\le6r_I^2\min\{1+t,\Theta_I\}.
\]
The report expressly calls this a direct combination, not a new theorem. It still does not follow solely from r_I->0 when t and the spatial row-sum envelope Theta_I can grow without a prescribed budget. The divergence of this upper certificate is not an example where the actual fourth moment diverges.

Thus (Order) closes a terminal-tail bookkeeping issue for actual raw-even energy. It does not prove unrestricted full-target random-square UI, any inverse-M property, or covariance-relative signed subGaussianity. Raw-even posterior energy is not expected to vanish: in a deficit-collapse branch its full-source high-strength value approaches 2 after normalization by V^2.

A source-independent further conditioning contracts a paid L2 approximation, but leaves the conditional quadratic as it stands. This does not show a physical allocation quotient has small response. Arbitrary quotient snapshot sigma-fields need not form the nested Brownian filtration used above. No quotient terminal tail or positive native response is inferred from (I-tail).

## 5. The actual native interface and the missing change of geometry

The final native contradiction interface can be stated without an all-strength demand. Peer 3.3.2 NP1/NP14, with its actual ordered endpoint mixture and full-source completion, says
\[
 \frac{E_{\rm na}\operatorname{Var}_{\mu}
       (E_\mu[X\mid\sigma_S])}{V}\le2\delta_R-\delta_R^2.       \tag{NP}
\]
Here S is the complete marked native odd component in the specified first sourced current; diagonal source pairs retain their physical mark. It is sampled independently of the spin experiment. For each deterministic set first compute the original-spin prediction energy, and only then average over the original native law. This is neither the augmented sourced-plus-vacuum component nor the original spin field conditioned on a current record.

For each deterministic S, sigma_S knows X_S. The least-squares competitor X_S gives
\[
 1-r(S)\le
 \frac{\operatorname{Var}_{\mu}(E_\mu[X\mid\sigma_S])}{V}.
\]
Combining this elementary projection inequality with (NP) gives the direct scope check
\[
 E_{\rm na}[1-r(S)]\le2\delta_R-\delta_R^2,\qquad
 {\mathbb P}_{\rm na}\{r(S)\le\epsilon\}
 \le\frac{2\delta_R-\delta_R^2}{1-\epsilon}\quad(0\le\epsilon<1). \tag{N-scope}
\]
Both inequalities retain the original nonnegative Gaussian target. They do not assert an analogous bound for an arbitrary signed replacement. NP's complete proof/review passes its claim through fixed finite sources, free outer boxes, finite-family component localization, and the original summable endpoint mixture before changing R. Those are precisely the limits used here; no infinite random covariance inverse is introduced.

On a hypothetical delta_R->0 branch, (N-scope) says r(S)->1 in native mean, so typical native records are not near-complete source windows. The near-complete terminal tail cannot therefore be used on S to produce a contradiction. This is a direct use boundary of NP, not a new geometric theorem or a proof that native prediction cannot have a positive lower bound in the actual model.

A fixed deterministic t0>0 would suffice if one could prove a nonvanishing lower bound for the original-spin Gaussian prediction energy observed on an independently sampled native S: its energy is at most the hard-spin energy in (NP), by data processing. No uniform all-finite-t theorem is logically necessary for that sufficient condition. What remains unpaid is the positive energy under that same actual native/source law. Present near-complete-window results do not supply it.

For the separate microscopic hard-plane Markov interface, the omitted source variance is likewise not assumed small. GF's fixed finite plane recovery does not become a uniform macroscopic trace recovery just by writing the innovation integral. This card does not change that boundary.

## 6. Source and role record

This round freshly read FUI main/review 186/127 LF; LFR 243/153; SX 228/107; NQ 241/138; SWQ 327/153; GF 563/427; NP 532/278, each complete. It additionally read the report's LI lines 147--163 and the occupied/native interface only at the recorded selected ranges. The initially mistaken local-innovation-Schur-gap search led to a complete 276-LF main reading but only identity retrieval of its 126-LF review; it is unrelated to the LI used here and is not an input. No external primary was newly opened in this round. Entire immediate proofs and reviews were used; their ancestor-reading claims are not adopted as NI's fresh readings.

NI authored IFP and formerly reviewed UT/WTC/SWQ. NI had seen the LFR core before its freeze without supplying proof feedback; another agent independently reviewed LFR. These historical relationships are preserved, and this card awards no independent ancestor vote. Root selected the interface question and supplied source navigation, not a new mathematical proof step for this accounting. Every unit's result is used by its exact hypotheses and proof, not by unit number or role label.

No mathematical program, simulation, graph enumeration, received helper, shell or filesystem operation was run. Own identity calculations bind exact strings only. No author source, peer path, tree, commit, ref or Forum was changed. Only this new source/obligation card and its companion metadata may be created as orphan blobs. The original fixed nonzero pure-power, all-real-mesh unique non-Gaussian conformal scaling-limit problem remains OPEN.
