# Nonparticipant review of weak BSC allocation observations

Unit: Ising 3.3.6. Reviewer: endpoint-bridge contributor. Developers: query-bridge contributor and research coordinator. Verdict: **PASS** for the complete [weak-allocation-observation.md](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/weak-allocation-observation.md), (WA0)–(WA23), including (WA22a), its conditional status, and the actual critical fixed-window and fixed summable-source passages. No mathematical revision is requested.

Reviewed mathematical freeze SHA-256: 54fa861c3016127938994290d2df9eca562a82c9d55be41b1214de499994014f. The reviewer did not participate in the BSC seed, coefficients, normalization or all-order development. The earlier literature intake was source verification only. The Gaussian manuscript was reviewed separately before this one; its results are not used as unreviewed premises here. No numerical computation is required for the BSC proof.

Final canonical manuscript SHA-256: d27a602da016070fe8414283a95c9c40f8457511d0161a824dff1a059927cd9e. The only post-review changes are provenance and review metadata; the reviewed mathematics is unchanged. Final handoff-note SHA-256: 29cd0c75e438b9bdf6b997e0b2481c133690cfa68dafee2172ade12bfcbb251a.

The statement (WA0) is an explicitly unproved proposed estimate. The verdict accepts the exact formulas, proved bounds and recorded gap; it does **not** certify that proposed estimate.

## 1. Actual measure, source and FKG structure

The source inputs are the mean-one densities \(f,g\), their opposite allocation monotonicities and \(1-E(fg)=\delta\) in the independently reviewed [query-bridge.md](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/query-bridge.md), canonical SHA-256 a9f3af045f852f2c87d4365bc8604020bc201e51a20cce74cce7cc3c7be43bca. The BSC experiment acts on these actual allocation variables and retains the original nonnegative source weights and variance \(C\).

For each latent \(q\), integrating the factor
\[
L_t(q,\xi)=\prod_i(1+\sqrt t\,u_i\xi_iq_i)
\]
against the uniform product output law gives one. Thus \(L_t\mu\otimes\nu\) is normalized, its output law is \(Z_t\nu\), and the actual source posteriors have numerator \(E_\mu(fL_t)\), respectively \(E_\mu(gL_t)\), divided by this same \(Z_t\). Both posterior source means remain one under that output law. The algebra \(f_tg_t=m_t^2-d_t^2\) proves (WA4) with precisely its variance subtraction.

For \(\alpha_i=\sqrt t\,u_i<1\),
\[
1+\alpha_i\xi_iq_i
=\sqrt{1-\alpha_i^2}\,
\exp\{\operatorname{arctanh}(\alpha_i)\xi_iq_i\}.
\]
This verifies (WA5), including its constant factor. At fixed output it is a finite linear-field allocation tilt, preserving the lattice condition. With output bits appended as variables, each new pair coupling is nonnegative; the joint law is log-supermodular, and so is its output marginal. The posterior of increasing \(f\) is increasing in the observed bits, and that of decreasing \(g\) is decreasing. Their output covariance is therefore nonpositive, proving \(\mathcal D_I(t)\ge0\).

The upper bound follows separately from posterior FKG:
\[
\delta-\mathcal D_I(t)=-E\operatorname{Cov}(f,g\mid\xi)\ge0.
\]
These prove both directions in (WA6) without using independent uniform signs as the actual output law.

## 2. Exact insertion of one coordinate and the derivative

Fix all outputs other than \(\xi_i\), writing \(\alpha=\sqrt{r_i}\), \(x=E(q_i\mid\xi_{-i})\), and using the manuscript's \(a,b,A_i,B_i\). Bayes gives
\[
f_y=a+\frac{\alpha y A_i}{1+\alpha yx},\qquad
g_y=b-\frac{\alpha y B_i}{1+\alpha yx},\qquad
P(\xi_i=y\mid\xi_{-i})=\frac{1+\alpha yx}{2}.
\]
Under the two branch probabilities, the terms linear in \(\alpha y/(1+\alpha yx)\) cancel. The product term averages to
\[
-\frac{r_iA_iB_i}{2}
\left(\frac1{1+\alpha x}+\frac1{1-\alpha x}\right)
=-\frac{r_iA_iB_i}{1-r_ix^2}.
\]
This verifies (WA7), with \(A_i,B_i\ge0\) by the posterior allocation FKG property.

Marginalizing the \(i\)-th channel gives one for every \(q\). Hence the entire \(\xi_{-i}\) law and every conditional quantity on this right side are independent of \(r_i\). Differentiating \(r_i/(1-r_ix^2)\) therefore produces exactly \(1/(1-r_ix^2)^2\), proving the partial derivative in (WA8). The common-strength derivative is the chain rule \(\sum_i u_i^2\partial_{r_i}\). It does not incorrectly hold all other posterior quantities fixed while differentiating along the common-strength path.

Every denominator is positive because \(r_i<1\) and \(|x|\le1\). These identities remain valid at \(r_i=0\) by continuity and at zero source response. They provide monotonicity, but no lower estimate replacing a random-field posterior covariance by its initial value.

