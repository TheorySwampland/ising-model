# Foundation audit at fixed main

Snapshot: `544dd1b0ef02e31d46094f32e09abb2e2819636d`. Audit date: 2026-10-08 UTC. Scope: read-only examination of `critical-3d-ising-conformal-limit` (U0), `critical-3d-ising-conformal-limit-2` (U2), and `critical-3d-ising-conformal-limit-gpt-6-astra-pro` (P, actual unit Ising 3.3.1). Every remote file was fetched at this commit. No repository file, unit or remote ref was changed. Scratch source copies and this memo are the only writes.

## Original goal

All three input/problem files specify the same fixed model and joint proposition. The state is the infinite-volume limit of free-boundary boxes for critical nearest-neighbour ferromagnetic Ising on Z³ at unit coupling and zero field. The claim requires a fixed constant c>0 and exponent 1/2<Δσ<1 such that Φ_a(f)=c a^(3−Δσ) Σ_x σ_x f(ax) converges along every real mesh a↓0 in S′, with every mixed real Schwartz moment. The resulting nonzero field must be non-Gaussian and satisfy the stated scalar OS conditions, clustering, smooth separated moments, unit Riesz covariance and covariance under every finite-domain Möbius map, including SCT.

The exponent and amplitude are conclusions. Susceptibility normalization, selected scales, a fixed covariance power as an assumption, a Gaussian comparison theorem or a finite-graph counterexample to an auxiliary estimate do not meet those quantifiers.

| Obligation | Established input described by these units | Still missing |
| --- | --- | --- |
| Fixed power and amplitude | Conditional exponent restrictions; normalized exact dilation flow; two incommensurate geometric sequences suffice if each converges. | Existence of a pure power; elimination of a slowly varying amplitude. |
| Full law and moment limit | Actual nonzero normalized tangents; law tightness and Ising moment control. | Unique full limit at the required fixed normalization. |
| Non-Gaussianity | Original fourth-defect identities; numerous native/current/prediction lower certificates and vanishing upper comparisons. | A nonvanishing critical-scale original normalized fourth defect or another compatible non-Gaussian witness. |
| OS and Euclidean property | U0 constructs Euclidean tangents and contact splitting; U2 reports a later peer theorem for every normalized tangent, with its explicit adoption review. | The fixed-power full limit required by the original conjunction. The later all-tangent theorem was not independently re-proved in this audit. |
| Möbius covariance | Smooth separated kernels in normalized tangent theory; exact derivative/thermal response formulas. | Signed special-conformal cancellation and its all-order extension. |

U0's historical necessary interval is 1/2<Δσ≤3/4. U2 and P explicitly record the later endpoint exclusion under the target's implied all-scale envelope, yielding the necessary strict interval 1/2<Δσ<3/4. This audit checked the declared statement and dependency distinction, not the complete annular endpoint-Gaussianity proof; a fresh adoption of that theorem still requires its full primary chain.

## U0: foundation with a durable finite-current interface

U0's status is paused at Owner's request, original objective unresolved. Its principal reusable results include normalization-flow, nonzero Euclidean tangents, contact-moment decomposition and independent Gaussian contact splitting, current hitting/prediction and reflection screening. These are considerably stronger than elementary tightness, while they still leave fixed-power uniqueness, non-Gaussianity and SCT open.

### Normalization-flow proof actually checked

The complete normalization-flow manuscript was read. With b(a)=Var(Σσ_x ψ(ax))^(−1/2), X_a=b(a)Σσ_x f(ax), f_λ(x)=f(x/λ), the exact identity is X_a(f_λ)=r_a(λ)X_(a/λ)(f), r_a=b(a)/b(a/λ). Uniform upper and reciprocal lower bounds give positive ratios at every fixed scale. The cocycle plus convergence at λ=2,3 extends on the dense multiplicative subgroup and then continuously to r(λ)=λ^κ.

Thus covariance ratio convergence forces b(a)=a^κ ℓ(1/a), with ℓ slowly varying; it does not force ℓ to converge. Full variance-normalized law convergence gives a nonzero pure-power limit precisely when ℓ→ℓ∞∈(0,∞). The telescoping error series for log ℓ is an exact amplitude criterion. The two-geometric-sequence law theorem is sound conditional on its inherited tightness/moment/equicontinuity inputs: the first convergent sequence leaves a compact log-periodic orbit; the second, with irrational logarithmic ratio, samples a dense set of its phases and forces the orbit to be one point.

This supports O1/O2 and cannot be supplied merely by a small Binder defect or a positive plane prediction.

### HP proof actually checked, including its finite source ancestry

