# Complete nonauthor review of SFN: source-feasibility-weighted nonbridge payment

Reviewer: transport_review, Ising 3.3.3. Review completed 2026-10-09 UTC. Author: foundation_audit. **Verdict: PASS within the stated finite and fixed-source critical scope; zero mandatory corrections.**

I did not develop SFN's absolute minor, source-correlation weight, local comparison, entropy application or checker. Root assigned this review only after the author packet was frozen. Earlier reviews of other foundation manuscripts and my unrelated NCS source-coefficient research are not contributions to SFN. Root's task/navigation role and receipt of the author's formula announcements do not supply a second review vote here. This is one complete independent review of the new SFN manuscript; the existing P, T and N reviews remain upstream evidence and are not counted again.

The full frozen main was read, including SFN1–15 and every unnumbered proof, limit, provenance and execution paragraph. I also read the complete checker and report before one independent replay. All sixteen objects bound by the author freeze were checked by bytes, LF, CR, SHA256 and Git blob; exact copies of those objects and the author freeze are retained under author-packet. No author object, old freeze, repository file or remote object was modified.

| Frozen author object | Bytes / LF / CR | SHA256 | Git blob |
|---|---:|---|---|
| source-feasibility-weighted-nonbridge-payment.md | 16782 / 206 / 0 | 31b96f88c71d974737cef32bf3509e7b1360af7df11cc15fcb826a9044ffaf08 | fe6a21b7b2b3e70f34209037a5b7143f29062bb9 |
| check_source_weighted_payment.py | 5664 / 149 / 0 | 6ef0b0f1ce75fa4efe92cd9a2c2f27aff75934be1cb83b2273549ae794ddeb06 | e917b3e219fb4105d4d4ddf319566006f9e47615 |
| source-weighted-payment-checks.json | 1307 / 49 / 0 | 41b6d706ee815f1f7b4da849c54760aa770a3c44d179b7de6de3e3a75b5b799b | 1d9d377b7bfecd71ac0554ae9231a10e7eaa3d8f |
| freeze.json | 4507 / 136 / 0 | 6c079ff49ae171ae3cfb358f61bccc9c482dc39f00e1e5240e5842e61622696c | 5ae5ef9105f3ff003d664f0943adcdaa1a0c2009 |

## 1. The common-total identity and absolute minor

For any integer total N of boundary D, replace an edge of multiplicity N_e by N_e labelled units. The incidence matrix over F2 has rank |V|−k, with isolated vertices included in k. Its image consists exactly of vertex sets having even parity in every support component. Consequently every feasible first-color source A has precisely 2^(M−|V|+k) colorings. This counts all binomial multiplicities of the integer-current split: multiplying by the common total weight product J_e^N_e/N_e! and summing labelled allocations recovers the original factorial weights. The count is independent of A, not merely of its cardinality.

The empty first-color source is always feasible. Normalizing its total-current law therefore gives exactly
\[
g(A)g(A\triangle D)=g(D)\,\mathbb P^{D,0}(F_A).
\]
Ordering the two reference colors as (D,0) or (0,D) does not change their total law. When g(D)=0, no positive-weight current can have boundary D. Positive products on the left would give two currents whose sum has that boundary, a contradiction. The undivided statement is thus valid without inventing an impossible conditional law. Zero couplings are handled by their zero weights; the general finite minor does not require a strictly positive coupling on every listed edge.

Set D=B triangle C. On F_B, every support component has even B parity, so F_A and F_(A triangle B) have identical indicators. Their absolute difference is at most 1_(F_B^c). Applying the same identity to the two terms and to F_B gives
\[
|g(A)g(A\triangle B\triangle C)-g(A\triangle B)g(A\triangle C)|
\le g(B\triangle C)-g(B)g(C).
\]
This establishes SFN1 and SFN3 for all overlapping even sets. It uses a common total-current law throughout and does not switch an arbitrary event between incompatible source laws. If B or C is empty the two sides vanish; repeated physical labels are first reduced by symmetric difference. Taking D empty gives g(A)^2=P^(0,0)(F_A), so the later square weight has exactly the stated feasibility interpretation. This is a direct consequence of the already published own parity-discrepancy source identity, whose finite proof is reconstructed rather than replaced by a finite test.

