# Research status

Updated 2026-10-03. The fixed critical-lattice proposition remains unresolved. This unit has not established the pure-power normalization, unique full law, non-Gaussianity, or special conformal covariance required by [the target](../input/problem.md).

## Completed finite-model results

The [original star theorem](../work/star-overlap-information.md) proves J_D(s) <= 32 s^2 B_D R_D(0) for arbitrary nonnegative sources and observations on a finite ferromagnetic star, including optional hub sampling, symmetric noise, and the stated attached-component cases.

The [weighted refinement](../work/weighted-star-tree-attachments.md) proves J_D(q) <= 32 Lambda_D(q) R_D(q), where Lambda_D(q) is the operator norm of diag(sqrt(q)) (G(d,e)^2) diag(sqrt(q)) and R_D(q)=(1/4) sum_d q_d F_d^4. There is no smallness assumption. Its core-transfer theorem preserves the norm and profile factor under arbitrary source-free tree attachments, allowing observations throughout them. Source support spread over several junctions remains outside that weighted theorem.

The [source-response recursion](../work/tree-source-message-recursion.md) gives exact closure of the likelihood and five conditional responses for arbitrary tree source support. Its positive, unnormalized sector update preserves a moment cone. This is an identity and positivity result, not the uniform information inequality.

## New comparison for arbitrary sources and finite cycles

The [cycle-syndrome theorem](../work/cycle-syndrome-information-comparison.md) gives, on every finite connected graph,

\[
J_G(H;S)\le\frac{2^r}{Z_{\rm HT}(t)}K_G(H;S),\qquad r=|E|-|V|+1.
\]

Here H may be any square-integrable target of a first-spin system independent of the zero-field Ising noise. K_G is the averaged explained variance from relative first-spin products among selected vertices in the same independent bond-percolation component, with edge opening t_e^2. On trees the coefficient is exactly one, for arbitrary source and observation support and arbitrary depth. On a unicyclic graph it is 2/(1+product_cycle t_e), unchanged by adding source-bearing tree branches. H=M^2 recovers the current research observable.

The proof keeps all fundamental cycle syndromes as observed data, uses convexity of explained variance in each independent noise sign's squared mean, and identifies the erased endpoint experiment with component-relative products. Selecting the ferromagnetic syndrome costs its exact probability p_plus=2^(-r) Z_HT. It does not certify the desired K_G <= C Lambda_D(q) R_D(q) estimate.

## Sharpness and rigorously excluded shortcuts

The [sharpness note](../work/noise-percolation-sharpness.md) proves that the opening t^2 cannot be uniformly lowered while retaining a depth-independent prefactor, even for a homogeneous path with a nonnegative two-endpoint source. On any two-pin tree experiment, K=(1+G(u,v)^2)J, so this comparison is within a factor two.

The coefficient-one cycle extension is false on a nearest-neighbor square. At t=1/3, an adjacent two-spin source gives J-K=208216736/10510676073>0; the failure persists for every 0<t<=1/3. This is a finite auxiliary comparison counterexample, not a counterexample to the infinite critical model. The corrected theorem remains valid.

In a homogeneous L-by-L-by-L cubic box, edge-disjoint plaquettes give 2^r/Z_HT >= [2/(1+t^4)]^[L floor(L/2)^2]. The present worst-sector conditioning cost is therefore at least exponential in volume. A source-sensitive loop estimate is still needed.

Nor can K be bounded by adding the exact information in its separate parity groups before averaging: a four-vertex path has joint-to-separate ratio (1+epsilon^2)/(2 epsilon^2), which diverges. The rare bond pattern responsible has probability epsilon^4(1-r^2); that probability must be retained. The averaged weighted inequality is not disproved.

## Verification

The earlier reports retain their stated checks: 99 hidden-sign cases, 1,290 star inequalities and 24 channel comparisons; 16 weighted-table identities, 160 weighted inequalities, 490 root-channel bounds and 16 PSD checks; and 5,952 normalized-response plus 5,952 sector comparisons, 64 root checks and 243 bridge-block checks. They were not rerun or retrospectively independently certified in this batch.

The new [comparison checker](../checks/check_cycle_syndrome_information.py) was executed locally with exact rational arithmetic. It passed 200 interpolation identity/chord checks; 126 fixed-mask comparisons on nine graphs and ten prior variants; 206 syndrome-probability atom checks; 190 erased-endpoint/parity identities; and ten heterogeneous-mask averages. See [its report](cycle-syndrome-information-checks.json).

The [obstruction checker](../checks/check_noise_percolation_obstructions.py) passed 22 two-pin tree identities, three exact cyclic counterexamples, 23 rational square identities, 36 path-threshold checks, a coarse-graining guard, the nonadditive parity-group guard, and nine plaquette geometry checks. See [its report](noise-percolation-obstruction-checks.json). Both reports record script hashes; the second also hashes its helper.

The universal statements rest on written proofs and labeled self-review. The tests are separate computational implementations, not independent-agent review or proof-assistant certification. Literature-wide novelty is not claimed.

## Remaining route

The new all-tree comparison changes the representation of the general-source problem without solving its final weighted estimate. A useful next bound must control multi-component parity information with the original bond probabilities and covariance/source profiles. For cubic boxes, simply paying the probability of the positive cycle syndrome incurs exponential volume loss; dropping the cost is already false on a square. The original five-response route remains available alongside this comparison route.

The predecessor is unchanged. All new work is confined to this unit; see the [ledger](../work/research-ledger.md) and [provenance](../input/provenance.json).
