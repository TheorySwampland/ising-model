# Complete independent review: actual FK prefix variance localization

Unit **Ising 3.3.8**, batch **16**, 2026-10-12 UTC.
Reviewer: **/root/audit_response**.
Mathematical author: **Lacia / /root/audit_scale**.
Decision: **PASS** for PT1–PT26, with the explicit retained-input and
conditional-positive-response scopes stated in the main. No amendment
to the frozen mathematical manuscript is required by this review.

## 1. Exact object, independence, and source reading

I read the complete frozen
[prefix-variance-localization-batch-16.md](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/prefix-variance-localization-batch-16.md):
all nine sections, PT1–PT26, all proofs, the history and source limits,
the final unpaid requirements, and the source/provenance table.
The reviewed object is:

- **23,260 UTF-8 bytes; 512 LF**;
- SHA256 **a54e7c34033bad2cbbf87592c8181e51eff45b2119477cfa78703b653c84d621**.

I did not form the exponential moment, conditional-future identity,
stopping argument, or certificate-tail deduction. Before the author
freeze, root instructed me to prepare the existing MH interfaces
without helping form the new proof. I followed that separation and
recorded the prior reading in
[mh-interface-reading-batch-16.md](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/msg/mh-interface-reading-batch-16.md).
The short advance description was not used as evidence. I began the
complete PT review only after receiving the frozen path and hash.
Root's reading for integration and its request that the author state
PT26 are separately disclosed formation roles, not this independent
review vote.

The actual immutable source retrieval for the MH preparation was
remote main **2a9b9ecdc6beac08f1381fe39676c4357a057a30**, through the
GitHub plugin. The earlier comparison with the main's initial pin
e2b23524f92a8807ac1993f75d6ca8f174e81fa8 showed no change to this MH
source; in particular its blob below is the blob cited by PT.

| Source | Actual personal reading used here | Exact Git blob |
| --- | --- | --- |
| [MH main][MH] | Complete 914-LF current main, including MH1–MH34, both examples, source scope, and later review record. | `b6c3f672efa74661a22e5d0118b1b03fe135aea2` |
| [MH nonauthor review][MH-review] | Complete 709-LF review, including its independence and antecedent limitations. | `50d392284cd4d9df9b257c3a17f9844662a659a0` |
| [NI main](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/information-response-batch-14.md) | Model/source scope at LF20–62, positive-source Wick/envelope passage through NI24 at LF285–309, and complete Section 8 at LF767–871, including NI55–NI61. This is not a new full NI review. | `69b5a5f906a88ad84532d915b7d74522332c8b13` |
| [NI review](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/msg/review-information-response-batch-14.md) | Antecedent scope at LF33–55, NI24 check at LF97–110, and complete Section 8 at LF276–324. This is not a claim to have newly read that whole review. | `08648b8614d852aa41298976f3635555f2f670f4` |

The source preparation records the successful byte/blob checks and a
separate unsuccessful retrieval of MH's older mathematical freeze.
I do not turn that failed retrieval into a claim of comparing the old
and current MH bytes. The current complete MH proof, at the displayed
retrievable blob, is what I personally read and use.

This vote verifies the **complete new PT deduction**. Positive-source
Wick domination, the critical free FK finite-cluster passage, and the
proper original EX history construction are adopted from the specified
NI/MH antecedents with their retained source scope. I have not newly
reopened all their primary papers or the complete HV/SP ancestry.
BCR, MWA, and ER supply no premise of the stopping proof, and this vote
does not recertify them. An explicit adopted theorem is not replaced
by an unproved scale-uniform hypothesis in the argument below.

## 2. PT1–PT6: original probability and the exponential moment

The source is fixed, nonnegative, nonzero, and independent of the
history and fresh FK sample. Free zero-field cluster coloring gives

\[
S=E[X^2\mid\omega],\qquad E_\varphi S=V.
\]

The denominator in the prior is correct: summing PT2 over the proper
history law and ordered source pairs gives
\(V^{-1}\sum_{x,y}w_xw_yG(x,y)=1\). The diagonal has the stipulated
empty history. Keeping zero queries in K is necessary for the actual
deleted graph, and is explicitly retained.

