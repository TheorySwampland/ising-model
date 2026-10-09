# A source-sensitive drift gradient and an actual nonisolated Hessian integral

Ising **3.3.5**, development48. Author checkpoint, 2026-10-09 UTC. Proposed canonical destination: `work/nonisolated-root-hessian-payment.md`. This checkpoint is not frozen and has no complete nonauthor review. The authors are complex_strip_author and same_component_moment_check41, with root's substantive contributions described in the source record. All of these checks are author work. The frozen RM47 input received its complete nonauthor PASS at 11:42 UTC, fully accepted by root at 11:47:30 UTC; the initial draft's pending description was the author's earlier information state, not the input's current status.

The main increment is a positive-time estimate for the **nonisolated-root part** of the original current mean. A two-coordinate conditional-variance identity keeps the root covariance and singleton likelihood costs together. It gives a dimension-independent bound on the gradient of their actual drift. The finite Bochner identity then pays the time integral of the moving Hessian, retaining the square **after** the original component mean and retaining the squared event probability \(p_k^2\). A simpler companion calculation pays an absolute time integral for the full fourth-cumulant tensor. Neither estimate is relative to the initial tensor energy \(T_0\); CV28 and the original non-Gaussian conformal-limit problem remain open.

## 1. Unchanged finite experiment and the result

Let \(\Lambda\) be a finite zero-field ferromagnetic pair-Ising graph, with finite couplings \(J_{xy}\ge0\). The full source is
\[
 X=\sum_{x\in\Lambda}w_x\sigma_x,\quad w_x\ge0,\qquad
 F_i=E_0[X\sigma_i],\quad V=E_0X^2>0.
\]
The observation set \(I\) has one coordinate per physical vertex. Rates \(q_i\ge0\) are extended by zero outside \(I\), and satisfy
\[
 q_iF_i\le\alpha w_i,\qquad 0\le\alpha<\infty .
 \tag{NH1}
\]
Only the source-active block \(I_*=\{i:q_i>0,\ F_i>0\}\) enters the derivatives below. Source-free connected components are independent and make zero contributions; their outputs remain in the full observation record. Set
\[
 s_i=\sqrt{q_i}\sigma_i,\qquad
 \rho=\bigl\|(\sqrt{q_iq_j}G_{ij})_{i,j\in I_*}\bigr\|_{\rm op}
 \le\alpha,\qquad G_{ij}=E_0\sigma_i\sigma_j .
 \tag{NH2}
\]
The Schur proof of the last inequality, the zero-channel reduction, and the all-real-field bound
\(0\preceq\operatorname{Cov}_h(s_{I_*})\preceq\rho I\)
are those in RM47: DSS bounds each covariance by its zero-field value, FKG gives nonnegativity, and absolute vectors give the operator bound. A Loewner comparison with the zero-field covariance is not assumed.

Fix a root \(k\) with \(F_k>0\). Use the original sourced-plus-vacuum component law \(Q_k=Q_{X,k}\), with the original nonnegative source mixture at its other endpoint. The complete component retains both physical endpoints even when source parity cancels. With normalized spin summation \(2^{-|U|}\) on each finite domain \(U\), write
\[
 r_C(h)=Z_{\Lambda\setminus C}(h)/Z_\Lambda(h),\quad
 R_C(h)=r_C(h)/r_C(0),\quad
 \phi_k(C)=\mathbf1_{\{C\ne\{k\}\}},\quad p_k=E_{Q_k}\phi_k .
\]
Fields in a deleted domain are restricted, and its spin means and covariance are extended by zero on deleted coordinates. The positive current formula and its singleton term give
\[
 \begin{split}
 c_k(h)&=\operatorname{Cov}_h(X,\sigma_k),\qquad
 r(h)=r_{\{k\}}(h),\qquad S_k(h)=w_kr(h)^2,\\
 A_k(h)&=c_k(h)-S_k(h)
       =F_kE_{Q_k}[R_C(h)^2\phi_k(C)],\\
 a_k&=A_k(0)=F_kp_k=F_k-w_kr(0)^2,\qquad
 0\le A_k(h)\le a_k\,v_k(h)\le a_k,\quad
 v_k(h)=1-\langle\sigma_k\rangle_h^2 .
 \end{split}
 \tag{NH3}
\]
The current representation, actual filtering identity and cap in NH3 are old NW/NL, MS46 and RV45/RM47 inputs, not new claims here.

