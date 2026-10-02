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

## Entry points

[README.md](README.md) gives orientation; [output/status.md](output/status.md) records the current result and open obligations. `work/` contains full derivations, and `checks/` contains executable finite checks.
