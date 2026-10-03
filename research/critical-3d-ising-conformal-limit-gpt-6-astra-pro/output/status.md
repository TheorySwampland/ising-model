# Research status

Updated 2026-10-04. The [fixed target](../input/problem.md) remains unresolved: critical non-Gaussianity, pure-power normalization, a unique full spin-field limit and special conformal covariance have not been established. The latest finite result controls fourth-defect growth under strengthening and signed perturbations. It does not supply a positive critical-response estimate.

## Latest: a positive resolvent transports the fourth tensor

The [resolvent theorem](../work/ursell-resolvent-strengthening.md) uses a finite free zero-field ferromagnetic pair model. Put G=E sigma sigma^T and U=-kappa_4 of the spins, with repeated labels retained. Increase couplings by tH, where H is symmetric, nonnegative, and zero on the diagonal. Two exact coupling derivatives are

\[
 \dot G=GHG-\sum_{i<j}H_{ij}U(\cdot,\cdot,i,j),
\]

\[
 \dot U=\sum_{r=1}^4(GH)^{(r)}U
              -\sum_{i<j}H_{ij}\kappa_6(\cdot,\cdot,\cdot,\cdot,i,j).
\]

The FOURTH and SIXTH zero-field signs are the published sign theorem recorded in CJN, arXiv:2207.12247v2, (6), attributed there to Shlosman. They are not a newly claimed sign theorem; repeated single-spin cumulants are not assumed zero. Finite positive-cone comparison yields

\[
 P_t=(I-tG_0H)^{-1},\quad
 G_t\le P_tG_0,\qquad U_t\le P_t^{\otimes4}U_0
 \quad\text{when }t\rho(G_0H)<1.
\]

All inequalities here are ENTRYWISE. Source contraction gives D_t(w)<=D_0(P_t^T w), not D_0(w) without transport. There is no fourth-tensor pair-flattening positivity assumption and no Loewner monotonicity asserted for true Ising covariance differences.

For w>=0 positive at the changed endpoints, if HG_0w<=lambda w and s=1-t lambda>0, then

\[
 V_0\le V_t\le V_0/s,\quad F_0\le F_t\le F_0/s,
 \quad D_0\le D_t\le D_0/s^4,\quad B_t\le B_0/s^2.
\]

The bubble B is the actual squared-correlation operator on the changed endpoints. Its bound uses a Loewner estimate only for the GAUSSIAN MAJORANT, then the Schur product theorem and entrywise nonnegative norm comparison. A source with zeros at changed endpoints can instead use the general tensor result with an independent spectral certificate; zero source weights cannot be used to ignore a separate block's spectral radius.

## Signed coupling boxes and their explicit source-law width

The [signed-neighbourhood theorem](../work/signed-thermal-neighbourhood.md) assumes H<=K and the source criterion with lambda<1. For every signed u with |u|<=H, K+u remains ferromagnetic and lies between K-H and K+H. The lower potential satisfies F_- >=(1-lambda)F_0 by integrating a four-point derivative bound using the original quantities. No spin row sum or lower numerical potential bound is needed. With s=1-lambda,

\[
 sV\le V_{K+u}\le V/s,\qquad
 D_{K+u}\le D_0/s^4,\qquad
 D_{K+u}/V_{K+u}^2\le(D_0/V^2)/s^6.
\]

This is raw-defect propagation plus a variance floor, not monotonicity of the normalized defect. It requires neither a Gaussian limit nor prior smallness of the stronger model's defect.

For reference amplitudes 0<a_e<=K_e, k=max_i sum_(e incident i)a_e and Hcal=sum_e H_e^2/a_e, applying the previously proved complete-weakening bound to K+H -> K-H gives

\[
 V_+-V_-\le \mathcal L
 =2\sqrt{\mathcal H}\left[2\sqrt{2D_0}/s^2
                 +\sqrt{8kB_0V_0}D_0^{1/4}/s^{5/2}\right].
\]

Every sign pattern has |V_(K+u)-V_0|<=Lcal. For fixed signed probes |z^j|<=c_j w, one coupling gives mean squared total probe error at most 4Lcal sum c_j^2. It glues two valid source-adapted FK couplings over their common upper spin law. It does not assert a signed-source or coordinatewise vector martingale. True spin covariance differences can be indefinite.

The same ORIGINAL raw quantities bound incremental signed perturbations after any genuine induced deletion, with zero remaining source handled directly. Geometries/profiles are externally chosen and final spin fields are fresh samples. Strong local Sobolev or singular-boundary claims are not inferred merely from finite-probe transport.

## Local scale consequence, with all premises retained