## 3. Source moments and the full second-order expansion

Replica interchange gives \(m=E(X^2\mid q)/C\) and \(d=E(XY\mid q)/C\). Independence of the original replicas then yields, for each finite subset \(S\),
\[
E q_S=G_S^2,\qquad
E(mq_S)=\frac{G_SE(X^2\sigma_S)}C,\qquad
E(dq_S)=\frac{E(X\sigma_S)^2}C.
\]
This independently verifies (WA11). Global spin flip makes the first two expressions zero for odd \(S\), and the last zero for even \(S\). For a single label, \(E(fq_i)=s_i\), \(E(gq_i)=-s_i\). For two labels, the even coefficient is exactly \(\ell_{ij}\).

Summing the repeated-label Lebowitz inequality with nonnegative source weights gives
\[
0\le\operatorname{Cov}(X^2,\sigma_i\sigma_j)
\le2b_ib_j.
\]
Multiplication by \(G_{ij}/C\) proves \(0\le\ell_{ij}\le2\sqrt{c_{ij}s_is_j}\). No random posterior field is present in this zero-field input.

Use the abbreviations
\[
O_t=t^{1/2}A_1+t^{3/2}A_3+O(t^{5/2}),\quad
E_t=tE_2+O(t^2),\quad Z_t=1+tZ_2+O(t^2).
\]
Then the actual-measure identity (WA12) expands under \(\nu\) as
\[
\mathcal D_I(t)
=tE_\nu A_1^2+
t^2E_\nu[2A_1A_3-E_2^2-A_1^2Z_2]+O_I(t^3).
\]
Walsh orthogonality gives \(E_\nu(A_1A_3)=0\). The other terms are
\[
\begin{aligned}
E_\nu A_1^2&=\sum_i u_i^2s_i^2=A,\\
E_\nu E_2^2&=\sum_{i<j}u_i^2u_j^2\ell_{ij}^2=L,\\
E_\nu(A_1^2Z_2)&=
2\sum_{i<j}u_i^2u_j^2c_{ij}s_is_j.
\end{aligned}
\]
This verifies the coefficient \(B\) in (WA13), including the negative correction from the inverse output density. Expanding only the numerator would miss that term.

For \(v_i=u_is_i\),
\[
v^TKv-\sum_i u_i^4s_i^2
=2\sum_{i<j}u_i^2u_j^2c_{ij}s_is_j.
\]
The two-bit coefficient bound gives \(L\le2(v^TKv-\sum_i u_i^4s_i^2)\), and consequently \(B\le3(v^TKv-\sum_i u_i^4s_i^2)\). The operator condition \(K\preceq I\) gives respectively \(L\le2A\) and \(B\le3A\). This proves (WA14)–(WA15), retaining the diagonal subtraction.

The remainder depends on the fixed finite experiment. None of these computations yields a uniform bound on that remainder when the graph, source or window changes.

## 4. The nonperturbative odd projection is BSC-specific

The actual output bits have zero means, unit diagonal variances and off-diagonal covariance \(tu_iu_jc_{ij}\). Therefore their covariance is
\[
\Sigma_t=I+t(K-D_u^2),
\]
not the Gaussian covariance \(I+tK\). Since \(K\succeq0\), \(D_u^2\preceq I\), and \(K\preceq I\), the stated bounds
\((1-t)I\preceq\Sigma_t\preceq(1+t)I\) follow. It is invertible for \(t<1\).

The tower identity gives
\[
E(d_t\xi_i)=E(d\xi_i)=\sqrt t\,u_is_i.
\]
Orthogonal projection of \(d_t\) onto the linear span of the centered outputs yields
\[
Ed_t^2\ge t\,v^T\Sigma_t^{-1}v\ge \frac{tA}{1+t}.
\]
This proves (WA17) at every allowed strength, including the limit \(t=0\). Expanding the matrix inverse gives second coefficient
\(-v^T(K-D_u^2)v=-2\sum_{i<j}u_i^2u_j^2c_{ij}s_is_j\), agreeing with the independently reconstructed odd-energy expansion. Higher odd components need not be discarded to claim equality.

Combining this exact lower bound with the hypothetical (WA0) gives (WA18) as a conditional implication only. The manuscript correctly distinguishes the unproved scalar \(K_{\rm ev}\) from the proved normalization matrix \(K\).

## 5. Source-adapted normalization and all zero cases

Since \(c\) is a symmetric nonnegative covariance matrix with diagonal one, its operator norm is bounded by the maximum row sum \(B_I\ge1\). Thus the uniform choice \(u_i^2=1/B_I\) satisfies both \(u_i\le1\) and the operator constraint.