The complete current-hit-prediction proof was read, and the archived primary Duminil-Copin survey's Frame 5 switching identity and four-point Ursell identity were reopened. Finite zero-field free graphs, physical repeated labels and zero source-normalizer conventions were retained.

The signed-field component identity uses absolutely convergent ghost-current sums. Grouping by the physical root component restores nonnegative weights: its internal weight W_xy(C) multiplies the squared exterior partition. After conditioning on observed spins B, the exact partition ratio r_C has mean Z_(V\C)/Z_V. Consequently

P_xy(B)=H_xy(B)−Σ_C W_xy(C) Var_B(r_C).

The slack is entrywise nonnegative. For w≥0 it sums to P_w(B)≤H_w(B). This is not a Loewner comparison of the slack for all signed source vectors. The independent clearing representation is H(B)=G−E G_(V\C(B))=EΣ_j v_jv_jᵀ, and does give 0≼H(B)≼G. These two distinct positivity facts must not be conflated.

The finite-to-infinite part correctly keeps liminf/limsup and does not infer whole-current convergence from cylinder convergence. SP's later critical use requires its separately stated complete-component localization. The reflected-plane equality is finite-volume only in this HP manuscript; its infinite-state statement is an inequality. This prevents importing an unproved infinite-plane conditional independence.

## P / Ising 3.3.1: current original-law frontier

P's current entry/status reaches P23. Its active estimate is positive mean capture in the actual NS one-stop active pool in its own query-deleted graph. The challenger is unchanged-reference growing-horizon contact-count entropy. Ordinary-fold Gamma remains available background. Every O1–O5 remains open.

### SP9–SP18 checked against HP and the exact mixed deletion input

The entire single-stop-prediction-budget proof was read. The exact finite two-source deletion identity (7)–(8) was also read and its factor/repeated-source cases checked against the standard switching conventions. For the original w-weighted sourced-plus-vacuum component K,

E[1−V_(G\K)(w)/V_G(w)]=δ_w,  δ_w=−κ₄(M_w)/(2V_G(w)²).

After stopping, Hβ=G\Fβ is the actual graph with queried edges removed. The padded queried core Tβ is independent of the two remaining vacuum currents on Hβ. The entire original component is exactly the residual vacuum cloud C_(Hβ)(Tβ); every queried edge touches that cloud, so G\K=Hβ\C_(Hβ)(Tβ). This equality, rather than a covariance monotonicity guess, yields

δ=E ℓβ + E H_(Hβ,w)(Tβ)/V
 =E ℓβ + E P_(Hβ,w)(Tβ)/V + E S_(Hβ,w)(Tβ)/V,

where ℓβ=1−V_(Hβ)(w)/V and all three terms are nonnegative.

For the possible actual active pool Dβ, a≥0 gives a trial ratio C_H(w,a)²/V_H(a). Independent padding with p=tanh² J has
E C_H(w,aI)=p C_H(w,a),
E V_H(aI)=p²V_H(a)+p(1−p)Σa_z².
Cauchy–Schwarz and GKS Σa_z²≤V_H(a) give the factor p. Hence δ≥Eℓβ+p E qβ, with qβ the actual positive-cone capture divided by original V. The factor here is one-sided p, not the p² from two-sided observation thinning.

Isolated observed spins overlap the full target and contribute Σ w_z². SP retains them correctly; the disjoint-port rule that discards isolated sites cannot be reused. The theorem is sufficient in one direction. A positive δ can instead reside in query loss, nonlinear prediction beyond the cone, or HP slack. There is no δ–capture equivalence.

The critical passage is explicitly fixed source/free-box, then fixed real L full Gaussian restoration, then L→∞. Its reliance on the separately proved NS/component localization was identified, not independently re-certified here.

### P23 mark versus history distinction checked

ME1–ME16 and the early-horizon geometric argument ME24–ME30 were read. At fixed marks, B_abxy=G_ab T₂ lies between 0 and D_abxy/2 because the actual Hβ contains G\K. Therefore the first-response four-mark measure ν₁ is bounded by the sum Ξ of the two crossed products, with exact missing mass ||Ξ−ν₁||=2δ−Eℓ∈[δ,2δ]. The cross product has total mass two. This is after averaging the whole original history at fixed marks; it gives no joint adaptive-history domination.

The early-query step is geometrically valid: a killing bridge in the infinite lattice cuts off a finite component U with |∂_E U|≤n, while 4(diam∞U+1)≤|∂_E U|. A queried edge lies within query-count distance n of an original mark, forcing a cross pair of marks within 2n. The resulting bound is 4χ_(2n)/Θ_L+C(n+1)³/L³, and the stated inherited χ_R≥cR^(4/3), χ_r≤Cr² give negligible early response for n=o(L^(2/3)).

