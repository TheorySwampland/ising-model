# Proof self-review: native free-box localization

Research date: 2026-10-06. Baseline: `52f0157c128abeb6454e63df2eb7f0e2f3dd578a`. This is a self-review of [the written proof](native-component-finite-volume-localization.md), not an independent-agent review or formal certification.

## Claim-level checks

**Exact finite record law (3)-(9).** The component record retains ordered source marks, all its vertices, and every internal occupied parity edge. All crossing edges are absent; unmarked exterior even components remain summed. The even partition is distinguished from the current partition, including every cosh factor. Vertex insertion has only even boundary sets and nonnegative GKS coefficients. Its log-supermodularity gives the direction of (5). This yields domination on every inside record by the correctly normalized free-domain law. The positive part of the measure difference is exactly on escaping records, which proves equality in total variation. The product equality uses the same one-sided sign on all-inside tuples. Repeated endpoints are never discarded.

**Reconstructed reflected screen (10)-(15).** The actual separator marginal has weight q times Z squared, not q times Z. Boundary Walsh coefficient positivity gives an averaged partition-ratio inequality; no signed-field pointwise comparison is used. The signed ghost-current expansion is absolutely convergent, and switching preserves its total-current sign. After grouping the outside partition is squared and positive. Cauchy--Schwarz gives the screen; zero g or g_0 is treated without division. All six planes are treated in one even torus with their companion fixed planes. Augmentation is used only as an upper bound on native boundary hitting, not as a substitute for native pair meeting.

**Critical passage (16)-(23).** The local parity cylinder formula was derived by removing the observed edges and converting the remaining high-temperature partition to a local spin tilt. Its rational form was checked separately against full parity sums. Critical Gibbs uniqueness identifies both torus and free spin limits. For fixed N and R, an exit is witnessed by its first boundary hit inside the closed radius-R cube, so the event is local even when the entire marked component is not known to be finite. The uniform upper bound then proves finiteness. Only afterwards is the complete-record law passed to total variation. No assumption about infinite sourced-current paths and no interchange of growing-source and outer-volume limits is hidden here.

**Uniformity and constants (18)-(21).** The source may be arbitrarily concentrated or scale dependent, but must be nonnegative and supported in the inner cube. Cauchy--Schwarz with the radius-2N spin sum gives V >= W^2 chi_N/(2000 K N^3). MMS gives g(s) <= 27 chi_s/s^3 and the sliding infrared bound gives chi_s <= K(s/N)^2 chi_N. With s=2(R-N), the constant is 12 times 2000 times 27 divided by 2, namely 324000 K^2. The radius condition is R >= 2N >= 2. The original temperature is unchanged; no critical exponent or plus-magnetization rate is introduced.

**Transport (24)-(30).** Native theta uses the free box's own source-pair normalization, so its additive error follows from product total variation. The variance loss follows from summing the stronger inside-record inequality. Ordinary FK source-biased inheritance then supplies the already established L2 coupling. For higher moments, merging lower FK components preserves even incidence of every labelled tuple. If the lower parity condition fails and the upper holds, an upper Wick pairing exists while no lower pairing does. Summing yields (28); Holder gives (29). GKS domain order permits absolute domination for signed mixed probes. The true finite variance is retained in the fourth-defect correction. This gives continuity, not cumulant monotonicity.

## Executed checks

Command, from this batch's unit directory:

```sh
uv run --offline python checks/check_native_component_localization.py --output output/native-component-localization-checks.json
```

The report records seven exact finite models, including a cubic cell, cycles, a weighted path, repeated marks, zero couplings, and disconnected graphs. It checks 91 induced domains, 681 inside-record comparisons, 140 component factorizations, 296 local parity-cylinder identities, 2001 elementary log-supermodular faces, and 1183 fourth/sixth-moment modulus inequalities with rational powers cleared. Three additional reflected graphs check the untruncated augmented-current hitting bound, and 12544 integer geometry/constant checks cover the rounding and volume factors.

The spin and parity oracles enumerate independently. Augmented current multiplicities are summed through exact induced partition functions and connected-component recursion, not truncated. The finite checker does not establish critical uniqueness or the infrared theorem and cannot certify the uniform infinite-lattice quantifiers; those rest on the analytic proof and named primary inputs.

## What remains

The successful conclusion is the actual critical-lattice uniform free-box localization theorem. The positive finite-box native meeting estimate still has to be proved, with a margin larger than its localization error. The colored-FK fragment capture comparison and the plus-boundary ratio remain unproved and distinct. None of the original O1-O5 obligations is marked complete.

The central research registry and its generated views are left unchanged because a complete checkout is unavailable; the full repository consistency checker has not been run. Only the pro unit's new proof, source record, self-review, executable check and result are part of this batch.

## Concurrent-work check

Before publication, main advanced to `9cf207a731e1cd4fe2ef705fe726364481974c35`, a merge retaining the inspected baseline. The comparison lists only changes in the read-only second unit. Its new native-component Laplace note was read in full; it proves an attenuation-to-mass quantile implication while retaining an unproved critical variance drop. Its new Gaussian slab result was also inspected at statement level. These do not supersede the present exact native TV/localization theorem. Publication is based on the new main tree and preserves all concurrent files. The pinned proof dependencies used here were unchanged.
