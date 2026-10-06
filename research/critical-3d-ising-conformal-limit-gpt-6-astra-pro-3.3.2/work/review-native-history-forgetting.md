# Independent review of relative deletion and native history forgetting

Review date: 2026-10-06 UTC. Reviewer: interaction_batch16, unit 3.3.2. Repository source checkpoint supplied by root: `ddff5bbf64b1068af6b1abfe727342a64bf02927`; own preceding publication: `bfe620bfd789c0d0b9aac7b5f316db4e8df96658`. This review is staged outside the repository. Every other unit and the author's files remain read-only and equal status.

## 1. Verdict and exact reviewed revisions

**The two corrected manuscripts pass the independent mathematical reconstruction below. No blocker remains.** The result is a quantitative comparison of the actual future revealed backbone and its tested integer counts, averaged with the original IIC history law. It is not a comparison of complete current fields and does not prove the original fixed-power conformal-limit proposition.

The reviewed files are:

| File | Bytes / lines | SHA256 | Git blob |
|---|---:|---|---|
| `batch16-amplitude-relative-deletion-potential.md` | 16,763 / 275 | `1930996e76665ca5108f12bfebf2c05fdaa8dc32041071f1f5a070218c1e0568` | `e7202d8400e42ac24fae13920def1d36b3906a41` |
| `batch16-amplitude-native-history-forgetting.md` | 23,020 / 368 | `0869b7876ddd42be48a3d9e7dffd61e5a7a96c208d320550d01c653baae0178c` | `14c8c1de19be2fc99ac6df42020191bc570aaf17` |

Both were read completely. The initial frozen RD revision had SHA256 `67666a15d0fe737cf8c2b9e7499d703f5a05aa504f9e8c78a33dda7aa4fbb564`; the initial NH revision had SHA256 `42fc4aba5dc82c83cc78aa00e4652d0205e49eb5a5394b20ce4518a3a976bc4e`. This reviewer identified two local corrections, the author applied them, and the corrected paragraphs and file identities were checked directly:

1. RD21 now explicitly retains the hypothesis `a_K(x)>0`. A remote finite cutset can isolate the root, so remoteness alone does not define the conditioned IIC. The small-potential regime `J*T(x,K)<=1/2` does imply `a_K(x)>=1/2`.
2. NH26 now includes the missing plus sign before the logarithm of the polynomial prefactor. Its sufficient growth condition is the logarithm of the entire coefficient in NH6.

These changes do not alter the core proofs. This review concerns the corrected hashes above.

## 2. The deleted covariance is the needed summable factor

Write `G^B` for the actual covariance after a finite deletion `B`, and `a_B` for its endpoint-at-infinity ratio, with the original undeleted denominator. In a finite free graph, differentiating one still present edge `uv` and using GKS and the fourth-Ursell inequality gives

\[
0\le \partial_sG_s(x,z)
\le G_s(x,u)G_s(z,v)+G_s(x,v)G_s(z,u).
\]

Every interpolated graph is contained in the `B`-deleted graph. It is therefore valid to dominate by `G^B`, without replacing that covariance by `G`. Integrating the finite edge deletions, taking fixed-object free exhaustion, and only then dividing by `G(x-z)` and taking the far endpoint limit proves

\[
0\le a_B(x)-a_{B\cup K}(x)
\le J\sum_{uv\in K}
\bigl[G^B(x,u)a_B(v)+G^B(x,v)a_B(u)\bigr].
\]

This checks RD4. The far factor is `a_B(v)` because
`G^B(v,z)/G(x-z)=[G^B(v,z)/G(v-z)]*[G(v-z)/G(x-z)]`, and the second ratio tends to one with all roots fixed. No derivative of an infinite-volume state and no endpoint limit with a growing deletion is used.

For the first-exit record in a finite set `S`, the exact prefix weights in the `B`-deleted graph are

\[
r_\eta^B=P_\eta d_{B\cup L_\eta}/d_B,
\qquad p_\eta^B=r_\eta^B a_{B\cup L_\eta}(v_\eta)/a_B(x).
\]

The four-corner vacuum quotient has the favorable sign `q_B(K,L)>=1`. A finite mixed-coupling derivative of `log Z_0` is a sum of nonnegative GKS covariances, so no FKG property of current zero events is required. Comparing the positive loss of two exactly normalized laws gives RD13, with the single denominator `a_B(x)`.

Apply the refined derivative bound in the child graph `B union L_eta`, and use `a_(B union L_eta)(u)<=a_B(u)`. Every endpoint of `K` lies outside `S` by RD9. For such an endpoint `u`, the finite-target first-exit decomposition is exactly