The fresh upper sample has law \(\varphi\), independently of that
history. Its outside marginal \(\psi\) and the freshly deleted law
\(\varphi^-\) are not interchangeable. The former evaluates the
clipped source mass under original edge probabilities; the latter is
the actual deleted Ising/FK model. In particular there is no
\((S/V)\varphi\) completion bias in PT. The MH/HV loss splitting in
PT4 keeps these two laws and the original denominator.

For the retained Wick input PT5, apply conditional Jensen to the
nonnegative variable X squared, with the FK configuration fixed:

\[
S^m=(E[X^2\mid\omega])^m
       \le E[X^{2m}\mid\omega].
\]

Thus every moment of S/V is bounded by \((2m-1)!!\). Positive termwise
summation, including the m=0 term, gives

\[
\sum_{m\ge0}\frac{\lambda^m}{m!}(2m-1)!!
 =\sum_{m\ge0}{2m\choose m}(\lambda/2)^m
 =(1-2\lambda)^{-1/2},\qquad 0\le\lambda<1/2.
\]

This checks both the exponent's normalization and the convergence
range in PT6. The proof uses the momentwise Wick theorem explicitly;
it does not infer coefficientwise moment bounds merely from a
pointwise comparison of moment generating functions. No sign of a
sixth or higher cumulant is required. The constants are independent
of graph, source, its amplitude, and temperature in the stated finite
ferromagnetic setting.

## 3. PT7–PT11: adaptive prefixes and the same conditional graphs

At any fixed depth, a deterministic adaptive rule selects its next
edge from the labels and bits already observed. Consequently a
realized prefix is exactly its displayed finite-bit cylinder: the
choice of labels supplies no additional restriction on unseen bits.
Both upper and lower conditional laws therefore use the same
cylinder. A random seed can first be fixed, since it is independent
of the FK sample. Conditioning on that seed leaves all constants
unchanged, so subsequent averaging is legitimate.

Closing the observed zero edges and contracting the observed one
edges gives the usual zero-field FK quotient. Only the lower graph
also deletes K. Source weights aggregate at contracted vertices;
parallel copies and loops have their specified FK roles. No closed
FK observation imposes opposite spin signs, and no parity-history
spin posterior is being used.

For a fixed prefix the lower remaining outside law is stochastically
dominated by the upper outside marginal. This follows either by the
ordered FK coupling or by restricting MH's increasing density to
that prefix and using association of the lower quotient law. The
functional S minus is increasing because all source weights are
nonnegative. Pointwise clipping also gives S minus at most S. Hence
the two distinct steps in PT8 are justified:

\[
 A_j\le Q_j\quad\hbox{by the two-law order},\qquad
 Q_j\le B_j\quad\hbox{by pointwise clipping under the upper law}.
\]

B is the original upper conditional source variance. A is the lower
conditional variance, not an upper-law martingale. These conditional
laws are zero-field, so no conditional mean-square term is missing.

For the still-present selected edge, the Edwards–Sokal relation is
\(r=p(1+G^-)/2\), and similarly for s. The open-probability bounds
remain valid for contracted endpoints and parallel edge copies. A
loop has d=0 and correlation difference zero. The fresh lower law
with that edge closed is the further-deleted law giving U zero.
Its two possible conditional means satisfy U one at least U zero.

On the fixed prefix, the next lower conditional mean is exactly U
zero or U one, even though the next label was adaptively selected.
Therefore

\[
E_\psi[A_{j+1}-A_j\mid\mathscr F_j]
 =(s_j-r_j)(U_{j,1}-U_{j,0})
 =\frac{G_j^+-G_j^-}{1+G_j^-}d_j.
\]

This verifies the sign, denominator, and one-stage shift in PT10–11.
It is the predictable conditional drift that is nonnegative; the
individual realized increments can have either sign.

## 4. PT12–PT15: the conditional future, including an infinite scan

Q is a martingale under \(\psi\), so subtracting the preceding
drift yields PT12 for the nonnegative process C=Q−A. On a finite
graph both conditional means equal S minus after the final outside
edge. Conditional telescoping thus gives PT13, not only the total
mean response at j=0.

For the infinite case, fairness has the required measure-theoretic
strength. For any outside edge e, the event that it is selected at a
particular finite stage, and its bit on that event, are observable
at that stage. Fairness on every answer sequence makes the countable
union of these events the whole space. Thus every outside bit is
measurable in the limiting observation field, which is precisely the
outside configuration field.

