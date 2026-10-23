# Repository Guide

## Architecture

* `research/<unit>/`: workspace for one task.

* `navigation/`: the Finding DAG of existing results and open gaps across research units.
    * `index/`: generated pages for AI sessions.
    * `artifact/`: generated pages for human reading.
    * `dev/`: workflow, script, data and work records that generate both.

* `sidecar/`: non-authoritative material related to research units.

* `template/`: templates related to research units.

## Task Routing

* When initializing a research exploration unit, read `workflow/exploration-initialization.md`.

* When initializing a Lean formalization unit, read `workflow/lean-formalization-initialization.alpha.md`.

* When building or updating the Finding DAG, read `navigation/dev/README.md`.
