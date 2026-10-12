# Designated nonauthor review of the bounded-seed two-port estimate

**Unit:** Ising 3.3.9. **Date:** 2026-10-12 UTC.  
**Reviewer:** Lacia /root. **Role:** designated nonauthor, nonblind reviewer of the complete frozen TPS manuscript.  
**Decision:** **PASS for TPS1–TPS7 as unconditional finite-network statements; PASS for TPS8–TPS9 with the manuscript's explicit TPA composition input. No mathematical repair required.** The original three-dimensional problem, arbitrary-network uniform comparison, and universal same-source CO1 remain OPEN.

## 1. Exact object and independence boundary

The only new mathematical object under this review is `two-port-seed-size-bound.md`, by `/root/repeated_sector_bounds`:

| Identity | Value |
| --- | --- |
| UTF-8 bytes | 14,514 |
| LF count | 194 |
| SHA-256 | `cc2c2af4ebfc8c366afd92c21647cfc4620dfd760290eb2b97d654188795a64a` |
| Git blob | `2f76eac03c7b550f6ce8b26c5b3e43753863f1d9` |
| Scope | All seven sections and TPS1–TPS9 |

The author supplied this exact freeze before the reviewer first opened the manuscript. Root had received a synopsis of the elementary size envelope and assigned the bounded follow-up, but supplied no formula, optimization, or proof step to the author. The review is consequently nonauthor and nonblind; it is not an independently discovered research result. Root separately reconstructed the elementary argument and its endpoints. The author's unreviewed four-vertex notes were not opened, supplied, or used.

All 194 lines of the exact new manuscript were read in one complete, untruncated return. Its bytes, LF count and both hashes were checked using `uv run` Python only for file identity. The frozen TPA main was also identity-checked and completely read; its separate designated review was still in progress during this TPS reconstruction. Neither TPA nor TPS is modified by this review.

The author's subsequent personal reading and acceptance of this full review remain a separate step. Root does not substitute its own acceptance for that of `/root/repeated_sector_bounds`.

## 2. Scope, positivity, and the two zero cases

The graph is finite and simple, with distinct terminals, finite nonnegative pair couplings, zero field, and free boundary. All four currents have the same normalized vacuum law. Each union contains strictly positive even counts as well as odd counts; an isolated root is retained as a physical singleton. These are the actual two independent double-vacuum experiments, not CO1's random ordered source-pair experiment.

Every spin configuration has strictly positive finite Boltzmann weight. Since there are configurations with opposite terminal spins, the terminal two-point function satisfies (q<1). Ferromagnetism gives (q\ge0), so each port closure has probability (1-q^2>0). The two closures belong to disjoint pairs of sampled currents, hence their joint probability is exactly ((1-q^2)^2). No independence between a component's own closure and its internal hits is needed.

A current with positive weight uses only positive-coupling edges. If no such path joins the terminals, the two roots lie in disjoint deterministic positive-coupling components and cannot meet, even before conditioning. Conversely a positive path supplies a current with sources equal to its two endpoints and positive weight, proving (q>0). Thus (q=0\Rightarrow\alpha=0) is a literal statement about the well-defined conditioned vacuum experiment. Defining (R=0) there is a convention for a scalar, not division by a vanishing source partition.

When (M=|V|-2=0), only the two terminal vertices remain. Both closures force distinct singleton root components, so (alpha=0) regardless of the edge's allowed coupling. This case is proved separately. The convenient later value (c_0=1) is only a permissible induction constant, not the best two-vertex bound. **PASS for the model and endpoint assertions.**

## 3. TPS2: the exact one-hit identity under the retained law

For completeness, the adopted switching identity can be checked without an additional correlation assumption. Fix a total integer current (m=n_1+n_2). Replace its counts by distinguishable edge copies. Each coloring by the two currents has the same weight (prod_e J_e^{m_e}/m_e!); counting the colorings gives exactly the original product current weights through the binomial multiplicities.

On a positive-support connection from (u) to (z), choose a path depending only on (m) and exchange the colors on that path. This is an involution between source allocations ((\varnothing,\varnothing)) and ((\{u,z\},\{u,z\})) on that fiber. In the second allocation the connection is forced. Summing yields

\[
Z_B^2 P_B^{\varnothing,\varnothing}(u\leftrightarrow z)
=(Z_B^{\{u,z\}})^2.
\]

Division by the positive vacuum normalizer proves TPS2. For (u=z), use the empty path, the empty parity source and the retained physical root; both sides of (P(z\in C_u)=G(u,z)^2) are one. If a two-source partition vanishes, the identity is still valid before normalization. The same argument applies to the independent copy rooted at (v).

This is exactly the finite DG5 specialization already used in SOR. It preserves every positive even count. The reviewer reread DG's displayed lines 1–215, including the complete finite coloring proof, for this review. The contextual critical-scale claims in that display are not premises of TPS. **PASS TPS2.**

## 4. TPS3–TPS5: the closure cost has the correct direction

