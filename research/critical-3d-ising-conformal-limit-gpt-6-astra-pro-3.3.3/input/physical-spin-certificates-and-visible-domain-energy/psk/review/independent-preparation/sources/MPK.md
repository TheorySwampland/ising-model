# Bounded spin likelihood cannot generate the original marked PCC prefix pair

Ising 3.3.4. MPK-v1, 2026-10-09 UTC. Joint proof contributors: coordinating root and audit_scale. **Author candidate; complete independent nonauthor review required.** Root supplied the core bounded-domination argument, the repeated-mark atom and its critical-decay contradiction. Audit_scale checked the exact PCC laws and normalization, developed the observation/approximation formulations and limiting/scope audit, and wrote this candidate. Neither contributor is an independent reviewer. All preceding frozen objects and all repository files are unchanged.

The conclusion concerns one precise proposed comparison. At each fixed complete Gaussian source, the true quadratic and quartic spin size biases have a uniformly bounded likelihood ratio. The original PCC four-mark priors have an unbounded likelihood ratio. Consequently no common spin-to-record Markov kernel can produce the two PCC probability laws on any observation retaining all four initial physical marks, including its proper common-stopped prefix. The obstruction is already measurable at time zero; it does not reveal a complete current boundary or contradict proper absolute continuity of the stopped law. This is an exact comparison obstruction, not a non-Gaussianity theorem or a counterexample to positive terminal capture.

## 1. Fixed source and the two actual spin probabilities

Let μ be the prescribed zero-field critical free nearest-neighbor Ising state on Z³, with fixed finite coupling β_c>0. Fix a real R≥2 and retain the complete source

\[
w_x=\exp(-|x|_2^2/(2R^2)),\quad W=\sum_xw_x<\infty,
\quad M=\sum_xw_x\sigma_x,
\quad V=E_\mu M^2,
\quad c=E_\mu M^4/V^2.
\tag{MPK1}
\]

The series is absolutely convergent for every spin configuration and |M|≤W. Nonnegative original correlations give V≥∑w_x²>0, while V≤W². Cauchy–Schwarz gives c≥1, and M⁴≤W²M² gives cV≤W². In PCC notation c=3−2δ; this identity only fixes normalization and no smallness or positivity estimate for δ is needed below.

Define probability measures on the same full spin space by

\[
\alpha_R(d\sigma)=\frac{M(\sigma)^2}{V}\,\mu(d\sigma),
\qquad
\beta_R(d\sigma)=\frac{M(\sigma)^4}{cV^2}\,\mu(d\sigma).
\tag{MPK2}
\]

Both vanish on {M=0}. On their common support the derivative is M²/(cV), so with the finite deterministic constant

\[
k_R=\frac{W^2}{cV}\ge1,
\qquad \beta_R\le k_R\alpha_R.
\tag{MPK3}
\]

These are genuine positive spin tilts, not the signed density σ_S/g(S), not two independent tilted replicas, and not a residual-spin measure conditional on a current history. They are the same two full-spin probabilities considered in the preceding positive-FK checkpoint; no FK construction is needed for this proof.

## 2. Original initial marks and the proper common-stopped law

Use the physical four-mark convention of PCC1–3, including repetitions. Put G(a,b)=E_μσ_aσ_b and g(abxy)=E_μσ_aσ_bσ_xσ_y; source sets are reduced modulo two only inside a correlation or current boundary. The labels themselves are retained. The two initial probability laws are

\[
P_U(a,b,x,y)=\frac{w_aw_bw_xw_y}{V^2}G(a,b)G(x,y),
\qquad
Q_U(a,b,x,y)=\frac{w_aw_bw_xw_y}{cV^2}g(abxy).
\tag{MPK4}
\]

The first is the product of two true ordered-pair priors π(a,b)=w_aw_bG(a,b)/V. The second is the normalized initial marginal of PCC's complete changed-current finite measure, whose total mass is c. The four-point sum equals E M⁴ by absolute summability, so Q_U is normalized. The factor 1/c cannot be omitted.

Under P the actual current boundaries are (ab,∅). The changed complete measure uses (abxy,∅), follows the same nominal NS rule and is stopped/killed as specified in PCC. Its common observation T stops before the target-separating query answer or at ordinary completion. On that observation PCC3 supplies the proper probability Q=N/c and

\[
\frac{dQ}{dP}=\frac{R_T}{c},\qquad
R_0=\xi(U)=\frac{g(abxy)}{G(a,b)G(x,y)},
\qquad E_P[R_T\mid U]=\xi(U).
\tag{MPK5}
\]

Thus the initial marginal of this proper stopped Q is exactly Q_U, not P_U and not the conditional fixed-mark likelihood R_T/ξ. The latter conditional law is a different normalization at each fixed U. For any further common stopping or prefix restriction that retains U and is a probability pushforward of this P,Q pair, the initial marginals remain MPK4. In particular this covers a deterministic finite stopped prefix and PCC's likelihood/covariance-guard stop ν with all records retained. A rule that stops immediately when an initial likelihood is large still retains those initial marks and their mass; it has not conditioned them away.