\[
\sum_\eta r_\eta^B G^{B\cup L_\eta}(v_\eta,u)=G^B(x,u).
\]

The prefix family is complete for the target `u`. If `v_eta=u`, the residual source set is empty and the covariance is one; this case must be retained and is retained in RD16. This exact equality removes the unnormalized exit-flux mass. It proves RD14 with the relative potential `P_B`, without an observation-window factor.

The actual tested counts have the same parity-conditioned product kernel under both laws. Every hyperbolic sum is complete. Enlarging the record by those counts leaves its TV exactly equal to the prefix TV, as claimed in RD17. This statement covers tested edges only.

## 3. First hits and the whole infinite revealed record

The IIC parity field is odd at its root and even at every other fixed vertex, simultaneously almost surely after a countable intersection. Removing an explored odd trail leaves odd parity at the current endpoint. Tested-even edges do not affect this assertion. The edge-simple algorithm therefore cannot get stuck. Since a finite box has only finitely many incident edges, the resulting trail eventually leaves each finite box.

For a vertex `u`, a first visit is a disjoint union of finite first-hit prefixes. Each such prefix is also a complete first-target backbone for the finite pair-source current with sources `x,u`. Given any finite collection of these prefixes, place all their tested edges in one finite graph. Their unnormalized positive weights sum to at most `G^B_Gamma(x,u)`. Free exhaustion of this finite collection, followed by its supremum over collections, proves

\[
\sum_\zeta r_\zeta^B\le G^B(x,u).
\]

The IIC continuation factor is `a_(B union L_zeta)(u)/a_B(x)`, bounded above by `a_B(u)/a_B(x)`. This proves RD19. No weak limit of a global hitting event was invoked. The case `u=x` is immediate and agrees with the formula.

For the full-record comparison, take `W=V(K)` and nested finite domains
`S_M=(x+Lambda_M) minus W`. A `K`-edge has both endpoints outside every `S_M`, so RD14 applies before the first visit to `W`. Its bound is independent of `M`. The stopped records are consistent as `M` increases: a larger record determines every earlier first exit. On a hit of `W`, a sufficiently large finite domain contains the whole finite path to that hit. On no hit, the increasing records determine every finite segment of the infinite trail and every count it tests.

Their sigma-algebras consequently generate the entire stopped-record sigma-algebra. A uniform TV bound on these finite-stage sigma-algebras passes to the generated sigma-algebra by approximation under the finite measure `mu+nu`. This is a measure argument on already constructed IIC laws. On non-hit of `W`, the stopped record is the full record. For a full-record event, split its probability into the non-hit part and the two hit parts; the latter cost at most the two first-hit probabilities from RD19. This proves RD20.

The remote, empty-background RD21 then follows with its corrected positivity scope. It cannot be extended to all current edges: an untested edge in `K` still has an imposed zero under one current law, which is outside the record comparison just proved.

## 4. Original-history averaging really cancels the small amplitude

In NH2 the actual outer law is

\[
p_\delta=r_\delta a_{H_\delta}(X_\delta).
\]

The first-exit endpoint has a surviving outward ray, so this probability and the conditional residual law are well-defined. The exact finite current factorization with a bounded residual cylinder proves NH11. At fixed history, the local IIC endpoint limit gives the residual measure `mu_(X infinity)(.|D_H)`; equality on cylinders extends to its full sigma-algebra. The future law is therefore the actual conditional future after the sampled history.

Multiplying each of the three terms in RD20 by `p_delta` gives NH12:

* The `P_B` and `U_B` terms contain `a_H(X)/a_B(X)<=1`.
* The `U_H` term cancels `a_H(X)` exactly.
* The remaining endpoint amplitudes are at most one, and `G^H<=G^B`.

Thus every inverse amplitude from the growing recent history disappears before the bare prefix weights are summed. The law of that history has not been replaced. The resulting expression is bounded by

\[
(J+2)\sum_{uv\in K_0}\bigl[S_u(R)+S_v(R)\bigr],
\qquad S_u(R)=\sum_\delta r_\delta G^{B_\delta}(X_\delta,u).
\]

The endpoint multiplicities in this sum account correctly for `W_delta`: each endpoint vertex is counted at least once among the erased-edge endpoint occurrences. This checks NH12–NH14.

## 5. Restoring a core creates fixed source sets, with exact concatenation