## 2. Local component, source normalizer, collisions and bridges

At an actual original prefix, both nominal residual sources are feasible component by component. They need not have two points, and the second residual source need not remain empty. Nonbridge deletion preserves the queried component; with positive couplings all even local sources on that connected component have positive correlations, by a finite joining-path witness. Thus a,b,N and s in SFN5–6 are positive. The finite theorem with a fixed J>0 uses precisely this strict local domain, while the more general minor already treated zero couplings separately.

Sources in components other than the queried one contribute the same positive correlation factor to a,b and to both shifted numerators for targets in the queried component. That factor cancels in p,q,r before applying the minor. The correct weight is therefore
\[
s=g_{H|_{\mathscr C}}(S)=\frac{a+tb}{1+t\gamma},
\]
using local a,b, not the full global residual-source correlation. Replacing it by a smaller global correlation would weaken the assertion. No resampling of the actual source is justified by interpreting s² through an auxiliary double vacuum.

The one-bond parity recurrence gives p=tb/N and q=tb'/(a'+tb'); the true response ratio is r=(a'+tb')/N. Direct subtraction before taking absolute values yields
\[
r(q-p)=\frac{t(ab'-ba')}{N^2}.
\]
The ordinary deletion identity is \(\Delta_{xy}=t(h-\gamma g)/(1+t\gamma)\). Applying SFN1 with A=S, B=uv and C=xy bounds the absolute determinant by h−gamma g. Multiplication by s² cancels exactly N² and leaves
\[
s^2r|q-p|\le\frac{t(h-\gamma g)}{(1+t\gamma)^2}
=\frac{\Delta_{xy}}{1+t\gamma}\le\Delta_{xy}.
\]
The two powers of the original source denominator have therefore been retained and paid by the displayed weight. No lower bound on s or gamma was used in this local inequality.

A diagonal target has r=1 and q=p. A target wholly in another component changes only its independent factor and also has q=p. A target split across components has zero shifted source mass, so no undefined q is required. If the ordinary drop vanishes, the determinant bound forces the weighted parity difference to vanish too. All coincidences among source and target labels are included. The query is explicitly a nonbridge: one must not apply these formulas with positive a,b to a bridge that makes a parity sector infeasible.

Bridges that occur before the common target-separation stop have identical forced first-color parity under P and Q, since both target labels lie on the same bridge side. Their one-step divergence is zero. A bridge that would separate the target triggers stopping before its answer is revealed. The manuscript does not charge that forbidden answer as a common-support increment.

## 3. Original laws, filtration and normalization

The original law mu samples the ordered generating pair with weight w_a w_b G_G(a,b)/V and then sourced-plus-vacuum currents. Its NS policy is the unchanged synchronous query rule. The target pair is an independent indexing pair with the same two-point prior. Under Q the first current is shifted by x triangle y, the second is unchanged, and the four-mark prior is w_a w_b w_x w_y g_G(ab triangle xy)/(cV²), where c=EX_w^4/V²=3−2delta. Thus Q has total mass one. Initial connectedness ensures that the independent-pair prior dominates the four-source prior on their actual support.

The policy under Q still uses the nominal original residual sources. Up to the common stopping rule, actual and shifted sectors have the same feasible branches. The filtration retains the four physical marks, the past parity answers and all deterministic stop flags. The two colors are independent conditionally on each prefix; their shared adaptive edge choice is already known. The second-color kernel is identical under P and Q even when that color has acquired residual charges.

The finite prefix cancellation gives the exact density r/[c G_G(x,y)]. Multiplying it by the original target prior cancels G_G(x,y) and leaves w_x w_y r/(cV). This is the factor in SFN10. It is neither 1/V² nor a deficit-normalized law. At a nonbridge, a currently connected target could not have separated earlier, because deletions never reconnect components. The right-hand sum over the completed original mu record is therefore valid: a previously separated target cannot contribute a nonzero current local cost. Predictable prefix weights, including s² and the source-odds thresholds, reveal no future answers.

The ordinary nonnegative variance decrements telescope pathwise to V−V_(H_tau). SP9 gives their original mean Vl with 0≤l≤delta. Applying SFN9 and enlarging the nonbridge subset only on this nonnegative drop side gives SFN11, including its factor 1/c. Summed conditional TVs are not terminal-history TV; SFN does not identify them. Q is the full common-stop probability, not the terminal first-killing response law K/m from a different construction.

