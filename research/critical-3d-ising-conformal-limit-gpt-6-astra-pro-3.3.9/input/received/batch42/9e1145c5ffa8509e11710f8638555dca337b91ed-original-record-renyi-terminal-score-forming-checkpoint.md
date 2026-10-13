# Original component-probability cost for positive terminal-score energy: forming checkpoint

2026-10-13 UTC. Sole forming author: /root/source_split_review. This is an unreviewed independent successor to the closed TSD reception; it is not a TSD premise or repair. No future reviewer has been chosen or consulted. Root received only the scope-level progress, not these formulas or proof steps. Only a possible finite estimate is being developed; no critical uniformity is asserted.

## Exact old setting

Use the unchanged finite original sourced-plus-vacuum Q_k, original source/rates and full cap 0<rho<=1. Fix a supported original pair C,D and let Q_C=Q_k(C), Q_D=Q_k(D), both positive. These are probabilities of the full connected-component events, not probabilities of parity projections, endpoints alone, or individual infinite integer-current fibers. Define H=-log(Q_C Q_D)>=0. Keep the old original actual O_t and S=R_C^2 R_D^2, W=M_C+M_D, U=abs(d_C)^2+abs(d_D)^2, V=abs(d_C-d_D)^2, D=norm(Delta_C)_HS^2+norm(Delta_D)_HS^2. No observation law, one-g weight, T0 denominator, or q is changed.

The newly complete personal reads RP266 (9ccc9c) and CCS167 (eee39e) confirm the old a_k(z)=E_Q R_C(z)^2<=1 all-real-field ceiling and covariance cap. The particular per-atom score inequality below is already a consequence of CCS4 and is not claimed as new. Its consequence for time-evolved moments and a positive exponential terminal energy is the candidate increment.

## 1. Already available per-atom score-surprise inequality

Since Q_C R_C(z)^2<=a_k(z)<=1 and Hess log R_C^2>=-2rho I, the nonnegative function f_C=-log(Q_C R_C^2) has Hess f_C<=2rho I. Evaluating its descent bound at z-grad(f_C)/(2rho) gives abs(grad f_C)^2<=4rho f_C. As grad f_C=2d_C, one has abs(d_C)^2<=rho f_C. Equivalently select the atom in CCS4 and optimize its directional parameter. Sum C,D:

U <= rho(H-log S), hence S<=exp(H).

This holds at each actual output and keeps the original component probabilities. Source-free observed blocks remain in the cap and cancel only when genuinely identical in the full and deleted means.

## 2. Candidate original moment estimate

The exact old generator gives

L S^p = S^p[-pW+p(4p-1)U-2p^2 V].

For p>=1/4 put kappa_p=(4p-1)rho. Entropy convexity E[X log X]>=EX log(EX), with X=S^p, gives for m_p(t)=E_actual S_t^p:

m_p' <= [-pW+p kappa_p H]m_p-kappa_p m_p log m_p.

Starting from m_p(0)=1, this yields, for kappa_p>0,

log m_p(t) <= p(1-exp(-kappa_p t))H - p[(1-exp(-kappa_p t))/kappa_p]W.

At p=1/4 take the direct generator inequality or continuous limit m_p<=exp(-ptW). Each fixed finite model has bounded S and score, so differentiation and true martingales are justified without uniform q_Sigma. Every expectation remains the original actual one. This is an explicit finite bound with a fractional inverse component-probability cost, not a uniform theorem on growing graphs.

## 3. Positive terminal-score energy candidate

Choose a parameter 0<delta<=1/4 and 0<=T<=delta/(16rho). Let a(t)=delta/(4rho)+4t. Then rho a(t)<=delta/2, a(t)>=delta/(4rho), and a'=4>=1+10rho a(t). Put Y=S exp(a(t)U).

The exact product rule gives

