# Independent review: tree path source payment and the complete posterior budget

Ising 3.3.5. Independent nonauthor, nonblind mathematical review. Reviewer: /root/scale_review24. Date: 2026-10-09 UTC.

## 1. Exact frozen object and verdict

**Verdict: PASS for TP1–TP30 and the accompanying unnumbered mathematical arguments, with their stated hypotheses and normalization. No mandatory amendment was found.**

**Reviewed object:** [batch29-tree-path-source-payment.md](tree-path-source-payment.md).

The author main has 19,896 bytes and 398 LF, SHA-256 571617eafbd08c80750dae1428377a02019879ca523df2a1b1682f8cea313d8e, git blob d57c59a75bd25a7cafaad877de2eec5f21ea85ad. The freeze JSON has 2,879 bytes and 64 LF, SHA-256 e59a75a0562b8470fb6c3d23616688df686f9e3db83381de1164dc9fab27f48d, git blob 3997bda4de5c101a757acbc23766fac1817ce678.

I completely read main LF 1–205 and 206–398, and freeze LF 1–64, in untruncated outputs. I independently recalculated the new path payment, its repeated-label and zero-correlation cases, the actual-output Hilbert-space estimate, subordinate-source calibration, and both response conversions. The prior TM verdict does not cover these new conclusions and was not used in place of checking them.

Root is the author of this manuscript. Before the frozen assignment, I received root's description of the candidate and acknowledged that it lay outside the then-current TM review; I supplied no construction, correction, or mathematical development. This TP review is therefore nonblind and nonauthor. Root's authorship, its prior PM/PP contributions, and its TM contribution supply no independent-review vote.

The newly assigned TP local check by /root/scale_review24/tree28_median_audit covered main LF 1–241 and the complete freeze. It separately verified the path-payment lemma TP11–TP20 and its interfaces, with no required correction. It did not read LF 242–398 or assess the complete posterior theorem or PM/PP conversions. My full review remains responsible for those parts and for the complete verdict.

The freeze maps development cache 29 to natural publication package 28, as the second tree companion with TM. This is a publication mapping, not a new research unit or a mathematical premise. The existing author header and prior frozen objects remain unchanged.

## 2. Hypotheses, actual law, and original normalization: TP1–TP6

The tensor theorem has these hypotheses: a finite physical tree, finite nonnegative pair couplings, zero initial field, deterministic finite nonnegative rates \(q\), and a deterministic nonnegative majorizing source \(w\) satisfying
\[
 F_x=\sum_yw_yG(x,y),\qquad q_xF_x\le w_x.
\]
The source being estimated is any deterministic \(0\le a\le w\). It selects the observable \(X_a\) without changing the prior spin law, couplings, rates, or output distribution. The proof does not require \(q_xF^a_x\le a_x\).

At zero field the independent edge-product representation gives
\[
 G(x,y)=\prod_{e\in[x,y]}\tanh J_e,\qquad G(x,x)=1.
\]
Zero-coupling edges remain part of the physical tree topology. They can make products vanish without changing unique paths or projections.

For \(Y(u)=\sqrt u\,s+Z\), with \(s_x=\sqrt{q_x}\sigma_x\), expanding the actual Gaussian likelihood gives
\[
 \mu_0(\sigma)\exp\left\{\sqrt u\,Y\cdot s-\frac u2|s|^2\right\}
\]
divided by its finite normalizer. Since \(|s|^2=\sum_xq_x\) is configuration-independent, the physical posterior fields are exactly
\[
 h_x(u)=\sqrt{uq_x}Y_x(u).
\]
No new interaction or substituted random-field distribution occurs. Zero-rate observations are independent noise.

The full tensor uses every ordered physical triple and the weight \(q_iq_jq_k\), including repeated labels. TP5 is an unnormalized tensor statement, so it includes \(w=0\). TP6 and the subsequent normalized budget/response displays use the explicit standing condition \(V_w=E_0X_w^2>0\). They never divide by the variance of \(X_a\).

There is no \(\rho\) assumption or upper restriction on finite \(u\) in TP5–TP6. The additional \(\rho\le1\) and strength conditions in Section 6 are retained when the previously proved response conversions are applied.

## 3. Rechecked TM interface for every subordinate source: TP7–TP10

