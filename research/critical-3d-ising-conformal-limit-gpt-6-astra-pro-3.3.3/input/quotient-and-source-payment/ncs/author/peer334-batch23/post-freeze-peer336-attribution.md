# Aligned logistic stage 1: post-freeze peer attribution and zero-signal scope

Ising 3.3.4, audit_response, 2026-10-08 UTC. This is an author attribution/scope supplement, not a nonauthor review. It preserves every frozen byte of the stage1 manuscript, preservation note, screen code and screen result. It records a later complete read of peer Ising 3.3.6 batch10 and corrects the scope of any novelty claim when the stage1 package is integrated. No peer file or repository file is edited.

## 1. Frozen own package and later pinned source

The unchanged own files in /workspace/scratch/8e5a123ef71e/logistic-special-source/ are:

| File | Bytes | Git blob | SHA256 |
| --- | ---: | --- | --- |
| special-covariance-stage1.md | 12,347 | 05d1e302de3dc510f5bf6ccb4501ef30dcd14761 | a6a22c27dc5a4dc7218429646338f54c9a6430916af8b0b698c3e4e8e1f340cd |
| special-covariance-preservation-scope.md | 7,098 | 81d6d674176d00190617a9dd33c1b27a66d823ba | c2408a88562f2ea482beeed523107a9ef59908a177924c641ad49564081205e1 |
| finite_gate_screen_v1.py | 5,488 | 95aea2b18b4cb0ee258622cfd6bbe54eb543855a | c9dc78461d15c4401612fde10c5296d0b7b0002bf6fc82cd11c953ef560dd33f |
| finite_gate_screen_v1_result.json | 31,658 | cba7632918c3998c4426ebedb7c84fc4c3ef259d | b17e805b552eeba6fe56df0a54ac777dd822539dbccdb1346dcc691289f6ade8 |

The first source intake was the earlier peer LD manuscript and full review at 3a3508a4335e81173eb42b3517cce6b2e4fddad2. The own stage1 record accurately preserves that actual initial reading. The following later intake is at immutable ref **2911734ca52016ba281a9bffcff7610f74f48825** in TheorySwampland/ising-model:

| Peer path under research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/ | Bytes | Git blob | SHA256 |
| --- | ---: | --- | --- |
| work/batch10-logistic-source-covariance.md | 16,613 | 0edc05aa54b570630add700f08c48fe1f7fea372 | 2790daebf75a00e3621ee14eaf165ef44d1c224a680c0045a66d2f135fe9df97 |
| msg/batch10-logistic-source-review.md | 11,684 | d78d37230d9e72af2e271f571205e5177d7d64e4 | 9413d8e2ef20216b6898c5f8df3d9def588569716c48fc63b000edd95dc2353b |

The exact connector-cached source bytes are /workspace/scratch/8e5a123ef71e/batch23-peer336-LC.md and batch23-peer336-LC-review.md. Root's batch23-peer336-lc-index.json records path/ref/blob and the same byte identities. The author of this supplement personally read the complete peer main, all LC1–LC25 and scope/provenance paragraphs, and its complete existing nonparticipant review. These source reads are not relabelled as a new complete independent review of peer results. In particular the earlier physical-chain manuscript, all its ancestor arguments and checker were not newly reread or rerun for this supplement.

The peer main distinguishes its mathematical freeze SHA256 1e7231e2339dbfd3033a29d404cfc7c7a1db847b5ce05595c615839e2a5c9fe8 from the canonical file SHA256 in the table. Its review records that the difference is header and review/provenance metadata. The source adopted here is the actual canonical byte sequence at the pinned ref, not an invented byte identity for the earlier freeze.

## 2. Exact overlaps: the all-strength upper bound and one-coordinate pin

The peer batch10 formula LC23 already gives
\[
 0\le b_\theta\le\theta\sqrt A\qquad(\theta\ge0),
\]
by the same actual FKG odd-tail identity as own stage1 LC2. Both use B(s)=E[d\,1_{\{T>s\}}]≥0 and bound sech² by one. The proof does not claim dT≥0 pointwise. These are the same statement under the same aligned statistic and normalization.

Therefore own LC2 is retained as an independent rederivation from the previously read LD input, and must not be described as a new result relative to the currently available peer batch10. Any batch integration or result summary should explicitly credit peer LC23 for the already published upper estimate. Own LC5, the necessary gate A>9δ for a counterexample at θ=1/3, is its elementary consequence; it is not a separate newly discovered obstruction.

The original one-coordinate inequality s_i²≤δ in own LC7 was already inherited from LD's legal pin identity (LD21 with one coordinate and λ=1). Peer batch10 LC6 states and proves that exact same inequality directly. It remains an adopted source input, not a new stage1 theorem. The posterior identity Cov(f,g|Y=y)=b²−δ and the lower signal b_(1/3)≥2√A/9 were already credited to LD and remain so.

The even-variance sufficient condition
\[
 b_\theta^2\le\theta^2v[\delta+\operatorname{Var}(m)],
 \qquad
 v[\delta+\operatorname{Var}(m)]\le9\delta
\]
and its simpler Var(m)≤8δ version are elementary Cauchy consequences in own LC3–4. The component-trace deductions and the two-observation-coordinate expansion below are not stated as these general theorems in the later peer main. This narrow comparison of the two actual texts does not claim priority across unexamined repository files or the literature.

