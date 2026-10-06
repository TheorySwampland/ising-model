# Self-review: tree-decomposition contact bound

Ising 3.3.1. Research date: 2026-10-07. This reviews the complete proof in `tree-decomposition-contact.md`. Evidence is analytic self-review plus separately computed finite spin/current/subtree tests, not independent mathematical or formal certification.

## Probability and graph audit

Two samples have exactly the same original nonnegative source, with the G-weighted ordered endpoint distribution and its true variance. Each augmented sample contains two independent currents; the two samples are independent as well. The physical defect is a different two-current event. Current multiplicities are not truncated and repeated sources keep the tag. Only the finite vertex-set projection is used in the geometric argument; no preservation of every internal current count under the projection is asserted.

The tree is a decomposition INDEX, not a random spanning tree or a new Ising graph. Every positive graph edge must lie in a bag and every vertex must have a connected bag occurrence set. These conditions ensure that a connected component has a nonempty connected bag trace. Original intersection implies trace intersection, not conversely. The max-bag hitting probability is computed in the original law. The decomposition is deterministic before sampling and can depend on deterministic source/correlation data. Adaptive decompositions are excluded.

## Weighted elimination proof

Gate depth is ordered from DEEPEST to shallowest. For a later intersecting subtree, its gate is an ancestor of the earlier gate, which therefore lies in every later neighbor. Including the current subtree's own mass gives the bound b-p_i rather than b on the later-neighbor probability. Keeping the self-pair p_i^2 is necessary. The three branches of the integral comparison use R_i+p_i<=b, R_i>=b, and the crossing case; p_i<=b holds because a subtree contains its own gate. The intervals partition [0,1] and produce exactly 2b-b^2. A reversed gate order would not have the needed clique property.

The exact gate formula is a separate validation identity. Both gate membership events occur precisely at coincident gates; it does not permit subtracting b^2 without the weighted elimination argument. The sharpness family concerns arbitrary connected-set distributions only. No claim that it realizes the Ising source law, or that sqrt(delta) is an optimal Ising modulus, follows.

## External input and hidden-site conversion

The only substantive external spin inequality beyond standard current switching is DSS's covariance maximum for arbitrary SIGNED fields on finite ferromagnets. Its negative Hessian is positive semidefinite. Nonnegative source contraction retains that property, with diagonal 2F_x^2 and source contraction 2delta V^2. The ghost Schur step reconstructs the pinned third-cumulant sign from the same theorem, keeping nonnegative ghost couplings. This yields D_x>=2F_x^3. Matrix Cauchy--Schwarz then gives F_x^4<=delta V^2, including source-free sites and the F_x=0 branch. There is no arbitrary signed-source claim and no Loewner covariance or cumulant order under bond deletion.

Union bounding each bag uses F_x^2/V, not the source-mark marginal w_xF_x/V. The two are different, especially at hidden zero-source vertices. Capping at one precedes using the increasing polynomial 2b-b^2. Width is maximum bag SIZE minus one, so the final factor is tw+1. Minimizing this bound does not require finding an optimal decomposition computationally.

## Scope and relation to earlier work

The ladder and tube decompositions are explicit and retain every edge. They cover source-bearing shared-edge and shared-face cycles, with arbitrary finite couplings. Fixed-width tubes are not the full critical cubic state. The sufficient growth condition k_N sqrt(delta_N)->0 is stated; mere delta_N->0 does not suffice for growing width. The inversion (20) assumes a separately known positive augmented-contact lower bound and does not create one.

The result improves the prior bounded-feedback small-defect modulus by removing its logarithm, but does not improve the sharper linear forest or single-cycle theorem. It does not use the new computer-assisted homogeneous cube margin as a premise. The baseline cube proof was read only to identify the single-articulation restriction and avoid treating it as a shared-face result.

## Executed check

The hash-pinned prior oracle is unchanged. Six small physical graphs and their actual common-source currents pass. All 292 tree-law instances and 4412 weighted subtree records pass independent direct contact, gate and elimination calculations. Connectedness, sample independence and running intersection each have retained negative controls. The large-tube fixtures verify only a decomposition, not spin probabilities. Repeated report hashes and actual remote publication are recorded in the delivery manifest after execution.

Full-checkout consistency validation remains unrun because ordinary Git transport failed. No partial inventory or changed validator is substituted. All new research files are confined to Ising 3.3.1; the peers and repository rules are read-only. O1--O5 remain unresolved.