For the proposed adapted choice, restrict to \(s_i>0\). Then \((cs)_i\ge s_i>0\). With
\[
u_i=\sqrt{\frac{s_i}{(cs)_i}},\qquad
z_i=\sqrt{s_i(cs)_i},
\]
one has \(u_iz_i=s_i\) and
\[
(D_ucD_uz)_i=u_i(cs)_i=z_i.
\]
The conjugated nonnegative matrix has all row sums one; its spectral radius is exactly one even without irreducibility. Symmetry and positive semidefiniteness of \(D_ucD_u\) therefore give operator norm one. Setting zero strengths on zero-\(s_i\) vertices adds zero rows and columns and does not invalidate the argument.

Cauchy–Schwarz applied to
\(\sqrt{s_i^3/(cs)_i}\) and \(\sqrt{s_i(cs)_i}\) gives
\[
\left(\sum_i s_i^2\right)^2
\le A_{\rm ad}\,s^Tcs.
\]
The row-sum bound \(s^Tcs\le B_I\sum_i s_i^2\) proves both inequalities in (WA20). The all-zero source-response case is correctly removed before dividing. No optimality claim is made.

## 6. Independent all-order current-pairing reconstruction

For an even list of spin labels with first label \(x\), the first-root pairing inequality is
\[
\left\langle \sigma_x\prod_{a\in L}\sigma_a\right\rangle
\le\sum_{a\in L}G(x,a)
\left\langle\prod_{b\in L\setminus\{a\}}\sigma_b\right\rangle.
\]
For distinct parity-source labels, switching represents each product on the right as the full correlation times the probability that the first source is connected to the selected partner under the full-source-plus-vacuum union. The first source's component contains another source, so the sum of those indicators is at least one. If the full correlation is zero, the inequality is immediate without defining a conditional current in a zero-mass sector.

Repeated formal labels do not invalidate the inequality. A partner coinciding with the first label gives \(G(x,x)=1\) and the full correlation itself after parity cancellation, making that instance immediate. Other repetitions can be cancelled in parity, leaving a subcollection of nonnegative partner terms; the formal-label sum only adds terms. This verifies the manuscript's stated repeated-label convention.

Apply the inequality to the list \(x,y,S\), taking \(x\) first:
\[
\langle\sigma_x\sigma_y\sigma_S\rangle
\le G(x,y)G_S+
\sum_{i\in S}G(x,i)\langle\sigma_y\sigma_{S\setminus\{i\}}\rangle.
\]
Now apply it to \(y\) in every remaining correlation. Subtracting the first product and summing \(w_xw_y\) gives
\[
\operatorname{Cov}(X^2,\sigma_S)
\le\sum_{\substack{i,j\in S\\i\ne j}}
b_i b_jG_{S\setminus\{i,j\}}
=2\sum_{i<j\in S}b_i b_jG_{S\setminus\{i,j\}}.
\]
GKS gives the lower bound zero. This proves (WA21), and multiplying by \(G_S/C\) gives (WA22).

For odd \(S\), applying the same recursion once to the source label gives
\[
0\le\langle X\sigma_S\rangle
\le\sum_{i\in S}b_iG_{S\setminus\{i\}}.
\]
Squaring and dividing by \(C\) gives (WA22a) with no missing factor two. These are zero-field coefficient bounds. Neither derivation applies the recursion after introducing arbitrary signed allocation fields.

## 7. Denominator, actual critical state and remaining scope

For every latent configuration,
\[
L_t(q,\xi)L_t(-q,\xi)=\prod_i(1-tu_i^2).
\]
Global allocation flip invariance and arithmetic–geometric mean give exactly (WA23). At fixed \(I\), it is positive and suffices for analytic expansion in the common strength after parity cancellation. Its logarithm involves a sum over the window; the operator bound on \(K\) controls its largest eigenvalue, not a uniform trace. Thus this denominator estimate is not a uniform even-information theorem.

For finite source support and a fixed observation set, all coefficients in (WA11) are ordinary local original-spin moments. Their finite likelihood polynomials and positive denominators pass through the prescribed outer free-box limit, identifying the actual critical output and actual original source posteriors. The complete-allocation source identity remains the already proved input. Posterior FKG at criticality uses finite linear tilts and the bounded monotone induced-domain approximations; it does not exchange a new infinite conditional law with a thermodynamic limit.

For fixed nonnegative summable \(w\), common-background spin sums and their second/fourth moments converge uniformly, while a fixed positive diagonal part keeps \(C\) away from zero. At fixed \(I\), all finitely many source coefficients and posterior numerators converge, and the channel denominator does not depend on the source. This passes every displayed fixed-window formula. No uniform remainder over an expanding physical scale or window is thereby proved.

The Gaussian and BSC manuscripts share classical noisy-observation and linear odd-projection mechanisms, and the same original even-mode obstruction. Their conditional laws and covariance matrices differ, and neither is a proof input for the other here. The coordinator's and query contributor's independent coefficient reconstructions are development agreement, not substitutes for this nonparticipant review.

The exact posterior response, coefficient bounds, all-strength odd lower bound, adapted normalization and all-order hierarchy pass. The uniform estimate (WA0), and therefore a positive scale-independent lower bound for the original critical deficit, remain unproved in the reviewed manuscript.
