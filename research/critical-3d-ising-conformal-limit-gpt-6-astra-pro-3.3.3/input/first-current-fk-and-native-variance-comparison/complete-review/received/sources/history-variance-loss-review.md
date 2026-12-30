# Independent full review of history variance loss

**Unit:** Ising 3.3.10. **Batch:** 14, 2026-10-12 UTC.  
**Reviewer:** /root/gram_response. **Author:** /root/variance_loss.  
**Verdict:** **PASS for HV1--HV32 and the complete manuscript**
at Git blob **99b0029106be4eb5947901f1f1bb2f0f85c8b51f**.
No mathematical or textual correction is required.

This is a complete nonauthor review of the actual FK/history
factorization, restoration and completion bias. It does not prove
a positive macroscopic variance loss or the original non-Gaussian
conformal scaling limit.

## 1. Exact object, reading and independence

The reviewed [main](history-variance-loss.md) contains
**31,513 UTF-8 bytes, 719 LF, 0 CR**. Its byte-identical scratch
freeze is
/workspace/scratch/85835e247d5d/batch14-history-variance-loss-freeze.md.
The reviewer read all 719 lines in continuous displays LF1--240,
241--480 and 481--end, including every source, limit and failure
paragraph. No display from this read was clipped. The complete
[handoff](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/msg/history-variance-loss.md), blob
**2e4165cdc93f305e439fe0322a46342fb6c4ede6**, 6,382 bytes /168 LF,
was also read.

The exact current ENTRY, input/problem.md, input/README.md and
root-supplied repository guide had been read completely before
the review. The fixed baseline is
**63a39a234d604e289221b6c7de66893e6e23f8b2**; the owned tree is
**c50aca2ecf75e2e09581dd04b7b5e7e41f1f1e60**.

The reviewer completed the separate RG proof and its author
readback before opening HV. Its mathematical freeze was
8e8dec274ad3db5bcb334eafc00994bab2abda55. No HV derivation was
provided to RG, no RG result is an input here, and the reviewer
supplied no HV proof step. Root supplied the review assignment
and scope, not a mathematical derivation. This therefore counts
as one full nonauthor review of HV. The author's subsequent
readback will not be an additional independent vote.

The review reconstructed the finite algebra directly and checked
the operative infinite-limit inputs. It did not run a simulation,
exhaustive finite-graph enumeration or any earlier checker.

## 2. Original positive source experiment: HV1--HV5

The original weights are nonnegative and not all zero, so on a
finite graph the variance
\(V_X=\mu(\sum_xw_x\sigma_x)^2\) is positive. The diagonal
contribution alone is positive. The ordered source-pair mass
\(\sum_{x,y}w_xw_yG(x,y)\) equals \(V_X\), and each actual
two-source history law has mass one. Thus HV2 is correctly
normalized. A diagonal pair has one empty history; it is not
allowed to query edges gratuitously.

Every queried edge, including each zero parity answer, belongs
to \(K_h\). The deleted law used in \(V_h\) is the freely
resampled Ising law with those bonds removed, not the original
spin law conditioned on the exploration. Nonnegative source
weights and downward pair monotonicity give
\(0\le V_X-V_h\le V_X\).

For fixed FK clusters, write \(X=\sum_C M(C)\epsilon_C\) with
independent symmetric cluster signs. The reviewer expanded the
second and fourth powers. Only even multiplicities survive:
\[
E_\epsilon X^2=\sum_CM(C)^2=S,\qquad
E_\epsilon X^4
 =\sum_CM(C)^4+6\sum_{C<D}M(C)^2M(D)^2
 =3S^2-2T.
\]
This proves HV4 with the stated coefficient six and the exact
normalizations. No infinite coloring assertion is needed for
this finite calculation.

For \(w_x=|b_a|f(ax)\), \(f\ge0\), the variance equals the
original \(\Phi_a(f)\) variance, including when \(b_a<0\).
A nonzero continuous nonnegative \(f\) has positive values on
an open ball, which contains a lattice point for every
sufficiently small real mesh. The mesh-positivity qualification
in HV5 is therefore adequate.

