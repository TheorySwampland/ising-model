# Nonparticipant review of repeated indices in the source cumulant

Unit: Ising 3.3.6. Reviewer: energy contributor. Developer: query contributor. **PASS** for RN1–RN5, all repeated-index multiplicities, the matrix estimates and constants, and the stated actual critical fixed-source scope. No mathematical formula required correction.

The complete [source-cumulant-repeated-indices.md](../work/source-cumulant-repeated-indices.md) was read and independently reconstructed at submitted SHA-256 `ea6ed148d544766b2e6cb7dd02640df72f5c5e5eaaddd9327ba8ec687938892d`. One self-contained notation clarification was requested: define the unweighted \(\ell_{ab}\) used in the final distinct-index kernel, together with \(c_{ab}\), and state the inherited actual critical fixed-window/summable-source scope explicitly. Those additions were read and verified at clarified mathematical freeze `347f4c9cb9db60d5c6ed273a073dee34c1e10064334b85a2d8b49cb221940ffe`. The original RN1–RN5 formulas and their proofs did not change.

The reviewer did not develop these repeated-index identities or the preceding connected hierarchy. The coordinator reported independent overlap with the developer on some repeated-label identities; both are development contributors, not this nonparticipant reviewer. The review uses exact algebra and requires no numerical test or higher-order recomputation.

## 1. Actual retained tensor and derivative inputs

The preceding [connected-observation-hierarchy.md](../work/connected-observation-hierarchy.md), canonical SHA-256 `371ca7e76cfa575fad2216940cf4a22104cd8380dac88215b396524ffcbcdb38`, has a separate full coordinator review. That manuscript was read, and in particular CH14–CH15 and its fixed-experiment critical scope were checked for the exact inputs used here. The coordinator's completed [review](connected-observation-hierarchy-review.md), SHA-256 `0a5f62670284e9cfa4e92eec7e148ace08b1bee2736968ff6f2a5bb04e3d40ce`, is retained. This review does not count the earlier filtering hierarchy as a newly reviewed independent result.

At the zero-field actual allocation law, write \(Z_i=u_iq_i\), with \(Z_i^2=u_i^2\) constant. Then
\(M_{ij}=E(Z_iZ_j)\), \(H_{ij}=E[(m-1)Z_iZ_j]\), \(H_{ii}=0\), and \(0\preceq M\preceq I\). The connected tensor is

\[
L_{i_1i_2i_3i_4}
=E[(m-1)Z_{i_1}Z_{i_2}Z_{i_3}Z_{i_4}]
-\sum_{\{a,b\}\subset\{1,2,3,4\}}
H_{i_ai_b}M_{i_ci_d}.
\]

There are six choices of derivative positions. Centering \(m\) removes its singleton term, and zero-field parity eliminates blocks with an odd total number of observation variables. Thus these six two-block products are precisely the surviving cumulant subtractions, including when physical indices coincide. This independently checks the CH15 interpretation required by RN1.

