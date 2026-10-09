# Meeting payment checkpoint: original mark capture is paid; internal intersection is not

Ising 3.3.3; transport_review; 2026-10-09 UTC. This is a bounded author research checkpoint, not a new manuscript offered for a mathematical review ticket. The source preparation froze first. The elementary deductions below retain their attribution to the old source-weighted deletion and visitation identities. No claim that they pay the augmentation correction is made.

## Actual objects and the paid part

On a finite free zero-field ferromagnetic graph, let w be nonnegative and nonzero, X=sum w sigma, V=EX², F_i=E(X sigma_i), pi_ab=w_aw_b G_ab/V, and delta=−kappa4(X)/(2V²). Independently draw two pairs with law pi and four currents with respective sources (ab,empty,cd,empty). Let C and C' be their respective complete positive-support root components. Physical roots remain marked when source labels coincide. Their meeting probability is A, while the two-sourced-current physical meeting is delta. Proper Q and its four-source normalization are not used.

The old SCC13 / SAT3 / CT14 identity is E_mu ell(C)=delta, where ell(C)=1−V_(G\C)(w)/V and mu is the one-pair sourced-plus-vacuum law. Define the original-graph source-restriction variance
\[
 V^{\mathrm{orig}}_D=\sum_{x,y\in D}w_xw_yG_G(x,y),
 \qquad D=G\setminus C .
\]
This differs from V_D(w), whose covariance is that of the genuinely deleted graph. GKS gives V_D(w)<=V_D^orig<=V.

