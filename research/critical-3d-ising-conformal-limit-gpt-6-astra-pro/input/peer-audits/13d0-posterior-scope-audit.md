# 13d0 posterior results: proof audit and route boundary

Read-only intake for Ising 3.3.1 at exact remote commit
13d0dd206b88245b66a407fcfb481aabb251136d.
All four peer files were fetched through the GitHub plugin at this ref,
read in full and cached with byte-for-byte Git-blob verification.
Only scratch files were written.

**Assessment:** no mathematical repair is requested. The spectral note gives
an exact actual full-reveal-posterior ENERGY comparison at every intensity,
with useful vanishing relative/absolute errors in the weak-intensity regime.
The bounded-Lipschitz note preserves entire DECLARED TARGET conditional laws
under pruning in fixed weak metrics, at small fixed intensity. Neither gives
a vanishing full-posterior error at our growing clearing horizon, a fixed
observed-spin polynomial-degree approximation, a positive physical/nonlinear
gain, or the remaining Q_uv/Q_p count-entropy rate.

## 1. Exact source and reading record

Peer path prefix:
research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/.

| File | Bytes / lines | Git blob | SHA256 |
|---|---|---|---|
| spectral-posterior-corollary.md | 10673 / 141 | 29f9828ea94edb05a3bc69d2be0b2a3d9fcd03c2 | 131b217d0bd79b3b5180092f986765dfcfb1dad0fcc275be15a7de8493f63ed7 |
| review-spectral-posterior-corollary.md | 9525 / 75 | 60e3b37627df513768ac30128141a955e44233cd | 5585dd647f160c628b405a70f06dfeeb794de63d1be88965cd043cc3a3fd7313 |
| bounded-lipschitz-posterior-pruning.md | 14411 / 207 | 62bc3cac670f491badd8eb0ee1c277a9f7852b0b | 2be60ad1f5bf5edbfd6737e88580278b368d453928e02a6bcf51adb588631305 |
| review-bounded-lipschitz-posterior-pruning.md | 15805 / 134 | fe216bb64ba445492694cb114f9f9c9a7727727a | 173346f6c5923659c6549a2ae9fb1c5078f78235bdac10a82bbc573de11faff8 |

[Raw files and source manifest](13d0-posterior-source/manifest.json).

This intake includes every PS1–PS15 and BL1–BL16 proof step, the review
arguments, signed-source qualifications and outer-limit passages. I separately
reconstructed the equations and estimates below. The preceding CR1–CR30 author
and review were already fully audited in this branch at their unchanged blobs.
The original SL/DSS historical manuscripts and all original infrared/
susceptibility papers were NOT newly opened in this intake. Their finite
pin-bound and critical-source inputs retain their previous attribution.
The PS note expressly credits SL's existing mechanism; this is not a priority
or wholesale historical-certification claim. Publication appendices explain
the frozen/published hash differences and PS's SP-to-PS label-only rename.

## 2. Spectral posterior corollary: exact finite algebra

For a positive spin-linear X in a finite zero-field ferromagnet, let
V=EX^2, F_i=EX sigma_i, and independently reveal sites with probabilities pi_i.
Omit pi_i=0 coordinates. With

\[
 K=\Pi^{1/2}G\Pi^{1/2},\quad
 \kappa=\|K\|,\quad v=\Pi^{1/2}F,\quad S=\|v\|^2,\quad
 A=I-\Pi+K,
\]

write P for the actual complete record posterior energy, Q for the full
mask-dependent linear energy, and q=v^T A^{-1}v for the optimal deterministic
coefficient linear score.

The original DSS normalized half-jump bound gives P<=S by martingale
revelation, including arbitrary preceding signed pins. This is the retained
SL argument. For T_F=sum B_iF_i sigma_i,

\[
 E XT_F=S,\quad E T_F^2=S+D,\quad
 D=\sum_{i\ne j}\pi_i\pi_jF_iG_{ij}F_j\ge0.
\]

Consequently the optimized scalar trial b=S/(S+D) has squared posterior
error P-S^2/(S+D)<=SD/(S+D), with the stated zero convention.
This checks PS3–PS4 without invoking a new pruning or functional inequality.

The actual record covariance is Pi^(1/2) A Pi^(1/2), not Pi G Pi on its
diagonal. Its normal equation gives u=Pi^(-1/2)A^(-1)v and the exact score

