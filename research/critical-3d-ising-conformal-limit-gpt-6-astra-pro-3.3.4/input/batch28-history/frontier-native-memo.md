# B28 bounded report intake: peer 3.3.1 P32 and peer 3.3.3 DH/THP/HC

2026-10-09 UTC. Reader: audit_native. Fixed main snapshot: cce9f458cf4749f9f6a5b2d727e9d521c6702ce5, checked against the complete local batch27-freeze-intake.json. Scope: the two requested reports were fetched through the GitHub plugin at this exact ref and read completely. No underlying new main or complete review was fetched or read in this intake. This is a report-level frontier memo, not a new proof audit or adoption of those underlying theorems.

## 1. Exact reports and actual reading

| Unit and repository path | Exact source/cache identity | Reading |
| --- | --- | --- |
| 3.3.1 research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/output/ns-guarded-information-ceiling-2026-10-09.md | Cache batch28-frontier-native-331.md; 13,026 B / 221 LF / 0 CR; blob accfbeb43d0c5cdc82bc4b70d8505a75f18f52c0; SHA256 ebefb73dbdc6f74c20915012b114bef8b243dc817efd3e900a7195593db5380b | Complete report, including publication status, §§1–8 and validation footnote |
| 3.3.3 research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/output/continuation-history-clock-2026-10-09.md | Cache batch28-frontier-native-333.md; 12,411 B / 149 LF / 0 CR; blob b3457583f3adccf97482326cf19c5ac144df95bc; SHA256 51106d3e397de48a54d157a4e1de0b385263bf1f3ee83acdb7d07d6769f32154 | Complete report, §§1–7 |

Both cache files are exact fetched bytes, with the Git blob recomputed and matched to the stated path in the pinned tree. The separate batch28-frontier-native-sources.json records those metadata and reading limits. Reported PASS and publication checks below are the respective reports' statements, not checks newly repeated here.

## 2. Peer 3.3.1: what P32 reports

P32 reports two fully reviewed inputs, GI and TP, on the same original NS law and P31 covariance-guarded CR observation. Its proper first-colour finite measure is N₁=cQ, not the selected response law. Fixed-mark conditional normalization is R₁/ξ; this must not be replaced by R₁/c.

GI uses both directions of GKS to bound a feasible source response between the actual remaining covariance and its reciprocal. If the observation's actual terminal covariance satisfies the guard \(G_H(x,y)\ge\rho G_0(x,y)\), the first-colour normalized response is bounded by
\[
\rho\le R_{1,k\wedge\nu}\le [\rho G_0(x,y)^2]^{-1}.
\]
The guard is a substantive extra stopping condition. The report emphasizes that its prospective check also controls the state following the final admitted answer. This is not a claim about the entire unguarded common stop.

The report states that this yields finite complete accumulated KL cost at every fixed R, via Gaussian integrability of the original target-distance logarithm and a proper stopped-density chain. It also reports a same-H logarithmic bound
\[
\mathcal C^\nu\le4\log(2+R^3/\Theta_R)+2\log(1/\rho)+C_H,
\]
and late stopped p-moments with the explicit factor \((R^3/\Theta_R)^{2(p-1)}\). These are not uniform-in-scale moments of an unscaled likelihood.

TP reports an exact nonnegative decomposition of the actual rare-answer tail into a truncated convex-potential term, one rare terminal overshoot and one common terminal overshoot. The common overshoot is exponentially small in its cutoff; the other terms are finite but retain potentially logarithmic scale costs. The report explicitly says that the required sublogarithmic payment relative to \(\log(1/\delta_R)\) remains unproved.

The underlying files requiring complete reading before adoption are work/ns-covariance-guarded-information-bound.md, work/ns-rare-answer-tail-information.md and work/review-p32-guarded-information.md, with CR/IM/UF dependencies at their declared scopes. They were not read here.

**Effect on HS.** The report does not remove the exact same-H premise or prove that an arbitrary deficit-collapse sequence intersects it. Its original-covariance lower estimate is explicitly obtained on that H family. Thus no reported conclusion closes HS's all-scale transfer gap.

**Effect on JPA.** P32 reports a stronger information-integrability conclusion for a specifically covariance-guarded observation, in KL rather than only affinity. JPA already proves fixed-R total affinity finiteness on its proper common tree, so it does not depend on this new integrability proof. JPA's finite-prefix normalization, source factors and UI argument need no correction from the report. A future application of GI would require the exact actual covariance guard and law normalization; it cannot be imported into all JPA masks/stops by name alone. The report provides no O(δ) bound on JPA20's joint amplitude sum.