At fixed summable source and fixed finite K, S minus is bounded by
W squared. Lower-law martingale convergence gives A tending to S
minus in L1 of the lower law. The density in PT14 is bounded above
by a finite constant depending on this fixed K, so the same L1
convergence holds under \(\psi\). Also Q tends to S minus in L1 of
\(\psi\). Hence C tends to zero there.

More explicitly, telescoping to horizon n gives

\[
E_\psi\!\left[\sum_{k=j}^{n-1}q_k\mid\mathscr F_j\right]
 =C_j-E_\psi[C_n\mid\mathscr F_j].
\]

The final conditional term tends to zero in L1. The sum on the left
is increasing because the q terms are nonnegative. Conditional
monotone convergence therefore identifies its limit as C, proving
the full conditional equality PT13. There is no need to assert that
B converges to S: the K bits remain unobserved, and the manuscript
correctly avoids that assertion.

The bound \((1+t)^{|K|}\) is used solely for this fixed-K convergence
and identification. It is never integrated over the history law or
claimed to be uniform in K.

For a stopping time, the event that tau equals j belongs to
\(\mathscr F_j\). Multiplying PT13 by that event and summing yields
the equality in PT15 by Tonelli. Its inequality follows termwise
from C at most B and

\[
E_\psi[\mathbf1_{\{\tau=j\}}B_j]
 =E_\varphi[\mathbf1_{\{\tau=j\}}S].
\]

This step preserves the original upper outside marginal exactly.
It remains valid for an unbounded stopping time with a positive
probability of being infinite. The argument has actually established
the conditional-future budget needed for stopping; a total expected
budget by itself would not imply it.

## 5. PT16–PT19: maximal tail and the first excessive prefix

Conditional Jensen gives H at least exp(lambda Z). The maximal
inequality for the nonnegative H martingale at a finite horizon,
followed by increasing horizons and PT6, gives

\[
P(Z^*>R)\le(1-2\lambda)^{-1/2}e^{-\lambda R}.
\]

At lambda=1/4 the prefactor is square root two, as stated. This
reasoning applies directly to the outside filtration and does not
require eventual revelation of K or a finite expected observation
count.

The strict first crossing in PT17 is a genuine stopping time. At
stage j the event j less than tau is known from the current prefix,
so retaining that stage is predictable for the next query. The query
that creates the first excessive prefix was selected at the previous
stage and is retained. Its pre-query conditional variance still
satisfies B at most RV. This indexing agrees with the response
summands and with the discarded tail beginning at stage tau.

Summing conditional expectations on the disjoint events tau equals
j gives exactly

\[
E_\varphi[Y;\tau_R<\infty]
 =E_\varphi[Z_{\tau_R};\tau_R<\infty].
\]

The crossing event equals the event that the countable supremum
exceeds R. The nonnegative tail integral then gives
\(\sqrt2(R+4)e^{-R/4}\), including the R times tail-probability
term; no overshoot bound is assumed. PT15 therefore pays the entire
discarded response. Also R_K is at most V because the clipped mass
under the original law is at most S. This independently justifies
the minimum with one in eta. The resulting PT19 is uniform in finite
K, source, original variance, and allowed fair adaptive scan.

## 6. PT20–PT23: the exact two-cluster certificates and constants

In the further-deleted lower quotient, distinct endpoint clusters
obey twice their source-mass product at most the sum of their two
squared masses, and hence at most the full S minus. Taking that
fresh conditional expectation gives twice alpha at most U zero.
Together with U zero at most A and d=A−U zero, PT21 follows from
the retained-stage bound on B. This argument uses the actual joint
two-cluster mass, not a product of separately averaged endpoint
fields.

The adopted MH inequalities are

\[
d_j\ge\frac{2t}{1+t}\alpha_j,\qquad
G_j^+-G_j^-\ge b_j\ge t^L\chi_{j,L}.
\]

Combining them with \(1+G_j^-\le2\) gives exactly

\[
(G_j^+-G_j^-)d_j\le2q_j,\qquad
b_j\alpha_j\le\frac{1+t}{t}q_j,\qquad
\chi_{j,L}\alpha_j\le\frac{1+t}{t^{L+1}}q_j.
\]

These are pointwise prefix inequalities, so multiplication by the
discarded-stage indicator, nonnegative summation, and PT19 prove
all three constants in PT23. The b and chi factors use the actual
upper conditional law, with the current edge still in its proper
role. Alpha uses the fresh further-deleted lower law. No substitution
of a source-conditioned completion occurs. The length cost is
retained for each fixed L, and no budget for an unweighted sum of d
or alpha is asserted.

