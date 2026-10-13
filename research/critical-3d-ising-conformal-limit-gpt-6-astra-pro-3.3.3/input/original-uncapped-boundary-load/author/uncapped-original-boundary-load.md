# Uncapped original boundary-load localization at every real scale

**ULB-v1. Ising 3.3.3. Sole author: /root. 2026-10-13 UTC.** This entire manuscript is a new composition of the closed OCP and SPL results. It has zero independent votes at author freeze and requires one complete nonauthor review. Its claim is an upper bound and a necessary location for a hypothetical positive score. The original three-dimensional non-Gaussian conformal full-limit problem remains **OPEN**.

## 1. Result, original law and precise weight class

Use exactly the original critical free zero-field nearest-neighbor Ising state on \(\mathbb Z^3\) and the fixed nominal policy in OCP/SPL. At each real \(R\ge1\), keep
\[
 w_R(z)=e^{-|z|_2^2/(2R^2)},\quad
 \lambda_R=\sum_z w_R(z)G_c(0,z),\quad
 V_R=\sum_{a,b}w_R(a)w_R(b)G_c(a,b),\quad
 \kappa_R=\lambda_R/\sqrt{V_R}.
 \tag{ULB1}
\]
Both original independent ordered pair priors \(\pi_R(a,b)\pi_R(x,y)\), where \(\pi_R(u,v)=w_R(u)w_R(v)G_c(u,v)/V_R\), and the actual sourced-plus-vacuum integer currents remain. All repeated physical labels, positive even current counts, Gaussian tails and source normalizers are retained. Denote the original law by \(P_R\), its unchanged full physical-kernel extension by \(\overline P_R\), and its actual likelihood by
\[
 \xi_R=\frac{g(a\triangle b\triangle x\triangle y)}
                   {G_c(a,b)G_c(x,y)},\qquad
 1\le\xi_R,\qquad E_{P_R}\xi_R\le3.
 \tag{ULB2}
\]
Here \(g\) is the original spin correlation with symmetric-difference source parity. The finite measure \(\xi_R P_R\) is not renormalized.

Let \(K\) be the complete finite positive-support raw root from the generating pair, and let \(\mathscr K\) be OCP's complete root record, including all four marks, the two internal integer arrays and the two full zero boundary arrays. Let \(E\) be the actual ordinary-completed pool including queried-zero endpoints, and put \(X_R=W_E/\lambda_R\). The source contracts make \(X_R\) \(\mathscr K\)-measurable. **It is not \(W_K/\lambda_R\).**

The allowed weights in this manuscript are
\[
 j_R\text{ nonnegative and }\mathscr K\text{-measurable},
 \qquad 0\le j_R\le\xi_R.
 \tag{ULB3}
\]
They may depend on the target marks in \(\mathscr K\). They cannot depend on the exterior currents or physical-kernel colors/coins/spins not in \(\mathscr K\). No fixed bound \(j_R\le B\), no target-blindness of \(j_R\), and no positive retained mass are assumed. This analytical class does not enlarge the genuine RPF selector class in any separate comparison with the full scalar \(\mathcal J_R\).

In the actual free-hole exterior \(H=\mathbb Z^3\setminus K\), retain OCP's source field \(F_H(u)=\sum_{z\in H}w_R(z)G_H(u,z)\) and the original true cut edges, oriented once from \(K\) to \(H\), with exterior endpoints \(u_e\). Define
\[
 \mathfrak a_R(K)=\lambda_R^{-1}
                 \sum_{e\in\partial_EK}F_H(u_e).
 \tag{ULB4}
\]
Repeated exterior endpoints remain repeated edge incidences. This load is finite for each supported finite record.

