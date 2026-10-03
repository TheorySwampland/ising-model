# Research status

Updated 2026-10-03. The [fixed mathematical target](../input/problem.md) is unresolved. Critical non-Gaussianity, pure-power normalization, a unique full field limit and special conformal covariance have not been established. The new occupation-law identification is CONDITIONAL on an assumed Gaussian spin tangent, not a proof or disproof of that tangent.

## Latest: conditional identification of the actual source occupation law

The [occupation-resolvent theorem](../work/source-occupation-resolvent.md) assumes a fixed nonnegative smooth source f with a positive plateau near the bounded Jordan observation region D; positive source-variance bounds; a normalized covariance envelope h_N<=K|x-y|^(a-3), 3/2<a<2, including diagonal cells; separated covariance/source-potential convergence; and Gaussian convergence of the undeleted spin fields with all mixed smooth moments. The last assumption implies the normalized fourth defect delta_N tends to zero. These premises have not been established for the full critical sequence.

Let S_N be the actual sourced-plus-sourceless marked current component and let mu_N be its cell-spread occupation measure, mass 1/chi_N per occupied vertex. Its limiting law on D is uniquely specified by

\[
 E e^{-\mu_f(g)}={\langle f,C_g f\rangle\over\langle f,Cf\rangle},\qquad
 C_g=C-C\sqrt g(I+\sqrt g C\sqrt g)^{-1}\sqrt g C,
 \quad g\ge0.
\]

The update is a well-defined compact-source resolvent expression; no whole-space inverse of C is assumed. All subsequences along the SPECIFIED Gaussian candidate sequence have the same restricted occupation law. This is not uniqueness of the spin-field limit. Uniform exponential occupation mass gives convergence of all fixed mixed occupation moments. In particular

\[
 E[\mu_f(dx)\mu_f(dy)]={2\over V}u_f(x)C(x-y)u_f(y)1_D(x)1_D(y)dxdy,
 \qquad u_f=C*f,\quad V=\langle f,Cf\rangle.
\]

The full k-point moment is the sum over all ordered path permutations of u_f at the endpoints and C along the path, divided by V. The old two-visit inequality is saturated only after the stated candidate limit; there is no finite-graph equality or general higher-visit bound being asserted.

For C(x)=c/|x|, this is exactly the occupation law in D of Brownian bridges with generator `(4 pi c)^(-1) Delta`, mixed with probability density `f(x) f(y) p_t(x,y) dx dy dt/V`. Endpoints and lifetime are random. It is not a fixed-time bridge, an infinite Brownian path, or a pathwise invariance principle for the discrete cluster. Occupation convergence does not identify full cluster supports or absorbing deleted domains.

## The new product-transport step and Gaussian transform

The [product theorem](../work/overlap-product-deletion-transport.md) takes two conditionally independent copies of the existing positive-source FK coupling. For every deterministic deleted set S and bounded compact test g,

\[
 E|Z_N(g)-Z_N^S(g)|^2\le C_g\ell_N(S)^{(2a-3)/a}.
\]

Z_N is the product of two independent original step fields; Z_N^S uses two fresh independent fields on the induced complement. The proof retains the positive coupling-error covariance d_S and estimates `4 integral |g(x)g(y)| d_S h_N`, with a near/far cutoff. It does not infer products from negative-Sobolev convergence. Source-current averaging uses E ell_N=delta_N.

For the forced-plus source transform the exact finite identity is

