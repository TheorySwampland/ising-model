# Research entry

## Objective

Continue the fixed-model problem in [input/problem.md](input/problem.md): construct the specified full, pure-power, non-Gaussian conformal scaling limit of critical nearest-neighbor Ising on Z^3, or give a strict negation with the same model and quantifiers. Auxiliary theorems are progress, not completion of that objective.

## Workspace and provenance

* Write only within `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/`.
* The predecessor `research/critical-3d-ising-conformal-limit/` is read-only. Do not edit its files, root-level status, or repository instructions.
* The inherited starting commit is `5318328d10ccb2f469af4134f4d691abe71783bb`. See [input/provenance.json](input/provenance.json).
* Follow the repository's `AGENTS.md`. Run computations directly in the available environment, with `uv run` for Python. Do not use GitHub Actions for computation.
* Commit on `main` in coherent batches, preserving concurrent changes and using only fast-forward ref updates. Ordinary git transport is preferred; the initial environment could not resolve github.com, while the authenticated connector worked.

## Evidence standard

Read predecessor results as candidate inputs. Identify every reused hypothesis and independently check any lemma on which a new theorem depends. Do not treat earlier review counts as proofs. Distinguish exact algebra, finite tests, conditional deductions, and results for the actual critical lattice. Record failed routes with their scope. Do not claim independent-agent review unless an independent agent actually performed it.

## Mandatory reading order and current source alert

Read this entry, [the generated current status](output/status.md), and the chosen route's proof/dependencies before continuing. Use [the complete catalogue](CATALOG.md) to locate preserved material; the most recent commit is not automatically the highest-priority route.

The [2026-10-04 reassessment](work/reassessment-2026-10-04.md) found that a predecessor warning about CJN's coupling-monotonicity proof had been lost during continuation. Auxiliary inequality (43) has a checked counterexample; Theorem 1 (7) itself is not refuted. Treat imports of the latter as explicit hypotheses unless a separately checked proof repair is recorded. Alternating cumulant signs are a different input. The [current-Hessian repair](work/cjn-free-response-repair.md) recovers the finite sparse-response bound without the disputed monotonicity, but does not recover arbitrary original-to-weakened defect domination.

## Continuing and maintaining the unit

[research-plan.json](input/research-plan.json) holds the live obligation, route and declared-dependency decisions; the status page is generated from it. Every new claim must identify the original obligation it advances, its hypotheses and its exact proof/source dependencies. A conditional consequence of small fourth defect is not a positive critical defect. Inspect older source audits before reusing a theorem or claiming a result is new to this project.

Preserve existing proof, source, checker and report paths and bytes unless a specifically justified correction is required; distinguish historical assertion text from current status through the overlay. Add a focused derivation with its limitations rather than automatically creating another ledger/review package. A catalogue entry is not a certification. The consistency checker validates declared metadata and links, not mathematical truth or undeclared dependencies.

Run `uv run --offline python checks/check_research_consistency.py` in a full checkout. After changing the plan or adding material, use its `--write` option and review the generated status/catalogue diff. In a partial connector workspace only, use the explicit `--snapshot input/archive-inventory-2026-10-04.json` mode; that mode checks known paths and does not claim to have read unmaterialized historical files. Run the relevant mathematical checks separately.

Keep at most one active route and one genuinely different challenger. After two auxiliary-only batches, reassess against the named original obstruction. Thermal-window refinements are currently parked pending a calibrated nonvanishing response mechanism. The next route is an audited, same-source native-current meeting lower-bound problem, as specified in the plan; no new positive critical estimate is asserted.