Multiplying the weights by \(c>0\) multiplies \(V_X,S\) by
\(c^2\), \(T\) by \(c^4\), and the numerator of \(\nu\) by
\(c^2\). Hence \(\nu\), \(S/V_X\), normalized losses and the
fragmentation event in HV11 are invariant. The M0 consequence
\(V_a\le\mathfrak M\mathcal W(f)^2\) is exactly the same-mesh
M9 consequence, not an assertion of a pure-power normalization.

## 3. Independent fragmentation and the direction of the bound: HV6--HV12

For fixed finite \(K\), direct edge-weight factorization gives
\(\varphi^K=\varphi(\cdot\mid C_K)\), with every \(K\)-edge
held closed. Conditioning on another \(K\)-pattern may wire
some boundary vertices together. That wiring is at least the
all-closed partition.

The single-edge FK conditional open probabilities are
\(p_e\) for endpoints already connected and
\(p_e/(2-p_e)\) for separate endpoints. A common uniform
heat-bath construction is monotone in both other edges and
boundary identifications. Thus the outside-edge marginal
of the original FK law stochastically dominates the
all-closed conditional law.

Because all source weights are nonnegative, \(S\) is increasing:
merging distinct clusters of masses \(m,n\) adds \(2mn\).
Consequently
\[
\varphi S(\omega\setminus K)-\varphi^K S\ge0.
\]
The other term \(S(\omega)-S(\omega\setminus K)\) is
nonnegative pointwise. Adding the two definitions gives the
exact identity
\[
V_X-V_K=F_K+R_K,\qquad F_K,R_K\ge0.
\]
In particular direct clipping is a **lower** certificate.
Its outside-edge law must not be silently identified with
the new free deleted law. The proof never pays a factor
\(1/\varphi(C_K)\) in an estimate.

Sampling \(H\) and the original unweighted FK configuration
independently makes averaging over \(K_H\) legitimate.
This is exactly the experiment in HV8, giving HV9; it is
different from the source-biased joint experiment in HV20.

The mass identity HV10 follows by partitioning each original
cluster into its remaining components:
\[
M(C)^2-\sum_i m_i^2=2\sum_{i<j}m_im_j.
\]
If \(\max_i m_i\le(1-\eta)M(C)\), then
\(\sum_i m_i^2\le(1-\eta)M(C)^2\). A cluster mass at least
\(s\sqrt{V_X}\) therefore loses at least \(\eta s^2V_X\).
This proves the exact event lower bound HV12. Its probability
has not been estimated from below, and query count alone
does not imply this mass fragmentation event.

## 4. Actual restoration coefficient and finite response budget: HV13--HV19

At an absent actual edge \(e=\{u,v\}\),
\[
e^{\beta\sigma_u\sigma_v}
 =\cosh\beta(1+t\sigma_u\sigma_v),\qquad t=\tanh\beta.
\]
The normalized tilt gives HV14 with denominator \(1+tg_e\).
Condition on the absent-edge FK clusters. If \(u,v\) are
connected, \(\sigma_u\sigma_v=1\). Otherwise their two
distinct cluster signs survive in \(X^2\sigma_u\sigma_v\)
only through the two cross terms, contributing
\(2M(C(u))M(C(v))\). Thus
\[
\mu_0(X^2\sigma_u\sigma_v)
 =\varphi_0(C_eS+2A_e),
\]
and subtraction proves
\[
\mu_\beta X^2-\mu_0X^2
 =\frac{t}{1+tg_e}
       \{\operatorname{Cov}_{\varphi_0}(S,C_e)
                                  +2\varphi_0A_e\}.
\]
The factor two, the positive denominator and its \(g_e\)
all remain; this is not an unnormalized edge insertion.