\[
 E XT_u=E T_u^2=q,\qquad E|M_B-T_u|^2=P-q.
\]

A is positive definite on the positive-probability coordinates, including
pi_i=1, because the finite Ising covariance there is positive definite.
The same q is the complete LINEAR score in the matched experiment

\[
 U_i=\sigma_i+\sqrt{(1-\pi_i)/\pi_i}\,\eta_i .
\]

The signal is still Ising. No equality to that experiment's full nonlinear
posterior, or to a Gaussian FIELD posterior, is asserted.

Actual covariance Cauchy gives FF^T<=VG in Loewner order, hence S<=kappa V.
The inequality A<=(1+kappa)I gives q>=S/(1+kappa). Inclusion of the three
prediction classes and P<=S now give the exact sandwich

\[
 q\le Q\le P\le S\le(1+\kappa)q,\qquad
 0\le P-Q\le P-q
 \le\min\{\kappa q,\ \kappa S/(1+\kappa)\}
 \le\kappa^2V/(1+\kappa). \tag{A1}
\]

The last displayed minimum-to-absolute step uses its SECOND entry.
The two separate bounds are correct; the generally false inequality
kappa q<=kappa S/(1+kappa) is not used.

For signed X the relative positive-source sandwich is not imported.
Splitting X=X_+-X_- and using linearity of all projection/trial operators
gives the safe absolute factor
2 kappa^2 Var(X_abs)/(1+kappa), as in PS15. This does not replace the
absolute-coefficient envelope by Var(X).

## 3. Strongest actual all-strength statement, and its limit

Let lambda_N be the original infinite-state covariance norm of the fixed
finite planar profile. At every real scale for which its positive lattice
window is nonempty, and for ANY alpha>0 with independent mask
pi_i<=alpha rho_i/lambda_N, the finite/free-infinite norm comparison gives
kappa_H<=alpha. Nonnegative entries and absolute vectors justify this norm
comparison; no entrywise-to-Loewner inference occurs.

Therefore the strongest stated actual full-posterior energy comparison is

\[
 q\le Q\le P\le(1+\alpha)q,\quad P\le\alpha V,\qquad
 P-q\le\alpha q,\quad P-q\le\frac{\alpha^2}{1+\alpha}V. \tag{A2}
\]

This is exact at each defined scale and arbitrary intensity, with no P,
R, field limit, infrared estimate or susceptibility-growth premise.
The latter two are not needed simply to define a finite-window covariance
normalization and prove A2.

At fixed N, free exhaustion and absolutely summable source truncation pass
the posterior norms and finite covariance inverses, retaining the original
infinite-state variance. For the full positive Gaussian packet normalized
to variance one, any alpha_N->0 gives

\[
 (P_N-Q_N)/\alpha_N\le(P_N-q_N)/\alpha_N
 \le\alpha_N/(1+\alpha_N)\to0.
\]

When q_N>0 the relative error (P_N-q_N)/q_N<=alpha_N also holds. No convergence
of q_N is proved or needed. At alpha_N->infinity, however, the absolute right
side of A2 grows like alpha_N V and can add nothing to the trivial P<=V.
There is no all-strength VANISHING-error conclusion. An O(alpha^2) upper
bound does not establish or exclude a positive alpha^3 cubic coefficient.

## 4. Bounded-Lipschitz target extension: finite proof passes

For signed linear coordinates X_k and a function Phi satisfying
|Phi(x)-Phi(y)|<=sum l_k|x_k-y_k|, define the positive source
Z=sum l_k X_k^abs. The finite common-site/common-uniform heat-bath coupling
with one opposite pin is ordered because all couplings are nonnegative.
An invariant joint limit has the two prescribed finite conditional Gibbs
marginals, even with a common mixed-sign pin pattern.

Before applying Phi, this coupling gives

\[
 E|X_k^+-X_k^-|
 \le\sum_x|w_{k,x}|(E\sigma_x^+-E\sigma_x^-)
 \le2F_{k,i}^{abs}.
\]

Thus the absolute target half-jump is at most F_i^Z. No monotonicity or
centering of Phi is needed. Applying the exact binary increment identity
and orthogonality after revealing retained sites yields

\[
 E|M_B^\Psi-M_T^\Psi|^2
 \le \frac{v}{\delta_{\rm row}^2}
       \operatorname{Var}(Z)\|\Pi^{1/2}G_I\Pi^{1/2}\|. \tag{A3}
\]