Take w_(N,i)=(N^3 chi_N)^(-1/2)f(i/N), with fixed smooth f>=0 and f>=f_*>0 on selected local endpoints. Assume O(N^3) selected bonds of bounded degree and original coupling >=kappa>0, chi_N->infinity, an UPPER potential bound F_i<=u_+sqrt(chi_N/N^3), and B_N<=C chi_N^2/N^3. These are explicit selected-scale premises; no lower bound on F_i or spin-covariance row-sum bound is assumed in this corollary.

For any bounded signed b_e and u_e=t b_e/chi_N, the source comparison constant is at most L|t| with L independent of N/profile. For fixed t_0 with Lt_0<1, all sign patterns with |t|<=t_0 have relative variance change at most C_(t0)|t| epsilon_4^(1/4), epsilon_4=D_0/V_0^2, and new normalized defect at most epsilon_4/(1-L|t|)^6. Thus a vanishing-defect sequence transports every fixed dominated probe law through this two-sided window. Full field limit existence/uniqueness is not proved.

The previous fixed-window square-root rate under stronger assumptions remains quantitatively better. The previous growing WEAKENING window t_N epsilon_4^(1/4)->0 remains valid and is not extended to arbitrary growing strengthening. A general envelope can be N-dependent only while its actual resolvent margin and cost satisfy the displayed finite estimate. The comparison radius is not identified with a physical critical threshold.

## Sharpness and two important guards

For n independent spins with M=n^(-1/2)sum sigma, V_0=1 and D_0=2/n. Adding theta/n to every pair, with fixed theta<1, gives

\[
 V_\theta\to(1-\theta)^{-1},\qquad nD_\theta\to2(1-\theta)^{-4}.
\]

A direct Hubbard--Stratonovich expansion, with a dominated first correction and its first four derivatives, proves this. It makes the fourth power in the source amplification asymptotically sharp, with a constant uniform in theta up to one. It also demonstrates that Gaussianity can persist with a DIFFERENT variance. The added interactions are long range and not the original critical lattice.

Outside the comparison range, adding 8/n to every pair can turn D_0=2/n into a defect at least n^2[768(1-r_n)^2/625-1], with r_n=(1/2)(2/3)^n. This follows from an elementary aligned-state partition bound and bounded magnetization. Individual increments tend to zero, but their collective spectral size does not. No unconditional arbitrary-strength extension is valid on that basis alone.

## Earlier results and unresolved obligations

[Weighted thermal response](../work/thermal-response-metric.md), [finite tilt/energy independence](../work/weak-thermal-tilt-independence.md), [scalar curvature](../work/thermal-curvature-kernel.md), [bare energy and Wick squares](../work/microscopic-energy-and-wick-square.md), [finite-bond resummation](../work/finite-bond-resummation.md), and [diffuse-tree guards](../work/branching-source-response-guard.md) retain their statements. No new nonzero microscopic heat response follows from upper defect control.

[Parity cores](../work/parity-core-source-comparison.md), [minimum-cut allocation](../work/optimal-cut-allocation.md), [electrical contact](../work/electrical-source-contact.md), [source packing](../work/many-source-deletions.md), [boundary screening](../work/boundary-prediction-and-screening.md), and [conditional occupation laws](../work/source-occupation-resolvent.md) remain parallel routes with missing critical contact/absorption input. [Selected scales](../work/selected-bubble-source-scales.md) still require strict growth hypotheses and [operator tangents](../work/overlap-operator-tangent.md) their separate convergence premises. Infinite-state window marginals are not replaced by same-size free boxes. Earlier ledgers and restoration mappings remain authoritative.

## Verification

The [standalone checker](../checks/check_ursell_resolvent.py) treats ten models. Direct moment derivatives are checked against 1,632 sixth-sign/cumulant identities with repetitions and 574 covariance derivative identities. It verifies 2,884 finite fourth-tensor transport inequalities, 30 exact PSD majorant/bubble certificates, 108 signed-box models, 216 signed-probe comparisons and 84 induced-domain amplification bounds. Source pullback is separately checked by direct scalar moments. Fifteen binomial-histogram comparisons and six exact first-correction coefficients check the mean-field calculation; three large-strength finite guards are separate.

See [report](ursell-resolvent-checks.json), [sources](../input/sources/ursell-resolvent-strengthening.json), [review](../work/review-ursell-resolvent.md), and [ledger](../work/strengthening-ledger.md). Acceptance uses Integer/Fraction arithmetic. Actual arctanh coupling changes are only bounded above in positive comparison matrices/costs. PSD tests handle zero pivots; no rounded eigenvalues certify an inequality. Final reports are rerun and byte-compared, including unchanged sparse-response and complete-weakening reference scripts. The all-size signs and asymptotics rely on attributed results and written proofs, not finite regression. No independent-agent, proof-assistant or literature-wide novelty certification is claimed. All changes stay in this continuation unit.