Use the actual Gaussian experiment with one original spin configuration on one probability space:
\[
 dO_i(u)=s_i\,du+dB_i(u),\qquad
 h_i(u)=\sqrt{q_i}O_i(u),\qquad
 \mathcal F_u=\sigma(O_i(v):i\in I,\ 0\le v\le u).
 \tag{NH4}
\]
The physical spins have the original law. The independent Brownian noises and their shared full observed record are not replaced by another experiment. Write \(z_i=O_i\), so \(\partial_{z_i}=\sqrt{q_i}\partial_{h_i}\). The actual generator on these field functions is
\[
 \mathcal L=\tfrac12\Delta_z+m_s(h)\cdot\nabla_z,\qquad
 m_s(h)=E_hs .
\]
By MS46/RM47, \(\mathcal LA_k=-K_k\), where
\[
 K_k=q_kv_kA_k+
 \sum_{i\ne k}q_i\{c_i(h)C_{ki}(h)+w_kr(h)^2(\delta_i(h))^2\}\ge0,
 \tag{NH5}
\]
\(C_{ij}(h)=\operatorname{Cov}_h(\sigma_i,\sigma_j)\) and
\(\delta_i=\langle\sigma_i\rangle_{\Lambda\setminus\{k\},h}
-\langle\sigma_i\rangle_{\Lambda,h}\).
In this formula \(c_i=\operatorname{Cov}_h(X,\sigma_i)\) uses the full original source.

The new pointwise bound is
\[
 \boxed{\quad \|\nabla_zK_k(h)\|_2\le13\alpha\sqrt\rho\,a_k
 \quad\hbox{for every real field }h.\quad}
 \tag{NH6}
\]
Define, for \(b\ge0\),
\[
 \psi_b(T)=
 \begin{cases}T-(1-e^{-bT})/b,&b>0,\\0,&b=0,\end{cases}
 \qquad
 b_k=\alpha+q_k,\quad
 m_k(T)=\min\{1-e^{-b_kT},\,4\rho\psi_{b_k}(T)\}.
 \tag{NH7}
\]
Then, under the unchanged actual law, for every finite \(T\ge0\),
\[
 \boxed{\quad
 E\int_0^T\|\nabla_z^2A_k(h(u))\|_{\rm HS}^2\,du
 \le a_k^2\left[
 4\rho(1-e^{-b_kT})
 +26\alpha\sqrt{\rho Tm_k(T)}+2\rho m_k(T)\right].
 \quad}
 \tag{NH8}
\]
There is no observation-count or rate-trace factor. Section 6 specifies the full-source fourth-cumulant companion; Section 7 passes the results to the original complete Gaussian observation at each fixed real \(R\ge1\).

## 2. The same root variance pays both rows

Temporarily suppress the root subscript. Let
\[
 H_k(\sigma_{\ne k})=h_k+\sum_{j\sim k}J_{kj}\sigma_j,\quad
 \nu=\mu_{\Lambda\setminus\{k\},h},\quad
 \pi=(\mu_{\Lambda,h})_{\ne k}.
\]
The root insertion formula, with the above domain normalizations, is
\[
 r=\{\nu\cosh H_k\}^{-1},\qquad d\pi/d\nu=r\cosh H_k.
\]
These are two specified rest-spin laws at the same real field, used inside the calculation. They do not replace either the actual output law or \(Q_k\).

Consider the **two-coordinate** rest-spin observable
\[
 Z=(Z_1,Z_2)=(\tanh H_k,\operatorname{sech}H_k).
\]
Since \(|Z|^2=1\), \(\pi Z_1=m=\langle\sigma_k\rangle_h\), and
\(\pi Z_2=r\), one has the exact identities
\[
 d:=\operatorname{Var}_\pi Z_1+\operatorname{Var}_\pi Z_2
     =1-m^2-r^2=v-r^2,\qquad
 D:=w_kd,\quad E:=\operatorname{Cov}_h(X-w_k\sigma_k,\sigma_k),
 \quad A=D+E .
 \tag{NH9}
\]
All terms in \(D+E\) are nonnegative. At zero field,
\[
 d_0=w_k(1-r(0)^2),\qquad e_0=F_k-w_k,\qquad a=d_0+e_0 .
 \tag{NH10}
\]
Here \(d_0\) denotes \(D(0)\), whereas \(d=v-r^2\) in NH9 is unmultiplied by \(w_k\). We will not divide by \(w_k\) in any zero-source case.

