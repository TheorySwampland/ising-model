# MH handoff: outside FK feedback under the actual source history

**Unit:** Ising 3.3.10.  
**Batch:** 15, 2026-10-12.  
**Author:** /root/variance_loss.  
**Status:** full nonauthor review **PASS**, no correction requested;
mathematical freeze unchanged apart from status and review provenance.

## 1. Exact deliverable and independence

The complete proof is
[work/macroscopic-history-loss.md](../work/macroscopic-history-loss.md).
Its mathematical freeze has:

| Identity | Value |
|---|---|
| Git blob | 1a9826ab4e4e3b6176db88bfb4d6853696000e15 |
| Bytes | 36,990 |
| LF | 876 |
| CR | 0 |
| SHA-256 | 1d7991b20cb543b5c60fc9b87f65d490e873ef8d22e06cb7efa646f60fda1294 |
| Complete mathematical range | MH1--MH34, including all prose and sources |
| Read baseline | 130f3e61688ddd472afa8d188106836ecd306800 |
| Fixed owned tree | 693ed8d0d70b38c687e1b3cd7775e3e4810446ca |

The author read all 876 final lines back continuously in the
ranges 1--250, 251--500, 501--750, and 751--end.
The preceding draft was also read in full. The intervening
author corrections made partial-sum bounds explicit, retained
the exact negative completion-variance correction, and clarified
which identities pass at a fixed prefix. No simulation or
numerical finite-size evidence is offered.

These checks are author verification, not an independent PASS.
Root supplied the task scope and encouraged completing the
outside response after receiving the branch's formula; root
supplied no derivation. The author did not read the batch-15
CS or GG mathematical drafts before this freeze. The subsequent
CS nonauthor review is a separate task.

## 2. New result: the outside response has a positive prefix sum

For deterministic \(K\), write \(\varphi^-\) for the fresh
\(K\)-deleted FK law and \(\psi\) for the outside marginal
of the original FK law. The response is exactly
\[
 R_K=\psi S-\varphi^-S,\qquad
 S=\sum_C\left(\sum_{x\in C}w_x\right)^2.
\]
The original \(\nu\) is still the SP/HV ordered-pair
complete-history law with all zero queries and the original
source denominator.

MH6--MH8 give the exact outside density
\[
 d\psi=\frac{D_K}{\varphi^-D_K}\,d\varphi^-,
 \qquad
 D_K=\sum_{A\subset K}t^{|A|}
       1_{\{\text{each outside cluster meets }\partial A
                                                       \text{ evenly}\}}.
\]
Its finite-\(K\) bounds identify the infinite law; they are
not integrated as an estimate exponential in the history size.

For a deterministic enumeration of the outside edges, condition
the original and deleted FK laws on the same actual outside
prefix. Open prefix edges identify their endpoints; closed
ones are removed. The remaining actual edge copies retain
coupling \(\beta\), and weights at identified vertices add.
Denote by \(G_j^+\) and \(G_j^-\) the current-edge correlations
in these upper/lower quotient spin models, with that edge
still present. Let \(d_j\) be the actual variance loss from
deleting that edge from the lower conditional graph.

The complete finite Doob/Bayes calculation is MH12--MH15:
\[
 R_K=\sum_jE_\psi
       \left[\frac{G_j^+-G_j^-}{1+G_j^-}\,d_j\right],
 \qquad
 \frac12Q_K^{\rm out}\le R_K\le\frac1{1+t}Q_K^{\rm out},
 \qquad Q_K^{\rm out}\le2V_X,
\]
where \(Q_K^{\rm out}=\sum_jE_\psi[(G_j^+-G_j^-)d_j]\).
The expectation retains the exact upper prefix probability.
The realized Doob increment can be negative; its conditional
mean in the displayed decomposition is nonnegative.

The statement “no \(|K|\) loss” is precisely the uniform
coefficient comparison and this finite response budget.
It does not compare conditional correlations with original
unconditioned ones and does not supply a lower amplitude.

## 3. A fresh FK source-mass lower certificate

In the lower prefix graph with the current edge additionally
deleted, let \(\alpha_j\) be the expected product of the two
endpoint cluster masses, restricted to distinct clusters.
In an independent upper prefix sample, let \(b_j\) be the
probability that these endpoint vertices are connected but
become disconnected after clipping every \(K\)-edge.
MH18--MH20 prove
\[
 d_j\ge\frac{2t}{1+t}\alpha_j,\qquad
 G_j^+-G_j^-\ge b_j,\qquad
 R_K\ge\frac{t}{1+t}\sum_jE_\psi[b_j\alpha_j].
\]

