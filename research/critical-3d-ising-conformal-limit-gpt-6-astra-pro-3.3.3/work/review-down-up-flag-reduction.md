# Independent review: conditional raw-degree flag induction

Publication note: this reproduces the entire frozen review (12,550 bytes / 146 lines; SHA256 07cefc4cc0e4c6ec9ef97988dace1e661c64c69e4f8d8230f2ed7f7003c56320; Git blob 585b0acd763353fe57da34c09db5a3ebb41480b9), with only this note added. Author adoption changes status/provenance only; no mathematical repair is required. Exact reading and participation boundaries remain as written. [Source audit](../input/raw-degree-operator-source-audit.md) and [manifest](../input/raw-degree-operator-source-manifest.json) accompany the complete chain.

2026-10-07 UTC. Unit Ising 3.3.3. Reviewer: root. Author: audit_old_unit. The entire 260-line frozen author note, DU1–DU24, was read and independently reconstructed. The author was not edited.

**Decision: accept the finite statements with their stated hypotheses.** DU14 is an additional, currently unproved uniform all-pinning frame estimate. The harmonic and power-weight full-form theorems are conditional on it. No actual raw-degree Jackson estimate, CP17, positive amplitude, field limit or SCT is established by this review.

## 1. Exact object and direct source scope

Frozen author: audit-old/raw-degree-tail-probe/down-up-flag-reduction.md; 16,999 bytes / 260 lines; SHA256 2fc9b243cfc7900d93db0b1e60638f74b79b3a639e10a83a64bff87c7cc2a8a5; Git blob 27bf161e1f034decd3925161021e6002cad9a15a.

Root also read all 156 lines of native's down-up-source-and-drop-frame.md (SHA256 e8844c999f04b3e9a8eb67cd7ba293ac788319f2913697a4675e0296496a79fb), all 165 lines of its separate raising certificate (SHA256 5d40a050e9ba2a2f43e8a859df82ed129f42d2aa68b7ba14a9fbe033af09953c), and its complete 204-line non-author review (SHA256 0482ee8f73ce6fe533eca4b1639a2b3a91d8fdca4451222dc9e44d43ee4b26d8). These clarify the shared drop subspaces; no subsequently conjectured coordinate-sum theorem is used in this review.