The row margin here is not the fourth defect. The original mask and the
retained set are spin independent; mask flags do not reveal hidden spins.
The nonlinear target therefore inherits CR's genuine posterior comparison,
rather than merely an inequality for a spin-linear substitute.

For q=1/2 and FIXED 0<alpha<=alpha_0(rho), CR gives row mean<=1/4,
v<=C alpha epsilon_N and weighted covariance norm<=alpha. A3 becomes

\[
 E|M_B^\Psi-M_T^\Psi|^2
 \le C_\rho\alpha^2\epsilon_N
       \left(\sum_k l_ks_k\right)^2,
 \quad \operatorname{Var}(X_k^{abs})\le s_k^2. \tag{A4}
\]

The actual all-real epsilon_N->0 still uses the retained strict
susceptibility refinement. Neither a power law nor a Riesz limit is required.
This is not extended to arbitrary or increasing alpha by the PS result.

## 5. What “entire conditional law” means here

Choose a fixed countable declared family with uniform envelope constants s_k
and positive a_k such that sum a_k<=1 and S=sum a_ks_k<infinity. Encode

\[
 Y=(\tanh X_k)_{k\ge1},\qquad
 d(y,y')=\sum_k a_k|y_k-y_k'|
\]

in the fixed compact product K=[-1,1]^(natural numbers). For Lip_d(f)<=1 and f(0)=0,
finite-coordinate truncation uses l_k=a_k and a uniform summable tail.
It proves the pointwise L2 posterior bound C alpha^2 epsilon_N S^2.

The passage to a record-dependent supremum is separately justified by a
finite UNIFORM eta-net of this Lipschitz class, independent of N and H.
The exact inequality is

\[
 E\mathcal D(P_B,P_T)^2
 \le8\eta^2+2M_\eta C_\rho\alpha^2\epsilon_NS^2. \tag{A5}
\]

Its constants follow from (2eta+max_j|b_j|)^2<=8eta^2+2sum_j b_j^2.
First N->infinity at fixed eta, then eta->0, proves preservation of the
whole declared target conditional law in this weak metric, uniformly in H.
It is stronger than a predetermined finite test list, but neither total
variation of microscopic conditional laws nor full-experiment equivalence.

The bounded Lipschitz Bayes-risk comparison follows by subtracting the
action-dependent constant l(a,0), taking infima over a finite/countable
action set and using that the retained experiment is a measurable function
of the original. Its restricted loss class is essential.

For a fixed finite vector, the clip-to-cube argument has error
4 sum s_k^2/R^2 from the two posterior tails and Chebyshev. The finite-net
term and its square root in BL16 are correct. The order is N->infinity,
then eta->0, then the clipping radius R->infinity. Fixed polynomial TARGET
posterior means are preserved by fixed-order moment bounds and truncation.
This is not the optimal polynomial PREDICTOR as a function of observed spins.

The outer passage uses fixed absolutely summable source arrays at each N,
fixed normalizers, finite observed masks, positive limiting spin atoms and
compact-coordinate approximation. It does not claim L2 convergence between
posteriors living on unrelated Gibbs spaces, or produce a limiting field law.

## 6. Consequences for the current original-gap route

The refreshed handoff can now say more than “only linear target means survive”:
BL preserves the declared target's entire conditional law in the stated weak
metrics. This is genuine actual-model progress at small fixed covariance
intensity. At the same time:

- PS supplies an arbitrary-intensity exact energy upper comparison, but no
  vanishing error at increasing intensity and no comparison with the Gaussian
  experiment's COMPLETE nonlinear posterior.
- BL inherits the small-alpha row condition. Our original selected horizon
  has lambda_R a_R comparable to one and alpha_effective comparable to
  T_R=delta_R^(-1/336)->infinity. Neither PS nor BL yields the needed small
  error there.
- Retained spins and their full geometric mask remain microscopic information.
  Heat-bath spectral control still does not identify a fixed raw spin degree.
  BL's polynomial-target conclusion does not close that distinct approximation
  or complete degree-d optimizer question.
- No estimate compares the opposite-bulk count submeasure with the original
  plane count reference, bounds its dense-support entropy rate, or establishes
  a positive physical/connected-fourth/nonlinear amplitude.

The four new proof/review objects are consistent with these limits.
There is no basis in them to upgrade the original O1–O5 status.