The retained derivative bound from CH14 is
\(V_m''''(0)\leq\|L\|_{HS}^2+48\|H\|_{HS}^2\).
The separately reviewed physical initial-source estimate is \(\|H\|_{HS}^2\leq4A\). The RN appendix uses these statements with their original zero-field and fixed-experiment meanings.

## 2. Every multiplicity in RN1

The four repeated-index patterns exhaust all tuples that are not pairwise distinct.

For pattern \(4\), the raw centered term is \(u_i^4E(m-1)=0\), and every subtraction contains \(H_{ii}=0\). Hence \(L_{iiii}=0\).

For pattern \(31\), the raw term is \(M_{ii}H_{ij}\). Of the six position-pair choices, three give \(H_{ii}M_{ij}=0\); the other three give \(H_{ij}M_{ii}\). The result is \(-2M_{ii}H_{ij}\).

For pattern \(22\), the raw term is \(M_{ii}M_{jj}E(m-1)=0\). The two same-index pair choices vanish, while the four mixed choices each give \(H_{ij}M_{ij}\). The result is \(-4H_{ij}M_{ij}\).

For pattern \(211\), with \(i,j,k\) distinct, the raw term is \(M_{ii}H_{jk}\). The subtraction \(H_{jk}M_{ii}\) cancels it exactly; \(H_{ii}M_{jk}=0\). Two choices give \(H_{ij}M_{ik}\) and two give \(H_{ik}M_{ij}\). The result is \(-2(H_{ij}M_{ik}+H_{ik}M_{ij})\).

This proves all of RN1 with the stated signs and factors. No raw moment bound was subtracted from another bound; the cancellation took place inside the exact cumulant first.

## 3. Ordered tensor counting in RN2

For a fixed ordered pair \(i\ne j\), the pattern \(i,i,i,j\) has four placements. Squaring its coefficient gives \(4\times4=16\), so its total is the first ordered sum in RN2.

For a fixed unordered pair \(i<j\), pattern \(i,i,j,j\) has six placements. Its squared coefficient gives \(6\times16=96\). Replacing the unordered pair sum by half the ordered \(i\ne j\) sum gives the displayed coefficient 48.

For a fixed repeated index \(i\) and an unordered pair \(j<k\), both different from \(i\), there are \(4!/2!=12\) placements. Its squared coefficient gives \(12\times4=48\), with precisely the restriction in RN2. The zero all-equal pattern contributes nothing.

These classes neither overlap nor omit a repeated tuple, so RN2 is an exact identity for the repeated-index Hilbert–Schmidt mass, not an inequality resulting from an overcount.

## 4. Row contraction, matrix order and all constants

Fix \(i\) and write \(h_j=H_{ij}\), \(r_j=M_{ij}\) for \(j\ne i\). Then

\[
\begin{aligned}
\sum_{j<k}(h_jr_k+h_kr_j)^2
&\leq2\sum_{j<k}(h_j^2r_k^2+h_k^2r_j^2)\\
&=2\left(\|h\|^2\|r\|^2-\sum_j h_j^2r_j^2\right).
\end{aligned}
\]

Multiplication by the coefficient 48 of pattern \(211\) gives the negative correction \(-96\sum_{i\ne j}H_{ij}^2M_{ij}^2\). Combining it with the positive 48 from pattern \(22\) leaves exactly the negative 48 term in RN3. This term has not been lost prematurely or assigned the wrong sign.

The remaining row coefficient obeys

\[
16M_{ii}^2+96\sum_{k\ne i}M_{ik}^2
\leq96(M^2)_{ii}.
\]

After discarding the explicitly nonpositive correction and using \(H_{ii}=0\), this proves
\(S_{rep}\leq96\sum_i(M^2)_{ii}\sum_jH_{ij}^2\).
Since \(M\) is positive semidefinite with spectrum in \([0,1]\), functional calculus gives the stronger chain

\[
0\preceq M^2\preceq M\preceq I.
\]

In particular every diagonal entry \((M^2)_{ii}\leq1\), proving \(S_{rep}\leq96\|H\|_{HS}^2\). This estimate does not require entrywise signs of \(H\) or of any higher cumulant. Multiplying the retained physical bound by 96 gives precisely RN4, \(S_{rep}\leq384A\).

The exact disjoint decomposition \(\|L\|_{HS}^2=S_{rep}+S_{dist}\), together with CH14, then gives

\[
V_m''''(0)
\leq S_{dist}+(96+48)\|H\|_{HS}^2
\leq S_{dist}+576A.
\]

This is RN5 with the correct constant and derivative convention. It bounds the fourth derivative itself, not the coefficient of \(t^4\) before division by \(4!\).

## 5. Distinct-index formula and actual critical scope

The clarified definition is
\(\ell_{ab}=E[(m-1)q_aq_b]=G_{ab}\operatorname{Cov}(X^2,\sigma_a\sigma_b)/C\), and \(c_{ab}=G_{ab}^2\). Multiplication by \(u_iu_ju_ku_l\) gives the displayed distinct-index physical kernel: the original two-replica raw centered moment minus all six products \(\ell_{ab}c_{cd}\). These formulas agree with the original source normalization and CH15. No estimate of the difference follows here from separate moment upper bounds, and none is claimed.

At a fixed finite observation window, the repeated-index identities are algebraic consequences of bounded actual random variables, \(Z_i^2=u_i^2\), parity and the exact cumulant definition. They therefore hold directly in the already constructed actual critical state. For a fixed nonnegative summable source, \(m\) remains bounded and its finite-source truncations converge uniformly with a positive eventual normalization. Conditional moments, finite tensors and the fixed finite sums converge, so the same identities and inequalities persist. The physical bound \(\|H\|^2\leq4A\) and the fixed-experiment derivative statement are retained at their reviewed scopes; no new thermodynamic conditional-law identification is needed.

When the window has at most three coordinates, the distinct-index sum is empty. This gives the claimed initial-derivative consequence only. It does not bound the positive-time hierarchy, provide an all-window bound on \(S_{dist}\), or establish a uniform Taylor remainder. The manuscript preserves these limits explicitly.

## Final status

RN1–RN5 and the complete clarified scope pass. The only requested changes were self-contained notation and an explicit statement of the inherited fixed critical scope. No formula, combinatorial count or constant needed revision. The reviewer did not run numerical tests or independently redevelop the preceding higher-order hierarchy.

The author's final header and closing review-status edits were read and verified as metadata only. The final canonical manuscript SHA-256 is `a6c031f25c666ccfa813367c4a784470e8a8c3f0f6d724cb716b45730f4274df`; the clarified mathematical freeze `347f4c9cb9db60d5c6ed273a073dee34c1e10064334b85a2d8b49cb221940ffe` remains unchanged. Later developments concerning the distinct-index tensor are outside this review and do not alter its historically stated open term.
