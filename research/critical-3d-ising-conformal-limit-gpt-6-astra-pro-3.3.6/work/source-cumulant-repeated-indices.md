# Repeated indices in the next connected source tensor

Unit: Ising 3.3.6. Date: 2026-10-09, Asia/Shanghai. Query-bridge contributor. Complete nonparticipant review: **PASS**. This appendix was developed after the first mathematical freeze of [connected-observation-hierarchy.md](connected-observation-hierarchy.md). It does not modify that freeze or any B8 file.

Use its zero-field notation \(Z_i=u_iq_i\), \(M_{ij}=E(Z_iZ_j)\), \(H_{ij}=E[(m-1)Z_iZ_j]\), and
\[
L_{ijkl}=\operatorname{cum}(m,Z_i,Z_j,Z_k,Z_l).
\]
Then \(M_{ii}=u_i^2\), \(H_{ii}=0\), and \(0\preceq M\preceq I\). All sums below run over ordered tensor indices unless a restriction \(j<k\) is written.

The constant-square identity \(Z_i^2=u_i^2\), applied to the exact cumulant expansion (CH15), gives
\[
\begin{aligned}
L_{iiii}&=0,\\
L_{iiij}&=-2M_{ii}H_{ij} &&(i\ne j),\\
L_{iijj}&=-4H_{ij}M_{ij} &&(i\ne j),\\
L_{iijk}&=-2(H_{ij}M_{ik}+H_{ik}M_{ij})
&& (i,j,k\text{ distinct}).
\end{aligned}
\tag{RN1}
\]
For example the raw term in the last line is \(M_{ii}H_{jk}\). In the six subtractions of (CH15), it cancels the term \(H_{jk}M_{ii}\), while \(H_{ii}M_{jk}=0\); the other four terms give the displayed result. In the \(iiij\) case the raw term \(M_{ii}H_{ij}\) is reduced by three such terms. In the \(iijj\) and \(iiii\) cases the raw centered moment is zero. Thus these formulas retain exact cancellation and do not subtract moment upper bounds.

Let \(S_{\rm rep}\) be the squared Hilbert–Schmidt mass of \(L\) over tuples with at least one repeated index. The multiplicities of patterns \(31,22,211\) are respectively \(4,6,12\), so
\[
\begin{aligned}
S_{\rm rep}
={}&16\sum_{i\ne j}M_{ii}^2H_{ij}^2
+48\sum_{i\ne j}H_{ij}^2M_{ij}^2\\
&+48\sum_i\sum_{\substack{j<k\\j,k\ne i}}
(H_{ij}M_{ik}+H_{ik}M_{ij})^2.
\end{aligned}
\tag{RN2}
\]
Fix \(i\), and denote its off-diagonal rows by \(h_j=H_{ij}\), \(r_j=M_{ij}\), \(j\ne i\). The elementary inequality \((a+b)^2\le2a^2+2b^2\) yields
\[
\sum_{j<k}(h_jr_k+h_kr_j)^2
\le2\left(\|h\|^2\|r\|^2-\sum_jh_j^2r_j^2\right).
\]
Substituting in (RN2), the coefficient \(-96\) of the last sum combines with the \(+48\) from pattern \(22\). Therefore
\[
\begin{aligned}
S_{\rm rep}
&\le\sum_i\big[16M_{ii}^2+96\sum_{k\ne i}M_{ik}^2\big]
      \sum_{j\ne i}H_{ij}^2
 -48\sum_{i\ne j}H_{ij}^2M_{ij}^2\\
&\le96\sum_i(M^2)_{ii}\sum_jH_{ij}^2
\le96\|H\|_{\rm HS}^2.
\end{aligned}
\tag{RN3}
\]
The last step follows from \(M^2\preceq I\). Neither entrywise positivity of \(H\) nor a cumulant sign was needed for this combinatorial estimate.

For the actual original Ising source, the already reviewed physical estimate \(\|H\|_{\rm HS}^2\le4A\) consequently proves
\[
\boxed{S_{\rm rep}\le384A.}
\tag{RN4}
\]
Thus only the mutually distinct part
\[
S_{\rm dist}=\sum_{\substack{i,j,k,l\\\text{pairwise distinct}}}L_{ijkl}^2
\]
remains in the next zero-field tensor problem. The exact decomposition is
\(\|L\|_{\rm HS}^2=S_{\rm rep}+S_{\rm dist}\). Combined with (CH14), this gives the additional proved local bound
\[
\boxed{V_m''''(0)\le S_{\rm dist}+576A.}
\tag{RN5}
\]
A bound \(S_{\rm dist}\le K_{\rm dist}A\) is not proved here. It is a genuinely connected four-coordinate source question. Define
\[
\ell_{ab}=E[(m-1)q_aq_b]
=\frac{G_{ab}}C\operatorname{Cov}(X^2,\sigma_a\sigma_b),
\qquad c_{ab}=G_{ab}^2.
\]
In physical unweighted coordinates its kernel is
\[
u_iu_ju_ku_l\left\{
\frac{G_{ijkl}}C\operatorname{Cov}(X^2,\sigma_i\sigma_j\sigma_k\sigma_l)
-\sum_{\{a,b\}\subset\{i,j,k,l\}}\ell_{ab}c_{cd}
\right\},
\]
where \(c,d\) are the complementary two labels. The sum has six terms. No upper estimate for this difference is obtained by replacing each of its separate terms by a Wick upper bound.

If the window has at most three coordinates, \(S_{\rm dist}=0\); this observation concerns the initial fourth derivative only. It does not establish the desired all-window, positive-time posterior estimate. In particular neither (RN4) nor (RN5) supplies a uniform Taylor remainder.

All of this algebra also applies to the actual critical law at a fixed finite observation window and a fixed nonnegative summable source. It uses the bounded source and finite-dimensional moment setup already reviewed in (CH7) and the scope section of the hierarchy manuscript. No additional exchange of an infinite conditional law or new limiting argument is needed.

This appendix is an exact analytic development, with no finite graph scan or numerical certificate. The query contributor developed (RN1)–(RN5) and their proof before sharing the complete formulas. The coordinator subsequently reported independent overlap on some repeated-label identities; this is development agreement, not a nonparticipant review. The energy contributor completed the full [independent review](../msg/source-cumulant-repeated-indices-review.md) of (RN1)–(RN5), with verdict **PASS**. Only a self-contained coefficient definition and an explicit inherited critical-scope sentence were added before the clarified mathematical freeze; no formula or proof changed. Later changes are review metadata only.
