# Complete nonauthor review: parity-window matching budget, batch 38

**Unit:** Ising 3.3.8.
**Reviewer:** /root/remote_intake.
**Mathematical author:** /root/linear_response.
**Date:** 2026-10-12 UTC.
**Verdict:** **PASS**, all PW1--PW22 and all unnumbered arguments.
**Mandatory corrections:** **0**.

This is one complete internal nonauthor review of the new PW manuscript.
It is not external certification or a new review of its predecessors.
The original non-Gaussian conformal-limit problem remains **OPEN**.

## 1. Exact target, complete actual reading and independence

The targets are the complete frozen
[PW main](../work/parity-window-matching-budget-batch-38.md)
and its final submitted
[formation record](formation-parity-window-matching-budget-batch-38.md).

| Target | LF / bytes | SHA256 | Git blob |
|---|---:|---|---|
| Main | 358 / 13019 | 59740b07b087a0faa9d98c20ebc74693b8be3bd28a2258f4d6ba873b06d9cfde | df0c20aab21db42a1ce23a2513213e953bd40b6e |
| Submitted formation | 210 / 12754 | 6cd76b6b1dc11ec4cba575653d1a7e7577f3dce104e904bdaa8b34b031451812 | afc975e2db3ff993342740d604ba3825a5c28dde |

I read the entire final main358 in one unclipped display, then
reconstructed every numbered assertion and the unnumbered source-law,
finite-volume, summability and probability deductions. After the
final formation was supplied, I read all its210 LF in one unclipped
display. The subsequent target identities and exact formation
prefix/append check matched; the clock returned **16:47:42 UTC**.

The author's actual formation reading was full190, followed by
the entire20-LF append, not a second full210. The190-LF /11711-byte
prefix has SHA256
13ded40635bda2b7043a7739e983880a914e69794e63c7c0ce4137a9bbdf9fba
and blob4fc2a79b12e45d0c0418e900330c569a73f63fbc.
The20-LF /1043-byte append has SHA256
46426c83c9f6e62244e701072661fe417daddef8eeb7a7689e602bc60198e653
and blobdb9e34df68098ea03433cc76a6c32aa58d3ad981.
I reconstructed these slices from the final file and verified both;
this is not a claim to possess an independent old190-LF copy.

The author first read its initial main and made the recorded
clarifications before freeze, then fully read the final358 and
checked its identities before16:40:32 UTC. These clarifications
were not supplied by this reviewer. The author's full190-LF
formation reading preceded16:43:01; its actual complete final
append reading and checks preceded16:46:48.

I had received the author's announced high/low-cost route and
agreed to wait for a frozen manuscript. I supplied no construction,
proof step, correction or repair to PW. My preparation read of the
already frozen PMB/LC packet also supplied no PW proof step.
I am the author of the earlier NG24 manuscript, explicitly credited
as an existing source only for PW22. That earlier source authorship
is disclosed; it does not make me an author of these subsequent
reciprocal-cost, uniform-label or window deductions, nor does this
review add an independent NG vote.

The formation's last section calls the main identity “section1”;
the actual identity table is in section2. The filename and full
identity are unambiguous, and the table above binds that exact file.
This is a nonblocking navigation detail. Neither frozen target was
edited, and no mathematical or source-law repair is required.

## 2. Finite domain and the full mixed cost: PW1--PW3

**PASS.** The free q=2 graph is loopless. Parallel edge copies
remain distinct and are counted separately in the incident coupling
sum. A proper coloring makes stars of selected vertices of one
color disjoint as sets of edges, even when they share a neighbor.
Deleting edges or vertices preserves the same coloring and bound b.
Contraction or conditioning on a wired prefix is not among these
operations, and no such graph is substituted here.

Nonnegative finite couplings give 0<=p_e<1 and c=exp(-2b)>0.
The constant C_0=chi/c is at least one. In the original cubic
subgraphs one may take chi=2 and b=6 beta_c, exactly as in PMB.

For even A the number r of odd clusters is even. Every odd cluster,
including every cluster of zero mass for either probe, belongs to
the matching problem. All mixed cross terms are nonnegative.
The terms of any matching are a subset of the products in
W_fW_g, giving 0<=m_A<=W_fW_g. The empty-odd-list convention is
explicit and agrees with empty A. Overlapping probe supports,
coinciding source and marked vertices, isolated vertices and
identically zero probes cause no exception.

