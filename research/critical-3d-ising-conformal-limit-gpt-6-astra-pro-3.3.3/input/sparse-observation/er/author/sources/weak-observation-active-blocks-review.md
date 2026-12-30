# Nonparticipant review of the active-source block calibration

Unit: Ising 3.3.6. Reviewer: endpoint-bridge contributor. Developer: query-bridge contributor. Verdict: **PASS** for the complete [weak-observation-active-blocks.md](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/weak-observation-active-blocks.md), (AB1)–(AB12), including its stated limitations. No mathematical revision is requested.

Reviewed mathematical freeze SHA-256: 2faee91925556765e22f1dd5f69a850699a578195e92e7c7b9bdb06b59d15bb7. The reviewer did not participate in the development of this extension or its source choice. The calculations below were reconstructed from the original disjoint-edge Ising law; neither the preceding fixed-source block manuscript nor a numerical certificate is needed as a proof input. The earlier weak-observation manuscript was independently reviewed already, but its unproved uniform even estimate is not assumed here.

Final canonical manuscript SHA-256: f93a6c9eeaa54f544976b6ad4eac5c293d17c4ff904f9b29463b81040bb77f9b. Only the header and final review metadata changed after the mathematical review; (AB1)–(AB12) and their proofs are unchanged.

## 1. Original physical moments and conditioning on the allocation

On one free Ising edge let \(d=\sigma_1\sigma_2\), so \(P(d=\pm1)=(1\pm\kappa)/2\) and \(X_b^2=2+2d\). The global flip gives \(EX_b=0\), and direct evaluation gives
\[
C_0=2(1+\kappa),\qquad EX_b^4=8(1+\kappa).
\]
For \(n\) independent blocks, the only surviving fourth-moment mixed terms have two factors from each of two distinct blocks. Their coefficient is \(6\binom n2\), hence
\[
EX_n^4=n\,8(1+\kappa)+3n(n-1)C_0^2.
\]
Substitution into the original deficit, normalized by \(2C_n^2=2n^2C_0^2\), proves (AB2), with
\[
\delta_0=\frac12\left(3-\frac2{1+\kappa}\right)
=\frac{1+3\kappa}{2(1+\kappa)}.
\]
No cross term of the physical fourth moment was dropped.

For two original replicas, the complete two-replica law factors over blocks, and the map to \(q_b=\sigma_b\tau_b\) is blockwise. Its disintegration given the complete \(q\) therefore also factors. Conditional on \(q_b\), simultaneous reversal of both replicas on block \(b\) leaves the conditional law invariant. Consequently both \(E(X_b\mid q_b)\) and \(E(Y_b\mid q_b)\) vanish. This proves the conditional cross-block cancellations (AB3), rather than relying on unconditional independence after conditioning.

In particular, the quadratic source density is exactly the average (AB4). The same argument also cancels \(E(X_bY_a\mid q)\) for \(a\ne b\). Each block density has mean one by the tower property, retaining the common original normalization \(C_n=nC_0\).

As a direct check of its only even nonconstant coefficient, write \(a=q_1q_2\). If \(a=1\), then \(d\) is distributed with coupling \(2J\), with mean \(2\kappa/(1+\kappa^2)\); if \(a=-1\), its conditional mean is zero. Thus
\[
m_b(a=1)=\frac{1+\kappa}{1+\kappa^2},
\qquad
m_b(a=-1)=\frac1{1+\kappa}.
\]
Since \(P(a=\pm1)=(1\pm\kappa^2)/2\), these values give \(Em_b=1\) and
\[
E[(m_b-1)a]=\kappa(1-\kappa)=\ell.
\]
This reproduces the coefficient used in (AB7)–(AB8) directly from the physical conditional law.

## 2. All source responses are positive, with the stated adapted normalization

For a vertex \(bj\), only block \(b\) contributes to \(E(X_n\sigma_{bj})\), and that contribution is \(1+\kappa\). Dividing its square by \(nC_0\) gives \(s_{bj}=(1+\kappa)/(2n)>0\), proving (AB5). The cross-block original two-point functions vanish, so their squares vanish also. The allocation covariance consists of the stated independent \(2\times2\) blocks.

It follows that \((cs)_{bj}=(1+\kappa^2)s_{bj}\) and the adapted channel assigns the same nonzero strength to every coordinate:
\[
u_{bj}^2=(1+\kappa^2)^{-1}.
\]
The eigenvalues after normalization are \(1\) and \((1-\kappa^2)/(1+\kappa^2)\). Both are nonnegative, and the largest is one. Summing the \(2n\) equal terms in \(A_{\rm ad,n}\) gives
\[
2n\,\frac1{1+\kappa^2}
\left(\frac{1+\kappa}{2n}\right)^2
=\frac{(1+\kappa)^2}{2n(1+\kappa^2)}.
\]
This verifies (AB6), including its dependence on \(n\). No zero-response vertices are observed artificially, and no zero-response convention is needed.

## 3. Actual output law and linked variance

