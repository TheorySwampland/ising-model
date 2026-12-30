# Complete nonauthor review: actual vacuum repair budgets

**Unit:** Ising 3.3.8. **Batch:** 44.
**Reviewer:** `/root/matching_audit`.
**Mathematical author:** `/root`.
**Date:** 2026-10-12 UTC.
**Verdict:** **PASS**, complete VB1--VB23 and all unnumbered arguments.
**Mandatory mathematical corrections:** **0**.
The original non-Gaussian conformal-limit problem remains **OPEN**.

## 1. Frozen target, complete reading and independence

The reviewed target is
[VB44 main](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/vacuum-repair-integrability-batch-44.md),
together with its separate
[submitted formation](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/msg/formation-vacuum-repair-integrability-batch-44.md).

| Target | LF | Bytes | SHA256 | Git blob |
|---|---:|---:|---|---|
| Main | 475 | 17066 | 098d17f16683235df9657ba25c45255dc5d10737c516294157b44fb31db70a2a | e036400aacbc7d3773a5155102c8ed3b73e631fc |
| Submitted formation | 157 | 8603 | 3c8aff0a14a64da245b1a8c0e58030cbcb5bcbb10f6b7d246fb0bcbb8ec9fa10 | ed1f4b3e1cde0cd21ba95d61c84673d645f74587 |

The reviewer actually read the complete main in separate unclipped
ranges 1--240 and 241--475, and the complete formation157 in one
unclipped display. The first identity check matched the submission.
After all mathematical and operative-source checks, identities
were recomputed at clock 2026-10-12 20:20:15 UTC and still matched.
VB1--VB23 each appeared once and in order; the targets had no CR,
forbidden C0 byte or trailing whitespace.

The reviewer contributed none of the actual-mixture domination,
moment proof, rare-event bounds, arbitrary-source summation,
witness implications or finite cycle example. Earlier complete
reviews of GR42 and matching-collapse papers are disclosed context,
not contributions to this proof. The author is a GR42 coauthor,
and its author checks are not additional nonauthor votes. The
separately forming B43 paper was not read or used in this audit.
This is one complete nonauthor review of the frozen VB manuscript.

## 2. Actual laws, feasible labels and stochastic domination: VB1--VB8

The starting finite graph is connected, free and zero-field, with
fixed finite beta>0. This pays the stated original pair-history
scope. The infinite application uses the actual critical canonical
free cubic-lattice state. Deletion retains every vertex and source
weight. For nonzero nonnegative summable w, W is finite and
V>=sum_x w_x^2>0 by nonnegative two-point correlations. Every
cluster square is between zero and W^2.

VB2 uses the exact PM/GR density. D_K includes the empty subset,
so Z_K>=1. The probability of B is exactly
t^{|B|}g_{partial B}/Z_K, including the correlation factor.
Infeasible labels have g=0 and therefore zero actual probability.
The cost's zero convention for such labels does not assert that
an impossible parity constraint can be repaired. Empty A has
zero cost through its feasible empty repair.

For a countable edge set the finite repair subsets form a countable
family. Each fixed-F increment is measurable and bounded by W^2,
so the infimum in VB3 is measurable. Its definition uses actual
retained H paths and all source masses, including intermediate
clusters. No optimizing path is required to be attained or chosen
measurably. VB4 is the product of the actual vacuum-label marginal
and a fresh lower FK law, not a spin posterior or favorable-label
selection. VB5 is the already reviewed exact first-moment chain.

For each positive-q label, the GR conditional coupling has the
two actual marginals in VB6 and edgewise order. The finite parity
witness implies cost<=upper square minus lower square, which in
turn is at most the upper square. This proves every inequality
in VB7. It assigns no FK law to an optimizing repair.

Mixing these finitely many couplings with q_K is legitimate.
Every component has the same lower marginal phi_H, so its joint
(B,lower) marginal is exactly Q_K. Put g_B=g_{partial B}; then

\[
 \sum_{B:g_B>0}
   \frac{t^{|B|}g_B}{Z_K}
   \frac{I_{\partial B}}{g_B}\,d\varphi_H
 =\frac{D_K}{Z_K}\,d\varphi_H=d\psi_K.
\]

Zero-g indicators vanish almost surely and contribute nothing.
This identifies the mixture with the actual H restriction of
the original full FK configuration. Restriction can only lower
the full nonnegative-source cluster square. Applying any
nonnegative increasing Borel F proves both parts of VB8.
There is no corresponding identification for a selected single
label; the actual mixing weights are indispensable.