(partial_t+L)Y/Y = -W+3U-2V+aD-2a sum_E d_E^T K_E d_E-4a d_plus dot v+2a^2 abs(v)^2+a' U.

Here v=Delta_C d_C+Delta_D d_D. Use V<=2U, sum dKd<=rho U, abs(d_plus dot v)<=2rho U, and retain the positive convex term to obtain

(partial_t+L)Y >= Y[aD-W+(a'-1-10rho a)U] >= Y(aD-W).

The difference from TSD is deliberate: this is a lower drift bound for a positive terminal exponential, which bounds its energy through its terminal expectation. It is not an unannounced change of the TSD negative-exponential theorem.

For each fixed time set r(t)=1-rho a(t) in [1-delta/2,1]. The score-surprise inequality gives pointwise Y<=exp(rho a(t)H) S^{r(t)}. Apply the fixed-exponent moment estimate at p=r(t); no differentiation of a variable moment exponent is being taken. With kappa_r<=3rho:

rho a+r(1-exp(-kappa_r t)) = 1-r exp(-kappa_r t) <= delta/2+3delta/16 <= delta.

Also r(1-exp(-kappa_r t))/kappa_r >= r t exp(-kappa_r t) >= (7/8)(61/64)t >= (3/4)t.

Thus E_actual Y_t <= exp(delta H) exp(-3Wt/4).

Integrating the lower drift and using a>=delta/(4rho) gives

integral_0^T E_actual[S_t exp(delta U_t/(4rho)) D_t]dt <= (4rho/delta)[E Y_T-1+W integral_0^T E Y_t dt] <= (28rho/(3delta)) exp(delta H).

For W=0 the W-integral is zero; the bound 4/3 for W integral exp(-3Wt/4) follows for W>0 and extends harmlessly. No division by W is retained in the final formula. A supported active-root pair has W>0 anyway.

Consequently the original high terminal-score energy has the explicit bound

integral_0^T E_actual[S_t D_t 1_{U_t>K}]dt <= (28rho/(3delta)) exp(delta H-delta K/(4rho)), K>=0.

The terminal expectation itself has E[S_t exp(delta U_t/(4rho))] <= exp(delta H-3Wt/4). All statements are finite and hold also at T=0 in their natural sense.

## 4. Original record average and exact remaining cost

For any nonnegative static original mark Phi, Tonelli gives the same bounds with the old once-g Pi0 and the exact fee

R_delta(Phi)=E_Pi0[Phi (Q_k(C)Q_k(D))^(-delta)]
=4/T0 sum_k f_k^2 sum_C,D Q_k(C)^(1-delta) Q_k(D)^(1-delta) g(C,D) Phi.

For marks on underlying current fibers, Phi in the component display means its conditional expectation under the unchanged old fiber law. This does not change the current law. In particular Phi=W targets the exact original cumulative D1 and its terminal-score tail, preserving p^-3 and one g. The exponent 1-delta>0 keeps some rare-record probability instead of cancelling it completely.

No uniform bound for R_delta(W) has been proved for original critical Gaussian approximants. Finite support makes it finite separately in each finite model but gives no uniformity. This fee is sensitive to component-event resolution and cannot be inferred from existing mass/trace moments alone without proof. It is not a counterexample to actual M1 or a completion of the original problem. Nor is this candidate merely the old TSD sublevel bound: it estimates positive score exponent and unlocalized energy, at an explicit new static cost.

## 5. Reading and next verification

Before writing this note the bounded named-source keyword search of RP-independent old RNI/CCS/CPH/UC/RSM/RDE/TSD did not return the searched record-entropy terms (8c3ed9); a prior malformed regex returned no search and is not evidence. This is navigation, not whole-body deduplication and not a global priority claim. Full old source review/reception scope and exact identities still need binding before formal freeze. No remote publication, no numerical mathematics, no CAS, no mathematical checker, and no AGENTS2 were used. Only this new scratch checkpoint is written; all old frozen artifacts remain unchanged.
