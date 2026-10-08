# Batch 003 synthesis: independent scope audit

**Reviewer:** information_flow.  
**Audit boundary:** the complete report and source ledger were read once and compared with the five approved manuscripts and their review records. This is a scope and provenance audit; no approved proof was reconstructed again and no checker was rerun.

**Files inspected:**

- `output/batch-003.md`, final SHA256 `f0241bfeb65eea2f43e34f575c99628eee12dab68d991ff10436654e5974e49e`.
- `input/source-003.json`, SHA256 `de90961a4415b98b9d322d0bd86398c0b0e852f9c62f8947e2f8fd6fe41f343d`.

**Disposition: PASS.** The mathematical synthesis and source boundaries agree with the approved manuscripts. Root repaired the two local scope clarifications below; the reviewer inspected only those final changes and verified both final file hashes. No requested correction remains. The source ledger and all research manuscripts were unchanged by this audit.

## Completed report clarifications

1. In Section 2, the phrase “They remain separated in \(W_2\) by at least \(\sqrt3-1\)” was replaced by the explicit asymptotic statement
   \[
   \liminf_nW_2(\nu_{{\rm FK},n},\nu_{{\rm HB},n})\ge\sqrt3-1.
   \]
   This now states precisely the limit inferior approved in the cluster manuscript (C33), without claiming that lower bound at each finite size.
2. In Section 3, first bullet, “on any ferromagnetic graph” was replaced by “on any finite zero-field ferromagnetic graph”. The following separate extension to fixed support in the specified infinite critical state was retained. This makes the finite/infinite boundary of the approved time-response construction explicit.

## Scope confirmed

- The original-state response estimate uses the actual infinite critical free state and variance-normalized Gaussian sources. Its new long-time localization is along susceptibility record scales, with no bound on their spacing. The report does not turn this into a full-mesh theorem, a fixed pure-power normalization, a dynamical exponent, or a positive fourth-deficit lower bound. The absolute early-time integral estimate and late-time remainder agree with RS14–RS18.
- The complete-graph benchmark retains the exact pair coupling \((1-n^{-\alpha})/n\), the open interval \(1/3<\alpha<1/2\), variance normalization for the fourth deficit, and all-moment spin convergence. It is used only to rule out graph-uniform ordinary-FK comparisons, not as a counterexample to the cubic problem. The random-graph hypotheses, contiguity direction and separate spin-derived uniform integrability match the approved proof.
- The ordinary one-replica FK law, its \(S_2\) tilt, selected-cluster interpolation, and endpoint law are kept distinct from the two-replica colored agreement construction and from the heat-bath endpoint law. Equality of scalar zero-bias outputs is credited as the inherited uniqueness principle and is not promoted to equality of endpoint laws. The Maxwell calculation is the approved limit mechanism.
- The Taylor and cone examples refute stronger proposed mechanisms. They are not presented as counterexamples to the unresolved actual-orbit inequality \(C_a(t)\le0\). The finite test coupling is not identified with \(\beta_c\).
- The positive finite gap atom and pendant-path attenuation concern finite connected graphs and a source concentrated near a path endpoint. Their homogeneous critical cubic embedding is stated, as is their distinction from the infinite full-lattice growing bulk source. The periodic-torus global gap theorem is not used as a source-mass theorem.
- The peer polynomial correction, prior variance subtraction, classical zero-bias principle and monotone-eigenfunction antecedents retain their attribution. Adopted proofs and scope comparisons are distinguished in the ledger; no native/current law or two-replica variance ceiling is transferred to ordinary FK. The fixed-source infinite FK interface does not become a scale-uniform cluster estimate.

The verification summary describes the saved exact or numerical checks as finite evidence for formulas. The asymptotic statements rely on the approved written proofs and the declared external inputs. There is no additional mathematical conclusion in the synthesis, and no claim that any part of the full non-Gaussian conformal scaling-limit target has been completed.
