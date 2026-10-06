# Research entry — start here

Read [HANDOFF.md](HANDOFF.md) before choosing the next task. This is the 2026-10-06 handoff of the existing pro unit, reconciled against live `main` at `af2cfee5ba27e5cc4e9b71d02ba26905b43466f0`. A later Git head takes precedence; inspect it before writing.

## Fixed objective and scope

The authoritative [problem](input/problem.md) is unchanged: the full pure-power, non-Gaussian conformal scaling limit of the specified critical nearest-neighbor Ising model on Z^3, with all stated moment, OS and Moebius quantifiers. O1--O5 remain open. Auxiliary theorems and counterexamples in different models are not completion.

Only `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/` is writable. The predecessor, the separate `critical-3d-ising-conformal-limit-2` unit and repository instructions are read-only for this task. Follow the repository's `AGENTS.md`; compute locally with `uv run`, never with Actions. Commit coherent batches to `main`, reread its head and use non-forced fast-forward updates.

## Reading order

1. [Handoff and publication state](HANDOFF.md), then [current status](output/status.md).
2. [Fixed problem](input/problem.md), [live decision registry](input/research-plan.json), and [catalogue](CATALOG.md).
3. The chosen route's proof and primary-source records. Read the [CJN reassessment](work/reassessment-2026-10-04.md) before importing thermal/cumulant monotonicity.

The current sufficient capture target uses an ordered large-window limit or actual capture, not vanishing boundary ratio along the full source sequence at fixed dilation. Keep at most one active route and one genuinely different challenger; after two auxiliary-only batches reassess the original obstruction.

## Recovery and validation

[The recovery manifest](input/recovery/manifest.json) records 46 exact local-only source files, now preserved in ten verified recovery groups. They are recovered archives, not silently installed work files or certified claims. Verify with `uv run --offline python checks/restore_handoff_sources.py`; explicit per-capsule expansion refuses conflicting live bytes. The historical uniqueness draft requires an additional quarantine override. Do not apply stale front-page patches.

Run `uv run --offline python checks/check_research_consistency.py` in a full checkout. In a genuinely partial connector workspace use `--snapshot input/handoff-inventory-2026-10-06.json`; this mode reports unread bodies rather than pretending to verify them. Use `--write` only to regenerate current status/catalogue. The old registry, fronts and checker remain verbatim at `*.pre-handoff-2026-10-06.*` / `checks/check_research_consistency_pre_handoff.py`. The old checker is archival, not the current CLI.

Metadata checks do not certify mathematics or undeclared premises. Preserve historical evidence; record source corrections explicitly. Never infer random-domain uniqueness, a scale-uniform positive defect or any CFT obligation from successful finite regressions.
