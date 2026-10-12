# Complete nonauthor review: the whole minimum-matching collapse

**Unit:** Ising 3.3.8. **Batch:** 40.
**Reviewer:** `/root/matching_audit`.
**Manuscript's recorded author:** `/root/linear_response`.
**Date:** 2026-10-12 UTC.
**Verdict:** **PASS**, complete MC1--MC30 and all unnumbered arguments.
**Mandatory mathematical corrections:** **0**.
The original non-Gaussian conformal-limit problem remains **OPEN**.

## 1. Frozen target, recovery record and independence

The target is the unchanged recovered
[MC40 main](../work/minimum-parity-matching-collapse-batch-40.md).
Its identity was recomputed before reading and again after the complete
mathematical audit; both computations agreed.

| Target | LF | Bytes | SHA256 | Git blob |
|---|---:|---:|---|---|
| Main | 547 | 20209 | 801746e7f3cf9e68ad8a8578e576889970fa54153be13e9d363034b2040a07d1 | d1402dcffa5a1a1d9866e7c0d80e4298dd36f13e |
| Recovery formation | 146 | 8296 | 4101608b9287189d63ba20e7679360dee783146d677c0ca656e8c2f2a9fca970 | d5557d5e1fee353317bd4524bc14a4ccfd58ebe1 |

The reviewer actually read the main in complete, unclipped ranges
1--280 and 281--547. No earlier summary was substituted for these
bytes. Every numbered estimate and the unnumbered source, coupling,
averaging, limit and scope arguments were reconstructed below.
The main's final identity and MC1--MC30 label sequence were checked
again at the recorded clock 2026-10-12 19:40:23 UTC.

There was no B40 formation in the initial local inventory or at that
clock. Root subsequently supplied the new
[recovery formation](formation-minimum-parity-matching-collapse-batch-40.md).
The reviewer then actually read its entire 146 lines in one unclipped
display and recomputed the identity above. This is a later recovery
record by root. It is not the unavailable original author's earlier
formation record, and this review does not invent that missing history.

The reviewer is not a mathematical author of MC40. The task context
included an older possible route, but the reviewer did not develop it,
write this main, send its author a proof step, or supply a repair.
This audit concerns the actual recovered MC1--MC30 theorem. It neither
inserts a proposed later strengthening nor confers a review vote on it.
Reading previous complete reviews does not add votes for their targets.

Root's forthcoming reception is distinct from this mathematical review.
No acceptance by the absent original author, editor acceptance, remote
publication or forum action is filled in here in advance.

## 2. Exact objects and the critical-state input: MC1--MC6, MC11

The source w is fixed, nonzero, nonnegative and summable. Since
0<=G_E(x,y)<=1 and G_E(x,x)=1, the fields F are finite, V is finite
and strictly positive, and all normalizations in MC1 are defined.
Deleting edges retains every vertex and its source weight. The
canonical lower FK law is the free law on the deleted graph H.

The history law is the original completed source/history experiment.
For a nonempty history its finite visited set is the connected odd
trail including its endpoints, and its queried set retains zero bits.
For a diagonal pair both sets are empty. Thus D_{h,d} is finite,
and the adopted V(K_h) subset V_h+B_1 includes endpoints of zero
queries without falsely declaring those endpoints visited.

A is a finite even set. Parity is reduced before it becomes this set.
The number of A-odd clusters is even; every one, including a cluster
of source mass zero, enters the matching. With zero odd clusters the
cost is explicitly zero. MC3 agrees exactly with PM10's factor two.
The finite maximum in MC4 is over the numbers E_H m_A, each computed
with the same fresh, unconditioned deleted law. It is measurable in
the countable completed history and vanishes for the empty history.

The sphere and ball counts in MC5 agree with MB8. In particular
b_0=1, s_R=4R^2+2 for integer R>=1, and the radius d+r used later
is in this range. All constants in MC6 are strictly positive since
0<beta_c<infinity. C_0^{lin}=2/tau is precisely the cubic PMB constant;
it is distinct from the notation for the origin's FK cluster.

