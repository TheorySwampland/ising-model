# P25 independent mathematical review

Date: 2026-10-08 UTC / 2026-10-09 Asia/Shanghai. Reviewer: peer_audit_c.

## Verdict and independence

**Pass for the three mathematical manuscripts identified below, after the precision corrections listed in this review.** No substantive defect was found in FL1–FL19, IM1–IM24 or BI1–BI30. These establish original-model upper and initial-moment bounds and carefully scoped obstructions. They do not prove a positive fourth-deficit floor or complete any of the original full scaling-limit obligations.

The reviewer previously performed a read-only intake of units 3.3.7–3.3.10 at remote main `af963525edfaa99e6a50b92c84ebebe627a43117`. That source-audit role is disclosed. The reviewer did not propose or develop root's finite-terminal-mass argument, peer_audit_a's initial-source moment argument, peer_audit_b's terminal-graph entropy argument, or the six-query witness. This is a nonauthor review of their complete mathematical text.

Review snapshot:

| Manuscript | Bytes / lines | SHA-256 | Git blob |
| --- | --- | --- | --- |
| `/workspace/scratch/f437ce306642/p25-fragment-localization.md` | 13072 / 196 | `83dcb4ec43648aa8b0d367b1bdbae2e6a539aa98a11813b77f0e6169433efbf0` | `7603503baeeea1576ff0e9ffa7b134e80aed8baf` |
| `/workspace/scratch/f437ce306642/a-source-moment.md` | 20775 / 303 | `64d693ccc44777172d3e1449c64e7a8e40a3f5ad7730210f38c0495f3666316c` | `dcce50b03e3d44554820b73cd6cbe53f2b8e82dd` |
| `/workspace/scratch/f437ce306642/b-source-transfer.md` | 22855 / 348 | `cf67b872f1bef4e0760efae238f090fb2c08b256ce5dd97d69a3e89fcc4cbca3` | `de338be1aa1d19192a825378e0b218f2b631e655` |

These are the final three author freezes bound by this review. For b, the mathematical body was first reviewed at SHA-256 `14200297c3ff96ad3aedeb7d7e93446a3b6166341c8bca7bab8206cbdb55393a`; the later author diagnostic appendix, tree-disjointness clarification, and final arithmetic-description correction were separately read and checked before adopting the final identity above. Subsequent changes to any manuscript require a new identified delta review.

## Correction record

1. **Integer-current normalization in BI29.** The original draft used SE's `mathcal Z` notation, which SE defines as a parity partition. The witness probability uses integer factorial weights and therefore needs integer-current partitions. The corrected manuscript explicitly defines `Z_A^int(H)=sum_(partial n=A) product_e beta_c^(n_e)/n_e!` and uses it consistently in BI29 and the spin-partition comparison. With that correction the formula and BI30 are exact; no omitted cosh factor remains.
2. **Zero bound in the abstract entropy lemma.** BI26 now assumes `0<d<1`; the `d=0` case is handled separately through absolute continuity and `Z=0`. This removes an undefined logarithm and the inadmissible choice `u=d^(1/4)=0` at the endpoint. It does not change the positive-d estimate.
3. **Law of the witness component.** The phrase “full ORIGINAL current component” was replaced by “complete pre-query component ... of this changed-source sample.” The witness uses the `(abxy,0)` changed current law with original nominal charges, not the ordinary original `mu` current law.

4. **Tree disjointness in the witness.** Root subsequently requested that the second decoration tree explicitly avoid `C_a union {x,y}`. The final mathematical text includes this condition, so the prescribed count-two edges cannot overlap the count-one edge `by`. The finite diagnostic fixture already had this property. This was root's identified clarification, not a newly credited reviewer correction.
5. **Diagnostic arithmetic description.** Static reading of the author script shows floating evaluations of exponential constants and associated threshold comparisons as well as logarithms and decimal summaries. The final manuscript now explicitly includes those evaluations and comparisons. This affects the execution description only; every path probability, source moment, bridge identity and terminal-graph mass is computed with Fraction arithmetic. The raw executed script and result were preserved, their hashes rechecked unchanged, and their narrower descriptive metadata is disclosed rather than retrospectively rewritten or rerun.