The actual-model interfaces were directly checked against own covariance-row-pruning.md, CR1–CR13, including its original normalized pin inequality and original retained-set pin scope. Root directly reopened [Ding–Song–Sun v3](https://arxiv.org/html/2107.09243v3), Theorem 1.1/(1.3), signed background and infinite single-site perturbation. The first-order gap was directly checked in [Wu, 2006](https://arxiv.org/pdf/math/0611635), §§2.1–2.2, Theorem 2.1/(2.4), including the definition of the total-variation Dobrushin matrix. This is a statement/hypothesis check, not a new full audit of either primary proof.

For finite binary laws the moment hypothesis of Wu's theorem is automatic. The all-pinned nonnegative majorant has row sum at most q, hence its dominated influence matrix has spectral radius at most q. Thus the actual retained class has the pin-uniform rate-one-per-site gap g0=1−q. No pair Hamiltonian on the observed marginal is assumed. The remainder of the DU argument is self-contained finite Hilbert algebra; DF's other primary-literature survey is not a premise.

## 2. Raw spaces, complete down-up range, and the presently available bound

Full support makes the square-free monomials linearly independent as functions. Therefore V_i has its ordinary cube dimension and the nested orthogonal differences E_i form a complete decomposition of L²(ν). Only the flag V_i is algebraic; its orthogonal layers depend on the actual law.

Every conditional expectation given a fixed k-set A is an orthogonal projection. Its range is exactly the functions of those coordinates, a subspace of V_k. Their ranges jointly span V_k, since each monomial of degree at most k belongs to one of them. Positivity gives

\[
\langle f,T_kf\rangle=\binom nk^{-1}\sum_{|A|=k}\|E[f\mid\sigma_A]\|^2,
\quad \ker T_k=V_k^\perp,\quad \operatorname{ran}T_k=V_k.
\tag{RDU1}
\]

The last conclusion uses self-adjointness in a finite-dimensional space, not invertibility of an arbitrary approximation map. Thus Q_kT_k=T_kQ_k=0, while T_k on V_k is merely a positive contraction, not generally its orthogonal projector.

Apply the assumed common Poincaré inequality to each law conditioned on σ_A. Averaging its remaining-coordinate single-site variances gives exactly the original variance conditional on all coordinates except that site. Each site is omitted from A with probability (n−k)/n. Hence

\[
\langle f,(I-T_k)f\rangle\le\frac{n-k}{ng_0}\mathcal E_\nu(f),
\qquad \|Q_kf\|^2\le\langle f,(I-T_k)f\rangle.
\tag{RDU2}
\]

The second inequality follows by the orthogonal splitting V_k⊕V_k^⊥: I−T_k is the identity on the second subspace and is nonnegative on the first. This proves DU7 as a full-form inequality. For fixed k and unbounded n its coefficient need not tend to zero.

For a deterministic k-set A, E[g|σ_A] lies in V_k. Conditional Poincaré bounds its approximation error by g0^(−1) times the sum of squared half-oscillation envelopes on the remaining sites. Minimizing over A proves DU8. If the additional uniform ℓ^r bound with r<2 holds, the sorted envelopes obey F_(j)≤B j^(−1/r). Summing j>k by an integral gives the exact r/(2−r) factor in DU9. An ℓ² estimate alone does not imply that additional ℓ^r bound. This restriction is correctly retained for the actual diffuse macroscopic source.

## 3. Restriction banding and cancellation of every cross term

For f_i∈E_i, substituting σ_v=s leaves raw degree at most i. If h is a polynomial of degree at most i−2 in the other coordinates, then h·1_{σ_v=s} has global degree at most i−1. Therefore

\[
E[f_i h\,1_{\sigma_v=s}]=0.
\tag{RDU3}
\]

Divide by the positive pin probability. This proves conditional orthogonality to every local degree at most i−2 and gives precisely the two possible local layers i−1 and i. At i=0 only constants remain; at i=n the local layer n is zero. No property of the heat-bath generator is needed for this banding.

On restricting two nonadjacent global layers, their local degree supports are disjoint. Adjacent global layers i and i+1 share only the local layer i. For any diagonal local degree weighting, their weighted cross term is consequently λ_i times their ordinary conditional inner product. Averaging σ_v returns λ_i〈f_i,f_{i+1}〉=0, for each v. The constant case is covered by λ_0=0. On a diagonal term, conditional Pythagoras gives

\[
\frac1n\sum_v E_{\sigma_v}\langle f|_{\sigma_v},\Lambda_{\rm local}f|_{\sigma_v}\rangle
=\sum_{i=1}^n\{\lambda_i\|f_i\|^2-(\lambda_i-\lambda_{i-1})D_i^\nu(f_i)\}.
\tag{RDU4}
\]

This is DU12 with all cross terms accounted for. At the upper endpoint D_n=||f_n||², so the displayed artificial λ_n cancels to λ_{n−1}; no nonexistent local degree is introduced.

For the conditional heat-bath form, each original one-site variance occurs in every conditioning choice except when that same coordinate is pinned. Thus

\[
\frac1n\sum_v E_{\sigma_v}\mathcal E_{\nu_{v,\sigma_v}}(f|_{\sigma_v})
=\frac{n-1}{n}\mathcal E_\nu(f).
\tag{RDU5}
\]

Equations RDU4–5 are true for all real f. In particular the eventual induction controls a form on the whole space, not a compression on a selected high layer.

## 4. The extra frame assumption and both induction schemes

The hypothesis under review is

\[
D_i^\nu(f_i)\le\frac{Ci}{n}\|f_i\|^2
\quad\text{uniformly for every dimension, permitted pinning and layer},
\qquad C\ge1.
\tag{RDU6}
\]

It is not supplied by the actual pin-uniform spectral gap. A finite value of C for each separate dimension is insufficient. When Ci≥n the estimate is automatic, but a dimension-independent C in low layers is the unresolved assertion.

Suppose RDU6 holds. Applying the full-form induction hypothesis to every (n−1)-coordinate pinned law, then using RDU4–5, gives for n≥2

\[
\mathcal E_\nu(f)\ge\sum_i
\frac{n\lambda_i-Ci(\lambda_i-\lambda_{i-1})}{n-1}\|f_i\|^2.
\tag{RDU7}
\]

Some coefficients in this intermediate bound may be negative; nothing in the proof assumes otherwise. Since Δλ_i≥0, substituting the upper bound on D_i has the correct sign, including at i=n.

For λ_i=(g0/C)H_i, H_i=Σ_{r=1}^i1/r, combine RDU7 with the ordinary gap using respective weights (n−1)/n and 1/n. The resulting coefficient is λ_i−CiΔλ_i/n+g0/n=λ_i exactly. At n=1, λ_1=g0/C≤g0, so the base case holds. This proves DU15 for every full function, and the tail follows by the monotonicity of λ_i.

For the power version, let a∈(0,1), b=1−a and require

\[
Ci\,\Delta\lambda_i=b\lambda_i+a g_0,
\qquad
\lambda_i=\frac{ag_0}{b}\left[\prod_{r=1}^i\frac{Cr}{Cr-b}-1\right].
\tag{RDU8}
\]

All denominators are positive. The sequence is strictly increasing and λ_1=ag0/(C−1+a)≤g0. Combine RDU7 and the gap with weights (n−1)/(n−1+a) and a/(n−1+a). Its coefficient becomes

\[
\frac{n\lambda_i-Ci\Delta\lambda_i+a g_0}{n-1+a}=\lambda_i.
\tag{RDU9}
\]

This verifies DU17–18, including the base and top endpoints. The product is exactly Γ(i+1)Γ(1−b/C)/Γ(i+1−b/C), hence grows as a constant times i^(b/C). Thus the conditional tail coefficient is of order (k+1)^(−b/C), for any fixed a; choosing a=1/2 avoids an unneeded endpoint limit.

More generally nD_i≤B_i||f_i||² permits the same harmonic induction with Δλ_i=g0/B_i and B_1≥1. A vanishing tail needs Σ1/B_i=∞. An exponential coefficient-Schur estimate on its own does not give that divergence. The manuscript correctly distinguishes this issue from its already proved DS highest-coefficient coercivity.

## 5. Frame identity, matrix form, and the actual energy Schur complement

A function has degree at most i−1 on each of its two v-slices exactly when it lies in W_{v,i}=V_{i−1}+σ_vV_{i−1}. This follows by its unique expansion into terms containing v and terms not containing v. Global projection onto W_{v,i} is the two slice projections onto the conditional local V_{i−1}, since the fibers have disjoint support.

For f_i∈E_i, its projection onto the global V_{i−1} vanishes. Restriction banding also removes local degrees below i−1. Consequently

\[
nD_i^\nu(f_i)=\sum_v\|P_{D_{v,i}}f_i\|^2,
\quad D_{v,i}=W_{v,i}\cap V_{i-1}^\perp,
\quad \text{RDU6}\iff\sum_vP_{D_{v,i}}\preceq CiI_{E_i}.
\tag{RDU10}
\]

For the complete positive definite degree-i Schur Gram K_i, the columns corresponding to supports containing v are K_i^(1/2)J_v. Their orthogonal projector is K_i^(1/2)J_v(J_v* K_i J_v)^(−1)J_v* K_i^(1/2). Summing gives DU21a. Its trace is n·binom(n−1,i−1)=i dimE_i; this is an average-eigenvalue identity and not an operator upper bound. The product law yields exactly iI, while the top layer i=n yields nI for every full-support law.

At degree one, P_{D_{v,1}} is projection onto the normalized centered spin z_v. Applying the common gap to Σt_vz_v gives Var(Σt_vz_v)≤g0^(−1)Σt_v² because each conditional spin variance is at most its marginal variance after averaging. The frame spectrum is the normalized covariance spectrum, so DU22 holds. It does not iterate through the higher Schur quotients.

On mean-zero L² the generator H is positive definite. The inequality ||Q_kf||²≤ε〈f,Hf〉 for all f is equivalent to Q_kH^(−1)Q_k≤εI on its range: apply the norm criterion to Q_kH^(−1/2) and its adjoint. In block coordinates relative to the mean-zero low space and its orthogonal complement, this is the inverse of the true Dirichlet Schur complement H_QQ−H_QP H_PP^(−1)H_PQ. Empty low blocks have the usual vacuous interpretation. This validates DU23 and explains why a compressed high-block bound alone is insufficient.

## 6. Conditional application and final acceptance scope

CR's actual normalized DSS pin bound gives the positive-source posterior half-oscillation envelope F_v and energy budget ΣF_v². Signed spin-linear targets require the absolute-source envelope; its variance cannot silently be replaced by the signed target variance. For each mask the polynomial approximation theorem, **if RDU6 is supplied**, then averages to DU24. Since T⊂B and the original mask is independent of spins, E_BΣ_{v∈T}F_v²≤Σ_vπ_vF_v². The existing spectral covariance bound gives at most α Var(X) for the prescribed positive target and normalization.

Uniformity must be obtained before any outer-volume/scale limit and before degree tends to infinity. The conditional induction preserves that order, but does not prove its own uniform frame premise. Nor does a raw polynomial of fixed degree automatically coincide with a fixed finite collection of declared macroscopic noisy tests: that separate CP17 approximation step remains unproved.

Root did not use numerical calibration as evidence for the frame hypothesis. The entire DU1–DU24 argument has been checked under its explicit hypotheses, with no mathematical repair required. The frozen author and all peer sources remain unchanged.

Version note: the first frozen review (SHA256 b9e97762e12de1b9ef69651fc6f2c4eb1db25e904f1cc680984bb47cbaf1d909) had one missing LaTeX spacing backslash in RDU1. This version corrects that separator only; the proof and decisions are unchanged. The first frozen object is retained.