Let \(s_{\rm out}=(s_i)_{i\in I_*\setminus\{k\}}\), explicitly restricted to the source-active observation block with the root coordinate omitted. The two rows of \(\operatorname{Cov}_\pi(Z,s_{\rm out})\) are exactly
\[
 u=\operatorname{Cov}_h(\sigma_k,s_{\rm out}),\qquad
 v_* =r\{\nu(s_{\rm out})-\pi(s_{\rm out})\}
     =r\,\delta_{\rm out}.
 \tag{NH11}
\]
For the second row, \(\pi(Z_2s_{\rm out})=r\nu(s_{\rm out})\).
Covariance Cauchy--Schwarz and the operator cap on the full posterior marginal give
\[
 \|u\|^2+\|v_*\|^2
 \le\rho\{\operatorname{Var}_\pi Z_1+\operatorname{Var}_\pi Z_2\}
 =\rho d.
 \tag{NH12}
\]
Equivalently, the two conditional-variance differences
\(\operatorname{Var}_\pi Z_1=v-E_h\operatorname{Var}(\sigma_k\mid\sigma_{\ne k})\)
and
\(\operatorname{Var}_\pi Z_2=E_h\operatorname{Var}(\sigma_k\mid\sigma_{\ne k})-r^2\)
add before being bounded. The first row pays the root-source covariance cost; the second pays its singleton likelihood cost. Discarding this common difference would lose the source-sensitive gradient estimate below.

The standard covariance filtering identity and the singleton likelihood identity give the exact source split
\[
 \begin{split}
 \mathcal LD&=-K_D,\qquad
 K_D=q_kvD+w_k(\|u\|^2+\|v_*\|^2),\\
 \mathcal LE&=-K_E,\qquad
 K_E=\sum_iq_i\operatorname{Cov}_h(X-w_k\sigma_k,\sigma_i)C_{ki},\\
 K_k&=K_D+K_E .
 \end{split}
 \tag{NH13}
\]
For example \(\mathcal Lv=-q_kv^2-\|u\|^2\), and
\(\mathcal Lr^2=-q_kr^2v+\|v_*\|^2\), which proves the first line without differentiating an inequality. NH12 implies \(K_D\le(q_k+\rho)D\).

## 3. A fourth-moment bound pays the derivative of the two-row cost

For any fixed real field and unit vector \(\ell\) in the out coordinates, the centered variable \(Y=\ell\cdot(s_{\rm out}-\pi s_{\rm out})\) satisfies
\[
 \log\pi(e^{tY})\le\rho t^2/2\qquad(t\in\mathbb R).
 \tag{NH14}
\]
Indeed its second derivative in \(t\) is the covariance of \(\ell\cdot s_{\rm out}\) in the **full Ising graph** with the additional real field \(t\sqrt q\,\ell\). It is at most \(\rho\) at every point of this path, by the same DSS/operator cap. The centered value and first derivative at zero are zero; integrate twice on the chosen real path. No Ising hypothesis is imposed directly on the marginal \(\pi\).

Chernoff's inequality with \(t=x/\rho\), and its negative counterpart, give
\(\pi(|Y|\ge x)\le2e^{-x^2/(2\rho)}\) when \(\rho>0\). Consequently
\[
 \pi(Y^4)\le\int_0^\infty8x^3e^{-x^2/(2\rho)}\,dx
 =16\rho^2 .
 \tag{NH15}
\]
For two unit directions the \(L^2(\pi)\) norm of their centered product is therefore at most \(4\rho\), by Cauchy--Schwarz. This is a two-direction moment estimate, not a sum of coordinate fourth moments.

