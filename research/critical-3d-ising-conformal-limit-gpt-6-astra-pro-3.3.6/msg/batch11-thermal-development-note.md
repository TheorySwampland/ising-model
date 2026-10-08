# Batch 11 thermal branch: development freeze and scope

Developer: thermal contributor. Date: 2026-10-09, Asia/Shanghai. No old proof or navigation file was modified. The following two complete manuscripts are frozen for separate nonparticipant review.

| Manuscript | Development SHA256 | Scope |
|---|---|---|
| [Forest and bridge response](../work/batch11-thermal-forest-monotonicity.md) | `1801fe626ea26b9468987012e895d2ce0f296adee7321df28356be42b38b7fd0` | FM1–FM14; arbitrary inserted pair at a forest, exact path cancellation, strictness, zero couplings, existing bridges in arbitrary graphs, restricted tensor consequence |
| [All-root upper attempt](../work/batch11-thermal-rooted-upper-attempt.md) | `2418655670e32545188839e91aeeaa62483851227b1473bb2d531ffc21263161` | RU1–RU25; minimization before source summation, diagonal deletion, exact component law, six-distinct-site connected counterexample, cubic comb extension |

## Positive result

At any finite zero-field ferromagnetic forest, every pair insertion satisfies \(\partial_{xy}U_4(J)\le0\), including pairs absent from the graph. The proof does not differentiate the tree monomial after leaving the class of trees. It differentiates each original moment using its unique-path parity ratio. The possible positive factor \(H(A-1)(B-1)\) is canceled when the insertion path meets both disjoint observation pair paths: it must traverse the entire central path, making the four cross ratios exactly \(c^{-2}\{AB,A,B,1\}\). If it does not meet both, that positive factor vanishes. This supplies the actual M4 premise at the forest and therefore the previously conditional initial bounds \(\|L\|^2\le2304A\), \(V_m''''(0)\le2496A\) there, using the frozen verified S6 input.

An independent bridge calculation proves the derivative sign for an existing bridge of an arbitrary finite ferromagnetic graph. For a two-site source on its endpoints, the result holds along the entire one-edge perturbation. For a general source on a forest, only the derivative at the forest is established; the positive-time rank-one perturbation can create cycles.

## Newly tested upper and actual obstruction

The six-point first-leg bound is applied at all six roots of each original source pair before source smearing. The constant diagonal source terms are discarded exactly, and the source fourth-cumulant subtraction is retained before taking a positive part. This candidate does respect independent physical components. It still fails a uniform squared A budget.

The explicit graph has a central source edge op, with p a leaf, and N observed dimers weakly attached at o. Source \(X=\sigma_o+\sigma_p\) has a nonconstant square. Since changing op does not affect the observer marginal, the actual positive response is zero exactly. The repaired upper has a positive entry at every two-dimer quartet. With \(\rho=t=1/2\), \(\epsilon=N^{-1/4}\) and explicit row-sum-admissible u, its squared norm divided by A is at least \(128(N-1)/57375\). All six physical sites of each source-observer tuple are distinct. A displayed induced cubic comb, with finite strong couplings chosen separately for each N, preserves at least half that lower bound while the actual response remains zero.

This is a failure of a newly proposed repair, not a rerun of the batch 10 source-first tensor. The order of minimum and source sum, source diagonal, exact subtraction, component factorization and finite connected cubic embedding are all specified. The physical critical model is not disproved. The example shows that the conditional normalization on a one-vertex attachment has not been respected by this family of root bounds.

## Inputs actually read

The developer read the root AGENTS.md and the unit's complete ENTRY.md, input/problem.md and input/README.md; then the complete batch 10 positive thermal manuscript and review, the thermal decomposition, the direct fourth-Ursell derivative attempt, the connected observation hierarchy, and the directional Laplace manuscript containing the DL7 first-root proof. These accepted inputs are used with their finite zero-field, original-source and formal-label conventions. The tree and bridge derivations themselves require no general monotonicity citation.

Targeted public searches for six-point tree bounds and tree-specific fourth-Ursell monotonicity yielded the already known Camia–Jiang–Newman paper and standard graphical-representation references. No new source theorem or alleged repair was adopted from those searches. In particular the existing counterexample to a constrained auxiliary proposition is not promoted to a counterexample to the unrefuted general monotonicity statement. The source search was reconnaissance; the complete mathematical inputs are either derived in the two manuscripts or identified as the unit's previously reviewed interfaces.

No graph scan or numerical model test was run. The only tool check after writing was a SHA256 and text-control-byte check. All new constants and cases are analytic. The developer's subsequent review of the spatial branch is a separate assignment and will not count as review of these two self-developed thermal manuscripts.

## Complete independent reviews and one definition clarification

The linear-source contributor completed separate full nonparticipant reviews of [FM1–FM14](batch11-thermal-forest-review.md) and [RU1–RU25](batch11-thermal-rooted-upper-review.md), both with PASS. The respective complete mathematical review objects remain the two original freezes in the table above. No mathematical correction was requested.

The RU reviewer requested an explicit convention for components with no source. The developer added one paragraph at the start of RU Section 2 defining \(X_b\), \(C_b=EX_b^2\), \(p_b=C_b/C\), the component-normalized response when \(C_b>0\), and a zero response without division when \(C_b=0\). The sum in RU8 can equivalently be restricted to positive-source components. No displayed formula, estimate, example or other part of either manuscript changed.

The clarified RU manuscript SHA256 is `47902575b97aae670731f1ccb5aa64db58e30d6e90ab50c81bd49f3a694b7aa3`. The FM manuscript remains `1801fe626ea26b9468987012e895d2ce0f296adee7321df28356be42b38b7fd0`. The clarification was returned to the original reviewer for explicit canonical binding. The subsequent assembly check of the batch report and navigation is a scope-and-publication check, not an additional independent mathematical review.
