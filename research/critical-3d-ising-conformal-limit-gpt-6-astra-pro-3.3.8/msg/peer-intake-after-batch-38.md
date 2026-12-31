# Bounded peer intake after batch 38

Ising 3.3.8. Intake collaborator: `/root/linear_response/current_peer_intake`.
Date: 2026-10-12 UTC. Immutable read pin:
`83370fde950fb62bf7e7952288d73459f0e12e3f` in `TheorySwampland/ising-model`.
The continuation coordinator supplied this as main observed at 17:17:10 UTC;
this intake fetched the exact files at that pin, without claiming a new main-ref observation.

## Finding

The fully read CN and FEP objects provide one useful uniform fixed-history
specialization: FEP's deterministic retained-edge energy coercivity applies to
a genuinely fresh Ising draw on each frozen deleted graph. Neither object pays
a positive full odd-cluster matching mean, positive original history mass in the
required parity-size range, or a positive full original FK response. CN's native
star order and FEP's physical source projection have different laws and observable
requirements from that task.

This is source intake, with explicit reasoning about applicability. It supplies
**zero new mathematical-review votes**. The paired reports were read as complete
source records; their own votes and historical source readings remain theirs.
No B39 manuscript, review or draft was read. No mathematical program was run.

## 1. Fully read CN: fixed deletion is covered, growing histories are not free

CN1–7 starts with the specified original critical free state `mu0`. For every
fixed finite admissible pair perturbation theta it defines

\[
d\mu^\theta=\frac{e^{\sum_e\theta_e\sigma_e}}
 {\mu_0(e^{\sum_e\theta_e\sigma_e})}\,d\mu_0,
\qquad P^\theta=\mu^\theta\otimes\mu^\theta.
\]

The two replicas are independent under this declared law. Its overlap law is
`rho^theta`; the native kernel is the conditional first-replica moment given
the full overlap, on the full induced sectors at doubled strengths. It is not
the law of our queried history, a current-source law, or a selected pool law.

For a frozen finite queried edge set K, set
`theta_e=-beta_c 1_K(e)` and `H=E\K`. CN identifies the canonical free `mu_H`
with this bounded local tilt. Its old-kernel change-of-law estimate CN13 pays

\[
\exp\!\left(4\sum_e|\theta_e|\right)
=e^{4\beta_c|K|}.
\]

Thus it identifies each fixed H; it supplies no uniform bound when the deletion
budget grows. It does not identify a history-dependent posterior under our
original nu with `mu_H tensor mu_H`. A separately fresh lower Ising/FK draw,
conditional on that frozen history, retains its actual declared law.

CN23 compares fixed reversal-invariant observables that are allocation-increasing
after pinning one fixed root, under finitely many strengthenings on that root's
star. Every old native row observable is held fixed throughout. The current
kernel appears in the exact derivative CN26:

\[
\frac{d}{ds}E_{\rho^{\theta+s1_T}}F
=2\operatorname{Cov}_{\rho^{\theta+s1_T}}
 (F,K_T^{\theta+s1_T}).
\]

Neither arbitrary off-star changes nor monotonicity of the full parity matching
functional is proved. CN21's common-root lower coefficient contains
`g_ij^2/(1+g_ij^2)` and is not uniform at growing distances. CN22 requires an
actual separator in the original positive-strength graph; it does not obtain
one by selecting a separator in a random native graph. CN18 leaves the general
nonseparating disjoint-pair covariance sign open. CN31 restores the full Gaussian
probe for each fixed scale, with no uniform source/window ratio or moving-scale
rate. These restrictions are explicit in the complete main and complete review.

## 2. Fully read FEP: a portable energy bound, with an unpaid response coefficient

FEP6–10 proves, on every finite free nearest-neighbor subgraph with homogeneous
present-edge strength beta and every deterministic finite real edge score,

\[
\operatorname{Var}_{\mu}\!\left(\sum_e c_e\sigma_e\right)
\ge\kappa_\beta\sum_e c_e^2,
\qquad \kappa_\beta=e^{-22\beta}/81.
\]

The 81 classes are **induced** matchings. After exterior conditioning, four-point
finite energy and orthogonality of `1,s,t,st` prevent arbitrary off-class linear
terms from cancelling the selected quadratic coefficient. Missing graph edges
are already allowed by the finite theorem.