Let H_12 be the event that C contains at least one of the actual generating marks c,d of the second experiment. Independence of the pair prior from the first component, without independence of c,d, gives exactly
\[
 P(H_{12}\mid C)=1-\frac{V_D^{\mathrm{orig}}}{V},\qquad
 s:=P(H_{12})\le\delta,
\]
\[
 \delta-s=E_\mu\frac{V_D^{\mathrm{orig}}-V_D(w)}{V}\ge0.       \tag{APC1}
\]
The second current experiment is still drawn with its original source pair; its currents simply do not enter this particular event. When H_12 occurs the two complete components meet, since the second component contains both generating marks. Define H_21 symmetrically. Then
\[
 P(H_{12}\cup H_{21})\le 2s\le2\delta,\qquad
 P(C\cap C'\ne\varnothing,\ H_{12}^c\cap H_{21}^c)
 \ge A-2\delta.                                             \tag{APC2}
\]
These are valid positive payments for a specified part of augmented meeting. They are immediate consequences of the old identities, not a new control of the entire A or Gamma=A−delta. The covariance-only difference in APC1 is nonnegative entrywise; no Loewner ordering or conditional-spin law is substituted.

One endpoint alone yields another direct old-input consequence:
\[
 T:=P(c\in C)=\sum_i\frac{w_iF_i^3}{V^2}\le s\le\delta.       \tag{APC3}
\]
Indeed the target marginal is w_i F_i/V and CT14 gives mu(i in C)=F_i²/V. Alternatively APC3 follows by retaining a subset of H_12. The forest formula SAT16 already contains this local positive term explicitly; APC3 on a general graph follows from the general deletion identity, without extending the forest cavity recursion.

## What fresh independent labels and adapted pins can pay

For k independently drawn original pairs with prior pi, independent of C, the probability that at least one of their 2k physical marks lies in C is
\[
 E_\mu[1-(1-s(C))^k]\le kE_\mu s(C)\le k\delta,
 \quad s(C)=1-V_{G\setminus C}^{\mathrm{orig}}/V.              \tag{APC4}
\]
Thus a method whose capture certificate requires such a fresh original mark cannot have a positive capture probability on a delta-collapse branch with k_R delta_R tending to zero. This is a restriction on independent original-prior probes. It is not a statement about marks selected adaptively after viewing C, or marks sampled from the component.

For a second elementary formulation, take pins independently of both complete current experiments with deterministic Bernoulli probabilities
\[
 p_i=\tau\,w_i/F_i,\quad 0\le\tau\le1,
\]
using zero when w_i=F_i=0. This is legitimate since F_i>=w_i. Independence of the two components and CT14 give
\[
 E\,|\{\hbox{pins}\}\cap C\cap C'|
   =\tau\sum_i w_iF_i^3/V^2
   =\tau T\le\tau\delta ,
\]
so their pinned-intersection probability is at most tau delta as well. This is a genuine independent-pin observation in the original augmented experiment, not a BSC observation or a replacement for physical meeting. It follows directly from APC3 and is not a new strong pin budget.

For the full Gaussian at criticality, MI5 gives F_R(i)>=w_R(i)lambda_R, hence p_i<=tau/lambda_R everywhere; in a fixed macroscopic cube CT4 also gives p_i>=c_M tau/lambda_R. This is a sparse source-adapted contact scale. SCC9–10's useful lower collision certificate instead uses its actual bubble/operator scale. No comparison making these two scales equivalent has been proved here. The elementary pin payment therefore supplies no positive original amplitude.

## The remaining sector and the rejected shortcuts

All the displayed bounds pass to the existing actual infinite critical component law at each fixed summable source: restrict source labels and deterministic sums, use CT's inherited fixed-source complete-record passage, and then nonnegative convergence. Each full Gaussian width is fixed before its cutoff is removed. The same source and V persist. There is no new SQ family, uniform outer-volume/width limit, infinite partition quotient, or proper-Q substitution.

On a branch where delta_R tends to zero, APC2 says that any positive independent augmented collision mass must asymptotically avoid cross-capture of the other component's generating marks. Nothing in the examined sources controls this remaining internal intersection sector by delta_R. In particular:

- SCC's already published second-moment lower bound concerns A, and its equation (18) already allows large intersections with both deletion losses small. It is not a new reverse inequality.
- SAT's fixed-source path obstruction excludes a universal prescribed-quadruple linear comparison; its same-source forest theorem is valid only with its full forest law and source sum. Conditioning a cubic realization on an acyclic-looking record does not produce that law.
- QVL's O(delta) ordinary deletion budget belongs to proper Q with sources (abcd,empty) and denominator cV². No density or coupling preserving the current augmented law was found that would transfer it.
- Conditioning on small ell(C) does not by itself bound another component's hit probability. The retained old augmentation audit already distinguishes a failure of such pointwise arguments from the unresolved integrated comparison.
- Independent marks or the sparse pins above do not certify an internal meeting that avoids their locations. Increasing their number or density requires its actual cost, as APC4 and the pin expectation show.

Accordingly the MI errors Omega_R(M), E_R(M), and Gamma_R remain unpaid. This checkpoint supplies no new candidate requiring an additional review ticket, and does not turn these old-input corollaries into a new natural publication batch. A substantive next payment would have to address internal intersection without replacing its current law, or provide a new scalar meeting comparison not based on a full-window TV estimate.

## Sources and execution

The eleven-source preparation records exact bytes and actual fresh/retained ranges: MI and its complete review; SC and its complete old review; CT and its review; QVL and its complete review; SCC; SAT; and the bounded full-overlap/augmentation definition audit. The old titles and review roles retain their original meaning. No literature-wide absence or priority claim is made.

Root supplied the research question and source scheduling, not a proof step. The author independently derived APC1–4 and the pin calculation while testing routes, but regards them as direct deductions from the credited old identities, not a payment of the actual remaining fee. Foundation independently prepared old sources and supplied no new derivation; it has not been asked to review this checkpoint or given its formulas in advance.

Zero mathematical programs, numerical/symbolic experiments or received helpers were executed. Two self-written uv metadata invocations froze the old preparation and this checkpoint; source copying/hash operations are not mathematical tests. A pair of initial nonexistent local peer-path reads was corrected to exact older cached sources; no conclusion about remote absence was drawn. A later filename search and selected GWI150–250 reading were exploratory only, added no proof dependency and did not execute a helper. All old frozen packets, repository files, other units and remote refs are unchanged. No external whole-paper cache is included. The original non-Gaussian conformal scaling-limit goal remains OPEN.