For the distinct exterior augmented components touching \(K\), write their masses as \(d_C=W_C\), and define OWC/OCP's original conditional spread score
\[
 \Psi_R(K)=\frac1{V_R}E_{\mathcal B_H}
      \left[\left\{\left(\sum_Cd_C\right)^2
                            -2\sum_Cd_C^2\right\}_+\right].
 \tag{ULB5}
\]
The expectation is the actual two-vacuum hole kernel from the complete record. Let \(\mathfrak M_K\) be the unordered mass of pairs of distinct exterior components joined through the actual root in the unchanged full physical extension. Set
\[
 \mathcal S_R(j)=E_{P_R}[jX_R\Psi_R(K)],\qquad
 \mathcal C_R(j)=\frac2{V_R}
                     E_{\overline P_R}[jX_R\mathfrak M_K],
 \qquad \eta=1-e^{-2\beta_c}\in(0,1).
 \tag{ULB6}
\]
Both scores are nonnegative and finite at every fixed R, as proved below. Neither is being identified with the full \(\mathcal J_R\).

Put \(t_R=1+\log R\). There is a finite model constant \(A\), independent of R, the admissible \(j_R\) and the deterministic threshold \(\ell\ge0\), such that
\[
 \boxed{\begin{aligned}
 0\le \mathcal S_R(j_R1_{\{\mathfrak a_R\le\ell\}})
       &\le A\kappa_R^2\ell^2t_R^2
        \le A'\frac{\ell^2t_R^2}{R},\\
 0\le \mathcal C_R(j_R1_{\{\mathfrak a_R\le\ell\}})
       &\le \frac{\eta^2A}{4}\kappa_R^2\ell^2t_R^2
        \le A''\frac{\ell^2t_R^2}{R}.
 \end{aligned}}\tag{ULB7}
\]
The constants apply to the prescribed original experiment. In particular, over all real \(R\to\infty\),
\[
 \ell_R=o(\sqrt R/t_R)
 \ \Longrightarrow\
 \mathcal S_R(j_R1_{\{\mathfrak a_R\le\ell_R\}})\to0,\qquad
 \mathcal C_R(j_R1_{\{\mathfrak a_R\le\ell_R\}})\to0 .
 \tag{ULB8}
\]
No stipulated collapse family or fixed likelihood cap is needed. These conclusions do not provide a positive total score.

## 2. Exact credited inputs and the all-real cost

OCP12 proves, for each supported complete root record,
\[
 0\le\Psi_R(K)\le\kappa_R^2\mathfrak a_R(K)^2.
\]
OCP14 proves
\[
 E[\mathfrak M_K\mid\mathscr K]
 \le\frac{\eta^2}{8}
       \left\{\left(\sum_eF_H(u_e)\right)^2
                                -\sum_eF_H(u_e)^2\right\}
 \le\frac{\eta^2\lambda_R^2}{8}\mathfrak a_R(K)^2.
 \tag{ULB9}
\]
These are the original OCP results, not new identities of ULB. Their proof uses the actual same-color contact identity with its correctly averaged nonnegative remainder, the complete-root hole law and the genuine root color/cut coins. It does not condition on an augmented graph and then declare its overlap colors independent. Free-spin correlation comparison supplies \(0\le F_H\le\lambda_R\), not stochastic ordering of current supports on deleted graphs.

SPL2 at the fixed order \((b,c)=(1,0)\), together with SPL7 and SPL11, gives the two further credited estimates
\[
 M_R:=E_{P_R}[\xi_RX_R]\le A t_R^2,\qquad
 V_R\ge cR^3\lambda_R,\quad \lambda_R\le CR^2,\quad
 \kappa_R^2\le C'/R\quad(R\ge1).
 \tag{ULB10}
\]
The last inequality is the elementary division
\(\lambda_R^2/V_R\le\lambda_R/(cR^3)\le C/(cR)\).
SPL's actual first-power bound keeps the remaining generating-pair source normalizer and estimates the target-blind observable X. We use that already proved bound only after \(j_R X_R\le\xi_RX_R\). We never collapse the target in \(j_R\), nor replace \(E\xi_RX_R\) by an unselected \(EX_R\).

The bound \(M_R\le A t_R^2\) is deliberately retained with its loss. Nothing here claims a uniform first-power budget, a tail estimate for \(\xi_R\), or a uniform bound on the source-weighted load moment.