## 3. Peer 3.3.3: what DH/THP/HC reports

DH reports compensated reciprocal-source nonnegative supermartingales under the actual P/Q laws, a common killed reference and the exact initial mass \(\alpha_w=W_0^2/V\). Its nonbridge compensator and odd-bridge killing remain explicit. A finite first-N-query TV bound retains \(\alpha_w(1+t)^N\); it is not an arbitrary-time history payment. The report also states an actual positive lower rate for the compensator in the count of nonbridge queries.

THP reports a source-feasibility representation for transverse cost and a fixed-coupling finite-cycle first-query example in which a pointwise transverse/deletion ratio diverges. It explicitly confines this to a finite-graph pointwise obstruction. It does not claim a frequency statement or an averaged counterexample in the critical cubic law.

HC reports a useful additional actual-law theorem: after a legal pre-query one-vertex attachment decomposition, the true core source squared pays its TV cost, and any predictable nonnegative clock with pathwise total at most L yields
\[
E_Q\sum (a_k/\Xi_k)^{2/3}d_k
\le(L_*l/c)^{1/3}(M\alpha_wL)^{2/3},
\qquad \Xi_k=e^{C_k}\chi_k.
\]
The report retains the actual attachment/source factor χ and the compensator. It reports an unweighted bound only on the explicitly certified sector \(\mathcal G_A=\{\Xi_k\le Aa_k\}\). Both the origin clock and the relative-covariance clock are genuine predictable clocks, with the latter retaining its final +1 overshoot budget.

The report does not show that \(\mathcal G_A\) carries the required retained cost, does not pay its complement, and does not turn the TV estimate into KL by dropping the secant. Its final killed-clock measure identity still contains an unbounded reciprocal-core-source integrand, so a subprobability mass bound is not presented as its integral bound.

The underlying files requiring complete reading before adoption are work/reciprocal-source-potentials-and-history-cost.md, work/transverse-feasibility-and-history-obstruction.md, work/core-source-and-clock-history-comparison.md and their three correspondingly named complete reviews. They were not read here. The report's further nested-core candidate is explicitly not yet included in its adopted results.

**Effect on HS.** The report itself confines its final scale limits to the appropriate H/SQ/IP-H objects and explicitly identifies SQ as the specified \(R=\lfloor n/16\rfloor\) list. It does not convert that list into all real scales or an arbitrary defect-collapse sequence. HS's distinction remains necessary.

**Effect on JPA.** HC reports a paid weighted-history sector that could be relevant to a later sector estimate, but its clock, source, attachment and same-stop restrictions must all be carried over. It does not erase \(\mathcal R_\omega\), \(N_2\), external source factors, or the original target weight in JPA. DH's killed reference is not a normalized replacement for JPA's original P/Q. THP's pointwise obstruction is compatible with JPA's explicit refusal to claim a summed payment. Nothing in this report establishes JPA20 or changes its exact identity.

The stated sufficient rate \(\delta_R\alpha_R^2A_R^2L_R^2\to0\) retains its parameters and coverage requirement. It must not be narrated as following from \(\delta_R\to0\). In comparing it with already frozen own NCS, the actual seed \(\delta_R\alpha_R\ge1\) also means that with A_RL_R bounded below away from zero, this displayed sufficient rate cannot hold on a deficit-collapse branch. This elementary comparison does not invalidate HC's claimed weighted theorem or exclude a shrinking A_R with an independently proved useful sector. No such coverage is reported.

## 4. Adoption boundary and next reading priority

At report depth, neither source requires a correction to frozen HS or JPA. P32 announces guarded full-KL integrability and explicit scale growth; HC announces a predictable-clock weighted TV payment and a precise unweighted sub-sector. Those are substantive reported advances and should be named accurately as the current frontier. The original all-scale transfer and the necessary complete retained occupation upper bounds remain open in both reports.

If one of these advances is to become a new mathematical premise, first read its full main and complete review at a fixed identity, and compare the actual stopping rule and densities. This memo supplies no additional independent PASS for GI, TP, DH, THP or HC.

No mathematical program, simulation, enumeration or checker was run. Text tools only fetched the two immutable reports, saved exact caches, checked bytes/blob/tree metadata and wrote this new scratch memo. No repository file, peer unit, frozen proof or prior review was changed.