## 4. Entropy secants and the paid sector

For fixed 0<p<1, convexity of KL(Ber(q)||Ber(p)) bounds it by the chord from q=p to q=1 on the right and by the chord from q=0 to q=p on the left. Those endpoint costs give exactly the two coefficients in SFN12. Both endpoints q=0 and q=1 are covered with the standard entropy convention. The maximum coefficient C(p) is finite at every actual nonbridge prefix but need not be uniformly bounded.

Pointwise \(D/C(p)\le|q-p|\) and SFN11 prove SFN13. On zeta=min(b/a,a/b)≥eta,
\[
p\ge\frac{t\eta}{1+t\eta},\qquad
1-p\ge\frac{\eta}{t+\eta}\ge\frac{t\eta}{1+t\eta}.
\]
The last comparison uses t²≤1. Since log(1/x)/(1−x) decreases on (0,1), both secant constants are bounded by the stated C_eta. On s≥kappa, s²≥kappa². These facts prove SFN14 with precisely C_eta/(c kappa²), and its s²-weighted version without kappa^−2. Source odds are measured on H−e; the source correlation is measured on H. They are distinct quantities and neither is replaced by the vacuum anchor gamma.

For the geometric sufficient class, a finite edge set Gamma with boundary S gives sigma_S as the product of its bond characters. Repeated GKS yields g_H(S)≥product_(e in Gamma)G_H(e), and deletion monotonicity gives G_H(e)≥t. With at most L edges this gives s≥t^L and hence the announced coefficient. Gamma may include the queried edge because s is defined before deletion. A scale-growing L would not yield the asserted fixed constant; the manuscript explicitly requires fixed L and does not claim frequent occurrence of this sector.

SFN15 is a legitimate subtraction of a finite paid sector from N10's total nonbridge lower requirement. If the total is infinite, the bad sector is infinite because the complementary paid sector is finite; otherwise ordinary subtraction applies. Its scope remains N10's H family and 0<delta<1, with m=2−2delta+l. It does not show that H intersects every Gaussianizing sequence, and it does not bound I_bad above.

## 5. Fixed-source critical passage

SFN1 involves only finitely many spin correlations. Genuine free outer-box convergence on each fixed finitely deleted graph passes that inequality, retaining all formal source labels. In the actual critical NS construction each prefix has finitely many sources and deleted edges. Free correlations factor over the actual residual components; finite path witnesses give positive feasible-source correlations even if the component itself is infinite.

The stopped-law construction and fixed-source completion are inherited through NS, SP and N, not reproved by an infinite partition product. I checked the adopted main texts and their relevant finite-prefix normalization directly. I did not perform a new complete audit of every KS/HR/SL primary ancestor. SFN only needs their stated actual fixed-source prefix-density/telescope interfaces. This dependency is explicit.

At a fixed full Gaussian width, w is summable. Fixed-prefix target sums are finite, with prefix-dependent denominators allowed. Applying the already constructed actual density, then the pointwise SFN bound, gives nonnegative target and time sums dominated in expectation by the ordinary loss telescope. Tonelli is sufficient. The indicators s≥kappa and zeta≥eta are evaluated directly on the limiting prefix rather than passed through a discontinuous-indicator convergence claim. Neither finite expected lifetime nor entropy uniform integrability nor a scale-uniform positive source correlation is assumed.

The order is finite labels and free outer limits, actual finite prefixes in the established law, full source at fixed real R, nonnegative target/time summation, and only then varying R. No new source prior or selected scale law is introduced. The uncontrolled small-s and extreme-odds portions remain exactly the missing costs.

## 6. Source reading, attribution and bounded novelty

Fresh complete source-main reads for this review were P (425 LF), T (277 LF), N v2 (369 LF), NS (266 LF), and SP (278 LF). The initial combined T/N output was truncated near N's beginning; a separate N1–115 read supplied the missing text before completing the review. That truncated output is not counted as an additional read. The own parity-discrepancy manuscript was read through LF190, including all of section 5's exact identity and labelled proof; its later IIC/pivotal conclusions are not inputs. SE was read through LF245 for residual feasibility, conditional kernels, bridge support and the ordinary loss telescope; no fresh full 475-LF read is claimed.

