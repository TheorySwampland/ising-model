# Independent review of rooted connection source order

Reviewed 2026-10-06 by the peer-capacity/source-literature agent, after the reflected-response agent declared the new proof, checker, and report frozen.

**Verdict: accepted within the stated scope.** I found no material mathematical or implementation error. The tree support coupling, conditional obstruction, enlarged-target comparison, exactly weighted switching, and compensated transport inequality are valid. In particular, the error coefficient in front of \(f_uQ_A(M_w>0)\) is one for every odd number of ports. The unconditioned singleton source-order conjecture and the zero-error reflected pairing inequality remain unresolved.

## 1. Objects reviewed and verification provenance

I read the complete [proof](rooted-connection-source-order.md), complete [checker](../code/check_rooted_connection_source_order.py), and complete [report](../output/rooted-connection-source-order-checks.json), then independently recomputed the following identities:

| File relative to this unit | Bytes | SHA-256 | Git blob identity |
| --- | ---: | --- | --- |
| work/rooted-connection-source-order.md | 19792 | f487d51f4222b3afcd37dcff34b38136dbf0525338cd81b03a6fa63acdde1136 | 29ab75b75b09e1105b5f82ca3d4dbe5202ae86af |
| code/check_rooted_connection_source_order.py | 12188 | 462c055da256d47f579b939a37ba2b060a7a31a223dd2355dacbcb8f908e1e50 | a283222c73599a556ce7474faac3464a3a9f8c53 |
| output/rooted-connection-source-order-checks.json | 10830 | e806e5233af43d27325f98803c51da14d622865a299d5c7ce51fae7e3395ae4b | f838517969ab389629504a8a8533bf4cfb3a4eff |

These are content identities for the frozen local files. This review does not assign them a new repository commit.

The root agent performed the single independent checker replay for this review batch. It reported exit status zero, no failures in the 150 retained rooted comparisons, and byte-for-byte agreement of all three files with the pre-run snapshots. Its independently computed hashes agree with mine. I did not execute the checker, enlarge the fixture set, or repeat the finite enumeration. My checks comprise the mathematical derivations, static code review, independent hand calculations described below, and file-identity verification.

I read §1 and the complete Theorem 1 proof and critical-passage discussion in [source-multiplicity-response.md](source-multiplicity-response.md), through the end of its §2. That dependency has SHA-256 83cfc2665a842569385795222eadc4c953f85aefef10040ec3e039db519be5b3 and Git blob ed714c80d02efcaac1d3136261465a64e5869dd6. I also checked §1, including Eqs. (2)–(3), of [current-endpoint-response.md](current-endpoint-response.md), SHA-256 1d017c9be3ce1b4a230df2828e0d3f3ce726ff4c91072e2e2fd64179812c75aa and Git blob 9ca6413964b1475290895bf3246978a751a739fc. The remaining sections of those files are not newly certified by this review.

The preceding reflected multipoint batch had already received my [separate cross-review](review-reflected-multipoint-response.md). The historical [reflected Ursell literature audit](reflected-ursell-literature-audit.md) was my own earlier work and does not count as another independent review of this new argument.

## 2. The published source monotonicity has a location restriction