For the infinite state, the GR17 coupling was independently
checked in the reviewer's immediately preceding full GR audit.
For each fixed finite K,A with positive g, lower free-box parity
partitions stabilize by finite path witnesses. This identifies
the conditional upper marginal on cylinder functions. Compactness
of coupling laws and closed edgewise order events then give the
actual infinite ordered coupling. Its nonlocal upper parity event
comes from the identified marginal, not from a closed-event claim.
VB applies its pointwise witness directly to that pair. There is
no limit of finite-box repair infima to justify. Increasing bounded
truncations of F and monotone convergence allow extended moments;
only finitely many B occur at fixed K.

## 3. GHS, coloring and numerical moments: VB9--VB12

The operative GHS input is PB6 on a finite graph in nonnegative,
possibly inhomogeneous fields, including repeated vertices.
For the field vector r w with r>=0, every coefficient in
f'''(r)=sum_{x,y,z}w_xw_yw_z times the third spin cumulant is
nonnegative. Thus f'''(r)<=0. At zero field spin flip gives
f'(0)=0 and f''(0)=V. Integration first bounds f'' by V,
then f' by Vr and f by Vr^2/2, with f(0)=0. Evenness of f
extends that inequality to negative r and proves VB9.

The fourth-moment step is separate. Analyticity of the finite
partition function near zero and spin flip give f'''(0)=0.
The right derivative f''''(0)=lim_{r down to 0}f'''(r)/r is
therefore nonpositive. Since the zero-field fourth cumulant is
mu X_w^4-3V^2, this proves VB10. It does not obtain a fourth
coefficient inequality merely by comparing two power series.

For a fixed finitely supported source, local free-box convergence
passes both inequalities and V. For a fixed summable source,
|X_w|<=W and the deterministic source-tail bound pass them by
dominated convergence. The order of these passages keeps the
source fixed before any physical-scale limit. No W bound uniform
over a moving family is claimed or needed.

Under independent symmetric Edwards--Sokal cluster coloring,
S_E=E[X_w^2|omega]. Conditional Jensen gives
E_phi S_E^2<=mu X_w^4<=3V^2. For 0<=s<1/2 it also gives
E_phi exp(s S_E/V)<=mu exp(s X_w^2/V). The Gaussian identity
E_Z exp(aZ)=exp(a^2/2), with a=sqrt(2s/V)X_w, yields VB11.
Tonelli applies because the integrand is nonnegative. VB9 holds
for every real Gaussian value of r and bounds the integral by
E exp(sZ^2)=(1-2s)^(-1/2).

Combining these full-state estimates with stochastic domination
gives exactly E Y_K<=1, E Y_K^2<=3 and the displayed exponential
bound. The constants are uniform in finite K and the source,
but the normalizer is always that source's actual full variance.
The claim is q-weighted. Neither an unweighted label supremum
nor cost<=lower S_H or cost<=V is used. VB11 is correctly described
as a Laplace comparison, without an all-coefficient assertion.

## 4. Original histories, bad events and all powers: VB13--VB18

For each fixed source, the first-pair endpoint weight is exactly
w_xw_yG_E(x,y)/V, and the conditional terminal law is the adopted
proper SP law. All queried zeros remain in K_h; the diagonal has
its genuine empty history. Proper critical completion gives a
finite K_h almost surely. Apply the established fixed-K bound
before taking the unchanged history average. The auxiliary vacuum
and fresh lower law are independent conditional on h as in VB13.
No moment of the query count and no moving-source completion
estimate is needed. An arbitrary prior on finite K works for the
moment theorem, but does not by itself give the later Binder identity.

An event of the triple experiment may depend on h, B and omega.
Cauchy--Schwarz against its indicator gives sqrt(3p), regardless
of such dependence. For p>0, conditional Jensen gives

\[
 p\exp\!\left(\frac{E[Y1_E]}{4p}\right)
 \le E[e^{Y/4}1_E]\le\sqrt2.
\]

Taking logarithms proves the last term of VB15. The unconditional
first moment proves the term one. At p=0 integrability makes the
left side zero; p log(sqrt2/p) has its stated zero continuation.
These are valid for sample-dependent events under the true law.

