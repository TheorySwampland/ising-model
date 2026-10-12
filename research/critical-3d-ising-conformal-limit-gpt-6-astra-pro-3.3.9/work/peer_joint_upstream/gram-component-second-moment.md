# Second component-mass moments under the original initial Gram measure

2026-10-09 UTC. Ising 3.3.5, development 41. Authors: complex_strip_author and root. Root supplied the cross-moment consequence of GM7 and the direction toward same-component moments under the original initial Gram measure. Complex_strip_author derived the fourth-field-derivative positive extraction and the same-component second-moment bound, including the source fees below. Root supplied a substantive handcheck of the extraction, the two auxiliary sources and the 28/14 constants. Same_component_moment_check41 supplied an author-side partial handcheck of these calculations and the new primary-source premise; it did not read this final manuscript/source pair and supplies no independent review vote.

For every finite zero-field ferromagnet and unchanged nonnegative full source with \(qF\le w\) and a nonzero initial source tensor, the original auxiliary Gram measure satisfies
\[
 E_{\Pi_0}q(C)^2,\ E_{\Pi_0}q(D)^2\le14,\qquad
 E_{\Pi_0}q(C)q(D)\le4,\qquad
 E_{\Pi_0}(q(C)+q(D))^2\le36.
\]
The same-component conclusion explicitly adopts the \(k=2\) case of Camia--Jiang--Newman Theorem 1 as a new external premise. These are dimension-independent **initial-measure** moment bounds. The positive-time joint posterior kernel, complete-observation relative budget and original three-dimensional non-Gaussian conformal full scaling-limit problem remain **OPEN**. This author candidate is excluded from natural publication 32 and requires its own complete nonauthor review before adoption.

## 1. Original model, active block and the two auxiliary sources

Keep a finite loopless graph \(\Lambda\), finite pair couplings \(J_e\ge0\), and its zero-field Ising law. Retain
\[
 X=\sum_xw_x\sigma_x,\quad w_x\ge0,\quad
 G_{ij}=E_0\sigma_i\sigma_j,\quad F_i=E_0X\sigma_i,\quad
 V=E_0X^2,\quad q_i\ge0,\quad q_iF_i\le w_i .
 \tag{HM1}
\]
For the original Gaussian-source application the rates remain \(q_i=w_i/\lambda_R\); neither that choice nor the original full \(V\) is changed. No degree, acyclicity or observation-count bound is imposed.

Put \(I=\{i:q_i>0\}\) and \(I_{\rm src}=\{i:q_i>0,F_i>0\}\). Unless expressly stated otherwise, weighted indices and their sums run over \(I_{\rm src}\). Define
\[
 D_q=\operatorname{diag}(q),\quad s_i=\sqrt{q_i}\sigma_i,\quad A_{ij}=E_0s_is_j,\quad
 f_i=E_0Xs_i=\sqrt{q_i}F_i>0,\quad \rho=\|A\|_{\rm op}.
\]
This is the same source-active block as GM1--2. Indeed \(G_{ij}>0\) exactly within each connected component of strictly positive couplings: a positive-edge path supplies a positive high-temperature-expansion term, and distinct components factor. A vertex with \(F_i=0\) belongs to a component with no positive source weight. Every real-field law still factors across that component. A cumulant containing one full \(X\) and a pin from it is zero, and deleting a source-root component leaves its law unchanged. Thus its rows of every deletion difference below vanish. Zero-rate rows vanish after weighting. This restricts matrix notation, not the prior, full source, variance or actual experiment.

Adaptation gives \(Af\le f\). Since \(A\) is symmetric and entrywise nonnegative, the weighted Schur estimate gives \(\rho\le1\). Explicitly,
\[
 (Af)_i=\sqrt{q_i}\sum_jG_{ij}q_jF_j\le\sqrt{q_i}F_i=f_i;
\]
applying \(2|v_iv_j|\le v_i^2f_j/f_i+v_j^2f_i/f_j\) to \(|v^{\mathsf T}Av|\) proves the asserted norm bound.

