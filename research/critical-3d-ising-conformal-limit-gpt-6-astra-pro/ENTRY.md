# Research entry

## Start

1. Inspect the current local and remote branch state; integrate compatible changes before writing. Keep concurrent work intact.
2. Read [current status](output/status.md) for the active question, challenger and source qualifications, then the [fixed problem](input/problem.md) for its exact quantifiers.
3. Read the selected route's proof and primary-source records. Use [CATALOG](CATALOG.md) for targeted lookup, not as a mandatory reading list.

Only this pro unit is writable. The predecessor, the separate second research unit and repository instructions are read-only. Follow the repository's `AGENTS.md`; run Python with `uv run` and compute locally, not with Actions. Commit coherent batches and use non-forced branch updates after checking concurrent changes.

## Evidence standard

The [plan](input/research-plan.json) is the current decision source. O1–O5 remain separate obligations. State which obligation a result advances, every reused hypothesis and the exact proof/source dependencies. Distinguish finite regression, conditional deduction and results for the prescribed critical lattice. A successful checker or a historical “rechecked” label does not replace proof inspection.

Read the [CJN reassessment](work/reassessment-2026-10-04.md) before importing thermal or cumulant monotonicity. Inequality (43) is refuted; assertion (7) is not refuted but its proof gap is unresolved. The [CJN-free repair](work/cjn-free-response-repair.md) restores the finite sparse-response bound, not arbitrary original-to-weakened defect domination. Historical assertions remain subject to these qualifications even when opened directly.

Preserve useful mathematical evidence and correct errors explicitly. Remove obsolete operational state and redundant summaries once their substantive content has a proper home. Unreviewed [recovery material](input/recovery/README.md) is optional evidence to inspect when a route needs it, not a startup restoration task.

Keep at most one active route and one genuinely different challenger. After two auxiliary-only batches, reassess the named original obstruction. The plan, rather than the latest commit or an old ledger's next-step paragraph, chooses the current route.

## Maintain

From this unit:

```sh
uv run --offline python checks/check_research_consistency.py
uv run --offline python checks/check_research_consistency.py --write
```

Use the second command after changing the plan or file set, then review the generated diff and rerun the first. The checker requires a full checkout and indexes actual files; there is no pinned-inventory fallback. Run the relevant mathematical checker separately. A validation report can be written outside the unit with `--write-results /tmp/ising-pro-consistency.json`.