Exponential Markov at s=1/4 proves the first VB16 inequality.
Minimizing -su-(1/2)log(1-2s) gives
s=(1-1/u)/2 for u>1. At u=1 one uses s=0. This gives the
second inequality with exactly sqrt(u)exp(-(u-1)/2).

For B>=0, the identity
E[Y1_{Y>B}]=B P(Y>B)+integral_B^infinity P(Y>u)du
holds also in the presence of an atom at B. Inserting the simple
exponential tail gives the first VB17 bound. The layer-cake
integral p integral_0^infinity u^{p-1}P(Y>u)du gives
sqrt2 4^p Gamma(p+1) for every real p>0, including p<1.

The uniform exponential tail gives uniform integrability of
every fixed positive power, by the same tail integration or by
a uniform bound on a strictly higher moment. Mean convergence
implies convergence to zero in the respective experiment's
probability by Markov. Probability convergence plus this uniform
integrability gives every fixed positive moment converging to
zero. The statement with every p includes p=1, proving all
directions in VB18. No common probability space is required.
The separate epsilon_n/bad-event criterion follows directly from
VB15; the main does not claim to have constructed those good events.

A measurable cost bounded pointwise by the fixed-envelope T_K
inherits every increasing-function budget. The source comparison
is applicable even when a smaller nonnegative envelope is chosen
using labels, since it is a pointwise comparison under the same
fixed w, V and probability law. This does not produce a single
response R_K(z) for a label-dependent z. The manuscript correctly
retains that distinction.

## 5. Arbitrary summable source identity and the factor eighteen: VB19

The SP pointwise statements precede its M0-normalized estimates.
SP9 gives a nonnegative distinct-label remainder bounded by
three Wick weights times the two possible premature-hit events.
SP10--SP11 supply a separate coincident-label algebraic bound.
The first inequality of SP16 uses the actual pair-hit theorem
before its physical-mesh numerical bound. They therefore apply
to the arbitrary summable w in VB19 without an assumed M0.

Since correlations are bounded by one and W is finite, every
fixed-source fourfold sum is absolutely convergent. The three
unrestricted Wick sums equal 3V^2, and the spin-product sum is
mu X_w^4. For each j=2,3,4 the source-summed deletion term is

\[
 \sum_{x,y}w_xw_yG_E(x,y)
 E_{\pi_{x\to y}}
   \sum_{u,v}w_uw_v(G_E(u,v)-G_{E\setminus K_h}(u,v))
 = V E_{\nu_w}L_{K_h}(w).
\]

Thus the sum of the three terms is exactly 3V times the original
history average. This accounts for every normalization in VB19.
Nonnegative summands also permit Tonelli over the countable
terminal histories.

For one hit term, the bound
G(x_1,x_j) pi_{1j}(x_k in V_h)<=G(x_1,x_k)G(x_k,x_j)
leaves three independent source sums once x_k=z is fixed.
They are F_w(z), F_w(z) and F_w(z), so that term is at most
sum_z w_z F_w(z)^3. There are three choices of j and two
forbidden labels, giving the factor six. Extending the distinct
tuple sum to all tuples only increases this nonnegative upper
bound. It does not apply the avoidance identity to a collision.

For a specified collision x_i=x_j=z, SP10 gives
D_4=2G(z,x_k)G(z,x_l), including additional coincidences.
The source sum on that event is 2 sum_z w_z^2 F_w(z)^2.
The union of six coincident-pair events gives the factor twelve;
overcounting tuples with several coincidences is allowed in an
upper bound. The deletion term containing the equal pair is zero:
either the first history is empty or the residual pair is diagonal.
SP11, rather than the distinct-label formula, provides its sign.

Finally sum_z w_zF_w(z)=V and sum_z w_z^2<=V. Therefore the two
remainders are respectively at most 6F_*^2 V and 12F_*^2 V.
This proves the exact identity, the nonnegative error and its
constant eighteen. No lower correlation estimate, susceptibility
asymptotic or physical normalizer assumption enters this summation.

## 6. The fourth-deficit interface and all real Gaussian scales: VB20--VB21

The fixed-history chain gives P_K<=R_K<=L_K. Combining it with
VB19 yields delta(w)>=3V E_nu P_K. By the product law,
E_Q Y=E_nu P_K/V. Dividing by V^2 proves VB20 with the correct
factor three. This deduction specifically uses the original SP
history law, even though VB12 holds for a broader prior on K.