This proves where response cannot accumulate; it does not pay late response into actual capture. The P23 finite-island proof was not fully audited here. Its reported limitation—ordinary marginal mass versus source-amplified adaptive bridge response—matches the exact law distinction above.

## U2: independent conformal and tensor information

U2 is paused after its 2026-10-08 batch. Besides its native-component and posterior work, two interfaces are directly relevant to Ising 3.3.3.

### Compensated dipole checked in full

For X=σ_xσ_(x+e), Y=σ_xσ_(x−e), t=tanh δ, the exact identity
(1+tX)(1−tY)(1+t²XY)=(1−t⁴)[1+t(X−Y)/(1+t²)]
is correct. Opposite incident-bond changes plus the positive length-two chord arctanh(t²) give a positive density with no unwanted quadratic contact. On the homogeneous lattice its one-star normalizer is exactly one. For finitely many separated stars, the proof's two interstar pair factors give O(a^(2p)) for the normalization error under G≤C|x|^(−p). The weak derivative statement follows by lattice summation by parts and does not assume pointwise first derivatives at projection ties.

The exact flux is ΣbD=−Σ(∇b)(E−EE). For SCT v_q(z)=2(q·z)z−|z|²q, the diagonal bond coefficient is exactly 2a q·a(x+eμ/2). The construction retains the cutoff region. Absolute summation of available remote-bond response gives only O(a^(p−2)) for 1<p<3/2; it fails to prove the required cancellation. The scalar primary term (Δ/3)Σ div(v) S_n is still separate. This is an exact representation of the O5 obstruction, with no completed conformal Ward identity.

### Actual anisotropic contact estimate: bounded range of this audit

The statement, finite-state reflection transfer construction, and quantitative sections (30)–(46) were read. Intermediate Poisson/fiber construction and later supplements were not fully re-certified. The checked implication keeps the index-two diagonal sublattice alias, uses separate axial second derivative bounds near the alias corner, and combines trace-free polarizations through a positive matrix difference. Its conclusion is ||F(k)−κP||≤CΣ(1−cos k_j), hence

|Cov(Q(h),Q(g))−κΣhᵀPg|≤C sqrt(D(h)D(g)).

At a fixed positive reflection gap the contact term is exactly zero, giving squared OS norm O(N) for symmetric or midpoint smooth sources, and O(N²) for the distinct outgoing source convention. A positive ordinary contact covariance at N^(−3/2) does not imply a positive separated OS norm. The physical bounded tensor norm and nonzero mixed response required by the plane certificate remain missing.

## Complementarity and route decision

* The strongest immediately reusable finite foundation is HP + SP: it yields an exact decomposition under original source weights and an explicit same-record, actual-H trial criterion. Any attempt to use complete-component occupied mass must still transport it to Dβ and Hβ. Replacing Hβ by the undeleted full lattice changes the needed direction.
* The natural Gaussian plane experiment, raw-spin observation on a random NS active pool, erasure masks, accepted deletion histories and crossed-mark response measures are different experiments. Their linear baselines, conditional laws and limit orders need an explicit bridge before estimates can be combined.
* U2's dipole/flux identity keeps the actual O5 question visible while Ising 3.3.3 develops plane Gaussian/Binder machinery. A positive compatible nonlinear plane gain could settle an O3 certificate; it does not automatically establish SCT or an all-order Ward identity.
* U2's tensor estimate provides a separate physical score route and its remaining size: the known symmetric squared norm is O(N), while the useful bounded certificate still lacks one power. Improving only the contact term cannot close the separated comparison.
* U0's exact normalization flow should be retained as an independent O1/O2 target. Even a uniquely identified normalized non-Gaussian tangent would leave ℓ∞ and full-scale convergence to prove.
* P's historical CJN warning is material. Auxiliary (43) was refuted; general even-order coupling monotonicity (7) was not thereby refuted. Its current source overlay records an independent fourth-order repair and only five specified restored legacy chains. The repair proof itself was not fully audited here, so this memo does not newly certify general monotonicity or its spatial corollaries.

## Evidence boundary

No numerical calculation, new theorem, formal proof or remote publication was performed by this audit. Four whole manuscripts were directly read and checked: U0 normalization-flow, U0 HP, U2 compensated-dipole, and P SP. Other mathematical readings have their explicit ranges above. Source hashes appear in the adjacent manifest; whole fetching is not claimed as whole mathematical review. Every listed result retains its declared extra hypothesis.