On the joint closure event an intersection cannot be at a terminal: (u\notin C'_v) and (v\notin C_u). Every intersection therefore has at least one of the (M) internal vertices as a witness. The finite union bound gives

\[
\alpha(1-q^2)^2
\le \sum_{z\ne u,v}
P(z\in C_u,z\in C'_v,E_u,E_v).
\]

Dropping the two closure indicators only enlarges each nonnegative summand. Independence of the two complete experiments, followed by TPS2, then gives

\[
\alpha(1-q^2)^2
\le \sum_{z\ne u,v}G(u,z)^2G(v,z)^2.
\]

The possibly very small denominator is retained exactly when solving for (alpha). In particular it has not been replaced by one, or by a product of one-current closure probabilities. **PASS TPS3.**

The spin GKS application in TPS4 uses the two even spin products (sigma_usigma_z) and (sigma_zsigma_v). Their product is (sigma_usigma_v) because the intermediate spin squares to one. Their covariance is nonnegative, so

\[
0\le G(u,z)G(z,v)\le G(u,v)=q.
\]

There is also a direct check from the same finite DG5 coloring identity: for (q>0), the product equals (q P^{\{u,v\},\varnothing}(z\in C_u)), which is at most (q). For (q=0), use the unnormalized identity. This observation verifies the required inequality under precisely the retained finite law; it is not a new premise or a claim of current-support association. **PASS TPS4.**

Squaring these nonnegative inequalities and summing the (M) terms gives (Mq^2). Combining with the trivial probability bound (alpha\le1) yields

\[
\alpha\le\min\left(1,\frac{Mq^2}{(1-q^2)^2}\right).
\]

This holds at zero transmission as well. Vertices in a disconnected positive-coupling component contribute zero. Counting them only weakens the estimate; no deletion of a source or change of model has occurred. **PASS TPS5.**

## 5. TPS1, TPS6–TPS7: exact scalar optimization and inverse implication

For (M\ge1) and (0<q<1), the two upper bounds for (R=alpha/q) are

\[
g(q)=q^{-1},\qquad f_M(q)=\frac{Mq}{(1-q^2)^2}.
\]

The first is strictly decreasing, and direct differentiation gives

\[
f'_M(q)=\frac{M(1+3q^2)}{(1-q^2)^3}>0.
\]

Their sole intersection in ((0,1)) is determined by ((1-q^2)^2=Mq^2). Both quantities before squaring are positive, so taking the positive square root is legitimate and introduces no spurious solution:

\[
q^2+\sqrt Mq-1=0,
\qquad q_* = \frac{\sqrt{M+4}-\sqrt M}{2}.
\]

Rationalization gives (q_*^{-1}=c_M=(\sqrt M+\sqrt{M+4})/2). For (q\le q_*), use the increasing bound (f_M(q)\le f_M(q_*)=c_M); for (q\ge q_*), use (g(q)\le g(q_*)=c_M). Thus the supremum of this particular minimum envelope is (c_M), proving the claimed uniform estimate. The two proof branches also cover (q=q_*). **PASS TPS1 and TPS6.**

The derivation optimizes an upper envelope and does not exhibit a network attaining it. The main correctly makes no claim that (c_M) is the sharp network constant. Its exact expression is increasing in (M\ge0) and at least one. For integer (M\ge1), (sqrt{M+4}\le3\sqrt M), since (M+4\le9M); hence (c_M\le2\sqrt M). These are genuine uniform finite-coupling assertions, not asymptotic extrapolations.

Finally (c_M-c_M^{-1}=\sqrt M). For (R\ge1), the function (x-x^{-1}) is increasing and nonnegative, so (R\le c_M) implies

\[
0\le R-R^{-1}\le\sqrt M,
\qquad M\ge(R-R^{-1})^2.
\]

The restriction (R\ge1) is essential to this displayed squaring argument and is retained everywhere. At (M=0), the antecedent never holds because (R=0). This is a necessary size condition, not a construction of a large-ratio graph. **PASS TPS7.**

## 6. TPS8–TPS9: a conditional composition theorem, with no hidden graph operation

The manuscript explicitly assumes, for this section only, the separately frozen TPA composition theorem. Its premise is that a bound (alpha_i\le Cq_i) with one (C\ge1) propagates with the same constant under the stated two-terminal series and parallel operations, and that a one-port vacuum decoration preserves the quantities. This TPS review does not count as a second designated review of TPA.

For seeds with at most (M\ge1) internal vertices, the already checked unconditional estimate and monotonicity of (c_M) give (alpha_i\le c_Mq_i), uniformly over topology and finite couplings. At zero seed transmission both sides vanish. For (M=0), each seed has zero overlap and satisfies the same statement with (c_0=1). In all cases (c_M\ge1), exactly the range required by TPA. Conditional application of that input then proves TPS8 for every finite admissible composition, with no dependence on its depth or number of seeds. **PASS TPS8 with the stated input.**

A one-port decoration can also be checked directly. Every vertex exclusive to it has even current parity. The cardinality parity of a finite current boundary forces even parity at its single attachment as well. Thus an individual global vacuum factors into independent vacua on the retained seed and decoration; its partition factor cancels from the restricted normalized law. Any path from a terminal to a decoration goes through the attachment. If the two root components intersect inside it, they both already contain the attachment and hence already intersect in the retained graph. Conversely a retained intersection remains one. The terminal-hit events are unchanged too. This proves invariance of (q) and the exact two-closure conditional (alpha), including decorations at a terminal. Disconnected vacuum pieces cancel in the same way.

For a supplied admissible decomposition, use the largest retained internal seed count (M=\max_i M_i), after only such explicitly removable decorations have been removed. The resulting network obeys (R\le c_M) by TPS8, so the same positive squaring argument gives TPS9 when (R\ge1). **PASS TPS9 with the stated input.**

The main correctly refuses to equate arbitrary replacement of edges inside a nontrivial seed with series/parallel composition of the entire two-port seed. It also supplies no graph-minor classification or theorem that every network admits uniformly bounded seeds. Those operations would require new arguments. Large overall vertex count can coexist with the bound when the stated decomposition exists; a hypothetical divergent-ratio family must escape all decompositions with a uniform retained seed bound.

## 7. Source and consequence boundaries

The exact adopted SOR objects were all personally read in full by root before this TPS review:

| Object | Bytes | SHA-256 | Git blob |
| --- | ---: | --- | --- |
| `same-source-overlap-revisit.md` | 33,577 | `d1a78146d5979570206f6c40c5aa07d9880ab5fa508063af727c464065e426c0` | `79851db16751bad231740225e0c1405f0baaf86b` |
| `same-source-overlap-revisit-review.md` | 28,793 | `c628268551a3bddf478882f14efc9c78b448e3be1cdc843b8f6fdfe8fb553e48` | `7682b7200faa8dae713b7f199523344eee3ad9b6` |
| `same-source-overlap-revisit-acceptance.md` | 3,647 | `94ce0617e771140930319d0e75c2e129da8f53a01972216cd191b8a5bb6640a1` | `77f340b75f73d9eff8bcec983af39f5ed3fce64a` |

They were published as part of batch 22 at commit `11224d58b3d1d1daa37a2b10122e0019422e4188`. Root's reading and publication were not a second designated SOR review. For TPS, the freshly reread finite DG interface is `work/deletion-geometry.md`, Git blob `6588e76bc55a0061e3d1ac96c1085ee57b11a698`, actual displayed lines 1–215 including the complete finite DG5 proof. Neither a full fresh DG review nor a fresh audit of all external ancestors is claimed. The full original `ENTRY.md` and `AGENTS.md` were also read; shared rules and sibling units remain unchanged.

The separate conditional TPA input is `two-port-overlap-bound-attempt.md`, 26,042 bytes, 343 LF, SHA-256 `e7a666322e4b239ec8290c5e788ab8333e71a59c5b5f716988e7109153f51b46`, Git blob `86525e222a20595249b556535ab1c679c0ffaf00`. Root completely read that exact main before this review. Its designated reviewer is `/root/source_split_review`. TPS8–TPS9 remain recorded here as conditional on the exact TPA theorem; any subsequent completed TPA review and actual-author reception must be adopted separately.

No result in the private four-vertex notes, no FK comparison, no current FKG property, and no unexamined peer theorem enters the proof. No mathematical program, enumeration, simulation, floating-point scan or symbolic checker was run for this review. Python was used solely to verify the file identities; the scalar differentiation and optimization above were checked analytically.

SOR's complete-graph mechanism gives a sufficient implication from a hypothetical divergent (alpha/q) family to a same-source CO1 counterfamily. TPS excludes bounded-size seeds, and conditionally excludes their specified assemblies, from supplying that premise. It does not establish that all CO1 failures must come from that mechanism, that growing seeds actually violate an inequality, or that arbitrary networks have a universal (alpha/q) bound.

All quantities here belong to finite auxiliary networks. Finiteness of each graph and each coupling remains explicit even when parameters vary over a family. No infinite-coupling law, infinite current-component limit or real-mesh interchange is used. The fixed-root vacuum law is never substituted for the original same-source law or for the magnetic-response law.

## 8. Final decision and author reception step

Every unconditional finite assertion TPS1–TPS7 passes the full analytical reconstruction, including the diagonal hit, zero-coupling, zero-internal-vertex and optimized-constant cases. TPS8–TPS9 pass precisely with the manuscript's separate TPA theorem as input and with its supplied-decomposition restrictions. No mathematical amendment or additional numerical test is required.

The full three-dimensional critical Ising goal remains OPEN. This result does not provide a nonzero limiting fourth amplitude, a non-Gaussian field limit, a fixed pure power, unique convergence through all real mesh sizes, all real Schwartz mixed moments, full scalar OS and clustering, smooth separated kernels, or finite-image Möbius/SCT covariance. The Gaussian used elsewhere remains only a selected positive probe.

The author should now personally read this complete review and record acceptance of the exact unconditional/conditional scope. The frozen manuscript's historical pending-review statements should remain intact; later adoption can be documented in the separate reception and batch ledger.