The upstream reviews were read only in these ranges: P review LF1–60 and 210–232; T review LF1–80; N review LF1–65 and 190–233. These establish their exact objects, PASS status, roles and relevant boundary discussion, without claiming a second full independent review of those manuscripts. Their full copied strings are preserved as source objects. The SFN source ledger (136 LF), complete batch23 attribution supplement (89 LF), author freeze and metadata script were also read.

P already pays the empty queried-component and queried-edge source cases and its larger joint endpoint-projection sector. T already gives the determinant, both entropy secants, zero/controlled transverse-error payment and original-law cancellation. The RA postfreeze supplement correctly supersedes its historical new-sector claim without editing old RA. Those statements are consistent with the full P/T texts read here. SFN's new application is the general absolute minor with the local source-correlation-square weight. It is complementary to P/T: a fixed s lower bound does not require their projection/transverse condition, while their conditions can pay costs even at tiny s.

The labelled-fiber mechanism is already own parity-discrepancy equation (7). No generic switching, entropy secant, one-bond recurrence or historical correlation-inequality priority is assigned to SFN. This is a bounded comparison to the named frozen sources, not a repository-wide absence or literature-priority claim.

## 7. Checker audit, independent replay and exact execution count

The checker uses one five-vertex square with one pendant leaf, all exp(J)=2, and source weights 1,2,3/2,1/3,4/5. Its direct spin calculation has 32 states. The high-temperature parity parameter is exactly 3/5. The five integer double-current edge classes have weights (16,9,15,15,9)/16: zero/zero; both even with positive union; even/odd; odd/even; odd/odd. These follow from cosh J=5/4 and sinh J=3/4 and sum all integer multiplicities analytically, without truncation.

The 5^5=3125 compressed states include 291 with second boundary empty. Exact masses check all 256 even-source feasibility identities and all 4096 triples in the minor. The second part enumerates the original ordered-source/parity mixture, with source correlation canceled against its exact parity normalizer, and uses precisely the first-charged-vertex/first-unread-edge two-color policy. Its 100 original atoms produce 2000 local target checks with repeated-prefix multiplicity. Of those, 1136 positive terms are outside the two old empty/queried-edge source classes. These are not independent graph fixtures or evidence that all such terms violate P's larger projection criterion.

The local checker retains the full original source in a,b and computes the local s by restricting to the queried component. Its other-component factors cancel as in the proof. It checks s²r|q−p| against the actual drop/(1+t gamma), then checks the unchanged-mu mean against l and delta. The reported Q mean is the independently enumerated original-mu account divided by c using the analytically proved density identity; it is not a separate exhaustive enumeration of Q histories. This is sufficient as a calibration, but neither code nor report independently proves the change-of-measure theorem or any critical passage.

I copied the checker into the review replay directory and executed it **once**. It passed, and the entire produced JSON is byte-for-byte identical to the author-frozen report, with SHA256 41b6d706ee815f1f7b4da849c54760aa770a3c44d179b7de6de3e3a75b5b799b. No parameter scan, second fixture, old checker, symbolic experiment or additional mathematical replay was performed. The author separately reports one execution; the new count here is one reviewer execution, not a relabelled second author run.

Before that successful run, a task-message separator caused me to append the text “17” from “17 files” to the expected freeze hash in a metadata assertion. The assertion failed before copies were made; a following attempted launch then reported a missing script and executed no mathematical code. Root confirmed the correct 64-character hash. The author freeze was never inconsistent. Both failed preflight operations are retained in the evidence record and are not counted as successful or partial mathematical runs.

## 8. Final scope

SFN1–15 and the stated fixed-real-source critical application pass. No mathematical or scope revision is required. The reviewed gain is a correctly normalized source-weighted nonbridge information budget and an O(delta) bound on sectors with bounded-below local source correlation and balanced original source odds. The result does not establish how frequently those sectors occur, remove either weight/threshold obstruction, bound T's full transverse occupation cost, or pay the complete nonbridge information. It does not prove a positive critical fourth-deficit floor, an all-real pure-power unique non-Gaussian field, or conformal covariance. The original joint research goal remains open.