No change was required in root's FL manuscript or peer_audit_a's IM manuscript. The two-sided bounded-weight extension and finite conditional-Jensen derivation added by peer_audit_b were also read and checked. They do not change its principal Gaussian-restriction path family or its critical-witness law.

## Independent reconstruction of FL1–FL19

### Full-lattice cut and original-marginal tail

A finite set of deleted edges leaves precisely one infinite component of Z^3. All other vertices belong to a finite union `S_fin`: outside a sufficiently large cube no edges are missing and the lattice exterior is connected. Its full-lattice edge boundary is a subset of the queried set. No artificial outer-box boundary is used.

For any finite vertex set S, each nonempty coordinate-parallel fiber supplies at least two edge-boundary edges. For its three projection cardinalities p_i, two Cauchy–Schwarz applications give `|S|^2<=p_1 p_2 p_3`; AM–GM gives `|boundary_E S|>=6|S|^(2/3)`. This proof works for disconnected S. Applying it to the whole union, rather than summing nested earlier fragments, yields FL5 with its factor 6.

QH5 gives `rho_L(x)<=1/(c_0 L^3)`; `rho_L` has total mass one. Therefore
`M_L=rho_L(S_fin)<=min(1,C(tau/L^2)^(3/2))`.
For `M_L>u`, `tau>L^2(u/C)^(2/3)`. Applying the **ordinary completed-lifetime** tail QH20 gives
`mu_L(M_L>u)<=min(1,C sqrt(Theta_L)/L * u^(-1/3))`.
Both threshold powers and source normalizations check.

Layer cake on the bounded M_L, with A=C sqrt(Theta_L)/L, gives
`int_0^1 min(1,A u^(-1/3))du=(3/2)A-(1/2)A^3` when A<=1, and at most one otherwise. Thus FL8 follows at every sufficiently large real L without SQ or small-deficit selection. No inadmissible E(tau^(3/2)) or E(tau) bound is inferred.

The observable is an ordinary record tested against the deterministic original marginal rho_L. It is not actual source-mark membership and is not an extinction-biased component observable. This distinction is maintained through the manuscript.

### Terminal energy decomposition

For each whole residual component C, GKS gives
`v_C=V_H(w1_C)<=sum_(x in C)w_x F_G(x)=nu_C`.
The original fixed source is unchanged. Distinct free zero-field components are independent and centered; the critical finite-edge-deleted state retains this property by the local tilt and uniqueness statement in KS.

FI4's componentwise cone equality can be reconstructed by Cauchy–Schwarz for the upper bound and independent nonnegative rescaling of component rays for the reverse bound. Only finitely many components meet the finite active pool. Each component cone energy is at most v_C, so the finite-component part of q_beta is bounded by M_L. This proves FL11 and, on epsilon_L->0, the liminf/limsup equivalence FL15.

SP6–SP9's source-hit form also splits by the same residual components. Each component form is nonnegative and at most its actual variance. Isolated observed spins contribute w_x^2; the draft retains them. Thus FL13–FL14 and the analogous bound for the full conditional predictor on the genuine padded port are valid. The argument does not infer a lower bound on the surviving infinite-component energy.

If pure-power second-moment scaling with Delta_sigma>1/2 were independently known, QH5's two-sided comparison V_L asymp L^3 Theta_L gives epsilon_L=O(L^(1/2-Delta_sigma)). FL16 explicitly retains this hypothesis and does not derive it from the upper bound.

### Ordinary bridge payment

FB21's first-separation identity counts every ordered pair separated at the end exactly once; its split charge uses the original kernel G_G. With only one infinite terminal component, every such pair has at least one endpoint in S_fin. Hence the total bridge charge divided by V_L is at most 2 M_L. Its separate upper bound by ell_beta is the exact FB21 account. Expectation gives FL18.

At a bridge the actual zero-field variance decrement is the across-split covariance sum, by SE13; GKS bounds it by the corresponding original-kernel B_k^G. Nonbridge variance loss is correctly excluded from the new bridge estimate.

SE4 gives no first-color extinction on nonbridges. Therefore the termwise event
`L_1,k<=A Delta_k`
carries at most A times the total ordinary bridge decrement. Combining the two FL18 budgets gives FL19, with no response/ordinary-law interchange. Division by m_L is allowed only when m_L>0; the asymptotic statement explicitly assumes a uniform positive lower bound on m_L. The zero-decrement case has zero admitted response and needs no quotient.