MH21 uses the actual upper outside cluster partition.
If its two endpoint classes are distinct but connected by
a path of at most \(L\) edges in the quotient made from \(K\),
then the conditional probability of reconnecting them is
at least \(t^L\). With the corresponding conditional
outside probability \(\chi_{j,L}\),
\[
 R_K\ge\frac{t^{L+1}}{1+t}
                         \sum_jE_\psi[\chi_{j,L}\alpha_j].
\]
The cost depends on the chosen short path length, not on
prescribing the entire queried history.

MH27--MH28 further give a normalized sum of products of
conditional probabilities for two source masses at least
\(s\sqrt{V_X}\). This sum is finite by the proved budget.
Its positive macroscopic lower limit remains unproved.

## 4. Infinite state and original-history consequences

Section 6 first fixes a physical mesh, finite \(K\), a
finite outside prefix, and finite source truncation.
HC's original critical finite-cluster result pays the
nonlocal cluster-observable limit. Fixed positive prefix
probabilities allow conditional passage; no bound uniform
in prefix length or mesh is claimed.

The bounded density on each fixed-\(K\) outside space then
transfers the lower conditional-expectation martingale
convergence to \(L^1(\psi)\). This proves the entire
countable positive sum inside the original infinite state.
Tonelli averages it over the actual a.s. finite completed
histories, without a mean query count. The mesh limit comes
last; no moving-source completion tail is assumed.

MH25--MH26 yield
\[
 B_a\ge\frac{\Lambda}{V_X}
       =\frac{\mathcal F+\mathcal R}{V_X}
       \ge\frac{\mathcal F}{V_X}
                       +\frac{\mathcal Q^{\rm out}}{2V_X}.
\]
The nonnegative SP remainder supplies the first inequality
without M0. The completion identity from HV25 still has
its negative \(\operatorname{Var}_\varphi(S)/V_X\) correction;
that different biased law is not substituted anywhere.

## 5. New obstruction and remaining work

MH29 exactly calibrates a plaquette with one deleted edge:
\(R_K=tF_K>0\). Observing the source-support edge first makes
the first term of MH13 exhaust \(R_K\), confirming the
denominator. This example says nothing about a general
uniform comparison between \(R_K\) and \(F_K\).

MH30--MH33 give a finite NN cycle family with original
variance bounded uniformly in \(N\), and original one-edge
deletion loss \(O_\beta(N^{-1})\). A prefix opening the two
long side paths makes that conditional deletion loss \(2tN\).
Its exact upper prefix probability is
\[
       \frac{t^{2N-2}(1+t^2)}{1+t^{2N}}.
\]
The resulting weighted contribution vanishes. This is a
new obstruction to a statewise transfer of original M0;
it is not a three-dimensional critical counterexample.
MH34 records the actual unconditioned DS9 estimate and
the precise point where it stops applying to wired prefixes.

Positive limiting \(\mathcal Q^{\rm out}/V_X\), fresh
conditional macroscopic mass, and any useful comparison
between outside response and direct fragmentation remain
unpaid. A source-weighted multiscale bound must retain the
same prefix law, not replace it with another temperature
or an independently chosen wired graph.

The manuscript gives exact source blobs and actual reading
ranges, plus narrow primary-source screening records.
No peer theorem, augmented-current reverse bound, planar
critical estimate, exponent, normalization, stress/Ward
matching, OS/clustering result, or Möbius/SCT conclusion
is newly adopted. The full original problem remains open.

## 6. Independent review completed

[The full MH nonauthor review](../work/macroscopic-history-loss-review.md)
by /root/gram_response gives **PASS** for all MH1--MH34, the complete
876-LF main including its sources and failure records, and this
handoff's 188-LF mathematical-freeze version.

| Review identity | Value |
|---|---|
| Git blob | 50d392284cd4d9df9b257c3a17f9844662a659a0 |
| Bytes / LF / CR | 29,918 / 709 / 0 |
| SHA-256 | 84365f582abea49537cf8af343f127c3e135272075bc95da6f322a6e8e8def4d |
| Reviewed main freeze | 1a9826ab4e4e3b6176db88bfb4d6853696000e15 |
| Reviewed handoff freeze | c17a72a17ed1b348d3d422ebae57bdda9a80c5dd |

The author read that review completely in LF1--250, 251--500 and
501--709 after its final identity was supplied, and found no issue
requiring a review correction. The main changes only its opening
status and adds Section 11; its Sections 0--10 are byte-identical
to the mathematical freeze. This handoff changes only its opening
status and appends the present review record. No mathematical
statement or assumption was changed in either file.

Both authors froze their own mathematical branches before opening
the other's draft. After the MH freeze, this author separately
completed the full independent
[CS review](../work/cubic-stress-response-review.md), covering all
CS1--CS33 and the 887-LF CS main. That review has blob
79c0875fb171ec2fdebfeb3a37318f2dcdd30d06,
34,073 B / 712 LF / 0 CR, and was completely read back.
It is a distinct review of a distinct proof, not another vote on MH.
Neither review establishes the still-unpaid macroscopic amplitude
or the complete original scaling-limit target.
