# Independent review of full-current boundary-source proliferation

Reviewer: flow branch of Ising unit 3.3.2, research batch 17, 2026-10-07 UTC. The complete current-branch draft /workspace/scratch/721cd34a7607/batch17-current-cut-source-proliferation.md, CP1–CP16 and its source/limitation record, was read. Its exact byte identity is recorded in the accompanying review ledger. All author and repository files remained read-only.

## 1. Verdict

**Pass.** In every finite homogeneous nearest-neighbor current graph containing the required box, revealing all internal integer counts produces an area-sized number of sources in the actual conditional exterior law, except on an event of probability at most \(\exp(-c_\beta R^2)\). The constant is uniform in the feasible source set and in the surrounding volume. The proof retains the true conditional partition function and is a statement about the original current law.

The finite theorem passes to each fixed-source free critical current by local count convergence. Its optional IIC application preserves the order of limits: first send the distant endpoint to infinity at fixed \(R\), and only then increase \(R\).

This is a precise obstruction to repeatedly applying a fixed-pair homogeneous full-lattice mixing estimate after full internal conditioning. It does not obstruct every exploration or establish that the induced ports are all connected to the original source, separated on macroscopic scales, or accompanied by macroscopic arms.

## 2. Conditional probability and the parity marginal

The weight factors exactly over the revealed internal edge set and its complement. For a feasible record \(k\), the source relation is

\[
\partial n_{\rm out}=A\triangle\partial k,
\]

so the true record probability and conditional law are exactly CP5 and CP6. In particular, the conditional normalization is \(Z_{A\triangle\partial k}^{E_{\rm out}}\), with the internal edges removed and all vertices retained. A positive record probability guarantees that this denominator is positive. Strict interior vertices acquire no residual source because every incident edge has been revealed there.

Summing all counts with specified edge parity gives \(\cosh\beta\) or \(\sinh\beta\), leaving the parity-sector weight \(t^{|\eta|}\), \(t=\tanh\beta\). The count of residual boundary sources is already a parity statistic of the complete integer record, so this marginalization does not replace the observable by a different current event.

## 3. Exact finite product structure after the quotient

The chosen \(m_R=R(2R+1)\) squares are genuinely vertex-disjoint. Their inside edges use disjoint adjacent pairs in the first boundary face; their other three edges lie either across the cut or beyond it. Every vertex and edge lies in \(\Lambda_{R+1}\), as required. Different third coordinates do not create vertex overlap.

Toggling a square preserves the full source set since a cycle has even degree at each vertex. Edge-disjointness gives a free action of \((\mathbb Z/2\mathbb Z)^{m_R}\), and on a fixed orbit the original weight is the exact product

\[
\text{constant}\ \prod_i t^{q_i(1-s_i)+(4-q_i)s_i}.
\]

Thus the toggle variables are conditionally independent. There is no assertion of independence of unconditional plaquette events, and no random-current FKG property is used. For \(0<t<1\), both outcomes have probability at least

\[
\min_{0\le q\le4}\frac{\min(t^q,t^{4-q})}{t^q+t^{4-q}}
=\frac{t^4}{1+t^4}.
\]

The extremal cases are \(q=0\) or \(4\); the other cases give a larger lower bound.

Only one internal edge is toggled on each square. It flips precisely the two selected interface source bits. If those bits differ, one source remains for both outcomes. If they agree, one outcome gives no source and the other gives two. The resulting indicators \(Z_i\) are therefore conditionally independent and each has success probability at least \(\epsilon_\beta\). Because the boundary vertex pairs are disjoint, \(P_R\ge\sum_iZ_i\).

The exponential Markov estimate in CP15 gives

\[
\Pr\!\left(\sum_iZ_i<\epsilon_\beta m_R/2\mid\text{orbit}\right)
\le \exp[-\epsilon_\beta m_R(1/2-e^{-1})]
\le \exp[-\epsilon_\beta m_R/8].
\]

The sign, factor \(1/2\), and constant \(1/8\) are all correct. Averaging over the finite orbit quotient proves the desired inequality under the original parity marginal and hence under the original full integer-count law.

The deterministic upper bound \(P_R\le|\partial\Lambda_R|=24R^2+2\), together with this lower estimate, justifies the phrase “area-sized.” This upper bound is merely geometry and adds no independence assumption.

## 4. Infinite-state passage

At fixed \(R\) and fixed finite \(A\), the event depends on a finite count vector. Its state space is countable and discrete; local weak convergence to the retained free-current law therefore passes every bounded function of that vector. Equivalently, convergence of its atom probabilities to a probability distribution gives total variation convergence on that finite-coordinate count space. No infinite-connectivity continuity is needed.

For a record \(k\) with positive limiting probability, each finite exterior conditional cylinder probability is a quotient of a convergent joint cylinder probability and that positive record probability. The finite conditional law in CP6 consequently has the claimed deleted-edge free-exhaustion limit. Consistency identifies a probability measure on the complete exterior count sigma-algebra. A record of zero probability is never conditioned upon.

The proof of existence and local convergence of fixed-source critical currents is retained from the unit's earlier current construction; it was not freshly rederived in this review. The present passage requires only that stated local convergence. The optional local IIC input has the same retained status; no new IIC construction is certified here.

## 5. Consequence and limitation

If the original endpoints lie strictly inside and far outside, none lies on the tested interface. The area of interface sources is therefore new in the exact conditional law. That law also lives on a graph whose interior edges have been deleted. It falls outside the original theorem's fixed number of independent full-lattice pair-source colors. A single many-source current cannot simply be identified with a product of independent pair-source currents.

The port count alone does not measure long connections. In particular, selected plaquette toggles can create ports through microscopic loops crossing the cut. A method that integrates those loops, keeps a different sufficient record, proves a many-source deleted-domain estimate, or finds a cancellation in the actual source-position covariance remains logically available.

This result provides no convergent primitive for the original Gaussian scale drift and no fixed pure-power amplitude. It should be adopted with its exact observation scheme and boundary-source meaning.

## 6. Evidence record

The derivation was reconstructed analytically from the entire author draft. The only finite inputs are the original current weight, parity sums, a disjoint-cycle group action, and an elementary exponential bound. No simulation, current enumeration, external critical exponent, or mathematical executable was used.

The source-state constructions are explicitly retained rather than reported as newly reviewed primary proofs. Metadata hashing identifies the reviewed text and does not certify its mathematics. No correction to CP1–CP16 is requested.