Set
\[
 \mathfrak a_{kij}=-\kappa_{4,0}(X,s_k,s_i,s_j),\qquad
 P_{kmij}=-\kappa_{4,0}(s_k,s_m,s_i,s_j),\qquad
 T_0=\|\mathfrak a\|_{\rm HS}^2 .
\]
Both arrays are entrywise nonnegative by the old zero-field fourth-cumulant sign, with every repeated physical label allowed. Introduce only for the proof the deterministic observables
\[
 X_1=\sum_m f_ms_m=\sum_mq_mF_m\sigma_m,\qquad
 X_2=\sum_m(Af)_ms_m
     =\sum_mq_m[G(qF)]_m\sigma_m,
\]
and their negative fourth tensors
\[
 \mathfrak b_{kij}=\sum_mf_mP_{mkij},\qquad
 \mathfrak b_{2,kij}=\sum_m(Af)_mP_{mkij}.
\]
For indices outside the weighted block, interpret the auxiliary physical coefficients as zero. Their pointwise comparisons are
\[
 0\le qG(qF)\le qF\le w,\qquad
 0\le\mathfrak b_2\le\mathfrak b\le\mathfrak a,\qquad
 \rho\le1.
 \tag{HM2}
\]
The first inequality uses \(G(qF)\le Gw=F\) before multiplying by \(q\). The tensor comparison follows by source linearity through the nonnegative kernel
\(-\kappa_{4,0}(\sigma_x,s_k,s_i,s_j)\), term by term. In particular the second source does not introduce an unpaid new source norm. Neither auxiliary observable replaces \(X\) or \(V\).

For a three-tensor \(v\), let \(A^{(r)}v\) mean \(A\) acting on its \(r\)-th index and put \(\mathscr A=A^{(1)}+A^{(2)}+A^{(3)}\). On the Hilbert--Schmidt space,
\(\|A^{(r)}v\|\le\rho\|v\|\) and
\(\|A^{(r)}A^{(s)}v\|\le\rho^2\|v\|\), including \(r=s\).

## 2. The unchanged component law and its two old identities

Use the original source-plus-vacuum complete union root component of RP, not a single current's marked odd component. For \(U\subseteq\Lambda\), use
\[
 Z_U(h)=2^{-|U|}\sum_{\sigma_U}
 \exp\{\sum_{e\subset U}J_e\sigma_e+\sum_{i\in U}h_i\sigma_i\},
 \qquad Z_\varnothing=1.
\]
Let \(W_{xk}(C)\) sum the weights of two currents on the induced graph \(C\), with parity sources \((\{x\}\triangle\{k\},\varnothing)\), complete union connected on \(C\), and both marked endpoints retained. A current weight is \(\prod_eJ_e^{n_e}/n_e!\). The repeated endpoint retains its marked root, so \(W_{kk}(\{k\})=1\). With \(M_{X,k}(C)=\sum_xw_xW_{xk}(C)\), put
\[
 \alpha_C=\frac{Z_{\Lambda\setminus C}(0)}{Z_\Lambda(0)},\quad
 Q_k(C)=\frac{M_{X,k}(C)\alpha_C^2}{F_k},\quad
 R_C(h)=\frac{Z_{\Lambda\setminus C}(h)/Z_\Lambda(h)}{\alpha_C}.
\]
The original partition decomposition normalizes \(Q_k\). The letter \(\alpha_C\) denotes the old RP quantity \(a_C\); it is renamed only to distinguish it from the tensor \(\mathfrak a\).

Extend complement observables by zero on \(C\). Let \(B_{C,h}\) be the full covariance minus this extended complement covariance, and let \(\delta^C(h)\) be the corresponding mean difference. At zero field,
\[
 \mathsf B_C=\sqrt{D_q}\,B_{C,0}\sqrt{D_q},\qquad
 M_C=q(C)=\sum_{i\in C\cap I}q_i=\operatorname{tr}\mathsf B_C .
\]
The matrix \(\mathsf B_C\) is entrywise nonnegative, and
\((\mathsf B_C)_{ii}=q_i\mathbf1_{\{i\in C\}}\). No positive-semidefinite deletion order is assumed. A component of positive \(Q_k\) weight stays within the positive-coupling connected component of a marked positive source. Its mass \(q(C)\) therefore equals the trace on \(I_{\rm src}\), even when rates on unrelated source-free components are arbitrarily large.