## Independent reconstruction of IM1–IM24

### Original lattice, scale family and scalar spectrum

IM-H is an explicit pointwise upper envelope on a family of real scales with one fixed constant A. The proof uses precisely this antecedent. NB12 supplies it on the stated own H/SQ class: on Q_N, `w_N>=exp(-3/2)` gives `chi_N<=exp(3/2)Theta_N`, and NB12's outer bound gives the reverse comparison after the Gaussian tail is summed. This is a normalizer comparison, with no new scale selection or intersection of independent sequences.

CIC was independently fetched at the immutable snapshot and read in full. Its CIC7 uses the same selected `R_j=floor(n_j/16)`, and CIC8 gives `Theta_R asymp h_j R^3`. Its backward bound at r<=R gives the inner IM-H inequality. For r>R, monotonicity bounds g(r) by g(R), and CIC7 at that one radius gives the outer inequality. No forward power law is required. The new IM theorem properly extends CIC16's core-pair initial-height bound to every fixed moment under the full endpoint mixture. CIC19?'s late-height premise remains unproved.

Fresh primary-source reading covered ADC v4 Proposition 5.1, Proposition 5.3, Appendix A.3 through A.31, and the cited GKS/four-point formulas. Only `v=delta_perp` is needed: finite-tube transfer eigenvalues normalized by the top eigenvalue lie in [0,1], the single-spin weights are squared matrix elements, and their total mass is one. Compactness on [0,1] preserves the axial representation at criticality. Neither A.21's general transverse mass bound nor positivity of individual off-axis Fourier coefficients enters. The dimension-four main theorem is unused. Source: [ADC v4](https://arxiv.org/html/1912.07973v4), §§3.2, 5.1, 5.3 and A.3.

The two positivity uses in IM3–IM4 are distinct. For the row upper bound, translation-invariant spin covariance has a positive torus measure and the discrete Gaussian has nonnegative Fourier transform. For the row lower bound, evenness gives the exact cosh identity. Thus `w_L(a)Theta_L<=F_L(a)<=Theta_L`; summing against w gives `V_L asymp L^3 Theta_L` for every real L>=1. It follows that rho has Gaussian upper and lower marginals on the correct original source scale. The elementary path GKS bound `G(a-b)>=t^|a-b|_1>0` covers all ordered labels.

### Initial density and all-label inequalities

Multiplication of the definitions cancels exactly:
`pi(a,b)T(a,b)=rho(a)rho(b)`.
All pair atoms have positive mass, including a=b; hence T is precisely the Radon–Nikodym density in the stated direction and `E_pi T=1`. The extended nonnegative identity `E_pi T^p=E_(rho tensor rho) T^(p-1)` is valid before integrability is proved. IM10's Renyi convention is the usual density p-moment convention.

The GKS pairings ab|xy and ax|by imply the respective lower bounds 1 and T on Z. The all-label Lebowitz upper bound gives `Z<=1+2T`. Repeated labels cause no missing terms: a=b gives Z=1 and covariance Cauchy–Schwarz gives T<=1. Summing the original ordered pair law yields `E_pi Z=<M^4>/V^2=3-2delta` exactly, without treating this first moment as a higher-moment bound.

### Annulus calibration and exponential lower envelope

The inner shell count is O((r+1)^2). IM-H therefore puts the mass of the epsilon-L core below `C A Theta_L(epsilon+1/L)^(3/2)`. Choosing epsilon first and the scale threshold second makes this at most Theta_L/4, including the onsite term. The outer IM-H inequality and the full Gaussian tail put the region outside M L below Theta_L/4 once M is fixed sufficiently large. These are partitions of the full susceptibility, not truncations of the source or its law.

At least half the susceptibility remains in the resulting fixed annulus. Its cardinality is O_M(L^3), and upper MMS bounds its covariance by `g(floor(epsilon L))`. This gives IM16. For `n=2 floor(epsilon L/4)`, sufficiently large L gives `epsilon L/4<=n<=epsilon L/2<=floor(epsilon L)`. Monotonicity gives the lower bound at n, while IM-H at n/2 gives the upper bound there. Thus `g(n/2)/g(n)<=K` with K fixed independently of L.

