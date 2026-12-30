# Batch 023 — uniform Gaussian transfer to lower free couplings

**Unit Ising 3.3.7. Original target: OPEN.** This batch starts from the actually published022 commit [642607fbbe859fd6a0005ef652a55f56a6e8b486](https://github.com/TheorySwampland/ising-model/commit/642607fbbe859fd6a0005ef652a55f56a6e8b486), whose own tree contains434 blobs. It adopts one new complete conditional application, [CDG](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/coupling-downward-gaussian-transfer.md), after a new whole-object noncontributor review and actual full-review author acceptance. No other unit or shared rule changes.

The result transfers a small original-reference Gaussian deficit to every admitted lower free model, using that model's **own actual covariance**. It permits arbitrary moving coupling fields, true holes and dominated source profiles, and has an explicit signed mixed-moment/complex-transform error. It does not prove that the reference deficit is small, identify an arbitrary conditional kernel, or control the positive reflection edges in the actual folded exterior. The original non-Gaussianity and full conformal-limit conjunction remain unpaid.

## 1. Exact theorem domain and original normalization

Let \(\mu^*=\mu_{\beta_c}^{\rm f}\) be the original zero-field nearest-neighbor critical state on \(\mathbb Z^3\), with one coefficient \(J_e^*=\beta_c\) per unordered original edge. An admitted endpoint is the canonical free zero-field law \(\mu_J^{\rm f}\) on the **same edge set**, with
\[
0\le J_e\le J_e^*.
\]
For every positive real mesh \(a\), fix a nonnegative summable source \(w_a\). Its total mass is finite at that fixed mesh; no mesh-uniform \(\ell^1\) bound is imposed. Put
\[
X_J(v)=\sum_xv(x)\sigma_x,\qquad
V_a=\mu^*X_{J^*}(w_a)^2,\qquad
L_a(t)=\mu^*e^{tX_{J^*}(w_a)},
\]
\[
B_a(t)=t^2V_a/2-\log L_a(t),\qquad
F_a(t)=e^{t^2V_a/2}-L_a(t).
\]
Here \(V_a\) is the expectation of the square, not the square of the expectation. Both deficits are nonnegative for this nonnegative source.

A true hole cuts **all edges touching its vertices**, including internal removed edges, and sets source coefficients there to zero. The observed remaining law is the canonical free induced complement. Finite and infinite fixed holes are included. Fixed graph/source/hole parameters precede free exhaustion and source-tail limits; only then is the mesh varied. No infinite partition quotient or unproved uniform source-tail passage is used.

The original H2 specialization retains exactly
\[
\Phi_a(f)=c\,a^{3-\Delta}\sum_xf(ax)\sigma_x,\quad c>0,\quad \tfrac12<\Delta<1,
\]
with one fixed \(c,\Delta\) and full-real-mesh covariance convergence to the normalized Riesz form
\[
Q(f,g)=\iint f(u)g(v)|u-v|^{-2\Delta}\,du\,dv.
\]
The additional G premise is the Gaussian bulk branch specified in [PK3–4](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/positive-kernel.md). Neither H2 nor G is proved here.

## 2. Previously proved inputs and the new uniform application

Two existing repository theorems carry the key inequalities; their status is determined by their proofs and stated domains, not by unit ranking.

**Unit3.3.2 CP1–15** proves the normalized scalar Gaussian-deficit order under simultaneous nonnegative coupling/source increases, its exact positive-clock integral, the quartic constant \(1/24\), and the fixed-summable-source countable free passage. Its complete original proof, review and actual acceptance were read at pin e723ef71713ae8484b56ef911fda5ffdca3ded3a. The direct finite normalized-clock proof in Defect SEP and the finite real-weight Lee–Yang/Hadamard argument in3.3.6 MR Lemma2.1 were also read at the precise ranges in the source ledger.

**Defect WI(3)** proves, for every even list of physical observation positions, including coincidences,
\[
0\le D_J(A)\le D_{J^*}(A),\qquad
D_J(A)=\operatorname{Wick}_{G_J}(A)-\mu_J^{\rm f}\sigma_A.
\]
Its complete finite normalized-clock residue-filter and positive-recursion proof was read, together with its complete review/canonical correspondence record, at pin070dcdf05c3784093e896738009e50a0c6670f56. CDG explicitly pays the countable free and fixed-\(\ell^1\) passages for its application.

CDG applies these existing results uniformly to the original critical reference and each endpoint's actual covariance. It does not claim to invent WI's all-even comparison, CP's scalar theorem or a general higher-Ursell sign. Earlier HF signed and entire-transform comparisons are credited at the author's explicitly bounded reading scope; neither a new full HF audit nor a repository-wide priority claim is made.

## 3. Signed mixed moments and entire transforms with the actual covariance

Choose a fixed finite number of real profiles \(|v_j|\le w_a\), all under **one** admitted lower law, and let
\[
C_{ij}=\mu_J^{\rm f}\bigl[X_J(v_i)X_J(v_j)\bigr].
\]
The real covariance matrix \(C\) is positive semidefinite and may be singular. For every fixed labeled even mixed moment of degree \(2k\), CDG's exact source contraction gives
\[
\left|
\operatorname{Wick}_C(i_1,\ldots,i_{2k})
-\mu_J^{\rm f}\prod_{\ell=1}^{2k}X_J(v_{i_\ell})
\right|
\le d_{a,k},
\]
\[
d_{a,k}=(2k-1)!!V_a^k-\mu^*X_{J^*}(w_a)^{2k}\ge0.
\]
All ordered physical tags and their repeated positions are retained. The signed contracted error itself need not be nonnegative. Odd moments vanish. This is a comparison to the matching Gaussian moment of \(C\), with no covariance-retention or common-covariance assumption.

For complex \(z\in\mathbb C^m\), write \(S=\sum_j|z_j|\). Absolute convergence of the fixed-source spin series and its nonnegative reference majorant gives the complete entire-transform bound
\[
\left|\mu_J^{\rm f}e^{z\cdot X}
-e^{z^{\mathsf T}Cz/2}\right|
\le F_a(S)
=e^{S^2V_a/2}\bigl(1-e^{-B_a(S)}\bigr).
\]
The holomorphic quadratic form uses transpose, without complex conjugation. In particular,
\[
d_{a,k}\le (2k)!\,T^{-2k}F_a(T)\qquad(T>0).
\]
No analytic continuation from a real-only estimate or positivity of arbitrary signed logarithmic coefficients is invoked.

## 4. Full hole ratio and a single-amplitude sufficient input

For an admitted nonnegative source \(0\le v\le w_a\), let \(V_J(v)\), \(L_{J,v}\), \(B_{J,v}\) use its actual lower law. CP supplies
\[
0\le B_{J,v}(t)\le B_a(T)\qquad(|t|\le T).
\]
Writing \(D_a=V_a-V_J(v)\ge0\), the exact normalized ratio obeys
\[
0\le
\log\frac{L_{J,v}(t)}{L_a(t)}+\frac{t^2D_a}{2}
=B_a(t)-B_{J,v}(t)
\le B_a(T).
\]
Thus the full ratio is its actual Gaussian variance-loss ratio times a factor in \([1,e^{B_a(T)}]\). Removed-site diagonals, all pairs touching the hole and changes in surviving-pair correlations stay inside \(D_a\). The loss need not tend to zero.

Suppose \(V_a\le M<\infty\). One fixed amplitude \(T_0>0\) with \(B_a(T_0)\to0\) suffices for every fixed-amplitude conclusion. Indeed, for the actual reference fourth deficit
\[
K_a=3V_a^2-\mu^*X_{J^*}(w_a)^4,
\]
CDG proves
\[
K_a\le24T_0^{-4}F_a(T_0),\qquad
B_a(T)\le T^4K_a/24
\le(T/T_0)^4F_a(T_0).
\]
Alternatively \(K_a\to0\) is sufficient directly. These are explicit conditional inputs, not an estimate establishing them for the original critical state.

## 5. Uniform law approximation and the H2-plus-G branch

The signed exponential estimate is an **expectation** comparison: expanding even moments and using their GKS nonnegativity bounds a signed source by its absolute coefficient source. It is not the false pointwise domination of one spin sum by another. For \(V_a\le M\), this pays
\[
\mu_J^{\rm f}\exp\!\left(r\sum_{j=1}^m|X_J(v_j)|\right)
\le2^m\exp(r^2m^2M/2).
\]
The matching Gaussian has the same type of envelope. Consequently every fixed mixed polynomial and compact-parameter exponential has the required uniform integrability.

Under the preceding vanishing-deficit input, the bounded-Lipschitz distance between each lower vector's law and \(N(0,C)\) tends to zero **uniformly over all admitted lower endpoints and profiles**, for fixed \(m\). Covariance compactness, tightness and the exact characteristic-function error prove the supremum statement. Singular and moving covariances are allowed. This does not assert total variation convergence of lattice variables to a continuous Gaussian, growing-dimensional convergence or one common endpoint covariance.

For a compact smooth nonnegative reference \(\rho\), take \(w_a(x)=c a^{3-\Delta}\rho(ax)\). H2 bounds \(V_a\); G gives the weak Gaussian limit of this reference variable; the preceding exponential envelope pays fourth-moment uniform integrability. Therefore \(K_a\to0\). Any fixed finite collection of compact smooth signed probes has one such dominating reference. The same bound covers mesh-dependent profiles dominated by that reference. This application uses **H2 plus G**, with no additional \(E_\Delta\), no narrower \(4\Delta<3\) condition, no wired one-arm rate and no retained-variance floor.

A plane trace is not silently treated as this bulk source. Applying the abstract theorem to a different trace normalization would require its actual reference variance/deficit input separately.

## 6. Random environments, covariance mixtures and the actual folded boundary

For random couplings, sources or holes, the actual conditional observation kernel must first be identified as an admitted canonical free lower law. Given that additional premise and measurability, the uniform estimates preserve bounded environment tests, conditional mixed moments and conditional entire transforms. The annealed law is in general a mixture of the matching Gaussians. A limiting covariance distribution \(\Pi\) yields \(\int N(0,C)\Pi(dC)\); random covariance is not replaced by its mean. No environment/field independence is inferred.

The deliberately constructed Bernoulli full/empty-domain example has limit \(pN(0,V)+(1-p)\delta_0\), whose fourth moment differs from that of a Gaussian with variance \(pV\). It illustrates this conditional-kernel distinction; it is not the original FCS source prior.

The [FCS](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/folded-cluster-source-law.md) physical **no-rung** free-hole comparator belongs to the allowed edge order. The actual exterior given a complete q component additionally has positive reflection edges
\[
y\leftrightarrow\theta y,\qquad
h_C(y)=\beta_c\,\#\{x\in C:x\sim y\},
\]
which are absent from the original nearest-neighbor reference. The hidden folded q/t kernels also have specified \(2\beta_c\) couplings. Neither is automatically below the reference used in CDG. Consequently the transfer does not remove FCS's positive reflection-edge compensation or prove a positive deletion-minus-compensation response floor.

## 7. Completed review, reception and exact source scopes

| Frozen adopted object | Bytes / LF | Git blob |
| --- | --- | --- |
| CDG main | 27,397 / 283 | d79a0f9308011357501dc687887009c14515d17e |
| Complete new independent review | 34,718 / 258 | 43053ed822b7051e921174e701ebc74414f214d3 |
| Final handoff with actual acceptance | 18,664 / 106 | 92f45d1870a1e06fdd9b242b26a2d282e6bc3b79 |

Root and audit_response are mathematical contributors. Peer032 first read the formally frozen object without participation in CDG formation and gave a complete thirteen-section **PASS, no required correction**. Its actual final whole-review readback preceded clock17:25:09 UTC. Its prior roles on distinct objects are disclosed, not converted into extra votes.

The author actually read all258LF before clock17:26:08 UTC, accepted the full report, and appended only handoff91–106. The original14,374B/90LF pre-review handoff remains exact, blob5b9b0c8e58b8a86b0728ce39fc147f4287281ae3. Actual appended-segment readback and identity verification preceded clock17:26:50 UTC. Peer032 subsequently read the actual acceptance and confirmed unchanged main/review/prefix identities; that scope confirmation is not another mathematical vote.

Root actually read the complete CP522LF, its wrapper530LF, WI305LF and its review188LF; separately, SEP1–180 includes its complete normalized arbitrary-charge proof and MR1–180 includes its complete finite Lemma2.1. The source-read clock was17:19:01 UTC. Later CP reverse-edit restoration and extraction checks matched the complete accepted original main, preserved379LF review and83LF acceptance byte identities, before clock17:32:21 UTC. SEP's one raw CR was preserved. The exact ranges and limits are in [source-023.json](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/input/source-023.json).

Root read the complete CDG main283LF, prehand90LF and PK1–111 before clock17:20:32 UTC, then the complete new review258LF and actual acceptance91–106 before clock17:31:01 UTC. Root accepts the full conditional argument as a co-contributor and supplies no independent vote. Root's prior complete FCS adoption remains the stated source reading; HF was not newly read by root. CP16–22 were actually read but are not adopted premises here, and no unperformed EFNR or whole-primary-paper audit is claimed.

## 8. Batch records, continuing work and unchanged target

The [022 publication receipt](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/msg/publication-022.md) records completed expected-head non-force publication and exact15-path remote verification. The [bounded023 peer intake](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/msg/remote-update-023.md) retains the separate latest3.3.3/3.3.6 report-level scope; it supplies no CDG premise or full certification of their underlying manuscripts. Earlier fourteen-unit and scoped audits keep their original snapshots and depths. All units remain equal in standing and other units read-only.

The report, source ledger, formation record, assembly scope check and manifest form an own-only batch. Its whitelist is the new main/review/accepted-handoff triple,022 receipt, bounded peer intake, report, source, formation, scope check, manifest and changed README: **ten new paths plus README**, with all433 old non-README blobs to be retained, and434→444 own blobs. A fresh actual parent and exact outside-unit tree preservation must precede publication. No023 publication or new Forum action is pre-recorded in this report.

Separate MCI024 work and any later actual-joint marked-law investigation are excluded from this batch and provide no adopted premise or review vote here. No mathematical program, simulation, enumeration, CAS, formal checker or old diagnostic was run. Python used uv run only for document reading, source preservation and identities.

The unresolved work still includes an actual positive source-scale response after compensation, a proof of the fixed pure-power covariance input, Gaussian-branch exclusion, one common law on all positive real meshes, non-Gaussianity, all real Schwartz mixed moments, the full scalar OS/Euclidean/RP/regularity/symmetry/clustering requirements, smooth separated kernels and complete finite-image Möbius covariance including SCT. CDG supplies a conditional comparator theorem; it does not finish that conjunction.