RP1 at zero and RP3 give
\[
 \mathfrak a_k=2f_kE_{Q_k}\mathsf B_C,\quad
 g_k(C,D)=\langle\mathsf B_C,\mathsf B_D\rangle_{\rm HS},\quad
 \Pi_0(k,C,D)=\frac{4f_k^2}{T_0}Q_k(C)Q_k(D)g_k(C,D).
 \tag{HM3}
\]
All sums use ordered physical labels with repetitions. An active root has
\(\mathfrak a_{kkk}=2q_k^{3/2}F_k>0\), \(V\ge F_k^2>0\), and
\(g_k(C,D)\ge q_k^2>0\). Thus \(T_0>0\) and HM3 is a probability measure. Its normalization retains the square of the \(Q_k\) mean. If there is no active root, the one-source tensor vanishes at every real field and neither \(\Pi_0\) nor a ratio by \(T_0\) is formed.

For finite field differentiation take \(z\in\mathbb R^{I_{\rm src}}\), with physical field \(h_i=\sqrt{q_i}z_i\) on that block and zero elsewhere, and set
\[
 d_C(z)=\sqrt{D_q}\,\delta^C(h),\quad
 C(z)=\operatorname{Cov}_h(s),\quad r(z)=\operatorname{Cov}_h(X,s).
\]
All these weighted arrays are restricted as above. The old all-real-field RP8, multiplied by the fixed zero-field factor \(f_k\), is exactly
\[
 f_kE_{Q_k}\!\left[R_C(z)^2\{M_C-\|d_C(z)\|^2\}\right]
       =(C(z)r(z))_k .
 \tag{HM4}
\]
Neither \(f_k\) nor \(Q_k\) is differentiated as a field-dependent normalizer. The old twice-differentiated identity GM7 is
\[
 2f_kE_{Q_k}[M_C\mathsf B_C+\mathsf B_C^2]
       =(A^{(1)}\mathfrak a+\mathfrak b)_k.
\]
It follows from HM4 by two field derivatives: the two second derivatives on the left are \(-2\mathsf B_C\) and \(-2\mathsf B_C^2\); those on the right are \(-\mathfrak a\) and \(-P\). We reuse this old identity without counting its proof as new.

## 3. The cross-moment consequence of GM7

For an active pair define
\[
 U_C=M_C\mathsf B_C+\mathsf B_C^2,\qquad
 \mathcal K(C,D)=
  \frac{\langle\mathsf B_C^2,\mathsf B_D\rangle_{\rm HS}}{g_k(C,D)}\ge0 .
\]
Under \(Q_k\otimes Q_k\), the two components are independent before the explicit Gram weighting. Expanding \(\langle U_C,U_D\rangle\) and using GM7 gives the exact identity and estimate
\[
 \begin{aligned}
 E_{\Pi_0}\!\left[
 M_CM_D+M_C\mathcal K(D,C)+M_D\mathcal K(C,D)
 +\frac{\langle\mathsf B_C^2,\mathsf B_D^2\rangle_{\rm HS}}{g_k(C,D)}
 \right]
 &=\frac{\|A^{(1)}\mathfrak a+\mathfrak b\|_{\rm HS}^2}{T_0}\\
 &\le(\rho+1)^2\le4 .
 \end{aligned}
 \tag{HM5}
\]
Every displayed term is entrywise nonnegative. In particular \(E_{\Pi_0}M_CM_D\le(\rho+1)^2\). The orientation of the mixed terms is fixed by the expansion: \(M_C\) multiplies \(\langle\mathsf B_C,\mathsf B_D^2\rangle/g\). This cross moment alone does not bound \(E_{\Pi_0}M_C^2\).

## 4. New external premise: fourth-Ursell deletion monotonicity