The axial positive moment representation makes log h(s) convex for s>0. Its secant inequality has the correct direction:
`log g(r)>=log g(n)+2(r-n)(log g(n)-log g(n/2))/n`
for r>=n. The calibrated ratio bounds the negative slope by O(1/L). For r<n, monotonicity supplies the same lower envelope. Lower MMS then gives IM13 at every lattice displacement. The bounded-real-scale remainder is separately and correctly paid by the fixed-coupling path bound; no integer-only assumption is hidden there.

Using `F_a F_b<=Theta_L^2`, `V_L>=cL^3 Theta_L`, and IM13 yields `T(a,b)<=C exp(C|a-b|_1/L)`. The exact density identity moves its p-moment to independent rho marginals. Their Gaussian tails absorb the exponential factor, with `b|a|_1/L<=|a|_2^2/(4L^2)+3b^2`; the residual lattice Gaussian sum is O(L^3) uniformly for real L>=1. This proves IM19 for each fixed p>1, and p=1 follows from the exact density normalization. IM11 transfers it to Z. Constants may depend on p and the fixed H-envelope constant, as stated.

### Filtration and limitation

KS9 is source-by-source before pair averaging and supplies IM22 for the full summable Gaussian. Thus an event measurable in the initial pair sigma-field satisfies `E[A_1;E]<=E_pi[Z;E]`. Holder proves IM23. For any stopped response, the nonnegative supermartingale inequality applies after multiplication by an initial event; bounded stopping followed by Fatou handles arbitrary stopping times, since the process is frozen at its almost surely finite original stop.

This reasoning does not provide `E[z_T;E]` control for events in the later sigma-field. The manuscript preserves that distinction. RHC §§1–6 were read directly: its exact cycle calculation has atomwise bounded z_0 but a positive mean extinction mass on an exponentially rare event after a legal nonbridge query. Its finite induced domains and two-site source are outside IM's actual full-Gaussian critical model. The citation correctly calibrates the invalid abstract inference without asserting an actual-model counterexample.

IM24 is Holder on an arbitrary pair event. IM7 makes the independent marginal mass of two fixed, positive-volume macroscopic boxes uniformly positive. If their original correlated-pair mass vanished on an actual scale sequence, IM24 would force every p>1 moment to diverge; the exact first-moment mass on those events also excludes uniform integrability. The white-noise-tangent example is explicitly conditional. Smooth separated test envelopes justify its implication without relying on discontinuous indicator convergence. Existence of such an actual tangent is not asserted, and the manuscript correctly makes no all-real uniform theorem absent IM-H.

## Independent reconstruction of BI1–BI30

### Path and response-selected terminal graph

All estimates BI6–BI21 need only fixed t in (0,1) and e^(-1/2)<=w_i<=1. The original pair law, every repeated mark and the actual completed original record are retained.

The diagonal gives V_N>=e^(-1)n and the geometric correlation row gives V_N<=chi_t n. The outer-quarter sets have at least n/4 sites each, with pair separation at least N/2. Their ordinary mass is at most e n t^(N/2).

Finite-horizon SE5 applied conditionally on the physical pair gives BI8. In its initial four-spin sum, the two ordered repeated-target terms (a,b) and (b,a) contribute exactly 2w_aw_b, while all other terms are nonnegative. Multiplication by the original pair density cancels the rare G(a,b) denominator. The two orientations and quarter-set cardinalities yield precisely c_(0,t)=e^(-2)/(4 chi_t^2). With m_N<=2, the selected mass lower bound c_t=c_(0,t)/4 follows.

On a path, the ordinary sourced odd set is exactly the marked interval, the vacuum odd set is empty, and the algorithm queries every internal interval edge. Queries outside it can occur only on the two outward endpoint edges. Therefore the queried-edge-count event of the terminal graph alone retains positive selected mass and has ordinary probability at most e n t^(N/2-2). The pushforward forgets every source label and parity answer; the rare event remains measurable.