The mixed minimum is over finitely many cluster matchings.
No scalar opposite-sorting formula is used for different probes.
For f=g it reduces to the PM36 source-square minimum.
PW3 is precisely the reviewed PMB4 linear bound under the fresh
free H law. The full PMB main and its complete review were read
for this input; its fractional mark argument is not replaced
by a prescribed pairing of the deterministic marks.

## 3. Reciprocal odd count under the actual law: PW4--PW5

**PASS.** Choose n>=m/chi members of T in one color class.
For a single FK edge conditioned on every other bit, its open
probability is p_e if its endpoints are already connected and
p_e/(2-p_e) otherwise. Both are at most p_e. Closing the edges
of one selected star successively therefore gives conditional
probability at least product(1-p_e)>=c for the closed star.

The bound first holds conditional on every bit outside the star,
and then conditional on any positive-probability event measurable
outside it by averaging. Earlier selected-star indicators are
measurable outside the next star. Their actual indicators need
not be independent. A closed selected star supplies a distinct
odd singleton of T even when that vertex has zero source mass.

Writing X for their number gives r_T>=X. For s in [0,1],
the conditional factor for the next indicator is at most
1-c+cs. Successive conditional expectations consequently yield
E s^X<=(1-c+cs)^n. Integrating the generating function gives

\[
 E\frac1{1+r_T}
 \le \int_0^1(1-c+cs)^n\,ds
 =\frac{1-(1-c)^{n+1}}{c(n+1)}
 \le\frac{\chi}{c(m+1)}.
\]

The final inequality follows from chi(n+1)>=m+1.
At m=0 one can take n=0; the same formulas remain valid.
The zero-coupling case c=1 also causes no exception.
This pays the reciprocal count without paying for simultaneous
closure of all m stars and without discarding a selected event's
probability. It is the correctly credited PMB mechanism.

## 4. The reciprocal whole-cost estimate: PW6--PW8

**PASS.** When r>=2, under a uniform perfect matching the probability
that cluster i is paired to j is 1/(r-1). Thus its expected mixed
cost is

\[
 \frac1{r-1}\sum_{i\ne j}f_i g_j.
\]

The minimum cannot exceed this average. Nonnegativity bounds the
numerator by the product of the total source masses, including
the masses in even clusters if any. For r>=2,

\[
 \frac1{r-1}\le\frac3{r+1},
\]

with equality at r=2. The r=0 case is handled by the exact zero
cost; a negative or singular reciprocal is never used there.
Averaging the resulting pointwise bound with PW4 proves
e_A<=3C_0 W_fW_g/(k+1). Combining it with the independent trivial
bound W_fW_g gives PW7, including k=0.

For k>=2 this upper bound and the established linear bound concern
the same fresh expectation e_A^H(f,g), so their minimum in PW8 is
valid. This does not interchange a minimum and expectation in an
unjustified direction. The field bound need not hold pointwise
in a sampled FK configuration.

The total source weights are deterministic at fixed probes.
Replacing the random numerator by W_fW_g before taking expectation
does not assume independence between cluster masses and r.
All r odd clusters remain, including zero-mass ones. No exact
two-cluster conditional law, selection bias, |K| fee or parity
moment is hidden in this new reciprocal estimate.

## 5. True vacuum labels and original history averaging: PW9--PW11

**PASS.** PW9 retains every B subset K, its modulo-two boundary,
the original t^|B| factor, g_partialB and the true normalizer Z_K.
These are the exact PM36 density and vacuum high-temperature
marginal, with Z_K>=1 from the empty term and sum_B q_K(B)=1.
Labels with g_partialB=0 have zero q_K weight.

The upper law psi_K is the restriction of the original full-E
FK sample to H=E minus K. The lower law is fresh phi_H.
A fresh lower sample is independent of the additional vacuum
label conditional on the history. The marginal identity for B
does not assert a different standard joint coupling of the
vacuum configuration and that lower FK sample.