The observables \(Z_a\) have no explicit dependence on the out field parameters. Thus the Jacobian \(J_a\) of the row \(\operatorname{Cov}_\pi(Z_a,s_{\rm out})\) is
\[
 (J_a)_{ij}=\kappa_3^\pi(Z_a,s_i,s_j),\qquad
 \|J_a\|_{\rm op}\le4\rho\sqrt{\operatorname{Var}_\pi Z_a}.
 \tag{NH16}
\]
The last inequality tests the matrix against two signed unit vectors and applies NH15 to the centered third moment. It makes no third-cumulant sign assertion; \(Z_2\) need not be monotone.

Put \(W_*=\|u\|^2+\|v_*\|^2\). NH12 and NH16 imply
\[
 \|\nabla_{\rm out}W_*\|
 \le8\rho\sum_{a=1}^2
 \sqrt{\operatorname{Var}_\pi Z_a}\,
 \|\operatorname{Cov}_\pi(Z_a,s_{\rm out})\|
 \le8\rho^{3/2}d .
 \tag{NH17}
\]
The root direction must be treated separately, because \(Z\) explicitly depends on \(h_k\). Repeated-spin differentiation and \(\partial_{z_k}r=-\sqrt{q_k}mr\) give
\[
 \partial_{z_k}u=-2\sqrt{q_k}m u,\qquad
 \partial_{z_k}v_*=-\sqrt{q_k}(ru+mv_*).
 \tag{NH18}
\]
Since \(r\le1\), \(|m|\le1\), and \(q_k\le\rho\) on an active observed root,
\[
 |\partial_{z_k}W_*|
 \le\sqrt{q_k}(5\|u\|^2+3\|v_*\|^2)
 \le5\rho^{3/2}d,\qquad
 \|\nabla_zW_*\|\le\sqrt{89}\rho^{3/2}d\le10\rho^{3/2}d.
 \tag{NH19}
\]
An unobserved root has no such derivative. The bound \(r\le1\) follows directly from \(\nu\cosh H_k\ge1\). In particular the root row has not been accidentally retained in \(s_{\rm out}\).

## 4. Closing the whole drift gradient in \(a_k\)

We use the elementary capped-log-curvature estimate already proved in RM30--31. If \(0<f\le f_0\) on Euclidean field coordinates and
\(\nabla^2\log f\succeq-LI\), then displacement by \(\nabla\log f/L\) gives
\[
 \|\nabla f\|^2\le2L f^2\log(f_0/f)
 \le (L/e)f_0^2\qquad(L>0).
 \tag{NH20}
\]
The last step maximizes \(x^2\log(1/x)\) on \(0<x\le1\), at \(x=e^{-1/2}\). A zero cap means that the nonnegative function is identically zero; \(L=0\) has the direct constant interpretation.

Every strictly positive source-spin covariance has
\(\nabla_z^2\log\operatorname{Cov}_h(Y,\sigma_i)\succeq-2\rho I\)
for any nonnegative source \(Y\) used here. To check this with the original law, use its finite positive current sum. Each summand has
\[
 \nabla_z^2\log r_C^2
 =2\{\operatorname{Cov}_{\Lambda\setminus C,h}(s)
                         -\operatorname{Cov}_{\Lambda,h}(s)\}
 \succeq-2\rho I .
\]
The log of a positive sum adds the PSD covariance of its component gradients. Deleted covariance is separately PSD; it need not be dominated by the full covariance. Zero covariance channels have zero current weight and are omitted from a logarithm.

In particular, \(D=w_k(v-r^2)\) is the original nonisolated positive current sum for the root-only source \(w_k\sigma_k\). Its RV cap is \(0\le D\le d_0v\le d_0\), without a source-adaptation assumption for that root-only source. NH20 gives
\[
 \|\nabla D\|\le\sqrt{2\rho/e}\,d_0.
\]
The covariance block of \((\sigma_k,s)\) gives
\(\|\nabla v\|=2|m|\|\operatorname{Cov}(\sigma_k,s)\|\le2\sqrt\rho\).
Using NH13 and NH19, and \(q_k\le\rho\),
\[
 \|\nabla K_D\|
 \le q_k\|\nabla D\|+2q_k\sqrt\rho D+10\rho^{3/2}D
 \le13\rho^{3/2}d_0 .
 \tag{NH21}
\]