Binary data processing gives
`D(Q||P)>=q log(1/p)-log 2`.
The stated eventually positive logarithm and q>=c_t prove BI17. Conditional Jensen/Hölder on that same event gives BI18 and BI19 for all real r>1. These lower bounds also prove failure of uniform integrability of the terminal density family. They are not claimed asymptotic equalities.

The repeated-label one-dimensional four-point formula reconstructs directly from independent bond signs; summing its three gaps gives BI20's exact coefficient bound. The existing pathwise active-pool bound |D_beta|<=2 proves BI21. Thus small ordinary and selected capture coexist with a large extinction mass in this finite fixed-coupling path family. The manuscript explicitly does not turn this into a 3D critical counterexample.

### Physical allocation comparison

At the fixed reference, the .3.3.6 source convention is
`delta=(3C^2-m4)/(2C^2)`,
which equals BI4's delta. It differs from conventions using the full standardized fourth deficit K=D/V^2; no factor-of-two error is present here.

Conditional Jensen with independent replicas gives
`E f^2<=(2m4+6V^2)/(4V^2)=3-delta`
and
`E b^2<=(2m4+2V^2)/(4V^2)=2-delta`.
Jensen under a mean-one density gives entropy<=log(second density moment). The displayed higher integer moments follow from the inherited raw Wick hierarchy; the b moment sum is exactly r!. This finite derivation suffices for the claimed information obstruction.

The .3.3.6 integer-current coloring proof was read directly, including all normalization factors and the distinction between original physical J and the conditional allocation-domain 2J. Fair original sourced-plus-vacuum component coloring has b density; fixing the marked component sign gives f or g. The underlying coupling is inherited and explicitly credited. No unrestricted critical component-coloring passage is assumed by the obstruction.

No common channel carrying these bounded-information allocation pairs into the unbounded-information terminal pair can be inferred. BI25 correctly identifies the missing conditional divergence. HR5's score is evaluated at the last feasible prefix, so a post-forbidden-answer changed graph cannot be substituted for the completed original H_beta. This support/filtration distinction is essential and correctly stated.

BI26 follows from P(Z>u)<=d/u^2, the binary information bound, and E_Q Z<=u+Q(Z>u). The corrected positive-d domain and separate d=0 case are valid. Its application would require the entropy of the actual original response-selected record, which is not supplied by the coloring ceiling.

### Six-query critical witness

The specified source configuration has odd edges ax and by, even positive tree decorations, zero currents on all boundary edges of the two finite components, and vacuum exterior. It has exact sources (a triangle b triangle x triangle y, empty) and lies in the alternative-pairing B1 sector. Both complete marked components are finite.

Under the specified preassigned valid NS order, the first odd reveal ax moves the original nominal source a to x. All next five reveals at x are even. The ambient remaining lattice is connected before the last of those edges is deleted, so the original x triangle b source stays feasible through every earlier reveal. On the sixth deletion x becomes isolated; the original nominal source becomes infeasible for the first time, while the changed actual residual sources b triangle y remain feasible. Thus kappa=6 and the finite child is exactly {x}.

The complete pre-query component C_a of the changed-current sample contains both x and a, and straddles this remaining-graph cut. Earlier deletion of the positive ax edge is the exact reason whole-component containment fails. Each tree decoration can be made arbitrarily large; neither lies in the singleton finite child.

With explicitly integer-current partitions, the exact cylinder probability is W_int Z_0^int(outside)^2/(Z_A^int(full) Z_0^int(full)). The spin identity Z_A/Z_0=g(A)<=1 and the normalized-spin partition bound across M touching edges give the lower bound W_int exp(-2 beta_c M)>0, uniformly in the outer box. This is a finite cylinder and therefore retains positive probability under the adopted fixed-source critical current passage. No volume-uniform bound in the decoration size or source scale is claimed.

The witness refutes the deterministic containment inference for the specified valid preassigned rule. It does not refute an averaged lower-tail clock estimate and does not have four macroscopically separated marks. The manuscript's final scope preserves both limitations.

## Read source and verification boundary

All seven own sources in the following table were displayed and read in full; the initially truncated short FB segment was separately recovered before this verdict. They are the root-supplied local fixed-ref materializations, and each was locally hashed.