PMB's mixed extension of PM36 gives M_K<=R_K. It uses the same
full-H target S_(f,g)^H under both laws. In the parity-conditioned
monotone coupling, every upper cluster contains an even number
of lower odd clusters. Pairing those within each upper cluster
produces a matching of the entire lower odd list. The mixed
coarsening increment contains those cross terms and other
nonnegative terms, so it dominates the minimum. This uses
association of the unconditioned free law, not association after
parity conditioning.

At g_A=0 no conditioning is performed; its term has zero label
weight. At g_A=1 there are no odd clusters almost surely.
Restoring a graph J while holding an unrelated H-target fixed
is not asserted to obey this certificate.

For the comparisons above R, restriction of a full-E configuration
cannot increase its mixed source product. Consequently
R_K<=V_E(f,g)-V_H(f,g)=L_K<=V_E(f,g).
All terms and connection differences are nonnegative. No
positive-semidefinite assertion about a mixed loss kernel is needed.

The source w in PW11 is nonzero, nonnegative and summable, with
0<V_E(w)<=W_w^2. Its ordered source-pair/history prior is exactly
the original nu_w. The source pair is included in the shorthand h;
all zero queries, the original neighbor order and empty diagonal
history remain. Proper completion is the existing PM/SP/HC input
giving finite K_h almost surely, not a newly proved history-tail
estimate.

The probes are fixed from h before drawing the extra label and
are dominated by w. Thus all fixed-H bounds apply before averaging,
their fields are dominated by F_E^w, and their full mixed variance
is at most V_E(w). The countable original mixture Q_w=nu_w q_K
is a probability law. This proves PW11 with integrability even if
E|K_h| or a parity-count moment is infinite. It applies to genuine
history-dependent far masks, without proving their positive mass.

## 6. Original Gaussian normalization and the label bound: PW12--PW16

**PASS.** PW12 uses exactly the original positive finite A_N,
the full Gaussian g_N and the original covariance G_E. Its diagonal
and nonnegative entries give A_N>0, while summability makes all
displayed sums finite. In particular Gamma_N>=1 and n_N=N^3/Gamma_N
is positive. V_E(w_N)=1 holds identically.

The count scale n_N is not a new normalizer, observer time,
physical distance or asserted critical power. PB proves
n_eff,N=A_N^2/Gamma_N^2>=c_G n_N; no reverse comparison is used.

The newly read PB25--PB31 provide the exact field maximum
F_*,E=Gamma_N/A_N and the one-sided lower convolution estimate
A_N^2>=c_G N^3 Gamma_N for all real N>=4.
The Fourier field argument uses the full covariance density
with no omitted zero atom. It does not infer pointwise decay
of G_E from an infrared Fourier upper bound.

The elementary decreasing-Gaussian sum satisfies

\[
 \sum_{j\in\mathbb Z}e^{-j^2/N^2}
 \le1+2\int_0^\infty e^{-x^2/N^2}\,dx
 =1+\sqrt\pi N
 \le(1/4+\sqrt\pi)N .
\]

Taking its third power proves the stated C_W.
Dividing by the same A_N and using the one-sided convolution
bound gives exactly

\[
 F_*^2\le\frac1{c_G n_N},
 \qquad W_{w_N}^2\le\frac{C_W^2}{c_G}n_N .
\]

No Gamma doubling, reverse variance bound or scale asymptotic
is used. Graph monotonicity and probe domination pay the same
upper estimates for each deleted H and pair f_h,g_h.

For a label with k>0, evenness implies k>=2 and u=k/n_N>0.
Substitution into the two established fresh-mean bounds gives
a_0 u and b_0 n_N/(k+1), respectively. Since k+1>=k, the latter
is at most b_0/u. If u<=sqrt(b_0/a_0), the first bound is at most
C_*; otherwise the second is. This proves PW16's constant for
every individual h and label.

This is a bound on e_A=E_H m_A, the conditional fresh mean.
It is not a bound C_* on each sampled m_A and is not inferred
merely from the already bounded q-mixture. It holds also for
zero-q labels without conditioning on I_A. At k=0 the exact
cost is zero, so no division by u=0 occurs.

## 7. Cost tails and the ordinary Q_N probability: PW17--PW19

**PASS.** For u<=s the pointwise bound on e_A gives e_A<=a_0 s,
including zero boundary. For u>=t it gives e_A<=b_0/t.
Integrating against the probability Q_N proves PW17.