## 3. Two observation coordinates and two source coordinates are different

Own LC6–8 concern a statistic T=a q_i+b q_j with a,b≥0. The source may have arbitrary nonnegative support. The pointwise formula
\[
 \tanh(\theta T)=c_iq_i+c_jq_j,\qquad
 c_i,c_j\ge0,\quad c_i+c_j\le1
\]
reduces its response to a subconvex mixture of one-coordinate responses. Consequently b_theta²≤δ for every θ≥0 when the observation uses at most two coordinates. It is a restriction on the observation, not on the source.

Peer LC4–8 instead require a dominant source weight w_o≥Σ_(x≠o)w_x. They derive q_o d≥0, hence E|d|=s_o and
\[
 |E(dh)|\le s_o\le\sqrt\delta
\]
for **every odd bounded response** |h|≤1. This includes every source supported on one or two physical vertices, regardless of how many coordinates the observation uses or how large the background graph is. It is a restriction on the source, not on the observation.

These classes intersect but neither wording can be substituted for the other. A diffuse source observed at two coordinates belongs to the own subcase without needing a dominant source. A two-site source with a nonlinear response of many allocation coordinates belongs to the peer class without needing a two-coordinate statistic. The peer additionally proves a finite doubled-coupling deleted-vertex variance criterion and an explicit failure-of-dominance residual; those are not results of the own stage1 note.

The own component-trace condition
\[
 A\le\sum_B p_B^2\tau_B\delta_B,\qquad
 \delta=\sum_Bp_B^2\delta_B
\]
still pays the designated weak channel when each source-bearing component has τ_B≤9. It retains the trace cost and supplies no uniform control for one growing connected observation region. It must not be confused with the peer's source-dominance theorem, whose conclusion allows arbitrary bounded odd observations.

## 4. The peer's stronger-candidate counterexample does not settle the fixed channel

Peer LC13–20 give an actual finite connected free-path family with uniform positive source and fixed t=tanh J=9/10. Its odd run-reward central limit theorem and inherited even-moment limits yield
\[
 \frac{(E|d_N|)^2}{\delta_N}\longrightarrow
 \frac{1730}{541\pi}>1.
\]
Thus every sufficiently long path in that family refutes the stronger universal statement (E|d|)²≤δ. The legitimate odd increasing observation h=sign d then has positive special-source posterior covariance. The same finite paths refute E(d²/m)≤δ by Cauchy–Schwarz. The peer does not claim an explicit smallest path length.

These are now available physical boundaries for stronger generic candidates. They do not refute own two-coordinate observation or trace subclasses. They also do not refute the particular weak aligned linear logistic observation. A steep tanh(λd) uses the nonlinear predictor d; it is not the fixed statistic T with θ=1/3 and the specified operator budget.

Indeed peer LC24–25 prove, for their stated all-path uniform strengths,
\[
 \limsup_{N\to\infty}\frac{b_{1/3,N}^2}{\delta_N}
 \le\frac4{27}<1.
\]
The weak aligned channel remains strictly paid on that calibration family. Both manuscripts therefore leave the general sign for the actual fixed weak aligned channel open, in particular for the diffuse macroscopic critical Gaussian source. The path omits surrounding cubic edges and uses a different coupling; it is not a counterexample to the prescribed critical cubic experiment. The present supplement records the peer's precise result and review without claiming to supply a fresh independent proof of the whole run-reward theorem or its earlier chain inputs.

## 5. Zero-signal observation subsets in the saved screen

The saved screen enumerated all nonempty observation subsets, and some have **A=0**. For example, with a one-site source on a dimer, a subset lying entirely in a different source-free component has s_i=0 at all observed sites. These are legitimate gate calculations: A>9δ fails. However T=Σu_i²s_iq_i/√A is undefined at A=0.

The normalized aligned logistic statements in the stage1 manuscript were explicitly introduced with A>0 and should only be applied to those designs. An A=0 row may simply be skipped for channel construction. If an output is wanted, an independent fair bit has b=0 and conditional covariance −δ≤0, but this is a separately specified trivial channel, not evaluation of an undefined normalized T.

This clarification narrows the phrase that all tested designs are certified by the aligned channel: the nonzero-signal rows are certified by the upper bound, while zero-signal rows are failed-gate records with the optional independent fair-bit convention. It does not alter any enumerated fraction, fixture count, result hash, code, or mathematical conclusion for A>0.

The one saved author execution remains exactly one successful invocation: 17 graphs, 70 sources, 4,890 nonempty observation subsets, 1,232 original spin atoms, zero gate passes and zero logistic expectations evaluated. No mathematical program was rerun for this supplement. In addition, every tested source-bearing connected component has at most six observed vertices and τ_B≤6, so the whole screen was already inside the proved trace subclass; it never entered the unpaid region. The earlier preservation-scope note remains the binding disclosure of that limitation.

## 6. Integration scope

The older stage1 and preservation notes are historical frozen records. This later supplement must accompany them when they are summarized as current results. The original tail upper bound and single-pin inequality are credited to the peer sources; own additional content is limited to its stated conditional controls, observation-coordinate reduction, component-trace accounting, and the documented scope of its bounded screen.

No formula in the frozen stage1 proof requires mathematical correction. This supplement changes the attribution of shared results and clarifies zero-signal rows. It introduces no new numerical evidence, no claim of critical positive amplitude, and no proof of the full non-Gaussian conformal scaling limit.