Restoring `K_delta` in the already deleted graph `H_delta` is a finite high-temperature expansion. All `cosh J` factors cancel between numerator and denominator. The denominator is at least its empty-subset term one by nonnegativity of even spin correlations. This proves NH15 at finite volume and then at fixed deletion in the free limit.

For fixed `u` and a fixed subset `F` of the deterministic core, the complete source boundary is

\[
A(u,F)=(\{0\}\mathbin\triangle\{u\})\mathbin\triangle\partial F.
\]

Writing the pair as a symmetric difference is essential when `u=0`. The manuscript states this collision convention explicitly. For a prefix from `0` to `X_delta`, its removed odd trail has boundary `{0} triangle {X_delta}` regardless of vertex revisits. The residual source set is therefore exactly `{X_delta} triangle {u} triangle partial F`, proving the positive partition identity NH17.

This argument does not require `0` to belong to `A(u,F)`. For that auxiliary finite-source law, one runs the same deterministic odd-edge algorithm from `0`, allowing it to stop when no edge is available and imposing no additional stop at a different source. Its first-exit events are disjoint, and each forces an odd connection from `0` outside the cube. This checks the source-free and root-not-a-source cases rather than silently discarding them.

At fixed `F`, the restriction `F subset K_delta` is removed only after identifying the common finite-source measure. The resulting event sum is bounded by its odd-arm probability. Thus NH18 is a sum over finitely many fixed source sets supported inside the deterministic old core. The exit point at distance `R` has disappeared from these source sets by exact parity concatenation.

## 6. The parity transport and its coefficient

For every finite even source set `A` and fixed edge set `gamma` with boundary `A`, the physical parity marginal has weight `t^(|omega|)` on its parity sector. Changing variables `omega -> omega triangle gamma` gives

\[
g_A E_{\mu^A}f(\omega)
=E_{\mu^0}\left[
t^{|\gamma|-2|\omega\cap\gamma|}
f(\omega\mathbin\triangle\gamma)\right].
\]

This is NH19, with its normalizing factor on the correct side. The density is positive, bounded, and local for fixed `gamma`. Passing equality on cylinders through free exhaustion and then using equality of finite measures proves the statement for bounded measurable parity events. Nonnegative observables follow monotonically. This transports parity only; it does not identify the whole transported integer-current law with a fresh vacuum current.

For the source set in NH18 choose `gamma=gamma_(0u) triangle F`, with a coordinate path inside `Lambda_n` of length at most `3n`. A simple path in `omega triangle gamma` exiting the large cube either uses no changed edge, or has a last changed edge. In the second case, its suffix is an original `omega` path from a vertex of `gamma`. Consequently one of at most `3n+2m+1` vertices in `Lambda_n` has an original vacuum odd arm outside its translate of `Lambda_(R-n)`.

Translation invariance and the density bound yield NH21. The important coefficient cancellation is

\[
t^{|F|}t^{-|\gamma|}\le t^{-3n}.
\]

There are exactly `2^m` possible subsets of the deterministic core. The sum over edge endpoints has `2m` occurrences. This verifies the whole coefficient

\[
2m(J+2)\,2^m t^{-3n}(3n+2m+1)
\]

in NH6. No cost depending on the size of the retained `B_delta` has been hidden.

For an erasing rule depending on exact past counts, refine the prefix event by those values. Its positive weight is `r_delta*kappa_delta(n)`. At fixed `F` the refined first-exit events remain disjoint, and the same partition concatenation applies. Dropping the subset indicator and summing the exact hyperbolic kernels proves the claimed count-dependent extension. This closes the possible bias from choosing the erased subset after observing the counts.

## 7. Single-current reflection rate and scale consequences

The reflected-current argument was independently reconstructed in this reviewer's companion VC manuscript. The finite graph must be symmetric about one vertex coordinate plane, and mirrored couplings must agree. Keeping plane counts separate, labeled folded-strand recoloring along a fixed path to the plane toggles exactly the root and its reflection. Pair-source parity forces a plane hit, giving the finite equality of the vacuum folded-hit partition mass and the two-source partition function.

An original single-current first plane-hit path is contained in its folded support. For each of the six faces separately, pass only its fixed finite cube-first-exit cylinder through a symmetric exhaustion. Sum after reaching the common infinite-volume free law. Thus

\[
\mu^0(0\leftrightarrow\partial\Lambda_r\text{ in positive support})
\le6q(2r)\le C/r.
\]

