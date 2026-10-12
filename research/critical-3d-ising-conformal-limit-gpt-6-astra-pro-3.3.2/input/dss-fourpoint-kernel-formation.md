# DSS curvature and the averaged four-point kernel: successor checkpoint

**Unit Ising 3.3.2. Formation-side note by `/root/polarized_loss_route`, 2026-10-12 UTC. This is separate from the independently reviewed and author-accepted PR manuscript. It is not an additional reviewed theorem or a proposed closure of the original target.**

This note records an available positive-semidefinite property of the **averaged union loss kernel**. The property does not hold for a deterministic induced-hole loss matrix, and is not transferred to the native or bare current. The remaining objective is to determine whether this structure and exact translation symmetries can pay PR's Gaussian width cost. No such conclusion is asserted here.

## 1. Exact primary input and the reading boundary

The source is Jian Ding, Jian Song and Rongfeng Sun, *A New Correlation Inequality for Ising Models with External Fields*, [arXiv:2107.09243v3](https://arxiv.org/abs/2107.09243v3), [primary PDF](https://arxiv.org/pdf/2107.09243v3), revised 28 March 2022.

Its Corollary 1.3, equation (1.4), states that for every finite graph with nonnegative finite Ising couplings and every real inhomogeneous field g,

\[
 \operatorname{Cov}_{g}(\sigma_a,\sigma_b)
      \le \langle\sigma_a\sigma_b\rangle_0.
 \tag{DS1}
\]

The author directly opened the primary abstract and PDF and read the setup, Theorem 1.1, Corollary 1.3 and Remarks 1.2--1.5 (PDF pp. 1--3), plus the complete proof of Corollary 1.3 on PDF p. 10. That proof obtains DS1 from Theorem 1.1 by a one-site field derivative, and separately gives a conditional-spin proof. The long induction proving Theorem 1.1, later spatial-mixing corollaries, and Appendix A have **not** been completely read or independently re-proved in this checkpoint. DS1 is used as a named published theorem, not as a new local proof. No monotonicity of covariance along an arbitrary signed-field ray is inferred; the source expressly distinguishes the zero-field maximum from that stronger claim.

The web retrieval identifiers are `turn42view0` for the primary abstract, `turn43view0` for the PDF, and `turn44view0` for the Corollary 1.3 proof. They serve retrieval bookkeeping; the versioned primary links above are the durable citations.

## 2. Finite arbitrary-direction curvature

Fix the finite original zero-field model, and let f be any real vector, with no positivity restriction. Write X_f=sum_i f_i sigma_i and

\[
 F_{ab,f}(t)=\operatorname{Cov}_{tf}(\sigma_a,\sigma_b).
\]

This is an even real-analytic function near t=0, and DS1 gives F(t)<=F(0) for every real t. Its second derivative at zero is therefore nonpositive. Finite log-partition differentiation, including repeated labels, gives

\[
 F''_{ab,f}(0)
   =\kappa_4(\sigma_a,\sigma_b,X_f,X_f)
   =-\sum_{i,j} f_i f_j K_4(a,b,i,j)\le0.
 \tag{DS2}
\]

Consequently the matrix

\[
 H_{ab}(i,j)=\frac12K_4(a,b,i,j)
 \tag{DS3}
\]

is positive semidefinite for every fixed source pair a,b. PR10, the old fixed-pair union identity, identifies it as

\[
 H_{ab}(i,j)
  =G(a,b)E^{ab,\varnothing}d_{C_{\rm union}}(i,j).
 \tag{DS4}
\]

Thus averaging over the original sourced-plus-vacuum current produces the matrix positivity. DS4 does not say that any realized d_C is positive semidefinite.

For G(a,b)>0, the averaged matrix M_ab=H_ab/G(a,b) has M_ab(a,a)=1 and M_ab(a,i)=G(a,i), because its component always contains a. Its Schur complement at a therefore gives

\[
 E^{ab,\varnothing}d_{C_{\rm union}}\succeq G(a,\cdot)\otimes G(a,\cdot),
 \qquad
 E^{ab,\varnothing}\Delta(C_{\rm union};f)
      \ge \left(\sum_i f_iG(a,i)\right)^2.
 \tag{DS5}
\]

The notation on the first line is an operator order for this averaged matrix only. In the second line Delta(C;f) means the signed quadratic form in d_C; it need not be pointwise nonnegative when f has both signs. The expected quadratic form is nonnegative by DS2. For nonnegative f it is the ordinary full deletion loss.

## 3. Genuine fixed-subcritical susceptibility kernel

Fix the actual nearest-neighbor free state on Z^3 at 0<beta<beta_c. Put chi=sum_y G_beta(0,y)<infinity and define

\[
 Q_\beta(i,j)=\frac12\sum_y K_{4,\beta}(0,y,i,j)
    =\sum_yG_\beta(0,y)
                      E_\beta^{0y,\varnothing}d_{C_{\rm union}}(i,j).
 \tag{DS6}
\]

PR's actual full-component/free-hole passage supplies the second equality. The original endpoint normalizer is still chi, so Q/chi is the averaged kernel under PR14's genuine susceptibility probability row.

For each finite source pair, DS3 passes from free cubes by convergence of fixed spin moments and finite principal quadratic forms. The row in DS6 is absolutely convergent because

\[
 0\le\frac12K_4(0,y,i,j)\le G(0,y)G(i,j).
 \tag{DS7}
\]

For any finitely supported signed f, its contracted row is dominated by
sum_{i,j}|f_i f_j|chi G(i,j)<infinity. Summing the positive-semidefinite finite-pair kernels, or taking the dominated free-cube limit, therefore proves that Q is positive semidefinite on every finite principal set. The entrywise bound Q(i,j)<=chi G(i,j) gives row sums at most chi^2 and hence a bounded positive operator on ell^2. These are fixed-beta statements; no finite critical susceptibility row is substituted.

The repeated-label cumulant formula gives exactly

\[
 Q(0,0)=\chi,\qquad Q(0,i)=Q(i,i)=\chi G(0,i).
 \tag{DS8}
\]

For example, K_4(0,y,i,i)/2=G(0,i)G(y,i), while K_4(0,y,0,i)/2=G(0,y)G(0,i). Summing y and using translation invariance yields DS8. The Schur complement at the root gives

\[
 \boxed{Q\succeq\chi G(0,\cdot)\otimes G(0,\cdot).}
 \tag{DS9}
\]

For the full Gaussian, with S_R=sum_i w_R(i)G(0,i), this yields

\[
 A_{\rm union}(R;\beta)
       =\sum_{i,j}w_R(i)w_R(j)Q(i,j)\ge\chi S_R^2.
 \tag{DS10}
\]

Root independently supplied the same Schur-complement deduction after this PSD route was communicated, and reports that the scalar star bound DS10 already follows in the current root-kernel work from a single-site-field GHS argument. DS10 is therefore not claimed as a new original-model bound. Root's feedback is formation-side, not independent review.

Full quartet symmetry and translation invariance give the exact changes of anchor

\[
 Q(i,j)=Q(j,i)=Q(-i,j-i)=Q(-j,i-j).
 \tag{DS11}
\]

These are the additional actual structures relevant to the still unpaid Gaussian width ratio.

## 4. Why this does not license matrix order for native, bare, or fixed holes

A finite three-vertex nearest-neighbor path 0--1--2, with each edge coupling beta>0, gives an exact check. It is an induced finite path in Z^3; no assertion that it is the full infinite Z^3 model is made. Let t=tanh(beta), take current sources 0,1, and restrict the deletion matrix to probe vertices 1,2. Every sampled component contains vertex 1, so its averaged matrix has the form

\[
 \begin{pmatrix}1&t\\t&p_\rho\end{pmatrix},
 \qquad
 p_{\rm nat}=0,\quad
 p_{\rm bare}=1-\operatorname{sech}\beta,\quad
 p_{\rm union}=1-\operatorname{sech}^2\beta=t^2.
 \tag{DS12}
\]

The native parity path is exactly 0--1. In the original integer current the off-path 1--2 count is even, with zero-count probability sech(beta); the added independent vacuum supplies another even count with the same zero probability. This proves every entry in DS12 without a current cutoff. The native determinant is -t^2 and the bare determinant is 1-sech(beta)-t^2<0, while the union determinant is zero. Thus DS3--4 cannot be moved to native or bare kernels by merely removing the vacuum current.

Likewise the deterministic component {0,1} has p=0. Its indefinite loss matrix directly illustrates the distinction between entrywise GKS order and matrix order.

## 5. Status of the desired successor

No argument in this checkpoint proves a scale-uniform lower ratio
A_union(R/varphi;beta_R(s))/A_union(R;beta_R(s)), nor controls PR41's native/bare transported excess. DS9--10 are lower bounds for a quadratic mean, not an inverse-loss upper estimate. The kernel Q is a union kernel; its positivity is not a missing native/bare matrix inequality.

Pure triangle symmetry and entrywise nonnegativity allow far-scale mass and do not alone pay the Gaussian width change. Whether DS3/DS6 positivity, DS11, and further actual Ising constraints supply the needed comparison is the current research question. The independently reviewed PR body remains unchanged and makes no use of this additional DSS input.

After PR acceptance, a small exploratory finite-spin calculation checked the smallest eigenvalues of H_ab and Q on the uniform 2x2x2 free cube at four positive couplings, and on twelve inhomogeneous positive-coupling versions. It found no negative values beyond rounding. That search motivated the source lookup; it is not proof of DS2, is not a critical-lattice computation, and does not add verification to the already frozen PR manuscript. DS2 follows analytically from the primary corollary as displayed above. No simulation or numerical current truncation was used.

This note has not received an independent whole review. It is a saved formation checkpoint, not a standalone proposed progress submission. The original non-Gaussian conformal-limit problem remains OPEN.