The sectors u<=s, s<u<t and u>=t form a disjoint exhaustive
partition when 0<s<t. On the middle sector the same conditional
fresh mean is at most C_*. Summing yields PW18, independently
of the existing Mbar_N<=1 consequence of PW11.

Here “unweighted” means ordinary event probability under the
unchanged Q_N, with its original source/history and vacuum
weights. It excludes an additional weighting by e_A; it does
not mean replacing nu or q by counting measure or a flat prior.

For 0<delta<=1, the stated choices pay a_0 s_delta=delta/4
and b_0/t_delta=delta/4. They satisfy s_delta<t_delta:
t_delta/s_delta=16 C_*^2/delta^2>1.
For example c_G<1, C_W>1 and C_0>=1 already give C_*>1.
If Mbar_N>=delta, rearranging PW18 proves PW19 with
delta/(2C_*), keeping the strict window endpoints.

If the matching means have positive liminf, choose any fixed
delta strictly below that liminf; the hypothesis holds for all
sufficiently large N and hence supplies one fixed window.
For positive limsup choose delta below it and use the corresponding
sequence tending to infinity. Neither deduction supplies the
positive-mean hypothesis itself.

## 8. History size, escaping windows and cutoffs: PW20--PW22

**PASS.** For every B subset K, reduction modulo two gives
|partial B|<=2|B|<=2|K|. Thus the event in PW19 is contained
in |K_h|>s_delta n_N/2. Summing q_K at fixed h and then
marginalizing Q_N gives exactly PW20 under the original nu.
No expectation of |K_h| is invoked. Conversely an upper bound
on the boundary count does not control the number of deleted
or selected edges; cycles alone can add arbitrarily many edges
without changing that boundary.

If Q_N(s<u_N<t) tends to zero for every fixed finite positive
window, PW18 gives limsup Mbar_N<=a_0 s+b_0/t for each such pair.
Sending s down to zero and t up to infinity proves Mbar_N to zero.
This remains valid for an oscillating mixture escaping toward both
ends; convergence of u_N itself need not be assumed.
Either u_N to zero or u_N to infinity in the triangular-family
probability Q_N is a sufficient special case. These hypotheses
are not established for the original critical histories.

For nonnegative integer cutoffs, the low-sector bound is at most
a_0 m_N/n_N, with exact zero when m_N=0. The high-sector bound is
at most b_0 n_N/M_N once M_N>0, as eventually follows from
M_N/n_N tending to infinity. These prove both claims of PW21.
No integer cutoff is identified with the number of FK observer
queries, an exploration horizon or a geometric radius.

PB31's Gamma_N<=C N^2 supplies the lower count-scale bound.
The Gamma_N>=c N^(4/3) input is exactly NG30 for the original
infinite-volume critical covariance, established for all real
N>=4 using the credited susceptibility argument. It is not a
finite-box Gibbs susceptibility and not a rate inferred merely
from the word “critical”. These two inequalities give PW22.

Then m_N=o(N) implies m_N/n_N to zero, while
M_N/N^(5/3) tending to infinity implies M_N/n_N to infinity.
Only this coarse conversion requires NG. PW16--PW21 on the
actual scale n_N require no NG lower bound or susceptibility
exponent, and no regular variation or sharp power is claimed.
The symbol C_IR in PW22 denotes a permissible aggregate constant
in the established Gaussian Gamma upper bound, not a newly
specified numerical value of the spectral infrared constant.

## 9. Free-volume, source and history limits

**PASS.** First fix finite A,K and finitely supported probes.
Free boxes may contain every marked and source vertex and K.
Under the increasing free FK coupling, every limiting connection
among those finitely many vertices has a finite path witness.
Its finite partition therefore stabilizes, which passes parity,
cluster source masses and the minimum over finitely many matchings.
These functions need not be monotone; partition stabilization is
the required reason for convergence.

The inherited coloring and incident coupling bound hold in every
finite box. PW4--PW5 can be passed through the finite marked
partition. The proof never conditions on a whole infinite cluster.
It works whether or not the free limiting graph has infinite
clusters, with finite source weights on them.

