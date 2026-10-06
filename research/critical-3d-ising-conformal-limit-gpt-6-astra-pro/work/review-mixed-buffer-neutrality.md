# Self-review: mixed-current buffer neutrality

Research date: 2026-10-06. Inspected baseline: `adfe082d4cecef17f4d1b6b2e08324464f5623b5`. This is a self-review of [the derivation](mixed-buffer-exterior-neutrality.md), not an independent-agent review, an external referee report, or a formal certificate. The general critical conclusion rests on the analytic argument and its stated source dependencies.

## Finite law and normalizers

The three experiments use source variances V_H, V_D, V_D, respectively. The comparison is on complete marked **full-support** records contained in D, whose internal current weights are identical. The remaining partitions are Z_(H minus C)^2, Z_(D minus C) Z_(H minus C), and Z_(D minus C)^2. These are current partitions, with all cosh factors retained. Vertex-set log-supermodularity gives r_H<=r_D. The resulting lower sandwich has factor V_H/V_D, not its reciprocal. Summing it proves e_M <= (e_H-ell)/(1-ell); ell<1 since the source in D is nonzero. All positive measure differences against the DD law occur outside D, proving the exact TV equalities. The HH/DH comparison gives only an inequality. This is not an order on all current configurations.

## Restricted exposure and the comparison kernel

The exposed restricted record R consists of ordered marks and the complete vertex set S, not the full internal current counts or the crossing counts. Both source marks lie in S because the first current has its sources in D and is supported in D. The exterior of that first current is sourceless on D minus S. The second current's crossing parities produce sources on H minus D, and its exterior is the positive source mixture (12). The proof keeps all source marks when a=b and treats zero source partitions only as zero-weight sectors.

The comparison preserves the actual law of R. It replaces only the conditional law of the displayed exterior variables by the corresponding free sourceless product. It is not asserted to preserve a globally compatible current after changing the exterior while fixing incompatible crossing counts. The exact conditional and joint TV errors follow from disjoint parity supports, not from an estimate of a likelihood denominator. Nonempty induced sources imply a positive crossing edge and hence full escape. Empty source sectors can still attach by even edges, so no reverse inequality is asserted. The four-cycle conditional error 9/34 remains a guard against an all-histories statement; its averaged error is 81/706.

## Critical passage

The reused reflected inequality already bounds the augmented **full** current component. The old proof then bounded the odd component by inclusion; that inclusion is not reversed here. Equation (22) supplies a current-count cylinder formula with two original spin tilts and a summable factorial envelope. The exact finite-edge class-cylinder formula was checked independently as well. Critical spin uniqueness identifies torus and free-box limits; first-boundary hitting is a finite-edge event. The source-positive variance lower bound cancels W^2 chi_N against the MMS/sliding-IR estimate, leaving 324000 K^2 N/(R-N).

For finite outer domains, monotonicity of the particular HH exit event follows from complete-record factorization (8), and bounds it by the infinite-state event. No finite free box is incorrectly assumed to have all six reflection symmetries about displaced faces. The infinite exterior statement uses only finite deletions S. Its finitely many possible source sets remain near the fixed buffer boundary. The zero-field source correlations on each finitely deleted graph converge through their selected free exhaustion. This constructs the conditional source mixture in the infinite graph. Disjoint local parity supports then establish the TV identity anew. Weak convergence by itself is not claimed to imply total-variation convergence. No uniqueness of every Gibbs state on a random induced domain is required. The additional original/mixed infinite record comparison (25) separately proves component finiteness: a sourceless component lies inside a finite repeated-source double-current component, and the finite-domain first current joins only finitely many of these. Countable finite-record convergence then gives TV convergence by the discrete Scheffe argument; this is not inferred from arbitrary infinite-configuration weak convergence.

## Executed regression

From the unit directory:

```sh
uv run --offline python checks/check_mixed_buffer_neutrality.py --output output/mixed-buffer-neutrality-checks.json
```

Two executions produced byte-identical reports. Nine finite models checked 2,345 inside complete-record comparisons, 335 full exterior-mixture identities, 96 conditioning records, and 698 local class-cylinder formulas. The exact current pair enumeration summed 57,695 parity/support class states with no cutoff on integer multiplicity. Independent spin sums supplied all source partitions and source-variance normalizers. The checker includes hidden zero-weight vertices, coincident marks, unequal couplings, zero couplings, disconnected graphs, whole domains and one-omitted-vertex guards. These finite tests do not verify an infinite-lattice rate by extrapolation.

The local archived bytes of `native-component-finite-volume-localization.md` and `restricted-component-boundary-sources.md` match the corresponding pinned remote Git blob hashes. This verifies identity of the inspected source bytes, not an independent certification of every historical theorem.

## Remaining obligation and concurrent work

The error theorem applies to a deterministic large buffer separated from the source support. It does not make the error small in a domain obtained by deleting a nearby random native component. The restricted mixed triangle inequality and positive native meeting remain unproved. The early floating explorations of stronger eventwise inequalities are excluded from the mathematical evidence. No original O1-O5 requirement is marked complete.

During preparation the remote advanced to `f0b3f4bdf6165b10c6b543626709258e0f2dc13d`. The compact comparison with the inspected baseline lists four commits changing only the read-only second unit, including thermal-grid localization. No pro proof or input dependency changed. Those new parallel proofs were not independently certified by this path comparison and are not inputs here. Only the five new pro files are in this export. A full checkout was unavailable; the repository consistency checker and regeneration of the central status/catalogue were not performed or replaced by a partial-inventory check. The delivery manifest records separately whether this batch was actually published.
