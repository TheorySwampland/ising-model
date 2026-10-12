# General one-mark cumulant expansion at a first zero

**Ising 3.3.9; short author supplement by `/root/survey_structure`, 2026-10-12 UTC.**
Published in research batch 16 after designated nonauthor PASS and author acceptance; see the records below. The historical low-support paragraphs record the development preceding the subsequent [all-coupling, all-source cube theorem](cube-all-source-cone.md).

Let the original law be a finite connected zero-field pair-Ising ferromagnet with finite positive edge couplings. Use its **full** covariance \(G\), \(Q=G^{-1}\), and \(F(\theta)=E\cos(\theta\cdot\sigma)\), \(b=-\nabla F(\theta)\). Finite couplings give full spin support, so \(G\) is strictly positive definite. Let \(w\ge0\), \(S=\operatorname{supp}w\), \(|S|\ge2\), and \(\theta=\rho_1(w)w\). Adopt the existing connected-graph first-zero facts: \(b_x>0\) for every vertex, strict decrease of \(\rho_1\) under increasing any source coordinate, and the ensuing \(0<\theta_i<\pi/2\) for \(i\in S\).

Write \(t_i=\tan\theta_i\), \(C=\prod_{i\in S}\cos\theta_i>0\), \(t_A=\prod_{i\in A}t_i\), and \(M_A=E\prod_{i\in A}\sigma_i\), with empty products one. For every \(T\subseteq S\), define the **source-deleted polynomial on the unchanged spin law**
\[
 P_T(t)=\sum_{\substack{E\subseteq T\\|E|\ {\rm even}}}
 (-1)^{|E|/2}M_Et_E,
 \qquad
 F(\theta\mathbf1_T)=\left(\prod_{i\in T}\cos\theta_i\right)P_T(t).
 \tag{GZ1}
\]
In particular \(P_S=0\), while \(P_\varnothing=1\). Let \(U_k\) denote the ordinary labeled joint cumulant, with repeated site occurrences retained as separate labels.

## Exact expansion

For every free vertex \(x\), including \(x\in S\), the spin exponential product gives
\[
 \frac{b_x}{C}
 =\sum_{\substack{A\subseteq S\\|A|\ {\rm odd}}}
 (-1)^{(|A|-1)/2}M_{xA}t_A.
 \tag{GZ2}
\]
In the moment-cumulant partition formula for \(M_{xA}\), group partitions by the block containing the distinguished occurrence of \(x\). If the remaining labels in that block are \(B\subseteq A\), spin-flip symmetry requires \(|B|\) odd. Summing all partitions of the complementary labels reconstructs their moment. Therefore
\[
 M_{xA}=\sum_{\substack{B\subseteq A\\|B|\ {\rm odd}}}
 U_{|B|+1}(x,B)M_{A\setminus B}.
 \tag{GZ3}
\]
Even when \(x\in A\), its distinguished occurrence and its occurrence in the source set are different partition labels. The identity therefore retains the repeated-free-index cumulants; no partition or multiplicity is discarded.

Substitute GZ3 into GZ2 and write \(A=B\sqcup E\). Since \(|B|\) is odd, \(|E|\) is even and the sign factors exactly. The entire finite sum becomes
\[
 \boxed{\quad
 \frac bC=
 \sum_{\substack{B\subseteq S\\|B|\ {\rm odd}}}
 (-1)^{(|B|-1)/2}U_{|B|+1}(\cdot,B)\,t_BP_{S\setminus B}(t).
 \quad} \tag{GZ4}
\]
There is no combinatorial prefactor: each partition has one distinguished block and each resulting pair \((B,E)\) specifies exactly one original source subset \(A\).

Applying \(Q\) to the singleton-block terms uses \(QU_2(\cdot,i)=QG_{\cdot i}=e_i\). For \(i\in S\), multiaffinity and differentiation give
\[
 P_S=P_{S\setminus\{i\}}+t_i\partial_{t_i}P_S,
 \qquad
 \frac{b_i}{C}=t_iP_S-(1+t_i^2)\partial_{t_i}P_S.
\]
At \(P_S=0\), these imply
\[
 t_iP_{S\setminus\{i\}}
 =-t_i^2\partial_{t_i}P_S
 =\sin^2\theta_i\,b_i/C.
 \tag{GZ5}
\]
Outside \(S\), both the singleton sum's coordinate and the diagonal term vanish. Hence the general identity is
\[
 \boxed{\quad
 Qb-\operatorname{diag}(\sin^2\theta)b
 =C\sum_{\substack{B\subseteq S\\|B|\ge3\ {\rm odd}}}
 (-1)^{(|B|-1)/2}
 QU_{|B|+1}(\cdot,B)\,t_BP_{S\setminus B}(t).
 \quad} \tag{GZ6}
\]
This is exact at every zero in the displayed positive-cosine chart. Away from a zero, the additional term would be \(F(\theta)(\sin\theta_i\cos\theta_i)_i\), with zero entries outside \(S\); it is exactly the term removed by \(P_S=0\).

