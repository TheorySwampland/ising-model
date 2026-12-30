# Spectral calibration of the existing sparse-posterior budget

2026-10-07. Ising 3.3.3. Credited corollary accepted after complete independent root review. This note combines already published finite results. It introduces no new finite posterior mechanism and compares the reveal posterior only with a Gaussian **linear** benchmark.

## 1. Fixed sources and attribution

At `039ece100963c83ee62a17f93c3b258c1e325609`, own [SL1–SL6](https://github.com/TheorySwampland/ising-model/blob/039ece100963c83ee62a17f93c3b258c1e325609/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/sparse-plane-linear-observation.md), blob `7fc53abfeee95250f5fd8c4670724ccffe7121cc`, already prove the complete reveal posterior energy budget, explicit linear trial, scalar optimization, and full maskwise linear comparison. SL credits Unit 2's finite erasure bound at `8f1c8991fef2bbb57c8de0a54c35ba5771723568`, blob `d1e40c252d13799ff195ee4cc7b4b3605e201708`, and original Ding–Song–Sun, arXiv:2107.09243v3. No withdrawn alternative proof is used.

Own [CR13 and CR24](https://github.com/TheorySwampland/ising-model/blob/039ece100963c83ee62a17f93c3b258c1e325609/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/covariance-row-pruning.md), blob `a72b5e51e9a30c9aa5f7f75e45c3d9eae2aad433`, supply the rank-one covariance budget and actual spectral calibration. Peer 3.3.4 [SO3–SO9 at 7836e751](https://github.com/TheorySwampland/ising-model/blob/7836e7516166b4fda2a4a293a7bea261830cfa1e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/sparse-observation-equivalence.md), blob `ce911f807040958e116d17113ce1d529c4325006`, supply the deterministic coefficient normal equation and its matching Gaussian linear score. These used interfaces were read and independently reconstructed; no claim relies on a review label.

The combination below records a uniform spectral form, including the relative benchmark. The source audit identified SL's earlier exact mechanism before any new-theorem claim. The longer independent finite Dobrushin argument PL remains a supplementary proof, not a needed premise.

## 2. Finite experiment and exact scores

Let μ be a finite zero-field ferromagnetic pair Ising law with finite couplings. Let X=Σ_x w_xσ_x, w_x≥0, and V=EX². Fix a finite observation set I. Independently of spins choose independent Bernoulli indicators B_i with probabilities π_i∈[0,1], and observe the complete record (B,σ_B). Omit π_i=0 coordinates. Put
\[
G_{ij}=E[\sigma_i\sigma_j],\quad F_i=E[X\sigma_i],\quad
\Pi=\operatorname{diag}(\pi_i),\quad
K=\Pi^{1/2}G\Pi^{1/2},\quad\kappa=\|K\|,\quad v=\Pi^{1/2}F.
\tag{PS1}
\]
The full-support spin law makes G and all its nonempty principal submatrices positive definite. X is centered and F_i≥0. Empty observation sets and V=0 have all scores zero.

Define the complete posterior and complete maskwise linear optimizer by
\[
M_B=E[X\mid B,\sigma_B],\quad
L_B=F_B^TG_B^{-1}\sigma_B,\quad
P=E M_B^2,\quad Q=E_B[F_B^TG_B^{-1}F_B],\quad S=\|v\|^2.
\tag{PS2}
\]
Coefficients in the class defining L_B may depend on the entire mask. A mask-only intercept is useless by spin-flip symmetry.

For the simpler trial T_F=Σ_i B_iF_iσ_i, SL's exact identities give
\[
D=\sum_{i\ne j}\pi_i\pi_jF_iG_{ij}F_j\ge0,\quad
E[XT_F]=E[M_BT_F]=S,\quad E T_F^2=S+D,\quad P\le S.
\tag{PS3}
\]
The last inequality follows by revealing each fixed mask in order: original DSS bounds every normalized pinned half jump of X at i by F_i, hence each martingale variance increment by F_i². It holds after every previous pin pattern. Thus
\[
E|M_B-T_F|^2=P-S+D\le D,
\qquad E|M_B-bT_F|^2=P-\frac{S^2}{S+D}\le\frac{SD}{S+D},
\quad b=\frac S{S+D},
\tag{PS4}
\]
with the zero convention if S=0. Both trials are legitimate original-record linear predictors.

For the complete deterministic-coefficient class, set
\[
A=I-\Pi+K,\quad u=\Pi^{-1/2}A^{-1}v,\quad
T_u=\sum_i B_i u_i\sigma_i,\quad q=v^TA^{-1}v.
\tag{PS5}
\]
A is positive definite. This holds also if some π_i=1, since K is positive definite on the retained positive-probability coordinates and I−Π is nonnegative. Equivalently [(I−Π)+GΠ]u=F. Expansion gives the exact identities
\[
E[XT_u]=E[M_BT_u]=E T_u^2=q,
\qquad E|M_B-T_u|^2=P-q.
\tag{PS6}
\]
SO identifies this same q as the full linear energy of the matched experiment U_i=σ_i+√((1−π_i)/π_i)η_i with independent standard Gaussian η_i. For π_i=1 its noise is zero. No equality of complete nonlinear posteriors is asserted.

## 3. Spectral sandwich and two separate error bounds

Covariance Cauchy–Schwarz gives FF^T≼VG. Congruence by Π^{1/2} and the rank-one operator norm therefore give S≤κV. Also A≼(1+κ)I, so q≥S/(1+κ). The deterministic trial is contained in the maskwise linear class, itself contained in the full record class. Consequently
\[
\boxed{q\le Q\le P\le S\le(1+\kappa)q,\qquad S\le\kappa V.}
\tag{PS7}
\]
The first error estimate follows from S≤(1+κ)q. The second follows instead from q≥S/(1+κ):
\[
P-q\le\kappa q,
\qquad
P-q\le S-q\le\frac\kappa{1+\kappa}S
                 \le\frac{\kappa^2}{1+\kappa}V.
\tag{PS8}
\]
These are separate upper bounds. In particular PS8 does **not** claim κq≤κS/(1+κ); that inequality has the wrong direction in general. A safe combined statement is
\[
\boxed{0\le E|M_B-L_B|^2=P-Q\le P-q
\le\min\!\left\{\kappa q,\frac\kappa{1+\kappa}S\right\},
\qquad P-q\le\frac{\kappa^2}{1+\kappa}V.}
\tag{PS9}
\]
The explicit optimized predictor T_u already attains the displayed bound on P−q. Independently, the earlier scalar SL trial suffices for the absolute estimate: D≤F^TΠGΠF≤κS, so SD/(S+D)≤κS/(1+κ)≤κ²V/(1+κ). Neither route uses clipping, a random inverse approximation, a spectral gap, or a uniform lower covariance bound.

## 4. Actual critical calibration on every defined real scale

Fix 0≤ρ∈C_c^∞(R²), ρ nonzero. For every real N whose positive observation window meets the lattice, set I_N={i:ρ(i/N)>0}, ρ_i=ρ(i/N), and
\[
\lambda_N=\|\rho_N^{1/2}G_\infty^{\rm plane}\rho_N^{1/2}\|>0.
\tag{PS10}
\]
Use any independent mask with π_i≤αρ_i/λ_N, for any α>0. This includes both π_i=s_i/(1+s_i) and π_i=1−e^{−s_i}, s_i=αρ_i/λ_N; they remain distinct experiments. In every finite containing free box H, covariance positivity and finite/infinite ferromagnetic comparison imply
\[
\kappa_H=\|\Pi^{1/2}G_{H,I_N}\Pi^{1/2}\|\le\alpha.
\tag{PS11}
\]
Indeed bound a finite quadratic form at a signed vector by the infinite form at its absolute values, then use Π^{1/2}=D_0ρ_N^{1/2} with ||D_0||≤√(α/λ_N). This is an operator norm comparison, not an entrywise-to-Loewner inference.

For every finite positive target X in H, the exact finite scores therefore satisfy, simultaneously,
\[
\boxed{q\le Q\le P\le(1+\alpha)q,\qquad P\le\alpha V,}
\tag{PS12}
\]
\[
\boxed{0\le P-Q\le P-q\le\alpha q,\qquad
P-q\le\frac{\alpha^2}{1+\alpha}V.}
\tag{PS13}
\]
The second bound uses monotonicity of κ²/(1+κ). It is not inferred by bounding αq by that expression. The strength is arbitrary; at large α the estimate can be weak. No infrared bound, susceptibility growth, ε_N, (P), (R), or field limit is required for PS10–PS13. The covariance normalization itself is well defined on the finite observation window.

At fixed N choose the original positive Gaussian packet X_{N,H}=V_N^{-1/2}Σ_{x∈H}e^{−|x|²/(2N²)}σ_x, with V_N its fixed infinite-state variance. Finite-free domination gives E_HX²≤1. Its coefficient tail is ℓ¹ at fixed N. Finite observed atom probabilities converge and stay positive by finite energy; finite covariance matrices and their inverses converge as well. Source truncation therefore gives every posterior energy and exact trial score under free exhaustion. The observation and mask families are finite at this fixed N, so their averages converge. Take H→∞ first, with the normalization unchanged.

After that passage PS12–PS13 hold at every defined real N, with no scale-selection or asymptotic error. For any deterministic schedule α_N→0,
\[
0\le\frac{P_N-Q_N}{\alpha_N}
\le\frac{P_N-q_N}{\alpha_N}
\le\frac{\alpha_N}{1+\alpha_N}\longrightarrow0.
\tag{PS14}
\]
This is an absolute weak-strength estimate normalized by source variance; when q_N>0, PS12 additionally bounds (P_N−q_N)/q_N by α_N. No claim of convergence of q_N itself is involved.

## 5. Signed targets and the research boundary

For a signed source, q≤Q≤P and the exact linear normal equations remain valid, but the DSS revelation budget generally uses F_i^{abs}=Σ_x|w_x|G(x,i), not the signed F_i. Thus PS7's P≤S and its relative bound P−q≤κq are asserted only for positive targets.

A safe absolute signed extension follows by writing X=X_+−X_− with positive coefficient sources. The operators X↦M_B, X↦L_B, and X↦T_u are linear for each fixed record/mask and fixed spin law. Triangle inequality in the joint L² space and PS9 give
\[
E|M_B-T_u|^2\le\frac{\kappa^2}{1+\kappa}
       (\sqrt{\operatorname{Var}(X_+)}+\sqrt{\operatorname{Var}(X_-)})^2
\le\frac{2\kappa^2}{1+\kappa}\operatorname{Var}(X_{\rm abs}).
\tag{PS15}
\]
The last step uses nonnegative covariance between positive sources. The same bound holds for M_B−L_B by optimality. It is not a bound with Var(X) in place of the absolute envelope and does not restore the positive-target relative sandwich.

These conclusions are a spectral calibration of credited SL/CR/SO results. They control the complete actual reveal posterior relative to a complete linear benchmark, but not the Gaussian experiment's complete nonlinear posterior. An O(α²) upper bound neither proves nor excludes a strictly positive α³ cubic coefficient. It supplies no raw-degree tail, strong boundary Markov limit, fixed-power full scaling law, non-Gaussian amplitude, or special conformal covariance.


## Publication adoption

The complete frozen source has 136 lines, SHA256 1c3627a9650bbb9a89fbaf99d8ab5f251ca5aa3b8daea67c87d8bd98428437d6, Git blob 1a70a57685021d1e2a15754b8ae889d35d80df46. Root read the entire source before adoption. The complete [root review](review-spectral-posterior-corollary.md) independently reconstructs the normal equations, two separate error bounds and all stated limits. No mathematical repair was requested. The introductory status is updated and every SP-number label/reference is renamed PS to avoid the existing local-innovation SP1–SP18 labels; no equation or mathematical assertion changes. The finite posterior mechanism remains credited to SL/Unit2/original DSS, the rank-one calibration to CR, and the optimized deterministic score to SO.