## 7. PT24–PT25: genuine infinite source and original history average

The displayed Gaussian normalizer is the original critical variance,
fixed before both history and FK sampling. At each real N at least
four the weights are nonnegative and summable, the normalizer is
positive and finite, and V is exactly one. None of these facts
requires a pure power amplitude or an integer scale.

I checked the order and role of the limiting steps. First fix the
scale, finite K, finite prefix, and finite source support. The
retained MH critical FK argument makes source-cluster partitions
converge through free boxes: failure of a finite auxiliary box to
determine the relevant partition requires a relevant vertex to
connect to its boundary. The adopted critical finite-cluster input
pays this error. A specified prefix has probability bounded below
by the displayed finite-energy product, so its fixed conditional
version also passes. The deleted and further-deleted models use
the same argument and their prescribed laws.

For a summable source, the deterministic error bounds
\(2WW_{\rm tail}\) for squared cluster masses and cluster products,
and \(2mW^{2m-1}W_{\rm tail}\) for the spin moment, are valid.
They suffice to restore the complete source at this fixed scale.
Passing moments and coloring, then using nonnegative series, gives
PT6 with the actual limiting V. W is not treated as uniform in N.

A fixed-depth adaptive answer tree has finitely many possible edge
labels after the independent seed is fixed. The preceding argument
therefore treats every needed fixed adaptive prefix. Only after
constructing the infinite laws does the proof complete the fair
countable scan, prove PT13 by martingale convergence, and sum the
fixed stopping-time events. It never claims that a moving stopping
time or an entire finite-box response series is a cylinder observable.

Finally, the retained original EX construction gives a proper
countable history mixture with finite K almost surely at every fixed
scale. Each fixed-K result uses the unchanged source and denominator.
The constants in the final tail estimates do not contain the size
of K. They can therefore be averaged under exactly
\(\nu_N\otimes\varphi\) by Tonelli, without an expected history or
scan length assumption. Any scan selected after fixing the history
is covered by the same uniform allowed-rule estimate. The probability
and response statements in PT25 hold for every real N in the stated
range; inserting a deterministic R depending on N does not exchange
any limits or change a probability law.

## 8. PT26 and the mathematical boundary of this vote

If a separate result gives a uniform outside-response floor delta on
a specified family of scales, eta tending to zero permits choosing
one finite R(delta), independent of scale, with eta at most delta/2.
PT25 then retains at least delta/2 of that response. PT8 and PT21
bound the upper, lower, and further-deleted source variances on
exactly those retained stages. Conversely, positivity of the omitted
terms makes a retained-response floor a full-response floor. This
checks the stated equivalence up to its constant and all quantifiers
in PT26.

The existence of delta is not proved. A floor on total variance loss
alone need not be an outside-response floor, since fragmentation may
carry it. The tail is absolute in the original V normalization; if
one divides by a vanishing response to make a response-weighted
probability, the relative error is eta divided by that response.
Uniform relative localization in that regime is not a conclusion.

The new result pays the probability of excessive conditional source
variance under the actual MH prefix law. It does not restore
translation invariance to contracted graphs, prove balanced cluster
masses, recover an unconditioned small-edge bound, or supply a
positive macroscopic certificate. It also does not establish the
fixed power normalization, constant amplitude, full-sequence field
law, non-Gaussianity, OS clustering, or Möbius covariance required by
the original problem. Those stated remaining boundaries are correct.

**Final decision: PASS for the complete new PT1–PT26 deduction at the
specified frozen hash and scope.** No author-file change is requested.
This review is independent of the author's formation work and is not
an inherited vote on MH, NI, or their primary antecedents. Verification
used exact algebra, probability arguments, and text/identity checks;
no simulation, numerical mathematical checker, formal prover, forum
post, remote commit, or peer-unit edit was performed.

[MH]: https://github.com/TheorySwampland/ising-model/blob/2a9b9ecdc6beac08f1381fe39676c4357a057a30/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/macroscopic-history-loss.md
[MH-review]: https://github.com/TheorySwampland/ising-model/blob/2a9b9ecdc6beac08f1381fe39676c4357a057a30/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/macroscopic-history-loss-review.md