More generally the theorem below only needs a measurable record space Ω_rec, probabilities P^rec,Q^rec and a measurable map m:Ω_rec→(Z³)⁴ such that m_*P^rec=P_U and m_*Q^rec=Q_U. It therefore does not depend on unobserved current data or the particular length of the retained prefix. Proper PCC construction supplies examples of exactly this contract. We do not substitute the incompatible full-current density for its stopped density.

## 3. A repeated physical atom has unbounded likelihood

The actual critical covariance is strictly positive at each finite displacement. Indeed, fix a nearest-neighbor path from 0 to z. Its free path correlation is (tanh β_c) to the path length, and adding the remaining nonnegative couplings increases the two-point function by GKS. Passing free boxes gives G(0,z)>0. The established critical infrared input, recorded for example in LL2, is

\[
G(0,z)\le\frac{A}{1+\|z\|_\infty},
\qquad\text{hence }G(0,z)\longrightarrow0.
\tag{MPK6}
\]

Only this decay, not its particular rate, is needed. No scale-family H envelope, pure power, tangent field or defect-collapse hypothesis is used.

For z≠0 take the physical ordered tuple U_z=(0,z,0,z). The first and target pairs are equal, but their two vertices are distinct. Because σ_0²σ_z²=1 identically, g(0,z,0,z)=1. With w_0=1 and w_z>0, the two positive masses and their ratio are therefore exactly

\[
P_U(U_z)=\frac{w_z^2G(0,z)^2}{V^2}>0,
\qquad Q_U(U_z)=\frac{w_z^2}{cV^2}>0,
\qquad\frac{Q_U(U_z)}{P_U(U_z)}=\frac1{cG(0,z)^2}.
\tag{MPK7}
\]

These are actual repeated physical labels, not four formally distinct roots relabeled after a current calculation. They are included in the original priors. The Gaussian coefficient may be extremely small, but is positive at every finite z; it cancels in the likelihood ratio. Hence dQ_U/dP_U is unbounded on a countable collection of positive-P_U atoms at this one fixed R. This is compatible with its mean being one and with finite L^p moments of the initial density on their actual stated ranges.

In particular choose a finite z so that G(0,z)²<V/W², possible by MPK6. Then

\[
Q_U(U_z)-k_RP_U(U_z)
=\frac{w_z^2}{cV^2}
 \left(1-\frac{W^2}{V}G(0,z)^2\right)>0.
\tag{MPK8}
\]

Notice that the c appearing in the true spin domination and in the mark likelihood cancels in the required strict inequality. No approximation of c by three or replacement of V by an asymptotic equivalent is made.

## 4. The common-kernel obstruction and its stable form

An elementary measure fact fixes the data-processing direction. If probability measures β≤kα and K is any Markov probability kernel, then for every output event A,

\[
(\beta K)(A)=\int K(s,A)\,\beta(ds)
\le k\int K(s,A)\,\alpha(ds)=k(\alpha K)(A).
\tag{MPK9}
\]

**Theorem.** For each fixed R≥2, there is no common Markov kernel K from the full spin configuration to an Ω_rec satisfying the MPK4 marginal contract such that α_RK=P^rec and β_RK=Q^rec. The kernel may depend on the fixed R, source, model and chosen observation, and may use arbitrary additional randomization; it must be the same kernel for the two input probabilities.

**Proof.** MPK3 and MPK9 would imply Q^rec≤k_RP^rec. Apply this to A_z={m=U_z}. The asserted mark marginals make its difference precisely MPK8, a contradiction. Equivalently, compose K with the mark projection m and already contradict the two initial probabilities. No query answer or integer-current boundary is used. ∎

If a preliminary spin observation is itself made by one common channel C under α_R,β_R, no further common kernel on that observation can produce these marked outputs: the composition CK would contradict the theorem. In particular restricting the available spin information cannot repair this exact simulation while preserving the same input tilts and full four-mark output. Conversely appending spins to currents, or applying a current-to-spin kernel, has the opposite data-processing direction and does not prove the proposed lift.

There is a precise fixed-R approximation obstruction as well. Use TV(μ,ν)=sup_A|μ(A)−ν(A)|. Define

\[
d_R:=\sum_U\bigl(Q_U(U)-k_RP_U(U)\bigr)_+
\in(0,1].
\tag{MPK10}
\]

The sum is well defined because both are probabilities; strict positivity follows from MPK8. For arbitrary output probabilities \(\widehat P=\alpha_RK\), \(\widehat Q=\beta_RK\) produced by a common kernel, take the mark event where Q_U−k_RP_U is positive. Since \(\widehat Q\le k_R\widehat P\),

\[
\operatorname{TV}(Q^{rec},\widehat Q)
+k_R\operatorname{TV}(P^{rec},\widehat P)\ge d_R>0.
\tag{MPK11}
\]

