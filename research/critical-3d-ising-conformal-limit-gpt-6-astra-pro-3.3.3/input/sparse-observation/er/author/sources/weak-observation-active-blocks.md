# Linked cancellation with positive source response on every block

Unit: Ising 3.3.6. Date: 2026-10-09, Asia/Shanghai. Developer: query-bridge contributor. Complete nonparticipant review: **PASS**.

The disjoint-edge calibration can be made with a source on every vertex. Every one-coordinate source response is then strictly positive, and the source-adapted channel still observes every coordinate with the same positive strength. Separate estimates of the even likelihood numerator and inverse output density grow exponentially, whereas the correct posterior variance is of order \(1/n\), exactly the order of both the adapted coefficient and the physical fourth deficit. This strengthens the specific separate-factor obstruction. It is not a counterexample to the proposed uniform posterior bound.

## 1. Physical source and its exact fourth deficit

Use \(n\ge1\) independent free Ising edges of coupling \(J>0\), with \(\kappa=\tanh J\in(0,1)\). Write \(X_b=\sigma_{b1}+\sigma_{b2}\), and now use the full nonnegative source
\[
X_n=\sum_{b=1}^nX_b
\tag{AB1}
\]
with weight one at every vertex. The second original replica has the identical source \(Y_n\). On one edge,
\[
EX_b=0,\quad C_0=EX_b^2=2(1+\kappa),\quad
M_{4,0}=EX_b^4=8(1+\kappa).
\]
Independence and zero means give
\[
C_n=nC_0,\qquad
EX_n^4=nM_{4,0}+3n(n-1)C_0^2.
\]
Consequently the original physical deficit is
\[
\boxed{\quad
\delta_n=\frac{3C_n^2-EX_n^4}{2C_n^2}
=\frac{\delta_0}{n},\qquad
\delta_0=\frac{1+3\kappa}{2(1+\kappa)}.
\quad}
\tag{AB2}
\]
This computation retains all cross terms of the original fourth moment.

## 2. Conditional quadratic source and cross-block terms

Take two independent original replicas and \(q=\sigma\tau\). Their complete joint law is a product over blocks. Since each \(q_b=(q_{b1},q_{b2})\) depends only on its own block, disintegration given all \(q\) still factors across blocks.

Within one conditional block, simultaneous flip \((\sigma_b,\tau_b)\mapsto(-\sigma_b,-\tau_b)\) preserves its law and leaves \(q_b\) fixed. Thus \(E(X_b\mid q_b)=E(Y_b\mid q_b)=0\). For distinct \(b,a\), conditional independence gives
\[
E(X_bX_a\mid q)=E(Y_bY_a\mid q)=0.
\tag{AB3}
\]
These cross terms vanish under the actual two-replica conditional law, not merely by unconditional independence.

Define
\[
m_b=E[(X_b^2+Y_b^2)/(2C_0)\mid q_b],
\qquad
m_n=E[(X_n^2+Y_n^2)/(2C_n)\mid q].
\]
Equation (AB3) proves
\[
\boxed{\qquad m_n=\frac1n\sum_{b=1}^nm_b.\qquad}
\tag{AB4}
\]
Every \(m_b\) has mean one. Cross terms in \(E(X_nY_n\mid q)\) vanish by the same argument, though that fact is not needed below.

## 3. Adapted strengths with no zero-response coordinates

For every vertex,
\[
E(X_n\sigma_{bj})=1+\kappa,\qquad
s_{bj}=\frac{(1+\kappa)^2}{C_n}
=\frac{s_0}{n},\qquad s_0=\frac{1+\kappa}{2}>0.
\tag{AB5}
\]
The allocation covariance matrix \(c\) is block diagonal with blocks
\[
\begin{pmatrix}1&\kappa^2\\\kappa^2&1\end{pmatrix}.
\]
Therefore \((cs)_{bj}=(1+\kappa^2)s_{bj}\). The source-adapted choice is
\[
u_{bj}^2=\frac{s_{bj}}{(cs)_{bj}}=\frac1{1+\kappa^2}.
\]
There are no omitted zero-response coordinates. Each normalized covariance block has eigenvalues \(1\) and \((1-\kappa^2)/(1+\kappa^2)\), so its operator norm is one. Adapted and uniform row choices coincide, and
\[
\boxed{\quad
A_{\rm ad,n}=\sum_{bj}u_{bj}^2s_{bj}^2
=\frac{A_0}{n},\qquad
A_0=\frac{(1+\kappa)^2}{2(1+\kappa^2)}.
\quad}
\tag{AB6}
\]

## 4. Actual output factorization and posterior variance

For \(0<t<1\), observe all bits through the original independent binary channels with conditional means \(\sqrt t\,u_{bj}q_{bj}\). Let \(\nu\) be the uniform product output reference, and set
\[
r=\frac{t}{1+\kappa^2},\qquad z=r\kappa^2,\qquad
\varepsilon_b=\xi_{b1}\xi_{b2},\qquad \ell=\kappa(1-\kappa).
\]
The \(\varepsilon_b\) are independent fair signs under \(\nu\). The block allocation has zero one-spin means and two-spin expectation \(\kappa^2\). Averaging its likelihood gives
\[
Z_b=1+z\varepsilon_b,\qquad
Z_n=\prod_bZ_b,\qquad dP_{\rm out}=Z_n\,d\nu.
\tag{AB7}
\]
Thus the actual output law also factors over blocks.