The external cluster-finiteness premise was checked directly in
[Panis, arXiv:2406.15243v2, section 1.1](https://arxiv.org/html/2406.15243v2#S1.SS1).
Its Ising and FK conventions have nearest-neighbor coupling beta,
cluster weight two and bond parameter 1-exp(-2 beta). It states
vanishing critical spontaneous magnetization and its equality with
the wired infinite-cluster probability. Free domination consequently
gives zero infinite-cluster probability for the original free state.
Translation invariance and countability extend this to every vertex.
No IIC law or high-dimensional susceptibility result is used here.

The primary continuity result's model scope was additionally checked in
[Aizenman--Duminil-Copin--Sidoravicius, arXiv:1311.1937v3](https://arxiv.org/pdf/1311.1937).
The Hamiltonian counts unordered interacting pairs and includes the
unit nearest-neighbor model with the usual free and plus prescriptions.
Corollaries 1.4--1.5 and the stated nearest-neighbor reflection positivity
cover d=3. This is a source-applicability check, not a fresh proof of
the entire continuity theorem or a claim about every interaction model.

The event that the cluster at a has l1 diameter greater than r is
increasing: any witnessing pair of vertices remains connected after
adding edges. It is a union of finite path witnesses. Therefore FK
comparison gives MC11 for each fixed H. Only the full phi_E needs
translation invariance. Its almost surely finite cluster has finite
diameter, so continuity of probability gives p_r down to zero. No
mean cluster size, tail exponent or bound uniform in a conditioned
source-root law is needed.

## 3. The pointwise and second-moment budgets: MC12--MC14

For any perfect matching of the odd clusters, pairwise AM--GM gives
2M_iM_j<=M_i^2+M_j^2. Every odd cluster appears once. Consequently
the cost of that matching is at most the sum of all odd-cluster
squares, hence at most S. Taking its minimum preserves this bound.
This proves MC13, including all zero masses and empty A. Averaging
and FK comparison yield e_A<=V_H<=V and the per-history cap Xi<=1.
The bound by one concerns a fresh mean after division by V; it is
not imposed on a raw FK configuration's cost.

For the moment estimate, first work on a finite free graph with a
finite nonnegative source. Set X=sum_x w_x sigma_x and
f(s)=log E exp(sX). Along the field h_x=s w_x, finite-graph GHS
gives f'''(s)<=0 for s>=0: it is a nonnegative weighted sum of
the three-spin truncated correlations in PB6. Spin reversal gives
f'''(0)=0. Analyticity then makes the right derivative at zero equal
to f''''(0), and it is nonpositive. Thus

\[
 E X^4-3(E X^2)^2=f''''(0)\le0.
\]

The repeated-index terms in this derivative are included. Nonnegative
w and the nonnegative field direction are essential and present.
There is no appeal to a fourth-cumulant sign for arbitrary signed w.

Conditional fair FK coloring gives E(X^2|omega)=S. Conditional
Jensen applied to X^2 yields S^2<=E(X^4|omega). Integrating the
finite fourth-moment bound gives E_H S^2<=3V_H^2. The coloring
identity 3S^2-2 sum_C M(C)^4 agrees with this calculation. The
fixed-source limiting argument discussed below then gives MC14.
This budget is under the fresh phi_H, not a parity-conditioned or
outside-upper posterior.

## 4. Closed stars and the exceptional probability: MC15--MC19

For k=|A|>0, a larger inherited bipartition class contains
n>=k/2 marks. Distinct vertices in this class are not adjacent.
Their incident edge sets are therefore disjoint, even if the
vertices have a common neighbor. The latter situation causes
correlations but does not cause a shared edge or invalidate the
conditional calculation.

With all other FK bits fixed, the open probability of a present
edge is p or p/(p+2(1-p)), and is at most p. Successively requiring
all at most six edges of a star to close thus costs at least
(1-p)^6=exp(-12 beta_c)=tau. The same bound holds conditional on
any positive-probability event concerning other selected stars:
their edge bits lie outside this star, and conditional averaging
preserves the pointwise lower bound. Absent edges cost nothing;
an empty star succeeds with probability one.

Let I_j be the successive closed-star indicators. The actual
conditional success probability is at least tau after every
earlier indicator history. Hence, for lambda>=0,

\[
 E(e^{-\lambda I_j}\mid I_1,\ldots,I_{j-1})
 \le 1-\tau+\tau e^{-\lambda}.
\]

Multiplication by the nonnegative earlier exponential and iteration
proves MC16. It requires no independence of the indicators. At
lambda=log 2, n>=k/2 gives E 2^{-Y}<=exp(-tau k/4).
Exponential Markov at zeta k=tau k/4 then gives

\[
 P(Y<\zeta k)
 \le \exp[-\tau(1-\log2)k/4]=e^{-\kappa k}.
\]

The strict event and the possibly noninteger threshold are consistent.
Every successful star is a different singleton cluster containing
one mark, so it is A-odd regardless of its source mass.

Each odd cluster of diameter greater than r contains a mark.
Counting it by all its marks only overcounts, so
Z<=sum_{a in A}1_{diam C_a>r}. MC11 gives E Z<=k p_r.
Markov at the positive threshold zeta k proves MC18. The displayed
upper bound may exceed one without becoming invalid. The union
bound proves MC19 without an independence assumption between Y
and Z. On its good event, Y>=zeta k>=Z ensures Y>=Z as integers.

## 5. The complete pairing and its true source cost: MC20--MC23

On the good event, assign a distinct successful singleton to each
of the Z large odd clusters. Because r>=1, a singleton is small
and is not among the large clusters. Removing these 2Z clusters
leaves an even number of odd clusters, all small. Pair those
remaining clusters arbitrarily. This is a perfect matching of
the entire odd-cluster list, including zero masses.

Every resulting pair has a small member. Choose one such member
from each pair. Those chosen members are distinct, and the opposite
members are also distinct. Cauchy--Schwarz for these two lists gives

\[
 \sum_{\{i,j\}\text{ chosen pairs}}2M_iM_j
 \le 2\sqrt{\Big(\sum_{i\text{ chosen small}}M_i^2\Big)
                \Big(\sum_{j\text{ opposite}}M_j^2\Big)}
 \le2\sqrt{S_{\rm sm}S}.
\]

The minimum m_A cannot exceed this explicitly constructed matching.
Thus MC20 is valid; no cluster-source product is dropped because
it is inconvenient or has small probability.

A small odd cluster contains some a in A subset V_h+B_d. Every
vertex x of that cluster satisfies |x-a|_1<=r by the definition
of diameter. Therefore the whole cluster lies in V_h+B_{d+r}.
Its entire square contributes to the sum in MC21, not just the
weight at its marked vertex. Summing different clusters causes
no overcount because they are disjoint; other terms on the right
are nonnegative.

At fixed h, the buffer is deterministic for the fresh sample.
Taking its expectation and using G_H<=G_E yields
E_H S_sm<=T_{h,d+r}. Also 0<=T<=V follows directly from its
nonnegative covariance sum. The two contributions are paid as

\[
 \begin{split}
 E_H[m_A;\mathcal G]&\le2\sqrt{E_H S_{\rm sm}\,E_H S},\\
 E_H[m_A;\mathcal G^c]&\le
       \sqrt{E_H S^2\,P_H(\mathcal G^c)}.
 \end{split}
\]

MC13, MC14 and MC19 give exactly MC23. In particular the bad-event
fee uses a uniform L2 bound on the actual fresh S. It neither uses
an unproved configurationwise cap by V nor discards a conditional
probability. Large clusters may carry substantial mass; that mass
is precisely why S and its second moment remain in the estimate.

## 6. Small labels, the maximum and the original T average: MC24--MC26

The complete PMB4 proof and its complete existing review were read.
Its free-graph hypothesis, nonnegative sources and inherited coloring
apply to H_h with C_0=2 exp(12 beta_c). Its reciprocal odd-count
argument conditions on genuine exact clusters only in finite graphs;
the exterior is free, and the same coupling-sum bound is retained.
The fractional mark counts supply the linear, rather than quadratic,
factor in |A|. Thus MC24 is an applicable proved input, including
labels whose vacuum coefficient is zero. Graph comparison gives
F_{*,H_h}<=F_* without requiring translation invariance of H_h.

For |A|<=m this bounds e_A by C_0^{lin}mF_*^2. For |A|>m,
MC23 replaces e^{-kappa |A|} by the larger e^{-kappa m}.
Adding the two nonnegative upper budgets gives a single deterministic
bound, at each h, valid for every admissible A. All those inequalities
are inequalities for already taken fresh expectations. Their finite
maximum consequently satisfies MC25. There is no union bound over
2^{|D|} labels and no maximum inside a fresh FK expectation.

The relevant MB7 input is the original probability of a fixed point
x lying in D_{h,R}. Its root term is the genuine marginal w_xF(x)/V,
including diagonal source pairs, and its surface term is the original
completed odd-trail hit estimate. The empty diagonal buffer remains
empty. The nearest-neighbor trail's sphere crossing pays the surface
term; neither a volume moment nor independent point hits are assumed.

Now T_{h,R}=sum_x w_xF(x)1_{x in D_{h,R}} with F taken in the
original full graph. These deterministic coefficients are nonnegative
and sum to V. Positive Tonelli and MB7 yield, directly,

\[
 E_{\nu_w}T_{h,R}
 =\sum_x w_xF(x)\nu_w(x\in D_{h,R})
 \le V\theta_R(w).
\]

This is MC26. It does not follow by reversing a near-response upper
bound, and the manuscript does not perform that reversal. Jensen
gives E_nu sqrt(T/V)<=sqrt(theta). Applying it to the uncapped
bound in MC25 and separately retaining Xi<=1 proves MC7 exactly.

## 7. Original Gaussian scales and every limiting quantifier

The PB input was newly checked at lines 410--525. It uses the exact
g_N=exp(-|x|^2/N^2), its true variance A_N^2 and the full critical
covariance spectral density, with no omitted zero-frequency atom.
The nonnegative Fourier representation gives F_*=Gamma_N/A_N.
The Gaussian convolution lower bound holds for every real N>=4:
each coordinate interval has at least N-1 integer points, so
A_N^2>=c_G N^3 Gamma_N with c_G=exp(-3/2)(3/4)^3.
The adopted infrared bound gives Gamma_N<=C N^2. Therefore
F_*^2<=1/(c_eff N), while the common maximum of g_N and its
covariance convolution gives a_*=Gamma_N/A_N^2<=1/(c_G N^3).
These are exactly MC27 and the two substitutions needed for MC9.

No susceptibility lower exponent or pure-power normalization is
needed here. The statement uses the already established PB full
spectral input; it does not newly prove that ancestor theorem.

For any deterministic integer d_N>=1 with d_N=o(sqrt N), choose
m_N tending to infinity with m_N=o(N), and r_N tending to infinity
with r_N=o(sqrt N). Then R_N=d_N+r_N=o(sqrt N). The three terms in
MC9 vanish respectively because m_N/N goes to zero,
R_N^3/N^3 and R_N^2/N go to zero, and both exp(-kappa m_N)
and p_{r_N} go to zero. All estimates hold before making these
choices, for each real N>=4, so there is no selected subsequence.

For d=1, m_N=floor(sqrt N) and r_N=floor(N^{1/4}) give a linear
term O(N^{-1/2}) and a square-root buffer term O(N^{-1/4}).
Using sqrt(a+b)<=sqrt a+sqrt b gives the stated residual exponential
and sqrt(p_{r_N}) terms. No polynomial rate is asserted for that
critical cluster tail.

## 8. Actual vacuum labels, mixed probes and nonimplications: MC28--MC30

PM4--PM7 identify q_K as the true marginal of the original even
vacuum HT configuration. All factors t^{|B|}, g_{partial B}^H and
the finite partition normalizer in MC28 are retained. Empty or
cancelled boundaries have zero cost; zero-q terms cause no undefined
conditioning. Every boundary partial B is an even subset of V(K),
which lies in D_{h,1}. Thus Xi at d=1 covers every actual label,
without any assumption about its count distribution.

For 0<=f,g<=w, evaluate the mixed cost on a scalar minimizing
matching for w. Every mixed pair term is at most 2M_w(C_i)M_w(C_j).
The mixed minimum is no larger than that value, proving the pointwise
domination used in MC29. Probes may be fixed with h and the vacuum
label, or with an additional pre-FK seed, because the fresh law is
still phi_H conditional on all those choices. Averaging the pointwise
inequality over that fresh law and then the true q_K proves MC29.

With V_N=1, MC10 implies L1 and probability convergence for Xi
under the varying original measures nu_N. It also implies vanishing
mean of the mixed certificate. The raw mixed cost is nonnegative
under the actual joint nu_N q_K phi_H law, so its vanishing mean
gives convergence in probability by Markov. A raw bound by one is
neither true by definition nor needed.

The manuscript correctly separates the response lower comparison:
M_K(f,g)<=R_K(f,g) is the PMB comparison for probes fixed with h
before the label. It does not attach a single R_K to an arbitrary
label-dependent probe. In either stated scope the vanishing lower
certificate cannot upper-bound R_K or L_K by a vanishing quantity.

The PW38 and VI39 passages were read only to check this scope claim.
Their positive whole-matching-mean premises concern exactly the
certificate that MC30 sends to zero. Their conditional implications
are not thereby falsified, and no unweighted window probability is
proved to vanish. No new review vote is assigned to either paper.

The larger Xi theorem is restricted to preselected even sets in the
actual history buffer and averaged under the original history law.
It does not claim a maximum chosen after observing FK, a supremum
over arbitrary marked locations without that buffer, or a uniform
vanishing result for every unrelated deterministic deleted graph.

## 9. Finite proofs and the order of limits

The finite-graph arguments use free subgraphs of the cubic lattice,
the inherited bipartition, degree at most six and the same beta_c.
Such graphs are dominated by full critical phi_E, so the p_r bound
and all finite-energy constants are independent of the box. Only
finitely many star bits are conditioned on. The integrated bounds
therefore pass to fixed-H free limits; no infinite adaptive outside
specification is inserted.

Fix K, A and a finite source support first. In an increasing free
FK coupling, connectivity of finitely many specified vertices
eventually agrees with limiting connectivity: each connection has
a finite open path witness. Their finite marked partition thus
stabilizes. Parity and matching themselves need not be increasing;
they are functions of this stabilized finite partition. This passes
the minimum cost, S and S^2 with their fixed-source domination.
It is enough to pass the proved upper inequalities; no false
monotonicity of the list of small odd clusters is required.

Next increase finite nonnegative source cutoffs to the fixed summable
w. For a fixed FK configuration the finite odd-cluster list is set
by A, and each matching's products converge. The minimum over this
finite list of matchings converges as well. The bounds W^2 and W^4,
where W=sum w is fixed and finite, permit dominated convergence.
The displayed variance bounds remain available in addition. No
uniform-in-N bound on W_N is assumed.

Only after these fixed-source, fixed-K statements is the completed
infinite-history law averaged. Proper completion and the hit bound
are adopted through PM/MB/SP, not inferred from weak convergence of
unbounded history events. Each D_{h,d} is finite. Nonnegativity and
the actual moment budgets make all subsequent averages legitimate
without moments of |K_h|, |V_h|, |A| or lifetime. Growing deterministic
parameters are selected only after the fixed-N inequality is proved.

## 10. Actual dependency reads and exact identities

The following identities were recomputed from local bytes. Identity
checks and inherited references are not counted as additional reads.

| Source | LF / bytes | SHA256 | Git blob | Actual new body read |
|---|---:|---|---|---|
| [PM36 main](../work/parity-cluster-matching-response-batch-36.md) | 524 / 19878 | 8ad5e422c3b26ab569fe1607146048402f78a76acc0cd3fd968a837329393389 | 4e3f9737daefded8f2596191bc3c884f931dbda1 | Whole: 1--280, 281--524 |
| [PM36 review](review-parity-cluster-matching-batch-36.md) | 274 / 14153 | 21ccd85e85029203ea8395d502d4f7092f6326d3d3a7110eadaca5967afa12e8 | f11717bb1fd0e488248a111ba080f7e5fec2729d | Whole 274, one display |
| [PMB37 main](../work/linear-parity-matching-budget-candidate.md) | 312 / 12211 | d33ded7bd8394b2f50369a49c3a09094c648bceda65127ea0c42969a30f9a8eb | 47125f0d0acd297d0e5febdfe6ca5b62a0f1d8f9 | Whole 312, one display |
| [PMB37 review](review-linear-parity-matching-budget-candidate.md) | 448 / 21515 | 7b69cac629decad16cf542b9998e753a184861cefb31077f1a0994d02ae7df2c | dce48d9b76803d5909d8b97032738d90058e0cce | Whole: 1--235, 236--448 |
| [MB32 main](../work/mesoscopic-history-buffer-batch-32.md) | 408 / 17342 | e2132c92ec9993813160be2b8c0d9fbfe97482a11e4a929646125b51d446ba83 | 6ebf543af7c58663a87b643431afdc22c71e4cc8 | Whole: 1--230, 231--408 |
| [MB32 review](review-mesoscopic-history-buffer-batch-32.md) | 194 / 10835 | 8bf79199d94ea74292d9e1380c6d4c4f0ddd433bd3e03ab61f30895c81049786 | 8c72a1bf9de7e19bb4fdd47cc5cd428957c81b54 | Whole 194, one display |
| [PB18 main](../work/pinned-prefix-budget-batch-18.md) | 746 / 32492 | 715b95740a00417f86cb901890d257c51479cde511dc091d480289149e3c9406 | 90601621a72a9435522d2fb255ba101c73c89f33 | Partial: 1--120, 410--525 |
| [Block mechanism](../work/block-mechanism.md) | 565 / 31934 | 5b39e3437bcc1b97a66a16727cc4bfdf7a2506f236bb1aabee1396d01607c6fb | 3eeeb80cd3f9976475420511e74f457bc04d7798 | Partial: 1--160, including section 2 |
| [PW38 main](../work/parity-window-matching-budget-batch-38.md) | 358 / 13019 | 59740b07b087a0faa9d98c20ebc74693b8be3bd28a2258f4d6ba873b06d9cfde | df0c20aab21db42a1ce23a2513213e953bd40b6e | Context only: 210--292 |
| [VI39 main](../work/vacuum-parity-interface-batch-39.md) | 877 / 30073 | 3cc095ade00b78c7ec36de2df6fd7c80498b78f378eebcdcef9952474705636e | ff8772da7dd13d07c1e74ce8d196ec2e1c7ad010 | Context only: 610--738 |

All indicated displays were complete in this review. Original proper
history completion and the one-site hit theorem are adopted through
the explicitly read PM/MB statements and their complete reviews.
This reviewer did not newly fetch the peer SP, HS or HC bodies, did
not inherit another actor's body-read coverage, and did not review
all ancestral proofs again. PB's full spectral and finite GHS inputs
are retained with that source boundary.

For the primary navigation, Panis v2's successful HTML open actually
displayed rendered lines 0--177; section 1.1 occupies 82--105.
Clicking the ADCS bibliography anchor returned that same page and
did not fetch an ADCS body. A separate primary-domain search located
arXiv:1311.1937. Its successful PDF open returned v3, dated 29 June
2014, with 33 pages and 2078 extracted lines. The reviewer actually
read the returned text 0--459, including the statements cited above.
Neither entire primary paper, an IIC proof nor a displayed PDF image
was read. Unrelated search snippets were not mathematical inputs.

## 11. Restrictions tested and final judgment

The audit specifically tested the following potential failure points:
shared neighbors of selected stars; nonintegral thresholds; zero and
cancelled labels; zero-mass odd clusters; the case of no large odd
clusters; source weights away from marks; raw costs larger than the
normalized mean bound; label-dependent probes; and empty diagonal
histories. The stated hypotheses or explicit calculations above
handle each one. No finite counterexample to the stated inequalities
or omitted hypothesis affecting MC7--MC30 was found.

Mathematical programs, numerical experiments, model enumerations,
CAS and executable theorem-checker runs: **0**. All mathematical
checks were analytic. Python was used only through `uv run` for
document identities, control bytes, labels and format verification.
Only this own-unit review was written; the frozen main, formation,
predecessors, other units and shared repository files were not edited.

The complete theorem is accepted in its stated scope: the entire
minimum parity-matching certificate, and the maximum of fresh means
over preselected labels in the stated growing history buffers,
vanish under the original variance-normalized Gaussian histories
through all real N. This excludes a positive macroscopic witness
from that certificate. It does not exclude a positive actual outside
response, prove Gaussianity of the critical scaling field, or settle
fixed pure-power normalization, full-sequence uniqueness,
non-Gaussianity or complete conformal covariance of the original
target.
