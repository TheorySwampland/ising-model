# Self-review: cycle-syndrome information comparison

Written 2026-10-03. This is a self-review with separately implemented exact finite checks, not an independent-agent review or a formal certificate.

* The first-spin prior, target, and its mean stay fixed while the *second* noise law is interpolated. Allowing the target to vary with the interpolation parameter would invalidate the calculation.
* Equation (7) uses all output letters. The paired-output formula and the factor of two were checked against direct rational tables, including signed target masses and nonuniform input laws.
* The endpoint replacement carries an observed flag. Merely replacing the noise mean by its square without that flag is a different channel and is not asserted to dominate the original experiment.
* Fundamental syndromes are functions of independent edge noises. Their conditional Ising laws and the probability 2^(-r) Z_HT were checked directly, including signed chord sectors. Conditioning on the all-positive syndrome is postponed until after the averaged inequality; it is paid for explicitly by 1/p_plus.
* At a zero/one endpoint, compatible syndrome-conditioned noise configurations are uniform over one fair sign per open component. The known gauge corrects observed products, not the first-spin prior. Thus arbitrary source weights and even non-Ising first-spin laws do not create a missing gauge factor.
* Relative products within a component are the complete informative data. Revealing the component's absolute root spin or all first-spin edges in its pin hull would be a further, potentially very lossy, relaxation.
* Zero or one observed vertex gives zero information for every target, because the second replica retains a fair global sign. Empty masks, zero edges, and isolated one-vertex graphs were included.
* The graph coefficient is one on trees and 2/(1+product_cycle t) on a unicyclic graph. It has no universal volume-independent bound on cubic boxes. It must not be silently discarded when extending tree arguments to loops.

The exact checker passed all stored cases. Those finite tests do not prove the general statement or the missing estimate K_G <= C Lambda R; Sections 2-4 of the theorem note provide the universal comparison proof. The original critical Ising continuum problem remains unresolved in this unit.