For \(Y=X-w_k\sigma_k\), \(K_E\) in NH13 is a nonnegative sum of covariance products. Each positive product has log-Hessian at least \(-4\rho I\); the same positive-sum rule applies to \(K_E\). Separately, DSS bounds both factors at zero field, so \(K_E(h)\le K_E(0)\), and source adaptation gives the precise cap
\[
 \begin{split}
 K_E(0)
 &=q_ke_0+\sum_{i\ne k}q_i(E_0Y\sigma_i)G_{ik}\\
 &\le q_ke_0+\alpha\sum_{i\ne k}w_iG_{ik}
 =(\alpha+q_k)e_0 .
 \end{split}
 \tag{NH22}
\]
Here \(E_0Y\sigma_i\le F_i\); unobserved source sites remain in the last nonnegative source sum. Thus NH20 with \(L=4\rho\) yields
\[
 \|\nabla K_E\|\le2\sqrt{\rho/e}\,K_E(0)
 \le4\alpha\sqrt{\rho/e}\,e_0 .
 \tag{NH23}
\]
Combining NH21--23 with \(\rho\le\alpha\) and \(d_0+e_0=a\) proves NH6. There is no residual factor \(\sqrt{w_ka}\). If \(w_k=0\), the \(D\) part is identically zero; if \(d_0,e_0\), or \(K_E(0)\) vanish, their corresponding capped functions are zero and no logarithm is taken.

## 5. The actual Hessian integral and the original mean inside its square

Write \(g=\nabla_zA\), \(H=\nabla_z^2A\), and \(C_h=\operatorname{Cov}_h(s)\). Differentiating the exact equation \(\mathcal LA=-K\), not the inequality \(K\le bA\), gives
\[
 \mathcal Lg=-\nabla K-C_hg,\qquad
 \frac{d}{du}E\|g(h(u))\|^2
 =E\{\|H\|_{\rm HS}^2-2g\cdot\nabla K-2g^{\mathsf T}C_hg\}.
 \tag{NH24}
\]
This is the old finite filtering/Bochner mechanism. Finite bounded-spin derivatives justify Itô expectation and time integration. Zero-field spin flip gives \(g(0)=0\).

RM17 and RM30--32 supply
\[
 E\|g(h(T))\|^2\le4\rho a^2(1-e^{-bT}),\qquad
 E\int_0^T\|g(h(u))\|^2du\le a^2m_k(T).
\]
Integrate NH24. NH6 and Cauchy--Schwarz over time and the actual output law bound its cross term by
\(26\alpha\sqrt\rho\,a^2\sqrt{Tm_k(T)}\).
The covariance term is at most \(2\rho a^2m_k(T)\). This proves NH8. No Cauchy--Schwarz or Jensen step has moved the original \(Q_k\) average outside its square.

More explicitly, let
\[
 \mathsf B_C(h)=\operatorname{Cov}_h(s)
                 -\operatorname{Cov}_{\Lambda\setminus C,h}(s),
 \qquad d_C(h)=E_{\Lambda\setminus C,h}s-E_hs .
\]
Directly differentiating the same finite positive current formula gives
\[
 \nabla_z^2A_k(h)
 =-2F_kE_{Q_k}\!\left[
 R_C(h)^2\phi_k(C)
 \{\mathsf B_C(h)-2d_C(h)d_C(h)^{\mathsf T}\}\right].
 \tag{NH25}
\]
Accordingly the actual time integral of the squared HS norm of the bracketed **mean** is at most \(p_k^2/4\) times the bracket in NH8. The fields, \(R_C\), both moving terms and the outer output law are the original ones. No positive-semidefinite or entrywise sign is claimed for \(\mathsf B_C(h)\) at a mixed field.

For the original calibration \(\alpha=1,\rho\le1\), \(b_k\le2\) and
\(m_k(T)\le4T^2\). Hence the convenient all-finite-time consequence is
\[
 E\int_0^T\|\nabla_z^2A_k(h(u))\|_{\rm HS}^2du
 \le a_k^2(8T+52T^{3/2}+8T^2).
 \tag{NH26}
\]
This unoptimized polynomial is only a convenient consequence of the sharper NH8. The time integral naturally has a linear small-time term; no general \(O(T^2)\) Hessian integral is asserted.

## 6. Companion estimate for the full fourth tensor

