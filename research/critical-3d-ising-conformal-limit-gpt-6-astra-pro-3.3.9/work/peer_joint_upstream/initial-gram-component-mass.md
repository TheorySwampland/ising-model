# An initial Gram-weighted component-mass payment

2026-10-09 UTC. Ising 3.3.5, development 40. Authors: complex_strip_author and root. Complex_strip_author derived the twice-differentiated component identity, its initial Gram-weighted mass and matrix-contraction payment, and the proof below. Root supplied the direction toward the original growing-observation budget, required retention of the RP mean square and actual law, and required the exact source comparison and the boundary between this first-moment result and the unpaid positive-time kernel. These are author contributions. Two_spin_variance_check39 supplied an author-side partial handcheck, including the source-active matrix restriction; it supplies no independent review vote.

This manuscript proves a dimension-independent first-moment bound under the original initial-tensor Gram measure \(\Pi_0\). It does not prove a positive-strength posterior budget. The original three-dimensional non-Gaussian conformal full scaling-limit problem remains **OPEN**. Adoption requires a new complete nonauthor review of this exact main/source pair.

## 1. Original finite model and the source-active matrix block

Keep a finite zero-field ferromagnet with finite couplings \(J_e\ge0\), its original full nonnegative source, and its original finite nonnegative rate array:
\[
 X=\sum_xw_x\sigma_x,\quad w_x\ge0,\quad
 G_{ij}=E_0[\sigma_i\sigma_j],\quad
 F_i=E_0[X\sigma_i],\quad V=E_0X^2,\quad
 q_iF_i\le w_i.
 \tag{GM1}
\]
The observation set is \(I=\{i:q_i>0\}\). No restriction to trees, bounded degree, or a fixed number of observed vertices is imposed. Define
\[
 I_{\rm src}=\{i:q_i>0,\ F_i>0\},\qquad
 s_i=\sqrt{q_i}\sigma_i,\qquad
 A=(\sqrt{q_i}G_{ij}\sqrt{q_j})_{i,j\in I_{\rm src}},
 \quad \rho_{\rm src}=\|A\|_{\rm op}.
\]
This restriction is a matrix convention, not a replacement of the spin law, source, variance or actual observation.

Here are the reasons it loses no source tensor or component cost. In the graph of strictly positive couplings, zero-field \(G_{ij}\) is positive precisely when \(i,j\) belong to the same connected component. The forward implication follows from spin-flip factorization across components; for the reverse implication, the high-temperature expansion has a strictly positive contribution from any simple positive-edge path joining the two vertices. Since \(w\ge0\), \(F_i=0\) therefore means that this component has no positive source weight. Both the zero-field law and every real-field tilt factor across it. Any cumulant containing exactly one full \(X\) and an observed spin from such a component is zero. A source-root component \(C\) introduced below cannot enter such a component; deletion leaves its spin law unchanged, so the corresponding rows and columns of \(B_C\) vanish. Zero-rate rows also vanish after weighting.

In particular the full source tensor, its Gram products and \(q(C)\) equal the expressions on \(I_{\rm src}\). This remains true even if a source-free component has very large rates. One must not infer a norm bound for the unreduced covariance block on those unrelated coordinates.

On \(I_{\rm src}\), the vector \(\eta_i=\sqrt{q_i}F_i\) is strictly positive. Adaptation gives
\[
 (A\eta)_k
 =\sqrt{q_k}\sum_{i\in I_{\rm src}}G_{ki}q_iF_i
 \le\sqrt{q_k}\sum_iG_{ki}w_i
 =\eta_k,
 \qquad \rho_{\rm src}\le1.
 \tag{GM2}
\]
For completeness, the symmetric nonnegative-matrix Schur bound follows by using
\(2|x_ix_j|\le x_i^2\eta_j/\eta_i+x_j^2\eta_i/\eta_j\)
in \(|x^{\mathsf T}Ax|\). Its upper bound is
\(\sum_i x_i^2(A\eta)_i/\eta_i\le\sum_i x_i^2\).

## 2. The unchanged original component law and initial Gram measure