Camia, Jiang and Newman, *Monotonicity of Ursell functions in the Ising model*, [arXiv:2207.12247v2, Theorem 1](https://arxiv.org/html/2207.12247v2), prove for finite zero-field ferromagnetic pair interactions that
\((-1)^{k-1}\kappa_{2k}\) is nondecreasing in each coupling. The theorem expressly permits repeated pins. Here we adopt **only \(k=2\)**, namely monotonicity of \(-\kappa_4\). The defining model and theorem at rendered lines 41--70 were personally read; the Section 4 reduction and repeated-pin argument at 629--714 were also read. The complete combinatorial proof in Sections 2--3 is not claimed to have been independently reverified.

For fixed \(C\), define the weighted deletion difference
\[
 D_C^{(4)}(a,b,c,d)
 =-\kappa_{4,0}^{\Lambda}(s_a,s_b,s_c,s_d)
  +\kappa_{4,0}^{\Lambda\setminus C}
      (\widetilde s_a,\widetilde s_b,\widetilde s_c,\widetilde s_d)
 \ge0 .
 \tag{HM6}
\]
There are two distinct reasons for this sign. If every pin lies outside \(C\), lower every coupling touching \(C\), including its internal couplings, to zero. The outside marginal then equals the induced complement law, and the stated coupling monotonicity proves HM6. If at least one pin lies in \(C\), one argument of the zero-extended complement cumulant is identically zero. Its cumulant is zero, and the old full-model fourth-cumulant sign proves HM6.

The second case must not be replaced by a claim that all independent-spin fourth cumulants vanish. With four copies of the same deleted weighted spin the full cumulant is \(-2q_i^2\) and \(D_C^{(4)}(i,i,i,i)=2q_i^2\). We do not use Remark 1's unqualified zero-coupling-vanishing sentence for repeated pins. We also do not adopt the paper's broader-spin extension, all-order sign assertion or any positive-field monotonicity.

## 5. Four field derivatives retain a positive same-component mass

For this section abbreviate \(\mathsf B_C\) by \(B\), \(D_C^{(4)}\) by \(D\), and \(M_C\) by \(M\). Put
\[
 H(z)=R_C(z)^2,\qquad L(z)=M-\|d_C(z)\|^2,\qquad E=B^2 .
\]
All derivatives in this section are evaluated at \(z=0\). If \(\phi=\log R_C\), then \(\phi_a=-d_{C,a}\), \(\phi_{ab}=-B_{ab}\) and \(\phi_{abcd}=D_{abcd}\). Global spin flip makes \(H,L\) even and \(d_C\) odd. Thus
\[
 \begin{gathered}
 H(0)=1,\quad H_{ab}=-2B_{ab},\\
 H_{abcd}=2D_{abcd}
       +4(B_{ab}B_{cd}+B_{ac}B_{bd}+B_{ad}B_{bc}),\\
 d_{C,u,a}=B_{ua},\qquad d_{C,u,abc}=-D_{uabc},\\
 L(0)=M,\quad L_{ab}=-2E_{ab},\\
 L_{abcd}=2\sum_u
 (B_{ua}D_{ubcd}+B_{ub}D_{uacd}
  +B_{uc}D_{uabd}+B_{ud}D_{uabc}) .
 \end{gathered}
 \tag{HM7}
\]
These are derivatives of the same finite partition ratios, rather than a change of component law. Finitely many possible sets \(C\) make their interchange with \(E_{Q_k}\) harmless.

For each labelled pair of final derivative slots \(\ell,\ell\), the full nonzero Leibniz expansion is
\[
 \begin{aligned}
 \partial_i\partial_j\partial_\ell^2(HL)(0)
 ={}&M(2D_{ij\ell\ell}+4B_{ij}B_{\ell\ell}
                         +8B_{i\ell}B_{j\ell})\\
 &+2\sum_u(B_{ui}D_{uj\ell\ell}
          +B_{uj}D_{ui\ell\ell}+2B_{u\ell}D_{uij\ell})\\
 &+4(B_{ij}E_{\ell\ell}+B_{\ell\ell}E_{ij}
              +2B_{i\ell}E_{j\ell}+2B_{j\ell}E_{i\ell}).
 \end{aligned}
\]
Every term is nonnegative by HM6 and entrywise nonnegativity of \(B\) and \(E=B^2\). The last line includes all six ways to distribute the four labelled derivatives as two on each factor. With \(\Delta=\sum_\ell\partial_{z_\ell}^2\), retain only \(4MB_{ij}B_{\ell\ell}\) and use \(\operatorname{tr}B=M\):
\[
 \boxed{\quad
 \partial_i\partial_j\Delta
    [R_C^2(M_C-\|d_C\|^2)](0)
       \ge4M_C^2\,\mathsf B_C(i,j).
 \quad}
 \tag{HM8}
\]
The calculation counts derivative occurrences, so \(i=j\), \(i=\ell\), and four identical physical labels all obey the same formula and constants.

## 6. The repeated-spin sixth identity and fixed-matching fourth bound

The following identity is proved here by finite differentiation and needs no higher-order external theorem. Let \(Y_1,\ldots,Y_4\) be odd linear spin observables, allowing one of them to be the full \(X\). Repetitions are allowed. In the joint log moment generating function \(K\), give each \(Y_\nu\) an independently labelled auxiliary direction and give \(s_\ell\) another direction. Since \(s_\ell^2=q_\ell\) identically,
\[
 \partial_\ell^2K+(\partial_\ell K)^2=q_\ell.
\]
Four auxiliary derivatives at zero leave only the \(1+3\) and \(3+1\) distributions between the two first-derivative factors, because odd cumulants vanish. Therefore
\[
 \kappa_{6,0}(Y_1,Y_2,Y_3,Y_4,s_\ell,s_\ell)
 =-2\sum_{\nu=1}^4
       \operatorname{Cov}_0(Y_\nu,s_\ell)
       \kappa_{4,0}(Y_1,\ldots,\widehat Y_\nu,\ldots,Y_4,s_\ell).
 \tag{HM9}
\]
The two-auxiliary-derivative version also gives
\[
 \mathfrak a_{m\ell\ell}=2f_\ell A_{m\ell},\qquad
 P_{km\ell\ell}=2A_{k\ell}A_{m\ell}.
\]
There is no observation-time series in this argument.

We also use the already paid fixed-matching zero-field estimate
\[
 0\le P_{kmij}\le2A_{km}A_{ij}.
\]
Indeed apply RP1 at zero to the one-spin source \(s_m\), root \(k\). The resulting component formula is \(P_{kmij}=2A_{km}E_Q\mathsf B_C(i,j)\), and \(0\le\mathsf B_C(i,j)\le A_{ij}\) follows from the zero-field complement comparison. If \(A_{km}=0\), the unnormalized nonnegative component channel is zero, hence so is \(P_{kmij}\); no normalized law dividing by zero is needed. This argument applies to any chosen matching and includes all repeated labels.

Tracing HM9 in \(\ell\), and using the exact definitions of both auxiliary sources, now gives
\[
 \begin{aligned}
 \sum_\ell\kappa_{6,0}(X,s_m,s_i,s_j,s_\ell,s_\ell)
       &=2(\mathfrak b+\mathscr A\mathfrak a)_{mij},\\
 \sum_{m,\ell}f_m
       \kappa_{6,0}(s_k,s_m,s_i,s_j,s_\ell,s_\ell)
       &=2(\mathscr A\mathfrak b+\mathfrak b_2)_{kij}.
 \end{aligned}
 \tag{HM10}
\]
The second line contains precisely the second source from HM2: its special term is
\(\sum_\ell(Af)_\ell P_{\ell kij}=\mathfrak b_{2,kij}\). It is not estimated by an unweighted trace.

## 7. Full source fee for the fourth derivative of \(Cr\)

Define the three-tensor
\[
 \Gamma_{kij}=\partial_i\partial_j\Delta(C(z)r(z))_k\big|_{z=0}.
\]
Both \(C,r\) are even functions of the entire field. Their product derivative has only the \(0+4\), \(4+0\), and \(2+2\) distributions. Write the respective contributions as \(\Gamma^{(1)},\Gamma^{(2)},\Gamma^{(3)}\).

HM10 yields
\[
 \begin{aligned}
 \Gamma^{(1)}&=2A^{(1)}(\mathfrak b+\mathscr A\mathfrak a),
 &\|\Gamma^{(1)}\|&\le2\rho(1+3\rho)\|\mathfrak a\|,\\
 \Gamma^{(2)}&=2(\mathscr A\mathfrak b+\mathfrak b_2),
 &\|\Gamma^{(2)}\|&\le2(1+3\rho)\|\mathfrak a\|.
 \end{aligned}
\]
The complete \(2+2\) contribution is
\[
 \Gamma^{(3)}_{kij}
 =\sum_{m,\ell}
 \{P_{kmij}\mathfrak a_{m\ell\ell}
   +P_{km\ell\ell}\mathfrak a_{mij}
   +2P_{kmi\ell}\mathfrak a_{mj\ell}
   +2P_{kmj\ell}\mathfrak a_{mi\ell}\}.
\]
The first two terms have exact expressions and the other two have entrywise upper bounds:
\[
 \begin{aligned}
 \sum_{m,\ell}P_{kmij}\mathfrak a_{m\ell\ell}
       &=2\mathfrak b_{2,kij}\le2\mathfrak a_{kij},\\
 \sum_{m,\ell}P_{km\ell\ell}\mathfrak a_{mij}
       &=2((A^2)^{(1)}\mathfrak a)_{kij},\\
 2\sum_{m,\ell}P_{kmi\ell}\mathfrak a_{mj\ell}
       &\le4(A^{(1)}A^{(2)}\mathfrak a)_{kij},\\
 2\sum_{m,\ell}P_{kmj\ell}\mathfrak a_{mi\ell}
       &\le4(A^{(1)}A^{(3)}\mathfrak a)_{kij}.
 \end{aligned}
 \tag{HM11}
\]
For example the third line applies the fixed matching
\(P_{kmi\ell}\le2A_{km}A_{i\ell}\), and uses symmetry of the three observed slots of \(\mathfrak a\). The corresponding matching in the fourth line uses \(A_{j\ell}\). Thus
\(\|\Gamma^{(3)}\|\le(2+10\rho^2)\|\mathfrak a\|\).
All entries of these three contributions are nonnegative. Combining the three bounds gives
\[
 \boxed{\quad
 \|\Gamma\|_{\rm HS}
 \le\{2\rho(1+3\rho)+2(1+3\rho)+2+10\rho^2\}
                 \|\mathfrak a\|_{\rm HS}
 =(4+8\rho+16\rho^2)\|\mathfrak a\|_{\rm HS}
 \le28\|\mathfrak a\|_{\rm HS}.
 \quad}
 \tag{HM12}
\]
Every factor of \(A\) acts on a tensor leg. There is no observation-count factor, covariance trace replacement, or use of a pointwise positive-time homogeneous generator estimate.

## 8. The same-component second moment under \(\Pi_0\)

Define an entrywise nonnegative tensor
\[
 \mathfrak c_{2,k}=2f_kE_{Q_k}[M_C^2\mathsf B_C].
\]
Apply \(\partial_i\partial_j\Delta\) to HM4, and use HM8. The result is the entrywise comparison \(\Gamma\ge2\mathfrak c_2\). Original independence under \(Q_k\otimes Q_k\) before Gram weighting gives exactly
\[
 \begin{aligned}
 E_{\Pi_0}M_C^2
 &=\frac4{T_0}\sum_kf_k^2
       \langle E_{Q_k}[M_C^2\mathsf B_C],E_{Q_k}\mathsf B_D\rangle\\
 &=\frac{\langle\mathfrak a,\mathfrak c_2\rangle}{T_0}\\
 &\le\frac{\|\Gamma\|_{\rm HS}}{2\|\mathfrak a\|_{\rm HS}}
 \le2+4\rho+8\rho^2\le14.
 \end{aligned}
 \tag{HM13}
\]
Here the first inequality uses entrywise nonnegativity to get
\(\|\mathfrak c_2\|\le\|\Gamma\|/2\), followed by Cauchy--Schwarz. At no point is
\(\|E_{Q_k}\mathsf B_C\|^2\) replaced by \(E_{Q_k}\|\mathsf B_C\|^2\). The sum over the original roots is essential; this is not a rootwise conditional \(\Pi_0\) estimate.

Symmetry in \(C,D\) gives the same bound for \(M_D^2\). Together with HM5,
\[
 \boxed{\quad
 E_{\Pi_0}(M_C+M_D)^2
 \le2(2+4\rho+8\rho^2)+2(\rho+1)^2
 =6+12\rho+18\rho^2\le36.
 \quad}
 \tag{HM14}
\]
In particular \(\|M_C+M_D\|_{L^2(\Pi_0)}\le6\), and the elementary upper-tail bound is
\(\Pi_0(M_C+M_D\ge L)\le36/L^2\) for \(L>0\). The constants are uniform in finite graph size, couplings and the number of observed vertices under HM1. This supplies a second moment, not an exponential moment or an all-order moment recursion.

## 9. The remaining actual positive-time kernel

Keep the same full original experiment
\[
 Y_i(t)=\sqrt{tq_i}\sigma_i+Z_i,\qquad
 h_i(t,y)=\sqrt{tq_i}y_i,\qquad i\in I,\ t\ge0,
\]
with independent standard Gaussian noises independent of the same original spin sample. On the common space \(\mathbb R^I\), let \(\varphi_I\) be the standard Gaussian density. The actual output density and the old zero-signal deleted-output density are, with respect to the same Lebesgue measure,
\[
 p_t(y)=\varphi_I(y)e^{-t\sum_Iq_i/2}
                \frac{Z_\Lambda(h(t,y))}{Z_\Lambda(0)},\qquad
 p_{C,t}^0(y)=\varphi_I(y)e^{-t\sum_{I\setminus C}q_i/2}
                \frac{Z_{\Lambda\setminus C}(h(t,y))}
                     {Z_{\Lambda\setminus C}(0)} .
\]
The second density uses the induced-complement signal and pure noise on \(C\); it does not replace the actual spin law or \(X\). The old ratio is
\(R_C(h(t,y))=e^{-tM_C/2}p_{C,t}^0(y)/p_t(y)\).
Set
\[
 \mathsf H_C(h)=\sqrt{D_q}
       \{B_{C,h}-2\delta^C(h)(\delta^C(h))^{\mathsf T}\}\sqrt{D_q},
 \quad
 \mathcal Q_4(t)=\frac1{6V}
 E\sum_{k,i,j\in I}\kappa_4(X,s_k,s_i,s_j\mid Y(t))^2,\quad
 J=\frac{T_0}{6V}.
\]
The exact old RP4--5 identity is
\[
 \frac{\mathcal Q_4(t)}J=E_{\Pi_0}\Psi_{k,C,D}(t),
\]
\[
 \Psi_{k,C,D}(t)=
 \frac{e^{-t(M_C+M_D)}}{g_k(C,D)}
 \int_{\mathbb R^I}\frac{[p_{C,t}^0(y)]^2[p_{D,t}^0(y)]^2}{p_t(y)^3}
       \langle\mathsf H_C(h(t,y)),\mathsf H_D(h(t,y))\rangle_{\rm HS}\,dy .
 \tag{HM15}
\]
This uses one actual output record. The denominator's third power remains after its one actual density factor cancels one of four likelihood-ratio factors. The kernel need not be nonnegative, although \(\Pi_0\) is a positive auxiliary measure.

HM13--14 pay initial mass moments under precisely this measure, improving the initial first-moment information of GM. They do not control the joint density quotient, the posterior Hessian/score contraction relative to \(g_k(C,D)\), or their cancellation in HM15 at any fixed positive strength. No original-component moment alone is treated as payment for that joint likelihood. No conclusion is drawn about a dimension-independent positive-time bound for \(\mathcal Q_4(t)/J\).

The finite proof differentiates fields only four times at zero. It assumes no convergent observation-time Taylor expansion, does not reuse the old initial dissipative slope as a new result, and supplies no infinite-volume or complete-observation passage of \(Q_k\) or \(\Pi_0\). Only new batch41 author artifacts are written; all older freezes, canonical files, other units and the remote remain unchanged by this author task. The original conformal scaling-limit goal remains OPEN.

## 10. Sources and adoption boundary

RP means this unit's original-root-pair manuscript, frozen as batch35-root-pair-budget-exploration.md and identical to the immutable natural-31 input work/root-pair-posterior-budget.md at commit 601aac3804579cd5739063b1ae66197deb2ac26f. Its RP1, RP3, RP8 and RP4--5 are used with their original normalizations. GM means the unchanged batch40-initial-gram-component-mass.md, especially GM1--7. Precise identities and actual read ranges are recorded in the companion source JSON.

The directed old-source lookup found an earlier limited reading of the CJN statement in PM's final source note, but that note expressly did not adopt it to pay a posterior estimate. HM6 is therefore listed as an explicit new external premise for this proof. No global priority claim is made for any identity or moment bound. HM5 is a new consequence extracted here from the old GM7; the same-component inference HM8 plus HM12--13 is separately proved and uses HM6.

The final main/source pair has zero complete independent review votes at author freeze. Root's and the child's checks are author-side and do not transfer any older manuscript's review vote to development 41.