Root proposed this separate companion after the nonisolated calculation. Retain \(c_k=\operatorname{Cov}_h(X,\sigma_k)\) without subtracting a singleton, and put
\[
 J_k(h)=\sum_iq_ic_i(h)C_{ki}(h).
\]
The old covariance filtering equation is \(\mathcal Lc_k=-J_k\).
Source adaptation and DSS give, at every real field,
\[
 0\le J_k\le\alpha c_k\le\alpha F_k,\qquad
 \|\nabla J_k\|\le\sqrt2\,\alpha\sqrt\rho\,F_k .
 \tag{NH27}
\]
For the gradient bound, the same positive covariance-product sum has log-Hessian at least \(-4\rho I\) and cap \(\alpha F_k\); NH20 gives the stronger squared constant \(4/e<2\). This is a different argument from a pointwise homogeneous upper bound on the fourth-tensor generator, which is not being asserted.

The nonnegative process \(c_k\) therefore satisfies
\(E[c_k(T)\mid\mathcal F_s]\ge e^{-\alpha(T-s)}c_k(s)\).
The capped-energy argument of MS16, and NH20 with \(L=2\rho\), now give
\[
 E\|\nabla c_k(T)\|^2\le4\rho F_k^2(1-e^{-\alpha T}),\qquad
 E\int_0^T\|\nabla c_k(u)\|^2du
 \le F_k^2 m_\alpha(T),
 \quad m_\alpha(T)=\min\{1-e^{-\alpha T},4\rho\psi_\alpha(T)\}.
\]
Apply NH24 with \((A,K)\) replaced by \((c_k,J_k)\). Since
\(\partial_{z_i z_j}c_k=\sqrt{q_iq_j}\kappa_{4,h}(X,\sigma_k,\sigma_i,\sigma_j)\),
\[
 \begin{split}
 E\int_0^T\sum_{i,j}q_iq_j
 |\kappa_{4,h(u)}(X,\sigma_k,\sigma_i,\sigma_j)|^2du
 \le F_k^2\bigl[
 4\rho(1-e^{-\alpha T})
 +2\sqrt2\,\alpha\sqrt{\rho Tm_\alpha(T)}
 +2\rho m_\alpha(T)\bigr].
 \end{split}
 \tag{NH28}
\]
There is no \(p_k^2\) factor in this full-tensor companion. It pays the full moving tensor only with an absolute source normalization.

## 7. Original Gaussian source and complete observation

Fix any real \(R\ge1\) in the prescribed critical free state on \(\mathbb Z^3\), and retain exactly
\[
 w_i=e^{-|i|^2/(2R^2)},\quad
 X=\sum_iw_i\sigma_i,\quad V=E_0X^2,\quad
 \lambda=(G*w)_0,\quad q_i=w_i/\lambda .
\]
DE/FD's original calibration gives \(F_i\le\lambda\), \(q_iF_i\le w_i\), and \(\rho\le1\). The parameters \(X,V,\lambda,q\) are never replaced by observed-domain or deleted-domain versions. In finite free boxes use the restriction of \(X\) and the same prescribed infinite-state \(q\), as in RM47.

Only fixed-\(R\) passages are required. RM47 already identifies the original full-component \(Q_{X,k}\), the finite-hole tilted expectations
\(R_C(h)=\mu^f_{\mathbb Z^3\setminus C}(e^{h\sigma})/\mu^f(e^{h\sigma})\),
and their finite-box limits for \(h\in\ell^1\). It preserves the full-source conditional root law, not a fresh-spin law substituted after current selection. Its common product-Wiener reference has actual terminal density
\[
 L_T=e^{-T\sum_iq_i/2}\,\mu^f(e^{h(T)\sigma}).
\]
Since \(\sum_i\sqrt{q_i}<\infty\), RM47's exponential path envelope is integrable to every fixed finite power. That existing construction is used here; no infinite partition quotient is introduced.

For each fixed finite pair of derivative indices, the normalized tilted moments and singleton factors identify the limit of the finite Hessian in NH25. Equivalently use the original complete-component convergence before differentiating the finite-hole tilted expectations; the \(Q_k\) mean is identified before taking its square. These are second field derivatives of bounded fixed-\(R\) spin/source moments, with the same summable field/source tails used in RM47.