For summable probes, truncate their supports after that free
limit. At each configuration there are finitely many A-odd
clusters and finitely many candidate matchings. Their costs
converge with the probe masses, so their minima converge.
The same fixed W_fW_g dominates all costs; source-field convergence
has the corresponding summable domination. Finite-box field
bounds may be compared directly with the infinite field supremum.
No domination constant uniform in a subsequent growing N is
claimed at this step.

PM36 and PMB supply the separate convergence of the true upper
restriction, its finite-K density sum and consistent vacuum
marginals. Lower-law convergence alone would not identify those
upper laws, and is not used to do so. Apply this complete fixed-K
statement to every proper terminal history, then average the
nonnegative, integrable bounds under its original countable law.
Only afterward is the family of real N and its uniform constants
considered. This preserves the same original nu, q and fresh H
in every displayed Gaussian conclusion.

## 10. Exact predecessors and actual reading boundaries

These local identities were checked afresh. Body reading is
specified separately below; identities do not confer a new vote.

| Source | LF / bytes | SHA256 | Git blob |
|---|---:|---|---|
| [PMB main](../work/linear-parity-matching-budget-candidate.md) | 312 / 12211 | d33ded7bd8394b2f50369a49c3a09094c648bceda65127ea0c42969a30f9a8eb | 47125f0d0acd297d0e5febdfe6ca5b62a0f1d8f9 |
| [PMB full review](review-linear-parity-matching-budget-candidate.md) | 448 / 21515 | 7b69cac629decad16cf542b9998e753a184861cefb31077f1a0994d02ae7df2c | dce48d9b76803d5909d8b97032738d90058e0cce |
| [PMB final formation](formation-linear-parity-matching-budget-candidate.md) | 228 / 12201 | 3fece8c1b72f67f42a6625f1e73b6c5ff6dd26b3acbaaf3371e242e5c01a3342 | 374566e484bae0d3cde3355ce3cb26d0c181c236 |
| [PM main](../work/parity-cluster-matching-response-batch-36.md) | 524 / 19878 | 8ad5e422c3b26ab569fe1607146048402f78a76acc0cd3fd968a837329393389 | 4e3f9737daefded8f2596191bc3c884f931dbda1 |
| [PM full review](review-parity-cluster-matching-batch-36.md) | 274 / 14153 | 21ccd85e85029203ea8395d502d4f7092f6326d3d3a7110eadaca5967afa12e8 | f11717bb1fd0e488248a111ba080f7e5fec2729d |
| [PM final formation](formation-parity-cluster-matching-batch-36.md) | 290 / 16568 | d105ae24d112471843ccf0b2bccdf58793e7162516d285a63b8da04cf7f34dcf | 08a94e54f16f85fe01aeec6b0a74dbf1e1f777c1 |
| [PB main](../work/pinned-prefix-budget-batch-18.md) | 746 / 32492 | 715b95740a00417f86cb901890d257c51479cde511dc091d480289149e3c9406 | 90601621a72a9435522d2fb255ba101c73c89f33 |
| [PB existing full review](review-pinned-prefix-budget-batch-18.md) | 477 / 24453 | a6ef50bf2d47cbd108d242024f3897509118a49fbc5a10943516fd294bf53766 | d76bb404546af5ab469fad98cb97e3ca756232e1 |
| [NG main](../work/native-gaussian-prefix-entropy-batch-24.md) | 732 / 30948 | 78ecdf12466cf6d76677a9dcd28eaf2e3c477e843b6b046acce16d62d7b6e84c | 40aa216ccb1204a75c02ac9e8e2ee65904be72ff |
| [NG full review](review-native-gaussian-prefix-entropy-batch-24.md) | 305 / 16076 | b7b7893fb128a23ebcbc8455ecee118e0c8b95c20a72bba17885146d80706580 | ddb682e7471ac16f9db93225ac0ca6c19724d77f |
| [LC exploration](../work/exploration-low-parity-cost-after-batch-36.md) | 225 / 9740 | 901196fc98e78561fd19b010d2742fd1c5a8b7bb1c98e246fffc4774f535d885 | 7ab2122063871df03ba38496fb228c8465e65344 |

For source preparation I newly read complete PMB312, complete
accepted formation228 and complete review448, each in one unclipped
display. I also newly read complete LC225. Their checked identities,
the exact old186-LF PMB formation prefix and its42-LF acceptance
append matched before16:39:41 UTC. I read the final228 directly;
the historical prefix comparison is a byte reconstruction, not
an inherited claim to have independently read an old186 copy.

