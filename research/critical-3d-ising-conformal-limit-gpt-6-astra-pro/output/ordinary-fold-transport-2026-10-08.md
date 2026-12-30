# Collective resampling and same-source transport

Research date: 2026-10-08 (Asia/Shanghai). Unit: **Ising 3.3.1**.

The original ordinary-fold route now has an exact common-record
resampling experiment and an explicit loss budget. A separate exact
same-source decomposition shows which parts of the fourth deficit
the retained connector omits. The earlier finite paired counterexample
is repaired by crossing and nested pairings on that line, provided
the summed quartets share one first reveal. None of these results
supplies the required positive collective amplitude in the critical
three-dimensional boxes.

The [original problem](../input/problem.md) is unchanged.
**O1–O5 remain open.** The [plan](../input/research-plan.json),
[status](status.md) and [ENTRY](../ENTRY.md) retain the fixed
normalization, full field law and moments, non-Gaussianity, final
OS requirements and full conformal covariance as separate obligations.

## 1. The same original quantity

Keep \(V_R=E M_{w_R}^2\), \(\delta_R=-\kappa_4(M_{w_R})/(2V_R^2)\),
and the original ordinary-fold certificate
\[
\Gamma_R=\limsup_{n\to\infty}\frac{\max_\eta I_{n,R,\eta}}{V_R^2}.
\]
The finite maximum is over deterministic reveal orders chosen before
allocation bits are sampled, at fixed \(R\). The [OF theorem](../work/ordinary-fold-connector-defect-interface.md)
gives \(\delta_R\ge4b_\beta\Gamma_R\).
The [MS theorem](../work/ordinary-fold-mesoscopic-source-separation.md)
removes distances below a diverging sublinear cutoff at additive
\(o(1)\) cost; the [FCB theorem](../work/ordinary-fold-record-source-separation.md)
removes a fixed macroscopic distance at cost
\(C\delta_R\varepsilon^{\gamma/3}\) only on its named record set.
Those quantifiers and original denominators remain intact.

## 2. Two completions of one actual record

For pivot \(i\), let \(X_i(A)\) and \(Y_i(A)\) be its retained
plus- and minus-color connector sums, with the pivot removed.
For a deterministic revealed set \(T\), the [CR proof](../work/ordinary-fold-conditional-resampling.md)
defines
\[
\Phi_i(T)=E_{\pi_n}\!\left[E(X_i\mid A_T)E(Y_i\mid A_T)\right].
\]
Sample \(A_T\) from its actual marginal, then independently complete
the two allocations under that same conditional law. Their joint
density relative to \(\pi_n\otimes\pi_n\) is
\[
\frac{\mathbf1_{\{A_T^1=A_T^2\}}}{\pi_{n,T}(A_T^1)}.
\]
The resulting \(E[X_i(A^1)Y_i(A^2)]\) equals \(\Phi_i(T)\)
exactly. The inverse marginal factor keeps the correct record
distribution. No current source law or physical-replica law is
identified with this conditional-copy experiment.

Choose a finite deterministic source-scale pivot set \(P_R\),
reveal it first, and average its order using independent uniform
priorities. The exact average is
\[
\mathcal A_{n,R,P}=\int_0^1
\sum_{i\in P_R}E_{T\sim{\rm Ber}(t)\text{ on }P_R\setminus\{i\}}
\Phi_i(T)\,dt.
\]
It retains all pivots and ranks. Positivity of later terms gives
\(\max_\eta I_{n,R,\eta}\ge\mathcal A_{n,R,P}\).
Thus
\[
\delta_R\ge4b_\beta\Gamma_R
\ge4b_\beta\limsup_n\frac{\mathcal A_{n,R,P}}{V_R^2}.
\]
All operations are finite before the fixed-\(R\) outer limsup.
Neither the conditional law nor the integral is exchanged with
an infinite allocation limit. The same MS source-separation error
passes through the average without an additional factor for the
number of pivots.

A positive all-tail liminf of this resampling integral would
suffice. It is not known to follow from positive optimized
\(\Gamma_R\). No fixed-width reveal-density window is established;
the integral's mass may concentrate near an endpoint or in a
shrinking interval.

## 3. The conditional loss is explicit and has no automatic sign

Adding a revealed coordinate \(j\) changes \(\Phi_i\) by
\[
E\!\left[p_{j,T}(1-p_{j,T})
\Delta_{j,T}X_i\,\Delta_{j,T}Y_i\right].
\]
Differentiating the finite Bernoulli polynomial and integrating
with weight \(1-t\) gives
\[
\mathcal A_{n,R,P}\ge
[\mathcal S_{n,R,P}-\mathcal N_{n,R,P}]_+.
\]
Here \(\mathcal S=\sum_i EX_i\,EY_i\), and \(\mathcal N\) is
the explicitly defined integrated negative part of the displayed
conditional increment products. A useful lower estimate must
control this combined expression before the outer limsup.
Separate limsups of its two terms cannot simply be subtracted.

The lack of a sign is substantive. In a six-vertex uniform
ordinary-fold example, adding a bridge vertex changes the
same-source retained connector from \(2c^2\) to
\(2c^2(1-c^2)\), where \(c=\tanh(2\beta)\).
The bridge can join the two clusters that the retained event
requires to remain separate. Allocation FKG therefore does not
imply the needed monotonicity for this connector.

The [complete independent CR review](../work/review-ordinary-fold-conditional-resampling.md)
and [source record](../input/sources/ordinary-fold-conditional-resampling.json)
bind all identities, constants, restrictions and finite examples.