For clarity, an upper bound needs no countable stochastic differential equation or strong convergence of stochastic integrals. On the common Wiener reference apply Fatou to the nonnegative functions
\[
 L_{H,I,T}\int_0^T
 \sum_{(i,j)\in E_{\rm fin}}
 |(\nabla_z^2A^{H,I}_k(h(u)))_{ij}|^2du
\]
for a fixed finite index set \(E_{\rm fin}\), first exhausting free spin boxes at fixed observations. The terminal densities converge by the RM47 envelope, and the fixed-coordinate Hessians converge as just specified. Next exhaust the observation coordinates in the same reference space. Fatou passes the upper bound; monotone convergence of the nonnegative coordinate sums constructs the complete HS integral. The same argument applies to \(c_k\). Finally sum over finite root sets and increase them. These steps prove NH8 and NH28 for the actual complete observation without reversing Fatou or changing the output law.

The retained original source inequality
\[
 \sum_kq_ka_k^2\le\sum_kq_kF_k^2
 \le\sum_kw_kF_k=V
\]
therefore gives the two complete-observation consequences
\[
 \boxed{\quad
 \frac1V E\int_0^T\sum_kq_k\|\nabla_z^2A_k(h(u))\|_{\rm HS}^2du
 \le8T+52T^{3/2}+8T^2 ,
 \quad}
 \tag{NH29}
\]
\[
 \boxed{\quad
 \frac1V E\int_0^T\sum_{k,i,j}q_kq_iq_j
 |\kappa_{4,h(u)}(X,\sigma_k,\sigma_i,\sigma_j)|^2du
 \le4T+4T^{3/2}+4T^2 .
 \quad}
 \tag{NH30}
\]
For NH30, set \(\alpha=1\) in NH28 and use
\(1-e^{-T}\le T\) and \(m_\alpha(T)\le2T^2\).
All constants hold for every fixed real \(R\ge1\) and every finite \(T\ge0\). No uniform-in-\(R\) rate of current convergence, field approximation, or likelihood convergence is asserted.

## 8. An absolute bound for PM's actual moving-source family

This corollary concerns the specific terminal-dependent sources in old PM17--19. Begin on a finite graph satisfying NH1 with \(\alpha=1\) and \(\rho\le1\), and fix \(0<T<1\). Let
\[
 \mathsf A=(E_0s_is_j)_{i,j\in I_*},\quad
 f=(E_0Xs_i)_{i\in I_*},\quad
 b_T=(I+T\mathsf A)^{-1}f,\quad
 Y_0=X-Tb_T\cdot s,\quad
 Y_u=X-(T-u)b_T\cdot s
     =(1-u/T)Y_0+(u/T)X .
 \tag{NH31}
\]
Extend \(b_T\) by zero to \(I\setminus I_*\). The covariance matrix is block diagonal across independent source-free components and \(f=0\) on them, so this is exactly the original full-observation resolvent applied to its original \(f\); it changes neither the source nor the record. Here \(u\) is time, and both endpoint sources \(Y_0,X\) are fixed observables for the entire interval. PM17's grouped resolvent proof on \(I_*\) gives the deterministic coefficient bounds
\((1-T)w\le w_{Y_0}\le w\).
Consequently \(F_{Y_0,i}\) lies between \((1-T)F_i\) and \(F_i\), its source-active block is unchanged, and
\[
 q_iF_{Y_0,i}\le q_iF_i\le w_i
 \le\gamma w_{Y_0,i},\qquad \gamma=(1-T)^{-1}.
\]
The covariance operator, rates and actual observation law are the original ones. Applying NH28 to a different observable does not change that law.