Use the original source-plus-vacuum complete union root component of [RP](../peer_alb_upstream/root-pair-posterior-budget.md), not a single-current marked odd component. With
\[
 Z_U(h)=2^{-|U|}\sum_{\sigma_U}
  \exp\left\{\sum_{e\subset U}J_e\sigma_e+\sum_{i\in U}h_i\sigma_i\right\},
 \quad Z_\varnothing=1,
\]
let \(W_{xk}(C)\) be the original positive weight of two currents on the induced graph \(C\), with parity sources \((\{x\}\triangle\{k\},\varnothing)\), complete union connected on \(C\), and both marked endpoints retained. The current weights are \(\prod_eJ_e^{n_e}/n_e!\). Set \(M_{X,k}(C)=\sum_xw_xW_{xk}(C)\). For every active root,
\[
 Q_k(C)=\frac{M_{X,k}(C)a_C^2}{F_k},\quad
 a_C=\frac{Z_{\Lambda\setminus C}(0)}{Z_\Lambda(0)},\quad
 R_C(h)=\frac{Z_{\Lambda\setminus C}(h)/Z_\Lambda(h)}{a_C}.
\]
These are precisely the old normalized law and ratios. Every \(C\) contains \(k\), including the repeated-endpoint vacuum channel.

Extend complement means and covariances by zero on \(C\), and put
\[
 \delta_i^C(h)=m_i(h)-\widetilde m_i^C(h),\quad
 B_{C,h}(i,j)=\operatorname{Cov}_h(\sigma_i,\sigma_j)
             -\operatorname{Cov}_{\Lambda\setminus C,h}(\sigma_i,\sigma_j),
\]
\[
 B_C=B_{C,0},\qquad
 \mathsf B_C=(\sqrt{q_i}B_C(i,j)\sqrt{q_j})_{i,j\in I_{\rm src}},
 \qquad q(C)=\sum_{i\in C\cap I}q_i.
 \tag{GM3}
\]
At zero field, \(\delta^C=0\), \(B_C\) is entrywise nonnegative by zero-field domain comparison, and \(B_C(k,k)=1\). No positive-semidefinite order for \(B_C\) is asserted or needed. The identities
\(\partial_i\log R_C=-\delta_i^C\) and
\(\partial_j\delta_i^C=B_{C,h}(i,j)\)
are finite derivatives of these same partitions.

Let
\[
 \mathfrak a_{kij}=-\kappa_{4,0}(X,s_k,s_i,s_j)\ge0,\qquad
 T_0=\sum_{k,i,j\in I_{\rm src}}\mathfrak a_{kij}^{\,2}.
\]
RP1 at zero gives
\(\mathfrak a_k=2\sqrt{q_k}F_k E_{Q_k}\mathsf B_C\).
For independent \(C,D\) under \(Q_k\otimes Q_k\), define the old positive Gram weight
\[
 g_k(C,D)=\langle\mathsf B_C,\mathsf B_D\rangle_{\rm HS},\qquad
 \Pi_0(k,C,D)=\frac{4q_kF_k^2}{T_0}
             Q_k(C)Q_k(D)g_k(C,D).
 \tag{GM4}
\]
All tensor sums use ordered physical labels, including coincidences. If there is an active root, its repeated diagonal satisfies
\(\mathfrak a_{kkk}=2q_k^{3/2}F_k>0\).
Thus \(T_0>0\), \(V\ge F_k^2>0\), and \(g_k(C,D)\ge q_k^2>0\).
The sum of GM4 is one, because the expectation remains inside the square in \(T_0\).
If there is no active root, the entire one-source tensor is identically zero at every real field. No \(Q_k\) with \(F_k=0\), no normalized \(\Pi_0\), and no ratio with \(T_0=0\) is formed.

## 3. Retain the positive matrix product in the zero-field Hessian

Start from the old all-real-field identity RP8, with its original component expectation:
\[
 E_{Q_k}\!\left[
 R_C(h)^2\left\{q(C)-\sum_\ell q_\ell[\delta_\ell^C(h)]^2\right\}\right]
 =\frac1{F_k}\sum_\ell q_\ell
       \operatorname{Cov}_h(X,\sigma_\ell)
       \operatorname{Cov}_h(\sigma_k,\sigma_\ell).
\]
The root denominator \(F_k\) is its fixed zero-field value. Differentiate twice in the physical field coordinates \(h_i,h_j\) and then set \(h=0\).
For the left side, the two factors have zero first derivatives, while
\[
 \partial_{ij}R_C^2(0)=-2B_C(i,j),\qquad
 \partial_{ij}\sum_\ell q_\ell(\delta_\ell^C)^2(0)
 =2\sum_\ell q_\ell B_C(\ell,i)B_C(\ell,j).
\]
For the right side, the first derivatives of both covariances are zero-field third cumulants and vanish by spin flip. Define
\[
 d_{\ell ij}=-\kappa_{4,0}(X,\sigma_\ell,\sigma_i,\sigma_j),\qquad
 d^k_{\ell ij}=-\kappa_{4,0}(\sigma_k,\sigma_\ell,\sigma_i,\sigma_j).
\]
The remaining two terms therefore give the exact entrywise identity
\[
 \boxed{\quad
 E_{Q_k}\!\left[
 q(C)B_C(i,j)+(B_CD_qB_C)(i,j)\right]
 =\frac1{2F_k}\sum_\ell q_\ell
       \{d_{\ell ij}G_{k\ell}+F_\ell d^k_{\ell ij}\}.
 \quad}
 \tag{GM5}
\]
Here \(D_q=\operatorname{diag}(q)\), with zero entries outside the observation set. Repeated labels such as \(i=j\), \(i=k\), or \(\ell=k\) are ordinary repeated derivatives; there is no additional permutation factor. In particular GM5 includes the old RP6-type diagonal identity, but keeps both observed derivative pins free.