For the original Gaussian w_N=g_N/A_N, V=1 at each real N.
PB28 identifies F_{*,N}=Gamma_N/A_N. PB29--PB30 give
A_N^2>=c_0 N^3 Gamma_N, uniformly for real N>=4. PB31 uses
the actual critical full spectral density and its infrared upper
bound to give Gamma_N<=C N^2. Together these imply
F_{*,N}^2<=1/(c_eff N) with a positive N-independent constant.
Thus VB21 follows with the displayed 18/(c_eff N) error.

This reasoning uses the full critical covariance, not a spectral
density with an unaccounted zero-mode atom. That spectral premise
is explicitly adopted in PB, whose relevant derivation was read.
No susceptibility lower bound or exponent is introduced. The
inequalities are obtained separately at every real N>=4; there
is no selection of integer scales or a physical subsequence.

The reviewer's fresh NI55--NI59 read confirms that the same
variance-normalized Gaussian had already paid SP's one-bump M0
condition and yielded the O(N^-1) deletion-loss/defect identity.
VB credits this result correctly. Its explicit arbitrary-source
remainder is not relabeled as a new critical rate. Nor is A_N
identified with the fixed pure power demanded by the original problem.

## 7. Positive thresholds and scalar limiting consequences: VB22

If E Y>=delta_0>0, the contribution on Y<delta_0/2 is at most
delta_0/2. Consequently the complementary event carries mean
at least delta_0/2. Cauchy--Schwarz and E Y^2<=3 give
P(Y>=delta_0/2)>=delta_0^2/12. Conversely a threshold a>0
of probability at least p>0 contributes at least ap to the mean.
The equivalence concerns positive lower bounds for this same
normalized certificate under its true law, not positivity of
an arbitrary label or a different graph experiment.

If those threshold constants were uniform for all sufficiently
large real N, VB20 at V=1 would give 3-E X_{w_N}^4>=3ap.
VB9 gives uniform two-sided subGaussian tails for X_{w_N}; in
particular its second and fourth powers are uniformly integrable.
Any scalar weak limit along scales going to infinity therefore
retains mean zero, variance one and fourth moment at most 3-3ap.
It cannot be a centered variance-one Gaussian. This is a valid
conditional scalar consequence. The positive event, its positive
mean and a unique scalar limit are not proved by the moment budget.

## 8. Exact finite NN cycle and the unweighted-label obstruction: VB23

Let H be the n-vertex path obtained by removing one edge from
an even rectangle perimeter cycle, n=2r+2>=4. Such a simple
cycle is an actual finite NN graph in the cubic lattice, with
only its listed edges. For its endpoint parity, the unique
forest repair opens the whole path. With all weights one,
G_A=n^2-S_H pointwise, so its mean is n^2-E_H S_H.

For the full cycle the vacuum even subgraphs are exactly empty
and the whole cycle. Hence the true nonempty restriction label
has weight t^n/(1+t^n). The two simple paths between vertices
at oriented cyclic separation d have lengths d and n-d, giving
G(d)=(t^d+t^{n-d})/(1+t^n). Summing over d=1,...,n-1 and
the diagonal at each of the n sites gives

\[
 V_E=n\left(1+\frac{2\sum_{d=1}^{n-1}t^d}{1+t^n}\right)
 =n\frac{1+t}{1-t}\frac{1-t^n}{1+t^n}.
\]

The formula and its upper bound in VB23 are exact. Since
E_H S_H<=V_E, division of n^2-E_H S_H by V_E gives at least
n(1-t)/(1+t)-1, diverging for every fixed 0<t<1. Conditional
Jensen then also excludes a uniform single-label second moment.
The actual q-weighted law keeps the exponentially small t^n
factor, so this example does not contradict VB12.

A restricted-path infimum is greater than or equal to the global
cost. It need not bound every genuine conditional upper increment;
VB7 therefore gives no automatic moment budget for it. This scope
warning is mathematically necessary. Finally, collapse of a lower
certificate alone does not force the larger response or loss to
collapse. No inequality direction is reversed in the conclusions.

## 9. Exact dependencies and actual source coverage

The following local identities were recomputed after the audit.
Earlier full reading is reused only where this reviewer actually
performed it. Metadata checks do not enlarge proof-read coverage.

