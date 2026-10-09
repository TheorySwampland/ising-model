# Deletion-covariance fees retained by the fourth field derivative

2026-10-09 UTC. Ising 3.3.5, development 43. Author: root. Complex_strip_author supplied an author-side partial handcheck of the traced pure-matrix coefficients and the original Gram pairing. That check is not a complete independent review. This new candidate is excluded from natural publication33; the frozen GM40/HM41 manuscripts and their reviews remain unchanged.

The fourth-field-derivative proof of HM41 retains more than the same-component mass square. Under exactly the same original initial Gram law it also pays the squared Hilbert--Schmidt size of the deletion covariance, together with two explicit matrix contractions. This is a consequence of the already written complete HM derivative, with all additional retained terms displayed below. It supplies no positive-time posterior kernel theorem.

## 1. Fixed original finite model and initial measure

Use a finite loopless graph with finite pair couplings \(J_e\ge0\), its zero-field Ising law, and the unchanged full source and rates
\[
 X=\sum_x w_x\sigma_x,\quad w_x\ge0,\qquad
 F_i=E_0X\sigma_i,\quad V=E_0X^2,\qquad q_i\ge0,\quad q_iF_i\le w_i.
 \tag{DC1}
\]
The original Gaussian-source specialization retains \(q_i=w_i/\lambda_R\). Nothing changes the full \(X,V,q\) or the actual observation record. Work in the old source-active weighted block \(I_{\rm src}=\{i:q_i>0,F_i>0\}\), with \(s_i=\sqrt{q_i}\sigma_i\), \(f_i=E_0Xs_i>0\), \(A_{ij}=E_0s_is_j\), and \(\rho=\|A\|_{\rm op}\le1\). GM/HM's factorization proof for zero-source components and the explicit Schur estimate apply unchanged. This block convention does not remove those components from the original experiment.

Retain the original RP source-plus-vacuum complete-union root-component law \(Q_k\). Its partition normalization is unchanged; a repeated source/root endpoint retains its root. For a component \(C\), extend complement observables by zero on \(C\) and put
\[
 B_C=\sqrt{D_q}
 \bigl(\operatorname{Cov}_0^\Lambda-\operatorname{Cov}_0^{\Lambda\setminus C}\bigr)
 \sqrt{D_q},\qquad M_C=q(C)=\operatorname{tr}B_C,\qquad
 \tau_C=\operatorname{tr}(B_C^2)=\|B_C\|_{\rm HS}^2.
\]
Here \(B_C\) is the weighted matrix denoted \(\mathsf B_C\) in GM/HM. It is symmetric and entrywise nonnegative; its diagonal is \(q_i\mathbf1_{\{i\in C\}}\). No positive-semidefinite deletion order is used. The trace defining \(M_C\) equals the original component mass even if rates on unrelated source-free components are large.

Write
\[
 \mathfrak a_{kij}=-\kappa_{4,0}(X,s_k,s_i,s_j),\quad
 T_0=\|\mathfrak a\|_{\rm HS}^2,\quad
 g_k(C,D)=\langle B_C,B_D\rangle_{\rm HS},
\]
and retain exactly
\[
 \mathfrak a_k=2f_k E_{Q_k}B_C,\qquad
 \Pi_0(k,C,D)=\frac{4f_k^2}{T_0}Q_k(C)Q_k(D)g_k(C,D).
 \tag{DC2}
\]
If an active root exists, \(T_0,V>0\) and \(g_k(C,D)\ge q_k^2>0\), as in HM3. All expectations below include the original root sum. In the no-active-root case the source tensor is zero at every real field; no normalized law or \(T_0\)-ratio is formed.

## 2. Precisely reused field identity and fourth-order premise

