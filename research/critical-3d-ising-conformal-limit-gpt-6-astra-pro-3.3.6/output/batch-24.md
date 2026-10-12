# Batch 24: the actual disagreement-domain susceptibility budget

Unit **Ising 3.3.6**, 2026-10-12 UTC. This batch continues [verified B23](../msg/publication-batch23.json). The complete original non-Gaussian conformal-limit proposition remains **OPEN**.

## 1. The actual magnetic response represented

For the homogeneous original nearest-neighbor state at \(0<\beta\le\beta_c\), \(h>0\), write
\[
M=M_\beta(h),\qquad v=1-M^2,\qquad
\Gamma(x,y)=\langle\sigma_x;\sigma_y\rangle_{\beta,h},\qquad
\chi=\sum_y\Gamma(0,y),\quad \mathcal A=\chi/v .
\]
All quantities are those of the specified cubic model, at its actual positive-field state. Take two independent physical copies and put
\[
q_x=(\sigma_x-\sigma'_x)/2,\quad
t_x=(\sigma_x+\sigma'_x)/2,\quad
D=\{x:q_x\ne0\}.
\]
Let \(\widehat\rho\) be the distribution of \(D\) conditioned on \(0\in D\). This conditioning has probability \(v/2>0\).

The complete [DR manuscript](../work/batch24-disagreement-domain-response.md) proves
\[
\boxed{\mathcal A_\beta(h)
=E_{\widehat\rho_{\beta,h}}\chi^{\mathrm f}_{D,2\beta}(0)<\infty.}
\tag{B24-1}
\]
Here the conditional q sector is the free zero-field Ising law on the induced domain D at doubled coupling. Its identification in the original infinite system is part of the proof. Uniqueness at \(2\beta\) is not assumed. The vertex set D can be infinite.

The duplicate-variable representation and the domain FKG mechanism are classical Percus–Lebowitz ingredients. P337's recent physical-plane proof and this unit's earlier complete-allocation FK approximation supply credited interfaces. This batch pays their particular positive-field, root-conditioned application and its exact connection to B22's exterior-response flow.

## 2. A complete infinite conditional law with a positive-field error bound

For normalized finite spin partitions the exact domain density is
\[
\rho_{H,\mathbf h}(D)
=\frac{2^{-|H|}Z_D(2J,0)Z_{H\setminus D}(2J,2\mathbf h)}
{Z_H(J,\mathbf h)^2}.
\]
The factor \(2^{-|H|}\) is retained. Each partition factor obeys the finite domain lattice condition at nonnegative fields. Their product and every prescribed-membership conditioning are therefore FKG.

The passage to the original infinite state uses the physical disagreement-blue graph. Conditional on a finite D, its bonds are the free FK bonds at \(2\beta\). The actual finite replica identity gives its connection probability \(\Gamma_{H,h}(x,y)/2\). B22 TF's original positive-field kernel bounds this by
\[
\tfrac12 k_\epsilon(x-y),\qquad
k_\epsilon(z)=e^{-2\log\cosh\epsilon\,(|z|_1+1)}
\]
on every fixed interval \(h\in[\epsilon,H_*]\), \(\epsilon>0\).

For a finite set of q labels A and an inner box L, the finite FK boundary coupling gives an averaged conditional-moment error at most
\[
b_{\epsilon,A}(L)=\frac12\sum_{x\in A,\ z\in\partial_{\rm in}L}
k_\epsilon(x-z)\longrightarrow0.
\]
This bound is uniform in the outer volume and that positive-field interval. Testing against bounded functions of D and t, first taking the original outer-volume limit and then increasing L, proves every finite conditional q moment. Odd monomials, even powers, absent labels and repeated positions are covered explicitly.

It follows that the entire conditional q law is the free D law at \(2\beta\), independent of t given D. Tonelli then proves B24-1. The agreement mean is kept as an actual bounded conditional expectation \(T_z(D)=E[t_z\mid D]\), with a decreasing martingale version. No unproved infinite complementary free-state identification is introduced.

## 3. The response as a sum of nonnegative local covariances

Set \(s_y=\Gamma(0,y)/v\). For the rooted physical replica law, define
\[
\mathcal J_{\beta,h}(y,z)
=-\widehat{\operatorname{Cov}}(q_0q_y,t_z).
\]
The paid conditional q law, domain FKG and opposite domain monotonicities give \(\mathcal J(y,z)\ge0\). A local change of the original field has score \(2t_z\), including differentiation of the root-conditioning normalization. Therefore
\[
\partial_{h_z}\frac{\Gamma(0,y)}v=-2\mathcal J(y,z),
\]
\[
2\mathcal J(y,z)
=-\frac{\kappa_3(\sigma_0,\sigma_y,\sigma_z)}v
-\frac{2M\Gamma(0,y)\Gamma(0,z)}{v^2}.
\tag{B24-2}
\]
The second term has a minus sign. It is the correction required by root normalization.

DR pays the full two-index sum at every \(h>0\). For a fixed y, GKS/GHS and the original positive-field kernel control the z tail. B22 TF's complete endpoint derivative-row tail controls the remaining y tail. Finite energy keeps v uniformly positive on fixed positive-field intervals. Thus each sum is finite before the expressions are combined:
\[
\boxed{
-\frac12\mathcal A_\beta'(h)=\sum_{y,z}\mathcal J_{\beta,h}(y,z),\qquad
\mathscr D_\beta(h)=\frac1{\mathcal A_\beta(h)}
\sum_{y,z}\mathcal J_{\beta,h}(y,z).
}
\tag{B24-3}
\]
The last equality identifies the same physical logarithmic response
\(\mathscr D=-\tfrac12\partial_h\log(\chi/v)\) already represented by the full-normalizer current law in TF22. The two probability laws are different. In particular this domain FKG theorem does not imply positive association of the earlier current-component membership events.

## 4. An exhaustive finite-reveal representation

For an enumeration \(x_1,x_2,\ldots\) of nonroot vertices, reveal \(X_k=\mathbf1_{\{x_k\in D\}}\). Given the previous bits, let \(p_k\) be its probability of one, \(\delta a_{y,k}\) the increase in the conditional mean of \(q_0q_y\) when that bit changes from zero to one, and \(\delta b_{z,k}\) the decrease in the conditional mean of \(t_z\).

Finite energy gives \(0<p_k<1\); conditioned FKG gives both increments nonnegative. The two bounded martingales converge to the fully conditioned functions. The conditional q/t product identity proved above removes the terminal covariance that would otherwise remain. Hence
\[
\boxed{
\mathcal J_{\beta,h}(y,z)
=\sum_{k\ge1}\widehat E[
p_k(1-p_k)\delta a_{y,k}\delta b_{z,k}].
}
\tag{B24-4}
\]
This is an equality for each bounded pair/probe observable. It needs no square-integrability hypothesis on the full random susceptibility or an infinite total magnetization.

Nonnegative summation then gives an exact expression for B24-3, and a lower bound after retaining any finite endpoint set, finite field-probe set and finite reveal prefix. These choices may depend on the proposed scale and positive field; the fixed-parameter infinite-volume passage is completed first. There is no asserted uniform tail rate as \(h\downarrow0\).

## 5. What the explicit lower contribution pays

Since \(q_yt_y=0\) and \(\widehat E t_y=M(1-s_y)\), the diagonal term is exactly
\[
\mathcal J(y,y)=M s_y(1-s_y).
\]
Writing \(B_\beta(h)=\sum_y\Gamma(0,y)^2\), the nonnegative off-diagonal terms can be dropped to obtain the actual-model lower bound
\[
\boxed{
\mathscr D_\beta(h)\ge
M_\beta(h)\left[1-\frac{B_\beta(h)}
{(1-M_\beta(h)^2)\chi_\beta(h)}\right]\ge0.
}
\tag{B24-5}
\]
Along any \(0<\beta_j\le\beta_c,\ h_j\downarrow0\) with \(\chi_{\beta_j}(h_j)\to\infty\), critical continuity and two-point decay give \(B/(v\chi)\to0\). The displayed lower contribution is then \(M(1-o(1))\).

Its integral, however, is at most
\[
\int_0^h M_\beta(t)\,dt\le hM_\beta(h)\le h.
\]
This bounds the size of this particular lower certificate, not the actual integrated \(\mathscr D\). It tends to zero on a shrinking field window. B22 TF35–37 require an early order-one budget and, under their complete shrinking-window premises \(h\lambda_R\to0\), \(\chi_\beta(0)/\lambda_R\to\infty\) and a fixed bounded actual response, a terminal budget at least \(\tfrac12\log(\chi_\beta(0)/\lambda_R)-O(1)\). B24-5 does not pay that requirement.

The new quantitative target is therefore sufficient aggregate off-diagonal or finite-reveal response at the original parameters. Positivity, an exhaustive formula and a diagonal term do not supply its scale lower bound.

## 6. Review, preserved scopes and continuation

The [complete independent review](../msg/batch24-review-disagreement-response.md), [formation/adoption record](../input/batch24-intake.md), [source ledger](../input/batch24-disagreement-source-ledger.md) and [source manifest](../input/batch24-disagreement-source-manifest.json) bind the exact proof, source and limit scopes. The verdict is PASS with zero mandatory mathematical or source corrections, accepted after complete readings by the author and coordinator. Coordinator development and its complete reading do not count as independent review.

No mathematical program, enumeration, simulation or numerical fit enters this manuscript or review. Document byte/hash and publication checks are recorded separately. Only this unit's explicit paths are to be committed against a fresh complete remote parent; publication is certified only after actual readback. B23's prior verified receipt is retained in this batch.

The next investigation follows the complete original Gaussian source under its own nonuniform magnetic field, retaining the entire spatial tail and actual tilted law. Its in-progress deductions are not inputs to this adopted homogeneous-field result. The separate spatial hierarchy investigation is likewise not adopted here.

No positive macroscopic Binder floor, fixed pure-power exponent or normalization, full real-mesh field law, all Schwartz mixed moments, complete OS/clustering package, smooth separated kernels, exactly normalized Riesz covariance or full Möbius/SCT covariance has been established by this batch. The original problem remains active.