The manuscript's finite induction proves the association
used here. Conditional on one edge, the remaining FK model
again has a fixed boundary partition. Induction gives
nonnegative conditional covariance for increasing functions.
The conditioned functions themselves increase in that edge,
and the outside law increases under its open wiring.
Their conditional means are therefore increasing in the
single Bernoulli variable. Total covariance proves the
remaining sign. Zero-parameter edges can be removed from
the active chain. Both \(S\) and \(C_e\) are increasing,
so each term in the displayed bracket is nonnegative.

For each actual history all queried edges are restored
exactly once, in the prescribed order. The same source
weights and original source denominator are kept. Telescope
the exact increments to obtain HV17. Since
\[
\frac{t}{1+t}\le\frac{t}{1+tg_{h,j}}\le t,
\]
one gets
\[
\frac{t}{1+t}\mathcal Q\le\Lambda\le t\mathcal Q,\qquad
\Lambda\ge\frac{2t}{1+t}\mathcal A.
\]
Combining \(\Lambda\le V_X\) with the first lower bound yields
the upper budgets in HV19. Initially allowing extended
nonnegative sums and then deducing their finiteness is valid.
This neither assumes nor proves \(E_\nu|K_H|<\infty\).
Dropping the covariance term would preserve the displayed
lower certificate but invalidate the upper comparison.

## 5. FK completion and its unavoidable square bias: HV20--HV27

The reviewer rebuilt the finite FK/parity coupling used in
this new experiment. For a fixed \(\omega\), the even cycle
space has size \(2^{|\omega|-|V|+k(\omega)}\). A parity
class with sources \(\{x,y\}\) is a translate of that space
if \(x\leftrightarrow y\), and is empty otherwise.
For \(x=y\) the boundary is empty without conditioning.

Under \(\widehat\varphi=(S/V_X)\varphi\), conditional pair
selection with mass
\(w_xw_y1_{\{x\leftrightarrow y\}}/S\) cancels the \(S\)
factor exactly. Its joint pair/FK law is
\[
\frac{w_xw_y}{V_X}\,
 1_{\{x\leftrightarrow y\}}\varphi(d\omega).
\]
The pair marginal is therefore \(w_xw_yG(x,y)/V_X\),
and uniform parity selection given the pair has the
actual two-source HT marginal.

Dividing the FK weight by the parity count cancels the
cluster factor and produces the local joint weight
\[
(p/2)^{|\omega|}(1-p)^{|E|-|\omega|}
1_{\{\eta\subset\omega,\ \partial\eta=\{x,y\}\}}.
\]
Given \(\eta\), all its edges are forced open; every
other edge is independently added with probability
\((p/2)/(1-p/2)=p/(2-p)=t\), not \(p\).

An actual terminal EX cylinder fixes only the queried
parities and its pair. Its unqueried parity law has
empty boundary and exactly the fresh vacuum weight
on \(E\setminus K_h\). The vacuum FK/parity coupling
therefore makes those edges an independent sample
from \(\varphi^{K_h}\). Queried zero edges receive
independent Bernoulli-\(t\) additions, while queried
odd edges are forced open. This proves all of HV20,
including the order of conditioning and the empty
diagonal history.

Hence the completed upper configuration has marginal
\((S/V_X)\varphi\), not \(\varphi\). Taking its \(S\)
expectation gives
\[
E S(\omega^+)=\frac{\varphi S^2}{V_X}
            =V_X+\frac{\operatorname{Var}_\varphi S}{V_X}.
\]
The lower configuration has mean \(\overline V\).
This reconstructs HV25 with the necessary **subtraction**
when solving for \(\Lambda\). Combining with
\(\mu X^4=3\varphi S^2-2\varphi T\) and
\(\mathcal E=3V_X\overline V-\mu X^4\) gives both HV26
identities, including \(3V_X\mathcal M=2\varphi T-\mathcal E\).

