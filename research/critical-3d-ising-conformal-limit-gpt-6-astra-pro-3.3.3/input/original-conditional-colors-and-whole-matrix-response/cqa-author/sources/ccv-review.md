# Proof self-review: actual colored-fragment capture

Research date: 2026-10-06. Baseline: `b9f89a746ec93a45897366370e86a1d2cbf63a2c`. This is a self-review of [the written proof](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/current-colored-variance-capture.md). It is not an independent-agent review or a proof-assistant certificate.

## Critical checks of the bridge

**The geometry measure is tilted, not replaced.** Equation (5) is a probability measure on ordered source marks and colored geometry. Its endpoint marginal is w_a w_b G_ab/v; its unmarked geometry marginal is S/v times the ORIGINAL geometry. The identity for epsilon in (13) uses exactly this size bias. The check rejects replacing it by the unweighted geometry. Zero pair correlations are handled in the raw formula, and repeated endpoint labels remain as marks.

**Both current marginals have the original coupling.** Sampling n_1 with sources a triangle b and n_2 sourceless is the starting point. The 2K current appears only AFTER conditioning their total and its component overlap signs. The count of distinguishable link allocations is 2^{m-|V|+k}; uniform overlap coloring cancels 2^k. Equations (10)–(12) then match the actual source-conditioned overlap marginal exactly, including the 2^{-|V|} factor and both current partition functions.

**Sprinkling uses the correct temperature and domain.** At conditional current coupling J=2K the added edge probability is 1-exp(-J)=1-exp(-2K). It produces FK parameter 1-exp(-2J)=1-exp(-4K). Added edges must stay within equal-overlap domains. The independent spin/Bernoulli oracle and untruncated two-current oracle agree at every endpoint/overlap/bond record. Wrong-temperature and cross-overlap sprinkling both fail the exact marginal test.

**The sufficient event is a path, not complete colored containment.** The entire odd graph of n_1 is contained in omega. Therefore a source path within the query edge set suffices to capture its colored connection. The native marked component staying in a buffer is a further sufficient condition. A colored cluster can exit and still retain its source connection internally. No one-arm upper bound for colored clusters is inferred.

**No finite-domain covariance order is smuggled in.** The proof establishes epsilon_col <= e_native. The previous native proof gives epsilon_free <= e_native. Two quantities bounded by the same third quantity are not thereby ordered. Thus the long-standing E_col Q_B >= v_B^f comparison is still not established, and the new theorem does not rely on it.

## Exact critical passage and uses

For fixed N,R,w, take genuine free outer boxes. Every internal colored fragment observable is a function of finitely many spins and independent edge uniforms. Native escape is a first-boundary-hit cylinder event, and the prior local parity tilt formula identifies its limit. Passing (15) and then applying the already proved uniform escape estimate gives (17). Growing-source uniformity comes from that explicit bound, not an exchange of limits or a fixed-source exhaustion assertion.

Only the finite full-connectivity identity is required for this passage. At fixed finite source, the new capture theorem itself implies the full infinite colored connection identity by monotone convergence. Field and fourth-moment inequalities can be passed through finite outer boxes as well; they do not require a stronger uniqueness claim for all random doubled-domain Gibbs states.

The original-variance defect bracket follows from conditional fair coloring, R=S-Q>=0, upper-Wick moments, and Holder. Psi is nondecreasing, so replacing epsilon by rho is valid. The recolored pair need not have independent replicas or an Ising law at finite L. These facts are retained when invoking the earlier W2, compact H^{-s}, and mixed-moment bounds. None establishes existence of the target field or a positive lower bound on its fourth defect.

## Executed verification

The new checker passed on nine finite models, including repeated marks, hidden vertices, nonuniform positive weights, cycles, a complete four-vertex graph, zero couplings, and disconnected components. It compares 3,580 source-tilted states, verifies the original single-parity marginal, and checks 151 queried edge sets, 24 source-containing domains, and 453 defect-modulus inequalities. Current multiplicities are summed exactly through five edge states; no finite integer-current cutoff is used. Negative controls reject the two wrong sprinkling kernels and omission of the quadratic-source size bias.

The checker was run twice using uv run --offline; its reports were byte-identical. The previous native-localization checker was independently rerun from the pinned downloaded source and its result matched the committed report byte for byte. These are exact finite regressions and self-checks. Critical uniqueness and the infrared bound remain named analytic inputs, and an independent mathematical review is still distinguishable from these checks.

The repository-wide consistency checker was not run because a complete local checkout remains unavailable. The checker was not modified to accept an inventory fallback, and the central registry/generated views have not been regenerated. This batch writes only new files under the pro unit. The capture part of its existing active route now has a proof; the independent positive-defect part remains open.

## Concurrent publication check

Before the branch update, main advanced to `df0ab2120b8e4501b7fcb83079325935a73b7076`. Its comparison with the inspected baseline shows seven commits changing only the read-only second unit. Its `msg/native-localized-mass.md` was read in full: it adopts the previous native localization theorem and derives a conditional local mass quantile and a vanishing defect bound, while retaining the positive intersection gap. It does not replace this actual colored-fragment capture theorem. The current batch is applied to the new main tree, preserving every concurrent file; the pro proof dependencies are unchanged.
