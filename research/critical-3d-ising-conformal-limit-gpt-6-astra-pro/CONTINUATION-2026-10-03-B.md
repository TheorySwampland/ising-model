# Continuation B — covariance obstruction and an even-gap route

Research date: 2026-10-03. The authoritative fixed-lattice target remains [input/problem.md](input/problem.md) in the repository. This additive handoff follows [the previous continuation](CONTINUATION-2026-10-03.md). It does not modify the predecessor or overwrite the concurrent canonical status files.

## New established results

[Overlap covariance inflation](work/overlap-covariance-inflation.md) disproves a universal fixed-factor bound on linearly tilted overlap covariance over finite ferromagnetic models. Exact subdivision maps a pinned midpoint overlap covariance to an ordinary Ising energy covariance at doubled temperature. Critical square-torus energy fluctuations give an unbounded norm while the unconditioned covariance stays bounded. Finite fields suffice. A homogeneous leaf-cloud construction produces a second family with fields tending to zero and covariance amplification tending to infinity; its degrees grow. The first family is bounded-degree but uses growing fields. Neither is the fixed critical cubic model.

[The even spectral-gap criterion](work/even-spectral-gap-criterion.md) replaces all-tilt pointwise covariance control with a lower bound on the even Poincare gap of the complete Gaussian observation law. A gap gamma>1 on a single window [alpha/B,tau/B], together with the source-profile ratio A/(B V^2)>=c>0, implies a positive normalized fourth defect with explicit constants. Conversely, a vanishing fourth defect under that ratio assumption forces the actual posterior source-square function to have an even Rayleigh quotient at most 1+delta somewhere in such a window. No critical gap lower bound has been proved.

## Evidence and boundaries

Both proofs have labeled self-reviews and exact standard-library checkers: [inflation checks](checks/check_covariance_inflation.py), [spectral checks](checks/check_even_spectral_gap.py). The energy-growth input is the known exact two-dimensional torus asymptotic, with [source normalization audit](input/sources/critical-energy-variance.json). The tests verify finite identities and algebraic constants; neither tests nor source citations are represented as a proof for critical Z^3. No independent-agent or formal-proof certification is claimed.

The actual remaining non-Gaussianity target is a model-specific exclusion of the low even posterior mode, for example through a gap above one on the fixed inverse-bubble window. Merely citing ferromagnetism or covariance-matched Gaussian behavior is insufficient. Pure-power normalization, full-law uniqueness and special conformal covariance remain separate unsolved obligations.

## Local publication state

The last live remote base checked was cfbd0fe7bc5a65c684234fdcc33484374fa5e48e. The previous four unpushed commits end at f1cce90f74d0da0d2d9f688f89114df4a3793c13. These two further coherent batches are exported on top of that local head; see [provenance](input/continuation-provenance-2026-10-03-B.json). The complete six-commit series is supplied separately for replay on the remote base. These records do not claim that a remote push occurred. The current connector exposes reads only and ordinary Git transport failed DNS resolution.

Run the new checks from this unit with `uv run --offline python checks/check_covariance_inflation.py` and `uv run --offline python checks/check_even_spectral_gap.py`. Each accepts `--write-results <path>`. They write only the explicitly requested report and perform no network operations.