On the active block use physical fields \(h_i=\sqrt{q_i}z_i\), zero elsewhere for field differentiation. Let \(R_C\) be the same original ratio of complement and full partition functions, normalized to \(R_C(0)=1\), and let \(d_C\) be the weighted full-minus-complement mean difference. Denote \(C(z)=\operatorname{Cov}_h(s)\), \(r(z)=\operatorname{Cov}_h(X,s)\) and \(\Delta_z=\sum_\ell\partial_{z_\ell}^2\). Old RP8, in exactly HM4's normalization, states
\[
 f_kE_{Q_k}\!\left[R_C(z)^2(M_C-\|d_C(z)\|^2)\right]=(C(z)r(z))_k.
\]
All \(f_k,Q_k,q\) are fixed original zero-field data during differentiation. Define
\[
 \Gamma_{kij}=\partial_i\partial_j\Delta_z(C(z)r(z))_k\big|_{z=0}.
\]
The complete previously proved HM12 bound is
\[
 \|\Gamma\|_{\rm HS}
 \le(4+8\rho+16\rho^2)\|\mathfrak a\|_{\rm HS}.
 \tag{DC3}
\]
Its two auxiliary sources remain \(qF\) and \(qG(qF)\), both pointwise dominated by \(w\); no new source norm is needed here.

The deletion fourth tensor
\[
 D_C(a,b,c,d)=
 -\kappa_{4,0}^{\Lambda}(s_a,s_b,s_c,s_d)
 +\kappa_{4,0}^{\Lambda\setminus C}
     (\widetilde s_a,\widetilde s_b,\widetilde s_c,\widetilde s_d)
 \ge0
\]
uses exactly HM6's explicit external premise: Camia--Jiang--Newman, [arXiv:2207.12247v2, Theorem1 at \(k=2\)](https://arxiv.org/html/2207.12247v2), for finite zero-field pair ferromagnets with repeated pins. If all pins survive, decrease the couplings touching \(C\) and use the induced complement. If a pin is deleted, its zero-extended complement cumulant is zero and the old full fourth sign applies. Four copies of one deleted spin give \(D_C(i,i,i,i)=2q_i^2\). No Remark1 zero-coupling-vanishing claim for repeated spins, higher-order monotonicity, positive-field theorem or broader-spin extension is used.

## 3. Complete traced component derivative

Fix \(C\) and temporarily suppress its subscript. Put \(H=R_C^2\), \(L=M-\|d_C\|^2\), \(B=B_C\), \(D=D_C\). All derivatives here are at zero. The complete HM7 formulas give
\[
 H_{ab}=-2B_{ab},\quad
 H_{abcd}=2D_{abcd}
   +4(B_{ab}B_{cd}+B_{ac}B_{bd}+B_{ad}B_{bc}),
\]
\[
 L_{ab}=-2(B^2)_{ab},\qquad
 L_{abcd}=2\sum_u
 (B_{ua}D_{ubcd}+B_{ub}D_{uacd}
  +B_{uc}D_{uabd}+B_{ud}D_{uabc}).
\]
Define two entrywise nonnegative matrices
\[
 D^{\rm tr}_{ij}=\sum_\ell D_{ij\ell\ell},
 \qquad
 W^D_{ij}=\sum_{u,\ell}B_{u\ell}D_{uij\ell}.
\]
Tracing the four labelled derivative slots \(i,j,\ell,\ell\) gives the exact identity
\[
 \begin{aligned}
 \partial_i\partial_j\Delta_z(HL)(0)
 ={}&
 4\bigl[(M^2+\tau)B+3MB^2+4B^3\bigr]_{ij}\\
 &+2M D^{\rm tr}_{ij}
   +2(BD^{\rm tr}+D^{\rm tr}B)_{ij}
   +4W^D_{ij}.
 \end{aligned}
 \tag{DC4}
\]
Here is the coefficient check. The \(H^{(4)}L\) term gives \(2MD^{\rm tr}+4M^2B+8MB^2\). The \(HL^{(4)}\) term gives \(2(BD^{\rm tr}+D^{\rm tr}B)+4W^D\). The six \(H''L''\) assignments give \(4\tau B+4MB^2+16B^3\). These are all the surviving Leibniz terms, since both \(H\) and \(L\) are even. Their sum is DC4.

All entries of \(B,D,D^{\rm tr},W^D,B^2,B^3\) are nonnegative. Accordingly the second line of DC4 can be dropped entrywise while retaining the entire first line. Symmetry suffices for the trace contractions; positive semidefiniteness is unnecessary. Counting labelled derivative occurrences covers coincident physical labels, including \(i=j=\ell\), with the same constants. Only finite field derivatives and finite component sums are involved.