This development is an elementary consequence of the same domination, not an optimized deficiency theorem. It gives no positive lower bound for d_R uniform as R→∞, nor any rate comparable to δ_R or a macroscopic capture probability. The individual atom in MPK8 is permitted to have arbitrarily small mass. In particular MPK11 does not contradict asymptotic closeness statements which discard a vanishing tail or use differently normalized restrictions.

## 5. Critical construction, exact boundaries and comparison with prior work

All magnetic quantities in MPK1–3 are defined directly under the prescribed infinite critical spin law at each fixed R. Absolute summability gives bounded M and allows all second/fourth sums to be expanded, including repeated labels. The positivity argument uses finite paths and the ordinary free-volume limit. The decay is the existing critical two-point input. The mark contradiction then uses one finite tuple. No event involving an infinite current boundary, infinite FK component, finite mean lifetime or convergence of complete clusters appears in this proof. The existence/properness of the actual PCC stopped output is inherited from its completely read main and review; beyond that, only its initial marginal is required.

The previous scratch checkpoint, `post-th-positive-fk-kernel-direction-checkpoint.md` §4, excluded a common kernel for **complete** marked integer-current outputs by incompatible source-boundary supports. It explicitly left the common-stopped-prefix interface open because those smaller measures are properly absolutely continuous. MPK strengthens that particular statement: bounded domination, rather than mere absolute continuity, already fails at the retained initial marks. Its proof does not negate Q≪P on the proper prefix; an unbounded derivative is fully compatible with that absolute continuity. The old checkpoint is preserved as its authentic earlier scope, not rewritten.

The same checkpoint and peer336 F4 distinguish positive FK marginals after marks/integers are hidden from full-current records. F4's existing warning that the integer parity can reveal a source boundary remains credited. It is not the present mark-only argument. The ordinary Edwards–Sokal spin-to-bond kernel for the two spin tilts after marks are hidden is likewise not contradicted: MPK requires the exact original mark marginals. No FK lower bound is transferred backwards to current geometry.

For bounded deduplication, actual readings of peer331's native-channel-universality LF1–65 and source-resolved-contrast LF1–125 concern product-coordinate spin or replica-overlap channel orders, and explicitly decline Blackwell-equivalence claims. Its likelihood-strip-obstruction LF1–52 concerns a switched component-pair density on changing finite strips, not these critical fixed-source marks. These selected readings, the full PCC main/review, the selected F4 main/review and the previous checkpoint do not contain MPK7–11's common-kernel exclusion. A local text search and complete-tree path search guided this comparison only; they are not a repository-wide or literature-wide novelty proof. The precise cache identities and selected/full ranges are in the companion ledger.

The theorem does **not** decide whether a common kernel exists after all initial marks are removed from the observed answers; on a truncated or conditioned initial-mark window; under PCC's completed disagreement reweighting; for branch-conditioned or separately renormalized laws; or for a different joint spin-and-mark input experiment. If additional marks are appended by a genuinely common channel to α_R,β_R, domination is preserved and the theorem still applies to their composite kernel. A different or hypothesis-dependent mark law changes the input pair and is outside this theorem. These distinctions prevent treating “add a mark channel” as either automatically permissible or automatically excluded.

In particular this is not a statement about each fixed-mark conditional prefix pair, whose initial law is no longer MPK4. It supplies no negative result on legal residual odd-spin trials, bulk Gaussian-source recovery, non-Gaussian criticality, conformal covariance or the original scaling-limit proposition. The repeated tuple used here is not four macroscopically separated marks and is not claimed to occur with uniformly positive retained capture mass. The obstruction rules out this specific **untruncated, all-initial-marks-preserving** lift; it does not solve or invalidate the desired positive-capture route on a more appropriate observation.

## 6. Attribution, frozen status and execution

Root's contribution is the core construction MPK2–3, the U_z atom in MPK7, the critical-decay choice and the common-kernel contradiction. Audit_scale independently checked this proposed argument against the true PCC normalizers and stopping contract, supplied the finite-path/absolute-summability details and the approximate-kernel statement MPK10–11, performed the bounded source comparison and wrote the manuscript. The author checks are not independent review. Audit_response had no formation role and will receive the frozen packet only if assigned a subsequent full review.

PCC owns the proper original common-stopped laws and their critical construction. The critical decay and GKS mechanisms are established inputs; neither is a new theorem here. LL is a historical own-unit manuscript authored by audit_scale, with its existing audit_native review, and is cited only for its explicitly recorded model input. The prior FK checkpoint is also an audit_scale research memo, not an independent source review. All such roles remain explicit in the ledger.

Mathematical programs, numerical or symbolic experiments, graph enumeration, simulations and old checker executions: **zero**. All Python is invoked through `uv run --no-project python` and is confined to file identities, JSON/tree metadata and new scratch records. No repository, other unit or previously frozen object is modified. This candidate, its ledger and its nonrecursive freeze are new files; final identities are supplied after complete author readback. The original question remains **OPEN**.