## 3. Proof of ULB7–8 and the unbounded-weight passage

At fixed R, \(W_R=\sum_z w_R(z)<\infty\), and the original objects satisfy
\[
 0\le X_R\le W_R/\lambda_R,\quad
 0\le\Psi_R(K)\le W_R^2/V_R,\quad
 0\le\mathfrak M_K\le W_R^2/2.
\]
Together with \(E\xi_R\le3\) these show that both scores in ULB6 and all their restricted versions are finite even though \(j_R\) need not have a fixed cap.

For the spread score, multiply the first OCP estimate in §2 by
\(j_RX_R1_{\{\mathfrak a_R\le\ell\}}\) and take the original expectation. Its value is at most \(\kappa_R^2\ell^2E[j_RX_R]\), which is at most \(\kappa_R^2\ell^2M_R\).

For actual coalescence, first put
\(g_n=\min(j_R,n)1_{\{\mathfrak a_R\le\ell\}}\). This is a bounded nonnegative complete-record-measurable weight, so OCP14 applies, with the same actual physical kernel and the same \(X_R\):
\[
 \frac2{V_R}E[g_nX_R\mathfrak M_K]
       \le\frac{\eta^2}{4}\kappa_R^2\ell^2 E[g_nX_R].
\]
Let \(n\to\infty\) at this fixed R. Both nonnegative sides converge monotonically to their stated values, which are finite by the preceding fixed-scale argument and ULB10. This extends the original bounded-weight source contract without asserting a uniform cap or interchanging this passage with a scale limit. Equivalently one can multiply the conditional estimate ULB9 by the measurable \(j_RX_R\) and use nonnegative disintegration; the truncation makes the source extension explicit.

Inserting ULB10 proves ULB7. A deterministic family of thresholds satisfying ULB8 then makes the displayed upper bounds tend to zero. Uniformity over \(j_R\) follows only from the common domination by \(\xi_R\). It is not uniformity over modified experiments or arbitrary exterior-dependent selectors.

For every fixed \(\varepsilon>0\), the explicit choice
\[
 \ell_R=\frac{\sqrt R}{(1+\log R)^{1+\varepsilon}}
 \quad\text{gives}\quad
 \mathcal S_{R,\le\ell_R},\mathcal C_{R,\le\ell_R}
       =O((1+\log R)^{-2\varepsilon}),\qquad \ell_R\to\infty.
 \tag{ULB11}
\]
The notation on the left means precisely the restricted scores in ULB7. At finite R the threshold is just a nonnegative real number; no lattice rounding or selection of a mesh subsequence is needed.

## 4. Exact necessary high-load carrier statements

Let \(A_R=\{\mathfrak a_R(K)>\ell_R\}\), where ULB8 holds. Since both scores are nonnegative and linear in their weight, they split exactly into their \(A_R\) and complementary parts. Hence
\[
 \mathcal S_R(j_R)-\mathcal S_R(j_R1_{A_R})\to0,\qquad
 \mathcal C_R(j_R)-\mathcal C_R(j_R1_{A_R})\to0.
 \tag{ULB12}
\]
Consequently a hypothetical \(\liminf_R\mathcal S_R(j_R)\ge s_*>0\) implies
\(\liminf_R\mathcal S_R(j_R1_{A_R})\ge s_*\). Separately, a hypothetical
\(\liminf_R\mathcal C_R(j_R)\ge c_*>0\) implies
\(\liminf_R\mathcal C_R(j_R1_{A_R})\ge c_*\). The implications also apply along any unbounded subfamily of real radii.

These are necessary score locations, not proofs of either antecedent. They do not equate the two positive-floor criteria, give positive ordinary probability to \(A_R\), or give a uniform positive \(j_R\)-mass to it. No scale-uniform bound on the unweighted score is available that would justify such a conversion.