I read Duminil-Copin–Lis–Qian, [author PDF dated November 23, 2021](https://www.unige.ch/~duminil/publi/2021XORII.pdf), §3.2 on printed pp. 15–17, including Lemmas 3.2–3.3 and their component-factorization arguments. The same source condition is present in [arXiv:2107.12880v2, Lemma 3.3](https://arxiv.org/html/2107.12880v2#S3.SS2): the added source set must lie in one of the sets whose connection is measured.

Thus the cited theorem does not directly compare \(Q^{up,B}(u\leftrightarrow w)\) with \(Q^{up,0}(u\leftrightarrow w)\) when \(B\) is disjoint from \(u,p,w\). Enlarging the target to \(\{u,p\}\cup B\) is legitimate and introduces an additional event that must be retained.

There is a small notation issue when following the published proof literally: its preceding exploration uses components meeting \(V\), whereas applying the displayed source ratio with added sources \(A\subset V\) requires exploring from the opposite target, on the nonconnection event, so the removed set avoids \(A\). Interchanging the two targets gives that proof. The frozen note's direct \(C_w\) argument already uses the correct orientation and supplies a complete proof for its own setting.

To check that argument directly, set \(V_*=\{u,p\}\cup B\) and fix a possible component \(S=C_w\) disjoint from \(V_*\). The two currents are sourceless inside \(S\), all crossing edges have count zero, and the constrained inside factor is identical under both laws. After cancellation of the entire first-current outside factor,

\[
\frac{Q^{up,B}(C_w=S)}{Q^{up,0}(C_w=S)}
=\frac{g_B(G\setminus S)}{g_B(G)}
\le1
\]

whenever the denominator record is positive. GKS domain monotonicity proves the inequality; zero outside source partitions can be handled before normalization. Summing over \(S\) proves the enlarged-target comparison. Under the sourced law, the first current connects \(u,p\), so the enlarged hit event splits into the root hit and \(E_B=\{w\leftrightarrow B,\ u\not\leftrightarrow w\}\). This proves Eq. (10) with its exact error term.

The ordinary pair switching identity and the three-current reformulation in Eqs. (1?)–(3?) also have the correct normalizers. The finite general switching statement is given, for example, in [Panis, arXiv:2406.15243v1, Lemma 2.3, Eq. (2.4)](https://arxiv.org/html/2406.15243v1#S2.SS1), which I checked directly. Clearing denominators gives \(Z_0\) times the sourced connection numerator on the left and \(Z_BZ_{uw}Z_{wp}\) on the right. The third-current formulation preserves one common first current and does not create a support ordering.

## 3. Tree theorem, conditional fibers, and decreasing component records

### Tree support coupling

The tree proof is complete. Removing an edge fixes its current parity from the source parity on either component. These edge parities determine the entire source sector, so the edge counts are independent parity-conditioned Poisson weights. A vacuum edge is positive with probability \(1-1/\cosh J_e\); changing its required parity to odd forces it positive, while an unchanged even parity leaves the law unchanged. Coupling these support variables and then sampling the appropriate counts preserves both marginals. It establishes support inclusion, with no assertion that the integer counts themselves increase.

### Four-cycle support counterexample

The four-cycle calculation independently checks. At \(e^J=2\), the single-current categories zero, positive even, and odd have common-scaled weights \(4,1,3\). Thus an unconstrained even edge has weight \(5\). The vacuum source sector has two parity patterns, giving

\[
\mathbb P_0(\text{all four edges present})
=\frac{1+3^4}{5^4+3^4}=\frac{41}{353}.
\]

Two opposite sources give two length-two odd paths, and requiring the other two even edges to be positive gives

\[
\mathbb P_{\mathrm{opp}}(\text{all four edges present})
=\frac{2\cdot3^2}{2\cdot3^2\cdot5^2}=\frac1{25}.
\]

This refutes a general source-support ordering, while leaving the rooted two-current comparison open.

### Conditional counterexample and its full-total compensation

In §4 the bipartition of \(H=K_{2,3}\) is \(\{b,c\}\) versus \(\{u,p,w\}\), so \(\partial H=\{b,c\}\). Adding \(up\) gives the required four-source boundary for the total of the three colors. On the finer conditioning (5), the first current is precisely the edge \(up\), and the two remaining colors partition \(H\). Its cycle space has dimension two. The four admissible vacuum subsets listed in the note are exhaustive and equiprobable for every choice of positive edge couplings, since each edge has one quantum and the common product of couplings is unchanged.

The sourced union reaches \(w\) only when the vacuum subset is empty; the vacuum union reaches \(w\) for precisely the two four-cycles containing the \(w\)-branch. This independently gives \(1/4\), \(1/2\), and the difference \(-1/4\).

Root supplied a cycle-space decomposition for the larger conditioning on the total \(M=H\cup\{up\}\). I independently checked the remaining graph ranks, source-path constraints, and hit counts. With \(C_{xy}\) denoting the four-cycle formed by the \(x\)- and \(y\)-branches, the decomposition is:

| Vacuum subset | Admissible first-color choices | Hits in first plus sourced color | Hits in first plus vacuum color |
| --- | ---: | ---: | ---: |
| Empty | 8 | 8 | 4 |
| \(C_{up}\) | 1 | 0 | 0 |
| \(C_{uw}\) | 1 | 0 | 1 |
| \(C_{pw}\) | 1 | 0 | 1 |
| Triangle through \(b,u,p\) | 1 | 1 | 0 |
| Triangle through \(c,u,p\) | 1 | 1 | 0 |
| Each of the two five-cycles | 0 | 0 | 0 |
| Total | 13 | 10 | 6 |

For example, deleting a five-cycle separates the two first-color sources, so no admissible first current remains. The finer conditioning contributes \((4,1,2)\), leaving \((9,9,4)\) outside it. Hence the full-total conditional difference in this example is \(4/13\), exactly as reported. The negative finer fiber refutes the stated conditional shortcut, without refuting the full-total conjecture.

### Five-cycle component record

For the record \(C_0=\{0,1,2\}\), with first sources \(01\), the internal edge \(01\) has double weight \(15\) and the occupied even-even edge \(12\) has weight \(9\). The two crossing edges must both be zero and contribute \(16^2\). The remaining edge \(34\) has weight \(25\) in the vacuum case and \(15\) in the sourced case. The source partition values are \(5^5+3^5\) and \(3\cdot5^4+5\cdot3^4\). These recover \(900/7999\) and \(36/361\), respectively.

Equivalently, the ratio of records is the deleted-graph ratio

\[
\frac{g_{34}(G\setminus\{0,1,2\})}{g_{34}(G)}
=\frac{3/5}{285/421}=\frac{421}{475}.
\]

The residual decomposition (9) therefore identifies a real loss on source-avoiding records. Its missing term concerns where the compensating mass goes, including whether it reaches \(w\); GKS alone does not determine this allocation.

## 4. Exact weights and the coefficient-one compensation

Let \(A=\{u\}\cup P\), \(Q_A=Q^{0,A}\), \(K=|P\cap C_u|\), \(E=\{M_w>0\}\), and \(H=\{u\not\leftrightarrow w\}\). In the finite graph, \(K\) is odd and at least one, while \(M_w\) is zero or an even integer at least two. Also \(E\subset H\).

For a port \(p\), the source weight is

\[
\alpha_p=G_{up}h_p=\frac{Z_{up}Z_{P\setminus p}}{Z_0^2}.
\]

Multiplying a probability under \(Q^{up,P\setminus p}\) by \(\alpha_p\) converts its current numerator to one with denominator \(Z_0^2\). On the other side, multiplying an expectation under \(Q_A\) by \(f_u=Z_A/Z_0\) gives the same denominator. This checks the normalization in (12)–(13), including the common denominator used by the checker.

The event equality in (12) is correct: if \(u\leftrightarrow p\) and \(u\not\leftrightarrow w\), then \(p\) cannot lie in \(C_w\), so hitting \(P\setminus p\) is equivalent to having positive nonroot port multiplicity. Summing the indicators of \(u\leftrightarrow p\) gives \(K\), without an additional source-mixture approximation.

With \(q_p=Q^{up,P\setminus p}(u\leftrightarrow w)\) and \(q_p^0=Q^{up,0}(u\leftrightarrow w)\), direct switching yields

\[
R-L=f_u\mathbb E_{Q_A}[(K-1)\mathbf1_H]
+\sum_p\alpha_p(q_p-q_p^0).
\]

Applying the proved error comparison (10) and the exactly weighted identity (13) gives

\[
\begin{aligned}
R-L
&\ge f_u\mathbb E_{Q_A}[(K-1)\mathbf1_H-K\mathbf1_E]\\
&=f_u\mathbb E_{Q_A}[(K-1)\mathbf1_{H\cap E^c}]
-f_uQ_A(E).
\end{aligned}
\]

The last equality is pointwise: on \(E\), the coefficient is \((K-1)-K=-1\). The remaining expectation is nonnegative. This independently verifies Eq. (14), the stronger first line of (16), and the removal of any factor \(k-2\) for every odd \(k\). It does not depend on a finite example having \(K=1\) on \(E\).

The spin identities for \(L\), \(R\), and \(D(u;P)-G_{uw}D(w;P)=R-L\) are correct. Conditioning on \(\sigma_w=+1\) preserves even moments and turns an odd moment into its zero-field moment with an extra \(\sigma_w\). Therefore the pinned covariance interpretation in (15) applies to every odd \(P\) in the stated zero-field finite-graph setting.

## 5. The nonroot pair bound retains the necessary exclusion

I checked the full root-excluding argument in the cited Theorem 1, rather than accepting the bound from its statement. For \(s\in P\), write \(F_s=(A\setminus\{s\})\cup\{w\}\). Switching \(w,s\) on the total-current event gives

\[
Q_A(w\leftrightarrow s,\ w\not\leftrightarrow u)
=\frac{G_{ws}g_{F_s}}{f_u}
Q^{ws,F_s}(w\not\leftrightarrow u).
\]

In the second current alone, the \(w\)-component has another source. The union exclusion ensures it cannot be \(u\), so some \(t\in P\setminus\{s\}\) belongs to that component. The proof next adds a fresh vacuum only to this single-current connection event, where addition is monotone, and switches \(w,t\). The factor \(g_{F_s}\) cancels, giving

\[
Q_A(w\leftrightarrow s,\ w\not\leftrightarrow u)
\le\sum_{t\in P\setminus s}
\frac{G_{ws}G_{wt}g_{A\setminus\{s,t\}}}{f_u}.
\]

Summing over \(s\) counts every unordered pair twice and bounds \(\mathbb E M_w\). The fact \(M_w\ge2\) on its positive event removes that factor two in the probability bound (17). The exclusion of \(u\) is essential. The argument never removes an arbitrary sourced current from a union-connection event.

For \(k=1\), \(M_w\) is identically zero and the pair sum is empty. For larger odd \(k\), the coefficient-one cancellation has already taken place before this pair sum is used.

## 6. Critical passage and applicable rate

Combining the finite inequalities gives the particularly transparent denominator-free statement

\[
\boxed{
D(u;P)-G_{uw}D(w;P)
\ge-\sum_{\{s,t\}\subset P}G_{ws}G_{wt}g_{A\setminus\{s,t\}}.
}
\]

All marks are fixed before free-box exhaustion. Every term is a finite product of spin correlations, so passage to the specified critical free bulk state is direct. The frozen note's formulation using positive source denominators is also valid; the cancellation above makes the limiting requirement even more explicit.

A native-current interpretation of the retained positive expectation and error event uses only fixed-source double-current laws. The previously audited almost-sure finiteness of their marked components permits exhaustion by finite component records, followed by summation. The source input is [Aizenman–Duminil-Copin, arXiv:1912.07973v4, §3.2, footnote 3](https://arxiv.org/html/1912.07973v4#S3.SS2), read in the preceding cross-review, together with finite-source weak convergence. No claim about finiteness of an arbitrary three-current union is needed.

The existing actual critical bridge estimate \(q_w^{st}\le C_\kappa m^{-\kappa}\), for \(0<\kappa<1/3\) and every port at distance at least \(m\) from \(w\), combines with \(\omega_{st}\le1\) to give (18). The rate is uniform in the ports' mutual geometry and retains the explicit \(\binom{k}{2}\) budget. For fixed \(k\) the error relative to \(f_u\) vanishes as \(m\) grows.

The artificial single-matching-edge consequence follows from

\[
D(u;P)-tG_{uw}D(w;P)
=(1-t)D(u;P)+t[D(u;P)-G_{uw}D(w;P)].
\]

Both the factor \(t\) in the error and the restriction to this bridge geometry are correct. The bulk critical bridge rate has not been proved here for a free half-space, for all mirror matching edges at once, or with the extra strength needed after dividing by a continuum mesh. A vanishing permitted negative error does not establish the exact transport sign.

## 7. What the retained executable actually checks

For a rational \(e^J=n/d>1\), the single-current weights in the code are \(2nd,(n-d)^2,n^2-d^2\). Dividing by the common factor \(2nd\) recovers \(1,\cosh J-1,\sinh J\). Their five two-current union/parity classes are exactly

\[
z^2,\quad e(2z+e),\quad o(z+e),\quad o(z+e),\quad o^2.
\]

At \(e^J=2\) these become \(16,9,15,15,9\). The classes preserve both source parities and the union support, and sum all current counts. The source-table factorization, rooted vacuum identity, and connection computation are consistent with this compression. Choosing either endpoint of a pair as the root is harmless because the first current connects that pair.

Each of the five retained graphs has 30 disjoint-pair-source comparisons, giving the reported 150. The source-normalized \(B\)-hit calculation uses precisely \(u=0\), \(P=\{1,2,3\}\), \(w=4\). Its stored masses represent total mass, root avoidance, \(K\mathbf1_E\), \(\mathbf1_E\), and \((K-1)\mathbf1_H\). The division by \(Z_0^2\) correctly turns them into the spin-weighted error and positive residual. Its strong lower-bound assertion retains the positive residual appearing in (16).

**The compensated finite checks use \(k=3\) only.** In particular, the assertion \(K=1\) on the nonroot-hit event in that routine follows from having just four total sources. The theorem for all odd \(k\), and the removal of the former \(k-2\) factor, are consequences of the pointwise proof in §4 of this review; the existing execution must not be described as testing \(k\ge5\). No extra fixture is needed to validate that algebraic cancellation.

The three-color routine fixes the indicated source masks and counts all color assignments of each simple total graph. The prescribed four-source boundary leaves \(2^{10-4}=64\) five-vertex simple total graphs. The retained output reports 58 admissible totals, 352 admissible colorings, and no negative full-total fiber. This scope excludes parallel edge copies and larger source sets. The conditional counterexample and its unrestricted 13-coloring calculation have also been checked by hand above.

The nine nonuniform five-vertex and six six-vertex exploratory fixtures mentioned in the author's narrative are outside the retained executable and were not independently replayed or audited here. They are explicitly assigned no proof role. The accepted claims rely on the written finite arguments and the retained certificates, with the root agent's single replay recorded in §1.

## 8. Scope of the accepted conclusion

The new result is a proved compensated transport inequality with a nonroot-hit error, and an actual critical bulk rate for its pure-spin consequence. The coefficient in front of that event probability is one for every odd number of ports. The note also proves the finite tree case and identifies a strict failure of a particular finer conditioning in a proposed three-color approach.

The unconditioned singleton source-order conjecture, the general full-total three-color inequality, the exact single-bridge sign, and the full weighted reflected pairing inequality remain unproved in this work. No non-Gaussian scaling-limit conclusion, pure-power normalization theorem, or special-conformal cancellation follows from this batch. No frozen proof, checker, report, or peer file was changed during this review.