I freshly read the exact TM source at LF 1–157, including its complete tree regression, median, and source-leg proofs. Its prior complete reading and review are historical context. The applicable interfaces can also be verified directly in the current proof.

A single-edge conditional regression coefficient is
\[
 \frac{\sinh(2J)}{\cosh(2c)+\cosh(2J)}\in[0,\tanh J].
\]
Conditional tree factorization multiplies such coefficients along the unique path. Thus, at every finite real posterior field,
\[
 0\le\beta_{x\mid b}\le G(x,b),\qquad
 \operatorname{Cov}_h(\sigma_x,\sigma_b)
 =\beta_{x\mid b}\operatorname{Var}_h\sigma_b\in[0,G(x,b)].
\]
This directly proves TP7 for mixed fields. No derivative of a covariance-value inequality is used.

For \(b=\operatorname{med}(i,j,k)\), nonmedian labels lie in different components after removing \(b\). A repeated label must itself be \(b\). Under conditioning on \(\sigma_b\), residuals from distinct components are independent and centered, and occurrences at \(b\) are deterministic. Therefore
\[
 \kappa_3(\sigma_i,\sigma_j,\sigma_k)
 =\beta_{i\mid b}\beta_{j\mid b}\beta_{k\mid b}B_3(b).
\]
Differentiation in the deterministic direction \(a\) produces the median term and all three source-position terms in TP8. In particular
\[
 D_am_b=c^a_b(1-m_b^2),\qquad D_aB_3(b)=c^a_bB_4(b),
\]
and \(v^a_{b\mid b}=0\). The latter removes only the source-leg positions that actually occur at the median.

For a source spin \(x\), the exact derivative at \(c=\operatorname{med}(x,i,b)\) is
\[
 D_{\sigma_x}\beta_{i\mid b}
 =-2\alpha_{c\mid b}\beta_{x\mid c}\beta_{i\mid c}\beta_{c\mid b}.
\]
This follows by computing the third cumulant at the two conditioning vertices and using covariance reciprocity. Only a strictly positive finite-field spin variance is canceled. The path product identity then gives
\[
 |v^a_{i\mid b}|
 \le2\sum_xa_x\sqrt{G(x,b)G(x,i)G(i,b)}
 \le2\sqrt{F^a_bF^a_iG(i,b)}
 \le2\sqrt{F_bF_iG(i,b)}.
\]
All three inequalities remain valid if some correlations or source coefficients vanish. Also \(0\le c^a_b\le F^a_b\le F_b\). These are estimates using the majorizing source; they are not a claimed order between posterior fourth cumulants.

At zero field \(B_3=0\), \(B_4=-2\), and the regression slopes are \(G\). For the original source \(w\),
\[
 U^w_{ijk}(0)=-2F_bG(i,b)G(j,b)G(k,b).
\]
Its complete ordered square sum is exactly \(4Z\), as stated in TP10. This includes \(U^w_{bbk}(0)=-2F_bG(b,k)\), \(U^w_{bbb}(0)=-2F_b\), and source coefficients supported at any physical vertex.

## 4. New side-source payment: TP11–TP20

The factor
\[
 B_b^{\rm obs}=\sum_\ell q_\ell G(b,\ell)^2
\]
retains its dependence on the median \(b\). The proof below pays the weighted \(E_B\); it does not claim that the earlier unweighted coarse cost is uniformly payable.

### 4.1 The side sets are exactly the permitted distinguished indices

Fix the ordered pair \((j,k)\) and let \(P=[j,k]\). If \(i\in P\), its median with \(j,k\) is \(i\), so it fails \(i\ne b\). If \(i\notin P\), its unique projection onto \(P\) is its median with \(j,k\), and it differs from that median. Consequently
\[
 \{i:\operatorname{med}(i,j,k)=b,\ i\ne b\}=D_b(P).
\]
The sets \(D_b(P)\), for \(b\in P\), are disjoint and their union is exactly the set of physical vertices outside \(P\). These are topological facts about the physical tree, also when some edge couplings are zero.