## First-zero coefficient sign and the six-source consequence

For every nonempty proper \(T\subset S\), strict source monotonicity on the **same graph and same spin law** gives
\(\rho_1(w)<\rho_1(w\mathbf1_T)\). The source-deleted characteristic function is positive before its first zero, so GZ1 at \(\rho_1(w)\) gives \(P_T(t)>0\). The empty-set case is one. Consequently every scalar coefficient \(Ct_BP_{S\setminus B}\) in GZ6 is strictly positive. This sign uses the first zero and genuine deletion of positive source weights; it is not a coefficientwise positivity claim for the polynomial itself at arbitrary phases.

For \(2\le|S|\le6\), only \(|B|=3,5\) occur. With \(T^B=-QU_4(\cdot,B)\), GZ6 reduces to
\[
 Qb-\operatorname{diag}(\sin^2\theta)b
 =C\sum_{|B|=3}t_BP_{S\setminus B}T^B
 +C\sum_{|B|=5}t_BP_{S\setminus B}QU_6(\cdot,B).
 \tag{GZ7}
\]
If both inherited tensor families are componentwise nonnegative, this proves \(Qb\ge\operatorname{diag}(\sin^2\theta)b\ge0\). For exactly six supported sites, the five-set complements are singletons and have polynomial one; the triple complements have
\(P_T=1-\sum_{\{i,j\}\subset T}G_{ij}t_it_j>0\) by the same strict source deletion. There is no sixth-support-specific new tensor.

Thus the already frozen rational cube certificate at \(\tanh J=2/9\), which covers **all** distinct triples and five-sets and **every** free coordinate, yields the first-zero quantitative cone for arbitrary nonnegative sources on at most **six** cube vertices. Strict positivity of its fourth tensors makes the residual strictly positive in every coordinate when at least three sites are supported. The one-site case is the separate exact equality already handled in the frozen manuscript; the chart dividing by \(C\) is not used there.

For seven or eight supported sites, GZ6 additionally requires the sign of \(-QU_8(\cdot,B)\) for seven-sets. That sign does not follow here from scalar cumulant alternation, covariance positivity, or the existing fourth/sixth certificates. On the eight-vertex cube it would be 64 exact coordinates at a prescribed coupling; none has been newly computed by this author. No new critical-coupling interval or growing-box result follows from the single rational coupling.

The moment partition derivation was completed before the full read of the frozen unpublished scratch manuscript `first-zero-source.md`; that file was then read completely to check conventions, existing source-order input, the repeated-free-index convention, and the exact scope of its 448 sixth-coordinate certificate. No program or old mathematical checker was run. GZ6 contains the existing four-source and five-source identities as its special cases, which retain their original authorship; the added result here is the arbitrary-support expansion and its six-support consequence.

## Author acceptance of the designated independent review

On 2026-10-12, /root/survey_structure read the complete final designated nonauthor review `first-zero-general-review.md`, SHA256 `78910778ed6fbc304e1be81437cdd7e88318bb1e7801edbce699ce5d607fcab0`, by /root/survey_scale, and accepts its PASS for GZ1–GZ7. The reviewed core, before this acceptance record, has SHA256 `c31250db723c9490da5c5adc9a67bf45abe99ff7db0331b153a95ba1993210a7`. Its bytes have not been changed by this append.

The sole requested correction was the missing backslash before the summation command in GZ3. It was applied before the above core hash was frozen and was rechecked by the reviewer. No mathematical correction or further requested edit remains. The review also covers the later all-coupling cube manuscript and exact certificates authored by /root/survey_legacy_forum; those are separate subsequent results. This acceptance neither attributes those computations to this author nor extends the finite-graph conclusions to the infinite critical state.

## Publication record

The designated reviewer repaired exactly five accidental CR bytes in the roman-font commands for even/odd, without changing any mathematical symbol or claim; the byte-only corrected accepted draft has SHA256 `77258c0a0c6736779b754437e6c5d1496a1fe9b322ece1e2815cc5f6343533a1`. The appended review record identifies and verifies this correction. Publication then changed only the opening status and identified the earlier development manuscript as unpublished scratch. No mathematical program was run for these editorial changes.

The all-coupling [CU theorem and certificate](cube-all-source-cone.md) now pay the cube's remaining tensor signs at every common finite J>0. The rational-coupling consequences and the eighth-order question in the historical paragraphs above describe the author's earlier development stage; they are not outstanding cube restrictions and are not independent inputs to the final all-coupling proof. The general-graph signs and the original critical scaling-limit problem remain open.