## 4. What the same-source fourth deficit contains

The [AP proof](../work/ordinary-fold-all-pair-transport.md) makes
the omitted terms explicit. Under the stated OF degree/rung
bounds, at every deterministic order,
\[
D(f)=D_{\rm ref}(f)+8\lambda_\beta^2W_\eta
       +8E_\eta+8T_\eta,\qquad
\kappa_\beta I_\eta\le W_\eta\le I_\eta/4.
\]
The reflected mixed deficit, discarded insertion terms and
conditional-distribution transport are all nonnegative.
The last two are distinct: retaining more local star terms
does not remove changes in the conditional law of the
unrevealed allocation bits.

The exact sufficient recovery premise is
\[
D_{\rm ref}(f)+8(E_\eta+T_\eta)\le(1-\epsilon)D(f).
\]
It would imply \(I_\eta\ge\epsilon D(f)/(2\lambda_\beta^2)\),
but is unproved in the critical boxes. Positive source
expansion does not algebraically cancel these nonnegative
remainders. A comparison across pairings would require
additional geometry.

## 5. Crossing pairings really compensate on the finite line

For the earlier DI line, write \(t=\tanh\beta\),
\(h_\beta=(1+t^4)/2\), and choose four ordered sites
\(a<b<c<d\). A single first pivot between \(b+2\) and \(c-2\)
recovers the crossing and nested pairings. After the correct
\(24=6\times4\) source multiplicity, the ratio of its
same-source quartet connector contribution to the original
quartet deficit contribution is
\[
\frac{h_\beta^2}{12t^4}(1-m_am_b)
\ge\frac{h_\beta^2(1-t^4)}{12t^4}>0.
\]
The original biased allocation means are \(m_j=t^{2j+1}\).
The result is uniform in the finite line length and source
gaps at fixed positive coupling. It proves that the DI
paired obstruction is not an all-pair obstruction.

For a fixed pivot \(i\), all quartets with two sources on
each side and the required margins can be summed under
that same first reveal. This gives the AP17 lower bound
by the original balanced-quartet deficit, without
renormalizing the restricted source sum. It does not
show that one such cut captures a fixed fraction for
every source, and the quartet amplitude itself may decay
exponentially. Choosing a different first pivot for
each quartet and summing their separate maxima would
reverse the valid max/sum inequality.

The [full non-author AP review](../work/review-ordinary-fold-all-pair-transport.md),
[bindings](../input/peer-audits/ordinary-fold-all-pair-transport-review-bindings.json)
and [source record](../input/sources/ordinary-fold-all-pair-transport.json)
record the explicit graph hypotheses and all coefficients.
The finite induced line remains distinct from the original
three-dimensional smooth-source experiment.

## 6. Next estimate and the separate challenger

The active target remains \(\liminf_R\Gamma_R^{\rm sep}>0\).
The resampling representation identifies a concrete lower
experiment, and the AP identity identifies the exact
remainders a reverse estimate would need to control.
The needed progress is a collective same-law bound or
one source-compatible deterministic order in the actual
critical boxes. There is no proven critical-scale lower
estimate for the resampling integral or its seed-minus-loss term.

The distinct original-reference dense count-entropy
challenger remains as stated in the [preceding handoff](ordinary-fold-separation-2026-10-08.md).
Its submeasure and plane denominator stay unconditioned
and unrenormalized. Its remaining entropy rate and
separate physical/nonlinear or reflected gap have not
been supplied by this batch.

## 7. Publication receipt and recoverability

The previous source-separation batch is
[2031bf161d8620f4025ae10eba535b5b85d5a195](https://github.com/TheorySwampland/ising-model/commit/2031bf161d8620f4025ae10eba535b5b85d5a195),
parent 1739c5b956c9a7c87cc5c6dfc84eecf7c0145c9a,
tree 2d4e782deaf0826f76d4dc0b145c05edaa8e56f4.
All **20 changed own files** were fetched back with
identical content and Git blobs. All **1831 outside-unit
blobs** were preserved against that parent.

Its unchanged checker passed with 784 indexed files,
126 claims, 34 sources, 39 records, 173 dependency
paths, 168 pins and 1725 local links. All 13 negative
controls and all 46 available members of 10 recovery
groups were checked. These are artifact checks,
not certification of analytic truth.

The [archived sixth publication review](../input/peer-audits/review-sixth-ordinary-fold-publication.md)
and [its exact bindings](../input/peer-audits/review-sixth-ordinary-fold-publication.json)
refer to that prior snapshot, including its then-current
ENTRY and plan. Its reviewer participated in MS/FCB
authorship and explicitly limits this review to
editorial/provenance scope; the complete non-author
mathematical reviews remain separately available.
None of those old index hashes asserts the state of
the newly updated index.

The [machine-readable handoff](ordinary-fold-transport-2026-10-08.json)
preserves that receipt and every current proof/review identity.
The introducing Git commit identifies this transport batch.
Frozen scratch wording and source names are writing-stage
provenance. Six line-ending TeX spacing commands in CR were
changed to explicit semicolon spacing commands for publication.
The original non-author reviewer checked that exact delta and
appended both byte identities to the full review. The final
reviewed proof and review bytes are reproduced verbatim;
no mathematical statement changed.

The [recovery guide](recovery-publication-2026-10-07.md)
retains the user-identified older publications and
qualified missing history. Unrelated restoration
is not a prerequisite to research. All peer files
remain read-only, and all original obligations remain open.