Define \(W_b(P)=\sum_{i\in D_b(P)}w_iG(b,i)\). The distinguished index in \(E_B\) appears through
\[
 \sum_{i\in D_b(P)}q_iF_iG(b,i)\le W_b(P).
\]
This is exactly the original adaptation assumption at index \(i\). It is the only point where that occurrence is absorbed into the source weight. No rate or coefficient is divided out.

Expanding \(B_b^{\rm obs}\) and changing finite nonnegative sum order therefore gives TP15:
\[
 E_B\le\sum_{j,k,\ell}q_jq_kq_\ell
 \sum_{b\in[j,k]}F_bW_b(P)
 G(b,j)^2G(b,k)^2G(b,\ell)^2.
\]

### 4.2 Both path identities and both source bounds hold without division

Let \(a_0=\operatorname{med}(\ell,j,k)\), the projection of \(\ell\) onto \(P\). For every \(b\in P\),
\[
 G(b,j)G(b,k)=G(j,k),\qquad
 G(b,\ell)=G(b,a_0)G(a_0,\ell).
\]
The factors multiply along disjoint subpaths. Neither identity requires a positive correlation.

For any source index \(x\), let \(d=\operatorname{med}(a_0,b,x)\). The exact three-arm product identity is
\[
 G(a_0,b)G(b,x)=G(a_0,x)G(b,d)^2\le G(a_0,x).
\]
Multiplication by nonnegative \(w_x\) and summation prove
\[
 G(a_0,b)F_b\le F_{a_0}.
\]
For \(i\in D_b(P)\), the path from \(a_0\) to \(i\) passes through \(b\), so
\[
 \begin{split}
 \sum_{b\in P}G(a_0,b)W_b(P)
 &=\sum_{b\in P}\sum_{i\in D_b(P)}
       w_iG(a_0,b)G(b,i)\\
 &=\sum_{i\notin P}w_iG(a_0,i)
 \le F_{a_0}.
 \end{split}
\]
Every source index off the path occurs once; source weights on the path are omitted only in an upper-bound direction.

Writing \(g_b=G(a_0,b)\), the payment is direct multiplication:
\[
 \begin{split}
 \sum_{b\in P}F_bW_b(P)g_b^2
 &=\sum_{b\in P}(g_bF_b)(g_bW_b(P))\\
 &\le F_{a_0}\sum_{b\in P}g_bW_b(P)
 \le F_{a_0}^2.
 \end{split}
\]
This proves TP19, including \(F_{a_0}=0\). A zero right side forces the nonnegative inner sum to vanish; no limiting argument or cancellation of a zero factor is needed.

### 4.3 The resulting sum is the complete initial \(Z\)