For any fixed endpoint \(Y\) with adaptation constant \(\eta\) and \(F_{Y,i}\le F_i\), NH28 and \(\rho\le1\) give
\[
 E\int_0^T\sum_{i,j,k}
 |\kappa_{4,h(u)}(Y,s_i,s_j,s_k)|^2du
 \le V\Phi_\eta(T),\qquad
 \Phi_\eta(T)=4\eta T+4\eta^{3/2}T^{3/2}+4\eta T^2 .
\]
Indeed \(m_\eta(T)\le2\eta T^2\), and the root sum is bounded using
\(\sum_kq_kF_{Y,k}^2\le\sum_kq_kF_k^2\le V\).
The normalization is the original \(V\), not the variance of \(Y\).
At each time and actual output, source linearity and convexity of the tensor norm squared give
\[
 \|\kappa_4(Y_u,s,s,s)\|_{\rm HS}^2
 \le(1-u/T)\|\kappa_4(Y_0,s,s,s)\|_{\rm HS}^2
       +(u/T)\|\kappa_4(X,s,s,s)\|_{\rm HS}^2 .
\]
No order between mixed-field cumulants is used. Multiplying by \(u^2\le T^2\), integrating, and retaining the old \(3/(6VT^3)\) normalization proves
\[
 \boxed{\quad
 \overline{\mathcal Q}_4(T;I)
 :=\frac1{2VT^3}\int_0^T u^2
 E\|\kappa_{4,h(u)}(Y_u,s,s,s)\|_{\rm HS}^2du
 \le\frac{\Phi_\gamma(T)+\Phi_1(T)}{2T}
 =2\{(\gamma+1)(1+T)+(\gamma^{3/2}+1)\sqrt T\}.
 \quad}
 \tag{NH32}
\]
For the original Gaussian source, first keep \(R,T,I\) fixed and use PM's existing free-box convergence of the bounded source, covariance matrix, resolvent and finite output mixture, always with the original \(\lambda_R\). This passes NH32 to every finite window \(I\) in the infinite spin state. Along any observation exhaustion the window-dependent \(b_{T,I}\) and endpoint source remain inside each PM budget. Its lower limit is bounded by the same right side. No budget convergence, exchange of lower limit with time integration, or substitution by a complete-record tensor is required. For \(0<T\le\tau<1\), replacing \(\gamma,T\) by \((1-\tau)^{-1},\tau\) gives a finite scale-independent **absolute** bound. The bound tends to \(4\) as \(T\downarrow0\), not to a multiple of the possibly small \(J_3(R)\).

## 9. Scope, degeneracies and the remaining relative gap

If \(F_k=0\), all undivided source-root functions and their derivatives are zero; no \(Q_k\) with a zero denominator is defined. If \(w_k=0<F_k\), NH1 forces \(q_k=0\), and only the \(E\) source part remains. If \(a_k=0\), the NH3 cap makes \(A_k,K_k\) and their derivatives identically zero. Zero \(d_0,e_0,K_E(0)\) were treated without logarithms. If \(\rho=0\), all effective observation directions vanish; all derivative budgets are zero. Repeated physical labels in the displayed cumulants remain repeated occurrences. No step requires distinct pins, a positive observation rate at the root, a forest, or a nonzero probability for an excluded channel.

NH25--26 pay the nonisolated moving Hessian with the event probability squared, and NH28--30 pay a full actual fourth-tensor time integral with the original \(V\). These are finite-positive-time statements, not additional registrations of the old nonpositive initial slope. The Bochner identity and capped-score device themselves are old mechanisms; the two-row variance and source-sensitive drift-gradient payment are the new nonisolated step, and NH27 supplies the simpler full-source companion.

Neither \(a_k^2\) nor \(\sum_kq_kF_k^2\) has been bounded here by a scale-independent multiple of the initial fourth energy \(T_0=6VJ_3(R)\). Consequently NH29--32 do not prove the initial-Gram-relative RP5 budget, PF18, PM22, or CV28. NH32 pays PM's cumulative quantity absolutely, whereas PM22 asks for its upper bound proportional to \(J_3(R)\). The present results do not reduce FD/CV's existing normalized additive upper remainder \(2t\) merely by substitution. The root mark remains exactly \(\phi_k=\mathbf1_{\{C\ne\{k\}\}}\); no assertion for arbitrary current marks or a fixed-component likelihood bound is being made. A positive critical amplitude, a fixed pure-power normalization and the unique full non-Gaussian conformal scaling limit remain separate open requirements.

The direct old inputs and actual reading boundaries are recorded in the accompanying source JSON. The new proof uses DSS only through its already read arbitrary-real-field covariance theorem, finite positive current formulas already attributed to NW/NL/MS/RV/RM, and the old filtering generator. It does not use CJN higher-cumulant monotonicity, a Nishimori spin-glass theorem, posterior source-Gram positivity, a Taylor series at zero, a program, an enumeration, a numerical model, or an independent replica observation law.
