# Monotone raw defects and many-deletion batch

Research date: 2026-10-03. Read remote baseline: `98ac873d746a4b9b18b0989b136fe457ee948daf`. Only this continuation unit is writable; the predecessor and all repository-level files remain unchanged.

The starting question was how much source loss successive genuine deletions can accumulate. A preliminary route based on fourth-order martingale remainders would improve the old square-root continuity bound, but primary-source checking found a stronger existing theorem: Camia--Jiang--Newman already prove monotonicity of correctly signed zero-field Ursell functions. This batch explicitly adds that dependency instead of treating raw fourth-defect monotonicity as an unsupported assumption or as a new result.

The domain-control note derives D_4^S<=D_4 with the isolated-source correction, a linear fourth-moment loss bound, and a domain-uniform finite-probe Gaussian approximation whose covariance remains that of the actual deleted model. It explicitly rejects monotonicity of the normalized defect. The source/coupling hypotheses are preserved.

The many-deletion note uses the raw monotonicity in exact current recurrences. Accepted ordered k-packings have mass at least 1-binom(k,2)delta and unnormalized final loss at most k delta. The actual unweighted sequential process has an even simpler squared-variance drift, yielding mean final loss at most 2m delta. Thus a hypothetical delta_N->0 branch permits a growing number m_N=o(delta_N^(-1)) of source deletions with negligible total source loss. Under the earlier spatial and Gaussian-candidate assumptions, fixed occupation tests refresh uniformly and empirical characteristic averages have an explicit martingale bound. The microscopic contact question survives this strengthening.

Exact finite checks cover current and spin laws on all needed induced graphs, all ordered packing histories, a separately implemented unweighted Markov recursion, normalized-monotonicity and source-size guards, and signed high-moment coefficients. All computation is local through uv. The CJN theorem is an attributed primary input, not certified by these finite checks. Self-review is labeled.

Ordinary Git transport was retried and failed DNS resolution. Authenticated Git-data writes are available, so publication is planned as one coherent main-branch commit without force or temporary branches. Final ref, authorized changed paths, unchanged predecessor subtree and blob hashes must be read back rather than inferred from commit-object creation. No plugin-cache deletion is claimed.

The outcome is sharper physical-loss bookkeeping and controlled growing populations on a CONDITIONAL vanishing-defect sequence, not a positive critical fourth-defect limit. The actual boundary/contact estimate, pure-power normalization, unique full spin-field limit and special conformal covariance remain open obligations.
