# Forest source formulas: bounded postfreeze intake

Ising 3.3.3, 2026-10-08 UTC. Author-side read-only intake by foundation_audit. This record does not change the frozen FSR manuscript or claim an independent review of either FSR or these peer results.

The six complete peer 3.3.6 bodies retained in this directory were fetched at immutable commit `ef6a2f7b264e1d87250f3a842d6bcb09d12ab6f2` and read in full: query-even-mode.md and its review, tree-threshold-appendix.md and its review, physical-even-mode-calibration.md and its review. Each body matches its returned Git blob exactly. The mistakenly requested `msg/tree-threshold-review.md` did not exist; the link in the complete main identified the actual `msg/tree-threshold-appendix-review.md`, which was then read. No development checker or exploration output was fetched or rerun in this intake. Existing review verdicts are source metadata, not a new review vote by this reader.

The original full-allocation identities are already peer results. In the notation of FSR, put \(g_e=\tanh J_e\), \(p_e=(1+g_e^2)/2\), \(\eta_e=q_xq_y\), and \(\xi_e=(1+\eta_e)/(1+g_e^2)\). The source-pair prior remains \(\pi(a,b)=w_aw_bG_{ab}/V\), retaining repeated marks. Peer T3–T11 proves independent allocation increments and

\[
 m=\sum_{a,b}\pi(a,b)\prod_{e\in P_{ab}}\xi_e.
\]

Peer T12–T15 gives exactly

\[
 \operatorname{Var}(m)=E_{\pi\otimes\pi}
 \left[\prod_{e\in P_{ab}\cap P_{cd}}p_e^{-1}-1\right],
 \qquad
 \delta=E_{\pi\otimes\pi}
 \prod_{e\in\operatorname{conn}(P_{ab},P_{cd})}g_e^2.
\]

These are not new outcomes of the current forest-wide-source exploration. In particular the allocation construction and the edge-source affine specialization used in frozen FSR §2 are already consequences of these earlier formulas. FSR does not originate the tree conditional coupling \(2J\), the independent overlap edges, or the original source-pair normalization. The new result claimed by FSR is confined to its arbitrary connected branch observations, reconstruction estimate and \(t^2A/8\) sparse-revelation contraction. No sparse-revelation theorem or operator-normalized observation budget is stated in the six complete bodies just read. This is a bounded content comparison, not a repository-wide or literature-priority claim.

The broad-source results are stronger than a two-endpoint calibration and must be retained in further research. The exact seven-moment recursion T18–T24 covers arbitrary tree shapes, couplings and nonnegative weights; its regular-tree specialization preserves full leaf sources and can have \(\delta\to0\). At the binary threshold, A24–A25 implies

\[
 \lim\frac{\operatorname{Var}(f)}\delta
 =\frac{32\sqrt2-33}{3},\qquad
 \lim\frac{\operatorname{Var}(m)}\delta
 =\frac{16\sqrt2-18}{3}>1.
\]

The latter follows from the existing exact relation \(\operatorname{Var}(f)=\delta+2\operatorname{Var}(m)\); it is an algebraic conversion, not a new calibration. It excludes a putative forest bound \(\operatorname{Var}(m)\le\delta\). The appendix proves the fixed-parameter phases, a finite joint-threshold limit, and decreasing threshold ratios with regular branching. It does not prove a universal bound over arbitrary weighted or inhomogeneous forests, and it does not refute every such constant. The prescribed critical cubic law is not one of these exponentially growing, boundary-sourced tree laws.

FSR v1 remains exactly SHA256 `8c98a59bd9a782a79d4dfa7beb1356699191d7647e46a0467a42966c5fdc1daf`, blob `1f53c8372a0a8a733c703e8e6fb2777bd156f2ee`. This intake supplies the newly found direct attribution of its elementary tree input without changing its mathematics or independent-review object. The broader source investigation must start beyond the already established common-edge/connector formulas and preserve their original weighted source law. There were zero mathematical program runs, scans or checker replays in this intake.