The one-block even numerator has zero empty coefficient and zero odd coefficients. Its sole remaining coefficient is
\[
E[(m_b-1)q_{b1}q_{b2}]
=\frac{\kappa\operatorname{Cov}(X_b^2,\sigma_{b1}\sigma_{b2})}{C_0}
=\ell,
\]
since \(E(X_b^2\sigma_{b1}\sigma_{b2})=C_0\). Hence, with \(L_b\) the block channel likelihood,
\[
e_b:=E[(m_b-1)L_b]=r\ell\varepsilon_b,\qquad
m_{b,t}-1=\frac{e_b}{Z_b}.
\]
The posterior of (AB4) is the average of these block posteriors. Under the actual output law of each block,
\[
E_{\rm out}(e_b/Z_b)=E_\nu e_b=0,\qquad
E_{\rm out}(e_b/Z_b)^2=\frac{(r\ell)^2}{1-z^2}.
\]
Actual output independence therefore proves
\[
\boxed{\quad
V_{m,n}(t)=\operatorname{Var}(m_{n,t})
=\frac{(r\ell)^2}{n(1-z^2)}.
\quad}
\tag{AB8}
\]
In particular,
\[
\frac{V_{m,n}(t)}{t^2A_{\rm ad,n}}
=
\frac{2\kappa^2(1-\kappa)^2}
{(1+\kappa^2)(1+\kappa)^2
[1-t^2\kappa^4/(1+\kappa^2)^2]},
\qquad
\frac{A_{\rm ad,n}}{\delta_n}=\frac{A_0}{\delta_0}.
\tag{AB9}
\]
For fixed \(\kappa\), the first ratio is bounded over \(0<t<1\), independently of \(n\). Both \(A_{\rm ad,n}\) and the physical deficit tend to zero like \(1/n\).

## 5. Nonzero cross terms in the unweighted numerator

Let \(E_n=E[(m_n-1)L_t(q,\xi)]\). Equation (AB4) and physical block independence give
\[
E_n=\frac{r\ell}{n}
\sum_{b=1}^n\varepsilon_b\prod_{a\ne b}Z_a.
\tag{AB10}
\]
For each diagonal term of its square, the uniform-reference average is \((r\ell/n)^2(1+z^2)^{n-1}\). For distinct \(b,a\), the two singled-out factors are \(\varepsilon_bZ_b\) and \(\varepsilon_aZ_a\); each has expectation \(z\), not zero. Summing the \(n\) diagonal and \(n(n-1)\) ordered cross terms yields
\[
\begin{aligned}
E_\nu E_n^2
&=(r\ell)^2\left[
\frac{(1+z^2)^{n-1}}n+
\frac{n-1}{n}z^2(1+z^2)^{n-2}
\right]\\
&=\boxed{(r\ell)^2(1+z^2)^{n-2}(n^{-1}+z^2)}.
\end{aligned}
\tag{AB11}
\]
This also holds at \(n=1\) after cancellation of \(1+z^2\). Dropping the cross terms would give an incorrect numerator.

Meanwhile,
\[
E_\nu Z_n^{-1}=(1-z^2)^{-n}.
\]
For fixed positive \(t,\kappa\), this grows exponentially, as does
\[
\boxed{\quad
\frac{E_\nu E_n^2}{t^2A_{\rm ad,n}}
=\frac{u^4\ell^2}{A_0}(1+nz^2)(1+z^2)^{n-2}
\longrightarrow\infty.
\quad}
\tag{AB12}
\]
In contrast, the actual integral \(E_\nu(E_n^2/Z_n)\) is precisely (AB8). The necessary cancellation survives when every source response is positive and the normalization is the source-adapted choice itself.

## 6. Scope and provenance

This result rejects a uniform inverse-density estimate and a direct unweighted Parseval bound on the full even numerator, including at the positive-response source-adapted scope. A proof of the desired posterior estimate must retain the numerator/denominator cancellation or an equivalent connected estimate. The example does not show such a proof is impossible: (AB8)–(AB9) exhibit the desired scaling in this family.

The graph remains a disjoint union of finite edges; the source now sums over all its vertices. This is an actual ferromagnetic Ising family, but not the prescribed homogeneous critical cubic model or a connected-graph example. The vanishing of \(\delta_n\) is independent-block fourth-cumulant dilution, not a counterexample to critical non-Gaussianity. Nothing here establishes a critical smooth-source limit or conformal covariance.

The channel definitions agree with [weak-allocation-observation.md](weak-allocation-observation.md). The preceding [fixed-source block calibration](weak-observation-linked-blocks.md) uses the same one-edge law with source only on the first block. This manuscript spells out all source changes and calculations needed for the active-source extension; it does not add an unreviewed extension to that earlier freeze. The query-bridge contributor developed this extension before the coordinator requested separate preservation. The endpoint-bridge contributor completed the full [nonparticipant review](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/msg/weak-observation-active-blocks-review.md) of (AB1)–(AB12), with verdict **PASS** and no mathematical revision. Only review metadata was updated afterward. No numerical check or broad scan was needed.