| Source | LF / bytes | SHA256 | Git blob | Actual reviewer reading |
|---|---:|---|---|---|
| [GR42 main](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/geometric-parity-repair-response-batch-42.md) | 593 / 23438 | 8a2b4d3abc8e43bf47cd60cebdf9423ed1b258987e9baffb0a76602485462442 | 594467da3c0b98bba33d73ddf1b7764ea56a239a | Prior complete 1--230, 231--445, 446--593 during this reviewer's full GR42 audit |
| [GR42 complete review](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/msg/review-geometric-parity-repair-response-batch-42.md) | 476 / 24434 | fca90cfbf80cdeb58eff4b1d54da4881844d3d31fce8778eef9c37a62ccc923b | 2e7d2a2e38226c62620bfa7634108cfe4a2a7d14 | This reviewer's preceding complete review, actually read back 1--240 and 241--476 before its freeze |
| [PB18 main](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/pinned-prefix-budget-batch-18.md) | 746 / 32492 | 715b95740a00417f86cb901890d257c51479cde511dc091d480289149e3c9406 | 90601621a72a9435522d2fb255ba101c73c89f33 | Fresh complete displays 1--180 and 410--610; PB6 and PB25--PB31 operative |
| [NI14 main](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/information-response-batch-14.md) | 981 / 39008 | 1e3bc655c785cf8dce80cbfa59a1766107e28afd77699c08e61441f1a22b1d72 | 69b5a5f906a88ad84532d915b7d74522332c8b13 | Fresh complete 770--890; NI55--NI59 establish prior Gaussian attribution |

The immutable peer source is
[SP at 63a39a234d604e289221b6c7de66893e6e23f8b2](https://github.com/TheorySwampland/ising-model/blob/63a39a234d604e289221b6c7de66893e6e23f8b2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/source-pair-response.md),
whole-file Git blob **eb56daf5ed8006712e83bbf71421c4c724e27535**.
During this audit the reviewer newly fetched and completely read
281--474 via GitHub plugin. Then the reviewer's previously fetched
exact-pin ranges 1--280 and 475--677, retained from the GR42 audit,
were each displayed separately and completely read again. All
three returned ranges bore that same whole-file blob. This audit
therefore actually read the full current 677-line SP body through
those three unclipped displays, while distinguishing the new
network retrieval from the exact cached-range rereads.

SP3--SP6 fix the original terminal kernel, empty diagonal and
credited HC proper completion. SP9--SP11 and the pre-M0 first
bound of SP16 are the exact source-summing inputs. The source's
own credits for HS hit control, HC completion and underlying
finite expansions are adopted through those statements. No
complete HC, HS or SP-review packet was newly read here. Neither
the complete PB body nor its complete review was newly read.
Their unseen portions do not acquire a new review vote from VB.
NI's other information comparisons are not premises or conclusions
of this review. No author-only source reading is inherited.

No new primary literature theorem is needed for these deductions
beyond the precisely adopted finite GHS, original critical spectral
input and SP/GR statements. There was no fresh public-literature
search in this review, and no novelty or exhaustive literature
claim is inferred from the authors' broader navigation.

## 10. Edge checks, execution and disposition

The audit covered empty K, empty A, infeasible A, zero-q labels,
nonzero sources supported on one vertex, intermediate zero or
positive cluster masses, nonattained infinite repair infima,
unbounded increasing F, p=0 events, u=1 in the optimized tail,
B=0 and atoms at the truncation threshold, and moment exponents
between zero and one. It also checked arbitrary collisions and
the genuine empty diagonal histories in the source sum.

All moment, event, source-sum and cycle checks were analytic.
Mathematical simulations, model enumerations, CAS, numerical
diagnostics and executable theorem checkers: **0**. Python was
used only via `uv run` for document identities, labels and format.
The new GitHub source read completed normally. No plugin reset,
remote write or publication is claimed by this reviewer.
Only this own-unit review was written; the frozen main, formation,
predecessors, other units and shared repository files were not edited.

The complete actual-q stochastic and moment budget passes, as do
its original-history rare-event consequences, explicit arbitrary-
source fourth-deficit remainder, exact finite example and conditional
scalar witness. It proves neither a positive macroscopic repair
event nor positive mean. The original fixed pure-power normalizer,
unique all-real-mesh field law and all Schwartz mixed moments,
non-Gaussianity of that field, full OS and clustering, smooth
separated Schwinger functions and full finite-image conformal
covariance remain unpaid. The original problem remains OPEN.

Author reception, acceptance and publication are later actions;
none is preasserted by this complete mathematical PASS.