For each block, the channel likelihood expands as
\[
L_b=1+\sqrt r(\xi_{b1}q_{b1}+\xi_{b2}q_{b2})
+r\varepsilon_bq_{b1}q_{b2}.
\]
The one-coordinate means of \(q_b\) vanish and its two-coordinate moment is \(\kappa^2\). Hence \(Z_b=1+z\varepsilon_b\). Physical block independence and conditional channel independence prove both the product \(Z_n=\prod_bZ_b\) and the actual output product law \(Z_n\nu\), not merely independence under the reference \(\nu\).

The preceding direct calculation of the even coefficient gives \(e_b=r\ell\varepsilon_b\). Division by the actual output density yields \(m_{b,t}-1=e_b/Z_b\). The two-point calculation
\[
E_\nu\frac1{Z_b}
=\frac12\left(\frac1{1+z}+\frac1{1-z}\right)
=\frac1{1-z^2}
\]
therefore gives
\[
E_{\rm out}\frac{e_b}{Z_b}=0,\qquad
E_{\rm out}\left(\frac{e_b}{Z_b}\right)^2
=\frac{(r\ell)^2}{1-z^2}.
\]
The posterior of the full quadratic source is the average of the block posteriors. Since the actual outputs are independent and the centered block posterior means have mean zero, its variance is \(1/n\) times this last quantity, proving (AB8).

Substitution of \(r=t/(1+\kappa^2)\), \(\ell=\kappa(1-\kappa)\), and (AB6) gives both ratios in (AB9) exactly. For fixed \(0<\kappa<1\), one has \(0<z<\kappa^2/(1+\kappa^2)<1\), so the first ratio is bounded uniformly over \(0<t<1\) and all \(n\). This statement does not depend on taking \(t\) small before \(n\) grows.

## 4. Reference-measure cross terms and their cancellation with the denominator

Linearity of (AB4) and physical block independence yield (AB10) with the factor \(1/n\). In the square of its sum, each of the \(n\) diagonal terms contributes \((1+z^2)^{n-1}\) before multiplying by \((r\ell/n)^2\). For two different distinguished blocks, the reference expectation of each singled-out factor is
\[
E_\nu[\varepsilon_bZ_b]=z.
\]
Thus the \(n(n-1)\) ordered off-diagonal terms each contribute \(z^2(1+z^2)^{n-2}\), and are nonzero. Combining these contributions gives
\[
E_\nu E_n^2
=(r\ell)^2(1+z^2)^{n-2}
\left[\frac{1+z^2}{n}+\frac{n-1}{n}z^2\right]
=(r\ell)^2(1+z^2)^{n-2}(n^{-1}+z^2).
\]
At \(n=1\), the negative exponent cancels against the factor \(1+z^2\), leaving \((r\ell)^2\), as required. This verifies all cases of (AB11).

For completeness, one can also see the essential linked cancellation directly in \(E_\nu(E_n^2/Z_n)\). A diagonal summand leaves \(1/Z_b\) on its distinguished block and one power \(Z_a\) on each other block. Each other block has \(E_\nu Z_a=1\), so the contribution is \(1/(1-z^2)\). An off-diagonal summand instead leaves \(\varepsilon_b\varepsilon_a\) on its two distinguished blocks. Their independent fair-sign means vanish. Thus only the \(n\) diagonal terms survive:
\[
E_\nu\frac{E_n^2}{Z_n}
=\frac{(r\ell)^2}{n^2}\,\frac{n}{1-z^2}.
\]
This is precisely the actual variance (AB8). The disappearance of cross terms in this integral is different from, and compatible with, their nonzero values in the unweighted numerator.

Finally, product independence gives \(E_\nu Z_n^{-1}=(1-z^2)^{-n}\), and dividing (AB11) by \(t^2A_{\rm ad,n}\) gives (AB12), using \(r^2/t^2=u^4\). For fixed positive \(t,\kappa\), both \(z\) and \(\ell\) are positive, so both the inverse-density average and the displayed numerator ratio grow exponentially with \(n\).

## 5. Scope and verdict

This is an exact finite ferromagnetic Ising family with strictly positive original source weights at every vertex. It disproves a uniform inverse-density bound of the displayed type and a direct uniform unweighted Parseval bound for the full even numerator, including with the source-adapted observation strengths. The actual posterior variance nevertheless has the desired \(t^2A_{\rm ad,n}\) scale in this family. It is therefore not a counterexample to the proposed averaged even-posterior estimate.

The graph is a disjoint union of finite edges, and the source grows with the number of components. The physical \(\delta_n\to0\) is the exact independent-block fourth-cumulant dilution. No connected-graph counterexample, homogeneous critical cubic statement, critical source limit, or conformal claim follows. The manuscript correctly preserves these boundaries.

All of (AB1)–(AB12) pass the independent reconstruction. No numerical check is needed, and none was used in place of a proof. The full-source extension is reviewed on its own mathematics; the earlier fixed-source block review is not counted as a review of this extension.