## 4. Exact source-leg comparison and weighted tensor form

Introduce only as an auxiliary deterministic observable
\[
 X_{qF}=\sum_\ell q_\ell F_\ell\sigma_\ell,\qquad
 \mathfrak b_{kij}=-\kappa_{4,0}(X_{qF},s_k,s_i,s_j).
\]
It does not replace the original source or variance. The old zero-field fourth-cumulant sign holds with every physical repetition. It also follows directly from RP1 at zero with a one-spin nonnegative source, since the component weights and \(B_C(i,j)\) are nonnegative; a zero unnormalized covariance channel contributes zero.
Consequently source linearity and GM1 give the explicit comparison
\[
 \mathfrak a_{kij}-\mathfrak b_{kij}
 =\sqrt{q_kq_iq_j}
   \sum_x(w_x-q_xF_x)
     [-\kappa_{4,0}(\sigma_x,\sigma_k,\sigma_i,\sigma_j)]
 \ge0,\qquad 0\le\mathfrak b\le\mathfrak a .
 \tag{GM6}
\]
Thus the coefficient inequality \(qF\le w\) passes through the negative zero-field response term by term. No such source monotonicity at a nonzero mixed field is assumed.

Multiply GM5 by \(2\sqrt{q_k}F_k\sqrt{q_iq_j}\). The matrix product is exactly
\(\bigl[\sqrt{D_q}(B_CD_qB_C)\sqrt{D_q}\bigr]_{I_{\rm src}\times I_{\rm src}}=\mathsf B_C^2\);
zero weights require no inverse.
The first term on the right is \(A\) acting on the first root leg of \(\mathfrak a\), and the second is \(\mathfrak b\). Hence
\[
 \boxed{\quad
 2\sqrt{q_k}F_k E_{Q_k}
       [q(C)\mathsf B_C+\mathsf B_C^2]
 =(A^{(1)}\mathfrak a)_k+\mathfrak b_k,\qquad
 (A^{(1)}\mathfrak a)_{kij}
   =\sum_\ell A_{k\ell}\mathfrak a_{\ell ij}.
 \quad}
 \tag{GM7}
\]
There is exactly one root-leg action of \(A\), not three. All arrays in this formula are restrictions of their unchanged full weighted arrays.

## 5. The initial Gram-weighted first-moment payment

For an active root pair put
\[
 \mathcal K(C,D)
 =\frac{\langle\mathsf B_C^2,\mathsf B_D\rangle_{\rm HS}}
        {g_k(C,D)}\ge0.
\]
The sign is purely entrywise:
\(\langle\mathsf B_C^2,\mathsf B_D\rangle
 =\sum_{i,j,\ell}\mathsf B_C(i,\ell)\mathsf B_C(\ell,j)\mathsf B_D(i,j)\ge0\).
In particular it does not follow from an unproved positive-semidefinite deletion order.

Independence under the original \(Q_k\otimes Q_k\), the Gram factor in GM4, and GM7 give
\[
 \begin{aligned}
 E_{\Pi_0}[q(C)+\mathcal K(C,D)]
 &=\frac4{T_0}\sum_kq_kF_k^2
    \left\langle E_{Q_k}[q(C)\mathsf B_C+\mathsf B_C^2],
                   E_{Q_k}\mathsf B_D\right\rangle_{\rm HS}\\
 &=\frac{\langle\mathfrak a,
                  A^{(1)}\mathfrak a+\mathfrak b\rangle}{T_0}
 \le \rho_{\rm src}+1\le2 .
 \end{aligned}
 \tag{GM8}
\]
The last step uses \(T_0=\|\mathfrak a\|_{\rm HS}^2\), the operator bound on each first-leg fiber, and GM6. It preserves the square of the component mean throughout; no Jensen replacement by \(E_{Q_k}\|\mathsf B_C\|_{\rm HS}^2\) occurs.

