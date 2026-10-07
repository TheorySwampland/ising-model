# Independent finite-current audit

Research date: 2026-10-08. **The finite checks establish neither a theorem nor a counterexample. A subsequent analytical proof now passes independent audit.** This note preserves the completed finite checks and records the later theorem audit below. The canonical result is [current-localization.md](../work/current-localization.md). No further broad scan was run for this handoff.

## Artifact

The verifier is [current-localization-audit.py](../work/current-localization-audit.py), copied unchanged from the temporary script used for the reported checks. Its SHA-256 is `8de5f13d56215178f787520340672358fd41efd1d38a22a06c17433254684ab4`. The execution environment reported Python 3.14.6; the script uses only the standard library.

Every invocation fixes \((a,b,c,d,z)=(0,1,2,3,4)\) and the current sources \((ab,cd)\). Vertices numbered at least five are unmarked intermediate vertices. **Each sampled instance checks one fixed labeling, not all fifteen pivot/pairing choices.** Random samples are draws with replacement and are not claimed to be distinct models.

## Algorithm

For an edge with \(e^{K_e}=P_e/Q_e\), the current weights for zero, positive even, and odd occupancy have common denominator \(D_e=2P_eQ_e\) and integer numerators \(D_e,(P_e-Q_e)^2,P_e^2-Q_e^2\). Writing \(L=\prod_eD_e\), \(\widehat Z_S=LZ_S\), and \(\widehat W=L^2W\), the proposed probability inequality is exactly

\[
\widehat W\widehat Z_\varnothing^2
\ge \widehat Z_{az}\widehat Z_{bz}\widehat Z_{cz}\widehat Z_{dz}.
\]

Here \(W\) is the two-current weight of the event that all five marked vertices lie in one union component. The probability notation requires \(Z_{ab}Z_{cd}>0\). The denominator-cleared comparison extends to disconnected inputs; positive right-hand side already forces the marked vertices into one underlying graph component.

The verifier obtains each induced-subgraph partition weight by exact spin enumeration:

\[
\widehat Z_S(U)=2^{|E(U)|-|U|}
\sum_{\sigma\in\{-1,1\}^{U}}\sigma_S
\prod_{uv\in E(U)}
\begin{cases}P_{uv}^2,&\sigma_u=\sigma_v,\\Q_{uv}^2,&\sigma_u\ne\sigma_v.\end{cases}
\]

Negative powers of two are evaluated by exact integer division, with divisibility asserted. This route does not enumerate current categories or current supports.

Set \(H(U)=\widehat Z_{\{a,b\}\cap U}(U)\widehat Z_{\{c,d\}\cap U}(U)\), and let \(R(C,D)=\prod_{e\text{ crossing }C,D}D_e^2\). The connected-union weight on \(U\) is reconstructed by its component containing the least-numbered vertex \(r(U)\):

\[
K(U)=H(U)-\sum_{\substack{C\subsetneq U\\r(U)\in C}}
K(C)H(U\setminus C)R(C,U\setminus C).
\]

Odd inherited source parity gives zero. For \(T=\{a,b,c,d,z\}\), the required event numerator is

\[
\widehat W=\sum_{T\subseteq C\subseteq V}
K(C)H(V\setminus C)R(C,V\setminus C).
\]

Thus unused intermediate vertices need not belong to the marked component. When there are exactly five vertices, the script separately asserts agreement with the partition Möbius formula over the five partitions that keep \(a,b\) together and \(c,d\) together. All pass/fail decisions use integer arithmetic; the displayed floating-point ratio is diagnostic only.

## Scope

| Vertex count | Scope | Instance/comparison count | Seed | Negative exact difference |
| --- | --- | ---: | ---: | ---: |
| 5 | Every simple labeled topology, \(e^K=2\) on present edges | 1,024 | None | 0 |
| 5 | Heterogeneous random draw | 3,000 | 1908 | 0 |
| 6 | Heterogeneous random draw | 5,000 | 1908 | 0 |
| 7 | Heterogeneous random draw | 1,500 | 1923 | 0 |

The total is **10,524 comparisons at one fixed labeling per instance**. In the exhaustive topology check, 296 comparisons had zero right-hand side, 46 had positive right-hand side and equality, and 682 were strict. Each random invocation independently initializes `random.Random(seed)` and draws in lexicographic vertex-pair order from the ordered list \((1,1,11/10,5/4,3/2,2,3,10)\); a draw of one omits that edge. The repeated one is intentional.

From the repository root, these commands reproduce the reported scopes:

```sh
uv run research/critical-3d-ising-conformal-limit-defect/work/current-localization-audit.py --n 5 --topology-q 2/1
uv run research/critical-3d-ising-conformal-limit-defect/work/current-localization-audit.py --n 5 --count 3000 --seed 1908
uv run research/critical-3d-ising-conformal-limit-defect/work/current-localization-audit.py --n 6 --count 5000 --seed 1908
uv run research/critical-3d-ising-conformal-limit-defect/work/current-localization-audit.py --n 7 --count 1500 --seed 1923
```

## Focused review

After preserving the source, a two-model cross-check compared the primary support-enumeration verifier with this independent spin verifier. The inputs, written as \((u,v,P,Q)\), were the five-vertex star `[(0,4,2,1),(1,4,3,2),(2,4,5,4),(3,4,11,10)]` and the six-vertex graph `[(0,1,2,1),(0,4,3,2),(1,5,5,4),(2,3,11,10),(2,4,2,1),(3,5,3,2),(4,5,5,4)]`. For each model, the primary verifier checked all fifteen labelings and returned its minimum-ratio witness; that selected labeling was \((0,1,2,3,4)\) in both cases. The independent calculation matched its event numerator, empty-source partition weight, comparison left-hand side, and comparison right-hand side exactly. These two focused checks are separate from the scope table.

The primary [result](../work/current-localization-check.json) reports 4,412 models and 66,180 comparisons. Its all-fifteen-labeling scope is distinct from this audit's one-labeling scope; the counts must not be conflated. Neither finite check is used as proof of the later theorem. No commit was made.

## Analytical theorem audit

The subsequent proof of the localized inequality for five distinct marked vertices **passes independently**. A [detailed analytical review](current-localization-proof-review.md) records every normalization and hypothesis; the essential checks follow here. They apply to arbitrary finite free zero-field Ising ferromagnets with finite nonnegative couplings.

The source-monotonicity input is [Duminil-Copin–Lis–Qian, Lemma 3.3, printed page 17](https://www.ihes.fr/~duminil/publi/2021XORII.pdf). Its needed arbitrary-coupling form has a direct proof: explore the union \(C\) of double-current components meeting \(U\), on the event \(U\not\leftrightarrow V_0\), with first-source set \(A\subseteq V_0\). Since \(C\cap A=\varnothing\), all internal and second-current factors agree between the laws with first sources \(A\) and \(\varnothing\). For fixed \(C\), their probability ratio is

\[
\frac{\langle\sigma_A\rangle_{G\setminus C}}
     {\langle\sigma_A\rangle_G}\le1
\]

by GKS monotonicity; use the undivided inequality for vanishing terms. Summing over \(C\) and complementing proves \(\mathbb P^{A,B}(U\leftrightarrow V_0)\ge\mathbb P^{\varnothing,B}(U\leftrightarrow V_0)\), without a planarity or criticality assumption.

Set \(B=\{b,c,d,z\}\). Switching \(b,z\) on the all-five-connected event transforms sources \((ab,cd)\) into \((az,B)\) and preserves the total current. The first \(az\)-current connects \(a,z\), so

\[
T_z:=G_{ab}G_{cd}\mathbb P^{ab,cd}(\text{all five connected})
=G_{az}G_B\mathbb P^{az,B}(B\text{ connected}).
\]

For \(i=b,c,d\), source monotonicity with \(A=V_0=\{a,z\}\), \(U=\{i\}\), gives \(\mathbb P^{az,B}(i\leftrightarrow z)\ge\mathbb P^{\varnothing,B}(i\leftrightarrow z)\). Indeed, connection to \(\{a,z\}\) equals connection to \(z\) under the added-source law and contains it under the base law. Under both laws the component of \(z\) contains exactly one or three of \(b,c,d\), because it contains an even number of second-current sources. Therefore

\[
\sum_{i=b,c,d}\mathbf1_{\{i\leftrightarrow z\}}
=1+2\mathbf1_{\{B\text{ connected}\}},
\]

which upgrades the three marginal comparisons to the required four-vertex connection comparison. The overlap of the source sets at \(z\) is harmless: the parity statement uses the second current separately.

Base-law switching then gives \(G_B\mathbb P^{\varnothing,B}(B\text{ connected})=-U_4(b,c,d,z)/2\). Finally, fixing \(\sigma_z=+1\) creates nonnegative fields \(K_{iz}\). Its GHS third cumulant is exactly \(U_4(b,c,d,z)+2G_{bz}G_{cz}G_{dz}\le0\). Hence

\[
T_z\ge-\frac12G_{az}U_4(b,c,d,z)
\ge G_{az}G_{bz}G_{cz}G_{dz}.
\]

Zero-normalizer cases are handled by the denominator-cleared form and continuity; a probability statement is made only when its source normalizers are positive. This analytical audit establishes the finite localized theorem independently of the scans. It does not by itself establish a many-pivot inverse-bubble inequality.
