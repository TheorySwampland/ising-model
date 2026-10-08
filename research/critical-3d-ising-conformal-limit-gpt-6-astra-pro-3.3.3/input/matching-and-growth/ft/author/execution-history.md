# Actual mathematical execution history

This author exploration is separate from every frozen SP object. No old proof, checker, report, freeze or count was changed.

Five mathematical-exploration Python invocations are confirmed in the currently recovered tool record. This is not an assertion that the entire continuation's history has been recovered:

1. An inline `python` program attempted `import sympy as s` before evaluating the path-six cumulant. It exited with `ModuleNotFoundError: No module named 'sympy'`. No mathematical calculation or assertion was reached.
2. The same intended SymPy computation was attempted using `/opt/codex/runtimes/codex-primary-runtime/dependencies/python/bin/python3`. It failed on the same first import. No mathematical calculation or assertion was reached.
3. An inline standard-library `Counter` program generated all 15 formal perfect matchings, used the five edge-cut parity monomials for a path with labels at its six vertices, and printed the exact cumulant, all 15 fixed-matching sums and their differences. It exited successfully. Its exact cumulant output was `[((1, 2, 1, 2, 1), 4), ((1, 2, 3, 2, 1), 12)]`. The full original 15-case output remains in this task's tool transcript. It was exploratory polynomial expansion, not an independent review or proof for all graphs.
4. An inline standard-library integer-polynomial program generated the 64 edge subsets of a homogeneous six-cycle, grouped their monomials by parity boundary, expanded the formal sixth cumulant and one specified excluded matching `((0,1),(2,5),(3,4))`. It exited successfully. The entire four-line original printed output was:

```text
Z {0: 1, 6: 1}
U6 Z3 {7: 24, 9: 80, 11: 24}
W Z3 {5: 8, 7: 12, 9: 24, 11: 12, 13: 8}
(2W−U) Z3 {5: 16, 9: -32, 13: 16}
```

5. One execution of the saved `exact-fixtures.py` is confirmed in the currently recovered record, with the exact command:

```sh
python /workspace/scratch/028fc82c1e64/fixed-matching-sixth-exploration/exact-fixtures.py > /workspace/scratch/028fc82c1e64/fixed-matching-sixth-exploration/exact-fixtures.stdout.json
```

It exited zero. The entire raw standard output from that execution is the unedited `exact-fixtures.stdout.json`. The program uses only Python's standard library and no filesystem input. Its code can run in a migrated packet directory without historical scratch paths. The output path in the command is only a shell redirection, not a runtime dependency. The fixed source copies and source manifest are not inputs to this checker.

The saved run verifies two three-variable six-leaf tree moment/cumulant formulas and their 30 fixed-reference matching cases, the one homogeneous six-cycle identity by 64 edge subsets, and the one fully doubled three-site repeated-label identity. There are zero numerical parameter samples and no random seed. Each tree inequality still requires the analytic topology reduction, cut-crossing count and `[0,1]` comparisons proved in the manuscript; these are not replaced by a finite numerical grid. Counting these cases as 30 independent proofs or as 30 graph-parameter tests would be misleading.

During final packet reconciliation, two earlier files were found in the original scratch directory and preserved unchanged: `recovered-history/tree-and-cycle-matching-exclusion.md` (SHA-256 `dc200b8c29dcc6981a99ab21c15a53119c7db5763bfcaaf3ca044b26905c5305`) and `recovered-history/exact-fixtures-report.json` (SHA-256 `58f9e56b908df86e6bc4381698581fb50596a3ce14a94ed79e2b28314824041e`). The earlier report is byte-identical to the presently documented saved stdout. Its generation operation is not recovered: it could reflect an additional prior saved execution or a save of an already counted calculation. Timestamps and existence alone do not distinguish these. Root confirmed it had received no corresponding old saved-checker execution receipt. We therefore preserve the provenance uncertainty and infer no new execution count from that file. The earlier text's claim of author-frozen status is historical text; no accompanying earlier freeze was found in that directory during reconciliation. This packet's actual freeze is independent and newly created.

The old author text was read in full only after the current manuscript had been written. Its mathematical scope matches the same-author tree/cycle result; it is not a second investigator's proof or an independent review. The original directory, its earlier two objects, and the known current files are preserved. This separate packet directory prevents further provenance reconciliation from rewriting either version.

Source searches, file copies, SHA-256/Git-blob recomputation, metadata creation and readback are not mathematical program runs. The two dependency failures are not silently counted as successful tests. The documented saved checker output is one confirmed author-side verification, not a nonauthor vote or a replay by a second reviewer. Total historical execution count is unresolved beyond the five confirmed invocations above.