The two-vertex witness is exact. Under the original FK
law the edge is open with probability \(t\), so
\(S=2,4\) and \(V_X=2+2t\). The nonempty history has
probability \(t/(1+t)\), deleted variance two and
completion gain two. Therefore
\[
\Lambda=\frac{2t^2}{1+t},\qquad
\mathcal M=\frac{2t}{1+t},\qquad
\widehat\varphi(e\ {\rm open})=\frac{2t}{1+t}.
\]
The gap is \(2t(1-t)/(1+t)=\operatorname{Var}_\varphi S/V_X\).
An independent original edge instead contributes direct
clipping loss \(2t^2/(1+t)\). This verifies both the bias
and the distinction between the two joint experiments.
The finite witness is not asserted to be a scaling
counterexample.

## 6. Fixed-mesh passage to the prescribed critical free state

The reviewer checked the complete operative HC chain,
including the vacuum/parity construction HC13--HC16.
Its analytic input is only the already audited critical
zero-magnetization result used in HC11, without a rate.
The finite wired-boundary comparison HC10 implies that
original critical free FK clusters are finite almost
surely. Finite deletions and partial restorations have
couplings at most \(\beta_c\), so the same upper comparison
applies. No uniqueness theorem for a modified infinite
Gibbs state is presumed.

For fixed finite \(K\), the event \(C_K\) has probability
at least \((1-p)^{|K|}>0\). Passing its finite cylinder
ratios to the limit establishes
\(\varphi^K=\varphi(\cdot\mid C_K)\) at the infinite
free prescription. This lower bound is used only to
identify a fixed-\(K\) law, not as a uniform history
budget.

At fixed mesh \(W=\sum_xw_x<\infty\).
Thus \(S\le W^2\), \(T\le W^4\), \(A_e\le W^2\).
Truncating weights to \(U\) costs at most
\(2W\sum_{x\notin U}w_x\) in \(S\), and a constant
times \(W^3\sum_{x\notin U}w_x\) in fourth-order
quantities. For fixed \(U\), relations in \(S,T,S^2\)
require finitely many source vertices. For \(A_e\),
include the two fixed edge endpoints as well.
If none connects to a distant auxiliary boundary,
all needed relations are determined by the edge
configuration inside. HC10--HC11 uniformly bound
the exceptional event in larger free outer boxes;
the same bound holds for downward modified graphs.
This justifies the cluster expectation limits
needed for HV4, HV7 and HV15.

For each fixed ordered pair the finite terminal
history cylinders converge and the limiting mass
is one by HC17--HC19. On the countable terminal
history space this implies total-variation convergence:
keep a finite set with limiting mass \(1-\varepsilon\),
use pointwise convergence there, and then normalization.
The endpoint mixture is separately controlled by
\(w_xw_yG(x,y)\le w_xw_y\) and total mass \(W^2\).
Its variance normalizer tends to the positive
fixed-mesh \(V_X\). There is no uniform moving-source
completion assertion.

For fixed pair and history, only finitely many Bernoulli
edges are added to the fresh deleted graph. A bounded
cylinder \(F\) remains a cylinder after such additions.
Truncate to finitely many endpoint/history triples,
pass those laws, then remove the truncation with
boundedness of \(F\). On the right of HV20,
the source-truncated cluster argument also handles
\(SF\). Equality on cylinders determines the upper
law; monotone class extends it to all bounded
measurable \(F\), including the fixed-mesh bounded
cluster observables. This proves HV20--HV26 in
the specified state without an infinite uniform
cycle-space measure.

HV9 and HV17--HV19 can instead be integrated directly
after proving each infinite fixed-\(K_h\) identity.
All terminal histories are finite almost surely,
and Tonelli applies to the nonnegative restoration
sums. Their finite variance budget is a conclusion.
At no point is the fixed-mesh \(W\) used as a bound
uniform in \(a\), or the mesh limit exchanged with
a fixed-source history tail.

## 7. Paid microscopic certificate and its exact limitation: HV29--HV32

An NN edge in \(\mathbb Z^3\) has ten distinct other
edges incident to its endpoints. The FK conditional
open probability is at least \(t\) and the closed
probability at least \(1-p\), even after partial
conditioning. Successive conditioning gives
\(\varphi(\mathcal I_e)\ge t(1-p)^{10}\).
At a finite boundary there are fewer constraints,
which only improves this lower bound.