Substitution gives
\[
 \begin{split}
 E_B
 &\le\sum_{j,k,\ell}q_jq_kq_\ell
       F_{a_0}^2G(j,k)^2G(a_0,\ell)^2\\
 &=\sum_{j,k,\ell}q_jq_kq_\ell
       F_{a_0}^2G(a_0,j)^2G(a_0,k)^2G(a_0,\ell)^2
 =Z.
 \end{split}
\]
The ordered relabeling is \((i',j',k')=(\ell,j,k)\). The old distinguished source index \(i\) has already been paid through \(W_b\). There is no residual restriction on the new \(\ell\), no extra choice of a median, and no factor 3 or 6. Each resulting ordered triple has the unique median \(a_0\).

For \(j=k\), the path is \(\{j\}\), its only median candidate is \(b=j\), and
\[
 W_j(\{j\})=\sum_{i\ne j}w_iG(j,i)=F_j-w_j\le F_j.
\]
The payment becomes \(F_jW_j\le F_j^2\). The resulting initial terms are precisely the \((\ell,j,j)\) terms, including \(\ell=j\). If the original \(i=j\) or \(i=k\), that occurrence is a median occurrence and is correctly excluded from this distinguished source-leg sum. Its other potentially nonzero source-position contribution is retained in the corresponding permuted sum.

Thus TP13 is proved under exactly TP2, for all the stated repeated, zero-rate, zero-source, and zero-coupling cases.

## 5. The actual local posterior mean square: TP21–TP22

The unequal-rate finite innovations identity is adopted from the freshly read PM2–PM5 calculation and is rechecked here. TM29–TM31 contains its common-rate specialization; no binary-tree bubble bound is imported into TP.

On the same original finite spin space, set \(H(u)=us+B(u)\). The Brownian bridge
\[
 H(v)-\frac vuH(u)=B(v)-\frac vuB(u)
\]
is independent of \((s,H(u))\), so the endpoint is sufficient for the observed path. The innovations
\[
 W(u)=H(u)-\int_0^uE[s\mid H(v)]\,dv
\]
form a Brownian motion in the observation filtration. The true normalized finite likelihood yields
\[
 dE[F\mid H(u)]=\operatorname{Cov}(F,s\mid H(u))\cdot dW(u)
\]
for each bounded physical observable. For \(F=\sigma_b\), this is TP21 with coefficient \(\sqrt{q_\ell}\) in coordinate \(\ell\).

All rates and the state space are finite, so the integrals are square integrable on each finite interval. Zero prior field gives \(m_b(0)=0\). Itô isometry and TP7 yield
\[
 \begin{split}
 E m_b(u)^2
 &=\int_0^u E\sum_\ell q_\ell
    \operatorname{Cov}(\sigma_b,\sigma_\ell\mid H(v))^2\,dv\\
 &\le u\sum_\ell q_\ell G(b,\ell)^2
 =uB_b^{\rm obs}.
 \end{split}
\]
This includes \(\ell=b\). It does not discard a trace or use any spectral assumption. The bound can exceed 1 for some finite strengths and remains a valid upper bound. Its exact local \(b\)-dependence is available for the deterministic payment just established.

## 6. Minkowski constant, subordinate sources, and degenerate tensors: TP23–TP25

Work in \(L^2(\Omega;\ell^2)\) under the actual output law and include \(\sqrt{q_iq_jq_k}\) in each ordered tensor coordinate. The four summands in TP8 are the central vector \(R^0\) and the three source-position vectors. They need not be orthogonal.

The pointwise bounds \(|B_4|\le2\), \(c^a_b\le F_b\), and \(\beta\le G\) give
\[
 \|R^0\|_2^2\le4Z,\qquad \|R^0\|_2\le2\sqrt Z.
\]
For the first source position, \(|B_3|\le2|m_b|\) and
\(|v^a_{i\mid b}|\le2\sqrt{F_bF_iG(b,i)}\) give
\[
 \begin{split}
 \|R^1\|_2^2
 &\le16\sum_{i,j,k:\ i\ne b}q_iq_jq_k
      E m_b(u)^2F_bF_iG(b,i)G(b,j)^2G(b,k)^2\\
 &\le16uE_B\le16uZ.
 \end{split}
\]
All other field-dependent coefficients were already bounded pointwise before the expectation. No product of correlated posterior quantities is factored.

The other source positions satisfy the same bound by permutation of the complete ordered sums. Unequal rates stay attached to their physical labels; permutation of dummy indices does not assume that the rates are equal. Minkowski therefore gives
\[
 \begin{split}
 \sqrt{E\mathcal T_q(h(Y(u));a)}
 &\le2\sqrt Z+3\cdot4\sqrt{uZ}\\
 &=2(1+6\sqrt u)\sqrt Z\\
 &=(1+6\sqrt u)\sqrt{\mathcal T_q(0;w)}.
 \end{split}
\]
Squaring proves TP5, and division by the single positive \(6V_w\) proves TP6. There is no extra factor from a four-term Cauchy–Schwarz estimate.

The estimate uses \(F=Gw\) and the original adapted pair \((w,q)\) throughout. It is uniform over every deterministic \(0\le a\le w\), with no new source denominator and no adaptation condition imposed on \(a\). A source chosen from the realized data is outside the stated theorem; the later effective sources are deterministic and hence meet this requirement.

If \(Z=0\), both the central and all source-position norms vanish directly, proving a zero actual tensor in \(L^2\). If \(w=0\), then \(a=0\) and TP5 is immediate even with arbitrary finite rates. If all rates vanish, every weighted tensor is zero. A single physical vertex is also included: all three source derivatives at its median vanish. At \(u=0\), the source terms vanish and the factor is one; for \(a=w\), the actual normalized budget is exactly \(J_3\).

## 7. Observation restriction and deterministic PM calibration: TP26–TP27

Restricting to an arbitrary observation set \(I\) is equivalent to setting the rates outside \(I\) to zero. The full tree and full \(w\) remain unchanged, and the adaptation inequality persists. The initial tensor and \(J_{3,I}\) use the restricted rate vector and the original \(V_w\). No free law on the observed subgraph is substituted.

For the response conversion, assume \(V_w>0\), \(\rho=\|A\|_{\rm op}\le1\), and \(0<T<1\), exactly as required by the normalized definitions and TP26. The cross covariance satisfies
\[
 (Af)_i
 =\sqrt{q_i}\sum_{j\in I}G(i,j)q_jF_j
 \le\sqrt{q_i}\sum_{j\in I}G(i,j)w_j
 \le\sqrt{q_i}F_i=f_i.
\]
All entries of \(A\) and \(f\) are nonnegative. Since \(T\|A\|<1\),
\[
 b_{T,I}=\sum_{k\ge0}T^{2k}A^{2k}(f-TAf)\ge0
\]
is the convergent grouped Neumann series for \((I+TA)^{-1}f\). The resolvent equation then gives
\(f-b_{T,I}=TAb_{T,I}\ge0\), so \(0\le b_{T,I}\le f\).
This covers zero entries of \(f\) without division.

At an observed vertex, the effective coefficient is
\[
 a_{T,u,i}=w_i-(T-u)\sqrt{q_i}(b_{T,I})_i.
\]
For \(0\le u\le T\),
\[
 0\le\sqrt{q_i}(b_{T,I})_i\le q_iF_i\le w_i,
\]
and consequently
\[
 (1-T+u)w_i\le a_{T,u,i}\le w_i.
\]
At unobserved vertices the coefficient is \(w_i\). Thus each effective source is a deterministic subordinate source eligible for TP5 with the original rates and source normalization.

The effective coefficients can vary with \(T,u,I\); they do not depend on the observed data. Each posterior still comes from the original experiment. TP27 follows for every such fixed \(T,u,I\), without asserting adaptation or a new normalized variance for the effective source.

## 8. Integrated payment and PM response constant: TP28–TP29

Expand the relative tensor constant:
\[
 (1+6\sqrt u)^2=1+12\sqrt u+36u.
\]
For \(T>0\), integration against the normalized time weight \(3u^2/T^3\) gives
\[
 \begin{split}
 \frac3{T^3}\int_0^T u^2(1+6\sqrt u)^2\,du
 &=1+\frac{72}{7}\sqrt T+27T.
 \end{split}
\]
Specifically, the three contributions are
\(3T^{-3}(T^3/3)\),
\(36T^{-3}(2T^{7/2}/7)\), and
\(108T^{-3}(T^4/4)\).
This proves TP28 with the original \(J_{3,I}\). There is no additional factor 3. All sources remain bounded by the one finite \(w\), so the time-dependent conditional cumulants are measurable and integrable on the fixed finite interval.

I freshly read the finite PM source through PM17, including its martingale, centered-error estimate, and integration. Its exact finite conversion is
\[
 N_I(T)\le3V_w\int_0^T
 e^{\rho^2(T^2-u^2)/2}
 \frac{u^2}{(1-u\rho)^2}
 \mathcal Q_4^{\rm eff}(T,u;I)\,du.
\]
For \(\rho\le1\), \(0\le u\le T<1\), the two scalar bounds
\[
 e^{\rho^2(T^2-u^2)/2}\le e^{T^2/2},
 \qquad (1-u\rho)^{-2}\le(1-T)^{-2}
\]
give
\[
 \frac{N_I(T)}{T^3V_w}
 \le\frac{e^{T^2/2}}{(1-T)^2}
       \overline{\mathcal Q}_4(T;I).
\]
Substitution of TP28 proves TP29 with precisely the displayed constant.

For applicability of PM on the present tree, TP7 gives the entrywise observed covariance bound \(0\le C_h\le A\). Both are positive semidefinite, and for every real vector \(z\),
\[
 z^{\mathsf T}C_hz\le |z|^{\mathsf T}A|z|
 \le\rho|z|^2.
\]
Thus the posterior covariance operator has norm at most \(\rho\), without claiming the stronger Loewner comparison \(C_h\preceq A\). The finite innovations and this bound are exactly the inputs required for the PM mean-error calculation and actual-output curvature.

In the PM proof the whole vector mean error is paid using
\(|E d_{T,u}|^2\le u\rho^2E R_{T,u}^2\), and the centered error uses the even-covariance Poincare factor \(1/2\). With the \(1/(6V_w)\) budget normalization this produces \(3V_w\), as above. Neither a missing trace nor a missing mean-error term is hidden in TP29.

## 9. Fixed-source parity conversion: TP30

The actual density at strength \(t\) is an even finite Gaussian mixture. Its potential satisfies
\[
 \nabla^2(-\log p_t)=I-tC_{h(y)}
 \succeq(1-t\rho)I,
 \qquad \nabla^2(-\log p_t)\preceq I.
\]
For \(0<t<1\) and \(\rho\le1\), the curvature is positive. The signal and the fixed original source are bounded in this finite model, all required derivatives are smooth and bounded, and the density has Gaussian tails. These are the finite hypotheses of the freshly reread PP argument.

The original posterior mean \(M_t(y)=E[X_w\mid Y(t)=y]\) is odd. Its optimal linear projection is the same projection defining \(N_I(t)\). In particular \(N_I(t)\) is the squared \(L^2(p_t)\) residual for the unchanged source \(w\), not for the intermediate effective source.

The accepted PP inequality is
\[
 E|M-\ell|^2\le\frac1{6\gamma^3}
 E\sum_{i,j,k}|\partial_{ijk}M|^2.
\]
Its proof uses the Poisson solution of the residual. Linear orthogonality centers the derivatives of that Poisson solution through
\(E\partial_i(-\mathcal L)^{-1}(M-\ell)=E[(M-\ell)y_i]=0\);
it does not assert that the residual itself has zero average gradient. The even-function factor \(1/(2\gamma)\), the odd-residual estimate, and the final ordinary Poincare step together produce \(1/(6\gamma^3)\). The freshly read proof includes its weak-derivative and operator-core passage.

Finite partition-function differentiation gives, with all ordered repetitions,
\[
 \partial_{ijk}M_t
 =t^{3/2}\kappa_4(X_w,s_i,s_j,s_k\mid Y(t)).
\]
Taking \(\gamma=1-t\rho\) therefore yields
\[
 \frac{N_I(t)}{t^3V_w}
 \le\frac{\mathcal Q_4(w;t\mid w,q_I)}{(1-t\rho)^3}
 \le\frac{\mathcal Q_4(w;t\mid w,q_I)}{(1-t)^3}.
\]
The factor 6 cancels exactly against the budget normalization. Applying TP6 for \(a=w\) proves TP30.

If \(\rho=0\), the diagonal identity \(A_{ii}=q_i\) forces all observed rates to vanish. The response and tensor are then zero directly; no application of a statement requiring \(0<t\rho<1\) is necessary. An empty observation set has the same interpretation. The normalized displays require \(V_w>0\); the zero-source case belongs to the unnormalized zero statement and is never interpreted as a quotient \(0/0\).

## 10. Relationship to TM and the original problem

The new finite-tree theorem and the earlier coarse obstruction are compatible. TM's \(E_{\rm geom}\) omits the local observed squared-correlation factor. TP pays \(E_B\) while that factor is still attached to its median. The proof never reverses TM's deterministic upper bound or extracts a lower bound on an actual posterior tensor from the coarse divergence.

The TM binary-tree family satisfies TP2 and is therefore covered. Its earlier bound is numerically weaker at every \(u\ge0\), since
\[
 (4+120000u)-(1+6\sqrt u)^2
 =3(1-2\sqrt u)^2+119952u\ge0.
\]
The new theorem extends the scope to all finite tree depths and degrees, all finite nonnegative couplings, unequal adapted rates, and all observation subsets. It remains an actual-output averaged assertion, not a pointwise assertion at every deterministic field.

No infinite-tree limit, infinite-volume spin limit, or observation-exhaustion interchange appears in TP1–TP30. The whole finite tree remains the spin law when observations are restricted. The new tensor theorem uses only TP2, while the stated response estimates also retain \(\rho\le1\) and \(0<T,t<1\).

The unique paths, exact initial median tensor, and disjoint off-path sets are essential tree inputs. They do not transfer automatically to the cubic lattice or a graph with cycles. The original critical three-dimensional Gaussian-source PF18/PM22, original-lattice response upper bound, and non-Gaussian conformal full scaling-limit problem remain OPEN. The separately mentioned CM work is not used as a premise here and was not read or newly certified in this review.

## 11. Actual source reading and version boundaries

The accompanying source ledger records exact identities and reading ranges. The direct mathematical inputs are the exact frozen TM and PM/PP bodies below, not an attribution of correctness to a research-unit name.

| Source | Actual fresh reading in this TP task | Adopted role |
|---|---|---|
| TP author main | LF 1–205 and 206–398, complete and untruncated | TP1–TP30 and all accompanying arguments. |
| TP freeze JSON | LF 1–64, complete | Exact main and publication mapping. |
| Repository AGENTS.md | LF 1–31, complete | Research/execution instructions; no AGENTS2.md reading. |
| TM main | LF 1–157 and 338–410, complete within those ranges | Tree identities and source legs; finite actual observation interface; precise comparison to the earlier family budget. |
| PM/PP main | LF 1–119, 121–328, and 661–807, complete within those ranges | Finite innovations, PM calibration and integral conversion, full PP proof and finite fixed-source conversion. |
| Current canonical own PM file | Metadata only; byte identity equals the read frozen PM body | Local copy identity check, not a fresh remote commit authentication. |
| Prior TM review and source ledger | Metadata only | Preservation and historical complete review context; not proof of the new TP payment. |
| TP local audit | Main LF 1–241 and complete freeze | Independent local TP11–TP20 path check; no TP5 or posterior/conversion verdict. |

The PM range 661–807 was read in outputs LF 670–807 and 661–677, whose union covers the stated range. No truncated navigation or text output is being treated as a complete source read. The omitted LF 120 is a gap in the fresh read record; the historical full PM reading is separately recorded.

The exact TM main is 22,854 bytes / 428 LF, SHA-256 143c988286a642c8d454f24c75d673be57c6402640a6401040b3e29487aa7ef1, git blob 292dd4012954e84d5bb04785d2f54eb96654ec62. I completely read and independently reviewed that same body in the immediately preceding TM task. That historical full reading is not relabeled a fresh full-body read here.

The exact PM/PP body is 44,596 bytes / 857 LF, SHA-256 bd585083bc056f8cf1f26aab30feb04fe9c83711c05c093bf406fe323693e84e, git blob ac18ce1658750fbb4e1071f61c1de743b9381451. The read scratch body and current local canonical work/posterior-martingale-budget.md have this same identity. The author identifies publication commit eeeeef26595647ea2fd6322d13f3ef4658443740; this review verifies the actual local content identity and does not claim a fresh remote commit/tree authentication.

The source PM file still contains its historical pre-review author status and original-lattice open criteria. Those historical sentences do not replace the current source content or the fresh applicability checks above. The prior complete PM mathematical review remains historical context. Freshly read PM text concerning later infinite-volume passages or PP6 is not adopted to establish any limit interchange; the current conversions are finite.

No new primary-paper reading, peer theorem, literature-wide priority claim, or CM/PFT proof ancestry is introduced. The finite tree covariance comparison is proved directly; the finite Bayes and parity interfaces are read in their exact own-source bodies. External papers named inside PM provide historical attribution only in this review. All research units have equal standing as mathematical sources.

## 12. Execution and disposition

All mathematical work in this review was analytic. No mathematical program, enumeration, simulation, numerical experiment, symbolic checker, quadrature, or old-helper replay was run. Python invocations used uv run and only handled source/content identities, review records, and text metadata.

Only the two authorized scratch review and source-identity files were written. The author main/freeze, the already frozen TM review, old author bodies, repository, remote, and peer units were not modified. The auxiliary checker wrote no file. The main, freeze, and current review are bound by the accompanying ledger without a self-referential hash cycle.

The canonical main-link target is tree-path-source-payment.md. This review applies to the exact main identity in Section 1 and may be adopted by exact copy; it does not silently cover a different revision.

**Final disposition: PASS for the complete stated TP theorem, subordinate-source extension, cumulative payment, and restricted response conversions. No required correction. The original three-dimensional scaling-limit target remains OPEN.**