The odd arm of NH5 is smaller. This proves the rate used in NH6. It uses neither simultaneous reflection symmetry about two different parallel planes nor continuity of a global folded event. It concerns one sourceless current, with no claimed bound for a union of two currents or a sourced-plus-vacuum screen.

For fixed core, NH6 is `O(1/(R-n))`, so its integral with logarithmic radius measure is finite. The corrected NH26 is exactly the sufficient condition obtained by taking the logarithm of the displayed core coefficient. For a full cube, `|E(Lambda_n)|=6n(2n+1)^2=24n^3+24n^2+6n`; this verifies the leading constant `24 log 2` in NH27. The strict inequality on its coefficient leaves room for the lower-order terms.

The separate NH28 bound also checks: `G^B(X,u)<=G(X-u)<=q(R+1-n)`, then the original prefix flux is at most the native free-cut flux, with `6(2R+1)^2` cut edges. Its infrared specialization stays of order `m`; it supplies no broader vanishing statement by itself.

## 8. Reading and retained source boundary

The following batch15 files were newly read completely for this review, including their proofs and stated limitations:

| Own prerequisite | Bytes / lines | SHA256 | Git blob |
|---|---:|---|---|
| `work/first-exit-flux-history.md` | 24,538 / 425 | `4190d50403616063c2a45bc2816fdaeb56f40dd59e05658a01e5a977cdb2a694` | `a357ff0c805537def97466337fc055883bb03897` |
| `work/finite-deletion-potential.md` | 10,782 / 196 | `8d3489fab7bfffcc6313d95dc3fb762f7979541d9ecc43f947b6d2aa01166ded` | `b1637ba8ca7d3910f3b9879e1c89f98625366a9e` |
| `work/remote-deletion-prefix-variation.md` | 16,035 / 267 | `2d4e6f1e946026e78b33ff948919145cf045d2e37a2854fdcf368744f5edc098` | `7f1639bf6042ef778dae2f49feba84d2c0587901` |

The current primary reads are:

* [Aizenman–Duminil-Copin, arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4): full current definitions/switching section 3.1 and section 3.2 through (3.14), already read by this reviewer in the same batch. The finite fourth-Ursell sign applies to the nonnegative deleted couplings; no four-dimensional limiting claim is adopted.
* [Panis, arXiv:2406.15243v1](https://arxiv.org/html/2406.15243v1): section 2.1 current definitions and exhaustion, the full statement and dimension quantifiers of Theorem 2.4, and the complete Theorem 3.1 proof, freshly read for this review. Ordinary single-current local IIC existence includes `d=3`. The underlying full section 5 mixing proof remains a retained published theorem input, not a newly reconstructed proof here. The `d>=4` global augmented-current assertions of Proposition 3.2 are not used.
* [Duminil-Copin–Panis, arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2): section 2.1, full folded definition, complete Lemma 2.3 proof, complete Lemma 2.4 proof (2.12)–(2.14), and the infrared statement (1.6), read directly in this batch. Its required finite vacuum specialization and finite-cylinder passage are independently proved in VC and checked above.

The native fixed-shift ratio and infrared estimate are retained prerequisites as recorded in the fully read PF/DP source chain. This reviewer did not newly reread the complete earlier peer spectral manuscript or the full underlying infrared theorem proof during this particular cross-review. The full prior amplitude review files are not claimed as new full reads here; the displayed PF/DP/RV proofs themselves were reconstructed for every identity needed by RD and NH. The repository guide, own ENTRY and own original problem had been read fully earlier in this branch. `AGENTS2.md` was not read.

Only source-byte checks used `uv run python`. No mathematical executable, enumeration, current-count truncation, simulation, or numerical exponent fit was used.

## 9. What is now proved and what still needs an estimate

The new history theorem controls deletion of a fixed old core, and the stated slow logarithmic growth of that core, in the complete future revealed record under the actual sampled-past measure. The retained history can grow without a uniform size restriction because its denominator is cancelled before averaging. All tested integer counts and count-dependent choices of the erased subset are covered.

The reference reopens erased edges in the residual conditional law while keeping the sampled past as an auxiliary base record. It is not asserted to be the law of a new exploration that would have generated that same past with those edges never removed. No conclusion about unrevealed current edges follows.

The exponential core cost does not furnish uniform summability when all older mesoscopic shells are erased. It does not compare consecutive mesoscopic growth shells or produce the centered Gaussian amplitude primitive. Fixed-power normalization, full-sequence uniqueness, non-Gaussian persistence, OS reconstruction and Möbius covariance all remain open. These limitations are explicit in the manuscripts and are consistent with the proved inequalities.
