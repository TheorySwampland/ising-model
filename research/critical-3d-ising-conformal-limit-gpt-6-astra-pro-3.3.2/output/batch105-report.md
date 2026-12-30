# Batch 105: complete integer-current transport and finite even sources

Date: 2026-10-12 UTC. Unit: **Ising 3.3.2**. Original proposition: **OPEN**.
Both complete manuscripts and their separate full independent reviews have
been received and adopted at the explicit scope below. No required
mathematical corrections remain.

## 1. The actual current configuration survives local thermal transport

[CT](../work/local-energy-full-current-transport.md) and its
[complete independent review and author acceptance](../work/review-local-energy-full-current-transport.md)
transfer the paid spin likelihood to the entire original integer-current
experiment. The record retains the ordered source pair with weight
\(w_xw_yG_J(x,y)/V_J\), one sourced current, a fixed number of independent
vacuum currents, all positive even counts and every background component.
The source is any nonzero nonnegative summable sequence; the estimates
are uniform in its mass, shape, location and scale dependence.

For \(d_e=s_Ra_e/R^2\) on a bounded-profile local edge set of diameter
\(O(R)\), write \(F(b)=\log\mu_J e^{\sum_e b_e\sigma_e}\), let
\(N_e\) count all retained currents, and use the changed law's own variance
\(V_{J+d}\). The exact derivative is

\[
\mathcal R_d=e^{-kF(d)}\frac{V_J}{V_{J+d}}
                  \prod_e(1+d_e/J_e)^{N_e}.
\]

The exact moment identity uses the nonlinear edge parameter

\[
d_e^{[p]}=J_e[(1+d_e/J_e)^p-1],\qquad
E\mathcal R_d^p=e^{k[F(d^{[p]})-pF(d)]}
\frac{V_{J+d^{[p]}}/V_J}{(V_{J+d}/V_J)^p}.
\]

Its difference from \(pd\) costs
\(D_p=\sum_e|d_e^{[p]}-pd_e|=O(s_R^2/R)\).
The repeated-label Ising fourth-moment bound pays the source normalizer
uniformly by \(|V_{J+b}/V_J-1|\le\sqrt2\,\|L_b-1\|_2\).
Together these estimates prove all fixed real likelihood moments tend to
one, both chi-square divergences and both relative entropies vanish, and
the complete laws converge in TV. LHC pays bounded \(s_R\); GLH pays
\(|s_R|=o(h_R)\). At a fixed fraction of \(h_R\), each desired moment
order keeps its explicit parameter budget.

The infinite-volume proof passes unbounded local count factors using
uniform exponential integrability, identifies the density on every
cylinder, and then obtains the full-configuration identity. Summable
marks are restored by exact conditioning on their finite truncations.
No global TV convergence of outer finite-volume current measures is
assumed in this passage.

## 2. Ordinary physical FK and finite even-source experiments

The independent Bernoulli augmentation of the first current has parameter
\(1-e^{-J_e}\), and its change costs another \(O(s_R^2/R)\). The resulting
entire physical FK law transports with its actual pair-source bias. A
separate vacuum specialization pays the unweighted ordinary FK law.
Thus the preceding FM source-current/FK mass separation and unweighted
large-cluster events also hold after the local signed thermal perturbation,
with the stated original critical thresholds. No source-biased FK marginal
is substituted for an unweighted one.

[ES](../work/finite-even-source-current-transport.md) extends the actual
experiment to any fixed number \(2m\) of ordered marks, normalized by
\(Q_J=\mu_JX^{2m}\). Its source-normalizer estimate is

\[
Q_J\ge V_J^m,\qquad
\operatorname{Var}(X^{2m}/Q_J)\le(4m-1)!!-1.
\]

The exact power identity and full current/FK proof then go through with
\(\sqrt{(4m-1)!!-1}\) in place of \(\sqrt2\). Finite products include
two independent pair-sourced experiments and their complete union.
Fixed deterministic even source sets are also covered, with their
nonzero correlations kept in the estimates. For macroscopic deterministic
source sets, those inverse-correlation costs remain explicit.

## 3. Conditional events retain their own probability cost

If \(L=dQ/dP\) and \(E\) is the actual event on the full record, then

\[
\frac{dQ(\cdot\mid E)}{dP(\cdot\mid E)}
 =\frac{L}{Q(E)/P(E)},\qquad
\chi^2(Q(\cdot\mid E)\Vert P(\cdot\mid E))
 \le\frac{\|L-1\|_2^2}{P(E)[Q(E)/P(E)]^2}.
\]

The forward budget \(\|L-1\|_2^2/P(E)\to0\) pays forward conditional
chi-square, forward entropy and conditional TV. The reverse direction
needs its own global reverse-chi-square budget divided by \(Q(E)\).
Other conditional real moments keep their event-restricted numerator.
The independent ES review identified this direction distinction; root
clarified the scope without changing ES1--ES20. The unconditioned
four-source theorem therefore does not silently become a theorem for
every rare event used in switching.

## 4. Proof reception and source scope

CT's formation author is `survey_middle`; `survey_late` contributed the
transport direction, power parameter and count/source cost. `survey_early`
supplied a complete independent composition review, with its separate
LHC/GLH authorship disclosed. The original author accepted that full
review. Root read the complete proof, review and acceptance. Canonical
changes are publication status and source navigation only; all CT1--CT22
and proofs are unchanged. The preserved review records both frozen and
canonical identities.

ES's formation author is `current_transport`. Its separate independent
review is by `even_source_review`; root read the full manuscript and made
the required event-direction clarification. The reviewer then read the entire
canonical text and its diff, bound its exact bytes, and accepted the corrected
scope. Root read the complete final review and accepts the result at that
scope. This is root's reception; no later acceptance is attributed to the
inactive formation author. The critical energy-collapse ancestry of
LHC/GLH, and FM's magnetic-continuity and current-construction inputs,
remain adopted at their declared scopes. This batch does not recertify
those complete upstream proof chains.

The read-only checkpoint is remote main
`ca654c912fd184e6dacb18fa0ef2a2eeaf971501`. This unit's published batch104
tree remains `fc88fdc8f02c3d5b9efc78d4b0ae5c3f0c4f97d8`, with 1263 blobs.
The relevant legacy-3 thermal manuscripts still explicitly state their
marked odd-component scope; current peer commit metadata was inspected.
This is a bounded comparison, not a repository-wide priority claim.

Batch104 was actually published at
[80f8b2a6](https://github.com/TheorySwampland/ising-model/commit/80f8b2a6910cee83768b037f71f87714a4e875ee):
all eight intended file blobs matched, every undeclared own file and all
thirteen peer units were preserved, and both complete main/review pairs
were fetched at that actual commit and matched byte for byte.

## 5. Remaining original problem

The completed comparison is finite local at each physical scale. It does
not pay a homogeneous infinite-edge temperature change, a growing number
of current copies or uniform conditioning on an arbitrarily rare event.
The actual inverse full deletion-loss upper estimate, a non-Gaussian
lower floor, the fixed pure-power normalization, the full field's
uniqueness and complete Möbius covariance remain open. The next work
examines the original magnetic response and actual thermal localization;
the cluster mass and full induced-hole variance loss remain distinct.