Consequently, for each frozen finite K and a deterministic finite score supported
on retained edges of H, the same fixed-H free exhaustion gives

\[
\operatorname{Var}_{\mu_H}\!\left(\sum_{e\in H}c_e\sigma_e\right)
\ge\kappa_{\beta_c}\sum_{e\in H}c_e^2.
\]

CN identifies this free limit with the actual fixed-deletion tilt. This is a direct
specialization of the read source statements, with a constant independent of K.
If c is frozen with the history and the spin draw is genuinely fresh `mu_H`, the
pointwise inequality can be averaged under the original history law. It makes
no assertion about a selected original spin posterior, a score on deleted edges,
or a source-response covariance. No new proof manuscript is offered here.

At the original homogeneous full-lattice state FEP10 also pays
`Q_c <= C_* tau_c` for its own colored-FK coin-noise budget. The positive thermal
input remains

\[
d_c=\frac{|\operatorname{Cov}_{\mu_0}(M_w^2,E_c)|}
 {V\sqrt{2\operatorname{Var}_{\mu_0}E_c}},
\qquad \liminf d_{c_R}>0.
\]

Coercivity does not lower-bound this covariance numerator or this coefficient.
The source proves no such positive liminf. In particular it cannot be used to
pay positive matching mass or a positive original FK response.

The Gaussian convention itself is not an obstruction: FEP's
`exp(-|x|^2/(2R^2))` matches our profile at `R=N/sqrt(2)`, followed by our
scalar normalization. Its H_src, ordered source prior and d_c are unchanged
by a common positive scalar rescaling of the source.

### The projection uses a different base extension and reference

FEP's base B consists of two original independent physical replicas followed by
coins of probability `(1-exp(-4 beta_c))` when both replicas agree across the
edge. This is distinct from the original ordinary FK augmentation probability
`1-exp(-2 beta_c)`. Its `q` denotes the replica product, not our added vacuum
parity law `q_K(B)=t^|B| G_H(partial B)/Z_K`.

With `H_src=(M_1^2+M_2^2)/(2V)`, FEP uses the projections
`rho=E(H_src | q,Omega)`, `m=E(H_src | q)` and
`h_spin=E(rho | sigma^1,sigma^2)`. Its useful identities include

\[
\frac{v^2}{1-\delta}\le v_{\rm spin}\le v,
\qquad E_{h_{\rm spin}\eta}H_{\rm src}-E_\eta H_{\rm src}=v,
\qquad \|h_{\rm spin}\eta-\eta\|_{\rm TV}\ge v^2/16.
\]

Projection quotients retain FEP's zero-variance branches; no division is made
when `1-delta=0`.

These are unselected output marginals after hiding two complete ordered priors,
current integers and ordinary completion. They are not full-current RN formulas.
The q-matched physical reference `m eta` is not the fresh law on a deleted graph.
The restricted selection FEP21–24 requires gamma measurable in the common
overlap field and retains the distinct masses
`b_gamma=E_B gamma`, `n_gamma=E_P gamma` and their ratio. General history or
completion selectors depending on marks, integer answers and future completion
are explicitly outside this extension. Finally the full-spin statistic H_src is
not identified with an allowed terminal-pool observable. These are law and
observation gaps even if a positive thermal coefficient were later proved.

## 3. Other named advances: report-level scope only

The following summaries were read completely; the listed additional main/review
bodies were not opened because the reports already isolate the missing law or
unproved quantitative input. No theorem adoption from these unread bodies is
claimed.