The event \(A_R\) is only an analytical partition inside the existing expectation. It is not a newly paid IRM selector, an observer stopping rule, or an event to which a late retained-mass theorem has been transferred. Original \(j_RX_R\) weights are kept on each side. A positive whole-pool \(\mathcal J_R\) need not come through this particular root/coalescence route.

## 5. A growing, pre-exterior cut-edge budget also vanishes

For each complete record choose an edge subset \(I_K\subseteq\partial_EK\) measurably in \(\mathscr K\), before exposing the exterior, with \(|I_K|\le m_R\) for a deterministic integer \(m_R\ge0\). On the same exterior realization and with the same root color use only the genuine original boundary coins on \(I_K\) to define the sub-coalescence \(\mathfrak M_{K,I}\). Exterior components are still those of the full unchanged hole augmentation, not components of a newly deleted exterior model.

OCP19 gives the conditional estimate
\(E[\mathfrak M_{K,I}\mid\mathscr K]\le
(\eta^2/8)m_R(m_R-1)\lambda_R^2\).
For \(m_R=0\) or 1 both sides are zero. Apply the same bounded truncation and monotone passage as in §3. The result is
\[
 0\le\frac2{V_R}E[j_RX_R\mathfrak M_{K,I}]
 \le\frac{\eta^2}{4}\kappa_R^2m_R(m_R-1)M_R
 \le C\frac{m_R(m_R-1)t_R^2}{R}.
 \tag{ULB13}
\]
Thus every deterministic \(m_R=o(\sqrt R/t_R)\) has vanishing weighted sub-coalescence, including the integer floor of the growing choice in ULB11.

All edge multiplicities are those of the original cut. A choice of \(I_K\) after seeing exterior currents, colors, component masses or favorable attachment outcomes is outside the statement. The unconditional same-color bound cannot be inserted after such a choice without its true conditional selection weight. ULB13 controls this actual retained coalescence only, not an arbitrary physical observable or the full \(\mathcal J_R\).

## 6. Limiting order, attribution and unresolved target

OCP supplies the existing complete-root and free-hole construction in the infinite critical law, the nonnegative same-color average, all-cut-edge estimates and pre-exterior budget. SPL supplies the original first-power mixed-cost theorem and all-real homogeneous normalization bounds. Their complete manuscripts, independent reviews and actual author responses are separately identified in the source ledger; historical pending headers are not rewritten.

The new argument is the composition in ULB7–13: extend OCP's bounded record weights by a fixed-scale monotone passage, pay the resulting original first-power pool cost with SPL, and use the homogeneous all-real \(1/R\) bound. No new contact identity, static-pair estimate, complete-component construction or review of those source theorems is claimed. This is a modest scope improvement, not a positive-response construction.

Countable original source sums and conditional kernels are inherited at their actually proved scope. Our additional expectation passages are nonnegative or bounded at each fixed R, followed only afterwards by the real-scale limit. Empty cuts, single edges and coinciding exterior endpoints retain OCP's zero or repeated-incidence conventions. No random denominator is introduced. Nothing requires an inverse-source uniform-integrability endpoint, a critical exponent, a new collapse family or interchange of growing holes with a scaling limit.

UMB and DQT, including their pending actual author receptions, are not premises of ULB. No small-diameter removal theorem is being combined here. A future joint diameter/load result would require its own matching of the weights, conditionings and actual completed acceptance chain.

The positive original weighted high-load score, a positive whole scalar where needed, the prescribed fixed pure-power normalization, all-real-mesh unique distributional field with all Schwartz moments, same-field non-Gaussianity, OS/clustering and full conformal covariance remain unpaid by this manuscript. Upper bounds and necessary carrier statements do not solve them.

All mathematics was handwritten. The local execution environment was disconnected during this remote continuation. Only UTF-8 prose, GitHub-native immutable blobs and exact returned-text comparisons were used; no mathematical, symbolic, numerical or received helper program ran. The companion self-check is not an independent vote. Adoption requires a complete nonauthor review of this entire manuscript and a later actual response from /root.