PMB's sole existing complete review remains b18_report's PASS.
Its author actually read the full448 and accepted it before16:20:48.
That source reception was already recorded before PW formation.
LC remains a post-PM exploration without a formal LC vote.
Its fresh-cluster formulas were re-proved inside PMB; the present
review adds neither a PMB nor an LC vote.

For B36 integration earlier in this continuation I actually read
complete PM524, complete final formation290 and complete review274;
their following identity checks preceded16:13:52 UTC. I reused
those complete reads here and rechecked the unchanged identities.
This does not enlarge the PM author's own formation reading:
its recorded old245 and acceptance append45 are distinct from
my later direct complete290 read. Root's complete PM review and
the sole author's actual reception remain the existing PM vote.

I newly read the continuous PB410--590 range for this preparation,
covering PB25--PB31 and the beginning of its fixed-source passage.
I do not claim a new whole746-LF PB main or477-LF PB review read
here. The pre-existing complete review is bound as evidence;
PW needs the stated original spectral and Gaussian source result,
not PB's early-prefix response budget.

For NG I previously authored and fully read the complete732 and
received root's full305-LF nonauthor review. In the present review
I newly read NG475--650 continuously and newly read the entire
review305 in one unclipped display. These new reads include the
whole susceptibility-to-Gamma derivation actually used by PW22.
Their identities were checked after these reads before16:43:51.
No second whole NG732 reading or independent NG vote is claimed.

The credited 202-LF susceptibility note concerns the infinite-state
correlation sum. Its immutable path and blob are recorded in NG
and its full review: research/critical-3d-ising-conformal-limit/work/susceptibility-bound.md,
pin27f594bc58edea146ca5e5fe31786d3809807ef5,
blob4e52753101323f8d104c95965d2e9829aebdff97.
The reviewed primary Duminil-Copin--Panis specialization, MMS and
infrared inputs are adopted with those recorded scopes. I did
not newly fetch that peer note or a primary paper for this review,
and do not inherit root's wider direct primary reading as my own.
The original critical completion source chain is likewise adopted
through the fully read PM/PMB records, with no fresh entire
SP/HC/primary reading or new vote assigned here.

I also actually read the complete B36 publication receipt158 in
source preparation, matching SHA256
097ef4603e0bb4117fc7645de57b8bfc0cc88c4591ebec75240c1e9e58accd03.
That is receipt intake, not a new remote publication verification
by me. Actual B35/B36 publication and the separate pending personal
HI reception do not become PW mathematical premises. No later
B37 commit or PW author acceptance is prefilled in this review.

## 11. Execution, scope and disposition

All mathematical checking above was analytic. Mathematical programs,
enumerations, simulations, numerical experiments, CAS and executable
proof-checker runs: **0**. Python was used only through uv run for
document identities, exact historical slices, labels, links and
control-byte checks. The B20 diagnostic was not rerun.

I freshly reread the entire root AGENTS.md and own ENTRY.md.
No AGENTS2 was read. I write only this new own-unit review;
the frozen main, formation, predecessors, peer units, shared files
and remote GitHub state are not edited.

The complete result is a reciprocal high-parity budget, its
combination with the linear bound on the same original Gaussian
label, and conditional consequences for ordinary original-law
window probabilities. It includes all mixed nonnegative probes
dominated by the original source and the stated far masks.

It does not prove that the matching mean is positive, that the
required window has positive actual probability, or that a large
original-history event has positive probability without that
hypothesis. Its upper bounds concern a lower-response certificate.
Even if that certificate vanishes, they do not upper-bound R_K
or the complete loss L_K. They prove neither the separate linear
early-query response budget nor positive macroscopic far source mass.

The actual lattice estimates still needed for pure-power
normalization, a unique all-real-mesh field and all Schwartz mixed
moments, non-Gaussianity, the full OS requirements and complete
Möbius/SCT covariance remain unpaid. With those limits explicit,
the entire PW1--PW22 manuscript and its unnumbered argument pass
with zero mandatory corrections. The author's later full receipt
and acceptance of this review remain separate actions.