## 4. The retained original Gram fee

For \(g=g_k(C,D)>0\), define
\[
 K_2(C,D)=\frac{\langle B_C^2,B_D\rangle}{g},\qquad
 K_3(C,D)=\frac{\langle B_C^3,B_D\rangle}{g}.
\]
These are nonnegative entrywise sums divided by the original positive Gram factor. \(K_2\) is GM/HM's \(\mathcal K\). Set
\[
 U_C^{\rm ret}=(M_C^2+\tau_C)B_C+3M_CB_C^2+4B_C^3,\qquad
 \mathfrak c_{{\rm ret},k}=2f_kE_{Q_k}U_C^{\rm ret}.
\]
Differentiating the original identity in Section2 and retaining the first line of DC4 gives \(\Gamma\ge2\mathfrak c_{\rm ret}\) entrywise. Pre-weighting independence under \(Q_k\otimes Q_k\) and DC2 yield exactly
\[
 \begin{aligned}
 E_{\Pi_0}
 [M_C^2+\tau_C+3M_CK_2(C,D)+4K_3(C,D)]
 &=\frac{\langle\mathfrak a,\mathfrak c_{\rm ret}\rangle}{T_0}\\
 &\le\frac{\|\Gamma\|_{\rm HS}}{2\|\mathfrak a\|_{\rm HS}}\\
 &\le2+4\rho+8\rho^2\le14.
 \end{aligned}
 \tag{DC5}
\]
The first inequality uses entrywise nonnegativity, \(\|\mathfrak c_{\rm ret}\|\le\|\Gamma\|/2\), and Cauchy--Schwarz. It uses neither a Jensen replacement nor a bound on a single-root conditional normalization. In particular
\[
 E_{\Pi_0}\tau_C\le2+4\rho+8\rho^2,\qquad
 E_{\Pi_0}(\tau_C+\tau_D)\le4+8\rho+16\rho^2\le28.
 \tag{DC6}
\]
The second bound follows by exchanging the two original component labels.

Finally add the two orientations of DC5 and twice the already proved HM5 cross-mass inequality \(E_{\Pi_0}M_CM_D\le(\rho+1)^2\). Dropping the remaining nonnegative retained contractions gives
\[
 \boxed{\quad
 E_{\Pi_0}\bigl[(M_C+M_D)^2+\tau_C+\tau_D\bigr]
 \le6+12\rho+18\rho^2\le36.
 \quad}
 \tag{DC7}
\]
The mass-square term alone and its constant36 were proved in HM14. The additional deletion-covariance cost and the full retained fee DC5 are the present consequences.

## 5. Meaning and limits

The variable \(\tau_C\) includes all weighted off-diagonal deletion covariance entries as well as its diagonal. DC5--DC7 control its initial \(\Pi_0\) expectation using the same original mean-inside-square normalization. They do not prove a componentwise inequality bounding a positive-time kernel by \(M_C\) or \(\tau_C\), and they do not supply positive exponential moments of either variable.

The actual RP5/HM15 expression retains one shared output integral, the density quotient \((p_C^0)^2(p_D^0)^2/p^3\), the original inverse Gram factor, and the signed posterior Hessian/score contraction. None is replaced or bounded in this note. Initial expectation bounds do not by themselves integrate an exponential upper envelope, nor do they justify exchanging finite-volume, observation-set or scaling limits.

No development42 counterexample or later unverified literature-search lead is a premise here. Direct inputs are the exact frozen GM40/HM41 manuscripts and their complete reviews, the unchanged RP identity, and HM6's explicitly adopted CJN k=2 premise. The companion source records exact identities and actual reading scopes. The original three-dimensional critical non-Gaussian conformal full scaling-limit goal remains OPEN.

This complete new main/source pair requires its own nonauthor review before adoption. Reading or reusing GM/HM and their reviews adds no review votes for those predecessors. No mathematical program, simulation, enumeration, symbolic or numerical checker, or old test is used.