On \(\mathcal I_e\), the two endpoints form one
isolated two-vertex cluster. If that edge is deleted,
its square loss is exactly \(2w_uw_v\).
Adjacent such events are incompatible; disjoint
realized events are distinct original clusters.
Their losses add pointwise, proving HV30 with
\(c_\beta=2t(1-p)^{10}\). This is a genuine
unconditional finite-energy lower certificate.

Its aggregate size is nevertheless bounded by
\[
\sum_{\{u,v\}\in E}w_uw_v
 \le 3\sum_xw_x^2
 \le24b_a^2a^{-3}\mathcal W(f^2).
\]
The first coefficient follows from degree six and
\(2w_uw_v\le w_u^2+w_v^2\); the second uses
\((1+a^{-1})^3\le8a^{-3}\) lattice points per
unit source cube. For the target normalization
the exponent is \(3-2\Delta>0\).
Thus this particular certificate vanishes; it is
not an upper bound on \(\Lambda\). A lower variance
is needed only when turning that statement into
a normalized vanishing claim.

Finally the exact SP positive remainder is valid
before its quantitative M0 bound is invoked.
For distinct labels this is SP9, and for collisions
it is the separate cancellation SP11.
Their nonnegative weighted source sum gives
\(\mathcal E=3V_X\overline V-\mu X^4\ge0\).
Hence
\(B_a\ge\Lambda_a/V_a\ge\mathcal F_a/V_a\)
in HV32 holds without M0. The extra asymptotic
agreement uses exactly M0, \(q_a\to0\) and the
variance lower bound. No Gaussian-law conclusion
is extracted from one fourth-moment comparison.

## 8. Actual source scope and final boundary

All operative inputs were already reviewed within the
unit. This audit used their complete relevant arguments,
not PASS labels or directory summaries.

| Input | Fixed baseline blob | Reviewer reading for HV |
|---|---|---|
| HC, source-completion-response.md | de235532c1b5d48235e7fd14d65fe9a983cb76ff | LF55--544 continuously, read as 55--249, 250--331 and 332--544; finite FK/parity coupling, critical finite-cluster passage, source toggle, completion and exact terminal law. HC21--22 were read but their differentiated tails are not used. |
| SP, source-pair-response.md | eb56daf5ed8006712e83bbf71421c4c724e27535 | LF1--550 continuously; exact first-pair kernel, zero-query/diagonal convention, critical fixed-source passage, distinct/collision positive remainder, complete physical variance identity and error. |
| M, moment-transfer.md | 7bb8d3ce97680dc8e090ef863e077c9bf85d811e | LF1--110; exact original-mesh bump/envelope bound and its complete box-cover proof. |
| HV main | 99b0029106be4eb5947901f1f1bb2f0f85c8b51f | All 719 LF, every theorem, proof, source and failure paragraph. |
| HV handoff | 2e4165cdc93f305e439fe0322a46342fb6c4ede6 | All 168 LF; freeze identity, law distinctions and review obligations. |

No new DS, HS, PV derivative theorem or peer result was
adopted by this review. The finite association and
coloring calculations used here were reconstructed
explicitly. The review reuses HC11's already audited
ADCS analytic premise; it does not claim a fresh
complete ADCS, FKG or Edwards--Sokal paper read.
The main's exact partial primary-source reading
statements are preserved as the author's statements,
not relabeled as this reviewer's external reading.

The three experiments stay separate: independent
unweighted clipping, free absent-edge restoration,
and source-square-biased completion. Their distinctions
are sufficient for every displayed inference.
No mathematical correction is needed.

The author should read this entire review and record
a status-only update linking this exact review and
the reviewed freeze. All source, limit and failure
paragraphs must remain. The new positive macroscopic
fragmentation/restoration estimate is still unpaid,
as are the original normalization, full real-mesh
limit, non-Gaussian amplitude and complete OS,
Ward and finite-admissible Möbius conclusions.