\[
 {1\over2V_N}E[(M_N+M_N')^2e^{iZ_N(g)}]
 =E_{Q_N}[e^{i\mu_N(g)}z_N^{S_N}(g)].
\]

Product transport replaces the deleted-background characteristic function by the original one with mean error at most `C_g delta_N^((2a-3)/(2a))`. On the assumed Gaussian limit, with T_g=sqrt(g) C_D sqrt(g) and v_g=sqrt(g) u_f, the product determinant is `det(I+t^2 T_g^2)^(-1/2)>0`, and the forced-source ratio is `1+(it/V)<v_g,(I-itT_g)^(-1)v_g>`. T_g need only be Hilbert--Schmidt; Wick centering and regularized determinant cancellation are retained. A positive exponential-mixture representation proves the Laplace formula without uncontrolled analytic continuation.

The restored independent charge-pairing theorem now has the exact candidate variance

\[
 E|\Phi_0(\mu_f)|^2={2\over V}\iint_{D^2}u_f(x)C(x-y)^2u_f(y)dxdy.
\]

For the unit-ball REFERENCE source its value is `10 pi^2 c^3`. One fixed smooth approximation gives a value greater than `9 pi^2 c^3`. Phi_0 is separately independent of the charge; a resulting Gaussian variance mixture says nothing by itself about non-Gaussianity of the original spin field.

## Charge-trace restoration and the boundary gap

The eight files of local commit `d1b045447abe87a48cc510f7ca99cb7fdfcfb473` were restored as `1a618192923518b921378407a7dd3df02ab572df`, on top of concurrent remote `8abc022c79eab4309fd08ca8fe20f97de3aa03cf`. Every file hash matches the original delivery. Its checker was rerun with a byte-identical report. The [restoration record](../input/restored-charge-trace-2026-10-03.json) supersedes historical unpushed wording; the earlier independent parallel boundary-screening work was not overwritten.

[Independent charge pairing](../work/annealed-current-charge-trace.md) permits removal of smoothing under the stated selected envelope and tangent. [Deleted charge traces](../work/deleted-charge-trace-boundary-layer.md) have squared transport error at most `C epsilon^(-6) delta log^2(e/delta)`. At allowed shrinking spatial resolution they have a positive candidate limit, while their exact microscopic pairing is zero. The two iterated limits need not commute. The new occupation identification sharpens that limit; it does not prove the missing uniform actual-deleted boundary-regularization estimate.

## Concurrent boundary-screening result retained

The [boundary theorem](../work/boundary-prediction-and-screening.md) uses actual free deletion L(S)=V-V^S, full original-boundary prediction P(S)=Var E[M|sigma_S], linear prediction Q(S)=F_S^T G_SS^{-1}F_S, and mixed-field suppression T(S)=V^S-E Var(M|sigma_S). It proves

\[
 L=P-T=Q+(P-Q)-T,\qquad 0\le T\le P\le V,\quad0\le Q\le P.
\]

For source-current clusters, with B=||G_D circ G_D||, A=sum_D F_i^4 and R=A/(BV^2), it gives E_Qw Q(C intersection D)/V>=k_*>=A/[V^2(2B-1)]>=R/2. The sharper k_* retains the two-visit subtraction. Since E L=V delta, E T/V>=k_*-delta. The previous conditional Coulomb smooth source has R>1/2 and would force order-one screening on a vanishing-defect branch. A positive prediction-weighted absorption fraction is still unproved. Deterministic one-edge, nonlinear-star and non-Loewner guards keep their original scope. No new screening estimate follows just from the occupation resolvent.

## Earlier results and unresolved obligations

The [FK source martingale](../work/source-martingale-deletion-coupling.md), [full local field transport](../work/random-deleted-field-transport.md), [operator stability](../work/random-deletion-operator-stability.md) and [capacity note](../work/source-cluster-capacity-and-deletion.md) retain their explicit hypotheses. Fresh deleted fields, source-biased replicas, masked fields and Gaussian Dirichlet fields remain distinct. The old capacity and singular-charge limitations are not removed by identifying an occupation law.

[Current collisions](../work/source-cluster-collision.md) use augmented currents, not the physical two-current defect event. [Selected scales](../work/selected-bubble-source-scales.md) require the stated strict inner-growth premise and outer comparisons; [operator tangents](../work/overlap-operator-tangent.md) additionally require separated covariance convergence. Infinite-state marginals are not replaced by free models on observation-sized boxes.

[Source-resolved kernels](../work/source-resolved-contrast.md), [cubic response](../work/cubic-defect-response.md), [direct channel comparison](../work/defect-preserving-channel-order.md), and [common-posterior Bochner](../work/common-posterior-bochner.md) remain parallel routes. A volume-uniform finite-strength response, critical posterior-gradient estimate, boundary absorption fraction or singular trace estimate is still missing. Forest/strip gaps, source inverse reductions and obstructions remain linked through [the earlier ledger](../work/research-ledger.md). The full conformal-limit conjunction is not completed.

## Verification

The new [checker](../checks/check_source_occupation_resolvent.py) uses nine Ising models, 2,587 untruncated parity-compressed current states, 81,608 original-replica transform summands and 54 forced-color factorization identities. Exact nested-FK covariance calculations cover 70 deleted domains, 572 coupling atoms and 916 signed product tests. An independently organized Gaussian Wick/series calculation checks 18 resolvent coefficients through degree six, with 1,227 Wick contractions, three Laplace identities and three killed-chain renewal checks. The fixed finite-background replacement guard has nonzero gap -139/1536. The Coulomb ball coefficient follows from the analytic angular integration and an exact rational reduction.

See [report](source-occupation-resolvent-checks.json), [source record](../input/sources/source-occupation-resolvent.json), [self-review](../work/review-source-occupation-resolvent.md), and [ledger](../work/occupation-resolvent-ledger.md). The restored trace checker and new checker were rerun locally with byte-identical reports and replayed in a clean directory. All acceptance calculations use integers/Fraction, no rounded eigenvalues, stochastic simulation or Gaussian quadrature. General claims rely on written analytic proofs and explicitly identified inputs. Other historical suites were not rerun. There is no independent-agent, proof-assistant or literature-wide novelty certification. All changes are confined to this unit.