The measure \(\Pi_0\) is symmetric in \(C,D\). Thus the exact symmetric identity and its consequence are
\[
 \boxed{\begin{gathered}
 E_{\Pi_0}[q(C)+q(D)+\mathcal K(C,D)+\mathcal K(D,C)]
 =2\frac{\langle\mathfrak a,
                  A^{(1)}\mathfrak a+\mathfrak b\rangle}{T_0}
 \le2(\rho_{\rm src}+1)\le4,\\
 E_{\Pi_0}[q(C)+q(D)]\le4 .
 \end{gathered}}
 \tag{GM9}
\]
This pays both an initial component-mass moment and the displayed nonnegative matrix contractions under the actual initial Gram weighting. The constant is independent of the number of observed coordinates, graph size, couplings and source/rates subject to GM1. The sum over roots is essential to the contraction bound; no componentwise, rootwise or entrywise bound on these normalized costs is claimed. GM9 supplies only a first moment, hence the corresponding \(4/L\) Markov upper tail for the nonnegative sum inside its first line, for every \(L>0\). It supplies no higher or exponential moment.

## 6. What remains unpaid in the original actual experiment

The result is an estimate for the old initial positive measure, not a replacement of the actual posterior law. Keep the full original experiment
\[
 Y_i(t)=\sqrt{tq_i}\sigma_i+Z_i,\qquad
 h_i(t)=\sqrt{tq_i}Y_i(t),\quad i\in I,\qquad t\ge0,
\]
with independent standard Gaussian noises independent of the same original spin sample, and keep the original full \(V\). Let \(p_t\) be its density on \(\mathbb R^I\), and \(p_{C,t}^0\) the old RP deleted-output density on the same space: the induced-complement Ising signal with zero signal on \(C\). These are all densities with respect to the same Lebesgue reference. Define
\[
 \mathcal Q_4(t)=\frac1{6V}
 E\sum_{k,i,j\in I}
   \kappa_4(X,s_k,s_i,s_j\mid Y(t))^2,
\]
and put
\[
 \mathsf H_C(h)
 =\sqrt{D_q}\{B_{C,h}-2\delta^C(h)(\delta^C(h))^{\mathsf T}\}\sqrt{D_q}.
\]
Its source-free rows vanish as above; one may use the full matrix or the source-active restriction. The existing RP4–5 identity is
\[
 \frac{\mathcal Q_4(t)}J=E_{\Pi_0}\Psi_{k,C,D}(t),\qquad
 J=\frac{T_0}{6V},
\]
\[
 \Psi_{k,C,D}(t)
 =\frac{e^{-t(q(C)+q(D))}}{g_k(C,D)}
   \int_{\mathbb R^I}
   \frac{[p_{C,t}^0(y)]^2[p_{D,t}^0(y)]^2}{p_t(y)^3}
   \langle\mathsf H_C(h(t,y)),\mathsf H_D(h(t,y))\rangle_{\rm HS}\,dy .
 \tag{GM10}
\]
All densities retain the one common actual output record; there are not two independent posterior samples. The kernel can have either sign.

GM8–9 control neither the positive-time joint density quotient in GM10 nor its posterior Hessian/score contraction divided by \(g_k(C,D)\). They also do not justify exchanging this signed kernel for its absolute value. A bound on
\(E_{\Pi_0}\Psi(t)\) for a dimension-independent positive-strength interval therefore remains unpaid. Higher or exponential component-mass moments, if a valid extension of the retained-positive-term calculation can establish them, would still require a separate link to this exact joint kernel.

The old PM25–30 already contain the initial cumulant generator and relative dissipative slope. They are not reproved or counted as a new positive-time theorem here. GM8 isolates and pays a positive component-cost decomposition under \(\Pi_0\); the new conclusion is this Gram-weighted moment statement. No pointwise homogeneous generator bound, zero-strength convergent Taylor series, mathematical program or old checker is used.

Only new batch40 author artifacts are written. No canonical, remote, other-unit, development-39 freeze or earlier frozen artifact is modified. No passage of \(Q_k\) or \(\Pi_0\) to an infinite spin or observation system is asserted. The original complete-observation relative budget and non-Gaussian conformal full scaling-limit target remain OPEN.