| Own source under work/ | Git blob |
| --- | --- |
| `ns-extinction-query-horizon.md` (QH) | `8f7e27a10a849f86b5114e1ab324b4561f67bd7d` |
| `single-stop-prediction-budget.md` (SP) | `53f06f1a5b5438ac2f6aaa1c2048e9e0642ecbb5` |
| `ns-finite-island-retention.md` (FI) | `2406133b44fbef0950bb0e012fe58d123b6ed9b8` |
| `ns-terminal-fragment-budget.md` (FB) | `da92054148c9065e5cd74b0fa9d2248794f2ebdc` |
| `ns-two-color-source-extinction.md` (SE) | `856a4607086825f041d1aa055ded9d78caf8a3f5` |
| `ns-extinction-component-clock.md` (HR) | `5d28d74fb425c7f056fcde63767651c15899e00b` |
| `killed-source-critical-passage.md` (KS) | `4a6364627a0be2342d4c55373f211c8c0470926e` |

For the IM review, the additional own source `work/native-mean-bubble-bridge.md` (NB), blob `f0797b11651fb04ea370486565a62f087bd3ea19`, was read in its definitions and full §5 envelope interface. Its other theorems are not newly reviewed here. The IM author ledger was read in full and its own proof binding independently recomputed: `a-source-ledger.json`, SHA-256 `ac99065224bde920020cb3e9d97ce7e43e919958cc4180d494ad19d4d1af27ea`, blob `61e1475c8310bb42696e8896ddbb757e9b3b35fc`.

Remote peer manuscripts were fetched through the GitHub plugin at `af963525edfaa99e6a50b92c84ebebe627a43117`. The first four were read in full. For the fifth (RHC), §§1–6 were read completely, including the directly cited cycle proof and its limitations; its later peer-intake section is not claimed as a full new audit.

| Peer path | Git blob |
| --- | --- |
| `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/query-bridge.md` | `a80f73033dfcb39047a21e33364d5980e2d33ef0` |
| `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/current-color-source.md` | `bc3c46be0a0f7b78f70dd3666a05a0bdec0edad8` |
| `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/source-extinction-pairing-separation.md` | `4a1be4ba84f75a622f75e97221bc2bc19768674a` |
| `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/sq-core-calibration-of-the-extinction-clock.md` | `c6ee9bc1eceb40dfe330f7fa7e90efeeac721cc9` |
| `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/source-response-height-and-cycle-obstruction.md` | `5ec7d83fb4d4006a296903558e04a773675be2ee` |

The review reconstructs the new deductions and the required interfaces from those proofs. The prior CT/EP localization, raw Wick hierarchy, ADS critical-current inputs, and HJK general source-coupling ancestry retain their explicitly recorded source scope. ADC was freshly reopened for the limited primary-source scope stated in the IM section; this is not an entire-paper audit. No other external primary ancestor was newly reopened or claimed completely reverified in this task.

No numerical checker, author helper, old regression, or formal proof assistant was run by this reviewer. The complete author script `p25_terminal_graph_check.py` was read statically; the captured JSON's summaries, metadata and count aggregates were inspected without rerunning it or recomputing its probability atoms. Its reported first execution and passing assertions remain author evidence, not an independent execution claim. The exact count totals match the manuscript. The script uses the uniform source w=1, fixed t=1/5 and N=4,8,16,24; it does not numerically test criticality or the Gaussian-shaped path source. The separate cubic fixture checks support and feasibility only. No asymptotic conclusion relies on this finite calibration.

At the inspected execution freeze the script is 15215 bytes / 395 LF, SHA-256 `81db7477c90986673a01ec8c6a9bfa0e31d510162021124bb48a2866aeb2047f`, blob `ca7811bffe42c702018e3fc29e902c69814e0fc5`; its JSON is 169602 bytes / 4294 LF, SHA-256 `39b024fe1f4be7c155179c7177ce726ded8a02d4051fbab54e5d9aa570adea53`, blob `0d117955a3878284eb7c5624f6b8fb4bea11a159`. The raw metadata's “float only for logs” phrase is narrower than the actual implementation; correction 5 records the needed accurate manuscript scope without rewriting executed evidence.

Only this scratch review was written; no repository/unit file or remote state was changed. The unchanged original missing estimate is a genuine positive original retained-energy or source-response payment, together with the other fixed-power/full-limit/conformal obligations.