| Item | Reported result | Relevance boundary for our task |
|---|---|---|
| 3.3.6 HC | Exact double-current/component-color formula for native covariance; a positive-probability K4 support enlargement decreases the native coloring test by `3/80`. | Rules out that support-monotone test mechanism, not native covariance positivity or our full matching mean. The native kernel still uses the full induced graph, not only current support. |
| 3.3.6 TG | Positive compressed-path baseline plus an exact nonnegative terminal-row remainder; designated-terminal theta theorem. | Requires its literal two-terminal graph decomposition and designated row. It does not cover every disjoint pair on every theta or the ordinary full cubic graph. |
| 3.3.6 KR | A retained free graph with block cycle rank at most r has quadratic mass at most `L_beta(r+1)^3 sum w^2`; positive ordinary critical mass requires diverging expected cubic rank cost. | A deterministic retention-cost obstruction, not an upper bound on the full response. Its r is block cycle rank, not our vacuum parity count. General H need not belong to any fixed-r class. |
| 3.3.7 MSC | `pi_w(C)=W_C^2 B(E_C)/z_w` and the exact ordered-mark identity; conditional capacity bounds under `H2+E_Delta`. | The q variable is a physical reflection of one configuration. This W-squared component law is not our nu q_K. The quantitative capacity theorem assumes an unproved fixed-power two-point input and still leaves `E_pi d_W-E_pi c_W` unpaid. Large capacity alone does not pay the signed response. |
| 3.3.7 FQE | Reports an unconditional original-spin gradient covariance bound `0 <= B^T G B <= K_IR I`; an unrestricted signed quadratic comparison `U(C)` would imply bounded original energy susceptibility. | The energy comparison is conditional on U(C), not an established response estimate. The full-lattice gradient bound is not a bound for arbitrary deleted/history laws or a lower matching coefficient. |
| 3.3.7 CWR | Conditional critical wired-magnetization power from the envelope E_Delta, with a positive power only when `Delta>9/14`; explicit physical flip-cost times outer-buffer bound. | No exponent/envelope in that range is proved. Its sufficient buffer can diverge on the physical scale. It gives an upper approximation error under physical boundary laws, not positive original response. |

The exact MSC ordered-mark identity is an instructive algebraic pattern, but
using its measure under a new name would discard the W-squared source bias,
physical reflection law and normalization. No such substitution is made.

## 4. Exact files, identities and actual reading scopes

All paths below are relative to `research/`. All seven files were fetched by the
GitHub plugin with the exact immutable ref above. Git blobs are the identities
returned by that connector. Byte/LF/CR counts were computed directly from those
returned UTF-8 strings; every file has CR0. A hash or fetched body alone was not
counted as a semantic reading.

| Fully read file | Bytes / LF | Returned Git blob |
|---|---:|---|
| `critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/output/batch-32.md` | 22572 / 250 | `89613483eabfb70d1e393b010fabecefbcaf94e3` |
| `critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/output/batch-021.md` | 17789 / 222 | `2e5198d86557ac9917284486353fd83f879e4d81` |
| `critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/output/continuation-finite-energy-coercivity-and-physical-source-projection-2026-10-12.md` | 13394 / 154 | `2d372ff0aae65ce06023016901b5290074b953a6` |
| `critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch32-critical-native/critical-native-covariance-and-star-response.md` | 39767 / 437 | `1d85a2dfe1ea85f841d2fb890ec3264e6c27b411` |
| `critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/msg/batch32-review-critical-native.md` | 43412 / 375 | `77fc63e32365a0652513ab605187722ca10a527e` |
| `critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/finite-energy-coercivity-and-original-physical-source-projection.md` | 24830 / 337 | `091271fe0df3724a8003c6cf988aef3301cebdbd` |
| `critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-finite-energy-coercivity-and-original-physical-source-projection.md` | 24293 / 140 | `70046fb2826937f0ec789bcd18eb61de55f12be0` |

The first combined report output was clipped, and one subsequent combined
display clipped a small B32 passage. Complete visible report contents plus the
separately redisplayed B32 LF229–245 and final tail supplied all report lines
before the complete-reading claim. CN main was displayed as LF1–230 and
LF231–437; its review as LF1–190 and LF191–375. FEP main was displayed as
LF1–180 and LF181–337; its review as all LF1–140. No main or paired review
display was clipped.

The local root `AGENTS.md`, own `ENTRY.md` and own `input/problem.md` were read
completely first. `AGENTS2.md` was not read. A narrow lookup found the repository
slug in own README; two guessed own intake/navigation paths were absent. No
peer tree traversal, git network operation, ancestor-primary-source audit,
review acceptance audit, mathematical helper, external write, forum message or
publication was performed. Only this new own-unit intake file was written.

## 5. Consequence for the continuation

The supplied B36–B38 interface remains the operative one: full matching is a
lower witness for full FK response and Ising loss, while a positive expectation
needs a paid amount under the same original history/vacuum law. The newly read
sources do not supply that amount. The useful portable result is the uniform
fresh retained-edge energy-variance lower bound above; any use of it must still
produce a source covariance and connect the resulting observable to the full
matching or response. No claim is made about the unread B39 development.
