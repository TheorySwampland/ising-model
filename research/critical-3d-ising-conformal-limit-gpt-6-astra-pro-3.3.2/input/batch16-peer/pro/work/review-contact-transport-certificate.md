# Self-review: bounded contact transport certificate

Ising 3.3.1. Research date: 2026-10-07. Baseline `49de38a5dab790eb44688f978bf5aa303f2bb6f2`. Analytic self-review with separately implemented exact finite calculations, not independent mathematical certification.

## Original experiment

Q uses the original common nonnegative source, its G-weighted ordered pairs and the true variance V. A sample uses one sourced and one vacuum current; the independent pair defining Theta uses four. Delta is the physical two-current event. The inherited switched measure nu is neither independent nor normalized; its mass is 1-delta and each marginal is Q(S)V_(H minus S)/V. GKS is used only for nonnegative-source variance under free deletion. No disputed fourth-cumulant bond monotonicity, R-moment estimate, current stochastic ordering or naive event inclusion is imported.

The residual r=Q-nu_1 has mass delta. Adding r tensor r divided by delta gives a genuine coupling with exactly Q marginals and at most delta meeting. The delta=0 case uses nu directly; delta=1 is harmless since the residual product then has unit mass. This coupling is a mathematical construction, not a claim about physical independent currents.

## Transport and dual

Middle network arcs have capacity two while the whole flow has mass at most one. Thus a minimizing cut never pays for a middle arc, and every positive residual pair is forbidden; omitting this detail would leave the completion argument incomplete. A maximizing REAL flow exists by compactness. The residual-path proof supplies a cut without assuming termination of a rational algorithm at irrational input. The implemented finite algorithm uses fractions and is independently checked by flow/cut equality.

The neighborhood in the Hall expression is DISJOINTNESS. Starting with A, F=A minus N(A) is intersecting by symmetry, and N(F) is contained in N(A) minus A. This proves the reduction, including zero deficiency and empty family, without an unproved half-integrality step. h_F has values -1,0,1 and satisfies h(S)+h(T)<=0 only on disjoint pairs. Intersecting families are not required to share one common vertex. The lower bound does not assume the signed integrand of the previous four-current interface is positive on each current configuration.

The transport cost is the smallest intersection among ALL couplings of Q with itself, not among independent couplings. Formula (8) puts it BELOW the physical delta and independent Theta. It is neither Theta nor an equivalent reformulation of its vanishing. Independent equal-source spins and the abstract row/column example keep this distinction explicit.

## Observation, robustness and finite crown

A record's intersection relation must be certified for every underlying component consistent with it. Empty observations can be paired with themselves without certified contact. Pushforward of any full coupling proves the observation lower bound; it does not assert that every observed coupling can be lifted preserving every geometric relation. A [-1,1] witness costs 2 times probability TV. Its constraint must hold on unseen as well as sampled states. The sharp two-singleton continuity example checks the factor two.

On the crown, the four source leaves have weight one and all hidden core vertices have weight zero; every edge is K=log4. Disjoint components have total core count at most four. Therefore the +1/0/-1 majority witness is deterministic and admissible before any probability calculation. Its value, optimality, and strict gaps over the two listed prior functionals are verified by exact rational arithmetic. The graph is not a critical lattice marginal. The actual physical delta is separately calculated rather than inferred from the transport value. The count table includes source components wholly outside the core.

## Critical limitation

No new uniform critical source expectation is proved. The theorem applies in genuine finite critical boxes and can pass a separately established bounded expectation lower bound through the original free-volume order; this is a conditional application, not a constructed non-Gaussian limit.

The count-only obstruction is distinct: normalized occupied masses of disjoint sets add to at most one, and every pairwise incompatible mass family lies strictly above one half. Its Hall value is at most its probability and hence at most twice its mean. The original one-visit identity and F_max^2/V=O(chi_N/N^3)=O(1/N) then prevent a positive limiting count-only certificate. The outer-box threshold is allowed to depend on fixed N but not on the chosen observation weights. This does not bound the full topology-sensitive dual. No exact exponent, all-scale regular variation or joint current limit is used.

## Evidence and maintenance

Seven physical fixtures retain nonuniform/zero sources, hidden vertices, zero coupling, disconnected components, and repeated labels. Induced-spin Q equals independent untruncated current Q. The switched completion, optimal flow, cut and bounded dual are checked separately. Fifty-eight abstract laws give 1812 exhaustive Hall-subset checks; coarsening and continuity are independently tested. The crown is the only claimed collective finite strict improvement. Raw count-class totals describe single-current tables, not enumeration of all four-current tuples on the largest fixture.

The exploratory deletion-operator spectral diagnostics did not produce a theorem, are excluded from the new proof and are not used as numerical evidence for any critical claim. Repeated exact report bytes and actual publication hashes are recorded separately. Full-checkout consistency and central generation remain unrun after the ordinary Git DNS failure; the old verifiers, peer units and original obligations are unchanged. No retry or alternate routing of the previously blocked separate manuscript occurs.
